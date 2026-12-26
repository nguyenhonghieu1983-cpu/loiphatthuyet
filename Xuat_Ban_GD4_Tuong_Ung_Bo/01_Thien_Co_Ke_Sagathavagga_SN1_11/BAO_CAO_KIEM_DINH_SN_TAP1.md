# BÁO CÁO KIỂM ĐỊNH & ĐỐI CHIẾU GIAI ĐOẠN 4 — TẬP 1 THIÊN CÓ KỆ TƯƠNG ƯNG BỘ KINH (SN 1–SN 11)

- **Dự án:** Dịch Chuẩn Lời Phật Thuyết từ Nguyên bản Pāli (*Mahāsaṅgīti Tipiṭaka Buddhavasse 2500 — Bilara*) sang Tiếng Việt
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Phạm vi Tập 1 (*Sagāthavagga*, 11 Tương ưng):** Trọn bộ **271 bài kinh (`SN 1.1–SN 11.25`)**, **7,719 mã đoạn nguyên tử Bilara khóa cứng 1–1** (**60 lô nguyên tử**: 17 lô Phiên 4.1 `SN 1.1–2.22` (2,108 đoạn) + 16 lô Phiên 4.2 `SN 2.23–5.2` (2,159 đoạn) + 17 lô Phiên 4.3 `SN 5.3–9.11` (2,178 đoạn) + 10 lô Phiên 4.4 `SN 9.12–11.25` (1,274 đoạn); **60 × 3 = 180 Subagent `T1–R1 mù–T2`**, `0%` nén ngữ cảnh, `0` lỗi cứng Gate 1 & Gate 2).

---

## 1. Bảng Tổng Hợp Kiểm Toán 7 Chốt Chặn & Kỷ Luật Không Nén Ngữ Cảnh (`Zero-Compaction`)

| Lô (`batch_id`) | Phiên | Phạm vi | Số đoạn | T1 (0% Compact) | Gate 1 | R1 Mù (0% Compact) | T2 Phân xử (0% Compact) | Gate 2 (Lỗi/Cảnh báo) | SHA-256 (12 ký tự) |
|---|---|---|---:|:---:|:---:|:---:|:---:|:---:|---|
| `sn1_b01` | Phiên 4.1 | SN 1.1–1.10 trọn Phẩm 1 Naḷavagga | 149 | PASS | PASS | PASS | PASS | PASS (0/1) | `06ccd9d92682` |
| `sn1_b02` | Phiên 4.1 | SN 1.11–1.19 Phẩm 2 Nandanavagga phần 1/2 | 129 | PASS | PASS | PASS | PASS | PASS (0/0) | `fd3b3d0ddf48` |
| `sn1_b03` | Phiên 4.1 | SN 1.20 trọn bài Phẩm 2 Nandanavagga phần 2/2 | 108 | PASS | PASS | PASS | PASS | PASS (0/0) | `5d1d96ce424c` |
| `sn1_b04` | Phiên 4.1 | SN 1.21–1.30 trọn Phẩm 3 Sattivagga | 156 | PASS | PASS | PASS | PASS | PASS (0/0) | `6b3385dcea85` |
| `sn1_b05` | Phiên 4.1 | SN 1.31–1.33 Phẩm 4 Satullapakāyikavagga phần 1/3 | 165 | PASS | PASS | PASS | PASS | PASS (0/0) | `32c189d86e57` |
| `sn1_b06` | Phiên 4.1 | SN 1.34–1.37 Phẩm 4 Satullapakāyikavagga phần 2/3 | 146 | PASS | PASS | PASS | PASS | PASS (0/1) | `0a01a6ad9a01` |
| `sn1_b07` | Phiên 4.1 | SN 1.38–1.40 Phẩm 4 Satullapakāyikavagga phần 3/3 | 95 | PASS | PASS | PASS | PASS | PASS (0/0) | `981e3bf6b757` |
| `sn1_b08` | Phiên 4.1 | SN 1.41–1.48 Phẩm 5 Ādittavagga phần 1/2 | 124 | PASS | PASS | PASS | PASS | PASS (0/0) | `f413e612bb9e` |
| `sn1_b09` | Phiên 4.1 | SN 1.49–1.50 Phẩm 5 Ādittavagga phần 2/2 | 114 | PASS | PASS | PASS | PASS | PASS (0/0) | `1dadac9759dc` |
| `sn1_b10` | Phiên 4.1 | SN 1.51–1.60 trọn Phẩm 6 Jarāvagga | 120 | PASS | PASS | PASS | PASS | PASS (0/0) | `9ecb2ab68060` |
| `sn1_b11` | Phiên 4.1 | SN 1.61–1.70 trọn Phẩm 7 Addhavagga | 116 | PASS | PASS | PASS | PASS | PASS (0/0) | `f1b3eaa14e66` |
| `sn1_b12` | Phiên 4.1 | SN 1.71–1.81 trọn Phẩm 8 Chetvāvagga & kết Devatāsaṁyutta | 183 | PASS | PASS | PASS | PASS | PASS (0/0) | `71741b62b4d1` |
| `sn2_b01` | Phiên 4.1 | SN 2.1–2.8 Phẩm 1 Paṭhamavagga phần 1/2 | 178 | PASS | PASS | PASS | PASS | PASS (0/0) | `4736cc2d3339` |
| `sn2_b02` | Phiên 4.1 | SN 2.9–2.10 Phẩm 1 Paṭhamavagga phần 2/2 | 60 | PASS | PASS | PASS | PASS | PASS (0/0) | `0551ba3a3434` |
| `sn2_b03` | Phiên 4.1 | SN 2.11–2.19 Phẩm 2 Anāthapiṇḍikavagga phần 1/2 | 145 | PASS | PASS | PASS | PASS | PASS (0/0) | `fd547aef3923` |
| `sn2_b04` | Phiên 4.1 | SN 2.20 trọn bài Phẩm 2 Anāthapiṇḍikavagga phần 2/2 | 56 | PASS | PASS | PASS | PASS | PASS (0/0) | `ec5a3c5e76ae` |
| `sn2_b05` | Phiên 4.1 | SN 2.21–2.22 Phẩm 3 Nānātitthiyavagga phần 1/2 | 64 | PASS | PASS | PASS | PASS | PASS (0/0) | `a1cbfa8036bd` |
| `sn2_b06` | Phiên 4.2 | SN 2.23–2.25 Phẩm 3 Nānātitthiyavagga phần 2/3 | 160 | PASS | PASS | PASS | PASS | PASS (0/0) | `37f8ca228d1e` |
| `sn2_b07` | Phiên 4.2 | SN 2.26–2.30 Phẩm 3 Nānātitthiyavagga phần 3/3 | 186 | PASS | PASS | PASS | PASS | PASS (0/0) | `fa11eedf895e` |
| `sn3_b01` | Phiên 4.2 | SN 3.1–3.4 Phẩm 1 Paṭhamavagga phần 1/2 | 166 | PASS | PASS | PASS | PASS | PASS (0/1) | `2c5d67acc0cc` |
| `sn3_b02` | Phiên 4.2 | SN 3.5–3.10 Phẩm 1 Paṭhamavagga phần 2/2 | 154 | PASS | PASS | PASS | PASS | PASS (0/1) | `7f0d10ddd5af` |
| `sn3_b03` | Phiên 4.2 | SN 3.11–3.13 Phẩm 2 Dutiyavagga phần 1/3 | 128 | PASS | PASS | PASS | PASS | PASS (0/1) | `5487c092c1e2` |
| `sn3_b04` | Phiên 4.2 | SN 3.14–3.17 Phẩm 2 Dutiyavagga phần 2/3 | 115 | PASS | PASS | PASS | PASS | PASS (0/0) | `8b7adb8abd32` |
| `sn3_b05` | Phiên 4.2 | SN 3.18–3.20 Phẩm 2 Dutiyavagga phần 3/3 | 149 | PASS | PASS | PASS | PASS | PASS (0/0) | `78dae94d0182` |
| `sn3_b06` | Phiên 4.2 | SN 3.21–3.23 Phẩm 3 Tatiyavagga phần 1/2 | 153 | PASS | PASS | PASS | PASS | PASS (0/0) | `85d2f63b4201` |
| `sn3_b07` | Phiên 4.2 | SN 3.24–3.25 Phẩm 3 Tatiyavagga phần 2/2 | 140 | PASS | PASS | PASS | PASS | PASS (0/0) | `0bfd8aa1a711` |
| `sn4_b01` | Phiên 4.2 | SN 4.1–4.5 Phẩm 1 Paṭhamavagga phần 1/2 | 107 | PASS | PASS | PASS | PASS | PASS (0/0) | `9e796ebdf553` |
| `sn4_b02` | Phiên 4.2 | SN 4.6–4.10 Phẩm 1 Paṭhamavagga phần 2/2 | 111 | PASS | PASS | PASS | PASS | PASS (0/0) | `a228395bcdba` |
| `sn4_b03` | Phiên 4.2 | SN 4.11–4.16 Phẩm 2 Dutiyavagga phần 1/2 | 117 | PASS | PASS | PASS | PASS | PASS (0/0) | `2fe4f527491c` |
| `sn4_b04` | Phiên 4.2 | SN 4.17–4.20 Phẩm 2 Dutiyavagga phần 2/2 | 114 | PASS | PASS | PASS | PASS | PASS (0/0) | `bfda2aaacd95` |
| `sn4_b05` | Phiên 4.2 | SN 4.21–4.23 Phẩm 3 Tatiyavagga phần 1/2 | 143 | PASS | PASS | PASS | PASS | PASS (0/0) | `f7c532172535` |
| `sn4_b06` | Phiên 4.2 | SN 4.24–4.25 Phẩm 3 Tatiyavagga phần 2/2 | 164 | PASS | PASS | PASS | PASS | PASS (0/1) | `a1fd7d08a4da` |
| `sn5_b01` | Phiên 4.2 | SN 5.1–5.2 Phẩm 1 Bhikkhunīvagga mở đầu | 52 | PASS | PASS | PASS | PASS | PASS (0/1) | `32f4d4628f67` |
| `sn5_b02` | Phiên 4.3 | SN 5.3–5.6 Phẩm 1 Bhikkhunīvagga | 110 | PASS | PASS | PASS | PASS | PASS (0/0) | `430a6d2575ce` |
| `sn5_b03` | Phiên 4.3 | SN 5.7–5.10 Phẩm 1 Bhikkhunīvagga | 126 | PASS | PASS | PASS | PASS | PASS (0/0) | `24805cd81ac5` |
| `sn6_b01` | Phiên 4.3 | SN 6.1–6.3 Phẩm 1 Paṭhamavagga | 136 | PASS | PASS | PASS | PASS | PASS (0/0) | `aba97fabfe38` |
| `sn6_b02` | Phiên 4.3 | SN 6.4–6.6 Phẩm 1 Paṭhamavagga | 149 | PASS | PASS | PASS | PASS | PASS (0/0) | `04b316ebf03e` |
| `sn6_b03` | Phiên 4.3 | SN 6.7–6.10 Phẩm 1 Paṭhamavagga | 129 | PASS | PASS | PASS | PASS | PASS (0/0) | `848b4108fcb1` |
| `sn6_b04` | Phiên 4.3 | SN 6.11–6.15 trọn Phẩm 2 Dutiyavagga | 161 | PASS | PASS | PASS | PASS | PASS (0/1) | `dbb6ebe70f59` |
| `sn7_b01` | Phiên 4.3 | SN 7.1–7.4 Phẩm 1 Arahantavagga | 128 | PASS | PASS | PASS | PASS | PASS (0/0) | `d4a292aa8837` |
| `sn7_b02` | Phiên 4.3 | SN 7.5–7.8 Phẩm 1 Arahantavagga | 106 | PASS | PASS | PASS | PASS | PASS (0/0) | `7ae402330df7` |
| `sn7_b03` | Phiên 4.3 | SN 7.9–7.10 Phẩm 1 Arahantavagga | 150 | PASS | PASS | PASS | PASS | PASS (0/1) | `04d83f7d9556` |
| `sn7_b04` | Phiên 4.3 | SN 7.11–7.13 Phẩm 2 Upāsakavagga | 123 | PASS | PASS | PASS | PASS | PASS (0/0) | `4653fd73f9be` |
| `sn7_b05` | Phiên 4.3 | SN 7.14–7.16 Phẩm 2 Upāsakavagga | 132 | PASS | PASS | PASS | PASS | PASS (0/1) | `6097c3344cd2` |
| `sn7_b06` | Phiên 4.3 | SN 7.17–7.22 Phẩm 2 Upāsakavagga | 146 | PASS | PASS | PASS | PASS | PASS (0/2) | `331aec6bccf0` |
| `sn8_b01` | Phiên 4.3 | SN 8.1–8.4 Phẩm 1 Vaṅgīsavagga | 116 | PASS | PASS | PASS | PASS | PASS (0/0) | `046bc5f76c19` |
| `sn8_b02` | Phiên 4.3 | SN 8.5–8.8 Phẩm 1 Vaṅgīsavagga | 158 | PASS | PASS | PASS | PASS | PASS (0/0) | `959ef31c9db2` |
| `sn8_b03` | Phiên 4.3 | SN 8.9–8.12 Phẩm 1 Vaṅgīsavagga | 102 | PASS | PASS | PASS | PASS | PASS (0/1) | `7fc6b9ee89a0` |
| `sn9_b01` | Phiên 4.3 | SN 9.1–9.6 Phẩm 1 Vanavagga | 124 | PASS | PASS | PASS | PASS | PASS (0/0) | `9e599066d316` |
| `sn9_b02` | Phiên 4.3 | SN 9.7–9.11 Phẩm 1 Vanavagga | 82 | PASS | PASS | PASS | PASS | PASS (0/0) | `8706e393edd2` |
| `sn9_b03` | Phiên 4.4 | SN 9.12–9.14 Phẩm 1 Vanavagga | 83 | PASS | PASS | PASS | PASS | PASS (0/0) | `648e06ece392` |
| `sn10_b01` | Phiên 4.4 | SN 10.1–10.6 Phẩm 1 Indakavagga | 153 | PASS | PASS | PASS | PASS | PASS (0/1) | `b3e679004290` |
| `sn10_b02` | Phiên 4.4 | SN 10.7–10.11 Phẩm 1 Indakavagga | 144 | PASS | PASS | PASS | PASS | PASS (0/0) | `cd7d83a1b2ac` |
| `sn10_b03` | Phiên 4.4 | SN 10.12 trọn bài Phẩm 1 Indakavagga | 87 | PASS | PASS | PASS | PASS | PASS (0/0) | `cb2f18350b77` |
| `sn11_b01` | Phiên 4.4 | SN 11.1–11.3 Phẩm 1 Paṭhamavagga | 138 | PASS | PASS | PASS | PASS | PASS (0/0) | `21556798dabb` |
| `sn11_b02` | Phiên 4.4 | SN 11.4–11.5 Phẩm 1 Paṭhamavagga | 135 | PASS | PASS | PASS | PASS | PASS (0/1) | `292d1b4d85c7` |
| `sn11_b03` | Phiên 4.4 | SN 11.6–11.10 Phẩm 1 Paṭhamavagga | 121 | PASS | PASS | PASS | PASS | PASS (0/2) | `374827659e2f` |
| `sn11_b04` | Phiên 4.4 | SN 11.11–11.15 Phẩm 2 Dutiyavagga | 137 | PASS | PASS | PASS | PASS | PASS (0/0) | `8543a40206ce` |
| `sn11_b05` | Phiên 4.4 | SN 11.16–11.20 Phẩm 2 Dutiyavagga | 159 | PASS | PASS | PASS | PASS | PASS (0/0) | `6e08231e50a2` |
| `sn11_b06` | Phiên 4.4 | SN 11.21–11.25 trọn Phẩm 3 Tatiyavagga | 117 | PASS | PASS | PASS | PASS | PASS (0/0) | `ec69bea9ac19` |

- **Kết quả Gate 2 (`gate2_report.json`):** **`60/60`** lô PASS (`0` lỗi cứng, `17` cảnh báo mềm đều đã giải trình: đại từ enclitic/nghi vấn `no`, phép vắt dòng phủ định, và nghĩa ẩn dụ `nibbāna`).
- **Tổng hợp Hội đồng 3 Tác tử (60 lô trọn Tập 1 *Sagāthavagga*, 180/180 Subagent `0%` nén ngữ cảnh):** Giám định mù `R1-BLIND` nêu **`1174`** phát hiện (`20` HIGH, `243` MEDIUM, `911` LOW); Phân xử viên `T2` thực hiện **`1174`** phán quyết (**`815` ACCEPTED + `239` MODIFIED = `1054`** hiệu đính/đồng bộ, **`89` REJECTED** có dẫn chứng TM khóa cứng và ngữ căn Pāli), biên soạn **`593`** chú thích ngữ văn học chuyên sâu và **`1447`** ghi chú đối chiếu bản cố HT. Thích Minh Châu.
- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`42,467` mệnh đề chuẩn** đồng bộ xuyên Tiểu Bộ Kinh, Trường Bộ Kinh, Trung Bộ Kinh và Tập 1 Tương Ưng Bộ Kinh (`SN 1–SN 11`).

---

## 2. Điểm Hiệu Đính Ngữ Văn Học Tiêu Biểu (So Với Bản Cố HT. Thích Minh Châu)

*Ghi chú trình bày: các trích dẫn bản số hóa đối chiếu trong bảng dưới đây đã được chuẩn hóa ký tự Unicode U+00D0 về Đ và đồng bộ chính tả hiện đại để bảo đảm tính nhất quán của tệp báo cáo; nguyên văn đối chiếu giữ nguyên trong nhật ký kiểm toán gốc.*

### SN 1.1 — Kinh Vượt Bộc Lưu (*Oghataraṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.1:1.2` | *ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati jetavane anāthapiṇḍikassa ārāme.* | tại vườn ông Anāthapiṇḍika (Cấp Cô Độc) | Một thời, Thế Tôn trú tại Xá-vệ, ở Kỳ Viên, khu vườn của ông Anāthapiṇḍika. | REJECTED R1-01: giữ ‘Anāthapiṇḍika’ khớp tiền lệ 160/164 lượt (97,6%) trong toàn kho *_final.json. |
| `sn1.1:1.4` | *“kathaṁ nu tvaṁ, mārisa, oghamatarī”ti?* |  | “Thưa bậc Tôn quý, làm sao Ngài đã vượt qua bộc lưu?” | Xử lý nhất quán danh xưng mārisa (sn1.1:1.4, 1.6; sn1.2:2.1, 4.1) là 'thưa Tôn giả' (lời xưng hô cung kính của chư Thiên đối với bậc đáng tôn kính, phân biệt với bhante = 'bạch Thế Tôn' và đối xứng với āvuso = 'này Hiền giả' khi Thế Tôn đáp lại). Sujato dịch đảo sắc thái ('Good fellow' / 'respectable sir'). Ogha giữ thuật ngữ chuẩn 'bộc lưu' (dòng lũ luân hồi/tứ bộc lưu). |
| `sn1.1:1.5` | *“Appatiṭṭhaṁ khvāhaṁ, āvuso, anāyūhaṁ oghamatarin”ti.* |  | “Này Hiền giả, không đứng lại, không vùng vẫy, Ta đã vượt qua bộc lưu.” | Hiệu đính anāyūhaṁ/āyūhāmi (cũng ở 1.6, 1.8, 1.9, 2.3): căn √yūh nghĩa là gắng sức, vùng vẫy, bơi chống dòng (chú giải: vāyamāmi), tương phản với santiṭṭhāmi (đứng lại). HTMC dịch 'bước tới' làm mờ ẩn dụ dòng lũ ogha. Ở 1.8, nibbuyhāmi (thụ động nī+√vah) dịch chính xác là 'bị cuốn trôi' thay vì 'trôi giạt'. |
| `sn1.1:2.2` | *brāhmaṇaṁ parinibbutaṁ;* |  | vị Bà-la-môn hoàn toàn tịch tịnh, | Parinibbutaṁ có tiền tố pari- nhấn mạnh 'hoàn toàn' (đã dập tắt trọn vẹn phiền não, kilesaparinibbāna), tránh dùng 'viên tịch' dễ hiểu nhầm thành nhập diệt thân xác. |
| `sn1.1:3.4` | *“samanuñño me satthā”ti bhagavantaṁ abhivādetvā padakkhiṇaṁ katvā tatthevantaradhāyīti.* |  | “Bậc Đạo Sư tán thành ta”, bèn đảnh lễ Thế Tôn, đi vòng quanh giữ phía hữu hướng về Ngài, rồi biến mất ngay tại đó. | Giữ đúng danh hiệu satthā = 'Bậc Đạo Sư' (HTMC đổi thành 'Thế Tôn') và làm rõ động tác đi vòng quanh (padakkhiṇaṁ katvā) thay vì chỉ ghi 'thân phía hữu hướng về Ngài'. |

### SN 1.2 — Kinh Giải Thoát (*Nimokkhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.2:5.1` | *“Nandībhavaparikkhayā,* |  | “Do sự đoạn tận hỷ và hữu, | Nandībhava theo chú giải đọc theo hợp từ song song (dvanda: nandiyā ca bhavassa ca) là 'hỷ và hữu' (Sujato đọc theo tatpuruṣa: 'relish for rebirth'). Đồng thời chuẩn hóa chính tả toàn dân 'sinh' thay vì dạng cũ của 'sinh' (tại sn1.2:2.1, 3.1, 4.1, 5.5). |

### SN 1.3 — Kinh Đưa Đến Đoạn Tận (*Upanīyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.3:0.3` | *Upanīyasutta* |  | Kinh Bị Dắt Dẫn (Upanīyasutta) | HTMC thêm chữ 'Đoạn Tận' không có trong nhan đề Pāli Upanīyasutta (upanīyati = bị dẫn dắt đến già và chết) và có ký tự lỗi ETH (U+00D0) cùng dấu gạch thừa. |
| `sn1.3:2.2` | *Jarūpanītassa na santi tāṇā;* |  | người bị dẫn đến già không có chỗ che chở; | Hiệu đính trọng yếu từ tāṇā (cũng lặp ở sn1.3:3.2): tāṇa nghĩa là nơi che chở, chỗ nương tựa, sự hộ vệ (shelter/refuge, đối chiếu Dhp 288 na santi puttā tāṇāya). HTMC dịch nhầm thành 'nơi dừng bước'. Ngoài ra tại 2.4 và 3.4: bỏ chữ 'chơn' thêm thừa trong 'chơn an lạc', và dịch lokāmisaṁ sát ẩn dụ là 'mồi nhử thế gian' thay vì làm nhẹ thành 'thế lợi'. |

### SN 1.4 — Kinh Thời Gian Trôi Qua (*Accentisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.4:2.1` | *“Accenti kālā tarayanti rattiyo,* |  | “Thời gian qua đi, những đêm trôi nhanh, | Gốc Pāli chỉ ghi rattiyo (những đêm, không có 'ngày'), tarayanti (vượt qua/trôi nhanh), và vayoguṇā (các giai đoạn của đời người, không thu hẹp thành riêng 'buổi thanh xuân' như HTMC). |

### SN 1.5 — Kinh Bao Nhiêu Phải Cắt Đoạn (*Katichindasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.5:3.2` | *pañca cuttari bhāvaye;* |  | và tu tập thêm năm nữa; | Bảo toàn khớp TM và nguyên văn Pāli, loại bỏ chú thích ngoặc đơn '(lực)' do HTMC chèn thêm từ chú giải (bốn nhóm 'năm' pañca đều giữ đúng số học 5–5–5–5). |

### SN 1.6 — Kinh Tỉnh Giác (*Jāgarasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.6:2.1` | *“Kati jāgarataṁ suttā,* |  | “Bao nhiêu ngủ giữa những người thức, | Giữ nguyên cấu trúc câu đố Pāli (số lượng 'năm' pañca lặp 4 lần trong câu đáp 3.1–3.4), không tự chèn danh từ 'pháp' hay 'việc làm' vốn do HTMC diễn giải từ chú giải. |

### SN 1.7 — Kinh Không Liễu Tri (*Appaṭividitasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.7:3.3` | *Te sambuddhā sammadaññā,* |  | họ hoàn toàn tỉnh thức, nhờ biết rõ chân chánh, | Cũng áp dụng cho sn1.8:3.3. Pāli chỉ dùng sambuddhā (đã tỉnh thức, đối xứng với suttā/pabujjhituṁ ở kệ hỏi), KHÔNG dùng sammāsambuddhā (bậc Chánh Đẳng Giác). Dịch 'chứng Chánh đẳng giác' như HTMC dễ gây lẫn giáo lý giữa bậc Thánh đệ tử và vị Phật Chánh Đẳng Giác. |

### SN 1.8 — Kinh Mê Loạn (*Susammuṭṭhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.8:0.3` | *Susammuṭṭhasutta* |  | Kinh Hết Sức Lầm Lẫn (Susammuṭṭhasutta) | Susammuṭṭha (su- + sammuṭṭha < saṁ+mus) mang nghĩa 'hết sức mê lẫn/lầm lạc/mê mờ'; không chứa nghĩa 'đắm say' như HTMC thêm vào ở sn1.8:2.1. |

### SN 1.9 — Kinh Mong Muốn Kiêu Mạn (*Mānakāmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.9:2.2` | *Na monamatthi asamāhitassa;* |  | người không định tĩnh không có hạnh bậc Mâu-ni; | Mona là phẩm hạnh/trí tịch mặc của bậc Mâu-ni (muni; chú giải giảng là ñāṇa); maccudheyya là cõi/lãnh địa Tử thần (khác với māra) kèm ẩn dụ vượt bờ bên kia (tareyya pāraṁ). |
| `sn1.9:3.2` | *Sucetaso sabbadhi vippamutto;* |  | tâm ý trong sáng, giải thoát về mọi mặt, | Hiệu đính 3 điểm ở HTMC: sucetaso (su-cetasa = tâm ý tốt đẹp/thanh tịnh, không phải 'tư sát'); sabbadhi vippamutto (giải thoát mọi nơi, không thêm 'phiền trược'); và loại bỏ chữ '(giới)' bị lỗi biên tập/chú xen trong bản số hóa HTMC ở 3.3. |

### SN 1.10 — Kinh Rừng Núi (*Araññasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.10:2.2` | *santānaṁ brahmacārinaṁ;* |  | an tịnh, sống đời Phạm hạnh, | Santānaṁ (số nhiều sở hữu của santa) nghĩa là 'an tịnh', không phải ariyānaṁ ('bậc Thánh'). Ở 4.4, luto là 'bị cắt/đốn lìa', chính xác hơn 'rời cành' (cây lau không có cành). Ở 5.0–5.6, dịch đầy đủ kệ tóm tắt uddāna (HTMC và Sujato đều bỏ trống), trong đó dasamo = 'thứ mười' và vutto = 'được thuyết' (từ √vac). |

### SN 1.11 — Kinh Vườn Hoan Hỷ (*Nandanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.11:0.2` | *2. Nandanavagga* |  | 2. Phẩm Vườn Hoan Hỷ (Nandanavagga) | Bảo toàn dấu phụ MS Nandanavagga và Nandanasutta kèm tên Việt quen thuộc; nối mạch chơi chữ căn √nand với sn1.12 Nandatisutta. |
| `sn1.11:1.2` | *ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati jetavane anāthapiṇḍikassa ārāme.* |  | Một thời, Thế Tôn trú tại Xá-vệ, ở Kỳ Viên, khu vườn của ông Anāthapiṇḍika. | Chuẩn hóa theo Hiến pháp v1.1.0-LOCKED (Xá-vệ, Kỳ Viên, Anāthapiṇḍika đúng dấu phụ MS) và sửa ký tự lỗi Đ (U+00D0) trong bản cũ HTMC. |
| `sn1.11:2.1` | *“Bhūtapubbaṁ, bhikkhave, aññatarā tāvatiṁsakāyikā devatā nandane vane accharāsaṅghaparivutā ...* | thọ hưởng năm thiên dục công đức | “Thuở xưa, này các Tỷ-kheo, có một vị Thiên thuộc cõi Đao Lợi, tại vườn Hoan Hỷ, có đoàn Thiên nữ vây quanh, được đầy đủ v... | Tiếp nhận R1-04 và hiệu đính ngoài R1 của T2: sửa ‘năm dục công đức’ (0 lượt toàn kho *_final.json) thành ‘năm dục trưởng dưỡng’ (67 lượt, khớp mn151_b01 R1-06). |
| `sn1.11:3.3` | *Āvāsaṁ naradevānaṁ,* |  | Nơi trú ngụ của hàng chư Thiên tôn quý, | Sửa cách tách ghép naradevānaṁ: HTMC hiểu là hai hạng 'Trời, Người' (dvanda), song ngữ cảnh tidasānaṁ yasassinaṁ đứng đồng vị sở hữu cách số nhiều cho thấy naradevānaṁ chỉ chư Thiên bậc tôn chủ (lordly gods) trú tại vườn Nandana của cõi Đao Lợi. |
| `sn1.11:5.2` | *yathā arahataṁ vaco;* |  | Lời của các bậc A-la-hán là thế nào: | Arahataṁ là sở hữu cách số nhiều ('các bậc A-la-hán'), không phải số ít như bản cũ HTMC; đồng thời thống nhất gạch nối A-la-hán. |
| `sn1.11:5.4` | *uppādavayadhammino;* |  | Có bản chất sinh khởi và hoại diệt; | Chuẩn hóa chính tả 'sinh' (bỏ dạng cũ của 'sinh'); đổi 'tự tánh' thành 'bản chất' tránh hàm nghĩa svabhāva hậu kỳ; sửa 'Nhiếp chúng' thành 'Sự an tịnh của chúng' sát nguyên nghĩa vūpasamo (lắng dịu, an tịnh, tịch diệt). |

### SN 1.12 — Kinh Vui Thích (*Nandatisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.12:0.3` | *Nandatisutta* |  | Kinh Hoan Hỷ (Nandatisutta) | Dùng 'Hoan Hỷ' ở tiêu đề để phản ánh rõ mối liên kết ngữ căn √nand với sn1.11 Nandanavagga/Nandanasutta và khớp TM sn1.12:2.1–2.2; chuẩn hóa 'sinh y' của HTMC sang chính tả toàn dân 'sinh y' (upadhi = nền tảng/y chỉ tạo sinh hữu). |

### SN 1.13 — Kinh Không Gì Bằng Con (*Natthiputtasamasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.13:0.3` | *Natthiputtasamasutta* |  | Kinh Không Gì Bằng Con (Natthiputtasamasutta) | Lược bỏ dòng chú giải tương đương Hán tạng (Tạp 36.14, Biệt Tạp 12.19) không có trong MS Pāli; dịch sát vuṭṭhi là 'cơn mưa' (không thêm 'rào') và giữ phụ từ nhấn mạnh ve ('thật'). |

### SN 1.14 — Kinh Sát-đế-lỵ (*Khattiyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.14:0.3` | *Khattiyasutta* |  | Kinh Sát-đế-lỵ (Khattiyasutta) | Dùng đúng thuật ngữ Phật học 'Sát-đế-lỵ' (bỏ dạng rút gọn Sát-lỵ và lỗi Đ, không Tây hóa thành aristocrat); komārī dịch sát nghĩa NCPED (cô dâu/thiếu nữ trinh nguyên kết hôn lần đầu); bhariyā dịch là 'các người vợ' (không dùng 'thê thiếp'); sussūsā và assavo cùng gốc √su (lắng nghe -> biết vâng lời), khác sắc thái 'nhu thuận / trung thành' của HTMC; ājānīyo giữ sát 'giống thuần chủng' không tự ý thêm danh từ 'ngựa'. |

### SN 1.15 — Kinh Tiếng Vang Rừng Sâu (*Saṇamānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.15:0.3` | *Saṇamānasutta* |  | Kinh Tiếng Vang Rừng Sâu (Saṇamānasutta) | Bỏ phụ đề '(hay Thân tịch tịnh)' không có trong MS Pāli; bảo toàn nguyên văn điệp kệ sn1.15:1.1–1.3 == 2.1–2.3; dịch sát paṭibhāti maṁ ('hiện lên với ta'), không thêm động từ 'run' như HTMC. |

### SN 1.16 — Kinh Ngủ Gục Biếng Nhác (*Niddātandīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.16:1.2` | *Aratī bhattasammado;* |  | Chán nản và lờ đờ sau bữa ăn; | Hiệu đính bhattasammado theo NCPED ('drowsiness after a meal' = mê mệt sau bữa ăn, không phải chỉ 'ăn quá độ'); bảo toàn điệp kệ song song 1.1–1.2 == 2.1–2.2 và chính tả 'chúng sinh'. |

### SN 1.17 — Kinh Khó Làm (*Dukkarasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.17:2.1` | *“Katihaṁ careyya sāmaññaṁ,* |  | “Được mấy ngày vị ấy sống đời Sa-môn, | Bỏ phụ đề '(hay Con rùa)'; giữ trọn 1 khung trích dẫn duy nhất từ sn1.17:2.1 đến 3.4 đúng nguyên bản MS Pāli (2.4 kết 'ti.' không đóng ngoặc kép); giải thích parinibbuto ở ngữ cảnh vị Tỷ-kheo đang tu tập là 'hoàn toàn tịch tịnh' (tắt nguội phiền não), tránh hiểu nhầm nghĩa viên tịch. |

### SN 1.18 — Kinh Tàm Quý (*Hirīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.18:0.3` | *Hirīsutta* |  | Kinh Tàm (Hirīsutta) | Sửa tiêu đề HTMC 'Tàm Quý' thành 'Kinh Tàm' vì Pāli chỉ nêu hirī (tàm), không nhắc ottappa (quý); dịch apabodhati theo NCPED ('wards off; keeps clear of, avoids' = tránh xa, đối chiếu Sujato 'cognizant of blame'); không thêm chữ 'bóng' trước 'ngọn roi' (kasā); lược bỏ dòng dôi 'Vị ấy đạt kết quả,' không có trong 4 pāda gốc Pāli sn1.18:2.1–2.4. |

### SN 1.19 — Kinh Am Tranh (*Kuṭikāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.19:0.3` | *Kuṭikāsutta* |  | Kinh Am Nhỏ (Kuṭikāsutta) | Bảo toàn cấu trúc điệp 3 vòng (1.1–1.4, 2.1–2.4, 5.1–5.4) và thể nghi vấn kacci ('Phải chăng', trong khi HTMC dịch như câu trần thuật) đối ứng trợ từ khẳng định taggha ('Quả thật'); dịch sát kuṭikā -> 'am nhỏ' (không thêm 'tranh') và kulāvakā -> 'tổ nhỏ' (không thêm 'ấm'); xác định rõ vai thoại (kệ 1, 3, 5 là vị Thiên hỏi/tán thán; kệ 2, 4 là Thế Tôn đáp) và dùng đại từ trung tính trang nghiêm 'tôi/Ngài' và 'ông/Ta' thay vì 'Con/Ông'; dùng đúng thuật ngữ khóa taṇhā -> 'khát ái'. |

### SN 1.20 — Kinh Samiddhi (*Samiddhisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.20:0.2` | *2. Nandanavagga* | II: Phẩm Vườn Hoan Hỷ | 2. Phẩm Vườn Hoan Hỷ (Nandanavagga) | Giữ nguyên tên phẩm chuẩn Mahāsaṅgīti 'Nandanavagga' theo quy chuẩn v1.1.0-LOCKED (đồng nhất với colophon sn1.20:28.5 'Nandanavaggo dutiyo'). |
| `sn1.20:1.4` | *Tapode gattāni parisiñcitvā paccuttaritvā ekacīvaro aṭṭhāsi gattāni pubbāpayamāno.* | Sau khi tắm rửa tay chân, ra khỏi suối nước nóng, Tôn giả đứng, đắp một tấm y để phơi tay chân cho khô. | Sau khi tắm rửa thân mình ở Tapodā và bước lên khỏi nước, Tôn giả chỉ đắp một tấm y, đứng hong khô thân mình. | Hiệu đính dấu phụ Pāli từ bản [TM] ghi thiếu ('Tapoda') sang chuẩn Mahāsaṅgīti 'Tapodā' (tương tự ở sn1.20:9.2); đồng thời dịch chính xác 'gattāni' là 'thân mình' thay vì thu hẹp thành 'tay chân' như HTMC. |
| `sn1.20:2.1` | *“Abhutvā bhikkhasi bhikkhu,* | Không hưởng, Ông khất thực, / Nay khất thực, không hưởng, / Hãy hưởng rồi khất thực, / Chớ uổng phí thời gian. | “Chưa thọ hưởng đã khất thực, này Tỷ-kheo, | Sửa lỗi phủ định của HTMC ở câu 2 ('na hi bhutvāna bhikkhasi' không phải 'Nay khất thực, không hưởng' mà là 'chứ chẳng hưởng rồi mới khất thực'). Khác với Sujato chỉ dịch 'eat', dùng 'hưởng' để bảo toàn lối chơi chữ kép của căn √bhuj (vừa là ăn uống trước khi đi khất thực, vừa gợi ý hưởng dục lạc như vị Thiên nói rõ ở 4.3 'Bhuñja... mānusake kāme'), và giữ 'Tỷ-kheo' khóa cứng cho 'bhikkhu' (lặp lại nhất quán ở sn1.20:10.1–10.4). |
| `sn1.20:3.1` | *“Kālaṁ vohaṁ na jānāmi,* | Thời Ông, ta không biết. / Thời ta, ẩn không hiện. | “Ta thật chẳng biết rõ thời khắc, | Hiệu đính lỗi hiểu nhầm đại từ nghiêm trọng trong HTMC: 'vohaṁ' là tiểu từ nhấn mạnh 've/vo' + 'ahaṁ' ('Ta thật...'), KHÔNG phải đại từ sở hữu 'Thời Ông' (cũng tương tự 'channo kālo' không có chữ 'của ta' như 'Thời ta'). Đối chiếu khớp với Sujato ('I actually don't know the time; it's hidden and unseen'). Lặp lại nhất quán ở sn1.20:12.1–12.2. |
| `sn1.20:4.4` | *mā sandiṭṭhikaṁ hitvā kālikaṁ anudhāvī”ti.* | Chớ có bỏ hiện tại mà chạy theo những gì bị thời gian chi phối. | đừng bỏ điều thiết thực hiện tại mà chạy theo điều lệ thuộc thời gian.” | Chuẩn hóa cặp thuật ngữ đối lập cốt lõi 'kālika' (lệ thuộc thời gian / phải chờ thời gian mới có quả, đối chiếu NCPED 'dependent on time; temporary or delayed' và Sujato 'takes effect over time') đối ứng trực tiếp với 'akālika' (không lệ thuộc thời gian) ở 5.4, 6.2, 14.5, 15.3. Cách dịch 'bị thời gian chi phối' của HTMC dễ gây hiểu nhầm sang nghĩa 'vô thường'. |
| `sn1.20:5.1` | *“Na khvāhaṁ, āvuso, sandiṭṭhikaṁ hitvā kālikaṁ anudhāvāmi.* | —Này Hiền giả, ta không bỏ hiện tại và chạy theo những gì bị thời gian chi phối. | “Này Hiền giả, tôi không bỏ điều thiết thực hiện tại mà chạy theo điều lệ thuộc thời gian. | Bản Sujato lược gọn chỉ còn 'I’m not, respectable sir.' Bản T1 giữ nguyên 1–1 toàn bộ mệnh đề Pāli Mahāsaṅgīti. |
| `sn1.20:5.3` | *Kālikā hi, āvuso, kāmā vuttā bhagavatā bahudukkhā bahupāyāsā; ādīnavo ettha bhiyyo.* | Này Hiền giả, Thế Tôn đã nói, các dục bị thời gian chi phối, nhiều khổ đau, nhiều phiền não (Upàyàsà); nguy hiểm ở đấy càng nhiều hơn. | Vì, này Hiền giả, Thế Tôn đã dạy rằng các dục là lệ thuộc thời gian, nhiều khổ đau, nhiều sầu não; sự tai hại ở đó lại càn... | Loại bỏ chú thích sai dấu phụ '(Upàyàsà)' của HTMC và dịch 'bahupāyāsā' là 'nhiều não hại' (phân biệt rõ với 'phiền não' = kilesa). |
| `sn1.20:5.4` | *Sandiṭṭhiko ayaṁ dhammo akāliko ehipassiko opaneyyiko paccattaṁ veditabbo viññūhī”ti.* | Còn pháp này thuộc về hiện tại, không bị thời gian chi phối, đến để mà thấy, có khả năng hướng thượng, chỉ người trí mới tự mình giác hiểu. | Còn Pháp này là thiết thực hiện tại, không lệ thuộc thời gian, đến để mà thấy, có khả năng hướng thượng, được người có trí... | Khóa cặp đối lập 'akāliko' ('không lệ thuộc thời gian') với 'kālikā' ở 5.3, dùng 'Pháp' thống nhất cho 'dhamma' (kiểm tra đối chiếu cũng xác nhận từ 'navadvāraṁ' và 'sīla' không xuất hiện trong bản gốc Mahāsaṅgīti bài SN 1.20 này). Đồng thời bỏ từ hạn định 'chỉ... mới' do HTMC tự thêm ở vế 'paccattaṁ veditabbo viññūhi' (sở dụng cách số nhiều chỉ tác nhân 'được người có trí tự mình giác hiểu'). |
| `sn1.20:7.1` | *“Ahaṁ kho, āvuso, navo acirapabbajito adhunāgato imaṁ dhammavinayaṁ.* | —Này Hiền giả, tôi là người mới xuất gia, mới đến đây không bao lâu. Tôi không thể giải thích rộng rãi cho Ông pháp và luật này. | “Này Hiền giả, tôi là người còn mới, xuất gia chưa lâu, vừa mới đến với Pháp và Luật này. | Hiệu đính ngắt cú pháp theo đúng Pāli: 'imaṁ dhammavinayaṁ' là tân ngữ của 'adhunāgato' (mới đến với Pháp và Luật này) ở câu 7.1, không phải tân ngữ của 'ācikkhituṁ' ở câu 7.2 như HTMC gộp nhầm. |
| `sn1.20:9.1` | *“Idhāhaṁ, bhante, rattiyā paccūsasamayaṁ paccuṭṭhāya yena tapodā tenupasaṅkamiṁ gattāni pari...* | Dịch đầy đủ [Vi-n 10]–[Vi-n 16] (nhưng bỏ mất dấu ngoặc đơn/kép phân cấp thống nhất). | “Bạch Thế Tôn, tại đây con thức dậy lúc gần rạng sáng và đi đến suối nước nóng Tapodā để tắm rửa thân mình. | Bản EN Sujato để trống hoàn toàn các phân đoạn lặp từ sn1.20:9.1 đến sn1.20:17.3. Bản T1 khôi phục đầy đủ 1–1 theo nguyên bản Pāli Mahāsaṅgīti, giữ nhất quán từng câu chữ với 1.3–8.2 và cân bằng ngoặc kép/đơn tuyệt đối. |
| `sn1.20:21.2` | *Akkhātāraṁ na maññati;* | Họ không có tưởng tri, / Những điều được nói ra. / Đối với vị như vậy, / Lỗi lầm nhất định không. | Vị ấy không tưởng chấp người diễn đạt; | Hiệu đính hai lỗi dịch nghiêm trọng của HTMC: (1) 'akkhātāraṁ' là danh từ chỉ tác nhân ('người diễn đạt / người nói'), không phải 'những điều được nói ra'; (2) 'vajjā' là động từ nguyện cách ngôi thứ ba của √vac ('có thể gọi tên / mô tả'), không phải danh từ 'vajja' ('lỗi lầm'), đối chiếu tương đồng Sn 1076 và bản dịch Sujato ('by which they might be described'). Đồng thời thay ký tự 'Đ' (U+00D0) thành 'Đ' chuẩn. |
| `sn1.20:21.5` | *Sace vijānāsi vadehi yakkhā”ti.* | Nếu các Ông có biết, / Hãy nói lên Dạ-xoa. | Nếu hiểu được, hãy nói lên đi, này Dạ-xoa.” | Sửa số nhiều sai 'các Ông' của HTMC về đúng ngôi số ít 'vijānāsi' và giữ thuật ngữ kinh điển 'Dạ-xoa' (thay vì Sujato 'spirit') để thể hiện đúng sự chuyển đổi từ vựng trong Pāli từ 'devatā' sang 'yakkha' ở các câu kệ 21.5, 23.5, 26.1. |
| `sn1.20:23.1` | *“Samo visesī uda vā nihīno,* | Bằng, thắng hay thua Ta, / Nghĩ vậy đấu tranh khởi; | “Kẻ nào khởi tưởng ‘bằng, hơn, hay là kém’, | Loại bỏ đại từ 'Ta' do HTMC tự thêm vào câu đầu ('Samo visesī uda vā nihīno' chỉ nêu ba kiểu so đo tổng quát: bằng, hơn, kém). |
| `sn1.20:25.1` | *“Pahāsi saṅkhaṁ na vimānamajjhagā,* | Hãy từ bỏ tính toán, / Không chạy theo hư tưởng, / Từ bỏ mọi tham ái, / Đối danh sắc ở đời, / Vị ấy đoạn triền phược, / Không lo âu, không ái. | “Vị đã bỏ phân định, chẳng rơi vào kiêu mạn, | Sửa thì động từ quá khứ/bất định (aorist 'pahāsi', 'ajjhagā', 'acchecchi' miêu tả bậc A-la-hán, không phải mệnh lệnh 'Hãy...'), dịch 'saṅkhaṁ' là 'tính toán' (từ saṅkhā, không phải vỏ ốc 'saṅkha'), dịch 'vimānaṁ' sát nghĩa bình chú và Sujato là 'kiêu mạn' (vi-māna), giữ khóa cứng 'khát ái' (taṇhā) và 'danh sắc' (nāmarūpa), và phân biệt 'nirāsaṁ' ('không mong cầu') với 'taṇhā' thay vì lặp 'không ái' như HTMC. |
| `sn1.20:28.4` | *Dukkhaṁ na sevetha anatthasaṁhitan”ti.* | Không khổ hạnh ép xác, / Vô bổ, không lợi ích. | Chớ nên theo đuổi điều khổ đau không lợi ích.” | Nguyên bản Pāli chỉ ghi 'dukkhaṁ anatthasaṁhitaṁ' (điều khổ đau không liên hệ mục đích / không lợi ích), không có từ 'ép xác' hay 'khổ hạnh' như HTMC đưa lời bình giải vào chánh văn (tương đồng cách dịch thận trọng của Sujato 'what's painful and pointless'). |
| `sn1.20:28.5` | *Nandanavaggo dutiyo.* | (Lược bỏ hoàn toàn) | Phẩm Vườn Hoan Hỷ thứ hai (Nandanavagga). | Cả bản HTMC lẫn bản EN Sujato đều bỏ trống phần kết Phẩm 2 và bài kệ tóm tắt Tassuddānaṁ (sn1.20:28.5–29.6). Bản T1 phục hồi đầy đủ 8 phân đoạn theo chuẩn Mahāsaṅgīti, đối chiếu chính xác 10 nhan đề kinh SN 1.11–SN 1.20. |

### SN 1.21 — Kinh Ngọn Giáo (*Sattisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.21:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên ở Xá-vệ. | Thống nhất bảng địa danh quen thuộc v1.1.0-LOCKED (Sāvatthī -> Xá-vệ) và sửa ký tự lỗi Unicode 'Đ' (U+00D0) sang 'Đ' chuẩn (U+0110). |

### SN 1.23 — Kinh Rối Rắm (Jaṭā) (*Jaṭāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.23:0.3` | *Jaṭāsutta* |  | Kinh Rối Rắm (Jaṭāsutta) | Sát nghĩa gốc jaṭā (búi tóc/đám rối rắm của cành cây và ái dục) thay vì 'triền phược' (thường ứng với bandhana/saṁyojana); khôi phục nghĩa chủ động của vijaṭaye (tháo gỡ/gỡ rối). |
| `sn1.23:2.3` | *Ātāpī nipako bhikkhu,* |  | vị Tỷ-kheo nhiệt tâm, sáng suốt, | Theo TM và NCPED (nipaka = intelligent, clever, adept), dịch 'sáng suốt' sát hơn 'thận trọng'. Ở 1.3 rút 'vì thế' dư thừa của TM để giữ gọn cấu trúc 'taṁ taṁ ... pucchāmi' và bảo toàn dấu phụ 'Gotama'. |

### SN 1.24 — Kinh Chế Ngự Tâm (*Manonivāraṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.24:2.2` | *Na mano saṁyatattamāgataṁ;* |  | cũng chớ ngăn chặn ý đã đạt tự chế; | Cụm saṁyatattamāgataṁ là phân từ quá khứ bổ nghĩa cho mano (tâm đã đạt tới sự tự chế), tiếp nối phép tỉnh lược động từ nivāraye từ 2.1. Cách dịch Sujato khiến câu 2.2 trở thành mệnh đề trần thuật lệch cú pháp Pāli. Ở 2.3 giữ đúng pāpakaṁ = 'điều ác' (không thêm 'pháp'). |

### SN 1.26 — Kinh Ánh Sáng (*Pajjotasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.26:3.1` | *Atha aggi divārattiṁ,* |  | Còn ngọn lửa cả ngày lẫn đêm | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 1.30 — Kinh Eṇijaṅgha (Bắp Chân Sơn Dương) (*Eṇijaṅghasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.30:2.2` | *manochaṭṭhā paveditā;* |  | và ý được tuyên thuyết là thứ sáu; | Khớp chốt số học pañca kāmaguṇā ('năm dục trưởng dưỡng', đồng bộ TM) và phục hồi động từ paveditā ('được tuyên thuyết') bị lược ở bản HTMC; giữ sát mano (không thêm chữ 'căn'). |

### SN 1.31 — Kinh Với Người Thiện (*Sabbhisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.31:0.2` | *4. Satullapakāyikavagga* |  | 4. Phẩm Satullapakāyika | Giữ nguyên chính tả MS Satullapakāyikavagga để bảo toàn danh xưng nhóm chư Thiên đặc thù; không rút gọn thành 'Quần Tiên' (HTMC) hay diễn giải thành 'Hundred Felicities' (Sujato). |
| `sn1.31:1.3` | *Atha kho sambahulā satullapakāyikā devatāyo abhikkantāya rattiyā abhikkantavaṇṇā kevalakappa...* | rất nhiều quần tiên Satullapa, sau khi đêm đã gần mãn... | Rồi nhiều vị Thiên thuộc hội chúng Satullapakāyika, khi đêm đã về khuya, với dung sắc thù thắng tỏa sáng toàn bộ Kỳ Viên, ... | Bảo toàn đầy đủ chính tả MS Satullapakāyika và hiệu đính abhikkantāya rattiyā là 'khi đêm đã về khuya' (đồng bộ sn1_b01, sn1_b03). |
| `sn1.31:4.4` | *paññā labbhati nāññato”ti.* |  | trí tuệ có được, chẳng từ nơi khác.” | Phục hồi chính xác sắc thái phủ định nguồn gốc của 'nāññato' (na + aññato: chẳng từ nguồn/nơi nào khác), rõ hơn cách rút gọn 'không gì khác' của HTMC. |
| `sn1.31:10.4` | *sattā gacchanti suggatin”ti.* |  | chúng sinh đi đến thiện thú.” | Chuẩn hóa chính tả 'sinh' (v1.1.0-LOCKED) thay vì dạng cũ của 'sinh', đồng thời dịch đúng động từ 'gacchanti' (đi đến) thay vì dạng cũ của 'sinh'. |
| `sn1.31:12.4` | *sattā tiṭṭhanti sātatan”ti.* | Chúng sinh thường hưởng lạc. | chúng sinh an trụ mãi bền lâu.” | Chuẩn hóa chính tả 'sinh' và bám sát nguyên văn Mahāsaṅgīti 'tiṭṭhanti sātataṁ' thay vì cách hiểu theo gốc sātaṁ. |
| `sn1.31:14.1` | *“Sabbāsaṁ vo subhāsitaṁ pariyāyena, api ca mamapi suṇātha—* |  | “Tất cả các vị đều nói khéo theo một phương diện, tuy nhiên hãy nghe lời Ta nữa— | Lưu ý 'sabbāsaṁ vo' là giống cái số nhiều ứng với 'devatāyo'; dùng 'các vị' thay 'các Ông' của HTMC và giữ dấu '—' khớp nguyên bản MS. |
| `sn1.31:16.2` | *Attamanā tā devatāyo bhagavantaṁ abhivādetvā padakkhiṇaṁ katvā tatthevantaradhāyiṁsūti.* | Quần Tiên ấy hoan hỷ tín thọ lời Thế Tôn dạy. | Những vị Thiên ấy hoan hỷ đảnh lễ Thế Tôn, đi nhiễu quanh hướng vai phải về phía Ngài, rồi biến mất ngay tại chỗ ấy. | Phục hồi đủ 3 hành động nghi lễ bị thay nhầm ở bản số hóa HTMC và diễn đạt sáng rõ padakkhiṇaṁ katvā không cần ngoặc đơn. |

### SN 1.32 — Kinh Xan Tham (*Maccharisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.32:3.1` | *Atha kho aparā devatā bhagavato santike imā gāthāyo abhāsi:* |  | Rồi một vị Thiên khác nói lên những bài kệ này trước Thế Tôn: | Phân biệt chuẩn số nhiều 'imā gāthāyo' (tại sn1.32:3.1, 6.1, 9.1 — mỗi vị đọc 2 bài kệ) với số ít 'imaṁ gāthaṁ' ở sn1.31 và sn1.32:1.3. |
| `sn1.32:8.2` | *bahuneke na dicchare;* |  | có người dư dả chẳng muốn cho; | 'na dicchare' (phủ định của desiderative dā) có nghĩa 'không muốn cho'; sửa lỗi dịch chệch ý của HTMC ('khó, đem cho'). |
| `sn1.32:8.4` | *sahassena samaṁ mitā”ti.* |  | được tính ngang bằng cả một ngàn.” | Bám sát nguyên bản MS 'bằng/đo ngang với một ngàn'; HTMC tự thêm 'đồng vàng' theo ý dẫn giải. |
| `sn1.32:10.3` | *Asanto nānukubbanti,* |  | kẻ bất thiện chẳng làm theo, | Khôi phục phủ định trực tiếp 'nānukubbanti' (na + anukubbanti: chẳng làm theo/bắt chước) và đối chiếu cân xứng với 'sataṁ' (bậc thiện). |
| `sn1.32:16.2` | *Samena dinnassa na agghameti;* | Trị giá không ngang bằng, / Kẻ nghèo, chơn bố thí? | chẳng sánh giá trị vật thí trao cách chánh trực? | Giữ rõ đối lập cách thức samena ↔ visame (sn1.32:17.1) và tránh tự thêm kính ngữ 'bậc'. |
| `sn1.32:17.2` | *Chetvā vadhitvā atha socayitvā;* |  | sau khi đâm chém, giết hại rồi gây sầu khổ; | Đính chính lỗi đảo ngược nghĩa nghiêm trọng của HTMC: 'socayitvā' là bất biến quá khứ thể sai khiến của √suc (gây sầu khổ/hành hạ), hoàn toàn trái ngược với 'làm vơi nỗi sầu'. |

### SN 1.33 — Kinh Lành Thay (*Sādhusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.33:1.3` | *Ekamantaṁ ṭhitā kho ekā devatā bhagavato santike imaṁ udānaṁ udānesi:* |  | Đứng sang một bên, một vị Thiên thốt lên lời cảm hứng này trước Thế Tôn: | Phân biệt chuẩn sn1.33 dùng 'udānaṁ udānesi' (khóa cứng Hiến pháp v1.1: 'thốt lên lời cảm hứng') với sn1.31–1.32 dùng 'gāthaṁ abhāsi'. Chuỗi 6 vị Thiên (sn1.33:2.1–16.4) được đồng bộ nguyên văn các câu điệp lũy tiến. |
| `sn1.33:7.5` | *Appāpi santā bahuke jinanti,* | Một số ít kẻ lành, / Thắng xa số đông người. | dù ít người vẫn thắng được số đông, | Đính chính ngữ pháp phân từ hiện tại santā (= samānā, 'tuy là/đang là'), không nhầm với tính từ santo ('bậc thiện'). |
| `sn1.33:7.7` | *Teneva so hoti sukhī paratthā”ti.* |  | chính nhờ đó vị ấy an vui nơi đời sau.” | Đính chính nhầm từ loại của HTMC: 'parattha' ở đây là trạng từ chỉ cảnh giới ('nơi đời sau/cõi khác'), không phải danh từ 'paratthaṁ' (lợi ích cho người). |
| `sn1.33:10.3` | *Atikkamma so vetaraṇiṁ yamassa,* |  | người ấy vượt qua sông Vetaraṇī của thần Yama, | Giữ nguyên tên riêng MS dòng sông Vetaraṇī và thần Yama; đồng thời tránh lỗi đánh máy 'tàn sản' ở dòng trước của bản số hóa HTMC ([Vi-n 6]). |

### SN 1.34 — Kinh Không Thường Còn (*Nasantisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.34:0.2` | *4. Satullapakāyikavagga* |  | 4. Phẩm Satullapakāyika | Đồng bộ chính xác [TM] và sn1_b05_final.json; giữ nguyên dấu phụ MS Satullapakāyika, không rút gọn thành 'Quần Tiên' (HTMC) hay diễn giải thành 'Hundred Felicities' (Sujato). |
| `sn1.34:6.1` | *Pahāsi saṅkhaṁ na vimānamajjhagā,* | Hãy từ bỏ tính toán, / Không chạy theo hư tưởng, | Đã bỏ sự phân định, chẳng rơi vào kiêu mạn, | Hiểu đúng 'saṅkhaṁ' = saṅkhā (phân định) và 'na vimānamajjhagā' theo Chú giải Spk (chẳng rơi vào kiêu mạn). |
| `sn1.34:7.2` | *(iccāyasmā mogharājā)* |  | (Tôn giả Mogharāja thưa) | Đồng bộ [TM] và bảo toàn dấu phụ chuẩn MS Mogharāja (sửa dấu huyền sai 'Mogharàjà' trong bản số hóa HTMC). |

### SN 1.35 — Kinh Chư Thiên Hay Hiềm Trách (*Ujjhānasaññisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.35:1.2` | *Atha kho sambahulā ujjhānasaññikā devatāyo abhikkantāya rattiyā abhikkantavaṇṇā kevalakappaṁ...* |  | Rồi nhiều vị Thiên thuộc hội chúng Ujjhānasaññika, khi đêm đã về khuya, với dung sắc thù thắng tỏa sáng toàn bộ Kỳ Viên, đ... | Bảo toàn chính tả dấu phụ MS 'Ujjhānasaññika' (sửa lỗi dấu 'Ujjhànasannà' của HTMC) và giữ đúng chi tiết các vị ấy không đảnh lễ mà đứng giữa hư không. |
| `sn1.35:4.4` | *yāyaṁ paṭipadā daḷhā;* |  | trên con đường thực hành kiên cố này; | Dịch 'daḷhā' theo nghĩa gốc 'kiên cố/vững chắc' (theo từ điển NCPED: firm, strong, solid) thay vì thiên về 'khó nhọc/hard' như HTMC và Sujato. |
| `sn1.35:6.5` | *Atha kho tā devatāyo bhiyyoso mattāya ujjhāyantiyo vehāsaṁ abbhuggañchuṁ.* |  | Rồi các vị Thiên ấy càng thêm phần hiềm trách, bèn bay lên giữa hư không. | Bám sát gốc động từ 'ujjhāyantiyo' (hiềm trách/bắt lỗi) nhất quán với tên nhóm Ujjhānasaññika thay vì đổi thành 'tức tối' như HTMC. |
| `sn1.35:11.6` | *paṭiggaṇhāmi voccayan”ti.* |  | Ta chấp nhận lỗi lầm của các vị.” | Chú ý giống cái số nhiều 'desayantīnaṁ' (sn1.35:7.1, 11.1) tương ứng với 'devatāyo'; dùng 'các vị' thay 'các Ông' của HTMC và nhất quán với tiền lệ sn1_b05. |

### SN 1.36 — Kinh Lòng Tin (*Saddhāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.36:2.4` | *Saggañca so gacchati sarīraṁ vihāyā”ti.* |  | và sau khi từ bỏ thân xác, người ấy đi đến cõi trời.” | Dịch đúng động từ 'gacchati' (đi đến) và tránh phương ngữ dạng cũ của 'sinh' cùng ký tự 'Đ' lỗi mã hóa trong bản HTMC. |
| `sn1.36:4.4` | *Akiñcanaṁ nānupatanti saṅgā”ti.* |  | Không sở hữu, ràng buộc chẳng theo.” | Đính chính đối chiếu trực tiếp với sn1.34:5.4 ('dukkhā' -> khổ): câu này là 'saṅgā' (buộc ràng/trói buộc, đồng nghĩa 'chains' của Sujato), không phải 'lobha/tham' như HTMC; tránh lặp từ 'dính mắc' ở dòng 4.3. |

### SN 1.37 — Kinh Tụ Hội (*Samayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.37:2.1` | *Atha kho tā devatā—seyyathāpi nāma balavā puriso samiñjitaṁ vā bāhaṁ pasāreyya pasāritaṁ vā ...* |  | Bấy giờ, các vị Thiên ấy—ví như một người lực sĩ duỗi cánh tay đang co lại hay co cánh tay đang duỗi ra; cũng vậy—biến mất... | Giữ nguyên cặp dấu '—...—' theo đúng MS và trật tự hai động tác co/duỗi; tránh tự thêm 'nhanh như' (HTMC) hay rút gọn thành 'easily' (Sujato). |
| `sn1.37:4.1` | *Atha kho aparā devatā bhagavato santike imaṁ gāthaṁ abhāsi:* |  | Rồi một vị Thiên khác nói lên bài kệ này trước Thế Tôn: | Sửa lỗi số nhiều của HTMC ('các vị Thiên khác'); MS dùng số ít 'aparā devatā'. |
| `sn1.37:9.4` | *Devakāyaṁ paripūressantī”ti.* |  | Họ sẽ làm đầy thêm Thiên chúng.” | Đồng bộ [TM], dịch sát nghĩa 'devakāyaṁ paripūressanti' (làm đầy thêm Thiên chúng) thay vì diễn giải chung 'sinh làm chư Thiên' và tránh dạng cũ của 'sinh'. |

### SN 1.38 — Kinh Mảnh Đá Vụn (*Sakalikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.38:0.3` | *Sakalikasutta* |  | Kinh Mảnh Đá Vụn | Theo truyền thống Chú giải Spk và ngữ cảnh chuyện Devadatta lăn đá ở thành Vương Xá (Vin Cv.7), 'sakalikā' chỉ mảnh đá vỡ (mảnh đá vụn); T1 dùng 'Mảnh Đá Vụn' và tránh chữ 'Đ' sai mã ký tự của HTMC cũng như tránh tự thêm chữ 'wooden' (gỗ) như Sujato ở sn1.38:1.3. |
| `sn1.38:1.3` | *Tena kho pana samayena bhagavato pādo sakalikāya khato hoti.* |  | Bấy giờ, bàn chân Thế Tôn bị một mảnh đá vụn làm tổn thương. | Khử lặp 'bị ... bị thương' (R1-09) và đính chính từ nguyên khato < Skt. kṣata (√kṣaṇ, bị thương). |
| `sn1.38:1.5` | *tā sudaṁ bhagavā sato sampajāno adhivāseti avihaññamāno.* |  | nhưng Thế Tôn chánh niệm, tỉnh giác, kham nhẫn chịu đựng những cảm thọ ấy mà không chút nao núng. | Đồng bộ với công thức chuẩn hóa tại dn16:2.23.2 và dn16:4.20.2 (R1-06). |
| `sn1.38:1.6` | *Atha kho bhagavā catugguṇaṁ saṅghāṭiṁ paññāpetvā dakkhiṇena passena sīhaseyyaṁ kappeti pāde ...* |  | Bấy giờ, Thế Tôn trải y tăng-già-lê gấp bốn, nằm nghiêng bên hông phải theo tư thế sư tử, đặt chân này chồng lên chân kia,... | Khử lặp chữ 'nằm' và đồng bộ với dn16:4.40.2, dn17:2.9.4, dn33:1.5.7 (R1-10). |
| `sn1.38:2.1` | *Atha kho sattasatā satullapakāyikā devatāyo abhikkantāya rattiyā abhikkantavaṇṇā kevalakappa...* |  | Rồi bảy trăm vị Thiên thuộc hội chúng Satullapakāyika, khi đêm đã về khuya, với dung sắc thù thắng tỏa sáng toàn bộ Maddak... | Giữ đúng số học 'sattasatā' = bảy trăm (700), thống nhất tiền lệ sn1_b05 ('vị Thiên thuộc hội chúng Satullapakāyika', sửa dấu phụ sai 'Satullapakàyikà' của HTMC và không diễn giải nghĩa thành 'hundred felicities' như Sujato). |
| `sn1.38:8.2` | *“passa samādhiṁ subhāvitaṁ cittañca suvimuttaṁ, na cābhinataṁ na cāpanataṁ na ca sasaṅkhāran...* |  | “Hãy xem định khéo tu tập và tâm khéo giải thoát, không nghiêng về, không ngoảnh đi, và không rơi vào trạng thái bị chế ng... | Hiệu đính lỗi nghiêm trọng trong HTMC: 'na ca sasaṅkhāraniggayhavāritagataṁ' mang nghĩa phủ định 'không đi đến trạng thái bị kìm giữ bằng sự cố gắng đè nén cưỡng chế' (saṅkhāra ở đây là sự gắng sức hữu vi, niggayha = kiềm chế, vārita = ngăn chặn), đối lập hoàn toàn với cách HTMC hiểu sai thành 'mọi hành động được tác thành, không có ai kích thích'. Đồng thời giữ chuẩn 'na cābhinataṁ na cāpanataṁ' (không nghiêng về trước, không ngả về sau). |
| `sn1.38:8.3` | *Yo evarūpaṁ purisanāgaṁ purisasīhaṁ purisaājānīyaṁ purisanisabhaṁ purisadhorayhaṁ purisadant...* |  | Ai lại nghĩ rằng đáng vượt qua một bậc long tượng, bậc sư tử, bậc tuấn mã, bậc ngưu vương, bậc kiên cường gánh vác, bậc đã... | Phục hồi sát nghĩa 'atikkamitabbaṁ' (có thể vượt qua/xâm phạm) và 'adassanā' (sự không thấy, thiếu trí kiến) thay vì dịch ý 'người mù' của HTMC. |
| `sn1.38:11.1` | *Na mānakāmassa damo idhatthi,* |  | Ở đây, kẻ ưa ngã mạn không có sự điều phục, | Hiệu đính lỗi chêm ý của HTMC: 'mānakāma' là tính từ ghép 'ưa thích ngã mạn' (kāma = ưa thích), không phải hai danh từ tách rời 'kiêu mạn cùng các dục'. Đồng thời giữ 'damo' (sự điều phục) để kết nối với 'danto' ở đoạn 7. |

### SN 1.39 — Kinh Con Gái Của Pajjunna Thứ Nhất (*Paṭhamapajjunnadhītusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.39:0.3` | *Paṭhamapajjunnadhītusutta* |  | Kinh Con Gái Của Pajjunna (Thứ Nhất) | Giữ đúng chính tả MS 'Pajjunna' (hai chữ n), sửa lỗi thiếu một chữ n ('Pajjuna') xuyên suốt bản HTMC ở cả sn1.39 và sn1.40; đồng thời giữ đúng dấu phụ 'Kokanadā' (không dùng 'Kokanadà'). |
| `sn1.39:2.2` | *Aggaṁ sattassa sambuddhaṁ;* |  | bậc Giác Ngộ tối thượng của chúng sinh, | Chuẩn hóa chính tả 'sinh' (v1.1.0-LOCKED) thay dạng cũ của 'sinh', và dịch chuẩn 'sambuddhaṁ' là 'bậc Giác Ngộ' (không nâng thành 'Chánh Đẳng Chánh Giác' vốn dành cho sammāsambuddha). |
| `sn1.39:4.3` | *Upenti roruvaṁ ghoraṁ,* |  | họ đi vào địa ngục Roruva kinh hoàng, | Giữ tên riêng địa ngục 'Roruva' chuẩn MS kết hợp tính từ 'ghoraṁ' (kinh hoàng) bị lược trong HTMC. |
| `sn1.39:5.2` | *Khantiyā upasamena upetā;* |  | thành tựu sự kham nhẫn và an tịnh; | Dịch chuẩn cả 'khanti' (sự kham nhẫn; Sujato thiên về nghĩa 'acceptance' theo Spk) và 'upasama' (an tịnh), nối khớp câu TM sn1.39:5.3–5.4. |

### SN 1.40 — Kinh Con Gái Của Pajjunna Thứ Hai (*Dutiyapajjunnadhītusuttaṁ*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.40:1.3` | *Atha kho cūḷakokanadā pajjunnassa dhītā abhikkantāya rattiyā abhikkantavaṇṇā kevalakappaṁ ma...* |  | Rồi Cūḷakokanadā, con gái của Pajjunna, khi đêm đã về khuya, với dung sắc thù thắng tỏa sáng toàn bộ Đại Lâm, đi đến chỗ T... | Giữ nguyên chính tả MS 'Cūḷakokanadā' (nghĩa 'Kokanadā em/nhỏ'), khắc phục lỗi dấu phụ 'Cùla—Kokanadà' và gạch ngang dài của HTMC. |
| `sn1.40:5.3` | *Saddhā samayo sakalikaṁ,* |  | Lòng Tin, Tụ Hội, Mảnh Đá Vụn | Chuẩn hóa dấu câu tiếng Việt trong kệ tóm tắt uddāna (R1-22). |

### SN 1.41 — Kinh Bốc Cháy (*Ādittasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.41:1.2` | *ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati jetavane anāthapiṇḍikassa ārāme.* |  | Một thời, Thế Tôn trú tại Xá-vệ, ở Kỳ Viên, khu vườn của ông Anāthapiṇḍika. | Giữ nguyên TM đã khóa theo Hiến pháp v1.1.0-LOCKED và tiền lệ sn1_b01–b05: dùng địa danh quen thuộc Xá-vệ, Kỳ Viên (thay vì Thắng Lâm), bảo toàn dấu phụ Anāthapiṇḍika, và loại bỏ ký tự lỗi ETH (U+00D0) trong bản số hóa HTMC. |
| `sn1.41:1.4` | *Ekamantaṁ ṭhitā kho sā devatā bhagavato santike imā gāthāyo abhāsi:* |  | Đứng sang một bên, vị Thiên ấy nói lên những bài kệ này trước mặt Thế Tôn: | Pāli dùng số nhiều imā gāthāyo (khớp 4 bài kệ từ 2.1 đến 5.6); HTMC dịch số ít 'bài kệ này'. Hiệu đính thành 'những bài kệ này'. |
| `sn1.41:2.2` | *yaṁ nīharati bhājanaṁ;* |  | người ta đem ra ngoài vật dụng nào, | Trong dict_lookup.json, bhājanaṁ bị tra nhầm nghĩa phụ 'association with'; đúng ngữ cảnh là vật dụng/đồ dùng/bình chậu. Tại 2.3 giữ rõ đại từ tassa ('cho người đó') bị HTMC lược bỏ. |
| `sn1.41:3.4` | *dinnaṁ hoti sunīhataṁ.* |  | vật đã bố thí là vật khéo đem ra. | Giữ đúng chủ ngữ loko ('thế gian', không thu hẹp thành 'trong đời này') và bảo toàn tiền tố su- trong sunīhataṁ ('khéo đem ra') mà bản Sujato lược nhẹ. |
| `sn1.41:4.4` | *aggi ḍahati nassati.* |  | lửa thiêu đốt, hoặc bị hư mất. | Tách rõ hai động từ song song ḍahati ('thiêu đốt') và nassati ('bị hư mất / tiêu tan'). |
| `sn1.41:5.1` | *Atha antena jahati,* |  | Rồi đến cuối cùng, người ta phải bỏ lại | Pāli jahati là động từ chủ động ngôi 3 số ít (√hā: bỏ lại), sarīraṁ sapariggahaṁ là tân ngữ đối cách. Sujato chuyển sang lối bị động với chủ ngữ 'this corpse'; bản T1 bám sát cấu trúc chủ động Pāli. |
| `sn1.41:5.5` | *Datvā ca bhutvā ca yathānubhāvaṁ,* |  | đã bố thí và thọ hưởng tùy theo khả năng, | Hiệu đính trọng yếu yathānubhāvaṁ: nghĩa là 'tùy theo khả năng / phương tiện của mình' (according to one's means/ability). HTMC dịch 'Theo lực hành động ấy' đã hiểu nhầm thành năng lực của nghiệp (kammānubhāva). Tại 5.6 giữ rõ saggaṁ ṭhānaṁ ('chốn cõi trời') và chuẩn hóa chính tả tránh dạng cũ của 'sinh'. |

### SN 1.42 — Kinh Cho Gì (*Kiṁdadasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.42:1.5` | *Ko ca sabbadado hoti,* |  | Và ai là người cho tất cả? | Hiệu đính lỗi đại từ nghi vấn ở HTMC: bốn dòng trước (1.1–1.4) dùng kiṁdado ('cho gì'), nhưng dòng 1.5 đổi sang ko ('ai là...', nam tánh chủ cách) để dẫn vào lời đáp yo dadāti upassayaṁ ở 3.2. HTMC lặp lại 'Cho gì' làm lệch văn mạch. |
| `sn1.42:3.2` | *yo dadāti upassayaṁ;* |  | chính là vị bố thí trú xứ; | Upassayaṁ nghĩa gốc là 'chỗ trú xứ / nơi nương trú' (không tự thu hẹp thành 'tu viện/tịnh xá' như Sujato dù chú giải áp dụng cho Tăng chúng). Giữ dhammaṁ là 'Pháp' (không thêm 'Chánh' khi gốc không ghi saddhammaṁ), giữ amataṁ là 'bất tử', đồng thời sửa chữ 'sắc' thành 'sắc đẹp' (vaṇṇa) và nhất quán 'thức ăn' (anna) giữa sn1.42 và sn1.43. |

### SN 1.43 — Kinh Đồ Ăn (*Annasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.43:1.3` | *Atha ko nāma so yakkho,* |  | vậy vị Dạ-xoa ấy là ai, | Giữ thuật ngữ kinh điển quen thuộc 'Dạ-xoa' nhất quán với tiền lệ sn1_b03 (sn1.20:21.5) thay vì 'spirit' của Sujato. |
| `sn1.43:2.3` | *Tameva annaṁ bhajati,* |  | chính thức ăn ấy gắn bó với họ, | Theo văn phạm Pāli và chú giải Sāratthappakāsinī (Spk: tad eva annaṁ taṁ dāyakaṁ bhajati anugacchati), động từ số ít bhajati hợp với chủ ngữ annaṁ ('chính thức ăn ấy đi theo/phụng sự người bố thí'). HTMC và Sujato hiểu theo lối đối cách ('được phần/partake of'). Bản T1 theo sát đọc gốc Spk và nối mạch đại từ số nhiều 'họ' với ye ở 2.1 cho tự nhiên tiếng Việt. |
| `sn1.43:3.4` | *patiṭṭhā honti pāṇinan”ti.* |  | là chỗ nương tựa của chúng sinh.” | Bảo toàn trọn vẹn TM (chuẩn xác hơn HTMC về trật tự động từ ở 3.2 và cú pháp chủ ngữ puññāni ở 3.3–3.4) và thống nhất chính tả toàn dân 'chúng sinh'. |

### SN 1.44 — Kinh Một Căn Rễ (*Ekamūlasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.44:1.1` | *“Ekamūlaṁ dvirāvaṭṭaṁ,* |  | “Một gốc rễ, hai vòng xoáy, | Khôi phục trọn vẹn ẩn dụ thủy vực của Pāli bị HTMC làm mờ: āvaṭṭa lặp ở 1.1 (dvirāvaṭṭaṁ = 'hai vòng xoáy') và 1.3 (dvādasāvaṭṭaṁ = 'mười hai vòng xoáy', không phải 'hai phương diện' hay 'mười hai họa', cũng không phải 'the twelfth whirlpool' thứ tự như Sujato). Pañcapattharaṁ dịch sát 'năm sự trải rộng' (không tự chèn giải thích chú giải); pātālaṁ = 'vực thẳm'; isī = 'bậc ẩn sĩ' (thống nhất với mahesiṁ ở sn1.45:1.4 và isisaṅgha ở sn1.48:1.2). |

### SN 1.45 — Kinh Danh Xưng Viên Mãn (*Anomasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.45:1.1` | *“Anomanāmaṁ nipuṇatthadassiṁ,* |  | “Vị có danh xưng tối thắng, thấy rõ nghĩa lý vi tế, | Sửa 'nghĩa bí huyền' (HTMC mang sắc thái huyền bí) thành 'nghĩa lý vi tế' (nipuṇattha). Tại 1.2–1.3 bảo toàn TM (sabbaviduṁ là 'Toàn tri', khác hẳn jānatā passatā bị cấm dịch Toàn tri; lưu ý kāmālaya nguyên nghĩa sâu là 'chỗ trú bám/sào huyệt dục lạc', giữ 'cõi dục' theo TM). Tại 1.4 dịch sát mahesiṁ là 'bậc đại ẩn sĩ'. |

### SN 1.46 — Kinh Thiên Nữ (*Accharāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.46:1.2` | *pisācagaṇasevitaṁ;* |  | lại bị bầy ác quỷ lui tới; | Hiệu đính trọng yếu: Pāli dùng pisāca (ác quỷ / quỷ Tỳ-xá-già, goblins/ghouls), KHÔNG phải peta (ngạ quỷ). HTMC dịch 'Ngạ quỷ' gây lẫn hai loài chúng sinh khác nhau. |
| `sn1.46:1.4` | *kathaṁ yātrā bhavissatī”ti.* |  | làm sao đi qua hành trình?” | Giữ nguyên TM: yātrā nghĩa là 'hành trình / chuyến đi', chuẩn xác hơn 'lối thoát' của HTMC và làm nổi bật ẩn dụ cỗ xe ở các kệ 2–4. |
| `sn1.46:2.3` | *Ratho akūjano nāma,* |  | cỗ xe tên là Vô Thanh, | MS đọc akūjano (ū dài, a- + √kūj: không kêu cót két, không tiếng ồn, vô thanh; đồng thuận HTMC 'vô thanh' và Bodhi 'Silent'), trong khi Sujato dịch 'unswerving' (không chệch hướng). Đồng thời 2.1 sửa 'chơn trực' (phương ngữ) thành 'Chánh Trực'; 2.4 giữ 'bánh xe Pháp' khớp thuật ngữ khóa dhammacakka. |
| `sn1.46:4.2` | *itthiyā purisassa vā;* |  | dù là nữ hay là nam, | Bảo toàn đúng trật tự Pāli itthiyā purisassa vā ('nữ hay nam', HTMC đảo thành 'nam hay nữ'). Tại 4.4 bảo toàn TM ('ở ngay gần kề Niết-bàn', diễn đạt chính xác eva santike — HTMC 'Hướng tiến đến Niết-bàn' làm yếu nghĩa đã cận kề). |

### SN 1.47 — Kinh Trồng Rừng (*Vanaropasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.47:2.3` | *Papañca udapānañca,* |  | những ai cung cấp trạm nước uống và giếng nước, | Bẫy đồng hình trong dict_lookup.json: papañca ở đây KHÔNG phải danh từ papañca ('chướng ngại / hý luận'), mà là tách từ papāṁ + ca (rút gọn theo luật thi kệ) = 'trạm/chỗ cấp nước uống' (drinking shed, pānīyasālā) cùng với udapānaṁ ('giếng nước'). Tương tự ở sn1.47:1.1, kesaṁ là sở hữu cách số nhiều của ka ('của những ai'), không phải 'tóc', và ratto là 'ban đêm' (đối xứng với divā), không phải 'nhuộm màu/tham ái'. |

### SN 1.48 — Kinh Kỳ Viên (*Jetavanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.48:1.2` | *isisaṅghanisevitaṁ;* |  | nơi Tăng đoàn các bậc ẩn sĩ lui tới, | Isisaṅgha = 'Tăng đoàn các bậc ẩn sĩ' (đồng nhất với isī ở sn1.44:1.4 và mahesiṁ ở sn1.45:1.4); nisevitaṁ = 'lui tới / thường trú ngụ'. |
| `sn1.48:2.1` | *Kammaṁ vijjā ca dhammo ca,* |  | Nghiệp, minh và Pháp, | Bảo toàn trọn vẹn TM, sửa hai lỗi của HTMC: tách rõ ba danh từ kammaṁ, vijjā, dhammo (HTMC nhập 'Nghiệp minh' và tự thêm 'tâm' vào 'tâm pháp', cũng lặp lại lỗi 'tâm pháp' ở 3.3); dịch maccā là 'loài hữu tử' (mortals) chính xác hơn 'chúng sinh'. |
| `sn1.48:4.4` | *etāvaparamo siyā”ti.* |  | cũng chỉ có thể đạt đến chừng ấy là cùng.” | Hiệu đính giáo lý trọng yếu (giữ nguyên TM): etāvaparamo siyā nghĩa là 'tối đa cũng chỉ đạt đến chừng ấy (ngang bằng Tôn giả Xá-lợi-phất)'. HTMC dịch 'Ở đây là tối thượng' bỏ mất cấu trúc so sánh lấy Xá-lợi-phất làm đỉnh chuẩn về trí tuệ, giới và tịch tịnh. |

### SN 1.49 — Kinh Xan Tham (*Maccharisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.49:1.2` | *kadariyā paribhāsakā;* |  | keo kiệt và hay mắng nhiếc, | ‘paribhāsakā’ nghĩa là hay mắng nhiếc/chửi rủa/phỉ báng (abusive, reviling); hiệu đính HTMC dịch ‘hay khước từ’ chưa sát ngữ căn paribhāsati. |
| `sn1.49:6.4` | *vadaññū vītamaccharā.* |  | hào phóng, xa lìa sự xan tham, | ‘vadaññū’ nghĩa là hào phóng/rộng lượng (bountiful, liberal), khớp [TM] tại sn1.49:8.2; hiệu đính cách dịch ‘Từ tốn’ của HTMC. |
| `sn1.49:8.6` | *yattha te upapajjare.* | Tại đấy họ tái sinh. | nơi họ tái sinh. | Lược bỏ 'chính' và 'mà' thừa ở T1 để câu kệ gọn và sát yattha te upapajjare. |
| `sn1.49:10.2` | *vasavattīva modare;* | Như các Tự tại thiên, | họ hoan hỷ như những vị nắm quyền tự tại. | Không tự chêm 'thiên' (MS chỉ ghi vasavattīva) nhưng làm rõ nghĩa nắm quyền chi phối thụ hưởng thay cho 'các bậc tự tại' ở T1. |

### SN 1.50 — Kinh Ghaṭīkāra (Thợ Gốm) (*Ghaṭīkārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.50:0.3` | *Ghaṭīkārasutta* |  | Kinh Ghaṭīkāra (Ghaṭīkārasutta) | Giữ nhân danh MS đầy đủ dấu phụ ‘Ghaṭīkāra’ (tránh lỗi ký tự ‘Đ’ U+00D0 trong HTMC) khớp tiêu đề Pāli. |
| `sn1.50:1.1` | *“Avihaṁ upapannāse,* |  | “Đã tái sinh vào cõi Aviha, | Giữ tên cõi trời đặc thù ‘Aviha’ (cõi Tịnh Cư đầu tiên, Vô Phiền Thiên) theo quy tắc bảo toàn chính tả MS. |
| `sn1.50:7.2` | *dubbijānaṁ sudubbudhaṁ;* | Khó biết, khó chứng ngộ, | khó nhận biết, thật khó liễu ngộ; | Sửa kết hợp từ 'lời ... thật khó giác ngộ' của T1 và tránh lặp động từ 'thấu hiểu' tại sn1.50:7.3. |
| `sn1.50:7.4` | *vācaṁ bhāsasi īdisan”ti.* |  | mà nói được lời như thế?” | HIỆU ĐÍNH LỖI NGHIÊM TRỌNG HTMC: nguyên bản ‘vācaṁ bhāsasi īdisaṁ’ là câu khẳng định ‘mà nói được lời như thế?’, hoàn toàn không có phủ định ‘na’ (‘không’) như bản dịch HTMC. |
| `sn1.50:8.2` | *vekaḷiṅge ghaṭīkaro;* |  | tên là Ghaṭīkāra tại Vekaḷiṅga; | Bảo toàn địa danh MS ‘Vekaḷiṅga’ (dị bản PTS/BJT/Sujato: Vebhaliṅga; HTMC: Vehalinga) và nhân danh ‘Ghaṭīkāra’ đủ dấu trường âm ī/ā (trong kệ MS rút ngắn metre thành ghaṭīkaro). Tương tự tại sn1.50:11.4. |
| `sn1.50:8.4` | *kassapassa upāsako.* |  | là đệ tử tại gia của Kassapa. | MS chỉ ghi ‘kassapassa upāsako’ (không có từ buddha); dịch sát không chêm danh từ. Tương tự tại sn1.50:11.6. |

### SN 1.61 — Kinh Danh (*Nāmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.61:0.2` | *7. Addhavagga* |  | 7. Phẩm Áp Đảo (Addhavagga) | Thống nhất tên phẩm với động từ addhabhavi (‘vượt thắng’) tại sn1.61:1.1 và 2.1, đồng thời giữ nguyên chính tả MS ‘Addhavagga’. Tương ứng với dòng kết phẩm sn1.70:2.5. |
| `sn1.61:1.2` | *kismā bhiyyo na vijjati;* | Vật gì không số hơn? | chẳng có gì hơn cái gì? | Sửa câu hỏi T1 ('cái gì mà chẳng có gì hơn?') để phản ánh đúng ngũ cách kismā và đối xứng 1–1 với sn1.61:2.2 ('chẳng có gì hơn danh.'). |
| `sn1.61:2.1` | *“Nāmaṁ sabbaṁ addhabhavi,* |  | “Danh áp đảo tất cả, | Giữ thuật ngữ kinh điển ‘danh’ cho ‘nāma’ (Chú giải Spk hiểu trước hết là danh xưng/chế định đặt tên vì không sự vật nào nằm ngoài tên gọi). |

### SN 1.66 — Kinh Bị Áp Đảo (*Attahatasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.66:0.3` | *Attahatasutta* |  | Kinh Bị Đánh Gục (Attahatasutta) | Giữ nguyên chính tả tiêu đề MS ‘Attahatasutta’ trong ngoặc đơn (trong khi thân kệ 1.1/2.1 và kệ tóm tắt 3.3 dùng biến thể ‘abbhāhata’), đồng thời sửa lỗi mã hóa ký tự ‘Đ’ (U+00D0) của HTMC thành ‘Đ’ (U+0110). |

### SN 1.67 — Kinh Bị Giăng Bẫy (*Uḍḍitasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.67:0.3` | *Uḍḍitasutta* |  | Kinh Bị Giăng Bẫy (Uḍḍitasutta) | ‘uḍḍito’ (cũng viết oḍḍita; NCPED: strung up, fixed, laid out) trong ngữ cảnh ‘taṇhāya uḍḍito loko’ được Chú giải Spk giải là bị giăng bẫy/mắc thòng lọng bởi khát ái (Bodhi/Sujato: ensnared); hiệu đính cách dịch ‘treo cột’ của HTMC. Thống nhất trọn cụm 4 câu luân đổi 1–1 giữa sn1.67 và sn1.68 (dùng ‘cái chết’ cho maccu, ‘tuổi già’ cho jarā, ‘khát ái’ cho taṇhā, ‘được an lập trên khổ’ cho dukkhe patiṭṭhito). |

### SN 1.68 — Kinh Bị Đóng Kín (*Pihitasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.68:0.3` | *Pihitasutta* |  | Kinh Bị Đóng Kín (Pihitasutta) | Sửa lỗi mã hóa ‘Đ’ (U+00D0) thành ‘Đ’ (U+0110). Đảo vị trí chính xác cặp câu 1.1–1.2 ↔ 1.3–1.4 và 2.1–2.2 ↔ 2.3–2.4 giống hệt từ vựng sn1.67. |

### SN 1.72 — Kinh Cỗ Xe (*Rathasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.72:2.4` | *bhattā paññāṇamitthiyā”ti.* |  | người chồng là dấu hiệu của người phụ nữ.” | Khắc phục lỗi đồng âm từ điển tự động đối với bhattā và thống nhất paññāṇa = 'dấu hiệu' (rõ nghĩa hơn 'hiện tướng'). |

### SN 1.75 — Kinh Sợ Hãi (*Bhītāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.75:2.1` | *“Vācaṁ manañca paṇidhāya sammā,* | Hãy chánh trú lời, ý, | “Định hướng lời nói và tâm ý chân chánh, | Sửa cụm dịch cứng 'Hướng đặt' ở T1 sang 'Định hướng' tự nhiên và giữ vị trí sammā cuối dòng. |

### SN 1.81 — Kinh Không Tranh Luận (*Araṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn1.81:5.1` | *Chetvā rathañca cittañca,* | (HTMC không dịch kệ tóm tắt uddāna) | Đoạn Trừ, Cỗ Xe và Tài Sản (bản Mahāsaṅgīti ghi cittañca, dị bản của vittañca, tương ứng SN 1.73), | Khôi phục dòng uddāna và giải quyết minh bạch dị bản HIGH MS cittañca vs vittañca ngay trên dòng song ngữ 1–1. |

### SN 2.1 — Kinh Kassapa Thứ Nhất (*Paṭhamakassapasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.1:0.1` | *Saṁyutta Nikāya 2.1* |  | Tương Ưng Bộ Kinh 2.1: Tương Ưng Thiên Tử (Devaputtasaṁyutta) | R1-01 (MODIFIED): thay gạch ngang dài '—' bằng dấu hai chấm ':'. |
| `sn2.1:1.4` | *“bhikkhuṁ bhagavā pakāsesi, no ca bhikkhuno anusāsan”ti.* |  | “Thế Tôn đã chỉ rõ về vị Tỷ-kheo, nhưng chưa chỉ rõ sự giáo giới dành cho vị Tỷ-kheo.” | Hiệu đính lỗi nghiêm trọng trong HTMC: bỏ sót liên từ phủ định 'no ca' (nhưng chưa/không), dịch sai thì quá khứ 'pakāsesi' (đã chỉ rõ) thành câu đề nghị, thiếu gạch nối 'Tỷ kheo', và thêm 'cho chúng con' không có trong Pāli. Sujato dịch 'bhagavā' là 'The Buddha'; T1 khóa cứng 'Thế Tôn'. |
| `sn2.1:2.2` | *samaṇūpāsanassa ca;* |  | việc thân cận các Sa-môn, | Hợp từ 'samaṇa + upāsana' nghĩa là hầu cận/thân cận các Sa-môn (attending upon ascetics), không phải 'hạnh nghiệp Sa-môn' như HTMC. Tại sn2.1:2.4 giữ 'lắng dịu nội tâm' thống nhất với 'cittavūpasame' ở sn2.6:4.3. |

### SN 2.2 — Kinh Kassapa Thứ Hai (*Dutiyakassapasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.2:2.3` | *Lokassa ñatvā udayabbayañca,* |  | sau khi biết sự sinh khởi và hoại diệt của thế gian, | Udayabbaya (udaya + vaya) chỉ quy luật sinh khởi và hoại diệt trong quán chiếu vô thường (không phải 'hưng thịnh và phế tàn' theo nghĩa thế tục như HTMC). Tại 2.1 giữ 'siyā' (nên là) đúng thể ước nguyện optative thay vì đổi thành mệnh đề điều kiện 'if ... is' như Sujato; tại 2.4 bỏ 'chơn' (lỗi phương ngữ/thêm từ) trong HTMC 'như chơn'. |

### SN 2.3 — Kinh Māgha (*Māghasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.3:2.1` | *“Kiṁsu chetvā sukhaṁ seti,* |  | “Chặt đứt điều gì thì ngủ an lạc, | Phân biệt rạch ròi hai động từ gốc trong cùng bài kệ: 'chetvā' (căn √chid = chặt đứt/cắt đứt, cũng ở 2.2, 3.1, 3.2, 3.6) và 'vadhaṁ' (sát hại, ở 2.4, 3.5); đồng thời 'sukhaṁ seti' dịch sát là 'ngủ an lạc' thay vì lược mất động từ 'ngủ' như HTMC. |
| `sn2.3:3.4` | *madhuraggassa vatrabhū;* |  | và ngọn ngọt, này Vatrabhū; | Hai hiệu đính trọng yếu: (1) 'madhuragga' = ngọn ngọt/đầu ngọt (đối xứng 'visamūla' = gốc độc), HTMC dịch sai 'agga' thành 'tối thượng'. (2) Pāli Mahāsaṅgīti ở sn2.3 ghi 'vatrabhū' (từ Vệ-đà Vṛtrahan, danh hiệu Thiên chủ Đế-thích/Sakka, vốn tiền thân là thanh niên Māgha — tương đương vai trò Sakka/Sujampati trong kinh tương đương SN 1.71, lưu ý bản MS tại sn2.3 không dùng chữ 'sujampati'). HTMC làm mờ thành 'Hiền giả Thiên nhân'; T1 giữ nguyên danh hiệu 'Vatrabhū' theo MS. |

### SN 2.4 — Kinh Māgadha (*Māgadhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.4:0.3` | *Māgadhasutta* |  | Kinh Māgadha (Māgadhasutta) | Chốt đúng chính tả Pāli MS 'Māgadha' (cũng tại sn2.4:1.2), hiệu đính lỗi dấu huyền HTMC ('Màgadha') và lỗi đảo âm tiết của Sujato ('Maghada'). |
| `sn2.4:2.3` | *Bhavantaṁ puṭṭhumāgamma,* |  | Đến đây để thỉnh hỏi Ngài, | R1-07 (ACCEPTED): đổi 'Tôn giả' thành 'Ngài' cho 'Bhavantaṁ' để tách rạch ròi với 'āyasmā'. |

### SN 2.5 — Kinh Dāmali (*Dāmalisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.5:2.4` | *Na tenāsīsate bhavan”ti.* |  | nên vị ấy không mong cầu hiện hữu.” | R1-08 (ACCEPTED): bỏ lặp 'nhờ ... / nhờ đó ...' và bỏ 'còn', chốt 'do ... / nên ... không mong cầu hiện hữu.'. |
| `sn2.5:3.2` | *(dāmalīti bhagavā)* |  | (‘này Dāmali’, Thế Tôn đáp) | Áp dụng nhất quán cho các chú giải người nói chen giữa kệ của MS Pāli (sn2.5:3.2, sn2.6:2.2, 4.2, 6.2, sn2.7:3.2): giữ nguyên 1–1 đúng vị trí dòng MS, dùng ngoặc đơn và dấu nháy đơn nội bộ cho tiếng gọi hô cách 'X + iti', giữ 'bhagavā' = 'Thế Tôn' và bảo toàn cân bằng ngoặc kép ngoài suốt bài kệ. |
| `sn2.5:3.5` | *Āyūhati sabbagattebhi jantu;* |  | người ta vẫn vùng vẫy bằng tất cả chi thể; | R1-09 (ACCEPTED): bỏ từ thêm 'bơi' và chuẩn hóa 'sabbagattebhi' = 'bằng tất cả chi thể'. |

### SN 2.6 — Kinh Kāmada (*Kāmadasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.6:6.4` | *Te chetvā maccuno jālaṁ,* |  | sau khi cắt đứt lưới của Tử thần, | Hiệu đính lỗi dấu thanh/nhầm từ trong HTMC: 'jālaṁ' = tấm lưới ('lưới'), không phải 'lưỡi'. Tại sn2.6:2.4 trả đúng vị trí tính từ 'ṭhitattā' (kiên định) cho 'anagāriyupetassa' theo MS (Sujato đẩy lên câu 2.3); tại 8.3 dịch 'anariyā' = 'những kẻ không phải bậc Thánh' (tránh lẫn với thuật ngữ khóa 'puthujjana' = phàm phu); tại 8.4 khôi phục 'avaṁsirā' = 'ngã chúi đầu xuống'. |

### SN 2.7 — Kinh Pañcālacaṇḍa (*Pañcālacaṇḍasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.7:2.4` | *Paṭilīnanisabho munī”ti.* |  | bậc Mâu-ni, bậc ngưu vương ẩn dật.” | R1-17 (MODIFIED): đổi 'hùng ngưu' thành 'ngưu vương' khớp TM sn1.38:5.2. |

### SN 2.8 — Kinh Tāyana (*Tāyanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.8:2.4` | *nekattamupapajjati.* |  | không đạt đến nhất tâm. | R1-19 (ACCEPTED): lược bỏ từ đệm 'trạng thái' -> 'không đạt đến nhất tâm.' (đồng bộ 9.4). |
| `sn2.8:9.1` | *‘Chinda sotaṁ parakkamma,* |  | ‘Hãy tinh tấn cắt đứt dòng chảy, | R1-19/20/21/22 (ACCEPTED): giữ đồng bộ tuyệt đối trùng tụng 20/20 dòng kệ. |
| `sn2.8:14.4` | *dhāretha, bhikkhave, tāyanagāthā.* |  | này các Tỷ-kheo, hãy ghi nhớ những bài kệ Tāyana. | Khôi phục mệnh đề thứ ba 'dhāretha, bhikkhave, tāyanagāthā' bị HTMC lược mất hoàn toàn, đồng thời giữ chuẩn dấu phụ MS 'Tāyana' (HTMC: 'Tàyana') và làm rõ sắc thái ba bước học tập (học lấy — học thuộc lòng — ghi nhớ). |

### SN 2.9 — Kinh Candima (Nguyệt Thiên tử) (*Candimasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.9:0.3` | *Candimasutta* |  | Kinh Candima (Candimasutta) | Hiệu đính thiếu dấu phụ trường âm MS 'Sūriya' trong HTMC ('Suriya' ở tiêu đề và xuyên suốt sn2.10) và chuẩn hóa nhan đề đối xứng hai kinh 2.9–2.10 cùng chuỗi '1. Phẩm Thứ Nhất (Paṭhamavagga)'. Bảo lưu phân biệt nguyên bản MS trong sn2.9: 'candimā'/'candimaṁ' (1.2, 1.3, 4.2, 5.1, 7.4 → Candima) và 'candaṁ' (4.3, 6.2 → Canda); còn sn2.10 thống nhất dùng 'Sūriya' toàn bài. |
| `sn2.9:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên tại Xá-vệ. | Khôi phục duyên khởi 'Sāvatthinidānaṁ.' ở sn2.10:1.1 bị HTMC lược mất và đồng bộ với tiền lệ sn2_b01 ('Nhân duyên tại Xá-vệ.'). |
| `sn2.9:1.3` | *Atha kho candimā devaputto bhagavantaṁ anussaramāno tāyaṁ velāyaṁ imaṁ gāthaṁ abhāsi:* |  | Rồi Thiên tử Candima, tùy niệm đến Thế Tôn, ngay trong lúc ấy đã nói bài kệ này: | Khóa cứng thuật ngữ v1.1.0-LOCKED: 'bhagavā' → 'Thế Tôn' (Sujato đổi thành 'the Buddha'), 'anussaramāno' (căn anussati) → 'tùy niệm' (tách bạch dứt khoát với manasikāra = tác ý). Hai câu 1.2–1.3 và 2.1–2.4 đối xứng tuyệt đối từng chữ giữa SN 2.9 và SN 2.10. |
| `sn2.9:2.1` | *“Namo te buddha vīratthu,* |  | “Xin đảnh lễ Ngài, Đức Phật, bậc Anh hùng, | R1-04/R1-05 (ACCEPTED): bỏ 'thưa' và thêm 'Xin' thể hiện sắc thái cầu chúc 'atthu', đồng bộ sn2.9:2.1 ↔ sn2.10:2.1. |
| `sn2.9:3.1` | *Atha kho bhagavā candimaṁ devaputtaṁ ārabbha rāhuṁ asurindaṁ gāthāya ajjhabhāsi:* |  | Rồi Thế Tôn, nhân vì Thiên tử Candima, đã dùng bài kệ nói với chúa A-tu-la Rāhu: | R1-06/R1-07 (MODIFIED): thay 'liên quan đến' bằng 'nhân vì' hợp giọng tự sự kinh điển hơn; giữ phân biệt 'bài kệ' (gāthāya) ↔ 'những bài kệ' (gāthāhi) đồng bộ sn2.10:3.1. |
| `sn2.9:4.1` | *“Tathāgataṁ arahantaṁ,* |  | “Như Lai, bậc A-la-hán, | Bổ sung đủ gạch nối khóa cứng 'bậc A-la-hán' (HTMC viết thiếu thành 'La-hán'), giữ đúng trật tự 4 dòng MS (Sujato đảo câu 4.3↔4.4), bỏ liên từ thêm 'Vì' ở 4.4 và đồng nhất gốc từ 'saraṇaṁ' ('nơi nương tựa' ở 2.4 ↔ 'đến nương tựa' ở 4.2). |
| `sn2.9:4.4` | *buddhā lokānukampakā”ti.* |  | chư Phật là những bậc thương xót thế gian.” | R1-08/R1-09 (ACCEPTED): thêm 'những' cho khớp số nhiều 'buddhā lokānukampakā', đồng bộ sn2.9:4.4 ↔ sn2.10:4.4. |
| `sn2.9:5.1` | *Atha kho rāhu asurindo candimaṁ devaputtaṁ muñcitvā taramānarūpo yena vepacitti asurindo ten...* |  | Rồi chúa A-tu-la Rāhu, sau khi thả Thiên tử Candima, với dáng vẻ vội vã đi đến chỗ chúa A-tu-la Vepacitti; sau khi đến, lò... | Tạo cộng hưởng từ nguyên song đối giữa văn xuôi và kệ trong cả hai kinh: 'taramānarūpo' ('với dáng vẻ vội vã') ↔ 'santaramānova' ('như đang vội vã'), 'saṁviggo' ('lòng kinh hãi') ↔ 'saṁviggarūpo' ('với dáng vẻ kinh hãi'); đồng thời giữ hiện tại lịch sử 'pamuñcasi' ('ngươi thả ... ra') theo MS và sửa sắc thái 'taramāna' (vội vã chứ không phải 'hốt hoảng' như HTMC). |
| `sn2.9:6.2` | *rāhu candaṁ pamuñcasi;* |  | này Rāhu, ngươi thả Canda ra? | R1-10/R1-11 (MODIFIED): đổi ';' thành '?' khớp tiền lệ sn2.3:2.2–2.3 và viết hoa 'Đến' đầu dòng sau '?', đồng bộ sn2.10:7.2–7.3. |
| `sn2.9:7.1` | *“Sattadhā me phale muddhā,* |  | “Đầu ta sẽ nứt làm bảy mảnh, | Kiểm chứng số học và đại từ: (1) 'sattadhā' = 'làm bảy mảnh'; (2) đại từ sở hữu/tân ngữ 'me' ngôi thứ nhất số ít của Rāhu nói về chính mình ('đầu ta', không phải 'đầu ngươi' — đồng thời dùng đối xứng 'ngươi'–'ta' giữa hai chúa A-tu-la Vepacitti và Rāhu); (3) khôi phục sắc thái thụ động 'abhigīto' (abhi + √gā = đã được xướng tụng lên trên/hướng vào mình) vốn bị HTMC làm phẳng thành 'Với lời kệ'; (4) giữ chuẩn 'Đức Phật' (vì gốc là 'buddha-'); (5) bảo toàn đối xứng hai phủ định 'na' ('chẳng' ở 7.2/8.2) và 'no ce' ('nếu ta không' ở 7.4/8.4) và đối xứng tên riêng cuối bài ('Candima' ở sn2.9:7.4 ↔ 'Sūriya' ở sn2.10:8.4). |
| `sn2.9:7.3` | *Buddhagāthābhigītomhi,* |  | lời kệ của Đức Phật đã được xướng tụng lên ta, | R1-01/R1-02 (ACCEPTED): bỏ 'bởi' tránh mệnh đề treo sau ';' và thêm 'được' làm rõ thể bị động 'abhigīto', đồng bộ sn2.9:7.3 ↔ sn2.10:8.3. |

### SN 2.10 — Kinh Sūriya (Nhật Thiên tử) (*Sūriyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.10:5.1` | *Yo andhakāre tamasi pabhaṅkaro,* |  | Vị đem lại ánh sáng giữa bóng tối mù mịt, | Bài kệ độc nhất chỉ có ở SN 2.10 (không có ở SN 2.9). Hiệu đính 4 điểm trọng yếu trong HTMC: (1) khôi phục đúng thứ tự 4 câu MS 5.1→5.2→5.3→5.4 (HTMC đảo 5.3 lên đầu); (2) ở 5.3 phân từ 'caram' (theo Spk giải 'carantaṁ' chỉ Sūriya đang đi giữa hư không, khớp Sujato), không phải Rāhu ('Ông đi giữa hư không'); (3) ở 5.2 dịch sát 'uggatejo' = uy lực mãnh liệt (bỏ diễn giải 'lò lửa cháy nóng' và bỏ câu thêm 'Này Rāhu, Ta nói:'); (4) ở 5.4 dịch đúng 'pajaṁ mamaṁ' = 'con của Ta' (không thu hẹp/lệch thành 'bà con của Ta'). Bảo toàn đủ 2 lần gọi hô cách 'này Rāhu,' (5.3, 5.4) và từ phủ định 'chớ' ('Mā' ở 5.3). |
| `sn2.10:5.2` | *Verocano maṇḍalī uggatejo;* |  | vị chiếu sáng rực rỡ, có vầng tròn đầy oai quang mãnh liệt; | R1-03 (MODIFIED): bỏ 'đĩa tròn' đời thường và 'uy lực' trừu tượng; dùng 'vị' khớp 5.1/5.3 và 'có vầng tròn' giữ hậu tố sở hữu '-ī' (đối chiếu dn32:4.2). |
| `sn2.10:8.5` | *Paṭhamo vaggo.* |  | Phẩm thứ nhất. | Khôi phục trọn vẹn phần kết Phẩm 1 và kệ Uddāna (6 phân đoạn sn2.10:8.5–9.4) vốn bị cả HTMC lẫn Sujato bỏ trống. Giữ nguyên nhãn [TM] 'Kệ tóm tắt phẩm này:' khớp sn1.50:14.0, giữ chính xác phép đếm 2 (dve) + 6 + 2 = 10 (dasa) kinh và đồng bộ 100% chính tả Pāli MS với nhan đề các kinh đã khóa ở lô sn2_b01 (Kassapa, Māgha, Māgadha, Dāmali, Kāmada, Pañcālacaṇḍa, Tāyana) cùng hai kinh lô sn2_b02 (Candima, Sūriya). |

### SN 2.11 — Kinh Candimasa (*Candimasasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.11:0.2` | *2. Anāthapiṇḍikavagga* |  | 2. Phẩm Anāthapiṇḍika (Anāthapiṇḍikavagga) | Thống nhất theo tiền lệ SN 1 (sn1.1:1.2 v.v.) giữ nguyên danh hiệu Pāli đầy đủ dấu phụ Anāthapiṇḍika và tên phẩm MS Anāthapiṇḍikavagga; đồng thời loại bỏ ký tự lỗi ký tự lỗi Unicode ETH (U+00D0) trong bản số hóa HTMC. |
| `sn2.11:1.2` | *Atha kho candimaso devaputto abhikkantāya rattiyā abhikkantavaṇṇo kevalakappaṁ jetavanaṁ obh...* |  | Rồi khi đêm đã về khuya, Thiên tử Candimasa với dung sắc thù thắng, chiếu sáng toàn bộ Kỳ Viên, đi đến chỗ Thế Tôn; sau kh... | R1-09 (MODIFIED): thêm 'với' và căn dấu phẩy khớp công thức sn2_b01 (đồng bộ tại sn2.13:1.3 và sn2.18:1.3). |
| `sn2.11:2.2` | *kacchevāmakase magā;* |  | như loài thú đến đầm lầy không muỗi; | R1-11 (ACCEPTED): đổi 'nơi' -> 'đến' rõ quan hệ hướng đích nối với 'gamissanti' (và R1-02 ở 2.4: 'tỉnh giác' -> 'sáng suốt'). |
| `sn2.11:3.1` | *“Te hi pāraṁ gamissanti,* |  | “Họ sẽ đi đến bờ kia, | Tách riêng bài kệ 3 làm lời đáp của Thế Tôn đúng cấu trúc ngoặc kép MS Pāli; hiệu đính appamattā = 'không phóng dật' và raṇañjahā = 'từ bỏ tranh đấu' (chú giải: phiền não tham, sân, si) thay vì 'Tự chế, vượt lỗi lầm'. |

### SN 2.12 — Kinh Veṇḍu (*Veṇḍusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.12:0.3` | *Veṇḍusutta* |  | Kinh Veṇḍu (Veṇḍusutta) | Giữ nguyên chính tả Pāli MS Veṇḍu có đầy đủ dấu phụ (khác Sujato quy chiếu sang Vishnu / Viṣṇu trong thần thoại Ấn Độ). |
| `sn2.12:2.3` | *Yuñjaṁ gotamasāsane,* |  | chuyên tâm trong giáo pháp của Gotama, | Khôi phục danh hiệu Gotama bị HTMC lược mất trong gotamasāsane. |
| `sn2.12:3.1` | *“Ye me pavutte siṭṭhipade,* |  | “Trong lời giáo huấn Ta đã thuyết giảng, | R1-03 (MODIFIED) & R1-12 (ACCEPTED): đổi 'pháp huấn' -> 'lời giáo huấn', khôi phục mệnh đề quan hệ 'những thiền giả nào noi theo tu học,', căn 3.2 khớp sn2_b01, bỏ 'còn' ở 3.4. |

### SN 2.13 — Kinh Dīghalaṭṭhi (*Dīghalaṭṭhisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.13:1.3` | *Atha kho dīghalaṭṭhi devaputto abhikkantāya rattiyā abhikkantavaṇṇo kevalakappaṁ veḷuvanaṁ o...* |  | Rồi khi đêm đã về khuya, Thiên tử Dīghalaṭṭhi với dung sắc thù thắng, chiếu sáng toàn bộ Trúc Lâm, đi đến chỗ Thế Tôn; sau... | Sửa hai lỗi trong HTMC: (1) sai địa điểm 'Jetavana' (Kỳ Viên) trong khi kinh trú tại Rājagaha và MS ghi veḷuvanaṁ (Trúc Lâm); (2) lỗi chính tả thiếu dấu phụ 'Diighalatthi' thành Dīghalaṭṭhi (cũng ở 0.3, 1.4). |
| `sn2.13:2.2` | *Ākaṅkhe ce hadayassānupattiṁ;* |  | nếu ước mong sự chứng đạt của tâm; | R1-13 & R1-04 (ACCEPTED): chuẩn hóa 'anupatti' = 'sự chứng đạt' và bahubbīhi 'tadānisaṁso' = 'với tâm thuần thiện, không nương tựa, lấy điều ấy làm lợi ích.' (đề xuất đồng bộ ngược sn2.2:2.2, 2.4). |

### SN 2.14 — Kinh Nandana (*Nandanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.14:2.2` | *Anāvaṭaṁ bhagavato ñāṇadassanaṁ;* |  | tri kiến của Thế Tôn không bị chướng ngại. | Loại bỏ các từ phóng đại không có trong MS ('Bậc Đại Giác toàn trí', 'vạn năng'); anāvaṭaṁ nghĩa sát là 'không bị che khuất / không bị chướng ngại'. Tại 2.5 khôi phục dukkha = 'khổ đau' (không thu hẹp thành 'sầu khổ') và tại 2.6 dùng pūjayanti = 'cúng dường' (không chỉ 'lạy'). |

### SN 2.15 — Kinh Candana (*Candanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.15:2.1` | *“Kathaṁsu tarati oghaṁ,* |  | “Làm sao vượt qua bộc lưu, | Bám sát MS Kathaṁsu ('làm sao / bằng cách nào', khớp HTMC) thay vì dị bản ko su mà Sujato dịch 'Who here'. Tên kinh giữ Candana (ghi chú nghĩa từ nguyên là gỗ chiên đàn). |
| `sn2.15:4.3` | *Nandīrāgaparikkhīṇo,* |  | đã đoạn tận hỷ và tham, | Hiệu đính theo MS: nandīrāga = 'hỷ và tham' (không phải nandībhava 'hỷ, hữu ái' như HTMC). |

### SN 2.16 — Kinh Vāsudatta (*Vāsudattasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.16:0.3` | *Vāsudattasutta* |  | Kinh Vāsudatta (Vāsudattasutta) | Dị bản tên Thiên tử quan trọng: Mahāsaṅgīti (và Sujato) ghi Vāsudatta (cả ở 0.3 và 1.1 vāsudatto devaputto), trong khi HTMC ghi Sudatta (Tu-đạt-đa). Giữ chuẩn MS Vāsudatta. |
| `sn2.16:2.4` | *sato bhikkhu paribbaje”ti.* |  | Tỷ-kheo nên chánh niệm du hành.” | Giữ nguyên [TM] sát MS: paribbaje = 'du hành' (chủ ngữ đã là vị Tỷ-kheo nên HTMC dịch 'Xuất gia' làm lệch sắc thái); đồng thời kāmarāga = 'dục tham' (2.3). |

### SN 2.17 — Kinh Subrahmā (*Subrahmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.17:0.3` | *Subrahmasutta* |  | Kinh Subrahmā (Subrahmasutta) | Sửa lỗi dấu huyền 'Subrahmà' trong HTMC thành nguyên âm dài chuẩn Pāli Subrahmā (ở 0.3 và 1.1), trong khi giữ tên kinh MS Subrahmasutta trong ngoặc. |
| `sn2.17:2.3` | *Anuppannesu kicchesu,* |  | về những hoạn nạn chưa sinh khởi, | Hiệu đính lỗi dịch nghĩa lớn của HTMC: kicchesu nghĩa là 'những khó khăn / hoạn nạn / sự khốn đốn', anuppannesu = 'chưa sinh khởi', uppatitesu = 'đã xảy đến', không phải 'điều mong ước / không mong'. |
| `sn2.17:3.1` | *“Nāññatra bojjhā tapasā,* |  | “Ngoại trừ sự giác ngộ và nhiệt tâm tinh cần, | R1-15 (MODIFIED): chuyển phủ định về 'Ta không thấy' ở 3.4 và đổi 'Không ngoài' -> 'Ngoại trừ / ngoại trừ' rõ nghĩa loại trừ, 0 cảnh báo NEGATION_REVIEW. |
| `sn2.17:4.1` | *Idamavoca …pe…* |  | [Thế Tôn] đã nói như vậy … (lược) … | R1-01 (MODIFIED — HIGH): bỏ liên từ 'rồi' tự thêm và đóng ngoặc vuông đối xứng '[Thế Tôn]' / '[Thiên tử]' phân định rõ chủ ngữ hai vế qua chỗ lược MS. |

### SN 2.18 — Kinh Kakudha (*Kakudhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.18:1.3` | *Atha kho kakudho devaputto abhikkantāya rattiyā abhikkantavaṇṇo kevalakappaṁ añjanavanaṁ obh...* |  | Rồi khi đêm đã về khuya, Thiên tử Kakudha với dung sắc thù thắng, chiếu sáng toàn bộ rừng Añjana, đi đến chỗ Thế Tôn; sau ... | Sửa lỗi chính tả HTMC 'Kokudha' thành Kakudha và bổ sung dấu phụ Añjana (ở 1.2 và 1.3); lưu ý Kakudha ở sn2.18 là tên Thiên tử nam tính (kakudho devaputto), khác dòng sông Kakudhā trong DN 16. |
| `sn2.18:2.1` | *“Kacci tvaṁ anagho bhikkhu,* |  | “Phải chăng Ngài không sầu muộn, này Tỷ-kheo, | R1-06 & R1-16 (ACCEPTED): phục hồi câu hỏi 'Phải chăng...?' và đồng bộ 'aratī' = 'sự bất mãn' tại 2.4, 3.4, 4.4. |
| `sn2.18:5.1` | *“Aghajātassa ve nandī,* |  | “Nơi người đã phát sinh sầu muộn quả thật có hoan hỷ, | R1-07 & R1-08 (ACCEPTED): chuyển 'aghajātassa/nandījātassa' sang nội động 'Nơi người đã phát sinh...' và sửa 'là Tỷ-kheo...' -> 'vị Tỷ-kheo...;'. |

### SN 2.19 — Kinh Uttara (*Uttarasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.19:2.1` | *“Upanīyati jīvitamappamāyu,* |  | “Mạng sống bị dắt dẫn, tuổi thọ chẳng bao lâu, | R1-18 (REJECTED): giữ khóa TM sn1.3:2.1–3.4 ('Mạng sống bị dắt dẫn, tuổi thọ chẳng bao lâu,') và âm vang ngữ căn √nī; chỉ cập nhật 1.2 sang 'nói lên bài kệ này' theo R1-10. |
| `sn2.19:2.2` | *Jarūpanītassa na santi tāṇā;* |  | người bị dẫn đến già không có chỗ che chở; | Giữ nguyên [TM] song song với sn1.3: tāṇā = 'chỗ che chở' (không phải 'nơi dừng bước'), lokāmisaṁ = 'mồi nhử thế gian' (sát ẩn dụ āmisa = mồi câu hơn 'thế lợi'). |

### SN 2.20 — Kinh Anāthapiṇḍika (Cấp Cô Độc) (*Anāthapiṇḍikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.20:1.1` | *Ekamantaṁ ṭhito kho anāthapiṇḍiko devaputto bhagavato santike imā gāthāyo abhāsi:* |  | Đứng một bên, Thiên tử Anāthapiṇḍika nói lên những bài kệ này trước mặt Thế Tôn: | R1-02 (ACCEPTED): chuẩn hóa ṭhito (tĩnh) và abhāsi (nói lên). |
| `sn2.20:2.2` | *isisaṅghanisevitaṁ;* |  | nơi hội chúng các bậc ẩn sĩ thường lui tới; | R1-03 (MODIFIED): bỏ bị động 'được', giữ 'các bậc ẩn sĩ' theo mn143:17.4, làm rõ ni-sevati. |
| `sn2.20:2.3` | *Āvutthaṁ dhammarājena,* |  | chốn bậc Pháp Vương cư trú, | R1-04 (MODIFIED): bỏ bị động 'được', tránh lặp 'nơi', giữ 'cư trú' theo mn143:17.5. |
| `sn2.20:3.2` | *sīlaṁ jīvitamuttamaṁ;* |  | giới và đời sống tối thượng; | R1-05 (ACCEPTED): jīvita = 'đời sống', phân biệt với ājīva. |
| `sn2.20:4.4` | *evaṁ tattha visujjhati.* |  | như vậy sẽ được thanh tịnh trong đó. | R1-06 (ACCEPTED): tattha hồi chỉ dhammaṁ, đồng bộ sn1.48:3.4. |
| `sn2.20:5.3` | *Yopi pāraṅgato bhikkhu,* |  | dù là vị Tỷ-kheo đã sang đến bờ bên kia, | R1-08 (ACCEPTED): gọn mạch thơ, bỏ 'nào' tách hô ứng. |
| `sn2.20:5.4` | *etāvaparamo siyā”ti.* |  | cao nhất cũng chỉ đến chừng ấy.” | R1-09 (ACCEPTED): đổi 'tối đa' thành 'cao nhất' hợp âm hưởng kệ. |
| `sn2.20:6.2` | *Idaṁ vatvā bhagavantaṁ abhivādetvā padakkhiṇaṁ katvā tatthevantaradhāyi.* |  | Sau khi nói điều ấy, vị ấy đảnh lễ Thế Tôn, đi vòng quanh giữ phía hữu hướng về Ngài, rồi biến mất ngay tại đó. | Khác mn143:18.2–18.4, bản Pāli MS sn2.20 không có câu 'Samanuñño satthā ahosi'. Giữ 1–1 theo Pāli MS sn2.20 và đồng bộ công thức sn2.8:7.2. |
| `sn2.20:7.2` | *“imaṁ, bhikkhave, rattiṁ aññataro devaputto abhikkantāya rattiyā abhikkantavaṇṇo kevalakappa...* |  | “Này các Tỷ-kheo, đêm vừa qua, khi đêm đã về khuya, có một vị Thiên tử với dung sắc thù thắng, chiếu sáng toàn bộ Kỳ Viên,... | R1-11 (ACCEPTED): imaṁ rattiṁ hồi cứu sau 7.1, khớp TM dn32:12.2. |
| `sn2.20:7.3` | *Ekamantaṁ ṭhito kho, bhikkhave, so devaputto mama santike imā gāthāyo abhāsi:* |  | Đứng một bên, này các Tỷ-kheo, vị Thiên tử ấy nói lên những bài kệ này trước mặt Ta: | R1-12 (ACCEPTED): đồng bộ 1.1 (ṭhito / abhāsi). |
| `sn2.20:12.2` | *Idaṁ vatvā maṁ abhivādetvā padakkhiṇaṁ katvā tatthevantaradhāyī”ti.* |  | Sau khi nói điều ấy, vị ấy đảnh lễ Ta, đi vòng quanh giữ phía hữu hướng về Ta, rồi biến mất ngay tại đó.” | Khôi phục dòng Pāli MS không có ở EN Sujato; khác mn143:19.21 vì sn2.20 không có cụm 'Samanuñño me satthā’ti. Đóng ngoặc kép cho lời Thế Tôn mở tại 7.2; đồng bộ sn2.8:14.1. |
| `sn2.20:13.1` | *Evaṁ vutte, āyasmā ānando bhagavantaṁ etadavoca:* |  | Khi nghe nói như vậy, Tôn giả Ānanda bạch Thế Tôn: | R1-21 (ACCEPTED): Evaṁ vutte tự nhiên, đồng bộ sn1.11:4.1. |
| `sn2.20:13.4` | *“Sādhu sādhu, ānanda, yāvatakaṁ kho, ānanda, takkāya pattabbaṁ anuppattaṁ taṁ tayā.* |  | “Lành thay, lành thay, này Ānanda. Điều có thể đạt được bằng sự suy luận đến chừng nào, này Ānanda, ông đã đạt đến chừng ấy. | R1-22 (MODIFIED): tách hai hô ngữ 'này Ānanda' bằng dấu chấm điềm đạm, giữ cấu trúc đơn 'đến chừng nào ... đến chừng ấy' khớp mn143:20.4–20.5. |
| `sn2.20:13.6` | *Anāthapiṇḍikavaggo dutiyo.* |  | Phẩm thứ hai là Phẩm Anāthapiṇḍika (Anāthapiṇḍikavagga). | Khôi phục dòng kết Phẩm 2 theo Pāli MS (đồng bộ công thức sn1.50:13.5). |
| `sn2.20:14.5` | *Uttaro navamo vutto,* |  | thứ chín được nêu là Uttara, | R1-23 (ACCEPTED): làm mượt văn phong kệ tóm tắt uddāna cho vutto. |

### SN 2.21 — Kinh Siva (*Sivasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.21:0.2` | *3. Nānātitthiyavagga* |  | 3. Phẩm Các Ngoại Đạo (Nānātitthiyavagga) | Giữ tên phẩm tiếng Việt quen thuộc (hiệu đính ký tự lỗi 'Đ' U+00D0 của HTMC thành 'Đ' U+0110) kèm tên Pāli MS đầy đủ dấu phụ Nānātitthiyavagga, thống nhất ở cả sn2.21:0.2 và sn2.22:0.2. |
| `sn2.21:1.4` | *Ekamantaṁ ṭhito kho sivo devaputto bhagavato santike imā gāthāyo abhāsi:* |  | Đứng sang một bên, Thiên tử Siva nói lên những bài kệ này trước mặt Thế Tôn: | R1-07 (ACCEPTED): chuẩn hóa 'abhāsi' -> 'nói lên' khớp sn1.31:1.4. |
| `sn2.21:2.4` | *seyyo hoti na pāpiyo.* |  | được tốt hơn, chẳng phải xấu hơn. | Hiệu đính [TM] ('Chỉ tốt hơn, chẳng xấu.'): khôi phục động từ 'hoti' (được), cấp so sánh hơn 'pāpiyo' (xấu hơn), bỏ chữ hoa giữa câu và khớp nguyên văn sn1.31:2.4 final. |
| `sn2.21:4.4` | *sokamajjhe na socati.* |  | giữa chốn sầu muộn không sầu muộn. | Hiệu đính [TM] ('Giữa sầu không sầu muộn.'): bỏ viết hoa giữa câu và đồng bộ nguyên văn sn1.31:6.4 final. |
| `sn2.21:6.4` | *sattā gacchanti suggatiṁ.* |  | chúng sinh đi đến thiện thú. | Hiệu đính [TM] ('Chúng sinh đến cõi lành.'): bám sát động từ 'gacchanti' (đi đến), thuật ngữ 'suggatiṁ' (thiện thú), đồng bộ nguyên văn sn1.31:10.4 final và chuẩn hóa chính tả 'sinh' (v1.1.0-LOCKED) thay dạng cũ của 'sinh' của HTMC. |
| `sn2.21:7.4` | *sattā tiṭṭhanti sātatan”ti.* |  | chúng sinh an trụ mãi bền lâu.” | Giữ nguyên [TM] khớp sn1.31:12.4 final: theo Chú giải Spk và ngữ nguyên MS 'sātataṁ' (liên tục, trường cửu = niccakālaṁ), khác với cách đọc theo gốc 'sāta' (an lạc) ở HTMC và Sujato. |
| `sn2.21:9.4` | *sabbadukkhā pamuccatī”ti.* |  | được giải thoát khỏi mọi khổ đau.” | R1-11 (ACCEPTED): khôi phục bị động 'được' cho 'pamuccati' và bỏ 'nỗi' thu hẹp 'sabbadukkhā'; đề xuất đồng bộ ngược về sn1.31:15.4. |

### SN 2.22 — Kinh Khema (*Khemasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.22:0.3` | *Khemasutta* |  | Kinh Khema (Khemasutta) | Hiệu đính lỗi dấu phụ và giống ngữ pháp trong HTMC: nguyên bản MS ghi 'Khemasutta' và 'khemo devaputto' (danh từ giống đực, gốc Khema), không phải 'Khemā' (giống cái — tên Tỷ-kheo ni Khemā ở SN 44.1). |
| `sn2.22:1.1` | *Ekamantaṁ ṭhito kho khemo devaputto bhagavato santike imā gāthāyo abhāsi:* |  | Đứng sang một bên, Thiên tử Khema nói lên những bài kệ này trước mặt Thế Tôn: | R1-12 (ACCEPTED): chuẩn hóa 'abhāsi' -> 'nói lên', giữ nguyên giống đực 'Thiên tử Khema'. |
| `sn2.22:5.1` | *Paṭikacceva taṁ kayirā,* |  | Nên làm ngay từ trước việc ấy, | R1-19 (ACCEPTED): nhấn mạnh trợ từ 'eva' trong 'paṭikacceva' và bỏ lặp chữ 'điều' với dòng 5.2. |
| `sn2.22:5.4` | *mantā dhīro parakkame.* |  | bậc trí nên khéo suy xét mà tinh tấn. | R1-01 HIGH (MODIFIED): sửa triệt để lỗi cú pháp 'mantā' (đối lập 'sākaṭikacintāya', không tách đồng vị rời rạc và không nhầm với 'manta' = thần chú). |

### SN 2.23 — Kinh Serī (*Serīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.23:0.3` | *Serīsutta* |  | Kinh Serī (Serīsutta) | Bảo toàn dấu phụ MS ‘Serī’ (nguyên âm dài ī thay dấu huyền ‘Serì’ của HTMC). Tương tự tại sn2.23:1.1. |
| `sn2.23:8.1` | *Bhūtapubbāhaṁ, bhante, sirī nāma rājā ahosiṁ dāyako dānapati dānassa vaṇṇavādī.* |  | Bạch Thế Tôn, thuở xưa con là vị vua tên Serī, là người hay bố thí, là bậc thí chủ, là người tán thán sự bố thí. | Lưu ý dị bản chính tả ngay trong MS: 0.3/1.1 ghi ‘serī’ nhưng 8.1 ghi ‘sirī nāma rājā’. Thống nhất ‘Serī’ theo mạch tên bài kinh, tên Thiên tử và cả HTMC/Sujato. |
| `sn2.23:8.2` | *Tassa mayhaṁ, bhante, catūsu dvāresu dānaṁ dīyittha samaṇabrāhmaṇakapaṇaddhikavanibbakayācak...* |  | Bạch Thế Tôn, tại bốn cửa thành của con, việc bố thí được thực hiện cho các Sa-môn, Bà-la-môn, người nghèo khổ, kẻ lữ hành... | Hiệu đính HTMC: khôi phục đúng thứ tự ‘Sa-môn, Bà-la-môn’ và đủ 6 hạng người theo hợp từ MS (‘kapaṇa’ = người nghèo khổ, ‘addhika’ = kẻ lữ hành, ‘vanibbaka’ = người van xin, ‘yācaka’ = kẻ ăn xin); bỏ các nghĩa ‘đói’, ‘tàn phế’ không có trong MS. |
| `sn2.23:8.3` | *Atha kho maṁ, bhante, itthāgāraṁ upasaṅkamitvā etadavoca:* |  | Rồi bạch Thế Tôn, các cung phi đi đến chỗ con và thưa rằng: | HIỆU ĐÍNH LỖI NGƯỢC CHỦ NGỮ HTMC: ‘maṁ’ là đối cách (‘chỗ con’), ‘itthāgāraṁ’ là chủ cách số ít trung tính (‘các cung phi / hậu cung’); các cung phi chủ động đến chỗ vua chứ không phải vua đến chỗ họ. |
| `sn2.23:8.10` | *Tattha itthāgārassa dānaṁ dīyittha; mama dānaṁ paṭikkami.* |  | Ở đó, việc bố thí của các cung phi được thực hiện; việc bố thí của con bị ngừng lại. | ‘paṭikkami’ nghĩa là lui lại/giảm dần/bị thu hẹp (khớp câu 12.2 ‘không còn việc bố thí nào của Đại vương’); hiệu đính cách dịch ‘trở lui lại cho con’ của HTMC dễ gây hiểu nhầm là hoàn trả lại. Áp dụng thống nhất ở 9.8, 10.8, 11.8. |
| `sn2.23:12.4` | *‘tena hi, bhaṇe, yo bāhiresu janapadesu āyo sañjāyati tato upaḍḍhaṁ antepure pavesetha, upaḍ...* |  | ‘Vậy thì này các ngươi, nguồn thu nào phát sinh từ các vùng xứ bên ngoài, một nửa hãy đưa vào nội cung, một nửa hãy ngay t... | Hiệu đính HTMC: ‘bāhiresu janapadesu’ là các vùng/quận biên địa bên ngoài (không phải ‘nước ngoài’); ‘antepure’ là nội cung/hoàng cung (không phải ‘nội thành’); khôi phục đủ 6 hạng người giống 8.2. |
| `sn2.23:12.7` | *Acchariyaṁ, bhante, abbhutaṁ, bhante.* |  | Thật hy hữu thay, bạch Thế Tôn! Thật kỳ diệu thay, bạch Thế Tôn! | Kiểm chứng [TM]: sửa thứ tự đảo ngược trong [TM] 12.7 để thống nhất 100% với 5.1. |

### SN 2.24 — Kinh Ghaṭīkāra (*Ghaṭīkārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.24:2.4` | *tiṇṇā loke visattikan”ti.* |  | đã vượt qua sự bám chấp ở đời.” | Kiểm chứng [TM]: thống nhất dùng ‘sự bám chấp’ ở cả 2.4 và 11.4 khớp sn1.50:1.4 và sn1.50:10.4 (thay ‘sự bám víu’ ở [TM] 2.4). |
| `sn2.24:4.6` | *dibbayogaṁ upaccagun”ti.* |  | và vượt thoát ách trói buộc của cõi trời.” | Kiểm chứng [TM]: sửa lỗi dấu hỏi chấm ‘?’ sai câu khẳng định trong [TM] 4.6 (và tương tự tại [TM] 7.4 ‘đã cắt đứt trói buộc của hữu.”’), khớp sn1.50:3.6 và sn1.50:6.4. |
| `sn2.24:8.4` | *vācaṁ bhāsasi īdisan”ti.* |  | mà nói được lời như thế?” | HIỆU ĐÍNH LỖI NGHIÊM TRỌNG HTMC: nguyên bản khẳng định ‘mà nói được lời như thế?’, hoàn toàn không có từ phủ định ‘na’ (‘không’). |

### SN 2.25 — Kinh Jantu (*Jantusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.25:1.2` | *ekaṁ samayaṁ sambahulā bhikkhū, kosalesu viharanti himavantapasse araññakuṭikāya uddhatā unn...* |  | Một thời, có nhiều vị Tỷ-kheo sống tại xứ Kiều-tát-la, bên sườn núi Himavanta, trong một am cốc giữa rừng; các vị ấy trạo ... | Chuẩn hóa ‘Kiều-tát-la’ (Hiến pháp v1.1.0-LOCKED) thay ‘Câu-tát-la’; giữ ‘Himavanta’ theo MS không chêm ngoặc đơn. Chuỗi 10 tính từ mô tả thống nhất liên tạng với ud4.2:1.3 đã nghiệm thu. |
| `sn2.25:2.1` | *Atha kho jantu devaputto tadahuposathe pannarase yena te bhikkhū tenupasaṅkami; upasaṅkamitv...* |  | Rồi Thiên tử Jantu, vào đúng ngày Bố-tát mười lăm hôm ấy, đi đến chỗ các Tỷ-kheo đó; sau khi đến, liền nói với các Tỷ-kheo... | R1-13 (ACCEPTED): giữ đúng phạm vi ‘pannarase’ (ngày 15 nửa tháng âm lịch) và ‘tadahu’ (hôm ấy), bỏ chữ thêm ‘tháng ấy’. |
| `sn2.25:3.2` | *bhikkhū gotamasāvakā;* |  | các Tỷ-kheo, đệ tử của Gotama; | Giữ nguyên ‘Gotama’ theo Hiến pháp v1.1.0-LOCKED (pali_diacritic_preserved), không chêm danh hiệu ‘Bậc Đại Giác’ không có trong MS. |
| `sn2.25:4.1` | *Dupposaṁ katvā attānaṁ,* |  | Nay tự khiến mình thành kẻ khó nuôi dưỡng, | HIỆU ĐÍNH LỖI NGHIÊM TRỌNG HTMC: ‘dupposa’ (du + poseti) nghĩa là ‘khó nuôi dưỡng’, hoàn toàn không phải ‘duccarita’ (‘ác hạnh’). |

### SN 2.29 — Kinh Susima (*Susimasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.29:0.3` | *Susimasutta* |  | Kinh Susima (Susimasutta) | Khóa nguyên âm ngắn 'i' theo chính tả Pāli MS 'Susima' (không dùng 'Susīma' như bản EN Sujato); đồng bộ tại 4.1, 7.1, 8.2, 9.2, 10.2, 11.2, 12.1, 14.1 và sn2.30:18.4. |
| `sn2.29:15.4` | *kālaṁ kaṅkhati sudanto”ti.* |  | bậc khéo điều phục, đang chờ đợi thời điểm của mình.” | Lược bỏ dòng thêm 'Để hưởng quả thuần thục' không có trong Pāli MS của HTMC; giữ sát nghĩa 'kālaṁ kaṅkhati sudanto'. |

### SN 2.30 — Kinh Đệ Tử Các Ngoại Đạo (*Nānātitthiyasāvakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn2.30:0.3` | *Nānātitthiyasāvakasutta* |  | Kinh Đệ Tử Các Ngoại Đạo (Nānātitthiyasāvakasutta) | Khôi phục yếu tố 'sāvaka' (đệ tử) bị rơi trong tiêu đề HTMC; bỏ ký tự lỗi Đ (U+00D0). |

### SN 3.1 — Kinh Tuổi Trẻ (*Daharasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.1:0.1` | *Saṁyutta Nikāya 3.1* |  | Tương Ưng Bộ Kinh 3.1: Tương Ưng Kiều-tát-la (Kosalasaṁyutta) | R1-004 (ACCEPTED): thay '—' không có trong Pāli MS bằng ':' đồng bộ tiền lệ sn2.1:0.1. |
| `sn3.1:0.2` | *1. Paṭhamavagga* |  | 1. Phẩm Thứ Nhất (Paṭhamavagga) | Bám sát nguyên bản Mahāsaṅgīti ‘1. Paṭhamavagga’ (đối lập với tiêu đề EN Sujato ghi nhầm là ‘1. Shackles’). |
| `sn3.1:1.3` | *Atha kho rājā pasenadi kosalo yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavatā saddhiṁ sa...* |  | Rồi vua Pasenadi xứ Kiều-tát-la đi đến chỗ Thế Tôn; sau khi đến, nói lời chào hỏi với Thế Tôn. | Bảo toàn chi tiết vua Pasenadi chưa quy y nên chỉ chào hỏi xã giao (sammodi), khác với sn3.2:1.2 sau khi quy y dùng abhivādetvā (đảnh lễ). |
| `sn3.1:2.1` | *“Yepi te, bho gotama, samaṇabrāhmaṇā saṅghino gaṇino gaṇācariyā ñātā yasassino titthakarā sā...* |  | “Thưa Tôn giả Gotama, ngay cả những Sa-môn và Bà-la-môn có hội chúng, có đồ chúng, là đạo sư của đồ chúng, nổi tiếng, có d... | R1-001 & R1-008 (ACCEPTED): tách rạch ròi 'saṅghino' khỏi 'Tăng chúng' Phật giáo và đổi 'giáo sư' -> 'đạo sư' khớp TM snp3.6:2.1. |
| `sn3.1:2.2` | *pūraṇo kassapo, makkhali gosālo, nigaṇṭho nāṭaputto, sañcayo belaṭṭhaputto, pakudho kaccāyan...* |  | Pūraṇa Kassapa, Makkhali Gosāla, Nigaṇṭha Nāṭaputta, Sañcaya Belaṭṭhaputta, Pakudha Kaccāyana, Ajita Kesakambala; | Hiệu đính đúng 100% chính tả và dấu phụ Mahāsaṅgīti cho cả 6 ngoại đạo sư (Sañcaya Belaṭṭhaputta, Pakudha Kaccāyana, Nigaṇṭha Nāṭaputta, Pūraṇa Kassapa), khắc phục lỗi chính tả ở bản tham khảo HTMC. |
| `sn3.1:2.4` | *Kiṁ pana bhavaṁ gotamo daharo ceva jātiyā navo ca pabbajjāyā”ti?* |  | Huống chi Tôn giả Gotama lại còn trẻ về tuổi đời và mới xuất gia?” | Bỏ thành ngữ diễn giải ‘sinh sau đẻ muộn’ và chuẩn hóa ‘jātiyā’ là ‘về tuổi đời’ cùng câu hỏi rút gọn sát Pāli. |
| `sn3.1:3.1` | *“Cattāro kho me, mahārāja, daharāti na uññātabbā, daharāti na paribhotabbā.* |  | “Này Đại vương, có bốn hạng này không nên bị khinh thường vì còn trẻ nhỏ, không nên bị miệt thị vì còn trẻ nhỏ. | Giữ rõ ‘bốn hạng’ (cattāro) theo khóa liên kinh SN 3.1 và loại bỏ ký tự lỗi Unicode ETH ‘Đ’. |
| `sn3.1:6.5` | *Tasmā taṁ parivajjeyya,* |  | Vì vậy, hãy tránh xa vị ấy, | Kiểm chứng [TM] ‘Vì vậy, hãy tránh xa kẻ ấy,’ đối với đại từ taṁ chỉ Khattiyo (vị Sát-đế-lỵ) nên chỉnh sang ‘vị ấy’ cho đúng ngữ cảnh kính trọng; tương tự ở sn3.1:8.5 (loài rắn) và sn3.1:10.5 (ngọn lửa) chỉnh sang ‘nó’. |
| `sn3.1:9.1` | *Pahūtabhakkhaṁ jālinaṁ,* |  | Ngọn lửa bừng cháy ăn ngấu nghiến thật nhiều, | Hiệu đính lỗi HTMC dịch nhầm ‘jālinaṁ’ (tính từ từ jāla/jālā = bừng cháy, có ngọn lửa) thành ‘đầy khát vọng’ (nhầm với từ jālini = ái dục). |
| `sn3.1:10.1` | *Laddhā hi so upādānaṁ,* |  | Vì khi bắt được nhiên liệu rồi, | Giải trình cảnh báo Gate 1 (GLOSSARY_CHECK): giữ 'nhiên liệu' theo ngữ cảnh ẩn dụ ngọn lửa vật lý (pāvakaṁ), không ép thuật ngữ 'chấp thủ'. |
| `sn3.1:12.1` | *Yañca kho sīlasampanno,* |  | Nhưng kẻ nào bị bậc đầy đủ giới hạnh, | R1-002 (MODIFIED): khôi phục tân ngữ 'yaṁ' qua cấu trúc bị động giữ ranh giới Bilara 1–1 (dấu phẩy đồng vị sau 'vị Tỷ-kheo,') và làm rõ tiền ngữ cho 12.3/12.6. |
| `sn3.1:12.3` | *Na tassa puttā pasavo,* |  | kẻ ấy chẳng còn con cái hay gia súc, | Kiểm chứng [TM] ‘Vị ấy không có con cái hay gia súc,’ — đại từ tassa ở đây chỉ người xúc phạm bị oai lực vị Tỷ-kheo thiêu đốt (tân ngữ yaṁ ở 12.1), KHÔNG chỉ vị Tỷ-kheo nên đổi thành ‘kẻ ấy’ để tránh hiểu sai chủ thể. |
| `sn3.1:12.6` | *tālāvatthū bhavanti te.* |  | những kẻ ấy trở thành như gốc cây ta-la. | Giữ hình ảnh kinh điển ‘gốc cây ta-la’ (tālāvatthu: gốc cây cọ/ta-la một khi bị đốn ngang thì không bao giờ đâm chồi lại, đối lập trực tiếp với pārohā ở 11.3). |
| `sn3.1:14.3` | *Seyyathāpi, bhante, nikkujjitaṁ vā ukkujjeyya, paṭicchannaṁ vā vivareyya, mūḷhassa vā maggaṁ...* |  | Bạch Thế Tôn, cũng như người dựng đứng lại vật bị úp ngược, phơi bày ra vật bị che kín, chỉ đường cho kẻ bị lạc lối, hay đ... | R1-014 (ACCEPTED): khớp thì tương lai 'dakkhanti', bổ sung 'với ý nghĩ:' theo TM dn14:3.12.3/mn84:10.3 và thống nhất 'Pháp' với sn3.1:14.4. |

### SN 3.2 — Kinh Con Người (*Purisasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.2:2.7` | *Idamavoca …pe…* |  | Thế Tôn đã thuyết như vậy. Thuyết xong điều ấy, bậc Thiện Thệ, bậc Đạo Sư lại nói thêm: | Phục hồi đầy đủ câu chuyển tiếp kệ chuẩn mực theo sn3.1:4.1–4.2 (HTMC lược bỏ). |
| `sn3.2:3.1` | *“Lobho doso ca moho ca,* |  | “Tham, sân cùng với si, | Khôi phục nghĩa chính xác của tacasāraṁva samphalaṁ (như chính quả của cây tre làm chết cây tre) và attasambhūtā hiṁsanti (sinh từ tự thân rồi làm hại người ấy), sửa sai lệch lớn trong bản dịch HTMC. |

### SN 3.3 — Kinh Già Chết (*Jarāmaraṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.3:0.3` | *Jarāmaraṇasutta* |  | Kinh Già Chết (Jarāmaraṇasutta) | Sửa nhan đề theo nguyên bản Mahāsaṅgīti ‘Jarāmaraṇasutta’ thay vì ‘Vua’ ở bản HTMC. |
| `sn3.3:1.3` | *“atthi nu kho, bhante, jātassa aññatra jarāmaraṇā”ti?* |  | “Bạch Thế Tôn, đối với người đã sinh ra, có gì khác ngoài già và chết chăng?” | R1-003 (ACCEPTED): bám sát 'aññatra jarāmaraṇā', bỏ danh từ thêm ngoài 'lối thoát' và lỗi kết hợp từ tiếng Việt. |
| `sn3.3:1.5` | *Yepi te, mahārāja, khattiyamahāsālā aḍḍhā mahaddhanā mahābhogā pahūtajātarūparajatā pahūtavi...* |  | Này Đại vương, ngay cả những vị đại phú Sát-đế-lỵ giàu có, nhiều tiền của, tài sản lớn, nhiều vàng bạc, nhiều của cải và v... | R1-016 (ACCEPTED): trả lại đầy đủ nghĩa 'vitta' (của cải) thay vì 'tư trang' bị thu hẹp. |
| `sn3.3:1.6` | *Yepi te, mahārāja, brāhmaṇamahāsālā …pe…* |  | Này Đại vương, ngay cả những vị đại phú Bà-la-môn giàu có, nhiều tiền của, tài sản lớn, nhiều vàng bạc, nhiều của cải và v... | Phục hồi đầy đủ mệnh đề rút gọn (peyyāla) song song với sn3.3:1.5 và sn3.3:1.7. |
| `sn3.3:2.1` | *“Jīranti ve rājarathā sucittā,* |  | “Xe vua tô vẽ rực rỡ rồi cũng cũ mòn, | R1-017 (MODIFIED): sát nghĩa 'sucittā' (tô vẽ rực rỡ), rút nhịp 10 tiếng cô đọng trên 1 dòng Bilara. |
| `sn3.3:2.4` | *Santo have sabbhi pavedayantī”ti.* |  | bậc thiện quả thật tuyên thuyết như vậy với các bậc thiện.” | Phục hồi từ have (‘quả thật’) và sabbhi (‘với các bậc thiện’) bị lược trong bản HTMC. |

### SN 3.4 — Kinh Thân Ái (*Piyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.4:1.8` | *Kiñcāpi te evaṁ vadeyyuṁ:* |  | Dù họ có nói như vầy: | R1-018 (ACCEPTED) & R1-020 (MODIFIED): bỏ cặp liên từ kép 'Mặc dù... nhưng' và khử lặp chữ 'chính' trên cả 4 đoạn song song (1.8–2.15). |
| `sn3.4:2.2` | *Ye hi keci, mahārāja, kāyena duccaritaṁ caranti, vācāya duccaritaṁ caranti, manasā duccarita...* |  | Này Đại vương, những ai thực hành ác hạnh bằng thân, thực hành ác hạnh bằng lời nói, thực hành ác hạnh bằng ý; | Phục hồi trọn vẹn đoạn Thế Tôn lặp lại suy tư của vua Pasenadi và tôn trọng dị bản MS ở sn3.4:2.3 có từ ‘tasmā’ (‘vì vậy’). |
| `sn3.4:2.10` | *tesaṁ piyo attā.* |  | với họ, tự ngã là thân ái. | Bám sát dị bản MS: sn3.4:2.3 có ‘tasmā’ (‘vì vậy,’), còn sn3.4:2.10 không có ‘tasmā’ nên chỉ dịch ‘với họ, tự ngã là thân ái.’ |
| `sn3.4:3.2` | *na naṁ pāpena saṁyuje;* |  | chớ gắn kết tự ngã ấy với điều ác. | R1-022 (ACCEPTED): giữ ấm đại từ chỉ 'tự ngã' và tinh lọc nhịp thơ kệ ở 3.4. |
| `sn3.4:5.1` | *Ubho puññañca pāpañca,* |  | Cả hai, công đức lẫn điều ác, | Hiệu đính đúng 6 dòng kệ (sửa trật tự bị xáo trộn và câu lặp thừa ở HTMC) và giữ chính xác câu hỏi-đáp đối xứng giữa kệ 4 và kệ 5. |

### SN 3.5 — Kinh Tự Bảo Hộ (*Attarakkhitasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.5:1.4` | *‘kesaṁ nu kho rakkhito attā, kesaṁ arakkhito attā’ti?* |  | ‘Đối với những ai, tự thân được bảo hộ; đối với những ai, tự thân không được bảo hộ?’ | Dùng 'tự thân' cho attā trong ngữ cảnh đạo đức đời thường (tránh hàm ý bản ngã siêu hình ātman, đồng bộ với 'tự thân' ở sn3.8:4.3 TM) và 'được bảo hộ' đồng bộ với nhan đề Kinh Tự Bảo Hộ. Giữ chính xác ký tự Đ (U+0110) thay vì Đ (U+00D0) trong bản số hóa HTMC. |
| `sn3.5:1.6` | *‘ye kho keci kāyena duccaritaṁ caranti, vācāya duccaritaṁ caranti, manasā duccaritaṁ caranti;* |  | ‘Những ai thực hành ác hạnh bằng thân, thực hành ác hạnh bằng lời nói, thực hành ác hạnh bằng ý; | Dịch sát duccaritaṁ caranti là 'thực hành ác hạnh' (đối xứng sucaritaṁ caranti = 'thực hành thiện hạnh' ở 1.13, 2.7), tránh giản lược thành 'làm ác / nói ác / nghĩ ác' làm mất thuật ngữ ác hạnh/thiện hạnh. Đồng thời hiệu đính bẫy sandhi hesā = hi + esā (1.11, 1.18, 2.5, 2.12) và nesā = na + esā. |
| `sn3.5:2.2` | *Ye hi keci, mahārāja, kāyena duccaritaṁ caranti …pe…* |  | Những ai thực hành ác hạnh bằng thân, thưa Đại vương, thực hành ác hạnh bằng lời nói, thực hành ác hạnh bằng ý; đối với nh... | Phục hồi đầy đủ phần lược …pe… ở 2.2 theo 1.6–1.8 và nối liền mạch với 2.3 (tesaṁ arakkhito attā.). Cũng phục hồi đầy đủ đoạn 2.1–2.13 mà HTMC và Sujato đều lược bỏ. |
| `sn3.5:2.14` | *Idamavoca …pe…* |  | Thế Tôn đã thuyết như vậy. Sau khi nói như vậy, bậc Thiện Thệ, bậc Đạo Sư lại nói thêm rằng: | Phục hồi đầy đủ công thức chuyển tiếp kệ theo sn3.1:4.1–4.2 (Idamavoca bhagavā. Idaṁ vatvāna sugato athāparaṁ etadavoca satthā:). Áp dụng đồng nhất cho sn3.5:2.14, sn3.6:2.4 và sn3.7:2.4. |
| `sn3.5:3.5` | *Sabbattha saṁvuto lajjī,* |  | Người biết hổ thẹn, thu thúc mọi nơi, | Giữ đúng TM ở 3.2–3.4 (saṁvaro = 'thu thúc') và dịch lajjī là 'người biết hổ thẹn' (có tàm quý), chuẩn xác hơn 'sincere' (Sujato) hay 'liêm sỉ' (HTMC). |

### SN 3.6 — Kinh Thiểu Số (*Appakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.6:1.4` | *‘appakā te sattā lokasmiṁ ye uḷāre uḷāre bhoge labhitvā na ceva majjanti, na ca pamajjanti, ...* |  | ‘Ít thay những chúng sinh ở đời, khi đạt được những tài sản hết sức lớn lao mà chẳng say sưa, chẳng phóng dật, chẳng rơi v... | Phân biệt rõ majjanti ('say sưa', √mad) và pamajjanti ('phóng dật', pa+√mad), cùng gedhaṁ āpajjanti ('rơi vào tham đắm'). Áp dụng đồng nhất cho 1.4, 1.5, 2.2, 2.3 (các đoạn 2.2–2.3 bị Sujato bỏ trống). |
| `sn3.6:3.4` | *migā kūṭaṁva oḍḍitaṁ;* |  | như loài nai chẳng hay chiếc bẫy đã giăng. | Atisāraṁ (tân ngữ của na bujjhanti) nghĩa là sự vượt quá giới hạn/sai phạm quá trớn; động từ na bujjhanti tiếp nối sang ví dụ kūṭaṁva oḍḍitaṁ (chiếc bẫy đã giăng sẵn), thay vì dịch thành 'đã bị mắc bẫy' (Sujato). |

### SN 3.7 — Kinh Xử Kiện (*Aḍḍakaraṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.7:1.3` | *“idhāhaṁ, bhante, aḍḍakaraṇe nisinno passāmi khattiyamahāsālepi brāhmaṇamahāsālepi gahapatim...* |  | “Bạch Thế Tôn, ở đây, khi con ngồi nơi công đường xét xử, con thấy cả những nhà đại phú Sát-đế-lỵ, những nhà đại phú Bà-la... | Hiệu đính 'pháp đường' (HTMC, dễ nhầm dhammasabhā) thành 'công đường xét xử' cho aḍḍakaraṇe. Tại 2.2 khôi phục trọn vẹn chuỗi tính từ giàu sang/tài sản bị Sujato lược bớt. |
| `sn3.7:1.5` | *‘alaṁ dāni me aḍḍakaraṇena, bhadramukho dāni aḍḍakaraṇena paññāyissatī’”ti.* |  | ‘Nay đã đủ rồi việc xử kiện đối với ta; nay vị hiền diện sẽ được biết đến qua việc xử kiện.’” | R1-001 MEDIUM (ACCEPTED): sửa thì tương lai bị động cho ‘paññāyissati’ và đổi ‘nhờ’ → ‘qua’ trung tính hóa ‘aḍḍakaraṇena’. |
| `sn3.7:3.4` | *macchā khippaṁva oḍḍitaṁ;* |  | như loài cá chẳng hay chiếc lờ đã giăng. | Hiệu đính trọng yếu: khippaṁ (biến thể/nhị hợp của khipa, dụng cụ bắt cá đan bằng nan hình phễu) + va (iva) được bổ nghĩa bởi phân từ oḍḍitaṁ (đã giăng sẵn), song song tuyệt đối với kūṭaṁva oḍḍitaṁ ở sn3.6:3.4. Sujato dịch nhầm thành trạng từ 'swiftly' (đồng âm khippa < Skt kṣipra). |

### SN 3.8 — Kinh Mallikā (*Mallikāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.8:0.3` | *Mallikāsutta* |  | Kinh Mallikā (Mallikāsutta) | Chuẩn hóa dấu phụ MS 'Mallikā' xuyên suốt nhan đề và toàn bài (bỏ dạng 'Mallikà' và 'Mạt-lỵ' ở HTMC). Đối chiếu sn3.8:4.4: TM 'Bởi thế, ai thương mình chớ hại người.' bám sát paramattakāmo ('người yêu thương chính mình') hơn 'desires self-knowledge' của Sujato. |

### SN 3.9 — Kinh Tế Đàn (*Yaññasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.9:1.2` | *Tena kho pana samayena rañño pasenadissa kosalassa mahāyañño paccupaṭṭhito hoti, pañca ca us...* |  | Lúc bấy giờ, một đại tế đàn của vua Pasenadi xứ Kiều-tát-la đã được chuẩn bị sẵn: năm trăm con bò đực, năm trăm con bò tơ ... | Bảo toàn đủ năm cụm số lượng 'năm trăm' (5 × 500) khớp nguyên bản Pāli ở cả 1.2 và 2.3 (đoạn 2.3–2.4 bị Sujato bỏ trống), lược bỏ chú thích ngoặc đơn '(urabbha)' của HTMC. |
| `sn3.9:4.2` | *sammāpāsaṁ vājapeyyaṁ;* |  | lễ quăng cọc, lễ rượu dũng lực, | R1-008 (ACCEPTED): chuẩn hóa từ nguyên ‘vājapeyyaṁ’ (vāja = dũng lực), giữ 5 âm tiết. |

### SN 3.10 — Kinh Trói Buộc (*Bandhanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.10:1.1` | *Tena kho pana samayena raññā pasenadinā kosalena mahājanakāyo bandhāpito hoti, appekacce raj...* |  | Lúc bấy giờ, vua Pasenadi xứ Kiều-tát-la đã cho bắt trói một đám đông người: một số bị trói bằng dây thừng, một số bị khóa... | Hiệu đính thứ tự bị đảo ở HTMC (andūhi là gông cùm/cùm, saṅkhalikāhi là dây xích) và giữ đúng việc kinh 3.10 trong MS không có câu Sāvatthinidānaṁ. ở đầu bài. Cũng phục hồi trọn vẹn lời tâu lặp lại của chư Tỷ-kheo ở 2.3 (Sujato bỏ trống). |
| `sn3.10:4.2` | *Yadāyasaṁ dārujaṁ pabbajañca;* |  | làm bằng sắt, bằng gỗ hay dây cỏ; | Giữ đúng thứ tự MS (āyasaṁ = sắt, dārujaṁ = gỗ, pabbajañca = dây cỏ babbaja, thay vì 'knots' của Sujato). Tại 5.2 giữ TM 'tuy lỏng' (sithilaṁ), hiệu đính 'tế nhị' của HTMC; tại 5.4 dịch anapekkhino = 'Không còn vấn vương' đối xứng apekkhā ở 4.4. |
| `sn3.10:4.3` | *Sārattarattā maṇikuṇḍalesu,* |  | Chính lòng đắm say khuyên tai nạm ngọc, | R1-011 (ACCEPTED): chuẩn hóa hợp từ chính phụ ‘maṇikuṇḍalesu’; đề xuất đồng bộ ngược về dhp345:3. |
| `sn3.10:5.5` | *Paṭhamo vaggo.* |  | Phẩm Thứ Nhất (Paṭhamavagga). | Phục hồi đầy đủ dòng kết phẩm Paṭhamo vaggo (5.5) và toàn bộ kệ tóm tắt 10 bài kinh (6.0–6.4) của Phẩm 1 Kosalasaṁyutta. |

### SN 3.11 — Kinh Bảy Đạo Sĩ Bện Tóc (*Sattajaṭilasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.11:0.2` | *2. Dutiyavagga* |  | 2. Phẩm Thứ Hai (Dutiyavagga) | Bám sát nguyên bản Pāli MS '2. Dutiyavagga' (cùng dùng cho sn3.12:0.2 và sn3.13:0.2), không theo nhan đề 'Childless' (Aputtaka) trong bản EN Sujato. |
| `sn3.11:1.1` | *Ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati pubbārāme migāramātupāsāde.* |  | Một thời, Thế Tôn trú tại Xá-vệ, ở Đông Viên (Pubbārāma), tại lâu đài của mẹ Migāra (Migāramātupāsāda). | Dùng 'Xá-vệ' theo bảng địa danh quen thuộc trong Hiến pháp v1.1.0, bảo toàn chính xác dấu phụ MS 'Pubbārāma' và 'Migāramātupāsāda', dịch sát nghĩa đen 'migāramātu' (mẹ của Migāra) và sửa ký tự lỗi Đ (U+00D0) thành Đ (U+0110). |
| `sn3.11:2.1` | *Tena kho pana samayena satta ca jaṭilā satta ca nigaṇṭhā satta ca acelakā satta ca ekasāṭakā...* |  | Lúc bấy giờ, có bảy đạo sĩ bện tóc, bảy vị Nigaṇṭha, bảy đạo sĩ lõa thể, bảy đạo sĩ mặc một tấm y và bảy vị du sĩ, với lôn... | R1-05 (ACCEPTED): bỏ khẩu ngữ ‘lỉnh kỉnh’, sát ‘khāri’ (quang gánh) và dạng MS ‘vividha’ (đủ loại). |
| `sn3.11:2.3` | *“rājāhaṁ, bhante, pasenadi kosalo …pe…* |  | “Thưa chư Tôn giả, con là vua Pasenadi xứ Kiều-tát-la; thưa chư Tôn giả, con là vua Pasenadi xứ Kiều-tát-la; | Phục hồi đầy đủ lược đoạn …pe… cho khớp với 'tikkhattuṁ nāmaṁ sāvesi' (xướng tên ba lần) ở 2.2 và nối liền mạch với lần thứ ba trong TM ở sn3.11:2.4. |
| `sn3.11:3.2` | *“ye te, bhante, loke arahanto vā arahattamaggaṁ vā samāpannā ete tesaṁ aññatarā”ti.* |  | “Bạch Thế Tôn, những vị ấy thuộc vào hàng các bậc A-la-hán ở đời, hoặc là những vị đã bước vào con đường A-la-hán.” | Nguyên bản Pāli MS là câu khẳng định (không có tiểu từ nghi vấn), không phải câu hỏi như bản HTMC. Giữ chuẩn gạch nối 'A-la-hán' và nghĩa sát 'arahattamaggaṁ samāpannā' (bước vào con đường A-la-hán). |
| `sn3.11:5.1` | *Saṁvāsena kho, mahārāja, sīlaṁ veditabbaṁ. Tañca kho dīghena addhunā, na ittaraṁ; manasikaro...* |  | Thưa Đại vương, nhờ sống chung mà biết được giới hạnh. Điều ấy cũng phải qua thời gian dài, chứ không phải thoáng chốc; ph... | Hiệu đính lỗi 'không thể khác được' (HTMC nhầm 'ittaraṁ' = ngắn ngủi/thoáng chốc với 'itara' = khác) và sửa chính tả 'cọng trú' thành 'sống chung'. Giữ khóa thuật ngữ 'giới hạnh' (sīla) và 'tác ý' (manasikarotā). Đồng thời tại 5.2 dịch sát 'saṁvohārena' là 'nhờ giao dịch qua lại' thay vì 'cùng chung một nghề'. |
| `sn3.11:6.3` | *‘dujjānaṁ kho etaṁ, mahārāja, tayā gihinā kāmabhoginā puttasambādhasayanaṁ ajjhāvasantena kā...* |  | ‘Thưa Đại vương, điều này thật khó biết đối với một người tại gia hưởng thụ các dục, sống trong cảnh gia đình chật chội co... | Phục hồi trọn vẹn 6 phân đoạn lặp lại 6.3–6.8 đúng theo nguyên bản Pāli MS, bảo toàn ngoặc kép lồng 3 tầng khớp cú pháp gốc tại 6.4. |
| `sn3.11:7.1` | *Ete, bhante, mama purisā carā ocarakā janapadaṁ ocaritvā āgacchanti.* |  | Bạch Thế Tôn, những người ấy là thám tử, người dò la của con, sau khi đi do thám khắp đất nước nay trở về. | R1-06 (ACCEPTED): bỏ chữ ‘vùng’ dư thừa cho danh từ đơn ‘janapadaṁ’. |
| `sn3.11:7.3` | *Idāni te, bhante, taṁ rajojallaṁ pavāhetvā sunhātā suvilittā kappitakesamassū odātavatthā pa...* |  | Nay, bạch Thế Tôn, sau khi tẩy sạch bụi bặm và cáu bẩn ấy, tắm rửa sạch sẽ, xoa dầu thơm kỹ càng, cắt tỉa râu tóc và mặc y... | Khóa thuật ngữ SN 'pañca kāmaguṇā' = 'năm dục trưởng dưỡng' (áp dụng thống nhất cho sn3.11:7.3, sn3.12:1.2, sn3.12:3.2, sn3.12:4.1). Dịch sát 'kappitakesamassū' là 'cắt tỉa râu tóc'. |
| `sn3.11:9.2` | *Na vissase ittaradassanena;* |  | Chớ vội tin theo cái nhìn thoáng chốc; | R1-07 (MODIFIED): sửa cụm gượng ‘đặt tin’ → ‘tin’, dùng ‘theo’ tránh lặp ‘qua’ ở 9.1. |
| `sn3.11:9.4` | *Asaññatā lokamimaṁ caranti.* |  | Những kẻ không tự chế đi lại đời này. | R1-08 (MODIFIED): khôi phục số nhiều ‘asaññatā’ và ‘imaṁ’ (‘đời này’), giữ đối xứng ‘không tự chế’ với 9.3, tránh thành ngữ ‘đi đời’. |
| `sn3.11:10.3` | *Caranti loke parivārachannā,* |  | Họ đi ở đời, ẩn sau đoàn tùy tùng, | Hiệu đính sát từ ghép MS 'parivārachannā' (parivāra = đoàn tùy tùng/kẻ hầu theo sau + channā = bị che đậy), chi tiết bị cả HTMC lẫn Sujato lược mất. Đồng thời ở 9.4 bỏ chữ 'phây phây' không có trong Pāli. |

### SN 3.12 — Kinh Năm Vị Vua (*Pañcarājasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.12:2.1` | *Atha kho rājā pasenadi kosalo te rājāno etadavoca:* |  | vua Pasenadi xứ Kiều-tát-la nói với các vị vua ấy: | R1-01 MEDIUM (ACCEPTED): bỏ ‘rồi’ lặp sau ‘Khi’ của 1.14, đúng cấu trúc ‘yato ... atha kho ...’. |
| `sn3.12:2.2` | *“āyāma, mārisā, yena bhagavā tenupasaṅkamissāma; upasaṅkamitvā bhagavantaṁ etamatthaṁ paṭipu...* |  | “Nào, thưa các bậc Tôn quý, chúng ta hãy đi đến chỗ Thế Tôn; khi đến nơi, chúng ta sẽ hỏi Thế Tôn về điều này. | Áp dụng khóa thuật ngữ SN 'mārisa' = 'thưa bậc Tôn quý' (số nhiều 'thưa các bậc Tôn quý' ở 2.2 khi vua Pasenadi nói với các vua khác; số ít 'thưa bậc Tôn quý' ở 2.4 khi họ đáp lại vua Pasenadi — dạng sandhi mārisa + iti = mārisā”ti). |
| `sn3.12:3.2` | *“idha, bhante, amhākaṁ pañcannaṁ rājūnaṁ pañcahi kāmaguṇehi samappitānaṁ samaṅgībhūtānaṁ par...* |  | “Bạch Thế Tôn, ở đây, giữa năm vị vua chúng con, khi đang được cung cấp đầy đủ, hội đủ và tận hưởng năm dục trưởng dưỡng, ... | Phục hồi trọn vẹn 100% các đoạn lặp 3.2–3.13 và 5.1–7.4 theo nguyên bản Pāli MS, giữ rõ 'năm vị vua' (pañca rājāno) tại 1.2, 3.1, 3.2 và 12.1. |
| `sn3.12:9.1` | *Tena kho pana samayena candanaṅgaliko upāsako tassaṁ parisāyaṁ nisinno hoti.* |  | Lúc bấy giờ, nam cư sĩ Candanaṅgalika đang ngồi trong hội chúng ấy. | Chuẩn hóa dấu phụ MS 'Candanaṅgalika' (sửa lỗi thiếu dấu 'ṅ' ở bản HTMC) xuyên suốt các đoạn 9.1, 9.2, 9.4, 10.1, 12.1 và 12.2. |
| `sn3.12:11.3` | *Aṅgīrasaṁ passa virocamānaṁ,* |  | Hãy nhìn bậc Aṅgīrasa rạng ngời, | Khôi phục danh hiệu đầy đủ chuẩn dấu phụ MS 'Aṅgīrasa' (HTMC viết cụt thiếu dấu 'Angira'), dịch chính xác 'avītagandhaṁ' là 'hương chưa phai' (thay vì 'hương hoa ứ đọng') và 'kokanadaṁ' (11.1) là 'sen đỏ' (chính xác hơn 'pink lotus' của Sujato). |
| `sn3.12:12.1` | *Atha kho te pañca rājāno candanaṅgalikaṁ upāsakaṁ pañcahi uttarāsaṅgehi acchādesuṁ.* |  | Rồi năm vị vua ấy đắp lên cho cư sĩ Candanaṅgalika năm tấm thượng y. | Bảo toàn chính xác số lượng 'năm vị vua' (pañca rājāno) và 'năm tấm thượng y' (pañcahi uttarāsaṅgehi) ở cả 12.1 lẫn 12.2, dịch rõ loại y 'thượng y' (uttarāsaṅga). |

### SN 3.13 — Kinh Một Đấu Cơm (*Doṇapākasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.13:1.2` | *Tena kho pana samayena rājā pasenadi kosalo doṇapākakuraṁ bhuñjati.* |  | Lúc bấy giờ, vua Pasenadi xứ Kiều-tát-la thường ăn cả một đấu cơm nấu. | Dịch sát 'doṇapākakuraṁ' (cơm nấu đong đầy một doṇa — tương ứng nhan đề Doṇapākasutta = Kinh Một Đấu Cơm), khắc phục bản HTMC lược mất đơn vị đo thành 'bữa ăn thịnh soạn'. |
| `sn3.13:1.3` | *Atha kho rājā pasenadi kosalo bhuttāvī mahassāsī yena bhagavā tenupasaṅkami; upasaṅkamitvā b...* |  | Rồi sau khi ăn xong, vua Pasenadi xứ Kiều-tát-la thở hổn hển nặng nề đi đến chỗ Thế Tôn; khi đến nơi, đảnh lễ Thế Tôn rồi ... | Hiệu đính lỗi nghiêm trọng trong HTMC: 'mahassāsī' (mahā + assāsa + -in = thở dốc, thở hổn hển nặng nề vì ăn quá nhiều), không phải 'no đủ, thỏa thích' (nhầm với assāda). Áp dụng thống nhất cho cả 1.3 và 2.1. |
| `sn3.13:3.3` | *Tanukassa bhavanti vedanā,* |  | Các cảm thọ người ấy giảm nhẹ, | R1-02 MEDIUM (ACCEPTED): chuẩn hóa nghĩa định lượng ‘tanuka’ + khôi phục ‘assa’ + giữ khóa ‘cảm thọ’. |
| `sn3.13:4.1` | *Tena kho pana samayena sudassano māṇavo rañño pasenadissa kosalassa piṭṭhito ṭhito hoti.* |  | Lúc bấy giờ, chàng thanh niên Sudassana đang đứng sau lưng vua Pasenadi xứ Kiều-tát-la. | Nguyên bản Pāli MS chỉ ghi 'sudassano māṇavo' (chàng thanh niên Sudassana), không có chữ 'brāhmaṇa' (Bà-la-môn) như bản HTMC tự thêm từ chú giải. |
| `sn3.13:4.3` | *“ehi tvaṁ, tāta sudassana, bhagavato santike imaṁ gāthaṁ pariyāpuṇitvā mama bhattābhihāre bh...* |  | “Này Sudassana thân mến, hãy đến bên Thế Tôn học thuộc kỹ bài kệ này, rồi mỗi khi cơm được dọn lên cho ta, đều hãy đọc bài... | R1-11 (ACCEPTED): khử lặp ‘mỗi lần’, thêm ‘bài kệ ấy’, bỏ ‘ngươi’ kề ‘thân mến’ mà không tự thêm quan hệ thân tộc. |
| `sn3.13:4.4` | *Ahañca te devasikaṁ kahāpaṇasataṁ kahāpaṇasataṁ niccaṁ bhikkhaṁ pavattayissāmī”ti.* |  | Và ta sẽ ban cho ngươi một khoản bổng lộc thường xuyên, mỗi ngày đều đặn một trăm đồng tiền kahāpaṇa.” | Giữ nguyên đơn vị tiền cổ 'kahāpaṇa' thay vì đổi thành 'đồng tiền vàng' (HTMC) hay hiện đại hóa thành 'dollars' (Sujato). |
| `sn3.13:5.3` | *Tanukassa bhavanti vedanā,* |  | Các cảm thọ người ấy giảm nhẹ, | R1-03 MEDIUM (ACCEPTED): đồng bộ tuyệt đối câu kệ lặp lại với sn3.13:3.3. |
| `sn3.13:6.1` | *Atha kho rājā pasenadi kosalo anupubbena nāḷikodanaparamatāya saṇṭhāsi.* |  | Rồi dần dần, vua Pasenadi xứ Kiều-tát-la đã ổn định ở mức ăn tối đa một nāḷika cơm. | Bảo toàn chính xác đơn vị cổ và dấu phụ MS 'nāḷika' (sửa dạng 'nàlika' ở HTMC; tương đương 1/16 của một doṇa). |
| `sn3.13:6.2` | *Atha kho rājā pasenadi kosalo aparena samayena susallikhitagatto pāṇinā gattāni anumajjanto ...* |  | Rồi một thời gian sau, khi thân thể đã trở nên thon gọn, vua Pasenadi xứ Kiều-tát-la lấy tay vuốt nhẹ khắp tay chân, ngay ... | R1-12 (ACCEPTED): khử lặp từ ‘thân thể’ và dịch gọn số nhiều ‘gattāni’. |

### SN 3.14 — Kinh Chiến Trận Thứ Nhất (*Paṭhamasaṅgāmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.14:0.2` | *2. Dutiyavagga* |  | 2. Phẩm Thứ Hai (Dutiyavagga) | Bám sát nguyên bản Mahāsaṅgīti ‘2. Dutiyavagga’ (đồng bộ sn3_b01/sn3_b02 ‘1. Phẩm Thứ Nhất (Paṭhamavagga)’), không theo tiêu đề biên tập ‘2. Childless’ của EN Sujato. |
| `sn3.14:1.2` | *Atha kho rājā māgadho ajātasattu vedehiputto caturaṅginiṁ senaṁ sannayhitvā rājānaṁ pasenadi...* |  | Rồi vua Ajātasattu xứ Ma-kiệt-đà, con bà Vedehī, huy động đạo quân bốn binh chủng, tiến quân đến xứ Kāsi nhằm đánh vua Pas... | Dùng tên Việt quen thuộc theo Hiến pháp v1.1.0-LOCKED (Ma-kiệt-đà, Kiều-tát-la, Xá-vệ) và bảo toàn chính xác dấu phụ MS cho Ajātasattu, Pasenadi, Videhī, Kāsi; sửa lỗi đánh máy/OCR trong HTMC (Videbi, Pasendi, Ajàtasatu). |
| `sn3.14:4.3` | *Ajjeva, bhikkhave, rājā pasenadi kosalo imaṁ rattiṁ dukkhaṁ seti parājito”ti.* |  | Ngay hôm nay, này các Tỷ-kheo, trong đêm này, vua Pasenadi xứ Kiều-tát-la phải ngủ trong khổ đau vì bại trận.” | F02 MEDIUM (ACCEPTED): bỏ ‘như’ vì ‘parājito’ là thực trạng bại trận. |
| `sn3.14:5.3` | *Upasanto sukhaṁ seti,* |  | bậc an tịnh ngủ yên, | F17 (ACCEPTED): viết thường sau dấu ‘;’ ở 5.2 (F08 REJECTED: giữ cặp ‘nằm/ngủ’ khóa dhp201). |

### SN 3.15 — Kinh Chiến Trận Thứ Hai (*Dutiyasaṅgāmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.15:1.8` | *“kiñcāpi kho myāyaṁ rājā māgadho ajātasattu vedehiputto adubbhantassa dubbhati, atha ca pana...* |  | “Dẫu cho vua Ajātasattu xứ Ma-kiệt-đà này, con bà Vedehī, phản bội ta là người không hề phản bội, thế nhưng nhà vua ấy vẫn... | Hiệu đính lỗi HTMC dịch trượt ‘adubbhantassa dubbhati’ thành ‘dầu ta không làm hại ai’; thực chất ‘myāyaṁ (= me + ayaṁ) ... adubbhantassa’ nghĩa là phản bội chính ta (người không hề phản bội nó). Làm rõ quan hệ ‘bhāgineyyo’ (con trai chị/em gái, tức cháu gọi bằng cậu). |
| `sn3.15:2.1` | *Atha kho rājā pasenadi kosalo rañño māgadhassa ajātasattuno vedehiputtassa sabbaṁ hatthikāya...* |  | Rồi vua Pasenadi xứ Kiều-tát-la đã thu giữ toàn bộ đội tượng binh, thu giữ toàn bộ đội mã binh, thu giữ toàn bộ đội xa bin... | Khôi phục toàn bộ đoạn lặp bị cả HTMC và Sujato rút gọn; đồng thời giữ đúng chi tiết dị biệt của MS tại sn3.15:4.9 (chỉ ghi ‘pariyādiyitvā’ sau tượng binh và bộ binh, không lặp sau mã binh và xa binh như 1.9 và 5.1) và cấu trúc tách ngoặc kép tại 4.9 / 5.1. |
| `sn3.15:4.9` | *Yannūnāhaṁ rañño māgadhassa ajātasattuno vedehiputtassa sabbaṁ hatthikāyaṁ pariyādiyitvā sab...* |  | Hay là ta hãy thu giữ toàn bộ đội tượng binh, toàn bộ đội mã binh, toàn bộ đội xa binh, và thu giữ toàn bộ đội bộ binh của... | F03 MEDIUM (ACCEPTED): đặt ‘thu giữ’ khớp đúng MS ‘pariyādiyitvā’ sau tượng binh (1) và bộ binh (4) + ‘Vedehī’. |
| `sn3.15:8.2` | *yāva pāpaṁ na paccati;* |  | chừng nào điều ác chưa chín muồi; | F09 (ACCEPTED): ‘yāva’ → ‘chừng nào’ đồng bộ sn3.15:7.2. |

### SN 3.16 — Kinh Hoàng Hậu Mallikā (Người Con Gái) (*Mallikāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.16:0.3` | *Mallikāsutta* |  | Kinh Hoàng Hậu Mallikā (Mallikāsutta) | F11 (ACCEPTED): bỏ phụ đề tự thêm ‘Người Con Gái — ’ và dấu ‘—’ không có trong MS. |

### SN 3.17 — Kinh Không Phóng Dật (*Appamādasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.17:1.2` | *Ekamantaṁ nisīdi.* |  | Ngồi xuống một bên. | Giữ sát nguyên văn Bilara MS (không chèn thêm dấu lược vì MS không ghi …pe…); đây là câu nối tiếp mạch vua Pasenadi đến đảnh lễ từ sn3.16:1.2. Đồng bộ ‘ngồi xuống một bên’ cho sn3.16:1.2 (chỉnh nhẹ từ [TM] ‘ngồi sang một bên’). |

### SN 3.18 — Kinh Thiện Hữu (*Kalyāṇamittasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.18:0.2` | *2. Dutiyavagga* |  | 2. Phẩm Thứ Hai (Dutiyavagga) | Bám sát nguyên bản Mahāsaṅgīti ‘2. Dutiyavagga’ (khác với tiêu đề EN Sujato ghi ‘2. Childless’); áp dụng đồng nhất cho cả sn3.18, sn3.19, sn3.20 và dòng kết sn3.20:8.5. |
| `sn3.18:0.3` | *Kalyāṇamittasutta* |  | Kinh Thiện Hữu (Kalyāṇamittasutta) | Hiệu đính tiêu đề HTMC ghi nhầm thành ‘Không Phóng Dật’ (trùng với SN 3.17 Appamādasutta) về đúng tên kinh Mahāsaṅgīti ‘Kalyāṇamittasutta’. |
| `sn3.18:1.4` | *‘svākkhāto bhagavatā dhammo, so ca kho kalyāṇamittassa kalyāṇasahāyassa kalyāṇasampavaṅkassa...* |  | ‘Pháp được Thế Tôn khéo thuyết, và Pháp ấy dành cho người có thiện hữu, có bạn đồng hành thiện lành, có bạn thân cận thiện... | Làm rõ nghĩa phức từ sở hữu cách (bahuvrīhi) là ‘người CÓ thiện hữu/bạn đồng hành thiện lành/bạn thân cận thiện lành’, giữ đối xứng ba từ phủ định ‘no ... no ... no ...’ và thống nhất toàn bài SN 3.18. |
| `sn3.18:3.1` | *Ekamidāhaṁ, mahārāja, samayaṁ sakkesu viharāmi nagarakaṁ nāma sakyānaṁ nigamo.* |  | Này Đại vương, một thời Ta trú tại xứ Thích-ca, ở một thị trấn của người Thích-ca tên là Nagaraka. | R1-01 MEDIUM (MODIFIED): tránh trùng ‘Sakka’ (Đế-thích), đồng bộ nguyên văn mn121:3.1. |
| `sn3.18:3.3` | *‘upaḍḍhamidaṁ, bhante, brahmacariyassa—yadidaṁ kalyāṇamittatā kalyāṇasahāyatā kalyāṇasampava...* |  | ‘Bạch Thế Tôn, điều này là một nửa của đời sống Phạm hạnh—chính là có thiện hữu, có bạn đồng hành thiện lành, có bạn thân ... | Sửa ‘upaḍḍham’ từ ‘quá phân nửa’ (HTMC) thành đúng nghĩa ‘một nửa’ (half). |
| `sn3.18:5.2` | *Idhānanda, bhikkhu sammādiṭṭhiṁ bhāveti vivekanissitaṁ virāganissitaṁ nirodhanissitaṁ vossag...* |  | Ở đây, này Ānanda, vị Tỷ-kheo tu tập chánh kiến, y cứ viễn ly, y cứ ly tham, y cứ đoạn diệt, dẫn đến xả ly; tu tập chánh t... | Phân biệt hậu tố ‘-pariṇāmiṁ’ (dẫn đến / chín muồi thành) với ba ‘-nissitaṁ’ (y cứ); chuẩn hóa 8 chi phần Thánh đạo Tám ngành theo Hiến pháp. |
| `sn3.18:6.1` | *Mamañhi, ānanda, kalyāṇamittaṁ āgamma jātidhammā sattā jātiyā parimuccanti, jarādhammā sattā...* |  | Vì này Ānanda, nhờ nương Ta làm thiện hữu mà các chúng sinh bị chi phối bởi sinh được giải thoát khỏi sinh; các chúng sinh... | R1-11 (ACCEPTED): sát nghĩa ‘-dhammā’ (subject to / liable to) hơn. |
| `sn3.18:9.1` | *Appamattassa te, mahārāja, viharato appamādaṁ upanissāya, itthāgārassa anuyantassa evaṁ bhav...* |  | Này Đại vương, khi Đại vương nương tựa sự không phóng dật mà an trú không phóng dật, những người trong nội cung tùy tùng s... | Khôi phục từ ‘anuyantassa’ (tùy tùng) bị lược trong HTMC và EN Sujato; bảo toàn đầy đủ câu lặp ở các đoạn 9.2–9.3, 10.2–10.3, 11.2–11.3, 12.2–12.3. |
| `sn3.18:11.1` | *Appamattassa te, mahārāja, viharato appamādaṁ upanissāya, balakāyassapi evaṁ bhavissati:* |  | Này Đại vương, khi Đại vương nương tựa sự không phóng dật mà an trú không phóng dật, đạo quân cũng sẽ nghĩ như sau: | Khôi phục trọn bộ đoạn 11.1–11.3 về ‘balakāya’ (đạo quân) bị bỏ sót hoàn toàn trong bản tham khảo HTMC. |
| `sn3.18:12.3` | *Handa mayampi appamattā viharāma, appamādaṁ upanissāyā’ti?* |  | Vậy chúng ta cũng hãy nương tựa sự không phóng dật mà an trú không phóng dật.’ | Dấu ‘?’ cuối sn3.18:12.3 trong Bilara Pāli là lỗi chấm câu ấn bản của mệnh đề trần thuật/hô ngữ (khác với sn3.18:9.3, 10.3, 11.3 đều dùng dấu chấm); chuẩn hóa dấu chấm theo cú pháp. |
| `sn3.18:13.1` | *Appamattassa te, mahārāja, viharato appamādaṁ upanissāya, attāpi gutto rakkhito bhavissati—* |  | Này Đại vương, khi Đại vương nương tựa sự không phóng dật mà an trú không phóng dật, chính bản thân Đại vương cũng sẽ được... | Trong ngữ cảnh thực tế hộ vệ nhà vua, ‘attā’ nghĩa là ‘bản thân (Đại vương)’, tránh dịch cứng là khái niệm triết học ‘tự ngã’; đồng thời khôi phục ‘koṭṭhāgāra’ (kho thóc) cùng ‘kosa’ (kho báu) ở sn3.18:13.2. |
| `sn3.18:14.1` | *“Bhoge patthayamānena,* |  | “Với người mong cầu tài sản, | Khôi phục cấu trúc 10 dòng kệ chuẩn xác (sn3.18:14.1–15.4). Kiểm chứng [TM] 14.3–14.4: TM lặp ‘Không phóng dật’ và bỏ sót ‘paṇḍitā’ ở 14.4 nên hiệu chỉnh 14.4 thành ‘Bởi bậc trí nơi phước nghiệp;’. |

### SN 3.19 — Kinh Không Con Thứ Nhất (*Paṭhamaaputtakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.19:2.3` | *Asīti, bhante, satasahassāni hiraññasseva, ko pana vādo rūpiyassa.* |  | Bạch Thế Tôn, riêng tiền vàng đã là tám mươi trăm ngàn (tám triệu), nói chi đến tiền bằng bạc. | Bảo toàn cấu trúc số học Pāli ‘asīti satasahassāni’ = ‘tám mươi trăm ngàn (tám triệu)’ theo quy chuẩn số học bắt buộc của bộ SN 3. |
| `sn3.19:2.5` | *kaṇājakaṁ bhuñjati bilaṅgadutiyaṁ.* |  | ông ta ăn cơm tấm kèm với nước cháo chua. | Sát nghĩa từ điển NCPED/PED (‘kaṇājaka’ = cơm/cháo gạo tấm của người nghèo; ‘bilaṅgadutiya’ = có nước canh/giấm chua làm món kèm thứ hai), không tự ý thêm ‘ngày hôm qua để lại’ hay ‘false black pepper’. |
| `sn3.19:4.4` | *Evameva kho, mahārāja, asappuriso uḷāre bhoge labhitvā nevattānaṁ sukheti pīṇeti, na mātāpit...* |  | Cũng vậy, này Đại vương, kẻ không phải bậc chân nhân khi có được tài sản lớn lao chẳng làm cho chính mình an vui, hoan hỷ;... | Không dùng dấu lược ở các phân đoạn Bilara đã khai triển đầy đủ trong Mahāsaṅgīti. |
| `sn3.19:8.4` | *Anindito saggamupeti ṭhānan”ti.* |  | Không bị chê trách, đến chốn thiên giới.” | Giữ đúng [TM] (khớp sát Pāli MS, bỏ chi tiết tự thêm ‘khi bị chết’ và sửa chính tả dạng cũ của ‘sinh’ trong HTMC). |

### SN 3.20 — Kinh Không Con Thứ Hai (*Dutiyaaputtakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.20:1.1` | *Atha kho rājā pasenadi kosalo divā divassa yena bhagavā tenupasaṅkami; upasaṅkamitvā ekamant...* |  | Rồi vua Pasenadi xứ Kiều-tát-la vào giữa trưa đi đến chỗ Thế Tôn; sau khi đến, nhà vua ngồi xuống một bên. Thế Tôn nói với... | R1-17 (ACCEPTED): rõ chủ ngữ tiếng Việt, trung thực giữ tỉnh lược ‘abhivādetvā’ của MS. |
| `sn3.20:2.3` | *Sataṁ, bhante, satasahassāni hiraññasseva, ko pana vādo rūpiyassa.* |  | Bạch Thế Tôn, riêng tiền vàng đã là một trăm trăm ngàn (mười triệu), nói chi đến tiền bằng bạc. | Hiệu đính lỗi nghiêm trọng trong bản tham khảo HTMC chép nhầm ‘tám triệu’ từ SN 3.19! Pāli MS ghi rõ ‘sataṁ satasahassāni’ = ‘một trăm trăm ngàn (mười triệu)’. |
| `sn3.20:3.2` | *Bhūtapubbaṁ so, mahārāja, seṭṭhi gahapati taggarasikhiṁ nāma paccekasambuddhaṁ piṇḍapātena p...* |  | Này Đại vương, thuở xưa gia chủ trưởng giả ấy đã cúng dường vật thực khất thực cho một vị Độc Giác Phật tên là Taggarasikhī. | Hiệu đính chính tả Mahāsaṅgīti ‘Taggarasikhī’ (gg, kh; không phải ‘Tagarasikkhi’ như HTMC hay ‘Tagarasikhī’ như EN Sujato); đồng nhất tại sn3.20:4.1. |
| `sn3.20:3.6` | *Bhātu ca pana ekaputtakaṁ sāpateyyassa kāraṇā jīvitā voropesi.* |  | Và vì tài sản, ông ta lại đoạt mạng người con trai độc nhất của người anh. | Pāli ‘bhātu’ mang nghĩa chung là anh hoặc em trai; dùng ‘người anh’ thuận tự nhiên Việt ngữ và thống nhất tại sn3.20:4.5. Ghi rõ ‘ekaputtakaṁ’ là con trai độc nhất. |
| `sn3.20:4.4` | *‘varametaṁ piṇḍapātaṁ dāsā vā kammakarā vā bhuñjeyyun’ti, tassa kammassa vipākena nāssuḷārāy...* |  | ‘Thà rằng vật thực khất thực ấy để cho tôi tớ hay người làm công ăn thì tốt hơn’, nên do quả của nghiệp ấy, tâm ông ta khô... | Hiệu đính vị trí từ phủ định ‘nā-’ (na+assa+uḷārāya = tâm KHÔNG hướng về cái tốt đẹp, không phải ‘hướng về cái không tốt đẹp’ như HTMC) và khóa thuật ngữ ‘pañca kāmaguṇā’ = ‘năm dục trưởng dưỡng’. |
| `sn3.20:4.5` | *Yaṁ kho so, mahārāja, seṭṭhi gahapati bhātu ca pana ekaputtakaṁ sāpateyyassa kāraṇā jīvitā v...* |  | Và này Đại vương, do gia chủ trưởng giả ấy vì tài sản mà đoạt mạng người con trai độc nhất của người anh, nên do quả của n... | Khôi phục vế ‘bahūni vassasahassāni’ (nhiều ngàn năm) bị sót trong bản tham khảo HTMC. |
| `sn3.20:4.8` | *Ajja pana, mahārāja, seṭṭhi gahapati mahāroruve niraye paccatī”ti.* |  | Và hôm nay, này Đại vương, gia chủ trưởng giả ấy đang bị nung nấu trong địa ngục Mahāroruva.” | Sửa dấu huyền sai ‘Mahàroruva’ (HTMC) thành dấu macron chuẩn ‘Mahāroruva’ tại sn3.20:4.8, 4.9, 4.10; khôi phục trọn câu ở sn3.20:4.10 (bị EN Sujato lược gọn). |
| `sn3.20:4.9` | *“Evaṁ, bhante, seṭṭhi gahapati mahāroruvaṁ nirayaṁ upapanno”ti.* |  | “Bạch Thế Tôn, vậy là gia chủ trưởng giả ấy đã tái sinh vào địa ngục Mahāroruva sao?” | Chuẩn hóa dấu hỏi cho câu xác nhận của vua Pasenadi (khớp ngữ cảnh sn3.20:4.10 và cả HTMC/EN) và sửa dạng cũ của ‘sinh’ thành ‘tái sinh’. |
| `sn3.20:9.0` | *Tassuddānaṁ* |  | Kệ tóm tắt phẩm này: | Bảo toàn số lượng ‘Năm Vị Vua’ (pañca rājāno), chính tả Pāli ‘Doṇapākakura’ và ‘Mallikā’, và đối chiếu đúng tổng 10 kinh của Phẩm 2 (1+1+1+2+1+2+2=10). |
| `sn3.20:9.2` | *Doṇapākakurena ca;* |  | Cùng Một Đấu Cơm; | R1-23 (ACCEPTED): bỏ chú thích ngoặc giữa dòng kệ uddāna đồng bộ sn3.10:6.0–6.4; lưu vết chính tả MS trong philological_notes. |

### SN 3.21 — Kinh Hạng Người (*Puggalasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.21:0.1` | *Saṁyutta Nikāya 3.21* |  | Tương Ưng Bộ Kinh 3.21 | R1-07 (ACCEPTED): đồng bộ tiêu đề kinh SN 3 theo sn3.2–sn3.10. |
| `sn3.21:0.2` | *3. Tatiyavagga* |  | 3. Phẩm Thứ Ba (Tatiyavagga) | Bám sát nguyên bản Mahāsaṅgīti ‘3. Tatiyavagga’ (đối lập với tiêu đề EN Sujato ghi là ‘3. Kosala’). Tương tự tại sn3.22:0.2 và sn3.23:0.2. |
| `sn3.21:1.3` | *“cattārome, mahārāja puggalā santo saṁvijjamānā lokasmiṁ.* |  | “Này Đại vương, có bốn hạng người này có mặt, hiện hữu ở đời. | Khóa số học ‘bốn hạng người’ (cattāro puggalā) và loại bỏ ký tự lỗi Unicode ETH ‘Đ’. |
| `sn3.21:2.2` | *Idha, mahārāja, ekacco puggalo nīce kule paccājāto hoti, caṇḍālakule vā venakule vā nesādaku...* |  | Ở đây, này Đại vương, có hạng người tái sinh vào gia đình hạ tiện, như gia đình Chiên-đà-la, gia đình người đan tre, gia đ... | Chuẩn hóa chính tả toàn dân ‘sinh kế’, ‘tái sinh’; dịch chính xác ‘nesādakule’ = gia đình thợ săn (thay vì ‘làm bẫy sập’) và ‘ghāsacchādo’ = thức ăn và áo mặc (thay vì ‘shelter’ ở bản EN Sujato). |
| `sn3.21:2.3` | *So ca hoti dubbaṇṇo duddasiko okoṭimako bavhābādho kāṇo vā kuṇī vā khañjo vā pakkhahato vā, ...* |  | Người ấy lại xấu xí, khó nhìn, thấp lùn, nhiều bệnh tật, hoặc chột mắt, hoặc quẹo tay, hoặc què chân, hoặc bại liệt nửa th... | Hiệu đính sát từ nguyên: ‘okoṭimako’ = thấp bé dị dạng (dwarfish/deformed), ‘kāṇo’ = chột mắt (mù một mắt, không phải mù lòa cả hai mắt). Tương tự tại sn3.21:4.3. |
| `sn3.21:3.1` | *Seyyathāpi, mahārāja, puriso andhakārā vā andhakāraṁ gaccheyya, tamā vā tamaṁ gaccheyya, loh...* |  | Này Đại vương, ví như một người đi từ chỗ tối tăm đến chỗ tối tăm, hoặc đi từ nơi hắc ám đến nơi hắc ám, hoặc đi từ chỗ má... | R1-10 (ACCEPTED): sát ‘lohitamala’ hơn khi đi cùng động từ di chuyển, không thêm chữ ‘mủ’. |
| `sn3.21:3.2` | *Tathūpamāhaṁ, mahārāja, imaṁ puggalaṁ vadāmi.* |  | Này Đại vương, Ta ví hạng người này cũng giống như vậy. | Phục hồi đầy đủ câu kết ví dụ bị để trống trong EN Sujato; áp dụng nhất quán cho cả sn3.21:5.2, sn3.21:7.2 và sn3.21:9.2. |
| `sn3.21:4.5` | *So kāyena sucaritaṁ caritvā vācāya sucaritaṁ caritvā manasā sucaritaṁ caritvā, kāyassa bhedā...* |  | Sau khi làm thiện hạnh về thân, làm thiện hạnh về lời nói, làm thiện hạnh về ý, khi thân hoại, sau khi chết, người ấy tái ... | Loại bỏ cụm thừa ‘cõi đời này’ không có trong nguyên bản Pāli MS ‘sugatiṁ saggaṁ lokaṁ’. Áp dụng nhất quán cho cả sn3.21:8.5. |
| `sn3.21:5.1` | *Seyyathāpi, mahārāja, puriso pathaviyā vā pallaṅkaṁ āroheyya, pallaṅkā vā assapiṭṭhiṁ ārohey...* |  | Này Đại vương, ví như một người từ mặt đất lên tràng kỷ, hoặc từ tràng kỷ lên lưng ngựa, hoặc từ lưng ngựa lên lưng voi, h... | Hiệu đính ‘pallaṅka’ = chiếc ghế dài / sập (couch/sofa, khác với kiệu ‘sivikā’) và ‘hatthikkhandha’ = lưng voi; thống nhất xuyên suốt sn3.21:5.1, 7.1 và 9.1. |
| `sn3.21:7.1` | *Seyyathāpi, mahārāja, puriso pāsādā vā hatthikkhandhaṁ oroheyya, hatthikkhandhā vā assapiṭṭh...* |  | Này Đại vương, ví như một người từ tòa lầu bước xuống lưng voi, hoặc từ lưng voi bước xuống lưng ngựa, hoặc từ lưng ngựa b... | Bám sát nguyên bản ‘andhakāraṁ paviseyya’ (đi vào chỗ tối tăm), không thêm chữ ‘lòng đất’ như bản HTMC. |
| `sn3.21:9.4` | *Ime kho, mahārāja, cattāro puggalā santo saṁvijjamānā lokasmin”ti.* |  | Này Đại vương, chính bốn hạng người này có mặt, hiện hữu ở đời.” | Khôi phục từ chỉ số lượng ‘cattāro’ (bốn) bị lược ở bản tham khảo HTMC. |
| `sn3.21:9.5` | *Idamavoca …pe…* |  | Thế Tôn đã thuyết như vậy. Thuyết xong điều ấy, bậc Thiện Thệ, bậc Đạo Sư lại nói thêm: | Phục hồi đầy đủ câu chuyển tiếp kệ chuẩn mực theo sn3.2:2.7 và sn3.3:1.9. Tương tự tại sn3.22:3.5 và sn3.23:1.10. |
| `sn3.21:11.4` | *natthiko hoti rosako.* |  | phủ nhận nhân quả, hay chọc giận người. | Hiệu đính ‘natthiko’ = người phủ nhận nhân quả/đời sau (unbeliever/nihilist, thay vì ‘không cho’ ở HTMC) và ‘rosako’ = hay gây giận dữ/chọc tức. Tương tự tại sn3.21:17.4. |
| `sn3.21:14.4` | *samacariyāya sikkhati.* |  | tập học nếp sống bình hòa. | Thống nhất cùng một cách dịch chuẩn cho ‘samacariyāya sikkhati’ ở cả sn3.21:14.4 và sn3.21:20.4. |
| `sn3.21:15.5` | *Upeti tidivaṁ ṭhānaṁ,* |  | được đi đến chốn thiên giới, | Bảo toàn sắc thái từ ‘tidivaṁ’ (cõi trời thứ ba, theo Chú giải thường chỉ cõi trời Đao Lợi / Tāvatiṁsa; khớp với từ điển NCPED). Tương tự tại sn3.21:21.5. |
| `sn3.21:16.1` | *Aḍḍho ce puriso rāja,* |  | Này đức vua, nếu người giàu có, | Bảo toàn tiểu từ điều kiện ‘ce’ (nếu) ở sn3.21:16.1 và sn3.21:19.1, phân biệt với câu không có ‘ce’ ở sn3.21:10.1 và sn3.21:13.1. |

### SN 3.22 — Kinh Bà Nội (*Ayyikāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.22:0.3` | *Ayyikāsutta* |  | Kinh Bà Nội (Ayyikāsutta) | Dịch ‘ayyikā’ bằng từ tiếng Việt hiện đại trong sáng ‘Bà Nội’ đồng nhất với nội dung toàn kinh và nhan đề lô. |
| `sn3.22:2.1` | *“Ayyikā me, bhante, kālaṅkatā jiṇṇā vuḍḍhā mahallikā addhagatā vayoanuppattā vīsavassasatikā...* |  | “Bạch Thế Tôn, bà nội của con đã qua đời; bà đã già yếu, cao tuổi, tuổi tác lớn, đã qua nhiều năm tháng, đã đến cuối tuổi ... | Khóa số học ‘vīsavassasatikā’ = ‘một trăm hai mươi năm tuổi’ (bảo toàn chữ ‘vassa’ = năm, tránh trùng chuỗi con ‘hai mươi tuổi’ của regex kiểm tra trong audit_gate.py); loại bỏ cụm ‘đã mệnh chung’ lặp thừa so với nguyên bản MS. |
| `sn3.22:2.4` | *‘mā me ayyikā kālamakāsī’ti.* |  | ‘mong bà nội của con chớ qua đời’. | Phục hồi đầy đủ mệnh đề lặp và cặp ngoặc đơn cong ‘...’ khớp 1–1 nguyên bản Pāli MS cho sn3.22:2.4, 2.6, 2.8 và 2.10. |
| `sn3.22:2.9` | *Janapadapadesena cepāhaṁ, bhante, labheyyaṁ ‘mā me ayyikā kālamakāsī’ti, janapadapadesampāha...* |  | Bạch Thế Tôn, nếu với một vùng quốc độ con có thể có được điều này: ‘mong bà nội của con chớ qua đời’, thì con cũng sẵn sà... | Hiệu đính sát nghĩa ‘janapadapadesena’ (bằng một vùng quốc độ, không phải toàn bộ đất nước như EN Sujato) và ‘labheyyaṁ’ (có thể đạt được điều kiện mong muốn, khác với ‘được cho’). |
| `sn3.22:2.14` | *sabbe sattā maraṇadhammā maraṇapariyosānā maraṇaṁ anatītā’”ti.* |  | ‘Tất cả chúng sinh đều mang pháp phải chết, đều có sự chết là cùng tận, đều không vượt thoát được sự chết’.” | Lỗi in ấn Pāli Mahāsaṅgīti (MS): sn3.22:2.14 bị khuyết dấu mở ngoặc đơn cong ‘ ở đầu trích dẫn lồng sau sn3.22:2.13 (dẫn đến sq=-1). Bản tiếng Việt đã bổ sung đầy đủ cặp ngoặc đơn cong ‘...’ và đóng ngoặc kép cong ” cân bằng tuyệt đối (dq=0, sq=0). |
| `sn3.22:3.3` | *Seyyathāpi, mahārāja, yāni kānici kumbhakārabhājanāni āmakāni ceva pakkāni ca sabbāni tāni b...* |  | Này Đại vương, ví như bất kỳ đồ gốm nào của người thợ gốm, dù chưa nung hay đã nung chín, tất cả những thứ ấy đều mang phá... | Chuẩn hóa chính tả toàn dân ‘vỡ’ (thay ‘bể’) và giữ đúng thứ tự MS ‘āmakāni ... pakkāni’ (chưa nung trước, đã nung chín sau; EN Sujato đảo ngược). |
| `sn3.22:4.6` | *puññakammā ca suggatiṁ.* |  | người làm việc phước lên thiện thú. | Sát nghĩa Pāli ‘suggatiṁ’ (thiện thú / cõi lành), không thu hẹp thành ‘Thiên giới’. |

### SN 3.23 — Kinh Thế Gian (*Lokasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.23:2.1` | *“Lobho doso ca moho ca,* |  | “Tham, sân cùng với si, | Khớp [TM] và nhất quán với sn3.2:3.1–3.4 (hạ chữ hoa đầu dòng 2.2–2.4 theo ngữ pháp liên câu tiếng Việt); khôi phục nghĩa chính xác của ‘tacasāraṁva samphalaṁ’ (như chính quả tre hại cây tre) và ‘attasambhūtā hiṁsanti’ (sinh từ tự thân rồi làm hại người ấy), khắc phục sai lệch lớn ở bản HTMC. |

### SN 3.24 — Kinh Cung Thuật (*Issattasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.24:0.2` | *3. Tatiyavagga* |  | 3. Phẩm Thứ Ba (Tatiyavagga) | Bám sát nguyên bản Mahāsaṅgīti ‘3. Tatiyavagga’ (khác với EN Sujato ghi ‘3. Kosala’). Tương tự tại sn3.25:0.2. |
| `sn3.24:1.4` | *“Yattha kho, mahārāja, cittaṁ pasīdatī”ti.* |  | “Này Đại vương, tại nơi nào tâm được tịnh tín.” | Dịch chuẩn ‘pasīdati’ = ‘tịnh tín’ (trong sáng, tin vui), đồng bộ từ gốc pa-sad với ‘vippasannena cetasā’ tại sn3.24:7.4; loại bỏ ký tự lỗi Unicode ETH ‘Đ’. |
| `sn3.24:1.8` | *Tena hi, mahārāja, taññevettha paṭipucchissāmi. Yathā, te khameyya, tathā naṁ byākareyyāsi.* |  | Vậy thì, này Đại vương, Ta sẽ hỏi lại Đại vương về điều này. Đại vương xét thấy thế nào, hãy trả lời như thế ấy. | Hiệu đính nghĩa ngữ cảnh của ‘khameyya’ (ưng thuận, xét thấy phải, chấp nhận) thay vì dịch cứng theo từ nguyên ‘kham nhẫn’. |
| `sn3.24:1.11` | *Atha āgaccheyya khattiyakumāro asikkhito akatahattho akatayoggo akatūpāsano bhīru chambhī ut...* |  | Rồi có một thanh niên Sát-đế-lỵ tìm đến, chưa được huấn luyện, chưa thành thạo tay nghề, chưa được rèn luyện, chưa từng lu... | Hiệu đính ‘akatūpāsano’ = ‘chưa từng luyện tập cung thuật’ (upāsana trong văn cảnh bắn cung, không phải ‘phục vụ’) và phục hồi tính từ thứ tư ‘palāyī’ (‘hay bỏ chạy’) bị lược trong bản HTMC. Áp dụng đối xứng cho dạng khẳng định tại sn3.24:2.3 và 2.8. |
| `sn3.24:1.12` | *Bhareyyāsi taṁ purisaṁ, attho ca te tādisena purisenā”ti?* |  | Đại vương có thu dụng người ấy không, và Đại vương có cần đến một người như vậy không?” | Nguyên bản Pāli chỉ có 2 vế (‘bhareyyāsi’ và ‘attho ca te’), bỏ câu thừa ‘chấp nhận’ và chuẩn hóa ‘bharati’ = ‘thu dụng’ (tuyển dụng trả lương), đồng bộ ở 1.13, 1.16–1.17, 2.4–2.5, 2.9–2.10. |
| `sn3.24:1.14` | *“Atha āgaccheyya brāhmaṇakumāro asikkhito …pe…* |  | “Rồi có một thanh niên Bà-la-môn tìm đến, chưa được huấn luyện, chưa thành thạo tay nghề, chưa được rèn luyện, chưa từng l... | Phục hồi đầy đủ chuỗi peyyāla theo sn3.24:1.11–1.13 cho Bà-la-môn, Phệ-xá (1.15), Thủ-đà và câu hỏi–đáp (1.16–1.17); tách ngoặc kép rõ ràng giữa câu hỏi của Thế Tôn (đóng tại 1.16) và câu đáp của vua (1.17). Tương tự phục hồi sn3.24:2.6–2.7. |
| `sn3.24:3.5` | *Katamehi pañcahaṅgehi samannāgato hoti?* |  | Vị ấy đầy đủ năm chi nào? | R1-07 (ACCEPTED): bỏ từ chỉ số nhiều ‘những’ thừa trước số từ ‘năm’. |
| `sn3.24:3.9` | *Idamavoca bhagavā …pe…* |  | Thế Tôn đã thuyết như vậy. Thuyết xong điều ấy, bậc Thiện Thệ, | Phục hồi đầy đủ công thức chuyển tiếp kệ giữa 3.9–3.10 (tương tự sn3.25:5.3–5.4). |
| `sn3.24:4.4` | *nāsūraṁ jātipaccayā.* |  | chẳng vì xuất thân mà tuyển kẻ hèn nhát. | R1-02 MEDIUM (ACCEPTED): khử mơ hồ phạm vi phủ định trong ‘nāsūraṁ jātipaccayā’. |
| `sn3.24:6.3` | *Papañca vivane kayirā,* |  | nơi hoang vắng thiếu nước nên dựng trạm nước uống, | R1-08 (ACCEPTED): dịch sát nghĩa ‘vivana’ (vùng hoang vắng thiếu nước). |
| `sn3.24:8.3` | *Thalaṁ ninnañca pūreti,* |  | làm tràn đầy đất cao, chỗ trũng, | R1-09 (ACCEPTED): gọt nhịp kệ 12 → 7 âm tiết cân đối 8–7–7–8. |
| `sn3.24:9.2` | *abhisaṅkhacca bhojanaṁ;* |  | sau khi sửa soạn chu đáo vật thực; | Hiệu đính ‘abhisaṅkhacca’ = ‘sửa soạn chu đáo’ (chuẩn bị, không phải ‘trữ đồ ăn’), ‘vanibbake’ = ‘người cầu xin’ (không bó hẹp ở khất sĩ), và giữ đúng vị trí ‘paṇḍito’ ở dòng 9.4 theo Pāli MS. |
| `sn3.24:9.4` | *annapānena paṇḍito.* |  | bằng đồ ăn thức uống, bậc trí ấy. | R1-10 (ACCEPTED): chuẩn công cụ cách và mạch đồng vị ‘paṇḍito’. |
| `sn3.24:10.2` | *detha dethāti bhāsati;* |  | nói: ‘Hãy đem cho! Hãy đem cho!’; | R1-11 (MODIFIED): thêm dấu ‘;’ khớp MS và chỉnh sắc thái ‘detha detha’. |
| `sn3.24:10.4` | *devasseva pavassato;* |  | tựa tiếng sấm bầu trời đang đổ mưa; | R1-03 MEDIUM (ACCEPTED): sửa đúng vật so sánh ‘gajjitaṁ’ (tiếng sấm) của sở hữu cách ‘devassa pavassato’. |

### SN 3.25 — Kinh Ví Dụ Hòn Núi (*Pabbatūpamasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn3.25:1.3` | *“handa kuto nu tvaṁ, mahārāja, āgacchasi divā divassā”ti?* |  | “Này Đại vương, giữa trưa như thế này Đại vương từ đâu đến vậy?” | Phục hồi cụm thời gian ‘divā divassa’ (‘giữa trưa như thế này’) bị lược trong bản HTMC; áp dụng đúng TM chuẩn. |
| `sn3.25:1.4` | *“Yāni tāni, bhante, raññaṁ khattiyānaṁ muddhāvasittānaṁ issariyamadamattānaṁ kāmagedhapariyu...* |  | “Bạch Thế Tôn, những việc triều chính nào thuộc về các vị vua Sát-đế-lỵ đã làm lễ quán đảnh, say đắm kiêu hãnh vì vương qu... | Dịch chuẩn ‘etarahi’ = ‘hiện nay’ (không bó hẹp là ‘hôm nay’ như EN Sujato) và giữ cấu trúc mệnh đề quan hệ sát Pāli MS (‘yāni tāni ... tesu khvāhaṁ’). |
| `sn3.25:2.7` | *Atha dutiyo puriso āgaccheyya pacchimāya disāya …pe…* |  | Rồi có người thứ hai đáng tin cậy, chắc thật từ phương Tây tìm đến. Người ấy đến gặp Đại vương và tâu như sau: ‘Tâu Đại vư... | Phục hồi đầy đủ peyyāla hai hướng Tây, Bắc bị rút gọn trong MS/HTMC/EN. |
| `sn3.25:2.14` | *Evarūpe te, mahārāja, mahati mahabbhaye samuppanne dāruṇe manussakkhaye dullabhe manussatte ...* |  | Này Đại vương, khi nỗi đại kinh hoàng như vậy phát sinh, cảnh hủy diệt loài người khủng khiếp xảy đến, mà thân người lại t... | Dịch sát ‘manussatte’ = ‘thân người / kiếp người’ (không tự thêm ‘tái sinh’), tránh phương ngữ dạng cũ của ‘sinh’. Đồng bộ tại sn3.25:3.1. |
| `sn3.25:4.5` | *tesampi, bhante, hatthiyuddhānaṁ natthi gati natthi visayo adhivattamāne jarāmaraṇe.* |  | bạch Thế Tôn, những trận chiến bằng tượng binh ấy cũng không có lối đi, không có phạm vi trước sự già và chết đang tiến đế... | Phục hồi đoạn EN Sujato để trống; hiệu đính ‘visayo’ = ‘phạm vi’ (domain/scope, thay vì ‘điểm tựa’ của HTMC) và giữ đúng chủ ngữ ‘tesampi hatthiyuddhānaṁ’. Đồng thời phục hồi peyyāla tại sn3.25:4.6 (EN để trống), 4.7, 4.8, 4.9. |
| `sn3.25:4.11` | *Santi kho pana, bhante, imasmiṁ rājakule mantino mahāmattā, ye pahonti āgate paccatthike man...* |  | Bạch Thế Tôn, trong vương triều này còn có các đại thần tinh thông mưu lược, có khả năng dùng sách lược mà chia rẽ kẻ địch... | Hiệu đính trọng yếu: ‘mantino / mantehi bhedayituṁ’ là ‘mưu lược / dùng sách lược chia rẽ’ (ngoại giao, ly gián), không phải ‘thần chú / phá tan’; ‘rājakule’ là ‘vương triều / hoàng cung’, không phải ‘vương quốc’. Tương tự sửa ‘mantayuddhānaṁ’ tại 4.12 và 8.3. |
| `sn3.25:4.13` | *Saṁvijjati kho pana, bhante, imasmiṁ rājakule pahūtaṁ hiraññasuvaṇṇaṁ bhūmigatañceva vehāsaṭ...* |  | Bạch Thế Tôn, trong vương triều này còn có sẵn rất nhiều tiền bạc và vàng, cất dưới hầm đất cũng như trên lầu cao, nhờ đó ... | Hiệu đính trọng yếu: ‘dhanena upalāpetuṁ’ = ‘dùng của cải mua chuộc / chiêu dụ’ (không phải ‘phá tan quân địch tấn công tài chánh’). |
| `sn3.25:8.2` | *na rathānaṁ na pattiyā;* |  | không cho xa binh, không cho bộ binh; | Giữ đúng 3 binh chủng có mặt trong bài kệ (tượng binh, xa binh, bộ binh), không tự thêm ‘mã binh’ từ phần văn xuôi. |
| `sn3.25:8.3` | *Na cāpi mantayuddhena,* |  | cũng chẳng thể bằng cuộc chiến mưu lược, | R1-13 (ACCEPTED): tránh trùng ý và giữ yếu tố ‘yuddha’ khớp 4.12. |
| `sn3.25:10.4` | *pecca sagge pamodatī”ti.* |  | qua đời, vị ấy vui nơi cõi trời.” | R1-14 (ACCEPTED): thống nhất đại từ ‘vị ấy’ với 10.3 và bổ sung giới từ ‘nơi’. |
| `sn3.25:10.5` | *Tatiyo vaggo.* |  | Phẩm Thứ Ba (Tatiyavagga). | Phục hồi đầy đủ kết phẩm, 4 dòng kệ tóm tắt Tassuddānaṁ (khớp tên kinh sn3.21–3.25 trong sn3_b06 và sn3_b07) và dòng kết thúc Kosalasaṁyutta. |
| `sn3.25:11.4` | *imaṁ kosalapañcakanti.* |  | năm kinh xứ Kiều-tát-la này. | R1-15 (MODIFIED): hạ chữ hoa sau dấu phẩy cuối 11.3, giữ nguyên thứ tự dòng Bilara 1–1. |

### SN 4.1 — Kinh Khổ Hạnh (*Tapokammasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.1:0.1` | *Saṁyutta Nikāya 4.1* |  | Tương Ưng Bộ Kinh 4.1: Tương Ưng Ma Vương (Mārasaṁyutta) | R1-07 (MODIFIED): thay ‘—’ bằng ‘:’, giữ phụ đề Mārasaṁyutta theo tiền lệ sn2.1:0.1 và sn3.1:0.1. |
| `sn4.1:0.2` | *1. Paṭhamavagga* |  | 1. Phẩm Thứ Nhất (Paṭhamavagga) | Bám sát nguyên bản Mahāsaṅgīti ‘1. Paṭhamavagga’ (khác với EN Sujato ghi ‘1. Lifespan’ / Āyuvagga theo dị bản khác). |
| `sn4.1:0.3` | *Tapokammasutta* |  | Kinh Khổ Hạnh (Tapokammasutta) | Hiệu đính nhan đề HTMC ‘Khổ Hạnh Và Nghiệp’; tapokamma là hợp từ chỉ ‘việc/pháp khổ hạnh’, không tách ‘nghiệp’ thành khái niệm song song. |
| `sn4.1:1.6` | *Sādhu vatamhi mutto bodhiṁ samajjhagan”ti.* |  | Lành thay, thật sự Ta đã được giải thoát và đã chứng đạt Bồ-đề.” | Hiệu đính HTMC dịch theo dị bản ‘dhīro sato’ (kiên trì, chánh niệm) thay vì nguyên bản Mahāsaṅgīti ‘vatamhi mutto’ (thật sự Ta đã được giải thoát). |
| `sn4.1:3.2` | *yena sujjhanti māṇavā;* |  | nhờ đó người đời được thanh tịnh; | R1-02 MEDIUM (ACCEPTED): mở rộng ‘māṇavā’ sang ‘người đời’ hợp giọng kệ và tránh hiểu hẹp. |
| `sn4.1:3.4` | *suddhimaggā aparaddho”ti.* |  | ông đã lạc khỏi con đường thanh tịnh.” | Chuẩn hóa aparaddha = ‘lạc khỏi / trượt khỏi’ thay vì ‘đi ngược’, đồng thời loại bỏ ký tự lỗi Unicode ký tự lỗi Unicode ETH (U+00D0) trong HTMC. |
| `sn4.1:5.2` | *yaṁ kiñci amaraṁ tapaṁ;* |  | bất kỳ pháp khổ hạnh cầu bất tử nào, | R1-01 HIGH (ACCEPTED): làm rõ nghĩa Spk ‘amarabhāvatthāya kataṁ lūkhatapaṁ’ (‘cầu bất tử’), tránh hiểu sai bản thân khổ hạnh là bất tử. |
| `sn4.1:5.4` | *phiyārittaṁva dhammani.* |  | như mái chèo và bánh lái trên đất cạn. | Bỏ danh từ thêm ngoài nguyên bản ‘Chiếc thuyền’ của HTMC; giữ sát phiyārittaṁva (như mái chèo và bánh lái) và dhammani (Spk: thale = đất cạn). |
| `sn4.1:6.2` | *Maggaṁ bodhāya bhāvayaṁ;* |  | con đường đưa đến giác ngộ, khi tu tập, | R1-08 (ACCEPTED): bỏ đại từ ‘ấy’ ngoài ‘Maggaṁ’, chỉnh ‘đưa đến giác ngộ’ thuận mạch kệ. |

### SN 4.2 — Kinh Hình Dạng Voi Chúa (*Hatthirājavaṇṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.2:0.3` | *Hatthirājavaṇṇasutta* |  | Kinh Hình Dạng Voi Chúa (Hatthirājavaṇṇasutta) | Phục hồi đủ nghĩa rāja (chúa) và vaṇṇa (hình dạng) mà HTMC rút gọn thành ‘Con Voi’. |
| `sn4.2:1.5` | *Seyyathāpi nāma mahāariṭṭhako maṇi;* |  | Ví như một viên ngọc đen lớn; | Khắc phục lỗi mất dấu phụ ‘aritthako’ trong HTMC (MS chuẩn: mahāariṭṭhako maṇi = viên ngọc đen lớn / đá ariṭṭhaka), đồng thời tách và phục hồi đầy đủ 1–1 các đoạn sn4.2:1.6, 1.8, 1.10 mà EN Sujato để trống. |
| `sn4.2:1.9` | *Seyyathāpi nāma mahatī naṅgalīsā;* |  | Ví như càng cày lớn; | R1-03 MEDIUM (ACCEPTED): sửa bộ phận nông cụ ‘naṅgalīsā’ từ ‘cán cày’ sang ‘càng cày’, đồng bộ ud6.4:24.2. |

### SN 4.3 — Kinh Tịnh (*Subhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.3:0.3` | *Subhasutta* |  | Kinh Tịnh Mỹ (Subhasutta) | R1-11 (ACCEPTED): đổi ‘Kinh Tịnh’ sang ‘Kinh Tịnh Mỹ’ phân biệt với ‘suddhi’ (SN 4.1) và Subha (MN 99). |
| `sn4.3:1.2` | *ekaṁ samayaṁ bhagavā uruvelāyaṁ viharati najjā nerañjarāya tīre ajapālanigrodhamūle paṭhamāb...* |  | Một thời, Thế Tôn trú tại Uruvelā, trên bờ sông Nerañjarā, dưới gốc cây đa của người chăn dê (Ajapālanigrodha), khi vừa mớ... | Phục hồi trọn câu duyên khởi bị HTMC lược gọn thành ‘Trú tại Uruvelà.’ và chuẩn hóa dấu phụ Uruvelā, Nerañjarā, Ajapālanigrodha. |
| `sn4.3:1.4` | *Atha kho māro pāpimā, bhagavato bhayaṁ chambhitattaṁ lomahaṁsaṁ uppādetukāmo, yena bhagavā t...* |  | Rồi Ma vương Ác ma, muốn khiến Thế Tôn khởi lên sự sợ hãi, kinh hãi tê cứng, lông tóc dựng ngược, liền đi đến chỗ Thế Tôn;... | Dịch subhā/asubhā là ‘đẹp đẽ lẫn xấu xí’ (đồng bộ với sn4.2:2.2 & sn4.3:2.2) nhằm phân biệt rạch ròi với suddhi/asuddhi (thanh tịnh) ở SN 4.1. |
| `sn4.3:3.4` | *na te mārassa baddhagū”ti.* |  | họ chẳng phải kẻ bị Ma vương trói buộc.” | R1-04 MEDIUM (ACCEPTED): trung thành với gốc ‘baddha-’ của bản đọc MS ‘baddhagū’, ghi chú dị bản ‘paddhagū’ (snp5.11:4.4). |
| `sn4.3:4.1` | *Atha kho māro …pe… tatthevantaradhāyīti.* |  | Rồi Ma vương … (lược) … liền biến mất ngay tại chỗ ấy. | Bảo toàn dấu lược …pe… trung thực với MS (công thức đầy đủ xem sn4.1:7.1 & sn4.2:3.1); lưu ý MS tại sn4.3:4.1 chỉ ghi ‘māro’, còn sn4.4:5.1 & sn4.5:5.1 ghi ‘māro pāpimā’. |

### SN 4.4 — Kinh Bẫy Ác Ma Thứ Nhất (*Paṭhamamārapāsasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.4:0.3` | *Paṭhamamārapāsasutta* |  | Kinh Cạm Bẫy Của Ma Vương Thứ Nhất (Paṭhamamārapāsasutta) | Phục hồi đủ thành tố Paṭhama (Thứ Nhất) và Māra (Ma vương), đồng bộ với sn4.5:0.3 (Kinh Bẫy Ma Vương Thứ Hai). |
| `sn4.4:2.1` | *“Mayhaṁ kho, bhikkhave, yoniso manasikārā yoniso sammappadhānā anuttarā vimutti anuppattā, a...* |  | “Này các Tỷ-kheo, chính nhờ như lý tác ý, nhờ như lý chánh tinh cần, Ta đã chứng đạt vô thượng giải thoát, Ta đã chứng ngộ... | Khóa thuật ngữ manasikāra = ‘như lý tác ý’ (tuyệt đối không lẫn với anussati) và giữ nhất quán ‘yoniso’ cho cả hai vế manasikārā và sammappadhānā. |
| `sn4.4:3.2` | *ye dibbā ye ca mānusā;* |  | dù thuộc cõi trời hay thuộc cõi người; | Loại bỏ cụm chú giải chèn thêm ‘Bởi những dây dục lạc’ trong HTMC (không có trong Pāli MS) và giữ đúng thứ tự gốc ‘dibbā ... mānusā’ (cõi trời ... cõi người). |

### SN 4.5 — Kinh Bẫy Ác Ma Thứ Hai (*Dutiyamārapāsasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.5:2.4` | *Mā ekena dve agamittha.* |  | Chớ có hai vị cùng đi một đường. | Hiệu đính ‘ekena [maggena]’ = ‘một đường / một lối’ thay vì ‘một chỗ’ trong HTMC. |
| `sn4.5:2.5` | *Desetha, bhikkhave, dhammaṁ ādikalyāṇaṁ majjhekalyāṇaṁ pariyosānakalyāṇaṁ sātthaṁ sabyañjana...* |  | Này các Tỷ-kheo, hãy thuyết giảng Chánh pháp tốt đẹp ở phần đầu, tốt đẹp ở phần giữa, tốt đẹp ở phần cuối, đầy đủ ý nghĩa ... | R1-21 (ACCEPTED): chuẩn hóa ‘kalyāṇa’ = ‘tốt đẹp’ và ‘phần đầu/giữa/cuối’. |
| `sn4.5:2.6` | *Santi sattā apparajakkhajātikā, assavanatā dhammassa parihāyanti.* |  | Có những chúng sinh vốn ít bụi trần nơi mắt, do không được nghe Chánh pháp nên bị thoái đọa. | Kế thừa [TM], đổi dấu chấm phẩy thành dấu chấm khớp Pāli MS, sửa phương ngữ dạng cũ của ‘sinh’ trong HTMC sang chuẩn toàn dân ‘sinh’. |
| `sn4.5:5.1` | *Atha kho māro pāpimā …pe… tatthevantaradhāyīti.* |  | Rồi Ma vương Ác ma … (lược) … liền biến mất ngay tại chỗ ấy. | Phục hồi trọn câu kết bị HTMC bỏ sót hoàn toàn trong bản số hóa. |

### SN 4.6 — Kinh Con Rắn (*Sappasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.6:0.2` | *1. Paṭhamavagga* | I: Phẩm Thứ Nhất | 1. Phẩm Thứ Nhất (Paṭhamavagga) | Thống nhất tiêu đề phẩm kèm nguyên văn Pāli chuẩn dấu phụ Mahāsaṅgīti (Paṭhamavagga) ở cả 5 bài kinh SN 4.6–4.10. |
| `sn4.6:1.1` | *Evaṁ me sutaṁ—* | (không dịch) | Tôi đã nghe như vầy: | Phục hồi câu mở đầu 'Evaṁ me sutaṁ—' có trong nguyên bản Mahāsaṅgīti (bản HTMC bỏ qua) theo đúng [TM] và Hiến pháp. |
| `sn4.6:1.2` | *ekaṁ samayaṁ bhagavā rājagahe viharati veḷuvane kalandakanivāpe.* | Một thời Thế Tôn ở Rājagaha, Veluvana, tại chỗ nuôi dưỡng các con sóc. | Một thời, Thế Tôn trú tại thành Vương Xá, trong Trúc Lâm, tại chỗ nuôi dưỡng loài sóc. | Chuẩn hóa tên địa danh quen thuộc theo Hiến pháp v1.1.0-LOCKED (Rājagaha -> thành Vương Xá, Veḷuvana -> Trúc Lâm), khắc phục lỗi thiếu dấu chấm dưới 'ḷ' trong bản HTMC ('Veluvana'). Áp dụng thống nhất cho sn4.7:1.1, sn4.9:1.2, sn4.10:1.2. |
| `sn4.6:1.3` | *Tena kho pana samayena bhagavā rattandhakāratimisāyaṁ abbhokāse nisinno hoti, devo ca ekamek...* | Lúc bấy giờ Thế Tôn đang ngồi ngoài trời, trong bóng đêm tối, và trời đang mưa từng hột một. | Lúc bấy giờ, Thế Tôn đang ngồi ngoài trời trong đêm tối mịt mù, và trời đang mưa lất phất từng hạt một. | Thống nhất chính tả toàn dân 'từng hạt một' thay phương ngữ 'hột', dịch sát 'rattandhakāratimisāyaṁ' (đêm tối mịt mù) và 'phusāyati' (mưa lất phất). |
| `sn4.6:2.1` | *Atha kho māro pāpimā bhagavato bhayaṁ chambhitattaṁ lomahaṁsaṁ uppādetukāmo mahantaṁ sapparā...* | Rồi Ác ma muốn khiến Thế Tôn sợ hãi, hoảng sợ, lông tóc dựng ngược, bèn biến thành con đại xà vương và đi đến Thế Tôn. | Rồi Ác ma muốn khiến Thế Tôn khởi lên nỗi sợ hãi, sự cứng đờ khiếp đảm, lông tóc dựng ngược, bèn hóa hiện hình tướng một c... | R1-03 (ACCEPTED): tách rõ nghĩa tê cứng của ‘chambhitattaṁ’ khỏi ‘bhayaṁ’. |
| `sn4.6:2.4` | *Seyyathāpi nāma mahantaṁ soṇḍikākiḷañjaṁ;* |  | Ví như một tấm phên đan lớn của người nấu rượu; | R1-04 (ACCEPTED): sát nghĩa ‘kiḷañja’ (phên đan phẳng) hơn ‘sàng’. |
| `sn4.6:2.6` | *Seyyathāpi nāma mahatī kosalikā kaṁsapāti;* | Mắt của nó ví như cái đĩa bằng đồng của nước Kosala; | Ví như một cái bát đồng lớn của xứ Kiều-tát-la; | R1-05 (MODIFIED): sát nghĩa vật chứa ‘pāti’; giữ ‘đồng’ (bronze) cho ‘kaṁsa’, không đổi sang ‘đồng thau’. |
| `sn4.6:2.10` | *Seyyathāpi nāma kammāragaggariyā dhamamānāya saddo hoti;* | tiếng hơi thở vô, hơi thở ra của nó ví như bệ thổi của người thợ rèn. | Ví như tiếng ống bễ của người thợ rèn khi đang được thổi; | R1-07 (ACCEPTED): khử lặp ‘thổi’ và giữ rõ thế bị động ‘dhamamānāya’. |
| `sn4.6:3.1` | *Atha kho bhagavā “māro ayaṁ pāpimā” iti viditvā māraṁ pāpimantaṁ gāthāhi ajjhabhāsi:* | Rồi Thế Tôn biết: “Đây là Ác ma”, liền nói lên bài kệ này với Ác ma: | Rồi Thế Tôn biết rõ: “Đây là Ác ma”, liền nói lên những bài kệ với Ác ma: | Dịch đúng số nhiều 'gāthāhi' (những bài kệ, gồm 3 kệ 4.1–6.4), không dịch số ít 'bài kệ này'; đồng thời khắc phục ký tự lỗi U+00D0 ('Đ') trong bản HTMC. |
| `sn4.6:4.2` | *Seyyā so muni attasaññato;* | Quý thay bậc Mâu-ni, / Biết chế ngự tự ngã, | làm chỗ nghỉ, bậc Mâu-ni tự chế ngự ấy | Bám sát nguyên văn Mahāsaṅgīti 'seyyā' (chỗ nằm/nghỉ ngơi, bổ nghĩa cho 'suññagehāni sevati'), khác với bản HTMC dịch theo cách đọc 'seyyo' (tốt hơn/quý thay). |
| `sn4.6:5.2` | *Atho ḍaṁsasarīsapā bahū;* | Nhiều ruồi muỗi độc xà, | lại thêm nhiều loài ruồi mòng và bò sát; | Dịch sát 'ḍaṁsa' (ruồi mòng) và 'sarīsapā' (loài bò sát), không tự thêm tính từ 'độc' không có trong nguyên bản Pāli. |
| `sn4.6:6.3` | *Sallampi ce urasi pakappayeyyuṁ,* | Dầu bị giáo, đao, tên, / Quẳng ném vào ngực Ngài, | dù người ta có đâm mũi tên vào ngực đi nữa, | Dịch đúng danh từ số ít 'sallaṁ' (mũi tên/lao nhọn), loại bỏ việc nhân rộng thành ba vật 'giáo, đao, tên' của bản HTMC. |
| `sn4.6:6.4` | *Upadhīsu tāṇaṁ na karonti buddhā”ti.* | Chư Phật không tạo nên, / Những căn cứ sinh y . | chư Phật vẫn chẳng lấy các sinh y làm nơi nương tựa.” | Hiệu đính sai lệch ngữ nghĩa nghiêm trọng: 'tāṇaṁ' nghĩa là 'nơi nương tựa, chỗ che chở' (refuge/shelter), và 'upadhīsu' ở vị trí cách số nhiều ('trong các sinh y'). Bản HTMC bỏ sót nghĩa 'tāṇaṁ' thành 'không tạo nên những căn cứ sinh y'. Đồng thời chuẩn hóa chính tả 'sinh y' (thay 'sinh y'). |
| `sn4.6:7.1` | *Atha kho māro pāpimā “jānāti maṁ bhagavā, jānāti maṁ sugato”ti dukkhī dummano tatthevantarad...* | Rồi Ác ma biết được: ” Thế Tôn đã biết ta, Thiện Thệ đã biết ta”, liền biến mất tại chỗ. | Rồi Ác ma biết rằng: “Thế Tôn biết ta, bậc Thiện Thệ biết ta”, buồn khổ, u sầu, liền biến mất ngay tại chỗ ấy. | Phục hồi cụm từ 'dukkhī dummano' (buồn khổ, u sầu) bị bản HTMC lược bỏ. Áp dụng tương tự tại sn4.8:4.1. |

### SN 4.7 — Kinh Ngủ (*Supatisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.7:0.3` | *Supatisutta* | 4.7. Thụy Miên | Kinh Ngủ (Supatisutta) | Chuyển tên kinh 'Supatisutta' sang tiếng Việt trong sáng, sát nghĩa 'supati' (ngủ) thay vì từ Hán-Việt 'Thụy Miên'. |
| `sn4.7:1.3` | *dakkhiṇena passena sīhaseyyaṁ kappesi pāde pādaṁ accādhāya sato sampajāno uṭṭhānasaññaṁ mana...* | ...chánh niệm tỉnh giác và nghĩ đến lúc thức dậy. | nằm xuống nghiêng về phía hông bên phải theo tư thế nằm của sư tử, gác chân này lên chân kia, chánh niệm, tỉnh giác, tác ý... | Dịch chuẩn thuật ngữ khóa 'manasi karitvā' là 'tác ý' (uṭṭhānasaññaṁ = tưởng thức dậy) theo Hiến pháp v1.1.0-LOCKED thay vì 'nghĩ đến lúc'. |
| `sn4.7:2.2` | *Kimidaṁ soppasi dubbhago viya;* | Sao Ngài ngủ như vậy, / Như kẻ chết nằm co? | sao ngươi lại ngủ như kẻ vô phước? | Hiệu đính nghĩa cốt lõi 'dubbhago' (bất hạnh, vô phúc, khốn cùng, thất thế); bản HTMC dịch là 'kẻ chết nằm co' là không có trong từ nguyên Pāli. |
| `sn4.7:3.2` | *Taṇhā natthi kuhiñci netave;* | Khi không còn tham ái, / Với lưới triền, nọc độc, | là khát ái chẳng còn để dẫn vị ấy đi đâu; | Kiểm chứng và hiệu chỉnh [TM] ('Không khát ái dẫn đi đâu được;') để nối mạch ngữ pháp chính xác với câu 3.1 ('jālinī visattikā' = thứ giăng lưới, bám víu là tính từ bổ nghĩa cho 'taṇhā'), đồng thời hiệu đính 'visattikā' (bám víu/dính mắc, thay 'nọc độc' của HTMC) và giữ thuật ngữ khóa 'khát ái'. |
| `sn4.7:3.4` | *Soppati kiṁ tavettha mārā”ti.* | Vị ấy nếu có ngủ, / Các Ông làm được gì? | nằm ngủ thì liên quan gì đến ngươi, này Ác ma?” | Hiệu đính đại từ số ít 'tava' (ngươi, nói riêng với Ác ma) thay cho số nhiều 'Các Ông' trong bản HTMC; đồng thời chuẩn hóa 'sinh y' tại câu 3.3. |
| `sn4.7:4.1` | *Atha kho māro pāpimā …pe… tatthevantaradhāyīti.* | (không dịch) | Rồi Ác ma biết rằng: “Thế Tôn biết ta, bậc Thiện Thệ biết ta”, buồn khổ, u sầu, liền biến mất ngay tại chỗ ấy. | Phục hồi toàn bộ đoạn kết bị HTMC bỏ sót và bung đầy đủ lược ký '…pe…' dựa theo công thức nguyên văn tại sn4.6:7.1, sn4.8:4.1 và sn4.10:6.1. |

### SN 4.8 — Kinh Hoan Hỷ (*Nandatisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.8:1.2` | *ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati jetavane anāthapiṇḍikassa ārāme.* | Một thời Thế Tôn ở Sāvatthi, Jetavana, tại vườn ông Anāthapiṇḍika. | Một thời, Thế Tôn trú tại Xá-vệ, ở Kỳ Viên, khu vườn của ông Anāthapiṇḍika. | Chuẩn hóa tên địa danh quen thuộc theo Hiến pháp v1.1.0-LOCKED (Sāvatthī -> Xá-vệ, Jetavana -> Kỳ Viên) và khắc phục lỗi thiếu trường âm 'Sāvatthi' ở HTMC. |
| `sn4.8:2.2` | *Gomā gobhi tatheva nandati;* | Người chăn sướng vì bò, | người có bò, nhờ bò cũng hoan hỷ; | Dịch đúng cấu trúc sở hữu từ 'gomā' (người có bò, song song với 'puttimā' = người có con), thay vì 'người chăn'; đồng thời thống nhất 'nandati' là 'hoan hỷ'. Áp dụng tương tự cho sn4.8:3.2. |
| `sn4.8:3.4` | *Na hi so socati yo nirūpadhī”ti.* | Không sinh y, không sầu. | ai không có sinh y, chẳng hề sầu muộn.” | Kiểm chứng [TM] ('Ai không sinh y, chẳng hề sầu muộn”.'): thống nhất đối xứng với câu 2.4 ('ai không có sinh y, chẳng hề hoan hỷ.”') và chuẩn hóa dấu chấm đặt trong ngoặc kép cong. |

### SN 4.9 — Kinh Tuổi Thọ Thứ Nhất (*Paṭhamaāyusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.9:2.1` | *“Appamidaṁ, bhikkhave, manussānaṁ āyu.* | —Này các Tỷ-kheo, ngắn ngủi thay là tuổi thọ loài Người ở đời này, | “Này các Tỷ-kheo, ngắn ngủi thay là tuổi thọ của loài người. | Loại bỏ cụm 'ở đời này' do bản HTMC tự thêm (không có trong Pāli MS). Áp dụng tương tự tại sn4.10:2.1. |
| `sn4.9:2.4` | *Yo, bhikkhave, ciraṁ jīvati, so vassasataṁ appaṁ vā bhiyyo”ti.* | Này các Tỷ-kheo, người sống lâu chỉ có một trăm năm, hoặc ít hơn, hoặc nhiều hơn. | Này các Tỷ-kheo, ai sống lâu thì chỉ được một trăm năm, hoặc hơn một chút.” | Hiệu đính sai lệch nghiêm trọng: 'appaṁ vā bhiyyo' chỉ nghĩa là 'hoặc hơn một chút' (a little more), tuyệt đối không có nghĩa 'hoặc ít hơn' như bản HTMC tự thêm vào. Áp dụng tương tự tại sn4.10:2.4. |
| `sn4.9:4.2` | *na naṁ hīḷe suporiso;* | Người lành chớ âu lo, | bậc chân nhân chẳng nên xem nhẹ nó; | Hiệu đính động từ 'hīḷe'/'hīḷeyya' (từ hīḷeti = xem nhẹ, khinh thường, chê bai), không phải 'âu lo' như bản HTMC. Áp dụng đối xứng tại sn4.9:5.2. |
| `sn4.9:4.3` | *Careyya khīramattova,* | Bú sữa no, hãy sống | hãy sống như trẻ say sữa mẹ, | Dịch sát hình ảnh 'khīramattova' (như trẻ say sữa/say sưa bú sữa, đối lập với 'ādittasīsova' = như người cháy trên đầu ở câu 5.3). |
| `sn4.9:5.3` | *Careyyādittasīsova,* |  | hãy sống như người đầu đang bốc cháy, | R1-17 (ACCEPTED): làm rõ hình ảnh ẩn dụ ‘ādittasīsova’. |
| `sn4.9:5.4` | *natthi maccussa nāgamo”ti.* | Tử vong rồi phải đến. | tử thần chẳng thể nào không đến.” | Bảo toàn cấu trúc phủ định kép của nguyên bản Pāli ('natthi ... nāgamo' = không có sự không đến của tử thần), đối xứng trực tiếp với câu 4.4 ('tử thần chẳng hề đến.'). |
| `sn4.9:6.1` | *Atha kho māro …pe… tatthevantaradhāyīti.* | Rồi Ác ma, biết được “Thế Tôn đã biết ta … ”, liền biến mất tại chỗ. | Rồi Ác ma biết rằng: “Thế Tôn biết ta, bậc Thiện Thệ biết ta”, buồn khổ, u sầu, liền biến mất ngay tại chỗ ấy. | Bung đầy đủ lược ký '…pe…' theo công thức chuẩn tại sn4.6:7.1, sn4.8:4.1 và sn4.10:6.1. |

### SN 4.10 — Kinh Tuổi Thọ Thứ Hai (*Dutiyaāyusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.10:1.1` | *Evaṁ me sutaṁ—* | Tại Rājagaha (Vương Xá). Tại đây, Thế Tôn nói như sau: | Tôi đã nghe như vầy: | Phục hồi đầy đủ sn4.10:1.1–1.2 và bung lược ký '…pe…' tại sn4.10:1.3 dựa theo sn4.9:1.3–1.6. |
| `sn4.10:5.4` | *kunnadīnaṁva odakan”ti.* | Như suối nhỏ đầu non. | như nước trong các dòng suối nhỏ.” | Dịch sát 'odakaṁ' (nước) và 'kunnadīnaṁ' (các dòng suối nhỏ), loại bỏ chi tiết thêm thắt 'đầu non' không có trong Pāli MS. |
| `sn4.10:6.2` | *Paṭhamo vaggo.* | (không dịch) | Hết phẩm thứ nhất. | Phục hồi đầy đủ dòng kết Phẩm 1 ('Paṭhamo vaggo.') và bài kệ tóm tắt ('Tassuddānaṁ', sn4.10:7.0–7.4) bị bản HTMC tỉnh lược hoàn toàn. |

### SN 4.11 — Kinh Hòn Đá (*Pāsāṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.11:0.1` | *Saṁyutta Nikāya 4.11* |  | Tương Ưng Bộ Kinh 4.11 | R1-07 (ACCEPTED): bỏ phụ đề bổ sung, khớp MS và đồng nhất sn4.12–4.16. |
| `sn4.11:0.2` | *2. Dutiyavagga* |  | 2. Phẩm Thứ Hai (Dutiyavagga) | Bám sát nguyên bản Mahāsaṅgīti ‘2. Dutiyavagga’ (đối lập với tiêu đề EN Sujato ghi là ‘2. Rule’). Áp dụng nhất quán cho toàn bộ sn4.11:0.2 đến sn4.16:0.2. |
| `sn4.11:0.3` | *Pāsāṇasutta* |  | Kinh Tảng Đá (Pāsāṇasutta) | R1-08 (ACCEPTED): khớp ‘mahante pāsāṇe’ ở 1.3. |
| `sn4.11:1.1` | *Ekaṁ samayaṁ bhagavā rājagahe viharati gijjhakūṭe pabbate.* |  | Một thời, Thế Tôn trú tại thành Vương Xá, trên núi Linh Thứu (Gijjhakūṭa). | Sửa dấu phụ Pāli MS ‘Gijjhakūṭa’ (bản HTMC thiếu chấm dưới chữ ‘ṭ’) và thống nhất dùng ‘thành Vương Xá’ cho ‘Rājagaha’ theo Hiến pháp. |
| `sn4.11:1.3` | *Atha kho māro pāpimā bhagavato bhayaṁ chambhitattaṁ lomahaṁsaṁ uppādetukāmo yena bhagavā ten...* |  | Rồi Ma vương Ác ma muốn làm sinh khởi nỗi sợ hãi, sự sững sờ tê cứng, lông tóc dựng ngược nơi Thế Tôn, liền đi đến chỗ Thế... | R1-09 (MODIFIED): sát nghĩa từ điển ‘chambhitattaṁ’ và mức độ của ‘padālesi’. |
| `sn4.11:3.2` | *gijjhakūṭaṁ calessasi;* |  | trọn cả núi Linh Thứu, | R1-10 (ACCEPTED): khử ghép từ đồng nghĩa nặng nhịp kệ. |
| `sn4.11:3.3` | *Neva sammāvimuttānaṁ,* |  | cũng chẳng hề có sự lay động | Phục hồi số nhiều ‘buddhānaṁ’ (chư Phật) và yếu tố ‘sammā-’ (chân chánh giải thoát) bị bản HTMC rút gọn. |

### SN 4.12 — Kinh Sư Tử (*Kinnusīhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.12:3.4` | *vijitāvī nu maññasī”ti.* |  | lẽ nào ông tưởng mình đã chiến thắng?” | Sửa sắc thái câu hỏi ‘vijitāvī nu maññasi’ (nghi vấn từ ‘nu’), bản HTMC dịch nhầm thành câu mệnh lệnh phủ định (‘Chớ nghĩ’). |
| `sn4.12:4.3` | *Tathāgatā balappattā,* |  | các đức Như Lai đã đạt đến sức mạnh, | Giữ đúng số nhiều MS cho ‘mahāvīrā’, ‘visāradā’, ‘Tathāgatā’, ‘balappattā’, ‘tiṇṇā’ (bản EN Sujato chuyển sang số ít) và không thêm chữ ‘mười’ vốn không có trong nguyên bản Pāli MS ‘balappattā’. Dòng 4.4 giữ khớp TM. |

### SN 4.13 — Kinh Mảnh Đá Vụn (*Sakalikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.13:0.3` | *Sakalikasutta* |  | Kinh Mảnh Vụn (Sakalikasutta) | Khắc phục ETH ‘Đ’ trong HTMC, giữ đúng tên kinh Pāli MS ‘Sakalikasutta’ và không thêm chữ ‘wooden’ (gỗ) như bản EN Sujato tại sn4.13:1.3. |
| `sn4.13:1.4` | *bhusā sudaṁ bhagavato vedanā vattanti sārīrikā dukkhā tibbā kharā kaṭukā asātā amanāpā.* |  | nơi Thế Tôn khởi lên những cảm thọ thuộc về thân rất dữ dội, đau đớn, gay gắt, khốc liệt, buốt nhức, khó chịu, không vừa ý. | Sửa lỗi thuật ngữ khóa nghiêm trọng của HTMC (‘cảm xúc’ bị cấm đối với ‘vedanā’ -> bắt buộc dùng ‘cảm thọ’) và phục hồi đầy đủ 8 tính từ miêu tả cảm thọ. |
| `sn4.13:1.5` | *Tā sudaṁ bhagavā sato sampajāno adhivāseti avihaññamāno.* |  | Thế Tôn giữ chánh niệm, tỉnh giác, kham nhẫn chịu đựng những cảm thọ ấy mà không hề nao núng. | R1-14 (ACCEPTED): phân biệt ‘avihaññamāno’ với ‘apetasoko’ (3.2). |
| `sn4.13:1.6` | *Atha kho bhagavā catugguṇaṁ saṅghāṭiṁ paññapetvā dakkhiṇena passena sīhaseyyaṁ kappesi pāde ...* |  | Rồi Thế Tôn trải chiếc y tăng-già-lê gấp làm bốn, nằm nghiêng bên phải theo thế sư tử, đặt chân này chồng lên chân kia, gi... | Phục hồi trọn vẹn câu mô tả Thế Tôn trải y gấp bốn nằm thế sư tử bị thiếu hoàn toàn trong bản số hóa HTMC. |
| `sn4.13:2.2` | *Atthā nu te sampacurā na santi;* |  | Phải chăng ông không có nhiều mục đích? | ‘atthā’ = mục đích (đối ứng trực tiếp với ‘atthaṁ samecca’ ở 3.2), ‘sampacurā’ = nhiều/dồi dào; giữ nguyên từ phủ định ‘na santi’ (‘không có’). |
| `sn4.13:2.4` | *Niddāmukho kimidaṁ soppase vā”ti.* |  | mặt đầy vẻ buồn ngủ, sao lại nằm ngủ như thế này?” | R1-15 (ACCEPTED): sát sắc thái ‘niddāmukho’ (nặng trĩu cơn ngủ). |
| `sn4.13:3.4` | *Sayāmahaṁ sabbabhūtānukampī.* |  | Ta nằm nghỉ với lòng thương xót tất cả chúng sinh. | Chuẩn hóa chính tả toàn dân ‘chúng sinh’ (thay vì dạng cũ của ‘sinh’) và dịch đúng ‘sabbabhūtānukampī’ ở cả 3.4 và 5.4. |
| `sn4.13:4.2` | *Muhuṁ muhuṁ hadayaṁ vedhamānaṁ;* |  | từng hồi làm quặn thắt trái tim, | R1-16 (ACCEPTED): bám sát ngữ căn √vyath của ‘vedhamānaṁ’; lưu vết chú giải ‘vijjhamānaṁ’. |
| `sn4.13:4.4` | *Tasmā ahaṁ na supe vītasallo.* |  | vậy lẽ nào Ta, chẳng còn mũi tên, lại không ngủ? | R1-01 HIGH (ACCEPTED): chỉnh ‘vītasallo’ sát nghĩa, giữ câu hỏi tu từ và ghi chú đầy đủ điểm khó MS ‘Tasmā ahaṁ na supe vītasallo.’ đối chiếu ‘kasmā’. |
| `sn4.13:5.3` | *Hāniṁ na passāmi kuhiñci loke,* |  | Ta chẳng thấy sự suy giảm nào ở bất cứ đâu trên đời, | Hiệu đính ‘hāniṁ’ = sự suy giảm/tổn giảm (decline/loss), không phải ‘tai hại’. |
| `sn4.13:5.4` | *Tasmā supe sabbabhūtānukampī”ti.* |  | bởi vậy Ta nằm ngủ với lòng thương xót tất cả chúng sinh.” | R1-03 MEDIUM (ACCEPTED): khôi phục mạch lặp √sup (‘ngủ’) tách biệt với √sī (‘nằm’). |

### SN 4.14 — Kinh Thích Hợp (*Patirūpasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.14:2.3` | *Yannūnāhaṁ yena samaṇo gotamo tenupasaṅkameyyaṁ vicakkhukammāyā”ti.* |  | Vậy ta hãy đi đến chỗ Sa-môn Gotama để làm mờ mắt đại chúng cư sĩ ấy.” | R1-12 (MODIFIED): rõ tân ngữ khớp ‘gihiparisāya’ ở 2.2; giữ nhất quán ‘làm mờ mắt’ 4 vị trí. |
| `sn4.14:3.4` | *mā sajjittho tadācaran”ti.* |  | chớ vướng mắc khi làm việc ấy.” | Sửa lỗi dịch nhầm ‘mā sajjittho tadācaran’ ở HTMC (‘Chớ hành nghề đứng giữa’); ‘sajjittho’ (từ sajjati) nghĩa là dính mắc/vướng mắc. |
| `sn4.14:4.1` | *“Hitānukampī sambuddho,* |  | “Bậc Chánh Giác thương xót, vì lợi ích, | R1-04 MEDIUM (ACCEPTED): sửa cú pháp sượng của ‘Hitānukampī’. |
| `sn4.14:4.3` | *Anurodhavirodhehi,* |  | khỏi những điều ưa thuận và chống đối, | Sửa cách ly ‘anurodhavirodhehi’ (‘khỏi’ thay vì ‘giữa’) và chuẩn hóa ‘vippamutto’ = ‘đã hoàn toàn giải thoát’ (loại bỏ phương ngữ ‘chơn’). |

### SN 4.15 — Kinh Tâm Ý (*Mānasasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.15:2.1` | *“Antalikkhacaro pāso,* |  | “Chiếc bẫy lướt giữa hư không này, | R1-18 (ACCEPTED): nâng chất thơ tự nhiên cho ‘Antalikkhacaro pāso’. |
| `sn4.15:2.3` | *Tena taṁ bādhayissāmi,* |  | với nó, ta sẽ vây khốn ông, | R1-02 MEDIUM (ACCEPTED): đúng ngữ căn √bādh của ‘bādhayissāmi’ (khác √bandh ‘bandhayissāmi’). |
| `sn4.15:3.3` | *Ettha me vigato chando,* |  | đối với chúng, Ta đã dứt lòng ham muốn, | R1-05 MEDIUM (MODIFIED): quy chiếu rõ năm dục trần (3.1–3.2), tránh hiểu thành địa điểm. |

### SN 4.16 — Kinh Bình Bát (*Pattasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.16:1.2` | *Tena kho pana samayena bhagavā pañcannaṁ upādānakkhandhānaṁ upādāya bhikkhūnaṁ dhammiyā kath...* |  | Lúc bấy giờ, Thế Tôn đang giảng giải, khích lệ, làm cho phấn khởi và làm cho hoan hỷ các Tỷ-kheo bằng bài Pháp thoại liên ... | Phục hồi đủ 4 động từ (thêm ‘sandasseti’ = giảng giải bị lược trong HTMC) tại cả 1.2 và 2.2; giữ ‘tác ý’ cho ‘manasi katvā’ ở 1.3 và 2.3. |
| `sn4.16:3.1` | *Tena kho pana samayena sambahulā pattā abbhokāse nikkhittā honti.* |  | Lúc bấy giờ, có nhiều bình bát được đặt ở ngoài trời. | Loại bỏ cụm giải thích chú giải ‘để phơi cho khô’ không có trong nguyên bản Pāli MS. |
| `sn4.16:3.5` | *Evaṁ vutte, bhagavā taṁ bhikkhuṁ etadavoca:* |  | Nghe nói vậy, Thế Tôn bảo vị Tỷ-kheo ấy: | Sửa lỗi số nhiều ở HTMC (‘các Tỷ-kheo ấy’); nguyên bản Pāli MS dùng số ít ‘taṁ bhikkhuṁ’. |
| `sn4.16:4.2` | *viññāṇaṁ yañca saṅkhataṁ;* |  | thức, và những gì được tạo tác; | Giữ đúng sắc thái Pāli MS ‘yañca saṅkhataṁ’ (những gì được tạo tác/hữu vi, đại diện cho hành uẩn trong ngữ cảnh năm thủ uẩn) và dùng ‘cảm thọ’ cho ‘vedayitaṁ’. |
| `sn4.16:6.1` | *Atha kho māro pāpimā …pe… tatthevantaradhāyīti.* |  | Rồi Ma vương Ác ma nghĩ rằng: “Thế Tôn đã biết ta, bậc Thiện Thệ đã biết ta”, buồn khổ, sầu muộn, liền biến mất ngay tại c... | Phục hồi đầy đủ công thức lặp bị rút gọn ‘…pe…’ theo đúng nguyên văn tại sn4.11:4.1, sn4.12:5.1, sn4.13:6.1, sn4.14:5.1 và sn4.15:4.1. |

### SN 4.17 — Kinh Sáu Xúc Xứ (*Chaphassāyatanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.17:0.2` | *2. Dutiyavagga* |  | 2. Phẩm Thứ Hai (Dutiyavagga) | Bám sát nguyên bản Mahāsaṅgīti ‘2. Dutiyavagga’ (khác EN Sujato ghi ‘2. Rule’), đồng nhất với sn4_b03 (sn4.11–4.16) trên toàn bộ sn4.17:0.2–sn4.20:0.2. |
| `sn4.17:0.3` | *Chaphassāyatanasutta* |  | Kinh Sáu Xúc Xứ (Chaphassāyatanasutta) | Khôi phục đầy đủ nghĩa ‘Chaphassāyatana’ = ‘sáu xúc xứ’ (bản HTMC rút gọn còn ‘Xứ’) và giữ nguyên tên kinh Pāli MS. |
| `sn4.17:1.1` | *Ekaṁ samayaṁ bhagavā vesāliyaṁ viharati mahāvane kūṭāgārasālāyaṁ.* |  | Một thời, Thế Tôn trú tại Tỳ-xá-ly, trong Đại Lâm, tại giảng đường Trùng Các (Kūṭāgārasālā). | Loại bỏ ký tự lỗi Unicode ETH (U+00D0), thống nhất địa danh ‘Tỳ-xá-ly’ cho ‘Vesālī’ theo Hiến pháp và giữ nguyên dấu phụ MS ‘Kūṭāgārasālā’. |
| `sn4.17:1.2` | *Tena kho pana samayena bhagavā channaṁ phassāyatanānaṁ upādāya bhikkhūnaṁ dhammiyā kathāya s...* |  | Lúc bấy giờ, Thế Tôn đang giảng giải, khích lệ, làm cho phấn khởi và làm cho hoan hỷ các Tỷ-kheo bằng bài Pháp thoại liên ... | Phục hồi đầy đủ 4 động từ (bổ sung ‘sandasseti’ = giảng giải bị lược trong HTMC) tại cả 1.2 và 2.2; ghi nhận dị bản chính tả MS ‘sappahaṁseti’ tại 2.2 (= sampahaṁseti). Đồng nhất thuật ngữ khóa ‘sáu xúc xứ’ và ‘tác ý’ tại 1.3, 2.3. |
| `sn4.17:2.4` | *Yannūnāhaṁ yena samaṇo gotamo tenupasaṅkameyyaṁ vicakkhukammāyā”ti.* |  | Vậy ta hãy đi đến chỗ Sa-môn Gotama để làm mờ mắt các vị Tỷ-kheo ấy.” | Tinh chỉnh [TM] (‘đại chúng’ -> ‘các vị Tỷ-kheo ấy’) để khớp ngữ cảnh ‘te ca bhikkhū’ (không có từ ‘parisā’ trong SN 4.17), đồng nhất với sn4.16:2.4. |
| `sn4.17:2.5` | *Atha kho māro pāpimā yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavato avidūre mahantaṁ bh...* |  | Rồi Ma vương Ác ma đi đến chỗ Thế Tôn; sau khi đến, ở không xa Thế Tôn, Ác ma tạo ra một tiếng động lớn, kinh khiếp, rùng ... | R1-09 (MODIFIED): thay đại từ khẩu ngữ ‘hắn’ bằng ‘Ác ma’, giữ ‘ở không xa’ (không thêm ‘đứng’). |
| `sn4.17:5.1` | *Atha kho māro pāpimā …pe… tatthevantaradhāyīti.* |  | Rồi Ma vương Ác ma nghĩ rằng: “Thế Tôn biết ta, bậc Thiện Thệ biết ta”, đau khổ, ưu sầu, liền biến mất ngay tại chỗ ấy. | Phục hồi đầy đủ công thức lặp ‘…pe…’ theo nguyên văn tại sn4.18:5.1 và sn4.20:5.1 (bỏ dạng rút gọn trong [TM]). |

### SN 4.18 — Kinh Khất Thực (*Piṇḍasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.18:0.3` | *Piṇḍasutta* |  | Kinh Khất Thực (Piṇḍasutta) | Loại bỏ ký tự lỗi Unicode ETH (U+00D0) và thống nhất tên kinh ‘Kinh Khất Thực’ đúng ngữ nghĩa ‘piṇḍa’ trong kinh. |
| `sn4.18:1.2` | *Tena kho pana samayena pañcasālāyaṁ brāhmaṇagāme kumārikānaṁ pāhunakāni bhavanti.* |  | Lúc bấy giờ, tại làng Bà-la-môn Pañcasālā đang có lễ tặng vật đãi khách của các thiếu nữ. | Bám sát giống cái ‘kumārikānaṁ’ (các thiếu nữ, không phải ‘nam nữ thanh niên’ ở HTMC) và nghĩa gốc ‘pāhunakāni’ (lễ vật/việc tiếp đãi khách). |
| `sn4.18:1.4` | *Tena kho pana samayena pañcasāleyyakā brāhmaṇagahapatikā mārena pāpimatā anvāviṭṭhā bhavanti:* |  | Lúc bấy giờ, các Bà-la-môn và gia chủ ở Pañcasālā bị Ma vương Ác ma ám nhập: | R1-11 (ACCEPTED): tránh sắc thái kỹ thuật của ‘xâm nhập’ cho ‘anvāviṭṭhā’. |
| `sn4.18:2.1` | *Atha kho bhagavā yathādhotena pattena pañcasālaṁ brāhmaṇagāmaṁ piṇḍāya pāvisi tathādhotena p...* |  | Rồi Thế Tôn khi đi vào làng Bà-la-môn Pañcasālā để khất thực bình bát rửa sạch như thế nào, lúc quay trở về bình bát vẫn s... | R1-12 (MODIFIED): bỏ ‘đã’ lệch thì, làm mượt cú pháp và giữ ‘rửa sạch’ cho ‘dhota’. |
| `sn4.18:2.3` | *“api tvaṁ, samaṇa, piṇḍamalatthā”ti?* |  | “Này Sa-môn, ông có nhận được đồ ăn khất thực không?” | Chuẩn hóa đại từ ‘ông’ khớp cách xưng hô thiếu cung kính ‘tvaṁ, samaṇa’ của Ác ma trước khi đổi giọng giả cung kính ‘bhante/bhagavā’ ở 2.5–2.6. |
| `sn4.18:3.4` | *na me pāpaṁ vipaccati.* |  | ‘ác nghiệp ta không trổ quả’ chăng? | Khớp [TM] và sửa lỗi hiểu nhầm đại từ ‘me’ ở HTMC (‘hại Ta’); giữ dấu ngoặc đơn cong cân bằng ‘…’ diễn đạt ý nghĩ của Ác ma. |
| `sn4.18:4.4` | *devā ābhassarā yathā”ti.* |  | như chư Thiên cõi Quang Âm.” | Loại bỏ dòng lặp lỗi số hóa (‘Như chư Thiên Quang Âm’ bị chép đôi) và dòng thêm giải nghĩa ‘Có hào quang sáng chói’ không có trong Pāli MS; chuẩn hóa ‘cõi Quang Âm’ theo Hiến pháp. |

### SN 4.19 — Kinh Người Nông Phu (*Kassakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.19:2.2` | *“ayaṁ kho samaṇo gotamo bhikkhūnaṁ nibbānapaṭisaṁyuttāya dhammiyā kathāya …pe…* |  | “Sa-môn Gotama này đang giảng giải, khích lệ, làm cho phấn khởi và làm cho hoan hỷ các Tỷ-kheo bằng bài Pháp thoại liên qu... | Phục hồi đầy đủ công thức ‘…pe…’ theo 1.2–1.3 và bổ sung đủ 4 động từ (thêm ‘sandasseti’ bị lược ở HTMC tại 1.2). |
| `sn4.19:2.4` | *Atha kho māro pāpimā kassakavaṇṇaṁ abhinimminitvā mahantaṁ naṅgalaṁ khandhe karitvā dīghapāc...* |  | Rồi Ma vương Ác ma hóa hiện hình dáng một người nông phu, vác một cái cày lớn trên vai, tay cầm cây gậy dài thúc bò, đầu t... | R1-13 (MODIFIED): mở rộng ‘sāṭi’ → ‘y phục’, bỏ thêm từ ‘nhơ’ và không thêm ‘thô’. |
| `sn4.19:2.9` | *Mameva, samaṇa, sotaṁ, mama saddā …pe…* |  | Này Sa-môn, tai chính là của ta, tiếng là của ta, thức xứ do tai xúc chạm là của ta; | Mở rộng trọn vẹn các đoạn ‘…pe…’ cho cả 4 căn giữa (tai, mũi, lưỡi, thân) đúng theo mẫu mắt (2.7) và ý (2.13). |
| `sn4.19:3.7` | *Taveva, pāpima, jivhā, tava rasā, tava jivhāsamphassaviññāṇāyatanaṁ …pe…* |  | Này Ác ma, lưỡi chính là của ngươi, vị là của ngươi, thức xứ do lưỡi xúc chạm là của ngươi. Và này Ác ma, chỗ nào không có... | Mở rộng trọn vẹn ‘…pe…’ tại 3.7 (lưỡi) và 3.8 (thân) khớp mẫu 3.2/3.4/3.6/3.10; đồng thời khôi phục ‘do mắt xúc chạm’ tại 3.2 và bỏ ‘này Ác ma’ bị chép lặp tại 3.10. |
| `sn4.19:5.2` | *ye vadanti na te ahaṁ;* |  | những ai nói vậy, Ta chẳng phải là họ; | Hiệu đính hai lỗi ngữ pháp lớn của HTMC: (1) ‘ye vadanti na te ahaṁ’ nghĩa là Ta không thuộc nhóm những kẻ nói như thế; (2) ‘jānāhi’ là thức mệnh lệnh (‘hãy biết’), không phải câu hỏi (‘có biết được chăng’). |
| `sn4.19:6.1` | *Atha kho māro pāpimā …pe… tatthevantaradhāyīti.* |  | Rồi Ma vương Ác ma nghĩ rằng: “Thế Tôn biết ta, bậc Thiện Thệ biết ta”, đau khổ, ưu sầu, liền biến mất ngay tại chỗ ấy. | Phục hồi đầy đủ công thức lặp ‘…pe…’ theo nguyên văn sn4.18:5.1 và sn4.20:5.1. |

### SN 4.20 — Kinh Trị Quốc (*Rajjasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.20:1.1` | *Ekaṁ samayaṁ bhagavā kosalesu viharati himavantapadese araññakuṭikāyaṁ.* |  | Một thời, Thế Tôn trú tại xứ Kiều-tát-la, trong một am thất nhỏ nơi rừng thuộc vùng Tuyết Sơn (Himavanta). | R1-15 (ACCEPTED): khử lặp ‘núi’ trước ‘Sơn’. |
| `sn4.20:2.1` | *Atha kho māro pāpimā bhagavato cetasā cetoparivitakkamaññāya yena bhagavā tenupasaṅkami; upa...* |  | Rồi Ma vương Ác ma dùng tâm mình biết được suy tư trong tâm Thế Tôn, liền đi đến chỗ Thế Tôn; sau khi đến, liền nói với Th... | Phục hồi cụm ‘cetasā’ (dùng tâm mình) bị lược ở HTMC, đồng nhất với sn4.1:2.1; lưu ý tránh bẫy lemmatizer ‘ajinaṁ’ (trong kinh là phủ định a-jinaṁ = không chinh phục, không phải ‘da linh dương’) và ‘kāretu’ (mệnh lệnh = hãy trị quốc). |
| `sn4.20:2.4` | *‘kāretu, bhante, bhagavā rajjaṁ, kāretu sugato, rajjaṁ ahanaṁ aghātayaṁ ajinaṁ ajāpayaṁ asoc...* |  | ‘Bạch Thế Tôn, xin Thế Tôn hãy trị quốc; xin bậc Thiện Thệ hãy trị quốc đúng pháp, không giết hại, không khiến người giết ... | Phục hồi đầy đủ câu nhắc lại bị EN Sujato bỏ trống và bị HTMC cắt lược giữa chừng. |
| `sn4.20:2.5` | *“Bhagavatā kho, bhante, cattāro iddhipādā bhāvitā bahulīkatā yānīkatā vatthukatā anuṭṭhitā p...* |  | “Bạch Thế Tôn, bốn thần túc đã được Thế Tôn tu tập, làm cho sung mãn, làm thành cỗ xe, làm thành nền tảng, kiên trì thực h... | Áp dụng thuật ngữ khóa ‘bốn thần túc’ cho ‘cattāro iddhipādā’ (thay vì ‘bốn như ý túc’ ở HTMC). Đồng thời tại 2.6 dịch đúng sandhi ‘panassā’ = ‘pana + assa’ (‘thì núi ấy sẽ trở thành’, tránh bẫy từ điển ‘panassi’). |
| `sn4.20:4.3` | *Upadhiṁ viditvā saṅgoti loke,* |  | Biết sinh y là trói buộc ở đời, | Chuẩn hóa chính tả toàn dân ‘sinh y’ (thay vì phương ngữ ‘sinh y’ trong HTMC), đồng nhất với sn4_b02. |
| `sn4.20:5.2` | *Dutiyo vaggo.* |  | Hết phẩm thứ hai (Dutiyavagga). | Phục hồi trọn vẹn dòng kết Phẩm 2 và 5 dòng kệ Tassuddānaṁ; tên 10 kinh khớp 100% với tiêu đề sn4_b03_final (SN 4.11–4.16) và sn4_b04 (SN 4.17–4.20). |

### SN 4.21 — Kinh Nhiều Vị Tỷ-kheo (*Sambahulasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.21:0.1` | *Saṁyutta Nikāya 4.21* |  | Tương Ưng Bộ Kinh 4.21 | R1-05 (ACCEPTED): bám MS 1-1, khử dấu em-dash ngoài gốc và đồng bộ sn4.22–4.23 / sn4_b03. |
| `sn4.21:0.3` | *Sambahulasutta* | 4.21. Đa Số | Kinh Nhiều Vị Tỷ-kheo (Sambahulasutta) | Khắc phục ký tự lỗi 'Đ' (U+00D0) và dịch rõ nghĩa danh từ 'sambahulā' chỉ nhiều vị Tỷ-kheo (sn4.21:1.3) thay vì 'Đa Số' dễ gây hiểu nhầm ngữ cảnh. |
| `sn4.21:1.2` | *ekaṁ samayaṁ bhagavā sakkesu viharati silāvatiyaṁ.* | Một thời Thế Tôn ở giữa các vị Sakkà, tại Silàvatii | Một thời, Thế Tôn trú giữa người Thích-ca, tại Silāvatī. | Sửa lỗi chính tả số hóa 'Sakkà' và 'Silàvatii' (dấu huyền, lặp hai chữ 'i') trong bản HTMC thành chuẩn 'người Thích-ca' (Sakya) và địa danh Pāli chuẩn dấu phụ Mahāsaṅgīti 'Silāvatī'. Áp dụng tương tự tại sn4.22:1.1. |
| `sn4.21:1.5` | *“daharā bhavanto pabbajitā susū kāḷakesā bhadrena yobbanena samannāgatā paṭhamena vayasā ani...* | —Chư Đại đức xuất gia quá trẻ, niên thiếu, tóc còn đen nhánh, trong tuổi thanh xuân, trong thời trẻ thơ của tuổi đời, không thọ hưởng các dục. | “Chư vị xuất gia khi còn trẻ, tuổi đời còn niên thiếu, tóc còn đen nhánh, đầy đủ tuổi thanh xuân tươi đẹp, ở vào chặng đầu... | Hiệu đính 'bhavanto' thành 'chư vị' (lối xưng hô lịch sự của Bà-la-môn giả dạng, tránh dùng kính ngữ Tăng đoàn 'Chư Đại đức'); dịch sát 'anikkīḷitāvino kāmesu' là 'chưa từng vui chơi thỏa thích trong các dục' (mang nghĩa quá khứ và sắc thái vui đùa/hưởng lạc của √kīḷ) và khôi phục sắc thái 'bhadrena' (tươi đẹp). Áp dụng tương tự tại sn4.21:2.4. |
| `sn4.21:1.12` | *Evaṁ vutte, māro pāpimā sīsaṁ okampetvā jivhaṁ nillāletvā tivisākhaṁ nalāṭe nalāṭikaṁ vuṭṭhā...* | Khi nghe nói vậy, Ác ma cúi đầu, le lưỡi, trên trán hiện ra ba đường nhăn, chống gậy bỏ đi. | Khi nghe nói vậy, Ma vương Ác ma lắc đầu, le lưỡi đưa qua lại, làm nổi lên nếp nhăn ba nhánh trên trán rồi chống gậy bỏ đi. | Hiệu đính động từ 'okampetvā' (lắc đầu tỏ vẻ thất vọng/bất mãn, không phải 'cúi đầu') và diễn đạt đầy đủ nghĩa 'nillāletvā' (le lưỡi đưa qua lại), đồng thời thống nhất 'māro pāpimā' = 'Ma vương Ác ma'. Áp dụng tương tự tại sn4.21:2.12. |
| `sn4.21:2.1` | *Atha kho te bhikkhū yena bhagavā tenupasaṅkamiṁsu; upasaṅkamitvā bhagavantaṁ abhivādetvā eka...* |  | Rồi các Tỷ-kheo ấy đi đến chỗ Thế Tôn; khi đến nơi, đảnh lễ Thế Tôn rồi ngồi xuống một bên. Ngồi xuống một bên, các Tỷ-khe... | R1-10 (ACCEPTED): lược đại từ “họ” cho trang nghiêm, khớp sn4.22:2.1. |
| `sn4.21:4.3` | *Upadhiṁ viditvā saṅgoti loke,* | Sau khi biết sinh y / Là ràng buộc ở đời, | Biết sinh y là ràng buộc ở đời, | Chuẩn hóa chính tả toàn dân 'sinh y' thay vì phương ngữ 'sinh y' theo Hiến pháp v1.1.0-LOCKED; đồng thời dịch 'sikkhe' (sn4.21:4.4) sát thể nguyện cầu (optative) là 'nên học tập' và giữ rõ 'tasseva' ('chính điều đó'). |

### SN 4.22 — Kinh Samiddhi (*Samiddhisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.22:1.4` | *“lābhā vata me, suladdhaṁ vata me,* | “Thật lợi ích cho ta, thật khéo lợi ích cho ta, | “Thật lợi đắc thay cho ta, thật khéo được thay cho ta, | Kiểm chứng hai chuỗi [TM] hơi lệch nhau tại sn4.22:1.4 ('lợi đắc ... khéo lợi đắc') và sn4.22:2.4 ('lợi lạc ... khéo được'), thống nhất trên cả 6 lần lặp (1.4, 1.6, 1.8, 2.4, 2.6, 2.8, và bản phục hồi 3.6) thành 'lợi đắc' (lābhā) và 'khéo được' (suladdhaṁ) sát hai từ gốc Pāli. |
| `sn4.22:1.10` | *Atha kho māro pāpimā āyasmato samiddhissa cetasā cetoparivitakkamaññāya yenāyasmā samiddhi t...* | Ác ma hét lên tiếng hét to lớn, rùng rợn, khiến người ta nghĩ như là quả đất vỡ tung. | Rồi Ma vương Ác ma, bằng tâm mình biết được sự suy tầm trong tâm của Tôn giả Samiddhi, liền đi đến chỗ Tôn giả Samiddhi; s... | Nguyên bản 'saddamakāsi' nghĩa rộng là 'gây ra một tiếng động/âm thanh' (không thu hẹp thành tiếng hét bằng miệng 'hét lên tiếng hét'). Áp dụng tương tự tại sn4.22:2.10 và 3.7. |
| `sn4.22:3.6` | *Dutiyampi kho āyasmato samiddhissa rahogatassa paṭisallīnassa …pe…* | Lần thứ hai, trong khi Tôn giả Samiddhi Thiền tịnh độc cư, tư tưởng sau đây được khởi lên: ... khi…, … và hành trì thiện pháp! ... Ác ma biết được... | Lần thứ hai, trong khi Tôn giả Samiddhi đang ở nơi thanh vắng, thiền tịnh độc cư, tư tưởng này khởi lên trong tâm: “Thật l... | R1-01 MEDIUM (ACCEPTED): sửa đúng cấp ngoặc kép cho độc thoại trong trần thuật ngôi ba. |
| `sn4.22:3.9` | *Atha kho āyasmā samiddhi māraṁ pāpimantaṁ gāthāya ajjhabhāsi:* | Rồi Tôn giả Samiddhi, sau khi biết: “Đây là Ác ma” liền nói lên bài kệ với Ác ma: | Rồi Tôn giả Samiddhi nói kệ với Ma vương Ác ma: | Nguyên bản Mahāsaṅgīti KHÔNG có cụm 'māro ayaṁ pāpimā iti viditvā' ('sau khi biết: Đây là Ác ma'); bản T1 dịch trung thực đúng MS, không thêm chi tiết ngoài văn bản gốc. |
| `sn4.22:4.3` | *Sati paññā ca me buddhā,* | Niệm tuệ ta tăng trưởng, / Tâm tư ta Thiền định. / Dầu Ông tạo sắc gì, / Không làm ta sợ hãi. | niệm và tuệ của ta đã tỉnh thức, | R1-02 MEDIUM (ACCEPTED): bám sát từ nguyên √budh của buddhā trong MS; lưu vết chú giải/dị bản vuddhā. |

### SN 4.23 — Kinh Godhika (*Godhikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.23:1.2` | *ekaṁ samayaṁ bhagavā rājagahe viharati veḷuvane kalandakanivāpe.* | Một thời Thế Tôn trú ở *Rājagaha*, *Veluvana*... tại Kàlasilà. | Một thời, Thế Tôn trú tại thành Vương Xá, trong Trúc Lâm, tại chỗ nuôi dưỡng loài sóc. | Dùng tên quen thuộc chuẩn Hiến pháp cho Rājagaha (thành Vương Xá), Veḷuvana (Trúc Lâm) theo [TM]; sửa lỗi dấu phụ 'Veluvana' và 'Kàlasilà' thành chuẩn Mahāsaṅgīti 'Kāḷasilā' (áp dụng cả ở sn4.23:8.2 và 9.1). |
| `sn4.23:1.4` | *Atha kho āyasmā godhiko appamatto ātāpī pahitatto viharanto sāmayikaṁ cetovimuttiṁ phusi.* | chứng được nhất thời tâm giải thoát. ... [lần 3–5 tỉnh lược] | Rồi Tôn giả Godhika, trú không phóng dật, nhiệt tâm, tinh cần, chứng được nhất thời tâm giải thoát. | Chuẩn hóa chính tả toàn dân 'nhất thời' thay vì phương ngữ 'nhất thời' (HTMC sn4.23:1.4, 1.16) theo Hiến pháp v1.1.0-LOCKED, đồng thời phục hồi đầy đủ 5 phân đoạn rút gọn '…pe…' (1.9–1.13). |
| `sn4.23:3.4` | *pāde vandāmi cakkhuma.* | Dưới chân bậc Pháp nhãn. | con xin đảnh lễ dưới chân bậc Hữu Nhãn. | Nguyên bản chỉ ghi 'cakkhuma' (bậc Hữu Nhãn / bậc Có Mắt), không phải hợp từ 'dhammacakkhu' (Pháp nhãn). |
| `sn4.23:5.2` | *Sāvako sāsane rato;* |  | người đệ tử vui thích trong giáo pháp, | R1-12 (ACCEPTED): bỏ trạng từ “luôn” không có mặt trong MS (khác sadā ở 12.2). |
| `sn4.23:5.3` | *Appattamānaso sekkho,* | Lại không chứng hữu học, / Còn muốn đoạt mạng sống? / Ôi, danh vọng thế gian! | vị hữu học chưa thành tựu sở nguyện, | Sửa hai lỗi dịch nghiêm trọng trong HTMC: (1) 'Appattamānaso sekkho' là 'vị hữu học chưa thành tựu sở nguyện' (không phải 'không chứng hữu học'); (2) 'janesutā' (hô cách jana+suta) là danh hiệu tán thán Đức Phật ('bậc Nổi Danh trong loài người'), không phải câu cảm thán 'Ôi, danh vọng thế gian!'. |
| `sn4.23:5.4` | *Kālaṁ kayirā janesutā”ti.* |  | lại có thể mạng chung, bậc Nổi Danh giữa đời?” | R1-03 MEDIUM (MODIFIED): sát thành ngữ gốc kālaṁ kayirā (mạng chung), bảo toàn janesutā, rút gọn còn 10 âm tiết. |
| `sn4.23:7.1` | *“Evañhi dhīrā kubbanti,* | Của bậc Đại Anh hùng, | “Các bậc kiên trí hành xử như vậy, | R1-13 (ACCEPTED): bỏ tiểu từ khẩu ngữ “đấy” trong kệ trang nghiêm. |
| `sn4.23:9.2` | *Addasā kho bhagavā āyasmantaṁ godhikaṁ dūratova mañcake vivattakkhandhaṁ semānaṁ.* | với hai vai mở rộng (bị thương hay co quắp lại). | Từ đằng xa, Thế Tôn thấy Tôn giả Godhika đang nằm trên chiếc giường với thân mình vặn nghiêng. | Loại bỏ chú giải phỏng đoán trong ngoặc đơn của HTMC khỏi chánh văn; dịch sát 'vivattakkhandhaṁ' là 'với thân mình vặn nghiêng' (giữ trung tính đúng nghĩa đen từ ngữ). |
| `sn4.23:9.3` | *Tena kho pana samayena dhūmāyitattaṁ timirāyitattaṁ gacchateva purimaṁ disaṁ, gacchati pacch...* | ... đi về phía Trên, đi về phía Dưới. | Lúc bấy giờ, một màn khói mù đen tối đang di chuyển về hướng đông, di chuyển về hướng tây, di chuyển về hướng bắc, di chuy... | Phục hồi cụm 'gacchati anudisaṁ' (và di chuyển về các hướng phụ) bị bản HTMC bỏ sót ở cả hai phân đoạn sn4.23:9.3 và sn4.23:10.2. |
| `sn4.23:10.7` | *Atha kho māro pāpimā beluvapaṇḍuvīṇaṁ ādāya yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagav...* | Rồi Ác ma tay cầm đờn thất huyền cầm màu vàng, đi đến Thế Tôn, | Rồi Ma vương Ác ma mang theo cây đàn cầm màu vàng nhạt bằng gỗ bầu nâu (beluva) đi đến chỗ Thế Tôn; sau khi đến, liền nói ... | R1-14 (MODIFIED): thêm tên Việt cho beluva đồng bộ sn4.21:1.4, không chèn * Markdown vào JSON. |

### SN 4.24 — Kinh Bảy Năm Theo Dõi (*Sattavassānubandhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.24:0.2` | *3. Tatiyavagga* |  | 3. Phẩm Thứ Ba (Tatiyavagga) | Bám sát nguyên bản Mahāsaṅgīti ‘3. Tatiyavagga’ (EN Sujato đổi tên thành ‘3. Māra’). Áp dụng nhất quán cho cả sn4.24:0.2 và sn4.25:0.2. |
| `sn4.24:0.3` | *Sattavassānubandhasutta* |  | Kinh Bảy Năm Theo Dõi (Sattavassānubandhasutta) | Phục hồi yếu tố ‘anubandha’ (theo dõi) bị bản HTMC lược khỏi tiêu đề và giữ đúng dấu phụ Pāli MS ‘Sattavassānubandhasutta’. |
| `sn4.24:1.2` | *ekaṁ samayaṁ bhagavā uruvelāyaṁ viharati najjā nerañjarāya tīre ajapālanigrodhe.* |  | Một thời, Thế Tôn trú tại Uruvelā, trên bờ sông Nerañjarā, dưới gốc cây đa của người chăn dê (Ajapālanigrodha). | Sửa lỗi dấu huyền và thiếu dấu phụ của HTMC (‘Uruvelà’, ‘Neranjarà’ -> ‘Uruvelā’, ‘Nerañjarā’) và giữ chính tả liền ‘Ajapālanigrodha’ theo Pāli MS. |
| `sn4.24:1.3` | *Tena kho pana samayena māro pāpimā sattavassāni bhagavantaṁ anubandho hoti otārāpekkho otāra...* |  | Lúc bấy giờ, Ma vương Ác ma đã theo dõi Thế Tôn suốt bảy năm, mong tìm sơ hở nhưng chẳng tìm được sơ hở nào. | Khóa thuật ngữ ‘māro pāpimā’ = ‘Ma vương Ác ma’, số học ‘sattavassāni’ = ‘bảy năm’, và hiệu đính ‘otāra’ = ‘sơ hở / kẽ hở để tấn công’ (bản HTMC dịch ‘lỗi lầm’). |
| `sn4.24:3.3` | *Chetvāna sabbaṁ bhavalobhajappaṁ,* |  | đã chặt đứt mọi tham luyến và khao khát cõi hữu, | R1-01 MEDIUM (ACCEPTED): sửa ‘cầu khẩn’ → ‘khao khát’ cho ‘jappā’ trong bhavalobhajappaṁ. |
| `sn4.24:4.2` | *ye vadanti mamanti ca;* |  | và những ai nói ‘của tôi’; | R1-04 LOW (ACCEPTED): bỏ đại từ thêm ‘đó là’ bám sát mamanti (= mamaṁ + ti). |
| `sn4.24:5.2` | *ye vadanti na te ahaṁ;* |  | những ai nói như vậy chẳng phải là Ta; | R1-05 LOW (ACCEPTED): đồng bộ ‘những ai nói’ với 4.2, bỏ sắc thái gay gắt của ‘kẻ’. |
| `sn4.24:6.2` | *khemaṁ amatagāminaṁ;* |  | an ổn, đưa đến bất tử, | R1-06 LOW (ACCEPTED): bỏ danh từ thêm ‘cảnh giới’ ngoài gốc amatagāminaṁ. |
| `sn4.24:7.1` | *“Amaccudheyyaṁ pucchanti,* |  | “Họ hỏi về cõi không thuộc quyền Tử ma, | Bám sát ‘amaccudheyyaṁ’ (cõi không thuộc quyền Tử ma, khác với ‘nước bất tử’ ở HTMC), khôi phục ‘saccaṁ’ (điều chân thật) và sửa lỗi Unicode ETH ‘Đ’ trong HTMC; dùng chuẩn chính tả toàn dân ‘sinh y’ (thay vì dạng cũ của ‘sinh’). |
| `sn4.24:8.3` | *Atha kho, bhante, sambahulā kumārakā vā kumārikāyo vā tamhā gāmā vā nigamā vā nikkhamitvā ye...* |  | Rồi, bạch Thế Tôn, nhiều bé trai hay bé gái từ ngôi làng ấy hay thị trấn ấy đi ra, đến bên hồ sen đó; sau khi đến, chúng v... | Phục hồi cụm ‘vā nigamā vā’ (hay thị trấn ấy) bị bản HTMC lược bỏ. |
| `sn4.24:8.6` | *Evameva kho, bhante, yāni kānici visūkāyikāni visevitāni vipphanditāni, sabbāni tāni bhagava...* |  | Cũng vậy, bạch Thế Tôn, tất cả những trò quanh co, lắt léo và vùng vẫy ấy của con đều đã bị Thế Tôn chặt đứt, bẻ gãy, đập ... | R1-07 LOW (ACCEPTED): sửa ‘tất cả những … nào’ → ‘tất cả những … ấy’. |
| `sn4.24:10.4` | *nibbijjāpema gotamā”ti.* |  | chán nản thất vọng, ta rời bỏ Gotama.” | Bản HTMC đặt đoạn ‘Atha kho māro pāpimā... kaṭṭhena bhūmiṁ vilikhanto’ ([Vi-n 11]) ở cuối sn4.24, trong khi Mahāsaṅgīti Bilara đặt đoạn đó tại sn4.25:1.1. T1 tuân thủ ranh giới khóa Bilara gốc. |

### SN 4.25 — Kinh Những Người Con Gái Ác Ma (*Māradhītusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn4.25:1.1` | *Atha kho māro pāpimā bhagavato santike imā nibbejanīyā gāthāyo abhāsitvā tamhā ṭhānā apakkam...* |  | Rồi Ma vương Ác ma, sau khi nói lên những bài kệ chán nản thất vọng này trước mặt Thế Tôn, rời khỏi chỗ ấy, ngồi kiết-già ... | R1-09 LOW (ACCEPTED): đổi ‘chán nản’ (maṅkubhūto) → ‘bẽ bàng’ khử lặp trong câu. |
| `sn4.25:1.2` | *Atha kho taṇhā ca arati ca ragā ca māradhītaro yena māro pāpimā tenupasaṅkamiṁsu; upasaṅkami...* |  | Rồi các nàng con gái của Ác ma (Māradhītā) là Khát Ái (Taṇhā), Bất Lạc (Aratī) và Tham Dục (Ragā) đi đến chỗ Ma vương Ác m... | R1-10 LOW (MODIFIED): giữ ‘(Aratī)’ theo khóa dấu phụ Gate 2, đồng bộ ‘các nàng con gái’ 18/18 vị trí. |
| `sn4.25:2.2` | *purisaṁ kaṁ nu socasi;* |  | cha đang sầu muộn vì người đàn ông nào? | Giữ đúng số ít ‘purisaṁ kaṁ’ (người đàn ông nào) và ‘taṁ’ (người ấy); bản HTMC chuyển sang số nhiều ‘họ’. |
| `sn4.25:3.1` | *“Arahaṁ sugato loke,* |  | “Bậc A-la-hán, bậc Thiện Thệ ở đời, | Loại bỏ danh hiệu thêm vào ‘Bậc Chánh Giác’ không có trong nguyên bản Pāli MS ‘Arahaṁ sugato loke’ và thống nhất gạch nối ‘A-la-hán’. Áp dụng đồng nhất tại sn4.25:10.1. |
| `sn4.25:4.3` | *Atha kho bhagavā na manasākāsi, yathā taṁ anuttare upadhisaṅkhaye vimutto.* |  | Nhưng Thế Tôn không tác ý đến, vì Ngài đã giải thoát trong sự đoạn tận vô thượng các sinh y. | Khóa thuật ngữ ‘manasākāsi’ = ‘tác ý’ (thay vì ‘chú ý’) và chuẩn hóa chính tả toàn dân ‘sinh y’ (thay vì phương ngữ dạng cũ của ‘sinh’). Áp dụng đồng nhất xuyên suốt sn4.25:4.3–9.5. |
| `sn4.25:5.3` | *Yannūna mayaṁ ekasataṁ ekasataṁ kumārivaṇṇasataṁ abhinimmineyyāmā”ti.* |  | Hay là chúng ta hãy biến hiện ra mỗi nàng một trăm hình dáng thiếu nữ?” | Phục hồi sắc thái phân phối số học ‘ekasataṁ ekasataṁ’ (‘mỗi nàng một trăm’, tổng ba nàng là ba trăm hình dáng). Bản HTMC lược mất tính phân phối ở 5.3–6.4 và rút xuống số ít ‘một thiếu phụ’ ở 7.4–9.4. |
| `sn4.25:7.1` | *Atha kho taṇhā ca …pe…* |  | Rồi các nàng con gái của Ác ma là Khát Ái, Bất Lạc và Tham Dục lùi sang một bên và bàn tính như sau: | Mở rộng trọn vẹn mọi ‘…pe…’ theo đúng mẫu nguyên văn sn4.25:5.1–6.6, không để rỗng bất kỳ đoạn Bilara nào và giữ nguyên số học ‘mỗi nàng một trăm’. |
| `sn4.25:8.7` | *majjhimitthivaṇṇasataṁ abhinimmineyyāmā”ti.* |  | “Sở thích của đàn ông quả thật cao thấp khác nhau. Hay là chúng ta hãy biến hiện ra mỗi nàng một trăm hình dáng phụ nữ tru... | CẢNH BÁO LỖI IN MS (dq=-1): Nguyên bản Pāli Mahāsaṅgīti tại sn4.25:8.7 có dấu ngoặc kép đóng ‘”’ dư/lệch mà khuyết dấu mở ‘“’ (trong khi các câu rút gọn tương tự tại 7.2, 8.2, 9.2 không in ngoặc). Bản T1 phục hồi đầy đủ câu trích dẫn và cân bằng cặp ngoặc kép ‘“...”’ (diff=0/0 toàn bài). |
| `sn4.25:14.1` | *“Atthassa pattiṁ hadayassa santiṁ,* |  | “Đạt đến mục đích, cõi lòng an tịnh, | R1-15 LOW (ACCEPTED): đổi ‘tâm hồn an tịnh’ → ‘cõi lòng an tịnh’ tránh liên tưởng ‘hồn’. |
| `sn4.25:14.5` | *Sakkhī na sampajjati kenaci me”ti.* |  | Ta chẳng thành tình thân với một ai.” | R1-16 LOW (ACCEPTED): bỏ lặp giới từ ‘với … đối với Ta’ → ‘Ta chẳng thành tình thân với một ai.’. |
| `sn4.25:16.1` | *“Kathaṁvihārībahulodha bhikkhu,* |  | “Ở đây, vị Tỷ-kheo thường an trú như thế nào | Sửa lỗi dịch sai ‘bahulo’ (‘thường xuyên / phần lớn’, không phải ‘nhiều chướng ngại’ như HTMC) và loại bỏ ETH ‘Đ’. Đồng nhất lại ở sn4.25:18.1. |
| `sn4.25:18.3` | *Evaṁ jhāyiṁ bahulaṁ kāmasaññā,* |  | thiền tư thường xuyên như vậy nên các dục tưởng | R1-18 LOW (ACCEPTED): đổi ‘để’ → ‘nên’ cho phù hợp quan hệ nhân–quả câu đáp. |
| `sn4.25:20.1` | *“Acchejja taṇhaṁ gaṇasaṅghacārī,* |  | “Đã cắt đứt khát ái, sống giữa hội chúng Tăng đoàn, | R1-19 LOW (ACCEPTED): viết hoa ‘Tăng đoàn’ theo Hiến pháp. |
| `sn4.25:20.4` | *Acchejja nessati maccurājassa pāran”ti.* |  | giật thoát, đưa họ sang bờ bên kia, vượt khỏi vua Tử thần.” | R1-20 LOW (MODIFIED): sửa ‘của vua Tử thần’ → ‘vượt khỏi vua Tử thần’ tránh hiểu nhầm sở hữu và lặp chữ ‘thoát’. |
| `sn4.25:21.4` | *kā usūyā vijānatan”ti.* |  | sao người có trí lại sinh lòng ganh tỵ?” | R1-03 MEDIUM (ACCEPTED): sửa ‘kẻ có trí’ → ‘người có trí’ cho vijānataṁ. |
| `sn4.25:24.3` | *Khāṇuṁva urasāsajja,* |  | như kẻ lấy ngực đụng vào gốc cây, | Sửa ba lỗi của bản HTMC: ‘khāṇu’ là ‘gốc cây/cọc gỗ’ (không phải ‘lao nhọn’), ‘apetha’ là ‘rời đi/bỏ đi’ (không phải ‘đến’), và sửa đại từ sai giới tính ‘các Ông’ (nói với ba cô con gái Ác ma) thành ‘các ngươi’. |
| `sn4.25:25.4` | *tūlaṁ bhaṭṭhaṁva māluto”ti.* |  | như ngọn gió thổi bay cụm bông rơi.” | Sửa hình ảnh ví dụ ‘tūlaṁ bhaṭṭhaṁva māluto’: ‘tūla’ là ‘cụm bông gòn / chùm tơ bông’ bị gió thổi bay, không phải ‘cây lá rơi rụng’ như bản HTMC; đồng thời khôi phục đúng tên ba nàng ở 25.2 (‘Taṇhā, Aratī, Ragā’). |
| `sn4.25:26.0` | *Tassuddānaṁ* |  | Kệ tóm tắt phẩm này: | Khôi phục trọn vẹn phần kết phẩm, bài kệ tóm tắt ‘Tassuddānaṁ’ và dòng kết ‘Mārasaṁyuttaṁ samattaṁ.’ bị bản HTMC (và EN Sujato ở phần Uddāna) lược mất. |

### SN 5.1 — Kinh Āḷavikā (*Āḷavikāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn5.1:0.1` | *Saṁyutta Nikāya 5.1* |  | Tương Ưng Bộ Kinh 5.1: Tương Ưng Tỷ-kheo-ni (Bhikkhunīsaṁyutta) | R1-01 (MODIFIED): thay ‘—’ bằng ‘:’, giữ phụ đề Bhikkhunīsaṁyutta theo tiền lệ sn2.1:0.1, sn3.1:0.1, sn4.1:0.1. |
| `sn5.1:0.3` | *Āḷavikāsutta* |  | Kinh Āḷavikā (Āḷavikāsutta) | Hiệu đính lỗi chính tả số hóa trong HTMC ‘Alavikhà’ (thiếu dấu trường âm Ā/ā, thiếu dấu uốn lưỡi ḷ, thừa chữ h thành kh, dùng dấu huyền à thay vì ā). |
| `sn5.1:1.2` | *ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati jetavane anāthapiṇḍikassa ārāme.* |  | Một thời, Thế Tôn trú tại Xá-vệ, ở Kỳ Viên, khu vườn của ông Anāthapiṇḍika. | R1-02 (REJECTED): giữ nguyên khóa TM toàn kho SN 1–4, Snp và Hiến pháp v1.1.0-LOCKED. |
| `sn5.1:1.4` | *Sāvatthiyaṁ piṇḍāya caritvā pacchābhattaṁ piṇḍapātapaṭikkantā yena andhavanaṁ tenupasaṅkami ...* |  | Đi khất thực ở Xá-vệ xong, sau bữa ăn, trở về từ buổi khất thực, vị ấy đi đến rừng Andhavana để tìm sự viễn ly. | Chuẩn hóa tên rừng Andhavana (đồng bộ với MN 23, 24, 30, 147 thay vì rút thành ‘rừng Andha’); lược chữ thêm ‘yên tĩnh’ trước ‘viễn ly’ để sát nguyên gốc vivekatthinī. |
| `sn5.1:1.5` | *Atha kho māro pāpimā āḷavikāya bhikkhuniyā bhayaṁ chambhitattaṁ lomahaṁsaṁ uppādetukāmo vive...* |  | Rồi Ma vương Ác ma, muốn làm cho Tỷ-kheo-ni Āḷavikā khởi lên sự sợ hãi, kinh hãi tê cứng, lông tóc dựng ngược, muốn khiến ... | Khóa thuật ngữ SN māro pāpimā = ‘Ma vương Ác ma’ (HTMC lược ‘Ma vương’), phục hồi vế lặp ‘upasaṅkamitvā āḷavikaṁ bhikkhuniṁ’ và giữ đúng thứ tự bhayaṁ (sợ hãi) – chambhitattaṁ (kinh khiếp) – lomahaṁsaṁ (lông tóc dựng ngược). |
| `sn5.1:2.1` | *“Natthi nissaraṇaṁ loke,* |  | “Trong đời không có sự xuất ly, | Loại bỏ ký tự lỗi Unicode ký tự lỗi Unicode ETH (U+00D0) trong HTMC, thay bằng ‘Đ’ chuẩn tiếng Việt. |
| `sn5.1:2.2` | *kiṁ vivekena kāhasi;* |  | nàng sẽ làm gì với viễn ly; | R1-06 MEDIUM (ACCEPTED): khôi phục chủ ngữ ngôi 2 số ít ‘kāhasi’ và bỏ lặp ‘sự ... ly’. |
| `sn5.1:3.2` | *“ko nu khvāyaṁ manusso vā amanusso vā gāthaṁ bhāsatī”ti?* |  | “Ai đây, là người hay không phải người, đang nói bài kệ?” | Giữ thì hiện tại ‘bhāsati’ (đang nói bài kệ) thay vì thì quá khứ ‘đã nói lên’ trong HTMC. |
| `sn5.1:3.4` | *“māro kho ayaṁ pāpimā mama bhayaṁ chambhitattaṁ lomahaṁsaṁ uppādetukāmo vivekamhā cāvetukāmo...* |  | “Đây chính là Ma vương Ác ma, muốn làm cho ta khởi lên sự sợ hãi, kinh hãi tê cứng, lông tóc dựng ngược, muốn khiến ta rơi... | Phục hồi ‘Ma vương Ác ma’ cho ‘māro pāpimā’, giữ thì hiện tại ‘bhāsati’ và lược ‘yên tĩnh’ không có trong nguyên bản. |
| `sn5.1:3.5` | *Atha kho āḷavikā bhikkhunī “māro ayaṁ pāpimā” iti viditvā māraṁ pāpimantaṁ gāthāhi paccabhāsi:* |  | Rồi Tỷ-kheo-ni Āḷavikā, biết rằng: “Đây là Ma vương Ác ma”, liền đáp lại Ma vương Ác ma bằng những bài kệ: | Sửa số ít ‘bài kệ’ của HTMC thành số nhiều ‘những bài kệ’ đúng theo ‘gāthāhi’ (hai bài kệ tiếp sau); phục hồi vế ‘māraṁ pāpimantaṁ’ và chuẩn hóa ‘paccabhāsi’ (đáp lại). |
| `sn5.1:4.2` | *paññāya me suphussitaṁ;* |  | ta đã khéo thể nghiệm bằng trí tuệ; | Chuyển tải rõ tiền tố su- và động từ phusati (‘suphussitaṁ’ = khéo xúc chạm/khéo thể nghiệm trực tiếp) thay vì chỉ ghi gọn ‘chứng’. |
| `sn5.1:4.3` | *Pamattabandhu pāpima,* |  | này Ác ma, bà con của kẻ phóng dật, | R1-08 (ACCEPTED): đưa hô từ lên đầu cho hô cách kép ‘Pamattabandhu pāpima’. |
| `sn5.1:4.4` | *na tvaṁ jānāsi taṁ padaṁ.* |  | ngươi không biết đến trạng thái ấy. | Giữ nguyên câu trần thuật phủ định ‘na tvaṁ jānāsi’ (ngươi không biết) thay vì đổi thành câu hỏi tu từ; dịch ‘padaṁ’ là ‘trạng thái’ (không đồng nhất với ‘dhamma’ = pháp). |
| `sn5.1:5.1` | *Sattisūlūpamā kāmā,* |  | Các dục ví như mũi gươm và cọc nhọn, | Sửa ‘ái dục’ (thường ứng với kāmataṇhā) thành ‘các dục’ (kāmā) và chuyển tải rõ satti (mũi gươm/giáo) và sūla (cọc nhọn/chông). |
| `sn5.1:5.2` | *khandhāsaṁ adhikuṭṭanā;* |  | các uẩn là thớt chém của chúng; | Hiệu đính cú pháp HTMC: đại từ ‘āsaṁ’ (= esaṁ, của chúng) chỉ ‘kāmā’, tức các uẩn là thớt chém (adhikuṭṭanā) của các dục; bỏ chữ thêm ‘đầu’ và sửa ký tự lỗi ‘Đ’. |
| `sn5.1:5.4` | *arati mayha sā ahū”ti.* |  | đối với ta điều ấy đã thành bất lạc.” | R1-09 (ACCEPTED): bỏ danh hóa khô cứng ‘sự’, gọn câu kết kệ. |
| `sn5.1:6.1` | *Atha kho māro pāpimā “jānāti maṁ āḷavikā bhikkhunī”ti dukkhī dummano tatthevantaradhāyīti.* |  | Rồi Ma vương Ác ma nghĩ rằng: “Tỷ-kheo-ni Āḷavikā biết ta”, đau khổ, ưu sầu, liền biến mất ngay tại chỗ ấy. | Phục hồi ‘Ma vương Ác ma’ cho ‘māro pāpimā’, chuẩn hóa dấu phụ ‘Āḷavikā’ và dùng câu khuôn kết ‘đau khổ, ưu sầu, liền biến mất ngay tại chỗ ấy’ đồng bộ SN 4. |

### SN 5.2 — Kinh Somā (*Somāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn5.2:0.3` | *Somāsutta* |  | Kinh Somā (Somāsutta) | Sửa dấu huyền số hóa lỗi ‘Somà’ trong HTMC thành trường âm chuẩn ‘Somā’. |
| `sn5.2:1.3` | *Sāvatthiyaṁ piṇḍāya caritvā pacchābhattaṁ piṇḍapātapaṭikkantā yena andhavanaṁ tenupasaṅkami ...* |  | Đi khất thực ở Xá-vệ xong, sau bữa ăn, trở về từ buổi khất thực, vị ấy đi đến rừng Andhavana để an trú ban ngày. | Dịch ‘divāvihārāya’ là ‘để an trú ban ngày’ nhằm bao hàm cả nghỉ ngơi và hành thiền sau bữa trưa mà không hẹp nghĩa hay thêm chữ; chuẩn hóa ‘rừng Andhavana’. |
| `sn5.2:1.5` | *Atha kho māro pāpimā somāya bhikkhuniyā bhayaṁ chambhitattaṁ lomahaṁsaṁ uppādetukāmo samādhi...* |  | Rồi Ma vương Ác ma, muốn làm cho Tỷ-kheo-ni Somā khởi lên sự sợ hãi, kinh hãi tê cứng, lông tóc dựng ngược, muốn khiến vị ... | Phục hồi ‘Ma vương Ác ma’ cho ‘māro pāpimā’; dịch sát ‘samādhimhā’ là ‘định’ (thay vì ‘Thiền định’). |
| `sn5.2:2.1` | *“Yaṁ taṁ isīhi pattabbaṁ,* |  | “Điều vốn do các bậc ẩn sĩ chứng đạt, | R1-10 MEDIUM (ACCEPTED): chỉnh nghĩa gerundive ‘pattabbaṁ’ và chuẩn hóa ‘isīhi’ = ‘các bậc ẩn sĩ’ (đồng bộ Snp). |
| `sn5.2:2.2` | *ṭhānaṁ durabhisambhavaṁ;* |  | cảnh giới thật khó thành tựu; | R1-11 (ACCEPTED): đổi ‘địa vị’ → ‘cảnh giới’ và bỏ ‘là’ nối đồng vị với 2.1. |
| `sn5.2:2.3` | *Na taṁ dvaṅgulapaññāya,* |  | người nữ với trí tuệ hai ngón tay, | Giữ sát thành ngữ Pāli ‘dvaṅgula’ (hai ngón tay) và cấu trúc phủ định ‘Na taṁ’. |
| `sn5.2:3.5` | *Atha kho somā bhikkhunī “māro ayaṁ pāpimā” iti viditvā māraṁ pāpimantaṁ gāthāhi paccabhāsi:* |  | Rồi Tỷ-kheo-ni Somā, biết rằng: “Đây là Ma vương Ác ma”, liền đáp lại Ma vương Ác ma bằng những bài kệ: | Sửa số ít ‘bài kệ’ thành số nhiều ‘những bài kệ’ theo ‘gāthāhi’ (hai bài kệ tiếp sau); chuẩn hóa ‘Ma vương Ác ma’. |
| `sn5.2:4.1` | *“Itthibhāvo kiṁ kayirā,* |  | “Thân nữ nào làm được gì, | R1-13 MEDIUM (ACCEPTED): tránh false friend ‘nữ tính’, sát ‘itthibhāvo’ và sắc thái nguyện cách ‘kayirā’. |
| `sn5.2:4.3` | *Ñāṇamhi vattamānamhi,* |  | khi trí đang hiện khởi, | R1-14 (ACCEPTED): bỏ sắc thái kỹ thuật ‘vận hành’, phân biệt ‘ñāṇa’ (‘trí’) với ‘paññā’ (2.3). |
| `sn5.2:4.4` | *sammā dhammaṁ vipassato.* |  | nơi người chân chánh quán chiếu Pháp. | R1-15 MEDIUM (ACCEPTED): phục hồi sở hữu cách của ‘vipassato’, tránh nhầm ‘trí’ là chủ ngữ. |
| `sn5.2:5.1` | *Yassa nūna siyā evaṁ,* |  | Người nào có thể nghĩ như vầy: | R1-16 MEDIUM (ACCEPTED): chuẩn cú pháp hô ứng ‘kẻ ấy’ (5.4) và khôi phục nghĩa giả định của nguyện cách ‘siyā’. |
| `sn5.2:5.4` | *Taṁ māro vattumarahatī”ti.* |  | kẻ ấy xứng đáng để Ma vương buông lời.” | Loại bỏ dòng kệ lặp/thêm không có trong nguyên bản Pāli của HTMC (‘Ác ma thật cân xứng.’ biến kệ 4 câu thành 5 câu) và trả đúng danh xưng ‘Ma vương’ (māro) thay vì ‘Ác ma’. |

### SN 5.3 — Kinh Kisāgotamī (*Kisāgotamīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn5.3:0.3` | *Kisāgotamīsutta* |  | Kinh Kisāgotamī (Kisāgotamīsutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn5.3:1.3` | *Sāvatthiyaṁ piṇḍāya caritvā pacchābhattaṁ piṇḍapātapaṭikkantā yena andhavanaṁ tenupasaṅkami,...* |  | Đi khất thực ở Xá-vệ xong, sau bữa ăn, trở về từ buổi khất thực, vị ấy đi đến rừng Andhavana để an trú ban ngày. | R1-05 (ACCEPTED): gọt lặp phân từ ‘upasaṅkamitvā’ của MS, đồng bộ nguyên văn sn5.2:1.3. |
| `sn5.3:2.1` | *“Kiṁ nu tvaṁ mataputtāva,* |  | “Sao nàng lại như kẻ mất con, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn5.3:5.1` | *“Accantaṁ mataputtāmhi,* |  | “Ta đã dứt hẳn cảnh mất con rồi, | R1-01 MEDIUM (MODIFIED): xóa mơ hồ cú pháp ‘mất [con ta]’, cân nhịp 8 âm tiết với 5.2 và sát nghĩa ‘accantaṁ mataputtāmhi’. |
| `sn5.3:5.4` | *na taṁ bhāyāmi āvuso.* |  | và chẳng sợ ông, này Hiền giả. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn5.3:6.1` | *Sabbattha vihatā nandī,* |  | Khắp nơi sự thích thú đã bị diệt trừ, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 5.4 — Kinh Vijayā (*Vijayāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn5.4:1.2` | *Atha kho vijayā bhikkhunī pubbaṇhasamayaṁ nivāsetvā …pe…* |  | Rồi Tỷ-kheo-ni Vijayā vào buổi sáng đắp y … | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn5.4:1.4` | *Atha kho māro pāpimā vijayāya bhikkhuniyā bhayaṁ chambhitattaṁ lomahaṁsaṁ uppādetukāmo samād...* |  | Rồi Ma vương Ác ma, muốn làm cho Tỷ-kheo-ni Vijayā khởi lên sự sợ hãi, kinh hãi tê cứng, lông tóc dựng ngược, muốn khiến v... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn5.4:2.3` | *Pañcaṅgikena turiyena,* |  | với dàn nhạc năm bộ, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn5.4:3.5` | *Atha kho vijayā bhikkhunī “māro ayaṁ pāpimā” iti viditvā māraṁ pāpimantaṁ gāthāhi paccabhāsi:* |  | Rồi Tỷ-kheo-ni Vijayā, biết rằng: “Đây là Ma vương Ác ma”, liền đáp lại Ma vương Ác ma bằng những bài kệ: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn5.4:4.2` | *phoṭṭhabbā ca manoramā;* |  | và các xúc khả ý; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn5.4:4.4` | *māra nāhaṁ tenatthikā.* |  | này Ma vương, ta chẳng cần đến chúng. | R1-07 (ACCEPTED): phân biệt hô cách ‘māra’ (‘Ma vương’) với ‘pāpima’ (‘Ác ma’) đồng bộ sn5.1:4.3 & sn5.2:5.4. |
| `sn5.4:5.1` | *Iminā pūtikāyena,* |  | Với tấm thân hôi thối này, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn5.4:5.2` | *bhindanena pabhaṅgunā;* |  | dễ tan rã, thật mong manh, | R1-08 (ACCEPTED): gọn nhịp câu kệ 6 âm tiết, sát ‘bhindanena pabhaṅgunā’. |
| `sn5.4:5.3` | *Aṭṭīyāmi harāyāmi,* |  | ta nhàm ghét, ta hổ thẹn, | R1-09 (ACCEPTED): ‘harāyāmi’ mang nghĩa hổ thẹn/ghê ngượng trước thân bất tịnh, bỏ sắc thái tủi thân. |
| `sn5.4:6.1` | *Ye ca rūpūpagā sattā,* |  | Còn những chúng sinh đạt đến cõi sắc, | R1-02 MEDIUM (ACCEPTED): chuẩn nghĩa hậu tố ‘-upaga’ (√gam), tránh lặp ‘sinh sinh’ và không thêm ‘luminous’. |

### SN 5.5 — Kinh Uppalavaṇṇā (*Uppalavaṇṇāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn5.5:1.3` | *aññatarasmiṁ supupphitasālarukkhamūle aṭṭhāsi.* |  | và đứng dưới một gốc cây sa-la đang trổ hoa rực rỡ. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn5.5:2.3` | *Na catthi te dutiyā vaṇṇadhātu,* |  | vẻ đẹp của nàng không có ai sánh bằng, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn5.5:2.4` | *Bāle na tvaṁ bhāyasi dhuttakānan”ti.* |  | này nàng khờ, nàng không sợ bọn du đãng sao?” | R1-10 (ACCEPTED): bỏ yếu tố khẩu ngữ ‘cô gái’ thêm ngoài Pāli, sát hô cách giống cái ‘bāle’. |
| `sn5.5:4.2` | *Idhāgatā tādisakā bhaveyyuṁ;* |  | hạng như vậy tụ đến nơi đây, | R1-11 (ACCEPTED): xóa lặp động từ ‘có’ với 4.1, tự nhiên với số đông trăm ngàn. |
| `sn5.5:4.4` | *Na māra bhāyāmi tamekikāpi.* |  | này Ma vương, dù một mình ta vẫn chẳng sợ ông. | R1-12 (ACCEPTED): đồng bộ ‘māra’ = ‘Ma vương’ với sn5.4:4.4 (R1-07) và sn5.2:5.4. |
| `sn5.5:5.2` | *kucchiṁ vā pavisāmi te;* |  | hoặc đi vào trong bụng ông; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn5.5:5.3` | *Pakhumantarikāyampi,* |  | dù ngay giữa hàng mi của ông, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn5.5:6.1` | *Cittasmiṁ vasībhūtāmhi,* |  | Ta đã làm chủ được tâm mình, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn5.5:6.4` | *na taṁ bhāyāmi āvuso”ti.* |  | này Hiền giả, ta chẳng sợ ông.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 5.6 — Kinh Cālā (*Cālāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn5.6:1.6` | *“Jātiṁ khvāhaṁ, āvuso, na rocemī”ti.* |  | “Này Hiền giả, ta không ưa thích sự sinh.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn5.6:2.2` | *jāto kāmāni bhuñjati;* |  | Người đã sinh được hưởng các dục lạc. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn5.6:2.3` | *Ko nu taṁ idamādapayi,* |  | Ai đã dạy nàng điều này: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn5.6:3.3` | *Bandhaṁ vadhaṁ pariklesaṁ,* |  | trói buộc, giết hại, khổ lụy; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn5.6:3.4` | *tasmā jātiṁ na rocaye.* |  | vì vậy ta không ưa thích sự sinh. | R1-13 (ACCEPTED): đọc nguyện cách ‘rocaye’ ở ngôi 1 số ít, lặp motif thẳng từ 1.6 và 2.1. |
| `sn5.6:4.1` | *Buddho dhammamadesesi,* |  | Đức Phật đã thuyết giảng Pháp, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn5.6:5.1` | *Ye ca rūpūpagā sattā,* |  | Còn những chúng sinh đạt đến cõi sắc, | R1-04 MEDIUM (ACCEPTED): đồng bộ hoàn toàn với sn5.4:6.1 (R1-02). |

### SN 5.7 — Kinh Upacālā (*Upacālāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn5.7:0.3` | *Upacālāsutta* |  | Kinh Upacālā (Upacālāsutta) | Hiệu đính dấu huyền số hóa lỗi trong HTMC ‘Upacàlà’ thành trường âm Pāli chuẩn ‘Upacālā’. |
| `sn5.7:1.3` | *aññatarasmiṁ rukkhamūle divāvihāraṁ nisīdi.* |  | ngồi dưới một gốc cây để an trú ban ngày. | R1-02 LOW (ACCEPTED): bỏ ‘và’ không có trong MS, không che khuất phần khất thực bị lược bởi ‘…pe…’. |
| `sn5.7:1.4` | *Atha kho māro pāpimā yena upacālā bhikkhunī tenupasaṅkami; upasaṅkamitvā upacālaṁ bhikkhuniṁ...* |  | Rồi Ma vương Ác ma đi đến chỗ Tỷ-kheo-ni Upacālā; sau khi đến, nói với Tỷ-kheo-ni Upacālā rằng: | R1-05 LOW (REJECTED): giữ khóa TM toàn kho SN 4 & SN 5 (‘Ma vương Ác ma’ tại 12 đoạn trong lô). |
| `sn5.7:1.5` | *“kattha nu tvaṁ, bhikkhuni, uppajjitukāmā”ti?* |  | “Này Tỷ-kheo-ni, nàng muốn tái sinh ở đâu?” | Chuẩn hóa chính tả toàn dân ‘tái sinh’ (thay ‘tái sinh’), đổi dấu gạch ngang thoại sang ngoặc kép cong “...” khớp nguyên bản MS. |
| `sn5.7:2.4` | *ye devā vasavattino;* |  | và chư Thiên cõi Tha Hóa Tự Tại; | Kế thừa TM và bản đồ danh từ riêng v1.1.0-LOCKED (chuyển chữ hoa đầu dòng sang chữ thường để nối tiếp câu kệ); lưu ý ‘vasavattino’ là cách nói rút gọn của Paranimmitavasavattī. |
| `sn5.7:2.6` | *ratiṁ paccanubhossasī”ti.* |  | nàng sẽ được hưởng niềm vui thích.” | Dịch sát ‘ratiṁ’ là ‘niềm vui thích’ (không đồng nhất với ‘sukha’ = an lạc) và bỏ dòng thêm ‘Rồi Nàng được tái sinh’ không có trong MS. |
| `sn5.7:3.5` | *Kāmabandhanabaddhā te,* |  | họ bị dây dục trói buộc, | R1-06 LOW (ACCEPTED): bỏ lặp từ ‘trói’, giữ đủ nghĩa kāmabandhanabaddhā, gọn nhịp kệ. |
| `sn5.7:3.6` | *enti māravasaṁ puna.* |  | lại đi vào quyền lực của Ma vương. | Giữ đúng ngôi thứ ba ‘māravasaṁ’ (quyền lực của Ma vương) theo MS Pāli, không đổi sang ngôi thứ hai như bản Anh của Sujato. |
| `sn5.7:4.2` | *sabbo loko padhūpito;* |  | toàn thể thế giới đều nghi ngút khói; | Dịch sát ‘padhūpito’ (phủ khói, nghi ngút khói; ngữ căn dhūp) thay vì ‘hỏa thiêu’ làm trùng nghĩa lửa cháy ở câu 4.1 và 4.3. |
| `sn5.7:5.1` | *Akampitaṁ apajjalitaṁ,* |  | Không rung động, không cháy bùng, | Phục hồi ‘apajjalitaṁ’ (không cháy bùng, đối xứng với ‘pajjālito’ ở 4.3); HTMC lặp ý ‘không rung, không dao động’. Giữ đúng trật tự 4 dòng kệ MS (không đảo thứ tự như Sujato). |
| `sn5.7:5.2` | *aputhujjanasevitaṁ;* |  | không phải nơi kẻ phàm phu lui tới; | Dịch đúng từ ghép ‘a-puthujjana-sevitaṁ’ (không do kẻ phàm phu lui tới/thân cận), bỏ chữ ‘hệ lụy’ diễn giải thêm trong HTMC và khóa thuật ngữ ‘kẻ phàm phu’. |

### SN 5.8 — Kinh Sīsupacālā (*Sīsupacālāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn5.8:0.3` | *Sīsupacālāsutta* |  | Kinh Sīsupacālā (Sīsupacālāsutta) | Hiệu đính chính tả số hóa HTMC ‘Sisupacàlà’ thành chuẩn MS ‘Sīsupacālā’ (ī dài, u ngắn, ā dài). |
| `sn5.8:1.3` | *aññatarasmiṁ rukkhamūle divāvihāraṁ nisīdi.* |  | ngồi dưới một gốc cây để an trú ban ngày. | R1-03 LOW (ACCEPTED): bỏ ‘và’ không có trong MS, đồng bộ R1-02. |
| `sn5.8:1.5` | *“kassa nu tvaṁ, bhikkhuni, pāsaṇḍaṁ rocesī”ti?* |  | “Này Tỷ-kheo-ni, nàng tán thành giáo phái của ai?” | Dịch ‘pāsaṇḍaṁ’ là ‘giáo phái’ (trung tính theo văn cảnh đối thoại) và ‘rocesi’ là ‘tán thành’; bỏ chữ ‘không’ thừa cuối câu khiến HTMC lệch nghĩa câu hỏi nghi vấn ‘kassa’ (của ai). |
| `sn5.8:2.4` | *Kimiva carasi momūhā”ti.* |  | sao nàng sống như kẻ mê muội vậy?” | R1-07 LOW (MODIFIED): đổi ‘bước đi’ → ‘sống’ sát ‘carasi’ khi đang ngồi thiền; lược ‘lại’ tránh lặp với 2.3. |
| `sn5.8:3.1` | *“Ito bahiddhā pāsaṇḍā,* |  | “Những kẻ theo các giáo phái bên ngoài giáo pháp này, | R1-01 MEDIUM (MODIFIED): làm rõ ‘ito bahiddhā’ đồng bộ dn10:1.30.5 & dn21:2.7.3; bỏ ngoặc vuông ‘[…]’. |
| `sn5.8:3.4` | *te dhammassa akovidā.* |  | họ không thông hiểu Pháp. | Sửa lỗi ngữ pháp trọng yếu trong HTMC: đại từ chủ cách số nhiều ‘te’ chỉ các giáo phái ngoại đạo (không phải ngôi thứ nhất ‘ta’), và ‘akovidā’ nghĩa là không thông hiểu Pháp. |
| `sn5.8:4.1` | *Atthi sakyakule jāto,* |  | Có vị sinh ra trong dòng họ Thích-ca, | Áp dụng quy chuẩn ‘Thích-ca’ (Sakya), ‘sinh’ (thay dạng cũ của ‘sinh’), ‘Đ’ (thay ký tự lỗi ‘Đ’), và giữ ‘Đức Phật’ ở câu 4.2 đúng nơi gốc là ‘buddho’. |
| `sn5.8:5.2` | *sabbaṁ passati cakkhumā;* |  | Bậc Hữu nhãn nhìn thấy tất cả; | Dịch sát ‘cakkhumā’ là ‘Bậc Hữu nhãn’ (tránh lẫn với thuật ngữ khóa cứng ‘dhammacakkhu’ = Pháp nhãn như trong HTMC). |
| `sn5.8:5.3` | *Sabbakammakkhayaṁ patto,* |  | đã đạt đến sự diệt tận mọi nghiệp, | Kế thừa chính xác cụm từ TM (hạ chữ đầu dòng cho liền mạch mệnh đề sau dấu chấm phẩy). |
| `sn5.8:5.4` | *vimutto upadhisaṅkhaye;* |  | giải thoát khi sinh y đoạn tận; | Chuẩn hóa chính tả ‘sinh y’ (thay ‘sinh y’) và giữ đúng cấu trúc định vị cách ‘upadhisaṅkhaye’ (khi sinh y đoạn tận). |
| `sn5.8:5.5` | *So mayhaṁ bhagavā satthā,* |  | Thế Tôn ấy là bậc Đạo sư của ta, | Tuân thủ khóa thuật ngữ ‘bhagavā’ = ‘Thế Tôn’ và sửa ký tự lỗi ‘Đ’. |

### SN 5.9 — Kinh Selā (*Selāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn5.9:0.3` | *Selāsutta* |  | Kinh Selā (Selāsutta) | Sửa dấu huyền số hóa ‘Selà’ trong HTMC thành trường âm chuẩn ‘Selā’. |
| `sn5.9:1.3` | *aññatarasmiṁ rukkhamūle divāvihāraṁ nisīdi.* |  | ngồi dưới một gốc cây để an trú ban ngày. | R1-04 LOW (ACCEPTED): bỏ ‘và’ không có trong MS, đồng bộ R1-02 và R1-03. |
| `sn5.9:1.4` | *Atha kho māro pāpimā selāya bhikkhuniyā bhayaṁ chambhitattaṁ lomahaṁsaṁ uppādetukāmo …pe…* |  | Rồi Ma vương Ác ma, muốn làm cho Tỷ-kheo-ni Selā khởi lên sự sợ hãi, kinh hãi tê cứng, lông tóc dựng ngược … | R1-08 LOW (REJECTED): giữ khóa TM ‘kinh hãi tê cứng’ (sn4_b01 R1-09, sn5_b01 R1-05, tm_matches.json). |
| `sn5.9:2.1` | *“Kenidaṁ pakataṁ bimbaṁ,* |  | “Hình hài này do ai tạo tác, | Hiệu đính lỗi dịch nghĩa trọng yếu trong HTMC: ‘bimbaṁ’ nghĩa là hình ảnh/hình hài/hình nộm (thân xác), không phải ‘bong bóng’ (bubbuḷa). Giữ đúng 4 dòng kệ MS (HTMC tách thành 6 dòng). |
| `sn5.9:2.4` | *kvanu bimbaṁ nirujjhatī”ti.* |  | hình hài này ở đâu đoạn diệt?” | R1-09 LOW (ACCEPTED): giữ song hành tuyệt đối ‘Kvanu bimbaṁ ... / kvanu bimbaṁ ...’ với sn5.9:2.3. |
| `sn5.9:3.4` | *“māro kho ayaṁ pāpimā mama bhayaṁ chambhitattaṁ lomahaṁsaṁ uppādetukāmo samādhimhā cāvetukām...* |  | “Đây chính là Ma vương Ác ma, muốn làm cho ta khởi lên sự sợ hãi, kinh hãi tê cứng, lông tóc dựng ngược, muốn khiến ta rơi... | Kế thừa TM, sửa lỗi dấu ngoặc mở ngược và ký tự ‘Đ’ trong HTMC, giữ thì hiện tại ‘bhāsati’ và khóa ‘Ma vương Ác ma’. |
| `sn5.9:4.2` | *nayidaṁ parakataṁ aghaṁ;* |  | nỗi khổ này không phải do kẻ khác làm; | Dịch sát ‘aghaṁ’ (nỗi khổ/khốn khổ) thay vì diễn giải ‘Sự vật bạc phước’ và giữ đúng thứ tự dòng 4.1–4.2. |
| `sn5.9:4.3` | *Hetuṁ paṭicca sambhūtaṁ,* |  | do nương vào nhân mà sinh khởi, | Dịch chặt chẽ ‘hetuṁ’ số ít là ‘nhân’ và ‘paṭicca’ là ‘nương vào’ (không tự thêm ‘duyên quy tụ’); đồng nhất ở 4.4, 6.3, 6.4. |

### SN 5.10 — Kinh Vajirā (*Vajirāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn5.10:0.3` | *Vajirāsutta* |  | Kinh Vajirā (Vajirāsutta) | Sửa dấu huyền số hóa ‘Vajirà’ trong HTMC thành trường âm chuẩn ‘Vajirā’. |
| `sn5.10:1.3` | *Sāvatthiyaṁ piṇḍāya caritvā pacchābhattaṁ piṇḍapātapaṭikkantā yena andhavanaṁ tenupasaṅkami ...* |  | Đi khất thực ở Xá-vệ xong, sau bữa ăn, trở về từ buổi khất thực, vị ấy đi đến rừng Andhavana để an trú ban ngày. | Kế thừa nguyên văn TM, chuẩn hóa ‘Xá-vệ’, ‘rừng Andhavana’ và ‘an trú ban ngày’ đồng bộ SN 5.2. |
| `sn5.10:2.1` | *“Kenāyaṁ pakato satto,* |  | “Chúng sinh này do ai tạo tác, | Thống nhất ‘satto’ = ‘chúng sinh’ xuyên suốt cả câu hỏi của Ma vương (2.1–2.4) lẫn câu đáp của Vajirā (4.1, 4.4, 5.4), loại bỏ chữ thêm ‘Được sinh’ và tách dòng thừa (HTMC biến 4 câu kệ thành 6 câu). |
| `sn5.10:2.4` | *kuvaṁ satto nirujjhatī”ti.* |  | chúng sinh này ở đâu đoạn diệt?” | R1-10 LOW (ACCEPTED): giữ song hành tuyệt đối ‘Kuvaṁ satto ... / kuvaṁ satto ...’ với sn5.10:2.3. |
| `sn5.10:4.1` | *“Kiṁ nu sattoti paccesi,* |  | “Sao ngươi lại tin rằng có ‘chúng sinh’? | Dịch đúng động từ ‘paccesi’ (tin tưởng/giả định/chấp nhận rằng) thay vì ‘nói hoài’ trong HTMC; giữ dấu ngoặc đơn cong ‘chúng sinh’ tương ứng tiểu từ trích dẫn ‘-ti’. |
| `sn5.10:4.2` | *māra diṭṭhigataṁ nu te;* |  | Này Ma vương, đó là kiến chấp của ngươi chăng? | Trả đúng hô ngữ ‘māra’ = ‘Ma vương’ (không phải ‘pāpima’ = Ác ma) và khóa thuật ngữ ‘diṭṭhigataṁ’ = ‘kiến chấp’. |
| `sn5.10:4.3` | *Suddhasaṅkhārapuñjoyaṁ,* |  | Đây thuần là một khối các hành, | Hiệu đính sai lệch giáo lý nghiêm trọng trong HTMC: câu 4.3–4.4 khẳng định đây chỉ thuần một khối các hành và phủ định tuyệt đối ‘nayidha sattupalabbhati’ (ở đây không tìm thấy chúng sinh nào), trái ngược hoàn toàn với câu dịch nhầm ‘Chúng sinh được hình thành’. |
| `sn5.10:5.3` | *Evaṁ khandhesu santesu,* |  | cũng vậy, khi các uẩn hiện hữu, | Dịch đúng cấu trúc định vị cách tuyệt đối ‘khandhesu santesu’ (khi các uẩn hiện hữu), phân biệt rõ với ‘aṅgasambhārā’ (sự tập hợp các bộ phận) ở câu 5.1. |
| `sn5.10:6.1` | *Dukkhameva hi sambhoti,* |  | Thật vậy, chỉ có khổ sinh khởi, | R1-12 LOW (ACCEPTED): giữ sắc thái khẳng định trang nghiêm của tiểu từ ‘hi’. |
| `sn5.10:6.2` | *dukkhaṁ tiṭṭhati veti ca;* |  | khổ tồn tại rồi tan biến; | Phân biệt rõ ‘veti’ (vi + i: tan biến/tàn lụi) ở câu 6.2 với ‘nirujjhati’ (đoạn diệt) ở câu 6.4. |
| `sn5.10:8.0` | *Tassuddānaṁ* |  | Kệ tóm tắt phẩm này: | Phục hồi đầy đủ dòng kết phẩm (7.2), kệ tóm tắt (8.0–8.5, kế thừa TM tại 8.0 và chuẩn hóa đủ dấu phụ Pāli cho cả 10 vị Tỷ-kheo-ni kể cả Sīsupacālā u ngắn) và dòng kết Tương Ưng Tỷ-kheo-ni (8.6). |

### SN 6.1 — Kinh Phạm Thiên Thỉnh Cầu (*Brahmāyācanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn6.1:0.1` | *Saṁyutta Nikāya 6.1* |  | Tương Ưng Bộ Kinh 6.1: Tương Ưng Phạm Thiên (Brahmasaṁyutta) | R1-02 (MODIFIED): thay ‘—’ bằng ‘:’, giữ phụ đề Brahmasaṁyutta theo tiền lệ sn2.1:0.1, sn3.1:0.1, sn4.1:0.1, sn5.1:0.1. |
| `sn6.1:0.2` | *1. Paṭhamavagga* |  | 1. Phẩm Thứ Nhất (Paṭhamavagga) | Giữ tên phẩm kèm chính tả Pāli Mahāsaṅgīti ‘Paṭhamavagga’. |
| `sn6.1:1.2` | *ekaṁ samayaṁ bhagavā uruvelāyaṁ viharati najjā nerañjarāya tīre ajapālanigrodhamūle paṭhamāb...* |  | Một thời, Thế Tôn trú tại Uruvelā, trên bờ sông Nerañjarā, dưới gốc cây đa của người chăn dê (Ajapālanigrodha), khi vừa mớ... | Sửa dấu huyền lỗi số hóa trong HTMC (‘Uruvelà’, ‘Neranjarà’) sang chính tả MS chuẩn (‘Uruvelā’, ‘Nerañjarā’, ‘Ajapālanigrodha’), đồng bộ [TM]. |
| `sn6.1:1.5` | *Ālayarāmā kho panāyaṁ pajā ālayaratā ālayasammuditā.* |  | Thế nhưng quần chúng này lại ưa thích ái luyến, say mê ái luyến, hoan hỷ trong ái luyến. | Phân biệt ‘ālaya’ (sự bám víu, ái luyến) với ‘kāma’ (ái dục), đồng bộ [TM]. |
| `sn6.1:1.6` | *Ālayarāmāya kho pana pajāya ālayaratāya ālayasammuditāya duddasaṁ idaṁ ṭhānaṁ yadidaṁ idappa...* |  | Đối với quần chúng ưa thích ái luyến, say mê ái luyến, hoan hỷ trong ái luyến, thật khó thấy được sự lý này, đó là tính y ... | Phục hồi vế lặp ‘Ālayarāmāya… ālayasammuditāya’, chuẩn hóa ‘tính’ thay vì ‘tánh’ và khóa thuật ngữ ‘Duyên khởi’, đồng bộ [TM]. |
| `sn6.1:1.7` | *Idampi kho ṭhānaṁ duddasaṁ yadidaṁ sabbasaṅkhārasamatho sabbūpadhipaṭinissaggo taṇhākkhayo v...* |  | Và sự lý này cũng thật khó thấy, đó là sự lắng dịu của tất cả các hành, sự buông bỏ tất cả các sinh y, sự đoạn tận khát ái... | Sửa phương ngữ ‘sinh y’ thành ‘sinh y’ và khóa ‘các hành’, ‘khát ái’, ‘Niết-bàn’, đồng bộ [TM]. |
| `sn6.1:1.9` | *Apissu bhagavantaṁ imā anacchariyā gāthāyo paṭibhaṁsu pubbe assutapubbā:* |  | Rồi những bài kệ tự nhiên khởi lên này, trước đây chưa từng được nghe, đã hiện ra nơi Thế Tôn: | Hiệu đính đảo nghĩa tiền tố phủ định: ‘anacchariyā’ (na + acchariya = tự nhiên khởi lên, không phải kỳ diệu/phi thường), tránh dịch nhầm thành ‘vi diệu’ như HTMC; dịch đúng ‘paṭibhaṁsu’ (đã hiện ra/khởi lên nơi tâm). |
| `sn6.1:3.4` | *tamokhandhena āvuṭā”ti.* |  | Bởi bị khối tối tăm che phủ.” | Dịch sát ‘tamokhandhena’ (khối tối tăm) thay vì đổi sang thuật ngữ ‘vô minh’ (avijjā), đồng bộ [TM] và đổi ngoặc đơn sang ngoặc kép cong. |
| `sn6.1:4.1` | *Itiha bhagavato paṭisañcikkhato appossukkatāya cittaṁ namati, no dhammadesanāya.* |  | Như vậy, khi Thế Tôn suy xét như thế, tâm Ngài hướng về ít bận tâm, không hướng về việc thuyết Pháp. | Đồng bộ cách dịch ‘appossukkatāya’ là ‘ít bận tâm’ (appa + ussukka) nhất quán với MN 26 (mn26_b02). |
| `sn6.1:5.2` | *“nassati vata bho loko, vinassati vata bho loko, yatra hi nāma tathāgatassa arahato sammāsam...* |  | “Ôi chao, thế gian này sẽ bị hủy diệt mất rồi, thế gian này sẽ bị diệt vong mất rồi! Khi mà tâm của Như Lai, bậc A-la-hán,... | Loại ký tự ETH lỗi ‘Đ’ trong HTMC, giữ khóa thuật ngữ ‘Như Lai’, ‘A-la-hán’, ‘Chánh Đẳng Giác’, và dịch thán từ ‘vata bho’ + liên từ ‘yatra hi nāma’. |
| `sn6.1:6.1` | *“Pāturahosi magadhesu pubbe,* |  | “Thuở trước, tại xứ Ma-kiệt-đà từng hiện ra, | Áp dụng bản đồ danh từ riêng Hiến pháp v1.1.0-LOCKED: ‘Magadha’ -> ‘Ma-kiệt-đà’. |
| `sn6.1:7.6` | *Avekkhassu jātijarābhibhūtaṁ.* |  | đang bị sinh và già khuất phục. | Phục hồi động từ mệnh lệnh ‘avekkhassu’ (hãy nhìn xuống) bị lược trong [TM] và thống nhất chính tả ‘sinh’. |
| `sn6.1:9.2` | *Addasā kho bhagavā buddhacakkhunā lokaṁ volokento satte apparajakkhe mahārajakkhe tikkhindri...* |  | Khi dùng Phật nhãn quán xét thế gian, Thế Tôn thấy có những chúng sinh ít bụi trần nơi mắt, nhiều bụi trần nơi mắt; có hạn... | Hiệu đính HTMC: (1) ‘paralokavajjabhayadassāvine’ là một hợp từ (thấy nỗi sợ hãi về lỗi lầm liên hệ đời sau), không tách làm hai mệnh đề rời; (2) phục hồi vế phủ định ‘appekacce na paralokavajjabhayadassāvine viharante’ bị HTMC lược mất. |
| `sn6.1:10.1` | *“Apārutā tesaṁ amatassa dvārā,* |  | “Các cánh cửa Bất tử đã mở rộng cho những ai, | R1-04 (ACCEPTED): phản ánh số nhiều ‘dvārā’ đối chiếu với ‘dvāraṁ’ (6.3), giữ nguyên khóa TM tại sn6.1:10.2. |
| `sn6.1:10.2` | *Ye sotavanto pamuñcantu saddhaṁ;* |  | Có tai để nghe, hãy khởi phát lòng tin; | Sửa lỗi nghiêm trọng của HTMC: ‘pamuñcantu saddhaṁ’ nghĩa là hãy khởi phát/trao gửi lòng tin (saddhā), hoàn toàn không phải ‘giải thoát tà tín’; đồng bộ [TM]. |
| `sn6.1:10.3` | *Vihiṁsasaññī paguṇaṁ na bhāsiṁ,* |  | Vì nghĩ đến sự phiền nhọc, Ta đã không thuyết giảng điều đã thuần thục, | Sửa đảo ngược thì và phủ định của HTMC: ‘na bhāsiṁ’ là thì quá khứ phủ định (Ta đã không thuyết giảng), không phải thì tương lai khẳng định (‘Ta sẽ có thuyết giảng’); đồng bộ [TM]. |
| `sn6.1:11.1` | *Atha kho brahmā sahampati “katāvakāso khomhi bhagavatā dhammadesanāyā”ti bhagavantaṁ abhivād...* |  | Rồi Phạm thiên Sahampati nghĩ rằng: “Ta đã được Thế Tôn chấp thuận cơ hội thuyết Pháp”, liền đảnh lễ Thế Tôn, đi nhiễu qua... | Hiệu đính chủ-bị động: ‘bhagavatā’ là tác nhân ở biến cách dụng cụ (bởi Thế Tôn), nghĩa là ‘Ta đã được Thế Tôn ban/chấp thuận cơ hội thuyết Pháp’, khác bản HTMC dịch đảo chủ thể (‘Ta đã tạo ra cơ hội cho Thế Tôn’). |

### SN 6.2 — Kinh Cung Kính (*Gāravasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn6.2:1.4` | *“dukkhaṁ kho agāravo viharati appatisso, kaṁ nu khvāhaṁ samaṇaṁ vā brāhmaṇaṁ vā sakkatvā gar...* |  | “Sống không có cung kính, không có sự kính thuận thật là khổ; vậy Ta nên cung kính, tôn trọng và sống y chỉ vào vị Sa-môn ... | R1-05 (ACCEPTED): đổi ‘sự vâng lời’ → ‘sự kính thuận’ sát nghĩa gốc và sắc thái Spk của ‘appatisso’. |
| `sn6.2:2.3` | *Na kho panāhaṁ passāmi sadevake loke samārake sabrahmake sassamaṇabrāhmaṇiyā pajāya sadevama...* |  | Thế nhưng, Ta không thấy trong thế giới này cùng với chư Thiên, Ma vương và Phạm thiên, trong quần chúng này cùng với các ... | Phục hồi ‘Bà-la-môn’ bị lược trong HTMC (‘sassamaṇabrāhmaṇiyā’), chuẩn hóa ‘samārake’ -> ‘Ma vương’ thay vì ‘Ác ma’, và diễn đạt đúng so sánh hơn ‘sīlasampannataraṁ’. |
| `sn6.2:7.4` | *Yepi te, bhante, ahesuṁ atītamaddhānaṁ arahanto sammāsambuddhā, tepi bhagavanto dhammaññeva ...* |  | Bạch Thế Tôn, những bậc A-la-hán, Chánh Đẳng Giác từng có mặt trong thời quá khứ, chư Thế Tôn ấy cũng đều cung kính, tôn t... | Bỏ chữ thêm trong ngoặc ‘(Chánh)’ của HTMC vì gốc Pāli là ‘dhammaññeva’ (= dhammaṁ + eva, chính Pháp), phân biệt rõ với ‘saddhamma’ (Chánh pháp) trong bài kệ tiếp sau; sửa ‘Đ’ lỗi. |
| `sn6.2:8.1` | *“Ye ca atītā sambuddhā,* |  | “Chư vị Chánh Giác thời quá khứ, | Phân biệt từ nguyên ‘sambuddhā’ (Chánh Giác) ở câu 8.1/8.3 với ‘buddhā’ (chư Phật) ở câu 8.2. |
| `sn6.2:9.4` | *esā buddhāna dhammatā.* |  | đó là pháp tính của chư Phật. | Dịch chuẩn ‘dhammatā’ là ‘pháp tính’ (chính tả toàn dân ‘tính’) và loại ký tự lỗi ‘Đ’. |
| `sn6.2:10.2` | *mahattamabhikaṅkhatā;* |  | và khát khao sự vĩ đại; | Dịch sát ‘mahattaṁ’ là ‘sự vĩ đại’ thay vì ‘Đại nhân’ (mahāpurisa); loại bỏ ký tự lỗi ‘Đ’. |

### SN 6.3 — Kinh Brahmadeva (*Brahmadevasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn6.3:0.3` | *Brahmadevasutta* |  | Kinh Brahmadeva (Brahmadevasutta) | Hiệu đính tiêu đề HTMC ghi chung chung ‘Phạm Thiên’ làm mất tên riêng vị Tỷ-kheo Brahmadeva. |
| `sn6.3:1.2` | *ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati jetavane anāthapiṇḍikassa ārāme.* |  | Một thời, Thế Tôn trú tại Xá-vệ, ở Kỳ Viên, khu vườn của ông Anāthapiṇḍika. | R1-06 (REJECTED): giữ nguyên khóa TM ‘ông Anāthapiṇḍika’ khớp SN 1–5, Snp và Hiến pháp v1.1.0-LOCKED. |
| `sn6.3:3.1` | *Atha kho āyasmā brahmadevo pubbaṇhasamayaṁ nivāsetvā pattacīvaramādāya sāvatthiṁ piṇḍāya pāv...* |  | Rồi Tôn giả Brahmadeva vào buổi sáng đắp y, cầm y bát, đi vào Xá-vệ để khất thực. | R1-07 (MODIFIED): bỏ lặp chữ ‘y’, tránh ‘nội y’, đồng bộ ‘đắp y, cầm y bát,’ theo sn5.1:1.3 và sn5.2:1.2. |
| `sn6.3:5.3` | *Akiñcano bhikkhu anaññaposī,* |  | vị Tỷ-kheo không sở hữu, không nuôi dưỡng ai khác, | Thống nhất thuật ngữ khóa cứng ‘bhikkhu’ = ‘Tỷ-kheo’ theo Hiến pháp v1.1.0-LOCKED (cả ở sn6.3:5.3 và sn6.3:8.3). |
| `sn6.3:6.1` | *Āhuneyyo vedagu bhāvitatto,* |  | Bậc đáng thọ lãnh lễ hiến cúng, đạt cùng tột trí tuệ, tự thân khéo tu tập, | Sửa HTMC: ‘vedagū’ trong kinh Phật chỉ bậc đạt cùng tột trí tuệ (không bó hẹp ở ‘Thánh điển’ Vệ-đà); ‘bhāvitatto’ là tự thân khéo tu tập (không có chữ ‘các căn’ = indriya). |
| `sn6.3:6.4` | *Ghāsesanaṁ iriyati sītibhūto.* |  | bậc đã thanh lương ấy đi tìm vật thực. | R1-08 (ACCEPTED): lược danh từ giải nghĩa thêm ‘phiền não’, dịch ‘sītibhūto’ là ‘bậc đã thanh lương ấy’. |
| `sn6.3:7.2` | *Santo vidhūmo anigho nirāso;* |  | tịch tịnh, không khói mờ, không ưu não, không kỳ vọng; | Sửa lỗi nghiêm trọng của HTMC làm mất tiền tố phủ định ở ‘anigho’ (‘não phiền’ thay vì ‘không ưu não/không khổ hại’); giữ hình ảnh gốc ‘vidhūmo’ (không khói mờ). |
| `sn6.3:7.3` | *Nikkhittadaṇḍo tasathāvaresu,* |  | đã buông bỏ gậy gộc đối với mọi chúng sinh run rẩy và đứng yên, | Dịch sát ‘tasathāvaresu’ (chúng sinh run rẩy/di động và đứng yên/bất động) và bỏ ký tự lỗi ‘Đ’. |
| `sn6.3:9.4` | *Disvā muniṁ brāhmaṇi oghatiṇṇanti.* |  | sau khi đã thấy bậc hiền sĩ vượt qua bộc lưu, này nữ Bà-la-môn.” | Khép dấu ngoặc kép lời Phạm thiên Sahampati đúng tại kết thúc ‘oghatiṇṇanti’ (ngôi mệnh lệnh ‘karohi’ và hô cách ‘brāhmaṇi’); đoạn kệ 10.1–10.4 là lời trần thuật ngôi thứ ba (‘patiṭṭhapesi’, ‘akāsi’, danh cách ‘brāhmaṇī’), dù Mahāsaṅgīti đặt dấu ” tại 10.4. |
| `sn6.3:10.4` | *Disvā muniṁ brāhmaṇī oghatiṇṇan”ti.* |  | vị nữ Bà-la-môn ấy, sau khi thấy bậc hiền sĩ vượt qua bộc lưu. | R1-09 (MODIFIED): giữ ngoại lệ đóng ngoặc kép tại sn6.3:9.4 (khác MS 10.4), mượt hóa ‘vị nữ Bà-la-môn ấy,’ và lược ‘chính’. |

### SN 6.4 — Kinh Phạm Thiên Baka (*Bakabrahmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn6.4:1.4` | *“idaṁ niccaṁ, idaṁ dhuvaṁ, idaṁ sassataṁ, idaṁ kevalaṁ, idaṁ acavanadhammaṁ, idañhi na jāyat...* |  | “Đây là thường, đây là bền vững, đây là thường còn, đây là toàn vẹn, đây là pháp không hoại diệt; quả thật nơi đây không s... | Chỉnh lỗi Unicode ‘Đ’ và phương ngữ dạng cũ của ‘sinh’ thành ‘Đ’ và ‘sinh’; chuẩn hóa ‘acavanadhammaṁ’ (không diệt mất), ‘upapajjati’ (tái sinh, không phải ‘khởi’), ‘kevalaṁ’ (toàn vẹn), ‘sassataṁ’ (thường còn), và ‘uttari nissaraṇaṁ’ (sự xuất ly vượt hơn, phân biệt với vimutti = giải thoát). |
| `sn6.4:2.3` | *Disvāna bhagavantaṁ etadavoca:* |  | Trông thấy vậy, vị ấy nói với Thế Tôn như sau: | Không áp dụng [TM] ‘Trông thấy vậy, Tôn giả bạch Thế Tôn:’ vì chủ thể ở đây là Phạm thiên Baka chứ không phải vị Tỷ-kheo. |
| `sn6.4:2.4` | *“ehi kho, mārisa, svāgataṁ te, mārisa.* |  | “Hãy đến đây, thưa bậc Tôn quý! Chào mừng Ngài đến, thưa bậc Tôn quý! | Thống nhất khóa thuật ngữ ‘mārisa’ = ‘thưa bậc Tôn quý’ (khác với ‘āvuso’ = ‘này Hiền giả’); sửa lỗi ký tự ‘Đ’. |
| `sn6.4:2.5` | *Cirassaṁ kho, mārisa, imaṁ pariyāyamakāsi yadidaṁ idhāgamanāya.* |  | Đã lâu rồi, thưa bậc Tôn quý, Ngài mới tạo dịp này, tức là việc đi đến nơi đây. | Hiệu đính [TM] ‘này hiền giả’ thành ‘thưa bậc Tôn quý’ để khớp nhất quán với khóa thuật ngữ ‘mārisa’. |
| `sn6.4:3.3` | *Yatra hi nāma aniccaṁyeva samānaṁ niccanti vakkhati, adhuvaṁyeva samānaṁ dhuvanti vakkhati, ...* |  | Sao ông ấy lại có thể nói điều vốn vô thường là ‘thường’, điều vốn không bền vững là ‘bền vững’, điều vốn không thường còn... | R1-08 (LOW, ACCEPTED): Bổ sung chủ ngữ ‘ông ấy’ (‘Sao ông ấy lại có thể nói...’) và đổi dấu chấm cuối câu thành dấu chấm than ‘!’ để thể hiện đúng sắc thái kinh ngạc của ‘yatra hi nāma’. |
| `sn6.4:4.1` | *“Dvāsattati gotama puññakammā,* |  | “Này Gotama, bảy mươi hai người tạo nghiệp phước chúng tôi, | Ghi rõ con số chuẩn nguyên bản Pāli ‘dvāsattati’ = 72 (‘bảy mươi hai’), diễn tả đúng danh từ chủ thể ‘puññakammā’ (người tạo nghiệp phước). |
| `sn6.4:4.3` | *Ayamantimā vedagū brahmupapatti,* |  | đây là lần tái sinh làm Phạm thiên cuối cùng, hỡi bậc thông đạt tri thức, | R1-09 (LOW, MODIFIED): Chỉnh gọn sang ‘hỡi bậc thông đạt tri thức,’ sát định nghĩa dict_lookup (‘one who has attained the highest knowledge’) và Bhikkhu Sujato (‘O knowledge master’), đồng thời tránh pha từ ‘minh’ vốn gần ‘vijjā’ hơn ‘veda’. |
| `sn6.4:5.3` | *Sataṁ sahassānaṁ nirabbudānaṁ,* |  | một trăm ngàn nirabbuda, | R1-10 (LOW, REJECTED): Tệp JSON kinh văn thuần UTF-8 tuyệt đối cấm thẻ HTML (<i>) và không dùng markdown/ngoặc vuông bình giải trong câu kinh (khớp tiền lệ snp3.10:12.1 để dạng chữ thuần ‘Nirabbuda’). Giữ nguyên ‘một trăm ngàn nirabbuda,’ và t... |
| `sn6.4:6.1` | *“Anantadassī bhagavāhamasmi,* |  | “Ta là bậc Thế Tôn có tầm nhìn vô tận, | Sửa lỗi chuyển đổi chủ ngữ của HTMC: nguyên bản là ‘ahaṁ asmi’ (tôi là), tức Baka tự xưng mình là ‘bhagavā’ có tầm nhìn vô tận để thách thức Đức Phật. |
| `sn6.4:8.1` | *Yaṁ eṇikūlasmiṁ janaṁ gahītaṁ,* |  | Thuở tại bờ sông Eṇī, khi người dân bị bắt giữ, | Giữ địa danh Pāli chuẩn ‘Eṇī’ theo Hiến pháp v1.1.0-LOCKED (eṇī nghĩa gốc là loài nai/sơn dương). |
| `sn6.4:8.2` | *Amocayī gayhakaṁ nīyamānaṁ;* |  | ông đã giải thoát họ khi đang bị dẫn đi làm tù binh; | R1-11 (LOW, ACCEPTED): Chỉnh thành ‘ông đã giải thoát họ khi đang bị dẫn đi làm tù binh;’ để nối trực tiếp ‘họ’ với ‘người dân bị bắt giữ’ ở 8.1, hết hẳn lặp chữ ‘giải’ và sát nghĩa ‘gayhakaṁ’ (tù binh/người bị bắt làm nô lệ). |
| `sn6.4:9.1` | *Gaṅgāya sotasmiṁ gahītanāvaṁ,* |  | Trên dòng sông Hằng, khi một chiếc thuyền bị giữ chặt | R1-12 (LOW, ACCEPTED): Chỉnh tự nhiên thành ‘Trên dòng sông Hằng, khi một chiếc thuyền bị giữ chặt’. |
| `sn6.4:9.2` | *Luddena nāgena manussakamyā;* |  | bởi con long xà hung dữ vì thèm ăn thịt người, | R1-13 (LOW, ACCEPTED): Đổi thành ‘vì thèm ăn thịt người,’ khớp Sujato (‘desiring human flesh’) và HTMC (‘muốn nuốt sống loài Người’). |
| `sn6.4:9.3` | *Pamocayittha balasā pasayha,* |  | ông đã dùng sức mạnh trấn áp mà giải thoát chiếc thuyền ấy; | R1-14 (LOW, ACCEPTED): Đổi thành ‘trấn áp’ (‘ông đã dùng sức mạnh trấn áp mà giải thoát chiếc thuyền ấy;’) hợp ngữ cảnh khuất phục loài long xà. |
| `sn6.4:10.1` | *Kappo ca te baddhacaro ahosiṁ,* |  | Và Ta từng là Kappa, người tùy tùng thân cận của ông, | Dịch sát ‘baddhacaro’ (người tùy tùng/người hầu cận theo sát); ở câu 10.2 phục hồi nghĩa ‘vatinaṁ’ (giữ trọn hạnh nguyện) bị HTMC lược. |
| `sn6.4:10.2` | *Sambuddhimantaṁ vatinaṁ amaññi;* |  | ông từng nghĩ Ta là người sáng suốt và giữ trọn hạnh nguyện; | R1-15 (LOW, REJECTED): Đã đối chiếu chéo ngữ pháp Pāli (‘amaññi’ = aorist ngôi 2 số ít), Bhikkhu Sujato (‘You thought he was intelligent and loyal’), HTMC và câu chuyện tiền thân Kesava Jātaka (Ja 346): Baka (đạo sĩ Kesava) xem đệ tử Kappa (Bồ... |
| `sn6.4:11.4` | *Obhāsayaṁ tiṭṭhati brahmalokan”ti.* |  | đang tỏa sáng chiếu rọi khắp cõi Phạm thiên.” | Hiệu đính cú pháp hiện tại phân từ kết hợp trợ động từ ‘obhāsayaṁ tiṭṭhati’ (= đang tỏa sáng chiếu rọi), tránh tách nhầm thành ‘an trú Phạm thiên giới’. |

### SN 6.5 — Kinh Một Vị Phạm Thiên (*Aññatarabrahmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn6.5:0.3` | *Aññatarabrahmasutta* |  | Kinh Một Vị Phạm Thiên (Aññatarabrahmasutta) | Bám sát tựa đề gốc Mahāsaṅgīti ‘Aññatarabrahmasutta’ thay vì tựa ‘Tà Kiến Khác’ của HTMC. |
| `sn6.5:1.5` | *Atha kho bhagavā tassa brahmuno upari vehāsaṁ pallaṅkena nisīdi tejodhātuṁ samāpajjitvā.* |  | Rồi Thế Tôn nhập vào hỏa giới, ngồi kiết-già giữa hư không phía trên vị Phạm thiên ấy. | Dịch sát thuật ngữ thiền định ‘tejodhātuṁ samāpajjitvā’ (nhập vào hỏa giới) thay vì diễn giải ‘toàn thân phun lửa’ của HTMC; đồng bộ cho cả 4 đại đệ tử. |
| `sn6.5:2.4` | *Disvāna—seyyathāpi nāma balavā puriso samiñjitaṁ vā bāhaṁ pasāreyya, pasāritaṁ vā bāhaṁ sami...* |  | Trông thấy vậy—cũng ví như người lực sĩ duỗi cánh tay đang co lại, hay co lại cánh tay đang duỗi ra; cũng vậy—Tôn giả biến... | R1-03 (MEDIUM, ACCEPTED): Đổi ‘Ngài’ thành ‘Tôn giả’ để xác định rõ chủ ngữ là Tôn giả Đại Mục-kiền-liên (tránh bê khuôn từ sn6.4:2.1). |
| `sn6.5:3.1` | *Atha kho āyasmato mahākassapassa etadahosi:* |  | Rồi Tôn giả Mahākassapa nghĩ như sau: | R1-16 (LOW, REJECTED): Kiểm kê toàn kho *_final.json đã nghiệm thu xác nhận tuyệt đối: ‘Mahākassapa’ 46/46 lượt (‘Đại Ca-diếp’: 0), ‘Mahākappina’ 1/1 lượt (‘Kiếp-tân-na’: 0), ‘Anuruddha’ 198/198 lượt (‘A-na-luật’: 0); trong khi Hiến pháp v1.1.... |
| `sn6.5:3.4` | *disvāna—seyyathāpi nāma balavā puriso …pe… evameva—jetavane antarahito tasmiṁ brahmaloke pāt...* |  | trông thấy vậy—cũng ví như người lực sĩ…; cũng vậy—Tôn giả biến mất ở Kỳ Viên và hiện ra ở cõi Phạm thiên ấy. | R1-04 (MEDIUM, ACCEPTED): Đổi ‘Ngài’ thành ‘Tôn giả’ đồng bộ với sn6.5:2.4. |
| `sn6.5:4.5` | *evameva—jetavane antarahito tasmiṁ brahmaloke pāturahosi.* |  | cũng vậy—Tôn giả biến mất ở Kỳ Viên và hiện ra ở cõi Phạm thiên ấy. | R1-05 (MEDIUM, ACCEPTED): Đổi ‘Ngài’ thành ‘Tôn giả’ đồng bộ với sn6.5:2.4 và 3.4. |
| `sn6.5:9.7` | *“atthi nu kho, mārisa moggallāna, aññepi tassa bhagavato sāvakā evaṁmahiddhikā evaṁmahānubhāvā;* |  | “Thưa bậc Tôn quý Mục-kiền-liên, còn có những đệ tử nào khác của Thế Tôn ấy cũng có đại thần lực, đại uy lực như vậy, | Dịch đầy đủ sn6.5:9.7–9.8 khớp 1–1 nguyên bản Pāli MS (EN Sujato để trống); dùng khóa ‘mārisa’ = ‘thưa bậc Tôn quý’ và ‘Mục-kiền-liên’ đồng bộ Hiến pháp. |
| `sn6.5:10.1` | *“Tevijjā iddhipattā ca,* |  | “Những bậc đạt ba minh và thành tựu thần thông, | Phân tách rõ hai phẩm tính nối bằng liên từ ‘ca’ (‘tevijjā’ = đạt ba minh, ‘iddhipattā’ = thành tựu thần thông) thay vì gộp ‘ba minh thần lực’. |

### SN 6.6 — Kinh Phạm Thiên Giới (*Brahmalokasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn6.6:0.3` | *Brahmalokasutta* |  | Kinh Phạm Thiên Giới (Brahmalokasutta) | Bám sát tựa đề gốc Mahāsaṅgīti ‘Brahmalokasutta’ thay vì tựa ‘Phóng Dật’ của HTMC. |
| `sn6.6:1.3` | *Atha kho subrahmā ca paccekabrahmā suddhāvāso ca paccekabrahmā yena bhagavā tenupasaṅkamiṁsu...* |  | Rồi Độc giác Phạm thiên Subrahmā và Độc giác Phạm thiên Suddhāvāsa đi đến chỗ Thế Tôn; sau khi đến, mỗi vị đứng tựa bên mộ... | Chuẩn hóa chính tả Pāli MS ‘Subrahmā’ và ‘Suddhāvāsa’ (HTMC ghi sai dấu huyền/thiếu trường âm ‘Subrahmà’, ‘Suddhavàsa’); dịch rõ ‘paccekabrahmā’ = ‘Độc giác Phạm thiên’. |
| `sn6.6:2.3` | *“handa kuto nu tumhe, mārisā, āgacchathā”ti?* |  | “Này, thưa các tôn hữu, chư vị từ đâu đi đến đây?” | R1-20 (LOW, ACCEPTED): Kết hợp R1-18 viết lại trôi chảy: ‘“Này, thưa các tôn hữu, chư vị từ đâu đi đến đây?”’. |
| `sn6.6:3.1` | *Evaṁ vutto, kho so brahmā taṁ vacanaṁ anadhivāsento sahassakkhattuṁ attānaṁ abhinimminitvā s...* |  | Khi được nói như vậy, vị Phạm thiên ấy không chịu đón nhận lời nói kia, bèn hóa hiện ra một ngàn tự thân, rồi nói với Độc ... | Giữ đúng số học ‘sahassakkhattuṁ’ = ‘một ngàn lần’ (và sửa ‘anadhivāsento’ = không chịu đón nhận, thay vì nhẹ hơn là ‘không để ý’). |
| `sn6.6:4.1` | *Atha kho subrahmā paccekabrahmā dvisahassakkhattuṁ attānaṁ abhinimminitvā taṁ brahmānaṁ etad...* |  | Rồi Độc giác Phạm thiên Subrahmā hóa hiện ra hai ngàn tự thân, rồi nói với vị Phạm thiên ấy như sau: | Giữ đúng số học ‘dvisahassakkhattuṁ’ = ‘hai ngàn lần’ và chính tả Pāli MS ‘Subrahmā’. |
| `sn6.6:5.1` | *“Tayo supaṇṇā caturo ca haṁsā,* |  | “Ba trăm chim kim sí điểu, bốn trăm thiên nga, | R1-01 (HIGH, MODIFIED): Bác bỏ phương án hạ xuống ‘Ba... bốn...’ và bác bỏ việc chèn ngoặc vuông chú thích phá vỡ câu kệ (theo quy ước toàn kho *_final.json không nhúng ghi chú trong câu kinh). Giữ nguyên ‘Ba trăm chim kim sí điểu, bốn trăm thi... |
| `sn6.6:6.3` | *Rūpe raṇaṁ disvā sadā pavedhitaṁ,* |  | thấy nơi sắc sự xung đột luôn dao động, | R1-23 (LOW, ACCEPTED): Bỏ liên từ ‘nhưng’ và chỉnh thành ‘thấy nơi sắc sự xung đột luôn dao động,’ ở 6.3, nối tự nhiên với ‘cho nên bậc trí tuệ không thích thú nơi sắc.”’ ở 6.4 (giữ đúng dấu nối ‘tasmā’ và ‘sumedho’ = bậc trí tuệ). |
| `sn6.6:6.4` | *Tasmā na rūpe ramatī sumedho”ti.* |  | cho nên bậc trí tuệ không thích thú nơi sắc.” | Hiệu đính lỗi nghiêm trọng trong HTMC: ‘sumedho’ = ‘bậc trí tuệ’ (su + medhā), không phải ‘Bậc Thiện Thệ’ (sugata). |

### SN 6.7 — Kinh Kokālika (1) (*Kokālikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn6.7:0.3` | *Kokālikasutta* |  | Kinh Kokālika (Kokālikasutta) | Kinh Kokālika thứ nhất trong Phẩm 1 (Paṭhamavagga), phân biệt với sn6.10 cũng mang tựa Kokālikasutta. |
| `sn6.7:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên ở Xá-vệ. | Đồng bộ quy chuẩn SN đã khóa tại sn1_b01_final.json và bản đồ danh từ riêng v1.1.0-LOCKED (Sāvatthī -> Xá-vệ). |
| `sn6.7:1.3` | *Atha kho subrahmā ca paccekabrahmā suddhāvāso ca paccekabrahmā yena bhagavā tenupasaṅkamiṁsu...* |  | Rồi Phạm thiên độc lập Subrahmā và Phạm thiên độc lập Suddhāvāsa đi đến chỗ Thế Tôn; sau khi đến, mỗi vị đứng dựa vào một ... | Dịch ‘paccekabrahmā’ là ‘Phạm thiên độc lập’ (sát nghĩa gốc và tương ứng Bodhi/Sujato, tránh nhầm lẫn với Phật Độc Giác khi dùng Hán-Việt ‘Bích-chi Phạm thiên’); hiệu đính dấu phụ ‘Subrahmà’, ‘Suddhavàsa’ thành ‘Subrahmā’, ‘Suddhāvāsa’. |
| `sn6.7:2.1` | *“Appameyyaṁ paminanto,* |  | “Đo lường bậc chẳng thể đo lường, | Khôi phục cấu trúc 4 pāda 1–1 (HTMC nhân đôi thành 8 dòng kệ); giữ thuật ngữ khóa ‘puthujjana’ = ‘kẻ phàm phu’ và dịch sát ‘nivutaṁ’ = ‘bị che lấp’. |

### SN 6.8 — Kinh Katamodakatissa (*Katamodakatissasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn6.8:0.3` | *Katamodakatissasutta* |  | Kinh Katamodakatissa (Katamodakatissasutta) | Giữ đúng chính tả nguyên bản Pāli Mahāsaṅgīti ‘Katamodakatissa’ (khác dị bản ‘Katamorakatissaka’ ở EN Sujato và bản rút gọn ‘Tissaka’ của HTMC). |
| `sn6.8:1.4` | *Atha kho suddhāvāso paccekabrahmā katamodakatissakaṁ bhikkhuṁ ārabbha bhagavato santike imaṁ...* |  | Rồi Phạm thiên độc lập Suddhāvāsa nói bài kệ này về Tỷ-kheo Katamodakatissaka trước mặt Thế Tôn: | Hiệu đính lỗi nghiêm trọng trong HTMC: HTMC ghi nhầm người nói là ‘Subrahmà’ (chép lại từ SN 6.7), trong khi nguyên bản Pāli MS là ‘suddhāvāso paccekabrahmā’ (Suddhāvāsa). Đồng thời giữ đúng chính tả MS trong thân kinh là ‘Katamodakatissaka’. |
| `sn6.8:2.4` | *Nivutaṁ taṁ maññe akissavan”ti.* |  | Ta nghĩ đó là kẻ vô trí bị che lấp.” | Theo Chú giải Sāratthappakāsinī (Spk), ‘akissava’ chỉ người thiếu trí tuệ (‘nippañña’); dịch ‘kẻ vô trí’ đồng bộ nhịp điệu với ‘kẻ phàm phu’ ở sn6.7:2.4. |

### SN 6.9 — Kinh Phạm Thiên Turū (*Turūbrahmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn6.9:0.3` | *Turūbrahmasutta* |  | Kinh Phạm Thiên Turū (Turūbrahmasutta) | Giữ đúng chính tả Pāli Mahāsaṅgīti ‘Turū’ tại sn6.9:0.3, sn6.9:1.3, sn6.9:1.7 và sn6.10:11.4 (khác dị bản ‘Tudu’ ở HTMC và EN Sujato). |
| `sn6.9:1.4` | *“pasādehi, kokālika, sāriputtamoggallānesu cittaṁ.* |  | “Này Kokālika, hãy khởi tâm tịnh tín đối với Xá-lợi-phất và Mục-kiền-liên. | Dịch chuẩn ‘pasādehi cittaṁ’ (từ pa+√sad) = ‘khởi tâm tịnh tín’ và giữ đúng ‘Mục-kiền-liên’ (hợp từ sāriputtamoggallānesu không có tiền tố ‘mahā-’, nhất quán với snp_b19_final.json). |
| `sn6.9:1.8` | *“Nanu tvaṁ, āvuso, bhagavatā anāgāmī byākato, atha kiñcarahi idhāgato?* |  | “Này Hiền giả, chẳng phải ông đã được Thế Tôn tuyên bố là bậc Bất lai rồi sao? Vậy sao nay ông lại đến đây? | R1-09 (ACCEPTED): tránh sắc thái tiên tri thành Phật của 'thọ ký', sát nghĩa 'byākato'. |
| `sn6.9:1.9` | *Passa, yāvañca te idaṁ aparaddhan”ti.* |  | Hãy xem việc này của ông lầm lạc đến chừng nào!” | R1-10 (ACCEPTED): khôi phục đại từ chỉ định 'idaṁ' ('việc này'). |
| `sn6.9:4.3` | *Sabbassāpi sahāpi attanā,* |  | Dẫu mất tất cả lẫn thân mình, | Khôi phục chính xác bài kệ 5 dòng theo MS và TM (snp_b19_final.json); loại bỏ diễn giải lệch trong HTMC (‘Do tự mình gây nên cho tự ngã’, ‘chư Phật’ không có trong gốc Pāli); lưu ý dị bản so sánh ‘mahantataro’ (sn6.9:4.4) vs ‘mahantaro’ (sn6.10:9.4). |
| `sn6.9:5.1` | *Sataṁ sahassānaṁ nirabbudānaṁ,* |  | Một trăm ngàn thời Nirabbuda, | Bảo toàn trung thực mặt chữ Pāli MS và kế thừa nguyên vẹn TM (snp_b19_final.json), khôi phục tên đơn vị ‘Nirabbuda’ và ‘Abbuda’ bị HTMC lược bỏ và không áp đặt phép nhân diễn giải kiểu Sujato. Chú giải Spk/Mp hiểu cấu trúc này là 100.000 nirabbuda + 36 nirabbuda + 5 abbuda (= 100.036 nirabbuda và 5 abbuda). |

### SN 6.10 — Kinh Kokālika (2) (*Kokālikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn6.10:1.8` | *“kiñcāpi me, bhante, bhagavā saddhāyiko paccayiko; atha kho pāpicchāva bhante, sāriputtamogg...* |  | “Bạch Thế Tôn, dẫu đối với con, Thế Tôn là bậc đáng tin, đáng tin cậy, nhưng bạch Thế Tôn, Xá-lợi-phất và Mục-kiền-liên qu... | Bảo toàn đại từ ‘me’ (đối với con), cả hai từ hô gọi ‘bhante’ và nhấn mạnh ‘pāpicchāva’ (quả thật có ác dục) theo đúng nguyên bản MS. |
| `sn6.10:1.13` | *“kiñcāpi …pe… icchānaṁ vasaṁ gatā”ti.* |  | “Dẫu … rơi vào quyền lực của các ác dục.” | Giữ đúng dấu tỉnh lược ‘…’ tương ứng ‘…pe…’ trong MS tại sn6.10:1.13 và sn6.10:1.15–1.16, bảo toàn cân bằng ngoặc cong ‘“...”’ xuyên suốt hai câu. |
| `sn6.10:2.3` | *Sāsapamattiyo hutvā muggamattiyo ahesuṁ, muggamattiyo hutvā kalāyamattiyo ahesuṁ, kalāyamatt...* |  | Từ bằng hạt cải, chúng lớn lên bằng hạt đậu xanh; từ bằng hạt đậu xanh, chúng lớn lên bằng hạt đậu gà; từ bằng hạt đậu gà,... | R1-04 (MODIFIED): làm rõ loài táo ta/jujube để bảo toàn chuỗi 8 nấc kích thước tăng dần; không chèn chú thích thực vật vào chính văn. |
| `sn6.10:4.2` | *“imaṁ, bhikkhave, rattiṁ brahmā sahampati abhikkantāya rattiyā abhikkantavaṇṇo kevalakappaṁ ...* |  | “Này các Tỷ-kheo, đêm qua, khi trời đã về khuya, Phạm thiên Sahampati với dung sắc thù thắng chói sáng toàn bộ Kỳ Viên, đi... | R1-06 (ACCEPTED): bỏ lặp từ 'đêm' và sát nghĩa 'abhikkantāya rattiyā'. |
| `sn6.10:4.5` | *Idamavoca, bhikkhave, brahmā sahampati, idaṁ vatvā maṁ abhivādetvā padakkhiṇaṁ katvā tatthev...* |  | Này các Tỷ-kheo, Phạm thiên Sahampati đã nói như vậy; nói xong, vị ấy đảnh lễ Ta, đi nhiễu quanh, giữ phía hữu hướng về Ta... | R1-11 (MODIFIED): đồng bộ sn6.10:2.1, 3.5 và sn1.1:3.4. |
| `sn6.10:6.1` | *“Seyyathāpi, bhikkhu vīsatikhāriko kosalako tilavāho. Tato puriso vassasatassa vassasatassa ...* |  | “Ví như, này Tỷ-kheo, có một xe mè chứa hai mươi hộc (khārī) theo chuẩn nước Kiều-tát-la; cứ sau mỗi một trăm năm, có ngườ... | Chuẩn hóa ‘vīsatikhāriko kosalako tilavāho’ = ‘xe mè hai mươi hộc (khārī) theo chuẩn nước Kiều-tát-la’ (không phải ‘bao hột đậu mè nặng’); sửa lỗi chính tả HTMC ‘Abhuda’ -> ‘Abbuda’; giữ rõ cấu trúc so sánh ‘na tveva eko abbudo nirayo’. |
| `sn6.10:6.9` | *Seyyathāpi, bhikkhu, vīsati sogandhikā nirayā, evameko uppalanirayo.* |  | Ví như, này Tỷ-kheo, hai mươi địa ngục Sogandhika bằng một địa ngục Uppala. | Kiểm chứng đầy đủ chuỗi 9 bậc cấp số nhân 20 lần (20 Abbuda = 1 Nirabbuda ... 20 Puṇḍarika = 1 Paduma). Giữ nguyên chính tả MS ‘Uppala’ (khác ‘Uppalaka’ ở Snp 3.10) và ‘Puṇḍarika’ (nguyên âm i ngắn trong MS, khác ‘Puṇḍarīka’ ở Snp 3.10/HTMC); giữ tên Pāli ‘Paduma’ đồng bộ TM (nghĩa Việt: Kumuda = sen vàng, Sogandhika = sen thơm/súng trắng, Uppala = sen/súng xanh, Puṇḍarika = sen trắng, Paduma = sen hồng). |
| `sn6.10:11.1` | *Āyācanaṁ gāravo brahmadevo,* |  | Thỉnh Cầu, Cung Kính, Brahmadeva, | Khôi phục trọn vẹn dòng kết phẩm ‘Paṭhamo vaggo.’ (sn6.10:10.5) và 4 dòng kệ tóm tắt (sn6.10:11.1–11.4) bị cả HTMC lẫn EN Sujato lược bỏ. Ghi chú: ‘Pamāda’ ứng với sn6.6 (Brahmalokasutta, vị Phạm thiên sống phóng dật). |
| `sn6.10:11.2` | *Bako ca brahmā aparā ca diṭṭhi;* |  | Phạm thiên Baka và một kinh Tà Kiến khác; | R1-14 (MODIFIED): đồng bộ đối xứng với sn6.10:11.4 ('một kinh Kokālika khác.'). |

### SN 6.11 — Kinh Sanaṅkumāra (*Sanaṅkumārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn6.11:0.3` | *Sanaṅkumārasutta* |  | Kinh Sanaṅkumāra (Sanaṅkumārasutta) | Hiệu đính chính tả Pāli MS ‘Sanaṅkumāra’ (có dấu chấm dưới ṅ, thay cho ‘Sanankumāra’ ở HTMC) và loại bỏ ký tự ‘Đ’ (U+00D0). |
| `sn6.11:1.1` | *Evaṁ me sutaṁ—* |  | Tôi đã nghe như vầy: | Kế thừa TM khóa cứng cho câu mở đầu kinh điển theo Hiến pháp v1.1.0-LOCKED. |
| `sn6.11:1.2` | *ekaṁ samayaṁ bhagavā rājagahe viharati sappinītīre.* |  | Một thời, Thế Tôn trú tại thành Vương Xá, trên bờ sông Sappinī. | Áp dụng bản đồ danh từ riêng v1.1.0-LOCKED: ‘Rājagaha’ -> ‘thành Vương Xá’, giữ nguyên chính tả Pāli MS có dấu phụ ‘Sappinī’. |
| `sn6.11:2.1` | *“Khattiyo seṭṭho janetasmiṁ,* |  | “Sát-đế-lỵ là tối thắng giữa những người này, | F02 (ACCEPTED): khôi phục đại từ chỉ định 'etasmiṁ' trong 'janetasmiṁ'. |
| `sn6.11:2.2` | *ye gottapaṭisārino;* |  | những ai nương tựa vào dòng tộc; | F03 (MODIFIED): khôi phục đại từ quan hệ 'ye' ('những ai'), bỏ chữ diễn giải 'làm chuẩn mực' và tránh lặp giới từ với 2.1. |
| `sn6.11:2.3` | *Vijjācaraṇasampanno,* |  | Còn bậc đầy đủ Minh và Hạnh, | F05 (ACCEPTED): thống nhất viết hoa chữ cái đầu pāda 3 (giữ nguyên lời văn TM). |
| `sn6.11:3.3` | *Atha kho brahmā sanaṅkumāro “samanuñño me satthā”ti bhagavantaṁ abhivādetvā padakkhiṇaṁ katv...* |  | Rồi Phạm thiên Sanaṅkumāra nghĩ rằng: “Bậc Đạo Sư đã tán thành ta”, liền đảnh lễ Thế Tôn, đi nhiễu quanh, giữ phía hữu hướ... | T2-SYNC-01: đồng bộ khuôn mẫu 'padakkhiṇaṁ katvā' với sn6_b03 (sn6.10:2.1, 3.5, 4.5) và sn1.1:3.4. |

### SN 6.12 — Kinh Devadatta (*Devadattasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn6.12:1.4` | *Ekamantaṁ ṭhito kho brahmā sahampati devadattaṁ ārabbha bhagavato santike imaṁ gāthaṁ abhāsi:* |  | Đứng một bên, Phạm thiên Sahampati nói bài kệ này về Devadatta trước mặt Thế Tôn: | Bảo toàn cụm ‘devadattaṁ ārabbha’ (‘về Devadatta’) có trong nguyên bản MS Pāli mà EN Sujato lược dịch; đồng bộ cấu trúc với sn6.8:1.4. |
| `sn6.12:2.3` | *Sakkāro kāpurisaṁ hanti,* |  | Sự tôn kính giết kẻ tiểu nhân, | F05 (ACCEPTED): thống nhất viết hoa chữ cái đầu pāda 3. |
| `sn6.12:2.4` | *gabbho assatariṁ yathā”ti.* |  | cũng như bào thai giết chết con la cái.” | F04 (ACCEPTED): bảo toàn giống cái của 'assatariṁ'. |

### SN 6.13 — Kinh Andhakavinda (*Andhakavindasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn6.13:1.1` | *Ekaṁ samayaṁ bhagavā māgadhesu viharati andhakavinde.* |  | Một thời, Thế Tôn trú giữa dân chúng Ma-kiệt-đà, tại Andhakavinda. | Áp dụng bản đồ danh từ riêng v1.1.0-LOCKED: ‘Magadha’ -> ‘Ma-kiệt-đà’, giữ nguyên ‘Andhakavinda’. |
| `sn6.13:1.4` | *Ekamantaṁ ṭhito kho brahmā sahampati bhagavato santike imā gāthāyo abhāsi:* |  | Đứng một bên, Phạm thiên Sahampati nói những bài kệ này trước mặt Thế Tôn: | Khôi phục số nhiều ‘imā gāthāyo’ -> ‘những bài kệ này’ (HTMC dịch số ít ‘bài kệ này’). |
| `sn6.13:4.1` | *Yattha bheravā sarīsapā,* |  | Nơi những loài bò sát đáng kinh hãi, | Dịch sát ‘sarīsapā’ là ‘loài bò sát’ thay vì thu hẹp thành ‘rắn độc’ như HTMC; đồng thời tách đúng 1–1 bốn pāda của khổ 4 (HTMC kéo thành 6 dòng). |
| `sn6.13:4.4` | *Nisīdi tattha bhikkhu vigatalomahaṁso.* |  | nơi ấy vị Tỷ-kheo đã an tọa, chẳng hề dựng tóc gáy. | F06 (ACCEPTED): bảo toàn thì quá khứ bất định (aorist) của 'nisīdi'. |
| `sn6.13:5.1` | *Idañhi jātu me diṭṭhaṁ,* |  | Điều này thật sự chính mắt tôi từng thấy, | Thống nhất đại từ ngôi thứ nhất ‘tôi’ xuyên suốt lời Phạm thiên Sahampati (5.1, 7.2, 7.3) để khớp tuyệt đối với TM khóa cứng tại sn6.13:7.3. |
| `sn6.13:5.3` | *Ekasmiṁ brahmacariyasmiṁ,* |  | Trong một nền Phạm hạnh, | F01 MEDIUM (MODIFIED) + F05: sửa hiểu nhầm kiếp cá nhân, bỏ 'ngay/duy nhất/chỉ/đời', viết hoa đầu pāda 3. |
| `sn6.13:6.2` | *dasā ca dasadhā dasa;* |  | và mười lần, mười nhóm mười, | F07 (MODIFIED): ngắt nhịp tách rõ ba thừa số mười (10×10×10 = 1.000), không chèn chú thích vào chính văn. |
| `sn6.13:7.1` | *Athāyaṁ itarā pajā,* |  | Riêng phần chúng sinh còn lại này, | F08 (ACCEPTED): khử lặp từ 'còn... còn lại'. |

### SN 6.14 — Kinh Aruṇavatī (*Aruṇavatīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn6.14:0.3` | *Aruṇavatīsutta* |  | Kinh Aruṇavatī (Aruṇavatīsutta) | Hiệu đính chính tả Pāli MS cho tên vua Aruṇavā, kinh đô Aruṇavatī, Đức Phật Sikhī và Tỷ-kheo Abhibhū (thay cho lỗi dấu ‘Arunavà’, ‘Arunavati’, ‘Sikhì’, ‘Abhibhu’ của bản số hóa HTMC). |
| `sn6.14:2.4` | *Sikhissa kho pana, bhikkhave, bhagavato arahato sammāsambuddhassa abhibhūsambhavaṁ nāma sāva...* |  | Và này các Tỷ-kheo, Thế Tôn Sikhī, bậc A-la-hán, bậc Chánh Đẳng Giác, có đôi đệ tử tên là Abhibhū và Sambhava, là cặp tối ... | F09 (ACCEPTED): khử dịch trùng 'aggaṁ' và tránh lặp từ 'đôi'. |
| `sn6.14:3.2` | *‘paṭibhātu, brāhmaṇa, taṁ brahmuno ca brahmaparisāya ca brahmapārisajjānañca dhammī kathā’ti.* |  | ‘Này Bà-la-môn, hãy tùy ứng thuyết Pháp thoại cho vị Phạm thiên ấy, hội chúng Phạm thiên ấy và các vị Phạm chúng ấy.’ | Hiệu đính lỗi thuật ngữ và lỗi chính tả của HTMC (vốn dịch nhầm ‘brahmaparisā’ thành ‘Phạm phụ thiên’ — tức ‘brahmapurohita’ — và viết sai thành ‘Phạm thụ thiên’ ở [Vi-n 13]). Áp dụng thống nhất cho toàn bộ sn6.14 (3.2, 3.3, 3.4, 4.2, 4.4, 4.6, 8.1). |
| `sn6.14:3.3` | *‘Evaṁ, bhante’ti kho, bhikkhave, abhibhū bhikkhu sikhissa bhagavato arahato sammāsambuddhass...* |  | ‘Thưa vâng, bạch Thế Tôn,’ này các Tỷ-kheo, Tỷ-kheo Abhibhū vâng đáp Thế Tôn Sikhī, bậc A-la-hán, bậc Chánh Đẳng Giác, rồi... | Khôi phục đủ 4 động từ nguyên bản MS Pāli (HTMC lược mất ‘sandassesi’ = chỉ bày rõ ràng / khai thị). |
| `sn6.14:4.5` | *‘Evaṁ, bhante’ti kho, bhikkhave, abhibhū bhikkhu sikhissa bhagavato arahato sammāsambuddhass...* |  | ‘Thưa vâng, bạch Thế Tôn,’ này các Tỷ-kheo, Tỷ-kheo Abhibhū vâng đáp Thế Tôn Sikhī, bậc A-la-hán, bậc Chánh Đẳng Giác, rồi... | Sửa lỗi đánh máy/dịch sai nghiêm trọng của HTMC (‘nửa thân giữa’) thành đúng nguyên bản MS Pāli ‘heṭṭhimena upaḍḍhakāyena’ (‘nửa thân dưới’). |
| `sn6.14:5.3` | *pahomi khvāhaṁ, āvuso, brahmaloke ṭhito sahassilokadhātuṁ sarena viññāpetun’ti.* |  | này chư Hiền, đứng nơi cõi Phạm thiên, tôi có thể khiến một ngàn thế giới nghe biết tiếng của mình.’ | Bảo toàn chuẩn số học ‘sahassilokadhātuṁ’ = ‘một ngàn thế giới’ (phân biệt rạch ròi với ‘dasasahassī lokadhātu’ = mười ngàn thế giới), đồng thời khôi phục đại từ hô gọi ‘āvuso’ = ‘này chư Hiền’ mà HTMC bỏ sót (và sửa ‘con’ -> ‘tôi’ khi Abhibhū thuật lại lời nói với Tăng đoàn). |
| `sn6.14:5.6` | *‘Evaṁ, bhante’ti kho, bhikkhave, abhibhū bhikkhu sikhissa bhagavato arahato sammāsambuddhass...* |  | ‘Thưa vâng, bạch Thế Tôn,’ này các Tỷ-kheo, Tỷ-kheo Abhibhū vâng đáp Thế Tôn Sikhī, bậc A-la-hán, bậc Chánh Đẳng Giác, rồi... | Khôi phục số nhiều ‘imā gāthāyo’ -> ‘những bài kệ này’ (gồm 2 khổ kệ 6.1–6.4 và 7.1–7.4), áp dụng đồng bộ tại 8.4, 8.5, 8.6, 8.7, 11.1, 11.3. |
| `sn6.14:6.2` | *Yuñjatha buddhasāsane;* |  | hãy dấn thân vào giáo pháp Đức Phật; | Dịch chuẩn ‘buddhasāsane’ là ‘giáo pháp Đức Phật’ (cũng bảo lưu đúng từ ‘Buddha’ = ‘Đức Phật’), rõ nghĩa kinh điển hơn ‘Phật giáo’ (lặp lại tại sn6.14:9.2). |
| `sn6.14:8.7` | *Evaṁ kho mayaṁ, bhante, assumha abhibhussa bhikkhuno brahmaloke ṭhitassa gāthāyo bhāsamānassa:* |  | ‘Bạch Thế Tôn, chúng con đã nghe Tỷ-kheo Abhibhū đứng nơi cõi Phạm thiên nói lên những bài kệ ấy như sau: | Bổ sung dấu mở ngoặc đơn cong ‘ tương ứng với dấu đóng ’ tại sn6.14:11.1 (bản số hóa MS Pāli bị khuyết dấu mở ở 8.7 và lặp lại dấu mở ở 9.1, 11.1), đảm bảo cân bằng tuyệt đối dq=0, sq=0 mà không lồng ngoặc 3 lớp. |

### SN 6.15 — Kinh Bát-niết-bàn (*Parinibbānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn6.15:0.3` | *Parinibbānasutta* |  | Kinh Bát-niết-bàn (Parinibbānasutta) | Hiệu đính lỗi chính tả Pāli nghiêm trọng ở tiêu đề HTMC (‘Parinibhàna’ -> ‘Parinibbāna’) và thống nhất gạch nối ‘Bát-niết-bàn’. |
| `sn6.15:1.1` | *Ekaṁ samayaṁ bhagavā kusinārāyaṁ viharati upavattane mallānaṁ sālavane antarena yamakasālāna...* |  | Một thời, Thế Tôn trú tại Kusinārā, ở Upavattana, trong rừng cây sa-la của dân tộc Malla, giữa hai cây sa-la song thọ, vào... | Hiệu đính chính tả Pāli MS ‘Kusinārā’ và ‘Malla’ (thay ‘Kusinàrà’, ‘Mallà’), chuẩn hóa tên cây ‘sa-la’ (sāla) thay vì ‘ta-la’. |
| `sn6.15:1.4` | *‘vayadhammā saṅkhārā, appamādena sampādethā’”ti.* |  | ‘Các hành có bản chất hoại diệt; hãy lấy sự không phóng dật mà thành tựu.’” | Dịch chuẩn trực tự ‘vayadhammā saṅkhārā’ = ‘Các hành có bản chất hoại diệt’ (tuân thủ thuật ngữ khóa ‘saṅkhārā’ = ‘các hành’, sửa việc HTMC đảo trật tự và dịch thoát thành ‘Các pháp hữu vi là vô thường’). |
| `sn6.15:2.1` | *Atha kho bhagavā paṭhamaṁ jhānaṁ samāpajji. Paṭhamā jhānā vuṭṭhahitvā dutiyaṁ jhānaṁ samāpaj...* |  | Bấy giờ, Thế Tôn nhập thiền thứ nhất. Xuất khỏi thiền thứ nhất, Ngài nhập thiền thứ hai. Xuất khỏi thiền thứ hai, Ngài nhậ... | Phát hiện và khôi phục trọn vẹn tầng định thứ 9 (‘saññāvedayitanirodhaṁ’ = Diệt thọ tưởng định) bị HTMC lược mất hoàn toàn ở cả đoạn 2.1 lẫn đoạn 3.1; đồng thời dịch đầy đủ từng bước chuyển thiền 1–1 theo MS Pāli (EN Sujato gộp câu). |
| `sn6.15:3.1` | *Saññāvedayitanirodhā vuṭṭhahitvā nevasaññānāsaññāyatanaṁ samāpajji. Nevasaññānāsaññāyatanā v...* |  | Xuất khỏi Diệt thọ tưởng định, Ngài nhập Phi tưởng phi phi tưởng xứ. Xuất khỏi Phi tưởng phi phi tưởng xứ, Ngài nhập Vô sở... | Khôi phục trọn vẹn câu ‘Xuất khỏi Diệt thọ tưởng định’ bị thiếu ở HTMC và liệt kê đầy đủ toàn bộ chu trình xuất–nhập 12 chặng (9→8→7→6→5→4→3→2→1→2→3→4→Bát-niết-bàn) theo đúng MS Pāli. |
| `sn6.15:3.2` | *Parinibbute bhagavati saha parinibbānā brahmā sahampati imaṁ gāthaṁ abhāsi:* |  | Khi Thế Tôn nhập Niết-bàn, ngay lúc nhập Niết-bàn, Phạm thiên Sahampati đã nói lên bài kệ này: | Khôi phục danh hiệu ‘Sahampati’ (HTMC ghi nhầm lặp nghĩa là ‘Phạm thiên Brahmà’) và đồng bộ công thức chuẩn ‘Khi Thế Tôn nhập Niết-bàn, ngay lúc nhập Niết-bàn,...’ theo TM khóa cứng tại 5.1, 7.1, 9.1. |
| `sn6.15:4.2` | *bhūtā loke samussayaṁ;* |  | các sinh loại ở đời, tấm thân tích tụ; | F13 (ACCEPTED): bỏ chữ bình giải 'giả hợp', bám sát trực tự 'samussayaṁ' (nâng cấp so với TM dn16:6.10.4). |
| `sn6.15:4.5` | *Tathāgato balappatto,* |  | Như Lai, bậc thành tựu sức mạnh, | F14 (ACCEPTED): bỏ chữ thêm 'đại', bám sát trực tự 'balappatto' (nâng cấp so với TM dn16:6.10.7). |
| `sn6.15:5.1` | *Parinibbute bhagavati saha parinibbānā sakko devānamindo imaṁ gāthaṁ abhāsi:* |  | Khi Thế Tôn nhập Niết-bàn, ngay lúc nhập Niết-bàn, Thiên chủ Đế-thích đã nói lên bài kệ này: | Kế thừa TM khóa cứng ‘Thiên chủ Đế-thích’ (đúng bản đồ danh từ riêng v1.1.0-LOCKED, sửa lỗi chính tả ‘Sakha’ của bản số hóa HTMC). |
| `sn6.15:6.2` | *uppādavayadhammino;* |  | có bản chất sinh khởi và hoại diệt; | Chuẩn hóa chính tả toàn dân ‘sinh’ (thay dạng cũ của ‘sinh’ ở HTMC) và giữ nguyên ý ‘uppāda-vaya-dhammino’ (có bản chất sinh khởi và hoại diệt), đồng bộ với ‘vayadhammā’ tại 1.4. |
| `sn6.15:8.3` | *Sabbākāravarūpete,* |  | Khi bậc đầy đủ mọi phẩm tính tối thắng, | Dịch chuẩn ‘sabbākāravarūpete’ (đầy đủ mọi phương diện/phẩm tính tối thắng), bao quát hơn ‘Thắng Tướng’ (dễ chỉ riêng tướng hảo sắc thân). |
| `sn6.15:11.3` | *Pajjotasseva nibbānaṁ,* |  | Như ngọn đèn tắt lịm, | Gate 1 warning (RESOLVED_FALSE_POSITIVE): 'nibbānaṁ' là nghĩa gốc 'tắt lịm' trong ẩn dụ ngọn đèn, khớp TM dn16:6.10.21. |
| `sn6.15:11.5` | *Dutiyo vaggo.* |  | Phẩm Thứ Hai. | Khôi phục 1–1 toàn bộ 7 dòng kết phẩm, kệ tóm tắt (uddāna) và kết thiên Brahmasaṁyutta theo nguyên bản MS Pāli; giải thích rõ tên viết tắt trong kệ ‘Brahmāsanaṁ’ chỉ Phạm thiên Sanaṅkumāra (sn6.11). |

### SN 7.1 — Kinh Dhanañjānī (*Dhanañjānīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.1:0.2` | *1. Arahantavagga* |  | 1. Phẩm A-la-hán (Arahantavagga) | Thuộc Brāhmaṇasaṁyutta (SN 7), giữ chính tả MS cho Arahantavagga và thống nhất gạch nối chuẩn A-la-hán. Đồng bộ nhân danh và kinh danh theo MS trong toàn lô: Dhanañjānī, Bhāradvāja, Asurindaka, Bilaṅgika (hiệu đính lỗi chính tả/OCR của bản số hóa HTMC như Dhananjàni, Bharadvāja, Bilangika, Bhàrahvàja, Bhàradvàkja). |
| `sn7.1:1.4` | *Atha kho dhanañjānī brāhmaṇī bhāradvājagottassa brāhmaṇassa bhattaṁ upasaṁharantī upakkhalit...* |  | Rồi khi đang bưng cơm cho Bà-la-môn thuộc dòng họ Bhāradvāja, nữ Bà-la-môn Dhanañjānī bị vấp chân nên ba lần thốt lên lời ... | R1-01 (LOW, ACCEPTED): Lược bỏ ‘một hôm’ để bám sát mặt chữ MS (‘Atha kho’ = Rồi), giữ nguyên chi tiết ‘upakkhalitvā’ (bị vấp chân) và thuật ngữ khóa cứng ‘udānaṁ udānesi’ (thốt lên lời cảm hứng). |
| `sn7.1:2.1` | *“Namo tassa bhagavato arahato sammāsambuddhassa.* |  | “Đảnh lễ Thế Tôn, bậc A-la-hán, bậc Chánh Đẳng Giác! | Kế thừa nguyên văn TM ở cả ba đoạn sn7.1:2.1, 3.1, 4.1 (đã dùng chuẩn Đ U+0110 thay cho ký tự lỗi U+00D0 của bản số hóa và bỏ đại từ ‘ấy’ cuối câu cho tự nhiên theo TM). |
| `sn7.1:5.3` | *Idāni tyāhaṁ, vasali, tassa satthuno vādaṁ āropessāmī”ti.* |  | Này kẻ hạ tiện, ngay bây giờ ta sẽ luận phá học thuyết của vị đạo sư ấy cho ngươi xem!” | Làm rõ cú pháp MS: tassa satthuno (vị đạo sư ấy, sở hữu cách bổ nghĩa cho vādaṁ = học thuyết), tyāhaṁ (= te ahaṁ, cho ngươi xem). Bản HTMC lược mất vādaṁ (học thuyết). |
| `sn7.1:6.2` | *Sammodanīyaṁ kathaṁ sāraṇīyaṁ vītisāretvā ekamantaṁ nisīdi.* |  | Sau khi trao đổi những lời chào hỏi thân hữu, đáng ghi nhớ, ông ngồi xuống một bên. | Kế thừa mệnh đề TM nhưng chỉnh đại từ ‘anh’ thành ‘ông’ cho phù hợp vai vế vị Bà-la-môn có vợ (thống nhất với đại từ ‘ông’ ở 5.5, 6.1). |
| `sn7.1:7.4` | *vadhaṁ rocesi gotamā”ti.* |  | ngài tán đồng sự sát hại, thưa Gotama?” | R1-02 (LOW, MODIFIED): Chấp nhận hạ mức kính ngữ từ ‘Ngài’ viết hoa sang ‘ngài’ viết thường nhưng giữ ‘thưa Gotama’ (không đổi thành ‘ông … này Gotama’). Lý do: ngay trước đó tại sn7.1:6.2 ông vẫn giữ lễ nghi chào hỏi thân hữu (sammodi), khác với các vị Bà-la-môn mắng nhiếc trực diện ở sn7.2–7.3; đồng thời hô cách ‘gotamā’ trong kệ mang tính vần luật (metri causa, đối chiếu song song sn1.71:2.4 ‘Ngài tán đồng, thưa Gotama?’ khi chư Thiên hỏi kính cẩn). |
| `sn7.1:8.4` | *madhuraggassa brāhmaṇa;* |  | ngọn ngọt, này Bà-la-môn, | Hiệu đính cách hiểu agga của HTMC (‘tối thượng’): đặt cạnh visamūlassa (gốc độc), madhuraggassa (madhura + agga) mang nghĩa ‘ngọn ngọt’ (vị ngọt ở đầu ngọn khi buông lời phẫn nộ). |
| `sn7.1:9.4` | *Esāhaṁ, bhante, bhagavantaṁ gotamaṁ saraṇaṁ gacchāmi dhammañca bhikkhusaṅghañca.* |  | Bạch Thế Tôn, nay con xin quy y Thế Tôn Gotama, quy y Pháp và quy y Tỷ-kheo tăng. | Ưu tiên Pāli MS và thuật ngữ khóa cứng bhagavā = Thế Tôn (khác EN Sujato dịch cả bhagavantaṁ lẫn bhavantaṁ là worthy). Phân biệt rạch ròi với sn7.2:8.3 dùng bhavantaṁ gotamaṁ (Tôn giả Gotama). |
| `sn7.1:10.2` | *Acirūpasampanno kho panāyasmā bhāradvājo eko vūpakaṭṭho appamatto ātāpī pahitatto viharanto ...* |  | Thọ đại giới không bao lâu, Tôn giả Bhāradvāja sống một mình, viễn ly, không phóng dật, nhiệt tâm, quyết tâm, chẳng bao lâ... | Dịch pahitatto là ‘quyết tâm’ (resolute/self-directed) sát nghĩa từ nguyên hơn ‘tinh cần’; dùng ‘chân chánh’ theo chính tả toàn dân hiện đại. Giữ đúng cặp gạch ngang dài —…— tương ứng mệnh đề chêm trong Bilara MS (cũng áp dụng đồng bộ tại sn7.2:9.2). |

### SN 7.2 — Kinh Phỉ Báng (*Akkosasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.2:0.3` | *Akkosasutta* |  | Kinh Mắng Nhiếc (Akkosasutta) | R1-03 (LOW, ACCEPTED): Đổi nhan đề thành ‘Kinh Mắng Nhiếc (Akkosasutta)’ để đồng bộ 100% với thân bài và sát từ nguyên ā-√kus (mắng nhiếc/quát mắng) phân biệt với pari-√bhās (phỉ báng/sỉ nhục). |
| `sn7.2:2.1` | *“bhāradvājagotto kira brāhmaṇo samaṇassa gotamassa santike agārasmā anagāriyaṁ pabbajito”ti ...* |  | “Nghe nói Bà-la-môn thuộc dòng họ Bhāradvāja đã xuất gia từ bỏ gia đình, sống không gia đình nơi Sa-môn Gotama.” Ông liền ... | Hiệu đính bản HTMC đổi sai ‘samaṇassa gotamassa’ thành ‘Thế Tôn’ ở sn7.2:2.1 và sn7.3:1.3. Giữ đúng ‘Sa-môn Gotama’ phản ánh thái độ của vị Bà-la-môn đang tức giận. Khôi phục sắc thái tin đồn của tiểu từ kira. |
| `sn7.2:2.9` | *“Evameva kho, brāhmaṇa, yaṁ tvaṁ amhe anakkosante akkosasi, arosente rosesi, abhaṇḍante bhaṇ...* |  | “Cũng vậy, này Bà-la-môn, dù chúng tôi không mắng nhiếc, không chọc giận, không gây gổ mà ông lại mắng nhiếc, chọc giận và... | R1-04 (LOW, ACCEPTED): Diễn đạt gọn, tự nhiên và đúng tương hợp số nhiều trang trọng (‘dù chúng tôi không mắng nhiếc, không chọc giận, không gây gổ mà ông lại mắng nhiếc, chọc giận và gây gổ với chúng tôi; chúng tôi không nhận những điều ấy từ ông.’), bảo toàn song song ba động từ với sn7.2:3.1 và thống nhất ‘những điều ấy’ với 2.10–2.11, 3.3–3.4. |
| `sn7.2:3.1` | *Yo kho, brāhmaṇa, akkosantaṁ paccakkosati, rosentaṁ paṭiroseti, bhaṇḍantaṁ paṭibhaṇḍati, aya...* |  | Này Bà-la-môn, ai bị mắng nhiếc mà mắng nhiếc lại, bị chọc giận mà chọc giận lại, bị gây gổ mà gây gổ lại, thì người ấy, n... | Giữ nguyên ẩn dụ bữa ăn và sự đáp trả qua lại từ gốc động từ saṁ-√bhuj (sambhuñjati: cùng ăn) và vi-ati-√har (vītiharati: trao đổi qua lại), cũng phân biệt rõ ba động từ akkosati (mắng nhiếc), roseti (chọc giận) và bhaṇḍati (gây gổ) ở 2.9–3.1. |
| `sn7.2:4.1` | *“Akkodhassa kuto kodho,* |  | “Người không phẫn nộ, lấy đâu ra phẫn nộ, | Bám sát 4 câu kệ MS (không nới thành 6 câu như HTMC) và giữ nghĩa tādi = không lay động. |
| `sn7.2:5.1` | *Tasseva tena pāpiyo,* |  | Chính kẻ ấy tự chuốc lấy điều tệ hại hơn, | Hiệu đính sai lệch ngữ nghĩa ở bản HTMC (áp dụng đồng bộ cho sn7.2:5.1–5.4 và sn7.3:3.1–3.4): MS nói tasseva tena pāpiyo (chính kẻ ấy tệ hại hơn vì điều đó), không nói ‘lại làm ác cho người’; đồng thời kuddhaṁ paṭikujjhati là ‘nổi giận lại với người đang giận’, không phải ‘phỉ báng lại’. |
| `sn7.2:7.4` | *ye dhammassa akovidā”ti.* |  | những ai không thông hiểu Chánh pháp.” | R1-05 (LOW, ACCEPTED): Chỉnh sát cú pháp mệnh đề quan hệ: ‘những ai không thông hiểu Chánh pháp.”’, loại bỏ sắc thái nhân quả thêm vào. |
| `sn7.2:8.4` | *Labheyyāhaṁ, bhante, bhoto gotamassa santike pabbajjaṁ, labheyyaṁ upasampadan”ti.* |  | Bạch Thế Tôn, xin cho con được xuất gia nơi Tôn giả Gotama, xin cho con được thọ đại giới.” | Khôi phục danh xưng kính cẩn bhante (Bạch Thế Tôn) có mặt trong MS tại sn7.2:8.4 (khác sn7.1:9.5 không có bhante). |

### SN 7.3 — Kinh Asurindaka (*Asurindakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.3:1.4` | *Evaṁ vutte, bhagavā tuṇhī ahosi.* |  | Khi nghe nói vậy, Thế Tôn giữ im lặng. | Hiệu đính TM (‘Khi được bạch như vậy’) vì ngay trước đó (1.3) Bà-la-môn Asurindaka Bhāradvāja đang mắng nhiếc, phỉ báng Thế Tôn chứ không cung kính thưa bạch. |
| `sn7.3:5.4` | *ye dhammassa akovidā”ti.* |  | những ai không thông hiểu Chánh pháp.” | R1-07 (LOW, ACCEPTED): Đồng bộ hoàn toàn với sn7.2:7.4 (R1-05): ‘những ai không thông hiểu Chánh pháp.”’. |
| `sn7.3:6.2` | *“abhikkantaṁ, bho gotama …pe…* |  | “Thật vi diệu thay, thưa Tôn giả Gotama! …” | NGOẠI LỆ NGOẶC KÉP MAHĀSAṄGĪTI (dq=+1): Trong Bilara MS, sn7.3:6.2 mở dấu “ trước abhikkantaṁ nhưng không đóng dấu ” do chuỗi rút gọn …pe… kéo dài qua phần xuất gia và chứng quả A-la-hán đến abbhaññāsi (6.3). Bản dịch tiếng Việt đã đóng dấu ” ở cuối đoạn sn7.3:6.2 để từng bài kinh đạt cân bằng chuẩn dq=0, sq=0. |
| `sn7.3:6.3` | *abbhaññāsi.* |  | … vị ấy thắng tri. | Bilara EN Sujato để trống khóa sn7.3:6.3. Bản dịch tiếng Việt bảo toàn khớp 1-1 không rỗng, dịch đúng động từ abbhaññāsi kèm dấu ba chấm nối tiếp peyyāla (… vị ấy thắng tri.). |

### SN 7.4 — Kinh Bilaṅgika (*Bilaṅgikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.4:2.1` | *“Yo appaduṭṭhassa narassa dussati,* |  | “Ai xúc phạm người không xúc phạm, | R1-08 (LOW, ACCEPTED): Chỉnh sang ‘“Ai xúc phạm người không xúc phạm,’ để vừa bao quát sự xúc phạm trong tâm ý (bối cảnh sn7.4) lẫn lời nói/hành động, vừa bảo toàn phép lặp cùng gốc từ appaduṭṭhassa … dussati và nhịp kệ 8 chữ (khớp ‘wrongs … done no wrong’ của Sujato). Ghi nhận song song liên bộ sn1.22:2.1 (‘làm hại’) và dhp125:1 (‘hại người không chút ác tâm’) trong philological_notes. |
| `sn7.4:3.2` | *“abhikkantaṁ, bho gotama …pe…* |  | “Thật vi diệu thay, thưa Tôn giả Gotama! …” | NGOẠI LỆ NGOẶC KÉP MAHĀSAṄGĪTI (dq=+1): Trong Bilara MS, sn7.4:3.2 mở dấu “ trước abhikkantaṁ nhưng khuyết dấu đóng ” do rút gọn …pe… giống sn7.3:6.2. Bản dịch tiếng Việt đã đóng dấu ” ở cuối đoạn sn7.4:3.2 để đạt cân bằng chuẩn dq=0, sq=0. |
| `sn7.4:3.3` | *abbhaññāsi.* |  | … vị ấy thắng tri. | Bilara EN Sujato để trống khóa sn7.4:3.3. Bản dịch tiếng Việt bảo toàn khớp 1-1 không rỗng, dịch đúng động từ abbhaññāsi kèm dấu ba chấm nối tiếp peyyāla (… vị ấy thắng tri.). |

### SN 7.5 — Kinh Bất Hại (Ahiṁsaka) (*Ahiṁsakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.5:0.2` | *1. Arahantavagga* |  | 1. Phẩm A-la-hán (Arahantavagga) | Chuẩn hóa gạch nối viết hoa ‘A-la-hán’ theo Hiến pháp v1.1.0-LOCKED, bỏ chữ ‘Thứ Nhất’ không có trong MS. |
| `sn7.5:0.3` | *Ahiṁsakasutta* |  | Kinh Ahiṁsaka (Ahiṁsakasutta) | Giữ tên riêng MS ‘Ahiṁsaka’ (đồng bộ sn6.3:0.3) và tránh lạm dụng gạch ngang dài ‘—’. |
| `sn7.5:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên tại Xá-vệ. | Áp dụng bản đồ danh từ riêng Hiến pháp v1.1.0-LOCKED: ‘Sāvatthī’ -> ‘Xá-vệ’ (đồng thời sửa lỗi thiếu trường âm ‘Sāvatthi’ trong HTMC). Tương tự tại sn7.6:1.1 và sn7.7:1.1. |
| `sn7.5:1.2` | *Atha kho ahiṁsakabhāradvājo brāhmaṇo yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavatā sad...* |  | Rồi Bà-la-môn Ahiṁsakabhāradvāja đi đến chỗ Thế Tôn; sau khi đến, vị ấy trao đổi lời chào hỏi với Thế Tôn. | Sửa thiếu trường âm ‘Bharadvāja’ trong HTMC sang chính tả MS liền khối ‘Ahiṁsakabhāradvāja’ (đồng bộ mẫu TM sn7.8:10.1 ‘Aggikabhāradvāja’). |
| `sn7.5:2.3` | *Yo ca kāyena vācāya,* |  | còn ai bằng thân, bằng lời nói, | R1-06 (LOW, ACCEPTED): Đổi ‘nhưng’ thành ‘còn’ để sát sắc thái nối đối chiếu nhẹ của liên từ ‘ca’ trong cấu trúc kệ. |
| `sn7.5:2.6` | *yo paraṁ na vihiṁsatī”ti.* |  | tức người không làm tổn hại kẻ khác.” | R1-07 (LOW, ACCEPTED): Chỉnh thành ‘tức người không làm tổn hại kẻ khác.”’ cho tự nhiên trong tiếng Việt, bỏ cấu trúc lặp cứng ‘vị ấy ... ai không ...’. |
| `sn7.5:3.2` | *“abhikkantaṁ, bho gotama …pe…* |  | “Thật vi diệu thay, thưa Tôn giả Gotama! …” | Ngoại lệ ngoặc kép MS (dq=+1): Bilara MS mở dấu ‘“’ trước ‘abhikkantaṁ’ nhưng khuyết dấu đóng ‘”’ ở cuối đoạn tỉnh lược ‘…pe…’. Bản Việt khép dấu ‘”’ cuối đoạn để cân bằng dq=0, sq=0 cho bài kinh sn7.5, đồng thời loại bỏ phần nối lệch đoạn ‘không còn trở lui đời sống này nữa.”’ trong HTMC. |
| `sn7.5:3.3` | *abbhaññāsi.* |  | Vị ấy đã thắng tri. | Bảo toàn đối chiếu 1–1 đúng khóa MS cho động từ quá khứ đơn ‘abbhaññāsi.’ (phần đuôi công thức chứng A-la-hán sau dấu tỉnh lược), thay vì bỏ trống như EN Sujato hay gộp lệch như HTMC. |
| `sn7.5:3.4` | *Aññataro ca panāyasmā ahiṁsakabhāradvājo arahataṁ ahosīti.* |  | Và Tôn giả Ahiṁsakabhāradvāja trở thành một trong các bậc A-la-hán. | Phục hồi đủ tiền tố ‘Ahiṁsaka’ và trường âm ‘ā’ theo MS (‘Ahiṁsakabhāradvāja’); diễn đạt sát ‘arahataṁ’ (số nhiều sở thuộc cách: một trong các bậc A-la-hán). |

### SN 7.6 — Kinh Rối Rắm (Jaṭā) (*Jaṭāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.6:0.3` | *Jaṭāsutta* |  | Kinh Đám Rối (Jaṭāsutta) | Thay tên HTMC ‘Bện Tóc’ bằng ‘Đám Rối’ để phản ánh hình ảnh ẩn dụ trung tâm ‘jaṭā’ và đồng bộ TM (‘đám rối’). |
| `sn7.6:1.2` | *Atha kho jaṭābhāradvājo brāhmaṇo yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavatā saddhiṁ...* |  | Rồi Bà-la-môn Jaṭābhāradvāja đi đến chỗ Thế Tôn; sau khi đến, vị ấy trao đổi lời chào hỏi với Thế Tôn. | Sửa lỗi số hóa dấu phụ trong HTMC (‘Jatabhàradvàja’) sang chính tả MS chuẩn ‘Jaṭābhāradvāja’. |
| `sn7.6:1.3` | *Sammodanīyaṁ kathaṁ sāraṇīyaṁ vītisāretvā ekamantaṁ nisīdi.* |  | Sau khi trao đổi những lời chào hỏi thân hữu, đáng ghi nhớ, vị ấy ngồi xuống một bên. | Kế thừa cấu trúc TM nhưng chuẩn hóa đại từ ‘anh’ (kém trang nghiêm trong văn cảnh kinh điển) thành ‘vị ấy’. Tương tự tại sn7.7:1.3. |
| `sn7.6:2.3` | *Taṁ taṁ gotama pucchāmi,* |  | điều ấy tôi xin hỏi Tôn giả Gotama, | R1-01 (MEDIUM, MODIFIED): Chấp nhận sửa lỗi lệch ngôi xưng (‘con’ / ‘Ngài, thưa bậc Gotama’ → ‘tôi’ / ‘Tôn giả Gotama’, đồng thời bỏ lặp chữ ‘thưa’) để nhất quán với vị Bà-la-môn chưa quy y trong toàn lô (sn7.5:1.4, 3.2; sn7.6:6.2; sn7.7:5.2; sn7.8:7.1–7.2, 10.2). Đồng thời hiệu đính ‘vì thế’ (không sát nguyên bản) thành ‘điều ấy’ theo đúng cú pháp kép ‘taṁ taṁ’ (Spk: taṁ pañhaṁ taṁ pucchāmi), khớp bản nghiệm thu song song sn1.23:1.3 (‘Điều ấy tôi xin hỏi...’). Ghi nhận việc MS không có ‘bho’ trong philological_notes. |
| `sn7.6:4.2` | *avijjā ca virājitā;* |  | và vô minh đã phai sạch; | R1-02 (MEDIUM, MODIFIED): Xác nhận ‘đã phai nhạt’ quá nhẹ đối với quá khứ phân từ bị động của động từ sai khiến ‘virājitā’ (vi-rajjati: làm cho dứt sạch, ly tham tận gốc) nơi bậc A-la-hán đã đoạn tận lậu hoặc (‘khīṇāsavā arahanto’). Thay vì dùng ‘đã được loại trừ’ mang sắc thái hiện đại hơi cứng trong kệ, nâng lên ‘đã phai sạch;’ để giữ trọn ẩn dụ từ căn √raj + vi (phai sạch không còn vết) và đồng bộ nguyên văn với bản nghiệm thu sn1.23:3.2 (‘cùng vô minh đã phai sạch,’). |
| `sn7.6:4.3` | *Khīṇāsavā arahanto,* |  | các bậc A-la-hán đã đoạn tận lậu hoặc, | Thống nhất khóa thuật ngữ ‘A-la-hán’ (có gạch nối) thay vì ‘Ứng cúng’ và dịch sát ‘khīṇāsavā’. |
| `sn7.6:5.2` | *asesaṁ uparujjhati;* |  | diệt tận không dư tàn, | R1-03 (MEDIUM, MODIFIED): Chấp nhận đổi dấu chấm phẩy ‘;’ cuối sn7.6:5.2 thành dấu phẩy ‘,’ để cụm ‘cùng sự đối ngại và sắc tưởng,’ (5.3) nối mạch lạc vào động từ ‘diệt tận’ (‘uparujjhati’ ở 5.2), đồng bộ tuyệt đối với bản nghiệm thu sn1.23:4.2–4.3 (‘diệt tận không dư tàn, / cùng sự đối ngại và sắc tưởng,’). Bác bỏ phương án chèn ngoặc vuông ‘[đều diệt tận]’ vì quy ước kho *_final.json cấm nhúng chú thích trong câu kinh. |
| `sn7.6:5.4` | *etthesā chijjate jaṭā”ti.* |  | chính nơi ấy, đám rối này bị cắt đứt.” | R1-09 (LOW, MODIFIED): Tách rõ hai chỉ định từ: ‘ettha’ (hồi chỉ tương ứng với ‘yattha’ = ‘Nơi nào’ ở 5.1) dịch là ‘chính nơi ấy’, còn ‘esā’ (chỉ định từ cận chỉ ‘jaṭā’, nối với 2.4 và 3.4) dịch là ‘đám rối này’, vừa chính xác ngữ pháp vừa tránh lặp từ ‘ấy’. |
| `sn7.6:6.1` | *Evaṁ vutte, jaṭābhāradvājo bhagavantaṁ etadavoca:* |  | Khi được nói như vậy, Jaṭābhāradvāja thưa với Thế Tôn: | Bám sát MS không có từ ‘brāhmaṇo’ ở câu này (khác sn7.5:3.1, sn7.7:5.1, sn7.8:10.1); sửa lỗi chính tả HTMC ‘Jatabhàradvàja’. |
| `sn7.6:6.2` | *“abhikkantaṁ, bho gotama …pe…* |  | “Thật vi diệu thay, thưa Tôn giả Gotama! …” | Ngoại lệ ngoặc kép MS: Bilara MS mở dấu ‘“’ ở sn7.6:6.2 nhưng đặt nhầm dấu đóng ‘”’ ở cuối lời người kể chuyện sn7.6:6.3 (‘ahosī”ti.’). Bản Việt khép dấu ‘”’ đúng cuối lời Bà-la-môn tại sn7.6:6.2 và bỏ dấu ‘”’ thừa ở sn7.6:6.3 (tổng dq=0, sq=0 cho sn7.6). |
| `sn7.6:6.3` | *aññataro ca panāyasmā bhāradvājo arahataṁ ahosī”ti.* |  | Và Tôn giả Bhāradvāja trở thành một trong các bậc A-la-hán. | Sửa thiếu trường âm ‘Bhāradvāja’, bỏ dấu ‘”’ đặt lệch vị trí của MS (đã khép tại sn7.6:6.2), bám sát MS không có tiền tố ‘Jaṭā’. |

### SN 7.7 — Kinh Suddhika (*Suddhikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.7:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên tại Xá-vệ. | Bỏ ‘Jetavana’ thêm ngoài nguyên bản MS trong HTMC; chuẩn hóa ‘Sāvatthī’ -> ‘Xá-vệ’. |
| `sn7.7:1.4` | *Ekamantaṁ nisinno kho suddhikabhāradvājo brāhmaṇo bhagavato santike imaṁ gāthaṁ ajjhabhāsi:* |  | Ngồi xuống một bên, Bà-la-môn Suddhikabhāradvāja nói lên bài kệ này trước mặt Thế Tôn: | Sửa lỗi đánh máy ‘bài lệ’ trong HTMC thành ‘bài kệ’ và chuẩn hóa ‘Suddhikabhāradvāja’. |
| `sn7.7:2.2` | *Loke sīlavāpi tapokaraṁ;* |  | trong thế gian, dầu giữ giới và tu khổ hạnh; | Dịch sát ‘loke’ (trong thế gian, số ít định sở cách) thay vì ‘dầu ở thế giới nào’ của HTMC. |
| `sn7.7:2.4` | *So sujjhati na aññā itarā pajā”ti.* |  | vị ấy được thanh tịnh, chứ không phải quần chúng tầm thường khác.” | Dịch đủ ‘aññā itarā pajā’ (quần chúng tầm thường khác), tránh dùng ‘phàm phu’ vì đã khóa cho ‘puthujjana’. |
| `sn7.7:3.3` | *Antokasambu saṅkiliṭṭho,* |  | bên trong mục nát, ô nhiễm, | R1-11 (LOW, REJECTED): Giữ nguyên ‘bên trong mục nát, ô nhiễm,’ (đồng bộ sn7.8:4.3). Từ điển dự án (dict_lookup.json) ghi rõ ‘antokasambu’ = ‘rotten inside’; PTS PED cũng nêu nghĩa ẩn dụ ô uế/hư hoại của kasambu. Đổi sang ‘uế tạp, ô nhiễm’ sẽ làm hai từ đồng nghĩa gần nhau bị trùng lặp, trong khi ‘mục nát, ô nhiễm’ giữ rõ hai sắc thái riêng biệt của ‘antokasambu’ và ‘saṅkiliṭṭho’. |
| `sn7.7:4.1` | *Khattiyo brāhmaṇo vesso,* |  | Dù là Sát-đế-lỵ, Bà-la-môn, Phệ-xá, | Phục hồi giai cấp ‘Khattiyo’ (Sát-đế-lỵ) bị lược mất hoàn toàn trong HTMC. |
| `sn7.7:4.2` | *Suddo caṇḍālapukkuso;* |  | Thủ-đà-la, Chiên-đà-la hay người dọn rác; | R1-12 (LOW, REJECTED): Giữ nguyên ‘Thủ-đà-la, Chiên-đà-la hay người dọn rác;’. Năm giai tầng đứng trước (Sát-đế-lỵ, Bà-la-môn, Phệ-xá, Thủ-đà-la, Chiên-đà-la) đều đã có tên Hán-Việt quen thuộc trong truyền thống Nikāya Việt ngữ, trong khi ‘pukkusa’ không có âm Hán-Việt phổ biến; dịch nghĩa ‘người dọn rác’ kế thừa đúng lối giải nghĩa dễ hiểu của HT. Thích Minh Châu và tránh chèn chú thích vào văn bản kinh. |
| `sn7.7:5.2` | *“abhikkantaṁ, bho gotama …pe…* |  | “Thật vi diệu thay, thưa Tôn giả Gotama! …” | Ngoại lệ ngoặc kép MS (dq=+1): Bilara MS mở dấu ‘“’ trước ‘abhikkantaṁ’ nhưng khuyết dấu đóng ‘”’ ở cuối đoạn tỉnh lược ‘…pe…’. Bản Việt khép dấu ‘”’ cuối đoạn để cân bằng dq=0, sq=0 cho bài kinh sn7.7. |

### SN 7.8 — Kinh Aggika (*Aggikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.8:1.2` | *Tena kho pana samayena aggikabhāradvājassa brāhmaṇassa sappinā pāyaso sannihito hoti:* |  | Lúc bấy giờ, Bà-la-môn Aggikabhāradvāja đã dọn sẵn món cháo sữa cùng bơ lỏng, với ý nghĩ: | R1-04 (MEDIUM, ACCEPTED): Chấp nhận chuyển sang câu chủ động theo gợi ý R1 để loại bỏ cả hiện tượng treo chủ ngữ của cụm ‘với ý nghĩ:’ lẫn cách hiểu nhầm giới từ ‘cho’ (nguyên bản sở hữu cách tác thể aggikabhāradvājassa brāhmaṇassa chỉ món lễ vật ông có sẵn/sửa soạn để tế lửa ở 1.3). |
| `sn7.8:3.3` | *Vijjācaraṇasampanno,* |  | bậc đầy đủ Minh và Hạnh, | Bỏ liên từ đối lập ‘còn’ từ TM (‘còn bậc đầy đủ Minh và Hạnh,’) vì hai dòng 3.1–3.2 là mệnh đề khẳng định (khác ngữ cảnh phủ định ở sn7.7:2.1–2.3). Tương tự tại sn7.8:6.3. |
| `sn7.8:3.4` | *somaṁ bhuñjeyya pāyasan”ti.* |  | người ấy mới xứng hưởng món cháo sữa này.” | Tách đúng sandhi ‘somaṁ’ = ‘so + imaṁ’ (người ấy ... này), tránh lỗi từ điển máy đọc thành ‘soma’ (mặt trăng); dịch rõ ‘pāyasaṁ’ là món cháo sữa. Tương tự tại sn7.8:6.4. |
| `sn7.8:4.4` | *kuhanāparivārito.* |  | bị vây bọc bởi sự lừa dối. | Phân biệt chính xác dị văn MS giữa sn7.8:4.4 (‘kuhanāparivārito’ = bị vây bọc bởi sự lừa dối) với sn7.7:3.4 (‘kuhanaṁ upanissito’ = nương tựa nơi sự lừa dối), khắc phục việc HTMC chép trùng cả hai câu. |
| `sn7.8:5.1` | *Pubbenivāsaṁ yo vedī,* |  | Ai rõ biết các đời sống quá khứ, | Phục hồi dòng kệ 5.1 bị lược mất trong HTMC; dịch đúng ‘vedī’ là động từ ‘rõ biết’ (không phải danh từ ‘vedī’ = lan can/bục kệ trong từ điển máy). |
| `sn7.8:6.3` | *Vijjācaraṇasampanno,* |  | bậc đầy đủ Minh và Hạnh, | Bỏ liên từ đối lập ‘còn’ từ TM vì 6.1–6.2 là mệnh đề khẳng định (tương tự sn7.8:3.3). |
| `sn7.8:8.1` | *“Gāthābhigītaṁ me abhojaneyyaṁ,* |  | “Vật thực do tụng kệ, Ta chẳng nên thọ dụng, | R1-13 (LOW, ACCEPTED): Thêm ‘nên’ (‘Ta chẳng nên thọ dụng,’) để phản ánh trung thực sắc thái tình thái của tính từ khả năng phủ định (gerundive) ‘abhojaneyyaṁ’ (không thích hợp/không nên thọ dụng đối với Ta). Ghi nhận đối chiếu khác biệt nhẹ với snp1.4:11.1 và snp3.4:32.1 trong philological_notes. |
| `sn7.8:8.4` | *Dhamme sati brāhmaṇa vuttiresā.* |  | khi pháp còn hiện hữu, này Bà-la-môn, nếp sống là như thế. | R1-14 (LOW, ACCEPTED): Sửa thành ‘khi pháp còn hiện hữu, này Bà-la-môn, nếp sống là như thế.’ để bỏ chữ ‘này’ không có trong nguyên bản (tránh cụm lặp ‘này, này’), thể hiện trọn vẹn cấu trúc định sở tuyệt đối ‘dhamme sati’ (phân từ hiện tại ‘sant’ của căn √as) và hòa hợp ngữ nghĩa với snp1.4:11.4, snp3.4:32.4. |
| `sn7.8:9.1` | *Aññena ca kevalinaṁ mahesiṁ,* |  | Nhưng bằng vật khác, đối với bậc Đại tiên viên mãn, | R1-15 (LOW, MODIFIED): Đổi ‘với’ thành ‘đối với’ (‘Nhưng bằng vật khác, đối với bậc Đại tiên viên mãn,’) để giữ nguyên trật tự đối chiếu 1–1 của các dòng kệ 9.1–9.3 mà vẫn nối tự nhiên và trang nghiêm với động từ ‘phụng sự cúng dường’ ở dòng 9.3. |
| `sn7.8:9.2` | *Khīṇāsavaṁ kukkuccavūpasantaṁ;* |  | đã đoạn tận lậu hoặc, lắng dịu mọi hối quá, | Kế thừa TM: dịch sát ‘kukkucca’ là ‘hối quá’ thay vì ‘dao động’. |
| `sn7.8:9.3` | *Annena pānena upaṭṭhahassu,* |  | hãy đem đồ ăn thức uống mà phụng sự cúng dường, | R1-16 (LOW, ACCEPTED): Thay ‘hầu hạ cúng dường’ bằng ‘phụng sự cúng dường’ để nâng đúng sắc thái tôn kính của ‘upaṭṭhahassu’ khi hướng về bậc A-la-hán đã đoạn tận lậu hoặc. |
| `sn7.8:10.2` | *“abhikkantaṁ, bho gotama …pe…* |  | “Thật vi diệu thay, thưa Tôn giả Gotama! …” | Ngoại lệ ngoặc kép MS (dq=+1): Bilara MS mở dấu ‘“’ trước ‘abhikkantaṁ’ nhưng khuyết dấu đóng ‘”’ ở cuối đoạn tỉnh lược ‘…pe…’. Bản Việt khép dấu ‘”’ cuối đoạn để cân bằng dq=0, sq=0 cho bài kinh sn7.8. |
| `sn7.8:10.3` | *aññataro ca panāyasmā aggikabhāradvājo arahataṁ ahosīti.* |  | Và Tôn giả Aggikabhāradvāja trở thành một trong các bậc A-la-hán. | Phục hồi tiền tố ‘Aggika’ và trường âm ‘ā’ theo MS (‘Aggikabhāradvāja’). |

### SN 7.9 — Kinh Sundarika (*Sundarikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.9:1.1` | *Ekaṁ samayaṁ bhagavā kosalesu viharati sundarikāya nadiyā tīre.* |  | Một thời, Thế Tôn trú tại xứ Kiều-tát-la, bên bờ sông Sundarikā. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.9:1.3` | *Atha kho sundarikabhāradvājo brāhmaṇo aggiṁ juhitvā aggihuttaṁ paricaritvā uṭṭhāyāsanā saman...* |  | Rồi Bà-la-môn Sundarikabhāradvāja sau khi cúng tế lửa, sau khi phụng sự lễ tế lửa, từ chỗ ngồi đứng dậy, đưa mắt nhìn khắp... | R1-01 (REJECTED): giữ 'thầm nghĩ:' theo TM sn7.9:1.3 (snp1.4) và chức năng đánh dấu suy nghĩ nội tâm của 'ti' sau 'anuvilokesi:'. |
| `sn7.9:1.5` | *Addasā kho sundarikabhāradvājo brāhmaṇo bhagavantaṁ aññatarasmiṁ rukkhamūle sasīsaṁ pārutaṁ ...* |  | Bà-la-môn Sundarikabhāradvāja thấy Thế Tôn đang ngồi dưới một gốc cây, đắp y trùm kín đầu. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.9:3.4` | *Ājānīyo hoti hirīnisedho.* |  | Vẫn là bậc lương tuấn, biết lấy hổ thẹn tự ngăn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.9:5.4` | *Añño jano bhuñjati habyasesan”ti.* |  | Nên người khác vẫn thường ăn phần lễ vật còn lại.” | R1-02 MEDIUM (ACCEPTED): sửa lỗi lệch thì của 'bhuñjati' (hiện tại thường lệ, không phải quá khứ 'đã ăn') và trung tính hóa 'añño jano' → 'người khác'. |
| `sn7.9:7.1` | *“Gāthābhigītaṁ me abhojaneyyaṁ,* |  | “Vật thực do tụng kệ, Ta chẳng nên thọ dụng, | R1-03 (MODIFIED): bổ sung 'nên' phản ánh phân từ khả năng phủ định 'abhojaneyyaṁ'; giữ 'do tụng kệ' đồng bộ với 7.3. |
| `sn7.9:9.2` | *“Na khvāhaṁ, brāhmaṇa, passāmi sadevake loke samārake sabrahmake sassamaṇabrāhmaṇiyā pajāya ...* |  | “Này Bà-la-môn, trong thế giới gồm cả chư Thiên, Ma vương và Phạm thiên, cùng quần chúng Sa-môn, Bà-la-môn, chư Thiên và l... | R1-04 (ACCEPTED): khôi phục hô ngữ 'brāhmaṇa' thứ hai sau 'aññatra'. |
| `sn7.9:10.3` | *Seyyathāpi nāma phālo divasaṁsantatto udake pakkhitto cicciṭāyati ciṭiciṭāyati sandhūpāyati ...* |  | Ví như một lưỡi cày bị nung nóng suốt cả ngày, khi thả xuống nước liền kêu xèo xèo, xì xì, bốc khói và nghi ngút hơi nóng; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.9:12.1` | *“Mā brāhmaṇa dāru samādahāno,* |  | “Này Bà-la-môn, khi nhóm lửa bằng củi, | Gate 1 warning NEGATION_REVIEW (RESOLVED_BY_EXPLANATION): phép vắt dòng 'Mā' (12.1) → 'amaññi' ('Chớ tưởng', 12.2). |
| `sn7.9:13.2` | *Ajjhattamevujjalayāmi jotiṁ;* |  | Ta thắp sáng ngọn lửa chỉ nơi nội tâm; | R1-05 (ACCEPTED): trả đúng trọng tâm nhấn mạnh 'eva' về 'ajjhattaṁ' ('chỉ nơi nội tâm'). |
| `sn7.9:14.1` | *Māno hi te brāhmaṇa khāribhāro,* |  | Này Bà-la-môn, ngã mạn là gánh nặng của ông, | R1-06 (REJECTED): giữ 'gánh nặng', không tự thêm 'củi' hay 'trên vai'; ghi lưu chú từ nguyên 'khāribhāro'. |
| `sn7.9:16.1` | *Saccaṁ dhammo saṁyamo brahmacariyaṁ,* |  | Chân thật, Pháp, tự chế cùng Phạm hạnh, | R1-08 (ACCEPTED): thống nhất 'dhammo' = 'Pháp' như sn7.9:15.1, 16.4 và sn7.10:16.3, 16.4. |
| `sn7.9:16.2` | *Majjhe sitā brāhmaṇa brahmapatti;* |  | Nương nơi chỗ giữa, này Bà-la-môn, là đạt phạm vị; | R1-09 (ACCEPTED): bám sát 'majjhe sitā' và 'brahmapatti', bỏ hai từ diễn giải 'con đường' và 'tối thượng'. |
| `sn7.9:17.2` | *“abhikkantaṁ, bho gotama …pe…* |  | “Thật vi diệu thay, thưa Tôn giả Gotama! …” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.9:17.3` | *aññataro ca panāyasmā bhāradvājo arahataṁ ahosīti.* |  | Và Tôn giả Bhāradvāja trở thành một trong những bậc A-la-hán. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 7.10 — Kinh Nhiều Con Gái (*Bahudhītarasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.10:1.2` | *Tena kho pana samayena aññatarassa bhāradvājagottassa brāhmaṇassa catuddasa balībaddā naṭṭhā...* |  | Lúc bấy giờ, một Bà-la-môn thuộc dòng họ Bhāradvāja bị mất mười bốn con bò đực. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.10:1.3` | *Atha kho bhāradvājagotto brāhmaṇo te balībadde gavesanto yena so vanasaṇḍo tenupasaṅkami; up...* |  | Rồi Bà-la-môn thuộc dòng họ Bhāradvāja trong lúc đi tìm những con bò đực ấy đã đi đến khu rừng kia; khi đến nơi, ông thấy ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.10:2.3` | *Ajjasaṭṭhiṁ na dissanti,* |  | Tính đến hôm nay đã sáu ngày không thấy; | Gate 1 warning NEGATION_REVIEW (RESOLVED_BY_EDIT): hiển thị tường minh phủ định 'na dissanti' ('không thấy') và giữ chuẩn 'sáu ngày'. |
| `sn7.10:7.2` | *Piṅgalā tilakāhatā;* |  | Bà vợ da nâu xỉn, lốm đốm tàn nhang | R1-11 (ACCEPTED): sát nghĩa 'tilakāhatā' (đốm phẳng giống hạt mè), bỏ giới hạn 'mặt'. |
| `sn7.10:7.3` | *Sottaṁ pādena bodheti,* |  | Lấy chân đá đánh thức lúc đang ngủ; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.10:9.3` | *Ajjasaṭṭhiṁ na dissanti,* |  | Tính đến hôm nay đã sáu ngày không thấy; | Gate 1 warning NEGATION_REVIEW (RESOLVED_BY_EDIT): sửa đồng bộ với sn7.10:2.3. |
| `sn7.10:14.2` | *piṅgalā tilakāhatā;* |  | Bà vợ da nâu xỉn, lốm đốm tàn nhang | R1-12 (ACCEPTED): sửa đồng bộ với sn7.10:7.2. |
| `sn7.10:16.3` | *Seyyathāpi, bho gotama, nikkujjitaṁ vā ukkujjeyya, paṭicchannaṁ vā vivareyya, mūḷhassa vā ma...* |  | Ví như, thưa Tôn giả Gotama, người dựng đứng lại những gì bị úp ngược, phơi bày ra những gì bị che kín, chỉ đường cho kẻ b... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.10:17.2` | *Acirūpasampanno panāyasmā bhāradvājo eko vūpakaṭṭho appamatto ātāpī pahitatto viharanto naci...* |  | Thọ đại giới chưa bao lâu, Tôn giả Bhāradvāja sống một mình, viễn ly, không phóng dật, nhiệt tâm, tinh cần; chẳng bao lâu,... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.10:18.4` | *suddhikañceva aggikā;* |  | Suddhika và Aggika; | R1-14 (ACCEPTED): khớp nhan đề SN 7.8 'Kinh Aggika (Aggikasutta)' (sn7_b02_t1.json) và đồng bộ kệ tóm tắt uddāna. |

### SN 7.11 — Kinh Người Cày Ruộng Bhāradvāja (*Kasibhāradvājasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.11:0.2` | *2. Upāsakavagga* |  | 2. Phẩm Cư Sĩ | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.11:0.3` | *Kasibhāradvājasutta* |  | Kinh Kasibhāradvāja | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.11:1.2` | *ekaṁ samayaṁ bhagavā magadhesu viharati dakkhiṇāgirismiṁ ekanāḷāyaṁ brāhmaṇagāme.* |  | Một thời, Thế Tôn trú tại xứ Ma-kiệt-đà, ở vùng núi Dakkhiṇāgiri, tại làng Bà-la-môn tên là Ekanāḷā. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.11:2.6` | *Tvampi, samaṇa, kasassu ca vapassu ca, kasitvā ca vapitvā ca bhuñjassū”ti.* |  | Này Sa-môn, ông cũng hãy cày và gieo hạt; sau khi cày và gieo hạt, hãy ăn.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.11:3.3` | *Kassako pucchito brūhi,* |  | Là người cày ruộng, khi được hỏi hãy nói rõ, | F03 (ACCEPTED): làm rõ đồng cách 'kassako' với chủ ngữ ngôi 2 của mệnh lệnh 'brūhi'. |
| `sn7.11:4.1` | *“Saddhā bījaṁ tapo vuṭṭhi,* |  | “Lòng tin là hạt giống, hạnh tự chế là mưa, | F01 MEDIUM (ACCEPTED): bổ sung hệ từ 'là' ở vế đầu song song 4.1b–4.4; giữ 'hạnh tự chế' cho 'tapo'. |
| `sn7.11:5.3` | *Saccaṁ karomi niddānaṁ,* |  | Chân thật Ta dùng làm việc cắt cỏ, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.11:5.4` | *soraccaṁ me pamocanaṁ.* |  | Đức nhu hòa là sự tháo ách của Ta. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.11:7.2` | *sā hoti amatapphalā;* |  | Có được quả bất tử; | F04 (ACCEPTED): bỏ 'vị', đồng bộ 'quả bất tử' với sn7.11:8.3. |
| `sn7.11:7.4` | *sabbadukkhā pamuccatī”ti.* |  | Được giải thoát khỏi mọi khổ đau.” | F05 (ACCEPTED): khôi phục thể bị động và cách xuất xứ 'sabbadukkhā pamuccati'. |
| `sn7.11:9.1` | *“Gāthābhigītaṁ me abhojaneyyaṁ,* |  | “Vật thực do tụng kệ, Ta chẳng nên thọ dụng, | F06 (MODIFIED): thêm 'nên' phản ánh 'abhojaneyyaṁ' và đồng bộ verbatim với sn7.9:7.1. |
| `sn7.11:9.4` | *Dhamme sati brāhmaṇa vuttiresā.* |  | Này Bà-la-môn, khi có Pháp, nếp sống là vậy. | F07 (MODIFIED): viết hoa đầu dòng và đồng bộ verbatim với sn7.9:7.4 ('Pháp', bỏ 'còn hiện hữu'). |
| `sn7.11:10.1` | *Aññena ca kevalinaṁ mahesiṁ,* |  | Nhưng bằng vật khác, đối với bậc Đại tiên viên mãn, | F09 (ACCEPTED): đổi 'với' thành 'đối với' gỡ cú pháp treo, giữ ánh xạ 1–1. |
| `sn7.11:10.4` | *Khettañhi taṁ puññapekkhassa hotī”ti.* |  | Vì đó chính là thửa ruộng cho người mong cầu phước đức.” | F08 (ACCEPTED): viết hoa 'Vì' đầu dòng kệ. |

### SN 7.12 — Kinh Udaya (*Udayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.12:0.3` | *Udayasutta* |  | Kinh Udaya | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.12:1.3` | *Atha kho udayo brāhmaṇo bhagavato pattaṁ odanena pūresi.* |  | Rồi Bà-la-môn Udaya sớt cơm đầy bình bát của Thế Tôn. | F10 (ACCEPTED): 'đổ đầy' → 'sớt cơm đầy' đúng ngữ vực cúng dường. |
| `sn7.12:1.5` | *tatiyampi kho udayo brāhmaṇo bhagavato pattaṁ odanena pūretvā bhagavantaṁ etadavoca:* |  | Lần thứ ba, Bà-la-môn Udaya sau khi sớt cơm đầy bình bát của Thế Tôn, liền nói với Thế Tôn: | F10 (ACCEPTED): sửa đồng bộ với sn7.12:1.3. |
| `sn7.12:1.6` | *“pakaṭṭhakoyaṁ samaṇo gotamo punappunaṁ āgacchatī”ti.* |  | “Vị Sa-môn Gotama này thật dai dẳng, cứ đến hết lần này đến lần khác!” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.12:2.2` | *Punappunaṁ vassati devarājā;* |  | Hết lần này đến lần khác, vị thiên vương đổ mưa; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.12:4.1` | *Punappunaṁ khīranikā duhanti,* |  | Hết lần này đến lần khác, người chăn bò vắt sữa, | F12 (ACCEPTED): 'người làm sữa vắt sữa' → 'người chăn bò vắt sữa' (kết hợp F11). |
| `sn7.12:4.3` | *Punappunaṁ kilamati phandati ca,* |  | Hết lần này đến lần khác, mệt mỏi và vùng vẫy, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.12:5.4` | *Na punappunaṁ jāyati bhūripañño”ti.* |  | Bậc đại trí tuệ chẳng còn sinh ra hết lần này đến lần khác nữa.” | F13 (MODIFIED): gỡ mơ hồ logic, khớp điệp từ 'punappunaṁ' và 'jāyati' (5.1), chốt bằng 'nữa'. |

### SN 7.13 — Kinh Devahita (*Devahitasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.13:0.3` | *Devahitasutta* |  | Kinh Devahita | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.13:1.3` | *āyasmā ca upavāṇo bhagavato upaṭṭhāko hoti.* |  | và Tôn giả Upavāṇa là thị giả của Thế Tôn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.13:1.5` | *“iṅgha me tvaṁ, upavāṇa, uṇhodakaṁ jānāhī”ti.* |  | “Này Upavāṇa, hãy tìm nước nóng cho Ta.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.13:2.4` | *kiṁ nu yācitumāgato”ti.* |  | Đã đến đây để xin điều gì?” | F02 MEDIUM (ACCEPTED): tỉnh lược 'Ông' tự chèn, nhất quán 'Tôn giả' từ 2.1. |
| `sn7.13:4.4` | *tassa icchāmi hātave”ti.* |  | Tôi muốn mang về cho Ngài.” | F16 (ACCEPTED): đúng tặng cách 'tassa' ('cho Ngài') và tự nhiên cú pháp. |
| `sn7.13:5.1` | *Atha kho devahito brāhmaṇo uṇhodakassa kājaṁ purisena gāhāpetvā phāṇitassa ca puṭaṁ āyasmato...* |  | Rồi Bà-la-môn Devahita sai một người mang một gánh nước nóng và dâng một gói đường mật cho Tôn giả Upavāṇa. | F14 (ACCEPTED): 'đòn gánh nước nóng' → 'một gánh nước nóng' sát nghĩa 'kāja'. |
| `sn7.13:6.2` | *Sammodanīyaṁ kathaṁ sāraṇīyaṁ vītisāretvā ekamantaṁ nisīdi.* |  | Sau khi trao đổi những lời chào hỏi thân hữu, đáng ghi nhớ, ông ngồi xuống một bên. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.13:8.1` | *“Pubbenivāsaṁ yo vedī,* |  | “Ai biết rõ các đời sống quá khứ, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn7.13:8.3` | *Atho jātikkhayaṁ patto,* |  | Lại đạt đến sự đoạn tận tái sinh, | F15 (ACCEPTED): mở gọn cụm nén chữ 'jātikkhayaṁ patto'. |

### SN 7.14 — Kinh Đại Phú Hộ (*Mahāsālasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.14:0.3` | *Mahāsālasutta* |  | Kinh Đại Phú Hộ (Mahāsālasutta) | Đồng bộ chính tả MS và chuẩn Đ (U+0110) thay ký tự lỗi Đ (U+00D0) trong bản số hóa HTMC trên toàn lô: Mahāsāla, Mānatthaddha (sửa lỗi Mànatthada), Paccanīka / Paccanīkasāta (sửa lỗi Paccaniika / Paccaniikasàta). |
| `sn7.14:1.2` | *Atha kho aññataro brāhmaṇamahāsālo lūkho lūkhapāvuraṇo yena bhagavā tenupasaṅkami; upasaṅkam...* |  | Bấy giờ, một vị Bà-la-môn đại phú kia, dáng vẻ xơ xác, khoác áo choàng thô xấu, đi đến chỗ Thế Tôn; khi đến nơi, ông trao ... | Dịch lūkhapāvuraṇo là ‘khoác áo choàng thô xấu’ (pāvuraṇa = áo choàng/áo ngoài thế tục) để tránh nhầm với ‘y’ (cīvara) của người xuất gia. |
| `sn7.14:1.7` | *“Tena hi tvaṁ, brāhmaṇa, imā gāthāyo pariyāpuṇitvā sabhāyaṁ mahājanakāye sannipatite puttesu...* |  | “Vậy thì, này Bà-la-môn, ông hãy học thuộc lòng những bài kệ này, rồi khi đại chúng tụ họp đông đảo trong hội trường và cá... | Sửa số nhiều imā gāthāyo (những bài kệ này, gồm 5 bài kệ) thay vì số ít trong bản HTMC; dịch sabhā là ‘hội trường’ (council hall/assembly hall). |
| `sn7.14:3.3` | *Rakkhasā puttarūpena,* |  | loài quỷ La-sát đội lốt con trai, | Hiệu đính thuật ngữ: rakkhasā = quỷ La-sát (rākṣasa/demon), phân biệt rạch ròi với yakkha = Dạ-xoa. Đồng thời áp dụng thống nhất tại sn7.14:9.3. |
| `sn7.14:8.1` | *“Yehi jātehi nandissaṁ,* |  | “Khi chúng sinh ra, tôi đã mừng vui, | Bilara EN Sujato để trống toàn bộ 20 khóa lặp kệ (sn7.14:8.1–12.4). Bản dịch tiếng Việt khôi phục đầy đủ 1–1 theo MS Pāli, đổi dấu ngoặc đơn ‘…’ thành ngoặc kép ngoài “…” đúng nguyên bản MS và chỉnh ‘cha ơi, cha ơi’ ở 9.2. |
| `sn7.14:13.6` | *Paṭiggahesi bhagavā anukampaṁ upādāya.* |  | Thế Tôn đã thọ nhận vì lòng thương tưởng. | Hiệu đính anukampaṁ upādāya = ‘vì lòng thương tưởng’ (sympathy/compassion), phân biệt với mettā (lòng từ) trong bản HTMC. |
| `sn7.14:13.8` | *“abhikkantaṁ, bho gotama …pe…* |  | “Thật vi diệu thay, thưa Tôn giả Gotama! … | Kế thừa nguyên văn TM cho các cặp đoạn quy y tại sn7.14:13.8–13.9, sn7.15:7.2–7.3 và sn7.16:4.2–4.3 (dấu “ mở ở đoạn đầu và dấu ” đóng ở đoạn sau, tổng dq=0 cho mỗi bài kinh). |

### SN 7.15 — Kinh Mānatthaddha (*Mānatthaddhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.15:2.2` | *atthikassīdha brāhmaṇa;* |  | đối với người cầu lợi ích ở đây, này Bà-la-môn; | Hiệu đính hai lỗi ngữ nghĩa lớn trong HTMC: (1) atthikassīdha (= atthikassa + idha) là ‘đối với người cầu lợi ích ở đây’, không phải ‘ở đây không có ai, Bà-la-môn nên biết’; (2) anubrūhaye (anu-√brūh: vun bồi, phát triển, theo đuổi) bị HTMC nhầm với √brū (nói lên cho biết). |
| `sn7.15:3.5` | *“acchariyaṁ vata bho, abbhutaṁ vata bho.* |  | “Thật kỳ lạ thay! Thật hy hữu thay! | Kế thừa nguyên văn TM (diễn đạt gọn thán từ vata bho bằng ‘thay!’). |
| `sn7.15:3.10` | *Yato te mayi cittaṁ pasannan”ti.* |  | Vì tâm ông đã sinh lòng tịnh tín nơi Ta.” | Hiệu đính lỗi đọc nhầm câu trần thuật nhân quả thành câu hỏi trong HTMC: yato ở đây là liên từ chỉ nguyên nhân (‘vì/bởi vì’), không phải nghi vấn từ (‘từ đâu đến?’). |
| `sn7.15:4.4` | *kyassu sādhu supūjitā”ti.* |  | những ai nên được khéo tôn kính?” | R1-06 (ACCEPTED): giữ song đối với 4.3 ('apacitā assu') và chọn 'khéo tôn kính' hợp ngữ cảnh gia đình/thầy trò. |
| `sn7.15:5.7` | *Tyassu sādhu supūjitā.* |  | họ nên được khéo tôn kính. | R1-06 (ACCEPTED): sửa câu đáp đồng bộ tuyệt đối với câu hỏi sn7.15:4.4. |
| `sn7.15:6.3` | *Nihacca mānaṁ athaddho,* |  | hãy hạ bỏ kiêu mạn, không còn cứng đầu, | R1-07 (ACCEPTED): trả đúng tính từ vị ngữ 'athaddho' (chơi chữ Mānatthaddha) và bỏ chữ 'mạn' trùng lặp. |

### SN 7.16 — Kinh Paccanīka (*Paccanīkasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.16:1.2` | *Tena kho pana samayena paccanīkasāto nāma brāhmaṇo sāvatthiyaṁ paṭivasati.* |  | Lúc bấy giờ, tại Xá-vệ có một vị Bà-la-môn tên là Paccanīkasāta đang sinh sống. | Giữ nguyên nhân danh Paccanīkasāta chuẩn MS (nghĩa đen: kẻ ưa chống đối / thích nói ngược, paccanīka + sāta), không thêm lời giải thích ngoài bản gốc Pāli như bản EN Sujato. |
| `sn7.16:1.8` | *“bhaṇa samaṇadhamman”ti.* |  | “Này Sa-môn, hãy thuyết Pháp đi.” | R1-08 (REJECTED): giữ cách tách truyền thống 'bhaṇa, samaṇa, dhammaṁ'; lưu chú cách ghép MS 'samaṇadhamman'. |
| `sn7.16:2.1` | *“Na paccanīkasātena,* |  | “Đối với kẻ ưa chống đối, | Hiệu đính triệt để sai lệch và phần thêm câu của HTMC (bản HTMC tự thêm ‘Không thuyết pháp với ông, Này Paccanìka!’ và ‘Làm sao nói tốt đẹp / Vị ấy nói tốt đẹp’ không hề có trong Pāli MS). Giữ đúng 8 dòng kệ MS và chơi chữ paccanīkasāta. |
| `sn7.16:4.2` | *“abhikkantaṁ, bho gotama, abhikkantaṁ, bho gotama …pe…* |  | “Thật vi diệu thay, thưa Tôn giả Gotama! Thật vi diệu thay, thưa Tôn giả Gotama! … | R1-10 (ACCEPTED): thống nhất '…pe…' → '…' trên toàn lô sn7_b05 và các lô SN 7 trước (sn7.2–sn7.9). |

### SN 7.17 — Kinh Navakammika (*Navakammikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.17:0.2` | *2. Upāsakavagga* |  | 2. Phẩm Cư Sĩ (Upāsakavagga) | Đồng bộ chính tả MS cho toàn bộ 6 bài kinh và tên riêng trong lô sn7_b06: Navakammika, Kaṭṭhahāra, Mātuposaka, Bhikkhaka, Saṅgārava, Khomadussa, Bhāradvāja, Ānanda (sửa các lỗi OCR/mất dấu phụ của bản số hóa HTMC như Bhàradvàa, Bharadvāja, Katthahàra, Màtaposaka, Sangàrava, Khomadusa). |
| `sn7.17:1.2` | *Tena kho pana samayena navakammikabhāradvājo brāhmaṇo tasmiṁ vanasaṇḍe kammantaṁ kārāpeti.* |  | Lúc bấy giờ, Bà-la-môn Navakammika Bhāradvāja đang sai người làm công việc trong khu rừng ấy. | Khôi phục nghĩa sai khiến của động từ kārāpeti ('sai người làm', đồng bộ với kārāpento ở 1.5 và 1.6); bản HTMC làm mất nghĩa sai khiến ở 1.2 và tự thêm 'về củi gỗ' ở 1.5 không có trong MS Pāli. |
| `sn7.17:1.3` | *Addasā kho navakammikabhāradvājo brāhmaṇo bhagavantaṁ aññatarasmiṁ sālarukkhamūle nisinnaṁ p...* |  | Bà-la-môn Navakammika Bhāradvāja thấy Thế Tôn đang ngồi kiết-già dưới một gốc cây sa-la nọ, lưng giữ thẳng, an trú niệm tr... | Khôi phục tên cây sālarukkhamūle ('gốc cây sa-la nọ') và họ Bhāradvāja bị lược trong bản HTMC. |
| `sn7.17:2.1` | *“Ke nu kammantā karīyanti,* |  | “Những công việc gì đang được làm, | R1-05 (ACCEPTED): đánh dấu số nhiều 'ke ... kammantā', thì tiếp diễn bị động 'karīyanti' và bỏ chữ 'ra'. |
| `sn7.17:3.2` | *Ucchinnamūlaṁ me vanaṁ visūkaṁ;* |  | Khu rừng của Ta đã bị chặt tận gốc, khô tàn; | R1-06 (ACCEPTED): thêm dấu bị động 'bị' cho 'ucchinnamūlaṁ', giữ 'khô tàn' theo chú giải 'visūkaṁ'/'visukkhaṁ', viết hoa đầu dòng kệ (R1-13). |
| `sn7.17:3.3` | *Svāhaṁ vane nibbanatho visallo,* |  | Vậy nên ở trong rừng, Ta sạch bụi rậm, hết mũi tên; | R1-07 (ACCEPTED): khôi phục liên từ 'so' trong 'svāhaṁ' ('Vậy nên'), viết hoa đầu dòng kệ (R1-13). |

### SN 7.18 — Kinh Người Kiếm Củi (*Kaṭṭhahārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.18:1.2` | *Tena kho pana samayena aññatarassa bhāradvājagottassa brāhmaṇassa sambahulā antevāsikā kaṭṭh...* |  | Lúc bấy giờ, nhiều thanh niên đệ tử đi kiếm củi của một vị Bà-la-môn kia thuộc dòng họ Bhāradvāja đi đến khu rừng ấy; khi ... | Bám sát tuyệt đối MS Pāli: giữ 'trong khu rừng ấy' (tasmiṁ vanasaṇḍe), không chép nhầm 'dưới gốc cây sa-la' từ EN Sujato (vốn bị lặp từ sn7.17:1.3). Tương tự ở sn7.18:1.4 MS chỉ có samaṇo, không thêm Gotama như EN. |
| `sn7.18:1.7` | *Disvāna yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavantaṁ gāthāya ajjhabhāsi:* |  | Thấy vậy, ông đi đến chỗ Thế Tôn; khi đến nơi, ông nói kệ với Thế Tôn: | Hiệu đính chủ ngữ số ít tenupasaṅkami / ajjhabhāsi ('ông', chỉ riêng Bà-la-môn Bhāradvājagotta), sửa lỗi dịch số nhiều 'họ' trong bản HTMC. |
| `sn7.18:2.3` | *Aniñjamānena ṭhitena vaggunā,* |  | Bất động, vững chãi và thanh nhã, | R1-01 MEDIUM (ACCEPTED): sửa 'uy nghi' → 'thanh nhã' sát nghĩa 'vaggunā', trả đúng trật tự 'aniñjamānena ṭhitena vaggunā', viết hoa đầu dòng kệ (R1-13). |
| `sn7.18:3.1` | *Na yattha gītaṁ napi yattha vāditaṁ,* |  | Nơi chẳng có tiếng hát, cũng chẳng có nhạc đàn, | Hiệu đính lỗi từ vựng lớn trong bản HTMC: vāditaṁ là nhạc đàn/nhạc khí (đi cặp với gītaṁ = ca hát), không phải 'nói năng' (vaditaṁ). Ở 3.2 dịch muni là 'bậc ẩn sĩ' thay cho 'Thánh nhơn'. |
| `sn7.18:4.1` | *Maññāmahaṁ lokādhipatisahabyataṁ,* |  | Tôi nghĩ ngài cầu cộng trú cùng chúa tể thế gian, | R1-09 (ACCEPTED): sửa 'đồng sinh' → 'cộng trú' sát nghĩa 'sahabyatā'. |
| `sn7.18:4.2` | *Ākaṅkhamāno tidivaṁ anuttaraṁ;* |  | Ước mong chốn thiên giới vô thượng; | Áp dụng thuật ngữ khóa cứng tidivaṁ = 'chốn thiên giới' (sửa cách dịch gây nhầm với tam thiên đại thiên thế giới 'Tam thiên' của bản HTMC). |
| `sn7.18:5.2` | *Anekadhātūsu puthū sadāsitā;* |  | Thường nương bám đa dạng nơi nhiều giới sai biệt, | Hiệu đính lỗi đọc nhầm văn bản Pāli trong bản HTMC: puthū là tính từ 'đa dạng/nhiều thứ', không phải 'kẻ phàm phu' (puthujjana). Ở 6.1 asito = 'không nương tựa' (a + sita, đối ứng sadāsitā ở 5.2, không lấy nghĩa 'lưỡi liềm/ăn' của mục tra tự động trong dict_lookup.json). |
| `sn7.18:5.4` | *Sabbā mayā byantikatā samūlikā.* |  | Tất cả đều đã được Ta chấm dứt tận gốc. | R1-10 (ACCEPTED): khử lặp 'tận diệt tận gốc' → 'chấm dứt tận gốc', viết hoa đầu dòng kệ (R1-13). |
| `sn7.18:6.3` | *Pappuyya sambodhimanuttaraṁ sivaṁ,* |  | Đạt đến sự giác ngộ vô thượng, an ổn, | R1-11 (ACCEPTED): chỉnh trật tự tiếng Việt tự nhiên cho 'sambodhimanuttaraṁ sivaṁ'. |
| `sn7.18:6.4` | *Jhāyāmahaṁ brahma raho visārado”ti.* |  | Ta thiền định nơi thanh vắng, này Bà-la-môn, không hề sợ hãi.” | Khôi phục hô cách thi ca brahma ('này Bà-la-môn') bị lược trong bản HTMC. |
| `sn7.18:7.2` | *“abhikkantaṁ, bho gotama, abhikkantaṁ, bho gotama …pe…* |  | “Thật vi diệu thay, thưa Tôn giả Gotama! Thật vi diệu thay, thưa Tôn giả Gotama! … | R1-08 (MODIFIED): bỏ chú thích biên tập '(như trên) …', thống nhất '…' theo sn7.17:4.2 và sn7_b03–b05. |
| `sn7.18:7.3` | *ajjatagge pāṇupetaṁ saraṇaṁ gatan”ti.* |  | từ hôm nay trở đi, trọn đời quy y.” | Kế thừa nguyên văn TM nối tiếp dấu lược … (như trên) … ở sn7.18:7.2; đóng ngoặc kép cong cân bằng với mở ngoặc ở 7.2. |

### SN 7.19 — Kinh Người Nuôi Mẹ (*Mātuposakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.19:2.1` | *Yo mātaraṁ pitaraṁ vā,* |  | Ai đối với mẹ hay cha, | Chỉnh nhẹ TM 'Kẻ nào có mẹ hay có cha,' để khớp chính xác cú pháp MS mātaraṁ pitaraṁ vā làm tân ngữ của posati ('nuôi dưỡng'); đồng thời ở 2.4 dịch paṇḍitā là 'bậc trí giả' (thay cho 'bậc Hiền Thánh' của HTMC) và giữ nguyên cấu trúc mở ngoặc ở 1.6 đến đóng ngoặc ở 2.6 theo MS (1.7 kết bằng pasavatīti không đóng ngoặc kép). |
| `sn7.19:2.2` | *macco dhammena posati;* |  | Là người đúng pháp nuôi dưỡng; | R1-02 MEDIUM (ACCEPTED): sửa 'làm người' → 'Là người' tránh mơ hồ đạo đức ngoài gốc cho 'macco', viết hoa đầu dòng kệ (R1-13). |
| `sn7.19:2.4` | *mātāpitūsu paṇḍitā;* |  | Nơi mẹ cha, các bậc trí giả | R1-12 (ACCEPTED): thêm 'các' đánh dấu số nhiều 'paṇḍitā', viết hoa đầu dòng kệ (R1-13). |
| `sn7.19:3.2` | *“abhikkantaṁ, bho gotama, abhikkantaṁ, bho gotama …pe…* |  | “Thật vi diệu thay, thưa Tôn giả Gotama! Thật vi diệu thay, thưa Tôn giả Gotama! … | R1-08 (MODIFIED): bỏ chú thích biên tập '(như trên) …', thống nhất '…' theo sn7.17:4.2 và sn7_b03–b05. |

### SN 7.20 — Kinh Người Khất Thực (*Bhikkhakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.20:1.4` | *“ahampi kho, bho gotama, bhikkhako, bhavampi bhikkhako, idha no kiṁ nānākaraṇan”ti?* |  | “Thưa Tôn giả Gotama, tôi cũng là người khất thực, Tôn giả cũng là người khất thực; vậy ở đây giữa chúng ta có gì khác biệt?” | Gate 1 warning NEGATION_REVIEW (RESOLVED_BY_EXPLANATION): 'no' là đại từ enclitic ngôi 1 số nhiều sở hữu cách ('giữa chúng ta'), không phải phủ định. |
| `sn7.20:2.2` | *yāvatā bhikkhate pare;* |  | Chỉ vì khất thực nơi người khác; | R1-13 (ACCEPTED): bổ sung 'vì' và 'khác' cho 'tena ... yāvatā ... pare'; đồng thời chuẩn hóa viết hoa đầu dòng kệ sn7.17–7.19 (15 dòng thuần túy + 6 dòng chỉnh lời). |
| `sn7.20:2.3` | *Vissaṁ dhammaṁ samādāya,* |  | Nhận giữ pháp bất chánh, | R1-14 (REJECTED): giữ 'Nhận giữ pháp bất chánh,' khớp dhp266:3 (dhp_b07_final.json), TM, Spk/Dhp-a và Norman. |
| `sn7.20:2.4` | *bhikkhu hoti na tāvatā.* |  | Chưa hẳn là Tỷ-kheo. | R1-15 (ACCEPTED): sửa 'Chưa thể thành' → 'Chưa hẳn là' sát động từ 'hoti', giữ nhịp 5 chữ. |
| `sn7.20:3.2` | *bāhitvā brahmacariyaṁ;* |  | Gạt bỏ, sống Phạm hạnh, | Dịch bám sát MS SN (bāhitvā brahmacariyaṁ, tương ứng Dhp 267 brahmacariyavā) và giữ đúng mạch 5 chữ kế thừa TM 3.1 ('Ai ở đây phước, ác,') và 3.3 ('Thẩm sát bước giữa đời,'). |
| `sn7.20:4.2` | *“abhikkantaṁ, bho gotama, abhikkantaṁ, bho gotama …pe…* |  | “Thật vi diệu thay, thưa Tôn giả Gotama! Thật vi diệu thay, thưa Tôn giả Gotama! … | R1-08 (MODIFIED): bỏ chú thích biên tập '(như trên) …', thống nhất '…' theo sn7.17:4.2 và sn7_b03–b05. |

### SN 7.21 — Kinh Saṅgārava (*Saṅgāravasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.21:1.2` | *Tena kho pana samayena saṅgāravo nāma brāhmaṇo sāvatthiyaṁ paṭivasati udakasuddhiko, udakena...* |  | Lúc bấy giờ, tại Xá-vệ có một Bà-la-môn tên là Saṅgārava cư trú; ông là người tu hạnh thanh tịnh bằng nước, tin rằng nhờ n... | Giữ đúng trật tự thời gian MS sāyaṁ pātaṁ ('buổi chiều và buổi sáng', cả EN Sujato lẫn HTMC đều đảo ngược), phân biệt parisuddhiṁ ở 1.2 với suddhiṁ ở 1.5/2.4/2.8 và dịch đầy đủ 2.6, 2.8 (EN Sujato lược bớt). |
| `sn7.21:1.4` | *Sāvatthiyaṁ piṇḍāya caritvā pacchābhattaṁ piṇḍapātapaṭikkanto yena bhagavā tenupasaṅkami; up...* |  | Sau khi khất thực ở Xá-vệ, dùng bữa xong, sau khi từ buổi khất thực trở về, Tôn giả đi đến chỗ Thế Tôn; khi đến nơi, Tôn g... | R1-03 MEDIUM (ACCEPTED): sửa thì/thể phân từ quá khứ 'piṇḍapātapaṭikkanto' → 'sau khi từ buổi khất thực trở về'. |
| `sn7.21:3.1` | *“Dhammo rahado brāhmaṇa sīlatittho,* |  | “Này Bà-la-môn, Pháp là hồ nước với bến tắm là giới, | Đồng bộ chính xác với bài kệ song song sn7.9:15.1–4 và kế thừa nguyên văn TM ở 3.2–3.3; dịch sát anallagattāva ('thân chẳng hề ướt nước', sửa cách dịch 'tay chân trong sạch' trong bản HTMC). |
| `sn7.21:3.2` | *Anāvilo sabbhi sataṁ pasattho;* |  | Không vẩn đục, được các bậc hiền tán thán giữa những người lành; | R1-16 (ACCEPTED): làm rõ số nhiều và cách của 'sabbhi sataṁ pasattho' → 'được các bậc hiền tán thán giữa những người lành;'. |
| `sn7.21:4.2` | *“abhikkantaṁ, bho gotama, abhikkantaṁ, bho gotama …pe…* |  | “Thật vi diệu thay, thưa Tôn giả Gotama! Thật vi diệu thay, thưa Tôn giả Gotama! … | R1-08 (MODIFIED): bỏ chú thích biên tập '(như trên) …', thống nhất '…' theo sn7.17:4.2 và sn7_b03–b05. |

### SN 7.22 — Kinh Khomadussa (*Khomadussasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn7.22:1.2` | *ekaṁ samayaṁ bhagavā sakkesu viharati khomadussaṁ nāmaṁ sakyānaṁ nigamo.* |  | Một thời, Thế Tôn trú tại xứ Thích-ca, ở thị trấn tên là Khomadussa của dân Thích-ca. | R1-17 (ACCEPTED): sửa 'xứ Sakka ... dân Sakka' → 'xứ Thích-ca ... dân Thích-ca' tránh nhầm Thiên chủ Đế-thích, đồng bộ DN 3/20/27/29. |
| `sn7.22:1.4` | *Tena kho pana samayena khomadussakā brāhmaṇagahapatikā sabhāyaṁ sannipatitā honti kenacideva...* |  | Lúc bấy giờ, các Bà-la-môn và gia chủ ở Khomadussa đang tụ họp tại hội trường vì một công việc nào đó, và trời đang mưa lấ... | Chuyển tải trọn vẹn nghĩa ekamekaṁ phusāyati ('mưa lất phất từng hạt') và ở 1.8 giữ sắc thái khinh miệt số nhiều của hậu tố -ka trong muṇḍakā samaṇakā ('Những gã đầu trọc, lũ Sa-môn hèn mọn kia là ai?'). |
| `sn7.22:2.2` | *Santo na te ye na vadanti dhammaṁ;* |  | Chẳng phải thiện nhân, những ai không nói đúng Pháp; | R1-18 (REJECTED): giữ 'nói đúng Pháp' nối mạch chơi chữ với 'sabhādhammaṁ' ở 1.8. |
| `sn7.22:2.3` | *Rāgañca dosañca pahāya mohaṁ,* |  | Từ bỏ tham, sân, si, | Hiệu đính lỗi sai pháp số nghiêm trọng của bản HTMC ('tham, sân và ái'), khôi phục đúng MS mohaṁ ('si') theo TM. Ở 2.2 bám sát MS ye na vadanti dhammaṁ ('những ai không nói đúng Pháp'), tránh lỗi EN Sujato ('speak against principle'). |
| `sn7.22:3.3` | *Seyyathāpi, bho gotama, nikkujjitaṁ vā ukkujjeyya, paṭicchannaṁ vā vivareyya, mūḷhassa vā ma...* |  | Thưa Tôn giả Gotama, cũng như người dựng thẳng lại những gì bị úp ngược, phơi bày ra những gì bị che kín, chỉ đường cho kẻ... | R1-19 (REJECTED): bảo lưu nguyên văn ví dụ quy y TM toàn kho. |
| `sn7.22:3.5` | *Upāsake no bhavaṁ gotamo dhāretu ajjatagge pāṇupete saraṇaṁ gate”ti.* |  | Mong Tôn giả Gotama nhận chúng tôi làm các cư sĩ, từ hôm nay trở đi cho đến trọn đời quy y.” | Gate 1 warning NEGATION_REVIEW (RESOLVED_BY_EXPLANATION): 'no' là đại từ enclitic ngôi 1 số nhiều đối cách ('chúng tôi'), không phải phủ định. |
| `sn7.22:3.6` | *Upāsakavaggo dutiyo.* |  | Phẩm Cư Sĩ thứ hai. | Bổ sung đầy đủ phần kết Phẩm Cư Sĩ thứ hai (3.6), kệ tóm tắt uddāna 12 bài kinh (4.0–4.6, đồng bộ tên MS Navakammika, Mānatthaddha, Paccanīka, Saṅgārava, Khomadussa với tiêu đề từng kinh trong Phẩm 2) và lời kết Brāhmaṇasaṁyutta (4.7) theo mẫu sn2.30/sn3.25/sn4.25. |

### SN 8.1 — Kinh Xuất Ly (*Nikkhantasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn8.1:0.2` | *1. Vaṅgīsavagga* |  | 1. Phẩm Vaṅgīsa (Vaṅgīsavagga) | Thuộc Vaṅgīsasaṁyutta (SN 8), chuẩn hóa chính tả MS cho toàn lô: Vaṅgīsa, Vaṅgīsavagga, Nigrodhakappa, Aggāḷava, Āḷavī, Ānanda, Aratī (khắc phục lỗi OCR/bản số hóa HTMC như Vangìa, Vangìsa, Āḷavi, Aggālava, Aggàvi, Aggàlavi, Anàthapinkika). |
| `sn8.1:0.3` | *Nikkhantasutta* |  | Kinh Bước Ra (Nikkhantasutta) | R1-001 (ACCEPTED) |
| `sn8.1:1.1` | *Evaṁ me sutaṁ—* |  | Tôi đã nghe như vầy: | Kế thừa nguyên văn TM và quy chuẩn hiến pháp v1.1.0-LOCKED (evam_me_sutam). |
| `sn8.1:1.2` | *ekaṁ samayaṁ āyasmā vaṅgīso āḷaviyaṁ viharati aggāḷave cetiye āyasmatā nigrodhakappena upajj...* |  | Một thời, Tôn giả Vaṅgīsa trú tại Āḷavī, ở ngôi đền Aggāḷava, cùng với vị thầy tế độ là Tôn giả Nigrodhakappa. | Hiệu đính upajjhāyena thành 'vị thầy tế độ' (phân biệt với ācariya = giáo thọ sư), đồng thời chuẩn hóa chính tả MS Āḷavī, Aggāḷava, Vaṅgīsa, Nigrodhakappa. |
| `sn8.1:1.4` | *Atha kho sambahulā itthiyo samalaṅkaritvā yena aggāḷavako ārāmo tenupasaṅkamiṁsu vihārapekkh...* |  | Bấy giờ, có một số đông phụ nữ trang điểm lộng lẫy đi đến khu vườn Aggāḷava để xem tịnh xá. | Khôi phục địa danh aggāḷavako bị lược trong bản HTMC và thể hiện sắc thái tiền tố sam- trong samalaṅkaritvā (trang điểm lộng lẫy). |
| `sn8.1:1.5` | *Atha kho āyasmato vaṅgīsassa tā itthiyo disvā anabhirati uppajjati, rāgo cittaṁ anuddhaṁseti.* |  | Rồi khi thấy những người phụ nữ ấy, nơi Tôn giả Vaṅgīsa phát sinh sự không hoan hỷ, lòng tham dục quấy nhiễu tâm. | R1-002 (ACCEPTED); R1-003 (ACCEPTED) |
| `sn8.1:1.7` | *“alābhā vata me, na vata me lābhā; dulladdhaṁ vata me, na vata me suladdhaṁ;* |  | “Thật bất lợi cho ta, thật không có lợi cho ta! Thật bất hạnh cho ta, thật không may cho ta! | Bảo toàn đủ 4 vế cảm thán trong MS Pāli (bản EN Sujato gộp còn 2 vế). |
| `sn8.1:1.8` | *yassa me anabhirati uppannā, rāgo cittaṁ anuddhaṁseti, taṁ kutettha labbhā, yaṁ me paro anab...* |  | Nơi ta đây sự không hoan hỷ đã phát sinh, lòng tham dục quấy nhiễu tâm; làm sao ở đây có thể có việc người khác xua tan sự... | R1-002 (ACCEPTED); R1-004 (ACCEPTED) |
| `sn8.1:1.9` | *Yannūnāhaṁ attanāva attano anabhiratiṁ vinodetvā abhiratiṁ uppādeyyan”ti.* |  | Hay là chính ta hãy tự mình xua tan sự không hoan hỷ và làm phát sinh sự hoan hỷ cho chính ta?” | R1-002 (ACCEPTED) |
| `sn8.1:1.10` | *Atha kho āyasmā vaṅgīso attanāva attano anabhiratiṁ vinodetvā abhiratiṁ uppādetvā tāyaṁ velā...* |  | Rồi Tôn giả Vaṅgīsa, sau khi tự mình xua tan sự không hoan hỷ và làm phát sinh sự hoan hỷ cho chính mình, ngay lúc ấy đã n... | R1-002 (ACCEPTED) |
| `sn8.1:2.3` | *Vitakkā upadhāvanti,* |  | vậy mà những ý nghĩ này xông tới, | R1-005 (ACCEPTED) |
| `sn8.1:2.4` | *pagabbhā kaṇhato ime.* |  | táo tợn thay, từ Kẻ Đen Tối. | R1-005 (ACCEPTED) |
| `sn8.1:3.1` | *Uggaputtā mahissāsā,* |  | Dẫu những con dòng Ugga, đại cung thủ, | R1-006 (ACCEPTED); R1-007 (ACCEPTED) |
| `sn8.1:3.3` | *Samantā parikireyyuṁ,* |  | có bủa vây ta khắp mọi phía, | R1-007 (ACCEPTED) |
| `sn8.1:3.4` | *sahassaṁ apalāyinaṁ.* |  | cả một ngàn người chẳng biết bỏ chạy; | R1-007 (ACCEPTED) |
| `sn8.1:4.1` | *Sacepi etato bhiyyo,* |  | dầu cho còn nhiều hơn thế nữa, | R1-007 (ACCEPTED) |
| `sn8.1:4.4` | *dhamme samhi patiṭṭhitaṁ.* |  | vì ta an trú vững chắc trong Pháp của mình. | R1-008 (ACCEPTED) |
| `sn8.1:5.3` | *Nibbānagamanaṁ maggaṁ,* |  | con đường đến Niết-bàn, | R1-009 (ACCEPTED) |
| `sn8.1:6.4` | *na me maggampi dakkhasī”ti.* |  | ngay đường ta đi, ngươi cũng chẳng thấy.” | Kế thừa mệnh đề TM nhưng chỉnh đại từ 'Ta' viết hoa thành 'ta' viết thường vì người nói ở đây là Tôn giả Vaṅgīsa (không phải Đức Phật). |

### SN 8.2 — Kinh Bất Lạc (*Aratīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn8.2:0.3` | *Aratīsutta* |  | Kinh Bất Lạc (Aratīsutta) | Bảo toàn trường âm MS 'Aratī' ở tên kinh, phân biệt với danh từ 'arati' trong kệ 2.1 (chán nản). |
| `sn8.2:1.1` | *Ekaṁ samayaṁ …pe… āyasmā vaṅgīso āḷaviyaṁ viharati aggāḷave cetiye āyasmatā nigrodhakappena ...* |  | Một thời, … Tôn giả Vaṅgīsa trú tại Āḷavī, ở ngôi đền Aggāḷava, cùng với vị thầy tế độ là Tôn giả Nigrodhakappa. | Giữ dấu tỉnh lược … của MS (…pe…) và hiệu đính lỗi OCR Aggàvi của bản HTMC thành Aggāḷava. |
| `sn8.2:1.2` | *Tena kho pana samayena āyasmā nigrodhakappo pacchābhattaṁ piṇḍapātapaṭikkanto vihāraṁ pavisa...* |  | Lúc bấy giờ, Tôn giả Nigrodhakappa sau bữa ăn, đi khất thực trở về liền vào tịnh xá, đến chiều tối hoặc vào lúc thích hợp ... | R1-010 (ACCEPTED) |
| `sn8.2:1.3` | *Tena kho pana samayena āyasmato vaṅgīsassa anabhirati uppannā hoti, rāgo cittaṁ anuddhaṁseti.* |  | Bấy giờ, nơi Tôn giả Vaṅgīsa phát sinh sự không hoan hỷ, lòng tham dục quấy nhiễu tâm. | R1-002 (ACCEPTED) |
| `sn8.2:1.5` | *“alābhā vata me, na vata me lābhā; dulladdhaṁ vata me, na vata me suladdhaṁ;* |  | “Thật bất lợi cho ta, thật không có lợi cho ta! Thật bất hạnh cho ta, thật không may cho ta! | Khắc phục lỗi lặp câu 'Thật bất lợi cho ta!' hai lần trong bản số hóa HTMC. |
| `sn8.2:1.6` | *yassa me anabhirati uppannā, rāgo cittaṁ anuddhaṁseti; taṁ kutettha labbhā, yaṁ me paro anab...* |  | Nơi ta đây sự không hoan hỷ đã phát sinh, lòng tham dục quấy nhiễu tâm; làm sao ở đây có thể có việc người khác xua tan sự... | R1-002 (ACCEPTED); R1-004 (ACCEPTED) |
| `sn8.2:1.7` | *Yannūnāhaṁ attanāva attano anabhiratiṁ vinodetvā abhiratiṁ uppādeyyan”ti.* |  | Hay là chính ta hãy tự mình xua tan sự không hoan hỷ và làm phát sinh sự hoan hỷ cho chính ta?” | R1-002 (ACCEPTED) |
| `sn8.2:1.8` | *Atha kho āyasmā vaṅgīso attanāva attano anabhiratiṁ vinodetvā abhiratiṁ uppādetvā tāyaṁ velā...* |  | Rồi Tôn giả Vaṅgīsa, sau khi tự mình xua tan sự không hoan hỷ và làm phát sinh sự hoan hỷ cho chính mình, ngay lúc ấy đã n... | R1-002 (ACCEPTED) |
| `sn8.2:2.1` | *“Aratiñca ratiñca pahāya,* |  | “Từ bỏ sự bất lạc cùng sự ham thích, | R1-011 (ACCEPTED) |
| `sn8.2:2.3` | *Vanathaṁ na kareyya kuhiñci,* |  | chẳng tạo nên rừng ái ở bất cứ đâu, | Giữ hình ảnh chơi chữ gốc Pāli giữa vanatha (rừng rậm tham ái) và nibbanatho (không rừng ái) ở 2.4; phân biệt arato (chẳng đắm say) với arati (chán nản) ở 2.1. |
| `sn8.2:3.2` | *Rūpagatañca jagatogadhaṁ;* |  | thuộc sắc pháp, chìm sâu trong thế gian, | R1-012 (ACCEPTED) |
| `sn8.2:3.3` | *Kiñci parijīyati sabbamaniccaṁ,* |  | bất cứ gì cũng suy hoại, tất cả là vô thường; | R1-012 (ACCEPTED) |
| `sn8.2:3.4` | *Evaṁ samecca caranti mutattā.* |  | hiểu vậy mà hành xử, những bậc thấu triệt tự thân. | R1-013 (MODIFIED) |
| `sn8.2:4.1` | *Upadhīsu janā gadhitāse,* |  | Người đời bị trói buộc trong các sinh y, | Chuẩn hóa chính tả 'sinh y' (thay 'sinh y') và sửa ký tự lỗi Đ (U+00D0) của bản số hóa HTMC. |
| `sn8.2:4.2` | *Diṭṭhasute paṭighe ca mute ca;* |  | trong điều thấy, nghe, đối ngại và cảm nhận; | Khôi phục nghĩa chính xác của paṭighe (sự đối ngại/va chạm) và mute (cảm nhận/tư duy), thay vì giản lược thành 'ngửi, nếm, xúc chạm'. |
| `sn8.2:4.3` | *Ettha vinodaya chandamanejo,* |  | không dao động, ở đây hãy xua tan dục vọng; | R1-014 (ACCEPTED) |
| `sn8.2:5.1` | *Atha saṭṭhinissitā savitakkā,* |  | Lại nữa, nương sáu mươi kiến chấp, kèm suy tư, | R1-015 (MODIFIED) |
| `sn8.2:5.2` | *Puthū janatāya adhammā niviṭṭhā;* |  | nhiều phi pháp ăn sâu nơi đông đảo người đời; | R1-016 (ACCEPTED) |
| `sn8.2:5.3` | *Na ca vaggagatassa kuhiñci,* |  | nhưng vị ấy chẳng thuộc bè phái nào ở bất cứ đâu, | R1-017 (ACCEPTED) |
| `sn8.2:6.3` | *Santaṁ padaṁ ajjhagamā muni paṭicca,* |  | bậc Mâu-ni nương vào đó đã chứng đạt cảnh giới tịch tịnh; | Bổ sung nghĩa liên kết paṭicca (nương vào đó) và dùng 'cảnh giới tịch tịnh' sát MS santaṁ padaṁ (không tự ý chèn 'Niết-bàn' khi gốc không dùng nibbāna). |
| `sn8.2:6.4` | *Parinibbuto kaṅkhati kālan”ti.* |  | đã hoàn toàn an tịch, chờ đợi thời giờ.” | R1-018 (ACCEPTED) |

### SN 8.3 — Kinh Khinh Miệt Bậc Ôn Hòa (*Pesalasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn8.3:0.3` | *Pesalasutta* |  | Kinh Ôn Hòa (Pesalasutta) | Bám sát tên kinh MS Pesalasutta (bản HTMC dùng dị bản tiêu đề Pesalā Atìmannanà có lỗi dấu). |
| `sn8.3:1.2` | *Tena kho pana samayena āyasmā vaṅgīso attano paṭibhānena aññe pesale bhikkhū atimaññati.* |  | Lúc bấy giờ, Tôn giả Vaṅgīsa vì biện tài của mình mà khinh miệt các vị Tỷ-kheo ôn hòa khác. | Sửa lỗi gạch ngang dài 'Tỷ—kheo' và lỗi gõ 'biệt tài' thành 'biện tài' (paṭibhānena), nhất quán với 1.5. |
| `sn8.3:2.1` | *“Mānaṁ pajahassu gotama,* |  | “Hãy từ bỏ kiêu mạn, này Gotama, | Nguyên bản MS chỉ có hô cách 'gotama' (Tôn giả Vaṅgīsa tự gọi mình); lược bỏ từ 'Đệ tử' mà HTMC thêm vào. |
| `sn8.3:2.2` | *Mānapathañca pajahassu;* |  | và hãy từ bỏ con đường kiêu mạn; | R1-019 (ACCEPTED) |
| `sn8.3:2.3` | *Asesaṁ mānapathasmiṁ,* |  | đắm say hoàn toàn trong con đường kiêu mạn, | R1-019 (ACCEPTED) |
| `sn8.3:2.4` | *Samucchito vippaṭisārīhuvā cirarattaṁ.* |  | ngươi đã phải hối hận lâu dài. | R1-019 (ACCEPTED) |
| `sn8.3:3.1` | *Makkhena makkhitā pajā,* |  | Chúng sinh bị vấy bẩn bởi thói hạ thấp người khác, | R1-020 (ACCEPTED) |
| `sn8.3:3.2` | *Mānahatā nirayaṁ papatanti;* |  | bị kiêu mạn hạ gục, rơi xuống địa ngục. | Khôi phục nghĩa mạnh của mānahatā (bị kiêu mạn hạ gục/giết hại) ở cả 3.2 và 3.4, thay thế cách dịch nhẹ 'dắt dẫn' của HTMC; dùng 'tái sinh' (không dùng dạng cũ của 'sinh') ở 3.4. |
| `sn8.3:4.4` | *Dhammadasoti tamāhu pahitattaṁ.* |  | người ta gọi bậc kiên định ấy là ‘bậc Thấy Pháp’. | Hiệu đính dhammadaso = ‘bậc Thấy Pháp’ (không phải 'bậc hưởng Pháp lạc' như HTMC) và giữ nghĩa pahitattaṁ (kiên định/quyết tâm). Dùng ngoặc đơn cong ‘...’ cân bằng. |
| `sn8.3:5.1` | *Tasmā akhilodha padhānavā,* |  | Vì vậy, nay chớ cứng lòng mà hãy tinh cần, | Tách đúng akhilodha = akhilo (không cứng lòng/không chai lì) + idha (nay/ở đây), chính xác hơn 'không thô lậu' của HTMC. |
| `sn8.3:5.4` | *Vijjāyantakaro samitāvī”ti.* |  | hãy chấm dứt khổ đau nhờ minh trí, trọn vẹn an tịnh.” | R1-021 (ACCEPTED) |

### SN 8.4 — Kinh Ānanda (*Ānandasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn8.4:1.2` | *Atha kho āyasmā ānando pubbaṇhasamayaṁ nivāsetvā pattacīvaramādāya sāvatthiṁ piṇḍāya pāvisi ...* |  | Rồi vào buổi sáng, Tôn giả Ānanda mặc y trong, cầm bát và y ngoài, đi vào Xá-vệ để khất thực, có Tôn giả Vaṅgīsa làm Sa-mô... | R1-022 (ACCEPTED) |
| `sn8.4:1.3` | *Tena kho pana samayena āyasmato vaṅgīsassa anabhirati uppannā hoti, rāgo cittaṁ anuddhaṁseti.* |  | Lúc bấy giờ, nơi Tôn giả Vaṅgīsa phát sinh sự không hoan hỷ, lòng tham dục quấy nhiễu tâm. | R1-002 (ACCEPTED) |
| `sn8.4:2.4` | *anukampāya gotamā”ti.* |  | vì lòng lân mẫn, thưa Gotama.” | R1-023 (ACCEPTED) |
| `sn8.4:3.3` | *Nimittaṁ parivajjehi,* |  | hãy tránh xa tướng | R1-009 (ACCEPTED); R1-024 (ACCEPTED) |
| `sn8.4:4.1` | *Saṅkhāre parato passa,* |  | Hãy quán các hành là xa lạ, | R1-025 (ACCEPTED) |
| `sn8.4:4.3` | *Nibbāpehi mahārāgaṁ,* |  | hãy dập tắt tham dục lớn, | R1-026 (ACCEPTED) |
| `sn8.4:5.1` | *Asubhāya cittaṁ bhāvehi,* |  | Hãy tu tập tâm quán bất tịnh, | Kế thừa nguyên văn TM. Ở 5.2 chuẩn hóa chính tả 'nhất tâm' (thay 'nhất tâm' trong HTMC). |
| `sn8.4:5.3` | *Sati kāyagatā tyatthu,* |  | hãy an trú niệm thân, | R1-009 (ACCEPTED); R1-027 (ACCEPTED) |
| `sn8.4:5.4` | *nibbidābahulo bhava.* |  | hãy sống với nhiều tâm nhàm chán. | R1-009 (ACCEPTED) |
| `sn8.4:6.1` | *Animittañca bhāvehi,* |  | Và hãy tu tập pháp vô tướng, | Kế thừa nguyên văn TM. |
| `sn8.4:6.2` | *mānānusayamujjaha;* |  | nhổ bỏ tùy miên kiêu mạn; | R1-028 (ACCEPTED) |
| `sn8.4:6.3` | *Tato mānābhisamayā,* |  | rồi do thấu hiểu trọn vẹn kiêu mạn, | Abhisamayā diễn tả sự thấu hiểu/quán triệt trọn vẹn (chặt hơn 'quán sâu' của HTMC). |

### SN 8.5 — Kinh Khéo Nói (*Subhāsitasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn8.5:0.2` | *1. Vaṅgīsavagga* |  | 1. Phẩm Vaṅgīsa (Vaṅgīsavagga) | Thống nhất tiêu đề phẩm theo lô sn8_b01 và chuẩn hóa chính tả MS cho toàn lô: Vaṅgīsa, Pubbārāma, Migāramātupāsāda, sāḷikā (khắc phục lỗi số hóa/OCR bản HTMC như Vangìsa, Migāra—màtu pàsàda, Sàli, Đ, chơn, sinh). |
| `sn8.5:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên tại Xá-vệ. | Loại bỏ địa danh Jetavana không có mặt trong nguyên bản MS Sāvatthinidānaṁ. |
| `sn8.5:2.3` | *Idha, bhikkhave, bhikkhu subhāsitaṁyeva bhāsati no dubbhāsitaṁ, dhammaṁyeva bhāsati no adham...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo chỉ nói lời khéo nói chứ không nói lời vụng nói; chỉ nói lời đúng pháp chứ không nói lờ... | Kế thừa nguyên văn TM; thể hiện đủ tiểu từ yeva ('chỉ') và chuẩn hóa 'chơn' thành 'chân thật'. |
| `sn8.5:3.2` | *Dhammaṁ bhaṇe nādhammaṁ taṁ dutiyaṁ;* |  | nên nói lời đúng pháp, chớ nói phi pháp, ấy là thứ hai; | Kế thừa nguyên văn TM, giữ đủ cấu trúc đối lập và thứ tự 'taṁ dutiyaṁ' (tương tự 3.3, 3.4). |
| `sn8.5:4.2` | *“paṭibhāti maṁ, bhagavā, paṭibhāti maṁ, sugatā”ti.* |  | “Cảm hứng khởi lên trong con, bạch Thế Tôn! Cảm hứng khởi lên trong con, bạch Thiện Thệ!” | Kế thừa nguyên văn TM, chuẩn xác hơn bản HTMC ('hãy soi sáng cho con') và đồng nhất với sn8.7:5.2, sn8.8:2.2. |
| `sn8.5:6.3` | *Yaṁ anādāya pāpāni,* |  | khi chẳng mang lấy điều xấu ác, | F07 (ACCEPTED) |
| `sn8.5:6.4` | *paresaṁ bhāsate piyaṁ.* |  | nói lời khả ái với người khác. | F08 (ACCEPTED) |
| `sn8.5:7.3` | *Sacce atthe ca dhamme ca,* |  | trên sự thật, lợi ích và Pháp, | Kế thừa TM nhưng chỉnh 'Chánh pháp' thành 'Pháp' để bám sát nguyên bản MS dhamme (không phải saddhamme), đồng nhất với chuẩn sn8_b01 (sn8.1:4.4). |
| `sn8.5:8.1` | *Yaṁ buddho bhāsate vācaṁ,* |  | Lời nói mà Đức Phật thuyết ra, | Dùng đúng danh hiệu khóa cứng 'Đức Phật' khi nguyên bản MS là buddho. |
| `sn8.5:8.3` | *Dukkhassantakiriyāya,* |  | nhằm chấm dứt khổ đau, | F09 (ACCEPTED) |
| `sn8.5:8.4` | *sā ve vācānamuttamā”ti.* |  | lời nói ấy quả là tối thượng trong mọi lời nói.” | Bảo toàn cấu trúc sở hữu cách số nhiều vācānaṁ uttamā ('tối thượng trong mọi lời nói'). |

### SN 8.6 — Kinh Xá-lợi-phất (*Sāriputtasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn8.6:0.3` | *Sāriputtasutta* |  | Kinh Xá-lợi-phất (Sāriputtasutta) | Thống nhất dùng tên Việt chuẩn hóa 'Xá-lợi-phất' cho Sāriputta theo Hiến pháp v1.1.0-LOCKED (proper_noun_canonical_map) xuyên suốt toàn kinh. |
| `sn8.6:1.2` | *Tena kho pana samayena āyasmā sāriputto bhikkhū dhammiyā kathāya sandasseti samādapeti samut...* |  | Lúc bấy giờ, Tôn giả Xá-lợi-phất dùng thời pháp thoại để khai thị, khích lệ, làm cho phấn khởi và làm cho hoan hỷ các Tỷ-k... | Bám sát MS Pāli: không thêm 'in the assembly hall' như EN Sujato; thống nhất 4 động từ với TM sn8.8:1.2; hiệu đính từ 'phều phào' trong bản HTMC và nghĩa chưa sát của vissaṭṭhāya trong từ điển máy (trong ngữ cảnh lời nói = rõ ràng, mạch lạc). |
| `sn8.6:1.5` | *“ayaṁ kho āyasmā sāriputto bhikkhū dhammiyā kathāya sandasseti samādapeti samuttejeti sampah...* |  | “Tôn giả Xá-lợi-phất này đang dùng thời pháp thoại để khai thị, khích lệ, làm cho phấn khởi và làm cho hoan hỷ các Tỷ-kheo... | Dịch đầy đủ theo MS Pāli, không tỉnh lược như EN Sujato. |
| `sn8.6:2.2` | *“paṭibhāti maṁ, āvuso sāriputta, paṭibhāti maṁ, āvuso sāriputtā”ti.* |  | “Cảm hứng khởi lên trong tôi, thưa Hiền giả Xá-lợi-phất! Cảm hứng khởi lên trong tôi, thưa Hiền giả Xá-lợi-phất!” | Hiệu đính paṭibhāti maṁ thành 'Cảm hứng khởi lên trong tôi' (thống nhất TM sn8.5:4.2) và giữ đúng đại từ āvuso ('Hiền giả', xưng 'tôi') giữa các Tỷ-kheo. |
| `sn8.6:2.3` | *“Paṭibhātu taṁ, āvuso vaṅgīsā”ti.* |  | “Hãy nói lên điều khởi hứng ấy đi, này Hiền giả Vaṅgīsa.” | Không thêm 'Sāriputta đáp' như EN Sujato vì MS chỉ có câu thoại trực tiếp. |
| `sn8.6:4.3` | *Sāḷikāyiva nigghoso,* |  | như tiếng loài chim sáo (sāḷikā), | F10 (ACCEPTED) |
| `sn8.6:4.4` | *paṭibhānaṁ udīrayi.* |  | Ngài cất lên lời biện tài. | F11 (ACCEPTED) |
| `sn8.6:5.3` | *Sarena rajanīyena,* |  | bằng giọng nói cuốn hút, | Sarena rajanīyena trong ngữ cảnh nghe Pháp là giọng nói có sức thu hút/hấp dẫn, tránh từ 'ái luyến' dễ gây hiểu nhầm sang dục ái. |
| `sn8.6:5.4` | *savanīyena vaggunā;* |  | êm tai và du dương; | F12 (ACCEPTED) |

### SN 8.7 — Kinh Tự Tứ (*Pavāraṇāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn8.7:1.1` | *Ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati pubbārāme migāramātupāsāde mahatā bhikkhusaṅghena ...* |  | Một thời, Thế Tôn trú tại Xá-vệ, ở Pubbārāma (Đông Viên), lầu Migāramātupāsāda (Mẹ ông Migāra), cùng với đại chúng Tỷ-kheo... | F13 (MODIFIED) |
| `sn8.7:1.2` | *Tena kho pana samayena bhagavā tadahuposathe pannarase pavāraṇāya bhikkhusaṅghaparivuto abbh...* |  | Lúc bấy giờ, nhân ngày Bố-tát rằm (mười lăm), trong lễ Tự tứ, Thế Tôn đang ngồi giữa trời, có chúng Tỷ-kheo vây quanh. | F14 (ACCEPTED) |
| `sn8.7:1.5` | *Na ca me kiñci garahatha kāyikaṁ vā vācasikaṁ vā”ti.* |  | Các ông không có điều gì quở trách Ta về thân hay về lời nói phải không?” | F01 (ACCEPTED) |
| `sn8.7:2.3` | *Bhagavā hi, bhante, anuppannassa maggassa uppādetā, asañjātassa maggassa sañjanetā, anakkhāt...* |  | Vì rằng, bạch Thế Tôn, Thế Tôn là bậc làm phát sinh con đường chưa từng phát sinh, làm sinh khởi con đường chưa từng sinh ... | Đổi phương ngữ dạng phương ngữ cũ bằng 'sinh' và sửa asañjātassa sañjanetā (HTMC nhầm thành 'chưa được rõ biết') thành 'làm sinh khởi con đường chưa từng sinh khởi' (đúng ngữ căn √jan). |
| `sn8.7:2.4` | *Maggānugā ca, bhante, etarahi sāvakā viharanti pacchā samannāgatā;* |  | Và bạch Thế Tôn, nay các vị đệ tử sống nương theo con đường ấy, là những vị thành tựu về sau; | F02 (ACCEPTED) |
| `sn8.7:2.6` | *Na ca me bhagavā kiñci garahati kāyikaṁ vā vācasikaṁ vā”ti.* |  | Thế Tôn không có điều gì quở trách con về thân hay về lời nói phải không?” | F03 (ACCEPTED) |
| `sn8.7:3.2` | *Paṇḍito tvaṁ, sāriputta, mahāpañño tvaṁ, sāriputta, puthupañño tvaṁ, sāriputta, hāsapañño tv...* |  | Này Xá-lợi-phất, ông là bậc hiền trí; này Xá-lợi-phất, ông có đại trí; này Xá-lợi-phất, ông có quảng trí; này Xá-lợi-phất,... | F04 (ACCEPTED) |
| `sn8.7:3.3` | *Seyyathāpi, sāriputta, rañño cakkavattissa jeṭṭhaputto pitarā pavattitaṁ cakkaṁ sammadeva an...* |  | Ví như, này Xá-lợi-phất, người con trưởng của đức Chuyển luân vương tiếp tục chuyển vận chân chánh bánh xe do vua cha đã c... | F15 (ACCEPTED) |
| `sn8.7:3.4` | *evameva kho tvaṁ, sāriputta, mayā anuttaraṁ dhammacakkaṁ pavattitaṁ sammadeva anuppavattesī”ti.* |  | cũng vậy, này Xá-lợi-phất, ông tiếp tục chuyển vận chân chánh Pháp luân vô thượng do Ta đã chuyển vận.” | Thống nhất thuật ngữ khóa cứng 'Pháp luân', chuẩn hóa 'chơn chánh' thành 'chân chánh' và dùng động từ 'chuyển vận' đồng bộ với 3.3. |
| `sn8.7:4.2` | *Imesaṁ pana, bhante, bhagavā pañcannaṁ bhikkhusatānaṁ na kiñci garahati kāyikaṁ vā vācasikaṁ...* |  | vậy bạch Thế Tôn, đối với năm trăm vị Tỷ-kheo này, Thế Tôn không có điều gì quở trách về thân hay về lời nói phải không?” | F05 (ACCEPTED) |
| `sn8.7:4.4` | *Imesañhi, sāriputta, pañcannaṁ bhikkhusatānaṁ saṭṭhi bhikkhū tevijjā, saṭṭhi bhikkhū chaḷabh...* |  | Vì rằng, này Xá-lợi-phất, trong năm trăm vị Tỷ-kheo này, sáu mươi Tỷ-kheo là bậc Tam minh, sáu mươi Tỷ-kheo là bậc chứng s... | F16 (ACCEPTED) |
| `sn8.7:6.1` | *“Ajja pannarase visuddhiyā,* |  | “Hôm nay ngày rằm, vì thanh tịnh, | F17 (ACCEPTED) |
| `sn8.7:7.1` | *Cakkavattī yathā rājā,* |  | Như đức Chuyển luân vương, | F18 (ACCEPTED) |
| `sn8.7:8.1` | *Evaṁ vijitasaṅgāmaṁ,* |  | cũng vậy, đối với bậc thắng chiến trận, | F19 (ACCEPTED) |
| `sn8.7:9.3` | *Taṇhāsallassa hantāraṁ,* |  | bậc nhổ mũi tên ái, | Kế thừa TM, hạ chữ cái đầu sau dấu chấm phẩy ở 9.2; giữ đúng cặp cú pháp 9.3–9.4 theo MS (khác thứ tự đảo của EN Sujato). |
| `sn8.7:9.4` | *vande ādiccabandhunan”ti.* |  | con xin đảnh lễ bậc dòng dõi Mặt Trời.” | F20 (ACCEPTED) |

### SN 8.8 — Kinh Hơn Một Ngàn (*Parosahassasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn8.8:1.1` | *Ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati jetavane anāthapiṇḍikassa ārāme mahatā bhikkhusaṅg...* |  | Một thời, Thế Tôn trú tại Xá-vệ, ở Kỳ Viên, trong khu vườn của ông Cấp Cô Độc, cùng với đại chúng Tỷ-kheo một ngàn hai tră... | Kiểm chứng số học aḍḍhatelasehi bhikkhusatehi = 12,5 x 100 = 1.250 vị Tỷ-kheo (thống nhất chữ số tiếng Việt viết chữ trong văn xuôi kinh điển). |
| `sn8.8:3.1` | *“Parosahassaṁ bhikkhūnaṁ,* |  | “Hơn một ngàn Tỷ-kheo | Chốt số học Parosahassaṁ = paro (vượt hơn) + sahassaṁ (1.000) = 'hơn một ngàn Tỷ-kheo' (phù hợp với 1.250 vị ở 1.1; bác bỏ mục tra nhầm 'more than a hundred' trong dict_lookup.json). |
| `sn8.8:3.4` | *nibbānaṁ akutobhayaṁ.* |  | là Niết-bàn không có sợ hãi từ bất cứ phương nào. | F21 (ACCEPTED) |
| `sn8.8:4.2` | *sammāsambuddhadesitaṁ;* |  | do bậc Chánh Đẳng Giác thuyết dạy; | Kế thừa TM ('Chánh Đẳng Giác'), chỉnh cú pháp bị động 'do bậc ... thuyết dạy;' cho khớp hợp từ phân từ quá khứ sammāsambuddhadesitaṁ và giữ dấu chấm phẩy MS. |
| `sn8.8:4.4` | *bhikkhusaṅghapurakkhato.* |  | được chúng Tỷ-kheo tôn vinh đứng đầu. | F22 (MODIFIED) |
| `sn8.8:5.2` | *isīnaṁ isisattamo;* |  | bậc ẩn sĩ thứ bảy trong các bậc ẩn sĩ. | Theo nghĩa truyền thống và EN Sujato (bảy vị Phật từ Vipassī đến Gotama); ghi chú thêm nghĩa thứ hai trong chú giải/từ điển ('bậc tối thượng trong các bậc ẩn sĩ'). |
| `sn8.8:8.2` | *Carasi pabhijja khilāni;* |  | Ngài du hành sau khi phá tan những chai lì chướng ngại; | F23 (ACCEPTED) |
| `sn8.8:8.4` | *Asitaṁ bhāgaso pavibhajaṁ.* |  | không dính mắc, phân tích từng phần. | Dịch sát asitaṁ (a-sita = không dính mắc, bỏ mục tra nhầm 'scythe/eating' trong dict_lookup.json) và loại bỏ cụm 'hắc, bạch pháp' không có trong MS. |
| `sn8.8:9.2` | *Anekavihitaṁ maggaṁ akkhāsi;* |  | Ngài đã tuyên thuyết con đường gồm nhiều cách thức; | F24 (ACCEPTED) |
| `sn8.8:10.1` | *Pajjotakaro ativijjha,* |  | Bậc thắp sáng ngọn đèn, sau khi thấu triệt, | F25 (ACCEPTED) |
| `sn8.8:10.2` | *Sabbaṭṭhitīnaṁ atikkamamaddasa;* |  | Ngài đã thấy sự vượt thoát khỏi mọi chỗ trú; | Hiệu đính lỗi đọc nhầm ở bản HTMC: MS là sabbaṭṭhitīnaṁ (tất cả các chỗ trú/cõi trú của thức/hữu tình), không phải diṭṭhiṭṭhāna ('kiến xứ'). |
| `sn8.8:10.4` | *Aggaṁ so desayi dasaddhānaṁ.* |  | Ngài đã thuyết pháp tối thượng ấy cho năm vị. | Khôi phục dasaddhānaṁ (dasa-addha = nửa của mười = năm vị Tỷ-kheo đầu tiên) bị lược hoàn toàn trong bản HTMC. |
| `sn8.8:11.4` | *Appamatto sadā namassamanusikkhe”ti.* |  | hãy không phóng dật, luôn cung kính tu học theo.” | Kế thừa nguyên văn TM, chỉ hạ chữ 'H' thành 'h' ('hãy') để nối mạch ngữ pháp sau dấu phẩy ở 11.3. |

### SN 8.9 — Kinh Koṇḍañña (*Koṇḍaññasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn8.9:0.3` | *Koṇḍaññasutta* |  | Kinh Koṇḍañña (Koṇḍaññasutta) | Chuẩn hóa chính tả MS cho toàn lô: Koṇḍañña, Aññāsikoṇḍañña, Vaṅgīsa, Isigili, Kāḷasilā, Campā, Gaggarā, Aṅgīrasa (thay các dạng sai dấu hoặc biến cách như Koṇḍañño, Annàsi Koṇḍañño, Vangìsa, Campà, Gaggarà). |
| `sn8.9:1.1` | *Ekaṁ samayaṁ bhagavā rājagahe viharati veḷuvane kalandakanivāpe.* |  | Một thời, Thế Tôn trú tại thành Vương Xá, trong Trúc Lâm, tại chỗ nuôi dưỡng loài sóc. | Kế thừa nguyên văn TM; bhagavā = Thế Tôn; Rājagaha = thành Vương Xá theo proper_noun_canonical_map. |
| `sn8.9:1.2` | *Atha kho āyasmā aññāsikoṇḍañño sucirasseva yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagava...* |  | Rồi Tôn giả Aññāsikoṇḍañña, sau một thời gian rất dài, đi đến chỗ Thế Tôn; khi đến nơi, ngài cúi rạp đầu xuống dưới chân T... | R1-03 (ACCEPTED) |
| `sn8.9:1.5` | *“ayaṁ kho āyasmā aññāsikoṇḍañño sucirasseva yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagav...* |  | “Tôn giả Aññāsikoṇḍañña này, sau một thời gian rất dài, đã đi đến chỗ Thế Tôn; khi đến nơi, ngài cúi rạp đầu xuống dưới ch... | R1-03 (ACCEPTED) |
| `sn8.9:2.2` | *“paṭibhāti maṁ, bhagavā, paṭibhāti maṁ, sugatā”ti.* |  | “Cảm hứng khởi lên trong con, bạch Thế Tôn! Cảm hứng khởi lên trong con, bạch Thiện Thệ!” | Kế thừa nguyên văn TM (áp dụng đồng nhất cho sn8.9:2.2, sn8.10:2.2, sn8.11:2.2; tương tự sn8.9:2.3, sn8.10:2.3, sn8.11:2.3 kế thừa TM 'Hãy nói lên điều khởi hứng ấy đi, này Vaṅgīsa,' Thế Tôn đáp). |
| `sn8.9:2.3` | *“Paṭibhātu taṁ, vaṅgīsā”ti bhagavā avoca.* |  | “Hãy nói lên cảm hứng ấy đi, này Vaṅgīsa,” Thế Tôn đáp. | R1-04 (MODIFIED) |
| `sn8.9:3.1` | *“Buddhānubuddho so thero,* |  | “Vị Trưởng lão giác ngộ sau Đức Phật, | Lược bỏ chữ 'hiện tại' không có trong MS Pāli. |
| `sn8.9:3.3` | *Lābhī sukhavihārānaṁ,* |  | đạt được các an lạc trú, | R1-05 (ACCEPTED) |
| `sn8.9:3.4` | *vivekānaṁ abhiṇhaso.* |  | và những sự viễn ly thường xuyên. | R1-05 (ACCEPTED) |
| `sn8.9:4.3` | *Sabbassa taṁ anuppattaṁ,* |  | tất cả điều ấy ngài đã đạt được, | Tránh 2 bẫy từ điển tự động trong dict_lookup.json: sabbassa ở đây là sandhi sabbaṁ + assa (tất cả điều ấy bởi ngài), không phải 'toàn bộ tài sản'; appamattassa ở đây là a-ppamatta (không phóng dật, tinh cần), không phải appa-matta (nhỏ bé, tầm thường). |
| `sn8.9:5.3` | *Koṇḍañño buddhadāyādo,* |  | Koṇḍañña, người thừa tự của Đức Phật, | Khôi phục nghĩa chính xác của buddhadāyādo = người thừa tự của Đức Phật (HTMC dịch rộng thành 'Phật tử'). |

### SN 8.10 — Kinh Đại Mục-kiền-liên (*Moggallānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn8.10:1.1` | *Ekaṁ samayaṁ bhagavā rājagahe viharati isigilipasse kāḷasilāyaṁ mahatā bhikkhusaṅghena saddh...* |  | Một thời, Thế Tôn trú tại thành Vương Xá, trên sườn núi Isigili, tại Kāḷasilā, cùng với đại chúng Tỷ-kheo khoảng năm trăm ... | Bảo toàn chính tả MS Isigili và Kāḷasilā (sửa lỗi dịch nghĩa 'núi Hắc Sơn' ở 1.1 / 'Hắc Sơn' ở 1.4 của HTMC vì silā là tảng đá chứ không phải núi). Phục hồi đầy đủ mệnh đề 1.4 mà EN Sujato tỉnh lược bằng '…'. |
| `sn8.10:1.2` | *Tesaṁ sudaṁ āyasmā mahāmoggallāno cetasā cittaṁ samannesati vippamuttaṁ nirupadhiṁ.* |  | Khi ấy, Tôn giả Đại Mục-kiền-liên dùng tâm mình quán xét tâm đã được giải thoát hoàn toàn, không còn sinh y của các vị ấy. | R1-06 (ACCEPTED) |
| `sn8.10:1.5` | *Tesaṁ sudaṁ āyasmā mahāmoggallāno cetasā cittaṁ samannesati vippamuttaṁ nirupadhiṁ.* |  | Và Tôn giả Đại Mục-kiền-liên đang dùng tâm mình quán xét tâm đã được giải thoát hoàn toàn, không còn sinh y của các vị ấy. | R1-06 (ACCEPTED); R1-07 (ACCEPTED) |
| `sn8.10:2.3` | *“Paṭibhātu taṁ, vaṅgīsā”ti bhagavā avoca.* |  | “Hãy nói lên cảm hứng ấy đi, này Vaṅgīsa,” Thế Tôn đáp. | R1-04 (MODIFIED) |
| `sn8.10:4.1` | *Te cetasā anupariyeti,* |  | Bằng tâm mình, ngài quán khắp các vị ấy, | R1-08 (ACCEPTED) |
| `sn8.10:4.2` | *Moggallāno mahiddhiko;* |  | Mục-kiền-liên, bậc đại thần lực; | Khôi phục đủ tên Mục-kiền-liên (HTMC lược thành Mục-liên); đồng thời sửa ký tự lỗi Đ (U+00D0) trong bản số hóa HTMC. |
| `sn8.10:5.4` | *Payirupāsanti gotaman”ti.* |  | được các vị ấy cung kính hầu cận, chính là đức Gotama.” | R1-09 (ACCEPTED) |

### SN 8.11 — Kinh Hồ Sen Gaggarā (*Gaggarāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn8.11:1.1` | *Ekaṁ samayaṁ bhagavā campāyaṁ viharati gaggarāya pokkharaṇiyā tīre mahatā bhikkhusaṅghena sa...* |  | Một thời, Thế Tôn trú tại Campā, trên bờ hồ sen Gaggarā, cùng với đại chúng Tỷ-kheo khoảng năm trăm vị, bảy trăm nam cư sĩ... | R1-10 (ACCEPTED) |
| `sn8.11:1.4` | *“ayaṁ kho bhagavā campāyaṁ viharati gaggarāya pokkharaṇiyā tīre mahatā bhikkhusaṅghena saddh...* |  | “Thế Tôn đây đang trú tại Campā, trên bờ hồ sen Gaggarā, cùng với đại chúng Tỷ-kheo khoảng năm trăm vị, bảy trăm nam cư sĩ... | R1-10 (ACCEPTED) |
| `sn8.11:1.6` | *Yannūnāhaṁ bhagavantaṁ sammukhā sāruppāya gāthāya abhitthaveyyan”ti.* |  | Hay là ta hãy tán thán Thế Tôn ngay trước mặt Ngài bằng một bài kệ thích hợp?” | Hiệu đính số ít MS sāruppāya gāthāya (cùng 2.4) thành 'một bài kệ thích hợp' (cả HTMC và EN Sujato đều chuyển sai thành số nhiều). |
| `sn8.11:2.3` | *“Paṭibhātu taṁ, vaṅgīsā”ti bhagavā avoca.* |  | “Hãy nói lên cảm hứng ấy đi, này Vaṅgīsa,” Thế Tôn đáp. | R1-04 (MODIFIED) |
| `sn8.11:3.3` | *Evampi aṅgīrasa tvaṁ mahāmuni,* |  | cũng vậy, này Aṅgīrasa, bậc Đại Mâu-ni, | Khôi phục danh hiệu MS Aṅgīrasa (bị HTMC dịch thoát thành 'Hiền Thánh') và sửa nabhe = bầu trời (EN Sujato thêm 'night'). |

### SN 8.12 — Kinh Vaṅgīsa (*Vaṅgīsasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn8.12:1.1` | *Ekaṁ samayaṁ āyasmā vaṅgīso sāvatthiyaṁ viharati jetavane anāthapiṇḍikassa ārāme.* |  | Một thời, Tôn giả Vaṅgīsa trú tại thành Xá-vệ, ở Kỳ Viên, trong khu vườn của ông Cấp Cô Độc. | Hiệu đính lỗi chủ thể nghiêm trọng trong HTMC: MS ghi rõ āyasmā vaṅgīso (Tôn giả Vaṅgīsa), không phải Thế Tôn. Thống nhất địa danh Xá-vệ, Kỳ Viên, Cấp Cô Độc. |
| `sn8.12:2.1` | *“Kāveyyamattā vicarimha pubbe,* |  | “Trước kia, chúng tôi say sưa thi ca, rong ruổi | R1-01 (ACCEPTED) |
| `sn8.12:2.2` | *Gāmā gāmaṁ purā puraṁ;* |  | từ làng này sang làng khác, từ thành này sang thành khác; | Kế thừa mệnh đề TM (chuyển chữ cái đầu dòng sang thường để nối tiếp mạch câu với 2.1). Ở 2.4 thay phương ngữ 'sinh khởi' bằng 'phát sinh'. |
| `sn8.12:2.3` | *Athaddasāma sambuddhaṁ,* |  | rồi chúng tôi đã diện kiến bậc Chánh Giác, | R1-01 (ACCEPTED) |
| `sn8.12:2.4` | *Saddhā no upapajjatha.* |  | lòng tin nơi chúng tôi đã phát sinh. | R1-01 (ACCEPTED); Gate1 NEGATION_REVIEW (RESOLVED_FALSE_POSITIVE) |
| `sn8.12:4.3` | *Bhikkhūnaṁ bhikkhunīnañca,* |  | cho các Tỷ-kheo và Tỷ-kheo-ni, | Dịch sát MS bhikkhūnaṁ bhikkhunīnañca = Tỷ-kheo và Tỷ-kheo-ni (thay 'Tăng-Ni'), và hiệu đính niyāmagataddasā = thấy rõ đã đạt sự tất định; giữ gạch nối chuẩn 'Bồ-đề' ở 4.2. |
| `sn8.12:4.4` | *ye niyāmagataddasā.* |  | những vị đã đạt và thấy rõ sự tất định. | R1-02 (ACCEPTED) |
| `sn8.12:5.1` | *Svāgataṁ vata me āsi,* |  | Quả thật, sự đến của ta lành thay, | R1-11 (ACCEPTED) |
| `sn8.12:7.0` | *Tassuddānaṁ* |  | Kệ tóm tắt phẩm này: | Khôi phục trọn bộ uddāna 12 bài (sn8.12:7.0 kế thừa TM). Xác nhận pesalā atimaññanā ở 7.2 là 1 tên bài (SN 8.3), tránh đếm thành 13. Tránh bẫy dict_lookup.json ghi sai parosahassaṁ là 'more than a hundred' (thực tế paro + sahassaṁ = hơn một ngàn, SN 8.8). |
| `sn8.12:7.2` | *pesalā atimaññanā;* |  | Khinh Miệt Các Bậc Ôn Hòa; | R1-12 (ACCEPTED) |
| `sn8.12:7.8` | *Vaṅgīsasaṁyuttaṁ samattaṁ.* |  | Tương Ưng Vaṅgīsa (Vaṅgīsasaṁyutta) kết thúc. | Khôi phục dòng kết Vaṅgīsasaṁyutta theo MS Pāli, thống nhất với quy ước dòng kết trong dự án. |

### SN 9.1 — Kinh Viễn Ly (*Vivekasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn9.1:0.2` | *1. Vanavagga* |  | 1. Phẩm Rừng (Vanavagga) | Thuộc Vanasaṁyutta (SN 9), chuẩn hóa chính tả MS cho toàn lô: Vanasaṁyutta, Vanavagga, Kassapagotta, Kassapa, Ānanda, Anuruddha, Gotama, Vajji, Jālinī; áp dụng bảng tên quen thuộc trong hiến pháp v1.1.0-LOCKED: Kosala → Kiều-tát-la, Magadha → Ma-kiệt-đà, Tāvatiṁsa → cõi Đao Lợi. |
| `sn9.1:1.1` | *Evaṁ me sutaṁ—* |  | Tôi đã nghe như vầy: | Kế thừa nguyên văn TM và quy chuẩn hiến pháp v1.1.0-LOCKED (evam_me_sutam). |
| `sn9.1:1.2` | *ekaṁ samayaṁ aññataro bhikkhu kosalesu viharati aññatarasmiṁ vanasaṇḍe.* |  | Một thời, một vị Tỷ-kheo trú tại xứ Kiều-tát-la (Kosala), trong một khu rừng rậm nọ. | R1-05 (ACCEPTED) |
| `sn9.1:1.4` | *Atha kho yā tasmiṁ vanasaṇḍe adhivatthā devatā tassa bhikkhuno anukampikā atthakāmā taṁ bhik...* |  | Bấy giờ, vị Thiên trú ngụ trong khu rừng rậm ấy, có lòng thương xót vị Tỷ-kheo, muốn lợi ích cho vị ấy, muốn cảnh tỉnh vị ... | R1-05 (ACCEPTED) |
| `sn9.1:2.3` | *Jano janasmiṁ vinayassu chandaṁ,* |  | Là người, hãy trừ ham muốn nơi người, | R1-06 (MODIFIED) |
| `sn9.1:2.4` | *Tato sukhī hohisi vītarāgo.* |  | Rồi ông sẽ an vui, ly tham. | R1-07 (ACCEPTED) |
| `sn9.1:3.1` | *Aratiṁ pajahāsi sato,* |  | Hãy bỏ buồn chán, sống chánh niệm, | R1-08 (ACCEPTED) |
| `sn9.1:3.2` | *Bhavāsi sataṁ taṁ sārayāmase;* |  | Hãy là bậc hiền, chúng tôi nhắc ông; | R1-01 (MODIFIED) |
| `sn9.1:3.3` | *Pātālarajo hi duttaro,* |  | Bụi nơi vực thẳm thật khó vượt, | Bỏ động từ 'Trừ' không có trong Pāli; chuẩn hóa pātālarajo là 'bụi nơi vực thẳm' (pātāla = vực thẳm/cõi dưới) để đồng nhất chuỗi ẩn dụ bụi (pātālarajo — kāmarajo — sitaṁ rajaṁ). |
| `sn9.1:3.4` | *Mā taṁ kāmarajo avāhari.* |  | Chớ để bụi dục cuốn trôi ông. | Khôi phục đúng cấu trúc chủ ngữ Pāli: kāmarajo (bụi dục) là chủ ngữ của avāhari (aorist của avaharati = cuốn trôi, kéo ngã), taṁ (ông) là tân ngữ. |
| `sn9.1:5.1` | *Atha kho so bhikkhu tāya devatāya saṁvejito saṁvegamāpādīti.* |  | Bấy giờ, vị Tỷ-kheo ấy được vị Thiên ấy cảnh tỉnh, liền khởi tâm tỉnh thức mãnh liệt. | R1-09 (ACCEPTED) |

### SN 9.2 — Kinh Chăm Sóc Hầu Hạ (*Upaṭṭhānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn9.2:0.3` | *Upaṭṭhānasutta* |  | Kinh Chuyên Tâm (Upaṭṭhānasutta) | R1-02 (ACCEPTED) |
| `sn9.2:1.1` | *Ekaṁ samayaṁ aññataro bhikkhu kosalesu viharati aññatarasmiṁ vanasaṇḍe.* |  | Một thời, một vị Tỷ-kheo trú tại xứ Kiều-tát-la, trong một khu rừng rậm nọ. | R1-05 (ACCEPTED) |
| `sn9.2:1.2` | *Tena kho pana samayena so bhikkhu divāvihāragato supati.* |  | Lúc bấy giờ, vị Tỷ-kheo ấy trong lúc trú nghỉ ban ngày thì ngủ. | Khôi phục cụm divāvihāragato ('trong lúc trú nghỉ ban ngày') bị rút gọn trong bản HTMC. |
| `sn9.2:1.3` | *Atha kho yā tasmiṁ vanasaṇḍe adhivatthā devatā tassa bhikkhuno anukampikā atthakāmā taṁ bhik...* |  | Bấy giờ, vị Thiên trú ngụ trong khu rừng rậm ấy, có lòng thương xót vị Tỷ-kheo, muốn lợi ích cho vị ấy, muốn cảnh tỉnh vị ... | R1-05 (ACCEPTED) |
| `sn9.2:4.3` | *Baddhesu muttaṁ asitaṁ,* |  | Giữa kẻ bị trói, vị thoát không vướng, | Phân biệt chính xác asitaṁ (< a-sita = không bám víu/vô trước, không lẫn nghĩa khác trong tự điển tự động) và bảo toàn định sở cách số nhiều baddhesu ('giữa kẻ bị trói'). |
| `sn9.2:4.4` | *kasmā pabbajitaṁ tape.* |  | Sao bậc xuất gia lại bị nung nấu? | R1-03 (ACCEPTED) |
| `sn9.2:5.3` | *Taṁ ñāṇaṁ paramodānaṁ,* |  | Trí ấy thanh tịnh bậc tối thượng; | R1-03 (ACCEPTED); R1-10 (MODIFIED) |
| `sn9.2:5.4` | *kasmā pabbajitaṁ tape.* |  | Sao bậc xuất gia lại bị nung nấu? | R1-03 (ACCEPTED) |
| `sn9.2:6.3` | *Asokaṁ anupāyāsaṁ,* |  | Không sầu muộn, chẳng não phiền, | R1-11 (ACCEPTED) |
| `sn9.2:6.4` | *kasmā pabbajitaṁ tape.* |  | Sao bậc xuất gia lại bị nung nấu? | R1-03 (ACCEPTED) |
| `sn9.2:7.2` | *Niccaṁ daḷhaparakkamaṁ;* |  | Thường xuyên nỗ lực kiên cường, | R1-12 (ACCEPTED) |
| `sn9.2:7.4` | *Kasmā pabbajitaṁ tape”ti.* |  | Sao bậc xuất gia lại bị nung nấu?” | R1-03 (ACCEPTED) |

### SN 9.3 — Kinh Kassapagotta (*Kassapagottasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn9.3:1.1` | *Ekaṁ samayaṁ āyasmā kassapagotto kosalesu viharati aññatarasmiṁ vanasaṇḍe.* |  | Một thời, Tôn giả Kassapagotta trú tại xứ Kiều-tát-la, trong một khu rừng rậm nọ. | R1-05 (ACCEPTED) |
| `sn9.3:1.3` | *Atha kho yā tasmiṁ vanasaṇḍe adhivatthā devatā āyasmantaṁ kassapagottaṁ saṁvejetukāmā yenāya...* |  | Bấy giờ, vị Thiên trú ngụ trong khu rừng rậm ấy, muốn cảnh tỉnh Tôn giả Kassapagotta, liền đi đến chỗ Tôn giả Kassapagotta... | R1-05 (ACCEPTED) |
| `sn9.3:2.4` | *mandova paṭibhāti maṁ.* |  | Ta thấy ông dường kẻ dại khờ. | Bám sát biến cách danh từ Pāli: ovadaṁ (phân từ hiện tại danh cách số ít, bổ nghĩa bhikkhu) tương ứng với mandova (danh cách số ít), khác với chetaṁ appapaññaṁ acetasaṁ ở đối cách số ít; ghi nhận EN Sujato quy chiếu 'dullard' về người thợ săn. |
| `sn9.3:4.3` | *Neva dakkhati rūpāni,* |  | Hắn vẫn chẳng thấy được các sắc, | Bỏ từ bình giải 'pháp đối diện' không có trong rūpāni; giữ pajjote ở sn9.3:4.1 là 'ngọn đèn'. |
| `sn9.3:5.1` | *Atha kho āyasmā kassapagotto tāya devatāya saṁvejito saṁvegamāpādīti.* |  | Bấy giờ, Tôn giả Kassapagotta được vị Thiên ấy cảnh tỉnh, liền khởi tâm tỉnh thức mãnh liệt. | R1-09 (ACCEPTED) |

### SN 9.4 — Kinh Nhiều Vị Tỷ-kheo (*Sambahulasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn9.4:1.1` | *Ekaṁ samayaṁ sambahulā bhikkhū kosalesu viharanti aññatarasmiṁ vanasaṇḍe.* |  | Một thời, nhiều vị Tỷ-kheo trú tại xứ Kiều-tát-la, trong một khu rừng rậm nọ. | R1-05 (ACCEPTED) |
| `sn9.4:1.3` | *Atha kho yā tasmiṁ vanasaṇḍe adhivatthā devatā te bhikkhū apassantī paridevamānā tāyaṁ velāy...* |  | Khi ấy, vị Thiên trú ngụ trong khu rừng rậm ấy, không thấy các vị Tỷ-kheo ấy đâu, liền than khóc sầu buồn, ngay lúc ấy đã ... | R1-05 (ACCEPTED) |
| `sn9.4:2.1` | *“Arati viya mejja khāyati,* |  | “Hôm nay ta dường thấy buồn chán, | R1-13 (ACCEPTED) |
| `sn9.4:2.2` | *Bahuke disvāna vivitte āsane;* |  | Khi nhìn thấy nhiều chỗ ngồi vắng; | R1-14 (ACCEPTED) |
| `sn9.4:2.4` | *Kome gotamasāvakā gatā”ti.* |  | Các đệ tử Gotama này đi đâu?” | R1-15 (ACCEPTED) |
| `sn9.4:3.1` | *Evaṁ vutte, aññatarā devatā taṁ devataṁ gāthāya paccabhāsi:* |  | Nghe nói như vậy, một vị Thiên khác liền đáp lại vị Thiên ấy bằng bài kệ: | Chỉnh đúng số ít gāthāya ('bằng bài kệ') thay vì 'những bài kệ' ở HTMC. |
| `sn9.4:4.2` | *Ekacciyā pana vajjibhūmiyā;* |  | Còn một số khác ở đất Vajji; | Sửa lỗi chính tả HTMC 'Vajjà' về đúng MS Pāli vajjibhūmiyā ('đất Vajji'). |
| `sn9.4:4.3` | *Magā viya asaṅgacārino,* |  | Như loài nai đi không vướng mắc, | Loại bỏ các chi tiết không có trong Pāli ('thoát bẫy sập', 'khắp bốn phương', và 'giải thoát' ở câu 4.4); dịch sát asaṅgacārino = đi lại không vướng mắc. |

### SN 9.5 — Kinh Ānanda (*Ānandasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn9.5:1.1` | *Ekaṁ samayaṁ āyasmā ānando kosalesu viharati aññatarasmiṁ vanasaṇḍe.* |  | Một thời, Tôn giả Ānanda trú tại xứ Kiều-tát-la, trong một khu rừng rậm nọ. | R1-05 (ACCEPTED) |
| `sn9.5:1.2` | *Tena kho pana samayena āyasmā ānando ativelaṁ gihisaññattibahulo viharati.* |  | Lúc bấy giờ, Tôn giả Ānanda sống quá mức chuyên chú vào việc khuyên giải người tại gia. | R1-16 (ACCEPTED) |
| `sn9.5:1.3` | *Atha kho yā tasmiṁ vanasaṇḍe adhivatthā devatā āyasmato ānandassa anukampikā atthakāmā āyasm...* |  | Bấy giờ, vị Thiên trú ngụ trong khu rừng rậm ấy, có lòng thương xót Tôn giả Ānanda, muốn lợi ích cho Tôn giả, muốn cảnh tỉ... | R1-05 (ACCEPTED) |
| `sn9.5:2.3` | *Jhāya gotama mā pamādo,* |  | Hãy tu thiền, Gotama, chớ phóng dật, | Giữ nguyên chính tả MS Gotama theo danh sách pali_diacritic_preserved trong hiến pháp v1.1.0-LOCKED (thay vì 'Cù-đàm'). Đồng thời chuyển biḷibiḷikā ở sn9.5:2.4 (từ tượng thanh chỉ sự nói huyên thuyên, ồn ào) thành 'chuyện huyên thuyên kia'. |
| `sn9.5:3.1` | *Atha kho āyasmā ānando tāya devatāya saṁvejito saṁvegamāpādīti.* |  | Bấy giờ, Tôn giả Ānanda được vị Thiên ấy cảnh tỉnh, liền khởi tâm tỉnh thức mãnh liệt. | R1-09 (ACCEPTED) |

### SN 9.6 — Kinh Anuruddha (*Anuruddhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn9.6:1.1` | *Ekaṁ samayaṁ āyasmā anuruddho kosalesu viharati aññatarasmiṁ vanasaṇḍe.* |  | Một thời, Tôn giả Anuruddha trú tại xứ Kiều-tát-la, trong một khu rừng rậm nọ. | R1-05 (ACCEPTED) |
| `sn9.6:1.2` | *Atha kho aññatarā tāvatiṁsakāyikā devatā jālinī nāma āyasmato anuruddhassa purāṇadutiyikā ye...* |  | Bấy giờ, có một vị Thiên nữ thuộc cõi Đao Lợi (Tāvatiṁsa) tên là Jālinī, là người vợ thuở trước của Tôn giả Anuruddha, đi ... | R1-17 (ACCEPTED) |
| `sn9.6:2.5` | *Purakkhato parivuto,* |  | Được tôn vinh, được vây quanh | R1-18 (ACCEPTED) |
| `sn9.6:2.6` | *devakaññāhi sobhasī”ti.* |  | Trong vòng Thiên nữ, ông tỏa sáng.” | R1-18 (ACCEPTED) |
| `sn9.6:3.2` | *sakkāyasmiṁ patiṭṭhitā;* |  | Vẫn mắc kẹt trong thân hiện hữu; | Phân biệt chính xác sakkāya ('thân hiện hữu' / 'hữu thân') với sakkāyadiṭṭhi ('thân kiến'). |
| `sn9.6:3.3` | *Te cāpi duggatā sattā,* |  | Và bất hạnh thay các chúng sinh, | Hiệu đính lỗi dịch nhầm sattā ('các chúng sinh', danh cách số nhiều của satta) thành động từ 'họ sinh' ở HTMC; chuẩn hóa chính tả toàn dân 'sinh'. |
| `sn9.6:3.4` | *devakaññāhi patthitā”ti.* |  | Bị các Thiên nữ mong cầu đến.” | Giữ cấu trúc bị động với công cụ cách số nhiều devakaññāhi + quá khứ phân từ patthitā ('bị các Thiên nữ mong cầu đến'); ghi nhận EN Sujato dịch theo nghĩa chủ động 'attached to divine maidens'. |
| `sn9.6:4.2` | *ye na passanti nandanaṁ;* |  | Những ai không thấy vườn Hoan Hỷ (Nandana); | R1-19 (ACCEPTED) |
| `sn9.6:4.3` | *Āvāsaṁ naradevānaṁ,* |  | Chỗ ở của chư Thiên tôn quý, | R1-04 (ACCEPTED) |
| `sn9.6:5.2` | *yathā arahataṁ vaco;* |  | Lời của các bậc A-la-hán là thế nào: | Kế thừa nguyên văn TM cho các dòng sn9.6:5.2, 5.3, 5.5, 6.3, 6.4; đồng thời chuẩn hóa gạch nối A-la-hán (HTMC viết 'La-hán'), loại bỏ nhãn người nói '(*Anuruddha*):' không có trong MS Pāli, giữ nguyên thứ tự dòng 1–1 ở sn9.6:6.1–6.2 (EN Sujato đảo dòng) và chuẩn hóa 'sinh' thay vì dạng cũ của 'sinh' ở toàn bộ đoạn kệ. |
| `sn9.6:5.6` | *tesaṁ vūpasamo sukho.* |  | Sự lắng dịu chúng thật an lạc. | Dịch sát nghĩa vūpasamo ('sự lắng dịu / an tịnh / chấm dứt') thay vì 'nhiếp chúng'. |
| `sn9.6:6.3` | *Vikkhīṇo jātisaṁsāro,* |  | Vòng luân hồi sinh đã tận, | R1-21 (ACCEPTED) |

### SN 9.7 — Kinh Nāgadatta (*Nāgadattasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn9.7:0.3` | *Nāgadattasutta* | 9.7. Nàgadatta | Kinh Nāgadatta (Nāgadattasutta) | Hiệu đính chính tả Pāli theo chuẩn quốc tế Mahāsaṅgīti 'Nāgadatta' (thay dấu huyền sai 'Nàgadatta' ở bản HTMC). Tương tự áp dụng 'Kosala' -> 'Kiều-tát-la' và 'Vesālī' -> 'Tỳ-xá-ly' theo bảng danh từ riêng khóa cứng v1.1.0-LOCKED. |
| `sn9.7:1.2` | *Tena kho pana samayena āyasmā nāgadatto atikālena gāmaṁ pavisati, atidivā paṭikkamati.* | Lúc bấy giờ, Tôn giả Nàgadatta đi vào làng quá sớm và trở về quá chiều. | Lúc bấy giờ, Tôn giả Nāgadatta đi vào làng quá sớm và trở về quá muộn trong ngày. | ‘atidivā’ chỉ việc trở về quá muộn trong ban ngày (sau giờ ngọ/giữa ngày), không nhất thiết là buổi chiều; dịch ‘quá muộn trong ngày’ bám sát từ nguyên ‘divā’. |
| `sn9.7:2.1` | *“Kāle pavisa nāgadatta,* | Này Nàgadatta, Hãy vào làng đúng thời, Và khi từ làng về, Hãy về cho thật sớm. | “Này Nāgadatta, hãy vào làng đúng thời; | R1-01 (MODIFIED) |
| `sn9.7:2.2` | *Divā ca āgantvā ativelacārī;* |  | còn khi trở về giữa ngày, lại là kẻ đi lại quá giờ; | R1-01 (MODIFIED) |
| `sn9.7:3.3` | *Mā heva maccurañño balavato,* | Chớ để mình rơi vào, Cường lực của tử thần, Làm sao tránh né được, Khỏi Ác ma chi phối! | chớ để Tử vương hùng mạnh, | R1-02 (MODIFIED) |
| `sn9.7:3.4` | *Antakassa vasaṁ upesī”ti.* |  | Kẻ Chấm Dứt, nắm quyền chi phối ông!” | R1-02 (MODIFIED) |

### SN 9.8 — Kinh Chủ Phụ (*Kulagharaṇīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn9.8:0.3` | *Kulagharaṇīsutta* | 9.8. Gia Phụ hay Say Đắm | Kinh Gia Phụ (Kulagharaṇīsutta) | Chuẩn hóa nhan đề theo đúng MS ‘Kulagharaṇīsutta’ (bỏ chữ ‘hay Say Đắm’ thừa và ký tự Eth ‘Đ’ U+00D0 lỗi mã hóa ở bản HTMC). |
| `sn9.8:1.3` | *Atha kho yā tasmiṁ vanasaṇḍe adhivatthā devatā tassa bhikkhuno anukampikā atthakāmā taṁ bhik...* | Sau khi đến, vị ấy nói lên những bài kệ với Tỷ-kheo ấy: | Rồi vị Thiên trú tại khu rừng ấy, vì thương xót vị Tỷ-kheo ấy, muốn điều lợi ích, muốn cảnh tỉnh vị Tỷ-kheo ấy, bèn hóa hi... | ‘gāthāya’ là số ít (một bài kệ của vị Thiên; hai bài kế là lời đáp của Tỷ-kheo). Bản HTMC ghi sai thành số nhiều ‘những bài kệ’. Tương tự hiệu đính số ít cho sn9.9:1.3, sn9.9:3.1 và sn9.10:1.3. |
| `sn9.8:2.2` | *sabhāsu rathiyāsu ca;* |  | trong các hội trường và trên đường lớn, | R1-03 (ACCEPTED) |
| `sn9.8:2.4` | *mañca tañca kimantaran”ti.* | Dân chúng thường tập hợp, Tranh luận liền khởi lên. Giữa ta và giữa Ông, Có gì là sai khác? | giữa tôi và ông có chuyện gì?” | Sửa lỗi dịch nặng ở HTMC: ‘saṇṭhāne’ = nơi nghỉ chân/trạm dừng (không phải ‘cửa chợ’), ‘mantenti’ = bàn tán/thì thầm (không phải ‘tranh luận liền khởi lên’), và đặc biệt ‘mañca tañca kimantaraṁ’ (maṁ ca taṁ ca kiṁ antaraṁ) là lời đồn bóng gió về quan hệ thân mật giữa gia phụ và vị Tỷ-kheo (‘giữa tôi và ông có chuyện gì?’), hoàn toàn không phải ‘có gì là sai khác?’. Cũng lưu ý tránh lỗi tách từ của dict_lookup (‘mañca’ là liên từ sandhi maṁ+ca, không phải ‘cái giường’). |
| `sn9.8:3.1` | *“Bahūhi saddā paccūhā,* | Nhiều tiếng qua tiếng lại, Bậc khổ hạnh kham nhẫn, Chớ cảm thấy bực phiền, Chớ phát sinh nhiễm trước. | “Thật có nhiều tiếng lời chướng ngại, | Đọc đúng ‘bahūhi’ theo nghĩa ‘bahū hi’ (quả thật nhiều) và ‘paccūhā’ (chướng ngại, khác với Sujato ‘echoing’); hiệu đính câu 3.4 ‘na hi tena kilissati’ là mệnh đề giải thích (‘vì chẳng do đó mà bị nhiễm ô’), không phải câu mệnh lệnh ‘Chớ phát sinh nhiễm trước’ như HTMC. |
| `sn9.8:3.3` | *Na tena maṅku hotabbaṁ,* |  | chớ vì thế mà bối rối, | R1-05 (ACCEPTED) |
| `sn9.8:4.2` | *vane vātamigo yathā;* | Ai bị tiếng rối loạn, Như nai trong rừng rú, Được gọi là khinh tâm, Khó tu hành thành tựu. | như con nai gió trong khu rừng, | Khôi phục nghĩa đầy đủ của ‘vātamigo’ (nai gió — loài nai hoang nhạy bén dễ hoảng sợ) và dịch phủ định dứt khoát ‘nāssa sampajjate vataṁ’ (‘chẳng thành tựu được hạnh nguyện’) thay vì ‘Khó tu hành thành tựu’. |
| `sn9.8:4.3` | *Lahucittoti taṁ āhu,* |  | người ta gọi kẻ ấy là ‘tâm dễ dao động’, | R1-06 (ACCEPTED) |

### SN 9.9 — Kinh Vajjiputta (*Vajjiputtasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn9.9:1.2` | *Tena kho pana samayena vesāliyaṁ vajjiputtako sabbaratticāro hoti.* | Lúc bấy giờ một cuộc lễ được tổ chức suốt đêm ở Vesālī. Tỷ-kheo ấy được nghe tiếng nhạc khí, tiếng cồng v.v … đánh lên, tiếng ồn ào khởi lên | Lúc bấy giờ, tại Tỳ-xá-ly có lễ hội suốt đêm của người Vajjiputta. | Khôi phục từ ‘vajjiputtako’ bị lược ở câu 1.2 và ‘vesāliyā’ bị lược ở câu 1.3; bỏ ký tự viết tắt ‘v.v …’ và ‘tiếng cồng’ không có trong MS. |
| `sn9.9:2.1` | *“Ekakā mayaṁ araññe viharāma,* |  | “Ta sống một mình giữa rừng vắng, | R1-07 (ACCEPTED) |
| `sn9.9:2.2` | *Apaviddhaṁva vanasmiṁ dārukaṁ;* | Như khúc gỗ lột vỏ, Lăn lóc trong rừng sâu, Trong đêm tối hân hoan, | như khúc gỗ bị vứt bỏ trong rừng; | ‘apaviddhaṁ’ nghĩa là ‘bị vứt bỏ, bị bỏ mặc’ (không phải ‘lột vỏ’ như HTMC dịch ở cả 2.2 và 4.2); đồng thời bỏ từ ‘tối hân hoan’ không có trong gốc ‘etādisikāya rattiyā’. |
| `sn9.9:2.4` | *Ko su nāmamhehi pāpiyo”ti.* |  | ai lại bất hạnh hơn ta nữa?” | R1-08 (ACCEPTED) |
| `sn9.9:4.4` | *Nerayikā viya saggagāminan”ti.* | Như kẻ đọa địa ngục, Thèm muốn sinh thiên giới. | như kẻ ở địa ngục ao ước người lên cõi trời.” | Bỏ phương ngữ dạng cũ của ‘sinh’ bị cấm theo Hiến pháp v1.1.0-LOCKED và khôi phục đúng đối tượng biến cách đối ‘saggagāminaṁ’ (‘người lên cõi trời’, song song với ‘tassa te’ ở 4.3). |

### SN 9.10 — Kinh Tụng Đọc (*Sajjhāyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn9.10:1.2` | *Tena kho pana samayena so bhikkhu yaṁ sudaṁ pubbe ativelaṁ sajjhāyabahulo viharati so aparen...* | sau một thời gian, trở thành thụ động, im lặng, an phận. | Lúc bấy giờ, vị Tỷ-kheo ấy trước kia từng sống chuyên tụng đọc quá nhiều, nhưng về sau lại ít bận rộn, im lặng và giữ yên. | R1-09 (MODIFIED) |
| `sn9.10:2.1` | *“Kasmā tuvaṁ dhammapadāni bhikkhu,* | Các kinh điển pháp cú? Ai nghe thuyết Chánh pháp, Tâm sinh được tịnh tín. | “Này Tỷ-kheo, sao ông không học tụng các câu Pháp, | Hiệu đính dạng cũ của ‘sinh’ -> ‘sinh’ (v1.1.0-LOCKED) và dịch ‘dhammapadāni’ là ‘các câu Pháp’ (không nhầm với tên bộ kinh Pháp Cú hay ‘kinh điển pháp cú’). |
| `sn9.10:3.2` | *Yāva virāgena samāgamimha;* | Cho đến khi chứng được, Quả vị bậc ly dục; ... Mọi thấy, nghe, xúc cảm, Nhờ trí tuệ hiểu biết, Đều được bỏ một bên. | cho đến khi ta hội ngộ sự ly tham; | Dịch sát ‘virāgena samāgamimha’ (‘hội ngộ sự ly tham’, không diễn giải thành ‘quả vị bậc ly dục’), ‘mutaṁ’ (‘cảm nhận’, bao hàm cảm tri qua mũi/lưỡi/thân và ý), ‘aññāya nikkhepanaṁ’ (‘sự đặt xuống nhờ hiểu biết trọn vẹn’) và bỏ ký tự lỗi ‘Đ’ ở HTMC. |
| `sn9.10:3.4` | *Yaṁ kiñci diṭṭhaṁva sutaṁ mutaṁ vā;* |  | đối với bất cứ điều gì thấy, nghe hay cảm nhận, | R1-10 (MODIFIED) |
| `sn9.10:3.5` | *Aññāya nikkhepanamāhu santo”ti.* |  | các bậc Hiền thiện nói đến việc hiểu biết trọn vẹn rồi đặt xuống.” | R1-10 (MODIFIED) |

### SN 9.11 — Kinh Bất Thiện Tầm (*Akusalavitakkasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn9.11:0.3` | *Akusalavitakkasutta* | 9.11. Bất Chánh Tư Duy | Kinh Bất Thiện Tầm (Akusalavitakkasutta) | Sửa nhan đề theo đúng Pāli ‘akusala-vitakka’ (tầm bất thiện), phân biệt rạch ròi với ‘micchāsaṅkappa’ (tà tư duy / bất chánh tư duy). |
| `sn9.11:1.2` | *Tena kho pana samayena so bhikkhu divāvihāragato pāpake akusale vitakke vitakketi, seyyathidaṁ—* | khi đang nghỉ ban ngày, khởi lên những tư duy ác, bất thiện, như dục tư duy, sân tư duy, hại tư duy. | Lúc bấy giờ, vị Tỷ-kheo ấy khi an trú ban ngày, lại suy nghĩ những suy tầm ác, bất thiện, tức là— | Thống nhất ‘vitakka’ = ‘suy tầm / tầm’ (dục tầm, sân tầm, hại tầm), giữ dấu gạch ngang dài ‘—’ đúng theo Bilara MS tại ‘seyyathidaṁ—’. |
| `sn9.11:2.1` | *“Ayoniso manasikārā,* | Ông tác ý bất chánh, Nên say đắm tư duy. | “Do tác ý không như lý, | Áp dụng đúng thuật ngữ khóa cứng ‘manasikāra’ = ‘tác ý’ (không lẫn ‘tùy niệm’); đồng thời sửa lỗi dịch sai ở HTMC: ‘khajjasi’ (bị động của √khād = ăn) nghĩa là ‘bị gặm nhấm / thiêu đốt’, hoàn toàn không phải ‘say đắm’. |
| `sn9.11:2.3` | *Ayoniso paṭinissajja,* |  | hãy từ bỏ sự tác ý không như lý, | R1-11 (ACCEPTED) |
| `sn9.11:3.1` | *Satthāraṁ dhammamārabbha,* | Nương tựa Phật, Pháp, Tăng, Giữ giới, không thối chuyển, Ông chắc chắn chứng đạt, Hân hoan và hỷ lạc. | Hướng về Bậc Đạo Sư và Pháp, | Hiệu đính ‘Satthāraṁ’ = ‘Bậc Đạo Sư’ (không tự đổi thành ‘Phật’), khôi phục ‘attano’ (‘của chính mình’) ở ‘sīlāni attano’, giữ nghĩa ‘giới hạnh’ theo Từ điển khóa cứng và sửa lỗi thêm ‘không thối chuyển’ không có trong nguyên bản. |

### SN 9.12 — Kinh Giữa Trưa (*Majjhanhikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn9.12:1.2` | *Atha kho tasmiṁ vanasaṇḍe adhivatthā devatā yena so bhikkhu tenupasaṅkami; upasaṅkamitvā tas...* | nói lên những bài kệ này trước mặt Tỷ-kheo | Rồi vị Thiên trú tại khu rừng ấy đi đến chỗ vị Tỷ-kheo ấy; sau khi đến, liền nói bài kệ này trước mặt vị Tỷ-kheo ấy: | Pāli ghi số ít 'imaṁ gāthaṁ' (bài kệ này), không phải số nhiều 'những bài kệ'. |
| `sn9.12:2.2` | *sannisīvesu pakkhisu;* | (không ghi nhận sai lệch HTMC riêng; chỉnh quy ước viết hoa từ bản T1) | khi đàn chim đã đậu yên, | Thống nhất viết thường đầu dòng kệ nối tiếp sau dấu phẩy khớp SN 9.7–9.11 và SN 9.13–9.14 (R1 ACCEPTED). |
| `sn9.12:2.3` | *Saṇateva brahāraññaṁ,* | (không ghi nhận sai lệch HTMC riêng; chỉnh từ bản T1) | khu rừng lớn cứ vang tiếng; | Thay “thật sự” bằng “cứ” cho sát sắc thái liên tục của saṇateva và tự nhiên chất kệ, giữ chấm phẩy theo cú pháp mệnh đề tiếng Việt (R1 MODIFIED). |
| `sn9.12:2.4` | *taṁ bhayaṁ paṭibhāti maṁ.* | Khiến ta run, hoảng sợ. | điều ấy khiến ta thấy đáng sợ.” | Lược phụ từ tăng cường “thật” không có trong nguyên bản và thống nhất viết thường đầu dòng kệ (R1 ACCEPTED). |
| `sn9.12:3.2` | *sannisīvesu pakkhisu;* | (không ghi nhận sai lệch HTMC riêng; chỉnh quy ước viết hoa từ bản T1) | khi đàn chim đã đậu yên, | Đồng bộ với sn9.12:2.2 (R1 ACCEPTED). |
| `sn9.12:3.3` | *Saṇateva brahāraññaṁ,* | (không ghi nhận sai lệch HTMC riêng; chỉnh từ bản T1) | khu rừng lớn cứ vang tiếng; | Đồng bộ với sn9.12:2.3 (R1 MODIFIED). |
| `sn9.12:3.4` | *sā rati paṭibhāti man”ti.* | Hoan hỷ đến với ta. | điều ấy khiến ta thấy vui thích.” | Đồng bộ với sn9.12:2.4: lược chữ “thật” không có trong nguyên bản và viết thường đầu dòng kệ (R1 ACCEPTED). |

### SN 9.13 — Kinh Các Căn Phóng Túng (*Pākatindriyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn9.13:1.1` | *Ekaṁ samayaṁ sambahulā bhikkhū kosalesu viharanti aññatarasmiṁ vanasaṇḍe uddhatā unnaḷā capa...* | rất nhiều Tỷ-kheo ... cống cao, ngạo mạn, ồn ào, lắm miệng, lắm lời | Một thời, nhiều vị Tỷ-kheo trú tại xứ Kiều-tát-la, trong một khu rừng rậm nọ, sống cống cao, ngạo mạn, khinh suất, lắm miệ... | Sambahulā = nhiều (không phải 'rất nhiều'); capalā = khinh suất/bốc đồng (không phải 'ồn ào'); vikiṇṇavācā = nói năng bừa bãi/tản mác. Khôi phục đầy đủ 10 tính từ Pāli. |
| `sn9.13:1.2` | *Atha kho yā tasmiṁ vanasaṇḍe adhivatthā devatā tesaṁ bhikkhūnaṁ anukampikā atthakāmā te bhik...* | muốn hạnh phúc | Rồi vị Thiên trú tại khu rừng ấy, vì thương xót các vị Tỷ-kheo ấy, muốn điều lợi ích, muốn cảnh tỉnh các vị Tỷ-kheo ấy, bè... | Atthakāmā nghĩa là muốn điều lợi ích (welfare/benefit), khác với sukhakāma (muốn hạnh phúc). |
| `sn9.13:2.1` | *“Sukhajīvino pure āsuṁ,* | (không ghi nhận sai lệch HTMC riêng; chỉnh từ bản T1) | “Thuở trước đã sống an lạc, | Lược phó từ “thật” không có trong Sukhajīvino pure āsuṁ (R1 ACCEPTED). |
| `sn9.13:2.2` | *bhikkhū gotamasāvakā;* | Chúng đệ tử Cù-đàm | các Tỷ-kheo, đệ tử của Gotama; | Giữ chính tả Pāli 'Gotama' theo danh sách proper_noun_canonical_map (v1.1.0-LOCKED) và kế thừa [TM]. |
| `sn9.13:3.1` | *Dupposaṁ katvā attānaṁ,* | Nay tự làm ác hạnh | Nay tự khiến mình thành kẻ khó nuôi dưỡng, | Hiệu đính lỗi dịch nghĩa: 'dupposaṁ katvā attānaṁ' là tự khiến mình thành kẻ khó nuôi dưỡng/khó chăm sóc (du + posa), không phải 'ác hạnh' (duccarita). |
| `sn9.13:3.3` | *Bhutvā bhutvā nipajjanti,* | Họ ăn, ăn ngã gục | ăn rồi lại ăn, rồi nằm dài, | Nipajjanti nghĩa là nằm xuống/nằm dài, không phải 'ngã gục'; kế thừa [TM]. |
| `sn9.13:3.4` | *parāgāresu mucchitā.* | Thèm khát vật nhà người. | say sưa mê muội trong nhà người khác. | Parāgāresu là định sở cách số nhiều ('trong nhà người khác'); mucchitā là mê muội/bất tỉnh vì say sưa thụ hưởng, không phải 'thèm khát vật'. |
| `sn9.13:4.2` | *idhekacce vadāmahaṁ;* | Đảnh lễ một vài vị, | con ở đây chỉ nói về một số vị; | Hiệu đính lỗi đảo nghĩa nghiêm trọng: 'idhekacce vadāmahaṁ' là 'ở đây con chỉ nói về một số vị' (vị Thiên đảnh lễ Tăng đoàn ở 4.1, không phải đảnh lễ nhóm Tỷ-kheo phóng dật ở 4.3–4.4). |
| `sn9.13:4.4` | *yathā petā tatheva te.* | Họ sống như ngạ quỉ. | họ cũng y như những người đã chết. | Bỏ cách nói giảm “những người đã khuất” và cụm khẩu ngữ “giống hệt như”, giữ âm hưởng trang nghiêm với “người đã chết” (R1 MODIFIED). |
| `sn9.13:6.1` | *Atha kho te bhikkhū tāya devatāya saṁvejitā saṁvegamāpādunti.* | (không ghi nhận sai lệch HTMC riêng; chỉnh thuật ngữ saṁvega từ bản T1) | Bấy giờ, các vị Tỷ-kheo ấy được vị Thiên ấy cảnh tỉnh, liền rúng động, sinh tâm cấp bách. | Thay “tâm tỉnh thức mãnh liệt” để giữ đủ sắc thái rúng động kinh cảm và cấp bách của saṁvega, đồng bộ với sn9_b02 và 1.2 (R1 MODIFIED). |

### SN 9.14 — Kinh Kẻ Trộm Hương Hoa (*Gandhatthenasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn9.14:0.3` | *Gandhatthenasutta* | (chỉnh nhan đề từ bản T1 theo nguyên bản Gandhatthenasutta) | Kinh Kẻ Trộm Hương (Gandhatthenasutta) | Bỏ chữ “Hoa” thêm ngoài nguyên bản để nhất quán với thân kinh 2.4 và 3.4 (R1 ACCEPTED). |
| `sn9.14:1.2` | *Tena kho pana samayena so bhikkhu pacchābhattaṁ piṇḍapātapaṭikkanto pokkharaṇiṁ ogāhetvā pad...* | (không ghi nhận sai lệch HTMC riêng; chỉnh thể động từ từ bản T1) | Lúc bấy giờ, vị Tỷ-kheo ấy sau bữa ăn, khi đã đi khất thực trở về, lội xuống hồ sen và ngửi một bông sen hồng. | Thêm “đã” để biểu thị đúng thể hoàn tất của quá khứ phân từ piṇḍapātapaṭikkanto (R1 ACCEPTED). |
| `sn9.14:2.1` | *“Yametaṁ vārijaṁ pupphaṁ,* | Hoa này từ nước sinh, | “Bông hoa sinh từ nước này, | Chuẩn hóa chính tả toàn dân 'sinh' (thay dạng cũ của 'sinh') theo Hiến pháp v1.1.0-LOCKED. |
| `sn9.14:2.3` | *Ekaṅgametaṁ theyyānaṁ,* | Như vậy một loại trộm, | đây là một chi phần của sự trộm cắp; | Dùng thuật ngữ kinh điển “một chi phần” (aṅga) thay cho “một yếu tố” (R1 ACCEPTED). |
| `sn9.14:3.3` | *Atha kena nu vaṇṇena,* | Vậy do hình tướng gì, | vậy bởi lý do gì | Thành ngữ 'kena nu vaṇṇena' trong ngữ cảnh hỏi đáp có nghĩa 'bởi lý do/cơ sở gì'. |
| `sn9.14:4.2` | *puṇḍarīkāni bhañjati;* | Ăn dùng các loại sen. | và bẻ gãy các bông sen trắng; | Hiệu đính cả HTMC lẫn Sujato EN: 'puṇḍarīkāni bhañjati' là bẻ gãy các bông sen trắng (HTMC mất 'sen trắng' và đổi 'bhañjati' thành 'ăn dùng'; Sujato EN đảo trật tự câu 4.1–4.4 và khái quát thành 'the flowers'). |
| `sn9.14:4.3` | *Evaṁ ākiṇṇakammanto,* | (không ghi nhận sai lệch HTMC riêng; chỉnh sắc thái từ bản T1) | người làm những việc thô thiển như thế, | Phân biệt ākiṇṇakammanto (“thô thiển”) với ākiṇṇaluddo (“thô bạo và tàn nhẫn”) tại 5.1 (R1 ACCEPTED). |
| `sn9.14:4.4` | *kasmā eso na vuccatī”ti.* | (không ghi nhận sai lệch HTMC riêng; chỉnh phép đối từ bản T1) | sao kẻ ấy lại không bị gọi như thế?” | Khôi phục phép đối song trực tiếp của động từ vuccati giữa 3.4 và 4.4 (R1 ACCEPTED). |
| `sn9.14:5.4` | *tvañcārahāmi vattave.* | (không ghi nhận sai lệch HTMC riêng; chỉnh cú pháp từ bản T1) | còn ông là người ta nên khuyên bảo. | Bám đúng chủ thể ngôi thứ nhất của arahāmi vattave và bỏ cụm gượng “khuyên nói” (R1 ACCEPTED). |
| `sn9.14:6.3` | *Vālaggamattaṁ pāpassa,* | Với kẻ ác nhìn thấy, | dù điều ác nhỏ bằng đầu sợi lông | Hiệu đính lỗi dịch nghiêm trọng: 'vālaggamattaṁ pāpassa' là phần điều ác nhỏ bằng đầu sợi lông (sở hữu cách bổ nghĩa vālaggamattaṁ), không phải 'kẻ ác'. |
| `sn9.14:8.2` | *napi te bhatakāmhase;* | Ông cũng không làm bậy, | cũng chẳng phải người làm thuê của ông; | Hiệu đính lỗi sai nghĩa hoàn toàn: 'napi te bhatakāmhase' = 'chúng tôi cũng chẳng phải người làm thuê của ông' (bhataka = người làm thuê/đầy tớ + amhase = chúng tôi là). |
| `sn9.14:8.4` | *yena gaccheyya suggatin”ti.* | Ông có thể sinh Thiên. | con đường đưa ông đi đến cõi lành.” | Thay phương ngữ dạng cũ của 'sinh' và dịch sát 'yena gaccheyya suggatiṁ' (con đường đưa đến cõi lành, rộng hơn việc thu hẹp chỉ 'sinh Thiên'). |
| `sn9.14:9.1` | *Atha kho so bhikkhu tāya devatāya saṁvejito saṁvegamāpādīti.* | (không ghi nhận sai lệch HTMC riêng; chỉnh thuật ngữ saṁvega từ bản T1) | Bấy giờ, vị Tỷ-kheo ấy được vị Thiên ấy cảnh tỉnh, liền rúng động, sinh tâm cấp bách. | Đồng bộ hoàn toàn với sn9.13:6.1 cho cụm saṁvejito saṁvegamāpādi (R1 MODIFIED). |
| `sn9.14:10.1` | *Vivekaṁ upaṭṭhānañca,* | (bản HTMC và Sujato EN đều không có phần kết phẩm và uddāna) | Viễn Ly cùng Chuyên Tâm, | Tránh tách một tựa kinh thành hai (“Săn Sóc, Hầu Hạ”) và đồng bộ với sn9.2:0.3 trong sn9_b01_final.json (R1 MODIFIED). |
| `sn9.14:10.4` | *Nāgadattañca kulagharaṇī.* | (bản HTMC và Sujato EN đều không có phần kết phẩm và uddāna) | Nāgadatta và Nữ Gia Chủ. | Thay “Gia Phụ” (dễ đọc nhầm là cha) bằng “Nữ Gia Chủ” rõ nghĩa; ghi chú rà soát đồng bộ chéo với sn9.8:0.3 (R1 ACCEPTED). |

### SN 10.1 — Kinh Dạ-xoa Indaka (*Indakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn10.1:1.2` | *ekaṁ samayaṁ bhagavā rājagahe viharati indakūṭe pabbate, indakassa yakkhassa bhavane.* | núi Indakuuta | Một thời, Thế Tôn trú tại thành Vương Xá, trên núi Indakūṭa, tại trú xứ của Dạ-xoa Indaka. | Chuẩn hóa dấu phụ quốc tế Mahāsaṅgīti (Indakūṭa), thay dạng chuyển tự ASCII lỗi 'Indakuuta' ở bản cũ. |
| `sn10.1:1.3` | *Atha kho indako yakkho yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavantaṁ gāthāya ajjhabh...* | nói lên những bài kệ | Bấy giờ, Dạ-xoa Indaka đi đến chỗ Thế Tôn; sau khi đến, y nói với Thế Tôn bằng bài kệ: | Nguyên bản Pāli dùng cách công cụ số ít 'gāthāya' (một bài kệ), bản cũ dịch số nhiều 'những bài kệ'. |
| `sn10.1:2.3` | *Kutassa aṭṭhīyakapiṇḍameti,* | Từ đâu xương thịt đến, / Trong thân thể hiện tại? | Từ đâu xương và khối gan đến với người ấy, | Đồng bộ đại từ ‘người này/người ấy’ (thay ‘nó’) cho ‘ayaṁ/assa’ xuyên suốt sn10.1:2.2–2.4 và 4.1–4.4, vẫn giữ nghĩa đen ‘aṭṭhi’ (xương) và ‘yakapiṇḍa’ (khối gan). |
| `sn10.1:3.5` | *Ghanā pasākhā jāyanti,* | Rồi đến Pasàkha (chi tiết), | Từ khối thịt đặc sinh ra các nhánh chi, | Cập nhật sau khi bổ sung chú giải ngắn cho bốn giai đoạn phôi thai ở 3.1–3.4 (‘chất phôi lỏng (kalala)’, ‘khối bọt (abbuda)’, ‘mảnh thịt (pesi)’, ‘khối thịt đặc (ghana)’); giữ sửa lỗi ‘pasākhā’ = các nhánh chi. |

### SN 10.2 — Kinh Dạ-xoa Sakkanāmaka (*Sakkanāmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn10.2:3.3` | *Na taṁ arahati sappañño,* | Không một lý do nào, / Xứng đáng bậc trí tuệ, / Với lòng từ lân mẫn, | Bậc có trí không nên đối với điều ấy, | Cập nhật đối cách ‘taṁ’ (‘đối với điều ấy’ thay ‘vì thế’) và đồng nhất ‘manasā’ = ‘tâm’ với sn10.2:4.1 (‘Nếu với tâm thanh tịnh,’). |

### SN 10.3 — Kinh Dạ-xoa Sūciloma (*Sūcilomasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn10.3:1.1` | *Ekaṁ samayaṁ bhagavā gayāyaṁ viharati ṭaṅkitamañce sūcilomassa yakkhassa bhavane.* | ở Gayà, trên hòn đá Tankita tại trú xứ của Dạ-xoa Suciloma | Một thời, Thế Tôn trú tại Gayā, trên bệ đá Ṭaṅkitamañca, tại trú xứ của Dạ-xoa Sūciloma. | Bảo toàn đủ dấu phụ MS (Gayā, Ṭaṅkitamañca, Sūciloma) và dịch đủ thành tố 'mañca' (bệ đá/giường đá). |
| `sn10.3:2.9` | *“Na khvāhaṁ taṁ, āvuso, passāmi sadevake loke samārake sabrahmake sassamaṇabrāhmaṇiyā pajāya...* | quăng Ta qua bờ bên kia. | “Này Hiền giả, trong thế giới gồm có chư Thiên, Ma vương và Phạm thiên, trong quần chúng gồm có các Sa-môn và Bà-la-môn, c... | Khôi phục cụm 'pāragaṅgāya' (bờ bên kia sông Hằng) bị lược mất ở bản cũ; đồng thời thống nhất thuật ngữ 'Ma vương', 'Phạm thiên', 'các Sa-môn và Bà-la-môn'. |
| `sn10.3:3.4` | *Kumārakā dhaṅkamivossajantī”ti.* | Như quạ được bầy trẻ, / Thả bay rồi kéo lại? | tung [tâm] đi như lũ trẻ thả con quạ?” | Hoàn thiện động từ chung ‘ossajanti’ ở cả 3.3–3.4 và 4.3–4.4, đồng thời lược bỏ cụm diễn giải thêm ‘Quấy nhiễu con người’ vốn không có trong Pāli ở [TM] snp2.5 tại câu 4.4. |
| `sn10.3:5.3` | *Puthū visattā kāmesu,* | Phàm phu bám ác dục, / Như cây leo khắp rừng. | Dính mắc vô vàn trong các món dục lạc, | Viết thường ‘như’ ở câu 5.4 sau dấu phẩy khớp nguyên bản Pāli viết thường ‘māluvāva’, đồng bộ cùng sn10.3:5.2. |

### SN 10.4 — Kinh Dạ-xoa Maṇibhadda (*Maṇibhaddasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn10.4:1.1` | *Ekaṁ samayaṁ bhagavā magadhesu viharati maṇimālike cetiye maṇibhaddassa yakkhassa bhavane.* | dân chúng Magadha, tại điện thờ Manimàlaka, tại một trú xứ của Dạ-xoa Manibhadda | Một thời, Thế Tôn trú tại xứ Ma-kiệt-đà, ở điện thờ Maṇimālika, tại trú xứ của Dạ-xoa Maṇibhadda. | Chuẩn hóa tên quen thuộc 'Ma-kiệt-đà' theo Hiến pháp v1.1.0-LOCKED và sửa chính tả/dấu phụ MS 'Maṇimālika' (bản cũ ghi sai nguyên âm thành 'Manimàlaka') cùng 'Maṇibhadda'. |

### SN 10.5 — Kinh Sānu (*Sānusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn10.5:2.1` | *“Cātuddasiṁ pañcadasiṁ,* | Con ta là La-hán, / Đối với ta là vậy, / Và chính ta được nghe, / Vị La-hán nói vậy. | “Ngày mười bốn, mười lăm, | Hiệu đính lỗi dịch và xáo trộn thứ tự lớn ở bản cũ: nguyên bản Pāli không hề nói 'con ta là La-hán' mà mở đầu bằng ngày trai giới (cātuddasiṁ pañcadasiṁ) và kết bằng 'iti me arahataṁ sutaṁ' (có gạch nối chuẩn 'A-la-hán'). |
| `sn10.5:2.3` | *Pāṭihāriyapakkhañca,* | Cả ngày lễ đặc biệt, | Cùng kỳ nửa tháng thần biến, | Sát nghĩa nguyên bản 'pāṭihāriyapakkha' (pakkha là nửa tháng/kỳ nửa tháng, không chỉ một 'ngày lễ'). |
| `sn10.5:3.3` | *Na tehi yakkhā kīḷanti,* | Dạ-xoa không ám ảnh, | Dạ-xoa không đùa bỡn với họ, | Động từ 'kīḷanti' (√kīḷ) nghĩa gốc là vui chơi, đùa bỡn. |
| `sn10.5:6.1` | *Sānuṁ pabuddhaṁ vajjāsi,* | Người nói với Sānu, / Có trí và sáng suốt, | Khi Sānu tỉnh lại, hãy bảo nó | Hiệu đính lỗi hiểu sai từ 'pabuddhaṁ' (đã tỉnh lại sau khi bị Dạ-xoa nhập) thành 'có trí và sáng suốt', đồng thời phục hồi đúng chủ thể câu nói (Dạ-xoa dặn mẹ của Sānu). |
| `sn10.5:7.4` | *uppaccāpi palāyato”ti.* | Dầu có đứng lên chạy, / Chạy một mạch, chạy dài. | dẫu có tung bay mà chạy trốn.” | Sát nghĩa 'uppaccāpi palāyato' (uppatitvā api = dẫu tung bay lên không mà trốn chạy). |
| `sn10.5:11.1` | *Abhidhāvatha bhaddante,* | Hãy dong ruổi đời con, / Ta chúc con hạnh phúc, / Hãy sống như thế nào, / Không làm ai bực phiền. | Mau chạy tới đây, thưa chư vị hiền đức, | Chỉnh văn phong hô cách ‘bhaddante’ (‘thưa chư vị hiền đức’), nâng sắc thái trang nghiêm của ‘ujjhāpayāmase’ (‘kêu than’) và đổi sang dấu chấm hỏi cuối câu hỏi tu từ 11.2. |

### SN 10.6 — Kinh Piyaṅkara (*Piyaṅkarasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn10.6:1.1` | *Ekaṁ samayaṁ āyasmā anuruddho sāvatthiyaṁ viharati jetavane anāthapiṇḍikassa ārāme.* | Tôn giả Anuruddha (bản tiếng Anh Sujato ghi nhầm 'Venerable Sāriputta') | Một thời, Tôn giả Anuruddha trú tại Xá-vệ, ở Kỳ Viên, khu vườn của ông Anāthapiṇḍika. | Bám tuyệt đối nguyên bản Pāli Mahāsaṅgīti 'āyasmā anuruddho', loại trừ lỗi nhầm tên nhân vật sang Sāriputta trong bản tham chiếu EN Sujato. |
| `sn10.6:1.2` | *Tena kho pana samayena āyasmā anuruddho rattiyā paccūsasamayaṁ paccuṭṭhāya dhammapadāni bhās...* | đang tụng đọc pháp cú. | Lúc bấy giờ, Tôn giả Anuruddha thức dậy vào lúc rạng sáng cuối đêm, tụng đọc các câu pháp. | Ở đây 'dhammapadāni' (và số ít 'dhammapadaṁ' ở câu 2.3) chỉ những câu/đoạn giáo pháp nói chung, tránh hiểu nhầm thành tên bộ kinh Dhammapada (Kinh Pháp Cú). |
| `sn10.6:3.4` | *Api muccema pisācayoniyā”ti.* | Chúng ta thoát ngạ quỷ. | mong sao chúng ta thoát khỏi loài quỷ pisāca.” | Nguyên bản 'pisācayoniyā' là loài quỷ pisāca, không phải ngạ quỷ (peta); đồng thời giữ 'api' (mong sao/họa chăng) và sửa 'sinh vật' thành 'sinh vật' ở câu 3.1. |

### SN 10.7 — Kinh Punabbasu (*Punabbasusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn10.7:1.4` | *Atha kho punabbasumātā yakkhinī puttake evaṁ tosesi:* | Rồi một nữ Dạ-xoa, mẹ Punabbasu dỗ con nín như sau: | Bấy giờ, nữ Dạ-xoa mẹ của Punabbasu dỗ dành các con nhỏ như vầy: | Sát số nhiều puttake (gồm cả con trai Punabbasu và con gái Uttarā) và nghĩa động từ tosesi (dỗ dành/làm yên lòng). |
| `sn10.7:2.1` | *“Tuṇhī uttarike hohi,* | Này Uttarika! | “Hãy im lặng đi, bé Uttarikā, | R1 ACCEPTED: chuẩn hóa dấu phụ trường âm Pāli của tên giảm kích Uttarikā (từ hô cách uttarike). |
| `sn10.7:2.3` | *Yāvāhaṁ buddhaseṭṭhassa,* | Để mẹ được nghe pháp. / Đạo Sư, tối thượng Phật, | để mẹ lắng nghe Pháp | R1 MODIFIED: hợp nhất quan hệ đồng vị buddhaseṭṭhassa và satthuno cùng bổ nghĩa cho dhammaṁ, xóa lặp động từ ‘nghe’. |
| `sn10.7:2.4` | *dhammaṁ sossāmi satthuno.* | Để mẹ được nghe pháp. / Đạo Sư, tối thượng Phật, | của Đức Phật tối thượng, bậc Đạo Sư. | R1 MODIFIED (đi kèm 2.3): bảo toàn trật tự Pāli buddhaseṭṭhassa trước satthuno trong cụm sở hữu cách đồng vị. |
| `sn10.7:4.3` | *Tato piyatarā mayhaṁ,* | Nhưng đối với đạo pháp, / Mẹ ái lạc nhiều hơn. | nhưng còn thân yêu hơn cả hai người ấy đối với mẹ | R1 ACCEPTED: thay ‘điều ấy’ bằng ‘hai người ấy’ cho tato quy chiếu rõ về con và chồng ở 4.1–4.2. |
| `sn10.7:4.4` | *assa dhammassa magganā.* | Nhưng đối với đạo pháp, / Mẹ ái lạc nhiều hơn. | chính là sự tầm cầu Pháp này. | Khôi phục danh từ magganā (sự tầm cầu) bị lược bỏ trong bản Minh Châu. |
| `sn10.7:5.1` | *Na hi putto pati vāpi,* | Con hay chồng dầu thân, | Bởi con hay chồng cũng chẳng thể, | R1 MODIFIED: gỡ cú pháp dịch gượng đồng thời giữ từ phủ định ‘chẳng’ tại 5.1 đối xứng 1–1 với Na. |
| `sn10.7:5.2` | *piyo dukkhā pamocaye;* | Không cứu ta thoát khổ, | dẫu thân yêu, giải thoát mình khỏi khổ đau, | R1 MODIFIED (đi kèm 5.1): bổ sung tân ngữ ‘mình’ cộng hưởng 4.1–4.2, giữ piyo tại 5.2 và đổi ‘;’ thành ‘,’ nối mạch na hi ... yathā. |
| `sn10.7:5.4` | *dukkhā moceti pāṇinaṁ.* | Không như nghe diệu pháp, / Chúng sinh được thoát khổ. | giải thoát chúng sinh khỏi khổ đau. | Chuẩn hóa chính tả 'sinh' theo Hiến pháp v1.1.0-LOCKED (thay dạng cũ của 'sinh') và sửa cấu trúc na hi... yathā sang đối sánh mạch lạc. |
| `sn10.7:6.1` | *Loke dukkhaparetasmiṁ,* | Trong đau khổ đời sau, | Trong thế gian đang chìm ngập khổ đau, | Hiệu đính lỗi nghĩa: Pāli là loke (trong thế gian/cõi đời này), không phải paraloke (đời sau). |
| `sn10.7:6.4` | *Yaṁ dhammaṁ abhisambudhaṁ;* | Chánh pháp Ngài giác ngộ, | giáo pháp nào đã được chứng ngộ viên mãn, | R1 ACCEPTED: sửa ‘giác ngộ’ thành ‘chứng ngộ’ cho phù hợp đối tượng là giáo pháp. |
| `sn10.7:7.3` | *Dhammameva nisāmehi,* | Mẹ hãy lắng nghe pháp, | mẹ hãy chỉ chuyên chú lắng nghe Pháp thôi, | R1 ACCEPTED: đảo ‘chỉ hãy’ thành ‘hãy chỉ’ tự nhiên tiếng Việt, giữ tiểu từ eva. |
| `sn10.7:7.6` | *ammā dukkhaṁ carāmase.* | Chúng ta trôi sinh tử. | mẹ ơi, chúng ta mới phải sống trong khổ đau. | Sát nguyên văn ammā dukkhaṁ carāmase; không tự thêm từ 'sinh tử' và tránh phương ngữ dạng cũ của 'sinh'. |
| `sn10.7:8.4` | *dhammaṁ deseti cakkhumā”ti.* | Bậc Pháp nhãn thuyết pháp. | bậc Hữu Nhãn đang thuyết giảng Pháp.” | R1 ACCEPTED: đổi ‘Chánh pháp’ thành ‘Pháp’ khớp dhammaṁ (phân biệt với saddhammaṁ ở 7.4–7.5). |
| `sn10.7:9.1` | *“Sādhu kho paṇḍito nāma,* | Hữu trí thay, con ta! | “Lành thay, thật là đứa con hiền trí, | R1 ACCEPTED: bỏ lặp ‘thay ... thay’ và bỏ ‘bậc’ không hợp sắc thái paṇḍito bổ nghĩa cho putto. |
| `sn10.7:9.2` | *putto jāto uresayo;* | Con ta sinh ẵm ngực. | do mẹ sinh ra và ẵm ấp trước ngực! | R1 ACCEPTED (đi kèm 9.1): lược lặp ‘đứa con’ sau khi chuyển sang 9.1. |
| `sn10.7:9.3` | *Putto me buddhaseṭṭhassa,* | Nay con ta ái lạc, / Tịnh pháp Vô thượng Phật. | Con của mẹ quý mến | R1 MODIFIED: bỏ ‘đối với’ sai quan hệ sở hữu cách Pāli, dùng ‘quý mến’ cộng hưởng piyāyanā (3.4). |
| `sn10.7:9.4` | *dhammaṁ suddhaṁ piyāyati.* | Nay con ta ái lạc, / Tịnh pháp Vô thượng Phật. | giáo pháp thanh tịnh của Đức Phật tối thượng. | R1 MODIFIED (đi kèm 9.3): bỏ từ thêm ‘hết lòng’ và khôi phục sở hữu cách buddhaseṭṭhassa bổ nghĩa cho dhammaṁ suddhaṁ. |
| `sn10.7:10.2` | *ajjāhamhi samuggatā;* | Nay ta được sống lại, | hôm nay mẹ đã vượt lên rồi! | R1 ACCEPTED: đổi ‘vươn lên’ sang ‘vượt lên’ chuẩn sắc thái tâm linh của samuggatā. |
| `sn10.7:10.4` | *uttarāpi suṇātu me”ti.* | Này con Uttara! / Hãy nghe theo lời ta. | Uttarā cũng hãy lắng nghe lời mẹ!” | Chuẩn hóa dấu phụ Mahāsaṅgīti Uttarā (bản Minh Châu thiếu macron ā, và ở kệ 7 ghi sai thành Uttarà). |

### SN 10.8 — Kinh Sudatta (Cấp Cô Độc) (*Sudattasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn10.8:1.1` | *Ekaṁ samayaṁ bhagavā rājagahe viharati sītavane.* | Một thời Thế Tôn ở Rājagaha (Vương Xá), tại rừng Sìta. | Một thời, Thế Tôn trú tại thành Vương Xá, ở rừng Sītavana. | Thống nhất địa danh 'thành Vương Xá' theo Hiến pháp và chuẩn hóa dấu phụ Pāli Sītavana (thay 'Sìta'). |
| `sn10.8:1.2` | *Tena kho pana samayena anāthapiṇḍiko gahapati rājagahaṁ anuppatto hoti kenacideva karaṇīyena.* | Lúc bấy giờ cư sĩ Anāthapiṇḍika (Cấp Cô Độc) đã đến Rājagaha để làm một vài công việc. | Lúc bấy giờ, gia chủ Anāthapiṇḍika đã đến thành Vương Xá vì một công việc nào đó. | R1 ACCEPTED: chuẩn hóa số ít bất định kenacideva karaṇīyena. |
| `sn10.8:1.4` | *“buddho kira loke uppanno”ti.* | Cư sĩ Anāthapiṇḍika được nghe đức Phật đã ra đời | “Nghe nói một Đức Phật đã xuất hiện ở đời.” | Bảo toàn sắc thái tiểu từ truyền văn kira ('nghe nói') và cấu trúc trích dẫn trực tiếp trong Pāli. |
| `sn10.8:1.7` | *Sve dānāhaṁ kālena bhagavantaṁ dassanāya gamissāmī”ti buddhagatāya satiyā nipajji.* | Ngày mai mới phải thời ta đến yết kiến Thế Tôn”. Như vậy với ý nghĩ đi yết kiến đức Phật, ông Anāthapiṇḍika nằm ngủ. | Ngày mai, vào lúc sáng sớm, ta sẽ đi yết kiến Thế Tôn.” Rồi ông đi nằm nghỉ với tâm niệm hướng về Phật. | R1 MODIFIED: sửa kālena thành ‘vào lúc sáng sớm’ khớp mạch 1.8; giữ ‘hướng về Phật’ để qua Cổng Kiểm Toán Hiến pháp v1.1.0-LOCKED (tránh xung đột bhagavantaṁ với từ ghép buddhagatāya). |
| `sn10.8:1.9` | *Atha kho anāthapiṇḍiko gahapati yena sivathikadvāraṁ tenupasaṅkami.* | Rồi cư sĩ Anāthapiṇḍika đi đến cửa Sìvatthika (nghĩa địa), | Rồi gia chủ Anāthapiṇḍika đi đến cổng Sivathika. | Chuẩn hóa chính tả MS Sivathika (sửa lỗi 'Sìvatthika' dư t và sai dấu ì) và dịch đúng gahapati là 'gia chủ' để phân biệt với upāsaka ('cư sĩ'). |
| `sn10.8:1.11` | *Atha kho anāthapiṇḍikassa gahapatissa nagaramhā nikkhamantassa āloko antaradhāyi, andhakāro ...* | Và khi ông ra khỏi thành phố, ánh sáng biến mất và bóng tối hiện ra. Ông sợ hãi, hoảng hốt, lông tóc dựng ngược và muốn đi trở về. | Rồi khi gia chủ Anāthapiṇḍika vừa rời khỏi thành, ánh sáng biến mất, bóng tối hiện ra; nỗi sợ hãi, bàng hoàng và lông tóc ... | R1 ACCEPTED: sửa tatova sang nghĩa không gian ‘ngay từ chỗ ấy’ và bỏ chữ ‘lại’ sai ngữ cảnh ở lần hoảng sợ đầu tiên. |
| `sn10.8:1.12` | *Atha kho sivako yakkho antarahito saddamanussāvesi:* | Rồi Dạ-xoa Sìvaka ẩn hình, lên tiếng như sau: | Bấy giờ, Dạ-xoa Sivaka ẩn hình cất tiếng nói: | Chuẩn hóa chính tả MS Sivaka (sửa lỗi 'Sìvaka'). |
| `sn10.8:2.2` | *Sataṁ assatarīrathā;* | Trăm xe do ngựa kéo, | một trăm cỗ xe do la kéo; | Hiệu đính nghĩa từ vựng: assatarī là la cái (mule), khác với assa (ngựa) ở dòng 2.1. |
| `sn10.8:2.3` | *Sataṁ kaññāsahassāni,* | Cả trăm ngàn thiếu nữ, | một trăm ngàn thiếu nữ | Chốt chuẩn số học sataṁ kaññāsahassāni = 100 × 1.000 = 100.000 thiếu nữ (một trăm ngàn). |
| `sn10.8:2.4` | *Āmukkamaṇikuṇḍalā;* | Được trang sức bông tai, | đeo khuyên tai nạm ngọc báu; | R1 ACCEPTED: đổi ‘ngọc châu’ sang ‘ngọc báu’ chuẩn nghĩa maṇi. |
| `sn10.8:4.2` | *Dutiyampi kho anāthapiṇḍikassa gahapatissa āloko antaradhāyi, andhakāro pāturahosi, bhayaṁ c...* | Lần thứ hai … (như trên) … | Lần thứ hai, với gia chủ Anāthapiṇḍika, ánh sáng lại biến mất, bóng tối hiện ra; nỗi sợ hãi, bàng hoàng và lông tóc dựng n... | R1 ACCEPTED: đồng bộ sửa tatova sang ‘ngay từ chỗ ấy’, giữ ‘lại muốn’ cho lần thứ hai. |
| `sn10.8:7.2` | *Tatiyampi kho anāthapiṇḍikassa gahapatissa āloko antaradhāyi, andhakāro pāturahosi, bhayaṁ c...* | Lần thứ ba, với Anāthapiṇḍika, ánh sáng biến mất, bóng tối hiện ra. Và sợ hãi, hoảng hốt, lông tóc dựng ngược khởi lên. Và Anāthapiṇḍika muốn trở lui. | Lần thứ ba, với gia chủ Anāthapiṇḍika, ánh sáng lại biến mất, bóng tối hiện ra; nỗi sợ hãi, bàng hoàng và lông tóc dựng ng... | R1 ACCEPTED: đồng bộ sửa tatova sang ‘ngay từ chỗ ấy’, giữ ‘lại muốn’ cho lần thứ ba. |
| `sn10.8:11.6` | *Atha kho anāthapiṇḍiko gahapati, nāmena maṁ bhagavā ālapatīti, haṭṭho udaggo tattheva bhagav...* | Rồi cư sĩ Anāthapiṇḍika nghĩ: “Thế Tôn kêu tên ta”, rồi cúi đầu đảnh lễ chân Thế Tôn | Rồi gia chủ Anāthapiṇḍika nghĩ: “Thế Tôn gọi tên ta!”, lòng vui mừng phấn chấn, liền ngay tại chỗ ấy cúi đầu đảnh lễ dưới ... | Khôi phục hai tính từ haṭṭho udaggo ('vui mừng phấn chấn') và trạng từ tattheva ('ngay tại chỗ ấy') bị lược trong bản Minh Châu. |
| `sn10.8:12.3` | *Yo na limpati kāmesu,* | Không đèo bồng dục vọng, | vị không nhiễm các dục, | R1 ACCEPTED: chuẩn hóa chữ thường sau dấu ‘;’ và nối mượt về ‘bậc Bà-la-môn’ ở 12.2 (tùy biến từ hit [TM]). |
| `sn10.8:12.4` | *sītibhūto nirūpadhi.* | Thanh lương, không sinh y, | trở nên thanh lương, không còn sinh y. | Chuẩn hóa chính tả 'sinh y' thay cho phương ngữ 'sinh y' theo Hiến pháp v1.1.0-LOCKED. |
| `sn10.8:13.3` | *Upasanto sukhaṁ seti,* | Tịch tịnh, sống an lạc, | bậc an tịnh ngủ an lạc, | R1 ACCEPTED: chuẩn hóa chữ thường sau dấu ‘;’ và khôi phục tiếng vọng sukhaṁ seti với 12.1 và 11.7 (tùy biến từ hit [TM]). |

### SN 10.9 — Kinh Tỷ-kheo-ni Sukkā (1) (*Paṭhamasukkāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn10.9:2.2` | *Madhupītāva seyare;* | Mà nay lại nằm dài, / Như say vì rượu ngọt. | mà nằm ngủ như kẻ say rượu mật, | R1 MODIFIED (đi kèm 2.3): thay ‘!’ bằng ‘,’ để nối liền mệnh đề quan hệ ye ... na payirupāsanti. |
| `sn10.9:2.3` | *Ye sukkaṁ na payirupāsanti,* | Không hầu hạ Sukkà, | chẳng đến gần thân cận Sukkā, | R1 MODIFIED: bỏ ‘Họ’ để nối mượt mệnh đề quan hệ với manussā ở 2.1–2.2, giữ ‘chẳng’ khớp na. |
| `sn10.9:2.4` | *Desentiṁ amataṁ padaṁ.* | Đang thuyết pháp bất tử? | vị đang thuyết giảng cảnh giới bất tử? | R1 MODIFIED (đi kèm 2.3): khôi phục dấu ‘?’ cho câu nghi vấn mở đầu bằng Kiṁ ở 2.1. |
| `sn10.9:3.1` | *Tañca pana appaṭivānīyaṁ,* | Pháp ấy không trở lui, | Mà chính Pháp ấy không gây nhàm chán, | R1 ACCEPTED: sửa liên từ ‘Thế nhưng’ sang ‘Mà chính’ sát sắc thái tiếp ý/nhấn mạnh của ca pana. |
| `sn10.9:3.2` | *Asecanakamojavaṁ;* | Cam lồ không lưng vơi. | nguyên chất và đầy tinh túy; | R1 ACCEPTED: thay ‘dồi dào dưỡng chất’ bằng ‘đầy tinh túy’ đúng văn phong kinh điển cho ojavaṁ. |
| `sn10.9:3.3` | *Pivanti maññe sappaññā,* | Ta nghĩ người trí tuệ / Uống nước (cam lồ) ấy, | ta nghĩ bậc trí tuệ như đang uống lấy, | R1 ACCEPTED: bỏ chữ thêm ‘cạn’ không có trong pivanti. |
| `sn10.9:3.4` | *Valāhakamiva panthagū”ti.* | Chẳng khác một đám mưa, / Đối với kẻ lữ hành. | như lữ khách đón uống cơn mưa từ mây.” | R1 ACCEPTED: khôi phục song song động từ uống cho phép ví von valāhakamiva panthagū. |

### SN 10.10 — Kinh Tỷ-kheo-ni Sukkā (2) (*Dutiyasukkāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn10.10:1.2` | *Tena kho pana samayena aññataro upāsako sukkāya bhikkhuniyā bhojanaṁ adāsi.* | Lúc bấy giờ, một người cư sĩ đang cúng dường đồ ăn cho Tỷ-kheo-ni Sukkà. | Lúc bấy giờ, một nam cư sĩ đã cúng dường vật thực cho Tỷ-kheo-ni Sukkā. | Sát thì quá khứ aorist adāsi ('đã cúng dường') và chuẩn hóa dấu phụ Mahāsaṅgīti Sukkā (thay 'Sukkà'). |
| `sn10.10:1.3` | *Atha kho sukkāya bhikkhuniyā abhippasanno yakkho rājagahe rathikāya rathikaṁ siṅghāṭakena si...* | đi từ ngã ba này ba khác ở Rājagaha, | Bấy giờ, một Dạ-xoa có lòng tịnh tín đối với Tỷ-kheo-ni Sukkā liền đi từ đường xe này sang đường xe khác, từ ngã tư này sa... | Hiệu đính siṅghāṭaka = 'ngã tư' (nơi bốn đường gặp nhau) và sửa lỗi đánh máy 'ngã ba này ba khác' trong bản Minh Châu. |
| `sn10.10:2.2` | *Sappañño vatāyaṁ upāsako;* | Cư sĩ có trí này, / Chắc hưởng nhiều công đức, | vị nam cư sĩ này quả có trí tuệ; | R1 MODIFIED: giảm lặp ‘thay ... thay’ giữa 2.1–2.2 và giữ nguyên aorist ‘đã’ ở 2.1. |

### SN 10.11 — Kinh Tỷ-kheo-ni Cīrā (*Cīrāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn10.11:0.3` | *Cīrāsutta* | 10.11. Cirà hay Virà | Kinh Cīrā | Chuẩn hóa tên kinh Cīrāsutta theo nguyên bản Mahāsaṅgīti (bản Minh Châu thiếu macron ī, sai dấu huyền à và ghép dị bản). |
| `sn10.11:1.2` | *ekaṁ samayaṁ bhagavā rājagahe viharati veḷuvane kalandakanivāpe.* | Một thời Thế Tôn trú ở Ràagaha (Vương Xá), | Một thời, Thế Tôn trú tại thành Vương Xá, trong Trúc Lâm, tại chỗ nuôi dưỡng loài sóc. | Sửa lỗi đánh máy 'Ràagaha' của bản Minh Châu và kế thừa chuẩn [TM]. |
| `sn10.11:1.4` | *Atha kho cīrāya bhikkhuniyā abhippasanno yakkho rājagahe rathikāya rathikaṁ siṅghāṭakena siṅ...* | từ ngã ba này đến ngã ba khác tại thành Vương Xá, | Bấy giờ, một Dạ-xoa có lòng tịnh tín đối với Tỷ-kheo-ni Cīrā liền đi từ đường xe này sang đường xe khác, từ ngã tư này san... | Sửa siṅghāṭaka ('ngã ba' → 'ngã tư') và chuẩn hóa chính tả tên riêng Cīrā đồng bộ toàn lô. |
| `sn10.11:2.2` | *Sappañño vatāyaṁ upāsako;* | Cư sĩ có trí này, / Chắc hưởng nhiều công đức, | vị nam cư sĩ này quả có trí tuệ; | R1 MODIFIED: đồng bộ cấu trúc song song tuyệt đối với sn10.10:2.1–2.2. |
| `sn10.11:2.4` | *Sabbayogehi vippamuttiyā”ti.* | Tất cả mọi khổ ách. | vị đã hoàn toàn giải thoát khỏi mọi ách trói buộc.” | Chuẩn xác thuật ngữ sabbayogehi ('mọi ách trói buộc'), phân biệt rạch ròi với sabbaganthehi ('mọi nút thắt') trong SN 10.7 và 10.10. |

### SN 10.12 — Kinh Dạ-xoa Āḷavaka (*Āḷavakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn10.12:0.3` | *Āḷavakasutta* | 10.12. Alava | Kinh Āḷavaka (Āḷavakasutta) | Khôi phục chính tả và đầy đủ dấu phụ Pāli Mahāsaṅgīti (Āḷavakasutta) thay vì tên rút gọn thiếu dấu 'Alava'. |
| `sn10.12:1.2` | *ekaṁ samayaṁ bhagavā āḷaviyaṁ viharati āḷavakassa yakkhassa bhavane.* | trú ở Āḷavi, tại trú xứ của Dạ-xoa Alavakka | Một thời, Thế Tôn trú tại xứ Āḷavī, ở trú xứ của Dạ-xoa Āḷavaka. | Thống nhất dấu phụ chuẩn MS (āḷaviyaṁ → Āḷavī, āḷavakassa → Āḷavaka); bản tham chiếu viết sai không nhất quán bốn kiểu (Alavakka, Āḷavaka, Āḷavika, Āḷavi). |
| `sn10.12:1.3` | *Atha kho āḷavako yakkho yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavantaṁ etadavoca:* | Rồi Dạ-xoa Āḷavaka nói với Thế Tôn: | Bấy giờ, Dạ-xoa Āḷavaka đi đến chỗ Thế Tôn; sau khi đến, nói với Thế Tôn: | Khôi phục trọn vẹn vế Pāli 'yena bhagavā tenupasaṅkami; upasaṅkamitvā' bị bản tham chiếu lược bỏ. |
| `sn10.12:1.20` | *“Na khvāhaṁ taṁ, āvuso, nikkhamissāmi.* | —Này Hiền giả, Ta không đi ra. | “Này Hiền giả, Ta quả thật sẽ không theo lời ông mà đi ra nữa. | Sát nghĩa tiểu từ nhấn mạnh ‘khu’ (‘quả thật’) và tránh hiểu nhầm đối cách ‘taṁ’ (‘theo lời ông’, thay vì ‘vì ông’), đồng thời giữ ‘nữa’ tự nhiên cho lần từ chối thứ tư (R1-05 MODIFIED). |
| `sn10.12:1.23` | *Sace me na byākarissasi, cittaṁ vā te khipissāmi, hadayaṁ vā te phālessāmi, pādesu vā gahetv...* | Nếu Ông không trả lời ta được, ta sẽ làm tâm Ông điên loạn, hay ta làm Ông bể tim, hay nắm lấy chân, ta sẽ quăng Ông qua bờ bên kia sông Hằng. | Nếu ông không trả lời cho ta, ta sẽ làm tâm trí ông điên loạn, hoặc ta sẽ làm vỡ nát trái tim ông, hoặc nắm lấy hai chân ô... | Bỏ chữ ‘được’ vì ‘byākarissasi’ là thì tương lai chủ động, không có động từ năng lực; giữ ‘hai chân’ khớp số nhiều ‘pādesu’ (R1-06 ACCEPTED). |
| `sn10.12:1.25` | *Api ca tvaṁ, āvuso, puccha yadā kaṅkhasī”ti (…).* | Tuy vậy, này Hiền giả, hãy hỏi đi như Ông muốn. | Tuy vậy, này Hiền giả, ông cứ hỏi điều gì ông muốn” (…). | Đính chính giải thích dị bản tách chữ: MS SN 10.12 (và SN 10.3:2.10) in tách ‘yadā kaṅkhasī’, nhưng giữ nghĩa ‘điều gì ông muốn’ theo công thức toàn tạng ‘yad ākaṅkhasi’ và song bản MS Snp 1.10:5.2 (‘yadākaṅkhasī’), bảo toàn ký hiệu ‘(…)’ của MS (R1-01 MODIFIED). |
| `sn10.12:2.2` | *Kiṁsu suciṇṇaṁ sukhamāvahāti;* | Đem lại chơn an lạc? | Điều gì khéo thực hành mang lại niềm an lạc? | Lược từ bổ sung 'chơn' không có trong 'sukhamāvahāti', đồng thời sửa lỗi mã hóa ký tự 'Đ' (U+00D0) thành chữ 'Đ' tiếng Việt chuẩn. |
| `sn10.12:3.3` | *Saccaṁ have sādutaraṁ rasānaṁ,* | Chân lý giữa các vị, / Là vị ngọt tối thượng. | Trong các vị, sự thật quả thực ngọt ngào hơn tất cả; | Khôi phục tiểu từ nhấn mạnh ‘have’ (‘quả thực’) để đối xứng trực tiếp với câu hỏi tại 2.3 (R1-07 ACCEPTED). |
| `sn10.12:7.1` | *“Saddahāno arahataṁ,* | Ai tin tưởng Chánh pháp / Của bậc A-la-hán, | “Có lòng tin vào pháp của các bậc A-la-hán, | Bỏ từ chêm ‘Chánh’ không có trong gốc ‘dhammaṁ’, giữ ‘arahataṁ’ làm sở hữu cách số nhiều bổ nghĩa cho ‘dhammaṁ’ và bỏ lặp ‘Pháp’ với 7.2 (R1-02 MODIFIED). |
| `sn10.12:7.2` | *dhammaṁ nibbānapattiyā;* | Pháp ấy khiến đạt được, / Niết-bàn (chơn an lạc), | đưa đến chứng đạt Niết-bàn; | Bỏ chú giải thêm ‘(chơn an lạc)’, bỏ lặp danh từ ‘Pháp’ đồng bộ với 7.1 và hạ chữ thường đầu dòng sau dấu phẩy (R1-08 ACCEPTED). |
| `sn10.12:7.4` | *appamatto vicakkhaṇo.* | Minh nhãn khéo phân biệt, | không phóng dật và sáng suốt. | Hạ chữ thường sau dấu phẩy cuối 7.3 và bỏ cụm ‘Là người’ để khớp chức năng tính từ bổ nghĩa cho chủ ngữ của ‘labhate’ (R1-09 ACCEPTED). |
| `sn10.12:8.2` | *uṭṭhātā vindate dhanaṁ;* | Phấn chấn, thích hoạt động, / Như vậy được tài sản, | siêng năng nỗ lực sẽ kiếm được tài sản; | Hạ chữ thường sau dấu phẩy cuối 8.1 và thay ‘phấn đấu’ bằng ‘nỗ lực’ cho thuần văn phong kinh điển (R1-10 ACCEPTED). |
| `sn10.12:8.6` | *evaṁ pecca na socati.* | (bản tham chiếu lặp thêm 2 câu sau 9.4: 'Đời này qua đời khác, / Sau chết, không sầu khổ.') | như vậy sau khi chết không sầu muộn. | Khôi phục đúng cấu trúc 6 dòng của kệ 8 trong MS ('Asmā lokā paraṁ lokaṁ, evaṁ pecca na socati') và loại bỏ cặp câu bị lặp thừa sau kệ 9 ở bản tham chiếu. |
| `sn10.12:9.1` | *Yassete caturo dhammā,* | Tín nam gia chủ nào, / Tìm cầu bốn pháp này, | Ai có đủ bốn pháp này, | Sửa lỗi dịch sai 'yassete caturo dhammā' thành 'tìm cầu' (nguyên nghĩa là 'người có đủ bốn pháp này') và tránh thu hẹp 'saddhassa gharamesino' thành 'tín nam'. |
| `sn10.12:9.2` | *saddhassa gharamesino;* | Tín nam gia chủ nào, | người gia chủ có lòng tin ấy: | Hạ chữ thường sau dấu phẩy cuối 9.1, thống nhất quy ước toàn bài và tránh thu hẹp ‘gharamesino’ thành ‘tín nam’ (R1-11 ACCEPTED). |
| `sn10.12:9.3` | *Saccaṁ dhammo dhiti cāgo,* | Chơn thực và chế ngự, / Kiên trì và xả thí, | Chân thật, đạo nghĩa, kiên định và thí xả, | Sát nguyên bản MS SN 10.12 ('Saccaṁ dhammo dhiti cāgo') có từ 'dhammo' (đạo nghĩa), khác với dị bản 'damo' (chế ngự/điều phục) mà bản tham chiếu sử dụng. |
| `sn10.12:9.4` | *sa ve pecca na socati.* | Vị ấy sau khi chết, / Không còn phải sầu khổ. | người ấy sau khi chết chắc chắn không sầu muộn. | Hạ chữ thường sau dấu phẩy cuối 9.3, thống nhất toàn bài (R1-12 ACCEPTED). |
| `sn10.12:10.2` | *puthū samaṇabrāhmaṇe;* | Sa-môn, Bà-la-môn, | rất nhiều các Sa-môn và Bà-la-môn; | Hạ chữ thường sau dấu phẩy cuối 10.1, thống nhất toàn bài (R1-13 ACCEPTED). |
| `sn10.12:10.3` | *Yadi saccā dhammā cāgā,* | Tốt hơn bốn pháp này: / Chơn thực và chế ngự, | Xem hơn cả chân thật, đạo nghĩa, thí xả, | MS SN 10.12 đọc 'Yadi saccā dhammā cāgā, khantyā bhiyyodha vijjatī' ('dhammā', khác với 'damā' trong Snp 1.10:14.3 và bản Minh Châu), đồng thời khôi phục ý 'idha' (ở đời này) và bỏ từ chêm 'bốn pháp này'. |
| `sn10.12:11.2` | *puthū samaṇabrāhmaṇe;* | Sa-môn, Bà-la-môn, | rất nhiều các Sa-môn và Bà-la-môn; | Hạ chữ thường sau dấu phẩy cuối 11.1, đồng bộ với 10.2 (R1-15 ACCEPTED). |
| `sn10.12:11.4` | *yo attho samparāyiko.* | Nguyên nhân của đời sau. | điều lợi ích cho đời sau? | Hiệu đính nghĩa ‘attho’ (lợi ích, không phải ‘nguyên nhân’) và đổi dấu chấm thành dấu hỏi khớp câu hỏi tu từ ‘Kathaṁ nu dāni puccheyyaṁ’ (R1-03 ACCEPTED). |
| `sn10.12:12.3` | *Yohaṁ ajja pajānāmi,* | Nay ta được biết rõ, | Khi hôm nay con đã thấu rõ, | Khôi phục liên từ phụ thuộc ‘Khi’ (‘yo’ trong ‘Yohaṁ ajja pajānāmi’), song đối 100% với 11.3 và khớp tm_matches (R1-16 ACCEPTED). |
| `sn10.12:13.2` | *Gāmā gāmaṁ purā puraṁ;* | Làng này qua làng khác, / Thành này qua thành khác, | từ làng này sang làng khác, từ thành này sang thành khác; | Hạ chữ thường sau dấu phẩy cuối 13.1 để thống nhất quy ước toàn bài (R1-17 ACCEPTED). |
| `sn10.12:13.4` | *Dhammassa ca sudhammatan”ti.* | Cùng đảnh lễ Chánh pháp, / Các vị chứng Pháp tánh. | và đảnh lễ sự vi diệu của Chánh pháp.” | Loại bỏ vế chêm ‘Các vị chứng Pháp tánh’ không có trong Pāli và hạ chữ thường đầu dòng sau dấu phẩy cuối 13.3 (R1-18 ACCEPTED). |
| `sn10.12:14.4` | *Dve sukkā cīraāḷavīti dvādasa.* | (bản tham chiếu lược bỏ toàn bộ dòng kết phẩm, kệ uddāna và câu kết tương ưng) | hai kinh Sukkā, cùng Cīrā và Āḷavī là mười hai. | Khôi phục trọn kệ uddāna 12 kinh từ MS và thêm ‘cùng’ để tách bạch rõ phép đếm 8 + 2 Sukkā + Cīrā + Āḷavī (R1-19 ACCEPTED). |

### SN 11.1 — Kinh Suvīra (*Suvīrasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.1:0.3` | *Suvīrasutta* | 11.1. Suvìra | Kinh Suvīra | Khôi phục dấu trường âm ī chuẩn Mahāsaṅgīti (Suvīra thay vì dấu huyền Suvìra bị lệch dấu trong bản số hóa cũ). |
| `sn11.1:2.1` | *“Bhūtapubbaṁ, bhikkhave, asurā deve abhiyaṁsu.* | các Asùra (A-tu-la) tấn công Thiên chủ | “Thuở xưa, này các Tỷ-kheo, các A-tu-la tiến đánh chư Thiên. | Pāli deve là đối cách số nhiều (chư Thiên), không phải số ít Thiên chủ; câu sau trong bản cũ cũng dịch là chư Thiên. |
| `sn11.1:2.2` | *Atha kho, bhikkhave, sakko devānamindo suvīraṁ devaputtaṁ āmantesi:* | Thiên chủ Sakka | Rồi, này các Tỷ-kheo, Thiên chủ Đế-thích gọi Thiên tử Suvīra: | Thống nhất 'Thiên chủ Đế-thích' theo Hiến pháp v1.1.0-LOCKED và bổ sung dấu phẩy sau 'Rồi' trước hô ngữ ở T2 (áp dụng tương tự sn11.1:2.14, sn11.2:2.2, 2.10, sn11.3:2.2). |
| `sn11.1:3.1` | *‘Anuṭṭhahaṁ avāyāmaṁ,* | Không nỗ lực, tinh cần, | ‘Không nỗ lực, không gắng sức, | Nguyên bản anuṭṭhahaṁ avāyāmaṁ có phủ định kép; làm rõ chữ không ở vế sau để tránh hiểu nhầm thành nỗ lực thì không mà lại tinh cần. |
| `sn11.1:4.4` | *taṁ me sakka varaṁ disā’ti.* | Hướng tối thượng là gì? (Này Sakka). | thưa Đế-thích, xin ban cho con ân huệ ấy.’ | Sửa lỗi hiểu nhầm 'varaṁ disā' (ban cho ân huệ) và chỉnh xưng hô 'thưa Đế-thích ... con' ở T2 cho hài hòa với sn11.1:2.5 (áp dụng cả sn11.1:6.4, sn11.2:4.4, 6.4). |
| `sn11.1:8.1` | *So hi nāma, bhikkhave, sakko devānamindo sakaṁ puññaphalaṁ upajīvamāno devānaṁ tāvatiṁsānaṁ ...* | chư Thiên ở Tam thập tam thiên | Này các Tỷ-kheo, đến như chính Thiên chủ Đế-thích ấy, đang sống nhờ quả phước của mình, cai trị với vương quyền tối thượng... | Thống nhất tên gọi Tāvatiṁsa là cõi Đao Lợi theo Hiến pháp v1.1.0-LOCKED (áp dụng cả sn11.2:8.1 và sn11.3:2.2). |
| `sn11.1:8.2` | *Idha kho taṁ, bhikkhave, sobhetha, yaṁ tumhe evaṁ svākkhāte dhammavinaye pabbajitā samānā uṭ...* | các Ông làm cho sáng chói, vị ấy khi các Ông xuất gia trong pháp luật khéo thuyết như vậy | Ở đây, này các Tỷ-kheo, điều ấy mới thật làm rạng rỡ cho các ông, chính khi các ông, những vị đã xuất gia trong Pháp và Lu... | Sửa 'taṁ' trỏ về hành động chứ không phải Đế-thích, và T2 bỏ chữ 'biết' tự thêm trước chuỗi động từ khả năng (áp dụng cả sn11.2:8.2). |

### SN 11.2 — Kinh Susīma (*Susīmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.2:0.3` | *Susīmasutta* | 11.2. Susìma | Kinh Susīma | Khôi phục trường âm ī chuẩn Mahāsaṅgīti (Susīma thay vì Susìma). |
| `sn11.2:1.1` | *Sāvatthiyaṁ.* | Trú ở Sāvatthi, tại Jetavana. | Tại Xá-vệ. | Nguyên bản Mahāsaṅgīti chỉ ghi ngắn gọn Sāvatthiyaṁ.; bỏ phần bổ sung tại Jetavana không có trong bản gốc (tương tự sn11.3:1.1). |
| `sn11.2:7.5` | *Mañca tattheva pāpayā’ti.* | Giúp ta đạt quả ấy. | và đưa cả ta đến nơi ấy.’ | Bản cũ dịch lệch giữa pháp ấy (sn11.1:7.5) và quả ấy (sn11.2:7.5) dù Pāli đồng nhất Mañca tattheva pāpayā’ti; thống nhất dịch sát nghĩa. |

### SN 11.3 — Kinh Đầu Ngọn Cờ (*Dhajaggasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.3:0.3` | *Dhajaggasutta* | 11.3. Dhajaggam: đầu lá cờ (bản cũ dùng ký tự Đ ngoại lai mã U+00D0) | Kinh Đầu Ngọn Cờ (Dhajagga) | Sửa ký tự Đ mã U+00D0 thành Đ chuẩn tiếng Việt, giữ tên gọi chuẩn Dhajagga (không dư đuôi biến cách -m) và thống nhất cụm đầu ngọn cờ. |
| `sn11.3:2.1` | *“Bhūtapubbaṁ, bhikkhave, devāsurasaṅgāmo samupabyūḷho ahosi.* | một cuộc chiến dữ dội khởi lên giữa chư Thiên và các Asùra. | “Thuở xưa, này các Tỷ-kheo, cuộc chiến giữa chư Thiên và các A-tu-la đã được dàn bày. | Bỏ chữ 'dữ dội' không có trong Pāli và T2 khử lặp từ 'trận' ('cuộc chiến ... đã được dàn bày' cho 'samupabyūḷho'). |
| `sn11.3:3.1` | *‘Sace, mārisā, devānaṁ saṅgāmagatānaṁ uppajjeyya bhayaṁ vā chambhitattaṁ vā lomahaṁso vā, ma...* | sợ hãi, hoảng hốt hay lông tóc dựng ngược | ‘Này các thân hữu, nếu chư Thiên ra trận có khởi lên nỗi sợ hãi, hay sự kinh hoàng tê cứng, hay lông tóc dựng ngược, thì t... | Dịch 'chambhitattaṁ' theo NCPED thành 'sự kinh hoàng tê cứng' và T2 chuyển trọng tâm nhấn mạnh 'mameva' sang 'của chính ta' (khớp sn11.3:9.2). |
| `sn11.3:9.2` | *‘sace tumhākaṁ, bhikkhave, araññagatānaṁ vā rukkhamūlagatānaṁ vā suññāgāragatānaṁ vā uppajje...* | hãy niệm nhớ đến Ta | ‘Này các Tỷ-kheo, nếu khi các ông đi đến khu rừng, hay đến gốc cây, hay đến căn nhà trống, mà có khởi lên nỗi sợ hãi, hay ... | Dùng thuật ngữ khóa tùy niệm cho anussareyyātha (gốc anussati), phân biệt rạch ròi với manasikāra (tác ý) theo Hiến pháp v1.1.0-LOCKED. |
| `sn11.3:9.3` | *“itipi so bhagavā arahaṁ sammāsambuddho vijjācaraṇasampanno sugato lokavidū anuttaro purisad...* | Ngài là Thế Tôn, Ứng Cúng, Chánh Biến Tri, Minh Hạnh Túc, Thiện Thệ, Thế Gian Giải, Vô Thượng Sĩ, Điều Ngự Trượng Phu, Thiên Nhơn Sư, Phật, Thế Tôn | “Thật vậy, vị Thế Tôn ấy là bậc A-la-hán, Chánh Đẳng Giác, Minh Hạnh Túc, Thiện Thệ, Thế Gian Giải, Vô Thượng Điều Ngự Trư... | Khôi phục từ itipi (Thật vậy); chuẩn hóa A-la-hán, Chánh Đẳng Giác theo Hiến pháp; sửa cách tách sai anuttaro purisadammasārathi thành hai danh hiệu riêng (nguyên bản là một cụm duy nhất); bỏ phương ngữ Nhơn và ký tự Đ mã U+00D0. |
| `sn11.3:10.2` | *“svākkhāto bhagavatā dhammo sandiṭṭhiko akāliko ehipassiko opaneyyiko paccattaṁ veditabbo vi...* | Đây là Pháp do Thế Tôn khéo thuyết (bản cũ dùng ký tự Đ mã U+00D0) | “Pháp do Thế Tôn khéo thuyết, thiết thực hiện tại, có quả tức thời, đến để mà thấy, có khả năng hướng thượng, để người trí... | Bỏ chữ Đây là không có trong Pāli và làm sạch mã ký tự Đ chuẩn tiếng Việt. |
| `sn11.3:11.2` | *“suppaṭipanno bhagavato sāvakasaṅgho ujuppaṭipanno bhagavato sāvakasaṅgho ñāyappaṭipanno bha...* | bốn đôi, tám chúng ... đáng được hiến dâng ... đáng được chấp tay | “Chúng Tăng đệ tử của Thế Tôn thực hành tốt đẹp, chúng Tăng đệ tử của Thế Tôn thực hành ngay thẳng, chúng Tăng đệ tử của T... | Sửa chính tả 'chắp tay', 'purisapuggalā' = 'vị', 'pāhuneyyo' = 'nghênh đón tiếp đãi', và T2 sửa 'dakkhiṇeyyo' từ 'bố thí' sang 'xứng đáng thọ nhận tín thí'. |
| `sn11.3:14.2` | *lokajeṭṭhaṁ narāsabhaṁ;* | Tối thượng chủ ở đời, / Và cũng là Ngưu vương, / Trong thế giới loài Người, | bậc Tối Thượng ở đời, bậc Lãnh Đạo loài người, | Theo NCPED, narāsabha là ẩn dụ chỉ bậc lãnh đạo giữa loài người (a leader of men); chuyển dịch thoát nghĩa đen Ngưu vương cho tự nhiên và trang trọng. |
| `sn11.3:16.4` | *Lomahaṁso na hessatī”ti.* | Không bao giờ khởi lên. | hay lông tóc dựng ngược sẽ không còn nữa.” | Dịch sát động từ phủ định thì tương lai na hessati (sẽ không có/không còn nữa) thay vì diễn dịch thành không bao giờ khởi lên. |

### SN 11.4 — Kinh Vepacitti (Khâm Nhẫn) (*Vepacittisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.4:1.2` | *“Bhūtapubbaṁ, bhikkhave, devāsurasaṅgāmo samupabyūḷho ahosi.* | cuộc chiến xảy ra giữa chư Thiên và các Asura, rất là khốc liệt. | “Thuở xưa, này các Tỷ-kheo, cuộc chiến giữa chư Thiên và các A-tu-la đã được dàn bày. | Kế thừa TM khớp nguyên văn Pāli `devāsurasaṅgāmo samupabyūḷho ahosi`; loại bỏ cụm thêm “rất là khốc liệt” không có trong bản Pāli và thống nhất “A-tu-la” thay vì xen kẽ “Asura”. |
| `sn11.4:1.4` | *‘sace, mārisā, devānaṁ asurasaṅgāme samupabyūḷhe asurā jineyyuṁ devā parājineyyuṁ, yena naṁ ...* | (không trích riêng trong diff_notes; T1: năm mối trói ở hai tay, hai chân và cổ làm mối thứ năm) | ‘Này các thân hữu, nếu trong cuộc chiến giữa chư Thiên và các A-tu-la đã được dàn bày, các A-tu-la thắng và chư Thiên bại,... | T2 loại bỏ diễn giải Chú giải không ngoặc “ở hai tay, hai chân và” khỏi kaṇṭhapañcamehi bandhanehi và bỏ “này” thừa (áp dụng đồng bộ ở sn11.4:1.6, 1.8, 1.9). |
| `sn11.4:1.5` | *Sakkopi kho, bhikkhave, devānamindo deve tāvatiṁse āmantesi:* | Còn Thiên chủ Sakka gọi chư Thiên ở Tam thập tam thiên: | Thiên chủ Đế-thích cũng vậy, này các Tỷ-kheo, gọi chư Thiên cõi Đao Lợi: | Tuân thủ Hiến pháp v1.1.0-LOCKED: `Sakka` dịch “Thiên chủ Đế-thích”, `Tāvatiṁsa` dịch “cõi Đao Lợi” xuyên suốt SN 11.4–11.5. |
| `sn11.4:1.6` | *‘sace, mārisā, devānaṁ asurasaṅgāme samupabyūḷhe devā jineyyuṁ asurā parājineyyuṁ, yena naṁ ...* | trong giảng đường Sudhamma (Thiện Pháp) | ‘Này các thân hữu, nếu trong cuộc chiến giữa chư Thiên và các A-tu-la đã được dàn bày, chư Thiên thắng và các A-tu-la bại,... | T2 giữ “hội đường Sudhamma” không ngoặc chú thích, bỏ diễn giải Chú giải không ngoặc cho kaṇṭhapañcamehi bandhanehi, lược “này” thừa và chuyển “ấy” sát sau tên “Vepacitti”. |
| `sn11.4:2.1` | *‘Bhayā nu maghavā sakka,* | Này Thiên chủ Sakka, / ... / Từ Vepacitti? | ‘Do sợ hãi chăng, này Maghavā, Đế-thích, | Bổ sung danh hiệu `Maghavā` bị lược trong bản Minh Châu và khôi phục nghĩa `sammukhā` (“trực diện trước mặt”) ở câu 2.4. |
| `sn11.4:2.4` | *sammukhā vepacittino’ti.* | Này Thiên chủ Sakka, / ... / Từ Vepacitti? | ngay trước mặt Vepacitti?’ | T2 rút gọn “trực diện trước mặt” (T1) thành “ngay trước mặt” cho sát nghĩa sammukhā và tự nhiên hơn. |
| `sn11.4:6.2` | *vajjaṁ passāmi vāsava;* | Hỡi này Vàsana, | ta thấy có lỗi lầm, này Vāsava: | Sửa lỗi đánh máy/số hóa `Vàsana` trong bản Minh Châu về đúng danh hiệu `Vāsava` của Thiên chủ Đế-thích. |
| `sn11.4:7.3` | *Sadatthaparamā atthā,* | Trong tư lợi tối thượng, | Trong các mục đích, lợi ích tự thân là tối thượng; | Tránh từ “tư lợi” dễ bị hiểu lệch theo nghĩa vị kỷ hiện đại; `sadattha` mang nghĩa lợi ích chân chánh của chính mình. |
| `sn11.4:8.3` | *Tamāhu paramaṁ khantiṁ,* | (không trích riêng trong diff_notes; T1: ta gọi đó là sự kham nhẫn tối thượng;) | người ta gọi đó là sự kham nhẫn tối thượng; | T2 hiệu đính ngôi động từ āhu (tamāhu) sang ngôi ba số nhiều “người ta gọi”, nhất quán với sn11.4:9.1 (áp dụng đồng bộ sn11.5:9.3). |
| `sn11.4:8.4` | *niccaṁ khamati dubbalo.* | Thường nhẫn kẻ yếu hèn. | bởi kẻ yếu vốn luôn phải cam chịu. | Hiệu đính cú pháp chủ cách Pāli `dubbalo` (chủ thể, không phải tân ngữ): kẻ yếu vốn luôn phải cam chịu; ở SN 11.5:9.4 bản Minh Châu còn ngắt dấu chấm sai khiến câu này dính sang bài kệ kế tiếp. |
| `sn11.4:9.1` | *Abalaṁ taṁ balaṁ āhu,* | Sức mạnh của kẻ ngu, / Được xem là sức mạnh, / Thời sức mạnh kẻ mạnh, / Lại được gọi yếu hèn. | Người ta bảo sức mạnh ấy chẳng phải là sức mạnh, | T2 bỏ sắc thái “hèn” khỏi abalaṁ và hoàn thiện đối xứng yassa (“với kẻ ...”) với balassa (“nhưng với người mạnh ...”) ở 9.3 (áp dụng đồng bộ sn11.5:10.1–10.2). |
| `sn11.4:9.4` | *paṭivattā na vijjati.* | Không nói lời phản ứng. | chẳng có ai phản bác được. | Sửa sai ngữ nghĩa `paṭivattā na vijjati` (“không tồn tại người phản bác/chống lại”), không phải “không nói lời phản ứng”. |
| `sn11.4:10.2` | *yo kuddhaṁ paṭikujjhati;* | (không trích riêng trong diff_notes; T1: ai nổi giận lại với người đang giận;) | ai nổi giận lại với người đang giận. | T2 đổi dấu “;” sang dấu chấm “.” để nhất quán với chữ viết hoa “Người” ở sn11.4:10.3 (áp dụng đồng bộ sn11.5:11.2). |
| `sn11.4:10.4` | *saṅgāmaṁ jeti dujjayaṁ.* | Được chiến thắng hai lần. | thắng được trận chiến khó thắng. | Kế thừa TM chuẩn xác: `dujjayaṁ` nghĩa là “khó thắng”, không phải “hai lần”; đồng thời làm sạch lỗi mã ký tự U+00D0. |
| `sn11.4:13.2` | *Idha kho taṁ, bhikkhave, sobhetha yaṁ tumhe evaṁ svākkhāte dhammavinaye pabbajitā samānā kha...* | các Ông hãy làm chói sáng pháp luật này bằng cách trong khi xuất gia trong pháp và luật khéo giảng này, hãy thật hành kham nhẫn và nhu hòa. | Ở đây, này các Tỷ-kheo, điều ấy mới thật làm rạng rỡ cho các ông, chính khi các ông, những vị đã xuất gia trong Pháp và Lu... | T2 chỉnh “trở nên” thành “được” để giữ trọn nghĩa trạng thái của thể khả năng bhaveyyātha. |

### SN 11.5 — Kinh Thắng Lợi Nhờ Khéo Nói (*Subhāsitajayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.5:0.3` | *Subhāsitajayasutta* | 11.5. Thắng Lợi Nhờ Thiện Ngữ | Kinh Thắng Lợi Nhờ Khéo Nói | Thống nhất thuật ngữ “khéo nói” cho `subhāsita` xuyên suốt tiêu đề và nội dung kinh. |
| `sn11.5:1.4` | *‘hotu, devānaminda, subhāsitena jayo’ti.* | ai khéo nói, người ấy thắng. | ‘Này Thiên chủ, thắng lợi hãy nhờ lời khéo nói.’ | T2 rút gọn lối bị động “hãy để thắng lợi đạt được” (T1) thành “thắng lợi hãy nhờ lời khéo nói.”, giữ nguyên jayo và đồng bộ với 1.5, 14.7, 14.8. |
| `sn11.5:1.6` | *Atha kho, bhikkhave, devā ca asurā ca pārisajje ṭhapesuṁ:* | sắp các hội chúng và nói: | Rồi, này các Tỷ-kheo, chư Thiên và các A-tu-la cử ra các vị trong hội đồng phân xử: | Làm rõ nghĩa `pārisajje ṭhapesuṁ` (lập/cử các thành viên hội đồng đóng vai trò giám định lời khéo nói và không khéo nói). |
| `sn11.5:5.4` | *Evaṁ vutte, bhikkhave, vepacitti asurindo imaṁ gāthaṁ abhāsi:* | (bị lược toàn bộ câu chuyển tiếp) | Khi được nói như vậy, này các Tỷ-kheo, Vepacitti, chúa các A-tu-la, nói lên bài kệ này: | Khôi phục câu chuyển tiếp `Evaṁ vutte, bhikkhave, vepacitti asurindo imaṁ gāthaṁ abhāsi:` bị khuyết trong bản Minh Châu. |
| `sn11.5:7.4` | *Evaṁ vutte, bhikkhave, sakko devānamindo imā gāthāyo abhāsi:* | nói lên bài kệ này: | Khi được nói như vậy, này các Tỷ-kheo, Thiên chủ Đế-thích nói lên những bài kệ này: | Khôi phục số nhiều `imā gāthāyo` (cùng `gāthāsu` ở 14.1) tương ứng chuỗi 6 bài kệ từ 8.1 đến 13.4. |
| `sn11.5:9.3` | *Tamāhu paramaṁ khantiṁ,* | (không trích riêng trong diff_notes; song hành với sn11.4:8.3) | người ta gọi đó là sự kham nhẫn tối thượng; | T2 hiệu đính ngôi động từ āhu (tamāhu) sang ngôi ba số nhiều “người ta gọi” đồng bộ với sn11.4:8.3 và sn11.5:10.1. |
| `sn11.5:14.7` | *Sakkassa devānamindassa subhāsitena jayo’ti.* | (gộp chung vào câu phán quyết 14.6) | Thắng lợi nhờ lời khéo nói thuộc về Thiên chủ Đế-thích!’ | Tách đúng khóa Bilara 1–1 cho câu tuyên bố kết quả của hội đồng phân xử. |

### SN 11.6 — Kinh Tổ Chim (*Kulāvakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.6:2.1` | *‘Kulāvakā mātali simbalismiṁ,* | Giữa các cây bông gòn. | ‘Này Mātali, những tổ chim nơi cây bông gòn Simbali, | Bảo toàn tên riêng `Simbali` và ở T2 bỏ chữ `rừng` tự thêm không có `vana` trong nguyên bản MS `simbalismiṁ`. |
| `sn11.6:2.3` | *Kāmaṁ cajāma asuresu pāṇaṁ,* | Thà trao mạng sống ta, | chúng ta thà bỏ mạng sống dưới tay các A-tu-la, | Hiệu đính ngôi 1 số nhiều `cajāma` ('chúng ta') và ở T2 chỉnh sở cách `asuresu pāṇaṁ` thành `dưới tay các A-tu-la,`. |
| `sn11.6:3.1` | *‘Evaṁ, bhaddantavā’ti kho, bhikkhave, mātali saṅgāhako sakkassa devānamindassa paṭissutvā sa...* | liền quay cỗ xe ... trở lui | ‘Vâng, thưa Ngài,’ này các Tỷ-kheo, người đánh xe Mātali vâng đáp Thiên chủ Đế-thích, liền quay cỗ xe thắng 1.000 tuấn mã ... | T2 khắc phục lỗi HIGH của T1 (`quay trở lại cỗ xe`), khôi phục ngoại động từ sai khiến `paccudāvattesi` và chuẩn hóa `‘Vâng, thưa Ngài,’` theo `sn11_b01`. |
| `sn11.6:3.3` | *‘paccudāvatto kho dāni sakkassa devānamindassa sahassayutto ājaññaratho.* | “Nay cỗ xe có ngàn con tuấn mã kéo của Thiên chủ Sakka đã trở lui. | ‘Nay cỗ xe thắng 1.000 tuấn mã của Thiên chủ Đế-thích đã quay trở lại rồi. | Bảo toàn trọn vẹn cụm `sahassayutto ājaññaratho` (“1.000 tuấn mã”) có trong MS Pāli (bản EN Sujato lược chi tiết `1.000 tuấn mã` ở câu này); thống nhất danh xưng `Thiên chủ Đế-thích` theo Hiến pháp v1.1.0-LOCKED. |
| `sn11.6:3.4` | *Dutiyampi kho devā asurehi saṅgāmessantī’ti bhītā asurapurameva pāvisiṁsu.* | Lần thứ hai, chư Thiên sẽ tiến đánh các A-tu-la”. | Hẳn chư Thiên lại sắp giao chiến với các A-tu-la lần thứ hai!’ Hoảng sợ, họ liền rút thẳng vào thành trì của loài A-tu-la. | Giữ đúng chủ thể trong MS Pāli `devā asurehi saṅgāmessanti` (chư Thiên giao chiến với các A-tu-la; bản EN Sujato đảo ngược chủ thể thành “titans will have to fight the gods”). |
| `sn11.6:3.5` | *Iti kho, bhikkhave, sakkassa devānamindassa dhammena jayo ahosī”ti.* | chiến thắng của Sakka là nhờ theo Chánh pháp | Như vậy, này các Tỷ-kheo, chiến thắng của Thiên chủ Đế-thích đã thành tựu nhờ đúng pháp.” | Thống nhất `Thiên chủ Đế-thích` theo Hiến pháp v1.1.0-LOCKED và ở T2 sửa `nhờ theo Chánh pháp` thành `nhờ đúng pháp.` sát `dhammena`. |

### SN 11.7 — Kinh Không Gian Trá (*Nadubbhiyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.7:1.3` | *‘yopi me assa supaccatthiko tassapāhaṁ na dubbheyyan’ti.* | “Dầu ai là kẻ thù của ta. Đối với họ, ta không có gian trá”. | ‘Dẫu ai là kẻ đại thù của ta, ta cũng sẽ không phản bội kẻ ấy.’ | Khử mã `Đ` (U+00D0); T2 thay `kẻ thù thâm sâu` bằng `kẻ đại thù`, giữ cấu trúc tương quan `yopi ... tassa` (`Dẫu ai ... kẻ ấy`) và thể ước vọng `sẽ không phản bội`. |
| `sn11.7:2.1` | *‘Yadeva te, mārisa, pubbe cittaṁ, tadeva tvaṁ mā pajahāsī’ti.* | Này Hiền giả | ‘Thưa ngài, tâm niệm nào ngài có lúc trước, xin ngài chớ từ bỏ tâm niệm ấy.’ | T2 sửa `Này thân hữu` (T1) sang `Thưa ngài` sát hô ngữ `mārisa` trong ngữ cảnh tù binh và bỏ chữ `vừa` tự thêm so với `pubbe`. |
| `sn11.7:3.1` | *‘Sapassu ca me, vepacitti, adubbhāyā’ti.* | “—Này Vepacitti, Ông có thể thề: ‘Ta không bao giờ gian trá’”. | ‘Vậy này Vepacitti, hãy thề với ta rằng ngươi sẽ không phản bội ta.’ | Hiệu đính lỗi lệch ngôi nghiêm trọng: `Sapassu ca me, vepacitti, adubbhāyā’ti` có đại từ tặng cách `me` (thề với ta rằng sẽ không phản bội ta), bản cũ lược mất `me` và biến thành lời tự thề ngôi thứ nhất. |

### SN 11.8 — Kinh Vua A-tu-la Verocana (*Verocanaasurindasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.8:1.1` | *Sāvatthiyaṁ jetavane.* | Nhân duyên ở Sàtthi. | Tại Xá-vệ, ở Kỳ Viên. | Phục hồi lỗi chính tả số hóa (`Sàtthi`) và bổ sung địa danh `jetavane` (“ở Kỳ Viên”) bị rớt trong bản HT. Minh Châu. |
| `sn11.8:4.2` | *tattha tattha yathārahaṁ;* | Tùy nơi chốn thích nghi; | tùy từng nơi cho thích hợp; | T2 sửa từ vựng sai nghĩa `thích nghi` thành `thích hợp` đúng `yathārahaṁ` (đồng bộ cả `sn11.8:5.2`). |
| `sn11.8:4.3` | *Saṁyogaparamā tveva,* | Món ăn khéo chế biến, / Làm thỏa mãn mọi loài, | nhưng sự gắn kết quả thật là tối thượng, | Hiệu đính dị nghĩa lớn của bản cũ và ở T2 tinh chỉnh `sự kết hợp` / `sự hưởng thụ` thành `sự gắn kết` / `sự chung hưởng` (đồng bộ cả `sn11.8:5.3–5.4`). |

### SN 11.9 — Kinh Các Đạo Sĩ Ở Rừng (*Araññāyatanaisisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.9:1.4` | *Atha kho, bhikkhave, vepacitti asurindo paṭaliyo upāhanā ārohitvā khaggaṁ olaggetvā chattena...* | miệt thị và phạm thượng các vị ẩn sĩ trì giới, tánh hiền thiện ấy. | Rồi, này các Tỷ-kheo, Vepacitti, vua các A-tu-la, mang đôi dép nhiều lớp, đeo gươm, có lọng che trên đầu, bước vào am thất... | T2 thay cách dịch quá lịch sự ở T1 (`giữ khoảng cách`) bằng `xem thường, để các vị đạo sĩ có giới hạnh, có thiện pháp ấy sang một bên mà đi vượt qua.` đúng DPD/PED/Spk `apabyāmato karitvā`. |
| `sn11.9:1.5` | *Atha kho, bhikkhave, sakko devānamindo paṭaliyo upāhanā orohitvā khaggaṁ aññesaṁ datvā chatt...* | đi vào am thất bằng cửa phụ, đứng phía sau các ẩn sĩ trì giới, tánh hiền thiện ấy, chấp tay vái chào. | Còn, này các Tỷ-kheo, Thiên chủ Đế-thích tháo đôi dép nhiều lớp, trao gươm cho người khác, hạ lọng xuống, bước vào am thất... | Hiệu đính `dvāreneva` (T2 bỏ `ấy` -> `ngay qua lối cửa`) và `anuvātaṁ` (T2 rõ nghĩa -> `đứng ở cuối chiều gió`). |
| `sn11.9:2.3` | *Ito paṭikkamma sahassanetta,* | Từ đó thổi đến người. / Ôi vị có ngàn mắt, | hãy lùi ra khỏi chỗ này, hỡi vị ngàn mắt, | Hiệu đính động từ `Ito paṭikkamma` là mệnh lệnh “hãy lùi ra khỏi chỗ này” (bản cũ dịch nhầm thành gió “từ đó thổi đến người”); bảo toàn chuẩn xác danh hiệu `sahassanetta` = “ngàn mắt”. |
| `sn11.9:2.4` | *Gandho isīnaṁ asuci devarājā’ti.* | Mùi hương các ẩn sĩ, / Bất tịnh, này Thiên vương. | mùi của các đạo sĩ vốn bất tịnh, này Thiên vương.’ | T2 thống nhất `gandho` = `mùi` (bỏ `hương` mâu thuẫn với `bất tịnh`) trên cả 4 dòng `2.1, 2.4, 3.1, 3.4` và ở `3.5` sửa `nơi đây` thành `bởi đối với điều ấy,` (`hi + ettha`). |

### SN 11.10 — Kinh Các Đạo Sĩ Bên Bờ Biển (*Samuddakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.10:1.8` | *Atha kho, bhikkhave, te isayo sīlavanto kalyāṇadhammā—seyyathāpi nāma balavā puriso samiñjit...* | biến mất trong các chòi lá trên bờ biển và hiện ra trước mặt A—tu-la vương Sambara. | Rồi, này các Tỷ-kheo, các vị đạo sĩ có giới hạnh, có thiện pháp ấy—như một lực sĩ duỗi cánh tay đang co lại hay co cánh ta... | Khử lỗi OCR `A—tu-la` của bản cũ, bảo toàn cặp dấu gạch ngang phân cách ví dụ nguyên bản MS Pāli và giữ dấu phụ `Sambara`. |
| `sn11.10:2.4` | *bhayassa abhayassa vā’ti.* | Hãy làm như Ngài muốn, / Hãy thí cho chúng tôi, / Những người đang sợ hãi, / Được khỏi phải sợ hãi. | dù là sợ hãi hay vô úy.’ | Phục hồi đủ hai vế `bhayassa abhayassa vā` (“dù là sợ hãi hay vô úy”) gắn với `kāmaṅkaro hi te dātuṁ` (2.3: ông có thể tùy ý ban cho). |
| `sn11.10:3.2` | *duṭṭhānaṁ sakkasevinaṁ;* | Đã phục vụ Sakka, / Vị trí không tốt lành, | những kẻ ác ý theo hầu Đế-thích! | Hiệu đính cụm `duṭṭhānaṁ sakkasevinaṁ` (bản cũ dịch mờ nghĩa “Vị trí không tốt lành” và còn mã `Đ` U+00D0). |
| `sn11.10:4.4` | *akkhayaṁ hotu te bhayaṁ.* | Trọn đời, Ông sợ hãi! | cầu cho nỗi sợ hãi của ông không bao giờ dứt. | Dịch sát từ `akkhayaṁ` (không suy giảm, vô tận, không bao giờ dứt), tránh thu hẹp nghĩa thành “trọn đời”. |
| `sn11.10:6.2` | *Atha kho, bhikkhave, sambaro asurindo tehi isīhi sīlavantehi kalyāṇadhammehi abhisapito ratt...* | trong đêm ấy ba lần kinh hãi | Và, này các Tỷ-kheo, Sambara, vua các A-tu-la, bị các vị đạo sĩ có giới hạnh, có thiện pháp ấy nguyền rủa, ban đêm đã giật... | T2 bỏ chỉ từ `ấy` không có trong `rattiyā sudaṁ tikkhattuṁ ubbijji` -> `ban đêm đã giật mình hoảng hốt ba lần.”` (và bổ sung kệ tóm tắt `6.3–7.7` viết hoa đồng bộ `Đạo Sĩ Ở Rừng`, `Đạo Sĩ Bên Bờ Biển`). |
| `sn11.10:6.3` | *Paṭhamo vaggo.* | (Lược bỏ toàn bộ dòng kết phẩm và kệ tóm tắt uddāna từ 6.3 đến 7.7) | Phẩm Thứ Nhất. | Phục hồi trọn vẹn kết phẩm `Paṭhamo vaggo` và toàn bộ kệ tóm tắt `Tassuddānaṁ` (sn11.10:6.3–7.7) gồm đủ 10 kinh: Suvīra, Susīma, Đầu Ngọn Cờ (Dhajagga), Vepacitti, Khéo Nói/Chiến Thắng (Subhāsitajaya), Tổ Chim (Kulāvaka), Không Phản Bội (Nadubbhiya), Verocana, Các Đạo Sĩ Ở Rừng và Các Đạo Sĩ Bên Bờ Biển. |

### SN 11.11 — Kinh Bảy Giới Nguyện (*Vatapadasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.11:1.2` | *“Sakkassa, bhikkhave, devānamindassa pubbe manussabhūtassa satta vatapadāni samattāni samādi...* | chấp trì và thật hành bảy cấm giới túc | “Này các Tỷ-kheo, thuở trước, khi Thiên chủ Đế-thích còn làm người, vị ấy đã thọ trì trọn vẹn bảy giới nguyện; nhờ việc th... | Khôi phục 'samattāni' (trọn vẹn), giữ số lượng 'bảy giới nguyện' và ở T2 bỏ chữ 'bảy' thừa ở mệnh đề 'yesaṁ samādinnattā' (áp dụng tương tự sn11.12:8.1, sn11.13:13.1). |
| `sn11.11:1.8` | *yāvajīvaṁ vigatamalamaccherena cetasā agāraṁ ajjhāvaseyyaṁ muttacāgo payatapāṇi vossaggarato...* | với tay sạch sẽ | cho đến trọn đời, nguyện tôi sống tại gia với tâm lìa sạch cấu uế xan tham, rộng lòng thí xả, bàn tay thanh tịnh rộng mở, ... | T2 thay cụm gượng T1 ('bàn tay sạch mở sẵn sàng bố thí') cho 'payatapāṇi' bằng 'bàn tay thanh tịnh rộng mở', tránh lặp 'bố thí' trước 'dānasaṁvibhāgarato' và đồng bộ iti100:2.1 (áp dụng cả sn11.12:8.7, sn11.13:13.7). |
| `sn11.11:3.4` | *āhu sappuriso itī”ti.* | Gọi là bậc Chơn nhơn. | thật gọi là bậc chân nhân.” | Chuẩn hóa chính tả toàn dân ‘chân nhân’ thay cho phương ngữ ‘Chơn nhơn’, đồng thời giữ đúng chủ ngữ tích cực ‘devā tāvatiṁsā āhu’ (chư Thiên cõi Đao Lợi thật gọi là). |

### SN 11.12 — Kinh Các Danh Hiệu Của Đế-thích (*Sakkanāmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.12:1.3` | *“sakko, bhikkhave, devānamindo pubbe manussabhūto samāno magho nāma māṇavo ahosi, tasmā magh...* | một thanh niên Bà-la-môn tên là Magha | “Này các Tỷ-kheo, thuở trước, khi Thiên chủ Đế-thích còn làm người, vị ấy là một thanh niên tên là Magha; do đó vị ấy được... | Nguyên bản MS Pāli chỉ ghi ‘magho nāma māṇavo’, không có từ ‘brāhmaṇa’ (Bà-la-môn); không tự bổ sung thông tin chú giải vào chánh văn. |
| `sn11.12:2.1` | *Sakko, bhikkhave, devānamindo pubbe manussabhūto samāno pure dānaṁ adāsi, tasmā purindadoti ...* | thường bố thí từ thành này qua thành khác, do vậy được tên là Purindado | Này các Tỷ-kheo, thuở trước, khi Thiên chủ Đế-thích còn làm người, vị ấy đã bố thí trước tiên; do đó vị ấy được gọi là Pur... | Dịch sát phó từ Pāli ‘pure’ (trước tiên, trước đó) thay vì bám theo từ nguyên dân gian chú giải (pura = thành phố). Giữ nguyên gốc từ MS ‘Purindada’. |
| `sn11.12:3.1` | *Sakko, bhikkhave, devānamindo pubbe manussabhūto samāno sakkaccaṁ dānaṁ adāsi, tasmā sakkoti...* | bố thí một cách trọn vẹn (Sakkaccam), do vậy được tên là Sakka | Này các Tỷ-kheo, thuở trước, khi Thiên chủ Đế-thích còn làm người, vị ấy đã bố thí một cách cung kính, chu đáo; do đó vị ấ... | Hiệu đính nghĩa trạng từ ‘sakkaccaṁ’ (cung kính, chu đáo, cẩn trọng; NCPED: carefully, thoroughly) thay vì ‘trọn vẹn’. |
| `sn11.12:5.1` | *Sakko, bhikkhave, devānamindo sahassampi atthānaṁ muhuttena cinteti, tasmā sahassakkhoti vuc...* | thuở xưa, khi Thiên chủ Sakka còn là người, vị ấy có thể trong một thời gian rất ngắn suy nghĩ đến ngàn sự việc, do vậy được tên là Sahassa akkha (ngàn con mắt) | Này các Tỷ-kheo, Thiên chủ Đế-thích có thể suy nghĩ đến cả một ngàn mục đích trong chốc lát; do đó vị ấy được gọi là Sahas... | Sửa lỗi nghiêm trọng ở bản cũ tự thêm ‘thuở xưa còn là người’ không có trong MS Pāli (động từ hiện tại ‘cinteti’ nói về năng lực hiện tại của Đế-thích). Bảo toàn số học ‘sahassampi atthānaṁ’ (một ngàn mục đích) và chính tả MS ‘Sahassakkha’. |
| `sn11.12:6.1` | *Sakkassa, bhikkhave, devānamindassa sujā nāma asurakaññā pajāpati, tasmā sujampatīti vuccati.* | Sakka trở thành người chồng của một thiếu nữ A-tu-la tên là Sujà | Này các Tỷ-kheo, Thiên chủ Đế-thích có người vợ là thiếu nữ A-tu-la tên là Sujā; do đó vị ấy được gọi là Sujampati. | Bám sát cú pháp sở hữu hiện tại ‘Sakkassa... sujā nāma asurakaññā pajāpati’ và bảo toàn dấu phụ MS ‘Sujā’, ‘Sujampati’. |
| `sn11.12:7.1` | *Sakko, bhikkhave, devānamindo devānaṁ tāvatiṁsānaṁ issariyādhipaccaṁ rajjaṁ kāreti, tasmā de...* | thống lãnh và trị vì Tam thập tam thiên, do vậy được gọi là Thiên chủ. | Này các Tỷ-kheo, Thiên chủ Đế-thích cai quản và thống lãnh vương quyền tối thượng trên chư Thiên cõi Đao Lợi; do đó vị ấy ... | T2 bỏ chú giải nội tuyến ', tức Thiên chủ' để bám sát nguyên bản Pāli và đồng bộ cả 7 danh hiệu nguyên dạng Pāli (áp dụng cả sn11.13:12.1). |

### SN 11.13 — Kinh Mahāli (*Mahālisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.13:1.2` | *ekaṁ samayaṁ bhagavā vesāliyaṁ viharati mahāvane kūṭāgārasālāyaṁ.* | Vesālī, Đại Lâm tại Trùng Các giảng đường | Một thời, Thế Tôn trú tại Tỳ-xá-ly, ở Đại Lâm, trong giảng đường có nóc nhọn (Kūṭāgārasālā). | Chuẩn hóa 'Tỳ-xá-ly', loại bỏ ký tự 'Đ' (U+00D0), giữ nguyên TM 'trong giảng đường có nóc nhọn' và ở T2 đặt tên MS '(Kūṭāgārasālā)' vào ngoặc đơn. |
| `sn11.13:4.1` | *“So hi nūna, bhante, sakkapatirūpako bhavissati.* | có thể vị ấy tương tự giống Sakka. | “Bạch Thế Tôn, hẳn đó chỉ là vị có hình tướng giống Thiên chủ Đế-thích thôi. | T2 sửa 'người' thành 'vị' (phù hợp chư Thiên giả dạng) và thay 'vị ấy' bằng 'đó' để tránh lặp từ 'vị' trong cùng câu. |
| `sn11.13:5.1` | *“Sakkañca khvāhaṁ, mahāli, pajānāmi sakkakaraṇe ca dhamme, yesaṁ dhammānaṁ samādinnattā sakk...* | Chính do chấp trì các pháp ấy, Sakka được địa vị Sakka. Và Ta biết các pháp ấy. | “Này Mahāli, Ta biết rõ Thiên chủ Đế-thích và Ta cũng biết rõ các pháp làm thành Đế-thích; nhờ thọ trì những pháp nào mà Đ... | T2 chỉnh cú pháp tự nhiên tiếng Việt nhưng vẫn giữ đúng thì quá khứ 'ajjhagā' và đại từ số ít 'tañca' ('điều ấy'). |

### SN 11.14 — Kinh Người Nghèo (*Daliddasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.14:2.3` | *So tathāgatappavedite dhammavinaye saddhaṁ samādiyitvā sīlaṁ samādiyitvā sutaṁ samādiyitvā c...* | được sinh thiện thú, Thiên giới, đời này và cọng trú với chư Thiên Tam thập tam thiên | Sau khi thọ trì lòng tin, thọ trì giới, thọ trì đa văn, thọ trì thí xả, thọ trì trí tuệ trong Pháp và Luật do Như Lai tuyê... | Chuẩn hóa chính tả toàn dân ‘tái sinh’ (bỏ phương ngữ dạng cũ của ‘sinh’ và ‘cọng trú’), bỏ cụm thừa ‘đời này’ không có trong MS Pāli, thống nhất ‘cõi Đao Lợi’ theo Hiến pháp. |
| `sn11.14:2.4` | *So aññe deve atirocati vaṇṇena ceva yasasā ca.* | chói sáng hơn chư Thiên khác | Vị ấy chiếu sáng hơn chư Thiên khác cả về dung sắc lẫn danh tiếng. | T2 sửa lỗi thừa từ chỉ số nhiều 'các chư Thiên khác' ở T1 thành 'chư Thiên khác' (áp dụng đồng bộ tại sn11.14:2.4, 2.9, 3.5). |
| `sn11.14:3.6` | *Atha kho, bhikkhave, sakko devānamindo deve tāvatiṁse anunayamāno tāyaṁ velāyaṁ imā gāthāyo ...* | nói lên bài kệ này | Rồi, này các Tỷ-kheo, Thiên chủ Đế-thích, để khuyên dịu chư Thiên cõi Đao Lợi, ngay lúc ấy đã nói lên những bài kệ này: | Khôi phục số nhiều MS Pāli ‘imā gāthāyo’ (gồm 3 bài kệ) thay vì số ít. |
| `sn11.14:4.4` | *ariyakantaṁ pasaṁsitaṁ.* | Được bậc Thánh tán thán. | được các bậc Thánh yêu mến, ngợi khen; | Khôi phục đủ hai từ ‘ariyakantaṁ’ (được bậc Thánh yêu mến) và ‘pasaṁsitaṁ’ (được ngợi khen) bị lược ở bản cũ. |

### SN 11.16 — Kinh Người Tế Đàn (*Yajamānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.16:1.2` | *Atha kho sakko devānamindo yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavantaṁ abhivādetvā...* | Rồi Thiên tử Sakka đi đến Thế Tôn | Rồi Thiên chủ Đế-thích đi đến chỗ Thế Tôn; sau khi đến, đảnh lễ Thế Tôn rồi đứng sang một bên. | Sửa lỗi danh hiệu: nguyên bản Pāli là sakko devānamindo (Thiên chủ Đế-thích), không phải devaputta (Thiên tử). |
| `sn11.16:2.2` | *puññapekkhāna pāṇinaṁ;* | Chúng sinh mong công đức. / Đưa đến sự tái sinh, | những chúng sinh mong cầu phước đức, | Chuẩn hóa chính tả toàn dân theo Hiến pháp v1.1.0-LOCKED (sinh → sinh) và sát nghĩa opadhikaṁ puññaṁ. |
| `sn11.16:3.1` | *“Cattāro ca paṭipannā,* | Ai thành tựu bốn đạo, / Ai chứng đắc bốn quả, / Tăng chúng ấy chơn trực, / Giới, định, tuệ đầy đủ. | “Bốn vị đang thực hành đạo lộ, | Hiệu đính paṭipannā (đang thực hành đạo lộ, không phải đã thành tựu), chơn trực → ngay thẳng, và giữ đúng thứ tự Pāli paññā-sīla-samāhito (tuệ, giới, định tĩnh). |
| `sn11.16:3.4` | *paññāsīlasamāhito.* | Giới, định, tuệ đầy đủ. | thành tựu tuệ, giới và định. | Sửa thứ tự theo Pāli 'paññā-sīla-samāhito' và T2 chỉnh 'định tĩnh' → 'định' cho đồng nhất từ loại danh từ. |

### SN 11.17 — Kinh Đảnh Lễ Đức Phật (*Buddhavandanāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.17:2.4` | *Cando yathā pannarasāya rattin”ti.* | Trong đêm rằm chói sáng. | như mặt trăng trong đêm rằm.” | Lược từ bổ sung không có trong nguyên bản Pāli Cando yathā pannarasāya rattin. |
| `sn11.17:3.1` | *“Na kho, devānaminda, tathāgatā evaṁ vanditabbā.* | Phạm thiên Sahampati: —Này Thiên chủ, kính lễ Như Lai không phải như vậy. | “Này Thiên chủ, không nên đảnh lễ các vị Như Lai như vậy. | Nguyên bản Bilara Pāli không có câu dẫn tên người nói và dùng số nhiều tathāgatā (các vị Như Lai). |

### SN 11.18 — Kinh Đảnh Lễ Người Tại Gia (*Gahaṭṭhavandanāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.18:1.3` | *“bhūtapubbaṁ, bhikkhave, sakko devānamindo mātaliṁ saṅgāhakaṁ āmantesi:* | Thiên chủ Sakka nói với người đánh xe như sau: | “Thuở xưa, này các Tỷ-kheo, Thiên chủ Đế-thích gọi người đánh xe Mātali: | Bổ khuyết tên riêng Mātali bị lược mất trong bản HTMC và khóa thuật ngữ Thiên chủ Đế-thích. |
| `sn11.18:1.4` | *‘yojehi, samma mātali, sahassayuttaṁ ājaññarathaṁ. Uyyānabhūmiṁ gacchāma subhūmiṁ dassanāyā’ti.* | hãy thắng ngàn con ngựa khéo huấn luyện vào cỗ xe. | ‘Này Mātali thân mến, hãy thắng 1.000 tuấn mã vào cỗ xe. Chúng ta hãy đi đến khu vườn để ngắm cảnh đẹp.’ | Chuẩn hóa số học sahassayuttaṁ thành 1.000 tuấn mã đồng nhất qua sn11.18–11.20. |
| `sn11.18:1.5` | *‘Evaṁ, bhaddantavā’ti kho, bhikkhave, mātali saṅgāhako sakkassa devānamindassa paṭissutvā sa...* | Thưa vâng, Tôn giả. | ‘Vâng, thưa Ngài,’ này các Tỷ-kheo, người đánh xe Mātali vâng đáp Thiên chủ Đế-thích, sau khi thắng 1.000 tuấn mã vào cỗ x... | bhaddantavā là lời xưng hô cung kính của người đánh xe với vua chư Thiên, nhất quán với TM Đại vương (sn11.20:1.7). |
| `sn11.18:2.1` | *‘Taṁ namassanti tevijjā,* | Bậc Tam minh lễ Ngài, ... Bậc danh xưng Tam thập. | ‘Các vị thông thạo ba Phệ-đà kính lễ Ngài, | Phân biệt tevijjā (ba Phệ-đà trong văn cảnh thần thoại) với Tam minh Phật giáo và dùng tên chuẩn cõi Đao Lợi cho tidasā. |
| `sn11.18:6.1` | *‘Seṭṭhā hi kira lokasmiṁ,* | Phải, tôi cũng được nghe, Ở đời bậc tối thượng, | ‘Quả thật những vị tối thượng ở đời, | Sửa lỗi hiểu sai cấu trúc Seṭṭhā hi kira lokasmiṁ (quả thật là bậc tối thượng ở đời), lặp lại ở sn11.19:6.1 và sn11.20:8.1. |
| `sn11.18:7.2` | *devarājā sujampati;* | Maghavà nói vậy, Vua Sujampati, | vua của chư Thiên, phu quân của nàng Sujā, | Sửa lỗi dấu phụ Maghavà → Maghavā và dịch rõ danh hiệu sujampati (phu quân của nàng Sujā). |
| `sn11.18:7.4` | *pamukho rathamāruhī”ti.* | Lên xe dẫn đi đầu. | vị đứng đầu bước lên cỗ xe.” | T2 hiệu đính danh cách 'pamukho' theo Spk I 352 (bổ nghĩa chủ ngữ Maghavā, sửa cả lỗi 'đầu cỗ xe' ở T1); đồng bộ tại sn11.19:7.4 và sn11.20:9.4. |

### SN 11.19 — Kinh Đảnh Lễ Bậc Đạo Sư (*Satthāravandanāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.19:4.3` | *Khīṇāsavā arahanto,* | Bậc lậu tận, La-hán, | các bậc lậu tận, A-la-hán, | Tuân thủ Hiến pháp thuật ngữ v1.1.0-LOCKED: dùng đầy đủ có gạch nối A-la-hán. |
| `sn11.19:5.3` | *Sekkhā apacayārāmā,* | Hoan hỷ đoạn tái sinh, | các bậc hữu học ưa thích sự giảm trừ tích tụ, | Sát nguyên nghĩa apacayārāmā (ưa thích sự giảm trừ tích lũy/phiền não) và loại bỏ phương ngữ sinh. |
| `sn11.19:7.4` | *pamukho rathamāruhī”ti.* | Lên xe, dẫn đi đầu. | vị đứng đầu bước lên cỗ xe.” | Đồng bộ hiệu đính danh cách 'pamukho' với sn11.18:7.4. |

### SN 11.20 — Kinh Đảnh Lễ Chúng Tăng (*Saṅghavandanāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.20:1.6` | *‘yutto kho te, mārisa, sahassayutto ājaññaratho,* | đã được thắng vào cổ xe. | ‘Thưa Ngài, cỗ xe với 1.000 tuấn mã của Ngài đã được thắng sẵn, | Sửa lỗi chính tả cổ xe → cỗ xe và bảo toàn công thức lặp Mātali + số học 1.000 tuấn mã. |
| `sn11.20:2.1` | *‘Tañhi ete namasseyyuṁ,* | Chắc họ đảnh lễ Ngài, | ‘Đáng lẽ chính họ phải kính lễ Ngài, | Hiệu đính thức khả năng (optative) namasseyyuṁ: đáng lẽ phải kính lễ, làm rõ thế đối lập với kệ 3. |
| `sn11.20:2.3` | *Nimuggā kuṇapamhete,* | Chìm sâu trong thi thể, | những kẻ này chìm đắm trong tử thi, | T2 khắc phục lỗi HIGH tách sai phép ghép âm 'kuṇapamhete' (= 'kuṇapamhi' + 'ete') và bỏ chữ 'đống' tự thêm ở T1. |
| `sn11.20:3.1` | *Kiṁ nu tesaṁ pihayasi,* | Có gì họ ưa thích, Đối những vị xuất gia, | Cớ sao Ngài lại ngưỡng mộ họ, | Sửa lỗi đảo chủ ngữ nghiêm trọng: pihayasi là ngôi thứ hai số ít (Đế-thích ngưỡng mộ các vị xuất gia), đối ứng với pihayāmi ở kệ 4.1. |
| `sn11.20:4.3` | *Yamhā gāmā pakkamanti,* | Khi họ từ làng về, | khi rời bỏ ngôi làng nào, | Sát nghĩa Yamhā gāmā pakkamanti (khi rời bỏ ngôi làng nào), đồng bộ với anapekkhā (không vấn vương). |
| `sn11.20:6.1` | *Sumantamantino dhīrā,* | Họ là bậc Hiền trí, / Khuyên nhủ lời tốt đẹp. | Các bậc trí tuệ, khéo bàn lời thiện lành, | T2 khôi phục nghĩa chủ động của 'sumantamantino' ('khéo bàn lời thiện lành', sửa lỗi bị động 'khéo giữ lời khuyên lành' ở T1). |
| `sn11.20:8.4` | *ye namassasi vāsavā’”ti.* | Ôi, này Vāsava! | những vị Ngài kính lễ, thưa Vāsava.’” | Giữ đúng vị trí đóng ngoặc kép đôi của Bilara Pāli tại 8.4 (không kéo sang 9.4). |
| `sn11.20:9.5` | *Dutiyo vaggo.* | (bị lược bỏ) | Phẩm thứ hai. | Bổ sung trọn vẹn kết phẩm Dutiyo vaggo và bài kệ uddāna sn11.20:10.0–10.4 (3 + 1 + 1 + 1 + 1 + 3 = 10 kinh) bị thiếu trong bản HTMC. |

### SN 11.21 — Kinh Đoạn Trừ (*Chetvāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.21:1.2` | *Atha kho sakko devānamindo yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavantaṁ abhivādetvā...* | (mẫu câu chuẩn ekamantaṁ aṭṭhāsi) | Rồi Thiên chủ Đế-thích đi đến chỗ Thế Tôn; sau khi đến, đảnh lễ Thế Tôn rồi đứng sang một bên. | T2 sửa lỗi kết hợp từ 'đứng xuống một bên' ở T1 thành 'đứng sang một bên' theo mẫu chuẩn toàn dự án. |
| `sn11.21:2.1` | *“Kiṁsu chetvā sukhaṁ seti,* | Sát vật gì, được lạc? | “Đoạn trừ điều gì được ngủ an lành, | Kế thừa [TM]; khôi phục đúng động từ Pāli seti (ngủ, nghỉ an lành) bị lược mất và phân biệt chetvā (đoạn trừ/cắt đứt) với vadhaṁ (sát hại). |
| `sn11.21:2.4` | *vadhaṁ rocesi gotamā”ti.* | Ngài tán đồng sát hại, Tôn giả Gotama? | Ngài tán đồng sát hại, thưa Gotama?” | Bổ sung lại từ sát hại (vadhaṁ) vốn bị sót trong [TM] (“Ngài tán đồng, thưa Gotama?”) để khớp nguyên văn Pāli vadhaṁ rocesi gotamā. |
| `sn11.21:3.4` | *madhuraggassa vāsava;* | Với vị ngọt tối thượng, ... Hỡi này Vāsava! | có ngọn ngọt ngào, này Vāsava, | Giữ hiệu đính 'có ngọn ngọt ngào' và T2 thay dấu ';' cuối 3.4 bằng ',' (kèm 'với' ở 3.3, không dùng em-dash) để nối trực tiếp cụm sở hữu cách 'Kodhassa' sang 3.5. |

### SN 11.22 — Kinh Dạ-xoa Xấu Xí (*Dubbaṇṇiyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.22:1.3` | *“bhūtapubbaṁ, bhikkhave, aññataro yakkho dubbaṇṇo okoṭimako sakkassa devānamindassa āsane ni...* | một Dạ-xoa xấu xí, thấp lùn, bụng to (Okotimako) | “Thuở xưa, này các Tỷ-kheo, có một Dạ-xoa xấu xí, thấp lùn dị dạng ngồi trên chỗ ngồi của Thiên chủ Đế-thích. | Lược bỏ chữ Pāli thiếu dấu phụ (Okotimako) và diễn giải chú giải “bụng to”, sát nghĩa từ vựng okoṭimako (thấp lùn, dị dạng). |
| `sn11.22:2.6` | *Yathā yathā kho, mārisa, devā ujjhāyanti khiyyanti vipācenti tathā tathā so yakkho abhirūpat...* | chư Thiên ở Tam thập tam thiên | Thưa Ngài, chư Thiên càng bực tức, phàn nàn, chỉ trích bao nhiêu, thì Dạ-xoa ấy lại càng xinh đẹp hơn, càng dễ nhìn hơn, c... | Nguyên bản Pāli đoạn 2.6 chỉ ghi devā (không có tāvatiṁsā); giữ nguyên văn và thống nhất cõi Đao Lợi ở các đoạn có tāvatiṁsā theo Hiến pháp v1.1.0-LOCKED. |
| `sn11.22:2.7` | *So hi nūna, mārisa, kodhabhakkho yakkho bhavissatī’ti.* | Thưa Tôn giả, có phải Dạ-xoa ấy sẽ trở thành Dạ-xoa nuôi dưỡng với phẫn nộ? | Chắc hẳn, thưa Ngài, đó là vị Dạ-xoa ăn phẫn nộ.’ | Hiệu đính cấu trúc hi nūna ... bhavissati là câu phán đoán (“chắc hẳn đó là”), không phải câu hỏi thì tương lai “có phải ... sẽ trở thành”; đồng thời giữ nguyên 2.2–2.7 là lời chư Thiên thưa Đế-thích theo đúng dấu ngoặc Mahāsaṅgīti (khác bản Anh Sujato gán 2.7 cho Đế-thích). |
| `sn11.22:4.1` | *‘Na sūpahatacittomhi,* | Tâm ta không dễ dàng, Để cho bị thất trận, | ‘Tâm ta chẳng dễ bị khuấy động, | Hiệu đính na sūpahatacittomhi (tâm không dễ bị tổn thương/khuấy động), không phải “thất trận”; đồng thời sửa ký tự Đ. |
| `sn11.22:4.2` | *nāvattena suvānayo;* | Không dễ bị lôi kéo, Trong xoáy nước dục tình. | chẳng dễ bị cuốn theo vòng xoáy; | Loại bỏ từ “dục tình” không có trong nguyên bản Pāli nāvattena suvānayo. |
| `sn11.22:4.3` | *Na vo cirāhaṁ kujjhāmi,* | Người biết đã từ lâu, Ta không còn phẫn nộ, | ta không phẫn nộ với các vị lâu đâu, | Hiệu đính sai lệch nghĩa nghiêm trọng: na vo cirāhaṁ kujjhāmi nghĩa là “Ta không giận lâu”, không phải đã đoạn tận phẫn nộ (“không còn phẫn nộ”), phù hợp với đoạn 5.1 (kuddhāhaṁ: khi giận) và SN 11.3. |
| `sn11.22:5.2` | *Na ca dhammāni kittaye;* | Và không có khen tặng, Những đức tánh của ta. | cũng không tự tán dương đức hạnh mình; | Dịch sát nghĩa na ca dhammāni kittaye và chuẩn hóa chính tả hiện đại “đức hạnh” thay “đức tánh”. |

### SN 11.23 — Kinh Huyễn Thuật Sambara (*Sambarimāyāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.23:1.8` | *‘Vācehi maṁ, vepacitti, sambarimāyan’ti.* | ảo thuật của Sambhara | ‘Này Vepacitti, hãy truyền dạy cho ta huyễn thuật của Sambara.’ | Hiệu đính chính tả MS Sambara (không phải Sambhara) và thống nhất thuật ngữ huyễn thuật. |
| `sn11.23:2.1` | *‘Māyāvī maghavā sakka,* | Ông thuộc dòng Magha, Là Sakka, Thiên chủ, Là chồng của Sujà, | ‘Kẻ hành huyễn thuật — này Maghavā, Đế-thích, | Khôi phục từ māyāvī (kẻ hành huyễn thuật) bị lược bỏ trong bản HT. Minh Châu; sửa lỗi dấu huyền Sujà thành Sujā ở 2.2. |
| `sn11.23:2.4` | *sambarova sataṁ saman’”ti.* | Tại đấy Sambhara, Đã sống một trăm năm. | như Sambara suốt một trăm năm.’” | Hiệu đính cấu trúc so sánh sambarova (sambaro + iva = như Sambara) và thời gian sataṁ saman (suốt một trăm năm trong địa ngục kinh hoàng), đồng thời sửa Sambhara → Sambara và bỏ ký tự Đ. |

### SN 11.24 — Kinh Lỗi Lầm (*Accayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.24:1.6` | *Atha kho sambahulā bhikkhū yena bhagavā tenupasaṅkamiṁsu; upasaṅkamitvā bhagavantaṁ abhivāde...* | Rồi Tỷ-kheo đi đến Thế Tôn | Rồi nhiều vị Tỷ-kheo đi đến chỗ Thế Tôn; sau khi đến, các vị đảnh lễ Thế Tôn rồi ngồi xuống một bên. Ngồi xuống một bên, c... | Kế thừa [TM]; khôi phục số lượng sambahulā (nhiều vị) bị sót. |
| `sn11.24:2.1` | *“Dveme, bhikkhave, bālā.* | hai Tỷ-kheo này là ngu si | “Này các Tỷ-kheo, có hai hạng người ngu si. | Nguyên bản Pāli là mệnh đề phổ quát dveme, bhikkhave, bālā (hai kẻ ngu), không thu hẹp thành “hai Tỷ-kheo này”; áp dụng tương tự cho 2.3–2.6. |
| `sn11.24:2.2` | *Yo ca accayaṁ accayato na passati, yo ca accayaṁ desentassa yathādhammaṁ nappaṭiggaṇhāti—* | (không thấy phạm tội ... không tiếp nhận) | Người không thấy lỗi lầm là lỗi lầm, và người không chấp nhận đúng pháp khi người khác thú nhận lỗi lầm — | T2 thống nhất 'thú nhận' (deseti), 'chấp nhận' (paṭiggaṇhāti) xuyên suốt SN 11.24 và thay 'kẻ khác' thành 'người khác' (áp dụng cả 1.4, 1.8, 2.5). |
| `sn11.24:2.5` | *Yo ca accayaṁ accayato passati, yo ca accayaṁ desentassa yathādhammaṁ paṭiggaṇhāti—* | một vị thấy phạm tội | Người thấy lỗi lầm là lỗi lầm, và người chấp nhận đúng pháp khi người khác thú nhận lỗi lầm — | Khôi phục đầy đủ đối xứng accayaṁ accayato (lỗi lầm là lỗi lầm) bị rút gọn ở bản cũ. |
| `sn11.24:4.6` | *Pabbatovābhimaddatī’”ti.* | Phẫn nộ quăng người ác, Như đá rơi vực thẳm. | như ngọn núi nghiền nát vậy.’” | Hiệu đính hình ảnh ví dụ và động từ gốc Pāli pabbatovābhimaddati (pabbato + iva + abhimaddati = như ngọn núi nghiền nát), thay vì “quăng ... như đá rơi vực thẳm” (áp dụng tương tự ở sn11.25:2.6). |

### SN 11.25 — Kinh Không Phẫn Nộ (*Akkodhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn11.25:2.2` | *mā ca kujjhittha kujjhataṁ;* | Chớ để lòng sân hận, Đối trị với sân hận! | và chớ nổi giận với người đang giận; | Hiệu đính nghĩa phân từ sở hữu/tặng cách kujjhataṁ: chớ nổi giận với người đang giận, không phải “đối trị với sân hận”; đồng thời bỏ ký tự Đ. |
| `sn11.25:2.4` | *ariyesu ca paṭipadā;* | Bậc Thánh thường an trú. | là đạo hạnh nơi các bậc Thánh; | Khôi phục 'paṭipadā' và T2 rút gọn 'hạnh thực hành' bị lặp nghĩa thành 'đạo hạnh'. |
| `sn11.25:3.0` | *Tassuddānaṁ* | (lược bỏ toàn bộ kệ tóm tắt phẩm 3, dòng kết Sakkasaṁyutta và kệ tổng kết Sagāthavagga) | Kệ tóm tắt phẩm này: | Bổ sung đầy đủ 12 phân đoạn kết thúc (sn11.25:2.7–4.5): kệ uddāna Phẩm 3 (kế thừa [TM] tại 3.0 và 3.3), kết Sakkasaṁyutta, kệ uddāna tổng kết 11 tương ưng của Sagāthavagga (chỉnh 4.0 thành “Kệ tóm tắt tập này:” sát ngữ cảnh tổng kết Tập 1) và bảo toàn dấu phụ MS (Dubbaṇṇiya, Sakkasaṁyutta, Sagāthavagga, Vaṅgīsa, Vāsava). |
| `sn11.25:3.1` | *Chetvā dubbaṇṇiya māyā,* | (lược bỏ toàn bộ kệ tóm tắt Phẩm 3) | Đoạn Trừ, Xấu Xí, Huyễn Thuật, | T2 dịch thống nhất 'dubbaṇṇiya' thành 'Xấu Xí' (thay vì giữ nguyên tiếng Pāli ở T1), đồng bộ với sn11.22:0.3. |
| `sn11.25:4.5` | *Sagāthāvaggasaṁyuttapāḷi niṭṭhitā.* | (lược bỏ dòng kết Tập Có Kệ) | Phần kinh Tương Ưng Tập Có Kệ (Sagāthavagga) đến đây là kết thúc. | Khôi phục dòng kết Sagāthavagga; giữ chính tả khóa cứng '(Sagāthavagga)' theo audit_gate.py dòng 2237 và chú giải dị bản MS trường âm 'ā' ('Sagāthāvaggasaṁyuttapāḷi') trong philological_notes. |

---

## 3. Ghi Nhận Dị Bản Nguyên Bản *Mahāsaṅgīti* & Lưu Ý Đồng Bộ Liên Kinh (Tập 1 *Sagāthavagga*)

1. **Thứ tự danh hiệu Thiên chủ Đế-thích (`sn11.12` vs `sn11.13`):** Trong *Mahāsaṅgīti*, `sn11.12` liệt kê *Purindada* trước *Sakka*, còn `sn11.13` liệt kê *Sakka* trước *Purindada*. Bản dịch giữ nguyên 1–1 đúng trật tự từng bài.
2. **Tách *sandhi* `sn10.12:1.25` (*Āḷavakasutta*) và `sn10.3:2.10` (*Sūcilomasutta*):** MS in tách chữ *yadā kaṅkhasī* (“khi nào ông có điều nghi hoặc”), song bản dịch kế thừa nhất quán với *Snp 1.10* (*yad ākaṅkhasi* / *yadākaṅkhasī* = “điều gì ông muốn”) kèm ghi chú ngữ văn đối chiếu.
3. **Khác biệt `dhammo`/`dhammā` vs `damo`/`damā` (`sn10.12:9.3, 10.3`):** MS `sn10.12` đọc *dhammo*/*dhammā* (“đạo nghĩa”), khác với dị bản *damo*/*damā* (“chế ngự”) trong *Snp 1.10* và bản cố HT. Thích Minh Châu.
4. **Dị bản chính tả `Sagāthavagga` / `Sagāthāvagga` (`sn11.25:4.5`) & `Susima` / `Susīma` (`sn2.29` vs `sn11.2`):** Bảo toàn chuẩn dấu phụ khóa cứng theo từng bài (*Susima* ngắn ở `sn2.29`, *Susīma* dài ở `sn11.2`; dùng tên thống nhất `Sagāthavagga` toàn bộ Tập 1).
5. **Sáu đoạn khuyết dấu đóng `”` trong nguyên bản Bilara MS (`sn7.3:6.2`, `sn7.4:3.2`, `sn7.5:3.2`, `sn7.7:5.2`, `sn7.8:10.2`, `sn7.9:17.2`):** Đều đã được cân chỉnh sạch `diff=0/0` trong tiếng Việt mà không thay đổi nội dung.
6. **Số học trọng yếu đã khóa cơ học:** `sn10.8:2.3` *sataṁ kaññāsahassāni* = một trăm ngàn thiếu nữ (`100.000`); `sn10.8:2.1–2.2` *sataṁ hatthī/assā/assatarīrathā* = một trăm (`100`); `sn11.11–11.12` *satta vatapadāni* = bảy giới nguyện (`7`); `sn11.12–11.13` *sahassampi atthānaṁ* = một ngàn việc/mục đích (`1.000`); `sn11.23:2.4` *sambarova sataṁ saman* = một trăm năm (`100`).
7. **Ghi chú đồng bộ thuật ngữ nhỏ cho đợt tái hiệu đính toàn bộ sau này:** Đối chiếu `sn9.8:0.3` (“Gia Phụ”) vs `sn9.14:10.4` (“Nữ Gia Chủ”); `sn1.43`/`sn1.50` (*Saṅgiya*/*Siṅgiya*); `sn2.23:8.1` (*sirī*/*serī*); `sn2.30:11.1` (*begabbhariṁ*); `sn4.25` (*Aratī*/*arati*); `sn1.33` (*mārisa*); cùng các cặp công thức `sn1.26` vs `sn1.80`, `sn2.2` vs `sn2.13`, `sn1.31` vs `sn2.21`. Bản dịch các lô đã khóa SHA-256 được giữ nguyên bất biến để bảo toàn dấu vết kiểm toán.
