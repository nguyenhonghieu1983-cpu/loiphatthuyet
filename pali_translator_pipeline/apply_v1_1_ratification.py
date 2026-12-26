"""Apply user-ratified Constitution v1.1 (100% 'sinh' orthography + familiar canonical names) to Pilot GD0 final JSONs and audit logs."""
import json
import re
from pathlib import Path
from config import AUDIT_LOGS_DIR, BATCHES_DIR, PILOT_SUTTAS, TM_PATH

FAMILIAR_REPLACEMENTS = [
    ("giữa Rājagaha và Nāḷandā", "giữa thành Vương Xá và Nāḷandā"),
    ("cõi trời Ābhassara", "cõi trời Quang Âm"),
    ("chúng trời Ābhassara", "chúng trời Quang Âm"),
    ("gọi là Asaññasattā.", "gọi là chư Thiên Vô Tưởng."),
    ("ở Bārāṇasī,", "ở Ba-la-nại,"),
    ("chư Thiên Cātumahārājikā", "chư Thiên cõi Tứ Thiên Vương"),
    ("chư Thiên Tāvatiṁsā", "chư Thiên cõi Đao Lợi"),
    ("chư Thiên Yāmā", "chư Thiên cõi Dạ-ma"),
    ("chư Thiên Tusitā", "chư Thiên cõi Đâu-suất"),
    ("chư Thiên Nimmānaratī", "chư Thiên cõi Hóa Lạc"),
    ("chư Thiên Paranimmitavasavattī", "chư Thiên cõi Tha Hóa Tự Tại"),
]


def normalize_text(text: str) -> str:
    out = text
    for old, new in FAMILIAR_REPLACEMENTS:
        out = out.replace(old, new)
    # Standardize orthography: sanh -> sinh, Sanh -> Sinh, nhứt -> nhất
    out = re.sub(r"\bsanh\b", "sinh", out)
    out = re.sub(r"\bSanh\b", "Sinh", out)
    out = re.sub(r"\bnhứt\b", "nhất", out)
    out = re.sub(r"\bNhứt\b", "Nhất", out)
    return out


def main() -> None:
    total_changed = 0
    for uid, meta in PILOT_SUTTAS.items():
        for b in meta["batches"]:
            bid = b["batch_id"]
            fpath = BATCHES_DIR / bid / f"{bid}_final.json"
            data = json.loads(fpath.read_text(encoding="utf-8"))
            changed_keys = []
            for k, v in data.items():
                nv = normalize_text(v)
                if nv != v:
                    data[k] = nv
                    changed_keys.append(k)
            if changed_keys:
                fpath.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
                total_changed += len(changed_keys)

            # Update audit_log with v1.1 ratification note & update diff_notes/phil_notes text if needed
            lpath = AUDIT_LOGS_DIR / f"{bid}_audit_log.json"
            if lpath.exists():
                log = json.loads(lpath.read_text(encoding="utf-8"))
                log["constitution_v1_1_ratification"] = {
                    "applied_at": "2026-12-20",
                    "rules": [
                        "evam_me_sutam: 'Tôi đã nghe như vầy:' (giữ nguyên)",
                        "proper_noun_policy: dùng tên Việt/Hán-Việt đúng và quen thuộc (Vương Xá, Ba-la-nại, Tứ Thiên Vương, Đao Lợi, Dạ-ma, Đâu-suất, Hóa Lạc, Tha Hóa Tự Tại, Quang Âm, Vô Tưởng)",
                        "orthography_policy: 100% chuẩn chính tả 'sinh' (bỏ phương ngữ 'sanh')",
                    ],
                    "segments_updated": len(changed_keys),
                }
                # Update any stale diff_notes_updates about sn56.11:12.3/12.2 so report stays 100% accurate
                for item in log.get("diff_notes_updates", []):
                    if item.get("seg_id") == "sn56.11:12.3":
                        item["reason"] = (
                            "Thống nhất 100% chuỗi 6 cõi trời Dục giới theo tên Hán-Việt quen thuộc và chuẩn mực "
                            "(Tứ Thiên Vương, Đao Lợi, Dạ-ma, Đâu-suất, Hóa Lạc, Tha Hóa Tự Tại), sửa lỗi dấu sai 'Yàmà/Tusità' "
                            "và bảo toàn nguyên văn Pāli ngay ở dòng song ngữ 1–1."
                        )
                    elif item.get("seg_id") == "sn56.11:12.2":
                        item["reason"] = (
                            "Hiệu đính cốt lõi 'appaṭivattiyaṁ' = 'không thể bị quay ngược lại', chuẩn hóa số ít 'devena' = 'vị Thiên', "
                            "dùng địa danh quen thuộc 'Ba-la-nại' kết hợp 'Isipatana, Vườn Nai' (đồng bộ 12.4 và 12.11)."
                        )
                    elif item.get("seg_id") == "dn1:1.1.2":
                        item["reason"] = (
                            "Dùng tên quen thuộc 'thành Vương Xá' (Rājagaha) và chuẩn hóa dấu phụ Pāli quốc tế cho 'Nāḷandā' "
                            "(sửa lỗi dấu sai 'Nalandà' ở bản cũ)."
                        )
                lpath.write_text(json.dumps(log, ensure_ascii=False, indent=2), encoding="utf-8")

            # Also update T1 diff_notes text if stale on dn1:1.1.2 / sn56.11:12.3
            t1_dpath = BATCHES_DIR / bid / f"{bid}_diff_notes.json"
            if t1_dpath.exists():
                t1d = json.loads(t1_dpath.read_text(encoding="utf-8"))
                items = t1d["notes"] if isinstance(t1d, dict) and isinstance(t1d.get("notes"), list) else (t1d if isinstance(t1d, list) else [])
                for item in items:
                    if isinstance(item, dict) and item.get("seg_id") == "dn1:1.1.2":
                        item["reason"] = "Dùng tên quen thuộc 'thành Vương Xá' (Rājagaha) và chuẩn hóa chính tả Pāli đủ dấu phụ cho 'Nāḷandā' (sửa lỗi dấu sai 'Nalandà')."
                t1_dpath.write_text(json.dumps(t1d, ensure_ascii=False, indent=2), encoding="utf-8")

            print(f"[PATCHED v1.1] {bid:12s}: {len(changed_keys):2d} segments harmonized")

    # Reset canonical_tm.json so sync-tm rebuilds it cleanly 100% with v1.1 ratified text (zero 'sanh')
    TM_PATH.write_text(json.dumps({"version": "1.1-LOCKED", "exact_matches": {}}, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"TOTAL SEGMENTS HARMONIZED: {total_changed} | Reset canonical_tm.json for clean v1.1 rebuild.")


if __name__ == "__main__":
    main()
