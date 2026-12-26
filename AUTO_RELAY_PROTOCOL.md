# QUY TRÌNH VẬN HÀNH TỰ ĐỘNG NỐI PHIÊN (`AUTO_RELAY_PROTOCOL.md`) — DỰ ÁN DỊCH CHUẨN LỜI PHẬT THUYẾT

Tài liệu này là **Hiến chương Điều phối Bắt buộc** cho mọi phiên Antigravity được mở tự động bởi `auto_relay.py` trong chiến dịch dịch trọn bộ Kinh tạng Pāli gốc (*DN 33–34*, *MN*, *SN*, *AN*, *Thag*, *Thig*).

---

## 1. Kiến Trúc An Toàn 3 Tầng (Zero-Compaction & Zero-Drift)

1. **Hàng đợi Chiến dịch Xác định (`campaign_queue.json`):** Mọi pha (`phase2h`, `phase3_01`..`phase3_13`, `phase4_01`..`phase4_25`, `phase5_01`..`phase5_22`, `phase6_01`..`phase6_05`) đều đã được đo cứng danh sách `sutta_uids` và tổng phân đoạn (`<= 2.220` đoạn/pha) từ nguyên bản Bilara `sc_bilara_data`.
2. **Relay Nối tiếp Tức thời (`auto_relay.py --handover`):**
   - Cuối mỗi pha, phiên điều phối ghi `HANDOFF_<NEXT>.md` rồi chạy `--handover`.
   - Cổng tiền bàn giao bắt buộc kiểm tra: (a) 100% lô của pha đạt `AUDITED`/`PUBLISHED`, (b) `3/3` Subagent mỗi lô `0%` nén ngữ cảnh (`check_compaction.py`), (c) Gate 1 & Gate 2 `0` lỗi cứng, (d) chính phiên điều phối hiện hành đạt `0%` nén ngữ cảnh. Nếu đạt đủ 4 điều kiện và không có `AUTO_STOP.flag`, script lập tức gọi `ConversationService/CreateConversation` (`model="pro"`) mở phiên mới sạch ngữ cảnh cho pha kế tiếp.
3. **Watchdog Phục hồi Tự động (`pali-canon-watchdog`) + Khóa Dừng Khẩn Cấp (`AUTO_STOP.flag`):**
   - Mỗi 30 phút, Watchdog gọi `auto_relay.py --watchdog`: nếu phiên hiện hành vẫn đang chạy (`RUN_STATE_RUNNING`) thì bỏ qua (tuyệt đối không mở trùng); nếu phiên bị gián đoạn giữa chừng (rớt mạng, khởi động lại máy, hết hạn mức tạm thời), Watchdog tự mở phiên nối tiếp từ đúng lô `PENDING` kế tiếp.
   - **Cầu chì chống lặp vô hạn:** Nếu 3 lượt chạy liên tiếp không tăng thêm bất kỳ lô `AUDITED` nào, Watchdog tự tạo `AUTO_STOP.flag` và dừng an toàn.
   - **Dừng khẩn cấp bất kỳ lúc nào:** Chạy `DUNG_TU_DONG.bat` (hoặc tạo tệp `AUTO_STOP.flag` trong `Dich_Chuan_Pali_Viet\`). Để chạy tiếp, chạy `GO_KHOA_DUNG_TU_DONG.bat` (hoặc `python auto_relay.py --resume`).

---

## 2. Quy Trình Bắt Buộc Trong Mỗi Phiên Auto-Relay

### Bước 1 — Kiểm tra Nối tiếp & Khởi tạo Hạ tầng Pha
1. Đọc `00_TU_DIEN_THUAT_NGU_CHUAN.json` (`v1.1.0-LOCKED`), tệp `HANDOFF_*.md` được chỉ định, và mục pha tương ứng trong `campaign_queue.json`.
2. Kiểm tra `translation_state.json`: nếu pha này đang ở chế độ nối tiếp (`RESUME`), bỏ qua toàn bộ lô đã `AUDITED`/`PUBLISHED` của pha đó.
3. Nếu pha chưa được khai báo trong `config.py`:
   - Khảo sát ranh giới kinh/tiểu mục sạch (`<h2>`, `Paṭhamabhāṇavāra`, hoặc gom trọn bài kinh ngắn trong cùng một Phẩm/Tương ưng) sao cho **mỗi lô nguyên tử `<= 190`–`200` đoạn**.
   - Khai báo suttas (nếu là bộ mới như `MN`, `SN`, `AN`, `Thag`, `Thig`) và các lô của pha với `"phase": "<phase_id>"` trong `config.py`.
   - Bổ sung quy tắc số học & dấu phụ danh từ riêng đặc thù Mahāsaṅgīti của pha vào `audit_gate.py`.
   - Đảm bảo `fetch_resources.py` và `prepare_batch.py` chấp nhận `--phase <phase_id>` (cho phép chuỗi `phase*` tổng quát nếu cần).
   - Chạy `fetch_resources.py --phase <phase_id>` và `prepare_batch.py --phase <phase_id>`.

### Bước 2 — Thực Thi Đủ 7 Chốt Chặn (Theo Đợt Song Song 3–5 Lô)
- Với mỗi đợt (`3–5` lô nguyên tử):
  1. **T1 (`self` subagent, ngữ cảnh sạch):** Dịch 1–1 theo `t1_packet.md`, kế thừa `tm_matches.json`, tuân thủ 100% Hiến pháp `v1.1.0-LOCKED` (`sinh`, `nhất`, `Tỷ-kheo`, `0` ngoặc thẳng `"`, `0` `Ð`/HTML/từ nối AI), ghi `<bid>_t1.json` và `<bid>_diff_notes.json`, tự pass Gate 1 (`0` lỗi cứng).
  2. **Kiểm chứng T1 & Tạo gói mù:** Chạy `check_compaction.py --role t1`, `audit_gate.py --gate 1`, `prepare_batch.py --blind-r1 <bid>`.
  3. **R1-BLIND (`self` subagent, ngữ cảnh sạch, MÙ TUYỆT ĐỐI):** Chỉ đọc Hiến pháp + `r1_blind_packet.md` (+ `dict_lookup.json` nếu cần), TUYỆT ĐỐI KHÔNG đọc `vi_minh_chau_ref.md`/`en_sujato.json`/`diff_notes.json`; ghi `<bid>_r1_findings.json`.
  4. **Kiểm chứng R1:** Chạy `check_compaction.py --role r1`.
  5. **T2 (`self` subagent, ngữ cảnh sạch):** Phán quyết toàn bộ findings R1 + cảnh báo Gate 1 (`ACCEPTED`/`MODIFIED`/`REJECTED`), sửa 100% lỗi H/M, ghi `<bid>_final.json` và `audit_logs\<bid>_audit_log.json` (đủ `adjudications`, `philological_notes` 8–10 mục, `diff_notes_updates`), chạy Gate 2 PASS (`0` lỗi cứng).
  6. **Kiểm chứng T2 & Đồng bộ TM:** Chạy `check_compaction.py --role t2`, `audit_gate.py --gate 2`, và `run_status.py --sync-tm` sau mỗi đợt. (Với các bài/nhóm kinh có lặp công thức cao như `DN 33 → DN 34`, `SN`, `AN`, luôn đồng bộ TM xong rồi tái chạy `prepare_batch.py --batch <lô_sau>` để thừa kế tối đa TM chuẩn!)
- **Bác bỏ bắt buộc nếu nén ngữ cảnh:** Nếu bất kỳ Subagent nào FAIL `check_compaction.py`, hủy kết quả lô đó và chạy lại bằng Subagent mới 100% sạch ngữ cảnh.

### Bước 3 — Bảo Vệ Trần Token Giữa Pha (Nếu Cần)
- Mọi Subagent chỉ trả tóm tắt gọn `<= 6` dòng (không dán JSON vào phiên chính).
- Nếu phiên điều phối tiến gần **`170.000 – 190.000` tokens** mà vẫn còn lô `PENDING`:
  1. Dừng mở lô mới ngay, chạy `run_status.py --sync-tm`.
  2. Ghi `HANDOFF_<PHASE_ID>_PART.md` nêu rõ danh sách lô đã `AUDITED` và lô còn `PENDING`.
  3. Chạy `python "g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\pali_translator_pipeline\auto_relay.py" --mid-phase-handoff --phase <phase_id> --handoff-file HANDOFF_<PHASE_ID>_PART.md` rồi kết thúc phiên.

### Bước 4 — Hậu Kiểm Toàn Bài, Xuất Bản (Nếu Có Mốc) & Tự Động Chuyển Phiên
1. Chạy script đọc ngược độc lập kiểm chứng 100% khớp khóa Bilara 1–1, cân bằng ngoặc `“/”` & `‘/’` (`diff=0/0`), `0` ngoặc thẳng `"`, `0` lỗi vệ sinh/Hiến pháp cho toàn bộ các bài kinh trong pha; cập nhật `translation_state.json` (`suttas[uid]["status"] = "AUDITED"`).
2. Nếu pha có `publish_milestone` (khác `null`): cập nhật `publish_sutta.py` & `verify_publish.py`, xuất bản trọn vẹn 2 phiên bản (Đọc Tinh Gọn + Nghiên Cứu Đối Chiếu Song Ngữ + Phụ lục Kiểm toán) cùng Mục lục, chạy `verify_publish.py` đạt `0` lỗi và cập nhật `status = "PUBLISHED"`.
3. Ghi hồ sơ bàn giao `<handoff_out>` (theo đúng mẫu bảng chi tiết của `HANDOFF_PHASE2H.md`).
4. **Chạy lệnh khóa sổ & tự mở phiên kế tiếp:**
   ```powershell
   python "g:\My Drive\Phật pháp\Lời Phật thuyết\Dich_Chuan_Pali_Viet\pali_translator_pipeline\auto_relay.py" --handover --completed-phase <phase_id> --handoff-file <handoff_out>
   ```
   Sau khi lệnh báo `[AUTO-RELAY SPAWNED]` (hoặc `[CAMPAIGN COMPLETE]`), in báo cáo tổng kết ngắn gọn cho người dùng và kết thúc phiên.
