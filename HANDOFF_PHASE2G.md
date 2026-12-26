# HỒ SƠ KHÓA SỔ PHIÊN 2F (KHỞI ĐỘNG PHẨM 3 PHẨM PĀTHIKA *PĀTHIKAVAGGA* — TRỌN `DN 24`–`DN 28`) — BÀN GIAO PHIÊN 2G (`HANDOFF_PHASE2G.md`)

- **Ngày khóa sổ Phiên 2F:** `2026-12-21`
- **Phiên thực hiện Phiên 2F:** `conversation://24d76d1a-52dc-4e04-afe6-42bfdad9379f`
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Giai đoạn 2 — Phiên 2F (`DN 24`–`DN 28`, `13` lô nguyên tử, `1.892` phân đoạn):** **HOÀN TẤT KIỂM ĐỊNH 100%** (`13/13` lô `AUDITED`, `39/39` Subagent `0%` nén ngữ cảnh, `0` lỗi cứng Gate 1 & Gate 2, khớp khóa Bilara 1–1 tuyệt đối `1.892/1.892` đoạn, cân bằng ngoặc kép/đơn `diff=0/0` trên cả `5` bài `DN 24`–`DN 28`, `0` ngoặc thẳng, `0` lỗi Hiến pháp/vệ sinh bản giao).

---

## 1. Bảng Khóa Sổ Chi Tiết Phiên 2F (`DN 24`–`DN 28` — Đã Kiểm Chứng Đọc Ngược 100%)

| Lô | Phạm vi kinh | Số đoạn | Trạng thái | Subagent `0%` Compact | R1-BLIND (`H/M/L`) | T2 Phán quyết (`A/M/R`) | Chú thích ngữ văn | Gate 2 (Cứng/Mềm) | SHA-256 (12 ký tự) |
|---|---|---:|---|---|---|---|---:|---|---|
| `dn24_b01` | DN 24 phần 1/4 (`dn24:0.1`..`1.10.11`) | 143 | `AUDITED` | 3/3 PASS | 44 (`6H/29M/9L`) | 44 (`11A/11M/22R`) | 10 | `0 / 0` | `0fe51484fffd` |
| `dn24_b02` | DN 24 phần 2/4 (`dn24:1.11.0`..`1.22.11`) | 181 | `AUDITED` | 3/3 PASS | 12 (`0H/4M/8L`) | 12 (`10A/1M/1R`) | 10 | `0 / 0` | `e653cfe03c62` |
| `dn24_b03` | DN 24 phần 3/4 (`dn24:2.1.1`..`2.13.12`) | 128 | `AUDITED` | 3/3 PASS | 36 (`4H/19M/13L`) | 36 (`24A/1M/11R`) | 10 | `0 / 0` | `969de5729cef` |
| `dn24_b04` | DN 24 phần 4/4 (`dn24:2.14.0`..`2.21.17`) | 129 | `AUDITED` | 3/3 PASS | 11 (`0H/5M/6L`) | 13 (`7A/2M/4R`) | 10 | `0 / 5` *(enclitic `no`)* | `ed197bc8e382` |
| `dn25_b01` | DN 25 phần 1/3 (`dn25:0.1`..`12.19`) | 160 | `AUDITED` | 3/3 PASS | 23 (`1H/15M/7L`) | 24 (`18A/3M/3R`) | 10 | `0 / 1` *(enclitic `no`)* | `4c8cea080c4c` |
| `dn25_b02` | DN 25 phần 2/3 (`dn25:13.0`..`18.18`) | 109 | `AUDITED` | 3/3 PASS | 10 (`0H/5M/5L`) | 10 (`5A/4M/1R`) | 10 | `0 / 0` | `e9214e22a92a` |
| `dn25_b03` | DN 25 phần 3/3 (`dn25:19.0`..`24.8`) | 114 | `AUDITED` | 3/3 PASS | 11 (`0H/3M/8L`) | 13 (`8A/2M/3R`) | 10 | `0 / 2` *(enclitic `no`)* | `848e6af12e8e` |
| `dn26_b01` | DN 26 phần 1/2 (`dn26:0.1`..`14.2`) | 174 | `AUDITED` | 3/3 PASS | 18 (`1H/7M/10L`) | 18 (`14A/2M/2R`) | 10 | `0 / 0` | `407318b7b769` |
| `dn26_b02` | DN 26 phần 2/2 (`dn26:14.3`..`28.32`) | 181 | `AUDITED` | 3/3 PASS | 15 (`0H/8M/7L`) | 15 (`12A/2M/1R`) | 10 | `0 / 0` | `53e9b7ea3557` |
| `dn27_b01` | DN 27 phần 1/2 (`dn27:0.1`..`16.15`) | 168 | `AUDITED` | 3/3 PASS | 19 (`0H/6M/13L`) | 21 (`18A/1M/2R`) | 10 | `0 / 2` *(enclitic `no`)* | `80b7e30a9b42` |
| `dn27_b02` | DN 27 phần 2/2 (`dn27:17.0`..`32.14`) | 155 | `AUDITED` | 3/3 PASS | 25 (`1H/9M/15L`) | 29 (`26A/1M/2R`) | 10 | `0 / 3` *(enclitic `no`)* | `30b79a7709dc` |
| `dn28_b01` | DN 28 phần 1/2 (`dn28:0.1`..`12.3`) | 127 | `AUDITED` | 3/3 PASS | 9 (`0H/1M/8L`) | 9 (`6A/2M/1R`) | 10 | `0 / 0` | `66b792a8e0cc` |
| `dn28_b02` | DN 28 phần 2/2 (`dn28:13.0`..`21.6`) | 123 | `AUDITED` | 3/3 PASS | 33 (`0H/10M/23L`) | 33 (`22A/11M/0R`) | 10 | `0 / 0` | `30c82e5c7458` |
| **TỔNG PHIÊN 2F** | **`DN 24`–`DN 28` (`5` bài kinh)** | **1.892** | **13/13 `AUDITED`** | **39/39 PASS** | **266** (`13H/121M/132L`) | **277** (`181A/43M/53R`) | **130** | **`0` lỗi cứng / `13` mềm** | — |

- **Khớp khóa 1–1 & cân bằng ngoặc đọc ngược độc lập (toàn bài `DN 24`–`DN 28`):**
  - `dn24` (trọn bài `b01`–`b04`): **`581/581`** khóa khớp 1–1 | ngoặc kép `“`/`”` = `110/110` (`diff=0`), ngoặc đơn `‘`/`’` = `105/105` (`diff=0`), ngoặc thẳng = `0`, lỗi vệ sinh/Hiến pháp = `0`.
  - `dn25` (trọn bài `b01`–`b03`): **`383/383`** khóa khớp 1–1 | ngoặc kép `“`/`”` = `44/44` (`diff=0`), ngoặc đơn `‘`/`’` = `33/33` (`diff=0`), ngoặc thẳng = `0`, lỗi vệ sinh/Hiến pháp = `0`.
  - `dn26` (trọn bài `b01`–`b02`): **`355/355`** khóa khớp 1–1 | ngoặc kép `“`/`”` = `7/7` (`diff=0`), ngoặc đơn `‘`/`’` = `60/60` (`diff=0`), ngoặc thẳng = `0`, lỗi vệ sinh/Hiến pháp = `0`.
  - `dn27` (trọn bài `b01`–`b02`): **`323/323`** khóa khớp 1–1 | ngoặc kép `“`/`”` = `7/7` (`diff=0`), ngoặc đơn `‘`/`’` = `54/54` (`diff=0`), ngoặc thẳng = `0`, lỗi vệ sinh/Hiến pháp = `0`.
  - `dn28` (trọn bài `b01`–`b02`): **`250/250`** khóa khớp 1–1 | ngoặc kép `“`/`”` = `16/16` (`diff=0`), ngoặc đơn `‘`/`’` = `58/58` (`diff=0`), ngoặc thẳng = `0`, lỗi vệ sinh/Hiến pháp = `0`.
- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`18.314` mệnh đề chuẩn** (tăng **`+1.375`** mệnh đề chuẩn mới trong Phiên 2F: `+388` Đợt 1 `DN 24` + `+262` Đợt 2 `DN 25` + `+277` Đợt 3 `DN 26` + `+448` Đợt 4 `DN 27`–`DN 28`, từ mốc `16.939` cuối Phiên 2E).
- **Hạ tầng đã cập nhật trong Phiên 2F:**
  - `config.py`: khai báo `13` lô nguyên tử `phase2f` (`dn24_b01`–`dn28_b02`, tất cả `<= 181` đoạn, bám sát ranh giới `<h2>`/`<h3>`/`Paṭhamabhāṇavāra`/mốc thọ mạng sạch).
  - `audit_gate.py`: bổ sung `14` quy tắc số học/thọ mạng đặc thù `DN 24`–`DN 28` (`80.000`, `40.000`, `20.000`, `10.000`, `5.000`, `2.500`, `500`, `250`, `200`, `160` `saṭṭhivassasatāyukā`, `320` `vīsatitivassasatāyukā`, `640` `cattārīsachabbassasatāyukā`, `parosahassaṁ`, `jātisatasahass`) và `20` quy tắc dấu phụ danh từ riêng Mahāsaṅgīti (`Pāthikaputta`, `Pāthikasutta`, `Kaḷāramaṭṭaka`, `Kālakañcikā`, `Tindukakhāṇu`, `Udumbarikā`, `Sandhāna`, `Sumāgadhā`, `Moranivāpa`, `Daḷhanemi`, `Ketumatī`, `Saṅkha`, `Mātulā`, `Mahāpanāda`, `Migāramātu`, `Pubbārāma`, `Mahāsammata`, `Udāyī`, `Anupiyā`, `Uttarakā`).
  - `fetch_resources.py` & `prepare_batch.py`: mở rộng hỗ trợ `--phase phase2f`; cập nhật `translation_state.json` đồng bộ `batches` và `status = AUDITED` cho cả `dn24`–`dn28`.
- **Tổng tích lũy toàn dự án đến cuối Phiên 2F:** **`154/154` lô** (`141` `PUBLISHED` + `13` `AUDITED` thuộc Phẩm 3 Trường Bộ), **`462/462` Subagent `0%` nén ngữ cảnh**, **`26.382` phân đoạn Bilara duy nhất** (`24.490` đã xuất bản + `1.892` Phẩm 3 Trường Bộ chờ xuất bản trọn Phẩm 3 tại Phiên 2H; tương đương `27.069` lượt phân đoạn xác minh nếu tính cả `ud1.1` & `dn1` tái bản).

---

## 2. Các Hiệu Đính Ngữ Văn Trọng Yếu & Khóa Đồng Bộ Liên Kinh (Phiên 2G Bắt Buộc Kế Thừa)

### A. `DN 24` (*Kinh Pāthika — Pāthikasutta*, trọn bài `581` đoạn)
- **Chính tả Mahāsaṅgīti & khóa TM Trường Bộ:** Giữ nguyên **`Pāthikaputta`** (`th`, không theo PTS `Pāṭikaputta`), **`Kaḷāramaṭṭaka`**, **`Kālakañcikā`** (khớp `Kālakañca` DN 20), **`vườn du sĩ Tindukakhāṇu`**, **`xứ Thūlu`** (`dn24:1.7.1`, ghi chú dị bản PTS `Būmūsu` & hiệu đính Sujato `Kuru`), và bảo toàn khóa TM toàn Trường Bộ **`Licchavī`** (`32/32` trong TM) & **`Vajjī`** (`40/41` trong TM).
- **Hiệu đính trọng tâm:** Sửa 6 lỗi HIGH `yassatthāya` (`vì mục đích nào`, `1.4.14–16`, `1.5.14–16`), 4 lỗi HIGH chủ cách số ít cổ ngữ Māgadhī đuôi `-e` `Ke ca chave pāthikaputte` (`2.7.4`, `2.8.8`, `2.9.10`, `2.10.10`, đối xứng `chave siṅgāle`), khôi phục 10 đoạn bài kệ thứ hai về chó rừng (`2.9.1–10`) bị mất hoàn toàn ở bản cũ, sửa `paripuñchanto` (`phủi sạch bụi trên lưng`, `1.9.5`), `mukheneva` (`chỉ dùng miệng`), `tejodhātuṁ` (`hỏa giới`, `2.13.1`), `caturāsītipāṇasahassāni` (`84.000 chúng sinh`), đồng bộ 4 thuyết Khởi nguyên (`2.14`–`2.21`) với `DN 1` (`cõi Quang Âm`, `Khiḍḍāpadosikā`, `Manopadosikā`, `Vô nhân khởi`), chuẩn hóa phân cấp ngoặc ở thuyết thứ tư (`2.20.13–18`) và đối xứng `subhantveva` (`biết rõ chỉ là tịnh`, `2.21.8`).

### B. `DN 25` (*Kinh Ưu-đàm-bà-la Sư Tử Hống — Udumbarikasutta*, trọn bài `383` đoạn)
- **Khóa thuật ngữ & cấu trúc xuyên 3 lô:** `vườn du sĩ Udumbarikā` (bỏ từ chú giải `Hoàng hậu` khỏi chánh kinh, chuyển sang chú thích), `nơi nuôi công Moranivāpa bên bờ Sumāgadhā`, **`ba ngàn du sĩ`** (`tiṁsamattehi paribbājakasatehi`, `1.3`), **`khổ hạnh yếm ly`** (`tapojigucchā`), 4 lớp ẩn dụ cây **`vỏ ngoài` (`papaṭikā`) → `vỏ trong` (`taca`) → `giác cây` (`pheggu`) → `lõi cây` (`sāra`)**, `phòng hộ với bốn sự chế ngự` (`cātuyāmasaṁvara`), tách rạch ròi **`jāti` = `đời` / `đời sống`** khỏi **`kappa` = `kiếp`** (`19.11`).
- **Hiệu đính trọng tâm:** Sửa lỗi HIGH `no anupakkilesā` (`12.17`), đồng bộ đối xứng `thaddho` (`cứng đầu`, `12.9`) ↔ `atthaddho` (`không ngoan cố`, `15.8`) và `suppaṭinissaggī` (`dễ dàng buông bỏ`, `15.11`), tách đủ hai ẩn dụ `asanivicakkaṁ dantakūṭaṁ` (`bánh xe sấm sét` & `chày nghiền bằng răng`, `11.3` & `13.24`), phục nguyên cấu trúc tích lũy `aduṁ cassa hoti tapassitāya` (`16.10`, `18.5`), sửa tặng cách `sādhu me` (`19.2`), khôi phục đầy đủ chuỗi thời hạn `7 năm → 7 ngày` (`22.9–31`) và `daddulabhakkho` đồng bộ `DN 8:14.9` (kèm chú thích dị giải Chú giải).

### C. `DN 26` (*Kinh Chuyển Luân Thánh Vương Sư Tử Hống — Cakkavattisutta*, trọn bài `355` đoạn)
- **Khóa đồng bộ liên kinh & số học:** `tại Mātulā`, `vua Daḷhanemi`, `kinh đô Ketumatī`, `vua Saṅkha`, `cột trụ cung điện vua Mahāpanāda`, **`Thế Tôn Metteyya`** (đồng bộ TM Snp/DN, chú thích Di-lặc); đồng bộ **`attadīpā` = `hòn đảo`** (`1.7`, `27.1`, khớp `DN 16`), **`Luân bảo`** (`cakkaratana`, `2.3`+, khớp `DN 17`), **`abhijjhādomanassaṁ` = `tham lam và ưu phiền`** (`1.9`, `1.12`, `27.3`, `27.6`, khớp `DN 22`), và `Thiền thứ nhất / thứ hai / thứ ba / thứ tư` (`28.14–17`).
- **Số học thọ mạng chuẩn xác 100%:** Suy giảm `80.000 → 40.000 → 20.000 → 10.000 → 5.000 → 2.500/2.000 → 1.000 → 500 → 250/200 → 100 → 10` năm; đao binh kiếp `bảy ngày`; tăng trưởng `10 → 20 → 40 → 80 → 160` (`saṭṭhivassasatāyukā`) `→ 320` (`vīsatitivassasatāyukā`) `→ 640` (`cattārīsachabbassasatāyukā`) `→ 2.000 → 4.000 → 8.000 → 20.000 → 40.000 → 80.000` năm; thiếu nữ `500 tuổi`; `84.000 thành thị`; `hơn một ngàn` người con trai. Khôi phục câu cốt lõi `dn26:5.4`, sửa đảo chủ-tân ngữ `5.5–5.7`, loại bỏ `nói láo` chèn sớm ở `14.1`, sửa `avīci maññe phuṭo` (`23.7`) và `kusalantipi` (`danh từ ‘thiện’`, `19.9`).

### D. `DN 27` (*Kinh Khởi Thế Nhân Bổn — Aggaññasutta*, trọn bài `323` đoạn)
- **Khóa thuật ngữ & chơi chữ từ nguyên:** `Đông Viên`, `lâu đài của mẹ Migāra`, `Vāseṭṭha`, `Bhāradvāja`, `vua Pasenadi xứ Kiều-tát-la`, `cõi Quang Âm`, bốn giai cấp (`Sát-đế-lỵ`, `Bà-la-môn`, `Phệ-xá`, `Thủ-đà-la`), chuỗi tiến hóa `vị đất` (`rasapathavī`, `samatani` = **`trải rộng trên mặt nước`** đồng bộ `11.3` & `18.4`) → **`bánh đất`** (`bhūmipappaṭaka`, đồng bộ `14.0–13` & `18.11–16`) → `dây leo padālatā` → `lúa tự chín không cần cày cấy` (`akaṭṭhapāko sāli`).
- **Hiệu đính trọng tâm:** Tẩy sạch 100% lời bình giải ngoại văn chèn vào chánh kinh ở `dn27:23.4` (HIGH), `21.3`, `22.11` (giữ thuần khiết `‘Rājā’`, `‘Jhāyakā’`, `‘Ajjhāyakā’` trong chánh văn, đưa giải thích từ nguyên `a-jhāyati`/`ajjheti` vào `philological_notes`); chuẩn hóa **`bảy pháp trợ Bồ-đề`** (`sattannaṁ bodhipakkhiyānaṁ dhammānaṁ`, `30.0–30.5`), đối xứng `do Phạm thiên tạo thành` (`3.9+`) ↔ `do Pháp tạo thành` (`9.4`), khôi phục đối tượng thứ năm `samaṇopi` trong cả 4 mục `27.5–30.5`, khôi phục 3 đoạn tuyển tôn `Mahāsammata` (`20.5–7`) và đồng bộ kệ Phạm thiên `Sanaṅkumāra` 100% với `DN 3`.

### E. `DN 28` (*Kinh Tự Hoan Hỷ — Sampasādanīyasutta*, trọn bài `250` đoạn)
- **Khóa thuật ngữ & pháp số chuẩn:** `Nāḷandā`, `vườn xoài Pāvārika`, `Tôn giả Xá-lợi-phất`, **`Tôn giả Udāyī`**; đồng bộ 100% `31 phần thân thể` tại `dn28:7.4` theo Mahāsaṅgīti & `DN 22:5.2` (không tự thêm `não`), `chánh tác ý` (`sammāmanasikāra`, `7.3`), `như lý tác ý` (`yonisomanasikāra`), tách `upadhi` (**`có y cứ / không y cứ`**, `18.3–15`, 0 `sanh`) khỏi `upādāna`, tách `vañjho` (**`không sinh sản`**, `15.8/15/23`) khỏi `ajāta`, `trí biết sự chết và tái sinh của chúng sinh` (`17.1`, `17.4`), `sức gánh vác của bậc trượng phu` (`19.1`), `sahadhammiko` (`đúng pháp`, `19.21–22`), xóa `vị Tôn giả này` cho `imassa bhoto` (`6.16`) và khôi phục câu hỏi-đáp về thời hiện tại (`19.8`) bị bản cũ lược sót.

---

## 3. Kế Hoạch Triển Khai Phiên 2G (`phase2g` — Giữa Phẩm 3 *Pāthikavagga*, `DN 29`–`DN 32`, `4` Bài Kinh, `2.027` Phân Đoạn)

Toàn bộ tệp nguồn Pāli Mahāsaṅgīti + HTML + Sujato EN JSON của `DN 29`–`DN 32` đã có sẵn tại `cache\`:
1. **`DN 29` (*Pāsādikasutta* — Kinh Thanh Tịnh, `465` đoạn → `3` lô nguyên tử `<= 190` đoạn):** Đức Phật tại `Sāmagāma` / `Vedhaññā` sau khi `Nigaṇṭha Nāṭaputta` qua đời tại `Pāvā`; đối thoại với Sa-di `Cunda` và `Tôn giả Ānanda` về `37 Phẩm trợ đạo`, `4 Lạc thú` (`sukhallikānuyoga`), kiến chấp quá khứ/vị lai (kế thừa TM `DN 1` & `DN 24`!).
2. **`DN 30` (*Lakkhaṇasutta* — Kinh Tướng, `721` đoạn → `4` lô nguyên tử `<= 190` đoạn):** Trọn bộ `32 Đại nhân tướng` (`dvattiṁsa mahāpurisalakkhaṇāni`, kế thừa khóa thuật ngữ `DN 14`) cùng hệ thống **kệ giải thích nhân duyên quá khứ và quả báo** cực kỳ giàu từ vựng thi ca Pāli — cần rà soát kỹ từng cặp nhân-quả và cân bằng ngoặc.
3. **`DN 31` (*Siṅgālasutta* — Kinh Giáo Thọ Siṅgāla / Thi-ca-la-việt, `267` đoạn → `2` lô nguyên tử `<= 190` đoạn):** Luân lý cư sĩ kinh điển tại thành Vương Xá (`4` nghiệp cấu uế, `4` thiên vị, `6` đường tiêu hao tài sản, `4` loại bạn giả và `4` loại bạn chân thật, `6` phương lễ bái luân lý gia đình–xã hội) kèm nhiều đoạn kệ.
4. **`DN 32` (*Āṭānāṭiyasutta* — Kinh Āṭānāṭiya, `574` đoạn → `3`–`4` lô nguyên tử `<= 190` đoạn):** Tứ Đại Thiên Vương (`Dhataraṭṭha`, `Virūḷhaka`, `Virūpakkha`, `Vessavaṇa`) cùng bài hộ kinh `Āṭānāṭiyā rakkhā` mật độ dày đặc danh từ riêng chư Thiên, Dạ-xoa, Càn-thát-bà, Long vương, 7 vị Phật quá khứ (`Vipassī`–`Gotama`, kế thừa khóa dấu phụ `DN 14`, `DN 19`, `DN 20`) — cần bổ sung đầy đủ quy tắc danh từ riêng & số học đặc thù `DN 29`–`DN 32` vào `audit_gate.py`.

*(Tổng Phiên 2G: `12`–`13` lô nguyên tử `<= 190` đoạn, `2.027` phân đoạn dịch + kiểm định 7 Chốt chặn, thừa kế `18.314` mệnh đề `canonical_tm.json`, sau đó bàn giao sang Phiên 2H để hoàn tất `DN 33` + `DN 34` và xuất bản trọn Phẩm 3 + Mục lục Tổng hợp toàn bộ Trường Bộ Kinh `DN 1`–`DN 34`.)*

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (Bắt Đầu Phiên 2G — Giữa Phẩm 3 *Pāthikavagga* `DN 29`–`DN 32`)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\HANDOFF_PHASE2G.md và 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) để triển khai Phiên 2G — giữa Phẩm 3 Phẩm Pāthika (Pāthikavagga, DN 29–DN 32) Trường Bộ Kinh: khảo sát ranh giới tiểu mục sạch và khai báo các lô nguyên tử (mỗi lô <= 190 đoạn) trong config.py cho DN 29 (465 đoạn), DN 30 (721 đoạn), DN 31 (267 đoạn) và DN 32 (574 đoạn; tổng 2.027 đoạn), bổ sung quy tắc danh từ riêng/số học đặc thù DN 29–DN 32 vào audit_gate.py, cập nhật fetch_resources.py & prepare_batch.py hỗ trợ --phase phase2g và chuẩn bị toàn bộ lô thừa kế canonical_tm.json (18.314 mệnh đề) cùng toàn bộ khóa đồng bộ DN 1–DN 28, thực thi đủ 7 Chốt chặn (3 Agent T1–R1 mù–T2 + 2 Cổng cơ học + 0% nén ngữ cảnh), đồng bộ canonical_tm.json, kiểm chứng khớp khóa 1–1 & cân bằng ngoặc toàn bài DN 29–DN 32, rồi khóa sổ sang HANDOFF_PHASE2H.md.
```
