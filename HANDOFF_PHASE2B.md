# HỒ SƠ KHÓA SỔ PHIÊN 2A (`DN 2`–`DN 7`) & BÀN GIAO TRIỂN KHAI PHIÊN 2B — HOÀN TẤT PHẨM 1 GIỚI UẨN TRƯỜNG BỘ KINH (`HANDOFF_PHASE2B.md`)

- **Ngày khóa sổ Phiên 2A:** `2026-12-20`
- **Phiên thực hiện Phiên 2A:** `conversation://4f2828bf-2b54-4253-8bbc-6e0603b10412`
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Giai đoạn 2 — Phiên 2A (`DN 2`–`DN 7`):** **HOÀN TẤT 100% (`12/12` lô `AUDITED`, `36/36` Subagent `0%` nén ngữ cảnh, `0` lỗi cứng Gate 1 & Gate 2, khớp khóa 1–1 toàn bộ 6 bài kinh `1.965/1.965` phân đoạn Bilara)**.

---

## 1. Hạ Tầng Pipeline Đã Mở Rộng Cho Giai Đoạn 2 (Trường Bộ Kinh — *Dīghanikāya*)

1. **Mở rộng 4 tệp lõi tại `pali_translator_pipeline\`:**
   - `config.py`: khai báo `PUBLISH_GD2_DIR = PROJECT_ROOT / "Xuat_Ban_GD2_Truong_Bo"`, đăng ký đầy đủ 3 Phẩm (`DN_VAGGA_NAMES`), trọn bộ **33 bài mới `DN 2`–`DN 34`** (`PHASE2_SUTTAS`, kết hợp kế thừa `DN 1` từ Pilot GĐ 0 thành `DN_BOOK_UIDS` = 34 bài), và **23 lô nguyên tử theo ranh giới tiểu mục sạch cho Phẩm 1 Giới Uẩn** (`PHASE2_BATCHES`: 12 lô `phase2a` `DN 2`–`DN 7` + 11 lô `phase2b` `DN 8`–`DN 13`).
   - `fetch_resources.py` & `prepare_batch.py`: mở rộng tham số `--phase phase2 | phase2a | phase2b`; đã tải đủ **33/33 tệp Sujato EN JSON** cùng sao lưu cục bộ 33 tệp Pāli Mahāsaṅgīti + HTML (`15.739` đoạn), đồng bộ `translation_state.json` (`+33` sutta, `+23` lô), và khởi tạo sẵn toàn bộ **23 gói lô nguyên tử Phẩm 1** (`3.644` đoạn).
   - `audit_gate.py`: bổ sung **10 quy tắc số học khóa cứng đặc thù Trường Bộ** (`1.250` Tỷ-kheo ở cả công cụ cách và sở hữu cách `aḍḍhateḷasehi/aḍḍhateḷasānaṁ`, `500` voi cái, `500` Bà-la-môn, `700` bò đực, `1.400.000` nguồn sinh, `4.900` Ājīvaka, `8.400.000` đại kiếp, `62` `dvaṭṭhi`, `100` do-tuần, `3.000` du sĩ `tiṁsamattehi paribbājakasatehi`) và **33 quy tắc dấu phụ danh từ riêng Pāli** chuẩn Mahāsaṅgīti (*Ajātasattu*, *Jīvaka Komārabhacca*, *Pūraṇa*, *Gosāla*, *Kaccāyana*, *Nigaṇṭha Nāṭaputta*, *Belaṭṭhaputta*, *Ambaṭṭha*, *Pokkharasāti*, *Ukkaṭṭhā*, *Icchānaṅgala*, *Okkāka*, *Soṇadaṇḍa*, *Campā*, *Gaggarā*, *Kūṭadanta*, *Khāṇumata*, *Mahāvijita*, *Mahāli*, *Oṭṭhaddha*, *Jāliya*, *Muṇḍiya*, *Poṭṭhapāda*, *Kevaṭṭa*, *Sālavatikā*, *Manasākaṭa*, *Aciravatī*, *Tārukkha*, *Jāṇussoṇi*, *Bimbisāra*, *Udāyibhadda*).

---

## 2. Bảng Khóa Sổ Chi Tiết Phiên 2A (`DN 2`–`DN 7` — Đã Kiểm Chứng Đọc Ngược 100%)

| Lô | Phạm vi kinh | Số đoạn | Trạng thái | Subagent `0%` Compact | R1-BLIND (`H/M/L`) | T2 Phán quyết (`A/M/R`) | Chú thích ngữ văn | Gate 2 (Cứng/Mềm) |
|---|---|---:|---|---|---|---|---:|---|
| `dn2_b01` | DN 2 phần 1/4 (`dn2:0.1`..`24.7`) | 153 | `AUDITED` | 3/3 PASS | 31 (`4H/17M/10L`) | 34 (`27A/5M/2R`) | 10 | `0 / 1` *(enclitic `no`)* |
| `dn2_b02` | DN 2 phần 2/4 (`dn2:25.0`..`42.1`) | 152 | `AUDITED` | 3/3 PASS | 20 (`1H/7M/12L`) | 24 (`22A/1M/1R`) | 7 | `0 / 0` |
| `dn2_b03` | DN 2 phần 3/4 (`dn2:43.0.1`..`82.3`) | 207 | `AUDITED` | 3/3 PASS | 32 (`5H/11M/16L`) | 34 (`27A/4M/3R`) | 10 | `0 / 0` |
| `dn2_b04` | DN 2 phần 4/4 (`dn2:83.0.1`..`102.7`) | 138 | `AUDITED` | 3/3 PASS | 17 (`0H/8M/9L`) | 28 (`24A/4M/0R`) | 9 | `0 / 0` |
| `dn3_b01` | DN 3 phần 1/3 (`dn3:0.1`..`1.23.22`) | 173 | `AUDITED` | 3/3 PASS | 20 (`0H/10M/10L`) | 49 (`47A/2M/0R`) | 8 | `0 / 0` |
| `dn3_b02` | DN 3 phần 2/3 (`dn3:1.24.0`..`2.5.5`) | 140 | `AUDITED` | 3/3 PASS | 13 (`1H/5M/7L`) | 34 (`32A/1M/1R`) | 7 | `0 / 0` |
| `dn3_b03` | DN 3 phần 3/3 (`dn3:2.6.0`..`2.22.9`) | 124 | `AUDITED` | 3/3 PASS | 22 (`0H/4M/18L`) | 28 (`26A/1M/1R`) | 7 | `0 / 0` |
| `dn4_b01` | DN 4 phần 1/2 (`dn4:0.1`..`10.16`) | 148 | `AUDITED` | 3/3 PASS | 18 (`0H/9M/9L`) | 30 (`27A/3M/0R`) | 7 | `0 / 0` |
| `dn4_b02` | DN 4 phần 2/2 (`dn4:11.0`..`27.2`) | 149 | `AUDITED` | 3/3 PASS | 15 (`0H/5M/10L`) | 16 (`12A/2M/2R`) | 5 | `0 / 1` *(enclitic `no`)* |
| `dn5_b01` | DN 5 phần 1/2 (`dn5:0.1`..`14.7`) | 190 | `AUDITED` | 3/3 PASS | 13 (`0H/5M/8L`) | 49 (`41A/7M/1R`) | 5 | `0 / 0` |
| `dn5_b02` | DN 5 phần 2/2 (`dn5:15.0`..`30.11`) | 184 | `AUDITED` | 3/3 PASS | 14 (`1H/3M/10L`) | 15 (`14A/1M/0R`) | 8 | `0 / 0` |
| `dn6_7_b01` | Trọn bài DN 6 (`156`) + DN 7 (`51`) | 207 | `AUDITED` | 3/3 PASS | 21 (`0H/13M/8L`) | 38 (`35A/3M/0R`) | 6 | `0 / 0` |
| **TỔNG PHIÊN 2A** | **6 trọn bài kinh (`DN 2`–`DN 7`)** | **1.965** | **12/12 `AUDITED`** | **36/36 PASS** | **236** (`12H/97M/127L`) | **379** (`334A/34M/11R`) | **89** | **`0` lỗi cứng / `2` mềm** |

- **Khớp khóa 1–1 toàn bài đã kiểm chứng độc lập:** `dn2` (`650/650`), `dn3` (`437/437`), `dn4` (`297/297`), `dn5` (`374/374`), `dn6` (`156/156`), `dn7` (`51/51`).
- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`11.356` mệnh đề chuẩn** (tăng **`+1.431`** mệnh đề mới trong Phiên 2A so với mốc `9.925` cuối GĐ 1).
- **Tổng tích lũy toàn dự án đến cuối Phiên 2A:** **`92/92` lô hoàn tất kiểm toán** (`80` GĐ 0+1 `PUBLISHED` + `12` Phiên 2A `AUDITED`), **`276/276` Subagent `0%` nén ngữ cảnh**, **`16.696` phân đoạn Bilara độc lập**.

### Các hiệu đính ngữ văn trọng yếu đã khóa trong Phiên 2A:
- **DN 2 (*Kinh Sa-môn Quả*):** Sửa phương hướng `puratthābhimukho` (*phương Đông*, không phải *phía Nam* — `dn2:11.4`), `cātumāsiniyā` (*lễ hội bốn tháng*), chính tả Mahāsaṅgīti `Udayabhadda`, `Nigaṇṭha Nāṭaputta`, `Sañcaya Belaṭṭhaputta`; khôi phục câu kết bị lược của Pūraṇa Kassapa (`dn2:17.5`) và 3 đoạn tự nhủ của Ajātasattu về Sañcaya (`dn2:33.4–33.6`); sửa đảo cực `doṇamite sukhadukkhe` (`dn2:20.9`) và khóa 100% 32 hạng mục số học vũ trụ Makkhali Gosāla (`dn2:20.7`); sửa `ghātetā` (*kẻ sai giết*), `gatatto` (lỗi *Gotatta*); đồng bộ 100% Tiểu–Trung–Đại giới với `DN 1`; khôi phục 3 đoạn bị sót ở bản cũ (`dn2:43.6` Phạm hạnh, `64.6` căn lưỡi, `67.2` `pabbataṁ`); sửa 3 lỗi lớn trong dụ hồ mạch ngầm Nhị Thiền (`dn2:78.1`: `āyamukhaṁ` = lối chảy vào, thứ tự Đông–Nam–Tây–Bắc, phủ định `devo ca na`); sửa chủ ngữ `viharantaṁ` (`64.3/64.9`), cú pháp `yaṁ taṁ` (`79.1`), ngoại động hóa `parippharati` → *thấm khắp/biến mãn*, `ucchādana-parimaddana` (*thoa rửa, xoa bóp*), `karaṇḍa` (*giỏ đựng rắn*), bỏ mốc thừa *"hai trăm đời"* (`93.2`), và sửa lỗi đảo nghĩa cảm thán kết kinh `khatāyaṁ / upahatāyaṁ` (*bị hủy hoại / bị tổn hại*, `102.2–102.3`).
- **DN 3 (*Kinh Ambaṭṭha*):** Hiệu đính `ataramāno` (*không vội vã*, `1.8.5`), `pāpito bhavissati` (*làm cho khốn đốn*, `1.12.2`), `sakyā` (*tài giỏi*, `1.15.17`), `pathavī undriyissati` (*mặt đất nứt toác*, `1.23.13`), đồng bộ liên lô `kaṇhā` = *đen đúa* (`1.10.3` & `2.5.4`), `apāyamukha` = *cửa suy giảm*, khôi phục 6 đoạn tán thành kệ Phạm thiên Sanaṅkumāra (`1.28.6–1.28.11`) và khung 20 đoạn Minh–Hạnh (`2.2.2–2.2.21`), giữ chuẩn 10 vị tiên hiền Mahāsaṅgīti (`Yamataggi`), chuẩn hóa xưng hô từ hòa (`ông` / `các ông`, 0 `ngươi`).
- **DN 4 (*Kinh Soṇadaṇḍa*):** Sửa lỗi chép nhầm tên *"Tôn giả Canke"* → `Soṇadaṇḍa` (`5.1`), `abbhākuṭiko` & `pubbabhāsī` (`6.24`), sửa lỗi sót mục Vệ-đà trong bản cũ khi rút từ 4 xuống 3 chi (`15.6`), đối ứng ngữ căn `paridhota` (*được gột rửa thanh tịnh*) ↔ `dhoveyya` (`21.4`, `22.1`), `onītapattapāṇiṁ` (*tay đã rời khỏi bát*, `26.1`), và sửa ngược nghĩa `patodalaṭṭhiṁ abbhunnāmeyyaṁ` (*giơ cao cây gậy đánh xe lên*) + `chattaṁ apanāmeyyaṁ` (*hạ cây lọng xuống*, `26.12–26.13`).
- **DN 5 (*Kinh Kūṭadanta*):** Chuẩn hóa 3.500 súc vật (`700 × 5` loài bò đực, bê đực, bê cái, dê, cừu — khôi phục nhóm 700 bê đực bị sót khi phóng thích ở `28.6`), thống nhất `soḷasaparikkhāra` = *mười sáu điều kiện* (`dn5_b01` ↔ `dn5_b02`), sửa đảo cực phủ định ở `dn5:17.22` (nhờ `R1-BLIND`), chuẩn hóa `anukulayañña` (*tế lễ theo truyền thống gia tộc*), khôi phục biểu tượng `sake yaññavāṭe` (*tại chính khu đàn tế của mình*, `30.5/30.7`), và cân bằng 100% ngoặc lồng 4 cấp.
- **DN 6 (*Kinh Mahāli*) & DN 7 (*Kinh Jāliya*):** Khôi phục trọn vẹn Thánh quả thứ 4 A-la-hán bị rớt mất hoàn toàn ở bản cũ (`dn6:13.8–13.9`), sửa lỗi đảo ngược phủ định cốt lõi `na kallaṁ` ở cả hai bài kinh (`dn6:19.4` & `dn7:5.4`), chuẩn hóa `ekaṁsa / ubhayaṁsa` = *định một mặt / định cả hai mặt*, sửa chỉ định từ quả Bất lai (`tattha / tasmā lokā`), đồng bộ 100% phần song hành DN 6 ↔ DN 7.

---

## 3. Kế Hoạch Triển Khai Phiên 2B (`DN 8`–`DN 13` — Hoàn Tất Phẩm 1 Giới Uẩn & Xuất Bản Phẩm 1)

Toàn bộ **11 gói lô nguyên tử của Phiên 2B (`1.679` đoạn)** đã được tạo sẵn và làm mới thừa kế `canonical_tm.json` (`11.356` mệnh đề chuẩn) tại `batches\`:
1. **Đợt 1 Phiên 2B (5 lô — `726` đoạn):**
   - `dn8_b01` (165 đoạn), `dn8_b02` (87 đoạn) — trọn bài **DN 8 (*Mahāsīhanādasutta*)**
   - `dn9_b01` (145 đoạn), `dn9_b02` (197 đoạn), `dn9_b03` (132 đoạn) — trọn bài **DN 9 (*Poṭṭhapādasutta*)**
2. **Đợt 2 Phiên 2B (6 lô — `953` đoạn):**
   - `dn10_b01` (178 đoạn, thừa kế sẵn `34 TM`), `dn10_b02` (107 đoạn, thừa kế sẵn `26 TM`) — trọn bài **DN 10 (*Subhasutta*)**
   - `dn11_b01` (199 đoạn) — trọn bài **DN 11 (*Kevaṭṭasutta*)**
   - `dn12_b01` (189 đoạn) — trọn bài **DN 12 (*Lohiccasutta*)**
   - `dn13_b01` (177 đoạn), `dn13_b02` (103 đoạn) — trọn bài **DN 13 (*Tevijjasutta*)**
3. **Xuất bản & Hậu kiểm Phẩm 1 Giới Uẩn (`DN 1`–`DN 13`):**
   - Sau khi `11/11` lô Phiên 2B đạt `AUDITED` (`33/33` Subagent `0%` nén ngữ cảnh) và đồng bộ `canonical_tm.json`, mở rộng `publish_sutta.py` & `verify_publish.py` hỗ trợ `--phase phase2_v1` (kế thừa `DN 1` từ Pilot + 12 bài mới `DN 2`–`DN 13` = trọn Phẩm 1 Giới Uẩn `4.306` đoạn) xuất bản vào `Xuat_Ban_GD2_Truong_Bo\01_Pham_Gioi_Uan_DN1_13\` (Bilara JSON, HTML song ngữ, DOCX song ngữ & thuần Việt từng bài + hợp nhất Phẩm 1, Markdown AI, Mục lục Phẩm 1, Báo cáo kiểm định Phẩm 1), rồi khóa sổ sang `HANDOFF_PHASE2C.md` (chuẩn bị Phẩm 2 — Phẩm Lớn `DN 14`–`DN 23`).

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (Bắt Đầu Phiên 2B — Hoàn Tất Phẩm 1 Giới Uẩn `DN 8`–`DN 13`)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\HANDOFF_PHASE2B.md và 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) để thực thi Phiên 2B — hoàn tất Phẩm 1 Giới Uẩn Trường Bộ Kinh (11 lô nguyên tử đã chuẩn bị sẵn cho DN 8–DN 13: dn8_b01..dn13_b02, 1.679 đoạn) đủ 7 Chốt chặn (3 Agent T1–R1 mù–T2 + 2 Cổng cơ học + 0% nén ngữ cảnh), đồng bộ canonical_tm.json, mở rộng publish_sutta.py & verify_publish.py để xuất bản và hậu kiểm đọc ngược 100% trọn bộ Phẩm 1 Giới Uẩn (kế thừa DN 1 + DN 2–DN 13 = 13 bài, 4.306 đoạn) tại Xuat_Ban_GD2_Truong_Bo\01_Pham_Gioi_Uan_DN1_13\, rồi khóa sổ sang HANDOFF_PHASE2C.md cho Phẩm 2 (Mahāvagga, DN 14–DN 23).
```
