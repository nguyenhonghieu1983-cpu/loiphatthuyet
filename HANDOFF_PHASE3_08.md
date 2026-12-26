# HỒ SƠ KHÓA SỔ PHA `phase3_07` (TRUNG BỘ KINH TẬP 2 *MAJJHIMAPAṆṆĀSA* — `MN 65`–`MN 76`) — BÀN GIAO PHIÊN `phase3_08` (`HANDOFF_PHASE3_08.md`)

- **Ngày khóa sổ `phase3_07`:** `2026-12-21`
- **Phiên thực hiện `phase3_07`:** `conversation://26ab51c0-317d-4d65-be62-d5da1567e8a2`
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Trạng thái Giai đoạn 3 — Phiên `phase3_07` (`MN 65`–`MN 76`, phần 2/5 Tập 2 *Majjhimapaṇṇāsa*: hoàn tất Phẩm 2 *Bhikkhuvagga* `MN 65`–`MN 70` gồm `Tassuddānaṁ` + 6 kinh đầu Phẩm 3 *Paribbājakavagga* `MN 71`–`MN 76`, `17` lô nguyên tử, `1.980` phân đoạn):** **HOÀN TẤT KIỂM ĐỊNH 100%** (`17/17` lô `AUDITED`, `12/12` bài kinh `AUDITED`, `51/51` Subagent T1–R1–T2 + chính phiên điều phối đều `0%` nén ngữ cảnh, `17/17` gói R1-BLIND xác minh `100%` mù tuyệt đối trên `transcript.jsonl`, `0` lỗi cứng và `6` cảnh báo mềm dương tính giả đại từ `no` trên Gate 2, khớp khóa Bilara 1–1 tuyệt đối `1.980/1.980` đoạn, cân bằng ngoặc kép/đơn/tròn `diff=0/0/0` và `min_depth=0/end_depth=0` trên cả `12/12` bài kinh, `0` ngoặc thẳng, `0` lỗi Hiến pháp/vệ sinh bản giao).
- **Mốc xuất bản:** Chưa đến mốc xuất bản tập ở phiên này (`publish_milestone = null`; mốc xuất bản Tập 2 `PUBLISH_MN_PANNASA2` nằm tại `phase3_10`).

---

## 1. Bảng Khóa Sổ Chi Tiết Pha `phase3_07` (`MN 65`–`MN 76` — Đã Kiểm Định 100%)

| Lô | Phạm vi kinh | Số đoạn | Trạng thái | Subagent `0%` Compact / Mù | R1-BLIND (`H/M/L`) | T2 Phán quyết (`A/M/R`) | Chú thích ngữ văn | Gate 2 (Cứng/Mềm) | SHA-256 (12 ký tự) |
|---|---|---:|---|---|---|---|---:|---|---|
| `mn65_b01` | MN 65 phần 1/2 (*Bhaddālisutta*, `mn65:0.1`..`21.5`, dq=0) | 126 | `AUDITED` | 3/3 PASS / B=0 | 15 (`0H/2M/13L`) | 15 (`11A/3M/1R`) | 9 | `0 / 0` | `bbb20a8456c7` |
| `mn65_b02` | MN 65 phần 2/2 (`mn65:22.1`..`34.7`, giới học & luyện ngựa hiền) | 85 | `AUDITED` | 3/3 PASS / B=0 | 11 (`0H/4M/7L`) | 11 (`8A/3M/0R`) | 9 | `0 / 0` | `3ca3035e7251` |
| `mn66_b01` | MN 66 phần 1/2 (*Laṭukikopamasutta*, `mn66:0.1`..`12.17`, DQ=+1 nối b02) | 110 | `AUDITED` | 3/3 PASS / B=0 | 38 (`0H/8M/30L`) | 38 (`35A/3M/0R`) | 9 | `0 / 0` | `5607d3a31e79` |
| `mn66_b02` | MN 66 phần 2/2 (`mn66:13.1`..`34.7`, DQ=-1 đóng tại `34.3`) | 92 | `AUDITED` | 3/3 PASS / B=0 | 12 (`0H/2M/10L`) | 12 (`9A/2M/1R`) | 9 | `0 / 0` | `5c12e8d956b3` |
| `mn67_b01` | MN 67 trọn bài (*Cātumasutta*, `mn67:0.1`..`20.4`) | 129 | `AUDITED` | 3/3 PASS / B=0 | 13 (`0H/3M/10L`) | 13 (`9A/4M/0R`) | 9 | `0 / 0` | `7b4e0e42c176` |
| `mn68_b01` | MN 68 trọn bài (*Naḷakapānasutta*, `mn68:0.1`..`24.8`) | 177 | `AUDITED` | 3/3 PASS / B=0 | 24 (`0H/12M/12L`) | 24 (`20A/3M/1R`) | 9 | `0 / 2`* | `4cfdb5fb365a` |
| `mn69_b01` | MN 69 trọn bài (*Goliyānisutta*, `mn69:0.1`..`19.10`) | 104 | `AUDITED` | 3/3 PASS / B=0 | 11 (`0H/1M/10L`) | 11 (`9A/1M/1R`) | 9 | `0 / 0` | `d355e73e419a` |
| `mn70_b01` | MN 70 phần 1/2 (*Kīṭāgirisutta*, `mn70:0.1`..`10.10`, dq=0) | 91 | `AUDITED` | 3/3 PASS / B=0 | 12 (`0H/4M/8L`) | 12 (`9A/2M/1R`) | 9 | `0 / 0` | `6783dfbb0d25` |
| `mn70_b02` | MN 70 phần 2/2 (`mn70:11.1`..`28.4`, 7 hạng người & *Tassuddānaṁ*) | 112 | `AUDITED` | 3/3 PASS / B=0 | 11 (`0H/2M/9L`) | 11 (`9A/2M/0R`) | 9 | `0 / 0` | `d6bc3a7fcf69` |
| `mn71_b01` | MN 71 trọn bài (*Tevijjavacchasutta*, mở Phẩm 3 *Paribbājakavagga*) | 46 | `AUDITED` | 3/3 PASS / B=0 | 13 (`0H/7M/6L`) | 13 (`9A/2M/2R`) | 9 | `0 / 0` | `885308dd11b2` |
| `mn72_b01` | MN 72 trọn bài (*Aggivacchasutta*, `mn72:0.1`..`22.3`, 10 vô ký & lửa tắt) | 161 | `AUDITED` | 3/3 PASS / B=0 | 17 (`0H/3M/14L`) | 17 (`12A/2M/3R`) | 9 | `0 / 0` | `8cc0fc39e4c8` |
| `mn73_b01` | MN 73 trọn bài (*Mahāvacchasutta*, `mn73:0.1`..`28.11`) | 140 | `AUDITED` | 3/3 PASS / B=0 | 16 (`0H/2M/14L`) | 16 (`15A/1M/0R`) | 9 | `0 / 0` | `5403fd4c4684` |
| `mn74_b01` | MN 74 trọn bài (*Dīghanakhasutta*, `mn74:0.1`..`16.5`) | 104 | `AUDITED` | 3/3 PASS / B=0 | 13 (`0H/2M/11L`) | 13 (`9A/2M/2R`) | 9 | `0 / 0` | `d86e7f545b16` |
| `mn75_b01` | MN 75 phần 1/2 (*Māgaṇḍiyasutta*, `mn75:0.1`..`15.14`, dq=0) | 146 | `AUDITED` | 3/3 PASS / B=0 | 29 (`0H/12M/17L`) | 29 (`24A/3M/2R`) | 10 | `0 / 4`* | `ad7324441ad5` |
| `mn75_b02` | MN 75 phần 2/2 (`mn75:16.1`..`28.5`, *Ārogyaparamā* & người mù) | 117 | `AUDITED` | 3/3 PASS / B=0 | 30 (`0H/6M/24L`) | 30 (`22A/8M/0R`) | 9 | `0 / 0` | `6ff21eeee9df` |
| `mn76_b01` | MN 76 phần 1/2 (*Sandakasutta*, `mn76:0.1`..`19.1`, Makkhali `16.11`, dq=0) | 141 | `AUDITED` | 3/3 PASS / B=0 | 21 (`0H/6M/15L`) | 21 (`14A/4M/3R`) | 10 | `0 / 0` | `ac52df614544` |
| `mn76_b02` | MN 76 phần 2/2 (`mn76:20.1`..`54.5`, sửa SQ `mn76:22.2`) | 99 | `AUDITED` | 3/3 PASS / B=0 | 12 (`0H/2M/10L`) | 12 (`10A/2M/0R`) | 9 | `0 / 0` | `8de215c55870` |
| **TỔNG `phase3_07`** | **`MN 65`–`MN 76` (`12` bài kinh)** | **1.980** | **17/17 `AUDITED`** | **51/51 PASS / B=0** | **298** (`0H/78M/220L`) | **298** (`234A/47M/17R`) | **155** | **`0 / 6`*** | — |

*\*Ghi chú về 6 cảnh báo mềm `NEGATION_REVIEW` trên Gate 2: cả 6 đều là dương tính giả do đại từ enclitic `no` (“chúng con / của chúng tôi”, KHÔNG phải phủ định `no`) tại `mn68:7.7`, `mn68:8.4` và `mn75:5.10`, `mn75:8.8`, `mn75:8.18`, `mn75:8.27` — đã giải trình đầy đủ trong từng `audit_log.json`.*

- **Khớp khóa 1–1 & cân bằng ngoặc đọc ngược độc lập (trọn `12/12` bài kinh `MN 65`–`MN 76`, `min=0/0/0`, `end=0/0/0`, `bad=0`, `empty=0`):**
  - `mn65`: `211/211` | `DQ=34/34`, `SQ=35/35`, `PR=0/0` | `PASS`
  - `mn66`: `202/202` | `DQ=12/12`, `SQ=66/66`, `PR=14/14` | `PASS`
  - `mn67`: `129/129` | `DQ=25/25`, `SQ=16/16`, `PR=0/0` | `PASS`
  - `mn68`: `177/177` | `DQ=13/13`, `SQ=37/37`, `PR=0/0` | `PASS`
  - `mn69`: `104/104` | `DQ=3/3`, `SQ=19/19`, `PR=0/0` | `PASS`
  - `mn70`: `203/203` | `DQ=30/30`, `SQ=55/55`, `PR=12/12` | `PASS`
  - `mn71`: `46/46` | `DQ=16/16`, `SQ=5/5`, `PR=0/0` | `PASS`
  - `mn72`: `161/161` | `DQ=43/43`, `SQ=91/91`, `PR=2/2` | `PASS`
  - `mn73`: `140/140` | `DQ=28/28`, `SQ=10/10`, `PR=3/3` | `PASS`
  - `mn74`: `104/104` | `DQ=21/21`, `SQ=19/19`, `PR=2/2` | `PASS`
  - `mn75`: `263/263` | `DQ=50/50`, `SQ=29/29`, `PR=2/2` | `PASS`
  - `mn76`: `240/240` | `DQ=25/25`, `SQ=47/47`, `PR=4/4` | `PASS`
- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`29.395` mệnh đề chuẩn** (tăng **`+1.251`** mệnh đề chuẩn mới trong `phase3_07`, từ mốc `28.144` cuối `phase3_06`: đợt 1 `+338`, đợt 2 `+292`, đợt 3 `+305`, đợt 4 `+316`).
- **Tổng tích lũy toàn dự án đến cuối `phase3_07`:** **`284/284` lô** (`249` `PUBLISHED` + `35` `AUDITED`), **`411/411` bài kinh** (`385` `PUBLISHED` + `26` `AUDITED`), **`852/852` Subagent T1–R1–T2 (+ `1` Subagent xuất bản 2H) `0%` nén ngữ cảnh**, **`43.477` phân đoạn Bilara duy nhất**, **`29.395` mệnh đề TM chuẩn**.

---

## 2. Hạ Tầng Đã Cập Nhật & Các Khóa Đồng Bộ Ngữ Văn (`MN 65`–`MN 76`)

### A. Hạ tầng pipeline đã cập nhật trong `phase3_07`
- `config.py`: đã bổ sung khóa vagga `paribbajaka` (Phẩm 3: Phẩm Du Sĩ *Paribbājakavagga*) vào `MN_VAGGA_NAMES`, đăng ký `mn65`–`mn76` vào `_MN_SPECS`, thêm `17` lô nguyên tử `phase3_07` (`max 177 segs/lô`, ranh giới sạch `dq=0` cho `mn65`, `mn70`, `mn75`, `mn76`; `mn66` tách chủ đề `mn66:13.1` với ngoặc kép dài `DQ=+1` ở `b01` đóng `DQ=-1` tại `mn66:34.3` ở `b02`) vào `PHASE3_BATCHES`.
- `audit_gate.py`: đã bổ sung `8` quy tắc số học đặc thù `MN 73`/`MN 76` (`ekūnapaññāsa paribbājakasate/nāgāvāsasate`=4.900, `saṭṭhi ca satāni cha ca satāni`=6.000/600, `vīse indriyasate`=2.000, `tiṁse nirayasate`=3.000, `chattiṁsa rajodhātuyo`=36, `satta papātasatāni`=700, `satta supinasatāni`=700, `pañca satāni`=500) và `18` quy tắc dấu phụ danh từ riêng / tên kinh Mahāsaṅgīti (đã kiểm `SELF-MATCHES: 0`).
- `fetch_resources.py` & `prepare_batch.py`: hoạt động động hoàn chỉnh cho `phase3_*`.

### B. Các hiệu đính & đồng bộ học thuật nổi bật (`MN 65`–`MN 76`)
- **Xử lý dị bản & lỗi nguồn Bilara Mahāsaṅgīti có chú thích rõ ràng:**
  - `mn68:2.2`: Bilara MS ghi `bhaddiyo`, `kimilo`, `koṇḍañño` (khác dị bản `Nandiya`/`Kimbila`/`Kuṇḍadhāna` ở bản cũ/EN Sujato), giữ chuẩn MS kèm chú thích văn bản học.
  - `mn68:18.7`: Bilara MS khuyết `sīlañca` (chỉ có 4 phẩm tính `saddhā`, `suta`, `cāga`, `paññā`), giữ sát gốc MS kèm ghi chú kiểm tra.
  - `mn70:20.2`, `21.2`: Bilara MS ghi khẳng định `ekacce āsavā parikkhīṇā honti` (đối chiếu dị bản `bj/pts1ed aparikkhīṇā`), giữ sát MS kèm chú thích đối chiếu EN Sujato & HTMC.
  - `mn76:16.11`, `17.14`: giữ chuẩn 100% số học vũ trụ học Makkhali Gosāla (`1.400.000`, `6.000`, `600`, `500`, `62`, `4.900 × 3`, `2.000`, `3.000`, `36`, `700 × 2`, `8.400.000`) và chú thích dị bản MN 76 không có `satta pavuṭasatāni`.
  - `mn76:22.2`: nguồn Bilara MS lệch `SQ=+1` (`37/36`, `end_depth=1`) do lược `…pe…`; đã sắp xếp ranh giới trích dẫn `‘…’` cân đối hoàn chỉnh (`SQ=47/47, min=0, end=0`) kèm chú thích văn bản học.
- **Sửa lỗi ngữ pháp, biến cách & từ vựng trọng yếu:**
  - `mn65_b01`: sửa `saṅkameyya` (`saṁ+√kam ≠ √saṅk` → `"bước lánh sang chỗ khác"`), đồng bộ `saddhāvimutto` (`"tín giải thoát"`).
  - `mn65_b02`: sửa `mā ... parihāyī` sau `Sace` (sắc thái lo ngại), `rattaññutaṁ` (`"sự lâu đời"`), phân biệt `pāṇiyañca` (xoa bóp bằng tay ≠ `pānīya`).
  - `mn66_b01/b02`: sửa `6.17` (`sabbā tā`), `6.28` (`na tveva varaṁ`), `10.3/10.6/12.8/12.11` (bỏ nhân quả `"khiến"` sai), `ayokaṭāhe` (`"chảo sắt nung nóng"`), `miḷhasukhaṁ` (`19.1`), đồng bộ `sinh y` (`upadhi`).
  - `mn67_b01`: sửa `cātumeyyakā sakyā` (`"những người họ Thích ở Cātumā"`), `ovaditabbaṁ anusāsitabbaṁ`, `Cātumā`/`Āmalakīvana`.
  - `mn68_b01`: sửa `tadatthāya` (tránh nhầm *tathatā*), `uddissa`, `āyasmā` cho cư sĩ nam (`"vị đáng kính"`).
  - `mn69_b01`: giữ nhất quán chính tả MS **`Goliyāni` / `Goliyānisutta`** (không dùng `Gulisàni`/`Gulissāni` trong chính văn), đồng bộ `samādāya vattitabbā` (`19.8` ↔ `19.9`).
  - `mn70_b01/b02`: phân biệt đại từ ngôi 3 `các vị ấy` vs ngôi 2 `các vị` (`4.4, 5.4, 6.9`), `aññātaṁ` (`a-ñātaṁ`), `paññāya mattaso nijjhānaṁ khamanti`, hoàn tất Kết Phẩm 2 *Bhikkhuvagga* & *Tassuddānaṁ* 10 tên kinh.
  - `mn71_b01`: tách `satataṁ samitaṁ` vs `sataṁ`, sửa `dhammassa cānudhammaṁ` (`5.4, 6.1, 6.2, 10.1`), `ekanavuto kappo` (`14.2`), `suññaṁ ... saggūpagena` (`15.1–15.2`).
  - `mn72_b01`: đồng bộ `upapajjati` (`54/54`) & `na upeti` (`29/29`), sửa `āyatiṁ anuppādadhammaṁ`, `"cây thốt-nốt"` (sửa lỗi `"thốt-lốt"`), `mahāsālarukkho` (`"cây Sa-la lớn"`).
  - `mn73_b01`: đồng bộ `Vacchagotta` / `Mahāvacchasutta` (`0` `Vaccaghotta`), sửa `udakepi abhijjamāne` (`19.2` → `"nước không bị rẽ ra"`), khóa `100..500` & `100.000 đời`.
  - `mn74_b01`: trích dẫn lồng 3 cấp (`DQ=21/21, SQ=19/19`), sửa `ucchādana-parimaddana`/`bhedana`/`palokato` (`9.1–9.2`).
  - `mn75_b01/b02`: sửa `bhūnahu`, `sutte ocarati` (`"lưu truyền"`), `nisinnaṁ`, `piheti`, `Ārogyaparamā lābhā` (`"lợi đắc tối thượng"`), `vighātassa` (`"phiền muộn"` ≠ `kilesa`), bỏ `"chính thức"` (`24.7`).
  - `mn76_b01/b02`: khôi phục `sammaggatā` (`7.2/8.3`), `yonipamukha`, `nigaṇṭhigabbhā` (`"bảy thai sinh từ đốt"`), `aladdhabbaṁ ahosi` (`21.4`).

---

## 3. Kế Hoạch Triển Khai Phiên Kế Tiếp (`phase3_08` — Trung Bộ Tập 2 *Majjhimapaṇṇāsa*: `MN 77`–`MN 84`)

- **Phạm vi `phase3_08` (theo `campaign_queue.json`):** Tập 2 Trung 50 Kinh (*Majjhimapaṇṇāsa*, `MN 51`–`MN 100`) phần 3/5 — **`mn77..mn84` (`8` bài kinh, `1.837` phân đoạn Bilara)**:
  - Hoàn tất Phẩm 3 *Paribbājakavagga* (`MN 77`–`MN 80`, gồm `Tassuddānaṁ` ở `mn80`).
  - Mở đầu Phẩm 4 *Rājavagga* (`MN 81`–`MN 84`).
- **Mốc xuất bản:** `publish_milestone = null` (mốc xuất bản Tập 2 `PUBLISH_MN_PANNASA2` nằm tại `phase3_10`).
- **Các bước bắt buộc khi bắt đầu `phase3_08`:**
  1. Khảo sát ranh giới sạch (`dq=0, sq=0`) cho `mn77..mn84`, thêm khóa vagga `raja` (Phẩm 4: Phẩm Vua *Rājavagga*) vào `MN_VAGGA_NAMES`, đăng ký `mn77`–`mn84` vào `_MN_SPECS`, chia lô nguyên tử `<= 190`–`200` đoạn với `"phase": "phase3_08"` trong `config.py`.
  2. Bổ sung quy tắc số học & dấu phụ danh từ riêng Mahāsaṅgīti đặc thù `MN 77`–`MN 84` vào `audit_gate.py` (kiểm `SELF-MATCHES: 0` sau khi thêm!).
  3. Chạy `fetch_resources.py --phase phase3_08` & `prepare_batch.py --phase phase3_08` (kế thừa **`29.395`** mệnh đề TM chuẩn).
  4. Thực thi đủ 7 Chốt chặn theo từng đợt song song `3–5` lô (T1 → `check_compaction.py` + `audit_gate.py --batch <bid> --gate 1` + `--blind-r1` → R1-BLIND mù tuyệt đối → `check_compaction.py` → T2 → `check_compaction.py` + `audit_gate.py --batch <bid> --gate 2` → đồng bộ TM). Bảo vệ trần token `< 200k` (dùng `--mid-phase-handoff` nếu phiên chạm `~170k–190k`).
  5. Kiểm chứng đọc ngược trọn `8/8` bài kinh `MN 77`–`MN 84`, cập nhật `translation_state.json`, ghi `HANDOFF_PHASE3_09.md` và chạy `auto_relay.py --handover --completed-phase phase3_08 --handoff-file HANDOFF_PHASE3_09.md`.

---

## 4. Câu Lệnh Nối Mạch Cho Phiên Mới (`phase3_08` — Trung Bộ Kinh `MN 77`–`MN 84`)

```text
Đọc tệp g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\HANDOFF_PHASE3_08.md và 00_TU_DIEN_THUAT_NGU_CHUAN.json (v1.1.0-LOCKED) để tiếp tục Tập 2 Trung Bộ Kinh (Majjhimapaṇṇāsa), Phiên phase3_08 (mn77..mn84, 8 bài kinh, 1.837 phân đoạn): khảo sát ranh giới sạch và bổ sung vagga raja + mn77–mn84 + các lô nguyên tử phase3_08 (<= 190 đoạn/lô) vào config.py, bổ sung quy tắc số học & dấu phụ danh từ riêng MN 77–MN 84 vào audit_gate.py (kiểm self-match regex), chạy fetch_resources.py --phase phase3_08 và prepare_batch.py --phase phase3_08 (kế thừa canonical_tm.json 29.395 mệnh đề), thực thi đủ 7 Chốt chặn (T1–R1 mù–T2 + 2 Cổng cơ học + 0% nén ngữ cảnh), đồng bộ TM sau mỗi đợt, kiểm chứng đọc ngược mn77–mn84, rồi khóa sổ sang HANDOFF_PHASE3_09.md qua auto_relay.py --handover.
```
