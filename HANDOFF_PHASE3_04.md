# HỒ SƠ KHÓA SỔ PHA `phase3_03` (TRUNG BỘ KINH `MN 24`–`MN 35`) — BÀN GIAO PHIÊN `phase3_04` (`HANDOFF_PHASE3_04.md`)

- **Ngày khóa sổ `phase3_03`:** `2026-12-21`
- **Phiên thực hiện `phase3_03`:** `conversation://0ffa781f-e5b7-4b13-ba67-3d85252d02fd`
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Giai đoạn 3 — Phiên `phase3_03` (`MN 24`–`MN 35`, phần cuối *Opammavagga* `mn24–mn30` + đầu *Mahāyamakavagga* `mn31–mn35`, `16` lô nguyên tử, `2.134` phân đoạn):** **HOÀN TẤT KIỂM ĐỊNH 100%** (`16/16` lô `AUDITED`, `12/12` bài kinh `AUDITED`, `48/48` Subagent T1–R1–T2 + chính phiên điều phối đều `0%` nén ngữ cảnh, `16/16` gói R1-BLIND xác minh `100%` mù tuyệt đối trên `transcript.jsonl`, `0` lỗi cứng Gate 2 trên toàn bộ 16 lô, khớp khóa Bilara 1–1 tuyệt đối `2.134/2.134` đoạn, cân bằng ngoặc kép/đơn/tròn `diff=0/0/0` và `min_depth=0/end_depth=0` trên cả `12/12` bài kinh, `0` ngoặc thẳng, `0` lỗi Hiến pháp/vệ sinh bản giao).
- **Mốc xuất bản:** Chưa đặt ở phiên này (`publish_milestone = null`; mốc xuất bản trọn Tập 1 *Mūlapaṇṇāsa* `MN 1`–`MN 50` nằm tại `phase3_05`).

---

## 1. Bảng Khóa Sổ Chi Tiết Pha `phase3_03` (`MN 24`–`MN 35` — Đã Kiểm Định & Đọc Ngược 100%)

| Lô | Phạm vi kinh | Số đoạn | Trạng thái | Subagent `0%` Compact | R1-BLIND (`H/M/L`) | T2 Phán quyết (`A/M/R`) | Chú thích ngữ văn | Gate 2 (Cứng/Mềm) | SHA-256 (12 ký tự) |
|---|---|---:|---|---|---|---|---:|---|---|
| `mn24_b01` | MN 24 trọn bài (*Rathavinītasutta*, Puṇṇa Mantāṇiputta & Xá-lợi-phất, 7 trạm xe) | 139 | `AUDITED` | 3/3 PASS | 19 (`0H/4M/15L`) | 19 (`5A/11M/3R`) | 10 | `0 / 1`* | `07d98261c690` |
| `mn25_b01` | MN 25 phần 1/2 (*Nivāpasutta*, `mn25:0.1`..`6.42`: thợ săn & 4 đàn nai) | 93 | `AUDITED` | 3/3 PASS | 8 (`0H/0M/8L`) | 8 (`6A/1M/1R`) | 9 | `0 / 0` | `80d42ae218e0` |
| `mn25_b02` | MN 25 phần 2/2 (`mn25:7.1`..`20.5`: 4 hạng Sa-môn/Bà-la-môn & Kết kinh) | 106 | `AUDITED` | 3/3 PASS | 9 (`0H/1M/8L`) | 9 (`5A/2M/2R`) | 10 | `0 / 0` | `92b90cd4d132` |
| `mn26_b01` | MN 26 phần 1/2 (*Pāsarāsisutta*, `mn26:0.1`..`19.16`: Rammaka, Āḷāra, Uddaka, Thành đạo) | 174 | `AUDITED` | 3/3 PASS | 15 (`0H/2M/13L`) | 15 (`10A/2M/3R`) | 10 | `0 / 7`* | `9d93f05322aa` |
| `mn26_b02` | MN 26 phần 2/2 (`mn26:20.1`..`42.8`: Sahampati, Upaka, nhóm 5 Tỷ-kheo & Kết kinh) | 191 | `AUDITED` | 3/3 PASS | 16 (`0H/2M/14L`) | 16 (`10A/1M/5R`) | 10 | `0 / 0` | `1ee62dd0144e` |
| `mn27_b01` | MN 27 phần 1/2 (*Cūḷahatthipadopamasutta*, `mn27:0.1`..`10.23`: Jāṇussoṇi, Pilotika, dấu chân voi) | 99 | `AUDITED` | 3/3 PASS | 11 (`0H/2M/9L`) | 11 (`6A/5M/0R`) | 9 | `0 / 0` | `de0700f8dcbf` |
| `mn27_b02` | MN 27 phần 2/2 (`mn27:11.1`..`27.6`: Giới, Định, Tam minh & Kết kinh) | 102 | `AUDITED` | 3/3 PASS | 8 (`0H/1M/7L`) | 8 (`4A/4M/0R`) | 10 | `0 / 0` | `f96c72754307` |
| `mn28_b01` | MN 28 trọn bài (*Mahāhatthipadopamasutta*, Xá-lợi-phất giảng tứ đại & Tứ Thánh Đế) | 166 | `AUDITED` | 3/3 PASS | 16 (`0H/1M/15L`) | 16 (`6A/4M/6R`) | 10 | `0 / 0` | `d7a9b05a6e5e` |
| `mn29_b01` | MN 29 trọn bài (*Mahāsāropamasutta*, Gijjhakūṭa, Devadatta & 5 tầng lõi cây) | 181 | `AUDITED` | 3/3 PASS | 10 (`0H/0M/10L`) | 10 (`3A/2M/5R`) | 9 | `0 / 0` | `add330e2f57d` |
| `mn30_b01` | MN 30 trọn bài (*Cūḷasāropamasutta*, Piṅgalakoccha, Kết Phẩm 3 *Opammavagga* & *Uddāna*) | 163 | `AUDITED` | 3/3 PASS | 8 (`0H/1M/7L`) | 8 (`3A/4M/1R`) | 10 | `0 / 0` | `b1e23a2bea15` |
| `mn31_b01` | MN 31 trọn bài (*Cūḷagosiṅgasutta*, Anuruddha, Nandiya, Kimila & Dīgha Parajana) | 147 | `AUDITED` | 3/3 PASS | 10 (`1H/1M/8L`) | 10 (`8A/1M/1R`) | 9 | `0 / 4`* | `1b0d1704e954` |
| `mn32_b01` | MN 32 trọn bài (*Mahāgosiṅgasutta*, 6 vị Đại đệ tử luận rừng sālā Gosiṅga) | 168 | `AUDITED` | 3/3 PASS | 8 (`0H/0M/8L`) | 8 (`1A/3M/4R`) | 10 | `0 / 1`* | `4a3e9b6caf98` |
| `mn33_b01` | MN 33 trọn bài (*Mahāgopālakasutta*, 11 chi phần bất thành tựu & thành tựu) | 118 | `AUDITED` | 3/3 PASS | 12 (`0H/0M/12L`) | 12 (`6A/1M/5R`) | 9 | `0 / 0` | `60291e7b1b3f` |
| `mn34_b01` | MN 34 trọn bài (*Cūḷagopālakasutta*, Ukkacelā bờ sông Gaṅgā & kệ kết) | 52 | `AUDITED` | 3/3 PASS | 15 (`0H/1M/14L`) | 15 (`9A/1M/5R`) | 9 | `0 / 0` | `6913ecc8dc67` |
| `mn35_b01` | MN 35 phần 1/2 (*Cūḷasaccakasutta*, `mn35:0.1`..`13.13`: Saccaka, Assaji & tranh luận) | 95 | `AUDITED` | 3/3 PASS | 17 (`0H/4M/13L`) | 17 (`5A/8M/4R`) | 9 | `0 / 0` | `bf8de54be558` |
| `mn35_b02` | MN 35 phần 2/2 (`mn35:14.1`..`30.8`: Vajirapāṇi, phá ngã chấp ngũ uẩn & Kết kinh) | 140 | `AUDITED` | 3/3 PASS | 19 (`0H/0M/19L`) | 19 (`11A/4M/4R`) | 10 | `0 / 0` | `5539bc4018be` |
| **TỔNG `phase3_03`** | **`MN 24`–`MN 35` (`12` bài kinh)** | **2.134** | **16/16 `AUDITED`** | **48/48 PASS** | **201** (`1H/20M/180L`) | **201** (`98A/54M/49R`) | **153** | **`0` cứng / `13` giả*** | — |

*\* Toàn bộ `13` cảnh báo mềm (`mn24:9.1`; `mn26:4.9, 15.12, 15.23, 15.26, 16.12, 16.23, 16.26`; `mn31:4.4, 4.6, 7.10, 7.22`; `mn32:10.4`) đều là báo động giả `NEGATION_REVIEW` đối với đại từ sở hữu/enclitic Pāli `no` ("chúng tôi / chúng ta / chúng con / cho chúng ta"), đã được T2 phán quyết `FALSE_POSITIVE` trong `gate1_warning_resolutions` của từng `audit_log`.*

- **Khớp khóa 1–1 & cân bằng ngoặc đọc ngược độc lập (trọn bài `MN 24`–`MN 35`, `min=0/0/0`, `end=0/0/0`):**
  - `mn24`: `139/139` | `“/”=49/49`, `‘/’=21/21`, `(/)=3/3` | `bad=0`, `empty=0` | `PASS`
  - `mn25`: `199/199` | `“/”=12/12`, `‘/’=32/32`, `(/)=2/2` | `bad=0`, `empty=0` | `PASS`
  - `mn26`: `365/365` | `“/”=11/11`, `‘/’=71/71`, `(/)=1/1` | `bad=0`, `empty=0` | `PASS`
  - `mn27`: `201/201` | `“/”=13/13`, `‘/’=35/35`, `(/)=1/1` | `bad=0`, `empty=0` | `PASS`
  - `mn28`: `166/166` | `“/”=7/7`, `‘/’=17/17`, `(/)=4/4` | `bad=0`, `empty=0` | `PASS`
  - `mn29`: `181/181` | `“/”=6/6`, `‘/’=28/28`, `(/)=1/1` | `bad=0`, `empty=0` | `PASS`
  - `mn30`: `163/163` | `“/”=10/10`, `‘/’=28/28`, `(/)=14/14` | `bad=0`, `empty=0` | `PASS`
  - `mn31`: `147/147` | `“/”=36/36`, `‘/’=12/12`, `(/)=0/0` | `bad=0`, `empty=0` | `PASS`
  - `mn32`: `168/168` | `“/”=32/32`, `‘/’=18/18`, `(/)=0/0` | `bad=0`, `empty=0` | `PASS`
  - `mn33`: `118/118` | `“/”=3/3`, `‘/’=5/5`, `(/)=2/2` | `bad=0`, `empty=0` | `PASS`
  - `mn34`: `52/52` | `“/”=4/4`, `‘/’=0/0`, `(/)=0/0` | `bad=0`, `empty=0` | `PASS`
  - `mn35`: `235/235` | `“/”=66/66`, `‘/’=21/21`, `(/)=2/2` | `bad=0`, `empty=0` | `PASS`
- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`24.865` mệnh đề chuẩn** (tăng **`+1.415`** mệnh đề chuẩn mới trong `phase3_03`: `+383` Đợt 1 + `+366` Đợt 2 + `+372` Đợt 3 + `+294` Đợt 4, từ mốc `23.450` cuối `phase3_02`).
- **Tổng tích lũy toàn dự án đến cuối `phase3_03`:** **`230/230` lô** (`183` `PUBLISHED` + `47` `AUDITED`), **`370/370` bài kinh** (`335` `PUBLISHED` + `35` `AUDITED`), **`690/690` Subagent T1–R1–T2 (+ `1` Subagent xuất bản 2H) `0%` nén ngữ cảnh**, **`36.675` phân đoạn Bilara duy nhất**, **`24.865` mệnh đề TM chuẩn**.

---

## 2. Hạ Tầng Đã Cập Nhật & Các Khóa Đồng Bộ Ngữ Văn Liên Kinh (`MN 24`–`MN 35`)

### A. Hạ tầng pipeline đã cập nhật trong `phase3_03`
- `config.py`: đã thêm `"mahayamaka"` vào `MN_VAGGA_NAMES`, đăng ký `mn24`–`mn35` vào `_MN_SPECS`, và `16` lô nguyên tử `phase3_03` (`max 191 segs/lô`) vào `PHASE3_BATCHES`.
- `audit_gate.py`: đã bổ sung 2 quy tắc số học (`satta rathavinītāni`, `ekādasahi aṅgehi`) và 29 quy tắc dấu phụ danh từ riêng / tên kinh Mahāsaṅgīti `MN 24`–`MN 35` (`Mantāṇiputta`, `Jātibhūma/Jātibhūmi`, `Rathavinītasutta`, `Nivāpasutta`, `Pāsarāsisutta`, `Āḷāra`, `Kālāma`, `Sahampati`, `Cūḷahatthipadopamasutta`, `Mahāhatthipadopamasutta`, `Mahāsāropamasutta`, `Cūḷasāropamasutta`, `Gijjhakūṭa`, `Piṅgalakoccha`, `Opammavagga`, `Cūḷagosiṅgasutta`, `Mahāgosiṅgasutta`, `Gosiṅga`, `Giñjakāvasatha`, `Nātika/Ñātika`, `Mahāgopālakasutta`, `Cūḷagopālakasutta`, `Ukkacelā`, `Gaṅgā`, `Mahāyamakavagga`, `Cūḷasaccakasutta`, `Vajirapāṇi`, `Aggivessana`, `Kūṭāgārasālā`).
- `fetch_resources.py` & `prepare_batch.py`: nhận diện động mọi pha `phase3_*` từ `ALL_BATCHES`.

### B. Đồng bộ liên lô & hiệu đính trọng yếu kế thừa sang `MN 36`–`MN 152`
- **Các cặp nối ngoặc kép xuyên ranh giới lô đã kiểm chứng `diff=0`:** `mn25:2.1` → `20.2`, `mn26:4.10` → `42.5`, `mn27:10.1` → `26.7`.
- **Các đồng bộ chéo do Điều phối viên khóa sổ:**
  - `mn25_b01` ↔ `mn25_b02`: đồng bộ nhan đề `mn25:0.2` → **`Kinh Bãi Mồi`** (khớp `mn25:20.5` và 37 lần `bãi mồi`), và `nevāpikaparisā`/`māraparisā` tại `mn25:7.5, 11.27, 11.29, 12.1` → **`đoàn tùy tùng`** (khớp 10 lần ở `mn25_b01`).
  - `mn26_b01` ↔ `mn26_b02` ↔ `mn30_b01` ↔ `canonical_tm.json`: sửa theo phát hiện `R1-01/T2` của `mn30_b01` — **`Pāsarāsi`** = **`Đống Bẫy`** (`pāsa` + `rāsi`, tránh nhầm chữ *mồi* từ *Nivāpa*); đã đồng bộ `mn26:0.2, 32.3, 33.3, 42.8` và `3` mục tương ứng trong `canonical_tm.json`. (Ghi chú tên truyền thống *Ariyapariyesanasutta* / Kinh Thánh Cầu trong `diff_notes`/`audit_log`.)
- **Cảnh báo bẫy TM cũ & dị bản học thuật cần lưu ý trong `phase3_04`:**
  - **Đại từ `"anh"` lọt từ TM cũ:** đã bắt và sửa dứt điểm ở `mn27:9.2` (*anh* → *ông* với Bà-la-môn Jāṇussoṇi) và `mn35:8.2` (*anh* → *ông* với Saccaka; không ghi đè TM dùng chung).
  - **Chủ ngữ sai từ TM cũ `Disvāna bhagavantaṁ etadavoca:`:** tại `mn31:3.3` (`1H`), T1 kế thừa `"Tôn giả bạch Thế Tôn:"` sai chủ ngữ người giữ rừng (`dāyapālo`) — T2 đã sửa dứt điểm thành `"người giữ rừng nói với Thế Tôn:"` (không ghi đè TM dùng chung).
  - **Dấu mở `‘` rơi trong nguyên bản Bilara:** `mn27:20.3` và `mn27:21.3` — đã khôi phục cân bằng `sq_diff=0` chuẩn tiếng Việt và ghi chú đầy đủ.
  - **Điểm sáng ngữ văn từng bài:** `mn24` (`pucchitā` = nêu hỏi, sửa đảo nghĩa MC; 7 trạm xe); `mn25` (`daddulabhakkha` giữ *lúa thô* đồng bộ `dn8/dn25/mn12`, ghi chú dị giải Chú giải *da vụn*; `andhamakāsi māraṁ`); `mn26` (`piṇḍapātapaṭikkanto` đúng trình tự `3.1`, khôi phục `Avekkhassu` `20.19`, đồng bộ 6 tính từ `31.7`, giữ `Uddaka Rāmaputta` ghi chú dị bản `udako`); `mn27` (khôi phục `7.13`, quy chiếu Thiền thứ ba `21.1` & đồng bộ `mn31:14.4`); `mn28` (19/12/4+4/6 đại chủng, `độ sâu bằng` `12.4`, `na icchanti`/`iñjanti`); `mn29` & `mn30` (5 tầng cây `cành lá/vỏ ngoài/vỏ trong/dác cây/lõi cây`, `Quả vậy,` cho `tathā hayaṁ`, Kết Phẩm 3 *Opammavagga* & *Uddāna* đủ 10 bài MN 21–30); `mn31` & `mn32` (giữ `sālā` đồng nhất, 14/14 cặp Mahākassapa, `abhidhammakathā`, `dhātā`, `brūhetā`); `mn33` (11/11 chi phần đối xứng, tránh bẫy `dict_lookup` `kattā/desetā/pītaṁ/mattaṁ`); `mn34` (`pattattha` → *Đạt an ổn, Tỷ-kheo!* `12.14`, kệ 5 tiếng 12/12 dòng); `mn35` (`manasi karohi` = *tác ý* 10/10, ví dụ cây chuối & con cua Dummukha, khôi phục `aggivessana` `30.7`, 3 pháp vô thượng `26.2`).

---

## 3. Kế Hoạch Triển Khai Phiên Kế Tiếp (`phase3_04` — `MN 36`–`MN 48`)

- **Phạm vi `phase3_04` (theo `campaign_queue.json`):** Tập 1 Căn Bản 50 Kinh (*Mūlapaṇṇāsa*) phần 4/5 — **`mn36..mn48` (`13` bài kinh, `2.209` phân đoạn Bilara)**.
- **Hạ tầng cần khởi tạo đầu phiên `phase3_04`:**
  1. Khảo sát số đoạn & ranh giới tiểu mục sạch cho `mn36`–`mn48` (`<= 190` đoạn/lô). Lưu ý `mn36..mn40` thuộc `"mahayamaka"` (đã có trong `MN_VAGGA_NAMES`!), còn `mn41..mn48` mở đầu Phẩm 5 *Cūḷayamakavagga* (cần bổ sung key `"culayamaka"` vào `MN_VAGGA_NAMES`!).
  2. Bổ sung 13 bài `mn36`–`mn48` vào `_MN_SPECS` và các lô nguyên tử `phase3_04` vào `PHASE3_BATCHES` trong `config.py`.
  3. Bổ sung quy tắc số học & dấu phụ danh từ riêng / tên kinh Mahāsaṅgīti đặc thù `MN 36`–`MN 48` (khảo sát trực tiếp từ Bilara `mn36..mn48`: `Mahāsaccakasutta`, `Cūḷataṇhāsaṅkhayasutta`, `Mahātaṇhāsaṅkhayasutta`, `Mahāassapurasutta`, `Cūḷaassapurasutta`, `Sāleyyakasutta`, `Verañjakasutta`, `Mahāvedallasutta`, `Cūḷavedallasutta`, `Cūḷadhammasamādānasutta`, `Mahādhammasamādānasutta`, `Vīmaṁsakasutta`, `Kosambiyasutta` cùng các nhân danh/địa danh thực tế trong từng bài) vào `audit_gate.py`.
  4. Chạy `fetch_resources.py --phase phase3_04` và `prepare_batch.py --phase phase3_04` (kế thừa **`24.865`** mệnh đề TM trong `canonical_tm.json`), thực thi đủ 7 Chốt chặn theo đợt `4` lô song song, rà kỹ các câu TM có đại từ `"anh"` hoặc `"Tôn giả"` lệch chủ ngữ, đồng bộ TM sau mỗi đợt + tái chuẩn bị gói các đợt kế tiếp.
  5. Mốc xuất bản chưa đặt ở `phase3_04` (`publish_milestone = null`; xuất bản trọn Tập 1 *Mūlapaṇṇāsa* `MN 1`–`MN 50` diễn ra tại `phase3_05`). Khi hoàn tất `phase3_04`, ghi `HANDOFF_PHASE3_05.md` và chạy `auto_relay.py --handover --completed-phase phase3_04 --handoff-file HANDOFF_PHASE3_05.md`.

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (`phase3_04` — Trung Bộ Kinh `MN 36`–`MN 48`)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\HANDOFF_PHASE3_04.md và 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) để tiếp tục Giai đoạn 3 (Trung Bộ Kinh — Majjhima Nikāya), Phiên phase3_04 (mn36..mn48, 13 bài kinh, 2.209 phân đoạn): khảo sát ranh giới tiểu mục sạch và bổ sung mn36–mn48 (phần còn lại Phẩm Mahāyamakavagga & đầu Phẩm Cūḷayamakavagga) + các lô nguyên tử phase3_04 (<= 190 đoạn/lô) vào config.py, bổ sung quy tắc số học & dấu phụ danh từ riêng MN 36–MN 48 vào audit_gate.py, chạy fetch_resources.py --phase phase3_04 và prepare_batch.py --phase phase3_04 (kế thừa canonical_tm.json 24.865 mệnh đề), thực thi đủ 7 Chốt chặn (T1–R1 mù–T2 + 2 Cổng cơ học + 0% nén ngữ cảnh), lưu ý rà kỹ các câu TM lệch đại từ/chủ ngữ, đồng bộ TM sau mỗi đợt, kiểm chứng khớp khóa 1–1 & cân bằng ngoặc toàn bài mn36–mn48, rồi khóa sổ sang HANDOFF_PHASE3_05.md qua auto_relay.py --handover.
```
