# HỒ SƠ KHÓA SỔ PHIÊN 2E (HOÀN TẤT `DN 20`–`DN 23` & XUẤT BẢN TRỌN PHẨM 2 PHẨM LỚN *MAHĀVAGGA* `DN 14`–`DN 23`) — BÀN GIAO PHIÊN 2F (`HANDOFF_PHASE2F.md`)

- **Ngày khóa sổ Phiên 2E:** `2026-12-21`
- **Phiên thực hiện Phiên 2E:** `conversation://2c61dceb-8984-429a-9dbe-fa43d0875cd6`
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Phiên 2E (`DN 20`–`DN 23`, `12` lô, `2.021` phân đoạn) & Trọn Phẩm 2 Phẩm Lớn (`DN 14`–`DN 23`, `38` lô, `6.115` phân đoạn):** **HOÀN TẤT KIỂM ĐỊNH & XUẤT BẢN 100%** (`12/12` lô Phiên 2E & `38/38` lô Phẩm 2 `PUBLISHED`, `36/36` Subagent Phiên 2E & `114/114` Subagent Phẩm 2 `0%` nén ngữ cảnh, `0` lỗi cứng Gate 1 & Gate 2, khớp khóa Bilara 1–1 tuyệt đối `2.021/2.021` đoạn Phiên 2E & `6.115/6.115` đoạn trọn Phẩm 2, cân bằng ngoặc kép/đơn `0/0` trên cả 4 bài `DN 20`–`DN 23`, hậu kiểm đọc ngược `verify_publish.py --phase all` PASS 100% toàn dự án `141/141` lô / `423/423` Subagent `0%` nén ngữ cảnh).

---

## 1. Bảng Khóa Sổ Chi Tiết Phiên 2E (`DN 20`–`DN 23` — Đã Kiểm Chứng Đọc Ngược 100%)

| Lô | Phạm vi kinh | Số đoạn | Trạng thái | Subagent `0%` Compact | R1-BLIND (`H/M/L`) | T2 Phán quyết (`A/M/R`) | Chú thích ngữ văn | Gate 2 (Cứng/Mềm) | SHA-256 (12 ký tự) |
|---|---|---:|---|---|---|---|---:|---|---|
| `dn20_b01` | DN 20 phần 1/2 (`dn20:0.1`..`9.48`) | 158 | `PUBLISHED` | 3/3 PASS | 19 (`0H/9M/10L`) | 19 (`11A/8M/0R`) | 10 | `0 / 0` | `54c760f8514f` |
| `dn20_b02` | DN 20 phần 2/2 (`dn20:10.1`..`22.15`) | 179 | `PUBLISHED` | 3/3 PASS | 14 (`1H/7M/6L`) | 15 (`12A/3M/0R`) | 10 | `0 / 0` | `1fcc214467c3` |
| `dn21_b01` | DN 21 phần 1/3 (`dn21:0.1`..`1.11.3`) | 147 | `PUBLISHED` | 3/3 PASS | 12 (`0H/5M/7L`) | 16 (`12A/1M/3R`) | 10 | `0 / 3` *(litotes `na ciraṁ`, enclitic `no`)* | `77d6a55e9efd` |
| `dn21_b02` | DN 21 phần 2/3 (`dn21:1.11.4.0`..`2.4.8`) | 183 | `PUBLISHED` | 3/3 PASS | 13 (`0H/7M/6L`) | 14 (`14A/0M/0R`) | 10 | `0 / 0` | `94c5abedda31` |
| `dn21_b03` | DN 21 phần 3/3 (`dn21:2.4.9`..`2.10.14`) | 185 | `PUBLISHED` | 3/3 PASS | 26 (`0H/15M/11L`) | 30 (`20A/7M/3R`) | 10 | `0 / 2` *(enclitic `no`)* | `e077a1ad7f7b` |
| `dn22_b01` | DN 22 phần 1/3 (`dn22:0.1`..`12.22`) | 132 | `PUBLISHED` | 3/3 PASS | 8 (`0H/3M/5L`) | 8 (`7A/0M/1R`) | 10 | `0 / 0` | `64014e7bfc7b` |
| `dn22_b02` | DN 22 phần 2/3 (`dn22:13.0.1`..`19.67`) | 183 | `PUBLISHED` | 3/3 PASS | 11 (`3H/3M/5L`) | 14 (`13A/1M/0R`) | 10 | `0 / 0` | `f3ccdd4a0f66` |
| `dn22_b03` | DN 22 phần 3/3 (`dn22:20.0`..`22.28`) | 139 | `PUBLISHED` | 3/3 PASS | 8 (`0H/3M/5L`) | 11 (`6A/2M/3R`) | 10 | `0 / 0` | `a7f38d51ca86` |
| `dn23_b01` | DN 23 phần 1/4 (`dn23:0.1`..`11.14`) | 185 | `PUBLISHED` | 3/3 PASS | 12 (`0H/4M/8L`) | 12 (`11A/1M/0R`) | 10 | `0 / 0` | `efb192a7720f` |
| `dn23_b02` | DN 23 phần 2/4 (`dn23:11.15.0`..`18.35`) | 174 | `PUBLISHED` | 3/3 PASS | 10 (`0H/3M/7L`) | 11 (`8A/1M/2R`) | 10 | `0 / 1` *(enclitic `no`)* | `7998ec56a6ec` |
| `dn23_b03` | DN 23 phần 3/4 (`dn23:19.0`..`24.6`) | 182 | `PUBLISHED` | 3/3 PASS | 11 (`0H/4M/7L`) | 11 (`8A/2M/1R`) | 10 | `0 / 0` | `a1ed80115dfe` |
| `dn23_b04` | DN 23 phần 4/4 (`dn23:25.0`..`35.7`) | 174 | `PUBLISHED` | 3/3 PASS | 13 (`0H/6M/7L`) | 14 (`13A/1M/0R`) | 10 | `0 / 0` | `359439d4e070` |
| **TỔNG PHIÊN 2E** | **`DN 20` + `DN 21` + `DN 22` + `DN 23`** | **2.021** | **12/12 `PUBLISHED`** | **36/36 PASS** | **157** (`4H/69M/84L`) | **175** (`135A/27M/13R`) | **120** | **`0` lỗi cứng / `6` mềm** | — |

- **Khớp khóa 1–1 & cân bằng ngoặc đọc ngược độc lập (toàn bài `DN 20`–`DN 23`):**
  - `dn20` (trọn bài `b01`–`b02`): **`337/337`** khóa khớp 1–1 | ngoặc kép `“`/`”` = `8/8` (`diff=0`), ngoặc đơn `‘`/`’` = `7/7` (`diff=0`), ngoặc thẳng = `0`, lỗi vệ sinh/Hiến pháp = `0`.
  - `dn21` (trọn bài `b01`–`b03`): **`515/515`** khóa khớp 1–1 | ngoặc kép `“`/`”` = `74/74` (`diff=0`), ngoặc đơn `‘`/`’` = `35/35` (`diff=0`), ngoặc thẳng = `0`, lỗi vệ sinh/Hiến pháp = `0`.
  - `dn22` (trọn bài `b01`–`b03`): **`454/454`** khóa khớp 1–1 | ngoặc kép `“`/`”` = `3/3` (`diff=0`), ngoặc đơn `‘`/`’` = `114/114` (`diff=0`), ngoặc thẳng = `0`, lỗi vệ sinh/Hiến pháp = `0`, câu đầu `1.7` ↔ câu kết `22.24` (`Ekāyano...`) khớp từng ký tự 100%, lỗi thanh điệu `tỷ thức/tỷ xúc` = `0`.
  - `dn23` (trọn bài `b01`–`b04`): **`715/715`** khóa khớp 1–1 | ngoặc kép `“`/`”` = `131/131` (`diff=0`), ngoặc đơn `‘`/`’` = `162/162` (`diff=0`), ngoặc thẳng = `0`, lỗi vệ sinh/Hiến pháp = `0`.
- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`16.939` mệnh đề chuẩn** (tăng **`+1.425`** mệnh đề chuẩn mới trong Phiên 2E: `+618` Đợt 1 `DN 20`–`DN 21` + `+305` Đợt 2 `DN 22` + `+502` Đợt 3 `DN 23`, từ mốc `15.514` cuối Phiên 2D).
- **Tổng tích lũy toàn dự án đến cuối Phiên 2E:** **`141/141` lô `PUBLISHED`** (`100%`), **`423/423` Subagent `0%` nén ngữ cảnh**, **`24.490` phân đoạn Bilara duy nhất đã xuất bản** (`326` mục kinh/phẩm xuất bản, tương đương `25.177` phân đoạn đã xác minh gồm cả `ud1.1` & `dn1` tái bản trong bộ đầy đủ: `Pilot GĐ 0` + `Trọn Tập I Tiểu Bộ Kinh` 5 bộ 300 mục + `Trọn Phẩm 1 Giới Uẩn DN 1–13` 4.306 đoạn + `Trọn Phẩm 2 Phẩm Lớn DN 14–23` 6.115 đoạn).

---

## 2. Xuất Bản Trọn Bộ Phẩm 2 — Phẩm Lớn (*Mahāvagga*, `DN 14`–`DN 23`, `6.115` Phân Đoạn)

Thư mục xuất bản: `g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\Xuat_Ban_GD2_Truong_Bo\02_Pham_Lon_DN14_23\`
- **10 bộ thành phẩm từng bài (`DN 14`–`DN 23`):**
  - `Bilara_JSON\dn14..dn23_translation-vi-chuan.json` (khóa cứng 1–1 đủ `6.115` đoạn)
  - `HTML_Song_Ngu\dn14..dn23_Song_Ngu_Pali_Viet.html` (song ngữ tương tác + đối chiếu HT. Thích Minh Châu + chú thích ngữ văn + liên kết điều hướng trước/sau/mục lục)
  - `Word_DOCX\dn14..dn23_Song_Ngu_Pali_Viet.docx` & `dn14..dn23_Thuan_Viet.docx` (metadata sạch `dc:creator = Dự án Dịch Chuẩn Lời Phật Thuyết`, 0 dấu vết `python-docx`)
  - `Markdown_AI\dn14..dn23_Song_Ngu_Pali_Viet.md` & `dn14..dn23_Thuan_Viet.md`
- **Bộ tổng hợp toàn Phẩm 2:**
  - `DN_Pham2_Pham_Lon_Tron_Bo_Song_Ngu_Pali_Viet.docx` (`12.589` đoạn văn bản đã đọc kiểm ngược `python-docx`)
  - `DN_Pham2_Pham_Lon_Tron_Bo_Thuan_Viet.docx` (`6.136` đoạn văn bản đã đọc kiểm ngược `python-docx`)
  - `00_MUC_LUC_DN_PHAM2_PHAM_LON.html` & `00_MUC_LUC_DN_PHAM2_PHAM_LON.md`
  - `BAO_CAO_KIEM_DINH_DN_PHAM2.md` (tổng hợp đủ `38/38` lô Phiên 2C–2E, `114/114` Subagent `0%` nén ngữ cảnh, `533` phát hiện `R1-BLIND`, `596` phán quyết `T2`, `346` chú thích ngữ văn học, `561` ghi chú đối chiếu HT. Thích Minh Châu).
- **Hậu kiểm bản giao (`verify_publish.py --phase all` + `quet_ban_giao.py`):**
  - `verify_publish.py --phase all`: **PASS 100%** trên toàn bộ `326` mục xuất bản (`25.177` phân đoạn) & `141/141` lô.
  - `quet_ban_giao.py`: `0` lỗi metadata `M1/N6`, `0` tham số `?utm_source=`, `0` ghi chú nội bộ/chỗ trống mẫu, `0.0` từ nối bổ sung kiểu AI trên `1.000` từ (các dấu `—` được giữ nguyên là dấu nối nguyên bản Bilara Pāli và tiêu đề bài kinh theo quy chuẩn `v1.1.0-LOCKED`).

---

## 3. Các Hiệu Đính Ngữ Văn Trọng Yếu & Khóa Đồng Bộ Liên Kinh (Phiên 2F Bắt Buộc Kế Thừa)

### A. `DN 20` (*Kinh Đại Hội — Mahāsamayasutta*, trọn bài `337` đoạn)
- **Chính tả Mahāsaṅgīti & địa danh:** Giữ chuẩn `Kinnighaṇḍu`, `Sūriyavacchasā`, `Timbarū`, `Nāgasa`, `Kālakañca` (`dn20:12.5`, không theo dị bản PTS `Kālakañja`), giải nhất quán dạng biến âm vṛddhi về địa danh gốc (`Payāga` tại `11.4`, `Yamunā` tại `11.5`, `Tỳ-xá-ly` tại `11.2`).
- **Ngữ văn & số học:** Khôi phục `mười thế giới` (`dasahi lokadhātūhi`), bậc `một trăm ngàn` (`6.5`), `7.000` & `16.000` Dạ-xoa, `100` con Bali, `60` nhóm chư Thiên, `1.000` cõi Phạm thiên; sửa `lomahaṁsābhisambhuno` (`5.6`, chế ngự nỗi kinh hãi), thống nhất `loài Rồng` (`Nāga`, khớp Càn-thát-bà/Cưu-bàn-trà/Dạ-xoa), sửa đồng vị ngữ Phạm thiên (`20.2`–`20.4`) và cú pháp Ma quân (`21.6`–`21.16`).

### B. `DN 21` (*Kinh Đế-thích Sở Vấn — Sakkapañhasutta*, trọn bài `515` đoạn)
- **Khóa thuật ngữ & xưng hô:** Kế thừa `Pañcasikha`, `Sūriyavacchasā`, `Thiên chủ Đế-thích`, `cõi Đao Lợi`; quét sạch `Tôn giả` thế tục (`mārisa` → `bạch Ngài`/`thưa Ngài`/`Tôn hữu`, `tāta` → `thân mến`); khóa `chanda` = **`ước muốn`** tách khỏi `kāma` (`các dục`) xuyên chuỗi duyên khởi tâm lý (`tật đố và san tham` ← `yêu thích và không yêu thích` ← `ước muốn` ← `tầm` ← `các khái niệm tưởng tri thuộc hí luận` `papañcasaññāsaṅkhā`).
- **Hiệu đính trọng tâm:** Đính chính hình thái chủ cách số ít cổ ngữ Māgadhī đuôi `-e` (`ye avitakke avicāre, te paṇītatare` → `loại không tầm không tứ`, `2.3.14/22/30`), sửa `parapessā` (`kẻ bị người khác sai khiến`, `1.12.38`), `na sampāyanti` (`Được hỏi, không đáp nổi`, `2.9.11`), khôi phục 5 hô cách `devānaminda` (`2.5.5–13`), và giữ chính xác `tám mươi ngàn chư Thiên khác` (`2.10.11`).

### C. `DN 22` (*Kinh Đại Niệm Xứ — Mahāsatipaṭṭhānasutta*, trọn bài `454` đoạn)
- **Khóa thuật ngữ thiền học cốt lõi toàn Nikāya:**
  - `Kammāsadhamma` (đồng bộ nguyên bản Mahāsaṅgīti & `DN 15`);
  - `abhijjhādomanassaṁ` = **`tham lam và ưu phiền`** (tách `abhijjhā` khỏi `taṇhā`);
  - `vayadhammānupassī` = **`quán tính hoại diệt`** (tách `vaya` khỏi `nirodha`/`khaya`);
  - `yāvadeva ñāṇamattāya paṭissatimattāya` = **`chỉ đến mức đủ cho trí và niệm`**;
  - `31 phần thân thể` tại `dn22:5.2` bám nguyên bản Mahāsaṅgīti (không tự thêm `matthaluṅga`/não) và đồng bộ 100% từ vựng `Kp 3`;
  - Đối xứng 60/60 nhóm 10×6 trong Khổ tập & Khổ diệt Thánh đế với thanh điệu chuẩn **`tỵ thức / tỵ xúc`** (鼻 = mũi, sửa dứt điểm 3 lỗi HIGH `tỷ thức/tỷ xúc`);
  - Sửa chuẩn quy chiếu Tam thiền (`21.34`), cấu trúc song song Tứ Chánh Cần (`21.20–23`), thời hạn chứng quả (`7 năm` → `7 ngày`), và khóa khớp từng chữ câu đầu `1.7` ↔ câu kết `22.24` (`Ekāyano...`).

### D. `DN 23` (*Kinh Pāyāsi — Pāyāsisutta*, trọn bài `715` đoạn)
- **Khóa chính tả & thuật ngữ:** `thành Setabyā` (Mahāsaṅgīti `b`, không dùng `Setavyā`), `Tôn giả Kumārakassapa`, `vương công Pāyāsi`, `này Vương công`, `Thưa Ngài Kassapa` (0 `Tôn giả` cho `bho`), `chàng thanh niên Uttara`, `Tôn giả Gavampati`, `cung điện Serīsaka trống vắng`.
- **Hiệu đính trọng tâm:** Thống nhất `jīva` = **`mạng hồn`** (tách rạch ròi với `jīvita` = `mạng sống` và `viññāṇa` = `thức`), sửa `opabhoggā` (`thuộc quyền định đoạt của con`), giải sandhi `taññevettha` (`về điều này tôi sẽ hỏi lại chính ông`), chuẩn hóa `satthikā` (`những người trong đoàn xe`), `nikkujjitaṁ...ukkujjeyya` (`lật ngửa lại vật bị úp ngược`), `gāvo` (`bò`, bỏ `trâu` thừa), `naṅgala` (`cái cày`), `gilati` (`nuốt`), giữ đủ chuỗi 15 món nâng cấp từ sợi gai đến vàng, đủ số học (`100 do-tuần`, `100 năm`, `30 ngày đêm`, `12 tháng`, `1.000 năm`, `10–12 tuổi`, `2..100 phần`, `1.000/500 cỗ xe`) và Kệ tóm tắt 10 bài Phẩm Lớn (`35.0`–`35.7`).

---

## 4. Lộ Trình Phẩm 3 — Phẩm Pāthika (*Pāthikavagga*, `DN 24`–`DN 34`, `11` Bài Kinh, `5.980` Phân Đoạn)

Toàn bộ tệp nguồn Pāli Mahāsaṅgīti + HTML + Sujato EN JSON của `DN 24`–`DN 34` đã có sẵn tại `cache\`:
- **Phiên 2F (`phase2f` — Khởi động Phẩm 3, `5` bài kinh, `1.892` phân đoạn → `11`–`12` lô nguyên tử `<= 190` đoạn):**
  1. **`DN 24` (*Pāthikasutta* — Kinh Pāthika, `581` đoạn → `3`–`4` lô)**
  2. **`DN 25` (*Udumbarikasutta* — Kinh Ưu-đàm-bà-la Sư Tử Hống, `383` đoạn → `2`–`3` lô)**
  3. **`DN 26` (*Cakkavattisutta* — Kinh Chuyển Luân Thánh Vương Sư Tử Hống, `355` đoạn → `2` lô)**
  4. **`DN 27` (*Aggaññasutta* — Kinh Khởi Thế Nhân Bổn, `323` đoạn → `2` lô)**
  5. **`DN 28` (*Sampasādanīyasutta* — Kinh Tự Hoan Hỷ, `250` đoạn → `2` lô)**
- **Phiên 2G (`phase2g` — Giữa Phẩm 3, `4` bài kinh, `2.027` phân đoạn → `12` lô):** `DN 29` (`465`), `DN 30` (`721`), `DN 31` (`267`), `DN 32` (`574`).
- **Phiên 2H (`phase2h` — Hoàn tất Phẩm 3 & Xuất bản Trọn Trường Bộ Kinh, `2` bài kinh pháp số tổng hợp, `2.061` phân đoạn → `12` lô):** `DN 33` (`1.167`) + `DN 34` (`894`), xuất bản trọn Phẩm 3 (`Xuat_Ban_GD2_Truong_Bo\03_Pham_Pathika_DN24_34\`) và Mục lục Tổng hợp toàn bộ Giai đoạn 2 Trường Bộ Kinh (`DN 1`–`DN 34`, `16.401` phân đoạn).

---

## 5. Câu Lệnh Nối Mạch Cho Phiên Mới (Bắt Đầu Phiên 2F — Khởi Động Phẩm 3 *Pāthikavagga* `DN 24`–`DN 28`)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\HANDOFF_PHASE2F.md và 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) để triển khai Phiên 2F — khởi động Phẩm 3 Phẩm Pāthika (Pāthikavagga, DN 24–DN 28) Trường Bộ Kinh: khảo sát ranh giới tiểu mục sạch và khai báo các lô nguyên tử (mỗi lô <= 190 đoạn) trong config.py cho DN 24 (581 đoạn), DN 25 (383 đoạn), DN 26 (355 đoạn), DN 27 (323 đoạn) và DN 28 (250 đoạn; tổng 1.892 đoạn), bổ sung quy tắc danh từ riêng/số học đặc thù DN 24–DN 28 vào audit_gate.py, cập nhật fetch_resources.py & prepare_batch.py hỗ trợ --phase phase2f và chuẩn bị toàn bộ lô thừa kế canonical_tm.json (16.939 mệnh đề) cùng toàn bộ khóa đồng bộ DN 1–DN 23, thực thi đủ 7 Chốt chặn (3 Agent T1–R1 mù–T2 + 2 Cổng cơ học + 0% nén ngữ cảnh), đồng bộ canonical_tm.json, kiểm chứng khớp khóa 1–1 & cân bằng ngoặc toàn bài DN 24–DN 28, rồi khóa sổ sang HANDOFF_PHASE2G.md.
```
