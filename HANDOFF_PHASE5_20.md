# HỒ SƠ KHÓA SỔ PHA `phase5_19` (`AN 10.1–AN 10.60` — PHẦN 1/4 CHƯƠNG 10–11 *DASAKA–EKĀDASAKA NIPĀTA*) — BÀN GIAO PHA `phase5_20` (`HANDOFF_PHASE5_20.md`)

- **Ngày khóa sổ Pha `phase5_19`:** `2026-12-25`
- **Phiên thực hiện `phase5_19`:** `conversation://302d28eb-e07e-4355-b2d0-18e2c61d5067` (`0%` nén ngữ cảnh; trọn vẹn `14/14` lô `an10_b01..an10_b14` trong một phiên điều phối liền mạch)
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Giai đoạn 5 — Pha `phase5_19` (`an10.1..an10.60`, `60` tệp kinh, `6` phẩm, `14` lô nguyên tử, `2.141` phân đoạn Bilara):** **HOÀN TẤT KIỂM ĐỊNH 100%** (`14/14` lô `AUDITED`, `42/42` Subagent `0%` nén ngữ cảnh, `14/14` gói `R1-BLIND` xác minh mù tuyệt đối `B=0`, `0` lỗi cứng Gate 1 & Gate 2, khớp khóa Bilara 1–1 tuyệt đối `2.141/2.141` đoạn, cân bằng ngoặc kép/đơn `diff=0/0` trên cả `60/60` tệp kinh, `0` ngoặc thẳng, `0` lỗi Hiến pháp/vệ sinh bản giao, `0` lệch tiêu đề).
- **Xuất bản:** Chưa đến mốc xuất bản tập ở pha này (`publish_milestone = null`; thư mục đích đã khai báo sẵn trong `config.py`: `PUBLISH_AN_V6_DIR = 06_Chuong_10_11_Dasaka_Ekadasaka_Nipata_AN10_11`).

---

## 1. Bảng Khóa Sổ Chi Tiết Pha `phase5_19` (`an10_b01..an10_b14` — Đã Kiểm Chứng Đọc Ngược 100%)

| Lô | Phạm vi kinh & Phẩm | Số đoạn | Trạng thái | Subagent `0%` Compact / Mù | R1-BLIND (`H/M/L/I`) | T2 Phán quyết (`A/M/R`) | Chỉnh sửa | Chú thích ngữ văn | Gate 2 (Cứng/Mềm) | SHA-256 (12 ký tự) |
|---|---|---:|---|---|---|---|---:|---:|---|---|
| `an10_b01` | `an10.1..an10.5` (Phẩm 1 *Ānisaṁsavagga* 1/2) | 156 | `AUDITED` | 3/3 PASS / B=0 | 15 (`0H/4M/4L/7I`) | 15 (`8A/1M/6R`) | 86 | 9 | `0 / 0` | `9095d5ae8c47` |
| `an10_b02` | `an10.6..an10.10` (Kết trọn Phẩm 1 *Ānisaṁsavagga* 2/2) | 98 | `AUDITED` | 3/3 PASS / B=0 | 18 (`1H/3M/9L/5I`) | 18 (`11A/3M/4R`) | 31 | 9 | `0 / 0` | `f7b7d42ce296` |
| `an10_b03` | `an10.11..an10.15` (Phẩm 2 *Nāthavagga* 1/2) | 142 | `AUDITED` | 3/3 PASS / B=0 | 17 (`0H/1M/7L/9I`) | 17 (`8A/4M/5R`) | 15 | 10 | `0 / 0` | `714d26cdc181` |
| `an10_b04` | `an10.16..an10.20` (Kết trọn Phẩm 2 *Nāthavagga* 2/2) | 172 | `AUDITED` | 3/3 PASS / B=0 | 19 (`1H/2M/10L/6I`) | 19 (`14A/3M/2R`) | 53 | 10 | `0 / 0` | `80d59a457416` |
| `an10_b05` | `an10.21..an10.23` (Phẩm 3 *Mahāvagga* 1/5) | 163 | `AUDITED` | 3/3 PASS / B=0 | 22 (`4H/2M/11L/5I`) | 22 (`18A/2M/2R`) | 40 | 10 | `0 / 0` | `b68f8fece442` |
| `an10_b06` | `an10.24` (Phẩm 3 *Mahāvagga* 2/5 — *Mahācundasutta*) | 197 | `AUDITED` | 3/3 PASS / B=0 | 13 (`0H/4M/4L/5I`) | 13 (`7A/1M/5R`) | 40 | 9 | `0 / 0` | `85974cd52d1a` |
| `an10_b07` | `an10.25..an10.26` (Phẩm 3 *Mahāvagga* 3/5) | 53 | `AUDITED` | 3/3 PASS / B=0 | 20 (`0H/8M/6L/6I`) | 20 (`13A/2M/5R`) | 25 | 10 | `0 / 0` | `e3f819dcd940` |
| `an10_b08` | `an10.27..an10.28` (Phẩm 3 *Mahāvagga* 4/5 — *Mahāpañhā* 1–2) | 187 | `AUDITED` | 3/3 PASS / B=0 | 16 (`0H/0M/6L/10I`) | 16 (`13A/2M/1R`) | 43 | 10 | `0 / 3*` | `f846f77ba166` |
| `an10_b09` | `an10.29..an10.30` (Kết trọn Phẩm 3 *Mahāvagga* 5/5 — *Kosala* 1–2) | 173 | `AUDITED` | 3/3 PASS / B=0 | 14 (`1H/3M/4L/6I`) | 14 (`10A/2M/2R`) | 18 | 9 | `0 / 0` | `cd6df8fa36ff` |
| `an10_b10` | `an10.31..an10.40` (Trọn Phẩm 4 *Upālivagga*) | 155 | `AUDITED` | 3/3 PASS / B=0 | 23 (`0H/2M/12L/9I`) | 23 (`16A/4M/3R`) | 18 | 10 | `0 / 0` | `d9638454c20f` |
| `an10_b11` | `an10.41..an10.45` (Phẩm 5 *Akkosavagga* 1/2) | 128 | `AUDITED` | 3/3 PASS / B=0 | 12 (`1H/2M/5L/4I`) | 12 (`8A/0M/4R`) | 7 | 10 | `0 / 0` | `00806ae50694` |
| `an10_b12` | `an10.46..an10.50` (Kết trọn Phẩm 5 *Akkosavagga* 2/2) | 180 | `AUDITED` | 3/3 PASS / B=0 | 20 (`0H/2M/12L/6I`) | 20 (`15A/4M/1R`) | 35 | 10 | `0 / 0` | `2fea9ece8621` |
| `an10_b13` | `an10.51..an10.54` (Phẩm 6 *Sacittavagga* 1/2) | 176 | `AUDITED` | 3/3 PASS / B=0 | 16 (`0H/1M/8L/7I`) | 16 (`7A/3M/6R`) | 18 | 9 | `0 / 0` | `61f0ce3b9553` |
| `an10_b14` | `an10.55..an10.60` (Kết trọn Phẩm 6 *Sacittavagga* 2/2 — *Girimānanda*) | 161 | `AUDITED` | 3/3 PASS / B=0 | 27 (`0H/1M/18L/8I`) | 27 (`25A/1M/1R`) | 21 | 10 | `0 / 1*` | `e342367ed061` |
| **TỔNG `phase5_19`** | **`an10.1..an10.60` (`60` tệp kinh, Phẩm 1–6 *AN 10*)** | **2.141** | **14/14 `AUDITED`** | **42/42 PASS / B=0** | **252** (`8H/35M/116L/93I`) | **252** (`173A/32M/47R`) | **450** | **135** | **`0 / 4*`** | — |

- `*` Cả `4` cảnh báo mềm (`NEGATION_REVIEW`) đều là dương tính giả hợp lệ của đại từ/trợ từ enclitic **`no`** (“của chúng tôi / của chúng con”) và đã được giải tỏa đầy đủ trong `gate1_warning_resolutions` của `audit_logs/`: `an10_b08` (`an10.27:3.5, 6.2, 7.5`) và `an10_b14` (`an10.58:1.3`).
- **Hậu kiểm đọc ngược toàn bài `an10.1..an10.60`:** `TOTAL_UNIQUE_SEGS=2.141/2.141`, `KD=[]`, `EMPTY=[]`, `BAD_Q=[]` (`diff=0/0` trên cả `60/60` tệp kinh), `SQ=[]`, `BAD_CHAR=[]`, `AI_HITS=[]`, `TITLE_PARENS=[]`, `TITLE_DRIFT=[]`.
- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`80.069` mệnh đề chuẩn** (tăng **`+1.089`** mệnh đề mới so với mốc `78.980` cuối `phase5_18`: `+402` Đợt 1 + `+350` Đợt 2 + `+337` Đợt 3).
- **Hạ tầng đã cập nhật:**
  - `config.py`: `PUBLISH_AN_V6_DIR`, `AN_NIPATA_NAMES["an10"]`, `6` mục `AN_VAGGA_NAMES` (`an10` Phẩm 1–6), `_AN_PHASE5_19_SPECS` (`60` tệp kinh, đã đồng bộ 3 tiêu đề `:0.3` sau T2: `an10.2` → *Kinh Không Cần Khởi Ý*, `an10.8` → *Kinh Thiền*, `an10.33` → *Kinh Ban Xử Đoán Tranh Sự*), `14` lô `an10_b01..an10_b14`.
  - `audit_gate.py`: `NUMBER_RULES = 323` (`+5` quy tắc: `cattāri mahāsamuddasahassāni`, `cattāri mahārājasahassāni`, `sahassī lokadhātu`, `kahāpaṇasataṁ kahāpaṇasahassaṁ`, `vassasatāyuko vassasatajīvī`), `PROPER_NOUN_DIACRITICS = 1.797` (`+17` mục danh từ riêng `an10.1..60`, `0` self-hit).
- **Tổng tích lũy toàn dự án đến cuối `phase5_19`:** **`957/957` lô** (`943` `PUBLISHED` + `14` `AUDITED`) | **`3.526/3.526` tệp kinh** (`3.466` `PUBLISHED` + `60` `AUDITED`) | **`0` lô tồn đọng**.

---

## 2. Các Hiệu Đính Ngữ Văn Trọng Yếu & Chuẩn Khóa Đã Chốt (`phase5_20` Kế Thừa)

- **Chuẩn tiêu đề khóa cứng `AN 10`:** `:0.1 = "Tăng Chi Bộ 10"` (không chèn số bài vào `:0.1`), `:0.2` = `"<số>. Phẩm <tên>"`, `:0.3` thuần Việt khớp `config.py` (không ngoặc đơn; giữ `Tôn Giả` trước tên đệ tử theo chuẩn AN 9–10).
- **Tách bạch thuật ngữ cốt lõi Hiến pháp `v1.1.0-LOCKED`:**
  - `cetanā` → **`khởi ý`** (`an10.2:0.3` *Kinh Không Cần Khởi Ý*, đồng bộ `an10.10:4.1` *uddāna*), tách rạch ròi với `manasikāra` → **`tác ý`** (`an10.58:3.4`).
  - `jhāna` → **`thiền`** (`an10.8:0.3` *Kinh Thiền*), tách với `samādhi` → *định*.
  - `upanisa` → thống nhất **`y chỉ`** (`an10.3–10.5`), sửa cú pháp `hatūpaniso hoti` và đảo nghĩa `avippaṭisāravipannassa`.
  - `muttāni` (`an10.20:7.4`) → **`xả bỏ`** (tránh va chạm `vimutti` *giải thoát*), `majjhimā` (`an10.18`) → **`trung lạp`**, `makkha` → **`phủ nhận công đức của người khác`**, `paḷāsa` → **`lấn lướt`** (`an10.23–24`).
- **Sửa lỗi nặng `H` & bẫy số học/HTMC:**
  - `an10_b05` (`an10.23:8.1/8.10/8.12/8.21`): **4 lỗi `H`** phạm vi phủ định `nābhibhuyya iriyati` → **`không chế ngự và không tiếp tục chi phối`**, khôi phục hô ngữ thứ hai ở 20 điệp khúc Như Lai lực (`an10.21–22`).
  - `an10_b07` (`an10.26`): chỉnh cú pháp kệ `Kumāripañhesu` (`pattiṁ/santiṁ`, `piyasātarūpaṁ`), `abhinibbattesuṁ` → *đã tác thành sự tái sinh*, `khả lạc` cho `sāta`.
  - `an10_b08` (`an10.27–28`): sửa lỗi `akusalesu kammapathesu` (*Mười bất thiện nghiệp đạo* ở `27:19.5` vs thiện nghiệp đạo ở `28:9.5`), đồng bộ `sammadatthaṁ abhisamecca` (*thấu suốt mục đích*).
  - `an10_b09` (`an10.29–30`): **`[H] an10.29:20.2`** bổ sung chữ `phi` (**`Phi tưởng phi phi tưởng xứ`**); khóa số học `2.2–2.3` (`bốn ngàn đại dương`, `bốn ngàn đại vương`, `một ngàn thế giới`); sửa lỗi HTMC `vuddhasīlo` ≠ *Phật giới* → *giới hạnh thuần thục* (`30:5.1`).
  - `an10_b10` (`an10.31–40`): neo 1–1 MS giải quyết toàn bộ **lệch số/gộp tách bài của HTMC** (`an10.32..40`), đổi `an10.33:0.3` → **`Kinh Ban Xử Đoán Tranh Sự`** (`ubbāhikā`), đủ *uddāna* Phẩm 4.
  - `an10_b11`–`b12` (`an10.41–50`): khôi phục `an10.43` (HTMC chép nhầm `an10.42`); **`[H] an10.45:5.1`** `pattheti` → **`rắp tâm mưu hại`** (theo nghĩa 2 DPD *antaraṁ passitvā ghātetuṁ icchati*); `an10.46` = dòng họ **Thích-ca / Sakya** (không nhầm Thiên chủ Đế-thích), đủ `100/1.000 kahāpaṇa`, `100` năm, `100/10.000/100.000` năm, `8` ngày đêm; `Uposatha` → *Bố-tát*; trọn *uddāna* + *Paṭhamo paṇṇāsako samatto*.
  - `an10_b13`–`b14` (`an10.51–60`): gỡ bẫy TM (`tịch chỉ` → *chỉ tịnh*, `phản tỉnh` → *quán sát*); `an10.60` (*Girimānanda*): `opakkamikā ābādhā` → *các bệnh do tác động bạo lực*, `kilāso` → *bệnh bạch biến*, đủ 31 thể trược, 49 mục bệnh, 16 bước `ānāpānassati` và trọn *uddāna* Phẩm 6.
- **Lưu ý kiểm tra ngữ cảnh TM cho `phase5_20`:** Đã phát hiện và tránh 3 bẫy TM lệch ngữ cảnh ở `an10.4:2.3`, `an10.23:7.11` và `an10.30:2.3–2.4` — các pha tiếp theo luôn kiểm tra ngữ cảnh trước khi ghép `tm_matches.json`.

---

## 3. Kế Hoạch Triển Khai Pha `phase5_20` (`AN 10.61–AN 10.111` — Phần 2/4 Chương 10–11)

- **Phạm vi từ `campaign_queue.json`:** `an10.61..an10.111` (**`51` tệp kinh**, **`2.167` phân đoạn Bilara**; `publish_milestone = null`).
- **Các bước đầu pha `phase5_20`:**
  1. Khảo sát ranh giới kinh/phẩm sạch của `an10.61..an10.111`, bổ sung `AN_VAGGA_NAMES` tương ứng (`an10` Phẩm 7–11), `_AN_PHASE5_20_SPECS` (`51` tệp kinh), và các lô nguyên tử `<= 190–200` đoạn (`an10_b15..`) với `phase = "phase5_20"` trong `config.py`.
  2. Kiểm tra `an10.61..an10.111` về các chỗ lệch số/tên tệp HTMC (nếu có) và bổ sung quy tắc số học & dấu phụ Pāli MS đặc thù vào `audit_gate.py`.
  3. Chạy `fetch_resources.py --phase phase5_20` và `prepare_batch.py --phase phase5_20` (thừa kế **`80.069`** mệnh đề `canonical_tm.json`).
  4. Thực thi đủ 7 Chốt chặn (`T1 → check_compaction + Gate 1 + --blind-r1 → R1-BLIND → check_compaction + B=0 → T2 → check_compaction + Gate 2`), đồng bộ TM sau mỗi đợt; **nếu tiến gần `170k–190k` tokens thì tách giữa pha (`--mid-phase-handoff`)**.
  5. Khi `100%` lô `phase5_20` đạt `AUDITED`: kiểm chứng đọc ngược toàn bộ `51` tệp kinh, cập nhật `translation_state.json`, ghi `HANDOFF_PHASE5_21.md` rồi chạy `auto_relay.py --handover --completed-phase phase5_20 --handoff-file HANDOFF_PHASE5_21.md`.

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (Bắt Đầu Pha `phase5_20`)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\AUTO_RELAY_PROTOCOL.md, 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) và HANDOFF_PHASE5_20.md để triển khai pha phase5_20 (Tăng Chi Bộ Chương 10–11, an10.61..an10.111 — 51 tệp kinh, 2.167 phân đoạn Bilara): khảo sát ranh giới kinh/phẩm sạch và bổ sung AN_VAGGA_NAMES, _AN_PHASE5_20_SPECS và các lô nguyên tử <= 190–200 đoạn (an10_b15..) trong config.py (chuẩn tiêu đề AN 10 :0.1 = "Tăng Chi Bộ 10"), bổ sung quy tắc số học/dấu phụ đặc thù vào audit_gate.py, chạy fetch_resources.py & prepare_batch.py (thừa kế 80.069 mệnh đề canonical_tm.json), thực thi đủ 7 Chốt chặn (T1–R1 mù tuyệt đối–T2 + Gate 1/2 + 0% nén ngữ cảnh), đồng bộ TM sau mỗi đợt, kiểm chứng đọc ngược toàn bộ 51 tệp kinh, ghi HANDOFF_PHASE5_21.md rồi chạy auto_relay.py --handover --completed-phase phase5_20 --handoff-file HANDOFF_PHASE5_21.md.
```