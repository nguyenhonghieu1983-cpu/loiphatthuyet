# BÁO CÁO KIỂM ĐỊNH & ĐỐI CHIẾU GIAI ĐOẠN 1 — PHIÊN 1C (KINH PHẬT THUYẾT NHƯ VẬY — ITIVUTTAKA)

- **Dự án:** Dịch Chuẩn Lời Phật Thuyết từ Nguyên bản Pāli (*Mahāsaṅgīti Tipiṭaka Buddhavasse 2500 — Bilara*) sang Tiếng Việt
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Phạm vi Phiên 1C:** Trọn bộ **112 bài kinh** (4 Chương / 11 Phẩm) của **Kinh Phật Thuyết Như Vậy (`Iti 1`–`Iti 112`)**, **2,961 mã đoạn nguyên tử Bilara khóa cứng 1–1** (**16 lô nguyên tử** × 3 Tác tử `T1–R1 mù–T2` = **48 Subagent**, `0%` nén ngữ cảnh, `0` lỗi cứng Gate 1 & Gate 2).

---

## 1. Bảng Tổng Hợp Kiểm Toán 7 Chốt Chặn & Kỷ Luật Không Nén Ngữ Cảnh (`Zero-Compaction`)

| Lô (`batch_id`) | Phạm vi | Số đoạn | T1 (0% Compact) | Gate 1 | R1 Mù (0% Compact) | T2 Phân xử (0% Compact) | Gate 2 | SHA-256 (12 ký tự) |
|---|---|---:|:---:|:---:|:---:|:---:|:---:|---|
| `iti_b01` | Chương 1 (Phẩm 1) | 194 | PASS | PASS | PASS | PASS | PASS | `7e3647737013` |
| `iti_b02` | Chương 1 (Phẩm 2) | 195 | PASS | PASS | PASS | PASS | PASS | `d95052531882` |
| `iti_b03` | Chương 1 (Phẩm 3) | 200 | PASS | PASS | PASS | PASS | PASS | `557f04854842` |
| `iti_b04` | Chương 2 (Phẩm 1) | 226 | PASS | PASS | PASS | PASS | PASS | `b3cd2c0c6683` |
| `iti_b05` | Chương 2 (Phẩm 2, phần 1) | 160 | PASS | PASS | PASS | PASS | PASS | `59a1c13ec6cd` |
| `iti_b06` | Chương 2 (Phẩm 2, phần 2) | 164 | PASS | PASS | PASS | PASS | PASS | `12425409e2e5` |
| `iti_b07` | Chương 3 (Phẩm 1) | 216 | PASS | PASS | PASS | PASS | PASS | `721cfc8cb850` |
| `iti_b08` | Chương 3 (Phẩm 2) | 216 | PASS | PASS | PASS | PASS | PASS | `855d78b4535c` |
| `iti_b09` | Chương 3 (Phẩm 3, phần 1) | 142 | PASS | PASS | PASS | PASS | PASS | `e9baeae89539` |
| `iti_b10` | Chương 3 (Phẩm 3, phần 2) | 175 | PASS | PASS | PASS | PASS | PASS | `b35f0396008a` |
| `iti_b11` | Chương 3 (Phẩm 4, phần 1) | 164 | PASS | PASS | PASS | PASS | PASS | `fdbbd435d54c` |
| `iti_b12` | Chương 3 (Phẩm 4, phần 2) | 169 | PASS | PASS | PASS | PASS | PASS | `abcd121d39f7` |
| `iti_b13` | Chương 3 (Phẩm 5, phần 1) | 159 | PASS | PASS | PASS | PASS | PASS | `af1f1a8b76f6` |
| `iti_b14` | Chương 3 (Phẩm 5, phần 2) | 153 | PASS | PASS | PASS | PASS | PASS | `74f1348e27d2` |
| `iti_b15` | Chương 4 (Brāhmaṇadhammayāgavagga, phần 1) | 199 | PASS | PASS | PASS | PASS | PASS | `0d0370e6ffc8` |
| `iti_b16` | Chương 4 (Brāhmaṇadhammayāgavagga, phần 2) | 229 | PASS | PASS | PASS | PASS | PASS | `52316532a7ca` |

- **Tổng hợp Hội đồng 3 Tác tử (16 lô trọn bộ Iti):** Giám định mù `R1` nêu **`341`** phát hiện cần rà soát; Phân xử viên `T2` chấp thuận / hiệu đính **`336`** điểm căn cứ ngữ căn Pāli & từ điển NCPED, và biên soạn **`211`** chú thích ngữ văn học chuyên sâu.

---

## 2. Điểm Hiệu Đính Ngữ Văn Học Tiêu Biểu (So Với Bản Cố HT. Thích Minh Châu)

### Iti 1 — Kinh Tham (*Lobhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti1:1.1` | *Vuttañhetaṁ bhagavatā vuttamarahatāti me sutaṁ:* | Ðiều này đã được Thế Tôn nói đến, đã được bậc A-la-hán nói đến, và tôi đã được nghe: | Điều này đã được Thế Tôn nói đến, đã được bậc A-la-hán nói đến, tôi đã nghe như vậy: | Chuẩn hóa chữ Đ (U+0110 thay cho ký tự Eth Ð U+00D0 do số hóa cũ) và khóa công thức mở đầu chuẩn theo nguyên văn Pāli 'vuttamarahatāti me sutaṁ:' (giữ sắc thái trích dẫn 'iti' = 'như vậy', áp dụng đồng bộ từ Iti 1 đến Iti 10). |
| `iti1:2.2` | *ahaṁ vo pāṭibhogo anāgāmitāya.* | Ta bảo đảm cho các Thầy không có tái sanh. | Ta bảo đảm cho các ông quả vị Bất Lai. | Hiệu đính pháp số trọng yếu: Pāli 'anāgāmitāya' là trạng thái/quả vị Bất Lai (không còn trở lại cõi dục này, tương ứng 'na punāyanti imaṁ lokaṁ' trong bài kệ), không phải 'không có tái sanh' nói chung dễ nhầm với quả A-la-hán; đồng thời loại bỏ phương ngữ 'sanh' (áp dụng cho toàn bộ Iti 1–Iti 6). |
| `iti1:2.3` | *Katamaṁ ekadhammaṁ?* | Thế nào là một pháp? | Một pháp ấy là gì? | Phản ánh sát đại từ nghi vấn chỉ định 'katamaṁ' (which one) trong ngữ cảnh hỏi chỉ định một pháp cần từ bỏ, đồng bộ cho toàn bộ Iti 1–Iti 6. |
| `iti1:2.7` | *Tatthetaṁ iti vuccati:* | Ở đây, điều này đã được nói đến. | Tại đây, điều này được nói đến như sau: | Thống nhất công thức chuyển tiếp chuẩn cho 'Tatthetaṁ iti vuccati:' (bản cũ dịch không nhất quán giữa dấu chấm/hai chấm và thì hiện tại/quá khứ rải rác trong Iti 1–Iti 10). |
| `iti1:3.3` | *Taṁ lobhaṁ sammadaññāya,* | Bậc thiền quán, chánh trí, / Từ bỏ tham ái ấy, | Chánh tri lòng tham ấy, | Khôi phục đối ứng ngữ nghĩa 1-1 theo từng phân đoạn Bilara ('Taṁ lobhaṁ sammadaññāya' ở 3.3 và 'pajahanti vipassino' ở 3.4 vốn bị đảo vị trí trong bản cũ), phản ánh đúng động từ quá khứ phân từ bất biến 'sammadaññāya' ('Chánh tri') và chuẩn hóa 'chúng sinh' ở 3.2 (áp dụng đồng bộ cho Iti 1–6 và Iti 9–10). |
| `iti1:4.1` | *Ayampi attho vutto bhagavatā, iti me sutanti.* | Ý nghĩa này được Thế Tôn nói đến, và tôi đã được nghe. | Ý nghĩa này cũng được Thế Tôn nói đến, tôi đã nghe như vậy. | Khôi phục nghĩa của trợ từ 'pi' ('cũng') trong 'Ayampi attho' và thống nhất 100% công thức kết thúc cho Iti 1–Iti 10 (bản cũ bỏ sót 'cũng' và biến thể không đều ở Iti 4 thành 'Ðây là ý nghĩa...'). |

### Iti 5 — Kinh Gièm Pha (*Makkhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti5:0.4` | *Makkhasutta* | Kinh Gièm Pha (và 'gièm pha' trong toàn bài Iti 5) | Kinh Miệt Thị | Hiệu đính sát từ nguyên Pāli 'makkha' (√mrakṣ, NCPED: depreciation of another’s worth — bôi xóa ân đức, hạ thấp giá trị người khác), phân biệt rõ với 'gièm pha' (pisuṇā). |
| `iti5:2.4` | *Makkhaṁ, bhikkhave, ekadhammaṁ pajahatha;* | Gièm pha, này các Tỷ kheo, là một pháp các Thầy hãy từ bỏ. | Này các Tỷ-kheo, hãy từ bỏ một pháp là miệt thị; | Sửa lỗi thiếu dấu gạch nối 'Tỷ kheo' thành chuẩn 'Tỷ-kheo' (lỗi tương tự xuất hiện ở Iti 6:2.4) và thống nhất cú pháp cho chuỗi Iti 1–Iti 6. |

### Iti 6 — Kinh Ngã Mạn (*Mānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti6:3.1` | *“Yena mānena mattāse,* | Với kiêu mạn kiêu căng, | “Bởi ngã mạn, say sưa, | Hiệu đính sát từ nguyên 'mānena mattāse' (say sưa bởi ngã mạn), ngắt rõ vế nhân quả bằng dấu phẩy đồng bộ với Iti 4–5 và thống nhất thuật ngữ 'ngã mạn'. |

### Iti 7 — Kinh Liễu Tri Tất Cả (*Sabbapariññāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti7:2.1` | *“Sabbaṁ, bhikkhave, anabhijānaṁ aparijānaṁ tattha cittaṁ avirājayaṁ appajahaṁ abhabbo dukkha...* | Này các Tỷ-kheo, ai không thắng tri, không liễu tri tất cả, ở đây tâm không ly tham, từ bỏ, không thể diệt được khổ đau. | “Này các Tỷ-kheo, ai không thắng tri, không liễu tri tất cả, không khiến tâm ly tham nơi đó, không từ bỏ, thì không thể đo... | Sửa lỗi sót phủ định nghiêm trọng trong bản cũ ('từ bỏ' thiếu chữ 'không' đối với Pāli 'appajahaṁ'), dịch đúng cấu trúc sai khiến 'tattha cittaṁ avirājayaṁ' ('không khiến tâm ly tham nơi đó' thay vì 'ở đây tâm không ly tham') và dịch sát 'dukkhakkhayāya' là 'đoạn tận khổ đau' (đồng bộ Iti 7–Iti 10). |
| `iti7:3.2` | *sabbatthesu na rajjati;* | Không nhiễm trước tất cả, | Nơi mọi sự vật không đắm say; | Dịch đủ hai thành tố trong định sở cách số nhiều 'sabbatthesu' (sabba + atthesu = nơi mọi sự vật/hiện tượng), kết hợp tách rạch ròi 'sabbaṁ' và 'sabbato' ở 3.1 ('Ai biết tất cả từ mọi mặt,'). |
| `iti7:3.4` | *sabbadukkhamupaccagā”ti.* | Và có thể vượt qua, / Tất cả mọi đau khổ. | Đã vượt thoát tất cả khổ đau.” | Hiệu đính thì quá khứ hoàn tất (aorist) của 'upaccagā' ('Đã vượt thoát', không phải khả năng 'có thể vượt qua') và khôi phục đúng cấu trúc 4 câu kệ khớp 1-1 với Bilara (bản cũ tách thành 8 dòng). |

### Iti 8 — Kinh Liễu Tri Ngã Mạn (*Mānapariññāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti8:3.4` | *āgantāro punabbhavaṁ.* | Nên hoan hỷ sanh hữu, / ... / Nên đi đến tái sanh. / ... / Họ vượt qua nhiếp phục, / Tất cả mọi đau khổ. | Họ lại trở về sự tái hữu. | Loại bỏ phương ngữ 'sanh', không tự thêm từ 'cõi' hay 'nhiếp phục' ngoài nguyên bản Pāli, giữ đúng liên kết từ nguyên 'hiện hữu' (bhave) – 'tái hữu' (punabbhavaṁ) và phân biệt 'pajā' (quần sinh) với 'sattā'. |

### Iti 10 — Kinh Liễu Tri Sân (*Dosapariññāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti10:2.2` | *Dosañca kho, bhikkhave, abhijānaṁ parijānaṁ tattha cittaṁ virājayaṁ pajahaṁ bhabbo dukkhakkh...* | Này các Tỷ-kheo, ai thắng liễu tri Sân, ở đây, tâm ly tham, từ bỏ, có thể diệt được khổ đau. | Trái lại, này các Tỷ-kheo, ai thắng tri, liễu tri sân, khiến tâm ly tham nơi đó và từ bỏ, thì có thể đoạn tận khổ đau.” | Khôi phục chữ 'tri' bị rớt trong 'thắng tri, liễu tri', dịch rõ sắc thái tương phản của 'ca kho' ('Trái lại,') tách gọn hô ngữ và đồng bộ cho cả 4 bài Iti 7–Iti 10. |
| `iti10:4.3` | *Pāṭibhogavaggo paṭhamo.* | (Lược bỏ dòng kết bài, tên phẩm kết thúc và kệ tóm tắt phẩm) | Phẩm Thứ Nhất: Phẩm Bảo Đảm. | Bổ sung đầy đủ toàn bộ các phân đoạn kết thúc theo Mahāsaṅgīti Bilara và diễn đạt chính xác cấu trúc đồng vị 'Pāṭibhogavaggo paṭhamo' tránh hiểu nhầm thành 'Phẩm Bảo Đảm số 1'. |

### Iti 11 — Kinh Liễu Tri Si (*Mohapariññāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti11:1.1` | *Vuttañhetaṁ bhagavatā vuttamarahatāti me sutaṁ:* | Ðiều này đã được Thế Tôn nói đến, đã được bậc A-la-hán nói đến, và tôi đã được nghe: | Điều này đã được Thế Tôn nói đến, đã được bậc A-la-hán nói đến, tôi đã nghe như vậy: | Sửa mã ký tự lỗi 'Ð' (U+00D0) thành 'Đ' (U+0110) và chuẩn hóa theo công thức khóa [TM] bám sát nguyên văn 'iti me sutaṁ' (tôi đã nghe như vậy) trên toàn bộ Iti 11–20. |
| `iti11:3.2` | *sattā gacchanti duggatiṁ;* | Chúng sanh đi ác thú, | Chúng sinh đi đến cõi ác thú; | Chuẩn hóa chính tả toàn dân v1.1.0-LOCKED: thay phương ngữ 'sanh' bằng 'sinh' trên toàn bộ các đoạn tương ứng ở Iti 11–20. |

### Iti 14 — Kinh Vô Minh Triền Cái (*Avijjānīvaraṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti14:2.1` | *“Nāhaṁ, bhikkhave, aññaṁ ekanīvaraṇampi samanupassāmi yena nīvaraṇena nivutā pajā dīgharatta...* | Này các Tỷ-kheo, Ta không thấy một triền cái nào khác, do bị bao trùm bởi triền cái ấy, chúng sanh trong một thời gian dài, lưu chuyển. Này các Tỷ-kheo, tức là Vô minh triền cái. | “Này các Tỷ-kheo, Ta không thấy một triền cái nào khác mà khi bị bao trùm bởi triền cái ấy, quần sinh phải rong ruổi, lưu ... | Bổ sung động từ 'sandhāvanti' (rong ruổi) bị lược sót, nối mạch so sánh 'yathayidaṁ', phân biệt 'pajā' (quần sinh) với 'sattā' (chúng sinh) và lược chữ 'này' thừa trước hô ngữ sau phân xử T2. |

### Iti 15 — Kinh Khát Ái Kiết Sử (*Taṇhāsaṁyojanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti15:4.4` | *Sato bhikkhu paribbaje”ti.* | Tỷ-kheo giữ chánh niệm, / Bỏ gia đình xuất gia, / Sống nếp sống như vậy. | Tỷ-kheo nên chánh niệm du hành.” | Bản HT. Thích Minh Châu diễn giải thêm 2 dòng không có trong nguyên bản Pāli cho động từ 'paribbaje'; hiệu đính về đúng 1 dòng 1–1 và phục hồi thức nguyện vọng (optative: 'nên du hành') sau phân xử T2. |

### Iti 16 — Kinh Hữu Học Thứ Nhất (*Paṭhamasekhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti16:2.1` | *“Sekhassa, bhikkhave, bhikkhuno appattamānasassa anuttaraṁ yogakkhemaṁ patthayamānassa vihar...* | sau khi làm thành nội chi phần, Ta không thấy một chi phần nào khác, được nhiều lợi ích như vậy, này các Tỷ-kheo, tức là Như lý tác ý. | “Này các Tỷ-kheo, đối với vị Tỷ-kheo hữu học chưa thành tựu tâm nguyện, đang sống mong cầu vô thượng an ổn khỏi các ách ph... | Sửa lối dịch quá sát chữ 'ajjhattikaṁ aṅganti karitvā' (xét về nội chi phần), chuẩn hóa 'yogakkhemaṁ' (an ổn khỏi các ách phược) và bỏ trùng âm 'như là như lý tác ý' sau phân xử T2. |
| `iti16:2.2` | *Yoniso, bhikkhave, bhikkhu manasi karonto akusalaṁ pajahati, kusalaṁ bhāvetī”ti.* | Này các Tỷ-kheo, vị Tỷ-kheo tác như lý tác ý, từ bỏ bất thiện, tu tập thiện. | Này các Tỷ-kheo, vị Tỷ-kheo thực hành như lý tác ý thì từ bỏ điều bất thiện và tu tập điều thiện.” | Sửa lỗi lặp từ số hóa 'tác như lý tác ý', chuẩn hóa tính từ danh từ hóa giống trung 'akusalaṁ / kusalaṁ' thành 'điều bất thiện / điều thiện' nhất quán với Iti 17:2.2, và sửa lỗi đánh máy phần kệ. |

### Iti 17 — Kinh Hữu Học Thứ Hai (*Dutiyasekhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti17:3.4` | *sampajāno patissato;* | Tỉnh giấc và chánh niệm, | Tỉnh giác và giữ vững chánh niệm; | Hiệu đính lỗi chính tả/số hóa 'Tỉnh giấc' trong bản HT. Thích Minh Châu thành 'Tỉnh giác' đúng nghĩa 'sampajāno'. |

### Iti 18 — Kinh Phá Hòa Hợp Tăng (*Saṅghabhedasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti18:2.5` | *Tattha appasannā ceva nappasīdanti, pasannānañca ekaccānaṁ aññathattaṁ hotī”ti.* | Ở tại đấy, những người không hòa hợp, không đi đến hòa hợp và những người có hòa hợp, sự nhất trí đi đến nơi khác. | Khi ấy, những người chưa tịnh tín thì không khởi sinh tịnh tín, còn một số người đã tịnh tín thì lại sinh tâm đổi khác.” | Hiệu đính sai lệch ngữ nghĩa quan trọng: 'appasannā' / 'pasannānaṁ' (từ động từ pasīdati) nghĩa là người chưa tịnh tín / đã tịnh tín, không phải 'không hòa hợp / có hòa hợp'; 'ekaccānaṁ aññathattaṁ' là một số người đổi thay tâm ý. |
| `iti18:3.4` | *Yogakkhemā padhaṁsati;* | Rơi rớt, vượt ra khỏi. / An ổn khỏi khổ ách; | Rơi khỏi an ổn thoát ách phược; | Sửa lỗi dịch 'padhaṁsati' thành 'vượt ra khỏi' (ngược nghĩa), sửa lỗi dấu chấm giữa câu ở bản số hóa và lược chữ 'chốn' không có trong Pāli cho khớp nhịp kệ. |

### Iti 19 — Kinh Hòa Hợp Tăng (*Saṅghasāmaggīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti19:2.1` | *“Ekadhammo, bhikkhave, loke uppajjamāno uppajjati bahujanahitāya bahujanasukhāya bahuno jana...* | khi khởi lên đem lại hạnh phúc cho nhiều người, đem lại lợi ích cho nhiều người, không đem lại lợi ích cho nhiều người, không đem lại bất hạnh, đau khổ cho chư Thiên và loài Người. | “Này các Tỷ-kheo, có một pháp khi sinh khởi ở đời thì sinh khởi đem lại lợi ích cho nhiều người, hạnh phúc cho nhiều người... | Hiệu đính lỗi phủ định sai nghiêm trọng trong bản HT. Thích Minh Châu và chuẩn hóa tặng cách hệ quả '-āya' thành 'đem lại' đối xứng với 'đưa đến' ở Iti 18:2.1. |
| `iti19:2.5` | *Tattha appasannā ceva pasīdanti, pasannānañca bhiyyobhāvo hotī”ti.* | Ở tại đây, những người không hòa hợp đi đến hòa hợp, và những người hòa hợp lại càng hòa hợp hơn nữa. | Khi ấy, những người chưa tịnh tín liền khởi sinh tịnh tín, còn những người đã tịnh tín thì lòng tịnh tín càng thêm tăng tr... | Hiệu đính sai lệch ngữ nghĩa tương tự Iti 18:2.5: 'appasannā ceva pasīdanti, pasannānañca bhiyyobhāvo hoti' nói về sự phát sinh và tăng trưởng lòng tịnh tín, không phải hòa hợp. |

### Iti 20 — Kinh Tâm Ô Nhiễm (*Paduṭṭhacittasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti20:2.2` | *‘imamhi cāyaṁ samaye puggalo kālaṁ kareyya yathābhataṁ nikkhitto evaṁ niraye’.* | và nếu trong thời gian này, người này mạng chung, như vậy tương xứng người này bị rơi vào địa ngục. | ‘Nếu người này mạng chung ngay vào thời điểm này, thì chắc chắn rơi vào địa ngục, như thể bị mang đến đặt xuống vậy.’ | Hiệu đính thành ngữ Pāli 'yathābhataṁ nikkhitto evaṁ niraye' (được bài kệ 20:5.1 giải thích trực tiếp là 'yathā haritvā nikkhipeyya': như thể mang đến rồi đặt xuống), thay vì dịch 'tương xứng' ở bản HT. Thích Minh Châu. |
| `iti20:2.5` | *Cetopadosahetu kho pana, bhikkhave, evam’idhekacce sattā kāyassa bhedā paraṁ maraṇā apāyaṁ d...* | Này các Tỷ-kheo, vì nhân tâm ác ý, như vậy ở đây một số loài hữu tình su khi thân hoại mạng chung bị sanh vào cõi ác, ác thú, đọa xứ, địa ngục. | Chính như vậy, này các Tỷ-kheo, do nhân tâm ác uế mà ở đây một số chúng sinh, sau khi thân hoại mạng chung, phải sinh vào ... | Sửa lỗi đánh máy 'su khi' thành 'sau khi', 'sanh' thành 'sinh', phục hồi tiểu từ 'kho pana ... evaṁ' ('Chính như vậy') và thống nhất thuật ngữ 'paduṭṭhacitta / cetopadosa' thành 'tâm ác uế' (phân biệt với 'saṅkiliṭṭhacitta' ô nhiễm) trên toàn bài Iti 20. |
| `iti20:7.0` | *Tassuddānaṁ* | (Lược bỏ hoàn toàn kết phẩm và kệ tóm tắt Uddāna) | Kệ tóm tắt phẩm này: | Bổ sung đầy đủ các đoạn kết bài (iti11:4.2..iti20:6.2), kết phẩm (iti20:6.3) và kệ tóm tắt Uddāna (iti20:7.0..7.4) có trong nguyên bản Bilara Pāli nhưng không có trong bản HT. Thích Minh Châu. |

### Iti 21 — Kinh Tâm Tịnh Tín (*Pasannacittasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti21:2.1` | *“Idhāhaṁ, bhikkhave, ekaccaṁ puggalaṁ pasannacittaṁ evaṁ cetasā ceto paricca pajānāmi:* | với tâm của Ta, Ta rõ biết tâm của một người thiện ý như vậy | “Ở đây, này các Tỷ-kheo, với tâm của Ta, Ta bao quát rõ biết tâm của một hạng người có tâm tịnh tín như sau: | Sát nghĩa Pāli pasannacitta (tâm tịnh tín, đồng bộ với tiêu đề Kinh Tâm Tịnh Tín) và paricca (bao quát rõ biết). |
| `iti21:2.2` | *‘imamhi cāyaṁ samaye puggalo kālaṁ kareyya yathābhataṁ nikkhitto evaṁ sagge’.* | như vậy tương xứng, người này được sanh lên thiên giới. | ‘Nếu ngay trong thời điểm này, người ấy mạng chung, thì sẽ vào cõi trời như thể được mang đến đặt vào vậy.’ | Hiệu đính yathābhataṁ nikkhitto theo nghĩa trực tiếp (như được mang đến đặt vào), bỏ từ 'chắc chắn' ngoài nguyên bản Pāli và chuẩn hóa chính tả toàn dân. |
| `iti21:2.5` | *Cetopasādahetu kho pana, bhikkhave, evam’idhekacce sattā kāyassa bhedā paraṁ maraṇā sugatiṁ ...* | được sanh vào thiện thú, thiên giới, cõi đời này. | Chính do nhân tâm tịnh tín ấy, này các Tỷ-kheo, như vậy ở đây có một số chúng sinh, sau khi thân hoại mạng chung, được tái... | Hiệu đính lỗi dịch sai 'saggaṁ lokaṁ' thành 'thiên giới, cõi đời này' (thực chất là một cụm chỉ 'cõi trời') và đổi 'sanh' thành 'sinh'. |

### Iti 22 — Kinh Lòng Từ (*Mettasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti22:2.4` | *Satta vassāni mettacittaṁ bhāvetvā satta saṁvaṭṭavivaṭṭakappe nayimaṁ lokaṁ punarāgamāsiṁ.* | trong bảy tăng kiếp và hoại kiếp. | Sau khi tu tập tâm từ trong bảy năm, suốt bảy kiếp hoại và thành, Ta đã không trở lại thế giới này. | Hiệu đính thuật ngữ vũ trụ học: saṁvaṭṭavivaṭṭakappe là 'kiếp hoại và thành' (thu hẹp và mở rộng), không phải 'tăng kiếp và hoại kiếp'. |
| `iti22:2.5` | *Saṁvaṭṭamāne sudaṁ, bhikkhave, kappe ābhassarūpago homi;* | Trong thời kỳ kiếp tăng, Ta là chư Thiên Quang Âm; | Này các Tỷ-kheo, khi kiếp đang hoại, Ta sinh lên cõi Quang Âm; | Hiệu đính lỗi đảo ngược nghiêm trọng: saṁvaṭṭamāne kappe là 'khi kiếp đang hoại' (không phải kiếp tăng), mới đúng quy luật chúng sinh lên cõi Quang Âm khi thế giới hoại. |
| `iti22:2.6` | *vivaṭṭamāne kappe suññaṁ brahmavimānaṁ upapajjāmi.* | Trong thời kỳ kiếp giảm, Ta sanh trong lâu đài trống không ở Phạm Thiên. | khi kiếp đang thành, Ta tái sinh vào cung điện Phạm thiên trống không. | Hiệu đính lỗi đảo ngược nghiêm trọng: vivaṭṭamāne kappe là 'khi kiếp đang thành' (không phải kiếp giảm), khi cung điện Phạm thiên trống không mới hình thành; chuẩn hóa 'tái sinh' và 'Phạm thiên'. |
| `iti22:4.4` | *‘tiṇṇaṁ kho me idaṁ kammānaṁ phalaṁ, tiṇṇaṁ kammānaṁ vipāko, yenāhaṁ etarahi evaṁmahiddhiko ...* | do vậy Ta nay đựơc đại thần lực như vậy, đại uy lực như vậy. | ‘Đây là quả của ba nghiệp, là dị thục của ba nghiệp của Ta, khiến nay Ta có đại thần lực như vậy, có đại uy lực như vậy, t... | Sửa lỗi chính tả số hóa 'đựơc' -> 'được' và giữ cấu trúc nguyên bản Pāli. |

### Iti 23 — Kinh Lợi Ích Cả Hai (*Ubhayatthasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti23:2.1` | *“Ekadhammo, bhikkhave, bhāvito bahulīkato ubho atthe samadhigayha tiṭṭhati—* | đem lại hai lợi ích, an trú ngay hiện tại và lợi ích cho tương lai. | “Này các Tỷ-kheo, có một pháp khi được tu tập, được làm cho sung mãn, sẽ nắm giữ trọn vẹn cả hai lợi ích: | Hiệu đính cấu trúc Pāli: ubho atthe samadhigayha tiṭṭhati (nắm giữ trọn vẹn cả hai lợi ích) không gộp 'tiṭṭhati' thành 'an trú ngay hiện tại'. |
| `iti23:2.7` | *Etamatthaṁ bhagavā avoca.* | Thế Tôn đã nói lên lợi ích này. | Thế Tôn đã nói lên ý nghĩa này. | Thống nhất công thức khóa [TM] cho Etamatthaṁ bhagavā avoca. |

### Iti 24 — Kinh Đống Xương (*Aṭṭhipuñjasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti24:2.1` | *“Ekapuggalassa, bhikkhave, kappaṁ sandhāvato saṁsarato siyā evaṁ mahā aṭṭhikaṅkalo aṭṭhipuñj...* | Các xương của một người, này các Tỷ-kheo, chạy dài, lưu chuyển có thể lớn như một đồi xương, một chồng xương, một đống xương, như núi Vepulla này, nếu có người thâu người lượm xương lại | “Này các Tỷ-kheo, khối xương, đống xương, chồng xương của một người rong ruổi luân hồi trong một kiếp có thể lớn bằng núi ... | Bổ sung 'kappaṁ' (trong một kiếp) bị lược mất trong bản Minh Châu, hiệu đính 'aṭṭhikaṅkalo' là 'khối xương' theo Sớ giải (aṭṭhisaṅghāto) và sửa lỗi đánh máy. |
| `iti24:4.1` | *So kho panāyaṁ akkhāto,* | Ðó tức là núi lớn, / Gọi núi Vepulla, | Núi ấy đã được nêu, | Khóa đúng chủ ngữ ngữ pháp Pāli 'So kho panāyaṁ akkhāto, vepullo pabbato mahā' (chỉ ngọn núi lớn Vepulla, không phải đống xương) và bảo toàn tính từ 'mahā'. |
| `iti24:4.4` | *magadhānaṁ giribbaje.* | Thành núi Magadha, | Sơn Thành Ma-kiệt-đà. | Chuẩn hóa địa danh theo Hiến pháp v1.1.0-LOCKED (Magadha -> Ma-kiệt-đà, Giribbaja -> Sơn Thành) và giữ chuẩn nhịp kệ 5 chữ. |
| `iti24:5.1` | *Yato ca ariyasaccāni,* | Người thấy bốn sự thật, | Và khi các Thánh đế, | Chuẩn hóa thuật ngữ khóa cứng ariyasaccāni -> các Thánh đế. |

### Iti 25 — Kinh Nói Dối (*Musāvādasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti25:2.1` | *“Ekadhammaṁ atītassa, bhikkhave, purisapuggalassa nāhaṁ tassa kiñci pāpakammaṁ akaraṇīyanti ...* | Phàm một người nào đã vi phạm một pháp, Ta nói rằng không có ác nghiệp nào vị ấy không làm được. | “Này các Tỷ-kheo, đối với một con người đã vi phạm một pháp, Ta nói rằng không có ác nghiệp nào mà người ấy không thể làm. | Bổ sung hô ngữ 'bhikkhave' (này các Tỷ-kheo) bị lược trong bản Minh Châu và giữ đúng sắc thái phân từ khả năng 'akaraṇīyaṁ' (không thể làm). |

### Iti 26 — Kinh Bố Thí (*Dānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti26:2.3` | *Yasmā ca kho, bhikkhave, sattā na evaṁ jānanti dānasaṁvibhāgassa vipākaṁ yathāhaṁ jānāmi, ta...* | Do vậy, này các Tỷ-kheo, nếu các chúng sanh không biết như Ta đã biết quả dị thục của san sẻ bố thí họ sẽ thọ hưởng, không có bố thí | Nhưng vì chúng sinh không biết được quả dị thục của sự bố thí và san sẻ như Ta biết, này các Tỷ-kheo, nên họ ăn mà không b... | Hiệu đính cấu trúc nhân quả hiện thực 'Yasmā ... tasmā' (vì ... nên ...), đúng thì hiện tại 'jānāmi' (như Ta biết) và nghĩa 'bhuñjanti' (ăn). |
| `iti26:5.2` | *dakkhiṇeyyesu dakkhiṇaṁ;* | Kính lễ người đáng kính, | Cúng dường bậc xứng đáng; | Hiệu đính sát nguyên bản Pāli dakkhiṇeyyesu dakkhiṇaṁ (cúng dường vật thí đến những bậc đáng cúng dường). |
| `iti26:5.3` | *Ito cutā manussattā,* | Từ đãy xả, từ bỏ, | Từ cõi người mạng chung, | Sửa lỗi số hóa 'đãy' và dịch chuẩn ito cutā manussattā (mạng chung từ cõi người). |

### Iti 27 — Kinh Tu Tập Lòng Từ (*Mettābhāvanāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti27:3.1` | *Seyyathāpi, bhikkhave, yā kāci tārakarūpānaṁ pabhā sabbā tā candiyā pabhāya kalaṁ nāgghanti ...* | Ánh sáng của mặt trăng vượt quả ánh sáng của chùm sao | Này các Tỷ-kheo, ví như ánh sáng của tất cả các vì sao đều không bằng một phần mười sáu ánh sáng của mặt trăng; chính ánh ... | Sửa lỗi chính tả số hóa 'vượt quả' -> 'vượt trội'. |
| `iti27:4.1` | *Seyyathāpi, bhikkhave, vassānaṁ pacchime māse saradasamaye viddhe vigatavalāhake deve ādicco...* | [Bản điện tử Minh Châu bị lặp hai đoạn ví dụ mặt trời mùa thu liền nhau] | Này các Tỷ-kheo, ví như vào tháng cuối mùa mưa, tiết mùa thu, khi bầu trời trong sáng không còn mây mù, mặt trời vươn lên ... | Loại bỏ đoạn lặp dư do lỗi biên tập/số hóa trong bản Minh Châu, bám sát 1-1 nguyên bản Pāli Mahāsaṅgīti. |
| `iti27:6.2` | *appamāṇaṁ paṭissato;* | Không phóng dật chánh niệm, | Vô lượng, có chánh niệm; | Hiệu đính lỗi nhầm từ nguyên Pāli: appamāṇaṁ nghĩa là 'vô lượng' (bổ nghĩa cho mettaṁ), không phải appamāda (không phóng dật). |
| `iti27:8.4` | *Sammāpāsaṁ vājapeyyaṁ niraggaḷaṁ.* | Quăng cọc, rượu chiến thắng, / Lễ chốt cửa dẹp lại, | Lễ quăng cọc, lễ rượu thắng, lễ thí rộng không ngăn. | Hiệu đính nghĩa 'niraggaḷaṁ' (lễ thí rộng không ngăn/không then cài), làm rõ đủ danh xưng ba đại tế lễ Vệ-đà và khóa đúng 1-1 phân đoạn. |
| `iti27:12.0` | *Tassuddānaṁ* | [Bản điện tử Minh Châu lược bỏ toàn bộ kệ tóm tắt Uddāna và dòng kết Chương Một Pháp] | Kệ tóm tắt phẩm này: | Dịch đầy đủ kệ tóm tắt phẩm thứ ba (iti27:11.3–13.5) theo nguyên bản Pāli Mahāsaṅgīti. |

### Iti 28 — Kinh Sống Khổ Đau (*Dukkhavihārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti28:2.1` | *“Dvīhi, bhikkhave, dhammehi samannāgato bhikkhu diṭṭheva dhamme dukkhaṁ viharati savighātaṁ ...* | sống khổ đau với ưu não, với nhiệt não, với bức bách; | “Này các Tỷ-kheo, vị Tỷ-kheo đầy đủ hai pháp thì ngay trong hiện tại sống trong khổ đau, có bức não, có ưu não, có nhiệt não; | Khôi phục đúng trật tự gốc Pāli (savighātaṁ saupāyāsaṁ sapariḷāhaṁ) và chuẩn hóa vighāta = “bức não” thay cho “hoạn nạn” ở bản nháp T1 (áp dụng đồng bộ cho iti28:2.5, iti29:2.1, iti29:2.5). |
| `iti28:2.4` | *Indriyesu aguttadvāratāya ca, bhojane amattaññutāya ca.* | Không hộ trì các căn và không tiết độ trong ăn uống. | Không hộ trì các cửa căn và không tiết độ trong ăn uống. | Nguyên bản Pāli là 'indriyesu aguttadvāratāya' có yếu tố 'dvāra' (cửa), bản cũ lược mất chữ 'cửa'; khôi phục để sát gốc và khớp với 'dvārāni' ở bài kệ. |
| `iti28:4.2` | *indriyesu asaṁvuto;* | Ðau khổ về thân thể, / Các căn không hộ trì, / Ðau khổ về tâm tư | các căn không chế ngự; | Bản cũ đảo vị trí câu 4.2 ('indriyesu asaṁvuto') với nửa đầu câu 4.3 ('kāyadukkhaṁ') và dịch trùng 'không hộ trì' thay vì 'không chế ngự' (asaṁvuto). Bản mới khôi phục đúng trật tự 1-1 và sắc thái từ nguyên. |
| `iti28:5.3` | *Divā vā yadi vā rattiṁ,* | Dầu là đêm hay ngày, | dù ngày hay dù đêm, | Nguyên bản Pāli là 'divā vā yadi vā rattiṁ' (ngày trước, đêm sau); chỉnh lại đúng trật tự gốc (tương tự ở iti29:5.3). |

### Iti 29 — Kinh Sống An Lạc (*Sukhavihārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti29:2.4` | *Indriyesu guttadvāratāya ca, bhojane mattaññutāya ca.* | Hộ trì các căn và tiết độ trong ăn uống. | Hộ trì các cửa căn và tiết độ trong ăn uống. | Khôi phục chữ 'cửa' từ 'guttadvāratāya' cho chuẩn xác và đối xứng với iti28:2.4. |

### Iti 30 — Kinh Pháp Khiến Hối Hận (*Tapanīyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti30:2.3` | *Idha, bhikkhave, ekacco akatakalyāṇo hoti, akatakusalo, akatabhīruttāṇo, katapāpo, kataluddo...* | làm điều ác, ngoan cố trong việc làm, làm điều không thiện. | Ở đây, này các Tỷ-kheo, có người không làm điều lành, không làm điều thiện, không tạo chỗ che chở cho người sợ hãi, làm đi... | Hiệu đính từ nguyên: 'kataluddo' (ludda = hung bạo, tàn ác) bị dịch chệch thành 'ngoan cố trong việc làm'; 'katakibbiso' (kibbisa = tội lỗi, ác nghiệp) dịch rõ hơn 'điều không thiện'. |
| `iti30:2.4` | *So ‘akataṁ me kalyāṇan’tipi tappati, ‘kataṁ me pāpan’tipi tappati.* | Người ấy bị nung nấu bởi ý nghĩ: "Ta đã làm điều ác". | Người ấy bị nung nấu hối hận khi nghĩ: ‘Ta đã không làm điều lành’, và cũng bị nung nấu hối hận khi nghĩ: ‘Ta đã làm điều ... | Khôi phục vế đầu bị lược trong bản số hóa cũ và chuẩn hóa ngoặc trích dẫn nội tâm lồng bên trong lời thoại sang ngoặc đơn cong ‘...’ đúng nguyên bản Pāli (áp dụng đồng bộ cho iti31:2.4). |
| `iti30:2.5` | *Ime kho, bhikkhave, dve dhammā tapanīyā”ti.* | Này các Tỷ-kho, hai pháp này làm cho nung nấu. | Này các Tỷ-kheo, chính hai pháp này khiến nung nấu hối hận.” | Sửa lỗi đánh máy 'Tỷ-kho' trong bản số hóa cũ và làm rõ sắc thái 'tapanīyā' (nung nấu hối hận). |
| `iti30:4.2` | *katvānākusalaṁ bahuṁ;* | Làm các điều bất thiện, | lại làm nhiều nghiệp bất thiện; | Khôi phục lượng từ 'bahuṁ' (nhiều) bị lược trong bản cũ. |

### Iti 31 — Kinh Pháp Không Hối Hận (*Atapanīyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti31:0.4` | *Atapanīyasutta* | Không Nung Nấu (Atapanīya) | Kinh Pháp Không Khiến Hối Hận | Làm rõ hậu tố động tính từ sai khiến -anīya và đối xứng chặt chẽ với nhan đề iti30:0.4 (“Kinh Pháp Khiến Hối Hận”). |
| `iti31:2.3` | *Idha, bhikkhave, ekacco katakalyāṇo hoti, katakusalo, katabhīruttāṇo, akatapāpo, akataluddo,...* | không làm điều ác, không ngoan cố trong việc làm, làm điều thiện. | Ở đây, này các Tỷ-kheo, có người làm điều lành, làm điều thiện, tạo chỗ che chở cho người sợ hãi, không làm điều ác, không... | Hiệu đính hai lỗi dịch trong bản cũ: 'akataluddo' là không làm điều hung bạo (không phải 'ngoan cố') và 'akatakibbiso' là phủ định 'không làm điều tội lỗi' (bản cũ dịch thành khẳng định 'làm điều thiện'). |
| `iti31:3.2` | *vacīduccaritāni ca;* | Từ bỏ thân làm ác, / Hay nói các lời ác, | và các khẩu ác hạnh; | Nguyên bản là 'kāyaduccaritaṁ hitvā, vacīduccaritāni ca' (từ bỏ thân ác hạnh và các khẩu ác hạnh). Bản cũ dịch 'Hay nói các lời ác' gây hiểu nhầm là vẫn nói lời ác. |

### Iti 32 — Kinh Giới Thứ Nhất (*Paṭhamasīlasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti32:2.1` | *“Dvīhi, bhikkhave, dhammehi samannāgato puggalo yathābhataṁ nikkhitto evaṁ niraye.* | một người như vậy tương xứng bị rơi vào địa ngục. | “Này các Tỷ-kheo, một người đầy đủ hai pháp thì bị đặt vào địa ngục như thể bị đưa đến đó vậy. | Sát thành ngữ Pāli yathābhataṁ nikkhitto evaṁ niraye, bỏ lỗi lặp chữ “đặt” và danh từ thêm “vật” của bản nháp T1 (đồng bộ ở iti32:2.4 và đối xứng ở iti33:2.1, 2.4). |

### Iti 33 — Kinh Giới Thứ Hai (*Dutiyasīlasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti33:2.4` | *Imehi kho, bhikkhave, dvīhi dhammehi samannāgato puggalo yathābhataṁ nikkhitto evaṁ sagge”ti.* | (Lặp hai lần câu 'Thế nào là hai? Giới hiền thiện và Kiến hiền thiện. Ðầy đủ hai pháp này, này các Tỷ-kheo, một người như vậy tương xứng được sanh lên thiên giới.') | Này các Tỷ-kheo, một người đầy đủ hai pháp này thì được đặt vào cõi trời như thể được đưa đến đó vậy.” | Xóa bỏ đoạn bị nhân đôi do lỗi số hóa trong bản điện tử cũ và chuẩn hóa chính tả 'sinh' thay 'sanh', chữ 'Đ' chuẩn thay 'Ð'. |

### Iti 34 — Kinh Nhiệt Tâm (*Ātāpīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti34:2.1` | *“Anātāpī, bhikkhave, bhikkhu anottāpī abhabbo sambodhāya, abhabbo nibbānāya, abhabbo anuttar...* | không có nhiệt tình, không có sợ hãi, không có thể chứng được Chánh giác, | “Này các Tỷ-kheo, vị Tỷ-kheo không nhiệt tâm, không biết ghê sợ tội lỗi thì không có khả năng chứng đắc giác ngộ, không có... | Chuẩn hóa thuật ngữ: 'ātāpī' = nhiệt tâm (khớp tên kinh), 'ottāpī' = biết ghê sợ tội lỗi (tránh nhầm với nỗi sợ thông thường), và thống nhất 'sambodhi' = giác ngộ (bản cũ lúc dịch 'Chánh giác', lúc 'giác ngộ', trong kệ dịch trội thành 'Chánh-Đẳng-Giác'). |
| `iti34:3.6` | *phuṭṭhuṁ sambodhimuttamaṁ.* | Tối thượng Chánh-Ðẳng-Giác. | chạm đến sự giác ngộ tối thượng. | Nguyên bản là 'sambodhimuttamaṁ' (sự giác ngộ tối thượng), không có tiền tố 'sammā-' như 'sammāsambodhi' (Chánh Đẳng Giác); tương tự ở iti34:4.4 ('sambodhimanuttaraṁ'). |

### Iti 35 — Kinh Không Lừa Dối Thứ Nhất (*Paṭhamajananakuhanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti35:2.1` | *“Nayidaṁ, bhikkhave, brahmacariyaṁ vussati janakuhanatthaṁ, na janalapanatthaṁ, na lābhasakk...* | không vì mục đích được lợi ích, lợi dưỡng, cung kính, danh vọng, ... "Mong rằng quần chúng biết đến ta như vậy". | “Này các Tỷ-kheo, đời sống Phạm hạnh này được sống không phải vì mục đích lừa dối quần chúng, không phải vì mục đích nịnh ... | Hiệu đính cấu trúc hợp từ lābhasakkārasilokānisaṁsatthaṁ (ānisaṁsa = lợi ích từ ba điều ấy) và chuẩn hóa ngoặc đơn cong ‘...’ cho trích dẫn nội tâm (đồng bộ với iti36:2.1). |
| `iti35:3.2` | *brahmacariyaṁ anītihaṁ;* | Không kể người nói gì, | đời sống Phạm hạnh không dựa trên lời truyền khẩu, | Hiệu đính lỗi từ nguyên: 'anītihaṁ' (na + itiha) bổ nghĩa cho 'brahmacariyaṁ', nghĩa là không dựa trên truyền thuyết/lời truyền khẩu, không phải 'không kể người nói gì' (tương tự ở iti36:3.2, đồng thời sửa lỗi đánh máy 'ngưòi', 'điêù' ở iti36). |
| `iti35:3.4` | *nibbānogadhagāminaṁ.* | Ðưa đến chứng Niết-bàn. | đưa đến thể nhập Niết-bàn. | Khôi phục đúng cú pháp Pāli khổ kệ 3 (brahmacariyaṁ anītihaṁ ... nibbānogadhagāminaṁ đều là tân ngữ/bổ ngữ của adesayi so bhagavā), không thêm danh từ “con đường” ngoài nguyên bản, và thống nhất pahāna = “đoạn trừ” (đồng bộ ở iti36:3.2–3.4). |
| `iti35:4.5` | *Dukkhassantaṁ karissanti,* | Sẽ làm khổ lắng dịu, | sẽ chấm dứt mọi khổ đau, | Nguyên bản 'dukkhassantaṁ karissanti' nghĩa là làm chấm dứt/đoạn tận khổ đau ('anta' = tận cùng), mạnh và dứt khoát hơn 'làm khổ lắng dịu' (tương tự ở iti36:4.5). |

### Iti 37 — Kinh Hỷ Lạc (*Somanassasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti37:0.4` | *Somanassasutta* | Hỷ Lạc (Somanassa) | Kinh Hoan Hỷ | Nhan đề gốc chỉ có somanassa (tâm hỷ/hoan hỷ), tách bạch với hợp từ sukhasomanassa (lạc và hỷ) ở chính văn iti37:2.1. |
| `iti37:2.1` | *“Dvīhi, bhikkhave, dhammehi samannāgato bhikkhu diṭṭheva dhamme sukhasomanassabahulo viharat...* | như lý nỗ lực để diệt tận các lậu hoặc. | “Này các Tỷ-kheo, vị Tỷ-kheo đầy đủ hai pháp thì ngay trong hiện tại sống với nhiều lạc và hỷ, và vị ấy đã thiết lập nền t... | Sát nghĩa nguyên bản 'yoni cassa āraddhā hoti āsavānaṁ khayāya' (nền tảng/căn nguyên đã được khởi lập để diệt tận các lậu hoặc). |
| `iti37:2.3` | *Saṁvejanīyesu ṭhānesu saṁvejanena, saṁviggassa ca yoniso padhānena.* | Với sự hứng khởi đối với những trường hợp đáng phấn khởi, và như lý tinh cần đối với phấn khởi. | Khởi tâm kinh cảm trước những trường hợp đáng kinh cảm, và khi đã kinh cảm thì tinh cần một cách như lý. | Hiệu đính thuật ngữ 'saṁvega / saṁvejanīya / saṁvigga': nghĩa là sự kinh cảm / cảm xúc chấn động tâm linh thúc đẩy tinh tấn, khác với 'hứng khởi / phấn khởi' dễ hiểu theo nghĩa vui thích thế tục. |
| `iti37:3.4` | *paññāya samavekkhiya.* | Với trí tuệ Bát-nhã, | sau khi dùng trí tuệ quán sát thấu suốt. | Không thêm từ phiên âm “Bát-nhã” ngoài Pāli và khôi phục đúng quan hệ bất biến phân từ của samavekkhiya phụ thuộc động từ khả năng thức saṁvijjetheva (“bậc trí thật nên khởi tâm kinh cảm,”) ở iti37:3.2. |
| `iti37:6.1` | *Dve ca bhikkhū tapanīyā,* | (Bản cũ không dịch kệ tóm tắt Uddāna và dòng kết phẩm) | Hai bài về Tỷ-kheo, bài Pháp Khiến Hối Hận, | Bổ sung đầy đủ kết phẩm và kệ Uddāna theo Mahāsaṅgīti Bilara, thống nhất viết hoa tên bài kinh, hiệu đính paratthehi = “đời sau” và đồng bộ nhan đề bài 31 và bài 37. |

### Iti 38 — Kinh Hai Tầm Tư (*Vitakkasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti38:0.4` | *Vitakkasutta* | Tầm Tư (Vitakka) | Kinh Tầm Tư | Bỏ chữ 'Hai' dư thừa ở bản nháp T1 để sát nguyên bản Vitakkasutta và đồng bộ với iti39:0.4 ('Kinh Pháp Thuyết') và iti42:0.4 ('Kinh Bạch Pháp'). |
| `iti38:2.1` | *“Tathāgataṁ, bhikkhave, arahantaṁ sammāsambuddhaṁ dve vitakkā bahulaṁ samudācaranti—* | hai tầm tứ được hành trì nhiều đó là an ổn và ẩn dật. | “Này các Tỷ-kheo, đối với Như Lai, bậc A-la-hán, bậc Chánh Đẳng Giác, có hai tầm tư thường xuyên khởi lên— | Nguyên bản Pāli là 'vitakkā' (tầm tư), không phải 'vitakka-vicāra' (tầm tứ); 'samudācaranti' nghĩa là thường xuyên khởi lên; 'paviveka' là viễn ly (bao hàm thân tâm viễn ly và ly bất thiện pháp), chuẩn xác hơn 'ẩn dật'. |
| `iti38:2.5` | *‘imāyāhaṁ iriyāya na kañci byābādhemi tasaṁ vā thāvaraṁ vā’ti.* | "Với cử chỉ uy nghi này Ta không làm hại một ai, dầu là loài động vật hay không động vật". | ‘Với oai nghi hành xử này, Ta không làm hại một ai, dù là chúng sinh còn run sợ hay đã vững vàng.’ | Ngữ căn Pāli 'tasa' (√tras = run sợ, yếu đuối) và 'thāvara' (√sthā = vững vàng, kiên cố) chỉ hai hạng chúng sinh còn sợ hãi hay đã vững vàng, không phải 'động vật hay không động vật'. |
| `iti38:3.2` | *Tamenaṁ, bhikkhave, tathāgataṁ pavivekārāmaṁ pavivekarataṁ eseva vitakko bahulaṁ samudācarati:* | Với Như Lai ấy, này các Tỷ-kheo, ưa thích ẩn dật này, thích thú ẩn dật. Với Như Lai ấy, này các Tỷ-kheo, ưa thích ẩn dật này, thích thú ẩn dật này, tầm tứ này được hành trì nhiều! | Này các Tỷ-kheo, đối với Như Lai ấy, bậc ưa thích sự viễn ly, vui thích trong sự viễn ly, chính tầm tư này thường xuyên kh... | Hiệu đính lỗi lặp đoạn số hóa trong bản điện tử HT. Thích Minh Châu và khôi phục đúng nguyên văn Pāli một vế. |
| `iti38:5.3` | *‘kiṁ akusalaṁ, kiṁ appahīnaṁ, kiṁ pajahāmā’”ti.* | Còn có gì bất thiện, còn có gì chưa đoạn tận, còn có gì chúng ta phải từ bỏ nữa đâu? | ‘Điều gì là bất thiện? Điều gì chưa được đoạn trừ? Điều gì chúng ta đang đoạn trừ?’” | Giữ đúng sắc thái ba câu hỏi tự quán sát của bậc hữu học (không phải câu hỏi tu từ phủ định 'nữa đâu'), đồng thời thống nhất ngữ căn pa-√hā ('đoạn trừ') xuyên suốt 3.3 và 5.3, bỏ chữ 'cần' thêm ở T1. |
| `iti38:7.3` | *Visantaraṁ taṇhakkhaye vimuttaṁ,* | Ðạt thân mạng tối hậu / Trong ái diệt, giải thoát. | Đã vượt thoát mọi nọc độc, được giải thoát trong sự đoạn tận khát ái, | Nguyên bản Pāli 'Visantaraṁ taṇhakkhaye vimuttaṁ' có 'visantaraṁ' (vượt qua nọc độc phiền não), còn cụm mang thân cuối cùng ('antimadehadhāriṁ') nằm ở câu 7.4; bản cũ bị lặp ý. |
| `iti38:7.5` | *Mārañjahaṁ brūmi jarāya pāraguṁ.* | Ta nói rằng vị ấy / Từ bỏ được kiêu mạn, / Thoát khỏi được già lão, / Ðạt được bờ bên kia. | Ta gọi là bậc đã rũ bỏ Ma vương, bậc đã vượt qua già nua. | Nguyên bản Mahāsaṅgīti là 'Mārañjahaṁ' (rũ bỏ/hàng phục Ma vương), khác với dị bản 'mānañjahaṁ' (kiêu mạn) mà bản HT. Thích Minh Châu theo. |
| `iti38:8.3` | *Tathūpamaṁ dhammamayaṁ sumedho,* | Cũng vậy, bậc thiện tuệ, / Ðứng trên lầu Chánh pháp, / Với cặp mắt toàn diện, / Không sầu nhìn quần chúng, | Cũng vậy, bậc trí tuệ thù thắng, | Khắc phục lỗi hoán vị chéo song ngữ 8.3–8.4 của T1 (trả 'bậc Phổ Nhãn' về 8.4), bỏ động từ thừa và cụm kém trang nghiêm ('đám', 'những kẻ') ở 8.5–8.6 để giữ duy nhất một động từ 'Quán nhìn' (avekkhati) cho tân ngữ 'quần chúng'. |

### Iti 39 — Kinh Hai Pháp Thuyết (*Desanāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti39:2.1` | *“Tathāgatassa, bhikkhave, arahato sammāsambuddhassa dve dhammadesanā pariyāyena bhavanti.* | Có hai loại thuyết pháp của Như Lai, bậc A-la-hán, Chánh-Ðẳng Giác, cái này tiếp nối cái kia. | “Này các Tỷ-kheo, Như Lai, bậc A-la-hán, bậc Chánh Đẳng Giác có hai pháp thuyết theo thứ lớp. | Khôi phục 'bhikkhave', chuẩn hóa 'Chánh Đẳng Giác', lược bỏ lặp nghĩa 'tuần tự theo thứ lớp' và từ 'diễn ra' của T1 (đồng bộ ở iti39:2.7 và iti39:3.3). |
| `iti39:2.5` | *‘pāpaṁ pāpakato disvā tattha nibbindatha virajjatha vimuccathā’ti—* | Sau khi thấy ác là ác, ở đây, "Hãy nhàm chán, hãy từ bỏ, hãy thoát ly" | ‘sau khi thấy điều ác là ác, đối với điều ấy hãy nhàm chán, hãy ly tham, hãy giải thoát’— | Khôi phục trọn vẹn câu trích dẫn trực tiếp trong Pāli (gồm cả 'pāpaṁ pāpakato disvā tattha') và dịch chuẩn 'virajjatha' là 'ly tham' thay vì 'từ bỏ'. |
| `iti39:4.4` | *dukkhassantaṁ karissathā”ti.* | Hãy làm cho an tịnh, / Mọi khổ đau phiền não. | Các ông sẽ chấm dứt khổ đau.” | Nguyên văn Pāli 'dukkhassantaṁ karissathā' ở thì tương lai ngôi hai số nhiều ('sẽ chấm dứt khổ đau'), không phải mệnh lệnh 'hãy làm cho an tịnh'. |

### Iti 40 — Kinh Minh (*Vijjāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti40:2.1` | *“Avijjā, bhikkhave, pubbaṅgamā akusalānaṁ dhammānaṁ samāpattiyā anvadeva ahirikaṁ anottappaṁ;* | Vô minh, này các Tỷ-kheo, đi trước cho sự thành tựu các pháp bất thiện, tiếp theo là không xấu hổ, không sợ hãi. | “Này các Tỷ-kheo, vô minh đi trước dẫn đến sự bước vào các pháp bất thiện, tiếp theo ngay sau đó là sự không biết hổ thẹn ... | Thay 'thành tựu' (sắc thái tích cực) bằng 'sự bước vào' sát nghĩa sam-ā-√pad cho bất thiện pháp, danh từ hóa cặp 'ahirikaṁ anottappaṁ' để song hành với 2.2 và phân biệt rõ 'ottappa' với 'sợ hãi'. |
| `iti40:5.3` | *Vijjaṁ uppādayaṁ bhikkhu,* | Muốn minh được sanh khởi, | Vị Tỷ-kheo làm cho minh sinh khởi, | Nguyên văn Pāli 'Vijjaṁ uppādayaṁ bhikkhu' là phân từ hiện tại tác động ('làm cho minh sinh khởi'), không phải 'muốn'; chuẩn hóa chính tả 'sinh'. |
| `iti40:6.3` | *Paṭhamabhāṇavāro.* | (bị lược) | Tụng phẩm thứ nhất. | Khôi phục phân đoạn kết tụng phẩm 'Paṭhamabhāṇavāro.' có trong nguyên bản Mahāsaṅgīti nhưng bị lược ở bản cũ. |

### Iti 41 — Kinh Suy Giảm Trí Tuệ (*Paññāparihīnasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti41:2.1` | *“Te, bhikkhave, sattā suparihīnā ye ariyāya paññāya parihīnā.* | những chúng sanh ấy là khéo thối đọa, ... ngay trong hiện tại họ sống đau khổ với ưu não, nhiệt não, bức bách; | “Này các Tỷ-kheo, những chúng sinh nào bị suy giảm Thánh tuệ, những chúng sinh ấy thật sự bị suy giảm hoàn toàn. | Sửa 'khéo thối đọa' thành 'thật sự bị suy giảm hoàn toàn' (tiền tố cường điệu su-), gọn hóa 'Thánh tuệ' (2.1, 2.4) và đồng bộ liên lô công thức 'có bức não, có ưu não, có nhiệt não' / 'không có bức não...' (2.2, 2.5) khớp 100% với Iti 28–29. |
| `iti41:4.2` | *yāyaṁ nibbedhagāminī;* | Chính tuệ dắt dẫn đến / Thể nhập được Niết-bàn, | Trí tuệ ấy dẫn đến sự thể nhập; | Không thêm 'Niết-bàn' ngoài nguyên bản Pāli 'yāyaṁ nibbedhagāminī;' và sửa cụm khẩu ngữ 'Thứ trí tuệ' của T1 thành 'Trí tuệ ấy'. |
| `iti41:5.1` | *Tesaṁ devā manussā ca,* | Các vị ấy được chư Thiên, / Và loài người kính ngưỡng, / Các bậc Chánh Đẳng Giác, / Niệm vững trú, hoan hỷ, / Ðầy đủ với trí tuệ, / Mang thâm này cuối cùng. | Chư Thiên và loài người, đối với các bậc ấy, | Xử lý triệt để lỗi đứt gãy cú pháp ở T1 (tránh hiểu nhầm chư Thiên và loài người là bậc Chánh Giác), bảo toàn chính xác 'sambuddhānaṁ' (Chánh Giác, không phải Chánh Đẳng Giác), dịch sát 'hāsapaññānaṁ' (trí tuệ hoan hỷ) và sửa lỗi số hóa 'thâm' -> 'thân xác'. |
| `iti41:5.3` | *Pihayanti hāsapaññānaṁ,* | Ðầy đủ với trí tuệ, / Mang thâm này cuối cùng. | Đều hằng ngưỡng mộ, những bậc trí tuệ hoan hỷ, | Dịch đầy đủ sắc thái 'hāsapaññānaṁ' (trí tuệ hoan hỷ) và sửa lỗi chính tả số hóa 'thâm' thành 'thân xác' ở câu 5.4. |

### Iti 42 — Kinh Hai Bạch Pháp (*Sukkadhammasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti42:3.3` | *Vokkantā sukkamūlā te,* | Họ đi xuống bào thai, / Dựa trên gốc tinh dịch, / Bị đắm chìm chi phối, / Trong vòng sanh và tử. | Họ đã rời xa cội rễ trong sáng, | Đính chính sai lầm từ đồng âm nghiêm trọng ('sukka' = śukla/trong sáng chứ không phải śukra/tinh dịch; 'vokkantā' = rời xa chứ không phải đi xuống bào thai) và sửa 3.4 cô đọng sát 'jātimaraṇagāmino' ('Và đi đến sinh và tử.'). |

### Iti 43 — Kinh Vô Sinh (*Ajātasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti43:2.1` | *“Atthi, bhikkhave, ajātaṁ abhūtaṁ akataṁ asaṅkhataṁ.* | Này các Tỷ-kheo, có hai cái không sanh, không hiện hữu, không tác thành, không làm ra. | “Này các Tỷ-kheo, có cái không sinh, không trở thành, không do tạo tác, vô vi. | Bỏ chữ 'hai' không có trong Pāli và hiệu đính triệt để lỗi mâu thuẫn logic ở cả bản cũ lẫn TM cũ ('có cái không hiện hữu'): phân biệt rạch ròi 'atthi' (√as = có/hiện hữu) với 'abhūtaṁ / bhūtassa' (√bhū = không trở thành / cái trở thành), đồng thời chuẩn hóa 'không do tạo tác' và 'vô vi' xuyên suốt 2.1–2.3 và 3.1–3.2. |
| `iti43:4.1` | *Āhāranettippabhavaṁ,* | Nhờ đồ ăn nuôi dưỡng, / Nên mới được hiện hữu, | Sinh khởi từ thức ăn và sợi dây dẫn dắt, | Khôi phục đủ hai thành tố 'āhāra' (thức ăn) và 'netti' (sợi dây dẫn dắt) mà bản cũ lược sót, đồng thời bỏ từ bình giải 'khát ái' ở T1 ra khỏi chánh văn theo Anti-AI Rule 3 (chuyển giải thích Iti-a: netti = taṇhā vào chú thích ngữ văn). |

### Iti 44 — Kinh Hai Niết-bàn Giới (*Nibbānadhātusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti44:0.4` | *Nibbānadhātusutta* | Niết-Bàn Giới (Nibbānadhātu) | Kinh Niết-bàn Giới | Bỏ số từ “Hai” dư thừa ở bản nháp T1 để sát tuyệt đối nhan đề Pāli Nibbānadhātusutta và đồng bộ với kệ tóm tắt iti49:10.3. |
| `iti44:2.3` | *Saupādisesā ca nibbānadhātu, anupādisesā ca nibbānadhātu.* | Niết-bàn giới có dư y và Niết-bàn giới không có dư y. | Hữu dư y Niết-bàn giới và Vô dư y Niết-bàn giới. | Thống nhất pháp số kinh điển chuẩn (saupādisesā nibbānadhātu = Hữu dư y Niết-bàn giới; anupādisesā nibbānadhātu = Vô dư y Niết-bàn giới) xuyên suốt Iti 44. |
| `iti44:3.2` | *Idha, bhikkhave, bhikkhu arahaṁ hoti khīṇāsavo vusitavā katakaraṇīyo ohitabhāro anuppattasad...* | hữu kiết sử đã đoạn tận, | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo là bậc A-la-hán, các lậu hoặc đã đoạn tận, Phạm hạnh đã thành, việc cần làm đã làm xong... | Tránh nhầm nghĩa Hán-Việt “hữu kiết sử” thành “có kiết sử” khi đứng ngay sau “Hữu dư y” (đồng bộ ở cả iti44:3.2 và iti44:4.2). |
| `iti44:3.3` | *Tassa tiṭṭhanteva pañcindriyāni yesaṁ avighātattā manāpāmanāpaṁ paccanubhoti, sukhadukkhaṁ p...* | Trong vị ấy, năm căn còn tồn tại, ngang qua các căn ấy, vị ấy hưởng thọ khả ý, không khả ý vì rằng tự ngã không có thương hại cảm giác lạc khổ. | Năm căn của vị ấy vẫn còn tồn tại; do các căn ấy chưa bị hoại diệt nên vị ấy vẫn cảm nhận điều khả ý và bất khả ý, vẫn cảm... | Hiệu đính lỗi đọc nhầm hình thái học Pāli: 'yesaṁ avighātattā' = vì các căn ấy (yesaṁ) chưa bị hoại diệt (a-vighāta-tta, hậu tố danh từ trừu tượng -tta ở cách 5), không phải 'tự ngã' (attā) 'không có thương hại'. |
| `iti44:3.5` | *ayaṁ vuccati, bhikkhave, saupādisesā nibbānadhātu.* | Này các Tỷ-kheo, đây gọi là Niết-bàn có dư y. | này các Tỷ-kheo, đây được gọi là Hữu dư y Niết-bàn giới. | Khôi phục danh từ 'giới' (dhātu) trong nguyên bản 'saupādisesā nibbānadhātu' bị lược mất ở bản cũ (tương tự tại iti44:4.4). |
| `iti44:4.3` | *Tassa idheva, bhikkhave, sabbavedayitāni anabhinanditāni sīti bhavissanti.* | Ở đây, đối vị ấy, mọi cảm thọ đều không có hoan hỷ ưa thích, sẽ được lắng dịu. | Này các Tỷ-kheo, ngay tại đây, tất cả các cảm thọ của vị ấy vì không còn được hoan hỷ ưa thích nên sẽ trở nên mát dịu. | Khôi phục hô ngữ 'bhikkhave' và giữ sát hình ảnh ngữ căn 'sīti bhavissanti' (trở nên mát dịu/nguội tắt). |
| `iti44:5.1` | *“Duve imā cakkhumatā pakāsitā,* | Hai Niết-bàn giới này, Được vị có pháp nhãn, Trình bày và thuyết giảng, | “Hai Niết-bàn giới này được Bậc Hữu Nhãn tuyên thuyết, | Hiệu đính cakkhumatā = “Bậc Hữu Nhãn” (không phải pháp nhãn) và chỉnh vắt dòng 5.1–5.2 để anissitena tādinā quy về cùng một chủ thể duy nhất với cakkhumatā. |
| `iti44:5.6` | *Yamhi nirujjhanti bhavāni sabbaso.* | Ở đây mọi hữu thể, Ðều được diệt hoàn toàn. | Nơi ấy mọi trạng thái hữu đều đoạn diệt hoàn toàn. | Hiệu đính bhavāni thành “trạng thái hữu” (tránh hẹp nghĩa “cõi hữu” ở T1, đồng bộ với “các hữu” ở iti44:6.4 và khái niệm “hữu” ở Iti 49). |

### Iti 45 — Kinh Sống Độc Cư (*Paṭisallānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti45:4.1` | *Appamādaratā santā,* | Ưa muốn không phóng dật, Sống an tịnh có mặt, | Vui thích không phóng dật, an tịnh, | Hiệu đính từ 'santā': trong bối cảnh 'Appamādaratā santā' (phân từ quá khứ của √sam = an tịnh/tịch tĩnh), không phải phân từ hiện tại của √as ('có mặt'). |
| `iti45:4.2` | *pamāde bhayadassino;* | Thấy sợ hãi phóng dật, | Thấy sự nguy hiểm trong phóng dật; | Chuẩn hóa sắc thái chuyên môn của bhaya trong bhayadassino là “sự nguy hiểm” thay vì cảm xúc “sự sợ hãi”. |

### Iti 46 — Kinh Lợi Ích Của Học Pháp (*Sikkhānisaṁsasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti46:3.1` | *“Paripuṇṇasikkhaṁ apahānadhammaṁ,* | Bậc hữu học viên mãn, Không còn bị thối đọa, | “Vị đã viên mãn học pháp, không có bản chất thối đọa, | Hiệu đính Paripuṇṇasikkhaṁ = vị đã viên mãn học pháp (bậc A-la-hán, không phải bậc hữu học) và làm rõ hậu tố sở hữu cách -dhamma trong apahānadhammaṁ. |
| `iti46:3.4` | *Mārañjahaṁ brūmi jarāya pāraguṁ.* | Đã từ bỏ kiêu mạn, Đã vượt qua bờ kia, Thoát khỏi sự già yếu. | Ta gọi vị ấy là bậc đã bỏ lại Ma vương, vượt sang bờ bên kia của tuổi già. | Theo nguyên bản Mahāsaṅgīti Mārañjahaṁ (bỏ lại Ma vương, khớp Māraṁ sasenaṁ ở 4.3), giữ đúng jarā = tuổi già và chỉnh hướng đích pāraguṁ = “vượt sang bờ bên kia” (đồng bộ ở iti46:4.4). |
| `iti46:4.4` | *Bhavatha jātimaraṇassa pāragā”ti.* | Tu tập vượt qua được, Thoát khỏi sự già chết. | Hãy trở thành những bậc vượt sang bờ bên kia của sinh tử.” | Hiệu đính pháp số: nguyên bản là 'jātimaraṇassa pāragā' (vượt qua bờ bên kia của sinh và tử), không phải 'già chết' (jarāmaraṇa). |

### Iti 47 — Kinh Cảnh Giác (*Jāgariyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti47:0.4` | *Jāgariyasutta* | Cảnh Giác (Jāgariya) | Kinh Tỉnh Thức | Thống nhất ngữ căn √jāgar thành “tỉnh thức” suốt Iti 47 để nối liền văn xuôi với ẩn dụ thức–ngủ ở khổ kệ 3, tránh lặp đuôi “-giác” với sampajāno (“tỉnh giác”), đồng thời sửa đúng ngôi ba cầu nguyện cách cho vihareyya (2.1) và bhajetha (5.1). |
| `iti47:2.1` | *“Jāgaro cassa, bhikkhave, bhikkhu vihareyya sato sampajāno samāhito pamudito vippasanno ca t...* | Này các Tỷ-kheo, Tỷ-kheo phải sống cảnh giác, chánh niệm, tỉnh giác, thiền định, hoan hỷ, tín thành, và ở đây quán tri đúng thời trong các pháp thiện. | “Này các Tỷ-kheo, vị Tỷ-kheo nên sống tỉnh thức, chánh niệm, tỉnh giác, định tĩnh, hoan hỷ, tâm trong sáng, và tại đó đúng... | Chuẩn hóa 'vippasanno' (tâm trong sáng thanh tịnh) và 'kālavipassī' (đúng thời quán chiếu). |

### Iti 48 — Kinh Đọa Xứ (*Āpāyikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti48:4.2` | *pāpadhammā asaññatā;* | Ác pháp, không điều phục; | Tính hạnh xấu ác, không chế ngự; | Hiệu đính triệt để lỗi sai ngữ pháp ở TM/T1 (“Không chế ngự là ác;”), khôi phục đúng hai tính từ chủ cách số nhiều đồng đẳng pāpadhammā asaññatā. |

### Iti 49 — Kinh Tà Kiến (*Diṭṭhigatasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti49:2.1` | *“Dvīhi, bhikkhave, diṭṭhigatehi pariyuṭṭhitā devamanussā olīyanti eke, atidhāvanti eke; cakk...* | một số người chấp chặt, một số người đi quá trớn, một số người có mắt thấy được. | “Này các Tỷ-kheo, bị hai tà kiến chi phối, trong chư Thiên và loài người, một số trì trệ bám víu, một số chạy quá đà; còn ... | Làm rõ cặp olīyanti / atidhāvanti, bỏ sắc thái miệt thị “một số kẻ” ở T1 sang đại từ trung tính “một số” và loại bỏ hệ từ “là” gượng ép ở các câu kathaṁ / evaṁ (3.1, 3.3, 4.1, 4.5, 5.1, 5.4). |
| `iti49:3.2` | *Bhavārāmā, bhikkhave, devamanussā bhavaratā bhavasammuditā tesaṁ bhavanirodhāya dhamme desiy...* | Này các Tỷ-kheo, có chư Thiên và loài Người ưa muốn sanh hữu, khi các pháp đoạn diệt sanh hữu được giảng cho họ, tâm họ không có phấn khởi, không có tín thành, không có an trú, không có bị lôi cuốn. | Này các Tỷ-kheo, chư Thiên và loài người ưa thích hữu, vui thích trong hữu, hoan hỷ với hữu; khi Chánh pháp hướng đến sự đ... | Khôi phục đủ 3 tính từ đồng nghĩa bị lược ở bản cũ ('bhavārāmā, bhavaratā, bhavasammuditā'), hiệu đính chính tả 'sanh' -> 'sinh'/hữu và dịch chuẩn 'nādhimuccati' = không thắng giải (thay vì 'không bị lôi cuốn'). |
| `iti49:4.4` | *etaṁ santaṁ etaṁ paṇītaṁ etaṁ yāthāvanti.* | Quan điểm này là thiết thực, là thù thắng, là chân thật". | điều này là an tịnh, điều này là thù thắng, điều này là chân thật.’ | Hiệu đính 'etaṁ santaṁ' = điều này là an tịnh (thay vì 'thiết thực'), dùng ngoặc đơn cong ‘...’ cho trích dẫn lồng trong lời Phật dạy. |
| `iti49:5.2` | *Idha bhikkhu bhūtaṁ bhūtato passati;* | Ở đây, Tỷ-kheo thấy sự sanh hữu là sanh hữu, | Ở đây, vị Tỷ-kheo thấy cái đã trở thành đúng như là cái đã trở thành; | Phân biệt rạch ròi 'bhūta' (cái đã trở thành — ngũ uẩn hữu vi) với 'bhava' (hữu/sự tồn tại), đồng bộ xuyên suốt iti49:5.2–7.3. |
| `iti49:6.3` | *Yathābhūte vimuccanti,* | Họ được giải thoát, Trong cái gì như thật, | Họ được giải thoát nơi cái như thật, | Bảo toàn chính xác định sở cách số ít yathābhūte (“nơi cái như thật”) và bỏ cụm dư từ “đúng theo như thật” ở bản nháp T1. |
| `iti49:7.2` | *vītataṇho bhavābhave;* | Vị ấy ly tham ái Đối hữu và phi hữu, | Đã lìa bỏ khát ái đối với hữu này hữu kia; | Hiệu đính ngữ pháp Pāli: 'bhavābhave' là từ ghép lặp 'bhava + bhava' (hữu này hữu kia, các cõi hữu cao thấp), không phải 'bhava + abhava' (hữu và phi hữu). |
| `iti49:7.3` | *Bhūtassa vibhavā bhikkhu,* | Tỷ-kheo quyết phi hữu, Đối với chính sanh hữu, | Do sự diệt tận của cái đã trở thành, vị Tỷ-kheo | Hiệu đính cú pháp cách 5 nguyên nhân 'Bhūtassa vibhavā' = do sự diệt tận/chấm dứt của cái đã trở thành, không phải động từ 'quyết phi hữu'. |
| `iti49:9.0` | *Tassuddānaṁ* | (Bản cũ lược bỏ toàn bộ kệ tóm tắt Uddāna và dòng kết Chương Hai Pháp) | Kệ tóm tắt chương này: | Khôi phục trọn vẹn kệ tóm tắt 22 bài của toàn Chương Hai Pháp (hiệu đính “phẩm này” -> “chương này”) và đồng bộ tên bài kinh liên lô (Hối hận, Lừa dối, Kinh cảm, Tầm tư, Tỉnh thức). |

### Iti 50 — Kinh Ba Bất Thiện Căn (*Mūlasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti50:3.3` | *Hiṁsanti attasambhūtā,* | Họ tự mình hiện hữu, | Sinh từ tự thân, hại người ấy, | Đồng bộ diff_notes sau phán quyết T2 (làm rõ nghĩa attasambhūtā và chỉnh 3.2 thành 'Nơi người tâm xấu ác;'). |
| `iti50:3.4` | *tacasāraṁva samphalan”ti.* | Như giả từ lõi, vỏ. | Như chính quả hại tre.” | Pāli 'tacasāraṁva samphalaṁ' (tacasāra = cây lõi ở vỏ tức cây tre/trúc; samphalaṁ = chính quả của nó), ví dụ kinh điển cây tre tự hủy diệt khi kết quả; bản cũ dịch sai từ nguyên thành 'Như giả từ lõi, vỏ'. |

### Iti 51 — Kinh Ba Giới (*Dhātusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti51:4.2` | *phusayitvā nirūpadhiṁ;* | Bất tử, không sanh y, | Giới không có sinh y; | Đồng bộ diff_notes sau phán quyết T2 (làm rõ nirūpadhiṁ đối cách bổ nghĩa cho amataṁ dhātuṁ, bỏ chữ 'mọi'). |
| `iti51:4.3` | *Upadhippaṭinissaggaṁ,* |  | Sự xả bỏ sinh y, | Bổ sung cập nhật trọng yếu HIGH: khôi phục danh từ đối cách upadhippaṭinissaggaṁ làm tân ngữ của sacchikatvā ('Bậc vô lậu tự chứng;' ở 4.4). |
| `iti51:4.6` | *asokaṁ virajaṁ padan”ti.* | Thuyết pháp con đường chánh, Không có gì sầu muộn, Trong sạch không cấu uế. | Cảnh giới không sầu, không trần cấu.” | Đồng bộ diff_notes sau phán quyết T2 (cùng với 4.5 'Chánh Đẳng Giác chỉ bày'). |

### Iti 52 — Kinh Ba Thọ Thứ Nhất (*Paṭhamavedanāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti52:3.4` | *vedanānañca sambhavaṁ.* | Và hiện hữu các thọ. | Cùng nguồn sinh cảm thọ. | Pāli 'vedanānañca sambhavaṁ' chỉ nguồn gốc sinh khởi (sambhava) của các cảm thọ, không phải 'hiện hữu'; đồng bộ với Iti 54:3.4 và Iti 56:3.4. |
| `iti52:4.1` | *Yattha cetā nirujjhanti,* | Tại đấy, tâm được diệt, | Và nơi chúng đoạn diệt, | Hiệu đính lỗi đọc nhầm ngữ pháp: Pāli 'Yattha cetā nirujjhanti' là 'yattha + ca + etā' (và nơi các cảm thọ ấy đoạn diệt), không phải 'ceto' (tâm); tương tự ở Iti 54:4.1 và Iti 56:4.1. |
| `iti52:4.2` | *maggañca khayagāminaṁ;* |  | Cùng đường đưa đến đoạn tận; | Bổ sung cập nhật từ ghép khayagāminaṁ, đồng bộ tại iti52:4.2, iti54:4.2 và iti56:4.2. |

### Iti 53 — Kinh Ba Thọ Thứ Hai (*Dutiyavedanāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti53:2.7` | *Yato kho, bhikkhave, bhikkhuno sukhā vedanā dukkhato diṭṭhā hoti, dukkhā vedanā sallato diṭṭ...* | Vì rằng này các Tỷ-kheo, Tỷ-kheo đã xem lạc thọ như là khổ... | Khi nào, này các Tỷ-kheo, vị Tỷ-kheo đã thấy lạc thọ là khổ, đã thấy khổ thọ là mũi tên, đã thấy bất khổ bất lạc thọ là vô... | Pāli 'Yato kho' trong ngữ cảnh này là mệnh đề thời gian-điều kiện ('Khi nào... thì vị ấy được gọi là...') và 'diṭṭhā hoti' tương ứng chặt với 'daṭṭhabbā' (thấy là). |
| `iti53:2.8` | *ayaṁ vuccati, bhikkhave, ‘bhikkhu ariyo, sammaddaso, acchecchi taṇhaṁ, vivattayi saṁyojanaṁ,...* | Tỷ-kheo này gọi là bậc Thánh đã chơn chánh thấy, đã chặt đứt ái, đã giải toả kiết sử đã chơn chánh thắng tri mạn, đã đoạn tận khổ đau. | này các Tỷ-kheo, vị ấy được gọi là ‘vị Tỷ-kheo bậc Thánh, thấy chân chánh, đã chặt đứt khát ái, đã tháo gỡ kiết sử, do châ... | Chuẩn hóa chính tả 'chân chánh' (thay 'chơn chánh'), giữ ngoặc đơn cong lồng đúng Pāli, và dịch sát 'mānābhisamayā' (thấu triệt ngã mạn) thay vì 'thắng tri' (vốn thuộc abhiññā). |
| `iti53:3.3` | *Adukkhamasukhaṁ santaṁ,* | Thấy bất khổ bất lạc | Bất khổ bất lạc vốn an tịnh, | Đồng bộ diff_notes sau phán quyết T2 (bỏ dấu phẩy gây hiểu nhầm tách santaṁ khỏi adukkhamasukhaṁ). |
| `iti53:4.2` | *yato tattha vimuccati;* |  | Nhờ đó được giải thoát nơi chúng; | Bổ sung cập nhật sắc thái nhân quả yato và thì hiện tại vimuccati. |

### Iti 54 — Kinh Ba Tầm Cầu Thứ Nhất (*Paṭhamaesanāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti54:4.1` | *Yattha cetā nirujjhanti,* | Ở đây, tâm ấy diệt. | Và nơi chúng đoạn diệt, | Hiệu đính lỗi đọc nhầm 'cetā' (ca + etā = và các tầm cầu ấy) thành 'tâm' như Iti 52:4.1; đồng thời chuẩn hóa 'sambhavaṁ' (nguồn sinh) và giữ đối xứng chặt với Iti 52 & Iti 56. |

### Iti 55 — Kinh Ba Tầm Cầu Thứ Hai (*Dutiyaesanāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti55:4.2` | *taṇhakkhayavimuttino;* | Nhờ diệt được khả ái, | Được giải thoát nhờ khát ái đoạn tận; | Hiệu đính lỗi bản số hóa/in ấn 'khả ái' trong bản cũ; nguyên bản Pāli là 'taṇhakkhayavimuttino' (được giải thoát nhờ khát ái đoạn tận). |

### Iti 56 — Kinh Ba Lậu Hoặc Thứ Nhất (*Paṭhamaāsavasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti56:4.1` | *Yattha cetā nirujjhanti,* | Ở đây tâm được diệt, | Và nơi chúng đoạn diệt, | Hiệu đính lỗi đọc nhầm 'cetā' (ca + etā = và các lậu hoặc ấy) thành 'tâm', đồng bộ tuyệt đối công thức kệ với Iti 52 và Iti 54. |

### Iti 57 — Kinh Ba Lậu Hoặc Thứ Hai (*Dutiyaāsavasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti57:3.4` | *vippamutto nirūpadhi;* | Giải thoát khỏi sanh y, | Giải thoát, không còn sinh y; | Chuẩn hóa chính tả toàn dân 'sinh y' (thay phương ngữ 'sanh y') theo Hiến pháp v1.1.0-LOCKED. |
| `iti57:3.6` | *jetvā māraṁ savāhinin”ti.* | Dẹp tan cỗ xe ma. | Chiến thắng Ma vương cùng binh đoàn.” | Đồng bộ diff_notes sau phán quyết T2 (loại bỏ lặp chữ 'ma', giữ sát nghĩa savāhiniṁ). |

### Iti 58 — Kinh Ba Khát Ái (*Taṇhāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti58:3.2` | *rattacittā bhavābhave;* | Tâm ưa hữu, phi hữu, | Tâm nhiễm đắm hữu này hữu kia; | Pāli 'bhavābhave' (bhava + bhava với trường âm nhịp điệu) nghĩa là 'hữu này hữu kia / các cõi tái sinh', không phải 'hữu, phi hữu' (bhava, vibhava); tương tự ở Iti 58:4.2. |
| `iti58:3.5` | *Sattā gacchanti saṁsāraṁ,* | Chúng sanh đi luân chuyển, Ðến sanh rồi đến chết. | Chúng sinh cứ mãi trôi luân hồi, | Chuẩn hóa chính tả toàn dân 'chúng sinh', 'sinh' (thay phương ngữ 'sanh') và mã ký tự 'Đ' (U+0110 thay cho U+00D0 Ð). |

### Iti 59 — Kinh Cảnh Giới Ma Vương (*Māradheyyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti59:2.1` | *“Tīhi, bhikkhave, dhammehi samannāgato bhikkhu atikkamma māradheyyaṁ ādiccova virocati.* | vượt qua được thế lực của Ác ma | “Này các Tỷ-kheo, vị Tỷ-kheo thành tựu ba pháp thì vượt khỏi cảnh giới Ma vương, chói sáng như mặt trời. | Dịch sát 'māradheyyaṁ' là 'cảnh giới Ma vương' (đồng bộ với nhan đề Kinh Cảnh Giới Ma Vương và khắc phục cách viết thiếu nhất quán 'Ác ma' / 'Ác-ma' và lỗi kép 'rực sáng,,' ở bản cũ). |
| `iti59:5.0` | *Tassuddānaṁ* | (Không có trong bản cũ) | Kệ tóm tắt phẩm này: | Bổ sung đầy đủ phần kết phẩm (Paṭhamo vaggo) và bài kệ tóm tắt (Tassuddānaṁ, iti59:5.0–5.4) theo đúng nguyên bản Pāli Mahāsaṅgīti. |

### Iti 60 — Kinh Ba Sự Tạo Phước (*Puññakiriyavatthusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti60:2.3` | *Dānamayaṁ puññakiriyavatthu, sīlamayaṁ puññakiriyavatthu, bhāvanāmayaṁ puññakiriyavatthu—* | Phước nghiệp sự do bố thí tác thành, phước nghiệp sự do giới tác thành, và phước nghiệp do sự tu tập tác thành. | Sự tạo phước do bố thí tác thành, sự tạo phước do giữ giới tác thành, sự tạo phước do tu tập tác thành. | Sửa lỗi đảo/thiếu chữ 'sự' ở vế thứ ba của bản Minh Châu ('phước nghiệp do sự tu tập') và thống nhất thuật ngữ 'sự tạo phước' khớp tiêu đề Kinh Ba Sự Tạo Phước. |
| `iti60:4.4` | *paṇḍito upapajjatī”ti.* | Bậc Hiền trí được sanh, | Bậc hiền trí tái sinh.” | Chuẩn hóa chính tả toàn dân v1.1.0-LOCKED ('sinh', thay phương ngữ 'sanh') và giữ nguyên văn TM khóa cứng. |

### Iti 61 — Kinh Ba Nhãn (*Cakkhusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti61:2.3` | *Maṁsacakkhu, dibbacakkhu, paññācakkhu—* | Mắt thịt, mắt chư Thiên và mắt trí tuệ. | Nhục nhãn, thiên nhãn, tuệ nhãn. | Chuẩn hóa pháp số kinh điển Ba nhãn (maṁsacakkhu, dibbacakkhu, paññācakkhu) nhất quán giữa tiêu đề, văn xuôi và bài kệ. |
| `iti61:4.3` | *Yato ñāṇaṁ udapādi,* | Khi nào trí khởi sanh, / Ðây tuệ nhãn vô thượng, | Khi trí đã khởi sinh, | Chuẩn hóa chính tả toàn dân “sinh”, hoàn chỉnh cú pháp ngũ ngôn đối ứng “Khi ... / Ấy ...” và bảo toàn phân biệt từ vựng giữa ñāṇaṁ (trí) với paññācakkhu (tuệ nhãn). |

### Iti 62 — Kinh Ba Quyền (*Indriyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti62:2.3` | *Anaññātaññassāmītindriyaṁ, aññindriyaṁ, aññātāvindriyaṁ—* | Vị tri đương tri căn, tri căn, cụ tri căn *(căn: "Tôi sẽ biết điều chưa được biết"; căn về sự biết; căn của người đã biết)*. | Vị tri đương tri quyền, tri quyền, cụ tri quyền. | Thống nhất dịch indriya là 'quyền' khớp tiêu đề Kinh Ba Quyền và loại bỏ chú thích ngoặc đơn chen vào chánh văn. |
| `iti62:3.4` | *tato aññā anantarā.* | Tiếp theo là chơn trí, | Từ đó tiếp liền là chánh trí. | Chuẩn hóa chính tả toàn dân 'chánh trí' cho aññā (thay phương ngữ 'chơn trí'). |
| `iti62:5.3` | *Dhāreti antimaṁ dehaṁ,* | Mang lấy thân cuối cùng, | Đang mang thân thể cuối cùng, | Chỉnh sắc thái động từ hiện tại dhāreti từ “mang lấy” (dễ hiểu là tiếp nhận mới) sang “đang mang” đúng trạng thái thân cuối cùng của bậc A-la-hán. |
| `iti62:5.4` | *jetvā māraṁ savāhinin”ti.* | Ác ma với con voi Ðược cỡi khi lâm trận. | Sau khi chiến thắng Ma vương cùng binh đoàn.” | Hiệu đính lỗi từ nguyên: savāhiniṁ xuất phát từ vāhinī (đạo quân, binh đoàn), không phải vāhana (con voi/vật cưỡi). |

### Iti 63 — Kinh Ba Thời (*Addhāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti63:2.3` | *Atīto addhā, anāgato addhā, paccuppanno addhā—* | Thời gian quá khứ, thời gian tương lại, thời gian hiện tại. | Thời quá khứ, thời vị lai, thời hiện tại. | Sửa lỗi gõ chữ 'tương lại' trong bản điện tử Minh Châu và chuẩn hóa pháp số Ba thời (quá khứ, vị lai, hiện tại). |
| `iti63:3.1` | *“Akkheyyasaññino sattā,* | Chúng sanh cần tưởng đến Những gì được tuyên bố, | “Chúng sinh mang tưởng về điều có thể diễn đạt, | Hiệu đính akkheyyasaññino là 'mang tưởng về điều có thể diễn đạt' (sửa lỗi 'cần tưởng đến' và phương ngữ 'sanh'). |
| `iti63:3.2` | *akkheyyasmiṁ patiṭṭhitā;* | An trú trên tuyên bố, | Trụ chặt trong điều có thể diễn đạt; | Tránh từ “an trú” vốn mang sắc thái thiền định tích cực (dùng cho dhammaṭṭho ở iti63:5.3) khi mô tả chúng sinh mắc kẹt trong phạm vi akkheyya. |
| `iti63:4.2` | *akkhātāraṁ na maññati;* | Vị ấy không nghĩ đến, Ðiều đã được nói lên, | Vị ấy không chấp tưởng về người diễn đạt; | Hiệu đính ngữ pháp Pāli: akkhātāraṁ là danh từ chỉ tác nhân ('người diễn đạt'), không phải 'điều đã được nói lên'. |
| `iti63:4.3` | *Phuṭṭho vimokkho manasā,* | Chính nhờ có tâm ý, Giải thoát được cảm giác, | Sự giải thoát đã được tâm ý chứng đạt, | Hiệu đính phuṭṭho vimokkho manasā tự nhiên và chuẩn nghĩa “chứng đạt” (bỏ từ ghép dịch sát “chứng chạm” của T1 lẫn cách hiểu nhầm sang cảm thọ “cảm giác” ở bản cũ). |
| `iti63:5.1` | *Sa ve akkheyyasampanno,* | Ðầy đủ được tuyên bố, | Vị ấy thật thành tựu trọn vẹn về điều có thể diễn đạt, | Làm rõ nghĩa akkheyyasampanno theo Chú giải (viên mãn sự liễu tri về điều có thể diễn đạt), đối xứng cấu trúc -sampanno với iti62:5.1. |
| `iti63:5.3` | *Saṅkhāya sevī dhammaṭṭho,* | Sống bình tĩnh tinh tấn. An trú trên chánh pháp, | Thẩm sát khi thọ dụng, an trú trong Pháp, | Hiệu đính sát ngữ căn saṅkhāya sevī (thẩm sát/cân nhắc khi thọ dụng) thay vì 'sống bình tĩnh tinh tấn'. |

### Iti 64 — Kinh Ba Ác Hạnh (*Duccaritasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti64:2.3` | *Kāyaduccaritaṁ, vacīduccaritaṁ, manoduccaritaṁ—* | Thân ác hành, ngữ ác hành, ý ác hành. | Thân ác hạnh, ngữ ác hạnh, ý ác hạnh. | Thống nhất thuật ngữ 'ác hạnh' xuyên suốt tiêu đề, văn xuôi và bài kệ, đối xứng 100% với Iti 65. |
| `iti64:4.3` | *Kāyassa bhedā duppañño,* | Khi thân hoại, kẻ ngu | Khi thân hoại, kẻ kém trí tuệ, | Sát từ nguyên duppañño (du- + paññā), bổ sung dấu phẩy cuối dòng và đối xứng 100% với sappañño (“Khi thân hoại, bậc có trí tuệ,”) cùng quy chuẩn viết hoa đầu dòng kệ giữa Iti 64–65. |

### Iti 65 — Kinh Ba Thiện Hạnh (*Sucaritasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti65:2.3` | *Kāyasucaritaṁ, vacīsucaritaṁ, manosucaritaṁ—* | Thân thiện hành, ngữ thiện hành, ý thiện hành. | Thân thiện hạnh, ngữ thiện hạnh, ý thiện hạnh. | Thống nhất thuật ngữ 'thiện hạnh' xuyên suốt tiêu đề, văn xuôi và bài kệ, đối xứng 100% với Iti 64. |
| `iti65:4.2` | *katvāna kusalaṁ bahuṁ;* | Làm nhiêù những hạnh lành, | Mà làm nhiều nghiệp thiện; | Sửa lỗi gõ dấu 'nhiêù' ở bản điện tử Minh Châu và giữ nguyên văn TM khóa cứng sát kusalaṁ kammaṁ. |

### Iti 67 — Kinh Ba Mâu-ni Hạnh (*Moneyyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti67:2.3` | *Kāyamoneyyaṁ, vacīmoneyyaṁ, manomoneyyaṁ—* | Thân trầm lặng, lời trầm lặng, ý trầm lặng. | Thân Mâu-ni hạnh, ngữ Mâu-ni hạnh, ý Mâu-ni hạnh. | Dịch moneyya là 'Mâu-ni hạnh' (hạnh trí tuệ tịch mặc của bậc Mâu-ni) nhất quán với tiêu đề Kinh Ba Mâu-ni Hạnh và đối xứng với Iti 66. |

### Iti 68 — Kinh Tham Ái Thứ Nhất (*Paṭhamarāgasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti68:0.4` | *Paṭhamarāgasutta* | Tham Ái (1) / Tham Ái (2) | Kinh Tham Thứ Nhất | Chuẩn hóa rāga là “Tham” nhất quán giữa nhan đề, chính văn (tham, sân, si) và kệ tóm tắt (iti69:6.3), tuân thủ Hiến pháp v1.1.0-LOCKED vốn dành “tham ái” cho taṇhā. |
| `iti68:2.2` | *ayaṁ vuccati, bhikkhave, ‘baddho mārassa paṭimukkassa mārapāso yathākāmakaraṇīyo pāpimato’.* | người ấy bị Ma vương trói buộc... phải làm theo ý muốn của Ác ma. | này các Tỷ-kheo, người ấy được gọi là ‘bị Ma vương trói buộc, bị dây bẫy của Ma vương tròng vào, mặc cho Ác ma tùy ý định ... | Thống nhất danh hiệu pāpimant là “Ác ma” theo Hiến pháp v1.1.0-LOCKED và diễn đạt chuẩn thể bị động khả năng yathākāmakaraṇīyo (đồng bộ đối xứng với iti68:2.4). |
| `iti68:3.3` | *Taṁ bhāvitattaññataraṁ,* | Vị ấy được gọi là Ðã tu tập tự ngã, | Vị ấy, một trong những bậc đã tu tập tự thân, | Khôi phục đại từ chủ ngữ Taṁ (“Vị ấy”) đối ứng Yassa, dịch đủ aññataraṁ (“một trong những bậc”), tránh dịch nhầm sang “tự ngã” và đổi dấu chấm phẩy cuối iti68:3.4 thành dấu phẩy để nối liền mạch chuỗi đồng vị ngữ. |

### Iti 69 — Kinh Tham Ái Thứ Hai (*Dutiyarāgasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti69:2.4` | *ayaṁ vuccati, bhikkhave, ‘atari samuddaṁ saūmiṁ savīciṁ sāvaṭṭaṁ sagahaṁ sarakkhasaṁ, tiṇṇo ...* | vị ấy được gọi là: "Ðã vượt qua đại dương, với sóng biển, với sóng ngầm, với nước xoáy, với cá mập, với các loài la-sát, đã vượt qua bờ kia, là vị Bà-la-môn đã đứng trên đất liền. | này các Tỷ-kheo, vị ấy được gọi là ‘đã vượt qua đại dương có sóng lớn, có sóng cuộn, có xoáy nước, có thủy quái, có loài L... | Khôi phục dấu ngoặc đóng bị thiếu ở bản Minh Châu, dùng ngoặc đơn cong lồng trong lời thoại, chuẩn hóa 'Tỷ-kheo-ni', 'La-sát' và dịch sát 'tiṇṇo pāraṅgato'. |
| `iti69:3.1` | *“Yassa rāgo ca doso ca,* | Với ai đã từ bỏ Tham, sanh và vô minh, | “Với ai mà tham, sân, | Sửa lỗi đánh máy nghiêm trọng 'sanh' thành 'sân' (Pāli: doso) và đối xứng 100% với Iti 68:3.1. |
| `iti69:3.3` | *Somaṁ samuddaṁ sagahaṁ sarakkhasaṁ,* | Ðã vượt qua biển này, Với cá mập, Dạ-xoa, / Sóng lớn và nguy hiểm, Thật khó vượt qua được. | Vị ấy đã vượt qua đại dương này đầy thủy quái, La-sát, | Thống nhất “La-sát” khớp văn xuôi iti69:2.2–2.4, khôi phục thì quá khứ bất định accatāri (“đã vượt qua”) và tránh lặp cụm “vượt qua” ở cuối dòng 3.4. |
| `iti69:4.3` | *Atthaṅgato so na pamāṇameti,* | Ðã đi đến mục đích, Không thể ước lượng được, | Vị ấy đã tịch diệt, không thể bị đo lường, | Hiệu đính lỗi từ nguyên: atthaṅgato (Skt. astaṁgata = đã lặn tắt/tịch diệt), không phải artha ('mục đích'). |
| `iti69:6.0` | *Tassuddānaṁ* | (Lược bỏ phần kết phẩm và kệ tóm tắt) | Kệ tóm tắt phẩm này: | Khôi phục đầy đủ dòng kết phẩm (iti69:5.3) và kệ Tassuddānaṁ (iti69:6.0–6.4), đồng bộ số nhiều “các quyền / Các thời” sát Pāli và “hai kinh tham” khớp nhan đề Iti 68–69. |

### Iti 70 — Kinh Người Tà Kiến (*Micchādiṭṭhikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti70:3.1` | *Taṁ kho panāhaṁ, bhikkhave, nāññassa samaṇassa vā brāhmaṇassa vā sutvā vadāmi.* | Này các Tỷ-kheo, sau khi không nghe một Sa-môn hay Bà-la-môn nào khác nói lên, Ta nói nên lời nói này: | Này các Tỷ-kheo, không phải vì nghe từ một Sa-môn hay Bà-la-môn nào khác mà Ta nói điều này: | Chỉnh lại cú pháp phủ định Pāli 'nāññassa ... sutvā vadāmi' cho tự nhiên, rõ nghĩa và sửa lỗi đánh máy 'nói nên' của bản cũ. |
| `iti70:3.4` | *Api ca, bhikkhave, yadeva sāmaṁ ñātaṁ sāmaṁ diṭṭhaṁ sāmaṁ viditaṁ tadevāhaṁ vadāmi.* | Và này các Tỷ-kheo, vì rằng Ta tự mình biết, tự mình thấy, tự mình tìm ra, nên Ta tuyên bố rằng: | Trái lại, này các Tỷ-kheo, chính điều gì tự mình biết, tự mình thấy, tự mình thấu rõ, thì chính điều ấy Ta nói lên: | Diễn đúng sắc thái tương phản 'api ca' và động từ quá khứ phân từ 'viditaṁ' (thấu rõ/chứng tri) thay vì 'tìm ra'. |
| `iti70:5.2` | *micchā vācañca bhāsiya;* | Và nói lời tà ngữ, / Do thân làm tà hạnh, / Chính con người như vậy, | Và nói lời tà vạy; | Tránh lỗi lặp nghĩa 'lời tà ngữ' (và cặp đối xứng 'lời chánh ngữ' ở iti71:5.2), gắn công cụ cách kāyena trực tiếp với động từ tạo nghiệp và nối liền mạch cú pháp sang khổ 6. |
| `iti70:6.1` | *Appassutāpuññakaro,* | Ít nghe, ít học hỏi, / Không làm các công đức, | Ít nghe, làm phi phước, | Sát nguyên văn 'appassutāpuññakaro' (appassuta + apuññakara = kẻ ít nghe, làm việc phi phước/bất thiện) và đối xứng 1-1 với iti71:6.1. |
| `iti70:6.2` | *appasmiṁ idha jīvite;* | Với sanh mạng ít oi, | Trong đời sống ngắn ngủi này; | Hiệu đính lỗi chính tả 'ít oi' và chuẩn hóa phương ngữ 'sanh' thành chính tả toàn dân, sát nghĩa 'appasmiṁ idha jīvite'. |
| `iti70:6.3` | *Kāyassa bhedā duppañño,* | Khi thân hoại, kẻ ngu / Tái sanh vào địa ngục. | Khi thân hoại, kẻ kém trí tuệ, | Dịch sát duppañño ('kẻ kém trí tuệ'), chuẩn hóa 'sinh', khôi phục dấu phẩy, viết hoa đầu dòng kệ và đồng bộ 100% liên lô với iti64:4.3–4.4 và iti71:6.3–6.4. |

### Iti 71 — Kinh Người Chánh Kiến (*Sammādiṭṭhikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti71:2.1` | *“Diṭṭhā mayā, bhikkhave, sattā kāyasucaritena samannāgatā vacīsucaritena samannāgatā manosuc...* | thành tựu thân làm thiện, thành tựu nói lời thiện, thành tựu ý nghĩ thiện (lần 2: thành tựu ý nghĩa thiện) | “Này các Tỷ-kheo, Ta đã thấy các chúng sinh thành tựu thân thiện hạnh, thành tựu khẩu thiện hạnh, thành tựu ý thiện hạnh, ... | Thống nhất thuật ngữ 'thân/khẩu/ý thiện hạnh' đối xứng với 'ác hạnh' ở Iti 70, đồng thời sửa lỗi số hóa 'ý nghĩa thiện' ở bản điện tử cũ. |
| `iti71:2.2` | *Te kāyassa bhedā paraṁ maraṇā sugatiṁ saggaṁ lokaṁ upapannā.* | họ được sanh vào thiện thú, thiên giới, cõi đời này. | Sau khi thân hoại mạng chung, họ tái sinh vào thiện thú, thiên giới. | Hiệu đính lỗi dịch dư 'cõi đời này': nguyên bản Pāli 'saggaṁ lokaṁ' là cụm danh từ 'thiên giới / cõi trời' (loka là giới, bổ nghĩa bởi sagga), không có từ chỉ định 'này'. |

### Iti 72 — Kinh Ba Xuất Ly Giới (*Nissaraṇiyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti72:2.3` | *Kāmānametaṁ nissaraṇaṁ yadidaṁ nekkhammaṁ, rūpānametaṁ nissaraṇaṁ yadidaṁ āruppaṁ, yaṁ kho p...* | Ðây là sự xuất ly khỏi các dục, tức là viễn ly; | Sự xuất ly khỏi các dục chính là ly dục; sự xuất ly khỏi các sắc chính là vô sắc; còn bất cứ điều gì hiện hữu, hữu vi, do ... | Phân biệt chuẩn xác thuật ngữ nekkhamma ('ly dục') với viveka ('viễn ly'), giữ nhất quán 'sự xuất ly' cho nissaraṇa. |
| `iti72:3.3` | *Sabbasaṅkhārasamathaṁ,* | Tịnh chỉ tất cả hành, / Luôn luôn cảm nhiệt tình, | Sự an tịnh tất cả các hành, | Cùng với iti72:3.4 hiệu đính lỗi phân tích cú pháp 'phusaṁ ātāpi sabbadā': 'phusaṁ' (chứng chạm) lấy tân ngữ là 'sabbasaṅkhārasamathaṁ' (sự an tịnh tất cả các hành), còn 'ātāpi' (nhiệt tâm) là chủ thể, không phải 'cảm nhiệt tình'. |
| `iti72:3.4` | *phusaṁ ātāpi sabbadā.* | Luôn luôn cảm nhiệt tình, | Luôn nhiệt tâm chạm đến, | Hiệu đính chuẩn hiện tại phân từ phusaṁ (chạm đến) nối mạch chủ ngữ sang 'Vị Tỷ-kheo ấy' ở 4.1, bỏ từ ghép 'chứng chạm' và sửa lỗi dịch 'cảm nhiệt tình' của bản cũ. |
| `iti72:4.2` | *yato tattha vimuccati;* | Do vậy được giải thoát, | Khi giải thoát khỏi chúng; | Hiệu đính liên từ phụ thuộc yato ('Khi' — không phải đại từ tato 'Do vậy / Nhờ đó') và làm rõ nghĩa định vị cách tham chiếu tattha vimuccati ('giải thoát khỏi chúng'). |
| `iti72:4.4` | *sa ve yogātigo munī”ti.* | Bậc ẩn sĩ vượt ách. | Chính bậc Mâu-ni vượt các ách trói.” | Thống nhất danh hiệu muni là 'bậc Mâu-ni' (khớp Iti 67), sát nghĩa yogātigo ('vượt các ách trói') và không thêm lượng từ ngoài Pāli. |

### Iti 73 — Kinh Tịch Tịnh Hơn (*Santatarasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti73:2.1` | *“Rūpehi, bhikkhave, arūpā santatarā, arūpehi nirodho santataro”ti.* | Này các Tỷ-kheo, các pháp vô sắc an tịnh tốt hơn các sắc pháp; đoạn diệt an tịnh tốt hơn các pháp vô sắc. | “Này các Tỷ-kheo, các pháp vô sắc tịch tịnh hơn các pháp sắc; sự đoạn diệt tịch tịnh hơn các pháp vô sắc.” | Dịch chuẩn cấp so sánh 'santatara' là 'tịch tịnh hơn' (không thêm 'tốt'), thống nhất với tiêu đề 'Kinh Tịch Tịnh Hơn'. |
| `iti73:4.2` | *arūpesu asaṇṭhitā;* | Không trú cõi vô sắc, / Giải thoát trong diệt giới, / Họ vượt qua tử thần. | Không an trú nơi cõi vô sắc; | Tạo đối xứng ngữ căn √ṭhā với 3.2 ('an trú cõi vô sắc'), bỏ chữ 'giới' ngoại lai ở 4.3 (Iti 73 chỉ dùng nirodha, không có dhātu như Iti 51), khôi phục chủ ngữ số nhiều te janā và dịch sát maccuhāyino ('bỏ lại tử thần'). |
| `iti73:5.1` | *Kāyena amatadhātuṁ,* | Với thân cảm xúc được, / Giới không có sanh y, | Bằng thân chạm đến giới bất tử, | Tránh từ cấm 'cảm xúc' lẫn từ ghép 'chứng chạm', chuẩn hóa chính tả 'sinh y', đồng thời bổ sung 'Bậc Chánh Đẳng Giác chỉ bày' ở 5.5 để nối rõ quan hệ đồng vị với 'Bậc vô lậu' ở 5.4. |

### Iti 74 — Kinh Ba Hạng Con (*Puttasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti74:2.1` | *“Tayome, bhikkhave, puttā santo saṁvijjamānā lokasmiṁ.* | Này các Tỷ-kheo, các ba hạng con trai này xuất hiện, có mặt ở đời. | “Này các Tỷ-kheo, có ba hạng con này đang hiện hữu, có mặt ở đời. | Sửa lỗi gõ 'các ba hạng' của bản cũ và thống nhất danh xưng 'hạng con' theo tiêu đề Kinh Ba Hạng Con. |
| `iti74:2.3` | *Atijāto, anujāto, avajātoti.* | Ưu sanh, tùy sanh, liệt sanh. | Con hơn cha mẹ, con bằng cha mẹ, con kém cha mẹ. | Hiệu đính xuyên suốt 9 phân đoạn (2.3, 3.1, 3.8, 4.1, 4.8, 5.1, 5.8, 6.1, 6.3) để đối chiếu đủ cả 'cha mẹ' (mātāpitaro) đúng với từ nguyên atijāta/anujāta/avajāta và nội dung định nghĩa của bài kinh, đồng thời loại bỏ phương ngữ 'sanh'. |
| `iti74:3.4` | *pāṇātipātā appaṭiviratā, adinnādānā appaṭiviratā, kāmesumicchācārā appaṭiviratā, musāvādā ap...* | không từ bỏ nói láo, không từ bỏ đắm say rượu men rượu nấu | không từ bỏ sát sinh, không từ bỏ lấy của không cho, không từ bỏ tà hạnh trong các dục, không từ bỏ nói dối, không từ bỏ r... | Chuẩn hóa 'sát sinh', 'nói dối' và dịch đủ thành tố 'majjapamādaṭṭhāna' (các chất say gây phóng dật) của giới thứ năm. |
| `iti74:6.3` | *Avajātaṁ na icchanti,* | Không muốn hạng liệt sanh, / Một gánh nặng gia đình, | Họ không mong hạng con kém cha mẹ, | Khôi phục chủ ngữ 'Họ' quy chiếu về 'bậc hiền trí' (paṇḍitā) ở 6.2 và dịch sát nghĩa gốc kulagandhana ('kẻ làm bại hoại dòng họ' theo √gandh và Chú giải It-a). |
| `iti74:6.4` | *yo hoti kulagandhano.* | Một gánh nặng gia đình, | Kẻ làm bại hoại dòng họ. | Sát nghĩa từ nguyên 'kulagandhana' (kẻ làm ô danh, nhục nhã hoặc hủy hoại dòng họ) thay vì 'gánh nặng gia đình'. |
| `iti74:7.2` | *ye bhavanti upāsakā;* | Thường là những cư sĩ, / Ðầy đủ tín và giới, / Biết nghe lời người khác, / Xa lìa sự xan tham. | Những ai là bậc cư sĩ; | Khôi phục mệnh đề quan hệ ye bhavanti upāsakā, phân tách chuẩn tính từ saddhā ('Có lòng tin,') khỏi cụm sīlena sampannā ('đầy đủ giới hạnh,') và hiệu đính chuẩn nghĩa bố thí của vadaññū ('Hào phóng'). |
| `iti74:7.4` | *vadaññū vītamaccharā;* | Biết nghe lời người khác, / Xa lìa sự xan tham. | Hào phóng, xa lìa sự xan tham; | Hiệu đính nghĩa chuẩn Pāli của 'vadaññū' (rộng lượng, hào phóng, sẵn lòng đáp ứng lời cầu xin) thay vì 'biết nghe lời người khác'. |

### Iti 75 — Kinh Đám Mây Không Mưa (*Avuṭṭhikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti75:2.3` | *Avuṭṭhikasamo, padesavassī, sabbatthābhivassī.* | Hạng người như hạn hán, hạng người như chỉ mưa trong địa phương và hạng người như mưa đổ xuống khắp tất cả. | Hạng người như đám mây không mưa, hạng người mưa một vùng, hạng người mưa khắp mọi nơi. | Chuẩn hóa ẩn dụ 3 đám mây theo nguyên bản Pāli và chú giải (avuṭṭhikasamo = như đám mây không mưa, nhất quán với nhan đề Avuṭṭhikasutta và hình ảnh đám mây ở kệ 9.1; padesavassī = mưa một vùng; sabbatthābhivassī = mưa khắp mọi nơi). |
| `iti75:3.2` | *Idha, bhikkhave, ekacco puggalo sabbesaññeva na dātā hoti, samaṇabrāhmaṇakapaṇaddhikavanibba...* | không cho đồ ăn, đồ uống, vải, xe cộ, vòng hoa, hương, dầu xoa, sàng tọa, đèn đuốc cho Sa-môn, Bà-la-môn, cho các người ăn xin nghèo khổ khốn cùng. | Ở đây, này các Tỷ-kheo, có người hoàn toàn không bố thí đồ ăn, đồ uống, y phục, xe cộ, vòng hoa, hương thơm, dầu thoa, giư... | Khôi phục đủ 6 đối tượng bố thí (bổ sung addhika = người đi đường và tách rõ vanibbaka, yācaka) cùng đủ 10 vật phẩm (bổ sung āvasatha = chỗ ở), đồng thời đặt trực tiếp mười vật phẩm sau động từ 'bố thí' (bỏ 'gồm' và 'những thứ như'), áp dụng đối xứng cho cả 3.2, 4.2 và 5.2. |
| `iti75:4.2` | *Idha, bhikkhave, ekacco puggalo ekaccānaṁ dātā hoti, ekaccānaṁ na dātā hoti samaṇabrāhmaṇaka...* | Ở đây, này các Tỷ-kheo, có người có bố thí cho một số người, nhưng không bố thí cho một số người. Dầu số người đó là Sa-môn, Bà-la-môn hay các người ăn xin nghèo khổ, khốn cùng, họ không bố thí đồ ăn đồ uống... | Ở đây, này các Tỷ-kheo, có người bố thí đồ ăn, đồ uống, y phục, xe cộ, vòng hoa, hương thơm, dầu thoa, giường nằm, chỗ ở v... | Hiệu đính cú pháp bị đảo nghĩa ở bản cũ (khiến hiểu nhầm là không bố thí cho Sa-môn, Bà-la-môn); bám sát nguyên văn Pāli rằng người ấy bố thí cho một số người và không bố thí cho một số người khác trong 6 hạng đối tượng ấy. |
| `iti75:5.3` | *Evaṁ kho, bhikkhave, puggalo sabbatthābhivassī hoti.* | (Lược bỏ hoàn toàn câu kết đoạn 5.3) | Như vậy, này các Tỷ-kheo, là người mưa khắp mọi nơi. | Khôi phục nguyên văn câu kết bị lược mất trong bản tham khảo: Evaṁ kho, bhikkhave, puggalo sabbatthābhivassī hoti. |
| `iti75:8.1` | *Subhikkhavāco puriso,* | Hạng người mưa bố thí, Cùng khắp tất cả chỗ, | Người nói lời rộng rãi, mời nhận vật thực dồi dào, | Dịch đúng từ nguyên subhikkhavāco puriso theo Paramatthadīpanī (người nói lời rộng rãi mời đón đến nhận vật thực dồi dào), tránh cách diễn đạt tối nghĩa 'mời gọi vật thực dồi dào' và tránh lặp 'cất lời' với câu 8.4. |
| `iti75:8.3` | *Āmodamāno pakireti,* | Với tâm thật hoan hỷ, Tung vải cho cùng khắp. | Vui vẻ hoan hỷ mà phân phát rộng khắp, | Hiệu đính lỗi chính tả/phương ngữ 'Tung vải' (vãi) và dịch chuẩn pakireti (phân phát rộng khắp). |
| `iti75:9.2` | *gajjayitvā pavassati;* | Chớp sáng mưa đổ xuống, | Sau khi gầm vang liền đổ mưa xuống; | Dịch đúng Pāli gajjayitvā pavassati (gầm vang rồi đổ mưa), không dịch thành 'chớp sáng'. |
| `iti75:10.5` | *Tappeti annapānena,* | Thỏa mãn đồ ăn uống, Chơn chánh đến kẻ xin. | Làm thỏa mãn bằng đồ ăn, đồ uống, | Trả phó từ sammā về đúng phân đoạn 10.6 theo nguyên bản Pāli và dịch chuẩn sắc thái đãi đằng là 'một cách chu đáo' (thay vì 'chơn chánh / chân chánh'), đồng thời sửa 'ekacco' (10.1) về số ít và 'dhammena' (10.3) thành 'theo đúng pháp'. |

### Iti 76 — Kinh Mong Cầu An Lạc (*Sukhapatthanāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti76:2.1` | *“Tīṇimāni, bhikkhave, sukhāni patthayamāno sīlaṁ rakkheyya paṇḍito.* | Do hy vọng được ba lạc này, bậc Hiền trí hộ trì giới. | “Này các Tỷ-kheo, mong cầu ba điều an lạc này, bậc hiền trí nên hộ trì giới. | Khôi phục hô ngữ bhikkhave ('Này các Tỷ-kheo') và sắc thái cầu khiến của rakkheyya ('nên hộ trì'). |
| `iti76:2.3` | *Pasaṁsā me āgacchatūti sīlaṁ rakkheyya paṇḍito, bhogā me uppajjantūti sīlaṁ rakkheyya paṇḍit...* | "Mong rằng khi thân hoại mạng chung, ta sẽ sanh lên thiện thú, thiên giới, cõi đời này" bậc Hiền trí hộ trì giới. | ‘Mong rằng lời tán thán sẽ đến với ta’, bậc hiền trí nên hộ trì giới; ‘Mong rằng tài sản sẽ sinh khởi cho ta’, bậc hiền tr... | Dịch tự nhiên sugatiṁ saggaṁ lokaṁ là 'thiện thú, thiên giới' (bỏ cụm thừa 'cõi đời này' do dịch sát chữ lokaṁ), chuẩn hóa chính tả 'sinh' và dùng ngoặc đơn cong ‘...’ cho trích dẫn lồng. |
| `iti76:6.1` | *Sevamāno sevamānaṁ,* | Kẻ thân cận, bị thân cận, Kẻ chạm đến, bị chạm đến, | Người thân cận làm lây nhiễm người thân cận mình, | Hiệu đính triệt để hình thái học và cú pháp Pāli theo Paramatthadīpanī (Iti-a II.60): giữ đúng nghĩa chủ/trung động đối cách của sevamānaṁ và phân từ hiện tại chủ cách samphusaṁ chi phối paraṁ, loại bỏ chữ 'và' thêm thừa và nối trực tiếp quan hệ ngoại động với upalimpati ở câu 6.4. |
| `iti76:7.3` | *Kusāpi pūti vāyanti,* | Kusa hay mùi thúi, | Thì cỏ kusa cũng bốc mùi hôi thối, | Sửa lỗi số hóa 'hay' (bay) và phương ngữ 'thúi', sát nghĩa Kusāpi pūti vāyanti. |

### Iti 77 — Kinh Pháp Hay Tan Rã (*Bhidurasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti77:0.4` | *Bhidurasutta* | Kinh Dễ Vỡ Tan (hoặc Hoại Diệt) | Kinh Hay Tan Rã | Bám sát nguyên bản Bhidurasutta (không thêm danh từ 'Pháp'), đồng bộ tuyệt đối với 'thân này hay tan rã' (2.1, 3.1) và kệ tóm tắt Phẩm Thứ Ba (iti79:7.3). |
| `iti77:2.1` | *“Bhidurāyaṁ, bhikkhave, kāyo, viññāṇaṁ virāgadhammaṁ, sabbe upadhī aniccā dukkhā vipariṇāmad...* | Này các Tỷ-kheo, thân này bị hủy hoại, thức bị lụn tàn, tất cả sanh y là vô thường, khổ, chịu sự biến hoại. | “Này các Tỷ-kheo, thân này hay tan rã, thức có tính chất phai tàn, tất cả mọi sinh y đều vô thường, khổ, có tính chất biến... | Dịch chuẩn tính từ bhidura ('hay tan rã', không phải bị động 'bị hủy hoại'), virāgadhammaṁ ('có tính chất phai tàn') và chuẩn hóa chính tả toàn dân 'sinh y'. |
| `iti77:3.4` | *Jātimaraṇamaccagā;* | Hiểu được sanh và chết. | Vị ấy đã vượt qua sinh và tử; | Hiệu đính lỗi ngữ nghĩa trọng yếu: accagā (quá khứ của atigacchati) nghĩa là 'đã vượt qua / vượt thoát', không phải 'hiểu được'. |
| `iti77:3.6` | *Kālaṁ kaṅkhati bhāvitatto”ti.* | Tu tập thân, chờ thời. | Bậc đã tu tập tự thân chờ đợi thời khắc đến.” | Dịch chuẩn thành ngữ A-la-hán kālaṁ kaṅkhati ('chờ đợi thời khắc đến', bỏ cụm thêm thừa 'chỉ còn' và tránh cách dịch mờ nghĩa 'chờ đợi thời gian'). |

### Iti 78 — Kinh Tương Ưng Theo Giới (*Dhātusosaṁsandanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti78:2.1` | *“Dhātuso, bhikkhave, sattā sattehi saddhiṁ saṁsandanti samenti.* | Này các Tỷ-kheo, các chúng sanh tùy theo giới, giao thân chung dòng với các chúng sanh. | “Này các Tỷ-kheo, tùy theo giới mà các chúng sinh tương ưng, hội tụ với các chúng sinh. | Dịch sát bộ động từ saṁsandanti samenti ('tương ưng, hội tụ'), thống nhất với nhan đề Kinh Tương Ưng Theo Giới và chính tả 'sinh'. |
| `iti78:2.2` | *Hīnādhimuttikā sattā hīnādhimuttikehi sattehi saddhiṁ saṁsandanti samenti,* | Hạng chúng sanh hướng hạ giao thân, chung dòng với các chúng sanh hướng hạ. | Những chúng sinh có chí hướng thấp kém tương ưng, hội tụ với những chúng sinh có chí hướng thấp kém; | Dịch sát hīnādhimuttikā ('có chí hướng thấp kém') và kalyāṇādhimuttikā ('có chí hướng thiện mỹ') theo đúng ngữ căn adhimutti và kalyāṇa. |
| `iti78:6.4` | *yathā sīde mahaṇṇave.* | Bị chìm dưới sông lớn, | Liền bị chìm xuống giữa biển lớn. | Sửa nghĩa mahaṇṇave (mahā + aṇṇava = biển lớn / đại dương), không phải 'sông lớn'. |
| `iti78:8.4` | *paṇḍitehi sahāvase”ti.* | Siêng năng và cần mẫn. | Hãy sống chung với những bậc hiền trí ấy.” | Khôi phục paṇḍitehi ('những bậc hiền trí') bị lược mất trong bản cũ, bỏ giới từ 'Với' trùng lặp ở 8.1, tránh lặp âm 'định' ở 8.2 ('chuyên tâm quyết chí, tu tập thiền định;') và tinh gọn 'cùng chung sống với' thành 'sống chung với'. |

### Iti 79 — Kinh Suy Thoái (*Parihānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti79:3.1` | *Tayome, bhikkhave, dhammā sekhassa bhikkhuno aparihānāya saṁvattanti.* | Này các Tỷ-kheo, có ba pháp này không đưa đến tổn giảm cho Tỷ-kheo hữu học. | Này các Tỷ-kheo, có ba pháp này đưa đến sự không suy thoái cho vị Tỷ-kheo hữu học. | Dịch sát cấu trúc aparihānāya saṁvattanti ('đưa đến sự không suy thoái'), thống nhất thuật ngữ 'suy thoái' với nhan đề Kinh Suy Thoái. |
| `iti79:5.1` | *Tasmā hi appakiccassa,* | Do vậy, đối vị ấy, Cần phải ít công việc, | Vì vậy, hãy là người ít công việc, | Hiệu đính tách từ Pāli theo chú giải: appakiccassa = appakicco + assa (khả năng cách của động từ atthi: 'hãy là người ít công việc'), không phải sở hữu cách 'đối vị ấy'. |
| `iti79:5.2` | *Appamiddho anuddhato;* | Phải ít sự nằm ngủ, Không được có tháo động, | Ít buồn ngủ, không trạo cử; | Sửa lỗi chính tả 'tháo động' thành thuật ngữ chuẩn 'trạo cử' (anuddhato) và dịch đúng appamiddho là 'ít buồn ngủ' (phân biệt rạch ròi middha = buồn ngủ/thụy miên với thīna = hôn trầm, khớp giải thích appaniddo của Chú giải Iti-a). |
| `iti79:7.0` | *Tassuddānaṁ* | (Lược bỏ toàn bộ kệ kết phẩm và kệ tóm tắt Tassuddānaṁ) | Kệ tóm tắt phẩm này: | Khôi phục trọn vẹn phần kết bài, kết phẩm (6.2–6.3) và kệ Tassuddānaṁ (7.0–7.4) theo Mahāsaṅgīti, bỏ chữ 'pháp' thừa ở 'sắc' (7.1) và 'hay tan rã' (7.3) để đồng bộ hoàn toàn với nhan đề các bài kinh trong Phẩm Thứ Ba. |

### Iti 80 — Kinh Ba Bất Thiện Tầm (*Vitakkasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti80:2.1` | *“Tayome, bhikkhave, akusalavitakkā.* | Này các Tỷ-kheo, có ba tầm tư bất thiện này. | “Này các Tỷ-kheo, có ba bất thiện tầm này. | Pāli dùng 'akusalavitakkā' (chỉ có 'vitakka' = tầm, không có 'vicāra' = tứ/tư); chuẩn hóa thành 'bất thiện tầm' đồng bộ với tiêu đề và chính xác từ nguyên. |
| `iti80:2.3` | *Anavaññattipaṭisaṁyutto vitakko, lābhasakkārasilokapaṭisaṁyutto vitakko, parānuddayatāpaṭisa...* | Tầm tư liên hệ đến tự đề cao mình; tầm tư liên hệ đến lợi dưỡng, cung kính, danh vọng; tầm tư liên hệ đến lo lắng cho người khác. | Tầm liên hệ đến ý muốn không bị khinh thường; tầm liên hệ đến lợi dưỡng, cung kính và danh vọng; tầm liên hệ đến lòng ưu á... | Chuẩn hóa danh từ hóa “ý muốn không bị khinh thường” sát anavaññatti và đồng bộ hoàn toàn với câu kệ iti80:3.1. |
| `iti80:3.2` | *lābhasakkāragāravo;* | Lợi dưỡng, cung kính, danh, | coi trọng lợi dưỡng và cung kính; | Sát nguyên bản Pāli lābhasakkāragāravo (chỉ gồm lợi dưỡng, cung kính và thành tố gārava = coi trọng; không có danh vọng/tôn vinh siloka như ở văn xuôi). |

### Iti 81 — Kinh Cung Kính (*Sakkārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti81:1.1` | *Vuttañhetaṁ bhagavatā vuttamarahatāti me sutaṁ:* | (Lược bỏ hoàn toàn công thức mở đầu, nối kệ và kết bài Itivuttaka trong bản số hóa Iti 81–84) | Điều này đã được Thế Tôn nói đến, đã được bậc A-la-hán nói đến, tôi đã nghe như vậy: | Khôi phục đầy đủ 4 công thức khung Itivuttaka theo đúng nguyên bản Mahāsaṅgīti và TM khóa cứng cho Iti 81–84. |
| `iti81:2.1` | *“Diṭṭhā mayā, bhikkhave, sattā sakkārena abhibhūtā, pariyādinnacittā, kāyassa bhedā paraṁ ma...* | Này các Tỷ-kheo, Ta đã thấy các chúng sanh bị cung kính chinh phục, bị tâm cung kính xâm chiếm, sau khi thân hoại mạng chung, bị sanh vào cõi dữ, ác thú, đọa xứ, địa ngục. | “Này các Tỷ-kheo, Ta đã thấy những chúng sinh bị sự cung kính chế ngự, tâm bị xâm chiếm, sau khi thân hoại mạng chung, bị ... | Chuẩn hóa chính tả 'sinh' (bỏ 'sanh') và dịch đúng cấu trúc bahuvrīhi 'pariyādinnacittā' (tâm bị xâm chiếm) thay vì 'bị tâm cung kính xâm chiếm'. |
| `iti81:3.1` | *Diṭṭhā mayā, bhikkhave, sattā asakkārena abhibhūtā, pariyādinnacittā, kāyassa bhedā paraṁ ma...* | bị không cung kính chinh phục, bị tâm không cung kính xâm chiếm, | Này các Tỷ-kheo, Ta đã thấy những chúng sinh bị sự không được cung kính chế ngự, tâm bị xâm chiếm, sau khi thân hoại mạng ... | Làm rõ nghĩa bị động của asakkārena (“không được cung kính”, áp dụng đồng bộ tại 3.1, 4.1, 7.1, 8.1) để tránh hiểu nhầm thành thái độ bất kính chủ động và khớp hoàn toàn với kệ 9.1–9.2. |
| `iti81:5.1` | *Taṁ kho panāhaṁ, bhikkhave, nāññassa samaṇassa vā brāhmaṇassa vā sutvā vadāmi;* | Này các Tỷ-kheo, sau khi không nghe một Sa-môn hay Bà-la-môn nào khác nói lên, Ta nói lên lời nói này: | Này các Tỷ-kheo, Ta nói điều ấy không phải do nghe từ một Sa-môn hay Bà-la-môn nào khác; | Dịch đúng phủ định nguyên nhân 'nāññassa samaṇassa vā brāhmaṇassa vā sutvā vadāmi' và tuân thủ cấu trúc phân đoạn Mahāsaṅgīti (chỉ lặp 3 câu ở 6.1–8.1 thay vì lặp hai lần như bản PTS). |
| `iti81:9.4` | *appamādavihārino.* | Ðịnh tâm không dao động, / Sống hạnh không phóng dật. | bậc sống hạnh không phóng dật. | Sửa dấu chấm phẩy ở 9.2 thành dấu phẩy và chuyển 9.4 thành đồng vị ngữ trôi chảy (“bậc sống hạnh không phóng dật.”) khớp chủ đề “Ai...” ở 9.1. |

### Iti 82 — Kinh Tiếng Hoan Hô Của Chư Thiên (*Devasaddasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti82:2.3` | *Yasmiṁ, bhikkhave, samaye ariyasāvako kesamassuṁ ohāretvā kāsāyāni vatthāni acchādetvā agāra...* | cạo bỏ râu tóc, đắp áo cà-sa, xuất gia, từ bỏ gia đình, sống không gia đình; | Này các Tỷ-kheo, vào thời điểm nào bậc Thánh đệ tử khởi ý định cạo bỏ râu tóc, đắp áo cà-sa, rời bỏ gia đình, xuất gia sốn... | Khôi phục động từ ceteti (“khởi ý định”) chi phối trọn chuỗi xuất gia ở chặng thứ nhất, đúng cấu trúc Pāli và trình tự logic (khớp lời hô saṅgāmāya ceteti ở 2.4). |
| `iti82:4.4` | *Ime kho, bhikkhave, tayo devesu devasaddā niccharanti samayā samayaṁ upādāyā”ti.* | Này các Tỷ-kheo, giữa chư Thiên có tiếng chư Thiên này, thỉnh thoảng được vang lên, tuỳ thời được khởi lên. | Này các Tỷ-kheo, đây là ba tiếng hoan hô của chư Thiên vang lên giữa chư Thiên tùy theo từng thời điểm.” | Khôi phục số từ 'tayo' (ba) bị thiếu trong bản HT. Thích Minh Châu và thống nhất cụm 'tiếng hoan hô của chư Thiên'. |
| `iti82:5.4` | *mahantaṁ vītasāradaṁ.* | Bậc vĩ đại như vậy, / Bậc trí tuệ chín muồi. | bậc vĩ đại, không còn sợ hãi. | Hiệu đính lỗi từ nguyên: 'vītasāradaṁ' (vīta + sārada = không còn rụt rè, không còn sợ hãi / vô úy), không phải 'trí tuệ chín muồi'. |
| `iti82:6.2` | *yo tvaṁ dujjayamajjhabhū;* | Thắng trận thật khó thắng, / Chiến thắng quân Ma vương, / Giải thoát không chướng ngại. | Ngài đã chinh phục điều khó vượt qua, | Nối liền bất biến phân từ jetvāna vào động từ chính ajjhabhū, dịch đúng anāvaraṁ bổ nghĩa cho senaṁ (“đội quân Tử thần không gì ngăn nổi”) nhờ công cụ cách vimokkhena, và bỏ lỗi lặp từ “thắng”. |
| `iti82:7.3` | *Tañhi tassa na passanti,* | Chắc chắn các Thiên nhân, / Ðảnh lễ trong vị ấy, / Pháp gì giúp thoát được, / Khỏi thần chết chi phối. | bởi chư Thiên không thấy nơi vị ấy điều gì | Hiệu đính lỗi đảo ngược nghĩa do sót từ phủ định 'na passanti' trong 'Tañhi tassa na passanti, yena maccuvasaṁ vaje' (không thấy nơi vị ấy điều gì khiến phải rơi vào quyền lực Tử thần). |

### Iti 83 — Kinh Năm Điềm Báo Trước (*Pañcapubbanimittasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti83:8.1` | *“Manussattaṁ kho, bhikkhu, devānaṁ sugatigamanasaṅkhātaṁ.* | Này các Tỷ-kheo, được địa vị làm người được gọi là đi đến cõi lành của chư Thiên. | “Này Tỷ-kheo, thân phận làm người chính là điều được chư Thiên gọi là đi đến thiện thú. | Pāli dùng hô cách số ít 'bhikkhu' (đối thoại riêng với một vị Tỷ-kheo hỏi ở 5.1) tại 8.1, 9.2 và 10.2, không phải số nhiều 'bhikkhave'; đồng bộ cụm 'đi đến thiện thú / đắc thiện lợi / khéo an trú'. |
| `iti83:14.1` | *Sā te saddhā niviṭṭhassa,* | Ðức tin ấy an trú, / Sanh rễ và kiên cố, | Mong lòng tin ấy của Hiền giả được định vững, | Khôi phục đại từ ngôi thứ hai te (“của Hiền giả”) và phân tích đúng hòa âm nguyện vọng cách niviṭṭhassa = niviṭṭhā + assa (“Mong ... được định vững”) trong lời chúc lành của chư Thiên. |
| `iti83:16.4` | *appamāṇaṁ nirūpadhiṁ.* | Vô lượng, không sanh y. | vô lượng, không còn sinh y. | Chuẩn hóa chính tả toàn dân 'sinh y' thay 'sanh y' (và 'sinh y' tại 17.1) theo Hiến pháp v1.1.0-LOCKED. |
| `iti83:17.1` | *Tato opadhikaṁ puññaṁ,* | Rồi làm nhiều công đức, / Do bố thí, y cứ, | Rồi bằng bố thí, làm thật nhiều | Diễn đạt gọn nhịp thơ, xóa lặp từ “công đức”, giữ đại từ taṁ (“ấy”) gắn chính xác với opadhikaṁ puññaṁ và chuẩn hóa chính tả “sinh y”. |

### Iti 84 — Kinh Lợi Ích Cho Số Đông (*Bahujanahitasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti84:2.3` | *Idha, bhikkhave, tathāgato loke uppajjati arahaṁ sammāsambuddho vijjācaraṇasampanno sugato l...* | Vô Thượng Sĩ, Ðiều Ngự Trượng Phu | Ở đây, này các Tỷ-kheo, Như Lai xuất hiện ở đời, là bậc A-la-hán, Chánh Đẳng Giác, Minh Hạnh Túc, Thiện Thệ, Thế Gian Giải... | Sát ngữ pháp Pāli 'anuttaro purisadammasārathi' là một danh hiệu ghép ('Vô Thượng Điều Ngự Trượng Phu') và dùng chữ Đ chuẩn Unicode (U+0110) thay vì Ð (U+00D0). |
| `iti84:4.1` | *Puna caparaṁ, bhikkhave, tasseva satthu sāvako sekho hoti pāṭipado bahussuto sīlavatūpapanno.* | Lại nữa, này các Tỷ-kheo, đệ tử bậc Ðạo Sư ấy là bậc hữu học, đang đi trên con đường, vị nghe nhiều, giới cấm được gìn giữ. | Lại nữa, này các Tỷ-kheo, đệ tử của chính bậc Đạo Sư ấy là bậc hữu học đang thực hành trên đạo lộ, bậc đa văn, đầy đủ giới... | Dịch 'sīlavatūpapanno' là 'đầy đủ giới và hạnh' (tránh cụm 'giới cấm' dễ gây nhầm với sīlabbataparāmāsa) và giữ chữ 'chính' từ 'tasseva'. |
| `iti84:6.2` | *Pabhaṅkarā dhammamudīrayantā;* | Tạo ánh sáng thuyết pháp, | những bậc mang lại ánh sáng, tuyên thuyết Pháp; | Giữ sát nguyên bản dhammaṁ (“Pháp”), không thêm chữ “Chánh” để bảo toàn ranh giới thuật ngữ với saddhamma (“Chánh pháp”) trong toàn lô. |
| `iti84:7.1` | *Ye satthavāhena anuttarena,* | Ai đi theo con đường, / Ðạo sư đã khéo dạy, | Những ai lần bước theo con đường | Dịch chính xác công cụ cách tác thể satthavāhena anuttarena (“do vị Dẫn Đường vô thượng”) bổ nghĩa trực tiếp cho quá khứ phân từ bị động sudesitaṁ (“khéo chỉ bày”). |

### Iti 85 — Kinh Quán Bất Tịnh (*Asubhānupassīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti85:2.2` | *ānāpānassati ca vo ajjhattaṁ parimukhaṁ sūpaṭṭhitā hotu;* | hãy khéo an trú niệm hơi thở vô hơi thở ra, đặt niệm trước mặt, hướng về nội tâm; | niệm hơi thở vào ra của các ông hãy được khéo an trú nơi nội tâm, trước mặt; | Chuẩn hóa chính tả toàn dân (“vào ra” thay phương ngữ “vô... ra”), dùng đúng ngôi xưng kinh điển “của các ông” cho đại từ vo trong lời Thế Tôn dạy các Tỷ-kheo và giữ cấu trúc thụ động sūpaṭṭhitā hotu. |
| `iti85:2.4` | *Asubhānupassīnaṁ, bhikkhave, kāyasmiṁ viharataṁ yo subhāya dhātuyā rāgānusayo so pahīyati.* | thời tham tùy miên đối với tịnh giới được đoạn trừ. | Này các Tỷ-kheo, với những ai sống tùy quán bất tịnh trên thân, tham tùy miên đối với yếu tố tịnh đẹp được đoạn trừ. | Chuyển subhāya dhātuyā từ “tịnh giới” (dễ gây hiểu nhầm sang giới luật thanh tịnh/sīla) thành “yếu tố tịnh đẹp”, làm rõ cặp đối lập trực tiếp với asubha (bất tịnh). |
| `iti85:2.5` | *Ānāpānassatiyā ajjhattaṁ parimukhaṁ sūpaṭṭhititāya ye bāhirā vitakkāsayā vighātapakkhikā, te...* | thời các tâm hướng ngoại, dự phần vào tổn hại không có; | Khi niệm hơi thở vào ra được khéo an trú nơi nội tâm, trước mặt, những tầm tư và khuynh hướng bên ngoài, dự phần vào tổn h... | Phản ánh đầy đủ hợp từ vitakkāsayā (tầm tư và khuynh hướng) cùng tính từ bāhirā (“bên ngoài”, đối lập ajjhattaṁ = nơi nội tâm), tránh lặp từ “khuynh hướng hướng ngoại”. |
| `iti85:3.3` | *Sabbasaṅkhārasamathaṁ,* | Tịnh chỉ tất cả hành, / Thường nhiệt tâm, chánh kiến, | Sự tịch chỉ tất cả các hành, | Hiệu đính nguyên bản Pāli 'Sabbasaṅkhārasamathaṁ, passaṁ ātāpi sabbadā': 'passaṁ' là hiện tại phân từ của √dis ('quán thấy'), tân ngữ là 'sabbasaṅkhārasamathaṁ' (sự tịch chỉ tất cả các hành); bản cũ dịch lệch 'passaṁ' thành 'chánh kiến' và tách rời tân ngữ. |

### Iti 86 — Kinh Hành Trì Pháp Tùy Pháp (*Dhammānudhammapaṭipannasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti86:2.1` | *“Dhammānudhammapaṭipannassa bhikkhuno ayamanudhammo hoti veyyākaraṇāya—* | đây là cách thức đúng đắn để giải thoát những chữ: "Thực hành tùy pháp đúng pháp". | “Đối với vị Tỷ-kheo hành trì pháp tùy pháp, đây là chuẩn mực đúng pháp để giải thích: | Sửa lỗi nghiêm trọng “giải thoát” ở bản cũ (nguyên bản là veyyākaraṇāya = để giải thích) và tách gọn ayaṁ anudhammo hoti (“chuẩn mực đúng pháp”) khỏi veyyākaraṇāya, tránh lặp nghĩa. |
| `iti86:2.2` | *dhammānudhammapaṭipannoyanti bhāsamāno dhammaññeva bhāsati no adhammaṁ, vitakkayamāno vā dha...* | Do từ bỏ hai điều ấy, vị ấy trú xả, chánh niệm tỉnh giác. | ‘Vị này hành trì pháp tùy pháp’ là khi nói, vị ấy chỉ nói pháp, không nói phi pháp; hoặc khi suy tư, vị ấy chỉ khởi tư duy... | Khôi phục liên từ phân liệt 'vā ... vā pana' (hoặc ... hoặc) vốn tạo nên cấu trúc Ba pháp của Chương Ba Pháp (Tikanipāta), thay vì dịch thành quan hệ nhân quả 'Do từ bỏ'; đồng thời dùng ngoặc đơn cong ‘...’ bên trong ngoặc kép theo quy chuẩn. |
| `iti86:4.3` | *Ajjhattaṁ samayaṁ cittaṁ,* | Nội tâm khéo điều phục, / Chứng đắc được tịch tịnh. | Làm lắng dịu nội tâm, | Bỏ chữ “khéo” không có trong Pāli, thể hiện đúng hiện tại phân từ ngoại động từ samayaṁ (“Làm lắng dịu”) cùng sắc thái khẳng định mạnh của tiểu từ eva (santimevādhigacchati = “Chắc chắn đạt an tịnh.”) trong nhịp ngũ ngôn chuẩn. |

### Iti 87 — Kinh Pháp Gây Mù Quáng (*Andhakaraṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti87:3.3` | *Nekkhammavitakko, bhikkhave, anandhakaraṇo cakkhukaraṇo ñāṇakaraṇo paññāvuddhiko avighātapak...* | An ổn tầm, này các Tỷ-kheo, tác thành không mù, tác thành mắt, tác thành trí, làm tăng trưởng trí tuệ, không dự phần làm tổn hại, đưa đến Niết-bàn. | Này các Tỷ-kheo, xuất ly tầm không gây mù quáng, đem lại mắt, đem lại trí, làm tăng trưởng trí tuệ, không dự phần vào tổn ... | Sửa lỗi dịch nhầm thuật ngữ cốt lõi: nguyên bản Pāli 'Nekkhammavitakko' là 'xuất ly tầm' (nekkhamma = xuất ly), bản cũ dịch nhầm thành 'An ổn tầm' (nhầm với khema = an ổn). |
| `iti87:4.2` | *Tayo pana akusale nirākare;* | Bỏ ba bất thiện tầm, / Vị ấy chăc chế ngự, / Hành tướng các tư duy, / Như cơn mưa dẹp sạch, / Các bụi bậm chất chứa. | Còn ba tầm bất thiện hãy loại bỏ; | Dịch sát nirākare (“loại bỏ”), dùng ngoại động từ “làm lắng dịu” cho sameti, giữ rạch ròi vitakkāni vicāritāni (“mọi tầm và suy xét”) và rajaṁ samūhataṁ (“lớp bụi bốc lên”), sửa lỗi chính tả số hóa (“chăc”, “bụi bậm”). |
| `iti87:4.3` | *Sa ve vitakkāni vicāritāni,* | Vị ấy chăc chế ngự, / Hành tướng các tư duy, / Như cơn mưa dẹp sạch, / Các bụi bậm chất chứa. | Vị ấy làm lắng dịu mọi tầm và suy xét, | Sửa lỗi chính tả số hóa ('chăc', 'bụi bậm'), dịch chính xác 'vitakkāni vicāritāni' (mọi tầm và suy xét) và 'rajaṁ samūhataṁ' (lớp bụi bốc lên). |
| `iti87:4.6` | *Idheva so santipadaṁ samajjhagā”ti.* | Ở đây vị ấy đạt, / Con đường an tịnh đạo. | Ngay tại đời này chứng đạt cảnh giới an tịnh.” | Hiệu đính 'santipadaṁ' (cảnh giới an tịnh, chỉ Niết-bàn), tránh trùng lặp từ 'Con đường ... đạo' trong bản cũ. |

### Iti 88 — Kinh Cấu Uế Bên Trong (*Antarāmalasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti88:2.1` | *“Tayome, bhikkhave, antarāmalā antarāamittā antarāsapattā antarāvadhakā antarāpaccatthikā.* | Này các Tỷ-kheo, có ba nội uế, nội thù này, nội đối thủ, nội sát nhân, nội thù địch này. | “Này các Tỷ-kheo, có ba cấu uế bên trong, kẻ thù bên trong, đối thủ bên trong, kẻ sát hại bên trong, kẻ oán địch bên trong... | Khắc phục lỗi lặp chữ 'này' ở giữa câu trong bản cũ và thống nhất thuật ngữ 'cấu uế bên trong' với tiêu đề bài kinh. |
| `iti88:2.3` | *Lobho, bhikkhave, antarāmalo antarāamitto antarāsapatto antarāvadhako antarāpaccatthiko.* | Tham, này các Tỷ-kheo, là nội uế, nội thù, nội đối thủ, nội sát thủ, nội sát nhân, nội thù địch. | Này các Tỷ-kheo, tham là cấu uế bên trong, kẻ thù bên trong, đối thủ bên trong, kẻ sát hại bên trong, kẻ oán địch bên trong. | Sửa lỗi dư 1 danh từ trong bản cũ (liệt kê 6 mục gồm cả 'nội sát thủ' và 'nội sát nhân') trong khi nguyên bản Pāli chỉ có đúng 5 từ ghép ('antarāmalo antarāamitto antarāsapatto antarāvadhako antarāpaccatthiko'). |
| `iti88:3.2` | *lobho cittappakopano;* | Tham làm tâm dao động, | Tham làm tâm khuấy động; | Thể hiện đúng cường độ của cittappakopano (pa-√kup: khuấy động, kích động tâm) và đồng bộ trên cả ba chu kỳ tham–sân–si (iti88:3.2, 6.2, 9.2). |
| `iti88:4.4` | *yaṁ lobho sahate naraṁ.* | Ở nơi một người nào, / Có tham cùng chung sống. | Lúc lòng tham chế ngự con người. | Sửa lỗi hiểu nhầm từ nguyên ở cả ba đoạn tham/sân/si (iti88:4.4, 7.4, 10.4): động từ 'sahate' (từ căn √sah = chế ngự, áp đảo) bị bản cũ đọc nhầm theo giới từ 'saha' ('cùng chung sống'). |
| `iti88:5.2` | *lobhaneyye na lubbhati;* | Không tham chỗ đáng tham, / Tham ấy bị đoạn trừ, / Như nước trên lá sen. | Chẳng tham đắm nơi điều dễ gây tham; | Hiệu đính hậu tố kích phát -aneyya (lobhaneyya/dosaneyya/mohaneyya = “điều dễ gây tham/sân/si”, tránh sai sắc thái “đáng tham/sân/si”) và thống nhất động từ pahīyate tamhā (“liền lìa khỏi người ấy”) cho cả 5.3 và 8.3. |
| `iti88:8.4` | *tālapakkaṁva bandhanā.* | Như quả cây ta-la / Ðược chặt đứt khỏi cành. | Như quả thốt nốt chín rụng khỏi cuống. | Bản cũ bỏ sót tính từ 'pakkaṁ' (chín) trong 'tālapakkaṁ' và thêm ý 'được chặt đứt' không có trong Pāli ('bandhanā' = khỏi cuống quả, chỉ sự rụng tự nhiên khi chín); đồng thời sửa mã chữ 'Ð' (U+00D0) thành 'Đ' (U+0110). |

### Iti 89 — Kinh Devadatta (*Devadattasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti89:2.1` | *“Tīhi, bhikkhave, asaddhammehi abhibhūto pariyādinnacitto devadatto āpāyiko nerayiko kappaṭṭ...* | Này các Tỷ-kheo, bị ba phi diệu pháp chinh phục, với tâm bị xâm chiếm... | “Này các Tỷ-kheo, bị ba phi chánh pháp áp đảo và tâm bị xâm chiếm, Devadatta phải đọa vào đọa xứ, phải đọa vào địa ngục, t... | Thống nhất asaddhamma là “phi chánh pháp” đồng bộ với saddhamma = “Chánh pháp” ở Iti 86, đồng thời thể hiện rõ hậu tố trừu tượng -tā của pāpamittatāya (“sự thân cận ác bằng hữu” ở 2.4) và cụm oramattakena visesādhigamena (“một chút thành tựu đặc thù nhỏ nhoi” ở 2.5). |
| `iti89:3.1` | *“Mā jātu koci lokasmiṁ,* | Người khởi lên ác dục, / Không được sanh đời này, | “Chớ bao giờ có một ai ở đời, | Phục hồi sắc thái cầu khiến/cảnh tỉnh của cấu trúc 'Mā jātu ... udapajjatha' (chớ bao giờ sinh ra), đồng thời chuẩn hóa chính tả 'sinh' thay 'sanh'. |
| `iti89:4.2` | *bhāvitattoti sammato;* | Ðược nhận có tự ngã, | Được tôn nhận là bậc đã tu tập tự thân; | Sửa lỗi dịch sai nghĩa giáo lý nghiêm trọng: 'bhāvitatto' (bhāvita + atta) là 'bậc đã tu tập tự thân/tu tập tâm', hoàn toàn không có nghĩa 'có tự ngã'; đồng thời loại bỏ 2 dòng dư không có trong Mahāsaṅgīti trước câu 4.1 và thống nhất tên 'Devadatta'. |
| `iti89:5.4` | *catudvāraṁ bhayānakaṁ.* | Cõi địa ngục A-tỳ, / Với bốn cửa đóng chặt, / Ðầy đủ những sợ hãi. | Có bốn cửa, thật khủng khiếp. | Giữ chuẩn chính tả Pāli 'Avīci' theo quy chuẩn và lược bỏ cụm 'đóng chặt' do bản cũ thêm vào ngoài nguyên bản 'catudvāraṁ bhayānakaṁ'. |
| `iti89:6.2` | *pāpakammaṁ akubbato;* | Với người không làm ác, | Người không hề làm điều ác nào; | Đảm bảo phân từ sở hữu/tặng cách akubbato quy chiếu chính xác về Aduṭṭhassa (“người vô tội” ở 6.1, ám chỉ đức Như Lai), loại bỏ hoàn toàn nguy cơ lẫn quy chiếu do đại từ “Kẻ” ở bản nháp T1. |
| `iti89:7.1` | *Samuddaṁ visakumbhena,* | Với các ghè đựng đầy, / Ðầy cả với thuốc độc. / Không thể ô nhiễm được, / Vì đại dương quá lớn. | Ai tưởng rằng với bình thuốc độc, | Khôi phục số ít của 'visakumbhena' (một bình thuốc độc, không phải số nhiều 'các ghè') và giữ đủ sắc thái của tính từ 'bhesmā' (thật đáng sợ / uy nghiêm) ở 7.4 mà bản cũ bỏ sót. |
| `iti89:8.4` | *vādo tamhi na rūhati.* | Lời nói không dùng tới, / Bậc chứng ngộ như vậy. | Lời ấy nơi Ngài chẳng thể bén rễ. | Hiệu đính động từ 'na rūhati' (từ √ruh = mọc lên, bén rễ, tác hại), bản cũ dịch lệch thành 'không dùng tới'. |
| `iti89:11.0` | *Tassuddānaṁ* | (Lược bỏ phần kết phẩm và kệ tóm tắt) | Kệ tóm tắt phẩm này: | Khôi phục đầy đủ dòng kết Phẩm Thứ Tư (iti89:10.3) và kệ Tassuddānaṁ (iti89:11.0–11.4), dịch sát từng từ khóa Pāli không thêm chú giải ngoài nguyên bản và chuẩn hóa cavana thành “Mạng chung”. |

### Iti 90 — Kinh Ba Tịnh Tín Tối Thắng (*Aggappasādasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti90:2.3` | *Yāvatā, bhikkhave, sattā apadā vā dvipadā vā catuppadā vā bahuppadā vā rūpino vā arūpino vā ...* | so sánh các chúng sanh ... không có tưởng không không có tưởng | Này các Tỷ-kheo, trong tất cả các loài chúng sinh, dù không chân, hai chân, bốn chân hay nhiều chân; có sắc hay không có s... | Chuẩn hóa chính tả toàn dân 'sinh' (bỏ 'sanh') và thuật ngữ 'phi tưởng phi phi tưởng' cho nevasaññināsaññino; chuẩn hóa 'bậc Chánh Đẳng Giác'. |
| `iti90:3.1` | *Yāvatā, bhikkhave, dhammā saṅkhatā vā asaṅkhatā vā, virāgo tesaṁ aggamakkhāyati, yadidaṁ mad...* | chấp nhận được nhổ lên | Này các Tỷ-kheo, trong tất cả các pháp hữu vi hay vô vi, ly tham được tuyên thuyết là tối thắng trong các pháp ấy, tức là ... | Hiệu đính lỗi số hóa/dịch sai nghiêm trọng: Pāli 'ālayasamugghāto' (ālaya = chỗ nương bám, luyến ái, chấp trước; samugghāta = nhổ sạch tận gốc), bản cũ in nhầm thành 'chấp nhận'. |
| `iti90:3.2` | *Ye, bhikkhave, virāge dhamme pasannā, agge te pasannā.* | những ai có lòng tín thành nơi ly tham | Này các Tỷ-kheo, những ai có lòng tịnh tín nơi pháp ly tham, những vị ấy có lòng tịnh tín nơi tối thắng. | Khôi phục từ 'dhamme' trong cụm Pāli 'virāge dhamme' mà bản cũ lược sót; đồng bộ 'tịnh tín' cho pasāda. |
| `iti90:4.1` | *Yāvatā, bhikkhave, saṅghā vā gaṇā vā, tathāgatasāvakasaṅgho tesaṁ aggamakkhāyati, yadidaṁ ca...* | So sánh tất cả Tăng chúng hay hội chúng ... đáng cung kính, đáng tôn trọng, đáng cúng dường, đáng chắp tay, là phước điền vô thượng ở đời. | Này các Tỷ-kheo, trong tất cả các giáo đoàn hay hội chúng, Tăng chúng đệ tử của Như Lai được tuyên thuyết là tối thắng tro... | Phân biệt rõ saṅghā chung (“giáo đoàn”) với Tăng chúng đệ tử Như Lai, làm sáng tỏ từ nguyên bốn phẩm tính āhuneyya–pāhuneyya–dakkhiṇeyya–añjalikaraṇīya và thống nhất “ruộng phước vô thượng” (đồng bộ với kệ iti90:6.4, tránh lặp nghĩa “ruộng phước điền”). |
| `iti90:4.3` | *Agge kho pana pasannānaṁ aggo vipāko hoti.* | Với những ai có lòng tín thành nơi tối thượng, này các Tỷ-kheo có ba quả dị thục là quả tối thượng. | Và với những ai có lòng tịnh tín nơi tối thắng, quả dị thục cũng là tối thắng. | Hiệu đính lỗi ghép nhầm câu 4.4 vào 4.3 của bản cũ và khôi phục trọn vẹn câu kết 4.4 ('Ime kho, bhikkhave, tayo aggappasādā”ti.'). |
| `iti90:5.2` | *aggaṁ dhammaṁ vijānataṁ;* | Biết tối thắng Chánh pháp ... Tín thành pháp tối thắng ... Phước điền bậc tối thượng. | Biết rõ Chánh pháp thật tối thắng; | Hiệu đính triệt để lỗi cú pháp/danh loại “Chánh pháp bậc tối thắng”, mơ hồ chủ–bị động ở dakkhiṇeyye (5.4), và lỗi lặp nghĩa Hán-Việt “ruộng phước điền bậc vô thượng” (6.4) trong bản nháp T1. |

### Iti 91 — Kinh Sinh Kế (*Jīvikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti91:2.1` | *“Antamidaṁ, bhikkhave, jīvikānaṁ yadidaṁ piṇḍolyaṁ.* | Này các Tỷ-kheo, nghĩa này là nghề tận cùng trong các nghề nuôi sống, tức là đi bát khất thực; | “Này các Tỷ-kheo, trong các sinh kế, đây là sinh kế thấp hèn nhất, tức là đi khất thực. | Hiệu đính lỗi chính tả số hóa 'nghĩa này' (do gõ nhầm 'nghề này') và dịch rõ sắc thái 'antamidaṁ' là sinh kế thấp hèn nhất theo ngữ cảnh. |
| `iti91:2.8` | *So ca hoti abhijjhālu kāmesu tibbasārāgo, byāpannacitto paduṭṭhamanasaṅkappo, muṭṭhassati as...* | với lòng tham sắc xảo (iti91:2.8) / với lòng sắc xảo (iti92:2.2) | Thế nhưng vị ấy lại tham lam, tham đắm mãnh liệt trong các dục, tâm đầy sân hận, ý tư duy ác độc, thất niệm, không tỉnh gi... | Hiệu đính lỗi từ ngữ “sắc xảo” và thiếu từ “tham” của bản cũ, đồng thời bỏ lặp chữ “dục” ở bản nháp T1, phản ánh chuẩn hợp từ kāmesu tibbasārāgo. |
| `iti91:2.9` | *Seyyathāpi, bhikkhave, chavālātaṁ ubhatopadittaṁ majjhe gūthagataṁ neva gāme kaṭṭhatthaṁ pha...* | ở giữa lại lắm phân | Này các Tỷ-kheo, ví như cây củi hỏa thiêu cháy cả hai đầu, ở giữa lại dính đầy phân, không dùng làm củi ở trong làng mà cũ... | Hiệu đính lỗi chính tả 'lắm phân' (gõ nhầm từ 'lấm phân') cho Pāli 'majjhe gūthagataṁ'. |
| `iti91:4.1` | *Kāsāvakaṇṭhā bahavo,* | [Bản HT. Thích Minh Châu bỏ sót toàn bộ khổ kệ 4.1–4.4] | Nhiều kẻ quấn cà-sa quanh cổ, | Khôi phục trọn vẹn khổ kệ 4 bị lược sót, sửa triệt để lỗi TM cũ ở 4.2 (“Không chế ngự là ác;” -> “Tính hạnh xấu ác, không chế ngự;”) và đồng bộ 100% cả hai khổ kệ 4.1–5.4 với Iti 48:4.1–5.4 (iti_b06_final.json). |

### Iti 92 — Kinh Nắm Góc Y Tăng-già-lê (*Saṅghāṭikaṇṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti92:2.2` | *so ca hoti abhijjhālu kāmesu tibbasārāgo byāpannacitto paduṭṭhamanasaṅkappo muṭṭhassati asam...* | với lòng sắc xảo | nhưng vị ấy lại tham lam, tham đắm mãnh liệt trong các dục, tâm đầy sân hận, ý tư duy ác độc, thất niệm, không tỉnh giác, ... | Hiệu đính lỗi thiếu từ 'tham' và từ 'sắc xảo' trong bản cũ; dịch chuẩn Pāli 'kāmesu tibbasārāgo' đồng bộ với Iti 91:2.8. |
| `iti92:3.1` | *Yojanasate cepi so, bhikkhave, bhikkhu vihareyya.* | Và này các Tỷ-kheo, dầu vị Tỷ-kheo ấy có sống cách xa một trăm do-tuần, nhưng vị ấy không tham lam ... niệm được an trú... | Này các Tỷ-kheo, dù cho vị Tỷ-kheo ấy có sống cách xa đến một trăm do-tuần, | Nối liền câu phức nhượng bộ 3.1–3.3 đối xứng với 2.1–2.3, bỏ chữ “chánh” thừa ở upaṭṭhitassati (“niệm được an trú”), và chuẩn hóa nhịp/sắc thái kệ 4.4 (“Chưa tịch diệt đối bậc tịch diệt;”) cùng 6.1–6.3 (“cùng”). |

### Iti 93 — Kinh Ba Ngọn Lửa (*Aggisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti93:4.2` | *ariyadhamme akovide;* | Không thiện xảo Thánh pháp / ... / Quán tưởng sự bất tịnh | Chẳng thông hiểu pháp của bậc Thánh; | Thay từ khẩu ngữ “thạo” và bỏ chữ “giáo/pháp” thừa ngoài Pāli ở bản nháp T1, phân biệt rõ ariyadhamma (4.2) với sammāsambuddhasāsana (6.2), giữ đúng thuật ngữ “tưởng bất tịnh” (asubhasaññino) và dấu chấm cuối khổ 6. |
| `iti93:8.4` | *asesaṁ dukkhamaccaguṁ.* | [Bản HT. Thích Minh Châu bỏ sót dòng kệ 8.4] | Vượt thoát khổ đau không còn sót. | Khôi phục dòng kệ Pāli 'asesaṁ dukkhamaccaguṁ' bị lược sót trong bản dịch cũ. |

### Iti 94 — Kinh Quán Sát (*Upaparikkhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti94:2.1` | *“Tathā tathā, bhikkhave, bhikkhu upaparikkheyya yathā yathāssa upaparikkhato bahiddhā cassa ...* | không bị khủng bố | “Này các Tỷ-kheo, vị Tỷ-kheo hãy quán sát sao cho khi vị ấy quán sát như vậy, thức của vị ấy đối với bên ngoài không bị tá... | Hiệu đính sắc thái 'na paritasseyya' theo từ điển chuẩn (bồn chồn, lo âu, xao xuyến do chấp thủ), tránh từ 'khủng bố' mang nghĩa lệch lạc trong tiếng Việt hiện đại. |
| `iti94:2.2` | *Bahiddhā, bhikkhave, viññāṇe avikkhitte avisaṭe sati ajjhattaṁ asaṇṭhite anupādāya aparitass...* | [Bản HT. Thích Minh Châu gộp 2.1–2.2, lược mệnh đề điều kiện lặp lại, dùng “khủng bố” cho paritasseyya và mắc lỗi gõ “sanh gìa”] | Này các Tỷ-kheo, khi thức đối với bên ngoài không bị tán loạn, không bị tản mác, đối với bên trong không bị trú chấp, thì ... | Khôi phục đầy đủ mệnh đề điều kiện 2.2, tách rạch ròi định sở cách độc lập (viññāṇe ... sati) với chủ thể vị Tỷ-kheo (anupādāya aparitassato, đồng bộ bổ sung “vị ấy” ở 2.1), chuẩn hóa “bồn chồn lo âu” và cân chỉnh nhịp kệ 3.3–3.4 thành 7-7-7-7. |

### Iti 95 — Kinh Ba Loại Dục Sinh (*Kāmūpapattisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti95:0.4` | *Kāmūpapattisutta* | (Kinh Dục sanh / không có tiêu đề tách biệt) | Kinh Dục Sinh | Sát tuyệt đối tiêu đề Pāli Kāmūpapattisutta (không bổ sung số từ ngoài nguyên bản) và thống nhất chính tả “sinh”. |
| `iti95:2.3` | *Paccupaṭṭhitakāmā, nimmānaratino, paranimmitavasavattino—* | Dục đối với sự vật hiện tại, sự thích thú đối với sự vật mình tạo ra, sự chấp nhận sự vật do người khác tạo ra. | Những chúng sinh có dục lạc hiện sẵn, chư Thiên cõi Hóa Lạc, và chư Thiên cõi Tha Hóa Tự Tại— | Chuẩn hóa đúng danh xưng hai cõi trời Dục giới theo Hiến pháp v1.1.0-LOCKED (nimmānaratino = cõi Hóa Lạc; paranimmitavasavattino = cõi Tha Hóa Tự Tại) và sửa sắc thái vasavattino (tự tại chi phối, không phải chỉ là 'chấp nhận'). |
| `iti95:3.6` | *saṁsāraṁ nātivattare.* | (bị lược sót trong bản dịch kệ) | Đều chẳng vượt thoát vòng luân hồi. | Phục hồi câu kệ saṁsāraṁ nātivattare bị lược sót trong bản HT. Thích Minh Châu. |
| `iti95:4.1` | *Etamādīnavaṁ ñatvā,* | Thái độ người Hiền trí, | Biết rõ nỗi nguy hại này | Phục hồi đầy đủ Etamādīnavaṁ ñatvā kāmabhogesu (biết rõ nỗi nguy hại này nơi sự hưởng dục), bỏ dấu phẩy cuối 4.1 để tránh bổ ngữ lơ lửng và bỏ lặp từ “dục lạc” giữa 4.2 và 4.3. |
| `iti95:5.1` | *Piyarūpasātagadhitaṁ,* | Bị trói buộc đáng ưa, / Ái lạc thật khả ái, / Cắt đứt dòng khó vượt, | Dòng gắn chặt vào điều khả ái, ngọt ngào, | Thể hiện chính xác đối cách số ít Piyarūpasātagadhitaṁ bổ nghĩa trực tiếp cho sotaṁ duraccayaṁ (“dòng chảy”), tránh hiểu nhầm thành bậc giải thoát đang bị trói buộc. |
| `iti95:5.3` | *Asesaṁ parinibbanti,* | Họ làm cho lắng dịu, Không có vật dư thừa, | Họ chứng nhập Niết-bàn không dư sót, | Dịch chuẩn xác động từ Asesaṁ parinibbanti (chứng nhập Niết-bàn hoàn toàn không dư sót). |
| `iti95:6.1` | *Ariyaddasā vedaguno,* | Bậc Thấy Thánh, thông tuệ, | Những bậc thấy Thánh pháp, thông đạt trí tuệ, | Dịch chuẩn ariyaddasā (thấy Thánh pháp / điều cao thượng) mà không đưa thành tố sacca (“đế”) ngoài nguyên bản, phân biệt với thuật ngữ khóa cứng ariyasacca. |

### Iti 96 — Kinh Ách Phược Dục (*Kāmayogasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti96:2.2` | *Kāmayogavisaṁyutto, bhikkhave, bhavayogayutto anāgāmī hoti anāgantā itthattaṁ.* | Những ai chế ngự được sự trói buộc của dục, này các Tỷ-kheo, nhưng còn bị trói buộc bởi trói buộc của hữu, những vị ấy là hạng Bất lai, không trở lui lại có mặt ở đây. | Này các Tỷ-kheo, người đã thoát khỏi ách phược của dục nhưng còn bị trói buộc bởi ách phược của hữu là bậc Bất lai, không ... | Hiệu đính kāmayogavisaṁyutto (đã thoát khỏi ách phược của dục, thay vì chỉ 'chế ngự') và dùng thuật ngữ chuẩn 'ách phược' cho yoga. |
| `iti96:3.4` | *jātimaraṇagāmino.* | Đi đến sanh và tử. | Bước đi trong vòng sinh và tử. | Thống nhất chính tả “sinh”, tránh lặp từ “mãi” với câu 3.3 (giữ Canonical TM) và đồng bộ giới từ công cụ cách “bị trói bởi” cho bhavayogena saṁyuttā ở 4.3 với 3.1. |

### Iti 97 — Kinh Thiện Giới (*Kalyāṇasīlasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti97:2.1` | *“Kalyāṇasīlo, bhikkhave, bhikkhu kalyāṇadhammo kalyāṇapañño imasmiṁ dhammavinaye ‘kevalī vus...* | Này các Tỷ-kheo, một Tỷ-kheo, có giới tốt lành, có pháp tốt lành, có tuệ tốt lành được gọi trong Pháp và Luật này là vị toàn hảo. | “Này các Tỷ-kheo, vị Tỷ-kheo có giới thiện lành, có pháp thiện lành, có tuệ thiện lành, trong Pháp và Luật này được gọi là... | Phục hồi đầy đủ cả ba danh hiệu Pāli 'kevalī vusitavā uttamapuriso' (bản cũ lược sót vusitavā và uttamapuriso). |
| `iti97:3.2` | *Idha, bhikkhave, bhikkhu sīlavā hoti, pātimokkhasaṁvarasaṁvuto viharati, ācāragocarasampanno...* | Ở đây này các Tỷ-kheo, vị Tỷ-kheo giữ giới, sống chế ngự với sự chế ngự của giới bổn Patimokkha, đầy đủ oai nghi chánh hạnh, thấy sợ hãi trong những lỗi nhỏ nhặt, chấp nhận và học tập trong các học pháp. | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo có giới hạnh, sống thu thúc trong sự phòng hộ của giới bổn Pātimokkha, đầy đủ oai nghi ... | Bổ sung dấu trường âm Pāli chuẩn cho Pātimokkha và dịch sát ācāragocarasampanno (đầy đủ oai nghi và hành xứ). |
| `iti97:3.4` | *Iti kalyāṇasīlo.* | (bị lược sót) | Như vậy gọi là có giới thiện lành. | Phục hồi phân đoạn Iti kalyāṇasīlo bị lược sót trong bản HT. Thích Minh Châu. |
| `iti97:4.2` | *Idha, bhikkhave, bhikkhu sattannaṁ bodhipakkhiyānaṁ dhammānaṁ bhāvanānuyogamanuyutto viharati.* | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo sống chuyên tâm chuyên chú tu tập Bảy pháp giác chi. | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo sống chuyên tâm nỗ lực tu tập bảy pháp phần Bồ-đề. | Dịch đúng nguyên từ sattannaṁ bodhipakkhiyānaṁ dhammānaṁ (bảy pháp phần Bồ-đề, tức 7 nhóm trợ đạo) thay vì thu hẹp thành 'Bảy pháp giác chi'. |
| `iti97:6.1` | *Iti kalyāṇasīlo kalyāṇadhammo kalyāṇapañño imasmiṁ dhammavinaye ‘kevalī vusitavā uttamapuris...* | Như vậy, một người có giới tốt lành, có pháp tốt lành, có tuệ tốt lành được gọi trong Pháp và Luật là vị toàn hảo. | Như vậy, vị có giới thiện lành, có pháp thiện lành, có tuệ thiện lành, trong Pháp và Luật này được gọi là ‘bậc toàn mãn, b... | Phục hồi đầy đủ 'kevalī vusitavā uttamapuriso' và đại từ chỉ định 'imasmiṁ' (trong Pháp và Luật này). |
| `iti97:7.3` | *Taṁ ve kalyāṇasīloti,* | Vị ấy, vị thiện giới, / Tỷ-kheo có tàm quý. / ... Vị ấy, vị thiện pháp, / Tỷ-kheo không tự mãn. / ... Vị ấy, vị thiện tuệ, / Tỷ-kheo không lậu hoặc. | Người ấy thật được gọi ‘có giới thiện lành’, | Bảo toàn chuẩn xác cấu trúc trích dẫn -ti ... āhu với song đối cách trên cả ba khổ kệ 7–9 (kalyāṇasīlo/dhammo/pañño là danh hiệu được gọi, còn vị Tỷ-kheo là đối tượng được gọi) và loại bỏ chữ “quý” (ottappa) thừa không có trong hirīmanaṁ. |

### Iti 98 — Kinh Hai Hạng Bố Thí (*Dānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti98:2.1` | *“Dvemāni, bhikkhave, dānāni—* | Này các Tỷ-kheo, có hai loại bố thí này... có hai loại nhiếp thọ này: tài vật nhiếp thọ và pháp nhiếp thọ. | “Này các Tỷ-kheo, có hai loại bố thí này— | Dùng lượng từ tự nhiên “hai loại” thống nhất cho cả ba cặp (iti98:2.1–4.3), chuẩn hóa tiêu đề “Kinh Bố Thí” (iti98:0.4) và diễn đạt rõ công cụ cách dhammānuggaha = “trợ giúp bằng Pháp” tránh hiểu nhầm thành giúp đỡ cho Pháp. |
| `iti98:5.4` | *Viññū pajānaṁ ko na yajetha kāle.* | Bậc trí rõ biết vậy, Ai lại không cúng dường, | Bậc trí hiểu rõ, ai lại không cúng dường đúng lúc? | Phục hồi từ kāle (đúng lúc / đúng thời) bị lược sót trong bản HT. Thích Minh Châu. |

### Iti 99 — Kinh Bậc Tam Minh (*Tevijjasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti99:2.1` | *“Dhammenāhaṁ, bhikkhave, tevijjaṁ brāhmaṇaṁ paññāpemi, nāññaṁ lapitalāpanamattena.* | Này các Tỷ-kheo, Ta tuyên bố vị Bà-la-môn có ba minh là đúng pháp, không phải vị khác chỉ mở miệng bập bẹ. | “Này các Tỷ-kheo, Ta chỉ bày vị Bà-la-môn bậc Tam Minh là theo đúng pháp, chứ không phải kẻ khác chỉ do lặp lại lời truyền... | Dịch chuẩn sắc thái công cụ cách -mattena (“chỉ do”) đồng bộ tại 2.1, 3.1 và 5.3, đồng thời diễn đạt trang nghiêm và chính xác lapitalāpana (lặp lại lời truyền tụng suông). |
| `iti99:3.2` | *Idha, bhikkhave, bhikkhu anekavihitaṁ pubbenivāsaṁ anussarati, seyyathidaṁ—ekampi jātiṁ dvep...* | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo nhớ đến người đời quá khứ, ví như một đời, hai đời, ... một trăm đời, hai trăm đời, một ngàn đời, một trăm ngàn đời, nhiều thành kiếp, nhiều hoại kiếp, nhiều thành hoại kiếp. Vị ấy nhớ rằng: "Tại chỗ kia ta có tên như thế này, dòng họ như thế này, giai cấp như thế này, thọ khổ lạc như thế này, tuổi thọ đến mức như thế này..." | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo nhớ lại nhiều đời sống quá khứ, như là—một đời, hai đời, ba đời, bốn đời, năm đời, mười... | Hiệu đính 5 điểm: (1) sửa lỗi số hóa 'người đời quá khứ' -> 'nhiều đời sống quá khứ'; (2) bỏ mục thừa 'hai trăm đời' không có trong Pāli; (3) khôi phục đúng thứ tự Pāli saṁvaṭṭakappe (hoại kiếp) trước vivaṭṭakappe (thành kiếp); (4) bổ sung evamāhāro ('ăn uống như thế này') bị lược sót ở cả hai vế; (5) thống nhất chính tả 'sinh' và ngoặc đơn cong lồng trong lời dẫn. |
| `iti99:4.1` | *Puna caparaṁ, bhikkhave, bhikkhu dibbena cakkhunā visuddhena atikkantamānusakena satte passa...* | ...thấy sự sống và chết của chúng sanh... được sanh lên thiện thú, Thiên giới, cõi đời này... | Lại nữa, này các Tỷ-kheo, vị Tỷ-kheo với thiên nhãn thuần tịnh, vượt khỏi phàm nhân, thấy các chúng sinh đang chết đi và đ... | Sửa lỗi dịch nhầm 'sugatiṁ saggaṁ lokaṁ' thành 'thiện thú, Thiên giới, cõi đời này' (saggaṁ lokaṁ = cõi trời / thế giới chư Thiên), chỉnh đúng thứ tự 'cavamāne upapajjamāne' (đang chết đi và đang tái sinh) và thống nhất chính tả 'sinh'. |
| `iti99:6.1` | *“Pubbenivāsaṁ yoveti,* | (Bản cũ có thêm một khổ kệ 6 câu mở đầu: 'Ai biết được đời trước, Với Thiên giới đọa xứ, Người ấy, Ta tuyên bố, Là vị Bà-la-môn, Chớ không phải ai khác, Chỉ mở miệng bập bẹ.') | “Ai biết rõ các đời quá khứ, | Bám sát nguyên bản Mahāsaṅgīti Bilara chỉ có đúng hai khổ kệ 4 câu (iti99:6.1–6.4 và iti99:7.1–7.4), không chèn thêm khổ kệ dị bản thừa. |
| `iti99:6.3` | *Atho jātikkhayaṁ patto,* | Vị ấy đạt sanh diệt, | Lại chứng đạt đoạn tận tái sinh, | Hiệu đính jātikkhayaṁ patto thành “chứng đạt đoạn tận tái sinh”, sửa lỗi hiểu nhầm “sanh diệt” ở bản cũ, tránh rút gọn mơ hồ “chứng tận” và thống nhất chính tả “sinh”. |

### Iti 100 — Kinh Bà-la-môn Pháp Thí (*Brāhmaṇadhammayāgasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti100:2.2` | *Tassa me tumhe puttā orasā mukhato jātā dhammajā dhammanimmitā dhammadāyādā, no āmisadāyādā.* | Các Thầy thật là con của Ta từ miệng sanh, từ Pháp sanh, từ Pháp tạo thành, thừa tự Pháp, không thừa tự tài vật. | Các ông là những người con ruột thịt của Ta, sinh ra từ miệng Ta, sinh ra từ Pháp, do Pháp tạo thành, là những người thừa ... | Khôi phục nghĩa 'puttā orasā' (những người con ruột thịt), chuẩn hóa tôn ti xưng hô Nikāya 'Các ông' thay cho 'Các Thầy' và chuẩn hóa chính tả toàn dân 'sinh' thay cho 'sanh'. |

### Iti 101 — Kinh Bốn Vật Dễ Tìm (*Sulabhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti101:2.1` | *“Cattārimāni, bhikkhave, appāni ceva sulabhāni ca, tāni ca anavajjāni.* | Này các Tỷ-kheo, có bốn loại này là ít oi, dễ được, và không có lỗi lầm. | “Này các Tỷ-kheo, có bốn vật này nhỏ mọn, dễ tìm và không lỗi lầm. | Sửa lỗi chính tả số hóa 'ít oi' và hiệu đính ngữ nghĩa 'appa' trong văn cảnh Tứ y chỉ thành 'nhỏ mọn' (vật đơn sơ, ít giá trị) để tránh mâu thuẫn với 'dễ tìm' (sulabha), áp dụng đồng bộ từ 2.1 đến 2.8 và 3.2. |
| `iti101:2.8` | *Yato kho, bhikkhave, bhikkhu appena ca tuṭṭho hoti sulabhena ca anavajjena ca, idamassāhaṁ a...* | Này các Tỷ-kheo, nếu Tỷ-kheo biết đủ, với các loại ít oi, dễ được này, Ta tuyên bố rằng đây là một chi phần Sa-môn hạnh của vị ấy. | Này các Tỷ-kheo, khi nào vị Tỷ-kheo biết đủ với vật nhỏ mọn, dễ tìm và không lỗi lầm, Ta tuyên bố đó là một trong những ch... | Khôi phục cụm 'anavajjena ca' (và không lỗi lầm) bị bản cũ bỏ sót, đồng bộ 'nhỏ mọn' cho 'appa' và dịch chính xác 'aññataraṁ sāmaññaṅgaṁ'. |
| `iti101:3.6` | *disā nappaṭihaññati.* | Tâm không bị lo lắng, / Về phương hướng phải đi, | Cũng không chướng ngại ở phương nào. | Dịch sát động từ 'disā nappaṭihaññati' (không bị chướng ngại ở bất cứ phương nào) thay vì diễn ý 'lo lắng về phương hướng phải đi'. |

### Iti 102 — Kinh Lậu Tận (*Āsavakkhayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti102:2.3` | *Idaṁ dukkhanti, bhikkhave, jānato passato āsavānaṁ khayo hoti. Ayaṁ dukkhasamudayoti, bhikkh...* | Như vậy, này các Tỷ-kheo, cho người biết, cho người thấy, "Ðây là Con đường đưa đến khổ diệt ". là sự diệt tận các lậu hoặc. | Này các Tỷ-kheo, đối với người biết, người thấy ‘Đây là khổ’, có sự diệt tận các lậu hoặc. Này các Tỷ-kheo, đối với người ... | Bỏ chữ 'Như vậy' thừa trước Đế thứ tư không có trong Pāli, sửa lỗi dấu câu/chính tả số hóa (Ð -> Đ) và chuyển tặng/sở hữu cách 'jānato passato' sang diễn đạt tự nhiên 'đối với người biết, người thấy' đồng bộ từ 2.1 đến 2.4. |
| `iti102:3.4` | *tato aññā anantarā.* | Tiếp đến là chánh trí, / Chánh trí này vô thượng, | Tiếp theo liền đó là chánh trí. | Pāli 'tato aññā anantarā' nghĩa là 'tiếp theo liền đó là chánh trí'; bản cũ thêm câu 'Chánh trí này vô thượng' không có trong nguyên bản. |
| `iti102:4.2` | *vimuttiñāṇamuttamaṁ;* | Giải thoát trí tối thượng / Tận diệt trí khởi lên: / "Kiết sử được đoạn tận". | Trí giải thoát tối thượng khởi sinh, | Bảo toàn trọn vẹn quan hệ đồng vị giữa 'vimuttiñāṇamuttamaṁ' và 'khaye ñāṇaṁ' dưới một động từ duy nhất 'Uppajjati', xác định rõ 'uttamaṁ' bổ nghĩa cho 'trí giải thoát' và tránh lặp đuôi 'tận'. |
| `iti102:5.4` | *sabbaganthappamocanan”ti.* | Không thể chứng Niết-bàn, / Giải thoát mọi trói buộc. | Sự giải thoát khỏi mọi trói buộc.” | Bổ sung giới từ 'khỏi' chuẩn xác ngữ pháp tiếng Việt cho hợp từ 'sabbaganthappamocanaṁ' (sự giải thoát khỏi mọi trói buộc) và giữ rõ đại từ chỉ định 'idaṁ' (Niết-bàn này). |

### Iti 103 — Kinh Sa-môn Và Bà-la-môn (*Samaṇabrāhmaṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti103:3.2` | *te kho me, bhikkhave, samaṇā vā brāhmaṇā vā samaṇesu ceva samaṇasammatā brāhmaṇesu ca brāhma...* | chứng đạt và an trú mục đích Sa-môn hạnh hay mục đích Bà-la-môn hạnh. | này các Tỷ-kheo, những Sa-môn hay Bà-la-môn ấy được Ta công nhận là Sa-môn trong hàng Sa-môn và là Bà-la-môn trong hàng Bà... | Bản Pāli đoạn khẳng định dùng cặp liên từ 'ceva... ca' và 'ca... ca' (và), khác với 'vā... vā' (hay) ở đoạn phủ định 2.2. |
| `iti103:4.2` | *atho dukkhassa sambhavaṁ;* | Khổ và khổ hiện hữu, | Cũng như sự tập khởi của khổ; | Thống nhất dịch 'dukkhassa sambhavaṁ' là 'sự tập khởi của khổ' ở cả 4.2 và 6.2 (bản cũ dịch lệch thành 'khổ hiện hữu' ở 4.2). |
| `iti103:5.3` | *Abhabbā te antakiriyāya,* | Họ không thể chấm dứt, / Sanh già họ phải đến. | Họ không thể đạt sự chấm dứt, | Diễn đạt trọn vẹn danh từ tặng cách 'antakiriyāya' ('đạt sự chấm dứt', tránh động từ treo thiếu bổ ngữ và tránh lặp 'đi đến' với 5.4), áp dụng đối xứng tại 7.3 và chuẩn hóa 'sinh' thay cho 'sanh'. |

### Iti 104 — Kinh Thành Tựu Giới Hạnh (*Sīlasampannasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti104:2.1` | *“Ye te, bhikkhave, bhikkhū sīlasampannā samādhisampannā paññāsampannā vimuttisampannā vimutt...* | Ta tuyên bố rằng chỉ thấy các vị như vậy là lợi ích nhiều cho các Tỷ-kheo ấy; | “Này các Tỷ-kheo, những vị Tỷ-kheo nào thành tựu giới, thành tựu định, thành tựu tuệ, thành tựu giải thoát, thành tựu giải... | Hiệu đính lỗi ngữ pháp sở hữu cách tân ngữ 'dassanaṁ tesaṁ bhikkhūnaṁ' (việc thấy các vị Tỷ-kheo ấy đem lại nhiều lợi ích cho người thấy, không phải lợi ích cho các vị ấy) và giữ đúng cặp tương ứng 'Ye te ... tesaṁ'. |
| `iti104:3.1` | *“Pāmojjakaraṇaṁ ṭhānaṁ,* | Ðây là căn cứ địa / Những vị phóng hào quang, | “Đây là duyên cớ sinh hân hoan, | Hiệu đính lỗi đọc nhầm 'Pāmojjakaraṇaṁ ṭhānaṁ' (duyên cớ sinh niềm hân hoan) thành 'phóng hào quang' ở bản cũ. |
| `iti104:4.2` | *bhāsayanti pabhaṅkarā;* | Họ nói lên diệu pháp, / Họ phóng được hào quang | Những đấng quang minh chiếu sáng ngời; | Dịch 'bhāsayanti pabhaṅkarā' theo ngữ căn √bhās (chiếu sáng, song hành với 'jotayanti') và giữ sắc thái số nhiều, tránh lặp tiếng 'rạng'. |

### Iti 105 — Kinh Khát Ái Sinh Khởi (*Taṇhuppādasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti105:2.6` | *itibhavābhavahetu vā, bhikkhave, bhikkhuno taṇhā uppajjamānā uppajjati.* | Do nhân sanh hữu, không sanh hữu, này các Tỷ-kheo, ái sanh khởi cho Tỷ-kheo. | hoặc vì nhân sinh hữu thế này hay thế khác, này các Tỷ-kheo, mà khát ái khi sinh khởi thì khởi lên nơi vị Tỷ-kheo. | Dịch sát 'itibhavābhavahetu' ('sinh hữu thế này hay thế khác'), giữ chuẩn cụm lặp căn từ 'uppajjamānā uppajjati' và giới từ sở hữu 'nơi vị Tỷ-kheo' (bhikkhuno) đồng bộ toàn bài. |
| `iti105:4.4` | *sato bhikkhu paribbaje”ti.* | Chánh niệm vị Tỷ-kheo, / Du hành trong thế giới. | Tỷ-kheo nên chánh niệm du hành.” | Thể hiện đúng khả năng cách sách tấn ngôi 3 số ít 'paribbaje' ('nên du hành') và bỏ cụm 'trong thế giới' thêm ngoài nguyên bản Pāli. |

### Iti 106 — Kinh Có Phạm Thiên Trong Nhà (*Sabrahmakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti106:2.1` | *“Sabrahmakāni, bhikkhave, tāni kulāni yesaṁ puttānaṁ mātāpitaro ajjhāgāre pūjitā honti.* | những gia đình ấy được chấp nhận ngang bằng với Phạm thiên. | “Này các Tỷ-kheo, những gia đình nào mà con cái tôn kính cha mẹ ở trong nhà, những gia đình ấy có Phạm thiên. | Dịch chính xác tiền tố sở hữu 'sa-' trong 'sabrahmakāni' (có Phạm thiên trong nhà) thay vì 'được chấp nhận ngang bằng với Phạm thiên'. |
| `iti106:2.2` | *Sapubbadevatāni, bhikkhave, tāni kulāni yesaṁ puttānaṁ mātāpitaro ajjhāgāre pūjitā honti.* | (Bản cũ lược bỏ toàn bộ đoạn Sapubbadevatāni và ‘Pubbadevatā’ti) | Này các Tỷ-kheo, những gia đình nào mà con cái tôn kính cha mẹ ở trong nhà, những gia đình ấy có chư Thiên thuở ban đầu. | Khôi phục trọn vẹn pháp thứ hai 'Sapubbadevatāni' (2.2) và lời giải thích 'Pubbadevatā' (3.2) của nguyên bản Mahāsaṅgīti (đủ Bốn pháp của Chương Bốn Pháp), đồng thời bỏ lặp cụm 'trong nhà' ở vế kết. |
| `iti106:2.3` | *Sapubbācariyakāni, bhikkhave, tāni kulāni yesaṁ puttānaṁ mātāpitaro ajjhāgāre pūjitā honti.* | những gia đình ấy có vị Đạo sư đầu tiên. | Này các Tỷ-kheo, những gia đình nào mà con cái tôn kính cha mẹ ở trong nhà, những gia đình ấy có bậc thầy đầu tiên. | Dịch chuẩn xác 'pubbācariya' (NCPED: the first teacher = 'bậc thầy đầu tiên') đồng bộ tại 2.3, 3.3 và 4.2, phân biệt rạch ròi 'ācariya' (thầy dạy) với 'satthar' (đạo sư). |
| `iti106:3.2` | *‘Pubbadevatā’ti, bhikkhave, mātāpitūnaṁ etaṁ adhivacanaṁ.* | (Bản cũ lược bỏ toàn bộ đoạn ‘Pubbadevatā’ti) | Này các Tỷ-kheo, ‘chư Thiên thuở ban đầu’ là danh xưng chỉ cha mẹ. | Khôi phục đoạn giải thích danh xưng thứ hai 'Pubbadevatā' (chư Thiên thuở ban đầu) trong nguyên bản Mahāsaṅgīti bị bản cũ bỏ sót. |
| `iti106:4.4` | *pajāya anukampakā.* | (Bản cũ lược bỏ câu 'pajāya anukampakā') | Là bậc thương xót đến đàn con. | Khôi phục câu kệ 'pajāya anukampakā' bị bản cũ lược bỏ, giữ đúng chức năng tính từ vị ngữ song song với 4.3 và sát nghĩa 'pajā' ('đàn con'). |
| `iti106:6.4` | *pecca sagge pamodatī”ti.* | Dời sau hưởng Thiên lạc. | Qua đời, người ấy vui cõi trời.” | Sửa lỗi đánh máy số hóa 'Dời sau', dịch sát 'pecca' ('Qua đời') và minh thị rõ chủ ngữ số ít 'người ấy' của động từ 'pamodati' sau bước chuyển từ chủ ngữ số nhiều 'các bậc hiền' (paṇḍitā ... pasaṁsanti) ở 6.2–6.3. |

### Iti 107 — Kinh Giúp Ích Nhiều (*Bahukārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti107:2.1` | *“Bahukārā, bhikkhave, brāhmaṇagahapatikā tumhākaṁ ye vo paccupaṭṭhitā cīvarapiṇḍapātasenāsan...* | các Bà-la-môn gia chủ... dược phẩm trị bệnh | “Này các Tỷ-kheo, các Bà-la-môn và gia chủ giúp ích rất nhiều cho các ông, vì họ cung cấp cho các ông y áo, đồ ăn khất thự... | Thể hiện đúng ghép đẳng lập brāhmaṇagahapatikā, dịch đủ thành tố parikkhāra (vật dụng) và chuẩn hóa xưng hô của Thế Tôn với Tỷ-kheo thành “các ông” (thay “các thầy”) đồng bộ toàn bộ Itivuttaka. |
| `iti107:2.3` | *Evamidaṁ, bhikkhave, aññamaññaṁ nissāya brahmacariyaṁ vussati oghassa nittharaṇatthāya sammā...* | đoạn tận khổ đau | Như vậy, này các Tỷ-kheo, đời sống Phạm hạnh này được sống trong sự nương tựa lẫn nhau, nhằm vượt qua dòng bộc lưu và hoàn... | Bổ sung sắc thái của phó từ sammā trong 'sammā dukkhassa antakiriyāya' mà bản cũ lược bỏ. |
| `iti107:3.4` | *yogakkhemaṁ anuttaraṁ.* | Ách an ổn, vô thượng, | Cảnh an ổn khỏi ách vô thượng. | Khắc phục lỗi đảo nghĩa “Ách an ổn” của bản cũ và diễn dịch đầy đủ thành tố yoga (“khỏi ách”) của yogakkhema, đồng bộ với iti109:12.2. |
| `iti107:5.4` | *ariyapaññāya jhāyino.* | Thánh tuệ, thiền định này. | Bằng Thánh tuệ mà thiền quán. | Phản ánh chính xác công cụ cách ariyapaññāya bổ nghĩa cho jhāyino (theo It-a II 152), không chèn thêm chữ ngoài nguyên bản. |

### Iti 108 — Kinh Giả Dối (*Kuhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti108:2.1` | *“Ye keci, bhikkhave, bhikkhū kuhā thaddhā lapā siṅgī unnaḷā asamāhitā, na me te, bhikkhave, ...* | lừa đảo ngoan cố, lắm mồm, lắm miệng, buông thả hỗn hào vô lễ không định tỉnh | “Này các Tỷ-kheo, bất cứ Tỷ-kheo nào giả dối, cứng đầu, nịnh hót, phô trương, ngạo mạn và không định tĩnh, này các Tỷ-kheo... | Dịch sát 6 tính từ Pāli (kuhā, thaddhā, lapā, siṅgī, unnaḷā, asamāhitā), đặc biệt lapā là nói lời nịnh hót (tà mạng) và siṅgī là phô trương làm bộ. |
| `iti108:3.4` | *sammāsambuddhadesite.* | Ðược bậc Chánh giác giảng. | Do bậc Chánh Đẳng Giác thuyết giảng. | Chuẩn hóa thuật ngữ khóa sammāsambuddha = Chánh Đẳng Giác và ký tự Đ (U+0110) theo Hiến pháp v1.1.0-LOCKED. |

### Iti 109 — Kinh Dòng Sông (*Nadīsotasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti109:2.3` | *‘kiñcāpi kho tvaṁ, ambho purisa, nadiyā sotena ovuyhasi piyarūpasātarūpena, atthi cettha heṭ...* | đầy cá sấu và quỷ Dạ-xoa | ‘Này người kia, tuy ông đang bị dòng nước sông đáng yêu, dễ chịu cuốn trôi, nhưng ở phía dưới kia có một cái hồ đầy sóng d... | Nguyên bản Pāli là sarakkhaso (rakkhasa = quỷ La-sát), không phải yakkha (Dạ-xoa). |
| `iti109:6.1` | *‘Ūmibhayan’ti kho, bhikkhave, kodhupāyāsassetaṁ adhivacanaṁ.* | Sóng... là đồng nghĩa với phẫn nộ, ưu não. | ‘Mối nguy của sóng dữ’, này các Tỷ-kheo, là tên gọi chỉ cho phẫn nộ và ưu não. | Dịch đầy đủ thành tố bhaya trong hợp từ ūmibhayaṁ (mối nguy của sóng dữ). |
| `iti109:7.1` | *‘Āvaṭṭan’ti kho, bhikkhave, pañcannetaṁ kāmaguṇānaṁ adhivacanaṁ.* | năm dục tăng trưởng | ‘Nước xoáy’, này các Tỷ-kheo, là tên gọi chỉ cho năm món dục lạc. | Sửa 'năm dục tăng trưởng' (nhầm tự dạng với dục trưởng dưỡng) sang 'năm món dục lạc' sát nghĩa pañcannaṁ kāmaguṇānaṁ. |
| `iti109:8.1` | *‘Gaharakkhaso’ti kho, bhikkhave, mātugāmassetaṁ adhivacanaṁ.* | Cá sấu, với quỷ Dạ-xoa... là đồng nghĩa với đàn bà | ‘Cá sấu và quỷ La-sát’, này các Tỷ-kheo, là tên gọi chỉ cho nữ nhân. | Sửa rakkhasa thành quỷ La-sát và dùng từ trang nghiêm 'nữ nhân' cho mātugāma. |
| `iti109:10.1` | *‘Hatthehi ca pādehi ca vāyāmo’ti kho, bhikkhave, vīriyārambhassetaṁ adhivacanaṁ.* | là đồng nghĩa với tinh cần tinh tấn. | ‘Ra sức bằng cả tay lẫn chân’, này các Tỷ-kheo, là tên gọi chỉ cho sự phát khởi tinh tấn. | Dịch sát và gọn hợp từ vīriyārambha (vīriya + ārambha), tránh lặp yếu tố vīriya hai lần. |
| `iti109:12.4` | *Vimuttiyā phassaye tattha tattha;* | Cảm xúc được giải thoát, | Trong từng trường hợp sẽ chứng chạm giải thoát; | Tránh từ cấm “cảm xúc” cho động từ phassaye, giữ đúng sắc thái cách nguyện cầu (optative) nối tiếp jaheyya ở 12.1 và diễn dịch sát cụm tattha tattha theo ngữ cảnh tu chứng. |

### Iti 110 — Kinh Khi Đi (*Carasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti110:2.2` | *Tañce, bhikkhave, bhikkhu adhivāseti nappajahati na vinodeti na byantīkaroti na anabhāvaṁ ga...* | không đi đến, không hiện hữu | và nếu vị Tỷ-kheo ấy chấp nhận, không từ bỏ, không trừ khử, không chấm dứt, không làm cho đi đến chỗ không còn hiện hữu, | Sửa lỗi ngắt phẩy sai cú pháp trong bản cũ: 'na anabhāvaṁ gameti' là một cụm động từ sai khiến duy nhất (làm cho đi đến chỗ không còn hiện hữu). |
| `iti110:2.3` | *Carampi, bhikkhave, bhikkhu evaṁbhūto anātāpī anottāpī satataṁ samitaṁ kusīto hīnavīriyoti v...* | không có nhiệt tình, không có sợ hãi | thì này các Tỷ-kheo, vị Tỷ-kheo ở trong trạng thái như vậy dù đang đi vẫn bị gọi là ‘người không nhiệt tâm, không biết ghê... | anottāpī chỉ sự thiếu quý (không biết ghê sợ tội lỗi), không chỉ là sợ hãi thông thường; đồng thời khôi phục trọn vẹn 4 oai nghi (đi, đứng, ngồi, nằm thức) theo đúng 24 phân đoạn Pāli mà bản cũ lược bớt và sót mục 'đứng' ở phần khẳng định. |
| `iti110:6.3` | *Carampi, bhikkhave, bhikkhu evaṁbhūto ātāpī ottāpī satataṁ samitaṁ āraddhavīriyo pahitattoti...* | (Lược bỏ nhiều đoạn lặp; sót oai nghi đứng) | thì này các Tỷ-kheo, vị Tỷ-kheo ở trong trạng thái như vậy ngay cả khi đang đi vẫn được gọi là ‘người nhiệt tâm, biết ghê ... | Khôi phục trọn vẹn 4 oai nghi (đi, đứng, ngồi, nằm thức) ở cả 8 đoạn đối xứng (iti110:6.3–9.3 & iti111:4.2–7.2), bảo toàn tiểu từ nhượng bộ -pi (“ngay cả khi đang... vẫn được gọi là”) và sửa cụm lặp chữ “tinh cần tinh tấn” thành “chuyên cần tinh tấn”. |
| `iti110:11.4` | *phuṭṭhuṁ sambodhimuttamaṁ.* | Không thể chứng giác ngộ, / Tối thượng, không có gì. ... Có thể chứng giác ngộ, / Tối thượng, vô thượng này. | Chứng chạm Bồ-đề tối thượng. | Thống nhất 100% hai câu đối ngẫu trực tiếp phuṭṭhuṁ sambodhimuttamaṁ ở 11.4 và 12.6, chuẩn hóa viết hoa đầu dòng kệ và dùng thuật ngữ có gạch nối “Bồ-đề” theo Hiến pháp v1.1.0-LOCKED. |
| `iti110:12.3` | *Vitakkaṁ samayitvāna,* | Tập trung được tâm tư, | Sau khi làm lắng dịu tầm tư, | samayitvāna (từ căn √sam) nghĩa là làm lắng dịu/an tịnh tầm tư, không phải tập trung. |

### Iti 111 — Kinh Cụ Túc Giới Hạnh (*Sampannasīlasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti111:2.1` | *“Sampannasīlā, bhikkhave, viharatha sampannapātimokkhā; pātimokkhasaṁvarasaṁvutā viharatha ā...* | giới bổn Pàtimokkha... oai nghi chánh hạnh | “Này các Tỷ-kheo, hãy sống cụ túc giới hạnh, cụ túc giới bổn Pātimokkha; hãy sống chế ngự với sự phòng hộ của giới bổn Pāt... | Sửa lỗi dấu phụ Pāli 'Pàtimokkha' thành 'Pātimokkha' và dịch rõ cặp ācāragocara (oai nghi và hành xứ). |
| `iti111:4.1` | *Carato cepi, bhikkhave, bhikkhuno abhijjhā, byāpādo vigato hoti, thinamiddhaṁ vigataṁ hoti, ...* | tham dục sân hận được trừ bỏ... (lược bỏ các đoạn lặp) | Này các Tỷ-kheo, nếu một Tỷ-kheo khi đang đi mà tham dục và sân hận đã không còn, hôn trầm thụy miên đã không còn, trạo cử... | Khôi phục trọn vẹn 4 oai nghi (4.1–7.1), sửa lỗi ngữ thái chủ động ở bản T1 và phân biệt chuẩn xác vigato/vigataṁ hoti (“đã không còn”) với pahīnā hoti (“đã được đoạn trừ”). |
| `iti111:9.4` | *khandhānaṁ udayabbayaṁ.* | Khéo quán sát sanh diệt, / Của tất cả pháp uẩn, | Thấy sự sinh diệt của các uẩn. | Thống nhất chính tả toàn dân 'sinh' (cấm 'sanh') và giữ nhịp 1-1 hai câu kệ Pāli 9.3–9.4. |

### Iti 112 — Kinh Thế Gian (*Lokasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `iti112:3.1` | *Yaṁ, bhikkhave, sadevakassa lokassa samārakassa sabrahmakassa sassamaṇabrāhmaṇiyā pajāya sad...* | Mạ giới... được thọ tưởng | Này các Tỷ-kheo, trong thế gian gồm cả chư Thiên, Ma giới và Phạm thiên giới, cùng với quần chúng gồm các Sa-môn, Bà-la-mô... | Sửa lỗi đánh máy 'Mạ giới' thành 'Ma giới' và dịch chính xác mutaṁ là 'được cảm nghiệm' (cảm nhận qua tỷ, thiệt, thân) thay vì 'thọ tưởng'. |
| `iti112:6.1` | *Sadevake, bhikkhave, loke samārake sabrahmake sassamaṇabrāhmaṇiyā pajāya sadevamanussāya tat...* | toàn tri, toàn kiến, đại tự tại | Này các Tỷ-kheo, trong thế gian gồm cả chư Thiên, Ma giới và Phạm thiên giới, cùng với quần chúng gồm các Sa-môn, Bà-la-mô... | Nguyên bản chỉ có aññadatthudaso vasavattī (không có sabbaññū), không tự thêm 'toàn tri' để tuân thủ ranh giới thuật ngữ. |
| `iti112:7.4` | *sabbaloke anūpayo.* | Không giống mọi thế giới. | Không còn chấp trước trong mọi thế gian. | anūpayo nghĩa là không chấp trước/không dính mắc (an + upāya), bản cũ nhầm với anupama (không gì sánh bằng/không giống). |
| `iti112:8.2` | *sabbaganthappamocano;* | Giải thoát mọi trói buộc, | Giải thoát khỏi mọi hệ phược buộc ràng; | Bổ sung giới từ “khỏi” cho chính xác ngữ pháp tiếng Việt đối với sabbaganthappamocano, làm rõ nghĩa tháo gỡ mọi hệ phược (gantha). |
| `iti112:9.4` | *vimutto upadhisaṅkhaye.* | Giải thoát diệt sanh y, | Giải thoát trong sự đoạn diệt mọi sinh y. | Chuẩn hóa chính tả toàn dân “sinh y” (cấm “sanh”) và bỏ chữ “chấp thủ” dư thừa ở bản T1 để giữ rạch ròi ranh giới thuật ngữ giữa upadhi và upādāna. |
| `iti112:11.4` | *mahantaṁ vītasāradaṁ.* | Vĩ đại không sanh hữu, | Bậc vĩ đại, không còn sợ hãi. | vītasāradaṁ nghĩa là không còn sợ hãi/rụt rè (dùng đúng [TM]), bản cũ dịch nhầm thành 'không sanh hữu'. |
| `iti112:12.1` | *Danto damayataṁ seṭṭho,* | Trong người được điều phục... Những người được an tịnh... Những người được giải thoát... Những người được vượt qua. | ‘Đã tự điều phục, tối thượng trong các bậc điều phục người, | Sửa dứt điểm lỗi thể bị động của bản cũ đối với chuỗi bốn phân từ sai khiến chủ động damayataṁ / samayataṁ / mocayataṁ / tārayataṁ (iti112:12.1–12.4), bảo toàn đầy đủ sở hữu cách so sánh cực cấp số nhiều, viết hoa “Thánh nhân” và tạo nhịp kệ trang nghiêm cân đối. |
| `iti112:13.1` | *Iti hetaṁ namassanti,* | Như vậy họ lễ Ngài | Như vậy, họ đảnh lễ Ngài, | Giữ trung thành với nguyên bản 'Iti hetaṁ namassanti' (hồi chỉ cả chư Thiên và loài người ở kệ 11), tránh sao chép máy móc mục TM từ bài khác chỉ ghi 'chư Thiên'. |
| `iti112:15.0` | *Tassuddānaṁ* | (Lược bỏ hoàn toàn kệ tóm lược Chương Bốn Pháp và Tổng kết toàn bộ 112 bài kinh Itivuttaka) | Kệ tóm lược chương này: | Khôi phục đầy đủ 12 phân đoạn kết bộ (iti112:14.2–17.5) với số học chuẩn xác (27 + 22 + 50 + 13 = 112 bài), tinh gọn “trường tồn” (ciraṭṭhitiyā) và bỏ ngoặc đơn tiếng nước ngoài ở câu kết chánh văn. |
