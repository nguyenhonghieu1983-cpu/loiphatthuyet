# HỒ SƠ KHÓA SỔ PHIÊN 2H (HOÀN TẤT TRƯỜNG BỘ KINH `DN 33`–`DN 34` & XUẤT BẢN TRỌN BỘ `DN 1`–`DN 34`) — BÀN GIAO PHIÊN `phase3_01` (`HANDOFF_PHASE3_01.md`)

- **Ngày khóa sổ Phiên 2H:** `2026-12-21`
- **Phiên thực hiện Phiên 2H:** `conversation://812e439e-b95b-4082-acc6-e65e54263c64`
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Giai đoạn 2 — Phiên 2H (`DN 33`–`DN 34`, `15` lô nguyên tử, `2.061` phân đoạn):** **HOÀN TẤT KIỂM ĐỊNH & XUẤT BẢN 100%** (`15/15` lô `PUBLISHED`, `45/45` Subagent T1–R1–T2 + `1/1` Subagent Xuất bản đều `0%` nén ngữ cảnh, `0` lỗi cứng & `0` cảnh báo Gate 2, khớp khóa Bilara 1–1 tuyệt đối `2.061/2.061` đoạn, cân bằng ngoặc kép/đơn `diff=0/0` trên cả `DN 33` và `DN 34`, `0` ngoặc thẳng, `0` lỗi Hiến pháp/vệ sinh bản giao).
- **Cột mốc Xuất bản `PUBLISH_DN_VAGGA3_AND_FULL_DN`:** **HOÀN TẤT (`verify_publish.py --phase phase2_v3` PASS `0` lỗi)** — đã xuất bản trọn **Phẩm 3 (*Pāthikavagga*, `DN 24`–`DN 34`: `11` bài, `42` lô, `5.980` phân đoạn, `71` tệp)** và **Tổng Mục lục Trường Bộ Kinh (`DN 1`–`DN 34`: `34/34` bài, `107` lô, `16.401` phân đoạn, `219/219` liên kết hợp lệ)**.

---

## 1. Bảng Khóa Sổ Chi Tiết Phiên 2H (`DN 33`–`DN 34` — Đã Xuất Bản & Kiểm Chứng Đọc Ngược 100%)

| Lô | Phạm vi kinh | Số đoạn | Trạng thái | Subagent `0%` Compact | R1-BLIND (`H/M/L`) | T2 Phán quyết (`A/M/R`) | Chú thích ngữ văn | Gate 2 (Cứng/Mềm) | SHA-256 (12 ký tự) |
|---|---|---:|---|---|---|---|---:|---|---|
| `dn33_b01` | DN 33 phần 1/8 (`dn33:0.1`..`1.9.38`: Mở đầu Pāvā, 1–2 pháp) | 91 | `PUBLISHED` | 3/3 PASS | 13 (`0H/2M/11L`) | 13 (`10A/2M/1R`) | 9 | `0 / 0` | `92b0175dd76b` |
| `dn33_b02` | DN 33 phần 2/8 (`dn33:1.10.0`..`1.10.148`: 3. Ba pháp) | 149 | `PUBLISHED` | 3/3 PASS | 14 (`0H/4M/10L`) | 14 (`7A/5M/2R`) | 10 | `0 / 0` | `ef9da609a69c` |
| `dn33_b03` | DN 33 phần 3/8 (`dn33:1.11.0`..`1.11.101`: 4. Bốn pháp nửa 1) | 102 | `PUBLISHED` | 3/3 PASS | 17 (`0H/3M/14L`) | 17 (`11A/5M/1R`) | 10 | `0 / 0` | `1ce643c40f26` |
| `dn33_b04` | DN 33 phần 4/8 (`dn33:1.11.102`..`1.11.221`: 4. Bốn pháp nửa 2, hết Tụng phẩm 1) | 120 | `PUBLISHED` | 3/3 PASS | 17 (`0H/5M/12L`) | 17 (`12A/3M/2R`) | 10 | `0 / 0` | `8a7ea2b1969d` |
| `dn33_b05` | DN 33 phần 5/8 (`dn33:2.1.0`..`2.1.142`: 5. Năm pháp) | 143 | `PUBLISHED` | 3/3 PASS | 12 (`0H/2M/10L`) | 12 (`9A/2M/1R`) | 10 | `0 / 0` | `e6f0d44a8a36` |
| `dn33_b06` | DN 33 phần 6/8 (`dn33:2.2.0`..`2.3.53`: 6–7 pháp, hết Tụng phẩm 2) | 185 | `PUBLISHED` | 3/3 PASS | 19 (`2H/5M/12L`) | 19 (`15A/4M/0R`) | 10 | `0 / 0` | `6e4daa2065e0` |
| `dn33_b07` | DN 33 phần 7/8 (`dn33:3.1.0`..`3.1.186`: 8. Tám pháp) | 187 | `PUBLISHED` | 3/3 PASS | 12 (`0H/2M/10L`) | 12 (`5A/4M/3R`) | 10 | `0 / 0` | `e502bb391040` |
| `dn33_b08` | DN 33 phần 8/8 (`dn33:3.2.0`..`3.4.6`: 9–10 pháp & Kết kinh) | 190 | `PUBLISHED` | 3/3 PASS | 14 (`0H/2M/12L`) | 14 (`8A/4M/2R`) | 10 | `0 / 0` | `750042f26163` |
| `dn34_b01` | DN 34 phần 1/7 (`dn34:0.1`..`1.5.45`: Mở đầu Campā/Gaggarā, 1–4 pháp) | 168 | `PUBLISHED` | 3/3 PASS | 11 (`0H/2M/9L`) | 11 (`6A/3M/2R`) | 9 | `0 / 0` | `18b2d00940ee` |
| `dn34_b02` | DN 34 phần 2/7 (`dn34:1.6.0`..`1.6.105`: 5. Năm pháp — 50 pháp) | 106 | `PUBLISHED` | 3/3 PASS | 14 (`0H/3M/11L`) | 14 (`10A/3M/1R`) | 10 | `0 / 0` | `fdf70369d551` |
| `dn34_b03` | DN 34 phần 3/7 (`dn34:1.7.0`..`1.8.76`: 6–7 pháp, hết Tụng phẩm 1) | 172 | `PUBLISHED` | 3/3 PASS | 13 (`0H/2M/11L`) | 13 (`7A/3M/3R`) | 10 | `0 / 0` | `08ebd341b2a9` |
| `dn34_b04` | DN 34 phần 4/7 (`dn34:2.1.0`..`2.1.120`: 8. Tám pháp nửa 1) | 121 | `PUBLISHED` | 3/3 PASS | 9 (`0H/2M/7L`) | 9 (`6A/2M/1R`) | 10 | `0 / 0` | `a86244aba58c` |
| `dn34_b05` | DN 34 phần 5/7 (`dn34:2.1.121`..`2.1.209`: 8. Tám pháp nửa 2 — 80 pháp) | 89 | `PUBLISHED` | 3/3 PASS | 8 (`1H/1M/6L`) | 8 (`4A/0M/4R`) | 10 | `0 / 0` | `e146496a336a` |
| `dn34_b06` | DN 34 phần 6/7 (`dn34:2.2.0`..`2.2.90`: 9. Chín pháp — 90 pháp) | 91 | `PUBLISHED` | 3/3 PASS | 9 (`0H/1M/8L`) | 9 (`2A/2M/5R`) | 10 | `0 / 0` | `8c8360ffae4f` |
| `dn34_b07` | DN 34 phần 7/7 (`dn34:2.3.0`..`2.4.11`: 10. Mười pháp, Uddāna & Kết DN) | 147 | `PUBLISHED` | 3/3 PASS | 10 (`0H/2M/8L`) | 10 (`4A/3M/3R`) | 10 | `0 / 0` | `2aee1d4d1682` |
| **TỔNG PHIÊN 2H** | **`DN 33`–`DN 34` (`2` bài kinh)** | **2.061** | **15/15 `PUBLISHED`** | **45/45 PASS** | **192** (`3H/38M/151L`) | **192** (`116A/45M/31R`) | **148** | **`0` cứng / `0` mềm** | — |

- **Khớp khóa 1–1 & cân bằng ngoặc đọc ngược độc lập (toàn bài `DN 33`–`DN 34`):**
  - `dn33` (trọn bài `b01`–`b08`): **`1.167/1.167`** khóa khớp 1–1 | ngoặc kép `“/”` = **`15/15`** (`diff=0`), ngoặc đơn `‘/’` = **`112/112`** (`diff=0`), `bal=0/0`, ngoặc thẳng = `0`, lỗi vệ sinh/Hiến pháp = `0`.
  - `dn34` (trọn bài `b01`–`b07`): **`894/894`** khóa khớp 1–1 | ngoặc kép `“/”` = **`8/8`** (`diff=0`), ngoặc đơn `‘/’` = **`95/95`** (`diff=0`), `bal=0/0`, ngoặc thẳng = `0`, lỗi vệ sinh/Hiến pháp = `0`.
- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`20.873` mệnh đề chuẩn** (tăng **`+1.342`** mệnh đề chuẩn mới trong Phiên 2H: `+341` Đợt 1 `dn33_b01..b04` + `+510` Đợt 2 `dn33_b05..b08` + `+340` Đợt 3 `dn34_b01..b04` + `+151` Đợt 4 `dn34_b05..b07`, từ mốc `19.531` cuối Phiên 2G). Tái chuẩn bị `DN 34` sau khi đồng bộ `DN 33` đã đạt **`287/894` (`32,1%`)** phân đoạn khớp nguyên văn TM liên kinh!
- **Xuất bản & Kiểm định Độc lập (`PUBLISH_DN_VAGGA3_AND_FULL_DN`):**
  - `Xuat_Ban_GD2_Truong_Bo\03_Pham_Pathika_DN24_34\`: **`11` bài (`DN 24`–`DN 34`), `71` tệp** (`11` Bilara JSON + `11` HTML Song ngữ + `22` Markdown AI + `22` Word DOCX đơn + `2` Word DOCX trọn bộ + `2` Mục lục `00_MUC_LUC_DN_PHAM3_PATHIKA.md/.html` + `BAO_CAO_KIEM_DINH_DN_PHAM3.md` `272.790` B).
  - `DN_Pham3_Pathika_Tron_Bo_Ban_Doc_Tinh_Gon.docx`: **`159.637` bytes** (`6.003` đoạn văn).
  - `DN_Pham3_Pathika_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx`: **`359.133` bytes** (`12.097` đoạn văn).
  - `Xuat_Ban_GD2_Truong_Bo\00_MUC_LUC_TONG_HOP_TRUONG_BO_KINH.md` (`20.237` B) & `.html` (`32.392` B): bao trọn **`34/34` bài Trường Bộ Kinh `DN 1`–`DN 34`** (`107` lô, `16.401` phân đoạn = Phẩm 1 `4.306` + Phẩm 2 `6.115` + Phẩm 3 `5.980`; **`219/219` liên kết tương đối hợp lệ**).
  - Số liệu kiểm định Phẩm 3 trong `BAO_CAO_KIEM_DINH_DN_PHAM3.md` (`42` lô `phase2f`–`phase2h`, `5.980` đoạn): Gate 2 `42/42` PASS (`0` lỗi cứng, `24` cảnh báo mềm), `126/126` Subagent `0%` nén ngữ cảnh, R1 nêu `630` phát hiện (`18H/213M/399L`), T2 `652` phán quyết (`409A/131M/112R`), `418` chú thích ngữ văn, `410` mục đối chiếu bản cũ HT. Thích Minh Châu.
  - `verify_publish.py --phase phase2_v3`: **PASS 100% (`0` lỗi)**.
- **Tổng tích lũy toàn dự án đến cuối Giai đoạn 2 (Phiên 2H):** **`183/183` lô `PUBLISHED`**, **`335/335` bài kinh `PUBLISHED`**, **`549/549` Subagent dịch/kiểm định (+ `1` Subagent xuất bản Phiên 2H) `0%` nén ngữ cảnh**, **`30.470` phân đoạn Bilara duy nhất đã xuất bản** (`GD0` + `GD1 Tiểu Bộ` + `GD2 Trường Bộ trọn 34/34 bài`), **`20.873` mệnh đề TM chuẩn**.

---

## 2. Các Hiệu Đính Ngữ Văn Trọng Yếu & Khóa Đồng Bộ Liên Kinh (`DN 33`–`DN 34`, Kế Thừa Sang `MN`)

### A. `DN 33` (*Kinh Phúng Tụng — Saṅgītisutta*, trọn bài `1.167` đoạn)
- **Mở đầu & dấu phụ Mahāsaṅgīti:** `Pāvā`, `Pāveyyakā Mallā`, tân hội trường `Ubbhataka`, vườn xoài của người thợ rèn `Cunda`, lời gọi `các Vāseṭṭha`, `Nigaṇṭha Nāṭaputta`, `khoảng năm trăm Tỷ-kheo` (`pañcamattehi bhikkhusatehi`), `Tôn giả Xá-lợi-phất` (`Sāriputta`), `bài kinh thứ mười` (`dasamaṁ`).
- **Phân cấp ngoặc 3 tầng toàn bài:** Đã chuẩn hóa 8 phân đoạn trong `dn33_b02` từ `“...”` về `‘...’` (tầng 2 bên trong lời thuyết của Tôn giả Xá-lợi-phất mở tại `dn33:1.7.2` và đóng tại `dn33:3.3.89`), giúp toàn bài đạt `“/”=15/15`, `‘/’=112/112`, `bal=0/0` (tầng 3 `“tôi là”` tại `2.2.106, 109, 111`).
- **Hiệu đính trọng tâm:**
  - `dn33:2.2.123, 2.2.126` (2 lỗi `HIGH`): sửa `akaṇhaṁ asukkaṁ nibbānaṁ abhijāyati` thành **`chứng đạt Niết-bàn không đen không trắng`** (tránh gán sai thể sai khiến “làm phát sinh Niết-bàn” cho pháp vô vi bất sinh).
  - `dn33:1.11.110`: khóa `Vô Thượng Điều Ngự Trượng Phu` (bỏ chữ “Sĩ” dư); `dn33:1.11.114`: `khéo thực hành` (đồng bộ DN 24/28); `dn33:1.11.123, 126`: `nandūpasecanaṁ` = `sự vui thích`; `dn33:3.1.4, 3.1.6`: `micchattā/sammattā` = `tà tánh/chánh tánh` (tránh lẫn `saddhamma`).
  - Thống nhất **`-vatthūni` = `duyên cớ`** cho cả 3 bộ 8 (`lười biếng`, `phát khởi tinh tấn`, `bố thí`); `dn33:3.2.83–91`: `niruddhā` = **`chấm dứt`** (phân biệt `nirodha` với `pahāna`).
  - Đồng bộ `abhijjhādomanassa` = **`tham lam và ưu phiền`**, `arūpabhavo` = `vô sắc hữu`, `sammutithero` = `theo quy ước`, `paññākkhandho` = `tuệ uẩn`, `subhakiṇhā` = `cõi Biến Tịnh`, `paṭighasaññā` = `tưởng chướng ngại`, `upavicārā` = `liên hệ đến`, `vigataṁ/vigate` = `đã tiêu tan`, khôi phục `natthi mātā, natthi pitā` (`3.2.64`) và phủ định `na uppanno` (`3.2.69`).

### B. `DN 34` (*Kinh Thập Thượng — Dasuttarasutta*, trọn bài `894` đoạn)
- **Mở đầu, tổng kết số học & Uddāna:** Bờ hồ `Gaggarā` tại thành `Campā`, `khoảng năm trăm Tỷ-kheo`, khóa tổng kết chuẩn **`10, 20, 30, 40, 50, 60, 70, 80, 90, 100 pháp`**, `ekādasamaṁ` (`thứ mười một`), `ekādasahi suttehi` (`mười một bài kinh`), `Pāthikavagga`/`Pāthikavaggapāḷi`, và câu kết trọn bộ **`Toàn bộ Trường Bộ Kinh được trang nghiêm với ba phẩm đến đây là viên mãn/kết thúc`** (`dn34:2.4.10–11`).
- **Khóa đồng bộ 10 vị ngữ toàn bài `DN 34`:** `bahukārā` (`có nhiều trợ ích`), `hānabhāgiyā` (**`thuộc phần suy giảm`**, 23/23), `ṭhitibhāgiyā` (**`thuộc phần an trú`**), `visesabhāgiyā` (**`thuộc phần thù thắng`**, 23/23), `nibbedhabhāgiyā` (**`thuộc phần thể nhập`**), `uppādetabbā` (**`cần làm cho sinh khởi`** — phân biệt sai khiến với nội động từ `uppajjati`).
- **Hiệu đính trọng tâm:**
  - `dn34:1.6.73`: `vāritagato` = `không phải đạt được do dụng công chế ngự, ngăn chặn`; `dn34:1.7.39+`: `āvuso` số ít = **`này Hiền giả`** (sửa số nhiều `này chư Hiền` khi gọi 1 vị Tỷ-kheo); `dn34:1.8.55`: `diṭṭhipaṭivedhe` = `việc thể nhập tri kiến` (bỏ chữ `chánh` ngoài Pāli).
  - `dn34:2.1.145–146` (`1H` *peyyāla* gốc): giữ nguyên văn rút gọn của Mahāsaṅgīti (không chèn bình giải vào chánh kinh) và ghi chú đầy đủ nghĩa phủ định `tathāgato ca loke anuppanno hoti` trong `philological_notes`.
  - `dn34:2.2.48–56`: đồng bộ `taṁ kutettha labbhā` khớp `dn33:3.2.15–23` & 7/8 chỗ `dn16`; `dn34:2.2.80–88`: đồng bộ `chấm dứt`; `dn34:2.3.114, 124`: khôi phục `aneke`; ghi chú typo nguồn Bilara `anāvilasaṅkappā` tại `dn34:2.3.90`.

---

## 3. Kế Hoạch Triển Khai Phiên Kế Tiếp (`phase3_01` — Khởi Động Giai Đoạn 3: Trung Bộ Kinh *Majjhima Nikāya*, `MN 1`–`MN 11`)

- **Phạm vi `phase3_01` (theo `campaign_queue.json`):** Tập 1 Căn Bản 50 Kinh (*Mūlapaṇṇāsa*) phần 1/5 — **`mn1..mn11` (`11` bài kinh, `1.924` phân đoạn Bilara)**.
- **Nguồn Pāli Mahāsaṅgīti sẵn sàng:** Cả **`152/152` tệp nguồn `mn*.json`** đã có sẵn tại `PALI_BILARA_CACHE\root\pli\ms\sutta\mn\`; `fetch_resources.py` sẽ tải JSON Sujato EN song song khi khởi chạy `--phase phase3_01`.
- **Hạ tầng cần khởi tạo đầu phiên `phase3_01`:**
  1. Khảo sát ranh giới `<h2>` / tiểu mục sạch cho `mn1`–`mn11` (chú ý `MN 10` *Satipaṭṭhānasutta* đối chiếu trực tiếp với `DN 22` để kế thừa tối đa TM chuẩn Trường Bộ!, `MN 9` *Sammādiṭṭhisutta*, `MN 1` *Mūlapariyāyasutta*, `MN 2` *Sabbāsavasutta*).
  2. Khai báo `PHASE3_SUTTAS` (11 bài `mn1`–`mn11`, và tạo khung dễ mở rộng cho `mn1`–`mn152`) và các lô nguyên tử `phase3_01` (mỗi lô `<= 190` đoạn, ~11–13 lô) trong `config.py`.
  3. Bổ sung quy tắc số học & dấu phụ danh từ riêng Mahāsaṅgīti của `MN 1`–`MN 11` vào `audit_gate.py`.
  4. Chạy `fetch_resources.py --phase phase3_01` và `prepare_batch.py --phase phase3_01`, thực thi đủ 7 Chốt chặn (T1 → `check_compaction.py` + Gate 1 + `--blind-r1` → R1-BLIND → `check_compaction.py` → T2 → `check_compaction.py` + Gate 2), đồng bộ `canonical_tm.json` (từ mốc **`20.873`** mệnh đề!) sau mỗi đợt.
  5. Mốc xuất bản chưa đặt ở `phase3_01` (`publish_milestone = null`; xuất bản trọn Tập 1 *Mūlapaṇṇāsa* `MN 1`–`MN 50` tại `phase3_05`). Khi hoàn tất `phase3_01`, ghi `HANDOFF_PHASE3_02.md` và chạy `auto_relay.py --handover --completed-phase phase3_01 --handoff-file HANDOFF_PHASE3_02.md`.

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (`phase3_01` — Trung Bộ Kinh `MN 1`–`MN 11`)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\HANDOFF_PHASE3_01.md và 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) để khởi động Giai đoạn 3 (Trung Bộ Kinh — Majjhima Nikāya), Phiên phase3_01 (mn1..mn11, 11 bài kinh, 1.924 phân đoạn): khảo sát ranh giới tiểu mục sạch và khai báo PHASE3_SUTTAS + các lô nguyên tử phase3_01 (<= 190 đoạn/lô) trong config.py, bổ sung quy tắc số học & dấu phụ danh từ riêng đặc thù MN 1–MN 11 vào audit_gate.py, chạy fetch_resources.py --phase phase3_01 và prepare_batch.py --phase phase3_01 (kế thừa canonical_tm.json 20.873 mệnh đề, đặc biệt MN 10 đối chiếu DN 22), thực thi đủ 7 Chốt chặn (T1–R1 mù–T2 + 2 Cổng cơ học + 0% nén ngữ cảnh), đồng bộ TM sau mỗi đợt, kiểm chứng khớp khóa 1–1 & cân bằng ngoặc toàn bài mn1–mn11, rồi khóa sổ sang HANDOFF_PHASE3_02.md qua auto_relay.py --handover.
```
