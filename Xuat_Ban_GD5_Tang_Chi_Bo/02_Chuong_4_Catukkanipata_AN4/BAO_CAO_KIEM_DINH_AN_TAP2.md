# BÁO CÁO KIỂM ĐỊNH & ĐỐI CHIẾU GIAI ĐOẠN 5 — TẬP 2 TĂNG CHI BỘ KINH (CHƯƠNG 4: CATUKKANIPĀTA, AN 4)

- **Dự án:** Dịch Chuẩn Lời Phật Thuyết từ Nguyên bản Pāli (*Mahāsaṅgīti Tipiṭaka Buddhavasse 2500 — Bilara*) sang Tiếng Việt
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Phạm vi Tập 2 (*Catukkanipāta*, Chương 4 *Aṅguttaranikāya*):** Trọn bộ **278 tệp kinh** (`AN 4.1`–`AN 4.304–783`, 28 phẩm), **7,153 mã đoạn nguyên tử Bilara khóa cứng 1–1** (**44 lô nguyên tử**: 13 lô Phiên 5.05 `AN 4.1–4.70` (2,156 đoạn) + 14 lô Phiên 5.06 `AN 4.71–4.162` (2,174 đoạn) + 13 lô Phiên 5.07 `AN 4.163–4.233` (2,168 đoạn) + 4 lô Phiên 5.08 `AN 4.234–4.304–783` (655 đoạn); **44 × 3 = 132 Subagent `T1–R1 mù–T2`**, `0%` nén ngữ cảnh, `0` lỗi cứng Gate 1 & Gate 2).

---

## 1. Bảng Tổng Hợp Kiểm Toán 7 Chốt Chặn & Kỷ Luật Không Nén Ngữ Cảnh (`Zero-Compaction`)

| Lô (`batch_id`) | Phiên | Phạm vi | Số đoạn | T1 (0% Compact) | Gate 1 | R1 Mù (0% Compact) | T2 Phân xử (0% Compact) | Gate 2 (Lỗi/Cảnh báo) | SHA-256 (12 ký tự) |
|---|---|---|---:|:---:|:---:|:---:|:---:|:---:|---|
| `an4_b01` | Phiên 5.05 | AN 4.1–4.5 Phẩm 1 phần 1 | 150 | PASS | PASS | PASS | PASS | PASS (0/0) | `ca7365841bff` |
| `an4_b02` | Phiên 5.05 | AN 4.6–4.10 Kết trọn Phẩm 1 | 188 | PASS | PASS | PASS | PASS | PASS (0/1) | `d2e0a39b7599` |
| `an4_b03` | Phiên 5.05 | AN 4.11–4.17 Phẩm 2 phần 1 | 184 | PASS | PASS | PASS | PASS | PASS (0/0) | `cad7038179ca` |
| `an4_b04` | Phiên 5.05 | AN 4.18–4.22 Kết Phẩm 2 | 154 | PASS | PASS | PASS | PASS | PASS (0/1) | `f51a385243da` |
| `an4_b05` | Phiên 5.05 | AN 4.23–4.29 Phẩm 3 phần 2 | 182 | PASS | PASS | PASS | PASS | PASS (0/1) | `62442ef02001` |
| `an4_b06` | Phiên 5.05 | AN 4.30–4.34 Kết Phẩm 3 | 156 | PASS | PASS | PASS | PASS | PASS (0/0) | `502f0504f91f` |
| `an4_b07` | Phiên 5.05 | AN 4.35–4.38 Phẩm 4 phần 2 | 175 | PASS | PASS | PASS | PASS | PASS (0/8) | `486f801a8cb3` |
| `an4_b08` | Phiên 5.05 | AN 4.39–4.44 Kết Phẩm 4 | 182 | PASS | PASS | PASS | PASS | PASS (0/3) | `4ff3684c3bb8` |
| `an4_b09` | Phiên 5.05 | AN 4.45–4.49 Phẩm 5 phần 2 | 151 | PASS | PASS | PASS | PASS | PASS (0/0) | `481900ccf429` |
| `an4_b10` | Phiên 5.05 | AN 4.50–4.53 Kết Phẩm 5 | 162 | PASS | PASS | PASS | PASS | PASS (0/0) | `fa35dee078ed` |
| `an4_b11` | Phiên 5.05 | AN 4.54–4.60 Kết trọn Phẩm 6 | 187 | PASS | PASS | PASS | PASS | PASS (0/0) | `00f332c6a24b` |
| `an4_b12` | Phiên 5.05 | AN 4.61–4.65 Phẩm 7 phần 1 | 178 | PASS | PASS | PASS | PASS | PASS (0/0) | `613741fa5aa0` |
| `an4_b13` | Phiên 5.05 | AN 4.66–4.69 Phẩm 7 phần 2 | 107 | PASS | PASS | PASS | PASS | PASS (0/0) | `04c1f3241168` |
| `an4_b14` | Phiên 5.06 | AN 4.70–4.76 Kết Phẩm 7 | 159 | PASS | PASS | PASS | PASS | PASS (0/0) | `e33053e444d7` |
| `an4_b15` | Phiên 5.06 | AN 4.77–4.84 Kết Phẩm 8 | 130 | PASS | PASS | PASS | PASS | PASS (0/0) | `c71acb00f147` |
| `an4_b16` | Phiên 5.06 | AN 4.85–4.90 Kết trọn Phẩm 9 | 157 | PASS | PASS | PASS | PASS | PASS (0/0) | `e3ecc42e37ce` |
| `an4_b17` | Phiên 5.06 | AN 4.91–4.97 Phẩm 10 phần 1 | 168 | PASS | PASS | PASS | PASS | PASS (0/0) | `81e833826bd0` |
| `an4_b18` | Phiên 5.06 | AN 4.98–4.102 Kết Phẩm 10 | 180 | PASS | PASS | PASS | PASS | PASS (0/0) | `af1b7d1e7e3a` |
| `an4_b19` | Phiên 5.06 | AN 4.103–4.107 Phẩm 11 phần 2 | 176 | PASS | PASS | PASS | PASS | PASS (0/0) | `17fe24840268` |
| `an4_b20` | Phiên 5.06 | AN 4.108–4.111 Kết Phẩm 11 | 163 | PASS | PASS | PASS | PASS | PASS (0/0) | `9262ae1927f2` |
| `an4_b21` | Phiên 5.06 | AN 4.112–4.116 Phẩm 12 phần 2 | 183 | PASS | PASS | PASS | PASS | PASS (0/0) | `7463da9f68d5` |
| `an4_b22` | Phiên 5.06 | AN 4.117–4.122 Kết Phẩm 12 | 145 | PASS | PASS | PASS | PASS | PASS (0/0) | `ee16cf66b446` |
| `an4_b23` | Phiên 5.06 | AN 4.123–4.130 Kết trọn Phẩm 13 | 191 | PASS | PASS | PASS | PASS | PASS (0/0) | `889de1b922fb` |
| `an4_b24` | Phiên 5.06 | AN 4.131–4.140 Trọn Phẩm 14 | 163 | PASS | PASS | PASS | PASS | PASS (0/0) | `28c30d3c70f6` |
| `an4_b25` | Phiên 5.06 | AN 4.141–4.155 Trọn Phẩm 15 | 134 | PASS | PASS | PASS | PASS | PASS (0/0) | `ebb36a128c2c` |
| `an4_b26` | Phiên 5.06 | AN 4.156–4.160 Kết trọn Phẩm 16 | 171 | PASS | PASS | PASS | PASS | PASS (0/0) | `9c05329ec2ac` |
| `an4_b27` | Phiên 5.06 | AN 4.161–4.162 Phẩm 17 phần 1 | 54 | PASS | PASS | PASS | PASS | PASS (0/0) | `23b7ae9a7eb9` |
| `an4_b28` | Phiên 5.07 | AN 4.163–4.168 Phẩm 17 phần 2 | 156 | PASS | PASS | PASS | PASS | PASS (0/0) | `53080635a699` |
| `an4_b29` | Phiên 5.07 | AN 4.169–4.173 Kết Phẩm 17 | 182 | PASS | PASS | PASS | PASS | PASS (0/4) | `67e532083bd5` |
| `an4_b30` | Phiên 5.07 | AN 4.174–4.179 Phẩm 18 phần 2 | 154 | PASS | PASS | PASS | PASS | PASS (0/0) | `59449086c438` |
| `an4_b31` | Phiên 5.07 | AN 4.180–4.183 Kết Phẩm 18 | 177 | PASS | PASS | PASS | PASS | PASS (0/0) | `553a59df603a` |
| `an4_b32` | Phiên 5.07 | AN 4.184–4.186 Phẩm 19 phần 2 | 149 | PASS | PASS | PASS | PASS | PASS (0/0) | `ca04cbae2f2d` |
| `an4_b33` | Phiên 5.07 | AN 4.187–4.190 Kết trọn Phẩm 19 | 153 | PASS | PASS | PASS | PASS | PASS (0/0) | `78dfa07414a5` |
| `an4_b34` | Phiên 5.07 | AN 4.191–4.192 Phẩm 20 phần 1 | 172 | PASS | PASS | PASS | PASS | PASS (0/0) | `0e568458ff9e` |
| `an4_b35` | Phiên 5.07 | AN 4.193–4.194 Phẩm 20 phần 2 | 120 | PASS | PASS | PASS | PASS | PASS (0/2) | `60f214a46523` |
| `an4_b36` | Phiên 5.07 | AN 4.195–4.196 Phẩm 20 phần 3 | 160 | PASS | PASS | PASS | PASS | PASS (0/3) | `62439b4ed6db` |
| `an4_b37` | Phiên 5.07 | AN 4.197–4.199 Phẩm 20 phần 4 | 194 | PASS | PASS | PASS | PASS | PASS (0/0) | `31c568391f7e` |
| `an4_b38` | Phiên 5.07 | AN 4.200–4.203 Kết Phẩm 20 | 180 | PASS | PASS | PASS | PASS | PASS (0/0) | `c77a17022c20` |
| `an4_b39` | Phiên 5.07 | AN 4.204–4.212 Kết Phẩm 21 | 186 | PASS | PASS | PASS | PASS | PASS (0/0) | `2eb5e985fd73` |
| `an4_b40` | Phiên 5.07 | AN 4.213–4.233 Kết Phẩm 22 | 185 | PASS | PASS | PASS | PASS | PASS (0/0) | `2cff748d3532` |
| `an4_b41` | Phiên 5.08 | AN 4.234–4.242 Kết trọn Phẩm 24 | 175 | PASS | PASS | PASS | PASS | PASS (0/0) | `03257536fe4d` |
| `an4_b42` | Phiên 5.08 | AN 4.243–4.253 Trọn Phẩm 25 | 199 | PASS | PASS | PASS | PASS | PASS (0/0) | `76769e13079b` |
| `an4_b43` | Phiên 5.08 | AN 4.254–4.263 Trọn Phẩm 26 | 168 | PASS | PASS | PASS | PASS | PASS (0/0) | `7c4bc5f81be1` |
| `an4_b44` | Phiên 5.08 | AN 4.264–4.304–783 Trọn Phẩm 27 | 113 | PASS | PASS | PASS | PASS | PASS (0/0) | `81b336323559` |

- **Kết quả Gate 2 (`gate2_report.json`):** **`44/44`** lô PASS (`0` lỗi cứng, `23` cảnh báo mềm dương tính giả hợp lệ đều đã giải trình đầy đủ trong nhật ký kiểm toán gốc).
- **Tổng hợp Hội đồng 3 Tác tử (44 lô `an4_b01..an4_b44`, 132/132 Subagent `0%` nén ngữ cảnh):** Giám định mù `R1-BLIND` ghi nhận **`686`** phát hiện từ 44 tệp `r1_findings` (`7` HIGH, `95` MEDIUM, `339` LOW, `245` INFO); Phân xử viên `T2` thực hiện **`695`** phán quyết (**`441` ACCEPTED + `126` MODIFIED = `567`** hiệu đính/đồng bộ, **`128` REJECTED** có dẫn chứng TM khóa cứng và ngữ căn Pāli), biên soạn **`412`** ghi chú ngữ văn học trong nhật ký gốc (`audit_logs`) và **`1,021`** mục đối chiếu bản cố HT. Thích Minh Châu.
- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`68,330` mệnh đề chuẩn** đồng bộ xuyên Tiểu Bộ Kinh, Trường Bộ Kinh, Trung Bộ Kinh, Tương Ưng Bộ Kinh và Tăng Chi Bộ Kinh Tập 1–2 (`AN 1–AN 4`).

---

## 2. Điểm Hiệu Đính Ngữ Văn Học Tiêu Biểu (So Với Bản Cố HT. Thích Minh Châu)

*Ghi chú trình bày: các trích dẫn bản số hóa đối chiếu trong bảng dưới đây đã được chuẩn hóa ký tự Unicode U+00D0 về Đ và đồng bộ chính tả hiện đại để bảo đảm tính nhất quán của tệp báo cáo; nguyên văn đối chiếu giữ nguyên trong nhật ký kiểm toán gốc.*

### AN 4.1 — Kinh Giác Ngộ (*Anubuddhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.1:0.2` | *1. Bhaṇḍagāmavagga* | I. Phẩm Bhandagana | 1. Phẩm Bhaṇḍagāma | Sửa lỗi chính tả Bhandagana của HTMC thành Bhaṇḍagāma đủ dấu phụ theo nguyên bản Pāli MS. |
| `an4.1:1.2` | *ekaṁ samayaṁ bhagavā vajjīsu viharati bhaṇḍagāme.* | Một thời, Thế Tôn trú ở giữa dân chúng Vajji, tại làng Bhanda. | Một thời, Thế Tôn trú giữa dân chúng Vajji, tại làng Bhaṇḍagāma. | Giữ đầy đủ tên Bhaṇḍagāma có dấu phụ theo MS (HTMC lược thành Bhanda). |
| `an4.1:2.1` | *“Catunnaṁ, bhikkhave, dhammānaṁ ananubodhā appaṭivedhā evamidaṁ dīghamaddhānaṁ sandhāvitaṁ s...* | đối với Ta và đối với các Thầy! | “Này các Tỷ-kheo, chính vì không giác ngộ, không thể nhập bốn pháp mà cả Ta lẫn các ông đã phải luân chuyển, trôi lăn tron... | Thống nhất xưng hô theo TM (các ông thay vì các Thầy) và mở rộng đầy đủ các đoạn 2.4–2.6 thay vì lược dấu ba chấm như HTMC. |
| `an4.1:2.7` | *Tayidaṁ, bhikkhave, ariyaṁ sīlaṁ anubuddhaṁ paṭividdhaṁ, ariyo samādhi anubuddho paṭividdho,...* | Này các Tỷ-kheo, khi nào Thánh giới này được giác ngộ, được thể nhập; Thánh tuệ được giác ngộ, được thể nhập; Thánh định được giác ngộ, được thể nhập; Thánh giải thoát được giác ngộ, được thể nhập; ... nay không còn tái sinh. | Này các Tỷ-kheo, nay Thánh giới này đã được giác ngộ, đã được thể nhập; Thánh định đã được giác ngộ, đã được thể nhập; Thá... | Khôi phục đúng thứ tự MS (Giới→Định→Tuệ→Giải thoát; HTMC đảo Tuệ trước Định), sửa tayidaṁ ('nay ... này' chứ không phải 'khi nào'), đổi phương ngữ 'tái sinh'→'tái sinh', bám sát TM. |
| `an4.1:4.3` | *Anubuddhā ime dhammā,* | *(không trích riêng)* | Các pháp này được ngộ, | Đổi ‘Pháp này được giác ngộ,’ → ‘Các pháp này được ngộ,’ (F03 MODIFIED). |
| `an4.1:4.4` | *gotamena yasassinā.* | Gotama danh xưng | Bởi Gotama lừng danh. | yasassinā mang nghĩa danh tiếng, lừng danh (HTMC dịch 'danh xưng' lệch nghĩa); giữ nguyên Gotama. |
| `an4.1:5.4` | *cakkhumā parinibbuto”ti.* | Bậc Tuệ nhãn tịch tịnh. | Bậc Hữu Nhãn tịch diệt.” | Bám sát TM và sát nghĩa parinibbuto (tịch diệt/viên tịch, không chỉ 'tịch tịnh') cùng cakkhumā (Bậc Hữu Nhãn). |

### AN 4.2 — Kinh Rơi Khỏi (*Papatitasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.2:0.3` | *Papatitasutta* | 4.2. Rời Khỏi / bị rời khỏi pháp luật này | Kinh Rơi Khỏi | papatito nghĩa là bị rơi khỏi/rớt khỏi (không phải 'rời khỏi' = bỏ đi), dhammavinayā là Pháp và Luật (tránh nhầm 'pháp luật' nhà nước); theo tiêu đề khóa config.py. |
| `an4.2:1.4` | *Ariyena, bhikkhave, samādhinā asamannāgato ‘imasmā dhammavinayā papatito’ti vuccati.* | Không thành tựu Thánh Thiền định, này các Tỷ-kheo, … không thành tựu Thánh Trí tuệ … | Này các Tỷ-kheo, người không thành tựu Thánh định được gọi là ‘bị rơi khỏi Pháp và Luật này’. | Mở đầy đủ các đoạn 1.4–1.6 và 2.4–2.6 theo MS (không lược dấu …), thống nhất thuật ngữ Thánh định và Thánh tuệ. |
| `an4.2:3.1` | *Cutā patanti patitā,* | Sau khi chết họ rơi / Bị rơi họ tham ái / Do vậy họ trở lại / Một lần nữa tái sinh / Đã làm việc phải làm / Đã thích việc đáng thích / Người ấy được an lạc / Do an lạc đưa đến | Chết đi, rơi xuống, bị rơi, | Bám đúng 4 dòng kệ MS, không thêm cụm 'Một lần nữa tái sinh' không có trong gốc; bỏ ký tự U+00D0 (Đ); rammaṁ = điều đáng vui/khả ái. |

### AN 4.3 — Kinh Mất Gốc Thứ Nhất (*Paṭhamakhatasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.3:1.1` | *“Catūhi, bhikkhave, dhammehi samannāgato bālo abyatto asappuriso khataṁ upahataṁ attānaṁ par...* | —Tán thán, không tán thán, tín nhiệm, không tín nhiệm. ... như môt kẻ mất gốc | “Này các Tỷ-kheo, thành tựu bốn pháp, kẻ ngu, không thông hiểu, không phải bậc chân nhân, tự giữ bản thân mất gốc, bị thươ... | Lược câu tiêu đề phụ không có trong MS an4.3 và sửa lỗi đánh máy 'môt' (3 lần trong HTMC). |
| `an4.3:1.4` | *ananuvicca apariyogāhetvā vaṇṇārahassa avaṇṇaṁ bhāsati,* | Không có suy xét, không có cứu xét, không tán thán người đáng tán thán; | không xem xét, không thẩm sát, lại chê trách người đáng được khen ngợi, | avaṇṇaṁ bhāsati là chủ động nói lời chê trách/gièm pha, không phải chỉ im lặng 'không tán thán'. |
| `an4.3:1.5` | *ananuvicca apariyogāhetvā appasādanīye ṭhāne pasādaṁ upadaṁseti,* | tỏ bày sự tín nhiệm ở những chỗ không đáng tín nhiệm; ... bất tín nhiệm tại những chỗ đáng tín nhiệm. | không xem xét, không thẩm sát, lại bày tỏ niềm tin ở chỗ không đáng đặt niềm tin, | pasāda là niềm tin/tịnh tín và upadaṁseti là bày tỏ, biểu lộ (khác với EN Sujato dịch 'arouse faith'). |
| `an4.3:2.5` | *anuvicca pariyogāhetvā appasādanīye ṭhāne appasādaṁ upadaṁseti,* | Sau khi suy xét, sau khi cứu xét, tỏ bày sự tín nhiệm ở những chỗ đáng tín nhiệm; sau khi suy xét, sau khi cứu xét, tỏ bày sự tín nhiệm tại những chỗ đáng tín nhiệm. | sau khi xem xét, thẩm sát, bày tỏ sự bất tín ở chỗ không đáng đặt niềm tin, | Sửa lỗi nghiêm trọng ở HTMC lặp hai lần vế 'tín nhiệm ở chỗ đáng tín nhiệm', làm mất hoàn toàn chi thứ ba (bày tỏ sự bất tín ở chỗ không đáng đặt niềm tin). |
| `an4.3:4.3` | *Sabbassāpi sahāpi attanā,* | Cho tất cả mọi người / Và cả với riêng mình | Dẫu mất tất cả lẫn thân mình, | sabbassa nghĩa là toàn bộ tài sản/sở hữu (không phải 'tất cả mọi người' như HTMC); bám sát TM và EN Sujato. |
| `an4.3:4.5` | *Yo sugatesu manaṁ padosaye.* | *(không trích riêng)* | Khởi ác tâm với các bậc Thiện Thệ. | Đổi ‘Khởi tâm sân hận các bậc Thiện Thệ.’ → ‘Khởi ác tâm với các bậc Thiện Thệ.’ (F06 MODIFIED). |
| `an4.3:5.1` | *Sataṁ sahassānaṁ nirabbudānaṁ,* | Trải qua một trăm ngàn / Thời Nirabbudà | Một trăm ngàn nirabbuda, | Dịch sát số học MS 'một trăm ngàn nirabbuda' (không thêm chữ 'thời' như TM và bỏ dấu huyền sai 'Nirabbudà' của HTMC). |
| `an4.3:5.2` | *Chattiṁsatī pañca ca abbudāni;* | Và cộng ba mươi sáu / Với năm Abbudà | Cùng ba mươi sáu và năm abbuda; | Dịch sát số học MS 'ba mươi sáu và năm abbuda' (= 41 abbuda), sửa dấu sai 'Abbudà' của HTMC và khác cách nhân gộp của EN Sujato ('five hundred and thirty-six times a thousand times ten million years'). |

### AN 4.4 — Kinh Mất Gốc Thứ Hai (*Dutiyakhatasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.4:1.3` | *Mātari, bhikkhave, micchā paṭipajjamāno bālo abyatto asappuriso khataṁ upahataṁ attānaṁ pari...* | Tà hạnh đối với mẹ ... Chánh hạnh ... chơn chánh ... sinh đọa xứ | Này các Tỷ-kheo, hành xử sai trái đối với mẹ, kẻ ngu, không thông hiểu, không phải bậc chân nhân, tự giữ bản thân mất gốc,... | Mở đủ 1.3, 1.5, 2.3, 2.5 theo MS (chỉ giữ … cho …pe… ở 1.4, 2.4); chuẩn hóa chính tả toàn dân ('đúng đắn' thay 'chơn chánh', 'đọa ác xứ' thay 'sinh đọa xứ'). |

### AN 4.5 — Kinh Thuận Dòng (*Anusotasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.5:1.3` | *Anusotagāmī puggalo, paṭisotagāmī puggalo, ṭhitatto puggalo, tiṇṇo pāraṅgato thale tiṭṭhati ...* | đi nghịch dòng (sau đổi ngược dòng), tự đứng lại, bờ biên kia, hóa sinh | Hạng người đi thuận dòng, hạng người đi ngược dòng, hạng người trụ vững, và vị Bà-la-môn đã vượt qua, đến bờ bên kia, đứng... | Thống nhất 'ngược dòng' toàn bài, sửa typo 'bờ biên kia'→'bờ bên kia', 'hóa sinh'→'hóa sinh', và dịch ṭhitatto là 'tự đứng vững' (sát nghĩa kiên định, EN 'steadfast'). |
| `an4.5:5.2` | *Avītarāgā idha kāmabhogino;* | Không từ bỏ ly tham / Thọ hưởng các dục vọng | Chưa lìa tham, tại đời này hưởng dục lạc; | Sửa lỗi phủ định kép nghiêm trọng của HTMC: avītarāgā = chưa lìa tham (không phải 'không từ bỏ ly tham' = ngược hoàn toàn nghĩa gốc). |
| `an4.5:7.1` | *Yo ve kilesāni pahāya pañca,* | Năm phiền não kiết sử ... không còn bị thối thất ... tâm điều phục | Vị nào thật đã đoạn bỏ năm phiền não, | Không thêm 'kiết sử' vào kilesāni pañca; dịch chính xác aparihānadhammo = không thể thoái chuyển và cetovasippatto = đã tự tại tâm. |
| `an4.5:8.2` | *Vidhūpitā atthagatā na santi;* | Đã được quét, quạt sạch / Các pháp được chấm dứt | Đã bị thiêu rụi, chấm dứt, không còn hiện hữu; | Bám sát TM cho vidhūpitā atthagatā na santi (chú giải/truyền thống nghĩa là bị thiêu rụi/quét sạch; lưu ý EN Sujato dịch 'cleared them and ended them'). |

### AN 4.6 — Kinh Nghe Ít (*Appassutasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.6:0.2` | *1. Bhaṇḍagāmavagga* | I. Phẩm Bhandagana | 1. Phẩm Bhaṇḍagāma | Sửa lỗi thiếu dấu phụ và sai phụ âm cuối ('Bhandagana' → 'Bhaṇḍagāma') theo nguyên bản Mahāsaṅgīti và tiêu đề chuẩn đã khóa trong config.py (áp dụng chung cho an4.6–an4.10). |
| `an4.6:1.3` | *Appassuto sutena anupapanno,* | Nghe ít, điều đã được nghe không khởi lên | Người nghe ít, không thành tựu về điều đã nghe; | Bản MS ghi 'upapanno / anupapanno' (thành tựu / không thành tựu, tương xứng với sự nghe), không phải 'uppanna' (khởi lên). Dịch 'thành tựu với điều đã nghe' khớp với cặp kệ tassa sampajjate sutaṁ / nāssa sampajjate sutaṁ ở an4.6:6.4 và 7.4 (áp dụng nhất quán từ 1.3–4.5). |
| `an4.6:1.9` | *suttaṁ geyyaṁ veyyākaraṇaṁ gāthā udānaṁ itivuttakaṁ jātakaṁ abbhutadhammaṁ vedallaṁ.* | kinh: ứng tụng, ký thuyết, các Bài kệ, Cảm hứng ngữ, Như thị thuyết, Bổn sinh, Vị tằng hữu, Phương quảng. | kinh, ứng tụng, ký thuyết, kệ tụng, cảm hứng ngữ, như thị thuyết, bổn sinh, vị tằng hữu, phương quảng. | HTMC đặt dấu hai chấm sau 'kinh:' làm mất thế song song của chi phần thứ nhất (suttaṁ) trong 9 phần giáo pháp, đồng thời dùng phương ngữ dạng cũ của 'sinh'. Sửa thành đủ 9 chi phần ngăn cách bằng dấu phẩy và thống nhất 'bổn sinh' (áp dụng cho 1.9, 2.3, 3.3, 4.3). |
| `an4.6:2.4` | *So tassa appakassa sutassa atthamaññāya dhammamaññāya dhammānudhammappaṭipanno hoti.* | biết nghĩa, biết pháp, thực hành pháp đúng pháp. | Người ấy, đối với điều đã nghe ít ỏi ấy, biết rõ nghĩa, biết rõ pháp, thực hành pháp và tùy pháp. | Thống nhất cách dịch 'dhammānudhammappaṭipanno' là 'thực hành pháp và tùy pháp' xuyên suốt an4.6:1.10, 2.4, 3.4, 4.4 và an4.7 (HTMC dịch không nhất quán giữa 'pháp, tùy pháp' và 'pháp đúng pháp'). |
| `an4.6:6.4` | *tassa sampajjate sutaṁ.* | Về nghe không đầy đủ | Sự nghe của người được thành tựu. | Lỗi đảo ngược phủ định nghiêm trọng ở HTMC: câu Pāli khẳng định 'tassa sampajjate sutaṁ' (sự nghe của vị ấy được thành tựu nhờ khéo định trong giới), không có từ phủ định. |
| `an4.6:7.4` | *nāssa sampajjate sutaṁ.* | Về nghe được đầy đủ | Sự nghe của người chẳng thành tựu. | Lỗi đảo ngược phủ định nghiêm trọng ở HTMC: câu Pāli phủ định 'nāssa' (= na + assa) 'sampajjate sutaṁ' (sự nghe của vị ấy không thành tựu vì không định tĩnh trong giới). |
| `an4.6:9.3` | *Nekkhaṁ jambonadasseva,* | Như vàng cõi Diêm phù | Như nén vàng Diêm-phù, | Đổi 'Như đồng vàng Diêm-phù,' → 'Như nén vàng Diêm-phù,' tránh nhầm hợp kim đồng vàng và khớp dhp230:1 (F18 MODIFIED). |

### AN 4.7 — Kinh Làm Rạng Rỡ (*Sobhanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.7:1.1` | *“Cattārome, bhikkhave, viyattā vinītā visāradā bahussutā dhammadharā dhammānudhammappaṭipann...* | thông minh, được huấn luyện, không sợ hãi, nghe nhiều, trì pháp, thực hành pháp, tùy pháp, chói sáng tăng chúng. | “Này các Tỷ-kheo, bốn hạng người này thông đạt, được huấn luyện, tự tin, nghe nhiều, trì pháp, thực hành pháp và tùy pháp,... | Chuẩn hóa 'viyatta' → 'thông đạt', 'visārada' → 'tự tin' (phân biệt rõ với 'abhaya' = không sợ hãi), 'saṅghaṁ sobhenti' → 'làm rạng rỡ Tăng chúng' (đồng bộ với tiêu đề khóa 'Kinh Làm Rạng Rỡ'). |
| `an4.7:1.4` | *Bhikkhunī, bhikkhave, viyattā vinītā visāradā bahussutā dhammadharā dhammānudhammappaṭipannā...* | Tỷ-kheo-ni, này các Tỷ-kheo, … nam cư sĩ, này các Tỷ-kheo, … , nữ cư sĩ, này các Tỷ-kheo, thông minh, được huấn luyện, ... | Này các Tỷ-kheo, vị Tỷ-kheo-ni thông đạt, được huấn luyện, tự tin, nghe nhiều, trì pháp, thực hành pháp và tùy pháp, làm r... | Khôi phục trọn vẹn các câu đầy đủ ở an4.7:1.4, 1.5, 1.6 theo nguyên bản Bilara Mahāsaṅgīti (HTMC và EN Sujato đều tỉnh lược). |
| `an4.7:2.3` | *Dhammassa hoti anudhammacārī,* | Đối với chánh diệu pháp / Thực hành pháp tùy pháp (ký tự đầu 'Đối' trong bản số hóa là U+00D0) | Đối với pháp, thực hành tùy pháp, | Bỏ hai từ 'chánh diệu' không có mặt trong nguyên bản 'Dhammassa', đồng thời thay ký tự lỗi mã hóa U+00D0 trong bản số hóa HTMC bằng chữ 'Đ' chuẩn (U+0110). |

### AN 4.8 — Kinh Vô Sở Úy (*Vesārajjasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.8:1.1` | *“Cattārimāni, bhikkhave, tathāgatassa vesārajjāni, yehi vesārajjehi samannāgato tathāgato ās...* | rống tiếng con sư tử trong các hội chúng và chuyển pháp luân. | “Này các Tỷ-kheo, Như Lai có bốn vô sở úy này; thành tựu bốn vô sở úy ấy, Như Lai tự nhận địa vị ngưu vương, rống tiếng sư... | Phân biệt chính xác 'brahmacakkaṁ' (Phạm luân, ở 1.1 và 4.3) với 'dhammacakkaṁ' (Pháp luân, ở 6.1), đồng thời sửa 'tiếng con sư tử' thành 'tiếng sư tử'. |
| `an4.8:1.3` | *‘“Sammāsambuddhassa te paṭijānato ime dhammā anabhisambuddhā”ti tatra vata maṁ samaṇo vā brā...* | nếu có Bà-la-môn, Sa-môn, hay Thiên, Nhân, hay Ma vương, hay Phạm thiên, hay bất cứ ai ở đời buộc tội Ta đúng pháp như vậy; | Này các Tỷ-kheo, Ta không thấy có một cơ sở nào để một vị Sa-môn hay Bà-la-môn, vị trời, Ma vương, Phạm thiên, hay bất cứ ... | Sửa trật tự 'Sa-môn hay Bà-la-môn' theo MS, bỏ từ 'Nhân' dư không có trong Pāli ('devo vā'), sửa 'anabhisambuddhā' thành 'chưa chứng ngộ hoàn toàn' và phục hồi cấu trúc trích dẫn bằng ngoặc đơn cong ‘ ’ (áp dụng chung cho 1.3, 2.1, 3.1, 4.1). |
| `an4.8:3.1` | *‘“Ye kho pana te antarāyikā dhammā vuttā te paṭisevato nālaṁ antarāyāyā”ti tatra vata maṁ sa...* | *(không trích riêng)* | Này các Tỷ-kheo, Ta không thấy có một cơ sở nào để một vị Sa-môn hay Bà-la-môn, vị trời, Ma vương, Phạm thiên, hay bất cứ ... | Sửa lỗi HIGH đảo ngược chủ ngữ/sở thuộc cách 'te paṭisevato nālaṁ antarāyāya' → '‘Các pháp Ngài nói là chướng ngại pháp, đối với người thọ dụng chúng, chúng không đủ để gây chướng ngại.’' khớp mn12:25.1 và mn22:2.2 (F01 ACCEPTED). |
| `an4.8:4.1` | *‘“Yassa kho pana te atthāya dhammo desito so na niyyāti takkarassa sammā dukkhakkhayāyā”ti t...* | Pháp và mục đích mà Như Lai tuyên bố, không được Người chơn chánh thực hành đoạn diệt khổ đau. | Này các Tỷ-kheo, Ta không thấy có một cơ sở nào để một vị Sa-môn hay Bà-la-môn, vị trời, Ma vương, Phạm thiên, hay bất cứ ... | Sửa mệnh đề treo 'Mục đích mà vì đó...' → '‘Pháp mà Ngài thuyết giảng vì mục đích nào, thì pháp ấy không dẫn dắt người thực hành nó đến chỗ đoạn diệt khổ đau một cách chân chánh.’' khớp mn12:26.1 (F04 MODIFIED). |
| `an4.8:5.4` | *Visāradaṁ vādapathātivattaṁ.* | Các luận đàm được nói / Họ run sợ, sợ hãi | Đấng vô sở úy, vượt khỏi mọi lối tranh luận. | Lỗi hiểu ngược nghiêm trọng ở HTMC: 'Visāradaṁ vādapathātivattaṁ' ở biến cách đối cách số ít bổ nghĩa cho 'Tathāgataṁ' (đức Như Lai bậc vô sở úy, đã vượt khỏi mọi lối tranh luận), không phải chỉ các đối thủ run sợ. |

### AN 4.9 — Kinh Khát Ái Sinh Khởi (*Taṇhuppādasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.9:1.3` | *Cīvarahetu vā, bhikkhave, bhikkhuno taṇhā uppajjamānā uppajjati;* | Do nhận y áo, này các Tỷ-kheo, ái khi khởi lên, khởi lên nơi vị Tỷ-kheo, hay do nhận đồ ăn khất thực … hay do nhận sàng tọa … hay do nhận đây là hữu, đây là phi hữu | Hoặc vì y phục, này các Tỷ-kheo, mà khi khát ái sinh khởi thì khởi lên nơi vị Tỷ-kheo; | Dùng nguyên văn [TM] chuẩn hóa, khôi phục đủ cả bốn câu không tỉnh lược ở an4.9:1.3–1.6, đồng thời sửa nghĩa 'itibhavābhavahetu' ('vì nhân sinh hữu thế này hay thế khác' chứ không phải 'nhận đây là hữu, đây là phi hữu'). |
| `an4.9:3.4` | *Sato bhikkhu paribbaje”ti.* | An trú, không thất niệm / Vị ấy sống xuất gia. | Tỷ-kheo nên chánh niệm du hành.” | Dùng nguyên văn [TM] chuẩn hóa, bảo toàn thức nguyện cầu/khuyến khích của động từ 'paribbaje' ('nên du hành') và chính tả 'sinh' toàn bài. |

### AN 4.10 — Kinh Các Ách (*Yogasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.10:1.6` | *Tassa kāmānaṁ samudayañca atthaṅgamañca assādañca ādīnavañca nissaraṇañca yathābhūtaṁ appajā...* | dục não, dục chấp thủ, dục ái trong các dục xâm chiếm và tồn tại. | Đối với người không như thật rõ biết sự tập khởi, sự chấm dứt, vị ngọt, sự nguy hại và sự xuất ly của các dục, thì bất kỳ ... | Chuẩn hóa 'pariḷāha' → 'nhiệt não' (sự thiêu đốt), 'ajjhosāna' → 'đắm trước' (tránh lẫn với 'upādāna' = chấp thủ), và 'sānuseti' → 'đều ngủ ngầm' (tùy miên, thay vì 'xâm chiếm'). Áp dụng song song cho 1.6, 2.3, 3.3 và dạng phủ định 'sā nānuseti' ở 5.6, 6.3, 7.3. |
| `an4.10:1.8` | *Iti kāmayogo.* | (HTMC bỏ qua các câu đúc kết lũy tiến ở 1.8, 2.5, 3.5 và 5.8, 6.5, 7.5) | Như vậy là ách phược về dục. | Khôi phục đủ 6 câu đúc kết lũy tiến có mặt trong nguyên bản Bilara Mahāsaṅgīti (an4.10:1.8, 2.5, 3.5, 5.8, 6.5, 7.5) và khôi phục trọn chuỗi 5 yếu tố tại 4.3 và 8.3. |
| `an4.10:4.6` | *saṁyutto pāpakehi akusalehi dhammehi saṅkilesikehi ponobhavikehi sadarehi dukkhavipākehi āya...* | Bị trói buộc bởi các ác bất thiện pháp, các phiền não, các pháp bị tái sinh, phiền nhiễu, các quả khổ dị thục trong tương lai, bởi sinh già, chết, do vậy được gọi là không an ổn khỏi các ách. | bị trói buộc bởi các pháp ác, bất thiện, gây cấu nhiễm, đưa đến tái sinh, gây phiền muộn, có quả dị thục khổ, và dẫn đến s... | Sửa 'ponobhavikehi' ('đưa đến tái sinh', không phải bị động 'bị tái sinh'), gắn đúng 'āyatiṁ' vào 'jātijarāmaraṇikehi' ('dẫn đến sinh, già, chết trong tương lai'), sửa dạng cũ của 'sinh' → 'sinh', và đồng bộ 'ách phược' theo TM (tương ứng cho cả 8.6). |
| `an4.10:11.4` | *te ve yogātigā munī”ti.* | Họ vượt khỏi các ách | Chính những bậc Mâu-ni ấy vượt mọi ách.” | Khôi phục danh từ 'munī' (các bậc Mâu-ni) và nhấn mạnh 'te ve' (chính những ... ấy) bị lược bỏ trong bản HTMC. |
| `an4.10:11.6` | *Bhaṇḍagāmavaggo paṭhamo.* | (HTMC và EN Sujato đều bỏ qua kết kinh, kết phẩm và kệ Uddāna) | Phẩm Bhaṇḍagāma (Bhaṇḍagāmavagga) là phẩm thứ nhất. | Khôi phục trọn vẹn dòng kết kinh (an4.6:9.7, 4.7:3.7, 4.8:6.5, 4.9:3.5, 4.10:11.5), dòng kết phẩm (11.6) và trọn bài kệ Uddāna cuối Phẩm 1 (12.0–12.4) theo nguyên bản Mahāsaṅgīti. |
| `an4.10:12.1` | *Anubuddhaṁ papatitaṁ dve,* | *(không trích riêng)* | Giác Ngộ, Rơi Khỏi, rồi hai kinh | Sửa lỗi HIGH vắt dòng Uddāna 'dve / Khatā': 'Giác Ngộ, Rơi Khỏi, và hai kinh,' → 'Giác Ngộ, Rơi Khỏi, rồi hai kinh' nối liền sang 'Mất Gốc, Thuận Dòng là thứ năm;' ở 12.2 (F02 ACCEPTED). |

### AN 4.11 — Kinh Hành (*Carasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.11:1.3` | *carampi, bhikkhave, bhikkhu evaṁbhūto ‘anātāpī anottāpī satataṁ samitaṁ kusīto hīnavīriyo’ti...* | người không có nhiệt tình, không có xấu hổ, liên tục thường hằng biếng nhác, tinh tấn hạ liệt. | thì này các Tỷ-kheo, dù đang đi, vị Tỷ-kheo như vậy được gọi là ‘không nhiệt tâm, không biết sợ tội lỗi, thường xuyên và l... | Phân biệt rõ ottappa (sợ làm điều ác/tội lỗi) với hiri (tàm/xấu hổ); đổi 'nhiệt tình' sang thuật ngữ kinh điển 'nhiệt tâm' và dịch đúng 'evaṁbhūto' ('như vậy', tránh thêm 'có sở hành'). Áp dụng thống nhất cho 1.3–8.3. |
| `an4.11:2.1` | *Ṭhitassa cepi, bhikkhave, bhikkhuno uppajjati kāmavitakko vā byāpādavitakko vā vihiṁsāvitakk...* | nếu Tỷ-kheo khi đang đứng … khi đang ngồi … khi đang nằm, thức ... | Này các Tỷ-kheo, ngay cả khi một Tỷ-kheo đang đứng mà khởi lên dục tầm, sân tầm hay hại tầm, | Bản HTMC lược bằng dấu '…' cả ở chiều tiêu cực lẫn chiều tích cực; MS nêu đầy đủ cả 4 oai nghi. |
| `an4.11:9.4` | *pāpakaṁ gehanissitaṁ.* | *(không trích riêng)* | Xấu ác, gắn liền với đời sống tại gia. | Đổi 'Bất thiện, hệ lụy đến đời sống tại gia.' → 'Xấu ác, gắn liền với đời sống tại gia.' (F06 ACCEPTED). |
| `an4.11:10.1` | *Kummaggappaṭipanno so,* | Thực hành theo ác đạo / Mờ ám bởi si mê | Người ấy bước vào đường tà, | Kummagga là con đường sai lạc/đường tà (tránh nhầm với ác đạo/ác thú duggati); phục hồi tân ngữ số nhiều 'mohaneyyesu' (những điều gây si mê) bị HTMC lược. |
| `an4.11:11.4` | *Vitakkūpasame rato;* | Điều phục được tâm tư / Yêu thích tầm chỉ tịnh | Vui thích sự lắng dịu của tầm tư; | Khử ký tự Eth (U+00D0) và bám sát vitakkūpasame (sự lắng dịu của tầm tư), đồng bộ với vitakkaṁ samayitvāna (11.3). |

### AN 4.12 — Kinh Giới (*Sīlasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.12:0.3` | *Sīlasutta* | 4.12. Chế Ngự | Kinh Giới (Sīlasutta) | Bản HTMC đặt trùng tiêu đề 'Chế Ngự' với an4.14; chuẩn hóa theo config.py và nguyên đề Pāli MS Sīlasutta. |
| `an4.12:1.1` | *“Sampannasīlā, bhikkhave, viharatha sampannapātimokkhā, pātimokkhasaṁvarasaṁvutā viharatha ā...* | giới bổn Pàtimokkha ... Đã sống đầy đủ giới | “Này các Tỷ-kheo, hãy sống đầy đủ giới hạnh, đầy đủ giới bổn Pātimokkha, hãy sống thu thúc với sự phòng hộ của giới bổn Pā... | Chuẩn hóa dấu phụ Pāli MS 'Pātimokkha' (thay dấu huyền 'à'), khử ký tự Eth (U+00D0) và đồng bộ [TM] an4.12:1.2. |
| `an4.12:2.1` | *Carato cepi, bhikkhave, bhikkhuno abhijjhābyāpādo vigato hoti, thinamiddhaṁ … uddhaccakukkuc...* | tham, sân, si được từ bỏ, hôn trầm thụy miên, trạo hối, nghi được từ bỏ ... thân được khinh an, không có cuồng nhiệt | Này các Tỷ-kheo, nếu một Tỷ-kheo khi đang đi mà tham và sân đã không còn, hôn trầm thụy miên … trạo hối … nghi đã được đoạ... | Sửa lỗi nghiêm trọng trong HTMC: MS chỉ có 'abhijjhābyāpādo' (tham và sân — hai triền cái đầu trong năm triền cái), không có 'si' (moha). Bảo toàn dấu lược '…' theo MS; sửa 'không có cuồng nhiệt' thành 'không bị kích động' (asāraddha); sửa 'nằm thức' ở 5.1 thành 'đang nằm mà còn thức'; đồng bộ nhất tâm (không dùng dạng cũ của 'nhất'). Áp dụng cho 2.1–5.1. |
| `an4.12:7.2` | *yāvatājagatogati;* | Bất cứ sinh thú nào / Ở tại thế giới này | Cho đến cùng tận phạm vi thế giới; | Khử phương ngữ dạng cũ của 'sinh' và dịch đúng thành ngữ 'yāvatā jagato gati' (đến tận cùng phạm vi/vận hành của thế giới) thay vì hiểu 'gati' thành 'sinh thú'. |
| `an4.12:8.1` | *Cetosamathasāmīciṁ,* | Tâm chỉ tịnh chánh hạnh | Học tập pháp hành đúng đắn đưa đến an tịnh tâm, | Dịch sát nghĩa 'sāmīci' (đường lối/cách thực hành đúng đắn) liên kết mạch lạc với 'sikkhamānaṁ' ở 8.2. |

### AN 4.13 — Kinh Chánh Cần (*Padhānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.13:1.3` | *Idha, bhikkhave, bhikkhu anuppannānaṁ pāpakānaṁ akusalānaṁ dhammānaṁ anuppādāya chandaṁ jane...* | chưa sinh không được sinh khởi, khởi lên ý muốn, cố gắng, tinh tấn, sách tấn, trì tâm; | Ở đây, này các Tỷ-kheo, để các pháp ác, bất thiện chưa sinh không sinh khởi, vị Tỷ-kheo phát khởi ý muốn, nỗ lực, khởi phá... | Bản HTMC dùng phương ngữ dạng cũ của 'sinh' và gộp thiếu động từ thứ 5 'padahati' (kiên trì phấn đấu); phục hồi đủ 5 động từ theo [TM] cho cả 1.3–1.6. |
| `an4.13:1.6` | *uppannānaṁ kusalānaṁ dhammānaṁ ṭhitiyā asammosāya bhiyyobhāvāya vepullāya bhāvanāya pāripūri...* | *(không trích riêng)* | để các pháp thiện đã sinh được an trú, không mai một, tăng trưởng, dồi dào, tu tập và viên mãn, vị ấy phát khởi ý muốn, nỗ... | Đổi 'không quên mất, tăng trưởng, quảng đại,' → 'không mai một, tăng trưởng, dồi dào,' (F12 ACCEPTED). |
| `an4.13:2.1` | *Sammappadhānā māradheyyābhibhūtā,* | Sợ hãi về sinh tử / Hoan hỷ ly dục vọng / Chúng thắng Ma, Ma quân / Mọi lực namuci | Nhờ chánh cần, họ chinh phục lãnh địa Ma vương, | Khử phương ngữ dạng cũ của 'sinh', chuẩn hóa 'Ma vương' và viết hoa 'Namuci', phục hồi ý 'anejā' (bất động) bị HTMC bỏ sót, sửa 'ly dục vọng' (không có trong MS, gốc là 'tusitā' = an vui/mãn nguyện). |

### AN 4.14 — Kinh Thu Thúc (*Saṁvarasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.14:0.3` | *Saṁvarasutta* | 4.14. Chế Ngự | Kinh Thu Thúc (Saṁvarasutta) | Chuẩn hóa theo config.py ('Kinh Thu Thúc') và giữ nhất quán 'thu thúc' cho 'saṁvara' xuyên suốt an4.14 (1.3, 1.4, 1.6, 1.12, 1.13, 5.1). |
| `an4.14:1.6` | *Yatvādhikaraṇamenaṁ cakkhundriyaṁ asaṁvutaṁ viharantaṁ abhijjhādomanassā pāpakā akusalā dham...* | tham ái ưu bi ... thâm cảm xúc | Nếu vì nguyên nhân nào mà khi vị ấy sống không thu thúc nhãn căn, các pháp ác, bất thiện là tham lam và ưu phiền có thể tu... | Sửa lỗi dịch 'abhijjhādomanassā' thành 'tham ái ưu bi' (gốc là tham lam và ưu phiền, không phải 'bi ai'), đồng thời sửa lỗi đánh máy 'thâm cảm xúc' thành 'thân xúc chạm xúc trần' (1.10) và đồng bộ 'thu thúc' cho nhãn căn (1.6) lẫn ý căn (1.12). |
| `an4.14:4.2` | *Idha, bhikkhave, bhikkhu uppannaṁ bhaddakaṁ samādhinimittaṁ anurakkhati aṭṭhikasaññaṁ puḷava...* | định tướng hiền thiện đã sinh, tướng bộ xương, tướng trùng ăn, tướng bầm xanh, tướng đầy ứ, mủ nồng, tướng nứt nẻ, tướng phồng trướng. | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo hộ trì định tướng tốt đẹp đã sinh: tưởng bộ xương, tưởng xác trùng ăn, tưởng xác bầm xa... | Khử phương ngữ dạng cũ của 'sinh' và lược bỏ tướng thứ 6 'tướng đầy ứ, mủ nồng' (vipubbaka) bị HTMC thêm vào ngoài nguyên bản MS (chỉ có đúng 5 tưởng). |

### AN 4.15 — Kinh Thi Thiết (*Paññattisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.15:1.3` | *Etadaggaṁ, bhikkhave, attabhāvīnaṁ yadidaṁ—* | Tối thượng trong những kẻ có tự ngã, này các Tỷ-kheo, tức là Ràhu, A-tu-la vương. | Tối thượng trong các chúng sinh có thân tướng, này các Tỷ-kheo, tức là— | Attabhāva ở đây chỉ thân hình/tự thể (thân tướng to lớn của Rāhu), tránh dịch 'có tự ngã' dễ gây nhầm với 'attā'. Chuẩn hóa dấu phụ Pāli MS 'Rāhu', 'Mandhātā' (thay Ràhu/Ràhù/Mandhàtà) và giữ dấu gạch ngang dài '—' đúng MS ở 1.3, 1.5, 1.7. |
| `an4.15:2.3` | *Māro ādhipateyyānaṁ,* | Màrà là tối thượng / Giữa những bậc uy quyền | Ma vương tối thượng giữa các bậc quyền uy, | Sửa lỗi gõ sai tên 'Màrà' trong HTMC; chuẩn hóa 'Ma vương' theo từ điển khóa cứng và dịch chính xác 'yasasā' (danh tiếng/vinh quang) cùng 'jalaṁ' (phân từ của jalati = chói sáng). |

### AN 4.16 — Kinh Trí Tế Nhị (*Sokhummasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.16:1.9` | *Saññāsokhummena samannāgato hoti paramena;* | Vị ấy thành tựu trí tế nhị đối với tưởng … | Vị ấy thành tựu trí tế nhị tối thượng đối với tưởng; | Bản HTMC lược bằng dấu '…', còn MS viết đầy đủ cả ba câu đối với tưởng như sắc, thọ và các hành. |
| `an4.16:2.5` | *Saṅkhāre parato ñatvā,* | Biết các hành biến khác / Là không, không là ngã | Biết rõ các hành là xa lạ, | Sửa lỗi dịch sai nghiêm trọng trong HTMC: 'dukkhato' là 'là khổ đau' (không phải 'là không'/suññato); 'parato' là 'là xa lạ/khác biệt' (không phải 'biến khác'/vipariṇāma); chuẩn hóa 'tự ngã' (attā) theo từ điển khóa cứng. |
| `an4.16:3.1` | *Sa ve sammaddaso bhikkhu,* | *(không trích riêng)* | Vị Tỷ-kheo ấy quả là bậc thấy chân chánh, | Đổi 'Vị Tỷ-kheo ấy thật thấy chân chánh,' → 'Vị Tỷ-kheo ấy quả là bậc thấy chân chánh,' (F20 ACCEPTED). |

### AN 4.17 — Kinh Thiên Vị Thứ Nhất (*Paṭhamaagatisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.17:0.3` | *Paṭhamaagatisutta* | 4.17. Sinh Thú Không Nên Đi | Kinh Thiên Vị Thứ Nhất (Paṭhamaagatisutta) | Bản HTMC nhầm 'agati' (lối đi sai trái/thiên vị) thành 'sinh thú' (gati/tái sinh), đồng thời dùng dạng cũ của 'sinh' và ký tự Eth (U+00D0). Chuẩn hóa theo config.py và sửa đồng bộ 'lối đi thiên vị' trong 1.1, 1.3, 1.4. |
| `an4.17:2.1` | *Chandā dosā bhayā mohā,* | Bới sợ hãi si mê ... Như trăng trong thời tối. | Vì dục, sân, sợ hãi hay si, | Sửa lỗi đánh máy 'Bới' (thành 'Bởi'/theo [TM] 'Vì dục, sân, sợ hãi hay si'); dịch rõ 'nihīyati' (bị suy giảm) và 'kāḷapakkheva candimā' (như vầng trăng trong tuần trăng khuyết). |

### AN 4.18 — Kinh Thiên Vị Thứ Hai (*Dutiyaagatisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.18:0.3` | *Dutiyaagatisutta* | 4.18. Sinh Thú Nên Đi | Kinh Thiên Vị Thứ Hai (Dutiyaagatisutta) | Sửa lỗi từ nguyên nghiêm trọng (agati là lối đi sai lệch/thiên vị, không phải 'sinh thú'), chuẩn hóa chính tả bỏ dạng cũ của 'sinh' và chữ Đ sai mã (U+00D0), khớp tiêu đề khóa cứng trong config.py. |

### AN 4.20 — Kinh Người Phân Phát Thức Ăn (*Bhattuddesakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.20:0.3` | *Bhattuddesakasutta* | 4.20. Người Đầu Bếp | Kinh Người Phân Phát Thức Ăn (Bhattuddesakasutta) | Bhattuddesaka là vị được giao phận sự phân phát/chỉ định phần ăn trong Tăng đoàn (không phải người nấu ăn/đầu bếp); chuẩn hóa ký tự Đ và khớp config.py. |
| `an4.20:4.2` | *Tasmā hi te sappurisā pasaṁsiyā;* | *(không trích riêng)* | Bởi vậy, những bậc chân nhân ấy đáng tán thán, | Bổ sung đại từ 'ấy' cho 'te' ('những bậc chân nhân ấy đáng tán thán,') khớp cặp tương ứng 'te ... ye' (F12 ACCEPTED). |
| `an4.20:5.3` | *Sokhummaṁ tayo agatī,* | *(không trích riêng)* | Sự Tế Nhị, ba kinh Thiên Vị, | Đổi 'Trí Tế Nhị, ba kinh Thiên Vị,' → 'Sự Tế Nhị, ba kinh Thiên Vị,' bỏ danh từ chêm thêm không có trong 'Sokhummaṁ' (F05 ACCEPTED). |

### AN 4.21 — Kinh Tại Uruvelā Thứ Nhất (*Paṭhamauruvelasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.21:2.1` | *“Ekamidāhaṁ, bhikkhave, samayaṁ uruvelāyaṁ viharāmi najjā nerañjarāya tīre ajapālanigrodhe p...* | Uruvelà trên bờ sông Neranjarà, dưới cây bàng ajapàla, khi mới thành Chánh giác | “Một thời, này các Tỷ-kheo, Ta trú tại Uruvelā, trên bờ sông Nerañjarā, dưới cây đa của người chăn dê (Ajapāla), khi mới t... | Sửa dấu phụ Pāli (Uruvelā, Nerañjarā), hiệu đính nigrodha là cây đa (Ficus benghalensis, không phải cây bàng) và dịch nghĩa ajapāla. |
| `an4.21:2.3` | *‘dukkhaṁ kho agāravo viharati appatisso.* | Thật là khó khăn, sống không cung kính, không vâng lời | ‘Sống không tôn kính, không vâng phục thật là khổ. | Dịch sát dukkhaṁ là 'khổ' thay vì làm nhẹ thành 'khó khăn'. |
| `an4.21:8.3` | *‘evametaṁ, bhagavā, evametaṁ, sugata.* | “Như vậy là phải, bạch Thế Tôn! Như vậy là phải, bạch Thiện Thệ! | ‘Thật đúng như vậy, bạch Thế Tôn! Thật đúng như vậy, bạch Thiện Thệ! | Giữ câu [TM] nhưng đổi dấu mở ngoặc kép sang ngoặc đơn để lồng đúng trong lời tường thuật trực tiếp của Thế Tôn (cân bằng dấu ngoặc 0/0). |
| `an4.21:9.4` | *bahūnaṁ sokanāsano.* | Đoàn sầu muộn nhiều người. | đấng diệt trừ sầu muộn cho số đông. | Sửa lỗi OCR/chính tả 'Đoàn' (trong bản gốc chứa ký tự sai mã U+00D0 và sai nghĩa hoàn toàn của sokanāsano = diệt trừ sầu muộn). |
| `an4.21:11.2` | *mahattamabhikaṅkhatā;* | Ước vọng làm đại nhân | và khát khao sự vĩ đại; | Đồng bộ [TM] và nhất quán với mahattena (sự vĩ đại) ở câu an4.21:12.4. |

### AN 4.22 — Kinh Tại Uruvelā Thứ Hai (*Dutiyauruvelasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.22:1.1` | *“Ekamidāhaṁ, bhikkhave, samayaṁ uruvelāyaṁ viharāmi najjā nerañjarāya tīre ajapālanigrodhe p...* | Uruvelà, trên bờ sống Neranjarà, dưới cây bàng Nigrodha | “Một thời, này các Tỷ-kheo, Ta trú tại Uruvelā, trên bờ sông Nerañjarā, dưới cây đa của người chăn dê (Ajapāla), khi mới t... | Sửa lỗi đánh máy 'bờ sống', chuẩn hóa dấu phụ Pāli, bổ sung ajapāla bị lược và sửa nigrodha thành cây đa. |
| `an4.22:1.4` | *‘sutaṁ netaṁ, bho gotama:* | *(không trích riêng)* | ‘Thưa tôn giả Gotama, chúng tôi có nghe điều này: | Đổi 'chúng tôi nghe như vầy:' → 'chúng tôi có nghe điều này:' khớp 'sutaṁ netaṁ' = 'no + etaṁ' và ghi chú dương tính giả Gate 1 vào known_gate_false_positives (F06 ACCEPTED). |
| `an4.22:3.1` | *Daharo cepi, bhikkhave, hoti yuvā susukāḷakeso bhadrena yobbanena samannāgato paṭhamena vayasā.* | *(không trích riêng)* | Này các Tỷ-kheo, dù một người còn trẻ tuổi, thanh niên tóc đen nhánh, đang tràn đầy tuổi thanh xuân đẹp đẽ, ở vào giai đoạ... | Bỏ liên từ chêm thêm 'Ngược lại,' ở đầu câu (F11 ACCEPTED). |
| `an4.22:4.4` | *Bahussuto hoti sutadharo sutasannicayo, ye te dhammā ādikalyāṇā majjhekalyāṇā pariyosānakaly...* | *(không trích riêng)* | Vị ấy là người nghe nhiều, ghi nhớ điều đã nghe, tích lũy điều đã nghe. Những pháp sơ thiện, trung thiện, hậu thiện, tuyên... | Chuyển cụm 'có nghĩa có văn,' sang sau 'đời sống Phạm hạnh' theo đúng hòa hợp đối cách số ít Pāli (F01 ACCEPTED). |
| `an4.22:5.1` | *Yo uddhatena cittena,* | Ai với tâm cống cao | Người mang tâm trạo cử, | Uddhata = trạo cử, bất an, dao động (không phải unnata = cống cao, ngạo mạn). |
| `an4.22:5.4` | *asaddhammarato mago;* | *(không trích riêng)* | con thú đắm say phi Chánh pháp; | Đổi 'như cầm thú không ưa Chánh pháp;' → 'con thú đắm say phi Chánh pháp;' khớp [asaddhamma]-rato và ẩn dụ trực tiếp 'mago' (F02 ACCEPTED). |
| `an4.22:6.3` | *Saññato dhīro dhammesu,* | Đối với tất cả pháp | bậc trí thu thúc trong các pháp, | Bám sát gốc dhammesu (không tự thêm 'tất cả', vốn chỉ xuất hiện ở sabbadhammānaṁ câu 7.1). |

### AN 4.23 — Kinh Thế Giới (*Lokasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.23:0.2` | *3. Uruvelavagga* | III. Phẩm Uruvelà | 3. Phẩm Uruvelā (Uruvelavagga) | Sửa dấu huyền 'à' thành trường âm Pāli chuẩn 'ā' và thống nhất nhãn phẩm theo config.py. |
| `an4.23:1.1` | *“Loko, bhikkhave, tathāgatena abhisambuddho.* | chánh đẳng giác | “Này các Tỷ-kheo, thế giới đã được Như Lai giác ngộ trọn vẹn. | Phân biệt abhisambuddha (giác ngộ/thấu hiểu hoàn toàn) với danh hiệu sammāsambuddha (Chánh Đẳng Giác), tránh đọc gượng ở dạng vị ngữ bị động trong an4.23:1.1–1.7. |
| `an4.23:1.6` | *Lokanirodho tathāgatassa sacchikato.* | Thế giới đoạn diệt được Như Lai giác ngộ. | Sự đoạn diệt của thế giới đã được Như Lai chứng ngộ. | Bản cũ dịch sacchikato là 'giác ngộ', trùng với abhisambuddho; đúng từ nguyên phải là 'chứng ngộ' (trực tiếp chứng đắc). |
| `an4.23:3.1` | *Yañca, bhikkhave, rattiṁ tathāgato anuttaraṁ sammāsambodhiṁ abhisambujjhati yañca rattiṁ anu...* | nhập Niết-bàn | Này các Tỷ-kheo, từ đêm Như Lai chứng ngộ vô thượng Chánh Đẳng Giác cho đến đêm Như Lai nhập Vô dư y Niết-bàn giới, trong ... | Đổi 'nói, nói lên hay tuyên thuyết' → 'thuyết, nói ra hay chỉ rõ' (F16 ACCEPTED). |
| `an4.23:4.2` | *Iti yathāvādī tathākārī, yathākārī tathāvādī.* | *(không trích riêng)* | Như vậy, nói thế nào làm thế ấy, làm thế nào nói thế ấy. | Đổi 'Như vậy, vì nói thế nào làm thế ấy, làm thế nào nói thế ấy,' → 'Như vậy, nói thế nào làm thế ấy, làm thế nào nói thế ấy.' khớp dấu chấm MS (F08 MODIFIED). |
| `an4.23:5.1` | *Sadevake, bhikkhave, loke samārake sabrahmake sassamaṇabrāhmaṇiyā pajāya sadevamanussāya tat...* | toàn tri, toàn kiến | Này các Tỷ-kheo, trong thế giới gồm cả chư Thiên, Ma vương và Phạm thiên, trong quần chúng gồm cả các Sa-môn, Bà-la-môn, c... | Đổi 'bậc thấy rõ đích thực' → 'bậc chắc chắn thấy rõ' sát aññadatthu daso (F06 ACCEPTED). |
| `an4.23:7.3` | *Phuṭṭha’ssa paramā santi,* | Cảm thọ tối thắng tịnh | Ngài đã chạm tới sự an tịnh tối thượng, | Phuṭṭha là quá khứ phân từ của phusati (chạm tới, đạt đến), không phải vedanā (cảm thọ). |
| `an4.23:8.3` | *Sabbakammakkhayaṁ patto,* | Đạt diện tận mọi nghiệp | Đã đạt đến sự diệt tận mọi nghiệp, | Sửa lỗi đánh máy 'diện tận' thành 'diệt tận', sửa 'Đ' (U+00D0) thành 'Đ' (U+0110) và dùng TM chuẩn. |
| `an4.23:8.4` | *vimutto upadhisaṅkhaye.* | Giải thoát diệt sinh y | Giải thoát trong sự đoạn diệt mọi sinh y. | Chuẩn hóa chính tả toàn dân dạng phương ngữ cũ bằng 'sinh' theo Hiến pháp v1.1.0-LOCKED và dùng TM. |
| `an4.23:9.3` | *Sadevakassa lokassa,* | *(không trích riêng)* | Cho thế gian gồm cả chư Thiên, | Đổi 'Giữa thế gian gồm cả chư Thiên,' → 'Cho thế gian gồm cả chư Thiên,' đúng tặng cách vị lợi đối lập 12.3 (F09 ACCEPTED). |
| `an4.23:9.4` | *brahmacakkaṁ pavattayī.* | Chuyển bánh xe pháp luân | Đã vận chuyển Phạm luân. | Nguyên bản là brahmacakkaṁ (Phạm luân / bánh xe tối thượng), không phải dhammacakkaṁ (Pháp luân); bản cũ còn lặp nghĩa 'bánh xe ... luân'. |
| `an4.23:10.4` | *mahantaṁ vītasāradaṁ.* | Vĩ đại không sinh hữu | Bậc vĩ đại, không còn sợ hãi. | Vītasārada nghĩa là hết rụt rè/sợ hãi (tương ứng 12.2), bản cũ nhầm sang 'không sinh hữu' và dùng dạng cũ của 'sinh'. |
| `an4.23:11.1` | *Danto damayataṁ seṭṭho,* | Trong người được điều phục ... Những người được an tịnh ... Những người được giải thoát ... Những người được vượt qua | ‘Đã tự điều phục, tối thượng trong các bậc điều phục người, | Các phân từ damayataṁ, samayataṁ, mocayataṁ, tārayataṁ ở an4.23:11.1–11.4 mang nghĩa khiến sai/chủ động (những bậc giúp người điều phục, an tịnh, giải thoát, vượt qua), bản cũ dịch thành bị động; áp dụng trọn bộ TM 11.1–11.4. |
| `an4.23:12.1` | *Iti hetaṁ namassanti,* | Như vậy họ lễ Ngài | Như vậy, họ cùng đảnh lễ | Hiệu chỉnh nhẹ TM ('chư Thiên') thành 'họ' vì câu kệ nối tiếp an4.23:10.1 đề cập cả chư Thiên lẫn loài người (devā manussā ca). |
| `an4.23:12.4` | *natthi me paṭipuggalo”ti.* | Không ai được bằng ngài. | Chẳng có ai sánh ngang với Ta.” | Bám sát nguyên bản Mahāsaṅgīti dùng đại từ ngôi thứ nhất 'me' (của Ta), khác với bản dịch ngôi thứ ba theo dị bản 'te' ở HT. Minh Châu và EN Sujato. |

### AN 4.24 — Kinh Vườn Kāḷaka (*Kāḷakārāmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.24:0.3` | *Kāḷakārāmasutta* | 4.24. Kàlaka | Kinh Vườn Kāḷaka (Kāḷakārāmasutta) | Sửa dấu phụ 'Kàlaka' thành 'Kāḷaka' chuẩn Pāli MS và áp dụng tiêu đề khóa config.py. |
| `an4.24:1.1` | *Ekaṁ samayaṁ bhagavā sākete viharati kāḷakārāme.* | trú ở Sàketa, tại khu vườn Kàlaka | Một thời, Thế Tôn trú tại Sāketa, ở vườn Kāḷaka. | Sửa dấu huyền số hóa sai thành dấu phụ Pāli MS chuẩn (Sāketa, Kāḷaka). |
| `an4.24:3.2` | *Taṁ tathāgatassa viditaṁ, taṁ tathāgato na upaṭṭhāsi.* | Tất cả đều được Như Lai biết đến. Như Lai không có dựng đứng lên | Điều ấy Như Lai đã biết rõ, nhưng Như Lai không nương dựa vào điều ấy. | Chuyển cụm tối nghĩa 'không có dựng đứng lên' sang nghĩa rõ ràng sát na upaṭṭhāsi (không dựa vào/không lập chỗ đứng chấp trước). |
| `an4.24:4.1` | *Yaṁ, bhikkhave, sadevakassa lokassa samārakassa sabrahmakassa sassamaṇabrāhmaṇiyā pajāya sad...* | nếu Ta nói rằng: “Ta biết tất cả, cái gì trong toàn thế giới … được thấy, được ý tư sát”. Như vậy, là có nói láo trong ta. | Này các Tỷ-kheo, bất cứ điều gì đối với thế giới gồm cả chư Thiên, Ma vương và Phạm thiên, cùng quần chúng gồm cả các Sa-m... | Lỗi nghiêm trọng ở bản cũ: bỏ mất chữ phủ định 'na' trong 'na jānāmi', đảo ngược hoàn toàn ý nghĩa câu kinh. |
| `an4.24:6.1` | *Yaṁ, bhikkhave …pe… tamahaṁ neva jānāmi na na jānāmīti vadeyyaṁ, taṁ mamassa kali.* | Như vậy là có nói láo trong Ta. Như vậy có lỗi trong Ta. | Này các Tỷ-kheo, bất cứ điều gì … nếu Ta nói: ‘Ta không biết và cũng không phải là không biết điều ấy’, thì đó sẽ là lỗi l... | Bỏ câu thêm 'Như vậy là có nói láo trong Ta' không có trong Pāli MS; chỉ giữ 'taṁ mamassa kali' (lỗi lầm của Ta). |
| `an4.24:8.3` | *Na tesu tādī sayasaṁvutesu,* | Giữa những người thấy vậy / Ta không phải như vậy / Những điều chúng tuyên bố / Dầu là thật hay láo / Ta không xem tối hậu | Giữa những người tự thu thúc theo ý riêng ấy, | Khôi phục ngôi thứ ba 'tādī' (bậc Như Như) và nghĩa sayasaṁvutesu (tự khép kín trong chấp kiến), không đổi thành ngôi thứ nhất 'Ta'. |
| `an4.24:9.1` | *Etañca sallaṁ paṭikacca disvā,* | Ta trong thời đã qua / Thấy được mũi tên này | Đã thấy trước mũi tên này, | Paṭikacca nghĩa là 'trước đó, từ trước', không mang nghĩa tự thuật 'Ta trong thời đã qua'. |
| `an4.24:9.3` | *Jānāmi passāmi tatheva etaṁ,* | Ta biết và Ta thấy / Các đức Phật Như Lai / Không tham đắm như vậy. | Rằng ‘ta biết, ta thấy, chính là như vậy’; | Bám sát TM và cú pháp Pāli: đây là lời chấp kiến của thế gian bị bám víu ở 9.2, đối lập với bậc Như Lai không chấp trước ở 9.4. |

### AN 4.25 — Kinh Phạm Hạnh (*Brahmacariyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.25:1.1` | *“Nayidaṁ, bhikkhave, brahmacariyaṁ vussati janakuhanatthaṁ, na janalapanatthaṁ, na lābhasakk...* | không vì mục đính mơn trớn quần chúng | “Này các Tỷ-kheo, đời sống Phạm hạnh này không được sống để lừa dối người đời, không để phỉnh nịnh người đời, không vì lợi... | Sửa lỗi chính tả 'mục đính' ở bản cũ và trau chuốt câu văn đúng trật tự Pāli MS. |
| `an4.25:2.2` | *brahmacariyaṁ anītihaṁ;* | Tránh xa lời nói suông | Đời sống Phạm hạnh không dựa trên lời truyền khẩu, | Anītiha nghĩa là không dựa vào truyền thuyết/truyền khẩu (iti-ha), không phải 'nói suông'; dùng đúng TM. |

### AN 4.26 — Kinh Kẻ Lừa Dối (*Kuhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.26:1.1` | *“Ye te, bhikkhave, bhikkhū kuhā thaddhā lapā siṅgī unnaḷā asamāhitā, na me te, bhikkhave, bh...* | lừa dối cứng đầu, lắm mồm lắm miệng, hoang dâm, hỗn hào, không có định tĩnh | “Này các Tỷ-kheo, những vị Tỷ-kheo nào giả dối, cứng đầu, nịnh hót, phô trương, kiêu căng và không định tĩnh, này các Tỷ-k... | Sửa lỗi dịch sai nghiêm trọng 'siṅgī' thành 'hoang dâm' (cũng lặp ở câu kệ 2.1); nghĩa đúng là phô trương, làm dáng, giả tạo (khoe sừng kiêu mạn); đồng thời đồng bộ 'lapā' với TM ('nịnh hót'). |

### AN 4.27 — Kinh Biết Đủ (*Santuṭṭhisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.27:1.6` | *Pūtimuttaṁ, bhikkhave, bhesajjānaṁ appañca sulabhañca, tañca anavajjaṁ.* | nước đái quỉ | Này các Tỷ-kheo, trong các loại dược phẩm, nước tiểu bò lên men là nhỏ mọn, dễ tìm và không lỗi lầm. | Pūtimutta là nước tiểu bò/gia súc lên men dùng làm thuốc truyền thống, không phải 'nước đái quỉ'. |
| `an4.27:2.1` | *Anavajjena tuṭṭhassa,* | *(không trích riêng)* | Với người biết đủ điều không lỗi lầm, | Đổi 'Với người biết đủ cùng những điều không lỗi lầm,' → 'Với người biết đủ điều không lỗi lầm,' (F12 ACCEPTED). |

### AN 4.28 — Kinh Thánh Chủng (*Ariyavaṁsasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.28:0.3` | *Ariyavaṁsasutta* | 4.28. Truyền Thống. | Kinh Thánh Chủng (Ariyavaṁsasutta) | Áp dụng tiêu đề khóa trong config.py kèm tên Pāli đủ dấu phụ. |
| `an4.28:1.5` | *Yo hi tattha dakkho analaso sampajāno patissato, ayaṁ vuccati, bhikkhave, bhikkhu porāṇe agg...* | khôn khéo (thiện xảo), không có thụ động, tỉnh giác, chánh niệm | Ai ở nơi đó tháo vát, không biếng nhác, tỉnh giác và chánh niệm, này các Tỷ-kheo, vị Tỷ-kheo ấy được gọi là người đứng vữn... | Analaso nghĩa chính xác là 'không biếng nhác' (chuyên cần), không phải 'không có thụ động'; bỏ chú giải ngoặc đơn của bản cũ. |
| `an4.28:2.1` | *Puna caparaṁ, bhikkhave, bhikkhu santuṭṭho hoti itarītarena piṇḍapātena, itarītarapiṇḍapātas...* | Bản cũ lặp đoạn đồ ăn khất thực hai lần (một đoạn bị lược '…', một đoạn chép đầy đủ). | Lại nữa, này các Tỷ-kheo, vị Tỷ-kheo biết đủ với bất cứ loại đồ ăn khất thực nào, tán thán sự biết đủ với bất cứ loại đồ ă... | Khử đoạn trùng lặp do lỗi biên tập cũ và dịch đầy đủ 1–1 theo Pāli MS (kể cả an4.28:2.1–3.3). |
| `an4.28:6.1` | *Nārati sahati dhīraṁ,* | Hoan hỷ không nhiếp phục / Không nhiếp phục bậc trí | Sự bất mãn không thắng phục được bậc sáng suốt, | Nārati tách là na + arati (bất mãn/không ưa thích), bản cũ đọc nhầm thành rati (hoan hỷ) làm đảo ngược nghĩa câu kệ 6.1–6.2. |
| `an4.28:7.2` | *panuṇṇaṁ ko nivāraye;* | Trừ khử và ngăn chặn | Đã xua tan hết thảy, ai ngăn nổi? | Đổi 'Kẻ đã xua tan phiền não, ai ngăn nổi?' → 'Đã xua tan hết thảy, ai ngăn nổi?' (F01 MODIFIED). |
| `an4.28:7.4` | *ko taṁ ninditumarahati;* | Ai xứng đáng cất giữ? | Ai xứng chê vị ấy? | Nindituṁ nghĩa là 'chê trách, chỉ trích', bản cũ dịch nhầm hoàn toàn thành 'cất giữ'; dùng đúng TM chuẩn. |

### AN 4.29 — Kinh Pháp Cú (*Dhammapadasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.29:1.3` | *Anabhijjhā, bhikkhave, dhammapadaṁ aggaññaṁ rattaññaṁ vaṁsaññaṁ porāṇaṁ asaṅkiṇṇaṁ asaṅkiṇṇa...* | Bản cũ lược bằng '…' cả bốn mục và lặp chữ 'này các Tỷ-kheo, này các Tỷ-kheo' ở mục thứ hai. | Này các Tỷ-kheo, không tham dục là pháp cú vốn tối sơ, lâu đời, thuộc dòng truyền thừa, cổ xưa, không pha tạp, từ trước ch... | Phục hồi đầy đủ không lược ở cả bốn phân đoạn an4.29:1.3, 2.1, 3.1, 4.1 đúng nguyên bản Pāli MS và sửa lỗi lặp chữ. |

### AN 4.30 — Kinh Các Du Sĩ (*Paribbājakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.30:0.2` | *3. Uruvelavagga* | III. Phẩm Uruvelà | 3. Phẩm Uruvelā (Uruvelavagga) | Sửa dấu huyền 'à' thành trường âm Pāli chuẩn 'ā' và thống nhất nhãn phẩm theo config.py. |
| `an4.30:0.3` | *Paribbājakasutta* | 4.30. Các Du Sĩ | Kinh Các Du Sĩ (Paribbājakasutta) | Chuẩn hóa tiêu đề bài kinh kèm tên Pāli Mahāsaṅgīti theo config.py. |
| `an4.30:1.1` | *Ekaṁ samayaṁ bhagavā rājagahe viharati gijjhakūṭe pabbate.* | Ràjagaha (Vương Xá), tại núi Gijihakùta (Linh Thứu) | Một thời, Thế Tôn trú tại thành Vương Xá, trên núi Linh Thứu (Gijjhakūṭa). | Sửa lỗi đánh máy 'Gijihakùta' thiếu 'h' và sai dấu phụ Pāli, áp dụng TM chuẩn. |
| `an4.30:1.2` | *Tena kho pana samayena sambahulā abhiññātā abhiññātā paribbājakā sippinikātīre paribbājakārā...* | bờ sông Sappini, như các du sĩ Annabhàra, Varadhara, Sakuludàyi | Lúc bấy giờ, nhiều vị du sĩ rất nổi tiếng trú tại khu vườn du sĩ bên bờ sông Sippinikā (Sippinikātīra), như là Annabhāra, ... | Giữ nguyên dị bản Pāli Mahāsaṅgīti 'Sippinikātīra' thay vì 'Sappini' và khôi phục dấu phụ macron Pāli cho Annabhāra, Sakuludāyī. |
| `an4.30:1.3` | *Atha kho bhagavā sāyanhasamayaṁ paṭisallānā vuṭṭhito yena sippinikātīraṁ paribbājakārāmo ten...* | bờ sông Sappini ... các du sĩ ngoại đạo ấy | Rồi vào buổi chiều, Thế Tôn rời chỗ thiền tịnh, đi đến khu vườn du sĩ bên bờ sông Sippinikā (Sippinikātīra). Sau khi đến, ... | Thống nhất địa danh MS 'Sippinikātīra' và dịch sát 'te paribbājake' không thêm 'ngoại đạo'. |
| `an4.30:2.1` | *“Cattārimāni, paribbājakā, dhammapadāni aggaññāni rattaññāni vaṁsaññāni porāṇāni asaṅkiṇṇāni...* | được biết là tối sơ*… (giống như kinh số 29...)* | “Này các du sĩ, có bốn pháp cú này vốn tối sơ, lâu đời, thuộc dòng truyền thừa, cổ xưa, không pha tạp, từ trước chưa từng ... | Bản HTMC lược bỏ và dẫn chiếu về kinh 29; khôi phục đầy đủ công thức Pāli thống nhất với an4.29. |
| `an4.30:2.3` | *Anabhijjhā, paribbājakā, dhammapadaṁ aggaññaṁ rattaññaṁ vaṁsaññaṁ porāṇaṁ asaṅkiṇṇaṁ asaṅkiṇ...* | (lược bỏ toàn bộ mục liệt kê không tham dục) | Không tham dục, này các du sĩ, là pháp cú vốn tối sơ, lâu đời, thuộc dòng truyền thừa, cổ xưa, không pha tạp, từ trước chư... | Khôi phục phân đoạn bị HTMC lược bỏ hoàn toàn. |
| `an4.30:2.4` | *Abyāpādo, paribbājakā, dhammapadaṁ …pe… sammāsati, paribbājakā, dhammapadaṁ …pe… sammāsamādh...* | (lược bỏ toàn bộ mục liệt kê không sân, chánh niệm, chánh định) | Không sân hận, này các du sĩ, là pháp cú … chánh niệm, này các du sĩ, là pháp cú … chánh định, này các du sĩ, là pháp cú v... | Khôi phục đầy đủ 3 pháp cú còn lại bám sát ký hiệu '…pe…' trong MS Pāli. |
| `an4.30:3.2` | *‘ahametaṁ anabhijjhaṁ dhammapadaṁ paccakkhāya abhijjhāluṁ kāmesu tibbasārāgaṁ samaṇaṁ vā brā...* | dầu cho vị này có tự chứng được pháp cú không tham này; tuy vậy vị ấy vẫn có lòng tham... | ‘Tôi sẽ bác bỏ pháp cú không tham dục này và công nhận một Sa-môn hay Bà-la-môn vốn tham lam, tham đắm mãnh liệt đối với c... | Sửa lỗi dịch sai nghiêm trọng: paccakkhāya là tuyệt đối phân từ của paṭi+ā+khā ('bác bỏ/từ bỏ'), hoàn toàn ngược nghĩa với 'tự chứng được'. Đồng thời sửa 'Đ' (U+00D0). |
| `an4.30:3.4` | *So vata, paribbājakā, anabhijjhaṁ dhammapadaṁ paccakkhāya abhijjhāluṁ kāmesu tibbasārāgaṁ sa...* | rằng một Sa-môn hay Bà-la-môn như vậy đã tự mình chứng được pháp cú không tham sẽ được nêu rõ là có lòng tham... | Này các du sĩ, sự kiện rằng người ấy bác bỏ pháp cú không tham dục rồi công nhận một Sa-môn hay Bà-la-môn vốn tham lam, th... | Sửa lỗi hiểu ngược chủ ngữ 'so' và từ nguyên 'paccakkhāya' (bác bỏ, không phải tự chứng). |
| `an4.30:4.2` | *‘ahametaṁ abyāpādaṁ dhammapadaṁ paccakkhāya byāpannacittaṁ paduṭṭhamanasaṅkappaṁ samaṇaṁ vā ...* | dầu cho vị này có tự chứng được pháp cú không sân này, tuy vậy, tâm của vị ấy vẫn có sân... | ‘Tôi sẽ bác bỏ pháp cú không sân hận này và công nhận một Sa-môn hay Bà-la-môn có tâm sân hận, ý niệm ác độc’, thì về điều... | Sửa lỗi dịch sai paccakkhāya ('tự chứng' → 'bác bỏ') và ký tự 'Đ' (U+00D0). |
| `an4.30:4.4` | *So vata, paribbājakā, abyāpādaṁ dhammapadaṁ paccakkhāya byāpannacittaṁ paduṭṭhamanasaṅkappaṁ...* | rằng một Sa-môn hay Bà-la-môn đã tự mình chứng được pháp cú không sân này... | Này các du sĩ, sự kiện rằng người ấy bác bỏ pháp cú không sân hận rồi công nhận một Sa-môn hay Bà-la-môn có tâm sân hận, ý... | Sửa lỗi dịch sai paccakkhāya và chủ ngữ. |
| `an4.30:5.2` | *‘ahametaṁ sammāsatiṁ dhammapadaṁ paccakkhāya muṭṭhassatiṁ asampajānaṁ samaṇaṁ vā brāhmaṇaṁ v...* | dầu cho vị này có tự chứng được pháp cú chánh niệm này, tuy vậy, tâm của vị ấy vẫn thất niệm... | ‘Tôi sẽ bác bỏ pháp cú chánh niệm này và công nhận một Sa-môn hay Bà-la-môn thất niệm, không tỉnh giác’, thì về điều ấy, T... | Sửa lỗi dịch sai paccakkhāya ('tự chứng' → 'bác bỏ') và ký tự 'Đ' (U+00D0). |
| `an4.30:5.4` | *So vata, paribbājakā, sammāsatiṁ dhammapadaṁ paccakkhāya muṭṭhassatiṁ asampajānaṁ samaṇaṁ vā...* | rằng một Sa-môn hay Bà-la-môn, đã tự mình chứng được pháp cú chánh niệm... | Này các du sĩ, sự kiện rằng người ấy bác bỏ pháp cú chánh niệm rồi công nhận một Sa-môn hay Bà-la-môn thất niệm, không tỉn... | Sửa lỗi dịch sai paccakkhāya và chủ ngữ. |
| `an4.30:6.2` | *‘ahametaṁ sammāsamādhiṁ dhammapadaṁ paccakkhāya asamāhitaṁ vibbhantacittaṁ samaṇaṁ vā brāhma...* | dầu cho vị này có tự chứng được pháp cú chánh định này, tuy vậy vị ấy vẫn không định tĩnh... | ‘Tôi sẽ bác bỏ pháp cú chánh định này và công nhận một Sa-môn hay Bà-la-môn không định tĩnh, tâm dao động’, thì về điều ấy... | Sửa lỗi dịch sai paccakkhāya ('tự chứng' → 'bác bỏ') và ký tự 'Đ' (U+00D0). |
| `an4.30:6.4` | *So vata, paribbājakā, sammāsamādhiṁ dhammapadaṁ paccakkhāya asamāhitaṁ vibbhantacittaṁ samaṇ...* | rằng một Sa-môn hay Bà-la-môn đã tự mình chứng được pháp cú chánh định... | Này các du sĩ, sự kiện rằng người ấy bác bỏ pháp cú chánh định rồi công nhận một Sa-môn hay Bà-la-môn không định tĩnh, tâm... | Sửa lỗi dịch sai paccakkhāya và chủ ngữ. |
| `an4.30:7.3` | *Anabhijjhañce bhavaṁ dhammapadaṁ garahati paṭikkosati, ye ca hi abhijjhālū kāmesu tibbasārāg...* | các vị ấy cần phải được Tôn giả đảnh lễ, các vị ấy cần phải được Tôn giả tán thán | Nếu Tôn giả chỉ trích, bài xích pháp cú không tham dục, thì những Sa-môn và Bà-la-môn vốn tham lam, tham đắm mãnh liệt đối... | Dịch sát nghĩa tính từ pujja ('đáng được tôn kính') thay vì 'đảnh lễ'. |
| `an4.30:7.4` | *Abyāpādañce bhavaṁ dhammapadaṁ garahati paṭikkosati, ye ca hi byāpannacittā paduṭṭhamanasaṅk...* | Nếu Tôn giả chỉ trích pháp cú không sân.. | Nếu Tôn giả chỉ trích, bài xích pháp cú không sân hận, thì những Sa-môn và Bà-la-môn có tâm sân hận, ý niệm ác độc phải là... | Khôi phục trọn vẹn vế câu bị HTMC lược bỏ bằng dấu chấm lửng. |
| `an4.30:7.5` | *Sammāsatiñce bhavaṁ dhammapadaṁ garahati paṭikkosati, ye ca hi muṭṭhassatī asampajānā samaṇa...* | chỉ trích pháp cú chánh niệm… | Nếu Tôn giả chỉ trích, bài xích pháp cú chánh niệm, thì những Sa-môn và Bà-la-môn thất niệm, không tỉnh giác phải là những... | Khôi phục trọn vẹn vế câu bị HTMC lược bỏ bằng dấu chấm lửng. |
| `an4.30:8.2` | *Yepi te, paribbājakā, ahesuṁ ukkalā vassabhaññā ahetukavādā akiriyavādā natthikavādā, tepi i...* | các dân chúng ở Ukkala và dân chúng Vassà, dân chúng Bhannà theo vô nhân luận, theo vô tác luận, theo hư vô luận | Này các du sĩ, ngay cả những vị Vassa và Bhañña xưa ở xứ Ukkala, vốn theo vô nhân luận, vô tác luận và vô hữu luận, họ cũn... | Thêm mốc quá khứ “xưa” và “đã” khớp aorist ahesuṁ và amaññiṁsu (F08 ACCEPTED). |
| `an4.30:8.4` | *Nindābyārosanaupārambhabhayāti.* | *(không trích riêng)* | Vì sợ bị quở trách, chuốc lấy phẫn nộ và bị vạch lỗi. | Đổi “bị chọc giận” → “chuốc lấy phẫn nộ” sát √ruṣ của byārosana (F02 MODIFIED). |
| `an4.30:9.4` | *appamattoti vuccatī”ti.* | Được gọi không phóng dật. | Gọi người không phóng dật.” | Sửa ký tự 'Đ' (U+00D0) thành chữ Việt chuẩn, đồng bộ nhịp kệ ngũ ngôn và đóng dấu ngoặc kép. |
| `an4.30:9.6` | *Uruvelavaggo tatiyo.* | (bị lược bỏ) | Phẩm Uruvelā là phẩm thứ ba. | Khôi phục dòng kết thúc Phẩm 3 Uruvelavagga theo MS Pāli và thống nhất định dạng an4.20:4.8. |
| `an4.30:10.1` | *Dve uruvelā loko kāḷako,* | (bị lược bỏ toàn bộ bài kệ Uddāna) | Hai kinh Uruvelā, Thế Giới, Vườn Kāḷaka, | Khôi phục trọn vẹn kệ tóm tắt Phẩm 3 (Uddāna, an4.30:10.0–10.4) theo MS Pāli. |

### AN 4.31 — Kinh Bánh Xe (*Cakkasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.31:0.2` | *4. Cakkavagga* | IV. Phẩm Bánh Xe | 4. Phẩm Bánh Xe (Cakkavagga) | Thống nhất nhãn phẩm mở đầu Phẩm 4 kèm tên Pāli MS theo config.py. |
| `an4.31:0.3` | *Cakkasutta* | 4.31. Bánh Xe. | Kinh Bánh Xe (Cakkasutta) | Chuẩn hóa tiêu đề bài kinh kèm tên Pāli MS theo config.py. |
| `an4.31:1.1` | *“Cattārimāni, bhikkhave, cakkāni, yehi samannāgatānaṁ devamanussānaṁ catucakkaṁ vattati, yeh...* | loài nguời | “Này các Tỷ-kheo, có bốn bánh xe này. Khi chư Thiên và loài người thành tựu bốn bánh xe ấy, cỗ xe bốn bánh của họ lăn bánh... | Sửa lỗi đánh máy dấu thanh 'nguời' thành 'người'. |
| `an4.31:1.3` | *Patirūpadesavāso, sappurisāvassayo, attasammāpaṇidhi, pubbe ca katapuññatā—* | thân cận các bậc Chân nhân, tự nguyện chân chánh | Sống ở trú xứ thích hợp, nương tựa các bậc chân nhân, tự lập nguyện chân chánh, và đã làm phước đức từ trước— | Dịch sát nghĩa avassaya ('chỗ nương tựa') và attasammāpaṇidhi ('tự đặt mình vào chí hướng/lập nguyện chân chánh'). |
| `an4.31:2.5` | *Dhaññaṁ dhanaṁ yaso kitti,* | *(không trích riêng)* | Lúa, của, danh vọng, tiếng tốt, | Đổi “Lúa gạo, tài sản, danh, tiếng,” → “Lúa, của, danh vọng, tiếng tốt,” giữ 6 chữ và đồng bộ an4.34:7.4 (F09 MODIFIED). |
| `an4.31:2.6` | *sukhañcetaṁdhivattatī”ti.* | Được đưa đến đầy đủ. | An lạc đều tìm đến người.” | Sửa ký tự 'Đ' (U+00D0), dịch sát động từ adhivattati ('tìm đến/đổ dồn đến') và đóng ngoặc kép. |

### AN 4.32 — Kinh Nhiếp Pháp (*Saṅgahasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.32:0.3` | *Saṅgahasutta* | 4.32. Nhiếp Pháp | Kinh Nhiếp Pháp (Saṅgahasutta) | Chuẩn hóa tiêu đề bài kinh kèm tên Pāli MS 'Saṅgahasutta' theo config.py. |
| `an4.32:1.3` | *Dānaṁ, peyyavajjaṁ, atthacariyā, samānattatā—* | (HTMC chuyển thành bài kệ 4 dòng 'Bố thí và ái ngữ / Lợi hành và đồng sự / Hỡi các vị Tỷ-kheo / Đây là bốn nhiếp pháp') | Bố thí, ái ngữ, lợi hành, đồng sự— | MS Pāli là văn xuôi liệt kê 4 nhiếp pháp kèm gạch ngang dài, không có bài kệ 4 dòng như bản HTMC. |
| `an4.32:2.6` | *rathassāṇīva yāyato.* | Như đỉnh đầu trục xe | Như chốt trục xe lăn. | Sửa nghĩa từ rathassāṇi ('chốt giữ trục xe', linchpin) chứ không phải 'đỉnh đầu trục xe'; áp dụng TM chuẩn. |
| `an4.32:4.2` | *samavekkhanti paṇḍitā;* | Đồng đẳng nhìn nhiếp pháp | Bậc trí khéo suy xét; | samavekkhanti (sam-ava-ikkhati) nghĩa là 'xem xét kỹ, suy xét thấu đáo', không phải 'nhìn đồng đẳng'; đồng thời sửa 'Đ' (U+00D0). |

### AN 4.33 — Kinh Sư Tử (*Sīhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.33:0.3` | *Sīhasutta* | 4.33. Con Sư Tử | Kinh Sư Tử (Sīhasutta) | Chuẩn hóa tiêu đề bài kinh kèm tên Pāli MS theo config.py. |
| `an4.33:1.2` | *Āsayā nikkhamitvā vijambhati.* | duỗi thân mình và chân | Ra khỏi hang rồi, nó vươn mình. | Dịch sát vijambhati ('vươn mình'), không tự ý thêm 'và chân' vốn không có trong Pāli MS. |
| `an4.33:1.6` | *Ye kho pana te, bhikkhave, tiracchānagatā pāṇā sīhassa migarañño nadato saddaṁ suṇanti, te y...* | thuộc loại bàng sinh | Và này các Tỷ-kheo, những chúng sinh thuộc loài bàng sinh nghe tiếng rống của con sư tử, vua các loài thú, phần lớn chúng ... | Chuẩn hóa chính tả toàn dân dạng cũ của 'sinh' → 'sinh'. |
| `an4.33:1.8` | *Yepi te, bhikkhave, rañño nāgā gāmanigamarājadhānīsu daḷhehi varattehi bandhanehi baddhā, te...* | các loài voi chúa ở tại làng, thị trấn hay thành phố | Này các Tỷ-kheo, ngay cả những con voi của nhà vua, bị cột bằng dây da bền chắc tại các làng mạc, thị trấn và kinh đô, cũn... | Khôi phục hô ngữ khóa cứng bhikkhave: “Này các Tỷ-kheo, ngay cả những con voi của nhà vua,” (F04 ACCEPTED). |
| `an4.33:2.2` | *‘iti sakkāyo, iti sakkāyasamudayo, iti sakkāyanirodho, iti sakkāyanirodhagāminī paṭipadā’ti.* | Đây là thân, đây là thân tập khởi, đây là thân đoạn diệt, đây là con đường đưa đến thân diệt | ‘Như vậy là hữu thân, như vậy là sự tập khởi của hữu thân, như vậy là sự đoạn diệt hữu thân, như vậy là con đường đưa đến ... | Dịch chuẩn thuật ngữ sakkāya là 'hữu thân' (đồng bộ TM trong bài kệ) và sửa 'Đ' (U+00D0). |
| `an4.33:2.4` | *‘aniccā vata kira, bho, mayaṁ samānā niccamhāti amaññimha;* | Chúng ta là vô thường, này chư Tôn giả, nhưng chúng ta nghĩ là chúng ta thường còn. | ‘Ôi, hóa ra chúng ta vốn vô thường, vậy mà này chư vị, chúng ta lại từng nghĩ mình thường còn; | Bổ sung sắc thái thán từ 'vata kira' (ôi, hóa ra) và thì quá khứ 'amaññimha' (từng nghĩ). |
| `an4.33:2.8` | *Evaṁ mahiddhiko kho, bhikkhave, tathāgato sadevakassa lokassa, evaṁ mahesakkho evaṁ mahānubh...* | Thế Tôn thuyết giảng như vậy. Thuyết giảng như vậy xong, bậc Đạo Sư lại nói thêm: | Này các Tỷ-kheo, Như Lai có thần lực lớn lao như thế, đại uy thế như thế, đại uy lực như thế đối với thế gian gồm cả chư T... | Bản MS Pāli chuyển trực tiếp từ an4.33:2.8 sang bài kệ an4.33:3.1, không có câu dẫn văn xuôi này. |
| `an4.33:4.1` | *Sakkāyañca nirodhañca,* | Sự đoạn diệt thân uẩn, Sự hiện hữu thân uẩn, Và đường Thánh tám ngành | Hữu thân và sự diệt, | Sửa đúng thứ tự Pāli, dùng 'hữu thân' thay vì 'thân uẩn', áp dụng thuật ngữ khóa 'Thánh đạo Tám ngành' và TM chuẩn. |
| `an4.33:5.3` | *Bhītā santāsamāpāduṁ,* | Sinh khiếp đảm sợ hãi | Rơi vào sợ hãi, khiếp đảm, | Loại bỏ phương ngữ dạng cũ của 'sinh' và áp dụng TM chuẩn. |
| `an4.33:5.4` | *sīhassevitare migā.* | Như thú thấy sư tử | Như thú khác trước sư tử. | Nguyên bản Pāli không có động từ 'thấy'; dịch sát ý so sánh 'sīhassa eva itare migā'. |
| `an4.33:6.4` | *vippamuttassa tādino”ti.* | Khi nghe lời Ứng Cúng, Được giải thoát như vậy. | Đã giải thoát, bất động.” | vippamuttassa tādino ở sở hữu cách bổ nghĩa cho arahato ('bậc A-la-hán đã giải thoát, bất động'), không phải vị ngữ chỉ chư Thiên. Đồng thời sửa 'Đ' và thống nhất 'A-la-hán'. |

### AN 4.34 — Kinh Tín Tâm Tối Thượng (*Aggappasādasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.34:0.3` | *Aggappasādasutta* | 4.34. Các Lòng Tin | Kinh Tín Tâm Tối Thượng (Aggappasādasutta) | Chuẩn hóa tiêu đề bài kinh kèm tên Pāli MS 'Aggappasādasutta' theo config.py. |
| `an4.34:1.3` | *Yāvatā, bhikkhave, sattā apadā vā dvipadā vā catuppadā vā bahuppadā vā rūpino vā arūpino vā ...* | các loại hữu tình ... Thế Tôn, bậc A-la-hán, Chánh Đẳng Giác | Này các Tỷ-kheo, trong tất cả các loài chúng sinh, dù không chân, hai chân, bốn chân hay nhiều chân; có sắc hay không có s... | Pāli dùng 'tathāgato' phải dịch là 'Như Lai' (không phải 'Thế Tôn' theo từ điển khóa); sửa 'Đ' và áp dụng TM chuẩn. |
| `an4.34:3.1` | *Yāvatā, bhikkhave, dhammā saṅkhatā vā asaṅkhatā vā, virāgo tesaṁ aggamakkhāyati, yadidaṁ mad...* | sự nhổ lên tham ái, sự chặt đứt tái sinh, sự đoạn diệt tham ái, sự ly tham đoạn diệt, Niết-bàn | Này các Tỷ-kheo, trong tất cả các pháp hữu vi hay vô vi, pháp ly tham được tuyên thuyết là tối thắng trong các pháp ấy, tứ... | Sửa phương ngữ 'tái sinh' và dịch chuẩn vaṭṭupacchedo là 'chặt đứt vòng luân hồi', phân biệt ālayasamugghāto ('nhổ sạch chấp trước') với taṇhākkhayo ('đoạn tận tham ái'), tách rõ 'virāgo, nirodho'. |
| `an4.34:4.1` | *Yāvatā, bhikkhave, saṅghā vā gaṇā vā, tathāgatasāvakasaṅgho tesaṁ aggamakkhāyati, yadidaṁ ca...* | đáng được cung kính, đáng được tôn trọng, đáng được cúng dường, đáng được chắp tay | Này các Tỷ-kheo, trong tất cả các giáo đoàn hay hội chúng, Tăng chúng đệ tử của Như Lai được tuyên thuyết là tối thắng tro... | Dịch chuẩn pāhuneyyo ('xứng đáng được đón tiếp tôn quý'), dakkhiṇeyyo ('xứng đáng nhận vật bố thí') theo TM chuẩn. |
| `an4.34:7.4` | *yaso kitti sukhaṁ balaṁ.* | Dung sắc và danh văn, Tối thượng về an lạc, Tối thượng về sức mạnh | Danh vọng, tiếng tốt, lạc và lực. | Tách rõ hai danh từ yaso ('danh vọng') và kitti ('tiếng tốt') theo TM chuẩn. |
| `an4.34:8.2` | *aggadhammasamāhito;* | Pháp tối thượng chánh định | Định tâm nơi Chánh pháp tối thắng; | aggadhammasamāhito nghĩa là 'định tâm/an trú nơi Chánh pháp tối thắng', không phải cụm danh từ 'pháp tối thượng chánh định'. |
| `an4.34:8.3` | *Devabhūto manusso vā,* | *(không trích riêng)* | Dù thành vị trời hay con người, | Đổi “Dù làm chư Thiên hay loài người,” → “Dù thành vị trời hay con người,” khớp số ít devabhūto manusso vā (F18 MODIFIED). |
| `an4.34:8.4` | *aggappatto pamodatī”ti.* | Đạt được hỷ tối thượng. | Đạt đến tối thắng, hằng hoan hỷ.” | Sửa ký tự 'Đ' (U+00D0), dịch sát 'aggappatto pamodati' ('đạt đến tối thắng, hằng hoan hỷ') theo TM chuẩn và đóng ngoặc kép. |

### AN 4.35 — Kinh Vassakāra (*Vassakārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.35:0.2` | *4. Cakkavagga* | IV. Phẩm Bánh Xe | 4. Phẩm Bánh Xe (Cakkavagga) | Thống nhất nhãn phẩm kèm tên Pāli chuẩn theo config.py. |
| `an4.35:0.3` | *Vassakārasutta* | 4.35. Vassakàra | Kinh Vassakāra (Vassakārasutta) | Sửa dấu huyền 'à' thành trường âm Pāli chuẩn 'ā' và dùng tiêu đề chuẩn đã khóa trong config.py. |
| `an4.35:1.1` | *Ekaṁ samayaṁ bhagavā rājagahe viharati veḷuvane kalandakanivāpe.* | Ràjagaha (Vương Xá), tại Veluvanna (Trúc Lâm) | Một thời, Thế Tôn trú tại thành Vương Xá, trong Trúc Lâm, tại chỗ nuôi dưỡng loài sóc. | Dùng bản dịch TM chuẩn; bản HTMC sai dấu 'Ràjagaha' và sai chính tả 'Veluvanna' (Pāli chuẩn là Veḷuvana). |
| `an4.35:1.3` | *Sammodanīyaṁ kathaṁ sāraṇīyaṁ vītisāretvā ekamantaṁ nisīdi. Ekamantaṁ nisinno kho vassakāro ...* | những lời chào đón hỏi thăm thân hữu ... Bà-la-môn Vassakàra | Sau khi trao đổi những lời chào hỏi thân hữu đáng ghi nhớ, ông ngồi xuống một bên. Ngồi xuống một bên rồi, đại thần Bà-la-... | Bổ sung 'sāraṇīyaṁ' (đáng ghi nhớ) và 'magadhamahāmatto' (đại thần nước Ma-kiệt-đà) bị lược ở câu sau bản HTMC; áp dụng TM. |
| `an4.35:2.1` | *“Catūhi kho mayaṁ, bho gotama, dhammehi samannāgataṁ mahāpaññaṁ mahāpurisaṁ paññāpema.* | bậc Đại tuệ, là bậc Đại nhân | “Thưa Tôn giả Gotama, chúng tôi tuyên bố người thành tựu bốn pháp là bậc đại tuệ, bậc đại nhân. | Thay chữ 'Đ' (U+00D0) bằng 'Đ' (U+0110) và chuẩn hóa viết hoa thông thường xuyên suốt an4.35. |
| `an4.35:2.3` | *Idha, bho gotama, bahussuto hoti tassa tasseva sutajātassa* | được nghe điều gì, điều gì | Ở đây, thưa Tôn giả Gotama, vị ấy nghe nhiều trong đủ mọi lĩnh vực học hỏi, | Bản cũ dịch gượng và thiếu nghĩa của sutajāta (các ngành/loại học hỏi đa dạng). |
| `an4.35:2.5` | *Satimā kho pana hoti cirakatampi cirabhāsitampi saritā anussaritā* | có chánh niệm, ức niệm nhớ đến | Vị ấy có niệm, nhớ lại và ức niệm được những điều đã làm từ lâu, đã nói từ lâu; | Nguyên bản là satimā (không phải sammāsati) khi mô tả tiêu chuẩn thế gian của Vassakāra; giữ rõ cả saritā và anussaritā. |
| `an4.35:2.8` | *Sace me, bho gotama, anumoditabbaṁ anumodatu me bhavaṁ gotamo;* | Nếu Tôn giả Gotama nghĩ con đáng được tùy hỷ, mong Tôn giả Gotama hãy tùy hỷ con! | Thưa Tôn giả Gotama, nếu lời của tôi đáng tán thành, xin Tôn giả Gotama hãy tán thành; | Vassakāra dùng 'bho gotama' và 'me/mayaṁ' (xưng tôi/chúng tôi, không xưng con); đối lập anumodati/paṭikkosati trong đối thoại nghĩa là tán thành/bác bỏ. |
| `an4.35:3.4` | *Idha, brāhmaṇa, bahujanahitāya paṭipanno hoti bahujanasukhāya;* | hướng đến hạnh phúc cho nhiều người, hướng đến an lạc cho nhiều người | Ở đây, này Bà-la-môn, vị ấy thực hành vì lợi ích cho số đông, vì an lạc cho số đông; | Phân biệt chuẩn hita (lợi ích) và sukha (an lạc). |
| `an4.35:5.1` | *“Addhā kho tyāhaṁ, brāhmaṇa, āsajja upanīya vācā bhāsitā.* | Thật vậy, này Bà-la-môn, lời tuyên bố của Ông là một thách thức cho Ta | “Quả thật, này Bà-la-môn, ông đã nói ra những lời đường đột và dồn ép Ta. | Dịch sát cả hai phân từ āsajja (đường đột/xâm lấn) và upanīya (áp sát/dồn ép). |
| `an4.35:6.1` | *Yo vedi sabbasattānaṁ,* | mọi chúng sinh | Bậc đã thấu rõ cho hết thảy chúng sinh | Chuẩn hóa chính tả toàn dân dạng phương ngữ cũ bằng 'sinh' theo Hiến pháp v1.1.0-LOCKED. |
| `an4.35:6.4` | *ñāyaṁ dhammaṁ pakāsayi;* | Tuyên bố về chánh lý, Tuyên bố về Chánh pháp | Là Chánh pháp thuộc chánh lý Ngài đã tuyên thuyết; | Trong Pāli MS, ñāyaṁ bổ nghĩa trực tiếp cho dhammaṁ chứ không phải hai tân ngữ tách rời. |

### AN 4.36 — Kinh Doṇa (*Doṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.36:0.3` | *Doṇasutta* | 4.36. Tùy Thuộc Thế Giới | Kinh Doṇa (Doṇasutta) | Bản HTMC đặt sai tiêu đề bài kinh; đổi sang tiêu đề chuẩn đã khóa 'Kinh Doṇa'. |
| `an4.36:1.1` | *Ekaṁ samayaṁ bhagavā antarā ca ukkaṭṭhaṁ antarā ca setabyaṁ addhānamaggappaṭipanno hoti.* | Ukkatthà và Setabbya | Một thời, Thế Tôn đang đi trên đường xa giữa Ukkaṭṭhā và Setabyā. | Sửa chính tả và dấu phụ Pāli MS (ṭṭh, ā, một chữ b trong Setabyā). |
| `an4.36:1.2` | *Doṇopi sudaṁ brāhmaṇo antarā ca ukkaṭṭhaṁ antarā ca setabyaṁ addhānamaggappaṭipanno hoti.* | Dona | Bà-la-môn Doṇa cũng đang đi trên đường xa giữa Ukkaṭṭhā và Setabyā. | Giữ dấu phụ retroflex 'ṇ' đúng nguyên bản Pāli MS. |
| `an4.36:1.3` | *Addasā kho doṇo brāhmaṇo bhagavato pādesu cakkāni sahassārāni sanemikāni sanābhikāni sabbākā...* | bánh xe một ngàn cọng, với vành xe, trục xe | Bà-la-môn Doṇa nhìn thấy trên dấu chân của Thế Tôn có hình bánh xe ngàn căm, có vành xe, có ổ trục, đầy đủ trọn vẹn mọi tư... | Chuẩn hóa số học đặc thù và thuật ngữ 'sahassārāni' = ngàn căm (thay từ khẩu ngữ 'cọng') và 'sanābhikāni' = có ổ trục. |
| `an4.36:1.8` | *Atha kho doṇo brāhmaṇo bhagavato padāni anugacchanto addasa bhagavantaṁ aññatarasmiṁ rukkham...* | *(không trích riêng)* | Khi ấy, Bà-la-môn Doṇa lần theo dấu chân của Thế Tôn, trông thấy Thế Tôn đang ngồi dưới một gốc cây, dung nghi khả kính, k... | Bỏ "như loài", khôi phục đồng vị trực tiếp "được điều phục, được phòng hộ, các căn được chế ngự, một bậc long tượng." (L-3 ACCEPTED). |
| `an4.36:2.1` | *“Devo no bhavaṁ bhavissatī”ti?* | Có phải thưa Tôn giả, Ngài là vị tiên? | “Thưa Tôn giả, phải chăng Ngài sẽ là một vị trời?” | Deva nghĩa là vị trời/chư Thiên (không phải 'vị tiên'), và động từ bhavissati mang sắc thái tương lai/tái sinh tiềm tàng. |
| `an4.36:3.9` | *Atha ko carahi bhavaṁ bhavissatī”ti?* | Vậy sở hành của Ngài là gì và Tôn giả là gì? | Vậy thì, rốt cuộc Tôn giả sẽ là gì?” | Lược bỏ cụm 'sở hành của Ngài là gì' không có trong nguyên bản Pāli MS. |
| `an4.36:4.1` | *“Yesaṁ kho ahaṁ, brāhmaṇa, āsavānaṁ appahīnattā devo bhaveyyaṁ, te me āsavā pahīnā ucchinnam...* | đối với những người chưa đoạn tận các lậu hoặc, Ta có thể là chư Thiên | “Này Bà-la-môn, do những lậu hoặc nào chưa được đoạn tận mà Ta có thể trở thành một vị trời, những lậu hoặc ấy của Ta đã đ... | Bản HTMC dịch sai ngữ pháp khi biến 'yesaṁ āsavānaṁ' (bởi những lậu hoặc nào) thành 'đối với những người'; đồng thời đổi dạng phương ngữ cũ bằng 'sinh'. |
| `an4.36:4.3` | *Seyyathāpi, brāhmaṇa, uppalaṁ vā padumaṁ vā puṇḍarīkaṁ vā udake jātaṁ udake saṁvaḍḍhaṁ udakā...* | sinh ra trong nước ... sinh ta trong đời | Ví như, này Bà-la-môn, hoa sen xanh, hoa sen hồng hay hoa sen trắng, sinh ra trong nước, lớn lên trong nước, vươn lên vượt... | Chuẩn hóa dạng phương ngữ cũ bằng 'sinh' và sửa lỗi đánh máy 'sinh ta' thành 'sinh ra' ở câu 4.4. |
| `an4.36:5.2` | *gandhabbo vā vihaṅgamo;* | Có thể Càn-thát-bà, Có thể là loài chim | Hay Càn-thát-bà bay lượn trên không trung; | Vihaṅgamo là tính từ/đồng vị bổ nghĩa cho gandhabbo (Càn-thát-bà bay trên trời), không phải một chủng loại thứ năm tách biệt. |
| `an4.36:6.4` | *Tasmā buddhosmi brāhmaṇā”ti.* | Ta là Phật Chánh giác, Hỡi này Bà-la-môn. | Do đó, này Bà-la-môn, Ta là Phật.” | Nguyên bản chỉ có 'buddhosmi', không có từ 'Chánh giác' (sammāsambuddha). |

### AN 4.37 — Kinh Không Thối Đọa (*Aparihāniyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.37:0.3` | *Aparihāniyasutta* | 4.37. Không Thể Rơi Xuống | Kinh Không Thối Đọa (Aparihāniyasutta) | Thống nhất tiêu đề chuẩn đã khóa trong config.py. |
| `an4.37:2.2` | *Idha, bhikkhave, bhikkhu sīlavā hoti pātimokkhasaṁvarasaṁvuto viharati ācāragocarasampanno a...* | giới bổn Pàtimokkha | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo có giới, sống phòng hộ với sự phòng hộ của giới bổn Pātimokkha, đầy đủ uy nghi và hành ... | Sửa dấu huyền 'à' thành trường âm Pāli chuẩn 'ā'. |
| `an4.37:2.3` | *Evaṁ kho, bhikkhave, bhikkhu sīlasampanno hoti.* | (bị lược trong bản HTMC) | Như vậy, này các Tỷ-kheo, là vị Tỷ-kheo đầy đủ giới hạnh. | Bổ sung câu kết luận phần giới hạnh có mặt trong nguyên bản Pāli MS. |
| `an4.37:3.3` | *Yatvādhikaraṇamenaṁ cakkhundriyaṁ asaṁvutaṁ viharantaṁ abhijjhādomanassā pāpakā akusalā dham...* | tham ái ưu bi | Nếu vị ấy sống không phòng hộ nhãn căn, vì nguyên nhân nào mà các ác bất thiện pháp là tham lam và ưu phiền có thể tràn và... | Phân biệt abhijjhā (tham lam) với taṇhā (tham ái/khát ái) và domanassa (ưu phiền) với soka (sầu bi). |
| `an4.37:4.2` | *Idha, bhikkhave, bhikkhu paṭisaṅkhā yoniso āhāraṁ āhāreti:* | chơn chánh giác sát thọ dụng món ăn khất thực | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo quán xét như lý rồi thọ dụng món ăn: | Áp dụng TM chuẩn; nguyên bản dùng āhāraṁ (món ăn nói chung), không thêm 'khất thực'. |
| `an4.37:4.3` | *‘neva davāya na madāya na maṇḍanāya na vibhūsanāya; yāvadeva imassa kāyassa ṭhitiyā yāpanāya...* | (bị lược trong bản HTMC) | ‘Không phải để vui đùa, không phải để say mê, không phải để trang sức, không phải để làm đẹp thân; mà chỉ để duy trì và bả... | Bổ sung mệnh đề 'yātrā ca me bhavissati' bị lược bỏ trong bản HTMC. |
| `an4.37:5.2` | *Idha, bhikkhave, bhikkhu divasaṁ caṅkamena nisajjāya āvaraṇīyehi dhammehi cittaṁ parisodheti;* | đi kinh hành, hay trong lúc ngồi | Ở đây, này các Tỷ-kheo, vào ban ngày, bằng việc đi kinh hành và ngồi, vị Tỷ-kheo thanh lọc tâm khỏi các pháp chướng ngại; | Nguyên bản chỉ sự kết hợp hai oai nghi kinh hành và ngồi (đồng bộ với TM tại 5.5), không dùng liên từ 'hay'. |
| `an4.37:5.4` | *rattiyā majjhimaṁ yāmaṁ dakkhiṇena passena sīhaseyyaṁ kappeti, pāde pādaṁ accādhāya, sato sa...* | tâm nghĩ đến thức dậy lại | trong canh giữa của đêm, vị ấy nằm theo dáng sư tử nghiêng về bên hông phải, chân này đặt chồng lên chân kia, chánh niệm, ... | Đổi "nằm dáng nằm con sư tử" → "nằm theo dáng sư tử" (L-7 ACCEPTED). |

### AN 4.38 — Kinh Sống Ẩn Dật (*Patilīnasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.38:0.3` | *Patilīnasutta* | 4.38. Tránh Né | Kinh Sống Ẩn Dật (Patilīnasutta) | Thống nhất tiêu đề chuẩn đã khóa trong config.py và dịch nhất quán patilīno là 'sống ẩn dật' thay vì lẫn lộn độc hành/độc cư. |
| `an4.38:1.4` | *sassato lokoti vā, asassato lokoti vā, antavā lokoti vā, anantavā lokoti vā, taṁ jīvaṁ taṁ s...* | có giới hạn ... không giới hạn | thế giới là thường còn, hay thế giới là không thường còn; thế giới là hữu biên, hay thế giới là vô biên; sinh mạng và thân... | Đồng bộ thuật ngữ triết học kinh điển 'hữu biên / vô biên' với Hiến pháp v1.1.0-LOCKED (antānantavāda). |
| `an4.38:1.5` | *sabbāni tāni nuṇṇāni honti panuṇṇāni cattāni vantāni muttāni pahīnāni paṭinissaṭṭhāni.* | đã trừ khử, đã xả bỏ, đã nhổ ra, đã giải thoát, đã đoạn tận, đã từ bỏ | tất cả những điều ấy đều đã được đẩy ra, đã được xua bỏ, đã được xả ly, đã được nhổ ra, đã được buông bỏ, đã được đoạn tận... | Đổi "đã được nhổ bỏ, đã được buông thả" → "đã được nhổ ra, đã được buông bỏ" (M-3 ACCEPTED). |
| `an4.38:4.2` | *Idha, bhikkhave, bhikkhuno asmimāno pahīno hoti ucchinnamūlo tālāvatthukato anabhāvaṅkato āy...* | ngã mạn được đoạn tận ... khiến cho không thể sinh khởi trong tương lai | Ở đây, này các Tỷ-kheo, đối với vị Tỷ-kheo, ngã mạn ‘Ta là’ đã được đoạn tận, đã bị cắt đứt tận gốc rễ, làm thành như thân... | Dịch đầy đủ asmimāno (ngã mạn 'Ta là') và chuẩn hóa dạng phương ngữ cũ bằng 'sinh'. |
| `an4.38:7.1` | *Sa ve santo sato bhikkhu,* | Tỷ kheo ấy an tịnh | Vị Tỷ-kheo ấy thật an tịnh, chánh niệm, | Bổ sung gạch nối chuẩn 'Tỷ-kheo' và sửa vị trí từ 'chánh niệm' (sato) bị lệch sang câu 7.2 trong bản cũ. |
| `an4.38:7.3` | *Mānābhisamayā buddho,* | Minh kiến được kiêu mạn ... Bậc Giác ngộ độc cư | Là bậc giác ngộ nhờ liễu tri ngã mạn, | Diễn đạt sát nghĩa abhisamayā (liễu tri/thấu triệt) và đồng bộ māna (ngã mạn) với câu 4.2. |

### AN 4.39 — Kinh Ujjaya (*Ujjayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.39:1.3` | *“bhavampi no gotamo yaññaṁ vaṇṇetī”ti?* | —Có phải Tôn giả Gotama không tán thán tế đàn? | “Phải chăng Tôn giả Gotama cũng tán thán việc tế lễ?” | Hạt từ Pāli 'no' ở đây là trợ từ nhấn mạnh/hỏi lại, không phải phủ định 'na'; HT. Minh Châu dịch nhầm thành phủ định 'không' và dịch 'yaññaṁ' (việc tế lễ) thành 'tế đàn' (bàn tế). |
| `an4.39:1.6` | *Yathārūpe kho, brāhmaṇa, yaññe gāvo haññanti, ajeḷakā haññanti, kukkuṭasūkarā haññanti, vivi...* | bò bị giết, dê cừu bị giết, gia cầm, heo bị giết, các loài sinh vật khác đi đến bị giết hại, loại tế đàn ấy, này Bà-la-môn, liên hệ đến sát sinh | Này Bà-la-môn, trong loại lễ tế nào mà bò bị giết, dê và cừu bị giết, gà và heo bị giết, đủ loài sinh vật lâm cảnh sát hại; | Dịch sát 'kukkuṭasūkarā' là 'gà và heo' (thay vì khái quát 'gia cầm') và sửa phương ngữ 'sát sinh' ở 1.7 thành chính tả toàn dân 'sát sinh'. |
| `an4.39:1.9` | *Evarūpañhi, brāhmaṇa, sārambhaṁ yaññaṁ na upasaṅkamanti arahanto vā arahattamaggaṁ vā samāpa...* | các A-la-hán, và những ai đã đi trên con đường hướng đến A-la-hán | Vì rằng, này Bà-la-môn, các bậc A-la-hán hoặc những vị đã bước vào đạo A-la-hán không đi đến loại lễ tế có sát sinh như vậy. | Diễn đạt sát cụm 'arahattamaggaṁ samāpannā' và chuẩn hóa 'A-la-hán' (thống nhất với an4.39:2.4, an4.40:1.8, an4.40:2.4). |
| `an4.39:2.2` | *evarūpaṁ kho ahaṁ, brāhmaṇa, nirārambhaṁ yaññaṁ vaṇṇemi, yadidaṁ niccadānaṁ anukulayaññaṁ.* | tức là bố thí thường làm từ lâu, tế đàn cầu hạnh phúc cho gia đình. | này Bà-la-môn, Ta tán thán loại lễ tế không sát sinh như vậy, tức là việc bố thí thường xuyên và lễ tế theo lệ gia tộc. | Sát nghĩa Pāli 'niccadānaṁ' (bố thí thường xuyên) và 'anukulayaññaṁ' (lễ tế theo thông lệ gia tộc), đồng bộ với [TM] 'anukulaṁ' tại an4.39:5.2. |
| `an4.39:3.2` | *Sammāpāsaṁ vājapeyyaṁ niraggaḷaṁ;* | Lễ uống nước thắng trận, Lễ ném cầu may rủi, Lễ rút lui khóa cửa, | lễ quăng chốt ách, lễ uống nước tráng lực, lễ không then cài; | Đổi 'Lễ quăng chốt ách, lễ uống nước tăng lực, lễ không then cài;' → 'lễ quăng chốt ách, lễ uống nước tráng lực, lễ không then cài;' (R1-04, R1-09 ACCEPTED). |
| `an4.39:4.3` | *Na taṁ sammaggatā yaññaṁ,* | Các bậc Đại ẩn sĩ, | lễ ấy, các bậc chánh hạnh, | Tẩy ký tự ngoại lai U+00D0 (eth) thành 'Đ' (U+0110) và tách dòng khớp đúng 1–1 với cấu trúc Pāli MS (an4.39:4.1–4.4). |
| `an4.39:6.1` | *Etaṁ yajetha medhāvī,* | *(không trích riêng)* | Bậc trí nên tế lễ như thế, | Đổi 'Người có trí nên tế lễ như thế,' → 'Bậc trí nên tế lễ như thế,' đồng bộ an4.40:7.1 (R1-13 MODIFIED). |

### AN 4.40 — Kinh Udāyī (*Udāyīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.40:0.3` | *Udāyīsutta* | 4.40. Udayi | Kinh Udāyī (Udāyīsutta) | Khôi phục dấu trường âm Pāli chuẩn 'Udāyī' (bản cũ mất dấu thành 'Udayi', thân bài ghi 'Udàyi') và khớp tiêu đề khóa config.py. |
| `an4.40:1.2` | *“bhavampi no gotamo yaññaṁ vaṇṇetī”ti?* | —Có phải Tôn giả Gotama không tán thán tế đàn? | “Phải chăng Tôn giả Gotama cũng tán thán việc tế lễ?” | Cùng lỗi dịch nhầm trợ từ hỏi 'no' thành phủ định 'không' như an4.39:1.3. |
| `an4.40:4.2` | *vītivattā kulaṁ gatiṁ;* | Các bậc vượt thời gian, | đã vượt qua dòng tộc và nẻo sinh; | Bản HT. Minh Châu theo dị bản 'kālaṁ' (thời gian) và bỏ sót từ 'gatiṁ' (nẻo sinh/tái sinh); dịch sát nguyên bản Mahāsaṅgīti 'kulaṁ gatiṁ'. |
| `an4.40:6.1` | *Suhutaṁ suyiṭṭhaṁ suppattaṁ,* | *(không trích riêng)* | Khéo dâng, khéo tế, khéo thành tựu, | Đổi 'Khéo dâng, khéo tế, khéo đạt được,' → 'Khéo dâng, khéo tế, khéo thành tựu,' (R1-06 ACCEPTED). |
| `an4.40:6.4` | *Pasīdanti ca devatā.* | Chư Thiên đều tán thán, | và chư Thiên cũng hoan hỷ. | Động từ 'pasīdanti' là tịnh tín/hoan hỷ (khớp an4.39:6.6), không phải 'pasaṁsanti' (tán thán). |
| `an4.40:7.3` | *Abyābajjhaṁ sukhaṁ lokaṁ,* | (bị lược bỏ) | vào cõi vui không não hại, | Bản HT. Minh Châu lược mất trọn hai câu kệ kết thúc an4.40:7.3–7.4; khôi phục đầy đủ từ Pāli MS và [TM]. |
| `an4.40:7.6` | *Cakkavaggo catuttho.* | (bị lược bỏ) | Phẩm Bánh Xe (Cakkavagga) là phẩm thứ tư. | Khôi phục trọn vẹn dòng kết Phẩm 4 và kệ Uddāna cuối an4.40 (an4.40:7.5–8.4). |

### AN 4.41 — Kinh Tu Tập Định (*Samādhibhāvanāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.41:0.3` | *Samādhibhāvanāsutta* | 4.41. Định | Kinh Tu Tập Định (Samādhibhāvanāsutta) | Sửa ký tự U+00D0 (eth) thành 'Đ' (U+0110) và chốt tiêu đề chuẩn theo config.py. |
| `an4.41:5.1` | *Katamā ca, bhikkhave, samādhibhāvanā bhāvitā bahulīkatā āsavānaṁ khayāya saṁvattati?* | do tu tập, do tàm cho sung mãn | Và này các Tỷ-kheo, thế nào là cách tu tập định, khi được tu tập và làm cho sung mãn, đưa đến sự đoạn tận các lậu hoặc? | Sửa lỗi đánh máy 'tàm' thành 'làm' trong bản số hóa HT. Minh Châu. |
| `an4.41:5.2` | *Idha, bhikkhave, bhikkhu pañcasu upādānakkhandhesu udayabbayānupassī viharati:* | trú tùy quán sinh diệt trong năm thủ uẩn: | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo sống quán sinh diệt trên năm thủ uẩn: | Sửa phương ngữ dạng cũ của 'sinh' thành chính tả toàn dân 'sinh'. |
| `an4.41:5.3` | *‘iti rūpaṁ, iti rūpassa samudayo, iti rūpassa atthaṅgamo;* | “Đây là sắc, đây là sắc tập khởi, đây là sắc chấm dứt; | ‘Đây là sắc, đây là sự tập khởi của sắc, đây là sự diệt mất của sắc; | Sửa U+00D0 (eth) thành 'Đ' (U+0110) và đổi ngoặc kép mở trong [TM] thành ngoặc đơn mở ‘ để khớp ngoặc đơn đóng ’ ở an4.41:5.7 và Pāli MS, bảo đảm cân bằng ngoặc 0/0. |
| `an4.41:5.10` | *Idañca pana metaṁ, bhikkhave, sandhāya bhāsitaṁ pārāyane puṇṇakapañhe:* | trong phẩm về mục đích, trong kinh gọi là “Các câu hỏi của Punnaka”. | Và này các Tỷ-kheo, chính vì điều này mà Ta đã nói trong phẩm Pārāyana, bài Câu Hỏi Của Puṇṇaka: | 'Pārāyana' là tên phẩm Con Đường Đến Bờ Kia (Sutta Nipāta), không phải 'mục đích' (do nhầm nghĩa phụ của parāyana); khôi phục dấu phụ Pāli 'Puṇṇaka'. |
| `an4.41:6.3` | *Santo vidhūmo anīgho nirāso,* | An tịnh, không mờ mịt, Không phiền não, không tham, | an tịnh, không khói, không ưu não, không mong cầu, | Sát nghĩa Pāli 'vidhūmo' (không khói), 'anīgho' (không ưu não), 'nirāso' (không mong cầu) theo [TM]. |

### AN 4.42 — Kinh Trả Lời Câu Hỏi (*Pañhabyākaraṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.42:1.3` | *Atthi, bhikkhave, pañho ekaṁsabyākaraṇīyo;* | nhất hướng … câu hỏi phản nghịch … để một bên … phân tích. | Này các Tỷ-kheo, có câu hỏi cần trả lời nhất hướng; | Bản HT. Minh Châu đảo thứ tự thành 1-3-4-2 ở phần văn xuôi (lệch cả Pāli MS lẫn kệ an4.42:2.1–2.4); khôi phục đúng thứ tự 1-2-3-4 và đổi 'phản nghịch' thành 'hỏi lại' cho chính xác nghĩa 'paṭipucchā'. |
| `an4.42:4.1` | *Durāsado duppasaho,* | Khó nhiếp phục, khó thắng, Thâm sâu, khó chiến thắng, | Khó tiếp cận, khó khuất phục, | Phân biệt rõ 'durāsado' (khó tiếp cận/khó công kích) với 'duppasaho' (khó khuất phục) và 'duppadhaṁsiyo' (khó bị đánh bại). |
| `an4.42:4.4` | *ubhayassa hoti kovido.* | *(không trích riêng)* | vị ấy tinh thông cả hai. | Đổi 'cả hai đều tinh thông.' → 'vị ấy tinh thông cả hai.' (R1-08 ACCEPTED). |
| `an4.42:5.4` | *paṇḍitoti pavuccatī”ti.* | *(không trích riêng)* | nên được gọi là bậc hiền trí.” | Đổi 'Nên được gọi bậc hiền trí.”' → 'nên được gọi là bậc hiền trí.”' (R1-09 ACCEPTED). |

### AN 4.43 — Kinh Trọng Phẫn Nộ Thứ Nhất (*Paṭhamakodhagarusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.43:3.4` | *sammāsambuddhadesite.* | Trong pháp đức Phật thuyết, | do bậc Chánh Đẳng Giác thuyết giảng. | Tuân thủ từ điển khóa 'sammāsambuddha' = 'bậc Chánh Đẳng Giác' và [TM] (áp dụng tương tự tại an4.43:4.4). |

### AN 4.44 — Kinh Trọng Phẫn Nộ Thứ Hai (*Dutiyakodhagarusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.44:3.3` | *Sukhette pūtibījaṁva,* | Như hột giống hư thối, Trong thửa ruộng tốt lành, | như hạt giống hư thối nơi ruộng tốt, | Chuẩn hóa chính tả toàn dân 'hạt giống' (thay vì phương ngữ 'hột giống'). |
| `an4.44:4.1` | *Ye ca saddhammagaruno,* | Kính trong Chánh diệu pháp, | Còn những ai trọng Chánh pháp, | Sửa lỗi đánh máy 'trong' thành 'trọng' trong bản số hóa HT. Minh Châu và đồng bộ 'Chánh pháp' với [TM] ở 4.44:4.3. |
| `an4.44:4.4` | *snehānvayamivosadhā”ti.* | Như dược thảo, dùng dầu, Chữa trị lớn mạnh hơn. | như thảo dược thấm nhuần độ ẩm.” | Dụ ngôn 'snehānvayamivosadhā' nói về cây thuốc được nuôi dưỡng nhờ độ ẩm/nhựa sống (sneha + anvaya + osadha), không phải 'dùng dầu để chữa trị'. |

### AN 4.45 — Kinh Rohitassa Thứ Nhất (*Rohitassasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.45:0.3` | *Rohitassasutta* | 4.45. Rohitassa (1) | Kinh Rohitassa Thứ Nhất | Chuẩn hóa tiêu đề theo config.py đã khóa. |
| `an4.45:1.1` | *Ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati jetavane anāthapiṇḍikassa ārāme.* | Một thời, Thế Tôn trú ở Sàvatthi, tại Jetavana, khu vườn ông Anàthapindika. | Một thời, Thế Tôn trú tại Xá-vệ, ở Kỳ Viên, khu vườn của ông Anāthapiṇḍika. | Đồng bộ [TM] và bảng địa danh quen thuộc trong Hiến pháp v1.1.0-LOCKED (Xá-vệ, Kỳ Viên), giữ đúng dấu phụ Pāli MS Anāthapiṇḍika. |
| `an4.45:2.1` | *“Yattha nu kho, bhante, na jāyati na jīyati na mīyati na cavati na upapajjati, sakkā nu kho ...* | —Tại chỗ nào, bạch Thế Tôn, không bị sinh, không bị già, không bị chết, không có từ bỏ (đời này), không có sinh khởi (đời khác), chúng con có thể đi đến để thấy, để biết, để đạt đến chỗ tận cùng của thế giới không? | “Bạch Thế Tôn, nơi nào không sinh, không già, không chết, không mệnh chung, không tái sinh, liệu bằng sự đi có thể biết đư... | Đổi phương ngữ sinh→sinh, khôi phục đúng thứ tự MS (biết→thấy→đạt đến thay vì HTMC đảo thấy→biết), giữ nghĩa gamanena (bằng sự đi) và bỏ đại từ thừa 'chúng con'. |
| `an4.45:2.2` | *“Yattha kho, āvuso, na jāyati na jīyati na mīyati na cavati na upapajjati, nāhaṁ taṁ gamanen...* | —Này Hiền giả, tại chỗ nào không bị sinh, không bị già, không bị chết, không có từ bỏ (đời này), không có sinh khởi (đời khác), Ta tuyên bố rằng không có thể đi đến để thấy, để biết, để đạt đến chỗ tận cùng của thế giới. | “Này Hiền giả, nơi nào không sinh, không già, không chết, không mệnh chung, không tái sinh, Ta không nói rằng bằng sự đi m... | Bám sát [TM], đổi phương ngữ sinh→sinh, chuẩn hóa cavati/upapajjati (mệnh chung/tái sinh) và thứ tự biết→thấy→đạt đến. |
| `an4.45:4.1` | *“Bhūtapubbāhaṁ, bhante, rohitasso nāma isi ahosiṁ bhojaputto iddhimā vehāsaṅgamo.* | Thuở xưa, bạch Thế Tôn, con là vị ẩn sĩ tên là Rohitassa, con của Bhoja, có thần thông, đi được trên hư không. | “Bạch Thế Tôn, thuở xưa con là một vị ẩn sĩ tên là Rohitassa, con dòng Bhoja, có thần thông, đi được giữa hư không. | Đồng bộ [TM] (con dòng Bhoja, đi được giữa hư không) và giữ nguyên dấu câu ngoặc kép theo MS. |
| `an4.45:4.2` | *Tassa mayhaṁ, bhante, evarūpo javo ahosi, seyyathāpi nāma daḷhadhammā dhanuggaho sikkhito ka...* | dễ dàng bắn xuyên qua bóng một cây ta-la. | Bạch Thế Tôn, tốc độ của con như thế này: ví như một người bắn cung có cây cung cứng, đã được huấn luyện, thành thạo tay n... | tiriyaṁ atipāteyya nghĩa là bắn ngang vượt qua/rơi vượt qua ngoài bóng cây ta-la, không phải xuyên thủng. |
| `an4.45:4.6` | *So kho ahaṁ, bhante, aññatreva asitapītakhāyitasāyitā aññatra uccārapassāvakammā aññatra nid...* | Bạch Thế Tôn, trừ khi ăn uống nhai nếm, trừ khi đi đại tiện, tiểu tiện, trừ khi ngủ để lấy lại sức, dầu thọ đến 100 tuổi, dầu đã sống một trăm tuổi, dầu đi đến 100 năm, cũng không có thể đạt được tận cùng của thế giới, nhưng giữa đường con đã chết. | Bạch Thế Tôn, con có tuổi thọ một trăm năm, sống được một trăm năm; ngoài những lúc ăn, uống, nhai, nếm, ngoài những lúc đ... | Thống nhất chữ số 'một trăm năm' (HTMC lẫn lộn '100 tuổi'/'một trăm tuổi'/'100 năm' và thêm từ 'dầu' làm sai cấu trúc kể chuyện thực tế), bám sát vassasatāyuko vassasatajīvī = thọ trăm năm. |
| `an4.45:6.1` | *“‘Yattha kho, āvuso, na jāyati na jīyati na mīyati na cavati na upapajjati, nāhaṁ taṁ gamane...* | —Này Hiền giả, Ta tuyên bố rằng: “Tại chỗ nào không bị sinh, không bị già, không bị chết, không có từ bỏ (đời này), không có sinh khởi (đời khác), không có thể đi đến để thấy, để biết, để đạt đến chỗ tận cùng của thế giới”. | “Này Hiền giả, nơi nào không sinh, không già, không chết, không mệnh chung, không tái sinh, Ta không nói rằng bằng sự đi m... | Thống nhất ‘“Này Hiền giả, ... Ta không nói rằng bằng sự đi mà có thể biết được, thấy được hay đạt đến tận cùng của thế giới ấy.’ khớp cả 7 câu lặp và canonical_tm.json (R1-M02 MODIFIED). |
| `an4.45:6.2` | *Na cāhaṁ, āvuso, appatvāva lokassa antaṁ dukkhassa antakiriyaṁ vadāmi.* | (HTMC bỏ sót hoàn toàn câu này) | Và này Hiền giả, Ta cũng không nói rằng không đạt đến tận cùng của thế giới mà có thể chấm dứt được khổ đau. | Khôi phục trọn vẹn mệnh đề then chốt bị lược mất trong bản dịch HTMC. |
| `an4.45:6.3` | *Api cāhaṁ, āvuso, imasmiṁyeva byāmamatte kaḷevare sasaññimhi samanake lokañca paññāpemi loka...* | Nhưng này Hiền giả, trong cái thân dài độ mấy tấc này, với những tưởng, những tư duy của nó, Ta tuyên bố về thế giới, về thế giới tập khởi, về thế giới đoạn diệt, về con đường đưa đến thế giới đoạn diệt. | Nhưng này Hiền giả, ngay trong tấm thân dài độ một sải tay này, có tưởng, có tâm, Ta chỉ bày thế giới, sự tập khởi của thế... | Sửa lỗi nặng byāmamatte ('mấy tấc' → 'một sải tay' = fathom) và samanake ('những tư duy' → 'có tâm'). |
| `an4.45:8.4` | *Nāsīsatī lokamimaṁ parañcā”ti.* | Không mong cầu đời này, Không mong cầu đời sau. | không còn mong cầu đời này lẫn đời sau.” | Khớp liền mạch với [TM] ở 8.1–8.3 và giữ dấu ngoặc kép đóng đúng theo MS. |

### AN 4.46 — Kinh Rohitassa Thứ Hai (*Dutiyarohitassasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.46:1.2` | *“imaṁ, bhikkhave, rattiṁ rohitasso devaputto abhikkantāya rattiyā abhikkantavaṇṇo kevalakapp...* | *(không trích riêng)* | “Này các Tỷ-kheo, đêm qua, Thiên tử Rohitassa, khi đêm đã về khuya, với dung sắc thù thắng chiếu sáng toàn bộ Kỳ Viên, đi ... | Đổi ‘đêm nay’ → ‘đêm qua’ đúng ngữ cảnh sáng hôm sau (R1-L02 ACCEPTED). |
| `an4.46:1.3` | *‘yattha nu kho, bhante, na jāyati na jīyati na mīyati na cavati na upapajjati, sakkā nu kho ...* | “—Tại chỗ nào, bạch Thế Tôn, không bị sinh, không bị già, không bị chết, không có từ bỏ (đời này), không có sinh khởi (đời khác), chúng con có thể đi đến để thấy, để biết, để đạt đến chỗ tận cùng của thế giới?” | ‘Bạch Thế Tôn, nơi nào không sinh, không già, không chết, không mệnh chung, không tái sinh, liệu bằng sự đi có thể biết đư... | Khôi phục ý nghi vấn cuối câu bị HTMC sót chữ 'không', đổi sinh→sinh, khôi phục thứ tự biết→thấy→đạt đến và gamanena. |
| `an4.46:1.9` | *yattha kho, āvuso, na jāyati na jīyati na mīyati na cavati na upapajjati, nāhaṁ taṁ gamanena...* | *(không trích riêng)* | này Hiền giả, nơi nào không sinh, không già, không chết, không mệnh chung, không tái sinh, Ta không nói rằng bằng sự đi mà... | Bổ sung ‘này Hiền giả,’ bị sót cho ‘āvuso’ ngay đầu câu sau dấu ‘—’ (R1-M01 ACCEPTED). |
| `an4.46:2.6` | *So kho ahaṁ, bhante, aññatreva asitapītakhāyitasāyitā aññatra uccārapassāvakammā aññatra nid...* | dầu thọ đến 100 tuổi, dầu đã sống một trăm tuổi, dầu đi đến 100 năm, cũng không có thể đạt được tận cùng của thế giới, nhưng giữa đường con đã chết. | Bạch Thế Tôn, con có tuổi thọ một trăm năm, sống được một trăm năm; ngoài những lúc ăn, uống, nhai, nếm, ngoài những lúc đ... | Đồng bộ với an4.45:4.6; thống nhất 'một trăm năm' theo vassasatāyuko vassasatajīvī. |
| `an4.46:4.1` | *‘Yattha kho, āvuso, na jāyati na jīyati na mīyati na cavati na upapajjati, nāhaṁ, taṁ gamane...* | “-Này Hiền giả, Ta tuyên bố rằng: “Tại chỗ nào không bị sinh, không bị già, không bị chết, không có từ bỏ (đời này), không có sinh khởi (đời khác), không có thể đi đến để thấy, để biết, để đạt đến chỗ tận cùng của thế giới”. | ‘Này Hiền giả, nơi nào không sinh, không già, không chết, không mệnh chung, không tái sinh, Ta không nói rằng bằng sự đi m... | Xóa lỗi dấu gạch ngang ASCII thừa và ngoặc kép hỏng ở HTMC, khớp [TM] tại an4.46:1.5 và 3.3. |
| `an4.46:4.2` | *Na cāhaṁ, āvuso, appatvāva lokassa antaṁ dukkhassantakiriyaṁ vadāmi.* | (HTMC bỏ sót hoàn toàn câu này) | Và này Hiền giả, Ta cũng không nói rằng không đạt đến tận cùng của thế giới mà có thể chấm dứt được khổ đau. | Khôi phục mệnh đề bị bỏ sót hoàn toàn trong HTMC. |
| `an4.46:4.3` | *Api cāhaṁ, āvuso, imasmiṁyeva byāmamatte kaḷevare sasaññimhi samanake lokañca paññāpemi loka...* | trong cái thân dài độ mấy tấc này, với những tưởng, những tư duy của nó, Ta tuyên bố về thế giới, về thế giới tập khởi, về thế giới đoạn diệt, về con đường đưa đến thế giới đoạn diệt. | Nhưng này Hiền giả, ngay trong tấm thân dài độ một sải tay này, có tưởng, có tâm, Ta chỉ bày thế giới, sự tập khởi của thế... | Sửa byāmamatte ('mấy tấc' → 'một sải tay') và samanake ('những tư duy' → 'có tâm'), đồng bộ an4.45:6.3. |

### AN 4.47 — Kinh Rất Xa Nhau (*Suvidūrasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.47:0.3` | *Suvidūrasutta* | 4.47. Rất Xa Xăm | Kinh Rất Xa Nhau | Chuẩn hóa tiêu đề theo config.py đã khóa. |
| `an4.47:1.4` | *idaṁ paṭhamaṁ suvidūravidūre.* | là sự việc thứ nhất rất xa, rất xa với nhau. | đây là điều thứ nhất trong những điều rất xa, rất xa nhau. | Đổi phương ngữ dạng cũ của 'nhất' → 'nhất' theo Hiến pháp v1.1.0-LOCKED. |
| `an4.47:1.7` | *Yato ca, bhikkhave, verocano abbhudeti yattha ca atthameti;* | Từ chỗ mặt trời mọc lên, này các Tỷ-kheo, đến chỗ mặt trời lặn xuống, | Này các Tỷ-kheo, từ nơi mặt trời chói sáng mọc lên cho đến nơi mặt trời lặn xuống; | Khôi phục nghĩa tính từ verocano (chói sáng/rực sáng) bị HTMC lược. |
| `an4.47:1.9` | *Satañca, bhikkhave, dhammo asatañca dhammo;* | Pháp của hạng người bất thiện, này các Tỷ-kheo, với pháp của hạng người thiện, | Này các Tỷ-kheo, pháp của bậc thiện và pháp của kẻ bất thiện; | Khôi phục đúng thứ tự MS (sataṁ trước, asataṁ sau; HTMC bị đảo ngược). |
| `an4.47:2.5` | *Tato have dūrataraṁ vadanti,* | *(không trích riêng)* | Quả thật, người bảo xa hơn thế: | Đổi ‘Thật ra, người nói còn xa hơn:’ → ‘Quả thật, người bảo xa hơn thế:’ (R1-L05 MODIFIED). |
| `an4.47:3.1` | *Abyāyiko hoti sataṁ samāgamo,* | Hòa hợp với bậc thiện, Thường hằng, không hoại diệt, | Kết giao bậc thiện vốn bền vững, | samāgamo là sự kết giao/hội ngộ (không phải 'hòa hợp'); abyāyiko là bền vững/không suy giảm (tránh từ 'thường hằng' dễ lẫn với sassata). |
| `an4.47:3.4` | *Tasmā sataṁ dhammo asabbhi ārakā”ti.* | Do vậy pháp bậc thiện, Rất xa pháp kẻ ác. | Nên pháp bậc thiện xa hẳn kẻ bất thiện.” | asabbhi chỉ người bất thiện (chính những kẻ bất thiện), không có chữ dhamma lặp lại ở vế này. |

### AN 4.48 — Kinh Visākha (*Visākhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.48:0.3` | *Visākhasutta* | 4.48. Visàkhà | Kinh Visākha | Sửa lỗi giống cái/dấu phụ sai Visàkhà thành danh từ giống đực Visākha chuẩn Pāli MS theo config.py. |
| `an4.48:1.2` | *Tena kho pana samayena āyasmā visākho pañcālaputto upaṭṭhānasālāyaṁ bhikkhū dhammiyā kathāya...* | Lúc bấy giờ, Tôn giả Visàkhà Pancàliputta, trong hội trường với pháp thoại, đang thuyết pháp cho các Tỷ-kheo, khích lệ, làm cho phấn khởi, làm cho hoan hỷ, với lời nói lịch sự, thông suốt, không có phều phào với ý nghĩa rõ ràng minh bạch, không có ngập ngừng. | Lúc bấy giờ, Tôn giả Visākha Pañcālaputta ở trong hội trường đang dùng pháp thoại chỉ bày, khích lệ, làm cho phấn khởi và ... | Sửa tên Visākha Pañcālaputta chuẩn MS, khôi phục sandasseti (chỉ bày) và pariyāpannāya (trọn vẹn), sửa dịch sai anissitāya ('không ngập ngừng' → 'không nương tựa') và bám sát [TM]. |
| `an4.48:2.2` | *“Āyasmā, bhante, visākho pañcālaputto upaṭṭhānasālāyaṁ bhikkhū dhammiyā kathāya sandasseti s...* | —Bạch Thế Tôn, Tôn giả Visàkhà Pancàliputta đang thuyết pháp trong hội trường cho các Tỷ kheo, khích lệ…. không có ngập ngừng. | “Bạch Thế Tôn, Tôn giả Visākha Pañcālaputta đang ở trong hội trường dùng pháp thoại chỉ bày, khích lệ, làm cho phấn khởi v... | Mở rộng đầy đủ phần lược ba chấm, sửa lỗi thiếu gạch nối 'Tỷ kheo'→'Tỷ-kheo', sửa tên Visākha Pañcālaputta và nghĩa anissitāya. |
| `an4.48:3.1` | *Atha kho bhagavā āyasmantaṁ visākhaṁ pañcālaputtaṁ etadavoca:* | Rồi Thế Tôn nói với Tôn giả Visàkhà Panàliputta: | Rồi Thế Tôn nói với Tôn giả Visākha Pañcālaputta: | Sửa lỗi đánh máy Panàliputta và Visàkhà trong HTMC thành Visākha Pañcālaputta đủ dấu phụ MS. |
| `an4.48:3.3` | *Sādhu kho tvaṁ, visākha, bhikkhū dhammiyā kathāya sandassesi samādapesi samuttejesi sampahaṁ...* | Lành thay, này Visàkhà, Thầy đang thuyết pháp cho các Tỷ-kheo… không có ngập ngừng. | Lành thay, này Visākha, ông đang dùng pháp thoại chỉ bày, khích lệ, làm cho phấn khởi và làm cho hoan hỷ các Tỷ-kheo, với ... | Mở rộng đầy đủ đoạn lược, sửa tên Visākha, thống nhất xưng hô 'ông' và dịch đúng anissitāya. |
| `an4.48:5.1` | *Bhāsaye jotaye dhammaṁ,* | Vậy hãy thuyết giảng lên, Chói sáng chơn diệu pháp, | Hãy nói lên, làm sáng tỏ Pháp, | Bám sát [TM] và MS dhammaṁ (không thêm tính từ 'chơn diệu'). |

### AN 4.49 — Kinh Điên Đảo (*Vipallāsasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.49:0.3` | *Vipallāsasutta* | 4.49. Tưởng Điên Đảo | Kinh Điên Đảo | Chuẩn hóa tiêu đề theo config.py và sửa ký tự Latin Đ (U+00D0) thành Đ (U+0110) tiếng Việt chuẩn. |
| `an4.49:1.4` | *dukkhe, bhikkhave, sukhanti saññāvipallāso cittavipallāso diṭṭhivipallāso;* | Trong khổ nghĩ là không khổ, này các Tỷ-kheo, đó là tưởng điên đảo, tâm điên đảo, kiến điên đảo. | này các Tỷ-kheo, đối với cái khổ mà cho là lạc, đó là tưởng điên đảo, tâm điên đảo, kiến điên đảo; | sukhanti là 'là lạc' (hạnh phúc/an lạc), không phải chỉ phủ định 'không khổ' như HTMC viết. |
| `an4.49:2.4` | *dukkhe, bhikkhave, dukkhanti nasaññāvipallāso nacittavipallāso nadiṭṭhivipallāso;* | Trong khổ, nghĩ là khổ, … | này các Tỷ-kheo, đối với cái khổ mà cho là khổ, đó là tưởng không điên đảo, tâm không điên đảo, kiến không điên đảo; | Mở rộng đầy đủ 3 vế 2.4–2.6 thay vì lược dấu ba chấm như HTMC. |
| `an4.49:3.5` | *Micchādiṭṭhihatā sattā,* | Chúng sinh đến tà kiến, | Chúng sinh bị tà kiến hại, | Đổi phương ngữ sinh→sinh và dịch đúng nghĩa bị động micchādiṭṭhihatā (bị tà kiến phá hại/hủy hoại). |
| `an4.49:3.6` | *khittacittā visaññino.* | Tâm động, tưởng tà vọng, | tâm điên loạn, tưởng mê mờ. | Đổi ‘tâm điên loạn, mất tri giác.’ → ‘tâm điên loạn, tưởng mê mờ.’ (R1-L07 MODIFIED). |
| `an4.49:4.2` | *ayogakkhemino janā;* | Không thoát khỏi ách nạn, | chẳng được an ổn khỏi ách; | Giữ thuật ngữ yogakkhema (an ổn khỏi ách), đối ứng chơi chữ với yogayuttā (vướng ách) ở câu 4.1. |
| `an4.49:4.4` | *jātimaraṇagāmino.* | Trong sinh tử luân hồi. | đi trong vòng sinh và tử. | Đổi phương ngữ sinh→sinh và không lặp từ 'luân hồi' đã có ở 4.3. |
| `an4.49:5.3` | *Te imaṁ dhammaṁ pakāsenti,* | Tuyên thuyết diệu pháp này, | các Ngài tuyên thuyết Pháp này, | MS chỉ ghi imaṁ dhammaṁ (Pháp này), không thêm 'diệu'. |
| `an4.49:6.2` | *sacittaṁ paccaladdhā te;* | Trở lại được tự tâm, | liền lấy lại được tâm mình; | Dịch sát và tự nhiên hơn cho sacittaṁ paccaladdhā (tìm lại/lấy lại tâm tỉnh táo của mình). |
| `an4.49:7.1` | *Anattani anattāti,* | Thấy tự ngã, không ngã, | thấy vô ngã là vô ngã, | Sửa lỗi diễn đạt sai lệch trong HTMC ('tự ngã' → 'vô ngã', khớp anattani anattāti). |

### AN 4.50 — Kinh Tùy Phiền Não (*Upakkilesasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.50:0.3` | *Upakkilesasutta* | 4.50. Các Uế Nhiễm | Kinh Tùy Phiền Não | Chuẩn hóa tiêu đề theo config.py đã khóa. |
| `an4.50:1.1` | *“Cattārome, bhikkhave, candimasūriyānaṁ upakkilesā, yehi upakkilesehi upakkiliṭṭhā candimasū...* | —Này các Tỷ-kheo, có bốn uế nhiễm này của mặt trăng, mặt trời. Do những uế nhiễm này làm ô nhiễm mặt trăng, mặt trời không có cháy sáng, không có chói sáng, không có rực sáng. | “Này các Tỷ-kheo, có bốn tùy phiền não này của mặt trăng và mặt trời; khi bị những tùy phiền não này làm ô nhiễm, mặt trăn... | Đồng bộ thuật ngữ upakkilesa thành 'tùy phiền não' khớp tiêu đề khóa Kinh Tùy Phiền Não, dùng 'tỏa sáng' tự nhiên cho tapanti và giữ ngoặc kép MS. |
| `an4.50:1.3` | *Abbhā, bhikkhave, candimasūriyānaṁ upakkilesā, yena upakkilesena upakkiliṭṭhā candimasūriyā ...* | Mây, này các Tỷ-kheo, là uế nhiễm của mặt trăng, mặt trời, do uế nhiễm này làm ô nhiễm mặt trăng, mặt trời không có cháy sáng… không có rực sáng. | Mây, này các Tỷ-kheo, là tùy phiền não của mặt trăng và mặt trời; khi bị tùy phiền não này làm ô nhiễm, mặt trăng và mặt t... | Khôi phục đầy đủ mệnh đề bị HTMC lược '…' theo đúng nguyên bản MS (cùng áp dụng cho 2.1, 3.1, 4.1). |
| `an4.50:2.1` | *Mahikā, bhikkhave, candimasūriyānaṁ upakkilesā, yena upakkilesena upakkiliṭṭhā candimasūriyā...* | Mù, này các Tỷ-kheo là uế nhiễm của mặt trăng, mặt trời… | Sương mù, này các Tỷ-kheo, là tùy phiền não của mặt trăng và mặt trời; khi bị tùy phiền não này làm ô nhiễm, mặt trăng và ... | Khôi phục toàn văn theo MS và làm rõ mahikā thành 'Sương mù'. |
| `an4.50:4.1` | *Rāhu, bhikkhave, asurindo candimasūriyānaṁ upakkileso, yena upakkilesena upakkiliṭṭhā candim...* | Ràhu, vua các loài A-tu-la, này các Tỷ-kheo, là uế nhiễm của mặt trăng, mặt trời; do uế nhiễm này làm ô nhiễm, mặt trăng, mặt trời không có cháy sáng, không có chói sáng, không có rực sáng. | Rāhu, này các Tỷ-kheo, chúa loài A-tu-la, là tùy phiền não của mặt trăng và mặt trời; khi bị tùy phiền não này làm ô nhiễm... | Giữ đúng dấu phụ Pāli MS 'Rāhu' (thay vì Ràhu) và sát vị trí từ gọi bhikkhave. |
| `an4.50:5.1` | *Evamevaṁ kho, bhikkhave, cattārome samaṇabrāhmaṇānaṁ upakkilesā, yehi upakkilesehi upakkiliṭ...* | Cũng vậy, này các Tỷ-kheo, có bốn uế nhiễm này của các Sa-môn, Bà-la-môn, do uế nhiễm này làm ô nhiễm, các Sa-môn, Bà-la-môn không có cháy sáng, không có chói sáng, không có rực sáng. | Cũng vậy, này các Tỷ-kheo, có bốn tùy phiền não này của các Sa-môn và Bà-la-môn; khi bị những tùy phiền não này làm ô nhiễ... | Khôi phục từ 'một số' (eke) bị HTMC bỏ sót (tương tự ở 5.4, 6.2, 7.2, 8.2, 8.3). |
| `an4.50:5.3` | *Santi, bhikkhave, eke samaṇabrāhmaṇā suraṁ pivanti merayaṁ, surāmerayapānā appaṭiviratā.* | Này các Tỷ-kheo, một số Sa-môn, Bà-la-môn uống rượu men, uống rượu nấu, không có từ bỏ rượu men, rượu nấu. | Này các Tỷ-kheo, có một số Sa-môn và Bà-la-môn uống rượu nấu, rượu men, không từ bỏ việc uống rượu nấu, rượu men. | Đúng thứ tự Pāli MS (surā = rượu nấu, meraya = rượu men) và thêm động từ 'có' (santi). |
| `an4.50:6.1` | *Santi, bhikkhave, eke samaṇabrāhmaṇā methunaṁ dhammaṁ paṭisevanti, methunasmā dhammā appaṭiv...* | Này các Tỷ-kheo, một số Sa-môn, Bà-la-môn, hưởng thọ dâm dục, không từ bỏ dâm dục. | Này các Tỷ-kheo, có một số Sa-môn và Bà-la-môn hành pháp dâm dục, không từ bỏ pháp dâm dục. | Bám sát methunaṁ dhammaṁ paṭisevanti và từ santi (có một số). |
| `an4.50:9.1` | *Rāgadosaparikkiṭṭhā,* | Bị tham sân trói buộc, | Bị tham và sân quấy nhiễu, | Đổi ‘bủa vây,’ → ‘quấy nhiễu,’ sát từ nguyên ‘parikkiṭṭhā’ (an4_b10_R1_05 ACCEPTED). |
| `an4.50:9.2` | *eke samaṇabrāhmaṇā;* | Có Sa-môn, Phạm chí, | một số Sa-môn và Bà-la-môn; | Đồng bộ thuật ngữ khóa 'Sa-môn và Bà-la-môn' và giữ nghĩa eke (một số). |
| `an4.50:9.4` | *piyarūpābhinandino.* | Loài người ưa sắc đẹp, | hoan hỷ với những gì khả ái. | HTMC thu hẹp piyarūpa thành 'sắc đẹp'; piyarūpa chỉ chung mọi đối tượng khả ái, dễ ưa. |
| `an4.50:10.3` | *Rajataṁ jātarūpañca,* | Nhận lấy vàng và bạc, | cả bạc lẫn vàng, | Giữ đúng thứ tự Pāli MS (rajata = bạc trước, jātarūpa = vàng sau). |
| `an4.50:10.4` | *sādiyanti aviddasū;* | Mê hoặc, họ chấp nhận, | những kẻ vô trí ấy vẫn chấp nhận; | Đổi ‘ngu si’ → ‘vô trí’ sát gốc ‘aviddasū’ (an4_b10_R1_06 ACCEPTED). |
| `an4.50:11.2` | *buddhenādiccabandhunā;* | Phật, bà con mặt trời | bởi Đức Phật, thân tộc của Mặt Trời; | Đồng bộ [TM] chuẩn mực. |
| `an4.50:11.3` | *Yehi upakkilesehi,* | *(không trích riêng)* | do những tùy phiền não ấy, | Đổi ‘bởi những tùy phiền não ấy,’ → ‘do những tùy phiền não ấy,’; giữ nguyên 11.1–11.2 theo TM (an4_b10_R1_07 MODIFIED). |
| `an4.50:11.5` | *Na tapanti na bhāsanti,* | Không cháy sang, chói sáng, | không tỏa sáng, không chói sáng, | Sửa lỗi đánh máy 'cháy sang' của HTMC và đồng bộ 'tỏa sáng' với phần văn xuôi. |
| `an4.50:11.6` | *asuddhā sarajā magā.* | Ánh sáng bụi ô nhiễm, | bất tịnh, đầy bụi bặm, như muông thú. | Đổi ‘như dã thú.’ → ‘như muông thú.’ sát nghĩa ‘magā’ (an4_b10_R1_08 ACCEPTED). |
| `an4.50:12.1` | *Andhakārena onaddhā,* | Bao phủ bởi tối tăm, | Bị bóng tối phủ trùm, | Đồng bộ [TM] chuẩn mực. |
| `an4.50:12.2` | *taṇhādāsā sanettikā;* | Nô lệ bởi ái dục, Bị ái kéo, dắt dẫn, | làm nô lệ cho ái, còn dây dẫn dắt; | Bám sát taṇhā (ái) và sanettikā (còn dây dẫn dắt tái sinh). |
| `an4.50:12.4` | *ādiyanti punabbhavan”ti.* | Chúng lại phải tái sinh. | chuốc lấy sự tái sinh.” | Sửa phương ngữ sinh→sinh, giữ sát động từ ādiyanti (chuốc lấy/nắm lấy) và đóng ngoặc kép khớp 1.1. |
| `an4.50:12.5` | *Dasamaṁ.* | *(không trích riêng)* | Thứ mười. | Khôi phục dòng kết số thứ tự kinh của MS bị HTMC bỏ sót (tương tự 12.6–13.5). |
| `an4.50:12.6` | *Rohitassavaggo pañcamo.* | *(không trích riêng)* | Phẩm Rohitassa là phẩm thứ năm. | Khôi phục dòng kết Phẩm 5 theo MS và mẫu an4.40:7.6. |
| `an4.50:13.0` | *Tassuddānaṁ* | *(không trích riêng)* | Kệ tóm tắt phẩm này: | Khôi phục tiêu đề kệ Uddāna theo [TM] và MS. |
| `an4.50:13.1` | *Samādhipañhā dve kodhā,* | *(không trích riêng)* | Tu Tập Định, Câu Hỏi, hai kinh Phẫn Nộ, | Khôi phục trọn kệ Uddāna cuối Phẩm 5 theo MS (13.1–13.4). |
| `an4.50:13.3` | *Suvidūravisākhavipallāsā,* | *(không trích riêng)* | Rất Xa Nhau, Visākha, Điên Đảo, | Khôi phục kệ Uddāna và giữ đúng dấu phụ Pāli MS 'Visākha'. |
| `an4.50:13.5` | *Paṭhamo paṇṇāsako samatto.* | *(không trích riêng)* | Phần năm mươi kinh thứ nhất kết thúc. | Khôi phục dòng kết 50 kinh đầu tiên theo [TM] và MS. |

### AN 4.51 — Kinh Nguồn Phước Thứ Nhất (*Paṭhamapuññābhisandasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.51:0.2` | *6. Puññābhisandavagga* | VI. Phẩm Nguồn Sinh Phước | 6. Phẩm Nguồn Phước | Chuẩn hóa tên phẩm theo config.py đã khóa và bỏ phương ngữ dạng cũ của 'sinh'. |
| `an4.51:0.3` | *Paṭhamapuññābhisandasutta* | 4.51. Phẩm Nguồn Sinh Phước (Với Cư Sĩ) (1) | Kinh Nguồn Phước Thứ Nhất | Chuẩn hóa tiêu đề theo config.py đã khóa (bỏ dạng cũ của 'sinh', bỏ '(Với Cư Sĩ)'). |
| `an4.51:1.1` | *Sāvatthinidānaṁ.* | Nhân duyên ở Sàvatthi | Nhân duyên tại Xá-vệ. | Áp dụng bảng địa danh quen thuộc trong Hiến pháp v1.1.0-LOCKED (Sāvatthī → Xá-vệ). |
| `an4.51:1.2` | *“Cattārome, bhikkhave, puññābhisandā kusalābhisandā sukhassāhārā sovaggikā sukhavipākā sagga...* | —Có bốn nguồn sinh phước, nguồn sinh thiện này đem lại an lạc, thuộc Thiên giới, là quả lạc dị thục, dẫn đến cõi Trời, đưa đến khả lạc, khả hỷ, khả ý, hạnh phúc, an lạc. | “Này các Tỷ-kheo, có bốn nguồn phước, nguồn thiện này nuôi dưỡng an lạc, thuộc thiên giới, trổ quả an lạc, đưa đến cõi trờ... | Khôi phục từ gọi 'Này các Tỷ-kheo' bị thiếu, bỏ phương ngữ dạng cũ của 'sinh', chỉnh kantāya thành 'khả ái' (không phải khả hỷ), hitāya thành 'lợi ích' (không phải hạnh phúc) và sukhassāhārā thành 'nuôi dưỡng an lạc'. |
| `an4.51:2.1` | *Yassa, bhikkhave, bhikkhu piṇḍapātaṁ paribhuñjamāno appamāṇaṁ cetosamādhiṁ upasampajja vihar...* | Này các Tỷ-kheo, vị Tỷ-kheo trong khi hưởng thọ đồ ăn khất thực của ai… | Này các Tỷ-kheo, vị Tỷ-kheo sử dụng đồ ăn khất thực của ai mà chứng và trú vô lượng tâm định, thì đối với người ấy có nguồ... | Khôi phục toàn văn câu bị HTMC lược '…' theo đúng MS (tương tự 3.1 và 4.1). |
| `an4.51:4.1` | *Yassa, bhikkhave, bhikkhu gilānappaccayabhesajjaparikkhāraṁ paribhuñjamāno appamāṇaṁ cetosam...* | …hưởng thọ dược phẩm trị bệnh của ai, đạt đến và an trú vô lượng tâm định… | Này các Tỷ-kheo, vị Tỷ-kheo sử dụng dược phẩm và vật dụng trị bệnh của ai mà chứng và trú vô lượng tâm định, thì đối với n... | Khôi phục đầy đủ parikkhāra (vật dụng) trong tổ hợp gilānappaccayabhesajjaparikkhāraṁ và bỏ lược '…'. |
| `an4.51:7.2` | *Bahubheravaṁ ratanavarānamālayaṁ;* | Là kho tàng cất giữ, Vô số lượng châu báu, Cũng là chỗ trú ẩn, Vô số các loại cá, | nhiều nỗi kinh hoàng, là kho tàng các châu báu quý giá; | Bám sát MS: HTMC chèn thêm 2 dòng về 'chỗ trú ẩn các loại cá' không có trong bản Mahāsaṅgīti Bilara. |
| `an4.51:7.3` | *Najjo yathā naragaṇasaṅghasevitā,* | Là chỗ các sóng lớn, | như các dòng sông được đông đảo người đời lui tới, | Đồng bộ [TM]; HTMC bỏ sót ý najjo ... naragaṇasaṅghasevitā và dịch lệch thành 'sóng lớn'. |
| `an4.51:7.4` | *Puthū savantī upayanti sāgaraṁ.* | Quy tụ chảy ra biển, | nhiều dòng chảy đều đổ về biển cả. | Đồng bộ [TM] chuẩn mực. |
| `an4.51:8.1` | *Evaṁ naraṁ annadapānavatthadaṁ,* | Cũng vậy người bố thí, Đồ ăn và đồ uống, | Cũng vậy, đối với người bố thí đồ ăn, thức uống, áo mặc, | Sửa ký tự lỗi Đ (U+00D0) thành Đ và giữ đủ vatthadaṁ (áo mặc) ngay trong câu 8.1 khớp MS. |
| `an4.51:8.3` | *Puññassa dhārā upayanti paṇḍitaṁ,* | Phước đức ùa chảy đến, | những dòng phước đức đổ về người trí ấy, | Đồng bộ [TM] chuẩn mực. |
| `an4.51:8.4` | *Najjo yathā vārivahāva sāgaran”ti.* | Như sông dẫn dòng nước, Ùa chảy vào bể cả. | như các dòng sông chở nước về biển cả.” | Đồng bộ [TM] và đóng ngoặc kép khớp 1.2. |
| `an4.51:8.5` | *Paṭhamaṁ.* | *(không trích riêng)* | Thứ nhất. | Khôi phục dòng kết số thứ tự kinh của MS bị HTMC bỏ sót. |

### AN 4.52 — Kinh Nguồn Phước Thứ Hai (*Dutiyapuññābhisandasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.52:0.3` | *Dutiyapuññābhisandasutta* | 4.52. Nguồn Sinh Phước (Với Cư Sĩ) (2) | Kinh Nguồn Phước Thứ Hai | Chuẩn hóa tiêu đề theo config.py đã khóa. |
| `an4.52:1.3` | *Idha, bhikkhave, ariyasāvako buddhe aveccappasādena samannāgato hoti:* | Ở đây, này các Tỷ-kheo, vị Thánh đệ tử thành tựu với lòng tịnh tín bất động đối với Phật; | Này các Tỷ-kheo, ở đây vị Thánh đệ tử thành tựu lòng tịnh tín bất động đối với Đức Phật: | Đồng bộ [TM]; gốc Pāli là buddhe nên dùng 'Đức Phật' đúng quy tắc Hiến pháp. |
| `an4.52:1.4` | *‘itipi so bhagavā arahaṁ sammāsambuddho vijjācaraṇasampanno sugato lokavidū anuttaro purisad...* | bậc Thế Tôn ấy là bậc Ứng Cúng, Chánh Biến Tri, Minh Hạnh Túc, Thiện Thệ, Thế Gian Giải, Vô Thượng Sĩ, Điều Ngự Trượng Phu, Thiên Nhân Sư, Phật, Thế Tôn… | ‘Thế Tôn ấy là bậc A-la-hán, Chánh Đẳng Giác, Minh Hạnh Túc, Thiện Thệ, Thế Gian Giải, Vô Thượng Điều Ngự Trượng Phu, Thiê... | Đồng bộ [TM] và thuật ngữ khóa (A-la-hán, Chánh Đẳng Giác), sửa ký tự lỗi Đ và giữ nguyên cặp cụm từ anuttaro purisadammasārathi không tách đôi. |
| `an4.52:2.2` | *‘svākkhāto bhagavatā dhammo sandiṭṭhiko akāliko ehipassiko opaneyyiko paccattaṁ veditabbo vi...* | Pháp được Thế Tôn khéo nói, thiết thực hiện tại, không có thời gian, đến để mà thấy, có khả năng hướng thượng, được người trí tự mình giác hiểu. | ‘Chánh pháp được Thế Tôn khéo thuyết giảng, thiết thực hiện tại, không bị giới hạn bởi thời gian, đến để mà thấy, có khả n... | Đồng bộ [TM] và làm rõ akāliko ('không bị giới hạn bởi thời gian'). |
| `an4.52:3.2` | *‘suppaṭipanno bhagavato sāvakasaṅgho, ujuppaṭipanno bhagavato sāvakasaṅgho, ñāyappaṭipanno b...* | Thiện hạnh là chúng đệ tử Thế Tôn… Chúng đệ tử này của Thế Tôn đáng được cung kính, đáng được tôn trọng, đáng được đảnh lễ, đáng được chắp tay, là ruộng phước vô thượng ở đời. | ‘Chúng Tăng đệ tử Thế Tôn khéo thực hành, chúng Tăng đệ tử Thế Tôn thực hành ngay thẳng, chúng Tăng đệ tử Thế Tôn thực hàn... | Đồng bộ [TM] và khôi phục phẩm tính thứ ba 'dakkhiṇeyyo' (đáng được cúng dường) bị HTMC bỏ sót (chỉ còn 4 thay vì 5 phẩm tính). |
| `an4.52:4.1` | *Puna caparaṁ, bhikkhave, ariyasāvako ariyakantehi sīlehi samannāgato hoti akhaṇḍehi acchidde...* | Lại nữa, này các Tỷ-kheo, vị Thánh đệ tử thành tựu với những giới được bậc Thánh ái kính, không bị phá hoại, không bị bể vụn, không bị điểm chấm, không bị uế nhiễm, đưa đến giải thoát, được người trí tán thán, không bị chấp thủ, đưa đến Thiền định. | Lại nữa, này các Tỷ-kheo, vị Thánh đệ tử thành tựu các giới được bậc Thánh yêu mến, không bị sứt mẻ, không bị thủng lỗ, kh... | Làm sát nghĩa bhujissehi (đem lại tự do, thoát phận nô lệ khát ái) và samādhisaṁvattanikehi (đưa đến định, không tự thêm 'Thiền'). |
| `an4.52:5.2` | *acalā suppatiṭṭhitā;* | *(không trích riêng)* | bất động, khéo an trú; | Bỏ từ đệm ‘vững vàng’, gọt còn ‘bất động, khéo an trú;’ sát 2 tính từ MS ‘acalā suppatiṭṭhitā;’ (an4_b10_R1_04 ACCEPTED). |
| `an4.52:5.3` | *Sīlañca yassa kalyāṇaṁ,* | Ai tin giới, hiền thiện, | ai có giới hạnh thật thiện mỹ, | Đồng bộ [TM]; HTMC thêm sai động từ 'tin' trong khi nguyên bản chỉ nói 'có giới hạnh thiện mỹ'. |
| `an4.52:6.4` | *amoghaṁ tassa jīvitaṁ.* | Đời sống người như vậy, Không phải đời trống rỗng, | đời sống vị ấy không uổng phí. | Đồng bộ [TM] và sửa ký tự lỗi Đ. |
| `an4.52:7.2` | *pasādaṁ dhammadassanaṁ;* | Tịnh tín và thắng pháp, | tịnh tín cùng sự thấy Chánh pháp, | Đồng bộ [TM]; sửa HTMC dịch dhammadassanaṁ thành 'thắng pháp' (lạc nghĩa). |
| `an4.52:7.3` | *Anuyuñjetha medhāvī,* | Bậc trí chú tâm niệm, | người trí nên chuyên tâm thực hành, | Đồng bộ [TM], khôi phục đúng động từ anuyuñjetha (nên chuyên tâm thực hành). |
| `an4.52:7.5` | *Dutiyaṁ.* | *(không trích riêng)* | Thứ hai. | Khôi phục dòng kết số thứ tự kinh của MS bị HTMC bỏ sót. |

### AN 4.53 — Kinh Sống Chung Thứ Nhất (*Paṭhamasaṁvāsasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.53:0.3` | *Paṭhamasaṁvāsasutta* | 4.53. Sống Chung (1) | Kinh Sống Chung Thứ Nhất | Chuẩn hóa tiêu đề theo config.py đã khóa. |
| `an4.53:1.1` | *Ekaṁ samayaṁ bhagavā antarā ca madhuraṁ antarā ca verañjaṁ addhānamaggappaṭipanno hoti.* | Một thời, Thế Tôn đang đi trên con đường giữa Madhurà và Veranja. | Một thời, Thế Tôn đang đi trên con đường giữa Madhurā và Verañjā. | Giữ chính xác dấu phụ Pāli MS 'Madhurā' và 'Verañjā'. |
| `an4.53:1.3` | *Atha kho bhagavā maggā okkamma aññatarasmiṁ rukkhamūle (…) nisīdi.* | Rồi Thế Tôn từ trên đường bước xuống, đến ngồi dưới một gốc cây, trên chỗ đã được sửa soạn. | Rồi Thế Tôn rời khỏi con đường và ngồi xuống dưới một gốc cây. | Nguyên bản MS chỉ ghi '(…)' không có 'paññatte āsane' (trên chỗ đã được sửa soạn) như dị bản HTMC dùng. |
| `an4.53:1.5` | *Disvā yena bhagavā tenupasaṅkamiṁsu; upasaṅkamitvā bhagavantaṁ abhivādetvā ekamantaṁ nisīdiṁ...* | Các nam gia chủ và nữ gia chủ… đi đến Thế Tôn, sau khi đến, đảnh lễ Thế Tôn rồi ngồi xuống một bên. Thế Tôn nói với các nam cư sĩ, nữ cư sĩ đang ngồi một bên: | Thấy vậy, họ đi đến chỗ Thế Tôn; sau khi đến, đảnh lễ Thế Tôn rồi ngồi sang một bên. Khi các nam gia chủ và nữ gia chủ ấy ... | Thống nhất dịch gahapatī ca gahapatāniyo ca là 'nam gia chủ và nữ gia chủ' xuyên suốt đoạn 1.2–1.5. |
| `an4.53:2.4` | *chavo deviyā saddhiṁ saṁvasati,* | Đê tiện nam sống chúng với Thiên nữ. | đê tiện nam sống chung với Thiên nữ, | Sửa ký tự lỗi Đ và lỗi chính tả 'sống chúng' → 'sống chung' của HTMC (tương tự 2.5). |
| `an4.53:3.2` | *Idha, gahapatayo, sāmiko hoti pāṇātipātī adinnādāyī kāmesumicchācārī musāvādī surāmerayamajj...* | Ở đây, này các Gia chủ, người chồng sát sinh, lấy của không cho, sống tà hạnh trong các dục, nói láo, đắm say rượu men rượu nấu, ác giới, tánh ác, sống ở gia đình với một tâm bị cấu uế xan tham chi phối, nhiếc mắng chưởi rủa các Sa-môn, Bà-la-môn. | Này các gia chủ, ở đây người chồng sát sinh, lấy của không cho, tà hạnh trong các dục, nói dối, uống rượu nấu, rượu men và... | Chuẩn hóa chính tả toàn dân (sinh→sinh, tánh→tính, chưởi→chửi, nói láo→nói dối), giữ đủ majja+pamādaṭṭhāyī và thứ tự surā→meraya, akkosaka→paribhāsako. |
| `an4.53:3.3` | *bhariyāpissa hoti pāṇātipātinī adinnādāyinī kāmesumicchācārinī musāvādinī surāmerayamajjapam...* | Còn người vợ cũng sát sinh… sống ở gia đình với một tâm bị cấu uế xan tham chi phối. | và người vợ của ông cũng sát sinh, lấy của không cho, tà hạnh trong các dục, nói dối, uống rượu nấu, rượu men và các chất ... | Khôi phục mệnh đề cuối 'akkosikaparibhāsikā samaṇabrāhmaṇānaṁ' bị HTMC bỏ sót hoàn toàn ở phần nói về người vợ. |
| `an4.53:5.3` | *bhariyā khvassa hoti pāṇātipātinī …pe… surāmerayamajjapamādaṭṭhāyinī dussīlā pāpadhammā macc...* | Nhưng người vợ là người sát sinh, lấy của không cho… nhiếc mắng chưởi rủa các Sa-môn, Bà-la-môn. | nhưng người vợ của ông là người sát sinh … uống rượu nấu, rượu men và các chất say gây phóng dật, ác giới, tính ác, sống ở... | Khôi phục đúng đoạn sau dấu '…pe…' theo MS và sửa phương ngữ sinh/tánh/chưởi. |
| `an4.53:7.2` | *kadariyā paribhāsakā;* | Xan tham và nhiếc mắng, | keo kiệt và hay mắng nhiếc, | Đồng bộ [TM] chuẩn mực. |
| `an4.53:8.4` | *vadaññū vītamaccharā;* | Bố thí, không xan tham, | hào phóng, xa lìa sự xan tham; | Đồng bộ [TM] chuẩn mực. |
| `an4.53:9.2` | *vadaññū vītamaccharo;* | Bố thí, không xan tham, | hào phóng, xa lìa sự xan tham; | Đồng bộ ‘rộng lượng, dứt bỏn xẻn;’ → ‘hào phóng, xa lìa sự xan tham;’ khớp an4.53:8.4, 10.1 và lô an4_b11 (an4_b10_R1_01 ACCEPTED). |
| `an4.53:11.1` | *Atthāsaṁ pacurā honti,* | Đời sống nhiều hạnh phúc Chờ đợi hai người ấy. | Lợi ích đến với họ thật dồi dào, | Sửa ký tự lỗi Đ và dịch sát atthāsaṁ pacurā honti (lợi ích/nhu cầu trở nên dồi dào). |
| `an4.53:12.1` | *Idha dhammaṁ caritvāna,* | Ở đây sống theo pháp, | Hành trì Chánh pháp ngay đời này, | Đồng bộ [TM] chuẩn mực. |
| `an4.53:12.2` | *samasīlabbatā ubho;* | Giữ cấm giới đồng đẳng, Cả hai giới hạnh lành, | cả hai đồng đẳng về giới và hạnh, | Loại dòng lặp 'Cả hai giới hạnh lành' HTMC chèn thêm không có trong MS. |
| `an4.53:12.3` | *Nandino devalokasmiṁ,* | Sống hoan hỷ Thiên giới, | họ hoan hỷ nơi cõi trời, | Đồng bộ [TM] chuẩn mực. |
| `an4.53:12.4` | *modanti kāmakāmino”ti.* | Hân hoan được thỏa mãn, Đúng với điều cầu mong. | vui hưởng mọi dục lạc như ý nguyện.” | Đồng bộ [TM], sửa ký tự lỗi Đ và đóng ngoặc kép khớp 2.1. |
| `an4.53:12.5` | *Tatiyaṁ.* | *(không trích riêng)* | Thứ ba. | Khôi phục dòng kết số thứ tự kinh của MS bị HTMC bỏ sót. |

### AN 4.54 — Kinh Sống Chung Thứ Hai (*Dutiyasaṁvāsasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.54:0.2` | *6. Puññābhisandavagga* | VI. Phẩm Nguồn Sinh Phước | 6. Phẩm Nguồn Phước | Chuẩn hóa tên phẩm theo config.py đã khóa và loại bỏ phương ngữ dạng cũ của 'sinh'. |
| `an4.54:0.3` | *Dutiyasaṁvāsasutta* | 4.54. Sống Chung (2) | Kinh Sống Chung Thứ Hai | Chuẩn hóa tiêu đề theo config.py đã khóa. |
| `an4.54:1.3` | *Chavo chavāya saddhiṁ saṁvasati,* | Đê tiện nam sống chung với đê tiện nữ. | Nam đê tiện sống chung với nữ đê tiện, | Sửa ký tự lỗi mã hóa 'Đ' (U+00D0) thành 'Đ', thuận hóa trật tự danh-tính từ tiếng Việt hiện đại cho chava ('hèn mạt/đê tiện', đối lập deva). |
| `an4.54:2.2` | *Idha, bhikkhave, sāmiko hoti pāṇātipātī adinnādāyī kāmesumicchācārī musāvādī pisuṇavāco phar...* | Ở đây, này các Tỷ-kheo, người chồng là người sát sinh, ... nói láo, ... ác tánh, ... nhiếc mắng chưởi rủa các Sa-môn, Bà-la-môn. | Ở đây, này các Tỷ-kheo, người chồng sát sinh, lấy của không cho, tà hạnh trong các dục, nói dối, nói lời chia rẽ, nói lời ... | Đổi phương ngữ 'sinh→sinh', 'tánh→tính', 'chưởi rủa→phỉ báng', thống nhất văn phong trang nghiêm ('nói dối', 'nói lời chia rẽ'), và chuẩn hóa 'các Sa-môn và Bà-la-môn' theo Hiến pháp v1.1.0-LOCKED. |
| `an4.54:2.3` | *bhariyāpissa hoti pāṇātipātinī adinnādāyinī kāmesumicchācārinī musāvādinī pisuṇavācā pharusa...* | (bị lược mất mệnh đề cuối ở người vợ) | và người vợ của người ấy cũng sát sinh, lấy của không cho, tà hạnh trong các dục, nói dối, nói lời chia rẽ, nói lời thô ác... | Khôi phục mệnh đề cuối akkosikaparibhāsikā samaṇabrāhmaṇānaṁ bị HTMC lược mất. |
| `an4.54:2.4` | *Evaṁ kho, bhikkhave, chavo chavāya saddhiṁ saṁvasati.* | Như vậy, này các Gia chủ, là đê tiện nam chung sống với đê tiện nữ. | Như vậy, này các Tỷ-kheo, là nam đê tiện sống chung với nữ đê tiện. | Sửa lỗi gọi nhầm đối tượng thính chúng: Pāli MS ghi bhikkhave (Tỷ-kheo) suốt toàn bộ an4.54, HTMC bị lẫn sang 'Gia chủ' từ an4.53. |
| `an4.54:3.1` | *Kathañca, bhikkhave, chavo deviyā saddhiṁ saṁvasati?* | Và này các Gia chủ, thế nào là đê tiện nam sống chung với Thiên nữ? | Và này các Tỷ-kheo, thế nào là nam đê tiện sống chung với thiên nữ? | Khôi phục đúng hô ngữ bhikkhave (Tỷ-kheo) theo MS. |
| `an4.54:3.3` | *bhariyā khvassa hoti pāṇātipātā paṭiviratā adinnādānā paṭiviratā kāmesumicchācārā paṭiviratā...* | (bị lược mất kāmesumicchācārā paṭiviratā; gõ nhầm 'không với tâm vị cấu uế xan tham chi phối') | nhưng người vợ của người ấy từ bỏ sát sinh, từ bỏ lấy của không cho, từ bỏ tà hạnh trong các dục, từ bỏ nói dối, từ bỏ nói... | Khôi phục giới thứ 3 bị lược (từ bỏ tà hạnh trong các dục) và sửa lỗi chính tả số hóa 'vị' trong HTMC bằng đúng nghĩa vigatamalamaccherena (tâm đã xa lìa cấu uế xan tham). |
| `an4.54:4.1` | *Kathañca, bhikkhave, devo chavāya saddhiṁ saṁvasati?* | Và này các Gia chủ, thế nào là Thiên nam sống chung với đê tiện nữ? | Và này các Tỷ-kheo, thế nào là thiên nam sống chung với nữ đê tiện? | Khôi phục đúng hô ngữ bhikkhave (Tỷ-kheo) theo MS. |
| `an4.54:5.1` | *Kathañca, bhikkhave, devo deviyā saddhiṁ saṁvasati?* | Và này các Gia chủ, thế nào là Thiên nam sống chung với Thiên nữ? | Và này các Tỷ-kheo, thế nào là thiên nam sống chung với thiên nữ? | Khôi phục đúng hô ngữ bhikkhave (Tỷ-kheo) theo MS (áp dụng đồng nhất ở 3.2, 3.4, 4.2, 4.4, 5.2, 5.4, 5.5). |
| `an4.54:6.2` | *kadariyā paribhāsakā;* | Xan tham và nhiếc mắng, | keo kiệt và hay mắng nhiếc, | Bám sát [TM] và phân biệt kadariya (keo kiệt) với macchera (xan tham). |
| `an4.54:7.4` | *vadaññū vītamaccharā;* | Bố thí, không xan tham, | hào phóng, xa lìa sự xan tham; | Bám sát [TM] và sát nghĩa vadaññū (hào phóng, đáp ứng lời xin). |
| `an4.54:8.2` | *vadaññū vītamaccharo;* | Bố thí, không xan tham, | hào phóng, xa lìa sự xan tham; | Bám sát [TM]. |
| `an4.54:10.1` | *Atthāsaṁ pacurā honti,* | Đời sống nhiều hạnh phúc, / Chờ đợi hai người ấy. | Lợi ích của họ được sung mãn, | Sát nghĩa atthāsaṁ (atthā + āsaṁ = lợi ích của họ) pacurā honti (dồi dào, sung mãn) và phāsukaṁ upajāyati (sự an ổn thoải mái phát sinh), đồng thời loại bỏ câu kệ lặp hỏng 'Cả hai giới hạnh lành' ở bản số hóa HTMC. |
| `an4.54:11.2` | *samasīlabbatā ubho;* | Giữ cấm giới đồng đẳng, / Cả hai giới hạnh lành, | cả hai đồng giới và hạnh nguyện, | Tránh nhầm với giới cấm thủ và loại bỏ dòng kệ lặp thừa trong bản HTMC; kết hợp [TM] ở 11.1, 11.3, 11.4. |

### AN 4.55 — Kinh Xứng Đôi Thứ Nhất (*Paṭhamasamajīvīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.55:0.3` | *Paṭhamasamajīvīsutta* | 4.55. Xứng Đôi (1) | Kinh Xứng Đôi Thứ Nhất | Chuẩn hóa tiêu đề theo config.py đã khóa và sửa 'Đ'→'Đ'. |
| `an4.55:1.2` | *ekaṁ samayaṁ bhagavā bhaggesu viharati susumāragire bhesakaḷāvane migadāye.* | Một thời, Thế Tôn trú ở giữa dân chúng Bhagga tại núi Sumsumàra, rừng Bhesakalà, ở vườn Nai. | Một thời, Thế Tôn trú ở giữa dân chúng Bhagga, tại Susumāragira, trong rừng Bhesakaḷā, tại Vườn Nai. | Thêm dấu phẩy ‘Một thời, Thế Tôn’ thống nhất với an4.57:1.1 và đa số TM 153/15 (R1-L07 ACCEPTED). |
| `an4.55:1.3` | *Atha kho bhagavā pubbaṇhasamayaṁ nivāsetvā pattacīvaramādāya yena nakulapituno gahapatissa n...* | gia chủ cha Nakulà | Bấy giờ, vào buổi sáng, Thế Tôn đắp y, cầm y bát, đi đến nhà của gia chủ cha Nakula; sau khi đến, Ngài ngồi xuống trên chỗ... | Sửa dấu thừa ở tên riêng Nakula (MS là nguyên âm ngắn -a, không phải Nakulà). |
| `an4.55:2.1` | *“Yato me, bhante, nakulamātā gahapatānī daharasseva daharā ānītā, nābhijānāmi nakulamātaraṁ ...* | —Từ khi nữ gia chủ mẹ Nakulà được đem về đây cho con khi con còn trẻ tuổi, con không bao giờ biết con có điều gì xâm phạm đến vợ con, cho đến ý nghĩ cũng không, chớ đừng nói gì đến thân. | “Bạch Thế Tôn, từ khi nữ gia chủ mẹ Nakula được rước về cho con lúc cả hai còn trẻ tuổi, con không nhớ mình từng phản bội ... | Bảo toàn cấu trúc đôi daharasseva daharā (cả chồng lẫn vợ đều còn trẻ), giữ đúng bhante đầu câu và sửa 'Nakulà'→'Nakula'. |
| `an4.55:3.1` | *“Ākaṅkheyyuñce, gahapatayo, ubho jānipatayo diṭṭhe ceva dhamme aññamaññaṁ passituṁ abhisampa...* | —Vậy này các Gia chủ, khi cả hai vợ và chồng muốn thấy mặt nhau ... và cả hai người là đồng tín, đồng giới, đồng thí đồng trí tuệ, thời... | “Này các gia chủ, nếu cả hai vợ chồng mong muốn được thấy nhau ngay trong hiện tại này và cũng được thấy nhau trong đời sa... | Khôi phục thức điều kiện-khuyến tấn (ce ... assu = nếu ... thì cả hai hãy ...) thay vì biến thành câu tường thuật thực tế như bản HTMC. |

### AN 4.56 — Kinh Xứng Đôi Thứ Hai (*Dutiyasamajīvīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.56:0.3` | *Dutiyasamajīvīsutta* | 4.56. Xứng Đôi (2) | Kinh Xứng Đôi Thứ Hai | Chuẩn hóa tiêu đề theo config.py đã khóa và sửa 'Đ'→'Đ'. |
| `an4.56:1.1` | *“Ākaṅkheyyuñce, bhikkhave, ubho jānipatayo diṭṭhe ceva dhamme aññamaññaṁ passituṁ abhisampar...* | (Kinh này giống như kinh trước, nhưng chỉ bắt đầu với lời của Thế Tôn dạy và nói cho các Tỷ-kheo). | “Này các Tỷ-kheo, nếu cả hai vợ chồng mong muốn được thấy nhau ngay trong hiện tại này và cũng được thấy nhau trong đời sa... | HTMC rút gọn toàn bộ bài kinh bằng 1 dòng chú thích; khôi phục đầy đủ 1-1 chính văn và toàn bộ 12 dòng kệ an4.56:2.1–4.4 đồng nhất với an4.54–4.55. |

### AN 4.57 — Kinh Suppavāsā (*Suppavāsāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.57:0.3` | *Suppavāsāsutta* | 4.57. Suppavàsà | Kinh Suppavāsā | Chuẩn hóa tiêu đề theo config.py đã khóa và khôi phục đúng dấu phụ Pāli MS Suppavāsā. |
| `an4.57:1.1` | *Ekaṁ samayaṁ bhagavā koliyesu viharati pajjanikaṁ nāma koliyānaṁ nigamo.* | Một thời, Thế Tôn trú ở giữa dân chúng Koli tại thị trấn của dân chúng Koli tên là Sajjanela. | Một thời, Thế Tôn trú ở giữa dân chúng Koliya, tại thị trấn của dân chúng Koliya tên là Pajjanika. | Dị bản địa danh: MS đọc Pajjanika (HTMC theo dị bản Sajjanela); chuẩn hóa theo đúng nguyên bản MS Pajjanika và dân tộc Koliya. |
| `an4.57:1.2` | *Atha kho bhagavā pubbaṇhasamayaṁ nivāsetvā pattacīvaramādāya yena suppavāsāya koliyadhītuyā ...* | Suppavàsà, người dân Koli | Bấy giờ, vào buổi sáng, Thế Tôn đắp y, cầm y bát, đi đến nhà của Suppavāsā, con gái dòng Koliya (Koliyadhītā); sau khi đến... | Khôi phục chính xác dấu phụ MS Suppavāsā và ghi nhận trọn nghĩa koliyadhītā (con gái dòng Koliya — Koliyadhītā). |
| `an4.57:1.3` | *Atha kho suppavāsā koliyadhītā bhagavantaṁ paṇītena khādanīyena bhojanīyena sahatthā santapp...* | (bị lược mất tính từ paṇītena) | Bấy giờ, Suppavāsā, con gái dòng Koliya, tự tay làm cho Thế Tôn thỏa mãn và tận tình dâng mời các món ăn loại cứng và loại... | Chỉnh theo đúng trật tự ‘santappesi sampavāresi’ và TM thành ‘tự tay làm cho Thế Tôn thỏa mãn và tận tình dâng mời các món ăn loại cứng và loại mềm thượng hạng.’ (R1-I03 MODIFIED). |
| `an4.57:2.1` | *“Bhojanaṁ, suppavāse, dentī ariyasāvikā paṭiggāhakānaṁ cattāri ṭhānāni deti.* | —Các Thánh nữ đệ tử khi bố thí đồ ăn, này Suppavàsà, bố thí bốn sự cho những người nhận. | “Này Suppavāsā, khi vị Thánh nữ đệ tử bố thí thức ăn, nàng trao cho những người nhận bốn điều. | Sửa số ít ariyasāvikā (vị Thánh nữ đệ tử) thay vì số nhiều 'Các Thánh nữ đệ tử' và khôi phục dấu phụ Suppavāsā. |
| `an4.57:3.6` | *Mahapphalā lokavidūna vaṇṇitā.* | Bậc hiểu biết thế gian, / Có lời tán thán nàng, | đem lại quả lớn, được các bậc hiểu biết thế gian tán thán. | Sửa chủ thể được tán thán (sā dakkhiṇā — lễ cúng dường ấy, không phải 'nàng') và số nhiều genitive lokavidūna (các bậc hiểu biết thế gian). |
| `an4.57:4.1` | *Etādisaṁ yaññamanussarantā,* | Ức niệm tế đàn vậy, | Những ai tùy niệm lễ cúng dường như thế, | Thống nhất thuật ngữ khóa anussati/anussarati = tùy niệm (Hiến pháp v1.1.0-LOCKED); đồng thời ở 4.4 bám sát [TM]. |

### AN 4.58 — Kinh Sudatta (*Sudattasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.58:0.3` | *Sudattasutta* | 4.58. Sudatta | Kinh Sudatta | Chuẩn hóa tiêu đề theo config.py đã khóa. |
| `an4.58:1.1` | *Atha kho anāthapiṇḍiko gahapati yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavantaṁ abhivā...* | Rồi gia chủ Anàthapindika đi đến Thế Tôn... | Bấy giờ, gia chủ Anāthapiṇḍika đi đến chỗ Thế Tôn; sau khi đến, đảnh lễ Thế Tôn rồi ngồi xuống một bên. Khi gia chủ Anātha... | Bám sát [TM] và khôi phục dấu phụ Pāli MS Anāthapiṇḍika. |
| `an4.58:4.1` | *So āyudāyī vaṇṇadāyī,* | Vị bố thí thọ mạng, / Vị bố thí sức mạnh, / Người bố thí sức mạnh, | Người trao thọ mạng, trao dung sắc, | Khôi phục vaṇṇadāyī (dung sắc) và sukhaṁ (an lạc ở 4.2) bị bản số hóa HTMC bỏ sót và lặp sai 'sức mạnh'. |
| `an4.58:4.4` | *yattha yatthūpapajjatī”ti.* | Dầu sinh tại chỗ nào. | dù tái sinh ở bất cứ nơi nào.” | Đổi phương ngữ 'sinh→tái sinh' sát nghĩa upapajjati. |

### AN 4.59 — Kinh Thức Ăn (*Bhojanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.59:0.3` | *Bhojanasutta* | 4.59. Các Đồ Ăn | Kinh Thức Ăn | Chuẩn hóa tiêu đề theo config.py đã khóa và sửa 'Đ'→'Đ'. |
| `an4.59:2.1` | *Yo saññatānaṁ paradattabhojinaṁ,* | Sống bố thí người khác, | Ai đối với những bậc chế ngự, sống nhờ của thí, | Sửa lỗi ngược nghĩa nghiêm trọng ở HTMC: paradattabhojin là 'ăn thức ăn do người khác bố thí' (bậc xuất gia sống nhờ khất thực), không phải 'bố thí người khác'. |

### AN 4.60 — Kinh Bổn Phận Gia Chủ (*Gihisāmīcisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.60:0.3` | *Gihisāmīcisutta* | 4.60. Bổn Phận Người Gia Chủ | Kinh Bổn Phận Gia Chủ | Chuẩn hóa tiêu đề theo config.py đã khóa. |
| `an4.60:2.3` | *Idha, gahapati, ariyasāvako bhikkhusaṅghaṁ paccupaṭṭhito hoti cīvarena, bhikkhusaṅghaṁ paccu...* | hộ trì chúng Tỷ-kheo, hộ trì chúng Tỷ-kheo với y, ... dược phẩm trị bệnh. | Ở đây, này gia chủ, vị Thánh đệ tử hộ trì chúng Tỷ-kheo bằng y phục, hộ trì chúng Tỷ-kheo bằng thức ăn khất thực, hộ trì c... | Bỏ cụm lặp dư đầu câu của HTMC (từ 5 vế về đúng 4 vế MS) và bổ sung nghĩa parikkhāra (vật dụng trị bệnh). |
| `an4.60:3.3` | *Sammaggate sīlavante,* | Bậc sở hành chơn chánh, | đối với những bậc chánh hạnh, giữ giới, | Đổi phương ngữ 'chơn chánh' sang chính tả toàn dân 'chánh hạnh'. |
| `an4.60:4.8` | *Puññābhisandavaggo paṭhamo.* | (HTMC bỏ qua dòng kết phẩm và kệ Uddāna) | Phẩm Nguồn Phước (Puññābhisandavagga) là phẩm thứ nhất. | Khôi phục trọn dòng kết phẩm theo MS; paṭhamo đánh dấu đây là phẩm thứ nhất của năm mươi kinh thứ hai (Dutiyapaṇṇāsaka, tức phẩm 6 toàn bộ AN 4). |
| `an4.60:5.0` | *Tassuddānaṁ* | (không có trong HTMC) | Kệ tóm tắt phẩm này: | Khôi phục tiêu đề kệ Uddāna cuối Phẩm 6 theo đúng [TM] và MS (cùng toàn bộ 4 dòng kệ 5.1–5.4). |

### AN 4.61 — Kinh Nghiệp Đáng Có (*Pattakammasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.61:0.2` | *7. Pattakammavagga* | VII. Phẩm Nghiệp Công Đức | 7. Phẩm Nghiệp Đáng Có | Chuẩn hóa tên phẩm theo config.py đã khóa và tẩy ký tự Eth (U+00D0→Đ). |
| `an4.61:0.3` | *Pattakammasutta* | 4.61. Bốn Nghiệp Công Đức | Kinh Nghiệp Đáng Có | Chuẩn hóa tiêu đề theo config.py đã khóa và tẩy ký tự Eth (U+00D0→Đ). |
| `an4.61:1.1` | *Atha kho anāthapiṇḍiko gahapati yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavantaṁ abhivā...* | Rồi gia chủ Anàthapindika đi đến Thế Tôn, sau khi đến, đảnh lễ Thế Tôn, rồi ngồi xuống một bên. Thế Tôn nói với gia chủ Anàthapindika đang ngồi một bên: | Bấy giờ, gia chủ Anāthapiṇḍika đi đến chỗ Thế Tôn; sau khi đến, đảnh lễ Thế Tôn rồi ngồi xuống một bên. Khi gia chủ Anātha... | Đồng bộ [TM] và bảo toàn đầy đủ dấu phụ Pāli MS Anāthapiṇḍika (HTMC mất dấu nặng/trường âm). |
| `an4.61:2.1` | *“Cattārome, gahapati, dhammā iṭṭhā kantā manāpā dullabhā lokasmiṁ.* | —Có bốn pháp này, này Gia chủ, khả lạc, khả hỷ, khả ý, khó được ở đời. | “Này gia chủ, có bốn pháp này khả lạc, khả ái, khả ý, khó được ở đời. | Hiệu đính kanta = khả ái (được yêu thích, đáng mến) thay vì khả hỷ; thay gạch đầu dòng bằng ngoặc kép cong chuẩn MS. |
| `an4.61:2.3` | *Bhogā me uppajjantu sahadhammenāti, ayaṁ paṭhamo dhammo iṭṭho kanto manāpo dullabho lokasmiṁ.* | “Mong rằng tài sản khởi lên cho ta đúng pháp”. Đây là pháp thứ nhất, khả lạc, khả hỷ, khả ý, khó được ở đời. | ‘Mong rằng tài sản sinh khởi cho ta đúng pháp.’ Đây là pháp thứ nhất khả lạc, khả ái, khả ý, khó được ở đời. | Tẩy ký tự Eth (U+00D0→Đ), chuẩn hóa uppajjantu = sinh khởi, kanta = khả ái, và dùng ngoặc đơn cong lồng trong lời thoại Thế Tôn. |
| `an4.61:3.1` | *Bhoge laddhā sahadhammena yaso me āgacchatu saha ñātīhi saha upajjhāyehīti, ayaṁ dutiyo dham...* | “Tài sản đã được đúng pháp, mong rằng tiếng tốt được đồn về ta, cùng với bà con, và các bậc Thầy”. Đây là pháp thứ hai, khả lạc… khó được ở đời. | ‘Sau khi có được tài sản đúng pháp, mong rằng danh tiếng đến với ta cùng với bà con và các bậc thầy.’ Đây là pháp thứ hai ... | Khôi phục đầy đủ chuỗi tính từ MS bị HTMC lược bỏ (khả lạc…), chuẩn hóa ký tự Eth (U+00D0)→Đ và kanta = khả ái. |
| `an4.61:4.1` | *Bhoge laddhā sahadhammena yasaṁ laddhā saha ñātīhi saha upajjhāyehi ciraṁ jīvāmi dīghamāyuṁ ...* | “Tài sản đã được đúng pháp, tiếng tốt đã được đồn về ta, cùng với bà con, và các bậc Thầy, mong rằng ta sống lâu, hộ trì thọ mạng kéo dài”. Đây là pháp thứ ba, khả lạc… khó được ở đời. | ‘Sau khi có được tài sản đúng pháp, có được danh tiếng cùng với bà con và các bậc thầy, mong rằng ta sống lâu, gìn giữ thọ... | Khôi phục đầy đủ chuỗi tính từ MS bị HTMC lược bỏ, chuẩn hóa ký tự Eth (U+00D0)→Đ và kanta = khả ái. |
| `an4.61:5.1` | *Bhoge laddhā sahadhammena yasaṁ laddhā saha ñātīhi saha upajjhāyehi ciraṁ jīvitvā dīghamāyuṁ...* | “Tài sản đã được đúng pháp, tiếng tốt đã được đồn về ta, cùng với bà con, và các bậc Thầy, sau khi được sống lâu, hộ trì thọ mạng kéo dài, mong rằng khi thân hoại mạng chung, ta sinh lên cõi thiện, cõi Trời, cõi đời này”. Đây là pháp thứ tư, khả lạc… khó được ở đời. | ‘Sau khi có được tài sản đúng pháp, có được danh tiếng cùng với bà con và các bậc thầy, sau khi đã sống lâu và gìn giữ thọ... | Loại bỏ cụm thừa sai nghĩa 'cõi đời này' của HTMC (gốc chỉ có sugatiṁ saggaṁ lokaṁ = cõi lành, cõi trời); đổi sinh→tái sinh; khôi phục chuỗi tính từ lược bỏ và sửa ký tự Eth (U+00D0)→Đ. |
| `an4.61:6.3` | *Saddhāsampadā, sīlasampadā, cāgasampadā, paññāsampadā.* | Đầy đủ lòng tin, đầy đủ giới, đầy đủ bố thí, đầy đủ trí tuệ. | Thành tựu lòng tin, thành tựu giới, thành tựu bố thí, thành tựu trí tuệ. | Thống nhất dịch sampadā = thành tựu (tương đồng ý nghĩa thành tựu trọn vẹn) và tẩy ký tự Eth (U+00D0→Đ). |
| `an4.61:7.3` | *‘itipi so bhagavā arahaṁ sammāsambuddho vijjācaraṇasampanno sugato lokavidū anuttaro purisad...* | Vị này là bậc A-la-hán, Chánh Đẳng Giác, Minh Hạnh Túc, Thiện Thệ, Thế Gian Giải, Vô Thượng Sĩ, Điều Ngự Trượng Phu, Thiên Nhân Sư, Phật, Thế Tôn. | ‘Thật vậy, Thế Tôn ấy là bậc A-la-hán, Chánh Đẳng Giác, Minh Hạnh Túc, Thiện Thệ, Thế Gian Giải, bậc Điều Ngự Trượng Phu v... | Giữ nguyên itipi so bhagavā (Thật vậy, Thế Tôn ấy), gắn anuttaro bổ nghĩa trực tiếp purisadammasārathi theo đúng ngữ pháp MS, dùng ngoặc đơn cong và tẩy ký tự Eth (U+00D0)→Đ. |
| `an4.61:8.2` | *Idha, gahapati, ariyasāvako pāṇātipātā paṭivirato hoti …pe… surāmerayamajjapamādaṭṭhānā paṭi...* | Ở đây, này Gia chủ, vị Thánh đệ tử từ bỏ sát sinh… từ bỏ đắm say rượu men, rượu nấu. | Ở đây, này gia chủ, vị Thánh đệ tử từ bỏ sát sinh… từ bỏ rượu nấu, rượu men và các chất say gây phóng dật. | Đổi thứ tự từ nguyên ‘rượu men, rượu nấu’ → ‘rượu nấu, rượu men’ (I2 ACCEPTED). |
| `an4.61:9.2` | *Idha, gahapati, ariyasāvako vigatamalamaccherena cetasā agāraṁ ajjhāvasati muttacāgo payatap...* | Ở đây, này Gia chủ, vị Thánh đệ tử sống ở gia đình, tâm không bị cấu uế xan tham chi phối, bố thí rộng rãi, với bàn tay rộng mở, ưa thích từ bỏ, sẵn sàng để được yêu cầu, vui thích san sẻ vật bố thí. | Ở đây, này gia chủ, vị Thánh đệ tử sống tại gia với tâm thoát khỏi cấu uế xan tham, rộng lòng bố thí, bàn tay luôn rộng mở... | Chỉnh sát vigatamalamaccherena (tâm thoát khỏi cấu uế xan tham thay vì 'bị chi phối') và dānasaṁvibhāgarato (cho đi và san sẻ). |
| `an4.61:10.2` | *Abhijjhāvisamalobhābhibhūtena, gahapati, cetasā viharanto akiccaṁ karoti, kiccaṁ aparādheti.* | Này Gia chủ, sống với tâm bị dục tham chinh phục, làm việc không nên làm, không làm việc nên làm. | Này gia chủ, sống với tâm bị tham dục và tham lam bất chính chi phối, người ta làm điều không nên làm, bỏ lỡ điều nên làm. | Phục hồi đủ thành tố ghép abhijjhā-visamalobha (tham dục và tham lam bất chính; HTMC giản lược thành 'dục tham') và nghĩa aparādheti (bỏ lỡ/làm hỏng). |
| `an4.61:10.4` | *Byāpādābhibhūtena, gahapati, cetasā viharanto akiccaṁ karoti, kiccaṁ aparādheti.* | Này Gia chủ, sống với tâm vị sân hận chinh phục… | Này gia chủ, sống với tâm bị sân hận chi phối, người ta làm điều không nên làm, bỏ lỡ điều nên làm. | Sửa lỗi đánh máy HTMC ('tâm vị'→'tâm bị') và khôi phục nguyên văn đoạn lược. |
| `an4.61:10.5` | *Akiccaṁ karonto kiccaṁ aparādhento yasā ca sukhā ca dhaṁsati.* | (lược bỏ trong dấu …) | Vì làm điều không nên làm và bỏ lỡ điều nên làm, người ấy đánh mất danh tiếng và an lạc. | Khôi phục đầy đủ phân đoạn Bilara MS bị HTMC và EN Sujato lược bỏ. |
| `an4.61:10.6` | *Thinamiddhābhibhūtena, gahapati, cetasā viharanto akiccaṁ karoti kiccaṁ aparādheti.* | sống với tâm bị hôn trầm thụy miên chinh phục… | Này gia chủ, sống với tâm bị hôn trầm và thụy miên chi phối, người ta làm điều không nên làm, bỏ lỡ điều nên làm. | Khôi phục đầy đủ câu MS bị HTMC lược bỏ. |
| `an4.61:10.7` | *Akiccaṁ karonto kiccaṁ aparādhento yasā ca sukhā ca dhaṁsati.* | (lược bỏ trong dấu …) | Vì làm điều không nên làm và bỏ lỡ điều nên làm, người ấy đánh mất danh tiếng và an lạc. | Khôi phục đầy đủ phân đoạn Bilara MS bị HTMC và EN Sujato lược bỏ. |
| `an4.61:10.8` | *Uddhaccakukkuccābhibhūtena, gahapati, cetasā viharanto akiccaṁ karoti, kiccaṁ aparādheti.* | sống với tâm bị trạo hối chinh phục… | Này gia chủ, sống với tâm bị trạo cử và hối quá chi phối, người ta làm điều không nên làm, bỏ lỡ điều nên làm. | Khôi phục đầy đủ câu MS bị HTMC lược bỏ và diễn rõ hai chi uddhacca-kukkucca (trạo cử và hối quá). |
| `an4.61:10.9` | *Akiccaṁ karonto kiccaṁ aparādhento yasā ca sukhā ca dhaṁsati.* | (lược bỏ trong dấu …) | Vì làm điều không nên làm và bỏ lỡ điều nên làm, người ấy đánh mất danh tiếng và an lạc. | Khôi phục đầy đủ phân đoạn Bilara MS bị HTMC và EN Sujato lược bỏ. |
| `an4.61:11.1` | *Sa kho so, gahapati, ariyasāvako abhijjhāvisamalobho cittassa upakkilesoti, iti viditvā abhi...* | Này Gia chủ, Thánh đệ tử ấy, sau khi biết được dục tham là uế nhiễm của tâm, từ bỏ dục tham, uế nhiễm của tâm; | Này gia chủ, vị Thánh đệ tử ấy biết rõ rằng: ‘Tham dục và tham lam bất chính là uế nhiễm của tâm,’ nhờ vậy từ bỏ tham dục ... | Đồng bộ abhijjhāvisamalobha = tham dục và tham lam bất chính và giữ ngoặc đơn cong đánh dấu lời tư duy (iti). |
| `an4.61:12.6` | *Ayaṁ vuccati, gahapati, ariyasāvako mahāpañño puthupañño āpātadaso paññāsampanno.* | này Gia chủ, đây gọi là vị Thánh đệ tử có đại trí tuệ, có trí tuệ rộng lớn, bước vào giới vức minh kiến, đầy đủ trí tuệ. | này gia chủ, vị Thánh đệ tử này được gọi là bậc có trí tuệ lớn, có trí tuệ rộng lớn, thấy rõ điều cốt yếu, thành tựu trí tuệ. | Sửa lỗi chính tả HTMC ('giới vức') và hiệu đính āpātadaso = thấy rõ điều cốt yếu/sự việc hiện tiền. |
| `an4.61:13.1` | *Sa kho so, gahapati, ariyasāvako uṭṭhānavīriyādhigatehi bhogehi bāhābalaparicitehi sedāvakkh...* | Vị Thánh đệ tử ấy, này Gia chủ, với tài sản thâu hoạch được do nỗ lực tinh tấn, tích lũy do sức mạnh cánh tay, do mồ hôi đổ ra, đúng pháp, thâu hoạch đúng pháp, là người đã làm bốn hành động. | Này gia chủ, với tài sản đạt được nhờ nỗ lực tinh tấn, tích lũy bằng sức mạnh cánh tay, tưới đẫm mồ hôi, chân chính và có ... | Thống nhất pattakammāni = bốn nghiệp đáng có khớp tiêu đề khóa config.py. |
| `an4.61:13.3` | *Idha, gahapati, ariyasāvako uṭṭhānavīriyādhigatehi bhogehi bāhābalaparicitehi sedāvakkhitteh...* | tự làm mình an lạc, hoan hỷ, chơn chánh đem lại an lạc; | Ở đây, này gia chủ, vị Thánh đệ tử với tài sản đạt được nhờ nỗ lực tinh tấn, tích lũy bằng sức mạnh cánh tay, tưới đẫm mồ ... | Đổi phương ngữ chơn chánh→chân chính và sát nghĩa pariharati (gìn giữ, duy trì sự an lạc). |
| `an4.61:13.5` | *Puttadāradāsakammakaraporise sukheti pīṇeti sammā sukhaṁ pariharati.* | giúp vợ con, người phục vụ, người làm công được an lạc, hoan hỷ, chơn chánh đem lại an lạc; | làm cho con cái, vợ, tôi tớ, người làm công và gia nhân an lạc, mãn nguyện, gìn giữ sự an lạc ấy một cách đúng đắn; | Khôi phục thứ tự MS (putta-dāra = con cái, vợ) và đủ 3 hạng người phụ thuộc (dāsa, kammakara, porisa = tôi tớ, người làm công, gia nhân); đổi chơn→chân. |
| `an4.61:15.1` | *Puna caparaṁ, gahapati, ariyasāvako uṭṭhānavīriyādhigatehi bhogehi bāhābalaparicitehi sedāva...* | Lại nữa, này Gia chủ, vị Thánh đệ tử với tài sản… thâu hoạch đúng pháp. Với tài sản ấy, vị ấy tổ chức năm loại lễ hiến cúng; | Lại nữa, này gia chủ, với tài sản đạt được nhờ nỗ lực tinh tấn, tích lũy bằng sức mạnh cánh tay, tưới đẫm mồ hôi, chân chí... | Khôi phục đầy đủ chuỗi tính từ tài sản MS bị HTMC lược bỏ bằng dấu …. |
| `an4.61:15.2` | *ñātibaliṁ, atithibaliṁ, pubbapetabaliṁ, rājabaliṁ, devatābaliṁ.* | *(không trích riêng)* | hiến cúng cho bà con, hiến cúng cho khách, hiến cúng cho tổ tiên đã khuất, nộp thuế cho vua, và hiến cúng cho chư Thiên. | Đổi rājabaliṁ ‘hiến cúng cho vua’ → ‘nộp thuế cho vua’ (L4 ACCEPTED). |
| `an4.61:16.1` | *Puna caparaṁ, gahapati, ariyasāvako uṭṭhānavīriyādhigatehi bhogehi bāhābalaparicitehi sedāva...* | Lại nữa, này Gia chủ, Thánh đệ tử với tài sản… thâu hoạch đúng pháp, đối với những vị Sa-môn, Bà-la-môn sống từ bỏ kiêu mạn, phóng dật, an trú trên nhẫn nhục, nhu hòa, an tịnh tự mình, nhiếp phục tự mình, làm lắng dịu tự mình; đối với những Sa-môn, Bà-la-môn như vậy, vị ấy tổ chức sự cúng dường tối thượng, thuộc về cõi Trời, đem đến quả lạc dị thục, đưa đến Thiên giới. | Lại nữa, này gia chủ, với tài sản đạt được nhờ nỗ lực tinh tấn, tích lũy bằng sức mạnh cánh tay, tưới đẫm mồ hôi, chân chí... | Bỏ lặp giới từ ‘đối với ... cho ...’ bằng cấu trúc tương quan ‘những vị Sa-môn và Bà-la-môn nào ... cho những vị Sa-môn và Bà-la-môn như vậy’ (L5 ACCEPTED). |
| `an4.61:18.2` | *Vitiṇṇā āpadāsu me;* | Chính nhờ các tài sản, Do ta tránh tai họa, | Các tai họa đã được ta vượt qua; | Dịch sát vitiṇṇā (đã vượt qua) thay vì cách diễn ý tách câu của HTMC. |
| `an4.61:18.3` | *Uddhaggā dakkhiṇā dinnā,* | Ta cúng dường tối thượng, | Lễ cúng dường hướng thượng đã dâng trao, | Hiệu đính uddhaggā = hướng thượng (đưa lên cõi trên), đồng bộ với đoạn văn xuôi an4.61:16.1. |
| `an4.61:20.3` | *Idheva naṁ pasaṁsanti,* | Đời này được tán thán, | Ngay đời này người ta khen ngợi người ấy, | Đồng bộ [TM] chuẩn toàn kho và tẩy ký tự Eth (U+00D0→Đ). |
| `an4.61:20.4` | *pecca sagge pamodatī”ti.* | Đời sau được hoan hỷ, Trên cảnh giới chư Thiên. | Qua đời, người ấy vui cõi trời.” | Đồng bộ [TM] chuẩn toàn kho và đúng cấu trúc 1 câu kệ MS thay vì tách 2 dòng. |

### AN 4.62 — Kinh Không Nợ (*Ānaṇyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.62:0.3` | *Ānaṇyasutta* | 4.62. Không Nợ | Kinh Không Nợ | Chuẩn hóa tiêu đề theo config.py đã khóa. |
| `an4.62:1.1` | *Atha kho anāthapiṇḍiko gahapati yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavantaṁ abhivā...* | Rồi gia chủ Anàthapindika đi đến Thế Tôn, sau khi đến, ngồi xuống một bên. Thế Tôn nói với gia chủ Anàthapindika đang ngồi một bên: | Bấy giờ, gia chủ Anāthapiṇḍika đi đến chỗ Thế Tôn; sau khi đến, đảnh lễ Thế Tôn rồi ngồi xuống một bên. Khi gia chủ Anātha... | Khôi phục hành động abhivādetvā (đảnh lễ Thế Tôn) bị HTMC bỏ sót, chuẩn hóa dấu phụ Anāthapiṇḍika theo [TM]. |
| `an4.62:2.1` | *“Cattārimāni, gahapati, sukhāni adhigamanīyāni gihinā kāmabhoginā kālena kālaṁ samayena sama...* | —Có bốn loại an lạc này, ngày Gia chủ, người tại gia thọ hưởng các dục thâu hoạch được, tùy thời gian, tùy thời cơ khởi lên cho vị ấy. | “Này gia chủ, có bốn loại an lạc này mà người tại gia thọ hưởng các dục có thể đạt được tùy thời, tùy dịp. | Sửa lỗi đánh máy HTMC ('ngày Gia chủ'→'Này gia chủ') và dùng ngoặc kép cong chuẩn MS. |
| `an4.62:2.3` | *Atthisukhaṁ, bhogasukhaṁ, ānaṇyasukhaṁ, anavajjasukhaṁ.* | Lạc sở hữu, lạc thọ dụng, lạc không mắc nợ, lạc không phạm tội. | Lạc sở hữu, lạc thọ dụng, lạc không nợ, và lạc không lỗi lầm. | Hiệu đính anavajjasukha = lạc không lỗi lầm (rộng và chuẩn hơn 'không phạm tội'); thống nhất bhogasukha = lạc thọ dụng toàn bài. |
| `an4.62:3.3` | *So ‘bhogā me atthi uṭṭhānavīriyādhigatā bāhābalaparicitā sedāvakkhittā dhammikā dhammaladdhā...* | Vị ấy suy nghĩ: “Ta có tài sản, thâu hoạch được do nỗ lực tinh tấn, tích lũy được do sức mạnh cánh tay… thâu hoạch đúng pháp.” | Vị ấy nghĩ: ‘Ta có tài sản đạt được nhờ nỗ lực tinh tấn, tích lũy bằng sức mạnh cánh tay, tưới đẫm mồ hôi, chân chính và c... | Khôi phục đầy đủ chuỗi tính từ MS bị HTMC lược bỏ và dùng ngoặc đơn cong lồng trong lời thoại. |
| `an4.62:4.1` | *Katamañca, gahapati, bhogasukhaṁ?* | Và này, thế nào là lạc tài sản? | Và này gia chủ, thế nào là lạc thọ dụng? | Khôi phục từ hô gọi gahapati bị HTMC lược và thống nhất bhogasukha = lạc thọ dụng (khớp mục 2.3). |
| `an4.62:4.4` | *Idaṁ vuccati, gahapati, bhogasukhaṁ.* | Này Gia chủ, đây gọi là lạc tài sản. | Này gia chủ, đây gọi là lạc thọ dụng. | Thống nhất bhogasukha = lạc thọ dụng với mục 2.3 và 4.1. |
| `an4.62:7.2` | *Atho atthisukhaṁ paraṁ;* | Nhớ đến lạc sở hữu, | Cùng lạc sở hữu nữa; | Hiệu đính atho ... paraṁ = và thêm / cùng ... nữa (HTMC dịch thành 'Nhớ đến' không có trong Pāli). |
| `an4.62:8.2` | *ubho bhoge sumedhaso;* | Sáng suốt cả hai phần, | Hiểu thấu cả hai phần hưởng thụ: | Đúng cú pháp: sumedhaso (bậc sáng suốt) là chủ ngữ của jānāti (hiểu thấu), tân ngữ là ubho bhoge (cả hai loại an lạc). |

### AN 4.63 — Kinh Phạm Thiên (*Brahmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.63:0.3` | *Brahmasutta* | 4.63. Bằng Với Phạm Thiên | Kinh Phạm Thiên | Chuẩn hóa tiêu đề theo config.py đã khóa. |
| `an4.63:1.1` | *“Sabrahmakāni, bhikkhave, tāni kulāni yesaṁ puttānaṁ mātāpitaro ajjhāgāre pūjitā honti.* | —Những gia đình nào, này các Tỷ-kheo, các cha mẹ được các con đảnh lễ cúng dường ở trong nhà, những gia đình ấy được xem là giống như Phạm thiên. | “Này các Tỷ-kheo, những gia đình nào mà con cái tôn kính cha mẹ ở trong nhà, những gia đình ấy có Phạm thiên. | Đồng bộ [TM]; sát nghĩa tiền tố sa- (sabrahmakāni = có Phạm thiên, không phải chỉ 'giống như'). |
| `an4.63:1.3` | *Sapubbadevatāni, bhikkhave, tāni kulāni yesaṁ puttānaṁ mātāpitaro ajjhāgāre pūjitā honti.* | những gia đình ấy, này các Tỷ-kheo, được xem là giống như chư Thiên thời trước. | Này các Tỷ-kheo, những gia đình nào mà con cái tôn kính cha mẹ ở trong nhà, những gia đình ấy có chư Thiên thuở ban đầu. | Đồng bộ [TM] và sát nghĩa sapubbadevatāni. |
| `an4.63:2.6` | *Bahukārā, bhikkhave, mātāpitaro, puttānaṁ āpādakā posakā imassa lokassa dassetāroti.* | Này các Tỷ-kheo, vì mẹ cha giúp đỡ rất nhiều cho các con, nuôi dưỡng chúng lớn và giới thiệu chúng vào đời này. | Này các Tỷ-kheo, cha mẹ có công ơn rất lớn đối với con cái: chăm lo, nuôi dưỡng và chỉ cho con cái thấy thế giới này. | Sát nghĩa āpādakā posakā imassa lokassa dassetāro (chăm lo, nuôi dưỡng, chỉ cho thấy thế giới này). |
| `an4.63:3.1` | *Brahmāti mātāpitaro,* | Mẹ cha gọi Phạm thiên, | Cha mẹ là ‘Phạm thiên’, | Đồng bộ [TM] và giữ ngoặc đơn cong đánh dấu định danh. |
| `an4.63:4.5` | *Ucchādanena nhāpanena,* | Thoa bóp cả thân mình, | Bằng việc thoa bóp, việc tắm gội, | Đồng bộ [TM] và khôi phục nhāpanena (tắm gội) đúng vị trí dòng 4.5. |
| `an4.63:5.3` | *Idheva naṁ pasaṁsanti,* | Đời này người hiền khen, | Ngay đời này khen ngợi người ấy, | Đồng bộ [TM] chuẩn toàn kho và tẩy ký tự Eth (U+00D0→Đ). |

### AN 4.64 — Kinh Địa Ngục (*Nirayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.64:0.3` | *Nirayasutta* | 4.64. Địa Ngục | Kinh Địa Ngục | Chuẩn hóa tiêu đề theo config.py đã khóa và tẩy ký tự Eth (U+00D0→Đ). |
| `an4.64:1.1` | *“Catūhi, bhikkhave, dhammehi samannāgato yathābhataṁ nikkhitto evaṁ niraye.* | —Thành tựu với bốn pháp, này các Tỷ-kheo, như vậy tương xứng bị rơi vào địa ngục. | “Này các Tỷ-kheo, người thành tựu bốn pháp thì như thể bị đưa thẳng vào đặt xuống địa ngục. | Dịch rõ thành ngữ yathābhataṁ nikkhitto evaṁ niraye (như vật mang đến đặt thẳng xuống địa ngục). |
| `an4.64:1.3` | *Pāṇātipātī hoti, adinnādāyī hoti, kāmesumicchācārī hoti, musāvādī hoti—* | Sát sinh, lấy của không cho, tà hạnh trong các dục, nói láo. | Sát sinh, lấy của không cho, tà hạnh trong các dục, nói dối. | Đổi phương ngữ sinh→sinh và chuẩn hóa văn phong musāvādī = nói dối (thay 'nói láo'). |
| `an4.64:2.2` | *Musāvādo ca vuccati;* | Cái được gọi nói láo, | Cùng điều gọi là nói dối, | Đồng bộ [TM] và nâng văn phong chuẩn mực ('nói dối'). |

### AN 4.65 — Kinh Sắc Tướng (*Rūpasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.65:0.3` | *Rūpasutta* | 4.65. Hình Thức Bên Ngoài | Kinh Sắc Tướng | Chuẩn hóa tiêu đề theo config.py đã khóa. |
| `an4.65:1.1` | *“Cattārome, bhikkhave, puggalā santo saṁvijjamānā lokasmiṁ.* | —Có bốn hạng người này, này các Tỷ-kheo, có mặt, hiện hữu ở đời. | “Này các Tỷ-kheo, có bốn hạng người này hiện hữu, có mặt ở đời. | Đồng bộ [TM] và dùng ngoặc kép cong chuẩn MS. |
| `an4.65:1.3` | *Rūpappamāṇo rūpappasanno, ghosappamāṇo ghosappasanno, lūkhappamāṇo lūkhappasanno, dhammappam...* | Hạng người đo lường sắc và thỏa mãn với sắc; hạng người đo lường tiếng và thỏa mãn với tiếng; hạng người đo lường với thô và thỏa mãn với thô; hạng người đo lường pháp và thỏa mãn với pháp. | Người lấy sắc tướng làm thước đo và đặt niềm tin nơi sắc tướng, người lấy tiếng làm thước đo và đặt niềm tin nơi tiếng, ng... | Làm rõ lūkha = sự thô sơ khắc khổ (tránh từ 'thô' mơ hồ) và dịch sát pasanna = đặt niềm tin (thay 'thỏa mãn'). |
| `an4.65:2.4` | *nābhijānanti te janā.* | Chúng không biết người ấy. | Những người ấy không hiểu biết đúng thật. | Sửa lỗi chủ-tân ngữ trong HTMC: te janā là chủ cách số nhiều (những người ấy không hiểu biết đúng thật), không phải tân ngữ 'người ấy'. |
| `an4.65:3.3` | *Samantāvaraṇo bālo,* | Kẻ ngu bị bao quanh, | Kẻ ngu bị che lấp khắp phía, | Sát nghĩa samanta-āvaraṇa (bị chướng ngại/che lấp từ mọi phía, không chỉ 'bao quanh'). |
| `an4.65:5.3` | *Vinīvaraṇadassāvī,* | Thấy rõ không chướng ngại, | Thấy rõ không còn chướng ngại, | Làm rõ nghĩa giải thoát khỏi triền cái/chướng ngại (vi-nīvaraṇa-dassāvī). |

### AN 4.66 — Kinh Có Tham Ái (*Sarāgasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.66:0.2` | *7. Pattakammavagga* | VII. Phẩm Nghiệp Công Đức | 7. Phẩm Nghiệp Đáng Có | Thống nhất tiêu đề phẩm đã khóa trong config.py và sửa ký tự Đ lỗi mã (U+00D0) thành Đ (U+0110) chuẩn Unicode. |
| `an4.66:0.3` | *Sarāgasutta* | 4.66. Tham Ái | Kinh Có Tham Ái | Dùng tiêu đề khóa config.py sát tiền tố sa- (có) của Sarāgasutta. |
| `an4.66:1.3` | *Sarāgo, sadoso, samoho, samāno—* | Có tham, có sân, có si, có mạn. | Người có tham, người có sân, người có si, người có mạn— | Nêu rõ danh xưng chỉ hạng người (tránh nhầm samāno với nghĩa bằng nhau/tương tự) và giữ dấu gạch nối dài theo nguyên bản MS. |
| `an4.66:2.1` | *Sārattā rajanīyesu,* | Tham ái vật đẹp đẽ, | Say đắm những thứ gây tham nhiễm, | rajanīyesu mang nghĩa các đối tượng dễ kích thích tham nhiễm (rộng hơn chỉ vật đẹp đẽ). |
| `an4.66:2.2` | *Piyarūpābhinandino;* | Thích thú sắc khả ái, | Vui thích điều có tướng khả ái; | piyarūpa chỉ những gì có tướng/vẻ dễ mến nói chung, không thu hẹp vào riêng sắc trần. |
| `an4.66:2.3` | *Mohena āvutā sattā,* | Bị cột bởi vô minh, / Các hữu tình hạ liệt, | Chúng sinh bị si mê che lấp, | Sửa āvutā (bị che lấp, không phải bị cột), phân biệt mohena (si mê) với avijjā (vô minh ở kệ 4.1) và bỏ từ hạ liệt không có trong nguyên bản MS. |
| `an4.66:2.4` | *Baddhā vaḍḍhenti bandhanaṁ.* | Càng tăng trưởng trói buộc. | Bị trói, càng tăng thêm trói buộc. | Khôi phục phân từ baddhā (bị trói) bị lược trong bản HTMC và giữ phép điệp căn tự bandh-. |
| `an4.66:3.2` | *mohajaṁ cāpaviddasū;* | Cho đến kẻ có trí, | Và từ si; những kẻ thiếu trí | Sửa lỗi đảo nghĩa nghiêm trọng ở HTMC: apaviddasū có tiếp đầu ngữ phủ định a- (kẻ thiếu trí/ngu si, không phải kẻ có trí), đồng thời sắp lại đúng thứ tự từng dòng Pāli 3.1–3.4. |
| `an4.66:3.3` | *Karontākusalaṁ kammaṁ,* | Làm các việc bất thiện, / Sinh từ tham, sân, si, | Làm ra nghiệp bất thiện ấy, | Giữ đúng vị trí dòng 3.3 trong nguyên bản MS, chuẩn hóa kammaṁ là nghiệp và sửa phương ngữ sinh thành sinh. |
| `an4.66:3.4` | *savighātaṁ dukhudrayaṁ.* | Khiến phiền muộn, khó chịu, / Làm đau khổ sinh khởi, | Gây phiền muộn, quả báo khổ đau. | Khớp 1–1 một dòng kệ MS (HTMC tách thành 2 dòng), dịch sát dukhudrayaṁ (quả báo/kết quả khổ đau) và sửa sinh thành sinh. |
| `an4.66:4.1` | *Avijjānivutā posā,* | Kẻ vô minh bao vây, | Những người bị vô minh che lấp, | Dịch sát cấu trúc bị động avijjānivutā (bị vô minh che lấp) và chủ ngữ số nhiều posā. |
| `an4.66:4.3` | *Yathā dhammā tathā santā,* | Tự tánh họ là vậy, | Các pháp thế nào, hiện hữu vậy, | Bám sát nguyên văn yathā dhammā (các pháp thế nào) và tathā santā (hiện hữu như vậy), không diễn giải thành tự tánh hậu kỳ. |
| `an4.66:4.4` | *na tassevanti maññare”ti.* | Họ không thể nghĩ rằng, / Ta có thể như vậy. | Họ chẳng nghĩ điều ấy là như thế.” | Sửa ‘Họ chẳng nghĩ rằng lại như thế.”’ → ‘Họ chẳng nghĩ điều ấy là như thế.”’ (bỏ từ dư ‘lại’, khôi phục ‘tassa’) (M-01 MODIFIED). |

### AN 4.67 — Kinh Vua Rắn (*Ahirājasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.67:0.3` | *Ahirājasutta* | 4.67. Vua Các Loài Rắn | Kinh Vua Rắn | Dùng tiêu đề khóa trong config.py. |
| `an4.67:1.1` | *Ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati jetavane anāthapiṇḍikassa ārāme.* | Một thời, Thế Tôn trú ở Sàvatthi, tại Jetavana, khu vườn ông Anàthapindika. | Một thời, Thế Tôn trú tại Xá-vệ, ở Kỳ Viên, khu vườn của ông Anāthapiṇḍika. | Bám sát TM và bảng danh từ riêng đã khóa (Xá-vệ, Kỳ Viên) cùng dấu phụ Pāli chuẩn cho Anāthapiṇḍika (HTMC dùng dấu huyền sai). |
| `an4.67:1.2` | *Tena kho pana samayena sāvatthiyaṁ aññataro bhikkhu ahinā daṭṭho kālaṅkato hoti.* | Lúc bấy giờ, một Tỷ-kheo ở Sàvatthi bị rắn cắn chết. | Vào lúc bấy giờ, tại Xá-vệ, có một vị Tỷ-kheo bị rắn cắn đã mệnh chung. | Thống nhất Xá-vệ và giữ sắc thái trang nghiêm kālaṅkato là mệnh chung (nhất quán với câu 1.4). |
| `an4.67:2.1` | *“Na hi nūna so, bhikkhave, bhikkhu cattāri ahirājakulāni mettena cittena phari.* | —Tỷ-kheo ấy, này các Tỷ-kheo, với từ tâm đã không hướng đến bốn gia đình vua các loài rắn. | “Này các Tỷ-kheo, chắc hẳn vị Tỷ-kheo ấy đã không trải tâm từ đến bốn dòng họ vua rắn. | Khôi phục nghĩa động từ phari (trải khắp/biến mãn, không chỉ hướng đến) và na hi nūna (chắc hẳn đã không). |
| `an4.67:2.2` | *Sace hi so, bhikkhave, bhikkhu cattāri ahirājakulāni mettena cittena phareyya, na hi so, bhi...* | thời này các Tỷ-kheo, vị ấy có thể không bị rắn cắn mà mạng chung. | Này các Tỷ-kheo, nếu vị Tỷ-kheo ấy trải tâm từ đến bốn dòng họ vua rắn, thì này các Tỷ-kheo, vị Tỷ-kheo ấy đã không bị rắn... | Thống nhất mệnh chung (HTMC dùng lẫn mạng chung/mệnh chung), dịch sát phareyya (trải tâm từ) và bảo toàn lặp chủ ngữ bhikkhu của MS. |
| `an4.67:3.2` | *Virūpakkhaṁ ahirājakulaṁ, erāpathaṁ ahirājakulaṁ, chabyāputtaṁ ahirājakulaṁ, kaṇhāgotamakaṁ ...* | Virùpakkha ... Eràpattha ... Chabyàputta ... Kanhàgotamaka | Dòng họ vua rắn Virūpakkha, dòng họ vua rắn Erāpatha, dòng họ vua rắn Chabyāputta, dòng họ vua rắn Kaṇhāgotamaka. | Sửa lỗi chính tả Eràpattha (dư chữ t) và khôi phục đầy đủ dấu phụ Pāli MS (ū, ā, ṇ). |
| `an4.67:4.1` | *Anujānāmi, bhikkhave, imāni cattāri ahirājakulāni mettena cittena pharituṁ attaguttiyā attar...* | Này các Tỷ-kheo, Ta cho phép với từ tâm hướng đến bốn gia đình vua các loài rắn này để tự bảo vệ, để tự hộ trì, để tự che chở. | Này các Tỷ-kheo, Ta cho phép các ông trải tâm từ đến bốn dòng họ vua rắn này để tự phòng hộ, để tự bảo vệ, để tự hộ trì. | Khôi phục pharituṁ (trải tâm từ), phân định rõ bộ ba attagutti (phòng hộ), attarakkhā (bảo vệ), attaparittā (hộ trì) nhất quán với kệ 10.3. |
| `an4.67:5.1` | *Virūpakkhehi me mettaṁ,* | Ta hãy có từ tâm / Với Virùpakkha, ... Eràpatha, ... Chabyaputta, ... Kanhàgotamaka | Tôi có tâm từ với Virūpakkha, | Khôi phục đầy đủ dấu phụ Pāli MS (ū, ā, ṇ), giữ cấu trúc sóng đôi đảo ngữ Pāli và thống nhất ngôi thứ nhất khi hành giả trì tụng là 'tôi'. |
| `an4.67:8.1` | *Sabbe sattā sabbe pāṇā,* | Mọi chúng sinh, hữu tình / Toàn thể mọi sinh vật, | Tất cả chúng sinh, mọi loài hữu tình, | Sửa phương ngữ sinh thành sinh và khôi phục sabbe/ca trong dòng 8.1–8.2. |
| `an4.67:9.1` | *Appamāṇo buddho,* | “Đức Phật là vô lượng, Pháp là vô lượng, chúng Tăng là vô lượng, có lượng là các loài bò sát, | Đức Phật là vô lượng, | Sửa ký tự Đ lỗi mã (U+00D0) thành Đ (U+0110), giữ nguyên dạng kệ 1–1 theo cấu trúc gatha của MS (HTMC gộp thành văn xuôi) và diễn đạt pamāṇavantāni tự nhiên là có giới hạn. |
| `an4.67:9.4` | *Pamāṇavantāni sarīsapāni.* | *(không trích riêng)* | Các loài bò sát đều có hạn lượng. | Đổi ‘đều có giới hạn.’ → ‘đều có hạn lượng.’ đối xứng ‘vô lượng’ ở 9.1–9.3 (I-02 ACCEPTED). |
| `an4.67:10.1` | *Ahivicchikā satapadī,* | các loài rắn, các con bò cạp, các con một trăm chân, các loại nhện giăng tơ, các con thằn lằn và các loài chuột. | Rắn, bọ cạp, cùng loài rết, | Chuẩn hóa chính tả bọ cạp, dịch sát satapadī là rết và uṇṇanābhī là nhện (không thêm 'giăng tơ'), giữ đúng khuôn kệ MS. |
| `an4.67:10.4` | *Paṭikkamantu bhūtāni;* | mong rằng các loài hữu tình sẽ bỏ đi. | Các loài sinh vật hãy lui ra; | Dịch sát mệnh lệnh cách paṭikkamantu (hãy lui ra/rút lui) và thống nhất bhūtāni là sinh vật. |
| `an4.67:10.5` | *Sohaṁ namo bhagavato,* | Ta đảnh lễ đức Thế Tôn. Ta đảnh lễ bảy vị Chánh Đẳng Giác.” | Vậy tôi xin đảnh lễ Thế Tôn, | Khôi phục từ liên kết sohaṁ (vậy tôi) bị lược trong HTMC, sửa ký tự Đ lỗi mã (U+00D0) thành Đ (U+0110) và giữ chuẩn Chánh Đẳng Giác. |

### AN 4.68 — Kinh Devadatta (*Devadattasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.68:1.1` | *Ekaṁ samayaṁ bhagavā rājagahe viharati gijjhakūṭe pabbate acirapakkante devadatte.* | Một thời, Thế Tôn trú ở Ràjagaha, tại núi Gijjhakùta sau khi Devadatta bỏ đi không bao lâu. | Một thời, Thế Tôn trú tại thành Vương Xá, trên núi Gijjhakūṭa, sau khi Devadatta rời đi không bao lâu. | Rút gọn ‘vừa mới rời đi không bao lâu.’ → ‘rời đi không bao lâu.’ khớp đa số TM (L-04 ACCEPTED). |
| `an4.68:1.2` | *Tatra kho bhagavā devadattaṁ ārabbha bhikkhū āmantesi:* | Tại đấy, Thế Tôn nhơn việc Devadatta bảo các Tỷ-kheo: | Tại đó, nhân việc Devadatta, Thế Tôn gọi các Tỷ-kheo: | Bám sát TM và sửa phương ngữ nhơn thành nhân. |
| `an4.68:1.4` | *Parābhavāya, bhikkhave, devadattassa lābhasakkārasiloko udapādi.* | đem đến bất hạnh cho người, này các Tỷ-kheo, khi lợi dưỡng, cung kính, danh vọng khởi lên cho Devadatta! | Này các Tỷ-kheo, lợi dưỡng, cung kính và danh vọng đã khởi lên cho Devadatta đưa đến sự suy vong. | Sửa lỗi từ nguyên nghiêm trọng ở HTMC: parābhava gồm tiền tố parā- (suy vong/bại hoại), hoàn toàn không phải para (người khác). |
| `an4.68:2.1` | *Seyyathāpi, bhikkhave, kadalī attavadhāya phalaṁ deti, parābhavāya phalaṁ deti;* | một cây chuối khi sinh ra trái, đem đến hại mình; khi sinh ra trái, đem đến bất hạnh cho người khi sinh ra trái. | Ví như, này các Tỷ-kheo, cây chuối kết trái đưa đến sự tự hại, kết trái đưa đến sự suy vong; | Bám sát TM, sửa lỗi lặp vụng và dịch sai parābhavāya của HTMC, đồng thời đổi sinh thành sinh. |
| `an4.68:3.2` | *evamevaṁ kho, bhikkhave, attavadhāya devadattassa lābhasakkārasiloko udapādi, parābhavāya de...* | Cũng vậy, này các Tỷ-kheo, đem đến hại mình khi lợi dưỡng, cung kính, danh vọng khởi lên cho Devadatta. | cũng vậy, này các Tỷ-kheo, lợi dưỡng, cung kính và danh vọng đã khởi lên cho Devadatta đưa đến sự tự hại, lợi dưỡng, cung ... | Khôi phục vế parābhavāya (đưa đến sự suy vong) bị HTMC lược mất ở ví dụ cây tre, đồng thời chuẩn hóa cùng công thức cho các đoạn 2.2, 4.2, 5.2. |
| `an4.68:6.3` | *Sakkāro kāpurisaṁ hanti,* | Cung kính hại người ngu, | Sự tôn kính giết kẻ tiểu nhân, | Bám sát TM; kāpurisa chỉ kẻ tiểu nhân/hèn hạ/bất lương (không chỉ người ngu, bāla). |

### AN 4.69 — Kinh Tinh Cần (*Padhānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.69:0.3` | *Padhānasutta* | 4.69. Tinh Cần | Kinh Tinh Cần | Dùng tiêu đề khóa trong config.py tương ứng nguyên bản Padhānasutta. |
| `an4.69:1.3` | *Saṁvarappadhānaṁ, pahānappadhānaṁ, bhāvanāppadhānaṁ, anurakkhaṇāppadhānaṁ.* | Tinh cần chế ngự, tinh cần đoạn tận, tinh cần tu tập, tinh cần hộ trì. | Tinh cần thu thúc, tinh cần đoạn trừ, tinh cần tu tập, tinh cần hộ trì. | Bám sát hệ thuật ngữ TM đã khóa cho bốn chánh cần (thu thúc, đoạn trừ, tu tập, hộ trì). |
| `an4.69:1.5` | *Idha, bhikkhave, bhikkhu anuppannānaṁ pāpakānaṁ akusalānaṁ dhammānaṁ anuppādāya chandaṁ jane...* | với mục đích khiến cho các ác bất thiện pháp từ trước chưa sinh không cho sinh khởi, khởi lên ý muốn cố gắng, tinh tấn, sách tâm, trì tâm. | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo phát khởi ý muốn, nỗ lực, khởi phát tinh tấn, sách tấn tâm và tinh cần để các pháp ác, ... | Khôi phục đủ 5 động từ Pāli (janeti, vāyamati, ārabhati, paggaṇhāti, padahati) theo TM và sửa sinh thành sinh (áp dụng đồng nhất cho 2.2, 3.2, 4.2). |
| `an4.69:2.2` | *Idha, bhikkhave, bhikkhu uppannānaṁ pāpakānaṁ akusalānaṁ dhammānaṁ pahānāya chandaṁ janeti v...* | với mục đích đoạn tận các ác bất thiện pháp, khởi lên ý muốn cố gắng, tinh tấn, sách tâm, trì tâm. | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo phát khởi ý muốn, nỗ lực, khởi phát tinh tấn, sách tấn tâm và tinh cần để đoạn trừ các ... | Khôi phục từ uppannānaṁ (đã sinh) bị sót trong bản HTMC và chuẩn hóa công thức 5 chi theo TM. |
| `an4.69:4.2` | *Idha, bhikkhave, bhikkhu uppannānaṁ kusalānaṁ dhammānaṁ ṭhitiyā asammosāya bhiyyobhāvāya vep...* | được sinh có thể duy trì, không có mù mờ, được tăng trưởng, được quảng đại, được tu tập, được viên mãn | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo phát khởi ý muốn, nỗ lực, khởi phát tinh tấn, sách tấn tâm và tinh cần để các pháp thiệ... | Sửa sinh thành sinh, chuyển 'không có mù mờ' thành 'không bị lu mờ', bổ sung sắc thái bhiyyobhāvāya (tăng trưởng thêm) và đủ 5 động từ Pāli. |
| `an4.69:5.4` | *desitādiccabandhunā;* | Được bà con mặt trời, / Được đức Phật thuyết giảng. | Được bậc Quyến thuộc Mặt Trời thuyết giảng; | Bám sát TM, sửa ký tự Đ lỗi mã (U+00D0) thành Đ (U+0110) và bỏ vế 'đức Phật' không xuất hiện trong nguyên bản MS (vốn chỉ có 1 dòng). |
| `an4.69:5.5` | *Yo hi bhikkhu idhātāpī,* | Ở đây vị Tỷ-kheo, / Với bốn tinh cần này, / Nhiệt tâm và nỗ lực. | Ở đây, vị Tỷ-kheo nào nhiệt tâm, | Lược bỏ dòng thêm 'Với bốn tinh cần này' và từ thừa 'nỗ lực' không có trong dòng 5.5 của nguyên bản Pāli MS. |

### AN 4.70 — Kinh Phi Pháp (*Adhammikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.70:1.5` | *Visamaṁ candimasūriyesu parivattantesu visamaṁ nakkhattāni tārakarūpāni parivattanti.* | các dãy ngân hà, các loại sao / gió thổi sai lạc trái mùa / chư Thiên hoan hỉ (2.10) | Khi mặt trăng và mặt trời vận hành sai lệch, các tinh tú và chòm sao vận hành sai lệch. | Hiệu đính 3 cụm từ chuỗi nhân quả ở an4.70: nakkhatta chỉ tinh tú/cung trăng chứ không phải ‘dãy ngân hà’; apañjasa nghĩa là đi lạc lối/lệch hướng; aparikupitā (2.10) mang tiền tố phủ định a- (không giận dữ), không diễn ý thành ‘hoan hỉ’. Đồng thời giữ nguyên trật tự candimasūriyā (mặt trăng và mặt trời) ở cả 1.4 và 2.4 và sửa rājāyuttā thành ‘quan lại của vua’. |
| `an4.70:1.13` | *Visamapākāni, bhikkhave, sassāni manussā paribhuñjantā appāyukā honti dubbaṇṇā ca bavhābādhā...* | thì thọ mạng sẽ ngắn, dung sắc xấu, yếu sức và nhiều bệnh. | Này các Tỷ-kheo, loài người dùng những hoa màu chín không đều ấy thì có tuổi thọ ngắn, sắc diện xấu và nhiều bệnh tật. | Nguyên bản Mahāsaṅgīti ở 1.13 chỉ có 3 tính từ (appāyukā, dubbaṇṇā, bavhābādhā), không có dubbalā (yếu sức) dù vế đối ứng 2.13 có 4 tính từ (dīghāyukā, vaṇṇavanto, balavanto, appābādhā). Cả bản HTMC lẫn bản tiếng Anh Sujato đều bổ sung ‘yếu sức / weak’; bản dịch bám sát đúng 3 chi của nguyên bản MS. |
| `an4.70:6.8` | *Pattakammavaggo dutiyo.* | (HTMC không dịch câu kết phẩm và kệ tóm tắt) | Phẩm Nghiệp Đáng Có là phẩm thứ hai. | Khôi phục dòng kết phẩm (dutiyo = phẩm thứ hai trong Nhóm 50 kinh thứ hai của Tứ Pháp) và kệ tóm tắt uddāna theo nguyên bản MS. Ghi nhận điểm dị biên: chữ ‘Padhānaṁ’ ở dòng 7.4 chỉ bài an4.69 (Padhānasutta), trong khi MS cũng đặt tên bài mở đầu Phẩm 8 (an4.71) là Padhānasutta dù thân kinh dùng āraddhavīriyo. |

### AN 4.71 — Kinh Tinh Cần (*Padhānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.71:0.2` | *8. Apaṇṇakavagga* | VIII. Phẩm Không Hý Luận / 4.71. Không Có Hý Luận | 8. Phẩm Không Hư Trượt | Sửa lỗi nhầm từ nguyên lớn trong HTMC: apaṇṇaka nghĩa là chắc chắn, không sai lạc/không hư trượt (đồng nhất với an3.16 và config.py), không phải nippapañca (‘không hý luận’). Tiêu đề an4.71 cũng được khôi phục về ‘Kinh Tinh Cần’ theo đúng tên gốc Padhānasutta và config.py. |

### AN 4.73 — Kinh Bậc Chân Nhân (*Sappurisasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.73:5.4` | *Puṭṭho kho pana pañhābhinīto hāpetvā lambitvā aparipūraṁ avitthārena parassa avaṇṇaṁ bhāsitā...* | Nhưng nếu được hỏi, và phải trả lời, dè dặt và ngập ngừng, vị ấy không nói lên lời tán thán người khác. | Khi được hỏi và gặng hỏi, vị ấy nói ra điều đáng chê của người khác một cách lược bớt, chần chừ, không đầy đủ và không chi... | Sửa lỗi đảo nghĩa nghiêm trọng ở HTMC: nguyên bản MS ghi rõ parassa avaṇṇaṁ bhāsitā hoti (nói ra điều đáng chê của người khác) kèm hai phó từ phủ định aparipūraṁ avitthārena (không đầy đủ, không chi tiết), nhưng HTMC lại dịch thành ‘không nói lên lời tán thán người khác’, đánh mất hoàn toàn đối tượng avaṇṇa và ý lược bớt chi tiết. |
| `an4.73:9.1` | *Seyyathāpi, bhikkhave, vadhukā yaññadeva rattiṁ vā divaṁ vā ānītā hoti, tāvadevassā tibbaṁ h...* | (HTMC tách thành kinh riêng 4.74 Người Vợ Trẻ và gộp 4.74–4.75 MS thành một kinh 4.75 Sự Tối Thượng; dùng ‘sư A-xà-lê, sư Giáo thọ’ và số ít ‘Ta sẽ sống’) | Ví như, này các Tỷ-kheo, nàng dâu mới trong đêm hay ngày vừa được rước về nhà chồng, ngay khi ấy nơi nàng hiện khởi tâm hổ... | Ghi nhận sai khác đánh số giữa PTS/HTMC và Mahāsaṅgīti Bilara. Đồng thời chỉnh ācariya/upajjhāya (thầy giáo thọ / thầy hòa thượng, tránh trùng lặp nhãn trong HTMC) và giữ đúng ngôi số nhiều viharissāma (‘chúng ta sẽ sống’) ở 9.8. |

### AN 4.76 — Kinh Kusinārā (*Kusinārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.76:3.1` | *Dutiyampi kho bhagavā bhikkhū āmantesi:* | Lần thứ hai, Thế Tôn… Lần thứ ba… / giữa bạn đồng tu, hãy hỏi nhau / Kusinàrà, Mallà, Sàla, Ananda | Lần thứ hai, Thế Tôn gọi các Tỷ-kheo: | Mở rộng trọn vẹn lượt hỏi thứ hai theo nguyên bản MS (HTMC lược bằng dấu chấm lửng); bám sát nguyên văn sahāyakopi sahāyakassa ārocetu (‘bạn hãy nói với bạn đi’, tức nếu ngại hỏi trực tiếp thì nhờ bạn đồng hành trình giúp); khôi phục dấu phụ Pāli MS chuẩn cho tên riêng Kusinārā, Upavattana, Malla và Ānanda (sửa lỗi dấu huyền sai trong HTMC). |

### AN 4.77 — Kinh Bất Khả Tư Nghì (*Acinteyyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.77:0.2` | *8. Apaṇṇakavagga* | VIII. Phẩm Không Hý Luận | 8. Phẩm Không Hư Trượt | Sửa lỗi nhầm nghĩa của HTMC (apaṇṇaka = không sai lạc/chắc chắn, không phải nippapañca/không hý luận) và bảo toàn dấu phụ Pāli MS Apaṇṇakavagga. |
| `an4.77:1.9` | *Lokacintā, bhikkhave, acinteyyā, na cintetabbā;* | Tâm tư thế giới, này các Tỷ-kheo, không thể nghĩ đến được, nếu nghĩ đến thời có thể đi đến cuồng loạn và thống khổ. | Này các Tỷ-kheo, sự suy tưởng về thế giới là điều không thể nghĩ bàn, không nên suy nghĩ đến; | Hiệu đính lokacintā (sự suy tưởng về thế giới, thay vì 'tâm tư thế giới'); đồng thời phục hồi đầy đủ các đoạn 1.3–1.10 bị HTMC và EN Sujato lược bằng dấu …. |

### AN 4.78 — Kinh Cúng Dường (*Dakkhiṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.78:1.1` | *“Catasso imā, bhikkhave, dakkhiṇā visuddhiyo.* | —Này các Tỷ-kheo, có bốn thanh tịnh thí vật này. | “Này các Tỷ-kheo, có bốn sự thanh tịnh này của vật cúng dường. | Thống nhất dakkhiṇā = vật cúng dường suốt cả kinh (HTMC đổi sang 'bố thí' từ 1.3 trở đi và đảo trật tự ở 3.3–5.3), đồng thời giữ đúng số ít (người cho) và số nhiều (những người nhận) của MS. |

### AN 4.79 — Kinh Buôn Bán (*Vaṇijjasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.79:2.1` | *“Idha, sāriputta, ekacco samaṇaṁ vā brāhmaṇaṁ vā upasaṅkamitvā pavāreti: ‘vadatu, bhante, pa...* | —Ở đây, này Sàriputta, có hạng người đi đến vị Sa-môn hay Bà-la-môn và hứa hẹn như sau: “Thưa Tôn giả, hãy nói lên điều Tôn giả cần giúp đỡ”, nhưng người ấy không cho như đã được hứa. | “Này Xá-lợi-phất, ở đây có người đi đến gặp một vị Sa-môn hay Bà-la-môn và thỉnh mời: ‘Thưa ngài, xin hãy nói lên vật dụng... | Khóa cứng danh xưng Sāriputta → Xá-lợi-phất theo từ điển chuẩn và TM; chỉnh pavāreti = thỉnh mời (không phải 'hứa hẹn') và paccayena = vật dụng cần dùng. |

### AN 4.80 — Kinh Kamboja (*Kambojasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.80:1.2` | *Atha kho āyasmā ānando yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavantaṁ abhivādetvā eka...* | *(không trích riêng)* | Bấy giờ, Tôn giả Ānanda đi đến chỗ Thế Tôn; khi đến nơi, đảnh lễ Thế Tôn rồi ngồi xuống một bên. Sau khi ngồi xuống một bê... | Đồng bộ khuôn ‘upasaṅkami’ khớp an4.79:1.1: ‘Bấy giờ, Tôn giả Ānanda đi đến chỗ Thế Tôn; khi đến nơi, đảnh lễ Thế Tôn rồi ngồi xuống một bên. Sau khi ngồi xuống một bên, Tôn giả Ānanda bạch Thế Tôn:’ (R1-10 ACCEPTED). |
| `an4.80:2.1` | *“Ko nu kho, bhante, hetu ko paccayo, yena mātugāmo neva sabhāyaṁ nisīdati, na kammantaṁ payo...* | —Do nhân gì, do duyên gì, bạch Thế Tôn, nữ nhân không ngồi giữa trong pháp đình, không có dấn thân vào sự nghiệp, không đi đến tinh túy của sự nghiệp? | “Bạch Thế Tôn, do nhân gì, do duyên gì mà nữ nhân không ngồi trong hội trường, không tiến hành công việc, không đi đến Kam... | Hiệu đính lỗi tách từ sai của HTMC (dịch kambojaṁ thành 'tinh túy của sự nghiệp'); giữ nguyên địa danh Kamboja cùng dấu phụ Pāli MS Kosambī, Ghositārāma, Ānanda và dịch trung thực duppañño = kém trí tuệ không thêm bình giải. |

### AN 4.81 — Kinh Sát Sinh (*Pāṇātipātasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.81:0.3` | *Pāṇātipātasutta* | 4.81. Ăn Trộm | Kinh Sát Sinh | Sửa tiêu đề lệch của HTMC ('Ăn Trộm') thành tiêu đề khóa 'Kinh Sát Sinh'; chuẩn hóa sinh→sinh, nói láo→nói dối và đồng bộ công thức yathābhataṁ nikkhitto evaṁ niraye với an4.64. |

### AN 4.82 — Kinh Nói Dối (*Musāvādasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.82:1.3` | *Musāvādī hoti, pisuṇavāco hoti, pharusavāco hoti, samphappalāpī hoti—* | (Như kinh trên, (81), chỉ khác bốn pháp là: nói láo, nói hai lưỡi, nói lời thô ác, nói lời phù phiếm.) | Nói dối, nói lời chia rẽ, nói lời thô ác, nói lời phù phiếm— | Khôi phục trọn vẹn 15 phân đoạn Bilara MS bị HTMC lược thành một dòng tham chiếu; đồng bộ chuỗi 4 khẩu ác nghiệp với an4.54. |

### AN 4.83 — Kinh Đáng Chê Trách (*Avaṇṇārahasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.83:2.6` | *anuvicca pariyogāhetvā pasādanīye ṭhāne pasādaṁ upadaṁseti—* | không suy tư, không thẩm sát, tự cảm thấy tin tưởng đối với những chỗ đáng tin tưởng. | sau khi xem xét, thẩm sát, bày tỏ niềm tin ở chỗ đáng đặt niềm tin— | Sửa lỗi phủ định ngược nghĩa trong HTMC ('không suy tư' thay cho anuvicca pariyogāhetvā = sau khi xem xét, thẩm sát) cùng các lỗi chính tả 'thẩm sat', 'tán thánh'; đồng thời khôi phục toàn văn an4.84 đồng bộ với an4.43 (trọng Chánh pháp). |

### AN 4.85 — Kinh Tối Đưa Đến Tối (*Tamotamasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.85:0.2` | *9. Macalavagga* | IX. Phẩm Không Có Rung Động | 9. Phẩm Không Dao Động | Thống nhất tiêu đề phẩm khóa trong config.py và sửa ký tự Đ lỗi mã (U+00D0) thành Đ (U+0110) chuẩn Unicode. |
| `an4.85:2.2` | *Idha, bhikkhave, ekacco puggalo nīce kule paccājāto hoti—caṇḍālakule vā venakule vā nesādaku...* | gia đình một người đổ phân, hay gia đình một người thợ săn, đan rổ, hay gia đình người đan tre, làm bẫy sập, hay gia đình người đóng xe, hay gia đình người quét rác | Ở đây, này các Tỷ-kheo, có người tái sinh vào một gia đình thấp kém—gia đình tiện dân caṇḍāla, hay gia đình đan tre, hay g... | Khôi phục đúng thứ tự 5 gia đình thấp kém theo MS (bỏ các chi tiết thêm ngoài nguyên bản như 'đan rổ', 'làm bẫy sập'), giữ nguyên thuật ngữ Pāli caṇḍāla để tránh nhầm với pukkusa và chuẩn hóa dạng phương ngữ cũ bằng 'sinh' (áp dụng cả 3.2). |
| `an4.85:3.5` | *So kāyena sucaritaṁ caritvā, vācāya sucaritaṁ caritvā, manasā sucaritaṁ caritvā kāyassa bhed...* | khi thân hoại mạng chung, được sinh lên cõi lành, cõi trời, cõi đời này. | Sau khi thực hành thiện hạnh về thân, thực hành thiện hạnh về lời nói, thực hành thiện hạnh về ý, khi thân tan rã, sau khi... | Loại bỏ cụm thừa 'cõi đời này' không có trong nguyên bản MS (lặp lại ở 5.5), thống nhất công thức tái sinh song song với TM của 2.5/4.5 và sửa dạng phương ngữ cũ bằng 'sinh'. |

### AN 4.86 — Kinh Thấp Đưa Đến Thấp (*Oṇatoṇatasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.86:1.7` | *… Ime kho, bhikkhave, cattāro puggalā santo saṁvijjamānā lokasmin”ti.* | Có bốn hạng người này, này các Tỷ-kheo, có mặt hiện hữu ở đời. | … Này các Tỷ-kheo, đây là bốn hạng người hiện hữu, có mặt ở đời.” | Khôi phục dấu lược '…' theo nguyên bản MS (vốn tụng lặp theo mẫu an4.85) và thống nhất cấu trúc 4 hạng người (1.3–1.6) tương ứng tiêu đề khóa 'Kinh Thấp Đưa Đến Thấp'. |

### AN 4.87 — Kinh Con Trai (*Puttasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.87:1.3` | *Samaṇamacalo, samaṇapuṇḍarīko, samaṇapadumo, samaṇesu samaṇasukhumālo.* | Sa-môn bất động, Sa-môn sen trắng, Sa-môn sen hồng, Sa-môn tinh luyện trong các Sa-môn. | Sa-môn bất động, Sa-môn sen trắng, Sa-môn sen hồng, Sa-môn tinh tế trong các Sa-môn. | Hiệu đính 'samaṇasukhumālo' sang 'Sa-môn tinh tế' (sát nghĩa gốc sukhuma = vi tế, nhẹ nhàng, không bị hiểu chệch sang nghĩa rèn luyện khổ hạnh của 'tinh luyện'), thống nhất toàn văn an4.87–90 và khôi phục trọn vế bị HTMC cắt gọn ở an4.88:1.3. |
| `an4.87:2.4` | *Seyyathāpi, bhikkhave, rañño khattiyassa muddhāvasittassa jeṭṭho putto ābhiseko anabhisitto ...* | *(không trích riêng)* | Ví như, này các Tỷ-kheo, với vị vua Sát-đế-lỵ đã thọ lễ quán đảnh, người con trai trưởng tuy xứng đáng được quán đảnh, chư... | Đưa mệnh đề sở hữu lên đầu đúng trật tự Pāli: ‘với vị vua Sát-đế-lỵ đã thọ lễ quán đảnh, người con trai trưởng tuy xứng đáng được quán đảnh, chưa được quán đảnh, nhưng đã đạt đến địa vị bất động;’ (R1-01 MODIFIED). |
| `an4.87:3.2` | *Idha, bhikkhave, bhikkhu āsavānaṁ khayā anāsavaṁ cetovimuttiṁ paññāvimuttiṁ diṭṭheva dhamme ...* | tự mình với thắng trí chứng ngộ, chứng đạt và an trú vô lậu tâm giải thoát, tuệ giải thoát, nhưng chưa với thân cảm giác được tâm giải thoát và an trú. | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo do sự đoạn tận các lậu hoặc, tự mình với thắng trí chứng ngộ, chứng đạt và an trú vô lậ... | Sửa lỗi nghiêm trọng ở cả an4.87:3.2 và 4.2 của HTMC: bỏ sót 'diṭṭheva dhamme' ('ngay trong hiện tại') và dịch nhầm 'aṭṭha vimokkhe' ('tám giải thoát') thành 'tâm giải thoát'; đồng thời dùng 'xúc chạm' sát động từ phusitvā. |
| `an4.87:5.5` | *Yāni kho pana tāni vedayitāni pittasamuṭṭhānāni vā semhasamuṭṭhānāni vā vātasamuṭṭhānāni vā ...* | phát sinh từ đàm ... gặp gỡ các nghịch vận ... các công kích thình lình bên ngoài vào ... chơn chánh | Và phàm có những cảm thọ nào sinh khởi từ mật, hay sinh khởi từ đờm, hay sinh khởi từ gió, hay do cả ba yếu tố ấy hội tụ, ... | Chỉnh nghĩa visamaparihārajāni (chăm sóc/sinh hoạt bất điều hòa, không phải nghịch vận) và opakkamikāni (tác động cưỡng bức) bám sát từ điển Pāli, đồng thời chuẩn hóa chính tả toàn dân (đờm, sinh khởi, chân chính, hiện tại) xuyên suốt 5.5, 6.1, 6.4, 7.1. |

### AN 4.90 — Kinh Uẩn (*Khandhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.90:3.3` | *‘iti rūpaṁ, iti rūpassa samudayo, iti rūpassa atthaṅgamo;* | TM mở ngoặc kép “ ở 3.3/4.3 nhưng đóng ngoặc đơn ’ ở 3.7/4.7; HTMC lược bỏ lời kết phẩm 5.5 và kệ tóm tắt 6.0–6.4. | ‘Đây là sắc, đây là sự tập khởi của sắc, đây là sự diệt mất của sắc; | Sửa lỗi lệch cặp ngoặc trong TM về đúng ngoặc đơn cong ‘...’ lồng trong “...” theo nguyên bản MS, đồng thời khôi phục đầy đủ lời kết Phẩm Không Dao Động (phẩm thứ tư của năm mươi kinh thứ hai) và kệ tóm tắt 10 kinh (an4.90:6.0–6.4). |
| `an4.90:5.5` | *Macalavaggo catuttho.* | *(không trích riêng)* | Phẩm Không Dao Động là phẩm thứ tư. | Bỏ chú thích thừa ‘(Macalavagga)’, chốt gọn ‘Phẩm Không Dao Động là phẩm thứ tư.’ (R1-08 ACCEPTED). |

### AN 4.91 — Kinh A-tu-la (*Asurasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.91:0.2` | *10. Asuravagga* | X. Phẩm Asura (A-tu-la) / # 4.92. Định (1) / # 4.93. Định (2) / # 4.94. Thiền Định | 10. Phẩm A-tu-la | Thống nhất tiêu đề phẩm theo tên Việt chuẩn A-tu-la (bảo toàn chính tả Pāli đủ dấu Asuravagga khi dẫn nguyên ngữ), đồng thời sửa các ký tự Đ lỗi mã (U+00D0) ở tiêu đề bản tham chiếu sang Đ (U+0110) chuẩn Unicode. |
| `an4.91:3.2` | *Idha, bhikkhave, ekacco puggalo dussīlo hoti pāpadhammo, parisā ca khvassa hoti sīlavatī kal...* | nhưng hội chúng của người ấy có giới, theo pháp hành. | Ở đây, này các Tỷ-kheo, có một người ác giới, có ác pháp, nhưng hội chúng của người ấy lại có giới, có thiện pháp. | Sửa lỗi đánh máy/dịch lệch 'theo pháp hành' của bản HTMC đối với kalyāṇadhammā (có thiện pháp/pháp lành); đồng thời phân biệt sắc thái tương phản giữa parisāpissa (cũng) và parisā ca khvassa (nhưng lại), cũng như số ít devo (vị Thiên) với tập thể devaparivāro (quyến thuộc chư Thiên). |

### AN 4.92 — Kinh Định Thứ Nhất (*Paṭhamasamādhisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.92:1.3` | *Idha, bhikkhave, ekacco puggalo lābhī hoti ajjhattaṁ cetosamathassa, na lābhī adhipaññādhamm...* | có hạng người được nội tâm chỉ, nhưng không được tăng thượng tuệ pháp quán. | Ở đây, này các Tỷ-kheo, có một hạng người đạt được nội tâm tịch chỉ, nhưng không đạt được tăng thượng tuệ pháp quán. | Phân biệt rõ cặp thuật ngữ cốt lõi cetosamatha (tâm tịch chỉ / nội tâm tịch chỉ) và adhipaññādhammavipassanā (tăng thượng tuệ pháp quán), đồng thời thống nhất lābhī là 'đạt được' xuyên suốt an4.92–94. |

### AN 4.93 — Kinh Định Thứ Hai (*Dutiyasamādhisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.93:4.1` | *Tatra, bhikkhave, yvāyaṁ puggalo na ceva lābhī ajjhattaṁ cetosamathassa na ca lābhī adhipaññ...* | tăng thượng ý muốn, tinh tấn, cố gắng, nỗ lực, tâm không thối chuyển, chánh niệm, tỉnh giác. | Trong đó, này các Tỷ-kheo, hạng người nào không đạt được nội tâm tịch chỉ, cũng không đạt được tăng thượng tuệ pháp quán, ... | Chuẩn hóa chuỗi 7 chi phần tinh cần (tách bạch vāyāma = nỗ lực với vīriya = tinh tấn; sati không có tiền tố sammā nên dịch 'niệm'), sửa ādittacelo ở 4.2 là 'bị cháy y phục' thay vì 'khăn', và khôi phục trọn vẹn câu 4.3 không lược dấu ba chấm. |

### AN 4.94 — Kinh Định Thứ Ba (*Tatiyasamādhisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.94:2.5` | *Tassa so yathādiṭṭhaṁ yathāviditaṁ byākaroti:* | Người ấy trả lời cho vị này: “Như đã được thấy, như đã được biết, như vậy, này Hiền giả...” / “Tâm cần phải nhất tâm thế nào?” | Vị kia sẽ giải đáp cho người ấy theo đúng điều mình đã thấy, đã biết: | Đưa cụm yathādiṭṭhaṁ yathāviditaṁ về đúng vị trí ngoài ngoặc trích dẫn (bổ nghĩa cho động từ byākaroti), khôi phục vế bị lược ở 2.1, sắc nét hóa sammasitabbā thành 'suy xét' (thay vì 'biết'), giữ chuẩn saṅkhārā = 'các hành', sửa phương ngữ dạng cũ của 'nhất' thành 'nhất tâm', và bảo toàn đúng cặp ngoặc đơn cong bao trọn 4.2–4.8 theo nguyên bản MS. |
| `an4.94:4.1` | *Tatra, bhikkhave, yvāyaṁ puggalo na ceva lābhī ajjhattaṁ cetosamathassa na ca lābhī adhipaññ...* | *(không trích riêng)* | Trong đó, này các Tỷ-kheo, hạng người nào không đạt được nội tâm tịch chỉ, cũng không đạt được tăng thượng tuệ pháp quán, ... | Thêm dấu phẩy: ‘vừa đạt được nội tâm tịch chỉ, vừa đạt được tăng thượng tuệ pháp quán,’ đồng bộ 10/10 đoạn song song (R1-06 ACCEPTED). |

### AN 4.95 — Kinh Que Lửa (*Chavālātasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.95:2.1` | *Seyyathāpi, bhikkhave, chavālātaṁ ubhato padittaṁ, majjhe gūthagataṁ, neva gāme kaṭṭhatthaṁ ...* | *(không trích riêng)* | Ví như, này các Tỷ-kheo, một que lửa lấy từ đống lửa thiêu xác, hai đầu đều cháy bùng, ở giữa vấy phân, không dùng làm củi... | Sửa ‘không có tác dụng làm củi gỗ ở trong làng cũng không ở trong rừng (…);’ → ‘không dùng làm củi gỗ được ở trong làng, cũng không ở trong rừng (…);’ (R1-08 ACCEPTED). |
| `an4.95:4.1` | *Seyyathāpi, bhikkhave, gavā khīraṁ, khīramhā dadhi, dadhimhā navanītaṁ, navanītamhā sappi, s...* | từ bò có sữa, từ sữa có lạc, từ lạc có sinh tô, từ sinh tô có thục tô, từ thục tô có đề hồ | Ví như, này các Tỷ-kheo, từ bò có sữa, từ sữa có sữa đông, từ sữa đông có bơ tươi, từ bơ tươi có bơ tinh lọc, từ bơ tinh l... | Loại bỏ phương ngữ cấm dạng cũ của 'sinh' (sinh tô) và từ cổ tối nghĩa, chuyển hệ ngũ vị sữa sang tiếng Việt hiện đại chuẩn xác (tương ứng cổ thư: lạc, sinh tô, thục tô, đề hồ); đồng thời giữ nguyên dấu (…) trong an4.95:2.1 của MS, dịch gūthagataṁ là 'vấy phân', và phân biệt uttamo (tối cao) với anuttara (vô thượng) cùng các sở hữu cách so sánh dvinnaṁ/tiṇṇaṁ/catunnaṁ. |

### AN 4.96 — Kinh Điều Phục Tham (*Rāgavinayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.96:2.2` | *Idha, bhikkhave, ekacco puggalo attanā rāgavinayāya paṭipanno hoti, no paraṁ rāgavinayāya sa...* | hướng đến nhiếp phục tham cho mình, không khích lệ người khác nhiếp phục tham, hướng đến nhiếp phục sân cho mình… | Ở đây, này các Tỷ-kheo, có một hạng người tự mình thực hành điều phục tham, nhưng không khích lệ người khác điều phục tham; | Khôi phục trọn vẹn 3 đoạn tách biệt cho tham, sân, si ở cả bốn hạng người (không lược như bản HTMC và EN Sujato), giữ rõ đối cặp attahita (lợi mình) và parahita (lợi người) cùng động từ paṭipanno (thực hành vì) và vinaya (điều phục). |

### AN 4.97 — Kinh Nhanh Nhạy Nhận Thức (*Khippanisantisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.97:2.2` | *Idha, bhikkhave, ekacco puggalo khippanisantī ca hoti kusalesu dhammesu, sutānañca dhammānaṁ...* | (Như kinh (96), đoạn đầu) / không có mau mắn nhận xét trong các thiện pháp… | Ở đây, này các Tỷ-kheo, có một hạng người nhanh nhạy nhận thức đối với các thiện pháp, có tính hay ghi nhớ các pháp đã ngh... | Khôi phục đầy đủ toàn bộ các đoạn lặp 1.1–1.6, 3.2–3.3, 4.2–4.3, 5.2–5.3 theo nguyên bản MS; thống nhất khippanisantī = 'nhanh nhạy nhận thức' khớp tiêu đề khóa, xác định chính xác từ nguyên dhātānaṁ (quá khứ phân từ của dhāreti = đã ghi nhớ, không nhầm từ đồng âm satisfied), vissaṭṭhāya (rõ ràng, không nhầm sent off), anelagalāya (chuẩn xác), và sandassako (chỉ dạy). |

### AN 4.98 — Kinh Tự Lợi (*Attahitasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.98:1.5` | *nevattahitāya paṭipanno no parahitāya,* | không hướng đến lợi mình, lợi người; | người thực hành không hướng đến lợi mình, cũng không hướng đến lợi người; | Diễn rõ cặp phủ định kép neva ... no ... (tránh hiểu nhầm thành không đồng thời cả hai) và giữ động tính paṭipanno (thực hành hướng đến). |

### AN 4.99 — Kinh Học Pháp (*Sikkhāpadasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.99:2.5` | *attanā musāvādā paṭivirato hoti, no paraṁ musāvādā veramaṇiyā samādapeti;* | (bị lược trong bản HTMC ở mục 2; dùng 'sát sinh' và chỉ dịch 'đắm say rượu men, rượu nấu') | tự mình từ bỏ nói dối, nhưng không khích lệ người khác từ bỏ nói dối; | Khôi phục đầy đủ giới nói dối (2.5) và giới rượu men, rượu nấu cùng các chất say gây phóng dật (surāmerayamajjapamādaṭṭhānā ở 2.6, 3.6) bị HTMC lược/rút gọn; chuẩn hóa chính tả toàn dân 'sinh' thay dạng cũ của 'sinh'. |
| `an4.99:5.2` | *Idha, bhikkhave, ekacco puggalo attanā ca pāṇātipātā paṭivirato hoti, parañca pāṇātipātā ver...* | *(không trích riêng)* | Ở đây, này các Tỷ-kheo, có một hạng người vừa tự mình từ bỏ sát sinh, vừa khích lệ người khác từ bỏ sát sinh … vừa tự mình... | Đổi 'tự mình ..., và ...' → 'vừa tự mình ..., vừa ...' khớp cặp song hành 'attanā ca ... parañca ...' (R1-13 ACCEPTED). |

### AN 4.100 — Kinh Potaliya (*Potaliyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.100:1.2` | *Sammodanīyaṁ kathaṁ sāraṇīyaṁ vītisāretvā ekamantaṁ nisīdi. Ekamantaṁ nisinnaṁ kho potaliyaṁ...* | *(không trích riêng)* | Sau khi trao đổi những lời chào hỏi thân hữu, đáng ghi nhớ, vị ấy ngồi xuống một bên. Khi du sĩ Potaliya đã ngồi xuống một... | Sửa 'chào hỏi, thăm hỏi xã giao thân tình' → 'chào hỏi thân hữu, đáng ghi nhớ' (138 tiền lệ TM cho 'sāraṇīyaṁ') (R1-03 ACCEPTED). |
| `an4.100:2.5` | *Idha pana, potaliya, ekacco puggalo neva avaṇṇārahassa avaṇṇaṁ bhāsitā hoti bhūtaṁ tacchaṁ k...* | Ở đây, này các Tỷ-kheo, có hạng người không nói lời không tán thán đối với hạng người không đáng được tán thán... | Ở đây, này Potaliya, lại có một hạng người không nói lời chê trách đối với người đáng bị chê trách, có thật, chân thật, đú... | Sửa lỗi gọi nhầm đối tượng 'này các Tỷ-kheo' trong bản HTMC thành 'này Potaliya'; dịch rõ đối ngẫu avaṇṇa (chê trách) / vaṇṇa (khen ngợi) và giữ đúng thứ tự vế avaṇṇa trước vaṇṇa của MS (bản EN Sujato đảo thứ tự ở 2.5 và 3.8). |
| `an4.100:3.11` | *Abhikkantā hesā, bho gotama, yadidaṁ upekkhā”ti.* | Thưa Tôn giả Gotama, thật là vi diệu tức là xả này. | Thưa Tôn giả Gotama, vì đây là điều ưu việt, tức là xả.” | Nhận diện chuẩn sandhi hesā = hi + esā (vì điều này; tránh lỗi tự điển tra nhầm 'hesā' là tiếng ngựa hí) và đồng bộ căn từ abhikkantā (ưu việt) với abhikkantataro (ưu việt hơn) ở 2.8 và 3.9. |
| `an4.100:4.6` | *Abhikkantā hesā, potaliya, yadidaṁ tattha tattha kālaññutā”ti.* | Này Potaliya, thật là vi diệu, tức là tại đây, tại đây rõ biết đúng thời. | Này Potaliya, vì đây là điều ưu việt, tức là sự biết đúng thời trong từng trường hợp.” | Chuyển ngữ tự nhiên và chính xác cụm tattha tattha kālaññutā (biết đúng thời trong từng hoàn cảnh/trường hợp), đồng thời giữ 4.4 không thêm đại từ 'tôi cho là' như bản EN vì MS chỉ nêu khẳng định trực tiếp. |
| `an4.100:6.2` | *Seyyathāpi, bho gotama, nikkujjitaṁ vā ukkujjeyya, paṭicchannaṁ vā vivareyya, mūḷhassa vā ma...* | *(không trích riêng)* | Thưa Tôn giả Gotama, cũng như người dựng thẳng lại những gì bị úp ngược, phơi bày ra những gì bị che kín, chỉ đường cho ng... | Sửa 'kẻ lạc hướng' → 'người lạc hướng', 'cầm đèn dầu chiếu sáng' → 'cầm đèn dầu', và 'Chánh pháp' → 'Pháp' (R1-08 ACCEPTED). |
| `an4.100:6.4` | *Upāsakaṁ maṁ bhavaṁ gotamo dhāretu ajjatagge pāṇupetaṁ saraṇaṁ gatan”ti.* | *(không trích riêng)* | Kính mong Tôn giả Gotama ghi nhận con là người cận sự nam, đã quy y từ hôm nay cho đến trọn đời.” | Đổi 'từ hôm nay cho đến trọn đời xin quy ngưỡng.' → 'đã quy y từ hôm nay cho đến trọn đời.' (R1-09 MODIFIED). |
| `an4.100:7.1` | *Asuro tayo samādhī,* | (HTMC không dịch kệ tóm tắt Uddāna và dòng kết Dutiyo paṇṇāsako samatto) | A-tu-la, ba kinh Định, | Khôi phục trọn vẹn 4 dòng kệ Uddāna kết phẩm 10 (an4.100:7.1–7.4) khớp 1–1 đủ 10 kinh và giữ dòng kết 7.5 theo TM ('Phần năm mươi thứ hai (Dutiyo paṇṇāsako) hoàn tất.'). |

### AN 4.101 — Kinh Mây Mưa Thứ Nhất (*Paṭhamavalāhakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.101:1.6` | *Bhagavā etadavoca:* | *(không trích riêng)* | Thế Tôn nói như sau: | Đổi 'Thế Tôn thuyết giảng như sau:' → 'Thế Tôn nói như sau:' (10 vs 7 TM, sát 'avoca') (R1-10 ACCEPTED). |
| `an4.101:2.3` | *Gajjitā no vassitā,* | Có sấm, không có mưa; có mưa, không có sấm; không có sấm, cũng không có mưa; có sấm và có mưa. | Có sấm, không mưa; | Khóa khung diễn đạt súc tích, đối xứng làm mẫu TM cho toàn bộ Phẩm 11 (Valāhakavagga); đồng thời phân tích đúng kattā là danh từ chỉ tác nhân (người làm, đối ứng bhāsitā) chứ không phải tuyệt đối từ như tự điển tra nhầm. |

### AN 4.102 — Kinh Mây Mưa Thứ Hai (*Dutiyavalāhakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.102:2.3` | *suttaṁ, geyyaṁ, veyyākaraṇaṁ, gāthaṁ, udānaṁ, itivuttakaṁ, jātakaṁ, abbhutadhammaṁ, vedallaṁ.* | Khế kinh, Ứng tụng, Ký thuyết, Kệ tụng, Không hỏi tự nói, Như thị thuyết, Bổn sinh, Vị tằng hữu pháp, Quảng thuyết. | Kinh, Ứng tụng, Giải thuyết, Kệ tụng, Cảm hứng ngữ, Như thị ngữ, Bổn sinh, Vị tằng hữu pháp, Phương quảng. | Áp dụng nguyên văn TM chuẩn cho cửu phần giáo pháp (khắc phục phương ngữ 'Bổn sinh' và thay 'Đây' lỗi mã U+00D0 ở 2.4–5.4 bằng 'Đây' chuẩn Unicode U+0110). |
| `an4.102:5.4` | *So ‘idaṁ dukkhan’ti yathābhūtaṁ pajānāti …pe… ‘ayaṁ dukkhanirodhagāminī paṭipadā’ti yathābhū...* | *(không trích riêng)* | Người ấy như thật rõ biết: ‘Đây là khổ’ … như thật rõ biết: ‘Đây là con đường đưa đến khổ diệt’. | Bỏ chữ 'Và' dư đầu câu ('Và người ấy' → 'Người ấy') khớp MS 'So' và đối xứng 2.4–4.4 (R1-12 ACCEPTED). |

### AN 4.103 — Kinh Cái Ghè (*Kumbhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.103:2.2` | *Idha, bhikkhave, ekaccassa puggalassa pāsādikaṁ hoti abhikkantaṁ paṭikkantaṁ ālokitaṁ viloki...* | Ở đây, này các Tỷ-kheo, có hạng người có thái độ không dễ thương, khi đi tới đi lui, khi ngó phía trước, ngó hai bên, khi co tay duỗi tay, khi mang áo tăng-già-lê, bình bát và y, | Ở đây, này các Tỷ-kheo, có một hạng người có dáng vẻ khả ái khi bước tới, khi quay lui, khi nhìn thẳng, khi nhìn sang bên,... | Sửa lỗi đảo cực nghiêm trọng trong bản HTMC ở cả TTC 3 (2.2 khẳng định pāsādikaṁ nhưng HTMC dịch 'không dễ thương') lẫn TTC 4 (3.2 phủ định na pāsādikaṁ nhưng HTMC dịch 'dễ thương'); thống nhất 'khả ái' theo TM, 'co duỗi tay chân' không thu hẹp riêng vào tay, chuẩn hóa 'Tỷ-kheo' (thay 'Tỷ-kheo' ở TTC 2–3 HTMC) và giữ nguyên đầy đủ câu ở cả 4 mục 2.2–5.2. |
| `an4.103:2.3` | *So ‘idaṁ dukkhan’ti yathābhūtaṁ nappajānāti …pe… ‘ayaṁ dukkhanirodhagāminī paṭipadā’ti yathā...* | Vị ấy như thật quán tri: “Đây là Khổ”, … “Đây là Khổ tập”, … “Đây là Khổ diệt”… không như thật quán tri: “Đây là con Đường đưa đến Khổ diệt”. | Người ấy không như thật rõ biết: ‘Đây là khổ’ … không như thật rõ biết: ‘Đây là con đường đưa đến khổ diệt’. | Sửa lỗi trộn lẫn khẳng định/phủ định trong TTC 3 (cả hai vế đều nappajānāti) và TTC 4 (cả hai vế đều pajānāti) của HTMC, thay ký tự lỗi mã 'Đ' (U+00D0) bằng 'Đ' (U+0110), khôi phục câu ví dụ bị lược ở an4.103:4.5, và áp dụng nguyên văn TM chuẩn đồng bộ từ an4_b18. |

### AN 4.104 — Kinh Hồ Nước (*Udakarahadasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.104:1.8` | *Evamevaṁ kho, bhikkhave, cattāro udakarahadūpamā puggalā santo saṁvijjamānā lokasmiṁ.* | (bản HTMC bỏ sót toàn bộ phần từ an4.104:1.8 đến an4.104:5.8 và đánh tiêu đề nhầm '4.104. Hồ Nước (1)') | Cũng vậy, này các Tỷ-kheo, có bốn hạng người ví như hồ nước hiện hữu, có mặt ở đời. | Khôi phục trọn vẹn phần thân và kết bị thiếu ở an4.104 trong bản HTMC; chốt khung dịch sát sắc thái obhāso ('cạn nhưng trông sâu', 'sâu nhưng trông cạn', 'cạn và trông cạn', 'sâu và trông sâu') phân biệt rõ với vaṇṇī của an4.105. |

### AN 4.105 — Kinh Trái Xoài (*Ambasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.105:0.3` | *Ambasutta* | # 4.105. Các Hồ Nước (2) — (nội dung HTMC là bốn loại hồ nước và lược TTC 3–6) | Kinh Trái Xoài | Khắc phục lỗi lệch đánh số giữa HTMC và Mahāsaṅgīti: HTMC gắn nội dung hồ nước vào 4.105 rồi đẩy trái xoài xuống 4.106. Dịch trọn vẹn Ambasutta (4.105:1.1–5.8) khớp MS với khung 'chưa chín nhưng có vẻ chín / chín nhưng có vẻ chưa chín / chưa chín và có vẻ chưa chín / chín và có vẻ chín'. |

### AN 4.106 — Kinh Trái Xoài Thứ Hai (*[Dutiyaambasutta]*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.106:0.3` | *[Dutiyaambasutta]* | # 4.106. Các Trái Xoài — (chứa nội dung của Ambasutta an4.105) | [Kinh Trái Xoài Thứ Hai] | Bảo toàn cấu trúc bản gốc Mahāsaṅgīti đối với bài kinh khuyết văn bản (ghost sutta): giữ nguyên ngoặc vuông biên tập cho tiêu đề '[Kinh Trái Xoài Thứ Hai]' tương ứng '[Dutiyaambasutta]' và giữ nguyên '()' tại an4.106:1.1. |

### AN 4.107 — Kinh Loài Chuột (*Mūsikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.107:1.3` | *Gādhaṁ kattā no vasitā,* | Đào hang không ở, ... (TTC 4–6 bị HTMC lược thành '*(xem như kinh 102)*') | Đào hang, không ở; | Phân tích đúng hai danh từ chỉ tác nhân theo ngữ cảnh mūsikā (gādhaṁ kattā = đào hang; vasitā = ở, tránh nhầm nghĩa từ điển tự động 'absolutive / mastery'); thay 'Đ' lỗi mã, khóa nhịp câu đối xứng khớp mẫu Valāhakavagga (an4.101–102) và khôi phục trọn vẹn 4 mục 2.1–5.9. |
| `an4.107:3.7` | *tathūpamāhaṁ, bhikkhave, imaṁ, puggalaṁ vadāmi.* | (bị HTMC lược trong câu 'xem như kinh 102') | này các Tỷ-kheo, Ta nói hạng người này giống như ví dụ ấy. | Bản MS an4.107:3.7 dư dấu phẩy giữa 'imaṁ, puggalaṁ' khiến khớp TM tự động bỏ qua dòng này; dịch đồng nhất 100% với TM của các đoạn song song (2.7, 4.7, 5.7) và đồng bộ trọn vẹn cửu phần giáo pháp theo TM (dùng 'Bổn sinh' thay 'Bổn sinh') ở 2.3–5.3. |

### AN 4.108 — Kinh Bò Đực (*Balībaddasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.108:5.2` | *Idha, bhikkhave, ekacco puggalo neva sakaparisaṁ ubbejetā hoti, no paraparisañca.* | Ở đây, này các Tỷ-kheo, có hạng người không là một khiếp đảm cho đàn bò của mình, không là một khiếp đảm cho đàn bò của người. | Ở đây, này các Tỷ-kheo, có một hạng người không gây khiếp sợ cho hội chúng của mình, cũng không gây khiếp sợ cho hội chúng... | Sửa lỗi gõ nhầm 'đàn bò' trong HTMC [TTC 6] thành đúng nguyên bản sakaparisaṁ / paraparisaṁ (hội chúng của mình / của người); dịch sát danh từ tác nhân ubbejetā (gây khiếp sợ) và khôi phục trọn vẹn các đoạn lặp bị HTMC [TTC 5] và EN Sujato lược bỏ ở an4.108:3.3–3.5, 4.3–4.5, 5.3–5.5. |

### AN 4.109 — Kinh Loài Cây (*Rukkhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.109:3.3` | *parisā ca khvassa hoti sīlavatī kalyāṇadhammā.* | hội chúng người ấy có giới, theo thiện pháp. | nhưng hội chúng của người ấy lại có giới, có thiện pháp. | Giữ đúng sắc thái đối lập của ca kho ở 3.3 và 4.3 (đối ứng với api tương đồng ở 2.3 và 5.3), chuyển 'bao vây với' thành 'có ... vây quanh' tự nhiên hơn cho parivāra, khôi phục các đoạn lặp bị HTMC lược ở [TTC 4] và [TTC 5], đồng thời ghi nhận từ điển tự động tra nhầm sīlavatī thành sīlavata (nghi lễ) thay vì giống cái của sīlavant (có giới). |

### AN 4.110 — Kinh Rắn Độc (*Āsīvisasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.110:1.3` | *Āgataviso na ghoraviso,* | Loại rắn có nọc độc, nhưng không ác độc; | Phát nọc nhanh, không độc dữ; | Dịch chuẩn nghĩa āgatavisa (NCPED: with quickly rising poison) và ghoravisa (fiercely poisonous), tránh lối dịch 'có nọc độc nhưng không ác độc' gây tối nghĩa của HTMC và tránh dịch quá xa nghĩa ghora thành 'lethal' như EN Sujato; giữ 'thường xuyên phẫn nộ' cho abhiṇhaṁ (sửa 'rất mau phẫn nộ' của HTMC ở 2.2–5.2). |
| `an4.110:5.3` | *So ca khvassa kodho na dīgharattaṁ anuseti.* | và phẫn nộ không tồn tại lâu dài. | Và sự phẫn nộ ấy của người đó cũng không tiềm ẩn lâu dài. | Giữ thuật ngữ cốt lõi từ TM ('sự phẫn nộ ấy của người đó ... tiềm ẩn lâu dài') nhưng chỉnh liên từ cho đúng logic ngữ cảnh phủ định: đổi 'Nhưng' (chỉ hợp 2.3) thành 'Và ... cũng' ở 5.3 sau câu phủ định 5.2, và đổi 'Và ... còn' thành 'Nhưng ... lại' ở 3.3 sau câu phủ định 3.2. |
| `an4.110:5.9` | *Valāhakavaggo paṭhamo.* | (TM cũ: 'Phẩm Chư Thiên Mây, thứ nhất.') | Phẩm Mây Mưa là phẩm thứ nhất. | Bỏ chú thích Pāli trong ngoặc '(Valāhakavagga)' → 'Phẩm Mây Mưa là phẩm thứ nhất.' (R1-15 ACCEPTED). |
| `an4.110:6.1` | *Dve valāhā kumbha udaka,* | (HTMC không dịch kệ tóm tắt Uddāna kết phẩm 11) | Hai kinh Mây Mưa, Cái Ghè, | Khôi phục trọn vẹn 4 dòng kệ Uddāna kết Phẩm 11 khớp đủ 10 kinh (101–102 Mây Mưa, 103 Bình, 104 Hồ Nước tách vắt câu udaka/rahadā, 105–106 hai kinh Xoài, 107 Chuột, 108 Bò Đực, 109 Loài Cây, 110 Rắn Độc) và hạ chữ thường sau dấu phẩy giữa dòng vắt câu (6.2, 6.4). |

### AN 4.111 — Kinh Kesi (*Kesisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.111:1.2` | *“tvaṁ khosi, kesi, paññāto assadammasārathīti.* | —Này Kesi, Ông là người đánh xe điều phục ngựa, có chế ngự. | “Này Kesi, ông được biết đến là người điều phục ngựa. | Sửa lỗi HTMC dịch sai paññāto ('nổi tiếng, được biết đến') thành 'có chế ngự' (nhầm với saṁyato); đồng thời bỏ từ tự thêm 'lời nói' ở 1.4–4.8 (Pāli chỉ có saṇhena / pharusena), sửa lỗi gõ 'Thấy vậy' thành 'Sự thật là vậy' (Saccaṁ) ở 4.6 và chuẩn hóa 'sát sinh', 'bàng sinh' thay dạng cũ của 'sinh'. |
| `an4.111:5.1` | *“So hi nūna, bhante, suhato hoti—* | —Bạch Thế Tôn, người ấy bị bậc Thiện Thệ giết hại... | “Bạch Thế Tôn, người ấy quả thật đã bị giết hẳn rồi: | Sửa lỗi dịch nhầm nghiêm trọng trong HTMC đọc suhato (su + hata = bị giết hẳn, chết hẳn về mặt đạo nghiệp) thành sugatena hato ('bị bậc Thiện Thệ giết hại'); làm rõ mạch ẩn dụ hanāmi naṁ ('ta giết người ấy') / vadho trong ariyassa vinaye ('pháp huấn luyện của bậc Thánh'). |

### AN 4.112 — Kinh Tốc Độ (*Javasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.112:1.3` | *Ajjavena, javena, khantiyā, soraccena—* | Với trực tánh, với tốc độ, với nhẫn nhục, với thiện ngôn. | Với sự ngay thẳng, với tốc độ, với sự kham nhẫn, với sự nhu hòa— | Sửa lỗi HTMC dịch nhầm soracca (nhu hòa, hiền hòa) thành 'thiện ngôn' (lẫn với subhāsita/suvacatā); đồng thời thống nhất khantiyā là 'sự kham nhẫn' ở cả 1.3 và 2.3 thay vì dùng lệch 'nhẫn nhục'/'kham nhẫn'. |

### AN 4.113 — Kinh Gậy Thúc Ngựa (*Patodasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.113:3.1` | *Puna caparaṁ, bhikkhave, idhekacco bhadro assājānīyo na heva kho patodacchāyaṁ disvā saṁvijj...* | Nhưng khi bị cây gậy thúc ngựa đâm vào thịt, liền bị dao động, kích thích... | Lại nữa, này các Tỷ-kheo, ở đây có con ngựa thuần chủng hiền thiện không hề chấn động, sinh tâm kinh cảm khi thấy bóng cây... | Hiệu đính 4 tầng ẩn dụ chuẩn nguyên bản Pāli: patodacchāya (bóng gậy) / lomavedha (lông) / cammavedha (da, không phải thịt như HTMC ở 3.1, 4.1, 7.6) / aṭṭhivedha (xương); đồng thời sửa lỗi HTMC ở 6.6 dịch lệch lomavedha thành 'đâm vào da'. |
| `an4.113:5.7` | *Pahitatto kāyena ceva paramasaccaṁ sacchikaroti, paññāya ca ativijjha passati.* | Do tinh cần, với thân, vị ấy chứng ngộ được tối thắng sự thật; với trí tuệ, vị ấy sau khi thể nhập, thấy được sự thật ấy. | Với tâm kiên định, vị ấy chứng ngộ chân lý tối thượng bằng thân, và thấu suốt thấy rõ bằng trí tuệ. | Khôi phục đúng nghĩa của pahitatto (tự thân kiên định, quyết tâm) mà bản HTMC rút gọn mất sắc thái, và diễn đạt tự nhiên đối ngẫu kāyena (bằng thân) với paññāya (bằng trí tuệ) ở 5.7, 6.5, 7.5, 8.5. |

### AN 4.114 — Kinh Con Voi (*Nāgasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.114:2.4` | *taṁ aṭṭhiṁ katvā manasi katvā sabbacetasā samannāharitvā ohitasoto suṇāti.* | sau khi nhiệt tâm tác ý, hoàn toàn chú tâm lóng tai và lắng nghe. | nó xem trọng, tác ý, tập trung toàn tâm ý, lắng tai nghe điều ấy. | Dịch chuẩn thành ngữ aṭṭhiṁ katvā là 'xem trọng' (tránh bẫy từ điển tra nhầm aṭṭhi là 'xương'), khóa cứng thuật ngữ manasi katvā = 'tác ý' và giữ đầy đủ 4 vế (đồng bộ ở 7.2); đồng thời chuẩn hóa paṇava (4.2) là trống nhỏ thay vì 'thanh la'. |
| `an4.114:4.2` | *Idha bhikkhave, rañño nāgo saṅgāmagato khamo hoti sattippahārānaṁ asippahārānaṁ usuppahārāna...* | *(không trích riêng)* | Ở đây, này các Tỷ-kheo, con voi của nhà vua khi ra trận kham chịu được những đòn đâm bằng giáo, những nhát chém bằng gươm,... | Đổi 'những nhát bổ bằng búa,' → 'những nhát bổ bằng rìu,' theo 'pharasu' và TM; giữ nguyên 'trống dẹt' cho 'tiṇava' (R1-08 MODIFIED). |
| `an4.114:5.4` | *taṁ khippameva gantā hoti.* | *(không trích riêng)* | nó lập tức đi tới đó. | Rút gọn 'nó lập tức đi tới đó một cách nhanh chóng.' → 'nó lập tức đi tới đó.' (R1-05 ACCEPTED). |
| `an4.114:8.2` | *Idha, bhikkhave, bhikkhu uppannaṁ kāmavitakkaṁ nādhivāseti pajahati vinodeti hanati byantīka...* | không có chấp nhận dục tầm đã khởi lên, từ bỏ, gạn lọc, chấm dứt, làm cho không hiện hữu... | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo không chấp nhận dục tầm đã sinh khởi, từ bỏ, xua tan, diệt trừ, chấm dứt, làm cho đi đế... | Khôi phục động từ hanati ('diệt trừ', trực tiếp đối ứng chi phần hantā) và sắc thái lặp phân phối uppannuppanne ('mỗi khi sinh khởi') bị HTMC lược mất; đồng thời giữ dấu '…' đúng phạm vi tỉnh lược …pe… của MS. |
| `an4.114:10.2` | *Idha, bhikkhave, bhikkhu yāyaṁ disā agatapubbā iminā dīghena addhunā yadidaṁ sabbasaṅkhārasa...* | theo phương hướng nào từ trước chưa từng đi, tại đấy, mọi hành được chỉ tịnh, mọi sinh y được từ bỏ, ái được đoạn diệt. Niết-bàn... | Ở đây, này các Tỷ-kheo, phương hướng nào chưa từng đi tới trong suốt thời gian dài này, tức là sự an tịnh tất cả các hành,... | Khôi phục cụm thời gian iminā dīghena addhunā ('trong suốt thời gian dài này') và hai vế virāgo nirodho bị lược trong HTMC; chuẩn hóa chính tả toàn dân 'sinh y' thay 'sinh y' và giữ thuật ngữ khóa cứng 'tất cả các hành', 'khát ái', 'Niết-bàn'. |

### AN 4.115 — Kinh Các Trường Hợp (*Ṭhānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.115:4.7` | *So taṁ ṭhānaṁ karoti.* | Người ấy làm trường hợp này không đem lại lợi ích cho người làm. Người ấy làm trường hợp này, và trường hợp này không đem lại lợi ích cho người ấy. | Người ấy làm điều ấy. | Khắc phục lỗi lặp câu trong bản số hóa HTMC ở 4.7–4.8; đồng thời làm rõ câu phủ định kép và mệnh đề khái quát ubhayeneva ... maññati ('được xem là ... xét về cả hai mặt'). |

### AN 4.116 — Kinh Không Phóng Dật (*Appamādasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.116:2.1` | *Yato kho, bhikkhave, bhikkhuno kāyaduccaritaṁ pahīnaṁ hoti kāyasucaritaṁ bhāvitaṁ, vacīducca...* | Khi nào, này các Tỷ-kheo, Tỷ-kheo đã từ bỏ thân làm ác, tu tập thân làm lành … (như trên) … . đã từ bỏ tà kiến, đã tu tập chánh kiến, vị ấy không sợ hãi về đời sau, về chết. | Này các Tỷ-kheo, khi nào nơi vị Tỷ-kheo thân ác hạnh đã được từ bỏ, thân thiện hạnh đã được tu tập; khẩu ác hạnh đã được t... | Chỉnh 'cái chết ở đời sau' → 'cái chết thuộc đời sau' khớp 'samparāyikassa' và tiền lệ TM (R1-11 MODIFIED). |

### AN 4.117 — Kinh Phòng Hộ (*Ārakkhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.117:1.3` | *‘Mā me rajanīyesu dhammesu cittaṁ rajjī’ti attarūpena appamādo sati cetaso ārakkho karaṇīyo;* | “Mong rằng đối với các pháp khiến cho sân hận, tâm ta chớ có sân hận!”, không phóng dật, niệm … do tự mình. | ‘Mong rằng đối với các pháp gây tham đắm, tâm ta chớ có tham đắm,’ tự chính mình cần phải thực hành không phóng dật, niệm ... | Nhận diện đúng dạng quá khứ/ngăn cấm sau mā của động từ rajjī (rajjati), dussī (dussati), muyhī (muyhati), majjī (majjati) thay vì nghĩa danh từ sai của tự điển (rajja/dussa/majja); khôi phục trọn vẹn vế điệp bị HTMC lược dấu ‘…’ ở 1.4–1.5; dịch madanīya/majjati là ‘say sưa’ để phân biệt rõ với rāga ‘tham đắm’. |
| `an4.117:2.1` | *Yato kho, bhikkhave, bhikkhuno rajanīyesu dhammesu cittaṁ na rajjati vītarāgattā, dosanīyesu...* | tự ngã được ly tham … tự ngã được ly sân … tự ngã được ly si … tự ngã được ly đắm say … không có đi do nhân các Sa-môn có nói gì. | Khi nào, này các Tỷ-kheo, tâm của vị Tỷ-kheo đối với các pháp gây tham đắm không tham đắm vì đã ly tham, đối với các pháp ... | Sửa MEDIUM F01 ('ngả theo ... các Sa-môn' → 'bị cuốn theo dù chỉ vì lời nói của các Sa-môn khác.') và F03 (đồng bộ 4 vế 'ly tham, ly sân, ly si, ly say sưa'; chỉnh 'không sững sờ, không dao động, không run rẩy, không rơi vào hoảng sợ,') (F01 MODIFIED, F03 ACCEPTED). |

### AN 4.118 — Kinh Xúc Động (*Saṁvejanīyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.118:1.1` | *“Cattārimāni, bhikkhave, saddhassa kulaputtassa dassanīyāni saṁvejanīyāni ṭhānāni.* | Có bốn trú xứ, này các Tỷ-kheo, khi một tín nam thấy cần phải xúc động mãnh liệt. | “Này các Tỷ-kheo, có bốn nơi đáng chiêm bái, đáng sinh tâm xúc động đối với thiện nam tử có lòng tin. | Khôi phục tính từ khả năng dassanīyāni (‘đáng chiêm bái’), chuẩn hóa saddhassa kulaputtassa thành ‘thiện nam tử có lòng tin’ (tránh lẫn với upāsaka ‘tín nam’), giữ ‘giới’ (dhātu) trong Vô dư y Niết-bàn giới ở 1.6, đồng bộ DN 16 (dn16:5.8.1–7), và chuẩn hóa chính tả toàn dân ‘sinh’ / ‘Đ’ (U+0110). |
| `an4.118:1.6` | *‘Idha tathāgato anupādisesāya nibbānadhātuyā parinibbuto’ti, bhikkhave, saddhassa kulaputtas...* | *(không trích riêng)* | Này các Tỷ-kheo, ‘Nơi đây Như Lai đã viên tịch trong Vô dư y Niết-bàn giới,’ đó là nơi đáng chiêm bái, đáng sinh tâm xúc đ... | Đổi 'đã nhập Niết-bàn nơi Vô dư y Niết-bàn giới' → 'đã viên tịch trong Vô dư y Niết-bàn giới' để khử lặp từ và sát cách định sở (F04 ACCEPTED). |

### AN 4.120 — Kinh Sợ Hãi Thứ Hai (*Dutiyabhayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.120:2.1` | *Kesi javo patodo ca,* | (HTMC không dịch câu kết phẩm 1.6 và kệ tóm tắt Uddāna 2.0–2.4) | Kesi, Tốc Độ và Gậy Thúc Ngựa, | Khôi phục câu kết phẩm 1.6 (‘Phẩm Kesi là phẩm thứ hai.’), dòng dẫn 2.0 theo TM và đủ 4 câu kệ Uddāna khớp chính xác 10 tiêu đề kinh Phẩm 12 trong config.py. |

### AN 4.121 — Kinh Tự Trách (*Attānuvādasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.121:4.3` | *kasāhipi tāḷente, vettehipi tāḷente, addhadaṇḍakehipi tāḷente, hatthampi chindante, pādampi ...* | (HTMC bỏ sót ‘cắt cả tai lẫn mũi’, dịch nhầm bilaṅgathālika thành ‘vạc dầu’ và khārāpatacchika thành ‘quẳng sắt chảy’, đồng thời lược đoạn lặp 5.2–5.3 bằng dấu ‘…’) | đánh bằng roi, đánh bằng roi mây, đánh bằng gậy ngắn; chặt tay, chặt chân, chặt cả tay lẫn chân; cắt tai, cắt mũi, cắt cả ... | Khôi phục đầy đủ 26 hình phạt vương quyền theo đúng thứ tự MS ở cả 4.3 lẫn vế giả định lặp lại 5.2–5.3, đồng bộ thuật ngữ chuẩn với mn130:7.7 và hiểu đúng pābhataṁ ở 5.4 là ‘tài sản của người khác’ (không theo nghĩa phụ ‘món quà’ của tự điển). |
| `an4.121:6.4` | *Ahañceva kho pana kāyena duccaritaṁ careyyaṁ, vācāya duccaritaṁ careyyaṁ, manasā duccaritaṁ ...* | Làm thế nào cho ta sau khi thân hoại mạng chung, không có sinh tại cõi dữ, ác thú, đọa xứ, địa ngục? | Nếu ta làm điều ác hạnh bằng thân, bằng lời nói, bằng ý, thì chẳng lẽ sau khi thân hoại mạng chung, ta lại không sinh vào ... | Chỉnh lại cấu trúc câu hỏi tu từ phủ định kép kiñca taṁ … na (tương tự 2.3 và 3.3, nơi HTMC còn tự thêm câu dẫn ‘Sao lại làm nghiệp ấy?’ không có trong MS) thay vì chuyển thành câu cầu mong; giữ chuẩn pháp số ‘cõi dữ, ác thú, đọa xứ, địa ngục’ và thống nhất ‘ác thú’ cho duggati. |

### AN 4.122 — Kinh Sợ Hãi Sóng Biển (*Ūmibhayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.122:2.9` | *Ime panamhākaṁ puttamattā maññe nattamattā maññe ovaditabbaṁ anusāsitabbaṁ maññantī’ti.* | *(không trích riêng)* | Thế mà nay những người này, trông chỉ đáng tuổi con, tuổi cháu của chúng ta, lại tự cho là cần phải khuyên răn và giáo giớ... | Đổi 'tự cho là có thể khuyên răn' → 'tự cho là cần phải khuyên răn' theo phân từ tương lai bị động '-tabba' (F08 ACCEPTED). |
| `an4.122:2.12` | *Ūmibhayanti kho, bhikkhave, kodhūpāyāsassetaṁ adhivacanaṁ.* | Này các Tỷ Kheo sợ hãi về sóng là đồng nghĩa với phẫn não. … mang y sanghati như vậy, mang bát y như vậy. | Này các Tỷ-kheo, ‘mối nguy của sóng dữ’ là tên gọi khác của phẫn nộ và bực tức. | Khóa nhất quán bốn ẩn dụ nguy hiểm đường nước theo TM chuẩn (sóng dữ/phẫn nộ và bực tức, cá sấu/tính tham ăn, nước xoáy/năm dục trưởng dưỡng, cá dữ/người nữ), phân biệt rạch ròi kumbhīla vs susukā và chuẩn hóa saṅghāṭi (2.6) thành ‘y tăng-già-lê’ thay vì từ thô ‘sanghati’. |
| `an4.122:3.13` | *yampi no saddhā gahapatikā divā vikāle paṇītaṁ khādanīyaṁ vā bhojanīyaṁ vā denti, tatrapime ...* | *(không trích riêng)* | ngay cả những món ăn cứng hay món ăn mềm thượng hạng mà các gia chủ có lòng tin cúng dường cho chúng ta vào ban ngày phi t... | Bỏ từ thêm nhẹ 'muốn' ('dường như họ cũng bịt miệng chúng ta lại!’'); giữ 'y phục không chỉnh tề' ở 5.6–5.7 theo TM (F15 MODIFIED). |
| `an4.122:4.6` | *So tattha passati gahapatiṁ vā gahapatiputtaṁ vā pañcahi kāmaguṇehi samappitaṁ samaṅgībhūtaṁ...* | (HTMC bỏ sót hoàn toàn mệnh đề ‘trông thấy một gia chủ hay con trai gia chủ’, viết liền mạch như thể chính vị Tỷ-kheo đang hưởng thụ năm dục trưởng dưỡng) | Tại đó, vị ấy trông thấy một gia chủ hay con trai gia chủ đang được cung cấp đầy đủ, có đủ năm dục trưởng dưỡng và vui hưở... | Khôi phục mệnh đề cốt lõi trong mục āvaṭṭabhaya bị HTMC lược mất; đồng thời bổ sung các cụm bị lược khác trong bài: sikkhaṁ paccakkhāya hīnāyāvatto (2.11, 3.15), kupito anattamano (3.14), pāṭikaṅkhitabbāni (‘cần phải lường trước’, 1.1/1.4/1.5/5.12), và dịch chuẩn mukhāvaraṇaṁ (3.13) là ‘bịt miệng chúng ta lại’. |
| `an4.122:5.8` | *So rāgānuddhaṁsitena cittena sikkhaṁ paccakkhāya hīnāyāvattati.* | *(không trích riêng)* | Với tâm bị dục tham khuấy đảo, vị ấy từ bỏ học giới mà trở về đời sống thấp kém. | Đồng bộ 'từ bỏ học giới, hoàn tục về đời sống thấp kém.' → 'từ bỏ học giới mà trở về đời sống thấp kém.' khớp 7 câu song song (F10 ACCEPTED). |

### AN 4.123 — Kinh Sai Khác Thứ Nhất (*Paṭhamanānākaraṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.123:1.8` | *Bhagavato pana sāvako tattha yāvatāyukaṁ ṭhatvā yāvatakaṁ tesaṁ devānaṁ āyuppamāṇaṁ taṁ sabb...* | Còn đệ tử Như Lai, tại đấy, sau khi an trú cho đến hết trọn vẹn tuổi thọ của chư Thiên ấy, nhập Niết-bàn trong hiện hữu ấy. | Còn đệ tử của Thế Tôn, sau khi trú tại đó cho đến hết tuổi thọ, sau khi sống hết toàn bộ tuổi thọ của chư Thiên ấy, liền n... | Khóa cứng thuật ngữ Bhagavato = 'Thế Tôn' (thay vì 'Như Lai' ở bản HTMC) theo đúng nguyên văn TM chuẩn trên tất cả 6 đoạn song hành (an4.123:1.8, 2.6, 3.6, 4.6 và an4.125:1.8, 2.10), đồng thời chuẩn hóa chính tả toàn dân 'sinh' thay dạng cũ của 'sinh'. |
| `an4.123:4.1` | *Puna caparaṁ, bhikkhave, idhekacco puggalo sukhassa ca pahānā dukkhassa ca pahānā pubbeva so...* | *(không trích riêng)* | Lại nữa, này các Tỷ-kheo, ở đây có một hạng người, do từ bỏ lạc và từ bỏ khổ, và do sự chấm dứt từ trước của hỷ và ưu, chứ... | Sửa 'đồng thời diệt trừ hỷ và ưu đã có từ trước,' → 'và do sự chấm dứt từ trước của hỷ và ưu,' đúng cú pháp 'pubbeva ... atthaṅgamā' (R1-03 ACCEPTED). |
| `an4.123:4.4` | *Vehapphalānaṁ, bhikkhave, devānaṁ pañca kappasatāni āyuppamāṇaṁ.* | Năm kiếp, này các Tỷ-kheo, là tuổi thọ vô lượng các chư Thiên ở Quảng quả Thiên. | Này các Tỷ-kheo, tuổi thọ của chư Thiên cõi Quảng Quả là năm trăm kiếp. | Sửa lỗi số học nghiêm trọng giảm 100 lần trong bản HTMC (ghi 'Năm kiếp' ở cả an4.123:4.4 lẫn an4.125:2.8) so với nguyên bản Pāli MS pañca kappasatāni (= 5 x 100 = năm trăm kiếp); đồng thời bỏ từ 'vô lượng' vốn không có trong nguyên bản (āyuppamāṇaṁ = tuổi thọ). |

### AN 4.124 — Kinh Sai Khác Thứ Hai (*Dutiyanānākaraṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.124:1.4` | *So yadeva tattha hoti rūpagataṁ vedanāgataṁ saññāgataṁ saṅkhāragataṁ viññāṇagataṁ, te dhamme...* | Ở đây, về các pháp thuộc sắc, thuộc thọ, thuộc tưởng, thuộc hành, thuộc thức, vị ấy tùy quán là vô thường, là khổ, là bệnh, là ung nhọt, là mũi tên, là bất hạnh, là bệnh hoạn, là hướng ngoại, là hoại diệt, là trống không, là vô ngã. | Vị ấy quán sát các pháp có mặt ở đó (thuộc sắc, thuộc thọ, thuộc tưởng, thuộc các hành, thuộc thức) là vô thường, là khổ, ... | Áp dụng TM chuẩn (an4.126:1.4, 2.4) cho cả an4.124:1.4, 2.2: hiệu đính parato là 'như xa lạ' (bản HTMC dịch lệch 'là hướng ngoại'), sửa lỗi chính tả 'thuộc trưởng' ở HTMC an4.124:2.2 thành 'thuộc tưởng', và khôi phục trọn vẹn an4.126 bị HTMC lược kèm lỗi OCR '1Ẩ' và dẫn nhầm 'kinh 121'. |
| `an4.124:2.1` | *Puna caparaṁ, bhikkhave, idhekacco puggalo vitakkavicārānaṁ vūpasamā …pe… dutiyaṁ jhānaṁ …pe...* | *(không trích riêng)* | Lại nữa, này các Tỷ-kheo, ở đây có một hạng người, do làm lắng dịu tầm và tứ … Thiền thứ hai … Thiền thứ ba … chứng đạt và... | Bổ sung 'ở đây' tương ứng 'idha' trong 'idhekacco puggalo' đồng bộ các đoạn song hành (R1-05 ACCEPTED). |

### AN 4.125 — Kinh Tâm Từ Thứ Nhất (*Paṭhamamettāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.125:1.4` | *So tadassādeti, taṁ nikāmeti, tena ca vittiṁ āpajjati.* | Vị ấy nếm được vị ngọt của Thiền ấy, ái luyến Thiền ấy và do vậy tìm được an lạc; | Vị ấy thưởng thức điều ấy, ưa thích điều ấy và nhờ đó mà cảm thấy thỏa mãn. | Nguyên bản MS chỉ dùng đại từ tad/taṁ ('điều ấy'), không thêm chữ 'của Thiền ấy' vốn gượng trong ngữ cảnh Tứ vô lượng tâm (an4.125); đồng thời khôi phục đầy đủ an4.125:2.6 (bị bản EN Sujato bỏ trống) và chốt đúng tuổi thọ chư Thiên Phạm chúng (1 kiếp), cõi Quang Âm (2 kiếp), Biến Tịnh (4 kiếp), Quảng Quả (500 kiếp). |

### AN 4.126 — Kinh Tâm Từ Thứ Hai (*Dutiyamettāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.126:2.7` | *Ime kho, bhikkhave, cattāro puggalā santo saṁvijjamānā lokasminti.* | Này các Tỷ-kheo, có bốn hạng người có mặt, hiện hữu ở đời. | Này các Tỷ-kheo, đây là bốn hạng người hiện hữu, có mặt ở đời.” | Bổ sung dấu ngoặc kép cong đóng '”' trước trợ từ kết câu -ti bị thiếu trong dấu câu MS Pāli (an4.126:1.1 đã mở '“'), đồng bộ với bản EN Sujato để đảm bảo cân bằng tuyệt đối cặp ngoặc kép trong toàn bộ bài kinh. |

### AN 4.127 — Kinh Kỳ Diệu Về Như Lai Thứ Nhất (*Paṭhamatathāgataacchariyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.127:1.4` | *Yāpi tā lokantarikā aghā asaṁvutā andhakārā andhakāratimisā yatthapimesaṁ candimasūriyānaṁ e...* | Cho đến những thế giới ở chặng giữa bất hạnh, không có nền tảng, tối tăm u ám, tại đấy, mặt trăng, mặt trời với đại thần lực, đại oai đức như vậy cũng không thể chiếu thấu ánh sáng. | Ngay cả ở những khoảng không giữa các thế giới, trống rỗng, không che chắn, tối tăm, mịt mù bóng tối, nơi mà ánh sáng của ... | Hiệu đính aghā asaṁvutā là 'trống rỗng, không che chắn' (thay vì 'bất hạnh, không có nền tảng' ở HTMC); đồng thời khôi phục 'bậc Chánh Đẳng Giác' bị thiếu ở an4.127:1.1, sửa lỗi diễn đạt 'bốn pháp vi diệu... thứ nhất/thứ hai' ở HTMC thành 'pháp kỳ diệu, hy hữu thứ nhất/thứ hai', giữ 'cõi Đâu-suất' cho Tusitā và dịch đầy đủ các đoạn MS 2.2–4.4. |

### AN 4.128 — Kinh Kỳ Diệu Về Như Lai Thứ Hai (*Dutiyatathāgataacchariyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.128:4.1` | *Avijjāgatā, bhikkhave, pajā aṇḍabhūtā pariyonaddhā.* | Này các Tỷ-kheo, quần chúng đi đến vô minh, trở thành mù quáng, bị trói buộc che đậy, | Này các Tỷ-kheo, quần chúng rơi vào vô minh, như nằm trong vỏ trứng, bị bao phủ bít kín. | Sửa lỗi nhầm từ nguyên điển hình trong HTMC: aṇḍabhūtā từ aṇḍa ('quả trứng / vỏ trứng', bị bao kín như trong vỏ trứng), không phải andha ('mù quáng'). Đồng thời dịch chuẩn mānavinaye / avijjāvinaye là 'pháp điều phục ngã mạn / vô minh' và aññā cittaṁ upaṭṭhapeti là 'hướng tâm đến chánh trí'. |
| `an4.128:4.2` | *Sā tathāgatena avijjāvinaye dhamme desiyamāne sussūsati sotaṁ odahati aññā cittaṁ upaṭṭhapeti.* | *(không trích riêng)* | Khi Như Lai thuyết giảng pháp loại trừ vô minh, họ muốn lắng nghe, lắng tai nghe, và hướng tâm đến chánh trí. | Đổi 'pháp điều phục vô minh,' → 'pháp loại trừ vô minh,' sát nghĩa 'vi-√nī' và tự nhiên tiếng Việt (R1-07 ACCEPTED). |

### AN 4.130 — Kinh Kỳ Diệu Về Chuyển Luân Vương (*Cakkavattiacchariyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.130:6.6` | *Bhayavaggo tatiyo.* | *(không trích riêng)* | Phẩm Sợ Hãi là phẩm thứ ba. | Bỏ ngoặc Pāli thừa '(Bhayavagga)': 'Phẩm Sợ Hãi là phẩm thứ ba.' (R1-12 ACCEPTED). |
| `an4.130:7.1` | *Attānuvādaūmi ca,* | (HTMC bỏ toàn bộ dòng kết phẩm và kệ Uddāna; ở an4.129:1.1 bỏ 'nơi Ānanda'; dịch atittāva là 'không được vui vẻ' / 'bị thất vọng') | Tự Trách cùng Sóng Biển, | Khôi phục trọn vẹn dòng kết Phẩm 13 và 4 dòng kệ Uddāna (bị cả HTMC lẫn EN Sujato lược); hiệu đính atittāva ở an4.129–130 là 'vẫn còn chưa thỏa mãn' (không phải 'không vui vẻ' hay 'thất vọng'), khôi phục 'nơi Ānanda' ở an4.129:1.1 cùng các đoạn MS an4.129:2.1–3.3, và bảo toàn dấu phụ Pāli MS cho tên riêng 'Ānanda'. |

### AN 4.131 — Kinh Kiết Sử (*Saṁyojanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.131:1.3` | *Idha, bhikkhave, ekaccassa puggalassa orambhāgiyāni saṁyojanāni appahīnāni honti, upapattipa...* | Ở đây, này các Tỷ-kheo, đối với một hạng người, các hạ phần kiết sử không được đoạn tận, các kiết sử khiến được sinh không được đoạn tận, các kiết sử khiến được hữu không được đoạn tận. | Ở đây, này các Tỷ-kheo, đối với một hạng người, các kiết sử hạ phần chưa được đoạn trừ, các kiết sử dẫn đến tái sinh chưa ... | Chuẩn hóa chính tả toàn dân ('sinh' thay dạng cũ của 'sinh', 'Đ' U+0110 thay ký tự sai mã U+00D0 trong HTMC), diễn đạt sắc nét 'chưa/đã được đoạn trừ' cho appahīnāni/pahīnāni và 'dẫn đến tái sinh / dẫn đến hữu' cho upapattipaṭilābhiyāni/bhavapaṭilābhiyāni; đồng thời khôi phục đầy đủ các đoạn lặp an4.131:5.3, 6.3, 7.3, 8.3 (bị HTMC lược ở 5.3, 6.3 và bị bản EN Sujato bỏ trống ở 6.3, 7.3, 8.3). Lưu ý Akaniṭṭha được dịch là 'cõi Sắc Cứu Kính' tại an4.131:6.2. |

### AN 4.132 — Kinh Biện Tài (*Paṭibhānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.132:1.3` | *Yuttappaṭibhāno, no muttappaṭibhāno;* | Trả lời tương ứng, trả lời không tự tại; trả lời tự tại, trả lời không tương ứng; trả lời tương ứng và trả lời tự tại; trả lời không tương ứng và trả lời không tự tại. | Người có biện tài thích đáng, không lưu loát; | Thống nhất thuật ngữ paṭibhāna là 'biện tài' khớp với tiêu đề Kinh Biện Tài (thay vì thu hẹp thành 'trả lời' ở HTMC); hiệu đính yutta/mutta thành 'thích đáng / lưu loát', giữ nguyên dấu '—' ở cuối an4.132:1.6 và chữ thường 'này' ở đầu an4.132:1.7 đúng theo mạch câu gốc Pāli MS. |
| `an4.132:1.6` | *neva yuttappaṭibhāno na muttappaṭibhāno—* | *(không trích riêng)* | người không có biện tài thích đáng, cũng không có biện tài lưu loát— | Sửa phủ định kép thành “người không có biện tài thích đáng, cũng không có biện tài lưu loát—” (R1-03 ACCEPTED). |

### AN 4.133 — Kinh Nhanh Trí (*Ugghaṭitaññūsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.133:1.3` | *Ugghaṭitaññū, vipañcitaññū, neyyo, padaparamo—* | Biết một cách tổng quát, biết một cách rộng rãi với các chi tiết, biết cần phải hướng dẫn, chỉ giỏi về chữ nghĩa. | Người vừa nghe tóm tắt liền hiểu, người nghe giảng giải chi tiết mới hiểu, người cần được dẫn dắt, người chỉ dừng ở lời chữ— | Chuyển tải chính xác nghĩa của bốn hạng căn cơ kinh điển theo Puggalapaññatti 4.5: ugghaṭitaññū (hiểu ngay khi vừa nêu tóm tắt), vipañcitaññū (hiểu khi được giảng giải chi tiết), neyyo (cần được dẫn dắt), và sửa lỗi dịch lệch padaparamo ở HTMC ('chỉ giỏi về chữ nghĩa' -> 'chỉ dừng ở lời chữ', tức chỉ dừng lại ở mức văn tự trong đời này). |

### AN 4.134 — Kinh Quả Của Nỗ Lực (*Uṭṭhānaphalasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.134:1.3` | *Uṭṭhānaphalūpajīvī na kammaphalūpajīvī,* | Sống nhờ kết quả của nỗ lực, sống nhờ kết quả của hành động, sống không nhờ kết quả của hành động, sống không nhờ kết quả của nỗ lực; Sống nhờ kết quả của nỗ lực và sống nhờ kết quả của hành động; Sống không nhờ kết quả của nỗ lực và sống không nhờ kết quả của hành động. | Người sống nhờ quả của nỗ lực, không sống nhờ quả của nghiệp; | Sửa lỗi đảo lộn nghiêm trọng trật tự mệnh đề ở bản HTMC tại an4.134:1.3–1.4 (làm hỏng cấu trúc tứ cú đối lập), dùng 'quả của nghiệp' chuẩn xác hơn cho kammaphala trong đối chiếu với nỗ lực hiện tại (uṭṭhānaphala), và khôi phục hô ngữ 'Này các Tỷ-kheo' (bhikkhave) bị bản EN Sujato lược bỏ ở an4.134:1.1. |

### AN 4.135 — Kinh Có Lỗi (*Sāvajjasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.135:1.3` | *Sāvajjo, vajjabahulo, appavajjo, anavajjo.* | Có tội, nhiều tội, ít tội, không có tội. | Có lỗi, nhiều lỗi, ít lỗi, không lỗi. | Thống nhất sāvajja/anavajja là 'có lỗi / không lỗi' khớp với tiêu đề Kinh Có Lỗi của config.py (thay vì 'có tội' ở HTMC), diễn đạt chuẩn xác cặp đối lập bahulaṁ/appaṁ ('phần nhiều / phần ít') và giữ trọn vẹn từng đoạn tách biệt an4.135:3.2–3.4 và 4.2–4.4 đúng Pāli MS (bản EN Sujato gộp lại và bỏ trống các đoạn 3.3, 3.4, 4.3, 4.4). |

### AN 4.137 — Kinh Giới Thứ Hai (*Dutiyasīlasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.137:1.3` | *Idha, bhikkhave, ekacco puggalo na sīlagaru hoti na sīlādhipateyyo, na samādhigaru hoti na s...* | Ở đây, này các tỷ-kheo, có hạng người không kính trọng giới, không xem giới là tốt thượng, không kính trọng định, không xem định là tốt thượng, không kính trọng tuệ, không xem tuệ là tốt thượng, | Ở đây, này các Tỷ-kheo, có một hạng người không tôn trọng giới, không lấy giới làm chủ đạo; không tôn trọng định, không lấ... | Sửa cả lỗi chính tả lẫn hiểu lệch từ nguyên trong HTMC ('tốt thượng' và hiểu -ādhipateyya là 'tối thượng', trong khi adhipateyya chỉ sự chi phối/chủ đạo, tương tự tăng thượng) thành 'tôn trọng ..., lấy ... làm chủ đạo'; đồng thời sửa chữ thường 'tỷ-kheo' và dấu phẩy cuối câu của HTMC. Lưu ý nguyên bản MS của an4.136–137 trực tiếp dùng sīla, samādhi, paññā (không dùng adhisīla/adhicitta/adhipaññā hay samatha/vipassanā). |

### AN 4.138 — Kinh Viễn Ly (*Nikaṭṭhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.138:0.3` | *Nikaṭṭhasutta* | *(không trích riêng)* | Kinh Viễn Ly | Sửa tiêu đề từ “Kinh Gần Gũi Và Xa Lìa” → “Kinh Viễn Ly” đồng bộ config.py, thân kinh và kệ Uddāna (R1-01 ACCEPTED). |
| `an4.138:2.2` | *Idha, bhikkhave, ekacco puggalo araññavanapatthāni pantāni senāsanāni paṭisevati.* | —Ở đây, này các Tỷ-kheo, các hạng người sống tại các núi non, khóm rừng, các trú xứ xa vắng; | Ở đây, này các Tỷ-kheo, có một hạng người thường lui tới các trú xứ xa vắng nơi rừng rậm, chốn hoang dã. | Giữ nguyên tiêu đề an4.138:0.3 'Kinh Gần Gũi Và Xa Lìa' theo config.py, nhưng trong thân kinh dịch chính xác nikaṭṭha là 'viễn ly' theo đúng định nghĩa nội tại tại an4.138:2.2 và 3.3 (trú xứ xa vắng và tầm xuất ly/vô sân/bất hại); bỏ chữ 'núi non' do HTMC tự thêm ngoài araññavanapatthāni, sửa số nhiều 'các hạng người' về số ít ekacco puggalo, dùng 'suy tầm' cho vitakketi và thống nhất 'vô sân, bất hại' giữa an4.138:3.3 và 5.3. |

### AN 4.140 — Kinh Người Tranh Biện (*Vādīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.140:1.6` | *atthi, bhikkhave, vādī nevatthato no byañjanato pariyādānaṁ gacchati.* | *(không trích riêng)* | này các Tỷ-kheo, có người tranh biện không bị cạn kiệt về ý nghĩa, cũng không về lời văn. | Thêm dấu phẩy trước “cũng không”: “...về ý nghĩa, cũng không về lời văn.” (R1-11 ACCEPTED). |
| `an4.140:1.8` | *Aṭṭhānametaṁ, bhikkhave, anavakāso yaṁ catūhi paṭisambhidāhi samannāgato atthato vā byañjana...* | Không có trường hợp nào, này các Tỷ-kheo, không có cơ hội này, là một người thành tựu bốn vô ngại giải, lại đi đến ngõ bí về nghĩa cũng như về văn. (HTMC và EN Sujato đều lược dòng kết phẩm và kệ Uddāna.) | Này các Tỷ-kheo, không có trường hợp nào, không có khả năng nào để một người thành tựu bốn vô ngại giải lại bị cạn kiệt về... | Đổi khẩu ngữ “xảy ra chuyện” → “để” bảo đảm văn phong trang nghiêm (R1-05 ACCEPTED). |

### AN 4.143 — Kinh Ánh Chiếu (*Ālokasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.143:1.3` | *Candāloko, sūriyāloko, aggāloko, paññāloko—* | Ánh lửa mặt trăng, ánh lửa mặt trời, ánh lửa ngọn lửa, ánh lửa trí tuệ. | Ánh chiếu của mặt trăng, ánh chiếu của mặt trời, ánh chiếu của lửa, ánh chiếu của trí tuệ — | Sửa lỗi dịch āloka thành 'ánh lửa' ở HTMC gây lặp nghĩa phi lý 'ánh lửa ngọn lửa', đồng thời phân biệt tinh tế và nhất quán trọn chuỗi 5 kinh ánh sáng (an4.141–145) khớp tiêu đề config.py: ābhā (hào quang), pabhā (ánh sáng), āloka (ánh chiếu), obhāsa (ánh rạng, thay cho 'ánh chiếu' bị trùng ở HTMC), pajjota (ánh đèn, sửa ký tự Đ U+00D0 ở tiêu đề HTMC thành Đ U+0110); tên phẩm chuẩn '15. Phẩm Hào Quang' thay 'XV. Phẩm Ánh Sáng'. |

### AN 4.146 — Kinh Thời Gian Thứ Nhất (*Paṭhamakālasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.146:1.1` | *“Cattārome, bhikkhave, kālā.* | —Có bốn loại thời gian này. | “Này các Tỷ-kheo, có bốn thời này. | Khôi phục hô ngữ 'bhikkhave' (này các Tỷ-kheo) bị bỏ sót trong bản HTMC tại an4.146:1.1. |
| `an4.146:1.3` | *Kālena dhammassavanaṁ, kālena dhammasākacchā, kālena sammasanā, kālena vipassanā—* | Nghe pháp đúng thời, đàm luận về pháp đúng thời, chỉ đúng thời, quán đúng thời. | Đúng thời nghe Pháp, đúng thời đàm luận Pháp, đúng thời quán chiếu, đúng thời minh sát — | Bản gốc MS tại cả an4.146:1.3 và an4.147:1.3 đọc rõ 'sammasanā' (từ sammasati = quán chiếu, thẩm sát), khác với dị bản PTS/Thái/Tích Lan 'samatho' mà HTMC dịch 'chỉ' và EN Sujato dịch 'serenity'. Bám chuẩn tối thượng MS, dịch sammasanā là 'quán chiếu' (đồng bộ sn12.66:1.7) và vipassanā là 'minh sát' để tránh lặp âm. |

### AN 4.147 — Kinh Thời Gian Thứ Hai (*Dutiyakālasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.147:1.4` | *Ime kho, bhikkhave, cattāro kālā sammā bhāviyamānā sammā anuparivattiyamānā anupubbena āsavā...* | (EN Sujato bỏ trống toàn bộ đoạn 1.4; HTMC ở 2.1 dùng phương ngữ 'nặng hột' và 'thung lũng / ao lớn / biển lớn đại dương') | này các Tỷ-kheo, bốn thời này, khi được tu tập đúng đắn, được thực hành tiếp nối đúng đắn, tuần tự đưa đến sự đoạn tận các... | Khôi phục trọn vẹn câu kết lặp an4.147:1.4 bị bản EN bỏ trống; đồng thời chuẩn hóa toàn bộ ví dụ mưa trên đỉnh núi ở an4.147:2.1 khớp nguyên văn an3.95:6.1 trong kho dự án ('nặng hạt', 'hang núi, khe núi và lạch khe', 'ao nhỏ', 'hồ lớn', 'sông nhỏ', 'sông lớn', 'biển cả'). |
| `an4.147:2.1` | *Seyyathāpi, bhikkhave, uparipabbate thullaphusitake deve vassante taṁ udakaṁ yathāninnaṁ pav...* | *(không trích riêng)* | Ví như, này các Tỷ-kheo, trên đỉnh núi khi trời mưa nặng hạt, nước ấy chảy xuôi theo chỗ trũng, làm đầy các hang núi, khe ... | Sửa cả 2 lượt 'lạch khe' → 'nhánh khe' ('các hang núi, khe núi và nhánh khe') sát nghĩa 'sākhā' và khử lặp tiếng 'khe' (R1-05 ACCEPTED). |

### AN 4.149 — Kinh Thiện Hạnh (*Sucaritasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.149:1.3` | *Saccavācā, apisuṇā vācā, saṇhā vācā, mantabhāsā—* | Nói thật, không nói hai lưỡi, nói lời nhu hòa, nói lời thông minh. | Nói lời chân thật, nói lời không chia rẽ, nói lời nhu hòa, nói lời chín chắn — | Áp dụng TM chuẩn cho an4.148:1.3 ('Nói dối, nói lời chia rẽ, nói lời thô ác, nói lời phù phiếm —' thay 'nói láo, nói hai lưỡi' ở HTMC), giữ đối xứng sát nghĩa phủ định cho apisuṇā vācā ('nói lời không chia rẽ', không diễn giải rộng như EN 'harmonious'), và hiệu đính mantabhāsā theo chú giải AA (mantaṁ nāma paññā: lời nói cân nhắc bằng trí tuệ) thành 'nói lời chín chắn' thay 'nói lời thông minh'. |

### AN 4.150 — Kinh Lõi Tinh Túy (*Sārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.150:2.1` | *Ābhā pabhā ca ālokā,* | (Cả HTMC lẫn EN Sujato đều bỏ toàn bộ dòng kết phẩm 1.6, kệ Uddāna 2.0–2.4 và dòng kết Nhóm năm mươi kinh thứ ba 2.5) | Hào Quang, Ánh Sáng cùng Ánh Chiếu, | Khôi phục trọn vẹn dòng kết Phẩm 15 (1.6), dòng dẫn Uddāna (2.0) và dòng kết Paṇṇāsaka thứ ba (2.5) theo đúng TM chuẩn, kèm 4 câu kệ thể thất ngôn khớp đủ 10 tiêu đề kinh Phẩm 15 trong config.py. |
| `an4.150:2.3` | *Dve kālā caritā dve ca,* | *(không trích riêng)* | Hai kinh Thời cùng hai kinh Hạnh, | Sửa câu kệ Uddāna 'Hai Thời Gian cùng hai kinh Hạnh,' → 'Hai kinh Thời cùng hai kinh Hạnh,' giữ đủ 7 chữ và đồng bộ thân kinh an4.146–147 (R1-01 MODIFIED). |

### AN 4.153 — Kinh Tuệ Lực (*Paññābalasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.153:1.3` | *Paññābalaṁ, vīriyabalaṁ, anavajjabalaṁ, saṅgahabalaṁ—* | Tuệ lực, tấn lực, vô tội lực, năng nhiếp lực. (và an4.155:1.3: 'Giản trạch lực') | Tuệ lực, tấn lực, vô tội lực, nhiếp pháp lực — | Chuẩn hóa tên phẩm '16. Phẩm Căn' (thay 'XVI. Phẩm Các Căn' của HTMC), giữ thống nhất tấn căn/tấn lực theo đa số kho dự án, đổi 'năng nhiếp lực' sang 'nhiếp pháp lực' (đồng bộ Saṅgaha = Nhiếp Pháp tại an4.32:0.3), và thống nhất paṭisaṅkhānabalaṁ tại an4.155:1.3 là 'tư trạch lực' khớp tiêu đề config.py 'Kinh Tư Trạch Lực' thay vì 'giản trạch lực'. |

### AN 4.156 — Kinh Kiếp (*Kappasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.156:1.3` | *Yadā, bhikkhave, kappo saṁvaṭṭati, taṁ na sukaraṁ saṅkhātuṁ—* | Khi kiếp chuyển thành, này các Tỷ-kheo, thật không dễ gì để ước tính có bao nhiêu năm như vậy, có nhiều trăm năm như vậy, có nhiều ngàn năm như vậy. Có nhiều trăm ngàn năm như vậy. | Khi nào, này các Tỷ-kheo, một kiếp thu rút tan hoại, thật không dễ gì tính đếm được— | Sửa lỗi đảo nghĩa saṁvaṭṭati/vivaṭṭati trong bản HTMC (HTMC dịch ngược saṁvaṭṭati là 'chuyển thành' và vivaṭṭati là 'chuyển hoại', đúng phải là saṁvaṭṭati = thu rút tan hoại, vivaṭṭati = mở ra hình thành), đồng thời phân biệt asaṅkhyeyyāni ('không thể tính đếm', nối mạch với saṅkhātuṁ) khỏi appamāṇa ('vô lượng'), khôi phục đầy đủ các đoạn lược 2.2, 3.2, 4.2 và chốt chính xác 4 bậc đơn vị năm. |

### AN 4.157 — Kinh Bệnh (*Rogasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.157:1.4` | *Dissanti, bhikkhave, sattā kāyikena rogena ekampi vassaṁ ārogyaṁ paṭijānamānā, dvepi vassāni...* | Này các Tỷ-kheo, chúng ta thấy có chúng sinh tự nhận mình là không thân bệnh được một năm, tự nhận mình là không thân bệnh được hai năm, được ba … được bốn … được năm … được mười … được hai mươi … được ba mươi … được bốn mươi … tự nhận mình là không thân bệnh được năm mươi năm, tự nhận mình là không thân bệnh được một trăm năm. | Này các Tỷ-kheo, có thể thấy những chúng sinh tự nhận mình không mắc bệnh về thân được một năm, tự nhận mình không mắc bện... | Khôi phục trọn vẹn 11 mốc năm (1, 2, 3, 4, 5, 10, 20, 30, 40, 50, 100 năm) bị EN Sujato lược gọn, bổ sung cụm bhiyyopi ('và còn lâu hơn thế') bị HTMC bỏ sót, chuẩn hóa chính tả 'sinh', và giữ đúng thứ tự MS ở an4.157:1.3 (bệnh thân trước, bệnh tâm sau — EN đảo ngược). |
| `an4.157:2.4` | *So mahiccho samāno vighātavā asantuṭṭho itarītaracīvarapiṇḍapātasenāsanagilānappaccayabhesaj...* | Người ấy vì nhiều dục lớn, bực bội tức tối, không tự bằng lòng với các vật dụmg như y, đồ ăn khất thực, sàng tọa, dược phẩm trị bệnh, khởi lên thèm khát, ác dục, muốn được các điều không được tán thán, muốn được các lợi dưỡng, cung kính, danh vọng. | Vì có dục lớn, bực bội, không biết đủ với bất cứ loại y phục, đồ ăn khất thực, sàng tọa, dược phẩm và vật dụng trị bệnh nà... | Sửa lỗi từ nguyên điển hình trong HTMC: anavañña (an- + avañña = 'không bị khinh miệt'), không phải na vaṇṇa ('không được tán thán', lặp ở 2.4, 2.5 và 3.2); đồng thời khôi phục itarītara- ('bất cứ loại... nào có được'), sửa lỗi chính tả 'vật dụmg', và sửa vātātapa ở 3.2 thành 'gió, nắng' (HTMC dịch nhầm 'gió và mưa'). |

### AN 4.158 — Kinh Thối Đọa (*Parihānisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.158:2.2` | *‘parihāyāmi kusalehi dhammehi’.* | “Tôi thối đọa khỏi các thiện pháp “. | ‘Ta đang thối đọa khỏi các thiện pháp.’ | Đồng bộ theo TM chuẩn trên cả 4 câu an4.158:2.2, 2.7, 3.2, 3.7 kèm dấu ngoặc đơn cong đóng '’' khớp nguyên bản MS Pāli (đảm bảo cân bằng cặp ngoặc kép tuyệt đối), đồng thời thống nhất chính tả 'Tỷ-kheo ni', 'Này chư Hiền' và dịch sát gambhīresu ṭhānāṭhānesu paññācakkhu ('tuệ nhãn ... thâm nhập được những vấn đề sâu xa về điều khả hữu và bất khả hữu'). |

### AN 4.159 — Kinh Tỷ-kheo ni (*Bhikkhunīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.159:1.2` | *ekaṁ samayaṁ āyasmā ānando kosambiyaṁ viharati ghositārāme.* | *(không trích riêng)* | Một thời, Tôn giả Ānanda trú ở Kosambī, tại tinh xá Ghositārāma. | Đổi 'tại khu vườn Ghosita (Ghositārāma).' → 'tại tinh xá Ghositārāma.' bỏ chú ngoặc không đồng nhất, khớp 6/14 TM (R1-11 ACCEPTED). |
| `an4.159:5.3` | *Kiñcetaṁ paṭicca vuttaṁ?* | Như vậy, được nói đến, chính do duyên này được nói đến. | Điều này được nói ra do duyên gì? | Trong an4.159:5.3, 6.3 và 7.3, Pāli MS dùng câu hỏi bị động không chủ ngữ (khác câu dẫn lời Phật nên không dịch 'Ngài' như mẫu TM) vì Tôn giả Ānanda đang tự giải thích lời mình vừa nói ở 4.1–4.6. Ngoài ra bản dịch khôi phục đầy đủ an4.159:2.1–2.3, 5.7, 6.9, 7.10 (bị EN Sujato bỏ trống) và câu đầy đủ 7.7 (bị HTMC lược). |
| `an4.159:5.5` | *‘neva davāya na madāya na maṇḍanāya na vibhūsanāya, yāvadeva imassa kāyassa ṭhitiyā yāpanāya...* | *(không trích riêng)* | ‘Không phải để vui đùa, không phải để kiêu mạn, không phải để trang sức, không phải để làm đẹp thân, mà chỉ để thân này đư... | Sửa 'yātrā': 'ta sẽ có phương tiện sinh sống' → 'đời sống của ta sẽ được duy trì' (10/10 TM); 'được duy trì' ('ṭhitiyā') → 'được tồn tại'; 'đam mê' ('na madāya') → 'kiêu mạn' (4/9 TM); bỏ 'nghĩ rằng:' thừa trong trích dẫn (R1-01, R1-08 ACCEPTED). |
| `an4.159:5.6` | *So aparena samayena āhāraṁ nissāya āhāraṁ pajahati.* | Vị ấy sau một thời gian, dầu cho y cứ vào đồ ăn, vẫn không đắm trước đồ ăn. | Về sau, nương vào vật thực, vị ấy đoạn trừ vật thực. | Giữ nguyên cấu trúc đối xứng nghịch lý của MS ('nương vào vật thực, đoạn trừ vật thực') tương đương taṇhaṁ nissāya taṇhaṁ pajahati (6.8) và mānaṁ nissāya mānaṁ pajahati (7.9) thay vì diễn giải nhẹ đi như HTMC; đồng thời khôi phục cụm yātrā ('phương tiện sinh sống') bị HTMC bỏ sót ở 5.5 và giữ ẩn dụ gốc methune ca setughāto ('sự phá bỏ cây cầu') ở 4.8 và 8.2. |

### AN 4.160 — Kinh Luật Của Bậc Thiện Thệ (*Sugatavinayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.160:7.2` | *Tesaṁ pacchimā janatā diṭṭhānugatiṁ āpajjati.* | Và những thế hệ sau tiếp nối theo tà kiến của họ. | Lớp người đi sau noi theo nếp sống thấy nơi họ. | Áp dụng TM chuẩn, sửa lỗi HTMC nhầm diṭṭhānugati ('noi theo điều thấy được' từ diṭṭha) thành 'tà kiến' (TTC 6) / 'chánh kiến' (TTC 10); đồng thời khắc phục lỗi mất chữ phủ định 'không' nghiêm trọng trong HTMC TTC 10 ('bỏ rơi gánh nặng sống viễn ly' làm đảo nghĩa okkamane nikkhittadhurā, paviveke pubbaṅgamā ở 11.1), khôi phục 11.3 bị EN Sujato lược và sửa lỗi đánh máy 'chỗ ý cứ' thành 'chỗ nương tựa' (6.2, 10.2). |
| `an4.160:11.7` | *Indriyavaggo paṭhamo.* | *(không trích riêng)* | Phẩm Căn là phẩm thứ nhất. | Bỏ ngoặc Pāli thừa '(Indriyavagga)': 'Phẩm Căn là phẩm thứ nhất.' đồng bộ chuẩn kết phẩm AN 4 (R1-15 ACCEPTED). |
| `an4.160:12.1` | *Indriyāni saddhā paññā,* | (Không có trong bản HTMC và EN Sujato) | Các Căn, Tín, Tuệ, | Khôi phục trọn vẹn dòng kết phẩm Indriyavaggo paṭhamo (11.7 — phẩm thứ nhất của Tứ Tập Năm Mươi Kinh) và bài kệ tóm tắt Uddāna 4 dòng (12.0–12.4) bị cả bản HTMC lẫn EN Sujato bỏ sót, liệt kê đủ 10 bài kinh của Phẩm 16 (an4.151..an4.160). |

### AN 4.161 — Kinh Tóm Tắt (*Saṅkhittasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.161:0.2` | *17. Paṭipadāvagga* | XVII. Phẩm Đạo Hành / 4.161. Tóm Tằt / 4.162. Với Chi Tiết / cố bốn đạo hành này. | 17. Phẩm Con Đường Thực Hành | Chuẩn hóa tên phẩm và tiêu đề theo config.py; tẩy ký tự cổ U+00D0 'Đ' trong bản HTMC thành 'Đ'; sửa lỗi đánh máy HTMC 'Tóm Tằt' (an4.161:0.3) và 'cố bốn đạo hành này' (an4.161:1.7); khôi phục dòng kết 'Thứ nhất.' (an4.161:1.8) và 'Thứ hai.' (an4.162:5.10) bị EN Sujato bỏ trống. |
| `an4.161:1.3` | *Dukkhā paṭipadā dandhābhiññā,* | Đạo hành khổ, thắng trí chậm; Đạo hành khổ, thắng trí nhanh; Đạo hành lạc, thắng trí chậm; Đạo hành lạc, thắng trí nhanh. | Con đường thực hành khổ, thắng trí chậm; | Đồng bộ theo chỉ thị lô an4_b27 và tên phẩm '17. Phẩm Con Đường Thực Hành' (tương đồng cách dịch ở dn33_b04), đồng thời ghi nhận rõ 4 dòng tm_matches.json kế thừa từ dn28_b01 (an4.161:1.4–1.5, an4.162:1.4–1.5) đang dùng từ 'đạo hành' để khâu hậu kiểm đối chiếu nếu cần khớp nguyên văn TM. |

### AN 4.162 — Kinh Giải Rộng (*Vitthārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.162:2.2` | *Idha, bhikkhave, ekacco pakatiyāpi tibbarāgajātiko hoti, abhikkhaṇaṁ rāgajaṁ dukkhaṁ domanas...* | Ở đây, có người bản tánh tham dục rất cường thịnh, luôn luôn cảm thọ khổ ưu do tham dục sinh; bản tánh sân rất cường thịnh, luôn luôn cảm thọ khổ ưu do sân hận sinh; | Ở đây, này các Tỷ-kheo, có người vốn dĩ bản tính có dục tham mãnh liệt, thường xuyên cảm thọ khổ và ưu do dục tham sinh. | Khôi phục hô ngữ 'này các Tỷ-kheo' (bhikkhave) bị HTMC lược ở an4.162:2.2; chuẩn hóa chính tả toàn dân 'bản tính', 'sinh' (thay 'bản tánh', dạng cũ của 'sinh'); bỏ chữ 'dục' thêm ngoài nguyên bản (rāga = tham, không phải kāmarāga); đồng nhất 'sân' (dosa) ở cả 4 mục thay vì lúc 'sân hận' lúc 'sân'; khôi phục trọn vẹn các đoạn tách câu 2.3–2.4, 3.2–3.4, 4.2–4.4, 5.2–5.4 (HTMC lược ở mục 3–4, EN Sujato gộp chung và bỏ trống 2.3–2.4, 3.3–3.4, 4.3–4.4, 5.3–5.4). |
| `an4.162:2.6` | *saddhindriyaṁ, vīriyindriyaṁ, satindriyaṁ, samādhindriyaṁ, paññindriyaṁ.* | tín căn, tấn căn, niệm căn, định căn, tuệ căn. | tín căn, tinh tấn căn, niệm căn, định căn, tuệ căn. | Áp dụng nguyên văn TM chuẩn cho 5 căn ('tinh tấn căn' thay 'tấn căn' của HTMC) ở an4.162:2.6, 3.6, 5.6; giữ đúng lược dẫn MS '…pe…' ở an4.162:4.6 thành 'tín căn … tuệ căn.' khớp 100% TM chuẩn. |
| `an4.162:2.7` | *So imesaṁ pañcannaṁ indriyānaṁ muduttā dandhaṁ ānantariyaṁ pāpuṇāti āsavānaṁ khayāya.* | Do năm căn này mềm yếu, người ấy đạt được Vô gián định một cách chậm chạp để đoạn diệt các lậu hoặc. | Do năm căn này mềm yếu, vị ấy chậm đạt được nhân duyên vô gián để đoạn tận các lậu hoặc. | Nguyên bản MS chỉ có ānantariyaṁ (không có samādhi), nên dịch sát 'điều kiện vô gián' thay vì thêm từ Chú giải 'Vô gián định' của HTMC hay thêm 'in the present life' như EN Sujato; đồng thời dịch sát mudūni ('mềm yếu') và adhimattāni ('mạnh mẽ vượt trội') ở cả 4 mục (an4.162:2.5, 2.7, 3.5, 3.7, 4.5, 4.7, 5.5, 5.7), không tự ý thêm từ 'rất'/'hết sức' và khôi phục liên từ 'ca' ('Và') ở cả 4 câu hỏi 2.1, 3.1, 4.1, 5.1. |
| `an4.162:4.2` | *Idha, bhikkhave, ekacco pakatiyāpi na tibbarāgajātiko hoti, nābhikkhaṇaṁ rāgajaṁ dukkhaṁ dom...* | Ở đây, này các Tỷ-kheo, có người bản tánh tham dục không có cường thịnh … thường không có cảm thọ khổ ưu do tham dục sinh … | Ở đây, này các Tỷ-kheo, có người vốn dĩ bản tính không có dục tham mãnh liệt, không thường xuyên cảm thọ khổ và ưu do dục ... | Hiệu đính phủ định nābhikkhaṇaṁ (na + abhikkhaṇaṁ = 'không thường xuyên', thay vì 'thường không có cảm thọ' ở HTMC); đồng thời kiểm chứng phạm vi MS an4.162 không có 5 quán bất tịnh/nhàm chán (asubhānupassī, āhāre paṭikūlasaññī, sabbaloke anabhiratasaññī, sabbasaṅkhāresu aniccānupassī, maraṇasaññā — thuộc kinh kế tiếp an4.163) nên tuyệt đối không chèn thêm ngoài nguyên bản. |

### AN 4.163 — Kinh Bất Tịnh (*Asubhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.163:0.2` | *17. Paṭipadāvagga* | XVII. Phẩm Đạo Hành / 4.166. Với Các Chi Tiết / 4.167. Sàriputta Và Moggallàna (Sariputta_Va_Moggallana) / 4.168. Moggallàna và Sàriputta (Moggallana_va_Sariputta) | 17. Phẩm Con Đường Thực Hành | Chuẩn hóa tên phẩm và 6 tiêu đề kinh theo config.py và nguyên bản Pāli Mahāsaṅgīti; tẩy ký tự cổ U+00D0 'Đ' thành 'Đ'; chỉnh tiêu đề an4.166 (Ubhayasutta = Kinh Cả Hai thay vì 'Với Các Chi Tiết' của HTMC); giữ đúng ánh xạ ngược tên file HTMC ở an4.167 (Mahāmoggallānasutta) và an4.168 (Sāriputtasutta); khôi phục 6 dòng kết 'Thứ ba.' .. 'Thứ tám.' bị EN Sujato bỏ trống. |
| `an4.163:1.4` | *dukkhā paṭipadā khippābhiññā,* | Đạo hành khổ, thắng trí nhanh; Đạo hành lạc, thắng trí chậm (tm_matches.json cũ ghi 'đạo hành khổ/lạc') | con đường thực hành khổ, thắng trí nhanh; | Nhất quán 100% thuật ngữ paṭipadā = 'con đường thực hành' theo lô an4_b27 và tên phẩm '17. Phẩm Con Đường Thực Hành', hiệu đính các dòng còn sót từ 'đạo hành' trong tm_matches.json tại an4.163:1.4–1.5, an4.166:1.4–1.5, an4.167:2.4–2.5, an4.168:2.4–2.5. |
| `an4.163:2.2` | *Idha, bhikkhave, bhikkhu asubhānupassī kāye viharati, āhāre paṭikūlasaññī, sabbaloke anabhir...* | với tưởng nhàm chán đối với các món ăn, với tưởng không hoan hỷ đối với tất cả thế giới, quán vô thường đối với tất cả hành, với tưởng chết, khéo an trú nội tâm. | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo sống quán bất tịnh trên thân, có tưởng ghê tởm đối với thức ăn, có tưởng không thích th... | Phân biệt sát nghĩa paṭikūla ('ghê tởm', EN Sujato: repulsiveness) với anabhirati ('không hoan hỷ', EN Sujato: dissatisfaction); tuân thủ từ điển khóa cứng saṅkhārā = 'các hành'; tách đúng câu 2.2–2.3 và giữ liên từ kho panassa ('và'). |
| `an4.163:2.5` | *saddhābalaṁ, hiribalaṁ, ottappabalaṁ, vīriyabalaṁ, paññābalaṁ.* | tín lực, tàm lực, quý lực, tấn lực, tuệ lực / đạt được Vô gián định một cách chậm chạp để đoạn diệt các lậu hoặc. | tín lực, tàm lực, quý lực, tinh tấn lực, tuệ lực. | Dùng đủ 'tinh tấn lực' (khớp canonical_tm và 'tinh tấn căn'); đồng bộ an4_b27 và tm_matches.json dịch ānantariyaṁ = 'nhân duyên vô gián' (không thêm từ Chú giải 'định' như HTMC hay 'in the present life' như EN Sujato); dùng 'đoạn tận' đồng nhất cho āsavānaṁ khayāya ở cả 4 mục. |
| `an4.163:4.2` | *Idha bhikkhave, bhikkhu vivicceva kāmehi vivicca akusalehi dhammehi savitakkaṁ savicāraṁ viv...* | ly dục, ly pháp bất thiện … chứng và trú Thiền thứ nhất; … ly hỷ trú xả … chứng và trú Thiền thứ ba … | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo ly các dục, ly các pháp bất thiện, chứng và trú thiền thứ nhất, có tầm, có tứ, có hỷ và... | Khôi phục trọn vẹn công thức Sơ thiền và Tam thiền bị HTMC lược bằng dấu '…'; dịch sát vivekajaṁ ('sinh từ viễn ly'), virāgā ('ly tham đối với'), sato ('có niệm', không tự thêm 'chánh'); kế thừa nguyên văn TM cho Nhị thiền (4.3) và Tứ thiền (4.5); đồng bộ viết thường 'thiền thứ nhất/hai/ba/tư' và bảo toàn ngoặc đơn cong ‘…’. |
| `an4.163:4.4` | *pītiyā ca virāgā upekkhako ca viharati sato ca sampajāno sukhañca kāyena paṭisaṁvedeti yaṁ t...* | *(không trích riêng)* | và do ly tham đối với hỷ, vị ấy trú xả, có niệm, tỉnh giác và cảm thọ lạc bằng thân, chứng và trú thiền thứ ba, điều mà cá... | Đổi "trạng thái mà ... ‘Bậc trú xả, có niệm, trú an lạc’;" → "điều mà các bậc Thánh tuyên thuyết: ‘người trú xả, có niệm, trú an lạc’;" và rút gọn "và" lặp dày (F05 MODIFIED). |
| `an4.163:5.2` | *Idha, bhikkhave, bhikkhu vivicceva kāmehi vivicca akusalehi dhammehi savitakkaṁ savicāraṁ vi...* | Tỷ-kheo ly dục, ly pháp bất thiện … chứng và trú Thiền thứ nhất … chứng và trú Thiền thứ hai … chứng và trú Thiền thứ ba … chứng và trú Thiền thứ tư … | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo ly các dục, ly các pháp bất thiện, chứng và trú thiền thứ nhất, có tầm, có tứ, có hỷ và... | Bám sát đúng cấu trúc liệt kê và dấu lược dẫn …pe… của MS (Sơ thiền nêu đủ, 3 thiền sau lược), khác với HTMC lược cả Sơ thiền và EN Sujato lược luôn mệnh đề Sơ thiền. |

### AN 4.164 — Kinh Kham Nhẫn Thứ Nhất (*Paṭhamakhamasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.164:1.3` | *Akkhamā paṭipadā, khamā paṭipadā, damā paṭipadā, samā paṭipadā.* | Đạo hành không kham nhẫn, đạo hành kham nhẫn, đạo hành nhiếp phục, đạo hành an tịnh. | Con đường thực hành không kham nhẫn, con đường thực hành kham nhẫn, con đường thực hành điều phục, con đường thực hành an ... | Dùng 'điều phục' cho damā paṭipadā khớp canonical_tm (√dam = điều phục/taming) và 'an tịnh' cho samā paṭipadā (đồng điệu với động từ sameti = 'làm an tịnh' ở 4.2 và 165:5.2; canonical_tm ở chỗ khác dùng 'tịch tịnh'). |
| `an4.164:1.5` | *Idha, bhikkhave, ekacco akkosantaṁ paccakkosati, rosantaṁ paṭirosati, bhaṇḍantaṁ paṭibhaṇḍati.* | chưởi mắng lại kẻ đã chưởi mắng, sân hận lại với kẻ đã sân hận, gây lộn lại với kẻ đã gây lộn (mục 3 đổi sang 'nhiếc mắng'). | Ở đây, này các Tỷ-kheo, có người mắng nhiếc lại người mắng nhiếc, nổi giận lại người nổi giận, gây gổ lại người gây gổ. | Tẩy từ phương ngữ 'chưởi' của HTMC; đồng nhất từ vựng giữa 1.5 và 2.2 (HTMC đổi chưởi mắng → nhiếc mắng); dịch đúng nghĩa khởi động/trả đũa của rosantaṁ paṭirosati ('chọc giận', EN Sujato: annoys) và bhaṇḍantaṁ paṭibhaṇḍati ('gây gổ') theo canonical_tm. |
| `an4.164:3.9` | *yatvādhikaraṇamenaṁ manindriyaṁ asaṁvutaṁ viharantaṁ abhijjhādomanassā pāpakā akusalā dhammā...* | thọ trì ý căn, sống với sự chế ngự ý căn. | do nguyên nhân nào mà nếu sống không thu thúc ý căn thì tham và ưu, các ác bất thiện pháp có thể tràn ngập vị ấy, vị ấy th... | Sửa lỗi đánh máy 'thọ trì ý căn' (đúng ra là 'hộ trì' như câu nhãn căn ngay trước) trong HTMC an4.164:TTC4; dùng đúng cụm 'tham và ưu' (abhijjhādomanassā, thay vì 'tham ái, ưu bi' ở HTMC) và giữ nhất quán dấu chấm phẩy cuối 3.8 / chữ thường đầu 3.9 khớp Pāli và tm_matches.json. |
| `an4.164:4.2` | *Idha, bhikkhave, bhikkhu uppannaṁ kāmavitakkaṁ nādhivāseti pajahati vinodeti sameti byantīka...* | không có chấp nhận các pháp ác bất thiện tầm khởi lên, từ bỏ, tẩy sạch, làm cho an tịnh, chấm dứt, khiến đi đến không sinh hữu. | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo không chấp nhận dục tầm đã sinh mà từ bỏ, trừ khử, làm an tịnh, chấm dứt, làm cho không... | Ghi nhận biến thể hiếm có động từ thứ 5 'sameti' ('làm an tịnh') trong chuỗi công thức ở AN 4.164–4.165 (phù hợp tên samā paṭipadā); bỏ chữ 'tầm' HTMC thêm thừa ở mệnh đề cuối (MS chỉ có pāpake akusale dhamme); dịch rõ thể lặp distributive uppannuppanne ('mỗi khi ... sinh khởi'); chuẩn hóa 'sinh hữu' → 'làm cho không còn hiện hữu'. |

### AN 4.165 — Kinh Kham Nhẫn Thứ Hai (*Dutiyakhamasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.165:2.2` | *Idha, bhikkhave, ekacco akkhamo hoti sītassa uṇhassa jighacchāya pipāsāya, ḍaṁsamakasavātāta...* | ruồi muỗi … những hình thức chưởi mắng, phỉ báng … chết điếng người. | Ở đây, này các Tỷ-kheo, có người không kham nhẫn lạnh, nóng, đói, khát, sự xúc chạm của ruồi trâu, muỗi, gió, nắng và các ... | Tách rõ ḍaṁsa ('ruồi trâu') và makasa ('muỗi'); dịch sát pāṇahara ('có thể cướp đi mạng sống', EN Sujato: life-threatening) thay vì 'chết điếng người' giảm nhẹ sắc thái; giữ đúng 7 tính từ cảm thọ khổ; tẩy 'chưởi' của HTMC; khôi phục trọn vẹn mục 3.2, 4.2–4.8, 5.2 mà HTMC lược '(như kinh 164.4/164.5)'. |

### AN 4.166 — Kinh Cả Hai (*Ubhayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.166:2.1` | *Tatra, bhikkhave, yāyaṁ paṭipadā dukkhā dandhābhiññā, ayaṁ, bhikkhave, paṭipadā ubhayeneva h...* | đạo hành này về cả hai phương diện gọi là hạ liệt … do đau khổ nên gọi là hạ liệt … do chậm nên gọi là hạ liệt … cả hai phương diện, được gọi là thù thắng. | Trong đó, này các Tỷ-kheo, con đường thực hành nào là khổ, thắng trí chậm, thì con đường thực hành ấy, này các Tỷ-kheo, đư... | Dịch sát bị động akkhāyati ('được tuyên thuyết là') và danh từ trừu tượng dukkhattā/dandhattā ('do tính chất khổ / tính chất chậm'); giữ đầy đủ chủ ngữ và phép lặp trang nghiêm của MS. |

### AN 4.167 — Kinh Đại Mục-kiền-liên (*Mahāmoggallānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.167:1.1` | *Atha kho āyasmā sāriputto yenāyasmā mahāmoggallāno tenupasaṅkami; upasaṅkamitvā āyasmatā mah...* | Tôn giả Sàriputta đi đến Tôn giả Moggallàna … (an4.168 lược '…') | Bấy giờ, Tôn giả Xá-lợi-phất đi đến chỗ Tôn giả Đại Mục-kiền-liên; sau khi đến, Tôn giả chào hỏi thân mật với Tôn giả Đại ... | Áp dụng bảng proper_noun_canonical_map (Sāriputta = Xá-lợi-phất, Mahāmoggallāna = Đại Mục-kiền-liên; hô ngữ āvuso moggallāna giữ đúng rút gọn 'Này Hiền giả Mục-kiền-liên') thay cho dạng dấu huyền Pāli 'Sàriputta/Moggallàna' của HTMC; bổ sung nghĩa sāraṇīyaṁ ('đáng ghi nhớ'); dịch trọn vẹn an4.167:3.2–3.4 và an4.168:1.1–1.2, 2.2–2.7, 3.2–3.4 bị HTMC hoặc EN Sujato lược. |
| `an4.167:3.5` | *Imāsaṁ, āvuso, catunnaṁ paṭipadānaṁ yāyaṁ paṭipadā dukkhā khippābhiññā, imaṁ me paṭipadaṁ āg...* | 4.167 (Sariputta_Va_Moggallana): Moggallàna đáp khổ, thắng trí nhanh \| 4.168 (Moggallana_va_Sariputta): Sàriputta đáp lạc, thắng trí nhanh | Này Hiền giả, trong bốn con đường thực hành này, con đường thực hành nào là khổ, thắng trí nhanh, chính nhờ nương vào con ... | Đối chiếu chuẩn xác nội dung hai kinh: an4.167 (Mahāmoggallānasutta) do Tôn giả Xá-lợi-phất hỏi và Tôn giả Đại Mục-kiền-liên trả lời (dukkhā khippābhiññā); an4.168 (Sāriputtasutta) do Tôn giả Đại Mục-kiền-liên hỏi và Tôn giả Xá-lợi-phất trả lời (sukhā khippābhiññā); không bị nhầm bởi tên file HTML/MD cũ của HTMC. |

### AN 4.169 — Kinh Hữu Hành (*Sasaṅkhārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.169:0.2` | *17. Paṭipadāvagga* | XVII. Phẩm Đạo Hành / 4.169. Với Một Vài Nỗ Lực / 4.170. Gắn Liền Cột Chặt / XVIII. Phẩm Tư Tâm Sở / 4.171. Với Tư Tâm Sở / 4.172. Được Ngã Tánh / 4.173. Phân Tích | 17. Phẩm Con Đường Thực Hành | Chuẩn hóa tên phẩm và tiêu đề theo config.py; tẩy ký tự cổ U+00D0 'Đ' thành 'Đ'; đồng thời ghi nhận lệch đánh số giữa Mahāsaṅgīti/SuttaCentral và HTMC: HTMC tách phần hai của an4.171 (attabhāvapaṭilābhā) thành 4.172 ('Được Ngã Tánh'), nên Vibhattisutta (MS an4.172) ở HTMC mang số 4.173 ('Phân Tích'), còn Mahākoṭṭhikasutta (MS an4.173) không nằm trong phần tham chiếu HTMC 4.169–4.173 (bản HTMC đánh số 4.174). |
| `an4.169:1.3` | *Idha, bhikkhave, ekacco puggalo diṭṭheva dhamme sasaṅkhāraparinibbāyī hoti.* | Hữu hành Niết-bàn / Vô hành Niết-bàn / khi thân hoại mạng chung | Ở đây, này các Tỷ-kheo, có hạng người nhập Niết-bàn hữu hành ngay trong hiện tại. | Dùng 'hữu hành' / 'vô hành' khớp tên kinh 'Kinh Hữu Hành' theo config.py (lưu ý canonical_tm.json ở các kinh trước dịch là 'bậc nhập Niết-bàn cần dụng công / không cần dụng công' và EN Sujato dịch 'by making extra effort / without making extra effort', tương ứng chú giải). Riêng kāyassa bhedā trong MS không có paraṁ maraṇā nên bỏ chữ 'mạng chung' HTMC thêm vào; giữ chính xác dấu lược '…' ở an4.169:4.2, 4.4, 4.6, 5.2, 5.5 và khôi phục trọn 5 hữu học lực, 5 căn ở 2.5, 2.7, 3.5, 3.7, 5.4, cũng như 3 câu kết bị HTMC lược ở 2.9, 3.9, 5.7 (và sửa lỗi chính tả HTMC 'vô hành Niết Bàn' ở 4.8). |
| `an4.169:2.2` | *Idha, bhikkhave, bhikkhu asubhānupassī kāye viharati, āhāre paṭikūlasaññī, sabbaloke anabhir...* | sống quán bất tịnh trên thân, với tưởng nhàm chán đối với các món ăn, với tưởng không hoan hỷ đối với tất cả thế giới, quán vô thường đối với tất cả hành | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo sống tùy quán bất tịnh trên thân, có tưởng ghê tởm đối với vật thực, có tưởng không ưa ... | Bám sát anupassī ('tùy quán' khớp TM), paṭikūla ('ghê tởm' thay 'nhàm chán'), āhāra ('vật thực'), anabhirati ('không ưa thích'), sabbasaṅkhāresu ('tất cả các hành' theo từ điển khóa cứng); khôi phục trọn câu này ở an4.169:3.2–3.3 (bản HTMC lược bằng '…'). |

### AN 4.170 — Kinh Song Hành (*Yuganaddhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.170:2.1` | *“Yo hi koci, āvuso, bhikkhu vā bhikkhunī vā mama santike arahattappattiṁ byākaroti, sabbo so...* | tất cả vị ấy được đầy đủ bốn chi phần này, hoặc là một trong bốn chi phần này. | “Này chư Hiền, bất cứ vị Tỷ-kheo hay Tỷ-kheo-ni nào tuyên bố sự chứng đắc quả A-la-hán trước mặt tôi, tất cả đều do bốn co... | HTMC dịch nhầm magga ('con đường') thành 'chi phần' và tự thêm 'đầy đủ'; MS an4.170:2.1 dùng catūhi maggehi (không có imehi), còn an4.170:7.1 mới có imehi catūhi maggehi ('bốn con đường này'). Đồng thời giữ 'chỉ' / 'quán' (samatha/vipassanā) và 'song hành' (yuganaddha) khớp tên kinh 'Kinh Song Hành', khác EN Sujato dùng 'serenity / discernment / in conjunction'. |
| `an4.170:6.1` | *Puna caparaṁ, āvuso, bhikkhuno dhammuddhaccaviggahitaṁ mānasaṁ hoti.* | Lại nữa, này chư Hiền, Tỷ-kheo với các dao động đối với các pháp được hoàn toàn dứt sạch. | Lại nữa, này chư Hiền, có vị Tỷ-kheo tâm trí bị chi phối bởi trạo cử đối với Pháp. | Lỗi nghiêm trọng trong HTMC: đảo ngược hoàn toàn nghĩa của dhammuddhaccaviggahitaṁ mānasaṁ ('tâm trí bị nắm giữ/chi phối bởi trạo cử đối với Pháp', tương đương EN Sujato 'mind is seized by restlessness to realize the teaching') thành 'dao động được hoàn toàn dứt sạch'. Sau trạng thái bị trạo cử pháp chi phối ấy, đến câu an4.170:6.2 tâm mới được an trú, an lắng, nhất tâm và định tĩnh (khớp TM). |
| `an4.170:7.3` | *Paṭipadāvaggo dutiyo.* | (bản HTMC SuttaCentral không dịch phần kết phẩm và kệ Uddāna) | Phẩm Con Đường Thực Hành là phẩm thứ hai. | Khôi phục trọn vẹn kết phẩm 17 (thứ hai trong 50 kinh thứ tư — Catukkanipāta) và kệ Uddāna đếm đúng 10 kinh: (1) Saṅkhitta/4.161, (2) Vitthāra/4.162, (3) Asubha/4.163, (4–5) hai kinh Khama/4.164–4.165, (6) Ubhaya/4.166, (7) Mahāmoggallāna/4.167, (8) Sāriputta/4.168, (9) Sasaṅkhāra/4.169, (10) Yuganaddha/4.170. Đồng thời khôi phục 'Navamaṁ.' (an4.169:5.9 = 'Thứ chín.') bị EN Sujato bỏ trống. |

### AN 4.171 — Kinh Tư Tâm Sở (*Cetanāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.171:1.1` | *“Kāye vā, bhikkhave, sati kāyasañcetanāhetu uppajjati ajjhattaṁ sukhadukkhaṁ.* | khi nào có hành động về thân, do nhân thân tư tâm sở ... Hay là do vô minh … | “Này các Tỷ-kheo, hoặc khi có thân, do nhân thân tư tâm sở mà lạc khổ sinh khởi ở nội tâm. | Hiệu đính 3 sai lệch trong HTMC: (1) kāye/vācāya/mane sati nghĩa là 'khi có thân/lời nói/ý', không phải 'khi nào có hành động về thân/lời/ý'; (2) liên từ vā mang nghĩa 'hoặc'; (3) avijjāpaccayāva (= avijjāpaccayā + eva) nghĩa là 'chỉ do duyên vô minh' (EN Sujato: 'But this is only when dependent on ignorance'), không phải 'Hay là do vô minh …'. |
| `an4.171:2.3` | *Sampajāno vā taṁ, bhikkhave, kāyasaṅkhāraṁ abhisaṅkharoti, yaṁpaccayāssa taṁ uppajjati ajjha...* | tự mình tỉnh giác làm thân hành ... do người khác làm thân hành đối với người ấy | Hoặc, này các Tỷ-kheo, có tỉnh giác tác tạo thân hành ấy, mà do duyên ấy lạc khổ ấy sinh khởi ở nội tâm vị ấy. | Bỏ chữ 'tự mình' không có trong Pāli sampajāno ở an4.171:2.3, 3.4, 4.3 (EN Sujato dịch 'after deliberation / without deliberation'); sửa đại từ -assa thành 'cho vị ấy' thay vì 'đối với người ấy'; giữ tách câu đúng 1–1 theo MS ở an4.171:3.2–3.3. |
| `an4.171:5.2` | *avijjāya tveva asesavirāganirodhā so kāyo na hoti yaṁpaccayāssa taṁ uppajjati ajjhattaṁ sukh...* | Do sự đoạn diệt, ly tham, không có dư tàn của vô minh, thân hành ấy không có ... khẩu hành ấy không có ... ý hành ấy không có. | nhưng chính do sự ly tham và đoạn diệt hoàn toàn không dư tàn của vô minh, nên không còn thân ấy làm duyên cho lạc khổ ấy ... | Bản MS là so kāyo, sā vācā, so mano ('thân ấy, lời nói ấy, ý ấy'), KHÔNG phải kāyasaṅkhāra/vacīsaṅkhāra/manosaṅkhāra ('thân hành, khẩu hành, ý hành') như HTMC viết nhầm. Giữ trật tự chuẩn TM 'sự ly tham và đoạn diệt hoàn toàn không dư tàn' (asesavirāganirodhā) và giữ nguyên 3 dấu lược '…' khớp MS an4.171:5.3. |
| `an4.171:6.1` | *Cattārome, bhikkhave, attabhāvapaṭilābhā.* | có bốn cách này để được ngã tánh ... ngã tư tâm sở hoạt động | “Này các Tỷ-kheo, có bốn sự thọ đắc tự thân này. | Sửa thuật ngữ nhạy cảm giáo lý: attabhāvapaṭilābha theo TM là 'cách đạt được tự thân' (EN Sujato: 'kinds of incarnation'), KHÔNG phải 'được ngã tánh' (dễ gây hiểu nhầm thành bản ngã thường hằng hay tự tánh). Đồng thời dịch attasañcetanā là 'tư tâm sở của chính mình' thay cho 'ngã tư tâm sở'. |
| `an4.171:8.3` | *“Idha, sāriputta, ekaccassa puggalassa orambhāgiyāni saṁyojanāni appahīnāni honti, so diṭṭhe...* | năm hạ phần kiết sử / sau khi thân hoại mạng chung / đã trở lui lại, đã trở lui lại ... đã trở không trở lui lại, không trở lui lại ... từ bỏ (thân ái) | “Này Xá-lợi-phất, ở đây có một hạng người các hạ phần kiết sử chưa được đoạn tận, ngay trong hiện tại vị ấy chứng và an tr... | Nguyên bản MS không có số từ pañca ('năm') trước orambhāgiyāni saṁyojanāni nên dịch 'các hạ phần kiết sử' (không thêm chữ 'năm' như HTMC); MS chỉ có kālaṁ kurumāno ('khi mạng chung'), không có kāyassa bhedā; đồng thời tẩy sạch các lỗi lặp/đánh máy của HTMC SuttaCentral ('đã trở lui lại' lặp đôi, 'đã trở không trở lui lại', '(thân ái)' in nhầm thay '(thân ấy)'), và khôi phục an4.171:10.1 bị HTMC lược bằng '…'. |

### AN 4.172 — Kinh Phân Tích (*Vibhattisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.172:2.1` | *“Addhamāsūpasampannena me, āvuso, atthapaṭisambhidā sacchikatā odhiso byañjanaso.* | nghĩa vô ngại giải được chứng ngộ, vừa đặc biệt, vừa theo văn cú. ... tôi nói lên, tôi thuyết giảng, tôi nêu rõ, tôi trình bày, tôi an lập, tôi mở rộng, tôi phân tích, tôi phát lộ. Nếu ai có nghi ngờ gì hay phân vân gì, nào có ích gì người ấy hỏi tôi và tôi trả lời người ấy, khi bậc Đạo sư có mặt trước chúng ta | “Này chư Hiền, sau khi thọ đại giới được nửa tháng, tôi đã chứng ngộ tuệ phân tích nghĩa, theo từng điểm và theo từng văn cú. | Hiệu đính 4 điểm lớn: (1) dùng 'tuệ phân tích' (nghĩa, pháp, từ ngữ, biện tài) khớp TM (tương đương 'tứ vô ngại giải' trong truyền thống Việt Nam); (2) sửa odhiso ('theo từng điểm/giới hạn', EN Sujato 'piece by piece') mà HTMC dịch sai thành 'vừa đặc biệt'; (3) khớp đúng 7 động từ thay vì 8 động từ trong HTMC; (4) sửa lỗi nghiêm trọng trong HTMC tự chèn cụm 'nào có ích gì' làm lệch hẳn nghĩa câu mời hỏi của Tôn giả Xá-lợi-phất; khôi phục đầy đủ đoạn 3.2–3.4 và 4.2–4.4 bị HTMC/EN Sujato lược. |

### AN 4.173 — Kinh Mahākoṭṭhika (*Mahākoṭṭhikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.173:1.1` | *Atha kho āyasmā mahākoṭṭhiko yenāyasmā sāriputto tenupasaṅkami; upasaṅkamitvā āyasmatā sārip...* | (HTMC 4.173 trỏ sang Vibhattisutta; Mahākoṭṭhikasutta nằm ở HTMC 4.174 nên không có trong vi_minh_chau_ref.md) | Bấy giờ, Tôn giả Mahākoṭṭhika đi đến chỗ Tôn giả Xá-lợi-phất; sau khi đến, vị ấy chào hỏi thân mật với Tôn giả Xá-lợi-phất. | Giữ nguyên chính tả Pāli Mahāsaṅgīti 'Mahākoṭṭhika' (có 'k', khác EN Sujato ghi 'Mahākoṭṭhita') khớp tm_matches.json và config.py; áp dụng từ điển khóa cứng 'sáu xúc xứ' (phassāyatanā), TM 'hí luận' (papañca), TM 'sự ly tham và đoạn diệt hoàn toàn không dư tàn' (asesavirāganirodhā), và dịch gati trong 11.5–11.6 là 'tầm hoạt động' (phạm vi đi đến). |

### AN 4.174 — Kinh Ānanda (*Ānandasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.174:0.3` | *Ānandasutta* | 4.174. Kotthita (đoạn 1–3 là Mahākoṭṭhita hỏi Sāriputta, đoạn 4 mới nêu Ānanda hỏi Mahākoṭṭhita và lược bằng dấu ‘…’) | Kinh Ānanda | Bám sát 100% nguyên bản Mahāsaṅgīti (chỉ có Ānanda hỏi Mahākoṭṭhika, không có Sāriputta); chuẩn hóa tên riêng đủ dấu phụ (Ānanda, Mahākoṭṭhika), đồng bộ tiêu đề config.py và 18. Phẩm Tư Tâm Sở; khôi phục đầy đủ an4.174:10.3–10.8 bị EN Sujato lược trống và dòng kết ‘Thứ tư.’; giữ khóa cứng ‘xúc xứ’ (phassāyatana) và TM an4.174:10.9. |
| `an4.174:11.1` | *“‘Channaṁ, āvuso, phassāyatanānaṁ asesavirāganirodhā atthaññaṁ kiñcī’ti, iti vadaṁ appapañca...* | nói vậy là khiến trở thành hý luận một vấn đề không phải hý luận / sự đi đến / được chỉ tịnh | “‘Này Hiền giả, do sự ly tham và đoạn diệt không còn dư tàn của sáu xúc xứ, có gì khác nữa’, nói như vậy là hý luận điều k... | Bỏ từ thêm ngoài nguyên bản ‘một vấn đề’; chuẩn hóa asesavirāganirodhā theo trật tự MS ‘sự ly tham và đoạn diệt không còn dư tàn’; dịch sát gati = ‘phạm vi’ và vūpasamo = ‘lắng dịu’. |

### AN 4.175 — Kinh Upavāṇa (*Upavāṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.175:11.5` | *Puthujjano hi, āvuso, aññatra vijjācaraṇena.* | người phàm phu không có minh và hạnh nên không như thật thấy và biết, nhưng nếu có minh và hạnh đầy đủ như thật thấy và biết, là người chấm dứt (đau khổ). | Này Hiền giả, bởi lẽ kẻ phàm phu thì ở ngoài minh và hạnh. | Hiệu đính sai lệch nghiêm trọng của HTMC: MS tách rõ puthujjano aññatra vijjācaraṇena (11.5) với caraṇavipanno (11.6) và caraṇasampanno (11.7) — chỉ nói về hạnh (caraṇa), không gộp thêm ‘minh’ (vijjā) như HTMC. Đồng thời bỏ chú thích chèn ‘(đau khổ)’ sau antakaro, giữ khóa cứng puthujjana = ‘kẻ phàm phu’, saupādāna = ‘vẫn còn chấp thủ’, chuẩn hóa Upavāṇa (ṇ uốn lưỡi) và Xá-lợi-phất; khôi phục lời chào hỏi (1.1–1.2), an4.175:10.3–10.8 bị EN Sujato lược và dòng kết ‘Thứ năm.’. |

### AN 4.176 — Kinh Mong Cầu (*Āyācanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.176:3.3` | *Esā, bhikkhave, tulā etaṁ pamāṇaṁ mama sāvakānaṁ upāsakānaṁ, yadidaṁ citto ca gahapati hatth...* | *(không trích riêng)* | Này các Tỷ-kheo, đó là cán cân, đó là chuẩn mực cho các nam cư sĩ đệ tử của Ta, tức là gia chủ Citta và Hatthaka Āḷavaka. | Đồng bộ ‘Hatthaka ở Āḷavī’ → ‘Hatthaka Āḷavaka’ khớp 1–1 với an4.176:3.2 theo nguyên bản MS, khắc phục sự lệch kế thừa từ tm_matches.json (F01 ACCEPTED). |
| `an4.176:4.2` | *‘tādisā homi yādisā khujjuttarā ca upāsikā veḷukaṇḍakiyā ca nandamātā’ti.* | chơn chánh / Sàriputta, Moggallàna / Khema, Uppalavannà / Alavì / Khujjuttarà, Velukantaki, mẹ của Nandà | ‘Mong tôi được như nữ cư sĩ Khujjuttarā và mẹ của Nanda ở Veḷukaṇḍaka.’ | Kế thừa nguyên văn TM (1.1, 1.2, 2.3, 3.2, 3.3); lưu ý TM giữ dị thể nhẹ ‘Hatthaka Āḷavaka’ (3.2) và ‘Hatthaka ở Āḷavī’ (3.3). Chuẩn hóa phương ngữ ‘chơn chánh’ → ‘đúng đắn’, khôi phục dấu phụ Pāli đúng MS (đặc biệt veḷukaṇḍakiyā với ḷ, ṇḍ thay vì t, và nandamātā = mẹ của Nanda thay vì Nandà); khôi phục ‘Thứ sáu.’. |

### AN 4.177 — Kinh Rāhula (*Rāhulasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.177:2.3` | *Evametaṁ yathābhūtaṁ sammappaññāya disvā pathavīdhātuyā nibbindati, pathavīdhātuyā cittaṁ vi...* | Với trí tuệ, vị ấy tẩy sạch tâm. (đồng thời gộp tắt thủy giới, hỏa giới ở TTC 2–4) | Sau khi thấy như thật bằng chánh trí tuệ như vậy, vị ấy nhàm chán địa giới, làm cho tâm ly tham đối với địa giới. | Sửa lỗi dịch nhầm virājeti (vi + √rañj = làm cho ly tham) thành ‘tẩy sạch’ và sửa từ thêm ‘Với trí tuệ’ trong HTMC; kế thừa nguyên văn TM cho 1.1, 2.3, 3.3, 4.3, 5.3; khôi phục đầy đủ nội/ngoại thủy giới và hỏa giới (3.1–4.3). Ở 6.1 giữ khóa cứng taṇhā = ‘ái’, attā = ‘tự ngã’, sửa ‘chơn chánh minh quán kiêu mạn’ → ‘chân chánh thấu triệt ngã mạn’ (mānābhisamayā) và khôi phục ‘Thứ bảy.’. |

### AN 4.178 — Kinh Hồ Nước Bẩn (*Jambālīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.178:1.5` | *Tassa sakkāyanirodhaṁ manasi karoto sakkāyanirodhe cittaṁ na pakkhandati nappasīdati na sant...* | có thân diệt / phấn chấn, tịnh tín, an trú, giải thoát / phá hoại vô minh (bỏ chữ ‘tâm’ ở TTC 3) / hồ nước đã được nhiều năm / tức nước vỡ bờ | Khi vị ấy tác ý đến sự đoạn diệt hữu thân, đối với sự đoạn diệt hữu thân, tâm không phóng tới, không tịnh tín, không an tr... | Hiệu đính nādhimuccati/adhimuccati = ‘thắng giải’ (HTMC nhầm với vimuccati = ‘giải thoát’), pakkhandati = ‘phóng tới’ (bám nghĩa gốc pa + √khand), sakkāyanirodha = ‘sự đoạn diệt hữu thân’, pāṭikaṅkho = ‘có thể kỳ vọng’; giữ khóa cứng cetovimutti = ‘tâm giải thoát’, manasi karoti = ‘tác ý’, avijjā = ‘vô minh’; khôi phục chữ ‘tâm’ bị HTMC lược ở 3.3; dịch sát jambālī = ‘hồ nước bẩn’ và đối xứng pabheda (‘phá vỡ’ ↔ ‘vỡ bờ’); kế thừa TM 1.1 và 4.12; khôi phục ‘Thứ tám.’. |

### AN 4.179 — Kinh Niết-bàn (*Nibbānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.179:1.3` | *“ko nu kho, āvuso sāriputta, hetu ko paccayo, yena m’idhekacce sattā diṭṭheva dhamme na pari...* | Do nhân dì ... chúng sinh ... dự phần vào thối đọa ... (bỏ chào hỏi 1.1–1.2 và lược ‘một số’ ở 3.3) | “Này Hiền giả Xá-lợi-phất, do nhân gì, do duyên gì mà ở đây một số chúng sinh không chứng nhập Niết-bàn ngay trong hiện tại?” | Sửa lỗi đánh máy HTMC ‘nhân dì’ → ‘nhân gì’, phương ngữ ‘chúng sinh’ → ‘chúng sinh’; chuẩn hóa Xá-lợi-phất và Ānanda; khôi phục đầy đủ lời chào hỏi (1.1–1.2), ‘một số’ (ekacce) ở cả 1.3, 2.2, 3.1, 3.3; dịch hānabhāgiyā chính xác hơn là ‘dự phần vào suy giảm’; đặt ngoặc đơn cong cho 4 nhận thức có ‘ti’ trong 2.1 và 3.2; khôi phục ‘Thứ chín.’. |

### AN 4.180 — Kinh Đại Giáo Pháp (*Mahāpadesasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.180:0.2` | *18. Sañcetaniyavagga* | XVIII. Phẩm Tư Tâm Sở / 4.180. Căn Cứ Địa / XIX. Phẩm Chiến Sĩ / 4.181. Người Chiến Sĩ / 4.182. An Toàn / 4.183. Điều Được Nghe | 18. Phẩm Tư Tâm Sở | Chuẩn hóa tên phẩm theo chỉ thị lô và tên kinh theo config.py; sửa lỗi tiêu đề phẩm 19 của bản HTMC (ghi nhầm 'Phẩm Chiến Sĩ' thay vì Brāhmaṇavagga 'Phẩm Bà-la-môn'); tẩy ký tự cổ U+00D0 'Đ' thành 'Đ'. |
| `an4.180:1.1` | *Ekaṁ samayaṁ bhagavā bhoganagare viharati ānandacetiye.* | trú ở Bhoganagara, tại điện Ananda. | Một thời, Thế Tôn trú tại Bhoganagara, tại điện thờ Ānanda. | Bảo toàn dấu phụ Pāli chuẩn cho Ānanda (Ānandacetiya) và đồng bộ câu chữ với dn16:4.7.1. |
| `an4.180:1.6` | *“cattārome, bhikkhave, mahāpadese desessāmi,* | bốn đại căn cứ địa / đại căn cứ địa thứ nhất..thứ tư | “Này các Tỷ-kheo, Ta sẽ thuyết giảng bốn Đại giáo pháp này, | Kế thừa thuật ngữ khóa cứng trong tm_matches.json (đồng bộ với dn16_b06); tiêu đề kinh :0.3 vẫn giữ 'Kinh Đại Thẩm Định' theo config.py. |
| `an4.180:1.8` | *“Evaṁ, bhante”ti kho te bhikkhū bhagavato paccassosuṁ.* | *(không trích riêng)* | “Thưa vâng, bạch Thế Tôn,” các Tỷ-kheo ấy vâng đáp Thế Tôn. | Đổi các vị Tỷ-kheo ấy → các Tỷ-kheo ấy để đồng bộ nguyên văn với an4.180:1.4 (F12 ACCEPTED). |
| `an4.180:2.3` | *‘sammukhā metaṁ, āvuso, bhagavato sutaṁ sammukhā paṭiggahitaṁ—* | “Này Hiền giả, đối diện với Thế Tôn, tôi nghe như vậy, đối diện với Thế Tôn, tôi lãnh thọ như vậy: “Đây là Pháp, đây là Luật, đây là lời dạy của bậc Đạo sư”. | ‘Này chư Hiền, chính tôi đã đích thân nghe từ Thế Tôn, đích thân lãnh thọ điều này: | Khóa xưng hô 'này chư Hiền' (āvuso) theo Hiến pháp v1.1.0; sửa lỗi lồng ngoặc kép thẳng/lỗi thiếu dấu đóng của HTMC; đồng bộ với dn16:4.8.2–4.8.3. |
| `an4.180:2.6` | *Anabhinanditvā appaṭikkositvā tāni padabyañjanāni sādhukaṁ uggahetvā sutte otāretabbāni, vin...* | mỗi mỗi chữ, mỗi mỗi câu cần phải học hỏi kỹ lưỡng và đem so sánh với kinh, đem đối chiếu với Luật. Nếu chúng không phù hợp với kinh, không tương ứng với Luật... | Không tán đồng, không bác bỏ, sau khi khéo ghi nhớ các câu chữ ấy, cần đem đối chiếu với Kinh và kiểm chứng trong Luật. | Khôi phục cụm phân từ hiện tại bị động 'sutte otāriyamānāni vinaye sandassiyamānāni' bị HTMC lược ở TTC 2–3, 8–9 và đồng bộ sát dn16:4.8.5–4.8.6. |
| `an4.180:2.9` | *imassa ca bhikkhuno duggahitan’ti.* | và các Tỷ-kheo ấy đã thọ giáo sai lầm / tốt đẹp. | và vị Tỷ-kheo này đã lãnh thọ sai lầm.’ | Sửa lỗi sai số ít/nhiều trong bản HTMC (Pāli: 'imassa ca bhikkhuno' = số ít 'vị Tỷ-kheo này', không phải 'các Tỷ-kheo ấy'); đồng thời kế thừa TM. |
| `an4.180:4.9` | *tassa ca saṅghassa duggahitan’ti.* | và Tỷ-kheo ấy đã thọ giáo sai lầm / và các Tỷ-kheo ấy đã thọ giáo chơn chánh. | và Tăng đoàn ấy đã lãnh thọ sai lầm.’ | Sửa lỗi dịch sai chủ thể nghiêm trọng của bản HTMC (Pāli: 'tassa ca saṅghassa' là 'Tăng đoàn ấy', không phải Tỷ-kheo); kế thừa TM. |
| `an4.180:6.9` | *tesañca therānaṁ duggahitan’ti.* | và các Tỷ-kheo ấy đã thọ giáo sai lầm / chơn chánh. | và các vị Trưởng lão ấy đã lãnh thọ sai lầm.’ | Sửa lỗi dịch lỏng chủ thể trong HTMC (Pāli: 'tesañca therānaṁ' = 'các vị Trưởng lão ấy'); đồng bộ TM. |
| `an4.180:8.9` | *tassa ca therassa duggahitan’ti.* | và các Tỷ-kheo ấy đã thọ giáo sai lầm / và các Trưởng lão ấy đã thọ giáo chơn chánh. | và vị Trưởng lão ấy đã lãnh thọ sai lầm.’ | Sửa lỗi sai chủ thể và số ít/nhiều trong HTMC (Pāli: 'tassa ca therassa' = số ít 'vị Trưởng lão ấy'); đồng bộ TM cho cả an4.180:8.9 và an4.180:9.9. |
| `an4.180:9.12` | *Dasamaṁ.* | (EN Sujato bỏ trống và HTMC không in kệ tóm tắt) | Thứ mười. | Khôi phục trọn vẹn dòng kết kinh, kết phẩm và kệ Uddāna 4 dòng điểm đúng 10 kinh (4.171–4.180) theo nguyên bản Pāli Mahāsaṅgīti và config.py. |

### AN 4.181 — Kinh Người Chiến Sĩ (*Yodhājīvasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.181:1.1` | *“Catūhi, bhikkhave, aṅgehi samannāgato yodhājīvo rājāraho hoti rājabhoggo, rañño aṅganteva s...* | xứng đáng để cho vua sử dụng, thuộc sở hữu của vua, là biểu tượng của vua. | “Này các Tỷ-kheo, thành tựu bốn chi phần này, người chiến sĩ xứng đáng với nhà vua, xứng đáng được nhà vua trọng dụng, đượ... | Hiệu đính 'aṅga' (chi phần/bộ phận) thay cho 'biểu tượng' trong bản HTMC và dịch sát 'rājāraho, rājabhoggo'. |
| `an4.181:1.3` | *Idha, bhikkhave, yodhājīvo ṭhānakusalo ca hoti, dūrepātī ca, akkhaṇavedhī ca, mahato ca kāya...* | thiện xảo về xạ trình, là người bắn xa, bắn như chớp nhoáng, và đâm thủng được vật lớn. | Ở đây, này các Tỷ-kheo, người chiến sĩ thiện xảo về thế đứng, là người bắn xa, bắn trúng đích và phá vỡ được khối lớn. | Sửa 'ṭhānakusalo' ('thiện xảo về thế đứng', sát nghĩa 'ṭhāna' làm ẩn dụ cho nền tảng giới hạnh); đồng bộ 'bắn trúng đích' (akkhaṇavedhī) và 'phá vỡ được khối lớn' (mahato kāyassa padāletā) theo tm_matches.json. |
| `an4.181:1.5` | *Evamevaṁ kho, bhikkhave, catūhi dhammehi samannāgato bhikkhu āhuneyyo hoti pāhuneyyo dakkhiṇ...* | *(không trích riêng)* | Cũng vậy, này các Tỷ-kheo, thành tựu bốn pháp này, vị Tỷ-kheo xứng đáng được cúng dường, xứng đáng được đón tiếp tôn quý, ... | Đổi xứng đáng được tôn kính, xứng đáng được bố thí, xứng đáng được chắp tay lễ bái → xứng đáng được đón tiếp tôn quý, xứng đáng thọ nhận cúng phẩm, xứng đáng được chắp tay kính lễ (sửa nghĩa pāhuneyyo/dakkhiṇeyyo/añjalikaraṇīyo, khớp an4.34:4.1 và iti90:4.1) (F02 MODIFIED). |
| `an4.181:5.2` | *Idha, bhikkhave, bhikkhu mahantaṁ avijjākkhandhaṁ padāletā.* | đâm thủng vô minh uẩn to lớn. | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo phá vỡ khối vô minh to lớn. | Ở đây 'khandha' mang nghĩa 'khối/đống' (tương ứng 'mahā kāya'), không phải uẩn trong Ngũ uẩn; dùng 'khối vô minh to lớn' rõ nghĩa và đồng bộ với 'phá vỡ được khối lớn' trong TM. |

### AN 4.182 — Kinh Người Bảo Đảm (*Pāṭibhogasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.182:1.1` | *“Catunnaṁ, bhikkhave, dhammānaṁ natthi koci pāṭibhogo—* | không một Sa-môn... có được sự an toàn đối với bốn pháp. | “Này các Tỷ-kheo, đối với bốn pháp này, không có ai làm người bảo đảm: | Hiệu đính lỗi dịch nghĩa 'pāṭibhoga' (người bảo đảm, bảo lãnh, surety/guarantor) thành 'sự an toàn' trong bản HTMC; đồng bộ tiêu đề 'Kinh Người Bảo Đảm'. |
| `an4.182:1.2` | *samaṇo vā brāhmaṇo vā devo vā māro vā brahmā vā koci vā lokasmiṁ.* | Sa-môn, Bà-la-môn, Thiên, Nhân, Màra, Phạm thiên hay một ai ở đời | dù là Sa-môn, Bà-la-môn, vị trời, Ma vương, Phạm thiên hay bất kỳ ai ở đời. | Loại bỏ từ 'Nhân' bị bản HTMC tự thêm ngoài nguyên bản Pāli (không có 'manusso'); sửa 'Màra' thành 'Ma vương' theo Hiến pháp v1.1.0; áp dụng đồng nhất cho toàn bộ các đoạn lặp 1.2, 2.3, 2.5, 2.7, 2.9, 3.2. |
| `an4.182:2.8` | *‘yāni kho pana tāni pubbe attanā katāni pāpakāni kammāni saṅkilesikāni ponobhavikāni sadarān...* | Khổ quả của những ác nghiệp ấy (những nghiệp) tạp nhiễm, đưa đến tái sinh, đem lại phiền muộn, đem lại khổ quả dị thục sinh, già, chết trong tương lai, kết quả của những nghiệp ấy mong rằng không có hiện hữu. | ‘Những ác nghiệp nào do chính mình đã tạo tác từ thuở trước, đầy cấu uế, đưa đến tái sinh, gây phiền lụy, có quả báo khổ đ... | Khôi phục cụm 'pubbe attanā katāni' (do chính mình đã tạo tác từ thuở trước) bị HTMC lược mất; chuyển phương ngữ dạng cũ của 'sinh'/'bản tánh' sang chính tả toàn dân 'sinh'/'bản tính'; lược bỏ chú thích ngoặc đơn do dịch giả cũ chèn. |

### AN 4.183 — Kinh Điều Được Nghe (*Sutasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.183:1.1` | *Ekaṁ samayaṁ bhagavā rājagahe viharati veḷuvane kalandakanivāpe.* | ở Ràjagaha (Vương Xá) tại Veluvana (Trúc Lâm)... Bà-la-môn Vassakàra, vị đại thần nước Magadha | Một thời, Thế Tôn trú tại thành Vương Xá, trong Trúc Lâm, tại chỗ nuôi dưỡng loài sóc. | Kế thừa tm_matches.json và quy tắc 'Đúng và Quen thuộc' (Hiến pháp v1.1.0); sửa chính tả Pāli 'Vassakàra' thành 'Vassakāra' đủ dấu phụ. |
| `an4.183:2.6` | *yo koci mutaṁ bhāsati—* | điều mình thấy / nghe / cảm giác / thức tri | người nào nói điều được cảm nhận: | Đồng bộ 100% với bản dịch đã khóa tại an4.23:2.1 và an4.24:2.1 (lô an4_b05) và tiêu đề an4.183:0.3 'Kinh Điều Được Nghe'. |
| `an4.183:4.2` | *Yañca khvassa, brāhmaṇa, diṭṭhaṁ abhāsato kusalā dhammā parihāyanti, akusalā dhammā abhivaḍḍ...* | phàm nói lên điều thấy gì, các pháp bất thiện tổn giảm, các pháp thiện tăng trưởng, Ta nói rằng điều thấy như vậy nên nói ra. (EN Sujato cũng diễn ý theo thể khẳng định) | Còn này Bà-la-môn, đối với điều được thấy nào, khi không nói ra mà các pháp thiện suy giảm, các pháp bất thiện tăng trưởng... | Hiệu đính sát nguyên bản Pāli Mahāsaṅgīti: động từ ở vế 4.2, 5.2, 6.2, 7.2 là phủ định 'abhāsato' (khi không nói) với trật tự mệnh đề 'kusalā dhammā parihāyanti, akusalā dhammā abhivaḍḍhanti', tránh làm sai lệch mệnh đề điều kiện của Đức Phật; đồng thời mở rộng đầy đủ các đoạn 5.1–7.2 bị HTMC lược bằng dấu '…'. |
| `an4.183:8.1` | *Atha kho vassakāro brāhmaṇo magadhamahāmatto bhagavato bhāsitaṁ abhinanditvā anumoditvā uṭṭh...* | hoan hỷ, tín thọ lời Thế Tôn nói | Rồi đại thần Bà-la-môn nước Ma-kiệt-đà là Vassakāra hoan hỷ, tùy hỷ lời dạy của Thế Tôn, từ chỗ ngồi đứng dậy rồi ra đi. | Đổi lời thuyết giảng của Thế Tôn → lời dạy của Thế Tôn khớp dn16:1.5.11 (F11 MODIFIED). |

### AN 4.184 — Kinh Không Sợ Hãi (*Abhayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.184:0.2` | *19. Brāhmaṇavagga* | XIX. Phẩm Chiến Sĩ | 19. Phẩm Bà-la-môn | Khớp nguyên bản Pāli Mahāsaṅgīti (Brāhmaṇavagga); phần đầu đề tham khảo trên web của bản HT. Thích Minh Châu ghi nhầm tên phẩm là Chiến Sĩ (Yodhājīva). |
| `an4.184:1.1` | *Atha kho jāṇussoṇi brāhmaṇo yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavatā saddhiṁ samm...* | Bà-la-môn Jànussoni ... nói lên với Thế Tôn những lời chào đón hỏi thăm … | Bấy giờ, Bà-la-môn Jāṇussoṇi đi đến chỗ Thế Tôn; khi đến nơi, ông chào hỏi thân hữu với Thế Tôn. | Kế thừa TM chuẩn; chuẩn hóa dấu phụ Pāli quốc tế cho nhân danh Jāṇussoṇi (sửa lỗi dấu sai Jànussoni) và dịch đủ mệnh đề sammodanīyaṁ kathaṁ sāraṇīyaṁ vītisāretvā bị lược ở bản cũ (tại an4.184:1.1–1.2). |
| `an4.184:2.2` | *‘natthi yo maraṇadhammo samāno na bhāyati, na santāsaṁ āpajjati maraṇassā’”ti.* | “Không có một ai bản tánh bị chết mà không sợ hãi, không rơi vào run sợ, khi nghĩ đến chết”. | ‘Không có ai có bản tính phải chết mà lại không sợ hãi, không rơi vào run sợ trước cái chết.’” | Chuẩn hóa chính tả toàn dân 'bản tính' (thay 'bản tánh') và dịch sát sở hữu cách maraṇassa ('trước cái chết'), không tự thêm 'khi nghĩ đến' như bản cũ. |
| `an4.184:3.5` | *‘piyā vata maṁ kāmā jahissanti, piye cāhaṁ kāme jahissāmī’ti.* | “Thật sự các dục khả ái sẽ bỏ ta”, hay “Ta sẽ từ bỏ các dục khả ái”. | ‘Than ôi, các dục khả ái sẽ bỏ ta, và ta sẽ bỏ các dục khả ái.’ | Hiệu đính liên từ 'ca' (và) bị dịch nhầm thành 'hay' ở cả bốn đoạn song song (an4.184:3.5, 4.4, 7.5, 8.4), đồng thời dịch nhất quán một trích dẫn liên tục. |
| `an4.184:3.6` | *So socati kilamati paridevati, urattāḷiṁ kandati, sammohaṁ āpajjati.* | Người ấy sầu muộn, than vãn, khóc lóc, đập ngực, rơi vào bất tỉnh. | Người ấy sầu muộn, mỏi mệt, than van, đập ngực gào khóc, rơi vào mê loạn. | Khôi phục động từ kilamati (mỏi mệt, kiệt sức) bị lược ở bản HT. Minh Châu và dịch chính xác sammoha (mê loạn, bối rối) trong cả phần thuận và nghịch (an4.184:3.6, 4.5, 5.7, 6.5, 7.6, 8.5, 9.7, 10.5). |
| `an4.184:4.1` | *Puna caparaṁ, brāhmaṇa, idhekacco kāye avītarāgo hoti avigatacchando avigatapemo avigatapipā...* | không ly tham đối với thân … | Lại nữa, này Bà-la-môn, ở đây có người đối với thân chưa ly tham, chưa lìa ham muốn, chưa lìa luyến ái, chưa lìa cơn khát,... | Khôi phục đầy đủ 6 tính từ bị lược bằng dấu … trong bản cũ, tương tự tại an4.184:7.2 và an4.184:8.1; dùng thuật ngữ khóa cứng 'khát ái' cho taṇhā. |
| `an4.184:7.4` | *Tassa aññatarena gāḷhena rogātaṅkena phuṭṭhassa na evaṁ hoti:* | suy nghĩ như sau: | Khi bị một chứng bệnh trầm trọng chạm đến, người ấy không nghĩ như sau: | Hiệu đính lỗi nghiêm trọng rớt từ phủ định 'na' trong bản HT. Minh Châu tại cả an4.184:7.4 và an4.184:8.3. |
| `an4.184:8.1` | *Puna caparaṁ, brāhmaṇa, idhekacco kāye vītarāgo hoti vigatacchando vigatapemo vigatapipāso v...* | có người không ly tham đối với thân, ly ham muốn, ly luyến ái … | Lại nữa, này Bà-la-môn, ở đây có người đối với thân đã ly tham, đã lìa ham muốn, đã lìa luyến ái, đã lìa cơn khát, đã lìa ... | Hiệu đính lỗi nghiêm trọng thêm nhầm từ 'không' trước 'ly tham đối với thân' trong bản HT. Minh Châu (nguyên bản Pāli là vītarāgo). |
| `an4.184:9.5` | *kataṁ kalyāṇaṁ, kataṁ kusalaṁ, kataṁ bhīruttāṇaṁ.* | *(không trích riêng)* | ta đã làm điều tốt đẹp, làm điều thiện, làm chỗ nương náu cho người sợ hãi. | Lược 2 chữ 'đã' lặp thừa: 'ta đã làm điều tốt đẹp, làm điều thiện, làm chỗ nương náu cho người sợ hãi.' đồng bộ nhịp với 5.4, 5.5, 9.4 (F13 ACCEPTED). |
| `an4.184:11.1` | *“Abhikkantaṁ, bho gotama, abhikkantaṁ, bho gotama …pe… upāsakaṁ maṁ bhavaṁ gotamo dhāretu aj...* | Mong Tôn giả Gotama chấp nhận con làm đệ tử cư sĩ, từ nay cho đến mạng chung, con trọn đời quy ngưỡng. | “Thật tuyệt vời, thưa Tôn giả Gotama! Thật tuyệt vời, thưa Tôn giả Gotama! … Từ hôm nay cho đến trọn đời, xin Tôn giả Gota... | Đổi 'người cư sĩ' → 'người cận sự nam' thể hiện đúng giống đực upāsakaṁ (khớp 8 tiền lệ an2–an3); giữ '…' cho …pe… và giữ 'tôi' (F14 MODIFIED). |

### AN 4.185 — Kinh Sự Thật Của Bà-la-môn (*Brāhmaṇasaccasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.185:1.2` | *Tena kho pana samayena sambahulā abhiññātā abhiññātā paribbājakā sippinikātīre paribbājakārā...* | bờ sông Sappini ... Sakuludàyi | Lúc bấy giờ, nhiều vị du sĩ rất nổi tiếng trú tại khu vườn du sĩ bên bờ sông Sippinikā, như là Annabhāra, Varadhara, du sĩ... | Lược chú ngoặc thừa '(Sippinikātīra)' và đổi 'nhiều vị du sĩ rất nổi tiếng khác' → 'các vị du sĩ rất nổi tiếng khác' sát 'aññe ca' (F11 ACCEPTED). |
| `an4.185:2.2` | *“itipi brāhmaṇasaccāni, itipi brāhmaṇasaccānī”ti.* | “Đây là những sự thật Bà-la-môn, đây là những sự thật Bà-la-môn”. | “Sự thật của các Bà-la-môn là thế này, sự thật của các Bà-la-môn là thế kia.” | Dịch đúng sắc thái đối chiếu của 'itipi ... itipi' (là thế này ... là thế kia) tại cả an4.185:2.2 và an4.185:3.3; bỏ lỗi ký tự 'Đ' (Eth). |
| `an4.185:4.4` | *‘sabbe pāṇā avajjhā’ti.* | *(không trích riêng)* | ‘Tất cả các loài hữu tình đều không nên bị giết hại.’ | Đổi 'đều không được giết hại.' → 'đều không nên bị giết hại.' khử mơ hồ chủ động/bị động cho avajjhā (F15 MODIFIED). |
| `an4.185:4.6` | *So tena na samaṇoti maññati, na brāhmaṇoti maññati, na seyyohamasmīti maññati, na sadisohama...* | vị ấy không nghĩ đến “Sa-môn”, không nghĩ đến “Bà-la-môn”, không nghĩ đến: “Ta hơn (các người khác)”... | Do điều ấy, vị ấy không khởi niệm ‘Ta là Sa-môn’, không khởi niệm ‘Ta là Bà-la-môn’, không khởi niệm ‘Ta hơn’, không khởi ... | Dịch sát cấu trúc ngã mạn '...ti maññati' (không tự nghĩ Ta là Sa-môn / Bà-la-môn / hơn / bằng / thua kém) và lược bỏ phần chú giải thêm '(các người khác)' ở bản cũ (tại an4.185:4.6, 5.4, 7.4). |
| `an4.185:6.2` | *‘sabbe bhavā aniccā …pe… tadabhiññāya bhavānaṁyeva nibbidāya virāgāya nirodhāya paṭipanno hoti.* | “Tất cả hữu là vô thường, khổ, chịu sự biến hoại”. … | ‘Tất cả các hữu đều là vô thường…’ … Nhờ thắng tri chính điều chân thật trong đó, vị ấy chỉ thực hành hướng đến sự nhàm ch... | Chèn ngăn lược '…' + viết hoa 'Nhờ' và khôi phục quy chiếu 'tadabhiññāya' → 'Nhờ thắng tri chính điều chân thật trong đó,' khớp 4.7, 5.5, 7.5 (F02 ACCEPTED). |
| `an4.185:7.2` | *‘nāhaṁ kvacani kassaci kiñcanatasmiṁ na ca mama kvacani katthaci kiñcanatatthī’ti.* | “Ta không là bất cứ ai, bất cứ thuộc ai, bất cứ là gì. Trong ấy, không có cái gì được gọi là của ta, bất cứ ở đâu, bất cứ là gì”. | ‘Ta không là gì của bất kỳ ai ở bất cứ đâu; và cũng không có gì là của ta ở bất cứ nơi nào, đối với bất cứ điều gì.’ | Sửa 'nāhaṁ kvacani kassaci kiñcanatasmiṁ' bỏ 'hay là' thừa → '‘Ta không là gì của bất kỳ ai ở bất cứ đâu; và cũng không có gì là của ta ở bất cứ nơi nào, đối với bất cứ điều gì.’' (F05 ACCEPTED). |

### AN 4.186 — Kinh Hướng Đặt Vấn Đề (*Ummaggasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.186:0.3` | *Ummaggasutta* | 4.186. Con Đường Sai Lạc | Kinh Hướng Đặt Vấn Đề | HIGH: Đổi tựa Ummaggasutta từ 'Kinh Đường Hầm' → 'Kinh Hướng Đặt Vấn Đề' khớp thân kinh 2.2, 4.2, 6.2, 8.2. CẦN ĐỒNG BỘ config.py (F01 ACCEPTED). |
| `an4.186:1.2` | *“kena nu kho, bhante, loko nīyati, kena loko parikassati, kassa ca uppannassa vasaṁ gacchatī...* | thế giới do cái gì hướng dẫn, thế giới do cái gì được diễn tiến, đi đến sự thuần phục của cái gì được khởi lên? | “Bạch Thế Tôn, thế giới bị cái gì dẫn dắt, thế giới bị cái gì lôi kéo đi, và rơi vào quyền chi phối của cái gì đã sinh khởi?” | Dịch sát parikassati (lôi kéo đi, NCPED: drags about) và vasaṁ gacchati (rơi vào quyền chi phối). Ghi chú phân biệt: bản kinh an4.186:2.6 trả lời bằng 'citta' (tâm), không phải 'taṇhā' (khát ái) như ở SN 1.63. |
| `an4.186:2.2` | *Bhaddako kho te, bhikkhu, ummaggo, bhaddakaṁ paṭibhānaṁ, kalyāṇī paripucchā.* | Hiền thiện là con đường Thầy đặt vấn đề, hiền thiện là sự biện tài, hiền thiện là câu hỏi! | Này Tỷ-kheo, hướng đặt vấn đề của ông thật tốt đẹp, biện tài của ông thật tốt đẹp, câu hỏi của ông thật khéo léo. | Thống nhất nghĩa tích cực của 'ummagga' là 'hướng đặt vấn đề' trong cả bốn lượt khen (an4.186:2.2, 4.2, 6.2, 8.2), khớp văn cảnh tán thán và NCPED. |
| `an4.186:4.8` | *suttaṁ, geyyaṁ, veyyākaraṇaṁ, gāthā, udānaṁ, itivuttakaṁ, jātakaṁ, abbhutadhammaṁ, vedallaṁ.* | Bổn sinh | Kinh, Ứng tụng, Ký thuyết, Kệ tụng, Cảm hứng ngữ, Như thị thuyết, Bổn sinh, Vị tằng hữu, Phương quảng. | Chuẩn hóa chính tả toàn dân 'sinh' (thay dạng cũ của 'sinh'); giữ 'Cảm hứng ngữ' cho udānaṁ theo từ điển khóa cứng. |
| `an4.186:6.7` | *“Idha, bhikkhu, bhikkhuno ‘idaṁ dukkhan’ti sutaṁ hoti, paññāya cassa atthaṁ ativijjha passati;* | Ở đây, này các Tỷ-kheo, Tỷ-kheo được nghe: “Đây là khổ”, thể nhập và thấy ý ấy nghĩa với trí tuệ. | “Ở đây, này Tỷ-kheo, vị Tỷ-kheo đã nghe: ‘Đây là khổ’, và nhờ trí tuệ, vị ấy xuyên thấu mà thấy được ý nghĩa của nó; | Hiệu đính số ít 'bhikkhu' ('này Tỷ-kheo', bản cũ ghi nhầm số nhiều 'này các Tỷ-kheo' tại an4.186:6.7 và 6.11), sửa lỗi đánh máy 'thấy ý ấy nghĩa' và dịch sát 'ativijjha' (xuyên thấu). |
| `an4.186:8.7` | *“Idha, bhikkhu, paṇḍito mahāpañño nevattabyābādhāya ceteti na parabyābādhāya ceteti na ubhay...* | không có nghĩ tự làm hại mình, không có nghĩ tự làm hại người, không có nghĩ tự mình làm hại cả hai, có suy nghĩ điều gì thời suy nghĩ lợi mình, lợi người, lợi cả hai, lợi toàn thể thế giới. | “Ở đây, này Tỷ-kheo, bậc hiền trí có đại tuệ không chủ tâm làm hại mình, không chủ tâm làm hại người, không chủ tâm làm hạ... | Phân biệt rạch ròi 'ceteti' (chủ tâm, tránh nhầm lẫn thuật ngữ khóa cứng 'tác ý' của manasikāra) và 'cinteti' (suy nghĩ); bỏ chữ 'tự mình' bị chép lặp ở 'làm hại cả hai' và thể hiện rõ tiểu từ nhấn mạnh '-eva' ('chỉ'). |

### AN 4.187 — Kinh Vassakāra (*Vassakārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.187:0.2` | *19. Brāhmaṇavagga* | XIX. Phẩm Chiến Sĩ | 19. Phẩm Bà-la-môn | Khớp nguyên bản Pāli Mahāsaṅgīti (Brāhmaṇavagga) trong cả bốn kinh an4.187–4.190; phần đầu đề tham khảo trên web của bản HT. Thích Minh Châu ghi nhầm tên phẩm là Chiến Sĩ. |
| `an4.187:2.2` | *‘asappuriso ayaṁ bhavan’”ti?* | bậc không phải chân nhân / bậc chân nhân | ‘Vị này là người bất chân nhân’ chăng?” | Chốt cặp thuật ngữ đối xứng 'người bất chân nhân' (asappurisa) và 'bậc chân nhân' (sappurisa) xuyên suốt an4.187:2.1–8.10 thay cho biến thể chung 'bất thiện nhân'/'thiện nhân' trong tm_matches.json, đồng thời gọn rõ hơn cách lặp 'bậc không phải chân nhân' của bản cũ. |
| `an4.187:4.1` | *Ekamidaṁ, bho gotama, samayaṁ todeyyassa brāhmaṇassa parisati parūpārambhaṁ vattenti:* | hội chúng của Bà-la-môn Todeyya đang nói lên những lời nhiếc mắng người khác như sau: | Một thời, thưa Tôn giả Gotama, trong hội chúng của Bà-la-môn Todeyya, người ta buông lời chỉ trích người khác rằng: | Thống nhất dịch 'parūpārambhaṁ vatteti' là 'buông lời chỉ trích người khác' trong cả an4.187:4.1 và an4.188:2.2–2.5 (sát nghĩa upārambha = chê trách, vạch lỗi, nhẹ hơn 'nhiếc mắng'). |
| `an4.187:4.2` | *‘bālo ayaṁ rājā eḷeyyo samaṇe rāmaputte abhippasanno, samaṇe ca pana rāmaputte evarūpaṁ para...* | vua Eleyya, đã quá hoan hỷ với Sa-môn Ràmaputta, đã làm những cử chỉ hết sức hạ liệt ... đối xử thân thiện | ‘Vua Eḷeyya này thật ngu si khi hết lòng tin kính Sa-môn Rāmaputta, lại còn bày tỏ đối với Sa-môn Rāmaputta sự tôn kính kh... | Hiệu đính lỗi nghĩa nghiêm trọng của bản cũ khi dịch 'paramanipaccakāraṁ' thành 'cử chỉ hết sức hạ liệt' (nhầm khiêm cung/cúi mình tôn kính với thấp hèn); dịch đúng 'abhippasanna' (hết lòng tin kính), 'sāmīcikamma' (phép lễ độ cung kính) và giữ dấu phụ Pāli chuẩn cho Eḷeyya, Rāmaputta (áp dụng đồng nhất ở an4.187:4.4, 5.1, 7.1–7.2). |
| `an4.187:4.3` | *Imepi rañño eḷeyyassa parihārakā bālā—* | những tập đoàn này của vua Eleyya | Những cận thần này của vua Eḷeyya cũng ngu si: | Hiệu đính 'parihārakā' (người hộ vệ, cận thần nhà vua; NCPED: protecting, guarding) thay cho cách dịch lệch 'tập đoàn' của bản cũ (áp dụng đồng nhất tại an4.187:6.2, 6.4, 7.1), và chuẩn hóa dấu phụ cho Nāvindakī tại an4.187:4.4, 6.3, 6.5. |
| `an4.187:4.5` | *Tyāssudaṁ todeyyo brāhmaṇo iminā nayena neti.* | —Này Bà-la-môn, Ông có thấy như thế nào Bà-la-môn Todeyya dẫn dắt chúng bằng cách dắt dẫn này: | Thế rồi Bà-la-môn Todeyya dùng lối lập luận này để dẫn dắt họ: | Hiệu đính lỗi phân vai nghiêm trọng trong bản cũ: câu này vẫn là lời tường thuật tiếp theo của Vassakāra kể về cách Bà-la-môn Todeyya lập luận với hội chúng, không phải câu hỏi chen ngang của Thế Tôn. |
| `an4.187:4.7` | *paṇḍito rājā eḷeyyo karaṇīyādhikaraṇīyesu vacanīyādhivacanīyesu alamatthadasatarehi alamatth...* | Giữa những người có minh kiến giải quyết những vấn đề tranh chấp, giữa những người có minh kiến giải quyết những vấn đề cần được giải thích, có phải vua Eleyya được xem là vị có minh kiến thù thắng? | có phải vua Eḷeyya là người hiền trí, về những việc cần làm và những việc trọng yếu hơn cần giải quyết, về những lời nên n... | Dịch sát cấu trúc so sánh bậc hơn 'alamatthadasatarehi alamatthadasataro' (NCPED: more competent to see what is beneficial) và phân biệt rõ cặp 'karaṇīya/adhikaraṇīya' với 'vacanīya/adhivacanīya' ở cả an4.187:4.7–4.8, 5.1, 6.3, 6.5, 7.1. |
| `an4.187:4.8` | *‘Evaṁ, bho, paṇḍito rājā eḷeyyo karaṇīyādhikaraṇīyesu vacanīyādhivacanīyesu alamatthadasatar...* | —Thưa vâng, Tôn giả! ... Vì rằng ... | ‘Thưa vâng, thưa ngài, vua Eḷeyya là người hiền trí, về những việc cần làm và những việc trọng yếu hơn cần giải quyết, về ... | Tách rõ lượt lời bằng dấu ngoặc đơn ‘…’ giữa lời đáp của hội chúng (an4.187:4.8, 6.5) và lời kết luận của Todeyya (an4.187:5.1, 7.1) thay vì gộp chung thiếu dấu chuyển lượt như dấu câu Bilara gốc; đồng thời thống nhất xưng hô trong bối cảnh Bà-la-môn ('thưa ngài', 'thưa chư vị'). |
| `an4.187:8.12` | *Bahukiccā mayaṁ bahukaraṇīyā”ti.* | chúng tôi có nhiều công việc, có nhiều phận sự phải làm. | Chúng tôi còn nhiều công vụ, nhiều việc phải làm.” | Hiệu đính đại từ 'Chúng con' trong tm_matches.json thành 'Chúng tôi' để thống nhất với 'chúng tôi' ở câu sát trước (an4.187:8.11) và đúng tư cách đại thần Bà-la-môn ngoại đạo xưng hô 'bho gotama'. |

### AN 4.188 — Kinh Upaka (*Upakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.188:1.2` | *Atha kho upako maṇḍikāputto yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavantaṁ abhivādetv...* | Upaka Mandikàputta | Bấy giờ, Upaka Maṇḍikāputta đi đến chỗ Thế Tôn; khi đến nơi, ông đảnh lễ Thế Tôn rồi ngồi xuống một bên. Ngồi xuống một bê... | Chuẩn hóa dấu phụ Pāli retroflex 'ṇḍ' và nguyên âm dài 'ā' cho Upaka Maṇḍikāputta (sửa lỗi thiếu dấu trong bản cũ tại an4.188:1.2, 5.1, 5.2); đồng thời chuẩn hóa Ajātasattu Vedehiputta và núi Linh Thứu (Gijjhakūṭa). |
| `an4.188:2.2` | *‘yo koci parūpārambhaṁ vatteti, parūpārambhaṁ vattento sabbo so na upapādeti.* | không thể bênh vực lập trường của mình, do không thể bênh vực lập trường của mình, người ấy đáng bị quở trách, đáng bị phạm tội | ‘Bất cứ ai buông lời chỉ trích người khác, khi buông lời chỉ trích người khác, người ấy đều không đưa ra lý lẽ xác đáng. | Dịch sát động từ 'upapādeti' (chứng minh/nêu lý lẽ xác đáng) và 'upavajja' (đáng khiển trách/chê lỗi, không nặng nghĩa hình sự như 'phạm tội') đồng nhất tại an4.188:2.2–2.5. |
| `an4.188:2.6` | *“Seyyathāpi, bhante, ummujjamānakaṁyeva mahatā pāsena bandheyya;* | bắt con vật của mình săn với một bẫy sập lớn, khi con vật thò đầu ra ... cái bẫy sập lớn bằng chữ | “Bạch Thế Tôn, ví như có người dùng dây thòng lọng lớn trói chặt một kẻ ngay khi vừa trồi lên; | Giữ nguyên hình ảnh 'ummujjamānaka' (vừa trồi lên) và 'pāsa/bandhati' (bẫy/trói chặt), không tự thêm 'con vật săn' (hoặc 'cá' ở bản tiếng Anh) vốn không có trong nguyên bản Pāli. |
| `an4.188:3.2` | *Tattha aparimāṇā padā aparimāṇā byañjanā aparimāṇā tathāgatassa dhammadesanā—* | vô lượng thuyết pháp của Thế Tôn | Về điều ấy, có vô lượng từ ngữ, vô lượng cách diễn đạt, vô lượng lời thuyết pháp của Như Lai: | Khóa cứng thuật ngữ 'tathāgata' = 'Như Lai' nhất quán cả bốn lượt (an4.188:3.2, 3.5, 4.2, 4.5); sửa lỗi bản cũ dịch thành 'Thế Tôn' ở hai lượt sau (an4.188:4.2, 4.5) và bỏ ký tự 'Đ' (Eth). Cũng dịch 'pahātabbaṁ' sát nghĩa 'cần phải đoạn trừ'. |
| `an4.188:5.1` | *Atha kho upako maṇḍikāputto bhagavato bhāsitaṁ abhinanditvā anumoditvā uṭṭhāyāsanā bhagavant...* | thân hữu hướng về phía Ngài | Rồi Upaka Maṇḍikāputta hoan hỷ, tùy hỷ lời dạy của Thế Tôn, từ chỗ ngồi đứng dậy, đảnh lễ Thế Tôn, đi nhiễu bên phải quanh... | Sửa lỗi đánh máy/đọc sai trong bản cũ ('thân hữu' thay vì 'hữu nhiễu') đúng nguyên nghĩa 'padakkhiṇaṁ katvā'. |
| `an4.188:5.3` | *“yāva dhaṁsī vatāyaṁ loṇakāradārako yāva mukharo yāva pagabbo yatra hi nāma taṁ bhagavantaṁ ...* | Thật là độc hại, đứa trẻ làm muối này! Thật là lắm mồm, thật là kẻ liều mạng. Nghĩ rằng nó có thể nhiếc mắng Thế Tôn, bậc A-la-hán, Chánh Đẳng Giác. | “Thật vô lễ thay đứa con nhà làm muối này! Thật lắm mồm thay, thật xấc xược thay, khi dám nghĩ rằng có thể xúc phạm Đức Th... | Viết hoa 'đức Thế Tôn ấy' → 'Đức Thế Tôn ấy' theo v1.1.0-LOCKED (F07 ACCEPTED). |

### AN 4.189 — Kinh Pháp Cần Chứng Ngộ (*Sacchikaraṇīyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.189:3.2` | *Sattānaṁ cutūpapāto, bhikkhave, cakkhunā sacchikaraṇīyo.* | Sinh tử của chúng sinh | Này các Tỷ-kheo, sự chết và tái sinh của chúng sinh cần phải chứng ngộ bằng mắt. | Chuẩn hóa chính tả toàn dân 'sinh' (thay dạng cũ của 'sinh') và giữ đúng trật tự nghĩa gốc 'cuti' (chết/tử) + 'upapāta' (tái sinh). |

### AN 4.190 — Kinh Ngày Bố-tát (*Uposathasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.190:2.1` | *“Apalāpāyaṁ, bhikkhave, parisā nippalāpāyaṁ, bhikkhave, parisā suddhā sāre patiṭṭhitā.* | Không nói lời phù phiếm, này các Tỷ-kheo, là hội chúng này; không nói lời vô ích, này các Tỷ-kheo, là hội chúng này, thanh tịnh, an lập trên căn bản. | “Này các Tỷ-kheo, hội chúng này không có vỏ trấu; này các Tỷ-kheo, hội chúng này sạch hẳn vỏ trấu, thanh tịnh, an trú trên... | Hiệu đính lỗi hiểu nhầm từ 'palāpa' trong bản cũ: đi liền với 'suddhā sāre patiṭṭhitā' (thanh tịnh, an trú trên lõi chắc), 'apalāpā/nippalāpā' mang nghĩa ẩn dụ lúa gạo là 'không có trấu rác / sạch hết cặn bã', không phải 'lời phù phiếm'. |
| `an4.190:2.4` | *Yathārūpā parisā āhuneyyā pāhuneyyā dakkhiṇeyyā añjalikaraṇīyā anuttaraṁ puññakkhettaṁ lokas...* | đáng được tôn trọng, đáng được cung kính, đáng được cúng dường, đáng được chắp tay | Một hội chúng như thế đáng được cúng dường, đáng được tôn kính đón tiếp, đáng thọ nhận cúng phẩm, đáng được chắp tay lễ bá... | Phân biệt chuẩn bốn phẩm chất 'āhuneyyā' (đáng được cúng dường), 'pāhuneyyā' (đáng được tôn kính đón tiếp khách quý), 'dakkhiṇeyyā' (đáng được bố thí/dâng lễ phẩm), 'añjalikaraṇīyā' (đáng được chắp tay lễ bái), đồng bộ an4.181:1.5. |
| `an4.190:2.6` | *Yathārūpaṁ parisaṁ alaṁ yojanagaṇanānipi dassanāya gantuṁ api puṭosenāpi, tathārūpo ayaṁ, bh...* | nếu phải đi một do tuần để được yết kiến cũng nên đi, dầu có phải mang theo trên vai túi đựng đồ ăn | Một hội chúng như thế đáng để vượt nhiều do-tuần đi đến diện kiến, dù có phải mang theo túi lương khô; này các Tỷ-kheo, ch... | Hiệu đính lỗi số lượng nghiêm trọng trong bản cũ: 'yojanagaṇanāni' là 'nhiều do-tuần' (không phải 'một do tuần'). |
| `an4.190:6.2` | *Idha, bhikkhave, bhikkhu sabbaso rūpasaññānaṁ samatikkamā paṭighasaññānaṁ atthaṅgamā nānatta...* | sau khi không tác ý các tưởng sai biệt, nghĩ rằng: “Hư không là vô biên” | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo nhờ vượt qua hoàn toàn các sắc tưởng, nhờ chấm dứt các đối ngại tưởng, nhờ không tác ý ... | Giữ thuật ngữ khóa cứng 'tác ý' cho 'amanasikārā'; chuẩn hóa ngoặc đơn ‘…’ bên trong đoạn trích dẫn. |
| `an4.190:7.5` | *Brāhmaṇavaggo catuttho.* | (bị lược toàn bộ đoạn kết phẩm và kệ tóm tắt) | Phẩm Bà-la-môn là phẩm thứ tư. | Khôi phục đầy đủ dòng kết Phẩm 19 (phẩm thứ tư của Đại phẩm thứ tư) và 4 câu kệ Uddāna bị lược ở bản tham khảo HT. Thích Minh Châu; đối chiếu đủ 10 tên kinh của Phẩm Bà-la-môn (4.181–4.190) khớp config.py. |
| `an4.190:8.3` | *Ummaggavassakāro,* | *(không trích riêng)* | Hướng Đặt Vấn Đề, Vassakāra, | Đồng bộ liên lô theo an4_b32_final.json (an4.186:0.3): 'Đường Hầm, Vassakāra,' → 'Hướng Đặt Vấn Đề, Vassakāra,' (F15 ACCEPTED). |

### AN 4.191 — Kinh Tiếp Thu Qua Tai (*Sotānugatasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.191:0.2` | *20. Mahāvagga* | XX. Đại Phẩm | 20. Phẩm Lớn | Chuẩn hóa tên phẩm theo quy ước dự án (‘20. Phẩm Lớn’) và loại bỏ ký tự Eth (U+00D0) thay bằng ‘Đ’ (tương tự tại an4.192:0.2). |
| `an4.191:0.3` | *Sotānugatasutta* | 4.191. Nghe Với Tai | Kinh Tiếp Thu Qua Tai | Khớp tên kinh quy chuẩn trong config.py và sát nghĩa ghép sota + anugata ('Nghe Theo Tai'). |
| `an4.191:1.1` | *“Sotānugatānaṁ, bhikkhave, dhammānaṁ, vacasā paricitānaṁ, manasānupekkhitānaṁ, diṭṭhiyā supp...* | các pháp do được nghe bằng tai, do tụng đọc bằng lời, do ý quan sát, do kiến khéo thể nhập, có bốn lợi ích được chờ đợi. | “Này các Tỷ-kheo, đối với các pháp được tiếp thu qua tai, được đọc tụng thuần thục bằng lời, được suy quán bằng ý, được kh... | Làm rõ sắc thái paricitā (đọc tụng thuần thục), manasānupekkhitā (suy quán bằng ý, phân biệt với anussati 'tùy niệm' và manasikāra 'tác ý'), diṭṭhiyā suppaṭividdhā (nguyên văn là diṭṭhiyā không có tiền tố sammā-, dịch 'bằng chánh kiến' theo nghĩa chú giải thấu triệt chánh pháp và thuộc biến thể cho phép của thuật ngữ khóa cứng ditthi), và pāṭikaṅkhā ('có thể kỳ vọng' theo TM chuẩn). Áp dụng nhất quán suốt an4.191. |
| `an4.191:1.4` | *suttaṁ, geyyaṁ, veyyākaraṇaṁ, gāthaṁ, udānaṁ, itivuttakaṁ, jātakaṁ, abbhutadhammaṁ, vedallaṁ.* | như kinh: Ứng tụng … Phương quảng. | Kinh, Ứng tụng, Giải thuyết, Kệ tụng, Cảm hứng ngữ, Như thị ngữ, Bổn sinh, Vị tằng hữu pháp, Phương quảng. | Kế thừa nguyên văn tm_matches.json và khôi phục trọn vẹn 9 chi phần bị tỉnh lược trong bản cũ (áp dụng tại an4.191:1.4, 2.2, 2.17, 3.2, 3.17, 4.2, 4.19). |
| `an4.191:1.6` | *So muṭṭhassati kālaṁ kurumāno aññataraṁ devanikāyaṁ upapajjati.* | Vị ấy khi mạng chung bị thất niệm, được sinh cộng trú với một loại Thiên nhân. | Vị ấy mạng chung trong lúc thất niệm, tái sinh vào một chúng chư Thiên nào đó. | Chuẩn hóa chính tả toàn dân 'tái sinh' (bỏ phương ngữ dạng cũ của 'sinh'), giữ sắc thái muṭṭhassati ('thất niệm'; nguyên bản Mahāsaṅgīti không có từ đối lập upaṭṭhitassatī) và dịch sát devanikāya ('hội chúng chư Thiên'). Áp dụng nhất quán suốt an4.191. |
| `an4.191:1.7` | *Tassa tattha sukhino dhammapadā plavanti.* | Tại đấy, các vị sống an lạc đọc các pháp cú cho vị ấy. | Tại đó, khi đang an vui, các câu pháp nổi lên với vị ấy. | Hiệu đính lỗi ngữ pháp nghiêm trọng trong bản cũ: sukhino là sở hữu cách số ít bổ nghĩa cho tassa (chính vị ấy đang an lạc), còn chủ ngữ là dhammapadā (các pháp cú) đi với nội động từ số nhiều plavanti (tự nổi lên/hiện về trong tâm), không phải các vị Thiên khác đọc cho nghe. Sửa tương ứng ở các câu phủ định an4.191:2.5, 2.20, 3.5, 3.20, 4.5, 4.22. |
| `an4.191:2.16` | *Evamevaṁ kho, bhikkhave, bhikkhu dhammaṁ pariyāpuṇāti—* | Các pháp ấy, vị ấy được nghe bằng tai … chúng sinh ấy đi đến thù thắng. | Cũng vậy, này các Tỷ-kheo, một vị Tỷ-kheo học thuộc pháp— | Bản gốc Mahāsaṅgīti lặp lại đầy đủ, không tỉnh lược; khôi phục toàn bộ thay vì viết tắt dấu ba chấm (tương tự tại an4.191:3.16–3.25 và 4.18–4.28). |
| `an4.191:3.11` | *Seyyathāpi, bhikkhave, puriso kusalo saṅkhasaddassa.* | một người thiện xảo về tiếng tù và. | Ví như, này các Tỷ-kheo, một người thiện xảo về tiếng tù và. | Ghi nhận saṅkha theo nghĩa gốc là vỏ ốc tù và (conch horn); dùng 'tiếng tù và' tự nhiên trong tiếng Việt và dịch đủ các bước ví dụ đến kết luận (an4.191:3.11–3.15). |
| `an4.191:4.6` | *api ca kho opapātiko opapātikaṁ sāreti:* | Nhưng có thể có người được hóa sinh, nhắc nhở khiến cho nhớ lại sự hóa sinh: | nhưng có một vị hóa sinh gợi nhớ cho một vị hóa sinh khác: | Hiệu đính lỗi dịch nhầm đối cách opapātikaṁ ('một vị hóa sinh khác') thành 'sự hóa sinh', đồng thời chuẩn hóa chính tả 'hóa sinh' (tại cả an4.191:4.6 và 4.23). |
| `an4.191:4.7` | *‘sarasi tvaṁ, mārisa, sarasi tvaṁ, mārisa, yattha mayaṁ pubbe brahmacariyaṁ acarimhā’ti.* | “Này bạn, bạn có nhớ không? Này bạn, bạn có nhớ không, tại chỗ ấy chúng ta đã sống Phạm hạnh?”. | ‘Thưa hiền giả, ngài có nhớ không? Thưa hiền giả, ngài có nhớ nơi trước đây chúng ta đã sống Phạm hạnh không?’ | Phân biệt sắc thái hô cách tôn kính giữa chư Thiên (mārisa: 'thưa hiền giả / ngài') với cách xưng hô thân mật của bạn thuở nhỏ ở an4.191:4.15 (samma: 'này bạn thân / bạn'); bổ sung phó từ thời gian pubbe ('trước đây') bị sót ở bản cũ. |
| `an4.191:4.12` | *Seyyathāpi, bhikkhave, dve sahāyakā sahapaṁsukīḷikā.* | hai người bạn cùng chơi trò chơi đất bùn, | Ví như, này các Tỷ-kheo, hai người bạn thuở nhỏ từng cùng chơi đất cát. | Sát nghĩa từ ghép sahapaṁsukīḷika (paṁsu: đất, bụi, cát) và rõ ý hai bạn đồng niên. |
| `an4.191:4.31` | *Paṭhamaṁ.* | (lược bỏ) | Thứ nhất. | Khôi phục dòng kết kinh chuẩn Mahāsaṅgīti và dùng chính tả toàn dân 'nhất' (tương tự an4.192:12.3: 'Thứ hai.'). |

### AN 4.192 — Kinh Trường Hợp (*Ṭhānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.192:0.3` | *Ṭhānasutta* | 4.192. Trường Hợp | Kinh Trường Hợp | Khớp tên kinh quy chuẩn trong config.py. Lưu ý bản Pāli Mahāsaṅgīti (an4.192:0.1–12.3) chỉ có phần văn xuôi, không có kệ tụng cuối kinh. |
| `an4.192:1.3` | *Saṁvāsena, bhikkhave, sīlaṁ veditabbaṁ, tañca kho dīghena addhunā, na ittaraṁ; manasikarotā,...* | trong một thời gian dài, không thể khác được, có tác ý, không có không tác ý, với trí tuệ, không phải với liệt tuệ. | Này các Tỷ-kheo, do sống chung, giới cần được biết, nhưng phải qua một thời gian dài, không phải ngắn ngủi; bởi người có t... | Hiệu đính lỗi nghiêm trọng trong bản cũ dịch phó từ ittaraṁ ('ngắn ngủi, chốc lát', đối lập dīghena addhunā) thành 'không thể khác được' (thậm chí ở an4.192:3.4 ghi nhầm thành 'không có tác ý vấn đề khác'); giữ thuật ngữ khóa cứng 'tác ý' (manasikarotā). Áp dụng đầy đủ không tỉnh lược suốt an4.192. |
| `an4.192:1.4` | *Saṁvohārena, bhikkhave, soceyyaṁ veditabbaṁ, tañca kho dīghena addhunā, na ittaraṁ; manasika...* | với cùng một nghề, thanh tịnh liêm khiết cần phải được hiểu biết | Này các Tỷ-kheo, do giao thiệp, sự thanh tịnh cần được biết, nhưng phải qua một thời gian dài, không phải ngắn ngủi; bởi n... | Hiệu đính từ saṁvohāra (giao tiếp, giao dịch, đối đãi xã hội — bản cũ dịch quá hẹp thành 'cùng một nghề') và giữ chuẩn sát nghĩa soceyya ('sự thanh tịnh', tương ứng parisuddhavohāra ở an4.192:4.6 và 5.4). |
| `an4.192:2.4` | *‘dīgharattaṁ kho ayamāyasmā khaṇḍakārī chiddakārī sabalakārī kammāsakārī, na santatakārī na ...* | “Trong một thời gian dài, vị Tôn giả này làm giới bị bể vụn, làm giới bị cắt xén, làm giới bị vết nhơ, làm giới bị chấm, đen, làm việc không có liên tục, hạnh kiểm không có liên tục trong các giới... | ‘Suốt thời gian dài, vị Tôn giả này hành xử sứt mẻ, rách thủng, loang lổ, lốm đốm, hành xử không liên tục, nếp sống không ... | Đặt chính xác ngữ vị sīlesu ('trong các giới') đúng về mệnh đề an4.192:2.5 (và tương ứng an4.192:3.3), đồng thời diễn đạt sát 4 hình ảnh ví von khaṇḍa/chidda/sabala/kammāsa. |
| `an4.192:5.4` | *parisuddhavohāro ayamāyasmā, nāyamāyasmā aparisuddhavohāro’ti.* | Thanh tịnh là sở hành của vị Tôn giả này.” | vị Tôn giả này có cách giao thiệp thanh tịnh, không phải có cách giao thiệp không thanh tịnh.’ | Khôi phục vế phủ định đối xứng 'nāyamāyasmā aparisuddhavohāro' bị sót trong bản cũ. |
| `an4.192:6.3` | *Idha, bhikkhave, ekacco ñātibyasanena vā phuṭṭho samāno, bhogabyasanena vā phuṭṭho samāno, r...* | suy nghĩ như sau: | Ở đây, này các Tỷ-kheo, có người khi gặp phải tổn thất về thân quyến, hoặc tổn thất về tài sản, hoặc tổn thất do bệnh tật,... | Hiệu đính lỗi nghiêm trọng rớt từ phủ định 'na' trong bản HT. Minh Châu (khiến trường hợp thứ nhất không kiên trì bị đảo ngược ý nghĩa với trường hợp thứ hai ở an4.192:7.1). |
| `an4.192:6.5` | *lābho ca, alābho ca, yaso ca, ayaso ca, nindā ca, pasaṁsā ca, sukhañca, dukkhañcā’ti.* | lợi và thất lợi, không danh tiếng và danh tiếng, chê và khen, lạc và khổ | được và mất, danh tiếng và mất danh tiếng, chê và khen, lạc và khổ.’ | Khôi phục đúng trật tự cặp Pāli yaso ca, ayaso ca ('danh tiếng và tai tiếng'; bản cũ đảo ngược thành 'không danh tiếng và danh tiếng') ở cả an4.192:6.5 và 7.3. |
| `an4.192:6.6` | *So ñātibyasanena vā phuṭṭho samāno bhogabyasanena vā phuṭṭho samāno rogabyasanena vā phuṭṭho...* | sầu muộn, than van, khóc lóc, đập ngực, rơi vào bất tỉnh. | Khi gặp phải tổn thất về thân quyến, tổn thất về tài sản, hay tổn thất do bệnh tật, người ấy sầu muộn, mỏi mệt, than van, ... | Kế thừa chuẩn canonical_tm.json (an4_b32): khôi phục động từ kilamati ('mỏi mệt') bị lược và dịch sát sammoha ('mê loạn', không phải 'bất tỉnh') ở cả an4.192:6.6 và 7.4. |
| `an4.192:8.6` | *Tathā hi ayamāyasmā na ceva gambhīraṁ atthapadaṁ udāharati santaṁ paṇītaṁ atakkāvacaraṁ nipu...* | câu nghĩa sâu sắc an tịnh, thù thắng, vượt ngoài lý luận suông, tế nhị, được người hiền trí cảm thọ. | Thật vậy, vị Tôn giả này không nêu lên câu nghĩa sâu sắc, an tịnh, thù thắng, vượt ngoài tầm lý luận, tinh tế, được bậc hi... | Bỏ từ thêm 'suông' không có trong atakkāvacaraṁ và dịch sát paṇḍitavedanīyaṁ ('được bậc hiền trí thấu hiểu'). Đồng nhất suốt an4.192:8.6, 9.7, 10.4, 11.7. |
| `an4.192:9.5` | *‘yathā kho imassa āyasmato ummaggo yathā ca abhinīhāro yathā ca pañhāsamudāhāro, duppañño ay...* | (lược bỏ phần lặp sau ví dụ con cá nhỏ và con cá lớn) | ‘Qua cách khơi mở vấn đề, cách hướng ý và cách đặt câu hỏi của vị Tôn giả này, vị Tôn giả này kém trí, không phải người có... | Nguyên bản Mahāsaṅgīti không tỉnh lược; dịch trọn vẹn cả 7 động từ nguyên mẫu (ācikkhituṁ, desetuṁ, paññāpetuṁ, paṭṭhapetuṁ, vivarituṁ, vibhajituṁ, uttānīkātuṁ). |

### AN 4.193 — Kinh Bhaddiya (*Bhaddiyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.193:0.2` | *20. Mahāvagga* | XX. Đại Phẩm | 20. Phẩm Lớn | Thống nhất tên phẩm khớp config.py và bỏ ký tự Eth 'Đ' ở bản tham khảo HT. Thích Minh Châu (áp dụng cả an4.194:0.2). |
| `an4.193:1.1` | *Ekaṁ samayaṁ bhagavā vesāliyaṁ viharati mahāvane kūṭāgārasālāyaṁ.* | Vesàli tại Mahàvana trong ngôi nhà có nóc nhọn | Một thời, Thế Tôn trú tại Tỳ-xá-ly, trong Đại Lâm, tại giảng đường Trùng Các. | Gỡ bỏ '(Kūṭāgārasālā)' thừa từ tm_matches.json, đồng bộ với 'Đại Lâm' (F07 ACCEPTED). |
| `an4.193:1.2` | *Atha kho bhaddiyo licchavi yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavantaṁ abhivādetvā...* | Licchavii Bhaddiya | Bấy giờ, Bhaddiya người Licchavi đi đến chỗ Thế Tôn; sau khi đến, đảnh lễ Thế Tôn rồi ngồi xuống một bên. Ngồi xuống một b... | Sửa lỗi đánh máy 'Licchavii' và thống nhất với cách dịch 'Bhaddiya người Licchavi' tại an4.193:14.1. |
| `an4.193:2.4` | *‘māyāvī samaṇo gotamo āvaṭṭaniṁ māyaṁ jānāti yāya aññatitthiyānaṁ sāvake āvaṭṭetī’ti, kacci ...* | Và ai là vị đồng pháp, theo đồng môt quan điểm, không có lý do để chỉ trích? ... chúng con không muốn xuyên tạc Thế Tôn | ‘Sa-môn Gotama là người dùng huyễn thuật, biết huyễn thuật lôi cuốn, nhờ đó lôi cuốn các đệ tử của ngoại đạo’, bạch Thế Tô... | Đổi 'hợp pháp' → 'chính đáng, hợp theo Pháp' và thêm dấu phẩy 'Vì, bạch Thế Tôn,' (F01 MODIFIED). |
| `an4.193:3.1` | *“Etha tumhe, bhaddiya, mā anussavena, mā paramparāya, mā itikirāya, mā piṭakasampadānena, mā...* | chớ có tin vì nghe truyền thuyết ... lý luận siêu hình ... đánh giá hời hợt những dữ kiện ... định kiến ... nơi có uy quyền ... Ông hãy từ bỏ chúng | “Này Bhaddiya, các ông hãy đến đây: chớ dựa vào nghe truyền lại, chớ dựa vào truyền thống nối tiếp, chớ dựa vào lời tương ... | Dịch sát 10 tiêu chuẩn theo từ nguyên Pāli (không tự thêm 'siêu hình', 'hời hợt', 'định kiến', 'uy quyền'), nhất quán với an3.65:4.1 và giữ đúng đại từ số nhiều tumhe ('các ông') tại 3.1–3.3, 7.2–7.4, 8.1–8.3, 12.2–12.4. |
| `an4.193:4.4` | *“Luddho panāyaṁ, bhaddiya, purisapuggalo lobhena abhibhūto pariyādinnacitto pāṇampi hanati, ...* | bị tham chinh phục, tâm mất tự chủ ... có làm cho người ấy bất hạnh đau khổ lâu dài hay không? | “Này Bhaddiya, người có tham này, bị tham áp đảo, tâm bị chi phối hoàn toàn, cũng giết hại chúng sinh, cũng lấy của không ... | Dịch sát pariyādinnacitto ('tâm bị chi phối hoàn toàn') và giữ dạng câu trần thuật kết thúc bằng 'ti.' theo đúng nguyên bản Mahāsaṅgīti (cùng an4.193:5.4, 9.4, 10.3). |
| `an4.193:9.4` | *“Aluddho panāyaṁ, bhaddiya, purisapuggalo lobhena anabhibhūto apariyādinnacitto neva pāṇaṁ h...* | không nói láo, khích lệ người khác cùng làm như vậy | “Này Bhaddiya, người không tham này, không bị tham áp đảo, tâm không bị chi phối hoàn toàn, không hề giết hại chúng sinh, ... | Hiệu đính lỗi nghiêm trọng rớt từ phủ định 'na' trong bản HT. Minh Châu tại cả an4.193:9.4 và an4.193:10.3. |
| `an4.193:13.1` | *Ye kho te, bhaddiya, loke santo sappurisā te sāvakaṁ evaṁ samādapenti:* | những bậc Chân nhân tịch tịnh ... nghiệp do tham sinh | Này Bhaddiya, những bậc thiện nhân, chân nhân ở đời khích lệ người đệ tử như sau: | Hiệu đính nghĩa 'santo' (cặp đôi santa + sappurisa = thiện nhân, chân nhân; bản cũ nhầm với nghĩa 'tịch tịnh') và chuẩn hóa chính tả toàn dân 'sinh' thay dạng cũ của 'sinh' tại an4.193:13.3, 13.5, 13.7, 13.9. |
| `an4.193:15.3` | *ahaṁ satthā bhavissāmī’”ti?* | Ta sẽ là Đạo sư (của Ông)” không? | Ta sẽ là bậc Đạo sư’ không?” | Dịch sát nguyên văn Pāli, không thêm '(của Ông)' trong ngoặc đơn và bỏ ký tự Eth 'Đ'. |
| `an4.193:15.5` | *“Evaṁvādiṁ kho maṁ, bhaddiya, evamakkhāyiṁ eke samaṇabrāhmaṇā asatā tucchā musā abhūtena abb...* | là không thiện, trống không, nói láo, xuyên tạc với điều không thật | “Này Bhaddiya, khi Ta nói như vậy, khi Ta tuyên thuyết như vậy, có một số Sa-môn và Bà-la-môn vu khống Ta một cách sai lạc... | Đổi 'đã vu khống Ta' → 'vu khống Ta' khớp thì hiện tại 'abbhācikkhanti' (F13 MODIFIED). |
| `an4.193:16.5` | *Ime cepi, bhaddiya, mahāsālā imāya āvaṭṭaniyā āvaṭṭeyyuṁ akusaladhammappahānāya kusaladhammū...* | các cây sala to lớn này ... được hạnh phúc an lạc trong một thời gian dài nếu chúng có thể suy nghĩ được | Này Bhaddiya, giá như những cây sāla lớn này có được lôi cuốn bởi huyễn thuật lôi cuốn này để từ bỏ các pháp bất thiện và ... | Đổi 'cây sala lớn' → 'cây sāla lớn' (2 chỗ), giữ dấu tỉnh lược '(…)' MS (F10 ACCEPTED). |

### AN 4.194 — Kinh Sāmugiya (*Sāmugiyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.194:0.3` | *Sāmugiyasutta* | 4.194. Các Vị Sàpùga | Kinh Sāmugiya | Tuân thủ tuyệt đối dị bản Pāli Mahāsaṅgīti 'Sāmuga'/'Sāmugiya' (khớp config.py và an4.194:1.1–1.2), không dùng biến thể 'Sāpūga'/'Sàpùgà' của HT. Minh Châu và EN Sujato; chuẩn hóa dấu phụ cho Ānanda và Byagghapajja. |
| `an4.194:2.1` | *“Cattārimāni, byagghapajjā, pārisuddhipadhāniyaṅgāni tena bhagavatā jānatā passatā arahatā s...* | được Thế Tôn, bậc A-la-hán, Chánh Đẳng Giác chơn chánh nói lên để chúng sinh được thanh tịnh | “Này các Byagghapajja, có bốn chi phần tinh cần thanh tịnh này đã được Thế Tôn, Bậc Biết, Bậc Thấy, bậc A-la-hán, bậc Chán... | Khôi phục cụm 'jānatā passatā' bị lược mất ở bản HT. Minh Châu tại an4.194:2.1 (bản cũ chỉ giữ ở câu kết 7.1), khóa cứng 'Bậc Biết, Bậc Thấy' theo Hiến pháp, chuẩn hóa 'khéo tuyên thuyết' (thay phương ngữ 'chơn chánh') và 'chúng sinh' (thay 'chúng sinh'). |
| `an4.194:3.4` | *Iti evarūpiṁ sīlapārisuddhiṁ aparipūraṁ vā paripūressāmi paripūraṁ vā tattha tattha paññāya ...* | với lời nguyện: ... tôi sẽ học thêm chỗ này chỗ kia với trí tuệ”. Ở đây, ước muốn, tinh tấn, nỗ lực, phấn chấn, không có thối thất, chánh niệm tỉnh giác | Đối với ý nghĩ: ‘Sự thanh tịnh về giới như vậy, nếu chưa viên mãn tôi sẽ làm cho viên mãn; nếu đã viên mãn tôi sẽ nâng đỡ ... | Hiệu đính lỗi dịch sai 'anuggahessāmi' (nâng đỡ, hộ trì; bản cũ dịch nhầm thành 'học thêm'), bỏ từ tự thêm 'lời nguyện', tách rõ đủ 7 yếu tố (giữ sát 'sati' = 'niệm' thay vì tự thêm 'chánh') và áp dụng nhất quán tại 3.4, 4.4, 5.4 (giữ mức tỉnh lược '…' của MS) và 6.5. |
| `an4.194:6.2` | *Sa kho so, byagghapajjā, ariyasāvako iminā ca sīlapārisuddhipadhāniyaṅgena samannāgato iminā...* | tâm được ly tham đối với các pháp hấp dẫn, tâm được giải thoát đối với các pháp cần được giải thoát ... cảm xúc chánh giải thoát | Này các Byagghapajja, vị Thánh đệ tử ấy, thành tựu chi phần tinh cần thanh tịnh về giới này, thành tựu chi phần tinh cần t... | Làm rõ mối tương ứng từ nguyên rajanīya–virājeti và vimocanīya–vimoceti; tại an4.194:6.3 dịch 'phusati' là 'chứng chạm' (tránh từ 'cảm xúc' dễ gây lệch nghĩa hiện đại và va chạm quy tắc thuật ngữ). |

### AN 4.195 — Kinh Vappa (*Vappasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.195:0.2` | *20. Mahāvagga* | XX. Đại Phẩm | 20. Phẩm Lớn | Thống nhất tiêu đề phẩm khóa '20. Phẩm Lớn' và loại bỏ ký tự U+00D0 (Đ). |
| `an4.195:1.1` | *Ekaṁ samayaṁ bhagavā sakkesu viharati kapilavatthusmiṁ nigrodhārāme.* | ở giữa dân chúng Sakka, tại Kapilavatthu khu vườn Nigrodha. | Một thời, Thế Tôn trú tại xứ Thích-ca, ở Ca-tỳ-la-vệ, tại vườn Nigrodha (Nigrodhārāma). | Kế thừa nguyên văn tm_matches.json và bản đồ danh từ riêng khóa (Kapilavatthu -> Ca-tỳ-la-vệ). |
| `an4.195:1.2` | *Atha kho vappo sakko nigaṇṭhasāvako yenāyasmā mahāmoggallāno tenupasaṅkami; upasaṅkamitvā āy...* | thích tử Vappa, đệ tử của Nigantha ... Tôn giả Mahàmoggalàna | Bấy giờ, Vappa người dòng Thích-ca, đệ tử của Nigaṇṭha, đi đến chỗ Tôn giả Đại Mục-kiền-liên; sau khi đến, đảnh lễ Tôn giả... | Chuẩn hóa Mahāmoggallāna -> Đại Mục-kiền-liên theo từ điển khóa, sửa dấu phụ sai 'Nigantha'/'Niganthà' thành Nigaṇṭha và lỗi chính tả 'Mahàmoggalàna'/'Mahàmoggallàna' của HTMC. |
| `an4.195:2.2` | *Passasi no tvaṁ, vappa, taṁ ṭhānaṁ yatonidānaṁ purisaṁ dukkhavedaniyā āsavā assaveyyuṁ abhis...* | các lậu hoặc khiến họ cảm thọ đau khổ có thể khởi lên cho người ấy trong tương lai? | Này Vappa, ông có thấy trường hợp nào, do nhân duyên ấy, các lậu hoặc đưa đến cảm thọ khổ có thể chảy vào người ấy trong đ... | Làm rõ assaveyyuṁ (chảy vào, đồng căn với āsavā) và abhisamparāyaṁ (đời sau); lưu ý 'no' ở đây là tiểu từ nghi vấn (nu), không phải phủ định. Đổi 'sinh khởi' -> 'sinh khởi' ở 2.1. |
| `an4.195:4.3` | *‘idhassa, vappa, kāyena saṁvuto vācāya saṁvuto manasā saṁvuto avijjāvirāgā vijjuppādā.* | Lược trong bản EN Sujato (4.3–4.8 gộp thành lời dẫn tóm tắt) | ‘Ở đây, này Vappa, giả sử có người thu thúc về thân, thu thúc về lời nói, thu thúc về ý, do vô minh ly tham, minh sinh khởi. | Bảo đảm khóa 1–1 tuyệt đối với nguyên bản Pāli Mahāsaṅgīti (bản EN Sujato bỏ trống 4.3–4.8); dùng 'bạch Thế Tôn' cho Tôn giả Đại Mục-kiền-liên. |
| `an4.195:5.3` | *‘idaṁ, bhante, kathaṁ, imassa ko attho’ti, siyā no ettha kathāsallāpo”ti.* | *(không trích riêng)* | ‘Bạch Thế Tôn, điều này là thế nào? Ý nghĩa của điều này là gì?’ thì giữa chúng ta có thể có cuộc đàm luận về vấn đề này.” | Đổi ‘Thưa Tôn giả ...?’ , thì ... sẽ có → ‘Bạch Thế Tôn ...?’ thì ... có thể có (F03 MODIFIED, F08 ACCEPTED; G1-W02 bác bỏ dương tính giả đại từ no). |
| `an4.195:5.5` | *‘idaṁ, bhante, kathaṁ, imassa ko attho’ti?* | “Bạch Thế Tôn, lời nói này, ý nghĩa là gì?” | ‘Bạch Thế Tôn, điều này là thế nào? Ý nghĩa của điều này là gì?’ | Kế thừa nguyên văn tm_matches.json ('Thưa Tôn giả') và thống nhất cách xưng 'thưa Tôn giả' cho cư sĩ ngoại đạo Vappa và cư sĩ Sāḷha khi hỏi (đồng bộ 195:5.3–5.5, 196:2.3), phân biệt với 'bạch Thế Tôn' của Tỷ-kheo. |
| `an4.195:6.3` | *So navañca kammaṁ na karoti, purāṇañca kammaṁ phussa phussa byantīkaroti, sandiṭṭhikā nijjar...* | còn hành động trước của người ấy, do cảm xúc thường xuyên được chấm dứt; con đường đưa đến sự héo mòn các phiền não ... không có thời gian | Vị ấy không tạo nghiệp mới, và mỗi khi chạm phải nghiệp cũ, vị ấy đều chấm dứt nó. Đây là sự bào mòn thiết thực hiện tại, ... | Kế thừa nguyên văn TM (7.3–7.4, 8.3–8.4, 9.3–9.4) cho cùng câu Pāli; sửa lỗi 'cảm xúc' (cấm dùng cho xúc/phussa) và bám sát nghĩa nijjarā (sự bào mòn nghiệp) cùng akālikā (hiệu quả tức thời). |
| `an4.195:10.1` | *“Evaṁ sammā vimuttacittassa kho, vappa, bhikkhuno cha satatavihārā adhigatā honti.* | có tâm được chơn chánh giải thoát, sáu an trú thường hằng được chứng đắc. | “Này Vappa, với vị Tỷ-kheo có tâm được giải thoát chân chánh như vậy, sáu pháp thường trú đã được chứng đắc. | Chuẩn hóa chính tả toàn dân ('chân chánh' thay 'chơn chánh'), giữ thống nhất 'sáu pháp thường trú' (cha satatavihārā) và 'Tỷ-kheo'. |
| `an4.195:10.9` | *‘kāyassa bhedā uddhaṁ jīvitapariyādānā idheva sabbavedayitāni anabhinanditāni sītī bhavissan...* | “Sau khi thân hoại mạng chung, ở đây tất cả các cảm thọ không còn hỷ lạc, sẽ trở thành vắng lạnh”. | Vị ấy biết rõ: ‘Sau khi thân hoại, sau khi mạng sống chấm dứt, ngay tại đây tất cả mọi cảm thọ không còn được hoan hỷ sẽ t... | Dịch sát anabhinanditāni (không còn được hoan hỷ, không phải 'không còn hỷ lạc'), uddhaṁ jīvitapariyādānā (vượt qua lúc mạng sống chấm dứt) và sītī bhavissanti (trở nên mát lạnh). |
| `an4.195:11.1` | *Seyyathāpi, vappa, thūṇaṁ paṭicca chāyā paññāyati.* | thân cây ... đào cái mương ... các rễ con và rễ phụ ... thân cây tala | Ví như, này Vappa, do duyên một cây cột mà bóng đổ hiện ra. | thūṇa = cây cột/trụ gỗ; palikhaṇeyya = đào bới xung quanh (không hẹp là 'đào cái mương'); usīranāḷimattāni = nhỏ như cọng cỏ hương bài (usīra); tāla = cây thốt-nốt; 'sinh khởi' thay 'tái sinh'. |
| `an4.195:13.2` | *“seyyathāpi, bhante, puriso udayatthiko assapaṇiyaṁ poseyya.* | một người mong ước được tài sản, lo nuôi dưỡng tài sản của mình | “Bạch Thế Tôn, ví như có một người mong cầu lợi nhuận, nuôi ngựa để buôn bán. | Sửa lỗi dịch sai nghiêm trọng của HTMC: assapaṇiya = ngựa (assa) buôn bán (paṇiya), không phải 'tài sản của mình' (nhầm assa = đại từ 'của người ấy'). |
| `an4.195:13.6` | *Esāhaṁ, bhante, ajjatagge yo me bālesu nigaṇṭhesu pasādo taṁ mahāvāte vā ophuṇāmi nadiyā vā ...* | Bắt đầu từ hôm này ... để lòng tin ấy vào dòng nước lạnh cho nước cuốn đi. | Bạch Thế Tôn, kể từ hôm nay, lòng tin nào con đã có nơi những kẻ ngu Nigaṇṭha, con sẽ quạt bay trong gió lớn hoặc thả trôi... | Sửa lỗi dịch sai của HTMC: sīghasotā = dòng chảy xiết (nhầm sīgha 'nhanh/xiết' với sīta 'lạnh'), đồng thời sửa lỗi đánh máy 'từ hôm này' -> 'từ hôm nay', đồng bộ 195:11.12 TM. |

### AN 4.196 — Kinh Sāḷha (*Sāḷhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.196:0.3` | *Sāḷhasutta* | 4.196. Sàlha / Licchavì Sàlha / Sàlhà | Kinh Sāḷha | Chuẩn hóa dấu phụ Pāli retroflex ḷ (Sāḷha) theo config.py và MS, sửa các biến thể sai 'Sàlha'/'Salha'/'Sàlhà' và 'Licchavì' trong HTMC. |
| `an4.196:2.1` | *“Santi, bhante, eke samaṇabrāhmaṇā dvayena oghassa nittharaṇaṁ paññapenti—* | sự vượt qua dòng nước mạnh ... nhân khổ hạnh nhàm chán. | “Bạch Thế Tôn, có một số Sa-môn và Bà-la-môn chủ trương vượt qua dòng bộc lưu bằng hai pháp— | Dịch ogha là 'dòng bộc lưu' (chuẩn Phật học Pāli-Việt); giữ dấu gạch nối dài '—' theo nguyên bản Bilara Pāli; giữ 'Sa-môn và Bà-la-môn'. |
| `an4.196:3.3` | *Yepi te, sāḷha, samaṇabrāhmaṇā aparisuddhakāyasamācārā aparisuddhavacīsamācārā aparisuddhama...* | sinh sống không thanh tịnh ... đạt được tri kiến vô thượng Bồ-đề. | Và, này Sāḷha, những Sa-môn và Bà-la-môn nào có thân hành không thanh tịnh, khẩu hành không thanh tịnh, ý hành không thanh... | Sửa 'sinh sống' -> 'nuôi mạng' (sát ājīva, bỏ phương ngữ dạng cũ của 'sinh'); tách đúng hai danh từ cùng cách chỉ vị: ñāṇadassanāya (tri kiến) và anuttarāya sambodhāya (giác ngộ vô thượng). |
| `an4.196:4.2` | *So tattha passeyya mahatiṁ sālalaṭṭhiṁ ujuṁ navaṁ akukkuccakajātaṁ.* | cây sàla lớn, cao, thẳng, còn trẻ, không có lồi lõm ... gọt đẽo với con dao ... bào sạch với hòn đá mài. | Tại đó, người ấy thấy một cây sāla lớn, thẳng, còn non, không tật lỗi. | Chuẩn hóa tên cây sāla (chữ l thường, phân biệt với Sāḷha có ḷ); bỏ chữ 'cao' không có trong MS; làm rõ vāsī (búa đẽo), lekhaṇī (dụng cụ bào), pāsāṇaguḷa (hòn đá tròn) và dhoveyya (chà rửa). |
| `an4.196:9.5` | *“Asu hi, bhante, sālalaṭṭhi bahiddhā suparikammakatā, anto suvisuddhā nāvākatā phiyārittabad...* | bề trong được làm sạch, được cột với cái chèo và bánh lái. | “Bạch Thế Tôn, vì cây sāla ấy bên ngoài được gia công khéo léo, bên trong được làm sạch hoàn toàn, đã đóng thành chiếc thu... | Khôi phục cụm 'nāvākatā' (đã đóng thành chiếc thuyền) bị lược trong HTMC. |
| `an4.196:10.6` | *Dūrepātī ca, akkhaṇavedhī ca, mahato ca kāyassa padāletā.* | Bắn xa, bắn nhanh như chớp nhoáng, và bắn thủng được vât lớn. | Là người bắn xa, người bắn trúng đích, và người phá tan được khối lớn. | Sửa lỗi đánh máy 'vât' của HTMC; dịch akkhaṇavedhī sát ngữ nghĩa từ điển NCPED ('piercing the target', EN 'marksman'; lưu ý chú giải AA liên hệ 'như chớp nhoáng'); dịch mahato kāyassa padāletā nhất quán với 13.3 ('phá tan khối vô minh to lớn'). |
| `an4.196:11.3` | *Sammāsamādhi, sāḷha, ariyasāvako yaṁ kiñci rūpaṁ atītānāgatapaccuppannaṁ ajjhattaṁ vā bahidd...* | cần phải như thật thấy với trí tuệ rằng | Này Sāḷha, vị Thánh đệ tử có chánh định thì phàm có sắc nào thuộc quá khứ, vị lai, hiện tại, hoặc nội hay ngoại, hoặc thô ... | Sửa lối dịch mệnh lệnh sai của HTMC ('cần phải thấy'): MS là động từ hiện tại passati ('như thật thấy'), đồng bộ nguyên văn tm_matches.json ở 196:11.7 và giữ 'các hành' cho saṅkhārā (11.6). |
| `an4.196:13.3` | *Sammāvimutti, sāḷha, ariyasāvako mahantaṁ avijjākkhandhaṁ padāletī”ti.* | có chánh giải thoát đâm thủng được vô minh uẩn to lớn. | Này Sāḷha, vị Thánh đệ tử có chánh giải thoát phá tan khối vô minh to lớn.” | avijjākkhandha ở đây mang nghĩa 'khối/đống vô minh' (song song với mahato kāyassa), không phải 'vô minh uẩn' như trong ngũ uẩn; padāleti = phá tan. |

### AN 4.197 — Kinh Hoàng Hậu Mallikā (*Mallikādevīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.197:0.2` | *20. Mahāvagga* | XX. Đại Phẩm | 20. Phẩm Lớn | Thống nhất tiêu đề phẩm khóa '20. Phẩm Lớn' và loại bỏ ký tự U+00D0 (Đ). |
| `an4.197:0.3` | *Mallikādevīsutta* | 4.197. Mallika | Kinh Hoàng Hậu Mallikā | Khớp config.py và giữ đầy đủ dấu phụ Pāli chuẩn cho tên riêng Mallikā. |
| `an4.197:1.1` | *Ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati jetavane anāthapiṇḍikassa ārāme.* | tại Jetavana (Thắng Lâm), khu vườn ông Anàthapinkida | Một thời, Thế Tôn trú tại Xá-vệ, ở Kỳ Viên, khu vườn của ông Anāthapiṇḍika. | Kế thừa nguyên văn tm_matches.json và sửa lỗi đánh máy/dấu phụ 'Anàthapinkida' -> 'Anāthapiṇḍika'. |
| `an4.197:2.1` | *“Ko nu kho, bhante, hetu ko paccayo, yena midhekacco mātugāmo dubbaṇṇā ca hoti durūpā supāpi...* | dung sắc xấu, sắc đẹp xấu, hình dáng hạ liệt | “Bạch Thế Tôn, do nhân gì, do duyên gì mà ở đây có người nữ sắc diện xấu, hình tướng xấu, rất khó coi; | Dịch sát supāpikā dassanāya (rất khó coi khi nhìn vào), không phải 'hình dáng hạ liệt'. |
| `an4.197:4.1` | *Ko nu kho, bhante, hetu ko paccayo, yena midhekacco mātugāmo abhirūpā ca hoti dassanīyā pāsā...* | dung sắc đẹp, được ưa nhìn, tịnh tín, thành tựu với dung sắc thù thắng | Bạch Thế Tôn, do nhân gì, do duyên gì mà ở đây có người nữ xinh đẹp, dễ nhìn, khả ái, thành tựu dung sắc tuyệt mỹ; | Sửa lỗi dịch nhầm pāsādikā (trong ngữ cảnh dung sắc: khả ái, đáng mến) thành 'tịnh tín' (lòng tin). |
| `an4.197:6.1` | *“Idha, mallike, ekacco mātugāmo kodhanā hoti upāyāsabahulā.* | phẫn nộ, não hại nhiều | “Ở đây, này Mallikā, có người nữ hay giận dữ, nhiều bực tức. | upāyāsa là bực tức/uất ức/nóng nảy, phân biệt với vihesā (não hại); đồng bộ polarity kodhanā/akkodhanā qua 6.1–9.1 và 11.2, 13.3. |
| `an4.197:6.4` | *Issāmanikā kho pana hoti;* | tánh tình keo kiệt | Lại nữa, người ấy có tâm ganh tỵ; | Sửa lỗi nhầm thuật ngữ nghiêm trọng của HTMC: issāmanikā (issā = ganh tỵ) là 'có tâm ganh tỵ', KHÔNG phải keo kiệt (macchariya). Đồng bộ 6.4, 7.4, 8.4, 9.4, 13.1, 13.6. |
| `an4.197:6.5` | *paralābhasakkāragarukāramānanavandanapūjanāsu issati upadussati issaṁ bandhati.* | tôn trọng, tôn kính, đảnh lễ, cúng dường, thì ganh tỵ, tức tối, trói buộc bởi ganh tỵ | đối với lợi lộc, sự cung kính, tôn trọng, tôn quý, đảnh lễ và cúng dường của người khác, người ấy ganh tỵ, ác cảm và ôm ấp... | Kế thừa nguyên văn tm_matches.json cho 6.5/8.5 (có ganh tỵ) và 7.5/9.5 (không ganh tỵ); sửa lỗi lặp 'tôn trọng, tôn kính' và thiếu phủ định kép của HTMC. |
| `an4.197:10.1` | *Ayaṁ kho, mallike, hetu ayaṁ paccayo, yena midhekacco mātugāmo dubbaṇṇā ca hoti durūpā supāp...* | Lược bằng dấu '...' ở 10.1–10.8 | Này Mallikā, đây là nhân, đây là duyên mà ở đây có người nữ sắc diện xấu, hình tướng xấu, rất khó coi; | Nguyên bản Pāli Mahāsaṅgīti không dùng …pe… ở 10.1–10.8 nên dịch trọn vẹn 1–1. |
| `an4.197:13.2` | *Santi kho pana, bhante, imasmiṁ rājakule khattiyakaññāpi brāhmaṇakaññāpi gahapatikaññāpi, tā...* | thiếu nữ hoàng tộc ... con có chủ quyền thủ lãnh | Lại nữa, bạch Thế Tôn, trong hoàng gia này có những thiếu nữ dòng Sát-đế-lỵ, những thiếu nữ dòng Bà-la-môn và những thiếu ... | Dịch chuẩn khattiya (Sát-đế-lỵ) và issarādhipaccaṁ (quyền cai quản tối cao); tránh dùng từ nối máy sinh. |

### AN 4.198 — Kinh Tự Hành Hạ Mình (*Attantapasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.198:0.3` | *Attantapasutta* | 4.198. Tự Hành Hạ Mình | Kinh Tự Hành Hạ Mình | Khớp tiêu đề khóa trong config.py. |
| `an4.198:2.2` | *Idha, bhikkhave, ekacco acelako hoti muttācāro hatthāpalekhano naehibhaddantiko natiṭṭhabhad...* | *(không trích riêng)* | Ở đây, này các Tỷ-kheo, có người sống lõa thể, buông bỏ lễ nghi thông thường, liếm tay sau khi ăn, không bước lại khi được... | Đổi 'phóng túng không theo phép tắc,' → 'buông bỏ lễ nghi thông thường,' cho 'muttācāro', đồng bộ dn8_b01 (F01 ACCEPTED). |
| `an4.198:2.3` | *So na kumbhimukhā paṭiggaṇhāti, na kaḷopimukhā paṭiggaṇhāti, na eḷakamantaraṁ na daṇḍamantar...* | miệng chảo ... cối giã gạo ... nước cháo | Vị ấy không nhận thức ăn từ miệng nồi, không nhận từ miệng chậu, không nhận qua ngưỡng cửa, không nhận qua cây gậy, không ... | Cập nhật ghi chú an4_b37_diff_notes: đổi 'miệng chảo' → 'miệng chậu' (đồng bộ dn8/dn25/mn45) và 'đang đi lại với người đàn ông' → 'đang gần gũi với người đàn ông' (F07 MODIFIED). |
| `an4.198:4.1` | *So sāṇānipi dhāreti masāṇānipi dhāreti chavadussānipi dhāreti paṁsukūlānipi dhāreti tirīṭāni...* | mặc vải tẩn liệm, rồi quăng đi, mặc vải phấn tảo y | Vị ấy mặc vải gai thô, mặc vải gai pha, mặc vải liệm xác, mặc vải phấn tảo, mặc vỏ cây tirīṭa, mặc da sơn dương đen, mặc m... | Loại bỏ cụm 'rồi quăng đi' không có trong nguyên bản Pāli và giữ dấu phụ Pāli chuẩn tirīṭa, kusa. |
| `an4.198:4.6` | *sāyatatiyakampi udakorohanānuyogamanuyutto viharati.* | sống một đêm tắm ba lần | cho đến chuyên tâm thực hành phép xuống nước tắm ba lần mỗi ngày, tính đến lúc chiều tối. | Đổi dấu phẩy cuối câu thành dấu chấm '.' khớp nguyên bản Pāli (F03 ACCEPTED). |
| `an4.198:5.2` | *Idha, bhikkhave, ekacco puggalo orabbhiko hoti sūkariko sākuṇiko māgaviko luddo macchaghātak...* | giết trâu, bò ... giết vịt | Ở đây, này các Tỷ-kheo, có hạng người là người giết cừu, người giết heo, người bắt giết chim, người săn nai, thợ săn, ngườ... | Kế thừa nguyên văn tm_matches.json; sửa chính xác orabbhiko (giết cừu), sākuṇiko (bắt giết chim, không phải vịt) và đủ các mục Pāli. |
| `an4.198:6.2` | *Idha, bhikkhave, ekacco puggalo rājā vā hoti khattiyo muddhāvasitto, brāhmaṇo vā hoti mahāsālo.* | Bà-la-môn triệu phú ... giảng đường mới | Ở đây, này các Tỷ-kheo, có hạng người là vị vua Sát-đế-lỵ đã làm lễ quán đảnh, hoặc một vị Bà-la-môn đại phú. | Tránh từ hiện đại hóa 'triệu phú' cho mahāsāla và sửa 'giảng đường' thành 'hội đường' (santhāgāra). |
| `an4.198:7.3` | *Idha, bhikkhave, tathāgato loke uppajjati arahaṁ sammāsambuddho vijjācaraṇasampanno sugato l...* | Chánh Biến Tri ... Vô Thượng Sĩ, Điều ngự Trượng phu | Ở đây, này các Tỷ-kheo, Như Lai xuất hiện ở đời, là bậc A-la-hán, Chánh Đẳng Giác, Minh Hạnh Túc, Thiện Thệ, Thế Gian Giải... | Kế thừa nguyên văn tm_matches.json và từ điển khóa v1.1.0-LOCKED (Chánh Đẳng Giác; bỏ ký tự U+00D0 Đ). |
| `an4.198:13.10` | *vivicceva kāmehi …pe… catutthaṁ jhānaṁ upasampajja viharati.* | Khai triển đủ 4 thiền dù Pāli viết …pe… | vị ấy ly dục … chứng và trú Thiền thứ tư. | Bảo toàn cấu trúc rút gọn …pe… của nguyên bản Pāli Mahāsaṅgīti (không tự ý chêm nội dung). |
| `an4.198:14.1` | *So evaṁ samāhite citte parisuddhe pariyodāte anaṅgaṇe vigatūpakkilese mudubhūte kammaniye ṭh...* | lậu tận trí (bỏ qua 2 minh trước) | Khi tâm được định tĩnh, thanh tịnh, sáng trong, không vết nhơ, sạch cấu uế, nhu nhuyến, dễ sử dụng, vững chắc, bất động nh... | Khôi phục đủ 14.1 (túc mạng tùy niệm, dùng 'tùy niệm' theo từ điển khóa anussati) và 14.2 (sự chết và tái sinh của chúng sinh), 14.3 (lậu tận trí) theo đúng Pāli. |

### AN 4.199 — Kinh Ái (*Taṇhāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.199:0.3` | *Taṇhāsutta* | 4.199. Ái | Kinh Ái | Khớp tiêu đề khóa trong config.py. |
| `an4.199:1.2` | *“taṇhaṁ vo, bhikkhave, desessāmi jāliniṁ saritaṁ visaṭaṁ visattikaṁ, yāya ayaṁ loko uddhasto...* | bị hoại vong ... cỏ mujia và lau sậy babbaja ... sinh tử | “Này các Tỷ-kheo, Ta sẽ giảng cho các ông về ái, kẻ giăng lưới, dòng chảy, lan rộng, bám dính; chính bởi ái ấy mà thế giới... | Sửa uddhasta (bị che phủ/ngạt, không phải hoại vong), sửa lỗi đánh máy Pāli 'mujia'/'babbaja' -> 'muñja'/'pabbaja', và dịch chuẩn saṁsāra là 'vòng luân hồi'. |
| `an4.199:3.2` | *Asmīti, bhikkhave, sati itthasmīti hoti, evaṁsmīti hoti, aññathāsmīti hoti, asasmīti hoti, s...* | Ta có mặt trong đời này (cho itthasmīti) ... Ta phải có mặt ... Mong rằng ta có mặt ... Ta sẽ có mặt | Này các Tỷ-kheo, khi có ý niệm ‘Ta hiện hữu’, thì có các ý niệm: ‘Ta hiện hữu thế này’, ‘Ta hiện hữu như vậy’, ‘Ta hiện hữ... | Sửa itthaṁ ('thế này', không phải 'trong đời này' — HTMC nhầm với idha/itthatta); phân biệt itthaṁ/evaṁ/aññathā; giữ nghĩa chú giải Mp & hình thái -aṁ+iti cho santi (siyāṁ iti), apihaṁ santi và bhavissanti (bhavissaṁ iti). |
| `an4.199:4.2` | *Imināsmīti, bhikkhave, sati iminā itthasmīti hoti, iminā evaṁsmīti hoti, iminā aññathāsmīti ...* | Lặp lỗi 'trong đời này' và dùng dấu ngoặc thẳng cong lệch trong bản gốc HTMC | Này các Tỷ-kheo, khi có ý niệm ‘Do cái này mà ta hiện hữu’, thì có các ý niệm: ‘Do cái này mà ta hiện hữu thế này’, ‘Do cá... | Đồng bộ hoàn toàn với 18 ý niệm ở 3.2 và sửa lệch dấu ngoặc ở bản tham khảo HTMC. |
| `an4.199:5.4` | *Evaṁ aṭṭhasataṁ taṇhāvicaritaṁ honti.* | Như vậy là một trăm lẻ tám ái hành. | Như vậy thành một trăm lẻ tám sự vận hành của ái. | Chốt số học chuẩn: aṭṭhārasa (18) + aṭṭhārasa (18) = chattiṁsa (36); 36 × 3 thời (quá khứ, vị lai, hiện tại) = aṭṭhasataṁ (108 = một trăm lẻ tám, TUYỆT ĐỐI KHÔNG phải tám trăm/800). |
| `an4.199:6.1` | *Ayaṁ kho sā, bhikkhave, taṇhā jālinī saritā visaṭā visattikā, yāya ayaṁ loko uddhasto pariyo...* | rối ren như một ổ kén | Này các Tỷ-kheo, chính đây là ái, kẻ giăng lưới, dòng chảy, lan rộng, bám dính; chính bởi ái ấy mà thế giới này bị che phủ... | Ghi nhận dị bản chính tả nhỏ guṇāguṇṭhikajāto (6.1) so với gulāguṇṭhikajāto (1.2, 2.1) trong bản Mahāsaṅgīti; giữ dịch thống nhất. |

### AN 4.200 — Kinh Luyến Ái (*Pemasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.200:0.2` | *20. Mahāvagga* | XX. Đại Phẩm | 20. Phẩm Lớn | Thống nhất tiêu đề phẩm khóa '20. Phẩm Lớn' và loại bỏ ký tự U+00D0 (Đ). |
| `an4.200:1.1` | *“Cattārimāni, bhikkhave, pemāni jāyanti.* | có bốn sự được sinh khởi này. | “Này các Tỷ-kheo, có bốn điều luyến ái này sinh khởi. | Khôi phục danh từ pemāni (luyến ái) bị lược ở 1.1 cho đồng bộ với 5.8, đồng thời đổi 'sinh khởi' thành 'sinh khởi' theo chính tả toàn dân. |
| `an4.200:2.2` | *Idha, bhikkhave, puggalo puggalassa iṭṭho hoti kanto manāpo.* | khả lạc, khả hỷ, khả ý | Ở đây, này các Tỷ-kheo, có người khả lạc, khả ái, khả ý đối với một người. | Sửa kanta thành 'khả ái' (sát nghĩa yêu quý/đáng ưa, không lẫn với muditā/hỷ). |
| `an4.200:3.5` | *‘yo kho myāyaṁ puggalo iṭṭho kanto manāpo, taṁ pare aniṭṭhena akantena amanāpena samudācaran...* | nhưng không được các người khác đối xử khả lạc, khả hỷ, khả ý | ‘Người này vốn khả lạc, khả ái, khả ý đối với ta, mà những người khác lại đối xử với người ấy một cách không khả lạc, khôn... | Sửa câu bị động làm nhạt nghĩa của HTMC thành chủ động sát nguyên bản Pāli (đối xử một cách không khả lạc, không khả ái, không khả ý). |
| `an4.200:4.2` | *Idha, bhikkhave, puggalo puggalassa aniṭṭho hoti akanto amanāpo.* | không khả lạc, khả hỷ, khả ý | Ở đây, này các Tỷ-kheo, có người không khả lạc, không khả ái, không khả ý đối với một người. | Khôi phục phủ định đầy đủ cho cả ba tính từ aniṭṭho, akanto, amanāpo (áp dụng tương tự ở 4.5). |
| `an4.200:6.1` | *Yasmiṁ, bhikkhave, samaye bhikkhu vivicceva kāmehi …pe… paṭhamaṁ jhānaṁ upasampajja viharati,* | ly các dục, ly các pháp bất thiện … chứng đạt và an trú sơ Thiền, một trạng thái hỷ lạc do ly dục sinh, có tầm có tứ. | Này các Tỷ-kheo, vào thời điểm vị Tỷ-kheo ly các dục… chứng và trú Thiền thứ nhất, | Bám sát dạng rút gọn …pe… của Mahāsaṅgīti, không tự chèn thêm cụm từ không hiện diện trong dòng Pāli gốc. |
| `an4.200:8.1` | *Yasmiṁ, bhikkhave, samaye bhikkhu āsavānaṁ khayā anāsavaṁ cetovimuttiṁ paññāvimuttiṁ diṭṭhev...* | tâm giải thoát, tuệ giải thoát ... thân cây tala, đã được làm không thể tái sinh | Này các Tỷ-kheo, vào thời điểm vị Tỷ-kheo do đoạn diệt các lậu hoặc, ngay trong hiện tại tự mình chứng ngộ với thắng trí, ... | Khôi phục tính từ anāsavaṁ ('vô lậu') bị lược trong HTMC và đồng bộ toàn bộ điệp ngữ theo tm_matches.json ở 18.2 (dùng 'ta-la', 'sinh trưởng', 'sinh khởi'). |
| `an4.200:8.3` | *Ayaṁ vuccati, bhikkhave, bhikkhu neva usseneti na paṭiseneti na dhūpāyati na pajjalati na sa...* | không lôi cuốn, không phản ứng, không un khói, không bốc cháy, không sửng sờ. | Này các Tỷ-kheo, vị này được gọi là vị Tỷ-kheo không tích tụ, không chống trả, không un khói, không bốc cháy, không cháy rụi. | Chuẩn hóa cặp đối lập usseneti/paṭiseneti (tích tụ/chống trả, sát nghĩa gắn kết-tập hợp lực lượng đối lập với đáp trả) và sửa lỗi dịch sai nghiêm trọng sampajjhāyati ('cháy rụi' thuộc hệ ẩn dụ lửa dhūpāyati → pajjalati → sampajjhāyati, không phải 'sửng sờ'). |
| `an4.200:9.6` | *viññāṇaṁ attato samanupassati, viññāṇavantaṁ vā attānaṁ, attani vā viññāṇaṁ, viññāṇasmiṁ vā ...* | quán thức từ tự ngã, hay quán tự ngã có thức... | xem thức là tự ngã, hoặc xem tự ngã có thức, hoặc xem thức ở trong tự ngã, hoặc xem tự ngã ở trong thức. | Kế thừa nguyên văn tm_matches.json ở 9.6 và 10.6; sửa lỗi giới từ 'từ tự ngã' thành 'là tự ngã' (attato). |
| `an4.200:11.2` | *Idha, bhikkhave, bhikkhu akkosantaṁ paccakkosati, rosantaṁ paṭirosati, bhaṇḍantaṁ paṭibhaṇḍati.* | mắng chưởi lại những ai mắng chưởi, nổi sân lại những ai nổi sân, gây hấn lại những ai gây hấn. | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo mắng chửi lại người mắng chửi, chọc giận lại người chọc giận, cãi cọ lại người cãi cọ. | Sửa phương ngữ 'chưởi' -> 'chửi', dịch sát động từ gây khiến rosantaṁ/paṭirosati (chọc giận/làm tức giận đáp trả) và bhaṇḍantaṁ/paṭibhaṇḍati (cãi cọ đáp trả). |
| `an4.200:13.2` | *Asmīti, bhikkhave, sati itthasmīti hoti, evaṁsmīti hoti, aññathāsmīti hoti, asasmīti hoti, s...* | “Ta có mặt trong đời này” ... “Ta phải có mặt hay không?” ... “Mong rằng ta có mặt” ... (mục 16 đảo sai phủ định và đổi sang 'tôi sẽ có mặt') | Này các Tỷ-kheo, khi có ý niệm ‘Ta là’, liền có ý niệm ‘Ta là thế này’, có ý niệm ‘Ta là như vậy’, có ý niệm ‘Ta là khác đ... | Hiệu đính 18 dòng chảy ái (aṭṭhārasa taṇhāvicaritāni) theo đúng hình thái Pāli (itthaṁ='thế này' không phải 'trong đời này'; asasmīti/satasmīti='không thường còn/thường còn'; santi='saṁ+iti' giả định; apihaṁ santi='mong sao ta cũng là'; bhavissanti='bhavissaṁ+iti' tương lai) và sửa triệt để lỗi đảo phủ định cùng đại từ 'tôi' ở đoạn 16.2 của HTMC. |
| `an4.200:17.1` | *Kathañca, bhikkhave, bhikkhu sampajjhāyati?* | Lược bỏ hoàn toàn đoạn 17 (17.1–17.3) | Và thế nào, này các Tỷ-kheo, là vị Tỷ-kheo cháy rụi? | Bản HTMC bỏ sót toàn bộ vế khẳng định về sampajjhāyati; khôi phục 1–1 theo nguyên bản Pāli Mahāsaṅgīti. |
| `an4.200:19.1` | *Sotānugataṁ ṭhānaṁ,* | Không có kệ uddāna và câu kết tập mahāpaṇṇāsaka trong bản HTMC. | Tiếp Thu Qua Tai, Trường Hợp, | Bảo đảm 1–1 tuyệt đối với MS; giữ nguyên dấu phụ chuẩn (Sāmugiya, Sāḷha, Mallikā) và kế thừa tm_matches.json ở 19.0. |
| `an4.200:19.5` | *Catuttho mahāpaṇṇāsako samatto.* | *(không trích riêng)* | Phần lớn thứ tư gồm năm mươi kinh kết thúc. | Đổi 'Phần năm mươi kinh lớn thứ tư kết thúc.' → 'Phần lớn thứ tư gồm năm mươi kinh kết thúc.' (F06 ACCEPTED). |

### AN 4.201 — Kinh Các Học Pháp (*Sikkhāpadasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.201:0.2` | *21. Sappurisavagga* | XXI. Phẩm Bậc Chân Nhân / người không Chân nhân | 21. Phẩm Chân Nhân | Chuẩn hóa tên phẩm '21. Phẩm Chân Nhân' và đồng bộ 'người bất chân nhân' / 'bậc chân nhân' theo an4_b33_final.json (thay cho 'kẻ phi chân nhân' cũ trong tm_matches.json), giữ nhịp câu TM cho dạng so sánh hơn. |
| `an4.201:2.2` | *Idha, bhikkhave, ekacco pāṇātipātī hoti, adinnādāyī hoti, kāmesumicchācārī hoti, musāvādī ho...* | sát sinh ... nói láo, đắm say rượu men, rượu nấu. | Ở đây, này các Tỷ-kheo, có người sát sinh, lấy của không cho, tà hạnh trong các dục, nói dối, uống rượu men, rượu nấu, các... | Sửa 'sát sinh' -> 'sát sinh' (toàn bộ 4.201 và 4.203), đổi khẩu ngữ 'nói láo' -> 'nói dối' đồng bộ TM an4.203:2.2, và khôi phục thành tố majjapamādaṭṭhāna ('các chất say gây buông lung') bị lược trong HTMC. |

### AN 4.202 — Kinh Không Có Lòng Tin (*Assaddhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.202:0.3` | *Assaddhasutta* | 4.202. Người Có Lòng Tin | Kinh Không Có Lòng Tin | Sửa lỗi tựa sai nghĩa trái ngược của HTMC: assaddha = không có lòng tin (phù hợp config.py). |
| `an4.202:1.2` | *sappurisañca, sappurisena sappurisatarañca. Taṁ suṇātha …pe….* | Hãy nghe và khéo tác ý, Ta sẽ nói. | về bậc chân nhân và bậc còn chân nhân hơn cả bậc chân nhân. Hãy lắng nghe điều ấy…” | Giữ nguyên dạng rút gọn …pe… của MS và đóng ngoặc kép khớp với dấu mở ở 1.1 để đạt cân bằng ngoặc kép diff=0/0 trong từng kinh (áp dụng tương tự ở an4.203:1.2). |
| `an4.202:2.2` | *Idha, bhikkhave, ekacco assaddho hoti, ahiriko hoti, anottappī hoti, appassuto hoti, kusīto ...* | không có xấu hổ, không có sợ hãi ... siêng năng tinh cần ... chánh niệm ... có trí tuệ (mục 5.8 sót sampanno) | Ở đây, này các Tỷ-kheo, có người không có lòng tin, không biết hổ thẹn, không biết ghê sợ tội lỗi, nghe ít, biếng nhác, th... | Làm rõ nghĩa đạo đức của hiri/ottappa và phân biệt sát nguyên bản giữa satimā ('có niệm' ở 4.2) với upaṭṭhitassati/satiupaṭṭhāna ('an trú niệm' ở 5.7), đồng thời khôi phục sampanno/sampadāya ở 5.8. |

### AN 4.203 — Kinh Bảy Nghiệp (*Sattakammasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.203:0.3` | *Sattakammasutta* | 4.203. Kẻ Tàn Hại Chúng Sinh | Kinh Bảy Nghiệp | Sửa tựa sai của HTMC và bỏ dạng cũ của 'sinh'; Pāli Sattakammasutta nêu đúng 7 nghiệp (3 thân nghiệp + 4 khẩu nghiệp), khớp config.py. |
| `an4.203:2.2` | *Idha, bhikkhave, ekacco pāṇātipātī hoti, adinnādāyī hoti, kāmesumicchācārī hoti, musāvādī ho...* | sát sinh ... nói láo, nói hai lưỡi ... (lặp từ 'gọi là gọi là' ở 3.9 và 5.9) | Ở đây, này các Tỷ-kheo, có người sát sinh, lấy của không cho, tà hạnh trong các dục, nói dối, nói lời chia rẽ, nói lời thô... | Kế thừa nguyên văn tm_matches.json ở 2.2 (sát sinh, nói dối, nói lời chia rẽ); sửa lỗi lặp chữ 'gọi là gọi là' trong HTMC ở 202:3.9, 202:5.9, 203:3.9, 203:5.9; bỏ qua dấu phẩy lỗi in của MS sau paṭivirato ở 4.2. |

### AN 4.204 — Kinh Mười Nghiệp (*Dasakammasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.204:0.2` | *21. Sappurisavagga* | XXI. Phẩm Bậc Chân Nhân / 4.204. Mười Hạnh | 21. Phẩm Chân Nhân | Khớp tuyệt đối config.py cho tên phẩm và tên kinh AN 4.204 (Dasakammasutta -> Kinh Mười Nghiệp, không dịch lỏng 'Mười Hạnh'). |
| `an4.204:1.1` | *“Asappurisañca vo, bhikkhave, desessāmi, asappurisena asappurisatarañca;* | HTMC lược toàn bộ kinh 204 thành 1 dòng dẫn chiếu sang kinh 203; ở kinh 205 dùng 'người không Chân nhân'. | “Này các Tỷ-kheo, Ta sẽ giảng cho các ông về người bất chân nhân và người còn bất chân nhân hơn cả người bất chân nhân; | Lưu ý: prompt có nhắc 'người bất chân nhân' (xuất hiện ở an4.73 trong TM), song tm_matches.json của lô này khóa cứng 'kẻ phi chân nhân' ở 204:3.1, 205:3.1, 206:3.1 nên T1 thống nhất 'kẻ phi chân nhân' để đồng nhất nội tại toàn bộ 3 kinh và khớp TM. |
| `an4.204:1.2` | *sappurisañca, sappurisena sappurisatarañca. Taṁ suṇātha …pe….* | Lược trong bản dịch 1 dòng của HTMC. | về bậc chân nhân và bậc còn chân nhân hơn cả bậc chân nhân. Hãy lắng nghe điều ấy…” | Đóng ngoặc kép cuối lời mời lắng nghe (khớp bản đầy đủ an4.201:1.3 trước đoạn '…pe…') giúp cân bằng ngoặc 2/2 trong từng kinh (an4.204–210); giữ dấu lược '…' theo đúng nguyên bản Mahāsaṅgīti, không tự ý bổ sung câu lược. |
| `an4.204:2.2` | *Idha, bhikkhave, ekacco pāṇātipātī hoti, adinnādāyī hoti, kāmesumicchācārī hoti, musāvādī ho...* | Lược dẫn chiếu; ở an4.207 HTMC viết 'sát sinh'. | Ở đây, này các Tỷ-kheo, có người sát sinh, lấy của không cho, tà hạnh trong các dục, nói dối, nói lời chia rẽ, nói lời thô... | Chuẩn hóa chính tả toàn dân 'sinh' theo Hiến pháp v1.1.0-LOCKED và đồng bộ từ vựng nghiệp đạo với an3.163–182. |
| `an4.204:3.2` | *Idha, bhikkhave, ekacco attanā ca pāṇātipātī hoti, parañca pāṇātipāte samādapeti …pe… attanā...* | HTMC dùng 'khích lệ' cho cả việc ác lẫn việc thiện. | Ở đây, này các Tỷ-kheo, có người tự mình sát sinh, và xúi giục người khác sát sinh… tự mình tham lam, và xúi giục người kh... | Phân biệt sắc thái tiếng Việt tự nhiên cho samādapeti (đồng bộ an3.163–182) mà vẫn trung thành 1–1 với các chỗ lược của bản gốc Mahāsaṅgīti. |

### AN 4.205 — Kinh Tám Ngành (*Aṭṭhaṅgikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.205:0.3` | *Aṭṭhaṅgikasutta* | 4.205. Con Đường Tám Ngành (có ký tự Đ U+00D0); dùng 'chánh tri kiến'. | Kinh Tám Ngành | Khớp config.py; không thêm cụm 'Thánh đạo Tám ngành' vì nguyên bản Pāli an4.205 không có 'ariyo aṭṭhaṅgiko maggo'; chuẩn hóa 'chánh tri kiến' -> 'chánh kiến' theo Hiến pháp v1.1.0-LOCKED. |

### AN 4.206 — Kinh Mười Ngành (*Dasamaggasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.206:0.3` | *Dasamaggasutta* | 4.206. Con Đường Mười Ngành (HTMC lược thành 1 dòng dẫn chiếu sang kinh 205). | Kinh Mười Ngành | Khớp config.py và bảo toàn cấu trúc 1–1 với nguyên bản Pāli Mahāsaṅgīti. |

### AN 4.207 — Kinh Ác Pháp Thứ Nhất (*Paṭhamapāpadhammasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.207:5.1` | *“Katamo ca, bhikkhave, kalyāṇena kalyāṇataro?* | 4.207. Kẻ Ác Độc (1); dùng 'sát sinh', 'người độc ác', lỗi đánh máy 'bậc hiền thiện' ở đoạn 5. | Và thế nào, này các Tỷ-kheo, là người còn hiền thiện hơn cả người hiền thiện? | Nguyên bản Bilara Pāli an4.207 thiếu '“' ở 2.1 và dư '“' ở 5.1; đã điều chỉnh để cân bằng ngoặc 0/0 và sửa chính tả 'sát sinh', tránh lỗi chuyển 'người' -> 'bậc' ở cuối kinh. |

### AN 4.208 — Kinh Ác Pháp Thứ Hai (*Dutiyapāpadhammasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.208:0.3` | *Dutiyapāpadhammasutta* | 4.208. Kẻ Ác Độc (2) (HTMC lược thành 1 dòng dẫn chiếu sang kinh 206). | Kinh Ác Pháp Thứ Hai | Khớp config.py và giữ đối lập rõ rệt giữa pāpa/kalyāṇa (an4.207–208) với pāpadhamma/kalyāṇadhamma (an4.209–210). |

### AN 4.209 — Kinh Ác Pháp Thứ Ba (*Tatiyapāpadhammasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.209:5.1` | *Katamo ca, bhikkhave, kalyāṇadhammena kalyāṇadhammataro?* | HTMC lẫn 'người độc ác' vào kinh 209.3 và gõ sai 'thánh hiền thiện' ở 209.5, dùng 'sát sinh', 'chánh tri kiến'. | Và thế nào, này các Tỷ-kheo, là người còn có thiện pháp hơn cả người có thiện pháp? | Sửa lỗi đánh máy và lỗi trộn cặp từ của HTMC; bám sát từ ghép pāpadhamma/kalyāṇadhamma và chuẩn hóa 'sát sinh', 'chánh kiến'. |

### AN 4.210 — Kinh Ác Pháp Thứ Tư (*Catutthapāpadhammasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.210:0.3` | *Catutthapāpadhammasutta* | 4.210. Tánh Ác Độc (HTMC lược thành 1 dòng '(Như kinh 208)' và bỏ sót phần kết phẩm + kệ Uddāna). | Kinh Ác Pháp Thứ Tư | Khớp config.py và bảo toàn nguyên vẹn toàn văn Pāli Mahāsaṅgīti. |
| `an4.210:5.6` | *Sappurisavaggo paṭhamo.* | HTMC bỏ hoàn toàn dòng kết phẩm và kệ Uddāna. | Phẩm Chân Nhân là thứ nhất. | Ghi chú: 'paṭhamo' vì Phẩm 21 mở đầu bộ 50 kinh thứ năm (Pañcamo paṇṇāsako) trong AN 4. Kệ Uddāna kiểm đủ 10/10 kinh: (1) Sikkhāpada, (2) Assaddha, (3) Sattakamma, (4) Dasakamma, (5) Aṭṭhaṅgika, (6) Dasamagga, (7–8) Dve pāpadhammā (an4.207–208), (9–10) Apare dve (an4.209–210). |
| `an4.210:6.4` | *Dve pāpadhammā apare dveti.* | *(không trích riêng)* | Hai ác pháp, thêm hai. | Sửa câu kết kệ Uddāna Phẩm 21 từ ‘Hai ác pháp, hai nữa.’ → ‘Hai ác pháp, thêm hai.’ (F05 ACCEPTED), giữ thể ngũ ngôn 5-5-5-5 đếm đủ 10 kinh. |

### AN 4.211 — Kinh Hội Chúng (*Parisāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.211:0.2` | *22. Parisāvagga* | XXII. Phẩm Ô Uế / 4.211. Chúng | 22. Phẩm Hội Chúng | Khớp config.py và bám sát nguyên văn tên phẩm Parisāvagga (Hội chúng), không dùng 'Phẩm Ô Uế' của HTMC. |
| `an4.211:1.1` | *“Cattārome, bhikkhave, parisadūsanā.* | *(không trích riêng)* | “Này các Tỷ-kheo, có bốn hạng này làm ô uế hội chúng. | Sửa ‘có bốn hạng làm ô uế hội chúng này.’ → ‘có bốn hạng này làm ô uế hội chúng.’ để rõ sở chỉ cattārome (F01 ACCEPTED). |
| `an4.211:2.1` | *Cattārome, bhikkhave, parisasobhanā.* | HTMC dịch parisasobhanā là 'thanh tịnh hội chúng'; dict_lookup.json nhầm sīlavatī sang từ đồng âm sīlavata ('ceremonial observances'). | Này các Tỷ-kheo, có bốn hạng này làm sáng đẹp hội chúng. | Sửa ‘có bốn hạng làm sáng đẹp hội chúng này.’ → ‘có bốn hạng này làm sáng đẹp hội chúng.’ để rõ sở chỉ cattārome và đồng bộ 2.7 (F02 ACCEPTED). |

### AN 4.212 — Kinh Kiến (*Diṭṭhisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.212:0.3` | *Diṭṭhisutta* | 4.212. Tà Kiến | Kinh Kiến | Khớp config.py; nguyên bản nói cả tà kiến (1.3) lẫn chánh kiến (2.3) nên tựa đề chính xác là 'Kinh Kiến', không hẹp là 'Tà Kiến'. |
| `an4.212:1.1` | *“Catūhi, bhikkhave, dhammehi samannāgato yathābhataṁ nikkhitto evaṁ niraye.* | HTMC dịch 'như vậy tương xứng bị rơi vào địa ngục', 'sinh lên cõi Trời', 'chánh tri kiến'. | “Này các Tỷ-kheo, người thành tựu bốn pháp thì như thể bị mang đến đặt xuống địa ngục. | Chuẩn hóa yathābhataṁ nikkhitto evaṁ niraye/sagge theo đúng cấu trúc TM 1.4/2.1/2.4, giữ dấu gạch ngang dài '—' đúng Bilara Pāli, và đồng bộ thuật ngữ ác hạnh/thiện hạnh (liên thông Iti 64–65 & Phẩm 23 Duccaritavagga). |

### AN 4.213 — Kinh Vô Ơn (*Akataññutāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.213:0.2` | *22. Parisāvagga* | XXII. Phẩm Ô Uế / XXIII. Phẩm Diệu Hạnh / XXIV. Phẩm Nghiệp; 4.214 & 4.224 Sát Sinh/Sát sinh; 4.215–216 & 4.225–226 Con Đường | 22. Phẩm Hội Chúng | Đồng bộ 100% tên phẩm và tiêu đề kinh theo config.py; chuẩn hóa chính tả toàn dân 'Sát Sinh' (không dùng phương ngữ dạng cũ của 'sinh'), sửa tên phẩm 22 từ 'Ô Uế' về đúng Pāli Parisāvagga ('Hội Chúng'), sửa tên phẩm 23 từ 'Diệu Hạnh' về đúng Pāli Duccaritavagga ('Ác Hạnh') và tẩy ký tự cổ U+00D0 'Đ' thành 'Đ'. |
| `an4.213:1.1` | *“Catūhi, bhikkhave, dhammehi samannāgato yathābhataṁ nikkhitto evaṁ niraye.* | như vậy tương xứng bị rơi vào địa ngục / được sinh lên cõi Trời | “Này các Tỷ-kheo, người thành tựu bốn pháp thì như thể bị mang đến đặt xuống địa ngục. | Kế thừa chính xác câu công thức từ tm_matches.json (đồng thời loại bỏ phương ngữ dạng cũ của 'sinh' trong bản HTMC) và giữ nguyên cấu trúc thành ngữ yathābhataṁ nikkhitto evaṁ của nguyên bản Pāli. |
| `an4.213:1.3` | *Kāyaduccaritena, vacīduccaritena, manoduccaritena, akataññutā akataveditā—* | thân làm ác, với lời nói ác, với ý nghĩ ác, với không biết ơn, không biết trả ơn | Ác hạnh về thân, ác hạnh về lời nói, ác hạnh về ý, không biết ơn và không nhớ ơn — | Dịch sát thuật ngữ duccarita ('ác hạnh') xuyên suốt phẩm 22–23 và bám sát gốc từ akataññutā/akataveditā (√ñā biết + √vid nhớ/ghi nhận ân nghĩa) nhất quán ở an4.213 và an4.223. |

### AN 4.214 — Kinh Sát Sinh (*Pāṇātipātīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.214:1.1` | *…pe… Pāṇātipātī hoti, adinnādāyī hoti, kāmesumicchācārī hoti, musāvādī hoti …pe… pāṇātipātā ...* | Sát sinh, lấy của không cho, tà hạnh trong các dục, nói láo; từ bỏ sát sinh... | … Sát sinh, lấy của không cho, tà hạnh trong các dục, nói dối … từ bỏ sát sinh, từ bỏ lấy của không cho, từ bỏ tà hạnh tro... | Chuẩn hóa 'sát sinh' (không dùng dạng cũ của 'sinh'), đổi khẩu ngữ 'nói láo' sang 'nói dối' nhất quán TM, và bảo toàn dấu lược …pe… đúng theo bản Mahāsaṅgīti (áp dụng tương tự cho an4.224:1.1). |

### AN 4.217 — Kinh Lối Nói Thứ Nhất (*Paṭhamavohārapathasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.217:1.1` | *…pe… Adiṭṭhe diṭṭhavādī hoti, asute sutavādī hoti, amute mutavādī hoti, aviññāte viññātavādī...* | không thấy nói thấy, không nghe nói nghe, không cảm giác nói có cảm giác, không thức tri nói có thức tri | … Không thấy mà nói là thấy, không nghe mà nói là nghe, không cảm nhận mà nói là cảm nhận, không thức tri mà nói là thức t... | Dùng 'cảm nhận' cho muta (đồng bộ an4_b05 an4.23–24 và an4_b31 an4.183) nhằm tránh nhầm lẫn với vedanā ('cảm thọ'), áp dụng thống nhất cho an4.217–218 và an4.227–228. |

### AN 4.219 — Kinh Không Biết Hổ Thẹn (*Ahirikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.219:1.1` | *…pe… Assaddho hoti, dussīlo hoti, ahiriko hoti, anottappī hoti …pe… saddho hoti, sīlavā hoti...* | không có lòng tin, với ác giới, với không xấu hổ, với không sợ hãi / lòng tin, có giới, xấu hổ, sợ hãi | … Không có lòng tin, ác giới, không biết hổ thẹn, không biết sợ tội lỗi … có lòng tin, có giới, biết hổ thẹn, biết sợ tội ... | Đồng bộ hiri ('biết hổ thẹn') với tiêu đề Kinh Không Biết Hổ Thẹn và ottappa ('biết sợ tội lỗi') với an4_b03 an4.11–12 để phân biệt rõ đối tượng ghê sợ là tội lỗi (áp dụng nhất quán ở an4.229). |

### AN 4.220 — Kinh Ác Giới (*Dussīlasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.220:2.6` | *Parisasobhaṇavaggo dutiyo.* | (HTMC lược câu kết phẩm này) | Phẩm Làm Trang Nghiêm Hội Chúng, thứ hai. | Khác biệt nội tại trong nguyên bản Mahāsaṅgīti: dòng tiêu đề :0.2 ghi '22. Parisāvagga' (Phẩm Hội Chúng), nhưng dòng kết phẩm :2.6 lại ghi 'Parisasobhaṇavaggo dutiyo.' Dịch trung thực theo đúng chữ MS ở :2.6 ('Phẩm Làm Trang Nghiêm Hội Chúng, thứ hai.') và giữ :0.2 chuẩn config.py. |
| `an4.220:3.1` | *Parisā diṭṭhi akataññutā,* | (HTMC lược kệ tóm tắt Uddāna) | Hội chúng, kiến, vô ơn, | Khôi phục trọn kệ Uddāna kết Phẩm 22 đếm đủ 10 kinh (4.211–4.220). Lưu ý tránh bẫy đồng âm NCPED ở 'vuttā' (ở đây là quá khứ phân từ của √vac 'đã được thuyết', không phải vutta 'đã gieo/cạo'); 'duppaññena' chỉ an4.220 (MS đặt tên Dussīlasutta). |

### AN 4.221 — Kinh Ác Hạnh (*Duccaritasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.221:1.1` | *“Cattārimāni, bhikkhave, vacīduccaritāni.* | Tên file/bài HTMC: 4.221. Diệu Hạnh; 'nói láo, nói hai lưỡi... nói lời thông tuệ' | “Này các Tỷ-kheo, có bốn ác hạnh về lời nói này. | Nguyên bản MS là vacīduccaritāni (bốn ác hạnh về lời nói) đối xứng vacīsucaritāni (bốn thiện hạnh về lời nói), không phải 'Diệu Hạnh' như tên file HTMC; kế thừa TM cho 1.1/1.3/1.8 và đồng bộ mantavācā ('nói lời chín chắn') với an4_b25 an4.149. |

### AN 4.222 — Kinh Kiến (*Diṭṭhisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.222:1.1` | *“Catūhi, bhikkhave, dhammehi samannāgato bālo abyatto asappuriso khataṁ upahataṁ attānaṁ par...* | kẻ ngu si, không thông minh, không phải Chân nhân, tự mình xử sự như một kẻ mất gốc, không có sinh khí, có tội, bị các người trí quở trách, và tạo nhiều vô phước | “Này các Tỷ-kheo, thành tựu bốn pháp, kẻ ngu, không thông hiểu, không phải bậc chân nhân, tự giữ mình trong tình trạng bị ... | Đồng bộ chính xác câu công thức đã khóa ở an4_b01 (an4.3:1.1, 1.7, 2.1, 2.7), sửa nghĩa 'không có sinh khí' chưa sát của HTMC cho upahata ('bị thương tổn') và khôi phục câu kết 2.4 bị HTMC lược. |

### AN 4.223 — Kinh Vô Ơn (*Akataññutāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.223:1.4` | *imehi …pe… kāyasucaritena, vacīsucaritena, manosucaritena kataññutākataveditā …pe….* | (HTMC lược ngoặc kép ở chuỗi peyyāla 4.223–4.230) | với những pháp này … thiện hạnh về thân, thiện hạnh về lời nói, thiện hạnh về ý, biết ơn và nhớ ơn …” | Nguyên bản MS mở ngoặc kép tại an4.223:1.1 và đóng tại an4.230:1.2 xuyên suốt chuỗi peyyāla 8 bài. Để từng bài kinh độc lập đều cân bằng ngoặc kép diff=0/0 (đồng bộ tiền lệ an4_b23 an4.126), đóng '”' ở cuối an4.223:1.4 và mở '“' ở đầu an4.230:1.1. |

### AN 4.225 — Kinh Con Đường Thứ Nhất (*Paṭhamamaggasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.225:1.1` | *…pe… Micchādiṭṭhiko hoti, micchāsaṅkappo hoti, micchāvāco hoti, micchākammanto hoti …pe… sam...* | HTMC in lặp cả 8 chi phần Bát Chánh Đạo ở CẢ bài 4.225 lẫn bài 4.226 | … Có tà kiến, có tà tư duy, có tà ngữ, có tà nghiệp … có chánh kiến, có chánh tư duy, có chánh ngữ, có chánh nghiệp … | Sửa lỗi gộp/trùng lặp dữ liệu số hóa của bản HTMC tại an4.225 và an4.226, bám sát 100% nguyên bản Mahāsaṅgīti. |

### AN 4.231 — Kinh Các Thi Sĩ (*Kavisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.231:1.3` | *Cintākavi, sutakavi, atthakavi, paṭibhānakavi—* | Thi nhân có tưởng tượng, thi nhân theo truyền thống, thi nhân có lý luận, thi nhân có biện tài | Thi sĩ do suy tư, thi sĩ do nghe học, thi sĩ về nghĩa lý, thi sĩ ứng biến tức thời — | Đổi 'thi sĩ chuyên về nghĩa lý, thi sĩ ứng khẩu tức thời' → 'thi sĩ về nghĩa lý, thi sĩ ứng biến tức thời' (F07 ACCEPTED). |
| `an4.231:1.6` | *Duccaritavaggo tatiyo.* | (HTMC lược câu kết phẩm và kệ Uddāna) | Phẩm Ác Hạnh, thứ ba. | Khôi phục dòng kết Phẩm 23 (khớp :0.2 '23. Phẩm Ác Hạnh') và trọn kệ Uddāna đếm đủ 11 kinh (4.221–4.231). |

### AN 4.232 — Kinh Tóm Tắt (*Saṅkhittasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.232:1.1` | *“Cattārimāni, bhikkhave, kammāni mayā sayaṁ abhiññā sacchikatvā paveditāni.* | đã được Ta chứng ngộ với thắng trí và thuyết giảng / an4.233: 'nghiệp đưa đến đoạn diệt', lược 'này các Tỷ-kheo' | “Này các Tỷ-kheo, có bốn loại nghiệp này đã được Ta tự mình chứng ngộ bằng thắng trí và tuyên bố. | Khôi phục chữ 'sayaṁ' ('tự mình') bị HTMC lược ở 4.232–4.233, khôi phục danh từ 'nghiệp' trong 'kammakkhayāya' ('đoạn diệt nghiệp') bị HTMC đánh rơi ở an4.233 TTC 1 và 5, và phục hồi đầy đủ đại từ gọi 'này các Tỷ-kheo' (bhikkhave) ở an4.233:1.3–1.6. |

### AN 4.233 — Kinh Giải Rộng (*Vitthārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.233:2.4` | *Tamenaṁ sabyābajjhaṁ lokaṁ upapannaṁ samānaṁ sabyābajjhā phassā phusanti.* | các cảm xúc có tổn hại được cảm xúc. Người ấy được cảm xúc với những cảm xúc có tổn hại, nên cảm thọ những cảm thọ có tổn hại / chư Thiên ở Biến Tịnh Thiên | Khi người ấy đã tái sinh vào thế giới có tổn hại, các xúc có tổn hại xúc chạm người ấy. | Chốt chặn từ điển khóa cứng v1.1.0: sửa lỗi nghiêm trọng của HTMC dịch 'phassa' là 'cảm xúc' thành 'xúc' / 'xúc chạm'; kế thừa TM cho 2.3–2.4, 3.3–3.4, 4.3–4.4; chuẩn hóa dạng cũ của 'sinh' thành 'tái sinh' và 'chư Thiên cõi Biến Tịnh' đồng bộ an4_b23 an4.125. |
| `an4.233:4.5` | *So sabyābajjhehipi abyābajjhehipi phassehi phuṭṭho samāno sabyābajjhampi abyābajjhampi vedan...* | *(không trích riêng)* | Khi các xúc vừa có tổn hại vừa không có tổn hại xúc chạm mình, người ấy thọ nhận cảm thọ vừa có tổn hại vừa không có tổn h... | Đổi 'xúc chạm, người ấy thọ nhận' → 'xúc chạm mình, người ấy thọ nhận' (F09 MODIFIED). |
| `an4.233:5.2` | *Tatra, bhikkhave, yamidaṁ kammaṁ kaṇhaṁ kaṇhavipākaṁ tassa pahānāya yā cetanā, yamidaṁ kamma...* | phàm có tư tâm sở nào để đoạn tận nghiệp đen quả đen này... | Trong đó, này các Tỷ-kheo, tư tâm sở nào nhằm đoạn trừ nghiệp đen quả đen ấy, tư tâm sở nào nhằm đoạn trừ nghiệp trắng quả... | Giữ thuật ngữ 'tư tâm sở' cho cetanā (đồng bộ Phẩm 18 Sañcetaniyavagga) và diễn đạt chuẩn xác mệnh đề tương quan yamidaṁ ... tassa pahānāya yā cetanā. |

### AN 4.234 — Kinh Soṇakāyana (*Soṇakāyanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.234:0.3` | *Soṇakāyanasutta* | 4.234. Sonakàyana / Bà-la-môn Sikha Moggallàna | Kinh Soṇakāyana | Bảo toàn chính xác dấu phụ nguyên bản Mahāsaṅgīti (Soṇakāyana, Sikhāmoggallāna) thay vì lược dấu retroflex ṇ và gõ nhầm dấu huyền à thay cho trường âm ā. |
| `an4.234:1.1` | *Atha kho sikhāmoggallāno brāhmaṇo yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavatā saddhi...* | Rồi Bà-la-môn Sikha Moggallàna đi đến Thế Tôn; sau khi đến, nói lên với Thế Tôn những lời chào đón hỏi thăm | Rồi Bà-la-môn Sikhāmoggallāna đi đến chỗ Thế Tôn; sau khi đến, chào hỏi thân hữu với Thế Tôn. | Sửa 'nói lời thăm hỏi xã giao' (T1) sang 'chào hỏi thân hữu' theo sắc thái saṁ + √mud và tiền lệ AN 4 (an4.100, an4.174, an4.175, an4.179, an4.184); bảo toàn dấu phụ Sikhāmoggallāna (R1-04 MODIFIED). |
| `an4.234:1.2` | *Sammodanīyaṁ kathaṁ sāraṇīyaṁ vītisāretvā ekamantaṁ nisīdi. Ekamantaṁ nisinno kho sikhāmogga...* | thưa với Thế Tôn: —Thưa Tôn giả Gotama... có đến con, và sau khi đến nói với con như sau | Sau khi trao đổi những lời chào hỏi thân thiện, đáng ghi nhớ, ông ngồi xuống một bên. Ngồi xuống một bên, Bà-la-môn Sikhām... | Bà-la-môn Sikhāmoggallāna gọi Đức Phật bằng đại từ bho gotama (không phải bhante), nên chuyển sang 'nói với Thế Tôn' và đại từ 'tôi' cho nhất quán ngữ cảnh. |
| `an4.234:2.2` | *‘samaṇo gotamo sabbakammānaṁ akiriyaṁ paññapeti, sabbakammānaṁ kho pana akiriyaṁ paññapento ...* | “Sa-môn Gotama chủ trương tất cả nghiệp đều không có kết quả. Chủ trương tất cả nghiệp đều không có kết quả, vị ấy nói đến sự đoạn diệt của thế giới, | ‘Sa-môn Gotama chủ trương sự vô tác của tất cả các nghiệp; và khi chủ trương sự vô tác của tất cả các nghiệp, vị ấy nói đế... | Thay cụm 'sự không hành động đối với tất cả các nghiệp' (T1) bằng 'sự vô tác của tất cả các nghiệp' để bảo toàn quan hệ sở hữu cách '-ānaṁ' và sắc thái học thuyết akiriyavāda đối chiếu dn2:18.1 (R1-01 ACCEPTED). |
| `an4.234:2.3` | *kammasaccāyaṁ, bho, loko kammasamārambhaṭṭhāyī”ti.* | nhưng thế giới này thiệt là có do nghiệp tác thành thế giới và được tồn tại do tác động của nghiệp”. | thưa Tôn giả, thế giới này có thực tại là nghiệp và tồn tại nhờ sự khởi tác nghiệp.” | Chỉnh 'có thật nhờ nghiệp' (T1) thành 'có thực tại là nghiệp' sát nghĩa từ ghép bahubbīhi 'kammasaccāyaṁ [loko]', tránh nhân hóa 'loko'; bảo toàn hô ngữ 'bho' và bỏ phương ngữ 'thiệt' (R1-05 MODIFIED). |
| `an4.234:3.1` | *“Dassanampi kho ahaṁ, brāhmaṇa, soṇakāyanassa māṇavassa nābhijānāmi;* | Ta chưa từng thấy thanh niên Sonakàyana. Từ đâu lại có câu chuyện như vậy? ... (Hoàn toàn giống như kinh 232) | “Này Bà-la-môn, ngay cả việc thấy mặt thanh niên Soṇakāyana, Ta cũng không nhớ, | Sát nghĩa nābhijānāmi ('không nhớ') hơn 'chưa từng thấy'; khôi phục trọn phần giải rộng bốn nghiệp (:3.3–:7.4) bị bản HTMC lược tắt, đồng thời sửa lỗi dịch phassa thành 'xúc' thay vì 'cảm xúc', 'chúng sinh' thay vì dạng cũ của 'sinh', 'tư tâm sở' cho cetanā và giữ nguyên đại từ gọi 'này Bà-la-môn'. |

### AN 4.235 — Kinh Các Học Pháp Thứ Nhất (*Paṭhamasikkhāpadasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.235:0.3` | *Paṭhamasikkhāpadasutta* | 4.235. Các Học Pháp ([TTC 1]–[TTC 5] của 4.235 ghép nối luôn [TTC 6]–[TTC 10] của 4.236) | Kinh Các Học Pháp Thứ Nhất | Sửa lỗi trùng ghép nghiêm trọng trong dữ liệu SuttaCentral HTMC khi gộp cả nội dung AN 4.236 vào cuối AN 4.235. |
| `an4.235:1.8` | *Idha, bhikkhave, ekacco pāṇātipātī hoti, adinnādāyī hoti, kāmesumicchācārī hoti, musāvādī ho...* | sát sinh, lấy của không cho, có tà hạnh trong các dục, nói láo, đắm say rượu men, rượu nấu | Ở đây, này các Tỷ-kheo, có người sát sinh, lấy của không cho, tà hạnh trong các dục, nói dối, uống rượu men, rượu nấu, các... | Chuẩn hóa chính tả toàn dân 'sát sinh' (cấm dạng cũ của 'sinh'), đổi khẩu ngữ 'nói láo' thành 'nói dối', và khôi phục trọn nghĩa pamādaṭṭhāyī ('các chất say gây buông lung') bị HTMC lược ở cả :1.8 và :2.2. |
| `an4.235:4.2` | *Tatra, bhikkhave, yamidaṁ kammaṁ kaṇhaṁ kaṇhavipākaṁ …pe… idaṁ vuccati, bhikkhave, kammaṁ ak...* | Tại đấy, này các Tỷ-kheo, phàm có nghiệp đen quả đen này … (như kinh 232.5). | Trong đó, này các Tỷ-kheo, nghiệp đen quả đen nào … này các Tỷ-kheo, đây gọi là nghiệp không đen không trắng quả không đen... | Khôi phục đại từ quan hệ 'yaṁ' ('nào') bị lược trong 'yamidaṁ kammaṁ kaṇhaṁ kaṇhavipākaṁ …pe…', bỏ 'ở đây' để không lặp 'tatra' (R1-07 MODIFIED). |

### AN 4.236 — Kinh Các Học Pháp Thứ Hai (*Dutiyasikkhāpadasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.236:0.3` | *Dutiyasikkhāpadasutta* | 4.236. Các Học Pháp ([TTC 1]–[TTC 5] lặp lại toàn bộ 4.235 rồi mới tới [TTC 6]–[TTC 10]; [TTC 8] gõ nhầm 'nghiệp quả trắng quả trắng') | Kinh Các Học Pháp Thứ Hai | Tách đúng cấu trúc nguyên bản MS AN 4.236, loại bỏ phần lặp lại AN 4.235 và sửa lỗi đánh máy 'nghiệp quả trắng quả trắng' tại [TTC 8] trong bản HTMC. |
| `an4.236:3.2` | *Idha, bhikkhave, ekacco pāṇātipātā paṭivirato hoti, adinnādānā paṭivirato hoti, kāmesumicchā...* | từ bỏ sát sinh... nói láo, từ bỏ nói hai lưỡi, từ bỏ lời thô ác, từ bỏ nói lời phù phiếm, từ bỏ tham, từ bỏ sân, có chánh kiến | Ở đây, này các Tỷ-kheo, có người từ bỏ sát sinh, từ bỏ lấy của không cho, từ bỏ tà hạnh trong các dục, từ bỏ nói dối, từ b... | Nguyên bản MS dùng tính từ anabhijjhālu hoti và abyāpannacitto hoti chứ không lặp lại paṭivirato ('từ bỏ'); đồng thời chuẩn hóa 'sát sinh', 'nói dối', 'nói lời chia rẽ' (khớp :2.2 'chia rẽ Tăng' và an4_b40). |
| `an4.236:5.2` | *Tatra, bhikkhave, yamidaṁ kammaṁ kaṇhaṁ kaṇhavipākaṁ …pe… idaṁ vuccati, bhikkhave, kammaṁ ak...* | Tại đấy, này các Tỷ-kheo, phàm có tư tâm sở nào để đoạn tận nghiệp đen quả đen này … (như kinh 232.5). | Trong đó, này các Tỷ-kheo, nghiệp đen quả đen nào … này các Tỷ-kheo, đây gọi là nghiệp không đen không trắng quả không đen... | Đồng bộ với an4.235:4.2, khôi phục đại từ quan hệ 'yaṁ' ('nào') sát MS 'yamidaṁ kammaṁ kaṇhaṁ kaṇhavipākaṁ …pe…' và loại bỏ phần tự chèn 'tư tâm sở nào để đoạn tận' của HTMC (R1-08 MODIFIED). |

### AN 4.237 — Kinh Thánh Đạo (*Ariyamaggasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.237:0.3` | *Ariyamaggasutta* | 4.237. Thánh Đạo / Đây là chánh tri kiến … chánh định. / nghiệp đưa đến đoạn diệt. (lược câu kết) | Kinh Thánh Đạo | Tẩy ký tự cổ U+00D0 'Đ' thành 'Đ', khóa cứng 'chánh kiến' (sammādiṭṭhi) và bỏ chữ thêm 'Đây là' không có trong MS, khôi phục danh từ 'nghiệp' trong kammakkhayāya ở :5.1 và câu kết :5.4 bị HTMC lược. |

### AN 4.238 — Kinh Giác Chi (*Bojjhaṅgasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.238:4.3` | *idaṁ vuccati, bhikkhave, kammaṁ akaṇhaasukkaṁ akaṇhaasukkavipākaṁ kammakkhayāya saṁvattati.* | nghiệp đưa đến nghiệp đoạn diệt. / đã được Ta chứng ngộ với thắng trí và tuyên thuyết. | này các Tỷ-kheo, đây gọi là nghiệp không đen không trắng quả không đen không trắng, đưa đến đoạn diệt nghiệp. | Khôi phục chữ sayaṁ ('tự mình') bị HTMC lược trong :4.4, sửa cách diễn đạt lặp từ 'nghiệp đưa đến nghiệp đoạn diệt' theo chuẩn TM. |

### AN 4.239 — Kinh Đáng Quở Trách (*Sāvajjasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.239:1.3` | *Sāvajjena kāyakammena, sāvajjena vacīkammena, sāvajjena manokammena, sāvajjāya diṭṭhiyā—* | Với thân nghiệp có tội, với ngữ nghiệp có tội, với ý nghiệp có tội, với kiến có tội / được sinh lên cõi Trời... với khẩu nghiệp không có tội | Thân nghiệp đáng quở trách, khẩu nghiệp đáng quở trách, ý nghiệp đáng quở trách, quan điểm đáng quở trách — | Thống nhất dịch vacīkamma là 'khẩu nghiệp' ở cả :1.3 và :2.3 (HTMC lệch ngữ/khẩu), dịch sāvajja/anavajja khớp tiêu đề 'Kinh Đáng Quở Trách', dịch diṭṭhi trung tính là 'quan điểm', bỏ phương ngữ dạng cũ của 'sinh' và bám sát thành ngữ yathābhataṁ nikkhitto evaṁ. |

### AN 4.240 — Kinh Không Tổn Hại (*Abyābajjhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.240:0.3` | *Abyābajjhasutta* | 4.240. Có Hại / được sinh lên cõi Trời | Kinh Không Tổn Hại | Sửa tiêu đề bản HTMC ('Có Hại') về đúng tên kinh nguyên bản MS Abyābajjhasutta ('Kinh Không Tổn Hại'), chuẩn hóa chính tả dạng cũ của 'sinh' và đồng bộ thành ngữ yathābhataṁ nikkhitto evaṁ cùng thuật ngữ 'quan điểm' cho diṭṭhi. |

### AN 4.241 — Kinh Sa-môn (*Samaṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.241:1.2` | *suññā parappavādā samaṇehi aññehī’ti—* | còn ngoại đạo khác không có Sa-môn. | các luận thuyết khác đều vắng bóng những vị Sa-môn khác’ — | Sửa lỗi ngữ pháp 'trống không những vị Sa-môn khác' (T1) sang 'vắng bóng những vị Sa-môn khác' theo công cụ cách ly tách đi kèm 'suññā', đồng bộ dn16:5.27.14 và mn11:2.2, 3.4, giữ 'luận thuyết' và đủ 'khác' (R1-02 MODIFIED). |
| `an4.241:3.2` | *Idha, bhikkhave, bhikkhu tiṇṇaṁ saṁyojanānaṁ parikkhayā rāgadosamohānaṁ tanuttā sakadāgāmī h...* | Các Tỷ-kheo do đoạn diệt ba kiết sử, do làm cho nhẹ bớt tham và sân, là bậc Nhất Lai | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo do đoạn tận ba kiết sử, do tham, sân và si trở nên mỏng nhẹ, là bậc Nhất lai, chỉ trở l... | Khôi phục thành tố 'si' (moha) bị bản HTMC đánh rơi nghiêm trọng trong cụm rāgadosamohānaṁ tanuttā, và sửa lỗi số nhiều/viết hoa 'Các Tỷ-kheo' về số ít bhikkhu ('vị Tỷ-kheo'). |
| `an4.241:4.2` | *Idha, bhikkhave, bhikkhu pañcannaṁ orambhāgiyānaṁ saṁyojanānaṁ parikkhayā opapātiko hoti tat...* | được hóa sinh tại đấy, chứng Niết-bàn | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo do đoạn tận năm hạ phần kiết sử, được hóa sinh, tại đó nhập Niết-bàn, không còn phải tr... | Chuẩn hóa chính tả toàn dân 'hóa sinh' (cấm dạng cũ của 'sinh') và kế thừa chuẩn TM cho parinibbāyī ('nhập Niết-bàn'). |
| `an4.241:5.2` | *Idha, bhikkhave, bhikkhu āsavānaṁ khayā anāsavaṁ cetovimuttiṁ paññāvimuttiṁ diṭṭheva dhamme ...* | chứng ngộ, chứng đạt và an trú tâm giải thoát, tuệ giải thoát. | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo do sự đoạn tận các lậu hoặc, tự mình với thắng trí chứng ngộ, chứng đạt và an trú vô lậ... | Khôi phục tính từ anāsavaṁ ('vô lậu') bị bản HTMC đánh rơi và đặt đúng vị trí trạng ngữ diṭṭheva dhamme ('ngay trong hiện tại') theo TM. |
| `an4.241:6.2` | *suññā parappavādā samaṇebhi aññehī’ti—* | còn ngoại đạo khác không có Sa-môn. | các luận thuyết khác đều vắng bóng những vị Sa-môn khác’ — | Đồng bộ tuyệt đối với an4.241:1.2 cho dạng công cụ cách số nhiều cổ 'samaṇebhi aññehī' của MS (R1-03 MODIFIED). |

### AN 4.242 — Kinh Lợi Ích Nhờ Bậc Chân Nhân (*Sappurisānisaṁsasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.242:1.3` | *Ariyena sīlena vaḍḍhati, ariyena samādhinā vaḍḍhati, ariyāya paññāya vaḍḍhati, ariyāya vimut...* | chờ đợi là bốn lợi ích... Lớn mạnh nhờ Thánh giới, lớn mạnh nhờ Thánh định, lớn mạnh nhờ Thánh trí tuệ, lớn mạnh nhờ Thánh giải thoát. | Tăng trưởng về Thánh giới, tăng trưởng về Thánh định, tăng trưởng về Thánh tuệ, tăng trưởng về Thánh giải thoát — | Diễn đạt tự nhiên pāṭikaṅkhā ('đáng mong đợi') và dịch chuẩn cách cụ chỉ phương diện tăng trưởng (ariyena sīlena vaḍḍhati = 'tăng trưởng về Thánh giới'), thay vì diễn sai thành quan hệ nguyên nhân ('nhờ'). |
| `an4.242:2.0` | *Tassuddānaṁ* | (HTMC lược câu kết phẩm và kệ tóm tắt Uddāna) | Kệ tóm tắt phẩm này: | Khôi phục đầy đủ dòng kết Phẩm 24 (:1.6) và kệ tóm tắt Uddāna (:2.0–:2.4) bao quát đủ 11 kinh (4.232–4.242), bảo toàn dấu phụ MS Soṇakāyana. |

### AN 4.243 — Kinh Kẻ Chia Rẽ Tăng (*Saṅghabhedakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.243:0.3` | *Saṅghabhedakasutta* | 4.243. Phạm Tội (1) | Kinh Kẻ Chia Rẽ Tăng | Bám đúng tên bài kinh Pāli MS Saṅghabhedakasutta (bản HTMC đặt trùng nhóm tên Phạm Tội). |
| `an4.243:1.5` | *Āyasmato, bhante, anuruddhassa bāhiyo nāma saddhivihāriko kevalakappaṁ saṅghabhedāya ṭhito.* | Bàhiya, vị đồng trú với Tôn giả Anuruddha hoàn toàn đứng về phía hòa hợp tăng. | Bạch Thế Tôn, vị đồng trú tên là Bāhiya của Tôn giả Anuruddha hoàn toàn kiên quyết hướng đến việc phá hòa hợp Tăng. | Lỗi đảo ngược nghĩa nghiêm trọng ở HTMC: Pāli 'kevalakappaṁ saṅghabhedāya ṭhito' là kiên quyết hướng đến phá hòa hợp Tăng (saṅghabheda), không phải hòa hợp Tăng; đồng thời bổ sung 'bhante' và chuẩn hóa chính tả Pāli 'Bāhiya'. |
| `an4.243:1.6` | *Tatrāyasmā anuruddho na ekavācikampi bhaṇitabbaṁ maññatī”ti.* | Do vậy, Tôn giả Anuruddha nghĩ rằng không nên nói một lời nào. | Về việc đó, Tôn giả Anuruddha không nghĩ mình cần nói dù chỉ một lời.” | Hiệu đính 'tatra' (về việc đó, không phải quan hệ nhân quả 'do vậy') và 'na ekavācikampi bhaṇitabbaṁ maññati' (không nghĩ mình cần nói dù chỉ một lời). |
| `an4.243:2.2` | *Nanu, ānanda, yāni kānici adhikaraṇāni uppajjanti, sabbāni tāni tumhe ceva vūpasametha sārip...* | Phải chăng, này Ananda, khi nào có vấn đề tranh chấp gì khởi lên, chính hai Thầy Sàriputta và Moggallàna làm chấm dứt tất cả tranh chấp ấy? | Này Ānanda, há chẳng phải bất kỳ vụ tranh chấp nào phát sinh, tất cả những vụ ấy đều do các thầy cùng với Xá-lợi-phất và M... | HTMC bỏ sót đại từ 'tumhe ceva' (chính các thầy cùng với) và dùng dấu huyền sai trên tên Pāli; đồng thời chuẩn hóa nhân danh quen thuộc theo Hiến pháp v1.1.0-LOCKED. |
| `an4.243:3.1` | *Cattārome, ānanda, atthavase sampassamāno pāpabhikkhu saṅghabhedena nandati.* | Này Ananda, do thấy bốn lợi ích này, kẻ ác Tỷ-kheo thích thú với phá hòa hợp Tăng. | Này Ānanda, do thấy bốn lý do này mà ác Tỷ-kheo vui thích với việc phá hòa hợp Tăng. | Theo ngữ cảnh và NCPED, 'atthavasa' chỉ lý do/động cơ vụ lợi của kẻ xấu chứ không phải lợi ích chân chánh; chuẩn hóa dấu 'Ānanda'. |
| `an4.243:3.3` | *Idhānanda, pāpabhikkhu dussīlo hoti pāpadhammo asuci saṅkassarasamācāro paṭicchannakammanto ...* | một đống rác dơ bẩn. | Ở đây, này Ānanda, ác Tỷ-kheo là kẻ ác giới, có bản chất xấu ác, bất tịnh, hành vi đáng nghi ngờ, việc làm che giấu, không... | R1-03 ACCEPTED: bỏ từ so sánh 'như' không có trong Pāli 'kasambujāto' (ẩn dụ trực tiếp). |
| `an4.243:3.6` | *dussīlo pāpadhammo asuci saṅkassarasamācāro paṭicchannakammanto assamaṇo samaṇapaṭiñño abrah...* | “Nếu các Tỷ-kheo sẽ biết Ta là ác giới, theo ác pháp, không thanh tịnh … một đống rác dơ bẩn; nếu họ hòa hợp, họ sẽ làm hại ta; nếu họ chia rẽ, họ sẽ không làm hại được ta”. | là kẻ ác giới, có bản chất xấu ác, bất tịnh, hành vi đáng nghi ngờ, việc làm che giấu, không phải Sa-môn nhưng tự nhận là ... | R1-03 ACCEPTED: bỏ từ so sánh 'như' trong 'kasambujāto', đồng bộ với an4.243:3.3. |
| `an4.243:4.1` | *Puna caparaṁ, ānanda, pāpabhikkhu micchādiṭṭhiko hoti, antaggāhikāya diṭṭhiyā samannāgato.* | Lại nữa, này Ananda, Tỷ-kheo có tà kiến, thành tựu với chấp thủ biên kiến, | Lại nữa, này Ānanda, ác Tỷ-kheo có tà kiến, mang kiến chấp cực đoan. | Phục hồi 'pāpa-' trong 'pāpabhikkhu' bị HTMC bỏ sót và thống nhất cụm 'antaggāhikāya diṭṭhiyā samannāgato' theo an3.50:6.2. |
| `an4.243:4.4` | *micchādiṭṭhiko antaggāhikāya diṭṭhiyā samannāgatoti, samaggā maṁ santā nāsessanti;* | “Nếu các Tỷ-kheo sẽ biết Ta là có ác tri kiến, chấp thủ tri kiến; nếu họ hòa hợp, họ sẽ làm hại ta; | là kẻ có tà kiến, mang kiến chấp cực đoan — thì khi hòa hợp, họ sẽ trục xuất ta; | Khôi phục nghĩa 'antaggāhikā' (cực đoan) bị rơi rớt và sửa 'nāsessanti' từ 'làm hại ta' sang 'trục xuất ta'. |
| `an4.243:5.4` | *micchāājīvo micchāājīvena jīvikaṁ kappetīti, samaggā maṁ santā nāsessanti;* | nếu họ hòa hợp, họ sẽ làm hại ta; | là kẻ có tà mạng, nuôi sống bản thân bằng tà mạng — thì khi hòa hợp, họ sẽ trục xuất ta; | Sửa 'nāsessanti' từ 'làm hại ta' sang 'trục xuất ta' đúng thuật ngữ Luật tạng và nguyên văn Pāli. |
| `an4.243:6.4` | *lābhakāmo sakkārakāmo anavaññattikāmoti, samaggā maṁ santā na sakkarissanti na garuṁ karissa...* | nếu họ hòa hợp, họ sẽ làm hại ta; | là kẻ tham muốn lợi dưỡng, tham muốn cung kính, tham muốn không bị khinh thường — thì khi hòa hợp, họ sẽ không cung kính t... | Lỗi chép lặp nghiêm trọng ở HTMC: nguyên bản Pāli là 'na sakkarissanti na garuṁ karissanti na mānessanti na pūjessanti' (bốn động từ phủ định về sự cung kính/tôn trọng), không phải 'nāsessanti'. |
| `an4.243:6.5` | *vaggā pana maṁ sakkarissanti garuṁ karissanti mānessanti pūjessantī’ti.* | nếu họ chia rẽ, họ sẽ không làm hại được ta”. | còn khi chia rẽ, họ sẽ cung kính ta, tôn trọng ta, kính quý ta, cúng dường ta’. | Lỗi chép lặp nghiêm trọng ở HTMC: nguyên bản Pāli là 'sakkarissanti garuṁ karissanti mānessanti pūjessantī’ti', không phải 'na nāsessanti'. |

### AN 4.244 — Kinh Sợ Hãi Phạm Tội (*Āpattibhayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.244:1.4` | *‘ayaṁ te, deva, coro āgucārī.* | “Thưa Đại vương, đây là người ăn trộm, đây là người phạm tội. | ‘Tâu Đại vương, kẻ này là tên trộm cướp, kẻ phạm tội. | R1-04 ACCEPTED: thống nhất 'tên trộm cướp, kẻ phạm tội' với 1.3 và xưng hô 'Đại vương' với 1.5. |
| `an4.244:1.6` | *Tamenaṁ rājā evaṁ vadeyya:* | Vua ấy nói như sau: | Vua liền phán về người ấy như sau: | R1-05 ACCEPTED: bỏ chữ 'xử' tự thêm (gốc chỉ có 'vadeyya') và thống nhất đại từ 'người ấy'. |
| `an4.244:1.7` | *‘gacchatha, bho, imaṁ purisaṁ daḷhāya rajjuyā pacchābāhaṁ gāḷhabandhanaṁ bandhitvā khuramuṇḍ...* | “Các ông hãy đem người này, lấy dây thật chắc trói cánh tay người này thật chặt lại về phía sau. Cạo đầu người ấy đi, dắt người ấy đi xung quanh với một cái trống, có tiếng chát tai, đi từ đường này đến đường khác, từ ngã ba này đến ngã ba khác, dắt người ấy ra khỏi cửa thành phía Nam, và hãy chặt đầu người ấy tại thành phía Nam”. | ‘Này các ngươi, hãy đi, lấy dây bền chắc trói chặt hai tay người này ra sau lưng, cạo trọc đầu, đánh trống tiếng chát tai ... | R1-06 ACCEPTED: phục hồi động từ 'gacchatha' ('hãy đi') và thống nhất đại từ 'người này' trong cùng lời phán (giữ sửa 'siṅghāṭaka' = ngã tư và dấu '.’'). |
| `an4.244:1.8` | *Tamenaṁ rañño purisā daḷhāya rajjuyā pacchābāhaṁ gāḷhabandhanaṁ bandhitvā khuramuṇḍaṁ karitv...* | Những người của vua, lấy dây thật chắc trói cánh tay nó thật chặt lại về phía sau, cạo trọc đầu, dắt nó đi xung quanh với một cái trống, có tiếng chát tai, đi từ đường này đến đường khác, từ ngã ba này đến ngã ba khác, dắt người ấy ra khỏi cửa thành phía Nam, và hãy chặt đầu người ấy tại thành phía Nam. | Các thuộc hạ của nhà vua liền lấy dây bền chắc trói chặt hai tay người ấy ra sau lưng, cạo trọc đầu, đánh trống tiếng chát... | R1-06 ACCEPTED: thống nhất đại từ 'người ấy' thay 'hắn' ở cuối câu. |
| `an4.244:1.9` | *Tatraññatarassa thalaṭṭhassa purisassa evamassa:* | Tại đấy, có một người đứng một bên suy nghĩ như sau: | Tại đó, một người ngoài cuộc có thể nghĩ như sau: | R1-07 MODIFIED: làm rõ nghĩa ẩn dụ của 'thalaṭṭhassa purisassa' (người ngoài cuộc/đứng chỗ an toàn), tránh lặp 'đó'. |
| `an4.244:1.11` | *Yatra hi nāma rañño purisā daḷhāya rajjuyā pacchābāhaṁ gāḷhabandhanaṁ bandhitvā khuramuṇḍaṁ ...* | Vì rằng những người của vua lấy dây thật chắc trói cánh tay nó thật chặt lại về phía sau, cạo trọc đầu, dắt nó đi xung quanh với một cái trống, có tiếng chát tai, đi từ đường này đến đường khác, từ ngã ba này đến ngã ba khác, dắt người ấy ra khỏi cửa thành phía Nam, và hãy chặt đầu người ấy tại thành phía Nam. | Đến nỗi mà các thuộc hạ của nhà vua lấy dây bền chắc trói chặt hai tay người ấy ra sau lưng, cạo trọc đầu, đánh trống tiến... | R1-01 MODIFIED: chuyển 'Vì thế mà ... mới ...' thành 'Đến nỗi mà ...' đúng sắc thái cảm thán 'yatra hi nāma', không thêm 'phải', thống nhất 'người ấy'. |
| `an4.244:1.12` | *So vatassāhaṁ evarūpaṁ pāpakammaṁ na kareyyaṁ gārayhaṁ sīsacchejjan’ti.* | Chắc chắn ta chớ có làm nghiệp ác như vậy, đáng bị quở trách, đáng bị chém đầu”. | Ta quyết không làm một việc ác như vậy, đáng bị quở trách, đáng bị chém đầu.’ | R1-08 MODIFIED: thống nhất đặt dấu chấm trong dấu nháy đơn kết thúc câu thoại ('.’'). |
| `an4.244:1.14` | *Tassetaṁ pāṭikaṅkhaṁ—anāpanno vā pārājikaṁ dhammaṁ na āpajjissati, āpanno vā pārājikaṁ dhamm...* | nếu đã phạm tội, thời sẽ như pháp sám hối pháp ba-la-di. | thì điều này có thể trông đợi ở vị ấy — nếu chưa phạm tội Ba-la-di thì sẽ không phạm phải, còn nếu đã phạm tội Ba-la-di th... | Hiệu đính 'yathādhammaṁ paṭikarissati' thống nhất cả bốn nhóm tội là 'xử lý đúng pháp' (HTMC dịch không nhất quán: sám hối / phát lộ, riêng Ba-la-di không thể đơn thuần sám hối phục hồi). |
| `an4.244:2.2` | *‘ahaṁ, bhante, pāpakammaṁ akāsiṁ gārayhaṁ mosallaṁ, yena me āyasmanto attamanā honti taṁ kar...* | “Thưa quý vị, tôi đã làm một nghiệp ác đáng bị quở trách, đáng bị đánh hèo. Do vậy tôi xin đặt mình theo sở thích của quý vị”. | ‘Thưa chư vị, tôi đã làm một việc ác đáng bị quở trách, đáng bị đánh gậy; chư vị hài lòng cách nào thì tôi xin chịu theo c... | R1-08 MODIFIED: thống nhất đặt dấu chấm trong dấu nháy đơn kết thúc câu thoại ('.’'). |
| `an4.244:2.3` | *Tatraññatarassa thalaṭṭhassa purisassa evamassa:* | Rồi một người đứng một bên suy nghĩ như sau: | Tại đó, một người ngoài cuộc có thể nghĩ như sau: | R1-07 MODIFIED: làm rõ nghĩa 'thalaṭṭhassa purisassa' đồng bộ an4.244:1.9. |
| `an4.244:2.5` | *Yatra hi nāma kāḷavatthaṁ paridhāya kese pakiritvā musalaṁ khandhe āropetvā mahājanakāyaṁ up...* | Vì rằng, người ấy đã mang áo vải đen, xả bối tóc xuống, mang trên vai một cái hèo và đi đến trước đại chúng và nói như sau: | Đến nỗi mà người ấy mặc áo vải đen, xõa tung tóc, vác một cây gậy trên vai, đi đến trước đám đông lớn rồi nói như sau: | R1-01 MODIFIED: chuyển 'Vì thế mà ... mới ...' thành 'Đến nỗi mà ...' đúng sắc thái cảm thán 'yatra hi nāma', thống nhất 'người ấy'. |
| `an4.244:2.6` | *“ahaṁ, bhante, pāpakammaṁ akāsiṁ gārayhaṁ mosallaṁ, yena me āyasmanto attamanā honti taṁ kar...* | “Thưa quý vị, tôi đã làm một nghiệp ác đáng bị quở trách, đáng bị đánh hèo. Do vậy tôi xin đặt mình theo sở thích của quý vị”. | “Thưa chư vị, tôi đã làm một việc ác đáng bị quở trách, đáng bị đánh gậy; chư vị hài lòng cách nào thì tôi xin chịu theo c... | R1-08 MODIFIED: thống nhất đặt dấu chấm trong dấu nháy kép kết thúc câu thoại ('.”'). |
| `an4.244:2.7` | *So vatassāhaṁ evarūpaṁ pāpakammaṁ na kareyyaṁ gārayhaṁ mosallan’ti.* | Vậy chắc chắn ta chớ có làm nghiệp ác như vậy, đáng bị quở trách, đáng bị đánh hèo”. | Ta quyết không làm một việc ác như vậy, đáng bị quở trách, đáng bị đánh gậy.’ | R1-08 MODIFIED: thống nhất đặt dấu chấm trong dấu nháy đơn kết thúc câu thoại ('.’'). |
| `an4.244:3.1` | *Seyyathāpi, bhikkhave, puriso kāḷavatthaṁ paridhāya kese pakiritvā bhasmapuṭaṁ khandhe ārope...* | mang theo trên vai một bị đồ ăn và đi đến trước đại chúng và nói như sau: | Ví như, này các Tỷ-kheo, có người mặc áo vải đen, xõa tung tóc, vác một bọc tro trên vai, đi đến trước đám đông lớn rồi nó... | Lỗi dịch sai nghiêm trọng ở HTMC (lặp lại ở 3.1–3.9): 'bhasmapuṭaṁ' là bọc tro/bao tro (bhasma = tro, puṭa = bọc/bao), không phải 'bị đồ ăn'. |
| `an4.244:3.2` | *‘ahaṁ, bhante, pāpakammaṁ akāsiṁ gārayhaṁ bhasmapuṭaṁ.* | đáng bị hình phạt. | ‘Thưa chư vị, tôi đã làm một việc ác đáng bị quở trách, đáng bị mang bọc tro. | Hiệu đính 'gārayhaṁ bhasmapuṭaṁ' đúng nghĩa đen là đáng bị mang bọc tro (nhất quán từ 3.2 đến 3.9). |
| `an4.244:3.3` | *Yena me āyasmanto attamanā honti taṁ karomī’ti.* | Do vậy tôi xin đặt mình theo sở thích của quý vị”. | Chư vị hài lòng cách nào thì tôi xin chịu theo cách ấy.’ | R1-08 MODIFIED: thống nhất đặt dấu chấm trong dấu nháy đơn kết thúc câu thoại ('.’'), đính chính T1 thực tế vốn là '’.'. |
| `an4.244:3.4` | *Tatraññatarassa thalaṭṭhassa purisassa evamassa:* | Rồi một người đứng một bên suy nghĩ như sau: | Tại đó, một người ngoài cuộc có thể nghĩ như sau: | R1-07 MODIFIED: làm rõ nghĩa 'thalaṭṭhassa purisassa' đồng bộ an4.244:1.9. |
| `an4.244:3.6` | *Yatra hi nāma kāḷavatthaṁ paridhāya kese pakiritvā bhasmapuṭaṁ khandhe āropetvā mahājanakāya...* | Vì rằng người ấy đã mang áo vải đen, xả bối tóc xuống, mang theo trên vai một bị đồ ăn và đi đến trước đại chúng và nói như sau: | Đến nỗi mà người ấy mặc áo vải đen, xõa tung tóc, vác một bọc tro trên vai, đi đến trước đám đông lớn rồi nói như sau: | R1-01 MODIFIED: chuyển 'Vì thế mà ... mới ...' thành 'Đến nỗi mà ...' đúng sắc thái cảm thán 'yatra hi nāma', thống nhất 'người ấy' (giữ sửa 'bhasmapuṭa' = bọc tro). |
| `an4.244:3.8` | *yena me āyasmanto attamanā honti taṁ karomī”ti.* | Do vậy tôi xin đặt mình theo sở thích của quý vị”. | chư vị hài lòng cách nào thì tôi xin chịu theo cách ấy.” | R1-08 MODIFIED: thống nhất đặt dấu chấm trong dấu nháy kép kết thúc câu thoại ('.”'). |
| `an4.244:3.9` | *So vatassāhaṁ evarūpaṁ pāpakammaṁ na kareyyaṁ gārayhaṁ bhasmapuṭan’ti.* | Vậy chắc chắn ta chớ có làm nghiệp ác như vậy, đáng bị quở trách, đáng bị hình phạt”. | Ta quyết không làm một việc ác như vậy, đáng bị quở trách, đáng bị mang bọc tro.’ | R1-08 MODIFIED: thống nhất đặt dấu chấm trong dấu nháy đơn kết thúc câu thoại ('.’'). |
| `an4.244:3.10` | *Evamevaṁ kho, bhikkhave, yassa kassaci bhikkhussa vā bhikkhuniyā vā evaṁ tibbā bhayasaññā pa...* | trong những pháp pàcittiyà ba-dật-đề, | Cũng vậy, này các Tỷ-kheo, vị Tỷ-kheo hay Tỷ-kheo-ni nào thiết lập được tưởng sợ hãi sắc bén như vậy đối với các pháp tội ... | Loại bỏ chuỗi phiên âm trộn lẫn sai dấu 'pàcittiyà' và thống nhất thuật ngữ 'Ba-dật-đề' cùng động từ 'xử lý đúng pháp'. |
| `an4.244:4.3` | *Yena me āyasmanto attamanā honti taṁ karomī’ti.* | Do vậy tôi xin đặt mình theo sở thích của quý vị”. | Chư vị hài lòng cách nào thì tôi xin chịu theo cách ấy.’ | R1-08 MODIFIED: thống nhất đặt dấu chấm trong dấu nháy đơn kết thúc câu thoại ('.’'), đính chính T1 thực tế vốn là '’.'. |
| `an4.244:4.4` | *Tatraññatarassa thalaṭṭhassa purisassa evamassa:* | Rồi một người đứng một bên suy nghĩ như sau: | Tại đó, một người ngoài cuộc có thể nghĩ như sau: | R1-07 MODIFIED: làm rõ nghĩa 'thalaṭṭhassa purisassa' đồng bộ an4.244:1.9. |
| `an4.244:4.6` | *Yatra hi nāma kāḷavatthaṁ paridhāya kese pakiritvā mahājanakāyaṁ upasaṅkamitvā evaṁ vakkhati:* | Vì rằng người này mang áo vải đen, xả bối tóc xuống, đi đến trước đại chúng và nói như sau: | Đến nỗi mà người ấy mặc áo vải đen, xõa tung tóc, đi đến trước đám đông lớn rồi nói như sau: | R1-01 MODIFIED: chuyển 'Vì thế mà ... mới ...' thành 'Đến nỗi mà ...' đúng sắc thái cảm thán 'yatra hi nāma', thống nhất 'người ấy'. |
| `an4.244:4.8` | *yena me āyasmanto attamanā honti taṁ karomī”ti.* | Do vậy tôi xin đặt mình theo sở thích của quý vị”. | chư vị hài lòng cách nào thì tôi xin chịu theo cách ấy.” | R1-08 MODIFIED: thống nhất đặt dấu chấm trong dấu nháy kép kết thúc câu thoại ('.”'). |
| `an4.244:4.9` | *So vatassāhaṁ evarūpaṁ pāpakammaṁ na kareyyaṁ gārayhaṁ upavajjan’ti.* | Vậy chắc chắn ta chớ có làm nghiệp ác như vậy, đáng bị quở trách, đáng bị phê bình”. | Ta quyết không làm một việc ác như vậy, đáng bị quở trách, đáng bị khiển trách.’ | R1-08 MODIFIED: thống nhất đặt dấu chấm trong dấu nháy đơn kết thúc câu thoại ('.’'). |
| `an4.244:4.10` | *Evamevaṁ kho, bhikkhave, yassa kassaci bhikkhussa vā bhikkhuniyā vā evaṁ tibbā bhayasaññā pa...* | trong những pháp pàtidesaniya (cần phải phát lộ) | Cũng vậy, này các Tỷ-kheo, vị Tỷ-kheo hay Tỷ-kheo-ni nào thiết lập được tưởng sợ hãi sắc bén như vậy đối với các pháp tội ... | Sửa lỗi dấu Pāli 'pàtidesaniya' và thống nhất danh xưng Hán-Việt song hành với ba tội trên ('Ba-đề-xá-ni'). |

### AN 4.245 — Kinh Lợi Ích Của Học Pháp (*Sikkhānisaṁsasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.245:1.1` | *“Sikkhānisaṁsamidaṁ, bhikkhave, brahmacariyaṁ vussati paññuttaraṁ vimuttisāraṁ satādhipateyyaṁ.* | —Phạm hạnh này được sống, được lợi ích trong học tập, được trí tuệ vô thượng, được giải thoát kiên cố, được niệm tăng thượng. | “Này các Tỷ-kheo, đời sống Phạm hạnh này được sống với học pháp làm lợi ích, với trí tuệ làm tối thượng, với giải thoát là... | Phục hồi tiếng gọi 'bhikkhave' bị HTMC bỏ sót và chuẩn xác hóa các từ ghép: paññuttara (trí tuệ làm tối thượng, tránh nhầm 'anuttara'), vimuttisāra (cốt lõi, không phải 'kiên cố'), satādhipateyya (chủ đạo). |
| `an4.245:1.3` | *Idha, bhikkhave, mayā sāvakānaṁ ābhisamācārikā sikkhā paññattā appasannānaṁ pasādāya pasannā...* | các học pháp thắng hạnh được Ta đặt cho các đệ tử, để những ai ít lòng tin phát khởi lòng tin. | Ở đây, này các Tỷ-kheo, Ta đã chế định cho các đệ tử học pháp về oai nghi tế hạnh để người chưa có lòng tin sinh khởi lòng... | Sửa 'appasannānaṁ' (người chưa có lòng tin, không phải 'ít lòng tin'), bổ sung vế 'pasannānaṁ bhiyyobhāvāya' bị thiếu ở câu đầu, và thống nhất 'ābhisamācārikā sikkhā' theo mn69:4.7. |
| `an4.245:1.4` | *Yathā yathā, bhikkhave, mayā sāvakānaṁ ābhisamācārikā sikkhā paññattā appasannānaṁ pasādāya ...* | Vì rằng, này các Tỷ-kheo, các học pháp thắng hạnh được Ta chế đặt cho các đệ tử... Do vậy, một đệ tử sau khi chấp nhận và học tập trong các học pháp, đối với học pháp ấy là người sở hành không bị bể vụn, sở hành không cắt xén, sở hành không bị vết nhơ, sở hành không bị chấm đen. | Này các Tỷ-kheo, Ta đã chế định cho các đệ tử học pháp về oai nghi tế hạnh như thế nào để người chưa có lòng tin sinh khởi... | R1-09 ACCEPTED: thống nhất đại từ 'vị ấy' với an4.245:3.3, 4.3. |
| `an4.245:2.2` | *Yathā yathā, bhikkhave, mayā sāvakānaṁ ādibrahmacariyikā sikkhā paññattā sabbaso sammā dukkh...* | Vì rằng, này các Tỷ-kheo, các học pháp sở hành Phạm hạnh được Ta chế đặt cho các đệ tử, để chơn chánh đoạn diệt đau khổ một cách hoàn toàn. Do vậy, một đệ tử sau khi chấp nhận và học tập trong các học pháp, đối với học pháp ấy là người sở hành không bị bể vụn, sở hành không cắt xén, sở hành không bị vết nhơ, sở hành không bị chấm đen. | Này các Tỷ-kheo, Ta đã chế định cho các đệ tử học pháp căn bản của Phạm hạnh như thế nào để chấm dứt khổ đau một cách hoàn... | R1-09 ACCEPTED: thống nhất đại từ 'vị ấy' với an4.245:3.3, 4.3. |
| `an4.245:3.3` | *Yathā yathā, bhikkhave, mayā sāvakānaṁ dhammā desitā sabbaso sammā dukkhakkhayāya tathā tath...* | Do vậy các pháp ấy được trí tuệ quán sát một cách đồng đẳng. | Này các Tỷ-kheo, Ta đã thuyết giảng các pháp cho các đệ tử như thế nào để chấm dứt khổ đau một cách hoàn toàn và chân chán... | Hiệu đính 'samavekkhitā' (sam-ava-√ikkh = quán sát kỹ lưỡng, không phải 'đồng đẳng'); đồng thời chuẩn hóa chính tả 'chân chánh' thay cho 'chơn chánh'. |
| `an4.245:4.3` | *Yathā yathā, bhikkhave, mayā sāvakānaṁ dhammā desitā sabbaso sammā dukkhakkhayāya tathā tath...* | Do vậy các pháp ấy được khéo cảm xúc với giải thoát. | Này các Tỷ-kheo, Ta đã thuyết giảng các pháp cho các đệ tử như thế nào để chấm dứt khổ đau một cách hoàn toàn và chân chán... | Hiệu đính 'vimuttiyā phusitā honti' (chứng chạm/thể nghiệm bằng giải thoát) và tránh dùng từ 'cảm xúc' dễ nhầm thuật ngữ tâm lý. |
| `an4.245:5.2` | *‘Iti aparipūraṁ vā ābhisamācārikaṁ sikkhaṁ paripūressāmi, paripūraṁ vā ābhisamācārikaṁ sikkh...* | hay nếu học pháp thắng hạnh chưa được đầy đủ, Ta sẽ bổ sung thêm chỗ này chỗ kia với trí tuệ”. | ‘Như vậy, ta sẽ làm cho viên mãn học pháp về oai nghi tế hạnh chưa viên mãn, hoặc sẽ dùng trí tuệ nâng đỡ trong từng trườn... | Lỗi phủ định nghiêm trọng ở HTMC: nguyên bản Pāli là 'paripūraṁ vā' (đã viên mãn), không phải 'chưa được đầy đủ'; hiệu đính 'anuggahessāmi' thành 'nâng đỡ' thay vì 'bổ sung thêm'. |

### AN 4.246 — Kinh Cách Nằm (*Seyyāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.246:3.3` | *So paṭibujjhitvā purimaṁ kāyaṁ abbhunnāmetvā pacchimaṁ kāyaṁ anuviloketi.* | khi thức dậy, nó duỗi ra phía thân trước, rồi nó ngó lui ra phía thân sau. | Khi thức dậy, nó nâng phần thân trước lên rồi quan sát phần thân sau. | Hiệu đính động từ 'abbhunnāmetvā' (nâng lên/nhổm lên), không phải 'duỗi ra'. |
| `an4.246:3.4` | *Sace, bhikkhave, sīho migarājā kiñci passati kāyassa vikkhittaṁ vā visaṭaṁ vā, tena, bhikkha...* | Này các Tỷ-kheo, nếu con sư tử, vua các loài thú, thấy thân phần nào đặt sai chỗ hay lộn xộn, thời này các Tỷ-kheo, con sư tử, vua các loài thú, không được hoan hỷ. | Nếu, này các Tỷ-kheo, sư tử, vua các loài thú, thấy có phần nào của thân bị xô lệch hay xê dịch, thì này các Tỷ-kheo, sư t... | R1-18 MODIFIED: thay từ hơi khẩu ngữ 'xộc xệch' bằng 'xê dịch' trang trọng và sát 'visaṭaṁ' hơn. |
| `an4.246:3.5` | *Sace pana, bhikkhave, sīho migarājā na kiñci passati kāyassa vikkhittaṁ vā visaṭaṁ vā, tena,...* | Nhưng này các Tỷ-kheo, nếu con sư tử, vua các loài thú, thấy thân phần nào không đặt sai chỗ hay lộn xộn, thời này các Tỷ-kheo, con sư tử, vua các loài thú, được hoan hỷ. | Còn nếu, này các Tỷ-kheo, sư tử, vua các loài thú, không thấy có phần nào của thân bị xô lệch hay xê dịch, thì này các Tỷ-... | R1-18 MODIFIED: thay 'xộc xệch' bằng 'xê dịch' đồng bộ với an4.246:3.4. |
| `an4.246:4.2` | *Idha, bhikkhave, tathāgato vivicceva kāmehi …pe… catutthaṁ jhānaṁ upasampajja viharati.* | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo ly dục … chứng đạt và an trú Thiền thứ tư. | Ở đây, này các Tỷ-kheo, Như Lai ly hẳn các dục… chứng đạt và an trú thiền thứ tư. | Lỗi sai chủ ngữ nghiêm trọng ở HTMC: nguyên bản Pāli ghi rõ 'tathāgato' (Như Lai), không phải 'bhikkhu' (vị Tỷ-kheo). |

### AN 4.247 — Kinh Bậc Xứng Đáng Được Xây Tháp (*Thūpārahasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.247:0.3` | *Thūpārahasutta* | 4.247. Xứng Đáng Được Dựng Tháp | Kinh Bậc Xứng Đáng Được Xây Tháp | R1-02 ACCEPTED: thêm 'Được' làm rõ nghĩa bị động của 'Thūpārahasutta', khớp chánh văn an4.247:1.1, 1.3, 1.4 và tiền lệ an2.55, dn16. |
| `an4.247:1.1` | *“Cattārome, bhikkhave, thūpārahā.* | —Này các Tỷ-kheo, có bốn hạng người này xứng được để được dựng tháp. | “Này các Tỷ-kheo, có bốn bậc này xứng đáng được xây tháp. | R1-10 MODIFIED: khôi phục đại từ chỉ định 'ime' ('này') ngay sau 'bốn bậc', khớp an2.55:1.1. |

### AN 4.248 — Kinh Tăng Trưởng Trí Tuệ (*Paññāvuddhisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.248:1.1` | *“Cattārome, bhikkhave, dhammā paññāvuddhiyā saṁvattanti.* | [TTC 1] … [TTC 2] Bốn pháp này, này các Tỷ-kheo, giúp ích nhiều cho vị sinh ra làm người. | “Này các Tỷ-kheo, có bốn pháp này đưa đến sự tăng trưởng trí tuệ. | R1-10 MODIFIED: khôi phục đại từ chỉ định 'ime' ('này') ngay sau 'bốn pháp'. |

### AN 4.249 — Kinh Giúp Ích Nhiều (*Bahukārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.249:0.3` | *Bahukārasutta* | 4.249. Trí Tuệ Tăng Trưởng | Kinh Giúp Ích Nhiều | Bản HTMC đặt trùng tiêu đề với AN 4.248 và chép lặp nội dung AN 4.248 vào [TTC 1]; bám đúng tên và nội dung nguyên bản Pāli MS Bahukārasutta. |
| `an4.249:1.1` | *“Cattārome, bhikkhave, dhammā manussabhūtassa bahukārā honti.* | Bốn pháp này, này các Tỷ-kheo, giúp ích nhiều cho vị sinh ra làm người. | “Này các Tỷ-kheo, có bốn pháp này giúp ích nhiều cho người được sinh làm người. | R1-10 MODIFIED: khôi phục đại từ chỉ định 'ime' ('này') ngay sau 'bốn pháp' (giữ nguyên tên và nội dung Bahukārasutta 'giúp ích nhiều' cùng chính tả 'sinh'). |

### AN 4.251 — Kinh Lối Nói Thứ Hai (*Dutiyavohārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.251:1.1` | *“Cattārome, bhikkhave, ariyavohārā.* | —Này các Tỷ-kheo, có bốn ngôn thuyết bậc Thánh này. | “Này các Tỷ-kheo, có bốn lối nói của bậc Thánh này. | R1-11 ACCEPTED: thêm quan hệ từ 'của' cho tự nhiên tiếng Việt và sát nghĩa gốc 'ariyavohārā'. |
| `an4.251:1.4` | *Ime kho, bhikkhave, cattāro ariyavohārā”ti.* | Này các Tỷ-kheo, có bốn ngôn thuyết bậc Thánh này. | này các Tỷ-kheo, đây là bốn lối nói của bậc Thánh.” | R1-11 ACCEPTED: thêm 'của' đồng bộ an4.251:1.1. |

### AN 4.252 — Kinh Lối Nói Thứ Ba (*Tatiyavohārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.252:1.3` | *Diṭṭhe adiṭṭhavāditā, sute asutavāditā, mute amutavāditā, viññāte aviññātavāditā—* | —Thấy nói không thấy, nghe nói không nghe, cảm giác nói không cảm giác, tưởng tri nói không tưởng tri. | Đối với điều đã thấy thì nói là chưa thấy, đối với điều đã nghe thì nói là chưa nghe, đối với điều đã cảm giác thì nói là ... | HTMC dịch lệch 'viññāte/aviññātavāditā' thành 'tưởng tri' (dễ nhầm 'saññāta'), trong khi 3 kinh còn lại dùng 'thức tri'; đồng bộ 'đã/chưa nhận thức' theo TM an4.253:1.3 cho cả 4 kinh 4.250–4.253. |

### AN 4.253 — Kinh Lối Nói Thứ Tư (*Catutthavohārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.253:0.3` | *Catutthavohārasutta* | 4.253. Cách Thúc Nói (4) | Kinh Lối Nói Thứ Tư | Sửa lỗi đánh máy 'Cách Thúc Nói' của bản HTMC số hóa và thống nhất tên chuỗi 4 kinh Vohāra. |
| `an4.253:1.1` | *“Cattārome, bhikkhave, ariyavohārā.* | —Này các Tỷ-kheo, có bốn ngôn thuyết bậc Thánh này. | “Này các Tỷ-kheo, có bốn lối nói của bậc Thánh này. | R1-11 ACCEPTED: thêm 'của' đồng bộ an4.251:1.1. |
| `an4.253:1.4` | *Ime kho, bhikkhave, cattāro ariyavohārā”ti.* | Này các Tỷ-kheo, có bốn ngôn thuyết bậc Thánh này. | này các Tỷ-kheo, đây là bốn lối nói của bậc Thánh.” | R1-11 ACCEPTED: thêm 'của' đồng bộ an4.251:1.1. |
| `an4.253:2.2` | *seyyā thūpārahena ca;* | (bản HTMC không có câu kết phẩm và kệ tóm tắt) | Cách nằm, đáng được xây tháp; | R1-12 ACCEPTED: làm rõ nghĩa bị động của 'thūpārahena' trong nhịp 6 tiếng, đồng bộ an4.247:0.3. |
| `an4.253:2.3` | *Paññāvuddhi bahukārā,* | (bản HTMC không có câu kết phẩm và kệ tóm tắt) | Tăng tuệ, pháp giúp ích nhiều, | R1-19 MODIFIED: khôi phục nghĩa 'bahu' ('nhiều') của 'bahukārā', bảo toàn nhịp 6 tiếng. |
| `an4.253:2.4` | *vohārā caturo ṭhitāti.* | (bản HTMC không có câu kết phẩm và kệ tóm tắt) | Bốn lối nói được lập thành. | R1-19 MODIFIED: thay 'được đặt thành' bằng 'được lập thành', bám sát căn √ṭhā của 'ṭhitā' và giữ nhịp 6 tiếng. |
| `an4.253:2.5` | *Pañcamo paṇṇāsako samatto.* | (bản HTMC không có câu kết phẩm, kệ tóm tắt và câu kết phần năm mươi kinh thứ năm) | Phần năm mươi kinh thứ năm kết thúc. | Phục hồi đầy đủ 6 phân đoạn kết phẩm và kết phần (an4.253:1.6–2.5: Āpattibhayavaggo pañcamo, Tassuddānaṁ, 4 dòng kệ và Pañcamo paṇṇāsako samatto) từ nguyên bản Pāli MS. |

### AN 4.254 — Kinh Thắng Trí (*Abhiññāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.254:1.3` | *Atthi, bhikkhave, dhammā abhiññā pariññeyyā;* | có những pháp cần phải liễu tri với thắng trí; ... đoạn tận với thắng trí; ... tu tập với thắng trí; ... chứng ngộ với thắng trí. | Này các Tỷ-kheo, có những pháp cần phải liễu tri bằng thắng trí; | Đồng bộ 100% với tm_matches.json (an4.254:2.1, 3.1, 4.1, 5.1) dùng 'bằng thắng trí' và 'đoạn trừ' (pahātabbā) thay vì 'với thắng trí'/'đoạn tận', đồng thời phản ánh chuẩn nghĩa cách công cụ (instrumental abhiññā). |

### AN 4.255 — Kinh Tìm Cầu (*Pariyesanāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.255:1.1` | *“Catasso imā, bhikkhave, anariyapariyesanā.* | có bốn pháp phi Thánh cầu này. (T1 giữ 'pháp' từ hành văn HTMC) | “Này các Tỷ-kheo, có bốn sự phi Thánh cầu này. | R1-09 ACCEPTED: Pāli 'catasso anariyapariyesanā' không có danh từ dhammā; đổi 'pháp' thành 'sự' sát nguyên bản. |
| `an4.255:1.3` | *Idha, bhikkhave, ekacco attanā jarādhammo samāno jarādhammaṁyeva pariyesati;* | tự mình bị già, tầm cầu cái bị già; tự mình bị bệnh, tầm cầu cái bị bệnh; tự mình bị chết, tầm cầu cái bị chết; tự mình bị uế nhiễm, tầm cầu cái bị uế nhiễm. | Ở đây, này các Tỷ-kheo, có người tự mình mang bản chất già mà chỉ tìm cầu cái mang bản chất già; | Bổ sung sắc thái tiểu từ nhấn mạnh 'yeva' ('chỉ') trong jarādhammaṁyeva/byādhidhammaṁyeva/maraṇadhammaṁyeva/saṅkilesadhammaṁyeva mà bản HTMC lược mất; đồng thời diễn đạt sát hợp từ -dhamma ('mang bản chất...') thay vì lược thành 'tự mình uế nhiễm' ở vế an4.255:2.6. |
| `an4.255:1.7` | *Imā kho, bhikkhave, catasso anariyapariyesanā.* | đây là bốn pháp phi Thánh cầu ấy. (T1 giữ 'pháp') | Này các Tỷ-kheo, đây là bốn sự phi Thánh cầu ấy. | R1-09 ACCEPTED: đồng bộ bỏ 'pháp' không có trong Pāli 'catasso anariyapariyesanā'. |
| `an4.255:2.1` | *Catasso imā, bhikkhave, ariyapariyesanā.* | có bốn pháp Thánh cầu này. (T1 giữ 'pháp') | Này các Tỷ-kheo, có bốn sự Thánh cầu này. | R1-09 ACCEPTED: Pāli 'catasso ariyapariyesanā' không có danh từ dhammā; đổi 'pháp' thành 'sự'. |
| `an4.255:2.3` | *Idha, bhikkhave, ekacco attanā jarādhammo samāno jarādhamme ādīnavaṁ viditvā ajaraṁ anuttara...* | vô thượng an ổn khỏi các khổ ách, Niết-bàn | Ở đây, này các Tỷ-kheo, có người tự mình mang bản chất già, sau khi nhận rõ sự nguy hại trong cái mang bản chất già, bèn t... | Hiệu đính sát nghĩa anuttaraṁ yogakkhemaṁ nibbānaṁ: yoga là 'ách / ách phược', không có yếu tố 'khổ' trong nguyên bản Pāli (cũng áp dụng cho an4.255:2.4–2.6). Đồng thời đồng bộ động từ 'tìm cầu' khớp tiêu đề Kinh Tìm Cầu. |
| `an4.255:2.7` | *Imā kho, bhikkhave, catasso ariyapariyesanā”ti.* | đây là bốn pháp Thánh cầu ấy.” (T1 giữ 'pháp') | Này các Tỷ-kheo, đây là bốn sự Thánh cầu ấy.” | R1-09 ACCEPTED: đồng bộ bỏ 'pháp' không có trong Pāli 'catasso ariyapariyesanā'. |

### AN 4.256 — Kinh Nhiếp Pháp (*Saṅgahavatthusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.256:0.3` | *Saṅgahavatthusutta* | Kinh Bốn Nhiếp Sự (T1 giữ tiêu đề bộ cũ) | Kinh Nhiếp Pháp | R1-01 ACCEPTED: Pāli 'Saṅgahavatthusutta' không có chữ 'Bốn'; đồng bộ thân bài an4.256:1.1, 1.4, Uddāna an4.263:3.2 và an4.32:0.3. |
| `an4.256:1.1` | *“Cattārimāni, bhikkhave, saṅgahavatthūni.* | có bốn nhiếp này. ... có bốn nhiếp pháp này. | “Này các Tỷ-kheo, có bốn nhiếp pháp này. | Sửa lỗi thiếu chữ 'pháp' ở câu mở đầu bản HTMC (Pāli: saṅgahavatthūni); đồng bộ thuật ngữ 'nhiếp pháp' với an4.32, dn33:1.11.190 và tm_matches.json trong khi giữ nguyên tiêu đề kinh 'Kinh Bốn Nhiếp Sự' theo quy chuẩn bộ. |

### AN 4.257 — Kinh Mālukyaputta (*Mālukyaputtasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.257:0.3` | *Mālukyaputtasutta* | 4.257. Con của Màlunkyàputta | Kinh Mālukyaputta | Sửa tên kinh bị dịch lặp nghĩa ('Con của' thừa vì hậu tố -putta đã nằm trong tên riêng) và chuẩn hóa chính tả đúng nguyên bản Pāli Mahāsaṅgīti là Mālukyaputta (không có ṅ, không dùng dấu huyền thay macron); áp dụng xuyên suốt an4.257 và an4.263:3.2. |
| `an4.257:2.2` | *“Ettha idāni, mālukyaputta, kiṁ dahare bhikkhū vakkhāma;* | ngay trong việc này Ta còn nói gì đến các Tỷ-kheo trẻ, (T1 dịch gộp 'ettha idāni') | “Này Mālukyaputta, trong việc này, bây giờ Ta còn nói gì đến các Tỷ-kheo trẻ, | R1-04 ACCEPTED: tách rõ tiểu từ thời điểm 'idāni' ('bây giờ') trong cụm 'ettha idāni'. |
| `an4.257:2.3` | *yatra hi nāma tvaṁ jiṇṇo vuddho mahallako tathāgatassa saṅkhittena ovādaṁ yācasī”ti.* | đã già yếu, lớn tuổi, bậc trưởng lão, lại thỉnh cầu Như Lai giáo giới vắn tắt?” (T1) | khi mà chính thầy đã già yếu, lớn tuổi, cao niên, lại thỉnh cầu Như Lai giáo giới ngắn gọn?” | R1-04 ACCEPTED: đổi 'bậc trưởng lão' (mahallako) thành 'cao niên' khớp an3.51:1.1 và thống nhất saṅkhittena là 'ngắn gọn' (khớp 2.1, 2.4). |
| `an4.257:2.4` | *“Desetu me, bhante, bhagavā saṅkhittena dhammaṁ; desetu sugato saṅkhittena dhammaṁ. Appeva n...* | Bạch Thế Tôn, Thế Tôn hãy thuyết pháp vắn tắt cho con, chắc chắn con sẽ hiểu được ý nghĩa lời nói của Thế Tôn, chắc chắn con sẽ trở thành người thừa tự lời của Thế Tôn. | “Bạch Thế Tôn, xin Thế Tôn thuyết pháp ngắn gọn cho con; xin Thiện Thệ thuyết pháp ngắn gọn cho con. May ra con có thể hiể... | Khôi phục vế bị HTMC bỏ sót ('desetu sugato saṅkhittena dhammaṁ') và hiệu đính cụm 'appeva nāma' + optative (ājāneyyaṁ/assaṁ) từ 'chắc chắn' (quá mức) về đúng sắc thái khiêm tốn/ước nguyện 'may ra con có thể'. |
| `an4.257:3.1` | *“Cattārome, mālukyaputta, taṇhuppādā yattha bhikkhuno taṇhā uppajjamānā uppajjati.* | nơi mà khát ái sinh khởi nơi vị Tỷ-kheo khi nó phát sinh. (T1) | “Này Mālukyaputta, có bốn nguồn sinh khởi khát ái này, nơi mà khát ái sinh khởi ở vị Tỷ-kheo mỗi khi khởi lên. | R1-06 MODIFIED: khử lặp từ 'nơi' và làm gọn cấu trúc 'uppajjamānā uppajjati'. |
| `an4.257:3.3` | *Cīvarahetu vā, mālukyaputta, bhikkhuno taṇhā uppajjamānā uppajjati.* | do nhân y áo mà khát ái sinh khởi nơi vị Tỷ-kheo khi nó phát sinh. (T1; HTMC lược bỏ) | Này Mālukyaputta, hoặc do nhân y áo mà khát ái sinh khởi ở vị Tỷ-kheo mỗi khi khởi lên. | R1-03 ACCEPTED & R1-06 MODIFIED: bổ sung tiểu từ 'vā' ('hoặc') và đồng bộ khử lặp 'nơi' + gọn hóa 'uppajjamānā uppajjati'. |
| `an4.257:3.4` | *Piṇḍapātahetu vā, mālukyaputta, bhikkhuno taṇhā uppajjamānā uppajjati.* | do nhân đồ ăn khất thực mà khát ái sinh khởi nơi vị Tỷ-kheo khi nó phát sinh. (T1; HTMC lược bằng '…') | Này Mālukyaputta, hoặc do nhân đồ ăn khất thực mà khát ái sinh khởi ở vị Tỷ-kheo mỗi khi khởi lên. | R1-03 ACCEPTED & R1-06 MODIFIED: bổ sung tiểu từ 'vā' ('hoặc') và đồng bộ cụm 'sinh khởi ở vị Tỷ-kheo mỗi khi khởi lên'. |
| `an4.257:3.5` | *Senāsanahetu vā, mālukyaputta, bhikkhuno taṇhā uppajjamānā uppajjati.* | do nhân sàng tọa mà khát ái sinh khởi nơi vị Tỷ-kheo khi nó phát sinh. (T1; HTMC lược bằng '…') | Này Mālukyaputta, hoặc do nhân sàng tọa mà khát ái sinh khởi ở vị Tỷ-kheo mỗi khi khởi lên. | R1-03 ACCEPTED & R1-06 MODIFIED: bổ sung tiểu từ 'vā' ('hoặc') và đồng bộ cụm 'sinh khởi ở vị Tỷ-kheo mỗi khi khởi lên'. |
| `an4.257:3.6` | *Itibhavābhavahetu vā, mālukyaputta, bhikkhuno taṇhā uppajjamānā uppajjati.* | do nhân sinh hữu này hay sinh hữu khác mà khát ái sinh khởi nơi vị Tỷ-kheo khi nó phát sinh. (T1; HTMC ghi 'sinh hữu') | Này Mālukyaputta, hoặc do nhân sinh hữu này hay sinh hữu khác mà khát ái sinh khởi ở vị Tỷ-kheo mỗi khi khởi lên. | R1-03 ACCEPTED & R1-06 MODIFIED: bổ sung tiểu từ 'vā' ('hoặc') và đồng bộ cụm 'sinh khởi ở vị Tỷ-kheo mỗi khi khởi lên'. |
| `an4.257:3.7` | *Ime kho, mālukyaputta, cattāro taṇhuppādā yattha bhikkhuno taṇhā uppajjamānā uppajjati.* | nơi mà khát ái sinh khởi nơi vị Tỷ-kheo khi nó phát sinh. (T1) | Này Mālukyaputta, đây là bốn nguồn sinh khởi khát ái ấy, nơi mà khát ái sinh khởi ở vị Tỷ-kheo mỗi khi khởi lên. | R1-06 MODIFIED: khử lặp từ 'nơi' và đồng bộ cụm 'sinh khởi ở vị Tỷ-kheo mỗi khi khởi lên'. |
| `an4.257:3.8` | *Yato kho, mālukyaputta, bhikkhuno taṇhā pahīnā hoti ucchinnamūlā tālāvatthukatā anabhāvaṅkat...* | như thân cây tala ... chơn chánh minh kiến kiêu mạn (T1: 'gốc cây thốt-lốt ... nhờ chánh quán triệt ngã mạn') | Khi nào, này Mālukyaputta, khát ái của vị Tỷ-kheo được đoạn trừ, bị cắt đứt tận gốc rễ, bị làm cho như gốc cây thốt nốt, b... | R1-05 ACCEPTED: chuẩn chính tả 'thốt nốt' và đồng bộ 'nhờ chân chánh thấu triệt ngã mạn' với an4.177:6.1, iti53:2.8, mn20:8.13. |
| `an4.257:4.2` | *Atha kho āyasmā mālukyaputto eko vūpakaṭṭho appamatto ātāpī pahitatto viharanto nacirasseva—...* | chẳng bao lâu—mục đích mà vì đó các thiện nam tử chân chánh xuất gia, rời bỏ gia đình sống không gia đình, chính là mục đích vô thượng ấy—ngay trong hiện tại, vị ấy tự mình bằng thắng trí chứng ngộ, chứng đạt và an trú cứu cánh của Phạm hạnh. (T1) | Rồi Tôn giả Mālukyaputta sống một mình, viễn ly, không phóng dật, nhiệt tâm, kiên quyết; chẳng bao lâu—mục đích tối thượng... | R1-07 ACCEPTED: nối sáng rõ quan hệ đồng vị 'tadanuttaraṁ brahmacariyapariyosānaṁ' trong khi bảo toàn cặp dấu '—' của Bilara MS. |

### AN 4.258 — Kinh Gia Đình (*Kulasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.258:1.3` | *Naṭṭhaṁ na gavesanti, jiṇṇaṁ na paṭisaṅkharonti, aparimitapānabhojanā honti, dussīlaṁ itthiṁ...* | không sửa lại cái gì đã già yếu; ăn và uống quá độ; đặt ác giới nữ nhân, nam nhân trong địa vị tối thắng. | Họ không tìm lại cái đã mất, không sửa chữa cái đã cũ hỏng, ăn uống không có chừng mực, và đặt người nữ hay người nam ác g... | Sửa 'jiṇṇaṁ' về đúng ngữ cảnh vật dụng/tài sản gia đình ('cái đã cũ hỏng' thay vì 'già yếu') và 'ādhipacce ṭhapenti' ('nắm quyền chủ quản' thay vì 'địa vị tối thắng'); đồng thời phân biệt rõ đại từ 'ấy' (1.1, 2.1) và 'này' (1.4, 2.4) đúng với catūhi / imehi catūhi. |

### AN 4.259 — Kinh Con Ngựa Thuần Chủng Thứ Nhất (*Paṭhamaājānīyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.259:1.1` | *“Catūhi, bhikkhave, aṅgehi samannāgato rañño bhadro assājānīyo rājāraho hoti rājabhoggo, rañ...* | thuộc quyền sở hữu của vua, được xem như một biểu tượng của vua. | “Này các Tỷ-kheo, thành tựu bốn chi phần, con ngựa thuần chủng hiền thiện của nhà vua xứng đáng cho nhà vua, hợp dụng cho ... | Kế thừa tm_matches.json và sửa sai nghĩa 'rājabhoggo' ('hợp dụng cho nhà vua') và 'rañño aṅganteva saṅkhaṁ gacchati' ('được kể là một chi phần của nhà vua' thay vì 'biểu tượng của vua'); cũng sửa ký tự 'Đ' (U+00D0) thành 'Đ' ở bản HTMC. |
| `an4.259:1.3` | *Idha, bhikkhave, rañño bhadro assājānīyo vaṇṇasampanno ca hoti balasampanno ca javasampanno ...* | đầy đủ sự cân đối. (T1 dịch ārohapariṇāhasampanno) | Ở đây, này các Tỷ-kheo, con ngựa thuần chủng hiền thiện của nhà vua đầy đủ sắc đẹp, đầy đủ sức mạnh, đầy đủ tốc lực và đầy... | R1-02 MODIFIED: bảo toàn nghĩa kép āroha + pariṇāha và đồng bộ nguyên văn tiền lệ an3.140:2.2–2.4, 3.2. |
| `an4.259:2.1` | *Evamevaṁ kho, bhikkhave, catūhi dhammehi samannāgato bhikkhu āhuneyyo hoti …pe… anuttaraṁ pu...* | môt Tỷ-kheo đáng được cung kính, đáng được tôn trọng, đáng được cúng dường, đáng được chắp tay | Cũng vậy, này các Tỷ-kheo, thành tựu bốn pháp, vị Tỷ-kheo xứng đáng được cúng dường … là ruộng phước vô thượng ở đời. | Kế thừa tm_matches.json (bảo toàn lược …pe… đúng bản MS), sửa lỗi đánh máy 'môt' và dịch đúng 'āhuneyyo' là 'xứng đáng được cúng dường' (cũng áp dụng cho 7.1 và an4.260:2.1, 7.1). Tương tự, bảo toàn dấu lược …pe… ở 3.2 và 5.2 thay vì bung chữ không có trong MS. |
| `an4.259:2.3` | *Idha, bhikkhave, bhikkhu vaṇṇasampanno ca hoti balasampanno ca javasampanno ca ārohapariṇāha...* | đầy đủ sự cân đối. (T1 dịch ārohapariṇāhasampanno) | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo đầy đủ sắc đẹp, đầy đủ sức mạnh, đầy đủ tốc lực và đầy đủ tầm vóc cân đối. | R1-02 MODIFIED: đồng bộ 'đầy đủ tầm vóc cân đối' theo an3.140. |
| `an4.259:4.2` | *Idha, bhikkhave, bhikkhu āraddhavīriyo viharati akusalānaṁ dhammānaṁ pahānāya, kusalānaṁ dha...* | Tỷ-kheo sống thanh tịnh, tinh cần, tinh tấn, đoạn tận các pháp bất thiện... | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo sống khởi phát tinh tấn để đoạn tận các bất thiện pháp và thành tựu các thiện pháp; vữn... | Loại bỏ cụm 'sống thanh tịnh' bị bản HTMC thêm thừa (không có trong Pāli 'āraddhavīriyo viharati'), kế thừa nguyên bản tm_matches.json. |
| `an4.259:6.1` | *Kathañca, bhikkhave, bhikkhu ārohapariṇāhasampanno hoti?* | thế nào là vị Tỷ-kheo đầy đủ sự cân đối? (T1) | Và này các Tỷ-kheo, thế nào là vị Tỷ-kheo đầy đủ tầm vóc cân đối? | R1-02 MODIFIED: đồng bộ 'đầy đủ tầm vóc cân đối' theo an3.140. |
| `an4.259:6.2` | *Idha, bhikkhave, bhikkhu lābhī hoti cīvarapiṇḍapātasenāsanagilānapaccayabhesajjaparikkhārānaṁ.* | dược phẩm trị bệnh. (T1: 'các vật dụng gồm y áo, đồ ăn khất thực, sàng tọa, dược phẩm và vật dụng trị bệnh.') | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo là người nhận được các vật dụng gồm y áo, đồ ăn khất thực, sàng tọa và dược phẩm trị bệnh. | R1-08 ACCEPTED: khử lặp từ 'vật dụng' trong hợp từ 'gilānapaccayabhesajjaparikkhārānaṁ', giữ đúng 4 tư cụ. |
| `an4.259:6.3` | *Evaṁ kho, bhikkhave, bhikkhu ārohapariṇāhasampanno hoti.* | như vậy là vị Tỷ-kheo đầy đủ sự cân đối. (T1) | Này các Tỷ-kheo, như vậy là vị Tỷ-kheo đầy đủ tầm vóc cân đối. | R1-02 MODIFIED: đồng bộ 'đầy đủ tầm vóc cân đối' theo an3.140. |

### AN 4.260 — Kinh Con Ngựa Thuần Chủng Thứ Hai (*Dutiyaājānīyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.260:1.1` | *“Catūhi, bhikkhave, aṅgehi samannāgato rañño bhadro assājānīyo rājāraho hoti rājabhoggo, rañ...* | (Giống như kinh trước, chỉ khác định nghĩa về tốc độ của Tỷ-kheo...) ... (các đức tánh khác như kinh trước) | “Này các Tỷ-kheo, thành tựu bốn chi phần, con ngựa thuần chủng hiền thiện của nhà vua xứng đáng cho nhà vua, hợp dụng cho ... | Bản HTMC tóm tắt cả bài kinh bằng ghi chú trong ngoặc đơn; bản dịch khôi phục đủ từng đoạn đối ứng 1–1 với Mahāsaṅgīti Pāli, giữ đúng dấu lược …pe… ở 2.1, 3.2, 5.2, 7.1. |
| `an4.260:1.3` | *Idha, bhikkhave, rañño bhadro assājānīyo vaṇṇasampanno ca hoti, balasampanno ca, javasampann...* | (HTMC lược toàn bài; T1: 'đầy đủ sự cân đối.') | Ở đây, này các Tỷ-kheo, con ngựa thuần chủng hiền thiện của nhà vua đầy đủ sắc đẹp, đầy đủ sức mạnh, đầy đủ tốc lực và đầy... | R1-02 MODIFIED: đồng bộ 'đầy đủ tầm vóc cân đối' theo an3.140. |
| `an4.260:2.3` | *Idha, bhikkhave, bhikkhu vaṇṇasampanno ca hoti, balasampanno ca, javasampanno ca, ārohapariṇ...* | (HTMC lược toàn bài; T1: 'đầy đủ sự cân đối.') | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo đầy đủ sắc đẹp, đầy đủ sức mạnh, đầy đủ tốc lực và đầy đủ tầm vóc cân đối. | R1-02 MODIFIED: đồng bộ 'đầy đủ tầm vóc cân đối' theo an3.140. |
| `an4.260:6.1` | *Kathañca, bhikkhave, bhikkhu ārohapariṇāhasampanno hoti?* | (HTMC lược toàn bài; T1: 'đầy đủ sự cân đối?') | Và này các Tỷ-kheo, thế nào là vị Tỷ-kheo đầy đủ tầm vóc cân đối? | R1-02 MODIFIED: đồng bộ 'đầy đủ tầm vóc cân đối' theo an3.140. |
| `an4.260:6.2` | *Idha, bhikkhave, bhikkhu lābhī hoti cīvarapiṇḍapātasenāsanagilānapaccayabhesajjaparikkhārānaṁ.* | (HTMC lược toàn bài; T1: 'các vật dụng gồm y áo, đồ ăn khất thực, sàng tọa, dược phẩm và vật dụng trị bệnh.') | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo là người nhận được các vật dụng gồm y áo, đồ ăn khất thực, sàng tọa và dược phẩm trị bệnh. | R1-08 ACCEPTED: khử lặp từ 'vật dụng' trong hợp từ 'gilānapaccayabhesajjaparikkhārānaṁ', giữ đúng 4 tư cụ. |
| `an4.260:6.3` | *Evaṁ kho, bhikkhave, bhikkhu ārohapariṇāhasampanno hoti.* | (HTMC lược toàn bài; T1: 'đầy đủ sự cân đối.') | Này các Tỷ-kheo, như vậy là vị Tỷ-kheo đầy đủ tầm vóc cân đối. | R1-02 MODIFIED: đồng bộ 'đầy đủ tầm vóc cân đối' theo an3.140. |

### AN 4.262 — Kinh Rừng (*Araññasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.262:1.3` | *Kāmavitakkena, byāpādavitakkena, vihiṁsāvitakkena, duppañño hoti jaḷo elamūgo—* | liệt tuệ, đần độn, câm ngọng. / (2.3) không đần độn, không câm ngọng. | Dục tầm, sân tầm, hại tầm, và thiểu tuệ, đần độn, ngớ ngẩn— | Bổ sung 'paññavā hoti' ('có trí tuệ') bị bản HTMC bỏ sót nghiêm trọng ở an4.262:2.3; đồng thời làm rõ sắc thái nghĩa 'elamūga' ('ngớ ngẩn/u mê') tránh nhầm sang tật câm ngọng sinh lý. |

### AN 4.263 — Kinh Nghiệp (*Kammasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.263:1.1` | *“Catūhi, bhikkhave, dhammehi samannāgato bālo abyatto asappuriso khataṁ upahataṁ attānaṁ par...* | tự mình xử sự như kẻ bị mất gốc, không sinh lực | “Này các Tỷ-kheo, thành tựu bốn pháp, kẻ ngu, không thông hiểu, không phải bậc chân nhân, tự giữ mình trong tình trạng bị ... | Kế thừa tm_matches.json cho an4.263:1.1, 1.4, 2.1, 2.4; hiệu đính sát nghĩa cụm 'khataṁ upahataṁ attānaṁ pariharati' (bị thương tổn/hư hoại, đối lập 'akkhataṁ anupahataṁ') thay vì 'mất gốc, không sinh lực'. |
| `an4.263:1.3` | *Sāvajjena kāyakammena, sāvajjena vacīkammena, sāvajjena manokammena, sāvajjāya diṭṭhiyā—* | khẩu nghiệp có tội, ... tri kiến có tội. (T1: 'quan điểm có lỗi—') | Thân nghiệp có lỗi, khẩu nghiệp có lỗi, ý nghiệp có lỗi, kiến có lỗi— | R1-10 MODIFIED: đổi 'quan điểm' thành 'kiến' cho chuẩn Hiến pháp (mục ditthi) và khớp an4.222; giữ 'điều vô phước' ở 1.1. |
| `an4.263:2.3` | *Anavajjena kāyakammena, anavajjena vacīkammena, anavajjena manokammena, anavajjāya diṭṭhiyā—* | ngữ nghiệp không có tội, ... tri kiến không có tội. (T1: 'quan điểm không lỗi—') | Thân nghiệp không lỗi, khẩu nghiệp không lỗi, ý nghiệp không lỗi, kiến không lỗi— | R1-10 MODIFIED: đổi 'quan điểm' thành 'kiến' đối xứng 1.3; giữ 'điều vô phước' ở 1.4. |
| `an4.263:3.0` | *Tassuddānaṁ* | (Không có kệ tóm tắt phẩm trong bản HTMC SuttaCentral) | Kệ tóm tắt phẩm này: | Phục hồi đầy đủ kết phẩm (an4.263:2.6) và kệ tóm tắt phẩm (tassuddānaṁ, an4.263:3.0–3.4) theo nguyên bản Mahāsaṅgīti, bảo toàn chính tả MS 'Mālukyaputta' (không có ṅ). |
| `an4.263:3.3` | *Kulaṁ dve ca ājānīyā,* | (Không có kệ tóm tắt phẩm trong HTMC SuttaCentral; T1: 'Gia đình, hai Ngựa thuần,') | Gia đình, hai ngựa thuần, | R1-11 ACCEPTED: đồng bộ chuẩn viết hoa Uddāna theo an4_b40 (an4.220, an4.231). |
| `an4.263:3.4` | *balaṁ araññakammunāti.* | (Không có kệ tóm tắt phẩm trong HTMC SuttaCentral; T1: 'Lực, Rừng cùng với Nghiệp.') | Lực, rừng cùng với nghiệp. | R1-11 ACCEPTED: đồng bộ chuẩn viết hoa Uddāna theo an4_b40 (an4.220, an4.231). |

### AN 4.264 — Kinh Sát Sinh (*Pāṇātipātīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.264:0.2` | *27. Kammapathavagga* | XXVII. Phẩm Nghiệp Đạo | 27. Phẩm Nghiệp Đạo | Tẩy ký tự cổ U+00D0 'Đ' thành 'Đ' và thống nhất đánh số phẩm bằng chữ số Ả-rập theo quy chuẩn toàn bộ Tăng Chi Bộ. |
| `an4.264:0.3` | *Pāṇātipātīsutta* | 4.264. Chấp Nhận (1) (và gộp tên 'Chấp Nhận (2)–(10)' cho 4.265–4.273) | Kinh Sát Sinh | Khôi phục tiêu đề riêng của từng bài kinh theo đúng tên Pāli MS (Pāṇātipātīsutta đến Micchādiṭṭhisutta) thay vì gộp chung một tiêu đề 'Chấp Nhận'. |
| `an4.264:1.1` | *“Catūhi, bhikkhave, dhammehi samannāgato yathābhataṁ nikkhitto evaṁ niraye.* | Thành tựu với bốn pháp, này các Tỷ-kheo, như vậy tương xứng bị rơi vào địa ngục / được sinh lên cõi Trời. | “Này các Tỷ-kheo, người thành tựu bốn pháp thì như thể bị mang đến đặt xuống địa ngục. | R1-01 ACCEPTED: bỏ chữ 'thẳng' tự thêm không có trong Pāli yathābhataṁ ('như được mang đến'), đồng bộ nội bộ với an4.264:1.4, 2.1, 2.4 và các lô an4.81 (an4_b15), an4.212 (an4_b39), an4.213/an4.220 (an4_b40, F03). |
| `an4.264:1.3` | *Attanā ca pāṇātipātī hoti, parañca pāṇātipāte samādapeti, pāṇātipāte ca samanuñño hoti, pāṇā...* | Tự mình sát sinh, khích lệ người khác sát sinh, chấp nhận sát sinh và tán thán sát sinh. | Tự mình sát sinh, xúi giục người khác sát sinh, tán đồng việc sát sinh và tán thán việc sát sinh — | R1-02 ACCEPTED: đổi samādapeti ở vế bất thiện đạo từ 'khích lệ' sang 'xúi giục' (khớp an4.206–210 và an4.193:5.4, 10.3); giữ 'sinh' (bỏ dạng cũ của 'sinh') và 'tán đồng' cho samanuñño. |

### AN 4.265 — Kinh Lấy Của Không Cho (*Adinnādāyīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.265:1.1` | *“Catūhi, bhikkhave, dhammehi samannāgato yathābhataṁ nikkhitto evaṁ niraye.* | (HTMC lược gộp chung theo 4.264:1.1: ‘Thành tựu với bốn pháp, này các Tỷ-kheo, như vậy tương xứng bị rơi vào địa ngục’) | “Này các Tỷ-kheo, người thành tựu bốn pháp thì như thể bị mang đến đặt xuống địa ngục. | R1-01 ACCEPTED: đổi 'bị đưa thẳng vào đặt xuống địa ngục' sang 'bị mang đến đặt xuống địa ngục' đồng bộ an4.264:1.1/1.4 và an4.212/213/220. |
| `an4.265:1.3` | *Attanā ca adinnādāyī hoti, parañca adinnādāne samādapeti, adinnādāne ca samanuñño hoti, adin...* | (Như trên, pháp ở đây là “lấy của không cho và từ bỏ lấy của không cho”). | Tự mình lấy của không cho, xúi giục người khác lấy của không cho, tán đồng việc lấy của không cho và tán thán việc lấy của... | R1-02 ACCEPTED: đổi samādapeti ở vế ác nghiệp từ 'khích lệ' sang 'xúi giục' đồng bộ an4.264:1.3, an4.206–210 và an4.193. |
| `an4.265:2.1` | *Attanā ca adinnādānā paṭivirato hoti, parañca adinnādānā veramaṇiyā samādapeti, adinnādānā v...* | (Như trên, lược bỏ toàn bộ phần từ bỏ lấy của không cho và dấu ngoặc kết) | Tự mình từ bỏ lấy của không cho, khích lệ người khác từ bỏ lấy của không cho, tán đồng việc từ bỏ lấy của không cho và tán... | Khôi phục 1–1 đoạn Pāli MS và tự bổ sung ngoặc kép đóng '”' bị khuyết trước '…pe….' trong bản gốc MS để cân bằng ngoặc diff=0/0 cho riêng bài an4.265. |

### AN 4.266 — Kinh Tà Hạnh Trong Các Dục (*Micchācārīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.266:1.1` | *…pe… Attanā ca kāmesumicchācārī hoti, parañca kāmesumicchācāre samādapeti, kāmesumicchācāre ...* | (HTMC lược gộp chung vào nhóm 4.265–4.272 theo mẫu 4.264:1.3 ‘khích lệ người khác’) | … Tự mình sống tà hạnh trong các dục, xúi giục người khác tà hạnh trong các dục, tán đồng sự tà hạnh trong các dục và tán ... | R1-02 ACCEPTED: đổi samādapeti ở vế tà hạnh trong các dục từ 'khích lệ' sang 'xúi giục' đồng bộ an4.264:1.3 và an4.193. |

### AN 4.267 — Kinh Nói Dối (*Musāvādīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.267:1.1` | *…pe… Attanā ca musāvādī hoti, parañca musāvāde samādapeti, musāvāde ca samanuñño hoti, musāv...* | (Như trên, pháp ở đây là “nói láo và từ bỏ nói láo”). | … Tự mình nói dối, xúi giục người khác nói dối, tán đồng việc nói dối và tán thán việc nói dối — với những pháp này … | R1-02 ACCEPTED: đổi samādapeti ở vế nói dối từ 'khích lệ' sang 'xúi giục' đồng bộ an4.264:1.3 và an4.193 (kèm hiệu đính 'nói láo' → 'nói dối'). |

### AN 4.268 — Kinh Nói Lời Chia Rẽ (*Pisuṇavācāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.268:1.1` | *…pe… Attanā ca pisuṇavāco hoti, parañca pisuṇāya vācāya samādapeti, pisuṇāya vācāya ca saman...* | (Như trên, pháp ở đây là “tự mình nói hai lưỡi và từ bỏ nói hai lưỡi”). / Tiêu đề phụ: Kinh Nói Lời Đâm Thọc | … Tự mình nói lời chia rẽ, xúi giục người khác nói lời chia rẽ, tán đồng việc nói lời chia rẽ và tán thán việc nói lời chi... | R1-02 ACCEPTED: đổi samādapeti ở vế nói lời chia rẽ từ 'khích lệ' sang 'xúi giục' đồng bộ an4.264:1.3 và an4.193. |

### AN 4.269 — Kinh Nói Lời Thô Ác (*Pharusavācāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.269:1.1` | *…pe… Attanā ca pharusavāco hoti, parañca pharusāya vācāya samādapeti, pharusāya vācāya ca sa...* | (HTMC lược gộp chung vào nhóm 4.265–4.272 theo mẫu 4.264:1.3 ‘khích lệ người khác’) | … Tự mình nói lời thô ác, xúi giục người khác nói lời thô ác, tán đồng việc nói lời thô ác và tán thán việc nói lời thô ác … | R1-02 ACCEPTED: đổi samādapeti ở vế nói lời thô ác từ 'khích lệ' sang 'xúi giục' đồng bộ an4.264:1.3 và an4.193. |

### AN 4.270 — Kinh Nói Lời Phù Phiếm (*Samphappalāpasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.270:1.1` | *…pe… Attanā ca samphappalāpī hoti, parañca samphappalāpe samādapeti, samphappalāpe ca samanu...* | (HTMC lược gộp chung vào nhóm 4.265–4.272 theo mẫu 4.264:1.3 ‘khích lệ người khác’) | … Tự mình nói lời phù phiếm, xúi giục người khác nói lời phù phiếm, tán đồng việc nói lời phù phiếm và tán thán việc nói l... | R1-02 ACCEPTED: đổi samādapeti ở vế nói lời phù phiếm từ 'khích lệ' sang 'xúi giục' đồng bộ an4.264:1.3 và an4.193. |

### AN 4.271 — Kinh Tham Lam (*Abhijjhālusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.271:0.3` | *Abhijjhālusutta* | Tiêu đề phụ: Kinh Tham Ái / thân kinh: 'tự mình tham dục và tự mình không tham dục' | Kinh Tham Lam | Tránh dùng 'Tham Ái' cho abhijjhālu gây trùng lẫn với taṇhā ('ái / khát ái') đã khóa cứng trong Hiến pháp v1.1.0-LOCKED; 'tham lam' đồng bộ với AN 4.54. |
| `an4.271:1.1` | *…pe… Attanā ca abhijjhālu hoti, parañca abhijjhāya samādapeti, abhijjhāya ca samanuñño hoti,...* | (HTMC lược gộp chung: Tiêu đề phụ ‘Kinh Tham Ái’ / thân kinh ‘tự mình tham dục và tự mình không tham dục’) | … Tự mình tham lam, xúi giục người khác tham lam, tán đồng lòng tham lam và tán thán lòng tham lam … | R1-02 ACCEPTED: đổi samādapeti ở vế tham lam từ 'khích lệ' sang 'xúi giục' đồng bộ an4.264:1.3 và an4.193 (kèm hiệu đính 'tham lam' tránh trùng taṇhā). |

### AN 4.272 — Kinh Tâm Sân Hận (*Byāpannacittasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.272:1.1` | *…pe… Attanā ca byāpannacitto hoti, parañca byāpāde samādapeti, byāpāde ca samanuñño hoti, by...* | (HTMC lược gộp chung vào nhóm 4.265–4.272 theo mẫu 4.264:1.3 ‘khích lệ người khác’) | … Tự mình có tâm sân hận, xúi giục người khác sân hận, tán đồng sự sân hận và tán thán sự sân hận — với những pháp này … | R1-02 ACCEPTED: đổi samādapeti ở vế sân hận từ 'khích lệ' sang 'xúi giục' đồng bộ an4.264:1.3 và an4.193. |

### AN 4.273 — Kinh Tà Kiến (*Micchādiṭṭhisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.273:1.1` | *…pe… Attanā ca micchādiṭṭhiko hoti, parañca micchādiṭṭhiyā samādapeti, micchādiṭṭhiyā ca sam...* | (HTMC dùng mẫu 4.264:1.3 ‘khích lệ người khác’ đối ứng vế chánh kiến 4.273:2.1) | … Tự mình có tà kiến, xúi giục người khác có tà kiến, tán đồng tà kiến và tán thán tà kiến — với những pháp này … | R1-02 ACCEPTED: đổi samādapeti ở vế tà kiến từ 'khích lệ' sang 'xúi giục' đồng bộ an4.206–210 (an4_b39) và an4.193 (an4_b35). |
| `an4.273:2.1` | *Attanā ca sammādiṭṭhiko hoti, parañca sammādiṭṭhiyā samādapeti, sammādiṭṭhiyā ca samanuñño h...* | Tự mình có chánh kiến, khích lệ người khác có chánh tri kiến, chấp nhận chánh tri kiến và tán thán chánh tri kiến. | Tự mình có chánh kiến, khích lệ người khác có chánh kiến, tán đồng chánh kiến và tán thán chánh kiến — | Nguyên bản Pāli dùng cùng một thuật ngữ sammādiṭṭhi ở cả bốn vế; hiệu đính việc HTMC đổi bất nhất thành 'chánh tri kiến' ở ba vế sau. |
| `an4.273:2.4` | *Kammapathavaggo sattamo.* | (Lược bỏ) | Phẩm Nghiệp Đạo là phẩm thứ bảy. | Khôi phục dòng kết phẩm Kammapathavaggo sattamo (phẩm thứ 7 của phần năm mươi kinh thứ năm) theo đúng cấu trúc 1–1 của Pāli MS. |

### AN 4.274 — Kinh Niệm Xứ (*Satipaṭṭhānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.274:0.2` | *28. Rāgapeyyāla* | XXVIII. Phẩm Tham | 28. Phẩm Lược Về Tham | Khôi phục đầy đủ nghĩa của peyyāla ('lược') trong tên phẩm Rāgapeyyāla và chuẩn hóa số phẩm Ả-rập. |
| `an4.274:1.3` | *Idha, bhikkhave, bhikkhu kāye kāyānupassī viharati ātāpī sampajāno satimā vineyya loke abhij...* | Ở đây, này các Tỷ-kheo, Tỷ-kheo sống tùy quán thân trên thân, nhiệt tâm, tỉnh giác, chánh niệm, nhiếp phục tham ưu ở đời; (và HTMC lặp gộp cả 4 TTC vào mỗi kinh 4.274–4.277-303) | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo sống quán thân trên thân, nhiệt tâm, tỉnh giác, chánh niệm, chế ngự tham lam và ưu phiề... | Dùng đúng TM đã khóa trong tm_matches.json; đồng thời tách riêng đúng nội dung từng kinh theo Pāli MS (4.274 chỉ Niệm xứ, 4.275 chỉ Chánh cần, 4.276 chỉ Thần túc, 4.277–303 chỉ chuỗi mục đích còn lại). |

### AN 4.275 — Kinh Chánh Cần (*Sammappadhānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.275:1.4` | *uppannānaṁ pāpakānaṁ akusalānaṁ dhammānaṁ pahānāya …pe… anuppannānaṁ kusalānaṁ dhammānaṁ upp...* | chưa sinh / đã sinh ... khiến chúng được duy trì, không có lu mờ, được tăng trưởng, được quảng đại, được tu tập, được thỏa mãn. | để các pháp ác, bất thiện đã sinh được đoạn trừ … để các pháp thiện chưa sinh được sinh khởi … để các pháp thiện đã sinh đ... | R1-09 MODIFIED: đổi asammosāya từ 'không quên mất' sang 'không mai một' khớp chuẩn an4.13:1.6 (an4_b03) và an3.157:3.5 (an3_b32), sát nghĩa hơn đối với thiện pháp nói chung. |

### AN 4.276 — Kinh Thần Túc (*Iddhipādasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.276:1.6` | *vīmaṁsāsamādhipadhānasaṅkhārasamannāgataṁ iddhipādaṁ bhāveti.* | tu tập như ý túc, thành tựu với tư duy Thiền định tinh cần hành. | tu tập Thần túc câu hữu với thẩm sát định và tinh cần hành. | Khớp chính xác tm_matches.json; sửa lỗi dịch vīmaṁsā thành 'tư duy' (dễ lẫn với vitakka/saṅkappa) về đúng nghĩa 'thẩm sát'. |

### AN 4.277–303 — Kinh Biến Tri v.v. (*Pariññādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.277-303:1.1` | *“Rāgassa, bhikkhave, pariññāya …pe… parikkhayāya … pahānāya … khayāya … vayāya … virāgāya … ...* | Để liễu tri, này các Tỷ-kheo, để đoạn diệt, đoạn tận, trừ diệt, tiêu diệt, ly tham, đoạn diệt, từ bỏ, xả bỏ tham, bốn pháp này cần phải tu tập. | “Này các Tỷ-kheo, để biến tri tham … để biến tận … để đoạn trừ … để tiêu tận … để hoại diệt … để ly nhiễm … để đoạn diệt …... | Tẩy 'Đ'; sửa lỗi HTMC dịch trùng 'đoạn diệt' cho cả parikkhayāya lẫn nirodhāya bằng cách tách chuẩn 9 pháp số theo AN 3.183–352 (parikkhaya = 'biến tận', nirodha = 'đoạn diệt'); đổi virāga thành 'ly nhiễm' tránh lặp 'ly tham tham'; tự đóng ngoặc kép cong '”' bị khuyết trong MS. |
| `an4.277-303:1.2` | *Tiṁsatimaṁ.* | (Lược bỏ) | Thứ ba mươi. | Khôi phục dòng đếm số học Tiṁsatimaṁ (3 kinh thắng tri + 9 mục đích × 3 kinh = 27 kinh, tổng cộng 30). |

### AN 4.304–783 — Kinh Thắng Tri Sân v.v. (*Dosaabhiññādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `an4.304-783:1.1` | *“Dosassa …pe… mohassa … kodhassa … upanāhassa … makkhassa … paḷāsassa … issāya … macchariyas...* | Để liễu tri, đoạn diệt, đoạn tận, trừ diệt, tiêu diệt, ly tham, đoạn diệt, từ bỏ, xả bỏ sân… si… phẫn nộ… hiềm hận… gièm pha… nhiệt não… tật đố… xan tham… man trá… xảo trá… ngoan cố… bồng bột… mạn… quá mạn… say mê… phóng dật, bốn pháp này cần phải tu tập. | “Đối với sân … si … phẫn nộ … hiềm hận … phủ nhận công đức … lấn lướt … tật đố … xan tham … man trá … xảo trá … cứng đầu …... | Bổ sung đầy đủ mục đích thứ nhất abhiññāya ('để thắng tri') bị HTMC thiếu; đồng bộ 10 mục đích và 16 phiền não với AN 3.183–352; sửa các từ bị lệch nghĩa trong HTMC: makkha ('phủ nhận công đức' thay vì 'gièm pha'), paḷāsa ('lấn lướt' thay vì 'nhiệt não'), sārambha ('hung hăng' thay vì 'bồng bột'), mada ('kiêu căng' thay vì 'say mê'). |
| `an4.304-783:1.2` | *Dasuttarapañcasatimaṁ.* | (Lược bỏ) | Thứ năm trăm mười. | Khôi phục chính xác số học Dasuttarapañcasatimaṁ = 510 (30 kinh về tham + 16 phiền não × 10 mục đích × 3 pháp tu = 480 kinh, tổng cộng 510). |
| `an4.304-783:1.3` | *Rāgapeyyālaṁ niṭṭhitaṁ.* | (Lược bỏ ba dòng kết thúc phẩm, phần năm mươi kinh thứ năm và chương Bốn Pháp) | Phẩm lược về tham kết thúc. | Khôi phục đầy đủ 3 dòng kết thúc 1.3–1.5 (Rāgapeyyālaṁ niṭṭhitaṁ, Pañcamo paṇṇāsako samatto, Catukkanipātapāḷi niṭṭhitā) khép trọn Chương 4 Catukkanipāta theo đúng cấu trúc Bilara MS. |

---

## 3. Ghi Nhận Dị Bản *Mahāsaṅgīti*, Hài Hòa Biên Tập & Bảo Toàn Toàn Vẹn (Tập 2 `AN 4`)

1. **Cân bằng ngoặc khuyết trong nguyên bản Bilara *Mahāsaṅgīti* (20 tệp kinh):** Toàn bộ các tệp gốc MS lệch dấu ngoặc cong đã được cân bằng sạch về `diff=0/0` trong bản dịch tiếng Việt mà không làm biến dạng nghĩa kinh: `an4.23` (`dq=+0`, `sq=-1`), `an4.24` (`dq=-1`, `sq=+0`), `an4.35` (`dq=+0`, `sq=-1`), `an4.126` (`dq=+1`, `sq=+0`), `an4.171` (`dq=+0`, `sq=-4`), `an4.179` (`dq=+0`, `sq=-4`), `an4.185` (`dq=+0`, `sq=+1`), `an4.202` (`dq=+1`, `sq=+0`), `an4.203` (`dq=+1`, `sq=+0`), `an4.204` (`dq=+1`, `sq=+0`), `an4.205` (`dq=+1`, `sq=+0`), `an4.206` (`dq=+1`, `sq=+0`), `an4.207` (`dq=+1`, `sq=+0`), `an4.208` (`dq=+1`, `sq=+0`), `an4.209` (`dq=+1`, `sq=+0`), `an4.210` (`dq=+1`, `sq=+0`), `an4.223` (`dq=+1`, `sq=+0`), `an4.230` (`dq=-1`, `sq=+0`), `an4.265` (`dq=+1`, `sq=+0`), `an4.277-303` (`dq=+1`, `sq=+0`).
2. **Chú giải ngoặc đơn giữ nguyên theo bản khóa hash:** `an4.80:2.8` giữ *(Apaṇṇakavagga)*; `an4.106:1.1` bảo toàn ký hiệu `()` của bản gốc *Mahāsaṅgīti* Bilara.
3. **Hài hòa thuật ngữ `ānantariyaṁ`:** Ghi nhận biến thể tương đương giữa `an4.162:2.7–5.7` (*nhân duyên vô gián*) và `an4.163` (*sự vô gián*, tránh lẫn *anantarapaccaya*).
4. **Hài hòa văn phong `asasmīti` / `satasmīti` và `paṇṇāsaka`:** `an4.199:3.2` (*‘Ta hiện hữu’*) vs `an4.200:13.2` (*‘Ta là’*); `an4.200:19.5` (*Phần lớn thứ tư gồm năm mươi kinh kết thúc.*) vs `an4.253:2.5` (*Phần năm mươi kinh thứ năm kết thúc.*); đều khóa chặt nghĩa nguyên bản Pāli.
5. **Dị bản tên phẩm & nhân danh *Mahāsaṅgīti*:** `an4.220:2.6` giữ trung thực dị bản MS *Parisasobhaṇavaggo dutiyo.* (*Phẩm Làm Trang Nghiêm Hội Chúng, thứ hai.*), khác tiêu đề `:0.2` *Parisāvagga*; `an4.257` giữ đúng chính tả MS `Mālukyaputta` (không có `ṅ`, khớp `Mālukyaputtasutta`); `an4.249` (*Bahukārasutta*) được tách chuẩn khỏi tên tệp trùng của bản số hóa đối chiếu.
6. **Số học chuẩn xác & khép trọn Chương 4:** `an4.199` giữ `18 nội + 18 ngoại = 36 × 3 thời = 108` (*một trăm lẻ tám*); `an4.277-303:1.2` (`Tiṁsatimaṁ`) = `Thứ ba mươi.`; `an4.304-783:1.2` (`Dasuttarapañcasatimaṁ`) = `Thứ năm trăm mười.` (510); `an4.304-783:1.3–1.5` khép trọn *Rāgapeyyāla*, phần năm mươi kinh thứ năm và *Catukkanipātapāḷi* (*Chương Bốn Pháp*).
7. **Tổng số cảnh báo mềm Gate 2 trên toàn Tập 2:** `23` mục (toàn bộ là dương tính giả hợp lệ như đại từ sở hữu enclitic `no` hoặc câu điều kiện/đối lập); các mục tiêu biểu gồm: `an4_b02` / `an4.8:5.3` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='Tathāgataṁ patvā na te bhavanti,; `an4_b04` / `an4.22:1.4` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='‘sutaṁ netaṁ, bho gotama:' | VI=; `an4_b05` / `an4.24:8.3` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='Na tesu tādī sayasaṁvutesu,' | V; `an4_b07` / `an4.36:2.1` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='“Devo no bhavaṁ bhavissatī”ti?' ; `an4_b07` / `an4.36:2.3` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='“Gandhabbo no bhavaṁ bhavissatī”; `an4_b07` / `an4.36:2.5` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='“Yakkho no bhavaṁ bhavissatī”ti?; `an4_b07` / `an4.36:2.7` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='“Manusso no bhavaṁ bhavissatī”ti; `an4_b07` / `an4.36:3.1` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='“‘Devo no bhavaṁ bhavissatī’ti, ; `an4_b07` / `an4.36:3.3` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='‘Gandhabbo no bhavaṁ bhavissatī’; `an4_b07` / `an4.36:3.5` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='‘Yakkho no bhavaṁ bhavissatī’ti,; `an4_b07` / `an4.36:3.7` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='‘Manusso no bhavaṁ bhavissatī’ti; `an4_b08` / `an4.39:1.3` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='“bhavampi no gotamo yaññaṁ vaṇṇe ....
8. **Bảo toàn toàn vẹn dữ liệu gốc:** Toàn bộ 44/44 tệp `batches/*_final.json` (từ `an4_b01` đến `an4_b44`) được giữ nguyên bất biến; đạt 100% vệ sinh chính tả theo Hiến pháp `v1.1.0-LOCKED`, `0` ký tự lỗi `U+00D0`, `0` tham số URL ngoại lai.
