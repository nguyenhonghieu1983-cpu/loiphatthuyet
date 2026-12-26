# HỒ SƠ KHÓA SỔ PHIÊN 1D-1 (KINH TẬP `Snp` PHẨM 1–3) & BÀN GIAO TRIỂN KHAI PHIÊN 1D-2 (`HANDOFF_PHASE1D2.md`)

- **Ngày khóa sổ Phiên 1D-1:** `2026-12-20`
- **Phiên thực thi Phiên 1D-1:** `conversation://6df7e006-ff98-4efd-b3df-015744255059`
- **Trạng thái Phiên 1D-1 (Kinh Tập `Sutta Nipāta` — Mở rộng pipeline trọn bộ 73 bài & Hoàn tất 7 Chốt chặn Phẩm 1–3: `Snp 1.1`–`Snp 3.12`):** **HOÀN TẤT 100% & ĐÃ HẬU KIỂM ĐỌC NGƯỢC TOÀN DIỆN (`22/22` lô `AUDITED`, `38/38` bài khớp khóa 1-1 `3.894/3.894` phân đoạn)**.

---

## 1. Mở Rộng Pipeline & Hạ Tầng Đã Hoàn Tất Cho Trọn Bộ Kinh Tập (`Snp`)

1. **`pali_translator_pipeline\config.py`:**
   - Khai báo `PUBLISH_SNP_DIR = PUBLISH_GD1_DIR / "05_Kinh_Tap_Snp"` và `SNP_VAGGA_NAMES` (5 Phẩm: *Uragavagga*, *Cūḷavagga*, *Mahāvagga*, *Aṭṭhakavagga*, *Pārāyanavagga*).
   - Đăng ký trọn bộ **73 bài Kinh Tập** (`PHASE1D_SUTTAS`: `snp1.1`–`snp5.19`, `5.765` phân đoạn Bilara), đối ánh 100% đường dẫn đối chiếu HT. Thích Minh Châu (lưu ý `snp5.18` và `snp5.19` cùng ánh xạ tệp `snp5.18-19_Ket_luan.md`).
   - Chia **32 lô nguyên tử** (`PHASE1D_BATCHES`: `snp_b01`–`snp_b32`, kích thước `85`–`237` đoạn/lô, bảo đảm 0% nén ngữ cảnh):
     - **Phiên 1D-1 (`phase1d1` — ĐÃ HOÀN TẤT 100%):** `22` lô (`snp_b01`–`snp_b22`), Phẩm 1–3 (`Snp 1.1`–`Snp 3.12`, `38` bài, `3.894` đoạn; riêng `snp3.9` chia 2 nửa `[0:142]` / `[142:None]` và `snp3.12` chia 2 nửa `[0:155]` / `[155:None]` tại ranh giới kệ/mục sạch).
     - **Phiên 1D-2 (`phase1d2` — ĐÃ TẠO SẴN GÓI LÔ):** `10` lô (`snp_b23`–`snp_b32`), Phẩm 4–5 (`Snp 4.1`–`Snp 5.19`, `35` bài, `1.871` đoạn).
2. **`pali_translator_pipeline\fetch_resources.py` & `prepare_batch.py`:**
   - Đã hỗ trợ `--phase phase1d` / `phase1d1` / `phase1d2`, đã tải và lưu đệm cục bộ **73/73** tệp Pāli Mahāsaṅgīti, HTML và Sujato EN (`5.765` đoạn), đồng thời tạo sẵn đầy đủ `10/10` gói lô `snp_b23`–`snp_b32` (đã cập nhật khớp TM mới nhất sau Phiên 1D-1!).
3. **`pali_translator_pipeline\audit_gate.py`:**
   - Bổ sung chốt số học `Snp`: `aḍḍhateḷasehi bhikkhusatehi` (`1.250` vị Tỷ-kheo), `tīṇi māṇavakasatāni` (`300` thanh niên).
   - Bổ sung `21` chốt dấu phụ danh từ riêng đặc thù *Sutta Nipāta* (`Bhāradvāja`, `Āḷavaka`, `Sūciloma`, `Rāhula`, `Vaṅgīsa`, `Māgha`, `Vāseṭṭha`, `Kokālika`, `Nālaka`, `Māgaṇḍiya`, `Pasūra`, `Sātāgira`, `Bāvarī`, `Puṇṇaka`, `Piṅgiya`, `Mogharāja`, `Posāla`, `Bhadrāvudha`, `Upasīva`, `Mettagū`, `Jatukaṇṇi`).
   - Tinh chỉnh regex từ nối AI `Hơn nữa,` chỉ bắt vị trí đầu mệnh đề/câu `(?:^|[.!?;:“‘\"—]\s*)Hơn\s+nữa,` để không báo nhầm phó từ so sánh tiếng Việt tự nhiên (`nhiều hơn nữa`, `lâu hơn nữa` dịch từ `bhiyyo`).

---

## 2. Tổng Kết Thành Quả Phiên 1D-1 (Đã Hậu Kiểm Đọc Ngược 100%)

- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`).
- **Quy mô hoàn tất Phiên 1D-1:**
  - **Phẩm 1: Phẩm Rắn (`Uragavagga`, `Snp 1.1`–`Snp 1.12`, 12 bài, 1.060 đoạn):** `snp_b01`–`snp_b06` (`6/6` lô `AUDITED`).
  - **Phẩm 2: Phẩm Nhỏ (`Cūḷavagga`, `Snp 2.1`–`Snp 2.14`, 14 bài, 874 đoạn):** `snp_b07`–`snp_b10` (`4/4` lô `AUDITED`).
  - **Phẩm 3: Phẩm Lớn (`Mahāvagga`, `Snp 3.1`–`Snp 3.12`, 12 bài, 1.960 đoạn):** `snp_b11`–`snp_b22` (`12/12` lô `AUDITED`).
  - **Tổng Phiên 1D-1:** **38 bài kinh / 22 lô nguyên tử / `3.894` phân đoạn Bilara** (đã kiểm chứng nối nguyên bài `38/38` khớp khóa 1-1 tuyệt đối, gồm 2 bài tách đôi `snp3.9` và `snp3.12`).
- **Kỷ luật 7 Chốt chặn & `0%` Nén ngữ cảnh:**
  - **22/22 lô** (**66/66 Subagent `T1–R1 mù–T2`**) đạt **`0%` nén ngữ cảnh** (`t1_compaction_ok`, `r1_compaction_ok`, `t2_compaction_ok` đều `True` trong `translation_state.json`), **`0` lỗi cứng Gate 1 & Gate 2**, khớp 100% `final_sha256`.
  - Giám định viên mù **`R1-BLIND`** nêu **`364`** phát hiện ngữ văn, cú pháp & thi pháp kệ (`27` HIGH, `167` MEDIUM, `170` LOW).
  - Phân xử viên **`T2`** thực hiện **`498`** phán quyết (**`258` ACCEPTED + `183` MODIFIED = `441`** hiệu đính/đồng bộ, **`57` REJECTED** có dẫn chứng TM khóa cứng/ngữ căn Pāli/cảnh báo giả đại từ enclitic `no`), biên soạn **`342` chú thích ngữ văn học** (`philological_notes`) và **`520` ghi chú đối chiếu** (`diff_notes`) với bản cố HT. Thích Minh Châu.
- **Đồng bộ xuyên Tiểu Bộ Kinh (`canonical_tm.json`):**
  - Đồng nhất 100% các kinh/kệ song hành đã xuất bản: `Snp 1.8 Mettasutta` ↔ `Kp 9`, `Snp 2.1 Ratanasutta` ↔ `Kp 6`, `Snp 2.4 Maṅgalasutta` ↔ `Kp 5`, và trọn 27 kệ `Snp 3.9 Vāseṭṭhasutta` ↔ `Dhp 26 Brāhmaṇavagga`.
  - **`canonical_tm.json`:** tăng từ `5.637` lên **`8.403` mệnh đề chuẩn** (**`+2.766`** mệnh đề mới từ Phẩm 1–3 *Kinh Tập*).
- **Tổng tích lũy toàn dự án (GĐ 0 + Phiên 1A + Phiên 1B + Phiên 1C + Phiên 1D-1):**
  - **267 bài/phẩm độc lập** đã kiểm định/xuất bản (`DN 1`, `SN 56.11`, `Kp` 9, `Dhp` 26, `Ud` 80, `Iti` 112, `Snp` Phẩm 1–3: 38 bài), **`12.860` phân đoạn Bilara độc lập**, **70/70 lô**, **210/210 Subagent `0%` nén ngữ cảnh**.

---

## 3. Lộ Trình Phiên 1D-2 (Hoàn Tất Trọn Bộ Kinh Tập `Snp` & Chốt Sổ Giai Đoạn 1)

1. **Thực thi 7 Chốt chặn cho Phẩm 4–5 (`Snp 4.1`–`Snp 5.19`, 35 bài, 1.871 đoạn, 10 lô `snp_b23`–`snp_b32` đã chuẩn bị sẵn gói lô):**
   - **Phẩm 4: Phẩm Tám (`Aṭṭhakavagga`, 16 bài, 920 đoạn — 5 lô `snp_b23`–`snp_b27`):** đặc biệt chú trọng lớp ngôn ngữ Pāli cổ điển cực hàm súc (các thuật ngữ *diṭṭhi*, *saññā*, *papañca*, *muni*, *sīmātiga*, *attadaṇḍa*, *nāmarūpa*, *vedagū*).
   - **Phẩm 5: Phẩm Đường Đến Bờ Kia (`Pārāyanavagga`, 19 bài, 951 đoạn — 5 lô `snp_b28`–`snp_b32`):** *Vatthugāthā* (`Snp 5.1`, 233 đoạn) + 16 Câu hỏi của 16 thanh niên Bà-la-môn đệ tử đạo sĩ `Bāvarī` (`Snp 5.2`–`Snp 5.17`) + *Pārāyanatthutigāthā* & *Pārāyanānugītigāthā* (`Snp 5.18`–`Snp 5.19`; lưu ý hai bài cuối này bản cũ gộp chung trong `snp5.18-19_Ket_luan.md`).
2. **Đồng bộ `canonical_tm.json`** sau khi hoàn tất Phẩm 4 và Phẩm 5.
3. **Mở rộng `publish_sutta.py` & `verify_publish.py` để xuất bản và hậu kiểm toàn diện Giai đoạn 1:**
   - Xuất bản trọn bộ **73 bài Kinh Tập (`Snp 1.1`–`Snp 5.19`)** vào `Xuat_Ban_GD1_Tieu_Bo\05_Kinh_Tap_Snp\` (gồm `Bilara_JSON\`, `HTML_Song_Ngu\`, `Word_DOCX\`, `Markdown_AI\`, sách Word trọn bộ `Snp_Tron_Bo_Song_Ngu_Pali_Viet.docx` & `Snp_Tron_Bo_Thuan_Viet.docx`, `00_MUC_LUC_SNP.html` & `00_MUC_LUC_SNP.md`).
   - Xuất bản **Báo cáo kiểm định Phiên 1D (`BAO_CAO_KIEM_DINH_PHIEN_1D_SNP.md`)** và **Mục lục Tổng hợp Giai đoạn 1 (`00_MUC_LUC_TONG_HOP_GD1_TIEU_BO.html` & `.md` — trọn bộ 300 bài Tập I Tiểu Bộ Kinh: `Kp` 9 + `Dhp` 26 + `Ud` 80 + `Iti` 112 + `Snp` 73)** tại `Xuat_Ban_GD1_Tieu_Bo\`.
   - Chạy **`verify_publish.py --phase all`** đọc ngược 100% toàn bộ hệ thống xuất bản (Pilot GĐ 0 + Phiên 1A + 1B + 1C + 1D) và khóa sổ sang Giai đoạn 2 (`HANDOFF_PHASE2.md`).

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (Bắt Đầu Phiên 1D-2)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\HANDOFF_PHASE1D2.md và 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) để hoàn tất Phiên 1D-2 của Giai đoạn 1 tại pali_translator_pipeline\: thực thi đủ 7 Chốt chặn (3 Agent T1–R1 mù–T2 + 2 Cổng cơ học + 0% nén ngữ cảnh) cho 10 lô còn lại của Kinh Tập Phẩm 4–5 (snp_b23–snp_b32, Snp 4.1–Snp 5.19, 35 bài, 1.871 đoạn), đồng bộ canonical_tm.json, mở rộng publish_sutta.py & verify_publish.py để xuất bản trọn bộ 73 bài Kinh Tập vào Xuat_Ban_GD1_Tieu_Bo\05_Kinh_Tap_Snp\ cùng Mục lục Tổng hợp Giai đoạn 1 (300 bài Tiểu Bộ Kinh Tập I) và Báo cáo kiểm định Phiên 1D, chạy verify_publish.py --phase all PASS 100% rồi khóa sổ sang HANDOFF_PHASE2.md.
```
