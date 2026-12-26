# HỒ SƠ KHÓA SỔ PHA `phase5_22` (`AN 10.224–AN 11.992-1151`) & TRỌN BỘ TĂNG CHI BỘ KINH (`GD5_AN`, `AN 1–11`) — BÀN GIAO PHA `phase6_01` (`HANDOFF_PHASE6_01.md`)

- **Ngày khóa sổ Pha `phase5_22` & Trọn bộ Tăng Chi Bộ Kinh (`GD5_AN`):** `2026-12-25`
- **Phiên thực hiện `phase5_22`:** `conversation://ce3ccc5f-4ff7-451c-9f86-dc0ea510e109` (`0%` nén ngữ cảnh; trọn vẹn `8/8` lô `an10_b46`, `an11_b01..an11_b07` + xuất bản trọn vẹn Tập 6 `AN 10–11` & Tổng Mục lục toàn bộ Tăng Chi Bộ Kinh trong một phiên điều phối liền mạch)
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Giai đoạn 5 — Pha `phase5_22` (`an10.224..an11.992-1151`, `45` tệp kinh, `8` lô nguyên tử, `1.156` phân đoạn Bilara):** **HOÀN TẤT KIỂM ĐỊNH & XUẤT BẢN 100%** (`8/8` lô `PUBLISHED`, `24/24` Subagent `0%` nén ngữ cảnh, `8/8` gói `R1-BLIND` xác minh mù tuyệt đối `B=0`, `0` lỗi cứng Gate 1 & Gate 2; `7` cảnh báo mềm `NEGATION_REVIEW` đều là dương tính giả đại từ `no` = *chúng con / của chúng con* ở `an11_b03` [6] và `an11_b05` [1], đã giải tỏa đủ `7/7` trong `audit_logs`).
- **Mốc Xuất bản `PUBLISH_AN_10_11_AND_FULL_AN`:** **ĐẠT 100% (`verify_publish.py --phase phase5_v6` → `0` lỗi)** — Tập 6 `AN 10–11` (`247` tệp kinh, `7.635` phân đoạn, `53` lô, `159/159` Subagent `0%` nén ngữ cảnh) xuất bản tại `Xuat_Ban_GD5_Tang_Chi_Bo\06_Chuong_10_11_Dasaka_Ekadasaka_Nipata_AN10_11`, cùng Tổng Mục lục trọn bộ Tăng Chi Bộ Kinh (`00_MUC_LUC_TONG_HOP_TANG_CHI_BO_KINH.md/.html`, `1.408` tệp Bilara = `9.557` bài kinh truyền thống, `41.843` phân đoạn, `2.846` liên kết tương đối đạt 100%).
- **Giai đoạn kế tiếp:** **Giai đoạn 6 (`GD6_THAG_THIG`) — Pha `phase6_01`: Trưởng Lão Tăng Kệ (*Theragāthā*) (`thag1.1..thag3.15`, `184` bài kệ, `2.177` phân đoạn Bilara)**.

---

## 1. Bảng Khóa Sổ Chi Tiết Pha `phase5_22` (`an10_b46`, `an11_b01..an11_b07` — Đã Kiểm Chứng & `PUBLISHED` 100%)

| Lô | Phạm vi kinh & Phẩm | Số đoạn | Trạng thái | Subagent `0%` Compact / Mù | R1-BLIND (`H/M/L/I`) | T2 Phán quyết (`A/M/R`) | Chỉnh sửa | Chú thích ngữ văn | Gate 2 (Cứng/Mềm) | SHA-256 (12 ký tự) |
|---|---|---:|---|---|---|---|---:|---:|---|---|
| `an10_b46` | `an10.224..an10.267-746` (Kết Phẩm 22 & Phẩm 23 *Rāgapeyyāla* — kết trọn *AN 10*) | 123 | `PUBLISHED` | 3/3 PASS / B=0 | 13 (`0H/0M/3L/10I`) | 13 (`9A/3M/1R`) | 9 | 9 | `0 / 0` | `5cb01d370b98` |
| `an11_b01` | `an11.1..an11.5` (Phẩm 1 *Nissayavagga* 1/2) | 175 | `PUBLISHED` | 3/3 PASS / B=0 | 8 (`0H/2M/2L/4I`) | 8 (`3A/0M/5R`) | 2 | 9 | `0 / 0` | `36e8258d12af` |
| `an11_b02` | `an11.6..an11.10` (Kết trọn Phẩm 1 *Nissayavagga* 2/2) | 175 | `PUBLISHED` | 3/3 PASS / B=0 | 12 (`0H/1M/4L/7I`) | 12 (`11A/1M/0R`) | 7 | 10 | `0 / 0` | `7f0c4c72260e` |
| `an11_b03` | `an11.11..an11.13` (Phẩm 2 *Anussativagga* 1/3) | 176 | `PUBLISHED` | 3/3 PASS / B=0 | 21 (`0H/7M/8L/6I`) | 21 (`15A/6M/0R`) | 28 | 10 | `0 / 6` | `72f1db1523fa` |
| `an11_b04` | `an11.14..an11.16` (Phẩm 2 *Anussativagga* 2/3 — *Subhūti*, *Mettā*, *Aṭṭhakanāgara*) | 134 | `PUBLISHED` | 3/3 PASS / B=0 | 13 (`0H/2M/5L/6I`) | 13 (`10A/3M/0R`) | 22 | 9 | `0 / 0` | `6f9c7c5a7ae6` |
| `an11_b05` | `an11.17..an11.21` (Kết trọn Phẩm 2 *Anussativagga* 3/3 — *Gopāla* & 4 *Samādhi*) | 170 | `PUBLISHED` | 3/3 PASS / B=0 | 8 (`0H/0M/4L/4I`) | 8 (`6A/1M/1R`) | 3 | 10 | `0 / 1` | `bc26c17806d7` |
| `an11_b06` | `an11.22-29..an11.502-981` (Trọn Phẩm 3 *Sāmaññavagga*, 12 tệp lược) | 143 | `PUBLISHED` | 3/3 PASS / B=0 | 8 (`0H/0M/2L/6I`) | 8 (`6A/1M/1R`) | 1 | 8 | `0 / 0` | `e251ac696fc1` |
| `an11_b07` | `an11.982..an11.992-1151` (Trọn Phẩm 4 *Rāgapeyyāla* — kết trọn *AN 11* & *Aṅguttara Nikāya*) | 60 | `PUBLISHED` | 3/3 PASS / B=0 | 7 (`0H/0M/2L/5I`) | 7 (`6A/0M/1R`) | 3 | 9 | `0 / 0` | `ee851989ce6c` |
| **TỔNG `phase5_22`** | **`an10.224..an11.992-1151` (`45` tệp kinh)** | **1.156** | **8/8 `PUBLISHED`** | **24/24 PASS / B=0** | **90** (`0H/12M/30L/48I`) | **90** (`66A/15M/9R`) | **75** | **74** | **`0 / 7`** | — |

- **Hậu kiểm đọc ngược toàn bài `phase5_22`:** `TOTAL_UNIQUE_SEGS=1.156/1.156`, `KD=[]`, `EMPTY=[]`, `BAD_Q=[]` (`diff=0/0` trên cả `45/45` tệp), `SQ=[]`, `BAD_CHAR=[]`, `PE_HITS=[]`, `AI_HITS=[]`, `TITLE_PARENS=[]`, `TITLE_DRIFT=[]` (sau khi đồng bộ `an11.2` và 5 nhan đề tệp lược `an10.225-228..an10.267-746` trong `config.py`).
- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`82.777` mệnh đề chuẩn** (tăng **`+488`** mệnh đề mới so với mốc `82.289` cuối `phase5_21`: `+300` Đợt 1 + `+188` Đợt 2).

---

## 2. Tổng Kết Trọn Bộ Giai Đoạn 5 — Tăng Chi Bộ Kinh (`GD5_AN`, `AN 1–11`, `9.557` Bài Kinh Truyền Thống)

| Tập | Phạm vi | Phiên | Số tệp Bilara | Số lô nguyên tử | Số đoạn Bilara | Thư mục xuất bản |
|---|---|---|---:|---:|---:|---|
| Tập 1 | `AN 1–AN 3` (*Ekaka–Duka–Tika Nipāta*) | `5.01–5.04` | 208 | 51 | 7.789 | `01_Chuong_1_3_Ekaka_Tika_Nipata_AN1_3` |
| Tập 2 | `AN 4` (*Catukkanipāta*) | `5.05–5.08` | 278 | 44 | 7.153 | `02_Chuong_4_Catukkanipata_AN4` |
| Tập 3 | `AN 5` (*Pañcakanipāta*) | `5.09–5.11` | 271 | 45 | 6.254 | `03_Chuong_5_Pancakanipata_AN5` |
| Tập 4 | `AN 6–AN 7` (*Chakka–Sattaka Nipāta*) | `5.12–5.15` | 226 | 49 | 6.687 | `04_Chuong_6_7_Chakka_Sattaka_Nipata_AN6_7` |
| Tập 5 | `AN 8–AN 9` (*Aṭṭhaka–Navaka Nipāta*) | `5.16–5.18` | 178 | 46 | 6.325 | `05_Chuong_8_9_Atthaka_Navaka_Nipata_AN8_9` |
| Tập 6 | `AN 10–AN 11` (*Dasaka–Ekādasaka Nipāta*) | `5.19–5.22` | 247 | 53 | 7.635 | `06_Chuong_10_11_Dasaka_Ekadasaka_Nipata_AN10_11` |
| **TỔNG `GD5_AN`** | **`AN 1–AN 11` (`9.557` bài kinh truyền thống)** | **`5.01–5.22`** | **1.408** | **288** | **41.843** | `Xuat_Ban_GD5_Tang_Chi_Bo` |

- **Kiểm định xuất bản Tập 6 & Toàn bộ `GD5_AN`:**
  - `AN_Tap6_Chuong_10_11_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx` (`15.765` đoạn văn).
  - `AN_Tap6_Chuong_10_11_Tron_Bo_Ban_Doc_Tinh_Gon.docx` (`8.130` đoạn văn).
  - `00_MUC_LUC_AN_TAP6_CHUONG_10_11.md/.html` & `BAO_CAO_KIEM_DINH_AN_TAP6.md`.
  - `00_MUC_LUC_TONG_HOP_TANG_CHI_BO_KINH.md/.html` (`1.408` tệp, `41.843` đoạn, `2.846` liên kết tương đối đạt 100%).
- **Tổng tích lũy toàn dự án đến cuối `phase5_22`:** **`996/996` lô `PUBLISHED`** (`0` lô tồn đọng, `0` lô chờ xuất bản) | **`3.713/3.713` tệp kinh `PUBLISHED`** | `2.988/2.988` Subagent `0%` nén ngữ cảnh!

---

## 3. Các Hiệu Đính Ngữ Văn Trọng Yếu Của `phase5_22` & Hạ Tầng Đã Cập Nhật

- **`config.py`:** Bổ sung `"an11"` vào `AN_NIPATA_NAMES`, `5` mục `AN_VAGGA_NAMES` (`an10` Phẩm 23 + `an11` Phẩm 1–4), `_AN_PHASE5_22_SPECS` (`45` tệp; đồng bộ `an11.2` = *Kinh Không Cần Khởi Ý* khớp `an10.2:0.3` và 5 nhan đề tệp lược `an10.225-228..an10.267-746`), `8` lô `an10_b46`, `an11_b01..an11_b07`, `AN_V6_UIDS` (`247`), `AN_V6_BATCH_IDS` (`53`).
- **`audit_gate.py`:** `NUMBER_RULES = 332` (`+5`: `cattārīsāya`/40, `ekādasānisaṁsā`/11, `nava suttasahassāni`/9.000, `bhiyyo pañcasatāni`/500, `sattapaññāsa`/57), `PROPER_NOUN_DIACRITICS = 1.815` (`+5`: `nissayavagga_an11`, `anussativagga_an11`, `ekādasakanipāta_an11`, `sāmaññavagga_an11`, `rāgapeyyāla_an11`, `0` self-hit); đã nới dòng 3077 (`ñātik`) để không chặn nhầm chính tả gốc MS `Nātika` (`an11.9:1.1`).
- **`publish_sutta.py` & `verify_publish.py`:** Mở rộng đầy đủ `phase5_v6` / `an_v6` (`PUBLISH_AN_V6_DIR`) và cập nhật `generate_gd5_master_index()` khép trọn cả 6 Tập Tăng Chi Bộ Kinh.
- **Hiệu đính tiêu biểu `phase5_22`:**
  - `an10.224`: sửa lỗi phủ định ngược ở bản cũ (`2.3..2.11`), tách đủ 4 chi (`samanuñño` = *tán thành*, `vaṇṇaṁ bhāsati` = *tán thán*), chốt số **40 pháp** (`cattārīsāya`); `an10.233-236:1.7` sửa số *mười* → **bốn mươi**.
  - `an10.238:1.3`: `vicchiddakasaññā` = *tưởng tử thi nứt toác* (đồng bộ `dn33`/`an1.483`/`sn46.60`); `an10.267-746:1.26–1.28`: kết trọn *Phẩm Lược Về Tham* / *Chương Mười Pháp*.
  - `an11.2:0.3`: đổi *Kinh Không Cần Tác Ý* → **`Kinh Không Cần Khởi Ý`** (đồng bộ `an10.2:0.3`, tránh đụng `manasikāra` = *tác ý*); `an11.3:4.3`: giữ `upanisasampannaṁ hoti` ngay tại `4.3`.
  - `an11.9`: giữ nhất quán **`Saddha`** theo MS (`Sandha` chỉ ghi trong chú thích dị bản) và khôi phục **`Nātika`** (`an11.9:1.1`); `an11.7` (*tưởng*) vs `an11.8` (*tác ý*) tách rạch ròi 0 lẫn `tùy niệm`.
  - `an11.11–13`: sửa 6 lượt `tesaṁ no ... viharataṁ` (*đối với chúng con là những người sống...*); phục hồi `samannāgatā tā devatā` tại `an11.12:5.11`.
  - `an11.14:5.1, 17.1`: chuyển `sātthaṁ sabyañjanaṁ` về bổ nghĩa *đời sống Phạm hạnh*; `an11.15`: đủ **11 lợi ích** từ tâm giải thoát; `an11.16:10.4`: sửa `ekādasa dvāraṁ` (*1 cửa* → **11 cánh cửa**); `an11.17` ↔ `an11.22-29`: khớp 1–1 11 chi người chăn bò với `MN 33:2.3`.
  - `an11.992-1151:3.1–3.6`: khôi phục kệ tổng kết **9.000 + 500 + 57 = 9.557 bài kinh** (*và thêm năm trăm bài nữa; cùng năm mươi bảy bài kinh*) và 2 dòng colophon kết trọn *Chương Mười Một Pháp* & *Tăng Chi Bộ Kinh*.

---

## 4. Kế Hoạch Triển Khai Pha `phase6_01` (Mở Đầu Giai Đoạn 6: *Theragāthā*, `thag1.1–thag3.15`)

- **Phạm vi từ `campaign_queue.json`:** `thag1.1..thag3.15` (**`184` bài kệ**, **`2.177` phân đoạn Bilara** — Phần 1/4 của Trưởng Lão Tăng Kệ *Theragāthā*).
- **Chặng xuất bản:** `publish_milestone = null` (các pha tiếp theo `phase6_02..phase6_04` hoàn tất *Theragāthā*, `phase6_05` hoàn tất *Therīgāthā* — kết thúc trọn chiến dịch 66 phiên!).
- **Các bước triển khai `phase6_01`:**
  1. Khảo sát cấu trúc Bilara `kn/thag/` (kiểm tra đường dẫn `pali_rel`, `html_rel`, `en_rel`, tệp tham khảo HT. Thích Minh Châu trong `VI_MD_ROOT`, cấu trúc kệ `verse-line`, tiêu đề `:0.1..0.4` & ranh giới các Phẩm/Nipāta `thag1` *Ekakanipāta*, `thag2` *Dukanipāta*, `thag3` *Tikanipāta*).
  2. Khai báo `PUBLISH_GD6_DIR` / `PUBLISH_THAG_DIR` (chuẩn hóa đặt tên theo mẫu `GD1–GD5`), `THAG_NIPATA_NAMES`, `THAG_VAGGA_NAMES`, `PHASE6_SUTTAS`, `PHASE6_BATCHES` (mỗi lô nguyên tử `<= 190–200` đoạn, sạch ranh giới Phẩm!) trong `config.py`.
  3. Bổ sung quy tắc số học & dấu phụ danh từ riêng chư vị Trưởng lão *Mahāsaṅgīti* đặc thù của `thag1.1..thag3.15` vào `audit_gate.py`.
  4. Chạy `fetch_resources.py --phase phase6_01` và `prepare_batch.py --phase phase6_01` (thừa kế **`82.777`** mệnh đề `canonical_tm.json`).
  5. Chạy đủ 7 Chốt chặn (`T1 → check_compaction + Gate 1 + --blind-r1 → R1-BLIND → check_compaction + B=0 → T2 → check_compaction + Gate 2`) theo từng đợt song song `3–5` lô; đồng bộ TM sau mỗi đợt; chú ý bảo tồn **nhạc điệu trang nghiêm, cô đọng của kệ thi (*gāthā*)** và chính xác 1–1 từng dòng kệ (`verse-line`), tránh diễn xuôi dài dòng làm mất chất kệ hoặc thêm bớt ý ngoài Pāli MS.
  6. Kiểm soát trần token `< 170k–190k` tokens (dùng `--mid-phase-handoff` nếu cần); khi 100% lô `phase6_01` đạt `AUDITED`, kiểm chứng đọc ngược toàn bộ `184` bài kệ, cập nhật `translation_state.json`, ghi `HANDOFF_PHASE6_02.md` rồi chạy `auto_relay.py --handover --completed-phase phase6_01 --handoff-file HANDOFF_PHASE6_02.md`.

---

## 5. Câu Lệnh Nối Mạch Cho Phiên Mới (Bắt Đầu Pha `phase6_01`)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\AUTO_RELAY_PROTOCOL.md, 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) và HANDOFF_PHASE6_01.md để khởi động Giai đoạn 6 — pha phase6_01 (Trưởng Lão Tăng Kệ / Theragāthā, thag1.1..thag3.15 — 184 bài kệ, 2.177 phân đoạn Bilara): khảo sát cấu trúc Bilara kn/thag/ và tài liệu đối chiếu HTMC, khai báo PUBLISH_GD6_DIR / PUBLISH_THAG_DIR, PHASE6_SUTTAS, PHASE6_BATCHES (<= 190–200 đoạn/lô, sạch ranh giới Phẩm) trong config.py, bổ sung quy tắc số học/danh từ riêng chư vị Trưởng lão vào audit_gate.py, chạy fetch_resources.py & prepare_batch.py (thừa kế 82.777 mệnh đề canonical_tm.json), thực thi đủ 7 Chốt chặn (T1–R1 mù tuyệt đối–T2 + Gate 1/2 + 0% nén ngữ cảnh) giữ chuẩn nhạc điệu kệ thi 1–1, đồng bộ TM sau mỗi đợt, kiểm chứng đọc ngược 184/184 bài kệ, cập nhật translation_state.json (AUDITED), ghi HANDOFF_PHASE6_02.md rồi chạy auto_relay.py --handover --completed-phase phase6_01 --handoff-file HANDOFF_PHASE6_02.md.
```
