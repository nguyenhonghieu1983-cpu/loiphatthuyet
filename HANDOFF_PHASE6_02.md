# HỒ SƠ KHÓA SỔ PHA `phase6_01` (`Thag 1.1–Thag 3.15`) — BÀN GIAO PHA `phase6_02` (`HANDOFF_PHASE6_02.md`)

- **Ngày khóa sổ Pha `phase6_01`:** `2026-12-25`
- **Phiên thực hiện `phase6_01`:** `conversation://6a8fc32d-2c97-4de8-8a20-28abee74ba47` (`0%` nén ngữ cảnh; ước tính `~146.1k` tokens — hoàn tất trọn vẹn `19/19` lô `thag1_b01..thag1_b12`, `thag2_b01..thag2_b05`, `thag3_b01..thag3_b02` trong một phiên điều phối liền mạch)
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Giai đoạn 6 — Pha `phase6_01` (`thag1.1..thag3.15`, `184` bài kệ, `19` lô nguyên tử, `2.177` phân đoạn Bilara):** **HOÀN TẤT KIỂM ĐỊNH 100%** (`19/19` lô `AUDITED`, `184/184` bài kệ `AUDITED`, `57/57` Subagent `0%` nén ngữ cảnh, `19/19` gói `R1-BLIND` xác minh mù tuyệt đối `B=0`, `0` lỗi cứng Gate 1 & Gate 2; `4` cảnh báo mềm `NEGATION_REVIEW` đều là dương tính giả đại từ hậu đặt `no` = *chúng tôi / chúng ta / của chúng ta* ở `thag1_b12` [1], `thag2_b03` [2], `thag2_b05` [1], đã giải tỏa đủ `4/4` trong `gate1_warning_resolutions`).
- **Mốc Xuất bản:** Chưa đến mốc xuất bản (`publish_milestone = null`; xuất bản trọn bộ *Theragāthā* tại cuối `phase6_04`).
- **Giai đoạn kế tiếp:** **Giai đoạn 6 (`GD6_THAG_THIG`) — Pha `phase6_02`: Trưởng Lão Tăng Kệ (*Theragāthā*) (`thag3.16..thag15.1`, `62` bài kệ, `2.136` phân đoạn Bilara — Phần 2/4 của *Theragāthā*)**.

---

## 1. Bảng Khóa Sổ Chi Tiết Pha `phase6_01` (`thag1_b01..thag3_b02` — Đã Kiểm Chứng & `AUDITED` 100%)

| Lô | Phạm vi kinh & Phẩm | Số đoạn | Trạng thái | Subagent `0%` Compact / Mù | R1-BLIND (`H/M/L/I`) | T2 Phán quyết (`A/M/R`) | Chỉnh sửa | Chú thích ngữ văn | Gate 2 (Cứng/Mềm) | SHA-256 (12 ký tự) |
|---|---|---:|---|---|---|---|---:|---:|---|---|
| `thag1_b01` | `thag1.1..thag1.10` (Trọn Phẩm 1 *Ekakanipāta*) | 115 | `AUDITED` | 3/3 PASS / B=0 | 25 (`0H/5M/13L/7I`) | 25 (`17A/7M/1R`) | 24 | 10 | `0 / 0` | `f129741bb3b3` |
| `thag1_b02` | `thag1.11..thag1.20` (Trọn Phẩm 2 *Ekakanipāta*) | 104 | `AUDITED` | 3/3 PASS / B=0 | 24 (`0H/2M/11L/11I`) | 24 (`13A/7M/4R`) | 21 | 10 | `0 / 0` | `caef6b33ec66` |
| `thag1_b03` | `thag1.21..thag1.30` (Trọn Phẩm 3 *Ekakanipāta*) | 100 | `AUDITED` | 3/3 PASS / B=0 | 12 (`0H/1M/5L/6I`) | 12 (`5A/7M/0R`) | 11 | 10 | `0 / 0` | `d066ad9b4dd2` |
| `thag1_b04` | `thag1.31..thag1.40` (Trọn Phẩm 4 *Ekakanipāta*) | 102 | `AUDITED` | 3/3 PASS / B=0 | 13 (`0H/3M/7L/3I`) | 13 (`6A/7M/0R`) | 15 | 10 | `0 / 0` | `4c3093a3ed5d` |
| `thag1_b05` | `thag1.41..thag1.50` (Trọn Phẩm 5 *Ekakanipāta*) | 103 | `AUDITED` | 3/3 PASS / B=0 | 22 (`1H/5M/8L/8I`) | 22 (`18A/2M/2R`) | 24 | 10 | `0 / 0` | `571e059dc980` |
| `thag1_b06` | `thag1.51..thag1.60` (Trọn Phẩm 6 *Ekakanipāta*) | 98 | `AUDITED` | 3/3 PASS / B=0 | 13 (`0H/2M/8L/3I`) | 13 (`11A/1M/1R`) | 17 | 9 | `0 / 0` | `c431570a783c` |
| `thag1_b07` | `thag1.61..thag1.70` (Trọn Phẩm 7 *Ekakanipāta*) | 100 | `AUDITED` | 3/3 PASS / B=0 | 20 (`0H/5M/10L/5I`) | 20 (`14A/4M/2R`) | 19 | 10 | `0 / 0` | `ea28754983a8` |
| `thag1_b08` | `thag1.71..thag1.80` (Trọn Phẩm 8 *Ekakanipāta*) | 98 | `AUDITED` | 3/3 PASS / B=0 | 15 (`0H/2M/7L/6I`) | 15 (`12A/3M/0R`) | 12 | 9 | `0 / 0` | `e9454371b274` |
| `thag1_b09` | `thag1.81..thag1.90` (Trọn Phẩm 9 *Ekakanipāta*) | 98 | `AUDITED` | 3/3 PASS / B=0 | 23 (`0H/5M/10L/8I`) | 23 (`16A/7M/0R`) | 24 | 9 | `0 / 0` | `aecc5ff3d009` |
| `thag1_b10` | `thag1.91..thag1.100` (Trọn Phẩm 10 *Ekakanipāta*) | 106 | `AUDITED` | 3/3 PASS / B=0 | 20 (`0H/3M/11L/6I`) | 20 (`11A/9M/0R`) | 20 | 9 | `0 / 0` | `9843d16c2ba1` |
| `thag1_b11` | `thag1.101..thag1.110` (Trọn Phẩm 11 *Ekakanipāta*) | 98 | `AUDITED` | 3/3 PASS / B=0 | 18 (`0H/1M/8L/9I`) | 18 (`14A/4M/0R`) | 12 | 10 | `0 / 0` | `da0261ef0350` |
| `thag1_b12` | `thag1.111..thag1.120` (Trọn Phẩm 12 — kết *Ekakanipāta*) | 104 | `AUDITED` | 3/3 PASS / B=0 | 17 (`0H/4M/8L/5I`) | 17 (`13A/3M/1R`) | 12 | 10 | `0 / 1` | `5cfa75a165a4` |
| `thag2_b01` | `thag2.1..thag2.10` (Trọn Phẩm 1 *Dukanipāta*) | 138 | `AUDITED` | 3/3 PASS / B=0 | 29 (`0H/4M/8L/17I`) | 29 (`19A/10M/0R`) | 20 | 9 | `0 / 0` | `7e4c40c34490` |
| `thag2_b02` | `thag2.11..thag2.20` (Trọn Phẩm 2 *Dukanipāta*) | 143 | `AUDITED` | 3/3 PASS / B=0 | 27 (`0H/6M/11L/10I`) | 27 (`16A/9M/2R`) | 37 | 10 | `0 / 0` | `e180f0e4b9ca` |
| `thag2_b03` | `thag2.21..thag2.30` (Trọn Phẩm 3 *Dukanipāta*) | 138 | `AUDITED` | 3/3 PASS / B=0 | 19 (`0H/1M/6L/12I`) | 19 (`13A/6M/0R`) | 16 | 10 | `0 / 2` | `8cb06ec4b8a8` |
| `thag2_b04` | `thag2.31..thag2.40` (Trọn Phẩm 4 *Dukanipāta*) | 144 | `AUDITED` | 3/3 PASS / B=0 | 24 (`0H/5M/11L/8I`) | 24 (`15A/9M/0R`) | 30 | 10 | `0 / 0` | `bad96f5f81b7` |
| `thag2_b05` | `thag2.41..thag2.49` (Trọn Phẩm 5 — kết *Dukanipāta*) | 133 | `AUDITED` | 3/3 PASS / B=0 | 20 (`0H/4M/12L/4I`) | 20 (`12A/7M/1R`) | 23 | 10 | `0 / 1` | `1b1b0afb020b` |
| `thag3_b01` | `thag3.1..thag3.8` (Phẩm 1 *Tikanipāta* 1/2) | 136 | `AUDITED` | 3/3 PASS / B=0 | 16 (`0H/3M/7L/6I`) | 16 (`13A/3M/0R`) | 15 | 9 | `0 / 0` | `b4c63a93ced2` |
| `thag3_b02` | `thag3.9..thag3.15` (Phẩm 1 *Tikanipāta* 2/2) | 119 | `AUDITED` | 3/3 PASS / B=0 | 30 (`0H/2M/12L/16I`) | 30 (`14A/11M/5R`) | 35 | 9 | `0 / 0` | `4b2ad294307a` |
| **TỔNG `phase6_01`** | **`thag1.1..thag3.15` (`184` bài kệ)** | **2.177** | **19/19 `AUDITED`** | **57/57 PASS / B=0** | **387** (`1H/63M/173L/150I`) | **387** (`252A/116M/19R`) | **387** | **183** | **`0 / 4`** | — |

- **Hậu kiểm đọc ngược toàn bài `phase6_01`:** `TOTAL_UNIQUE_SEGS=2.177/2.177`, `KD=[]`, `EMPTY=[]`, `BAD_Q=[]` (`diff=0/0` trên cả `184/184` bài kệ), `SQ=[]`, `NON_NFC=[]`, `BAD_CHAR=[]`, `PE_HITS=[]`, `AI_HITS=[]`, `TITLE_PARENS=[]`, `TITLE_DRIFT=[]`.
- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`83.795` mệnh đề chuẩn** (tăng **`+1.018`** mệnh đề mới so với mốc `82.777` cuối `phase5_22`: `+255` Đợt 1 + `+209` Đợt 2 + `+232` Đợt 3 + `+322` Đợt 4).
- **Tổng tích lũy toàn dự án đến cuối `phase6_01`:** **`1.015` lô** (`996 PUBLISHED` + `19 AUDITED`) | **`3.897` tệp kinh** (`3.713 PUBLISHED` + `184 AUDITED`) | **`3.045/3.045` Subagent `0%` nén ngữ cảnh!**

---

## 2. Hạ Tầng Đã Khởi Tạo & Quy Chuẩn Khóa Cứng Cho `GD6_THAG_THIG`

- **`config.py`:**
  - Khai báo `PUBLISH_GD6_DIR = PROJECT_ROOT / "Xuat_Ban_GD6_Ke_Truong_Lao"`, `PUBLISH_THAG_DIR = PUBLISH_GD6_DIR / "01_Truong_Lao_Tang_Ke_Thag"`, `PUBLISH_THIG_DIR = PUBLISH_GD6_DIR / "02_Truong_Lao_Ni_Ke_Thig"`.
  - Khai báo `THAG_NIPATA_NAMES` (`thag1..thag3`), `THAG_VAGGA_NAMES`, `_THAG_PHASE6_01_SPECS` (`184` bài kệ), `PHASE6_SUTTAS`, `PHASE6_BATCHES` (`19` lô nguyên tử `thag1_b01..thag3_b02`), nối vào `ALL_SUTTAS` và `ALL_BATCHES`.
- **`audit_gate.py`:**
  - `NUMBER_RULES = 338` (`+6` luật mới cho `phase6_01`: `satapalaṁ`/100 pala, `vīsavassasatiko`/120, `vīsuttarasataṁ`/120, `chasahassāni`/6.000, `sahassakaṇḍo`/1.000, `navuti ceva aṭṭha ca`/98).
  - `PROPER_NOUN_DIACRITICS = 1.841` (`+26` mục `_thag` gồm `theragāthā_thag`, `tikanipāta_thag`, `pilindavaccha_thag` [khớp MS `l` thường!], v.v.; `0` self-hit).
  - Bổ sung 4 miễn trừ đồng hình *Mahāsaṅgīti* cho `sīvakasutt` (`Sivaka`), `ātumā` (`Ātuma`), `vijayā` (`Vijaya`), `vāsabh` (`Vasabha`).
  - **LƯU Ý QUAN TRỌNG CHO CÁC PHA SAU (`phase6_02..phase6_06`):** Trong `thag1_b05`, T2 phát hiện 2 quy tắc cũ trong `audit_gate.py` cần bổ sung miễn trừ MS trước khi chạy `thig8.1` và các bài chứa `Sirīvaḍḍha`:
    - Dòng `3055` (`sīsupacālā`) hiện chặn `\bSīsūpacālā\b` (sẽ va chạm với *Thīg 8.1* `Sīsūpacālā` trong MS).
    - Dòng `3442` (`sirivaḍḍha_sn47`) hiện chặn `\bSirīvaḍḍha\b` (`thag1.50:2.1` MS viết `Sirīvaḍḍho`).
- **Tài liệu tham khảo Việt ngữ (`vi_minh_chau_ref.md`):** Trong `Markdown_AI\05_Tieu_Bo_KN\08_Truong_Lao_Tang_Ke_thag\`, dịch giả bản Việt cũ là **Bhikkhu Indacanda** (không phải HT. Thích Minh Châu). Đã ghi nhận nhiều sai khác tên riêng giữa bản Indacanda và nguyên bản MS Pāli (`thag1.14` `Sivaka` ≠ `Vanavaccha`, `thag2.14` `Somamitta` ≠ `Somacitta`, `thag2.18` `Kimila` ≠ `Kimbila`, `thag2.36` `Nitaka` ≠ `Khitaka`, `thag2.37` `Soṇapoṭiriya` ≠ `Selissariya`, `thag3.3` `Bākula` ≠ `Bakkula`, `thag3.8` `Vassika` ≠ `Passika`). Luôn bám 100% nguyên bản *Mahāsaṅgīti* Pāli!
- **Quy chuẩn tiêu đề & kệ thi khóa cứng cho toàn bộ *Theragāthā*:**
  - `:0.1`: `Trưởng Lão Tăng Kệ X.Y`
  - `:0.2`: `Chương Một Kệ` (*Ekakanipāta*) / `Chương Hai Kệ` (*Dukanipāta*) / `Chương Ba Kệ` (*Tikanipāta*) / tiếp nối `Chương Bốn Kệ`...
  - `:0.3`: `Phẩm Thứ Nhất` .. `Phẩm Thứ Mười Hai`
  - `:0.4`: `Kệ Trưởng Lão <Name>` (dấu phụ đúng MS, **không ngoặc đơn**; ngoại lệ `thag1.14` = `Kệ Sa-di Sivaka`, `thag1.89/100` = `Kệ Trưởng Lão Devasabha Thứ Nhất / Thứ Hai`).
  - `thag1.1:1.0.1` (`Nidānagāthā`): khóa thành **`Kệ Mở Đầu`** (tránh đụng thuật ngữ `Duyên khởi` của `paṭiccasamuppāda`).
  - Câu kết đủ số ít (`gāthaṁ`, *thag1*): `Tôn giả Trưởng lão X đã nói bài kệ như vậy.`; số nhiều (`gāthā`, *thag2+*): `Tôn giả Trưởng lão X đã nói những bài kệ như vậy.`; câu kết lược `… X thero …`: `… Trưởng lão X ….` (bám dấu chấm cuối MS).
  - Nhạc điệu kệ thi cô đọng, bám 1–1 từng dòng `verse-line`, viết thường sau `,`/`;` trừ danh từ riêng/`Pháp`.

---

## 3. Các Hiệu Đính Ngữ Văn Trọng Yếu Của `phase6_01`

- **`thag1.1–1.10` (`thag1_b01`):** `Nidānagāthā` → **`Kệ Mở Đầu`**; `parinibbuto` (vị còn sống) → **`tịch tĩnh`** (tránh nhầm viên tịch); `bhāvitattānaṁ ... gāthā` khôi phục sở hữu cách; `Pilindavaccha` chữ `l` thường theo MS; `dumantitaṁ mama` (`1.9:1.2`).
- **`thag1.14`, `1.45`, `1.96–97`, `1.108`, `1.120`:** Khóa `Kệ Sa-di Sivaka` (`1.14:0.4`) & `(Sivika)` (`1.14:1.7` theo MS `(siviko)`); sửa lỗi **H=1** duy nhất toàn pha ở `thag1.45:1.3–1.4` (bỏ hệ từ `là`, phục hồi thế đối cách đồng vị); quy đổi **`asīti vassakoṭiyo` = 800 triệu năm** (`1.96:1.2`), **`satarājikaṁ` = trăm đường viền** (`1.97:1.2` theo *Thag-a*/*Ja-a 539*); **`vīsavassasatiko` = 120 tuổi** (`1.108:1.1`); kết trọn *Ekakanipāta* **`Vīsuttarasataṁ therā` = 120 vị Trưởng lão** (`1.120:3.1`).
- **`thag2.22`, `2.27`, `2.36–37`, `2.46`, `2.49`:** Chốt số học `thag2.22` (`16`, `1.000`, `100`, `6.000`, `7`) & sửa lỗi M `soḷasubbedho`; đồng bộ song bản `thag2.27` ↔ `thag1.45` (`tuấn mã giống quý`); giữ tên MS `Nitaka` (`2.36`), `Soṇapoṭiriya` (`2.37`), `thūṇikā` = *trụ mái* (`2.32:2.4`), `dhammakaṭamatto` (`2.40:1.3`); phân biệt **`sunikkamo`** (*khéo tinh tấn*, `2.46:2.2`) với `sunikkhamo` (*xuất ly*); kết trọn *Dukanipāta* **`navuti ceva aṭṭha ca` = 98 bài kệ** của **49 vị Trưởng lão** (`2.49:4.2–4.3`).
- **`thag3.1–3.15` (`thag3_b01..b02`):** `amaraṁ tapaṁ` (`3.1:1.4` *khổ hạnh cầu bất tử* khớp `sn4_b01`); `tidivaṁ` (`3.8:3.2` *cõi chư Thiên* tránh nhầm *Yāmā*); giữ `Bākula` (`3.3`), `Vassika` (`3.8`), `cõi Vô Tưởng` (`3.14:2.4`), `pañca kāmaguṇā` = *năm món dục lạc* (`3.12:1.3`), và cân trọn nhịp kệ đều 6–6–6–6 / 7–7–7–7 / 8–8–8–8 ở `thag3_b02`.

---

## 4. Kế Hoạch Triển Khai Pha `phase6_02` (*Theragāthā*, `thag3.16–thag15.1`)

- **Phạm vi từ `campaign_queue.json`:** `thag3.16..thag15.1` (**`62` bài kệ**, **`2.136` phân đoạn Bilara** — Phần 2/4 của Trưởng Lão Tăng Kệ *Theragāthā*).
- **Chặng xuất bản:** `publish_milestone = null`.
- **Các bước triển khai `phase6_02`:**
  1. Khảo sát cấu trúc *nipāta* / *vagga* và số phân đoạn cho `62` tệp `thag3.16..thag15.1` (bổ sung `THAG_NIPATA_NAMES`, `THAG_VAGGA_NAMES`, `_THAG_PHASE6_02_SPECS`, và các lô nguyên tử `<= 190–200` đoạn, sạch ranh giới bài/chương vào `config.py`).
  2. Rà soát số học & dấu phụ danh từ riêng chư vị Trưởng lão mới trong `thag3.16..thag15.1` để bổ sung `audit_gate.py` (kiểm tra `0` self-hit & `TITLE_DIACRITIC_HITS` trước khi chạy!); đồng thời cập nhật miễn trừ MS cho `sirivaḍḍha_sn47` / `sīsupacālā` nếu xuất hiện.
  3. Chạy `fetch_resources.py --phase phase6_02` và `prepare_batch.py --phase phase6_02` (thừa kế **`83.795`** mệnh đề `canonical_tm.json`).
  4. Thực thi đủ 7 Chốt chặn (`T1 → check_compaction + Gate 1 + --blind-r1 → R1-BLIND → check_compaction + B=0 → T2 → check_compaction + Gate 2`) theo từng đợt song song `3–5` lô, đồng bộ TM sau mỗi đợt (lưu ý `run_status.py --sync-tm | Select-String -Pattern "TM SYNC|thag"` để tiết kiệm token!).
  5. Kiểm soát trần token `< 170k–190k` tokens (dùng `--mid-phase-handoff` nếu cần); khi 100% lô `phase6_02` đạt `AUDITED`, kiểm chứng đọc ngược `62/62` bài kệ, cập nhật `translation_state.json`, ghi `HANDOFF_PHASE6_03.md` rồi chạy `auto_relay.py --handover --completed-phase phase6_02 --handoff-file HANDOFF_PHASE6_03.md`.

---

## 5. Câu Lệnh Nối Mạch Cho Phiên Mới (Bắt Đầu Pha `phase6_02`)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\AUTO_RELAY_PROTOCOL.md, 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) và HANDOFF_PHASE6_02.md để thực thi pha phase6_02 (Trưởng Lão Tăng Kệ / Theragāthā, thag3.16..thag15.1 — 62 bài kệ, 2.136 phân đoạn Bilara): khảo sát ranh giới Nipāta/Vagga và khai báo các lô nguyên tử (<= 190–200 đoạn/lô) trong config.py, bổ sung quy tắc số học/danh từ riêng đặc thù vào audit_gate.py (kiểm tra 0 self-hit và miễn trừ MS cho sīsupacālā/sirivaḍḍha_sn47 nếu cần), chạy fetch_resources.py & prepare_batch.py (thừa kế 83.795 mệnh đề canonical_tm.json), thực thi đủ 7 Chốt chặn (T1–R1 mù tuyệt đối–T2 + Gate 1/2 + 0% nén ngữ cảnh) giữ chuẩn nhạc điệu kệ thi 1–1 & khóa cứng tiêu đề Theragāthā, đồng bộ TM sau mỗi đợt, kiểm chứng đọc ngược 62/62 bài kệ, cập nhật translation_state.json (AUDITED), ghi HANDOFF_PHASE6_03.md rồi chạy auto_relay.py --handover --completed-phase phase6_02 --handoff-file HANDOFF_PHASE6_03.md.
```
