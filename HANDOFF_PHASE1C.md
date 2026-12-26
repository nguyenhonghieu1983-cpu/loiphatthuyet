# HỒ SƠ KHÓA SỔ PHIÊN 1B (UDĀNA) & BÀN GIAO TRIỂN KHAI PHIÊN 1C (`HANDOFF_PHASE1C.md`)

- **Ngày khóa sổ Phiên 1B:** `2026-12-20`
- **Phiên thực thi Phiên 1B:** `conversation://ad1131d0-3870-4e94-b0b2-6b364b73931a`
- **Trạng thái Phiên 1B (Kinh Phật Tự Thuyết `Ud` — Trọn bộ 80 bài / 8 phẩm):** **HOÀN TẤT 100% & ĐÃ HẬU KIỂM ĐỌC NGƯỢC TOÀN DIỆN (`verify_publish.py --phase all` PASS)**.

---

## 1. Tổng Kết Thành Quả Phiên 1B (Tích Lũy Toàn Dự Án)

- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`) + `pali_translator_pipeline\audit_gate.py` (đã mở rộng thêm 14 chốt dấu phụ danh từ riêng đặc thù của *Udāna*: `Bāhiya`, `Pāṭaligāma`/`Pāṭaligāmiya`, `Suppavāsā`, `Visākhā`, `Lakuṇḍakabhaddiya`, `Piṇḍola`, `Cūḷapanthaka`, `Mahākassapa`, `Saṅgāmaji`, `Kaccāna`, `Subhūti`, `Pāvā`, `Kusinārā`, `Cāpāla`).
- **Quy mô Phiên 1B hoàn tất:**
  - **Dịch & kiểm định mới:** **79 bài kinh còn lại** của **Kinh Phật Tự Thuyết (`Ud 1.2`–`Ud 8.10`, `2.656` phân đoạn Bilara)** chia thành **14 lô nguyên tử** (`ud_b01`–`ud_b14`, trọn bài theo từng Phẩm `vagga1`–`vagga8`).
  - **Kế thừa trọn vẹn GĐ 0:** Kết hợp bài **`Ud 1.1` (`25` đoạn)** đã nghiệm thu tại GĐ 0 (`ud1_1_b01`) để xuất bản trọn bộ **80 bài / 8 phẩm Kinh Phật Tự Thuyết (`Ud`, `2.681` phân đoạn Bilara)**.
  - **Kỷ luật 7 Chốt chặn & `0%` Nén ngữ cảnh:** **14/14 lô mới** (**42/42 Subagent `T1–R1 mù–T2`**; tính cả GĐ 0 `ud1_1_b01` là **15/15 lô / 45/45 Subagent**) đạt **`0%` nén ngữ cảnh**, **`0` lỗi cứng Gate 1 & Gate 2**. Giám định viên mù `R1` nêu **`220`** phát hiện ngữ văn & thi pháp kệ; Phân xử viên `T2` phân xử chấp thuận/hiệu đính **`233`** điểm (`177` ACCEPTED + `56` MODIFIED, gồm các đồng bộ độc lập của T2), bác bỏ `8` mục (có dẫn chứng Pāli/đại từ hậu trí `no`), và biên soạn **`204` chú thích ngữ văn học** chuyên sâu.
- **Tổng tích lũy toàn dự án (GĐ 0 + Phiên 1A + Phiên 1B):** **117 bài/phẩm độc lập** (`DN 1`, `SN 56.11`, `Kp` 9 bài, `Dhp` 26 phẩm, `Ud` 80 bài; 118 bản xuất bản tính cả `Ud 1.1` lưu song song tại GĐ 0 Pilot và Bộ 3 `Ud`), **`6.005` phân đoạn Bilara độc lập**, **32/32 lô**, **96/96 Subagent `0%` nén ngữ cảnh**, và **`4.196` mệnh đề chuẩn** trong `canonical_tm.json` (`+1.762` mệnh đề mới từ *Udāna*).

---

## 2. Thư Mục Xuất Bản Phiên 1B Đã Nghiệm Thu

Lưu tại `g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\Xuat_Ban_GD1_Tieu_Bo\`:
1. **`03_Kinh_Phat_Tu_Thuyet_Ud\`**:
   - `00_MUC_LUC_UD.html` & `00_MUC_LUC_UD.md` (đủ 80 bài / 8 Phẩm)
   - Sách Word trọn bộ: `Ud_Tron_Bo_Song_Ngu_Pali_Viet.docx` (`5.735` đoạn đã hậu kiểm đọc ngược) & `Ud_Tron_Bo_Thuan_Viet.docx` (`2.842` đoạn đã hậu kiểm đọc ngược)
   - `Bilara_JSON\`, `HTML_Song_Ngu\` (có điều hướng Bài trước/Bài sau/Mục lục + đối chiếu HT. Thích Minh Châu + chế độ Sepia/Sáng/Tối), `Word_DOCX\`, `Markdown_AI\` (đủ trọn bộ 80 bài `ud1.1`–`ud8.10`).
2. **Báo cáo kiểm định & đối chiếu ngữ văn học:** `BAO_CAO_KIEM_DINH_PHIEN_1B_UD.md`.

---

## 3. Lộ Trình Kế Tiếp — Phiên 1C (Kinh Phật Thuyết Như Vậy `Iti`)

- **Phạm vi Phiên 1C:** Trọn bộ **112 bài kinh** của **Kinh Phật Thuyết Như Vậy (`Itivuttaka` — `Iti 1`–`Iti 112`, `2.961` phân đoạn Bilara**, gồm 4 Chương: Chương Một Pháp `Iti 1–27`, Chương Hai Pháp `Iti 28–49`, Chương Ba Pháp `Iti 50–99`, Chương Bốn Pháp `Iti 100–112`) xuất bản vào `Xuat_Ban_GD1_Tieu_Bo\04_Kinh_Phat_Thuyet_Nhu_Vay_Iti\`.
- **Khuyến nghị chia lô nguyên tử Phiên 1C:** Khoảng `14–16` lô nguyên tử (`~160–230` đoạn/lô, ghép trọn bài theo từng Chương/Phẩm, giữ nguyên lượng ký tự Pāli `< 20.000` ký tự/lô để bảo đảm `0%` nén ngữ cảnh cho mọi Tác tử `T1–R1 mù–T2`).
- **Lưu ý đặc thù `Itivuttaka`:**
  - Công thức mở–kết khóa cứng của `Itivuttaka`: `Vuttañhetaṁ bhagavatā, vuttamarahatāti me sutaṁ:` ("Điều này đã được Thế Tôn nói đến, đã được bậc A-la-hán nói đến, tôi đã nghe như vậy:") và `Ayampi attho vutto bhagavatā, iti me sutanti.` ("Ý nghĩa này cũng được Thế Tôn nói đến, tôi đã nghe như vậy.") — cần thống nhất 100% qua `canonical_tm.json` ngay từ đợt đầu!
- **Sau Phiên 1C:**
  - **Phiên 1D:** Trọn bộ **Kinh Tập (`Snp` — 73 bài)** + Xuất bản Mục lục tổng hợp Giai đoạn 1 (`KN` Tập I trọn bộ 300 bài: `Kp`, `Dhp`, `Ud`, `Iti`, `Snp`).

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (Bắt Đầu Phiên 1C)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\HANDOFF_PHASE1C.md và 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) để mở rộng pipeline tại pali_translator_pipeline\ sang Phiên 1C của Giai đoạn 1: dịch, kiểm định đủ 7 Chốt chặn (3 Agent T1–R1 mù–T2 + 2 Cổng cơ học + 0% nén ngữ cảnh) cho trọn bộ 112 bài Kinh Phật Thuyết Như Vậy (Iti 1–Iti 112, 2.961 đoạn) và xuất bản Song ngữ Pāli–Việt trọn bộ vào Xuat_Ban_GD1_Tieu_Bo\04_Kinh_Phat_Thuyet_Nhu_Vay_Iti\.
```
