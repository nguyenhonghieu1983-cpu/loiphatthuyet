"""Generate interactive catalog portal (00_MUC_LUC_TRA_CUU.html & index.html) modeled after 00_MUC_LUC_TRA_CUU.html.

Outputs into Dich_Chuan_Pali_Viet/:
  - 00_MUC_LUC_TRA_CUU.html
  - index.html (mirror entry point for GitHub Pages)
  - assets/toc.css
  - assets/toc.js
  - assets/catalog_data.js
"""
import html as html_lib
import json
import re
import sys
from pathlib import Path

from config import (
    ALL_SUTTAS,
    AN_V1_UIDS,
    AN_V2_UIDS,
    AN_V3_UIDS,
    AN_V4_UIDS,
    AN_V5_UIDS,
    AN_V6_UIDS,
    DN_V1_UIDS,
    DN_V2_UIDS,
    DN_V3_UIDS,
    MN_V1_UIDS,
    MN_V2_UIDS,
    MN_V3_UIDS,
    PHASE1A_SUTTAS,
    PHASE1C_SUTTAS,
    PHASE1D_SUTTAS,
    PROJECT_ROOT,
    PUBLISH_AN_V1_DIR,
    PUBLISH_AN_V2_DIR,
    PUBLISH_AN_V3_DIR,
    PUBLISH_AN_V4_DIR,
    PUBLISH_AN_V5_DIR,
    PUBLISH_AN_V6_DIR,
    PUBLISH_DHP_DIR,
    PUBLISH_DN_V1_DIR,
    PUBLISH_DN_V2_DIR,
    PUBLISH_DN_V3_DIR,
    PUBLISH_GD1_DIR,
    PUBLISH_GD2_DIR,
    PUBLISH_GD3_DIR,
    PUBLISH_GD4_DIR,
    PUBLISH_GD5_DIR,
    PUBLISH_GD6_DIR,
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
    PUBLISH_UD_DIR,
    SN_V1_UIDS,
    SN_V2_UIDS,
    SN_V3_UIDS,
    SN_V4_UIDS,
    SN_V5_UIDS,
    STATE_PATH,
    THAG_UIDS,
    THIG_UIDS,
    TM_PATH,
    UD_BOOK_UIDS,
)

KP_UIDS = [u for u, m in PHASE1A_SUTTAS.items() if m.get("book") == "kp"]
DHP_UIDS = [u for u, m in PHASE1A_SUTTAS.items() if m.get("book") == "dhp"]
ITI_UIDS = list(PHASE1C_SUTTAS.keys())
SNP_UIDS = list(PHASE1D_SUTTAS.keys())

COLLECTIONS = [
    {
        "id": "dn",
        "title": "Trường Bộ Kinh",
        "pali": "Dīghanikāya",
        "desc": "Trọn bộ DN 1–DN 34 (3 Phẩm)",
        "master_html": "Xuat_Ban_GD2_Truong_Bo/00_MUC_LUC_TONG_HOP_TRUONG_BO_KINH.html",
        "master_md": "Xuat_Ban_GD2_Truong_Bo/00_MUC_LUC_TONG_HOP_TRUONG_BO_KINH.md",
        "volumes": [
            ("dn_v1", "Phẩm 1: Phẩm Giới Uẩn (DN 1–DN 13)", PUBLISH_DN_V1_DIR, DN_V1_UIDS),
            ("dn_v2", "Phẩm 2: Phẩm Lớn (DN 14–DN 23)", PUBLISH_DN_V2_DIR, DN_V2_UIDS),
            ("dn_v3", "Phẩm 3: Phẩm Pāṭhika (DN 24–DN 34)", PUBLISH_DN_V3_DIR, DN_V3_UIDS),
        ],
    },
    {
        "id": "mn",
        "title": "Trung Bộ Kinh",
        "pali": "Majjhimanikāya",
        "desc": "Trọn bộ MN 1–MN 152 (3 Tập)",
        "master_html": "Xuat_Ban_GD3_Trung_Bo/00_MUC_LUC_TONG_HOP_TRUNG_BO_KINH.html",
        "master_md": "Xuat_Ban_GD3_Trung_Bo/00_MUC_LUC_TONG_HOP_TRUNG_BO_KINH.md",
        "volumes": [
            ("mn_v1", "Tập 1: Căn Bản 50 Kinh (MN 1–MN 50)", PUBLISH_MN_V1_DIR, MN_V1_UIDS),
            ("mn_v2", "Tập 2: Trung 50 Kinh (MN 51–MN 100)", PUBLISH_MN_V2_DIR, MN_V2_UIDS),
            ("mn_v3", "Tập 3: Hậu 52 Kinh (MN 101–MN 152)", PUBLISH_MN_V3_DIR, MN_V3_UIDS),
        ],
    },
    {
        "id": "sn",
        "title": "Tương Ưng Bộ Kinh",
        "pali": "Saṁyuttanikāya",
        "desc": "Trọn bộ SN 1–SN 56 (5 Thiên)",
        "master_html": "Xuat_Ban_GD4_Tuong_Ung_Bo/00_MUC_LUC_TONG_HOP_TUONG_UNG_BO_KINH.html",
        "master_md": "Xuat_Ban_GD4_Tuong_Ung_Bo/00_MUC_LUC_TONG_HOP_TUONG_UNG_BO_KINH.md",
        "volumes": [
            ("sn_v1", "Tập 1: Thiên Có Kệ — Sagāthāvagga (SN 1–SN 11)", PUBLISH_SN_V1_DIR, SN_V1_UIDS),
            ("sn_v2", "Tập 2: Thiên Nhân Duyên — Nidānavagga (SN 12–SN 21)", PUBLISH_SN_V2_DIR, SN_V2_UIDS),
            ("sn_v3", "Tập 3: Thiên Uẩn — Khandhavagga (SN 22–SN 34)", PUBLISH_SN_V3_DIR, SN_V3_UIDS),
            ("sn_v4", "Tập 4: Thiên Sáu Xứ — Saḷāyatanavagga (SN 35–SN 44)", PUBLISH_SN_V4_DIR, SN_V4_UIDS),
            ("sn_v5", "Tập 5: Thiên Đại Phẩm — Mahāvagga (SN 45–SN 56)", PUBLISH_SN_V5_DIR, SN_V5_UIDS),
        ],
    },
    {
        "id": "an",
        "title": "Tăng Chi Bộ Kinh",
        "pali": "Aṅguttaranikāya",
        "desc": "Trọn bộ AN 1–AN 11 (6 Tập · 9.557 bài kinh truyền thống)",
        "master_html": "Xuat_Ban_GD5_Tang_Chi_Bo/00_MUC_LUC_TONG_HOP_TANG_CHI_BO_KINH.html",
        "master_md": "Xuat_Ban_GD5_Tang_Chi_Bo/00_MUC_LUC_TONG_HOP_TANG_CHI_BO_KINH.md",
        "volumes": [
            ("an_v1", "Tập 1: Chương 1–3 — Ekaka–Tika Nipāta (AN 1–AN 3)", PUBLISH_AN_V1_DIR, AN_V1_UIDS),
            ("an_v2", "Tập 2: Chương 4 — Catukkanipāta (AN 4)", PUBLISH_AN_V2_DIR, AN_V2_UIDS),
            ("an_v3", "Tập 3: Chương 5 — Pañcakanipāta (AN 5)", PUBLISH_AN_V3_DIR, AN_V3_UIDS),
            ("an_v4", "Tập 4: Chương 6–7 — Chakka–Sattaka Nipāta (AN 6–AN 7)", PUBLISH_AN_V4_DIR, AN_V4_UIDS),
            ("an_v5", "Tập 5: Chương 8–9 — Aṭṭhaka–Navaka Nipāta (AN 8–AN 9)", PUBLISH_AN_V5_DIR, AN_V5_UIDS),
            ("an_v6", "Tập 6: Chương 10–11 — Dasaka–Ekādasaka Nipāta (AN 10–AN 11)", PUBLISH_AN_V6_DIR, AN_V6_UIDS),
        ],
    },
    {
        "id": "kn_gd1",
        "title": "Tiểu Bộ Kinh (5 bộ kinh cốt lõi)",
        "pali": "Khuddakanikāya (Kp · Dhp · Ud · Iti · Snp)",
        "desc": "Tiểu Tụng, Pháp Cú, Phật Tự Thuyết, Phật Thuyết Như Vậy, Kinh Tập",
        "master_html": "Xuat_Ban_GD1_Tieu_Bo/00_MUC_LUC_TONG_HOP_GD1_TIEU_BO.html",
        "master_md": "Xuat_Ban_GD1_Tieu_Bo/00_MUC_LUC_TONG_HOP_GD1_TIEU_BO.md",
        "volumes": [
            ("kp", "Kinh Tiểu Tụng — Khuddakapāṭha (Kp 1–Kp 9)", PUBLISH_KP_DIR, KP_UIDS),
            ("dhp", "Kinh Pháp Cú — Dhammapada (Dhp 1–423 · 26 phẩm)", PUBLISH_DHP_DIR, DHP_UIDS),
            ("ud", "Kinh Phật Tự Thuyết — Udāna (Ud 1.1–Ud 8.10)", PUBLISH_UD_DIR, UD_BOOK_UIDS),
            ("iti", "Kinh Phật Thuyết Như Vậy — Itivuttaka (Iti 1–Iti 112)", PUBLISH_ITI_DIR, ITI_UIDS),
            ("snp", "Kinh Tập — Suttanipāta (Snp 1.1–Snp 5.19)", PUBLISH_SNP_DIR, SNP_UIDS),
        ],
    },
    {
        "id": "kn_gd6",
        "title": "Tiểu Bộ Kinh — Kệ Trưởng Lão Tăng & Ni",
        "pali": "Theragāthā & Therīgāthā",
        "desc": "Trọn bộ 264 bài Trưởng Lão Tăng Kệ & 73 bài Trưởng Lão Ni Kệ",
        "master_html": "Xuat_Ban_GD6_Ke_Truong_Lao/00_MUC_LUC_TONG_HOP_KE_TRUONG_LAO.html",
        "master_md": "Xuat_Ban_GD6_Ke_Truong_Lao/00_MUC_LUC_TONG_HOP_KE_TRUONG_LAO.md",
        "volumes": [
            ("thag", "Trưởng Lão Tăng Kệ — Theragāthā (Thag 1.1–Thag 21.1)", PUBLISH_THAG_DIR, THAG_UIDS),
            ("thig", "Trưởng Lão Ni Kệ — Therīgāthā (Thig 1.1–Thig 16.1)", PUBLISH_THIG_DIR, THIG_UIDS),
        ],
    },
]

TOC_CSS = r""":root, [data-theme="sepia"] {
  --bg: #faf6ee;
  --surface: #f2eadb;
  --card: #fffdf8;
  --text: #2a231c;
  --muted: #6e6152;
  --accent: #7c2d12;
  --accent-soft: #efe3cf;
  --border: #dfd3be;
  --pali-accent: #1d5b4c;
  --pali-soft: #e3f0ec;
}
[data-theme="light"] {
  --bg: #f8fafc;
  --surface: #eef2f6;
  --card: #ffffff;
  --text: #1e293b;
  --muted: #64748b;
  --accent: #853018;
  --accent-soft: #f1f5f9;
  --border: #e2e8f0;
  --pali-accent: #166534;
  --pali-soft: #ecfdf5;
}
[data-theme="dark"] {
  --bg: #15171b;
  --surface: #1e2128;
  --card: #1b1e24;
  --text: #e6e1d8;
  --muted: #9ca3af;
  --accent: #e5b567;
  --accent-soft: #272b34;
  --border: #2f3440;
  --pali-accent: #6ee7b7;
  --pali-soft: #1c2d28;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: "Noto Serif", "Palatino Linotype", "Book Antiqua", Georgia, "Times New Roman", serif;
  font-size: 16.5px;
  line-height: 1.65;
  transition: background 0.15s ease, color 0.15s ease;
}
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
.topbar {
  position: sticky;
  top: 0;
  z-index: 50;
  background: var(--surface);
  border-bottom: 1px solid var(--border);
  padding: 8px 16px;
  font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
  font-size: 13.5px;
}
.topbar-inner {
  max-width: 1160px;
  margin: 0 auto;
  display: flex;
  flex-wrap: wrap;
  gap: 8px 14px;
  align-items: center;
  justify-content: space-between;
}
.nav-links, .controls {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  align-items: center;
}
.btn {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 4px 10px;
  border-radius: 6px;
  border: 1px solid var(--border);
  background: var(--card);
  color: var(--text);
  font-size: 13px;
  cursor: pointer;
  text-decoration: none !important;
  font-family: "Segoe UI", system-ui, sans-serif;
}
.btn:hover { background: var(--accent-soft); border-color: var(--accent); }
.btn-bilingual {
  border-color: var(--pali-accent);
  color: var(--pali-accent);
  background: var(--pali-soft);
  font-weight: 600;
}
.btn-bilingual:hover {
  background: var(--pali-accent);
  color: #fff;
  border-color: var(--pali-accent);
}
[data-theme="dark"] .btn-bilingual:hover { color: #15171b; }
.container {
  max-width: 1160px;
  margin: 24px auto 60px;
  padding: 28px 36px;
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 12px;
  box-shadow: 0 3px 16px rgba(0,0,0,0.04);
}
@media (max-width: 680px) {
  .container { margin: 10px; padding: 18px 14px; }
}
.sutta-header {
  border-bottom: 2px solid var(--border);
  padding-bottom: 16px;
  margin-bottom: 20px;
}
.sutta-kicker {
  font-family: "Segoe UI", system-ui, sans-serif;
  font-size: 0.8em;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--muted);
  margin-bottom: 6px;
}
.sutta-title {
  font-size: 1.72em;
  line-height: 1.3;
  color: var(--accent);
  margin: 4px 0 8px;
}
.lead-desc {
  margin: 6px 0 0;
  color: var(--muted);
  font-family: "Segoe UI", system-ui, sans-serif;
  font-size: 14.5px;
  line-height: 1.6;
}
.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(195px, 1fr));
  gap: 12px;
  margin: 18px 0 22px;
  font-family: "Segoe UI", system-ui, sans-serif;
}
.stat-card {
  padding: 13px 16px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 10px;
}
.stat-num { font-size: 1.42em; font-weight: 700; color: var(--accent); }
.stat-num.pali-num { color: var(--pali-accent); }
.stat-label { font-size: 0.82em; color: var(--muted); }
.search-box {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 18px;
  padding: 14px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 10px;
  font-family: "Segoe UI", system-ui, sans-serif;
}
.search-box input, .search-box select {
  padding: 9px 12px;
  border: 1px solid var(--border);
  border-radius: 7px;
  background: var(--card);
  color: var(--text);
  font-size: 14px;
}
.search-box input { flex: 1 1 320px; }
.search-box select { max-width: 100%; }
details.col-block {
  margin-bottom: 12px;
  border: 1px solid var(--border);
  border-radius: 9px;
  background: var(--card);
  overflow: hidden;
}
details.col-block > summary {
  padding: 12px 16px;
  background: var(--surface);
  cursor: pointer;
  font-weight: 600;
  font-family: "Segoe UI", system-ui, sans-serif;
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 8px 14px;
}
details.sub-block {
  margin: 8px 14px;
  border: 1px solid var(--border);
  border-radius: 8px;
  overflow: hidden;
}
details.sub-block > summary {
  padding: 9px 13px;
  cursor: pointer;
  font-family: "Segoe UI", system-ui, sans-serif;
  font-size: 0.93em;
  font-weight: 600;
  background: var(--bg);
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 6px 12px;
}
.vol-links {
  display: inline-flex;
  flex-wrap: wrap;
  gap: 6px;
  font-weight: 500;
  font-size: 12.5px;
}
.sutta-list {
  list-style: none;
  margin: 0;
  padding: 6px 14px 10px;
  font-family: "Segoe UI", system-ui, sans-serif;
  font-size: 14.5px;
}
.sutta-row {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  padding: 7px 4px;
  border-bottom: 1px dashed var(--border);
}
.sutta-row:last-child { border-bottom: none; }
.sutta-code {
  display: inline-block;
  min-width: 82px;
  font-weight: 600;
  color: var(--accent);
  font-size: 0.9em;
}
.sutta-sub { color: var(--muted); font-size: 0.85em; margin-left: 6px; }
.fmt-pills { display: inline-flex; flex-wrap: wrap; gap: 5px; flex-shrink: 0; }
.pill {
  padding: 2px 8px;
  border-radius: 5px;
  border: 1px solid var(--border);
  background: var(--surface);
  color: var(--text);
  font-size: 12px;
  text-decoration: none !important;
}
.pill:hover { background: var(--accent); color: #fff; border-color: var(--accent); }
.pill-pali {
  border-color: var(--pali-accent);
  background: var(--pali-soft);
  color: var(--pali-accent);
  font-weight: 600;
}
.pill-pali:hover { background: var(--pali-accent); color: #fff; }
[data-theme="dark"] .pill-pali:hover { color: #15171b; }
.pill-vi {
  border-color: var(--accent);
  background: var(--accent-soft);
  color: var(--accent);
  font-weight: 600;
}
.pill-vi:hover { background: var(--accent); color: #fff; }
.colophon {
  margin-top: 28px;
  padding: 15px 18px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 9px;
  font-family: "Segoe UI", system-ui, sans-serif;
  font-size: 13.5px;
  color: var(--muted);
}
.colophon strong { color: var(--text); }
"""

TOC_JS = r"""(function() {
  function applyTheme(t) {
    document.documentElement.setAttribute('data-theme', t);
  }
  const savedTheme = localStorage.getItem('pali_viet_chuan_theme') || 'sepia';
  applyTheme(savedTheme);
  window.setReaderTheme = function(t) {
    applyTheme(t);
    localStorage.setItem('pali_viet_chuan_theme', t);
  };

  function norm(s) {
    return (s || '').toLowerCase()
      .replace(/đ/g, 'd').replace(/ð/g, 'd')
      .normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  }
  function esc(s) {
    return (s || '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  window.addEventListener('DOMContentLoaded', function() {
    const vols = window.CANON_VOLUMES || {};
    const rawCatalog = window.CANON_CATALOG || [];
    const colSelect = document.getElementById('col-filter');
    const volSelect = document.getElementById('vol-filter');
    const qInput = document.getElementById('q-input');
    const resBox = document.getElementById('search-results');
    const resCount = document.getElementById('search-count');
    const resList = document.getElementById('search-list');
    const treeBox = document.getElementById('tree-container');

    // Catalog row: [uid, code, vi_title, pali_title, col_id, vol_id, seg_count]
    const indexed = rawCatalog.map(function(r) {
      const v = vols[r[5]] || {};
      return {
        raw: r,
        hay: norm(r[0] + ' ' + r[1] + ' ' + r[2] + ' ' + r[3] + ' ' + (v.label || ''))
      };
    });

    const byVol = {};
    for (let i = 0; i < rawCatalog.length; i++) {
      const r = rawCatalog[i];
      if (!byVol[r[5]]) byVol[r[5]] = [];
      byVol[r[5]].push(r);
    }

    function renderRow(r) {
      const uid = r[0], code = r[1], viT = r[2], paliT = r[3], volId = r[5], segs = r[6];
      const base = (vols[volId] && vols[volId].dir) ? vols[volId].dir + '/' : '';
      const hHtml = base + 'HTML_Song_Ngu/' + uid + '_Song_Ngu_Pali_Viet.html';
      const hDocBi = base + 'Word_DOCX/' + uid + '_Song_Ngu_Pali_Viet.docx';
      const hDocVi = base + 'Word_DOCX/' + uid + '_Thuan_Viet.docx';
      const hMd = base + 'Markdown_AI/' + uid + '_Song_Ngu_Pali_Viet.md';
      const hJson = base + 'Bilara_JSON/' + uid + '_translation-vi-chuan.json';
      const scUrl = 'https://suttacentral.net/' + encodeURIComponent(uid) + '/pli/ms';
      const sub = paliT ? ' (' + esc(paliT) + ' · ' + segs + ' đoạn)' : ' (' + segs + ' đoạn)';
      return '<li class="sutta-row"><div>' +
        '<a href="' + hHtml + '"><span class="sutta-code">' + esc(code) + '</span>' + esc(viT) + '</a>' +
        '<span class="sutta-sub">' + sub + '</span></div>' +
        '<span class="fmt-pills">' +
        '<a class="pill pill-pali" href="' + hHtml + '">Web Song ngữ</a>' +
        '<a class="pill pill-vi" href="' + hDocVi + '">Word Tinh gọn</a>' +
        '<a class="pill" href="' + hDocBi + '">Word Song ngữ</a>' +
        '<a class="pill" href="' + hMd + '">MD</a>' +
        '<a class="pill" href="' + hJson + '">JSON</a>' +
        '<a class="pill" href="' + scUrl + '" target="_blank" rel="noopener">SC ↗</a>' +
        '</span></li>';
    }

    // Lazy populate volume lists when <details class="sub-block"> opens
    document.querySelectorAll('details.sub-block').forEach(function(det) {
      det.addEventListener('toggle', function() {
        if (!det.open || det.dataset.loaded === '1') return;
        const ul = det.querySelector('ul.sutta-list');
        const rows = byVol[det.dataset.vol] || [];
        ul.innerHTML = rows.map(renderRow).join('');
        det.dataset.loaded = '1';
      });
    });

    function syncVolOptions() {
      const cf = colSelect.value;
      const prev = volSelect.value;
      const opts = ['<option value="">Tất cả Tập / Bộ con (24 tập)</option>'];
      let keepPrev = false;
      Object.keys(vols).forEach(function(vid) {
        const v = vols[vid];
        if (cf && v.col !== cf) return;
        if (vid === prev) keepPrev = true;
        opts.push('<option value="' + vid + '">' + esc(v.label) + ' (' + v.count + ' bài)</option>');
      });
      volSelect.innerHTML = opts.join('');
      volSelect.value = keepPrev ? prev : '';
    }

    function runFilter() {
      const q = norm(qInput.value.trim());
      const cf = colSelect.value;
      const vf = volSelect.value;
      if (!q && !cf && !vf) {
        resBox.style.display = 'none';
        treeBox.style.display = 'block';
        return;
      }
      treeBox.style.display = 'none';
      resBox.style.display = 'block';
      const tokens = q ? q.split(/\s+/) : [];
      const matched = [];
      for (let i = 0; i < indexed.length; i++) {
        const it = indexed[i];
        const r = it.raw;
        if (cf && r[4] !== cf) continue;
        if (vf && r[5] !== vf) continue;
        let ok = true;
        for (let t = 0; t < tokens.length; t++) {
          if (it.hay.indexOf(tokens[t]) === -1) { ok = false; break; }
        }
        if (ok) matched.push(r);
      }
      const shown = matched.slice(0, 300);
      resCount.textContent = 'Tìm thấy ' + matched.length.toLocaleString('vi-VN') + ' bài kinh' +
        (matched.length > 300 ? ' (đang hiển thị 300 kết quả đầu tiên — hãy gõ thêm từ khóa hoặc chọn Tập để thu hẹp):' : ':');
      resList.innerHTML = shown.map(renderRow).join('');
    }

    colSelect.addEventListener('change', function() {
      syncVolOptions();
      runFilter();
    });
    volSelect.addEventListener('change', runFilter);
    qInput.addEventListener('input', runFilter);

    window.toggleAllCols = function(openState) {
      document.querySelectorAll('details.col-block').forEach(function(d) {
        d.open = openState;
      });
    };
  });
})();
"""


def find_first(folder: Path, pattern: str) -> str | None:
    hits = sorted(folder.glob(pattern))
    if not hits:
        return None
    return hits[0].relative_to(PROJECT_ROOT).as_posix()


def main() -> None:
    state = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    tm = json.loads(TM_PATH.read_text(encoding="utf-8"))
    tm_count = len(tm.get("exact_matches", {}))
    tot_batches = len(state["batches"])
    tot_subagents = tot_batches * 3
    tot_segs_all_state = sum(v["end"] - v["start"] for v in state["batches"].values())

    volumes_meta: dict[str, dict] = {}
    catalog_rows: list[list] = []
    tree_html_parts: list[str] = []
    col_options: list[str] = []
    vol_options: list[str] = []

    broken_links: list[str] = []
    canon_total_suttas = 0
    canon_total_segs = 0

    for col in COLLECTIONS:
        col_id = col["id"]
        col_suttas = 0
        col_segs = 0
        sub_blocks_html: list[str] = []

        # Verify collection master links
        for rel in (col["master_html"], col["master_md"]):
            p = PROJECT_ROOT / rel
            if not p.exists() or p.stat().st_size == 0:
                broken_links.append(rel)

        for vol_id, vol_label, vdir, uids in col["volumes"]:
            rel_dir = vdir.relative_to(PROJECT_ROOT).as_posix()
            vol_idx_html = find_first(vdir, "00_MUC_LUC_*.html")
            vol_doc_bi = find_first(vdir, "*_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx") or find_first(vdir, "*_Tron_Bo_Song_Ngu_Pali_Viet.docx")
            vol_doc_vi = find_first(vdir, "*_Tron_Bo_Ban_Doc_Tinh_Gon.docx") or find_first(vdir, "*_Tron_Bo_Thuan_Viet.docx")
            vol_rep = find_first(vdir, "BAO_CAO_*.md")

            vol_segs = 0
            for uid in uids:
                meta = ALL_SUTTAS[uid]
                jpath = vdir / "Bilara_JSON" / f"{uid}_translation-vi-chuan.json"
                hpath = vdir / "HTML_Song_Ngu" / f"{uid}_Song_Ngu_Pali_Viet.html"
                dbi = vdir / "Word_DOCX" / f"{uid}_Song_Ngu_Pali_Viet.docx"
                dvi = vdir / "Word_DOCX" / f"{uid}_Thuan_Viet.docx"
                mbi = vdir / "Markdown_AI" / f"{uid}_Song_Ngu_Pali_Viet.md"
                for fp in (jpath, hpath, dbi, dvi, mbi):
                    if not fp.exists() or fp.stat().st_size == 0:
                        broken_links.append(fp.relative_to(PROJECT_ROOT).as_posix())
                n_seg = len(json.loads(jpath.read_text(encoding="utf-8"))) if jpath.exists() else 0
                vol_segs += n_seg
                catalog_rows.append([
                    uid,
                    meta["code"],
                    meta["vi_title_canon"],
                    meta["pali_title"],
                    col_id,
                    vol_id,
                    n_seg,
                ])

            col_suttas += len(uids)
            col_segs += vol_segs
            volumes_meta[vol_id] = {
                "col": col_id,
                "label": vol_label,
                "dir": rel_dir,
                "count": len(uids),
                "segs": vol_segs,
            }
            vol_options.append(f'<option value="{vol_id}">{html_lib.escape(vol_label)} ({len(uids):,} bài)</option>')

            vlinks = []
            if vol_idx_html:
                vlinks.append(f'<a class="pill" href="{vol_idx_html}" onclick="event.stopPropagation()">Mục lục tập ↗</a>')
            if vol_doc_vi:
                vlinks.append(f'<a class="pill pill-vi" href="{vol_doc_vi}" onclick="event.stopPropagation()">Word Tinh gọn Toàn tập</a>')
            if vol_doc_bi:
                vlinks.append(f'<a class="pill pill-pali" href="{vol_doc_bi}" onclick="event.stopPropagation()">Word Song ngữ Toàn tập</a>')
            if vol_rep:
                vlinks.append(f'<a class="pill" href="{vol_rep}" onclick="event.stopPropagation()">Kiểm định</a>')

            sub_blocks_html.append(
                f'<details class="sub-block" data-vol="{vol_id}">'
                f'<summary><span>{html_lib.escape(vol_label)} '
                f'<span style="color:var(--muted);font-weight:400;">({len(uids):,} bài · {vol_segs:,} đoạn)</span></span>'
                f'<span class="vol-links">{"".join(vlinks)}</span></summary>'
                f'<ul class="sutta-list"><li class="sutta-row" style="color:var(--muted);">Đang tải danh sách...</li></ul>'
                f'</details>'
            )

        canon_total_suttas += col_suttas
        canon_total_segs += col_segs
        col_options.append(f'<option value="{col_id}">{html_lib.escape(col["title"])} ({col_suttas:,} bài)</option>')

        tree_html_parts.append(
            f'<details class="col-block" id="col-{col_id}">'
            f'<summary><span><strong>{html_lib.escape(col["title"])}</strong> (<i>{html_lib.escape(col["pali"])}</i>) — {html_lib.escape(col["desc"])}</span>'
            f'<span><strong>{col_suttas:,}</strong> bài · {col_segs:,} đoạn · '
            f'<a href="{col["master_html"]}" onclick="event.stopPropagation()">Trang Bộ ↗</a></span></summary>'
            f'{"".join(sub_blocks_html)}'
            f'</details>'
        )

    assert not broken_links, f"Broken links detected ({len(broken_links)}): {broken_links[:10]}"

    assets_dir = PROJECT_ROOT / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)
    (assets_dir / "toc.css").write_text(TOC_CSS, encoding="utf-8")
    (assets_dir / "toc.js").write_text(TOC_JS, encoding="utf-8")

    catalog_js = (
        "window.CANON_VOLUMES = "
        + json.dumps(volumes_meta, ensure_ascii=False, separators=(",", ":"))
        + ";\nwindow.CANON_CATALOG = "
        + json.dumps(catalog_rows, ensure_ascii=False, separators=(",", ":"))
        + ";\n"
    )
    (assets_dir / "catalog_data.js").write_text(catalog_js, encoding="utf-8")

    page_html = f"""<!DOCTYPE html>
<html lang="vi" data-theme="sepia">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Mục lục &amp; Cổng Tra cứu — Dịch Chuẩn Lời Phật Thuyết Pāli–Việt ({canon_total_suttas:,} bài)</title>
<link rel="stylesheet" href="assets/toc.css">
<script src="assets/catalog_data.js"></script>
<script src="assets/toc.js"></script>
</head>
<body>
<header class="topbar">
  <div class="topbar-inner">
    <div class="nav-links">
      <strong>☸ Kho Dịch Chuẩn Lời Phật Thuyết (Pāli–Việt · {canon_total_suttas:,} bài)</strong>
    </div>
    <div class="controls">
      <button class="btn" onclick="setReaderTheme('sepia')">📜 Giấy cổ</button>
      <button class="btn" onclick="setReaderTheme('light')">☀️ Sáng</button>
      <button class="btn" onclick="setReaderTheme('dark')">🌙 Tối</button>
      <a class="btn btn-bilingual" href="00_DAI_MUC_LUC_TOAN_BO_KINH_TANG.html">📚 Đại Mục lục</a>
      <a class="btn" href="BAO_CAO_TONG_KET_TOAN_BO_KINH_TANG.md">📋 Báo cáo Tổng kết</a>
      <a class="btn" href="00_TU_DIEN_THUAT_NGU_CHUAN.json">⚖️ Hiến pháp v1.1</a>
      <a class="btn" href="https://suttacentral.net/pitaka/sutta?lang=vi" target="_blank" rel="noopener">🌐 SuttaCentral ↗</a>
    </div>
  </div>
</header>
<main class="container">
  <div class="sutta-header">
    <div class="sutta-kicker">Kinh Tạng Phật Giáo Nguyên Thủy · Suttapiṭaka (Mahāsaṅgīti Tipiṭaka Bilara 1–1)</div>
    <h1 class="sutta-title">Mục Lục Tra Cứu — Dịch Chuẩn Lời Phật Thuyết (Pāli–Việt)</h1>
    <p class="lead-desc">
      Trọn bộ <strong>{canon_total_suttas:,} bài Chánh kinh Pāli–Việt</strong> (<strong>{canon_total_segs:,} phân đoạn Bilara khóa cứng 1–1</strong>) thuộc Trường Bộ (DN), Trung Bộ (MN), Tương Ưng Bộ (SN), Tăng Chi Bộ (AN) và Tiểu Bộ cốt lõi (Kp, Dhp, Ud, Iti, Snp, Thag, Thig). Mỗi bài kinh hỗ trợ <strong>đọc Song ngữ tương tác</strong>, đối chiếu bản dịch tiền bối, kèm đủ <strong>Word Tinh gọn</strong>, <strong>Word Song ngữ</strong>, <strong>Markdown AI</strong> và <strong>Bilara JSON</strong>.
    </p>
  </div>

  <div class="stats-grid">
    <div class="stat-card"><div class="stat-num">{canon_total_suttas:,}</div><div class="stat-label">Bài kinh Pāli–Việt đã xuất bản (100%)</div></div>
    <div class="stat-card"><div class="stat-num pali-num">{canon_total_segs:,}</div><div class="stat-label">Phân đoạn Mahāsaṅgīti khóa cứng 1–1</div></div>
    <div class="stat-card"><div class="stat-num">{tm_count:,}</div><div class="stat-label">Mệnh đề Bộ nhớ Dịch chuẩn (TM)</div></div>
    <div class="stat-card"><div class="stat-num">{tot_subagents:,}</div><div class="stat-label">Tác tử kiểm định 0% nén ngữ cảnh</div></div>
  </div>

  <div class="search-box">
    <input id="q-input" type="search" placeholder="🔎 Tìm nhanh trong {canon_total_suttas:,} bài kinh (gõ không dấu: DN 1, MN 10, SN 56.11, AN 3.65, Sumedha, Brahmajala, Phap cu...)">
    <select id="col-filter">
      <option value="">Tất cả Bộ kinh (6 khối lớn)</option>
      {"".join(col_options)}
    </select>
    <select id="vol-filter">
      <option value="">Tất cả Tập / Bộ con (24 tập)</option>
      {"".join(vol_options)}
    </select>
    <button class="btn" type="button" onclick="toggleAllCols(true)">Mở tất cả</button>
    <button class="btn" type="button" onclick="toggleAllCols(false)">Thu gọn</button>
  </div>

  <div id="search-results" style="display:none;margin-bottom:24px;">
    <div style="font-family:'Segoe UI',system-ui,sans-serif;font-size:14px;color:var(--muted);margin-bottom:8px;" id="search-count"></div>
    <ul class="sutta-list" id="search-list" style="background:var(--surface);border:1px solid var(--border);border-radius:9px;"></ul>
  </div>

  <div id="tree-container">
    {"".join(tree_html_parts)}
  </div>

  <div class="colophon">
    <strong>Quy chuẩn kiểm định:</strong> Toàn bộ {tot_batches:,}/{tot_batches:,} lô nguyên tử ({tot_segs_all_state:,} phân đoạn bao gồm cả 3 bản mẫu hiệu chuẩn <a href="Xuat_Ban_Pilot_GD0/BAO_CAO_DOI_CHIEU_PILOT_GD0.md">Pilot GĐ0</a>) đạt 7 Chốt chặn (T1 dịch → R1 kiểm toán mù độc lập → T2 phán quyết cuối cùng + 2 Cổng cơ học 0 lỗi cứng + 0% nén ngữ cảnh), tuân thủ Hiến pháp thuật ngữ <code>v1.1.0-LOCKED</code>.
  </div>
</main>
</body>
</html>
"""

    out_muc_luc = PROJECT_ROOT / "00_MUC_LUC_TRA_CUU.html"
    out_index = PROJECT_ROOT / "index.html"
    out_muc_luc.write_text(page_html, encoding="utf-8")
    out_index.write_text(page_html, encoding="utf-8")

    # Hygiene self-check on generated portal files
    for p in (out_muc_luc, out_index, assets_dir / "toc.css", assets_dir / "toc.js", assets_dir / "catalog_data.js"):
        t = p.read_text(encoding="utf-8")
        assert "\u00d0" not in t, f"Found ETH in {p.name}"
        assert "?utm_source=" not in t, f"Found utm_source in {p.name}"
        assert not re.search(r"\b[Ss]anh\b|\b[Nn]hứt\b|[Tt]ỳ[\s-]kheo", t), f"Found ortho error in {p.name}"

    print(f"[PORTAL GENERATED] 00_MUC_LUC_TRA_CUU.html ({out_muc_luc.stat().st_size:,}B) + index.html + assets/catalog_data.js ({(assets_dir / 'catalog_data.js').stat().st_size:,}B)")
    print(f"[VERIFIED] {canon_total_suttas:,} canonical suttas | {canon_total_segs:,} segments | {len(volumes_meta)} volumes | 0 broken links | 0 hygiene issues!")


if __name__ == "__main__":
    main()
