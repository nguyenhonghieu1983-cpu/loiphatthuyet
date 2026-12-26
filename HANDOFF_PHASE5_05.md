# HỒ SƠ KHÓA SỔ PHA `phase5_04` (`AN 3.102–3.183-352`) & XUẤT BẢN `PUBLISH_AN_1_3` — BÀN GIAO PHA `phase5_05` (`HANDOFF_PHASE5_05.md`)

- **Ngày khóa sổ `phase5_04`:** `2026-12-23`
- **Phiên thực hiện `phase5_04`:** `conversation://f7811d6d-4e1a-4769-bc1a-34bb8b036970`
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Pha `phase5_04` (Tăng Chi Bộ Chương 1–3 *Ekaka–Tika Nipāta*, phần 4/4: `an3.102..an3.183-352`, `57` tệp kinh `an3`, `8` lô nguyên tử, `1.282` phân đoạn Bilara):** **HOÀN TẤT `PUBLISHED` 100%** (`8/8` lô `PUBLISHED`, `57/57` tệp kinh `PUBLISHED`, **`24/24` Subagent T1–R1–T2 + `1/1` Publisher + chính phiên điều phối `0%` nén ngữ cảnh**, **`8/8` gói `R1-BLIND` xác minh mù tuyệt đối `B=0, hits=[]`** trên `tool_calls` của `transcript.jsonl`, Gate 2 **`0` lỗi cứng** [`1*` cảnh báo mềm dương tính giả vắt dòng `an3.127:4.1` `Nāhaṁ... Tittimajjhagā`], **`KD=[]`**, **`EMPTY=[]`**, **`BAD_Q=[]`**, **`SQ=[]`**, **`HYG=[]`**, **`VAGGA_DIFFS={}`** trên trọn `208` tệp `AN 1–3`).
- **Mốc xuất bản bắt buộc `PUBLISH_AN_1_3`:** **HOÀN TẤT 100% — `verify_publish.py --phase phase5_v1` đạt `0` lỗi!** (Cả phiên Subagent Publisher lẫn hậu kiểm độc lập ở phiên điều phối đều thoát mã `0`.)

---

## 1. Bảng Khóa Sổ Chi Tiết Pha `phase5_04` (`an3.102..an3.183-352` — Đã Chốt `PUBLISHED` 100%)

| Lô | Phạm vi kinh | Số đoạn | Trạng thái | Subagent `0%` Compact / Mù | R1-BLIND (`H/M/L/I`) | T2 Phán quyết (`A/M/R`) | Chú thích ngữ văn | Gate 2 (Cứng/Mềm) | SHA-256 (12 ký tự) |
|---|---|---:|---|---|---|---|---:|---|---|
| `an3_b25` | AN 3.102–3.111 (Kết Phẩm 10 *Dutiyo paṇṇāsako* & Phẩm 11 phần 1 *Sambodhavagga*) | 162 | `PUBLISHED` | 3/3 PASS / B=0 | 21 (`0H/6M/8L/7I`) | 21 (`17A/1M/3R`) | 10 | `0 / 0` | `b17ca0151158` |
| `an3_b26` | AN 3.112–3.117 (Kết Phẩm 11 *Sambodhavagga* & Phẩm 12 phần 1 *Āpāyikavagga*) | 151 | `PUBLISHED` | 3/3 PASS / B=0 | 20 (`0H/4M/13L/3I`) | 20 (`13A/7M/0R`) | 10 | `0 / 0` | `26d1d9397009` |
| `an3_b27` | AN 3.118–3.122 (Kết trọn Phẩm 12 *Āpāyikavagga* — *Apaṇṇaka..Moneyya*) | 139 | `PUBLISHED` | 3/3 PASS / B=0 | 13 (`0H/4M/5L/4I`) | 13 (`8A/4M/1R`) | 10 | `0 / 0` | `ea9f48aac5e7` |
| `an3_b28` | AN 3.123–3.127 (Phẩm 13 phần 1 *Kusināravagga* — *Kusinārā..Hatthaka*) | 167 | `PUBLISHED` | 3/3 PASS / B=0 | 23 (`0H/2M/14L/7I`) | 23 (`18A/3M/2R`) | 10 | `0 / 1*` | `e73ea6bfa196` |
| `an3_b29` | AN 3.128–3.132 (Kết trọn Phẩm 13 *Kusināravagga* — *Kaṭuviya..Lekha*) | 122 | `PUBLISHED` | 3/3 PASS / B=0 | 17 (`1H/2M/10L/4I`) | 17 (`14A/1M/2R`) | 10 | `0 / 0` | `cc392fcc59f6` |
| `an3_b30` | AN 3.133–3.141 (Phẩm 14 phần 1 *Yodhājīvavagga* — *Yodhājīva..Assaparassa*) | 180 | `PUBLISHED` | 3/3 PASS / B=0 | 16 (`0H/3M/7L/6I`) | 16 (`10A/3M/3R`) | 10 | `0 / 0` | `55ab1f613da8` |
| `an3_b31` | AN 3.142–3.155 (Kết Phẩm 14 & trọn Phẩm 15 *Maṅgalavagga*, kết *Tatiyo paṇṇāsako*) | 176 | `PUBLISHED` | 3/3 PASS / B=0 | 21 (`0H/1M/11L/9I`) | 21 (`13A/5M/3R`) | 10 | `0 / 0` | `744c1cd7570a` |
| `an3_b32` | AN 3.156–352 (Phẩm 16–18: *Acelakavagga*, *Kammapathapeyyāla*, *Rāgapeyyāla* — kết *Tikanipāta*) | 185 | `PUBLISHED` | 3/3 PASS / B=0 | 11 (`1H/2M/5L/3I`) | 11 (`8A/1M/2R`) | 10 | `0 / 0` | `7863a7561e4e` |
| **TỔNG `phase5_04`** | **`an3.102..an3.183-352` (`57` tệp kinh)** | **1.282** | **8/8 `PUBLISHED`** | **24/24 PASS / B=0** | **142** (`2H/24M/73L/43I`) | **142** (`101A/25M/16R`) | **80** | **`0 / 1*`** | — |

*\* Cảnh báo mềm dương tính giả duy nhất `NEGATION_REVIEW` tại `an3_b28` (`an3.127:4.1`): phủ định Pāli vắt dòng `Nāhaṁ bhagavato dassanassa,` → phủ định nằm ở `4.2` (“Con chẳng hề thỏa mãn;”).*

- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`64.533` mệnh đề chuẩn** (tăng **`+720`** mệnh đề mới từ mốc `63.813` cuối `phase5_03`: Đợt 1 `+370`, Đợt 2 `+350`; đã **sửa lỗi TM `Katamesaṁ tiṇṇaṁ?`**: `"Thế nào là ba uẩn ấy?"` → `"Thế nào là ba?"` và xác minh `0` chỗ sót `"ba uẩn ấy"` trong toàn bộ `AN 1–3`).
- **Tổng tích lũy toàn dự án đến cuối `phase5_04`:** **`759/759` lô (`759 PUBLISHED, 0 AUDITED, 0 PENDING`)**, **`2.513/2.513` bài/tệp kinh (`2.513 PUBLISHED, 0 AUDITED, 0 PENDING`)**, **`108.862` phân đoạn Bilara**, **`2.277/2.277` Subagent T1–R1–T2 `0%` nén ngữ cảnh**, **`64.533` mệnh đề TM chuẩn**.

---

## 2. Kết Quả Xuất Bản Trọn Bộ Tập 1 Tăng Chi Bộ (`PUBLISH_AN_1_3`: AN 1–AN 3)

- **Thư mục xuất bản:** `Xuat_Ban_GD5_Tang_Chi_Bo\01_Chuong_1_3_Ekaka_Tika_Nipata_AN1_3\`
- **Quy mô:** **`208/208` tệp kinh** (`AN 1`: `31` tệp / `1.288` đoạn; `AN 2`: `19` tệp / `1.501` đoạn; `AN 3`: `158` tệp / `5.000` đoạn) = **`7.789` phân đoạn Bilara 1–1**, **`51/51` lô** (`an1_b01..an3_b32`), **`153/153` Subagent `0%` nén ngữ cảnh**.
- **Tổng hợp kiểm toán thực tế toàn Tập 1 (`51` `audit_logs\an*_audit_log.json`):** `1.003` phát hiện `R1` (`10H/163M/512L/318I`), `1.003` phán quyết `T2` (`697A/164M/142R`), `499` `philological_notes`, `1.195` mục đối chiếu `diff_notes` (`0` ô trống), Gate 2 **`0` lỗi cứng / `21` cảnh báo mềm hợp lệ**.
- **Tệp thành phẩm chính:**
  - `AN_Tap1_Chuong_1_3_Tron_Bo_Ban_Doc_Tinh_Gon.docx` (`8.206` đoạn)
  - `AN_Tap1_Chuong_1_3_Tron_Bo_Ban_Nghien_Cuu_Doi_Chieu.docx` (`16.255` đoạn)
  - `00_MUC_LUC_AN_TAP1_CHUONG_1_3.md` & `.html`
  - `BAO_CAO_KIEM_DINH_AN_TAP1.md` (`538.362` bytes)
  - `208` bộ đầy đủ (`Bilara_JSON` + `HTML` + `2×MD` + `2×DOCX`)
  - Master Index GD5: `Xuat_Ban_GD5_Tang_Chi_Bo\00_MUC_LUC_TONG_HOP_TANG_CHI_BO_KINH.md` & `.html` (**`421` liên kết tương đối duy nhất sống 100%**, sẵn sàng nối Tập 2+).
- **Hài hòa biên tập đã ghi nhận trong Báo cáo & Mục lục Tập 1:**
  1. `an3.65` (*Kinh Kesamutta*, `Kesamuttisutta` theo bản MS) đối chiếu tên quen thuộc *Kinh Kālāma* (*Kesaputta*).
  2. `an3.100` (*Kinh Hạt Muối*, `Loṇakapallasutta`): giữ tiêu đề truyền thống *Hạt Muối*, chính văn dịch *cục muối* sát nghĩa vật lý.
  3. Thuật ngữ `paṇṇāsaka`: ghi nhận cách dịch tương đương giữa `an2.179:1.6` (*Nhóm năm mươi kinh thứ ba*, trong tệp gộp `an2.163-179`) và `an2.117:1.6` / `an3.102:5.5` / `an3.155:7.5` / `an3.183-352:8.5` (*Phần năm mươi [kinh] thứ hai/ba*); bảo toàn nguyên vẹn SHA-256 `batches\an2_b10\an2_b10_final.json` (`f1d87149e26b885adf7b1bc351960fc71c6d030eb7ffe09929e908d778440999`).
- **Hậu kiểm độc lập `verify_publish.py --phase phase5_v1`:** **`ALL DELIVERABLES VERIFIED 100% (phase=phase5_v1)!`** (Subagent Publisher `fbefbaf9-9fb4-4dea-833f-2a1d1ea769be` đạt `PASS (0% COMPACTION) | lines=60`).

---

## 3. Hạ Tầng Đã Cập Nhật & Hiệu Đính Ngữ Văn Tiêu Biểu (`phase5_04`)

### A. Hạ tầng pipeline đã cập nhật
- `config.py`: Bổ sung `8` phẩm mới (`11. Sambodhavagga`..`18. Rāgapeyyāla`) vào `AN_VAGGA_NAMES`, `_AN_PHASE5_04_SPECS` (`57` tệp khớp `57/57` HTMC cục bộ), `8` lô nguyên tử (`an3_b25..an3_b32`, `max = 185` đoạn, không cắt đôi bất kỳ bài nào) vào `PHASE5_BATCHES`, `AN_V1_UIDS` (`208`) & `AN_V1_BATCH_IDS` (`51`), và đồng bộ 3 nhãn tiêu đề (`an3.124` *Kinh Tranh Cãi*, `an3.133` *Kinh Chiến Sĩ*, `14. Yodhājīvavagga` *Phẩm Chiến Sĩ*).
- `audit_gate.py`: Bổ sung `+3` quy tắc số học tuổi thọ cõi Vô sắc `an3.116` (`20.000 / 40.000 / 60.000` đại kiếp: `vīsati`/`cattārīsaṁ`/`saṭṭhi kappasahassāni`) và `+38` quy tắc dấu phụ Pāli MS cho `AN 3.102–352` (`PROPER_NOUN_DIACRITICS = 1.172`, `NUMBER_RULES = 266`, `SELF-MATCHES: 0`, `MS CONFLICTS: 0`).
- `publish_sutta.py` & `verify_publish.py`: Mở rộng hỗ trợ `an_v1` / `phase5_v1`, `generate_phase5_v1_report`, `generate_gd5_master_index`, chuẩn hóa regex AI connector `(?:^|[.!?…;—\n]\s*)hơn nữa,` (không bắt oan cụm Pāli `'tệ hại hơn nữa,'` ở `an3.40:1.10`).

### B. Hiệu đính ngữ văn & dị bản Mahāsaṅgīti tiêu biểu (`AN 3.102–3.183-352`)
- **Đợt 1 (`an3_b25`–`an3_b28`):**
  - `an3_b25`: Khắc phục **`hưởng thọ` → `hưởng thụ`** (×5 ở `an3.108`), sửa `tayo` giống đực vắt dòng `an3.102:5.2–5.3` sang `Ājānīyā`, `ajjhupekkhati`, `paripākaṁ`, `paccaññāsiṁ`, khôi phục toàn văn `an3.110` và tách các kinh HTMC gộp đôi `3.101–106`.
  - `an3_b26`: Khóa chuẩn `an3.116` (`20.000 / 40.000 / 60.000` ngàn kiếp), sửa `ativijjha` → `xuyên thấu`, `chando`/`chandarāgaṭṭhāniya`, khôi phục 6 vế `vā` (`an3.117`), giữ dị bản MS `kammānaṁ samudayāya` (`an3.112:4.1, 7.4`) kèm chú thích.
  - `an3_b27`: Khóa cứng `ājīva` → `chánh mạng / tà mạng` (`an3.119`), `vipatti` → `bại hoại` (21 đoạn), khôi phục `vā` (`an3.118:4.7`) & `ajjhattaṁ` (×20), sửa lỗi EN Sujato (`ekacco`), giữ trọn kết Phẩm 12 & *Uddāna*.
  - `an3_b28`: Sửa kính ngữ `các Thầy` → `các ông` (`an3.125:2.5`), bỏ nhân quả dư `chính vì…mà` (`an3.127:3.12`), đồng bộ `Kinh Tranh Cãi` (`an3.124:0.3`), khóa `sahassī lokadhātu` = **một ngàn thế giới** (`an3.125:3.3`), giữ chặt dấu phụ MS (`Kusinārā`, `Baliharaṇa`, `Gotamaka`, `Bharaṇḍu`, `Mahānāma`, `Hatthaka`).
- **Đợt 2 (`an3_b29`–`an3_b32`):**
  - `an3_b29`: Khắc phục lỗi **HIGH `xan lẫn` → `xan lận`** (`an3.129:2.3`), sửa bị động `Kaṭuviyakato` (`an3.128:7.1`), đồng bộ `Tranh Cãi` (`an3.132:4.1`), sửa `kāyo` ≠ `tâm` (`an3.130`), giữ dấu phụ MS `Goyogapilakkha`.
  - `an3_b30`: Hiệu đính `paṭipucchāvinītā` (*bằng sự vấn đáp*) & `yāvatāvinītā` (`an3.134:1.3`), `ṭhitāva … dhammaṭṭhitatā dhammaniyāmatā` (`an3.136`), chuẩn hóa `Phẩm/Kinh Chiến Sĩ`, tách `an3.138`/`139`, chỉnh bộ đôi ngựa `an3.140–141`.
  - `an3_b31`: Sửa `Kathañca ... hoti?` (`an3.142:4.1`), `no saṁsādeti` → `không bị bế tắc` (`4.5`), gọt `6` chuỗi 4 chấm `….` → `…` (`an3.150–153`), giữ dấu MS `Moranivāpa` (≠ `Morannivāpa` HTMC), khôi phục 2 kết phẩm & 2 *Uddāna* & `Tatiyo paṇṇāsako samatto`.
  - `an3_b32`: Khắc phục lỗi **HIGH `peyyā—`/`lesupi` (= `peyyālesupi`)** bị dịch đúp ở cặp kệ kết *Tikanipāta* (`an3.183-352:8.3–8.4`), sửa `āgāḷhā paṭipadā` (*con đường đắm sâu*), `samannāgataṁ` → *thành tựu* (`an3.158`), `samādapeti` → *xúi giục* (10 bất thiện nghiệp đạo), đủ Bát Chánh Đạo 8/8, 3 định, `Tatiyo paṇṇāsako niṭṭhito.` & `Tikanipātapāḷi niṭṭhitā.`.

---

## 4. Kế Hoạch Triển Khai Pha Kế Tiếp `phase5_05` (`an4.1..an4.69`)

- **Phạm vi `phase5_05` (theo `campaign_queue.json`, thứ tự `43/66`):** **`an4.1..an4.69` (`69` bài kinh `an4`, `2.156` phân đoạn Bilara — Tăng Chi Bộ Chương 4 *Catukkanipāta*, phần 1)**.
- **Tài nguyên cục bộ đã xác minh:**
  - Bilara Pāli gốc (`root/pli/ms/sutta/an/an4`): đủ **`69/69`** tệp (`P505_MISS_BILARA=[]`).
  - Đối chiếu HT. Thích Minh Châu (`Markdown_AI\04_Tang_Chi_Bo_AN\AN04`): đủ **`69/69`** tệp (`P505_MISS_HTMC=[]`, tổng `278` tệp trong thư mục `AN04`).
- **Mốc xuất bản:** `publish_milestone = null` (chỉ khóa `AUDITED` và đồng bộ `canonical_tm.json`).
- **Khuyến nghị kỹ thuật:**
  1. Khảo sát ranh giới phẩm `an4.1..an4.69` để chia lô nguyên tử sạch `<= 190–200` đoạn (khoảng `12–14` lô `an4_b01..`).
  2. Bổ sung `an4` vào `AN_NIPATA_NAMES`, `AN_VAGGA_NAMES`, `_AN_PHASE5_05_SPECS`, `PHASE5_BATCHES` trong `config.py`, và quy tắc số học/dấu phụ MS của `an4.1..69` vào `audit_gate.py` (`SELF-MATCHES: 0`, `MS CONFLICTS: 0`).
  3. Kế thừa `canonical_tm.json` (**`64.533` mệnh đề chuẩn** đã sạch lỗi `Katamesaṁ tiṇṇaṁ?`), chạy đủ 7 Chốt chặn theo đợt 3–5 lô song song (`T1–R1 mù B=0–T2`, chạy tuần tự `audit_gate.py --gate 2` ở phiên điều phối để chống race condition `translation_state.json`, đồng bộ TM sau mỗi đợt).
  4. Bảo vệ trần `< 170k–190k` tokens: nếu giữa pha chạm trần thì chạy `auto_relay.py --mid-phase-handoff`. Khi hoàn tất 100%, ghi `HANDOFF_PHASE5_06.md` và gọi `auto_relay.py --handover --completed-phase phase5_05 --handoff-file HANDOFF_PHASE5_06.md`.

---

## 5. Câu Lệnh Nối Mạch Cho Phiên Mới (`phase5_05`)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\HANDOFF_PHASE5_05.md và 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) để thực thi Pha phase5_05 của Giai đoạn 5 — Tăng Chi Bộ Kinh Chương 4 (Catukkanipāta: an4.1..an4.69, 69 tệp an4, 2.156 phân đoạn Bilara): khảo sát ranh giới kinh & phẩm an4.1–an4.69 chia lô nguyên tử sạch <= 190–200 đoạn, cập nhật AN_NIPATA_NAMES/AN_VAGGA_NAMES/_AN_PHASE5_05_SPECS/PHASE5_BATCHES trong config.py và quy tắc dấu phụ MS/số học mới trong audit_gate.py (SELF-MATCHES: 0, MS CONFLICTS: 0), chạy fetch_resources.py & prepare_batch.py --phase phase5_05 (kế thừa canonical_tm.json 64.533 mệnh đề), thực thi đủ 7 Chốt chặn (T1–R1 mù B=0–T2 + 2 Cổng cơ học tuần tự + 0% nén + sync TM theo đợt, bảo vệ trần < 170k–190k tokens), kiểm chứng đọc ngược 69/69 tệp -> AUDITED, rồi khóa sổ sang HANDOFF_PHASE5_06.md qua auto_relay.py --handover.
```
