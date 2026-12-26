"""Prepare micro-batch input packets (Chot chan 2) and blind R1 audit packets (Chot chan 5)."""
import argparse
import json
import re
from pathlib import Path
from config import ALL_BATCHES, ALL_SUTTAS, BATCHES_DIR, CACHE_DIR, GLOSSARY_PATH, TM_PATH


def load_ncped() -> dict[str, list[dict]]:
    ncped_path = CACHE_DIR / "dict" / "pli2en_ncped.json"
    entries = json.loads(ncped_path.read_text(encoding="utf-8"))
    index: dict[str, list[dict]] = {}
    for item in entries:
        w = item.get("entry", "").strip().lower()
        if w:
            index.setdefault(w, []).append(
                {"grammar": item.get("grammar", ""), "definition": item.get("definition", "")}
            )
    return index


def strip_md_frontmatter_and_nav(md_text: str) -> str:
    text = re.sub(r"^---\s*\n.*?\n---\s*\n", "", md_text, flags=re.DOTALL)
    lines = []
    for line in text.splitlines():
        if line.startswith("[📚 Mục lục") or line.startswith("### Thông tin bản dịch"):
            continue
        lines.append(line)
    return "\n".join(lines).strip()


def lookup_pali_words(pali_segments: dict[str, str], ncped: dict[str, list[dict]]) -> dict[str, str]:
    """Lookup non-trivial Pali words and stem prefixes in local NCPED dictionary."""
    stop = {
        "ca", "vā", "ti", "kho", "pana", "hi", "eva", "te", "me", "so", "sā", "taṁ",
        "yaṁ", "yo", "yā", "ye", "na", "no", "nu", "pi", "pe", "idha", "atha", "tatra",
        "iti", "evaṁ", "ekaṁ", "hoti", "honti", "hotu", "imā", "imaṁ", "ayaṁ", "idaṁ",
    }
    tokens = set()
    for text in pali_segments.values():
        for tok in re.findall(r"[a-zA-ZāīūṅñṭḍṇḷṁĀĪŪṄÑṬḌṆḶṀ]+", text):
            lw = tok.lower()
            if len(lw) >= 4 and lw not in stop:
                tokens.add(lw)

    found: dict[str, str] = {}
    for tok in sorted(tokens):
        hits = None
        matched_key = tok
        if tok in ncped:
            hits = ncped[tok]
        else:
            for suf in ("ssa", "ena", "āya", "āni", "ehi", "esu", "ānaṁ", "ānam", "ṁ", "aṁ", "o", "ā", "e", "i", "ī", "u"):
                if tok.endswith(suf) and len(tok) - len(suf) >= 4:
                    cand = tok[: -len(suf)]
                    for stem in (cand, cand + "a", cand + "ā", cand + "i"):
                        if stem in ncped:
                            hits = ncped[stem]
                            matched_key = stem
                            break
                    if hits:
                        break
        if hits:
            defs = "; ".join(
                f"({h['grammar']}) {h['definition']}" if h["grammar"] else str(h["definition"])
                for h in hits[:2]
            )
            if len(defs) > 220:
                defs = defs[:217] + "..."
            found[tok if matched_key == tok else f"{tok} -> {matched_key}"] = defs
    return found


def seg_kind_tag(tpl: str) -> str:
    if "<h1" in tpl:
        return "[H1]"
    if "<h2" in tpl:
        return "[H2]"
    if "<h3" in tpl or "<h4" in tpl:
        return "[H3]"
    if "verse-line" in tpl:
        return "[KỆ]"
    if "division" in tpl or "subdivision" in tpl:
        return "[TIÊU ĐỀ BỘ]"
    if "endsection" in tpl or "endsutta" in tpl or "endbook" in tpl:
        return "[KẾT]"
    return "[VĂN]"


def prepare_one_batch(batch_id: str, ncped: dict[str, list[dict]], tm_exact: dict[str, str]) -> None:
    bmeta = ALL_BATCHES[batch_id]
    pali_batch: dict[str, str] = {}
    en_batch: dict[str, str] = {}
    html_batch: dict[str, str] = {}
    mc_parts: list[str] = []
    uids: list[str] = []

    for sl in bmeta["slices"]:
        uid = sl["uid"]
        uids.append(uid)
        smeta = ALL_SUTTAS[uid]
        pali_full = json.loads((CACHE_DIR / "pali_root" / f"{uid}_root-pli-ms.json").read_text(encoding="utf-8"))
        en_full = json.loads((CACHE_DIR / "en_sujato" / f"{uid}_translation-en-sujato.json").read_text(encoding="utf-8"))
        html_full = json.loads((CACHE_DIR / "pali_html" / f"{uid}_html.json").read_text(encoding="utf-8"))

        all_keys = list(pali_full.keys())
        s_idx = sl.get("start", 0)
        e_idx = sl.get("end") if sl.get("end") is not None else len(all_keys)
        keys = all_keys[s_idx:e_idx]
        for k in keys:
            pali_batch[k] = pali_full[k]
            en_batch[k] = en_full.get(k, "")
            html_batch[k] = html_full.get(k, "<p>{}</p>")

        mc_path = smeta["vi_mc_md"]
        if mc_path.exists():
            mc_body = strip_md_frontmatter_and_nav(mc_path.read_text(encoding="utf-8"))
            mc_parts.append(f"<!-- === {uid} ({smeta['code']} — {smeta['vi_title_canon']}) === -->\n{mc_body}")

    keys = list(pali_batch.keys())
    tm_hits = {k: tm_exact[v.strip()] for k, v in pali_batch.items() if v.strip() in tm_exact}
    dict_hits = lookup_pali_words(pali_batch, ncped)

    bdir = BATCHES_DIR / batch_id
    bdir.mkdir(parents=True, exist_ok=True)

    (bdir / "meta.json").write_text(
        json.dumps(
            {
                "batch_id": batch_id,
                "phase": bmeta.get("phase", "phase1a"),
                "book": bmeta.get("book", ""),
                "uids": uids,
                "label": bmeta["label"],
                "segment_count": len(keys),
                "first_key": keys[0],
                "last_key": keys[-1],
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    (bdir / "pali_root.json").write_text(json.dumps(pali_batch, ensure_ascii=False, indent=2), encoding="utf-8")
    (bdir / "en_sujato.json").write_text(json.dumps(en_batch, ensure_ascii=False, indent=2), encoding="utf-8")
    (bdir / "html_tpl.json").write_text(json.dumps(html_batch, ensure_ascii=False, indent=2), encoding="utf-8")
    (bdir / "dict_lookup.json").write_text(json.dumps(dict_hits, ensure_ascii=False, indent=2), encoding="utf-8")
    (bdir / "tm_matches.json").write_text(json.dumps(tm_hits, ensure_ascii=False, indent=2), encoding="utf-8")
    (bdir / "vi_minh_chau_ref.md").write_text("\n\n---\n\n".join(mc_parts), encoding="utf-8")

    lines = [
        f"# BATCH PACKET: {batch_id} — {bmeta['label']}",
        f"- Included suttas/vaggas: {', '.join(uids)}",
        f"- Total segments: {len(keys)} (`{keys[0]}` .. `{keys[-1]}`)",
        f"- Canonical TM hits: {len(tm_hits)}",
        f"- NCPED dictionary entries pre-looked-up: {len(dict_hits)} (see `dict_lookup.json`)",
        f"- Locked Glossary (v1.1.0-LOCKED): `{GLOSSARY_PATH}`",
        "",
        "## Segments (`seg_id` | Loại | Pāli Mahāsaṅgīti | EN Sujato reference)",
        "",
    ]
    for k in keys:
        p = pali_batch[k].strip()
        e = en_batch[k].strip()
        tag = seg_kind_tag(html_batch[k])
        tm_tag = f" | [TM]: {tm_hits[k]}" if k in tm_hits else ""
        lines.append(f"- `{k}` {tag}")
        lines.append(f"  - **Pāli:** {p}")
        lines.append(f"  - **EN:** {e}{tm_tag}")
    (bdir / "t1_packet.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"  [PREPARED] {batch_id:10s}: {len(keys):3d} segs | {len(uids)} files | {len(dict_hits):3d} dict | {len(tm_hits):2d} TM")


def build_blind_r1_packet(batch_id: str) -> None:
    bdir = BATCHES_DIR / batch_id
    pali = json.loads((bdir / "pali_root.json").read_text(encoding="utf-8"))
    html_path = bdir / "html_tpl.json"
    html_tpl = json.loads(html_path.read_text(encoding="utf-8")) if html_path.exists() else {}
    t1_path = bdir / f"{batch_id}_t1.json"
    if not t1_path.exists():
        raise FileNotFoundError(f"Missing T1 output: {t1_path}")
    t1 = json.loads(t1_path.read_text(encoding="utf-8"))

    # Strictly blind: ONLY seg_id, kind, pali, vi_t1 (NO diff_notes, NO Sujato EN, NO Minh Chau!)
    blind_rows = []
    for k in pali.keys():
        blind_rows.append(
            {
                "seg_id": k,
                "kind": seg_kind_tag(html_tpl.get(k, "<p>{}</p>")),
                "pali": pali[k].strip(),
                "vi_t1": t1.get(k, "").strip(),
            }
        )

    out_json = bdir / "r1_blind_packet.json"
    out_json.write_text(json.dumps(blind_rows, ensure_ascii=False, indent=2), encoding="utf-8")

    md_lines = [
        f"# BLIND ADVERSARIAL AUDIT PACKET (R1): {batch_id}",
        "- **CHỈ GỒM:** `seg_id` | Loại | `Pāli gốc (Mahāsaṅgīti)` | `Bản dịch T1`.",
        "- Tuyệt đối KHÔNG đính kèm lời giải trình của T1, bản tiếng Anh hay bản tiếng Việt cũ.",
        "",
    ]
    for row in blind_rows:
        md_lines.append(f"- `{row['seg_id']}` {row['kind']}")
        md_lines.append(f"  - **Pāli:** {row['pali']}")
        md_lines.append(f"  - **VI (T1):** {row['vi_t1']}")
    (bdir / "r1_blind_packet.md").write_text("\n".join(md_lines), encoding="utf-8")
    print(f"  [BLIND R1 PACKET] {batch_id}: {len(blind_rows)} segments written to r1_blind_packet.md/.json")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", type=str, help="Prepare all batches in a phase (e.g. phase2h, phase3_01, all)")
    parser.add_argument("--all", action="store_true", help="Prepare all batches across all phases")
    parser.add_argument("--batch", type=str, help="Prepare one specific batch_id")
    parser.add_argument("--blind-r1", type=str, help="Generate blind R1 packet for a batch_id after T1 + Gate 1")
    args = parser.parse_args()

    if args.blind_r1:
        build_blind_r1_packet(args.blind_r1)
        return

    ncped = load_ncped()
    tm_data = json.loads(TM_PATH.read_text(encoding="utf-8")) if TM_PATH.exists() else {"exact_matches": {}}
    tm_exact = tm_data.get("exact_matches", {})

    for bid, bmeta in ALL_BATCHES.items():
        bphase = bmeta.get("phase", "")
        phase_match = args.phase and (
            args.phase == "all"
            or bphase == args.phase
            or (args.phase == "phase1d" and bphase in ("phase1d1", "phase1d2"))
            or (args.phase == "phase2" and bphase in ("phase2a", "phase2b", "phase2c", "phase2d", "phase2e", "phase2f", "phase2g", "phase2h"))
        )
        if args.all or args.batch == bid or phase_match:
            prepare_one_batch(bid, ncped, tm_exact)


if __name__ == "__main__":
    main()
