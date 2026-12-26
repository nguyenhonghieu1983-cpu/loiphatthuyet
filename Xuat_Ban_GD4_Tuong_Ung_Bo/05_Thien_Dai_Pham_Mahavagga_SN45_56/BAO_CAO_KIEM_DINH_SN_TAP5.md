# BÁO CÁO KIỂM ĐỊNH & ĐỐI CHIẾU GIAI ĐOẠN 4 — TẬP 5 THIÊN ĐẠI PHẨM TƯƠNG ƯNG BỘ KINH (SN 45–SN 56)

- **Dự án:** Dịch Chuẩn Lời Phật Thuyết từ Nguyên bản Pāli (*Mahāsaṅgīti Tipiṭaka Buddhavasse 2500 — Bilara*) sang Tiếng Việt
- **Hiến pháp áp dụng:** `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`)
- **Phạm vi Tập 5 (*Mahāvagga*, 12 Tương ưng — khép trọn *Saṁyuttanikāya*):** Trọn bộ **620 bài/tệp kinh (`SN 45.1–SN 56.131`, thừa kế `SN 56.11` Pilot GĐ 0)**, **11,051 mã đoạn nguyên tử Bilara khóa cứng 1–1** (**84 lô nguyên tử**: 1 lô Pilot GĐ 0 `SN 56.11` (60 đoạn) + 16 lô Phiên 4.18 `SN 45.1–46.19` (2,171 đoạn) + 16 lô Phiên 4.19 `SN 46.20–47.41` (2,169 đoạn) + 17 lô Phiên 4.20 `SN 47.42–51.19` (2,171 đoạn) + 16 lô Phiên 4.21 `SN 51.20–55.23` (2,112 đoạn) + 16 lô Phiên 4.22 `SN 55.24–56.81` (2,179 đoạn) + 2 lô Phiên 4.23 `SN 56.82–56.131` (189 đoạn); **84 × 3 = 252 Subagent `T1–R1 mù–T2`**, `0%` nén ngữ cảnh, `0` lỗi cứng Gate 1 & Gate 2).

---

## 1. Bảng Tổng Hợp Kiểm Toán 7 Chốt Chặn & Kỷ Luật Không Nén Ngữ Cảnh (`Zero-Compaction`)

| Lô (`batch_id`) | Phiên | Phạm vi | Số đoạn | T1 (0% Compact) | Gate 1 | R1 Mù (0% Compact) | T2 Phân xử (0% Compact) | Gate 2 (Lỗi/Cảnh báo) | SHA-256 (12 ký tự) |
|---|---|---|---:|:---:|:---:|:---:|:---:|:---:|---|
| `sn45_b01` | Phiên 4.18 | SN 45.1–45.7 Phẩm 1 Avijjāvagga | 170 | PASS | PASS | PASS | PASS | PASS (0/1) | `c9e0abddd133` |
| `sn45_b02` | Phiên 4.18 | SN 45.8–45.10 Phẩm 1 Avijjāvagga | 85 | PASS | PASS | PASS | PASS | PASS (0/0) | `d508e5465bd2` |
| `sn45_b03` | Phiên 4.18 | SN 45.11–45.20 trọn Phẩm 2 Vihāravagga | 155 | PASS | PASS | PASS | PASS | PASS (0/0) | `e85b3b8abc72` |
| `sn45_b04` | Phiên 4.18 | SN 45.21–45.30 trọn Phẩm 3 Micchattavagga | 156 | PASS | PASS | PASS | PASS | PASS (0/0) | `7f38bdc0edf7` |
| `sn45_b05` | Phiên 4.18 | SN 45.31–45.40 trọn Phẩm 4 Paṭipattivagga | 162 | PASS | PASS | PASS | PASS | PASS (0/0) | `a4f59d54216c` |
| `sn45_b06` | Phiên 4.18 | SN 45.41–45.62 trọn Phẩm 5 Aññatitthiyapeyyāla & Phẩm 6 Sūriyapeyyāla | 117 | PASS | PASS | PASS | PASS | PASS (0/0) | `00c1c70f6708` |
| `sn45_b07` | Phiên 4.18 | SN 45.63–45.90 trọn Phẩm 7 Ekadhammapeyyāla & Phẩm 8 Dutiyaekadhammapeyyāla | 132 | PASS | PASS | PASS | PASS | PASS (0/0) | `0c7081b9aee3` |
| `sn45_b08` | Phiên 4.18 | SN 45.91–45.102 trọn Phẩm 9 Gaṅgāpeyyālavagga | 66 | PASS | PASS | PASS | PASS | PASS (0/0) | `16c598692012` |
| `sn45_b09` | Phiên 4.18 | SN 45.103–45.138 trọn Phẩm 10 Dutiyagaṅgāpeyyālavagga | 178 | PASS | PASS | PASS | PASS | PASS (0/0) | `79b77e2bacdc` |
| `sn45_b10` | Phiên 4.18 | SN 45.139–45.148 trọn Phẩm 11 Appamādapeyyālavagga | 85 | PASS | PASS | PASS | PASS | PASS (0/0) | `bda29bc3e029` |
| `sn45_b11` | Phiên 4.18 | SN 45.149–45.160 trọn Phẩm 12 Balakaraṇīyavagga | 170 | PASS | PASS | PASS | PASS | PASS (0/0) | `cd86a8df75a6` |
| `sn45_b12` | Phiên 4.18 | SN 45.161–45.170 trọn Phẩm 13 Esanāvagga | 162 | PASS | PASS | PASS | PASS | PASS (0/0) | `02f300ab27f8` |
| `sn45_b13` | Phiên 4.18 | SN 45.171–45.180 trọn Phẩm 14 Oghavagga | 129 | PASS | PASS | PASS | PASS | PASS (0/0) | `1776b7d563ca` |
| `sn46_b01` | Phiên 4.18 | SN 46.1–46.5 Phẩm 1 Pabbatavagga | 164 | PASS | PASS | PASS | PASS | PASS (0/0) | `4db1408a7b63` |
| `sn46_b02` | Phiên 4.18 | SN 46.6–46.10 Phẩm 1 Pabbatavagga | 103 | PASS | PASS | PASS | PASS | PASS (0/0) | `a2512a2f71fe` |
| `sn46_b03` | Phiên 4.18 | SN 46.11–46.19 trọn Phẩm 2 Gilānavagga | 137 | PASS | PASS | PASS | PASS | PASS (0/0) | `4e62f7a57f34` |
| `sn46_b04` | Phiên 4.19 | SN 46.20 kết Phẩm 2 Gilānavagga & SN 46.21–46.30 trọn Phẩm 3 Udāyivagga | 184 | PASS | PASS | PASS | PASS | PASS (0/0) | `a313ebd1968b` |
| `sn46_b05` | Phiên 4.19 | SN 46.31–46.40 trọn Phẩm 4 Nīvaraṇavagga | 130 | PASS | PASS | PASS | PASS | PASS (0/0) | `4ff9ecbd4626` |
| `sn46_b06` | Phiên 4.19 | SN 46.41–46.50 trọn Phẩm 5 Cakkavattivagga | 115 | PASS | PASS | PASS | PASS | PASS (0/0) | `92680a209eda` |
| `sn46_b07` | Phiên 4.19 | SN 46.51–46.52 Phẩm 6 Sākacchavagga | 168 | PASS | PASS | PASS | PASS | PASS (0/3) | `27c187928949` |
| `sn46_b08` | Phiên 4.19 | SN 46.53–46.54 Phẩm 6 Sākacchavagga | 141 | PASS | PASS | PASS | PASS | PASS (0/3) | `a9d076988654` |
| `sn46_b09` | Phiên 4.19 | SN 46.55–46.56 Phẩm 6 Sākacchavagga | 114 | PASS | PASS | PASS | PASS | PASS (0/0) | `b099d1052e20` |
| `sn46_b10` | Phiên 4.19 | SN 46.57–46.76 trọn Phẩm 7 Ānāpānavagga & Phẩm 8 Nirodhavagga | 164 | PASS | PASS | PASS | PASS | PASS (0/0) | `900a88d9339e` |
| `sn46_b11` | Phiên 4.19 | SN 46.77–46.184 trọn Phẩm 9–18 lược thuyết | 136 | PASS | PASS | PASS | PASS | PASS (0/0) | `1aa042591735` |
| `sn47_b01` | Phiên 4.19 | SN 47.1–47.5 Phẩm 1 Ambapālivagga | 114 | PASS | PASS | PASS | PASS | PASS (0/0) | `2afe0d9b496b` |
| `sn47_b02` | Phiên 4.19 | SN 47.6–47.8 Phẩm 1 Ambapālivagga | 127 | PASS | PASS | PASS | PASS | PASS (0/0) | `b2dd4dc66f89` |
| `sn47_b03` | Phiên 4.19 | SN 47.9–47.10 Phẩm 1 Ambapālivagga | 123 | PASS | PASS | PASS | PASS | PASS (0/0) | `b2005efa9b4d` |
| `sn47_b04` | Phiên 4.19 | SN 47.11–47.15 Phẩm 2 Nālandavagga | 151 | PASS | PASS | PASS | PASS | PASS (0/0) | `784f81b42d63` |
| `sn47_b05` | Phiên 4.19 | SN 47.16–47.20 Phẩm 2 Nālandavagga | 123 | PASS | PASS | PASS | PASS | PASS (0/1) | `beca9db4310b` |
| `sn47_b06` | Phiên 4.19 | SN 47.21–47.25 Phẩm 3 Sīlaṭṭhitivagga | 102 | PASS | PASS | PASS | PASS | PASS (0/0) | `f504a2e2e14d` |
| `sn47_b07` | Phiên 4.19 | SN 47.26–47.30 Phẩm 3 Sīlaṭṭhitivagga | 102 | PASS | PASS | PASS | PASS | PASS (0/0) | `d778c72f1b85` |
| `sn47_b08` | Phiên 4.19 | SN 47.31–47.40 trọn Phẩm 4 Ananussutavagga & SN 47.41 mở đầu Phẩm 5 Amatavagga | 175 | PASS | PASS | PASS | PASS | PASS (0/0) | `9fc7310a4b92` |
| `sn47_b09` | Phiên 4.20 | SN 47.42–47.50 kết Phẩm 5 Amatavagga | 159 | PASS | PASS | PASS | PASS | PASS (0/0) | `c996280c63c8` |
| `sn47_b10` | Phiên 4.20 | SN 47.51–47.104 trọn Phẩm 6–10 lược thuyết, kết Satipaṭṭhānasaṁyutta | 75 | PASS | PASS | PASS | PASS | PASS (0/0) | `ba2f66fc7cd2` |
| `sn48_b01` | Phiên 4.20 | SN 48.1–48.10 trọn Phẩm 1 Suddhikavagga | 163 | PASS | PASS | PASS | PASS | PASS (0/0) | `c598bf047ef3` |
| `sn48_b02` | Phiên 4.20 | SN 48.11–48.20 trọn Phẩm 2 Mudutaravagga | 118 | PASS | PASS | PASS | PASS | PASS (0/0) | `20fb352ba6e2` |
| `sn48_b03` | Phiên 4.20 | SN 48.21–48.30 trọn Phẩm 3 Chaḷindriyavagga | 108 | PASS | PASS | PASS | PASS | PASS (0/0) | `2f185e4500db` |
| `sn48_b04` | Phiên 4.20 | SN 48.31–48.38 Phẩm 4 Sukhindriyavagga | 131 | PASS | PASS | PASS | PASS | PASS (0/0) | `64d9e3febaa7` |
| `sn48_b05` | Phiên 4.20 | SN 48.39–48.40 Phẩm 4 Sukhindriyavagga | 90 | PASS | PASS | PASS | PASS | PASS (0/0) | `9dd8b3934cf9` |
| `sn48_b06` | Phiên 4.20 | SN 48.41–48.44 Phẩm 5 Jarāvagga | 108 | PASS | PASS | PASS | PASS | PASS (0/1) | `952ab1d66830` |
| `sn48_b07` | Phiên 4.20 | SN 48.45–48.50 Phẩm 5 Jarāvagga | 134 | PASS | PASS | PASS | PASS | PASS (0/4) | `846f805e5d08` |
| `sn48_b08` | Phiên 4.20 | SN 48.51–48.60 trọn Phẩm 6 Sūkarakhatavagga | 185 | PASS | PASS | PASS | PASS | PASS (0/1) | `fd91efa71d7b` |
| `sn48_b09` | Phiên 4.20 | SN 48.61–48.70 trọn Phẩm 7 Bodhipakkhiyavagga | 119 | PASS | PASS | PASS | PASS | PASS (0/0) | `468bf2e277d5` |
| `sn48_b10` | Phiên 4.20 | SN 48.71–48.178 trọn Phẩm 8–15 lược thuyết, kết Indriyasaṁyutta | 110 | PASS | PASS | PASS | PASS | PASS (0/0) | `8acbfbeec7ee` |
| `sn49_b01` | Phiên 4.20 | SN 49.1–49.54 trọn Tương Ưng Chánh Cần Sammappadhānasaṁyutta | 95 | PASS | PASS | PASS | PASS | PASS (0/0) | `c284307eb3e4` |
| `sn50_b01` | Phiên 4.20 | SN 50.1–50.108 trọn Tương Ưng Lực Balasaṁyutta | 119 | PASS | PASS | PASS | PASS | PASS (0/0) | `c86448aff95f` |
| `sn51_b01` | Phiên 4.20 | SN 51.1–51.10 trọn Phẩm 1 Cāpālavagga | 187 | PASS | PASS | PASS | PASS | PASS (0/0) | `bcba6be9ff28` |
| `sn51_b02` | Phiên 4.20 | SN 51.11–51.14 Phẩm 2 Pāsādakampanavagga | 156 | PASS | PASS | PASS | PASS | PASS (0/1) | `48ce11e0e63f` |
| `sn51_b03` | Phiên 4.20 | SN 51.15–51.19 Phẩm 2 Pāsādakampanavagga | 114 | PASS | PASS | PASS | PASS | PASS (0/0) | `541ee9ae5a44` |
| `sn51_b04` | Phiên 4.21 | SN 51.20 kết Phẩm 2 Pāsādakampanavagga | 99 | PASS | PASS | PASS | PASS | PASS (0/0) | `138036eaef80` |
| `sn51_b05` | Phiên 4.21 | SN 51.21–51.28 Phẩm 3 Ayoguḷavagga | 148 | PASS | PASS | PASS | PASS | PASS (0/1) | `d380bb54bc69` |
| `sn51_b06` | Phiên 4.21 | SN 51.29–51.32 Phẩm 3 Ayoguḷavagga | 106 | PASS | PASS | PASS | PASS | PASS (0/3) | `580dd12afa22` |
| `sn51_b07` | Phiên 4.21 | SN 51.33–51.86 trọn Phẩm 4–8 lược thuyết, kết Iddhipādasaṁyutta | 67 | PASS | PASS | PASS | PASS | PASS (0/0) | `7170ff59492d` |
| `sn52_b01` | Phiên 4.21 | SN 52.1–52.8 Phẩm 1 Rahogatavagga | 166 | PASS | PASS | PASS | PASS | PASS (0/0) | `8025b9f2fcef` |
| `sn52_b02` | Phiên 4.21 | SN 52.9–52.24 kết Phẩm 1 & trọn Phẩm 2 Dutiyavagga, kết Anuruddhasaṁyutta | 127 | PASS | PASS | PASS | PASS | PASS (0/1) | `7c94a749690c` |
| `sn53_b01` | Phiên 4.21 | SN 53.1–53.54 trọn Tương Ưng Thiền Jhānasaṁyutta | 76 | PASS | PASS | PASS | PASS | PASS (0/0) | `6095dfe4d8c9` |
| `sn54_b01` | Phiên 4.21 | SN 54.1–54.7 Phẩm 1 Ekadhammavagga | 126 | PASS | PASS | PASS | PASS | PASS (0/0) | `9e94926a2d6c` |
| `sn54_b02` | Phiên 4.21 | SN 54.8–54.10 Phẩm 1 Ekadhammavagga | 179 | PASS | PASS | PASS | PASS | PASS (0/0) | `9b39c414da18` |
| `sn54_b03` | Phiên 4.21 | SN 54.11–54.13 Phẩm 2 Dutiyavagga | 162 | PASS | PASS | PASS | PASS | PASS (0/0) | `36613beecf28` |
| `sn54_b04` | Phiên 4.21 | SN 54.14–54.20 Phẩm 2 Dutiyavagga | 143 | PASS | PASS | PASS | PASS | PASS (0/2) | `e184ec945238` |
| `sn55_b01` | Phiên 4.21 | SN 55.1–55.5 Phẩm 1 Veḷudvāravagga | 121 | PASS | PASS | PASS | PASS | PASS (0/0) | `9a0884be7f66` |
| `sn55_b02` | Phiên 4.21 | SN 55.6 Phẩm 1 Veḷudvāravagga | 111 | PASS | PASS | PASS | PASS | PASS (0/33) | `c1de5323b6bb` |
| `sn55_b03` | Phiên 4.21 | SN 55.7–55.10 Phẩm 1 Veḷudvāravagga | 173 | PASS | PASS | PASS | PASS | PASS (0/2) | `a92abb3f9a2e` |
| `sn55_b04` | Phiên 4.21 | SN 55.11–55.20 trọn Phẩm 2 Rājakārāmavagga | 180 | PASS | PASS | PASS | PASS | PASS (0/0) | `30c3cb4b2e3c` |
| `sn55_b05` | Phiên 4.21 | SN 55.21–55.23 Phẩm 3 Saraṇānivagga | 128 | PASS | PASS | PASS | PASS | PASS (0/0) | `74843bc1b946` |
| `sn55_b06` | Phiên 4.22 | SN 55.24–55.25 Phẩm 3 Saraṇānivagga | 169 | PASS | PASS | PASS | PASS | PASS (0/0) | `8ec992fdff2b` |
| `sn55_b07` | Phiên 4.22 | SN 55.26–55.27 Phẩm 3 Saraṇānivagga | 144 | PASS | PASS | PASS | PASS | PASS (0/0) | `c0559f64f366` |
| `sn55_b08` | Phiên 4.22 | SN 55.28–55.30 Phẩm 3 Saraṇānivagga | 75 | PASS | PASS | PASS | PASS | PASS (0/0) | `d41de65248c6` |
| `sn55_b09` | Phiên 4.22 | SN 55.31–55.38 Phẩm 4 Puññābhisandavagga | 133 | PASS | PASS | PASS | PASS | PASS (0/0) | `1ab215f77a92` |
| `sn55_b10` | Phiên 4.22 | SN 55.39–55.40 Phẩm 4 Puññābhisandavagga | 87 | PASS | PASS | PASS | PASS | PASS (0/0) | `dc68fe4efe2d` |
| `sn55_b11` | Phiên 4.22 | SN 55.41–55.50 trọn Phẩm 5 Sagāthakapuññābhisandavagga | 180 | PASS | PASS | PASS | PASS | PASS (0/0) | `a59394b87659` |
| `sn55_b12` | Phiên 4.22 | SN 55.51–55.54 Phẩm 6 Sappaññavagga | 146 | PASS | PASS | PASS | PASS | PASS (0/3) | `78b0b3882708` |
| `sn55_b13` | Phiên 4.22 | SN 55.55–55.74 kết Phẩm 6 & trọn Phẩm 7 Mahāpaññavagga, kết Sotāpattisaṁyutta | 124 | PASS | PASS | PASS | PASS | PASS (0/0) | `512876a94066` |
| `sn56_b01` | Phiên 4.22 | SN 56.1–56.10 trọn Phẩm 1 Samādhivagga | 128 | PASS | PASS | PASS | PASS | PASS (0/0) | `5d546035cbfd` |
| `sn56_11_b01` | Pilot GĐ 0 | Trọn bài SN 56.11 | 60 | PASS | PASS | PASS | PASS | PASS (0/0) | `4a0738115d1e` |
| `sn56_b02` | Phiên 4.22 | SN 56.12–56.20 Phẩm 2 Dhammacakkappavattanavagga | 176 | PASS | PASS | PASS | PASS | PASS (0/0) | `e23b6a7c2e76` |
| `sn56_b03` | Phiên 4.22 | SN 56.21–56.30 trọn Phẩm 3 Koṭigāmavagga | 147 | PASS | PASS | PASS | PASS | PASS (0/0) | `dea157b7743e` |
| `sn56_b04` | Phiên 4.22 | SN 56.31–56.40 trọn Phẩm 4 Sīsapāvanavagga | 189 | PASS | PASS | PASS | PASS | PASS (0/0) | `febdd57df4ba` |
| `sn56_b05` | Phiên 4.22 | SN 56.41–56.45 Phẩm 5 Papātavagga | 134 | PASS | PASS | PASS | PASS | PASS (0/0) | `3e3bc10d3da2` |
| `sn56_b06` | Phiên 4.22 | SN 56.46–56.50 Phẩm 5 Papātavagga | 90 | PASS | PASS | PASS | PASS | PASS (0/0) | `b8c8f07f29ac` |
| `sn56_b07` | Phiên 4.22 | SN 56.51–56.60 trọn Phẩm 6 Abhisamayavagga | 123 | PASS | PASS | PASS | PASS | PASS (0/0) | `d547bd9954aa` |
| `sn56_b08` | Phiên 4.22 | SN 56.61–56.81 trọn Phẩm 7–8 & mở Phẩm 9 Āmakadhaññapeyyālavagga | 134 | PASS | PASS | PASS | PASS | PASS (0/0) | `17ea0e761233` |
| `sn56_b09` | Phiên 4.23 | SN 56.82–56.96–101 kết Phẩm 9 & trọn Phẩm 10 Catutthaāmakadhaññapeyyālavagga | 92 | PASS | PASS | PASS | PASS | PASS (0/0) | `b263d9da3def` |
| `sn56_b10` | Phiên 4.23 | SN 56.102–56.131 trọn Phẩm 11 Pañcagatipeyyālavagga | 97 | PASS | PASS | PASS | PASS | PASS (0/0) | `cc2a62fe1ae4` |

- **Kết quả Gate 2 (`gate2_report.json`):** **`84/84`** lô PASS (`0` lỗi cứng, `60` cảnh báo mềm dương tính giả hợp lệ đều đã giải trình đầy đủ trong nhật ký kiểm toán gốc).
- **Tổng hợp Hội đồng 3 Tác tử (84 lô trọn Tập 5 *Mahāvagga*, 252/252 Subagent `0%` nén ngữ cảnh):** Giám định mù `R1-BLIND` ghi nhận **`1144`** phát hiện từ các tệp `r1_findings` của phiên 4.18–4.23 (`8` HIGH, `195` MEDIUM, `941` LOW; riêng `SN 56.11` Pilot GĐ 0 lưu trọn 31 phán quyết trong nhật ký kiểm toán gốc); Phân xử viên `T2` thực hiện **`1237`** phán quyết (**`633` ACCEPTED + `199` MODIFIED = `832`** hiệu đính/đồng bộ, **`405` REJECTED** có dẫn chứng TM khóa cứng và ngữ căn Pāli), biên soạn **`802`** chú thích ngữ văn học chuyên sâu và **`1316`** ghi chú đối chiếu bản cố HT. Thích Minh Châu.
- **Bộ nhớ Dịch Chuẩn Toàn cục (`canonical_tm.json`):** **`60,220` mệnh đề chuẩn** đồng bộ xuyên Tiểu Bộ Kinh, Trường Bộ Kinh, Trung Bộ Kinh và trọn bộ Tương Ưng Bộ Kinh (`SN 1–SN 56`).

---

## 2. Điểm Hiệu Đính Ngữ Văn Học Tiêu Biểu (So Với Bản Cố HT. Thích Minh Châu)

*Ghi chú trình bày: các trích dẫn bản số hóa đối chiếu trong bảng dưới đây đã được chuẩn hóa ký tự Unicode U+00D0 về Đ và đồng bộ chính tả hiện đại để bảo đảm tính nhất quán của tệp báo cáo; nguyên văn đối chiếu giữ nguyên trong nhật ký kiểm toán gốc.*

### SN 45.1 — Kinh Vô Minh (Avijjāsutta) (*Avijjāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.1:1.2` | *ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati jetavane anāthapiṇḍikassa ārāme.* |  | Một thời, Thế Tôn trú tại Xá-vệ, ở Kỳ Viên, khu vườn của ông Anāthapiṇḍika. | HTMC dùng Thắng Lâm và Cấp Cô Độc (tệp tham chiếu còn sót ký tự mã hóa lỗi dạng D gạch ngang). T1 chuẩn hóa theo Hiến pháp v1.1.0-LOCKED: Kỳ Viên, ông Anāthapiṇḍika. |

### SN 45.2 — Kinh Một Nửa (Upaḍḍhasutta) (*Upaḍḍhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.2:1.1` | *Evaṁ me sutaṁ—* |  | Tôi đã nghe như vầy: | HTMC lược bỏ câu mở đầu Evaṁ me sutaṁ—; T1 khôi phục đầy đủ Tôi đã nghe như vầy:. |
| `sn45.2:1.2` | *ekaṁ samayaṁ bhagavā sakyesu viharati nagarakaṁ nāma sakyānaṁ nigamo.* |  | Một thời, Thế Tôn trú trong xứ người Sakya, tại một thị trấn của người Sakya tên là Nagaraka. | MS Pāli ghi Nagaraka (nagarakaṁ nāma sakyānaṁ nigamo); HTMC theo dị bản khác ghi Sakkara. T1 trung thành nguyên bản MS: Nagaraka. |
| `sn45.2:4.2` | *Mamañhi, ānanda, kalyāṇamittaṁ āgamma jātidhammā sattā jātiyā parimuccanti; jarādhammā sattā...* |  | Vì rằng, này Ānanda, nhờ nương tựa Ta làm thiện hữu mà các chúng sinh chịu sinh được giải thoát khỏi sinh; các chúng sinh ... | HTMC dịch sai mamañhi, ānanda, kalyāṇamittaṁ āgamma thành Do Ta lấy thiện làm bạn hữu; mamaṁ đồng vị với kalyāṇamittaṁ, nghĩa chuẩn là nhờ nương tựa Ta làm thiện hữu. Đồng thời chuẩn hóa chúng sinh và bổ sung sn45.2:4.4 (Kinh thứ hai.). |

### SN 45.3 — Kinh Xá-lợi-phất (Sāriputtasutta) (*Sāriputtasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.3:1.2` | *Atha kho āyasmā sāriputto yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavantaṁ abhivādetvā ...* | Bấy giờ, Tôn giả Xá-lợi-phất đi đến chỗ Thế Tôn; khi đến nơi … | Rồi Tôn giả Xá-lợi-phất đi đến chỗ Thế Tôn; đến nơi, đảnh lễ Thế Tôn rồi ngồi xuống một bên. Ngồi xuống một bên rồi, Tôn g... | R1-009 ACCEPTED. |

### SN 45.4 — Kinh Bà-la-môn Jāṇussoṇi (Jāṇussoṇibrāhmaṇasutta) (*Jāṇussoṇibrāhmaṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.4:1.3` | *Addasā kho āyasmā ānando jāṇussoṇiṁ brāhmaṇaṁ sabbasetena vaḷavābhirathena sāvatthiyā niyyāy...* |  | Tôn giả Ānanda trông thấy Bà-la-môn Jāṇussoṇi đang rời khỏi Xá-vệ trên cỗ xe ngựa cái toàn màu trắng. | HTMC ghi thiếu dấu phụ thành Jànusoni và lược nghĩa ngựa cái của vaḷavābhirathena; T1 giữ chuẩn MS Jāṇussoṇi và dịch rõ cỗ xe ngựa cái toàn màu trắng. |

### SN 45.5 — Kinh Với Mục Đích Gì (Kimatthiyasutta) (*Kimatthiyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.5:2.4` | *‘dukkhassa kho, āvuso, pariññatthaṁ bhagavati brahmacariyaṁ vussatī’ti.* |  | ‘Này chư Hiền, sống phạm hạnh dưới Thế Tôn là nhằm mục đích liễu tri khổ.’ | MS Pāli ghi bhagavati (dưới Thế Tôn), trong khi HTMC ghi dưới Sa-môn Gotama; T1 trung thành với MS Pāli. |

### SN 45.8 — Kinh Phân Tích (Vibhaṅgasutta) (*Vibhaṅgasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.8:1.4` | *“Evaṁ, bhante”ti kho te bhikkhū bhagavato paccassosuṁ.* | —Thưa vâng, bạch Thế Tôn. | “Thưa vâng, bạch Thế Tôn”, các vị Tỷ-kheo ấy vâng đáp Thế Tôn. | R1-012 ACCEPTED. |
| `sn45.8:2.1` | *“Katamo ca, bhikkhave, ariyo aṭṭhaṅgiko maggo?* | —Này các Tỷ-kheo, thế nào là con đường Thánh đạo Tám ngành? | “Và thế nào, này các Tỷ-kheo, là Thánh đạo Tám ngành? | R1-011 ACCEPTED. |
| `sn45.8:2.2` | *Seyyathidaṁ—sammādiṭṭhi …pe… sammāsamādhi.* |  | Tức là: chánh kiến … chánh định. | HTMC dịch 'chánh tri kiến'; hiệu đính thành 'chánh kiến' theo Hiến pháp v1.1.0-LOCKED (áp dụng thống nhất tại 2.2, 3.1, 3.3 và sn45.9:3.2, sn45.10:2.3). |
| `sn45.8:3.2` | *Yaṁ kho, bhikkhave, dukkhe ñāṇaṁ, dukkhasamudaye ñāṇaṁ, dukkhanirodhe ñāṇaṁ, dukkhanirodhagā...* |  | Này các Tỷ-kheo, chính là trí về khổ, trí về sự tập khởi của khổ, trí về sự diệt khổ, trí về con đường đưa đến sự diệt khổ— | HTMC dịch 'khổ tập, khổ diệt'; triển khai rõ 'sự tập khởi của khổ, sự diệt khổ' sát danh từ ghép Pāli dukkhasamudaya / dukkhanirodha. |
| `sn45.8:4.2` | *Yo kho, bhikkhave, nekkhammasaṅkappo, abyāpādasaṅkappo, avihiṁsāsaṅkappo—* |  | Này các Tỷ-kheo, chính là tư duy xuất ly, tư duy vô sân, tư duy vô hại— | Đổi trật tự Hán-Việt cứng của HTMC ('xuất ly tư duy, vô sân tư duy, vô hại tư duy') sang cú pháp Việt thuận tự nhiên: 'tư duy xuất ly, tư duy vô sân, tư duy vô hại'. |
| `sn45.8:5.2` | *Yā kho, bhikkhave, musāvādā veramaṇī, pisuṇāya vācāya veramaṇī, pharusāya vācāya veramaṇī, s...* |  | Này các Tỷ-kheo, chính là sự từ bỏ nói dối, sự từ bỏ lời nói hai lưỡi, sự từ bỏ lời nói thô ác, sự từ bỏ lời nói phù phiếm— | Hiệu đính 'nói láo' thành 'nói dối' và 'lời độc ác' thành 'lời nói thô ác' cho sát pharusāya vācāya (rough/harsh speech). |
| `sn45.8:6.2` | *Yā kho, bhikkhave, pāṇātipātā veramaṇī, adinnādānā veramaṇī, abrahmacariyā veramaṇī—* |  | Này các Tỷ-kheo, chính là sự từ bỏ sát sinh, sự từ bỏ lấy của không cho, sự từ bỏ phi Phạm hạnh— | Chuẩn hóa chính tả toàn dân: 'sát sinh' (HTMC) → 'sát sinh'; giữ đúng 'phi Phạm hạnh' (abrahmacariyā). |
| `sn45.8:7.2` | *Idha, bhikkhave, ariyasāvako micchāājīvaṁ pahāya sammāājīvena jīvitaṁ kappeti—* | … đoạn trừ tà mạng, nuôi sống với chánh mạng. | Ở đây, này các Tỷ-kheo, vị Thánh đệ tử từ bỏ tà mạng, sinh sống bằng chánh mạng— | R1-007 ACCEPTED. |
| `sn45.8:8.2` | *Idha, bhikkhave, bhikkhu anuppannānaṁ pāpakānaṁ akusalānaṁ dhammānaṁ anuppādāya chandaṁ jane...* |  | Ở đây, này các Tỷ-kheo, để cho các pháp ác, bất thiện chưa sinh không sinh khởi, vị Tỷ-kheo phát sinh ước muốn, nỗ lực, ph... | HTMC bỏ sót chủ ngữ 'bhikkhu' trong 'Idha, bhikkhave, bhikkhu'; bổ sung đầy đủ 'vị Tỷ-kheo'. Chuẩn hóa toàn bộ dạng cũ của 'sinh' → 'sinh' tại 8.2–8.5 và giữ rút gọn '…' theo đúng Mahāsaṅgīti tại 8.3–8.4. |
| `sn45.8:9.2` | *Idha, bhikkhave, bhikkhu kāye kāyānupassī viharati ātāpī sampajāno satimā, vineyya loke abhi...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo sống quán thân trên thân, nhiệt tâm, tỉnh giác, chánh niệm, chế ngự tham lam và ưu phiề... | HTMC dịch 'vineyya loke abhijjhādomanassaṁ' là 'với mục đích điều phục tham ưu ở đời'; hiệu đính theo đúng TM và phân từ/bất biến quá khứ vineyya thành 'chế ngự tham lam và ưu phiền ở đời' (áp dụng cả 9.2–9.5). |
| `sn45.8:10.2` | *Idha, bhikkhave, bhikkhu vivicceva kāmehi vivicca akusalehi dhammehi savitakkaṁ savicāraṁ vi...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo ly dục, ly các pháp bất thiện, chứng đạt và an trú Thiền thứ nhất, một trạng thái có tầ... | HTMC dịch 'vivekajaṁ pītisukhaṁ' là 'do ly dục sinh'; hiệu đính theo TM và Pāli thành 'do viễn ly sinh'. |
| `sn45.8:10.3` | *Vitakkavicārānaṁ vūpasamā ajjhattaṁ sampasādanaṁ cetaso ekodibhāvaṁ avitakkaṁ avicāraṁ samād...* | Làm cho tịnh chỉ tầm và tứ, … | Do tầm và tứ lắng dịu, vị ấy chứng đạt và an trú Thiền thứ hai, một trạng thái nội tĩnh, nhất tâm, không tầm, không tứ, vớ... | R1-004 ACCEPTED. |
| `sn45.8:10.4` | *Pītiyā ca virāgā upekkhako ca viharati sato ca sampajāno, sukhañca kāyena paṭisaṁvedeti, yaṁ...* | … mà các bậc Thánh gọi là xả niệm lạc trú, chứng và trú Thiền thứ ba. | Do ly hỷ, vị ấy trú xả, chánh niệm, tỉnh giác, cảm thọ niềm lạc nơi thân; vị ấy chứng đạt và an trú Thiền thứ ba, trạng th... | R1-003 MODIFIED. |
| `sn45.8:10.5` | *Sukhassa ca pahānā dukkhassa ca pahānā pubbeva somanassadomanassānaṁ atthaṅgamā adukkhamasuk...* |  | Do từ bỏ lạc và từ bỏ khổ, do hỷ và ưu trước đó đã chấm dứt, vị ấy chứng đạt và an trú Thiền thứ tư, một trạng thái không ... | HTMC gộp 'Sukhassa ca pahānā dukkhassa ca pahānā pubbeva somanassadomanassānaṁ atthaṅgamā' thành 'Xả lạc, xả khổ, diệt hỷ ưu đã cảm thọ trước'; dịch tách bạch sát Pāli 'Do từ bỏ lạc và từ bỏ khổ, do hỷ và ưu trước đó đã chấm dứt'. |

### SN 45.9 — Kinh Râu Lúa Mì (Sūkasutta) (*Sūkasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.9:1.2` | *“Seyyathāpi, bhikkhave, sālisūkaṁ vā yavasūkaṁ vā micchāpaṇihitaṁ hatthena vā pādena vā akka...* |  | “Này các Tỷ-kheo, ví như sợi râu lúa hay sợi râu lúa mạch đặt sai hướng, khi bị tay hay chân đè lên, sẽ đâm thủng tay hay ... | Trong tiêu đề giữ tên truyền thống đã khóa 'Kinh Râu Lúa Mì (Sūkasutta)', nhưng trong thân kinh dịch sát sāli = lúa (rice) và yava = lúa mạch (barley): 'sợi râu lúa hay sợi râu lúa mạch'. Hiệu đính 'làm đổ máu' thành 'làm chảy máu' (áp dụng cả 2.1). |
| `sn45.9:1.5` | *Evameva kho, bhikkhave, so vata bhikkhu micchāpaṇihitāya diṭṭhiyā micchāpaṇihitāya maggabhāv...* |  | Cũng vậy, này các Tỷ-kheo, một vị Tỷ-kheo với kiến đặt sai hướng, với sự tu tập con đường đặt sai hướng, sẽ đâm thủng vô m... | Chuẩn hóa 'sinh khởi' → 'sinh khởi' (áp dụng cả 2.4, 3.1, 3.3); diễn đạt rõ 'micchāpaṇihita / sammāpaṇihita' thành 'đặt sai hướng / đặt đúng hướng'. |
| `sn45.9:3.2` | *Idha, bhikkhave, bhikkhu sammādiṭṭhiṁ bhāveti vivekanissitaṁ virāganissitaṁ nirodhanissitaṁ ...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo tu tập chánh kiến nương tựa viễn ly, nương tựa ly tham, nương tựa đoạn diệt, hướng đến ... | HTMC dịch 'nissita' là 'liên hệ đến'; hiệu đính sát nghĩa thành 'nương tựa'. Dùng 'hướng đến xả ly' cho vossaggapariṇāmiṁ. |

### SN 45.10 — Kinh Nandiya (Nandiyasutta) (*Nandiyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.10:1.2` | *Atha kho nandiyo paribbājako yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavatā saddhiṁ sam...* |  | Bấy giờ, du sĩ ngoại đạo Nandiya đi đến chỗ Thế Tôn; sau khi đến, liền cùng chào hỏi thân hữu với Thế Tôn. | Bổ sung 'ngoại đạo' cho paribbājako ('du sĩ ngoại đạo Nandiya') theo quy định khóa cứng; đổi 'bạch Thế Tôn' thành 'nói với Thế Tôn' (1.3, 2.5) sát ngữ cảnh ngoại đạo gọi 'bho gotama'. |
| `sn45.10:1.4` | *“kati nu kho, bho gotama, dhammā bhāvitā bahulīkatā nibbānaṅgamā honti nibbānaparāyanā nibbā...* |  | “Thưa Tôn giả Gotama, có bao nhiêu pháp được tu tập, được làm cho sung mãn, hướng đến Niết-bàn, lấy Niết-bàn làm đích, lấy... | HTMC dịch 'bahulīkatā' là 'được làm cho viên mãn'; hiệu đính sát nghĩa thành 'được làm cho sung mãn' (viên mãn là pāripūri). |
| `sn45.10:2.1` | *“Aṭṭhime kho, nandiya, dhammā bhāvitā bahulīkatā nibbānaṅgamā honti nibbānaparāyanā nibbānap...* |  | “Này Nandiya, có tám pháp này được tu tập, được làm cho sung mãn, hướng đến Niết-bàn, lấy Niết-bàn làm đích, lấy Niết-bàn ... | HTMC lược bỏ 'bhāvitā bahulīkatā' ở câu trả lời đầu của Thế Tôn; phục hồi đầy đủ 'được tu tập, được làm cho sung mãn' theo đúng Mahāsaṅgīti. |
| `sn45.10:2.6` | *“abhikkantaṁ, bho gotama, abhikkantaṁ, bho gotama …pe…* |  | “Thật vi diệu thay, thưa Tôn giả Gotama! Thật vi diệu thay, thưa Tôn giả Gotama! … | HTMC mở rộng thêm câu ví dụ 'Như người dựng đứng lại…' và thay 'upāsakaṁ' bằng câu quy ngưỡng khái quát; bám sát nguyên bản MS: giữ rút gọn '…' tại 2.6 và dịch đầy đủ câu xin làm cư sĩ quy y trọn đời tại 2.7. |
| `sn45.10:2.7` | *upāsakaṁ maṁ bhavaṁ gotamo dhāretu ajjatagge pāṇupetaṁ saraṇaṁ gatan”ti.* | … từ nay cho đến mạng chung, con xin trọn đời quy ngưỡng. | Mong Tôn giả Gotama nhận tôi làm người cư sĩ quy y trọn đời kể từ hôm nay.” | R1-010 ACCEPTED. |
| `sn45.10:3.1` | *Avijjañca upaḍḍhañca,* |  | Vô Minh và Một Nửa, | HTMC lược bỏ kết phẩm và kệ tóm tắt (Avijjāvaggo paṭhamo + Tassuddānaṁ 4 câu kệ 3.1–3.4); bổ sung đầy đủ đúng nguyên bản Mahāsaṅgīti. |

### SN 45.11 — Kinh Trú Thứ Nhất (Paṭhamavihārasutta) (*Paṭhamavihārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.11:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên tại Xá-vệ. | Thống nhất dịch Sāvatthinidānaṁ. thành 'Nhân duyên tại Xá-vệ.' xuyên suốt sn45.11–17 (HTMC ghi không nhất quán giữa 'Ở Sāvatthi', 'Nhân duyên ở Sāvatthi' và 'Tại Sāvatthi'). |
| `sn45.11:1.2` | *“Icchāmahaṁ, bhikkhave, aḍḍhamāsaṁ paṭisallīyituṁ.* |  | “Này các Tỷ-kheo, Ta muốn sống độc cư thiền tịnh trong nửa tháng. | Dịch paṭisallīyituṁ là 'sống độc cư thiền tịnh' (giữ rõ nghĩa độc cư/tĩnh cư), sát hơn 'sống Thiền định' của HTMC ở sn45.11. |
| `sn45.11:1.4` | *“Evaṁ, bhante”ti kho te bhikkhū bhagavato paṭissutvā nāssudha koci bhagavantaṁ upasaṅkamati,...* |  | “Thưa vâng, bạch Thế Tôn”, các Tỷ-kheo ấy vâng đáp Thế Tôn, rồi không một ai đến gần Thế Tôn, ngoại trừ một người mang đồ ... | Khắc phục lỗi đánh máy lặp chữ 'một người người' trong bản số hóa HTMC. |
| `sn45.11:2.2` | *“yena svāhaṁ, bhikkhave, vihārena paṭhamābhisambuddho viharāmi, tassa padesena vihāsiṁ.* |  | “Này các Tỷ-kheo, Ta đã trú một phần trong sự an trú mà Ta từng trú khi mới giác ngộ hoàn toàn. | Dịch paṭhamābhisambuddho là 'khi mới giác ngộ hoàn toàn', tránh thêm chữ 'Chánh' vốn thuộc thuật ngữ sammāsambuddha (tương tự sn45.12:2.2). |
| `sn45.11:2.11` | *chando ca avūpasanto hoti, vitakko ca avūpasanto hoti, saññā ca avūpasantā hoti, tappaccayāp...* |  | khi ước muốn không tịnh chỉ, tầm không tịnh chỉ, tưởng không tịnh chỉ, do duyên ấy cũng có cảm thọ; | Khác biệt quan trọng so với bản HTMC: MS Pāli (sn45.11:2.11–2.12 và sn45.12:2.17–2.18) chỉ có 2 mệnh đề (ước muốn, tầm, tưởng đồng loạt không tịnh chỉ / tịnh chỉ), KHÔNG có 2 mệnh đề trung gian mà HTMC bổ sung (ước muốn tịnh chỉ nhưng tầm/tưởng chưa tịnh chỉ; ước muốn và tầm tịnh chỉ nhưng tưởng chưa tịnh chỉ). Bản T1 giữ nguyên 100% nguyên bản MS Pāli. |
| `sn45.11:2.13` | *appattassa pattiyā atthi āyāmaṁ, tasmimpi ṭhāne anuppatte tappaccayāpi vedayitan’”ti.* |  | để chứng đạt điều chưa chứng đạt thì có sự nỗ lực, và khi trạng thái ấy đã được chứng đạt thì do duyên ấy cũng có cảm thọ.’” | Appattassa pattiyā atthi āyāmaṁ: HTMC dịch 'Đối với người chưa chứng đạt, cần phải tinh tấn'. Bản T1 dịch sát ngữ pháp giống trung tính/trừu tượng 'để chứng đạt điều chưa chứng đạt thì có sự nỗ lực' (phân biệt āyāma với vīriya), đồng thời sửa mã ký tự 'Đ' (U+00D0) thành 'Đ' (U+0110) (tương tự sn45.12:2.19). |

### SN 45.12 — Kinh Trú Thứ Hai (Dutiyavihārasutta) (*Dutiyavihārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.12:1.2` | *“Icchāmahaṁ, bhikkhave, temāsaṁ paṭisallīyituṁ.* |  | “Này các Tỷ-kheo, Ta muốn sống độc cư thiền tịnh trong ba tháng. | Phục hồi trọn vẹn các đoạn sn45.12:1.2–1.4 vốn bị HTMC lược gọn bằng dấu ba chấm. |

### SN 45.13 — Kinh Bậc Hữu Học (Sekkhasutta) (*Sekkhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.13:1.2` | *Atha kho aññataro bhikkhu yena bhagavā tenupasaṅkami …pe… ekamantaṁ nisinno kho so bhikkhu b...* |  | Rồi một vị Tỷ-kheo đi đến chỗ Thế Tôn ở … ngồi xuống một bên, vị Tỷ-kheo ấy bạch Thế Tôn: | Áp dụng nguyên văn bản khớp TM chuẩn. Ở sn45.13:2.1 dịch samannāgato hoti là 'thành tựu' và giữ chủ ngữ ngầm ('vị ấy') thay vì tự thêm lại danh từ 'Tỷ-kheo'. |

### SN 45.14 — Kinh Sinh Khởi Thứ Nhất (Paṭhamauppādasutta) (*Paṭhamauppādasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.14:1.2` | *“Aṭṭhime, bhikkhave, dhammā bhāvitā bahulīkatā anuppannā uppajjanti, nāññatra tathāgatassa p...* |  | “Này các Tỷ-kheo, tám pháp này được tu tập, được làm cho sung mãn, chưa sinh khởi thì sinh khởi, không ngoài sự xuất hiện ... | Phục hồi lời gọi 'này các Tỷ-kheo' (bhikkhave) bị thiếu ở HTMC sn45.14:1.2; dịch bahulīkatā là 'được làm cho sung mãn' (thay vì 'viên mãn' vốn ứng với paripūra); chuẩn hóa dạng cũ của 'sinh' → 'sinh', 'chánh tri kiến' → 'chánh kiến', 'Đ' → 'Đ'; khóa cứng Như Lai / bậc A-la-hán / Chánh Đẳng Giác (tương tự sn45.15–17). |

### SN 45.15 — Kinh Sinh Khởi Thứ Hai (Dutiyauppādasutta) (*Dutiyauppādasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.15:1.2` | *“Aṭṭhime, bhikkhave, dhammā bhāvitā bahulīkatā anuppannā uppajjanti, nāññatra sugatavinayā.* |  | “Này các Tỷ-kheo, tám pháp này được tu tập, được làm cho sung mãn, chưa sinh khởi thì sinh khởi, không ngoài kỷ luật của b... | Dịch sugatavinayā là 'trong giới luật của bậc Thiện Thệ' (tương đồng truyền thống HTMC; tham chiếu bản Anh của Sujato: 'the Holy One’s training') (tương tự sn45.17:1.2). |

### SN 45.16 — Kinh Thanh Tịnh Thứ Nhất (Paṭhamaparisuddhasutta) (*Paṭhamaparisuddhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.16:1.2` | *“Aṭṭhime, bhikkhave, dhammā parisuddhā pariyodātā anaṅgaṇā vigatūpakkilesā anuppannā uppajja...* |  | “Này các Tỷ-kheo, tám pháp này thanh tịnh, trong sáng, không tì vết, đã lìa các tùy phiền não, chưa sinh khởi thì sinh khở... | Dịch anaṅgaṇā là 'không tì vết' (sát nghĩa hơn 'không cấu uế') và vigatūpakkilesā là 'đã lìa các tùy phiền não' (HTMC lược mất tiền tố upa-, chỉ ghi 'phiền não'). Áp dụng thống nhất cho sn45.16–17 và phục hồi đầy đủ 4 tính từ bị HTMC lược ở sn45.17:1.2. |

### SN 45.18 — Kinh Vườn Gà Thứ Nhất (Paṭhamakukkuṭārāmasutta) (*Paṭhamakukkuṭārāmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.18:1.2` | *ekaṁ samayaṁ āyasmā ca ānando āyasmā ca bhaddo pāṭaliputte viharanti kukkuṭārāme.* |  | Một thời, Tôn giả Ānanda và Tôn giả Bhadda trú tại Pāṭaliputta, ở Vườn Gà (Kukkuṭārāma). | Chuẩn hóa dấu phụ MS Pāli 'Pāṭaliputta', 'Kukkuṭārāma' (HTMC số hóa thiếu dấu thành 'Pātaliputta', 'Kukkutàràma'); sn45.18:1.1 dùng nguyên văn TM 'Tôi đã nghe như vầy:'; sn45.18:1.4 bổ sung 'đáng ghi nhớ' cho sāraṇīyaṁ vốn bị thiếu ở HTMC. |
| `sn45.18:2.4` | *Bhaddako kho te, āvuso bhadda, ummaṅgo, bhaddakaṁ paṭibhānaṁ, kalyāṇī paripucchā.* |  | Tốt lành thay, này Hiền giả Bhadda, là sự thấu suốt của Hiền giả; tốt lành thay là sự biện tài; tốt đẹp thay là câu hỏi. | Dịch ummaṅgo là 'cách tiếp cận' (HTMC dịch quá sát mặt chữ là 'đường hầm (ummagga)'), đồng thời giữ sắc thái khen ngợi ứng với cách chơi chữ tên riêng Bhadda qua 'khéo thay' (tương tự sn45.19:1.5 và sn45.20:1.5). |
| `sn45.18:2.5` | *Evañhi tvaṁ, āvuso bhadda, pucchasi:* |  | Vì rằng, này Hiền giả Bhadda, Hiền giả đã hỏi như sau: | Giữ nguyên cấu trúc câu xác nhận 'Evañhi tvaṁ, āvuso bhadda, pucchasi:' ('Vì rằng, này Hiền giả Bhadda, Hiền giả đã hỏi như sau:') thay vì chuyển thành câu hỏi 'có phải ... chăng?' như HTMC (tương tự sn45.19:1.6 và sn45.20:1.6). |

### SN 45.20 — Kinh Vườn Gà Thứ Ba (Tatiyakukkuṭārāmasutta) (*Tatiyakukkuṭārāmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.20:1.2` | *“‘Brahmacariyaṁ, brahmacariyan’ti, āvuso ānanda, vuccati.* |  | “‘Phạm hạnh, Phạm hạnh’, này Hiền giả Ānanda, người ta nói như vậy. | Phục hồi tên riêng 'Ānanda' trong lời gọi 'āvuso ānanda' (HTMC sn45.20:1.2 chỉ ghi 'thưa Hiền giả'). |
| `sn45.20:1.16` | *Dasamaṁ.* |  | Thứ mười. | Phục hồi trọn vẹn phần kết bài/kết phẩm (sn45.20:1.16–1.18) và kệ tóm tắt Tassuddānaṁ (sn45.20:2.0–2.4) vốn không có trong bản tham chiếu HTMC. |
| `sn45.20:2.4` | *kukkuṭārāmena tayoti.* | (bản HTMC không có phần kết phẩm và kệ tóm tắt Tassuddānaṁ) | cùng ba kinh Vườn Gà. | R1-01 ACCEPTED. |

### SN 45.21 — Kinh Tà Tánh (Micchattasutta) (*Micchattasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.21:1.5` | *Seyyathidaṁ—micchādiṭṭhi …pe… micchāsamādhi.* |  | Tức là: tà kiến … tà định. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.22 — Kinh Bất Thiện Pháp (Akusaladhammasutta) (*Akusaladhammasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.22:1.2` | *“Akusale ca kho, bhikkhave, dhamme desessāmi, kusale ca dhamme.* | Ta sẽ giảng cho các Ông về bất thiện pháp và thiện pháp. | “Này các Tỷ-kheo, Ta sẽ giảng về các pháp bất thiện và các pháp thiện. | F02 ACCEPTED. |

### SN 45.23 — Kinh Đạo Lộ Thứ Nhất (Paṭhamapaṭipadāsutta) (*Paṭhamapaṭipadāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.23:1.2` | *“Micchāpaṭipadañca vo, bhikkhave, desessāmi, sammāpaṭipadañca.* |  | “Này các Tỷ-kheo, Ta sẽ giảng cho các ông về tà đạo lộ và chánh đạo lộ. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.24 — Kinh Đạo Lộ Thứ Hai (Dutiyapaṭipadāsutta) (*Dutiyapaṭipadāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.24:1.3` | *Gihi vā, bhikkhave, pabbajito vā micchāpaṭipanno micchāpaṭipattādhikaraṇahetu nārādhako hoti...* |  | Này các Tỷ-kheo, người tại gia hay người xuất gia thực hành tà đạo lộ, do nguyên nhân và duyên cớ thực hành tà đạo lộ mà k... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.25 — Kinh Kẻ Phi Chân Nhân Thứ Nhất (Paṭhamaasappurisasutta) (*Paṭhamaasappurisasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.25:1.5` | *Idha, bhikkhave, ekacco micchādiṭṭhiko hoti, micchāsaṅkappo, micchāvāco, micchākammanto, mic...* |  | Ở đây, này các Tỷ-kheo, có người có tà kiến, tà tư duy, tà ngữ, tà nghiệp, tà mạng, tà tinh tấn, tà niệm, tà định: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.26 — Kinh Kẻ Phi Chân Nhân Thứ Hai (Dutiyaasappurisasutta) (*Dutiyaasappurisasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.26:1.2` | *“Asappurisañca vo, bhikkhave, desessāmi, asappurisena asappurisatarañca.* |  | “Này các Tỷ-kheo, Ta sẽ giảng cho các ông về kẻ phi chân nhân và kẻ còn phi chân nhân hơn cả kẻ phi chân nhân. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.27 — Kinh Cái Bình (Kumbhasutta) (*Kumbhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.27:1.2` | *“Seyyathāpi, bhikkhave, kumbho anādhāro suppavattiyo hoti, sādhāro duppavattiyo hoti;* |  | “Này các Tỷ-kheo, ví như cái bình không có chân đế thì dễ bị lật ngã, còn có chân đế thì khó bị lật ngã; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.28 — Kinh Định (Samādhisutta) (*Samādhisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.28:1.2` | *“Ariyaṁ vo, bhikkhave, sammāsamādhiṁ desessāmi saupanisaṁ saparikkhāraṁ.* |  | “Này các Tỷ-kheo, Ta sẽ giảng cho các ông về Thánh chánh định có sở y, có tư cụ. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn45.28:1.7` | *ayaṁ vuccati, bhikkhave, ariyo sammāsamādhi saupaniso itipi saparikkhāro itipī”ti.* | đây gọi là Thánh chánh định với sở y, với tư lường. | này các Tỷ-kheo, đây gọi là Thánh chánh định vừa ‘có sở y’, vừa ‘có tư cụ’.” | F01 MODIFIED. |

### SN 45.29 — Kinh Thọ (Vedanāsutta) (*Vedanāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.29:1.5` | *imā kho, bhikkhave, tisso vedanā.* | Này các Tỷ-kheo, đây là ba thọ này. | này các Tỷ-kheo, đây là ba cảm thọ. | F04 ACCEPTED. |
| `sn45.29:1.7` | *Katamo ariyo aṭṭhaṅgiko maggo?* |  | Thế nào là Thánh đạo Tám ngành? | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.30 — Kinh Uttiya (Uttiyasutta) (*Uttiyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.30:0.3` | *Uttiyasutta* |  | Kinh Uttiya (Uttiyasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn45.30:1.2` | *Atha kho āyasmā uttiyo yena bhagavā tenupasaṅkami …pe… ekamantaṁ nisinno kho āyasmā uttiyo b...* | Rồi Tôn giả Uittiya đi đến Thế Tôn … Ngồi một bên, Tôn giả Uttiya bạch Thế Tôn: | Rồi Tôn giả Uttiya đi đến chỗ Thế Tôn … ngồi xuống một bên, Tôn giả Uttiya bạch Thế Tôn: | F05 MODIFIED. |

### SN 45.31 — Kinh Thực Hành Thứ Nhất (Paṭhamapaṭipattisutta) (*Paṭhamapaṭipattisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.31:0.2` | *4. Paṭipattivagga* |  | 4. Phẩm Thực Hành | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn45.31:1.5` | *Seyyathidaṁ—micchādiṭṭhi …pe… micchāsamādhi.* |  | Tức là: tà kiến … tà định. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.32 — Kinh Thực Hành Thứ Hai (Dutiyapaṭipattisutta) (*Dutiyapaṭipattisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.32:1.5` | *Idha, bhikkhave, ekacco micchādiṭṭhiko hoti …pe… micchāsamādhi—* |  | Này các Tỷ-kheo, ở đây, một người có tà kiến … tà định; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.33 — Kinh Bỏ Lỡ (Viraddhasutta) (*Viraddhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.33:1.2` | *“Yesaṁ kesañci, bhikkhave, ariyo aṭṭhaṅgiko maggo viraddho, viraddho tesaṁ ariyo aṭṭhaṅgiko ...* |  | “Này các Tỷ-kheo, bất kỳ ai bỏ lỡ Thánh đạo Tám ngành, họ đã bỏ lỡ Thánh đạo Tám ngành chân chánh đưa đến sự đoạn tận khổ ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.34 — Kinh Đến Bờ Bên Kia (Pāraṅgamasutta) (*Pāraṅgamasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.34:1.2` | *“Aṭṭhime, bhikkhave, dhammā bhāvitā bahulīkatā apārā pāraṁ gamanāya saṁvattanti.* |  | “Này các Tỷ-kheo, có tám pháp này, khi được tu tập, được làm cho sung mãn, sẽ đưa đến việc đi từ bờ bên này sang bờ bên kia. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn45.34:3.1` | *“Appakā te manussesu,* |  | “Ít người giữa nhân loại, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn45.34:3.3` | *Athāyaṁ itarā pajā,* | Phần lớn quần chúng khác, | Số người còn lại ấy, | F04 MODIFIED. |

### SN 45.35 — Kinh Sa-môn Hạnh Thứ Nhất (Paṭhamasāmaññasutta) (*Paṭhamasāmaññasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.35:1.2` | *“Sāmaññañca vo, bhikkhave, desessāmi, sāmaññaphalāni ca.* |  | “Này các Tỷ-kheo, Ta sẽ thuyết giảng cho các thầy về hạnh Sa-môn và các quả của hạnh Sa-môn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.36 — Kinh Sa-môn Hạnh Thứ Hai (Dutiyasāmaññasutta) (*Dutiyasāmaññasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.36:1.9` | *Yo kho, bhikkhave, rāgakkhayo dosakkhayo mohakkhayo—* |  | Này các Tỷ-kheo, chính sự đoạn tận tham, sự đoạn tận sân, sự đoạn tận si; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.37 — Kinh Bà-la-môn Hạnh Thứ Nhất (Paṭhamabrahmaññasutta) (*Paṭhamabrahmaññasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.37:0.1` | *Saṁyutta Nikāya 45.37* |  | Tương Ưng Bộ 45.37 | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.39 — Kinh Phạm Hạnh Thứ Nhất (Paṭhamabrahmacariyasutta) (*Paṭhamabrahmacariyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.39:0.1` | *Saṁyutta Nikāya 45.39* |  | Tương Ưng Bộ 45.39 | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.40 — Kinh Phạm Hạnh Thứ Hai (Dutiyabrahmacariyasutta) (*Dutiyabrahmacariyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.40:1.12` | *Paṭipattivaggo catuttho.* |  | Phẩm Thực Hành (Paṭipattivagga) là phẩm thứ tư. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn45.40:2.6` | *vaggo tena pavuccatīti.* | (Lược toàn bộ câu kết phẩm và kệ uddāna) | Do đó mà phẩm này được gọi tên như vậy. | F09 ACCEPTED. |

### SN 45.41 — Kinh Ly Tham (Rāgavirāgasutta) (*Rāgavirāgasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.41:0.2` | *5. Aññatitthiyapeyyālavagga* |  | 5. Phẩm Lược Thuyết Ngoại Đạo | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn45.41:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên tại Xá-vệ. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn45.41:1.4` | *‘rāgavirāgatthaṁ kho, āvuso, bhagavati brahmacariyaṁ vussatī’ti.* |  | ‘Chính vì mục đích ly tham, này chư Hiền, phạm hạnh được sống dưới Thế Tôn.’ | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn45.41:1.10` | *sammādiṭṭhi …pe… sammāsamādhi.* |  | chánh kiến … chánh định. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn45.41:1.13` | *Paṭhamaṁ.* |  | Thứ nhất. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.42–47 — Sáu Kinh Đoạn Trừ Kiết Sử V.v. (Saṁyojanappahānādisuttachakka) (*Saṁyojanappahānādisuttachakka*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.42-47:1.1` | *“Sace vo, bhikkhave, aññatitthiyā paribbājakā evaṁ puccheyyuṁ:* |  | “Này các Tỷ-kheo, nếu các du sĩ ngoại đạo hỏi các thầy như vầy: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn45.42-47:1.3` | *‘saṁyojanappahānatthaṁ kho, āvuso, bhagavati brahmacariyaṁ vussatī’ti …pe…* |  | ‘Chính vì mục đích đoạn trừ các kiết sử, này chư Hiền, phạm hạnh được sống dưới Thế Tôn.’ … | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn45.42-47:1.8` | *‘ñāṇadassanatthaṁ kho, āvuso, bhagavati brahmacariyaṁ vussatī’ti …pe….* |  | ‘Chính vì mục đích tri kiến, này chư Hiền, phạm hạnh được sống dưới Thế Tôn.’ …” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.48 — Kinh Không Chấp Thủ Bát-niết-bàn (Anupādāparinibbānasutta) (*Anupādāparinibbānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.48:1.4` | *‘anupādāparinibbānatthaṁ kho, āvuso, bhagavati brahmacariyaṁ vussatī’ti.* |  | ‘Chính vì mục đích Bát-niết-bàn không chấp thủ, này chư Hiền, phạm hạnh được sống dưới Thế Tôn.’ | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn45.48:1.14` | *Aññatitthiyapeyyālaṁ.* |  | Phần Lược Thuyết Ngoại Đạo (Aññatitthiyapeyyāla). | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.49 — Kinh Thiện Hữu (Kalyāṇamittasutta) (*Kalyāṇamittasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.49:0.2` | *6. Sūriyapeyyālavagga* |  | 6. Phẩm Lược Thuyết Mặt Trời | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn45.49:1.3` | *evameva kho, bhikkhave, bhikkhuno ariyassa aṭṭhaṅgikassa maggassa uppādāya etaṁ pubbaṅgamaṁ ...* |  | cũng vậy, này các Tỷ-kheo, đối với vị Tỷ-kheo, đây là điều đi trước, đây là điềm báo trước cho sự sinh khởi của Thánh đạo ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.50–54 — Năm Kinh Thành Tựu Giới V.v. (Sīlasampadādisuttapañcaka) (*Sīlasampadādisuttapañcaka*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.50-54:1.1` | *“Sūriyassa, bhikkhave, udayato etaṁ pubbaṅgamaṁ etaṁ pubbanimittaṁ, yadidaṁ—aruṇuggaṁ;* |  | “Này các Tỷ-kheo, đối với mặt trời đang mọc, đây là điều đi trước, đây là điềm báo trước, tức là rạng đông; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn45.50-54:1.5` | *yadidaṁ—attasampadā …pe…* |  | tức là thành tựu tự thân … | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.55 — Kinh Thành Tựu Như Lý Tác Ý (Yonisomanasikārasampadāsutta) (*Yonisomanasikārasampadāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.55:1.1` | *“Sūriyassa, bhikkhave, udayato etaṁ pubbaṅgamaṁ etaṁ pubbanimittaṁ, yadidaṁ—aruṇuggaṁ;* |  | “Này các Tỷ-kheo, đối với mặt trời đang mọc, đây là điều đi trước, đây là điềm báo trước, tức là rạng đông; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.56 — Kinh Thiện Hữu Thứ Hai (Dutiyakalyāṇamittasutta) (*Dutiyakalyāṇamittasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.56:1.5` | *Idha, bhikkhave, bhikkhu sammādiṭṭhiṁ bhāveti rāgavinayapariyosānaṁ dosavinayapariyosānaṁ mo...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo tu tập chánh kiến có cứu cánh là nhiếp phục tham, có cứu cánh là nhiếp phục sân, có cứu... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.57–61 — Năm Kinh Thành Tựu Giới V.v. Thứ Hai (Dutiyasīlasampadādisuttapañcaka) (*Dutiyasīlasampadādisuttapañcaka*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.57-61:1.1` | *“Sūriyassa, bhikkhave, udayato etaṁ pubbaṅgamaṁ etaṁ pubbanimittaṁ, yadidaṁ—aruṇuggaṁ;* |  | “Này các Tỷ-kheo, đối với mặt trời đang mọc, đây là điều đi trước, đây là điềm báo trước, tức là rạng đông; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.62 — Kinh Thành Tựu Như Lý Tác Ý Thứ Hai (Dutiyayonisomanasikārasampadāsutta) (*Dutiyayonisomanasikārasampadāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.62:1.7` | *Sūriyapeyyālaṁ.* |  | Phần Lược Thuyết Mặt Trời (Sūriyapeyyāla). | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.63 — Kinh Thiện Hữu (Kalyāṇamittasutta) (*Kalyāṇamittasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.63:0.1` | *Saṁyutta Nikāya 45.63* |  | Tương Ưng Bộ 45.63 | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn45.63:1.2` | *“Ekadhammo, bhikkhave, bahūpakāro ariyassa aṭṭhaṅgikassa maggassa uppādāya.* |  | “Này các Tỷ-kheo, có một pháp giúp ích nhiều cho sự sinh khởi của Thánh đạo Tám ngành. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.64–68 — Năm Kinh Thành Tựu Giới V.v. (Sīlasampadādisuttapañcaka) (*Sīlasampadādisuttapañcaka*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.64-68:1.7` | *yadidaṁ—appamādasampadā …pe….* |  | chính là sự thành tựu không phóng dật ….” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.69 — Kinh Thành Tựu Như Lý Tác Ý (Yonisomanasikārasampadāsutta) (*Yonisomanasikārasampadāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.69:1.1` | *“Yadidaṁ—yonisomanasikārasampadā.* |  | “Chính là sự thành tựu như lý tác ý. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.70 — Kinh Thiện Hữu Thứ Hai (Dutiyakalyāṇamittasutta) (*Dutiyakalyāṇamittasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.70:1.7` | *Idha, bhikkhave, bhikkhu sammādiṭṭhiṁ bhāveti rāgavinayapariyosānaṁ dosavinayapariyosānaṁ mo...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo tu tập chánh kiến có cứu cánh là nhiếp phục tham, có cứu cánh là nhiếp phục sân, có cứu... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.71–75 — Năm Kinh Thành Tựu Giới V.v. Thứ Hai (Dutiyasīlasampadādisuttapañcaka) (*Dutiyasīlasampadādisuttapañcaka*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.71-75:1.8` | *yadidaṁ—appamādasampadā …pe….* |  | chính là sự thành tựu không phóng dật ….” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.76 — Kinh Thành Tựu Như Lý Tác Ý Thứ Hai (Dutiyayonisomanasikārasampadāsutta) (*Dutiyayonisomanasikārasampadāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.76:1.4` | *Idha, bhikkhave, bhikkhu sammādiṭṭhiṁ bhāveti …pe… sammāsamādhiṁ bhāveti rāgavinayapariyosān...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo tu tập chánh kiến … tu tập chánh định có cứu cánh là nhiếp phục tham, có cứu cánh là nh... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.77 — Kinh Thiện Hữu (Kalyāṇamittasutta) (*Kalyāṇamittasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.77:1.2` | *“Nāhaṁ, bhikkhave, aññaṁ ekadhammampi samanupassāmi, yena anuppanno vā ariyo aṭṭhaṅgiko magg...* |  | “Này các Tỷ-kheo, Ta không thấy một pháp nào khác mà nhờ đó Thánh đạo Tám ngành chưa sinh khởi được sinh khởi, hoặc Thánh ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.78–82 — Năm Kinh Thành Tựu Giới V.v. (Sīlasampadādisuttapañcaka) (*Sīlasampadādisuttapañcaka*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.78-82:1.5` | *yathayidaṁ, bhikkhave, appamādasampadā …pe….* |  | như điều này, này các Tỷ-kheo: sự thành tựu không phóng dật ….” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.83 — Kinh Thành Tựu Như Lý Tác Ý (Yonisomanasikārasampadāsutta) (*Yonisomanasikārasampadāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.83:1.1` | *“Yathayidaṁ, bhikkhave, yonisomanasikārasampadā.* |  | “Như điều này, này các Tỷ-kheo: sự thành tựu như lý tác ý. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.84 — Kinh Thiện Hữu Thứ Hai (Dutiyakalyāṇamittasutta) (*Dutiyakalyāṇamittasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.84:1.1` | *“Nāhaṁ, bhikkhave, aññaṁ ekadhammampi samanupassāmi, yena anuppanno vā ariyo aṭṭhaṅgiko magg...* |  | “Này các Tỷ-kheo, Ta không thấy một pháp nào khác mà nhờ đó Thánh đạo Tám ngành chưa sinh khởi được sinh khởi, hoặc Thánh ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.85–89 — Năm Kinh Thành Tựu Giới V.v. Thứ Hai (Dutiyasīlasampadādisuttapañcaka) (*Dutiyasīlasampadādisuttapañcaka*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.85-89:1.5` | *yathayidaṁ, bhikkhave, appamādasampadā …pe….* |  | như điều này, này các Tỷ-kheo: sự thành tựu không phóng dật ….” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.90 — Kinh Thành Tựu Như Lý Tác Ý Thứ Hai (Dutiyayonisomanasikārasampadāsutta) (*Dutiyayonisomanasikārasampadāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.90:1.7` | *Dutiyaekadhammapeyyālaṁ.* |  | Lược Thuyết Nhất Pháp Thứ Hai. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.91 — Kinh Hướng Về Phương Đông Thứ Nhất (Paṭhamapācīnaninnasutta) (*Paṭhamapācīnaninnasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.91:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên tại Xá-vệ. | HTMC chỉ ghi dấu lửng; T1 khôi phục Sāvatthinidānaṁ. thành Nhân duyên tại Xá-vệ. |

### SN 45.92–95 — Bốn Kinh Hướng Về Phương Đông Từ Thứ Hai (Dutiyādipācīnaninnasuttacatukka) (*Dutiyādipācīnaninnasuttacatukka*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.92-95:1.7` | *seyyathāpi, bhikkhave, mahī nadī pācīnaninnā pācīnapoṇā pācīnapabbhārā; evameva kho, bhikkha...* | (Gộp tóm tắt với nhiều lỗi dấu phụ tên sông, không có dấu ngoặc kép trích dẫn) | ví như, này các Tỷ-kheo, sông Mahī thiên về phương Đông, hướng về phương Đông, xuôi về phương Đông; cũng vậy, này các Tỷ-k... | F08 REJECTED (ghi nhận xác nhận chủ đích biên tập của T1). |

### SN 45.98–102 — Năm Kinh Hướng Về Biển Từ Thứ Hai (Dutiyādisamuddaninnasuttapañcaka) (*Dutiyādisamuddaninnasuttapañcaka*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.98-102:2.4` | *Vaggo tena pavuccatīti;* | (Lược toàn bộ kệ tóm tắt Tassuddānaṁ) | Vì thế mới gọi là một phẩm. | F05 ACCEPTED (sát nghĩa 'Vaggo tena pavuccatīti;', bỏ 'như vậy' mơ hồ). |
| `sn45.98-102:2.5` | *Gaṅgāpeyyālī pācīnaninnavācanamaggī,* | (Lược toàn bộ dòng chú tuyến tụng đọc Chaṭṭha Saṅgāyana) | Lược thuyết sông Hằng, lối tụng đọc thiên về phương Đông, | F06 ACCEPTED (khôi phục quan hệ đồng cách hai danh từ -ī); F10 REJECTED (lưu ý nhãn [KỆ] khi dàn trang). |
| `sn45.98-102:2.6` | *Vivekanissitaṁ dvādasakī paṭhamakī.* | (Lược toàn bộ dòng chú nhóm kinh Chaṭṭha Saṅgāyana) | Nhóm thứ nhất gồm mười hai kinh về y cứ viễn ly. | F07 ACCEPTED (rõ cấu trúc dvādasakī paṭhamakī, bảo toàn khóa số 'mười hai'). |

### SN 45.110–114 — Các Kinh Hướng Về Biển Từ Thứ Hai (Dutiyādisamuddaninnasutta) (*Dutiyādisamuddaninnasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.114:1.8` | *(Rāgavinayadvādasakī dutiyakī samuddaninnanti.)* | (Lược bỏ ghi chú phân loại tụng đọc Chaṭṭha Saṅgāyana) | (Nhóm thứ hai gồm mười hai kinh về nhiếp phục tham; phần kết thiên về biển.) | R1-10 ACCEPTED (chuẩn hóa ‘ninna’ = ‘thiên về’ và làm rõ phạm vi 6 kinh sau). |

### SN 45.139 — Kinh Như Lai (Tathāgatasutta) (*Tathāgatasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.139:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên tại Xá-vệ. | HTMC ghi 'Nhân duyên ở *Sāvatthi* …' còn sót ký hiệu in nghiêng Markdown; T1 chuẩn hóa theo quy ước khóa cứng Sāvatthinidānaṁ. -> 'Nhân duyên tại Xá-vệ.'. |
| `sn45.139:1.7` | *Idha, bhikkhave, bhikkhu sammādiṭṭhiṁ bhāveti vivekanissitaṁ virāganissitaṁ nirodhanissitaṁ ...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo tu tập chánh kiến nương tựa viễn ly, nương tựa ly tham, nương tựa đoạn diệt, hướng đến ... | Áp dụng nguyên văn mẫu neo TM cho sn45.139:1.7 ('Ở đây, này các Tỷ-kheo, vị Tỷ-kheo tu tập chánh kiến nương tựa viễn ly, nương tựa ly tham, nương tựa đoạn diệt, hướng đến xả ly … tu tập chánh định nương tựa viễn ly, nương tựa ly tham, nương tựa đoạn diệt, hướng đến xả ly.') và đồng bộ cách diễn đạt này ở sn45.140:1.6 và sn45.146-148:3.6. HTMC dùng 'chánh tri kiến, liên hệ đến … hướng đến từ bỏ'. |

### SN 45.140 — Kinh Dấu Chân (Padasutta) (*Padasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.140:1.2` | *hatthipadaṁ tesaṁ aggamakkhāyati, yadidaṁ—mahantattena;* | … vì chân con voi được gọi là tối thượng trong tất cả loại chân, tức là về phần to lớn. | dấu chân voi được gọi là tối thượng trong các dấu chân ấy, tức là—xét về sự to lớn; | F09 ACCEPTED. |

### SN 45.141–145 — Các Kinh Chóp Mái V.v. (Kūṭādisutta) (*Kūṭādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.141:0.3` | *Kūṭādisutta* | 45.141–145. Chóp Mái (I-IV) (và các kinh tiếp) | Các Kinh Chóp Mái V.v. (Kūṭādisutta) | F01 MODIFIED; F03 REJECTED. |
| `sn45.141:1.3` | *(yathā heṭṭhimasuttantaṁ, evaṁ vitthāretabbaṁ.)* |  | (Cần triển khai đầy đủ như bài kinh trên.) | Giữ nguyên chỉ dẫn biên tập trong ngoặc đơn của MS Pāli '(yathā heṭṭhimasuttantaṁ, evaṁ vitthāretabbaṁ.)' thành '(Cần triển khai đầy đủ như bài kinh trên.)' và bổ sung các dòng kết 141:1.4..145:5.3 ('Kinh thứ ba.' đến 'Kinh thứ bảy.'). |
| `sn45.142:2.1` | *“Seyyathāpi, bhikkhave, ye keci mūlagandhā, kāḷānusāriyaṁ tesaṁ aggamakkhāyati;* |  | “Ví như, này các Tỷ-kheo, phàm có những loại hương rễ cây nào, hương kāḷānusāriya được gọi là tối thượng trong các loại ấy; | HTMC ghi 'chiên-đàn đen (kàlànu-sàriyam)' còn lỗi dấu huyền OCR; bản EN Sujato dịch 'spikenard'. T1 giữ nguyên danh xưng thực vật học theo MS Pāli là 'hương kāḷānusāriya' (nhất quán với hướng tiếp cận của sn22.102:6.1), không suy đoán đồng nhất hóa loài cây. |
| `sn45.144:4.1` | *“Seyyathāpi, bhikkhave, ye keci pupphagandhā, vassikaṁ tesaṁ aggamakkhāyati;* |  | “Ví như, này các Tỷ-kheo, phàm có những loại hương hoa nào, hoa nhài (vassika) được gọi là tối thượng trong các loại ấy; | HTMC ghi 'Hạ Sinh Hoa (Bông huệ: vassikam)' vừa phạm phương ngữ dạng cũ của 'sinh' vừa nhầm thực vật học (hoa huệ khác vassikā = hoa nhài). T1 hiệu đính chuẩn thành 'hoa nhài (vassika)', nhất quán với sn22.102:8.1. |

### SN 45.146–148 — Các Kinh Mặt Trăng V.v. (Candimādisutta) (*Candimādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.146-148:2.1` | *“Seyyathāpi, bhikkhave, saradasamaye viddhe vigatavalāhake deve ādicco nabhaṁ abbhussakkamān...* | … khi hư không mở rộng không có mây mù, mặt trời vươn thẳng lên hư không, quét sạch mọi tối tăm trên trời, chói sáng, bừng sáng. | “Ví như, này các Tỷ-kheo, vào mùa thu, khi bầu trời quang đãng không còn mây, mặt trời vươn lên bầu trời, xua tan tất cả b... | F11 MODIFIED. |
| `sn45.146-148:3.1` | *“Seyyathāpi, bhikkhave, yāni kānici tantāvutānaṁ vatthānaṁ, kāsikavatthaṁ tesaṁ aggamakkhāyati;* |  | “Ví như, này các Tỷ-kheo, phàm có những loại vải dệt nào, vải xứ Kāsi được gọi là tối thượng trong các loại ấy; | MS Pāli ghi kāsikavatthaṁ (vải xứ Kāsi); HTMC diễn thay bằng tên kinh đô 'vải dệt ở Ba-la-nại'. T1 trung thành với nguyên bản MS: 'vải xứ Kāsi'. |

### SN 45.149 — Kinh Sức Lực (Balasutta) (*Balasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.149:0.2` | *12. Balakaraṇīyavagga* |  | 12. Phẩm Việc Cần Sức Lực | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 45.158 — Kinh Chiếc Thuyền (Nāvāsutta) (*Nāvāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.158:1.1` | *“Seyyathāpi, bhikkhave, sāmuddikāya nāvāya vettabandhanabandhāya cha māsāni udake pariyādāya...* | đầy đủ cột buồm / mùa khô / mắc cạn / gặp đám mây mùa mưa | “Ví như, này các Tỷ-kheo, một chiếc thuyền đi biển buộc bằng dây mây, sau sáu tháng bị nước làm hao mòn, đến mùa đông được... | F11 REJECTED. |

### SN 45.159 — Kinh Các Vị Khách (Āgantukasutta) (*Āgantukasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.159:1.1` | *“Seyyathāpi, bhikkhave, āgantukāgāraṁ. Tattha puratthimāyapi disāya āgantvā vāsaṁ kappenti, ...* | Sát-đế-lỵ, Bà-la-môn, Phệ-xá, Thủ-đà | “Ví như, này các Tỷ-kheo, có một nhà khách. Tại đó, từ phương Đông cũng có người đến ở, từ phương Tây cũng có người đến ở,... | F16 MODIFIED. |

### SN 45.161 — Kinh Tầm Cầu (Esanāsutta) (*Esanāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.161:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên tại Xá-vệ. | HTMC ghi 'Tất cả đều nhân duyên ở *Sāvatthi*.' còn sót dấu sao in nghiêng Markdown và thêm 'Tất cả đều' không có trong MS Pāli ('Sāvatthinidānaṁ.'). T1 chuẩn hóa theo quy ước khóa cứng: 'Nhân duyên tại Xá-vệ.'. |

### SN 45.170 — Kinh Khát Ái (Taṇhāsutta) (*Taṇhāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.170:2.15` | *dve taṇhā tasināya cāti.* | (Lược toàn bộ kệ tóm tắt uddāna) | hai kinh Khát Ái và Cơn Khát. | R1-004 MODIFIED. |

### SN 45.171 — Kinh Bộc Lưu (Oghasutta) (*Oghasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.171:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên tại Xá-vệ. | HTMC ghi 'Tất cả đều nhân duyên ở *Sāvatthi* …' còn ký hiệu in nghiêng Markdown; T1 chuẩn hóa theo quy ước khóa cứng Sāvatthinidānaṁ. -> 'Nhân duyên tại Xá-vệ.'. |
| `sn45.171:1.7` | *(Yathā esanā, evaṁ vitthāretabbaṁ.)* | (Như đoạn về Tầm cầu … ) | (Cần triển khai đầy đủ như phần về Tầm Cầu.) | R1-12 ACCEPTED. |

### SN 45.180 — Kinh Thượng Phần Kiết Sử (Uddhambhāgiyasutta) (*Uddhambhāgiyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn45.180:2.8` | *amatogadhaṁ amataparāyanaṁ amatapariyosānaṁ …* | thể nhập vào bất tử, hướng đến bất tử, với cứu cánh là bất tử … | lấy bất tử làm chốn thể nhập, lấy bất tử làm đích hướng đến, lấy bất tử làm cứu cánh … | R1-06 ACCEPTED. |

### SN 46.1 — Kinh Tuyết Sơn (Himavantasutta) (*Himavantasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.1:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên tại Xá-vệ. | HTMC thêm câu dẫn Thế Tôn nói như sau: không có trong nguyên bản MS Pāli. T1 giữ nguyên Sāvatthinidānaṁ. thành Nhân duyên tại Xá-vệ. và tách đoạn 1–1 theo Bilara. |

### SN 46.2 — Kinh Thân (Kāyasutta) (*Kāyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.2:5.2` | *Atthi, bhikkhave, cetaso avūpasamo.* | có tâm không tịnh chỉ. | Này các Tỷ-kheo, có sự không tịnh chỉ của tâm. | R1-04 ACCEPTED. |
| `sn46.2:10.2` | *Atthi, bhikkhave, kusalākusalā dhammā, sāvajjānavajjā dhammā, hīnapaṇītā dhammā, kaṇhasukkas...* | các pháp đen và trắng. | Này các Tỷ-kheo, có các pháp thiện và bất thiện, các pháp đáng khiển trách và không đáng khiển trách, các pháp hạ liệt và ... | R1-05 ACCEPTED. |

### SN 46.3 — Kinh Giới (Sīlasutta) (*Sīlasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.3:1.1` | *“Ye te, bhikkhave, bhikkhū sīlasampannā samādhisampannā ñāṇasampannā vimuttisampannā vimutti...* |  | “Này các Tỷ-kheo, đối với những vị Tỷ-kheo thành tựu giới, thành tựu định, thành tựu trí, thành tựu giải thoát, thành tựu ... | MS Pāli ghi ñāṇasampannā (thành tựu trí), trong khi HTMC theo dị bản ghi cụ túc tuệ. T1 trung thành nguyên bản MS Pāli. |
| `sn46.3:1.2` | *savanampāhaṁ, bhikkhave, tesaṁ bhikkhūnaṁ bahukāraṁ vadāmi;* | nghe đến các Tỷ-kheo ấy | ngay cả việc nghe về các Tỷ-kheo ấy, này các Tỷ-kheo, Ta nói cũng có rất nhiều lợi ích; | R1-06 ACCEPTED. |

### SN 46.4 — Kinh Tấm Vải (Vatthasutta) (*Vatthasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.4:0.3` | *Vatthasutta* |  | Kinh Tấm Vải (Vatthasutta) | HTMC nhầm Vatthasutta (vải/y phục) thành Chuyển (Vatta). T1 hiệu đính theo đúng MS Pāli: Kinh Tấm Vải (Vatthasutta). |
| `sn46.4:1.1` | *Ekaṁ samayaṁ āyasmā sāriputto sāvatthiyaṁ viharati jetavane anāthapiṇḍikassa ārāme.* |  | Một thời, Tôn giả Xá-lợi-phất trú tại Xá-vệ, ở Kỳ Viên, trong khu vườn của ông Anāthapiṇḍika. | Chuẩn hóa theo Hiến pháp v1.1.0-LOCKED và quy ước lô: Tôn giả Xá-lợi-phất, Xá-vệ, Kỳ Viên, ông Anāthapiṇḍika (ghi đè Cấp Cô Độc ở TM và Thắng Lâm ở HTMC). |

### SN 46.6 — Kinh Du Sĩ Kuṇḍaliya (Kuṇḍaliyasutta) (*Kuṇḍaliyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.6:9.1` | *Evaṁ vutte, kuṇḍaliyo paribbājako bhagavantaṁ etadavoca:* | Khi được nói vậy, du sĩ Kundaliya bạch Thế Tôn: | Khi nghe nói vậy, du sĩ Kuṇḍaliya thưa với Thế Tôn: | R1-13 MODIFIED. |

### SN 46.8 — Kinh Upavāna (Upavānasutta) (*Upavānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.8:1.1` | *Ekaṁ samayaṁ āyasmā ca upavāno āyasmā ca sāriputto kosambiyaṁ viharanti ghositārāme.* | Một thời Tôn giả Upavāna và Tôn giả Sāriputta sống ở Kosambi, tại vườn Ghosita. | Một thời, Tôn giả Upavāna và Tôn giả Xá-lợi-phất trú tại Kosambī, ở tinh xá Ghosita. | R1-09 ACCEPTED. |

### SN 46.11 — Kinh Chúng Sinh (Pāṇasutta) (*Pāṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.11:0.3` | *Pāṇasutta* |  | Kinh Chúng Sinh (Pāṇasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.12 — Kinh Ví Dụ Mặt Trời Thứ Nhất (Paṭhamasūriyūpamasutta) (*Paṭhamasūriyūpamasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.12:1.2` | *evameva kho, bhikkhave, bhikkhuno sattannaṁ bojjhaṅgānaṁ uppādāya etaṁ pubbaṅgamaṁ etaṁ nimi...* |  | cũng vậy, này các Tỷ-kheo, đối với vị Tỷ-kheo, đây là điều đi trước, đây là điềm báo cho sự sinh khởi của bảy giác chi, tứ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.13 — Kinh Ví Dụ Mặt Trời Thứ Hai (Dutiyasūriyūpamasutta) (*Dutiyasūriyūpamasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.13:1.2` | *evameva kho, bhikkhave, bhikkhuno sattannaṁ bojjhaṅgānaṁ uppādāya etaṁ pubbaṅgamaṁ etaṁ pubb...* |  | cũng vậy, này các Tỷ-kheo, đối với vị Tỷ-kheo, đây là điều đi trước, đây là điềm báo trước cho sự sinh khởi của bảy giác c... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.14 — Kinh Bị Bệnh Thứ Nhất (Paṭhamagilānasutta) (*Paṭhamagilānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.14:1.2` | *Tena kho pana samayena āyasmā mahākassapo pippaliguhāyaṁ viharati ābādhiko dukkhito bāḷhagil...* |  | Lúc bấy giờ, Tôn giả Mahākassapa đang trú tại hang Pippali, bị bệnh, đau đớn, lâm bệnh nặng. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.15 — Kinh Bị Bệnh Thứ Hai (Dutiyagilānasutta) (*Dutiyagilānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.15:0.1` | *Saṁyutta Nikāya 46.15* |  | Tương Ưng Bộ 46.15 | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.16 — Kinh Bị Bệnh Thứ Ba (Tatiyagilānasutta) (*Tatiyagilānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.16:1.3` | *Atha kho āyasmā mahācundo yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavantaṁ abhivādetvā ...* | ngồi xuống một bên. Thế Tôn nói với Tôn giả Mahà Cunda đang ngồi xuống một bên: | Rồi Tôn giả Mahācunda đi đến chỗ Thế Tôn; sau khi đến, đảnh lễ Thế Tôn rồi ngồi xuống một bên. Khi Tôn giả Mahācunda đã ng... | R1-02 ACCEPTED. |
| `sn46.16:1.4` | *“paṭibhantu taṁ, cunda, bojjhaṅgā”ti.* | Này Cunda, hãy nói lên các giác chi. | “Này Cunda, ông hãy thuyết lên các giác chi.” | R1-03 ACCEPTED. |

### SN 46.17 — Kinh Đến Bờ Bên Kia (Pāraṅgamasutta) (*Pāraṅgamasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.17:2.1` | *Appakā te manussesu,* |  | Ít người giữa nhân loại, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.18 — Kinh Bỏ Lỡ (Viraddhasutta) (*Viraddhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.18:1.1` | *“Yesaṁ kesañci, bhikkhave, satta bojjhaṅgā viraddhā, viraddho tesaṁ ariyo maggo sammā dukkha...* |  | “Này các Tỷ-kheo, bất kỳ ai bỏ lỡ bảy giác chi, họ đã bỏ lỡ con đường Thánh đưa đến sự đoạn tận khổ đau một cách chân chánh. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.19 — Kinh Bậc Thánh (Ariyasutta) (*Ariyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.19:0.3` | *Ariyasutta* | 46.19. Thánh | Kinh Bậc Thánh (Ariyasutta) | R1-01 REJECTED (khóa đồng bộ mục lục). |
| `sn46.19:1.1` | *“Sattime, bhikkhave, bojjhaṅgā bhāvitā bahulīkatā ariyā niyyānikā nīyanti takkarassa sammā d...* |  | “Này các Tỷ-kheo, bảy giác chi này, khi được tu tập, được làm cho sung mãn, thuộc bậc Thánh, có tính dẫn xuất, dẫn dắt ngư... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.20 — Kinh Yểm Ly (Nibbidāsutta) (*Nibbidāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.20:1.1` | *“Sattime, bhikkhave, bojjhaṅgā bhāvitā bahulīkatā ekantanibbidāya virāgāya nirodhāya upasamā...* |  | “Này các Tỷ-kheo, bảy giác chi này, khi được tu tập, được làm cho sung mãn, đưa đến nhất hướng nhàm chán, ly tham, đoạn di... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.21 — Kinh Đưa Đến Giác Ngộ (Bodhāyasutta) (*Bodhāyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.21:2.1` | *“‘Bojjhaṅgā, bojjhaṅgā’ti, bhante, vuccanti.* |  | “Bạch Thế Tôn, người ta nói ‘giác chi, giác chi’. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.23 — Kinh Các Pháp Làm Chỗ Dựa (Ṭhāniyasutta) (*Ṭhāniyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.23:1.1` | *“Kāmarāgaṭṭhāniyānaṁ, bhikkhave, dhammānaṁ manasikārabahulīkārā anuppanno ceva kāmacchando u...* |  | “Này các Tỷ-kheo, do thường xuyên tác ý đối với các pháp làm chỗ dựa cho tham nhiễm dục lạc, nên dục tham chưa sinh được s... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.24 — Kinh Phi Như Lý Tác Ý (Ayonisomanasikārasutta) (*Ayonisomanasikārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.24:2.1` | *Yoniso ca kho, bhikkhave, manasikaroto anuppanno ceva kāmacchando nuppajjati, uppanno ca kām...* |  | Còn này các Tỷ-kheo, đối với người như lý tác ý, dục tham chưa sinh thì không sinh khởi, và dục tham đã sinh thì được đoạn... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.25 — Kinh Bất Thối Giảm (Aparihāniyasutta) (*Aparihāniyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.25:1.1` | *“Satta vo, bhikkhave, aparihāniye dhamme desessāmi;* |  | “Này các Tỷ-kheo, Ta sẽ thuyết giảng cho các ông về bảy pháp bất thối giảm; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.26 — Kinh Ái Tận (Taṇhakkhayasutta) (*Taṇhakkhayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.26:2.2` | *Tassa satisambojjhaṅgaṁ bhāvayato vivekanissitaṁ virāganissitaṁ nirodhanissitaṁ vossaggapari...* |  | Khi vị ấy tu tập niệm giác chi y cứ viễn ly, y cứ ly tham, y cứ đoạn diệt, hướng đến buông xả, rộng lớn, quảng đại, vô lượ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.28 — Kinh Phần Đưa Đến Thể Nhập (Nibbedhabhāgiyasutta) (*Nibbedhabhāgiyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.28:2.2` | *So satisambojjhaṅgaṁ bhāvitena cittena anibbiddhapubbaṁ appadālitapubbaṁ lobhakkhandhaṁ nibb...* |  | Với tâm đã tu tập niệm giác chi, vị ấy đâm thủng và phá vỡ khối tham từ trước chưa từng bị đâm thủng, chưa từng bị phá vỡ; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.29 — Kinh Một Pháp (Ekadhammasutta) (*Ekadhammasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.29:3.4` | *jivhā saṁyojanīyā dhammā.* |  | lưỡi là pháp liên hệ đến kiết sử. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.30 — Kinh Udāyi (Udāyisutta) (*Udāyisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.30:1.1` | *Ekaṁ samayaṁ bhagavā sumbhesu viharati setakaṁ nāma sumbhānaṁ nigamo.* |  | Một thời, Thế Tôn trú giữa người Sumbhā, tại một thị trấn của người Sumbhā tên là Setaka. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.30:2.2` | *Yāva bahukatañca me, bhante, bhagavati pemañca gāravo ca hirī ca ottappañca.* |  | Thật lợi ích lớn lao thay cho con, bạch Thế Tôn, là lòng mến mộ, sự tôn kính, lòng tàm và quý đối với Thế Tôn! | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.30:2.4` | *So khvāhaṁ bhagavati pemañca gāravañca hiriñca ottappañca sampassamāno agārasmā anagāriyaṁ p...* | (câu dẫn không khớp nguyên bản có 'bhante' thừa ở T1) | Chính con, khi nhận thấy lòng mến mộ, sự tôn kính, lòng tàm và quý đối với Thế Tôn, đã xuất gia, từ bỏ gia đình, sống khôn... | R1-02 ACCEPTED. |
| `sn46.30:2.6` | *‘iti rūpaṁ, iti rūpassa samudayo, iti rūpassa atthaṅgamo;* |  | ‘Đây là sắc, đây là sự tập khởi của sắc, đây là sự diệt mất của sắc; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.30:3.1` | *So khvāhaṁ, bhante, suññāgāragato imesaṁ pañcupādānakkhandhānaṁ ukkujjāvakujjaṁ samparivatte...* |  | Rồi, bạch Thế Tôn, khi đi đến chỗ nhà trống, trong khi lật đi lật lại, quán xét thấu đáo năm thủ uẩn này, con đã như thật ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.31 — Kinh Thiện Thứ Nhất (Paṭhamakusalasutta) (*Paṭhamakusalasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.31:1.1` | *“Ye keci, bhikkhave, dhammā kusalā kusalabhāgiyā kusalapakkhikā, sabbe te appamādamūlakā app...* |  | “Này các Tỷ-kheo, phàm có những pháp nào là thiện, dự phần vào thiện, đứng về phía thiện, tất cả các pháp ấy đều lấy không... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.31:1.2` | *Appamattassetaṁ, bhikkhave, bhikkhuno pāṭikaṅkhaṁ—satta bojjhaṅge bhāvessati, satta bojjhaṅg...* |  | Này các Tỷ-kheo, đối với vị Tỷ-kheo không phóng dật, có thể kỳ vọng điều này: vị ấy sẽ tu tập bảy giác chi, sẽ làm cho sun... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.32 — Kinh Thiện Thứ Hai (Dutiyakusalasutta) (*Dutiyakusalasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.32:1.1` | *“Ye keci, bhikkhave, dhammā kusalā kusalabhāgiyā kusalapakkhikā, sabbe te yonisomanasikāramū...* |  | “Này các Tỷ-kheo, phàm có những pháp nào là thiện, dự phần vào thiện, đứng về phía thiện, tất cả các pháp ấy đều lấy như l... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.33 — Kinh Tùy Phiền Não (Upakkilesasutta) (*Upakkilesasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.33:1.1` | *“Pañcime, bhikkhave, jātarūpassa upakkilesā, yehi upakkilesehi upakkiliṭṭhaṁ jātarūpaṁ na ce...* |  | “Này các Tỷ-kheo, có năm tùy phiền não này của vàng ròng, do bị những tùy phiền não ấy làm ô nhiễm, vàng ròng không mềm dẻ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.33:1.2` | *Katame pañca?* |  | Thế nào là năm? | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.33:2.3` | *Kāmacchando, bhikkhave, cittassa upakkileso, yena upakkilesena upakkiliṭṭhaṁ cittaṁ na ceva ...* |  | Dục tham, này các Tỷ-kheo, là tùy phiền não của tâm; do bị tùy phiền não ấy làm ô nhiễm, tâm không mềm dẻo, không kham nhậ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.33:2.4` | *ime kho, bhikkhave, pañca cittassa upakkilesā, yehi upakkilesehi upakkiliṭṭhaṁ cittaṁ na cev...* |  | Này các Tỷ-kheo, chính năm tùy phiền não này của tâm, do bị những tùy phiền não ấy làm ô nhiễm, tâm không mềm dẻo, không k... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.34 — Kinh Không Tùy Phiền Não (Anupakkilesasutta) (*Anupakkilesasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.34:1.1` | *“Sattime, bhikkhave, bojjhaṅgā anāvaraṇā anīvaraṇā cetaso anupakkilesā bhāvitā bahulīkatā vi...* |  | “Này các Tỷ-kheo, có bảy giác chi này không phải là chướng ngại, không phải là triền cái, không phải là tùy phiền não của ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.35 — Kinh Phi Như Lý Tác Ý (Ayonisomanasikārasutta) (*Ayonisomanasikārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.35:1.1` | *“Ayoniso, bhikkhave, manasikaroto anuppanno ceva kāmacchando uppajjati, uppanno ca kāmacchan...* |  | “Này các Tỷ-kheo, đối với người phi như lý tác ý, dục tham chưa sinh khởi thì sinh khởi, và dục tham đã sinh khởi thì đưa ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.36 — Kinh Tăng Trưởng (Buddhisutta) (*Buddhisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.36:1.1` | *“Sattime, bhikkhave, bojjhaṅgā bhāvitā bahulīkatā buddhiyā aparihānāya saṁvattanti.* |  | “Này các Tỷ-kheo, bảy giác chi này, khi được tu tập, được làm cho sung mãn, đưa đến tăng trưởng, không suy giảm. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.37 — Kinh Chướng Ngại Triền Cái (Āvaraṇanīvaraṇasutta) (*Āvaraṇanīvaraṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.37:2.4` | *Ime kho, bhikkhave, satta bojjhaṅgā anāvaraṇā anīvaraṇā cetaso anupakkilesā bhāvitā bahulīka...* |  | Này các Tỷ-kheo, chính bảy giác chi này không phải là chướng ngại, không phải là triền cái, không phải là tùy phiền não củ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.38 — Kinh Không Triền Cái (Anīvaraṇasutta) (*Anīvaraṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.38:1.1` | *Yasmiṁ, bhikkhave, samaye ariyasāvako aṭṭhiṁ katvā manasi katvā sabbaṁ cetaso samannāharitvā...* |  | “Này các Tỷ-kheo, vào thời nào vị Thánh đệ tử coi trọng, tác ý, tập trung toàn bộ tâm ý, lắng tai nghe Pháp, vào thời ấy n... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.39 — Kinh Cây (Rukkhasutta) (*Rukkhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.39:1.3` | *Assattho, nigrodho, pilakkho, udumbaro, kacchako, kapitthano—* |  | Cây Bồ-đề, cây đa, cây pilakkha, cây sung, cây kacchaka, cây kapitthana— | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.40 — Kinh Triền Cái (Nīvaraṇasutta) (*Nīvaraṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.40:1.4` | *Byāpādanīvaraṇaṁ, bhikkhave …pe…* |  | Sân triền cái, này các Tỷ-kheo … | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.40:2.5` | *Dasamaṁ.* |  | Thứ mười. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.41 — Kinh Tự Mạn (Vidhāsutta) (*Vidhāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.41:0.3` | *Vidhāsutta* |  | Kinh Tự Mạn (Vidhāsutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.42 — Kinh Chuyển Luân Vương (Cakkavattisutta) (*Cakkavattisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.42:1.3` | *Cakkaratanassa pātubhāvo hoti, hatthiratanassa pātubhāvo hoti, assaratanassa pātubhāvo hoti,...* | bánh xe báu, voi báu, ngựa báu, châu ngọc báu, nữ báu, cư sĩ báu, tướng quân báu (lược 6 lần 'xuất hiện') | Bánh xe báu xuất hiện, voi báu xuất hiện, ngựa báu xuất hiện, ngọc báu xuất hiện, nữ báu xuất hiện, gia chủ báu xuất hiện,... | R1-03 MODIFIED. |

### SN 46.51 — Kinh Thức Ăn (Āhārasutta) (*Āhārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.51:0.2` | *6. Sākacchavagga* |  | 6. Phẩm Thảo Luận | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.51:0.3` | *Āhārasutta* |  | Kinh Thức Ăn (Āhārasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.51:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên ở Xá-vệ. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.51:1.4` | *Ko ca, bhikkhave, āhāro anuppannassa vā kāmacchandassa uppādāya, uppannassa vā kāmacchandass...* |  | Và này các Tỷ-kheo, đâu là thức ăn khiến dục tham chưa sinh được sinh khởi, hoặc dục tham đã sinh được tăng trưởng, quảng ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.51:3.2` | *Atthi, bhikkhave, arati tandi vijambhitā bhattasammado cetaso ca līnattaṁ.* |  | Này các Tỷ-kheo, có sự chán nản, biếng nhác, vươn vai ngáp dài, cơn buồn ngủ sau bữa ăn, và sự trì trệ của tâm. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.51:5.3` | *Tattha ayonisomanasikārabahulīkāro—* |  | Việc làm cho sung mãn phi như lý tác ý đối với những điều ấy— | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.51:13.1` | *Ko ca, bhikkhave, anāhāro anuppannassa vā kāmacchandassa uppādāya, uppannassa vā kāmacchanda...* |  | Và này các Tỷ-kheo, đâu là điều không phải thức ăn đối với sự sinh khởi của dục tham chưa sinh, hoặc sự tăng trưởng, quảng... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.51:18.3` | *Tattha amanasikārabahulīkāro—* |  | Việc thường xuyên không tác ý đối với những điều ấy— | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.52 — Kinh Pháp Môn (Pariyāyasutta) (*Pariyāyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.52:4.4` | *Atha kho te bhikkhū sāvatthiṁ piṇḍāya caritvā pacchābhattaṁ piṇḍapātapaṭikkantā yena bhagavā...* | sau buổi ăn, trên con đường đi khất thực trở về | Rồi sau khi đi khất thực ở Xá-vệ, sau bữa ăn, khi đã từ buổi khất thực trở về, các Tỷ-kheo ấy đi đến chỗ Thế Tôn; sau khi ... | R1-01 ACCEPTED (MEDIUM). |
| `sn46.52:5.1` | *“Idha mayaṁ, bhante, pubbaṇhasamayaṁ nivāsetvā pattacīvaramādāya sāvatthiṁ piṇḍāya pavisimha.* |  | “Bạch Thế Tôn, ở đây vào buổi sáng, chúng con đắp y, mang theo y bát, đi vào Xá-vệ để khất thực. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.52:5.3` | *‘atippago kho tāva sāvatthiyaṁ piṇḍāya carituṁ,* | Nay còn quá sớm để đi vào Sāvatthi khất thực (bị lược trong [Vi-n 9]) | ‘Hãy còn quá sớm để đi khất thực tại Xá-vệ; | R1-07 ACCEPTED. |
| `sn46.52:8.6` | *Nāhaṁ taṁ, bhikkhave, passāmi sadevake loke samārake sabrahmake sassamaṇabrāhmaṇiyā pajāya s...* |  | Này các Tỷ-kheo, Ta không thấy một ai trong thế giới này cùng với chư Thiên, Ma vương và Phạm thiên, trong quần chúng gồm ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.52:9.6` | *Yadapi, bhikkhave, thinaṁ tadapi nīvaraṇaṁ, yadapi middhaṁ tadapi nīvaraṇaṁ.* |  | Này các Tỷ-kheo, điều gì là hôn trầm, điều ấy là triền cái; điều gì là thụy miên, điều ấy cũng là triền cái. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.52:9.8` | *Yadapi, bhikkhave, uddhaccaṁ tadapi nīvaraṇaṁ, yadapi kukkuccaṁ tadapi nīvaraṇaṁ.* |  | Này các Tỷ-kheo, điều gì là trạo cử, điều ấy là triền cái; điều gì là hối quá, điều ấy cũng là triền cái. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.52:11.1` | *Yadapi, bhikkhave, ajjhattaṁ dhammesu paññāya pavicinati pavicarati parivīmaṁsamāpajjati tad...* | Cái gì là quyết trạch, tư sát, quán sát đối với các ngoại pháp (bỏ sót 'với trí tuệ' ở vế 2) | Này các Tỷ-kheo, việc dùng trí tuệ để phân tích, khảo sát và thẩm sát đối với các pháp bên trong, điều ấy là trạch pháp gi... | R1-11 ACCEPTED. |

### SN 46.53 — Kinh Lửa (Aggisutta) (*Aggisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.53:0.2` | *6. Sākacchavagga* |  | 6. Phẩm Thảo Luận | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.53:1.1` | *Atha kho sambahulā bhikkhū pubbaṇhasamayaṁ nivāsetvā pattacīvaramādāya sāvatthiṁ piṇḍāya pav...* |  | Rồi nhiều Tỷ-kheo vào buổi sáng đắp y, mang theo y bát, đi vào Xá-vệ để khất thực. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.53:5.2` | *So tattha allāni ceva tiṇāni pakkhipeyya, allāni ca gomayāni pakkhipeyya, allāni ca kaṭṭhāni...* |  | Người ấy ném vào đó cỏ ướt, ném vào phân bò ướt, ném vào củi ướt, phun luồng gió nước vào, và rắc bụi đất lên; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.54 — Kinh Câu Hành Với Từ Tâm (Mettāsahagatasutta) (*Mettāsahagatasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.54:0.3` | *Mettāsahagatasutta* | Kinh Từ Tâm (tương đương nhóm Mettāsahagata) | Kinh Câu Hành Với Từ Tâm (Mettāsahagatasutta) | R1-01 REJECTED (header locked). |
| `sn46.54:1.1` | *Ekaṁ samayaṁ bhagavā koliyesu viharati haliddavasanaṁ nāma koliyānaṁ nigamo.* | *Koliya* (không dấu) | Một thời, Thế Tôn trú ở xứ dân Koliya, tại thị trấn tên là Haliddavasana của dân Koliya. | R1-02 ACCEPTED. |
| `sn46.54:3.2` | *‘etha tumhe, bhikkhave, pañca nīvaraṇe pahāya cetaso upakkilese paññāya dubbalīkaraṇe mettās...* |  | ‘Hãy đến, này các Tỷ-kheo, sau khi đoạn tận năm triền cái là những cấu uế của tâm, làm suy yếu trí tuệ, hãy biến mãn một p... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.54:4.7` | *Idha no, āvuso, ko viseso, ko adhippayāso, kiṁ nānākaraṇaṁ samaṇassa vā gotamassa amhākaṁ vā...* |  | Ở đây, này chư Hiền, đâu là điểm đặc thù, đâu là điểm thù thắng, đâu là sự khác biệt giữa Sa-môn Gotama và chúng tôi—tức l... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.54:6.1` | *“Idha mayaṁ, bhante, pubbaṇhasamayaṁ nivāsetvā pattacīvaramādāya haliddavasane piṇḍāya pavis...* |  | “Bạch Thế Tôn, ở đây vào buổi sáng, chúng con đắp y, mang theo y bát, đi vào Haliddavasana để khất thực. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.54:8.5` | *upekkhāsahagatena cetasā ekaṁ disaṁ pharitvā viharatha, tathā dutiyaṁ, tathā tatiyaṁ, tathā ...* |  | hãy biến mãn một phương với tâm câu hữu với xả mà an trú, cũng vậy phương thứ hai, cũng vậy phương thứ ba, cũng vậy phương... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.54:9.2` | *‘etha tumhe, āvuso, pañca nīvaraṇe pahāya cetaso upakkilese paññāya dubbalīkaraṇe mettāsahag...* |  | “Hãy đến, này chư Hiền, sau khi đoạn tận năm triền cái là những cấu uế của tâm, làm suy yếu trí tuệ, hãy biến mãn một phươ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.54:9.5` | *upekkhāsahagatena cetasā ekaṁ disaṁ pharitvā viharatha, tathā dutiyaṁ, tathā tatiyaṁ, tathā ...* |  | hãy biến mãn một phương với tâm câu hữu với xả mà an trú, cũng vậy phương thứ hai, cũng vậy phương thứ ba, cũng vậy phương... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.54:9.6` | *Idha no, āvuso, ko viseso, ko adhippayāso, kiṁ nānākaraṇaṁ samaṇassa vā gotamassa amhākaṁ vā...* |  | Ở đây, này chư Hiền, đâu là điểm đặc thù, đâu là điểm thù thắng, đâu là sự khác biệt giữa Sa-môn Gotama và chúng tôi, tức ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.54:12.8` | *Sace ākaṅkhati ‘appaṭikūlañca paṭikūlañca tadubhayaṁ abhinivajjetvā upekkhako vihareyyaṁ sat...* |  | Nếu vị ấy muốn: ‘Tránh bỏ cả hai pháp không ghê tởm và ghê tởm, ta sẽ trú xả, chánh niệm, tỉnh giác’, thì vị ấy trú xả, ch... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.54:12.9` | *Subhaparamāhaṁ, bhikkhave, mettācetovimuttiṁ vadāmi, idhapaññassa bhikkhuno uttarivimuttiṁ a...* |  | Này các Tỷ-kheo, Ta nói rằng từ tâm giải thoát lấy Tịnh làm tối thắng, đối với vị Tỷ-kheo có trí tuệ ở đây mà chưa thể nhậ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.54:13.7` | *Ākāsānañcāyatanaparamāhaṁ, bhikkhave, karuṇācetovimuttiṁ vadāmi, idhapaññassa bhikkhuno utta...* |  | Này các Tỷ-kheo, Ta nói rằng bi tâm giải thoát lấy Không vô biên xứ làm tối thắng, đối với vị Tỷ-kheo có trí tuệ ở đây mà ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.54:15.6` | *Sace ākaṅkhati ‘appaṭikūle ca paṭikūle ca paṭikūlasaññī vihareyyan’ti, paṭikūlasaññī tattha ...* |  | Nếu vị ấy muốn: ‘Ta sẽ trú với tưởng ghê tởm nơi cả pháp không ghê tởm và pháp ghê tởm’, thì vị ấy trú với tưởng ghê tởm n... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.55 — Kinh Saṅgārava (Saṅgāravasutta) (*Saṅgāravasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.55:0.2` | *6. Sākacchavagga* |  | 6. Phẩm Thảo Luận | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.55:0.3` | *Saṅgāravasutta* |  | Kinh Saṅgārava (Saṅgāravasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.55:2.1` | *“Ko nu kho, bho gotama, hetu, ko paccayo yenekadā dīgharattaṁ sajjhāyakatāpi mantā nappaṭibh...* |  | “Thưa Tôn giả Gotama, đâu là nhân, đâu là duyên mà có khi ngay cả những chú ngữ được đọc tụng lâu ngày cũng không hiện khở... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.55:4.1` | *Seyyathāpi, brāhmaṇa, udapatto saṁsaṭṭho lākhāya vā haliddiyā vā nīliyā vā mañjiṭṭhāya vā.* |  | Ví như, này Bà-la-môn, một bát nước bị pha lẫn với cánh kiến đỏ, hoặc nghệ, hoặc chàm, hoặc thuốc nhuộm đỏ thắm. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.55:6.1` | *Seyyathāpi, brāhmaṇa, udapatto agginā santatto pakkuthito usmudakajāto.* | nước sôi vì lửa đốt nóng | Ví như, này Bà-la-môn, một bát nước bị lửa đun nóng, sôi sùng sục và bốc hơi cuồn cuộn. | F04 ACCEPTED. |
| `sn46.55:8.1` | *Seyyathāpi, brāhmaṇa, udapatto sevālapaṇakapariyonaddho.* |  | Ví như, này Bà-la-môn, một bát nước bị rong rêu và bèo phủ kín. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.55:10.1` | *Seyyathāpi, brāhmaṇa, udapatto vāterito calito bhanto ūmijāto.* |  | Ví như, này Bà-la-môn, một bát nước bị gió thổi, lay động, cuộn xoáy và nổi sóng. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.55:12.1` | *Seyyathāpi, brāhmaṇa, udapatto āvilo luḷito kalalībhūto andhakāre nikkhitto.* |  | Ví như, này Bà-la-môn, một bát nước bị vẩn đục, bị khuấy động, hóa bùn và đặt trong bóng tối. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.55:23.3` | *Satisambojjhaṅgo kho, brāhmaṇa, anāvaraṇo anīvaraṇo cetaso anupakkileso bhāvito bahulīkato v...* |  | Này Bà-la-môn, niệm giác chi không phải là chướng ngại, không phải là triền cái, không phải là cấu uế của tâm; khi được tu... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.55:24.3` | *upāsakaṁ maṁ bhavaṁ gotamo dhāretu ajjatagge pāṇupetaṁ saraṇaṁ gatan”ti.* | bạch Thế Tôn, con trọn đời quy ngưỡng (lược upāsakaṁ) | Xin Tôn giả Gotama thọ nhận tôi làm cư sĩ, quy y từ hôm nay cho đến trọn đời.” | F07 MODIFIED. |

### SN 46.56 — Kinh Abhaya (Abhayasutta) (*Abhayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.56:1.2` | *ekaṁ samayaṁ bhagavā rājagahe viharati gijjhakūṭe pabbate.* |  | Một thời, Thế Tôn trú tại thành Vương Xá, trên núi Gijjhakūṭa. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.56:1.4` | *“pūraṇo, bhante, kassapo evamāha:* |  | “Bạch Thế Tôn, Pūraṇa Kassapa nói như sau: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.56:1.5` | *‘natthi hetu, natthi paccayo aññāṇāya adassanāya.* |  | ‘Không có nhân, không có duyên cho việc không biết, không thấy. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.56:2.3` | *“Yasmiṁ kho, rājakumāra, samaye kāmarāgapariyuṭṭhitena cetasā viharati kāmarāgaparetena, upp...* |  | “Này Vương tử, trong khi nào người ta trú với tâm bị dục tham xâm chiếm, bị dục tham chi phối, và không biết, không thấy n... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.56:7.6` | *Yopi me, bhante, gijjhakūṭaṁ pabbataṁ ārohantassa kāyakilamatho cittakilamatho, sopi me paṭi...* |  | Bạch Thế Tôn, ngay cả nỗi mệt mỏi về thân và mệt mỏi về tâm của con khi leo lên núi Gijjhakūṭa cũng đã được lắng dịu, và P... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.56:8.1` | *Āhārā pariyāyamaggi,* |  | Thức Ăn, Pháp Môn và Lửa, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.57 — Kinh Tưởng Bộ Xương Có Quả Lớn (Aṭṭhikamahapphalasutta) (*Aṭṭhikamahapphalasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.57:0.2` | *7. Ānāpānavagga* |  | 7. Phẩm Hơi Thở | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.57:0.3` | *Aṭṭhikamahapphalasutta* |  | Kinh Tưởng Bộ Xương Có Quả Lớn (Aṭṭhikamahapphalasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.57:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên ở Xá-vệ. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.57:1.4` | *Idha, bhikkhave, bhikkhu aṭṭhikasaññāsahagataṁ satisambojjhaṅgaṁ bhāveti vivekanissitaṁ virā...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo tu tập niệm giác chi câu hữu với tưởng bộ xương, y cứ viễn ly, y cứ ly tham, y cứ đoạn ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.57:2.0` | *Aññataraphalasutta* |  | Kinh Một Trong Hai Quả | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.57:2.1` | *“Aṭṭhikasaññāya, bhikkhave, bhāvitāya bahulīkatāya dvinnaṁ phalānaṁ aññataraṁ phalaṁ pāṭikaṅ...* |  | “Này các Tỷ-kheo, khi tưởng bộ xương được tu tập, được làm cho sung mãn, có thể kỳ vọng một trong hai quả—chánh trí ngay t... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.57:5.0` | *Saṁvegasutta* |  | Kinh Xúc Động Khẩn Thiết | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.57:6.1` | *“Aṭṭhikasaññā, bhikkhave, bhāvitā bahulīkatā mahato phāsuvihārāya saṁvattati.* |  | “Tưởng bộ xương, này các Tỷ-kheo, được tu tập, được làm cho sung mãn, đưa đến lạc trú lớn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.58 — Kinh Tưởng Trùng Ăn (Puḷavakasutta) (*Puḷavakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.58:0.3` | *Puḷavakasutta* |  | Kinh Tưởng Trùng Ăn (Puḷavakasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.66 — Kinh Niệm Hơi Thở (Ānāpānasutta) (*Ānāpānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.66:1.1` | *“Ānāpānassati, bhikkhave, bhāvitā …pe…”* |  | “Niệm hơi thở, này các Tỷ-kheo, được tu tập …” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.66:2.0` | *Tassuddānaṁ* |  | Kệ tóm tắt phẩm này: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.67 — Kinh Tưởng Bất Tịnh (Asubhasutta) (*Asubhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.67:0.2` | *8. Nirodhavagga* |  | 8. Phẩm Đoạn Diệt | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.69 — Kinh Tưởng Nhàm Chán Trong Thức Ăn (Āhārepaṭikūlasutta) (*Āhārepaṭikūlasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.69:1.1` | *“Āhāre paṭikūlasaññā, bhikkhave …pe…”* |  | “Tưởng ghê tởm đối với thức ăn, này các Tỷ-kheo …” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.70 — Kinh Tưởng Không Ưa Thích (Anabhiratisutta) (*Anabhiratisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.70:1.1` | *“Sabbaloke anabhiratisaññā, bhikkhave …pe…”* | bất khả lạc (đối với thế giới) | “Tưởng không ưa thích đối với tất cả thế gian, này các Tỷ-kheo …” | R1-09 ACCEPTED. |

### SN 46.72 — Kinh Tưởng Khổ (Dukkhasutta) (*Dukkhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.72:1.1` | *“Anicce dukkhasaññā, bhikkhave …pe…”* |  | “Tưởng khổ trong vô thường, này các Tỷ-kheo …” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.73 — Kinh Tưởng Vô Ngã (Anattasutta) (*Anattasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.73:1.1` | *“Dukkhe anattasaññā, bhikkhave …pe…”* |  | “Tưởng vô ngã trong khổ, này các Tỷ-kheo …” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.74 — Kinh Tưởng Đoạn Trừ (Pahānasutta) (*Pahānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.74:0.3` | *Pahānasutta* |  | Kinh Tưởng Đoạn Trừ (Pahānasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.76 — Kinh Tưởng Đoạn Diệt (Nirodhasutta) (*Nirodhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.76:1.1` | *“Nirodhasaññā, bhikkhave, bhāvitā bahulīkatā mahapphalā hoti mahānisaṁsā.* |  | “Tưởng đoạn diệt, này các Tỷ-kheo, được tu tập, được làm cho sung mãn, có quả lớn, có lợi ích lớn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.76:4.0` | *Tassuddānaṁ* |  | Kệ tóm tắt phẩm này: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.76:4.1` | *Asubhamaraṇaāhāre,* | (Lược bỏ toàn bộ kệ uddāna Phẩm 8) | Bất tịnh, chết, trong thức ăn, | R1-03 ACCEPTED. |

### SN 46.77–88 — Các Kinh Sông Hằng V.v. (Gaṅgānadīādisutta) (*Gaṅgānadīādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.77-88:1.1` | *“Seyyathāpi, bhikkhave, gaṅgā nadī pācīnaninnā pācīnapoṇā pācīnapabbhārā;* |  | “Ví như, này các Tỷ-kheo, sông Hằng thiên về phương Đông, hướng về phương Đông, xuôi về phương Đông; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.77-88:1.3` | *Kathañca, bhikkhave, bhikkhu satta bojjhaṅge bhāvento satta bojjhaṅge bahulīkaronto nibbānan...* | (HTMC bỏ sót câu hỏi Kathañca...) | Và này các Tỷ-kheo, vị Tỷ-kheo tu tập bảy giác chi như thế nào, làm cho sung mãn bảy giác chi như thế nào, thì thiên về Ni... | R1-09 ACCEPTED. |
| `sn46.77-88:1.4` | *Idha, bhikkhave, bhikkhu satisambojjhaṅgaṁ bhāveti …pe…* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo tu tập niệm giác chi … | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.89–98 — Các Kinh Như Lai V.v. (Tathāgatādisutta) (*Tathāgatādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.89-98:1.1` | *“Yāvatā, bhikkhave, sattā apadā vā dvipadā vā catuppadā vā bahuppadā vā”ti vitthāretabbaṁ.* |  | “Này các Tỷ-kheo, phàm có bao nhiêu chúng sinh, dù không chân, hai chân, bốn chân hay nhiều chân” (cần triển khai đầy đủ). | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.99–110 — Các Kinh Sức Lực V.v. (Balādisutta) (*Balādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.99-110:1.1` | *“Seyyathāpi, bhikkhave, ye keci balakaraṇīyā kammantā karīyan”ti vitthāretabbaṁ.* |  | “Ví như, này các Tỷ-kheo, phàm có những công việc cần sức lực nào được làm” (cần triển khai đầy đủ). | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.111–120 — Các Kinh Tầm Cầu V.v. (Esanādisutta) (*Esanādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.111-120:2.2` | *Bhavo ca dukkhatā tisso;* |  | Hữu và ba Khổ Tánh; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.121–129 — Các Kinh Bộc Lưu V.v. (Oghādisutta) (*Oghādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.121-129:1.4` | *vitthāretabbaṁ.* |  | Cần triển khai đầy đủ. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.130 — Kinh Thượng Phần Kiết Sử (Uddhambhāgiyasutta) (*Uddhambhāgiyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.130:1.6` | *Imesaṁ kho, bhikkhave, pañcannaṁ uddhambhāgiyānaṁ saṁyojanānaṁ abhiññāya pariññāya parikkhay...* |  | Này các Tỷ-kheo, để thắng tri, để liễu tri, để đoạn tận, để từ bỏ năm thượng phần kiết sử này, bảy giác chi cần phải tu tập. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn46.130:1.11` | *nibbānaninnaṁ nibbānapoṇaṁ nibbānapabbhāraṁ.* |  | thiên về Niết-bàn, hướng về Niết-bàn, xuôi về Niết-bàn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.153–164 — Các Kinh Sức Lực Lặp Lại V.v. (Punabalādisutta) (*Punabalādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.153-164:2.4` | *nāvā āgantukā nadīti.* |  | Thuyền, Các Vị Khách và Con Sông. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.165–174 — Các Kinh Tầm Cầu Lặp Lại V.v. (Punaesanādisutta) (*Punaesanādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.165-174:2.4` | *Vedanātaṇhā tasināya cāti.* |  | Thọ, Khát Ái và Cơn Khát. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 46.175–184 — Các Kinh Bộc Lưu Lặp Lại V.v. (Punaoghādisutta) (*Punaoghādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn46.175-184:3.1` | *(Rāgavinayapariyosāna-dosavinayapariyosāna-mohavinayapariyosānavaggo vitthāretabbo.)* | (HTMC lược bỏ chỉ dẫn kết 3.1) | (Phẩm có cứu cánh là nhiếp phục tham, có cứu cánh là nhiếp phục sân, có cứu cánh là nhiếp phục si cần được triển khai đầy ... | R1-10 ACCEPTED. |
| `sn46.175-184:3.3` | *Bojjhaṅgasaṁyuttaṁ dutiyaṁ.* |  | Tương Ưng Giác Chi là tương ưng thứ hai. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.1 — Kinh Ambapāli (Ambapālisutta) (*Ambapālisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.1:0.2` | *1. Ambapālivagga* | 1. Phẩm Ambapāli (xem cảnh báo cũ dòng 1961 audit_gate.py) | 1. Phẩm Ambapāli | Kiểm chứng thực tế mã nguồn audit_gate.py. |
| `sn47.1:1.2` | *ekaṁ samayaṁ bhagavā vesāliyaṁ viharati ambapālivane.* |  | Một thời, Thế Tôn trú tại Tỳ-xá-ly, trong rừng Ambapāli. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.1:2.1` | *“Ekāyanvāyaṁ, bhikkhave, maggo sattānaṁ visuddhiyā sokaparidevānaṁ samatikkamāya dukkhadoman...* |  | “Này các Tỷ-kheo, đây là con đường độc nhất để thanh tịnh chúng sinh, để vượt qua sầu bi, để chấm dứt khổ ưu, để chứng đạt... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.1:2.3` | *Idha, bhikkhave, bhikkhu kāye kāyānupassī viharati ātāpī sampajāno satimā, vineyya loke abhi...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo sống quán thân nơi thân, nhiệt tâm, tỉnh giác, chánh niệm, nhiếp phục tham ưu ở đời; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.1:3.2` | *Attamanā te bhikkhū bhagavato bhāsitaṁ abhinandunti.* | hoan hỷ, tín thọ lời Thế Tôn thuyết | Các Tỷ-kheo ấy hoan hỷ, vui mừng đón nhận lời Thế Tôn thuyết. | R1-02 ACCEPTED. |

### SN 47.2 — Kinh Chánh Niệm (Satisutta) (*Satisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.2:1.2` | *Tatra kho bhagavā bhikkhū āmantesi:* |  | Tại đó, Thế Tôn gọi các Tỷ-kheo: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.2:3.2` | *Idha, bhikkhave, bhikkhu abhikkante paṭikkante sampajānakārī hoti, ālokite vilokite sampajān...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo hành động với sự tỉnh giác khi đi tới, khi đi lui; hành động với sự tỉnh giác khi nhìn ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.3 — Kinh Vị Tỷ-kheo (Bhikkhusutta) (*Bhikkhusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.3:1.4` | *“Evameva panidhekacce moghapurisā mañceva ajjhesanti, dhamme ca bhāsite mameva anubandhitabb...* |  | “Cứ như vậy đấy, ở đây lại có một số kẻ rỗng tuếch thỉnh cầu chính Ta, nhưng khi pháp đã được thuyết giảng, họ lại nghĩ rằ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.3:1.6` | *“Tasmātiha tvaṁ, bhikkhu, ādimeva visodhehi kusalesu dhammesu.* |  | “Do đó, này Tỷ-kheo, ông hãy thanh lọc ngay phần khởi đầu nơi các thiện pháp. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.3:2.5` | *Ajjhattaṁ vā vedanāsu …pe…* |  | Hãy sống quán thọ nơi các nội thọ … | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.3:3.3` | *“Khīṇā jāti, vusitaṁ brahmacariyaṁ, kataṁ karaṇīyaṁ, nāparaṁ itthattāyā”ti abbhaññāsi.* |  | Vị ấy thắng tri: “Sinh đã tận, Phạm hạnh đã thành, việc nên làm đã làm, không còn trở lại trạng thái này nữa.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.4 — Kinh Sālā (Sālasutta) (*Sālasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.4:1.1` | *Ekaṁ samayaṁ bhagavā kosalesu viharati sālāya brāhmaṇagāme.* |  | Một thời, Thế Tôn trú giữa xứ Kiều-tát-la, tại làng Bà-la-môn Sālā. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.4:2.1` | *“Ye te, bhikkhave, bhikkhū navā acirapabbajitā adhunāgatā imaṁ dhammavinayaṁ, te vo, bhikkha...* |  | “Này các Tỷ-kheo, những vị Tỷ-kheo mới tu, xuất gia chưa bao lâu, mới đến trong Pháp và Luật này, các ông cần khích lệ, dẫ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.4:2.3` | *Etha tumhe, āvuso, kāye kāyānupassino viharatha ātāpino sampajānā ekodibhūtā vippasannacittā...* |  | Hãy đến, này chư Hiền, các vị hãy sống quán thân nơi thân, nhiệt tâm, tỉnh giác, chuyên nhất, với tâm thanh tịnh, định tĩn... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.5 — Kinh Đống Bất Thiện (Akusalarāsisutta) (*Akusalarāsisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.5:0.3` | *Akusalarāsisutta* |  | Kinh Đống Bất Thiện (Akusalarāsisutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.5:1.3` | *“‘akusalarāsī’ti, bhikkhave, vadamāno pañca nīvaraṇe sammā vadamāno vadeyya.* |  | “Này các Tỷ-kheo, nếu gọi năm triền cái là ‘đống bất thiện’, thì người gọi như vậy là nói chân chánh. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.6 — Kinh Chim Ưng (Sakuṇagghisutta) (*Sakuṇagghisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.6:1.3` | *‘mayamevamha alakkhikā, mayaṁ appapuññā, ye mayaṁ agocare carimha paravisaye.* | đi không phải chỗ hành xứ của mình, đi vào cảnh giới của người khác | ‘Thật bất hạnh thay cho ta! Thật ít phước thay cho ta, vì ta đã đi lại ở nơi không phải hành xứ của mình, trong cảnh giới ... | R1-08 ACCEPTED (bỏ 'vào' giữ vị cách; đồng bộ agocara). |
| `sn47.6:1.4` | *Sacejja mayaṁ gocare careyyāma sake pettike visaye, na myāyaṁ, sakuṇagghi, alaṁ abhavissa, y...* | thời con chim ưng này không thể hơn tôi, nếu phải đánh nhau | Nếu hôm nay ta đi lại trong hành xứ của chính mình, trong cảnh giới cha ông truyền lại, thì, này chim ưng cái, con này hẳn... | R1-04 ACCEPTED (tách rõ hô cách sakuṇagghi + tặng cách yuddhāya). |
| `sn47.6:1.6` | *‘Yadidaṁ—naṅgalakaṭṭhakaraṇaṁ leḍḍuṭṭhānan’ti.* | Là vạt đất được lưỡi cày xới lên | ‘Đó chính là—mảnh đất đã cày xới, nơi có nhiều cục đất’. | R1-10 ACCEPTED (thống nhất '.’' → '’.'). |
| `sn47.6:1.7` | *Atha kho, bhikkhave, sakuṇagghi sake bale apatthaddhā sake bale asaṁvadamānā lāpaṁ sakuṇaṁ p...* |  | Rồi này các Tỷ-kheo, con chim ưng cái ỷ vào sức mạnh của mình, không bàn cãi về sức mạnh của mình, liền thả con chim cút r... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.6:1.8` | *‘gaccha kho tvaṁ, lāpa, tatrapi me gantvā na mokkhasī’ti.* | Sau khi đi tại chỗ ấy, ta sẽ không thả cho ngươi | ‘Hãy đi đi, này chim cút! Dù đi đến đó, ngươi cũng không thoát khỏi ta đâu’. | R1-09 ACCEPTED (bỏ 'tay' không có trong Pāli me). |
| `sn47.6:2.3` | *Atha kho sā, bhikkhave, sakuṇagghi sake bale apatthaddhā sake bale asaṁvadamānā ubho pakkhe ...* |  | Rồi này các Tỷ-kheo, con chim ưng cái ấy ỷ vào sức mạnh của mình, không bàn cãi về sức mạnh của mình, xếp cả hai cánh, thì... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.6:2.4` | *Yadā kho, bhikkhave, aññāsi lāpo sakuṇo ‘bahuāgato kho myāyaṁ sakuṇagghī’ti, atha tasseva le...* | khi con chim cút biết được ... liền nấp sau hòn đất ấy | Khi nào, này các Tỷ-kheo, con chim cút biết được ‘Con chim ưng cái này đã lao tới gần ta rồi’, nó liền lách vào khe bên tr... | R1-05 ACCEPTED (khôi phục hô cách bhikkhave). |
| `sn47.6:3.4` | *Yadidaṁ—pañca kāmaguṇā.* |  | Đó chính là—năm dục trưởng dưỡng. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.6:4.7` | *Idha, bhikkhave, bhikkhu kāye kāyānupassī viharati ātāpī sampajāno satimā, vineyya loke abhi...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo sống quán thân trên thân, nhiệt tâm, tỉnh giác, chánh niệm, chế ngự tham lam và ưu phiề... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.7 — Kinh Con Khỉ (Makkaṭasutta) (*Makkaṭasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.7:0.3` | *Makkaṭasutta* |  | Kinh Con Khỉ (Makkaṭasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.7:2.13` | *Tamenaṁ, bhikkhave, luddo vijjhitvā tasmiṁyeva kaṭṭhakataṅgāre avassajjetvā yena kāmaṁ pakka...* | đâm chết nó, nướng nó trên đống than củi | Này các Tỷ-kheo, người thợ săn đâm xuyên qua nó, quăng ngay xuống chính đống than củi hồng ấy, rồi bỏ đi tùy ý. | R1-03 MODIFIED (giữ MS kaṭṭhakataṅgāre + sửa avassajjetvā → 'quăng xuống', ghi rõ các giả thuyết Bodhi/Sujato/dị bản Sinhalese). |
| `sn47.7:3.1` | *Tasmātiha, bhikkhave, mā agocare carittha paravisaye.* |  | Do đó, ở đây, này các Tỷ-kheo, các ông chớ có đi lại ở nơi không phải hành xứ của mình, trong cảnh giới của kẻ khác. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.7:3.11` | *kāyaviññeyyā phoṭṭhabbā iṭṭhā kantā manāpā piyarūpā kāmūpasaṁhitā rajanīyā.* |  | các xúc do thân nhận biết, khả ý, khả ái, vừa lòng, đáng mến, liên hệ đến dục, gây tham đắm. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.7:4.10` | *dhammesu dhammānupassī viharati ātāpī sampajāno satimā, vineyya loke abhijjhādomanassaṁ.* |  | sống quán pháp trên các pháp, nhiệt tâm, tỉnh giác, chánh niệm, chế ngự tham lam và ưu phiền ở đời. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.8 — Kinh Người Đầu Bếp (Sūdasutta) (*Sūdasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.8:1.1` | *“Seyyathāpi, bhikkhave, bālo abyatto akusalo sūdo rājānaṁ vā rājamahāmattaṁ vā nānaccayehi s...* |  | “Ví như, này các Tỷ-kheo, một người đầu bếp ngu si, thiếu thông thạo, không khéo léo phục vụ một vị vua hay một vị đại thầ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.8:1.2` | *ambilaggehipi, tittakaggehipi, kaṭukaggehipi, madhuraggehipi, khārikehipi, akhārikehipi, loṇ...* |  | những món thiên về vị chua, thiên về vị đắng, thiên về vị cay, thiên về vị ngọt, có vị kiềm, không có vị kiềm, có vị mặn, ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.8:2.1` | *Sa kho so, bhikkhave, bālo abyatto akusalo sūdo sakassa bhattu nimittaṁ na uggaṇhāti:* |  | Này các Tỷ-kheo, người đầu bếp ngu si, thiếu thông thạo, không khéo léo ấy không nắm bắt được dấu hiệu của chủ mình: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.8:2.3` | *Ambilaggaṁ vā me ajja bhattu sūpeyyaṁ ruccati, ambilaggassa vā abhiharati, ambilaggassa vā b...* |  | Hôm nay, chủ ta ưa thích món canh thiên về vị chua, hoặc ngài với lấy món thiên về vị chua, hoặc ngài dùng nhiều món thiên... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.8:3.5` | *Tassa kāye kāyānupassino viharato cittaṁ na samādhiyati, upakkilesā na pahīyanti.* |  | Khi vị ấy sống quán thân trên thân như vậy, tâm không được định tĩnh, các tùy phiền não không được đoạn trừ. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.8:4.1` | *Sa kho so, bhikkhave, bālo abyatto akusalo bhikkhu na ceva lābhī hoti diṭṭheva dhamme sukhav...* |  | Này các Tỷ-kheo, vị Tỷ-kheo ngu si, thiếu thông thạo, không khéo léo ấy không chứng được những sự an trú lạc ngay trong hi... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.9 — Kinh Bị Bệnh (Gilānasutta) (*Gilānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.9:1.2` | *ekaṁ samayaṁ bhagavā vesāliyaṁ viharati veḷuvagāmake.* |  | Một thời Thế Tôn trú ở thành Tỳ-xá-ly, tại làng Veḷuvagāmaka. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.9:3.6` | *Api ca me, bhante, madhurakajāto viya kāyo, disāpi me na pakkhāyanti, dhammāpi maṁ nappaṭibh...* |  | Tuy vậy, bạch Thế Tôn, vì cơn bệnh của Thế Tôn mà thân con dường như uể oải tê cứng, các phương hướng cũng không còn rõ rà... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.9:4.7` | *‘ahaṁ bhikkhusaṅghaṁ pariharissāmī’ti vā, ‘mamuddesiko bhikkhusaṅgho’ti vā.* |  | ‘Ta sẽ cai quản chúng Tỷ-kheo’ hay ‘Chúng Tỷ-kheo tùy thuộc vào sự chỉ dẫn của Ta’. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.9:5.2` | *Tasmātihānanda, attadīpā viharatha attasaraṇā anaññasaraṇā, dhammadīpā dhammasaraṇā anaññasa...* |  | Vì vậy, này Ānanda, hãy sống tự mình làm hòn đảo cho chính mình, tự mình làm nơi nương tựa cho chính mình, không nương tựa... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.9:6.8` | *Navamaṁ.* |  | Bài kinh thứ chín. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.10 — Kinh Trú Xứ Tỷ-kheo-ni (Bhikkhunupassayasutta) (*Bhikkhunupassayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.10:1.1` | *Atha kho āyasmā ānando pubbaṇhasamayaṁ nivāsetvā pattacīvaramādāya yena aññataro bhikkhunupa...* |  | Rồi Tôn giả Ānanda, vào buổi sáng, đắp y, cầm bình bát và y, đi đến một trú xứ của Tỷ-kheo-ni; đến nơi, ngồi xuống chỗ ngồ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.10:2.1` | *“Idha, bhante ānanda, sambahulā bhikkhuniyo catūsu satipaṭṭhānesu suppatiṭṭhitacittā viharan...* |  | “Bạch Tôn giả Ānanda, ở đây, một số đông Tỷ-kheo-ni sống với tâm khéo an trú trong bốn niệm xứ, nhận biết rõ sự thù thắng ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.10:4.1` | *“Idhāhaṁ, bhante, pubbaṇhasamayaṁ nivāsetvā pattacīvaramādāya yena aññataro bhikkhunupassayo...* |  | “Bạch Thế Tôn, ở đây, vào buổi sáng, con đắp y, cầm bình bát và y, đi đến một trú xứ của Tỷ-kheo-ni; đến nơi, con ngồi xuố... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.10:6.3` | *Tassa kāye kāyānupassino viharato kāyārammaṇo vā uppajjati kāyasmiṁ pariḷāho, cetaso vā līna...* |  | Trong khi vị ấy sống quán thân trên thân, hoặc nơi thân khởi lên sự nhiệt não lấy thân làm đối tượng, hoặc tâm trở nên trì... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.10:7.16` | *Evaṁ kho, ānanda, paṇidhāya bhāvanā hoti.* |  | Như vậy đó, này Ānanda, là sự tu tập có hướng tâm. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.10:11.2` | *Sālā kusalarāsi ca;* |  | Sālā cùng với Đống Thiện; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.11 — Kinh Đại Nhân (Mahāpurisasutta) (*Mahāpurisasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.11:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên tại Xá-vệ. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.11:1.2` | *Atha kho āyasmā sāriputto yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavantaṁ abhivādetvā ...* |  | Bấy giờ, Tôn giả Xá-lợi-phất đi đến chỗ Thế Tôn; khi đến nơi, đảnh lễ Thế Tôn rồi ngồi xuống một bên. Sau khi ngồi xuống m... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.11:1.3` | *“‘mahāpuriso, mahāpuriso’ti, bhante, vuccati.* |  | “‘Đại nhân, đại nhân’, bạch Thế Tôn, người ta nói như vậy. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.11:2.2` | *Idha, sāriputta, bhikkhu kāye kāyānupassī viharati ātāpī sampajāno satimā, vineyya loke abhi...* |  | Ở đây, này Xá-lợi-phất, vị Tỷ-kheo sống quán thân trên thân, nhiệt tâm, tỉnh giác, chánh niệm, nhiếp phục tham lam và ưu p... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.12 — Kinh Nālandā (Nālandasutta) (*Nālandasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.12:1.1` | *Ekaṁ samayaṁ bhagavā nālandāyaṁ viharati pāvārikambavane.* | Nālanda, tại rừng Pavàrikamba (diff_notes cũ ghi audit_gate.py chưa có ngoại lệ chữ l thường) | Một thời, Thế Tôn trú tại Nālandā, trong vườn xoài của ông Pāvārika. | R1-02 ACCEPTED; R1-03 REJECTED (cập nhật ghi chú lỗi thời về audit_gate.py). |
| `sn47.12:1.4` | *Na cāhu, na ca bhavissati, na cetarahi vijjati añño samaṇo vā brāhmaṇo vā bhagavatā bhiyyobh...* |  | Không hề có trong quá khứ, sẽ không có trong tương lai, và hiện nay cũng không có một Sa-môn hay Bà-la-môn nào khác có thắ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.12:1.5` | *“Uḷārā kho tyāyaṁ, sāriputta, āsabhī vācā bhāsitā, ekaṁso gahito, sīhanādo nadito:* |  | “Này Xá-lợi-phất, thật cao cả thay lời tuyên bố oai hùng như ngưu vương này của ông, lời khẳng định dứt khoát, tiếng rống ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.12:4.1` | *“Kiṁ pana tyāhaṁ, sāriputta, etarahi, arahaṁ sammāsambuddho cetasā ceto paricca vidito:* |  | “Thế còn hiện tại, này Xá-lợi-phất, phải chăng với tâm của mình, ông đã thấu biết tâm của Ta, bậc A-la-hán, Chánh Đẳng Giá... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.12:6.2` | *api ca me dhammanvayo vidito.* |  | nhưng con hiểu biết được sự suy luận thuận theo Pháp. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.12:7.3` | *Yesampi hi, sāriputta, moghapurisānaṁ bhavissati tathāgate kaṅkhā vā vimati vā, tesampimaṁ d...* |  | Vì rằng, này Xá-lợi-phất, ngay cả những kẻ si mê nào có nghi hoặc hay do dự đối với Như Lai, thì sau khi nghe pháp môn này... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.13 — Kinh Cunda (Cundasutta) (*Cundasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.13:1.2` | *Tena kho pana samayena āyasmā sāriputto magadhesu viharati nālakagāmake ābādhiko dukkhito bā...* |  | Vào lúc bấy giờ, Tôn giả Xá-lợi-phất đang trú ở xứ Ma-kiệt-đà, tại làng nhỏ Nālaka, bị bệnh, đau đớn, lâm trọng bệnh. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.13:2.3` | *“āyasmā, bhante, sāriputto parinibbuto.* |  | “Bạch Tôn giả, Tôn giả Xá-lợi-phất đã nhập Niết-bàn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.13:4.5` | *Api ca me, bhante, madhurakajāto viya kāyo, disāpi me na pakkhāyanti, dhammāpi maṁ nappaṭibh...* |  | Và bạch Thế Tôn, sau khi nghe tin ‘Tôn giả Xá-lợi-phất đã nhập Niết-bàn’, thân con như rã rời tê dại, các phương hướng đối... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.13:5.1` | *“Kiṁ nu kho te, ānanda, sāriputto sīlakkhandhaṁ vā ādāya parinibbuto, samādhikkhandhaṁ vā ād...* |  | “Này Ānanda, phải chăng Xá-lợi-phất đã mang theo giới uẩn của ông mà nhập Niết-bàn, hay đã mang theo định uẩn mà nhập Niết... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.13:5.6` | *Api ca me, bhante, āyasmā sāriputto ovādako ahosi otiṇṇo viññāpako sandassako samādapako sam...* |  | Nhưng bạch Thế Tôn, đối với con, Tôn giả Xá-lợi-phất là bậc giáo giới, là người thâm nhập sâu sắc, là bậc giảng giải, khai... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.13:5.7` | *Taṁ mayaṁ āyasmato sāriputtassa dhammojaṁ dhammabhogaṁ dhammānuggahaṁ anussarāmā”ti.* |  | Chúng con nhớ lại tinh túy Pháp, kho tàng Pháp và sự nâng đỡ trong Pháp ấy của Tôn giả Xá-lợi-phất.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.13:6.3` | *Taṁ kutettha, ānanda, labbhā. Yaṁ taṁ jātaṁ bhūtaṁ saṅkhataṁ palokadhammaṁ, taṁ vata mā palu...* |  | Này Ānanda, làm sao ở đây có thể được như vậy: điều gì đã sinh, đã hiện hữu, hữu vi, có pháp tính hoại diệt, mà lại mong r... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.13:6.9` | *Tasmātihānanda, attadīpā viharatha attasaraṇā anaññasaraṇā, dhammadīpā dhammasaraṇā anaññasa...* |  | Vì vậy, này Ānanda, hãy sống tự mình làm hòn đảo cho chính mình, tự mình làm nơi nương tựa cho chính mình, không nương tựa... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.14 — Kinh Ukkacelā (Ukkacelasutta) (*Ukkacelasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.14:1.1` | *Ekaṁ samayaṁ bhagavā vajjīsu viharati ukkacelāyaṁ gaṅgāya nadiyā tīre mahatā bhikkhusaṅghena...* |  | Một thời, Thế Tôn trú trong xứ Vajjī, tại Ukkacelā, trên bờ sông Hằng, cùng với đại chúng Tỷ-kheo, khi Xá-lợi-phất và Đại ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.14:2.3` | *Asuññā me, bhikkhave, parisā hoti, anapekkhā tassaṁ disāyaṁ hoti, yassaṁ disāyaṁ sāriputtamo...* |  | Này các Tỷ-kheo, trước đây hội chúng của Ta không trống vắng; Ta không có điều gì phải bận tâm lo lắng về phương hướng nào... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.14:2.11` | *Taṁ kutettha, bhikkhave, labbhā. Yaṁ taṁ jātaṁ bhūtaṁ saṅkhataṁ palokadhammaṁ, taṁ vata mā p...* |  | Này các Tỷ-kheo, làm sao ở đây có thể được như vậy: điều gì đã sinh, đã hiện hữu, hữu vi, có pháp tính hoại diệt, mà lại m... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.14:3.6` | *Evaṁ kho, bhikkhave, bhikkhu attadīpo viharati attasaraṇo anaññasaraṇo, dhammadīpo dhammasar...* |  | Như vậy đó, này các Tỷ-kheo, là vị Tỷ-kheo sống tự mình làm hòn đảo cho chính mình, tự mình làm nơi nương tựa cho chính mì... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.15 — Kinh Bāhiya (Bāhiyasutta) (*Bāhiyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.15:2.6` | *Yato kho tvaṁ, bāhiya, sīlaṁ nissāya sīle patiṭṭhāya ime cattāro satipaṭṭhāne evaṁ bhāvessas...* |  | Này Bāhiya, khi nào nương tựa vào giới, an trú trên giới, ông tu tập bốn niệm xứ này như vậy, thì này Bāhiya, bất cứ đêm h... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.15:3.3` | *“Khīṇā jāti, vusitaṁ brahmacariyaṁ, kataṁ karaṇīyaṁ, nāparaṁ itthattāyā”ti abbhaññāsi.* |  | Vị ấy thắng tri: “Sinh đã tận, Phạm hạnh đã thành, việc nên làm đã làm, không còn trở lại trạng thái này nữa.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.16 — Kinh Uttiya (Uttiyasutta) (*Uttiyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.16:1.2` | *Atha kho āyasmā uttiyo yena bhagavā tenupasaṅkami …pe… ekamantaṁ nisinno kho āyasmā uttiyo b...* |  | Rồi Tôn giả Uttiya đi đến chỗ Thế Tôn … ngồi xuống một bên, Tôn giả Uttiya bạch Thế Tôn: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.16:1.3` | *“sādhu me, bhante, bhagavā saṅkhittena dhammaṁ desetu, yamahaṁ bhagavato dhammaṁ sutvā eko v...* |  | “Lành thay, bạch Thế Tôn, xin Thế Tôn thuyết pháp ngắn gọn cho con, để sau khi nghe pháp của Thế Tôn, con có thể sống một ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.16:2.6` | *Yato kho tvaṁ, uttiya, sīlaṁ nissāya sīle patiṭṭhāya ime cattāro satipaṭṭhāne evaṁ bhāvessas...* |  | Khi nào nương tựa vào giới, an trú trên giới, ông tu tập bốn niệm xứ này như vậy, thì từ đó, này Uttiya, ông sẽ đi đến bờ ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.16:3.2` | *Atha kho āyasmā uttiyo eko vūpakaṭṭho appamatto ātāpī pahitatto viharanto nacirasseva—yassat...* |  | Rồi Tôn giả Uttiya sống một mình, viễn ly, không phóng dật, nhiệt tâm, kiên định, chẳng bao lâu sau, ngay trong hiện tại, ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.17 — Kinh Bậc Thánh (Ariyasutta) (*Ariyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.17:1.1` | *“Cattārome, bhikkhave, satipaṭṭhānā bhāvitā bahulīkatā ariyā niyyānikā niyyanti takkarassa s...* |  | “Này các Tỷ-kheo, bốn niệm xứ này, khi được tu tập và làm cho sung mãn, có tính Thánh thiện và dẫn xuất, dẫn đưa người thự... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.17:1.6` | *dhammesu dhammānupassī viharati ātāpī sampajāno satimā, vineyya loke abhijjhādomanassaṁ.* |  | sống quán pháp trên các pháp, nhiệt tâm, tỉnh giác, chánh niệm, nhiếp phục tham lam và ưu phiền ở đời. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.18 — Kinh Phạm Thiên (Brahmasutta) (*Brahmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.18:1.1` | *Ekaṁ samayaṁ bhagavā uruvelāyaṁ viharati najjā nerañjarāya tīre ajapālanigrodhe paṭhamābhisa...* |  | Một thời, khi mới giác ngộ, Thế Tôn trú tại Uruvelā, trên bờ sông Nerañjarā, dưới gốc Ajapālanigrodha. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.18:1.3` | *“ekāyanvāyaṁ maggo sattānaṁ visuddhiyā sokaparidevānaṁ samatikkamāya dukkhadomanassānaṁ atth...* |  | “Đây là con đường độc nhất để thanh tịnh chúng sinh, để vượt qua sầu bi, để chấm dứt khổ ưu, để chứng đạt chánh lý, để chứ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.18:2.2` | *Kāye vā bhikkhu kāyānupassī vihareyya ātāpī sampajāno satimā, vineyya loke abhijjhādomanassaṁ;* |  | Hoặc vị Tỷ-kheo nên sống quán thân trên thân, nhiệt tâm, tỉnh giác, chánh niệm, nhiếp phục tham lam và ưu phiền ở đời; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.18:6.1` | *“Ekāyanaṁ jātikhayantadassī,* |  | “Bậc thấy chỗ đoạn tận của sinh, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.19 — Kinh Sedaka (Sedakasutta) (*Sedakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.19:1.1` | *Ekaṁ samayaṁ bhagavā sumbhesu viharati sedakaṁ nāma sumbhānaṁ nigamo.* |  | Một thời, Thế Tôn trú giữa người Sumbhā, tại một thị trấn của người Sumbhā tên là Sedaka. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.19:1.3` | *“bhūtapubbaṁ, bhikkhave, caṇḍālavaṁsiko caṇḍālavaṁsaṁ ussāpetvā medakathālikaṁ antevāsiṁ āma...* |  | “Thuở xưa, này các Tỷ-kheo, một người biểu diễn xiếc tre thuộc dòng caṇḍāla, sau khi dựng lên cây tre biểu diễn, đã gọi ng... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.19:1.8` | *Evaṁ mayaṁ aññamaññaṁ guttā aññamaññaṁ rakkhitā sippāni ceva dassessāma, lābhañca lacchāma, ...* |  | Như vậy, nhờ giữ gìn cho nhau và bảo hộ lẫn nhau, thầy trò ta sẽ trình diễn các tiết mục, thu được lợi lộc và xuống khỏi c... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.19:2.2` | *Attānaṁ, bhikkhave, rakkhissāmīti satipaṭṭhānaṁ sevitabbaṁ;* |  | Này các Tỷ-kheo, với tâm niệm ‘Ta sẽ bảo hộ chính mình’, niệm xứ cần phải được thực hành; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.19:3.3` | *evaṁ kho, bhikkhave, attānaṁ rakkhanto paraṁ rakkhati.* |  | như vậy đó, này các Tỷ-kheo, khi bảo hộ chính mình là bảo hộ người khác. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.20 — Kinh Mỹ Nhân Trong Xứ (Janapadakalyāṇīsutta) (*Janapadakalyāṇīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.20:2.2` | *‘Sā kho panassa janapadakalyāṇī paramapāsāvinī nacce, paramapāsāvinī gīte.* |  | Và giả sử mỹ nhân trong xứ ấy cực kỳ quyến rũ trong điệu múa, cực kỳ quyến rũ trong lời ca. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.20:2.6` | *‘ayaṁ te, ambho purisa, samatittiko telapatto antarena ca mahāsamajjaṁ antarena ca janapadak...* |  | ‘Này ông kia, đây là bát dầu đầy bằng miệng; ông phải bưng nó đi qua khoảng giữa đám đông lớn và mỹ nhân trong xứ. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.20:2.10` | *api nu so puriso amuṁ telapattaṁ amanasikaritvā bahiddhā pamādaṁ āhareyyā”ti?* |  | Phải chăng người ấy có thể không tác ý đến bát dầu kia mà phóng dật hướng ra bên ngoài?” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.20:3.5` | *‘kāyagatā sati no bhāvitā bhavissati bahulīkatā yānīkatā vatthukatā anuṭṭhitā paricitā susam...* | Thân hành niệm của chúng ta được tu tập... | ‘Thân hành niệm sẽ được chúng ta tu tập, làm cho sung mãn, làm thành cỗ xe, làm thành nền tảng, kiên trì an trú, tích tập ... | G1-01 REJECTED. |
| `sn47.20:4.2` | *Cundo celañca bāhiyo;* |  | Cunda, Ukkacelā cùng Bāhiya; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.21 — Kinh Giới (Sīlasutta) (*Sīlasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.21:0.2` | *3. Sīlaṭṭhitivagga* |  | 3. Phẩm Giới Trụ | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.21:1.2` | *ekaṁ samayaṁ āyasmā ca ānando āyasmā ca bhaddo pāṭaliputte viharanti kukkuṭārāme.* |  | Một thời, Tôn giả Ānanda và Tôn giả Bhadda trú tại Pāṭaliputta, trong vườn Kukkuṭārāma. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.21:1.4` | *Sammodanīyaṁ kathaṁ sāraṇīyaṁ vītisāretvā ekamantaṁ nisīdi. Ekamantaṁ nisinno kho āyasmā bha...* |  | Sau khi trao đổi những lời chào hỏi thân hữu, đáng ghi nhớ, Tôn giả ngồi xuống một bên. Ngồi xuống một bên, Tôn giả Bhadda... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.21:2.2` | *Bhaddako kho te, āvuso bhadda, ummaṅgo, bhaddakaṁ paṭibhānaṁ, kalyāṇī paripucchā.* |  | Tốt lành thay, này Hiền giả Bhadda, là sự thấu suốt của Hiền giả; tốt lành thay là sự biện tài; tốt đẹp thay là câu hỏi. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.21:2.6` | *“Yānimāni, āvuso bhadda, kusalāni sīlāni vuttāni bhagavatā, imāni kusalāni sīlāni yāvadeva c...* |  | “Này Hiền giả Bhadda, những thiện giới nào được Thế Tôn thuyết ra, những thiện giới ấy được Thế Tôn thuyết ra chỉ nhằm mục... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.21:3.2` | *Idhāvuso, bhikkhu kāye kāyānupassī viharati ātāpī sampajāno satimā, vineyya loke abhijjhādom...* |  | Ở đây, này Hiền giả, vị Tỷ-kheo sống quán thân trên thân, nhiệt tâm, tỉnh giác, chánh niệm, nhiếp phục tham lam và ưu phiề... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.22 — Kinh Trường Trụ (Ciraṭṭhitisutta) (*Ciraṭṭhitisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.22:0.3` | *Ciraṭṭhitisutta* |  | Kinh Trường Trụ (Ciraṭṭhitisutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.22:1.1` | *Taṁyeva nidānaṁ.* |  | Cùng một nhân duyên ấy. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.22:1.3` | *“ko nu kho, āvuso ānanda, hetu, ko paccayo yena tathāgate parinibbute saddhammo na ciraṭṭhit...* |  | “Do nhân gì, do duyên gì, này Hiền giả Ānanda, mà sau khi Như Lai nhập Niết-bàn, Chánh pháp không trường trụ? | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.23 — Kinh Suy Giảm (Parihānasutta) (*Parihānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.23:0.3` | *Parihānasutta* |  | Kinh Suy Giảm (Parihānasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.23:1.1` | *Ekaṁ samayaṁ āyasmā ca ānando āyasmā ca bhaddo pāṭaliputte viharanti kukkuṭārāme.* |  | Một thời, Tôn giả Ānanda và Tôn giả Bhadda trú tại Pāṭaliputta, trong vườn Kukkuṭārāma. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.23:1.5` | *Ko nu kho, āvuso ānanda, hetu, ko paccayo yena saddhammaaparihānaṁ hotī”ti?* |  | Do nhân gì, do duyên gì, này Hiền giả Ānanda, khiến Chánh pháp không bị suy giảm?” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.23:2.5` | *Ko panāvuso ānanda, hetu, ko paccayo yena saddhammaaparihānaṁ hotī’”ti?* | bản tham khảo lược toàn văn bằng dấu '…' | Còn do nhân gì, do duyên gì, này Hiền giả Ānanda, khiến Chánh pháp không bị suy giảm?’ có phải vậy không?” | R1-01 MODIFIED. |

### SN 47.24 — Kinh Thanh Tịnh (Suddhasutta) (*Suddhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.24:0.3` | *Suddhasutta* | Suddhasutta | Kinh Thanh Tịnh (Suddhasutta) | R1-06 REJECTED (khóa cứng phase4_19_headers.json). |
| `sn47.24:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên tại Xá-vệ. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.25 — Kinh Một Vị Bà-la-môn Nọ (Aññatarabrāhmaṇasutta) (*Aññatarabrāhmaṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.25:0.3` | *Aññatarabrāhmaṇasutta* |  | Kinh Một Vị Bà-la-môn Nọ (Aññatarabrāhmaṇasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.25:1.2` | *ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati jetavane anāthapiṇḍikassa ārāme.* |  | Một thời, Thế Tôn trú tại Xá-vệ, ở Kỳ Viên, khu vườn của ông Anāthapiṇḍika. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.25:1.4` | *Sammodanīyaṁ kathaṁ sāraṇīyaṁ vītisāretvā ekamantaṁ nisīdi. Ekamantaṁ nisinno kho so brāhmaṇ...* |  | Sau khi trao đổi những lời chào hỏi thân hữu, đáng ghi nhớ, vị ấy ngồi xuống một bên. Ngồi xuống một bên, vị Bà-la-môn ấy ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.25:2.1` | *“Catunnaṁ kho, brāhmaṇa, satipaṭṭhānānaṁ abhāvitattā abahulīkatattā tathāgate parinibbute sa...* |  | “Này Bà-la-môn, do không tu tập, không làm cho sung mãn bốn niệm xứ nên sau khi Như Lai nhập Niết-bàn, Chánh pháp không tr... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.25:4.3` | *upāsakaṁ maṁ bhavaṁ gotamo dhāretu ajjatagge pāṇupetaṁ saraṇaṁ gatan”ti.* | lược upāsakaṁ; diff_notes cũ trích TM 'đã quy y từ hôm nay' | Mong Tôn giả Gotama nhận tôi làm người cư sĩ, quy y từ hôm nay cho đến trọn đời.” | R1-04 ACCEPTED. |

### SN 47.26 — Kinh Một Phần (Padesasutta) (*Padesasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.26:0.2` | *3. Sīlaṭṭhitivagga* |  | 3. Phẩm Giới Trụ | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.26:1.1` | *Ekaṁ samayaṁ āyasmā ca sāriputto āyasmā ca mahāmoggallāno āyasmā ca anuruddho sākete viharan...* |  | Một thời, Tôn giả Xá-lợi-phất, Tôn giả Đại Mục-kiền-liên và Tôn giả Anuruddha trú tại Sāketa, trong rừng Kaṇḍakīvana. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.26:1.4` | *“‘sekho, sekho’ti, āvuso anuruddha, vuccati.* |  | “‘Hữu học, hữu học’, này Hiền giả Anuruddha, người ta nói như vậy. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.26:2.2` | *Idhāvuso, bhikkhu kāye kāyānupassī viharati ātāpī sampajāno satimā, vineyya loke abhijjhādom...* |  | Ở đây, này Hiền giả, vị Tỷ-kheo sống quán thân trên thân, nhiệt tâm, tỉnh giác, chánh niệm, nhiếp phục tham lam và ưu phiề... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.27 — Kinh Toàn Phần (Samattasutta) (*Samattasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.27:0.3` | *Samattasutta* |  | Kinh Toàn Phần (Samattasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.27:1.2` | *Ekamantaṁ nisinno kho āyasmā sāriputto āyasmantaṁ anuruddhaṁ etadavoca:* |  | Ngồi xuống một bên, Tôn giả Xá-lợi-phất nói với Tôn giả Anuruddha: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.27:2.6` | *Imesaṁ kho, āvuso, catunnaṁ satipaṭṭhānānaṁ samattaṁ bhāvitattā asekho hotī”ti.* |  | Này Hiền giả, do đã tu tập bốn niệm xứ này toàn phần nên là bậc vô học.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.28 — Kinh Thế Gian (Lokasutta) (*Lokasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.28:1.2` | *Ekamantaṁ nisinno kho āyasmā sāriputto āyasmantaṁ anuruddhaṁ etadavoca:* |  | Ngồi xuống một bên, Tôn giả Xá-lợi-phất nói với Tôn giả Anuruddha: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.28:1.3` | *“katamesaṁ, āvuso anuruddha, dhammānaṁ bhāvitattā bahulīkatattā mahābhiññataṁ patto”ti?* |  | “Này Hiền giả Anuruddha, do đã tu tập và làm cho sung mãn những pháp nào mà Hiền giả đã đạt đến đại thắng trí?” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.28:2.2` | *Idhāhaṁ, āvuso, kāye kāyānupassī viharāmi ātāpī sampajāno satimā, vineyya loke abhijjhādoman...* |  | Ở đây, này Hiền giả, tôi sống quán thân trên thân, nhiệt tâm, tỉnh giác, chánh niệm, nhiếp phục tham lam và ưu phiền ở đời; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.28:2.7` | *Imesañca panāhaṁ, āvuso, catunnaṁ satipaṭṭhānānaṁ bhāvitattā bahulīkatattā sahassaṁ lokaṁ ab...* |  | Và này Hiền giả, do đã tu tập và làm cho sung mãn bốn niệm xứ này mà tôi thắng tri một ngàn thế giới.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.29 — Kinh Sirivaḍḍha (Sirivaḍḍhasutta) (*Sirivaḍḍhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.29:1.1` | *Ekaṁ samayaṁ āyasmā ānando rājagahe viharati veḷuvane kalandakanivāpe.* |  | Một thời, Tôn giả Ānanda trú tại thành Vương Xá, ở rừng trúc Veḷuvana, chỗ nuôi sóc Kalandakanivāpa. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.29:1.2` | *Tena kho pana samayena sirivaḍḍho gahapati ābādhiko hoti dukkhito bāḷhagilāno.* |  | Vào lúc bấy giờ, gia chủ Sirivaḍḍha bị bệnh, đau đớn, lâm trọng bệnh. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.29:1.10` | *“sirivaḍḍho, bhante, gahapati ābādhiko dukkhito bāḷhagilāno, so āyasmato ānandassa pāde sira...* |  | “Bạch Tôn giả, gia chủ Sirivaḍḍha bị bệnh, đau đớn, lâm trọng bệnh; ông ấy cúi đầu đảnh lễ dưới chân Tôn giả Ānanda. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.29:2.1` | *Atha kho āyasmā ānando pubbaṇhasamayaṁ nivāsetvā pattacīvaramādāya yena sirivaḍḍhassa gahapa...* |  | Rồi vào buổi sáng, Tôn giả Ānanda đắp y, cầm bình bát và y, đi đến nhà của gia chủ Sirivaḍḍha; khi đến nơi, Tôn giả ngồi x... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.29:4.1` | *“Yeme, bhante, bhagavatā cattāro satipaṭṭhānā desitā saṁvijjanti, te dhammā mayi, ahañca tes...* |  | “Bạch Tôn giả, bốn niệm xứ nào đã được Thế Tôn thuyết giảng, các pháp ấy đều hiện có nơi con, và con cũng được thấy ở tron... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.29:4.8` | *Anāgāmiphalaṁ tayā, gahapati, byākatan”ti.* |  | Này gia chủ, ông đã tuyên bố quả Bất hoàn.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.30 — Kinh Mānadinna (Mānadinnasutta) (*Mānadinnasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.30:1.2` | *Tena kho pana samayena mānadinno gahapati ābādhiko hoti dukkhito bāḷhagilāno.* |  | Vào lúc bấy giờ, gia chủ Mānadinna bị bệnh, đau đớn, lâm trọng bệnh. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.30:1.4` | *“ehi tvaṁ, ambho purisa …pe…* |  | “Này ông …” … | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.30:1.13` | *Dasamaṁ.* |  | Bài thứ mười. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.30:1.14` | *Sīlaṭṭhitivaggo tatiyo.* |  | Phẩm Giới Trụ là phẩm thứ ba. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.31 — Kinh Chưa Từng Được Nghe (Ananussutasutta) (*Ananussutasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.31:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên tại Xá-vệ. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.31:1.2` | *“‘Ayaṁ kāye kāyānupassanā’ti me, bhikkhave, pubbe ananussutesu dhammesu cakkhuṁ udapādi, ñāṇ...* |  | “‘Đây là sự quán thân trên thân’, này các Tỷ-kheo, nơi Ta, đối với các pháp từ trước chưa từng được nghe, nhãn sinh, trí s... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.31:1.4` | *bhāvitā’ti me, bhikkhave, pubbe ananussutesu dhammesu cakkhuṁ udapādi, ñāṇaṁ udapādi, paññā ...* |  | ‘Và sự quán thân trên thân ấy đã được tu tập’, này các Tỷ-kheo, nơi Ta, đối với các pháp từ trước chưa từng được nghe, nhã... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.31:2.1` | *‘Ayaṁ vedanāsu vedanānupassanā’ti me, bhikkhave, pubbe ananussutesu dhammesu cakkhuṁ udapādi...* |  | ‘Đây là sự quán thọ trên các cảm thọ’, này các Tỷ-kheo, nơi Ta, đối với các pháp từ trước chưa từng được nghe, nhãn sinh, ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.31:4.2` | *‘Sā kho panāyaṁ dhammesu dhammānupassanā bhāvetabbā’ti me, bhikkhave …pe…* |  | ‘Và sự quán pháp trên các pháp ấy cần phải được tu tập’, này các Tỷ-kheo, nơi Ta … | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.32 — Kinh Ly Tham (Virāgasutta) (*Virāgasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.32:1.1` | *“Cattārome, bhikkhave, satipaṭṭhānā bhāvitā bahulīkatā ekantanibbidāya virāgāya nirodhāya up...* |  | “Này các Tỷ-kheo, bốn niệm xứ này, khi được tu tập, được làm cho sung mãn, đưa đến nhất hướng nhàm chán, ly tham, đoạn diệ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.32:2.5` | *dhammesu dhammānupassī viharati ātāpī sampajāno satimā, vineyya loke abhijjhādomanassaṁ.* |  | sống quán pháp trên các pháp, nhiệt tâm, tỉnh giác, chánh niệm, chế ngự tham lam và ưu phiền ở đời. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.33 — Kinh Bỏ Lỡ (Viraddhasutta) (*Viraddhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.33:1.1` | *“Yesaṁ kesañci, bhikkhave, cattāro satipaṭṭhānā viraddhā, viraddho tesaṁ ariyo maggo sammā d...* |  | “Này các Tỷ-kheo, bất kỳ ai bỏ lỡ bốn niệm xứ, họ cũng bỏ lỡ Thánh đạo đưa đến sự đoạn tận khổ đau một cách chân chánh. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.34 — Kinh Đã Tu Tập (Bhāvitasutta) (*Bhāvitasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.34:1.1` | *“Cattārome, bhikkhave, satipaṭṭhānā bhāvitā bahulīkatā apārā pāraṁ gamanāya saṁvattanti.* |  | “Này các Tỷ-kheo, bốn niệm xứ này, khi được tu tập, được làm cho sung mãn, đưa đến việc đi từ bờ bên này sang bờ bên kia. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.35 — Kinh Chánh Niệm (Satisutta) (*Satisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.35:3.2` | *Idha, bhikkhave, bhikkhuno viditā vedanā uppajjanti, viditā upaṭṭhahanti, viditā abbhatthaṁ ...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo biết rõ các cảm thọ khi sinh khởi, biết rõ khi hiện diện, biết rõ khi biến mất. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.35:3.3` | *Viditā vitakkā uppajjanti, viditā upaṭṭhahanti, viditā abbhatthaṁ gacchanti.* | (bỏ sót hoàn toàn đoạn vitakkā) | Vị ấy biết rõ các tầm khi sinh khởi, biết rõ khi hiện diện, biết rõ khi biến mất. | R1-01 ACCEPTED; đồng bộ với dn33:1.11.41, mn19, mn20. |

### SN 47.36 — Kinh Chánh Trí (Aññāsutta) (*Aññāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.36:1.9` | *diṭṭheva dhamme aññā, sati vā upādisese anāgāmitā”ti.* | TM cũ: 'Bất Lai'; T1: 'Chánh trí ngay trong hiện tại...' | chánh trí ngay trong hiện tại, hoặc nếu còn dư y thì chứng quả Bất hoàn.” | R1-02 MODIFIED; liền mạch sau dấu '—' từ 1.8 và đồng bộ sn46.57:2.1/2.2/2.5. |

### SN 47.37 — Kinh Ước Muốn (Chandasutta) (*Chandasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.37:1.4` | *Tassa kāye kāyānupassino viharato yo kāyasmiṁ chando so pahīyati.* |  | Khi vị ấy sống quán thân trên thân, ước muốn nào đối với thân thì ước muốn ấy được đoạn trừ. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.38 — Kinh Liễu Tri (Pariññātasutta) (*Pariññātasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.38:2.1` | *Vedanāsu vedanānupassī viharati ātāpī sampajāno satimā, vineyya loke abhijjhādomanassaṁ.* |  | Vị ấy sống quán thọ trên các cảm thọ, nhiệt tâm, tỉnh giác, chánh niệm, chế ngự tham lam và ưu phiền ở đời. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.39 — Kinh Tu Tập (Bhāvanāsutta) (*Bhāvanāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.39:1.3` | *Katamā, bhikkhave, catunnaṁ satipaṭṭhānānaṁ bhāvanā?* | T1: 'Và này các Tỷ-kheo, thế nào là sự tu tập bốn niệm xứ?' | Này các Tỷ-kheo, thế nào là sự tu tập bốn niệm xứ? | R1-03 ACCEPTED; nguyên bản Pāli không có 'ca'. |
| `sn47.39:1.8` | *Ayaṁ kho, bhikkhave, catunnaṁ satipaṭṭhānānaṁ bhāvanā”ti.* |  | Này các Tỷ-kheo, đây là sự tu tập bốn niệm xứ.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.40 — Kinh Phân Tích (Vibhaṅgasutta) (*Vibhaṅgasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.40:0.3` | *Vibhaṅgasutta* |  | Kinh Phân Tích (Vibhaṅgasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.40:1.1` | *“Satipaṭṭhānañca vo, bhikkhave, desessāmi satipaṭṭhānabhāvanañca satipaṭṭhānabhāvanāgāminiñc...* |  | “Này các Tỷ-kheo, Ta sẽ thuyết cho các ông về niệm xứ, sự tu tập niệm xứ, và đạo lộ đưa đến sự tu tập niệm xứ. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.40:2.2` | *Idha, bhikkhave, bhikkhu samudayadhammānupassī kāyasmiṁ viharati, vayadhammānupassī kāyasmiṁ...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo sống quán tính sinh khởi trên thân, sống quán tính hoại diệt trên thân, sống quán tính ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.40:3.3` | *sammādiṭṭhi, sammāsaṅkappo, sammāvācā, sammākammanto, sammāājīvo, sammāvāyāmo, sammāsati, sa...* |  | chánh kiến, chánh tư duy, chánh ngữ, chánh nghiệp, chánh mạng, chánh tinh tấn, chánh niệm, chánh định. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.40:4.0` | *Tassuddānaṁ* |  | Kệ tóm tắt phẩm này: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.41 — Kinh Bất Tử (Amatasutta) (*Amatasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.41:1.3` | *Mā vo amataṁ panassa.* |  | Chớ để bất tử mất đi nơi các ông. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.41:1.11` | *Paṭhamaṁ.* |  | Kinh thứ nhất. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.42 — Kinh Tập Khởi (Samudayasutta) (*Samudayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.42:1.2` | *Taṁ suṇātha.* | Hãy lắng nghe. | Hãy lắng nghe điều đó. | R1-02 ACCEPTED; bổ sung tân ngữ chỉ thị 'Taṁ' theo MS Pāli. |
| `sn47.42:1.4` | *Āhārasamudayā kāyassa samudayo;* |  | Do thức ăn tập khởi nên thân tập khởi; | Dịch āhāra là 'thức ăn' theo truyền thống pháp số Nikāya của cố HT. Thích Minh Châu (chỉ bốn loại thức ăn duy trì hữu tình: đoàn thực, xúc thực, tư niệm thực, thức thực; không chỉ riêng vật thực thô). |
| `sn47.42:1.10` | *Manasikārasamudayā dhammānaṁ samudayo;* |  | Do tác ý tập khởi nên các pháp tập khởi; | Khóa cứng manasikāra = 'tác ý' theo Từ điển chuẩn v1.1.0-LOCKED, phân biệt rõ với anussati = 'tùy niệm'. |
| `sn47.42:1.11` | *manasikāranirodhā dhammānaṁ atthaṅgamo”ti.* |  | do tác ý đoạn diệt nên các pháp biến mất.” | Bản tham chiếu tiếng Anh (Sujato) dịch nhầm manasikāranirodhā là 'disappears'; nguyên bản MS Pāli dùng nirodhā (đoạn diệt) song song với 1.5, 1.7, 1.9, đối chiếu với atthaṅgamo (biến mất). Bản dịch Việt giữ chuẩn 'đoạn diệt ... biến mất'. |

### SN 47.43 — Kinh Con Đường (Maggasutta) (*Maggasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.43:1.3` | *“ekamidāhaṁ, bhikkhave, samayaṁ uruvelāyaṁ viharāmi najjā nerañjarāya tīre ajapālanigrodhe p...* |  | “Này các Tỷ-kheo, một thuở nọ, khi mới giác ngộ, Ta trú tại Uruvelā, bên bờ sông Nerañjarā, dưới gốc cây đa của người chăn... | Giữ nguyên dấu phụ Pāli cho 'Uruvelā' và 'Nerañjarā' theo quy định danh từ riêng v1.1.0-LOCKED; 'ajapālanigrodhe' dịch sát nghĩa là 'dưới gốc cây đa của người chăn dê'; 'paṭhamābhisambuddho' dịch là 'khi mới giác ngộ'. |
| `sn47.43:1.5` | *‘ekāyanvāyaṁ maggo sattānaṁ visuddhiyā sokaparidevānaṁ samatikkamāya dukkhadomanassānaṁ atth...* |  | ‘Đây là con đường độc nhất để thanh tịnh chúng sinh, để vượt qua sầu bi, để chấm dứt khổ ưu, để chứng đạt chánh lý, để chứ... | Giữ công thức chuẩn 'Đây là con đường độc nhất ...' (ekāyano maggo), dùng chính tả 'chúng sinh' (cấm dạng cũ của 'sinh'), 'Niết-bàn' có gạch nối, và giữ dấu gạch ngang dài theo MS Pāli sau 'tức là—' (tương tự tại 2.6, 3.4, 4.6). |
| `sn47.43:3.1` | *Atha kho, bhikkhave, brahmā sahampati mama cetasā cetoparivitakkamaññāya—seyyathāpi nāma bal...* | một người lực sĩ ... cũng vậy, vị ấy biến mất... | Này các Tỷ-kheo, rồi Phạm thiên Sahampati dùng tâm biết được ý nghĩ trong tâm Ta—cũng như một lực sĩ duỗi cánh tay đang co... | R1-07 ACCEPTED; mạch văn sáng, giữ nguyên 2 dấu '—' và trật tự co/duỗi MS. |
| `sn47.43:3.3` | *‘evametaṁ, bhagavā, evametaṁ, sugata.* |  | ‘Thật đúng như vậy, bạch Thế Tôn! Thật đúng như vậy, bạch Thiện Thệ! | TM kế thừa dùng ngoặc kép mở '“'; hiệu đính sang ngoặc đơn mở '‘' đúng cấp lồng ngoặc trong lời kể cấp 1 của Thế Tôn (khớp MS Pāli và đóng '’' tại sn47.43:4.6). |
| `sn47.43:6.4` | *Tarissanti ye ca taranti oghan’”ti.* |  | Sẽ vượt qua, và đang vượt qua bộc lưu.’” | Bản tham chiếu tiếng Anh (Sujato) bỏ sót từ 'oghaṁ' (oghan’”ti = bộc lưu); bản dịch Việt khôi phục đầy đủ 'bộc lưu' theo MS Pāli và đồng bộ cụm 'đường độc nhất' với TM tại 6.2. |

### SN 47.44 — Kinh Chánh Niệm (Satisutta) (*Satisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.44:1.4` | *Idha, bhikkhave, bhikkhu kāye kāyānupassī viharati ātāpī sampajāno satimā, vineyya loke abhi...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo sống quán thân trên thân, nhiệt tâm, tỉnh giác, chánh niệm, nhiếp phục tham lam và ưu p... | Thống nhất toàn lô công thức 'vineyya loke abhijjhādomanassaṁ' thành 'nhiếp phục tham lam và ưu phiền ở đời' (áp dụng cho sn47.44:1.4, 1.7; 47.45:2.2, 2.5; 47.48:2.2, 2.5; 47.49:2.2, 2.5; 47.50:2.2, 2.5), khắc phục sự pha trộn 'chế ngự'/'nhiếp phục' trong TM và sửa lỗi TM dùng 'tham ái và ưu bi' (nhầm abhijjhā với taṇhā, domanassa với soka/parideva). |

### SN 47.46 — Kinh Thu Thúc Giới Bổn (Pātimokkhasaṁvarasutta) (*Pātimokkhasaṁvarasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.46:1.1` | *Atha kho aññataro bhikkhu yena bhagavā tenupasaṅkami …pe… ekamantaṁ nisinno kho so bhikkhu b...* | T1: 'chỗ Thế Tôn ở …v.v… ngồi xuống một bên,' | Rồi một vị Tỷ-kheo đi đến chỗ Thế Tôn … Ngồi xuống một bên, vị Tỷ-kheo ấy bạch Thế Tôn: | R1-04 ACCEPTED; đồng bộ '…' và ngắt câu với sn47.47:1.1. |
| `sn47.46:2.4` | *Idha tvaṁ, bhikkhu, pātimokkhasaṁvarasaṁvuto viharāhi ācāragocarasampanno aṇumattesu vajjesu...* |  | Ở đây, này Tỷ-kheo, ông hãy sống thu thúc với sự thu thúc trong giới bổn Pātimokkha, đầy đủ uy nghi và hành xứ, thấy sự ng... | Giữ nguyên thuật ngữ giới luật 'Pātimokkha' (đủ dấu phụ) khi dịch 'giới bổn Pātimokkha'; 'ācāragocarasampanno' dịch sát nghĩa kinh điển 'đầy đủ uy nghi và hành xứ'. |
| `sn47.46:3.7` | *Atha kho so bhikkhu bhagavato bhāsitaṁ abhinanditvā anumoditvā uṭṭhāyāsanā bhagavantaṁ abhiv...* | T1: 'đi nhiễu phía bên hữu Ngài rồi ra đi.' | Rồi vị Tỷ-kheo ấy hoan hỷ và tùy hỷ lời Thế Tôn nói, từ chỗ ngồi đứng dậy, đảnh lễ Thế Tôn, đi nhiễu quanh Ngài theo chiều... | R1-05 ACCEPTED; diễn đạt chuẩn xác padakkhiṇaṁ katvā. |
| `sn47.46:4.1` | *Atha kho so bhikkhu eko vūpakaṭṭho appamatto ātāpī pahitatto viharanto nacirasseva—yassatthā...* | T1 giữ trật tự OV Pāli gây ngắt nhịp sau 'chẳng bao lâu—' | Rồi vị Tỷ-kheo ấy, sống một mình, viễn ly, không phóng dật, nhiệt tâm, kiên quyết, chẳng bao lâu, ngay trong hiện tại tự m... | R1-06 MODIFIED; tự nhiên và trung thành MS Pāli. |

### SN 47.47 — Kinh Ác Hạnh (Duccaritasutta) (*Duccaritasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.47:1.2` | *“sādhu me, bhante, bhagavā saṅkhittena dhammaṁ desetu, yamahaṁ bhagavato dhammaṁ sutvā eko v...* |  | “Lành thay, bạch Thế Tôn, xin Thế Tôn thuyết pháp ngắn gọn cho con, để sau khi nghe pháp của Thế Tôn, con có thể sống một ... | Thống nhất dịch 'pahitatto' là 'kiên quyết' (khớp sn47.46:4.1), điều chỉnh TM tại sn47.47:1.2 vốn dùng 'kiên định'. |
| `sn47.47:1.5` | *Idha tvaṁ, bhikkhu, kāyaduccaritaṁ pahāya kāyasucaritaṁ bhāvessasi.* |  | Ở đây, này Tỷ-kheo, từ bỏ thân ác hạnh, ông hãy tu tập thân thiện hạnh. | Bản tiếng Anh (Sujato) gộp cả ba câu thân/khẩu/ý ác hạnh vào sn47.47:1.5 và bỏ trống 1.6, 1.7; bản dịch tách đủ 3 phân đoạn 1–1 đúng MS Pāli. |

### SN 47.48 — Kinh Bạn Hữu (Mittasutta) (*Mittasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.48:1.1` | *“Ye, bhikkhave, anukampeyyātha, ye ca kho sotabbaṁ maññeyyuṁ mittā vā amaccā vā ñātī vā sālo...* |  | “Này các Tỷ-kheo, những ai mà các ông thương tưởng, và những ai nghĩ rằng nên lắng nghe các ông, dù là bạn bè hay thân hữu... | Dịch 'amaccā' là 'thân hữu', giữ đúng ba sắc thái động từ nhân quả khả năng bị động 'khích lệ, an lập và an trú' (samādapetabbā nivesetabbā patiṭṭhāpetabbā). Không chèn thêm dấu gạch ngang dài không có trong MS Pāli. |
| `sn47.48:2.1` | *Katamesaṁ, catunnaṁ?* |  | Trong bốn niệm xứ nào? | Dịch sát sở hữu cách 'Trong bốn niệm xứ nào?' theo ngữ pháp nối tiếp 'catunnaṁ satipaṭṭhānānaṁ' ở 1.1. |

### SN 47.49 — Kinh Cảm Thọ (Vedanāsutta) (*Vedanāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.49:1.3` | *Sukhā vedanā, dukkhā vedanā, adukkhamasukhā vedanā—* |  | Lạc thọ, khổ thọ, bất khổ bất lạc thọ— | Giữ dấu gạch ngang dài cuối phân đoạn đúng MS Pāli để nối trực tiếp với mệnh đề kết luận tại 1.4 (tương tự sn47.50:1.3). |

### SN 47.50 — Kinh Lậu Hoặc (Āsavasutta) (*Āsavasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.50:3.1` | *Amataṁ samudayo maggo,* |  | Bất Tử, Tập Khởi, Con Đường, | Dịch kệ tóm tắt (uddāna) thống nhất hoàn toàn với khóa tiêu đề chuẩn của 10 kinh SN 47.41–47.50 trong Phẩm 5 Bất Tử (Amatavagga). |

### SN 47.51–62 — Mười Hai Kinh Sông Hằng (Gaṅgānadīādisuttadvādasaka) (*Gaṅgānadīādisuttadvādasaka*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.51-62:1.2` | *evameva kho, bhikkhave, bhikkhu cattāro satipaṭṭhāne bhāvento cattāro satipaṭṭhāne bahulīkar...* |  | cũng vậy, này các Tỷ-kheo, vị Tỷ-kheo tu tập bốn niệm xứ, làm cho sung mãn bốn niệm xứ, thì thiên về Niết-bàn, hướng về Ni... | Bản HTMC lược mất cả ‘tu tập bốn niệm xứ, làm cho sung mãn bốn niệm xứ’ lẫn hai vế ‘thiên về Niết-bàn, hướng về Niết-bàn’. Bản dịch khôi phục đầy đủ song song với mẫu sn46.77-88:1.2 và TM 1.1. |
| `sn47.51-62:2.2` | *Idha, bhikkhave, bhikkhu kāye kāyānupassī viharati ātāpī sampajāno satimā, vineyya loke abhi...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo sống quán thân trên thân, nhiệt tâm, tỉnh giác, chánh niệm, chế ngự tham lam và ưu phiề... | Đồng nhất cụm ‘vineyya loke abhijjhādomanassaṁ’ ở cả 2.2 và 2.5 thành ‘chế ngự tham lam và ưu phiền ở đời’ theo TM 2.2 (thay vì lệch thành ‘tham ái và ưu bi’ ở TM 2.5) nhằm phân biệt rõ abhijjhā với taṇhā (khát ái). Chữ thường đầu câu ở 2.5 khớp khuôn đoạn văn nối liền của html_tpl.json. |
| `sn47.51-62:2.3` | *vedanāsu …pe…* |  | sống quán thọ trên các thọ … | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.51-62:3.1` | *Cha pācīnato ninnā,* |  | Sáu kinh thiên về phương Đông, | Bản HTMC gom cả bài kệ tóm tắt (uddāna) thành một câu văn xuôi trong ngoặc đơn và ghi lỗi chữ cái đầu ở từ ‘Đông’. Bản dịch khôi phục đúng cấu trúc 4 câu kệ và số đếm dvādasa = 12 (hai nhóm sáu kinh). |

### SN 47.63–72 — Các Kinh Như Lai (Tathāgatādisutta) (*Tathāgatādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.63-72:1.1` | *“Yāvatā, bhikkhave, sattā apadā vā dvipadā vā catuppadā vā bahuppadā vā”ti* |  | “Này các Tỷ-kheo, phàm có bao nhiêu chúng sinh, dù không chân, hai chân, bốn chân hay nhiều chân” | Bản HTMC bỏ hẳn câu mở đầu trích dẫn này (chỉ liệt kê tên 10 kinh). Bản dịch khôi phục sát nguyên văn Pāli, dùng chính tả chuẩn ‘chúng sinh’, tách riêng chỉ dẫn ‘(Cần triển khai đầy đủ.)’ ở 1.2 tương ứng vitthāretabbaṁ. |
| `sn47.63-72:2.2` | *mūlaṁ sāro ca vassikaṁ;* |  | Rễ Cây, Lõi Gỗ và Hoa Nhài; | HTMC dịch vassikaṁ là ‘Hoa Mưa’ kèm phương ngữ cũ cho từ ‘sinh’, còn TM và sn46.89-98 dịch chuẩn thực vật học là ‘Hoa Nhài’ (loài hoa nhài/mạt-lỵ nở mùa mưa). Chọn ‘Hoa Nhài’ thống nhất toàn bộ kho TM; giữ đủ 10 bài (dasamaṁ = thứ mười). |

### SN 47.73–84 — Các Kinh Sức Lực (Balādisutta) (*Balādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.73-84:1.1` | *“Seyyathāpi, bhikkhave, ye keci balakaraṇīyā kammantā karīyantī”ti* |  | “Ví như, này các Tỷ-kheo, phàm có những công việc cần sức lực nào được làm” | Bản HTMC bỏ sót câu mở đầu và dòng kết phẩm (1.3). Khôi phục sát nguyên văn Pāli, khớp mẫu sn46.99-110:1.1. |
| `sn47.73-84:2.1` | *Balaṁ bījañca nāgo ca,* |  | Sức Lực, Hạt Giống và Loài Rồng, | Bản HTMC dịch sai ‘balaṁ’ thành ‘Quả’ (nhầm sang phala), lại sót ‘hai bài Mây Mưa’ (dve meghā) và ‘Thuyền’ (nāvā), làm tụt từ 12 kinh xuống còn 9. Bản dịch khôi phục đủ 12 kinh theo đúng nguyên bản Pāli và TM sn46.99-110. |
| `sn47.73-84:2.2` | *rukkho kumbhena sūkiyā;* |  | Cây, Cái Bình cùng Râu Lúa; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.73-84:2.3` | *Ākāsena ca dve meghā,* |  | Hư Không cùng hai bài Mây, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 47.85–94 — Các Kinh Tầm Cầu (Esanādisutta) (*Esanādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.85-94:1.1` | *“Tisso imā, bhikkhave, esanā.* |  | “Này các Tỷ-kheo, có ba tầm cầu này. | Bản HTMC bỏ hoàn toàn 3 câu kinh mở đầu về ba tầm cầu. Khôi phục sát nguyên văn Pāli theo TM 1.1 và mẫu sn46.111-120:1.1–1.3. |
| `sn47.85-94:2.1` | *Esanā vidhā āsavo,* |  | Tầm Cầu, Tự Mạn, Lậu Hoặc, | Bản HTMC lược mất ‘bhavo’ (Hữu) và gán nhầm chữ ‘tisso’ (ba) sang ‘khila’ thành ‘Ba Chướng Ngại (khila)’. Bản dịch khôi phục chính xác: vidhā = ‘Tự Mạn’ (đồng nhất sn46.111-120:2.1), bhavo = ‘Hữu’, và tisso đi cùng dukkhatā = ‘ba Khổ Tánh’ theo đúng cú pháp Pāli và TM. |
| `sn47.85-94:2.2` | *Bhavo ca dukkhatā tisso;* |  | Hữu và ba Khổ Tính; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.85-94:2.3` | *Khilaṁ malañca nīgho ca,* |  | Hoang Vu, Cấu Uế và Não Hại, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.85-94:2.4` | *Vedanā taṇhā tasināya cāti.* |  | Thọ, Khát Ái và Cơn Khát. | Hai từ cuối ‘taṇhā’ (khát ái) và ‘tasinā’ (cơn khát) cùng quy chiếu về chủ đề thứ 10 của phẩm gồm 10 kinh (SN 47.85–94), giữ sát bản dịch TM và sn46.111-120:2.4. |

### SN 47.95–104 — Các Kinh Thượng Phần Kiết Sử (Uddhambhāgiyādisutta) (*Uddhambhāgiyādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn47.95-104:1.3` | *Rūparāgo, arūparāgo, māno, uddhaccaṁ, avijjā—* |  | Sắc tham, vô sắc tham, mạn, trạo cử, vô minh— | Giữ nguyên dấu gạch ngang dài (—) tương ứng trực tiếp với dấu ‘—’ trong nguyên bản Mahāsaṅgīti Bilara. |
| `sn47.95-104:1.5` | *Imesaṁ kho, bhikkhave, pañcannaṁ uddhambhāgiyānaṁ saṁyojanānaṁ abhiññāya pariññāya parikkhay...* |  | Này các Tỷ-kheo, để thắng tri, để liễu tri, để đoạn tận, để từ bỏ năm thượng phần kiết sử này, bốn niệm xứ cần phải tu tập. | Đồng nhất bốn mục đích tu tập theo sn45.180:1.5 và sn46.130:1.6: abhiññāya (để thắng tri), pariññāya (để liễu tri), parikkhayāya (để đoạn tận), pahānāya (để từ bỏ); riêng HTMC dịch ‘parikkhayāya pahānāya’ thành ‘đoạn diệt, đoạn tận’. |
| `sn47.95-104:2.3` | *vedanāsu …pe…* |  | sống quán thọ trên các thọ … | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn47.95-104:3.1` | *(Yathā maggasaṁyuttaṁ tathā satipaṭṭhānasaṁyuttaṁ vitthāretabbaṁ.)* |  | (Tương Ưng Đạo được triển khai đầy đủ như thế nào thì Tương Ưng Niệm Xứ cũng cần được triển khai đầy đủ như vậy.) | Bản HTMC bỏ sót câu chỉ dẫn triển khai này, câu kết kinh ‘Dasamaṁ.’, kết phẩm ‘Oghavaggo dasamo.’ và câu kết toàn tương ưng ‘Satipaṭṭhānasaṁyuttaṁ tatiyaṁ.’ (4.5). Đã khôi phục đầy đủ song song với sn46.175-184:3.2–3.3. |
| `sn47.95-104:4.3` | *Kāmaguṇā nīvaraṇā,* |  | Dục Lạc và Triền Cái, | Thống nhất kāmaguṇā = ‘Dục trưởng dưỡng’ theo sn45.180:3.3 và sn46.130:2.3 (thay cho ‘Dục Công Đức’ của HTMC); giữ đúng thứ tự gốc ‘oruddhambhāgiyā’ = ‘hạ và thượng phần kiết sử’ (bản HTMC bị đảo ngược thành ‘Thượng, Hạ Phần Kiết Sử’). |

### SN 48.1 — Kinh Thanh Tịnh (Suddhikasutta) (*Suddhikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.1:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên tại Xá-vệ. | Bản HT. Thích Minh Châu ghi 'Tại Sāvatthi …' (thiếu dấu trường âm ī) và gộp câu 1–2; bản dịch tách 1–1 đúng MS Pāli và chuẩn hóa địa danh 'Xá-vệ' theo Hiến pháp v1.1.0-LOCKED. |

### SN 48.2 — Kinh Dự Lưu Thứ Nhất (Paṭhamasotāpannasutta) (*Paṭhamasotāpannasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.2:1.4` | *Yato kho, bhikkhave, ariyasāvako imesaṁ pañcannaṁ indriyānaṁ assādañca ādīnavañca nissaraṇañ...* |  | Khi nào, này các Tỷ-kheo, bậc Thánh đệ tử như thật rõ biết vị ngọt, sự nguy hiểm và sự xuất ly của năm căn này— | Khác biệt bản kinh trọng yếu: bản HT. Thích Minh Châu liệt kê đủ 5 yếu tố ('sự tập khởi, sự chấm dứt, vị ngọt, sự nguy hiểm, sự xuất ly') ở cả SN 48.2 lẫn SN 48.3, trong khi nguyên bản MS Pāli SN 48.2 chỉ có 3 yếu tố (assāda, ādīnava, nissaraṇa); sang SN 48.3 mới thêm 2 yếu tố (samudaya, atthaṅgama). Bản dịch bám đúng 3 yếu tố của MS Pāli. |
| `sn48.2:1.5` | *ayaṁ vuccati, bhikkhave, ariyasāvako sotāpanno avinipātadhammo niyato sambodhiparāyaṇo”ti.* |  | này các Tỷ-kheo, bậc Thánh đệ tử này được gọi là bậc Dự lưu, không còn bị đọa lạc, chắc chắn hướng đến giác ngộ.” | Cập nhật theo T2 (R1-03): ‘niyato sambodhiparāyaṇo’ từ ‘quyết chắc, hướng đến giác ngộ’ → ‘chắc chắn hướng đến giác ngộ’ (áp dụng cả sn48.3:1.5). |

### SN 48.4 — Kinh A-la-hán Thứ Nhất (Paṭhamaarahantasutta) (*Paṭhamaarahantasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.4:1.4` | *Yato kho, bhikkhave, ariyasāvako imesaṁ pañcannaṁ indriyānaṁ assādañca ādīnavañca nissaraṇañ...* |  | Khi nào, này các Tỷ-kheo, bậc Thánh đệ tử sau khi như thật hiểu biết vị ngọt, sự nguy hiểm và sự xuất ly của năm căn này, ... | Tương tự SN 48.2, bản HTMC liệt kê đủ 5 yếu tố trong khi nguyên bản MS Pāli SN 48.4 chỉ có 3 yếu tố (assāda, ādīnava, nissaraṇa), sang SN 48.5 mới có đủ 5 yếu tố. Giữ đúng phân biệt chủ ngữ của MS Pāli: sn48.4:1.4 là 'bậc Thánh đệ tử' (ariyasāvako) còn sn48.4:1.5 và sn48.5:1.4–1.5 là 'vị Tỷ-kheo' (bhikkhu). |
| `sn48.4:1.5` | *ayaṁ vuccati, bhikkhave, bhikkhu arahaṁ khīṇāsavo vusitavā katakaraṇīyo ohitabhāro anuppatta...* |  | này các Tỷ-kheo, vị Tỷ-kheo này được gọi là bậc A-la-hán, các lậu hoặc đã tận diệt, đã sống trọn Phạm hạnh, việc cần làm đ... | HTMC ghi 'vị Thánh đệ tử ấy' (lệch từ bhikkhu), lược nghĩa 'sat' trong anuppattasadattho ('đã đạt được mục đích') và đặt dấu phẩy 'chánh trí, giải thoát'. Bản dịch khôi phục 'vị Tỷ-kheo', 'đã đạt được mục đích chân chánh', 'hữu kiết sử đã đoạn tận hoàn toàn' và cấu trúc công cụ cách 'giải thoát nhờ chánh trí'. Áp dụng thống nhất tại sn48.5:1.5. |

### SN 48.6 — Kinh Sa-môn, Bà-la-môn Thứ Nhất (Paṭhamasamaṇabrāhmaṇasutta) (*Paṭhamasamaṇabrāhmaṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.6:1.4` | *Ye hi keci, bhikkhave, samaṇā vā brāhmaṇā vā imesaṁ pañcannaṁ indriyānaṁ assādañca ādīnavañc...* |  | Này các Tỷ-kheo, phàm những Sa-môn hay Bà-la-môn nào không như thật rõ biết vị ngọt, sự nguy hiểm và sự xuất ly của năm că... | Khác biệt bất đối xứng trong nguyên bản MS Pāli: vế phủ định (sn48.6:1.4) chỉ có 3 yếu tố (assāda, ādīnava, nissaraṇa), còn vế khẳng định (sn48.6:2.1) có đủ 5 yếu tố (samudaya, atthaṅgama, assāda, ādīnava, nissaraṇa); bản HTMC đều ghi đủ 5 yếu tố ở cả hai vế. Bản dịch giữ trung thực nguyên bản MS. |
| `sn48.6:1.5` | *na me te, bhikkhave, samaṇā vā brāhmaṇā vā samaṇesu vā samaṇasammatā brāhmaṇesu vā brāhmaṇas...* |  | này các Tỷ-kheo, những Sa-môn hay Bà-la-môn ấy không được Ta công nhận là Sa-môn trong hàng Sa-môn, hay là Bà-la-môn trong... | Bản HTMC bỏ sót đại từ 'me' ('đối với Ta / được Ta công nhận') và dịch abhiññā là 'thượng trí'. Bản dịch khôi phục 'được Ta công nhận' và dùng 'thắng trí' khớp TM chuẩn tại sn48.6:1.5, 2.2 và sn48.7:1.6, 2.6. |
| `sn48.6:2.1` | *Ye ca kho keci, bhikkhave, samaṇā vā brāhmaṇā vā imesaṁ pañcannaṁ indriyānaṁ samudayañca att...* |  | Còn, này các Tỷ-kheo, phàm những Sa-môn hay Bà-la-môn nào như thật rõ biết sự tập khởi, sự chấm dứt, vị ngọt, sự nguy hiểm... | Cập nhật theo T2 (R1-04): thêm dấu phẩy nhịp hô ngữ ‘Còn, này các Tỷ-kheo,’ (áp dụng cả sn48.7:2.1). |

### SN 48.7 — Kinh Sa-môn, Bà-la-môn Thứ Hai (Dutiyasamaṇabrāhmaṇasutta) (*Dutiyasamaṇabrāhmaṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.7:1.1` | *“Ye hi keci, bhikkhave, samaṇā vā brāhmaṇā vā saddhindriyaṁ nappajānanti, saddhindriyasamuda...* |  | “Này các Tỷ-kheo, phàm những Sa-môn hay Bà-la-môn nào không rõ biết tín căn, không rõ biết sự tập khởi của tín căn, không ... | Bản HTMC thêm 'như thật' (yathābhūtaṁ) vào trước 'rõ biết' xuyên suốt SN 48.7, nhưng nguyên bản MS Pāli chỉ dùng 'nappajānanti/pajānanti'. Ngoài ra MS khai triển đủ 4 mệnh đề cho tấn căn ở vế khẳng định (sn48.7:2.2) trong khi vế phủ định (sn48.7:1.2) lược …pe…; bản dịch giữ đúng nguyên bản MS. |

### SN 48.8 — Kinh Cần Phải Thấy (Daṭṭhabbasutta) (*Daṭṭhabbasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.8:1.4` | *Kattha ca, bhikkhave, saddhindriyaṁ daṭṭhabbaṁ?* |  | Và này các Tỷ-kheo, tín căn cần phải được thấy ở đâu? | Dịch sát 'daṭṭhabbaṁ' là 'cần phải được thấy' (khớp tựa kinh Kinh Cần Phải Thấy, thay vì 'cần phải quán' của HTMC). Cụm 'Catūsu sotāpattiyaṅgesu' được dịch sát nguyên văn là 'Trong bốn chi phần Dự lưu' (HTMC diễn giải tự do là 'bốn chánh tín (Phật, Pháp, Tăng, và Giới)', tương đương 4 Bất hoại tịnh theo SN 55, không chèn chú thích ngoài Pāli vào chính văn). |
| `sn48.8:1.6` | *ettha saddhindriyaṁ daṭṭhabbaṁ.* |  | ở nơi ấy tín căn cần phải được thấy. | Cập nhật theo T2 (R1-05): đổi ‘ở đây’ → ‘ở nơi ấy’ cho phó từ hồi chỉ ‘ettha’ tại cả 5 đoạn sn48.8:1.6, 1.9, 1.12, 1.15, 1.18. |

### SN 48.9 — Kinh Phân Tích Thứ Nhất (Paṭhamavibhaṅgasutta) (*Paṭhamavibhaṅgasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.9:1.6` | *‘itipi so bhagavā arahaṁ sammāsambuddho vijjācaraṇasampanno sugato lokavidū anuttaro purisad...* |  | ‘Quả thật như vậy, Thế Tôn ấy là bậc A-la-hán, bậc Chánh Đẳng Giác, Minh Hạnh Túc, Thiện Thệ, Thế Gian Giải, Vô Thượng Điề... | Bổ sung điểm (5) theo T2 (R1-12): đổi ‘Chính vì thế,’ → ‘Quả thật như vậy,’ cho ‘itipi’ (áp dụng cả sn48.10:1.6). |
| `sn48.9:2.2` | *Idha, bhikkhave, ariyasāvako āraddhavīriyo viharati akusalānaṁ dhammānaṁ pahānāya, kusalānaṁ...* |  | Ở đây, này các Tỷ-kheo, bậc Thánh đệ tử sống tinh tấn phát khởi để đoạn trừ các pháp bất thiện và thành tựu các pháp thiện... | Bản dịch tách rõ đủ 3 phẩm chất 'vững mạnh (thāmavā), nỗ lực kiên cường (daḷhaparakkamo), không buông bỏ gánh nặng (anikkhittadhuro)' thay vì gộp chung như HTMC. Áp dụng thống nhất tại sn48.10:2.2. |
| `sn48.9:3.2` | *Idha, bhikkhave, ariyasāvako satimā hoti paramena satinepakkena samannāgato cirakatampi cira...* |  | Ở đây, này các Tỷ-kheo, bậc Thánh đệ tử có chánh niệm, thành tựu niệm tuệ tối thượng, nhớ lại và tùy niệm được điều đã làm... | Sửa dấu phẩy lệch trong HTMC ('niệm tuệ, tối thắng') thành 'niệm tuệ tối thượng' đúng cú pháp paramena satinepakkena; đồng thời lưu ý saritā ở đây là danh từ tác nhân từ căn √sar (nhớ lại), không phải 'dòng sông'. Kết hợp 'nhớ lại và tùy niệm' khớp thuật ngữ khóa anussati. Áp dụng thống nhất tại sn48.10:3.2. |
| `sn48.9:4.2` | *Idha, bhikkhave, ariyasāvako vossaggārammaṇaṁ karitvā labhati samādhiṁ, labhati cittassa eka...* |  | Ở đây, này các Tỷ-kheo, bậc Thánh đệ tử lấy sự buông bỏ làm đối tượng, đạt được định, đạt được nhất tâm— | Hiệu đính sai lệch ngữ nghĩa lớn của HTMC: HTMC dịch 'sau khi từ bỏ pháp sở duyên' (nhầm thành buông bỏ đối tượng), trong khi hợp từ Pāli vossagga-ārammaṇaṁ karitvā nghĩa là 'lấy sự buông bỏ (xả ly) làm đối tượng [của tâm]'. Đồng thời sửa 'nhất tâm' thành 'nhất tâm'. Áp dụng thống nhất tại sn48.10:4.2. |
| `sn48.9:5.2` | *Idha, bhikkhave, ariyasāvako paññavā hoti udayatthagāminiyā paññāya samannāgato ariyāya nibb...* |  | Ở đây, này các Tỷ-kheo, bậc Thánh đệ tử có trí tuệ, thành tựu trí tuệ thấy rõ sự sinh diệt, là trí tuệ thuộc bậc Thánh, có... | Cập nhật theo T2 (R1-06): ‘nibbedhikāya’ đổi từ ‘có khả năng thể nhập’ → ‘có khả năng xuyên thấu’ (áp dụng cả sn48.10:5.2). |

### SN 48.10 — Kinh Phân Tích Thứ Hai (Dutiyavibhaṅgasutta) (*Dutiyavibhaṅgasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.10:2.3` | *So anuppannānaṁ pāpakānaṁ akusalānaṁ dhammānaṁ anuppādāya chandaṁ janeti vāyamati vīriyaṁ ār...* |  | Để các pháp ác, bất thiện chưa sinh không sinh khởi, vị ấy dấy lên ý muốn, nỗ lực, khởi phát tinh tấn, sách tấn tâm và kiê... | Cập nhật theo T2 (R1-07): đổi ‘chandaṁ janeti’ từ ‘phát khởi ý muốn’ → ‘dấy lên ý muốn’ để tránh lặp đảo ‘phát khởi/khởi phát’ trong công thức 5 động từ (áp dụng cả sn48.10:2.3–2.6). |
| `sn48.10:4.4` | *Vitakkavicārānaṁ vūpasamā ajjhattaṁ sampasādanaṁ cetaso ekodibhāvaṁ avitakkaṁ avicāraṁ samād...* |  | Do tầm và tứ lắng dịu, vị ấy chứng đạt và an trú Thiền thứ hai, một trạng thái nội tĩnh, nhất tâm, không tầm, không tứ, vớ... | Cập nhật theo T2 (R1-08, R1-13, R1-01): ‘vivekajaṁ’ → ‘do viễn ly sinh’ (4.3); ‘vitakkavicārānaṁ vūpasamā’ → ‘Do tầm và tứ lắng dịu,’ (4.4); tái cấu trúc mệnh đề quan hệ ‘yaṁ taṁ ... tatiyaṁ jhānaṁ’ và dùng ‘và thân cảm nhận lạc’ (4.5). |
| `sn48.10:5.3` | *So ‘idaṁ dukkhan’ti yathābhūtaṁ pajānāti, ‘ayaṁ dukkhasamudayo’ti yathābhūtaṁ pajānāti, ‘aya...* |  | Vị ấy như thật rõ biết ‘Đây là khổ’, như thật rõ biết ‘Đây là sự tập khởi của khổ’, như thật rõ biết ‘Đây là sự đoạn diệt ... | Cập nhật theo T2 (R1-14): đồng bộ cú pháp danh hóa ‘Đây là sự tập khởi của khổ’, ‘Đây là sự đoạn diệt của khổ’, ‘Đây là con đường đưa đến sự đoạn diệt của khổ’ cho khớp sn48.7. |
| `sn48.10:6.1` | *Suddhikañceva dve sotā,* |  | Thanh Tịnh cùng hai kinh Dự Lưu, | Khôi phục trọn bài kệ tóm tắt phẩm (uddhāna) gồm 4 dòng 6.1–6.4 và tên phẩm 5.7 vốn bị tỉnh lược trong bản HTMC. |
| `sn48.10:6.3` | *Samaṇabrāhmaṇā daṭṭhabbaṁ,* |  | các kinh Sa-môn, Bà-la-môn, kinh Cần Phải Thấy, | Cập nhật theo T2 (R1-09): đổi thành ‘các kinh Sa-môn, Bà-la-môn, kinh Cần Phải Thấy,’ để tách rõ số nhiều/số ít trong kệ tóm tắt uddāna. |

### SN 48.11 — Kinh Chứng Đắc (Paṭilābhasutta) (*Paṭilābhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.11:1.3` | *Saddhindriyaṁ …pe… paññindriyaṁ …pe….* |  | Tín căn … tuệ căn …. | MS Pāli lược bằng hai ký hiệu …pe… (tên ba căn giữa và câu tổng kết); bản dịch giữ dấu … bám sát nguyên bản MS Pāli thay vì tự mở rộng như bản Anh ngữ của Bhikkhu Sujato. |
| `sn48.11:1.6` | *‘itipi so bhagavā arahaṁ sammāsambuddho vijjācaraṇasampanno sugato lokavidū anuttaro purisad...* |  | ‘Quả thật, Đức Thế Tôn ấy là bậc A-la-hán, bậc Chánh Đẳng Giác, bậc Minh Hạnh Túc, bậc Thiện Thệ, bậc Thế Gian Giải, bậc V... | Bản HTMC lược mất 5 đức hiệu giữa bằng dấu … và đổi chủ ngữ 'so bhagavā' thành 'Như Lai', đồng thời dính lỗi ký tự eth (U+00D0) ở chữ 'Đ'. Bản dịch khôi phục trọn vẹn chuỗi tán thán, giữ chuẩn 'Đức Thế Tôn' cho 'bhagavā', 'bậc A-la-hán' cho 'arahaṁ', 'bậc Chánh Đẳng Giác' cho 'sammāsambuddho' và 'Đức Phật' cho 'buddho'. |
| `sn48.11:2.2` | *Yaṁ kho, bhikkhave, cattāro sammappadhāne ārabbha vīriyaṁ paṭilabhati—* |  | Này các Tỷ-kheo, tinh tấn nào đạt được khi dựa trên bốn chánh cần— | Bản HTMC dịch 'khi tu tập bốn chánh cần, thâu nhận tinh tấn'. Bản dịch bám sát cấu trúc quan hệ từ 'ārabbha' (dựa trên) và động từ 'paṭilabhati' (chứng đắc), nối trực tiếp với tựa kinh Paṭilābhasutta (Kinh Chứng Đắc). |
| `sn48.11:4.2` | *Idha, bhikkhave, ariyasāvako vossaggārammaṇaṁ karitvā labhati samādhiṁ, labhati cittassa eka...* |  | Ở đây, này các Tỷ-kheo, vị Thánh đệ tử lấy sự buông xả làm đối tượng, đạt được định, đạt được nhất tâm— | Bản HTMC dịch 'sau khi từ bỏ pháp sở duyên, được nhất tâm' bị đảo nghĩa ngữ pháp của 'vossaggārammaṇaṁ karitvā' (lấy sự buông xả làm đối tượng), lược mất vế 'labhati samādhiṁ' (đạt được định) và dùng phương ngữ dạng cũ của 'nhất'. Bản dịch khôi phục đủ cả hai vế và chuẩn hóa thành 'nhất tâm'. |
| `sn48.11:5.2` | *Idha, bhikkhave, ariyasāvako paññavā hoti udayatthagāminiyā paññāya samannāgato ariyāya nibb...* |  | Ở đây, này các Tỷ-kheo, vị Thánh đệ tử có trí tuệ, thành tựu trí tuệ thấy rõ sự sinh diệt, là trí tuệ của bậc Thánh, có sứ... | Chuẩn hóa phương ngữ 'sinh diệt', 'chơn chánh' của HTMC thành 'sinh diệt', 'chân chánh'; bỏ phụ chú '(các pháp)' vốn không có trong MS Pāli. |

### SN 48.12 — Kinh Tóm Tắt Thứ Nhất (Paṭhamasaṅkhittasutta) (*Paṭhamasaṅkhittasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.12:1.5` | *Imesaṁ kho, bhikkhave, pañcannaṁ indriyānaṁ samattā paripūrattā arahaṁ hoti, tato mudutarehi...* |  | Do năm căn này toàn vẹn và viên mãn, này các Tỷ-kheo, vị ấy là bậc A-la-hán; với những căn mềm yếu hơn thế, vị ấy là bậc B... | Thống nhất dịch 'tato mudutarehi' là 'mềm mại hơn thế' (khớp tựa phẩm 2. Phẩm Mềm Mại Hơn / Mudutaravagga), thay cho 'yếu nhẹ hơn' của HTMC; giữ nhất quán thang 6 bậc từ 'bậc A-la-hán' đến 'bậc Tùy tín hành'. |

### SN 48.13 — Kinh Tóm Tắt Thứ Hai (Dutiyasaṅkhittasutta) (*Dutiyasaṅkhittasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.13:1.6` | *Iti kho, bhikkhave, indriyavemattatā phalavemattatā hoti, phalavemattatā puggalavemattatā”ti.* |  | Như vậy, này các Tỷ-kheo, do sự sai biệt về căn nên có sự sai biệt về quả, do sự sai biệt về quả nên có sự sai biệt về hạn... | Bản HTMC chèn thêm vế 'có sự sai biệt về sức mạnh' không có trong MS Pāli (ở sn48.16:1.6 HTMC cũng chèn 'sự sai khác về lực'). Bản dịch bám sát đúng 3 vế nguyên bản: căn -> quả -> hạng người. |

### SN 48.14 — Kinh Tóm Tắt Thứ Ba (Tatiyasaṅkhittasutta) (*Tatiyasaṅkhittasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.14:1.7` | *‘Avañjhāni tvevāhaṁ, bhikkhave, pañcindriyānī’ti vadāmī”ti.* |  | Ta nói rằng: ‘Này các Tỷ-kheo, năm căn thật sự không hề vô quả’”. | Dịch 'avañjhāni' (không cằn cỗi, không vô hiệu) là 'không hề vô quả' để gắn mạch trực tiếp với câu thành tựu viên mãn/từng phần ở 1.6, đồng thời giữ đúng dấu ngoặc đơn lồng trong ngoặc kép của MS Pāli. Áp dụng thống nhất cho sn48.17:1.7. |

### SN 48.15 — Kinh Giảng Rộng Thứ Nhất (Paṭhamavitthārasutta) (*Paṭhamavitthārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.15:1.5` | *Imesaṁ kho, bhikkhave, pañcannaṁ indriyānaṁ samattā paripūrattā arahaṁ hoti, tato mudutarehi...* |  | Do năm căn này toàn vẹn và viên mãn, này các Tỷ-kheo, vị ấy là bậc A-la-hán; với những căn mềm yếu hơn thế, vị ấy là bậc T... | Bản HTMC dịch nhầm 'samattā' thành 'Với sự đoạn diệt' (ở sn48.16 và sn48.17 lại viết đúng 'toàn diện'), ghi sai chính tả Pāli '(Upahacca parinibhàvii)' và lược 'Bát-' ở hai hạng Vô hành/Hữu hành Bát-niết-bàn. Bản dịch hiệu đính thành 'toàn vẹn và viên mãn', thống nhất dùng 'Bát-niết-bàn' cho cả 4 hạng đầu và 'bậc Thượng lưu hướng đến cõi Sắc Cứu Cánh' cho 'uddhaṁsoto hoti akaniṭṭhagāmī' (cõi Akaniṭṭha); đồng thời mở đủ 10 bậc ở cả sn48.16 và sn48.17. |

### SN 48.16 — Kinh Giảng Rộng Thứ Hai (Dutiyavitthārasutta) (*Dutiyavitthārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.16:1.6` | *Iti kho, bhikkhave, indriyavemattatā phalavemattatā hoti, phalavemattatā puggalavemattatā ho...* |  | Như vậy, này các Tỷ-kheo, do sự sai biệt về căn nên có sự sai biệt về quả, do sự sai biệt về quả nên có sự sai biệt về hạn... | Bỏ vế 'sự sai khác về lực' được chèn thêm trong HTMC, giữ đúng 3 vế nguyên bản MS Pāli tương tự sn48.13:1.6. |

### SN 48.17 — Kinh Giảng Rộng Thứ Ba (Tatiyavitthārasutta) (*Tatiyavitthārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.17:1.6` | *Iti kho, bhikkhave, paripūraṁ paripūrakārī ārādheti, padesaṁ padesakārī ārādheti.* |  | Như vậy, này các Tỷ-kheo, người thực hành viên mãn thì thành tựu viên mãn, người thực hành từng phần thì thành tựu từng phần. | Giữ nguyên trật tự 'viên mãn' trước, 'từng phần' sau đúng theo MS Pāli (bản Anh ngữ của Sujato đảo thành 'partially' trước, 'fully' sau). |

### SN 48.18 — Kinh Thực Hành (Paṭipannasutta) (*Paṭipannasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.18:1.5` | *Imesaṁ kho, bhikkhave, pañcannaṁ indriyānaṁ samattā paripūrattā arahaṁ hoti, tato mudutarehi...* |  | Do năm căn này toàn vẹn và viên mãn, này các Tỷ-kheo, vị ấy là bậc A-la-hán; với những căn mềm yếu hơn thế, vị ấy là vị đa... | Thống nhất gọi 'anāgāmī' là 'bậc Bất hoàn' và 'quả Bất hoàn' (HTMC ở đây đổi sang 'bậc Bất lai' và 'A-na-hàm hướng', lệch với 'bậc Bất hoàn' ở sn48.12). |
| `sn48.18:1.6` | *Yassa kho, bhikkhave, imāni pañcindriyāni sabbena sabbaṁ sabbathā sabbaṁ natthi, tamahaṁ ‘bā...* | toàn bộ và toàn diện không có / đứng phía ngoài, thuộc thành phần phàm phu | Này các Tỷ-kheo, đối với ai mà năm căn này hoàn toàn và trọn vẹn, theo mọi phương diện, đều không có, thì Ta nói rằng ngườ... | R1-06 ACCEPTED. |

### SN 48.19 — Kinh Thành Tựu (Sampannasutta) (*Sampannasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.19:0.3` | *Sampannasutta* |  | Kinh Thành Tựu (Sampannasutta) | Bản HTMC đặt nhầm tựa kinh là 'Tịch Tịnh (Upasanno)'; MS Pāli là 'Sampannasutta' (Kinh Thành Tựu). |
| `sn48.19:1.1` | *Atha kho aññataro bhikkhu yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavantaṁ abhivādetvā ...* |  | Rồi có một vị Tỷ-kheo đi đến chỗ Thế Tôn; sau khi đến, đảnh lễ Thế Tôn rồi ngồi xuống một bên. Ngồi xuống một bên, vị Tỷ-k... | Kế thừa nguyên văn TM; khôi phục đầy đủ đoạn 'sau khi đến, đảnh lễ Thế Tôn' bị HTMC lược bằng dấu …. |
| `sn48.19:2.3` | *“Idha, bhikkhu, bhikkhu saddhindriyaṁ bhāveti upasamagāmiṁ sambodhagāmiṁ, vīriyindriyaṁ bhāv...* |  | “Ở đây, này Tỷ-kheo, vị Tỷ-kheo tu tập tín căn đưa đến tịch tịnh, đưa đến giác ngộ; tu tập tấn căn đưa đến tịch tịnh, đưa ... | Sửa hô cách số nhiều 'này các Tỷ-kheo' của HTMC thành số ít 'này Tỷ-kheo' đúng theo MS Pāli 'bhikkhu' (ở cả 2.3 và 2.4 vì Thế Tôn đối thoại với một vị Tỷ-kheo); khôi phục đầy đủ 3 căn giữa bị HTMC lược. |

### SN 48.20 — Kinh Lậu Tận (Āsavakkhayasutta) (*Āsavakkhayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.20:1.5` | *Imesaṁ kho, bhikkhave, pañcannaṁ indriyānaṁ bhāvitattā bahulīkatattā bhikkhu āsavānaṁ khayā ...* | vô lậu tâm giải thoát, tuệ giải thoát | Này các Tỷ-kheo, do đã tu tập và làm cho sung mãn năm căn này, vị Tỷ-kheo nhờ đoạn tận các lậu hoặc, ngay trong hiện tại, ... | R1-07 ACCEPTED. |
| `sn48.20:2.0` | *Tassuddānaṁ* |  | Kệ tóm tắt phẩm này: | Kế thừa TM 'Kệ tóm tắt phẩm này:' và dịch đủ 4 câu kệ tổng kết phẩm 2 (2.1–2.4) vốn không có trong bản tham chiếu HTMC. |

### SN 48.21 — Kinh Tái Sinh (Punabbhavasutta) (*Punabbhavasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.21:0.3` | *Punabbhavasutta* |  | Kinh Tái Sinh (Punabbhavasutta) | Bản HT. Thích Minh Châu đặt tựa ‘Không Có Tái [phương ngữ cũ của sinh], hay Người Có Trí’; bản dịch khóa tựa ‘Kinh Tái Sinh (Punabbhavasutta)’ theo chuẩn chính tả toàn dân và bảng khóa tiêu đề. |
| `sn48.21:1.4` | *Yāvakīvañcāhaṁ, bhikkhave, imesaṁ pañcannaṁ indriyānaṁ samudayañca atthaṅgamañca assādañca ā...* |  | Cho đến khi nào, này các Tỷ-kheo, Ta chưa như thật thắng tri sự tập khởi, sự chấm dứt, vị ngọt, sự nguy hiểm và sự xuất ly... | Hiệu đính 3 điểm trọng yếu so với bản HTMC: (1) động từ paccaññāsiṁ (paṭijānāti) mang nghĩa ‘tuyên bố / xác nhận rằng Ta đã chứng ngộ...’ chứ không phải ‘biết rõ ý nghĩa về sự chứng ngộ’; (2) nábbhaññāsiṁ / abbhaññāsiṁ (abhi-√ñā) dịch sát là ‘thắng tri’; (3) cụm vị trí cách sadevake loke... sadevamanussāya dịch sát ‘giữa thế giới cùng với chư Thiên, Ma vương và Phạm thiên, giữa quần chúng gồm các Sa-môn và Bà-la-môn, chư Thiên và loài người’. Đồng thời dùng ‘Chánh Đẳng Giác’ đúng thuật ngữ khóa. |
| `sn48.21:1.5` | *Yato ca khvāhaṁ, bhikkhave, imesaṁ pañcannaṁ indriyānaṁ samudayañca atthaṅgamañca assādañca ...* |  | Nhưng khi nào, này các Tỷ-kheo, Ta đã như thật thắng tri sự tập khởi, sự chấm dứt, vị ngọt, sự nguy hiểm và sự xuất ly của... | Bản HTMC lặp lại ‘Cho đến khi nào...’ cho cả vế khẳng định Yato ca kho; bản dịch phân tách rạch ròi ‘Nhưng khi nào... thì khi ấy, này các Tỷ-kheo, Ta đã tuyên bố rằng...’ đúng cấu trúc tương phản của MS Pāli. Áp dụng thống nhất tại sn48.28:1.5. |
| `sn48.21:1.6` | *Ñāṇañca pana me dassanaṁ udapādi:* |  | Và tri kiến đã sinh khởi nơi Ta: | Bản HTMC lược bỏ hoàn toàn hai phân đoạn sn48.21:1.6–1.7 (phần xác chứng tri kiến giải thoát và chấm dứt tái sinh). Bản dịch khôi phục đủ 1–1 theo nguyên bản MS Pāli và khớp TM chuẩn đã chốt. |

### SN 48.22 — Kinh Mạng Căn (Jīvitindriyasutta) (*Jīvitindriyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.22:1.1` | *“Tīṇimāni, bhikkhave, indriyāni.* |  | “Này các Tỷ-kheo, có ba căn này. | Bộ nhớ dịch thuật (TM) tại sn48.22:1.1 và 1.4 ghi ‘quyền’; bản dịch thống nhất dùng ‘căn’ (‘ba căn’, ‘nữ căn, nam căn, mạng căn’) để đồng bộ tuyệt đối với SN 48.1–48.20, tựa phẩm ‘Phẩm Sáu Căn’ và tựa kinh khóa ‘Kinh Mạng Căn’. |

### SN 48.23 — Kinh Chánh Trí Căn (Aññindriyasutta) (*Aññindriyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.23:0.3` | *Aññindriyasutta* |  | Kinh Chánh Trí Căn (Aññindriyasutta) | Bản HTMC ghi tựa ‘48.23. Chánh Lý’ (nhầm với ‘Chánh Trí’); bản dịch khóa tựa ‘Kinh Chánh Trí Căn (Aññindriyasutta)’. |
| `sn48.23:1.3` | *Anaññātaññassāmītindriyaṁ, aññindriyaṁ, aññātāvindriyaṁ—* |  | Căn ‘Ta sẽ biết điều chưa biết’, căn liễu tri, căn của bậc đã liễu tri trọn vẹn— | Thống nhất ‘căn’ thay vì ‘quyền’ (trong TM sn48.23:1.1, 1.3, 1.4) và dịch rõ nghĩa hình thái học Pāli của ba vô lậu căn: (1) anaññātaññassāmītindriyaṁ (anaññātaṁ ñassāmī ti + indriyaṁ) = căn ‘Ta sẽ biết điều chưa biết’ (Hán-Việt cổ/HTMC: vị tri đương tri căn); (2) aññindriyaṁ (aññā + indriyaṁ) = chánh trí căn (HTMC: dĩ tri căn; TM: tri quyền; khớp tựa kinh ‘Kinh Chánh Trí Căn’); (3) aññātāvindriyaṁ (aññātāvī + indriyaṁ) = căn của bậc đã liễu tri trọn vẹn (HTMC/TM: cụ tri căn). |

### SN 48.24 — Kinh Nhất Chủng (Ekabījīsutta) (*Ekabījīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.24:1.5` | *Imesaṁ kho, bhikkhave, pañcannaṁ indriyānaṁ samattā paripūrattā arahaṁ hoti, tato mudutarehi...* | bậc Tổn hại Bát-niết-bàn / bậc gia gia (kolankolo) / phải tái [phương ngữ cũ của sinh] lại nhiều nhất là bảy lần | Do năm căn này toàn vẹn và viên mãn, này các Tỷ-kheo, vị ấy là bậc A-la-hán; với những căn mềm yếu hơn thế, vị ấy là bậc T... | R1-04 REJECTED. |

### SN 48.25 — Kinh Đơn Thuần (Suddhakasutta) (*Suddhakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.25:0.3` | *Suddhakasutta* |  | Kinh Đơn Thuần (Suddhakasutta) | Bản HTMC ghi tựa ‘48.25. Thanh Tịnh’; bản dịch giữ tựa khóa ‘Kinh Đơn Thuần (Suddhakasutta)’ để phân biệt với phẩm 1 ‘Phẩm Thanh Tịnh’ và khớp đúng nội dung bài kinh liệt kê thuần túy sáu căn. |

### SN 48.26 — Kinh Dự Lưu (Sotāpannasutta) (*Sotāpannasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.26:1.4` | *Yato kho, bhikkhave, ariyasāvako imesaṁ channaṁ indriyānaṁ samudayañca atthaṅgamañca assādañ...* |  | Khi nào, này các Tỷ-kheo, bậc Thánh đệ tử như thật rõ biết sự tập khởi, sự chấm dứt, vị ngọt, sự nguy hiểm và sự xuất ly c... | Sửa lỗi đánh máy lặp chữ ‘sáu căn căn này’ trong bản HTMC thành ‘sáu căn này’. Dùng hệ thống sáu căn thống nhất (nhãn căn, nhĩ căn, tỷ căn, thiệt căn, thân căn, ý căn) trong toàn phẩm từ SN 48.25 đến SN 48.30. |
| `sn48.26:1.5` | *ayaṁ vuccati, bhikkhave, ariyasāvako sotāpanno avinipātadhammo niyato sambodhiparāyaṇo”ti.* |  | này các Tỷ-kheo, bậc Thánh đệ tử này được gọi là bậc Dự lưu, không còn bị đọa lạc, chắc chắn hướng đến giác ngộ.” | Hiệu đính 3 điểm so với bản HTMC: (1) khôi phục lời gọi ‘này các Tỷ-kheo’ bị HTMC bỏ sót; (2) sửa ký tự lỗi mã U+00D0; (3) dịch sát sambodhiparāyaṇo là ‘chắc chắn hướng đến giác ngộ’ (khớp TM chuẩn và sn48.2–48.3), thay vì nâng thành ‘Chánh Đẳng Giác’ (vốn dành cho sammāsambodhi). |

### SN 48.27 — Kinh A-la-hán (Arahantasutta) (*Arahantasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.27:1.5` | *ayaṁ vuccati, bhikkhave, ‘bhikkhu arahaṁ khīṇāsavo vusitavā katakaraṇīyo ohitabhāro anuppatt...* |  | này các Tỷ-kheo, vị này được gọi là ‘vị Tỷ-kheo A-la-hán, các lậu hoặc đã tận diệt, đã sống trọn Phạm hạnh, việc cần làm đ... | Hiệu đính 4 điểm so với bản HTMC: (1) sửa lỗi chính tả ‘đã gặt gánh nặng xuống’ thành ‘đã đặt gánh nặng xuống’ (ohitabhāro); (2) khôi phục nghĩa ‘sat’ trong anuppattasadattho (‘mục đích chân chánh’); (3) dịch sát parikkhīṇa- (‘đoạn tận hoàn toàn’) và sammadaññāvimutto (‘giải thoát nhờ chánh trí’ thay vì tách dấu phẩy); (4) bảo toàn cặp ngoặc đơn ‘…’ bao trọn mệnh đề bhikkhu arahaṁ... theo đúng MS Pāli. |

### SN 48.28 — Kinh Chánh Đẳng Giác (Sambuddhasutta) (*Sambuddhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.28:1.6` | *Ñāṇañca pana me dassanaṁ udapādi:* |  | Và tri kiến đã sinh khởi nơi Ta: | Tương tự SN 48.21, bản HTMC lược bỏ hoàn toàn hai phân đoạn sn48.28:1.6–1.7 và dịch lệch paccaññāsiṁ ở 1.4–1.5; bản dịch khôi phục đầy đủ 1–1 theo MS Pāli. |

### SN 48.29 — Kinh Sa-môn, Bà-la-môn Thứ Nhất (Paṭhamasamaṇabrāhmaṇasutta) (*Paṭhamasamaṇabrāhmaṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.29:0.3` | *Paṭhamasamaṇabrāhmaṇasutta* |  | Kinh Sa-môn, Bà-la-môn Thứ Nhất (Paṭhamasamaṇabrāhmaṇasutta) | Khóa tiêu đề có dấu phẩy ‘Kinh Sa-môn, Bà-la-môn Thứ Nhất (Paṭhamasamaṇabrāhmaṇasutta)’ (TM thiếu dấu phẩy), thống nhất với sn48.6 và sn48.7. |
| `sn48.29:1.5` | *na me te, bhikkhave, samaṇā vā brāhmaṇā vā samaṇesu vā samaṇasammatā brāhmaṇesu vā brāhmaṇas...* |  | này các Tỷ-kheo, những Sa-môn hay Bà-la-môn ấy không được Ta công nhận là Sa-môn trong hàng Sa-môn, hay là Bà-la-môn trong... | Bản HTMC bỏ sót đại từ ‘me’ (‘được Ta công nhận’) ở cả hai vế, bỏ sót ‘này các Tỷ-kheo’ ở vế khẳng định (sn48.29:1.7), và dùng liên từ ‘hay’ ở vế khẳng định trong khi MS Pāli phân biệt rõ vā (‘hay’ ở 1.5 phủ định) và ca (‘và’ ở 1.7 khẳng định). Bản dịch khôi phục đầy đủ khớp TM chuẩn. |

### SN 48.30 — Kinh Sa-môn, Bà-la-môn Thứ Hai (Dutiyasamaṇabrāhmaṇasutta) (*Dutiyasamaṇabrāhmaṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.30:0.3` | *Dutiyasamaṇabrāhmaṇasutta* |  | Kinh Sa-môn, Bà-la-môn Thứ Hai (Dutiyasamaṇabrāhmaṇasutta) | Khóa tiêu đề ‘Kinh Sa-môn, Bà-la-môn Thứ Hai (Dutiyasamaṇabrāhmaṇasutta)’ (TM ghi ‘Kinh Sa-môn và Bà-la-môn (2)’), thống nhất với sn48.7 và sn48.29. |
| `sn48.30:1.1` | *“Ye hi keci, bhikkhave, samaṇā vā brāhmaṇā vā cakkhundriyaṁ nappajānanti, cakkhundriyasamuda...* |  | “Này các Tỷ-kheo, phàm những Sa-môn hay Bà-la-môn nào không rõ biết nhãn căn, không rõ biết sự tập khởi của nhãn căn, khôn... | Bản HTMC thêm chữ ‘như thật’ (yathābhūtaṁ) xuyên suốt SN 48.30 trong khi nguyên bản MS Pāli chỉ có nappajānanti / pajānanti (không có yathābhūtaṁ), tương tự trường hợp SN 48.7. Bản dịch bám sát MS Pāli (‘không rõ biết’ / ‘rõ biết’), giữ đúng các dấu lược …pe… ở 1.2–1.5, 1.7 và 2.2–2.5. |
| `sn48.30:1.7` | *Na me te, bhikkhave …pe… sayaṁ abhiññā sacchikatvā upasampajja viharanti.* | tự mình chứng ngộ ... (HTMC bung đủ, nhưng thêm ‘như thật’ xuyên suốt 48.30 và sót ‘me’) | Này các Tỷ-kheo, những vị ấy không được Ta … [cũng không] tự mình với thắng trí chứng ngộ, chứng đạt và an trú. | R1-01 ACCEPTED. |
| `sn48.30:3.0` | *Tassuddānaṁ* |  | Kệ tóm tắt phẩm này: | Bản HTMC lược bỏ phần kết phẩm (2.9) và trọn bài kệ tóm tắt phẩm uddāna (3.0–3.4); bản dịch khôi phục đầy đủ 1–1 theo nguyên bản MS Pāli, khớp đúng 10 tựa kinh trong Phẩm 3 Chaḷindriyavagga. |
| `sn48.30:3.2` | *ekabījī ca suddhakaṁ;* | (HTMC lược bỏ trọn kệ uddāna) | Nhất Chủng tiếp đến kinh Đơn Thuần; | R1-09 REJECTED. |

### SN 48.31 — Kinh Thanh Tịnh (Suddhikasutta) (*Suddhikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.31:0.3` | *Suddhikasutta* |  | Kinh Thanh Tịnh (Suddhikasutta) | Giữ nguyên tiêu đề khóa ‘Kinh Thanh Tịnh (Suddhikasutta)’ theo phase4_20_headers.json và sn48.1:0.3 (R1-01 REJECTED); lưu chú sắc thái “đơn thuần/giản lược” trong philological_notes. |

### SN 48.34 — Kinh Sa-môn, Bà-la-môn Thứ Nhất (Paṭhamasamaṇabrāhmaṇasutta) (*Paṭhamasamaṇabrāhmaṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.34:0.3` | *Paṭhamasamaṇabrāhmaṇasutta* |  | Kinh Sa-môn, Bà-la-môn Thứ Nhất (Paṭhamasamaṇabrāhmaṇasutta) | Áp dụng khóa tiêu đề chuẩn phase4_20_headers.json (Kinh Sa-môn, Bà-la-môn Thứ Nhất (Paṭhamasamaṇabrāhmaṇasutta)), thống nhất với sn48_b01/03 thay vì biến thể trong TM. |

### SN 48.35 — Kinh Sa-môn, Bà-la-môn Thứ Hai (Dutiyasamaṇabrāhmaṇasutta) (*Dutiyasamaṇabrāhmaṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.35:0.3` | *Dutiyasamaṇabrāhmaṇasutta* |  | Kinh Sa-môn, Bà-la-môn Thứ Hai (Dutiyasamaṇabrāhmaṇasutta) | Áp dụng khóa tiêu đề chuẩn phase4_20_headers.json (Kinh Sa-môn, Bà-la-môn Thứ Hai (Dutiyasamaṇabrāhmaṇasutta)) thay vì biến thể rút gọn trong TM. |
| `sn48.35:1.5` | *dukkhindriyaṁ nappajānanti …pe…* |  | không rõ biết khổ căn …; | Theo chuẩn sn48_b01 (sn48.7:1.2–1.4), lược hiệu …pe… tại 1.5–1.7 và 2.2–2.4 được thể hiện bằng …; để liền mạch ngữ pháp tiếng Việt. |
| `sn48.35:2.6` | *te ca kho me, bhikkhave, samaṇā vā brāhmaṇā vā samaṇesu ceva samaṇasammatā brāhmaṇesu ca brā...* |  | này các Tỷ-kheo, những Sa-môn hay Bà-la-môn ấy được Ta công nhận là Sa-môn trong hàng Sa-môn và là Bà-la-môn trong hàng Bà... | Thống nhất văn phong với sn48.34:2.2 và sn48.35:1.9 (được Ta công nhận là Sa-môn trong hàng Sa-môn và là Bà-la-môn trong hàng Bà-la-môn) thay vì biến thể khác trong TM. Ghi nhận tiểu từ ca thêm trong te ca kho me của Mahāsaṅgīti so với te kho me ở sn48.34:2.2. |

### SN 48.36 — Kinh Phân Tích Thứ Nhất (Paṭhamavibhaṅgasutta) (*Paṭhamavibhaṅgasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.36:2.2` | *Yaṁ kho, bhikkhave, kāyikaṁ sukhaṁ, kāyikaṁ sātaṁ, kāyasamphassajaṁ sukhaṁ sātaṁ vedayitaṁ—* |  | Này các Tỷ-kheo, phàm điều gì là lạc thuộc thân, dễ chịu thuộc thân, cảm thọ lạc và dễ chịu sinh từ thân xúc— | Thống nhất cặp thuật ngữ định nghĩa xuyên suốt sn48.36–48.38: kāyikaṁ (thuộc thân) / cetasikaṁ (thuộc tâm), sātaṁ (dễ chịu) / asātaṁ (khó chịu), kāyasamphassajaṁ (sinh từ thân xúc) / manosamphassajaṁ (sinh từ ý xúc), vedayitaṁ (cảm thọ); không dùng từ cảm xúc. |

### SN 48.37 — Kinh Phân Tích Thứ Hai (Dutiyavibhaṅgasutta) (*Dutiyavibhaṅgasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.37:7.1` | *Tatra, bhikkhave, yañca sukhindriyaṁ yañca somanassindriyaṁ, sukhā sā vedanā daṭṭhabbā.* |  | Trong đó, này các Tỷ-kheo, phàm là lạc căn và hỷ căn, cảm thọ ấy cần được xem là lạc thọ. | Giữ rõ thành tố sā vedanā (cảm thọ ấy) và thống nhất ba thọ (lạc thọ, khổ thọ, bất khổ bất lạc thọ) xuyên suốt sn48.37–48.38:7.1–7.3. |

### SN 48.38 — Kinh Phân Tích Thứ Ba (Tatiyavibhaṅgasutta) (*Tatiyavibhaṅgasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.38:6.2` | *Yaṁ kho, bhikkhave, kāyikaṁ vā cetasikaṁ vā neva sātaṁ nāsātaṁ vedayitaṁ—* |  | Này các Tỷ-kheo, phàm điều gì thuộc thân hay thuộc tâm, là cảm thọ không dễ chịu cũng không khó chịu— | Ghi nhận biến thể tách từ trong Mahāsaṅgīti (neva sātaṁ) so với nevasātaṁ ở sn48.36:6.2 và sn48.37:6.2; nghĩa không thay đổi (không dễ chịu cũng không khó chịu). |
| `sn48.38:7.4` | *Iti kho, bhikkhave, imāni pañcindriyāni pañca hutvā tīṇi honti, tīṇi hutvā pañca honti pariy...* |  | Như vậy, này các Tỷ-kheo, tùy theo cách thuyết giảng, năm căn này vốn là năm trở thành ba, vốn là ba trở thành năm.” | Dịch pariyāyena là tùy theo cách thuyết giảng; giữ sát cấu trúc gốc vốn là năm trở thành ba, vốn là ba trở thành năm. |

### SN 48.39 — Kinh Ví Dụ Thanh Gỗ (Kaṭṭhopamasutta) (*Kaṭṭhopamasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.39:0.3` | *Kaṭṭhopamasutta* |  | Kinh Ví Dụ Thanh Gỗ (Kaṭṭhopamasutta) | Khóa tiêu đề theo phase4_20_headers.json là ‘Kinh Ví Dụ Thanh Gỗ (Kaṭṭhopamasutta)’. Bản tham khảo HT. Thích Minh Châu ghi ‘48.39. Cây Quay Ra Lửa (Arani)’ theo dị bản tên kinh. |
| `sn48.39:1.4` | *Sukhavedaniyaṁ, bhikkhave, phassaṁ paṭicca uppajjati sukhindriyaṁ.* |  | Này các Tỷ-kheo, do duyên xúc được cảm thọ là lạc mà lạc căn sinh khởi. | Cập nhật theo T2 (R1-01): sửa 'xúc cần được cảm thọ là ...' → 'xúc được cảm thọ là ...' cho *-vedaniya* trên cả 17 phân đoạn (24 lượt: 1.4, 1.6, 2.1, 2.3, 3.1, 3.3, 4.1, 4.3, 5.1, 5.3, 6.2, 6.4, 7.1–7.4, 7.6). |
| `sn48.39:1.5` | *So sukhitova samāno ‘sukhitosmī’ti pajānāti.* |  | Vị ấy chính khi đang ở trong trạng thái lạc, rõ biết: ‘Ta đang ở trong trạng thái lạc’. | Cập nhật theo T2 (R1-04): thêm tiểu từ 'chính' cho 'eva' trong 'sukhitova / dukkhitova / sumanova / dummanova / upekkhakova' (áp dụng cả 7 đoạn: 1.5, 2.2, 3.2, 4.2, 5.2, 6.3, 7.5); giữ 'ở trong trạng thái ...'. |
| `sn48.39:1.6` | *Tasseva sukhavedaniyassa phassassa nirodhā ‘yaṁ tajjaṁ vedayitaṁ sukhavedaniyaṁ phassaṁ paṭi...* |  | Do sự đoạn diệt của chính xúc được cảm thọ là lạc ấy, vị ấy rõ biết: ‘Cảm thọ nào sinh ra từ đó, tức lạc căn đã sinh khởi ... | Cập nhật theo T2 (R1-05): bỏ chữ dư 'tương ứng' và khôi phục tương quan 'yaṁ ... taṁ' thành 'Cảm thọ nào sinh ra từ đó, ... cảm thọ ấy' (áp dụng cả 7 đoạn: 1.6, 2.3, 3.3, 4.3, 5.3, 6.4, 7.6). |
| `sn48.39:6.1` | *Seyyathāpi, bhikkhave, dvinnaṁ kaṭṭhānaṁ saṅghaṭṭanasamodhānā usmā jāyati, tejo abhinibbatta...* |  | Ví như, này các Tỷ-kheo, do sự cọ xát và áp sát vào nhau của hai thanh gỗ, hơi nóng sinh ra, lửa phát sinh; do sự tách rời... | Cập nhật theo T2 (R1-06): 'kết hợp' → 'áp sát vào nhau', 'ngọn lửa phát sinh' → 'lửa phát sinh', và 'hơi nóng nào tương ứng sinh ra từ đó' → 'hơi nóng nào sinh ra từ đó'. |
| `sn48.39:6.4` | *Tasseva sukhavedaniyassa phassassa nirodhā ‘yaṁ tajjaṁ vedayitaṁ sukhavedaniyaṁ phassaṁ paṭi...* |  | Do sự đoạn diệt của chính xúc được cảm thọ là lạc ấy, vị ấy rõ biết: ‘Cảm thọ nào sinh ra từ đó, tức lạc căn sinh khởi do ... | Bảo toàn khác biệt thì trong nguyên bản Mahāsaṅgīti: các đoạn 1.6–5.3 dùng quá khứ phân từ ‘uppannaṁ’ (đã sinh khởi), còn 6.4 và 7.6 dùng động từ hiện tại ‘uppajjati’ (sinh khởi). |

### SN 48.40 — Kinh Không Theo Thứ Tự (Uppaṭipāṭikasutta) (*Uppaṭipāṭikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.40:0.3` | *Uppaṭipāṭikasutta* |  | Kinh Không Theo Thứ Tự (Uppaṭipāṭikasutta) | Khóa tiêu đề theo phase4_20_headers.json là ‘Kinh Không Theo Thứ Tự (Uppaṭipāṭikasutta)’, sửa lỗi tiêu đề bị cắt cụt sai nghĩa trong bản số hóa tham khảo HT. Thích Minh Châu. Thứ tự năm căn ở 1.3 là khổ, ưu, lạc, hỷ, xả (đảo so với thứ tự chuẩn ở sn48.39:1.3) để tương ứng tiến trình đoạn diệt qua 4 Thiền và Diệt thọ tưởng định. |
| `sn48.40:1.4` | *Idha, bhikkhave, bhikkhuno appamattassa ātāpino pahitattassa viharato uppajjati dukkhindriyaṁ.* |  | Ở đây, này các Tỷ-kheo, trong khi vị Tỷ-kheo sống không phóng dật, nhiệt tâm, quyết tâm, khổ căn sinh khởi. | Dịch ‘pahitattassa’ là ‘quyết tâm’ (theo NCPED: resolute, intent, self-determined), tránh trùng lặp với ‘ātāpino’ (nhiệt tâm). |
| `sn48.40:1.5` | *So evaṁ pajānāti:* |  | Vị ấy rõ biết như sau: | Cập nhật theo T2 (R1-07): đồng bộ 'Vị ấy biết rõ như sau:' → 'Vị ấy rõ biết như sau:' cho 'pajānāti' trên cả 5 đoạn (1.5, 2.2, 3.2, 4.2, 5.2). |
| `sn48.40:1.6` | *‘uppannaṁ kho me idaṁ dukkhindriyaṁ, tañca kho sanimittaṁ sanidānaṁ sasaṅkhāraṁ sappaccayaṁ.* |  | ‘Khổ căn này đã sinh khởi nơi ta, và khổ căn ấy có tướng, có nhân, có hành, có duyên. | Hiệu đính phạm vi dấu ngoặc trực tiếp theo Mahāsaṅgīti: ngoặc ‘ mở ở 1.6 và chỉ đóng sau ‘uppajjissatī’ ở 1.7 (bản tham khảo Minh Châu đóng sớm sau ‘nơi ta’). Giữ chuẩn thuật ngữ ‘sasaṅkhāraṁ’ là ‘có hành’ theo Từ điển v1.1.0-LOCKED (cùng pattern ở 2.3–2.4, 3.3–3.4, 4.3–4.4, 5.3–5.4). |
| `sn48.40:1.8` | *So dukkhindriyañca pajānāti, dukkhindriyasamudayañca pajānāti, dukkhindriyanirodhañca pajānā...* |  | Vị ấy rõ biết khổ căn, rõ biết sự tập khởi của khổ căn, rõ biết sự đoạn diệt của khổ căn, và rõ biết nơi mà khổ căn đã sin... | Cập nhật theo T2 (R1-03): thêm từ chỉ định 'ấy' sau 'đã sinh khởi' để rõ ranh giới chủ–vị trong cả 15 đoạn (1.8–1.9, 1.11, 2.5–2.6, 2.8, 3.5–3.6, 3.8, 4.5–4.6, 4.8, 5.5–5.6, 5.8). |
| `sn48.40:1.10` | *Idha, bhikkhave, bhikkhu vivicceva kāmehi vivicca akusalehi dhammehi savitakkaṁ savicāraṁ vi...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo ly dục, ly các pháp bất thiện, chứng đạt và an trú Thiền thứ nhất, một trạng thái có tầ... | Cập nhật theo T2 (R1-08, R1-02, R1-11): đổi dấu phẩy cuối thành ';' ở cả 5 đoạn (1.10, 2.7, 3.7, 4.7, 5.7); sửa 3.7 'và thân cảm nhận lạc thọ;' → 'và cảm nhận lạc nơi thân;' (khớp sn48.10:4.5); sửa 4.7 'trước đó' → 'ngay từ trước đó' (pubbeva). |
| `sn48.40:1.12` | *Ayaṁ vuccati, bhikkhave, ‘bhikkhu aññāsi dukkhindriyassa nirodhaṁ, tadatthāya cittaṁ upasaṁh...* |  | Này các Tỷ-kheo, vị này được gọi là ‘vị Tỷ-kheo đã thấu hiểu sự đoạn diệt của khổ căn và hướng tâm đến mục đích ấy’. | Cập nhật theo T2 (R1-09): đổi 'đã rõ biết' → 'đã thấu hiểu' cho 'aññāsi' trên cả 5 đoạn (1.12, 2.9, 3.9, 4.9, 5.9) để phân biệt với 'pajānāti' ('rõ biết'). |
| `sn48.40:5.7` | *Idha, bhikkhave, bhikkhu sabbaso nevasaññānāsaññāyatanaṁ samatikkamma saññāvedayitanirodhaṁ ...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo vượt qua hoàn toàn Phi tưởng phi phi tưởng xứ, chứng đạt và an trú Diệt thọ tưởng định; | Nguyên bản dùng ‘saññāvedayitanirodhaṁ’ (nghĩa đen: sự đoạn diệt tưởng và thọ; mn59_b01_final dùng ‘Diệt thọ tưởng’); dịch ‘Diệt thọ tưởng định’ theo thuật ngữ Nikāya quen thuộc và yêu cầu đồng bộ của lô sn48_b05. |
| `sn48.40:6.1` | *Suddhikañca soto arahā,* |  | Thanh Tịnh, Dự Lưu, A-la-hán, | Dịch đủ bốn câu kệ uddāna cuối phẩm 4 (bản tham khảo Minh Châu lược bỏ), khớp đầy đủ mười tên kinh của phẩm Sukhindriyavagga trong phase4_20_headers.json (sn48.31–48.40). |

### SN 48.41 — Kinh Pháp Già (Jarādhammasutta) (*Jarādhammasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.41:1.2` | *ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati pubbārāme migāramātupāsāde.* |  | Một thời, Thế Tôn trú tại Xá-vệ, ở Đông Viên (Pubbārāma), trong ngôi lầu của mẹ Migāra (Migāramātupāsāda). | Giữ tên Việt quen thuộc kèm nguyên danh Pāli theo yêu cầu lô và nhất quán với mn107: Xá-vệ, Đông Viên (Pubbārāma), ngôi lầu của mẹ Migāra (Migāramātupāsāda). |
| `sn48.41:2.1` | *Atha kho āyasmā ānando yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavantaṁ abhivādetvā bha...* |  | Rồi Tôn giả Ānanda đi đến chỗ Thế Tôn; sau khi đến, đảnh lễ Thế Tôn, và trong khi lấy tay xoa bóp các chi thể của Thế Tôn,... | Số nhiều gattāni dịch là các chi thể; anomajjanto (anu + √majj) dịch là xoa bóp nhẹ bằng tay. |
| `sn48.41:2.3` | *Na cevaṁ dāni, bhante, bhagavato tāva parisuddho chavivaṇṇo pariyodāto, sithilāni ca gattāni...* |  | Nay, bạch Thế Tôn, màu da của Thế Tôn chẳng còn thanh tịnh và sáng trong như trước, các chi thể đều chùng nhão và đầy nếp ... | Dịch sát aññathattaṁ là sự biến đổi khác đi thay vì suy thoái; năm giác quan khóa chuẩn nhãn căn, nhĩ căn, tỷ căn, thiệt căn, thân căn. |
| `sn48.41:5.1` | *“Dhī taṁ jammi jare atthu,* |  | “Đáng khinh thay! Hỡi tuổi già thấp hèn kia, | Khóa đúng dhī = Đáng khinh thay!; jammi (nữ tính hô cách của jamma) = thấp hèn. |
| `sn48.41:6.2` | *sopi maccuparāyaṇo;* |  | Người ấy cũng lấy cái chết làm đích đến; | Dịch sát cấu trúc parāyaṇa là lấy cái chết làm đích đến, tương đồng sắc thái với nibbānaparāyaṇaṁ (sn48.42) và amataparāyaṇaṁ (sn48.44). |
| `sn48.41:6.3` | *Na kiñci parivajjeti,* |  | Chẳng chừa lại ai hay vật gì, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 48.42 — Kinh Bà-la-môn Uṇṇābha (Uṇṇābhabrāhmaṇasutta) (*Uṇṇābhabrāhmaṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.42:1.3` | *Sammodanīyaṁ kathaṁ sāraṇīyaṁ vītisāretvā ekamantaṁ nisīdi. Ekamantaṁ nisinno kho uṇṇābho br...* |  | Sau khi trao đổi những lời chào hỏi thân hữu và đáng ghi nhớ, ông ngồi xuống một bên. Ngồi xuống một bên, Bà-la-môn Uṇṇābh... | Dùng thưa với Thế Tôn (không dùng bạch) vì Bà-la-môn Uṇṇābha trong hội thoại sau đó gọi là bho gotama (trước quy y). |
| `sn48.42:2.1` | *“Pañcimāni, bho gotama, indriyāni nānāvisayāni nānāgocarāni, na aññamaññassa gocaravisayaṁ p...* |  | “Thưa Tôn giả Gotama, năm căn này có cảnh giới khác nhau, hành xứ khác nhau, và không lãnh thọ hành xứ, cảnh giới của nhau. | Xuyên suốt các câu hỏi của Uṇṇābha (2.1, 2.4, 4.1, 4.3, 4.5, 4.7), dịch bho gotama là thưa Tôn giả Gotama, tách bạch với bhante = bạch Thế Tôn của các Tỷ-kheo ở 6.3. |
| `sn48.42:3.4` | *Imesaṁ kho, brāhmaṇa, pañcannaṁ indriyānaṁ nānāvisayānaṁ nānāgocarānaṁ na aññamaññassa gocar...* |  | Này Bà-la-môn, đối với năm căn có cảnh giới khác nhau, hành xứ khác nhau, và không lãnh thọ hành xứ, cảnh giới của nhau nà... | Dịch thống nhất mano = ý và paṭisaraṇaṁ = chỗ nương tựa chung cho năm giác quan; ở 4.8 accayāsi ... pañhaṁ giữ nghĩa hỏi vượt quá giới hạn. |
| `sn48.42:4.9` | *Nibbānogadhañhi, brāhmaṇa, brahmacariyaṁ vussati nibbānaparāyaṇaṁ nibbānapariyosānan”ti.* |  | Bởi vì, này Bà-la-môn, đời sống phạm hạnh được thực hành là để thể nhập Niết-bàn, hướng đến Niết-bàn và kết thúc nơi Niết-... | Chuẩn hóa cụm ba từ ngữ ogadha / parāyaṇa / pariyosāna là thể nhập / hướng đến / kết thúc nơi, dùng đồng bộ với amatogadhaṁ ở sn48.44. |
| `sn48.42:6.2` | *“seyyathāpi, bhikkhave, kūṭāgāre vā kūṭāgārasālāyaṁ vā pācīnavātapānā sūriye uggacchante vāt...* |  | “Này các Tỷ-kheo, ví như trong một ngôi nhà có nóc nhọn hay giảng đường có nóc nhọn, có cửa sổ hướng Đông; khi mặt trời mọ... | Dịch kūṭāgāra = ngôi nhà có nóc nhọn, kūṭāgārasālā = giảng đường có nóc nhọn, và pācīnavātapānā = có cửa sổ hướng Đông. |

### SN 48.43 — Kinh Sāketa (Sāketasutta) (*Sāketasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.43:1.2` | *ekaṁ samayaṁ bhagavā sākete viharati añjanavane migadāye.* |  | Một thời, Thế Tôn trú tại Sāketa, ở rừng Añjana (Añjanavana), tại Vườn Nai. | Giữ nguyên danh Sāketa, kèm đúng Añjanavana sau rừng Añjana theo TM, và Vườn Nai cho Migadāya theo từ điển khóa. |
| `sn48.43:1.4` | *“atthi nu kho, bhikkhave, pariyāyo yaṁ pariyāyaṁ āgamma yāni pañcindriyāni tāni pañca balāni...* |  | “Này các Tỷ-kheo, có chăng một phương diện mà nương vào phương diện ấy, những gì là năm căn thì trở thành năm lực, và nhữn... | Dịch thống nhất pariyāya là pháp môn (bao hàm phương cách phân định một dòng hay hai dòng trong ví dụ hòn đảo giữa sông). |
| `sn48.43:2.1` | *“Bhagavaṁmūlakā no, bhante, dhammā bhagavaṁnettikā bhagavaṁpaṭisaraṇā. Sādhu vata, bhante, b...* |  | “Bạch Thế Tôn, các pháp của chúng con lấy Thế Tôn làm gốc rễ, lấy Thế Tôn làm người dẫn đạo, lấy Thế Tôn làm chỗ nương tựa... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn48.43:4.2` | *Yaṁ, bhikkhave, saddhindriyaṁ taṁ saddhābalaṁ, yaṁ saddhābalaṁ taṁ saddhindriyaṁ;* |  | Này các Tỷ-kheo, cái gì là tín căn thì cái ấy là tín lực, cái gì là tín lực thì cái ấy là tín căn; | Khóa chuẩn năm căn (tín, tấn, niệm, định, tuệ căn) đối ứng năm lực (tín, tấn, niệm, định, tuệ lực). |
| `sn48.43:5.2` | *Yañca, bhikkhave, tassa dīpassa purimante udakaṁ, yañca pacchimante udakaṁ—* |  | Này các Tỷ-kheo, phần nước ở phía Đông hòn đảo ấy và phần nước ở phía Tây hòn đảo ấy— | Do sông xuôi về phương Đông nên purimanta (đầu trước) là phía Đông và pacchimanta (đầu sau) là phía Tây của hòn đảo. |

### SN 48.44 — Kinh Cổng Đông (Pubbakoṭṭhakasutta) (*Pubbakoṭṭhakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.44:1.2` | *ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati pubbakoṭṭhake.* |  | Một thời, Thế Tôn trú tại Xá-vệ, ở Cổng Đông (Pubbakoṭṭhaka). | Dịch Cổng Đông (Pubbakoṭṭhaka) khớp tiêu đề khóa 0.3 và giữ nguyên danh Pāli. |
| `sn48.44:1.5` | *saddhindriyaṁ bhāvitaṁ bahulīkataṁ amatogadhaṁ hoti amataparāyaṇaṁ amatapariyosānaṁ …pe… pañ...* |  | tín căn được tu tập, làm cho sung mãn thì thể nhập Bất tử, hướng đến Bất tử, kết thúc nơi Bất tử … tuệ căn được tu tập, là... | Giữ dấu lược … tương ứng vị trí …pe… trong nguyên bản Pāli (cũng như ở 2.2, 2.4, 2.6, 2.8, 3.3, 3.5 và sn48.43:2.1), không tự ý khai triển vượt bản gốc. |
| `sn48.44:2.3` | *Yesañhetaṁ, bhante, aññātaṁ assa adiṭṭhaṁ aviditaṁ asacchikataṁ aphassitaṁ paññāya, te tatth...* |  | Bạch Thế Tôn, đối với những ai mà điều này chưa được biết, chưa được thấy, chưa được rõ, chưa được chứng ngộ, chưa được th... | Dịch aphassitaṁ là chưa được thể nghiệm (thay vì chưa tiếp xúc/cảm thọ) để tránh nhầm với thuật ngữ xúc (phassa) và thọ (vedanā). |

### SN 48.45 — Kinh Đông Phương Viên Thứ Nhất (Paṭhamapubbārāmasutta) (*Paṭhamapubbārāmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.45:1.2` | *ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati pubbārāme migāramātupāsāde.* |  | Một thời, Thế Tôn trú tại Xá-vệ, ở Đông Viên (Pubbārāma), trong ngôi lầu của mẹ Migāra (Migāramātupāsāda). | Giữ nhất quán quy ước địa danh song ngữ với sn48.41:1.2 (sn48_b06) và TM: 'Đông Viên (Pubbārāma), trong ngôi lầu của mẹ Migāra (Migāramātupāsāda)'; tiêu đề khóa 0.3 dùng 'Đông Phương Viên'. |
| `sn48.45:2.1` | *“Bhagavaṁmūlakā no, bhante, dhammā …pe…* |  | “Bạch Thế Tôn, các pháp của chúng con lấy Thế Tôn làm cội nguồn…” | Đính chính ghi nhận MS gốc: câu 2.1 có ngoặc mở “ nhưng thiếu ngoặc đóng ” sau …pe… (cùng với 1.4/1.5 và 2.2/2.6 khiến toàn bài có 3 ngoặc mở “ và 2 ngoặc đóng ”). Đã phục hồi ngoặc đóng ” cuối câu 2.1 theo đúng cấu trúc hội thoại và TM để cân bằng diff=0/0. |
| `sn48.45:2.4` | *Katamassa ekassa paññindriyassa paññavato, bhikkhave, ariyasāvakassa tadanvayā saddhā saṇṭhā...* |  | Thế nào là một? Tuệ căn. Này các Tỷ-kheo, với vị Thánh đệ tử có trí tuệ, tín theo đó được an trú, tấn theo đó được an trú,... | MS gốc khuyết dấu câu sau 'Katamassa ekassa' và 'paññindriyassa'; đã tách mạch 'Thế nào là một? Tuệ căn.' và dịch 'tadanvayā … saṇṭhāti' là 'theo đó được an trú'. |

### SN 48.46 — Kinh Đông Phương Viên Thứ Hai (Dutiyapubbārāmasutta) (*Dutiyapubbārāmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.46:2.1` | *“Bhagavaṁmūlakā no, bhante, dhammā …pe…* |  | “Bạch Thế Tôn, các pháp của chúng con lấy Thế Tôn làm cội nguồn…” | MS gốc có ngoặc mở “ nhưng thiếu ngoặc đóng ” sau …pe… (toàn bài 3 “ / 2 ”). Đã phục hồi ngoặc đóng ” cuối câu 2.1 theo đúng cấu trúc hội thoại và TM để cân bằng diff=0/0. |

### SN 48.47 — Kinh Đông Phương Viên Thứ Ba (Tatiyapubbārāmasutta) (*Tatiyapubbārāmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.47:2.1` | *“Bhagavaṁmūlakā no, bhante, dhammā …pe…* |  | “Bạch Thế Tôn, các pháp của chúng con lấy Thế Tôn làm cội nguồn…” | MS gốc có ngoặc mở “ nhưng thiếu ngoặc đóng ” sau …pe… (toàn bài 3 “ / 2 ”). Đã phục hồi ngoặc đóng ” cuối câu 2.1 theo đúng cấu trúc hội thoại và TM để cân bằng diff=0/0. |

### SN 48.48 — Kinh Đông Phương Viên Thứ Tư (Catutthapubbārāmasutta) (*Catutthapubbārāmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.48:2.1` | *“Bhagavaṁmūlakā no, bhante, dhammā …pe…* |  | “Bạch Thế Tôn, các pháp của chúng con lấy Thế Tôn làm cội nguồn…” | MS gốc có ngoặc mở “ nhưng thiếu ngoặc đóng ” sau …pe… (toàn bài 3 “ / 2 ”). Đã phục hồi ngoặc đóng ” cuối câu 2.1 theo đúng cấu trúc hội thoại và TM để cân bằng diff=0/0. |

### SN 48.49 — Kinh Piṇḍolabhāradvāja (Piṇḍolabhāradvājasutta) (*Piṇḍolabhāradvājasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.49:1.2` | *ekaṁ samayaṁ bhagavā kosambiyaṁ viharati ghositārāme.* |  | Một thời, Thế Tôn trú tại Kosambī, trong khu vườn Ghosita (Ghositārāma). | Giữ 'Kosambī' và bổ sung Pāli '(Ghositārāma)' sau 'khu vườn Ghosita' (TM) cho thống nhất quy ước địa danh với sn48.45:1.2. |
| `sn48.49:1.4` | *“khīṇā jāti, vusitaṁ brahmacariyaṁ, kataṁ karaṇīyaṁ, nāparaṁ itthattāyāti pajānāmī”ti.* |  | “‘Sinh đã tận, Phạm hạnh đã thành, việc cần làm đã làm, không còn trở lui trạng thái này nữa’, tôi rõ biết như vậy.” | MS gốc chỉ dùng một lớp ngoặc kép “...” (không lồng ‘...’ như 2.2, 2.4, 3.2, 3.6, 3.12); đã giữ nguyên cấu trúc một lớp ngoặc kép trung thực với MS gốc. |
| `sn48.49:3.11` | *‘Jātijarāmaraṇaṁ khayan’ti kho, bhikkhave, sampassamānena piṇḍolabhāradvājena bhikkhunā aññā...* |  | Này các Tỷ-kheo, do thấy rõ ‘sự đoạn tận sinh, già, chết’ mà Tỷ-kheo Piṇḍolabhāradvāja tuyên bố chánh trí: | Cụm 'jātijarāmaraṇaṁ khayaṁ' dịch 'sự đoạn tận sinh, già, chết' để liên kết chặt với mạch hỏi–đáp 'kimantāni / khayantāni' ở 3.7–3.10. |

### SN 48.50 — Kinh Āpaṇa (Āpaṇasutta) (*Āpaṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.50:1.4` | *“yo so, sāriputta, ariyasāvako tathāgate ekantagato abhippasanno, na so tathāgate vā tathāga...* |  | “Này Xá-lợi-phất, vị Thánh đệ tử nào đã nhất hướng, tịnh tín nơi Như Lai, vị ấy không thể ngờ vực hay hoài nghi đối với Nh... | Dịch sát 'đã nhất hướng, tịnh tín nơi Như Lai' (dùng chính tả chuẩn 'nhất', không dạng cũ của 'nhất'); 'tathāgatasāsane' dịch 'giáo pháp của Như Lai'. |
| `sn48.50:3.1` | *Saddhassa hi, bhante, ariyasāvakassa āraddhavīriyassa etaṁ pāṭikaṅkhaṁ yaṁ satimā bhavissati...* |  | Bạch Thế Tôn, thật vậy, đối với vị Thánh đệ tử có lòng tin, tinh cần tinh tấn, có thể mong đợi rằng vị ấy sẽ có niệm, thàn... | Dịch 'anussaritā' là 'tùy niệm' đúng bảng thuật ngữ khóa cứng (tách biệt với 'manasikāra' = 'tác ý'); lặp lại chuẩn xác ở 8.1. |
| `sn48.50:5.3` | *Pubbakoṭi na paññāyati avijjānīvaraṇānaṁ sattānaṁ taṇhāsaṁyojanānaṁ sandhāvataṁ saṁsarataṁ.* |  | Điểm khởi đầu của các chúng sinh bị vô minh che lấp, bị khát ái trói buộc, đang rong ruổi và luân chuyển, không thể thấy r... | dict_lookup.json khớp nhầm đồng âm 'sattānaṁ -> satta' (số bảy), nhưng ngữ cảnh chắc chắn là 'các chúng sinh' (dùng chính tả chuẩn 'sinh', không dạng cũ của 'sinh'); lặp lại ở 10.3. |
| `sn48.50:5.5` | *sabbasaṅkhārasamatho sabbūpadhipaṭinissaggo taṇhākkhayo virāgo nirodho nibbānaṁ.* |  | sự lắng dịu tất cả các hành, sự từ bỏ tất cả sinh y, sự đoạn tận khát ái, ly tham, đoạn diệt, Niết-bàn. | Tuân thủ thuật ngữ khóa cứng và chính tả toàn dân: 'các hành', 'sinh y' (không dạng cũ của 'sinh'), 'khát ái', 'Niết-bàn'; lặp lại ở 10.5. |
| `sn48.50:12.1` | *Jarā uṇṇābho brāhmaṇo,* |  | Kinh Già, Bà-la-môn Uṇṇābha, | Kệ tóm tắt (uddāna) cuối phẩm 5 Jarāvagga đã chuyển dịch đủ 4 dòng tương ứng đủ 10 bài kinh (sn48.41–48.50): Già, Bà-la-môn Uṇṇābha, Sāketa, Cổng Đông, bốn kinh Đông Phương Viên, Piṇḍola và Āpaṇa. |

### SN 48.51 — Kinh Sālā (Sālasutta) (*Sālasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.51:1.5` | *evameva kho, bhikkhave, ye keci bodhipakkhiyā dhammā, paññindriyaṁ tesaṁ aggamakkhāyati, yad...* |  | cũng vậy, này các Tỷ-kheo, phàm có pháp nào thuộc Bồ-đề phần, tuệ căn được gọi là tối thượng trong các pháp ấy, tức là—để ... | Thống nhất 'bodhipakkhiyā dhammā' là 'các pháp thuộc Bồ-đề phần' (đồng bộ tên Phẩm 7 Bodhipakkhiyavagga = 'Phẩm Bồ-đề Phần'), phân biệt 'yadidaṁ—bodhāya' ('để giác ngộ') với 'bodhāya saṁvattati' ('đưa đến giác ngộ'). |

### SN 48.52 — Kinh Mallika (Mallikasutta) (*Mallikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.52:2.4` | *Yato ca kho, bhikkhave, ariyasāvakassa ariyañāṇaṁ uppannaṁ hoti, atha catunnaṁ indriyānaṁ …p...* |  | Nhưng khi nào, này các Tỷ-kheo, Thánh trí đã sinh khởi nơi vị Thánh đệ tử, thì khi ấy bốn căn … được an trụ. | Bảo toàn dấu lược … theo nguyên bản Pāli …pe… (lược cụm 'saṇṭhiti hoti, atha catunnaṁ indriyānaṁ' tương ứng câu 1.5). |

### SN 48.53 — Kinh Hữu Học (Sekhasutta) (*Sekhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.53:1.2` | *ekaṁ samayaṁ bhagavā kosambiyaṁ viharati ghositārāme.* |  | Một thời, Thế Tôn trú tại Kosambī, trong khu vườn Ghositārāma. | TM ghi 'khu vườn Ghosita'; bản T1 giữ chính tả Pāli 'Ghositārāma' (thống nhất danh từ riêng: 'khu vườn Ghositārāma'). |
| `sn48.53:2.1` | *“Bhagavaṁmūlakā no, bhante, dhammā …pe…* |  | “Bạch Thế Tôn, các pháp của chúng con lấy Thế Tôn làm cội nguồn …” | Lỗi thiếu dấu ngoặc kép trong nguyên bản MS ở sn48.53 (Sekhasutta): trong toàn bài sn48.53 của pali_root.json có 3 ngoặc mở “ (tại 1.4, 2.1, 2.2) nhưng chỉ có 2 ngoặc đóng ” (tại 1.4, 7.4), tức lệch +1 ngoặc mở (thiếu 1 ngoặc đóng ” cho lời thưa của chư Tỷ-kheo bị lược …pe… ở 2.1). Còn dấu ” cuối 7.4 đóng đúng cặp với ngoặc mở “ tại 2.2 (lời Thế Tôn giảng từ 2.2 đến 7.4). Đã phục hồi dấu ngoặc đóng ” ở cuối 2.1 (khớp TM và EN Sujato), không chèn thêm “ dư vào 7.4, đưa tổng ngoặc kép toàn bài sn48.53 về cân bằng tuyệt đối “/” = 3/3 (diff=0/0) và ‘/’ = 18/18 (diff=0/0). |
| `sn48.53:7.3` | *imāni kho cha indriyāni sabbena sabbaṁ sabbathā sabbaṁ aparisesaṁ nirujjhissanti, aññāni ca ...* |  | chính sáu căn này sẽ diệt hoàn toàn, theo mọi cách thức, trọn vẹn không còn dư sót, và sáu căn khác sẽ không sinh khởi ở b... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 48.55 — Kinh Lõi Cây (Sārasutta) (*Sārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.55:1.9` | *Seyyathāpi, bhikkhave, ye keci sāragandhā, lohitacandanaṁ tesaṁ aggamakkhāyati;* |  | Ví như, này các Tỷ-kheo, phàm có những loại hương lõi gỗ nào, chiên-đàn đỏ được gọi là tối thượng trong các loại ấy; | TM lệch chữ giữa 1.1 ('loại hương lõi gỗ nào') và 1.9 ('lõi gỗ tỏa hương nào') dù Pāli giống hệt nhau; bản T1 thống nhất cả 1.1 và 1.9 là 'những loại hương lõi gỗ nào'. |

### SN 48.56 — Kinh An Trú (Patiṭṭhitasutta) (*Patiṭṭhitasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.56:1.11` | *Evampi kho, bhikkhave, ekadhamme patiṭṭhitassa bhikkhuno pañcindriyāni bhāvitāni honti subhā...* |  | Như vậy, này các Tỷ-kheo, đối với vị Tỷ-kheo an trú trong một pháp, năm căn được tu tập, được khéo tu tập.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 48.57 — Kinh Phạm Thiên Sahampati (Sahampatibrahmasutta) (*Sahampatibrahmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.57:3.4` | *So khvāhaṁ, bhante, imesaṁyeva pañcannaṁ indriyānaṁ bhāvitattā bahulīkatattā kāmesu kāmaccha...* |  | Và con, bạch Thế Tôn, nhờ tu tập và làm cho sung mãn chính năm căn này, sau khi trừ bỏ dục tham nơi các dục, khi thân hoại... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 48.58 — Kinh Hang Heo Rừng (Sūkarakhatasutta) (*Sūkarakhatasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.58:1.1` | *Ekaṁ samayaṁ bhagavā rājagahe viharati gijjhakūṭe pabbate sūkarakhatāyaṁ.* |  | Một thời, Thế Tôn trú tại thành Vương Xá, trên núi Gijjhakūṭa, tại hang Sūkarakhatā (Hang Heo Rừng). | Rājagaha chuẩn hóa 'thành Vương Xá' theo bảng từ điển v1.1.0-LOCKED; giữ nguyên dấu phụ Pāli 'Gijjhakūṭa' và 'Sūkarakhatā' theo quy cách lô. |
| `sn48.58:2.9` | *Eso hi, sāriputta, anuttaro yogakkhemo yaṁ sampassamāno khīṇāsavo bhikkhu tathāgate vā tathā...* |  | Này Xá-lợi-phất, chính đây là sự an ổn vô thượng khỏi các ách phược, mà do thấy rõ điều ấy, vị Tỷ-kheo lậu tận tiếp tục bà... | Nguyên bản MS dính lỗi dư tiếp vĩ ngữ trích dẫn 'pavattatīti.' dù không có ngoặc đóng ” (lời Thế Tôn tiếp nối liền sang câu hỏi 3.1 và mới đóng ” ở 3.1). Bản T1 giữ mạch hội thoại liền nhau 2.8–3.1, cân bằng ngoặc toàn bài sn48.58 “/” = 7/7 (diff=0/0). |

### SN 48.59 — Kinh Sinh Khởi Thứ Nhất (Paṭhamauppādasutta) (*Paṭhamauppādasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.59:1.4` | *Saddhindriyaṁ, vīriyindriyaṁ, satindriyaṁ, samādhindriyaṁ, paññindriyaṁ—* |  | Tín căn, tấn căn, niệm căn, định căn, tuệ căn— | TM dùng rút gọn 'tấn căn' ở sn48.59:1.4 và sn48.60:1.3; bản T1 chuẩn hóa toàn lô thành 'tinh tấn căn' cho khớp sn48.53:5.2, 6.3 và sn48.58:2.3. |

### SN 48.60 — Kinh Sinh Khởi Thứ Hai (Dutiyauppādasutta) (*Dutiyauppādasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.60:2.1` | *Sālaṁ mallikaṁ sekho ca,* |  | Kinh Sālā, Mallika và Hữu Học, | Dịch đầy đủ kệ tóm tắt (uddāna) cuối Phẩm 6 (2.0–2.4) bám sát 10 tên kinh của Phẩm Hang Heo Rừng. |

### SN 48.63 — Kinh Liễu Tri (Pariññāsutta) (*Pariññāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.63:1.1` | *“Pañcimāni, bhikkhave, indriyāni bhāvitāni bahulīkatāni addhānapariññāya saṁvattanti.* |  | “Này các Tỷ-kheo, năm căn này khi được tu tập, được làm cho sung mãn, đưa đến liễu tri hành lộ. | Thống nhất dịch addhānapariññā là 'liễu tri hành lộ' (chặng đường thời gian/luân hồi), đồng bộ với sn45.42-47:1.5 và sn45.48:2.2. |

### SN 48.64 — Kinh Lậu Tận (Āsavakkhayasutta) (*Āsavakkhayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.64:1.4` | *imāni kho, bhikkhave, pañcindriyāni bhāvitāni bahulīkatāni āsavānaṁ khayāya saṁvattantīti.* |  | này các Tỷ-kheo, năm căn này khi được tu tập, được làm cho sung mãn, đưa đến đoạn tận các lậu hoặc. | Nguyên bản Mahāsaṅgīti không đóng ngoặc kép tại 1.4 (và không mở ngoặc tại 2.1), chỉ đóng ngoặc kép tại 2.4 để giữ trọn mạch lời dạy. Bản dịch bảo toàn đúng cấu trúc ngoặc kép này để diff=0/0. |

### SN 48.65 — Kinh Hai Quả (Paṭhamaphalasutta) (*Paṭhamaphalasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.65:1.6` | *diṭṭheva dhamme aññā, sati vā upādisese anāgāmitā”ti.* |  | chánh trí ngay trong hiện tại, hoặc nếu còn dư y thì chứng quả Bất hoàn.” | Hiệu chỉnh thuật ngữ từ bản TM 'Bất Lai' sang 'Bất hoàn' để đồng bộ nội bộ SN 46–48 (sn46.57/76, sn47.36:1.9, sn48.12–14/18). |

### SN 48.66 — Kinh Bảy Lợi Ích (Dutiyaphalasutta) (*Dutiyaphalasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.66:1.9` | *No ce diṭṭheva dhamme aññaṁ ārādheti, no ce maraṇakāle aññaṁ ārādheti, atha pañcannaṁ orambh...* |  | Nếu không chứng đạt chánh trí ngay trong hiện tại, nếu không chứng đạt chánh trí vào lúc lâm chung, thì do đoạn tận năm hạ... | Bảo toàn sát nguyên bản Pāli không có từ 'paṭikacca' ở 1.9 (khác với 1.7–1.8 có 'paṭikacca' = 'sớm'). |
| `sn48.66:1.10` | *upahaccaparinibbāyī hoti,* |  | là bậc Bát-niết-bàn sau nửa thọ mạng, | Đồng bộ 'bậc Bát-niết-bàn sau nửa thọ mạng' theo chuẩn sn48_b02 (sn48.15–17) và sn48_b03 (sn48.24); chuỗi 5 bậc Bất hoàn (1.9–1.13) cũng đồng bộ 'Trung gian Bát-niết-bàn', 'Vô hành Bát-niết-bàn', 'Hữu hành Bát-niết-bàn', 'Thượng lưu hướng đến cõi Sắc Cứu Cánh' (Akaniṭṭha). |

### SN 48.67 — Kinh Cây Thứ Nhất (Paṭhamarukkhasutta) (*Paṭhamarukkhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.67:1.1` | *“Seyyathāpi, bhikkhave, ye keci jambudīpakā rukkhā, jambū tesaṁ aggamakkhāyati;* |  | “Cũng ví như, này các Tỷ-kheo, phàm có những loài cây nào thuộc cõi Diêm-phù-đề, cây jambū được xưng tụng là tối thượng tr... | Dịch jambudīpakā / jambū là 'cõi Diêm-phù-đề / cây diêm-phù' để giữ âm vang từ nguyên song ứng với nguyên bản Pāli (tương ứng danh pháp cõi Diêm-phù-đề trong DN 16, 26, 30, Snp 3.7). |

### SN 48.68 — Kinh Cây Thứ Hai (Dutiyarukkhasutta) (*Dutiyarukkhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.68:1.1` | *“Seyyathāpi, bhikkhave, ye keci devānaṁ tāvatiṁsānaṁ rukkhā, pārichattako tesaṁ aggamakkhāyati;* |  | “Cũng ví như, này các Tỷ-kheo, phàm có những loài cây nào thuộc chư Thiên cõi Đao Lợi, cây pārichattaka được xưng tụng là ... | Giữ tên Pāli chuẩn dấu phụ 'cây pārichattaka' (cây ba-lợi-chất/hoa san hô của chư Thiên cõi Đao Lợi) đúng chính tả Bilara (ch đơn 'ch'), nối mạch quy ước snp1.3:30.2. |

### SN 48.69 — Kinh Cây Thứ Ba (Tatiyarukkhasutta) (*Tatiyarukkhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.69:1.1` | *“Seyyathāpi, bhikkhave, ye keci asurānaṁ rukkhā, cittapāṭali tesaṁ aggamakkhāyati;* |  | “Cũng ví như, này các Tỷ-kheo, phàm có những loài cây nào thuộc các A-tu-la, cây cittapāṭali được xưng tụng là tối thượng ... | Giữ tên Pāli chuẩn dấu phụ 'cây cittapāṭali' (cây pāṭali sặc sỡ của các A-tu-la); 'asurānaṁ' đồng bộ 'các A-tu-la' theo SN 11. |

### SN 48.70 — Kinh Cây Thứ Tư (Catuttharukkhasutta) (*Catuttharukkhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.70:1.1` | *“Seyyathāpi, bhikkhave, ye keci supaṇṇānaṁ rukkhā, kūṭasimbalī tesaṁ aggamakkhāyati;* |  | “Cũng ví như, này các Tỷ-kheo, phàm có những loài cây nào thuộc loài Kim Sí Điểu, cây kūṭasimbalī được xưng tụng là tối th... | Giữ tên Pāli chuẩn dấu phụ 'cây kūṭasimbalī' (cây bông gòn đỏ của loài Kim Sí Điểu); 'supaṇṇānaṁ' đồng bộ 'loài Kim Sí Điểu' theo SN 30 (Supaṇṇasaṁyutta). Bám sát 4 cây trong nguyên bản SN 48.67–70 (jambū, pārichattaka, cittapāṭali, kūṭasimbalī). |
| `sn48.70:2.1` | *Saṁyojanā anusayā,* |  | Kiết Sử cùng với Tùy Miên, | Dịch trọn 4 câu kệ uddāna cuối phẩm 7, khớp đủ 10 bài (Kiết Sử, Tùy Miên, Liễu Tri, Lậu Tận, hai kinh Quả, bốn kinh Cây) và giữ nguyên câu TM tại 2.0 và 2.4. |

### SN 48.71–82 — Các Kinh Hướng Đông (Pācīnādisutta) (*Pācīnādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.71-82:1.10` | *Dvādasamaṁ.* |  | Kinh thứ mười hai. | Dịch sát số thứ tự Pāli dvādasamaṁ = thứ mười hai (Kinh thứ mười hai). |
| `sn48.71-82:2.2` | *cha ninnā ca samuddato;* |  | và sáu kinh thiên về biển; | Đồng bộ kiểu chữ thường đầu dòng sau dấu phẩy theo sn47_b10 (và sáu kinh thiên về biển;), thay vì viết hoa Và trong TM cũ. |

### SN 48.83–92 — Phẩm Không Phóng Dật (Appamādavagga) (*Appamādavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.83-92:2.3` | *Rājā candimasūriyā,* |  | Vua, Mặt Trăng và Mặt Trời, | Giữ đúng trật tự từ Pāli candima (Mặt Trăng) rồi sūriyā (Mặt Trời), đồng bộ sn47_b10; bản EN Sujato đảo thành sun and moon. |

### SN 48.93–104 — Phẩm Việc Cần Sức Lực (Balakaraṇīyavagga) (*Balakaraṇīyavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.93-104:2.1` | *Balaṁ bījañca nāgo ca,* |  | Sức Lực, Hạt Giống và Loài Rồng, | Đồng bộ từ vựng uddāna với sn47_b10: nāgo = Loài Rồng (thay vì Long Vương trong TM cũ). |
| `sn48.93-104:2.2` | *rukkho kumbhena sūkiyā;* |  | Cây, Cái Bình cùng Râu Lúa; | Đồng bộ sn47_b10: sūkiyā = Râu Lúa (sửa TM cũ Râu Lúa Mì vì từ gốc sūka/sūki chỉ râu lúa/ngũ cốc nói chung). |
| `sn48.93-104:2.3` | *Ākāsena ca dve meghā,* |  | Hư Không cùng hai bài Mây, | Đồng bộ sn47_b10: dve meghā = hai bài Mây (lược bỏ chữ Mưa dư trong TM cũ hai bài Mây Mưa). |
| `sn48.93-104:2.4` | *nāvā āgantukā nadīti.* |  | Thuyền, Các Vị Khách và Con Sông. | Giữ theo TM và sn47_b10 với āgantukā = Các Vị Khách (sát mặt chữ Pāli āgantukā; bản EN Sujato diễn theo nội dung kinh là guest house). |

### SN 48.105–114 — Phẩm Tầm Cầu (Esanāvagga) (*Esanāvagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.105-114:2.1` | *Esanā vidhā āsavo,* |  | Tầm Cầu, Tự Mạn, Lậu Hoặc, | Đồng bộ sn47_b10: vidhā = Tự Mạn (sát ba dạng ngã mạn trong loạt Esanāvagga: hơn, bằng, kém). |
| `sn48.105-114:2.2` | *Bhavo ca dukkhatā tisso;* |  | Hữu và ba Khổ Tính; | Chuẩn hóa chính tả toàn dân và đồng bộ sn47_b10: Khổ Tính (thay cho Khổ Tánh trong TM cũ). |
| `sn48.105-114:2.3` | *Khilaṁ malañca nīgho ca,* |  | Hoang Vu, Cấu Uế và Não Hại, | Đồng bộ sn47_b10 và sát nghĩa NCPED (affliction; destroying): nīgho = Não Hại (sửa TM cũ Chướng Ngại). |
| `sn48.105-114:2.4` | *Vedanā taṇhā tasinā cāti.* |  | Thọ, Khát Ái và Cơn Khát. | Đồng bộ sn47_b10: phân biệt rõ taṇhā (Khát Ái) và tasinā (Cơn Khát). |

### SN 48.115–124 — Các Kinh Bộc Lưu (Oghādisutta) (*Oghādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.115-124:1.10` | *(Yathā maggasaṁyuttaṁ, tathā vitthāretabbaṁ.)* |  | (Tương Ưng Đạo được triển khai đầy đủ như thế nào thì ở đây cũng cần được triển khai đầy đủ như vậy.) | Dịch sát nguyên văn Pāli, không tự chèn thêm tên Tương Ưng Căn hay mã số SN 45.171–179 từ chú thích tiếng Anh. |
| `sn48.115-124:1.11` | *Oghavaggo dvādasamo.* |  | Phẩm Bộc Lưu là phẩm thứ mười hai. | Dịch sát số thứ tự dvādasamo = thứ mười hai. |
| `sn48.115-124:2.3` | *Kāmaguṇā nīvaraṇā,* |  | Dục Lạc và Triền Cái, | Đồng bộ sn47_b10: kāmaguṇā = Dục Lạc. |
| `sn48.115-124:2.4` | *khandhā oruddhambhāgiyāti.* |  | Các Uẩn, Hạ và Thượng Phần Kiết Sử. | Đồng bộ kiểu viết hoa tiêu mục với các dòng trên của uddāna và sn47_b10 (Các Uẩn, Hạ và Thượng Phần Kiết Sử.), thay vì viết thường như TM cũ. |

### SN 48.125–136 — Các Kinh Hướng Đông Lặp Lại (Punapācīnādisutta) (*Punapācīnādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.125-136:1.4` | *Idha, bhikkhave, bhikkhu saddhindriyaṁ bhāveti rāgavinayapariyosānaṁ dosavinayapariyosānaṁ m...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo tu tập tín căn có cứu cánh là nhiếp phục tham, có cứu cánh là nhiếp phục sân, có cứu cá... | Dịch sát ba tính từ ghép song song: có cứu cánh là nhiếp phục tham, có cứu cánh là nhiếp phục sân, có cứu cánh là nhiếp phục si (vinaya = nhiếp phục, pariyosāna = cứu cánh). |
| `sn48.125-136:1.7` | *Gaṅgāpeyyālavaggo terasamo.* |  | Phẩm Lược Thuyết Sông Hằng là phẩm thứ mười ba. | Dịch sát terasamo = thứ mười ba; giữ nguyên việc bản Pāli lược bỏ tiền tố puna- ở dòng kết phẩm. |

### SN 48.137–146 — Phẩm Không Phóng Dật Lặp Lại (Punaappamādavagga) (*Punaappamādavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.137-146:1.1` | *On Display: Title of Section Only* |  | [Chỉ hiển thị tiêu đề tiểu mục] | Ghi chú biên tập tiếng Anh có sẵn trong tệp nguồn số hóa Bilara Mahāsaṅgīti (không phải câu Pāli kinh văn), báo hiệu mục này chỉ hiển thị tiêu đề tiểu mục trên ấn bản hiển thị (việc triển khai đầy đủ tương ứng mẫu Phẩm Không Phóng Dật theo công thức cứu cánh nhiếp phục tham, sân, si). Dịch chuẩn thành [Chỉ hiển thị tiêu đề tiểu mục]. |

### SN 48.147–158 — Phẩm Việc Cần Sức Lực Lặp Lại (Punabalakaraṇīyavagga) (*Punabalakaraṇīyavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.147-158:1.1` | *On Display: Title of Section Only* |  | [Chỉ hiển thị tiêu đề tiểu mục] | Tương tự sn48.137-146:1.1, nguyên bản số hóa Bilara Mahāsaṅgīti chèn ghi chú biên tập tiếng Anh thay cho văn Pāli, báo hiệu mục này chỉ hiển thị tiêu đề tiểu mục (triển khai đầy đủ theo mẫu Phẩm Việc Cần Sức Lực với công thức cứu cánh nhiếp phục tham, sân, si). Dịch chuẩn thành [Chỉ hiển thị tiêu đề tiểu mục]. |

### SN 48.159–168 — Phẩm Tầm Cầu Lặp Lại (Punaesanāvagga) (*Punaesanāvagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.159-168:1.1` | *(Appamādavagga-balakaraṇīyavagga-esanāvaggā vitthāretabbā.)* |  | (Phẩm Không Phóng Dật, Phẩm Việc Cần Sức Lực và Phẩm Tầm Cầu cần được triển khai đầy đủ.) | Dòng chỉ dẫn Pāli gộp cả ba phẩm lặp lại (Không Phóng Dật, Việc Cần Sức Lực, Tầm Cầu) cần triển khai đầy đủ; không tự chèn tham chiếu SN 45.161–170 từ bản EN. |

### SN 48.169–178 — Các Kinh Bộc Lưu Lặp Lại (punaoghādisutta) (*punaoghādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn48.169-178:0.3` | *punaoghādisutta* |  | Các Kinh Bộc Lưu Lặp Lại (punaoghādisutta) | Giữ nguyên chữ thường punaoghādisutta trong ngoặc đơn khớp khóa tiêu đề phase4_20_headers.json và tệp gốc Bilara. |
| `sn48.169-178:1.9` | *Oghavaggo sattarasamo.* |  | Phẩm Bộc Lưu là phẩm thứ mười bảy. | Dịch sát số thứ tự Pāli sattarasamo = thứ mười bảy. Lưu ý dị biệt đánh số giữa tiêu đề 0.2 (15. Punaoghavagga, do Bilara gộp 48.137–158 dưới số 13) và dòng kết phẩm 1.9 trong Mahāsaṅgīti (tính tách Punaappamāda = 14, Punabalakaraṇīya = 15, Punaesanā = 16, Punaogha = 17). |
| `sn48.169-178:2.5` | *Indriyasaṁyuttaṁ catutthaṁ.* |  | Tương Ưng Căn là tương ưng thứ tư. | Dịch sát tên tương ưng và thứ tự trong Tập 5 Mahāvagga: Tương Ưng Căn là tương ưng thứ tư (tiếp sau Tương Ưng Niệm Xứ là thứ ba). |

### SN 49.1–12 — Các Kinh Hướng Đông (Pācīnādisutta) (*Pācīnādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn49.1-12:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên tại Xá-vệ. | Dịch đầy đủ 'Nhân duyên tại Xá-vệ.' (chuẩn Hiến pháp v1.1.0-LOCKED: Sāvatthī -> Xá-vệ) thay vì lược 'Tại Sāvatthi.' của bản HT. Thích Minh Châu. |
| `sn49.1-12:1.5` | *Idha, bhikkhave, bhikkhu anuppannānaṁ pāpakānaṁ akusalānaṁ dhammānaṁ anuppādāya chandaṁ jane...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo phát khởi ý muốn, nỗ lực, phát động tinh tấn, sách tấn tâm và phấn đấu để các pháp ác, ... | Thống nhất 5 động từ của công thức 4 chánh cần xuyên suốt toàn bộ sn49_b01 (1.5–1.8, 2.4–2.7, sn49.23-34:1.4–1.5, sn49.35-44:1.8, sn49.45-54:1.8) là 'phát khởi ý muốn, nỗ lực, phát động tinh tấn, sách tấn tâm và phấn đấu', không thêm phó từ dư như 'tinh cần phấn đấu'/'kiên trì phấn đấu'; chuyển dạng cũ của 'sinh' -> 'sinh' theo Hiến pháp. |
| `sn49.1-12:1.8` | *Uppannānaṁ kusalānaṁ dhammānaṁ ṭhitiyā asammosāya bhiyyobhāvāya vepullāya bhāvanāya pāripūri...* |  | Để các pháp thiện đã sinh được an trú, không quên mất, tăng trưởng, quảng đại, tu tập và viên mãn, vị ấy phát khởi ý muốn,... | Đồng bộ với sn49.23-34:1.5, sn49.35-44:1.8, sn49.45-54:1.8: dịch 'an trú, không quên mất, tăng trưởng, quảng đại, tu tập và viên mãn' (asammosāya = không quên mất, hiện đại hóa từ 'không cho vong thất' của HT. Minh Châu). |
| `sn49.1-12:2.9` | *Dvādasamaṁ.* |  | Kinh thứ mười hai. | Bổ sung đầy đủ các dòng kết thúc kinh, kết thúc phẩm, câu chỉ dẫn peyyāla (3.1) và bài kệ uddāna (4.0–4.4) bị lược trong bản HT. Minh Châu; dvādasa = mười hai (đồng bộ sn47_b10, sn48_b10). |
| `sn49.1-12:3.1` | *(Sammappadhānasaṁyuttassa gaṅgāpeyyālī sammappadhānavasena vitthāretabbā.)* |  | (Các bài lược thuyết sông Hằng của Tương Ưng Chánh Cần phải được triển khai đầy đủ theo bốn chánh cần.) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 49.13–22 — Phẩm Không Phóng Dật (Appamādavagga) (*Appamādavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn49.13-22:0.1` | *Saṁyutta Nikāya 49.13* |  | Tương Ưng Bộ 49.13–22 | Bản Pāli Mahāsaṅgīti ghi tiêu đề rút gọn '49.13' nhưng đây là trọn phẩm 10 kinh (49.13–22); giữ khóa tiêu đề chuẩn 'Tương Ưng Bộ 49.13–22' từ phase4_20_headers.json (khớp EN Sujato 'Linked Discourses 49.13–22'). |
| `sn49.13-22:2.1` | *Tathāgataṁ padaṁ kūṭaṁ,* |  | Như Lai, Dấu Chân và Chóp Mái, | Dịch đủ bài kệ uddāna bị lược trong bản cũ (chỉ tóm tắt văn xuôi); đồng bộ từ vựng với sn47_b10/sn48_b10 ('Như Lai, Dấu Chân và Chóp Mái / Rễ Cây, Lõi Gỗ và Hoa Nhài / Vua, Mặt Trăng và Mặt Trời / cùng với Vải là bài thứ mười.'). |

### SN 49.23–34 — Các Kinh Việc Cần Sức Lực (Balakaraṇīyādisutta) (*Balakaraṇīyādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn49.23-34:2.1` | *Balaṁ bījañca nāgo ca,* |  | Sức Lực, Hạt Giống và Loài Rồng, | Đồng bộ từ vựng uddāna với sn47_b10 và sn48_b10 thay cho TM cũ: 'Loài Rồng' (nāgo, thay 'Long Vương'), 'Râu Lúa' (sūkiyā, thay 'Râu Lúa Mì'), 'hai bài Mây' (dve meghā, thay 'hai bài Mây Mưa'). |

### SN 49.35–44 — Mười Kinh Tầm Cầu (Esanādisuttadasaka) (*Esanādisuttadasaka*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn49.35-44:1.3` | *Kāmesanā, bhavesanā, brahmacariyesanā—* |  | Dục tầm cầu, hữu tầm cầu, Phạm hạnh tầm cầu— | Bảo toàn dấu gạch ngang dài '—' đúng theo nguyên bản Bilara Pāli (tiếp nối sang 1.4). |
| `sn49.35-44:1.5` | *Imāsaṁ kho, bhikkhave, tissannaṁ esanānaṁ abhiññāya pariññāya parikkhayāya pahānāya cattāro ...* |  | Này các Tỷ-kheo, để thắng tri, để liễu tri, để đoạn tận, để từ bỏ ba tầm cầu này, bốn chánh cần phải được tu tập. | Đồng bộ với sn47.95-104:1.5 và sn48.115-124:1.5: 'để thắng tri, để liễu tri, để đoạn tận, để từ bỏ'; sửa bản HT. Minh Châu dịch lẫn 'đoạn diệt, đoạn tận' (chưa tách rõ parikkhaya và pahāna). |
| `sn49.35-44:1.7` | *Idha, bhikkhave, bhikkhu anuppannānaṁ …pe…* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo đối với các [pháp ác, bất thiện] chưa sinh … | Ghi rõ đối tượng ẩn 'các pháp ác, bất thiện chưa sinh' cho mạch nghĩa chuẩn xác với công thức 4 chánh cần, đồng thời giữ dấu lược '…' đúng vị trí …pe… nối tiếp sang 1.8. |
| `sn49.35-44:2.2` | *Bhavo ca dukkhatā tisso;* |  | Hữu và ba Khổ Tính; | Đồng bộ uddāna với sn47_b10 và sn48_b10 thay cho TM cũ: 'Khổ Tính' (dukkhatā, thay 'Khổ Tánh'), 'Não Hại' (nīgho, thay 'Chướng Ngại'). |

### SN 49.45–54 — Các Kinh Bộc Lưu (Oghādisutta) (*Oghādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn49.45-54:0.3` | *Oghādisutta* |  | Các Kinh Bộc Lưu (Oghādisutta) | Theo khóa tiêu đề chuẩn phase4_20_headers.json ('Các Kinh Bộc Lưu (Oghādisutta)'). Bản HT. Minh Châu ghi lẫn tiêu đề '49.55. Thượng Phần Kiết Sử' dù thực tế nằm trong nhóm 49.45–54. |
| `sn49.45-54:2.3` | *Kāmaguṇā nīvaraṇā,* |  | Dục Lạc và Triền Cái, | Đồng bộ uddāna với sn47_b10 và sn48_b10: dùng 'Dục Lạc' (kāmaguṇā) và viết hoa tiêu đề mục 'Các Uẩn, Hạ và Thượng Phần Kiết Sử.'; bổ sung câu kết 2.5 'Tương Ưng Chánh Cần là tương ưng thứ năm.'. |

### SN 50.1–12 — Các Kinh Sức Lực (Balādisutta) (*Balādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn50.1-12:1.3` | *Saddhābalaṁ, vīriyabalaṁ, satibalaṁ, samādhibalaṁ, paññābalaṁ—* |  | Tín lực, tấn lực, niệm lực, định lực, tuệ lực— | Đồng bộ 5 Lực chuẩn hóa với 5 Căn tại sn48_b10: tín lực, tấn lực, niệm lực, định lực, tuệ lực; bảo toàn dấu gạch ngang dài '—' đúng theo nguyên bản Bilara Pāli và kiểu viết hoa đầu câu sau câu hỏi ở 1.2. |
| `sn50.1-12:1.8` | *Idha, bhikkhave, bhikkhu saddhābalaṁ bhāveti vivekanissitaṁ virāganissitaṁ nirodhanissitaṁ v...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo tu tập tín lực y cứ viễn ly, y cứ ly tham, y cứ đoạn diệt, hướng đến từ bỏ, | Đồng bộ công thức với sn48_b10 ('y cứ viễn ly, y cứ ly tham, y cứ đoạn diệt, hướng đến từ bỏ'); lưu ý nghĩa sát từ nguyên của vossaggapariṇāmiṁ là 'chín muồi/chuyển hóa thành sự buông xả'. Bản HT. Thích Minh Châu dịch 'liên hệ đến viễn ly...'. |
| `sn50.1-12:1.9` | *vīriyabalaṁ …pe…* |  | tấn lực … | Rút gọn ký hiệu tỉnh lược Pāli '…pe…' thành dấu lược '…' để giữ văn bản tiếng Việt thuần nhất, khớp quy ước sn47_b10/sn48_b10. |
| `sn50.1-12:1.14` | *Dvādasamaṁ.* |  | Kinh thứ mười hai. | Giữ đúng số thứ tự dvādasama = 12 ('Kinh thứ mười hai.'), đồng bộ với sn48.71-82:1.10 và quy ước dvādasa = 12. |

### SN 50.13–22 — Phẩm Không Phóng Dật (Appamādavagga) (*Appamādavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn50.13-22:0.1` | *Saṁyutta Nikāya 50.13* |  | Tương Ưng Bộ 50.13–22 | Nguyên bản Mahāsaṅgīti Bilara MS chỉ ghi số đầu dải (50.13; tương tự 50.23, 50.35, 50.67, 50.77); tiêu đề 0.1 khóa theo phase4_20_headers.json là 'Tương Ưng Bộ 50.13–22' để thể hiện đầy đủ dải kinh. |
| `sn50.13-22:2.2` | *mūlaṁ sārena vassikaṁ;* |  | Rễ Cây, Lõi Gỗ và Hoa Nhài; | Hiệu đính chính tả hiện đại so với 'Hạ Sinh Hoa' của bản cũ HT. Thích Minh Châu; đồng bộ với sn47_b10/sn48_b10 là 'Rễ Cây, Lõi Gỗ và Hoa Nhài;'. |
| `sn50.13-22:2.4` | *vatthena dasamaṁ padanti.* |  | cùng với Vải là bài thứ mười. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 50.23–34 — Phẩm Việc Cần Sức Lực (Balakaraṇīyavagga) (*Balakaraṇīyavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn50.23-34:2.1` | *Balaṁ bījañca nāgo ca,* |  | Sức Lực, Hạt Giống và Loài Rồng, | Đồng bộ với sn47_b10/sn48_b10 ('Sức Lực, Hạt Giống và Loài Rồng,'), không dùng 'Long Vương' trong TM cũ hay 'Long' rút gọn. |
| `sn50.23-34:2.2` | *rukkho kumbhena sūkiyā;* |  | Cây, Cái Bình cùng Râu Lúa; | Hiệu đính sai sót của bản tham khảo HT. Thích Minh Châu (dịch nhầm sūkiyā thành 'Mặt Trời'); dịch chuẩn là 'Râu Lúa' (râu/gai bông lúa), đồng bộ với sn47_b10/sn48_b10. |
| `sn50.23-34:2.3` | *Ākāsena ca dve meghā,* |  | Hư Không cùng hai bài Mây, | Đồng bộ với sn47_b10/sn48_b10 ('Hư Không cùng hai bài Mây,'), không dùng 'Mây Mưa' của TM cũ. |

### SN 50.35–44 — Phẩm Tầm Cầu (Esanāvagga) (*Esanāvagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn50.35-44:2.2` | *Bhavo ca dukkhatā tisso;* |  | Hữu và ba Khổ Tính; | Đồng bộ chính tả hiện đại với sn47_b10/sn48_b10 ('Hữu và ba Khổ Tính;'), không dùng 'Khổ Tánh' của TM cũ và sửa lỗi bản tham khảo HT. Thích Minh Châu hiểu tách thành 'Khổ, Ba Uế Nhiễm'. |
| `sn50.35-44:2.3` | *Khilaṁ malañca nīgho ca,* |  | Hoang Vu, Cấu Uế và Não Hại, | Đồng bộ với sn47_b10/sn48_b10 ('Hoang Vu, Cấu Uế và Não Hại,'); hiệu đính TM cũ dịch nīgho là 'Chướng Ngại' và bản tham khảo HT. Thích Minh Châu dịch 'Dao Động'. |
| `sn50.35-44:2.4` | *Vedanā taṇhā tasinā cāti.* |  | Thọ, Khát Ái và Cơn Khát. | Bảo toàn đủ cả ba mục (Thọ, Khát Ái và Cơn Khát) theo nguyên bản Pāli và sn47_b10/sn48_b10; bản tham khảo HT. Thích Minh Châu lược mất tasinā. |

### SN 50.45–54 — Các Kinh Bộc Lưu (Oghādisutta) (*Oghādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn50.45-54:1.5` | *Imesaṁ kho, bhikkhave, pañcannaṁ uddhambhāgiyānaṁ saṁyojanānaṁ abhiññāya pariññāya parikkhay...* |  | Này các Tỷ-kheo, để thắng tri, để liễu tri, để đoạn tận, để từ bỏ năm thượng phần kiết sử này, năm lực cần phải tu tập. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn50.45-54:1.13` | *(Evaṁ vitthāretabbā.)* |  | (Cần được triển khai đầy đủ như vậy.) | Dịch sát nguyên bản Pāli '(Cần được triển khai đầy đủ như vậy.)'; ghi chú tiếng Anh của Sujato chỉ rõ triển khai tương tự SN 45.171–179 với bài trên là kinh cuối cùng. |

### SN 50.55–66 — Các Kinh Hướng Đông Lặp Lại (Pācīnādisutta) (*Pācīnādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn50.55-66:0.3` | *Pācīnādisutta* |  | Các Kinh Hướng Đông Lặp Lại (Pācīnādisutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn50.55-66:1.4` | *Idha, bhikkhave, bhikkhu, saddhābalaṁ bhāveti rāgavinayapariyosānaṁ dosavinayapariyosānaṁ mo...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo tu tập tín lực có cứu cánh là nhiếp phục tham, có cứu cánh là nhiếp phục sân, có cứu cá... | Đồng bộ với sn48.125-136:1.4 ('có cứu cánh là nhiếp phục tham, có cứu cánh là nhiếp phục sân, có cứu cánh là nhiếp phục si …'); hiệu đính bản cũ HT. Thích Minh Châu dịch 'với mục đích nhiếp phục' (từ pariyosāna nghĩa là tận cùng/cứu cánh, không chỉ mục đích). Lưu ý thêm: ở bản cũ mục 50.56–66 cũng chép nhầm 'hai thiên về biển' thay vì 'sáu kinh thiên về biển' (cha ninnā ca samuddato). |

### SN 50.67–76 — Phẩm Không Phóng Dật Lặp Lại (Punaappamādavagga) (*Punaappamādavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn50.67-76:0.2` | *6. Punagaṅgāpeyyālavagga* |  | 6. Phẩm Lược Thuyết Sông Hằng Lặp Lại | Lỗi đánh số phẩm trong nguyên bản Mahāsaṅgīti Bilara MS: sn50.67–76 lặp lại '6. Punagaṅgāpeyyālavagga' thay vì tách số phẩm '7. Punaappamādavagga', kéo theo các phẩm sau (sn50.77–88, 50.89–98, 50.99–108) ở dòng 0.2 bị đánh số 7, 8, 9 (lệch 1 so với các dòng kết phẩm navamo = 9 tại sn50.89-98:1.2 và dasamo = 10 tại sn50.99-108:1.10). Giữ nguyên khóa tiêu đề 0.2 theo phase4_20_headers.json để bám sát MS. |
| `sn50.67-76:1.1` | *On Display: Title of Section Only* |  | [Chỉ hiển thị tiêu đề tiểu mục] | Bất thường dữ liệu nguồn Bilara MS: phân đoạn này không chứa văn bản Pāli mà để sẵn ghi chú biên tập tiếng Anh 'On Display: Title of Section Only ' (phần chỉ mục của Punaappamādavagga bị gộp lược, hướng dẫn triển khai nằm chung ở sn50.77-88:1.1; đối chiếu EN Sujato chỉ tới SN 45.139–148 phiên bản đoạn trừ tham). Dịch chuẩn theo TM khóa và sn48.137-146:1.1 là '[Chỉ hiển thị tiêu đề tiểu mục]'. |

### SN 50.77–88 — Phẩm Việc Cần Sức Lực Lặp Lại (Punabalakaraṇīyavagga) (*Punabalakaraṇīyavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn50.77-88:1.1` | *(Appamādavagga-balakaraṇīyavaggā vitthāretabbā.)* |  | (Phẩm Không Phóng Dật và Phẩm Việc Cần Sức Lực cần được triển khai đầy đủ.) | Chỉ dẫn tỉnh lược này gom cả Phẩm Không Phóng Dật (sn50.67–76) lẫn Phẩm Việc Cần Sức Lực (sn50.77–88) để triển khai đầy đủ theo phiên bản nhiếp phục tham, sân, si. |

### SN 50.89–98 — Các Kinh Tầm Cầu Lặp Lại (Punaesanādisutta) (*Punaesanādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn50.89-98:1.2` | *Esanāvaggo navamo.* |  | Phẩm Tầm Cầu là phẩm thứ chín. | Dòng kết phẩm nguyên bản ghi 'navamo' (phẩm thứ chín), giữ đúng theo Pāli ('Phẩm Tầm Cầu là phẩm thứ chín.'); chênh với số '8.' ở 0.2 do Bilara MS gộp Punaappamādavagga vào phẩm 6. |

### SN 50.99–108 — Các Kinh Bộc Lưu Lặp Lại (Punaoghādisutta) (*Punaoghādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn50.99-108:1.3` | *Rūparāgo, arūparāgo, māno, uddhaccaṁ avijjā—* |  | Sắc tham, vô sắc tham, mạn, trạo cử, vô minh— | Nguyên bản Bilara MS thiếu dấu phẩy giữa 'uddhaccaṁ' và 'avijjā' (so với sn50.45-54:1.3 có dấu phẩy); bản Việt giữ dấu phẩy đầy đủ 'trạo cử, vô minh—' để đảm bảo liệt kê 5 kiết sử chuẩn xác. |
| `sn50.99-108:1.10` | *Oghavaggo dasamo.* |  | Phẩm Bộc Lưu là phẩm thứ mười. | Dòng kết phẩm nguyên bản ghi 'dasamo' (phẩm thứ mười), giữ đúng theo Pāli ('Phẩm Bộc Lưu là phẩm thứ mười.'); chênh với số '9.' ở 0.2 do Bilara MS gộp Punaappamādavagga vào phẩm 6. |
| `sn50.99-108:2.3` | *Kāmaguṇā nīvaraṇā,* |  | Dục Lạc và Triền Cái, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn50.99-108:2.4` | *khandhā oruddhambhāgiyāti.* |  | Các Uẩn, Hạ và Thượng Phần Kiết Sử. | Từ ghép oruddhambhāgiyā (ora + uddhambhāgiya) gộp cả năm hạ phần kiết sử và năm thượng phần kiết sử; đồng bộ câu kệ với sn47_b10/sn48_b10 ('Các Uẩn, Hạ và Thượng Phần Kiết Sử.'). |
| `sn50.99-108:2.5` | *Balasaṁyuttaṁ chaṭṭhaṁ.* |  | Tương Ưng Lực là tương ưng thứ sáu. | Khóa kết thúc toàn bộ Tương Ưng Lực (SN 50), là tương ưng thứ sáu trong Tập 5 Mahāvagga (sau Đạo, Giác Chi, Niệm Xứ, Căn, Chánh Cần); đồng bộ cú pháp với sn47.95-104:4.5 và sn48.169-178:2.5. |

### SN 51.1 — Kinh Bờ Bên Này (Apārasutta) (*Apārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.1:1.3` | *Idha, bhikkhave, bhikkhu chandasamādhippadhānasaṅkhārasamannāgataṁ iddhipādaṁ bhāveti,* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo tu tập Như ý túc thành tựu dục định và tinh cần hành, | Thống nhất 4 Như ý túc toàn lô: dục/tấn/tâm/thẩm sát định thành tựu với tinh cần hành làm như ý túc; chọn 'thẩm sát' cho vīmaṁsā (thay vì 'tư duy' truyền thống) để phân biệt rõ với sammāsaṅkappa (chánh tư duy). |

### SN 51.2 — Kinh Bỏ Lỡ (Viraddhasutta) (*Viraddhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.2:1.2` | *Yesaṁ kesañci, bhikkhave, cattāro iddhipādā āraddhā, āraddho tesaṁ ariyo maggo sammā dukkhak...* |  | Này các Tỷ-kheo, với bất cứ ai đã khởi tu bốn Như ý túc, họ đã khởi tu con đường Thánh đưa đến đoạn tận khổ đau một cách c... | Dịch 'khởi tu' cho āraddha (đối lập với viraddha = bỏ lỡ), giữ đúng nhịp đối chiếu của kinh. |

### SN 51.8 — Kinh Đức Phật (Buddhasutta) (*Buddhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.8:1.7` | *Ime kho, bhikkhave, cattāro iddhipādā.* |  | Này các Tỷ-kheo, đây là bốn Như ý túc. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 51.9 — Kinh Trí (Ñāṇasutta) (*Ñāṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.9:1.2` | *‘So kho panāyaṁ chandasamādhippadhānasaṅkhārasamannāgato iddhipādo bhāvetabbo’ti me, bhikkha...* |  | ‘Và Như ý túc thành tựu dục định và tinh cần hành ấy cần phải được tu tập’, này các Tỷ-kheo, đối với Ta … | Bảo toàn cấu trúc tỉnh lược của nguyên bản Pāli (… ở 1.2/2.2/3.2/4.2 và ‘đã được tu tập,’ ở 1.3/2.3/3.3/4.3), không tự ý chêm thêm mệnh đề lặp. |

### SN 51.10 — Kinh Đền Thờ (Cetiyasutta) (*Cetiyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.10:1.6` | *Yena cāpālaṁ cetiyaṁ tenupasaṅkamissāma divāvihārāyā”ti.* |  | Chúng ta sẽ đi đến đền thờ Cāpāla để nghỉ ban ngày.” | Chuẩn hóa 'điện thờ' trong TM thành 'đền thờ' xuyên suốt SN 51.10 (1.6, 2.1, 3.1, 5.3, 17.1) để đồng bộ với khóa tiêu đề 'Kinh Đền Thờ (Cetiyasutta)'. |
| `sn51.10:7.3` | *yassadāni kālaṁ maññasī”ti.* |  | nay thầy hãy làm điều gì thầy xét là phải thời.” | Sửa lỗi khớp nhầm TM ('nay Đại vương hãy làm...'): ngữ cảnh là Thế Tôn bảo Tôn giả Ānanda nên dịch 'nay thầy hãy làm điều gì thầy xét là phải thời.' |
| `sn51.10:9.3` | *‘na tāvāhaṁ, pāpima, parinibbāyissāmi yāva me bhikkhū na sāvakā bhavissanti viyattā vinītā v...* |  | ‘Ta sẽ không nhập Niết-bàn, này Ác ma, cho đến khi các Tỷ-kheo của Ta trở thành những đệ tử thông thạo, được huấn luyện, t... | Chuyển cấu trúc phủ định kép Pāli (na ... yāva ... na) sang tiếng Việt tự nhiên ('cho đến khi ... trở thành ...'); dịch sappāṭihāriyaṁ là 'có đầy đủ chứng nghiệm'; giữ thống nhất 'Ác ma' cho Māro pāpimā / pāpima. |
| `sn51.10:16.2` | *“appossukko tvaṁ, pāpima, hohi. Na ciraṁ tathāgatassa parinibbānaṁ bhavissati.* |  | “Này Ác ma, ngươi đừng bận tâm. Không bao lâu nữa Như Lai sẽ nhập Niết-bàn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.10:17.2` | *Ossaṭṭhe ca bhagavatā āyusaṅkhāre mahābhūmicālo ahosi bhiṁsanako lomahaṁso, devadundubhiyo c...* |  | Và khi Thế Tôn vừa xả bỏ thọ hành, một trận đại địa chấn liền xảy ra, kinh hồn, dựng tóc gáy, và sấm trời rền vang. | Giữ diễn đạt TM 'sấm trời rền vang' cho thành ngữ Pāli devadundubhiyo phaliṁsu (nghĩa đen: trống chư Thiên vang rền/vỡ òa). |
| `sn51.10:18.4` | *Abhindi kavacamivattasambhavan”ti.* |  | Phá tự hữu như phá áo giáp.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.10:19.1` | *Apārāpi viraddho ca,* |  | Bờ Bên Này, Bỏ Lỡ, | Dịch đủ 4 câu kệ uddāna cuối phẩm 1, tên 10 bài khớp chính xác bảng tiêu đề khóa phase4_20_headers.json. |

### SN 51.11 — Kinh Trước Đó (Pubbasutta) (*Pubbasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.11:0.3` | *Pubbasutta* |  | Kinh Trước Đó (Pubbasutta) | Lưu ý kiểm chứng nguyên bản: công thức 'cakkhuṁ/ñāṇaṁ/paññā/vijjā/āloko udapādi' (nhãn/trí/tuệ/minh/quang sinh của SN 56.11) KHÔNG xuất hiện trong nguyên bản Pāli Mahāsaṅgīti của sn51.11; bài này chỉ chia sẻ công thức mở đầu 'Pubbeva me, bhikkhave, sambodhā...' ở sn51.11:1.2 (khớp TM). Đã tuân thủ dịch 1-1 không thêm thắt. |
| `sn51.11:1.5` | *‘idha bhikkhu chandasamādhippadhānasaṅkhārasamannāgataṁ iddhipādaṁ bhāveti—* |  | ‘Ở đây, vị Tỷ-kheo tu tập như ý túc thành tựu dục định và tinh cần hành — | Dịch 'samannāgata' = 'thành tựu' (chính xác hơn 'câu hữu với' của HT. Thích Minh Châu vốn ứng với sahagata), giữ nguyên pháp số 'như ý túc', 'dục định', 'tinh cần hành'. |
| `sn51.11:4.1` | *Vīmaṁsāsamādhippadhānasaṅkhārasamannāgataṁ iddhipādaṁ bhāveti—* |  | Vị ấy tu tập như ý túc thành tựu thẩm sát định và tinh cần hành — | Dịch 'vīmaṁsā' = 'thẩm sát' (theo NCPED 'investigation' / EN 'inquiry'), tránh nhầm với 'tư duy' (vitakka/saṅkappa) trong bản cũ HT. Thích Minh Châu; đồng nhất xuyên suốt sn51.11–51.14. |
| `sn51.11:5.1` | *Evaṁ bhāvitesu kho, bhikkhu, catūsu iddhipādesu evaṁ bahulīkatesu, anekavihitaṁ iddhividhaṁ ...* |  | Khi bốn như ý túc được tu tập như vậy, được làm cho sung mãn như vậy, vị Tỷ-kheo chứng nghiệm nhiều loại thần thông — từ m... | Nguyên bản Mahāsaṅgīti tại 5.1–10.1 dùng 'bhikkhu' (chủ ngữ số ít: vị Tỷ-kheo), khác với 'bhikkhave' (hô cách); giữ sát 'vị Tỷ-kheo'. Đồng thời hiệu đính thứ tự 'ummujjanimujjaṁ' = 'trồi lên và lặn xuống'. |
| `sn51.11:7.12` | *sauttaraṁ vā cittaṁ ‘sauttaraṁ cittan’ti pajānāti;* |  | tâm hữu thượng thì tuệ tri là ‘tâm hữu thượng’; | Hiệu đính bản HT. Thích Minh Châu ('hữu hạn') sang 'tâm hữu thượng' (sauttara = còn có pháp vượt trên), đồng thời dùng 'tâm định tĩnh' cho samāhita (thay vì 'Thiền định'). |
| `sn51.11:7.16` | *vimuttaṁ vā cittaṁ ‘vimuttaṁ cittan’ti pajānāti;* |  | tâm giải thoát thì tuệ tri là ‘tâm giải thoát’; | Giữ đúng thứ tự nguyên bản Pāli: 7.16 là 'vimuttaṁ' (giải thoát), 7.17 là 'avimuttaṁ' (không giải thoát, khớp TM verbatim); bản HT. Thích Minh Châu đảo ngược thứ tự cặp này. |
| `sn51.11:8.1` | *Evaṁ bhāvitesu kho, bhikkhu, catūsu iddhipādesu evaṁ bahulīkatesu, anekavihitaṁ pubbenivāsaṁ...* |  | Khi bốn như ý túc được tu tập như vậy, được làm cho sung mãn như vậy, vị Tỷ-kheo nhớ lại nhiều đời sống quá khứ, tức là — ... | Tuân thủ khóa cứng anussati/pubbenivāsānussati: dùng 'nhớ lại nhiều đời sống quá khứ' và 'tùy niệm nhiều đời sống quá khứ', tuyệt đối không dùng 'tác ý'. Hiệu đính 'evaṁvaṇṇo' = 'sắc diện' (thay vì chỉ 'giai cấp'). |
| `sn51.11:9.1` | *Evaṁ bhāvitesu kho, bhikkhu, catūsu iddhipādesu evaṁ bahulīkatesu, dibbena cakkhunā visuddhe...* |  | Khi bốn như ý túc được tu tập như vậy, được làm cho sung mãn như vậy, vị Tỷ-kheo với thiên nhãn thanh tịnh, siêu nhân thấy... | Phục hồi hô cách 'bhonto' ('này chư vị') bị lược ở bản cũ; hiệu đính dạng cũ của 'sinh' -> 'sinh' toàn bộ. |
| `sn51.11:10.1` | *Evaṁ bhāvitesu kho, bhikkhu, catūsu iddhipādesu evaṁ bahulīkatesu, āsavānaṁ khayā anāsavaṁ c...* |  | Khi bốn như ý túc được tu tập như vậy, được làm cho sung mãn như vậy, vị Tỷ-kheo do đoạn tận các lậu hoặc, tự mình với thắ... | Phục hồi động từ 'viharatī' ('an trú') bị lược trong sn51.11 bản HT. Thích Minh Châu. |

### SN 51.13 — Kinh Dục Định (Chandasamādhisutta) (*Chandasamādhisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.13:1.4` | *Uppannānaṁ pāpakānaṁ akusalānaṁ dhammānaṁ pahānāya chandaṁ janeti vāyamati vīriyaṁ ārabhati ...* |  | Để đoạn trừ các pháp ác, bất thiện đã sinh, vị ấy phát khởi ý muốn, nỗ lực, phát động tinh tấn, sách tấn tâm và tinh cần p... | Giữ nguyên văn 6 mục TM khớp tại 1.4, 1.5, 1.6 và 2.4, 3.4, 4.4 (ghi nhận dị biệt từ ngữ nhẹ giữa 1.6 'duy trì/không bị suy mất/rộng lớn/phát động/tinh cần' và 2.4–4.4 'an trú/không quên mất/quảng đại/khởi phát/kiên trì' đến từ kho TM). |

### SN 51.14 — Kinh Mục-kiền-liên (Moggallānasutta) (*Moggallānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.14:1.2` | *ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati pubbārāme migāramātupāsāde.* |  | Một thời Thế Tôn trú tại Xá-vệ, ở Đông Viên, trong ngôi lầu của mẹ Migāra. | Giữ nguyên văn TM khớp: 'Đông Viên' (= Pubbārāma), 'ngôi lầu của mẹ Migāra' (= Migāramātupāsāda), 'Xá-vệ' (= Sāvatthī). Tại 2.1 và 3.1 dùng 'Đại Mục-kiền-liên' (Mahāmoggallāna); các câu còn lại chỉ ghi 'Moggallāna' nên dịch 'Mục-kiền-liên'. |
| `sn51.14:3.1` | *“Evaṁ, bhante”ti kho āyasmā mahāmoggallāno bhagavato paṭissutvā tathārūpaṁ iddhābhisaṅkhāraṁ...* |  | “Thưa vâng, bạch Thế Tôn”, Tôn giả Đại Mục-kiền-liên vâng đáp Thế Tôn rồi thi triển thần thông tác hành, dùng ngón chân cá... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.14:3.3` | *“acchariyaṁ vata bho, abbhutaṁ vata bho.* |  | “Thật kỳ lạ thay, chư vị! Thật hy hữu thay, chư vị! | Phục hồi hô cách 'bho' ('chư vị') trong nguyên bản Pāli (bản TM lược mất), đối xứng rõ với 'bhante' ('bạch Thế Tôn') ở 4.3. |
| `sn51.14:4.8` | *“Bhagavaṁmūlakā no, bhante, dhammā, bhagavaṁnettikā bhagavaṁpaṭisaraṇā. Sādhu vata, bhante, ...* |  | “Bạch Thế Tôn, các pháp của chúng con lấy Thế Tôn làm cội gốc, lấy Thế Tôn làm hướng đạo, lấy Thế Tôn làm nơi nương tựa. L... | Phục hồi trọn vẹn đoạn đối thoại bị lược dấu ba chấm (…) trong bản HT. Thích Minh Châu, giữ nguyên văn TM khớp. |

### SN 51.15 — Kinh Bà-la-môn Uṇṇābha (Uṇṇābhabrāhmaṇasutta) (*Uṇṇābhabrāhmaṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.15:1.2` | *ekaṁ samayaṁ āyasmā ānando kosambiyaṁ viharati ghositārāme.* |  | Một thời, Tôn giả Ānanda trú ở Kosambī, tại khu vườn Ghosita (Ghositārāma). | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.15:1.6` | *“Chandappahānatthaṁ kho, brāhmaṇa, bhagavati brahmacariyaṁ vussatī”ti.* |  | “Này Bà-la-môn, vì mục đích từ bỏ ý muốn mà Phạm hạnh được sống nơi Thế Tôn.” | Hiệu đính 2 điểm so với bản HT. Thích Minh Châu: (1) nguyên bản ghi bhagavati (nơi Thế Tôn), không phải samaṇe gotame như câu 1.5; (2) dịch chanda là 'ý muốn' trong đối thoại để rõ nghĩa trung tính của chanda (phân biệt với kāma/taṇhā) và nối mạch trực tiếp sang ví dụ đi đến khu vườn (4.5–4.16), đồng thời vẫn giữ 'dục định' cho chandasamādhi (3.2) khớp tiêu đề SN 51.13. |
| `sn51.15:3.2` | *“Idha, brāhmaṇa, bhikkhu chandasamādhippadhānasaṅkhārasamannāgataṁ iddhipādaṁ bhāveti,* |  | “Ở đây, này Bà-la-môn, Tỷ-kheo tu tập như ý túc thành tựu dục định (định khởi từ ý muốn) và tinh cần hành, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.15:3.5` | *vīmaṁsāsamādhippadhānasaṅkhārasamannāgataṁ iddhipādaṁ bhāveti—* |  | tu tập như ý túc thành tựu thẩm sát định và tinh cần hành— | Dịch vīmaṁsā là 'thẩm sát' (sự quán xét, kiểm nghiệm) để tránh trùng với 'tư duy' (saṅkappa trong chánh tư duy ở sn51.19:5.3). Áp dụng nhất quán xuyên suốt cả 5 bài (sn51.15–51.19). |
| `sn51.15:4.1` | *“Evaṁ sante, bho ānanda, santakaṁ hoti no asantakaṁ.* |  | “Nếu vậy, thưa Tôn giả Ānanda, điều ấy không có chấm dứt, chứ không phải có chấm dứt [dị bản anantakaṁ hoti no santakaṁ th... | Điểm dị bản Pāli quan trọng: ấn bản Mahāsaṅgīti in 'santakaṁ hoti no asantakaṁ' ở cả 4.1 và 6.1. Theo ngữ cảnh phản biện ở 4.2 ('dùng chính ý muốn để từ bỏ ý muốn là không thể xảy ra') và đối chiếu dị bản anantakaṁ hoti no santakaṁ (SS/PTS, được Bodhi và Sujato chọn), 4.1 phải mang nghĩa 'không có chấm dứt, chứ không phải có chấm dứt' (trái với 6.1 là 'có chấm dứt, chứ không phải không có chấm dứt'). Bản cũ HT. Thích Minh Châu từng phải xoay nghĩa 'santaka' thành 'liên tục' ở [Vi-n 6] rồi đổi sang 'có chấm dứt' ở [Vi-n 9]. |
| `sn51.15:4.3` | *“Tena hi, brāhmaṇa, taññevettha paṭipucchissāmi. Yathā te khameyya tathā taṁ byākareyyāsi.* |  | “Nếu vậy, này Bà-la-môn, về việc này tôi sẽ hỏi lại chính ông. Ông thấy thế nào hợp ý thì hãy trả lời như thế ấy. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.15:4.5` | *ahosi te pubbe chando ‘ārāmaṁ gamissāmī’ti?* |  | Trước đây nơi ông có ý muốn: ‘Ta sẽ đi đến khu vườn’ chăng? | Chuyển đổi xưng hô đúng ngữ cảnh đối thoại Bà-la-môn hỏi Tôn giả Ānanda: 'bho ānanda' dịch 'thưa Tôn giả Ānanda', 'evaṁ, bho' dịch 'Thưa vâng, Tôn giả', Ānanda tự xưng 'tôi' (4.3) chứ không dùng 'Ta'. |
| `sn51.15:6.5` | *Upāsakaṁ maṁ bhavaṁ ānando dhāretu ajjatagge pāṇupetaṁ saraṇaṁ gatan”ti.* |  | Mong Tôn giả Ānanda nhận tôi làm cận sự nam, người đã quy y từ hôm nay trở đi cho đến trọn đời.” | Khôi phục trọn vẹn đoạn quy y Tam bảo 6.2–6.5 theo nguyên bản Pāli và TM chuẩn (bản số hóa cũ của HT. Thích Minh Châu lược gọn bằng dấu ba chấm '…'). |

### SN 51.17 — Kinh Sa-môn, Bà-la-môn Thứ Hai (Dutiyasamaṇabrāhmaṇasutta) (*Dutiyasamaṇabrāhmaṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.17:0.3` | *Dutiyasamaṇabrāhmaṇasutta* |  | Kinh Sa-môn, Bà-la-môn Thứ Hai (Dutiyasamaṇabrāhmaṇasutta) | Giữ nguyên tiêu đề khóa chuẩn từ phase4_20_headers.json ('Kinh Sa-môn, Bà-la-môn Thứ Hai (Dutiyasamaṇabrāhmaṇasutta)') thay vì chuỗi TM cũ 'Kinh Sa-môn và Bà-la-môn (2)'. |
| `sn51.17:1.1` | *“Ye hi keci, bhikkhave, atītamaddhānaṁ samaṇā vā brāhmaṇā vā anekavihitaṁ iddhividhaṁ paccan...* |  | “Này các Tỷ-kheo, phàm những Sa-môn hay Bà-la-môn nào trong thời quá khứ đã thực hiện nhiều loại thần thông—từ một hóa thà... | Giữ sát hai chi tiết gốc hay bị lược: abhijjamāne ('nước không nứt ra') và kāyena vasaṁ vattesuṁ ('dùng thân tự tại cho đến tận cõi Phạm thiên', thay vì chỉ dịch 'tự thân bay đến'). Phân biệt thì quá khứ (1.1, 4.6), tương lai (2.1, 5.1) và hiện tại (3.1, 6.1); bản cũ HT. Minh Châu gõ nhầm 'sẽ thực hiện' ở mục hiện tại [Vi-n 4]. |

### SN 51.19 — Kinh Thuyết Giảng Thần Thông (Iddhādidesanāsutta) (*Iddhādidesanāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.19:1.1` | *“Iddhiṁ vo, bhikkhave, desessāmi iddhipādañca iddhipādabhāvanañca iddhipādabhāvanāgāminiñca ...* |  | “Này các Tỷ-kheo, Ta sẽ thuyết giảng cho các thầy về thần thông, về như ý túc, về sự tu tập như ý túc, và về đạo lộ đưa đế... | Dịch iddhi là 'thần thông' để đồng bộ với tiêu đề khóa 0.3 ('Kinh Thuyết Giảng Thần Thông') và cụm anekavihitaṁ iddhividhaṁ (2.2), trong khi vẫn giữ thuật ngữ kinh điển 'như ý túc' cho iddhipāda. |

### SN 51.20 — Kinh Phân Tích (Vibhaṅgasutta) (*Vibhaṅgasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.20:1.1` | *“Cattārome, bhikkhave, iddhipādā bhāvitā bahulīkatā mahapphalā honti mahānisaṁsā”.* |  | “Này các Tỷ-kheo, bốn như ý túc này khi được tu tập, được làm cho sung mãn sẽ đưa đến quả lớn, lợi ích lớn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.20:2.1` | *Kathaṁ bhāvitā ca, bhikkhave, cattāro iddhipādā kathaṁ bahulīkatā mahapphalā honti mahānisaṁsā?* |  | Và này các Tỷ-kheo, bốn như ý túc được tu tập như thế nào, được làm cho sung mãn như thế nào thì đưa đến quả lớn, lợi ích ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.20:2.3` | *iti me chando na ca atilīno bhavissati, na ca atippaggahito bhavissati, na ca ajjhattaṁ saṅk...* |  | nghĩ rằng: như vậy, dục của ta sẽ không quá chùng xuống, cũng sẽ không quá căng thẳng, cũng sẽ không co rút bên trong, cũn... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.20:2.11` | *vīmaṁsāsamādhippadhānasaṅkhārasamannāgataṁ iddhipādaṁ bhāveti—* |  | tu tập như ý túc thành tựu thẩm sát định và tinh cần hành — | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.20:4.2` | *Yo, bhikkhave, chando uddhaccasahagato uddhaccasampayutto—* |  | Này các Tỷ-kheo, dục nào câu hữu với trạo cử, tương ưng với trạo cử — | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.20:6.2` | *Yo, bhikkhave, chando bahiddhā pañca kāmaguṇe ārabbha anuvikkhitto anuvisaṭo—* |  | Này các Tỷ-kheo, dục nào lấy năm dục trưởng dưỡng làm đối tượng mà bị tán loạn, bị phân tán ra bên ngoài — | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.20:7.3` | *Idha, bhikkhave, bhikkhuno pacchāpuresaññā suggahitā hoti sumanasikatā sūpadhāritā suppaṭivi...* |  | Này các Tỷ-kheo, ở đây tưởng trước sau của vị Tỷ-kheo được khéo nắm giữ, khéo tác ý, khéo thọ trì, khéo thể nhập bằng trí ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.20:8.3` | *‘atthi imasmiṁ kāye kesā lomā nakhā dantā taco maṁsaṁ nhāru aṭṭhi aṭṭhimiñjaṁ vakkaṁ hadayaṁ...* |  | ‘Trong thân này có tóc, lông, móng, răng, da, thịt, gân, xương, tủy xương, thận, tim, gan, hoành cách mô, lá lách, phổi, r... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.20:9.3` | *yehi vā pana ākārehi yehi liṅgehi yehi nimittehi rattiṁ chandasamādhippadhānasaṅkhārasamannā...* |  | hoặc ban đêm vị ấy tu tập như ý túc thành tựu dục định và tinh cần hành với những đặc trưng, những tướng trạng, những dấu ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.20:10.2` | *Idha, bhikkhave, bhikkhuno ālokasaññā suggahitā hoti divāsaññā svādhiṭṭhitā.* |  | Này các Tỷ-kheo, ở đây tưởng ánh sáng của vị Tỷ-kheo được khéo nắm giữ, tưởng ban ngày được khéo xác lập. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.20:11.1` | *Katamañca, bhikkhave, atilīnaṁ vīriyaṁ?* |  | Và này các Tỷ-kheo, thế nào là tinh tấn quá chùng xuống? | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.20:14.2` | *Yaṁ, bhikkhave, vīriyaṁ bahiddhā pañca kāmaguṇe ārabbha anuvikkhittaṁ anuvisaṭaṁ—idaṁ vuccat...* |  | Này các Tỷ-kheo, tinh tấn nào lấy năm dục trưởng dưỡng làm đối tượng mà bị tán loạn, bị phân tán ra bên ngoài — này các Tỷ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.20:24.1` | *Evaṁ bhāvitesu kho, bhikkhave, bhikkhu catūsu iddhipādesu evaṁ bahulīkatesu, anekavihitaṁ id...* |  | Này các Tỷ-kheo, khi bốn như ý túc được tu tập như vậy, được làm cho sung mãn như vậy, vị Tỷ-kheo thực hiện nhiều loại thầ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.20:24.3` | *Dasamaṁ.* |  | Kinh thứ mười. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.20:25.3` | *Dve samaṇabrāhmaṇā bhikkhu,* |  | Hai kinh Sa-môn và Bà-la-môn, kinh Tỷ-kheo, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 51.21 — Kinh Con Đường (Maggasutta) (*Maggasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.21:1.19` | *yathā divā tathā rattiṁ yathā rattiṁ tathā divā’—* |  | ban ngày thế nào thì ban đêm thế ấy, ban đêm thế nào thì ban ngày thế ấy— | Bảo toàn đúng vị trí đóng ngoặc đơn ‘ ’ của ấn bản Mahāsaṅgīti ở cuối câu 1.19 trước dấu ‘—’ (bản tiếng Anh Sujato chuyển dấu đóng ngoặc sang cuối câu 1.20 để song song cấu trúc với 1.11). |
| `sn51.21:2.1` | *Evaṁ bhāvitesu kho, bhikkhave, bhikkhu catūsu iddhipādesu evaṁ bahulīkatesu anekavihitaṁ idd...* |  | Này các Tỷ-kheo, khi bốn như ý túc được tu tập như vậy, được làm cho sung mãn như vậy, vị Tỷ-kheo thực hiện nhiều loại thầ... | Thống nhất công thức TM 'dùng thân làm chủ cho đến tận cõi Phạm thiên' cho cả 5 chỗ xuất hiện trong lô (sn51.21:2.1, sn51.22:5.3, sn51.22:6.4, sn51.27:2.2, sn51.28:2.1). |

### SN 51.22 — Kinh Quả Cầu Sắt (Ayoguḷasutta) (*Ayoguḷasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.22:1.4` | *“Abhijānāmi khvāhaṁ, ānanda, iddhiyā manomayena kāyena brahmalokaṁ upasaṅkamitā”ti.* |  | “Này Ānanda, Ta tự biết mình từng dùng thần thông, với thân do ý tạo, đi đến cõi Phạm thiên.” | Dịch trọn vẹn câu khẳng định trong nguyên bản Pāli thay vì rút gọn như bản dịch tiếng Anh ('I do, Ānanda'). Tương tự ở sn51.22:1.6. |
| `sn51.22:2.1` | *“Yañca kho omāti, bhante, bhagavā iddhiyā manomayena kāyena brahmalokaṁ upasaṅkamituṁ, yañca...* |  | “Bạch Thế Tôn, việc Thế Tôn có khả năng dùng thần thông với thân do ý tạo đi đến cõi Phạm thiên, và việc Thế Tôn tự biết m... | Ghi nhận động từ ít gặp omāti (theo NCPED: đo lường đến, có khả năng/năng lực); dịch là 'có khả năng', tránh dịch nhầm hoặc lược mệnh đề so sánh giữa thân do ý tạo (manomaya kāya) và thân cấu tạo từ bốn đại (cātumahābhūtika kāya). |
| `sn51.22:3.1` | *Yasmiṁ, ānanda, samaye tathāgato kāyampi citte samodahati cittampi kāye samodahati, sukhasañ...* |  | Này Ānanda, vào lúc nào Như Lai hợp nhất thân vào trong tâm và hợp nhất tâm vào trong thân, rồi nhập vào và an trú nơi lạc... | Dịch samodahati là 'hợp nhất' (đặt tập trung vào nhau) và phân biệt rõ cấp so sánh hơn (-tara) của 4 tính từ ở 3.2/4.1/4.3 (nhẹ nhàng hơn, mềm mại hơn, dễ sử dụng hơn, chói sáng hơn). |
| `sn51.22:4.1` | *Seyyathāpi, ānanda, ayoguḷo divasaṁ santatto lahutaro ceva hoti mudutaro ca kammaniyataro ca...* |  | Này Ānanda, ví như quả cầu sắt được nung nóng suốt cả ngày trở nên nhẹ nhàng hơn, mềm mại hơn, dễ sử dụng hơn và chói sáng... | Theo ngữ cảnh vật lý của quả cầu sắt (ayoguḷo), santatto mang nghĩa 'được nung nóng suốt cả ngày' (không dùng nghĩa tâm lý 'buồn rầu/sầu muộn' trong mục tra tự động dict_lookup.json). |
| `sn51.22:6.1` | *Seyyathāpi, ānanda, tūlapicu vā kappāsapicu vā lahuko vātūpādāno appakasireneva pathaviyā ve...* |  | Này Ānanda, ví như chùm bông gòn hay chùm bông vải nhẹ nhàng, được gió nâng lên, dễ dàng từ mặt đất bay lên hư không; | Phân biệt rõ tūlapicu ('chùm bông gòn') và kappāsapicu ('chùm bông vải'), đồng thời giữ sát tính từ ghép vātūpādāno ('được gió nâng lên'). |

### SN 51.23 — Kinh Tỷ-kheo (Bhikkhusutta) (*Bhikkhusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.23:1.8` | *Imesaṁ kho, bhikkhave, catunnaṁ iddhipādānaṁ bhāvitattā bahulīkatattā bhikkhu āsavānaṁ khayā...* |  | Này các Tỷ-kheo, chính do tu tập và làm cho sung mãn bốn như ý túc này, Tỷ-kheo do đoạn tận các lậu hoặc, tự mình với thắn... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 51.24 — Kinh Thanh Tịnh (Suddhikasutta) (*Suddhikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.24:0.3` | *Suddhikasutta* |  | Kinh Thanh Tịnh (Suddhikasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 51.26 — Kinh Quả Thứ Hai (Dutiyaphalasutta) (*Dutiyaphalasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.26:2.4` | *no ce diṭṭheva dhamme paṭikacca aññaṁ ārādheti, no ce maraṇakāle aññaṁ ārādheti; atha pañcan...* |  | nếu ngay trong hiện tại vị ấy không sớm thành tựu chánh trí, và đến lúc lâm chung cũng không thành tựu chánh trí, thì do đ... | Dịch trọn 5 hạng Bất Lai nối tiếp 2 kết quả đầu (paṭikacca = sớm thành tựu chánh trí ở 2.2; lúc lâm chung ở 2.3), thống nhất gạch nối chuẩn 'Bát-Niết-bàn' (giữ đúng viết hoa 'Niết-bàn' theo Hiến pháp v1.1.0-LOCKED) và ghi chú cõi Sắc cứu cánh (Akaniṭṭha). |

### SN 51.28 — Kinh Ānanda Thứ Hai (Dutiyaānandasutta) (*Dutiyaānandasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.28:1.3` | *Bhagavaṁmūlakā no, bhante, dhammā bhagavaṁnettikā …pe….* |  | “Bạch Thế Tôn, các pháp của chúng con lấy Thế Tôn làm gốc, lấy Thế Tôn làm vị dẫn đạo …” | Bổ sung cặp ngoặc kép “ ” để đánh dấu lời bạch trực tiếp của Tôn giả Ānanda (bản MS lược dấu ngoặc ở đoạn này). Không tự bổ sung vế 'bhagavaṁpaṭisaraṇā' bị lược sau …pe…. |

### SN 51.29 — Kinh Tỷ-kheo Thứ Nhất (Paṭhamabhikkhusutta) (*Paṭhamabhikkhusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.29:1.2` | *“katamā nu kho, bhante, iddhi, katamo iddhipādo, katamā iddhipādabhāvanā, katamā iddhipādabh...* |  | “Bạch Thế Tôn, thế nào là thần thông, thế nào là như ý túc, thế nào là sự tu tập như ý túc, thế nào là đạo lộ đưa đến sự t... | Thống nhất với sn51_b03 (SN 51.19) và TM: dịch iddhi là 'thần thông' (bản cũ HT. Thích Minh Châu dịch 'như ý lực' trong câu hỏi rồi lại lược gộp cả đoạn [Vi-n 3-6.] thành một câu thiếu định nghĩa). Bản dịch mới khôi phục trọn vẹn 4 mục định nghĩa theo nguyên bản Mahāsaṅgīti (2.1–5.4). |
| `sn51.29:4.5` | *vīmaṁsāsamādhippadhānasaṅkhārasamannāgataṁ iddhipādaṁ bhāveti—* |  | tu tập như ý túc thành tựu thẩm sát định và tinh cần hành— | Kế thừa TM và sn51_b03: dùng công thức 'như ý túc thành tựu … và tinh cần hành', dịch vīmaṁsā là 'thẩm sát' (tránh trùng với 'tư duy' của sammāsaṅkappa). Viết thường 'như ý túc' thống nhất giữa 4.2 và 4.5, nối dấu '—' sát Pāli gốc (không thêm khoảng trắng thừa). |

### SN 51.30 — Kinh Tỷ-kheo Thứ Hai (Dutiyabhikkhusutta) (*Dutiyabhikkhusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.30:1.4` | *“Bhagavaṁmūlakā no, bhante, dhammā bhagavaṁnettikā …pe….* |  | “Bạch Thế Tôn, các pháp của chúng con lấy Thế Tôn làm cội nguồn, lấy Thế Tôn làm người dẫn dắt …” | Hiệu đính dấu ngoặc kép từ MS gốc: ấn bản Mahāsaṅgīti mở ngoặc '“' ở đầu câu thỉnh cầu nhưng thiếu ngoặc đóng '”' trước lời Thế Tôn đáp ở 2.1 (tổng dq=3/2). Đã bổ sung ngoặc đóng '”' cuối 1.4 để đạt cân bằng diff=0/0 (3/3). Đồng thời khôi phục toàn bộ kinh SN 51.30 (bản cũ HT. Thích Minh Châu lược toàn bài thành một dòng dẫn chiếu nhầm sang kinh 28 thay vì kinh 29). |

### SN 51.31 — Kinh Mục-kiền-liên (Moggallānasutta) (*Moggallānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.31:2.1` | *“Bhagavaṁmūlakā no, bhante, dhammā bhagavaṁnettikā …pe…* |  | “Bạch Thế Tôn, các pháp của chúng con lấy Thế Tôn làm cội nguồn, lấy Thế Tôn làm người dẫn dắt …” | Hiệu đính dấu ngoặc kép từ MS gốc: ấn bản Mahāsaṅgīti mở ngoặc '“' ở đầu câu thỉnh cầu nhưng thiếu ngoặc đóng '”' trước lời Thế Tôn đáp ở 2.2 (tổng dq=3/2). Đã bổ sung ngoặc đóng '”' cuối 2.1 để đạt cân bằng diff=0/0 (3/3). |
| `sn51.31:3.12` | *iti me vīmaṁsā na ca atilīnā bhavissati, na ca atippaggahitā bhavissati, na ca ajjhattaṁ saṅ...* |  | nghĩ rằng: như vậy, sự thẩm sát của ta sẽ không quá chùng xuống, cũng sẽ không quá căng thẳng, cũng sẽ không co rút bên tr... | Dịch vīmaṁsā là 'sự thẩm sát' (đồng bộ với 'thẩm sát định' ở 3.11) thay cho 'tư duy' trong bản cũ HT. Thích Minh Châu; giữ dấu '…' tương ứng '…pe…' cuối đoạn và hạ chữ thường 'như vậy' ở 3.13 theo cú pháp gốc ('iti vivaṭena...'). Không thêm dấu ngoặc đơn '‘ ’' ngoài MS gốc để giữ cân bằng tuyệt đối. |
| `sn51.31:4.1` | *Imesañca pana, bhikkhave, catunnaṁ iddhipādānaṁ bhāvitattā bahulīkatattā moggallāno bhikkhu ...* |  | Và này các Tỷ-kheo, do tu tập, do làm cho sung mãn bốn như ý túc này mà Tỷ-kheo Mục-kiền-liên thực hiện nhiều loại thần th... | Giữ nguyên chi tiết 'như vậy' (evaṁ) và vế 'từ nhiều hóa thành một' (bahudhāpi hutvā eko hoti) có mặt trong SN 51.31:4.1 (khác với SN 51.32:4.1 lược cả hai); dịch sát 'kāyena vasaṁ vatteti' là 'dùng thân tự tại cho đến tận cõi Phạm thiên'. |

### SN 51.32 — Kinh Như Lai (Tathāgatasutta) (*Tathāgatasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.32:2.1` | *“Bhagavaṁmūlakā no, bhante, dhammā …pe…* |  | “Bạch Thế Tôn, các pháp của chúng con lấy Thế Tôn làm cội nguồn …” | Hiệu đính dấu ngoặc kép từ MS gốc: ấn bản Mahāsaṅgīti mở ngoặc '“' ở đầu câu thỉnh cầu nhưng thiếu ngoặc đóng '”' trước lời Thế Tôn đáp ở 2.2 (tổng dq=3/2). Đã bổ sung ngoặc đóng '”' cuối 2.1 để đạt cân bằng diff=0/0 (3/3). Đồng thời khôi phục toàn bộ kinh SN 51.32 (bản cũ HT. Thích Minh Châu lược gọn bằng ghi chú 'Giống như kinh 31'). |
| `sn51.32:3.2` | *Idha, bhikkhave, tathāgato chandasamādhippadhānasaṅkhārasamannāgataṁ iddhipādaṁ bhāveti—* |  | Ở đây, này các Tỷ-kheo, Như Lai tu tập như ý túc thành tựu dục định và tinh cần hành— | Bám sát nguyên bản Pāli dùng chủ ngữ 'tathāgato' (Như Lai); lưu ý bản EN Sujato tham chiếu ở đoạn này ghi nhầm là 'a mendicant'. Ở các đoạn 3.4, 3.8, 3.13, 3.17 dùng đại từ tôn kính 'Ngài' thay cho 'vị ấy' của chuỗi TM tự động vốn sao chép từ SN 51.31. |
| `sn51.32:3.12` | *iti me vīmaṁsā na ca atilīnā bhavissati, na ca atipaggahitā bhavissati, na ca ajjhattaṁ saṅk...* |  | nghĩ rằng: như vậy, sự thẩm sát của Ta sẽ không quá chùng xuống, cũng sẽ không quá căng thẳng, cũng sẽ không co rút bên tr... | Ghi nhận dị bản chính tả nhỏ trong MS: ghi 'atipaggahitā' (một 'p') thay vì dạng hai 'pp' ('atippaggahito' ở 3.3 và 'atippaggahitā' ở SN 51.31:3.12); nghĩa vẫn là 'quá căng thẳng'. Không có '…pe…' cuối câu nên đoạn 3.13–3.17 được trình bày trọn vẹn đúng theo MS. |
| `sn51.32:4.4` | *(Chapi abhiññāyo vitthāretabbā.)* |  | (Cả sáu thắng trí cũng cần được trình bày đầy đủ.) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.32:5.1` | *Maggo ayoguḷo bhikkhu,* |  | Con Đường, Quả Cầu Sắt, Tỷ-kheo, | Dịch trọn bài kệ tóm tắt (uddāna) của Phẩm 3 Ayoguḷavagga, đồng bộ tên gọi các bài kinh với bảng tiêu đề khóa cứng phase4_21_headers.json (sn51_b05 và sn51_b06). |

### SN 51.33–44 — Các Kinh Sông Hằng (Gaṅgānadīādisutta) (*Gaṅgānadīādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.33-44:0.2` | *4. Gaṅgāpeyyālavagga* |  | 4. Phẩm Lược Thuyết Sông Hằng | Khóa cứng theo phase4_21_headers.json: '4. Phẩm Lược Thuyết Sông Hằng' (thống nhất với sn47–sn50, thay cho 'IV. Phẩm Sông Hằng Rộng Thuyết' của bản HT. Minh Châu). |
| `sn51.33-44:1.1` | *“Seyyathāpi, bhikkhave, gaṅgā nadī pācīnaninnā pācīnapoṇā pācīnapabbhārā;* |  | “Ví như, này các Tỷ-kheo, sông Hằng thiên về phương Đông, hướng về phương Đông, xuôi về phương Đông; | Dịch đầy đủ toàn bộ đoạn 1.1–2.1 (bản HT. Minh Châu chỉ ghi một dòng chỉ dẫn rút gọn), kế thừa tm_matches.json và sn51_b01_final.json ('Như ý túc thành tựu dục định và tinh cần hành', 'tấn định …', 'tâm định …', 'thẩm sát định và tinh cần hành'). |
| `sn51.33-44:1.3` | *Kathañca, bhikkhave, bhikkhu cattāro iddhipāde bhāvento cattāro iddhipāde bahulīkaronto nibb...* |  | Và này các Tỷ-kheo, vị Tỷ-kheo tu tập bốn Như ý túc như thế nào, làm cho sung mãn bốn Như ý túc như thế nào, thì thiên về ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn51.33-44:2.2` | *Dvādasamaṁ.* |  | Kinh thứ mười hai. | Bổ sung dòng kết thúc kinh ('Kinh thứ mười hai.', dvādasa = 12) và kết thúc phẩm ('Phẩm Lược Thuyết Sông Hằng là phẩm thứ tư.') cùng kệ uddāna 3.0–3.4 bị lược trong bản HT. Minh Châu. |
| `sn51.33-44:3.2` | *cha ninnā ca samuddato;* |  | và sáu kinh thiên về biển; | Viết thường 'và sáu kinh thiên về biển;' theo mạch nối tiếp sau dấu phẩy ở 3.1 (đồng bộ sn47_b10, sn48_b10, sn49_b01, sn50_b01). |

### SN 51.45–54 — Phẩm Không Phóng Dật (Appamādavagga) (*Appamādavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.45-54:0.1` | *Saṁyutta Nikāya 51.45* |  | Tương Ưng Bộ 51.45–54 | Bản Pāli Mahāsaṅgīti ghi số rút gọn '51.45' (tương tự '51.55', '51.67'); giữ khóa tiêu đề chuẩn trọn phẩm theo phase4_21_headers.json ('51.45–54', '51.55–66', '51.67–76'). |
| `sn51.45-54:2.3` | *Rājā candimasūriyā,* |  | Vua, Mặt Trăng và Mặt Trời, | Dịch đúng thứ tự Pāli 'Vua, Mặt Trăng và Mặt Trời,' (candima = Mặt Trăng, sūriyā = Mặt Trời; EN Sujato đảo thành 'sun and moon'). |

### SN 51.55–66 — Phẩm Việc Cần Sức Lực (Balakaraṇīyavagga) (*Balakaraṇīyavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.55-66:0.2` | *6. Balakaraṇīyavagga* |  | 6. Phẩm Việc Cần Sức Lực | Khóa cứng theo phase4_21_headers.json: '6. Phẩm Việc Cần Sức Lực' (thay cho 'VI: Phẩm Việc Làm Cần Sức Mạnh' của bản HT. Minh Châu). |
| `sn51.55-66:2.1` | *Balaṁ bījañca nāgo ca,* |  | Sức Lực, Hạt Giống và Loài Rồng, | Đồng bộ từ vựng uddāna với sn47_b10, sn48_b10, sn49_b01, sn50_b01 thay cho TM cũ: 'Loài Rồng' (nāgo, thay 'Long Vương'), 'Râu Lúa' (sūkiyā, thay 'Râu Lúa Mì'), 'hai bài Mây' (dve meghā, thay 'hai bài Mây Mưa'). |

### SN 51.67–76 — Phẩm Tầm Cầu (Esanāvagga) (*Esanāvagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.67-76:2.2` | *Bhavo ca dukkhatā tisso;* |  | Hữu và ba Khổ Tính; | Đồng bộ từ vựng uddāna với sn47_b10, sn48_b10, sn49_b01, sn50_b01 thay cho TM cũ: 'Khổ Tính' (dukkhatā, thay 'Khổ Tánh'), 'Não Hại' (nīgho, thay 'Chướng Ngại'). |
| `sn51.67-76:2.4` | *Vedanā taṇhā tasinā cāti.* |  | Thọ, Khát Ái và Cơn Khát. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 51.77–86 — Các Kinh Bộc Lưu (Oghādisutta) (*Oghādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn51.77-86:1.3` | *Rūparāgo, arūparāgo, māno, uddhaccaṁ, avijjā—* |  | Sắc tham, vô sắc tham, mạn, trạo cử, vô minh— | Dịch đầy đủ đoạn 1.1–1.13 (bản HT. Minh Châu chỉ ghi một dòng chỉ dẫn rút gọn); bảo toàn dấu gạch ngang dài '—' đúng theo nguyên bản Bilara Pāli tại 1.3. |
| `sn51.77-86:1.5` | *Imesaṁ kho, bhikkhave, pañcannaṁ uddhambhāgiyānaṁ saṁyojanānaṁ abhiññāya pariññāya parikkhay...* |  | Này các Tỷ-kheo, để thắng tri, để liễu tri, để đoạn tận, để từ bỏ năm thượng phần kiết sử này, bốn Như ý túc cần phải tu tập. | Đồng bộ với sn46_b11, sn47_b10, sn48_b10, sn50_b01: 'để thắng tri, để liễu tri, để đoạn tận, để từ bỏ năm thượng phần kiết sử này, bốn Như ý túc cần phải tu tập.'. |
| `sn51.77-86:1.12` | *(Yathā maggasaṁyuttaṁ tathā vitthāretabbaṁ.)* |  | (Tương Ưng Đạo được triển khai đầy đủ như thế nào thì ở đây cũng cần được triển khai đầy đủ như vậy.) | Đồng bộ với sn48.115-124:1.10: '(Tương Ưng Đạo được triển khai đầy đủ như thế nào thì ở đây cũng cần được triển khai đầy đủ như vậy.)'. |
| `sn51.77-86:2.3` | *Kāmaguṇā nīvaraṇā,* |  | Dục Lạc và Triền Cái, | Đồng bộ uddāna với sn47_b10, sn48_b10, sn49_b01, sn50_b01: dùng 'Dục Lạc' (kāmaguṇā) và viết hoa tiêu đề mục 'Các Uẩn, Hạ và Thượng Phần Kiết Sử.'. |
| `sn51.77-86:2.5` | *Iddhipādasaṁyuttaṁ sattamaṁ.* |  | Tương Ưng Như Ý Túc là tương ưng thứ bảy. | Bổ sung dòng kết trọn Tương Ưng thứ bảy bị lược trong bản HT. Minh Châu: 'Tương Ưng Như Ý Túc là tương ưng thứ bảy.' (đồng bộ mẫu kết tương ưng ở sn47–sn50). |

### SN 52.8 — Kinh Nhà Gỗ Salaḷa (Salaḷāgārasutta) (*Salaḷāgārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn52.8:2.1` | *“Evameva kho, āvuso, bhikkhuṁ cattāro satipaṭṭhāne bhāventaṁ cattāro satipaṭṭhāne bahulīkaro...* |  | “Cũng vậy, này chư Hiền, đối với vị Tỷ-kheo đang tu tập bốn niệm xứ, đang làm cho sung mãn bốn niệm xứ, giả sử các vị vua ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn52.8:3.4` | *Kathañcāvuso, bhikkhu cattāro satipaṭṭhāne bhāveti, cattāro satipaṭṭhāne bahulīkarotīti?* |  | Và này chư Hiền, vị Tỷ-kheo tu tập bốn niệm xứ, làm cho sung mãn bốn niệm xứ như thế nào? | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 52.9 — Kinh Rừng Ambapāli (Ambapālivanasutta) (*Ambapālivanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn52.9:0.3` | *Ambapālivanasutta* |  | Kinh Rừng Ambapāli (Ambapālivanasutta) | Chuẩn hóa chính tả Pāli đủ dấu phụ 'Ambapāli' (khắc phục lỗi 'Ambapàla' trong bản tham khảo cũ), cùng 'Tỳ-xá-ly' (Vesālī) và 'Xá-lợi-phất' (Sāriputta) theo bảng proper_noun_canonical_map. |
| `sn52.9:2.1` | *“Vippasannāni kho te, āvuso anuruddha, indriyāni, parisuddho mukhavaṇṇo pariyodāto.* |  | “Này Hiền giả Anuruddha, các căn của Hiền giả thật trong sáng, sắc mặt thanh tịnh và rạng rỡ. | Phân biệt xưng hô theo số: dùng 'này Hiền giả' khi đối thoại 1-1 giữa Tôn giả Xá-lợi-phất và Tôn giả Anuruddha (sn52.9), và dùng 'này chư Hiền' khi Tôn giả Anuruddha trả lời nhiều Tỷ-kheo (sn52.10–24). |
| `sn52.9:2.5` | *Idhāhaṁ, āvuso, kāye kāyānupassī viharāmi ātāpī sampajāno satimā, vineyya loke abhijjhādoman...* |  | Ở đây, này Hiền giả, tôi sống quán thân nơi thân, nhiệt tâm, tỉnh giác, chánh niệm, nhiếp phục tham ưu ở đời; | Đồng bộ công thức bốn niệm xứ theo sn47_b01 ('sống quán thân nơi thân, nhiệt tâm, tỉnh giác, chánh niệm, nhiếp phục tham ưu ở đời'), giữ nguyên tỉnh lược '…' tại các đoạn …pe… khớp 1-1 nguyên bản Pāli và bảo toàn dấu '—' nối mệnh đề ở sn52.9:2.8, sn52.10:2.7, sn52.11:2.7. |
| `sn52.9:2.10` | *Yo so, āvuso, bhikkhu arahaṁ khīṇāsavo vusitavā katakaraṇīyo ohitabhāro anuppattasadattho pa...* |  | Này Hiền giả, vị Tỷ-kheo nào là bậc A-la-hán, các lậu hoặc đã đoạn tận, tu hành thành mãn, việc nên làm đã làm, đã đặt gán... | Dịch vusitavā là 'tu hành thành mãn' (đồng bộ sn47.4:4.1, không tự chêm danh từ Phạm hạnh); chuẩn hóa 'Tỷ-kheo' và 'bậc A-la-hán'. |
| `sn52.9:3.2` | *Ye mayaṁ āyasmato anuruddhassa sammukhāva assumha āsabhiṁ vācaṁ bhāsamānassā”ti.* |  | khi chúng tôi ngay trước mặt được nghe Tôn giả Anuruddha tuyên thuyết lời như ngưu vương.” | Giữ trọn ẩn dụ kinh điển 'lời tuyên thuyết như ngưu vương' cho āsabhiṁ vācaṁ. |

### SN 52.10 — Kinh Trọng Bệnh (Bāḷhagilānasutta) (*Bāḷhagilānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn52.10:1.1` | *Ekaṁ samayaṁ āyasmā anuruddho sāvatthiyaṁ viharati andhavanasmiṁ ābādhiko dukkhito bāḷhagilāno.* |  | Một thời, Tôn giả Anuruddha trú tại Xá-vệ, trong rừng Andhavana, bị bệnh, đau khổ, lâm trọng bệnh. | Bảo toàn tên rừng 'Andhavana' đủ dạng Pāli (thay vì rút ngắn thành 'Andha' như bản cũ); dịch cittaṁ na pariyādāya tiṭṭhanti là 'không chiếm lĩnh và ngự trị tâm'. |
| `sn52.10:3.1` | *Rahogatena dve vuttā,* |  | Hai bài Kinh Độc Cư đã được thuyết, | Dịch đủ 4 câu kệ uddāna kết Phẩm Độc Cư, tên 10 bài khớp bảng tiêu đề khóa phase4_21_headers.json (sn52_b01 và sn52_b02). |

### SN 52.11 — Kinh Ngàn Kiếp (Kappasahassasutta) (*Kappasahassasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn52.11:2.9` | *Imesañca panāhaṁ, āvuso, catunnaṁ satipaṭṭhānānaṁ bhāvitattā bahulīkatattā kappasahassaṁ anu...* |  | Và này chư Hiền, do tu tập, do làm cho sung mãn bốn niệm xứ này mà tôi tùy niệm được một ngàn kiếp.” | Khóa cứng kappasahassaṁ là 'một ngàn kiếp' (1.000 kiếp) và anussarāmi là 'tùy niệm' theo Hiến pháp v1.1.0-LOCKED; thống nhất câu dẫn 'Và này chư Hiền, do tu tập, do làm cho sung mãn bốn niệm xứ này mà tôi ...' xuyên suốt sn52.12–52.24. |

### SN 52.12 — Kinh Thần Túc (Iddhividhasutta) (*Iddhividhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn52.12:1.1` | *“Imesañca panāhaṁ, āvuso, catunnaṁ satipaṭṭhānānaṁ bhāvitattā bahulīkatattā anekavihitaṁ idd...* |  | “Và này chư Hiền, do tu tập, do làm cho sung mãn bốn niệm xứ này mà tôi chứng nghiệm nhiều loại thần thông—từ một thân hóa... | Dịch sát động từ vasaṁ vattemi ('có thể tự tại cho đến tận Phạm thiên giới'), khắc phục cách phóng dịch 'bay đến' trong bản tham khảo cũ. |

### SN 52.13 — Kinh Thiên Nhĩ (Dibbasotasutta) (*Dibbasotasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn52.13:1.1` | *“Imesañca panāhaṁ, āvuso, catunnaṁ satipaṭṭhānānaṁ bhāvitattā bahulīkatattā dibbāya sotadhāt...* |  | “Và này chư Hiền, do tu tập, do làm cho sung mãn bốn niệm xứ này mà với thiên nhĩ giới thanh tịnh, siêu nhân, tôi nghe đượ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 52.14 — Kinh Tha Tâm Thông (Cetopariyasutta) (*Cetopariyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn52.14:1.3` | *avimuttaṁ vā cittaṁ ‘avimuttaṁ cittan’ti pajānāmī”ti.* |  | tâm chưa giải thoát thì tôi rõ biết là ‘tâm chưa giải thoát’.” | Hiệu đính lỗi nghiêm trọng trong bản tham khảo cũ: avimuttaṁ có tiền tố phủ định a- nghĩa là 'tâm chưa giải thoát', bản cũ dịch nhầm thành 'tâm giải thoát'. |

### SN 52.16 — Kinh Nghiệp Thọ (Kammasamādānasutta) (*Kammasamādānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn52.16:1.1` | *“Imesañca panāhaṁ, āvuso, catunnaṁ satipaṭṭhānānaṁ bhāvitattā bahulīkatattā atītānāgatapaccu...* |  | “Và này chư Hiền, do tu tập, do làm cho sung mãn bốn niệm xứ này mà tôi rõ biết như thật quả dị thục của việc thọ lãnh ngh... | Hiệu đính lỗi nghiêm trọng trong bản tham khảo cũ: hetuso nghĩa là 'theo nhân' (bản cũ dịch nhầm 'tùy thuộc về thân'); dịch ṭhānaso hetuso là 'xét theo căn cứ và theo nhân' và kammasamādānānaṁ là 'các nghiệp đã thọ lãnh'. |

### SN 52.20 — Kinh Căn Thượng Hạ (Indriyaparopariyattasutta) (*Indriyaparopariyattasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn52.20:1.1` | *“Imesañca panāhaṁ, āvuso, catunnaṁ satipaṭṭhānānaṁ bhāvitattā bahulīkatattā parasattānaṁ par...* |  | “Và này chư Hiền, do tu tập, do làm cho sung mãn bốn niệm xứ này mà tôi rõ biết như thật các căn thượng hạ của các chúng s... | Bám sát nguyên bản Pāli MS, không tự ý thêm mệnh đề 'cetasā ceto paricca' ('after encompassing them with my mind') như bản tiếng Anh tham khảo. |

### SN 52.21 — Các Kinh Thiền (Jhānādisutta) (*Jhānādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn52.21:1.1` | *“Imesañca panāhaṁ, āvuso, catunnaṁ satipaṭṭhānānaṁ bhāvitattā bahulīkatattā jhānavimokkhasam...* |  | “Và này chư Hiền, do tu tập, do làm cho sung mãn bốn niệm xứ này mà tôi rõ biết như thật sự tạp nhiễm, sự thanh tịnh và sự... | Dịch đủ 4 pháp (các bậc thiền, giải thoát, định và thiền chứng) và 3 trạng thái (sự tạp nhiễm, sự thanh tịnh và sự xuất khởi), khắc phục thiếu sót bỏ samāpatti trong bản cũ. |

### SN 52.23 — Kinh Thiên Nhãn (Dibbacakkhusutta) (*Dibbacakkhusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn52.23:1.1` | *“Imesañca panāhaṁ, āvuso, catunnaṁ satipaṭṭhānānaṁ bhāvitattā bahulīkatattā dibbena cakkhunā...* |  | “Và này chư Hiền, do tu tập, do làm cho sung mãn bốn niệm xứ này mà với thiên nhãn thanh tịnh, siêu nhân, tôi thấy các chú... | Dịch đủ mệnh đề kết 'rõ biết các chúng sinh tùy theo nghiệp mà đi đến' bị bản cũ bỏ sót; thống nhất chính tả 'chúng sinh'. |

### SN 52.24 — Kinh Lậu Tận (Āsavakkhayasutta) (*Āsavakkhayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn52.24:1.1` | *“Imesañca panāhaṁ, āvuso, catunnaṁ satipaṭṭhānānaṁ bhāvitattā bahulīkatattā āsavānaṁ khayā a...* |  | “Và này chư Hiền, do tu tập, do làm cho sung mãn bốn niệm xứ này mà nhờ đoạn tận các lậu hoặc, ngay trong hiện tại, tự mìn... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn52.24:2.1` | *Mahābhiññaṁ iddhi dibbaṁ,* |  | Đại Thắng Trí, Thần Thông, Thiên Nhĩ, | Dịch đủ 4 câu kệ uddāna kết Phẩm Thứ Hai và dòng kết Tương Ưng Anuruddha là tương ưng thứ tám. |

### SN 53.1–12 — Các Kinh Thiền (Jhānādisutta) (*Jhānādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn53.1-12:0.2` | *1. Gaṅgāpeyyālavagga* |  | 1. Phẩm Lược Thuyết Sông Hằng | Khóa cứng theo phase4_21_headers.json: '1. Phẩm Lược Thuyết Sông Hằng' (thống nhất với sn47–sn51, thay cho 'I: Phẩm Sông Hằng Rộng Thuyết' và tiêu đề phụ sai 'Thanh Tịnh Thứ Nhất' của bản HT. Minh Châu). |
| `sn53.1-12:1.2` | *Tatra kho …pe…* |  | Tại đó … | Dịch bám sát lược văn Bilara Pāli ('Tại đó …'), không tự thêm 'Thế Tôn thuyết giảng như sau:' khi nguyên bản để …pe…. |
| `sn53.1-12:1.5` | *Idha, bhikkhave, bhikkhu vivicceva kāmehi vivicca akusalehi dhammehi savitakkaṁ savicāraṁ vi...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo ly dục, ly các pháp bất thiện, chứng đạt và an trú Thiền thứ nhất, một trạng thái có tầ... | Sửa 'do ly dục sinh' của HT. Minh Châu thành 'do viễn ly sinh' (bám sát vivekajaṁ và chuẩn chính tả 'sinh' v1.1.0-LOCKED); đồng bộ thứ tự với tm_matches.json, sn45.8 và sn48.10. |
| `sn53.1-12:1.6` | *Vitakkavicārānaṁ vūpasamā ajjhattaṁ sampasādanaṁ cetaso ekodibhāvaṁ avitakkaṁ avicāraṁ samād...* |  | Do tầm và tứ lắng dịu, vị ấy chứng đạt và an trú Thiền thứ hai, một trạng thái nội tĩnh, nhất tâm, không tầm, không tứ, vớ... | Dùng 'Do tầm và tứ lắng dịu' (vūpasamā mang nghĩa nội động lắng dịu, đồng bộ sn45.8 và sn48.10 thay cho 'Do làm lắng dịu' của TM); sửa 'nhất tâm' / dạng cũ của 'sinh' của HT. Minh Châu thành 'nhất tâm' / 'sinh'. |
| `sn53.1-12:1.7` | *Pītiyā ca virāgā upekkhako ca viharati sato ca sampajāno sukhañca kāyena paṭisaṁvedeti, yaṁ ...* |  | Và do sự phai dần của hỷ, vị ấy an trú xả, có niệm và tỉnh giác, cảm nhận lạc bằng thân, chứng đạt và an trú Thiền thứ ba,... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn53.1-12:1.8` | *Sukhassa ca pahānā dukkhassa ca pahānā pubbeva somanassadomanassānaṁ atthaṅgamā adukkhamasuk...* |  | Do từ bỏ lạc và từ bỏ khổ, và do hỷ, ưu đã chấm dứt ngay từ trước, vị ấy chứng đạt và an trú Thiền thứ tư, bất khổ bất lạc... | Dịch 'ngay từ trước đó' (pubbeva) và dùng thuật ngữ 'bất khổ bất lạc' (adukkhamasukhaṁ, khớp chú thích mục vedanā trong Hiến pháp v1.1.0-LOCKED). |
| `sn53.1-12:2.6` | *tatiyaṁ jhānaṁ …* |  | Thiền thứ ba … | Thống nhất gọi 'Thiền thứ ba …' và 'chứng đạt và an trú Thiền thứ tư.' đồng bộ với 1.5–1.8, 2.5, sn45.8, sn48.10 (thay cho 'tam thiền' / 'tứ thiền' lệch phong cách trong tm_matches.json). |
| `sn53.1-12:2.9` | *Dvādasamaṁ.* |  | Kinh thứ mười hai. | Bổ sung dòng kết kinh ('Kinh thứ mười hai.', dvādasa = 12), kết phẩm ('Phẩm Lược Thuyết Sông Hằng là phẩm thứ nhất.') và kệ uddāna 3.0–3.4 bị lược trong bản HT. Minh Châu; 3.2 viết thường 'và sáu kinh thiên về biển;' theo mạch nối tiếp sau 3.1. |

### SN 53.13–22 — Phẩm Không Phóng Dật (Appamādavagga) (*Appamādavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn53.13-22:0.1` | *Saṁyutta Nikāya 53.13* |  | Tương Ưng Bộ 53.13–22 | Bản Pāli ghi số rút gọn '53.13' (tương tự '53.23', '53.35'); giữ tiêu đề chuẩn trọn phẩm theo phase4_21_headers.json ('53.13–22', '53.23–34', '53.35–44'). |
| `sn53.13-22:2.3` | *Rājā candimasūriyā,* |  | Vua, Mặt Trăng và Mặt Trời, | Giữ đúng thứ tự Pāli 'Vua, Mặt Trăng và Mặt Trời,' (candima = Mặt Trăng, sūriyā = Mặt Trời; EN Sujato đảo thành 'sun and moon'). |

### SN 53.23–34 — Phẩm Việc Cần Sức Lực (Balakaraṇīyavagga) (*Balakaraṇīyavagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn53.23-34:0.2` | *3. Balakaraṇīyavagga* |  | 3. Phẩm Việc Cần Sức Lực | Khóa cứng theo phase4_21_headers.json: '3. Phẩm Việc Cần Sức Lực' (thay cho 'III: Phẩm Làm Việc Cần' của bản HT. Minh Châu). |
| `sn53.23-34:2.1` | *Balaṁ bījañca nāgo ca,* |  | Sức Lực, Hạt Giống và Loài Rồng, | Đồng bộ uddāna với sn49–sn51 thay cho TM cũ: 'Loài Rồng' (nāgo), 'Râu Lúa' (sūkiyā), 'hai bài Mây' (dve meghā). |

### SN 53.35–44 — Phẩm Tầm Cầu (Esanāvagga) (*Esanāvagga*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn53.35-44:2.2` | *Bhavo ca dukkhatā tisso;* |  | Hữu và ba Khổ Tính; | Đồng bộ uddāna với sn49–sn51 thay cho TM cũ: 'Khổ Tính' (dukkhatā), 'Não Hại' (nīgho). |
| `sn53.35-44:2.4` | *Vedanā taṇhā tasinā cāti.* |  | Thọ, Khát Ái và Cơn Khát. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 53.45–54 — Các Kinh Bộc Lưu (Oghādisutta) (*Oghādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn53.45-54:1.3` | *Rūparāgo, arūparāgo, māno, uddhaccaṁ, avijjā—* |  | Sắc tham, vô sắc tham, mạn, trạo cử, vô minh— | Bảo toàn dấu gạch ngang dài '—' đúng nguyên bản Bilara Pāli tại 1.3 (đồng bộ sn49–sn51). |
| `sn53.45-54:1.8` | *Vitakkavicārānaṁ vūpasamā ajjhattaṁ sampasādanaṁ cetaso ekodibhāvaṁ avitakkaṁ avicāraṁ samād...* |  | Do tầm và tứ lắng dịu, Thiền thứ hai, một trạng thái nội tĩnh, nhất tâm, không tầm, không tứ, với hỷ lạc do định sinh … | Đồng bộ từ vựng với sn53.1-12:1.6 ('một trạng thái nội tĩnh, nhất tâm, ...'), bỏ chú thích thừa '(lược)' trong TM cũ; tại 1.9–1.10 thống nhất 'Thiền thứ ba …' và 'chứng đạt và an trú Thiền thứ tư.'. |
| `sn53.45-54:1.11` | *Imesaṁ kho, bhikkhave, pañcannaṁ uddhambhāgiyānaṁ saṁyojanānaṁ abhiññāya pariññāya parikkhay...* |  | Này các Tỷ-kheo, để thắng tri, để liễu tri, để đoạn tận, để từ bỏ năm thượng phần kiết sử này, bốn Thiền này cần phải tu t... | Đồng bộ 'để thắng tri, để liễu tri, để đoạn tận, để từ bỏ' với sn49–sn51 và giữ đủ chữ 'vitthāretabbaṁ' ('(Cần được triển khai đầy đủ.)') sau dấu đóng ngoặc kép (EN Sujato lược mất). |
| `sn53.45-54:2.3` | *Kāmaguṇā nīvaraṇā,* |  | Dục Lạc và Triền Cái, | Đồng bộ uddāna với sn49–sn51: dùng 'Dục Lạc' (kāmaguṇā) và viết hoa tiêu đề mục 'Các Uẩn, Hạ và Thượng Phần Kiết Sử.'. |
| `sn53.45-54:2.5` | *Jhānasaṁyuttaṁ navamaṁ.* |  | Tương Ưng Thiền là tương ưng thứ chín. | Bổ sung dòng kết trọn Tương Ưng thứ chín bị lược trong bản HT. Minh Châu: 'Tương Ưng Thiền là tương ưng thứ chín.'. |

### SN 54.1 — Kinh Một Pháp (Ekadhammasutta) (*Ekadhammasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn54.1:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên tại Xá-vệ. | Thống nhất Sāvatthī -> Xá-vệ theo Hiến pháp v1.1.0-LOCKED (bản HT. Thích Minh Châu giữ nguyên 'Sāvatthi' thiếu dấu trường âm ī). |
| `sn54.1:1.2` | *Tatra kho …pe… etadavoca:* |  | Tại đó, … Thế Tôn thuyết giảng như sau: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn54.1:1.5` | *Ānāpānassati.* |  | Nhập tức xuất tức niệm. | Thống nhất 'ānāpānassati' là 'nhập tức xuất tức niệm' xuyên suốt cả 7 bài (khớp TM chuẩn tại sn54.1:1.6, sn54.2:1.2–5:1.6 và mn118_b01_final.json). |
| `sn54.1:1.7` | *Idha, bhikkhave, bhikkhu araññagato vā rukkhamūlagato vā suññāgāragato vā nisīdati pallaṅkaṁ...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo đi đến khu rừng, đi đến gốc cây, hay đi đến ngôi nhà trống, ngồi kiết già, giữ thân nga... | Kế thừa nguyên văn cụm TM 'thiết lập chánh niệm trước mặt' (và 'chánh niệm thở vào, chánh niệm thở ra' ở 1.8, 3:1.3–4, 4:1.3–4, 5:1.3–4, 6:3.2–3, 7:5.1–2). Ghi chú cho R1: nguyên bản Pāli dùng 'satiṁ' / 'satova' (không có tiền tố 'sammā-'); mn118_b01_final.json đã siết thành 'niệm'. |
| `sn54.1:1.8` | *So satova assasati, satova passasati.* |  | Vị ấy chánh niệm thở vào, chánh niệm thở ra. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn54.1:2.3` | *‘sabbakāyappaṭisaṁvedī assasissāmī’ti sikkhati, ‘sabbakāyappaṭisaṁvedī passasissāmī’ti sikkh...* |  | vị ấy tập luyện: ‘Cảm nhận toàn thân, tôi sẽ thở vào’; vị ấy tập luyện: ‘Cảm nhận toàn thân, tôi sẽ thở ra’; | 'sabbakāyappaṭisaṁvedī', 'pītippaṭisaṁvedī' (3.1), 'sukhappaṭisaṁvedī' (3.2), 'cittasaṅkhārappaṭisaṁvedī' (3.3), 'cittappaṭisaṁvedī' (4.1) dịch thống nhất bằng 'Cảm nhận ...' (khớp mn118_b01_final.json), tránh dùng 'cảm giác' hay chèn thêm chữ 'thọ' (hỷ thọ, lạc thọ) như bản tham chiếu cũ để không lẫn với vedanā. |
| `sn54.1:4.4` | *‘vimocayaṁ cittaṁ assasissāmī’ti sikkhati, ‘vimocayaṁ cittaṁ passasissāmī’ti sikkhati;* |  | vị ấy tập luyện: ‘Giải thoát tâm, tôi sẽ thở vào’; vị ấy tập luyện: ‘Giải thoát tâm, tôi sẽ thở ra’; | Chuẩn hóa nhỏ chuỗi TM bị lược chủ ngữ và sai dấu phẩy ('tập luyện: ..., tập luyện: ...;') thành 'vị ấy tập luyện: ‘Giải thoát tâm, tôi sẽ thở vào’; vị ấy tập luyện: ‘Giải thoát tâm, tôi sẽ thở ra’;' để đồng nhất 100% với các bước 4.2, 4.3, 5.2–5.4 và mn118_b01_final.json. |
| `sn54.1:4.5` | *‘aniccānupassī assasissāmī’ti sikkhati.* |  | vị ấy tập luyện: ‘Quán vô thường, tôi sẽ thở vào’. | Tách đúng 1–1 hai nửa bước 13 ('Quán vô thường') giữa sn54.1:4.5 (thở vào, dấu chấm) và sn54.1:5.1 (thở ra, dấu chấm phẩy) đúng theo Bilara Pāli (bản EN Sujato để trống 5.1). |
| `sn54.1:5.3` | *‘nirodhānupassī assasissāmī’ti sikkhati, ‘nirodhānupassī passasissāmī’ti sikkhati;* |  | vị ấy tập luyện: ‘Quán diệt, tôi sẽ thở vào’; vị ấy tập luyện: ‘Quán diệt, tôi sẽ thở ra’; | Theo TM và mn118_b01_final.json: 'nirodhānupassī' -> 'Quán diệt' (bản cũ ghi 'Quán đoạn diệt' dễ lẫn với uccheda), 'paṭinissaggānupassī' (5.4 và các kinh lặp) -> 'Quán xả bỏ' (bản cũ ghi 'Quán từ bỏ'). |

### SN 54.2 — Kinh Giác Chi (Bojjhaṅgasutta) (*Bojjhaṅgasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn54.2:1.3` | *Idha, bhikkhave, bhikkhu ānāpānassatisahagataṁ satisambojjhaṅgaṁ bhāveti vivekanissitaṁ virā...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo tu tập niệm giác chi câu hữu với nhập tức xuất tức niệm, y cứ viễn ly, y cứ ly tham, y ... | 'vivekanissitaṁ virāganissitaṁ nirodhanissitaṁ vossaggapariṇāmiṁ' (1.3 và 1.5) dịch thống nhất 'y cứ viễn ly, y cứ ly tham, y cứ diệt, hướng đến buông xả' khớp mn118_b01_final.json (42.1–42.7). |
| `sn54.2:1.4` | *ānāpānassatisahagataṁ dhammavicayasambojjhaṅgaṁ bhāveti …pe…* |  | tu tập trạch pháp giác chi câu hữu với nhập tức xuất tức niệm … | Dịch đúng 1–1 theo Pāli ('dhammavicayasambojjhaṅgaṁ bhāveti …pe…'), khắc phục lỗi bản số hóa HT. Thích Minh Châu lặp thừa cụm 'tu tập niệm giác chi' giữa khinh an giác chi và định giác chi. |

### SN 54.3 — Kinh Thanh Tịnh (Suddhikasutta) (*Suddhikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn54.3:0.3` | *Suddhikasutta* |  | Kinh Thanh Tịnh (Suddhikasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 54.4 — Kinh Quả Thứ Nhất (Paṭhamaphalasutta) (*Paṭhamaphalasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn54.4:1.8` | *diṭṭheva dhamme aññā, sati vā upādisese anāgāmitā”ti.* |  | chánh trí ngay trong hiện tại, hoặc nếu còn dư y thì chứng quả Bất lai.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 54.5 — Kinh Quả Thứ Hai (Dutiyaphalasutta) (*Dutiyaphalasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn54.5:2.3` | *Diṭṭheva dhamme paṭikacca aññaṁ ārādheti;* |  | Ngay trong hiện tại, sớm thành tựu chánh trí; | 'paṭikacca' dịch 'sớm' (early on/beforehand); dịch đủ các mệnh đề điều kiện 2.4 và 2.6 (bản EN Sujato để trống do gộp câu). Chuẩn hóa gạch nối 'Bát-niết-bàn' ở 2.7–2.10; ghi chú học thuật: 'upahaccaparinibbāyī' (2.8) giữ thuật ngữ kinh điển 'Tổn hại Bát-niết-bàn' (cách giải thích sớ giải hiện đại còn hiểu là nhập Niết-bàn sau khi quá nửa thọ mạng / ngay khi mới sinh). |
| `sn54.5:2.8` | *upahaccaparinibbāyī hoti …* |  | bậc Bát-niết-bàn sau nửa thọ mạng … | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn54.5:2.11` | *uddhaṁsoto hoti akaniṭṭhagāmī—* |  | bậc Thượng lưu đi đến cõi Sắc cứu cánh — | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 54.6 — Kinh Ariṭṭha (Ariṭṭhasutta) (*Ariṭṭhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn54.6:1.2` | *Tatra kho bhagavā …pe… etadavoca:* |  | Tại đó, Thế Tôn … thuyết giảng như sau: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn54.6:1.3` | *“bhāvetha no tumhe bhikkhave, ānāpānassatin”ti?* |  | “Này các Tỷ-kheo, các ông có tu tập nhập tức xuất tức niệm không?” | Pāli 'bhāvetha no tumhe bhikkhave, ānāpānassatin'ti?' là câu nghi vấn ('các ông có tu tập ... không?'), hiệu đính lỗi bản tham chiếu HT. Thích Minh Châu dịch thành câu mệnh lệnh ('các Ông hãy tu tập'). |
| `sn54.6:1.7` | *“Atītesu me, bhante, kāmesu kāmacchando pahīno, anāgatesu me kāmesu kāmacchando vigato, ajjh...* |  | “Bạch Thế Tôn, đối với các dục trong quá khứ, dục tham nơi con đã được đoạn trừ; đối với các dục trong tương lai, dục tham... | Bỏ các chú thích Pāli gõ sai dấu (kàma, kàmacchanda, pàtighasanna) trong bản tham chiếu cũ; 'vigato' dịch chuẩn bị động trạng thái 'đã không còn'; 'ajjhattabahiddhā ... dhammesu' dịch sát 'các pháp bên trong và bên ngoài'. |
| `sn54.6:1.8` | *So satova assasissāmi, satova passasissāmi.* |  | Như vậy, con sẽ chánh niệm thở vào, sẽ chánh niệm thở ra. | Pāli dùng thì tương lai 'assasissāmi / passasissāmi' ('sẽ thở vào / sẽ thở ra'), hiệu đính bản tham chiếu cũ dịch thì hiện tại. |
| `sn54.6:2.1` | *“‘Atthesā, ariṭṭha, ānāpānassati, nesā natthī’ti vadāmi.* |  | “Ta nói rằng: ‘Này Ariṭṭha, nhập tức xuất tức niệm ấy là có, không phải là không có.’ | Hiệu đính lỗi dịch NGƯỢC NGHĨA nghiêm trọng trong bản số hóa HT. Thích Minh Châu ('nhưng Ta tuyên bố là không phải'). Pāli là '“‘Atthesā, ariṭṭha, ānāpānassati, nesā natthī’ti vadāmi.' = '“Ta nói rằng: ‘Này Ariṭṭha, đó đúng là nhập tức xuất tức niệm, không phải là không có.’' (atthi esā ... na esā natthi). |
| `sn54.6:2.3` | *taṁ suṇāhi, sādhukaṁ manasi karohi; bhāsissāmī”ti.* |  | hãy lắng nghe và khéo tác ý điều ấy; Ta sẽ thuyết giảng.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn54.6:3.6` | *Evaṁ kho, ariṭṭha, ānāpānassati vitthārena paripuṇṇā hotī”ti.* |  | Này Ariṭṭha, nhập tức xuất tức niệm được viên mãn chi tiết như vậy.” | Thống nhất 'vitthārena paripuṇṇā hoti' -> 'được viên mãn chi tiết' ở cả 2.2, 3.1 và 3.6 (bản cũ tại 3.6 đổi lệch sang 'được làm cho sung mãn'). |

### SN 54.7 — Kinh Đại Kappina (Mahākappinasutta) (*Mahākappinasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn54.7:1.2` | *Tena kho pana samayena āyasmā mahākappino bhagavato avidūre nisinno hoti pallaṅkaṁ ābhujitvā...* |  | Vào lúc bấy giờ, Tôn giả Đại Kappina đang ngồi kiết già không xa Thế Tôn, giữ thân ngay thẳng và thiết lập chánh niệm trướ... | Khôi phục 'bhagavato' ('không xa Thế Tôn') bị lược trong bản tham chiếu cũ; dùng nhất quán 'Tôn giả Đại Kappina' khớp tiêu đề khóa cứng 'Kinh Đại Kappina (Mahākappinasutta)'. |
| `sn54.7:2.1` | *“Passatha no tumhe, bhikkhave, etassa bhikkhuno kāyassa iñjitattaṁ vā phanditattaṁ vā”ti?* |  | “Này các Tỷ-kheo, các ông có thấy thân của vị Tỷ-kheo này có sự dao động hay rung động nào không?” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn54.7:3.1` | *“Yassa, bhikkhave, samādhissa bhāvitattā bahulīkatattā neva kāyassa iñjitattaṁ vā hoti phand...* |  | “Này các Tỷ-kheo, do một loại định được tu tập, được làm cho sung mãn mà thân không có sự dao động hay rung động, tâm cũng... | Khôi phục đầy đủ cụm ba tính từ 'nikāmalābhī akicchalābhī akasiralābhī' ('đạt được ... theo ý muốn, đạt được không khó khăn, đạt được không nhọc nhằn'); bản tham chiếu cũ bỏ sót 'nikāmalābhī' và lệch cấu trúc mệnh đề 'neva ... na ...' ở 3.1, 4.1, 5.4. Thống nhất 'iñjitattaṁ vā phanditattaṁ vā' -> 'sự dao động hay rung động' xuyên suốt 2.1–5.4. |

### SN 54.8 — Kinh Ví Dụ Ngọn Đèn (Padīpopamasutta) (*Padīpopamasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn54.8:1.1` | *“Ānāpānassatisamādhi, bhikkhave, bhāvito bahulīkato mahapphalo hoti mahānisaṁso.* |  | “Này các Tỷ-kheo, định nhập tức xuất tức niệm được tu tập, được làm cho sung mãn thì đem lại quả lớn, lợi ích lớn. | Thống nhất 'ānāpānassatisamādhi' là 'định nhập tức xuất tức niệm' xuyên suốt cả 3 bài (khớp sn54_b01_final.json tại sn54.7:4.1–5.4 và TM). |
| `sn54.8:2.1` | *Idha, bhikkhave, bhikkhu araññagato vā rukkhamūlagato vā suññāgāragato vā nisīdati pallaṅkaṁ...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo đi đến khu rừng, đi đến gốc cây, hay đi đến ngôi nhà trống, ngồi kiết già, giữ thân nga... | Kế thừa nguyên văn TM 'thiết lập chánh niệm trước mặt' và 'chánh niệm thở vào, chánh niệm thở ra' tại sn54.8:2.1–2.2, sn54.9:8.1–8.2, sn54.10:4.6 (đồng bộ sn54_b01_final.json). Ghi chú cho R1: nguyên bản Pāli dùng 'satiṁ'/'satova' (không có tiền tố 'sammā-'); ở các đoạn không thuộc TM (sn54.8:10.2, 13.2; sn54.10:5.5, 5.8, 6.5, 6.8, 7.5, 7.8, 8.5, 8.7) đã dịch chuẩn 'có niệm' khớp mn118_b01_final.json. |
| `sn54.8:4.3` | *ayameva ānāpānassatisamādhi sādhukaṁ manasi kātabbo.* |  | thì chính định nhập tức xuất tức niệm này cần được khéo tác ý. | Khôi phục từ nhấn mạnh 'ayameva' ('chính định nhập tức xuất tức niệm này') và dịch chuẩn 'sādhukaṁ manasi kātabbo' -> 'cần được khéo tác ý' theo Hiến pháp v1.1.0-LOCKED (xuyên suốt 4.3–19.3). |
| `sn54.8:5.2` | *‘ye me gehasitā sarasaṅkappā te pahīyeyyun’ti,* |  | ‘Mong sao những ký ức và tư duy liên hệ đến đời sống tại gia nơi tôi được đoạn trừ’, | Khôi phục định ngữ 'gehasitā' ('liên hệ đến đời sống tại gia') bị bản tham chiếu HT. Thích Minh Châu bỏ sót; 'sarasaṅkappā' dịch chuẩn 'những ký ức và tư duy' để không nhầm với 'anussati' (tùy niệm) hay 'manasikāra' (tác ý). |
| `sn54.8:6.2` | *‘appaṭikūle paṭikūlasaññī vihareyyan’ti,* |  | ‘Tôi sẽ trú với tưởng khả ố đối với điều không khả ố’, | Dịch 'paṭikūla / appaṭikūla' là 'đáng chán ghét / không đáng chán ghét' (thay vì 'nhàm chán' như bản cũ) nhằm phân biệt rạch ròi với 'nibbidā' (nhàm chán) và 'jigucchamānā' (ghê tởm tại sn54.9:3.3). Bảo toàn đúng thứ tự Pāli: 'đáng chán ghét và không đáng chán ghét' ở 8.2–9.2, đảo sang 'không đáng chán ghét và đáng chán ghét' ở 10.2 (bản cũ đảo nhầm ở 8.2). |
| `sn54.8:11.2` | *‘vivicceva kāmehi vivicca akusalehi dhammehi savitakkaṁ savicāraṁ vivekajaṁ pītisukhaṁ paṭha...* |  | ‘Ly dục, ly các pháp bất thiện, tôi sẽ chứng đạt và an trú Thiền thứ nhất, có tầm, có tứ, có hỷ và lạc do ly dục sinh’, | Chuẩn hóa chính tả 'sinh' ('do ly dục sinh', 'do định sinh' ở 12.2) thay cho dạng cũ của 'sinh' trong bản cũ; khôi phục đầy đủ cấu trúc 'pītisukhaṁ', 'ajjhattaṁ sampasādanaṁ cetaso ekodibhāvaṁ' và thứ tự 'đoạn trừ lạc, đoạn trừ khổ' (14.2). |
| `sn54.8:20.1` | *Evaṁ bhāvite kho, bhikkhave, ānāpānassatisamādhimhi evaṁ bahulīkate, sukhañce vedanaṁ vedaya...* |  | Này các Tỷ-kheo, khi định nhập tức xuất tức niệm được tu tập như vậy, được làm cho sung mãn như vậy, nếu vị ấy cảm thọ lạc... | Dịch sát bị động tính từ sửa về 'sā' (vedanā) trong '‘aniccā’ti ... ‘anajjhositā’ti ... ‘anabhinanditā’ti' (20.1–20.3): 'thọ ấy là vô thường', 'thọ ấy không bị chấp đắm', 'thọ ấy không được hân hoan'. |
| `sn54.8:21.4` | *So kāyapariyantikaṁ vedanaṁ vedayamāno ‘kāyapariyantikaṁ vedanaṁ vedayāmī’ti pajānāti, jīvit...* |  | Khi đang cảm thọ một cảm thọ đi đến giới hạn của thân, vị ấy tuệ tri: ‘Tôi đang cảm thọ một cảm thọ đi đến giới hạn của th... | Kế thừa TM tại 21.4 và đồng bộ sang 22.3: 'kāyapariyantikaṁ / jīvitapariyantikaṁ' -> 'đi đến giới hạn của thân / của mạng sống' (hiệu đính cách diễn dịch 'tận cùng sức chịu đựng' của bản cũ). Ở 21.5 và 22.4 dịch chuẩn 'kāyassa bhedā uddhaṁ jīvitapariyādānā idheva sabbavedayitāni anabhinanditāni sītībhavissanti' -> 'Sau khi thân tan rã, vượt quá lúc mạng sống chấm dứt, ngay tại đây tất cả mọi điều được cảm thọ, vì không được hân hoan, sẽ trở nên mát lạnh.' |

### SN 54.9 — Kinh Tỳ-xá-ly (Vesālīsutta) (*Vesālīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn54.9:3.3` | *Te iminā kāyena aṭṭīyamānā harāyamānā jigucchamānā satthahārakaṁ pariyesanti.* |  | Họ khổ sở, hổ thẹn và ghê tởm đối với thân này, liền tìm kiếm người mang dao đến. | Dịch trung thực 'aṭṭīyamānā harāyamānā jigucchamānā' -> 'khổ sở, hổ thẹn và ghê tởm' (bản cũ lầm 'harāyati' thành 'tàm quý'), 'satthahārakaṁ pariyesanti' -> 'tìm kiếm người mang dao đến' (sát danh từ tác nhân 'sattha-hāraka', không thêm tình tiết Migalaṇḍika hay sát hại lẫn nhau vốn không có trong SN 54.9 Mahāsaṅgīti). Tại 3.4 và 4.5 dịch đủ 1–1 cả 'mười', 'hai mươi', 'ba mươi' ('tiṁsampi'). |
| `sn54.9:4.2` | *“kiṁ nu kho, ānanda, tanubhūto viya bhikkhusaṅgho”ti?* |  | “Này Ānanda, vì sao chúng Tỷ-kheo dường như thưa vắng đi vậy?” | Khôi phục từ 'viya' ('dường như thưa vắng đi') bị lược trong bản tham chiếu cũ; giữ đầy đủ cả hai đoạn lặp 4.4 và 4.5 (bản EN Sujato để trống). |
| `sn54.9:6.3` | *“ayampi kho, bhikkhave, ānāpānassatisamādhi bhāvito bahulīkato santo ceva paṇīto ca asecanak...* |  | “Này các Tỷ-kheo, định nhập tức xuất tức niệm này, khi được tu tập, được làm cho sung mãn, cũng là pháp trú tịch tịnh, thù... | Giữ thuật ngữ 'thuần nhất' cho 'asecanaka' (không cần pha thêm, tự đủ đầy), chuẩn hóa 'sinh khởi' (cấm dạng cũ của 'sinh') cho 'uppannuppanne' ('mỗi khi sinh khởi') tại 6.3, 7.2, 7.3, 8.4. |

### SN 54.10 — Kinh Kimila (Kimilasutta) (*Kimilasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn54.10:1.2` | *ekaṁ samayaṁ bhagavā kimilāyaṁ viharati veḷuvane.* |  | Một thời, Thế Tôn trú tại Kimilā, ở Rừng Tre (Veḷuvana). | Thống nhất chính tả Pāli 'Kimilā' (địa danh 'kimilāyaṁ') và 'Kimila' (nhân danh Tôn giả 'kimilaṁ'/'kimilo'/'kimilena'), loại bỏ hoàn toàn dị bản 'Kimbila' trong bản tham chiếu cũ. Ghi rõ 'Rừng Tre (Veḷuvana)' để phân biệt với Trúc Lâm tại thành Vương Xá. |
| `sn54.10:3.1` | *Evaṁ vutte, āyasmā ānando bhagavantaṁ etadavoca:* |  | Khi lời ấy được nói ra, Tôn giả Ānanda bạch Thế Tôn: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn54.10:4.2` | *“Evaṁ, bhante”ti kho āyasmā ānando bhagavato paccassosi.* |  | “Thưa vâng, bạch Thế Tôn”, Tôn giả Ānanda vâng đáp Thế Tôn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn54.10:6.4` | *‘passambhayaṁ cittasaṅkhāraṁ passasissāmī’ti sikkhati—* |  | vị ấy tập luyện: ‘An tịnh tâm hành, tôi sẽ thở ra’ — | Lưu ý văn bản gốc cho R1: dòng 'sn54.10:6.4' trong Mahāsaṅgīti Bilara chỉ có vế thở ra ('‘passambhayaṁ cittasaṅkhāraṁ passasissāmī’ti sikkhati—'), lược vế thở vào ('assasissāmī'). Dịch trung thực 1–1 không tự ý thêm từ. |
| `sn54.10:7.7` | *Nāhaṁ, ānanda, muṭṭhassatissa asampajānassa ānāpānassatisamādhibhāvanaṁ vadāmi.* |  | Này Ānanda, Ta không nói rằng có sự tu tập định nhập tức xuất tức niệm nơi người thất niệm, không tỉnh giác. | Khôi phục chữ 'samādhi' ('sự tu tập định nhập tức xuất tức niệm') trong 'ānāpānassatisamādhibhāvanaṁ' bị bản tham chiếu cũ dịch lệch thành 'tu tập chánh niệm hơi thở vô, hơi thở ra'. |
| `sn54.10:8.3` | *nirodhānupassī …* |  | ‘Quán diệt’ … | Đồng bộ 16 bước hơi thở với sn54_b01_final.json và mn118_b01_final.json: 'Cảm nhận hỷ/lạc/tâm hành/tâm' (bỏ chữ 'thọ' thừa ở hỷ/lạc trong bản cũ), 'Quán diệt' (thay cho 'Quán đoạn diệt'), 'Quán xả bỏ' (thay cho 'Quán từ bỏ'). |
| `sn54.10:9.2` | *Puratthimāya cepi disāyaṁ āgaccheyya sakaṭaṁ vā ratho vā, upahanateva taṁ paṁsupuñjaṁ;* |  | Nếu từ phương đông có một cỗ xe hàng hay xe ngựa đi đến, nó liền phá tan đống đất ấy; | Hiệu đính 'mahāpaṁsupuñjo' -> 'một đống đất lớn' (bản cũ dịch 'đống rác bụi') và 'upahanati' -> 'phá tan' (bản cũ dịch quá nhẹ thành 'làm cho giảm bớt đi') xuyên suốt 9.2–9.9. |
| `sn54.10:10.0` | *Tassuddānaṁ* |  | Kệ tóm tắt phẩm này: | Dịch đầy đủ phần kết '9.10–9.11' và kệ tóm tắt phẩm '10.0–10.4' (Tassuddānaṁ) không có trong bản tham chiếu cũ và EN Sujato. Ghi chú phạm vi: SN 54.10 trong Mahāsaṅgīti Bilara triển khai 4 niệm xứ theo 4 bộ tứ hơi thở, không có đoạn 7 giác chi. |

### SN 54.11 — Kinh Icchānaṅgala (Icchānaṅgalasutta) (*Icchānaṅgalasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn54.11:1.1` | *Ekaṁ samayaṁ bhagavā icchānaṅgale viharati icchānaṅgalavanasaṇḍe.* |  | Một thời, Thế Tôn trú ở Icchānaṅgala, tại khu rừng Icchānaṅgala. | Giữ nguyên chính tả Pāli chuẩn 'Icchānaṅgala' theo Hiến pháp v1.1.0-LOCKED (khớp snp_b17_final.json và tiêu đề khóa cứng); hiệu đính bản HT. Thích Minh Châu viết sai dấu 'Icchànangala'. |
| `sn54.11:2.4` | *‘ānāpānassatisamādhinā kho, āvuso, bhagavā vassāvāsaṁ bahulaṁ vihāsī’ti.* |  | ‘Này chư Hiền, trong mùa mưa Thế Tôn phần lớn đã an trú với định nhập tức xuất tức niệm.’ | Pāli dùng 'vassāvāsaṁ' (số ít: 'trong mùa mưa'), hiệu đính bản HT. Thích Minh Châu dịch số nhiều 'trong các mùa mưa'; giữ đúng 'bhagavā' = 'Thế Tôn' (bản EN Sujato đổi lệch sang 'ascetic Gotama'). Thống nhất 'ānāpānassatisamādhinā' = 'định nhập tức xuất tức niệm' khớp sn54_b01. |
| `sn54.11:2.5` | *Idhāhaṁ, bhikkhave, sato assasāmi, sato passasāmi.* |  | Ở đây, này các Tỷ-kheo, Ta chánh niệm thở vào, chánh niệm thở ra. | Kế thừa cách dịch 'chánh niệm thở vào, chánh niệm thở ra' khớp TM sn54.13:4.3 và sn54_b01 (tương tự 'chánh niệm tỉnh giác' cho 'satisampajaññāya' ở 3.6, 'thiết lập chánh niệm trước mặt' ở sn54.13:4.2 và 'sống chánh niệm như vậy' ở TM sn54.13:11.1). Ghi chú cho R1: nguyên bản Pāli dùng 'sato' / 'satiṁ' không có tiền tố 'sammā-'. |
| `sn54.11:2.8` | *‘sabbakāyappaṭisaṁvedī assasissāmī’ti pajānāmi …pe…* |  | Ta tuệ tri: ‘Cảm nhận toàn thân, Ta sẽ thở vào’ …pe… | Trong sn54.11:2.8–2.9 và sn54.12:7.7, nguyên bản Pāli dùng 'pajānāmi' ('Ta tuệ tri') với động từ thì tương lai 'assasissāmi / passasissāmi' ('Ta sẽ thở vào / Ta sẽ thở ra'), khác với 'sikkhati' ('vị ấy tập luyện') ở sn54.13:4.5. Đồng bộ 'paṭinissaggānupassī' = 'Quán xả bỏ' theo TM sn54.13:4.5, sn54_b01 và mn118_b01. |
| `sn54.11:3.1` | *Yañhi taṁ, bhikkhave, sammā vadamāno vadeyya:* |  | Thật vậy, này các Tỷ-kheo, nếu có điều gì khi nói một cách chân chánh, người ta có thể gọi là: | Đổi phương ngữ 'chơn chánh' (bản HT. Thích Minh Châu) sang chính tả toàn dân hiện đại 'chân chánh' ở sn54.11:3.1, 3.3, 4.1, 4.3 và sn54.12:8.1, 8.3, 11.1, 11.3. |
| `sn54.11:3.5` | *Ye te, bhikkhave, bhikkhū sekhā appattamānasā anuttaraṁ yogakkhemaṁ patthayamānā viharanti t...* |  | Này các Tỷ-kheo, đối với những vị Tỷ-kheo là bậc hữu học, chưa thành tựu tâm nguyện, đang sống mong cầu vô thượng an ổn kh... | 'appattamānasā anuttaraṁ yogakkhemaṁ patthayamānā' dịch 'chưa thành tựu tâm nguyện, đang sống mong cầu vô thượng an ổn khỏi các ách phược' khớp iti_b02_final.json; cụm mô tả bậc A-la-hán ở sn54.11:3.6, sn54.12:4.1, 5.1, 10.1 khớp mn118_b01_final.json:9.1. Phân biệt tinh tế 'diṭṭhadhammasukhavihārāya' (sn54.11:3.6: 'hiện pháp lạc trú') và 'diṭṭheva dhamme sukhavihārāya' (sn54.12:10.1: 'lạc trú ngay trong hiện tại'). |

### SN 54.12 — Kinh Nghi Ngờ (Kaṅkheyyasutta) (*Kaṅkheyyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn54.12:0.3` | *Kaṅkheyyasutta* |  | Kinh Nghi Ngờ (Kaṅkheyyasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn54.12:1.1` | *Ekaṁ samayaṁ āyasmā lomasakaṁbhiyo sakkesu viharati kapilavatthusmiṁ nigrodhārāme.* |  | Một thời, Tôn giả Lomasakaṁbhiya trú ở xứ Sakka, tại Ca-tỳ-la-vệ, trong khu vườn Nigrodha. | Giữ nguyên nhân danh theo nguyên bản Mahāsaṅgīti Bilara 'Lomasakaṁbhiya' (dị bản PTS/EN: 'Lomasakaṅgiya'; HT. Thích Minh Châu gõ sai nhất quán 'Lomasavangìsa' / 'Lomasavangiisa'); chuẩn hóa 'Kapilavatthusmiṁ' -> 'Ca-tỳ-la-vệ' theo Hiến pháp v1.1.0-LOCKED. |
| `sn54.12:4.1` | *Ye ca kho te, āvuso mahānāma, bhikkhū arahanto khīṇāsavā vusitavanto katakaraṇīyā ohitabhārā...* |  | Còn đối với những vị Tỷ-kheo là bậc A-la-hán, các lậu hoặc đã đoạn tận, đã sống trọn Phạm hạnh, việc cần làm đã làm xong, ... | Đổi phương ngữ dạng cũ của 'sinh' -> 'sinh' theo Hiến pháp v1.1.0-LOCKED. Tách rõ 5 từ nguyên Pāli: 'pahīnā' (đã được đoạn trừ), 'ucchinnamūlā' (chặt đứt tận gốc rễ), 'tālāvatthukatā' (làm cho như thân cây ta-la; cây tāla là cây thốt nốt), 'anabhāvaṅkatā' (làm cho không còn hiện hữu nữa — hiệu đính bản cũ lẫn thành 'không thể tái sinh'), 'āyatiṁ anuppādadhammā' (không thể sinh khởi trong tương lai). |
| `sn54.12:7.4` | *“ānāpānassatisamādhinā kho, āvuso, bhagavā vassāvāsaṁ bahulaṁ vihāsī”’ti.* |  | “Này chư Hiền, trong mùa mưa Thế Tôn phần lớn đã an trú với định nhập tức xuất tức niệm.” | Nguyên bản Bilara Pāli đóng dấu ngoặc đơn '’' sớm ở sn54.12:7.4 dù lời Thế Tôn thuật lại vẫn tiếp diễn đến hết sn54.12:11.4. Bản dịch giữ ngoặc trung gian '‘...’' mở từ 7.2 đến hết 11.4 (khớp vị trí kết thúc câu trích trong EN Sujato), và đổi tầng ngoặc lồng bên trong sang '“...”' ở 7.3, 7.4, 7.6, 7.7, 8.2, 8.4, 11.2, 11.4 để cân bằng 0/0. |

### SN 54.13 — Kinh Ānanda Thứ Nhất (Paṭhamaānandasutta) (*Paṭhamaānandasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn54.13:5.6` | *Kāyaññatarāhaṁ, ānanda, etaṁ vadāmi, yadidaṁ—assāsapassāsaṁ.* |  | Này Ānanda, Ta nói rằng đây là một trong các thân, tức là — hơi thở vào và hơi thở ra. | Đồng bộ 'kāyaññatara' ('một trong các thân'), 'vedanāññatara' ('một trong các thọ') và 'sādhukaṁ manasikāraṁ' ('sự khéo tác ý' ở 6.7 — tuyệt đối không dùng 'tùy niệm' theo Hiến pháp v1.1.0-LOCKED) khớp mn118_b01_final.json:24.6, 25.6. Chỉ giữ dấu '—' ở 5.6 và 6.7 khớp nguyên bản Pāli 'yadidaṁ—'. |
| `sn54.13:8.6` | *So yaṁ taṁ hoti abhijjhādomanassānaṁ pahānaṁ taṁ paññāya disvā sādhukaṁ ajjhupekkhitā hoti.* |  | Sau khi dùng trí tuệ thấy sự đoạn trừ tham và ưu ấy, vị ấy khéo quán sát điều ấy với tâm xả. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn54.13:11.2` | *Yasmiṁ samaye, ānanda, bhikkhu tathā sato viharanto taṁ dhammaṁ paññāya pavicinati pavicarat...* |  | Này Ānanda, khi vị Tỷ-kheo sống chánh niệm như vậy, dùng trí tuệ phân tích, thẩm sát và quán sát thấu đáo pháp ấy, | Gương đúng nguyên văn TM sn54.13:11.1–16.1, 18.1 trong các mệnh đề lặp 11.2, 12.2, 13.2, 14.2, 15.2, 16.2, 18.2 (chú ý 'vīriyaṁ asallīnaṁ' = 'tinh tấn không chùn bước', 'pīti nirāmisā' = 'niềm hỷ không thuộc vật chất') và giữ đúng công thức '... được khởi lên nơi vị Tỷ-kheo, vào lúc ấy vị Tỷ-kheo tu tập ..., vào lúc ấy ... nơi vị Tỷ-kheo đi đến viên mãn trong sự tu tập' khớp mn118_b01_final.json. |
| `sn54.13:19.2` | *Idhānanda, bhikkhu satisambojjhaṅgaṁ bhāveti vivekanissitaṁ virāganissitaṁ nirodhanissitaṁ v...* |  | Ở đây, này Ānanda, vị Tỷ-kheo tu tập niệm giác chi, y cứ viễn ly, y cứ ly tham, y cứ diệt, hướng đến buông xả, | Đồng bộ 'y cứ viễn ly, y cứ ly tham, y cứ đoạn diệt, hướng đến buông xả' theo TM sn54.13:19.4 (ghi chú cho R1: sn54_b01 và mn118_b01 dùng 'y cứ diệt' cho 'nirodhanissitaṁ'; tại sn54.13:8.3 giữ 'quán diệt' khớp sn54.1:5.3 và mn118_b01:27.3). |
| `sn54.13:19.3` | *dhammavicayasambojjhaṅgaṁ bhāveti …pe…* |  | tu tập trạch pháp giác chi …pe… | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 54.14 — Kinh Ānanda Thứ Hai (Dutiyaānandasutta) (*Dutiyaānandasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn54.14:0.3` | *Dutiyaānandasutta* |  | Kinh Ānanda Thứ Hai (Dutiyaānandasutta) | Áp dụng đúng bộ tiêu đề khóa cứng 0.1/0.2/0.3 tại phase4_21_headers.json mục sn54_b04 cho cả 7 bài (sn54.14–sn54.20); cụ thể sn54.17:0.3 dùng 'Kinh Đoạn Trừ Kiết Sử' (TM ghi 'Đoạn Tận') và sn54.18:0.3 dùng 'Kinh Nhổ Sạch Tùy Miên' (TM ghi 'Nhổ Tận Gốc'). |
| `sn54.14:1.2` | *“atthi nu kho, ānanda, ekadhammo bhāvito bahulīkato cattāro dhamme paripūreti, cattāro dhamm...* |  | “Này Ānanda, có một pháp nào được tu tập, được làm cho sung mãn thì làm viên mãn bốn pháp; bốn pháp được tu tập, được làm ... | Bản MS kết thúc bằng dấu chấm ('.') dù có tiểu từ nghi vấn 'nu kho'; chuyển sang dấu hỏi ('?') cho đúng cú pháp câu hỏi (tương đồng sn54.15:1.2 và sn54.16:1.2). |
| `sn54.14:1.3` | *“Bhagavaṁmūlakā no, bhante, dhammā …pe…* |  | “Bạch Thế Tôn, đối với chúng con, các pháp lấy Thế Tôn làm cội nguồn …” | Nguyên bản MS bị thiếu dấu ngoặc kép đóng ('”') sau '...pe...' (khiến toàn bài sn54.14 lệch dq=3/2). Đã bổ sung dấu '”' đóng lời bạch của Tôn giả Ānanda khớp TM và sn54.16:1.3, đưa sn54.14 về diff=0/0. |
| `sn54.14:2.1` | *Katamo cānanda, ekadhammo bhāvito bahulīkato cattāro dhamme paripūreti, cattāro dhammā bhāvi...* |  | Và này Ānanda, đâu là một pháp được tu tập, được làm cho sung mãn thì làm viên mãn bốn pháp; bốn pháp được tu tập, được là... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn54.14:2.2` | *Ānāpānassatisamādhi, ānanda, ekadhammo bhāvito bahulīkato cattāro satipaṭṭhāne paripūreti, c...* |  | Này Ānanda, định nhập tức xuất tức niệm là một pháp được tu tập, được làm cho sung mãn thì làm viên mãn bốn Niệm xứ; bốn N... | Thống nhất 'ānāpānassatisamādhi' -> 'định nhập tức xuất tức niệm' xuyên suốt 7 bài (khớp sn54_b01/mn118 dùng 'nhập tức xuất tức niệm' cho 'ānāpānassati'); 'satipaṭṭhāna' -> 'Niệm xứ', 'bojjhaṅga' -> 'Giác chi', 'vijjāvimutti' -> 'minh và giải thoát' khớp TM sn54.16:9.1 và 18.1. |
| `sn54.14:2.4` | *Idhānanda, bhikkhu araññagato vā …pe…* |  | Ở đây, này Ānanda, vị Tỷ-kheo đi đến khu rừng … | Quy đổi thống nhất mọi ký hiệu rút gọn '…pe…' của MS thành '…' xuyên suốt lô (bao gồm sn54.14:1.3, 2.4; sn54.15:3.2; sn54.16:3.3, 4.1–4.2, 5.1, 6.1–6.2, 7.1–7.3, 16.1–16.2, 16.5, 18.3; sn54.17:1.1; sn54.20:1.6, 1.8–1.10), đồng bộ với sn54_b01_final.json và TM sn54.14:1.3, sn54.16:3.3. |

### SN 54.15 — Kinh Tỷ-kheo Thứ Nhất (Paṭhamabhikkhusutta) (*Paṭhamabhikkhusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn54.15:1.1` | *Atha kho sambahulā bhikkhū yena bhagavā tenupasaṅkamiṁsu; upasaṅkamitvā bhagavantaṁ abhivāde...* |  | Rồi nhiều vị Tỷ-kheo đi đến chỗ Thế Tôn; sau khi đến, các vị đảnh lễ Thế Tôn rồi ngồi xuống một bên. Ngồi một bên, các vị ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn54.15:2.1` | *“Katamo pana, bhante, ekadhammo bhāvito bahulīkato cattāro dhamme paripūreti, cattāro dhammā...* |  | “Vậy, bạch Thế Tôn, đâu là một pháp được tu tập, được làm cho sung mãn thì làm viên mãn bốn pháp; bốn pháp được tu tập, đư... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 54.16 — Kinh Tỷ-kheo Thứ Hai (Dutiyabhikkhusutta) (*Dutiyabhikkhusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn54.16:1.1` | *Atha kho sambahulā bhikkhū yena bhagavā tenupasaṅkamiṁsu; upasaṅkamitvā bhagavantaṁ abhivāde...* |  | Rồi nhiều vị Tỷ-kheo đi đến chỗ Thế Tôn; sau khi đến, các vị đảnh lễ Thế Tôn rồi ngồi xuống một bên. Thế Tôn nói với các v... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn54.16:1.3` | *“Bhagavaṁmūlakā no, bhante, dhammā …pe… bhagavato sutvā bhikkhū dhāressantī”ti.* |  | “Bạch Thế Tôn, đối với chúng con, các pháp lấy Thế Tôn làm cội nguồn … Sau khi nghe từ Thế Tôn, các Tỷ-kheo sẽ thọ trì.” | Khôi phục đúng vế 'bhagavato sutvā bhikkhū dhāressantī”ti.' ('Sau khi nghe từ Thế Tôn, các Tỷ-kheo sẽ thọ trì.'), đồng bộ công thức chuẩn với sn48.43:2.1. |
| `sn54.16:2.1` | *Katamo ca, bhikkhave, ekadhammo bhāvito bahulīkato cattāro dhamme paripūreti, cattāro dhammā...* |  | Và này các Tỷ-kheo, đâu là một pháp được tu tập, được làm cho sung mãn thì làm viên mãn bốn pháp; bốn pháp được tu tập, đư... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn54.16:3.2` | *Idha, bhikkhave, bhikkhu araññagato vā rukkhamūlagato vā suññāgāragato vā nisīdati pallaṅkaṁ...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo đi đến khu rừng, đi đến gốc cây, hay đi đến ngôi nhà trống, ngồi kiết già, giữ thân nga... | Kế thừa nguyên văn TM 'thiết lập chánh niệm trước mặt' và 3.3 'chánh niệm thở vào, chánh niệm thở ra …' (khớp sn54_b01_final.json). Ghi chú cho R1: Pāli gốc dùng 'satiṁ' / 'satova' (không có tiền tố 'sammā-'); các đoạn 4.4, 5.5, 6.5, 7.5 ('satimā') và 9.2–9.4 ('sati') dịch sát là 'có niệm' / 'niệm'. |
| `sn54.16:3.3` | *So satova assasati, satova passasati …pe…* |  | Vị ấy chánh niệm thở vào, chánh niệm thở ra … | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn54.16:4.1` | *Yasmiṁ samaye, bhikkhave, bhikkhu dīghaṁ vā assasanto ‘dīghaṁ assasāmī’ti pajānāti, dīghaṁ v...* |  | Này các Tỷ-kheo, trong khi vị Tỷ-kheo thở vào dài thì tuệ tri: ‘Tôi thở vào dài’, thở ra dài thì tuệ tri: ‘Tôi thở ra dài’... | Dịch bám sát đúng phạm vi rút gọn 1–1 trong Pāli Bilara (dừng sau 'rassaṁ assasāmī’ti pajānāti …pe…'); chuẩn hóa thống nhất 16 bước hơi thở bằng 'cảm nhận ...', 'An tịnh thân hành/tâm hành', 'Định tĩnh tâm', 'Giải thoát tâm', 'Quán diệt', 'Quán xả bỏ' khớp sn54_b01_final.json và mn118_b01_final.json. |
| `sn54.16:4.6` | *Kāyaññatarāhaṁ, bhikkhave, etaṁ vadāmi, yadidaṁ—assāsapassāsaṁ.* |  | Này các Tỷ-kheo, trong các thân, Ta nói rằng đây là một thân, tức là — hơi thở vào và hơi thở ra. | Phân biệt đúng số ít tại 4.6 ('assāsapassāsaṁ' -> 'hơi thở vào và hơi thở ra') và số nhiều tại 5.7 ('assāsapassāsānaṁ' -> 'các hơi thở vào và hơi thở ra'). |
| `sn54.16:5.7` | *Vedanāññatarāhaṁ, bhikkhave, etaṁ vadāmi, yadidaṁ—assāsapassāsānaṁ sādhukaṁ manasikāraṁ.* |  | Này các Tỷ-kheo, trong các thọ, Ta nói rằng đây là một thọ, tức là — sự khéo tác ý đến các hơi thở vào và hơi thở ra. | Khóa cứng thuật ngữ Hiến pháp v1.1.0-LOCKED: 'sādhukaṁ manasikāraṁ' dịch chuẩn là 'sự khéo tác ý' (tuyệt đối không dùng 'tùy niệm'). |
| `sn54.16:6.7` | *Nāhaṁ, bhikkhave, muṭṭhassatissa asampajānassa ānāpānassatisamādhibhāvanaṁ vadāmi.* |  | Này các Tỷ-kheo, Ta không nói rằng có sự tu tập định nhập tức xuất tức niệm nơi người thất niệm, không tỉnh giác. | SN 54.16:6.7 dùng 'ānāpānassatisamādhibhāvanaṁ' (khác MN 118:26.6 dùng 'ānāpānassatiṁ'), nên dịch sát nguyên văn là 'sự tu tập định nhập tức xuất tức niệm'. |
| `sn54.16:7.6` | *So yaṁ taṁ hoti abhijjhādomanassānaṁ pahānaṁ taṁ paññāya disvā sādhukaṁ ajjhupekkhitā hoti.* |  | Sau khi thấy bằng trí tuệ sự đoạn trừ tham và ưu ấy, vị ấy khéo quán sát với tâm xả. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn54.16:9.2` | *Yasmiṁ samaye, bhikkhave, bhikkhu kāye kāyānupassī viharati—upaṭṭhitāssa tasmiṁ samaye bhikk...* |  | Này các Tỷ-kheo, trong khi vị Tỷ-kheo sống tùy quán thân trên thân — thì vào lúc ấy niệm của vị Tỷ-kheo được thiết lập, kh... | Pāli SN 54.16:9.2 và 16.3 không lặp cụm 'ātāpī sampajāno satimā, vineyya loke abhijjhādomanassaṁ' (khác MN 118:30.1), nên dịch gọn 1–1 đúng theo Pāli. |
| `sn54.16:10.1` | *So tathāsato viharanto taṁ dhammaṁ paññāya pavicinati pavicarati parivīmaṁsamāpajjati.* |  | An trú với niệm như vậy, vị ấy dùng trí tuệ phân tích, thẩm sát và quán sát thấu đáo pháp ấy. | Đồng bộ bộ ba động từ 'pavicinati pavicarati parivīmaṁsamāpajjati' ở 10.1, 10.2, 11.1, 11.2 theo đúng TM 11.1: 'dùng trí tuệ phân tích, thẩm sát và quán sát thấu đáo pháp ấy'. |
| `sn54.16:14.1` | *Passaddhakāyassa sukhino cittaṁ samādhiyati.* |  | Nơi người có thân khinh an, sống an lạc, tâm được định tĩnh. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn54.16:16.3` | *dhammesu dhammānupassī viharati—upaṭṭhitāssa tasmiṁ samaye bhikkhuno sati hoti asammuṭṭhā.* |  | đối với các pháp, sống tùy quán pháp trên các pháp — thì vào lúc ấy niệm của vị Tỷ-kheo được thiết lập, không quên lãng. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn54.16:18.2` | *Idha, bhikkhave, bhikkhu satisambojjhaṅgaṁ bhāveti vivekanissitaṁ virāganissitaṁ nirodhaniss...* |  | Ở đây, này các Tỷ-kheo, vị Tỷ-kheo tu tập niệm giác chi, y cứ viễn ly, y cứ ly tham, y cứ đoạn diệt, hướng đến buông xả; | Kế thừa nguyên văn TM 18.2 và 18.4: 'y cứ viễn ly, y cứ ly tham, y cứ đoạn diệt, hướng đến buông xả' (lưu ý biên tập: sn54_b01_final.json và mn118_b01_final.json ghi gọn 'y cứ diệt'; ở 7.3 giữ 'quán diệt' khớp cả hai lô trước). |

### SN 54.17 — Kinh Đoạn Trừ Kiết Sử (Saṁyojanappahānasutta) (*Saṁyojanappahānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn54.17:1.1` | *“Ānāpānassatisamādhi, bhikkhave, bhāvito bahulīkato saṁyojanappahānāya saṁvattati …pe….* |  | “Này các Tỷ-kheo, định nhập tức xuất tức niệm được tu tập, được làm cho sung mãn thì đưa đến đoạn trừ các kiết sử …” | Nguyên bản MS tại sn54.17:1.1 có dq=1/0 vì chuỗi peyyāla mở ngoặc kép tại 54.17 và kéo dài liền sang 54.18, 54.19 đến hết 54.20:1.11 mới đóng. Đã đóng '”' độc lập cho từng bài 54.17, 54.18, 54.19 để cả 7/7 bài đều đạt diff=0/0. |

### SN 54.18 — Kinh Nhổ Sạch Tùy Miên (Anusayasamugghātasutta) (*Anusayasamugghātasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn54.18:1.1` | *“… Anusayasamugghātāya saṁvattati ….* |  | “… đưa đến nhổ sạch các tùy miên …” | Nguyên bản MS mở ngoặc kép '... Anusayasamugghātāya saṁvattati ...' mà không đóng (dq=1/0 do peyyāla nối tiếp đến sn54.20:1.11). Đã đóng '”' và giữ dấu lược đầu câu '…' đúng 1–1 theo Pāli Bilara (không tự ý bung câu như bản EN Sujato). |

### SN 54.19 — Kinh Liễu Tri Lộ Trình (Addhānapariññāsutta) (*Addhānapariññāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn54.19:1.1` | *“… Addhānapariññāya saṁvattati ….* |  | “… đưa đến liễu tri lộ trình …” | Nguyên bản MS mở ngoặc kép mà không đóng (dq=1/0 do peyyāla nối tiếp đến sn54.20:1.11). Đã đóng '”' và giữ dấu lược đầu câu '…' đúng 1–1 theo Pāli Bilara. Dịch 'addhānapariññāya' là 'liễu tri lộ trình' đồng bộ tiêu đề khóa cứng 'Kinh Liễu Tri Lộ Trình' (ghi chú ngữ nghĩa: 'addhāna' gồm cả nghĩa 'lộ trình/quãng đường' lẫn 'dòng thời gian'; bản HT. Thích Minh Châu cũ dịch 'con đường'). |

### SN 54.20 — Kinh Lậu Tận (Āsavakkhayasutta) (*Āsavakkhayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn54.20:1.7` | *paṭinissaggānupassī assasissāmīti sikkhati, paṭinissaggānupassī passasissāmīti sikkhati.* |  | vị ấy tập luyện: ‘Quán xả bỏ, tôi sẽ thở vào’; vị ấy tập luyện: ‘Quán xả bỏ, tôi sẽ thở ra’. | Nguyên bản MS ở sn54.20:1.7 bỏ sót ngoặc đơn quanh câu niệm tập luyện ('paṭinissaggānupassī assasissāmīti sikkhati...'). Đã đặt cặp ngoặc đơn cong ‘...’ đồng bộ với sn54.16:3.4, 7.4, sn54_b01 và mn118 (sq=2/2, diff=0/0). |
| `sn54.20:2.1` | *Icchānaṅgalaṁ kaṅkheyyaṁ,* |  | Icchānaṅgala, Nghi ngờ, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn54.20:2.3` | *Bhikkhū saṁyojanānusayā,* |  | các Tỷ-kheo, Kiết sử, Tùy miên, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn54.20:2.5` | *Ānāpānasaṁyuttaṁ dasamaṁ.* |  | Tương Ưng Nhập Tức Xuất Tức Niệm là tương ưng thứ mười. | Dịch 'Ānāpānasaṁyuttaṁ dasamaṁ.' là 'Tương Ưng Nhập Tức Xuất Tức Niệm là tương ưng thứ mười.' đồng bộ khuôn colophon Mahāvagga đã khóa tại sn45.180:6.6, sn46.175-184:3.3 và sn47.95-104:4.5. |

### SN 55.1 — Kinh Vua Chuyển Luân (Cakkavattirājasutta) (*Cakkavattirājasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.1:1.2` | *Tatra kho bhagavā …pe… etadavoca:* |  | Tại đó, Thế Tôn … nói như sau: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.1:1.3` | *“kiñcāpi, bhikkhave, rājā cakkavattī catunnaṁ dīpānaṁ issariyādhipaccaṁ rajjaṁ kāretvā kāyas...* |  | “Này các Tỷ-kheo, dù một vị vua Chuyển luân cai trị vương quốc với quyền lực tối thượng trên bốn châu lục, khi thân hoại, ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.1:2.2` | *Idha, bhikkhave, ariyasāvako buddhe aveccappasādena samannāgato hoti:* |  | Này các Tỷ-kheo, ở đây vị Thánh đệ tử thành tựu lòng tịnh tín bất động đối với Đức Phật: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.1:2.7` | *‘suppaṭipanno bhagavato sāvakasaṅgho, ujuppaṭipanno bhagavato sāvakasaṅgho, ñāyappaṭipanno b...* |  | ‘Chúng Tăng đệ tử của Thế Tôn khéo thực hành, chúng Tăng đệ tử của Thế Tôn thực hành chân trực, chúng Tăng đệ tử của Thế T... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.1:2.8` | *Ariyakantehi sīlehi samannāgato hoti akhaṇḍehi acchiddehi asabalehi akammāsehi bhujissehi vi...* |  | Vị ấy thành tựu các giới hạnh được các bậc Thánh ái kính, không bị sứt mẻ, không bị thủng rách, không bị đốm vằn, không bị... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.2 — Kinh Nhập Vào Phạm Hạnh (Brahmacariyogadhasutta) (*Brahmacariyogadhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.2:4.4` | *Brahmacariyogadhaṁ sukhan”ti.* |  | An lạc khi thể nhập Phạm hạnh.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.3 — Kinh Cư Sĩ Dīghāvu (Dīghāvuupāsakasutta) (*Dīghāvuupāsakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.3:2.1` | *Atha kho bhagavā nivāsetvā pattacīvaramādāya yena dīghāvussa upāsakassa nivesanaṁ tenupasaṅk...* |  | Rồi Thế Tôn đắp y, mang y bát, đi đến ngôi nhà của cư sĩ Dīghāvu; sau khi đến, Ngài ngồi xuống trên chỗ ngồi đã soạn sẵn. ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.3:4.5` | *“Mā tvaṁ, tāta dīghāvu, evaṁ manasākāsi.* |  | “Này con Dīghāvu, con chớ tác ý như vậy. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.3:5.6` | *“Paṇḍito, bhikkhave, dīghāvu upāsako, paccapādi dhammassānudhammaṁ, na ca maṁ dhammādhikaraṇ...* |  | “Này các Tỷ-kheo, cư sĩ Dīghāvu là người có trí, đã thực hành đúng pháp và tùy pháp, và đã không làm Ta phiền lòng vì các ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.3:5.7` | *Dīghāvu, bhikkhave, upāsako pañcannaṁ orambhāgiyānaṁ saṁyojanānaṁ parikkhayā opapātiko tatth...* |  | Này các Tỷ-kheo, cư sĩ Dīghāvu do đoạn tận năm hạ phần kiết sử nên là bậc hóa sinh, tại đó sẽ nhập Niết-bàn, không còn trở... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.4 — Kinh Xá-lợi-phất Thứ Nhất (Paṭhamasāriputtasutta) (*Paṭhamasāriputtasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.4:1.1` | *Ekaṁ samayaṁ āyasmā ca sāriputto āyasmā ca ānando sāvatthiyaṁ viharanti jetavane anāthapiṇḍi...* |  | Một thời, Tôn giả Xá-lợi-phất và Tôn giả Ānanda trú tại Xá-vệ, trong rừng Kỳ Viên, khu vườn của ông Anāthapiṇḍika. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.4:1.3` | *“katinaṁ nu kho, āvuso sāriputta, dhammānaṁ samannāgamanahetu evamayaṁ pajā bhagavatā byākat...* |  | “Này Hiền giả Xá-lợi-phất, do nhân duyên thành tựu bao nhiêu pháp mà những người này được Thế Tôn thọ ký là bậc Dự Lưu, kh... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.5 — Kinh Xá-lợi-phất Thứ Hai (Dutiyasāriputtasutta) (*Dutiyasāriputtasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.5:2.1` | *‘Soto, soto’ti hidaṁ, sāriputta, vuccati.* |  | Này Xá-lợi-phất, người ta nói ‘dòng nước, dòng nước’. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.6 — Kinh Các Người Thợ Mộc (Thapatisutta) (*Thapatisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.6:0.2` | *1. Veḷudvāravagga* |  | 1. Phẩm Làng Veḷudvāra | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.6:0.3` | *Thapatisutta* |  | Kinh Các Người Thợ Mộc (Thapatisutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.6:1.3` | *“niṭṭhitacīvaro bhagavā temāsaccayena cārikaṁ pakkamissatī”ti.* |  | “Khi làm y xong, sau ba tháng, Thế Tôn sẽ lên đường du hành.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.6:2.6` | *Yassadāni kālaṁ maññathā”ti.* |  | Nay các vị hãy làm điều gì mình nghĩ là hợp thời.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.6:3.1` | *Atha kho isidattapurāṇā thapatayo yena bhagavā tenupasaṅkamiṁsu; upasaṅkamitvā bhagavantaṁ a...* |  | Rồi hai người thợ mộc Isidatta và Purāṇa đi đến chỗ Thế Tôn; sau khi đến, đảnh lễ Thế Tôn rồi đi theo sát sau lưng Thế Tôn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.6:8.2` | *‘kāsīhi māgadhe cārikaṁ pakkamissatī’ti, hoti no tasmiṁ samaye anattamanatā hoti domanassaṁ:* |  | ‘sẽ từ xứ Kāsī lên đường du hành đến xứ Ma-kiệt-đà’, lúc ấy chúng con có sự không hoan hỷ, có nỗi ưu phiền: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.6:8.5` | *‘kāsīhi māgadhe cārikaṁ pakkanto’ti, hoti anappakā no tasmiṁ samaye anattamanatā hoti anappa...* |  | ‘đã từ xứ Kāsī lên đường du hành đến xứ Ma-kiệt-đà’, lúc ấy chúng con có sự không hoan hỷ không nhỏ, có nỗi ưu phiền không... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.6:13.5` | *‘sāvatthiyaṁ viharati jetavane anāthapiṇḍikassa ārāme’ti, hoti anappakā no tasmiṁ samaye att...* |  | ‘đang trú tại Xá-vệ, trong rừng Kỳ Viên, khu vườn của ông Anāthapiṇḍika’, lúc ấy chúng con có sự hoan hỷ không nhỏ, có niề... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.6:14.2` | *Alañca pana vo, thapatayo, appamādāyā”ti.* |  | Này các người thợ mộc, chừng đó cũng đủ để các ông không phóng dật rồi.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.6:15.1` | *“Idha mayaṁ, bhante, yadā rājā pasenadi kosalo uyyānabhūmiṁ niyyātukāmo hoti, ye te rañño pa...* |  | “Ở đây, bạch Thế Tôn, khi vua Pasenadi xứ Kiều-tát-la muốn ra ngự uyển, sau khi sửa soạn những con voi ngự của vua Pasenad... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.6:15.2` | *Tāsaṁ kho pana, bhante, bhaginīnaṁ evarūpo gandho hoti, seyyathāpi nāma gandhakaraṇḍakassa t...* |  | Bạch Thế Tôn, những chị em ấy có mùi hương như vậy, ví như mùi hương từ hộp hương liệu vừa mới mở ra, đúng như những công ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.6:15.4` | *Tasmiṁ kho pana, bhante, samaye nāgopi rakkhitabbo hoti, tāpi bhaginiyo rakkhitabbā honti, a...* |  | Bạch Thế Tôn, vào lúc ấy, con voi cũng phải được giữ gìn, các chị em ấy cũng phải được giữ gìn, mà chính bản thân cũng phả... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.6:15.5` | *Na kho pana mayaṁ, bhante, abhijānāma tāsu bhaginīsu pāpakaṁ cittaṁ uppādetā.* |  | Tuy vậy, bạch Thế Tôn, chúng con không hề nhớ mình từng làm khởi sinh tâm ác đối với các chị em ấy. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.6:15.6` | *Ayaṁ kho no, bhante, etamhā sambādhā añño sambādho sambādhataro ceva sambādhasaṅkhātataro cā...* |  | Bạch Thế Tôn, đây chính là sự chật hẹp khác đối với chúng con, chật hẹp hơn và được kể là chật hẹp hơn sự chật hẹp ấy.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.6:16.2` | *Alañca pana vo, thapatayo, appamādāya.* |  | Này các người thợ mộc, chừng đó cũng đủ để các ông không phóng dật rồi. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.6:16.3` | *Catūhi kho, thapatayo, dhammehi samannāgato ariyasāvako sotāpanno hoti avinipātadhammo niyat...* |  | Này các người thợ mộc, vị Thánh đệ tử thành tựu bốn pháp là bậc Dự Lưu, không còn rơi vào đọa xứ, tất định, hướng đến giác... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.6:17.2` | *Idha, thapatayo, ariyasāvako buddhe aveccappasādena samannāgato hoti—* |  | Này các người thợ mộc, ở đây vị Thánh đệ tử thành tựu lòng tịnh tín bất động đối với Đức Phật: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.6:17.3` | *itipi so bhagavā …pe… satthā devamanussānaṁ buddho bhagavāti.* |  | Thế Tôn ấy … Thiên Nhân Sư, Phật, Thế Tôn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.6:18.2` | *itipi so bhagavā …pe… satthā devamanussānaṁ buddho bhagavāti.* |  | Thế Tôn ấy … Thiên Nhân Sư, Phật, Thế Tôn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.6:18.8` | *dānasaṁvibhāge”ti?* |  | việc bố thí và chia sẻ?” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.6:18.9` | *“Lābhā no, bhante, suladdhaṁ no, bhante.* |  | “Thật lợi đắc thay cho chúng con, bạch Thế Tôn! Thật khéo đạt được thay cho chúng con, bạch Thế Tôn! | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.7 — Kinh Dân Làng Veḷudvāra (Veḷudvāreyyasutta) (*Veḷudvāreyyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.7:2.1` | *Atha kho te veḷudvāreyyakā brāhmaṇagahapatikā yena bhagavā tenupasaṅkamiṁsu; upasaṅkamitvā a...* |  | Rồi các Bà-la-môn và gia chủ dân làng Veḷudvāra ấy đi đến chỗ Thế Tôn; sau khi đến, một số đảnh lễ Thế Tôn rồi ngồi xuống ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.7:2.3` | *puttasambādhasayanaṁ ajjhāvaseyyāma, kāsikacandanaṁ paccanubhaveyyāma, mālāgandhavilepanaṁ d...* |  | mong được sống trong ngôi nhà đông đúc con cái, được thọ dụng gỗ chiên-đàn xứ Kāsi, được mang tràng hoa, dùng hương liệu v... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.7:2.4` | *Tesaṁ no bhavaṁ gotamo amhākaṁ evaṅkāmānaṁ evaṁchandānaṁ evaṁadhippāyānaṁ tathā dhammaṁ dese...* |  | Vì chúng tôi có những ước muốn như vậy, có những nguyện vọng như vậy, có những ý hướng như vậy, xin Tôn giả Gotama hãy thu... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.7:12.1` | *Evaṁ vutte, veḷudvāreyyakā brāhmaṇagahapatikā bhagavantaṁ etadavocuṁ:* |  | Khi nghe nói như vậy, các Bà-la-môn và gia chủ dân làng Veḷudvāra thưa với Thế Tôn: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.7:12.3` | *ete mayaṁ bhavantaṁ gotamaṁ saraṇaṁ gacchāma dhammañca bhikkhusaṅghañca.* |  | Nay chúng tôi xin quy y Tôn giả Gotama, quy y Chánh pháp và quy y chúng Tỷ-kheo. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.7:12.4` | *Upāsake no bhavaṁ gotamo dhāretu ajjatagge pāṇupete saraṇaṁ gate”ti.* |  | Mong Tôn giả Gotama nhận chúng tôi làm cư sĩ đã quy y, từ hôm nay trở đi cho đến trọn đời.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.8 — Kinh Nhà Gạch Thứ Nhất (Paṭhamagiñjakāvasathasutta) (*Paṭhamagiñjakāvasathasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.8:3.1` | *“Sāḷho, ānanda, bhikkhu kālaṅkato āsavānaṁ khayā anāsavaṁ cetovimuttiṁ paññāvimuttiṁ diṭṭhev...* |  | “Này Ānanda, vị Tỷ-kheo Sāḷha đã qua đời, do đoạn tận các lậu hoặc, ngay trong hiện tại đã tự mình dùng thắng trí chứng ng... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.8:3.2` | *Nandā, ānanda, bhikkhunī kālaṅkatā pañcannaṁ orambhāgiyānaṁ saṁyojanānaṁ parikkhayā opapātik...* |  | Này Ānanda, vị Tỷ-kheo-ni Nandā đã qua đời, do đoạn tận năm hạ phần kiết sử, là bậc hóa sinh, tại đó sẽ nhập Niết-bàn, khô... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.8:5.2` | *‘khīṇanirayomhi khīṇatiracchānayoni khīṇapettivisayo khīṇāpāyaduggativinipāto, sotāpannohama...* |  | ‘Đối với ta, địa ngục đã chấm dứt, loài bàng sinh đã chấm dứt, cõi ngạ quỷ đã chấm dứt, cõi dữ, ác thú, đọa xứ đã chấm dứt... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.9 — Kinh Nhà Gạch Thứ Hai (Dutiyagiñjakāvasathasutta) (*Dutiyagiñjakāvasathasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.9:2.1` | *“Asoko, ānanda, bhikkhu kālaṅkato āsavānaṁ khayā anāsavaṁ cetovimuttiṁ paññāvimuttiṁ diṭṭhev...* |  | “Này Ānanda, vị Tỷ-kheo Asoka đã qua đời, do đoạn tận các lậu hoặc, ngay trong hiện tại đã tự mình dùng thắng trí chứng ng... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.10 — Kinh Nhà Gạch Thứ Ba (Tatiyagiñjakāvasathasutta) (*Tatiyagiñjakāvasathasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.10:3.3` | *Chātirekāni kho, ānanda, pañcasatāni ñātike upāsakā kālaṅkatā tiṇṇaṁ saṁyojanānaṁ parikkhayā...* |  | Này Ānanda, năm trăm lẻ sáu vị cư sĩ ở Ñātika đã qua đời, do đoạn tận ba kiết sử, là những bậc Dự Lưu, không còn rơi vào đ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.10:5.2` | *‘khīṇanirayomhi khīṇatiracchānayoni khīṇapettivisayo khīṇāpāyaduggativinipāto, sotāpannohama...* |  | ‘Đối với ta, địa ngục đã chấm dứt, loài bàng sinh đã chấm dứt, cõi ngạ quỷ đã chấm dứt, cõi dữ, ác thú, đọa xứ đã chấm dứt... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.10:7.1` | *Rājā ogadhadīghāvu,* |  | Vua [Chuyển Luân], Nhập [Phạm Hạnh], Dīghāvu, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.11 — Kinh Một Ngàn Tỷ-kheo-ni (Sahassabhikkhunisaṅghasutta) (*Sahassabhikkhunisaṅghasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.11:1.1` | *Ekaṁ samayaṁ bhagavā sāvatthiyaṁ viharati rājakārāme.* |  | Một thời, Thế Tôn trú tại Xá-vệ, ở Rājakārāma. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.11:1.2` | *Atha kho sahassabhikkhunisaṅgho yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavantaṁ abhivā...* |  | Rồi một chúng Tỷ-kheo-ni gồm một ngàn vị đi đến chỗ Thế Tôn; sau khi đến, đảnh lễ Thế Tôn rồi đứng một bên. Thế Tôn nói vớ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.12 — Kinh Các Bà-la-môn (Brāhmaṇasutta) (*Brāhmaṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.12:3.4` | *itipi so bhagavā arahaṁ sammāsambuddho …pe… satthā devamanussānaṁ buddho bhagavāti;* |  | Thật vậy, Thế Tôn ấy là bậc A-la-hán, Chánh Đẳng Giác … Thiên Nhân Sư, Phật, Thế Tôn; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.13 — Kinh Trưởng Lão Ānanda (Ānandattherasutta) (*Ānandattherasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.13:1.1` | *Ekaṁ samayaṁ āyasmā ca ānando āyasmā ca sāriputto sāvatthiyaṁ viharanti jetavane anāthapiṇḍi...* |  | Một thời, Tôn giả Ānanda và Tôn giả Xá-lợi-phất trú tại Xá-vệ, trong rừng Kỳ Viên, khu vườn của ông Anāthapiṇḍika. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.13:1.3` | *Sammodanīyaṁ kathaṁ sāraṇīyaṁ vītisāretvā ekamantaṁ nisīdi. Ekamantaṁ nisinno kho āyasmā sār...* |  | Sau khi trao đổi những lời chào hỏi thân mật đáng ghi nhớ, Tôn giả ngồi xuống một bên. Ngồi xuống một bên, Tôn giả Xá-lợi-... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.13:3.3` | *svākkhāto bhagavatā dhammo …pe… viññūhīti.* |  | Chánh pháp được Thế Tôn khéo thuyết giảng … được người trí tự mình giác hiểu. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.13:4.3` | *suppaṭipanno bhagavato sāvakasaṅgho …pe… anuttaraṁ puññakkhettaṁ lokassāti.* |  | Chúng Tăng đệ tử của Thế Tôn khéo thực hành … là ruộng phước vô thượng ở đời. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.14 — Kinh Sợ Hãi Ác Thú Thứ Nhất (Duggatibhayasutta) (*Duggatibhayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.14:0.3` | *Duggatibhayasutta* |  | Kinh Sợ Hãi Ác Thú Thứ Nhất (Duggatibhayasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.16 — Kinh Bạn Bè Thân Hữu Thứ Nhất (Paṭhamamittāmaccasutta) (*Paṭhamamittāmaccasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.16:1.1` | *“Ye te, bhikkhave, anukampeyyātha, ye ca sotabbaṁ maññeyyuṁ—mittā vā amaccā vā ñātī vā sāloh...* |  | “Này các Tỷ-kheo, những ai mà các vị có lòng thương tưởng, và những ai nghĩ rằng nên lắng nghe, dù là bạn bè hay thân hữu,... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.17 — Kinh Bạn Bè Thân Hữu Thứ Hai (Dutiyamittāmaccasutta) (*Dutiyamittāmaccasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.17:2.3` | *“Dhamme …pe…* |  | Đối với Chánh pháp … | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.21 — Kinh Mahānāma Thứ Nhất (Paṭhamamahānāmasutta) (*Paṭhamamahānāmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.21:1.1` | *Evaṁ me sutaṁ—* |  | Tôi đã nghe như vầy: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.21:1.3` | *Atha kho mahānāmo sakko yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavantaṁ abhivādetvā ek...* |  | Rồi Mahānāma họ Thích đi đến chỗ Thế Tôn; sau khi đến, ông đảnh lễ Thế Tôn rồi ngồi xuống một bên. Ngồi xuống một bên rồi,... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.21:1.6` | *bhantenapi hatthinā samāgacchāmi;* |  | con gặp phải cả voi mất kiểm soát; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.21:2.3` | *Yassa kassaci, mahānāma, dīgharattaṁ saddhāparibhāvitaṁ cittaṁ sīlaparibhāvitaṁ cittaṁ sutap...* |  | Này Mahānāma, bất cứ ai có tâm lâu ngày được thấm nhuần đức tin, tâm được thấm nhuần giới hạnh, tâm được thấm nhuần đa văn... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.21:3.2` | *Tatra yā assa sakkharā vā kaṭhalā vā sā adhogāmī assa, yañca khvassa tatra sappi vā telaṁ vā...* |  | Trong đó, những mảnh vụn hay mảnh sành sẽ chìm xuống dưới, còn bơ lỏng hay dầu trong bình ấy sẽ nổi lên trên, hướng đến ch... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.23 — Kinh Godha Họ Thích (Godhasakkasutta) (*Godhasakkasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.23:1.2` | *Atha kho mahānāmo sakko yena godhā sakko tenupasaṅkami; upasaṅkamitvā godhaṁ sakkaṁ etadavoca:* |  | Rồi Mahānāma họ Thích đi đến chỗ Godha họ Thích; sau khi đến, ông nói với Godha họ Thích: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.23:1.3` | *“katihi tvaṁ, godhe, dhammehi samannāgataṁ sotāpannapuggalaṁ ājānāsi avinipātadhammaṁ niyata...* |  | “Này Godha, ông nhận biết một người thành tựu bao nhiêu pháp là bậc Dự Lưu, không còn rơi vào đọa xứ, tất định, hướng đến ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.23:6.1` | *Tīhi khvāhaṁ, mahānāma, dhammehi samannāgataṁ sotāpannapuggalaṁ ājānāmi avinipātadhammaṁ niy...* |  | ‘Này Mahānāma, ta nhận biết một người thành tựu ba pháp là bậc Dự Lưu, không còn rơi vào đọa xứ, tất định, hướng đến giác ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.23:6.9` | *Tvaṁ pana, mahānāma, katamehi dhammehi samannāgataṁ sotāpannapuggalaṁ ājānāsi avinipātadhamm...* |  | Còn ông, này Mahānāma, ông nhận biết một người thành tựu những pháp nào là bậc Dự Lưu, không còn rơi vào đọa xứ, tất định,... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.23:8.4` | *Idha, bhante, kocideva dhammo samuppādo uppajjeyya, ekato assa bhagavā ekato bhikkhusaṅgho ca.* |  | Bạch Thế Tôn, ở đây nếu có một sự việc nào đó về pháp phát sinh, trong đó một phía là Thế Tôn, một phía là chúng Tỷ-kheo. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.23:8.16` | *Idha, bhante, kocideva dhammo samuppādo uppajjeyya, ekato assa bhagavā ekato bhikkhusaṅgho b...* |  | Bạch Thế Tôn, ở đây nếu có một sự việc nào đó về pháp phát sinh, trong đó một phía là Thế Tôn, một phía là chúng Tỷ-kheo, ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.24 — Kinh Saraṇāni Họ Thích Thứ Nhất (Paṭhamasaraṇānisakkasutta) (*Paṭhamasaraṇānisakkasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.24:0.3` | *Paṭhamasaraṇānisakkasutta* |  | Kinh Saraṇāni Họ Thích Thứ Nhất (Paṭhamasaraṇānisakkasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.24:1.5` | *Tatra sudaṁ sambahulā sakkā saṅgamma samāgamma ujjhāyanti khīyanti vipācenti:* |  | Tại đó, một số đông người họ Thích tụ họp, gặp gỡ nhau rồi phàn nàn, bực tức, chỉ trích: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.24:1.6` | *“acchariyaṁ vata bho, abbhutaṁ vata bho.* |  | “Thật kỳ lạ thay, này quý vị! Thật hy hữu thay, này quý vị! | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.24:1.11` | *Saraṇāni sakko sikkhādubbalyamāpādi, majjapānaṁ apāyī”ti.* |  | Saraṇāni họ Thích đã rơi vào sự yếu kém trong học giới, đã uống rượu.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.24:2.1` | *Atha kho mahānāmo sakko yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavantaṁ abhivādetvā ek...* |  | Rồi Mahānāma họ Thích đi đến chỗ Thế Tôn; sau khi đến, ông đảnh lễ Thế Tôn rồi ngồi xuống một bên. Ngồi xuống một bên rồi,... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.24:2.2` | *“idha, bhante, saraṇāni sakko kālaṅkato.* |  | “Bạch Thế Tôn, ở đây Saraṇāni họ Thích đã mệnh chung. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.24:6.6` | *So tiṇṇaṁ saṁyojanānaṁ parikkhayā rāgadosamohānaṁ tanuttā sakadāgāmī hoti, sakideva imaṁ lok...* |  | Vị ấy, do đoạn tận ba kiết sử, do tham, sân, si mỏng nhẹ, là bậc Nhất Lai; chỉ trở lại thế giới này một lần nữa rồi chấm d... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.24:7.2` | *itipi so bhagavā …pe… satthā devamanussānaṁ buddho bhagavāti;* |  | Quả thật như vậy, Thế Tôn ấy … Thiên Nhân Sư, Phật, Thế Tôn; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.24:9.9` | *Ime cepi, mahānāma, mahāsālā subhāsitaṁ dubbhāsitaṁ ājāneyyuṁ, ime cāhaṁ mahāsāle byākareyya...* |  | Nếu những cây sa-la lớn này, này Mahānāma, có thể hiểu biết lời thiện thuyết và lời ác thuyết, thì Ta cũng sẽ tuyên bố về ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.24:9.11` | *Saraṇāni, mahānāma, sakko maraṇakāle sikkhaṁ samādiyī”ti.* |  | Này Mahānāma, Saraṇāni họ Thích vào lúc lâm chung đã thọ trì học giới.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.25 — Kinh Saraṇāni Họ Thích Thứ Hai (Dutiyasaraṇānisakkasutta) (*Dutiyasaraṇānisakkasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.25:5.5` | *hāsapañño javanapañño na ca vimuttiyā samannāgato.* |  | vị ấy có trí tuệ hoan hỷ, có trí tuệ tốc hành nhưng không thành tựu giải thoát. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.25:5.6` | *So pañcannaṁ orambhāgiyānaṁ saṁyojanānaṁ parikkhayā antarāparinibbāyī hoti, upahaccaparinibb...* |  | Vị ấy, do đoạn tận năm hạ phần kiết sử, là bậc Trung gian Bát-niết-bàn, là bậc Bát-niết-bàn sau nửa thọ mạng, là bậc Vô hà... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.25:6.6` | *So tiṇṇaṁ saṁyojanānaṁ parikkhayā rāgadosamohānaṁ tanuttā sakadāgāmī hoti, sakideva imaṁ lok...* |  | Vị ấy, do đoạn tận ba kiết sử, do tham, sân, si mỏng nhẹ, là bậc Nhất Lai; chỉ trở lại thế giới này một lần nữa rồi chấm d... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.25:9.6` | *saddhindriyaṁ …pe… paññindriyaṁ.* |  | tín căn … tuệ căn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.25:10.1` | *Seyyathāpi, mahānāma, dukkhettaṁ dubbhūmaṁ avihatakhāṇukaṁ, bījāni cassu khaṇḍāni pūtīni vāt...* |  | Ví như, này Mahānāma, có một thửa ruộng xấu, vùng đất xấu, gốc cây chưa được dọn sạch; lại có những hạt giống bị nứt vỡ, m... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.25:11.10` | *Saraṇāni, mahānāma, sakko maraṇakāle sikkhāya paripūrakārī ahosī”ti.* |  | Này Mahānāma, Saraṇāni họ Thích vào lúc lâm chung đã thực hành viên mãn học giới.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.26 — Kinh Cấp Cô Độc Thứ Nhất (Paṭhamaanāthapiṇḍikasutta) (*Paṭhamaanāthapiṇḍikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.26:0.3` | *Paṭhamaanāthapiṇḍikasutta* |  | Kinh Cấp Cô Độc Thứ Nhất (Paṭhamaanāthapiṇḍikasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.26:1.5` | *‘anāthapiṇḍiko, bhante, gahapati ābādhiko dukkhito bāḷhagilāno.* |  | ‘Bạch Tôn giả, gia chủ Anāthapiṇḍika bị bệnh, đau đớn, lâm bệnh nặng. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.26:1.7` | *Evañca vadehi:* |  | Và hãy nói như vầy: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.26:5.3` | *itipi so bhagavā …pe… satthā devamanussānaṁ buddho bhagavāti.* |  | ‘Quả thật như vậy, Thế Tôn ấy là … Thiên Nhân Sư, Phật, Thế Tôn.’ | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.26:5.4` | *Tañca pana te buddhe aveccappasādaṁ attani samanupassato ṭhānaso vedanā paṭippassambheyya.* |  | Và khi ông tự thấy nơi mình lòng tịnh tín bất động ấy đối với Đức Phật, cảm thọ có thể lắng dịu ngay lập tức. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.26:8.2` | *Atthi ca kho te, gahapati, ariyakantāni sīlāni … pe samādhisaṁvattanikāni.* |  | Nhưng này gia chủ, ông có các giới hạnh được các bậc Thánh ái kính … đưa đến định. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.26:9.1` | *Yathārūpāya kho, gahapati, micchādiṭṭhiyā samannāgato assutavā puthujjano kāyassa bhedā para...* |  | Này gia chủ, do thành tựu tà kiến như thế nào mà kẻ phàm phu không nghe học, sau khi thân hoại mạng chung, phải tái sinh v... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.26:19.2` | *Atha kho anāthapiṇḍiko gahapati āyasmantañca sāriputtaṁ āyasmantañca ānandaṁ sakeneva thālip...* |  | Rồi gia chủ Anāthapiṇḍika dọn đãi Tôn giả Xá-lợi-phất và Tôn giả Ānanda chính nồi thức ăn của riêng mình. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.26:21.3` | *Adaliddoti taṁ āhu,* |  | người ấy được gọi là không nghèo, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.26:21.4` | *amoghaṁ tassa jīvitaṁ.* |  | đời sống người ấy không uổng phí. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.26:22.4` | *saraṁ buddhānasāsanan”ti.* |  | ghi nhớ lời dạy của chư Phật.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.26:24.2` | *“handa kuto nu tvaṁ, ānanda, āgacchasi divādivassā”ti?* |  | “Này Ānanda, vậy ông từ đâu trở về vào giữa ngày như thế này?” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.26:24.5` | *mahāpañño, ānanda, sāriputto, yatra hi nāma cattāri sotāpattiyaṅgāni dasahākārehi vibhajissa...* |  | này Ānanda, Xá-lợi-phất là bậc đại tuệ, vì vị ấy thậm chí có thể phân tích bốn chi phần Dự Lưu theo mười khía cạnh.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.27 — Kinh Cấp Cô Độc Thứ Hai (Dutiyaanāthapiṇḍikasutta) (*Dutiyaanāthapiṇḍikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.27:3.3` | *“Na me, bhante, khamanīyaṁ na yāpanīyaṁ. Bāḷhā me dukkhā vedanā abhikkamanti, no paṭikkamant...* |  | “Bạch Tôn giả, con không kham nhẫn được, không duy trì được. Các cảm thọ khổ dữ dội nơi con đang tăng thêm, không giảm bớt... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.27:12.8` | *Yāni cimāni, bhante, bhagavatā gihisāmīcikāni sikkhāpadāni desitāni, nāhaṁ tesaṁ kiñci attan...* |  | Và bạch Tôn giả, đối với những học giới thích hợp cho hàng tại gia do Thế Tôn thuyết giảng này, con không thấy nơi mình có... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.27:12.9` | *“Lābhā te, gahapati, suladdhaṁ te, gahapati.* |  | “Thật lợi đắc thay cho ông, này gia chủ! Khéo đạt được thay cho ông, này gia chủ! | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.28 — Kinh Sợ Hãi Và Hận Thù Nguôi Lắng Thứ Nhất (Paṭhamabhayaverūpasantasutta) (*Paṭhamabhayaverūpasantasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.28:0.3` | *Paṭhamabhayaverūpasantasutta* |  | Kinh Sợ Hãi Và Hận Thù Nguôi Lắng Thứ Nhất (Paṭhamabhayaverūpasantasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.28:1.2` | *Ekamantaṁ nisinnaṁ kho anāthapiṇḍikaṁ gahapatiṁ bhagavā etadavoca:* |  | Thế Tôn nói với gia chủ Anāthapiṇḍika đang ngồi một bên: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.28:1.3` | *“yato kho, gahapati, ariyasāvakassa pañca bhayāni verāni vūpasantāni ca honti, catūhi ca sot...* |  | “Này gia chủ, khi nào nơi vị Thánh đệ tử năm điều sợ hãi và oán hận đã được lắng dịu, vị ấy lại thành tựu bốn chi phần Dự ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.28:1.4` | *‘khīṇanirayomhi khīṇatiracchānayoni khīṇapettivisayo khīṇāpāyaduggativinipāto; sotāpannohama...* |  | ‘Đối với ta, địa ngục đã chấm dứt, loài bàng sinh đã chấm dứt, cõi ngạ quỷ đã chấm dứt, cõi dữ, ác thú, đọa xứ đã chấm dứt... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.28:2.2` | *Yaṁ, gahapati, pāṇātipātī pāṇātipātappaccayā diṭṭhadhammikampi bhayaṁ veraṁ pasavati, sampar...* |  | Này gia chủ, người sát sinh, do duyên sát sinh, tạo ra điều sợ hãi và oán hận cả ngay trong hiện tại, tạo ra cả trong đời ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.28:2.7` | *yaṁ, gahapati, surāmerayamajjappamādaṭṭhāyī surāmerayamajjappamādaṭṭhānappaccayā diṭṭhadhamm...* |  | Này gia chủ, người dùng rượu nấu, rượu men và các chất say gây buông lung, do duyên dùng rượu nấu, rượu men và các chất sa... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.28:2.8` | *Surāmerayamajjappamādaṭṭhānā paṭiviratassa evaṁ taṁ bhayaṁ veraṁ vūpasantaṁ hoti.* |  | Đối với người từ bỏ việc dùng rượu nấu, rượu men và các chất say gây buông lung, điều sợ hãi và oán hận ấy được lắng dịu n... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.28:3.3` | *itipi so bhagavā …pe… satthā devamanussānaṁ buddho bhagavāti.* |  | Quả thật như vậy, Thế Tôn ấy … Thiên Nhân Sư, Phật, Thế Tôn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.28:4.4` | *iti imasmiṁ asati idaṁ na hoti, imassa nirodhā idaṁ nirujjhati;* |  | khi cái này không có thì cái kia không có; do cái này diệt nên cái kia diệt; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.28:4.5` | *yadidaṁ avijjāpaccayā saṅkhārā, saṅkhārapaccayā viññāṇaṁ …pe…* |  | tức là do duyên vô minh mà có các hành, do duyên các hành mà có thức … | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.28:4.7` | *Avijjāya tveva asesavirāganirodhā saṅkhāranirodho …pe…* |  | Nhưng chính do sự ly tham và đoạn diệt không còn dư sót của vô minh nên các hành diệt … | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.29 — Kinh Sợ Hãi Và Hận Thù Nguôi Lắng Thứ Hai (Dutiyabhayaverūpasantasutta) (*Dutiyabhayaverūpasantasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.29:1.2` | *“yato kho, bhikkhave, ariyasāvakassa imāni pañca bhayāni verāni vūpasantāni honti, imehi cat...* |  | “Này các Tỷ-kheo, khi nào nơi vị Thánh đệ tử năm điều sợ hãi và oán hận này đã được lắng dịu, vị ấy thành tựu bốn chi phần... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.30 — Kinh Nandaka Người Licchavī (Nandakalicchavisutta) (*Nandakalicchavisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.30:1.1` | *Ekaṁ samayaṁ bhagavā vesāliyaṁ viharati mahāvane kūṭāgārasālāyaṁ.* |  | Một thời, Thế Tôn trú tại Tỳ-xá-ly, trong Đại Lâm (Mahāvana), tại Giảng đường Nóc Nhọn (Kūṭāgārasālā). | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.30:2.4` | *itipi so bhagavā …pe… satthā devamanussānaṁ buddho bhagavāti.* |  | Quả thật như vậy, Thế Tôn ấy … Thiên Nhân Sư, Phật, Thế Tôn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.30:3.1` | *Imehi ca pana, nandaka, catūhi dhammehi samannāgato ariyasāvako āyunā saṁyutto hoti dibbenap...* |  | Và này Nandaka, thành tựu bốn pháp này, vị Thánh đệ tử được gắn liền với tuổi thọ, cả của chư Thiên lẫn của loài người; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.30:3.6` | *Taṁ kho panāhaṁ, nandaka, nāññassa samaṇassa vā brāhmaṇassa vā sutvā vadāmi. Api ca yadeva m...* |  | Và điều ấy, này Nandaka, không phải Ta nghe từ một Sa-môn hay Bà-la-môn nào khác mà nói. Trái lại, chỉ điều nào tự Ta biết... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.30:5.1` | *Mahānāmena dve vuttā,* |  | Hai kinh thuyết cho Mahānāma, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.30:5.2` | *godhā ca saraṇā duve;* |  | Godha và hai kinh Saraṇāni; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.30:5.3` | *Duve anāthapiṇḍikā,* |  | Hai kinh Anāthapiṇḍika, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.30:5.4` | *duve verabhayena ca;* |  | và hai kinh Hận Thù Và Sợ Hãi; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.31 — Kinh Dòng Phước Đức Thứ Nhất (Paṭhamapuññābhisandasutta) (*Paṭhamapuññābhisandasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.31:1.2` | *“Cattārome, bhikkhave, puññābhisandā kusalābhisandā sukhassāhārā.* |  | “Này các Tỷ-kheo, có bốn dòng phước đức, dòng điều thiện, nguồn nuôi dưỡng an lạc này. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.31:1.4` | *Idha, bhikkhave, ariyasāvako buddhe aveccappasādena samannāgato hoti—* |  | Này các Tỷ-kheo, ở đây vị Thánh đệ tử thành tựu lòng tịnh tín bất động đối với Đức Phật: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.31:2.1` | *Puna caparaṁ, bhikkhave, ariyasāvako dhamme aveccappasādena samannāgato hoti—* |  | Lại nữa, này các Tỷ-kheo, vị Thánh đệ tử thành tựu lòng tịnh tín bất động đối với Pháp: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.31:2.2` | *svākkhāto bhagavatā dhammo …pe… paccattaṁ veditabbo viññūhīti.* |  | Pháp được Thế Tôn khéo thuyết … được người có trí tự mình chứng biết. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.31:4.1` | *Puna caparaṁ, bhikkhave, ariyasāvako ariyakantehi sīlehi samannāgato hoti akhaṇḍehi …pe… sam...* |  | Lại nữa, này các Tỷ-kheo, vị Thánh đệ tử thành tựu các giới hạnh được các bậc Thánh ái kính, không bị sứt mẻ … đưa đến định. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.32 — Kinh Dòng Phước Đức Thứ Hai (Dutiyapuññābhisandasutta) (*Dutiyapuññābhisandasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.32:3.1` | *Puna caparaṁ, bhikkhave, ariyasāvako vigatamalamaccherena cetasā agāraṁ ajjhāvasati muttacāg...* |  | Lại nữa, này các Tỷ-kheo, vị Thánh đệ tử sống tại gia với tâm thoát khỏi cấu uế của sự xan tham, rộng lòng xả thí, bàn tay... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.33 — Kinh Dòng Phước Đức Thứ Ba (Tatiyapuññābhisandasutta) (*Tatiyapuññābhisandasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.33:3.1` | *Puna caparaṁ, bhikkhave, ariyasāvako paññavā hoti udayatthagāminiyā paññāya samannāgato ariy...* |  | Lại nữa, này các Tỷ-kheo, vị Thánh đệ tử có trí tuệ, thành tựu trí tuệ về sự sinh diệt, là trí tuệ bậc Thánh, có khả năng ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.34 — Kinh Dấu Chân Chư Thiên Thứ Nhất (Paṭhamadevapadasutta) (*Paṭhamadevapadasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.34:1.2` | *“Cattārimāni, bhikkhave, devānaṁ devapadāni avisuddhānaṁ sattānaṁ visuddhiyā apariyodātānaṁ ...* |  | “Này các Tỷ-kheo, có bốn dấu chân của chư Thiên này, giúp chúng sinh chưa thanh tịnh được thanh tịnh, giúp chúng sinh chưa... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.35 — Kinh Dấu Chân Chư Thiên Thứ Hai (Dutiyadevapadasutta) (*Dutiyadevapadasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.35:2.6` | *So evaṁ pajānāti:* |  | Vị ấy biết rõ như sau: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.35:2.7` | *‘abyābajjhaparame khvāhaṁ etarahi deve suṇāmi.* |  | ‘Ta nghe nói hiện nay chư Thiên xem sự không gây tổn hại là tối thượng. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.35:2.8` | *Na ca kho panāhaṁ kiñci byābādhemi tasaṁ vā thāvaraṁ vā.* |  | Và ta đây không làm hại bất kỳ loài nào, dù di động hay đứng yên. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.35:4.6` | *Na kho panāhaṁ kiñci byābādhemi tasaṁ vā thāvaraṁ vā.* |  | Và ta không làm hại bất kỳ loài nào, dù di động hay đứng yên. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.36 — Kinh Đồng Bạn Với Chư Thiên (Devasabhāgatasutta) (*Devasabhāgatasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.36:1.5` | *Yā tā devatā buddhe aveccappasādena samannāgatā ito cutā tatrūpapannā tāsaṁ evaṁ hoti:* |  | Những vị Thiên thành tựu lòng tịnh tín bất động đối với Đức Phật, sau khi mệnh chung từ đây và tái sinh ở đó, các vị ấy ng... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.36:1.6` | *‘yathārūpena kho mayaṁ buddhe aveccappasādena samannāgatā tato cutā idhūpapannā, ariyasāvako...* |  | ‘Nhờ thành tựu lòng tịnh tín bất động đối với Đức Phật thế nào mà chúng ta đã mệnh chung từ đó và tái sinh ở đây, thì vị T... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.37 — Kinh Mahānāma (Mahānāmasutta) (*Mahānāmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.37:1.1` | *Ekaṁ samayaṁ bhagavā sakkesu viharati kapilavatthusmiṁ nigrodhārāme.* |  | Một thời, Thế Tôn trú trong xứ Thích-ca, tại Ca-tỳ-la-vệ, ở vườn Nigrodhārāma. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.37:3.2` | *“Yato kho, mahānāma, upāsako pāṇātipātā paṭivirato hoti, adinnādānā paṭivirato hoti, kāmesum...* |  | “Này Mahānāma, khi nào người cư sĩ từ bỏ sát sinh, từ bỏ lấy của không cho, từ bỏ tà hạnh trong các dục, từ bỏ nói dối, từ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.37:4.1` | *“Kittāvatā pana, bhante, upāsako saddhāsampanno hotī”ti?* |  | “Bạch Thế Tôn, còn cho đến mức nào thì người cư sĩ thành tựu đức tin?” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.38 — Kinh Mưa (Vassasutta) (*Vassasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.38:1.1` | *“Seyyathāpi, bhikkhave, uparipabbate thullaphusitake deve vassante taṁ udakaṁ yathāninnaṁ pa...* |  | “Ví như, này các Tỷ-kheo, trên đỉnh núi khi trời đổ mưa nặng hạt, nước ấy chảy xuôi theo chỗ trũng làm đầy các hốc núi, kh... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.39 — Kinh Kāḷigodhā (Kāḷigodhasutta) (*Kāḷigodhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.39:0.3` | *Kāḷigodhasutta* |  | Kinh Kāḷigodhā (Kāḷigodhasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.39:1.1` | *Ekaṁ samayaṁ bhagavā sakkesu viharati kapilavatthusmiṁ nigrodhārāme.* |  | Một thời, Thế Tôn trú trong xứ Thích-ca, tại Ca-tỳ-la-vệ, ở vườn Nigrodhārāma. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.39:1.2` | *Atha kho bhagavā pubbaṇhasamayaṁ nivāsetvā pattacīvaramādāya yena kāḷigodhāya sākiyāniyā niv...* |  | Rồi vào buổi sáng, Thế Tôn đắp y, mang theo y bát, đi đến nhà của người nữ họ Thích Kāḷigodhā; sau khi đến, Ngài ngồi xuốn... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.39:2.4` | *itipi so bhagavā …pe… satthā devamanussānaṁ buddho bhagavāti.* |  | Quả thật như vậy, Thế Tôn ấy … Thiên Nhân Sư, Phật, Thế Tôn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.39:2.7` | *vigatamalamaccherena cetasā agāraṁ ajjhāvasati muttacāgā payatapāṇinī vossaggaratā yācayogā ...* |  | sống tại gia với tâm thoát khỏi cấu uế của sự xan tham, rộng lòng xả thí, bàn tay rộng mở, vui thích buông xả, sẵn lòng đá... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.39:3.1` | *“Yānimāni, bhante, bhagavatā cattāri sotāpattiyaṅgāni desitāni, saṁvijjante dhammā mayi, aha...* |  | “Bạch Thế Tôn, bốn chi phần Dự Lưu mà Thế Tôn đã thuyết giảng này đều hiện hữu nơi con, và con được thấy trong các pháp ấy. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.39:3.6` | *yaṁ kho pana kiñci kule deyyadhammaṁ sabbaṁ taṁ appaṭivibhattaṁ sīlavantehi kalyāṇadhammehī”ti.* |  | Và bất cứ vật gì đáng bố thí có trong gia đình, tất cả đều được con chia sẻ không giữ riêng với những người có giới hạnh, ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.39:3.7` | *“Lābhā te, godhe, suladdhaṁ te, godhe.* |  | “Thật lợi đắc thay cho bà, này Godhā! Khéo lợi đắc thay cho bà, này Godhā! | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.40 — Kinh Nandiya Họ Thích (Nandiyasakkasutta) (*Nandiyasakkasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.40:0.3` | *Nandiyasakkasutta* |  | Kinh Nandiya Họ Thích (Nandiyasakkasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.40:2.1` | *“‘Yassa kho, nandiya, cattāri sotāpattiyaṅgāni sabbena sabbaṁ sabbathā sabbaṁ natthi tamahaṁ...* |  | “Này Nandiya, với ai mà bốn chi phần Dự Lưu hoàn toàn và trên mọi phương diện đều không có, Ta tuyên bố người ấy là ‘người... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.40:3.4` | *So tena buddhe aveccappasādena santuṭṭho na uttari vāyamati divā pavivekāya, rattiṁ paṭisall...* |  | Vị ấy thỏa mãn với lòng tịnh tín bất động nơi Đức Phật ấy, không nỗ lực thêm để viễn ly vào ban ngày, độc cư vào ban đêm. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.40:4.3` | *ariyakantehi sīlehi samannāgato hoti akhaṇḍehi …pe… samādhisaṁvattanikehi.* |  | Vị ấy thành tựu các giới hạnh được các bậc Thánh ái kính, không bị sứt mẻ … đưa đến định. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.40:5.5` | *Tassa evaṁ appamattassa viharato pāmojjaṁ jāyati.* |  | Do vị ấy sống không phóng dật như vậy nên hân hoan sinh khởi. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.40:6.14` | *Puññābhisandavaggo catuttho.* |  | Phẩm Dòng Phước Đức là phẩm thứ tư. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.40:7.3` | *Sabhāgataṁ mahānāmo,* |  | Kinh Đồng Bạn, kinh Mahānāma, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.40:7.4` | *vassaṁ kāḷī ca nandiyāti.* |  | Kinh Mưa, Kāḷī và Nandiya. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.41 — Kinh Dòng Phước Thứ Nhất (Paṭhamaabhisandasutta) (*Paṭhamaabhisandasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.41:1.4` | *itipi so bhagavā …pe… satthā devamanussānaṁ buddho bhagavāti.* |  | Quả thật như vậy, Thế Tôn ấy … Thiên Nhân Sư, Phật, Thế Tôn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.41:4.1` | *Imehi kho, bhikkhave, catūhi puññābhisandehi kusalābhisandehi samannāgatassa ariyasāvakassa ...* |  | Này các Tỷ-kheo, đối với vị Thánh đệ tử thành tựu bốn dòng phước đức, dòng điều thiện này, thật không dễ đếm lường phước đ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.41:4.3` | *Atha kho asaṅkhyeyyo appameyyo mahāpuññakkhandhotveva saṅkhyaṁ gacchati.* |  | Mà chỉ được kể là một khối phước đức lớn không thể tính đếm, không thể đo lường. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.41:5.2` | *‘ettakāni udakāḷhakānī’ti vā ‘ettakāni udakāḷhakasatānī’ti vā ‘ettakāni udakāḷhakasahassānī’...* |  | ‘có bấy nhiêu đấu nước’, hay ‘có bấy nhiêu trăm đấu nước’, hay ‘có bấy nhiêu ngàn đấu nước’, hay ‘có bấy nhiêu trăm ngàn đ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.41:7.1` | *“Mahodadhiṁ aparimitaṁ mahāsaraṁ,* |  | “Đại dương vô biên, hồ nước rộng lớn, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.41:8.2` | *Seyyāni paccattharaṇassa dāyakaṁ;* |  | người trao tặng giường nằm và tấm trải, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.42 — Kinh Dòng Phước Thứ Hai (Dutiyaabhisandasutta) (*Dutiyaabhisandasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.42:5.2` | *gaṅgā, yamunā, aciravatī, sarabhū, mahī, tattha na sukaraṁ udakassa pamāṇaṁ gaṇetuṁ:* |  | sông Hằng, sông Yamunā, sông Aciravatī, sông Sarabhū và sông Mahī, tại đó thật không dễ đếm lường nước rằng: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.43 — Kinh Dòng Phước Thứ Ba (Tatiyaabhisandasutta) (*Tatiyaabhisandasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.43:5.3` | *So dhammasārādhigamo khaye rato,* |  | vị ấy chứng đạt tinh yếu của Pháp, vui thích sự đoạn tận, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.44 — Kinh Đại Phú Thứ Nhất (Paṭhamamahaddhanasutta) (*Paṭhamamahaddhanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.44:1.1` | *“Catūhi, bhikkhave, dhammehi samannāgato ariyasāvako ‘aḍḍho mahaddhano mahābhogo’ti vuccati.* |  | “Này các Tỷ-kheo, vị Thánh đệ tử thành tựu bốn pháp được gọi là ‘giàu có, đại phú, tài sản lớn’. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.47 — Kinh Nandiya (Nandiyasutta) (*Nandiyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.47:1.2` | *Ekamantaṁ nisinnaṁ kho nandiyaṁ sakkaṁ bhagavā etadavoca:* |  | Thế Tôn nói với Nandiya họ Thích đang ngồi một bên: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.50 — Kinh Chi Phần (Aṅgasutta) (*Aṅgasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.50:1.3` | *Sappurisasaṁsevo, saddhammassavanaṁ, yonisomanasikāro, dhammānudhammappaṭipatti—* |  | Thân cận bậc chân nhân, lắng nghe Chánh pháp, như lý tác ý, thực hành đúng pháp và tùy pháp: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.50:2.1` | *Abhisandā tayo vuttā,* |  | Đã thuyết ba kinh Dòng Phước, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.51 — Kinh Có Kệ (Sagāthakasutta) (*Sagāthakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.51:2.3` | *itipi so bhagavā …pe… satthā devamanussānaṁ buddho bhagavāti.* |  | Quả thật như vậy, Thế Tôn ấy … Thiên Nhân Sư, Phật, Thế Tôn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.51:4.3` | *Adaliddoti taṁ āhu,* |  | vị ấy được gọi không nghèo khó, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.51:5.2` | *pasādaṁ dhammadassanaṁ;* |  | tịnh tín cùng sự thấy nơi Pháp, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.52 — Kinh An Cư Mùa Mưa (Vassaṁvutthasutta) (*Vassaṁvutthasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.52:1.3` | *Assosuṁ kho kāpilavatthavā sakyā: “aññataro kira bhikkhu sāvatthiyaṁ vassaṁvuttho kapilavatt...* |  | Các người họ Thích ở Ca-tỳ-la-vệ nghe tin: “Nghe nói có một vị Tỷ-kheo sau khi an cư mùa mưa tại Xá-vệ đã đến Ca-tỳ-la-vệ.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.52:2.3` | *“Arogo cāvuso, bhagavā balavā cā”ti.* |  | “Thưa chư Hiền, Thế Tôn không bệnh và mạnh khỏe.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.52:3.1` | *“Kacci pana, bhante, sāriputtamoggallānā arogā ceva balavanto cā”ti?* |  | “Thưa Tôn giả, còn Xá-lợi-phất và Mục-kiền-liên có được không bệnh và mạnh khỏe chăng?” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.52:5.4` | *Atha kho eteva bahutarā bhikkhū ye pañcannaṁ orambhāgiyānaṁ saṁyojanānaṁ parikkhayā opapātik...* |  | Nhưng nhiều hơn chính là những vị Tỷ-kheo do đoạn tận năm hạ phần kiết sử, được hóa sinh, nhập Niết-bàn tại đó, không còn ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.53 — Kinh Dhammadinna (Dhammadinnasutta) (*Dhammadinnasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.53:1.2` | *Atha kho dhammadinno upāsako pañcahi upāsakasatehi saddhiṁ yena bhagavā tenupasaṅkami; upasa...* |  | Rồi cư sĩ Dhammadinna cùng với năm trăm cư sĩ đi đến chỗ Thế Tôn; sau khi đến, ông đảnh lễ Thế Tôn rồi ngồi xuống một bên.... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.53:2.2` | *‘ye te suttantā tathāgatabhāsitā gambhīrā gambhīratthā lokuttarā suññatapaṭisaṁyuttā te kāle...* |  | ‘Đối với những bài kinh do Như Lai thuyết giảng, thâm sâu, có ý nghĩa thâm sâu, siêu thế, liên hệ đến tính không, theo từn... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.53:2.6` | *Tesaṁ no, bhante, bhagavā amhākaṁ pañcasu sikkhāpadesu ṭhitānaṁ uttaridhammaṁ desetū”ti.* |  | Bạch Thế Tôn, đối với chúng con là những người đã an trú trong năm học giới, mong Thế Tôn hãy thuyết giảng pháp cao hơn.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.53:4.1` | *“Yānimāni, bhante, bhagavatā cattāri sotāpattiyaṅgāni desitāni, saṁvijjante dhammā amhesu, m...* |  | “Bạch Thế Tôn, bốn chi phần Dự Lưu mà Thế Tôn đã thuyết giảng này đều hiện hữu nơi chúng con, và chúng con được thấy trong... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.53:4.7` | *“Lābhā vo, dhammadinna, suladdhaṁ vo, dhammadinna.* |  | “Lợi đắc thay cho các ông, này Dhammadinna! Thật khéo lợi đắc thay cho các ông, này Dhammadinna! | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.54 — Kinh Người Bệnh (Gilānasutta) (*Gilānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.54:1.7` | *Atha kho mahānāmo sakko yena bhagavā tenupasaṅkami; upasaṅkamitvā bhagavantaṁ abhivādetvā ek...* |  | Rồi Mahānāma họ Thích đi đến chỗ Thế Tôn; sau khi đến, ông đảnh lễ Thế Tôn rồi ngồi xuống một bên. Ngồi xuống một bên rồi,... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.54:1.12` | *sappaññena upāsakena sappañño upāsako ābādhiko dukkhito bāḷhagilāno ovaditabbo”ti.* |  | rằng một cư sĩ có tuệ cần giáo giới một cư sĩ có tuệ đang bị bệnh, đau đớn, bệnh nặng như thế nào.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.54:5.3` | *‘atthi panāyasmato mānusakesu pañcasu kāmaguṇesu apekkhā’ti?* |  | ‘Vậy ngài còn có lòng lưu luyến đối với năm món dục của loài người chăng?’ | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.54:7.3` | *‘tāvatiṁsehi kho, āvuso, devehi yāmā devā …pe…* |  | ‘Này Hiền giả, chư Thiên cõi Dạ-ma thù thắng hơn và vi diệu hơn chư Thiên cõi Đao Lợi … | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.54:7.11` | *‘brahmalokopi kho, āvuso, anicco addhuvo sakkāyapariyāpanno.* |  | ‘Này Hiền giả, ngay cả cõi Phạm thiên cũng vô thường, không bền vững, thuộc về hữu thân. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.54:8.2` | *‘brahmalokā me cittaṁ vuṭṭhitaṁ, sakkāyanirodhe cittaṁ upasaṁharāmī’ti;* |  | ‘Tâm tôi đã rút ra khỏi cõi Phạm thiên, và tôi đang hướng tâm quy tụ vào sự đoạn diệt hữu thân’; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.54:8.3` | *evaṁ vimuttacittassa kho, mahānāma, upāsakassa āsavā vimuttacittena bhikkhunā na kiñci nānāk...* |  | này Mahānāma, giữa vị cư sĩ có tâm giải thoát như vậy và vị Tỷ-kheo có tâm giải thoát khỏi các lậu hoặc, Ta nói rằng không... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.55 — Kinh Quả Dự Lưu (Sotāpattiphalasutta) (*Sotāpattiphalasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.55:0.2` | *6. Sappaññavagga* |  | 6. Phẩm Bậc Có Tuệ | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.55:1.1` | *“Cattārome, bhikkhave, dhammā bhāvitā bahulīkatā sotāpattiphalasacchikiriyāya saṁvattanti.* |  | “Này các Tỷ-kheo, có bốn pháp này được tu tập, được làm cho sung mãn, đưa đến sự chứng ngộ quả Dự Lưu. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.55:1.3` | *Sappurisasaṁsevo, saddhammassavanaṁ, yonisomanasikāro, dhammānudhammappaṭipatti—* |  | Thân cận bậc chân nhân, lắng nghe Chánh pháp, như lý tác ý, thực hành đúng pháp và tùy pháp— | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.56 — Kinh Quả Nhất Lai (Sakadāgāmiphalasutta) (*Sakadāgāmiphalasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.56:1.3` | *… pe Saṁvattantī”ti.* |  | … đưa đến sự chứng ngộ quả Nhất Lai.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.57 — Kinh Quả Bất Lai (Anāgāmiphalasutta) (*Anāgāmiphalasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.57:1.1` | *“… Anāgāmiphalasacchikiriyāya saṁvattantī”ti.* |  | “… đưa đến sự chứng ngộ quả Bất Lai.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.58 — Kinh Quả A-la-hán (Arahattaphalasutta) (*Arahattaphalasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.58:1.1` | *“… Arahattaphalasacchikiriyāya saṁvattantī”ti.* |  | “… đưa đến sự chứng ngộ quả A-la-hán.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.59 — Kinh Đạt Được Trí Tuệ (Paññāpaṭilābhasutta) (*Paññāpaṭilābhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.59:1.1` | *“… Paññāpaṭilābhāya saṁvattantī”ti.* |  | “… đưa đến sự đạt được trí tuệ.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.61 — Kinh Sung Mãn Trí Tuệ (Paññāvepullasutta) (*Paññāvepullasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.61:1.1` | *“…. Paññāvepullāya … saṁvattantī”ti.* |  | “… đưa đến sự sung mãn trí tuệ.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.61:2.1` | *Sagāthakaṁ vassaṁvutthaṁ,* |  | Có kệ, An cư mùa mưa, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.62 — Kinh Đại Tuệ (Mahāpaññāsutta) (*Mahāpaññāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.62:0.2` | *7. Mahāpaññavagga* |  | 7. Phẩm Đại Tuệ | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.64 — Kinh Trí Tuệ Phong Phú (Vipulapaññāsutta) (*Vipulapaññāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.64:1.1` | *“… Vipulapaññatāya saṁvattantī”ti.* |  | “… đưa đến trí tuệ phong phú.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.66 — Kinh Trí Tuệ Không Phóng Dật (Appamattapaññāsutta) (*Appamattapaññāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.66:0.3` | *Appamattapaññāsutta* |  | Kinh Trí Tuệ Không Phóng Dật (Appamattapaññāsutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.67 — Kinh Trí Tuệ Rộng Lớn (Bhūripaññāsutta) (*Bhūripaññāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.67:0.3` | *Bhūripaññāsutta* |  | Kinh Trí Tuệ Rộng Lớn (Bhūripaññāsutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.68 — Kinh Trí Tuệ Dồi Dào (Paññābāhullasutta) (*Paññābāhullasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.68:1.1` | *“… Paññābāhullāya saṁvattantī”ti.* |  | “… đưa đến trí tuệ dồi dào.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.69 — Kinh Trí Tuệ Nhanh Nhạy (Sīghapaññāsutta) (*Sīghapaññāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.69:0.3` | *Sīghapaññāsutta* |  | Kinh Trí Tuệ Nhanh Nhạy (Sīghapaññāsutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.70 — Kinh Trí Tuệ Linh Hoạt (Lahupaññāsutta) (*Lahupaññāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.70:1.1` | *“… Lahupaññatāya saṁvattantī”ti.* |  | “… đưa đến trí tuệ linh hoạt.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.71 — Kinh Trí Tuệ Hoan Hỷ (Hāsapaññāsutta) (*Hāsapaññāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.71:0.3` | *Hāsapaññāsutta* |  | Kinh Trí Tuệ Hoan Hỷ (Hāsapaññāsutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.72 — Kinh Trí Tuệ Tốc Hành (Javanapaññāsutta) (*Javanapaññāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.72:1.1` | *“… Javanapaññatāya saṁvattantī”ti.* |  | “… đưa đến trí tuệ tốc hành.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 55.74 — Kinh Trí Tuệ Xuyên Thấu (Nibbedhikapaññāsutta) (*Nibbedhikapaññāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn55.74:1.1` | *“… Nibbedhikapaññatāya saṁvattanti.* |  | “… đưa đến trí tuệ xuyên thấu. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.74:2.1` | *Mahā puthu vipula gambhīraṁ,* |  | Đại, Quảng đại, Phong phú, Thâm sâu, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn55.74:2.2` | *Appamatta bhūri bāhullaṁ;* |  | Không phóng dật, Rộng lớn, Dồi dào; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.1 — Kinh Định (Samādhisutta) (*Samādhisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.1:0.2` | *1. Samādhivagga* |  | 1. Phẩm Định | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.1:1.1` | *Sāvatthinidānaṁ.* |  | Nhân duyên tại Xá-vệ. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.1:2.1` | *Tasmātiha, bhikkhave, ‘idaṁ dukkhan’ti yogo karaṇīyo, ‘ayaṁ dukkhasamudayo’ti yogo karaṇīyo,...* |  | Do vậy, này các Tỷ-kheo, cần phải nỗ lực: ‘Đây là Khổ’; cần phải nỗ lực: ‘Đây là Khổ tập’; cần phải nỗ lực: ‘Đây là Khổ di... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.2 — Kinh Thiền Tịnh (Paṭisallānasutta) (*Paṭisallānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.2:0.3` | *Paṭisallānasutta* |  | Kinh Thiền Tịnh (Paṭisallānasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.2:1.4` | *‘Idaṁ dukkhan’ti yathābhūtaṁ pajānāti, ‘ayaṁ dukkhasamudayo’ti yathābhūtaṁ pajānāti, ‘ayaṁ d...* |  | Biết rõ như thật: ‘Đây là Khổ’; biết rõ như thật: ‘Đây là Khổ tập’; biết rõ như thật: ‘Đây là Khổ diệt’; biết rõ như thật:... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.2:2.1` | *Tasmātiha, bhikkhave, ‘idaṁ dukkhan’ti yogo karaṇīyo, ‘ayaṁ dukkhasamudayo’ti yogo karaṇīyo,...* |  | Do vậy, này các Tỷ-kheo, cần phải nỗ lực: ‘Đây là Khổ’; cần phải nỗ lực: ‘Đây là Khổ tập’; cần phải nỗ lực: ‘Đây là Khổ di... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.3 — Kinh Thiện Nam Tử Thứ Nhất (Paṭhamakulaputtasutta) (*Paṭhamakulaputtasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.3:1.1` | *“Ye hi keci, bhikkhave, atītamaddhānaṁ kulaputtā sammā agārasmā anagāriyaṁ pabbajiṁsu, sabbe...* |  | “Phàm những thiện nam tử nào trong thời quá khứ, này các Tỷ-kheo, đã chân chính xuất gia, từ bỏ gia đình, sống không gia đ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.3:2.2` | *Dukkhassa ariyasaccassa dukkhasamudayassa ariyasaccassa dukkhanirodhassa ariyasaccassa dukkh...* |  | Thánh đế về Khổ, Thánh đế về Khổ tập, Thánh đế về Khổ diệt, Thánh đế về Con đường đưa đến Khổ diệt. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.4 — Kinh Thiện Nam Tử Thứ Hai (Dutiyakulaputtasutta) (*Dutiyakulaputtasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.4:1.1` | *“Ye hi keci, bhikkhave, atītamaddhānaṁ kulaputtā sammā agārasmā anagāriyaṁ pabbajitā yathābh...* |  | “Phàm những thiện nam tử nào trong thời quá khứ, này các Tỷ-kheo, sau khi chân chính xuất gia, từ bỏ gia đình, sống không ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.5 — Kinh Sa-môn Và Bà-la-môn Thứ Nhất (Paṭhamasamaṇabrāhmaṇasutta) (*Paṭhamasamaṇabrāhmaṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.5:0.3` | *Paṭhamasamaṇabrāhmaṇasutta* |  | Kinh Sa-môn Và Bà-la-môn Thứ Nhất (Paṭhamasamaṇabrāhmaṇasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.5:1.1` | *“Ye hi keci, bhikkhave, atītamaddhānaṁ samaṇā vā brāhmaṇā vā yathābhūtaṁ abhisambojjhiṁsu, s...* |  | “Phàm những Sa-môn hay Bà-la-môn nào trong thời quá khứ, này các Tỷ-kheo, đã như thật hoàn toàn giác ngộ, tất cả các vị ấy... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.6 — Kinh Sa-môn Và Bà-la-môn Thứ Hai (Dutiyasamaṇabrāhmaṇasutta) (*Dutiyasamaṇabrāhmaṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.6:0.3` | *Dutiyasamaṇabrāhmaṇasutta* |  | Kinh Sa-môn Và Bà-la-môn Thứ Hai (Dutiyasamaṇabrāhmaṇasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.6:1.1` | *“Ye hi keci, bhikkhave, atītamaddhānaṁ samaṇā vā brāhmaṇā vā yathābhūtaṁ abhisambuddhaṁ pakā...* |  | “Phàm những Sa-môn hay Bà-la-môn nào trong thời quá khứ, này các Tỷ-kheo, đã công bố sự giác ngộ hoàn toàn như thật, tất c... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.7 — Kinh Các Tầm (Vitakkasutta) (*Vitakkasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.7:1.2` | *kāmavitakkaṁ, byāpādavitakkaṁ, vihiṁsāvitakkaṁ.* |  | dục tầm, sân tầm, hại tầm. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.8 — Kinh Suy Tư (Cintasutta) (*Cintasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.8:1.1` | *“Mā, bhikkhave, pāpakaṁ akusalaṁ cittaṁ cinteyyātha:* |  | “Này các Tỷ-kheo, chớ có suy tư tâm niệm ác, bất thiện: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.8:1.2` | *‘sassato loko’ti vā ‘asassato loko’ti vā, ‘antavā loko’ti vā ‘anantavā loko’ti vā, ‘taṁ jīva...* |  | ‘Thế giới là thường còn’, hay ‘Thế giới là không thường còn’, hay ‘Thế giới là hữu biên’, hay ‘Thế giới là vô biên’, hay ‘... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.9 — Kinh Lời Tranh Luận (Viggāhikakathāsutta) (*Viggāhikakathāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.9:1.2` | *‘na tvaṁ imaṁ dhammavinayaṁ ājānāsi, ahaṁ imaṁ dhammavinayaṁ ājānāmi. Kiṁ tvaṁ imaṁ dhammavi...* |  | ‘Ông không hiểu Pháp và Luật này, tôi hiểu Pháp và Luật này. Sao ông có thể hiểu Pháp và Luật này? Ông là người thực hành ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.10 — Kinh Lời Nói Tạp Nhạp (Tiracchānakathāsutta) (*Tiracchānakathāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.10:1.1` | *“Mā, bhikkhave, anekavihitaṁ tiracchānakathaṁ katheyyātha, seyyathidaṁ—* |  | “Này các Tỷ-kheo, chớ có nói đủ thứ lời nói tạp nhạp, tức là— | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.10:1.2` | *rājakathaṁ corakathaṁ mahāmattakathaṁ senākathaṁ, bhayakathaṁ yuddhakathaṁ, annakathaṁ pānak...* |  | chuyện vua chúa, chuyện trộm cướp, chuyện đại thần, chuyện quân đội, chuyện kinh hãi, chuyện chiến tranh, chuyện đồ ăn, ch... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.10:4.1` | *Samādhi paṭisallānā,* |  | Định và Thiền tịnh, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.11 — Kinh Chuyển Pháp Luân (*Dhammacakkappavattanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.11:0.3` | *Dhammacakkappavattanasutta* | Như Lai Thuyết (1) | Kinh Chuyển Pháp Luân | Bản HT. Thích Minh Châu dịch nhan đề theo truyền bản PTS (Tathāgatena vuttaṁ 1); bản gốc Mahāsaṅgīti (Bilara) đặt nhan đề kinh điển là Dhammacakkappavattanasutta (Kinh Chuyển Pháp Luân). |
| `sn56.11:1.1` | *Ekaṁ samayaṁ bhagavā bārāṇasiyaṁ viharati isipatane migadāye.* | Như vầy tôi nghe. Một thời Thế Tôn trú ở Bārānasī, tại Isipatana, chỗ Vườn Nai. | Một thời Thế Tôn trú ở Ba-la-nại, tại Isipatana, trong Vườn Nai. | Nguyên bản Mahāsaṅgīti mở đầu trực tiếp bằng 'Ekaṁ samayaṁ', không có 'Evaṁ me sutaṁ' (bản HTMC thêm vào). Đồng thời hiệu đính chính tả Pāli 'Bārāṇasī' (có dấu chấm dưới 'ṇ', bản HTMC ghi thiếu thành 'Bārānasī'). |
| `sn56.11:2.1` | *“Dveme, bhikkhave, antā pabbajitena na sevitabbā.* | Này các Tỷ-kheo, có hai cực đoan này, một người xuất gia không nên thực hành theo. | “Này các Tỷ-kheo, có hai cực đoan này người xuất gia không nên theo đuổi. | Hiệu đính 'sevitabbā' (√sev) thành 'theo đuổi' để bao quát tự nhiên cả cực đoan đắm say dục lạc lẫn khổ hạnh. |
| `sn56.11:2.3` | *Yo cāyaṁ kāmesu kāmasukhallikānuyogo hīno gammo pothujjaniko anariyo anatthasaṁhito, yo cāya...* | Một là đắm say trong các dục (kàmesu), hạ liệt, đê tiện, phàm phu, không xứng bậc Thánh, không liên hệ đến mục đích. Hai là tự hành khổ mình, khổ đau, không xứng bậc Thánh, không liên hệ đến mục đích. | Một là sự đắm say dục lạc trong các dục, vốn hạ liệt, thô tục, thuộc phàm phu, không xứng bậc Thánh, không liên hệ đến mục... | Dịch đủ 'kāmasukhallikānuyogo' (đắm say dục lạc) và '-anuyogo' trong 'attakilamathānuyogo' ('sự chuyên chú tự hành khổ', xóa lặp 'tự...mình'), hiệu đính 'gammo' = 'thô tục', bỏ chú thích sai dấu '(kàmesu)' khỏi chánh văn. |
| `sn56.11:2.4` | *Ete kho, bhikkhave, ubho ante anupagamma majjhimā paṭipadā tathāgatena abhisambuddhā cakkhuk...* | Tránh xa hai cực đoan này, này các Tỷ-kheo, là con đường Trung đạo do Như Lai chánh giác, tác thành mắt, tác thành trí, đưa đến an tịnh, thắng trí, giác ngộ, Niết-bàn. | Tránh xa cả hai cực đoan này, này các Tỷ-kheo, con đường Trung đạo do Như Lai đã chứng ngộ tác thành mắt, tác thành trí, đ... | Khôi phục sắc thái 'cả hai' của 'ubho', bỏ chữ 'là' thừa để khôi phục đúng cú pháp động từ chính 'saṁvattati', và dịch 'abhisambuddhā' (không có tiền tố sammā) thành 'đã chứng ngộ' (đồng bộ cho 3.1 và 3.4). |
| `sn56.11:3.3` | *sammādiṭṭhi sammāsaṅkappo sammāvācā sammākammanto sammāājīvo sammāvāyāmo sammāsati sammāsamā...* | chánh tri kiến, chánh tư duy, chánh ngữ, chánh nghiệp, chánh mạng, chánh tinh tấn, chánh niệm, chánh định. | chánh kiến, chánh tư duy, chánh ngữ, chánh nghiệp, chánh mạng, chánh tinh tấn, chánh niệm, chánh định. | Chuẩn hóa 'sammādiṭṭhi' thành 'chánh kiến' (cùng áp dụng ở sn56.11:4.10) theo Từ điển Khóa cứng, sát nghĩa 'diṭṭhi' = kiến. |
| `sn56.11:4.2` | *jātipi dukkhā, jarāpi dukkhā, byādhipi dukkho, maraṇampi dukkhaṁ, appiyehi sampayogo dukkho,...* | Sinh là khổ, già là khổ, bệnh là khổ, chết là khổ, sầu, bi, khổ, ưu, não là khổ, oán gặp nhau là khổ, ái biệt ly là khổ, cầu không được là khổ. Tóm lại, năm thủ uẩn là khổ. | Sinh là khổ, già là khổ, bệnh là khổ, chết là khổ, kết hợp với những gì không ưa thích là khổ, xa lìa những gì ưa thích là... | Bám sát nguyên bản Mahāsaṅgīti (không thêm 'sầu, bi, khổ, ưu, não là khổ') và dịch chuẩn số nhiều tổng quát 'appiyehi sampayogo / piyehi vippayogo' thành 'kết hợp với những gì không ưa thích / xa lìa những gì ưa thích'. |
| `sn56.11:4.4` | *yāyaṁ taṇhā ponobbhavikā nandirāgasahagatā tatratatrābhinandinī, seyyathidaṁ—* | Chính là ái này đưa đến tái sinh, câu hữu với hỷ và tham, tìm cầu hỷ lạc chỗ này chỗ kia. Tức là: | Chính là khát ái này đưa đến tái sinh, câu hữu với hỷ và tham, tìm thấy hoan hỷ chỗ này chỗ kia, tức là: | Dịch 'taṇhā' thành 'khát ái' và hiệu đính 'tatratatrābhinandinī' thành 'tìm thấy hoan hỷ chỗ này chỗ kia' (bỏ động từ 'tìm cầu' không có trong hình thái abhinandinī). |
| `sn56.11:4.7` | *yo tassāyeva taṇhāya asesavirāganirodho cāgo paṭinissaggo mutti anālayo.* | Chính là sự ly tham, đoạn diệt, không có dư tàn khát ái ấy, sự quăng bỏ, từ bỏ, giải thoát, không có chấp trước. | Đó là sự ly tham và đoạn diệt không dư tàn của chính khát ái ấy, sự xả bỏ, từ bỏ, giải thoát, không dính mắc. | Xóa lặp từ 'chính' bằng 'Đó là ... của chính khát ái ấy' và hiệu đính 'anālayo' thành 'không dính mắc' để tách biệt với 'upādāna' (chấp thủ). |
| `sn56.11:5.1` | *‘Idaṁ dukkhaṁ ariyasaccan’ti me, bhikkhave, pubbe ananussutesu dhammesu cakkhuṁ udapādi, ñāṇ...* | Đây là Thánh đế về Khổ, này các Tỷ-kheo, đối với các pháp từ trước Ta chưa từng được nghe, nhãn sinh, trí sinh, tuệ sinh, minh sinh, quang sinh. | ‘Đây là Thánh đế về Khổ’, này các Tỷ-kheo, nơi Ta, đối với các pháp từ trước chưa từng được nghe, nhãn sinh, trí sinh, tuệ... | Hiệu đính ngữ pháp đại từ 'me' (dữ cách/sở hữu cách gắn với động từ 'udapādi' = 'nơi Ta ... sinh'), không gắn 'Ta' vào tính từ bị động 'ananussutesu' (chưa từng được nghe truyền lại). Ngoài ra, ở các đoạn 5.3, 6.1, 6.3, 7.1, 7.3, 8.1, bản T1 dịch đầy đủ theo nguyên bản Mahāsaṅgīti (bản HTMC tỉnh lược). |
| `sn56.11:5.2` | *‘Taṁ kho panidaṁ dukkhaṁ ariyasaccaṁ pariññeyyan’ti me, bhikkhave, pubbe …pe… udapādi.* | Đây là Thánh đế về Khổ cần phải liễu tri, này các Tỷ-kheo… sinh. | ‘Và Thánh đế về Khổ ấy cần phải được liễu tri’, này các Tỷ-kheo, nơi Ta, đối với các pháp từ trước … quang sinh. | Khôi phục thể thụ động gerundive 'cần phải được liễu tri' (pariññeyyaṁ), đối xứng với 'đã được liễu tri' ở 5.3; áp dụng đồng bộ cho 6.2, 7.2, 8.2. |
| `sn56.11:9.1` | *Yāvakīvañca me, bhikkhave, imesu catūsu ariyasaccesu evaṁ tiparivaṭṭaṁ dvādasākāraṁ yathābhū...* | ...Ta không chứng tri đã chánh giác vô thượng Chánh Đẳng Giác. | Này các Tỷ-kheo, chừng nào đối với bốn Thánh đế này, tri kiến như thật với ba chuyển và mười hai hành tướng như vậy chưa h... | Hiệu đính cốt lõi động từ 'paccaññāsiṁ' (aorist 1sg của paṭijānāti = tự nhận, tuyên bố công khai). Bản HTMC dịch thành 'chứng tri' là nhầm nghĩa sang pajānāti/abhijānāti. Áp dụng tương tự tại sn56.11:10.1. |
| `sn56.11:10.1` | *Yato ca kho me, bhikkhave, imesu catūsu ariyasaccesu evaṁ tiparivaṭṭaṁ dvādasākāraṁ yathābhū...* | Và cho đến khi nào, này các Tỷ-kheo, trong bốn Thánh đến này… cho đến khi ấy… Ta mới chứng tri đã chánh giác vô thượng Chánh Đẳng Giác. | Và từ khi, này các Tỷ-kheo, đối với bốn Thánh đế này, tri kiến như thật với ba chuyển và mười hai hành tướng như vậy đã ho... | Sửa lỗi đánh máy 'Thánh đến' -> 'Thánh đế', hiệu đính 'yato ... atha' thành 'từ khi ... thì bấy giờ' chuẩn thì quá khứ aorist, và sửa 'paccaññāsiṁ' thành 'tuyên bố' (cùng áp dụng ở 9.1). |
| `sn56.11:10.3` | *‘akuppā me vimutti, ayamantimā jāti, natthi dāni punabbhavo’”ti.* | “Bất động là tâm giải thoát của Ta. Đây là đời sống cuối cùng, nay không còn tái sinh nữa”. | ‘Bất động là sự giải thoát của Ta; đây là đời sống cuối cùng; nay không còn tái sinh nữa.’” | Nguyên bản Mahāsaṅgīti (Bilara) chỉ ghi 'vimutti' (giải thoát), không có thành tố 'ceto-' ('cetovimutti' = tâm giải thoát như ở dị bản PTS/HTMC). T1 dịch sát gốc Mahāsaṅgīti và gắn cờ phân xử. |
| `sn56.11:10.5` | *Attamanā pañcavaggiyā bhikkhū bhagavato bhāsitaṁ abhinandunti.* | Chúng năm Tỷ-kheo hoan hỷ, tín thọ lời Phật dạy. | Nhóm năm vị Tỷ-kheo hoan hỷ, tán thán lời thuyết giảng của Thế Tôn. | Dịch chuẩn 'bhagavato' = 'của Thế Tôn' (không phải 'Phật') và 'attamanā ... abhinanduṁ' = 'hoan hỷ, tán thán' (bỏ yếu tố 'tín' không có trong gốc Pāli). |
| `sn56.11:11.1` | *Imasmiñca pana veyyākaraṇasmiṁ bhaññamāne āyasmato koṇḍaññassa virajaṁ vītamalaṁ dhammacakkh...* | Trong khi lời dạy này được tuyên bố, Tôn giả Koṇḍañño khởi lên pháp nhãn thanh tịnh, không cấu uế như sau: | Và trong khi bài thuyết giảng này đang được nói lên, Pháp nhãn không trần cấu, không uế nhiễm đã sinh khởi nơi Tôn giả Koṇ... | Chuẩn hóa 'Koṇḍañña', dịch sát 'bhaññamāne' = 'đang được nói lên' (tránh lặp 'thuyết'/'giảng') và khóa chuẩn 'Pháp nhãn không trần cấu, không uế nhiễm'. |
| `sn56.11:11.2` | *“yaṁ kiñci samudayadhammaṁ sabbaṁ taṁ nirodhadhamman”ti.* | “Phàm vật gì được tập khởi, tất cả pháp ấy cũng bị đoạn diệt”. | “Phàm pháp gì có bản chất tập khởi, tất cả pháp ấy đều có bản chất đoạn diệt.” | Hậu tố hợp từ '-dhamma' chỉ bản chất/pháp tính ('có bản chất tập khởi ... có bản chất đoạn diệt'), không phải thể bị động nhất thời ('được ... bị ...'). |
| `sn56.11:12.2` | *“etaṁ bhagavatā bārāṇasiyaṁ isipatane migadāye anuttaraṁ dhammacakkaṁ pavattitaṁ appaṭivatti...* | “Nay vô thượng Pháp luân này được Thế Tôn ở Ba-la-nại, chỗ chư Tiên đọa xứ, tại Vườn Nai, chuyển vận một Pháp luân chưa từng được ai chuyển vận, Sa-môn, Bà-la-môn, chư Thiên, Ma vương, Phạm thiên, hay bất cứ một ai ở đời”. | “Vô thượng Pháp luân này đã được Thế Tôn chuyển vận ở Ba-la-nại, tại Isipatana, trong Vườn Nai, không thể bị quay ngược lạ... | Hiệu đính cốt lõi 'appaṭivattiyaṁ' = 'không thể bị quay ngược lại', chuẩn hóa số ít 'devena' = 'vị Thiên', dùng địa danh quen thuộc 'Ba-la-nại' kết hợp 'Isipatana, Vườn Nai' (đồng bộ 12.4 và 12.11). |
| `sn56.11:12.3` | *Bhummānaṁ devānaṁ saddaṁ sutvā cātumahārājikā devā saddamanussāvesuṁ:* | Nghe tiếng của chư Thiên cõi đất, chư Thiên cõi Tứ Thiên vương lớn tiếng nói lên: / ... chư Thiên cõi trời Ba Mươi Ba ... Yàmà ... Tusità ... Hóa Lạc ... Tha Hóa Tự Tại ... | Nghe tiếng của chư Thiên cõi đất, chư Thiên cõi Tứ Thiên Vương cất tiếng loan báo: | Thống nhất 100% chuỗi 6 cõi trời Dục giới theo tên Hán-Việt quen thuộc và chuẩn mực (Tứ Thiên Vương, Đao Lợi, Dạ-ma, Đâu-suất, Hóa Lạc, Tha Hóa Tự Tại), sửa lỗi dấu sai 'Yàmà/Tusità' và bảo toàn nguyên văn Pāli ngay ở dòng song ngữ 1–1. |
| `sn56.11:12.6` | *yāmā devā …pe…* | chư Thiên Yàmà … chư Thiên Tusità … chư Thiên ở Phạm thiên giới lớn tiếng nói lên: | chư Thiên cõi Dạ-ma … | Sửa lỗi dấu phụ 'Yàmà', 'Tusità' thành chuẩn quốc tế 'Yāmā', 'Tusitā' (tại sn56.11:12.6–12.7); hiệu đính 'brahmakāyikā devā' thành 'chư Thiên Phạm chúng' (sn56.11:12.10) để phân biệt rạch ròi với 'brahmalokā' (Phạm thiên giới) ở sn56.11:13.1. |
| `sn56.11:14.3` | *Iti hidaṁ āyasmato koṇḍaññassa “aññāsikoṇḍañño” tveva nāmaṁ ahosīti.* | Như vậy Tôn giả Koṇḍañño được tên là Annàta Koṇḍañño (A-nhã Kiều-trần-như). | Như vậy, Tôn giả Koṇḍañña được mang tên là “Aññāsikoṇḍañña”. | Bám sát gốc Mahāsaṅgīti 'Aññāsi-' (nối mạch trực tiếp với động từ aññāsi ở 14.2), chuẩn hóa đuôi gốc từ '-a' ('Aññāsikoṇḍañña') đồng nhất với 'Tôn giả Koṇḍañña' và không chèn chú thích Hán-Việt trong chánh văn. |
| `sn56.11:14.4` | *Paṭhamaṁ.* | (không dịch) | Kinh thứ nhất. | Dịch đầy đủ dòng chỉ mục cuối bài theo quy tắc khóa cứng 1-1 Bilara. |

### SN 56.12 — Kinh Như Lai (Tathāgatasutta) (*Tathāgatasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.12:0.2` | *2. Dhammacakkappavattanavagga* |  | 2. Phẩm Chuyển Pháp Luân | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.12:0.3` | *Tathāgatasutta* |  | Kinh Như Lai (Tathāgatasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.12:1.1` | *“‘Idaṁ dukkhaṁ ariyasaccan’ti, bhikkhave, tathāgatānaṁ pubbe ananussutesu dhammesu cakkhuṁ u...* |  | “‘Đây là Thánh đế về Khổ’, này các Tỷ-kheo, nơi các Như Lai, đối với các pháp từ trước chưa từng được nghe, nhãn sinh, trí... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.12:2.2` | *‘Taṁ kho panidaṁ dukkhasamudayaṁ ariyasaccaṁ pahātabban’ti, bhikkhave, tathāgatānaṁ pubbe …p...* |  | ‘Và Thánh đế về Khổ tập ấy cần phải được đoạn tận’, này các Tỷ-kheo, nơi các Như Lai, đối với các pháp từ trước … quang sinh. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.12:4.4` | *Dutiyaṁ.* |  | Kinh thứ hai. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.13 — Kinh Các Uẩn (Khandhasutta) (*Khandhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.13:2.2` | *‘Pañcupādānakkhandhā’ tissa vacanīyaṁ, seyyathidaṁ—* |  | Nên trả lời là: ‘Năm thủ uẩn’, tức là— | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.13:3.2` | *Yāyaṁ taṇhā ponobbhavikā nandirāgasahagatā tatratatrābhinandinī, seyyathidaṁ—* |  | Chính là khát ái này đưa đến tái sinh, câu hữu với hỷ và tham, tìm thấy hoan hỷ chỗ này chỗ kia, tức là— | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.13:6.1` | *Tasmātiha, bhikkhave, ‘idaṁ dukkhan’ti yogo karaṇīyo …pe… ‘ayaṁ dukkhanirodhagāminī paṭipadā...* |  | Do vậy, này các Tỷ-kheo, cần phải nỗ lực chuyên tâm: ‘Đây là Khổ’ … cần phải nỗ lực chuyên tâm: ‘Đây là Con đường đưa đến ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.14 — Kinh Các Nội Xứ (Ajjhattikāyatanasutta) (*Ajjhattikāyatanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.14:2.4` | *Cakkhāyatanaṁ …pe… manāyatanaṁ—* |  | Nhãn xứ … ý xứ— | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.14:3.2` | *Yāyaṁ taṇhā ponobbhavikā nandirāgasahagatā tatratatrābhinandinī, seyyathidaṁ—kāmataṇhā, bhav...* |  | Chính là khát ái này đưa đến tái sinh, câu hữu với hỷ và tham, tìm thấy hoan hỷ chỗ này chỗ kia, tức là: dục ái, hữu ái, p... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.15 — Kinh Thọ Trì Thứ Nhất (Paṭhamadhāraṇasutta) (*Paṭhamadhāraṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.15:1.1` | *“Dhāretha no tumhe, bhikkhave, mayā cattāri ariyasaccāni desitānī”ti?* |  | “Này các Tỷ-kheo, các ông có thọ trì bốn Thánh đế do Ta thuyết giảng không?” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.16 — Kinh Thọ Trì Thứ Hai (Dutiyadhāraṇasutta) (*Dutiyadhāraṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.16:2.4` | *‘netaṁ dukkhaṁ paṭhamaṁ ariyasaccaṁ yaṁ samaṇena gotamena desitaṁ.* |  | ‘Điều được Sa-môn Gotama thuyết giảng không phải là Thánh đế thứ nhất về Khổ. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.17 — Kinh Vô Minh (Avijjāsutta) (*Avijjāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.17:1.1` | *Ekamantaṁ nisinno kho so bhikkhu bhagavantaṁ etadavoca:* |  | Ngồi xuống một bên, vị Tỷ-kheo ấy bạch Thế Tôn: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.19 — Kinh Giảng Giải (Saṅkāsanasutta) (*Saṅkāsanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.19:1.3` | *‘itipidaṁ dukkhaṁ ariyasaccan’ti;* |  | ‘như vậy đây cũng là Thánh đế về Khổ’; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.20 — Kinh Như Thật (Tathasutta) (*Tathasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.20:1.1` | *“Cattārimāni, bhikkhave, tathāni avitathāni anaññathāni.* |  | “Này các Tỷ-kheo, có bốn điều này là như thật, không sai thật, không đổi khác. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.20:3.4` | *vijjā saṅkāsanā tathāti.* |  | Minh, Giảng Giải, Như Thật. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.21 — Kinh Koṭigāma Thứ Nhất (Paṭhamakoṭigāmasutta) (*Paṭhamakoṭigāmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.21:0.3` | *Paṭhamakoṭigāmasutta* |  | Kinh Koṭigāma Thứ Nhất (Paṭhamakoṭigāmasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.21:1.1` | *Ekaṁ samayaṁ bhagavā vajjīsu viharati koṭigāme.* |  | Một thời Thế Tôn trú giữa dân chúng Vajjī, tại Koṭigāma. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.21:2.2` | *Dukkhassa, bhikkhave, ariyasaccassa ananubodhā appaṭivedhā evamidaṁ dīghamaddhānaṁ sandhāvit...* |  | Này các Tỷ-kheo, chính vì không giác ngộ, không thể nhập Thánh đế về Khổ mà cả Ta lẫn các ông đã phải luân chuyển, trôi lă... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.21:2.5` | *dukkhanirodhagāminiyā paṭipadāya ariyasaccassa ananubodhā appaṭivedhā evamidaṁ dīghamaddhāna...* |  | Chính vì không giác ngộ, không thể nhập Thánh đế về Con đường đưa đến Khổ diệt mà cả Ta lẫn các ông đã phải luân chuyển, t... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.21:2.6` | *Tayidaṁ, bhikkhave, dukkhaṁ ariyasaccaṁ anubuddhaṁ paṭividdhaṁ, dukkhasamudayaṁ ariyasaccaṁ ...* |  | Này các Tỷ-kheo, nay Thánh đế về Khổ ấy đã được giác ngộ, đã được thể nhập; Thánh đế về Khổ tập đã được giác ngộ, đã được ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.21:5.2` | *bhavanetti samūhatā;* |  | Dây dẫn hữu đã trừ sạch; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.22 — Kinh Koṭigāma Thứ Hai (Dutiyakoṭigāmasutta) (*Dutiyakoṭigāmasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.22:0.3` | *Dutiyakoṭigāmasutta* |  | Kinh Koṭigāma Thứ Hai (Dutiyakoṭigāmasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.22:2.2` | *te kho me, bhikkhave, samaṇā vā brāhmaṇā vā samaṇesu ceva samaṇasammatā brāhmaṇesu ca brāhma...* |  | này các Tỷ-kheo, những Sa-môn hay Bà-la-môn ấy được Ta công nhận là Sa-môn trong hàng Sa-môn và là Bà-la-môn trong hàng Bà... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.22:5.2` | *Dukkhūpasamagāminaṁ;* |  | Đưa đến sự an tịnh khổ đau; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.23 — Kinh Chánh Đẳng Giác (Sammāsambuddhasutta) (*Sammāsambuddhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.23:1.2` | *Cattārimāni, bhikkhave, ariyasaccāni.* |  | “Này các Tỷ-kheo, có bốn Thánh đế này. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.23:2.1` | *Tasmātiha, bhikkhave, ‘idaṁ dukkhan’ti yogo karaṇīyo …pe… ‘ayaṁ dukkhanirodhagāminī paṭipadā...* |  | Do vậy, này các Tỷ-kheo, cần phải nỗ lực: ‘Đây là Khổ’ … cần phải nỗ lực: ‘Đây là Con đường đưa đến Khổ diệt’.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.24 — Kinh Bậc A-la-hán (Arahantasutta) (*Arahantasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.24:2.4` | *abhisambujjhissanti …* |  | sẽ chánh giác … | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.24:2.5` | *abhisambujjhanti, sabbe te imāni cattāri ariyasaccāni yathābhūtaṁ abhisambujjhanti.* |  | đang chánh giác, tất cả các vị ấy đều như thật chánh giác bốn Thánh đế này. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.25 — Kinh Đoạn Tận Các Lậu Hoặc (Āsavakkhayasutta) (*Āsavakkhayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.25:1.3` | *‘Idaṁ dukkhan’ti, bhikkhave, jānato passato āsavānaṁ khayo hoti, ‘ayaṁ dukkhasamudayo’ti jān...* |  | Này các Tỷ-kheo, đối với người biết, người thấy ‘Đây là Khổ’ thì các lậu hoặc được đoạn tận; đối với người biết, người thấ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.26 — Kinh Bạn Hữu (Mittasutta) (*Mittasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.26:1.1` | *“Ye hi keci, bhikkhave, anukampeyyātha, ye ca sotabbaṁ maññeyyuṁ—mittā vā amaccā vā ñātī vā ...* |  | “Này các Tỷ-kheo, phàm những ai các ông có lòng bi mẫn, và những ai xem rằng nên lắng nghe các ông—dù là bạn hữu, thân hữu... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.27 — Kinh Như Thật (Tathasutta) (*Tathasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.27:1.4` | *imāni kho, bhikkhave, cattāri ariyasaccāni tathāni avitathāni anaññathāni;* |  | này các Tỷ-kheo, bốn Thánh đế này là như thật, không hư dối, không đổi khác; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.28 — Kinh Thế Giới (Lokasutta) (*Lokasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.28:1.4` | *Sadevake loke samārake sabrahmake sassamaṇabrāhmaṇiyā pajāya sadevamanussāya tathāgato ariyo;* |  | Trong thế giới với Thiên giới, Ma giới, Phạm thiên giới, cùng quần chúng Sa-môn, Bà-la-môn, chư Thiên và loài Người, Như L... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.29 — Kinh Cần Liễu Tri (Pariññeyyasutta) (*Pariññeyyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.29:0.3` | *Pariññeyyasutta* |  | Kinh Cần Liễu Tri (Pariññeyyasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.30 — Kinh Gavampati (Gavampatisutta) (*Gavampatisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.30:1.1` | *Ekaṁ samayaṁ sambahulā therā bhikkhū cetesu viharanti sahañcanike.* |  | Một thời, nhiều vị Tỷ-kheo trưởng lão trú giữa dân chúng Cetī, tại Sahañcanika. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.30:1.3` | *“yo nu kho, āvuso, dukkhaṁ passati dukkhasamudayampi so passati, dukkhanirodhampi passati, d...* |  | “Này chư Hiền, có phải ai thấy Khổ thì người ấy cũng thấy Khổ tập, cũng thấy Khổ diệt, cũng thấy Con đường đưa đến Khổ diệ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.30:2.1` | *Evaṁ vutte, āyasmā gavampati thero bhikkhū etadavoca:* |  | Khi được nói như vậy, Tôn giả Trưởng lão Gavampati nói với các vị Tỷ-kheo: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.30:3.1` | *Dve vajjī sammāsambuddho,* |  | Hai kinh Vajjī, Chánh Đẳng Giác, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.31 — Kinh Rừng Sīsapā (Sīsapāvanasutta) (*Sīsapāvanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.31:0.3` | *Sīsapāvanasutta* |  | Kinh Rừng Sīsapā (Sīsapāvanasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.31:1.2` | *Atha kho bhagavā parittāni sīsapāpaṇṇāni pāṇinā gahetvā bhikkhū āmantesi:* |  | Rồi Thế Tôn cầm một ít lá sīsapā trong tay, gọi bảo các Tỷ-kheo: | R1-09 ACCEPTED: thống nhất viết thường danh từ loài cây Pāli 'lá sīsapā' (áp dụng cả 1.5, 1.6); giữ viết hoa địa danh 'rừng Sīsapā' và tiêu đề. |
| `sn56.31:1.5` | *yāni vā mayā parittāni sīsapāpaṇṇāni pāṇinā gahitāni yadidaṁ upari sīsapāvane”ti?* |  | một ít lá sīsapā mà Ta đang cầm trong tay hay là những lá ở phía trên trong rừng Sīsapā?” | R1-08 MODIFIED & R1-09 ACCEPTED: diễn đạt tự nhiên 'ở phía trên trong rừng Sīsapā' (áp dụng cả 1.7, không thêm 'cây') và viết thường 'lá sīsapā'. |
| `sn56.31:1.8` | *“Evameva kho, bhikkhave, etadeva bahutaraṁ yaṁ vo mayā abhiññāya anakkhātaṁ.* |  | “Cũng vậy, này các Tỷ-kheo, những gì Ta đã thắng tri mà không tuyên thuyết cho các ông còn nhiều hơn hẳn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.32 — Kinh Lá Khadira (Khadirapattasutta) (*Khadirapattasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.32:0.3` | *Khadirapattasutta* |  | Kinh Lá Khadira (Khadirapattasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.32:2.2` | *‘ahaṁ khadirapattānaṁ vā saralapattānaṁ vā āmalakapattānaṁ vā puṭaṁ karitvā udakaṁ vā tālapa...* |  | ‘Ta sẽ dùng lá khadira, hay lá sarala, hay lá āmalaka làm thành cái túi đựng để mang nước hay lá thốt nốt về’— | R1-01 ACCEPTED & R1-03 MODIFIED (áp dụng cả 4.2): sửa 'puṭaṁ' từ 'cái giỏ đựng' thành 'cái túi đựng' và bỏ gạch nối cũ 'thốt-nốt' -> 'thốt nốt'; ghi chú khảo dị 'tālapakkaṁ' (R1-02) và thực vật học ở philological_notes. |
| `sn56.32:2.3` | *netaṁ ṭhānaṁ vijjati;* |  | sự tình ấy không thể xảy ra; | R1-04 ACCEPTED: bổ sung trợ từ khả năng 'thể' cho đối xứng với 4.3 ('sự tình ấy có thể xảy ra;') và đồng nhất toàn bài SN 56.32. |
| `sn56.32:4.2` | *‘ahaṁ padumapattānaṁ vā palāsapattānaṁ vā māluvapattānaṁ vā puṭaṁ karitvā udakaṁ vā tālapatt...* |  | ‘Ta sẽ dùng lá sen, hay lá palāsa, hay lá māluva làm thành cái túi đựng để mang nước hay lá thốt nốt về’— | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.33 — Kinh Cái Gậy (Daṇḍasutta) (*Daṇḍasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.33:1.1` | *“Seyyathāpi, bhikkhave, daṇḍo uparivehāsaṁ khitto sakimpi mūlena nipatati, sakimpi aggena ni...* |  | “Ví như, này các Tỷ-kheo, một cái gậy được ném lên không trung, có khi rơi xuống bằng gốc, có khi rơi xuống bằng ngọn; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.34 — Kinh Y Phục (Celasutta) (*Celasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.34:1.2` | *“Āditte, bhante, cele vā sīse vā, tasseva celassa vā sīsassa vā nibbāpanāya adhimatto chando...* |  | “Bạch Thế Tôn, khi y phục hay đầu đang bốc cháy, để dập tắt chính y phục hay đầu ấy, cần phải có ước muốn mạnh mẽ, tinh tấ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.34:2.1` | *“Ādittaṁ, bhikkhave, celaṁ vā sīsaṁ vā ajjhupekkhitvā amanasikaritvā anabhisametānaṁ catunna...* |  | “Này các Tỷ-kheo, thản nhiên bỏ qua và không tác ý đến y phục hay đầu đang bốc cháy ấy, cần phải có ước muốn mạnh mẽ, tinh... | R1-10 MODIFIED: bỏ 'hãy' và 'mà' để khôi phục cấu trúc phân từ tuyệt đối phụ thuộc 'karaṇīyaṁ', giữ 'thản nhiên' cho 'ajjhupekkhitvā' và khóa 'không tác ý' cho 'amanasikaritvā'. |

### SN 56.35 — Kinh Một Trăm Ngọn Giáo (Sattisatasutta) (*Sattisatasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.35:1.1` | *“Seyyathāpi, bhikkhave, puriso vassasatāyuko vassasatajīvī.* |  | “Ví như, này các Tỷ-kheo, có một người tuổi thọ một trăm năm, sống được một trăm năm. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.35:1.3` | *‘ehambho purisa, pubbaṇhasamayaṁ taṁ sattisatena hanissanti, majjhanhikasamayaṁ sattisatena ...* |  | ‘Này ông, hãy lại đây, buổi sáng họ sẽ đâm ông bằng một trăm ngọn giáo, buổi trưa họ sẽ đâm ông bằng một trăm ngọn giáo, b... | R1-11 ACCEPTED: khôi phục yếu tố 'ehi' ('hãy lại đây') trong 'ehambho purisa' và bỏ chữ 'từng' ở sn56.35:1.4 ('chưa được chứng ngộ'). |
| `sn56.35:2.1` | *Atthavasikena, bhikkhave, kulaputtena alaṁ upagantuṁ.* |  | Này các Tỷ-kheo, đối với một thiện nam tử biết nhắm đến lợi ích, điều ấy đáng để chấp nhận. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.35:2.4` | *pubbā koṭi nappaññāyati sattippahārānaṁ asippahārānaṁ usuppahārānaṁ pharasuppahārānaṁ.* |  | điểm khởi đầu không thể rõ biết đối với những nhát đâm bằng giáo, những nhát chém bằng kiếm, những phát trúng tên và những... | R1-05 ACCEPTED: bỏ trùng nghĩa 'khởi điểm ban đầu', sửa 'usuppahārānaṁ' -> 'những phát trúng tên' và 'pharasuppahārānaṁ' -> 'những nhát chặt bằng rìu'. |
| `sn56.35:2.6` | *Na kho panāhaṁ, bhikkhave, saha dukkhena, saha domanassena catunnaṁ ariyasaccānaṁ abhisamaya...* |  | Tuy nhiên, này các Tỷ-kheo, Ta không nói rằng sự chứng ngộ bốn Thánh đế đi cùng với khổ và ưu; | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.36 — Kinh Các Loài Hữu Tình (Pāṇasutta) (*Pāṇasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.36:0.3` | *Pāṇasutta* |  | Kinh Các Loài Hữu Tình (Pāṇasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.36:1.3` | *Sūlaṁ karitvā ye mahāsamudde mahantakā pāṇā te mahantakesu sūlesu āvuneyya, ye mahāsamudde m...* |  | Sau khi làm thành những chiếc cọc nhọn, người ấy đem các loài hữu tình lớn trong đại dương xiên lên những chiếc cọc nhọn l... | R1-12 ACCEPTED: sửa 'majjhimakā' từ 'bậc trung' thành 'cỡ vừa' và sửa sn56.36:2.1 từ 'đã cạn kiệt và dùng hết.' thành 'đã cạn kiệt và hết sạch.'. |

### SN 56.37 — Kinh Mặt Trời Thứ Nhất (Paṭhamasūriyasutta) (*Paṭhamasūriyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.37:1.1` | *“Sūriyassa, bhikkhave, udayato etaṁ pubbaṅgamaṁ etaṁ pubbanimittaṁ, yadidaṁ—aruṇuggaṁ.* |  | “Này các Tỷ-kheo, đây là điều đi trước, đây là tướng báo trước mặt trời mọc, tức là—rạng đông. | R1-13 ACCEPTED (áp dụng cả 1.2): đổi 'điềm đi trước' thành 'điều đi trước' để tách biệt rõ 'pubbaṅgamaṁ' với 'pubbanimittaṁ'. |
| `sn56.37:1.2` | *Evameva kho, bhikkhave, bhikkhuno catunnaṁ ariyasaccānaṁ yathābhūtaṁ abhisamayāya etaṁ pubba...* |  | Cũng vậy, này các Tỷ-kheo, đối với vị Tỷ-kheo, đây là điều đi trước, đây là tướng báo trước sự như thật chứng ngộ bốn Thán... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.38 — Kinh Mặt Trời Thứ Hai (Dutiyasūriyasutta) (*Dutiyasūriyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.38:1.3` | *Neva tāva rattindivā paññāyanti, na māsaddhamāsā paññāyanti, na utusaṁvaccharā paññāyanti.* |  | Chừng ấy không thể phân biệt đêm và ngày, không thể phân biệt tháng và nửa tháng, không thể phân biệt mùa và năm. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.39 — Kinh Cột Trụ Indakhīla (Indakhīlasutta) (*Indakhīlasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.39:1.3` | *‘ayaṁ nūna bhavaṁ jānaṁ jānāti, passaṁ passatī’ti.* |  | ‘Chắc hẳn vị tôn giả này thực sự biết, thực sự thấy.’ | R1-14 ACCEPTED (áp dụng cả 2.7, 3.3, 4.7): viết thường 'vị tôn giả này' cho 'bhavaṁ', tránh nhầm với kính xưng 'Tôn giả' (āyasmā). |
| `sn56.39:2.1` | *Seyyathāpi, bhikkhave, tūlapicu vā kappāsapicu vā lahuko vātūpādāno same bhūmibhāge nikkhitto.* |  | Ví như, này các Tỷ-kheo, một nhúm bông tūla hay nhúm bông kappāsa nhẹ bẫng, cuốn theo gió, nằm trên chỗ đất bằng. | R1-15 MODIFIED: đối xứng hóa 'tūlapicu / kappāsapicu' bằng tên Pāli và sửa 'nikkhitto' thành 'nằm trên chỗ đất bằng'. |
| `sn56.39:4.6` | *ayaṁ dukkhanirodhagāminī paṭipadā’ti yathābhūtaṁ pajānanti, te na aññassa samaṇassa vā brāhm...* |  | như thật rõ biết ‘Đây là Con đường đưa đến Khổ diệt’, họ không ngước nhìn mặt một vị Sa-môn hay Bà-la-môn khác mà nghĩ: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.40 — Kinh Kẻ Ham Tranh Luận (Vādatthikasutta) (*Vādatthikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.40:1.3` | *‘vādamassa āropessāmī’ti, taṁ vata sahadhammena saṅkampessati vā sampakampessati vā sampacāl...* |  | ‘Ta sẽ bẻ bác luận điểm của vị ấy’—việc người ấy có thể đúng pháp làm cho vị Tỷ-kheo kia rung động, lay chuyển hay chao đả... | R1-07 ACCEPTED (áp dụng cả 1.7, 2.7, 2.10): xóa liên từ 'mà' lặp sau 'dù', giữ nguyên logic phủ định và bảo toàn 13/13 dấu '—'. |
| `sn56.40:2.1` | *Seyyathāpi, bhikkhave, silāyūpo soḷasa kukkuko.* |  | Ví như, này các Tỷ-kheo, một cột đá dài mười sáu khuỷu tay. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.40:4.0` | *Tassuddānaṁ* |  | Kệ tóm tắt phẩm này: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.41 — Kinh Tư Duy Về Thế Gian (Lokacintāsutta) (*Lokacintāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.41:0.3` | *Lokacintāsutta* |  | Kinh Tư Duy Về Thế Gian (Lokacintāsutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.41:1.4` | *Addasā kho, bhikkhave, so puriso sumāgadhāya pokkharaṇiyā tīre caturaṅginiṁ senaṁ bhisamuḷāl...* |  | Thế rồi, này các Tỷ-kheo, khi ở trên bờ hồ sen Sumāgadhā, người ấy thấy một đạo quân bốn binh chủng đi vào trong củ và ngó... | R1-16 MODIFIED: khôi phục đủ 'bhisamuḷāla' thành 'củ và ngó sen' theo canonical_tm.json. |
| `sn56.41:1.5` | *Disvānassa etadahosi:* |  | Thấy vậy, người ấy nghĩ như sau: | R1-10 ACCEPTED: đồng bộ đại từ 'người ấy' và bỏ 'liền' theo 'Disvānassa etadahosi:'. |
| `sn56.41:1.6` | *‘ummattosmi nāmāhaṁ, vicetosmi nāmāhaṁ.* |  | ‘Ta thật đã hóa điên rồi, ta thật đã mất trí rồi! | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.41:2.7` | *Addasaṁ khvāhaṁ, bhante, sumāgadhāya pokkharaṇiyā tīre caturaṅginiṁ senaṁ bhisamuḷālaṁ pavis...* |  | Thưa quý vị, khi ở trên bờ hồ sen Sumāgadhā, tôi đã thấy một đạo quân bốn binh chủng đi vào trong củ và ngó sen. | R1-16 MODIFIED: khôi phục đủ 'bhisamuḷāla' thành 'củ và ngó sen' theo canonical_tm.json. |
| `sn56.41:3.2` | *Bhūtapubbaṁ, bhikkhave, devāsurasaṅgāmo samupabyūḷho ahosi.* |  | Thuở xưa, này các Tỷ-kheo, chư Thiên và các A-tu-la đã dàn trận giao chiến. | R1-17 ACCEPTED: diễn đạt mượt 'chư Thiên và các A-tu-la đã dàn trận giao chiến'. |
| `sn56.41:3.4` | *Parājitā ca kho, bhikkhave, asurā bhītā bhisamuḷālena asurapuraṁ pavisiṁsu devānaṁyeva mohay...* |  | Và này các Tỷ-kheo, các A-tu-la bị đánh bại, hoảng sợ, đã xuyên qua củ và ngó sen chạy vào thành A-tu-la, làm bối rối chín... | R1-01 ACCEPTED & R1-16 MODIFIED: sửa 'devānaṁyeva mohayamānā' -> 'làm bối rối chính chư Thiên' và 'bhisamuḷālena' -> 'củ và ngó sen' (bỏ 'để'). |
| `sn56.41:4.1` | *Tasmātiha, bhikkhave, mā lokacintaṁ cintetha:* |  | Do vậy, này các Tỷ-kheo, chớ suy tư về thế giới: | R1-08 ACCEPTED: bỏ 'ở đây,' để đồng bộ 'Tasmātiha, bhikkhave,' toàn lô và sn56_b04. |
| `sn56.41:4.2` | *‘sassato loko’ti vā ‘asassato loko’ti vā, ‘antavā loko’ti vā ‘anantavā loko’ti vā, ‘taṁ jīva...* |  | ‘Thế giới là thường còn’, hay ‘Thế giới là không thường còn’, hay ‘Thế giới là hữu biên’, hay ‘Thế giới là vô biên’, hay ‘... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.42 — Kinh Vực Thẳm (Papātasutta) (*Papātasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.42:1.3` | *“āyāma, bhikkhave, yena paṭibhānakūṭo tenupasaṅkamissāma divāvihārāyā”ti.* |  | “Này các Tỷ-kheo, chúng ta hãy đi đến đỉnh Paṭibhānakūṭa để nghỉ trưa.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.42:1.7` | *Disvāna bhagavantaṁ etadavoca:* |  | Trông thấy vậy, vị Tỷ-kheo ấy bạch Thế Tôn: | R1-03 ACCEPTED: đổi 'Tôn giả' -> 'vị Tỷ-kheo ấy' (MS không có 'āyasmā'). |
| `sn56.42:1.10` | *“Atthi kho, bhikkhu, imamhā papātā añño papāto mahantataro ca bhayānakataro cā”ti.* |  | “Này Tỷ-kheo, có vực thẳm khác lớn hơn và đáng sợ hơn vực thẳm này.” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.42:2.3` | *te jātisaṁvattanikesu saṅkhāresu abhiramanti, jarāsaṁvattanikesu saṅkhāresu abhiramanti, mar...* |  | họ vui thích trong các hành đưa đến sinh, vui thích trong các hành đưa đến già, vui thích trong các hành đưa đến chết, vui... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.42:2.5` | *Te jātisaṁvattanikepi saṅkhāre abhisaṅkharitvā jarāsaṁvattanikepi saṅkhāre abhisaṅkharitvā m...* |  | Họ, sau khi tạo tác các hành đưa đến sinh, tạo tác các hành đưa đến già, tạo tác các hành đưa đến chết, tạo tác các hành đ... | R1-04 ACCEPTED: bỏ 'cả' trong chuỗi phân từ tuyệt đối 'abhisaṅkharitvā'. |
| `sn56.42:3.4` | *Te jātisaṁvattanikepi saṅkhāre anabhisaṅkharitvā, jarāsaṁvattanikepi saṅkhāre anabhisaṅkhari...* |  | Họ, vì không tạo tác các hành đưa đến sinh, không tạo tác các hành đưa đến già, không tạo tác các hành đưa đến chết, không... | R1-04 ACCEPTED: bỏ 'cả' trong chuỗi phân từ tuyệt đối phủ định 'anabhisaṅkharitvā'. |

### SN 56.43 — Kinh Đại Nhiệt Não (Mahāpariḷāhasutta) (*Mahāpariḷāhasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.43:1.1` | *“Atthi, bhikkhave, mahāpariḷāho nāma nirayo.* |  | “Này các Tỷ-kheo, có một địa ngục tên là Đại Nhiệt Não (Mahāpariḷāha). | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.43:1.2` | *Tattha yaṁ kiñci cakkhunā rūpaṁ passati, aniṭṭharūpaññeva passati no iṭṭharūpaṁ; akantarūpañ...* |  | Tại đó, phàm thấy sắc gì bằng mắt, chỉ thấy sắc bất khả lạc, không phải khả lạc; chỉ thấy sắc bất khả ái, không phải khả á... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.43:1.3` | *Yaṁ kiñci sotena saddaṁ suṇāti …pe…* |  | Phàm nghe tiếng gì bằng tai … | R1-07 ACCEPTED: thống nhất ký hiệu lược '…pe…' -> '…' (bỏ '…v.v…'). |
| `sn56.43:1.4` | *yaṁ kiñci kāyena phoṭṭhabbaṁ phusati …pe…* |  | phàm tiếp xúc với xúc trần gì bằng thân … | R1-06 ACCEPTED & R1-07 ACCEPTED: hạ chữ 'phàm', đổi 'tiếp chạm xúc trần gì' -> 'tiếp xúc với xúc trần gì', và '…v.v…' -> '…'. |
| `sn56.43:2.2` | *“mahā vata so, bhante, pariḷāho, sumahā vata so, bhante, pariḷāho.* |  | “Bạch Thế Tôn, nhiệt não ấy thật lớn! Bạch Thế Tôn, nhiệt não ấy thật vô cùng lớn! | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.44 — Kinh Nhà Có Nóc Nhọn (Kūṭāgārasutta) (*Kūṭāgārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.44:1.2` | *‘ahaṁ dukkhaṁ ariyasaccaṁ yathābhūtaṁ anabhisamecca …pe… dukkhanirodhagāminiṁ paṭipadaṁ ariy...* |  | ‘Không như thật chứng ngộ Thánh đế về Khổ … không như thật chứng ngộ Thánh đế về Con đường đưa đến Khổ diệt, ta sẽ chân ch... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.44:2.2` | *‘ahaṁ kūṭāgārassa heṭṭhimaṁ gharaṁ akaritvā uparimaṁ gharaṁ āropessāmī’ti—* |  | ‘Không làm tầng dưới của ngôi nhà có nóc nhọn, ta sẽ dựng tầng trên lên’— | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.45 — Kinh Sợi Lông (Vālasutta) (*Vālasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.45:0.3` | *Vālasutta* |  | Kinh Sợi Lông (Vālasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.45:1.2` | *Atha kho āyasmā ānando pubbaṇhasamayaṁ nivāsetvā pattacīvaramādāya vesāliṁ piṇḍāya pāvisi.* |  | Rồi Tôn giả Ānanda vào buổi sáng mặc nội y, cầm bát và y, đi vào thành Tỳ-xá-ly khất thực. | R1-11 ACCEPTED: đổi 'đắp y, cầm bát và y' -> 'mặc nội y, cầm bát và y'. |
| `sn56.45:1.4` | *Disvānassa etadahosi:* |  | Thấy vậy, Tôn giả liền nghĩ như sau: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.45:1.6` | *yatra hi nāma dūratova sukhumena tāḷacchiggaḷena asanaṁ atipātessanti poṅkhānupoṅkhaṁ avirād...* |  | Thật đáng kinh ngạc khi từ xa họ có thể bắn mũi tên xuyên qua một lỗ khóa nhỏ, đuôi tên này nối tiếp đuôi tên kia, không s... | R1-12 ACCEPTED: đổi 'Vì rằng' -> 'Thật đáng kinh ngạc khi' theo sắc thái 'yatra hi nāma'. |
| `sn56.45:2.1` | *Atha kho āyasmā ānando vesāliṁ piṇḍāya caritvā pacchābhattaṁ piṇḍapātapaṭikkanto yena bhagav...* |  | Rồi Tôn giả Ānanda sau khi khất thực ở Tỳ-xá-ly, dùng bữa xong, từ buổi khất thực trở về, đi đến chỗ Thế Tôn; sau khi đến,... | R1-02 ACCEPTED: sửa 'trên đường khất thực trở về' -> 'từ buổi khất thực trở về' ('paṭikkanto'). |
| `sn56.45:2.2` | *“idhāhaṁ, bhante, pubbaṇhasamayaṁ nivāsetvā pattacīvaramādāya vesāliṁ piṇḍāya pāvisiṁ.* |  | “Bạch Thế Tôn, ở đây vào buổi sáng, con mặc nội y, cầm bát và y, đi vào thành Tỳ-xá-ly khất thực. | R1-11 ACCEPTED: đổi 'đắp y, cầm bát và y' -> 'mặc nội y, cầm bát và y'. |
| `sn56.45:2.6` | *yatra hi nāma dūratova sukhumena tāḷacchiggaḷena asanaṁ atipātessanti poṅkhānupoṅkhaṁ avirād...* |  | Thật đáng kinh ngạc khi từ xa họ có thể bắn mũi tên xuyên qua một lỗ khóa nhỏ, đuôi tên này nối tiếp đuôi tên kia, không s... | R1-12 ACCEPTED: đổi 'Vì rằng' -> 'Thật đáng kinh ngạc khi' theo sắc thái 'yatra hi nāma'. |
| `sn56.45:3.2` | *katamaṁ nu kho dukkarataraṁ vā durabhisambhavataraṁ vā—* |  | Việc nào khó làm hơn hay khó thực hiện hơn— | R1-05 ACCEPTED: viết hoa 'Việc nào' sau dấu chấm hỏi ở 3.1. |
| `sn56.45:3.3` | *yo dūratova sukhumena tāḷacchiggaḷena asanaṁ atipāteyya poṅkhānupoṅkhaṁ avirādhitaṁ, yo vā s...* |  | người từ xa bắn mũi tên xuyên qua một lỗ khóa nhỏ, đuôi tên này nối tiếp đuôi tên kia, không sai trượt, hay người lấy đầu ... | R1-13 MODIFIED: cụ thể hóa 'vālassa' -> 'sợi lông đuôi', giữ khóa 'chẻ làm bảy phần'. |
| `sn56.45:3.4` | *“Etadeva, bhante, dukkaratarañceva durabhisambhavatarañca yo vā sattadhā bhinnassa vālassa k...* |  | “Bạch Thế Tôn, chính việc này khó làm hơn và khó thực hiện hơn: người lấy đầu này đâm xuyên qua đầu kia của một sợi lông đ... | R1-13 MODIFIED: cụ thể hóa 'vālassa' -> 'sợi lông đuôi', giữ khóa 'chẻ làm bảy phần'. |
| `sn56.45:3.5` | *“Atha kho, ānanda, duppaṭivijjhataraṁ paṭivijjhanti, ye ‘idaṁ dukkhan’ti yathābhūtaṁ paṭivij...* |  | “Thế nhưng, này Ānanda, những vị như thật xuyên thấu ‘Đây là Khổ’ … như thật xuyên thấu ‘Đây là Con đường đưa đến Khổ diệt... | R1-14 ACCEPTED: tinh chỉnh 'đâm xuyên qua / khó đâm xuyên' -> 'xuyên thấu / khó xuyên thấu'. |

### SN 56.46 — Kinh Hắc Ám (Andhakārasutta) (*Andhakārasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.46:1.1` | *“Atthi, bhikkhave, lokantarikā aghā asaṁvutā andhakārā andhakāratimisā, yatthamimesaṁ candim...* |  | “Này các Tỷ-kheo, có những khoảng giữa các thế giới trống rỗng, không che chắn, tối tăm, hắc ám mù mịt, nơi mà ánh sáng củ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.46:3.1` | *“Katamo pana, bhante, etamhā andhakārā añño andhakāro mahantataro ca bhayānakataro cā”ti?* |  | “Nhưng bạch Thế Tôn, sự hắc ám nào khác còn to lớn hơn và đáng sợ hãi hơn sự hắc ám ấy?” | R1-02 ACCEPTED: nhất quán trật tự từ ‘sự hắc ám nào khác’ với câu hỏi sn56.46:2.3. |
| `sn56.46:3.2` | *“Ye hi keci, bhikkhu, samaṇā vā brāhmaṇā vā ‘idaṁ dukkhan’ti yathābhūtaṁ nappajānanti …pe… ‘...* |  | “Này Tỷ-kheo, phàm có những Sa-môn hay Bà-la-môn nào không như thật rõ biết ‘Đây là Khổ’ … không như thật rõ biết ‘Đây là ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.46:3.4` | *abhiratā …pe… abhisaṅkharonti …pe…* |  | vì ưa thích … họ tạo tác … | R1-03 MODIFIED: đồng bộ đối xứng phân từ ‘abhiratā’ với ‘anabhiratā’ ở sn56.46:4.3 (khớp nhịp sn56.42–43). |
| `sn56.46:3.5` | *abhisaṅkharitvā jātandhakārampi papatanti, jarandhakārampi papatanti, maraṇandhakārampi papa...* |  | sau khi tạo tác, họ rơi vào sự hắc ám của sinh, rơi vào sự hắc ám của già, rơi vào sự hắc ám của chết, rơi vào sự hắc ám c... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.46:4.3` | *anabhiratā …pe… nābhisaṅkharonti …pe…* |  | vì không ưa thích … họ không tạo tác … | R1-03 MODIFIED: đồng bộ đối xứng ‘vì không ưa thích …’ với ‘vì ưa thích …’ ở sn56.46:3.4. |

### SN 56.47 — Kinh Chiếc Ách Một Lỗ Thứ Nhất (Paṭhamachiggaḷayugasutta) (*Paṭhamachiggaḷayugasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.47:0.3` | *Paṭhamachiggaḷayugasutta* |  | Kinh Chiếc Ách Một Lỗ Thứ Nhất (Paṭhamachiggaḷayugasutta) | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.47:1.1` | *“Seyyathāpi, bhikkhave, puriso mahāsamudde ekacchiggaḷaṁ yugaṁ pakkhipeyya. Tatrāpissa kāṇo ...* |  | “Ví như, này các Tỷ-kheo, có một người ném một chiếc ách có một lỗ xuống đại dương. Tại đó lại có một con rùa mù một mắt. ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.47:2.1` | *“Khippataraṁ kho so, bhikkhave, kāṇo kacchapo vassasatassa vassasatassa accayena sakiṁ sakiṁ...* |  | “Này các Tỷ-kheo, con rùa mù một mắt ấy, cứ sau mỗi một trăm năm lại nổi lên một lần, có thể đưa cổ vào chiếc ách có một l... | R1-01 MODIFIED & G1-W01 ACCEPTED: khôi phục phủ định nhấn mạnh ‘na tveva’ (‘không hề’), phục hồi ‘bhikkhave’ thứ hai, đặt ‘nói’ đúng vế sau, bỏ chữ ‘trở lại’ thêm ngoài gốc và xóa cảnh báo mềm NEGATION_REVIEW. |
| `sn56.47:3.2` | *Na hettha, bhikkhave, atthi dhammacariyā, samacariyā, kusalakiriyā, puññakiriyā.* |  | Vì tại đó, này các Tỷ-kheo, không có pháp hành, hạnh an tịnh, làm việc thiện, làm việc phước. | R1-04 MODIFIED: dịch ‘samacariyā’ là ‘hạnh an tịnh’ (khớp dict_lookup và canonical_tm), phân biệt gốc ‘sama’ với tiền tố ‘sammā-’. |

### SN 56.48 — Kinh Chiếc Ách Một Lỗ Thứ Hai (Dutiyachiggaḷayugasutta) (*Dutiyachiggaḷayugasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.48:1.7` | *“Adhiccamidaṁ, bhante, yaṁ so kāṇo kacchapo vassasatassa vassasatassa accayena sakiṁ sakiṁ u...* |  | “Thật là điều hiếm có thay, bạch Thế Tôn, việc con rùa mù một mắt ấy, cứ sau mỗi một trăm năm lại nổi lên một lần, có thể ... | R1-05 ACCEPTED: bỏ lặp nghĩa ‘hy hữu hiếm có’, dùng ‘hiếm có thay’ cho ‘adhiccamidaṁ’. |
| `sn56.48:2.1` | *“Evaṁ adhiccamidaṁ, bhikkhave, yaṁ manussattaṁ labhati.* |  | “Cũng hiếm có như vậy, này các Tỷ-kheo, là việc được làm người. | R1-05 ACCEPTED: đồng bộ ‘evaṁ adhiccamidaṁ’ với sn56.48:1.7. |
| `sn56.48:2.2` | *Evaṁ adhiccamidaṁ, bhikkhave, yaṁ tathāgato loke uppajjati arahaṁ sammāsambuddho.* |  | Cũng hiếm có như vậy, này các Tỷ-kheo, là việc Như Lai, bậc A-la-hán, bậc Chánh Đẳng Giác xuất hiện ở đời. | R1-05 ACCEPTED: đồng bộ ‘evaṁ adhiccamidaṁ’ với sn56.48:1.7. |
| `sn56.48:2.3` | *Evaṁ adhiccamidaṁ, bhikkhave, yaṁ tathāgatappavedito dhammavinayo loke dibbati.* |  | Cũng hiếm có như vậy, này các Tỷ-kheo, là việc Pháp và Luật do Như Lai tuyên thuyết tỏa sáng trên đời. | R1-05 ACCEPTED: đồng bộ ‘evaṁ adhiccamidaṁ’ với sn56.48:1.7. |
| `sn56.48:2.4` | *Tassidaṁ, bhikkhave, manussattaṁ laddhaṁ, tathāgato loke uppanno arahaṁ sammāsambuddho, tath...* |  | Và nay, này các Tỷ-kheo, đối với các ông, kiếp người này đã đạt được, Như Lai, bậc A-la-hán, bậc Chánh Đẳng Giác đã xuất h... | R1-06 MODIFIED: hiển thị lực quy chiếu của ‘tassidaṁ’ (‘đối với các ông, kiếp người này’) thay vì lệch sang nhân quả ‘vì thế’, đồng thời đổi ‘và Pháp và Luật’ thành ‘cùng Pháp và Luật’. |

### SN 56.49 — Kinh Núi Chúa Sineru Thứ Nhất (Paṭhamasinerupabbatarājasutta) (*Paṭhamasinerupabbatarājasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.49:1.1` | *“Seyyathāpi, bhikkhave, puriso sinerussa pabbatarājassa satta muggamattiyo pāsāṇasakkharā up...* |  | “Này các Tỷ-kheo, ví như có người đặt bảy hòn sỏi cỡ bằng hạt đậu xanh trên núi chúa Sineru. | R1-07 ACCEPTED: đồng bộ ‘pabbatarāja’ sang ‘núi chúa Sineru’ theo tiêu đề khóa cứng config.py (0.3). |
| `sn56.49:1.3` | *katamaṁ nu kho bahutaraṁ—yā vā satta muggamattiyo pāsāṇasakkharā upanikkhittā, yo vā sinerup...* |  | Cái nào nhiều hơn—bảy hòn sỏi cỡ bằng hạt đậu xanh được đặt lên ấy, hay là núi chúa Sineru?” | R1-07 ACCEPTED: đồng bộ ‘núi chúa Sineru’. |
| `sn56.49:1.4` | *“Etadeva, bhante, bahutaraṁ, yadidaṁ—sinerupabbatarājā;* |  | “Cái này nhiều hơn hẳn, bạch Thế Tôn—chính là núi chúa Sineru; | R1-07 & R1-13 ACCEPTED: đồng bộ ‘núi chúa Sineru’ và dời dấu ‘—’ cho tự nhiên nhịp tiếng Việt, giữ nguyên mật độ 1-1 theo MS. |
| `sn56.49:1.6` | *Saṅkhampi na upenti, upanidhampi na upenti, kalabhāgampi na upenti sinerupabbatarājānaṁ upan...* |  | Khi đem so sánh với núi chúa Sineru, bảy hòn sỏi cỡ bằng hạt đậu xanh được đặt lên không thể tính đến, không thể so sánh, ... | R1-07 ACCEPTED: đồng bộ ‘núi chúa Sineru’. |
| `sn56.49:1.7` | *“Evameva kho, bhikkhave, ariyasāvakassa diṭṭhisampannassa puggalassa abhisametāvino etadeva ...* |  | “Cũng vậy, này các Tỷ-kheo, đối với vị Thánh đệ tử, người thành tựu kiến, đã hiện quán, phần khổ này nhiều hơn hẳn, chính ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.49:1.9` | *yo ‘idaṁ dukkhan’ti yathābhūtaṁ pajānāti …pe… ‘ayaṁ dukkhanirodhagāminī paṭipadā’ti yathābhū...* |  | vị ấy là người như thật rõ biết ‘Đây là Khổ’ … như thật rõ biết ‘Đây là Con đường đưa đến Khổ diệt’. | R1-08 MODIFIED: thêm chủ ngữ ‘vị ấy’ làm rõ quy chiếu của ‘yo’ về vị Thánh đệ tử ở 1.7, không thêm dấu ‘—’ ngoài nguyên bản MS. |

### SN 56.50 — Kinh Núi Chúa Sineru Thứ Hai (Dutiyasinerupabbatarājasutta) (*Dutiyasinerupabbatarājasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.50:1.1` | *“Seyyathāpi, bhikkhave, sinerupabbatarājāyaṁ parikkhayaṁ pariyādānaṁ gaccheyya, ṭhapetvā sat...* |  | “Ví như, này các Tỷ-kheo, núi chúa Sineru này đi đến đoạn tận, đi đến tiêu mòn, chỉ chừa lại bảy hòn sỏi cỡ bằng hạt đậu x... | R1-09 ACCEPTED: đồng bộ ‘núi chúa Sineru’ theo tiêu đề khóa cứng config.py (0.3) và SN 56.49. |
| `sn56.50:1.3` | *katamaṁ nu kho bahutaraṁ—yaṁ vā sinerussa pabbatarājassa parikkhīṇaṁ pariyādinnaṁ, yā vā sat...* |  | Cái nào nhiều hơn—phần của núi chúa Sineru đã bị đoạn tận, đã bị tiêu mòn, hay là bảy hòn sỏi cỡ bằng hạt đậu xanh còn lại?” | R1-09 ACCEPTED: đồng bộ ‘núi chúa Sineru’. |
| `sn56.50:1.4` | *“Etadeva, bhante, bahutaraṁ sinerussa pabbatarājassa yadidaṁ parikkhīṇaṁ pariyādinnaṁ;* |  | “Cái này nhiều hơn hẳn, bạch Thế Tôn, tức là phần của núi chúa Sineru đã bị đoạn tận, đã bị tiêu mòn; | R1-09 ACCEPTED: đồng bộ ‘núi chúa Sineru’. |
| `sn56.50:1.6` | *Saṅkhampi na upenti, upanidhampi na upenti, kalabhāgampi na upenti sinerussa pabbatarājassa ...* |  | Khi đem so sánh với phần của núi chúa Sineru đã bị đoạn tận, đã bị tiêu mòn, bảy hòn sỏi cỡ bằng hạt đậu xanh còn lại khôn... | R1-09 ACCEPTED: đồng bộ ‘núi chúa Sineru’. |
| `sn56.50:1.9` | *yo ‘idaṁ dukkhan’ti yathābhūtaṁ pajānāti …pe… ‘ayaṁ dukkhanirodhagāminī paṭipadā’ti yathābhū...* |  | vị ấy là người như thật rõ biết ‘Đây là Khổ’ … như thật rõ biết ‘Đây là Con đường đưa đến Khổ diệt’. | R1-10 MODIFIED: thêm chủ ngữ ‘vị ấy’ làm rõ quy chiếu của ‘yo’ về vị Thánh đệ tử ở 1.7, đồng bộ SN 56.49:1.9 và không thêm dấu ‘—’ ngoài MS. |
| `sn56.50:3.0` | *Tassuddānaṁ* |  | Kệ tóm tắt phẩm này: | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.51 — Kinh Đầu Móng Tay (Nakhasikhāsutta) (*Nakhasikhāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.51:0.2` | *6. Abhisamayavagga* |  | 6. Phẩm Hiện Quán | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.51:1.4` | *“Etadeva, bhante, bahutaraṁ yadidaṁ—mahāpathavī; appamattakāyaṁ bhagavatā paritto nakhasikhā...* |  | “Bạch Thế Tôn, chính cái này nhiều hơn, tức là—quả đất lớn; chút bụi đất nhỏ này do Thế Tôn đặt lên đầu móng tay thật hết ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.51:1.5` | *Saṅkhampi na upeti, upanidhampi na upeti, kalabhāgampi na upeti mahāpathaviṁ upanidhāya bhag...* |  | Đem so với quả đất lớn, chút bụi đất nhỏ do Thế Tôn đặt lên đầu móng tay không đạt đến sự tính đếm, không đạt đến sự so sá... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.51:1.6` | *“Evameva kho, bhikkhave, ariyasāvakassa diṭṭhisampannassa puggalassa abhisametāvino etadeva ...* |  | “Cũng vậy, này các Tỷ-kheo, đối với vị Thánh đệ tử là người thành tựu kiến, đã hiện quán, chính nỗi khổ này là nhiều hơn, ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.51:1.7` | *Saṅkhampi na upeti, upanidhampi na upeti, kalabhāgampi na upeti purimaṁ dukkhakkhandhaṁ pari...* |  | Đem so với khối khổ trước kia đã cạn kiệt, tiêu tận, phần còn lại ấy, tức là tối đa bảy lần tái sinh, không đạt đến sự tín... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.52 — Kinh Hồ Sen (Pokkharaṇīsutta) (*Pokkharaṇīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.52:0.3` | *Pokkharaṇīsutta* |  | Kinh Hồ Sen (Pokkharaṇīsutta) | R1-01 ACCEPTED: thống nhất tiêu đề 'Kinh Hồ Sen' khớp với 'hồ sen' trong thân bài (sn56.52:1.1, 1.4, 1.5, 1.6), kệ uddāna ('Hồ Sen' tại sn56.60:3.1) và canonical_tm.json. Báo điều phối viên đồng bộ config.py. |
| `sn56.52:1.1` | *“Seyyathāpi, bhikkhave, pokkharaṇī paññāsayojanāni āyāmena, paññāsayojanāni vitthārena, paññ...* |  | “Này các Tỷ-kheo, ví như có một hồ sen dài năm mươi do-tuần, rộng năm mươi do-tuần, sâu năm mươi do-tuần, đầy nước ngang b... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.53 — Kinh Nước Hợp Dòng Thứ Nhất (Paṭhamasambhejjasutta) (*Paṭhamasambhejjasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.53:1.2` | *gaṅgā, yamunā, aciravatī, sarabhū, mahī, tato puriso dve vā tīṇi vā udakaphusitāni uddhareyya.* |  | sông Gaṅgā, sông Yamunā, sông Aciravatī, sông Sarabhū, sông Mahī, từ đó có người lấy lên hai hay ba giọt nước. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.55 — Kinh Quả Đất Thứ Nhất (Paṭhamamahāpathavīsutta) (*Paṭhamamahāpathavīsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.55:1.1` | *“Seyyathāpi, bhikkhave, puriso mahāpathaviyā satta kolaṭṭhimattiyo guḷikā upanikkhipeyya.* |  | “Này các Tỷ-kheo, ví như có người đặt bảy viên đất tròn cỡ bằng hạt táo trên quả đất lớn. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.57 — Kinh Đại Dương Thứ Nhất (Paṭhamamahāsamuddasutta) (*Paṭhamamahāsamuddasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.57:1.1` | *“Seyyathāpi, bhikkhave, puriso mahāsamuddato dve vā tīṇi vā udakaphusitāni uddharitāni.* |  | “Này các Tỷ-kheo, ví như có người lấy lên hai hay ba giọt nước từ đại dương. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.59 — Kinh Ví Dụ Núi Thứ Nhất (Paṭhamapabbatūpamasutta) (*Paṭhamapabbatūpamasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.59:1.1` | *“Seyyathāpi, bhikkhave, puriso himavato pabbatarājassa satta sāsapamattiyo pāsāṇasakkharā up...* |  | “Này các Tỷ-kheo, ví như có người đặt bảy hòn sỏi cỡ bằng hạt cải trên vua núi Himavanta. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.60 — Kinh Ví Dụ Núi Thứ Hai (Dutiyapabbatūpamasutta) (*Dutiyapabbatūpamasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.60:3.1` | *Nakhasikhā pokkharaṇī,* |  | Đầu Móng Tay, Hồ Sen, | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.61 — Kinh Ngoài Loài Người (Aññatrasutta) (*Aññatrasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.61:0.1` | *Saṁyutta Nikāya 56.61* |  | Tương Ưng Bộ 56.61 | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.61:0.2` | *7. Paṭhamaāmakadhaññapeyyālavagga* |  | 7. Phẩm Lược Thuyết Ngũ Cốc Sống Thứ Nhất | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.61:0.3` | *Aññatrasutta* |  | Kinh Ngoài Loài Người (Aññatrasutta) | R1-01 ACCEPTED: 'aññatra' là bất biến từ chỉ nơi chốn/ngoại trừ (elsewhere / apart from), không phải 'aññatara' (người khác); đồng bộ với sn56.61:2.1 ('ngoài loài người') và EN Sujato ('Not Human'). Cần đồng bộ config.py. |
| `sn56.61:1.4` | *“Etadeva, bhante, bahutaraṁ, yadidaṁ—mahāpathavī; appamattakāyaṁ bhagavatā paritto nakhasikh...* |  | “Bạch Thế Tôn, cái này là nhiều hơn—tức là quả đất lớn này; còn rất ít ỏi là chút bụi đất nhỏ này mà Thế Tôn đã đặt lên đầ... | R1-06 ACCEPTED (áp dụng cả sn56.62:1.4): khôi phục đại từ chỉ định 'ayaṁ' ('này') trong 'appamattakāyaṁ', nhất quán với 1.3. |
| `sn56.61:1.5` | *Saṅkhampi na upeti, upanidhampi na upeti, kalabhāgampi na upeti mahāpathaviṁ upanidhāya bhag...* |  | Đem so sánh với quả đất lớn, chút bụi đất nhỏ mà Thế Tôn đã đặt lên đầu móng tay không thể tính vào số đếm, không thể đem ... | R1-07 ACCEPTED (áp dụng cả sn56.62:1.5): đổi 'không đáng' thành 'không thể' để sát nghĩa động từ gốc 'na upeti' và bỏ sắc thái đánh giá giá trị. |
| `sn56.61:2.1` | *“Evameva kho, bhikkhave, appamattakā te sattā ye manussesu paccājāyanti; atha kho eteva bahu...* |  | “Cũng vậy, này các Tỷ-kheo, rất ít ỏi là những chúng sinh tái sinh làm người; còn nhiều hơn là những chúng sinh tái sinh n... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.61:2.5` | *Dukkhassa ariyasaccassa …pe… dukkhanirodhagāminiyā paṭipadāya ariyasaccassa.* |  | Thánh đế về Khổ … Thánh đế về Con đường đưa đến Khổ diệt. | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.62 — Kinh Biên Địa (Paccantasutta) (*Paccantasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.62:2.1` | *“Evameva kho, bhikkhave, appamattakā te sattā ye majjhimesu janapadesu paccājāyanti; atha kh...* |  | “Cũng vậy, này các Tỷ-kheo, rất ít ỏi là những chúng sinh tái sinh tại các quốc độ trung ương; còn nhiều hơn là những chún... | R1-05 ACCEPTED (áp dụng cho cả 20 đoạn cuối kinh lược thuyết: sn56.62:2.1, sn56.63:1.1–sn56.70:1.1, sn56.71:1.2, sn56.72:1.1–sn56.80:1.1, sn56.81:1.2): bỏ dấu chấm thừa sau dấu ba chấm (' ….”' -> ' …”'), thống nhất với sn56.81:1.1 ('…') và các lô đã chốt (sn12_b02, sn12_b23). |

### SN 56.63 — Kinh Trí Tuệ (Paññāsutta) (*Paññāsutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.63:1.1` | *… “Evameva kho, bhikkhave, appakā te sattā ye pana ariyena paññācakkhunā samannāgatā; atha k...* |  | … “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh thành tựu tuệ nhãn của bậc Thánh; còn nhiều hơn là những chúng sin... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.64 — Kinh Rượu Men Rượu Nấu (Surāmerayasutta) (*Surāmerayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.64:1.1` | *… “Evameva kho, bhikkhave, appakā te sattā ye surāmerayamajjappamādaṭṭhānā paṭiviratā; atha ...* |  | … “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh từ bỏ rượu men, rượu nấu và các chất say là nhân gây phóng dật; cò... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.65 — Kinh Sinh Ở Nước (Odakasutta) (*Odakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.65:1.1` | *… “Evameva kho, bhikkhave, appakā te sattā ye thalajā; atha kho eteva bahutarā sattā ye udak...* |  | … “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh sinh trên đất liền; còn nhiều hơn là những chúng sinh sinh ở trong... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.66 — Kinh Hiếu Kính Mẹ (Matteyyasutta) (*Matteyyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.66:1.1` | *… “Evameva kho, bhikkhave, appakā te sattā ye matteyyā; atha kho eteva bahutarā sattā ye ama...* |  | … “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh hiếu kính mẹ; còn nhiều hơn là những chúng sinh không hiếu kính mẹ …” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.70 — Kinh Kính Trọng Bậc Lớn Tuổi (Pacāyikasutta) (*Pacāyikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.70:1.3` | *Paṭhamaāmakadhaññapeyyālavaggo sattamo.* |  | Phẩm thứ bảy, Phẩm Lược Thuyết Ngũ Cốc Sống Thứ Nhất (Paṭhamaāmakadhaññapeyyālavagga). | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.70:2.1` | *Aññatra paccantaṁ paññā,* |  | Ngoài loài người, biên địa, trí tuệ, | R1-02 ACCEPTED: sửa lỗi dịch nhầm bất biến từ 'aññatra' thành 'Người khác' trong kệ uddāna, đồng bộ với sn56.61:0.3 và sn56.61:2.1. |
| `sn56.70:2.2` | *Surāmerayaodakā;* |  | rượu men, rượu nấu và sinh ở nước; | R1-08 ACCEPTED: thêm dấu phẩy giữa 'rượu men' và 'rượu nấu' cho rõ nhịp kệ và đồng bộ với sn56.64:1.1. |

### SN 56.71 — Kinh Sát Sinh (Pāṇātipātasutta) (*Pāṇātipātasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.71:0.2` | *8. Dutiyaāmakadhaññapeyyālavagga* |  | 8. Phẩm Lược Thuyết Ngũ Cốc Sống Thứ Hai | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.71:1.2` | *Taṁ kissa hetu? …pe….* |  | Vì sao vậy? …” | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.72 — Kinh Lấy Của Không Cho (Adinnādānasutta) (*Adinnādānasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.72:1.1` | *… “Evameva kho, bhikkhave, appakā te sattā ye adinnādānā paṭiviratā; atha kho eteva bahutarā...* |  | … “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh từ bỏ lấy của không cho; còn nhiều hơn là những chúng sinh không t... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.80 — Kinh Hương Thơm Và Phấn Sáp (Gandhavilepanasutta) (*Gandhavilepanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.80:0.3` | *Gandhavilepanasutta* |  | Kinh Hương Thơm Và Phấn Sáp (Gandhavilepanasutta) | R1-03 ACCEPTED: bám sát 1-1 tên kinh Pāli 'Gandhavilepanasutta' (không có 'mālā'), đồng bộ 'hương thơm' ở sn56.80:1.1 và sn56.80:2.4. Cần đồng bộ config.py. |
| `sn56.80:1.1` | *… “Evameva kho, bhikkhave, appakā te sattā ye mālāgandhavilepanadhāraṇamaṇḍanavibhūsanaṭṭhān...* |  | … “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh từ bỏ việc đeo mang, trang điểm, trang sức bằng vòng hoa, hương th... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.80:1.3` | *Dutiyaāmakadhaññapeyyālavaggo aṭṭhamo.* |  | Phẩm thứ tám, Phẩm Lược Thuyết Ngũ Cốc Sống Thứ Hai (Dutiyaāmakadhaññapeyyālavagga). | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.81 — Kinh Múa Hát (Naccagītasutta) (*Naccagītasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.81:0.2` | *9. Tatiyaāmakadhaññapeyyālavagga* |  | 9. Phẩm Lược Thuyết Ngũ Cốc Sống Thứ Ba | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |
| `sn56.81:0.3` | *Naccagītasutta* |  | Kinh Múa Hát (Naccagītasutta) | R1-04 ACCEPTED: bám sát 1-1 tên kinh Pāli 'Naccagītasutta' (chỉ gồm 'nacca' = múa và 'gīta' = hát, không có 'vādita') và đúng thứ tự gốc. Cần đồng bộ config.py. |
| `sn56.81:1.2` | *“Evameva kho, bhikkhave, appakā te sattā ye naccagītavāditavisūkadassanā paṭiviratā; atha kh...* |  | “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh từ bỏ xem múa, hát, nhạc và các buổi biểu diễn; còn nhiều hơn là nhữ... | Chuẩn hóa theo nguyên bản Pāli Mahāsaṅgīti và Hiến pháp v1.1.0-LOCKED. |

### SN 56.82 — Kinh Giường Cao (Uccāsayanasutta) (*Uccāsayanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.82:0.2` | *9. Tatiyaāmakadhaññapeyyālavagga* | IX: Phẩm Lúa Gạo Sống Rộng Thuyết | 9. Phẩm Lược Thuyết Ngũ Cốc Sống Thứ Ba | Đồng bộ theo TM và config.py cho Tatiyaāmakadhaññapeyyālavagga (áp dụng sn56.82–56.90); bản cũ thu hẹp āmakadhañña thành 'lúa gạo sống' và bỏ số thứ tự 'Thứ Ba'. |
| `sn56.82:0.3` | *Uccāsayanasutta* |  | Kinh Giường Cao (Uccāsayanasutta) | R1-04 ACCEPTED: bám sát 1-1 tên kinh Pāli 'Uccāsayanasutta' (không có 'mahāsayana'), đồng bộ nguyên tắc 0.3 của lô và sn56_b08. Cần đồng bộ config.py. |
| `sn56.82:1.1` | *… “Evameva kho, bhikkhave, appakā te sattā ye uccāsayanamahāsayanā paṭiviratā; atha kho etev...* | —Cũng vậy, này các Tỷ-kheo, ít hơn là các chúng sinh từ bỏ các giường cao, các giường lớn. Và nhiều hơn là các chúng sinh không từ bỏ các giường cao, các giường lớn. | … “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh từ bỏ giường cao và giường lớn; còn nhiều hơn là những chúng sinh ... | Chuẩn hóa chính tả toàn dân ('chúng sinh' thay cho dạng phương ngữ cũ trong bản HTMC), đồng bộ văn phong sn56_b08 ('ít ỏi là những chúng sinh' cho appakā), giữ dấu lược … đầu/cuối và đóng đủ ngoặc kép cong ” cho bản MS để hở (bỏ dấu chấm thừa sau … bên trong ngoặc đóng). |

### SN 56.83 — Kinh Vàng Và Bạc (Jātarūparajatasutta) (*Jātarūparajatasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.83:0.3` | *Jātarūparajatasutta* | 56.83. Bạc | Kinh Vàng Và Bạc (Jātarūparajatasutta) | Đồng bộ config.py và bảo toàn cả hai yếu tố jātarūpa (vàng) và rajata (bạc) trong nhan đề Pāli. |

### SN 56.84 — Kinh Ngũ Cốc Sống (Āmakadhaññasutta) (*Āmakadhaññasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.84:0.3` | *Āmakadhaññasutta* | 56.84. Lúa Gạo | Kinh Ngũ Cốc Sống (Āmakadhaññasutta) | Đồng bộ config.py và DN 1 (dn1:1.10.8): āmakadhañña nghĩa là ngũ cốc sống (rộng hơn 'lúa gạo'). Đồng bộ trong cả đoạn 1.1. |

### SN 56.85 — Kinh Thịt Sống (Āmakamaṁsasutta) (*Āmakamaṁsasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.85:1.1` | *… “Evameva kho, bhikkhave, appakā te sattā ye āmakamaṁsapaṭiggahaṇā paṭiviratā; atha kho ete...* | … ít hơn là các chúng sinh từ bỏ nhận các thịt sống. Và nhiều hơn là các chúng sinh không từ bỏ nhận các thịt sống. | … “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh từ bỏ việc nhận thịt sống; còn nhiều hơn là những chúng sinh không... | Chuẩn hóa chính tả toàn dân ('chúng sinh'), lược từ 'các' thừa trước 'thịt sống', đồng bộ cú pháp peyyāla sn56_b08 và đóng đủ ngoặc kép cong ”. |

### SN 56.86 — Kinh Thiếu Nữ (Kumārikasutta) (*Kumārikasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.86:1.1` | *… “Evameva kho, bhikkhave, appakā te sattā ye itthikumārikapaṭiggahaṇā paṭiviratā; atha kho ...* | … từ bỏ nhận đàn bà, con gái. Và nhiều hơn là các chúng sinh không từ bỏ nhận đàn bà, con gái. | … “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh từ bỏ việc nhận phụ nữ và thiếu nữ; còn nhiều hơn là những chúng s... | R1-05 ACCEPTED: nâng văn phong trang nghiêm, chuẩn mực hiện đại theo Hiến pháp v1.1.0-LOCKED, đồng bộ mn27:13.16, mn38:33.16, mn112:14.8. |

### SN 56.87 — Kinh Nữ Tỳ Và Nam Nô (Dāsidāsasutta) (*Dāsidāsasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.87:0.3` | *Dāsidāsasutta* |  | Kinh Nữ Tỳ Và Nam Nô (Dāsidāsasutta) | R1-06 ACCEPTED: khôi phục đúng thứ tự gốc 'dāsī' trước 'dāsa', đồng bộ với sn56.87:1.1 ('nữ tỳ và nam nô'), sn56.90:2.3 ('nữ tỳ') và nguyên tắc trật tự 0.3 của sn56_b08. Cần đồng bộ config.py. |
| `sn56.87:1.1` | *… “Evameva kho, bhikkhave, appakā te sattā ye dāsidāsapaṭiggahaṇā paṭiviratā; atha kho eteva...* | … từ bỏ nhận lấy các nô tỳ nữ, nô tỳ nam. Và nhiều hơn là các chúng sinh không từ bỏ nhận các nô tỳ nữ, nô tỳ nam. | … “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh từ bỏ việc nhận nữ tỳ và nam nô; còn nhiều hơn là những chúng sinh... | Đồng bộ dāsidāsa = 'nữ tỳ và nam nô' theo DN 1 (dn1:1.10.11), giữ đúng trật tự nữ trước nam sau của Pāli, và đóng đủ ngoặc kép cong ”. |

### SN 56.88 — Kinh Dê Và Cừu (Ajeḷakasutta) (*Ajeḷakasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.88:0.3` | *Ajeḷakasutta* | 56.88. Dê, Dê Rừng | Kinh Dê Và Cừu (Ajeḷakasutta) | Sửa sai nghĩa từ vựng trong bản HTMC: eḷaka là 'cừu' (sheep), không phải 'dê rừng'. Đồng bộ theo DN 1 (dn1:1.10.12) và config.py cho cả 0.3 và 1.1. |
| `sn56.88:1.1` | *… “Evameva kho, bhikkhave, appakā te sattā ye ajeḷakapaṭiggahaṇā paṭiviratā; atha kho eteva ...* | … từ bỏ nhận dê và dê rừng. Và nhiều hơn là các chúng sinh không từ bỏ nhận dê và dê rừng. | … “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh từ bỏ việc nhận dê và cừu; còn nhiều hơn là những chúng sinh không... | Sửa ajeḷaka từ 'dê và dê rừng' sang 'dê và cừu' khớp nguyên bản Pāli và DN 1; chuẩn hóa chính tả toàn dân và đóng đủ ngoặc kép cong ”. |

### SN 56.89 — Kinh Gà Và Heo (Kukkuṭasūkarasutta) (*Kukkuṭasūkarasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.89:1.1` | *… “Evameva kho, bhikkhave, appakā te sattā ye kukkuṭasūkarapaṭiggahaṇā paṭiviratā; atha kho ...* | … từ bỏ nhận gà, heo. Và nhiều hơn là các chúng sinh không từ bỏ nhận gà và heo. | … “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh từ bỏ việc nhận gà và heo; còn nhiều hơn là những chúng sinh không... | Thống nhất liên từ 'và' ở cả hai vế, đồng bộ văn phong sn56_b08 và đóng đủ ngoặc kép cong ”. |

### SN 56.90 — Kinh Voi, Bò Và Ngựa (Hatthigavassasutta) (*Hatthigavassasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.90:1.1` | *… “Evameva kho, bhikkhave, appakā te sattā ye hatthigavassavaḷavapaṭiggahaṇā paṭiviratā; ath...* | … từ bỏ nhận voi, bò, ngựa, ngựa cái. Và nhiều hơn là các chúng sinh không từ bỏ nhận voi, bò, ngựa, ngựa cái. | … “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh từ bỏ việc nhận voi, bò, ngựa và ngựa cái; còn nhiều hơn là những ... | Đồng bộ hatthigavassavaḷava theo DN 1 (dn1:1.10.14), bảo toàn đủ 4 yếu tố kể cả vaḷavā ('ngựa cái'), chuẩn hóa chính tả toàn dân và đóng đủ ngoặc kép cong ”. |
| `sn56.90:1.3` | *Tatiyaāmakadhaññapeyyālavaggo navamo.* | (không có) | Phẩm thứ chín, Phẩm Lược Thuyết Ngũ Cốc Sống Thứ Ba (Tatiyaāmakadhaññapeyyālavagga). | Khôi phục dòng kết phẩm 9 và toàn bộ kệ tóm tắt uddāna (sn56.90:2.0–2.4) từ nguyên bản MS vốn vắng mặt trong bản tham khảo HTMC. |

### SN 56.91 — Kinh Ruộng Đất (Khettavatthusutta) (*Khettavatthusutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.91:0.2` | *10. Catutthaāmakadhaññapeyyālavagga* | X: Phẩm Chúng Sinh Nhiều Hơn | 10. Phẩm Lược Thuyết Ngũ Cốc Sống Thứ Tư | Chuẩn hóa tên Phẩm 10 theo nguyên bản Pāli Catutthaāmakadhaññapeyyālavagga và config.py (áp dụng sn56.91–56.96–101); đồng thời tẩy dạng phương ngữ cũ trong tên phẩm của HTMC. |
| `sn56.91:1.1` | *… “Evameva kho, bhikkhave, appakā te sattā ye khettavatthupaṭiggahaṇā paṭiviratā; atha kho e...* | … từ bỏ nhận lấy ruộng đất. Và nhiều hơn là các chúng sinh không từ bỏ nhận lấy ruộng đất. | … “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh từ bỏ việc nhận ruộng nương và đất đai; còn nhiều hơn là những chú... | Đồng bộ khettavatthu = 'ruộng nương và đất đai' theo DN 1 (dn1:1.10.15) và đóng đủ ngoặc kép cong ”. |

### SN 56.92 — Kinh Mua Bán (Kayavikkayasutta) (*Kayavikkayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.92:1.1` | *… “Evameva kho, bhikkhave, appakā te sattā ye kayavikkayā paṭiviratā; atha kho eteva bahutar...* | … từ bỏ mua bán. Và nhiều hơn là các chúng sinh không từ bỏ mua bán. | … “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh từ bỏ việc mua bán; còn nhiều hơn là những chúng sinh không từ bỏ ... | Chuẩn hóa chính tả toàn dân, đồng bộ cú pháp 'từ bỏ việc …' và đóng đủ ngoặc kép cong ”. |

### SN 56.93 — Kinh Làm Sứ Giả Đưa Tin (Dūteyyasutta) (*Dūteyyasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.93:0.3` | *Dūteyyasutta* | 56.93. Đưa Tin Tức | Kinh Làm Sứ Giả Đưa Tin (Dūteyyasutta) | Đồng bộ config.py và sửa lỗi ký tự Đ bị mã hóa nhầm thành ký tự Latinh Eth (U+00D0) trong bản số hóa HTMC. |
| `sn56.93:1.1` | *… “Evameva kho, bhikkhave, appakā te sattā ye dūteyyapahiṇagamanānuyogā paṭiviratā; atha kho...* | … ít hơn là các chúng sinh từ bỏ không phái người môi giới hay tự mình làm môi giới. Và nhiều hơn là các chúng sinh không từ bỏ phái người làm môi giới, hay tự mình làm môi giới. | … “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh từ bỏ việc chuyên tâm làm sứ giả đưa tin và chạy việc sai phái; cò... | R1-07 MODIFIED: đồng bộ 'đưa tin' với 0.3 và sn56.96-101:3.1, và thay 'đi lại theo sai phái' bằng cụm gọn chuẩn toàn kho 'chạy việc sai phái' (dn1, dn2, mn94, mn101, sn28.10). |

### SN 56.94 — Kinh Gian Lận Cân Lường (Tulākūṭasutta) (*Tulākūṭasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.94:1.1` | *… “Evameva kho, bhikkhave, appakā te sattā ye tulākūṭakaṁsakūṭamānakūṭā paṭiviratā; atha kho...* | … từ bỏ các sự gian lận bằng cân, tiền bạc, đo lường. Và nhiều hơn là các chúng sinh không từ bỏ các sự gian lận bằng cân, tiền bạc, đo lường. | … “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh từ bỏ việc gian lận cân, gian lận đồ đồng và gian lận đo lường; cò... | R1-01 ACCEPTED: khử lặp nghĩa 'gian lận ... giả', thu hẹp chính xác 'kaṁsa' thành 'đồ đồng', đồng bộ mn51:14.24, mn101:32.24, mn112:14.16. |

### SN 56.95 — Kinh Hối Lộ (Ukkoṭanasutta) (*Ukkoṭanasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.95:0.3` | *Ukkoṭanasutta* |  | Kinh Hối Lộ (Ukkoṭanasutta) | R1-03 ACCEPTED: bám sát 1-1 tên kinh Pāli 'Ukkoṭanasutta' (chỉ có 'ukkoṭana', khớp 3.2 'hối lộ'), bỏ 'Lừa Đảo' ngoại nhập. Cần đồng bộ config.py. |
| `sn56.95:1.1` | *… “Evameva kho, bhikkhave, appakā te sattā ye ukkoṭanavañcananikatisāciyogā paṭiviratā; atha...* | … từ bỏ hối lộ, gian trá, lừa đảo. Và nhiều hơn là các chúng sinh không từ bỏ hối lộ, gian trá, lừa đảo. | … “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh từ bỏ việc hối lộ, lừa dối, gian trá và thủ đoạn quanh co; còn nhi... | Khôi phục thành tố thứ tư sāciyoga ('thủ đoạn quanh co') bị bản HTMC bỏ sót, đồng bộ trọn hợp từ ukkoṭanavañcananikatisāciyoga theo DN 1 (dn1:1.10.19), và đóng đủ ngoặc kép cong ”. |

### SN 56.96–101 — Kinh Chặt Xén Và Các Việc Khác (Chedanādisutta) (*Chedanādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.96-101:0.3` | *Chedanādisutta* | 56.96–101. Sát Hại, Trộm Cắp, Cướp Phá | Kinh Chặt Xén Và Các Việc Khác (Chedanādisutta) | R1-02 ACCEPTED: đồng bộ 'chedana' thành 'Chặt Xén' khớp 1.1 và 3.3, tránh nghĩa bóng khẩu ngữ 'chặt chém', bỏ 'Tội Ác' ngoài gốc '-ādi'. Cần đồng bộ config.py. |
| `sn56.96-101:1.1` | *… “Evameva kho, bhikkhave, appakā te sattā ye chedanavadhabandhanaviparāmosaālopasahasākārā ...* | … từ bỏ làm thương tổn, sát hại, câu thúc, bức đoạt, trộm cắp, cướp phá. Và nhiều hơn là các chúng sinh không từ bỏ làm thương tổn, sát hại, câu thúc, bức đoạt, trộm cắp, cướp phá. | … “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh từ bỏ việc chặt xén thân thể, giết hại, giam trói, cướp đường, cướ... | R1-08 ACCEPTED: bảo toàn thành tố '-ākāra' trong 'sahasākārā' và chỉnh song hành ngữ pháp sau chữ 'việc'; giữ gọn 'bạo lực' tại câu kệ 3.4 ('sāhasanti'). |
| `sn56.96-101:1.5` | *Dukkhassa ariyasaccassa …pe… dukkhanirodhagāminiyā paṭipadāya ariyasaccassa.* | Thánh đế về Khổ … Thánh đế về Con Đường đưa đến Khổ diệt. | Thánh đế về Khổ … Thánh đế về Con đường đưa đến Khổ diệt. | Kế thừa TM và Pilot SN 56.11; sửa lỗi mã hóa ký tự Latinh Eth (U+00D0) sang Đ và thống nhất viết thường chữ 'đường'. |
| `sn56.96-101:2.1` | *Tasmātiha, bhikkhave, ‘idaṁ dukkhan’ti yogo karaṇīyo …pe… ‘ayaṁ dukkhanirodhagāminī paṭipadā...* | Do vậy, này các Tỷ-kheo, một cố gắng cần phải làm để rõ biết: “Đây là Khổ” … một cố gắng cần phải làm để rõ biết: “Đây là Con Đường đưa đến Khổ diệt”. | Do vậy, này các Tỷ-kheo, cần phải nỗ lực: ‘Đây là Khổ’ … cần phải nỗ lực: ‘Đây là Con đường đưa đến Khổ diệt’.” | Kế thừa TM và Pilot SN 56.11, dùng ngoặc đơn cong ‘…’ lồng trong ngoặc kép cong “…”, khép dấu đóng ” cho sn56.96-101:1.1, và tẩy lỗi ký tự Latinh Eth (U+00D0) cùng dấu chấm đặt sai vị trí trong bản HTMC. |
| `sn56.96-101:2.3` | *Catutthaāmakadhaññapeyyālavaggo dasamo.* | (không có) | Phẩm thứ mười, Phẩm Lược Thuyết Ngũ Cốc Sống Thứ Tư (Catutthaāmakadhaññapeyyālavagga). | Khôi phục dòng kết phẩm 10 và kệ tóm tắt uddāna (sn56.96-101:3.0–3.4) từ nguyên bản MS; lưu ý chữ 'kāyaṁ' ở 3.1 là biến thể chính tả/vần luật của MS cho 'kayaṁ' (mua bán, kinh 56.92), không phải kāya ('thân'). |

### SN 56.102 — Kinh Từ Người Mạng Chung Sinh Địa Ngục (Manussacutinirayasutta) (*Manussacutinirayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.102:0.2` | *11. Pañcagatipeyyālavagga* | XI: Phẩm Năm (chữ sinh viết theo phương ngữ cũ) Thú | 11. Phẩm Lược Thuyết Năm Sinh Thú | Chuẩn hóa tên Phẩm 11 theo config.py và nguyên bản Pāli Pañcagatipeyyālavagga (bảo toàn nghĩa 'peyyāla' = lược thuyết và dùng chính tả toàn dân 'Sinh'). Áp dụng thống nhất cho toàn bộ 13 bài sn56.102–56.131. |
| `sn56.102:0.3` | *Manussacutinirayasutta* | 56.102. Năm (phương ngữ cũ của sinh) Thú (và chèn chữ thừa 'thú' ở đầu nội dung) | Kinh Từ Người Mạng Chung Sinh Địa Ngục (Manussacutinirayasutta) | Khớp tuyệt đối nhan đề từng bài kinh trong config.py kèm tên Pāli chuẩn dấu phụ, phân biệt rõ từng cặp chuyển sinh (từ cõi nào mạng chung, tái sinh vào cõi nào) thay vì gộp chung một tên lặp lại cho cả 13 bài, đồng thời loại bỏ chữ thừa ở đầu bản tham khảo. |
| `sn56.102:1.1` | *Atha kho bhagavā parittaṁ nakhasikhāyaṁ paṁsuṁ āropetvā bhikkhū āmantesi:* | Rồi Thế Tôn lấy lên một ít đất trên đầu móng tay và bảo các Tỷ-kheo: | Rồi Thế Tôn đặt một chút bụi đất nhỏ lên đầu móng tay và gọi các Tỷ-kheo: | Kế thừa 100% TM chuẩn đã khóa từ sn56.51:1.1 / sn56.61:1.1, sát động từ Pāli āropetvā ('đặt lên') và parittaṁ paṁsuṁ ('một chút bụi đất nhỏ'). |
| `sn56.102:1.6` | *appamattakāyaṁ bhagavatā paritto nakhasikhāyaṁ paṁsu āropito.* | Và ít hơn là một ít đất mà Thế Tôn lấy trên đầu móng tay, | chút bụi đất nhỏ này do Thế Tôn đặt lên đầu móng tay thật hết sức ít ỏi. | Dịch đúng nghĩa tính từ appamattakāyaṁ (= appamattako ayaṁ: thật hết sức ít ỏi), đồng bộ sn56.51:1.4 (không phải so sánh hơn). |
| `sn56.102:1.7` | *Saṅkhampi na upeti, upanidhampi na upeti, kalabhāgampi na upeti mahāpathaviṁ upanidhāya bhag...* | không thể ước tính được, không thể so sánh được, không thể thành một phần nhỏ được, nếu đem so sánh quả đất lớn với một ít đất mà Thế Tôn lấy trên đầu móng tay. | Đem so với quả đất lớn, chút bụi đất nhỏ do Thế Tôn đặt lên đầu móng tay không đạt đến sự tính đếm, không đạt đến sự so sá... | Kế thừa 100% TM chuẩn; sửa đúng chiều đối chiếu của mahāpathaviṁ upanidhāya (đem chút bụi đất nhỏ so với quả đất lớn) thay vì đảo chiều như bản tham khảo cũ. |
| `sn56.102:1.8` | *“Evameva kho, bhikkhave, appakā te sattā ye manussā cutā manussesu paccājāyanti; atha kho et...* | ít hơn là các chúng (phương ngữ cũ) sau khi chết từ thân người, được tái (phương ngữ cũ) làm người lại. Và nhiều hơn là các chúng (phương ngữ cũ) sau khi chết từ thân người, phải tái (phương ngữ cũ) trong địa ngục. | “Cũng vậy, này các Tỷ-kheo, ít ỏi là những chúng sinh sau khi mạng chung từ loài người, tái sinh làm người; còn nhiều hơn ... | Chuẩn hóa chính tả toàn dân 'sinh', dịch sát appakā ('ít ỏi'), cutā ('sau khi mạng chung'), paccājāyanti ('tái sinh', không thêm sắc thái 'được/phải' hay danh từ 'thân' không có trong Pāli). Đồng thời đóng đủ dấu ngoặc kép cong ” cho đoạn lược thuyết MS để hở và chuẩn hóa '…”' (không đặt dấu chấm thừa trước ngoặc đóng). |

### SN 56.105–107 — Các Kinh Từ Người Mạng Chung Sinh Trời, Địa Ngục v.v. (Manussacutidevanirayādisutta) (*Manussacutidevanirayādisutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.105-107:0.3` | *Manussacutidevanirayādisutta* |  | Các Kinh Từ Người Mạng Chung Sinh Trời, Địa Ngục v.v. (Manussacutidevanirayādisutta) | R1-02 ACCEPTED: đồng bộ cách dịch yếu tố đơn 'deva' thành 'Trời' trên cả 7 nhan đề có 'deva' trong Phẩm 11 (giữ 'Cõi Ngạ Quỷ' cho 'pettivisaya'). Cần đồng bộ ngược vào config.py. |

### SN 56.131 — Kinh Từ Ngạ Quỷ Mạng Chung Sinh Trời, Cõi Ngạ Quỷ (Pettidevapettivisayasutta) (*Pettidevapettivisayasutta*)

| Mã đoạn (`seg_id`) | Pāli gốc (trích) | Bản HT. Thích Minh Châu | Bản Dịch Chuẩn Mới | Lý do ngữ văn học / Hiệu đính |
|---|---|---|---|---|
| `sn56.131:2.1` | *Tasmātiha, bhikkhave, ‘idaṁ dukkhan’ti yogo karaṇīyo, ‘ayaṁ dukkhasamudayo’ti yogo karaṇīyo,...* | một cố gắng cần phải làm để rõ biết: 'Đây là Khổ'. ... (viết sai bảng mã chữ Đ hoa, viết thường 'khổ diệt', lược 'cần' ở câu cuối). | Do vậy, này các Tỷ-kheo, cần phải nỗ lực: ‘Đây là Khổ’; cần phải nỗ lực: ‘Đây là Khổ tập’; cần phải nỗ lực: ‘Đây là Khổ di... | Kế thừa 100% TM chuẩn, thống nhất viết hoa thuật ngữ 'Khổ', 'Khổ tập', 'Khổ diệt', 'Con đường đưa đến Khổ diệt', sửa chữ Đ chuẩn Unicode và khép trọn dấu ngoặc mở từ sn56.131:1.1 (cân bằng ngoặc 0/0). |
| `sn56.131:4.1` | *Manussato cutā chāpi,* |  | Mạng chung từ loài người cũng sáu, | R1-03 MODIFIED: bảo toàn sắc thái tiểu từ 'api' trong 'chāpi' (= cha + api, 'cũng sáu') để gợi phép tính 5 x 6 = 30 khớp 'tiṁsamatto' và song song cú pháp với dòng 4.2, không thêm danh từ diễn giải ngoài nguyên bản Pāli. |
| `sn56.131:5.0` | *Tassuddānaṁ* |  | Kệ tóm tắt thiên này: | R1-01 ACCEPTED: phân biệt cấp bậc cấu trúc của 'Tassuddānaṁ' tại 5.0 (giới thiệu Thiên Đại Phẩm — Mahāvagga) với 4.0 (giới thiệu Phẩm 11 — Pañcagatipeyyālavagga), khớp tiền lệ sn21.12:6.0 và sn34.55:3.0. |

---

## 3. Ghi Nhận Dị Bản Nguyên Bản *Mahāsaṅgīti*, Cân Bằng Ngoặc & Đồng Bộ Liên Kinh (Tập 5 *Mahāvagga*)

1. **Cân bằng ngoặc khuyết trong nguyên bản Bilara *Mahāsaṅgīti* (84 tệp kinh):** Toàn bộ các tệp gốc MS lệch dấu ngoặc cong (bao gồm loạt bài lược thuyết *peyyāla* ở `SN 56.62–130`) đã được hiệu chỉnh sạch về `diff=0/0` trong bản dịch tiếng Việt mà không làm biến dạng nghĩa kinh: `sn45.42-47` (`dq=+1`, `sq=+0`), `sn45.50-54` (`dq=+1`, `sq=+0`), `sn45.57-61` (`dq=+1`, `sq=+0`), `sn45.64-68` (`dq=+1`, `sq=+0`), `sn45.71-75` (`dq=+1`, `sq=+0`), `sn45.78-82` (`dq=+1`, `sq=+0`), `sn45.85-89` (`dq=+1`, `sq=+0`), `sn45.92-95` (`dq=+1`, `sq=+0`), `sn45.104-108` (`dq=+5`, `sq=+0`), `sn45.110-114` (`dq=+4`, `sq=+0`), `sn45.116-120` (`dq=+5`, `sq=+0`), `sn45.141-145` (`dq=+5`, `sq=+0`), `sn45.146-148` (`dq=+2`, `sq=+0`), `sn46.37` (`dq=+1`, `sq=+0`), `sn46.38` (`dq=-1`, `sq=+0`), `sn46.54` (`dq=+1`, `sq=+0`), `sn47.31` (`dq=+0`, `sq=-4`), `sn48.45` (`dq=+1`, `sq=+0`), `sn48.46` (`dq=+1`, `sq=+0`), `sn48.47` (`dq=+1`, `sq=+0`), `sn48.48` (`dq=+1`, `sq=+0`), `sn48.53` (`dq=+1`, `sq=+0`), `sn51.20` (`dq=-1`, `sq=+0`), `sn51.30` (`dq=+1`, `sq=+0`), `sn51.31` (`dq=+1`, `sq=+0`), `sn51.32` (`dq=+1`, `sq=+0`), `sn54.14` (`dq=+1`, `sq=+0`), `sn54.17` (`dq=+1`, `sq=+0`), `sn54.18` (`dq=+1`, `sq=+0`), `sn54.19` (`dq=+1`, `sq=+0`), `sn55.7` (`dq=+2`, `sq=+0`), `sn55.17` (`dq=+1`, `sq=+0`), `sn55.18` (`dq=+0`, `sq=-4`), `sn55.19` (`dq=+0`, `sq=-4`), `sn55.20` (`dq=+0`, `sq=-2`), `sn55.23` (`dq=+0`, `sq=-1`), `sn56.23` (`dq=-1`, `sq=+0`), `sn56.39` (`dq=+0`, `sq=-1`), `sn56.62` (`dq=+1`, `sq=+0`), `sn56.63` (`dq=+1`, `sq=+0`) ....
2. **Thống nhất thuật ngữ trọng tâm Tập 5 (*Mahāvagga*, `SN 45–SN 56`, 12 Tương ưng khép trọn *Saṁyuttanikāya*):** Đạo (`SN 45`, khóa *Thánh đạo Tám ngành*), Giác Chi (`SN 46`, bảy chi phần giác ngộ), Niệm Xứ (`SN 47`, bốn niệm xứ), Căn (`SN 48`, năm căn), Chánh Cần (`SN 49`), Lực (`SN 50`), Như Ý Túc (`SN 51`), Anuruddha (`SN 52`), Thiền (`SN 53`), Hơi Thở Vô Ra (`SN 54`, 16 bước hơi thở), Dự Lưu (`SN 55`, khóa *bậc Bát-niết-bàn sau nửa thọ mạng* và `appamatta = không phóng dật` tại `SN 55.66`), và Sự Thật (`SN 56`, thừa kế nguyên vẹn `SN 56.11` *Dhammacakkappavattanasutta* từ Pilot GĐ 0 đặt đúng vị trí giữa `SN 56.10` và `SN 56.12`, cùng toàn bộ các phẩm lược thuyết *Āmakadhañña* và *Pañcagatipeyyālavagga* `SN 56.102–131` khép trọn `Saṁyuttanikāya`).
3. **Tổng số cảnh báo mềm Gate 2 trên toàn Tập 5:** `60` mục (toàn bộ là dương tính giả hợp lệ như đại từ sở hữu enclitic `no` = *“của chúng con”* hoặc câu hỏi tu từ phủ định); các mục tiêu biểu gồm: `sn45_b01` / `sn45.5:2.1` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='“Idha no, bhante, aññatitthiyā p; `sn46_b07` / `sn46.52:3.5` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='Idha no, āvuso, ko viseso, ko ad; `sn46_b07` / `sn46.52:5.2` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='Tesaṁ no, bhante, amhākaṁ etadah; `sn46_b07` / `sn46.52:6.4` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='Idha no, āvuso, ko viseso, ko ad; `sn46_b08` / `sn46.54:4.7` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='Idha no, āvuso, ko viseso, ko ad; `sn46_b08` / `sn46.54:6.2` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='Tesaṁ no, bhante, amhākaṁ etadah; `sn46_b08` / `sn46.54:9.6` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='Idha no, āvuso, ko viseso, ko ad; `sn47_b05` / `sn47.20:3.5` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='‘kāyagatā sati no bhāvitā bhavis; `sn48_b06` / `sn48.43:2.1` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='“Bhagavaṁmūlakā no, bhante, dham; `sn48_b07` / `sn48.45:2.1` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='“Bhagavaṁmūlakā no, bhante, dham; `sn48_b07` / `sn48.46:2.1` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='“Bhagavaṁmūlakā no, bhante, dham; `sn48_b07` / `sn48.47:2.1` (`NEGATION_REVIEW`): Pāli có từ phủ định nhưng VI không có từ phủ định tường minh: Pāli='“Bhagavaṁmūlakā no, bhante, dham ....
4. **Thừa kế *SN 56.11* Pilot & bảo toàn toàn vẹn:** Thư mục `Xuat_Ban_Pilot_GD0` được giữ nguyên bất biến; `SN 56.11` được tích hợp đồng bộ vào Tập 5 *Mahāvagga* đúng thứ tự Phẩm 2 *Dhammacakkappavattanavagga*. Toàn bộ `0.1` khóa đồng bộ theo mẫu `Tương Ưng Bộ X.Y`, toàn bộ `0.2` khóa đúng phẩm tương ưng, 100% mã băm SHA-256 của 84 lô Tập 5 được bảo toàn bất biến.
