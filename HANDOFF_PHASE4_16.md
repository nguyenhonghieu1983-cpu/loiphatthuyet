# HỒ SƠ KHÓA SỔ PHA `phase4_15` (`SN 35.207-209`–`SN 37.26`) — BÀN GIAO PHIÊN `phase4_16` (`HANDOFF_PHASE4_16.md`)

- **Ngày khóa sổ `phase4_15`:** `2026-12-22`
- **Phiên thực hiện `phase4_15`:** `conversation://5dc65baa-2d46-446c-9e41-12cc319e25b5`
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Giai đoạn 4 — Phiên `phase4_15` (`SN 35.207-209`–`SN 37.26`, phần 3/5 của Tập 4 Thiên Sáu Xứ *Saḷāyatanavagga*, `SN 35`–`SN 44`: kết trọn `17. Saṭṭhipeyyālavagga`, trọn `18. Samuddavagga`–`19. Āsīvisavagga` kết thúc toàn thiên *Saḷāyatanasaṁyutta*, trọn `SN 36` *Vedanāsaṁyutta* 3 phẩm, và `SN 37` *Mātugāmasaṁyutta* trọn 2 phẩm đầu + mở đầu `3. Balavagga`; `89` bài/tệp kinh, `15` lô nguyên tử, `2.172` phân đoạn Bilara):** **HOÀN TẤT & KIỂM ĐỊNH `AUDITED` 100%** (`15/15` lô `AUDITED`, `89/89` bài kinh `AUDITED`, **`45/45` Subagent T1–R1–T2 + chính phiên điều phối `0%` nén ngữ cảnh**, **`15/15` gói `R1-BLIND` xác minh mù tuyệt đối `B=0`** trên `transcript.jsonl`, Gate 2 **`0` lỗi cứng / `9` cảnh báo mềm dương tính giả hợp lệ**, **`KEY_MISMATCH = 0`**, **`TITLE_DIFFS = 0`**, **`VAGGA_0.2_MISMATCH = 0`**, **`BAD_QUOTES = 0`**, **`COMMA_IN_SQ = 0`**, **`ISSUES = 0`** — `0` ngoặc thẳng/`Ð`/`sanh`/`nhứt`/`Tỳ-kheo`/`Tì-kheo`/`A la hán`/`…pe…`/AI clichés/`cảm xúc`/tên sai MS (`Koṭṭhita`, `Kimbila`, `Pasayka`, `Moliyasivaka`, `kimsuka`); `4` đoạn có ngoặc tròn ngoài `0.3` đều bám nguyên bản MS: `sn35.245:5.11` `(…)`, `sn36.8:6.9` và `sn36.18:1.9` ghi chú triển khai rộng, `sn37.4:1.8` `(…)`).
- **Mốc xuất bản:** `publish_milestone = null` (chưa đến mốc xuất bản tập ở phiên này; sẽ xuất bản trọn Tập 4 Thiên Sáu Xứ *Saḷāyatanavagga*, `SN 35`–`SN 44`, ở cuối `phase4_17`).

---

## 1. Bảng Khóa Sổ Chi Tiết Pha `phase4_15` (`SN 35.207-209`–`SN 37.26` — Đã Chốt `AUDITED` 100%)

| Lô | Phạm vi kinh | Số đoạn | Trạng thái | Subagent `0%` Compact / Mù | R1-BLIND (`H/M/L/I`) | T2 Phán quyết (`A/M/R`) | Chú thích ngữ văn | Gate 2 (Cứng/Mềm) | SHA-256 (12 ký tự) |
|---|---|---:|---|---|---|---|---:|---|---|
| `sn35_b29` | SN 35.207–227 kết trọn *Saṭṭhipeyyālavagga* (11 tệp) | 112 | `AUDITED` | 3/3 PASS / B=0 | 4 (`0H/0M/4L/0I`) | 4 (`2A/0M/2R`) | 9 | `0 / 0` | `3e01d2b65624` |
| `sn35_b30` | SN 35.228–35.232 *Samuddavagga* (1/2: *Samudda 1–2, Bāḷisikopama, Khīrarukkhopama, Koṭṭhika*) | 181 | `AUDITED` | 3/3 PASS / B=0 | 15 (`0H/4M/11L/0I`) | 15 (`11A/2M/2R`) | 9 | `0 / 0` | `455e18960806` |
| `sn35_b31` | SN 35.233–35.237 kết *Samuddavagga* (2/2: *Kāmabhū–Hatthapādopama 1–2*) | 157 | `AUDITED` | 3/3 PASS / B=0 | 14 (`1H/4M/9L/0I`) | 19\* (`6A/6M/7R`) | 9 | `0 / 5`\* | `17cb22a5c59b` |
| `sn35_b32` | SN 35.238–35.242 *Āsīvisavagga* (1/4: *Āsīvisopama–Dutiyadārukkhandhopama*) | 183 | `AUDITED` | 3/3 PASS / B=0 | 28 (`0H/12M/16L/0I`) | 28 (`16A/12M/0R`) | 10 | `0 / 0` | `788e2561fe62` |
| `sn35_b33` | SN 35.243–35.244 *Āsīvisavagga* (2/4: *Avassutapariyāya, Dukkhadhamma*) | 164 | `AUDITED` | 3/3 PASS / B=0 | 19 (`0H/1M/18L/0I`) | 19 (`12A/7M/0R`) | 10 | `0 / 0` | `1f0eda575726` |
| `sn35_b34` | SN 35.245–35.246 *Āsīvisavagga* (3/4: *Kiṁsukopama, Vīṇopama*) | 137 | `AUDITED` | 3/3 PASS / B=0 | 16 (`0H/1M/15L/0I`) | 16 (`14A/2M/0R`) | 10 | `0 / 0` | `e5759bdeaa49` |
| `sn35_b35` | SN 35.247–35.248 kết *Āsīvisavagga* & *Saḷāyatanasaṁyutta* (4/4) | 122 | `AUDITED` | 3/3 PASS / B=0 | 8 (`0H/0M/8L/0I`) | 9\* (`7A/1M/1R`) | 9 | `0 / 1`\* | `948a09d3fd7a` |
| `sn36_b01` | SN 36.1–36.6 *Vedanāsaṁyutta — Sagāthāvagga* (1/2: *Samādhi–Salla*) | 171 | `AUDITED` | 3/3 PASS / B=0 | 14 (`0H/1M/5L/8I`) | 15\* (`5A/3M/7R`) | 10 | `0 / 1`\* | `a1e193d4b82e` |
| `sn36_b02` | SN 36.7–36.10 kết *Sagāthāvagga* (2/2: *Gelañña 1–2, Anicca, Phassamūlaka*) | 135 | `AUDITED` | 3/3 PASS / B=0 | 15 (`0H/0M/11L/4I`) | 15 (`8A/0M/7R`) | 9 | `0 / 0` | `1fad7c4007dc` |
| `sn36_b03` | SN 36.11–36.18 *Rahogatavagga* (1/2: *Rahogata–Dutiyasambahula*) | 184 | `AUDITED` | 3/3 PASS / B=0 | 14\*\* (`0H/0M/9L/5I`) | 16\* (`10A/3M/3R`) | 9 | `0 / 2`\* | `169dd89bd190` |
| `sn36_b04` | SN 36.19–36.20 kết *Rahogatavagga* (2/2: *Pañcakaṅga, Bhikkhu*) | 158 | `AUDITED` | 3/3 PASS / B=0 | 6 (`0H/0M/6L/0I`) | 6 (`3A/1M/2R`) | 9 | `0 / 0` | `471814134daa` |
| `sn36_b05` | SN 36.21–36.26 *Aṭṭhasatapariyāyavagga* (1/2: *Sīvaka–Sambahulabhikkhu*) | 136 | `AUDITED` | 3/3 PASS / B=0 | 8 (`0H/0M/7L/1I`) | 8 (`4A/1M/3R`) | 9 | `0 / 0` | `d014c33c42c6` |
| `sn36_b06` | SN 36.27–36.31 kết *Aṭṭhasatapariyāyavagga* & *Vedanāsaṁyutta* (2/2) | 94 | `AUDITED` | 3/3 PASS / B=0 | 9 (`0H/0M/9L/0I`) | 9 (`2A/5M/2R`) | 9 | `0 / 0` | `7c6c6cfcb705` |
| `sn37_b01` | SN 37.1–37.14 *Mātugāmasaṁyutta* trọn *Paṭhamapeyyālavagga* | 146 | `AUDITED` | 3/3 PASS / B=0 | 6 (`0H/0M/2L/4I`) | 6 (`4A/0M/2R`) | 9 | `0 / 0` | `049c8975c2ad` |
| `sn37_b02` | SN 37.15–37.26 trọn *Dutiyapeyyālavagga* & mở đầu *Balavagga* | 92 | `AUDITED` | 3/3 PASS / B=0 | 8 (`0H/1M/2L/5I`) | 8 (`4A/1M/3R`) | 10 | `0 / 0` | `8ea21c4af85a` |
| **TỔNG `phase4_15`** | **`SN 35.207-209`–`SN 37.26` (`89` bài/tệp kinh)** | **2.172** | **15/15 `AUDITED`** | **45/45 PASS / B=0** | **184** (`1H/24M/132L/27I`) | **193** (`108A/44M/41R`) | **140** | **`0 / 9`** | — |

*(\*`9` cảnh báo mềm dương tính giả hợp lệ đều đã được T2 phán quyết `REJECTED` trong `adjudications`, gồm: `5` thành ngữ so sánh `varaṁ … na tveva` = `thà … còn hơn là` tại `sn35.235:1.4, 2.1, 3.1, 4.1, 5.1`, và `4` đại từ Pāli `no` = `của chúng con/chúng ta` tại `sn35.247:6.3`, `sn36.6:1.4`, `sn36.16:1.4`, `sn36.18:1.5`. \*\*`sn36_b03_r1_findings.json` tách `9` `findings` + `5` `info_notes` = `14` mục.)*

- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`53.105` mệnh đề chuẩn** (tăng **`+1.223`** mệnh đề mới từ mốc `51.882` cuối `phase4_14`: `+486` sau Đợt 1, `+437` sau Đợt 2, `+300` sau Đợt 3).
- **Chính phiên điều phối `5dc65baa-2d46-446c-9e41-12cc319e25b5`:** `PASS (0% COMPACTION) | lines=216`.
- **Tổng tích lũy toàn dự án đến cuối `phase4_15`:** **`602/602` lô (`559 PUBLISHED` + `43 AUDITED`)**, **`1.600/1.600` bài kinh (`1.342 PUBLISHED` + `258 AUDITED`)**, **`86.922` phân đoạn Bilara**, **`1.806/1.806` Subagent T1–R1–T2 `0%` nén ngữ cảnh (`602/602` `3/3_0C`)**, **`53.105` mệnh đề TM chuẩn**.

---

## 2. Hạ Tầng Đã Cập Nhật & Quy Ước Thuật Ngữ Khóa Liên Kinh (`SN 35`–`SN 37`)

### A. Hạ tầng pipeline đã cập nhật trong `phase4_15`
- `config.py`:
  - Mở rộng `SN_SAMYUTTA_NAMES` với 2 tương ưng mới: `sn36` (*Tương Ưng Thọ — Vedanāsaṁyutta*), `sn37` (*Tương Ưng Nữ Nhân — Mātugāmasaṁyutta*).
  - Mở rộng `SN_VAGGA_NAMES` với 8 phẩm mới (`sn35`: `18. Samuddavagga`, `19. Āsīvisavagga`; `sn36`: `1. Sagāthāvagga`, `2. Rahogatavagga`, `3. Aṭṭhasatapariyāyavagga`; `sn37`: `1. Paṭhamapeyyālavagga`, `2. Dutiyapeyyālavagga`, `3. Balavagga`).
  - Khai báo `_SN_PHASE4_15_SPECS` (`89` bài/tệp kinh, khớp 100% `campaign_queue.json`; `sn37.16–24` trỏ chung về tệp gộp HTMC `SN37/sn37.16_37_16_24.md`, `sn36.25` & `sn36.30` dịch mới hoàn toàn vì không có tệp HTMC) và `15` lô nguyên tử `sn35_b29`..`sn35_b35`, `sn36_b01`..`sn36_b06`, `sn37_b01`..`sn37_b02` (`92–184` đoạn/lô).
- `audit_gate.py`:
  - Bổ sung `27` quy tắc dấu phụ MS mới (`samuddavagg_sn35`..`pasayhasutt`, **`SELF-MATCHES: 0`**; tổng `PROPER_NOUN_DIACRITICS = 826`, `NUMBER_RULES = 254`).
- `translation_state.json`: Cập nhật toàn bộ `89/89` bài & `15/15` lô `phase4_15` sang `"AUDITED"`.

### B. Quy ước khóa đồng bộ kế thừa cho `phase4_16`–`phase4_17`
- **Tên phẩm `0.2` khóa đồng bộ:** `17. Phẩm Sáu Mươi Kinh Lược`, `18. Phẩm Biển`, `19. Phẩm Rắn Độc` (`SN 35`); `1. Phẩm Có Kệ`, `2. Phẩm Độc Cư`, `3. Phẩm Một Trăm Lẻ Tám Pháp Môn` (`SN 36`); `1. Phẩm Lược Thứ Nhất`, `2. Phẩm Lược Thứ Hai`, **`3. Phẩm Lực`** (`SN 37` — tiếp tục trong `phase4_16`!).
- **Thuật ngữ cốt lõi `SN 35`–`SN 37`:** `gandhā` = `các hương`, `phoṭṭhabbā` = `các xúc trần` (tách khỏi `phassa` = `xúc`), `vedanā` = `thọ`/`cảm thọ` (tuyệt đối không `cảm xúc`/`tình cảm`), `sāmisa`/`nirāmisa` thân kinh `sn36.31` = `thuộc vật chất / không thuộc vật chất` (khóa `0.3` `Kinh Vô Nhiễm`), `paṭippassaddha` = `lắng dịu`, `mātugāma` = `người nữ`, `purisa` = `người nam`, `surāmeraya` = `rượu men, rượu nấu` (khớp `sn37.14` & `sn37.24`), `ganh tỵ` (`issukī`), `kìm` (không phương ngữ `kềm`).
- **Dấu câu & ngoặc:** câu thoại độc lập trọn vẹn dùng `.”`/`?”`; dấu khung đặt NGOÀI ngoặc đóng (`COMMA_IN_SQ = 0`); `…v.v…”` (không dư dấu chấm `…v.v….”`); `0` ngoặc thẳng/`Ð`/AI clichés/`…pe…`.
- **Các hiệu đính & phát hiện ngữ văn nổi bật (`1` lỗi `HIGH`, `24` `MEDIUM` & dị bản MS):**
  - **`sn35.235:6.2` (`HIGH`, `sn35_b31`):** R1-BLIND bắt đúng lỗi đảo nghĩa cấu trúc `varaṁ … na tveva` (phá hòa hợp Tăng) → T2 sửa triệt để, đồng thời chuẩn hóa `Imināpi` (`sn35.234:4.5/5.5/6.5`), `vañjhaṁ jīvitānaṁ` (`sn35.235:6.3`) và `kềm`→`kìm`.
  - **`sn35.246:4.21` (`MAJOR`, `sn35_b34`):** bổ sung tân ngữ `"tro ấy"` cho `ophuneyya`, kiểm chứng `udujitaṁ … sudujitaṁ` (đối chiếu Spk `tajjitaṁ, sutajjitaṁ`) và giữ chuẩn `kiṁsuka` (`ṁ`).
  - **`sn36.6:4.1–4.2` (`MAJOR`, `sn36_b01`):** giữ sát MS phủ định đơn `na vedanaṁ vedayati` (0 bình giải ẩn), làm rõ đồng chủ thể `sapañño`/`bahussutopi` và chú giải ngữ văn ở `philological_notes` (`10` mục).
  - **`sn36.31:13.2` (`sn36_b06`):** sửa `bhikkhunā` số ít (`Thuở Trước, Trí cùng Vị Tỷ-kheo;`, thay vì `Nhiều Tỷ-kheo`).
  - **`sn35.228–248` & `sn36`–`sn37`:** sửa `vedagū`, `virājitā` (`đã phai sạch`), `amohayī`, `terovassiko` (`sn35_b30`), `bhājanaṁ`/`antaracaro`/`yadicchakaṁ`/`na madāya`/`devo` (`sn35_b32`), `sn35.243:5.18` (`sn35_b33`), `sn35.248` sửa lỗi HTMC `rogo`→`bệnh tật` & `arūpī`, `sn36.19` sửa số học `16`→`18/36/108` cảm thọ + dị bản `santaṁ`, `sn36.21` sửa chú thích `pitta`/`semha`, `sn36.29` bỏ vế thứ 5 dư ở HTMC, dịch mới `sn36.25` & `sn36.30`, khôi phục trọn `sn37.16–24` & `uddāna` ngũ ngôn `sn37.14:2.2` / `sn37.24:2.0–2.6`.
  - **Cân bằng ngoặc MS (`diff=0/0` toàn `89/89` bài):** xử lý sạch `sn35.235` (`sq=-1` → `3/3`), `sn35.242:1.7` (`dq=+1` → `4/4`), `sn35.244:4.3/9.3` (`dq=-1` → `5/5`), `sn36.6:1.5` (`dq=-1` → `3/3`), `sn36.18:1.8` (`dq=+1` → `2/2`), `sn37.17–22` (`dq=+1` → đóng `”` sạch cả `6/6` bài).

---

## 3. Kế Hoạch Triển Khai Phiên Kế Tiếp (`phase4_16` — Phần 4/5 Tập 4 *Saḷāyatanavagga*)

- **Phạm vi `phase4_16` (theo `campaign_queue.json`):** **`sn37.27..sn42.12` (`59` bài kinh, `1.898` phân đoạn Bilara)**.
- **Tài nguyên Bilara cục bộ:** Đã xác minh đủ **`59/59`** tệp (`missing_bilara = []`).
- **Mốc xuất bản:** `publish_milestone = null` (sẽ xuất bản Tập 4 Thiên Sáu Xứ *Saḷāyatanavagga*, `SN 35`–`SN 44`, ở cuối `phase4_17`).
- **6 Tương ưng / 6 Phẩm trong `phase4_16` (đã khảo sát trước từ Bilara MS):**
  1. `sn37` (*Mātugāmasaṁyutta*): `3. Balavagga` (cuối: `sn37.27`–`sn37.34`)
  2. `sn38` (*Jambukhādakasaṁyutta*): `1. Jambukhādakavagga`
  3. `sn39` (*Sāmaṇḍakasaṁyutta*): `1. Sāmaṇḍakavagga`
  4. `sn40` (*Moggallānasaṁyutta*): `1. Moggallānavagga`
  5. `sn41` (*Cittasaṁyutta*): `1. Cittavagga`
  6. `sn42` (*Gāmaṇisaṁyutta*): `1. Gāmaṇivagga` (mở đầu đến `sn42.12`)
- **Các bước bắt buộc khi bắt đầu `phase4_16`:**
  1. Đọc `AUTO_RELAY_PROTOCOL.md`, `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`), `HANDOFF_PHASE4_16.md`, và mục `phase4_16` trong `campaign_queue.json`.
  2. Mở rộng `SN_SAMYUTTA_NAMES` (`sn38`–`sn42`) & `SN_VAGGA_NAMES` (`5` phẩm mới ngoài `3. Balavagga`), khai báo `_SN_PHASE4_16_SPECS` (`59` bài), chia lô nguyên tử `<= 190–200` đoạn với `phase="phase4_16"`, bổ sung quy tắc dấu phụ mới vào `audit_gate.py` (`SELF-MATCHES: 0`).
  3. Chạy `fetch_resources.py --phase phase4_16` và `prepare_batch.py --phase phase4_16` (kế thừa **`53.105` mệnh đề TM chuẩn**, khóa `3. Phẩm Lực`, `người nữ`, `thọ`/`cảm thọ`, `các hương`, `các xúc trần`, `.”`/`?”`, dấu khung ngoài ngoặc đóng, và đồng bộ `run_status.py --sync-tm` + tái tạo gói sau mỗi đợt; chạy `audit_gate.py` tuần tự ở phiên điều phối để tránh tranh chấp ghi `translation_state.json`).
  4. Chạy đủ 7 Chốt chặn (`T1 → check_compaction + Gate 1 + --blind-r1 → R1-BLIND B=0 → check_compaction → T2 → check_compaction + Gate 2 → run_status.py --sync-tm`).
  5. Kiểm chứng đọc ngược `59/59` bài (`1.898` đoạn), đồng bộ `0.2` & `vi_title_canon` (`TITLE_DIFFS = 0`), cập nhật `translation_state.json`.
  6. Ghi `HANDOFF_PHASE4_17.md` và chạy `auto_relay.py --handover --completed-phase phase4_16 --handoff-file HANDOFF_PHASE4_17.md`.

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (`phase4_16` — `sn37.27..sn42.12`)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\HANDOFF_PHASE4_16.md và 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) để thực thi Giai đoạn 4 — Tương Ưng Bộ Kinh (Saṁyuttanikāya), Tập 4 Thiên Sáu Xứ (Saḷāyatanavagga, SN 35–44), Phiên phase4_16 (sn37.27..sn42.12, 59 bài kinh, 1.898 phân đoạn Bilara — phần 4/5 Tập 4): mở rộng config.py (sn38–sn42 + 5 phẩm mới + lô nguyên tử <= 190–200 đoạn) và audit_gate.py (SELF-MATCHES: 0), chạy fetch_resources.py & prepare_batch.py --phase phase4_16 (kế thừa canonical_tm.json 53.105 mệnh đề, khóa đồng bộ '3. Phẩm Lực', 'người nữ', 'thọ'/'cảm thọ', 'các hương', 'các xúc trần', '.”'/'?”', dấu khung ngoài ngoặc đóng), thực thi đủ 7 Chốt chặn (T1–R1 mù B=0–T2 + 2 Cổng cơ học tuần tự + 0% nén ngữ cảnh), đồng bộ TM sau mỗi đợt, kiểm chứng đọc ngược 59/59 bài, rồi khóa sổ sang HANDOFF_PHASE4_17.md qua auto_relay.py --handover.
```
