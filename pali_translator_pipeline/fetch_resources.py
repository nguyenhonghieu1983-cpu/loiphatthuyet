"""Fetch and locally cache SuttaCentral Bilara EN (Sujato) translations, Pali root copies, and NCPED dictionary."""
import argparse
import json
import shutil
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from config import (
    ALL_BATCHES,
    ALL_SUTTAS,
    CACHE_DIR,
    NCPED_URL,
    PALI_BILARA_CACHE,
    STATE_PATH,
    SUTTA_TO_BATCHES,
    SUJATO_RAW_BASE,
    TM_PATH,
)


def download_file(url: str, dest: Path) -> str:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 0:
        return f"CACHED {dest.name} ({dest.stat().st_size:,}B)"
    req = urllib.request.Request(url, headers={"User-Agent": "PaliVietPipeline/1.1"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = resp.read()
    dest.write_bytes(data)
    return f"DOWNLOADED {dest.name} ({len(data):,}B)"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", type=str, default="phase2", help="Phase ID (e.g. phase2g, phase2h, phase3_01, all)")
    args = parser.parse_args()

    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    (CACHE_DIR / "pali_root").mkdir(parents=True, exist_ok=True)
    (CACHE_DIR / "pali_html").mkdir(parents=True, exist_ok=True)
    (CACHE_DIR / "en_sujato").mkdir(parents=True, exist_ok=True)
    (CACHE_DIR / "dict").mkdir(parents=True, exist_ok=True)

    print("1. Checking New Concise Pali-English Dictionary (NCPED)...")
    ncped_dest = CACHE_DIR / "dict" / "pli2en_ncped.json"
    print(" ", download_file(NCPED_URL, ncped_dest))

    # Collect UIDs explicitly referenced by batches of args.phase (supports dynamic phase2h, phase3_*, phase4_*, etc.)
    phase_batch_uids = {
        sl["uid"]
        for bmeta in ALL_BATCHES.values()
        if bmeta.get("phase") == args.phase
        for sl in bmeta.get("slices", [])
    }
    selected_suttas = {
        uid: meta
        for uid, meta in ALL_SUTTAS.items()
        if args.phase == "all"
        or meta.get("phase") == args.phase
        or uid in phase_batch_uids
        or (args.phase.startswith("phase2") and meta.get("phase") == "phase2")
    }
    print(f"2. Caching Pali Mahasangiti root, HTML & Sujato EN for {len(selected_suttas)} suttas (phase={args.phase})...")

    seg_counts: dict[str, int] = {}
    en_tasks: list[tuple[str, str, Path]] = []
    for uid, meta in selected_suttas.items():
        src_pali = PALI_BILARA_CACHE / "root/pli/ms/sutta" / meta["pali_rel"]
        src_html = PALI_BILARA_CACHE / "html/pli/ms/sutta" / meta["html_rel"]
        dst_pali = CACHE_DIR / "pali_root" / f"{uid}_root-pli-ms.json"
        dst_html = CACHE_DIR / "pali_html" / f"{uid}_html.json"
        if not src_pali.exists():
            raise FileNotFoundError(f"Missing local Pali root: {src_pali}")
        if not dst_pali.exists():
            shutil.copy2(src_pali, dst_pali)
        if not dst_html.exists():
            shutil.copy2(src_html, dst_html)
        pali_data = json.loads(dst_pali.read_text(encoding="utf-8"))
        seg_counts[uid] = len(pali_data)

        en_url = f"{SUJATO_RAW_BASE}/{meta['en_rel']}"
        dst_en = CACHE_DIR / "en_sujato" / f"{uid}_translation-en-sujato.json"
        en_tasks.append((uid, en_url, dst_en))

    print(f"   Pali root copied: {len(seg_counts)} files, {sum(seg_counts.values()):,} segments total.")

    # Parallel download of Sujato EN JSONs
    downloaded = 0
    cached = 0
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(download_file, url, dst): uid for uid, url, dst in en_tasks}
        for fut in as_completed(futs):
            res = fut.result()
            if res.startswith("DOWNLOADED"):
                downloaded += 1
            else:
                cached += 1
    print(f"   Sujato EN JSONs: {downloaded} downloaded, {cached} cached.")

    # Non-destructively merge into translation_state.json
    if STATE_PATH.exists():
        state = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    else:
        state = {"version": "1.1", "batches": {}, "suttas": {}}
    state["version"] = "1.1"
    state.setdefault("batches", {})
    state.setdefault("suttas", {})

    added_suttas = 0
    for uid, meta in selected_suttas.items():
        if uid not in state["suttas"]:
            state["suttas"][uid] = {
                "code": meta["code"],
                "phase": meta.get("phase", "phase1a"),
                "book": meta.get("book", ""),
                "status": "PENDING",
                "batches": SUTTA_TO_BATCHES.get(uid, []),
            }
            added_suttas += 1

    added_batches = 0
    for bid, bmeta in ALL_BATCHES.items():
        bphase = bmeta.get("phase", "")
        if (
            args.phase != "all"
            and bphase != args.phase
            and not (args.phase == "phase1d" and bphase in ("phase1d1", "phase1d2"))
            and not (args.phase == "phase2" and bphase in ("phase2a", "phase2b", "phase2c", "phase2d", "phase2e", "phase2f", "phase2g", "phase2h"))
        ):
            continue
        if bid not in state["batches"]:
            total_segs = 0
            uids = []
            for sl in bmeta["slices"]:
                u = sl["uid"]
                uids.append(u)
                n = seg_counts.get(u)
                if n is None:
                    p = CACHE_DIR / "pali_root" / f"{u}_root-pli-ms.json"
                    n = len(json.loads(p.read_text(encoding="utf-8")))
                s_idx = sl.get("start", 0)
                e_idx = sl.get("end") if sl.get("end") is not None else n
                total_segs += e_idx - s_idx

            state["batches"][bid] = {
                "uid": uids[0] if len(uids) == 1 else f"{bmeta['book']}({len(uids)} files)",
                "uids": uids,
                "phase": bmeta.get("phase", "phase1a"),
                "book": bmeta.get("book", ""),
                "label": bmeta["label"],
                "start": 0,
                "end": total_segs,
                "status": "PENDING",
                "t1_compaction_ok": None,
                "gate1_passed": None,
                "r1_compaction_ok": None,
                "t2_compaction_ok": None,
                "gate2_passed": None,
                "final_sha256": None,
            }
            added_batches += 1

    STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"3. Updated {STATE_PATH.name} (+{added_suttas} suttas, +{added_batches} batches).")

    if not TM_PATH.exists():
        TM_PATH.write_text(json.dumps({"version": "1.1", "exact_matches": {}}, ensure_ascii=False, indent=2), encoding="utf-8")

    print("ALL RESOURCES READY.")


if __name__ == "__main__":
    main()
