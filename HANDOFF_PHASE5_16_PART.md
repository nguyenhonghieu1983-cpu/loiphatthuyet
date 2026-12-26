# HỒ SƠ BÀN GIAO GIỮA PHA `phase5_16` (`AN 8.1–8.20` XONG / `AN 8.21–8.44` CHỜ NỐI TIẾP) — `HANDOFF_PHASE5_16_PART.md`

- **Ngày ghi bàn giao giữa pha:** `2026-12-23`
- **Phiên thực hiện phần 1/2:** `conversation://f0eac7f2-5e32-4467-9dea-66e6eb4efbe3` (`total_ctx = 170.815` tokens — **dừng chủ động trước ngưỡng nén**, `0%` nén ngữ cảnh)
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Pha `phase5_16` (`an8.1..an8.44`, `44` tệp `an8`, `2.144` phân đoạn Bilara, `16` lô nguyên tử thuần phẩm `an8_b01..an8_b16`):** **ĐẠT `50%` (`8/16` lô `AUDITED`, `1.121/2.144` đoạn = `52,3%`, `8/16` lô `PENDING`, `1.023` đoạn)** — Đã hoàn tất trọn vẹn **Phẩm 1 *Mettāvagga* (`an8.1–8.10`, `512` đoạn)** và trọn vẹn **Phẩm 2 *Mahāvagga* (`an8.11–8.20`, `609` đoạn)**.
- **An toàn Zero-Compaction & Mù Tuyệt đối:** **`24/24` Subagent T1–R1–T2 + chính phiên điều phối `0%` nén ngữ cảnh**, **`8/8` gói `R1-BLIND` xác minh mù tuyệt đối (chỉ đọc đúng 3 tệp được phép)**, Gate 1 & Gate 2 **`0` lỗi cứng** (`1` cảnh báo mềm dương tính giả hợp lệ `an8.6:2.4` đại từ sở hữu `no`).
- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`76.281` mệnh đề chuẩn** (tăng **`+653`** mệnh đề mới từ mốc `75.628`: `+256` sau Đợt 1 + `+397` sau Đợt 2).
- **Tổng tích lũy toàn dự án:** `897` lô `PUBLISHED`, `8` lô `AUDITED`, `8` lô `PENDING` | `3.288` bài/tệp kinh `PUBLISHED`, `44` bài `an8` đang `PENDING` (chờ hậu kiểm toàn bài cuối `phase5_16`).

---

## 1. Bảng Khóa Sổ 8 Lô Đã `AUDITED` (`an8_b01..an8_b08` — Trọn Phẩm 1–2, `1.121` Đoạn)

| Lô | Phạm vi kinh | Số đoạn | Trạng thái | Subagent `0%` Compact / Mù | R1-BLIND (`H/M/L/I`) | T2 Phán quyết (`A/M/R`) | Chú thích ngữ văn | Gate 2 (Cứng/Mềm) | SHA-256 (12 ký tự) |
|---|---|---:|---|---|---|---|---:|---|---|
| `an8_b01` | `an8.1..an8.5` (Phẩm 1 *Mettāvagga* 1/4) | 142 | `AUDITED` | 3/3 PASS / B=0 | 29 (`0H/7M/16L/6I`) | 29 (`11A/11M/7R`) | 9 | `0 / 0` | `fc91eec487fc` |
| `an8_b02` | `an8.6..an8.7` (Phẩm 1 *Mettāvagga* 2/4) | 133 | `AUDITED` | 3/3 PASS / B=0 | 22 (`0H/6M/10L/6I`) | 22 (`12A/6M/4R`) | 9 | `0 / 1*` | `eb69cfb74e05` |
| `an8_b03` | `an8.8..an8.9` (Phẩm 1 *Mettāvagga* 3/4) | 151 | `AUDITED` | 3/3 PASS / B=0 | 17 (`1H/2M/11L/3I`) | 17 (`11A/4M/2R`) | 9 | `0 / 0` | `354e52107be8` |
| `an8_b04` | `an8.10` (Kết trọn Phẩm 1 *Mettāvagga* 4/4) | 86 | `AUDITED` | 3/3 PASS / B=0 | 22 (`0H/4M/11L/7I`) | 22 (`11A/10M/1R`) | 9 | `0 / 0` | `3989f0edf591` |
| `an8_b05` | `an8.11` (Phẩm 2 *Mahāvagga* 1/4) | 102 | `AUDITED` | 3/3 PASS / B=0 | 46 (`3H/1M/24L/18I`) | 46 (`23A/15M/8R`) | 9 | `0 / 0` | `e34846237fa2` |
| `an8_b06` | `an8.12` (Phẩm 2 *Mahāvagga* 2/4) | 152 | `AUDITED` | 3/3 PASS / B=0 | 24 (`3H/1M/10L/10I`) | 24 (`14A/6M/4R`) | 10 | `0 / 0` | `79455481ba03` |
| `an8_b07` | `an8.13..an8.16` (Phẩm 2 *Mahāvagga* 3/4) | 175 | `AUDITED` | 3/3 PASS / B=0 | 26 (`0H/3M/10L/13I`) | 26 (`16A/9M/1R`) | 9 | `0 / 0` | `ee7dc650b16a` |
| `an8_b08` | `an8.17..an8.20` (Kết trọn Phẩm 2 *Mahāvagga* 4/4) | 180 | `AUDITED` | 3/3 PASS / B=0 | 24 (`0H/8M/9L/7I`) | 24 (`15A/1M/8R`) | 10 | `0 / 0` | `a09bb178fdc9` |
| **TỔNG ĐÃ XONG** | **`an8.1..an8.20` (`20` tệp kinh)** | **1.121** | **8/8 `AUDITED`** | **24/24 PASS / B=0** | **210** (`7H/32M/101L/70I`) | **210** (`113A/62M/35R`) | **74** | **`0 / 1*`** | — |

- `*` Cảnh báo mềm duy nhất tại `an8_b02` (`an8.6:2.4`, `NEGATION_REVIEW`): `no` trong `Bhagavaṁmūlakā no, bhante, dhammā` là đại từ sở hữu số nhiều (“của chúng con”), dương tính giả hợp lệ đã ghi nhận trong `audit_logs/an8_b02_audit_log.json`.

---

## 2. Hạ Tầng Đã Khai Báo & Hiệu Đính Ngữ Văn Trọng Yếu (Đã Sẵn Sàng 100%)

- `config.py`: Đã khai báo `PUBLISH_AN_V5_DIR`, `AN_NIPATA_NAMES["an8"]`, `5` vagga `an8` trong `AN_VAGGA_NAMES`, `_AN_PHASE5_16_SPECS` (`44` tệp `an8.1..an8.44`), và `16` lô nguyên tử thuần phẩm `an8_b01..an8_b16`. Đã đồng bộ 3 tiêu đề đã hiệu đính qua R1–T2:
  - `an8.8`: `Kinh Uttara Về Sự Suy Đọa` (sửa lỗi sở hữu cách sai vì Devadatta mới suy đọa)
  - `an8.11`: `Kinh Verañja` (tách nhân danh nam tánh `Verañja` khỏi địa danh nữ tánh `Verañjā`)
  - `an8.13`: `Kinh Con Ngựa Thuần Chủng` (`assājānīya`, khớp `AN 3–4`)
- `audit_gate.py`: Đã bổ sung `4` quy tắc số học đặc thù `an8.1–44` (`NUMBER_RULES = 306`) và `31` quy tắc dấu phụ Pāli MS mới (`PROPER_NOUN_DIACRITICS = 1.750`, `0` self-hit). Đã mở khóa `verañjā_an8` (bỏ chặn `\bVerañja\b` để phân biệt đúng `Verañja`/`Verañjā`).
- **Tài nguyên & gói lô:** Đã chạy `fetch_resources.py --phase phase5_16` (`44/44` Sujato EN + Pāli gốc MS + HTML + `translation_state.json`) và đã **tái chuẩn bị `prepare_batch.py --batch`** cho cả `an8_b09..an8_b16` theo `canonical_tm.json` mới nhất (`76.281` mệnh đề).
- **Hiệu đính ngữ văn tiêu biểu Đợt 1–2:**
  - `an8_b01`: Sửa quy chiếu kép `yatthassa` (`an8.2:1.3, 2.1, 9.2, 10.1`), `uttariṁ appaṭivijjhanto` (`an8.1:2.3`), `vājapeyyaṁ / sammāpāsaṁ / niraggaḷaṁ` (`an8.1:5.4`), `bhavassa pāragū` (`an8.5:4.4`).
  - `an8_b02`: Sửa `tiṭṭhati` (`an8.6:4.1/6.1`), “ưa thuận/chống đối”, `sutavatopi`, tách chủ–vị `9.4`, thì tương lai `an8.7:6.9`.
  - `an8_b03`: Đổi tiêu đề `an8.8:0.3` sang `Kinh Uttara Về Sự Suy Đọa`, khôi phục `anabhibhuyya` (`11.1–11.8`), `pāsādiko`/`tibbarāgo` (`an8.9`).
  - `an8_b04`: Sửa `yāva … na` (“chừng nào … còn chưa”), thể tác nhân `samaṇadūsī`/`yavadūsī`, xác nhận *uddāna* đủ `10` kinh (`dve vipattiyo` đồng vị `Devadatto ca uttaro`).
  - `an8_b05`: Phân biệt `Verañja`/`Verañjā`, `tālāvatthukatā` (“gốc cây thốt-nốt bị chặt ngang”), `padāletvā`, `atikkantamānusakena`.
  - `an8_b06`: Sửa nghĩa chủ động `jegucchī`, `dhammassa cānudhammaṁ`, đồng bộ `31/31` `X-āya dhammaṁ deseti`, `venayiko`, `nikkujjitaṁ`, 3 câu quy y.
  - `an8_b07`: Sửa lỗi đảo cách `satthiṁ/rathīsāya` (`an8.14:4.1, 12.4`, lệch cả trên EN Sujato!), `dhāretā`, nhịp kệ ngũ ngôn `an8.16:3.3–3.4`.
  - `an8_b08`: Sửa lỗi đánh máy `Kẻ ngu sĩ kia` (`an8.20:5.6`), bổ sung tân ngữ `vāheti/ussāreti`, bỏ `loài` trước các bậc Thánh, đồng bộ `Kinh Verañja` (`an8.20:10.1`), `8` pháp đại dương và *uddāna* đủ `10` kinh Phẩm 2.

---

## 3. Danh Sách 8 Lô `PENDING` Cần Nối Tiếp (`an8_b09..an8_b16`, `1.023` Đoạn)

| Lô | Phạm vi kinh & Phẩm | Số đoạn | TM đã sẵn sàng | Ghi chú |
|---|---|---:|---:|---|
| `an8_b09` | `an8.21..an8.22` — Phẩm 3 *Gahapativagga* (1/4) | 147 | 20 | `Paṭhama/Dutiyauggasutta` |
| `an8_b10` | `an8.23..an8.26` — Phẩm 3 *Gahapativagga* (2/4) | 151 | 9 | `Hatthaka`, `Mahānāma`, `Jīvaka` |
| `an8_b11` | `an8.27..an8.29` — Phẩm 3 *Gahapativagga* (3/4) | 112 | 8 | `Paṭhama/Dutiyabala`, `Akkhaṇa` |
| `an8_b12` | `an8.30` — Kết trọn Phẩm 3 *Gahapativagga* (4/4) | 119 | 27 | `Anuruddhamahāvitakkasutta` + *uddāna* Phẩm 3 |
| `an8_b13` | `an8.31..an8.35` — Phẩm 4 *Dānavagga* (1/2) | 134 | 15 | `Dāna`, `Dānavatthu`, `Khetta`, `Dānūpapatti` |
| `an8_b14` | `an8.36..an8.40` — Kết trọn Phẩm 4 *Dānavagga* (2/2) | 142 | 17 | `Puññakiriyavatthu`, `Sappurisa`, `Abhisanda`, `Duccaritavipāka` + *uddāna* Phẩm 4 |
| `an8_b15` | `an8.41..an8.42` — Phẩm 5 *Uposathavagga* (1/2) | 132 | 53 | `Saṅkhittūposatha`, `Vitthatūposatha` (16 đại quốc, tuổi thọ 6 cõi trời) |
| `an8_b16` | `an8.43..an8.44` — Phẩm 5 *Uposathavagga* (2/2) | 86 | 47 | `Visākhāsutta` (trùng mạnh `an8.42`!) & `Vāseṭṭhasutta` |
| **TỔNG CÒN LẠI** | **`an8.21..an8.44` (`24` tệp kinh)** | **1.023** | **196** | `8` lô `PENDING` (chạy Đợt 3: `b09–b12`, rồi sync TM, rồi Đợt 4: `b13–b15` → sync TM + re-prepare `b16` → `b16`) |

---

## 4. Hướng Dẫn Nối Mạch Cho Phiên Kế Tiếp (RESUME `phase5_16`)

1. **Bỏ qua `an8_b01..an8_b08`** (đã `AUDITED`, `0%` nén, đã đồng bộ TM). Không cần sửa lại `config.py` hay `audit_gate.py` (trừ khi T2 phát hiện tiêu đề cần đồng bộ thêm).
2. Thực thi **Đợt 3 (`an8_b09..an8_b12`, trọn Phẩm 3 *Gahapativagga*, `529` đoạn)** theo đủ 7 Chốt chặn (`T1 → check_compaction + Gate 1 + --blind-r1 → R1-BLIND (mù tuyệt đối) → check_compaction + whitelist read_file → T2 → check_compaction + Gate 2`), rồi chạy `run_status.py --sync-tm` và tái chuẩn bị TM cho `an8_b13..an8_b16`.
3. Thực thi **Đợt 4 (`an8_b13..an8_b15`, `408` đoạn)** → `run_status.py --sync-tm` → `prepare_batch.py --batch an8_b16` (để `an8.43` kế thừa trọn TM từ `an8.42`!) → thực thi **`an8_b16` (`86` đoạn)** → `run_status.py --sync-tm`.
4. Kiểm chứng đọc ngược toàn bộ **`44` tệp kinh `an8.1..an8.44`** (`KD=[]`, `EMPTY=[]`, `BAD_Q=[]`, `SQ=[]`, `HYG=[]`, `TITLE_PARENS=[]`, `TITLE_DRIFT=[]`), lưu ý chuẩn `:0.1 = "Tăng Chi Bộ 8"`, `:0.2 = "3. Phẩm Gia Chủ" / "4. Phẩm Bố Thí" / "5. Phẩm Trai Giới"`, cập nhật `suttas[uid]["status"] = "AUDITED"` cho cả `44` bài `an8` trong `translation_state.json`.
5. Ghi `HANDOFF_PHASE5_17.md` tổng hợp trọn vẹn `16/16` lô (`an8_b01..an8_b16`, `2.144` đoạn, `48/48` Subagent `0%` nén ngữ cảnh) rồi chạy:
   `python "g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\pali_translator_pipeline\auto_relay.py" --handover --completed-phase phase5_16 --handoff-file HANDOFF_PHASE5_17.md`
   *(Nhớ kiểm tra token thật trong `transcript.jsonl` trước khi mở Đợt 4 nếu cần!)*
