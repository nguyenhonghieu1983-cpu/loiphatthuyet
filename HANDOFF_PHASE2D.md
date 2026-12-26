# HỒ SƠ KHÓA SỔ PHIÊN 2C (`DN 14`–`DN 15` & NỬA ĐẦU `DN 16`) — KHỞI ĐỘNG PHẨM 2 PHẨM LỚN (*MAHĀVAGGA*) & BÀN GIAO PHIÊN 2D (`HANDOFF_PHASE2D.md`)

- **Ngày khóa sổ Phiên 2C:** `2026-12-20`
- **Phiên thực hiện Phiên 2C:** `conversation://ec4ed05e-4e38-46fd-ba40-ec580e88bab6`
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Giai đoạn 2 — Phiên 2C (`DN 14`, `DN 15`, nửa đầu `DN 16` Tụng phẩm 1–3):** **HOÀN TẤT KIỂM ĐỊNH 100%** (`12/12` lô `AUDITED`, `36/36` Subagent `0%` nén ngữ cảnh, `0` lỗi cứng Gate 1 & Gate 2, khớp khóa Bilara 1–1 tuyệt đối `1.932/1.932` phân đoạn, cân bằng ngoặc kép/đơn `0/0` trên trọn `DN 14`, trọn `DN 15` và nửa đầu `DN 16` Tụng phẩm 1–3).

---

## 1. Bảng Khóa Sổ Chi Tiết Phiên 2C (`DN 14`–`DN 15` & Nửa Đầu `DN 16` — Đã Kiểm Chứng Đọc Ngược 100%)

| Lô | Phạm vi kinh | Số đoạn | Trạng thái | Subagent `0%` Compact | R1-BLIND (`H/M/L`) | T2 Phán quyết (`A/M/R`) | Chú thích ngữ văn | Gate 2 (Cứng/Mềm) |
|---|---|---:|---|---|---|---|---:|---|
| `dn14_b01` | DN 14 phần 1/5 (`dn14:0.1`..`1.16.13`) | 145 | `AUDITED` | 3/3 PASS | 12 (`0H/5M/7L`) | 14 (`8A/4M/2R`) | 8 | `0 / 2` *(enclitic `no`)* |
| `dn14_b02` | DN 14 phần 2/5 (`dn14:1.17.0`..`1.38.4`) | 129 | `AUDITED` | 3/3 PASS | 18 (`0H/9M/9L`) | 18 (`15A/3M/0R`) | 9 | `0 / 0` |
| `dn14_b03` | DN 14 phần 3/5 (`dn14:2.1.0`..`2.17.3`) | 167 | `AUDITED` | 3/3 PASS | 12 (`0H/3M/9L`) | 13 (`11A/2M/0R`) | 8 | `0 / 0` |
| `dn14_b04` | DN 14 phần 4/5 (`dn14:2.18.0`..`3.13.4`) | 203 | `AUDITED` | 3/3 PASS | 17 (`0H/4M/13L`) | 17 (`15A/2M/0R`) | 8 | `0 / 0` |
| `dn14_b05` | DN 14 phần 5/5 (`dn14:3.14.0`..`3.33.7`) | 207 | `AUDITED` | 3/3 PASS | 12 (`0H/4M/8L`) | 12 (`6A/5M/1R`) | 8 | `0 / 0` |
| `dn15_b01` | DN 15 phần 1/2 (`dn15:0.1`..`22.6`) | 125 | `AUDITED` | 3/3 PASS | 8 (`0H/2M/6L`) | 9 (`5A/4M/0R`) | 8 | `0 / 0` |
| `dn15_b02` | DN 15 phần 2/2 (`dn15:23.0`..`36.6`) | 152 | `AUDITED` | 3/3 PASS | 13 (`0H/6M/7L`) | 14 (`8A/5M/1R`) | 8 | `0 / 0` |
| `dn16_b01` | DN 16 phần 1/5 — TP 1a (`dn16:0.1`..`1.15.5`) | 153 | `AUDITED` | 3/3 PASS | 14 (`0H/8M/6L`) | 14 (`12A/2M/0R`) | 8 | `0 / 0` |
| `dn16_b02` | DN 16 phần 2/5 — TP 1b (`dn16:1.16.0`..`1.34.7`) | 141 | `AUDITED` | 3/3 PASS | 13 (`1H/1M/11L`) | 17 (`14A/1M/2R`) | 8 | `0 / 2` *(enclitic `no`)* |
| `dn16_b03` | DN 16 phần 3/5 — TP 2 (`dn16:2.1.0`..`2.26.9`) | 202 | `AUDITED` | 3/3 PASS | 12 (`1H/5M/6L`) | 13 (`10A/2M/1R`) | 8 | `0 / 1` *(enclitic `no`)* |
| `dn16_b04` | DN 16 phần 4/5 — TP 3a (`dn16:3.1.0`..`3.32.6`) | 158 | `AUDITED` | 3/3 PASS | 14 (`2H/4M/8L`) | 16 (`11A/5M/0R`) | 8 | `0 / 0` |
| `dn16_b05` | DN 16 phần 5/5 — TP 3b (`dn16:3.33.0`..`3.51.21`) | 150 | `AUDITED` | 3/3 PASS | 18 (`1H/11M/6L`) | 24 (`20A/3M/1R`) | 8 | `0 / 0` |
| **TỔNG PHIÊN 2C** | **`DN 14` + `DN 15` + `DN 16` (TP 1–3)** | **1.932** | **12/12 `AUDITED`** | **36/36 PASS** | **163** (`5H/62M/96L`) | **181** (`135A/38M/8R`) | **97** | **`0` lỗi cứng / `5` mềm** |

- **Khớp khóa 1–1 & cân bằng ngoặc đọc ngược độc lập:**
  - `dn14` (trọn bài): **`851/851`** khóa khớp 1–1 | ngoặc kép `“`/`”` = `186/186` (`diff=0`), ngoặc đơn `‘`/`’` = `51/51` (`diff=0`), ngoặc thẳng = `0`, lỗi vệ sinh/Hiến pháp = `0`.
  - `dn15` (trọn bài): **`277/277`** khóa khớp 1–1 | ngoặc kép `“`/`”` = `60/60` (`diff=0`), ngoặc đơn `‘`/`’` = `102/102` (`diff=0`), ngoặc thẳng = `0`, lỗi vệ sinh/Hiến pháp = `0`.
  - `dn16` (nửa đầu — Tụng phẩm 1–3, `idx=0..803`): **`804/804`** khóa khớp 1–1 | ngoặc kép `“`/`”` = `136/136` (`diff=0`), ngoặc đơn `‘`/`’` = `72/72` (`diff=0`), ngoặc thẳng = `0`, lỗi vệ sinh/Hiến pháp = `0`.
- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`13.917` mệnh đề chuẩn** (tăng **`+1.374`** mệnh đề chuẩn mới trong Phiên 2C: `+475` Đợt 1 + `+477` Đợt 2 + `+422` Đợt 3, từ mốc `12.543` cuối Phiên 2B).
- **Hạ tầng đã cập nhật trong Phiên 2C:**
  - `config.py`: khai báo 12 lô nguyên tử `phase2c` theo ranh giới tiểu mục `<h2>` / `Bhāṇavāra` sạch.
  - `audit_gate.py`: bổ sung `18` quy tắc số học đặc thù Phẩm 2 (`91 kiếp`, `31 kiếp`, `6.800.000`, `100.000`, `84.000`, `80.000`–`20.000`, `1.250` dạng `-āni`, `500`, `29`, `hơn 90`, `7 thức trú`, `8 giải thoát`, `8 thắng xứ`, `8 hội chúng`) và `27` danh từ riêng dấu phụ Mahāsaṅgīti Phẩm 2.
  - `prepare_batch.py` & `fetch_resources.py`: mở rộng `--phase` hỗ trợ `phase2c`, `phase2d`, `phase2e`.
- **Tổng tích lũy toàn dự án đến cuối Phiên 2C:** **`115/115` lô** (`103` `PUBLISHED` + `12` `AUDITED`), **`345/345` Subagent `0%` nén ngữ cảnh**, **`20.994` phân đoạn Bilara** đã hoàn tất đủ 7 Chốt chặn (`19.062` đã xuất bản + `1.932` Phiên 2C chờ xuất bản trọn Phẩm 2 tại Phiên 2E).

---

## 2. Các Hiệu Đính Ngữ Văn Trọng Yếu & Khóa Đồng Bộ Liên Lô (Phiên 2D Bắt Buộc Kế Thừa)

### A. `DN 14` (*Kinh Đại Bổn — Mahāpadānasutta*, trọn bài `851` đoạn)
- **Số học & danh từ riêng Mahāsaṅgīti:** Sửa `imasmiññeva bhaddakappe` → *ngay trong Hiền kiếp này* (`1.4.4–7`, sửa lỗi bản cũ *"tiền kiếp ấy"*); sửa `aṭṭhasaṭṭhibhikkhusatasahassaṁ` → *sáu triệu tám trăm ngàn Tỷ-kheo* (`1.10.1`, `1.16.8`, sửa lỗi sai gấp 10 lần của bản cũ); khôi phục cây `sāla` của Vessabhū & cây `sirīsa` của Kakusandha (`1.8.3–4`), kinh đô `Aruṇavatī`, 5 tầng Tịnh cư (`Avihā`, `Atappā`, `Sudassā`, `Sudassī`, `Akaniṭṭhā`) và trọn đoạn chư Thiên `Akaniṭṭhā` bạch Phật (`3.31.4–3.32.15`).
- **32 Đại nhân tướng & Bốn cửa thành:** Sửa `sadevamanussāya` = *chư Thiên và loài người*, `suvaṇṇavaṇṇo` = *sắc thân màu vàng*, `nigrodha` = *cây đa*, `susukkadāṭho` = *răng nanh trắng tinh*, `gimhikaṁ` = *mùa nóng* (`1.38.1`, bản cũ in nhầm *"mùa lạnh"*); sửa cú pháp `adaṇḍena asatthena dhammena abhivijiya ajjhāvasati` (`chinh phục... rồi trị vì`); bỏ chữ *"tang"* thêm sớm khỏi `vilātaṁ` (`2.10.1–3`), sửa `alaṁ dānajja uyyānabhūmiyā` (*hôm nay thôi không đi vườn ngự uyển nữa*) và chủ ngữ thụ động `jātassa jarā/byādhi/maraṇaṁ paññāyissati`.
- **Duyên khởi 10 chi, Phạm thiên thỉnh & Giới bổn Pātimokkha:** Giữ đúng Duyên khởi 10 chi nguyên bản DN 14 (không thêm vô minh/hành); thống nhất `vihesā` = *sự phiền nhọc* (tách khỏi `kilesa`); sửa `pamuñcantu saddhaṁ` (`3.7.14` = *hãy mở rộng lòng tin*), cú pháp `manujesu` (`3.7.15–16`); sửa 2 lỗi phủ định đảo nghĩa 180° tại `3.28.4` (`Na hi pabbajito parūpaghātī`) và `3.29.3` (`na kho so sattāvāso sulabharūpo`); khép ngoặc bao ngoài `dn14:1.16.1` ↔ `dn14:3.33.4` khớp tuyệt đối `186/186`.

### B. `DN 15` (*Kinh Đại Duyên — Mahānidānasutta*, trọn bài `277` đoạn)
- Giữ đúng chính tả Mahāsaṅgīti `Kammāsadhamma` (`1.2`, ghi chú rõ dị bản PTS `Kammāsadamma`), Duyên khởi 9 chi nguyên bản DN 15 + chuỗi 9 pháp xã hội do duyên ái, khôi phục *thọ sinh từ thân xúc* (`8.3`), 3 loại ái (`18.3`) và vế Mahāsaṅgīti `aññamaññapaccayatā pavattati` (`22.6`).
- Khôi phục `anuseti/nānuseti` (*ngủ ngầm / không ngủ ngầm*), sửa lỗi in/đảo phủ định ở 4+4 thi thiết tự ngã (`24.3–26.12`), sửa 2 lỗi dịch nặng về `appaṭisaṁvedanaṁ attānaṁ` / `attā me vediyati` (`32.1`, `32.11`), tách `nirodha` (*diệt tận / chấm dứt*) khỏi `uccheda` (*đoạn diệt*), khôi phục chiều nghịch `paṭilomampi` và thuận-nghịch `anulomapaṭilomampi` trong 8 Giải thoát (`36.1`) cùng `cetovimuttiṁ` (*tâm giải thoát*, `36.2`), và chốt chuẩn đối xứng 4 thiền vô sắc (`Không vô biên xứ / Thức vô biên xứ / Vô sở hữu xứ / Phi tưởng phi phi tưởng xứ`) + 8 Giải thoát khớp 19/19 phân đoạn sang `dn16_b05`.

### C. `DN 16` (*Kinh Đại Bát-Niết-bàn — Mahāparinibbānasutta*, Tụng phẩm 1–3, `804` đoạn) — **KHÓA BẮT BUỘC CHO NỬA SAU `DN 16` TRONG PHIÊN 2D:**
- **Địa danh & nhân danh đã khóa cứng:** `thành Vương Xá` (`Rājagaha`), `núi Linh Thứu` (`Gijjhakūṭa`), nước `Ma-kiệt-đà` (`Magadha`), vua `Ajātasattu` con bà `Vedehī`, đại thần `Vassakāra` và `Sunidha`, dân `Vajjī`, `Tỳ-xá-ly` (`Vesālī`), `Ambalaṭṭhikā`, `Nāḷandā`, vườn xoài `Pāvārika`, `Pāṭaligāma`, `Pāṭaliputta`, `Koṭigāma`, `Nātika` (Mahāsaṅgīti, không đổi PTS `Ñātika`), `Kukkuṭa` / `Kāḷimba` (Mahāsaṅgīti), kỹ nữ `Ambapālī`, các vị `Licchavī`, làng `Veḷuvagāma` / `Veḷuvagāmaka` (Mahāsaṅgīti, không đổi PTS `Beluva`), điện thờ `Cāpāla`, `Udena`, `Gotamaka`, `Sattamba`, `Bahuputta`, `Sārandada`, `Tôn giả Ānanda`, `Xá-lợi-phất` (`Sāriputta`).
- **Thuật ngữ đã khóa liên lô `dn16_b01`–`dn16_b05`:**
  - `aparihāniyā dhammā` = *các pháp bất thối*; `sannipātabahulā` = *tụ họp nhiều lần*; `āvi ceva raho ca` = *công khai cũng như kín đáo*; `pahānasaññā` = *đoạn trừ tưởng*.
  - `cattāro iddhipādā` = **`bốn Thần túc`** (`14/14` đoạn TP 3, tuyệt đối không đổi sang *Như ý túc*); `āyusaṅkhāra` = *thọ hành*; `attadīpā attasaraṇā` = *tự mình làm hòn đảo cho chính mình, tự mình làm nơi nương tựa cho chính mình*.
  - `ajjhattaṁ arūpasaññī` = **`bên trong không có sắc tưởng`** (`11/11` đoạn); `yāva devamanussehi suppakāsitaṁ` = *cho đến mức / đến mức được chư Thiên và loài người khéo tuyên thuyết*; `sappāṭihāriyaṁ dhammaṁ` = *Chánh pháp có đầy đủ lý chứng*.
  - **Các hiệu đính trọng yếu TP 1–3:** Khôi phục *hỷ giác chi* (`1.9.4`), khôi phục chỗ ngồi bị rơi mất ở `1.22.1–3`, sửa kệ hồi hướng chư Thiên `1.31.6–7` (`Với chư Thiên nơi ấy, / Nên hồi hướng phước lành.`), sửa `sādhikā navuti` → *hơn chín mươi nam cư sĩ* (`2.7.14`), sửa phép lặp phân phối `bhaddaṁ bhaddaṁ yānaṁ` (`2.15.2`), phân biệt `āhuneyyo / pāhuneyyo / dakkhiṇeyyo` (`2.9.8`), khôi phục trọn đoạn khẳng định về hàng Tỷ-kheo-ni (`3.8.4–6`), sửa hậu tố `-pubba` (`3.22.2`, `3.23.8`), và đồng bộ 19/19 đoạn Tám giải thoát với `dn15_b02`.

---

## 3. Kế Hoạch Triển Khai Phiên 2D (`phase2d` — ~13 lô, `2.162` đoạn)

Toàn bộ tệp nguồn Pāli Mahāsaṅgīti + HTML + Sujato EN JSON của `DN 16`–`DN 19` đã có sẵn tại `cache\`:
1. **Nửa sau `DN 16` (*Mahāparinibbānasutta*, Tụng phẩm 4–6, `idx=804..1663`, `860` đoạn → 5 lô `dn16_b06`–`dn16_b10`):**
   - `dn16_b06`: Tụng phẩm 4a (`idx=804..953`, 149 đoạn — `21. Nāgāpalokita`, `22. Tứ Đại Giáo Pháp`, `23. Người thợ rèn Cunda`).
   - `dn16_b07`: Tụng phẩm 4b (`idx=953..1106`, 153 đoạn — `24. Lấy nước sông Kakudhā`, `25. Pukkusa người dòng Malla` & hết Tụng phẩm 4 `Catuttho bhāṇavāro`).
   - `dn16_b08`: Tụng phẩm 5a (`idx=1106..1278`, 172 đoạn — `26. Song thọ Sa-la`, `27. Tôn giả Upavāṇa`, `28. Bốn nơi chiêm bái`, `29. Câu hỏi của Ānanda`, `30. Bốn hạng xứng xây tháp`, `31. Bốn pháp hy hữu của Ānanda`).
   - `dn16_b09`: Tụng phẩm 5b (`idx=1278..1400`, 122 đoạn — `32. Thành Kusinārā / Mahāsudassana`, `33. Dân Malla đảnh lễ`, `34. Du sĩ Subhadda` & hết Tụng phẩm 5 `Pañcamo bhāṇavāro`).
   - `dn16_b10`: Trọn Tụng phẩm 6 (`idx=1400..1664`, 264 đoạn → cân nhắc tách làm 2 lô sạch tại `38. Mahākassapattheravatthu` `idx=1533`: `1400..1533` = 133 đoạn và `1533..1664` = 131 đoạn để giữ 100% dưới 180 đoạn & `0%` nén ngữ cảnh!).
2. **Trọn bài `DN 17` (*Mahāsudassanasutta* — Kinh Đại Thiện Kiến Vương, `444` đoạn → 3 lô `dn17_b01`–`dn17_b03`)**
3. **Trọn bài `DN 18` (*Janavasabhasutta* — Kinh Janavasabha, `299` đoạn → 2 lô `dn18_b01`–`dn18_b02`)**
4. **Trọn bài `DN 19` (*Mahāgovindasutta* — Kinh Đại Điển Tôn, `559` đoạn → 3 lô `dn19_b01`–`dn19_b03`)**

*(Tổng Phiên 2D: 13–14 lô, `2.162` đoạn; sau khi hoàn tất Phiên 2D, Phiên 2E sẽ thực hiện `DN 20`–`DN 23` và xuất bản trọn bộ Phẩm 2 Phẩm Lớn `DN 14`–`DN 23`, `6.115` đoạn vào `Xuat_Ban_GD2_Truong_Bo\02_Pham_Lon_DN14_23\`.)*

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (Bắt Đầu Phiên 2D — Hoàn Tất `DN 16` & Dịch Trọn `DN 17`–`DN 19`)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\HANDOFF_PHASE2D.md và 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) để triển khai Phiên 2D — tiếp nối Phẩm 2 Phẩm Lớn (Mahāvagga) Trường Bộ Kinh: khảo sát ranh giới tiểu mục sạch và khai báo lô nguyên tử trong config.py cho nửa sau DN 16 (Tụng phẩm 4–6, idx=804..1664, 860 đoạn — tách Tụng phẩm 6 thành 2 lô để mỗi lô <= 190 đoạn), trọn bài DN 17 (444 đoạn), DN 18 (299 đoạn) và DN 19 (559 đoạn; tổng 14 lô, 2.162 đoạn), bổ sung quy tắc danh từ riêng/số học đặc thù DN 16b–DN 19 vào audit_gate.py, chạy fetch_resources.py --phase phase2d và prepare_batch.py --phase phase2d thừa kế canonical_tm.json (13.917 mệnh đề) và khóa đồng bộ nửa đầu DN 16, thực thi đủ 7 Chốt chặn (3 Agent T1–R1 mù–T2 + 2 Cổng cơ học + 0% nén ngữ cảnh), đồng bộ canonical_tm.json, kiểm chứng khớp khóa 1–1 & cân bằng ngoặc toàn bài DN 16 (1.664 đoạn), DN 17, DN 18, DN 19, rồi khóa sổ sang HANDOFF_PHASE2E.md.
```
