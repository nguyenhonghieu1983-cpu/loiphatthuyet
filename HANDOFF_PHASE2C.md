# HỒ SƠ KHÓA SỔ PHIÊN 2B (`DN 8`–`DN 13`) — HOÀN TẤT & XUẤT BẢN TRỌN PHẨM 1 GIỚI UẨN (`DN 1`–`DN 13`) & BÀN GIAO PHIÊN 2C (`HANDOFF_PHASE2C.md`)

- **Ngày khóa sổ Phiên 2B:** `2026-12-20`
- **Phiên thực hiện Phiên 2B:** `conversation://d48f3567-773c-4737-8bfd-3095e5003ff5`
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Giai đoạn 2 — Phiên 2B (`DN 8`–`DN 13`) & Trọn Phẩm 1 Giới Uẩn (`DN 1`–`DN 13`):** **HOÀN TẤT & XUẤT BẢN 100%** (`11/11` lô Phiên 2B `PUBLISHED`, `33/33` Subagent `0%` nén ngữ cảnh, `0` lỗi cứng Gate 1 & Gate 2; trọn bộ Phẩm 1 Giới Uẩn **13/13 bài kinh**, **27/27 lô**, **81/81 Subagent `0%` nén ngữ cảnh**, **4.306/4.306 phân đoạn Bilara khóa 1–1** đã xuất bản và hậu kiểm đọc ngược 100% tại `Xuat_Ban_GD2_Truong_Bo\01_Pham_Gioi_Uan_DN1_13\`).

---

## 1. Bảng Khóa Sổ Chi Tiết Phiên 2B (`DN 8`–`DN 13` — Đã Kiểm Chứng Đọc Ngược 100%)

| Lô | Phạm vi kinh | Số đoạn | Trạng thái | Subagent `0%` Compact | R1-BLIND (`H/M/L`) | T2 Phán quyết (`A/M/R`) | Chú thích ngữ văn | Gate 2 (Cứng/Mềm) |
|---|---|---:|---|---|---|---|---:|---|
| `dn8_b01` | DN 8 phần 1/2 (`dn8:0.1`..`17.30`) | 165 | `PUBLISHED` | 3/3 PASS | 21 (`0H/11M/10L`) | 32 (`17A/10M/5R`) | 9 | `0 / 3` *(enclitic `no`)* |
| `dn8_b02` | DN 8 phần 2/2 (`dn8:18.0`..`24.8`) | 87 | `PUBLISHED` | 3/3 PASS | 9 (`0H/3M/6L`) | 10 (`7A/2M/1R`) | 7 | `0 / 0` |
| `dn9_b01` | DN 9 phần 1/3 (`dn9:0.1`..`20.6`) | 145 | `PUBLISHED` | 3/3 PASS | 13 (`0H/5M/8L`) | 35 (`32A/3M/0R`) | 8 | `0 / 0` |
| `dn9_b02` | DN 9 phần 2/3 (`dn9:21.0`..`38.22`) | 197 | `PUBLISHED` | 3/3 PASS | 16 (`0H/9M/7L`) | 18 (`14A/3M/1R`) | 8 | `0 / 0` |
| `dn9_b03` | DN 9 phần 3/3 (`dn9:39.0`..`56.5`) | 132 | `PUBLISHED` | 3/3 PASS | 8 (`0H/5M/3L`) | 9 (`5A/4M/0R`) | 7 | `0 / 0` |
| `dn10_b01` | DN 10 phần 1/2 (`dn10:0.1`..`2.19.9`) | 178 | `PUBLISHED` | 3/3 PASS | 14 (`0H/7M/7L`) | 31 (`22A/7M/2R`) | 7 | `0 / 0` |
| `dn10_b02` | DN 10 phần 2/2 (`dn10:2.20.0`..`2.37.11`) | 107 | `PUBLISHED` | 3/3 PASS | 10 (`0H/5M/5L`) | 14 (`12A/0M/2R`) | 8 | `0 / 0` |
| `dn11_b01` | Trọn bài DN 11 (`dn11:0.1`..`85.30`) | 199 | `PUBLISHED` | 3/3 PASS | 19 (`0H/6M/13L`) | 23 (`18A/5M/0R`) | 9 | `0 / 0` |
| `dn12_b01` | Trọn bài DN 12 (`dn12:0.1`..`78.8`) | 189 | `PUBLISHED` | 3/3 PASS | 15 (`0H/5M/10L`) | 15 (`14A/1M/0R`) | 8 | `0 / 0` |
| `dn13_b01` | DN 13 phần 1/2 (`dn13:0.1`..`30.6`) | 177 | `PUBLISHED` | 3/3 PASS | 23 (`0H/9M/14L`) | 28 (`22A/4M/2R`) | 8 | `0 / 1` *(enclitic `no`)* |
| `dn13_b02` | DN 13 phần 2/2 (`dn13:31.0`..`83.5`) | 103 | `PUBLISHED` | 3/3 PASS | 13 (`0H/8M/5L`) | 19 (`14A/2M/3R`) | 7 | `0 / 2` *(enclitic `no`)* |
| **TỔNG PHIÊN 2B** | **6 trọn bài kinh (`DN 8`–`DN 13`)** | **1.679** | **11/11 `PUBLISHED`** | **33/33 PASS** | **161** (`0H/73M/88L`) | **234** (`177A/41M/16R`) | **86** | **`0` lỗi cứng / `6` mềm** |

- **Khớp khóa 1–1 & cân bằng ngoặc kép/đơn (`0/0`) trọn Phẩm 1 Giới Uẩn (`DN 1`–`DN 13`):**
  `dn1` (`662`), `dn2` (`650`), `dn3` (`437`), `dn4` (`297`), `dn5` (`374`), `dn6` (`156`), `dn7` (`51`), `dn8` (`252`), `dn9` (`474`), `dn10` (`285`), `dn11` (`199`), `dn12` (`189`), `dn13` (`280`) = **4.306/4.306 phân đoạn Bilara**.
- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`12.543` mệnh đề chuẩn** (tăng **`+1.187`** mệnh đề mới trong Phiên 2B: `+525` Đợt 1 + `+662` Đợt 2, từ mốc `11.356` cuối Phiên 2A).
- **Tổng tích lũy toàn dự án đến cuối Phiên 2B (`verify_publish.py --phase all` PASS 100%):** **`103/103` lô `PUBLISHED`** (`309/309` Subagent `0%` nén ngữ cảnh), **`316` mục xuất bản** (`19.062` phân đoạn kiểm chứng đọc ngược gồm Pilot GĐ 0 + trọn Tiểu Bộ GĐ 1 + trọn Phẩm 1 Trường Bộ GĐ 2).

### Các hiệu đính ngữ văn trọng yếu đã khóa trong Phiên 2B:
- **DN 8 (*Kinh Đại Sư Tử Hống — Mahāsīhanādasutta*):** Sửa đảo cực phủ định ở `dn8:2.3`, khôi phục các pháp khổ hạnh bị sót/sai tên (`nīvāra` = lúa hoang thay vì *hột cải nīvaraṇa*, `thusodakaṁ` = nước trấu lên men, `tirīṭa` thay vì *tipiṭaka*, `sāyatatiyakaṁ` = ba lần mỗi ngày đến chiều tối, `yathāsanthatiko` = chấp nhận bất cứ chỗ nằm nào được sắp đặt); hiệu đính toàn diện mục 17 (`dujjāno` = khó *nhận biết*, sửa lỗi chép nhầm ý *làm theo* của mục 16); sửa đảo nhân quả ở `dn8:22.16–22.19`, tách rõ `tapojigucchā / adhijegucchaṁ` (*khổ hạnh yểm ố / tăng thượng yểm ố*) với `nibbidā` (*yểm ly*), và đồng bộ `nāparaṁ itthattāya` (*không còn trở lại trạng thái này nữa*).
- **DN 9 (*Kinh Poṭṭhapāda — Poṭṭhapādasutta*):** Chuẩn hóa số lượng `tiṁsamattehi paribbājakasatehi` = *khoảng ba ngàn vị du sĩ* (`1.3`), thống nhất liên lô `abhisaññānirodha` (*sự đoạn diệt tăng thượng tưởng*), `attapaṭilābha` (*sự sở đắc tự ngã*: *thô hiển / ý sở thành / vô sắc* — sửa *thô thiển* ở b01), `ekaṁsika / anekaṁsika dhamma` (*pháp quyết định / pháp bất định*), `ājānāti` (*biết*), khôi phục mệnh đề điều kiện `ce` (`34.6/36.6/38.6`), khôi phục các đoạn bị lược (`17.6`, `34.24`, `45.7`, `50.11–50.12`), chuẩn hóa *pluralis majestatis* tự xưng `Ta` của Thế Tôn (`43.1–47.6`), và giữ đủ 4 vế `lokasamaññā / lokaniruttiyo / lokavohārā / lokapaññattiyo` (`53.5`).
- **DN 10 (*Kinh Subha — Subhasutta*):** Hiệu đính nhân danh Mahāsaṅgīti `cetakena bhikkhunā pacchāsamaṇena` → *Tỷ-kheo Cetaka* (`1.5.1`), khôi phục trọn vẹn Thánh giới uẩn – Thánh định uẩn – Thánh tuệ uẩn đồng bộ 100% với `DN 2` (`thiên nhĩ giới` cho `dibbāya sotadhātuyā`, không chèn mốc thừa *"hai trăm đời"*), sửa lỗi sai chủ thể thuyết pháp ở `2.37.8` (*Tôn giả Ānanda*, không phải *Thế Tôn*), và thống nhất đại từ tự xưng `tôi` của Subha (`2.37.5–2.37.10`).
- **DN 11 (*Kinh Kevaṭṭa — Kevaṭṭasutta*):** Chuẩn hóa tên kinh & nhân danh Mahāsaṅgīti `Kevaṭṭa`, 3 thần thông (*thần biến thần thông*, *ký tâm thần thông*, *giáo hóa thần thông*), sửa ngữ pháp `udakepi abhijjamāne` (*đi trên mặt nước không bị rẽ ra*), `ummujjanimujjaṁ` (*lặn xuống trồi lên*), `taṁ bhagavantaṁ atidhāvitvā` (*bỏ qua Thế Tôn*), tẩy lỗi số hóa *"Ánh sáng xanh"* (`80.12` → *ánh sáng sinh khởi*), sửa tách ranh giới câu hỏi tứ đại (`67.3–67.4`), và dịch chuẩn xác bài kệ *Viññāṇaṁ anidassanaṁ* (`85.10–85.25`).
- **DN 12 (*Kinh Lohicca — Lohiccasutta*):** Giữ đúng dị bản Mahāsaṅgīti tên người thợ cạo `Rosikā` (thay cho PTS `Bhesika`), sửa lỗi đảo cực phủ định kép ở hạng đạo sư thứ 2 (`17.4`, `17.8`) và hạng thứ 3 (`18.1–18.10`), chuẩn hóa khả năng cách `paribhuñjeyya / na dadeyya`, ẩn dụ `dibbā gabbhā` (*các mầm mống thiên giới*), và đồng bộ chuỗi Tứ Thiền – Tri kiến chuẩn Phẩm 1.
- **DN 13 (*Kinh Tam Minh — Tevijjasutta*):** Khôi phục trọn vẹn ví dụ người bị xiềng xích trói tay sau lưng bên bờ sông `Aciravatī` (`26.3–26.5` — bị chép trùng ví dụ gọi bờ ở bản cũ), đủ 10 vị tiên hiền (`Yamataggi`, `Vessāmitta`, `Aṭṭhaka`), hiệu đính `yāva sattamā ācariyāmahayugā/ehi` (`12.7`..`22.7`), `pāraṁ taritukāmo` (*muốn vượt sang bờ bên kia*), `anissaraṇapaññā` (*không có trí tuệ về sự xuất ly*), `sapariggaha/apariggaha` (*có sở hữu / không có sở hữu*), `sukkhataraṁ` (*nơi khô ráo*), `avasaṭaṁ` (*vừa mới rời khỏi*), chuẩn hóa đối xứng 4 Phạm trú (`76.1–79.2`), và khôi phục trọn vẹn kệ Uddāna tổng kết Phẩm 1 Giới Uẩn (`83.1–83.5`).

---

## 2. Bộ Ấn Phẩm Phẩm 1 Giới Uẩn Đã Xuất Bản & Hậu Kiểm Đọc Ngược 100%

Tại thư mục `g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\Xuat_Ban_GD2_Truong_Bo\01_Pham_Gioi_Uan_DN1_13\`:
- `Bilara_JSON\`: `13` tệp `dn1..dn13_translation-vi-chuan.json` (khớp khóa 1–1 `4.306/4.306` phân đoạn, sạch 100% Hiến pháp `v1.1.0-LOCKED`).
- `HTML_Song_Ngu\`: `13` tệp `dn1..dn13_Song_Ngu_Pali_Viet.html` tương tác (điều hướng trước/sau/mục lục, nút so sánh HT. Thích Minh Châu).
- `Word_DOCX\`: `26` tệp đơn (`dn1..dn13` Song ngữ & Thuần Việt) + **2 tệp hợp nhất trọn Phẩm 1** tại thư mục gốc:
  - `DN_Pham1_Gioi_Uan_Tron_Bo_Song_Ngu_Pali_Viet.docx` (`8.849` đoạn văn đã đọc ngược bằng `python-docx`)
  - `DN_Pham1_Gioi_Uan_Tron_Bo_Thuan_Viet.docx` (`4.333` đoạn văn đã đọc ngược bằng `python-docx`)
- `Markdown_AI\`: `26` tệp Song ngữ & Thuần Việt.
- Mục lục & Báo cáo kiểm định Phẩm 1:
  - `00_MUC_LUC_DN_PHAM1_GIOI_UAN.html` & `00_MUC_LUC_DN_PHAM1_GIOI_UAN.md`
  - `BAO_CAO_KIEM_DINH_PHAM_1_GIOI_UAN_DN1_13.md` (đủ `27/27` lô, bảng đối chiếu đầy đủ không ô trống).

---

## 3. Kế Hoạch Triển Khai Phẩm 2 — Phẩm Lớn (*Mahāvagga*, `DN 14`–`DN 23`, `6.115` đoạn)

Toàn bộ tệp nguồn Pāli Mahāsaṅgīti + HTML + Sujato EN JSON của `DN 14`–`DN 23` đã có sẵn tại `cache\` (đã tải đủ 33/33 bài Trường Bộ từ Phiên 2A):
- `dn14` (*Mahāpadānasutta* — Kinh Đại Bổn): **851 đoạn**
- `dn15` (*Mahānidānasutta* — Kinh Đại Duyên): **277 đoạn**
- `dn16` (*Mahāparinibbānasutta* — Kinh Đại Bát-Niết-bàn): **1.664 đoạn**
- `dn17` (*Mahāsudassanasutta* — Kinh Đại Thiện Kiến Vương): **444 đoạn**
- `dn18` (*Janavasabhasutta* — Kinh Janavasabha): **299 đoạn**
- `dn19` (*Mahāgovindasutta* — Kinh Đại Điển Tôn): **559 đoạn**
- `dn20` (*Mahāsamayasutta* — Kinh Đại Hội): **337 đoạn**
- `dn21` (*Sakkapañhasutta* — Kinh Đế-thích Sở Vấn): **515 đoạn**
- `dn22` (*Mahāsatipaṭṭhānasutta* — Kinh Đại Niệm Xứ): **454 đoạn**
- `dn23` (*Pāyāsisutta* — Kinh Pāyāsi): **715 đoạn**

### Phân lô khuyến nghị giữ chuẩn `0%` nén ngữ cảnh (3 phiên cho trọn Phẩm 2):
1. **Phiên 2C (`phase2c` — ~12 lô, ~1.960 đoạn):**
   - Khai báo lô nguyên tử theo ranh giới tiểu mục sạch trong `config.py`, bổ sung quy tắc danh từ riêng & số học đặc thù Phẩm 2 (*Vipassī, Sikhī, Vessabhū, Kakusandha, Koṇāgamana, Kassapa, Bandhumatī, Kusinārā, Pāvā, Vesālī, Cāpāla, Ambapālī, Cunda, Subhadda, Mallā, 91 kiếp, 31 kiếp, 32 đại nhân tướng...*) vào `audit_gate.py`, chạy `prepare_batch.py --phase phase2c`.
   - Thực thi đủ 7 Chốt chặn cho trọn bài **`DN 14`** (5 lô, 851 đoạn) + trọn bài **`DN 15`** (2 lô, 277 đoạn) + nửa đầu **`DN 16`** (Tụng phẩm 1–3, ~5 lô, ~830 đoạn), đồng bộ `canonical_tm.json`, rồi khóa sổ sang `HANDOFF_PHASE2D.md`.
2. **Phiên 2D (`phase2d` — ~13 lô, ~2.136 đoạn):** Nửa sau **`DN 16`** (Tụng phẩm 4–6, ~5 lô) + trọn bài **`DN 17`** (3 lô) + **`DN 18`** (2 lô) + **`DN 19`** (3 lô).
3. **Phiên 2E (`phase2e` — ~12 lô, ~2.021 đoạn):** Trọn bài **`DN 20`** (2 lô) + **`DN 21`** (3 lô) + **`DN 22`** (3 lô) + **`DN 23`** (4 lô) + mở rộng `publish_sutta.py` & `verify_publish.py` (`--phase phase2_v2`) xuất bản trọn Phẩm 2 (*Mahāvagga*, 10 bài, `6.115` đoạn) vào `Xuat_Ban_GD2_Truong_Bo\02_Pham_Lon_DN14_23\`.

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (Bắt Đầu Phiên 2C — Khởi Động Phẩm 2 *Mahāvagga* `DN 14`–`DN 16`)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\HANDOFF_PHASE2C.md và 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) để triển khai Phiên 2C — khởi động Phẩm 2 Phẩm Lớn (Mahāvagga) Trường Bộ Kinh: khảo sát ranh giới tiểu mục sạch và khai báo lô nguyên tử trong config.py cho DN 14 (851 đoạn), DN 15 (277 đoạn) và nửa đầu DN 16 (Tụng phẩm 1–3, ~830 đoạn; tổng ~12 lô), bổ sung quy tắc danh từ riêng/số học đặc thù Phẩm 2 vào audit_gate.py, chạy prepare_batch.py --phase phase2c thừa kế canonical_tm.json (12.543 mệnh đề), thực thi đủ 7 Chốt chặn (3 Agent T1–R1 mù–T2 + 2 Cổng cơ học + 0% nén ngữ cảnh), đồng bộ canonical_tm.json, kiểm chứng khớp khóa 1–1 toàn bài DN 14–DN 15 và nửa đầu DN 16, rồi khóa sổ sang HANDOFF_PHASE2D.md.
```
