# BÁO CÁO KIỂM ĐỊNH & ĐỐI CHIẾU GIAI ĐOẠN 1 — PHIÊN 1A (KINH TIỂU TỤNG & KINH PHÁP CÚ)

- **Dự án:** Dịch Chuẩn Lời Phật Thuyết từ Nguyên bản Pāli (*Mahāsaṅgīti Tipiṭaka Buddhavasse 2500 — Bilara*) sang Tiếng Việt
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Phạm vi Phiên 1A:** Trọn bộ **Kinh Tiểu Tụng (`Kp` — 9 bài kinh, 368 đoạn)** + Trọn bộ **Kinh Pháp Cú (`Dhp` — 26 phẩm, 423 bài kệ, 2.234 đoạn)**.
- **Tổng quy mô đã kiểm định & xuất bản:** **2,602 mã đoạn nguyên tử Bilara** trên **35 tệp kinh/phẩm** (**12 lô nguyên tử** × **3 Tác tử T1–R1 mù–T2 = 36 Subagent**, `0%` nén ngữ cảnh, `0` lỗi cứng Gate 2).

---

## 1. Bảng Tổng Hợp Kiểm Toán 7 Chốt Chặn & Kỷ Luật Không Nén Ngữ Cảnh (`Zero-Compaction`)

| Lô (`batch_id`) | Phạm vi | Số đoạn | T1 (0% Compact) | Gate 1 | R1 Mù (0% Compact) | T2 Phân xử (0% Compact) | Gate 2 | SHA-256 (12 ký tự) |
|---|---|---:|:---:|:---:|:---:|:---:|:---:|---|
| `kp_b01` | Kinh Tiểu Tụng 1–6: Tam Quy, Mười Học Giới, 32 Thể Trược, Đồng Tử Vấn Đạo, Điềm Lành, Châu Báu | 200 | PASS | PASS | PASS | PASS | PASS | `3eb3f989f479` |
| `kp_b02` | Kinh Tiểu Tụng 7–9: Ngoài Bức Tường, Kho Tàng, Lòng Từ | 168 | PASS | PASS | PASS | PASS | PASS | `6d01b9ddae8f` |
| `dhp_b01` | Pháp Cú Phẩm 1–3: Song Yếu, Không Phóng Dật, Tâm | 228 | PASS | PASS | PASS | PASS | PASS | `92dad2304836` |
| `dhp_b02` | Pháp Cú Phẩm 4–6: Hoa, Kẻ Ngu, Bậc Hiền Trí | 242 | PASS | PASS | PASS | PASS | PASS | `95670572cd58` |
| `dhp_b03` | Pháp Cú Phẩm 7–9: A-la-hán, Ngàn, Ác | 216 | PASS | PASS | PASS | PASS | PASS | `d83a8e7ba763` |
| `dhp_b04` | Pháp Cú Phẩm 10–12: Hình Phạt, Già, Tự Ngã | 202 | PASS | PASS | PASS | PASS | PASS | `c697d8a7c3bb` |
| `dhp_b05` | Pháp Cú Phẩm 13–15: Thế Gian, Đức Phật, An Lạc | 214 | PASS | PASS | PASS | PASS | PASS | `fa7fe9bbc1fc` |
| `dhp_b06` | Pháp Cú Phẩm 16–18: Hỷ Ái, Phẫn Nộ, Cấu Uế | 235 | PASS | PASS | PASS | PASS | PASS | `355f644f7700` |
| `dhp_b07` | Pháp Cú Phẩm 19–21: Pháp Trú, Đạo, Tạp Lục | 251 | PASS | PASS | PASS | PASS | PASS | `ed728945e8c5` |
| `dhp_b08` | Pháp Cú Phẩm 22–24: Địa Ngục, Voi, Khát Ái | 263 | PASS | PASS | PASS | PASS | PASS | `5e968533d35b` |
| `dhp_b09` | Pháp Cú Phẩm 25: Phẩm Tỷ-kheo | 113 | PASS | PASS | PASS | PASS | PASS | `2f1a6185f252` |
| `dhp_b10` | Pháp Cú Phẩm 26: Phẩm Bà-la-môn & Kệ Tóm Tắt Toàn Bộ | 270 | PASS | PASS | PASS | PASS | PASS | `1a6357988769` |

- **Tổng hợp Hội đồng 3 Tác tử (12 lô):** Giám định mù `R1` nêu **`301`** phát hiện cần rà soát; Phân xử viên `T2` chấp thuận / hiệu đính **`293`** điểm căn cứ ngữ căn Pāli & từ điển NCPED.

---

## 2. Điểm Hiệu Đính Ngữ Văn Học Tiêu Biểu (So Với Bản Cố HT. Thích Minh Châu)

### Kp 1 — Tam Quy (*Saraṇattaya*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `kp1:1.1` | *Namo tassa Bhagavato Arahato Sammāsambuddhassa.* | (Lược bỏ hoàn toàn câu kính lễ mở đầu) | Kính lễ Thế Tôn, bậc A-la-hán, bậc Chánh Đẳng Giác. | Khôi phục nguyên văn câu kính lễ Namo tassa Bhagavato Arahato Sammāsambuddhassa theo bản Pāli Mahāsaṅgīti và khóa chuẩn thuật ngữ Thế Tôn, bậc A-la-hán, bậc Chánh Đẳng Giác. |
| `kp1:2.1` | *Buddhaṁ saraṇaṁ gacchāmi,* | Ðệ tử quy y Phật, | Con xin quy y Phật, | Sửa lỗi ký tự mã hóa ETH (Ð U+00D0) thành Đ chuẩn và dịch sát ngôi thứ nhất số ít gacchāmi, bỏ chữ thêm 'Đệ tử' không có trong Pāli. |

### Kp 2 — Mười Học Giới (*Dasasikkhāpada*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `kp2:1.1` | *Pāṇātipātā veramaṇisikkhāpadaṁ samādiyāmi.* | Ðệ tử thực hành giới tránh sát sanh. | Con xin thọ trì học giới tránh xa sát sinh. | Chuẩn hóa chính tả toàn dân 'sát sinh' (thay phương ngữ 'sát sanh'), sửa lỗi ký tự Ð và dịch sát sikkhāpadaṁ samādiyāmi là 'thọ trì học giới'. |
| `kp2:3.1` | *Abrahmacariyā veramaṇisikkhāpadaṁ samādiyāmi.* | Ðệ tử thực hành giới tránh tà hạnh trong các dục. | Con xin thọ trì học giới tránh xa hành vi phi Phạm hạnh. | Hiệu đính lỗi dịch sai căn Pāli: nguyên bản là Abrahmacariyā (phi Phạm hạnh, giới bất dâm của Mười Học Giới), không phải kāmesu micchācārā (tà hạnh trong các dục của Ngũ giới tại gia). |
| `kp2:4.1` | *Musāvādā veramaṇisikkhāpadaṁ samādiyāmi.* | Ðệ tử thực hành giới tránh nói láo. | Con xin thọ trì học giới tránh xa nói dối. | Dùng 'nói dối' trang nghiêm, chuẩn mực toàn dân thay cho khẩu ngữ 'nói láo'. |
| `kp2:7.1` | *Naccagītavāditavisūkadassanā veramaṇisikkhāpadaṁ samādiyāmi.* | Ðệ tử thực hành giới tránh múa, hát, nhạc, kịch. | Con xin thọ trì học giới tránh xa múa, hát, tấu nhạc và xem các trò trình diễn. | Khôi phục đầy đủ nghĩa visūkadassana (xem các trò trình diễn) bị lược bớt trong bản cũ. |
| `kp2:9.1` | *Uccāsayanamahāsayanā veramaṇisikkhāpadaṁ samādiyāmi.* | Ðệ tử thực hành giới tránh dùng giường cao và rộng. | Con xin thọ trì học giới tránh xa giường nằm cao và sang trọng. | Dịch chuẩn mahāsayana theo nghĩa Luật tạng (giường lớn, sang trọng xa hoa) thay vì chỉ là 'rộng'. |

### Kp 3 — Ba Mươi Hai Thể Trược (*Dvattiṁsākāra*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `kp3:0.2` | *Dvattiṁsākāra* | 3. Ba Mươi Hai Phần | Ba Mươi Hai Phần Thân Thể | Bám sát từ nguyên dvattiṁsākāra (32 thành phần/hình tướng), tránh thêm sắc thái 'thể trược' ngoài chánh văn gốc, đồng thời làm rõ đối tượng thân thể (kāya). |
| `kp3:1.1` | *Atthi imasmiṁ kāye—Kesā lomā nakhā dantā taco, maṁsaṁ nhāru aṭṭhi aṭṭhimiñjaṁ vakkaṁ, hadaya...* | Trong thân này có: tóc, lông, móng, răng, da, thịt, gân, xương, tủy, thận, tim, gan, hoành cách mô, lá lách, phổi, ruột, màng ruột, bụng, phân, mật, đàm, mủ, máu, mồ hôi, mỡ, nước mắt, mỡ da, nước miếng, nước mủ, chất nhờn ở khớp, nước tiểu và não trong đầu. | Trong thân này có: tóc, lông, móng, răng, da, thịt, gân, xương, tủy xương, thận, tim, gan, hoành cách mô, lá lách, phổi, r... | Sửa 3 sai lệch lớn trong 32 thể trược: (1) udariyaṁ là 'thức ăn chưa tiêu' chứ không phải 'bụng'; (2) siṅghāṇikā là 'nước mũi', bản cũ lỗi đánh máy thành 'nước mủ' trùng với pubbo; (3) khôi phục đúng vị trí #20 của matthaluṅgaṁ (não) ngay sau karīsaṁ (phân) theo nguyên bản Mahāsaṅgīti (20 địa đại + 12 thủy đại). |

### Kp 4 — Đồng Tử Vấn Đạo (*Kumārapañhā*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `kp4:0.2` | *Kumārapañhā* | 4. Nam Tử Hỏi Ðạo | Câu Hỏi Cho Đồng Tử | Hiệu đính chính xác hướng hỏi-đáp của Kumārapañhā (những câu hỏi dành cho đồng tử Sopāka), không thêm chữ 'đạo' và sửa lỗi ký tự ETH 'Ð'. |
| `kp4:10.2` | *Dasahaṅgehi samannāgato “arahā”ti vuccatīti.* | Vị nào có đủ mười đức tánh được gọi là vị A-la-hán. | Vị thành tựu mười chi phần được gọi là bậc A-la-hán. | Dịch sát dasahaṅgehi (mười chi phần của bậc Vô học, aṅga = chi phần) thay vì 'đức tánh' (vừa chệch nghĩa vừa dùng chính tả địa phương). |

### Kp 5 — Kinh Điềm Lành (*Maṅgalasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `kp5:1.1` | *Evaṁ me sutaṁ—* | Như vầy tôi nghe: | Tôi đã nghe như vầy: | Áp dụng công thức khóa cứng Evaṁ me sutaṁ theo Hiến pháp v1.1.0-LOCKED. |
| `kp5:1.2` | *ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati jetavane anāthapiṇḍikassa ārāme.* | Một thời Thế Tôn trú tại Sàvatthi, ở Jetavana, khu vườn ông Anàthapindika. | Một thời, Thế Tôn trú tại Xá-vệ, ở Kỳ Viên, khu vườn của ông Anāthapiṇḍika. | Áp dụng quy tắc Danh từ riêng 'Đúng và Quen thuộc' (Sāvatthī -> Xá-vệ, Jetavana -> Kỳ Viên) và khôi phục dấu phụ Pāli chuẩn quốc tế cho nhân danh Anāthapiṇḍika. |
| `kp5:1.3` | *Atha kho aññatarā devatā abhikkantāya rattiyā abhikkantavaṇṇā kevalakappaṁ jetavanaṁ obhāset...* | Rồi một Thiên tử, khi đêm đã gần mãn, với dung sắc thù thắng chói sáng toàn vùng Jetavana, đi đến Thế Tôn, sau khi đến đảnh lễ Thế Tôn rồi đứng một bên. | Bấy giờ, một vị Thiên, khi đêm đã về khuya, với dung sắc thù thắng chiếu sáng khắp cả Kỳ Viên, đi đến chỗ Thế Tôn; sau khi... | Phân biệt chuẩn devatā (vị Thiên, số ít) với devaputta (Thiên tử), tránh mâu thuẫn số ít/nhiều ('một vị chư Thiên') và chuẩn hóa địa danh Kỳ Viên. |
| `kp5:5.2` | *vinayo ca susikkhito;* | Khéo huấn luyện học tập, | Giới luật khéo học tập; | Khôi phục danh từ vinayo (giới luật/kỷ luật) trong cụm vinayo ca susikkhito bị lược sót ở bản cũ. |
| `kp5:7.1` | *Dānañca dhammacariyā ca,* | Bố thí, hành, đúng pháp, | Bố thí và hành pháp, | Sửa lỗi ngắt dấu phẩy sai cú pháp trong bản số hóa cũ và diễn đạt gọn rõ dānañca dhammacariyā ca. |
| `kp5:9.3` | *Kālena dhammassavanaṁ,* | Ðúng thời, nghe Chánh Pháp, | Đúng thời lắng nghe Pháp, | Bám sát Pāli dhammassavanaṁ (không có tiền tố sad- 'Chánh'), sửa lỗi ký tự ETH 'Ð' và tạo cặp đối xứng chuẩn 5 chữ với kp5:10.3 ('Đúng thời đàm luận Pháp,'). |
| `kp5:10.1` | *Khantī ca sovacassatā,* | Nhẫn nhục, lời hòa nhã, | Nhẫn nhục, dễ khuyên bảo, | Hiệu đính nghĩa từ căn sovacassatā (su-vaca-tā = dễ dạy bảo, dễ khuyên bảo), thay vì 'lời hòa nhã'. |
| `kp5:11.3` | *Nibbānasacchikiriyā ca,* | Giác ngộ quả: "Niết Bàn" | Tự chứng ngộ Niết-bàn, | Chuẩn hóa gạch nối 'Niết-bàn', bỏ dấu hai chấm và ngoặc kép thừa, đồng thời dịch sát sacchikiriyā (trực tiếp chứng ngộ). |

### Kp 6 — Kinh Châu Báu (*Ratanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `kp6:2.2` | *Mettaṁ karotha mānusiyā pajāya;* | Khởi lên lòng từ mẫn, Ðối với thảy mọi loài, | Hãy khởi tâm từ đối với loài người; | Khôi phục định ngữ mānusiyā (loài người/nhân loại) trong cụm mānusiyā pajāya bị khái quát hóa sai thành 'mọi loài' ở bản cũ. |
| `kp6:3.3` | *Na no samaṁ atthi tathāgatena,* | Không gì sánh bằng được, Với Như Lai Thiện Thệ, | Không có gì sánh bằng đức Như Lai, | Bỏ từ thêm 'Thiện Thệ' không có trong Pāli tathāgatena và dùng đúng biến thể khóa cứng 'đức Như Lai' theo Hiến pháp v1.1.0-LOCKED. |
| `kp6:5.1` | *Yaṁ buddhaseṭṭho parivaṇṇayī suciṁ,* | Phật, Thế Tôn thù thắng, Nói lên lời tán thán, Pháp thù diệu trong sạch, Liên tục không gián đoạn, | Phật tối thắng tán thán định thanh tịnh, | Khôi phục đúng đối tượng ngữ pháp 'suciṁ samādhiṁ' (định thanh tịnh, tức định vô gián đưa đến Thánh quả tức thời), bỏ các từ thêm 'Thế Tôn' và 'Pháp' không có trong Pāli. |
| `kp6:7.2` | *Nikkāmino gotamasāsanamhi;* | Lời dạy Gô-ta-ma! | Ly dục trong giáo pháp Gotama; | Giữ nguyên chính tả Pāli chuẩn quốc tế Gotama theo Hiến pháp thay cho phiên âm 'Gô-ta-ma', đồng thời bảo toàn đúng vị trí từ nikkāmino (ly dục) trong dòng. |
| `kp6:9.2` | *Gambhīrapaññena sudesitāni;* | Những vị khéo thuyết giảng, Với trí tuệ thâm sâu. | Do bậc Tuệ sâu khéo thuyết giảng ra; | Sửa lỗi ngữ pháp Pāli: gambhīrapaññena (công cụ cách số ít = do bậc Tuệ sâu [Đức Phật]) bổ nghĩa cho sudesitāni (các Thánh đế được khéo thuyết giảng), không phải chỉ các vị đệ tử đi thuyết giảng. |
| `kp6:12.4` | *Abhabbatā diṭṭhapadassa vuttā;* | Việc ấy được nói rằng, Không thể thấy ác đạo. | Được thuyết bất khả nơi bậc thấy Đạo; | Hiệu đính lỗi dịch sai nghiêm trọng 'diṭṭhapadassa' ('của bậc đã thấy Đạo/chân lý', không phải 'thấy ác đạo') và giữ thể bị động chuẩn của quá khứ phân từ 'vuttā'. |
| `kp6:17.3` | *Tathāgataṁ devamanussapūjitaṁ,* | Ðã như thực đến đây, Ðược loài Trời, loài Người,; | Như thật, được trời và người tôn kính, | Bảo toàn cấu trúc đồng cách Pāli giữa 'tathāgataṁ' (như thật) và 'Dhammaṁ' ở 17.4 theo Chú giải Paramatthajotikā I, đồng thời sửa lỗi dấu câu thừa ',;' và ký tự ETH 'Ð' trong bản cũ. |
| `kp6:18.3` | *Tathāgataṁ devamanussapūjitaṁ,* | (Lược sót hoàn toàn dòng Pāli này trong kệ kính lễ Tăng) | Như thật, được trời và người tôn kính, | Khôi phục trọn vẹn dòng Pāli Tathāgataṁ devamanussapūjitaṁ bị lược sót trong bản cũ, dịch đúng ngữ pháp đồng cách bổ nghĩa cho 'Saṅghaṁ' ở 18.4. |

### Kp 7 — Kinh Ngoài Bức Tường (*Tirokuṭṭasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `kp7:1.1` | *Tirokuṭṭesu tiṭṭhanti,* | Ở bên ngoài bức tường, Bọn họ đứng chờ đợi, | Đứng ngoài những bức tường, | Khóa chặt 1-1 theo phân đoạn Bilara Pāli (tirokuṭṭesu tiṭṭhanti), bỏ cách gọi 'Bọn họ' nặng sắc thái khinh miệt để giữ giọng văn bi mẫn, trang nghiêm. |
| `kp7:1.4` | *āgantvāna sakaṁ gharaṁ.* | Trở về mái nhà xưa, | Trở về mái nhà mình. | Trả lại đúng nghĩa sở hữu phản thân của 'sakaṁ gharaṁ' (mái nhà của chính mình), làm nổi bật nỗi bi thương khi người quá vãng về chính nhà mình mà không ai tưởng nhớ. |
| `kp7:2.2` | *khajjabhojje upaṭṭhite;* | Đủ mọi thức uống ăn, | Món cứng, mềm bày sẵn, | Dịch sát hợp từ Pāli 'khajjabhojje' (đồ ăn cứng và đồ ăn mềm) và phân biệt rạch ròi với 'annapānamhi' (cơm nước) ở dòng 2.1. |
| `kp7:4.1` | *Idaṁ vo ñātīnaṁ hotu,* | Món này cho bà con, | “Món này dành thân quyến, | Giữ trọn sắc thái chúc nguyện hồi hướng của động từ 'hotu' với sở chỉ cách 'ñātīnaṁ' và đồng nhất danh xưng trang nghiêm 'thân quyến' xuyên suốt bài kinh. |
| `kp7:5.2` | *sakkaccaṁ anumodare;* | Sẽ mong muốn chúc lành, | Đều cung kính tùy hỷ: | Dịch chính xác từ nguyên 'sakkaccaṁ anumodare' (cung kính tùy hỷ) — yếu tố cốt lõi của phép hồi hướng công đức trong Kinh tạng Pāli. |
| `kp7:6.4` | *gorakkhettha na vijjati.* | Cũng không nuôi súc vật. | Cũng không nghề chăn bò. | Dịch sát nghĩa 'gorakkha' (chăn nuôi bò) thay vì khái quát thành 'súc vật'. |
| `kp7:7.4` | *petā kālagatā tahiṁ.* | Các ngạ quỷ họ hàng, Chỉ sống nhờ bố thí. | Người khuất sống cõi ấy. | Khôi phục phó từ chỉ nơi chốn 'tahiṁ' (cõi ấy) đối xứng chặt chẽ với 'ito' (từ đây) ở 7.3, đồng thời giữ đúng đối tượng 'petā kālagatā' với giọng văn bi mẫn. |
| `kp7:8.2` | *yathā ninnaṁ pavattati;* | Chảy xuống tận vực sâu, | Chảy xuôi về đất trũng; | Dịch đúng nghĩa 'ninnaṁ' (đất thấp, chỗ trũng) đối lập với 'unname' (chỗ cao) và 'vuṭṭhaṁ' (nước mưa rơi) ở dòng 8.1. |
| `kp7:8.3` | *Evamevaṁ ito dinnaṁ,* | Bố thí tại chỗ này, | Cũng vậy, thí từ đây, | Bảo toàn cấu trúc so sánh 'Evamevaṁ' (Cũng vậy) và xuất xứ cách 'ito' (từ đây, chỉ chiều hồi hướng từ cõi này sang cõi kia). |
| `kp7:10.3` | *Petānaṁ dakkhiṇaṁ dajjā,* | Hãy bố thí ngạ quỷ, | Nên thí vì người khuất, | Phản ánh chính xác sở chỉ cách lợi ích 'petānaṁ' (vì người đã khuất) cùng lễ thí 'dakkhiṇaṁ' dâng Tăng đoàn rồi hồi hướng, tránh hiểu nhầm là bố thí trực tiếp cho ngạ quỷ. |
| `kp7:11.1` | *Na hi ruṇṇaṁ vā soko vā,* | Không khóc than, sầu muộn, | Dù khóc lóc, sầu bi, | Chuyển dịch chuẩn xác cấu trúc phủ định nhấn mạnh một chiều 'Na hi ... Na taṁ' sang tiếng Việt tự nhiên, tránh lỗi phủ định kép. |
| `kp7:12.4` | *ṭhānaso upakappati.* | Bây giờ, về sau nữa. | Tức thời liền tiếp trợ. | Dịch sát 'ṭhānaso upakappati' (lập tức, tức thời giúp ích/tiếp trợ) thay vì dịch phóng thành 'Bây giờ, về sau nữa'. |
| `kp7:13.1` | *So ñātidhammo ca ayaṁ nidassito,* | Chánh pháp được giảng bày, Như vậy cho quyến thuộc, | Đạo làm thân quyến nay bày tỏ, | Hiệu đính hợp từ 'ñātidhammo' (bổn phận / đạo làm thân quyến); bản cũ hiểu nhầm thành 'Chánh pháp giảng cho quyến thuộc'. |
| `kp7:13.3` | *Balañca bhikkhūnamanuppadinnaṁ,* | Chư Tăng được cúng dường, Cũng tăng thêm dõng mãnh, | Sức lực đã dâng các Tỷ-kheo, | Dịch sát 'balañca bhikkhūnam anuppadinnaṁ' (sức lực đã được dâng cho các Tỷ-kheo) và chuẩn hóa danh xưng khóa cứng 'Tỷ-kheo'. |

### Kp 8 — Kinh Kho Tàng (*Nidhikaṇḍasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `kp8:1.2` | *gambhīre odakantike;* | Ở tận dưới giếng sâu, | Sâu đến tận mạch nước: | Dịch đúng nghĩa 'gambhīre odakantike' (trong hố sâu tới tận mực nước ngầm / bờ nước), không phải cất kho báu 'dưới giếng'. |
| `kp8:2.2` | *corato pīḷitassa vā;* | Hoặc bị cướp giam cầm, Và đòi tiền chuộc mạng, | Hay giặc cướp bức hại, | Khôi phục đúng trật tự câu 2.2 ('corato pīḷitassa vā' — bị giặc cướp bức hại) và loại bỏ chi tiết diễn giải thêm 'đòi tiền chuộc mạng' không có trong Pāli. |
| `kp8:3.1` | *Tāvassunihito santo,* | Dẫu nó không bao giờ, Được cất kỹ như vậy, | Dẫu khéo giấu đến thế, | Sửa lỗi dịch ngược nghĩa ở bản cũ: 'Tāvassunihito' (= tāva sunihito) nghĩa là 'dẫu được khéo cất giấu đến thế', không phải 'không bao giờ được cất kỹ'. |
| `kp8:6.2` | *saṁyamena damena ca;* | Hoặc thiền định, trí tuệ, | Tự chế và điều phục, | Hiệu đính sát từ nguyên 'saṁyamena damena ca' (sự tự chế/thu thúc và sự điều phục), bản cũ dịch lệch sang 'thiền định, trí tuệ'. |
| `kp8:7.2` | *puggale atithīsu vā;* | Một cá nhân, lữ khách, | Cá nhân hay tân khách, | Dịch đúng phạm vi 'atithīsu' (tân khách / khách đến thăm) và khôi phục liên từ lựa chọn 'vā' (hay) để tránh hiểu nhầm thành đồng vị. |
| `kp8:11.2` | *susaṇṭhānā surūpatā;* | Vẻ đẹp của dáng hình, Vẻ đẹp của toàn thân, | Dáng cân đối, đoan trang, | Khóa chặt phân đoạn 1-1 theo Bilara và thể hiện sắc thái cân đối, hài hòa của 'susaṇṭhānā' bên cạnh dung mạo đoan trang 'surūpatā'. |
| `kp8:12.3` | *Devarajjampi dibbesu,* | Và ngự trên Thiên đường, | Ngôi thiên vương cõi trời, | Dịch sát 'devarajjampi dibbesu' (ngôi thiên vương giữa chư Thiên) và tránh từ 'Thiên đường' lệch sắc thái Phật học Nguyên thủy. |
| `kp8:13.3` | *Yā ca nibbānasampatti,* | Hay tịch diệt tối thắng, | Và thành tựu Niết-bàn, | Giữ thuật ngữ khóa cứng 'Niết-bàn' đúng theo nguyên bản 'nibbānasampatti'. |
| `kp8:15.3` | *Paccekabodhi buddhabhūmi,* | Cả hai cách giác ngộ: Ðộc giác, Chánh Ðẳng giác, | Độc Giác cùng Phật địa, | Khóa 1-1 theo phân đoạn Bilara, dịch sát 'paccekabodhi' (Độc Giác) và 'buddhabhūmi' (Phật địa), đồng thời loại bỏ ký tự lỗi Unicode ETH 'Ð' ở bản cũ. |
| `kp8:16.3` | *Tasmā dhīrā pasaṁsanti,* | Vì thế kẻ tinh cần, Và những người có trí, Đã tạo nện kho tàng. | Nên bậc trí tán dương, | Sửa lỗi dịch sai động từ 'pasaṁsanti' (tán thán, khen ngợi — bản cũ dịch thành 'Đã tạo nện kho tàng' kèm lỗi chính tả và sót câu tiếng Anh cuối bản cũ). |

### Kp 9 — Kinh Lòng Từ (*Mettasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `kp9:2.1` | *Santussako ca subharo ca,* | Sống cảm thấy vừa đủ, Nuôi sống thật dễ dàng, | Sống tri túc và dễ nuôi dưỡng, | Cô đọng gọn gàng trong một dòng kệ thất ngôn tương ứng đúng phân đoạn 'Santussako ca subharo ca,' và tránh lỗi trùng nghĩa 'biết tri túc'. |
| `kp9:2.4` | *Appagabbho kulesvananugiddho.* | Không xông xáo gia đình, Không tham ái, tham vọng. | Khiêm cung, chẳng tham đắm các nhà. | Phân tách chính xác 'appagabbho' (không lỗ mãng / khiêm cung) và định sở cách số nhiều 'kulesu ananugiddho' (không tham đắm các gia đình thí chủ). |
| `kp9:4.2` | *Tasā vā thāvarā vanavasesā;* | Kẻ yếu hay kẻ mạnh, Không bỏ sót một ai, | Yếu hay vững, chẳng sót một loài, | Bám sát cặp ngữ căn 'tasā' (√tras = run sợ, yếu ớt) và 'thāvarā' (√sthā = vững chãi, bất động), chuẩn xác hơn 'mạnh'. |
| `kp9:4.4` | *Majjhimā rassakā aṇukathūlā.* | Trung thấp, loài lớn, nhỏ. | Trung bình, ngắn, nhỏ bé hay thô, | Dịch đầy đủ bốn tính từ 'majjhimā' (trung bình), 'rassakā' (ngắn), 'aṇuka' (nhỏ bé/vi tế), và 'thūlā' (thô lớn). |
| `kp9:5.3` | *Bhūtā va sambhavesī va,* | Các loài hiện đang sống, Các loài sẽ được sanh, | Đã sinh ra hay đang tìm sinh, | Dịch chính xác 'bhūtā va sambhavesī va' (đã sinh thành hay đang tìm chỗ sinh) và thống nhất chính tả toàn dân 'sinh' (bỏ 'sanh'). |
| `kp9:7.2` | *Āyusā ekaputtamanurakkhe;* | Trọn đời lo che chở, Con độc nhất mình sanh. | Đem mạng sống che chở con một; | Trả lại đúng sức nặng nguyên bản của 'āyusā' (bằng chính mạng sống của mình) thay vì chỉ dịch là 'trọn đời'. |
| `kp9:9.1` | *Tiṭṭhaṁ caraṁ nisinno va,* | Khi đứng hay khi ngồi, Khi ngồi hay khi nằm, | Khi đứng, khi đi hay khi ngồi, | Sửa lỗi thiếu sót kinh điển của bản cũ (bỏ sót oai nghi 'caraṁ' = khi đi và lặp hai lần 'khi ngồi'). |
| `kp9:9.4` | *Brahmametaṁ vihāramidhamāhu.* | Được đời đề cập đến, Là nếp sống tối thượng. | Đây gọi là Phạm trú ở đời. | Khôi phục thuật ngữ kinh điển 'Phạm trú' tương ứng chính xác với 'brahmametaṁ vihāram' trong một dòng thất ngôn tự nhiên, trang nghiêm. |
| `kp9:10.2` | *Sīlavā dassanena sampanno;* | Giữ giới, đủ chánh kiến, | Đủ giới hạnh, thành tựu tri kiến, | Dịch chuẩn xác 'sīlavā dassanena sampanno' (đủ giới hạnh, thành tựu tri kiến/cái thấy chân chính từ căn √dis), phân biệt rõ với 'paññā' hay 'bodhi'. |

### Dhp 1–20 — Phẩm 1: Phẩm Song Yếu (*Yamakavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp1:5` | *Tato naṁ dukkhamanveti,* | Khổ não bước theo sau, | Khổ liền theo người ấy, | Dịch đủ đại từ đối cách 'naṁ' ('người ấy') và sắc thái nhân quả nối tiếp 'tato' ('liền'), giữ tròn nhịp ngũ ngôn 5 chữ. |
| `dhp1:6` | *cakkaṁva vahato padaṁ.* | Như xe, chân vật kéo. | Như bánh xe, chân bò. | Pāli 'cakkaṁ' là bánh xe (không phải cỗ xe) và 'vahato' chỉ con bò kéo ách (tránh 'vật kéo' dễ hiểu thành đồ vật vô tri), giữ nhịp 5 chữ và cấu trúc tỉnh lược của nguyên bản. |
| `dhp2:5` | *Tato naṁ sukhamanveti,* | An lạc bước theo sau, | Lạc liền theo người ấy, | Bảo toàn đại từ 'naṁ' ('người ấy') và 'tato' ('liền'), đối xứng tuyệt đối với dhp1:5 trong nhịp 5 chữ. |
| `dhp2:6` | *chāyāva anapāyinī.* | Như bóng, không rời hình. | Như bóng chẳng hề rời. | Dịch sát 'chāyāva anapāyinī' mà không thêm danh từ 'hình' vốn không có trong nguyên bản Pāli, giữ độ hàm súc 5 chữ. |
| `dhp3:2` | *ajini maṁ ahāsi me;* | Nó thắng tôi, cướp tôi | Thắng tôi, cướp của tôi; | Phân biệt chuẩn sở hữu/dữ cách 'me' trong 'ahāsi me' ('cướp của tôi') với đối cách 'maṁ' ở ba động từ trước, tránh hiểu nhầm thành bắt cóc bản thân. |
| `dhp5:0` | *Kāḷayakkhinīvatthu* | Chuyện nữ Kāḷaya (Dạ-xoa) | Tích nữ dạ-xoa Kāḷī | Bản cũ tách nhầm âm tiết 'ya' của 'yakkhinī' gắn vào tên riêng thành 'Kāḷaya' và chèn ngoặc đơn; hợp từ gốc là Kāḷa (Kāḷī) + yakkhinī (nữ dạ-xoa). |
| `dhp5:1` | *Na hi verena verāni,* | Với hận diệt hận thù, | Hận thù bởi hận thù, | Sửa nghĩa động từ: Pāli dùng nội động từ 'sammanti' (lắng dịu, nguôi yên), không dùng ngoại động từ 'diệt'; đặt đúng đối chiếu 1-1 mệnh đề 'verena verāni' tại dhp5:1. |
| `dhp5:2` | *sammantīdha kudācanaṁ;* | Ðời này không có được. | Đời này chẳng hề nguôi; | Sửa ký tự lỗi Unicode ETH 'Ð' (U+00D0) thành 'Đ' (U+0110) và khôi phục đúng động từ chính 'sammanti' (nguôi) kèm phủ định 'na ... kudācanaṁ' tại dhp5:2. |
| `dhp6:2` | *mayamettha yamāmase;* | Chúng ta đây bị hại. | Ở đây ta phải chết; | Làm sáng rõ nghĩa truyền thống (DhpA) của 'mayamettha yamāmase' là chúng ta ở đây đều đi về cõi chết/diệt vong, làm nổi bật lý do tranh chấp lắng dịu ở câu 4. |
| `dhp7:0` | *Mahākāḷattheravatthu* | Chuyện Trưởng giả Mahākāḷa (Đại Hắc) | Tích Trưởng lão Mahākāḷa | Nguyên bản Pāli là 'theravatthu' (Trưởng lão), bản cũ dịch nhầm thành 'Trưởng giả' (seṭṭhi) và chèn ngoặc đơn. |
| `dhp7:5` | *Taṁ ve pasahati māro,* | Ma uy hiếp kẻ ấy, | Ma vương khuất phục người ấy, | Chuẩn hóa danh xưng 'Māra' thành 'Ma vương' theo Hiến pháp v1.1.0 và dịch sát động từ 'pasahati' (khuất phục, áp đảo). |
| `dhp8:6` | *Vāto selaṁva pabbataṁ.* | Như núi đá, trước gió. | Như gió chẳng lay núi đá. | Bảo toàn trật tự chủ ngữ 'Vāto' (gió) và logic phủ định tỉnh lược 'nappasahati' từ dhp8:5, đối xứng chặt chẽ với dhp7:6 ('Như gió quật đổ cây yếu.'). |
| `dhp10:3` | *Upeto damasaccena,* | tự chế, sống chơn thực, | Đủ tự chế, chân thật, | Chuẩn hóa chính tả toàn dân 'chân thật' thay cho phương ngữ 'chơn thực' và dịch đủ 'upeto' (đầy đủ, hội đủ). |
| `dhp11:0` | *Sāriputtattheravatthu* | Chuyện Trưởng lão Sāriputta (Xá-lợi-phất) | Tích Trưởng lão Xá-lợi-phất | Áp dụng quy tắc danh từ riêng quen thuộc trong Hiến pháp ('Sāriputta' -> 'Xá-lợi-phất') và loại bỏ ngoặc đơn chú giải trong chánh văn. |
| `dhp11:1` | *Asāre sāramatino,* | Không chân, tướng chân thật, | Không thật tưởng chân thật, | Sửa lỗi đánh máy số hóa 'tướng' thành 'tưởng' theo 'sāramatino', đồng thời đổi 'không chân' thành 'không thật' để tránh đồng âm gây nhiễu trong tiếng Việt hiện đại. |
| `dhp11:4` | *micchāsaṅkappagocarā.* | do tà tư, tà hạnh. | Sống theo tà tư duy. | Hợp từ 'micchāsaṅkappagocarā' nghĩa là lấy tà tư duy làm hành xứ/nơi nương sống, nguyên bản Pāli không có thành tố 'tà hạnh'. |
| `dhp16:3` | *So modati so pamodati,* | Nó vui, nó an vui, | Người ấy vui, thêm hân hoan, | Thay đại từ 'Nó' thiếu trang nghiêm đối với người làm phước bằng 'Người ấy', đồng thời phân biệt sắc thái tăng tiến 'modati' (vui) và 'pamodati' (hân hoan). |
| `dhp17:1` | *Idha tappati pecca tappati,* | Nay than, đời sau than, | Nay dằn vặt, đời sau dằn vặt, | Ngữ căn √tap ('tappati') mang nghĩa thiêu đốt, day dứt, dằn vặt nội tâm; chính xác hơn từ 'than' vốn thiên về lời nói. |
| `dhp18:4` | *Bhiyyo nandati suggatiṁ gato.* | Sanh cõi lành, sướng hơn. | Đến cõi lành, càng thêm hoan hỷ. | Bỏ phương ngữ 'Sanh' theo Hiến pháp, thay từ khẩu ngữ 'sướng' bằng 'hoan hỷ' trang nghiêm, sát chữ 'gato' (đi đến). |
| `dhp19:3` | *Gopova gāvo gaṇayaṁ paresaṁ,* | Như kẻ chăn bò người, | Như kẻ đếm bò người, | Pāli 'gaṇayaṁ' nghĩa là đếm (bò của người khác), nhấn mạnh việc tụng đếm suông không thụ hưởng được lợi ích Sa-môn. |
| `dhp20:4` | *Sammappajāno suvimuttacitto;* | Tĩnh giác, tâm giải thoát, | Chánh trí, tâm giải thoát; | Sửa lỗi chính tả 'Tĩnh giác' (dấu ngã) và dịch chuẩn 'sammappajāno' là 'Chánh trí' (hiểu biết chân chánh). |
| `dhp20:6` | *Sa bhāgavā sāmaññassa hoti.* | Dự phần Sa môn hạnh. | Được dự phần Sa-môn. | Thống nhất gạch nối 'Sa-môn' theo Hiến pháp v1.1.0 và dịch sát 'sāmaññassa' (quả vị/phần Sa-môn). |

### Dhp 21–32 — Phẩm 2: Phẩm Không Phóng Dật (*Appamādavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp21:1` | *Appamādo amatapadaṁ,* | Không phóng dật, đường sống, | Không phóng dật, đường bất tử, | Pāli 'amatapadaṁ' là con đường/cảnh giới bất tử (amata = bất tử, chỉ Niết-bàn), sâu sắc và sát từ nguyên hơn 'đường sống'. |
| `dhp24:0` | *Kumbaghosakaseṭṭhivatthu* | Chuyện Thiên hộ Kumbhaghosaka (Đào Khí Âm) | Tích Trưởng giả Kumbaghosaka | Pāli 'seṭṭhi' là Trưởng giả (không phải 'Thiên hộ'); giữ chính tả Mahāsaṅgīti 'Kumbaghosaka' và bỏ ngoặc đơn. |
| `dhp24:4` | *Appamattassa yasobhivaḍḍhati.* | Ai sống không phóng dật, Tiếng lành ngày tăng trưởng. | Không phóng dật, danh càng tăng. | Sửa lỗi dồn hai câu (10 chữ) ở bản điện tử cũ về đúng một dòng kệ 6 chữ cân đối, khớp cấu trúc Bilara 1-1. |
| `dhp26:3` | *Appamādañca medhāvī,* | Người trí, không phóng dật, | Bậc trí giữ không phóng dật, | Làm rõ vai trò tân ngữ trực tiếp (đối cách) của 'appamādaṁ' đối với động từ 'rakkhati' thay vì dễ đọc nhầm thành vị ngữ miêu tả. |
| `dhp28:5` | *Pabbataṭṭhova bhūmaṭṭhe,* | Bậc trí đứng núi cao, | Như trên núi nhìn đất bằng, | Khôi phục tiểu từ so sánh 'va' ('iva' = như) trong 'Pabbataṭṭhova bhūmaṭṭhe' bị lược ở bản cũ, giữ trọn cấu trúc ẩn dụ của nguyên bản. |
| `dhp29:0` | *Pamattāpamattadvesahāyakabhikkhuvatthu* | Chuyện hai Tỳ-kheo bằng hữu | Tích hai Tỷ-kheo bằng hữu phóng dật và không phóng dật | Khôi phục thành tố 'pamattāpamatta' bị lược ở bản cũ, thống nhất chính tả 'Tỷ-kheo' và đồng bộ 'bằng hữu' với dhp19:0. |
| `dhp32:3` | *Abhabbo parihānāya,* | Không thể bị thối đọa, | Không thể nào bị thoái đọa, | Chuẩn hóa chính tả toàn dân 'thoái đọa' thay cho biến thể phương ngữ 'thối đọa'. |

### Dhp 33–43 — Phẩm 3: Phẩm Tâm (*Cittavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp33:1` | *Phandanaṁ capalaṁ cittaṁ,* | Tâm hoảng hốt giao động, | Tâm xao xuyến, dao động, | Sửa lỗi chính tả 'giao động' thành 'dao động' và dịch 'phandanaṁ' là 'xao xuyến/rung động' sát nghĩa gốc hơn 'hoảng hốt'. |
| `dhp33:4` | *usukārova tejanaṁ.* | Như thợ tên, làm tên. | Như thợ nắn thẳng tên. | Thể hiện đúng động từ tỉnh lược 'ujuṁ karoti' (làm thẳng, nắn thẳng) đi với 'tejanaṁ' (thân tên), tránh lặp từ 'tên' và làm rõ tính tương đồng với 'làm tâm thẳng' ở dhp33:3. |
| `dhp34:4` | *māradheyyaṁ pahātave.* | Hãy đoạn thế lực Ma. | Để thoát cõi Ma vương. | Hiệu đính ngữ pháp: 'pahātave' là động từ nguyên mẫu chỉ mục đích ('để từ bỏ/thoát khỏi'), không phải mệnh lệnh thức 'Hãy đoạn'; chuẩn hóa 'Ma vương'. |
| `dhp35:4` | *cittaṁ dantaṁ sukhāvahaṁ.* | Tâm điều, an lạc đến. | Tâm thuần mang an lạc. | Thay cụm rút gọn tối nghĩa 'Tâm điều' bằng 'Tâm thuần' sát quá khứ phân từ bị động 'dantaṁ' và dịch đúng 'sukhāvahaṁ' (mang lại an lạc). |
| `dhp36:4` | *cittaṁ guttaṁ sukhāvahaṁ.* | Tâm hộ, an lạc đến. | Tâm được hộ mang an lạc. | Khôi phục sắc thái bị động của 'guttaṁ' ('được phòng hộ') thay vì 'Tâm hộ' dễ hiểu thành nghĩa chủ động, đồng thời giữ nhất quán 'sukhāvahaṁ' = 'mang an lạc'. |
| `dhp37:0` | *Saṅgharakkhitabhāgineyyattheravatthu* | Chuyện Trưởng lão Saṅgharakkhitabhāginey (Hộ Tăng Điệt) | Tích Trưởng lão cháu của Saṅgharakkhita | Sửa lỗi số hóa cắt cụt chữ Pāli 'bhāgineyya' thành 'bhāginey' và dịch rõ nghĩa thân tộc 'cháu của Saṅgharakkhita', bỏ ngoặc đơn. |
| `dhp39:2` | *ananvāhatacetaso;* | Tâm không (hận) công phá, | Ý không bị tổn hại; | Loại bỏ chú giải trong ngoặc đơn '(hận)' khỏi chánh văn theo Hiến pháp, dịch sát nghĩa gốc 'ananvāhatacetaso' (tâm ý không bị tổn hại/bức não). |
| `dhp40:0` | *Pañcasatabhikkhuvatthu* | Chuyện các Tỳ-kheo quán tự ngã | Tích năm trăm vị Tỷ-kheo | Dịch đúng nguyên bản Pāli 'Pañcasatabhikkhuvatthu' (năm trăm vị Tỷ-kheo) thay vì tiêu đề phóng tác theo chú giải; thống nhất chính tả 'Tỷ-kheo'. |
| `dhp41:3` | *Chuddho apetaviññāṇo,* | Bị vất bỏ, vô thức, | Bị vứt bỏ, lìa thức, | Sửa chính tả 'vất bỏ' thành 'vứt bỏ' và dịch 'apetaviññāṇo' là 'lìa thức', giữ chuẩn thuật ngữ khóa cứng 'thức' và tránh nhầm với 'vô thức' tâm lý học hiện đại. |
| `dhp43:1` | *Na taṁ mātā pitā kayirā,* | Ðiều mẹ cha bà con, | Điều mẹ cha chẳng thể, | Sửa ký tự lỗi ETH 'Ð' thành 'Đ', giữ đúng đối chiếu Bilara 1-1 (không gộp 'ñātakā' của dhp43:2 lên dhp43:1) và thể hiện chuẩn lối optative 'kayirā' ('chẳng thể'). |

### Dhp 44–59 — Phẩm 4: Phẩm Hoa (*Pupphavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp44:2` | *Yamalokañca imaṁ sadevakaṁ;* | Dạ ma, Thiên giới này? | Cõi Diêm Vương cùng giới chư Thiên? | Sửa nhầm lẫn giữa Yamaloka (a ngắn: cõi Diêm Vương) với cõi trời Yāmā (ā dài: cõi Dạ-ma), đồng thời chuyển tải đủ sadevakaṁ (cùng giới chư Thiên). |
| `dhp44:3` | *Ko dhammapadaṁ sudesitaṁ,* | Ai khéo giảng Pháp cú, | Ai sẽ chọn lời Pháp khéo thuyết, | Hiệu đính đúng cú pháp Pāli dhammapadaṁ sudesitaṁ (lời Pháp khéo thuyết, phân từ quá khứ bị động) và động từ pacessati (tuyển chọn, chọn hái), tránh đổi nghĩa sang 'giảng' (tương tự ở dhp45:3). |
| `dhp44:4` | *Kusalo pupphamiva pacessati.* | Như người khéo hái hoa? | Như người thiện xảo hái bông hoa? | Dịch chuẩn kusalo là 'người thiện xảo' để tránh lặp từ 'khéo' với sudesitaṁ ('khéo thuyết') ở dòng 3 (đồng bộ ở dhp45:4). |
| `dhp45:1` | *Sekho pathaviṁ vicessati,* | Hữu học chinh phục đất, | Bậc Hữu học sẽ thấu suốt đất này, | Bổ sung danh từ chỉ người 'Bậc' cho Sekho, giữ thì tương lai của vicessati và bảo toàn đại từ chỉ định imaṁ/đối ứng với dhp44:1. |
| `dhp46:2` | *Marīcidhammaṁ abhisambudhāno;* | Ngộ thân là như huyễn, | Thấu ngộ bản chất tựa ảo ảnh, | Dịch sát ngữ căn marīcidhammaṁ (mang tính chất như ảo ảnh/dương diệm) và abhisambudhāno (thấu ngộ). |
| `dhp46:3` | *Chetvāna mārassa papupphakāni,* | Bẻ tên hoa của Ma, | Chặt đứt đóa hoa của Ma vương, | Dịch sát papupphakāni là 'đóa hoa' (không thêm ngữ tố 'mũi tên' ngoài nguyên bản Pāli) và khóa cứng danh hiệu Ma vương. |
| `dhp47:3` | *Suttaṁ gāmaṁ mahoghova,* | Bị Thần chết mang đi, | Như lũ cuốn làng ngủ, | Khôi phục đúng trật tự khóa Bilara 1-1: bản cũ đảo dòng 3 (Suttaṁ gāmaṁ mahoghova) và dòng 4 (maccu ādāya gacchati) so với nguyên bản Pāli. |
| `dhp48:3` | *Atittaññeva kāmesu,* | Các dục chưa thỏa mãn, | Chưa thỏa mãn trong dục, | Khôi phục đúng quan hệ ngữ pháp Pāli: atittaṁ bổ nghĩa cho naraṁ (người chưa thỏa mãn) và kāmesu là định sở cách (trong các dục). |
| `dhp48:4` | *antako kurute vasaṁ.* | Ðã bị chết chinh phục. | Thần Chết liền chế phục. | Sửa lỗi mã hóa ký tự ETH (Ð U+00D0) ở bản cũ và khôi phục chủ thể chủ động antako (Thần Chết) cùng động từ vasaṁ kurute (chế phục). |
| `dhp49:3` | *Paleti rasamādāya,* | Che chở hoa, lấy nhụy. | Lấy mật rồi bay đi, | Sửa đồng thời hai lỗi từ nguyên: paleti (a ngắn) là 'bay đi' chứ không phải pāleti ('che chở'), và rasaṁ là 'mật hoa / vị ngọt' chứ không phải 'nhụy'. |
| `dhp49:4` | *evaṁ gāme munī care.* | Bậc Thánh đi vào làng. | Mâu-ni cũng vào làng. | Khôi phục liên từ đối ứng evaṁ ('cũng') của phép tỷ dụ Yathāpi ... evaṁ ... và giữ đúng thuật ngữ munī ('Mâu-ni'). |
| `dhp50:0` | *Pāveyyaājīvakavatthu* | Chuyện tu sĩ ngoại đạo Pāṭika (Tiểu Điệp) | Tích ngoại đạo Tà mạng Pāveyya | Bám sát nguyên bản Mahāsaṅgīti Pāveyyaājīvakavatthu (định danh phái Tà mạng ngoại đạo Ājīvaka) và bỏ ngoặc đơn diễn giải. |
| `dhp53:3` | *Evaṁ jātena maccena,* | Cũng vậy, thân sanh tử, | Cũng vậy, người đã sinh, | Chuẩn hóa chính tả toàn dân 'sinh' (thay 'sanh' theo Hiến pháp v1.1.0-LOCKED) và dịch sát jātena maccena (người phàm đã sinh ra). |
| `dhp54:2` | *Na candanaṁ tagaramallikā vā;* | Không ngược bay chiều gió | Chẳng chiên-đàn, già-la, hoa lài; | Khôi phục trọn vẹn dòng kệ thứ hai (Na candanaṁ tagaramallikā vā) bị bản cũ trên SuttaCentral bỏ sót và gộp sai dòng. |
| `dhp55:2` | *uppalaṁ atha vassikī;* | Hoa sen, hoa vũ quý. | Hoa sen xanh, mạt-lị, | Hiệu đính lỗi từ điển kinh điển: vassikī (f.) là hoa mạt-lị / nhài lớn (Jasminum grandiflorum), không phải 'vũ quý' (nhầm với tính từ vassika = mùa mưa); đồng thời dịch rõ uppalaṁ là sen xanh. |
| `dhp59:4` | *sammāsambuddhasāvako.* | Sáng ngời với Tuệ Tri. | Đệ tử Chánh Đẳng Giác. | Khôi phục đúng thứ tự Bilara 1-1 (bản cũ đảo dòng 3 và 4), sửa ký tự ETH (Ðệ) và khóa cứng thuật ngữ sammāsambuddha = Chánh Đẳng Giác. |

### Dhp 60–75 — Phẩm 5: Phẩm Kẻ Ngu (*Bālavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp60:4` | *saddhammaṁ avijānataṁ.* | Không biết chơn diệu pháp. | Chẳng thấu hiểu Chánh pháp. | Sửa phương ngữ 'chơn' (cùng lỗi ký tự ETH ở dòng 1–2) và thống nhất dịch saddhammaṁ là Chánh pháp. |
| `dhp61:4` | *Natthi bāle sahāyatā.* | Không làm bạn kẻ ngu. | Nơi kẻ ngu không bạn. | Khôi phục đúng kiểu câu trần thuật nêu lý do của Natthi bāle sahāyatā ('nơi kẻ ngu không có tình bạn') thay vì câu mệnh lệnh. |
| `dhp62:3` | *Attā hi attano natthi,* | Tự ta, ta không có, | Mình còn chẳng của mình, | Làm bật quan hệ sở hữu trong đối chiếu chủ cách attā và sở hữu cách attano ('chính mình còn không thuộc về mình'). |
| `dhp65:0` | *Tiṁsapāveyyakabhikkhuvatthu* | Chuyện nhóm Tỳ-kheo ở xứ Pāveyyaka | Tích ba mươi vị Tỷ-kheo xứ Pāveyya | Khôi phục số từ tiṁsa (ba mươi) bị bản cũ lược mất và chuẩn hóa chính tả 'Tỷ-kheo' theo Hiến pháp v1.1.0-LOCKED. |
| `dhp69:1` | *Madhuṁvā maññati bālo,* | Người ngu nghĩ là ngọt, | Kẻ ngu tưởng ngọt mật, | Bảo toàn hình ảnh ẩn dụ madhuṁ (mật ong) trong nguyên bản Pāli thay vì chỉ dịch chung là 'ngọt'. |
| `dhp70:2` | *bālo bhuñjeyya bhojanaṁ;* | Người ngu có ăn uống | Kẻ ngu ăn thức ăn, | Dịch sát phép đồng căn bhuñjeyya bhojanaṁ (ăn thức ăn), giữ ngữ vực trung tính phù hợp với bālo và tránh thêm 'uống' ngoài nguyên bản. |
| `dhp70:3` | *Na so saṅkhātadhammānaṁ,* | Không bằng phần mười sáu, | Chẳng sánh bậc thấu Pháp, | Khôi phục thứ tự 1-1 Bilara (bản cũ đảo dòng 3–4) và sửa lỗi dịch nhầm saṅkhātadhammānaṁ (saṅkhāta = đã thấu suốt, cân nhắc, từ sam+√khyā) thành 'pháp hữu vi' (nhầm với saṅkhata). |
| `dhp72:3` | *Hanti bālassa sukkaṁsaṁ,* | Vận may bị tổn hại, | Hủy diệt phần thiện lành, | Dịch sát ngữ căn sukkaṁsaṁ (sukka + aṁsa = phần trong sáng/thiện lành của kẻ ngu) thay cho 'vận may', đồng thời sửa lỗi ký tự ETH ở dòng 4. |
| `dhp73:0` | *Cittagahapativatthu* | Chuyện Trưởng lão Suddhamma (Thiện Pháp) | Tích gia chủ Citta | Bám sát tiêu đề nguyên bản Mahāsaṅgīti Cittagahapativatthu (tương tự ở dhp75:0 dùng Sa-di Vanavāsitissa theo Vanavāsitissasāmaṇeravatthu thay vì 'Trưởng lão Tissa'). |
| `dhp74:4` | *kiccākiccesu kismici;* | Trong mọi việc lớn nhỏ, | Mọi việc nên hay không.” | Bảo toàn cặp đối lập khẳng định–phủ định của hợp từ dvanda kiccākiccesu (việc nên làm và việc không nên làm). |

### Dhp 76–89 — Phẩm 6: Phẩm Bậc Hiền Trí (*Paṇḍitavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp76:1` | *Nidhīnaṁva pavattāraṁ,* | Nếu thấy bậc hiền trí, | Như người chỉ kho báu, | Khôi phục đúng trật tự 1-1 Bilara: nguyên bản Pāli đặt hình ảnh ẩn dụ Nidhīnaṁva pavattāraṁ (người chỉ kho báu) ngay dòng 1 thay vì đảo xuống dòng 3 như bản cũ. |
| `dhp79:1` | *Dhammapīti sukhaṁ seti,* | Pháp hỷ đem an lạc, | Người uống Pháp ngủ yên, | Hiệu đính chủ ngữ chỉ người Dhammapīti (người uống Pháp, theo Chú giải Dhp-a từ √pā và từ điển NCPED) cùng động từ chính sukhaṁ seti (ngủ yên lành). |
| `dhp80:1` | *Udakañhi nayanti nettikā,* | Người trị thủy dẫn nước, | Người đào mương dẫn nước, | Dịch đúng nettikā là người đào mương dẫn nước tưới tiêu (NCPED: one who makes conduits for irrigation), đồng thời chuẩn hóa tejanaṁ là 'cán' (thân mũi tên) ở dhp80:2. |
| `dhp84:1` | *Na attahetu na parassa hetu,* | Không vì mình, vì người. Không cầu được con cái, | Chẳng vì mình, chẳng vì người khác, | Khôi phục cấu trúc 4 dòng kệ cân đối khớp 1-1 với Bilara Pāli, khắc phục lỗi vỡ dòng và gộp câu ở bản số hóa cũ. |
| `dhp84:3` | *Na iccheyya adhammena samiddhimattano,* | Với việc làm phi pháp. | Chẳng cầu mình thịnh bằng phi pháp, | Khôi phục cấu trúc 4 dòng Bilara 1-1 và bảo toàn đầy đủ samiddhimattano (sự thịnh vượng của chính mình). |
| `dhp86:4` | *maccudheyyaṁ suduttaraṁ.* | Vượt ma lực khó thoát. | Vượt cõi Thần Chết khó qua. | Sửa lỗi lẫn maccudheyyaṁ (cõi/lãnh địa của Thần Chết, từ maccu) thành 'ma lực' (nhầm sang Māra). |
| `dhp87:4` | *Viveke yattha dūramaṁ.* | Sống viễn ly khổ lạc. | Nơi viễn ly khó vui, | Sửa lỗi nghiêm trọng ở bản cũ: dūramaṁ (du+rama = khó vui thích) bị chép/dịch nhầm thành 'khổ lạc'; đồng thời ở dhp88:1 dịch sát tatra là 'nơi ấy' thay vì thêm chữ 'Niết-bàn' không có trong Pāli. |
| `dhp89:3` | *Ādānapaṭinissagge,* | Từ bỏ mọi ái nhiễm, | Trong từ bỏ nắm giữ, | Dịch sát ādānapaṭinissagge (từ bỏ sự nắm giữ), phân biệt rõ ādāna với anupādāya ('không chấp thủ') ở dòng dhp89:4. |
| `dhp89:6` | *te loke parinibbutā.* | Sống tịch tịnh ở đời. | Đạt Niết-bàn ở đời. | Chuyển tải trọn vẹn nghĩa giải thoát rốt ráo của parinibbutā (đã hoàn toàn tịch diệt/đạt Niết-bàn) ngay trong hiện tại. |

### Dhp 90–99 — Phẩm 7: Phẩm A-la-hán (*Arahantavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp90:0.4` | *Jīvakapañhavatthu* | Chuyện ông Jīvaka | Tích câu hỏi của Jīvaka | Khôi phục thành tố 'pañha' (câu hỏi) trong nguyên bản Pāli Jīvakapañhavatthu bị lược ở bản cũ. |
| `dhp90:1` | *Gataddhino visokassa,* | Ðích đã đến, không sầu, | Đường đã trọn, không sầu, | Sửa lỗi mã ký tự ETH 'Ð' (U+00D0) thành 'Đ' (U+0110) và dịch sát hợp từ gataddhino (gata + addhan = đã đi trọn đường hành trình). |
| `dhp91:4` | *okamokaṁ jahanti te.* | Bỏ sau mọi trú ẩn. | Bỏ hết mọi chốn ở. | Dịch sát 'okamokaṁ' (mọi chốn ở, không mang sắc thái lẩn trốn như 'trú ẩn') và tránh lặp chữ 'trú' với dhp91:2. |
| `dhp92:2` | *ye pariññātabhojanā;* | Ăn uống biết liễu trì, | Ăn uống đã liễu tri, | Sửa lỗi chính tả số hóa 'liễu trì' thành 'liễu tri' (pariññāta = đã thấu suốt, liễu tri). |
| `dhp92:3` | *Suññato animitto ca,* | Tự tại trong hành xứ, | Không, Vô tướng giải thoát, | Khôi phục trật tự Bilara 1-1 theo Pāli 'Suññato animitto ca / vimokkho yesaṁ gocaro', giữ liền mạch định ngữ Không, Vô tướng với giải thoát và phân biệt số nhiều 'các vị' ở dhp92:4. |
| `dhp94:2` | *Assā yathā sārathinā sudantā;* | Như đánh xe điều ngự, | Như ngựa tay đánh xe khéo thuần; | Khôi phục danh từ 'assā' (ngựa) bị lược trong bản cũ từ nguyên bản 'Assā yathā sārathinā sudantā' và làm rõ tác nhân công cụ cách 'sārathinā'. |
| `dhp95:2` | *Indakhilupamo tādi subbato;* | Như cột trụ kiên trì, | Bậc thiện hạnh như trụ Đế-thích, | Dịch đủ 'subbato' (bậc thiện hạnh) và 'indakhīlupamo' (như cột trụ Đế-thích) vốn bị lược gọn trong bản cũ. |
| `dhp96:0` | *Kosambivāsitissattherasāmaṇeravatthu* | Chuyện Trưởng lão Tissa ở xứ Kosambi | Tích Sa-di đệ tử Trưởng lão Tissa trú xứ Kosambī | Khôi phục danh từ 'sāmaṇera' (Sa-di) trong nguyên bản Kosambivāsitissattherasāmaṇeravatthu bị bỏ sót ở bản cũ, đồng thời giữ dấu phụ Pāli Kosambī. |
| `dhp96:3` | *Sammadaññāvimuttassa,* | Chánh trí, chơn giải thoát, | Nhờ chánh trí giải thoát, | Chuẩn hóa chính tả toàn dân bỏ phương ngữ 'chơn', đồng thời phản ánh đúng quan hệ phương tiện cách trong hợp từ 'sammadaññāvimuttassa'. |
| `dhp98:3` | *Yattha arahanto viharanti,* | La-hán trú chỗ nào, | Chỗ nào A-la-hán trú, | Chuẩn hóa đầy đủ danh hiệu 'A-la-hán' (có gạch nối) theo Hiến pháp v1.1.0-LOCKED thay vì viết tắt 'La-hán'. |
| `dhp99:4` | *na te kāmagavesino.* | Vì không tìm dục lạc. | Họ chẳng tìm dục lạc. | Khôi phục đầy đủ đại từ chủ cách số nhiều 'te' (họ, quy chiếu về bậc ly tham) trong nguyên bản 'na te kāmagavesino'. |

### Dhp 100–115 — Phẩm 8: Phẩm Ngàn (*Sahassavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp100:1` | *Sahassamapi ce vācā,* | Dầu nói ngàn ngàn lời, | Dù nói một ngàn lời, | Sửa sai lệch con số: Pāli chỉ là 'sahassamapi' (một ngàn), không phải 'ngàn ngàn' (một triệu như ở Dhp 103). |
| `dhp100:3` | *Ekaṁ atthapadaṁ seyyo,* | Tốt hơn một câu nghĩa, | Một lời nghĩa tốt hơn, | Khôi phục trật tự chủ–vị Pāli 'Ekaṁ atthapadaṁ seyyo' để tránh hiểu ngược chiều so sánh trong tiếng Việt hiện đại và đồng bộ toàn Phẩm Ngàn. |
| `dhp101:3` | *Ekaṁ gāthāpadaṁ seyyo,* | Tốt hơn nói một câu, | Một câu kệ tốt hơn, | Dịch sát 'ekaṁ gāthāpadaṁ seyyo' (một câu kệ tốt hơn), phân biệt rạch ròi với Dhp 100 và Dhp 102, đồng thời đúng chiều so sánh. |
| `dhp102:3` | *Ekaṁ dhammapadaṁ seyyo,* | Tốt hơn một câu Pháp, | Một câu Pháp tốt hơn, | Khôi phục trật tự chủ–vị Pāli 'Ekaṁ dhammapadaṁ seyyo' để đồng bộ cấu trúc so sánh toàn Phẩm Ngàn. |
| `dhp103:3` | *Ekañca jeyyamattānaṁ,* | Tự thắng mình tốt hơn, | Còn thắng một tự thân, | Bảo toàn con số 'ekaṁ' (một) đối lập trực tiếp với 'sahassaṁ sahassena' (ngàn lần ngàn) trong nguyên bản Pāli. |
| `dhp103:4` | *sa ve saṅgāmajuttamo.* | Thật chiến thắng tối thượng. | Ấy bậc thắng tối thượng. | Phản ánh chính xác đại từ chỉ người 'sa' và danh từ tác nhân 'saṅgāmajuttamo' (bậc chiến thắng trận mạc tối thượng) thay vì danh từ sự việc. |
| `dhp105:3` | *Jitaṁ apajitaṁ kayirā,* | Không ai chiến thắng nổi, | Biến thắng kia thành thất bại, | Dịch sát cú pháp Pāli 'Jitaṁ apajitaṁ kayirā' (biến sự chiến thắng thành thất bại) thay vì dịch thoát. |
| `dhp106:0` | *Sāriputtattherassa mātulabrāhmaṇavatthu* | Chuyện thầy Bà-la-môn họ hàng Trưởng lão Sāriputta (Xá-lợi-phất) | Tích cậu Bà-la-môn của Trưởng lão Xá-lợi-phất | Phân biệt chính xác 'mātula' (cậu, ở Dhp 106) với 'bhāgineyya' (cháu, ở Dhp 107) mà bản cũ đều dịch chung là 'họ hàng'; bỏ ngoặc đơn chú giải trong chánh văn. |
| `dhp106:3` | *Ekañca bhāvitattānaṁ,* | Cúng dường bậc tự tu. | Còn một bậc tu thân, | Khôi phục trật tự Bilara 1-1, bảo toàn số từ 'ekaṁ' và dịch 'bhāvitattānaṁ' thành 'bậc tu thân' để tránh hiểu nhầm hiện đại 'tự học tu không thầy'. |
| `dhp107:0` | *Sāriputtattherassa bhāgineyyavatthu* | Chuyện thầy Bà-la-môn họ hàng Trưởng lão Sāriputta (Xá-lợi-phất) | Tích cháu của Trưởng lão Xá-lợi-phất | Dịch chính xác thân thuộc 'bhāgineyya' (cháu gọi bằng cậu) thay vì dịch lặp lại 'thầy Bà-la-môn họ hàng' như Dhp 106. |
| `dhp109:0` | *Āyuvaḍḍhanakumāravatthu* | Chuyện cậu bé Dīghāyu (Trường Thọ) | Tích đồng tử Āyuvaḍḍhana | Bám sát nguyên bản Mahāsaṅgīti Bilara 'Āyuvaḍḍhanakumāravatthu' thay vì dị bản tên 'Dīghāyu' và bỏ ngoặc đơn chú giải. |
| `dhp110:3` | *Ekāhaṁ jīvitaṁ seyyo,* | Tốt hơn sống một ngày, | Sống một ngày tốt hơn, | Đặt vị ngữ 'tốt hơn' sau chủ ngữ đúng trật tự 'Ekāhaṁ jīvitaṁ seyyo' để tránh lưỡng nghĩa chiều so sánh và đồng bộ cả chuỗi dhp110–115. |
| `dhp112:2` | *kusīto hīnavīriyo;* | Lười nhác không tin tấn, | Biếng nhác, kém tinh tấn; | Sửa lỗi chính tả số hóa 'tin tấn' thành 'tinh tấn' và dịch sát 'hīnavīriyo' (kém/thiếu tinh tấn). |
| `dhp113:0` | *Paṭācārātherīvatthu* | Chuyện Trường lão ni Paṭācārā (Sa Đọa) | Tích Trưởng lão ni Paṭācārā | Sửa lỗi chính tả 'Trường lão ni' thành 'Trưởng lão ni' và bỏ ngoặc đơn diễn giải ngoài Pāli. |
| `dhp114:2` | *apassaṁ amataṁ padaṁ;* | Không thấy câu bất tử, | Không thấy cõi Bất tử; | Hiệu đính ngữ nghĩa 'amataṁ padaṁ': 'pada' trong ngữ cảnh này là cảnh giới/trạng thái Bất tử (Niết-bàn), không phải 'câu' văn. |

### Dhp 116–128 — Phẩm 9: Phẩm Ác (*Pāpavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp118:1` | *Puññañce puriso kayirā,* | Nếu người làm điều thiện, | Nếu người làm việc phước, | Thống nhất thuật ngữ 'puñña' (phước, công đức) xuyên suốt Phẩm Ác (dhp116, 118, 122), phân biệt rõ với 'kalyāṇa' và 'bhadra'. |
| `dhp121:0` | *Asaññataparikkhāravatthu* | Chuyện vị Tỳ-khoe khinh giới nhỏ | Tích vị Tỷ-kheo không giữ gìn vật dụng | Sửa lỗi chính tả nghiêm trọng 'Tỳ-khoe' thành 'Tỷ-kheo' (chuẩn Hiến pháp) và dịch đúng nguyên bản 'Asaññataparikkhāravatthu'. |
| `dhp121:2` | *na mantaṁ āgamissati;* | Cho rằng “chưa đến mình”, | Rằng “sẽ chẳng đến ta”; | Dịch đúng thì tương lai phủ định 'na maṁ taṁ āgamissati' (nó sẽ chẳng đến với ta) thay vì 'chưa đến mình'. |
| `dhp124:3` | *Nābbaṇaṁ visamanveti,* | Không thương tích, tránh độc, | Tay lành, độc chẳng thấm, | Dịch sát nghĩa 'Nābbaṇaṁ visamanveti' (thuốc độc không thấm vào bàn tay lành không vết thương) thay vì 'tránh độc', đồng thời tránh đồng âm 'không thương'. |
| `dhp125:0` | *Kokasunakhaluddakavatthu* | Chuyện thợ săn Koka gặp sa-môn | Tích thợ săn Koka dùng chó | Dịch chuẩn từ ghép công cụ cách 'Kokasunakhaluddakavatthu' (thợ săn Koka dùng chó đi săn) thay vì diễn giải ngoài tiêu đề gốc. |
| `dhp127:0` | *Tayojanavatthu* | Chuyện 3 nhóm Tỳ-kheo | Tích ba nhóm người | Bám sát nguyên bản 'Tayojanavatthu' (tayo = ba, jana = người), đồng thời loại bỏ chính tả sai quy chuẩn 'Tỳ-kheo'. |
| `dhp128:4` | *Yatthaṭṭhitaṁ nappasaheyya maccu.* | Trốn khỏi tay thần chết. | Đứng đó chẳng bị tử thần thắng. | Dịch sát cấu trúc đối cách–bị động 'Yatthaṭṭhitaṁ nappasaheyya maccu' (đứng ở đó chẳng bị tử thần chế ngự/thắng phục), tránh đảo ngược nghĩa chủ–tân ngữ. |

### Dhp 129–145 — Phẩm 10: Phẩm Hình Phạt (*Daṇḍavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp129:0.4` | *Chabbaggiyabhikkhuvatthu* | Chuyện 6 vị Tỳ-kheo hành hun | Tích nhóm sáu Tỷ-kheo | Thống nhất chính tả khóa cứng 'Tỷ-kheo' (không dùng 'Tỳ-kheo') và bám sát nhan đề Pāli 'Chabbaggiyabhikkhuvatthu', không thêm diễn giải ngoại văn 'hành hun'. |
| `dhp129:1` | *Sabbe tasanti daṇḍassa,* | Mọi người sợ hình phạt, | Mọi loài sợ hình phạt, | Đại từ Pāli 'sabbe' chỉ tất cả chúng sinh trong ngữ cảnh giới bất hại mọi loài, dịch 'Mọi loài' rộng và chuẩn xác hơn 'Mọi người'. |
| `dhp129:2` | *sabbe bhāyanti maccuno;* | Mọi người sợ tử vong. | Mọi loài sợ cái chết; | Thay 'Mọi người' bằng 'Mọi loài' ứng với 'sabbe' và thay từ hành chính hiện đại 'tử vong' bằng 'cái chết' trang nghiêm, tự nhiên, đồng nhất với 'maccu' toàn phẩm. |
| `dhp130:2` | *sabbesaṁ jīvitaṁ piyaṁ;* | Mọi người thương sống còn; | Mọi loài quý mạng sống; | Hiệu đính 'sabbesaṁ jīvitaṁ piyaṁ' sang 'Mọi loài quý mạng sống;', chính xác nghĩa 'jīvitaṁ' (mạng sống) và tự nhiên, trang nghiêm hơn. |
| `dhp131:1` | *Sukhakāmāni bhūtāni,* | Chúng sanh cầu an lạc, | Chúng sinh cầu an lạc, | Chuẩn hóa 100% chính tả toàn dân 'sinh' (bỏ phương ngữ 'sanh') theo Hiến pháp v1.1.0-LOCKED. |
| `dhp131:2` | *yo daṇḍena vihiṁsati;* | Ai dùng trượng hại người, | Ai dùng trượng tổn hại, | Nguyên bản 'yo daṇḍena vihiṁsati' hướng đến tân ngữ 'bhūtāni' (chúng sinh ở dòng trước, tích chuyện đàn trẻ đánh rắn), không giới hạn ở 'người'. |
| `dhp133:1` | *Māvoca pharusaṁ kañci,* | Chớ nói lời ác độc, | Chớ nói thô ác với ai, | Khôi phục đại từ bất định 'kañci' (với ai) bị lược ở bản cũ và sát nghĩa 'pharusaṁ' (thô ác), tạo tiền ngữ rõ ràng cho 'vuttā' ở câu 2. |
| `dhp133:3` | *Dukkhā hi sārambhakathā,* | Khổ thay lời phẫn nộ, | Khổ thay lời tranh chấp, | Hiệu đính 'sārambhakathā' sát từ nguyên 'sārambha' (sự tranh chấp, xung đột, gây hấn) và đồng nhất với 'sārambho' ở Dhp 134:4. |
| `dhp134:2` | *kaṁso upahato yathā;* | Như chiếc chuông bị bể. | Như chiêng đồng bị vỡ, | Từ Pāli 'kaṁso' chỉ chiêng đồng hoặc nhạc khí bằng đồng thanh, dịch 'chiêng đồng bị vỡ' chuẩn xác hơn 'chiếc chuông bị bể'. |
| `dhp135:4` | *āyuṁ pājenti pāṇinaṁ.* | Lùa người đến mạng chung. | Lùa mạng sống chúng sinh. | Hiệu đính sát cấu trúc Pāli 'āyuṁ pājenti pāṇinaṁ' (lùa tuổi thọ/mạng sống của mọi sinh linh), bảo toàn đúng tân ngữ 'āyuṁ' và phạm vi 'pāṇinaṁ'. |
| `dhp137:0` | *Mahāmoggallānattheravatthu* | Chuyện Trưởng lão Mahā Moggallāna (Mục-kiền-liên) | Tích Trưởng lão Đại Mục-kiền-liên | Áp dụng danh xưng chuẩn 'Đại Mục-kiền-liên' trong proper_noun_canonical_map và bỏ ngoặc đơn chú giải khỏi chánh văn. |
| `dhp137:1` | *Yo daṇḍena adaṇḍesu,* | Dùng trượng phạt không trượng | Ai dùng trượng đánh người vô hại, | Chuyển ngữ tự nhiên, sáng nghĩa cụm 'adaṇḍesu' (người vô hại, không dùng bạo lực) thay cho cách dịch sát chữ tối nghĩa 'không trượng' và khôi phục 'Yo' (Ai). |
| `dhp137:3` | *Dasannamaññataraṁ ṭhānaṁ,* | Trong mười loại khổ đau, | Một trong mười cảnh ngộ, | Khôi phục đại từ 'aññataraṁ' (một trong mười) đúng vị trí dòng Bilara 'Dasannamaññataraṁ ṭhānaṁ' và bỏ chữ diễn giải ngoại văn 'khổ đau'. |
| `dhp138:1` | *Vedanaṁ pharusaṁ jāniṁ,* | Hoặc khổ thọ khốc liệt, | Cảm thọ khốc liệt, hay mất mát, | Khôi phục tai họa #2 'jāniṁ' (sự mất mát) bị lược trong bản cũ để đủ 10 cảnh ngộ từ Dhp 138 đến 140, tách rõ khỏi #1 và giữ khóa cứng 'cảm thọ' ('vedanā'). |
| `dhp138:2` | *sarīrassa va bhedanaṁ;* | Thân thể bị thương vong, | Hoặc thân thể bị tàn phá, | Hiệu đính 'sarīrassa va bhedanaṁ' (sự vỡ nát/tàn phá thân thể) chính xác hơn 'thương vong' (vốn hàm cả tử vong) và giữ liên từ 'va' (hoặc). |
| `dhp140:4` | *nirayaṁ sopapajjati.* | Ác tuệ sanh địa ngục. | Sẽ tái sinh vào địa ngục. | Chuẩn hóa chính tả 'tái sinh' (bỏ 'sanh') và sửa lỗi ký tự ETH 'Ð' ở các câu trước trong bản cũ. |
| `dhp141:1` | *Na naggacariyā na jaṭā na paṅkā,* | Không phải sống lõa thể Bện tóc, tro trét mình, | Không phải lõa thể, bện tóc, bôi bùn, | Hiệu đính 'paṅkā' là bùn nhơ ('bôi bùn'), không phải tro ('tro trét mình'), đồng thời tách dòng chuẩn 1-1 theo phân đoạn Bilara. |
| `dhp142:4` | *So brāhmaṇo so samaṇo sa bhikkhu.* | Vị ấy là phạm chí, Hay sa môn, khất sĩ. | Chính là Bà-la-môn, Sa-môn, Tỷ-kheo. | Chuẩn hóa đồng bộ ba danh xưng khóa cứng 'brāhmaṇo', 'samaṇo', 'bhikkhu' sang 'Bà-la-môn, Sa-môn, Tỷ-kheo' và bỏ từ 'Hay' làm sai liên kết đồng đẳng. |
| `dhp143:3` | *Yo niddaṁ apabodheti,* | Biết tránh né chỉ trích | Biết xua tan giấc ngủ, | Dịch trung thực tuyệt đối với chính văn Pāli Mahāsaṅgīti đặt song ngữ 'Yo niddaṁ apabodheti' ('niddā' = giấc ngủ/hôn trầm, 'apabodheti' = xua tan/đánh thức), thay vì dịch theo dị bản PTS 'nindaṁ' (chê trách); ghi rõ khảo dị hai truyền thống trong chú thích ngữ văn. |
| `dhp145:1` | *Udakañhi nayanti nettikā,* | Người trị thủy dẫn nước, | Thợ đào mương dẫn nước, | Hiệu đính 'nettikā' đúng từ nguyên là thợ đào mương, làm kênh dẫn nước tưới tiêu, tránh sắc thái đắp đê chống lũ của 'người trị thủy'. |
| `dhp145:4` | *Attānaṁ damayanti subbatā.* | Bậc tự điều, điều thân. | Bậc thiện hạnh điều mình. | Hiệu đính 'subbatā' (bậc thiện hạnh, người giữ giới hạnh) thay vì 'bậc tự điều', và dịch 'attānaṁ' là 'mình' thay vì thu hẹp thành 'thân'. |

### Dhp 146–156 — Phẩm 11: Phẩm Già (*Jarāvagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp147:1` | *Passa cittakataṁ bimbaṁ,* | Hãy xem bong bóng đẹp, | Xem hình hài tô vẽ, | Sửa lỗi dịch nhầm 'bimbaṁ' (hình hài, bức tượng) thành 'bong bóng' (nhầm với 'bubbuḷa'), giữ đúng nghĩa 'cittakataṁ bimbaṁ'. |
| `dhp149:3` | *Kāpotakāni aṭṭhīni,* | Nhóm xương trắng bồ câu, | Xương xám màu bồ câu, | Hiệu đính 'kāpotakāni' là màu xám lông chim bồ câu (dove-grey) và thêm chữ 'màu' để tránh hiểu nhầm thành xương của chim bồ câu. |
| `dhp150:4` | *māno makkho ca ohito.* | Mạn, lừa đảo chất chứa. | Mạn, khinh miệt ẩn chứa. | Hiệu đính 'makkho' đúng từ nguyên là tâm phủ đức, khinh miệt, hạ thấp giá trị người khác, không phải 'lừa đảo'. |
| `dhp152:2` | *balībaddhova jīrati;* | Lớn già như trâu đực. | Lớn già như bò đực; | Hiệu đính 'balībaddha' là bò đực (ox/bull), không phải trâu đực. |
| `dhp153:0` | *Udānavatthu* | Chuyện Phật thành đạo | Tích lời cảm hứng | Dịch trung thực theo nhan đề Pāli 'Udānavatthu' và áp dụng thuật ngữ khóa cứng 'udāna' = 'lời cảm hứng'. |
| `dhp154:1` | *Gahakāraka diṭṭhosi,* | Ôi! Người làm nhà kia Nay ta đã thấy ngươi! | Kẻ dựng nhà, ta đã thấy ngươi! | Sửa lỗi dính dòng số hóa, nhất quán danh xưng 'kẻ dựng nhà' với dhp153:3 và giữ trọn khí thế hoàn thành của 'diṭṭhosi'. |
| `dhp154:2` | *puna gehaṁ na kāhasi;* | Người không làm nhà nữa. | Ngươi chẳng dựng nhà nữa; | Sửa lỗi chính tả số hóa 'Người' -> 'Ngươi' (đại từ ngôi thứ hai ứng với động từ 'kāhasi' và hô cách 'gahakāraka' ở câu trước). |
| `dhp154:4` | *gahakūṭaṁ visaṅkhataṁ;* | Kèo cột ngươi bị tan | Nóc nhà đã tan rã; | Hiệu đính 'gahakūṭaṁ' là nóc nhà / đỉnh mái nhà (tượng trưng cho vô minh), không phải 'kèo cột'. |
| `dhp154:6` | *taṇhānaṁ khayamajjhagā.* | Tham ái thảy tiêu vong. | Chứng đoạn tận khát ái. | Khôi phục động từ chủ động 'ajjhagā' (đã chứng đạt, nối chủ ngữ 'cittaṁ' ở dhp154:5), bỏ chữ thừa 'thảy' và dùng thuật ngữ chuẩn 'khát ái'. |
| `dhp155:4` | *khīṇamaccheva pallale.* | Ủ rũ, không tôm cá. | Bên ao đã hết cá. | Lược bỏ chữ 'tôm' thêm ngoài nguyên bản Pāli 'khīṇamaccheva pallale' (ao đã cạn hết cá) và khớp đúng ranh giới dòng Bilara. |
| `dhp156:3` | *Senti cāpātikhīṇāva,* | Như cây cung bị gãy, | Nằm như tên đã bắn, | Hiệu đính 'senti cāpātikhīṇāva' nghĩa là nằm dài như những mũi tên bắn khỏi cung đã hết đà, khôi phục động từ 'senti' bị lược và sửa lỗi dịch thành 'cây cung bị gãy'. |

### Dhp 157–166 — Phẩm 12: Phẩm Tự Ngã (*Attavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp157:3` | *Tiṇṇaṁ aññataraṁ yāmaṁ,* | Người trí trong ba canh, | Một trong ba canh đêm, | Khôi phục ý 'aññataraṁ' (một trong ba canh) trong 'tiṇṇaṁ aññataraṁ yāmaṁ' bị lược trong bản cũ và khớp dhp157:4 'Bậc trí nên tỉnh thức.' đúng lối optative. |
| `dhp159:1` | *Attānañce tathā kayirā,* | Hãy tự làm cho mình, | Nếu tự rèn chính mình, | Khôi phục liên từ điều kiện 'ce' (Nếu) và chuyển dịch chuẩn cấu trúc đối cách 'attānaṁ ... kayirā' (rèn chính mình trở nên như vậy), tránh hiểu lệch sang 'làm lợi cho mình'. |
| `dhp160:1` | *Attā hi attano nātho,* | Tự mình y chỉ mình, | Tự mình là nơi nương tựa của mình, | Chuyển ngữ Hán-Việt 'y chỉ' sang 'nơi nương tựa' trang nghiêm, trong sáng, bảo toàn đầy đủ điệp ngữ ba lần 'nātha' và 'attan' xuyên suốt Dhp 160. |
| `dhp161:4` | *Vajiraṁvasmamayaṁ maṇiṁ.* | Như kim cương, ngọc báu. | Như kim cương nghiền ngọc đá. | Khôi phục tính từ 'asmamayaṁ' (bằng đá) trong 'asmamayaṁ maṇiṁ' bị lược ở bản cũ, làm rõ hình ảnh kim cương nghiền nát viên ngọc đá. |
| `dhp162:2` | *māluvā sālamivotthataṁ;* | Như dây leo bám cây | Như dây leo phủ sa-la; | Khôi phục danh từ cây 'sāla' (sa-la) và sắc thái 'otthataṁ' (trùm phủ) theo đúng nguyên bản 'māluvā sālamivotthataṁ'. |
| `dhp164:1` | *Yo sāsanaṁ arahataṁ,* | Giáo pháp bậc La-hán, | Giáo pháp các bậc A-la-hán, | Chuẩn hóa thuật ngữ khóa cứng 'A-la-hán' (bỏ dạng rút gọn 'La-hán') và khớp đúng thứ tự dòng Bilara 1-1. |
| `dhp166:1` | *Attadatthaṁ paratthena,* | Dầu lợi người bao nhiêu, | Vì lợi người dầu lớn, | Gắn chặt định ngữ công cụ cách 'bahunāpi' với 'paratthena' (vì lợi người dầu lớn) và dhp166:2 'Chớ bỏ lỡ lợi mình;' thay 'tư lợi' (dễ gây hiểu nhầm tiêu cực). |
| `dhp166:2` | *bahunāpi na hāpaye;* | Chớ quên phần tư lợi, | Chớ bỏ lỡ lợi mình; | Thay 'tư lợi' (dễ gây hiểu nhầm tiêu cực trong tiếng Việt hiện đại) bằng 'lợi mình' / 'lợi ích mình' ở dòng 1 và 3, dịch chuẩn 'bahunāpi na hāpaye' là 'Dầu nhiều, chớ bỏ lỡ'. |

### Dhp 167–178 — Phẩm 13: Phẩm Thế Gian (*Lokavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp167:2` | *pamādena na saṁvase;* | Chớ sống mặc, buông lung; | Chớ sống với phóng dật; | Sửa lỗi gõ/in 'sống mặc' trong bản số hóa cũ và thống nhất thuật ngữ pamāda = phóng dật. |
| `dhp170:2` | *yathā passe marīcikaṁ;* | Hãy nhìn như cảnh huyển! | Hãy nhìn như ảo ảnh; | Sửa lỗi chính tả 'huyển' và dịch sát nghĩa gốc marīcikā = ảo ảnh (dương diễm). |
| `dhp170:3` | *Evaṁ lokaṁ avekkhantaṁ,* | Quán nhìn đời như vậy, / Thần chết không bắt gặp. | Người quán đời như vậy, | Khôi phục chủ thể avekkhantaṁ ('Người quán') tránh câu treo mơ hồ và dịch sát maccurājā = Tử vương, passati = thấy. |
| `dhp171:3` | *Yattha bālā visīdanti,* | Người ngu mới tham đắm, | Nơi kẻ ngu chìm đắm, | Dịch sát động từ visīdanti (chìm xuống, sa lầy) và giữ đúng quan hệ ngữ pháp với yattha (nơi mà). |
| `dhp171:4` | *natthi saṅgo vijānataṁ.* | Kẻ trí nào đắm say. | Bậc rõ biết không vướng. | Chuyển đạt chính xác danh từ saṅgo (sự vướng mắc, buộc ràng) và phân từ vijānataṁ (bậc rõ biết). |
| `dhp173:0` | *Aṅgulimālattheravatthu* | Chuyện Trưởng lão Angulimāla | Tích Trưởng lão Aṅgulimāla | Khôi phục dấu phụ Pāli chuẩn quốc tế ṅ trong Aṅgulimāla và thống nhất tiền tố 'Tích' cho *vatthu. |
| `dhp174:1` | *Andhabhūto ayaṁ loko,* | Ðời này thật mù quáng, | Đời này thật mù tối, | Tẩy ký tự lỗi mã hóa ETH 'Ð' (U+00D0) sang chữ 'Đ' (U+0110) chuẩn tiếng Việt và dịch sát andhabhūto. |
| `dhp175:1` | *Haṁsādiccapathe yanti,* | Như chim thiên nga bay, | Thiên nga bay đường mặt trời, | Khôi phục hình ảnh ādiccapathe (trên đường mặt trời) và giữ đúng cấu trúc 2 mệnh đề độc lập của dòng 1–2. |
| `dhp175:4` | *jetvā māraṁ savāhiniṁ.* | Chiến thắng ma, ma quân, | Thắng Ma vương cùng binh chúng. | Khôi phục vị trí 1-1 Bilara ở dòng 4, bỏ lặp chữ 'ma ... ma' và dịch sát savāhiniṁ = cùng binh chúng. |
| `dhp177:1` | *Na ve kadariyā devalokaṁ vajanti,* | Keo kiết không sanh thiên, | Kẻ keo kiệt không lên cõi trời, | Sửa phương ngữ 'sanh' theo chuẩn chính tả toàn dân và dịch sát devalokaṁ vajanti. |
| `dhp177:3` | *Dhīro ca dānaṁ anumodamāno,* | Người trí thích bố thí, | Còn bậc trí tùy hỷ bố thí, | Khôi phục đúng thuật ngữ Phật học anumodamāno = tùy hỷ (tán dương, vui theo việc bố thí). |
| `dhp178:2` | *saggassa gamanena vā;* | Hơn được sanh cõi trời, | Hơn đi lên cõi trời; | Loại bỏ phương ngữ 'sanh' và dịch sát từ nguyên saggassa gamanena (sự đi đến cõi trời). |

### Dhp 179–196 — Phẩm 14: Phẩm Đức Phật (*Buddhavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp179:0.3` | *Buddhavagga* | Phẩm Phật-đà | Phẩm Đức Phật | Chuẩn hóa nhan đề Buddhavagga thành 'Phẩm Đức Phật', thống nhất thuật ngữ Buddha = Đức Phật. |
| `dhp179:4` | *Apadaṁ kena padena nessatha.* | Ai dùng chân theo dõi Bậc không để dấu tích? | Không dấu tích, dấu nào dẫn được? | Hiệu đính nghĩa động từ nessatha (dẫn dụ/lần theo, ngôi 2 số nhiều từ √nī) phù hợp bối cảnh tích chuyện các con gái Ma vương. |
| `dhp180:2` | *Taṇhā natthi kuhiñci netave;* | Ái phược hết dắt dẫn, | Không khát ái dẫn đi đâu được; | Thống nhất thuật ngữ khóa cứng 'khát ái' cho taṇhā và chuyển đạt trọn vẹn cụm kuhiñci netave (dẫn đi bất cứ đâu). |
| `dhp181:0` | *Devorohaṇavatthu* | Chuyện thể hiện thần thông nhiếp phục ngoại đạo | Tích từ cõi trời giáng hạ | Dịch sát nguyên văn tiêu đề Pāli Devorohaṇavatthu (tích sự giáng hạ từ cõi trời). |
| `dhp182:2` | *kicchaṁ maccāna jīvitaṁ;* | Khó thay, được sống còn, | Khó thay đời hữu tử; | Khôi phục nghĩa sở hữu cách maccāna (loài hữu tử/người phàm phải chết) và tránh cụm 'sống còn' dễ gây hiểu nhầm. |
| `dhp183:3` | *Sacittapariyodapanaṁ,* | Tâm ý giữ trong sạch, | Tự thanh lọc tâm mình, | Dịch đúng động từ sai khiến pariyodapanaṁ (chủ động thanh lọc, làm trong sạch) thay vì động từ tĩnh 'giữ'. |
| `dhp184:2` | *Nibbānaṁ paramaṁ vadanti buddhā;* | Niết-bàn quả tối thượng; | Chư Phật dạy Niết-bàn tối thượng; | Khôi phục vị trí cụm vadanti buddhā về đúng dòng 2 khớp 1-1 với nguyên bản Bilara (bản cũ đẩy lên dòng 1). |
| `dhp184:4` | *Na samaṇo hoti paraṁ viheṭhayanto.* | Sa môn không hại người. | Não hại người không là Sa-môn. | Bổ sung gạch nối chuẩn 'Sa-môn' theo Hiến pháp v1.1.0 và diễn đạt rõ cấu trúc phủ định của na samaṇo hoti. |
| `dhp185:2` | *Pātimokkhe ca saṁvaro;* | Hộ trì giới căn bản, | Thu thúc trong Giới bổn; | Dịch sát thuật ngữ Luật tạng Pātimokkhe ca saṁvaro = sự thu thúc trong Giới bổn. |
| `dhp187:4` | *sammāsambuddhasāvako.* | Chỉ ưa thích ái diệt. | Đệ tử Chánh Đẳng Giác. | Khôi phục thứ tự dòng 1–4 khớp 1-1 Bilara (sammāsambuddhasāvako ở dòng 4) và áp dụng thuật ngữ khóa cứng 'Chánh Đẳng Giác'. |
| `dhp188:3` | *Ārāmarukkhacetyāni,* | Hoặc vườn cây, đền tháp. | Vườn, cây và miếu thờ, | Tách rõ 3 thành tố ārāma-rukkha-cetyāni (vườn, cây thiêng, miếu thờ dân gian), tránh gây liên tưởng sang tháp Phật giáo. |
| `dhp188:4` | *manussā bhayatajjitā.* | Loài người sợ hoảng hốt, | Loài người vì kinh sợ. | Khôi phục đúng vị trí dòng 4 khớp 1-1 Bilara (bản cũ đảo lên dòng 1) và giữ rõ quan hệ chủ ngữ manussā với nguyên nhân bhayatajjitā. |
| `dhp189:3` | *Netaṁ saraṇamāgamma,* | Quy y các chỗ ấy, | Tìm đến chỗ quy y như thế, | Dịch sát ngữ căn āgamma (đi đến/tìm đến) kết hợp danh từ saraṇaṁ (chỗ quy y), đồng bộ cấu trúc thất ngôn đối xứng giữa Dhp 189 và Dhp 192. |
| `dhp189:4` | *sabbadukkhā pamuccati.* | Không thoát mọi khổ đau? | Chẳng thoát khỏi tất cả khổ đau. | Sửa lỗi dấu chấm hỏi '?' ở cuối câu trần thuật phủ định trong bản điện tử cũ. |
| `dhp190:4` | *sammappaññāya passati.* | Thấy được bốn Thánh đế. | Bằng trí tuệ chân chánh: | Khôi phục vị trí 1-1 Bilara (cattāri ariyasaccāni ở dòng 3, sammappaññāya passati ở dòng 4) và dịch chính xác sammappaññā là trí tuệ chân chánh thay vì chánh tri kiến. |
| `dhp191:3` | *Ariyaṁ caṭṭhaṅgikaṁ maggaṁ,* | Thấy đường Thánh tám ngành, | Và Thánh đạo Tám ngành, | Chuẩn hóa thuật ngữ khóa cứng Hiến pháp v1.1.0 'Thánh đạo Tám ngành' cho ariyaṁ aṭṭhaṅgikaṁ maggaṁ. |
| `dhp193:3` | *Yattha so jāyati dhīro,* | Chỗ nào bậc trí sanh, | Nơi nào bậc trí sinh, | Chuẩn hóa chính tả toàn dân 'sanh' thành 'sinh' và giữ đối xứng động từ jāyati ở cả dòng 2 và dòng 3. |
| `dhp196:6` | *Paṭhamabhāṇavāraṁ.* | Hết phẩm | Phần tụng thứ nhất. | Khôi phục đúng ý nghĩa câu kết Paṭhamabhāṇavāraṁ đánh dấu kết thúc phần tụng thứ nhất của Kinh Pháp Cú. |

### Dhp 197–208 — Phẩm 15: Phẩm An Lạc (*Sukhavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp198:2` | *āturesu anāturā;* | Không bệnh giữa ốm đau! | Không bệnh giữa bệnh khổ; | Thống nhất toàn bài Dhp 198 một thuật ngữ trang nghiêm 'bệnh khổ' cho gốc ātura/anātura (bao hàm cả bệnh phiền não), thay cho khẩu ngữ 'ốm đau'. |
| `dhp199:2` | *ussukesu anussukā;* | Không rộn giữa rộn ràng; | Không bận giữa bận rộn; | Hiệu đính lỗi lệch sắc thái tích cực của từ 'rộn ràng' trong tiếng Việt hiện đại sang 'bận rộn', sát nghĩa ussuka (tất bật, bận rộn mưu cầu dục lạc). |
| `dhp200:3` | *Pītibhakkhā bhavissāma,* | Ta sẻ hưởng hỷ lạc, | Sẽ lấy hỷ làm thức ăn, | Khôi phục trọn vẹn hình ảnh ẩn dụ kinh điển pītibhakkhā (lấy hỷ làm thức ăn), bỏ chữ 'lạc' không có trong nguyên bản và sửa lỗi chính tả 'sẻ'. |
| `dhp201:0` | *Kosalaraññoparājayavatthu* | Chuyện vua Pasenadi (Ba-tư-nặc) nước Kosala (Câu-tát-la) bại trận | Tích vua xứ Kiều-tát-la bại trận | Dịch sát nguyên đề Pāli Kosalaraññoparājayavatthu, loại bỏ chú thích ngoặc đơn và chuẩn hóa địa danh 'Kiều-tát-la'. |
| `dhp202:1` | *Natthi rāgasamo aggi,* | Lửa nào sánh lửa tham? | Không lửa nào bằng tham, | Bảo toàn cấu trúc điệp ngữ trần thuật phủ định bốn lần (Natthi...) của nguyên bản Pāli thay cho câu hỏi tu từ. |
| `dhp202:2` | *Natthi dosasamo kali;* | Ác nào bằng sân hận? | Không họa nào bằng sân; | Dịch sát từ nguyên kali (tai họa, vận rủi) thay vì gộp sang nghĩa 'ác' (pāpa) và giữ thể trần thuật phủ định Natthi của nguyên bản. |
| `dhp203:1` | *Jighacchāparamā rogā,* | Ðói ăn, bệnh tối thượng, / Các hành, khổ tối thượng, | Cơn đói, bệnh nặng nhất, | Khắc phục lối trực dịch máy móc 'tối thượng' (vốn mang nghĩa ca ngợi trong tiếng Việt) cho danh từ tiêu cực 'bệnh' và 'khổ', đồng thời tẩy ký tự lỗi ETH 'Ð' và tạo tương phản sắc bén với 'Niết-bàn, lạc tối thượng.' ở dòng 4. |
| `dhp204:2` | *Santuṭṭhiparamaṁ dhanaṁ;* | Biết đủ, tiền tối thượng. | Biết đủ, của tối thượng; | Dịch chính xác từ nguyên dhanaṁ = của cải/tài sản thay vì thu hẹp thành 'tiền'. |
| `dhp204:3` | *Vissāsaparamā ñāti,* | Thành tín đối với nhau, Là bà con tối thượng, | Tin cậy, người thân tối thượng, | Dịch sát vissāsa (sự tin cậy) và ñāti (người thân), gọn gàng không tách mệnh đề dư thừa như bản cũ. |
| `dhp206:0` | *Sakkavatthu* | Chuyện Đế-thích chăm sóc Phật | Tích Thiên chủ Đế-thích | Dịch gọn sát nguyên đề Sakkavatthu và thống nhất danh hiệu 'Thiên chủ Đế-thích' theo bảng danh từ riêng khóa cứng. |
| `dhp208:2` | *Dhīrañca paññañca bahussutañca,* | Bậc hiền sĩ, trí tuệ | Bậc kiên định, trí tuệ, đa văn, | Khôi phục vị trí 1-1 Bilara của bahussutañca (đa văn) tại dòng 2 và dịch dhīra là 'kiên định' để phân biệt rõ với pañña (trí tuệ). |

### Dhp 209–220 — Phẩm 16: Phẩm Hỷ Ái (*Piyavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp209:4` | *pihetattānuyoginaṁ.* | Ganh tị bậc tự chuyên. | Ganh tị bậc chuyên tu. | Hiệu đính từ 'tự chuyên' dễ bị hiểu nhầm sang nghĩa tiêu cực (độc đoán) trong tiếng Việt hiện đại; 'bậc chuyên tu' truyền đạt chính xác nghĩa attānuyoginaṁ (người chuyên tâm tu tập). |
| `dhp210:2` | *appiyehi kudācanaṁ;* | Trọn đời xa kẻ ghét. | Chớ hề cùng kẻ ghét; | Nguyên bản Pāli dùng chung động từ phủ định 'Mā ... samāgañchi ... kudācanaṁ' (chớ bao giờ gặp gỡ/gần gũi) cho cả người thương (piyehi) và kẻ ghét (appiyehi); bản mới giữ đúng cú pháp phủ định song song và sắc thái 'kudācanaṁ'. |
| `dhp211:1` | *Tasmā piyaṁ na kayirātha,* | Do vậy chớ yêu ai, | Do vậy chớ yêu gì, | Pāli dùng trung tính 'piyaṁ' (bất cứ vật hay người khả ái nào), không giới hạn ở con người ('ai'). |
| `dhp212:3` | *Piyato vippamuttassa,* | Ai thoát khỏi tham ái, | Ai thoát khỏi thương yêu, | Hiệu đính lỗi lẫn thuật ngữ Pāli: nguyên bản Dhp 212 là 'Piyato vippamuttassa' (thoát khỏi thương yêu/điều khả ái), bản cũ dịch nhầm thành 'tham ái' (vốn là 'Taṇhāya' ở Dhp 216). |
| `dhp214:1` | *Ratiyā jāyatī soko,* | Hỷ ái sinh sầu ưu, | Từ lạc thú sinh sầu, | Dịch sát ratiyā (√ram = vui thích, đam mê lạc thú; áp dụng đồng bộ dhp214:1–3), tránh trùng tên phẩm 'Phẩm Hỷ Ái' (Piyavagga) và tách bạch rati với piya (dhp212), pema (dhp213), kāma (dhp215), taṇhā (dhp216). |
| `dhp215:1` | *Kāmato jāyatī soko,* | Dục ái sinh sầu ưu, | Từ dục vọng sinh sầu, | Phân biệt rạch ròi 'kāmato' (từ dục/dục vọng ở Dhp 215) với 'taṇhāya' (từ khát ái ở Dhp 216), tránh ghép thành 'dục ái' vốn tương ứng với 'kāmataṇhā'. |
| `dhp217:1` | *Sīladassanasampannaṁ,* | Ðủ giới đức, chánh kiến; | Đủ giới hạnh, tri kiến, | Sửa lỗi mã hóa ký tự ETH 'Ð' (U+00D0) thành 'Đ' (U+0110) và dịch sát 'sīladassana' là 'giới hạnh, tri kiến'. |
| `dhp218:2` | *Manasā ca phuṭo siyā;* | Ý cảm xúc thượng quả | Tâm ý hằng thấm nhuần; | Tránh từ 'cảm xúc' dễ gây hiểu nhầm hiện đại và không thêm chữ 'thượng quả' từ chú giải vào chánh văn; dịch sát ngữ căn 'manasā ca phuṭo siyā' (tâm ý thấm nhuần). |
| `dhp220:1` | *Tatheva katapuññampi,* | Cũng vậy các phước nghiệp, | Cũng vậy, người làm phước, | Khôi phục ánh xạ Bilara 1-1 theo đúng trật tự dòng Pāli 'Tatheva katapuññampi' (dòng 1), 'asmā lokā paraṁ gataṁ' (dòng 2), 'Puññāni paṭigaṇhanti' (dòng 3) thay vì đảo trật tự như bản cũ. |
| `dhp220:4` | *piyaṁ ñātīva āgataṁ.* | Như thân nhân, đón chào. | Như thân quyến đón người thương. | Khôi phục từ khóa chủ đề piyaṁ ('người thương') bị lược ở bản cũ, nối kết trọn vẹn cặp kệ Dhp 219–220 với Phẩm Hỷ Ái (Piyavagga). |

### Dhp 221–234 — Phẩm 17: Phẩm Phẫn Nộ (*Kodhavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp221:0.4` | *Rohinīkhattiyakaññāvatthu* | Chuyện Tỳ-kheo-ni Rohinī | Tích công nương Sát-đế-lỵ Rohinī | Hiệu đính nhân vật theo đúng tiêu đề Pāli 'Rohinīkhattiyakaññāvatthu' (khattiyakaññā = công nương/thiếu nữ dòng Sát-đế-lỵ, em gái Trưởng lão Anuruddha), không phải Tỷ-kheo-ni. |
| `dhp221:4` | *Akiñcanaṁ nānupatanti dukkhā.* | Khổ không theo vô sản. | Không sở hữu, khổ chẳng theo. | Dịch sát 'akiñcanaṁ' là 'không sở hữu' (không còn vật sở hữu hay phiền não vướng bận), tránh từ 'vô sản' dễ gây liên tưởng kinh tế - chính trị hiện đại. |
| `dhp223:4` | *saccenālikavādinaṁ.* | Lấy chơn thắng hư ngụy. | Lấy thật thắng kẻ dối. | Sửa phương ngữ 'chơn' sang chính tả toàn dân và dịch sát 'saccenālikavādinaṁ' (lấy sự thật thắng kẻ nói dối). |
| `dhp224:0` | *Mahāmoggallānapañhavatthu* | Chuyện Trưởng lão Mahā Moggallāna (Mục-kiền-liên) vấn đạo | Tích câu hỏi của Đại Mục-kiền-liên | Sửa từ 'vấn đạo' thành 'câu hỏi' sát nguyên bản Mahāmoggallānapañhavatthu (pañha = câu hỏi, vì Tôn giả là bậc A-la-hán đặt câu hỏi chứ không phải đi cầu đạo) và thống nhất danh hiệu chuẩn 'Đại Mục-kiền-liên'. |
| `dhp225:0` | *Buddhapitubrāhmaṇavatthu* | Chuyện chư Tăng vấn đạo | Tích vị Bà-la-môn nhận làm cha Đức Phật | Khôi phục chính xác tên tích truyện Pāli 'Buddhapitubrāhmaṇavatthu' (vị Bà-la-môn tự nhận làm cha Đức Phật). |
| `dhp226:3` | *Nibbānaṁ adhimuttānaṁ,* | Chuyên tâm hướng Niết bàn, | Chuyên tâm hướng Niết-bàn, | Chuẩn hóa gạch nối 'Niết-bàn' theo Hiến pháp thuật ngữ v1.1.0-LOCKED. |
| `dhp227:1` | *Porāṇametaṁ atula,* | A-tu-la, nên biết, | Xưa đã vậy, Atula, | Giữ nguyên nhân danh Pāli 'Atula' (tên vị cư sĩ) để tránh nhầm lẫn với chúng sinh cõi A-tu-la (Asura), đồng thời khôi phục đúng ý 'Porāṇametaṁ' (chuyện có từ xưa) ngay ở dòng 1. |
| `dhp227:6` | *natthi loke anindito.* | Làm người không bị chê, Thật khó tìm ở đời. | Đời không ai khỏi chê. | Khôi phục nghĩa phủ định tuyệt đối của 'natthi loke anindito' (không có ai ở đời chẳng bị chê) thay vì dịch nhẹ thành 'khó tìm', đồng thời giữ chuẩn 1 dòng kệ 5 chữ. |
| `dhp229:1` | *Yañce viññū pasaṁsanti,* | Sáng sáng, thẩm xét kỹ. / Bậc có trí tán thán. | Nếu thức giả ngợi khen, | Khôi phục đúng trật tự dòng Bilara 1-1 (Yañce viññū pasaṁsanti ở dòng 1) và phân tách rõ chủ ngữ viññū ('thức giả') với tân ngữ medhāviṁ ('bậc hiền trí' ở dòng 3). |

### Dhp 235–255 — Phẩm 18: Phẩm Cấu Uế (*Malavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp235:0.4` | *Goghātakaputtavatthu* | Chuyện con người bán bò | Tích con người đồ tể giết bò | Hiệu đính nghĩa từ 'goghātaka' (người đồ tể giết bò), bản cũ dịch nhầm thành 'người bán bò'. |
| `dhp236:1` | *So karohi dīpamattano,* | Hãy tự làm hòn đảo, | Tự làm đảo cho mình, | Thể hiện tường minh bổ ngữ chỉ lợi ích attano ('cho mình') trong cấu trúc Pāli 'karohi dīpaṁ attano' (áp dụng đồng bộ cho cả dhp236:1 và dhp238:1). |
| `dhp238:4` | *Na punaṁ jātijaraṁ upehisi.* | Chẳng trở lại sanh già. | Chẳng trở lại sinh già. | Thống nhất chính tả toàn dân 'sinh' thay cho phương ngữ 'sanh' theo Hiến pháp v1.1.0-LOCKED. |
| `dhp239:3` | *Kammāro rajatasseva,* | Như thợ vàng lọc bụi | Như thợ rèn lọc bạc, | Sửa lỗi dịch sai kim loại: Pāli 'Kammāro rajatasseva' là người thợ rèn/thợ kim hoàn lọc bạc (rajata = bạc), không phải thợ vàng. |
| `dhp240:2` | *Tatuṭṭhāya tameva khādati;* | Sắt sanh lại ăn sắt, | Sinh từ sắt, ăn sắt; | Sửa lỗi số hóa 'Sắt sanh' (in nhầm từ 'Sét sanh') và chuẩn hóa phương ngữ 'sanh' thành 'sinh', sát ngữ căn 'Tatuṭṭhāya tameva khādati'. |
| `dhp243:1` | *Tato malā malataraṁ,* | Trong hàng cầu uế ấy, | Hơn mọi cấu uế ấy, | Sửa lỗi chính tả số hóa 'cầu uế' thành 'cấu uế' và giữ đúng dạng so sánh hơn 'Tato malā malataraṁ'. |
| `dhp243:2` | *avijjā paramaṁ malaṁ;* | Vô minh, nhơ tối thượng, | Vô minh, uế nặng nhất; | Tránh ghép 'tối thượng' (sắc thái tôn quý) với danh từ tiêu cực 'uế/nhơ'; dịch sát bậc so sánh nhất của paramaṁ malaṁ nối tiếp malataraṁ ở dòng 1. |
| `dhp243:4` | *nimmalā hotha bhikkhavo.* | Thành bậc không uế nhiễm. | Hãy sạch uế, Tỷ-kheo! | Khôi phục hô ngữ 'bhikkhavo' đúng dòng 4, chuẩn hóa chính tả khóa cứng 'Tỷ-kheo' (thay cho 'tỳ-kheo' ở dòng 3 bản cũ) và giữ đúng thức mệnh lệnh 'nimmalā hotha'. |
| `dhp245:3` | *Alīnenāppagabbhena,* | Sống vô tư, khiêm tốn, | Không vướng, chẳng lỗ mãng, | Thay 'vô tư' (dễ hiểu nhầm nghĩa hiện đại 'hồn nhiên, không lo nghĩ') bằng 'Không vướng' sát ngữ căn alīna (không bám víu, không dính mắc). |
| `dhp246:3` | *Loke adinnamādiyati,* | Ở đời lấy không cho, | Lấy của không được cho, | Làm rõ nghĩa giới thứ hai adinnamādiyati (lấy vật không được cho = trộm cắp), tránh hiểu nhầm thành 'lấy vào mà không cho ai'. |
| `dhp249:6` | *samādhimadhigacchati.* | Không đạt được tâm tịnh? | Chẳng chứng được tâm định. | Sửa lỗi bản cũ in nhầm 'tâm tịnh?' (sai từ và thừa dấu chấm hỏi) thành 'tâm định.' sát Pāli 'samādhimadhigacchati' và nhất quán với Dhp 250:4. |
| `dhp251:2` | *natthi dosasamo gaho;* | Chấp nào bằng sân hận! | Không cùm trói bằng sân; | Dịch sát hình ảnh ẩn dụ gaha (√gah = nắm bắt, kìm kẹp, cùm trói) song song với lửa (aggi), lưới (jāla), sông (nadī), tránh dùng 'chấp' dễ lẫn với thuật ngữ upādāna. |
| `dhp252:6` | *kaliṁva kitavā saṭho.* | Như kẻ gian dấu bài. | Như kẻ gian giấu thua. | Sửa lỗi chính tả 'dấu' thành 'giấu' và sát ngữ cảnh cổ Ấn 'kaliṁva kitavā saṭho' (kẻ cờ bạc gian xảo giấu con xúc xắc/nước thua). |
| `dhp254:2` | *samaṇo natthi bāhire;* | Ngoài đây, không sa môn, | Ngoài đây, không Sa-môn; | Chuẩn hóa danh xưng kinh điển 'Sa-môn' viết hoa, có gạch nối theo Hiến pháp v1.1.0-LOCKED (tương tự cho Dhp 255:2). |
| `dhp254:3` | *Papañcābhiratā pajā,* | Chúng sanh thích hý luận, | Chúng sinh ưa hý luận, | Chuẩn hóa chính tả toàn dân 'chúng sinh' thay cho phương ngữ 'chúng sanh' theo Hiến pháp v1.1.0-LOCKED. |

### Dhp 256–272 — Phẩm 19: Phẩm Pháp Trú (*Dhammaṭṭhavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp256:1` | *Na tena hoti dhammaṭṭho,* | Ngươi đâu phải pháp trụ, | Chẳng phải bậc Pháp trú, | Nguyên bản Pāli 'Na tena hoti dhammaṭṭho' dùng ngôi thứ ba khái quát, không có ngôi thứ hai 'Ngươi'; đồng thời thống nhất tên phẩm là 'Pháp trú'. |
| `dhp259:4` | *dhammaṁ kāyena passati;* | Nhưng thân hành đúng pháp, | Tự thân thấy được Pháp; | Dịch sát nguyên văn Pāli 'dhammaṁ kāyena passati' (trực tiếp chứng nghiệm/thấy Pháp bằng chính thân mình), không phóng tác thành 'thân hành đúng pháp'. |
| `dhp260:0` | *Lakuṇḍakabhaddiyattheravatthu* | Chuyện Trưởng lão Lakuṇṭaka Bhaddiya | Tích Trưởng lão Lakuṇḍakabhaddiya | Khôi phục chính xác chính tả Pāli Mahāsaṅgīti 'Lakuṇḍakabhaddiya' (phụ âm ḍ thay vì ṭ). |
| `dhp260:2` | *yenassa palitaṁ siro;* | Nếu cho có bạc đầu. | Chỉ vì mái đầu bạc; | Sửa lỗi số hóa/chính tả 'Nếu cho có bạc đầu' ở bản cũ và bám sát cấu trúc 'yenassa palitaṁ siro'. |
| `dhp260:4` | *“moghajiṇṇo”ti vuccati.* | Ðược gọi là “Lão ngu”. | Được gọi “già uổng công”. | Sửa lỗi ký tự ETH 'Ð' và hiệu đính từ nguyên 'moghajiṇṇo' (mogha = uổng phí/vô ích + jiṇṇa = già cỗi, tức 'già uổng công', không phải 'Lão ngu'). |
| `dhp261:2` | *ahiṁsā saṁyamo damo;* | Không hại, biết chế phục, | Không hại, tự chế, điều phục; | Phân biệt rõ trọn vẹn cả ba pháp phẩm trong nguyên bản Pāli 'ahiṁsā' (không hại), 'saṁyamo' (tự chế) và 'damo' (điều phục). |
| `dhp262:4` | *issukī maccharī saṭho.* | Nếu ganh, tham, dối trá. | Nếu ganh, bỏn xẻn, dối. | Hiệu đính chính xác từ 'maccharī' nghĩa là bỏn xẻn (miser), phân biệt với 'lobha' (tham lam), dùng tiếng Việt hiện đại trong sáng. |
| `dhp263:3` | *Sa vantadoso medhāvī,* | Người trí ấy diệt sân, | Bậc trí trừ lỗi xấu, | Trong ngữ cảnh đối chiếu với các thói xấu (ganh, bỏn xẻn, dối) ở Dhp 262, 'vantadoso' mang nghĩa nhổ sạch lỗi xấu/tì vết (Skt. doṣa), chính xác hơn là chỉ 'sân'. |
| `dhp266:3` | *Vissaṁ dhammaṁ samādāya,* | Phải theo pháp toàn diện, | Nhận giữ pháp bất chánh, | Sửa sai lệch ngữ pháp và nghĩa lớn ở bản cũ: 'Vissaṁ dhammaṁ samādāya, bhikkhu hoti na tāvatā' là câu phủ định ('Nhận giữ pháp bất chánh, chưa thể thành Tỷ-kheo'), đồng thời bám sát giải nghĩa Chú giải Pāli 'vissaṁ = visamaṁ' (bất chánh/ô uế). |
| `dhp272:1` | *Phusāmi nekkhammasukhaṁ,* | “Ta hưởng an ổn lạc, | “Ta chứng lạc xuất ly, | Dịch chuẩn xác 'nekkhammasukhaṁ' là 'niềm lạc của sự xuất ly' (lạc xuất ly) thay vì 'an ổn lạc', đồng thời dùng 'kẻ phàm phu' và 'Tỷ-kheo' theo Hiến pháp v1.1.0-LOCKED. |

### Dhp 273–289 — Phẩm 20: Phẩm Đạo (*Maggavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp273:4` | *dvipadānañca cakkhumā.* | Giữa các loài hai chân, Pháp nhãn, người thù thắng. | Giữa loài hai chân, bậc Hữu nhãn. | Dịch chính xác danh từ nhân vị 'cakkhumā' là 'bậc Hữu nhãn' (Đức Phật, bậc có mắt trí), phân biệt với 'dhammacakkhu' (Pháp nhãn), và giữ đúng cấu trúc tỉnh lược của nguyên bản Pāli. |
| `dhp274:3` | *Etañhi tumhe paṭipajjatha,* | Nếu ngươi theo đường này, | Các vị hãy thực hành, | Khôi phục đúng đại từ số nhiều 'tumhe' và thể mệnh lệnh 'paṭipajjatha' (các vị hãy thực hành) trong lời Đức Phật dạy hội chúng Tỷ-kheo. |
| `dhp275:4` | *aññāya sallakantanaṁ.* | Với trí, gai chướng diệt. | Vì rõ cách nhổ mũi tên. | Hiệu đính đúng cú pháp Pāli: 'aññāya' là bất biến quá khứ phân từ (absolutive của ājānāti: sau khi đã biết rõ) nhận 'sallakantanaṁ' (sự nhổ mũi tên) làm tân ngữ. |
| `dhp276:3` | *Paṭipannā pamokkhanti,* | Người hành trì thiền địn | Người hành đạo sẽ thoát, | Sửa lỗi gõ thiếu ký tự 'thiền địn' trong bản điện tử cũ, khôi phục đúng vị trí phân đoạn Bilara 1-1 cho 'Paṭipannā pamokkhanti' (dòng 3) và 'jhāyino mārabandhanā' (dòng 4), đồng thời chuẩn hóa 'Chư Như Lai', 'Ma vương'. |
| `dhp277:1` | *“Sabbe saṅkhārā aniccā”ti,* | Tất cả hành vô thường | “Tất cả các hành vô thường”, | Chuẩn hóa thuật ngữ khóa cứng 'saṅkhārā' = 'các hành' (đối lập rạch ròi với 'dhammā' = 'các pháp' ở Dhp 279) và giữ dấu trích dẫn nguyên bản Pāli. |
| `dhp277:3` | *Atha nibbindati dukkhe,* | Ðau khổ được nhàm chán: | Bấy giờ nhàm chán khổ đau, | Sửa ký tự lỗi ETH 'Ð', dịch sát 'Atha nibbindati dukkhe' ở thể chủ động tự nhiên thay vì cấu trúc bị động cứng 'được nhàm chán'. |
| `dhp280:4` | *Paññāya maggaṁ alaso na vindati.* | Với trí tuệ thụ động, Sao tìm được chánh đạo? | Kẻ lười chẳng thấy đường trí tuệ. | Hiệu đính cú pháp Pāli 'Paññāya maggaṁ alaso na vindati': 'alaso' (kẻ lười) là chủ ngữ, 'paññāya maggaṁ' (con đường trí tuệ) là tân ngữ — không phải 'trí tuệ thụ động'. |
| `dhp281:1` | *Vācānurakkhī manasā susaṁvuto,* | Lời nói được thận trọng, Tâm tư khéo hộ phòng, | Giữ gìn lời nói, tâm thu thúc, | Khôi phục nhịp kệ 7 chữ gọn gàng cho thể Triṣṭubh, khắc phục tình trạng bản cũ kéo dài câu vượt chuẩn phân đoạn. |
| `dhp282:1` | *Yogā ve jāyatī bhūri,* | Tu Thiền, trí tuệ sanh, | Từ tu tập sinh trí, | Chuyển đổi phương ngữ 'sanh' sang chính tả toàn dân 'sinh' theo Hiến pháp v1.1.0-LOCKED và dịch rộng nghĩa 'yoga' là sự chuyên cần tu tập. |
| `dhp282:4` | *bhavāya vibhavāya ca;* | Ðưa đến hữu, phi hữu, | Đưa đến thịnh hay suy; | Sửa ký tự ETH 'Ð' và hiệu đính 'bhavāya vibhavāya ca' trong ngữ cảnh trí tuệ tăng/giảm là 'thịnh hay suy' (progress and decline), tránh nhầm lẫn với 'hữu ái / phi hữu ái'. |
| `dhp283:3` | *Chetvā vanañca vanathañca,* | Ðốn rừng và ái dục, | Đốn rừng lẫn bụi rậm, | Bảo toàn trọn vẹn phép chơi chữ ẩn dụ Pāli 'vana' (rừng) – 'vanatha' (bụi rậm) – 'nibbana' (lìa rừng) thay vì tự diễn giải ngay trong chánh văn. |
| `dhp284:2` | *Aṇumattopi narassa nārisu;* | Ái dục giữa gái trai, | Dù nhỏ, nơi nam với nữ; | Khôi phục ý 'aṇumattopi' (dù nhỏ bằng mảy may) bị lược mất ở bản dịch cũ. |
| `dhp285:2` | *Kumudaṁ sāradikaṁva pāṇinā;* | Như tay bẻ sen thu, | Như tay ngắt đóa súng thu; | Dịch chính xác 'kumudaṁ' là hoa súng trắng (white water-lily), phân biệt với 'paduma' (hoa sen). |
| `dhp287:3` | *Suttaṁ gāmaṁ mahoghova,* | Như lụt trôi hàng ngủ. | Như lũ lớn cuốn làng ngủ, | Sửa lỗi OCR kinh điển 'hàng ngủ' thành 'làng ngủ' (Pāli: 'suttaṁ gāmaṁ'), thay nội động từ 'trôi' bằng ngoại động từ 'cuốn', khôi phục sắc thái 'mahogho' (lũ lớn) và đúng thứ tự Bilara 1-1. |
| `dhp288:1` | *Na santi puttā tāṇāya,* | Một khi tử thần đến, | Không có con che chở, | Khôi phục đúng trật tự dòng Bilara 1-1: 'Na santi puttā tāṇāya' nằm ở dòng 1, còn 'Antakenādhipannassa' (Khi bị Tử thần bắt) nằm ở dòng 3. |

### Dhp 290–305 — Phẩm 21: Phẩm Tạp Lục (*Pakiṇṇakavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp293:5` | *Satānaṁ sampajānānaṁ,* | Người tư niệm giác tỉnh, | Chánh niệm và tỉnh giác, | Dịch chuẩn thuật ngữ 'Satānaṁ sampajānānaṁ' là 'chánh niệm và tỉnh giác', tránh dùng 'tư niệm' dễ nhầm với tầm/suy tư. |
| `dhp294:4` | *anīgho yāti brāhmaṇo.* | Vô ưu, Phạm chí sống. | Bà-la-môn bước vô ưu. | Chuẩn hóa thuật ngữ 'brāhmaṇo' = 'Bà-la-môn' theo Hiến pháp v1.1.0-LOCKED, dịch sát động từ 'yāti' (bước đi) và giữ nguyên văn ẩn dụ Pāli ở Dhp 294–295 không tự diễn giải. |
| `dhp295:3` | *Veyagghapañcamaṁ hantvā,* | Giết hổ tướng thứ năm | Diệt đường hổ dữ thứ năm, | Hiệu đính đúng hình thái vṛddhi 'veyagghapañcamaṁ' theo ngữ văn Pāli và Chú giải Theravāda (vyagghapatha = con đường hiểm có hổ dữ thứ năm), loại bỏ từ 'tướng' không có trong Pāli. |
| `dhp296:1` | *Suppabuddhaṁ pabujjhanti,* | Ðệ tử Gotama, | Luôn khéo tỉnh thức an lành, | Khôi phục đúng thứ tự phân đoạn 1-1 Bilara ('Suppabuddhaṁ pabujjhanti' ở dòng 1, 'sadā gotamasāvakā' ở dòng 2), bảo toàn cấu trúc chủ ngữ đảo vị không hệ từ cho điệp khúc Dhp 296–301 và sửa ký tự ETH 'Ð'. |
| `dhp299:4` | *niccaṁ kāyagatā sati.* | Thường tưởng niệm sắc thân. | Thường hằng niệm hướng về thân. | Nguyên bản Pāli chỉ có 'kāyagatā sati' (niệm hướng về thân), không có 'rūpa' (sắc); loại bỏ chữ 'sắc' dư thừa ngoài nguyên bản. |
| `dhp302:4` | *Dukkhānupatitaddhagū;* | Trôi lăn luân hồi, khổ. | Khách lữ hành khổ bám theo; | Giữ nguyên hình ảnh ẩn dụ Pāli 'addhagū' (khách lữ hành) và 'dukkhānupatita' (khổ bám theo), không tự diễn giải thành 'luân hồi' trong chánh văn. |
| `dhp304:3` | *Asantettha na dissanti,* | Người ác dầu ở gần | Kẻ ác ngay đây chẳng lộ, | Khôi phục động từ phủ định thể thụ động 'na dissanti' (chẳng được thấy / chẳng hiển lộ) bị lược mất ở bản dịch cũ và diễn đạt rõ trạng từ 'ettha' (ngay đây). |
| `dhp305:2` | *eko caramatandito;* | Ðộc hành không buồn chán, | Độc hành không mệt mỏi; | Sửa ký tự ETH 'Ð' và dịch chính xác 'atandito' (không mệt mỏi/không giải đãi) thay vì 'không buồn chán'. |

### Dhp 306–319 — Phẩm 22: Phẩm Địa Ngục (*Nirayavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp306:0.3` | *Nirayavagga* | Phẩm Ðịa Ngục | Phẩm Địa Ngục | Sửa lỗi ký tự ETH (Ð, U+00D0) của bản số hóa cũ sang chữ Đ chuẩn tiếng Việt (U+0110) theo Hiến pháp v1.1.0-LOCKED. |
| `dhp306:0.4` | *Sundarīparibbājikāvatthu* | Chuyện nữ ngoại giáo Sundarī | Tích nữ du sĩ Sundarī | Dịch chuẩn thuật ngữ paribbājikā = nữ du sĩ (thống nhất với paribbājaka = du sĩ) và chuẩn hóa cấu trúc tiêu đề tích chuyện. |
| `dhp307:1` | *Kāsāvakaṇṭhā bahavo,* | Nhiều người khoác cà-sa, | Nhiều kẻ quấn cà-sa quanh cổ, | Phục hồi chính xác hình ảnh nguyên bản Pāli kāsāvakaṇṭhā (quấn mảnh vải cà-sa quanh cổ), biểu trưng cho hạng xuất gia sa đọa chỉ còn hình thức. |
| `dhp307:4` | *nirayaṁ te upapajjare.* | Phải sanh cõi Ðịa ngục. | Phải tái sinh vào cõi địa ngục. | Chuẩn hóa chính tả toàn dân 'sinh' (bỏ phương ngữ 'sanh'), sửa ký tự lỗi 'Ð' và chuyển tải đúng động từ upapajjare (tái sinh vào). |
| `dhp308:2` | *tatto aggisikhūpamo;* | Cháy đỏ như than hồng, | Nung đỏ rực như ngọn lửa; | Hiệu đính sát từ nguyên Pāli tatto aggisikhūpamo (nung nóng đỏ như ngọn lửa/lưỡi lửa, không phải 'than hồng'). |
| `dhp308:4` | *raṭṭhapiṇḍamasaññato.* | Ăn đồ ăn quốc độ. | Thọ dụng vật thực của quốc dân. | Diễn đạt sáng nghĩa, trang nghiêm cụm 'raṭṭhapiṇḍa' (vật thực nhân dân trong nước cúng dường) và kết nối mạch lạc với chủ ngữ kép 'kẻ phá giới, không thu thúc' ở dòng 308:3. |
| `dhp310:2` | *Bhītassa bhītāya ratī ca thokikā;* | Bị hoảng sợ, ít vui. | Cả hai cùng sợ hãi, vui ngắn ngủi; | Phục hồi sắc thái đối ứng nam–nữ của cụm Pāli bhītassa bhītāya (người đàn ông sợ hãi cùng người đàn bà sợ hãi). |
| `dhp311:0` | *Dubbacabhikkhuvatthu* | Chuyện Tỳ-kheo đa ngôn | Tích vị Tỷ-kheo khó dạy | Hiệu đính nghĩa từ dubbaca (du + vaca = khó nói, khó khuyên dạy, bướng bỉnh, không phải 'đa ngôn') và thống nhất chính tả Tỷ-kheo. |
| `dhp311:1` | *Kuso yathā duggahito,* | Như cỏ sa vụng nắm, | Cỏ kusa nếu nắm vụng về, | Khôi phục danh từ thực vật Pāli kuso (cỏ kusa — loài cỏ lá sắc bén) thay vì 'cỏ sa' dễ gây tối nghĩa. |
| `dhp315:5` | *Khaṇātītā hi socanti,* | Sát na chớ buông lung. | Lỡ thời cơ, sầu khổ, | Sửa lỗi số hóa nghiêm trọng ở bản cũ lặp lại câu 4 làm mất hoàn toàn nội dung nguyên bản Pāli 'Khaṇātītā hi socanti' (kẻ để lỡ thời cơ phải sầu khổ). |
| `dhp316:3` | *Micchādiṭṭhisamādānā,* | Do chấp nhận tà kiến, | Vì ôm giữ tà kiến, | Thể hiện đúng sắc thái chủ động của 'samādāna' (ôm giữ, chấp trì) thay vì 'chấp nhận' mang tính bị động; đồng bộ cho Dhp 316–318 và đối xứng với 'thọ trì chánh kiến' ở Dhp 319:3. |

### Dhp 320–333 — Phẩm 23: Phẩm Voi (*Nāgavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp320:0.4` | *Attadantavatthu* | ự tích bậc Đạo Sư | Tích Bậc Tự Điều Phục | Sửa lỗi số hóa mất ký tự đầu ('ự tích') và dịch sát nhan đề nguyên bản Pāli Attadantavatthu. |
| `dhp321:1` | *Dantaṁ nayanti samitiṁ,* | Voi luyện, đưa dự hội, | Thú đã thuần, đưa ra hội chúng, | Bảo toàn phép điệp từ nguyên bản Pāli 'dantaṁ ... dantaṁ ... danto' (cá thể thú đã thuần ở dòng 1–2, không tách thành voi và ngựa, chuyển sang bậc đã thuần ở dòng 3). |
| `dhp322:2` | *ājānīyā ca sindhavā;* | Thuần chủng loài ngựa xinh. | Và tuấn mã thuần chủng xứ Sindhu; | Hiệu đính lỗi dịch địa danh cổ 'sindhavā' (giống tuấn mã xứ Sindhu) thành 'ngựa xinh', giữ chính tả Pāli chuẩn quốc tế 'Sindhu' theo Hiến pháp v1.1.0-LOCKED. |
| `dhp323:2` | *gaccheyya agataṁ disaṁ;* | Ðưa người đến Niết bàn, | Mà đi tới phương chưa từng đến; | Giữ đúng hình ảnh ẩn dụ nguyên bản Pāli 'agataṁ disaṁ' (phương trời/cõi chưa từng đi tới) thay vì chú giải thẳng thành Niết-bàn, đồng thời sửa lỗi ký tự 'Ð'. |
| `dhp326:2` | *Yenicchakaṁ yatthakāmaṁ yathāsukhaṁ;* | Chạy theo ái, dục, lạc. | Theo ý muốn, tùy nơi thích, thỏa lòng; | Dịch sát 3 trạng từ Pāli yenicchakaṁ yatthakāmaṁ yathāsukhaṁ thay vì danh từ hóa thành 'ái, dục, lạc'. |
| `dhp329:3` | *Rājāva raṭṭhaṁ vijitaṁ pahāya,* | Như vua bỏ nước bại | Như đức vua từ bỏ nước đã chinh phục, | Hiệu đính nghĩa từ raṭṭhaṁ vijitaṁ (quốc độ/vương quốc đã chinh phục được hoặc đang trị vì, không phải 'nước bại'). |
| `dhp329:4` | *Eko care mātaṅgaraññeva nāgo.* | Hãy sống riêng cô độc, Như voi sống rừng voi. | Hãy độc hành như voi chúa trong rừng vắng. | Hiệu đính phép sandhi Pāli 'mātaṅgaraññeva' (= mātaṅgo + araññe + va: voi chúa trong rừng vắng, đồng vị với 'nāgo') thay vì hiểu nhầm thành 'rừng voi'; áp dụng đồng bộ cho dhp330:4. |

### Dhp 334–359 — Phẩm 24: Phẩm Khát Ái (*Taṇhāvagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp334:0.3` | *Taṇhāvagga* | Phẩm Tham Ái | Phẩm Khát Ái | Chuẩn hóa tên phẩm Taṇhāvagga theo thuật ngữ khóa cứng taṇhā = khát ái (nguyên nghĩa cơn khát). |
| `dhp334:2` | *Taṇhā vaḍḍhati māluvā viya;* | Ái tăng như dây leo. | Khát ái lớn lên như dây māluvā; | Giữ thuật ngữ khóa cứng 'khát ái' (taṇhā), bảo toàn động tính của 'vaḍḍhati' (lớn lên) và tên loài dây leo ký sinh đặc thù 'māluvā'. |
| `dhp337:1` | *Taṁ vo vadāmi bhaddaṁ vo,* | Ðây điều lành Ta dạy, | Điều này Ta nói, chúc lành các vị, | Phân tách chính xác hai mệnh đề Pāli độc lập 'Taṁ vo vadāmi' (Điều này Ta nói) và công thức chúc phúc 'bhaddaṁ vo' (chúc lành các vị), đồng thời sửa lỗi ký tự ETH 'Ð'. |
| `dhp337:4` | *usīratthova bīraṇaṁ;* | Như nhổ gốc cỏ bi. | Như tìm rễ usīra đào cỏ bīraṇa; | Phục hồi đầy đủ hình ảnh nguyên bản Pāli usīratthova bīraṇaṁ (như người tìm rễ thơm usīra đào bật cỏ bīraṇa). |
| `dhp339:3` | *Mahāvahanti duddiṭṭhiṁ,* | Các tư tưởng tham ái. | Kẻ tà kiến ấy bị cuốn trôi đi, | Khôi phục đúng đối xứng phân đoạn Bilara 1-1 cho 'Mahāvahanti duddiṭṭhiṁ' tại dòng 3 và tác nhân 'saṅkappā rāganissitā' (tư duy nương tựa tham dục) tại dòng 4. |
| `dhp340:2` | *latā uppajja tiṭṭhati;* | Như giây leo mọc tràn, | Dây leo mọc lên rồi bám trụ; | Sửa lỗi chính tả 'giây leo' thành 'dây leo' và dịch sát uppajja tiṭṭhati (mọc lên rồi bám trụ). |
| `dhp341:1` | *Saritāni sinehitāni ca,* | Người đời nhớ ái dục, | Vừa tuôn chảy, vừa thấm đượm ái luyến, | Hiệu đính từ căn saritāni (tuôn chảy qua các căn, cùng gốc sarita) thay vì dịch nhầm sang nghĩa 'nhớ'. |
| `dhp343:3` | *Tasmā tasiṇaṁ vinodaye,* | Do vậy vị tỷ kheo, Mong cầu mình ly tham | Do vậy, hãy xua tan cơn khát ái, | Bám sát nguyên bản Mahāsaṅgīti Bilara (Tasmā tasiṇaṁ vinodaye / Ākaṅkhanta virāgamattano) không có chữ 'bhikkhu' như dị bản cũ. |
| `dhp345:2` | *Yadāyasaṁ dārujapabbajañca;* | Sắt, cây, gai trói buộc | Thứ làm bằng sắt, gỗ hay dây cỏ; | Hiệu đính nghĩa từ pabbaja (dây bện bằng cỏ/lau, không phải 'gai'). |
| `dhp346:2` | *Ohārinaṁ sithilaṁ duppamuñcaṁ;* | Trì kéo xuống, lún xuống, Nhưng thật sự khó thoát. | Kéo chìm xuống, tuy lỏng mà khó thoát; | Phục hồi nghịch lý tinh tế của nguyên bản Pāli 'sithilaṁ duppamuñcaṁ' (dù mềm lỏng nhưng lại cực khó gỡ thoát). |
| `dhp348:4` | *Na punaṁ jātijaraṁ upehisi.* | Chớ vướng tại sanh già. | Sẽ chẳng còn đến vòng sinh già. | Hiệu đính thể tương lai khẳng định 'na punaṁ jātijaraṁ upehisi' (sẽ không còn đi đến sinh và già nữa) thay cho thể mệnh lệnh, đồng thời sửa 'sanh' thành 'sinh'. |
| `dhp355:4` | *hanti aññeva attanaṁ.* | Hại mình và hại người. | Hủy hoại chính mình như hại kẻ khác. | Hiệu đính phép sandhi so sánh 'aññeva' (= aññe + iva: như đối với kẻ khác, xác nhận bởi Chú giải Dhp-a 'aññe viya attānaṁ hanti') thay vì gộp thành liên từ 'và'. |
| `dhp356:2` | *rāgadosā ayaṁ pajā;* | Tham làm hại người đời. | Tham dục làm hại người đời; | Giữ rạch ròi 'rāga' (tham dục) tách biệt khỏi 'taṇhā' (khát ái / tham ái) ngay trong Phẩm Khát Ái và tạo thế đối xứng 6 chữ với Sân hận, Si mê, Dục vọng ở Dhp 357–359. |

### Dhp 360–382 — Phẩm 25: Phẩm Tỷ-kheo (*Bhikkhuvagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp360:0.3` | *Bhikkhuvagga* | Phẩm Tỳ-kheo | Phẩm Tỷ-kheo | Thống nhất chính tả khóa cứng 'Tỷ-kheo' (thay vì 'Tỳ-kheo') theo Hiến pháp v1.1.0-LOCKED. |
| `dhp361:4` | *sādhu sabbattha saṁvaro;* | Lành thay, phòng tất cả. | lành thay, thu thúc mọi nơi; | Bản cũ lược mất chữ 'hộ' thành 'phòng tất cả'; bản mới thống nhất thuật ngữ 'thu thúc' cho Pāli saṁvara và diễn đạt trọn vẹn sabbattha (khắp mọi nơi). |
| `dhp362:0` | *Haṁsaghātakabhikkhuvatthu* | Chuyện vị Tỳ-kheo giết hạc | Tích vị Tỷ-kheo giết ngỗng trời | Danh từ Pāli haṁsa là ngỗng trời/thiên nga (không phải chim hạc); chuẩn hóa tiêu đề tích chuyện và chính tả 'Tỷ-kheo'. |
| `dhp362:2` | *Vācāsaṁyato saṁyatuttamo;* | Chế ngự lời và đầu, | chế ngự lời, chế ngự tối thượng; | Dịch trực tiếp nguyên bản Pāli saṁyatuttamo (saṁyata + uttama = chế ngự tối thượng), tránh diễn giải theo chú giải (uttama = đầu) làm lệch nghĩa mặt chữ Pāli. |
| `dhp362:3` | *Ajjhattarato samāhito,* | Vui thích nội thiền định, | Vui thích nội tâm, lòng định tĩnh, | Tách rõ hai vị ngữ Pāli 'ajjhattarato' (vui thích nội tâm) và 'samāhito' (lòng định tĩnh), tránh lặp chữ 'tâm' và không gộp thành 'nội thiền định'. |
| `dhp362:4` | *Eko santusito tamāhu bhikkhuṁ.* | Ðộc thân, biết vừa đủ, Thật xứng gọi tỳ-kheo. | độc cư, biết đủ, ấy gọi Tỷ-kheo. | Khắc phục ký tự lỗi ETH 'Ð', chuẩn hóa 'Tỷ-kheo', dịch chính xác 'eko' là 'độc cư' và giữ đủ đại từ 'taṁ' cùng động từ 'āhu' ('ấy gọi Tỷ-kheo'). |
| `dhp363:2` | *mantabhāṇī anuddhato;* | Vừa lời, không cống cao, | nói có trí, không trạo cử; | Nguyên bản Mahāsaṅgīti đọc là mantabhāṇī (nói lời có trí tuệ, khác dị bản mattabhāṇī = vừa lời) và anuddhato (không trạo cử, không bốc đồng). |
| `dhp364:4` | *saddhammā na parihāyati.* | Không rời bỏ chánh Pháp. | không thoái thất Chánh pháp. | Động từ Pāli na parihāyati mang nghĩa nội động là không bị rơi khỏi/không thoái thất, sát nghĩa hơn 'không rời bỏ'. |
| `dhp365:0` | *Vipakkhasevakabhikkhuvatthu* | Chuyện 2 Tỳ-kheo đối nghịch | Tích vị Tỷ-kheo theo phe đối nghịch | Hiệu đính nhan đề từ nguyên Pāli Vipakkhasevakabhikkhuvatthu (một vị Tỷ-kheo thân cận phe đối nghịch của Devadatta, không phải hai vị Tỷ-kheo đối nghịch nhau). |
| `dhp367:1` | *Sabbaso nāmarūpasmiṁ,* | Hoàn toàn, đối danh sắc, | Về mọi phương diện danh sắc, | Diễn đạt tự nhiên trạng từ 'sabbaso' (về mọi phương diện) gắn với 'nāmarūpasmiṁ', tránh cú pháp ngắt phẩy gượng ép của bản cũ. |
| `dhp367:3` | *Asatā ca na socati,* | Không chấp, không sầu não. | Không sầu vì điều không có, | Hiệu đính lỗi dịch nghĩa từ asatā (từ cái không tồn tại/không còn nữa); bản cũ dịch là 'không chấp' không tương ứng với ngữ căn Pāli. |
| `dhp368:1` | *Mettāvihārī yo bhikkhu,* | Tỳ-kheo trú Từ Bi, | Vị Tỷ-kheo trú tâm từ, | Nguyên bản Pāli chỉ có mettāvihārī (trú tâm từ), không có từ karuṇā (bi); lược bỏ phần thêm ý để trung thực tuyệt đối với Pāli. |
| `dhp368:4` | *saṅkhārūpasamaṁ sukhaṁ.* | Các hạnh an tịnh lạc. | các hành vắng lặng, an lạc. | Sửa lỗi chính tả/số hóa 'Các hạnh' thành thuật ngữ khóa cứng 'các hành' (saṅkhārā) và chuyển dịch tự nhiên cụm saṅkhārūpasamaṁ sukhaṁ. |
| `dhp369:1` | *Siñca bhikkhu imaṁ nāvaṁ,* | Tỳ-kheo, tát thuyền này, | Tỷ-kheo, tát cạn thuyền này, | Chuẩn hóa chính tả 'Tỷ-kheo' và làm sáng rõ nghĩa động từ 'siñca' (tát cạn nước đọng khỏi thuyền) để tránh tối nghĩa trong tiếng Việt hiện đại, đồng thời giữ nguyên đại từ 'imaṁ' ('này'). |
| `dhp370:2` | *pañca cuttari bhāvaye;* | Tu tập năm tối thượng, | và tu tập thêm năm nữa; | Trạng từ Pāli uttari trong pañca c’uttari bhāvaye có nghĩa là 'thêm nữa/hơn nữa', không phải 'tối thượng'. |
| `dhp371:3` | *Mā lohaguḷaṁ gilī pamatto,* | Phóng dật, nuốt sắt nóng | Chớ phóng dật mà nuốt hòn sắt, | Bảo toàn cấu trúc cấm chỉ 'mā ... gilī' ('chớ ... nuốt'), dịch đúng danh từ 'lohaguḷaṁ' (hòn sắt) mà không tự thêm tính từ chú giải 'nóng' vốn không có trong mặt chữ Pāli. |
| `dhp371:4` | *Mā kandi “dukkhamidan”ti dayhamāno.* | Bị đốt, chớ than khổ! | chớ kêu “Khổ thay!” khi bị thiêu đốt. | Chuyển tải chính xác sắc thái kêu khóc của 'kandi', trích dẫn trực tiếp '“dukkhamidan”ti' và dịch 'dayhamāno' là 'khi bị thiêu đốt' chuẩn sắc thái cháy bỏng. |
| `dhp372:4` | *sa ve nibbānasantike.* | Nhất định gần Niết-bàn. | thật ở gần Niết-bàn. | Dịch chuẩn xác tiểu từ nhấn mạnh ve trong sa ve nibbānasantike là 'thật ở gần Niết-bàn' thay vì 'nhất định'. |
| `dhp373:3` | *Amānusī rati hoti,* | Thọ hưởng vui siêu nhân, | Hưởng niềm vui siêu phàm, | Thay 'siêu nhân' (dễ mang nghĩa thông tục 'siêu anh hùng' trong tiếng Việt hiện đại) bằng 'siêu phàm', giữ đúng sắc thái trang nghiêm của 'amānusī rati'. |
| `dhp373:4` | *sammā dhammaṁ vipassato.* | Tịnh quán theo chánh pháp. | chân chánh quán chiếu Pháp. | Trạng từ sammā bổ nghĩa trực tiếp cho phân từ vipassato (chân chánh quán chiếu Pháp), không ghép với dhammaṁ thành 'chánh pháp'. |
| `dhp374:2` | *khandhānaṁ udayabbayaṁ;* | Sự sanh diệt các uẩn, | sự sinh diệt của các uẩn; | Chuẩn hóa chính tả toàn dân hiện đại 'sinh diệt' (thay 'sanh diệt') theo Hiến pháp v1.1.0-LOCKED. |
| `dhp374:3` | *Labhatī pītipāmojjaṁ,* | Ðược hoan hỷ, hân hoan, | Được niềm hỷ và hân hoan, | Sửa ký tự lỗi ETH 'Ð', bỏ lỗi lặp từ tố 'hoan' sát nhau, đồng thời phân biệt chính xác hợp từ 'pītipāmojjaṁ' ('pīti' = niềm hỷ + 'pāmojja' = hân hoan) mà không thêm 'lạc' ('sukha'). |
| `dhp374:4` | *amataṁ taṁ vijānataṁ.* | Chỉ bậc bất tử biết. | ấy là Bất tử cho người liễu tri. | Hiệu đính lỗi ngữ pháp trọng yếu: 'amataṁ taṁ' = ấy là Bất tử; 'vijānataṁ' = sở hữu/chỉ định cách số nhiều (cho những người liễu tri), không phải chủ ngữ 'chỉ bậc bất tử biết'. |
| `dhp377:1` | *Vassikā viya pupphāni,* | Như hoa Vassika, | Như cây nhài trút bỏ | Dịch nghĩa danh từ thực vật 'vassikā' thành 'cây nhài' thay vì phiên âm, đồng thời tránh lặp chữ 'hoa' với dòng 2 ('những đóa hoa đã úa tàn'). |
| `dhp378:3` | *Vantalokāmiso bhikkhu,* | Tỳ-kheo bỏ thế vật, | Tỷ-kheo nhả mồi thế gian, | Bảo toàn trọn vẹn hình ảnh ẩn dụ mạnh mẽ vantalokāmiso (đã khạc nhả miếng mồi của thế gian) trong nguyên bản Pāli. |
| `dhp379:0` | *Naṅgalakulattheravatthu* | Chuyện Trưởng lão Naṇgalakūṭa | Tích Trưởng lão Naṅgalakula | Sửa lỗi sai chính tả nhân danh Pāli 'Naṇgalakūṭa' trong bản cũ, khôi phục đúng nguyên bản Mahāsaṅgīti là Naṅgalakula. |
| `dhp379:4` | *sukhaṁ bhikkhu vihāhisi.* | Chánh niệm trú an lạc. | Tỷ-kheo, sẽ sống an lạc. | Giữ đúng hô cách 'bhikkhu' đi với động từ tương lai ngôi 2 số ít 'vihāhisi' (sẽ sống) theo đúng phân đoạn Bilara. |
| `dhp380:2` | *ko hi nātho paro siyā;* | (dị bản) | còn ai khác để nương nhờ? | Khôi phục đầy đủ dòng kệ ko hi nātho paro siyā; bị khuyết và thay bằng ghi chú '(dị bản)' trong bản số hóa tham chiếu. |
| `dhp381:1` | *Pāmojjabahulo bhikkhu,* | Tỳ-kheo nhiều hân hoan, | Tỷ-kheo dồi dào hân hoan, | Chuẩn hóa chính tả 'Tỷ-kheo' và thống nhất dịch 'pāmojjabahulo' là 'dồi dào hân hoan' xuyên suốt với dhp376:5. |
| `dhp382:5` | *Bhikkhuvaggo pañcavīsatimo.* | Hết phẩm Tỳ-kheo | Hết Phẩm Tỷ-kheo, phẩm thứ hai mươi lăm. | Chuẩn hóa chính tả 'Tỷ-kheo' và dịch đầy đủ số thứ tự pañcavīsatimo (thứ hai mươi lăm) của nguyên bản Pāli. |

### Dhp 383–423 — Phẩm 26: Phẩm Bà-la-môn (*Brāhmaṇavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `dhp383:1` | *Chinda sotaṁ parakkamma,* | Hỡi này Bà-la-môn, Hãy tinh tấn đoạn lòng, | Ra sức cắt dòng chảy, | Sửa lỗi từ nguyên/số hóa 'đoạn lòng' thành 'cắt dòng chảy' đúng nghĩa Pāli 'Chinda sotaṁ' (cắt đứt dòng chảy ái dục) và trả hô cách 'brāhmaṇa' về đúng dòng 2 theo khóa Bilara 1-1. |
| `dhp383:4` | *akataññūsi brāhmaṇa.* | Ngươi là bậc vô vi. | Là bậc biết Vô vi, Bà-la-môn. | Phục hồi đầy đủ ngữ căn 'akataññūsi' (bậc biết pháp Vô vi + hệ từ 'asi'), giữ trọn phép chơi chữ Pāli, hô ngữ 'Bà-la-môn' và tránh lặp chữ 'Biết' với dhp383:3. |
| `dhp384:2` | *pāragū hoti brāhmaṇo;* | Ðến được bờ bên kia. | Bà-la-môn đến bờ kia; | Sửa lỗi ký tự ETH 'Ð' (U+00D0) của bản số hóa cũ sang 'Đ' chuẩn UTF-8 (U+0110) và khớp chủ ngữ 'brāhmaṇo' ngay trên dòng 2. |
| `dhp384:4` | *atthaṁ gacchanti jānato.* | Mọi kiết sử dứt sạch. | Chấm dứt nơi vị liễu tri. | Khớp phân đoạn 1-1 với 'atthaṁ gacchanti jānato.' và dịch chuẩn phân từ 'jānato' là 'vị liễu tri' thay vì trộn lẫn với danh từ 'paṇḍita' (bậc trí). |
| `dhp385:3` | *Vītaddaraṁ visaṁyuttaṁ,* | Lìa khổ, không trói buộc | Lìa âu lo, thoát buộc, | Phân biệt từ nguyên 'vītaddaraṁ' (lìa âu lo, bức bối — vigatadaratha) với 'dukkha' (khổ đau) và bảo đảm nhạc tính bằng–trắc. |
| `dhp385:4` | *tamahaṁ brūmi brāhmaṇaṁ.* | Ta gọi Bà-la-môn. | Ta gọi người ấy là Bà-la-môn. | Phục hồi đầy đủ đại từ chỉ định 'taṁ' ('người ấy') và hệ từ 'là' trong toàn bộ 33 lần xuất hiện điệp khúc 'tamahaṁ brūmi brāhmaṇaṁ.' ở Phẩm 26, chấm dứt tình trạng câu cụt và mơ hồ cú pháp. |
| `dhp386:3` | *Uttamatthamanuppattaṁ,* | Ðạt được đích tối thượng, | Đạt mục đích tối thượng, | Sửa lỗi ký tự ETH 'Ð' (U+00D0) sang 'Đ' (U+0110) và diễn đạt gọn sáng, thống nhất với dhp403:3. |
| `dhp387:4` | *jhāyī tapati brāhmaṇo;* | Thiền định sáng Phạm chí. | Bà-la-môn sáng thiền định; | Thống nhất dịch 'brāhmaṇo' là 'Bà-la-môn' xuyên suốt toàn phẩm theo Hiến pháp, không xen lẫn 'Phạm chí'. |
| `dhp388:0` | *Aññatarabrāhmaṇapabbajitavatthu* | Chuyện một người xuất gia | Tích một vị Bà-la-môn xuất gia | Bổ sung thành tố 'brāhmaṇa' bị lược sót trong bản cũ từ nguyên bản 'Aññatarabrāhmaṇapabbajitavatthu'. |
| `dhp388:1` | *Bāhitapāpoti brāhmaṇo,* | Dứt ác gọi Phạm chí, | Dứt ác, gọi Bà-la-môn, | Thống nhất thuật ngữ 'Bà-la-môn' cho 'brāhmaṇo' thay vì 'Phạm chí', giữ rõ phép chiết tự dân gian Pāli 'bāhita-pāpo' với 'brāhmaṇo'. |
| `dhp389:2` | *nāssa muñcetha brāhmaṇo;* | Phạm chí chớ đập lại! | Bà-la-môn chớ trút giận; | Hiệu đính đúng ngữ căn thành ngữ 'nāssa muñcetha' (√muc = trút cơn giận lên kẻ đánh mình theo Dhp-a, không phải đánh trả vật lý) và thống nhất thuật ngữ 'Bà-la-môn'. |
| `dhp389:4` | *tato dhī yassa muñcati.* | Đập trả lại xấu hơn! | Đáng chê hơn kẻ trút giận. | Đồng bộ hiệu đính ngữ căn 'muñcati' ('trút giận') và sắc thái khiển trách mạnh của thán từ 'dhī' ('Đáng chê / Đáng chê hơn') ở cả dhp389:3–4. |
| `dhp390:1` | *Na brāhmaṇassetadakiñci seyyo,* | Đối vị Bà-la-môn, Đây không lợi ích nhỏ. | Với Bà-la-môn, chẳng gì hơn, | Dịch chuẩn cấu trúc phủ định kép 'Na ... akiñci seyyo' (không gì tốt đẹp/thù thắng hơn) và tách đúng phân đoạn 1-1. |
| `dhp392:2` | *sammāsambuddhadesitaṁ;* | Bậc Chánh Giác thuyết giảng, | Bậc Chánh Đẳng Giác dạy; | Khóa chuẩn thuật ngữ 'sammāsambuddha' là 'Chánh Đẳng Giác' theo Hiến pháp v1.1.0-LOCKED thay vì rút gọn 'Chánh Giác'. |
| `dhp392:3` | *Sakkaccaṁ taṁ namasseyya,* | Hãy kính lễ vị ấy, | Hãy cung kính lễ vị ấy, | Bảo toàn trọn vẹn cả ba thành tố Pāli 'sakkaccaṁ' (cung kính), 'taṁ' (vị ấy) và 'namasseyya' (hãy lễ) trên đúng phân đoạn Bilara. |
| `dhp393:0` | *Jaṭilabrāhmaṇavatthu* | Chuyện Bà-la-môn Jātila | Tích Bà-la-môn Jaṭila | Sửa lỗi chính tả dấu phụ Pāli từ 'Jātila' (sai trường âm ā, thiếu chấm dưới ṭ) về nguyên bản 'Jaṭila'. |
| `dhp393:2` | *na jaccā hoti brāhmaṇo;* | Không chủng tộc, thọ sanh, | Không do sinh là Bà-la-môn; | Chuẩn hóa chính tả 'sinh' (bỏ 'sanh'), giữ đủ động từ 'hoti' ('là') và tránh lỗi tách từ 'sinh thành'. |
| `dhp393:4` | *so sucī so ca brāhmaṇo.* | Mới gọi Bà-la-môn. | Vị ấy thanh tịnh, chính Bà-la-môn. | Bảo toàn cấu trúc khẳng định song song 'so sucī so ca brāhmaṇo' và loại trừ cách đọc nhầm cuối câu thành hô ngữ. |
| `dhp394:2` | *kiṁ te ajinasāṭiyā;* | Bện tóc với da dê, | Ích gì chiếc áo da nai; | Sửa lỗi từ vựng 'ajinasāṭiyā' là áo da linh dương/da nai đen (không phải 'da dê') và giữ nguyên phép điệp vấn 'kiṁ te... kiṁ te...'. |
| `dhp396:3` | *Bhovādi nāma so hoti,* | Chỉ được gọi tên suông | Chỉ mang danh kẻ gọi “này ông”, | Hiệu đính đúng sắc thái từ nguyên của 'Bhovādi nāma so hoti' (chỉ mang danh kẻ hay mở miệng hô 'Bho!' — 'này ông!' theo thói kiêu hãnh giai cấp). |
| `dhp397:0` | *Uggasenaseṭṭhiputtavatthu* | Chuyện con trai Trưởng giả Uggasena | Tích Uggasena, con nhà trưởng giả | Hiệu đính cấu trúc hợp từ đồng vị (kammadhāraya) 'Uggasenaseṭṭhiputtavatthu': Uggasena là tên chính người con nhà trưởng giả, không phải tên người cha. |
| `dhp400:1` | *Akkodhanaṁ vatavantaṁ,* | Không hận, hết bổn phận, | Không giận, giữ hạnh nguyện, | Sửa nghĩa từ 'vatavantaṁ' là người giữ gìn hạnh nguyện/phạm hạnh (observant of religious duties), không phải 'hết bổn phận'. |
| `dhp402:1` | *Yo dukkhassa pajānāti,* | Ai tự trên đời này, Giác khổ, diệt trừ khổ, | Ai biết rõ khổ mình, | Phối hợp với dhp402:2 ('Đoạn tận ngay đời này;') để thể hiện chính xác sở hữu cách 'attano dukkhassa' (sự đoạn tận khổ đau của chính mình) và tránh cách hiểu sai 'tự diệt'. |
| `dhp403:0` | *Khemābhikkhunīvatthu* | Chuyện Tỳ-kheo-ni Khemā | Tích Tỷ-kheo-ni Khemā | Thống nhất chính tả khóa cứng 'Tỷ-kheo' (thay vì 'Tỳ-kheo') theo Hiến pháp v1.1.0-LOCKED. |
| `dhp404:3` | *Anokasārimappicchaṁ,* | Sống độc thân, ít dục, | Không trú xứ, ít muốn, | Hiệu đính sát từ nguyên 'anokasāriṁ' (du hành không chỗ ở cố định / không trú xứ), tránh hiểu hẹp thành 'sống độc thân'. |
| `dhp405:1` | *Nidhāya daṇḍaṁ bhūtesu,* | Bỏ trượng, đối chúng sanh, | Bỏ gậy với chúng sinh, | Chuẩn hóa chính tả toàn dân 'chúng sinh' (bỏ phương ngữ 'chúng sanh'). |
| `dhp407:2` | *māno makkho ca pātito;* | Không mạn không ganh tị, | Mạn, khinh bạc rơi rụng; | Hiệu đính đúng nghĩa 'makkha' (khinh bạc, phủ nhận công đức người khác) khác với 'issā' (ganh tị), đồng thời giữ động từ 'pātito' (rơi rụng). |
| `dhp409:0` | *Aññatarattheravatthu* | Chuyện một vị Tỳ-kheo | Tích một vị Trưởng lão | Dịch sát nguyên bản Pāli 'Aññatarattheravatthu' ('thera' = Trưởng lão) và chuẩn hóa chính tả. |
| `dhp412:3` | *Asokaṁ virajaṁ suddhaṁ,* | Không sầu, sạch không bụi | Không sầu, không bụi, sạch, | Bảo toàn đủ ba tính từ Pāli 'asokaṁ' (không sầu), 'virajaṁ' (không bụi trần), 'suddhaṁ' (thanh tịnh/sạch). |
| `dhp416:5.1` | *Yodha taṇhaṁ pahantvāna,* | (dị bản) | Ai ở đời bỏ ái, | Khôi phục bản dịch đầy đủ 4 dòng kệ (dhp416:5.1–8) thuộc Tích Trưởng lão Jotika thay vì để ký hiệu lược bỏ '(dị bản)' như bản số hóa cũ. |
| `dhp418:2` | *sītibhūtaṁ nirūpadhiṁ;* | Mát lạnh, diệt sanh y | Mát lạnh, hết sinh y; | Chuẩn hóa chính tả 'sinh y' (bỏ 'sanh y') theo Hiến pháp v1.1.0-LOCKED. |
| `dhp420:1` | *Yassa gatiṁ na jānanti,* | Với ai, loài trời, người Cùng với Càn-thát-bà, | Nẻo đi vị ấy chẳng ai hay, | Khớp đúng phân đoạn 1-1 Bilara với 'Yassa gatiṁ na jānanti,' đồng thời tránh đảo ngược chủ ngữ và phối hợp tự nhiên với dhp420:2 ('Cả trời, Càn-thát-bà và người;'). |
| `dhp420:3` | *Khīṇāsavaṁ arahantaṁ,* | Lậu tận bậc La-hán. | Bậc A-la-hán lậu tận, | Chuẩn hóa đầy đủ thuật ngữ khóa cứng 'bậc A-la-hán' (có đủ chữ A và gạch nối) cho 'arahantaṁ'. |
| `dhp422:0` | *Aṅgulimālattheravatthu* | Chuyện Trưởng lão Angulimāla | Tích Trưởng lão Aṅgulimāla | Khôi phục dấu phụ Pāli chuẩn quốc tế 'Aṅgulimāla' (chấm trên 'ṅ') bị thiếu trong bản cũ. |
| `dhp422:3` | *Anejaṁ nhātakaṁ buddhaṁ,* | Bậc tẩy sạch, giác ngộ, | Bất động, tẩy tịnh, giác ngộ, | Bảo toàn đủ ba phẩm tính 'anejaṁ' (bất động), 'nhātakaṁ' (tẩy tịnh) và 'buddhaṁ' (giác ngộ) trên đúng dòng 3 ở văn phong trang nghiêm. |
| `dhp423:8` | *Ettāvatā sabbapaṭhame yamakavagge cuddasa vatthūni, appamādavagge nava, cittavagge nava, pup...* |  | Như vậy, ở Phẩm Song Yếu đầu tiên có mười bốn tích chuyện, Phẩm Không Phóng Dật chín, Phẩm Tâm chín, Phẩm Hoa mười hai, Ph... | Bổ sung trọn vẹn đoạn văn tổng kết 305 tích chuyện (vatthu) trong nguyên bản Mahāsaṅgīti Bilara bị bỏ trống hoàn toàn ở bản điện tử cũ, khớp 100% tên 26 phẩm. |
| `dhp423:53` | *Gāthāsatāni cattāri,* |  | Gồm bốn trăm bài kệ, | Bổ sung trọn vẹn hệ thống kệ tóm tắt 423 bài kệ bị bỏ trống ở bản điện tử cũ và tinh chỉnh nhịp kệ phối hợp với dhp423:54 ('Cùng hai mươi ba bài nữa;') đúng vị trí liên từ 'ca'. |
