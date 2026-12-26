"""Progress dashboard, SHA-256 verification, and Canonical TM updater."""
import argparse
import hashlib
import json
from pathlib import Path
from config import BATCHES_DIR, STATE_PATH, TM_PATH


def update_tm_from_audited_batches() -> int:
    state = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    tm = json.loads(TM_PATH.read_text(encoding="utf-8")) if TM_PATH.exists() else {"version": "1.0", "exact_matches": {}}
    exact = tm.setdefault("exact_matches", {})
    added = 0
    for bid, binfo in state.get("batches", {}).items():
        if binfo.get("status") not in ("AUDITED", "PUBLISHED"):
            continue
        bdir = BATCHES_DIR / bid
        pali = json.loads((bdir / "pali_root.json").read_text(encoding="utf-8"))
        final_vi = json.loads((bdir / f"{bid}_final.json").read_text(encoding="utf-8"))
        for k, p_val in pali.items():
            p_clean = p_val.strip()
            v_clean = final_vi.get(k, "").strip()
            # Store meaningful full canonical clauses (>= 20 chars)
            if len(p_clean) >= 20 and v_clean and p_clean not in exact:
                exact[p_clean] = v_clean
                added += 1
    TM_PATH.write_text(json.dumps(tm, ensure_ascii=False, indent=2), encoding="utf-8")
    return added


def print_status() -> None:
    state = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    print("=== TRANSLATION PIPELINE STATUS ===")
    for bid, info in state["batches"].items():
        sha = (info.get("final_sha256") or "-")[:12]
        print(
            f"  {bid:12s} | status={info['status']:10s} | "
            f"T1_0C={str(info.get('t1_compaction_ok')):5s} | G1={str(info.get('gate1_passed')):5s} | "
            f"R1_0C={str(info.get('r1_compaction_ok')):5s} | T2_0C={str(info.get('t2_compaction_ok')):5s} | "
            f"G2={str(info.get('gate2_passed')):5s} | sha={sha}"
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sync-tm", action="store_true", help="Ingest audited batches into canonical_tm.json")
    args = parser.parse_args()
    if args.sync_tm:
        added = update_tm_from_audited_batches()
        print(f"[TM SYNC] Added {added} canonical segments to {TM_PATH.name}")
    print_status()


if __name__ == "__main__":
    main()
