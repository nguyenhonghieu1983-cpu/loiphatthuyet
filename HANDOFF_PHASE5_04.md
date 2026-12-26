# HỒ SƠ KHÓA SỔ PHA `phase5_03` (`AN 3.57–3.101`) — BÀN GIAO PHA `phase5_04` (`HANDOFF_PHASE5_04.md`)

- **Ngày khóa sổ `phase5_03`:** `2026-12-23`
- **Phiên thực hiện `phase5_03`:** `conversation://0e4484a9-b4d2-456d-ad31-dc65a071c9f3`
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Pha `phase5_03` (Tăng Chi Bộ Chương 1–3 *Ekaka–Tika Nipāta*, phần 3/4: `an3.57..an3.101`, `45` tệp kinh `an3`, `14` lô nguyên tử, `2.171` phân đoạn Bilara):** **HOÀN TẤT `AUDITED` 100%** (`14/14` lô `AUDITED`, `45/45` tệp kinh `AUDITED`, **`42/42` Subagent T1–R1–T2 + chính phiên điều phối `0%` nén ngữ cảnh**, **`14/14` gói `R1-BLIND` xác minh mù tuyệt đối `B=0, hits=[]`** trên `tool_calls` của `transcript.jsonl`, Gate 2 **`0` lỗi cứng** [`14*` cảnh báo mềm: `13` WARN giả do đại từ enclitic `no` + `1` WARN ẩn dụ `Pajjotasseva nibbānaṁ` ở `an3.90:9.3`], **`KEYS_DIFF=[]`**, **`EMPTY=[]`**, **`BAD_Q=[]`**, **`STRAIGHT_Q=[]`**, **`HYG=[]`**, **`ELL_DOT=[]`**, **`VAGGA_DIFFS=[]`**, `an3.70` ghép nối hai nửa `an3_b17 + an3_b18` đạt `238` đoạn, **`DBL=3/3`**, **`SGL=30/30`**).
- **Mốc xuất bản:** `publish_milestone = null` (chưa đến mốc xuất bản Chương 1–3; chỉ khóa `AUDITED` và đồng bộ `canonical_tm.json`). **LƯU Ý:** Pha kế tiếp **`phase5_04`** có mốc xuất bản **`PUBLISH_AN_1_3`** (xuất bản trọn bộ Tập 1 *Ekaka–Tika Nipāta*!).

---

## 1. Bảng Khóa Sổ Chi Tiết Pha `phase5_03` (`an3.57..an3.101` — Đã Chốt `AUDITED` 100%)

| Lô | Phạm vi kinh | Số đoạn | Trạng thái | Subagent `0%` Compact / Mù | R1-BLIND (`H/M/L/I`) | T2 Phán quyết (`A/M/R`) | Chú thích ngữ văn | Gate 2 (Cứng/Mềm) | SHA-256 (12 ký tự) |
|---|---|---:|---|---|---|---|---:|---|---|
| `an3_b11` | AN 3.57–3.59 (Phẩm 6 *Brāhmaṇavagga* phần 2: Vacchagotta, Tikaṇṇa, Jāṇussoṇi) | 188 | `AUDITED` | 3/3 PASS / B=0 | 24 (`0H/2M/15L/7I`) | 24 (`19A/3M/2R`) | 9 | `0 / 0` | `bd7877452a8f` |
| `an3_b12` | AN 3.60 (Phẩm 6 *Brāhmaṇavagga* kết: Saṅgārava + *Uddāna*) | 119 | `AUDITED` | 3/3 PASS / B=0 | 22 (`0H/3M/8L/11I`) | 22 (`14A/3M/5R`) | 10 | `0 / 0` | `046aa39d51d2` |
| `an3_b13` | AN 3.61–3.62 (Phẩm 7 *Mahāvagga* phần 1: Titthāyatana, Bhaya) | 172 | `AUDITED` | 3/3 PASS / B=0 | 16 (`0H/3M/9L/4I`) | 16 (`9A/7M/0R`) | 10 | `0 / 0` | `91208868a7b3` |
| `an3_b14` | AN 3.63–3.64 (Phẩm 7 *Mahāvagga* phần 2: Venāgapura, Sarabha) | 140 | `AUDITED` | 3/3 PASS / B=0 | 24 (`2H/5M/11L/6I`) | 24 (`20A/1M/3R`) | 10 | `0 / 1*` | `69c5d2a082eb` |
| `an3_b15` | AN 3.65–3.66 (Phẩm 7 *Mahāvagga* phần 3: **Kesamutta/Kālāma**, Sāḷha) | 198 | `AUDITED` | 3/3 PASS / B=0 | 21 (`0H/5M/10L/6I`) | 21 (`16A/2M/3R`) | 10 | `0 / 6*` | `70851bb39c72` |
| `an3_b16` | AN 3.67–3.69 (Phẩm 7 *Mahāvagga* phần 4: Kathāvatthu, Aññatitthiya, Akusalamūla) | 188 | `AUDITED` | 3/3 PASS / B=0 | 27 (`2H/1M/11L/13I`) | 27 (`21A/3M/3R`) | 10 | `0 / 1*` | `73f27640d0cc` |
| `an3_b17` | AN 3.70 phần 1 (`0.1–17.4`, *Uposathasutta*: 3 phép Bố-tát & ví dụ làm sạch) | 123 | `AUDITED` | 3/3 PASS / B=0 | 20 (`0H/3M/9L/8I`) | 20 (`14A/2M/4R`) | 10 | `0 / 0` | `9205c78ff7ee` |
| `an3_b18` | AN 3.70 phần 2 (`18.1–41.4`, *Uposathasutta*: Devatuposatha, 8 chi, 16 nước, 6 cõi trời & *Uddāna*) | 115 | `AUDITED` | 3/3 PASS / B=0 | 19 (`0H/3M/11L/5I`) | 19 (`14A/5M/0R`) | 10 | `0 / 0` | `b6178aa38530` |
| `an3_b19` | AN 3.71–3.75 (Phẩm 8 *Ānandavagga* phần 1: Channa..Nivesaka) | 158 | `AUDITED` | 3/3 PASS / B=0 | 16 (`1H/2M/8L/5I`) | 16 (`14A/2M/0R`) | 10 | `0 / 1*` | `0413061e4dc6` |
| `an3_b20` | AN 3.76–3.80 (Phẩm 8 *Ānandavagga* phần 2: Bhava 1–2..**Cūḷanikā** & *Uddāna*) | 135 | `AUDITED` | 3/3 PASS / B=0 | 14 (`0H/1M/8L/5I`) | 14 (`12A/2M/0R`) | 10 | `0 / 0` | `099d07584ef1` |
| `an3_b21` | AN 3.81–3.88 (Phẩm 9 *Samaṇavagga* phần 1: Samaṇa..Tatiyasikkhā) | 180 | `AUDITED` | 3/3 PASS / B=0 | 20 (`2H/5M/8L/5I`) | 20 (`16A/4M/0R`) | 10 | `0 / 3*` | `0a35d6a7ba73` |
| `an3_b22` | AN 3.89–3.91 (Phẩm 9 *Samaṇavagga* kết: Sikkhattaya 1–2, **Saṅkavā** & *Uddāna*) | 115 | `AUDITED` | 3/3 PASS / B=0 | 13 (`0H/2M/6L/5I`) | 13 (`10A/3M/0R`) | 10 | `0 / 1†` | `66fa49729869` |
| `an3_b23` | AN 3.92–3.98 (Phẩm 10 *Loṇakapallavagga* phần 1: Accāyika..Tatiyaājānīya) | 163 | `AUDITED` | 3/3 PASS / B=0 | 21 (`0H/5M/10L/6I`) | 21 (`15A/5M/1R`) | 10 | `0 / 1*` | `a88cc036018a` |
| `an3_b24` | AN 3.99–3.101 (Phẩm 10 *Loṇakapallavagga* phần 2: Potthaka, **Loṇakapalla**, **Paṁsudhovaka**) | 177 | `AUDITED` | 3/3 PASS / B=0 | 17 (`0H/3M/10L/4I`) | 17 (`12A/5M/0R`) | 10 | `0 / 0` | `859f12bbae77` |
| **TỔNG `phase5_03`** | **`an3.57..an3.101` (`45` tệp kinh)** | **2.171** | **14/14 `AUDITED`** | **42/42 PASS / B=0** | **274** (`7H/43M/134L/90I`) | **274** (`206A/47M/21R`) | **139** | **`0 / 14*†`** | — |

*\* 13 cảnh báo mềm dương tính giả `NEGATION_REVIEW` do đại từ enclitic Pāli `no` (“chúng ta / chúng con / chúng tôi / của chúng ta”): `an3_b14` (`an3.63:12.4`), `an3_b15` (`an3.65:3.5, 24.2, 40.2, 53.3`, `an3.66:22.2, 44.2`), `an3_b16` (`an3.68:1.8`), `an3_b19` (`an3.72:2.1`), `an3_b21` (`an3.81:2.2`, `an3.82:3.2`, `an3.83:3.2`), `an3_b23` (`an3.92:3.2`).*
*† 1 cảnh báo mềm dự kiến `GLOSSARY_CHECK` tại `an3_b22` (`an3.90:9.3`): ẩn dụ nghĩa đen `Pajjotasseva nibbānaṁ` → “Như sự tắt của ngọn đèn,”.*

- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`63.813` mệnh đề chuẩn** (tăng **`+1.304`** mệnh đề mới từ mốc `62.509` cuối `phase5_02`: Đợt 1 `+464`, Đợt 2 `+481`, Đợt 3 `+359`).
- **Chính phiên điều phối `0e4484a9-b4d2-456d-ad31-dc65a071c9f3`:** `PASS (0% COMPACTION) | lines=275 | hits=[]`.
- **Tổng tích lũy toàn dự án đến cuối `phase5_03`:** **`751/751` lô (`708 PUBLISHED, 43 AUDITED, 0 PENDING`)**, **`2.456/2.456` bài/tệp kinh (`2.305 PUBLISHED, 151 AUDITED, 0 PENDING`)**, **`107.580` phân đoạn Bilara**, **`2.253/2.253` Subagent T1–R1–T2 `0%` nén ngữ cảnh**, **`63.813` mệnh đề TM chuẩn**.

---

## 2. Hạ Tầng Đã Cập Nhật & Hiệu Đính Ngữ Văn Tiêu Biểu (`phase5_03`)

### A. Hạ tầng pipeline đã cập nhật
- `config.py`: Bổ sung 4 phẩm tiếp theo (`7. Mahāvagga`, `8. Ānandavagga`, `9. Samaṇavagga`, `10. Loṇakapallavagga`) vào `AN_VAGGA_NAMES`, `_AN_PHASE5_03_SPECS` (`45` tệp khớp đủ `45/45` tệp HTMC cục bộ), và `14` lô nguyên tử (`an3_b11..an3_b24`, `max = 198` đoạn, chia sạch `an3.70` tại `data-counter='5'` `an3.70:18.1` thành `123 + 115` đoạn) vào `PHASE5_BATCHES`.
- `audit_gate.py`: Bổ sung `+48` quy tắc dấu phụ Pāli MS cho `AN 3.57–101` và `+3` quy tắc số học mới (`soḷasannaṁ mahājanapadānaṁ`, `diyaḍḍhasikkhāpadasataṁ`, `dibbāni pañca vassasatāni`, `dibbāni soḷasa vassasahassāni` — tổng **`PROPER_NOUN_DIACRITICS = 1.134`**, **`NUMBER_RULES = 263`**, **`SELF-MATCHES: 0`**, **`MS CONFLICTS: 0`**).

### B. Hiệu đính ngữ văn & dị bản Mahāsaṅgīti tiêu biểu (`AN 3.57–3.101`)
- **Phẩm 6 *Brāhmaṇavagga* kết (`an3_b11`–`an3_b12`):**
  - `an3_b11`: Sửa câu tương quan `Ye te … na me te` (`an3.57:2.4–2.5`), đưa `Niết-bàn` về đúng `an3.57:14.3` / `bậc sáng suốt` về `14.4` (sạch WARN Gate 2), khôi phục `an3.58:14.1–14.2` bị HTMC bỏ sót, sửa phân vai `an3.58:1.3`, bỏ “hai trăm đời” dư ở `an3.58:5.2`, giữ chặt MS `Vacchagotta`, `Tikaṇṇa`, `Jāṇussoṇi`.
  - `an3_b12`: Thống nhất 3 thần thông (*thần biến thần thông*, *ký tâm thần thông*, *giáo giới thần thông*), sửa `tirobhāvaṁ` (*ẩn mình/biến mất*), `bahuñcepi` (×6), bỏ `sát-na` dư (×4), ghi nhận dị bản MS `amhaṁ`/`amuṁ` (`15.6`) & `brāhmalokāpi` (`14.2`), giữ trọn `Brāhmaṇavaggo paṭhamo` + *Uddāna* `21.0–21.4`.
- **Phẩm 7 *Mahāvagga* (`an3_b13`–`an3_b18`):**
  - `an3_b13`: Chốt `issaranimmānahetu` (*do sự sáng tạo của Đấng Tự Tại làm nhân*), `amātāputtika`/`samātāputtika` (*làm chia lìa mẹ con* / *không hẳn làm chia lìa mẹ con*), bỏ `”` dư MS tại `an3.61:6.7`, giữ chặt 6 giới, 6 xúc xứ, 12 chi Duyên khởi.
  - `an3_b14`: Bác bỏ đề xuất đảo ngược `uddalomī`/`ekantalomī` (R1-01/02) theo `Sv I 87`, PTS PED, Bodhi, Sujato và `dn1:1.15.2`/`dn2:50.2`; sửa `vàng dòng` → *vàng ròng* (`3.7`), `pubbeva…atthaṅgamā` (`6.8`), `vācāyasannitodakena sañjambharimakaṁsu` (`11.1/11.8`), `trống vắng, ngỡ rằng` (`11.6`).
  - `an3_b15` (**`Kesamuttisutta` / Kinh Kālāma & `Sāḷhasutta`**): Giữ chặt dị bản MS **`Kesamutta`** (vs *Kesaputta*) và **`Sāṇa`/`Sekhuniyanattā`** (vs *Rohaṇa/Pekhuṇiya*); chuẩn hóa 10 tiêu chí không vội tin lặp 8 lần, sửa `karoto [na] karīyati pāpaṁ` + `cetemi` (`45.1, 46.1, 50.1, 51.1`), đồng bộ 4/4 câu kết `iti yaṁ taṁ vuttaṁ idametaṁ paṭicca vuttaṁ`, đủ 16/16 `samattā samādinnā`, khôi phục `hữu lậu` (`an3.66:46.7`).
  - `an3_b16`: Khắc phục 2 lỗi HIGH thành ngữ `itipetaṁ atacchaṁ, itipetaṁ abhūtaṁ` (`an3.69:5.4, 13.5` — *“Chính vì lẽ này mà điều ấy không xác thực, chính vì lẽ này mà điều ấy không có thật.”*), phân tích & chốt `Dhammaṭṭha-` (`an3.67:9.3`, *Mp* `dhamme ṭhitā`), giữ đủ 5 thực vật & 4 danh xưng MS (`an3.69:13.6`).
  - `an3_b17` + `an3_b18` (**`Uposathasutta` 238 đoạn — ghép nối `DBL=3/3`, `SGL=30/30`**): Hiệu đính `an3.70:3.8` (`nānuddayāya nānukampāya`), `5.2` (`kakka` → *chất bột nhão*), **`11.2` (`usmañca` & `Mp II 326` `usumaṁ` → *hơi nóng* thay vì *đất mặn*)**; **đính chính lỗi số hóa HTMC `50 năm` → `500 năm` ở cõi Tứ Thiên Vương (`29.4`)**, chuẩn hóa đủ 6/6 cõi trời (`50/500..1.600/16.000`), giữ dị bản MS **`vaṅgānaṁ`** (`Vaṅga`, `28.3`), sửa `upavassuposathaṁ` (`40.2, 40.4`), đồng vị `nīcaseyyaṁ` (`26.1–26.2`), `Mahāvaggo sattamo` & *Uddāna* `41.0–41.4`.
- **Phẩm 8 *Ānandavagga* (`an3_b19`–`an3_b20`):**
  - `an3_b19`: Khắc phục lỗi HIGH `an3.72:2.4` (Tôn giả Ānanda xưng `tôi`, không xưng `Ta` viết hoa), thống nhất 19/19 `āvuso` (`an3.71`), sửa `tālāvatthukato` (*gốc cây thốt nốt bị chặt*), tách rõ `sabbaññū sabbadassāvī` ≠ `jānatā passatā` (`an3.74`), giữ chặt dấu phụ MS **`Nāṭaputta`** (`ṭ`).
  - `an3_b20`: Khôi phục tầng **`dvisahassī majjhimikā lokadhātu`** (*1 triệu thế giới*, `an3.80:5.1–5.2` — đủ `1.000 / 1.000.000 / 1.000.000.000`), sửa `tagara` (`an3.79:7.2` → *đa-già-la hay lài*), `cetanā` ≠ `patthanā` (`an3.77`), `Satañca`, `surāmeraya`, giữ trọn `Ānandavaggo tatiyo` + *Uddāna* `10.0–10.4`.
- **Phẩm 9 *Samaṇavagga* & Phẩm 10 *Loṇakapallavagga* (`an3_b21`–`an3_b24`):**
  - `an3_b21`: Khắc phục 2 lỗi HIGH **`upahaccaparinibbāyī`** (`an3.87:3.9, 88:2.8` → *bậc Bát-niết-bàn sau nửa thọ mạng*, đồng bộ DN 33/SN 46/48/54/55), tách `mattaso kārī` khỏi `padesakārī`, `diyaḍḍhasikkhāpadasataṁ` (*hơn một trăm năm mươi học giới*), sửa định “toàn phần” → *một phần* (`an3.86:3.1`), bỏ “Như vầy tôi nghe.” thừa ở `an3.84:1.1`.
  - `an3_b22`: Bám chặt MS **`Saṅkavā`** (9 lượt, 0 `Paṅkadhā`), sửa `majjhimo bhikkhu` → *trung lạp* (`an3.91:6.1, 8.1`), tinh chỉnh `an3.90:9.3` (*“Như sự tắt của ngọn đèn,”*), giữ trọn `Samaṇavaggo catuttho` + *Uddāna*.
  - `an3_b23`: Khắc phục `anupādāya` + bị động `vimuccatu` (`an3.92:2.6–2.7`), `daddula` → *lúa thô* (`an3.93:3.2`), `tapate` → *tỏa nhiệt* (`an3.94:1.1`), trả lược văn MS `…` tại `an3.98:4.4`, khôi phục 2 y phục ngoại đạo (`phalakacīra`, `kesakambala`).
  - `an3_b24`: Sửa `majjhimo bhikkhu` → *vị Tỷ-kheo trung lạp* (`an3.99:2.10, 5.9`), `appātumo`/`mahatto` → *tâm lượng nhỏ nhen / rộng lớn*, giữ tiêu đề `Hạt Muối` và chính văn `cục muối` kèm chú thích, khôi phục `aparitto` (`an3.100:7.2`), `aniddhantakasāvaṁ` (`an3.101:1.9`), bỏ “hai trăm đời” dư (`an3.101:6.1`), ghi nhận lặp MS `an3.100:13.1–13.2` và `an3.101` kết thúc ở `:8.3`.

---

## 3. Kế Hoạch Triển Khai Pha Kế Tiếp `phase5_04` (`an3.102..an3.183-352`) — **MỐC XUẤT BẢN `PUBLISH_AN_1_3`!**

- **Phạm vi `phase5_04` (theo `campaign_queue.json`, thứ tự `42/66`):** **`an3.102..an3.183-352` (`57` tệp kinh `an3`, `1.282` phân đoạn Bilara — phần 4/4 kết thúc Chương 1–3 *Ekaka–Tika Nipāta*)**.
- **Tài nguyên cục bộ đã xác minh:**
  - Bilara Pāli gốc: đủ **`57/57`** tệp (`P504_MISS_BILARA=[]`).
  - Đối chiếu HT. Thích Minh Châu (`Markdown_AI\04_Tang_Chi_Bo_AN\AN03`): đủ **`57/57`** tệp (`P504_MISS_HTMC=[]`).
- **Mốc xuất bản:** **`publish_milestone = PUBLISH_AN_1_3`** — sau khi dịch & kiểm toán `AUDITED` 100% `57` tệp còn lại, **xuất bản trọn bộ Tăng Chi Bộ Tập 1 (Chương 1–3: *Ekaka–Duka–Tika Nipāta*, gồm toàn bộ `phase5_01 + phase5_02 + phase5_03 + phase5_04`)**, cập nhật `publish_sutta.py` & `verify_publish.py`, xuất đủ 2 phiên bản (Đọc Tinh Gọn + Nghiên Cứu Đối Chiếu Song Ngữ + Phụ lục Kiểm toán) cùng Mục lục, verify `0` lỗi rồi chuyển sang `PUBLISHED`!
- **Lưu ý rà soát đồng bộ trước khi xuất bản Tập `AN 1–3`:**
  1. Hài hòa nhãn `paṇṇāsaka` giữa `an2.117:1.6` (*Phần năm mươi thứ hai*) và `an2.179:1.6` (*Nhóm năm mươi kinh thứ ba*).
  2. Kiểm tra hiển thị tiêu đề `an3.65` (*Kinh Kesamutta (Kesamuttisutta)* — ghi chú đối chiếu tên quen thuộc *Kinh Kālāma* trong Mục lục/Phụ lục) và `an3.100` (*Hạt Muối* vs *cục muối*).
  3. Kiểm tra không còn race condition ghi `translation_state.json`: ở phiên điều phối luôn chạy tuần tự `audit_gate.py --gate 2` sau khi từng T2 hoàn tất.
  4. Kế thừa `canonical_tm.json` (**`63.813` mệnh đề chuẩn**), chạy đủ 7 Chốt chặn (`T1–R1 mù B=0–T2 + 2 Cổng cơ học + 0% nén + --sync-tm`), bảo vệ trần `< 170k–190k` tokens (nếu cần thì `--mid-phase-handoff`), xuất bản `PUBLISH_AN_1_3`, rồi bàn giao `HANDOFF_PHASE5_05.md` qua `auto_relay.py --handover`.

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (`phase5_04`)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\HANDOFF_PHASE5_04.md và 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) để thực thi Pha phase5_04 của Giai đoạn 5 — Tăng Chi Bộ Kinh (an3.102..an3.183-352, 57 tệp an3, 1.282 phân đoạn Bilara — MỐC XUẤT BẢN PUBLISH_AN_1_3): khảo sát ranh giới kinh & phẩm an3.102–an3.183-352 để chia lô nguyên tử sạch <= 190–200 đoạn, cập nhật AN_VAGGA_NAMES/_AN_PHASE5_04_SPECS/PHASE5_BATCHES trong config.py và quy tắc dấu phụ MS/số học mới trong audit_gate.py (SELF-MATCHES: 0, MS CONFLICTS: 0), chạy fetch_resources.py & prepare_batch.py --phase phase5_04 (kế thừa canonical_tm.json 63.813 mệnh đề), thực thi đủ 7 Chốt chặn (T1–R1 mù B=0–T2 + 2 Cổng cơ học + 0% nén + sync TM theo đợt, bảo vệ trần < 170k–190k tokens), kiểm chứng đọc ngược 57/57 tệp -> AUDITED, xuất bản trọn bộ Tập 1 Tăng Chi Bộ (AN 1–3: PUBLISH_AN_1_3) với verify_publish.py đạt 0 lỗi, rồi khóa sổ sang HANDOFF_PHASE5_05.md qua auto_relay.py --handover.
```
