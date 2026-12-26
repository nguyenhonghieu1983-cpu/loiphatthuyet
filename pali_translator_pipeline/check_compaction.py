"""Zero-Compaction Handoff Gate (Chot chan 6 & User Global Rule).
Inspects a subagent's transcript.jsonl to verify 0% context compaction occurred.
"""
import argparse
import json
import sys
from pathlib import Path
from config import STATE_PATH

BRAIN_ROOT = Path(r"C:\Users\hieun\.gemini\antigravity\brain")
COMPACTION_MARKERS = [
    "# Browser Session Checkpoint",
    "context_compaction",
    "compaction_summary",
    "conversation was compacted",
    "Conversation compacted",
    "<compaction",
    "\"type\":\"compaction\"",
    "\"type\": \"compaction\"",
]


def check_transcript(conv_id: str) -> dict:
    logs_dir = BRAIN_ROOT / conv_id / ".system_generated" / "logs"
    t_path = logs_dir / "transcript.jsonl"
    if not t_path.exists():
        return {"conv_id": conv_id, "found": False, "compaction_free": False, "reason": f"Missing {t_path}"}

    hits = []
    line_count = 0
    for idx, line in enumerate(t_path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        line_count += 1
        low = line.lower()
        for m in COMPACTION_MARKERS:
            if m.lower() in low:
                # Ignore occurrences inside our own prompt instructions mentioning the rule name
                if "zero-compaction" in low or "compaction_markers" in low or "check_compaction" in low:
                    continue
                hits.append({"line": idx, "marker": m, "preview": line[:160]})
    return {
        "conv_id": conv_id,
        "found": True,
        "lines": line_count,
        "compaction_free": len(hits) == 0,
        "hits": hits,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--conv-id", required=True, help="Subagent conversationId")
    parser.add_argument("--batch", type=str, help="Optional batch_id to record result in translation_state.json")
    parser.add_argument("--role", type=str, choices=["t1", "r1", "t2"], help="Subagent role (t1/r1/t2)")
    args = parser.parse_args()

    res = check_transcript(args.conv_id)
    if args.batch and args.role and STATE_PATH.exists():
        state = json.loads(STATE_PATH.read_text(encoding="utf-8"))
        if args.batch in state.get("batches", {}):
            state["batches"][args.batch][f"{args.role}_compaction_ok"] = res["compaction_free"]
            state["batches"][args.batch][f"{args.role}_conv_id"] = args.conv_id
            STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")

    status = "PASS (0% COMPACTION)" if res["compaction_free"] else "FAIL (COMPACTION DETECTED OR MISSING)"
    print(f"[ZERO-COMPACTION GATE] conv={args.conv_id} | {status} | lines={res.get('lines', 0)}")
    if not res["compaction_free"]:
        print(json.dumps(res, ensure_ascii=False, indent=2))
        sys.exit(1)


if __name__ == "__main__":
    main()
