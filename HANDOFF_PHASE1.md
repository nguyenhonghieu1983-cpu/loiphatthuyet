# HỒ SƠ KHÓA SỔ GIAI ĐOẠN 0 (PILOT) & BÀN GIAO TRIỂN KHAI GIAI ĐOẠN 1 (`HANDOFF_PHASE1.md`)

- **Ngày khóa sổ:** `2026-12-20`
- **Phiên gốc GĐ 0:** `conversation://aa9133d5-7544-48dd-bfea-b2540e8b3f66`
- **Trạng thái Giai đoạn 0 (Pilot):** **HOÀN TẤT 100% & ĐÃ ĐƯỢC NGƯỜI DÙNG PHÊ CHUẨN HIẾN PHÁP `v1.1.0-LOCKED`**.

---

## 1. Hiến Pháp Văn Phong & Thuật Ngữ Đã Khóa Cứng (`v1.1.0-LOCKED`)

Lưu chính thức tại: `g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\00_TU_DIEN_THUAT_NGU_CHUAN.json` và thực thi cơ học tại `pali_translator_pipeline\audit_gate.py`:

1. **Mở đầu kinh (`Evaṁ me sutaṁ`):** Khóa cứng `"Tôi đã nghe như vầy:"` (sát ngữ pháp Pāli và thuận tự nhiên tiếng Việt hiện đại).
2. **Danh xưng địa danh & cõi trời:** Áp dụng nguyên tắc **"Đúng và Quen thuộc"** theo bảng `proper_noun_canonical_map`:
   - Dùng tên Việt/Hán-Việt quen thuộc trong chánh kinh: `thành Vương Xá` (*Rājagaha*), `Ba-la-nại` (*Bārāṇasī*), `Vườn Nai` (*Migadāya*), `Xá-vệ` (*Sāvatthī*), `Kỳ Viên` (*Jetavana*), `Tỳ-xá-ly` (*Vesālī*), `Ca-tỳ-la-vệ` (*Kapilavatthu*), `Ma-kiệt-đà` (*Magadha*), `Kiều-tát-la` (*Kosala*), 6 cõi trời Dục giới (`Tứ Thiên Vương`, `Đao Lợi`, `Dạ-ma`, `Đâu-suất`, `Hóa Lạc`, `Tha Hóa Tự Tại`), `cõi trời Quang Âm` (*Ābhassara*), `chư Thiên Vô Tưởng` (*Asaññasattā*), `Phạm thiên`, `Thiên chủ Đế-thích`, `Xá-lợi-phất`, `Đại Mục-kiền-liên`.
   - Giữ chính tả Pāli chuẩn quốc tế đủ dấu phụ cho các tên đặc thù: `Nāḷandā`, `Ambalaṭṭhikā`, `Isipatana`, `Uruvelā`, `Nerañjarā`, `Ānanda`, `Koṇḍañña`, `Aññāsikoṇḍañña`, `Suppiya`, `Brahmadatta`, `Gotama`, `Khiḍḍāpadosikā`, `Manopadosikā` (dòng Pāli 1–1 bên dưới luôn bảo toàn nguyên bản).
3. **Chính tả chuẩn toàn dân:** Khóa cứng 100% dùng **`sinh`** (cấm cứng `sanh`, `nhứt` tại `audit_gate.py`); thống nhất gạch nối `Tỷ-kheo`, `Sa-môn`, `Bà-la-môn`, `A-la-hán`, `Niết-bàn`, `Bồ-đề`.
4. **Cấu trúc xuất bản đã nghiệm thu:** Bilara JSON 1–1, Web Song ngữ HTML tương tác (Sepia/Sáng/Tối + nút bật/tắt Pāli + đối chiếu HT. Thích Minh Châu + chú thích ngữ văn), Word DOCX (Thuần Việt + Song ngữ Pāli–Việt kiểm chứng `python-docx`), và Markdown AI.

---

## 2. Tài Nguyên Nền Đã Sẵn Sàng Cho Giai Đoạn 1

- **Thư mục dự án:** `g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\`
- **Bộ công cụ pipeline:** `pali_translator_pipeline\` (`config.py`, `fetch_resources.py`, `prepare_batch.py`, `audit_gate.py`, `check_compaction.py`, `run_status.py`, `publish_sutta.py`, `verify_publish.py`)
- **Từ điển NCPED cục bộ đã tải sẵn:** `cache\dict\pli2en_ncped.json` (`3,15 MB`)
- **Kho Bilara Pāli gốc đầy đủ (5.764 tệp Mahāsaṅgīti):** `C:\Users\hieun\.gemini\antigravity\brain\b70663d6-f6c2-4b5c-9724-b1ef3e1533e6\scratch\pali_raw_cache\sc_bilara_data\`
- **Bộ nhớ Công thức Chuẩn (`canonical_tm.json`):** đã nạp sẵn `521` mệnh đề chuẩn v1.1 (`0` lỗi, `0` từ `sanh`).
- **3 bài Pilot đã xuất bản & nghiệm thu (`747` đoạn):** `DN 1` (662 đoạn), `SN 56.11` (60 đoạn), `Ud 1.1` (25 đoạn — đã hoàn tất bài đầu tiên của `Ud`!).

---

## 3. Lộ Trình Thực Thi Giai Đoạn 1 (5 Tập Gốc Tiểu Bộ Kinh — `~6.911` đoạn ≈ `36` lô / `4` phiên)

Thứ tự cuốn chiếu khuyến nghị (mỗi phiên chạy chuẩn `8 – 10` lô nguyên tử ~180–200 đoạn/lô theo đúng chuỗi `T1 → Gate 1 → R1 mù → T2 → Gate 2` với 0% nén ngữ cảnh):
1. **Phiên 1A (`~9–10` lô):** Trọn bộ **Kinh Tiểu Tụng (`Kp` — 9 bài)** + Trọn bộ **Kinh Pháp Cú (`Dhp` — 26 phẩm, 423 bài kệ)**.
2. **Phiên 1B (`~9–10` lô):** Trọn bộ **Kinh Phật Tự Thuyết (`Ud` — 79 bài còn lại `Ud 1.2` – `Ud 8.10`, kế thừa `Ud 1.1` đã xuất bản)**.
3. **Phiên 1C (`~9–10` lô):** Trọn bộ **Kinh Phật Thuyết Như Vậy (`Iti` — 112 bài)**.
4. **Phiên 1D (`~8–9` lô):** Trọn bộ **Kinh Tập (`Snp` — 73 bài)** + Xuất bản tổng hợp Mục lục Giai đoạn 1 (`KN` Tập I trọn bộ 300 bài).

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (Bắt Đầu Phiên 1A)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\HANDOFF_PHASE1.md và 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) để mở rộng pipeline tại pali_translator_pipeline\ và triển khai Phiên 1A của Giai đoạn 1: dịch, kiểm định đủ 7 Chốt chặn (3 Agent T1–R1 mù–T2 + 2 Cổng cơ học + 0% nén ngữ cảnh) và xuất bản Song ngữ Pāli–Việt trọn bộ Kinh Tiểu Tụng (Kp, 9 bài) và Kinh Pháp Cú (Dhp, 26 phẩm).
```
