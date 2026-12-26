# HỒ SƠ KHÓA SỔ PHIÊN 1C (ITIVUTTAKA) & BÀN GIAO TRIỂN KHAI PHIÊN 1D (`HANDOFF_PHASE1D.md`)

- **Ngày khóa sổ Phiên 1C:** `2026-12-20`
- **Phiên thực thi Phiên 1C:** `conversation://ae1f8882-168c-48c1-9b14-cc4f12906696`
- **Trạng thái Phiên 1C (Kinh Phật Thuyết Như Vậy `Iti` — Trọn bộ 112 bài / 4 Chương / 11 Phẩm):** **HOÀN TẤT 100% & ĐÃ HẬU KIỂM ĐỌC NGƯỢC TOÀN DIỆN (`verify_publish.py --phase all` PASS)**.

---

## 1. Tổng Kết Thành Quả Phiên 1C (Tích Lũy Toàn Dự Án)

- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`) + `pali_translator_pipeline\audit_gate.py` (đã mở rộng thêm chốt số học `chattiṁsakkhattuṁ` 36 lần, `satta vassāni` 7 năm, `sattakkhattuṁ` 7 lần; 6 chốt dấu phụ danh từ riêng đặc thù của *Itivuttaka*: `Gijjhakūṭa`, `Kāsi`/`Kāsika`, `Avīci`, `Ābhassara`, `Nimmānaratī`, `Paranimmitavasavattī`; và quy tắc đồng hiện `bhagavā + buddho` cho `iti112:10.1` đúng ghi chú Hiến pháp).
- **Khóa đồng nhất 100% công thức đặc thù *Itivuttaka* qua `canonical_tm.json`:**
  - `Vuttañhetaṁ bhagavatā vuttamarahatāti me sutaṁ:` → `"Điều này đã được Thế Tôn nói đến, đã được bậc A-la-hán nói đến, tôi đã nghe như vậy:"`
  - `Etamatthaṁ bhagavā avoca.` → `"Thế Tôn đã nói lên ý nghĩa này."`
  - `Tatthetaṁ iti vuccati:` → `"Tại đây, điều này được nói đến như sau:"`
  - `Ayampi attho vutto bhagavatā, iti me sutanti.` → `"Ý nghĩa này cũng được Thế Tôn nói đến, tôi đã nghe như vậy."`
- **Quy mô Phiên 1C hoàn tất:**
  - **Dịch & kiểm định mới:** Trọn bộ **112 bài kinh** của **Kinh Phật Thuyết Như Vậy (`Iti 1`–`Iti 112`, `2.961` phân đoạn Bilara**, 4 Chương / 11 Phẩm) chia thành **16 lô nguyên tử** (`iti_b01`–`iti_b16`, trọn bài theo từng Phẩm `vagga1`–`vagga11`).
  - **Kỷ luật 7 Chốt chặn & `0%` Nén ngữ cảnh:** **16/16 lô** (**48/48 Subagent `T1–R1 mù–T2`**) đạt **`0%` nén ngữ cảnh**, **`0` lỗi cứng Gate 1 & Gate 2**. Giám định viên mù `R1` nêu **`330`** phát hiện ngữ văn, cú pháp & thi pháp kệ; Phân xử viên `T2` thực hiện **`341`** phán quyết (**`269` ACCEPTED + `67` MODIFIED = `336`** điểm hiệu đính/đồng bộ, **`5` REJECTED** có dẫn chứng TM/ngữ căn Pāli), và biên soạn **`211` chú thích ngữ văn học** chuyên sâu cùng **`272` ghi chú đối chiếu** với bản cố HT. Thích Minh Châu.
- **Tổng tích lũy toàn dự án (GĐ 0 + Phiên 1A + Phiên 1B + Phiên 1C):** **229 bài/phẩm độc lập** (`DN 1`, `SN 56.11`, `Kp` 9 bài, `Dhp` 26 phẩm, `Ud` 80 bài, `Iti` 112 bài; `230` bản xuất bản tính cả `Ud 1.1` lưu song song tại GĐ 0 Pilot và Bộ 3 `Ud`), **`8.966` phân đoạn Bilara độc lập** (`8.991` bản ghi hậu kiểm), **48/48 lô**, **144/144 Subagent `0%` nén ngữ cảnh**, và **`5.637` mệnh đề chuẩn** trong `canonical_tm.json` (`+1.441` mệnh đề mới từ *Itivuttaka*).

---

## 2. Thư Mục Xuất Bản Phiên 1C Đã Nghiệm Thu

Lưu tại `g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\Xuat_Ban_GD1_Tieu_Bo\`:
1. **`04_Kinh_Phat_Thuyet_Nhu_Vay_Iti\`**:
   - `00_MUC_LUC_ITI.html` & `00_MUC_LUC_ITI.md` (đủ 112 bài / 4 Chương / 11 Phẩm)
   - Sách Word trọn bộ: `Iti_Tron_Bo_Song_Ngu_Pali_Viet.docx` (`6.347` đoạn đã hậu kiểm đọc ngược) & `Iti_Tron_Bo_Thuan_Viet.docx` (`3.186` đoạn đã hậu kiểm đọc ngược)
   - `Bilara_JSON\`, `HTML_Song_Ngu\` (điều hướng Bài trước/Bài sau/Mục lục + đối chiếu HT. Thích Minh Châu + chế độ Sepia/Sáng/Tối), `Word_DOCX\`, `Markdown_AI\` (đủ trọn bộ 112 bài `iti1`–`iti112`).
2. **Báo cáo kiểm định & đối chiếu ngữ văn học:** `BAO_CAO_KIEM_DINH_PHIEN_1C_ITI.md`.

---

## 3. Lộ Trình Kế Tiếp — Phiên 1D (Kinh Tập `Snp` & Hoàn Tất Giai Đoạn 1)

- **Phạm vi Phiên 1D:** Trọn bộ **73 bài kinh** của **Kinh Tập (`Sutta Nipāta` — `Snp 1.1`–`Snp 5.19`, `5.765` phân đoạn Bilara**, gồm 5 Phẩm: Phẩm Rắn `Uragavagga` 12 bài, Phẩm Nhỏ `Cūḷavagga` 14 bài, Phẩm Lớn `Mahāvagga` 12 bài, Phẩm Tám `Aṭṭhakavagga` 16 bài, Phẩm Đường Đến Bờ Kia `Pārāyanavagga` 19 bài) xuất bản vào `Xuat_Ban_GD1_Tieu_Bo\05_Kinh_Tap_Snp\` + **Mục lục Tổng hợp Giai đoạn 1 (`KN` Tập I trọn bộ 300 bài: `Kp` 9 + `Dhp` 26 + `Ud` 80 + `Iti` 112 + `Snp` 73)**.
- **Khuyến nghị chia phiên & chia lô nguyên tử (Zero-Compaction Gatekeeper):**
  - Do `Snp` có quy mô **`5.765` đoạn** (gấp đôi *Itivuttaka*, gồm nhiều bài kinh kệ dài cổ điển có lớp ngôn ngữ Pāli cổ như *Aṭṭhakavagga* & *Pārāyanavagga*), khuyến nghị chia thành **2 phiên nối mạch** để giữ vững trần `< 200k–250k` tokens cho phiên điều phối:
    - **Phiên 1D-1:** Mở rộng pipeline cho trọn bộ 73 bài `Snp` + hoàn thành 7 Chốt chặn cho **Phẩm 1–3 (`Snp 1.1`–`Snp 3.12`, ~14–16 lô nguyên tử)**, khóa sổ vào `HANDOFF_PHASE1D2.md`.
    - **Phiên 1D-2:** Hoàn thành 7 Chốt chặn cho **Phẩm 4–5 (`Snp 4.1`–`Snp 5.19`, ~12–14 lô nguyên tử)** + Xuất bản Song ngữ trọn bộ `05_Kinh_Tap_Snp\` + Xuất bản **Mục lục Tổng hợp Giai đoạn 1 (300 bài)** + `verify_publish.py --phase all`.
  - Lưu ý kế thừa `canonical_tm.json`: các bài kinh trùng/tương đồng giữa *Kp* và *Snp* (`Kp 5 Maṅgalasutta` ↔ `Snp 2.4`, `Kp 6 Ratanasutta` ↔ `Snp 2.1`, `Kp 9 Mettasutta` ↔ `Snp 1.8`) sẽ tự động hưởng lợi lớn từ `canonical_tm.json` (`5.637` mệnh đề) để giữ độ đồng nhất tuyệt đối trong toàn Tiểu Bộ Kinh!

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (Bắt Đầu Phiên 1D-1)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\HANDOFF_PHASE1D.md và 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) để mở rộng pipeline tại pali_translator_pipeline\ sang Phiên 1D-1 của Giai đoạn 1: đăng ký trọn bộ 73 bài Kinh Tập (Snp 1.1–Snp 5.19, 5.765 đoạn), thực thi đủ 7 Chốt chặn (3 Agent T1–R1 mù–T2 + 2 Cổng cơ học + 0% nén ngữ cảnh) cho Phẩm 1–3 (Snp 1.1–Snp 3.12), đồng bộ canonical_tm.json và khóa sổ sang HANDOFF_PHASE1D2.md trước khi chạm trần token.
```
