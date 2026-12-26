# HỒ SƠ KHÓA SỔ PHA `phase4_12` (`SN 25.3`–`SN 34.55`) & XUẤT BẢN TẬP 3 *KHANDHAVAGGA* — BÀN GIAO PHIÊN `phase4_13` (`HANDOFF_PHASE4_13.md`)

- **Ngày khóa sổ `phase4_12`:** `2026-12-22`
- **Phiên thực hiện `phase4_12`:** `conversation://e57f3e48-bbdc-4e6f-bea2-ef8f0d956b1d`
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Giai đoạn 4 — Phiên `phase4_12` (`SN 25.3`–`SN 34.55`, phần 4/4 của Tập 3 Thiên Uẩn *Khandhavagga*, `SN 22`–`SN 34`: hoàn tất *Okkantisaṁyutta* `SN 25.3–25.10`, trọn *Uppādasaṁyutta* `SN 26`, *Kilesasaṁyutta* `SN 27`, *Sāriputtasaṁyutta* `SN 28`, *Nāgasaṁyutta* `SN 29`, *Supaṇṇasaṁyutta* `SN 30`, *Gandhabbasaṁyutta* `SN 31`, *Valāhakasaṁyutta* `SN 32`, *Vacchagottasaṁyutta* `SN 33`, *Jhānasaṁyutta* `SN 34`; `114` bài/tệp kinh, `13` lô nguyên tử, `1.683` phân đoạn Bilara):** **HOÀN TẤT, KIỂM ĐỊNH & XUẤT BẢN 100%** (`13/13` lô `PUBLISHED`, `114/114` bài kinh `PUBLISHED`, `39/39` Subagent T1–R1–T2 + chính phiên điều phối đều **`0%` nén ngữ cảnh**, `13/13` gói `R1-BLIND` xác minh mù tuyệt đối **`B=0`** trên `transcript.jsonl`, **`0` lỗi cứng và `0` cảnh báo mềm (`0/0`)** trên Gate 2 của cả `13/13` lô, **`TITLE_DIFFS = 0`**, **`VAGGA_0.2_UNIFORM: True`**, kiểm chứng đọc ngược `114/114` bài `ERRORS=0`, `BAD_QUOTES=0`, `0` ngoặc thẳng/`Ð`/`sanh`/`nhứt`/`Tỳ-kheo`/`A la hán`/`…pe…`/AI clichés; `22` điểm `.’` đều là dấu chấm cuối câu trích dẫn trọn vẹn hợp lệ).
- **Mốc xuất bản bắt buộc `PUBLISH_SN_VAGGA3`:** **ĐÃ HOÀN TẤT & KIỂM ĐỊNH ĐỘC LẬP `0` LỖI (`verify_publish.py --phase phase4_v3`)** — trọn **Tập 3 Thiên Uẩn *Khandhavagga* (`SN 22`–`SN 34`)** gồm **`336/336` bài/tệp kinh, `8.209` phân đoạn Bilara, `57/57` lô nguyên tử (`171/171` Subagent `0%` nén ngữ cảnh, `100% PUBLISHED`)** tại `Xuat_Ban_GD4_Tuong_Ung_Bo/03_Thien_Uan_Khandhavagga_SN22_34/` + Mục lục Tổng hợp GD4 cập nhật **`855` bài kinh, `22.738` phân đoạn, `1.725` liên kết nội bộ 100% hoạt động**.

---

## 1. Bảng Khóa Sổ Chi Tiết Pha `phase4_12` (`SN 25.3`–`SN 34.55` — Đã Xuất Bản `PUBLISHED` 100%)

| Lô | Phạm vi kinh | Số đoạn | Trạng thái | Subagent `0%` Compact / Mù | R1-BLIND (`H/M/L`) | T2 Phán quyết (`A/M/R`) | Chú thích ngữ văn | Gate 2 (Cứng/Mềm) | SHA-256 (12 ký tự) |
|---|---|---:|---|---|---|---|---:|---|---|
| `sn25_b02` | SN 25.3–25.10 Phẩm 1 *Cakkhuvagga* cuối (*Okkantisaṁyutta*) | 116 | `PUBLISHED` | 3/3 PASS / B=0 | 6 (`0H/0M/6L`) | 6 (`3A/1M/2R`) | 9 | `0 / 0` | `4b5e96ea562c` |
| `sn26_b01` | SN 26.1–26.10 trọn Phẩm 1 *Uppādavagga* (*Uppādasaṁyutta*) | 143 | `PUBLISHED` | 3/3 PASS / B=0 | 16 (`0H/11M/5L`) | 16 (`15A/0M/1R`) | 9 | `0 / 0` | `f21667efbd7c` |
| `sn27_b01` | SN 27.1–27.10 trọn Phẩm 1 *Kilesavagga* (*Kilesasaṁyutta*) | 132 | `PUBLISHED` | 3/3 PASS / B=0 | 7 (`0H/1M/6L`) | 7 (`2A/1M/4R`) | 9 | `0 / 0` | `c8b9fb127ab6` |
| `sn28_b01` | SN 28.1–28.10 trọn Phẩm 1 *Sāriputtavagga* (*Sāriputtasaṁyutta*) | 146 | `PUBLISHED` | 3/3 PASS / B=0 | 13 (`0H/5M/8L`) | 13 (`10A/2M/1R`) | 10 | `0 / 0` | `c7bb31c4a067` |
| `sn29_b01` | SN 29.1–29.50 trọn Phẩm 1 *Nāgavagga* (gộp `sn29.11-20`, `sn29.21-50`; MS `sq=-2`/`dq=-1`) | 166 | `PUBLISHED` | 3/3 PASS / B=0 | 10 (`0H/4M/6L`) | 11 (`7A/3M/1R`)* | 10 | `0 / 0` | `cfc9afee646c` |
| `sn30_b01` | SN 30.1–30.46 trọn Phẩm 1 *Supaṇṇavagga* (gộp `sn30.4-6`, `sn30.7-16`, `sn30.17-46`) | 104 | `PUBLISHED` | 3/3 PASS / B=0 | 11 (`0H/3M/8L`) | 11 (`0A/1M/10R`) | 9 | `0 / 0` | `1a023a3159a4` |
| `sn31_b01` | SN 31.1–31.112 trọn Phẩm 1 *Gandhabbavagga* (gộp `sn31.4-12`, `sn31.13-22`, `sn31.23-112`) | 153 | `PUBLISHED` | 3/3 PASS / B=0 | 7 (`0H/1M/6L`) | 7 (`2A/1M/4R`) | 10 | `0 / 0` | `4b012191edc4` |
| `sn32_b01` | SN 32.1–32.57 trọn Phẩm 1 *Valāhakavagga* (gộp `sn32.3-12`, `sn32.13-52`) | 126 | `PUBLISHED` | 3/3 PASS / B=0 | 9 (`0H/3M/6L`) | 9 (`2A/4M/3R`) | 10 | `0 / 0` | `274e7d90a263` |
| `sn33_b01` | SN 33.1–33.10 Phẩm 1 *Vacchagottavagga* (1/2; MS `sn33.6-10` `dq=+1`) | 95 | `PUBLISHED` | 3/3 PASS / B=0 | 9 (`0H/1M/8L`) | 9 (`5A/2M/2R`) | 10 | `0 / 0` | `8dc5db862b40` |
| `sn33_b02` | SN 33.11–33.55 Phẩm 1 *Vacchagottavagga* (2/2; 9 tệp MS `dq=+1..+5`) | 104 | `PUBLISHED` | 3/3 PASS / B=0 | 8 (`0H/0M/8L`) | 8 (`0A/0M/8R`) | 10 | `0 / 0` | `5e1b3b9995e8` |
| `sn34_b01` | SN 34.1–34.10 Phẩm 1 *Jhānavagga* (1/3: *Samādhimūlaka*) | 141 | `PUBLISHED` | 3/3 PASS / B=0 | 10 (`0H/4M/6L`) | 10 (`3A/7M/0R`) | 10 | `0 / 0` | `f775f5eec1a0` |
| `sn34_b02` | SN 34.11–34.19 Phẩm 1 *Jhānavagga* (2/3: *Samāpattimūlaka*) | 120 | `PUBLISHED` | 3/3 PASS / B=0 | 6 (`0H/0M/6L`) | 6 (`0A/0M/6R`) | 9 | `0 / 0` | `bc8506f2a06b` |
| `sn34_b03` | SN 34.20–34.55 Phẩm 1 *Jhānavagga* (3/3: kết Tập 3; MS `sn34.46-54` `dq=+1..+3`) | 137 | `PUBLISHED` | 3/3 PASS / B=0 | 12 (`7H/0M/5L`) | 12 (`7A/0M/5R`) | 10 | `0 / 0` | `a64bc836c9fd` |
| **TỔNG `phase4_12`** | **`SN 25.3`–`SN 34.55` (`114` bài/tệp kinh)** | **1.683** | **13/13 `PUBLISHED`** | **39/39 PASS / B=0** | **124** (`7H/33M/84L`) | **125** (`56A/22M/47R`) | **125** | **`0 / 0`** | — |

*(\*Ghi chú: `sn29_b01` có thêm 1 phán quyết tự khởi xướng `T2-01` gỡ bỏ `(nāga)` trong lời thoại `sn29.1:1.2`.)*

- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`49.739` mệnh đề chuẩn** (tăng **`+775`** mệnh đề mới từ mốc `48.964` cuối `phase4_11`: `+291` sau Đợt 1, `+484` sau Đợt 2–3).
- **Chính phiên điều phối `e57f3e48-bbdc-4e6f-bea2-ef8f0d956b1d`:** `PASS (0% COMPACTION) | lines=263`.
- **Tổng hợp Xuất bản Tập 3 Thiên Uẩn *Khandhavagga* (`SN 22`–`SN 34`, `phase4_09`–`phase4_12`):**
  - Thư mục: `Xuat_Ban_GD4_Tuong_Ung_Bo/03_Thien_Uan_Khandhavagga_SN22_34/`
  - Quy mô: **`336/336` bài/tệp kinh**, **`8.209` phân đoạn Bilara**, **`57/57` lô nguyên tử (`171/171` Subagent `0%` nén ngữ cảnh, `PUBLISHED` 100%)**
  - Tổng kiểm toán Tập 3 (`BAO_CAO_KIEM_DINH_SN_TAP3.md`): `57/57` Gate 2 PASS (`0` lỗi cứng, `41` cảnh báo mềm dương tính giả hợp lệ từ `phase4_09..11`), `794` phát hiện `R1-BLIND` (`33H/197M/564L`), `822` phán quyết `T2` (`436A/165M/221R`), `552` chú thích ngữ văn học, `1.223` ghi chú đối chiếu HT. Thích Minh Châu.
  - Sách Word trọn bộ: `SN_Tap3_Thien_Uan_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx` (`17.284` đoạn), `SN_Tap3_Thien_Uan_Tron_Bo_Ban_Doc_Tinh_Gon.docx` (`8.882` đoạn), cùng `00_MUC_LUC_SN_TAP3_THIEN_UAN.html/.md`.
  - Mục lục Tổng hợp GD4 (`00_MUC_LUC_TONG_HOP_TUONG_UNG_BO_KINH.html/.md`): **`855` bài kinh (`SN 1–SN 34`), `22.738` phân đoạn, `1.725` liên kết nội bộ 100% resolved**.
- **Tổng tích lũy toàn dự án đến cuối `phase4_12`:** **`559/559` lô `PUBLISHED`**, **`1.342/1.342` bài kinh `PUBLISHED`**, **`80.403` phân đoạn Bilara**, **`1.677/1.677` Subagent T1–R1–T2 `0%` nén ngữ cảnh (`ALL_COMPACT_OK: True`)**, **`49.739` mệnh đề TM chuẩn**.

---

## 2. Hạ Tầng Đã Cập Nhật & Các Hiệu Đính Trọng Yếu (`SN 25.3`–`SN 34.55`)

### A. Hạ tầng pipeline đã cập nhật trong `phase4_12`
- `config.py`:
  - Khai báo `PUBLISH_SN_V3_DIR`, `SN_V3_UIDS` (`336`), `SN_V3_BATCH_IDS` (`57`).
  - Mở rộng `SN_SAMYUTTA_NAMES` (`sn26`–`sn34`) và `SN_VAGGA_NAMES` (9 phẩm mới: `Uppādavagga`, `Kilesavagga`, `Sāriputtavagga`, `Nāgavagga`, `Supaṇṇavagga`, `Gandhabbavagga`, `Valāhakavagga`, `Vacchagottavagga`, `Jhānavagga`).
  - Khai báo `_SN_PHASE4_12_SPECS` (`114` bài/tệp kinh) và `13` lô nguyên tử `sn25_b02`, `sn26_b01`, `sn27_b01`, `sn28_b01`, `sn29_b01`, `sn30_b01`, `sn31_b01`, `sn32_b01`, `sn33_b01..02`, `sn34_b01..03` (`95–166` đoạn/lô).
  - Đồng bộ ngược `25` vị trí `vi_title_canon` theo phán quyết cuối (`Kinh Đơn Thuần`, `dānūpakāra`, `sn30.4-6`, `sn31.4-12`, `Sự Sẵn Sàng`, `Sự Dẫn Tâm`, `Làm Điều Thích Hợp`) → **`TITLE_DIFFS = 0`**.
- `audit_gate.py`:
  - Bổ sung `31` quy tắc dấu phụ MS mới (`uppādasaṁyutt`..`sakkaccamūlak`, **`SELF-MATCHES: 0`**; tổng `NUMBER_RULES = 254`, `PROPER_NOUN_DIACRITICS = 752`).
- `publish_sutta.py` & `verify_publish.py`:
  - Bổ sung trọn bộ hỗ trợ `--phase phase4_v3` / `--book sn_v3`, hàm `generate_phase4_v3_report()`, cập nhật `generate_gd4_master_index()` gồm cả 3 tập (`SN 1–SN 34`, `855` bài, `22.738` đoạn).
- `translation_state.json`: Cập nhật toàn bộ `336/336` bài & `57/57` lô Tập 3 sang `"PUBLISHED"` (tổng `1.342/1.342` bài & `559/559` lô `PUBLISHED`).

### B. Các lỗi `HIGH` / `MEDIUM` trọng yếu do `R1-BLIND` bắt mù & chuẩn thuật ngữ khóa liên kinh
- **7 lỗi `HIGH` đã sửa dứt điểm (`sn34_b03`):**
  - `sn34.20-27:1.9`, `sn34.28-34:1.9`, `sn34.35-40:1.7`, `sn34.41-45:1.7`, `sn34.46:1.8`, `sn34.50:1.7`, `sn34.53:1.7`: khôi phục từ bị sót **`uttamo ca`** → **`bậc tối cao và bậc tôn quý.”`** (đã hậu kiểm `sn34_b01`, `sn34_b02`, `sn34_b03` khớp **`100%`** toàn bộ công thức 5 bậc!).
- **Các hiệu đính ngữ văn & dị bản MS nổi bật:**
  - `sn26_b01`: **`abhinibbatti`** khóa `11/11` lượt = **`sự sinh thành`** (tách biệt với `punabbhava` = *tái sinh* ở ngữ cảnh vô tri `rūpā`/`dhammā`/`pathavīdhātu`), đính chính lỗi HTMC `sn26.1:1.8` (*“của sắc”* thay vì `cakkhussa`).
  - `sn27_b01`: **`kammaniyaṁ khāyati`** = **`tỏ ra dễ sử dụng`** (`√khā`/`√khyā`); khôi phục mục thứ 3 rơi ở `sn27.5:1.4`.
  - `sn28_b01`: khôi phục vị trí mở ngoặc kép `“` từ đầu câu tường thuật ngôi thứ ba `Tathā hi…` về đúng câu ý nghĩ `‘…’` tại 5 kinh (`sn28.1–28.4`, `sn28.9`); bảo toàn `Sāriputta` thay vì *Ānanda* ở `sn28.7–9:1.2`; ghi nhận MS thiếu `sabbaso` ở `sn28.8:1.3` và lỗi chú thích `nakkhattavijjà` cũ ở `sn28.10:4.2`.
  - `sn29–sn32`: khóa `Suddhikasutta` = **`Kinh Đơn Thuần`**, `dvayakārī` = **`làm hai hạnh`** (không chêm ngoặc tròn trong lời thoại chánh kinh), 10 vật `dānūpakāra` (`thức ăn`, `dầu thoa`...), thứ tự thực vật `SN 31` (`pheggu` = dác cây, `taca` = vỏ trong, `papaṭikā` = vỏ ngoài khớp `MN 29`), `gandhagandha` = *hương của các mùi thơm*, `abbhavalāhakā` = *chư Thiên mây đen* (sửa *Trời Sấm* cũ), khôi phục 3/10 vật bố thí HTMC sót ở `sn30.7-16` và ghi nhận lỗi chính tả *Làm Hại Hạnh* / bản EN Sujato bỏ trống `sn30.17-46:1.6–1.15`.
  - `sn33_b01..02`: khóa `“Thưa Tôn giả Gotama,` / `nói với Thế Tôn:` / `asassata` = **`không thường còn`** (≠ `anicca`) / `neva hoti na na hoti` đối xứng kép / `Anāthapiṇḍika` / đồng bộ 11 danh từ phủ định nguyên nhân giữa tiêu đề `0.3`–thân kinh–`uddāna`; khôi phục kiến chấp thứ 9 bị rụng trong bản cũ.
  - `sn34_b01..03`: khóa bộ 11 thuật ngữ thiền SN 34 (`samādhi`, `samāpatti`, `ṭhiti`, `vuṭṭhāna`, `kallita` = *sự sẵn sàng*, `ārammaṇa`, `gocara`, `abhinīhāra` = *sự dẫn tâm*, `sakkaccakārī`/`sātaccakārī`/`sappāyakārī`), ghi nhận dị bản MS `mokkho`/`pāmokkho`, `sn34.55:3.1–3.7` đếm đủ **13 Tương ưng** Tập 3 *Khandhavagga*.
  - Đóng ngoặc cân bằng về **`diff=0/0`** cho toàn bộ **`19` tệp dị bản ngoặc MS** (`sn29.3–6`, `sn29.8–9`, `sn33.6-10..sn33.51-54`, `sn34.46-49..sn34.53-54`) + sửa lệch vị trí `“` ở `sn33.16:1.4`.
  - *(Ghi chú phụ nhỏ: dòng spot-check cuối `verify_publish.py` cho `sn30.4-6` đang tra khóa `sn30.4:0.3` thay vì `sn30.4-6:0.3` nên in trống phần preview `SPOT`; không ảnh hưởng kiểm định tệp vì `verify_sutta` đã PASS 100% — có thể sửa nhanh khi làm `phase4_v4`.)*

---

## 3. Kế Hoạch Triển Khai Phiên Kế Tiếp (`phase4_13` — Phần 1/5 Tập 4 *Saḷāyatanavagga*)

- **Phạm vi `phase4_13` (theo `campaign_queue.json`):** **`sn35.1..sn35.95` (`78` bài kinh, `2.167` phân đoạn Bilara)**.
- **Tài nguyên Bilara cục bộ:** Đã xác minh đủ **`78/78`** tệp (`missing_bilara = []`).
- **Mốc xuất bản:** `publish_milestone = null` (sẽ xuất bản Tập 4 Thiên Sáu Xứ *Saḷāyatanavagga*, `SN 35`–`SN 44`, ở cuối `phase4_17`).
- **10 Phẩm của `sn35` (*Saḷāyatanasaṁyutta*) trong `phase4_13` (đã khảo sát trước từ Bilara MS):**
  1. `1. Aniccavagga`
  2. `2. Yamakavagga`
  3. `3. Sabbavagga`
  4. `4. Jātidhammavagga`
  5. `5. Sabbaaniccavagga`
  6. `6. Avijjāvagga`
  7. `7. Migajālavagga`
  8. `8. Gilānavagga`
  9. `9. Channavagga`
  10. `10. Saḷavagga`
- **Các bước bắt buộc khi bắt đầu `phase4_13`:**
  1. Đọc `AUTO_RELAY_PROTOCOL.md`, `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`), `HANDOFF_PHASE4_13.md`, và mục `phase4_13` trong `campaign_queue.json`.
  2. Mở rộng `SN_SAMYUTTA_NAMES` (`sn35` — *Saḷāyatanasaṁyutta*, *Thiên Sáu Xứ — Saḷāyatanavagga*), `SN_VAGGA_NAMES` (10 phẩm trên), khai báo `_SN_PHASE4_13_SPECS` (`78` bài, đối chiếu `Markdown_AI/03_Tuong_Ung_Bo_SN/SN35/`), chia các lô nguyên tử `<= 190–200` đoạn với `phase="phase4_13"` và bổ sung quy tắc dấu phụ mới vào `audit_gate.py` (`SELF-MATCHES: 0`).
  3. Chạy `fetch_resources.py --phase phase4_13` và `prepare_batch.py --phase phase4_13` (kế thừa **`49.739` mệnh đề TM chuẩn** — nhớ đồng bộ TM sau mỗi đợt rồi tái tạo gói `t1_packet.md` cho đợt sau!).
  4. Chạy đủ 7 Chốt chặn (`T1 → check_compaction + Gate 1 + --blind-r1 → R1-BLIND B=0 → check_compaction → T2 → check_compaction + Gate 2 → run_status.py --sync-tm`).
  5. Kiểm chứng đọc ngược `78/78` bài (`2.167` đoạn), đồng bộ `0.2` & `vi_title_canon` (`TITLE_DIFFS = 0`), cập nhật `translation_state.json`.
  6. Ghi `HANDOFF_PHASE4_14.md` và chạy `auto_relay.py --handover --completed-phase phase4_13 --handoff-file HANDOFF_PHASE4_14.md`.

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (`phase4_13` — `sn35.1..sn35.95`)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\HANDOFF_PHASE4_13.md và 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) để thực thi Giai đoạn 4 — Tương Ưng Bộ Kinh (Saṁyuttanikāya), Tập 4 Thiên Sáu Xứ (Saḷāyatanavagga, SN 35–44), Phiên phase4_13 (sn35.1..sn35.95, 78 bài kinh, 2.167 phân đoạn Bilara — phần 1/5 Tập 4): mở rộng config.py (sn35 + 10 phẩm đầu + lô nguyên tử <= 190–200 đoạn) và audit_gate.py (SELF-MATCHES: 0), chạy fetch_resources.py & prepare_batch.py --phase phase4_13 (kế thừa canonical_tm.json 49.739 mệnh đề), thực thi đủ 7 Chốt chặn (T1–R1 mù B=0–T2 + 2 Cổng cơ học + 0% nén ngữ cảnh), đồng bộ TM sau mỗi đợt, kiểm chứng đọc ngược 78/78 bài, rồi khóa sổ sang HANDOFF_PHASE4_14.md qua auto_relay.py --handover.
```
