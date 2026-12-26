# HỒ SƠ KHÓA SỔ PHA `phase5_18` (`AN 9.6–AN 9.113–432` — KẾT TRỌN *NAVAKANIPĀTA* & XUẤT BẢN TẬP 5 TĂNG CHI BỘ `AN 8–9`) — BÀN GIAO PHA `phase5_19` (`HANDOFF_PHASE5_19.md`)

- **Ngày khóa sổ Pha `phase5_18`:** `2026-12-25`
- **Phiên thực hiện `phase5_18`:** `conversation://584b3c38-95b1-4ef1-95ac-bb00bf31b8e1` (`0%` nén ngữ cảnh; trọn vẹn `14/14` lô + xuất bản trọn Tập 5 Tăng Chi Bộ `AN 8–9` trong một phiên điều phối liền mạch)
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Giai đoạn 5 — Pha `phase5_18` (`an9.6..an9.113-432`, `77` tệp kinh, `14` lô nguyên tử, `2.015` phân đoạn Bilara):** **HOÀN TẤT KIỂM ĐỊNH & XUẤT BẢN 100%** (`14/14` lô `PUBLISHED`, `42/42` Subagent `0%` nén ngữ cảnh, `14/14` gói `R1-BLIND` xác minh mù tuyệt đối `B=0`, `0` lỗi cứng Gate 1 & Gate 2, khớp khóa Bilara 1–1 tuyệt đối `2.015/2.015` đoạn, cân bằng ngoặc kép/đơn `diff=0/0` trên cả `77/77` tệp kinh, `0` ngoặc thẳng, `0` lỗi Hiến pháp/vệ sinh bản giao).
- **Mốc Xuất bản `PUBLISH_AN_8_9`:** **HOÀN TẤT 100%** — trọn bộ **Tập 5 Tăng Chi Bộ Kinh (`05_Chuong_8_9_Atthaka_Navaka_Nipata_AN8_9`)** gồm **`178/178` tệp kinh** (`AN 8.1..AN 9.113–432`, `21` phẩm, `46` lô nguyên tử, `138/138` Subagent `0%` nén ngữ cảnh, **`6.325` phân đoạn Bilara**) đạt `verify_publish.py --phase phase5_v5` **`0` lỗi**.

---

## 1. Bảng Khóa Sổ Chi Tiết Pha `phase5_18` (`an9_b03..an9_b16` — Đã Kiểm Chứng Đọc Ngược & Xuất Bản 100%)

| Lô | Phạm vi kinh & Phẩm | Số đoạn | Trạng thái | Subagent `0%` Compact / Mù | R1-BLIND (`H/M/L/I`) | T2 Phán quyết (`A/M/R`) | Chỉnh sửa | Chú thích ngữ văn | Gate 2 (Cứng/Mềm) | SHA-256 (12 ký tự) |
|---|---|---:|---|---|---|---|---:|---:|---|---|
| `an9_b03` | `an9.6..an9.10` (Kết trọn Phẩm 1 *Sambodhivagga*) | 147 | `PUBLISHED` | 3/3 PASS / B=0 | 20 (`2H/7M/8L/3I`) | 20 (`10A/4M/6R`) | 25 | 9 | `0 / 0` | `ca06ea74f513` |
| `an9_b04` | `an9.11..an9.13` (Phẩm 2 *Sīhanādavagga* 1/2) | 168 | `PUBLISHED` | 3/3 PASS / B=0 | 20 (`0H/3M/12L/5I`) | 20 (`9A/4M/7R`) | 43 | 9 | `0 / 0` | `d3a7fa568e35` |
| `an9_b05` | `an9.14..an9.20` (Kết trọn Phẩm 2 *Sīhanādavagga* 2/2) | 171 | `PUBLISHED` | 3/3 PASS / B=0 | 21 (`0H/2M/11L/8I`) | 21 (`13A/3M/5R`) | 31 | 9 | `0 / 4*` | `66d2f5d52c73` |
| `an9_b06` | `an9.21..an9.25` (Phẩm 3 *Sattāvāsavagga* 1/2) | 141 | `PUBLISHED` | 3/3 PASS / B=0 | 20 (`0H/1M/9L/10I`) | 20 (`6A/2M/12R`) | 27 | 9 | `0 / 0` | `21859ff5f66c` |
| `an9_b07` | `an9.26..an9.31` (Kết trọn Phẩm 3 *Sattāvāsavagga* 2/2) | 170 | `PUBLISHED` | 3/3 PASS / B=0 | 13 (`0H/2M/5L/6I`) | 13 (`6A/5M/2R`) | 42 | 9 | `0 / 0` | `f618179d162f` |
| `an9_b08` | `an9.32..an9.34` (Phẩm 4 *Mahāvagga* 1/5) | 148 | `PUBLISHED` | 3/3 PASS / B=0 | 12 (`0H/1M/8L/3I`) | 12 (`7A/2M/3R`) | 62 | 9 | `0 / 0` | `7a4c8714b065` |
| `an9_b09` | `an9.35..an9.36` (Phẩm 4 *Mahāvagga* 2/5) | 181 | `PUBLISHED` | 3/3 PASS / B=0 | 15 (`0H/4M/9L/2I`) | 15 (`12A/3M/0R`) | 53 | 9 | `0 / 0` | `a8e15054a426` |
| `an9_b10` | `an9.37..an9.38` (Phẩm 4 *Mahāvagga* 3/5) | 110 | `PUBLISHED` | 3/3 PASS / B=0 | 13 (`1H/0M/6L/6I`) | 13 (`11A/1M/1R`) | 15 | 9 | `0 / 0` | `dc8ca1b43aef` |
| `an9_b11` | `an9.39..an9.40` (Phẩm 4 *Mahāvagga* 4/5) | 100 | `PUBLISHED` | 3/3 PASS / B=0 | 33 (`2H/13M/15L/3I`) | 33 (`29A/1M/3R`) | 26 | 9 | `0 / 0` | `4d41ca6d0d75` |
| `an9_b12` | `an9.41` (Kết trọn Phẩm 4 *Mahāvagga* 5/5) | 177 | `PUBLISHED` | 3/3 PASS / B=0 | 16 (`0H/5M/7L/4I`) | 16 (`11A/2M/3R`) | 117 | 10 | `0 / 3*` | `5bc26d992298` |
| `an9_b13` | `an9.42..an9.51` (Trọn Phẩm 5 *Sāmaññavagga*) | 159 | `PUBLISHED` | 3/3 PASS / B=0 | 13 (`1H/1M/3L/8I`) | 13 (`5A/1M/7R`) | 17 | 10 | `0 / 0` | `6612cb69aa00` |
| `an9_b14` | `an9.52..an9.62` (Trọn Phẩm 6 *Khemavagga*) | 78 | `PUBLISHED` | 3/3 PASS / B=0 | 12 (`1H/0M/8L/3I`) | 12 (`7A/2M/3R`) | 18 | 9 | `0 / 0` | `a3227a3a0f93` |
| `an9_b15` | `an9.63..an9.72` (Trọn Phẩm 7 *Satipaṭṭhānavagga*) | 133 | `PUBLISHED` | 3/3 PASS / B=0 | 18 (`0H/5M/10L/3I`) | 18 (`9A/4M/5R`) | 13 | 9 | `0 / 0` | `8a3062c4aac8` |
| `an9_b16` | `an9.73..an9.113-432` (Trọn Phẩm 8–10, kết trọn *Navakanipāta*) | 132 | `PUBLISHED` | 3/3 PASS / B=0 | 18 (`0H/4M/7L/7I`) | 18 (`10A/1M/7R`) | 10 | 10 | `0 / 0` | `c4abd595467b` |
| **TỔNG `phase5_18`** | **`an9.6..an9.113-432` (`77` tệp kinh, kết trọn `AN 9`)** | **2.015** | **14/14 `PUBLISHED`** | **42/42 PASS / B=0** | **244** (`7H/48M/118L/71I`) | **244** (`145A/35M/64R`) | **499** | **129** | **`0 / 7*`** | — |

- `*` Cả `7` cảnh báo mềm (`NEGATION_REVIEW`) đều là dương tính giả hợp lệ của đại từ sở hữu/nhân xưng **`no`** (“chúng con / của chúng con”) và đã được giải tỏa đầy đủ trong `audit_logs/`: `an9_b05` (`an9.19:1.2, 2.2, 3.2, 4.2`) và `an9_b12` (`an9.41:3.2, 4.3, 6.2`).
- **Hậu kiểm đọc ngược toàn bài `an9.6..an9.113-432`:** `TOTAL_UNIQUE_SEGS=2.015/2.015`, `KD=[]`, `EMPTY=[]`, `BAD_Q=[]` (`diff=0/0` trên cả `77/77` tệp kinh), `SQ=[]`, `BAD_CHAR=[]`, `AI_HITS=[]`, `TITLE_PARENS=[]`, `TITLE_DRIFT=[]`.
- **Thành phẩm Xuất bản Tập 5 (`05_Chuong_8_9_Atthaka_Navaka_Nipata_AN8_9`):**
  - `AN_Tap5_Chuong_8_9_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx` (`13.007` đoạn đã xác minh đọc lại).
  - `AN_Tap5_Chuong_8_9_Tron_Bo_Ban_Doc_Tinh_Gon.docx` (`6.682` đoạn đã xác minh đọc lại).
  - `178` `Bilara_JSON/`, `178` `HTML_Song_Ngu/`, `356` `Word_DOCX/` lẻ, `356` `Markdown_AI/` lẻ, `00_MUC_LUC_AN_TAP5_CHUONG_8_9.md/.html`, `BAO_CAO_KIEM_DINH_AN_TAP5.md`.
  - Mục lục Tổng hợp Giai đoạn 5 đã cập nhật **AN Tập 1–5 (`AN 1–AN 9`)**: **`1.161` tệp kinh**, **`34.208` phân đoạn**, **`2.347` liên kết tương đối xác minh 100%**.
- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`78.980` mệnh đề chuẩn** (tăng **`+1.031`** mệnh đề mới so với mốc `77.949` cuối `phase5_17`: `+443` Đợt 1 + `+403` Đợt 2 + `+185` Đợt 3).
- **Hạ tầng đã cập nhật:**
  - `config.py`: đủ `AN_VAGGA_NAMES` cho `an9` (Phẩm 2–10), `_AN_PHASE5_18_SPECS` (`77` tệp, gồm hiệu đính `an9.62` = *Kinh Không Có Khả Năng*), `14` lô `an9_b03..an9_b16`, `AN_V5_UIDS` (`178`), `AN_V5_BATCH_IDS` (`46`).
  - `audit_gate.py`: `NUMBER_RULES = 318` (đã vá lookbehind `(?<!mười\s)\bsáu\s+khuỷu` cho `an9.26:6.1`), `PROPER_NOUN_DIACRITICS = 1.780` (`0` self-hit).
  - `publish_sutta.py` & `verify_publish.py`: hỗ trợ đầy đủ `phase5_v5` / `an_v5` (`PUBLISH_AN_V5_DIR`, `generate_phase5_v5_report`, Tập 5 trong `generate_gd5_master_index`).
- **Tổng tích lũy toàn dự án đến cuối `phase5_18`:** **`943/943` lô `PUBLISHED`** | **`3.466/3.466` tệp kinh `PUBLISHED`** (`0` lô tồn đọng!).

---

## 2. Các Hiệu Đính Ngữ Văn Trọng Yếu & Chuẩn Khóa Đã Chốt (`phase5_19` Kế Thừa)

- **Chuẩn tiêu đề khóa cứng `AN 9` (áp dụng tương tự cho `AN 10`):** `:0.1 = "Tăng Chi Bộ 10"` (không chèn số bài vào `:0.1`), `:0.2` theo phẩm, `:0.3` thuần Việt khớp `config.py` (không ngoặc đơn).
- **Phẩm 1–3 `AN 9` (`an9_b03..an9_b07`):**
  - `an9_b03` (`an9.6–10`): tôn trọng cấu trúc MS `ekamidāhaṁ ... bhagavā ... viharāmi` (`an9.7–9.8:2.1`), `chandāgatiṁ` → *ưa thích* (tách `taṇhā`), `saṅkhāpi` → *dẫu đã cân nhắc*, đủ 9 việc bất khả (`abhabbo nava ṭhānāni`), *bậc Chuyển tánh (`gotrabhū`)*, đủ *uddāna* Phẩm 1.
  - `an9_b04`–`b05` (`an9.11–20`): dấu phụ `Koṭṭhika`/`Mahākoṭṭhika`, đủ `9/9` hạng hữu dư y (`an9.12`, *sattakkhattuparamo* = tối đa bảy lần), `abhedanamukhāni` (*chín miệng không bị cắt rạch*, `an9.15`), đại từ `no` (`an9.19`), số học `an9.20:4.3` (**`tám mươi tư ngàn`** & **`tám trăm bốn mươi tỷ tấm vải`** cho `caturāsīti vatthakoṭisahassāni`), đủ *uddāna* Phẩm 2.
  - `an9_b06`–`b07` (`an9.21–31`): `an9.21:1.3` (`apariggahā` = *không sở hữu*), `subhakiṇhā` (*cõi Biến Tịnh*, sửa nhầm *Tịnh Cư thiên* ở `an9.24`), `9` chúng sinh cư (`an9.24`), `soḷasakukkuko` = **`mười sáu khuỷu tay`** (`an9.26:6.1`), `suparicitaṁ` (`an9.26`), `oán hận` (`an9.29–30`), đủ *uddāna* Phẩm 3.
- **Phẩm 4 `AN 9` (`an9_b08..an9_b12`):**
  - `an9_b08`–`b09` (`an9.32–36`): `nirodhetvā nirodhetvā` → *liên tục đoạn diệt* (`an9.33`), `an9.34` (`Xá-lợi-phất` — `Udāyī`, `ābādho`), `idhekacco bhikkhu` số ít (`an9.35`), công thức `dhammarāga`/`dhammanandi` (`an9.36`).
  - `an9_b10`–`b12` (`an9.37–41`): tôn trọng dị bản MS `Jaṭilavāsikā` (`an9.37`) và `anantaṁ lokaṁ` (`an9.38:2.8`, chú thích mâu thuẫn `2.9`), sửa lỗi nặng **`H`** `antamakāsi māraṁ` → **`đã chấm dứt Ma vương`** (`an9.39:7.2, 8.5` — sửa nhầm *làm mù mắt*), khôi phục ngoặc lồng 3 tầng `an9.41:6.2–6.4`, làm rõ chủ thể `so ca me abahulīkato` (27 đoạn) và đủ *uddāna* Phẩm 4.
- **Phẩm 5–10 `AN 9` (`an9_b13..an9_b16` — Kết trọn *Navakanipāta*):**
  - `an9_b13`–`b14` (`an9.42–62`): `an9.42:2.1–2.2` (*bậc đại trí đã tìm ra*, ghi chú dị bản `avidvā`/`avindi`), đồng bộ `theo nghĩa tương đối` ↔ `theo nghĩa tuyệt đối` (`pariyāyena`/`nippariyāyena`), **sửa ngược nhan đề `an9.62:0.3` (`Abhabbasutta`) → *Kinh Không Có Khả Năng*** (giữ `bhabbena` ở `3.4`).
  - `an9_b15`–`b16` (`an9.63–113–432`): đồng bộ `sikkhādubbalya` = *sự yếu kém trong học tập* (`an9.63`) và `cetasovinibandhā` = *tâm triền phược* (`an9.72/82/92`), dịch trực tiếp `an9.113-432` (không có tệp HTMC) đủ 16 phiền não + 10 mục đích + 2 dòng kết trọn `Rāgapeyyālaṁ niṭṭhitaṁ.` / `Navakanipātapāḷi niṭṭhitā.`.

---

## 3. Kế Hoạch Triển Khai Pha `phase5_19` (`AN 10.1–AN 10.60` — Mở Đầu Chương 10–11 *Dasaka–Ekādasaka Nipāta*)

- **Phạm vi từ `campaign_queue.json`:** `an10.1..an10.60` (**`60` tệp kinh**, **`2.141` phân đoạn Bilara** — phần 1 của Chương 10–11 *Dasaka–Ekādasaka Nipāta*; `publish_milestone = null`).
- **Các bước đầu pha `phase5_19`:**
  1. Khảo sát ranh giới kinh/phẩm sạch của `an10.1..an10.60` và khai báo `AN_NIPATA_NAMES["an10"]`, `AN_VAGGA_NAMES` tương ứng, `PUBLISH_AN_V6_DIR` (`06_Chuong_10_11_Dasaka_Ekadasaka_Nipata_AN10_11`), `_AN_PHASE5_19_SPECS` (`60` tệp), và các lô nguyên tử `<= 190–200` đoạn (`an10_b01..`) với `phase = "phase5_19"` trong `config.py`.
  2. Bổ sung quy tắc số học & dấu phụ Pāli MS đặc thù `an10.1..an10.60` (10 Pháp, *Kinh Girimānanda* `an10.60`, *Kinh Kokālika*, *Kinh Mahāpañhā* `an10.27–28`...) vào `audit_gate.py`.
  3. Chạy `fetch_resources.py --phase phase5_19` và `prepare_batch.py --phase phase5_19` (thừa kế **`78.980`** mệnh đề `canonical_tm.json`).
  4. Thực thi đủ 7 Chốt chặn (`T1 → check_compaction + Gate 1 + --blind-r1 → R1-BLIND → check_compaction + B=0 → T2 → check_compaction + Gate 2`), đồng bộ TM sau mỗi đợt; **nếu tiến gần `170k–190k` tokens thì tách giữa pha (`--mid-phase-handoff`)**.
  5. Khi `100%` lô `phase5_19` đạt `AUDITED`: kiểm chứng đọc ngược toàn bộ `60` tệp kinh, cập nhật `translation_state.json`, ghi `HANDOFF_PHASE5_20.md` rồi chạy `auto_relay.py --handover --completed-phase phase5_19 --handoff-file HANDOFF_PHASE5_20.md`.

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (Bắt Đầu Pha `phase5_19`)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\AUTO_RELAY_PROTOCOL.md, 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) và HANDOFF_PHASE5_19.md để triển khai pha phase5_19 (Tăng Chi Bộ Chương 10–11, an10.1..an10.60 — 60 tệp kinh, 2.141 phân đoạn Bilara): khảo sát ranh giới kinh/phẩm sạch và khai báo AN_NIPATA_NAMES["an10"], AN_VAGGA_NAMES, PUBLISH_AN_V6_DIR và các lô nguyên tử <= 190–200 đoạn trong config.py (chuẩn tiêu đề AN 10 :0.1 = "Tăng Chi Bộ 10"), bổ sung quy tắc số học/dấu phụ đặc thù vào audit_gate.py, chạy fetch_resources.py & prepare_batch.py (thừa kế 78.980 mệnh đề canonical_tm.json), thực thi đủ 7 Chốt chặn (T1–R1 mù tuyệt đối–T2 + Gate 1/2 + 0% nén ngữ cảnh), đồng bộ TM sau mỗi đợt, kiểm chứng đọc ngược toàn bộ 60 tệp kinh, ghi HANDOFF_PHASE5_20.md rồi chạy auto_relay.py --handover --completed-phase phase5_19 --handoff-file HANDOFF_PHASE5_20.md.
```
