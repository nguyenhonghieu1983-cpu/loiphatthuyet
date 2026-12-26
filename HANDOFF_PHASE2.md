# HỒ SƠ KHÓA SỔ GIAI ĐOẠN 1 (TRỌN BỘ 300 BÀI TIỂU BỘ KINH TẬP I) & BÀN GIAO TRIỂN KHAI GIAI ĐOẠN 2 — TRƯỜNG BỘ KINH (`HANDOFF_PHASE2.md`)

- **Ngày khóa sổ Giai đoạn 1:** `2026-12-20`
- **Phiên hoàn tất Phiên 1D-2 & Chốt sổ GĐ 1:** `conversation://dbe3a0cc-c96c-4fdf-be19-3bd0a47a31db`
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Giai đoạn 1 (5 Tập Gốc Tiểu Bộ Kinh Tập I — `Kp`, `Dhp`, `Ud`, `Iti`, `Snp`):** **HOÀN TẤT 100% & ĐÃ HẬU KIỂM ĐỌC NGƯỢC TOÀN DIỆN (`verify_publish.py --phase all` PASS 100% — `80/80` lô, `240/240` Subagent `0%` nén ngữ cảnh)**.

---

## 1. Tổng Kết Thành Quả Phiên 1D-2 & Trọn Bộ Phiên 1D (Kinh Tập `Sutta Nipāta`)

1. **Phiên 1D-2 (Phẩm 4–5: `Snp 4.1`–`Snp 5.19`, 35 bài, `1.871` phân đoạn Bilara):**
   - **Phẩm 4 — Phẩm Tám (`Aṭṭhakavagga`, `Snp 4.1`–`Snp 4.16`, 16 bài, `920` đoạn):** 5 lô `snp_b23`–`snp_b27` (`5/5` `PUBLISHED`, `15/15` Subagent `0%` nén ngữ cảnh). Đã xử lý chuẩn tầng cổ ngữ *Aṭṭhakavagga* (`attā/nirattā`, `diṭṭhi`, `saññā`, `papañcasaṅkhā`, `vibhūtarūpasaññī`, `vikappayeyya`, `sapariyantacārī`, `attadaṇḍa`, tiểu từ *padapūraṇa* `na` ở `Snp 4.12:4.1`, `no virajjati` ở `Snp 4.6:10.4`).
   - **Phẩm 5 — Phẩm Đường Đến Bờ Kia (`Pārāyanavagga`, `Snp 5.1`–`Snp 5.19`, 19 bài, `951` đoạn):** 5 lô `snp_b28`–`snp_b32` (`5/5` `PUBLISHED`, `15/15` Subagent `0%` nén ngữ cảnh). Giữ đủ dấu phụ Pāli cho 16 thanh niên đệ tử và đạo sĩ `Bāvarī`, hiệu đính `Vanasavhaya` (`5.1:36.4`), `vīsaṁ vassasataṁ` (`120 năm`, `5.1:44.1`), tiểu từ nghi vấn cổ `no = nu` (`5.8:1.4`), `atthaṅgata` & `na upeti saṅkhaṁ` (`5.7`), kệ quán không *Mogharāja* (`5.16:4.1–4.5`), tách và dịch đủ `Snp 5.18`, `Snp 5.19` cùng toàn bộ *Suttuddānaṁ* và kết bộ *Sutta Nipāta*.
   - **Kiểm toán Hội đồng 3 Tác tử Phiên 1D-2 (10 lô, 30 Subagent):** Giám định mù `R1-BLIND` nêu **`208`** phát hiện (**`14`** HIGH, **`80`** MEDIUM, **`114`** LOW); Phân xử viên `T2` thực hiện **`258`** phán quyết (**`156`** ACCEPTED + **`82`** MODIFIED = **`238`** hiệu đính/đồng bộ, **`20`** REJECTED có dẫn chứng TM/ngữ căn/enclitic `no`) và biên soạn **`160`** chú thích ngữ văn học.
   - **Cập nhật công cụ kiểm toán (`pali_translator_pipeline\audit_gate.py`):** bổ sung chốt số học cứng `120 năm` (`vīsaṁ vassasataṁ`) và bảo vệ biểu thức `vassasataṁ` (`100 năm`) tránh dương tính giả.

2. **Tổng hợp trọn bộ Phiên 1D (Kinh Tập `Snp 1.1`–`Snp 5.19` — Phiên 1D-1 + 1D-2):**
   - **73 bài / 5 Phẩm / 32 lô nguyên tử / `5.765` phân đoạn Bilara**, **`96/96` Subagent `0%` nén ngữ cảnh**, **`0` lỗi cứng Gate 1 & Gate 2**.
   - Hội đồng 3 Tác tử: `R1-BLIND` nêu **`572`** phát hiện (`41` HIGH, `247` MEDIUM, `284` LOW); `T2` thực hiện **`756`** phán quyết (`414` ACCEPTED + `265` MODIFIED = `679` hiệu đính/đồng bộ, `77` REJECTED), **`502`** chú thích ngữ văn học, **`756`** ghi chú đối chiếu bản cố HT. Thích Minh Châu.
   - Đã mở rộng `publish_sutta.py` & `verify_publish.py` và xuất bản trọn bộ tại `Xuat_Ban_GD1_Tieu_Bo\05_Kinh_Tap_Snp\` (`Bilara_JSON\`, `HTML_Song_Ngu\`, `Word_DOCX\`, `Markdown_AI\`, `Snp_Tron_Bo_Song_Ngu_Pali_Viet.docx` [12.179 đoạn văn], `Snp_Tron_Bo_Thuan_Viet.docx` [5.912 đoạn văn], `00_MUC_LUC_SNP.html/.md`), cùng `BAO_CAO_KIEM_DINH_PHIEN_1D_SNP.md` và **Mục lục Tổng hợp Giai đoạn 1 (`00_MUC_LUC_TONG_HOP_GD1_TIEU_BO.html/.md`)**.

---

## 2. Bảng Khóa Sổ Toàn Diện Giai Đoạn 0 & Giai Đoạn 1 (Đã Kiểm Chứng Đọc Ngược 100%)

| Bộ kinh / Phạm vi | Thư mục xuất bản | Số bài/phẩm | Số lô | Số Subagent (`0%` Compact) | Số đoạn Bilara | Trạng thái |
|---|---|---:|---:|---:|---:|---|
| **Pilot GĐ 0** (`DN 1`, `SN 56.11`, `Ud 1.1`) | `Xuat_Ban_Pilot_GD0\` | 3 | 6 | 18/18 PASS | 747 | `PUBLISHED` & `PASS` |
| **1. Kinh Tiểu Tụng (`Kp 1`–`Kp 9`)** | `Xuat_Ban_GD1_Tieu_Bo\01_Kinh_Tieu_Tung_Kp\` | 9 | 2 | 6/6 PASS | 368 | `PUBLISHED` & `PASS` |
| **2. Kinh Pháp Cú (`Dhp 1`–`423`, 26 Phẩm)** | `Xuat_Ban_GD1_Tieu_Bo\02_Kinh_Phap_Cu_Dhp\` | 26 | 10 | 30/30 PASS | 2.234 | `PUBLISHED` & `PASS` |
| **3. Kinh Phật Tự Thuyết (`Ud 1.1`–`8.10`, 8 Phẩm)** | `Xuat_Ban_GD1_Tieu_Bo\03_Kinh_Phat_Tu_Thuyet_Ud\` | 80 *(79 mới + Ud 1.1)* | 14 mới *(+1 GĐ 0)* | 42 mới *(+3 GĐ 0)* | 2.681 *(2.656 mới)* | `PUBLISHED` & `PASS` |
| **4. Kinh Phật Thuyết Như Vậy (`Iti 1`–`112`)** | `Xuat_Ban_GD1_Tieu_Bo\04_Kinh_Phat_Thuyet_Nhu_Vay_Iti\` | 112 | 16 | 48/48 PASS | 2.961 | `PUBLISHED` & `PASS` |
| **5. Kinh Tập (`Snp 1.1`–`5.19`, 5 Phẩm)** | `Xuat_Ban_GD1_Tieu_Bo\05_Kinh_Tap_Snp\` | 73 | 32 | 96/96 PASS | 5.765 | `PUBLISHED` & `PASS` |
| **TỔNG GIAI ĐOẠN 1 (Tập I Tiểu Bộ Kinh)** | `Xuat_Ban_GD1_Tieu_Bo\` | **300** | **74** *(+1 Ud 1.1)* | **222** *(+3 Ud 1.1)* | **14.009** | **100% HOÀN TẤT** |
| **TỔNG TÍCH LŨY TOÀN DỰ ÁN (GĐ 0 + GĐ 1)** | `Xuat_Ban_Pilot_GD0\` + `Xuat_Ban_GD1_Tieu_Bo\` | **302 độc lập** *(303 đầu mục xuất bản)* | **80/80** | **240/240 PASS** | **14.731 độc lập** *(14.756 đoạn kiểm chứng)* | **`verify_publish --phase all` PASS 100%** |

- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`9.925` mệnh đề chuẩn** (tăng `+1.522` trong Phiên 1D-2: `+811` từ Phẩm 4 và `+711` từ Phẩm 5) — tài sản đòn bẩy cực lớn cho Giai đoạn 2 (đặc biệt khung Tiểu–Trung–Đại giới, Tứ Thiền, Lục Thông, Tam Minh lặp lại xuyên suốt Phẩm Giới Uẩn `DN 1`–`DN 13`).

---

## 3. Lộ Trình Triển Khai Giai Đoạn 2 — Trường Bộ Kinh (`DN` — *Dīghanikāya*)

Đo lường thực nghiệm trực tiếp từ kho Mahāsaṅgīti Bilara cục bộ (`C:\Users\hieun\.gemini\antigravity\brain\b70663d6-f6c2-4b5c-9724-b1ef3e1533e6\scratch\pali_raw_cache\sc_bilara_data\root\pli\ms\sutta\dn\`):
- **Tổng quy mô trọn bộ Trường Bộ Kinh (`DN 1`–`DN 34`, 34 bài):** **`16.401` phân đoạn Bilara** — trong đó **kế thừa `DN 1` (*Brahmajālasutta*, 662 đoạn)** đã nghiệm thu tại GĐ 0, cần dịch mới **33 bài (`DN 2`–`DN 34`, `15.739` đoạn)**:
  1. **Phẩm 1 — Phẩm Giới Uẩn (*Sīlakkhandhavagga*, `DN 1`–`DN 13`):** 13 bài, `4.306` đoạn (**dịch mới 12 bài `DN 2`–`DN 13`, `3.644` đoạn**, ~20 lô / 2 phiên: **Phiên 2A** `DN 2`–`DN 7`, **Phiên 2B** `DN 8`–`DN 13`). Tận dụng tối đa khối công thức Tiểu–Trung–Đại giới đã khóa từ `DN 1` trong `canonical_tm.json`.
  2. **Phẩm 2 — Phẩm Lớn (*Mahāvagga*, `DN 14`–`DN 23`):** 10 bài, `6.115` đoạn (gồm các kinh trọng yếu `DN 14 Mahāpadāna` 851 đoạn, `DN 15 Mahānidāna`, `DN 16 Mahāparinibbāna` 1.664 đoạn, `DN 22 Mahāsatipaṭṭhāna` 454 đoạn, `DN 23 Pāyāsi` 715 đoạn; ~30–32 lô / 3 phiên: **Phiên 2C–2E**).
  3. **Phẩm 3 — Phẩm Pāthika (*Pāthikavagga*, `DN 24`–`DN 34`):** 11 bài, `5.980` đoạn (gồm `DN 24 Pāthika` 581 đoạn, `DN 31 Siṅgāla`, `DN 33 Saṅgīti` 1.167 đoạn, `DN 34 Dasuttara` 894 đoạn; ~28–30 lô / 3 phiên: **Phiên 2F–2H**).
- **Khuyến nghị kỹ thuật khi khởi động Phiên 2A:**
  1. Mở rộng `pali_translator_pipeline\config.py`, `fetch_resources.py`, `prepare_batch.py`, `audit_gate.py` cho Giai đoạn 2 (`PUBLISH_GD2_DIR = PROJECT_ROOT / "Xuat_Ban_GD2_Truong_Bo"`, đăng ký trọn bộ `DN 2`–`DN 34` đối ánh `Markdown_AI\01_Truong_Bo_DN\`, bổ sung chốt danh từ riêng & số học đặc thù Trường Bộ như *Ajātasattu*, *Jīvaka*, *Pūraṇa Kassapa*, *Makkhali Gosāla*, *Ajita Kesakambala*, *Pakudha Kaccāyana*, *Sañjaya Belaṭṭhaputta*, *Nigaṇṭha Nātaputta*, *Ambaṭṭha*, *Soṇadaṇḍa*, *Kūṭadanta*, *Tevijja*...).
  2. Cắt lô nguyên tử chuẩn `150–210` đoạn/lô theo ranh giới tiểu mục nội dung sạch (tuyệt đối giữ `0%` nén ngữ cảnh).
  3. Khởi động **Phiên 2A**: tải tài nguyên & chuẩn bị gói lô cho Phẩm Giới Uẩn (`DN 2`–`DN 13`), thực thi đủ 7 Chốt chặn cho ~10 lô đầu (`DN 2`–`DN 6`/`DN 7`), đồng bộ `canonical_tm.json` rồi khóa sổ sang `HANDOFF_PHASE2B.md`.

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (Bắt Đầu Giai Đoạn 2 — Phiên 2A)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\HANDOFF_PHASE2.md và 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) để mở rộng pipeline tại pali_translator_pipeline\ sang Giai đoạn 2 — Trường Bộ Kinh (Dīghanikāya, kế thừa DN 1 từ GĐ 0, đăng ký trọn bộ DN 2–DN 34 với thư mục xuất bản Xuat_Ban_GD2_Truong_Bo\): tải tài nguyên Bilara/Sujato EN, cắt lô nguyên tử theo tiểu mục sạch cho Phẩm 1 Giới Uẩn (DN 2–DN 13), bổ sung chốt danh từ riêng/số học Trường Bộ vào audit_gate.py, rồi thực thi đủ 7 Chốt chặn (3 Agent T1–R1 mù–T2 + 2 Cổng cơ học + 0% nén ngữ cảnh) cho ~10 lô đầu của Phiên 2A (DN 2–DN 6/7), đồng bộ canonical_tm.json và khóa sổ sang HANDOFF_PHASE2B.md.
```
