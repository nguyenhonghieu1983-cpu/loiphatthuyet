"""Auto-Relay Multi-Session Orchestrator & Watchdog for the Pāli–Vietnamese Canon Project.

Features:
  - Builds a deterministic, segment-counted campaign_queue.json covering the entire
    remaining Pāli Canon (DN 33–34, MN 1–152, SN 1–56, AN 1–11, Thag, Thig).
  - Pre-Handover Integrity Gate: verifies 100% AUDITED/PUBLISHED batches, 0% compaction
    on every T1/R1/T2 subagent AND the current orchestrator session, and valid HANDOFF_*.md.
  - Native Antigravity ConversationService HTTP+JSON integration to spawn the next clean
    session (model="pro", same projectId) with zero manual intervention.
  - Idempotent Watchdog (--watchdog) for scheduled recovery if a session drops mid-run,
    protected by active-run detection, atomic lockfile, cooldown, and max stalled retries (3).
  - Emergency kill-switch via AUTO_STOP.flag (--stop / --resume).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from check_compaction import check_transcript
from config import AUDIT_LOGS_DIR, PALI_BILARA_CACHE, PIPELINE_DIR, PROJECT_ROOT, STATE_PATH, TM_PATH

QUEUE_PATH = PROJECT_ROOT / "campaign_queue.json"
RELAY_STATE_PATH = PROJECT_ROOT / "auto_relay_state.json"
RELAY_LOG_PATH = AUDIT_LOGS_DIR / "auto_relay_log.jsonl"
STOP_FLAG_PATH = PROJECT_ROOT / "AUTO_STOP.flag"
LOCK_PATH = PROJECT_ROOT / ".auto_relay.lock"
PROTOCOL_PATH = PROJECT_ROOT / "AUTO_RELAY_PROTOCOL.md"

DEFAULT_MODEL = "pro"
MAX_STALLED_RETRIES = 3
MAX_MID_PHASE_SPLITS = 3
MIN_COOLDOWN_SECONDS = 90
STALE_LOCK_SECONDS = 300


def utc_now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def natural_key(text: str) -> list[int | str]:
    return [int(tok) if tok.isdigit() else tok for tok in re.split(r"(\d+)", text)]


def append_log(event: str, payload: dict) -> None:
    AUDIT_LOGS_DIR.mkdir(parents=True, exist_ok=True)
    record = {"ts": utc_now_iso(), "event": event, **payload}
    with RELAY_LOG_PATH.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")


def load_json(path: Path, default: dict) -> dict:
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)


class FileLock:
    """Simple atomic lockfile with stale-lock recovery."""

    def __init__(self, path: Path, stale_seconds: int = STALE_LOCK_SECONDS) -> None:
        self.path = path
        self.stale_seconds = stale_seconds
        self.acquired = False

    def __enter__(self) -> "FileLock":
        if self.path.exists():
            age = time.time() - self.path.stat().st_mtime
            if age > self.stale_seconds:
                try:
                    self.path.unlink()
                except OSError:
                    pass
            else:
                raise RuntimeError(f"Auto-relay lock active ({self.path.name}, age={age:.0f}s). Skipping concurrent run.")
        try:
            fd = os.open(str(self.path), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            with os.fdopen(fd, "w", encoding="utf-8") as fh:
                fh.write(json.dumps({"pid": os.getpid(), "ts": utc_now_iso()}))
            self.acquired = True
        except FileExistsError as exc:
            raise RuntimeError(f"Auto-relay lock contention ({self.path.name}).") from exc
        return self

    def __exit__(self, *args) -> None:
        if self.acquired and self.path.exists():
            try:
                self.path.unlink()
            except OSError:
                pass


# ---------------------------------------------------------------------------
# Antigravity ConversationService Client
# ---------------------------------------------------------------------------

def ls_call(method: str, body: dict, timeout: int = 15) -> dict:
    addr = os.environ.get("ANTIGRAVITY_LS_ADDRESS", "").strip()
    csrf = os.environ.get("ANTIGRAVITY_CSRF_TOKEN", "").strip()
    if not addr or not csrf:
        raise RuntimeError(
            "Missing ANTIGRAVITY_LS_ADDRESS or ANTIGRAVITY_CSRF_TOKEN in environment. "
            "Run auto_relay.py from an active Antigravity session or Scheduled Automation."
        )
    url = f"http://{addr}/product.v1.ConversationService/{method}"
    data = json.dumps(body, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={
            "Content-Type": "application/json",
            "Connect-Protocol-Version": "1",
            "x-antigravity-csrf-token": csrf,
        },
        method="POST",
    )
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with opener.open(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8")
            return json.loads(raw) if raw.strip() else {}
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:400]
        raise RuntimeError(f"ConversationService/{method} HTTP {exc.code}: {detail}") from exc


def get_conversation_run_state(conv_id: str) -> tuple[str, dict | None]:
    if not conv_id:
        return ("NONE", None)
    try:
        data = ls_call("GetConversation", {"conversationId": conv_id})
        state = data.get("state", {})
        return (state.get("runState", "UNKNOWN"), data)
    except Exception as exc:
        return (f"ERROR:{exc}", None)


def create_conversation(
    *,
    project_id: str,
    title: str,
    prompt_text: str,
    tags: list[str],
    model: str = DEFAULT_MODEL,
) -> dict:
    body: dict = {
        "title": title,
        "model": model,
        "tags": tags,
        "prompt": [{"text": prompt_text}],
    }
    if project_id:
        body["projectId"] = project_id
    return ls_call("CreateConversation", body, timeout=25)


# ---------------------------------------------------------------------------
# Deterministic Campaign Queue Generator (DN 33-34, MN, SN, AN, Thag, Thig)
# ---------------------------------------------------------------------------

def _scan_suttas(rel_dir: str, exclude_uids: set[str] | None = None) -> list[tuple[str, int]]:
    base = PALI_BILARA_CACHE / "root/pli/ms/sutta" / rel_dir
    if not base.exists():
        raise FileNotFoundError(f"Missing Bilara sutta directory: {base}")
    exclude = exclude_uids or set()
    files = sorted(base.rglob("*_root-pli-ms.json"), key=lambda p: natural_key(p.stem))
    out: list[tuple[str, int]] = []
    for f in files:
        uid = f.stem.replace("_root-pli-ms", "")
        if uid in exclude:
            continue
        segs = len(json.loads(f.read_text(encoding="utf-8")))
        out.append((uid, segs))
    return out


def _chunk_suttas(items: list[tuple[str, int]], max_segs: int = 2180) -> list[list[tuple[str, int]]]:
    groups: list[list[tuple[str, int]]] = []
    cur: list[tuple[str, int]] = []
    acc = 0
    for uid, cnt in items:
        if cur and acc + cnt > max_segs:
            groups.append(cur)
            cur = []
            acc = 0
        cur.append((uid, cnt))
        acc += cnt
    if cur:
        groups.append(cur)
    return groups


def build_campaign_queue(preserve_existing: bool = True) -> dict:
    existing_status: dict[str, dict] = {}
    if preserve_existing and QUEUE_PATH.exists():
        old = load_json(QUEUE_PATH, {})
        for ph in old.get("phases", []):
            existing_status[ph["phase_id"]] = {
                "status": ph.get("status", "PENDING"),
                "completed_at": ph.get("completed_at"),
                "completed_conv_id": ph.get("completed_conv_id"),
                "mid_phase_splits": ph.get("mid_phase_splits", 0),
                "handoff_actual": ph.get("handoff_actual"),
            }

    phases: list[dict] = []

    def add_phase(
        phase_id: str,
        stage: str,
        book: str,
        short_title: str,
        sutta_items: list[tuple[str, int]],
        publish_milestone: str | None = None,
        notes: str = "",
    ) -> None:
        uids = [u for u, _ in sutta_items]
        segs = sum(c for _, c in sutta_items)
        prev = existing_status.get(phase_id, {})
        phases.append(
            {
                "phase_id": phase_id,
                "stage": stage,
                "book": book,
                "short_title": short_title,
                "sutta_range": f"{uids[0]}..{uids[-1]}" if len(uids) > 1 else uids[0],
                "sutta_uids": uids,
                "sutta_count": len(uids),
                "segment_count": segs,
                "publish_milestone": publish_milestone,
                "notes": notes,
                "status": prev.get("status", "PENDING"),
                "completed_at": prev.get("completed_at"),
                "completed_conv_id": prev.get("completed_conv_id"),
                "mid_phase_splits": prev.get("mid_phase_splits", 0),
                "handoff_actual": prev.get("handoff_actual"),
            }
        )

    # 1. Phase 2H: DN 33–DN 34 + Publish Vagga 3 & Full DN
    dn_rem = _scan_suttas("dn", exclude_uids={f"dn{i}" for i in range(1, 33)})
    add_phase(
        "phase2h",
        "GD2_DN",
        "dn",
        "Hoàn tất Phẩm 3 Trường Bộ (DN 33–DN 34) & Xuất bản Trọn Trường Bộ DN 1–DN 34",
        dn_rem,
        publish_milestone="PUBLISH_DN_VAGGA3_AND_FULL_DN",
        notes="Hoàn tất DN 33 (đồng bộ TM xong rồi tái chuẩn bị DN 34), sau đó xuất bản trọn 03_Pham_Pathika_DN24_34 và cập nhật 00_MUC_LUC_TONG_HOP_TRUONG_BO_KINH.md cho cả 34 bài DN 1–DN 34.",
    )

    # 2. Stage 3: MN 1–MN 152 (split cleanly inside the 3 Paṇṇāsas: 1–50, 51–100, 101–152)
    mn_all = _scan_suttas("mn")
    mn_p1 = [(u, c) for u, c in mn_all if 1 <= int(u[2:]) <= 50]
    mn_p2 = [(u, c) for u, c in mn_all if 51 <= int(u[2:]) <= 100]
    mn_p3 = [(u, c) for u, c in mn_all if 101 <= int(u[2:]) <= 152]
    mn_idx = 1
    for p_label, p_tag, p_items, pub_code in [
        ("Tập 1 Căn Bản 50 Kinh (Mūlapaṇṇāsa)", "MN1_50", mn_p1, "PUBLISH_MN_PANNASA1"),
        ("Tập 2 Trung 50 Kinh (Majjhimapaṇṇāsa)", "MN51_100", mn_p2, "PUBLISH_MN_PANNASA2"),
        ("Tập 3 Hậu 52 Kinh (Uparipaṇṇāsa)", "MN101_152", mn_p3, "PUBLISH_MN_PANNASA3_AND_FULL_MN"),
    ]:
        chunks = _chunk_suttas(p_items, max_segs=2220)
        for ci, ch in enumerate(chunks, 1):
            is_last = ci == len(chunks)
            add_phase(
                f"phase3_{mn_idx:02d}",
                "GD3_MN",
                "mn",
                f"Trung Bộ {p_label} ({ch[0][0].upper()}–{ch[-1][0].upper()})",
                ch,
                publish_milestone=pub_code if is_last else None,
                notes=f"Phần {ci}/{len(chunks)} của {p_label} ({p_tag}).",
            )
            mn_idx += 1

    # 3. Stage 4: SN 1–SN 56 (excluding Pilot sn56.11; split cleanly inside the 5 Vaggas)
    sn_vaggas = [
        ("Tập 1 Thiên Có Kệ (Sagāthavagga, SN 1–11)", range(1, 12), "PUBLISH_SN_VAGGA1"),
        ("Tập 2 Thiên Nhân Duyên (Nidānavagga, SN 12–21)", range(12, 22), "PUBLISH_SN_VAGGA2"),
        ("Tập 3 Thiên Uẩn (Khandhavagga, SN 22–34)", range(22, 35), "PUBLISH_SN_VAGGA3"),
        ("Tập 4 Thiên Sáu Xứ (Saḷāyatanavagga, SN 35–44)", range(35, 45), "PUBLISH_SN_VAGGA4"),
        ("Tập 5 Thiên Đại Phẩm (Mahāvagga, SN 45–56)", range(45, 57), "PUBLISH_SN_VAGGA5_AND_FULL_SN"),
    ]
    sn_idx = 1
    for v_label, v_rng, pub_code in sn_vaggas:
        v_items: list[tuple[str, int]] = []
        for s_num in v_rng:
            v_items.extend(_scan_suttas(f"sn/sn{s_num}", exclude_uids={"sn56.11"}))
        chunks = _chunk_suttas(v_items, max_segs=2180)
        for ci, ch in enumerate(chunks, 1):
            is_last = ci == len(chunks)
            add_phase(
                f"phase4_{sn_idx:02d}",
                "GD4_SN",
                "sn",
                f"Tương Ưng Bộ {v_label} ({ch[0][0]}–{ch[-1][0]})",
                ch,
                publish_milestone=pub_code if is_last else None,
                notes=f"Phần {ci}/{len(chunks)} của {v_label} (thừa kế SN 56.11 Pilot khi xuất bản Tập 5).",
            )
            sn_idx += 1

    # 4. Stage 5: AN 1–AN 11 (grouped cleanly by Nipāta milestones)
    an_groups = [
        ("Chương 1–3 (Ekaka–Tika Nipāta)", [1, 2, 3], "PUBLISH_AN_1_3"),
        ("Chương 4 (Catukkanipāta)", [4], "PUBLISH_AN_4"),
        ("Chương 5 (Pañcakanipāta)", [5], "PUBLISH_AN_5"),
        ("Chương 6–7 (Chakka–Sattaka Nipāta)", [6, 7], "PUBLISH_AN_6_7"),
        ("Chương 8–9 (Aṭṭhaka–Navaka Nipāta)", [8, 9], "PUBLISH_AN_8_9"),
        ("Chương 10–11 (Dasaka–Ekādasaka Nipāta)", [10, 11], "PUBLISH_AN_10_11_AND_FULL_AN"),
    ]
    an_idx = 1
    for g_label, nipatas, pub_code in an_groups:
        g_items: list[tuple[str, int]] = []
        for n in nipatas:
            g_items.extend(_scan_suttas(f"an/an{n}"))
        chunks = _chunk_suttas(g_items, max_segs=2180)
        for ci, ch in enumerate(chunks, 1):
            is_last = ci == len(chunks)
            add_phase(
                f"phase5_{an_idx:02d}",
                "GD5_AN",
                "an",
                f"Tăng Chi Bộ {g_label} ({ch[0][0]}–{ch[-1][0]})",
                ch,
                publish_milestone=pub_code if is_last else None,
                notes=f"Phần {ci}/{len(chunks)} của {g_label}.",
            )
            an_idx += 1

    # 5. Stage 6: Theragāthā (thag) & Therīgāthā (thig) + Grand Canon Master Index
    thag_items = _scan_suttas("kn/thag")
    thig_items = _scan_suttas("kn/thig")
    kn6_idx = 1
    for sub_label, book_code, sub_items, pub_code in [
        ("Trưởng Lão Tăng Kệ (Theragāthā)", "thag", thag_items, "PUBLISH_THAG"),
        ("Trưởng Lão Ni Kệ (Therīgāthā)", "thig", thig_items, "PUBLISH_THIG_AND_GRAND_CANON_MASTER"),
    ]:
        chunks = _chunk_suttas(sub_items, max_segs=2180)
        for ci, ch in enumerate(chunks, 1):
            is_last = ci == len(chunks)
            add_phase(
                f"phase6_{kn6_idx:02d}",
                "GD6_THAG_THIG",
                book_code,
                f"Tiểu Bộ GĐ6 {sub_label} ({ch[0][0]}–{ch[-1][0]})",
                ch,
                publish_milestone=pub_code if is_last else None,
                notes=f"Phần {ci}/{len(chunks)} của {sub_label}.",
            )
            kn6_idx += 1

    # Wire deterministic handoff filenames
    for i, ph in enumerate(phases):
        ph["order"] = i + 1
        ph["handoff_in"] = "HANDOFF_PHASE2H.md" if i == 0 else f"HANDOFF_{ph['phase_id'].upper()}.md"
        if i + 1 < len(phases):
            ph["handoff_out"] = f"HANDOFF_{phases[i + 1]['phase_id'].upper()}.md"
        else:
            ph["handoff_out"] = "HANDOFF_CANON_COMPLETE.md"

    queue = {
        "schema_version": "1.0.0",
        "project": "Dự án Dịch Chuẩn Lời Phật Thuyết (Pāli Mahāsaṅgīti -> Tiếng Việt)",
        "scope": "CORE_EBT_PLUS_THAG_THIG (DN 33-34, MN, SN, AN, Thag, Thig)",
        "model": DEFAULT_MODEL,
        "generated_at": utc_now_iso(),
        "total_phases": len(phases),
        "total_suttas": sum(p["sutta_count"] for p in phases),
        "total_segments": sum(p["segment_count"] for p in phases),
        "phases": phases,
    }
    save_json(QUEUE_PATH, queue)
    return queue


# ---------------------------------------------------------------------------
# Integrity Checks & Prompt Builder
# ---------------------------------------------------------------------------

def verify_phase_audited(phase_id: str) -> tuple[bool, list[str], int, int]:
    """Verify every batch of phase_id in translation_state.json passed 7 Gatekeepers."""
    state = load_json(STATE_PATH, {"batches": {}})
    batches = state.get("batches", {})
    phase_batches = {
        bid: info for bid, info in batches.items() if info.get("phase") == phase_id
    }
    if not phase_batches:
        return (False, [f"Không tìm thấy lô nào có phase='{phase_id}' trong translation_state.json."], 0, 0)

    errors: list[str] = []
    audited_cnt = 0
    for bid, info in phase_batches.items():
        st = info.get("status")
        if st in ("AUDITED", "PUBLISHED"):
            audited_cnt += 1
        else:
            errors.append(f"Lô {bid} chưa hoàn tất (status={st}).")
        for key in ("t1_compaction_ok", "r1_compaction_ok", "t2_compaction_ok", "gate1_passed", "gate2_passed"):
            if info.get(key) is not True:
                errors.append(f"Lô {bid} không đạt chốt chặn {key}={info.get(key)!r}.")
    return (len(errors) == 0, errors, audited_cnt, len(phase_batches))


def count_total_audited_batches() -> int:
    state = load_json(STATE_PATH, {"batches": {}})
    return sum(
        1 for info in state.get("batches", {}).values() if info.get("status") in ("AUDITED", "PUBLISHED")
    )


def get_tm_count() -> int:
    tm = load_json(TM_PATH, {"exact_matches": {}})
    return len(tm.get("exact_matches", {}))


def build_phase_prompt(phase: dict, queue: dict, handoff_override: str | None = None, is_resume: bool = False) -> str:
    handoff_file = handoff_override or phase["handoff_in"]
    handoff_path = PROJECT_ROOT / handoff_file
    if not handoff_path.exists():
        # Fallback to latest existing HANDOFF_*.md if resuming before handoff_in exists
        handoffs = sorted(PROJECT_ROOT.glob("HANDOFF_*.md"), key=lambda p: p.stat().st_mtime, reverse=True)
        if handoffs:
            handoff_path = handoffs[0]

    tm_cnt = get_tm_count()
    pub_line = (
        f"- **Mốc Xuất bản bắt buộc cuối phiên:** `{phase['publish_milestone']}` (mở rộng & chạy `publish_sutta.py` + kiểm định độc lập `verify_publish.py` 0 lỗi trước khi khóa sổ!).\n"
        if phase.get("publish_milestone")
        else "- **Xuất bản:** Chưa đến mốc xuất bản tập ở phiên này (chỉ chốt `AUDITED`, đồng bộ `canonical_tm.json`, kiểm chứng khớp khóa 1–1 & cân bằng ngoặc toàn bài).\n"
    )
    resume_note = (
        "- **CHẾ ĐỘ NỐI TIẾP (RESUME / MID-PHASE):** Kiểm tra `translation_state.json` ngay bước đầu; BỎ QUA các lô của pha này đã đạt `AUDITED`/`PUBLISHED`, chỉ chạy tiếp các lô còn `PENDING` hoặc chưa hoàn tất!\n"
        if is_resume
        else ""
    )
    next_idx = phase["order"]
    next_phase = queue["phases"][next_idx] if next_idx < len(queue["phases"]) else None
    next_label = f"{next_phase['phase_id']} ({next_phase['short_title']})" if next_phase else "HOÀN TẤT TOÀN BỘ BỘ KINH LỜI PHẬT THUYẾT"

    return (
        f"[AUTO-RELAY PHIÊN {phase['order']}/{queue['total_phases']} — {phase['phase_id'].upper()}]\n\n"
        f"Đọc bắt buộc 3 tệp sau trước khi thực thi:\n"
        f"1. Quy trình Auto-Relay: `{PROTOCOL_PATH}`\n"
        f"2. Hiến pháp Thuật ngữ: `{PROJECT_ROOT / '00_TU_DIEN_THUAT_NGU_CHUAN.json'}` (v1.1.0-LOCKED)\n"
        f"3. Hồ sơ bàn giao liền trước: `{handoff_path}`\n\n"
        f"## NHIỆM VỤ PHA `{phase['phase_id']}` ({phase['stage']}):\n"
        f"- **Tiêu đề:** {phase['short_title']}\n"
        f"- **Phạm vi kinh:** `{phase['sutta_range']}` (`{phase['sutta_count']}` bài kinh, `{phase['segment_count']:,}` phân đoạn Bilara — danh sách UID đầy đủ nằm trong `{QUEUE_PATH}` mục `{phase['phase_id']}`).\n"
        f"- **Ghi chú kỹ thuật:** {phase.get('notes', '')}\n"
        f"- **TM hiện có:** `{tm_cnt:,}` mệnh đề trong `canonical_tm.json`.\n"
        f"{pub_line}"
        f"{resume_note}\n"
        f"## YÊU CẦU THỰC THI NGHIÊM NGẶT (7 CHỐT CHẶN + ZERO-COMPACTION):\n"
        f"1. Khảo sát ranh giới kinh/tiểu mục sạch và khai báo các lô nguyên tử (mỗi lô `<= 190`–`200` đoạn) với `phase = \"{phase['phase_id']}\"` trong `config.py`, bổ sung quy tắc danh từ riêng/số học đặc thù vào `audit_gate.py`, cập nhật `fetch_resources.py` & `prepare_batch.py` hỗ trợ `--phase {phase['phase_id']}` (hoặc hỗ trợ nhận diện tự động mọi pha từ `campaign_queue.json`).\n"
        f"2. Chạy đủ 7 Chốt chặn cho từng lô: **T1 → `check_compaction.py` + Code Gate 1 + `--blind-r1` → R1-BLIND (mù tuyệt đối) → `check_compaction.py` → T2 → `check_compaction.py` + Code Gate 2 (`0` lỗi cứng)**, đồng bộ `canonical_tm.json` (`run_status.py --sync-tm`) sau mỗi đợt để tối đa hóa khớp TM liên kinh.\n"
        f"3. Kiểm chứng đọc ngược toàn bài (khớp khóa Bilara 1–1, cân bằng ngoặc kép/đơn `diff=0/0`, `0` ngoặc thẳng, `0` lỗi Hiến pháp `sanh`/`nhứt`/`Ð`/AI clichés) và cập nhật `translation_state.json`.\n"
        f"4. **Bảo vệ trần token (< 200k tokens):** Nếu giữa pha phiên điều phối chạm ngưỡng `~170k–190k` tokens mà còn lô `PENDING`, DỪNG mở lô mới ngay, đồng bộ TM, ghi `HANDOFF_{phase['phase_id'].upper()}_PART.md`, và chạy:\n"
        f"   `python \"{PIPELINE_DIR / 'auto_relay.py'}\" --mid-phase-handoff --phase {phase['phase_id']} --handoff-file HANDOFF_{phase['phase_id'].upper()}_PART.md`\n"
        f"5. **Khóa sổ & Tự động chuyển phiên khi hoàn tất 100% `{phase['phase_id']}`:** Ghi hồ sơ bàn giao `{phase['handoff_out']}` (theo chuẩn `HANDOFF_PHASE2H.md`), rồi chạy LỆNH CUỐI CÙNG:\n"
        f"   `python \"{PIPELINE_DIR / 'auto_relay.py'}\" --handover --completed-phase {phase['phase_id']} --handoff-file {phase['handoff_out']}`\n"
        f"   (Script sẽ tự hậu kiểm 0% nén ngữ cảnh + 100% lô `AUDITED` và tự mở phiên mới cho: **{next_label}**.)"
    )


def find_next_pending_phase(queue: dict) -> dict | None:
    for ph in queue.get("phases", []):
        if ph.get("status") != "COMPLETED":
            return ph
    return None


def spawn_phase_session(
    phase: dict,
    queue: dict,
    relay_state: dict,
    *,
    handoff_override: str | None = None,
    is_resume: bool = False,
    dry_run: bool = False,
    trigger: str = "handover",
) -> dict:
    project_id = os.environ.get("ANTIGRAVITY_PROJECT_ID") or relay_state.get("project_id", "")
    model = queue.get("model") or DEFAULT_MODEL
    prompt_text = build_phase_prompt(phase, queue, handoff_override=handoff_override, is_resume=is_resume)
    suffix = " (Nối tiếp)" if is_resume else ""
    title = f"[Auto-Relay {phase['order']}/{queue['total_phases']}] {phase['phase_id'].upper()} — {phase['sutta_range']}{suffix}"
    tags = ["pali-auto-relay", phase["phase_id"], phase["stage"]]

    if dry_run:
        return {
            "dry_run": True,
            "project_id": project_id,
            "model": model,
            "title": title,
            "tags": tags,
            "prompt_chars": len(prompt_text),
            "prompt_preview": prompt_text[:500],
        }

    resp = create_conversation(
        project_id=project_id,
        title=title,
        prompt_text=prompt_text,
        tags=tags,
        model=model,
    )
    conv = resp.get("conversation", resp)
    new_conv_id = conv.get("id", "")
    if not new_conv_id:
        raise RuntimeError(f"CreateConversation did not return a conversation id: {resp}")

    phase["status"] = "IN_PROGRESS"
    save_json(QUEUE_PATH, queue)

    relay_state["project_id"] = project_id
    relay_state["active_phase_id"] = phase["phase_id"]
    relay_state["active_conversation_id"] = new_conv_id
    relay_state["active_handoff_file"] = handoff_override or phase["handoff_in"]
    relay_state["last_spawn_utc"] = utc_now_iso()
    relay_state["last_spawn_epoch"] = int(time.time())
    relay_state["last_audited_batch_count"] = count_total_audited_batches()
    relay_state.setdefault("history", []).append(
        {
            "ts": utc_now_iso(),
            "trigger": trigger,
            "phase_id": phase["phase_id"],
            "conversation_id": new_conv_id,
            "model": model,
            "is_resume": is_resume,
        }
    )
    save_json(RELAY_STATE_PATH, relay_state)
    append_log(
        "SPAWN_CONVERSATION",
        {
            "trigger": trigger,
            "phase_id": phase["phase_id"],
            "conversation_id": new_conv_id,
            "model": model,
            "title": title,
        },
    )
    return {"dry_run": False, "conversation_id": new_conv_id, "title": title, "model": model}


# ---------------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------------

def cmd_status() -> None:
    if not QUEUE_PATH.exists():
        print("Chưa khởi tạo campaign_queue.json. Chạy: python auto_relay.py --init-queue")
        return
    queue = load_json(QUEUE_PATH, {})
    rstate = load_json(RELAY_STATE_PATH, {})
    phases = queue.get("phases", [])
    done = sum(1 for p in phases if p.get("status") == "COMPLETED")
    in_prog = [p for p in phases if p.get("status") == "IN_PROGRESS"]
    nxt = find_next_pending_phase(queue)

    print("==================================================================")
    print("  PĀLI–VIỆT CANON AUTO-RELAY — TRẠNG THÁI CHIẾN DỊCH TỰ ĐỘNG")
    print("==================================================================")
    print(f"  Phạm vi            : {queue.get('scope')}")
    print(f"  Tiến độ hàng đợi   : {done}/{len(phases)} pha hoàn tất ({done/max(len(phases),1)*100:.1f}%)")
    print(f"  Lô đã kiểm định    : {count_total_audited_batches()} lô | Canonical TM: {get_tm_count():,} mệnh đề")
    print(f"  Khóa dừng khẩn cấp : {'ĐANG BẬT (AUTO_STOP.flag)' if STOP_FLAG_PATH.exists() else 'Tắt (sẵn sàng tự động)'}")
    if STOP_FLAG_PATH.exists():
        print(f"    Lý do dừng       : {STOP_FLAG_PATH.read_text(encoding='utf-8', errors='replace').strip()[:200]}")
    print(f"  Mô hình mặc định   : {queue.get('model', DEFAULT_MODEL)}")
    print(f"  Stalled retries    : {rstate.get('stalled_retries', 0)}/{MAX_STALLED_RETRIES}")
    if nxt:
        print(f"  Pha hiện tại/kế    : [{nxt['order']}/{len(phases)}] {nxt['phase_id']} — {nxt['short_title']} ({nxt['segment_count']:,} đoạn)")
    else:
        print("  Trạng thái cuối    : ĐÃ HOÀN TẤT 100% TOÀN BỘ BỘ KINH LỜI PHẬT THUYẾT!")

    active_cid = rstate.get("active_conversation_id", "")
    if active_cid:
        run_state, _ = get_conversation_run_state(active_cid) if os.environ.get("ANTIGRAVITY_LS_ADDRESS") else ("OFFLINE_SHELL", None)
        print(f"  Phiên gần nhất     : {active_cid} | runState={run_state} | lúc {rstate.get('last_spawn_utc', '-')}")
    if in_prog:
        print(f"  Đang IN_PROGRESS   : {', '.join(p['phase_id'] for p in in_prog)}")
    print("==================================================================")


def cmd_stop(reason: str) -> None:
    STOP_FLAG_PATH.write_text(f"STOPPED_AT={utc_now_iso()}\nREASON={reason}\n", encoding="utf-8")
    append_log("AUTO_STOP_SET", {"reason": reason})
    print(f"[AUTO-STOP ENABLED] Đã tạo khóa dừng khẩn cấp tại: {STOP_FLAG_PATH}")
    print(f"  Lý do: {reason}")


def cmd_resume(launch: bool, dry_run: bool) -> None:
    if STOP_FLAG_PATH.exists():
        STOP_FLAG_PATH.unlink()
        print(f"[AUTO-STOP CLEARED] Đã gỡ bỏ {STOP_FLAG_PATH.name}.")
    else:
        print("[AUTO-STOP] Hiện không có tệp AUTO_STOP.flag.")

    rstate = load_json(RELAY_STATE_PATH, {})
    rstate["stalled_retries"] = 0
    if os.environ.get("ANTIGRAVITY_PROJECT_ID"):
        rstate["project_id"] = os.environ["ANTIGRAVITY_PROJECT_ID"]
    save_json(RELAY_STATE_PATH, rstate)
    append_log("AUTO_STOP_CLEARED", {"launch": launch})

    if launch:
        cmd_watchdog(dry_run=dry_run, ignore_cooldown=True)


def cmd_handover(completed_phase: str, handoff_file: str, dry_run: bool) -> None:
    queue = load_json(QUEUE_PATH, {})
    rstate = load_json(RELAY_STATE_PATH, {})
    if os.environ.get("ANTIGRAVITY_PROJECT_ID"):
        rstate["project_id"] = os.environ["ANTIGRAVITY_PROJECT_ID"]

    phase_map = {p["phase_id"]: p for p in queue.get("phases", [])}
    if completed_phase not in phase_map:
        raise SystemExit(f"[HANDOVER FAIL] Pha '{completed_phase}' không có trong campaign_queue.json.")

    h_path = Path(handoff_file) if Path(handoff_file).is_absolute() else PROJECT_ROOT / handoff_file
    if not h_path.exists() or h_path.stat().st_size < 300:
        raise SystemExit(f"[HANDOVER FAIL] Thiếu tệp bàn giao hợp lệ: {h_path}")

    # 1. Verify all batches in completed_phase passed 7 Gatekeepers
    ok, errs, aud_cnt, tot_cnt = verify_phase_audited(completed_phase)
    if not ok:
        print(f"[HANDOVER BLOCKED] Pha '{completed_phase}' chưa đạt đủ 7 Chốt chặn ({aud_cnt}/{tot_cnt} lô):")
        for e in errs[:15]:
            print(f"  - {e}")
        sys.exit(1)

    # 2. Verify current orchestrator session had 0% compaction
    cur_cid = os.environ.get("ANTIGRAVITY_CONVERSATION_ID", "")
    if cur_cid:
        cres = check_transcript(cur_cid)
        if not cres.get("compaction_free", False):
            cmd_stop(f"Orchestrator compaction detected in {completed_phase} ({cur_cid})")
            raise SystemExit(f"[HANDOVER BLOCKED] Phiên điều phối {cur_cid} bị nén ngữ cảnh! Đã bật AUTO_STOP.flag.")

    # 3. Mark phase COMPLETED
    ph = phase_map[completed_phase]
    if not dry_run:
        ph["status"] = "COMPLETED"
        ph["completed_at"] = utc_now_iso()
        ph["completed_conv_id"] = cur_cid
        ph["handoff_actual"] = h_path.name
        save_json(QUEUE_PATH, queue)
        rstate["stalled_retries"] = 0
        rstate["last_audited_batch_count"] = count_total_audited_batches()
        save_json(RELAY_STATE_PATH, rstate)
        append_log("PHASE_COMPLETED", {"phase_id": completed_phase, "conv_id": cur_cid, "batches": tot_cnt, "tm": get_tm_count()})

    print(f"[HANDOVER GATE PASS] Pha '{completed_phase}' xác minh {aud_cnt}/{tot_cnt} lô AUDITED, 0% compaction, TM={get_tm_count():,}.")

    if STOP_FLAG_PATH.exists():
        print(f"[AUTO-STOP ACTIVE] Không mở phiên kế tiếp vì có {STOP_FLAG_PATH.name}.")
        return

    next_ph = find_next_pending_phase(queue)
    if not next_ph:
        marker = PROJECT_ROOT / "00_HOAN_TAT_TOAN_BO_LOI_PHAT_THUYET.md"
        if not dry_run:
            marker.write_text(
                f"# HOÀN TẤT 100% TOÀN BỘ BỘ KINH LỜI PHẬT THUYẾT\n\n"
                f"- Thời điểm hoàn tất: `{utc_now_iso()}`\n"
                f"- Tổng số pha chiến dịch: `{queue['total_phases']}/{queue['total_phases']}`\n"
                f"- Tổng mệnh đề Canonical TM: `{get_tm_count():,}`\n",
                encoding="utf-8",
            )
            append_log("CAMPAIGN_COMPLETE", {"tm": get_tm_count()})
        print("[CAMPAIGN COMPLETE] ĐÃ HOÀN TẤT 100% TOÀN BỘ BỘ KINH LỜI PHẬT THUYẾT!")
        return

    with FileLock(LOCK_PATH):
        res = spawn_phase_session(
            next_ph,
            queue,
            rstate,
            handoff_override=h_path.name,
            is_resume=False,
            dry_run=dry_run,
            trigger="handover",
        )
    print(f"[AUTO-RELAY SPAWNED] {json.dumps(res, ensure_ascii=False)}")


def cmd_mid_phase_handoff(phase_id: str, handoff_file: str, dry_run: bool) -> None:
    queue = load_json(QUEUE_PATH, {})
    rstate = load_json(RELAY_STATE_PATH, {})
    if os.environ.get("ANTIGRAVITY_PROJECT_ID"):
        rstate["project_id"] = os.environ["ANTIGRAVITY_PROJECT_ID"]

    phase_map = {p["phase_id"]: p for p in queue.get("phases", [])}
    if phase_id not in phase_map:
        raise SystemExit(f"[MID-HANDOFF FAIL] Không tìm thấy pha '{phase_id}'.")

    h_path = Path(handoff_file) if Path(handoff_file).is_absolute() else PROJECT_ROOT / handoff_file
    if not h_path.exists() or h_path.stat().st_size < 200:
        raise SystemExit(f"[MID-HANDOFF FAIL] Thiếu tệp bàn giao giữa pha: {h_path}")

    ph = phase_map[phase_id]
    if ph.get("mid_phase_splits", 0) >= MAX_MID_PHASE_SPLITS:
        cmd_stop(f"Mid-phase split limit ({MAX_MID_PHASE_SPLITS}) reached for {phase_id}")
        raise SystemExit(f"[MID-HANDOFF BLOCKED] Pha '{phase_id}' đã tách quá {MAX_MID_PHASE_SPLITS} lần. Đã bật AUTO_STOP.flag.")

    if STOP_FLAG_PATH.exists():
        print(f"[AUTO-STOP ACTIVE] Đã lưu {h_path.name}, không mở phiên nối tiếp vì có AUTO_STOP.flag.")
        return

    if not dry_run:
        ph["mid_phase_splits"] = ph.get("mid_phase_splits", 0) + 1
        ph["handoff_actual"] = h_path.name
        save_json(QUEUE_PATH, queue)

    with FileLock(LOCK_PATH):
        res = spawn_phase_session(
            ph,
            queue,
            rstate,
            handoff_override=h_path.name,
            is_resume=True,
            dry_run=dry_run,
            trigger="mid_phase_handoff",
        )
    print(f"[MID-PHASE RELAY SPAWNED] {json.dumps(res, ensure_ascii=False)}")


def cmd_watchdog(dry_run: bool = False, ignore_cooldown: bool = False) -> None:
    if STOP_FLAG_PATH.exists():
        print(f"[WATCHDOG] Dừng chủ động: phát hiện {STOP_FLAG_PATH.name}.")
        return
    if not QUEUE_PATH.exists():
        print("[WATCHDOG] Chưa có campaign_queue.json — bỏ qua.")
        return

    queue = load_json(QUEUE_PATH, {})
    rstate = load_json(RELAY_STATE_PATH, {})
    if os.environ.get("ANTIGRAVITY_PROJECT_ID") and not rstate.get("project_id"):
        rstate["project_id"] = os.environ["ANTIGRAVITY_PROJECT_ID"]

    nxt = find_next_pending_phase(queue)
    if not nxt:
        print("[WATCHDOG] Chiến dịch đã HOÀN TẤT 100% — không cần mở phiên mới.")
        return

    with FileLock(LOCK_PATH):
        active_cid = rstate.get("active_conversation_id", "")
        if active_cid:
            run_state, _ = get_conversation_run_state(active_cid)
            if run_state == "RUN_STATE_RUNNING":
                print(f"[WATCHDOG] Phiên hiện hành {active_cid} ({rstate.get('active_phase_id')}) vẫn đang CHẠY (RUN_STATE_RUNNING) — giữ nguyên, không mở trùng.")
                return
            print(f"[WATCHDOG] Phiên gần nhất {active_cid} ở trạng thái {run_state}.")

        # Check if current IN_PROGRESS phase actually completed all batches + handoff_out before stopping
        if nxt.get("status") == "IN_PROGRESS":
            ok, _, aud_cnt, tot_cnt = verify_phase_audited(nxt["phase_id"])
            h_out = PROJECT_ROOT / nxt["handoff_out"]
            if ok and h_out.exists() and h_out.stat().st_size >= 300:
                print(f"[WATCHDOG] Phát hiện pha {nxt['phase_id']} đã hoàn tất {aud_cnt}/{tot_cnt} lô và có {h_out.name} — tự động chốt COMPLETED và chuyển sang pha kế tiếp!")
                if not dry_run:
                    nxt["status"] = "COMPLETED"
                    nxt["completed_at"] = utc_now_iso()
                    nxt["completed_conv_id"] = active_cid
                    nxt["handoff_actual"] = h_out.name
                    save_json(QUEUE_PATH, queue)
                    rstate["stalled_retries"] = 0
                    save_json(RELAY_STATE_PATH, rstate)
                nxt = find_next_pending_phase(queue)
                if not nxt:
                    print("[WATCHDOG] Toàn bộ chiến dịch đã HOÀN TẤT 100%!")
                    return

        # Cooldown guard against rapid double-spawns
        last_ep = int(rstate.get("last_spawn_epoch", 0))
        elapsed = int(time.time()) - last_ep
        if not ignore_cooldown and last_ep > 0 and elapsed < MIN_COOLDOWN_SECONDS:
            print(f"[WATCHDOG] Đang trong thời gian chờ chống trùng ({elapsed}s < {MIN_COOLDOWN_SECONDS}s) — bỏ qua lượt này.")
            return

        # Stalled retry circuit-breaker
        cur_audited = count_total_audited_batches()
        prev_audited = int(rstate.get("last_audited_batch_count", -1))
        is_resume = nxt.get("status") == "IN_PROGRESS"
        if is_resume and active_cid:
            if cur_audited > prev_audited:
                rstate["stalled_retries"] = 0
                print(f"[WATCHDOG] Phát hiện tiến bộ thực (+{cur_audited - prev_audited} lô AUDITED) — đặt lại bộ đếm thử lại về 0.")
            else:
                stalled = int(rstate.get("stalled_retries", 0)) + 1
                rstate["stalled_retries"] = stalled
                if not dry_run:
                    save_json(RELAY_STATE_PATH, rstate)
                if stalled >= MAX_STALLED_RETRIES:
                    if not dry_run:
                        cmd_stop(f"Watchdog halted: phase {nxt['phase_id']} made 0 batch progress across {stalled} consecutive attempts.")
                    print(f"[WATCHDOG CIRCUIT BREAKER] Pha {nxt['phase_id']} không tăng tiến lô nào sau {stalled} lần thử — ĐÃ KÍCH HOẠT AUTO_STOP.flag!")
                    return

        handoff_ov = nxt.get("handoff_actual") if is_resume and nxt.get("handoff_actual") else None
        res = spawn_phase_session(
            nxt,
            queue,
            rstate,
            handoff_override=handoff_ov,
            is_resume=is_resume,
            dry_run=dry_run,
            trigger="watchdog",
        )
        print(f"[WATCHDOG SPAWNED] {json.dumps(res, ensure_ascii=False)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Pāli–Vietnamese Canon Auto-Relay Orchestrator")
    parser.add_argument("--init-queue", action="store_true", help="Generate/refresh campaign_queue.json from Bilara cache")
    parser.add_argument("--status", action="store_true", help="Print live campaign & relay status")
    parser.add_argument("--stop", nargs="?", const="Manual emergency stop", metavar="REASON", help="Create AUTO_STOP.flag")
    parser.add_argument("--resume", action="store_true", help="Clear AUTO_STOP.flag and reset retry counter")
    parser.add_argument("--launch", action="store_true", help="With --resume, immediately launch next pending phase")
    parser.add_argument("--handover", action="store_true", help="Verify completed phase & spawn next phase session")
    parser.add_argument("--mid-phase-handoff", action="store_true", help="Spawn fresh resume session mid-phase before 200k tokens")
    parser.add_argument("--watchdog", action="store_true", help="Idempotent watchdog tick (safe for scheduled automation)")
    parser.add_argument("--completed-phase", type=str, help="Completed phase_id for --handover")
    parser.add_argument("--phase", type=str, help="Current phase_id for --mid-phase-handoff")
    parser.add_argument("--handoff-file", type=str, help="Handoff markdown filename or path")
    parser.add_argument("--dry-run", action="store_true", help="Validate gates & print spawn payload without creating a conversation")
    args = parser.parse_args()

    if args.init_queue:
        q = build_campaign_queue(preserve_existing=True)
        # Seed project_id if running inside Antigravity
        rstate = load_json(RELAY_STATE_PATH, {"stalled_retries": 0, "history": []})
        if os.environ.get("ANTIGRAVITY_PROJECT_ID"):
            rstate["project_id"] = os.environ["ANTIGRAVITY_PROJECT_ID"]
        rstate.setdefault("last_audited_batch_count", count_total_audited_batches())
        save_json(RELAY_STATE_PATH, rstate)
        print(f"[INIT QUEUE] {QUEUE_PATH.name}: {q['total_phases']} phases | {q['total_suttas']:,} suttas | {q['total_segments']:,} segments | model={q['model']}")
        return

    if args.status:
        cmd_status()
        return

    if args.stop is not None:
        cmd_stop(args.stop)
        return

    if args.resume:
        cmd_resume(launch=args.launch, dry_run=args.dry_run)
        return

    if args.handover:
        if not args.completed_phase or not args.handoff_file:
            raise SystemExit("--handover requires --completed-phase and --handoff-file")
        cmd_handover(args.completed_phase, args.handoff_file, dry_run=args.dry_run)
        return

    if args.mid_phase_handoff:
        if not args.phase or not args.handoff_file:
            raise SystemExit("--mid-phase-handoff requires --phase and --handoff-file")
        cmd_mid_phase_handoff(args.phase, args.handoff_file, dry_run=args.dry_run)
        return

    if args.watchdog:
        cmd_watchdog(dry_run=args.dry_run)
        return

    parser.print_help()


if __name__ == "__main__":
    main()
