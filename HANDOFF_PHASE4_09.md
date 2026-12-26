# HỒ SƠ KHÓA SỔ PHA `phase4_08` (`SN 21.1`–`SN 21.12` + `PUBLISH_SN_VAGGA2`) — BÀN GIAO PHIÊN `phase4_09` (`HANDOFF_PHASE4_09.md`)

- **Ngày khóa sổ `phase4_08`:** `2026-12-22`
- **Phiên thực hiện `phase4_08`:** `conversation://58d34399-9e53-4177-a33e-27a7e55e6157`
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Giai đoạn 4 — Phiên `phase4_08` (`SN 21.1`–`SN 21.12`, phần 4/4 kết Tập 2 Thiên Nhân Duyên *Nidānavagga*, `SN 12`–`SN 21`: trọn bộ *Bhikkhusaṁyutta* `SN 21`; `12` bài kinh, `2` lô nguyên tử, `309` phân đoạn Bilara):** **HOÀN TẤT, KIỂM ĐỊNH & XUẤT BẢN 100%** (`2/2` lô `PUBLISHED`, `12/12` bài kinh `PUBLISHED`, `6/6` Subagent T1–R1–T2 + chính phiên điều phối đều **`0%` nén ngữ cảnh**, `2/2` gói `R1-BLIND` xác minh mù tuyệt đối **`B=0`** trên `transcript.jsonl`, `0` lỗi cứng và `1` cảnh báo mềm dương tính giả hợp lệ tại `sn21.6:1.5` trên Gate 2 đã giải trình đầy đủ, `SN21 TITLE_DIFFS = 0`).
- **Mốc xuất bản bắt buộc `PUBLISH_SN_VAGGA2`:** **HOÀN TẤT & KIỂM ĐỊNH ĐỘC LẬP 100% (`0` lỗi)** — đã xuất bản trọn bộ **Tập 2 Thiên Nhân Duyên (*Nidānavagga*, `SN 12`–`SN 21`, `248` bài kinh, `6.810` phân đoạn Bilara, `48` lô nguyên tử, `144/144` Subagent `0%` nén ngữ cảnh)** vào `Xuat_Ban_GD4_Tuong_Ung_Bo\02_Thien_Nhan_Duyen_Nidanavagga_SN12_21\` và cập nhật Mục lục Tổng hợp Giai đoạn 4 (`519` bài Tập 1+2, `14.529` phân đoạn Bilara, `1.048` liên kết tương đối đã kiểm chứng 100%).

---

## 1. Bảng Khóa Sổ Chi Tiết Pha `phase4_08` (`SN 21.1`–`SN 21.12` — Đã Xuất Bản 100%)

| Lô | Phạm vi kinh | Số đoạn | Trạng thái | Subagent `0%` Compact / Mù | R1-BLIND (`H/M/L`) | T2 Phán quyết (`A/M/R`) | Chú thích ngữ văn | Gate 2 (Cứng/Mềm) | SHA-256 (12 ký tự) |
|---|---|---:|---|---|---|---|---:|---|---|
| `sn21_b01` | SN 21.1–21.6 Phẩm 1 *Bhikkhuvagga* (1/2: *Kolita* đến *Lakuṇḍakabhaddiya*) | 154 | `PUBLISHED` | 3/3 PASS / B=0 | 26 (`0H/5M/21L`) | 26 (`18A/7M/1R`) | 10 | `0 / 1`* | `b2bd772c60d8` |
| `sn21_b02` | SN 21.7–21.12 Phẩm 1 *Bhikkhuvagga* (2/2: *Visākha* đến *Thân Hữu*, kết *Bhikkhusaṁyutta* & *Nidānavagga*) | 155 | `PUBLISHED` | 3/3 PASS / B=0 | 18 (`0H/4M/14L`) | 18 (`12A/3M/3R`) | 10 | `0 / 0` | `56cd552d2fa8` |
| **TỔNG `phase4_08`** | **`SN 21.1`–`SN 21.12` (`12` bài kinh)** | **309** | **2/2 `PUBLISHED`** | **6/6 PASS / B=0** | **44** (`0H/9M/35L`) | **44** (`30A/10M/4R`) | **20** | **`0 / 1`*** | — |

*\*Ghi chú 1 cảnh báo mềm dương tính giả hợp lệ trên Gate 2:* `sn21_b01` (`sn21.6:1.5`, `NEGATION_REVIEW`): tiểu từ nghi vấn hậu trí Pāli `no` (< `nu`) trong `passatha no tumhe`, không phải từ phủ định; đã giải trình trong `audit_logs\sn21_b01_audit_log.json`.

- **Chi tiết kết quả xuất bản Tập 2 Thiên Nhân Duyên (*Nidānavagga*, `SN 12`–`SN 21`):**
  - Thư mục: `Xuat_Ban_GD4_Tuong_Ung_Bo\02_Thien_Nhan_Duyen_Nidanavagga_SN12_21\`
  - Thành phẩm đã kiểm chứng độc lập bằng `verify_publish.py --phase phase4_v2` (**0 lỗi**):
    - `Bilara_JSON\` (`248` tệp), `HTML_Song_Ngu\` (`248` tệp), `Word_DOCX\` (`496` tệp), `Markdown_AI\` (`496` tệp)
    - `SN_Tap2_Thien_Nhan_Duyen_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx` (`296.814B`, `14.168` đoạn đã đọc kiểm tra ngược)
    - `SN_Tap2_Thien_Nhan_Duyen_Tron_Bo_Ban_Doc_Tinh_Gon.docx` (`132.818B`, `7.307` đoạn đã đọc kiểm tra ngược)
    - `00_MUC_LUC_SN_TAP2_THIEN_NHAN_DUYEN.html` (`55.449B`) & `.md` (`61.081B`)
    - `BAO_CAO_KIEM_DINH_SN_TAP2.md` (`582.722B`, đủ `48/48` lô, `0` ô lý do trống)
  - Mục lục Tổng hợp Giai đoạn 4: `00_MUC_LUC_TONG_HOP_TUONG_UNG_BO_KINH.html` & `.md` (`519` bài Tập 1+2, `14.529` phân đoạn Bilara, `1.048` liên kết tương đối đã kiểm chứng 100%).
- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`45.971` mệnh đề chuẩn** (tăng **`+190`** mệnh đề mới từ mốc `45.781` cuối `phase4_07`).
- **Chính phiên điều phối `58d34399-9e53-4177-a33e-27a7e55e6157`:** `PASS (0% COMPACTION) | lines=107`.
- **Tổng tích lũy toàn dự án đến cuối `phase4_08`:** **`502/502` lô (`502 PUBLISHED`, `0 AUDITED`)**, **`1.006/1.006` bài kinh (`1.006 PUBLISHED`, `0 AUDITED`)**, **`72.194` phân đoạn Bilara**, **`1.506/1.506` Subagent T1–R1–T2 `0%` nén ngữ cảnh**, **`45.971` mệnh đề TM chuẩn**.

---

## 2. Hạ Tầng Đã Cập Nhật & Các Hiệu Đính Trọng Yếu (`SN 21.1`–`SN 21.12` + `PUBLISH_SN_VAGGA2`)

### A. Hạ tầng pipeline đã cập nhật trong `phase4_08`
- `config.py`:
  - Mở rộng `SN_SAMYUTTA_NAMES` thêm `sn21` (*Bhikkhusaṁyutta*) và `SN_VAGGA_NAMES` thêm `("sn21", "1. Bhikkhuvagga")`.
  - Khai báo `_SN_PHASE4_08_SPECS` (`12` bài kinh, khớp `12/12` tệp HTMC) và `2` lô nguyên tử `sn21_b01` (`154` đoạn) & `sn21_b02` (`155` đoạn) với `phase="phase4_08"`.
  - Đồng bộ nhan đề chuẩn theo hậu kiểm T2: `sn21.10` → **`Kinh Theranāmaka`** (`SN21 TITLE_DIFFS = 0`).
  - Khai báo `SN_V2_UIDS` (`248` bài) và `SN_V2_BATCH_IDS` (`48` lô).
- `audit_gate.py`:
  - Thêm `9` quy tắc dấu phụ MS mới cho `sn21` (`bhikkhusaṁyutt`, `kolit`, `upatis`, `sujāt`, `pañcālaputt`, `theranām`, `mahākappin`, `kappin`, `ghaṭasutt`; **`SELF-MATCHES: 0`**; tổng `NUMBER_RULES = 254`, `PROPER_NOUN_DIACRITICS = 669`).
- `publish_sutta.py` & `verify_publish.py`:
  - Mở rộng đầy đủ nhánh `phase4_v2` / `sn_v2` (`export_book_bundle`, `generate_phase4_v2_report`, `generate_gd4_master_index`, và kiểm chứng độc lập `verify_publish.py --phase phase4_v2`).
  - Ghi nhận: trong `75` khác biệt tiêu đề phụ lịch sử ở Tập 2 (đều từ `phase4_05`, ví dụ `sn12.1–12.3` `1. Phẩm Chư Phật` vs `Phẩm 1: Phẩm Chư Phật (Buddhavagga)`), giữ nguyên bất biến SHA-256 các lô đã khóa; riêng `sn21` đạt `TITLE_DIFFS = 0`.

### B. Lỗi `MEDIUM` do `R1-BLIND` bắt mù & các phán quyết T2 trọng yếu
- `sn21_b01`:
  - `sn21.1:3.4` & `sn21.2:2.3` (`ACCEPTED`): đổi `āvuso` từ số ít `Này Hiền giả` sang số nhiều `Này chư Hiền` vì Tôn giả Đại Mục-kiền-liên và Xá-lợi-phất vẫn đang thuyết trước toàn thể hội chúng.
  - `sn21.2:3.5` & `sn21.2:3.6` (`MODIFIED`): gỡ cặp ngoặc kép thừa T1 tự chèn, khớp 1–1 nguyên bản Mahāsaṅgīti (5 cặp ngoặc kép, giữ ngoặc đơn đóng cuối `3.5` và ngoặc kép đóng cuối `3.7`).
  - `sn21.4:5.3` (`ACCEPTED`): nối trực tiếp phân từ thụ động tương lai `Nibbānaṁ adhigantabbaṁ` với cặp phủ định `Nayidaṁ ... nayidaṁ ...` ở `5.1–5.2`.
  - `sn21.1:1.2` (`REJECTED`): giữ `Anāthapiṇḍika` theo 75/81 lượt kho chuẩn SN và TM hiện hành.
- `sn21_b02`:
  - `sn21.7:5.2` (`ACCEPTED`): làm rõ cấu trúc `missaṁ bālehi paṇḍitaṁ` tránh hiểu nhầm chữ `lẫn`.
  - `sn21.9:1.4` (`MODIFIED`): chuẩn hóa sắc thái `vācāyasannitodakena sañjambharimakaṁsu` (dành `đâm thọc` cho `pisuṇāvācā` trong kho Nikāya Việt dịch).
  - `sn21.10:0.3` (`ACCEPTED`): đổi nhan đề `Kinh Tên Trưởng Lão` → **`Kinh Theranāmaka`** đồng bộ phong cách giữ tên Pāli chuẩn dấu phụ.
  - `sn21.12:3.3` (`MODIFIED`): bảo toàn nội động từ `sameti` (`saṁ + √i`).
  - `sn21.8:1.5`, `sn21.9:3.3`, `sn21.11:4.3` (`REJECTED`): bảo toàn công thức TM khóa cứng (`sn3.24/25`, `iti13`, `dhp387:3`).

---

## 3. Kế Hoạch Triển Khai Phiên Kế Tiếp (`phase4_09` — Mở Đầu Tập 3 *Khandhavagga*)

- **Phạm vi `phase4_09` (theo `campaign_queue.json`):** Phần **1/4** của Tập 3 **Thiên Uẩn (*Khandhavagga*, `SN 22`–`SN 34`)** — **`sn22.1..sn22.69` (`69` bài kinh, `2.179` phân đoạn Bilara)**.
- **Tài nguyên Bilara cục bộ:** Đã xác minh đủ **`69/69`** tệp (`missing_bilara = []`).
- **Mốc xuất bản:** `publish_milestone = null` (sẽ xuất bản trọn Tập 3 khi hoàn tất `phase4_12`).
- **Các bước bắt buộc khi bắt đầu `phase4_09`:**
  1. Đọc `AUTO_RELAY_PROTOCOL.md`, `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`), `HANDOFF_PHASE4_09.md`, và mục `phase4_09` trong `campaign_queue.json`.
  2. Khảo sát ranh giới phẩm/bài cho `sn22.1..sn22.69` (*Khandhasaṁyutta*), mở rộng `SN_SAMYUTTA_NAMES` (`sn22`), `SN_VAGGA_NAMES`, `_SN_PHASE4_09_SPECS` (đối chiếu đủ `69` tệp HTMC trong `03_Tuong_Ung_Bo_SN/SN22/`), và chia các lô nguyên tử (`<= 190`–`200` đoạn/lô, không cắt ngang bài) với `phase="phase4_09"` trong `config.py`.
  3. Bổ sung quy tắc số học/dấu phụ MS đặc thù *Khandhasaṁyutta* vào `audit_gate.py` (`SELF-MATCHES: 0`).
  4. Chạy `fetch_resources.py --phase phase4_09` và `prepare_batch.py --phase phase4_09` (kế thừa **`45.971` mệnh đề TM chuẩn**).
  5. Chạy đủ 7 Chốt chặn theo đợt song song `3–5` lô (`T1 → check_compaction + Gate 1 + --blind-r1 → R1-BLIND B=0 → check_compaction → T2 → check_compaction + Gate 2 → run_status.py --sync-tm` sau mỗi đợt và tái chuẩn bị gói cho các lô lặp công thức ngũ uẩn!).
  6. Kiểm chứng đọc ngược trọn `69/69` bài (`2.179` đoạn), cập nhật `translation_state.json`, ghi `HANDOFF_PHASE4_10.md` và chạy `auto_relay.py --handover --completed-phase phase4_09 --handoff-file HANDOFF_PHASE4_10.md`.

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (`phase4_09` — `sn22.1..sn22.69`)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\HANDOFF_PHASE4_09.md và 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) để thực thi Giai đoạn 4 — Tương Ưng Bộ Kinh (Saṁyuttanikāya), Tập 3 Thiên Uẩn (Khandhavagga, SN 22–34), Phiên phase4_09 (sn22.1..sn22.69, 69 bài kinh, 2.179 phân đoạn Bilara): mở rộng config.py (sn22 + các lô nguyên tử <= 190–200 đoạn) và audit_gate.py (SELF-MATCHES: 0), chạy fetch_resources.py & prepare_batch.py --phase phase4_09 (kế thừa canonical_tm.json 45.971 mệnh đề), thực thi đủ 7 Chốt chặn (T1–R1 mù B=0–T2 + 2 Cổng cơ học + 0% nén ngữ cảnh), đồng bộ TM sau mỗi đợt, kiểm chứng đọc ngược 69/69 bài, rồi khóa sổ sang HANDOFF_PHASE4_10.md qua auto_relay.py --handover.
```
