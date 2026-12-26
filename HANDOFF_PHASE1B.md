# HỒ SƠ KHÓA SỔ PHIÊN 1A (KP & DHP) & BÀN GIAO TRIỂN KHAI PHIÊN 1B (`HANDOFF_PHASE1B.md`)

- **Ngày khóa sổ Phiên 1A:** `2026-12-20`
- **Phiên thực thi Phiên 1A:** `conversation://9e1fe3d5-95bd-4e06-8b79-3556c8b44a27`
- **Trạng thái Phiên 1A (Kinh Tiểu Tụng `Kp` + Kinh Pháp Cú `Dhp`):** **HOÀN TẤT 100% & ĐÃ HẬU KIỂM ĐỌC NGƯỢC TOÀN DIỆN (`verify_publish.py --phase all` PASS)**.

---

## 1. Tổng Kết Thành Quả Phiên 1A (Tích Lũy Toàn Dự Án)

- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`) + `pali_translator_pipeline\audit_gate.py` (đã mở rộng chốt chặn cứng ký tự lỗi ETH `Ð` U+00D0, dấu phụ `Sāvatthī`/`Anāthapiṇḍika`/`Vesālī`/`Maṭṭhakuṇḍalī`, con số `dvattiṁsa`/`vassasataṁ`, tách `Yama` Diêm Vương khỏi `Yāmā`).
- **Quy mô Phiên 1A hoàn tất:**
  - **Kinh Tiểu Tụng (`Kp`):** Trọn bộ **9 bài kinh** (`kp1`–`kp9`), **368 phân đoạn** Bilara (`2` lô nguyên tử: `kp_b01`, `kp_b02`).
  - **Kinh Pháp Cú (`Dhp`):** Trọn bộ **26 phẩm (423 bài kệ)** (`dhp1-20`..`dhp383-423`), **2.234 phân đoạn** Bilara (`10` lô nguyên tử: `dhp_b01`..`dhp_b10`).
  - **Tổng Phiên 1A:** **35 tệp kinh/phẩm**, **2.602 phân đoạn**, **12/12 lô** vượt đủ 7 Chốt chặn (**36/36 Subagent `T1–R1 mù–T2` đạt `0%` nén ngữ cảnh**, **`0` lỗi cứng Gate 1 & Gate 2**, R1 mù nêu **301** phát hiện → T2 phân xử chấp thuận/hiệu đính **293** điểm).
- **Tổng tích lũy toàn dự án (GĐ 0 + Phiên 1A):** **38 kinh/phẩm**, **3.349 phân đoạn Bilara**, **18/18 lô**, **54/54 Subagent `0%` nén ngữ cảnh**, **`2.434` mệnh đề chuẩn** trong `canonical_tm.json`.

---

## 2. Thư Mục Xuất Bản Phiên 1A Đã Nghiệm Thu

Lưu tại `g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\Xuat_Ban_GD1_Tieu_Bo\`:
1. **`01_Kinh_Tieu_Tung_Kp\`**:
   - `00_MUC_LUC_KP.html` & `00_MUC_LUC_KP.md`
   - Sách Word trọn bộ: `Kp_Tron_Bo_Song_Ngu_Pali_Viet.docx` (787 đoạn) & `Kp_Tron_Bo_Thuan_Viet.docx` (387 đoạn)
   - `Bilara_JSON\`, `HTML_Song_Ngu\` (có điều hướng Bài trước/Bài sau/Mục lục + đối chiếu HT. Minh Châu + Sepia/Sáng/Tối), `Word_DOCX\`, `Markdown_AI\` (đủ 9 bài).
2. **`02_Kinh_Phap_Cu_Dhp\`**:
   - `00_MUC_LUC_DHP.html` & `00_MUC_LUC_DHP.md`
   - Sách Word trọn bộ: `Dhp_Tron_Bo_Song_Ngu_Pali_Viet.docx` (4.667 đoạn) & `Dhp_Tron_Bo_Thuan_Viet.docx` (2.287 đoạn)
   - `Bilara_JSON\`, `HTML_Song_Ngu\`, `Word_DOCX\`, `Markdown_AI\` (đủ 26 phẩm).
3. **Báo cáo kiểm định & đối chiếu ngữ văn học:** `BAO_CAO_KIEM_DINH_PHIEN_1A_KP_DHP.md`.

---

## 3. Lộ Trình Kế Tiếp — Phiên 1B (Kinh Phật Tự Thuyết `Ud`)

- **Phạm vi Phiên 1B:** **79 bài kinh còn lại** của **Kinh Phật Tự Thuyết (`Ud 1.2` – `Ud 8.10`, `2.656` phân đoạn Bilara)**, kết hợp kế thừa bài **`Ud 1.1` (`25` đoạn)** đã xuất bản & kiểm định tại GĐ 0 để xuất bản trọn bộ **80 bài / 8 phẩm Kinh Phật Tự Thuyết (`Ud`, `2.681` phân đoạn)** vào `Xuat_Ban_GD1_Tieu_Bo\03_Kinh_Phat_Tu_Thuyet_Ud\`.
- **Khuyến nghị chia lô nguyên tử Phiên 1B:** Khoảng `12–13` lô nguyên tử (`~200–240` đoạn/lô, ghép trọn bài theo từng Phẩm `vagga1`..`vagga8`, không cắt lẻ bài ngắn), dùng lại nguyên kiến trúc đa-tác tử `pali_t1_translator` → `Gate 1` → `pali_r1_blind_auditor` → `pali_t2_adjudicator` → `Gate 2` + `check_compaction.py` (`0%` compaction).
- **Sau Phiên 1B:**
  - **Phiên 1C:** Trọn bộ **Kinh Phật Thuyết Như Vậy (`Iti` — 112 bài)**.
  - **Phiên 1D:** Trọn bộ **Kinh Tập (`Snp` — 73 bài)** + Xuất bản Mục lục tổng hợp Giai đoạn 1 (`KN` Tập I trọn bộ 300 bài).

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (Bắt Đầu Phiên 1B)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\HANDOFF_PHASE1B.md và 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) để mở rộng pipeline tại pali_translator_pipeline\ sang Phiên 1B của Giai đoạn 1: dịch, kiểm định đủ 7 Chốt chặn (3 Agent T1–R1 mù–T2 + 2 Cổng cơ học + 0% nén ngữ cảnh) cho 79 bài còn lại của Kinh Phật Tự Thuyết (Ud 1.2–Ud 8.10, 2.656 đoạn), kết hợp kế thừa Ud 1.1 đã nghiệm thu tại GĐ 0 để xuất bản Song ngữ Pāli–Việt trọn bộ 80 bài Kinh Phật Tự Thuyết (Ud) vào Xuat_Ban_GD1_Tieu_Bo\03_Kinh_Phat_Tu_Thuyet_Ud\.
```
