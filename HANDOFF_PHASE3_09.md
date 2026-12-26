# HỒ SƠ KHÓA SỔ PHA `phase3_08` (TRUNG BỘ KINH TẬP 2 *MAJJHIMAPAṆṆĀSA* — `MN 77`–`MN 84`) — BÀN GIAO PHIÊN `phase3_09` (`HANDOFF_PHASE3_09.md`)

- **Ngày khóa sổ `phase3_08`:** `2026-12-21`
- **Phiên thực hiện `phase3_08`:** `conversation://4c576eca-3f1f-460a-ad3f-f4749abe30fd`
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Giai đoạn 3 — Phiên `phase3_08` (`MN 77`–`MN 84`, phần 3/5 Tập 2 *Majjhimapaṇṇāsa*: hoàn tất Phẩm 3 *Paribbājakavagga* `MN 77`–`MN 80` gồm `Tassuddānaṁ` + 4 kinh đầu Phẩm 4 *Rājavagga* `MN 81`–`MN 84`, `14` lô nguyên tử, `1.837` phân đoạn):** **HOÀN TẤT KIỂM ĐỊNH 100%** (`14/14` lô `AUDITED`, `8/8` bài kinh `AUDITED`, `42/42` Subagent T1–R1–T2 + chính phiên điều phối đều `0%` nén ngữ cảnh, `14/14` gói R1-BLIND xác minh `100%` mù tuyệt đối `B=0` trên `transcript.jsonl`, `0` lỗi cứng và `3` cảnh báo mềm dương tính giả đại từ enclitic `no` trên Gate 2, khớp khóa Bilara 1–1 tuyệt đối `1.837/1.837` đoạn, cân bằng ngoặc kép/đơn/tròn `diff=0/0/0` và `min_depth=0/end_depth=0` trên cả `8/8` bài kinh, `0` ngoặc thẳng, `0` lỗi Hiến pháp/vệ sinh bản giao).
- **Mốc xuất bản:** Chưa đến mốc xuất bản tập ở phiên này (`publish_milestone = null`; mốc xuất bản Tập 2 `PUBLISH_MN_PANNASA2` nằm tại `phase3_10`).

---

## 1. Bảng Khóa Sổ Chi Tiết Pha `phase3_08` (`MN 77`–`MN 84` — Đã Kiểm Định 100%)

| Lô | Phạm vi kinh | Số đoạn | Trạng thái | Subagent `0%` Compact / Mù | R1-BLIND (`H/M/L`) | T2 Phán quyết (`A/M/R`) | Chú thích ngữ văn | Gate 2 (Cứng/Mềm) | SHA-256 (12 ký tự) |
|---|---|---:|---|---|---|---|---:|---|---|
| `mn77_b01` | MN 77 phần 1/3 (*Mahāsakuludāyisutta*, `mn77:0.1`..`8.13`, dq=0) | 118 | `AUDITED` | 3/3 PASS / B=0 | 12 (`1H/5M/6L`) | 12 (`10A/2M/0R`) | 10 | `0 / 2`* | `9bacf3f8d912` |
| `mn77_b02` | MN 77 phần 2/3 (`mn77:9.1`..`24.12`, DQ=+1 nối b03) | 166 | `AUDITED` | 3/3 PASS / B=0 | 11 (`0H/5M/6L`) | 11 (`10A/1M/0R`) | 10 | `0 / 0` | `1e70512e5558` |
| `mn77_b03` | MN 77 phần 3/3 (`mn77:25.1`..`38.4`, DQ=-1 đóng tại `38.1`) | 106 | `AUDITED` | 3/3 PASS / B=0 | 8 (`0H/1M/7L`) | 8 (`6A/1M/1R`) | 9 | `0 / 0` | `fe0f2d523e62` |
| `mn78_b01` | MN 78 trọn bài (*Samaṇamuṇḍikasutta*, `mn78:0.1`..`14.6`) | 162 | `AUDITED` | 3/3 PASS / B=0 | 14 (`0H/2M/12L`) | 14 (`8A/5M/1R`) | 10 | `0 / 0` | `baa89020cc48` |
| `mn79_b01` | MN 79 phần 1/2 (*Cūḷasakuludāyisutta*, `mn79:0.1`..`19.6`, dq=0) | 116 | `AUDITED` | 3/3 PASS / B=0 | 12 (`0H/3M/9L`) | 12 (`10A/2M/0R`) | 10 | `0 / 0` | `f7870b8a9c50` |
| `mn79_b02` | MN 79 phần 2/2 (`mn79:20.1`..`46.8`, cực lạc & 4 thiền, dq=0) | 84 | `AUDITED` | 3/3 PASS / B=0 | 10 (`0H/3M/7L`) | 10 (`5A/2M/3R`) | 9 | `0 / 0` | `3f589be38db0` |
| `mn80_b01` | MN 80 trọn bài (*Vekhanasasutta*, gồm Kết Phẩm 3 & *Tassuddānaṁ*) | 101 | `AUDITED` | 3/3 PASS / B=0 | 14 (`0H/3M/11L`) | 14 (`9A/5M/0R`) | 10 | `0 / 0` | `4b6318342678` |
| `mn81_b01` | MN 81 phần 1/2 (*Ghaṭikārasutta*, `mn81:0.1`..`16.2`, DQ=+1 nối b02) | 104 | `AUDITED` | 3/3 PASS / B=0 | 14 (`0H/1M/13L`) | 14 (`11A/3M/0R`) | 10 | `0 / 0` | `7e0364c58266` |
| `mn81_b02` | MN 81 phần 2/2 (`mn81:17.1`..`23.7`, DQ=-1 đóng tại `23.4`) | 94 | `AUDITED` | 3/3 PASS / B=0 | 10 (`0H/3M/7L`) | 10 (`6A/4M/0R`) | 10 | `0 / 0` | `6403963c4180` |
| `mn82_b01` | MN 82 phần 1/3 (*Raṭṭhapālasutta*, `mn82:0.1`..`20.2`, dq=0) | 156 | `AUDITED` | 3/3 PASS / B=0 | 11 (`1H/2M/8L`) | 11 (`9A/1M/1R`) | 10 | `0 / 0` | `bb1e9776855b` |
| `mn82_b02` | MN 82 phần 2/3 (`mn82:21.1`..`34.3`, kệ ngũ ngôn & 4 suy tàn, dq=0) | 113 | `AUDITED` | 3/3 PASS / B=0 | 9 (`0H/3M/6L`) | 9 (`6A/3M/0R`) | 10 | `0 / 1`* | `b1f1f8fc6222` |
| `mn82_b03` | MN 82 phần 3/3 (`mn82:35.1`..`42.55`, 4 pháp yếu lược & kệ kết, dq=0) | 165 | `AUDITED` | 3/3 PASS / B=0 | 9 (`0H/4M/5L`) | 9 (`7A/2M/0R`) | 10 | `0 / 0` | `e9cb93964bc1` |
| `mn83_b01` | MN 83 trọn bài (*Maghadevasutta*, `mn83:0.1`..`21.20`) | 181 | `AUDITED` | 3/3 PASS / B=0 | 15 (`4H/6M/5L`) | 15 (`14A/0M/1R`) | 10 | `0 / 0` | `85968b5b28a3` |
| `mn84_b01` | MN 84 trọn bài (*Madhurasutta*, `mn84:0.1`..`11.6`) | 171 | `AUDITED` | 3/3 PASS / B=0 | 5 (`0H/1M/4L`) | 5 (`4A/1M/0R`) | 9 | `0 / 0` | `46e85f92b658` |
| **TỔNG `phase3_08`** | **`MN 77`–`MN 84` (`8` bài kinh)** | **1.837** | **14/14 `AUDITED`** | **42/42 PASS / B=0** | **154** (`6H/42M/106L`) | **154** (`115A/32M/7R`) | **137** | **`0 / 3`*** | — |

*\*Ghi chú về 3 cảnh báo mềm `NEGATION_REVIEW` trên Gate 2: cả 3 đều là dương tính giả do đại từ enclitic `no` (“chúng ta”, KHÔNG phải phủ định `no`) tại `mn77:6.64`, `mn77:6.69` và `mn82:23.4` — đã giải trình đầy đủ trong từng `audit_log.json`.*

- **Khớp khóa 1–1 & cân bằng ngoặc đọc ngược độc lập (trọn `8/8` bài kinh `MN 77`–`MN 84`, `min=0/0/0`, `end=0/0/0`, `strq=0`, `bad=0`, `empty=0`):**
  - `mn77`: `390/390` | `DQ=20/20`, `SQ=61/61`, `PR=1/1` | `PASS`
  - `mn78`: `162/162` | `DQ=5/5`, `SQ=8/8`, `PR=0/0` | `PASS`
  - `mn79`: `200/200` | `DQ=70/70`, `SQ=33/33`, `PR=2/2` | `PASS`
  - `mn80`: `101/101` | `DQ=28/28`, `SQ=18/18`, `PR=14/14` | `PASS`
  - `mn81`: `198/198` | `DQ=26/26`, `SQ=36/36`, `PR=1/1` | `PASS`
  - `mn82`: `434/434` | `DQ=80/80`, `SQ=33/33`, `PR=1/1` | `PASS`
  - `mn83`: `181/181` | `DQ=6/6`, `SQ=33/33`, `PR=0/0` | `PASS`
  - `mn84`: `171/171` | `DQ=45/45`, `SQ=16/16`, `PR=2/2` | `PASS`
- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`30.604` mệnh đề chuẩn** (tăng **`+1.209`** mệnh đề chuẩn mới trong `phase3_08`, từ mốc `29.395` cuối `phase3_07`: đợt 1 `+439`, đợt 2 `+372`, đợt 3 `+398`).
- **Tổng tích lũy toàn dự án đến cuối `phase3_08`:** **`298/298` lô** (`249` `PUBLISHED` + `49` `AUDITED`), **`419/419` bài kinh** (`385` `PUBLISHED` + `34` `AUDITED`), **`894/894` Subagent T1–R1–T2 (+ `1` Subagent xuất bản 2H) `0%` nén ngữ cảnh**, **`45.314` phân đoạn Bilara duy nhất**, **`30.604` mệnh đề TM chuẩn**.

---

## 2. Hạ Tầng Đã Cập Nhật & Các Khóa Đồng Bộ Ngữ Văn (`MN 77`–`MN 84`)

### A. Hạ tầng pipeline đã cập nhật trong `phase3_08`
- `config.py`: đã bổ sung khóa vagga `raja` (Phẩm 4: Phẩm Vua *Rājavagga*) vào `MN_VAGGA_NAMES`, đăng ký `mn77`–`mn84` vào `_MN_SPECS` (chuẩn hóa chính tả Mahāsaṅgīti: `Mahāsakuludāyisutta`, `Samaṇamuṇḍikasutta`, `Cūḷasakuludāyisutta`, `Vekhanasasutta`, `Ghaṭikārasutta`, `Raṭṭhapālasutta`, `Maghadevasutta`, `Madhurasutta`), thêm `14` lô nguyên tử `phase3_08` (`max 181 segs/lô`, ranh giới sạch `dq=0, sq=0` cho `mn77_b01`, `mn78`, `mn79`, `mn80`, `mn82`, `mn83`, `mn84`; `mn77_b02/b03` & `mn81_b01/b02` nối lời thoại dài `DQ=+1/-1` cân bằng tuyệt đối toàn bài) vào `PHASE3_BATCHES`.
- `audit_gate.py`: đã bổ sung `6` quy tắc số học đặc thù `MN 78`/`MN 81`/`MN 83`/`MN 84` (`pañcamattehi paribbājakasatehi`=500, `pañcamattāni taṇḍulavāhasatāni`=500, `caturāsītivassasahassāni`=84.000 năm, `caturāsītirājasahassāni`=84.000 vị vua, `sahassayutta`=1.000 tuấn mã, `dasasu yojanesu`=10 do-tuần) và `18` quy tắc dấu phụ danh từ riêng / tên kinh Mahāsaṅgīti (kiểm chứng `SELF-MATCHES: 0`).

### B. Các hiệu đính & đồng bộ học thuật nổi bật (`MN 77`–`MN 84`)
- **Chuẩn hóa danh từ riêng & tựa kinh Mahāsaṅgīti (sửa lỗi dị bản & số hóa bản cũ):**
  - `MN 77` & `MN 79`: chuẩn tựa Việt `Đại Kinh Sakuludāyi` (`Mahāsakuludāyisutta`) / `Tiểu Kinh Sakuludāyi` (`Cūḷasakuludāyisutta`), nhân danh chủ cách MS `Sakuludāyī` / `Udāyī`; sửa `Anugara` → `Annabhāra` (`mn77:2.2`).
  - `MN 78`: chuẩn MS **`Samaṇamuṇḍika` / `Samaṇamuṇḍikasutta`** (không dùng `Samanamandika`); `mn78:1.3` = **500** du sĩ (`pañcamattehi paribbājakasatehi`, bản cũ ghi 300); khôi phục `chánh nghiệp của bậc vô học` (`14.2`, đủ 10/10 pháp); đồng bộ `thapati` = `thợ mộc trưởng` (`75/75`) và hiệu đính `no ca sīlamayo` → `không đồng nhất mình với giới hạnh` (`11.12`).
  - `MN 79` & `MN 80`: đồng bộ toàn bộ mạch quang sắc / ngọc lưu ly (`abhido` → `vào khoảng nửa đêm/giữa trưa`, đã rà khớp cả `mn79:17.2` ↔ `mn80:9.2–10.2`), sửa `sācariyakā` → `cùng với vị thầy của mình` (`mn79:26.2`), `udañcaniko` → `cái gáo múc nước` (`mn79:46.4`); giữ chuẩn MS **`Vekhanasa` / `Vekhanasasutta`** (1 chữ `s`, không `Vekhanassa`), hoàn tất Kết Phẩm 3 *Paribbājakavagga* & *Tassuddānaṁ* 10 tên kinh (`mn80:18.1`–`18.4`).
  - `MN 81`: giữ chuẩn MS **`Vegaḷiṅga`** (không `Vebhaliṅga`), sửa `ovaṭṭikā` (`8.1/8.5` → `nếp vải quấn ngang hông`), `mūsikukkaro` (`18.13` → `ụ đất chuột đùn`), tách đủ 2 lần viếng thăm (`mn81:19` cơm nồi vs `mn81:20` cháo lúa mạch), đồng bộ `paṇḍupuṭakassa sālino` theo *Papañcasūdanī* thành `gạo sāli ủ bọc màu vàng nhạt` xuyên suốt `16.1`, `22.1`, `22.3`, khóa **500** xe gạo (`22.1/22.3`).
  - `MN 82`: giữ chuẩn MS **`Raṭṭhapāla`** (không dấu nặng dưới `h`), `Thullakoṭṭhika`, `Korabya` (không `Koravya`), `Migacīra` (chữ `a` ngắn); sửa 1 HIGH (`6.9` `tathā karissāmi yathā`), sửa `aṭṭhāpadakatā kesā` = **tám** lọn tóc (bản cũ nhầm 7, `25.13`), tròn 24/24 dòng kệ ngũ ngôn (`25.1`–`25.24`), sửa `mahallako` (`38.11` → `già lão`), bỏ chữ chèn ngoài gốc `bệnh phong` (`39.7`), sửa `dhanadhaññaṁ` (`41.13/41.28` → `tài sản và lúa gạo` thay `ngà voi`), sửa `no amarā` (`42.16`) & `mīyamānassa` (`42.21`).
  - `MN 83`: giữ chuẩn MS **`Maghadeva` / `Maghadevasutta`** (không dùng `Makhādeva` trong chính văn), khóa **84.000** năm (`16×`), **84.000 vị vua** (`10.1`, sửa lỗi bản cũ dịch thành "84.000 năm"), cỗ xe thắng **1.000** tuấn mã (`7×`); sửa 4 HIGH `purisayuge vattamāne` (`4.18, 8.10, 16.23, 21.15` → `trong thế hệ người nào đang hiện hữu`, khắc phục nhầm `cặp hai người`), sửa 6 MEDIUM xưng hô Thiên chủ Đế-thích gọi vua Nimi (`Này Đại vương`), khôi phục `21.7–21.8` bị sót ở bản cũ.
  - `MN 84`: giữ chuẩn MS `Madhurā` / `Madhurasutta`, `Avantiputta`, `Gundāvana`; khôi phục phân đoạn **100 do-tuần** (`11.3`), `rattūparato` (`kiêng ăn ban đêm`), sắc thái nhượng bộ `parinibbutampi` (`11.4` → `dẫu Ngài đã nhập Niết-bàn`), sửa lỗi `Sudda` → `Sát-đế-lỵ` (`9.6`) và `jāpeyyāma` → `phạt vạ` (`8.6/8.14`).

---

## 3. Kế Hoạch Triển Khai Phiên Kế Tiếp (`phase3_09` — Trung Bộ Tập 2 *Majjhimapaṇṇāsa*: `MN 85`–`MN 93`)

- **Phạm vi `phase3_09` (theo `campaign_queue.json`):** Tập 2 Trung 50 Kinh (*Majjhimapaṇṇāsa*, `MN 51`–`MN 100`) phần 4/5 — **`mn85..mn93` (`9` bài kinh, `2.127` phân đoạn Bilara)**:
  - Hoàn tất Phẩm 4 *Rājavagga* (`MN 85`–`MN 90`, gồm `Tassuddānaṁ` ở `mn90`).
  - Mở đầu Phẩm 5 *Brāhmaṇavagga* (`MN 91`–`MN 93`).
- **Mốc xuất bản:** `publish_milestone = null` (mốc xuất bản Tập 2 `PUBLISH_MN_PANNASA2` nằm tại `phase3_10`, ngay sau khi hoàn tất `MN 94`–`MN 100`).
- **Các bước bắt buộc khi bắt đầu `phase3_09`:**
  1. Khảo sát ranh giới sạch (`dq=0, sq=0`) cho `mn85..mn93`, thêm khóa vagga `brahmana` (Phẩm 5: Phẩm Bà-la-môn *Brāhmaṇavagga*) vào `MN_VAGGA_NAMES`, đăng ký `mn85`–`mn93` vào `_MN_SPECS`, chia lô nguyên tử `<= 190`–`200` đoạn với `"phase": "phase3_09"` trong `config.py`.
  2. Bổ sung quy tắc số học & dấu phụ danh từ riêng Mahāsaṅgīti đặc thù `MN 85`–`MN 93` (như `Bodhirājakumāra`, `Aṅgulimāla`, `Bāhitika`, `Dhammacetiya`, `Kaṇṇakatthala`, `Brahmāyu`, `Sela`, `Assalāyana`, `32` tướng đại nhân ở `mn91`...) vào `audit_gate.py` (kiểm `SELF-MATCHES: 0` sau khi thêm!).
  3. Chạy `fetch_resources.py --phase phase3_09` & `prepare_batch.py --phase phase3_09` (kế thừa **`30.604`** mệnh đề TM chuẩn).
  4. Thực thi đủ 7 Chốt chặn theo từng đợt song song `3–5` lô (T1 → `check_compaction.py` + `audit_gate.py --batch <bid> --gate 1` + `--blind-r1` → R1-BLIND mù tuyệt đối → `check_compaction.py` → T2 → `check_compaction.py` + `audit_gate.py --batch <bid> --gate 2` → đồng bộ TM). Bảo vệ trần token `< 200k` (dùng `--mid-phase-handoff` nếu phiên chạm `~170k–190k`).
  5. Kiểm chứng đọc ngược trọn `9/9` bài kinh `MN 85`–`MN 93`, cập nhật `translation_state.json`, ghi `HANDOFF_PHASE3_10.md` và chạy `auto_relay.py --handover --completed-phase phase3_09 --handoff-file HANDOFF_PHASE3_10.md`.

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (`phase3_09` — Trung Bộ Kinh `MN 85`–`MN 93`)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\HANDOFF_PHASE3_09.md và 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) để tiếp tục Tập 2 Trung Bộ Kinh (Majjhimapaṇṇāsa), Phiên phase3_09 (mn85..mn93, 9 bài kinh, 2.127 phân đoạn): khảo sát ranh giới sạch và bổ sung vagga brahmana + mn85–mn93 + các lô nguyên tử phase3_09 (<= 190 đoạn/lô) vào config.py, bổ sung quy tắc số học & dấu phụ danh từ riêng MN 85–MN 93 vào audit_gate.py (kiểm self-match regex), chạy fetch_resources.py --phase phase3_09 và prepare_batch.py --phase phase3_09 (kế thừa canonical_tm.json 30.604 mệnh đề), thực thi đủ 7 Chốt chặn (T1–R1 mù–T2 + 2 Cổng cơ học + 0% nén ngữ cảnh), đồng bộ TM sau mỗi đợt, kiểm chứng đọc ngược mn85–mn93, rồi khóa sổ sang HANDOFF_PHASE3_10.md qua auto_relay.py --handover.
```
