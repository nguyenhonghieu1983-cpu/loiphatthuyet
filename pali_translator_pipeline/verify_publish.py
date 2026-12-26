"""Post-Publish Read-Back Verification across Bilara JSON, Bilingual HTML, DOCX (Individual & Book),
Markdown AI, Hygiene/Orthography v1.1.0-LOCKED, and Zero-Compaction State."""
import argparse
import json
import re
from docx import Document
from config import (
    ALL_BATCHES,
    ALL_SUTTAS,
    AN_V1_BATCH_IDS,
    AN_V1_UIDS,
    AN_V2_BATCH_IDS,
    AN_V2_UIDS,
    AN_V3_BATCH_IDS,
    AN_V3_UIDS,
    AN_V4_BATCH_IDS,
    AN_V4_UIDS,
    AN_V5_BATCH_IDS,
    AN_V5_UIDS,
    AN_V6_BATCH_IDS,
    AN_V6_UIDS,
    CACHE_DIR,
    DN_V1_BATCH_IDS,
    DN_V1_UIDS,
    DN_V2_BATCH_IDS,
    DN_V2_UIDS,
    DN_V3_BATCH_IDS,
    DN_V3_UIDS,
    MN_V1_BATCH_IDS,
    MN_V1_UIDS,
    MN_V2_BATCH_IDS,
    MN_V2_UIDS,
    MN_V3_BATCH_IDS,
    MN_V3_UIDS,
    PHASE1A_BATCHES,
    PHASE1A_SUTTAS,
    PHASE1B_BATCHES,
    PHASE1B_SUTTAS,
    PHASE1C_BATCHES,
    PHASE1C_SUTTAS,
    PHASE1D_BATCHES,
    PHASE1D_SUTTAS,
    PILOT_SUTTAS,
    PUBLISH_AN_V1_DIR,
    PUBLISH_AN_V2_DIR,
    PUBLISH_AN_V3_DIR,
    PUBLISH_AN_V4_DIR,
    PUBLISH_AN_V5_DIR,
    PUBLISH_AN_V6_DIR,
    PUBLISH_DHP_DIR,
    PUBLISH_DIR,
    PUBLISH_DN_V1_DIR,
    PUBLISH_DN_V2_DIR,
    PUBLISH_DN_V3_DIR,
    PUBLISH_GD1_DIR,
    PUBLISH_GD2_DIR,
    PUBLISH_GD3_DIR,
    PUBLISH_GD4_DIR,
    PUBLISH_GD5_DIR,
    PUBLISH_ITI_DIR,
    PUBLISH_KP_DIR,
    PUBLISH_MN_V1_DIR,
    PUBLISH_MN_V2_DIR,
    PUBLISH_MN_V3_DIR,
    PUBLISH_SN_V1_DIR,
    PUBLISH_SN_V2_DIR,
    PUBLISH_SN_V3_DIR,
    PUBLISH_SN_V4_DIR,
    PUBLISH_SN_V5_DIR,
    PUBLISH_SNP_DIR,
    PUBLISH_THAG_DIR,
    PUBLISH_THIG_DIR,
    PUBLISH_GD6_DIR,
    PROJECT_ROOT,
    PUBLISH_UD_DIR,
    SN_V1_BATCH_IDS,
    SN_V1_UIDS,
    SN_V2_BATCH_IDS,
    SN_V2_UIDS,
    SN_V3_BATCH_IDS,
    SN_V3_UIDS,
    SN_V4_BATCH_IDS,
    SN_V4_UIDS,
    SN_V5_BATCH_IDS,
    SN_V5_UIDS,
    STATE_PATH,
    THAG_BATCH_IDS,
    THAG_UIDS,
    THIG_BATCH_IDS,
    THIG_UIDS,
    UD_BOOK_UIDS,
)


def verify_sutta(uid: str, pub_dir_override=None) -> int:
    meta = ALL_SUTTAS[uid]
    pub_dir = pub_dir_override or meta["publish_dir"]
    pali = json.loads((CACHE_DIR / "pali_root" / f"{uid}_root-pli-ms.json").read_text(encoding="utf-8"))
    vi_path = pub_dir / "Bilara_JSON" / f"{uid}_translation-vi-chuan.json"
    vi = json.loads(vi_path.read_text(encoding="utf-8"))
    assert list(vi.keys()) == list(pali.keys()), f"Bilara key mismatch in {uid}"
    assert all(isinstance(v, str) and v.strip() for v in vi.values()), f"Empty segment in {uid}"

    # Constitution v1.1.0-LOCKED hygiene & quote balance check on final JSON
    for k, v in vi.items():
        assert not re.search(r"\b[Ss]anh\b", v), f"Found forbidden 'sanh' in {k}: {v}"
        assert not re.search(r"\b[Nn]hứt\b", v), f"Found forbidden 'nhứt' in {k}: {v}"
        assert not re.search(r"[Tt]ỳ[\s-]kheo", v), f"Found forbidden 'Tỳ-kheo' in {k}: {v}"
        assert "\u00d0" not in v, f"Found Icelandic ETH 'Ð' in {k}: {v}"
        assert "?utm_source=" not in v, f"Found utm_source in {k}"
        assert '"' not in v and "'" not in v, f"Found straight quote in {k}: {v}"

    if pub_dir in (PUBLISH_DN_V3_DIR, PUBLISH_MN_V1_DIR, PUBLISH_MN_V2_DIR, PUBLISH_MN_V3_DIR, PUBLISH_SN_V1_DIR, PUBLISH_SN_V2_DIR, PUBLISH_SN_V3_DIR, PUBLISH_SN_V4_DIR, PUBLISH_SN_V5_DIR, PUBLISH_AN_V1_DIR, PUBLISH_AN_V2_DIR, PUBLISH_AN_V3_DIR, PUBLISH_AN_V4_DIR, PUBLISH_AN_V5_DIR, PUBLISH_AN_V6_DIR, PUBLISH_THAG_DIR, PUBLISH_THIG_DIR):
        full_vi = "\n".join(vi.values())
        assert full_vi.count("\u201c") == full_vi.count("\u201d"), (
            f"Unbalanced double curly quotes in {uid}: {full_vi.count(chr(0x201c))} vs {full_vi.count(chr(0x201d))}"
        )
        assert full_vi.count("\u2018") == full_vi.count("\u2019"), (
            f"Unbalanced single curly quotes in {uid}: {full_vi.count(chr(0x2018))} vs {full_vi.count(chr(0x2019))}"
        )

    # Verify HTML
    h_path = pub_dir / "HTML_Song_Ngu" / f"{uid}_Song_Ngu_Pali_Viet.html"
    h_txt = h_path.read_text(encoding="utf-8")
    first_k, last_k = list(pali.keys())[0], list(pali.keys())[-1]
    assert f'id="seg-{first_k}"' in h_txt and f'id="seg-{last_k}"' in h_txt, f"HTML missing boundary segments in {uid}"
    assert "So sánh HT. Thích Minh Châu" in h_txt
    assert "?utm_source=" not in h_txt

    # Verify both DOCX files via python-docx read-back
    for kind in ("Song_Ngu_Pali_Viet", "Thuan_Viet"):
        dpath = pub_dir / "Word_DOCX" / f"{uid}_{kind}.docx"
        doc = Document(str(dpath))
        assert len(doc.paragraphs) >= len(pali), f"DOCX too short: {dpath}"

    # Verify both Markdown files
    for kind in ("Song_Ngu_Pali_Viet", "Thuan_Viet"):
        mpath = pub_dir / "Markdown_AI" / f"{uid}_{kind}.md"
        m_txt = mpath.read_text(encoding="utf-8")
        assert len(m_txt) > 150 and "?utm_source=" not in m_txt
        if pub_dir in (PUBLISH_DN_V3_DIR, PUBLISH_MN_V1_DIR, PUBLISH_MN_V2_DIR, PUBLISH_MN_V3_DIR, PUBLISH_SN_V1_DIR, PUBLISH_SN_V2_DIR, PUBLISH_SN_V3_DIR, PUBLISH_SN_V4_DIR, PUBLISH_SN_V5_DIR, PUBLISH_AN_V1_DIR, PUBLISH_AN_V2_DIR, PUBLISH_AN_V3_DIR, PUBLISH_AN_V4_DIR, PUBLISH_AN_V5_DIR, PUBLISH_AN_V6_DIR, PUBLISH_THAG_DIR, PUBLISH_THIG_DIR):
            assert "\u00d0" not in m_txt, f"Found 'Ð' in {mpath.name}"
            assert not re.search(r"\b[Ss]anh\b", m_txt), f"Found 'sanh' in {mpath.name}"
            assert not re.search(r"\b[Nn]hứt\b", m_txt), f"Found 'nhứt' in {mpath.name}"
            assert not re.search(r"[Tt]ỳ[\s-]kheo", m_txt), f"Found 'Tỳ-kheo' in {mpath.name}"

    return len(vi)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=["pilot", "phase1a", "phase1b", "phase1c", "phase1d", "phase2_v1", "phase2_v2", "phase2_v3", "phase3_v1", "phase3_v2", "phase3_v3", "phase4_v1", "phase4_v2", "phase4_v3", "phase4_v4", "phase4_v5", "phase5_v1", "phase5_v2", "phase5_v3", "phase5_v4", "phase5_v5", "phase5_v6", "phase6_thag", "phase6_thig", "all"], default="all")
    args = parser.parse_args()

    state = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    if args.phase == "pilot":
        targets = [(u, None) for u in PILOT_SUTTAS.keys()]
    elif args.phase == "phase1a":
        targets = [(u, None) for u in PHASE1A_SUTTAS.keys()]
    elif args.phase == "phase1b":
        targets = [(u, PUBLISH_UD_DIR) for u in UD_BOOK_UIDS]
    elif args.phase == "phase1c":
        targets = [(u, None) for u in PHASE1C_SUTTAS.keys()]
    elif args.phase == "phase1d":
        targets = [(u, None) for u in PHASE1D_SUTTAS.keys()]
    elif args.phase == "phase2_v1":
        targets = [(u, PUBLISH_DN_V1_DIR) for u in DN_V1_UIDS]
    elif args.phase == "phase2_v2":
        targets = [(u, PUBLISH_DN_V2_DIR) for u in DN_V2_UIDS]
    elif args.phase == "phase2_v3":
        targets = [(u, PUBLISH_DN_V3_DIR) for u in DN_V3_UIDS]
    elif args.phase == "phase3_v1":
        targets = [(u, PUBLISH_MN_V1_DIR) for u in MN_V1_UIDS]
    elif args.phase == "phase3_v2":
        targets = [(u, PUBLISH_MN_V2_DIR) for u in MN_V2_UIDS]
    elif args.phase == "phase3_v3":
        targets = [(u, PUBLISH_MN_V3_DIR) for u in MN_V3_UIDS]
    elif args.phase == "phase4_v1":
        targets = [(u, PUBLISH_SN_V1_DIR) for u in SN_V1_UIDS]
    elif args.phase == "phase4_v2":
        targets = [(u, PUBLISH_SN_V2_DIR) for u in SN_V2_UIDS]
    elif args.phase == "phase4_v3":
        targets = [(u, PUBLISH_SN_V3_DIR) for u in SN_V3_UIDS]
    elif args.phase == "phase4_v4":
        targets = [(u, PUBLISH_SN_V4_DIR) for u in SN_V4_UIDS]
    elif args.phase == "phase4_v5":
        targets = [(u, PUBLISH_SN_V5_DIR) for u in SN_V5_UIDS]
    elif args.phase == "phase5_v1":
        targets = [(u, PUBLISH_AN_V1_DIR) for u in AN_V1_UIDS]
    elif args.phase == "phase5_v2":
        targets = [(u, PUBLISH_AN_V2_DIR) for u in AN_V2_UIDS]
    elif args.phase == "phase5_v3":
        targets = [(u, PUBLISH_AN_V3_DIR) for u in AN_V3_UIDS]
    elif args.phase == "phase5_v4":
        targets = [(u, PUBLISH_AN_V4_DIR) for u in AN_V4_UIDS]
    elif args.phase == "phase5_v5":
        targets = [(u, PUBLISH_AN_V5_DIR) for u in AN_V5_UIDS]
    elif args.phase == "phase5_v6":
        targets = [(u, PUBLISH_AN_V6_DIR) for u in AN_V6_UIDS]
    elif args.phase == "phase6_thag":
        targets = [(u, PUBLISH_THAG_DIR) for u in THAG_UIDS]
    elif args.phase == "phase6_thig":
        targets = [(u, PUBLISH_THIG_DIR) for u in THIG_UIDS]
    else:
        targets = (
            [(u, None) for u in PILOT_SUTTAS.keys()]
            + [(u, None) for u in PHASE1A_SUTTAS.keys()]
            + [(u, PUBLISH_UD_DIR) for u in UD_BOOK_UIDS]
            + [(u, None) for u in PHASE1C_SUTTAS.keys()]
            + [(u, None) for u in PHASE1D_SUTTAS.keys()]
            + [(u, PUBLISH_DN_V1_DIR) for u in DN_V1_UIDS]
            + [(u, PUBLISH_DN_V2_DIR) for u in DN_V2_UIDS]
            + [(u, PUBLISH_DN_V3_DIR) for u in DN_V3_UIDS]
            + [(u, PUBLISH_MN_V1_DIR) for u in MN_V1_UIDS]
            + [(u, PUBLISH_MN_V2_DIR) for u in MN_V2_UIDS]
            + [(u, PUBLISH_MN_V3_DIR) for u in MN_V3_UIDS]
            + [(u, PUBLISH_SN_V1_DIR) for u in SN_V1_UIDS]
            + [(u, PUBLISH_SN_V2_DIR) for u in SN_V2_UIDS]
            + [(u, PUBLISH_SN_V3_DIR) for u in SN_V3_UIDS]
            + [(u, PUBLISH_SN_V4_DIR) for u in SN_V4_UIDS]
            + [(u, PUBLISH_SN_V5_DIR) for u in SN_V5_UIDS]
            + [(u, PUBLISH_AN_V1_DIR) for u in AN_V1_UIDS]
            + [(u, PUBLISH_AN_V2_DIR) for u in AN_V2_UIDS]
            + [(u, PUBLISH_AN_V3_DIR) for u in AN_V3_UIDS]
            + [(u, PUBLISH_AN_V4_DIR) for u in AN_V4_UIDS]
            + [(u, PUBLISH_AN_V5_DIR) for u in AN_V5_UIDS]
            + [(u, PUBLISH_AN_V6_DIR) for u in AN_V6_UIDS]
            + [(u, PUBLISH_THAG_DIR) for u in THAG_UIDS]
            + [(u, PUBLISH_THIG_DIR) for u in THIG_UIDS]
        )

    total_segs = 0
    for uid, override in targets:
        n = verify_sutta(uid, pub_dir_override=override)
        total_segs += n
    print(f"[SUTTAS VERIFIED] {len(targets)} published sutta entries | {total_segs:,} segments | 100% Bilara 1-1 + HTML + 2xDOCX + 2xMD + v1.1 Hygiene PASS")

    if args.phase in ("phase1a", "all"):
        # Verify consolidated book DOCX and indexes
        for slug, pub_dir, expected_min in [
            ("Kp", PUBLISH_KP_DIR, 368),
            ("Dhp", PUBLISH_DHP_DIR, 2234),
        ]:
            for suffix in ("Song_Ngu_Pali_Viet", "Thuan_Viet"):
                p = pub_dir / f"{slug}_Tron_Bo_{suffix}.docx"
                doc = Document(str(p))
                assert len(doc.paragraphs) >= expected_min, f"Book DOCX too short: {p}"
            assert (pub_dir / f"00_MUC_LUC_{slug.upper()}.html").exists()
            assert (pub_dir / f"00_MUC_LUC_{slug.upper()}.md").exists()
        print("[BOOK BUNDLES VERIFIED] Kp & Dhp consolidated DOCX (Song ngu + Thuan Viet) + HTML/MD Indexes PASS")

        # Verify Phase 1A report
        rep_path = PUBLISH_GD1_DIR / "BAO_CAO_KIEM_DINH_PHIEN_1A_KP_DHP.md"
        rep_txt = rep_path.read_text(encoding="utf-8")
        empty_reasons = [
            ln for ln in rep_txt.splitlines()
            if ln.startswith("| `") and ln.rstrip().endswith("|  |")
        ]
        assert not empty_reasons, f"Empty reason cells in Phase 1A report: {empty_reasons[:5]}"

        # Verify 12/12 Phase 1A batches 0% compaction + Gate 1 & 2 PASS
        for bid in PHASE1A_BATCHES.keys():
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
        print("[STATE VERIFIED] 12/12 Phase 1A batches | 36/36 subagents 0% compaction | 12/12 Gate 1 & Gate 2 PASS")

        # Spot checks on famous Kp & Dhp verses
        kp5 = json.loads((PUBLISH_KP_DIR / "Bilara_JSON" / "kp5_translation-vi-chuan.json").read_text(encoding="utf-8"))
        kp9 = json.loads((PUBLISH_KP_DIR / "Bilara_JSON" / "kp9_translation-vi-chuan.json").read_text(encoding="utf-8"))
        dhp1 = json.loads((PUBLISH_DHP_DIR / "Bilara_JSON" / "dhp1-20_translation-vi-chuan.json").read_text(encoding="utf-8"))
        dhp183 = json.loads((PUBLISH_DHP_DIR / "Bilara_JSON" / "dhp179-196_translation-vi-chuan.json").read_text(encoding="utf-8"))
        print("--- SPOT CHECKS (PHASE 1A) ---")
        print("Kp 5 (1.1):", kp5["kp5:1.1"])
        print("Kp 9 (1.1-4):", kp9["kp9:1.1"], "|", kp9["kp9:1.2"], "|", kp9["kp9:1.3"], "|", kp9["kp9:1.4"])
        print("Dhp 1 (1-6):", dhp1["dhp1:1"], "/", dhp1["dhp1:2"], "/", dhp1["dhp1:5"], "/", dhp1["dhp1:6"])
        print("Dhp 183:", dhp183["dhp183:1"], "/", dhp183["dhp183:2"], "/", dhp183["dhp183:3"], "/", dhp183["dhp183:4"])

    if args.phase in ("phase1b", "all"):
        for suffix in ("Song_Ngu_Pali_Viet", "Thuan_Viet"):
            p = PUBLISH_UD_DIR / f"Ud_Tron_Bo_{suffix}.docx"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= 2681, f"Ud Book DOCX too short: {p} ({len(doc.paragraphs)})"
        assert (PUBLISH_UD_DIR / "00_MUC_LUC_UD.html").exists()
        assert (PUBLISH_UD_DIR / "00_MUC_LUC_UD.md").exists()
        print("[BOOK BUNDLE VERIFIED] Ud consolidated DOCX (80 suttas, 2,681 segs, Song ngu + Thuan Viet) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_GD1_DIR / "BAO_CAO_KIEM_DINH_PHIEN_1B_UD.md"
        rep_txt = rep_path.read_text(encoding="utf-8")
        empty_reasons = [
            ln for ln in rep_txt.splitlines()
            if ln.startswith("| `") and ln.rstrip().endswith("|  |")
        ]
        assert not empty_reasons, f"Empty reason cells in Phase 1B report: {empty_reasons[:5]}"

        for bid in ["ud1_1_b01"] + list(PHASE1B_BATCHES.keys()):
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
        print("[STATE VERIFIED] 15/15 Ud batches (1 GĐ 0 + 14 Phiên 1B) | 45/45 subagents 0% compaction | 15/15 Gate 1 & Gate 2 PASS")

        # Spot checks on famous Udāna suttas (Ud 1.1, Ud 1.10 Bāhiya, Ud 6.4 Blind Men & Elephant, Ud 8.1 & Ud 8.3 Nibbāna)
        ud1_1 = json.loads((PUBLISH_UD_DIR / "Bilara_JSON" / "ud1.1_translation-vi-chuan.json").read_text(encoding="utf-8"))
        ud1_10 = json.loads((PUBLISH_UD_DIR / "Bilara_JSON" / "ud1.10_translation-vi-chuan.json").read_text(encoding="utf-8"))
        ud8_1 = json.loads((PUBLISH_UD_DIR / "Bilara_JSON" / "ud8.1_translation-vi-chuan.json").read_text(encoding="utf-8"))
        ud8_3 = json.loads((PUBLISH_UD_DIR / "Bilara_JSON" / "ud8.3_translation-vi-chuan.json").read_text(encoding="utf-8"))
        print("--- SPOT CHECKS (PHASE 1B — UDĀNA) ---")
        print("Ud 1.1 (inherited 4.1-4.4):", ud1_1["ud1.1:4.1"], "/", ud1_1["ud1.1:4.4"])
        print("Ud 1.10 Bāhiya (11.1):", ud1_10.get("ud1.10:11.1", ""))
        print("Ud 8.1 Nibbāna (2.1):", ud8_1.get("ud8.1:2.1", ""))
        print("Ud 8.3 Unborn (2.1):", ud8_3.get("ud8.3:2.1", ""))

    if args.phase in ("phase1c", "all"):
        for suffix in ("Song_Ngu_Pali_Viet", "Thuan_Viet"):
            p = PUBLISH_ITI_DIR / f"Iti_Tron_Bo_{suffix}.docx"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= 2961, f"Iti Book DOCX too short: {p} ({len(doc.paragraphs)})"
        assert (PUBLISH_ITI_DIR / "00_MUC_LUC_ITI.html").exists()
        assert (PUBLISH_ITI_DIR / "00_MUC_LUC_ITI.md").exists()
        print("[BOOK BUNDLE VERIFIED] Iti consolidated DOCX (112 suttas, 2,961 segs, Song ngu + Thuan Viet) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_GD1_DIR / "BAO_CAO_KIEM_DINH_PHIEN_1C_ITI.md"
        rep_txt = rep_path.read_text(encoding="utf-8")
        empty_reasons = [
            ln for ln in rep_txt.splitlines()
            if ln.startswith("| `") and ln.rstrip().endswith("|  |")
        ]
        assert not empty_reasons, f"Empty reason cells in Phase 1C report: {empty_reasons[:5]}"

        for bid in PHASE1C_BATCHES.keys():
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
        print("[STATE VERIFIED] 16/16 Iti batches | 48/48 subagents 0% compaction | 16/16 Gate 1 & Gate 2 PASS")

        # Spot checks on famous Itivuttaka suttas (Iti 1, Iti 27 Mettā, Iti 43 Ajāta, Iti 44 Two Nibbānas, Iti 112 Loka)
        iti1 = json.loads((PUBLISH_ITI_DIR / "Bilara_JSON" / "iti1_translation-vi-chuan.json").read_text(encoding="utf-8"))
        iti27 = json.loads((PUBLISH_ITI_DIR / "Bilara_JSON" / "iti27_translation-vi-chuan.json").read_text(encoding="utf-8"))
        iti43 = json.loads((PUBLISH_ITI_DIR / "Bilara_JSON" / "iti43_translation-vi-chuan.json").read_text(encoding="utf-8"))
        iti44 = json.loads((PUBLISH_ITI_DIR / "Bilara_JSON" / "iti44_translation-vi-chuan.json").read_text(encoding="utf-8"))
        iti112 = json.loads((PUBLISH_ITI_DIR / "Bilara_JSON" / "iti112_translation-vi-chuan.json").read_text(encoding="utf-8"))
        print("--- SPOT CHECKS (PHASE 1C — ITIVUTTAKA) ---")
        print("Iti 1 (1.1 / 4.1):", iti1.get("iti1:1.1", ""), "|", iti1.get("iti1:4.1", ""))
        print("Iti 27 Mettā (2.1):", iti27.get("iti27:2.1", ""))
        print("Iti 43 Unborn (2.1):", iti43.get("iti43:2.1", ""))
        print("Iti 44 Nibbāna (2.1-2.3):", iti44.get("iti44:2.1", ""), "|", iti44.get("iti44:2.3", ""))
        print("Iti 112 Loka (2.1 / 17.5):", iti112.get("iti112:2.1", ""), "|", iti112.get("iti112:17.5", ""))

    if args.phase in ("phase1d", "all"):
        for suffix in ("Song_Ngu_Pali_Viet", "Thuan_Viet"):
            p = PUBLISH_SNP_DIR / f"Snp_Tron_Bo_{suffix}.docx"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= 5765, f"Snp Book DOCX too short: {p} ({len(doc.paragraphs)})"
        assert (PUBLISH_SNP_DIR / "00_MUC_LUC_SNP.html").exists()
        assert (PUBLISH_SNP_DIR / "00_MUC_LUC_SNP.md").exists()
        print("[BOOK BUNDLE VERIFIED] Snp consolidated DOCX (73 suttas, 5,765 segs, Song ngu + Thuan Viet) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_GD1_DIR / "BAO_CAO_KIEM_DINH_PHIEN_1D_SNP.md"
        rep_txt = rep_path.read_text(encoding="utf-8")
        empty_reasons = [
            ln for ln in rep_txt.splitlines()
            if ln.startswith("| `") and ln.rstrip().endswith("|  |")
        ]
        assert not empty_reasons, f"Empty reason cells in Phase 1D report: {empty_reasons[:5]}"
        for bid in PHASE1D_BATCHES.keys():
            assert f"| `{bid}` |" in rep_txt, f"Missing batch {bid} in Phase 1D report"

        # Verify GD1 Master Index (300 entries across 5 books)
        for m_name in ("00_MUC_LUC_TONG_HOP_GD1_TIEU_BO.html", "00_MUC_LUC_TONG_HOP_GD1_TIEU_BO.md"):
            mp = PUBLISH_GD1_DIR / m_name
            assert mp.exists(), f"Missing GD1 Master Index: {mp}"
            m_txt = mp.read_text(encoding="utf-8")
            assert "300" in m_txt and "14,009" in m_txt, f"GD1 Master Index missing expected totals in {m_name}"
            for folder in (
                "01_Kinh_Tieu_Tung_Kp",
                "02_Kinh_Phap_Cu_Dhp",
                "03_Kinh_Phat_Tu_Thuyet_Ud",
                "04_Kinh_Phat_Thuyet_Nhu_Vay_Iti",
                "05_Kinh_Tap_Snp",
            ):
                assert folder in m_txt, f"GD1 Master Index missing folder {folder} in {m_name}"
            assert "?utm_source=" not in m_txt, f"utm_source leaked in {m_name}"
        print("[GD1 MASTER INDEX VERIFIED] 00_MUC_LUC_TONG_HOP_GD1_TIEU_BO.html & .md (300 entries, 14,009 segs, 5 books) PASS")

        for bid in PHASE1D_BATCHES.keys():
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
            assert binfo.get("status") == "PUBLISHED", f"Batch {bid} status={binfo.get('status')}"
        print("[STATE VERIFIED] 32/32 Snp batches (22 1D-1 + 10 1D-2) | 96/96 subagents 0% compaction | 32/32 Gate 1 & Gate 2 PASS")

        # Spot checks across all 5 Vaggas of Sutta Nipāta + split-sutta merges + cross-book parallels
        snp1_1 = json.loads((PUBLISH_SNP_DIR / "Bilara_JSON" / "snp1.1_translation-vi-chuan.json").read_text(encoding="utf-8"))
        snp1_8 = json.loads((PUBLISH_SNP_DIR / "Bilara_JSON" / "snp1.8_translation-vi-chuan.json").read_text(encoding="utf-8"))
        snp3_9 = json.loads((PUBLISH_SNP_DIR / "Bilara_JSON" / "snp3.9_translation-vi-chuan.json").read_text(encoding="utf-8"))
        snp3_12 = json.loads((PUBLISH_SNP_DIR / "Bilara_JSON" / "snp3.12_translation-vi-chuan.json").read_text(encoding="utf-8"))
        snp4_1 = json.loads((PUBLISH_SNP_DIR / "Bilara_JSON" / "snp4.1_translation-vi-chuan.json").read_text(encoding="utf-8"))
        snp4_11 = json.loads((PUBLISH_SNP_DIR / "Bilara_JSON" / "snp4.11_translation-vi-chuan.json").read_text(encoding="utf-8"))
        snp5_1 = json.loads((PUBLISH_SNP_DIR / "Bilara_JSON" / "snp5.1_translation-vi-chuan.json").read_text(encoding="utf-8"))
        snp5_16 = json.loads((PUBLISH_SNP_DIR / "Bilara_JSON" / "snp5.16_translation-vi-chuan.json").read_text(encoding="utf-8"))
        snp5_19 = json.loads((PUBLISH_SNP_DIR / "Bilara_JSON" / "snp5.19_translation-vi-chuan.json").read_text(encoding="utf-8"))
        print("--- SPOT CHECKS (PHASE 1D — SUTTA NIPĀTA) ---")
        print("Snp 1.1 (1.3-1.4):", snp1_1.get("snp1.1:1.3", ""), "|", snp1_1.get("snp1.1:1.4", ""))
        print("Snp 1.8 Metta (1.1-1.2):", snp1_8.get("snp1.8:1.1", ""), "|", snp1_8.get("snp1.8:1.2", ""))
        print("Snp 3.9 Vāseṭṭha merged (segs=%d):" % len(snp3_9), snp3_9.get("snp3.9:33.1", ""))
        print("Snp 3.12 Dvayatānupassanā merged (segs=%d):" % len(snp3_12), snp3_12.get("snp3.12:33.3", ""))
        print("Snp 4.1 Kāma (1.1-1.2):", snp4_1.get("snp4.1:1.1", ""), "|", snp4_1.get("snp4.1:1.2", ""))
        print("Snp 4.11 Kalahavivāda (13.3-13.4):", snp4_11.get("snp4.11:13.3", ""), "|", snp4_11.get("snp4.11:13.4", ""))
        print("Snp 5.1 Vatthugāthā (44.1 / 36.4):", snp5_1.get("snp5.1:44.1", ""), "|", snp5_1.get("snp5.1:36.4", ""))
        print("Snp 5.16 Mogharāja (4.1-4.5):", snp5_16.get("snp5.16:4.1", ""), "/", snp5_16.get("snp5.16:4.3", ""), "/", snp5_16.get("snp5.16:4.5", ""))
        print("Snp 5.19 End:", snp5_19.get(list(snp5_19.keys())[-1], ""))

    if args.phase in ("phase2_v1", "all"):
        for suffix in ("Song_Ngu_Pali_Viet", "Thuan_Viet"):
            p = PUBLISH_DN_V1_DIR / f"DN_Pham1_Gioi_Uan_Tron_Bo_{suffix}.docx"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= 4306, f"DN Vagga 1 Book DOCX too short: {p} ({len(doc.paragraphs)})"
        assert (PUBLISH_DN_V1_DIR / "00_MUC_LUC_DN_PHAM1_GIOI_UAN.html").exists()
        assert (PUBLISH_DN_V1_DIR / "00_MUC_LUC_DN_PHAM1_GIOI_UAN.md").exists()
        print("[BOOK BUNDLE VERIFIED] DN Vagga 1 (Sīlakkhandhavagga) consolidated DOCX (13 suttas, 4,306 segs, Song ngu + Thuan Viet) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_DN_V1_DIR / "BAO_CAO_KIEM_DINH_PHAM_1_GIOI_UAN_DN1_13.md"
        rep_txt = rep_path.read_text(encoding="utf-8")
        empty_reasons = [
            ln for ln in rep_txt.splitlines()
            if ln.startswith("| `") and ln.rstrip().endswith("|  |")
        ]
        assert not empty_reasons, f"Empty reason cells in Phase 2 Vagga 1 report: {empty_reasons[:5]}"
        for bid in DN_V1_BATCH_IDS:
            assert f"| `{bid}` |" in rep_txt, f"Missing batch {bid} in Phase 2 Vagga 1 report"
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
            assert binfo.get("status") == "PUBLISHED", f"Batch {bid} status={binfo.get('status')}"
        print("[STATE VERIFIED] 27/27 DN Vagga 1 batches (4 Pilot + 12 Phiên 2A + 11 Phiên 2B) | 81/81 subagents 0% compaction | 27/27 Gate 1 & Gate 2 PASS")

        # Spot checks across DN 1–DN 13
        dn1 = json.loads((PUBLISH_DN_V1_DIR / "Bilara_JSON" / "dn1_translation-vi-chuan.json").read_text(encoding="utf-8"))
        dn2 = json.loads((PUBLISH_DN_V1_DIR / "Bilara_JSON" / "dn2_translation-vi-chuan.json").read_text(encoding="utf-8"))
        dn8 = json.loads((PUBLISH_DN_V1_DIR / "Bilara_JSON" / "dn8_translation-vi-chuan.json").read_text(encoding="utf-8"))
        dn9 = json.loads((PUBLISH_DN_V1_DIR / "Bilara_JSON" / "dn9_translation-vi-chuan.json").read_text(encoding="utf-8"))
        dn11 = json.loads((PUBLISH_DN_V1_DIR / "Bilara_JSON" / "dn11_translation-vi-chuan.json").read_text(encoding="utf-8"))
        dn12 = json.loads((PUBLISH_DN_V1_DIR / "Bilara_JSON" / "dn12_translation-vi-chuan.json").read_text(encoding="utf-8"))
        dn13 = json.loads((PUBLISH_DN_V1_DIR / "Bilara_JSON" / "dn13_translation-vi-chuan.json").read_text(encoding="utf-8"))
        print("--- SPOT CHECKS (PHASE 2 VAGGA 1 — SĪLAKKHANDHAVAGGA DN 1–DN 13) ---")
        print("DN 1 (3.74.3):", dn1.get("dn1:3.74.3", ""))
        print("DN 2 (102.2):", dn2.get("dn2:102.2", ""))
        print("DN 8 (22.16):", dn8.get("dn8:22.16", ""))
        print("DN 9 (53.5):", dn9.get("dn9:53.5", ""))
        print("DN 11 (85.12-13):", dn11.get("dn11:85.12", ""), "/", dn11.get("dn11:85.13", ""))
        print("DN 12 (18.4):", dn12.get("dn12:18.4", ""))
        print("DN 13 (83.1-5):", dn13.get("dn13:83.1", ""), "|", dn13.get("dn13:83.5", ""))

    if args.phase in ("phase2_v2", "all"):
        for suffix in ("Song_Ngu_Pali_Viet", "Thuan_Viet"):
            p = PUBLISH_DN_V2_DIR / f"DN_Pham2_Pham_Lon_Tron_Bo_{suffix}.docx"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= 6115, f"DN Vagga 2 Book DOCX too short: {p} ({len(doc.paragraphs)})"
        assert (PUBLISH_DN_V2_DIR / "00_MUC_LUC_DN_PHAM2_PHAM_LON.html").exists()
        assert (PUBLISH_DN_V2_DIR / "00_MUC_LUC_DN_PHAM2_PHAM_LON.md").exists()
        print("[BOOK BUNDLE VERIFIED] DN Vagga 2 (Mahāvagga) consolidated DOCX (10 suttas, 6,115 segs, Song ngu + Thuan Viet) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_DN_V2_DIR / "BAO_CAO_KIEM_DINH_DN_PHAM2.md"
        rep_txt = rep_path.read_text(encoding="utf-8")
        empty_reasons = [
            ln for ln in rep_txt.splitlines()
            if ln.startswith("| `") and ln.rstrip().endswith("|  |")
        ]
        assert not empty_reasons, f"Empty reason cells in Phase 2 Vagga 2 report: {empty_reasons[:5]}"
        for bid in DN_V2_BATCH_IDS:
            assert f"| `{bid}` |" in rep_txt, f"Missing batch {bid} in Phase 2 Vagga 2 report"
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
            assert binfo.get("status") == "PUBLISHED", f"Batch {bid} status={binfo.get('status')}"
        print("[STATE VERIFIED] 38/38 DN Vagga 2 batches (12 Phiên 2C + 14 Phiên 2D + 12 Phiên 2E) | 114/114 subagents 0% compaction | 38/38 Gate 1 & Gate 2 PASS")

        # Spot checks across DN 14–DN 23
        dn14 = json.loads((PUBLISH_DN_V2_DIR / "Bilara_JSON" / "dn14_translation-vi-chuan.json").read_text(encoding="utf-8"))
        dn15 = json.loads((PUBLISH_DN_V2_DIR / "Bilara_JSON" / "dn15_translation-vi-chuan.json").read_text(encoding="utf-8"))
        dn16 = json.loads((PUBLISH_DN_V2_DIR / "Bilara_JSON" / "dn16_translation-vi-chuan.json").read_text(encoding="utf-8"))
        dn20 = json.loads((PUBLISH_DN_V2_DIR / "Bilara_JSON" / "dn20_translation-vi-chuan.json").read_text(encoding="utf-8"))
        dn21 = json.loads((PUBLISH_DN_V2_DIR / "Bilara_JSON" / "dn21_translation-vi-chuan.json").read_text(encoding="utf-8"))
        dn22 = json.loads((PUBLISH_DN_V2_DIR / "Bilara_JSON" / "dn22_translation-vi-chuan.json").read_text(encoding="utf-8"))
        dn23 = json.loads((PUBLISH_DN_V2_DIR / "Bilara_JSON" / "dn23_translation-vi-chuan.json").read_text(encoding="utf-8"))
        print("--- SPOT CHECKS (PHASE 2 VAGGA 2 — MAHĀVAGGA DN 14–DN 23) ---")
        print("DN 14 (1.4.2):", dn14.get("dn14:1.4.2", ""))
        print("DN 15 (1.4):", dn15.get("dn15:1.4", ""))
        print("DN 16 (6.7.3):", dn16.get("dn16:6.7.3", ""))
        print("DN 20 (9.41-44):", dn20.get("dn20:9.41", ""), "|", dn20.get("dn20:9.44", ""))
        print("DN 21 (2.10.11):", dn21.get("dn21:2.10.11", ""))
        print("DN 22 (1.7 / 5.2):", dn22.get("dn22:1.7", "")[:90], "|", dn22.get("dn22:5.2", "")[:90])
        print("DN 23 (11.2 / 35.6):", dn23.get("dn23:11.2", "")[:90], "|", dn23.get("dn23:35.6", ""))

    if args.phase in ("phase2_v3", "all"):
        def _check_clean_doc(path, check_ai: bool = False) -> str:
            assert path.exists() and path.stat().st_size > 0, f"Missing or empty deliverable: {path}"
            txt = path.read_text(encoding="utf-8")
            assert "\u00d0" not in txt, f"Found Icelandic ETH 'Ð' in {path.name}"
            assert "?utm_source=" not in txt, f"Found utm_source in {path.name}"
            assert not re.search(r"\b[Ss]anh\b", txt), f"Found forbidden 'sanh' in {path.name}"
            assert not re.search(r"\b[Nn]hứt\b", txt), f"Found forbidden 'nhứt' in {path.name}"
            assert not re.search(r"[Tt]ỳ[\s-]kheo", txt), f"Found forbidden 'Tỳ-kheo' in {path.name}"
            if check_ai:
                ai_pats = [
                    r"\btóm lại\b",
                    r"\bhơn nữa\b",
                    r"\bngoài ra\b",
                    r"\bnhư vậy có thể thấy\b",
                    r"\bkhông những\b",
                    r"\bđáng chú ý là\b",
                    r"\bcần lưu ý rằng\b",
                ]
                for pat in ai_pats:
                    assert not re.search(pat, txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {path.name}"
            return txt

        for fname in (
            "DN_Pham3_Pathika_Tron_Bo_Ban_Doc_Tinh_Gon.docx",
            "DN_Pham3_Pathika_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx",
        ):
            p = PUBLISH_DN_V3_DIR / fname
            assert p.exists() and p.stat().st_size > 0, f"Missing or empty DN Vagga 3 DOCX: {p}"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= 5980, f"DN Vagga 3 Book DOCX too short: {p} ({len(doc.paragraphs)})"
        for idx_name in ("00_MUC_LUC_DN_PHAM3_PATHIKA.md", "00_MUC_LUC_DN_PHAM3_PATHIKA.html"):
            _check_clean_doc(PUBLISH_DN_V3_DIR / idx_name, check_ai=True)
        print("[BOOK BUNDLE VERIFIED] DN Vagga 3 (Pāthikavagga) 2x consolidated DOCX (11 suttas, 5,980 segs) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_DN_V3_DIR / "BAO_CAO_KIEM_DINH_DN_PHAM3.md"
        rep_txt = _check_clean_doc(rep_path, check_ai=False)
        rep_sec1 = rep_txt.split("## 2.", 1)[0]
        for pat in (
            r"\btóm lại\b",
            r"\bhơn nữa\b",
            r"\bngoài ra\b",
            r"\bnhư vậy có thể thấy\b",
            r"\bkhông những\b",
            r"\bđáng chú ý là\b",
            r"\bcần lưu ý rằng\b",
        ):
            assert not re.search(pat, rep_sec1, flags=re.IGNORECASE), f"Found AI connector {pat} in Section 1 of {rep_path.name}"
        empty_reasons = [
            ln for ln in rep_txt.splitlines()
            if ln.startswith("| `") and ln.rstrip().endswith("|  |")
        ]
        assert not empty_reasons, f"Empty reason cells in Phase 2 Vagga 3 report: {empty_reasons[:5]}"
        for bid in DN_V3_BATCH_IDS:
            assert f"| `{bid}` |" in rep_txt, f"Missing batch {bid} in Phase 2 Vagga 3 report"
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
            assert binfo.get("status") == "PUBLISHED", f"Batch {bid} status={binfo.get('status')}"
        for uid in DN_V3_UIDS:
            sinfo = state["suttas"][uid]
            assert sinfo.get("status") == "PUBLISHED", f"Sutta {uid} status={sinfo.get('status')}"
            assert sinfo.get("bilara_json_sha256"), f"Sutta {uid} missing bilara_json_sha256"
        print("[STATE VERIFIED] 11/11 DN Vagga 3 suttas & 42/42 batches (13 Phiên 2F + 14 Phiên 2G + 15 Phiên 2H) | 126/126 subagents 0% compaction | 100% PUBLISHED")

        # Verify GD2 Master Index (all 34/34 DN suttas, 16,401 segs, every relative link exists and size > 0)
        master_md = PUBLISH_GD2_DIR / "00_MUC_LUC_TONG_HOP_TRUONG_BO_KINH.md"
        master_html = PUBLISH_GD2_DIR / "00_MUC_LUC_TONG_HOP_TRUONG_BO_KINH.html"
        md_txt = _check_clean_doc(master_md, check_ai=True)
        html_txt = _check_clean_doc(master_html, check_ai=True)
        assert not re.search(r"<[a-zA-Z][^>]*>", md_txt), "Unexpected raw HTML tag in Master Index MD"
        for label, txt in (("MD", md_txt), ("HTML", html_txt)):
            assert "34" in txt and "16,401" in txt, f"GD2 Master Index {label} missing expected totals"
            for folder in ("01_Pham_Gioi_Uan_DN1_13", "02_Pham_Lon_DN14_23", "03_Pham_Pathika_DN24_34"):
                assert folder in txt, f"GD2 Master Index {label} missing folder {folder}"

        md_links = re.findall(r"\[[^\]]+\]\(([^)#]+)\)", md_txt)
        html_links = [lnk for lnk in re.findall(r'href="([^"#]+)"', html_txt) if not lnk.startswith(("http:", "https:", "mailto:"))]
        assert len(md_links) > 100 and len(html_links) > 100, f"Too few links in Master Index: md={len(md_links)}, html={len(html_links)}"
        for rel in set(md_links + html_links):
            target = (PUBLISH_GD2_DIR / rel).resolve()
            assert target.exists() and target.stat().st_size > 0, f"Broken or empty Master Index link: {rel} -> {target}"
        print(f"[GD2 MASTER INDEX VERIFIED] 34/34 DN suttas | 16,401 segs | {len(set(md_links + html_links))} unique relative links 100% resolved")

        # Spot checks across DN 24–DN 34
        dn29 = json.loads((PUBLISH_DN_V3_DIR / "Bilara_JSON" / "dn29_translation-vi-chuan.json").read_text(encoding="utf-8"))
        dn32 = json.loads((PUBLISH_DN_V3_DIR / "Bilara_JSON" / "dn32_translation-vi-chuan.json").read_text(encoding="utf-8"))
        dn33 = json.loads((PUBLISH_DN_V3_DIR / "Bilara_JSON" / "dn33_translation-vi-chuan.json").read_text(encoding="utf-8"))
        dn34 = json.loads((PUBLISH_DN_V3_DIR / "Bilara_JSON" / "dn34_translation-vi-chuan.json").read_text(encoding="utf-8"))
        print("--- SPOT CHECKS (PHASE 2 VAGGA 3 — PĀTHIKAVAGGA DN 24–DN 34) ---")
        print("DN 29 (12.7):", dn29.get("dn29:12.7", ""))
        print("DN 32 (12.274):", dn32.get("dn32:12.274", ""))
        print("DN 33 (2.2.123):", dn33.get("dn33:2.2.123", ""))
        print("DN 34 (2.4.11):", dn34.get("dn34:2.4.11", ""))

    if args.phase in ("phase3_v1", "all"):
        def _check_clean_mn(path, check_ai: bool = False) -> str:
            assert path.exists() and path.stat().st_size > 0, f"Missing or empty deliverable: {path}"
            txt = path.read_text(encoding="utf-8")
            assert "\u00d0" not in txt, f"Found Icelandic ETH 'Ð' in {path.name}"
            assert "?utm_source=" not in txt, f"Found utm_source in {path.name}"
            assert not re.search(r"\b[Ss]anh\b", txt), f"Found forbidden 'sanh' in {path.name}"
            assert not re.search(r"\b[Nn]hứt\b", txt), f"Found forbidden 'nhứt' in {path.name}"
            assert not re.search(r"[Tt]ỳ[\s-]kheo", txt), f"Found forbidden 'Tỳ-kheo' in {path.name}"
            if check_ai:
                for pat in (
                    r"\btóm lại là\b",
                    r"\bhơn nữa,",
                    r"\bbên cạnh đó,",
                    r"\bđáng chú ý là\b",
                    r"\bcần lưu ý rằng\b",
                    r"\bcó thể thấy rằng\b",
                    r"\bmột cách tổng thể\b",
                ):
                    assert not re.search(pat, txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {path.name}"
            return txt

        for fname in (
            "MN_Tap1_Can_Ban_50_Kinh_Tron_Bo_Ban_Doc_Tinh_Gon.docx",
            "MN_Tap1_Can_Ban_50_Kinh_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx",
        ):
            p = PUBLISH_MN_V1_DIR / fname
            assert p.exists() and p.stat().st_size > 0, f"Missing or empty MN Vol 1 DOCX: {p}"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= 8817, f"MN Vol 1 Book DOCX too short: {p} ({len(doc.paragraphs)})"
        for idx_name in ("00_MUC_LUC_MN_TAP1_CAN_BAN_50_KINH.md", "00_MUC_LUC_MN_TAP1_CAN_BAN_50_KINH.html"):
            _check_clean_mn(PUBLISH_MN_V1_DIR / idx_name, check_ai=True)
        print("[BOOK BUNDLE VERIFIED] MN Vol 1 (Mūlapaṇṇāsa) 2x consolidated DOCX (50 suttas, 8,817 segs) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_MN_V1_DIR / "BAO_CAO_KIEM_DINH_MN_TAP1.md"
        rep_txt = _check_clean_mn(rep_path, check_ai=False)
        rep_sec1 = rep_txt.split("## 2.", 1)[0]
        for pat in (r"\btóm lại là\b", r"\bhơn nữa,", r"\bbên cạnh đó,", r"\bđáng chú ý là\b", r"\bcần lưu ý rằng\b"):
            assert not re.search(pat, rep_sec1, flags=re.IGNORECASE), f"Found AI connector {pat} in Section 1 of {rep_path.name}"
        empty_reasons = [
            ln for ln in rep_txt.splitlines()
            if ln.startswith("| `") and ln.rstrip().endswith("|  |")
        ]
        assert not empty_reasons, f"Empty reason cells in MN Vol 1 report: {empty_reasons[:5]}"
        for bid in MN_V1_BATCH_IDS:
            assert f"| `{bid}` |" in rep_txt, f"Missing batch {bid} in MN Vol 1 report"
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
            assert binfo.get("status") == "PUBLISHED", f"Batch {bid} status={binfo.get('status')}"
        for uid in MN_V1_UIDS:
            sinfo = state["suttas"][uid]
            assert sinfo.get("status") == "PUBLISHED", f"Sutta {uid} status={sinfo.get('status')}"
            assert sinfo.get("bilara_json_sha256"), f"Sutta {uid} missing bilara_json_sha256"
        print(f"[STATE VERIFIED] 50/50 MN Vol 1 suttas & {len(MN_V1_BATCH_IDS)}/{len(MN_V1_BATCH_IDS)} batches | {len(MN_V1_BATCH_IDS)*3}/{len(MN_V1_BATCH_IDS)*3} subagents 0% compaction | 100% PUBLISHED")

        # Verify GD3 Master Index (currently 50 MN Vol 1 + 50 MN Vol 2 if published)
        master_md = PUBLISH_GD3_DIR / "00_MUC_LUC_TONG_HOP_TRUNG_BO_KINH.md"
        master_html = PUBLISH_GD3_DIR / "00_MUC_LUC_TONG_HOP_TRUNG_BO_KINH.html"
        md_txt = _check_clean_mn(master_md, check_ai=True)
        html_txt = _check_clean_mn(master_html, check_ai=True)
        assert not re.search(r"<[a-zA-Z][^>]*>", md_txt), "Unexpected raw HTML tag in GD3 Master Index MD"
        exp_n = 152 if (PUBLISH_MN_V3_DIR / "00_MUC_LUC_MN_TAP3_HAU_52_KINH.md").exists() else (
            100 if (PUBLISH_MN_V2_DIR / "00_MUC_LUC_MN_TAP2_TRUNG_50_KINH.md").exists() else 50
        )
        for label, txt in (("MD", md_txt), ("HTML", html_txt)):
            assert str(exp_n) in txt and "8,817" in txt, f"GD3 Master Index {label} missing expected totals"
            assert "01_Can_Ban_50_Kinh_MN1_50" in txt, f"GD3 Master Index {label} missing folder"
        md_links = re.findall(r"\[[^\]]+\]\(([^)#]+)\)", md_txt)
        html_links = [lnk for lnk in re.findall(r'href="([^"#]+)"', html_txt) if not lnk.startswith(("http:", "https:", "mailto:"))]
        assert len(md_links) > 150 and len(html_links) > 150, f"Too few links in GD3 Master Index: md={len(md_links)}, html={len(html_links)}"
        for rel in set(md_links + html_links):
            target = (PUBLISH_GD3_DIR / rel).resolve()
            assert target.exists() and target.stat().st_size > 0, f"Broken or empty GD3 Master Index link: {rel} -> {target}"
        print(f"[GD3 MASTER INDEX VERIFIED] {exp_n} MN suttas | {len(set(md_links + html_links))} unique relative links 100% resolved")

        # Spot checks across Mūlapaṇṇāsa (MN 1, MN 10, MN 22, MN 37, MN 49, MN 50)
        for uid, key in [
            ("mn1", "mn1:3.1"),
            ("mn10", "mn10:2.1"),
            ("mn22", "mn22:14.1"),
            ("mn37", "mn37:8.9"),
            ("mn49", "mn49:25.1"),
            ("mn50", "mn50:33.5"),
        ]:
            jdata = json.loads((PUBLISH_MN_V1_DIR / "Bilara_JSON" / f"{uid}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            print(f"SPOT {uid} ({key}): {jdata.get(key, '')[:110]}")

    if args.phase in ("phase3_v2", "all"):
        def _check_clean_mn2(path, check_ai: bool = False) -> str:
            assert path.exists() and path.stat().st_size > 0, f"Missing or empty deliverable: {path}"
            txt = path.read_text(encoding="utf-8")
            assert "\u00d0" not in txt, f"Found Icelandic ETH 'Ð' in {path.name}"
            assert "?utm_source=" not in txt, f"Found utm_source in {path.name}"
            assert not re.search(r"\b[Ss]anh\b", txt), f"Found forbidden 'sanh' in {path.name}"
            assert not re.search(r"\b[Nn]hứt\b", txt), f"Found forbidden 'nhứt' in {path.name}"
            assert not re.search(r"[Tt]ỳ[\s-]kheo", txt), f"Found forbidden 'Tỳ-kheo' in {path.name}"
            if check_ai:
                for pat in (
                    r"\btóm lại là\b",
                    r"\bhơn nữa,",
                    r"\bbên cạnh đó,",
                    r"\bđáng chú ý là\b",
                    r"\bcần lưu ý rằng\b",
                    r"\bcó thể thấy rằng\b",
                    r"\bmột cách tổng thể\b",
                ):
                    assert not re.search(pat, txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {path.name}"
            return txt

        mn2_segs = sum(
            len(json.loads((PUBLISH_MN_V2_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in MN_V2_UIDS
        )
        mn1_segs = sum(
            len(json.loads((PUBLISH_MN_V1_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in MN_V1_UIDS
        )
        for fname in (
            "MN_Tap2_Trung_50_Kinh_Tron_Bo_Ban_Doc_Tinh_Gon.docx",
            "MN_Tap2_Trung_50_Kinh_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx",
        ):
            p = PUBLISH_MN_V2_DIR / fname
            assert p.exists() and p.stat().st_size > 0, f"Missing or empty MN Vol 2 DOCX: {p}"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= mn2_segs, f"MN Vol 2 Book DOCX too short: {p} ({len(doc.paragraphs)} < {mn2_segs})"
        for idx_name in ("00_MUC_LUC_MN_TAP2_TRUNG_50_KINH.md", "00_MUC_LUC_MN_TAP2_TRUNG_50_KINH.html"):
            _check_clean_mn2(PUBLISH_MN_V2_DIR / idx_name, check_ai=True)
        print(f"[BOOK BUNDLE VERIFIED] MN Vol 2 (Majjhimapaṇṇāsa) 2x consolidated DOCX (50 suttas, {mn2_segs:,} segs) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_MN_V2_DIR / "BAO_CAO_KIEM_DINH_MN_TAP2.md"
        rep_txt = _check_clean_mn2(rep_path, check_ai=False)
        rep_sec1 = rep_txt.split("## 2.", 1)[0]
        for pat in (r"\btóm lại là\b", r"\bhơn nữa,", r"\bbên cạnh đó,", r"\bđáng chú ý là\b", r"\bcần lưu ý rằng\b"):
            assert not re.search(pat, rep_sec1, flags=re.IGNORECASE), f"Found AI connector {pat} in Section 1 of {rep_path.name}"
        empty_reasons = [ln for ln in rep_txt.splitlines() if ln.startswith("| `") and ln.rstrip().endswith("|  |")]
        assert not empty_reasons, f"Empty reason cells in MN Vol 2 report: {empty_reasons[:5]}"
        for bid in MN_V2_BATCH_IDS:
            assert f"| `{bid}` |" in rep_txt, f"Missing batch {bid} in MN Vol 2 report"
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
            assert binfo.get("status") == "PUBLISHED", f"Batch {bid} status={binfo.get('status')}"
        for uid in MN_V2_UIDS:
            sinfo = state["suttas"][uid]
            assert sinfo.get("status") == "PUBLISHED", f"Sutta {uid} status={sinfo.get('status')}"
            assert sinfo.get("bilara_json_sha256"), f"Sutta {uid} missing bilara_json_sha256"
        print(f"[STATE VERIFIED] 50/50 MN Vol 2 suttas & {len(MN_V2_BATCH_IDS)}/{len(MN_V2_BATCH_IDS)} batches | {len(MN_V2_BATCH_IDS)*3}/{len(MN_V2_BATCH_IDS)*3} subagents 0% compaction | 100% PUBLISHED")

        # Verify GD3 Master Index covers Vol 1+2 (100 suttas) or full Vol 1+2+3 (152 suttas)
        master_md = PUBLISH_GD3_DIR / "00_MUC_LUC_TONG_HOP_TRUNG_BO_KINH.md"
        master_html = PUBLISH_GD3_DIR / "00_MUC_LUC_TONG_HOP_TRUNG_BO_KINH.html"
        md_txt = _check_clean_mn2(master_md, check_ai=True)
        html_txt = _check_clean_mn2(master_html, check_ai=True)
        assert not re.search(r"<[a-zA-Z][^>]*>", md_txt), "Unexpected raw HTML tag in GD3 Master Index MD"
        has_v3 = (PUBLISH_MN_V3_DIR / "00_MUC_LUC_MN_TAP3_HAU_52_KINH.md").exists()
        exp_n = 152 if has_v3 else 100
        mn3_segs_opt = (
            sum(
                len(json.loads((PUBLISH_MN_V3_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
                for u in MN_V3_UIDS
            )
            if has_v3
            else 0
        )
        grand_total_segs = mn1_segs + mn2_segs + mn3_segs_opt
        for label, txt in (("MD", md_txt), ("HTML", html_txt)):
            assert str(exp_n) in txt and f"{grand_total_segs:,}" in txt, f"GD3 Master Index {label} missing expected totals ({exp_n}, {grand_total_segs:,})"
            assert "01_Can_Ban_50_Kinh_MN1_50" in txt and "02_Trung_50_Kinh_MN51_100" in txt, f"GD3 Master Index {label} missing folder"
            if has_v3:
                assert "03_Hau_52_Kinh_MN101_152" in txt, f"GD3 Master Index {label} missing Vol 3 folder"
        md_links = re.findall(r"\[[^\]]+\]\(([^)#]+)\)", md_txt)
        html_links = [lnk for lnk in re.findall(r'href="([^"#]+)"', html_txt) if not lnk.startswith(("http:", "https:", "mailto:"))]
        assert len(md_links) > 300 and len(html_links) > 300, f"Too few links in GD3 Master Index: md={len(md_links)}, html={len(html_links)}"
        for rel in set(md_links + html_links):
            target = (PUBLISH_GD3_DIR / rel).resolve()
            assert target.exists() and target.stat().st_size > 0, f"Broken or empty GD3 Master Index link: {rel} -> {target}"
        print(f"[GD3 MASTER INDEX VERIFIED] {exp_n} MN suttas | {grand_total_segs:,} segs | {len(set(md_links + html_links))} unique relative links 100% resolved")

        for uid, key in [
            ("mn51", "mn51:0.2"),
            ("mn62", "mn62:0.2"),
            ("mn75", "mn75:0.2"),
            ("mn85", "mn85:0.2"),
            ("mn95", "mn95:14.3"),
            ("mn98", "mn98:11.1"),
            ("mn100", "mn100:45.5"),
        ]:
            jdata = json.loads((PUBLISH_MN_V2_DIR / "Bilara_JSON" / f"{uid}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            print(f"SPOT {uid} ({key}): {jdata.get(key, '')[:110]}")

    if args.phase in ("phase3_v3", "all"):
        def _check_clean_mn3(path, check_ai: bool = False, check_emdash: bool = False) -> str:
            assert path.exists() and path.stat().st_size > 0, f"Missing or empty deliverable: {path}"
            txt = path.read_text(encoding="utf-8")
            assert "\u00d0" not in txt, f"Found Icelandic ETH 'Ð' in {path.name}"
            assert "?utm_source=" not in txt, f"Found utm_source in {path.name}"
            assert not re.search(r"\b[Ss]anh\b", txt), f"Found forbidden 'sanh' in {path.name}"
            assert not re.search(r"\b[Nn]hứt\b", txt), f"Found forbidden 'nhứt' in {path.name}"
            assert not re.search(r"[Tt]ỳ[\s-]kheo", txt), f"Found forbidden 'Tỳ-kheo' in {path.name}"
            if check_ai:
                for pat in (
                    r"\btóm lại là\b",
                    r"\bhơn nữa,",
                    r"\bbên cạnh đó,",
                    r"\bđáng chú ý là\b",
                    r"\bcần lưu ý rằng\b",
                    r"\bcó thể thấy rằng\b",
                    r"\bmột cách tổng thể\b",
                ):
                    assert not re.search(pat, txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {path.name}"
            if check_emdash:
                assert " — " not in txt, f"Found stray spaced em-dash in prose of {path.name}"
            return txt

        mn1_segs = sum(
            len(json.loads((PUBLISH_MN_V1_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in MN_V1_UIDS
        )
        mn2_segs = sum(
            len(json.loads((PUBLISH_MN_V2_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in MN_V2_UIDS
        )
        mn3_segs = sum(
            len(json.loads((PUBLISH_MN_V3_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in MN_V3_UIDS
        )
        for fname in (
            "MN_Tap3_Hau_52_Kinh_Tron_Bo_Ban_Doc_Tinh_Gon.docx",
            "MN_Tap3_Hau_52_Kinh_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx",
        ):
            p = PUBLISH_MN_V3_DIR / fname
            assert p.exists() and p.stat().st_size > 0, f"Missing or empty MN Vol 3 DOCX: {p}"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= mn3_segs, f"MN Vol 3 Book DOCX too short: {p} ({len(doc.paragraphs)} < {mn3_segs})"
        for idx_name in ("00_MUC_LUC_MN_TAP3_HAU_52_KINH.md", "00_MUC_LUC_MN_TAP3_HAU_52_KINH.html"):
            idx_txt = _check_clean_mn3(PUBLISH_MN_V3_DIR / idx_name, check_ai=True)
            assert "52" in idx_txt and f"{mn3_segs:,}" in idx_txt, f"MN Vol 3 index missing totals: {idx_name}"
            if idx_name.endswith(".html"):
                for rel in re.findall(r'href="([^"#]+)"', idx_txt):
                    if not rel.startswith(("http:", "https:", "mailto:")):
                        tgt = (PUBLISH_MN_V3_DIR / rel).resolve()
                        assert tgt.exists() and tgt.stat().st_size > 0, f"Broken MN Vol 3 HTML index link: {rel}"
            else:
                assert not re.search(r"<[a-zA-Z][^>]*>", idx_txt), f"Unexpected raw HTML tag in {idx_name}"
                for rel in re.findall(r"\[[^\]]+\]\(([^)#]+)\)", idx_txt):
                    tgt = (PUBLISH_MN_V3_DIR / rel).resolve()
                    assert tgt.exists() and tgt.stat().st_size > 0, f"Broken MN Vol 3 MD index link: {rel}"
        print(f"[BOOK BUNDLE VERIFIED] MN Vol 3 (Uparipaṇṇāsa) 2x consolidated DOCX (52 suttas, {mn3_segs:,} segs) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_MN_V3_DIR / "BAO_CAO_KIEM_DINH_MN_TAP3.md"
        rep_txt = _check_clean_mn3(rep_path, check_ai=False)
        rep_sec1 = rep_txt.split("## 2.", 1)[0]
        rep_sec3 = rep_txt.split("## 3.", 1)[1] if "## 3." in rep_txt else ""
        assert rep_sec3, "MN Vol 3 report missing Section 3 (philological variants & Pārāsiviya)"
        for sec_lbl, sec_txt in (("Section 1", rep_sec1), ("Section 3", rep_sec3)):
            for pat in (
                r"\btóm lại là\b",
                r"\bhơn nữa,",
                r"\bbên cạnh đó,",
                r"\bđáng chú ý là\b",
                r"\bcần lưu ý rằng\b",
                r"\bcó thể thấy rằng\b",
                r"\bmột cách tổng thể\b",
            ):
                assert not re.search(pat, sec_txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {sec_lbl} of {rep_path.name}"
            if sec_lbl == "Section 3":
                assert " — " not in sec_txt, f"Found stray spaced em-dash in {sec_lbl} of {rep_path.name}"
        for must_have in ("15.2", "20.1", "20.7", "20.15", "20.16", "21.7", "21.15", "mn148:39.1", "Pārāsiviya"):
            assert must_have in rep_sec3, f"Missing required note '{must_have}' in Section 3 of {rep_path.name}"
        empty_reasons = [ln for ln in rep_txt.splitlines() if ln.startswith("| `") and ln.rstrip().endswith("|  |")]
        assert not empty_reasons, f"Empty reason cells in MN Vol 3 report: {empty_reasons[:5]}"
        for bid in MN_V3_BATCH_IDS:
            assert f"| `{bid}` |" in rep_txt, f"Missing batch {bid} in MN Vol 3 report"
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
            assert binfo.get("status") == "PUBLISHED", f"Batch {bid} status={binfo.get('status')}"
        for uid in MN_V3_UIDS:
            sinfo = state["suttas"][uid]
            assert sinfo.get("status") == "PUBLISHED", f"Sutta {uid} status={sinfo.get('status')}"
            assert sinfo.get("bilara_json_sha256"), f"Sutta {uid} missing bilara_json_sha256"
        print(f"[STATE VERIFIED] 52/52 MN Vol 3 suttas & {len(MN_V3_BATCH_IDS)}/{len(MN_V3_BATCH_IDS)} batches | {len(MN_V3_BATCH_IDS)*3}/{len(MN_V3_BATCH_IDS)*3} subagents 0% compaction | 100% PUBLISHED")

        # Verify GD3 Master Index covers ALL 3 volumes (152 suttas, MN 1–MN 152)
        master_md = PUBLISH_GD3_DIR / "00_MUC_LUC_TONG_HOP_TRUNG_BO_KINH.md"
        master_html = PUBLISH_GD3_DIR / "00_MUC_LUC_TONG_HOP_TRUNG_BO_KINH.html"
        md_txt = _check_clean_mn3(master_md, check_ai=True)
        html_txt = _check_clean_mn3(master_html, check_ai=True)
        assert not re.search(r"<[a-zA-Z][^>]*>", md_txt), "Unexpected raw HTML tag in GD3 Master Index MD"
        grand_total_segs = mn1_segs + mn2_segs + mn3_segs
        for label, txt in (("MD", md_txt), ("HTML", html_txt)):
            assert "152" in txt and f"{grand_total_segs:,}" in txt, f"GD3 Master Index {label} missing expected totals (152, {grand_total_segs:,})"
            for folder in ("01_Can_Ban_50_Kinh_MN1_50", "02_Trung_50_Kinh_MN51_100", "03_Hau_52_Kinh_MN101_152"):
                assert folder in txt, f"GD3 Master Index {label} missing folder {folder}"
        md_links = re.findall(r"\[[^\]]+\]\(([^)#]+)\)", md_txt)
        html_links = [lnk for lnk in re.findall(r'href="([^"#]+)"', html_txt) if not lnk.startswith(("http:", "https:", "mailto:"))]
        assert len(md_links) > 900 and len(html_links) > 900, f"Too few links in full 152-sutta GD3 Master Index: md={len(md_links)}, html={len(html_links)}"
        for rel in set(md_links + html_links):
            target = (PUBLISH_GD3_DIR / rel).resolve()
            assert target.exists() and target.stat().st_size > 0, f"Broken or empty GD3 Master Index link: {rel} -> {target}"
        print(f"[GD3 MASTER INDEX VERIFIED] 152/152 MN suttas (Vol 1+2+3) | {grand_total_segs:,} segs | {len(set(md_links + html_links))} unique relative links 100% resolved")

        # Spot checks across Uparipaṇṇāsa (MN 101, MN 118, MN 121, MN 138, MN 148, MN 152)
        for uid, key in [
            ("mn101", "mn101:0.2"),
            ("mn118", "mn118:0.2"),
            ("mn121", "mn121:0.2"),
            ("mn138", "mn138:15.2"),
            ("mn148", "mn148:39.1"),
            ("mn152", "mn152:2.1"),
            ("mn152", "mn152:20.7"),
        ]:
            jdata = json.loads((PUBLISH_MN_V3_DIR / "Bilara_JSON" / f"{uid}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            print(f"SPOT {uid} ({key}): {jdata.get(key, '')[:110]}")

    if args.phase in ("phase4_v1", "all"):
        def _check_clean_sn1(path, check_ai: bool = False) -> str:
            assert path.exists() and path.stat().st_size > 0, f"Missing or empty deliverable: {path}"
            txt = path.read_text(encoding="utf-8")
            assert "\u00d0" not in txt, f"Found Icelandic ETH 'Ð' in {path.name}"
            assert "?utm_source=" not in txt, f"Found utm_source in {path.name}"
            assert not re.search(r"\b[Ss]anh\b", txt), f"Found forbidden 'sanh' in {path.name}"
            assert not re.search(r"\b[Nn]hứt\b", txt), f"Found forbidden 'nhứt' in {path.name}"
            assert not re.search(r"[Tt]ỳ[\s-]kheo", txt), f"Found forbidden 'Tỳ-kheo' in {path.name}"
            if check_ai:
                for pat in (
                    r"\btóm lại là\b",
                    r"\bhơn nữa,",
                    r"\bbên cạnh đó,",
                    r"\bđáng chú ý là\b",
                    r"\bcần lưu ý rằng\b",
                    r"\bcó thể thấy rằng\b",
                    r"\bmột cách tổng thể\b",
                ):
                    assert not re.search(pat, txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {path.name}"
            return txt

        sn1_segs = sum(
            len(json.loads((PUBLISH_SN_V1_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in SN_V1_UIDS
        )
        for fname in (
            "SN_Tap1_Thien_Co_Ke_Tron_Bo_Ban_Doc_Tinh_Gon.docx",
            "SN_Tap1_Thien_Co_Ke_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx",
        ):
            p = PUBLISH_SN_V1_DIR / fname
            assert p.exists() and p.stat().st_size > 0, f"Missing or empty SN Vol 1 DOCX: {p}"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= sn1_segs, f"SN Vol 1 Book DOCX too short: {p} ({len(doc.paragraphs)} < {sn1_segs})"
        for idx_name in ("00_MUC_LUC_SN_TAP1_THIEN_CO_KE.md", "00_MUC_LUC_SN_TAP1_THIEN_CO_KE.html"):
            idx_txt = _check_clean_sn1(PUBLISH_SN_V1_DIR / idx_name, check_ai=True)
            assert str(len(SN_V1_UIDS)) in idx_txt and f"{sn1_segs:,}" in idx_txt, f"SN Vol 1 index missing totals: {idx_name}"
            if idx_name.endswith(".html"):
                for rel in re.findall(r'href="([^"#]+)"', idx_txt):
                    if not rel.startswith(("http:", "https:", "mailto:")):
                        tgt = (PUBLISH_SN_V1_DIR / rel).resolve()
                        assert tgt.exists() and tgt.stat().st_size > 0, f"Broken SN Vol 1 HTML index link: {rel}"
            else:
                assert not re.search(r"<[a-zA-Z][^>]*>", idx_txt), f"Unexpected raw HTML tag in {idx_name}"
                for rel in re.findall(r"\[[^\]]+\]\(([^)#]+)\)", idx_txt):
                    tgt = (PUBLISH_SN_V1_DIR / rel).resolve()
                    assert tgt.exists() and tgt.stat().st_size > 0, f"Broken SN Vol 1 MD index link: {rel}"
        print(f"[BOOK BUNDLE VERIFIED] SN Vol 1 (Sagāthavagga) 2x consolidated DOCX ({len(SN_V1_UIDS)} suttas, {sn1_segs:,} segs) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_SN_V1_DIR / "BAO_CAO_KIEM_DINH_SN_TAP1.md"
        rep_txt = _check_clean_sn1(rep_path, check_ai=False)
        rep_sec1 = rep_txt.split("## 2.", 1)[0]
        rep_sec3 = rep_txt.split("## 3.", 1)[1] if "## 3." in rep_txt else ""
        assert rep_sec3, "SN Vol 1 report missing Section 3"
        for sec_lbl, sec_txt in (("Section 1", rep_sec1), ("Section 3", rep_sec3)):
            for pat in (
                r"\btóm lại là\b",
                r"\bhơn nữa,",
                r"\bbên cạnh đó,",
                r"\bđáng chú ý là\b",
                r"\bcần lưu ý rằng\b",
                r"\bcó thể thấy rằng\b",
                r"\bmột cách tổng thể\b",
            ):
                assert not re.search(pat, sec_txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {sec_lbl} of {rep_path.name}"
        empty_reasons = [ln for ln in rep_txt.splitlines() if ln.startswith("| `") and ln.rstrip().endswith("|  |")]
        assert not empty_reasons, f"Empty reason cells in SN Vol 1 report: {empty_reasons[:5]}"
        for bid in SN_V1_BATCH_IDS:
            assert f"| `{bid}` |" in rep_txt, f"Missing batch {bid} in SN Vol 1 report"
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
            assert binfo.get("status") == "PUBLISHED", f"Batch {bid} status={binfo.get('status')}"
        for uid in SN_V1_UIDS:
            sinfo = state["suttas"][uid]
            assert sinfo.get("status") == "PUBLISHED", f"Sutta {uid} status={sinfo.get('status')}"
            assert sinfo.get("bilara_json_sha256"), f"Sutta {uid} missing bilara_json_sha256"
        print(f"[STATE VERIFIED] {len(SN_V1_UIDS)}/{len(SN_V1_UIDS)} SN Vol 1 suttas & {len(SN_V1_BATCH_IDS)}/{len(SN_V1_BATCH_IDS)} batches | {len(SN_V1_BATCH_IDS)*3}/{len(SN_V1_BATCH_IDS)*3} subagents 0% compaction | 100% PUBLISHED")

        master_md = PUBLISH_GD4_DIR / "00_MUC_LUC_TONG_HOP_TUONG_UNG_BO_KINH.md"
        master_html = PUBLISH_GD4_DIR / "00_MUC_LUC_TONG_HOP_TUONG_UNG_BO_KINH.html"
        md_txt = _check_clean_sn1(master_md, check_ai=True)
        html_txt = _check_clean_sn1(master_html, check_ai=True)
        assert not re.search(r"<[a-zA-Z][^>]*>", md_txt), "Unexpected raw HTML tag in GD4 Master Index MD"
        for label, txt in (("MD", md_txt), ("HTML", html_txt)):
            assert str(len(SN_V1_UIDS)) in txt and f"{sn1_segs:,}" in txt, f"GD4 Master Index {label} missing totals"
            assert "01_Thien_Co_Ke_Sagathavagga_SN1_11" in txt, f"GD4 Master Index {label} missing Vol 1 folder"
        md_links = re.findall(r"\[[^\]]+\]\(([^)#]+)\)", md_txt)
        html_links = [lnk for lnk in re.findall(r'href="([^"#]+)"', html_txt) if not lnk.startswith(("http:", "https:", "mailto:"))]
        for rel in set(md_links + html_links):
            target = (PUBLISH_GD4_DIR / rel).resolve()
            assert target.exists() and target.stat().st_size > 0, f"Broken or empty GD4 Master Index link: {rel} -> {target}"
        print(f"[GD4 MASTER INDEX VERIFIED] {len(SN_V1_UIDS)} SN Vol 1 suttas | {sn1_segs:,} segs | {len(set(md_links + html_links))} unique relative links 100% resolved")

        for uid, key in [
            ("sn1.1", "sn1.1:0.3"),
            ("sn6.1", "sn6.1:0.3"),
            ("sn9.14", "sn9.14:0.3"),
            ("sn10.8", "sn10.8:2.3"),
            ("sn10.12", "sn10.12:12.1"),
            ("sn11.3", "sn11.3:3.1"),
            ("sn11.23", "sn11.23:2.4"),
            ("sn11.25", "sn11.25:4.5"),
        ]:
            jdata = json.loads((PUBLISH_SN_V1_DIR / "Bilara_JSON" / f"{uid}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            print(f"SPOT {uid} ({key}): {jdata.get(key, '')[:110]}")

    if args.phase in ("phase4_v2", "all"):
        def _check_clean_sn2(path, check_ai: bool = False) -> str:
            assert path.exists() and path.stat().st_size > 0, f"Missing or empty deliverable: {path}"
            txt = path.read_text(encoding="utf-8")
            assert "\u00d0" not in txt, f"Found Icelandic ETH 'Ð' in {path.name}"
            assert "?utm_source=" not in txt, f"Found utm_source in {path.name}"
            assert not re.search(r"\b[Ss]anh\b", txt), f"Found forbidden 'sanh' in {path.name}"
            assert not re.search(r"\b[Nn]hứt\b", txt), f"Found forbidden 'nhứt' in {path.name}"
            assert not re.search(r"[Tt]ỳ[\s-]kheo", txt), f"Found forbidden 'Tỳ-kheo' in {path.name}"
            if check_ai:
                for pat in (
                    r"\btóm lại là\b",
                    r"\bhơn nữa,",
                    r"\bbên cạnh đó,",
                    r"\bđáng chú ý là\b",
                    r"\bcần lưu ý rằng\b",
                    r"\bcó thể thấy rằng\b",
                    r"\bmột cách tổng thể\b",
                ):
                    assert not re.search(pat, txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {path.name}"
            return txt

        sn1_segs_v2 = sum(
            len(json.loads((PUBLISH_SN_V1_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in SN_V1_UIDS
        )
        sn2_segs = sum(
            len(json.loads((PUBLISH_SN_V2_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in SN_V2_UIDS
        )
        for fname in (
            "SN_Tap2_Thien_Nhan_Duyen_Tron_Bo_Ban_Doc_Tinh_Gon.docx",
            "SN_Tap2_Thien_Nhan_Duyen_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx",
        ):
            p = PUBLISH_SN_V2_DIR / fname
            assert p.exists() and p.stat().st_size > 0, f"Missing or empty SN Vol 2 DOCX: {p}"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= sn2_segs, f"SN Vol 2 Book DOCX too short: {p} ({len(doc.paragraphs)} < {sn2_segs})"
        for idx_name in ("00_MUC_LUC_SN_TAP2_THIEN_NHAN_DUYEN.md", "00_MUC_LUC_SN_TAP2_THIEN_NHAN_DUYEN.html"):
            idx_txt = _check_clean_sn2(PUBLISH_SN_V2_DIR / idx_name, check_ai=True)
            assert str(len(SN_V2_UIDS)) in idx_txt and f"{sn2_segs:,}" in idx_txt, f"SN Vol 2 index missing totals: {idx_name}"
            if idx_name.endswith(".html"):
                for rel in re.findall(r'href="([^"#]+)"', idx_txt):
                    if not rel.startswith(("http:", "https:", "mailto:")):
                        tgt = (PUBLISH_SN_V2_DIR / rel).resolve()
                        assert tgt.exists() and tgt.stat().st_size > 0, f"Broken SN Vol 2 HTML index link: {rel}"
            else:
                assert not re.search(r"<[a-zA-Z][^>]*>", idx_txt), f"Unexpected raw HTML tag in {idx_name}"
                for rel in re.findall(r"\[[^\]]+\]\(([^)#]+)\)", idx_txt):
                    tgt = (PUBLISH_SN_V2_DIR / rel).resolve()
                    assert tgt.exists() and tgt.stat().st_size > 0, f"Broken SN Vol 2 MD index link: {rel}"
        print(f"[BOOK BUNDLE VERIFIED] SN Vol 2 (Nidānavagga) 2x consolidated DOCX ({len(SN_V2_UIDS)} suttas, {sn2_segs:,} segs) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_SN_V2_DIR / "BAO_CAO_KIEM_DINH_SN_TAP2.md"
        rep_txt = _check_clean_sn2(rep_path, check_ai=False)
        rep_sec1 = rep_txt.split("## 2.", 1)[0]
        rep_sec3 = rep_txt.split("## 3.", 1)[1] if "## 3." in rep_txt else ""
        assert rep_sec3, "SN Vol 2 report missing Section 3"
        for sec_lbl, sec_txt in (("Section 1", rep_sec1), ("Section 3", rep_sec3)):
            for pat in (
                r"\btóm lại là\b",
                r"\bhơn nữa,",
                r"\bbên cạnh đó,",
                r"\bđáng chú ý là\b",
                r"\bcần lưu ý rằng\b",
                r"\bcó thể thấy rằng\b",
                r"\bmột cách tổng thể\b",
            ):
                assert not re.search(pat, sec_txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {sec_lbl} of {rep_path.name}"
        empty_reasons = [ln for ln in rep_txt.splitlines() if ln.startswith("| `") and ln.rstrip().endswith("|  |")]
        assert not empty_reasons, f"Empty reason cells in SN Vol 2 report: {empty_reasons[:5]}"
        for bid in SN_V2_BATCH_IDS:
            assert f"| `{bid}` |" in rep_txt, f"Missing batch {bid} in SN Vol 2 report"
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
            assert binfo.get("status") == "PUBLISHED", f"Batch {bid} status={binfo.get('status')}"
        for uid in SN_V2_UIDS:
            sinfo = state["suttas"][uid]
            assert sinfo.get("status") == "PUBLISHED", f"Sutta {uid} status={sinfo.get('status')}"
            assert sinfo.get("bilara_json_sha256"), f"Sutta {uid} missing bilara_json_sha256"
        print(f"[STATE VERIFIED] {len(SN_V2_UIDS)}/{len(SN_V2_UIDS)} SN Vol 2 suttas & {len(SN_V2_BATCH_IDS)}/{len(SN_V2_BATCH_IDS)} batches | {len(SN_V2_BATCH_IDS)*3}/{len(SN_V2_BATCH_IDS)*3} subagents 0% compaction | 100% PUBLISHED")

        master_md = PUBLISH_GD4_DIR / "00_MUC_LUC_TONG_HOP_TUONG_UNG_BO_KINH.md"
        master_html = PUBLISH_GD4_DIR / "00_MUC_LUC_TONG_HOP_TUONG_UNG_BO_KINH.html"
        md_txt = _check_clean_sn2(master_md, check_ai=True)
        html_txt = _check_clean_sn2(master_html, check_ai=True)
        assert not re.search(r"<[a-zA-Z][^>]*>", md_txt), "Unexpected raw HTML tag in GD4 Master Index MD"
        grand_sn_suttas = len(SN_V1_UIDS) + len(SN_V2_UIDS)
        grand_sn_segs = sn1_segs_v2 + sn2_segs
        for label, txt in (("MD", md_txt), ("HTML", html_txt)):
            assert str(grand_sn_suttas) in txt and f"{grand_sn_segs:,}" in txt, f"GD4 Master Index {label} missing totals ({grand_sn_suttas}, {grand_sn_segs:,})"
            assert "01_Thien_Co_Ke_Sagathavagga_SN1_11" in txt, f"GD4 Master Index {label} missing Vol 1 folder"
            assert "02_Thien_Nhan_Duyen_Nidanavagga_SN12_21" in txt, f"GD4 Master Index {label} missing Vol 2 folder"
        md_links = re.findall(r"\[[^\]]+\]\(([^)#]+)\)", md_txt)
        html_links = [lnk for lnk in re.findall(r'href="([^"#]+)"', html_txt) if not lnk.startswith(("http:", "https:", "mailto:"))]
        for rel in set(md_links + html_links):
            target = (PUBLISH_GD4_DIR / rel).resolve()
            assert target.exists() and target.stat().st_size > 0, f"Broken or empty GD4 Master Index link: {rel} -> {target}"
        print(f"[GD4 MASTER INDEX VERIFIED] {grand_sn_suttas} SN Vol 1+2 suttas | {grand_sn_segs:,} segs | {len(set(md_links + html_links))} unique relative links 100% resolved")

        for uid, key in [
            ("sn12.1", "sn12.1:0.3"),
            ("sn12.15", "sn12.15:0.3"),
            ("sn13.1", "sn13.1:0.3"),
            ("sn14.15", "sn14.15:1.2"),
            ("sn15.20", "sn15.20:0.3"),
            ("sn16.8", "sn16.8:7.7"),
            ("sn17.1", "sn17.1:0.3"),
            ("sn18.1", "sn18.1:0.3"),
            ("sn19.1", "sn19.1:0.3"),
            ("sn20.1", "sn20.1:0.3"),
            ("sn21.1", "sn21.1:0.3"),
            ("sn21.12", "sn21.12:6.6"),
        ]:
            jdata = json.loads((PUBLISH_SN_V2_DIR / "Bilara_JSON" / f"{uid}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            print(f"SPOT {uid} ({key}): {jdata.get(key, '')[:110]}")

    if args.phase in ("phase4_v3", "all"):
        def _check_clean_sn3(path, check_ai: bool = False) -> str:
            assert path.exists() and path.stat().st_size > 0, f"Missing or empty deliverable: {path}"
            txt = path.read_text(encoding="utf-8")
            assert "\u00d0" not in txt, f"Found Icelandic ETH 'Ð' in {path.name}"
            assert "?utm_source=" not in txt, f"Found utm_source in {path.name}"
            assert not re.search(r"\b[Ss]anh\b", txt), f"Found forbidden 'sanh' in {path.name}"
            assert not re.search(r"\b[Nn]hứt\b", txt), f"Found forbidden 'nhứt' in {path.name}"
            assert not re.search(r"[Tt]ỳ[\s-]kheo", txt), f"Found forbidden 'Tỳ-kheo' in {path.name}"
            if check_ai:
                for pat in (
                    r"\btóm lại là\b",
                    r"\bhơn nữa,",
                    r"\bbên cạnh đó,",
                    r"\bđáng chú ý là\b",
                    r"\bcần lưu ý rằng\b",
                    r"\bcó thể thấy rằng\b",
                    r"\bmột cách tổng thể\b",
                ):
                    assert not re.search(pat, txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {path.name}"
            return txt

        sn1_segs_v3 = sum(
            len(json.loads((PUBLISH_SN_V1_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in SN_V1_UIDS
        )
        sn2_segs_v3 = sum(
            len(json.loads((PUBLISH_SN_V2_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in SN_V2_UIDS
        )
        sn3_segs = sum(
            len(json.loads((PUBLISH_SN_V3_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in SN_V3_UIDS
        )
        for fname in (
            "SN_Tap3_Thien_Uan_Tron_Bo_Ban_Doc_Tinh_Gon.docx",
            "SN_Tap3_Thien_Uan_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx",
        ):
            p = PUBLISH_SN_V3_DIR / fname
            assert p.exists() and p.stat().st_size > 0, f"Missing or empty SN Vol 3 DOCX: {p}"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= sn3_segs, f"SN Vol 3 Book DOCX too short: {p} ({len(doc.paragraphs)} < {sn3_segs})"
        for idx_name in ("00_MUC_LUC_SN_TAP3_THIEN_UAN.md", "00_MUC_LUC_SN_TAP3_THIEN_UAN.html"):
            idx_txt = _check_clean_sn3(PUBLISH_SN_V3_DIR / idx_name, check_ai=True)
            assert str(len(SN_V3_UIDS)) in idx_txt and f"{sn3_segs:,}" in idx_txt, f"SN Vol 3 index missing totals: {idx_name}"
            if idx_name.endswith(".html"):
                for rel in re.findall(r'href="([^"#]+)"', idx_txt):
                    if not rel.startswith(("http:", "https:", "mailto:")):
                        tgt = (PUBLISH_SN_V3_DIR / rel).resolve()
                        assert tgt.exists() and tgt.stat().st_size > 0, f"Broken SN Vol 3 HTML index link: {rel}"
            else:
                assert not re.search(r"<[a-zA-Z][^>]*>", idx_txt), f"Unexpected raw HTML tag in {idx_name}"
                for rel in re.findall(r"\[[^\]]+\]\(([^)#]+)\)", idx_txt):
                    tgt = (PUBLISH_SN_V3_DIR / rel).resolve()
                    assert tgt.exists() and tgt.stat().st_size > 0, f"Broken SN Vol 3 MD index link: {rel}"
        print(f"[BOOK BUNDLE VERIFIED] SN Vol 3 (Khandhavagga) 2x consolidated DOCX ({len(SN_V3_UIDS)} suttas, {sn3_segs:,} segs) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_SN_V3_DIR / "BAO_CAO_KIEM_DINH_SN_TAP3.md"
        rep_txt = _check_clean_sn3(rep_path, check_ai=False)
        rep_sec1 = rep_txt.split("## 2.", 1)[0]
        rep_sec3 = rep_txt.split("## 3.", 1)[1] if "## 3." in rep_txt else ""
        assert rep_sec3, "SN Vol 3 report missing Section 3"
        for sec_lbl, sec_txt in (("Section 1", rep_sec1), ("Section 3", rep_sec3)):
            for pat in (
                r"\btóm lại là\b",
                r"\bhơn nữa,",
                r"\bbên cạnh đó,",
                r"\bđáng chú ý là\b",
                r"\bcần lưu ý rằng\b",
                r"\bcó thể thấy rằng\b",
                r"\bmột cách tổng thể\b",
            ):
                assert not re.search(pat, sec_txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {sec_lbl} of {rep_path.name}"
        empty_reasons = [ln for ln in rep_txt.splitlines() if ln.startswith("| `") and ln.rstrip().endswith("|  |")]
        assert not empty_reasons, f"Empty reason cells in SN Vol 3 report: {empty_reasons[:5]}"
        for bid in SN_V3_BATCH_IDS:
            assert f"| `{bid}` |" in rep_txt, f"Missing batch {bid} in SN Vol 3 report"
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
            assert binfo.get("status") == "PUBLISHED", f"Batch {bid} status={binfo.get('status')}"
        for uid in SN_V3_UIDS:
            sinfo = state["suttas"][uid]
            assert sinfo.get("status") == "PUBLISHED", f"Sutta {uid} status={sinfo.get('status')}"
            assert sinfo.get("bilara_json_sha256"), f"Sutta {uid} missing bilara_json_sha256"
        print(f"[STATE VERIFIED] {len(SN_V3_UIDS)}/{len(SN_V3_UIDS)} SN Vol 3 suttas & {len(SN_V3_BATCH_IDS)}/{len(SN_V3_BATCH_IDS)} batches | {len(SN_V3_BATCH_IDS)*3}/{len(SN_V3_BATCH_IDS)*3} subagents 0% compaction | 100% PUBLISHED")

        master_md = PUBLISH_GD4_DIR / "00_MUC_LUC_TONG_HOP_TUONG_UNG_BO_KINH.md"
        master_html = PUBLISH_GD4_DIR / "00_MUC_LUC_TONG_HOP_TUONG_UNG_BO_KINH.html"
        md_txt = _check_clean_sn3(master_md, check_ai=True)
        html_txt = _check_clean_sn3(master_html, check_ai=True)
        assert not re.search(r"<[a-zA-Z][^>]*>", md_txt), "Unexpected raw HTML tag in GD4 Master Index MD"
        grand_sn_suttas = len(SN_V1_UIDS) + len(SN_V2_UIDS) + len(SN_V3_UIDS)
        grand_sn_segs = sn1_segs_v3 + sn2_segs_v3 + sn3_segs
        for label, txt in (("MD", md_txt), ("HTML", html_txt)):
            assert str(grand_sn_suttas) in txt and f"{grand_sn_segs:,}" in txt, f"GD4 Master Index {label} missing totals ({grand_sn_suttas}, {grand_sn_segs:,})"
            assert "01_Thien_Co_Ke_Sagathavagga_SN1_11" in txt, f"GD4 Master Index {label} missing Vol 1 folder"
            assert "02_Thien_Nhan_Duyen_Nidanavagga_SN12_21" in txt, f"GD4 Master Index {label} missing Vol 2 folder"
            assert "03_Thien_Uan_Khandhavagga_SN22_34" in txt, f"GD4 Master Index {label} missing Vol 3 folder"
        md_links = re.findall(r"\[[^\]]+\]\(([^)#]+)\)", md_txt)
        html_links = [lnk for lnk in re.findall(r'href="([^"#]+)"', html_txt) if not lnk.startswith(("http:", "https:", "mailto:"))]
        for rel in set(md_links + html_links):
            target = (PUBLISH_GD4_DIR / rel).resolve()
            assert target.exists() and target.stat().st_size > 0, f"Broken or empty GD4 Master Index link: {rel} -> {target}"
        print(f"[GD4 MASTER INDEX VERIFIED] {grand_sn_suttas} SN Vol 1+2+3 suttas | {grand_sn_segs:,} segs | {len(set(md_links + html_links))} unique relative links 100% resolved")

        for uid, key in [
            ("sn22.1", "sn22.1:0.3"),
            ("sn22.59", "sn22.59:0.3"),
            ("sn22.153", "sn22.153:0.3"),
            ("sn23.1", "sn23.1:0.3"),
            ("sn24.1", "sn24.1:0.3"),
            ("sn25.1", "sn25.1:0.3"),
            ("sn25.10", "sn25.10:3.5"),
            ("sn26.1", "sn26.1:1.2"),
            ("sn27.1", "sn27.1:1.9"),
            ("sn28.10", "sn28.10:0.3"),
            ("sn29.1", "sn29.1:0.3"),
            ("sn30.4-6", "sn30.4:0.3"),
            ("sn31.23-112", "sn31.23-112:3.5"),
            ("sn32.55", "sn32.55:0.3"),
            ("sn33.55", "sn33.55:2.7"),
            ("sn34.55", "sn34.55:3.7"),
        ]:
            jdata = json.loads((PUBLISH_SN_V3_DIR / "Bilara_JSON" / f"{uid}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            print(f"SPOT {uid} ({key}): {jdata.get(key, '')[:110]}")

    if args.phase in ("phase4_v4", "all"):
        def _check_clean_sn4(path, check_ai: bool = False) -> str:
            assert path.exists() and path.stat().st_size > 0, f"Missing or empty deliverable: {path}"
            txt = path.read_text(encoding="utf-8")
            assert "\u00d0" not in txt, f"Found Icelandic ETH 'Ð' in {path.name}"
            assert "?utm_source=" not in txt, f"Found utm_source in {path.name}"
            assert not re.search(r"\b[Ss]anh\b", txt), f"Found forbidden 'sanh' in {path.name}"
            assert not re.search(r"\b[Nn]hứt\b", txt), f"Found forbidden 'nhứt' in {path.name}"
            assert not re.search(r"[Tt]ỳ[\s-]kheo", txt), f"Found forbidden 'Tỳ-kheo' in {path.name}"
            if check_ai:
                for pat in (
                    r"\btóm lại là\b",
                    r"\bhơn nữa,",
                    r"\bbên cạnh đó,",
                    r"\bđáng chú ý là\b",
                    r"\bcần lưu ý rằng\b",
                    r"\bcó thể thấy rằng\b",
                    r"\bmột cách tổng thể\b",
                ):
                    assert not re.search(pat, txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {path.name}"
            return txt

        sn1_segs_v4 = sum(
            len(json.loads((PUBLISH_SN_V1_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in SN_V1_UIDS
        )
        sn2_segs_v4 = sum(
            len(json.loads((PUBLISH_SN_V2_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in SN_V2_UIDS
        )
        sn3_segs_v4 = sum(
            len(json.loads((PUBLISH_SN_V3_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in SN_V3_UIDS
        )
        sn4_segs = sum(
            len(json.loads((PUBLISH_SN_V4_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in SN_V4_UIDS
        )
        for fname in (
            "SN_Tap4_Thien_Sau_Xu_Tron_Bo_Ban_Doc_Tinh_Gon.docx",
            "SN_Tap4_Thien_Sau_Xu_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx",
        ):
            p = PUBLISH_SN_V4_DIR / fname
            assert p.exists() and p.stat().st_size > 0, f"Missing or empty SN Vol 4 DOCX: {p}"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= sn4_segs, f"SN Vol 4 Book DOCX too short: {p} ({len(doc.paragraphs)} < {sn4_segs})"
        for idx_name in ("00_MUC_LUC_SN_TAP4_THIEN_SAU_XU.md", "00_MUC_LUC_SN_TAP4_THIEN_SAU_XU.html"):
            idx_txt = _check_clean_sn4(PUBLISH_SN_V4_DIR / idx_name, check_ai=True)
            assert str(len(SN_V4_UIDS)) in idx_txt and f"{sn4_segs:,}" in idx_txt, f"SN Vol 4 index missing totals: {idx_name}"
            if idx_name.endswith(".html"):
                for rel in re.findall(r'href="([^"#]+)"', idx_txt):
                    if not rel.startswith(("http:", "https:", "mailto:")):
                        tgt = (PUBLISH_SN_V4_DIR / rel).resolve()
                        assert tgt.exists() and tgt.stat().st_size > 0, f"Broken SN Vol 4 HTML index link: {rel}"
            else:
                assert not re.search(r"<[a-zA-Z][^>]*>", idx_txt), f"Unexpected raw HTML tag in {idx_name}"
                for rel in re.findall(r"\[[^\]]+\]\(([^)#]+)\)", idx_txt):
                    tgt = (PUBLISH_SN_V4_DIR / rel).resolve()
                    assert tgt.exists() and tgt.stat().st_size > 0, f"Broken SN Vol 4 MD index link: {rel}"
        print(f"[BOOK BUNDLE VERIFIED] SN Vol 4 (Saḷāyatanavagga) 2x consolidated DOCX ({len(SN_V4_UIDS)} suttas, {sn4_segs:,} segs) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_SN_V4_DIR / "BAO_CAO_KIEM_DINH_SN_TAP4.md"
        rep_txt = _check_clean_sn4(rep_path, check_ai=False)
        rep_sec1 = rep_txt.split("## 2.", 1)[0]
        rep_sec3 = rep_txt.split("## 3.", 1)[1] if "## 3." in rep_txt else ""
        assert rep_sec3, "SN Vol 4 report missing Section 3"
        for sec_lbl, sec_txt in (("Section 1", rep_sec1), ("Section 3", rep_sec3)):
            for pat in (
                r"\btóm lại là\b",
                r"\bhơn nữa,",
                r"\bbên cạnh đó,",
                r"\bđáng chú ý là\b",
                r"\bcần lưu ý rằng\b",
                r"\bcó thể thấy rằng\b",
                r"\bmột cách tổng thể\b",
            ):
                assert not re.search(pat, sec_txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {sec_lbl} of {rep_path.name}"
        empty_reasons = [ln for ln in rep_txt.splitlines() if ln.startswith("| `") and ln.rstrip().endswith("|  |")]
        assert not empty_reasons, f"Empty reason cells in SN Vol 4 report: {empty_reasons[:5]}"
        for bid in SN_V4_BATCH_IDS:
            assert f"| `{bid}` |" in rep_txt, f"Missing batch {bid} in SN Vol 4 report"
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
            assert binfo.get("status") == "PUBLISHED", f"Batch {bid} status={binfo.get('status')}"
        for uid in SN_V4_UIDS:
            sinfo = state["suttas"][uid]
            assert sinfo.get("status") == "PUBLISHED", f"Sutta {uid} status={sinfo.get('status')}"
            assert sinfo.get("bilara_json_sha256"), f"Sutta {uid} missing bilara_json_sha256"
        print(f"[STATE VERIFIED] {len(SN_V4_UIDS)}/{len(SN_V4_UIDS)} SN Vol 4 suttas & {len(SN_V4_BATCH_IDS)}/{len(SN_V4_BATCH_IDS)} batches | {len(SN_V4_BATCH_IDS)*3}/{len(SN_V4_BATCH_IDS)*3} subagents 0% compaction | 100% PUBLISHED")

        master_md = PUBLISH_GD4_DIR / "00_MUC_LUC_TONG_HOP_TUONG_UNG_BO_KINH.md"
        master_html = PUBLISH_GD4_DIR / "00_MUC_LUC_TONG_HOP_TUONG_UNG_BO_KINH.html"
        md_txt = _check_clean_sn4(master_md, check_ai=True)
        html_txt = _check_clean_sn4(master_html, check_ai=True)
        assert not re.search(r"<[a-zA-Z][^>]*>", md_txt), "Unexpected raw HTML tag in GD4 Master Index MD"
        grand_sn_suttas = len(SN_V1_UIDS) + len(SN_V2_UIDS) + len(SN_V3_UIDS) + len(SN_V4_UIDS)
        grand_sn_segs = sn1_segs_v4 + sn2_segs_v4 + sn3_segs_v4 + sn4_segs
        for label, txt in (("MD", md_txt), ("HTML", html_txt)):
            assert str(grand_sn_suttas) in txt and f"{grand_sn_segs:,}" in txt, f"GD4 Master Index {label} missing totals ({grand_sn_suttas}, {grand_sn_segs:,})"
            assert "01_Thien_Co_Ke_Sagathavagga_SN1_11" in txt, f"GD4 Master Index {label} missing Vol 1 folder"
            assert "02_Thien_Nhan_Duyen_Nidanavagga_SN12_21" in txt, f"GD4 Master Index {label} missing Vol 2 folder"
            assert "03_Thien_Uan_Khandhavagga_SN22_34" in txt, f"GD4 Master Index {label} missing Vol 3 folder"
            assert "04_Thien_Sau_Xu_Salayatanavagga_SN35_44" in txt, f"GD4 Master Index {label} missing Vol 4 folder"
        md_links = re.findall(r"\[[^\]]+\]\(([^)#]+)\)", md_txt)
        html_links = [lnk for lnk in re.findall(r'href="([^"#]+)"', html_txt) if not lnk.startswith(("http:", "https:", "mailto:"))]
        for rel in set(md_links + html_links):
            target = (PUBLISH_GD4_DIR / rel).resolve()
            assert target.exists() and target.stat().st_size > 0, f"Broken or empty GD4 Master Index link: {rel} -> {target}"
        print(f"[GD4 MASTER INDEX VERIFIED] {grand_sn_suttas} SN Vol 1+2+3+4 suttas | {grand_sn_segs:,} segs | {len(set(md_links + html_links))} unique relative links 100% resolved")

        for uid, key in [
            ("sn35.1", "sn35.1:0.3"),
            ("sn35.28", "sn35.28:0.3"),
            ("sn36.1", "sn36.1:0.3"),
            ("sn37.34", "sn37.34:0.3"),
            ("sn38.15", "sn38.15:0.3"),
            ("sn39.1-15", "sn39.1-15:0.3"),
            ("sn40.10", "sn40.10:0.3"),
            ("sn41.10", "sn41.10:0.3"),
            ("sn42.12", "sn42.12:0.3"),
            ("sn42.13", "sn42.13:0.3"),
            ("sn43.1", "sn43.1:1.1"),
            ("sn43.14-43", "sn43.14:0.3"),
            ("sn43.44", "sn43.44:4.5"),
            ("sn44.1", "sn44.1:0.3"),
            ("sn44.10", "sn44.10:0.3"),
            ("sn44.11", "sn44.11:0.3"),
        ]:
            jdata = json.loads((PUBLISH_SN_V4_DIR / "Bilara_JSON" / f"{uid}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            print(f"SPOT {uid} ({key}): {jdata.get(key, '')[:110]}")

    if args.phase in ("phase4_v5", "all"):
        def _check_clean_sn5(path, check_ai: bool = False) -> str:
            assert path.exists() and path.stat().st_size > 0, f"Missing or empty deliverable: {path}"
            txt = path.read_text(encoding="utf-8")
            assert "\u00d0" not in txt, f"Found Icelandic ETH 'Ð' in {path.name}"
            assert "?utm_source=" not in txt, f"Found utm_source in {path.name}"
            assert not re.search(r"\b[Ss]anh\b", txt), f"Found forbidden 'sanh' in {path.name}"
            assert not re.search(r"\b[Nn]hứt\b", txt), f"Found forbidden 'nhứt' in {path.name}"
            assert not re.search(r"[Tt]ỳ[\s-]kheo", txt), f"Found forbidden 'Tỳ-kheo' in {path.name}"
            if check_ai:
                for pat in (
                    r"\btóm lại là\b",
                    r"\bhơn nữa,",
                    r"\bbên cạnh đó,",
                    r"\bđáng chú ý là\b",
                    r"\bcần lưu ý rằng\b",
                    r"\bcó thể thấy rằng\b",
                    r"\bmột cách tổng thể\b",
                ):
                    assert not re.search(pat, txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {path.name}"
            return txt

        sn1_segs_v5 = sum(
            len(json.loads((PUBLISH_SN_V1_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in SN_V1_UIDS
        )
        sn2_segs_v5 = sum(
            len(json.loads((PUBLISH_SN_V2_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in SN_V2_UIDS
        )
        sn3_segs_v5 = sum(
            len(json.loads((PUBLISH_SN_V3_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in SN_V3_UIDS
        )
        sn4_segs_v5 = sum(
            len(json.loads((PUBLISH_SN_V4_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in SN_V4_UIDS
        )
        sn5_segs = sum(
            len(json.loads((PUBLISH_SN_V5_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in SN_V5_UIDS
        )
        for fname in (
            "SN_Tap5_Thien_Dai_Pham_Tron_Bo_Ban_Doc_Tinh_Gon.docx",
            "SN_Tap5_Thien_Dai_Pham_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx",
        ):
            p = PUBLISH_SN_V5_DIR / fname
            assert p.exists() and p.stat().st_size > 0, f"Missing or empty SN Vol 5 DOCX: {p}"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= sn5_segs, f"SN Vol 5 Book DOCX too short: {p} ({len(doc.paragraphs)} < {sn5_segs})"
        for idx_name in ("00_MUC_LUC_SN_TAP5_THIEN_DAI_PHAM.md", "00_MUC_LUC_SN_TAP5_THIEN_DAI_PHAM.html"):
            idx_txt = _check_clean_sn5(PUBLISH_SN_V5_DIR / idx_name, check_ai=True)
            assert str(len(SN_V5_UIDS)) in idx_txt and f"{sn5_segs:,}" in idx_txt, f"SN Vol 5 index missing totals: {idx_name}"
            if idx_name.endswith(".html"):
                for rel in re.findall(r'href="([^"#]+)"', idx_txt):
                    if not rel.startswith(("http:", "https:", "mailto:")):
                        tgt = (PUBLISH_SN_V5_DIR / rel).resolve()
                        assert tgt.exists() and tgt.stat().st_size > 0, f"Broken SN Vol 5 HTML index link: {rel}"
            else:
                assert not re.search(r"<[a-zA-Z][^>]*>", idx_txt), f"Unexpected raw HTML tag in {idx_name}"
                for rel in re.findall(r"\[[^\]]+\]\(([^)#]+)\)", idx_txt):
                    tgt = (PUBLISH_SN_V5_DIR / rel).resolve()
                    assert tgt.exists() and tgt.stat().st_size > 0, f"Broken SN Vol 5 MD index link: {rel}"
        print(f"[BOOK BUNDLE VERIFIED] SN Vol 5 (Mahāvagga) 2x consolidated DOCX ({len(SN_V5_UIDS)} suttas, {sn5_segs:,} segs) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_SN_V5_DIR / "BAO_CAO_KIEM_DINH_SN_TAP5.md"
        rep_txt = _check_clean_sn5(rep_path, check_ai=False)
        rep_sec1 = rep_txt.split("## 2.", 1)[0]
        rep_sec3 = rep_txt.split("## 3.", 1)[1] if "## 3." in rep_txt else ""
        assert rep_sec3, "SN Vol 5 report missing Section 3"
        for sec_lbl, sec_txt in (("Section 1", rep_sec1), ("Section 3", rep_sec3)):
            for pat in (
                r"\btóm lại là\b",
                r"\bhơn nữa,",
                r"\bbên cạnh đó,",
                r"\bđáng chú ý là\b",
                r"\bcần lưu ý rằng\b",
                r"\bcó thể thấy rằng\b",
                r"\bmột cách tổng thể\b",
            ):
                assert not re.search(pat, sec_txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {sec_lbl} of {rep_path.name}"
        empty_reasons = [ln for ln in rep_txt.splitlines() if ln.startswith("| `") and ln.rstrip().endswith("|  |")]
        assert not empty_reasons, f"Empty reason cells in SN Vol 5 report: {empty_reasons[:5]}"
        for bid in SN_V5_BATCH_IDS:
            assert f"| `{bid}` |" in rep_txt, f"Missing batch {bid} in SN Vol 5 report"
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
            assert binfo.get("status") == "PUBLISHED", f"Batch {bid} status={binfo.get('status')}"
        for uid in SN_V5_UIDS:
            sinfo = state["suttas"][uid]
            assert sinfo.get("status") == "PUBLISHED", f"Sutta {uid} status={sinfo.get('status')}"
            assert sinfo.get("bilara_json_sha256"), f"Sutta {uid} missing bilara_json_sha256"
        print(f"[STATE VERIFIED] {len(SN_V5_UIDS)}/{len(SN_V5_UIDS)} SN Vol 5 suttas & {len(SN_V5_BATCH_IDS)}/{len(SN_V5_BATCH_IDS)} batches | {len(SN_V5_BATCH_IDS)*3}/{len(SN_V5_BATCH_IDS)*3} subagents 0% compaction | 100% PUBLISHED")

        master_md = PUBLISH_GD4_DIR / "00_MUC_LUC_TONG_HOP_TUONG_UNG_BO_KINH.md"
        master_html = PUBLISH_GD4_DIR / "00_MUC_LUC_TONG_HOP_TUONG_UNG_BO_KINH.html"
        md_txt = _check_clean_sn5(master_md, check_ai=True)
        html_txt = _check_clean_sn5(master_html, check_ai=True)
        assert not re.search(r"<[a-zA-Z][^>]*>", md_txt), "Unexpected raw HTML tag in GD4 Master Index MD"
        grand_sn_suttas = len(SN_V1_UIDS) + len(SN_V2_UIDS) + len(SN_V3_UIDS) + len(SN_V4_UIDS) + len(SN_V5_UIDS)
        grand_sn_segs = sn1_segs_v5 + sn2_segs_v5 + sn3_segs_v5 + sn4_segs_v5 + sn5_segs
        for label, txt in (("MD", md_txt), ("HTML", html_txt)):
            assert str(grand_sn_suttas) in txt and f"{grand_sn_segs:,}" in txt, f"GD4 Master Index {label} missing totals ({grand_sn_suttas}, {grand_sn_segs:,})"
            assert "01_Thien_Co_Ke_Sagathavagga_SN1_11" in txt, f"GD4 Master Index {label} missing Vol 1 folder"
            assert "02_Thien_Nhan_Duyen_Nidanavagga_SN12_21" in txt, f"GD4 Master Index {label} missing Vol 2 folder"
            assert "03_Thien_Uan_Khandhavagga_SN22_34" in txt, f"GD4 Master Index {label} missing Vol 3 folder"
            assert "04_Thien_Sau_Xu_Salayatanavagga_SN35_44" in txt, f"GD4 Master Index {label} missing Vol 4 folder"
            assert "05_Thien_Dai_Pham_Mahavagga_SN45_56" in txt, f"GD4 Master Index {label} missing Vol 5 folder"
        md_links = re.findall(r"\[[^\]]+\]\(([^)#]+)\)", md_txt)
        html_links = [lnk for lnk in re.findall(r'href="([^"#]+)"', html_txt) if not lnk.startswith(("http:", "https:", "mailto:"))]
        for rel in set(md_links + html_links):
            target = (PUBLISH_GD4_DIR / rel).resolve()
            assert target.exists() and target.stat().st_size > 0, f"Broken or empty GD4 Master Index link: {rel} -> {target}"
        print(f"[GD4 MASTER INDEX VERIFIED] FULL SN 1-56: {grand_sn_suttas} suttas | {grand_sn_segs:,} segs | {len(set(md_links + html_links))} unique relative links 100% resolved")

        for uid, key in [
            ("sn45.1", "sn45.1:0.3"),
            ("sn46.1", "sn46.1:0.3"),
            ("sn47.1", "sn47.1:0.3"),
            ("sn48.1", "sn48.1:0.3"),
            ("sn49.1-12", "sn49.1-12:0.3"),
            ("sn50.1-12", "sn50.1-12:0.3"),
            ("sn51.1", "sn51.1:0.3"),
            ("sn52.1", "sn52.1:0.3"),
            ("sn53.1-12", "sn53.1-12:0.3"),
            ("sn54.1", "sn54.1:0.3"),
            ("sn55.1", "sn55.1:0.3"),
            ("sn55.66", "sn55.66:0.3"),
            ("sn56.1", "sn56.1:0.3"),
            ("sn56.11", "sn56.11:0.3"),
            ("sn56.82", "sn56.82:0.3"),
            ("sn56.96-101", "sn56.96-101:0.3"),
            ("sn56.102", "sn56.102:0.3"),
            ("sn56.131", "sn56.131:5.8"),
        ]:
            jdata = json.loads((PUBLISH_SN_V5_DIR / "Bilara_JSON" / f"{uid}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            print(f"SPOT {uid} ({key}): {jdata.get(key, '')[:110]}")

    if args.phase in ("phase5_v1", "all"):
        _ai_pats_an1 = (
            r"\btóm lại là\b",
            r"(?:^|[.!?…;—\n]\s*)hơn nữa,",
            r"\bbên cạnh đó,",
            r"\bđáng chú ý là\b",
            r"\bcần lưu ý rằng\b",
            r"\bcó thể thấy rằng\b",
            r"\bmột cách tổng thể\b",
        )

        def _check_clean_an1(path, check_ai: bool = False) -> str:
            assert path.exists() and path.stat().st_size > 0, f"Missing or empty deliverable: {path}"
            txt = path.read_text(encoding="utf-8")
            assert "\u00d0" not in txt, f"Found Icelandic ETH 'Ð' in {path.name}"
            assert "?utm_source=" not in txt, f"Found utm_source in {path.name}"
            assert not re.search(r"\b[Ss]anh\b", txt), f"Found forbidden 'sanh' in {path.name}"
            assert not re.search(r"\b[Nn]hứt\b", txt), f"Found forbidden 'nhứt' in {path.name}"
            assert not re.search(r"[Tt]ỳ[\s-]kheo", txt), f"Found forbidden 'Tỳ-kheo' in {path.name}"
            if check_ai:
                for pat in _ai_pats_an1:
                    assert not re.search(pat, txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {path.name}"
            return txt

        an1_segs = 0
        for u in AN_V1_UIDS:
            jdata = json.loads((PUBLISH_AN_V1_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            an1_segs += len(jdata)
            for k, v in jdata.items():
                for pat in _ai_pats_an1:
                    assert not re.search(pat, v, flags=re.IGNORECASE), f"Found AI connector {pat} in {k}: {v[:120]}"

        # Verify an3.40:1.10 literal rendering is preserved without triggering false-positive AI connector
        j40 = json.loads((PUBLISH_AN_V1_DIR / "Bilara_JSON" / "an3.40_translation-vi-chuan.json").read_text(encoding="utf-8"))
        assert "tệ hại hơn nữa," in j40["an3.40:1.10"], "Expected literal 'tệ hại hơn nữa,' in an3.40:1.10"

        for fname in (
            "AN_Tap1_Chuong_1_3_Tron_Bo_Ban_Doc_Tinh_Gon.docx",
            "AN_Tap1_Chuong_1_3_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx",
        ):
            p = PUBLISH_AN_V1_DIR / fname
            assert p.exists() and p.stat().st_size > 0, f"Missing or empty AN Vol 1 DOCX: {p}"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= an1_segs, f"AN Vol 1 Book DOCX too short: {p} ({len(doc.paragraphs)} < {an1_segs})"
        for idx_name in ("00_MUC_LUC_AN_TAP1_CHUONG_1_3.md", "00_MUC_LUC_AN_TAP1_CHUONG_1_3.html"):
            idx_txt = _check_clean_an1(PUBLISH_AN_V1_DIR / idx_name, check_ai=True)
            assert str(len(AN_V1_UIDS)) in idx_txt and f"{an1_segs:,}" in idx_txt, f"AN Vol 1 index missing totals: {idx_name}"
            for marker in ("an3.65", "Kālāma", "an3.100", "cục muối", "paṇṇāsaka", "an2.179:1.6"):
                assert marker in idx_txt, f"AN Vol 1 index missing editorial note '{marker}': {idx_name}"
            if idx_name.endswith(".html"):
                for rel in re.findall(r'href="([^"#]+)"', idx_txt):
                    if not rel.startswith(("http:", "https:", "mailto:")):
                        tgt = (PUBLISH_AN_V1_DIR / rel).resolve()
                        assert tgt.exists() and tgt.stat().st_size > 0, f"Broken AN Vol 1 HTML index link: {rel}"
            else:
                assert not re.search(r"<[a-zA-Z][^>]*>", idx_txt), f"Unexpected raw HTML tag in {idx_name}"
                for rel in re.findall(r"\[[^\]]+\]\(([^)#]+)\)", idx_txt):
                    tgt = (PUBLISH_AN_V1_DIR / rel).resolve()
                    assert tgt.exists() and tgt.stat().st_size > 0, f"Broken AN Vol 1 MD index link: {rel}"
        print(f"[BOOK BUNDLE VERIFIED] AN Vol 1 (AN 1-3) 2x consolidated DOCX ({len(AN_V1_UIDS)} files, {an1_segs:,} segs) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_AN_V1_DIR / "BAO_CAO_KIEM_DINH_AN_TAP1.md"
        rep_txt = _check_clean_an1(rep_path, check_ai=False)
        rep_sec1 = rep_txt.split("## 2.", 1)[0]
        rep_sec3 = rep_txt.split("## 3.", 1)[1] if "## 3." in rep_txt else ""
        assert rep_sec3, "AN Vol 1 report missing Section 3"
        for sec_lbl, sec_txt in (("Section 1", rep_sec1), ("Section 3", rep_sec3)):
            for pat in _ai_pats_an1:
                assert not re.search(pat, sec_txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {sec_lbl} of {rep_path.name}"
        for marker in ("an3.65", "Kesamutta", "Kālāma", "Kesaputta", "an3.100", "Loṇakapallasutta", "cục muối", "paṇṇāsaka", "an2.179:1.6", "an2.117:1.6", "an3.102:5.5", "an3.155:7.5", "an3.183-352:8.5"):
            assert marker in rep_sec3, f"AN Vol 1 report Section 3 missing harmonization marker: {marker}"
        empty_cells = [ln for ln in rep_txt.splitlines() if ln.startswith("| `") and re.search(r"\|\s*\|", ln)]
        assert not empty_cells, f"Empty table cells in AN Vol 1 report: {empty_cells[:5]}"
        for bid in AN_V1_BATCH_IDS:
            assert f"| `{bid}` |" in rep_txt, f"Missing batch {bid} in AN Vol 1 report"
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
            assert binfo.get("status") == "PUBLISHED", f"Batch {bid} status={binfo.get('status')}"
        for uid in AN_V1_UIDS:
            sinfo = state["suttas"][uid]
            assert sinfo.get("status") == "PUBLISHED", f"Sutta {uid} status={sinfo.get('status')}"
            assert sinfo.get("bilara_json_sha256"), f"Sutta {uid} missing bilara_json_sha256"
        print(f"[STATE VERIFIED] {len(AN_V1_UIDS)}/{len(AN_V1_UIDS)} AN Vol 1 files & {len(AN_V1_BATCH_IDS)}/{len(AN_V1_BATCH_IDS)} batches | {len(AN_V1_BATCH_IDS)*3}/{len(AN_V1_BATCH_IDS)*3} subagents 0% compaction | 100% PUBLISHED")

        master_md = PUBLISH_GD5_DIR / "00_MUC_LUC_TONG_HOP_TANG_CHI_BO_KINH.md"
        master_html = PUBLISH_GD5_DIR / "00_MUC_LUC_TONG_HOP_TANG_CHI_BO_KINH.html"
        md_txt = _check_clean_an1(master_md, check_ai=True)
        html_txt = _check_clean_an1(master_html, check_ai=True)
        assert not re.search(r"<[a-zA-Z][^>]*>", md_txt), "Unexpected raw HTML tag in GD5 Master Index MD"
        for label, txt in (("MD", md_txt), ("HTML", html_txt)):
            assert str(len(AN_V1_UIDS)) in txt and f"{an1_segs:,}" in txt, f"GD5 Master Index {label} missing totals ({len(AN_V1_UIDS)}, {an1_segs:,})"
            assert "01_Chuong_1_3_Ekaka_Tika_Nipata_AN1_3" in txt, f"GD5 Master Index {label} missing Vol 1 folder"
        md_links = re.findall(r"\[[^\]]+\]\(([^)#]+)\)", md_txt)
        html_links = [lnk for lnk in re.findall(r'href="([^"#]+)"', html_txt) if not lnk.startswith(("http:", "https:", "mailto:"))]
        for rel in set(md_links + html_links):
            target = (PUBLISH_GD5_DIR / rel).resolve()
            assert target.exists() and target.stat().st_size > 0, f"Broken or empty GD5 Master Index link: {rel} -> {target}"
        print(f"[GD5 MASTER INDEX VERIFIED] AN Vol 1 (AN 1-3): {len(AN_V1_UIDS)} files | {an1_segs:,} segs | {len(set(md_links + html_links))} unique relative links 100% resolved")

        for uid, key in [
            ("an1.1-10", "an1.1:0.2"),
            ("an1.188-197", "an1.188:0.2"),
            ("an1.616-627", "an1.616:0.2"),
            ("an2.1-10", "an2.1:1.0"),
            ("an2.163-179", "an2.179:1.6"),
            ("an3.1", "an3.1:0.3"),
            ("an3.65", "an3.65:0.3"),
            ("an3.70", "an3.70:0.3"),
            ("an3.80", "an3.80:0.3"),
            ("an3.91", "an3.91:0.3"),
            ("an3.100", "an3.100:0.3"),
            ("an3.116", "an3.116:0.3"),
            ("an3.124", "an3.124:0.3"),
            ("an3.133", "an3.133:0.3"),
            ("an3.183-352", "an3.183-352:8.6"),
        ]:
            jdata = json.loads((PUBLISH_AN_V1_DIR / "Bilara_JSON" / f"{uid}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            val = jdata.get(key, "")
            assert val, f"Missing spot-check key {key} in {uid}"
            print(f"SPOT {uid} ({key}): {val[:110]}")

    if args.phase in ("phase5_v2", "all"):
        _ai_pats_an2 = (
            r"\btóm lại là\b",
            r"(?:^|[.!?…;—\n]\s*)hơn nữa,",
            r"\bbên cạnh đó,",
            r"\bđáng chú ý là\b",
            r"\bcần lưu ý rằng\b",
            r"\bcó thể thấy rằng\b",
            r"\bmột cách tổng thể\b",
        )

        def _check_clean_an2(path, check_ai: bool = False) -> str:
            assert path.exists() and path.stat().st_size > 0, f"Missing or empty deliverable: {path}"
            txt = path.read_text(encoding="utf-8")
            assert "\u00d0" not in txt, f"Found Icelandic ETH 'Ð' in {path.name}"
            assert "?utm_source=" not in txt, f"Found utm_source in {path.name}"
            assert not re.search(r"\b[Ss]anh\b", txt), f"Found forbidden 'sanh' in {path.name}"
            assert not re.search(r"\b[Nn]hứt\b", txt), f"Found forbidden 'nhứt' in {path.name}"
            assert not re.search(r"[Tt]ỳ[\s-]kheo", txt), f"Found forbidden 'Tỳ-kheo' in {path.name}"
            if check_ai:
                for pat in _ai_pats_an2:
                    assert not re.search(pat, txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {path.name}"
            return txt

        an2_segs = 0
        for u in AN_V2_UIDS:
            jdata = json.loads((PUBLISH_AN_V2_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            an2_segs += len(jdata)
            for k, v in jdata.items():
                for pat in _ai_pats_an2:
                    assert not re.search(pat, v, flags=re.IGNORECASE), f"Found AI connector {pat} in {k}: {v[:120]}"

        for fname in (
            "AN_Tap2_Chuong_4_Tron_Bo_Ban_Doc_Tinh_Gon.docx",
            "AN_Tap2_Chuong_4_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx",
        ):
            p = PUBLISH_AN_V2_DIR / fname
            assert p.exists() and p.stat().st_size > 0, f"Missing or empty AN Vol 2 DOCX: {p}"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= an2_segs, f"AN Vol 2 Book DOCX too short: {p} ({len(doc.paragraphs)} < {an2_segs})"
        for idx_name in ("00_MUC_LUC_AN_TAP2_CHUONG_4.md", "00_MUC_LUC_AN_TAP2_CHUONG_4.html"):
            idx_txt = _check_clean_an2(PUBLISH_AN_V2_DIR / idx_name, check_ai=True)
            assert str(len(AN_V2_UIDS)) in idx_txt and f"{an2_segs:,}" in idx_txt, f"AN Vol 2 index missing totals: {idx_name}"
            for marker in ("an4.80:2.8", "an4.106:1.1", "an4.162", "an4.199", "an4.200:19.5", "an4.220:2.6", "Mālukyaputta"):
                assert marker in idx_txt, f"AN Vol 2 index missing editorial note '{marker}': {idx_name}"
            if idx_name.endswith(".html"):
                for rel in re.findall(r'href="([^"#]+)"', idx_txt):
                    if not rel.startswith(("http:", "https:", "mailto:")):
                        tgt = (PUBLISH_AN_V2_DIR / rel).resolve()
                        assert tgt.exists() and tgt.stat().st_size > 0, f"Broken AN Vol 2 HTML index link: {rel}"
            else:
                assert not re.search(r"<[a-zA-Z][^>]*>", idx_txt), f"Unexpected raw HTML tag in {idx_name}"
                for rel in re.findall(r"\[[^\]]+\]\(([^)#]+)\)", idx_txt):
                    tgt = (PUBLISH_AN_V2_DIR / rel).resolve()
                    assert tgt.exists() and tgt.stat().st_size > 0, f"Broken AN Vol 2 MD index link: {rel}"
        print(f"[BOOK BUNDLE VERIFIED] AN Vol 2 (AN 4) 2x consolidated DOCX ({len(AN_V2_UIDS)} files, {an2_segs:,} segs) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_AN_V2_DIR / "BAO_CAO_KIEM_DINH_AN_TAP2.md"
        rep_txt = _check_clean_an2(rep_path, check_ai=False)
        rep_sec1 = rep_txt.split("## 2.", 1)[0]
        rep_sec3 = rep_txt.split("## 3.", 1)[1] if "## 3." in rep_txt else ""
        assert rep_sec3, "AN Vol 2 report missing Section 3"
        for sec_lbl, sec_txt in (("Section 1", rep_sec1), ("Section 3", rep_sec3)):
            for pat in _ai_pats_an2:
                assert not re.search(pat, sec_txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {sec_lbl} of {rep_path.name}"
        for marker in ("an4.80:2.8", "an4.106:1.1", "an4.162", "an4.199", "an4.200:19.5", "an4.220:2.6", "an4.253:2.5", "Mālukyaputta", "510"):
            assert marker in rep_sec3, f"AN Vol 2 report Section 3 missing harmonization marker: {marker}"
        empty_cells = [ln for ln in rep_txt.splitlines() if ln.startswith("| `") and re.search(r"\|\s*\|", ln)]
        assert not empty_cells, f"Empty table cells in AN Vol 2 report: {empty_cells[:5]}"
        for bid in AN_V2_BATCH_IDS:
            assert f"| `{bid}` |" in rep_txt, f"Missing batch {bid} in AN Vol 2 report"
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
            assert binfo.get("status") == "PUBLISHED", f"Batch {bid} status={binfo.get('status')}"
        for uid in AN_V2_UIDS:
            sinfo = state["suttas"][uid]
            assert sinfo.get("status") == "PUBLISHED", f"Sutta {uid} status={sinfo.get('status')}"
            assert sinfo.get("bilara_json_sha256"), f"Sutta {uid} missing bilara_json_sha256"
        print(f"[STATE VERIFIED] {len(AN_V2_UIDS)}/{len(AN_V2_UIDS)} AN Vol 2 files & {len(AN_V2_BATCH_IDS)}/{len(AN_V2_BATCH_IDS)} batches | {len(AN_V2_BATCH_IDS)*3}/{len(AN_V2_BATCH_IDS)*3} subagents 0% compaction | 100% PUBLISHED")

        master_md = PUBLISH_GD5_DIR / "00_MUC_LUC_TONG_HOP_TANG_CHI_BO_KINH.md"
        master_html = PUBLISH_GD5_DIR / "00_MUC_LUC_TONG_HOP_TANG_CHI_BO_KINH.html"
        md_txt = _check_clean_an2(master_md, check_ai=True)
        html_txt = _check_clean_an2(master_html, check_ai=True)
        assert not re.search(r"<[a-zA-Z][^>]*>", md_txt), "Unexpected raw HTML tag in GD5 Master Index MD"
        an1_segs_tot = sum(
            len(json.loads((PUBLISH_AN_V1_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8")))
            for u in AN_V1_UIDS
        )
        grand_an_files = len(AN_V1_UIDS) + len(AN_V2_UIDS)
        grand_an_segs = an1_segs_tot + an2_segs
        for label, txt in (("MD", md_txt), ("HTML", html_txt)):
            assert str(grand_an_files) in txt and f"{grand_an_segs:,}" in txt, f"GD5 Master Index {label} missing totals ({grand_an_files}, {grand_an_segs:,})"
            assert "01_Chuong_1_3_Ekaka_Tika_Nipata_AN1_3" in txt, f"GD5 Master Index {label} missing Vol 1 folder"
            assert "02_Chuong_4_Catukkanipata_AN4" in txt, f"GD5 Master Index {label} missing Vol 2 folder"
        md_links = re.findall(r"\[[^\]]+\]\(([^)#]+)\)", md_txt)
        html_links = [lnk for lnk in re.findall(r'href="([^"#]+)"', html_txt) if not lnk.startswith(("http:", "https:", "mailto:"))]
        for rel in set(md_links + html_links):
            target = (PUBLISH_GD5_DIR / rel).resolve()
            assert target.exists() and target.stat().st_size > 0, f"Broken or empty GD5 Master Index link: {rel} -> {target}"
        print(f"[GD5 MASTER INDEX VERIFIED] AN Vol 1–2 (AN 1–4): {grand_an_files} files | {grand_an_segs:,} segs | {len(set(md_links + html_links))} unique relative links 100% resolved")

        for uid, key in [
            ("an4.1", "an4.1:0.3"),
            ("an4.37", "an4.37:0.3"),
            ("an4.45", "an4.45:0.3"),
            ("an4.163", "an4.163:0.3"),
            ("an4.199", "an4.199:0.3"),
            ("an4.200", "an4.200:19.5"),
            ("an4.234", "an4.234:0.3"),
            ("an4.249", "an4.249:0.3"),
            ("an4.253", "an4.253:2.5"),
            ("an4.257", "an4.257:0.3"),
            ("an4.265", "an4.265:2.1"),
            ("an4.277-303", "an4.277-303:1.2"),
            ("an4.304-783", "an4.304-783:1.5"),
        ]:
            jdata = json.loads((PUBLISH_AN_V2_DIR / "Bilara_JSON" / f"{uid}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            val = jdata.get(key, "")
            assert val, f"Missing spot-check key {key} in {uid}"
            print(f"SPOT {uid} ({key}): {val[:110]}")

    if args.phase in ("phase5_v3", "all"):
        _ai_pats_an3 = (
            r"\btóm lại là\b",
            r"(?:^|[.!?…;—\n]\s*)hơn nữa,",
            r"\bbên cạnh đó,",
            r"\bđáng chú ý là\b",
            r"\bcần lưu ý rằng\b",
            r"\bcó thể thấy rằng\b",
            r"\bmột cách tổng thể\b",
        )

        def _check_clean_an3(path, check_ai: bool = False) -> str:
            assert path.exists() and path.stat().st_size > 0, f"Missing or empty deliverable: {path}"
            txt = path.read_text(encoding="utf-8")
            assert "\u00d0" not in txt, f"Found Icelandic ETH 'Ð' in {path.name}"
            assert "?utm_source=" not in txt, f"Found utm_source in {path.name}"
            assert not re.search(r"\b[Ss]anh\b", txt), f"Found forbidden 'sanh' in {path.name}"
            assert not re.search(r"\b[Nn]hứt\b", txt), f"Found forbidden 'nhứt' in {path.name}"
            assert not re.search(r"[Tt]ỳ[\s-]kheo", txt), f"Found forbidden 'Tỳ-kheo' in {path.name}"
            if check_ai:
                for pat in _ai_pats_an3:
                    assert not re.search(pat, txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {path.name}"
            return txt

        an3_segs = 0
        for u in AN_V3_UIDS:
            jdata = json.loads((PUBLISH_AN_V3_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            an3_segs += len(jdata)
            for k, v in jdata.items():
                for pat in _ai_pats_an3:
                    assert not re.search(pat, v, flags=re.IGNORECASE), f"Found AI connector {pat} in {k}: {v[:120]}"

        for fname in (
            "AN_Tap3_Chuong_5_Tron_Bo_Ban_Doc_Tinh_Gon.docx",
            "AN_Tap3_Chuong_5_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx",
        ):
            p = PUBLISH_AN_V3_DIR / fname
            assert p.exists() and p.stat().st_size > 0, f"Missing or empty AN Vol 3 DOCX: {p}"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= an3_segs, f"AN Vol 3 Book DOCX too short: {p} ({len(doc.paragraphs)} < {an3_segs})"
        for idx_name in ("00_MUC_LUC_AN_TAP3_CHUONG_5.md", "00_MUC_LUC_AN_TAP3_CHUONG_5.html"):
            idx_txt = _check_clean_an3(PUBLISH_AN_V3_DIR / idx_name, check_ai=True)
            assert str(len(AN_V3_UIDS)) in idx_txt and f"{an3_segs:,}" in idx_txt, f"AN Vol 3 index missing totals: {idx_name}"
            for marker in ("an5.100", "an5.112", "an5.162", "an5.170:2.7", "an5.179:9.2", "an5.192", "an5.232:1.3", "an5.251:0.3", "Kimila", "Madhurā"):
                assert marker in idx_txt, f"AN Vol 3 index missing editorial note '{marker}': {idx_name}"
            if idx_name.endswith(".html"):
                for rel in re.findall(r'href="([^"#]+)"', idx_txt):
                    if not rel.startswith(("http:", "https:", "mailto:")):
                        tgt = (PUBLISH_AN_V3_DIR / rel).resolve()
                        assert tgt.exists() and tgt.stat().st_size > 0, f"Broken AN Vol 3 HTML index link: {rel}"
            else:
                assert not re.search(r"<[a-zA-Z][^>]*>", idx_txt), f"Unexpected raw HTML tag in {idx_name}"
                for rel in re.findall(r"\[[^\]]+\]\(([^)#]+)\)", idx_txt):
                    tgt = (PUBLISH_AN_V3_DIR / rel).resolve()
                    assert tgt.exists() and tgt.stat().st_size > 0, f"Broken AN Vol 3 MD index link: {rel}"
        print(f"[BOOK BUNDLE VERIFIED] AN Vol 3 (AN 5) 2x consolidated DOCX ({len(AN_V3_UIDS)} files, {an3_segs:,} segs) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_AN_V3_DIR / "BAO_CAO_KIEM_DINH_AN_TAP3.md"
        rep_txt = _check_clean_an3(rep_path, check_ai=False)
        rep_sec1 = rep_txt.split("## 2.", 1)[0]
        rep_sec3 = rep_txt.split("## 3.", 1)[1] if "## 3." in rep_txt else ""
        assert rep_sec3, "AN Vol 3 report missing Section 3"
        for sec_lbl, sec_txt in (("Section 1", rep_sec1), ("Section 3", rep_sec3)):
            for pat in _ai_pats_an3:
                assert not re.search(pat, sec_txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {sec_lbl} of {rep_path.name}"
        for marker in ("an5.100", "an5.112", "an5.162", "an5.170:2.7", "an5.179:9.2", "an5.192", "an5.232:1.3", "an5.250", "an5.251:0.3", "an5.308-1152:4.13", "Kakudha", "Kimila", "Madhurā"):
            assert marker in rep_sec3, f"AN Vol 3 report Section 3 missing marker: {marker}"
        empty_cells = [ln for ln in rep_txt.splitlines() if ln.startswith("| `") and re.search(r"\|\s*\|", ln)]
        assert not empty_cells, f"Empty table cells in AN Vol 3 report: {empty_cells[:5]}"
        for bid in AN_V3_BATCH_IDS:
            assert f"| `{bid}` |" in rep_txt, f"Missing batch {bid} in AN Vol 3 report"
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
            assert binfo.get("status") == "PUBLISHED", f"Batch {bid} status={binfo.get('status')}"
        for uid in AN_V3_UIDS:
            sinfo = state["suttas"][uid]
            assert sinfo.get("status") == "PUBLISHED", f"Sutta {uid} status={sinfo.get('status')}"
            assert sinfo.get("bilara_json_sha256"), f"Sutta {uid} missing bilara_json_sha256"
        print(f"[STATE VERIFIED] {len(AN_V3_UIDS)}/{len(AN_V3_UIDS)} AN Vol 3 files & {len(AN_V3_BATCH_IDS)}/{len(AN_V3_BATCH_IDS)} batches | {len(AN_V3_BATCH_IDS)*3}/{len(AN_V3_BATCH_IDS)*3} subagents 0% compaction | 100% PUBLISHED")

        master_md = PUBLISH_GD5_DIR / "00_MUC_LUC_TONG_HOP_TANG_CHI_BO_KINH.md"
        master_html = PUBLISH_GD5_DIR / "00_MUC_LUC_TONG_HOP_TANG_CHI_BO_KINH.html"
        md_txt = _check_clean_an3(master_md, check_ai=True)
        html_txt = _check_clean_an3(master_html, check_ai=True)
        assert not re.search(r"<[a-zA-Z][^>]*>", md_txt), "Unexpected raw HTML tag in GD5 Master Index MD"
        an1_segs_tot = sum(len(json.loads((PUBLISH_AN_V1_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))) for u in AN_V1_UIDS)
        an2_segs_tot = sum(len(json.loads((PUBLISH_AN_V2_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))) for u in AN_V2_UIDS)
        grand_an_files = len(AN_V1_UIDS) + len(AN_V2_UIDS) + len(AN_V3_UIDS)
        grand_an_segs = an1_segs_tot + an2_segs_tot + an3_segs
        for label, txt in (("MD", md_txt), ("HTML", html_txt)):
            assert str(grand_an_files) in txt and f"{grand_an_segs:,}" in txt, f"GD5 Master Index {label} missing totals ({grand_an_files}, {grand_an_segs:,})"
            for fld in ("01_Chuong_1_3_Ekaka_Tika_Nipata_AN1_3", "02_Chuong_4_Catukkanipata_AN4", "03_Chuong_5_Pancakanipata_AN5"):
                assert fld in txt, f"GD5 Master Index {label} missing folder {fld}"
        md_links = re.findall(r"\[[^\]]+\]\(([^)#]+)\)", md_txt)
        html_links = [lnk for lnk in re.findall(r'href="([^"#]+)"', html_txt) if not lnk.startswith(("http:", "https:", "mailto:"))]
        for rel in set(md_links + html_links):
            target = (PUBLISH_GD5_DIR / rel).resolve()
            assert target.exists() and target.stat().st_size > 0, f"Broken or empty GD5 Master Index link: {rel} -> {target}"
        print(f"[GD5 MASTER INDEX VERIFIED] AN Vol 1–3 (AN 1–5): {grand_an_files} files | {grand_an_segs:,} segs | {len(set(md_links + html_links))} unique relative links 100% resolved")

        for uid, key in [
            ("an5.1", "an5.1:0.3"),
            ("an5.100", "an5.100:6.8"),
            ("an5.112", "an5.112:1.3"),
            ("an5.162", "an5.162:2.9"),
            ("an5.170", "an5.170:2.7"),
            ("an5.179", "an5.179:9.2"),
            ("an5.192", "an5.192:5.4"),
            ("an5.195", "an5.195:1.2"),
            ("an5.201", "an5.201:1.1"),
            ("an5.220", "an5.220:0.3"),
            ("an5.251", "an5.251:0.3"),
            ("an5.303", "an5.303:0.3"),
            ("an5.308-1152", "an5.308-1152:4.13"),
        ]:
            jdata = json.loads((PUBLISH_AN_V3_DIR / "Bilara_JSON" / f"{uid}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            val = jdata.get(key, "")
            assert val, f"Missing spot-check key {key} in {uid}"
            print(f"SPOT {uid} ({key}): {val[:110]}")

    if args.phase in ("phase5_v4", "all"):
        _ai_pats_an4 = (
            r"\btóm lại là\b",
            r"(?:^|[.!?…;—\n]\s*)hơn nữa,",
            r"\bbên cạnh đó,",
            r"\bđáng chú ý là\b",
            r"\bcần lưu ý rằng\b",
            r"\bcó thể thấy rằng\b",
            r"\bmột cách tổng thể\b",
        )

        def _check_clean_an4(path, check_ai: bool = False) -> str:
            assert path.exists() and path.stat().st_size > 0, f"Missing or empty deliverable: {path}"
            txt = path.read_text(encoding="utf-8")
            assert "\u00d0" not in txt, f"Found Icelandic ETH 'Ð' in {path.name}"
            assert "?utm_source=" not in txt, f"Found utm_source in {path.name}"
            assert not re.search(r"\b[Ss]anh\b", txt), f"Found forbidden 'sanh' in {path.name}"
            assert not re.search(r"\b[Nn]hứt\b", txt), f"Found forbidden 'nhứt' in {path.name}"
            assert not re.search(r"[Tt]ỳ[\s-]kheo", txt), f"Found forbidden 'Tỳ-kheo' in {path.name}"
            if check_ai:
                for pat in _ai_pats_an4:
                    assert not re.search(pat, txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {path.name}"
            return txt

        an4_segs = 0
        for u in AN_V4_UIDS:
            jdata = json.loads((PUBLISH_AN_V4_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            an4_segs += len(jdata)
            for k, v in jdata.items():
                for pat in _ai_pats_an4:
                    assert not re.search(pat, v, flags=re.IGNORECASE), f"Found AI connector {pat} in {k}: {v[:120]}"
                if k.endswith(":0.3"):
                    assert "(" not in v and ")" not in v, f"Unexpected parens in {k}: {v}"

        for fname in (
            "AN_Tap4_Chuong_6_7_Tron_Bo_Ban_Doc_Tinh_Gon.docx",
            "AN_Tap4_Chuong_6_7_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx",
        ):
            p = PUBLISH_AN_V4_DIR / fname
            assert p.exists() and p.stat().st_size > 0, f"Missing or empty AN Vol 4 DOCX: {p}"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= an4_segs, f"AN Vol 4 Book DOCX too short: {p} ({len(doc.paragraphs)} < {an4_segs})"
        for idx_name in ("00_MUC_LUC_AN_TAP4_CHUONG_6_7.md", "00_MUC_LUC_AN_TAP4_CHUONG_6_7.html"):
            idx_txt = _check_clean_an4(PUBLISH_AN_V4_DIR / idx_name, check_ai=True)
            assert str(len(AN_V4_UIDS)) in idx_txt and f"{an4_segs:,}" in idx_txt, f"AN Vol 4 index missing totals: {idx_name}"
            for marker in ("an7.55:5.3", "an7.66", "an7.73:3.7", "an7.74:11.1", "an7.95:3.3", "an7.96-614:16.4", "an6.170-649:1.30", "an7.645-1124:2.4", "Jāṇussoṇi", "Koviḷāra"):
                assert marker in idx_txt, f"AN Vol 4 index missing editorial note '{marker}': {idx_name}"
            if idx_name.endswith(".html"):
                for rel in re.findall(r'href="([^"#]+)"', idx_txt):
                    if not rel.startswith(("http:", "https:", "mailto:")):
                        tgt = (PUBLISH_AN_V4_DIR / rel).resolve()
                        assert tgt.exists() and tgt.stat().st_size > 0, f"Broken AN Vol 4 HTML index link: {rel}"
            else:
                assert not re.search(r"<[a-zA-Z][^>]*>", idx_txt), f"Unexpected raw HTML tag in {idx_name}"
                for rel in re.findall(r"\[[^\]]+\]\(([^)#]+)\)", idx_txt):
                    tgt = (PUBLISH_AN_V4_DIR / rel).resolve()
                    assert tgt.exists() and tgt.stat().st_size > 0, f"Broken AN Vol 4 MD index link: {rel}"
        print(f"[BOOK BUNDLE VERIFIED] AN Vol 4 (AN 6–7) 2x consolidated DOCX ({len(AN_V4_UIDS)} files, {an4_segs:,} segs) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_AN_V4_DIR / "BAO_CAO_KIEM_DINH_AN_TAP4.md"
        rep_txt = _check_clean_an4(rep_path, check_ai=False)
        rep_sec1 = rep_txt.split("## 2.", 1)[0]
        rep_sec3 = rep_txt.split("## 3.", 1)[1] if "## 3." in rep_txt else ""
        assert rep_sec3, "AN Vol 4 report missing Section 3"
        for sec_lbl, sec_txt in (("Section 1", rep_sec1), ("Section 3", rep_sec3)):
            for pat in _ai_pats_an4:
                assert not re.search(pat, sec_txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {sec_lbl} of {rep_path.name}"
        for marker in ("an6.54:19.7", "an6.170-649:1.30", "an7.53:12.4", "an7.55:5.3", "an7.66", "an7.73:3.7", "an7.74:11.1", "an7.85–92", "an7.94:2.1–2.4", "an7.95:3.3", "an7.96-614:16.4–16.5", "an7.645-1124:2.4", "Jāṇussoṇi", "kapimiddhopi"):
            assert marker in rep_sec3, f"AN Vol 4 report Section 3 missing marker: {marker}"
        empty_cells = [ln for ln in rep_txt.splitlines() if ln.startswith("| `") and re.search(r"\|\s*\|", ln)]
        assert not empty_cells, f"Empty table cells in AN Vol 4 report: {empty_cells[:5]}"
        for bid in AN_V4_BATCH_IDS:
            assert f"| `{bid}` |" in rep_txt, f"Missing batch {bid} in AN Vol 4 report"
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
            assert binfo.get("status") == "PUBLISHED", f"Batch {bid} status={binfo.get('status')}"
        for uid in AN_V4_UIDS:
            sinfo = state["suttas"][uid]
            assert sinfo.get("status") == "PUBLISHED", f"Sutta {uid} status={sinfo.get('status')}"
            assert sinfo.get("bilara_json_sha256"), f"Sutta {uid} missing bilara_json_sha256"
        print(f"[STATE VERIFIED] {len(AN_V4_UIDS)}/{len(AN_V4_UIDS)} AN Vol 4 files & {len(AN_V4_BATCH_IDS)}/{len(AN_V4_BATCH_IDS)} batches | {len(AN_V4_BATCH_IDS)*3}/{len(AN_V4_BATCH_IDS)*3} subagents 0% compaction | 100% PUBLISHED")

        master_md = PUBLISH_GD5_DIR / "00_MUC_LUC_TONG_HOP_TANG_CHI_BO_KINH.md"
        master_html = PUBLISH_GD5_DIR / "00_MUC_LUC_TONG_HOP_TANG_CHI_BO_KINH.html"
        md_txt = _check_clean_an4(master_md, check_ai=True)
        html_txt = _check_clean_an4(master_html, check_ai=True)
        assert not re.search(r"<[a-zA-Z][^>]*>", md_txt), "Unexpected raw HTML tag in GD5 Master Index MD"
        an1_segs_tot = sum(len(json.loads((PUBLISH_AN_V1_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))) for u in AN_V1_UIDS)
        an2_segs_tot = sum(len(json.loads((PUBLISH_AN_V2_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))) for u in AN_V2_UIDS)
        an3_segs_tot = sum(len(json.loads((PUBLISH_AN_V3_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))) for u in AN_V3_UIDS)
        grand_an_files = len(AN_V1_UIDS) + len(AN_V2_UIDS) + len(AN_V3_UIDS) + len(AN_V4_UIDS)
        grand_an_segs = an1_segs_tot + an2_segs_tot + an3_segs_tot + an4_segs
        for label, txt in (("MD", md_txt), ("HTML", html_txt)):
            assert str(grand_an_files) in txt and f"{grand_an_segs:,}" in txt, f"GD5 Master Index {label} missing totals ({grand_an_files}, {grand_an_segs:,})"
            for fld in ("01_Chuong_1_3_Ekaka_Tika_Nipata_AN1_3", "02_Chuong_4_Catukkanipata_AN4", "03_Chuong_5_Pancakanipata_AN5", "04_Chuong_6_7_Chakka_Sattaka_Nipata_AN6_7"):
                assert fld in txt, f"GD5 Master Index {label} missing folder {fld}"
        md_links = re.findall(r"\[[^\]]+\]\(([^)#]+)\)", md_txt)
        html_links = [lnk for lnk in re.findall(r'href="([^"#]+)"', html_txt) if not lnk.startswith(("http:", "https:", "mailto:"))]
        for rel in set(md_links + html_links):
            target = (PUBLISH_GD5_DIR / rel).resolve()
            assert target.exists() and target.stat().st_size > 0, f"Broken or empty GD5 Master Index link: {rel} -> {target}"
        print(f"[GD5 MASTER INDEX VERIFIED] AN Vol 1–4 (AN 1–7): {grand_an_files} files | {grand_an_segs:,} segs | {len(set(md_links + html_links))} unique relative links 100% resolved")

        for uid, key in [
            ("an6.1", "an6.1:0.3"),
            ("an6.54", "an6.54:19.7"),
            ("an6.170-649", "an6.170-649:1.30"),
            ("an7.1", "an7.1:0.3"),
            ("an7.53", "an7.53:12.4"),
            ("an7.55", "an7.55:5.3"),
            ("an7.66", "an7.66:1.2"),
            ("an7.74", "an7.74:11.1"),
            ("an7.90", "an7.90:0.3"),
            ("an7.94", "an7.94:2.4"),
            ("an7.95", "an7.95:3.3"),
            ("an7.96-614", "an7.96-614:16.5"),
            ("an7.645-1124", "an7.645-1124:2.4"),
        ]:
            jdata = json.loads((PUBLISH_AN_V4_DIR / "Bilara_JSON" / f"{uid}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            val = jdata.get(key, "")
            assert val, f"Missing spot-check key {key} in {uid}"
            print(f"SPOT {uid} ({key}): {val[:110]}")

    if args.phase in ("phase5_v5", "all"):
        _ai_pats_an5 = (
            r"\bTóm\s+lại\s+là\b",
            r"(?:^|[.!?;:“‘\"—]\s*)Hơn\s+nữa,",
            r"\bBên\s+cạnh\s+đó,",
            r"\bĐáng\s+chú\s+ý\s+là\b",
            r"\bCần\s+lưu\s+ý\s+rằng\b",
            r"\bCó\s+thể\s+thấy\s+rằng\b",
            r"\bMột\s+cách\s+tổng\s+thể\b",
            r"\bNhìn\s+chung,",
        )

        def _check_clean_an5(path, check_ai: bool = False) -> str:
            assert path.exists() and path.stat().st_size > 0, f"Missing or empty deliverable: {path}"
            txt = path.read_text(encoding="utf-8")
            assert "\u00d0" not in txt, f"Found Icelandic ETH 'Ð' in {path.name}"
            assert "?utm_source=" not in txt, f"Found utm_source in {path.name}"
            assert not re.search(r"\b[Ss]anh\b", txt), f"Found forbidden 'sanh' in {path.name}"
            assert not re.search(r"\b[Nn]hứt\b", txt), f"Found forbidden 'nhứt' in {path.name}"
            assert not re.search(r"[Tt]ỳ[\s-]kheo", txt), f"Found forbidden 'Tỳ-kheo' in {path.name}"
            if check_ai:
                for pat in _ai_pats_an5:
                    assert not re.search(pat, txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {path.name}"
            return txt

        an5_segs = 0
        for u in AN_V5_UIDS:
            jdata = json.loads((PUBLISH_AN_V5_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            an5_segs += len(jdata)
            for k, v in jdata.items():
                for pat in _ai_pats_an5:
                    assert not re.search(pat, v, flags=re.IGNORECASE), f"Found AI connector {pat} in {k}: {v[:120]}"
                if k.endswith(":0.3"):
                    assert "(" not in v and ")" not in v, f"Unexpected parens in {k}: {v}"

        for fname in (
            "AN_Tap5_Chuong_8_9_Tron_Bo_Ban_Doc_Tinh_Gon.docx",
            "AN_Tap5_Chuong_8_9_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx",
        ):
            p = PUBLISH_AN_V5_DIR / fname
            assert p.exists() and p.stat().st_size > 0, f"Missing or empty AN Vol 5 DOCX: {p}"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= an5_segs, f"AN Vol 5 Book DOCX too short: {p} ({len(doc.paragraphs)} < {an5_segs})"
        for idx_name in ("00_MUC_LUC_AN_TAP5_CHUONG_8_9.md", "00_MUC_LUC_AN_TAP5_CHUONG_8_9.html"):
            idx_txt = _check_clean_an5(PUBLISH_AN_V5_DIR / idx_name, check_ai=True)
            assert str(len(AN_V5_UIDS)) in idx_txt and f"{an5_segs:,}" in idx_txt, f"AN Vol 5 index missing totals: {idx_name}"
            for marker in ("an8.51", "an8.91-117", "an9.20:4.3", "an9.26:6.1", "an9.38:2.8", "an9.39:7.2", "an9.62:0.3", "an8.148-627:1.27", "an9.113-432:1.28", "Mahāpajāpatī Gotamī", "Velāma"):
                assert marker in idx_txt, f"AN Vol 5 index missing editorial note '{marker}': {idx_name}"
            if idx_name.endswith(".html"):
                for rel in re.findall(r'href="([^"#]+)"', idx_txt):
                    if not rel.startswith(("http:", "https:", "mailto:")):
                        tgt = (PUBLISH_AN_V5_DIR / rel).resolve()
                        assert tgt.exists() and tgt.stat().st_size > 0, f"Broken AN Vol 5 HTML index link: {rel}"
            else:
                assert not re.search(r"<[a-zA-Z][^>]*>", idx_txt), f"Unexpected raw HTML tag in {idx_name}"
                for rel in re.findall(r"\[[^\]]+\]\(([^)#]+)\)", idx_txt):
                    tgt = (PUBLISH_AN_V5_DIR / rel).resolve()
                    assert tgt.exists() and tgt.stat().st_size > 0, f"Broken AN Vol 5 MD index link: {rel}"
        print(f"[BOOK BUNDLE VERIFIED] AN Vol 5 (AN 8–9) 2x consolidated DOCX ({len(AN_V5_UIDS)} files, {an5_segs:,} segs) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_AN_V5_DIR / "BAO_CAO_KIEM_DINH_AN_TAP5.md"
        rep_txt = _check_clean_an5(rep_path, check_ai=False)
        rep_sec1 = rep_txt.split("## 2.", 1)[0]
        rep_sec3 = rep_txt.split("## 3.", 1)[1] if "## 3." in rep_txt else ""
        assert rep_sec3, "AN Vol 5 report missing Section 3"
        for sec_lbl, sec_txt in (("Section 1", rep_sec1), ("Section 3", rep_sec3)):
            for pat in _ai_pats_an5:
                assert not re.search(pat, sec_txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {sec_lbl} of {rep_path.name}"
        for marker in ("an8.51", "an8.91-117", "an9.4:13.3", "an9.20:4.3", "an9.26:6.1", "an9.38:2.8", "an9.39:7.2", "an9.42:2.1–2.2", "an9.62:0.3", "an8.148-627:1.27", "an9.113-432:1.28", "abhedanamukhāni", "caturāsīti"):
            assert marker in rep_sec3, f"AN Vol 5 report Section 3 missing marker: {marker}"
        empty_cells = [ln for ln in rep_txt.splitlines() if ln.startswith("| `") and re.search(r"\|\s*\|", ln)]
        assert not empty_cells, f"Empty table cells in AN Vol 5 report: {empty_cells[:5]}"
        for bid in AN_V5_BATCH_IDS:
            assert f"| `{bid}` |" in rep_txt, f"Missing batch {bid} in AN Vol 5 report"
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
            assert binfo.get("status") == "PUBLISHED", f"Batch {bid} status={binfo.get('status')}"
        for uid in AN_V5_UIDS:
            sinfo = state["suttas"][uid]
            assert sinfo.get("status") == "PUBLISHED", f"Sutta {uid} status={sinfo.get('status')}"
            assert sinfo.get("bilara_json_sha256"), f"Sutta {uid} missing bilara_json_sha256"
        print(f"[STATE VERIFIED] {len(AN_V5_UIDS)}/{len(AN_V5_UIDS)} AN Vol 5 files & {len(AN_V5_BATCH_IDS)}/{len(AN_V5_BATCH_IDS)} batches | {len(AN_V5_BATCH_IDS)*3}/{len(AN_V5_BATCH_IDS)*3} subagents 0% compaction | 100% PUBLISHED")

        master_md = PUBLISH_GD5_DIR / "00_MUC_LUC_TONG_HOP_TANG_CHI_BO_KINH.md"
        master_html = PUBLISH_GD5_DIR / "00_MUC_LUC_TONG_HOP_TANG_CHI_BO_KINH.html"
        md_txt = _check_clean_an5(master_md, check_ai=True)
        html_txt = _check_clean_an5(master_html, check_ai=True)
        assert not re.search(r"<[a-zA-Z][^>]*>", md_txt), "Unexpected raw HTML tag in GD5 Master Index MD"
        an1_segs_tot = sum(len(json.loads((PUBLISH_AN_V1_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))) for u in AN_V1_UIDS)
        an2_segs_tot = sum(len(json.loads((PUBLISH_AN_V2_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))) for u in AN_V2_UIDS)
        an3_segs_tot = sum(len(json.loads((PUBLISH_AN_V3_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))) for u in AN_V3_UIDS)
        an4_segs_tot = sum(len(json.loads((PUBLISH_AN_V4_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))) for u in AN_V4_UIDS)
        grand_an_files = len(AN_V1_UIDS) + len(AN_V2_UIDS) + len(AN_V3_UIDS) + len(AN_V4_UIDS) + len(AN_V5_UIDS)
        grand_an_segs = an1_segs_tot + an2_segs_tot + an3_segs_tot + an4_segs_tot + an5_segs
        for label, txt in (("MD", md_txt), ("HTML", html_txt)):
            assert str(grand_an_files) in txt and f"{grand_an_segs:,}" in txt, f"GD5 Master Index {label} missing totals ({grand_an_files}, {grand_an_segs:,})"
            for fld in ("01_Chuong_1_3_Ekaka_Tika_Nipata_AN1_3", "02_Chuong_4_Catukkanipata_AN4", "03_Chuong_5_Pancakanipata_AN5", "04_Chuong_6_7_Chakka_Sattaka_Nipata_AN6_7", "05_Chuong_8_9_Atthaka_Navaka_Nipata_AN8_9"):
                assert fld in txt, f"GD5 Master Index {label} missing folder {fld}"
        md_links = re.findall(r"\[[^\]]+\]\(([^)#]+)\)", md_txt)
        html_links = [lnk for lnk in re.findall(r'href="([^"#]+)"', html_txt) if not lnk.startswith(("http:", "https:", "mailto:"))]
        for rel in set(md_links + html_links):
            target = (PUBLISH_GD5_DIR / rel).resolve()
            assert target.exists() and target.stat().st_size > 0, f"Broken or empty GD5 Master Index link: {rel} -> {target}"
        print(f"[GD5 MASTER INDEX VERIFIED] AN Vol 1–5 (AN 1–9): {grand_an_files} files | {grand_an_segs:,} segs | {len(set(md_links + html_links))} unique relative links 100% resolved")

        for uid, key in [
            ("an8.1", "an8.1:0.3"),
            ("an8.45", "an8.45:0.3"),
            ("an8.51", "an8.51:7.3"),
            ("an8.148-627", "an8.148-627:1.27"),
            ("an9.1", "an9.1:0.3"),
            ("an9.20", "an9.20:4.3"),
            ("an9.26", "an9.26:6.1"),
            ("an9.38", "an9.38:2.8"),
            ("an9.39", "an9.39:7.2"),
            ("an9.41", "an9.41:17.4"),
            ("an9.62", "an9.62:0.3"),
            ("an9.113-432", "an9.113-432:1.28"),
        ]:
            jdata = json.loads((PUBLISH_AN_V5_DIR / "Bilara_JSON" / f"{uid}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            val = jdata.get(key, "")
            assert val, f"Missing spot-check key {key} in {uid}"
            print(f"SPOT {uid} ({key}): {val[:110]}")

    if args.phase in ("phase5_v6", "all"):
        _ai_pats_an6 = (
            r"\bTóm\s+lại\s+là\b",
            r"(?:^|[.!?;:“‘\"—]\s*)Hơn\s+nữa,",
            r"\bBên\s+cạnh\s+đó,",
            r"\bĐáng\s+chú\s+ý\s+là\b",
            r"\bCần\s+lưu\s+ý\s+rằng\b",
            r"\bCó\s+thể\s+thấy\s+rằng\b",
            r"\bMột\s+cách\s+tổng\s+thể\b",
            r"\bNhìn\s+chung,",
        )

        def _check_clean_an6(path, check_ai: bool = False) -> str:
            assert path.exists() and path.stat().st_size > 0, f"Missing or empty deliverable: {path}"
            txt = path.read_text(encoding="utf-8")
            assert "\u00d0" not in txt, f"Found Icelandic ETH 'Ð' in {path.name}"
            assert "?utm_source=" not in txt, f"Found utm_source in {path.name}"
            assert not re.search(r"\b[Ss]anh\b", txt), f"Found forbidden 'sanh' in {path.name}"
            assert not re.search(r"\b[Nn]hứt\b", txt), f"Found forbidden 'nhứt' in {path.name}"
            assert not re.search(r"[Tt]ỳ[\s-]kheo", txt), f"Found forbidden 'Tỳ-kheo' in {path.name}"
            if check_ai:
                for pat in _ai_pats_an6:
                    assert not re.search(pat, txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {path.name}"
            return txt

        an6_segs = 0
        for u in AN_V6_UIDS:
            jdata = json.loads((PUBLISH_AN_V6_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            an6_segs += len(jdata)
            for k, v in jdata.items():
                for pat in _ai_pats_an6:
                    assert not re.search(pat, v, flags=re.IGNORECASE), f"Found AI connector {pat} in {k}: {v[:120]}"
                if k.endswith(":0.3") or (k.endswith(":0.4") and k.startswith("an11.")):
                    assert "(" not in v and ")" not in v, f"Unexpected parens in {k}: {v}"

        for fname in (
            "AN_Tap6_Chuong_10_11_Tron_Bo_Ban_Doc_Tinh_Gon.docx",
            "AN_Tap6_Chuong_10_11_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx",
        ):
            p = PUBLISH_AN_V6_DIR / fname
            assert p.exists() and p.stat().st_size > 0, f"Missing or empty AN Vol 6 DOCX: {p}"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= an6_segs, f"AN Vol 6 Book DOCX too short: {p} ({len(doc.paragraphs)} < {an6_segs})"
        for idx_name in ("00_MUC_LUC_AN_TAP6_CHUONG_10_11.md", "00_MUC_LUC_AN_TAP6_CHUONG_10_11.html"):
            idx_txt = _check_clean_an6(PUBLISH_AN_V6_DIR / idx_name, check_ai=True)
            assert str(len(AN_V6_UIDS)) in idx_txt and f"{an6_segs:,}" in idx_txt, f"AN Vol 6 index missing totals: {idx_name}"
            for marker in ("an10.176", "an10.219:1.1", "an10.238:1.3", "an11.2:0.3", "an11.9", "an11.16:10.4", "an11.17", "an11.22-29", "an10.267-746:1.28", "an11.992-1151:3.1", "9.557"):
                assert marker in idx_txt, f"AN Vol 6 index missing editorial note '{marker}': {idx_name}"
            if idx_name.endswith(".html"):
                for rel in re.findall(r'href="([^"#]+)"', idx_txt):
                    if not rel.startswith(("http:", "https:", "mailto:")):
                        tgt = (PUBLISH_AN_V6_DIR / rel).resolve()
                        assert tgt.exists() and tgt.stat().st_size > 0, f"Broken AN Vol 6 HTML index link: {rel}"
            else:
                assert not re.search(r"<[a-zA-Z][^>]*>", idx_txt), f"Unexpected raw HTML tag in {idx_name}"
                for rel in re.findall(r"\[[^\]]+\]\(([^)#]+)\)", idx_txt):
                    tgt = (PUBLISH_AN_V6_DIR / rel).resolve()
                    assert tgt.exists() and tgt.stat().st_size > 0, f"Broken AN Vol 6 MD index link: {rel}"
        print(f"[BOOK BUNDLE VERIFIED] AN Vol 6 (AN 10–11) 2x consolidated DOCX ({len(AN_V6_UIDS)} files, {an6_segs:,} segs) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_AN_V6_DIR / "BAO_CAO_KIEM_DINH_AN_TAP6.md"
        rep_txt = _check_clean_an6(rep_path, check_ai=False)
        rep_sec1 = rep_txt.split("## 2.", 1)[0]
        rep_sec3 = rep_txt.split("## 3.", 1)[1] if "## 3." in rep_txt else ""
        assert rep_sec3, "AN Vol 6 report missing Section 3"
        for sec_lbl, sec_txt in (("Section 1", rep_sec1), ("Section 3", rep_sec3)):
            for pat in _ai_pats_an6:
                assert not re.search(pat, sec_txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {sec_lbl} of {rep_path.name}"
        for marker in ("an10.176", "an10.219:1.1", "an10.238:1.3", "an11.2:0.3", "an11.9:1.1", "an11.16:10.4", "an11.17", "an11.22-29", "an10.267-746:1.26", "an11.992-1151:3.1", "9.557", "Paccorohaṇī", "Nātika"):
            assert marker in rep_sec3, f"AN Vol 6 report Section 3 missing marker: {marker}"
        empty_cells = [ln for ln in rep_txt.splitlines() if ln.startswith("| `") and re.search(r"\|\s*\|", ln)]
        assert not empty_cells, f"Empty table cells in AN Vol 6 report: {empty_cells[:5]}"
        for bid in AN_V6_BATCH_IDS:
            assert f"| `{bid}` |" in rep_txt, f"Missing batch {bid} in AN Vol 6 report"
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
            assert binfo.get("status") == "PUBLISHED", f"Batch {bid} status={binfo.get('status')}"
        for uid in AN_V6_UIDS:
            sinfo = state["suttas"][uid]
            assert sinfo.get("status") == "PUBLISHED", f"Sutta {uid} status={sinfo.get('status')}"
            assert sinfo.get("bilara_json_sha256"), f"Sutta {uid} missing bilara_json_sha256"
        print(f"[STATE VERIFIED] {len(AN_V6_UIDS)}/{len(AN_V6_UIDS)} AN Vol 6 files & {len(AN_V6_BATCH_IDS)}/{len(AN_V6_BATCH_IDS)} batches | {len(AN_V6_BATCH_IDS)*3}/{len(AN_V6_BATCH_IDS)*3} subagents 0% compaction | 100% PUBLISHED")

        master_md = PUBLISH_GD5_DIR / "00_MUC_LUC_TONG_HOP_TANG_CHI_BO_KINH.md"
        master_html = PUBLISH_GD5_DIR / "00_MUC_LUC_TONG_HOP_TANG_CHI_BO_KINH.html"
        md_txt = _check_clean_an6(master_md, check_ai=True)
        html_txt = _check_clean_an6(master_html, check_ai=True)
        assert not re.search(r"<[a-zA-Z][^>]*>", md_txt), "Unexpected raw HTML tag in GD5 Master Index MD"
        an1_segs_tot = sum(len(json.loads((PUBLISH_AN_V1_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))) for u in AN_V1_UIDS)
        an2_segs_tot = sum(len(json.loads((PUBLISH_AN_V2_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))) for u in AN_V2_UIDS)
        an3_segs_tot = sum(len(json.loads((PUBLISH_AN_V3_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))) for u in AN_V3_UIDS)
        an4_segs_tot = sum(len(json.loads((PUBLISH_AN_V4_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))) for u in AN_V4_UIDS)
        an5_segs_tot = sum(len(json.loads((PUBLISH_AN_V5_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))) for u in AN_V5_UIDS)
        grand_an_files = len(AN_V1_UIDS) + len(AN_V2_UIDS) + len(AN_V3_UIDS) + len(AN_V4_UIDS) + len(AN_V5_UIDS) + len(AN_V6_UIDS)
        grand_an_segs = an1_segs_tot + an2_segs_tot + an3_segs_tot + an4_segs_tot + an5_segs_tot + an6_segs
        for label, txt in (("MD", md_txt), ("HTML", html_txt)):
            assert str(grand_an_files) in txt and f"{grand_an_segs:,}" in txt and "9.557" in txt, f"GD5 Master Index {label} missing totals ({grand_an_files}, {grand_an_segs:,})"
            for fld in ("01_Chuong_1_3_Ekaka_Tika_Nipata_AN1_3", "02_Chuong_4_Catukkanipata_AN4", "03_Chuong_5_Pancakanipata_AN5", "04_Chuong_6_7_Chakka_Sattaka_Nipata_AN6_7", "05_Chuong_8_9_Atthaka_Navaka_Nipata_AN8_9", "06_Chuong_10_11_Dasaka_Ekadasaka_Nipata_AN10_11"):
                assert fld in txt, f"GD5 Master Index {label} missing folder {fld}"
        md_links = re.findall(r"\[[^\]]+\]\(([^)#]+)\)", md_txt)
        html_links = [lnk for lnk in re.findall(r'href="([^"#]+)"', html_txt) if not lnk.startswith(("http:", "https:", "mailto:"))]
        for rel in set(md_links + html_links):
            target = (PUBLISH_GD5_DIR / rel).resolve()
            assert target.exists() and target.stat().st_size > 0, f"Broken or empty GD5 Master Index link: {rel} -> {target}"
        print(f"[GD5 MASTER INDEX VERIFIED] FULL AN Vol 1–6 (AN 1–11, 9.557 suttas): {grand_an_files} files | {grand_an_segs:,} segs | {len(set(md_links + html_links))} unique relative links 100% resolved")

        for uid, key in [
            ("an10.1", "an10.1:0.3"),
            ("an10.119", "an10.119:0.3"),
            ("an10.176", "an10.176:0.3"),
            ("an10.219", "an10.219:1.1"),
            ("an10.224", "an10.224:1.1"),
            ("an10.238", "an10.238:1.3"),
            ("an10.267-746", "an10.267-746:1.28"),
            ("an11.1", "an11.1:0.3"),
            ("an11.2", "an11.2:0.3"),
            ("an11.9", "an11.9:1.1"),
            ("an11.15", "an11.15:1.1"),
            ("an11.16", "an11.16:10.4"),
            ("an11.22-29", "an11.22:1.3"),
            ("an11.992-1151", "an11.992-1151:3.6"),
        ]:
            jdata = json.loads((PUBLISH_AN_V6_DIR / "Bilara_JSON" / f"{uid}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            val = jdata.get(key, "")
            assert val, f"Missing spot-check key {key} in {uid}"
            print(f"SPOT {uid} ({key}): {val[:110]}")

    if args.phase in ("phase6_thag", "all"):
        _ai_pats_thag = [
            r"\bTóm\s+lại\s+là\b",
            r"(?:^|[.!?;:\u201c\u2018\"\u2014]\s*)Hơn\s+nữa,",
            r"\bBên\s+cạnh\s+đó,",
            r"\bĐáng\s+chú\s+ý\s+là\b",
            r"\bCần\s+lưu\s+ý\s+rằng\b",
            r"\bCó\s+thể\s+thấy\s+rằng\b",
            r"\bMột\s+cách\s+tổng\s+thể\b",
            r"\bNhìn\s+chung,",
        ]

        def _check_clean_thag(path, check_ai=True):
            txt = path.read_text(encoding="utf-8")
            assert "\u00d0" not in txt, f"Found Icelandic ETH in {path.name}"
            assert "?utm_source=" not in txt, f"Found utm_source in {path.name}"
            assert not re.search(r"\b[Ss]anh\b", txt), f"Found 'sanh' in {path.name}"
            assert not re.search(r"\b[Nn]hứt\b", txt), f"Found 'nhứt' in {path.name}"
            assert not re.search(r"[Tt]ỳ[\s-]kheo", txt), f"Found 'Tỳ-kheo' in {path.name}"
            if check_ai:
                for pat in _ai_pats_thag:
                    assert not re.search(pat, txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {path.name}"
            return txt

        thag_segs = 0
        for u in THAG_UIDS:
            jdata = json.loads((PUBLISH_THAG_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            thag_segs += len(jdata)
            for k, v in jdata.items():
                for pat in _ai_pats_thag:
                    assert not re.search(pat, v, flags=re.IGNORECASE), f"Found AI connector {pat} in {k}: {v[:120]}"
                if k.endswith(":0.4"):
                    assert v == ALL_SUTTAS[u]["vi_title_canon"], f"Title drift in {k}: {v} != {ALL_SUTTAS[u]['vi_title_canon']}"

        for fname in (
            "THAG_Truong_Lao_Tang_Ke_Tron_Bo_Ban_Doc_Tinh_Gon.docx",
            "THAG_Truong_Lao_Tang_Ke_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx",
        ):
            p = PUBLISH_THAG_DIR / fname
            assert p.exists() and p.stat().st_size > 0, f"Missing or empty THAG DOCX: {p}"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= thag_segs, f"THAG Book DOCX too short: {p} ({len(doc.paragraphs)} < {thag_segs})"

        for idx_name in ("00_MUC_LUC_THAG_TRUONG_LAO_TANG_KE.md", "00_MUC_LUC_THAG_TRUONG_LAO_TANG_KE.html"):
            idx_txt = _check_clean_thag(PUBLISH_THAG_DIR / idx_name, check_ai=True)
            assert str(len(THAG_UIDS)) in idx_txt and f"{thag_segs:,}" in idx_txt, f"THAG index missing totals: {idx_name}"
            for marker in ("thag16.3:7.2", "thag19.1:37.2", "thag20.1:70.4", "thag21.1:7.4", "thag21.1:63.1–63.2", "thag21.1:72.4", "thag21.1:73.1–73.4", "1.360", "264"):
                assert marker in idx_txt, f"THAG index missing editorial marker '{marker}': {idx_name}"
            if idx_name.endswith(".html"):
                for rel in re.findall(r'href="([^"#]+)"', idx_txt):
                    if not rel.startswith(("http:", "https:", "mailto:")):
                        tgt = (PUBLISH_THAG_DIR / rel).resolve()
                        assert tgt.exists() and tgt.stat().st_size > 0, f"Broken THAG HTML index link: {rel}"
            else:
                assert not re.search(r"<[a-zA-Z][^>]*>", idx_txt), f"Unexpected raw HTML tag in {idx_name}"
                for rel in re.findall(r"\[[^\]]+\]\(([^)#]+)\)", idx_txt):
                    tgt = (PUBLISH_THAG_DIR / rel).resolve()
                    assert tgt.exists() and tgt.stat().st_size > 0, f"Broken THAG MD index link: {rel}"
        print(f"[BOOK BUNDLE VERIFIED] THAG 2x consolidated DOCX ({len(THAG_UIDS)} poems, {thag_segs:,} segs) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_THAG_DIR / "BAO_CAO_KIEM_DINH_THAG.md"
        rep_txt = _check_clean_thag(rep_path, check_ai=False)
        rep_sec1 = rep_txt.split("## 2.", 1)[0]
        rep_sec3 = rep_txt.split("## 3.", 1)[1] if "## 3." in rep_txt else ""
        assert rep_sec3, "THAG report missing Section 3"
        for sec_lbl, sec_txt in (("Section 1", rep_sec1), ("Section 3", rep_sec3)):
            for pat in _ai_pats_thag:
                assert not re.search(pat, sec_txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {sec_lbl} of {rep_path.name}"
        empty_cells = [ln for ln in rep_txt.splitlines() if ln.startswith("| `") and re.search(r"\|\s*\|", ln)]
        assert not empty_cells, f"Empty table cells in THAG report: {empty_cells[:5]}"
        for bid in THAG_BATCH_IDS:
            assert f"| `{bid}` |" in rep_txt, f"Missing batch {bid} in THAG report"
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
            assert binfo.get("status") == "PUBLISHED", f"Batch {bid} status={binfo.get('status')}"
        for uid in THAG_UIDS:
            sinfo = state["suttas"][uid]
            assert sinfo.get("status") == "PUBLISHED", f"Sutta {uid} status={sinfo.get('status')}"
            assert sinfo.get("bilara_json_sha256"), f"Sutta {uid} missing bilara_json_sha256"
        print(f"[STATE VERIFIED] {len(THAG_UIDS)}/{len(THAG_UIDS)} THAG poems & {len(THAG_BATCH_IDS)}/{len(THAG_BATCH_IDS)} batches | {len(THAG_BATCH_IDS)*3}/{len(THAG_BATCH_IDS)*3} subagents 0% compaction | 100% PUBLISHED")

        for uid, key in [
            ("thag1.1", "thag1.1:0.4"),
            ("thag16.3", "thag16.3:7.2"),
            ("thag17.2", "thag17.2:0.4"),
            ("thag19.1", "thag19.1:37.2"),
            ("thag20.1", "thag20.1:0.4"),
            ("thag20.1", "thag20.1:70.4"),
            ("thag21.1", "thag21.1:0.4"),
            ("thag21.1", "thag21.1:7.4"),
            ("thag21.1", "thag21.1:63.2"),
            ("thag21.1", "thag21.1:72.4"),
            ("thag21.1", "thag21.1:73.1"),
            ("thag21.1", "thag21.1:73.3"),
            ("thag21.1", "thag21.1:74.5"),
        ]:
            jdata = json.loads((PUBLISH_THAG_DIR / "Bilara_JSON" / f"{uid}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            val = jdata.get(key, "")
            assert val, f"Missing spot-check key {key} in {uid}"
            print(f"SPOT {uid} ({key}): {val[:110]}")

    if args.phase in ("phase6_thig", "all"):
        _ai_pats_thig = [
            r"\bTóm\s+lại\s+là\b",
            r"(?:^|[.!?;:\u201c\u2018\"\u2014]\s*)Hơn\s+nữa,",
            r"\bBên\s+cạnh\s+đó,",
            r"\bĐáng\s+chú\s+ý\s+là\b",
            r"\bCần\s+lưu\s+ý\s+rằng\b",
            r"\bCó\s+thể\s+thấy\s+rằng\b",
            r"\bMột\s+cách\s+tổng\s+thể\b",
            r"\bNhìn\s+chung,",
        ]

        def _check_clean_thig(path, check_ai=True):
            txt = path.read_text(encoding="utf-8")
            assert "\u00d0" not in txt, f"Found Icelandic ETH in {path.name}"
            assert "?utm_source=" not in txt, f"Found utm_source in {path.name}"
            assert not re.search(r"\b[Ss]anh\b", txt), f"Found 'sanh' in {path.name}"
            assert not re.search(r"\b[Nn]hứt\b", txt), f"Found 'nhứt' in {path.name}"
            assert not re.search(r"[Tt]ỳ[\s-]kheo", txt), f"Found 'Tỳ-kheo' in {path.name}"
            if check_ai:
                for pat in _ai_pats_thig:
                    assert not re.search(pat, txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {path.name}"
            return txt

        def _verify_links_in_file(fpath, check_raw_html=False):
            txt = _check_clean_thig(fpath, check_ai=True)
            base_dir = fpath.parent
            if fpath.suffix.lower() == ".html":
                for rel in re.findall(r'href="([^"#]+)"', txt):
                    if not rel.startswith(("http:", "https:", "mailto:")):
                        tgt = (base_dir / rel).resolve()
                        assert tgt.exists() and tgt.stat().st_size > 0, f"Broken HTML link in {fpath.name}: {rel} -> {tgt}"
            else:
                if check_raw_html:
                    assert not re.search(r"<[a-zA-Z][^>]*>", txt), f"Unexpected raw HTML tag in {fpath.name}"
                for rel in re.findall(r"\[[^\]]+\]\(([^)#]+)\)", txt):
                    if not rel.startswith(("http:", "https:", "mailto:")):
                        tgt = (base_dir / rel).resolve()
                        assert tgt.exists() and tgt.stat().st_size > 0, f"Broken MD link in {fpath.name}: {rel} -> {tgt}"
            return txt

        thig_segs = 0
        for u in THIG_UIDS:
            jdata = json.loads((PUBLISH_THIG_DIR / "Bilara_JSON" / f"{u}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            thig_segs += len(jdata)
            for k, v in jdata.items():
                for pat in _ai_pats_thig:
                    assert not re.search(pat, v, flags=re.IGNORECASE), f"Found AI connector {pat} in {k}: {v[:120]}"
                if k.endswith(":0.3"):
                    assert v == ALL_SUTTAS[u]["vi_title_canon"], f"Title drift in {k}: {v} != {ALL_SUTTAS[u]['vi_title_canon']}"

        for fname in (
            "THIG_Truong_Lao_Ni_Ke_Tron_Bo_Ban_Doc_Tinh_Gon.docx",
            "THIG_Truong_Lao_Ni_Ke_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx",
        ):
            p = PUBLISH_THIG_DIR / fname
            assert p.exists() and p.stat().st_size > 0, f"Missing or empty THIG DOCX: {p}"
            doc = Document(str(p))
            assert len(doc.paragraphs) >= thig_segs, f"THIG Book DOCX too short: {p} ({len(doc.paragraphs)} < {thig_segs})"

        for idx_name in ("00_MUC_LUC_THIG_TRUONG_LAO_NI_KE.md", "00_MUC_LUC_THIG_TRUONG_LAO_NI_KE.html"):
            idx_txt = _verify_links_in_file(PUBLISH_THIG_DIR / idx_name, check_raw_html=idx_name.endswith(".md"))
            assert str(len(THIG_UIDS)) in idx_txt and f"{thig_segs:,}" in idx_txt, f"THIG index missing totals: {idx_name}"
            for marker in ("thig3.5:3.3–3.4", "thig10.1:5.3", "thig13.5:21.4", "thig16.1:60.2", "thig16.1:77.1–77.4", "494", "101"):
                assert marker in idx_txt, f"THIG index missing editorial marker '{marker}': {idx_name}"
        print(f"[BOOK BUNDLE VERIFIED] THIG 2x consolidated DOCX ({len(THIG_UIDS)} poems, {thig_segs:,} segs) + HTML/MD Indexes PASS")

        rep_path = PUBLISH_THIG_DIR / "BAO_CAO_KIEM_DINH_THIG.md"
        rep_txt = _check_clean_thig(rep_path, check_ai=False)
        rep_sec1 = rep_txt.split("## 2.", 1)[0]
        rep_sec3 = rep_txt.split("## 3.", 1)[1] if "## 3." in rep_txt else ""
        assert rep_sec3, "THIG report missing Section 3"
        for sec_lbl, sec_txt in (("Section 1", rep_sec1), ("Section 3", rep_sec3)):
            for pat in _ai_pats_thig:
                assert not re.search(pat, sec_txt, flags=re.IGNORECASE), f"Found AI connector {pat} in {sec_lbl} of {rep_path.name}"
        empty_cells = [ln for ln in rep_txt.splitlines() if ln.startswith("| `") and re.search(r"\|\s*\|", ln)]
        assert not empty_cells, f"Empty table cells in THIG report: {empty_cells[:5]}"
        for bid in THIG_BATCH_IDS:
            assert f"| `{bid}` |" in rep_txt, f"Missing batch {bid} in THIG report"
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Batch {bid} failed {flag}={binfo.get(flag)}"
            assert binfo.get("status") == "PUBLISHED", f"Batch {bid} status={binfo.get('status')}"
        for uid in THIG_UIDS:
            sinfo = state["suttas"][uid]
            assert sinfo.get("status") == "PUBLISHED", f"Sutta {uid} status={sinfo.get('status')}"
            assert sinfo.get("bilara_json_sha256"), f"Sutta {uid} missing bilara_json_sha256"
        print(f"[STATE VERIFIED] {len(THIG_UIDS)}/{len(THIG_UIDS)} THIG poems & {len(THIG_BATCH_IDS)}/{len(THIG_BATCH_IDS)} batches | {len(THIG_BATCH_IDS)*3}/{len(THIG_BATCH_IDS)*3} subagents 0% compaction | 100% PUBLISHED")

        for uid, key in [
            ("thig1.1", "thig1.1:0.3"),
            ("thig8.1", "thig8.1:0.3"),
            ("thig13.5", "thig13.5:21.4"),
            ("thig15.1", "thig15.1:44.1"),
            ("thig16.1", "thig16.1:0.3"),
            ("thig16.1", "thig16.1:15.3"),
            ("thig16.1", "thig16.1:39.1"),
            ("thig16.1", "thig16.1:52.3"),
            ("thig16.1", "thig16.1:60.2"),
            ("thig16.1", "thig16.1:69.3"),
            ("thig16.1", "thig16.1:72.2"),
            ("thig16.1", "thig16.1:73.3"),
            ("thig16.1", "thig16.1:76.2"),
            ("thig16.1", "thig16.1:77.1"),
            ("thig16.1", "thig16.1:77.2"),
            ("thig16.1", "thig16.1:77.3"),
            ("thig16.1", "thig16.1:77.5"),
        ]:
            jdata = json.loads((PUBLISH_THIG_DIR / "Bilara_JSON" / f"{uid}_translation-vi-chuan.json").read_text(encoding="utf-8"))
            val = jdata.get(key, "")
            assert val, f"Missing spot-check key {key} in {uid}"
            print(f"SPOT {uid} ({key}): {val[:110]}")

        # Verify GD6 Master Index
        for gd6_idx in ("00_MUC_LUC_TONG_HOP_KE_TRUONG_LAO.md", "00_MUC_LUC_TONG_HOP_KE_TRUONG_LAO.html"):
            txt = _verify_links_in_file(PUBLISH_GD6_DIR / gd6_idx, check_raw_html=gd6_idx.endswith(".md"))
            assert "337" in txt and "9,385" in txt, f"GD6 master index missing totals (337, 9,385): {gd6_idx}"
        print("[GD6 MASTER INDEX VERIFIED] 337 poems, 9,385 segs, 0 broken links")

        # Verify Grand Canon Master Index & Summary Report
        tot_s = len(state["suttas"])
        tot_b = len(state["batches"])
        tot_segs_all = sum(v["end"] - v["start"] for v in state["batches"].values())
        for bid, binfo in state["batches"].items():
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Global state check failed on {bid}.{flag}"
            assert binfo.get("status") == "PUBLISHED", f"Global state check failed on {bid}.status={binfo.get('status')}"
        for uid, sinfo in state["suttas"].items():
            assert sinfo.get("status") == "PUBLISHED", f"Global sutta check failed on {uid}.status={sinfo.get('status')}"
        for gm_name in ("00_DAI_MUC_LUC_TOAN_BO_KINH_TANG.md", "00_DAI_MUC_LUC_TOAN_BO_KINH_TANG.html", "BAO_CAO_TONG_KET_TOAN_BO_KINH_TANG.md"):
            gm_txt = _verify_links_in_file(PROJECT_ROOT / gm_name, check_raw_html=gm_name.endswith(".md"))
            assert f"{tot_s:,}" in gm_txt and f"{tot_segs_all:,}" in gm_txt, f"Grand master missing totals: {gm_name}"
        print(f"[GRAND CANON MASTER VERIFIED] {tot_s:,}/{tot_s:,} suttas | {tot_b:,}/{tot_b:,} batches | {tot_segs_all:,} segs | {tot_b*3:,}/{tot_b*3:,} subagents 0% compaction | 0 broken links")

    if args.phase == "all":
        for bid in ALL_BATCHES.keys():
            binfo = state["batches"][bid]
            for flag in ("t1_compaction_ok", "gate1_passed", "r1_compaction_ok", "t2_compaction_ok", "gate2_passed"):
                assert binfo.get(flag) is True, f"Global state check failed on {bid}.{flag}"
            assert binfo.get("status") == "PUBLISHED", f"Global state check failed on {bid}.status={binfo.get('status')}"
        print(f"[GLOBAL ZERO-COMPACTION VERIFIED] {len(ALL_BATCHES)}/{len(ALL_BATCHES)} batches | {len(ALL_BATCHES)*3}/{len(ALL_BATCHES)*3} subagents 0% compaction | 100% PUBLISHED")

    print(f"ALL DELIVERABLES VERIFIED 100% (phase={args.phase})!")


if __name__ == "__main__":
    main()
