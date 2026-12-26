(function() {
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
