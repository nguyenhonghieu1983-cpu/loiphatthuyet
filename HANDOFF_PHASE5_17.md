# HỒ SƠ KHÓA SỔ PHA `phase5_16` (`AN 8.1–8.44` — TRỌN `5` PHẨM ĐẦU *AṬṬHAKANIPĀTA*) — BÀN GIAO PHA `phase5_17` (`HANDOFF_PHASE5_17.md`)

- **Ngày khóa sổ Pha `phase5_16`:** `2026-12-23`
- **Các phiên thực hiện `phase5_16`:**
  - Phần 1/2 (`an8_b01..an8_b08`, `1.121` đoạn): `conversation://f0eac7f2-5e32-4467-9dea-66e6eb4efbe3` (dừng chủ động `170.815` tokens, `0%` nén ngữ cảnh)
  - Phần 2/2 (`an8_b09..an8_b16`, `1.023` đoạn): `conversation://ea959fce-fcd4-4475-877a-e87451b4828d` (`~75k` tokens ước tính, `0%` nén ngữ cảnh)
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Giai đoạn 5 — Pha `phase5_16` (`an8.1..an8.44`, `44` tệp kinh, `16` lô nguyên tử thuần phẩm, `2.144` phân đoạn Bilara):** **HOÀN TẤT KIỂM ĐỊNH 100%** (`16/16` lô `AUDITED`, `48/48` Subagent `0%` nén ngữ cảnh, `16/16` gói `R1-BLIND` xác minh mù tuyệt đối, `0` lỗi cứng Gate 1 & Gate 2, khớp khóa Bilara 1–1 tuyệt đối `2.144/2.144` đoạn, cân bằng ngoặc kép/đơn `diff=0/0` trên cả `44` bài `an8.1..an8.44`, `0` ngoặc thẳng, `0` lỗi Hiến pháp/vệ sinh bản giao, `44/44` bài `an8.1..an8.44` đã cập nhật `status = "AUDITED"` trong `translation_state.json`).

---

## 1. Bảng Khóa Sổ Chi Tiết Pha `phase5_16` (`an8_b01..an8_b16` — Đã Kiểm Chứng Đọc Ngược 100%)

| Lô | Phạm vi kinh & Phẩm | Số đoạn | Trạng thái | Subagent `0%` Compact / Mù | R1-BLIND (`H/M/L/I`) | T2 Phán quyết (`A/M/R`) | Chỉnh sửa | Chú thích ngữ văn | Gate 2 (Cứng/Mềm) | SHA-256 (12 ký tự) |
|---|---|---:|---|---|---|---|---:|---:|---|---|
| `an8_b01` | `an8.1..an8.5` (Phẩm 1 *Mettāvagga* 1/4) | 142 | `AUDITED` | 3/3 PASS / B=0 | 29 (`0H/7M/16L/6I`) | 29 (`11A/11M/7R`) | 25 | 9 | `0 / 0` | `fc91eec487fc` |
| `an8_b02` | `an8.6..an8.7` (Phẩm 1 *Mettāvagga* 2/4) | 133 | `AUDITED` | 3/3 PASS / B=0 | 22 (`0H/6M/10L/6I`) | 22 (`12A/6M/4R`) | 39 | 9 | `0 / 1*` | `eb69cfb74e05` |
| `an8_b03` | `an8.8..an8.9` (Phẩm 1 *Mettāvagga* 3/4) | 151 | `AUDITED` | 3/3 PASS / B=0 | 17 (`1H/2M/11L/3I`) | 17 (`11A/4M/2R`) | 21 | 9 | `0 / 0` | `354e52107be8` |
| `an8_b04` | `an8.10` (Kết trọn Phẩm 1 *Mettāvagga* 4/4) | 86 | `AUDITED` | 3/3 PASS / B=0 | 22 (`0H/4M/11L/7I`) | 22 (`11A/10M/1R`) | 36 | 9 | `0 / 0` | `3989f0edf591` |
| `an8_b05` | `an8.11` (Phẩm 2 *Mahāvagga* 1/4) | 102 | `AUDITED` | 3/3 PASS / B=0 | 46 (`3H/1M/24L/18I`) | 46 (`23A/15M/8R`) | 41 | 9 | `0 / 0` | `e34846237fa2` |
| `an8_b06` | `an8.12` (Phẩm 2 *Mahāvagga* 2/4) | 152 | `AUDITED` | 3/3 PASS / B=0 | 24 (`3H/1M/10L/10I`) | 24 (`14A/6M/4R`) | 62 | 10 | `0 / 0` | `79455481ba03` |
| `an8_b07` | `an8.13..an8.16` (Phẩm 2 *Mahāvagga* 3/4) | 175 | `AUDITED` | 3/3 PASS / B=0 | 26 (`0H/3M/10L/13I`) | 26 (`16A/9M/1R`) | 40 | 9 | `0 / 0` | `ee7dc650b16a` |
| `an8_b08` | `an8.17..an8.20` (Kết trọn Phẩm 2 *Mahāvagga* 4/4) | 180 | `AUDITED` | 3/3 PASS / B=0 | 24 (`0H/8M/9L/7I`) | 24 (`15A/1M/8R`) | 24 | 10 | `0 / 0` | `a09bb178fdc9` |
| `an8_b09` | `an8.21..an8.22` (Phẩm 3 *Gahapativagga* 1/4) | 147 | `AUDITED` | 3/3 PASS / B=0 | 37 (`0H/4M/19L/14I`) | 37 (`24A/7M/6R`) | 36 | 10 | `0 / 0` | `cb4e7aa4e66a` |
| `an8_b10` | `an8.23..an8.26` (Phẩm 3 *Gahapativagga* 2/4) | 151 | `AUDITED` | 3/3 PASS / B=0 | 24 (`0H/6M/14L/4I`) | 24 (`12A/5M/7R`) | 39 | 10 | `0 / 0` | `842aab9364ed` |
| `an8_b11` | `an8.27..an8.29` (Phẩm 3 *Gahapativagga* 3/4) | 112 | `AUDITED` | 3/3 PASS / B=0 | 27 (`0H/5M/13L/9I`) | 27 (`20A/3M/4R`) | 34 | 10 | `0 / 0` | `7be2c11eb904` |
| `an8_b12` | `an8.30` (Kết trọn Phẩm 3 *Gahapativagga* 4/4) | 119 | `AUDITED` | 3/3 PASS / B=0 | 21 (`0H/3M/11L/7I`) | 21 (`11A/7M/3R`) | 27 | 9 | `0 / 0` | `22548dd62406` |
| `an8_b13` | `an8.31..an8.35` (Phẩm 4 *Dānavagga* 1/2) | 134 | `AUDITED` | 3/3 PASS / B=0 | 18 (`0H/3M/12L/3I`) | 18 (`8A/6M/4R`) | 17 | 10 | `0 / 0` | `b48532b1341c` |
| `an8_b14` | `an8.36..an8.40` (Kết trọn Phẩm 4 *Dānavagga* 2/2) | 142 | `AUDITED` | 3/3 PASS / B=0 | 19 (`0H/2M/9L/8I`) | 19 (`11A/5M/3R`) | 46 | 10 | `0 / 0` | `4a75147d4195` |
| `an8_b15` | `an8.41..an8.42` (Phẩm 5 *Uposathavagga* 1/2) | 132 | `AUDITED` | 3/3 PASS / B=0 | 18 (`0H/4M/9L/5I`) | 18 (`9A/4M/5R`) | 35 | 10 | `0 / 0` | `dc5ec72403c1` |
| `an8_b16` | `an8.43..an8.44` (Phẩm 5 *Uposathavagga* 2/2) | 86 | `AUDITED` | 3/3 PASS / B=0 | 13 (`0H/0M/7L/6I`) | 13 (`3A/1M/9R`) | 11 | 9 | `0 / 0` | `bea4334bf5aa` |
| **TỔNG `phase5_16`** | **`an8.1..an8.44` (`44` tệp kinh, `5` phẩm)** | **2.144** | **16/16 `AUDITED`** | **48/48 PASS / B=0** | **387** (`7H/59M/195L/126I`) | **387** (`211A/100M/76R`) | **533** | **152** | **`0 / 1*`** | — |

- `*` Cảnh báo mềm duy nhất: `an8_b02` (`an8.6:2.4`, `NEGATION_REVIEW`) — từ `no` trong `Bhagavaṁmūlakā no, bhante, dhammā` là đại từ sở hữu số nhiều (“của chúng con”), dương tính giả hợp lệ đã ghi nhận trong `audit_logs/an8_b02_audit_log.json`.
- **Hậu kiểm đọc ngược toàn bài `an8.1..an8.44`:** `KD=[]`, `EMPTY=[]`, `BAD_Q=[]` (`diff=0/0` trên cả `44/44` tệp), `SQ=[]`, `STRICT_AI_CLICHE_HITS=[]`, `TITLE_PARENS=[]`, `TITLE_DRIFT=[]`, `TOTAL_UNIQUE_SEGS=2.144/2.144`. *(Lưu ý: `an8.10:5.2` có cụm “quét chúng ra xa hơn nữa” dịch trực nghĩa `bhiyyoso mattāya`, không phải từ nối mở câu văn máy sinh.)*
- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`76.859` mệnh đề chuẩn** (tăng **`+1.231`** mệnh đề mới so với mốc `75.628` cuối `phase5_15`: `+256` Đợt 1 + `+397` Đợt 2 + `+334` Đợt 3 + `+221` Đợt 4a + `+23` Đợt 4b).
- **Hạ tầng đã cập nhật & giữ nguyên sẵn sàng:**
  - `config.py`: `PUBLISH_AN_V5_DIR`, `AN_NIPATA_NAMES["an8"]`, `5` vagga đầu `an8`, `_AN_PHASE5_16_SPECS` (`44` tệp `an8.1..an8.44`), `16` lô nguyên tử thuần phẩm `an8_b01..an8_b16`.
  - `audit_gate.py`: `NUMBER_RULES = 306`, `PROPER_NOUN_DIACRITICS = 1.750` (`0` self-hit), đã tách `Verañja` (nhân danh) khỏi `Verañjā` (địa danh).
  - `translation_state.json`: `44/44` bài `an8.1..an8.44` đã chuyển sang `AUDITED`.
- **Tổng tích lũy toàn dự án đến cuối `phase5_16`:** **`913` lô** (`897` `PUBLISHED` + `16` `AUDITED`) | **`3.332` tệp kinh** (`3.288` `PUBLISHED` + `44` `AUDITED`).

---

## 2. Các Hiệu Đính Ngữ Văn Trọng Yếu & Khóa Đồng Bộ Liên Kinh (Pha `phase5_17` Bắt Buộc Kế Thừa)

### A. Chuẩn Tiêu Đề & Thuật Ngữ Chung `AN 8`
- **Chuẩn tiêu đề khóa cứng:** `:0.1 = "Tăng Chi Bộ 8"`, `:0.2 = "1. Phẩm Từ" / "2. Phẩm Lớn" / "3. Phẩm Gia Chủ" / "4. Phẩm Bố Thí" / "5. Phẩm Trai Giới"`, `:0.3` khớp `config.py` (không chèn số bài vào `:0.1`, không thêm ngoặc đơn vào `:0.3`).
- **Phẩm 1–2 (`an8.1–8.20`, tóm tắt):** `an8.8:0.3` = `Kinh Uttara Về Sự Suy Đọa`; `an8.11:0.3` = `Kinh Verañja`; `an8.13:0.3` = `Kinh Con Ngựa Thuần Chủng`; đính chính lỗi đảo cách `satthiṁ/rathīsāya` (`an8.14:4.1, 12.4`), `jegucchī` chủ động, đồng bộ `31/31` `X-āya dhammaṁ deseti`, `yāva … na`, `tālāvatthukatā`, *uddāna* đủ `10` kinh Phẩm 1 và `10` kinh Phẩm 2.

### B. Phẩm 3 *Gahapativagga* (`an8.21–8.30`, `529` đoạn)
- **`an8_b09` (`an8.21–8.22`):** Sửa đảo chủ–khách `maṁ… purisassa dehi` và `oṇojesiṁ` (“rót nước trao tặng”, `an8.21:5.7–5.8`); chuẩn hóa `komāriyo pajāpatiyo` / `komāriṁ` → “cưới từ thuở thiếu nữ” (`5.1`, `5.9` cả hai kinh); `imeheva` (`13.2`) → “này”; chỉnh đại từ cư sĩ thưa Tỷ-kheo (`tôi`, `an8.22:3.4`).
- **`an8_b10` (`an8.23–8.26`):** Sửa số `aṭṭhamena` → “thứ tám” (`an8.23:7.4`), “bậc Thiện Thệ”, bổ sung `majjapamādaṭṭhānā` (`an8.25:2.2`), khôi phục đủ `26` khóa `an8.26`; xác chứng **`an8.24:1.15`** `no` là tiểu từ phủ định `na + u` (“Người ta không nghĩ rằng lời của người nghèo đáng lắng nghe như vậy.”); đổi “dòng họ Sakka” → “dòng họ Thích-ca” (`an8.25:1.2`); hệ thống hóa `kittāvatā…yato…ettāvatā`, phân biệt `cāga` (“lòng xả thí”) với `dāna` (“bố thí”) và giữ `người cư sĩ` cho `upāsaka`.
- **`an8_b11` (`an8.27–8.29`):** Khôi phục đúng `8` sức mạnh (`an8.28:6.2`) và trọn vẹn mục `8` phi thời (`an8.29:7.3–8.3`); tái lập nhịp thất ngôn `7–7–7–7` cho 2 khổ kết `an8.29:19.1–20.4` (khử mơ hồ `māradheyyaparānuge` → “Vốn bám theo cảnh giới Ma vương;”); `an8.29:14.1` thêm `?`, `15.2` → “Sự chắc chắn diệu pháp,”; đồng bộ `paṭijānāti` → “tuyên bố” và vị trí dấu chấm sau ngoặc đơn tại `an8.28:7.2`; giữ mạch ngoặc kép `an8.29:10.5..20.4`.
- **`an8_b12` (`an8.30`):** Sửa đảo phủ định `16.4` (“không ưa hội chúng”), `11.1` (gối đỏ ở hai đầu), `21.3` (`vimuccati`), `gahapatiputtassa` → “con của người gia chủ” và `khāyissati` → “sẽ được ông cảm nhận như vậy” (`8.1–12.2`); chuẩn hóa **`Susumāragira`** (khớp `9/9` lô đã khóa & `2/3` vị trí MS); `Migadāya` = Vườn Nai; *uddāna* đủ `10/10` kinh Phẩm 3.

### C. Phẩm 4 *Dānavagga* (`an8.31–8.40`, `276` đoạn)
- **`an8_b13` (`an8.31–8.35`):** Hiệu đính `āsajja` (“xúc phạm rồi bố thí”), `sappurisānuyātā` (“noi theo”), `diviyaṁ` (“đường chư Thiên”), `kusalañca dānaṁ` (`an8.32:1.1` → “bố thí lành”), `imāhaṁ dānaṁ datvā` (`an8.33:1.3` → “sau khi bố thí vật này”); làm rõ `4` chu kỳ *peyyāla* tại `an8.35:3.4–3.8` (`(lược như trên)` ngoài ngoặc trích, `5` ngoặc đơn cong cân bằng) và xóa mảnh dán nhầm bản cũ tại `an8.35:3.13/4.9`.
- **`an8_b14` (`an8.36–8.40`):** Sửa lỗi gán nhầm Tam thập Tam thiên/Sakka vào cõi Tứ Thiên Vương (`an8.36`), chuẩn hóa dấu `Suyāma`/`Santusita`/`Vasavattī`; đổi `yajitvā` (`an8.37:4.1`) → “cúng dường”; nối câu vắt dòng `an8.38:3.4–4.1`; sửa `Biến pháp` (`an8.38:5.2`), `anādeyyavācā` (`an8.40:7.2`), `bhāvito` → “được phát triển” (`an8.40:1.1–8.1`); *uddāna* `an8.40:9.0–9.4` đủ `10/10` kinh Phẩm 4 (`an8.31–40`).

### D. Phẩm 5 *Uposathavagga* (`an8.41–8.44`, `218` đoạn)
- **`an8_b15` (`an8.41–8.42`):** Đồng bộ **`uposatha`** = **`Trai Giới`** (tiêu đề `:0.2/:0.3`) và **`lễ Bố-tát`** (thân kinh & kệ, `26` lượt + `20` lượt ở `an8.43`); sửa lỗi HTMC tuổi thọ cõi Tứ Thiên Vương (`50` → **`500`** năm chư Thiên, khớp toán học cả `6` cõi, giữ trực nghĩa **`mười sáu trăm năm`** cho `soḷasa vassasatāni` tại `an8.42:9.1` & `an8.43:9.1`); khôi phục đủ **`16` đại quốc** (`Kāsī`, `Vajjī`, `Cetī`, `Avantī`, `Malla`, `Vaṅga`, `Assaka`, `Kamboja`...); tách “xem” khỏi múa/hát/nhạc + `dầu thoa` (`an8.41:8.1–8.2`); bám MS `ratta` → “sắc đỏ” (`an8.42:3.2`, ghi chú dị bản `satta`); `dukkhantagunā` (`an8.42:11.4`) → “đạt đến chỗ chấm dứt khổ đau”; sửa `Bồ-tát` → “Bố-tát” (`an8.42:15.2`).
- **`an8_b16` (`an8.43–8.44`):** Kế thừa `57/86` (`66,3%`) TM từ `an8_b15` → R1 chỉ còn **`0H/0M/7L/6I`**; đồng bộ tuyệt đối `lễ Bố-tát`, `sắc đỏ`, `16` đại quốc, `mười sáu trăm năm`; chuẩn hóa dấu chấm trong ngoặc đơn cong đóng (`.’`), `peyyāla` (`lược`, `cho đến trước dòng kệ cuối`), `tāragaṇā` (`an8.43:11.3` → “các vì sao”), và **`mahāsālā`** (`an8.44:3.4` → “những cây sa-la lớn”, tránh bẫy từ điển) kèm bảo toàn nguyên dấu khuyết `(…)` của MS.

---

## 3. Kế Hoạch Triển Khai Pha `phase5_17` (`AN 8.45–AN 9.5` — Phần 2/3 Chương 8–9)

- **Phạm vi từ `campaign_queue.json`:** `an8.45..an9.5` (`57` tệp kinh, `2.166` phân đoạn Bilara — kết thúc phần còn lại của `AN 8` *Aṭṭhakanipāta* từ phần sau Phẩm 5 *Uposathavagga* `an8.45–8.50` qua Phẩm 6–11 *Gotamī/Bhūmicāla/Yamaka/Sati/Sāmañña/Rāgapeyyāla*, rồi mở đầu `AN 9` *Navakanipāta* `an9.1–9.5`).
- **Hạ tầng cần cập nhật ở đầu `phase5_17`:**
  1. Khảo sát ranh giới kinh/phẩm sạch và khai báo `_AN_PHASE5_17_SPECS` + các lô nguyên tử `<= 190–200` đoạn với `phase = "phase5_17"` trong `config.py` (thêm `AN_NIPATA_NAMES["an9"]` & `AN_VAGGA_NAMES` còn lại của `an8` và Phẩm 1 `an9`).
  2. Bổ sung quy tắc số học (đặc biệt `AN 9` 9 pháp) và dấu phụ Pāli MS đặc thù `an8.45–an9.5` vào `audit_gate.py` (chú ý *Gotamīvagga* `Mahāpajāpatī`, `an8.51` bát kỉnh pháp, `an8.63–70`...).
  3. Chạy `fetch_resources.py --phase phase5_17` và `prepare_batch.py --phase phase5_17` để thừa kế `76.859` mệnh đề `canonical_tm.json` (nhớ đồng bộ TM sau `an8.45–46` nếu trùng `an8.41–44`!).
  4. Thực thi đủ 7 Chốt chặn (`T1 → check_compaction + Gate 1 + --blind-r1 → R1-BLIND → check_compaction + whitelist → T2 → check_compaction + Gate 2`), đồng bộ TM sau mỗi đợt; **chưa đến mốc xuất bản** ở `phase5_17` (chỉ chốt `AUDITED`, kiểm chứng toàn bài, rồi bàn giao sang `HANDOFF_PHASE5_18.md`).

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (Bắt Đầu Pha `phase5_17`)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\AUTO_RELAY_PROTOCOL.md, 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) và HANDOFF_PHASE5_17.md để triển khai pha phase5_17 (Tăng Chi Bộ Chương 8–9, an8.45..an9.5 — 57 tệp kinh, 2.166 phân đoạn Bilara, danh sách UID trong campaign_queue.json): khảo sát ranh giới kinh/phẩm sạch và khai báo các lô nguyên tử <= 190–200 đoạn trong config.py (kế thừa chuẩn tiêu đề AN 8 :0.1 = "Tăng Chi Bộ 8" và khai báo AN 9), bổ sung quy tắc số học/dấu phụ đặc thù vào audit_gate.py, chạy fetch_resources.py & prepare_batch.py cho phase5_17 (thừa kế 76.859 mệnh đề canonical_tm.json, đồng bộ sát lễ Bố-tát/16 đại quốc/mười sáu trăm năm nếu lặp lại), thực thi đủ 7 Chốt chặn (T1–R1 mù tuyệt đối–T2 + Gate 1/2 + 0% nén ngữ cảnh), đồng bộ TM sau mỗi đợt, kiểm chứng đọc ngược toàn bộ 57 tệp kinh an8.45..an9.5 (cập nhật AUDITED), ghi HANDOFF_PHASE5_18.md rồi chạy auto_relay.py --handover --completed-phase phase5_17 --handoff-file HANDOFF_PHASE5_18.md.
```
