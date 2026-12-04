# ĐIỀU PHỐI CLAUDE → CODEX (người dùng 01/12/2026) – dùng cho LỆNH TỰ ĐỘNG và LỆNH GỬI TAY
Claude = điều phối (chuyển dữ liệu, GHI Google Sheets các vùng Codex chỉ định, commit/push). Codex = worker (đọc Sheet bằng connector Google Drive/Sheets của nó, kiểm A1, chạy bộ máy, chấm kèo, tính RR, lập kế hoạch ghi, audit). Không sửa A1, mã, ngưỡng, trọng số khi người dùng chưa yêu cầu.

## 0. Chuẩn bị (mỗi lượt)
- Phân vai Codex (người dùng 04/12): 01 – Đầu não giữ N8. Luồng 01 không chạy Codex được (môi trường không có mạng OpenAI) → khi cần Codex, 01 giao phần thực thi cho một luồng chạy trên 'Phan-tich-A1-Cloud', nhận kết quả, tự kiểm rồi báo về chat 01.
- Môi trường cloud Project 'Phan-tich-A1-Cloud' (người dùng 04/12): mạng cho phép api.openai.com, auth.openai.com, chatgpt.com; setup script nên có `command -v codex >/dev/null || npm install -g @openai/codex` để tự cài khi máy dựng mới. Đăng nhập KHÔNG tự động được: máy dựng mới thì mất `~/.codex/auth.json` → chạy ngầm `codex login --device-auth`, gửi người dùng đường dẫn + mã (hết hạn ~15 phút), chờ xác nhận rồi kiểm `codex login status`.
- `codex --version` – thiếu → `npm install --global @openai/codex`. `codex login status` – chưa đăng nhập → DỪNG, báo 1 dòng "Codex chưa đăng nhập" (người dùng phải xác nhận `codex login --device-auth`).
- Gọi Codex: `cd /home/claude/vcideoai && codex exec --sandbox workspace-write -c sandbox_workspace_write.network_access=true "<nhiệm vụ>" </dev/null` (LUÔN đóng stdin; đường dẫn repo của môi trường cloud Project – kiểm 04/12, khác máy thì dùng thư mục repo thực tế). Codex lỗi → báo ngắn bước bị kẹt + dòng lỗi.
- Năng lực đã kiểm (01/12): Codex ĐỌC được Sheet qua connector; GHI bị chặn ("MCP tool call requires approval, but approval policy is never") → Claude ghi. Lượt nào Codex ghi được thì để Codex làm xuyên suốt tới bước kiểm cuối.

## 1. Kiểm A1 = bộ máy (đầu mọi lượt)
Codex đọc ghi chú A1 + siêu dữ liệu `quy_chuan_a1` của 6 tab giải (Champions League, Europa League, Ngoại hạng Anh, La Liga, Bundesliga, J1 League) – nếu connector không đọc được ghi chú thì Claude đọc (get_spreadsheet, kết quả lớn tự lưu tệp) và đưa tệp tạm ngoài repo. Codex so toàn văn từng byte với football/rules/quy_chuan.md + `cd football && python3 -B rules/a1_sync.py <a1_meta>` + `python3 -B rules/kiem_thu.py`. Lệch/thiếu → DỪNG, báo tab/mục/tệp.

## 2. Chốt trước trận (20 phút trước giờ đá – người dùng 01/12; không hẹn trước 1 tiếng) – mọi trận của khung
- Lịch chốt (người dùng 04/12): chỉ cho trận người dùng ĐÃ GIAO phân tích và ĐÃ XÁC NHẬN giờ đá. Luồng 01 kiểm lịch hiện có, tạo lịch còn thiếu trên môi trường cloud 'Phan-tich-A1-Cloud', bắn đúng 20 phút trước giờ bóng lăn (giờ VN, CRON_TZ=Asia/Ho_Chi_Minh), báo kết quả về luồng 01. Chưa có trận cụ thể → chờ lệnh phân tích. Đến giờ chốt chỉ ghi Sheet trong phạm vi quyền còn hiệu lực.
- Chưa có results/engine_<dd-mm>.json (chưa phân tích ban đầu) → không làm gì, báo 1 dòng.
- Codex: `A1_META=<a1_meta> python3 -B khuon/chot.py --ngay <YYYY-MM-DD> --tran <MÃ:đội,...> --so-do <so_do> --nguon 'Pinnacle <dd/mm hh:mm> (pinnacle.com)'` (giá mới Pinnacle + nguồn dự phòng; ghi nguồn + thời điểm). Kiểm đội hình như bình thường (người dùng 01/12): có đội hình CHÍNH THỨC (BK ghi "đội hình CHÍNH THỨC") → so với đội hình mô phỏng/dự kiến đã dùng ở lần phân tích trước (cầu thủ vào/ra, số trùng /11, chỉ số tấn công/phòng ngự so mẫu, cờ mục 27) và nêu rõ thay đổi trong báo cáo; chưa có (hiếm vì đã sát giờ) → ghi "chờ đội hình chính thức", giữ kết quả với đội hình dự kiến.
- Codex đọc các vùng hiện có trên Sheet, so với results/chot_*.json, bỏ ô trùng (null) → kế hoạch ghi cuối. Claude ghi đúng các vùng đó.
- Codex đọc ngược AW150:AW399 các tab liên quan → `khuon/doc_sheet.py aw` → `rules/audit.py` (0 lỗi) + `rules/kiem_lech_tt.py` (ĐÚNG). Claude commit/push engine_/sheet_engine_/khuon/gia, xóa chot_*.json.
- Báo: kèo B/A, TOP từng khung, Ưu tiên, thay đổi so với lần trước, trận chờ đội hình.

## 3. Sau trận – chấm kết quả + RR (khi lịch chấm BẬT hoặc người dùng bảo)
- Codex xác minh kết quả (FotMob; thiếu số liệu → 'Chờ số liệu'), `python3 -B khuon/ket_qua.py --ngay <YYYY-MM-DD> --giai <mã>`: chấm từng kèo (Thắng/Thắng nửa/Hòa(hoàn)/Thua nửa/Thua), RR ngày; lập kế hoạch ghi AZ/BA + bảng RR các tab giải. Vé thật tab 'Kèo đã vào': ghi J/K/L theo mẫu dòng 29; cash-out dùng số tiền thực nhận (cột I). Tách RR mô hình và tiền thực tế.
- Claude ghi → Codex đọc ngược kiểm (giá trị đúng, không nhân đôi) + `kiem_du.py --sau-tran`. Rà bài học theo A1 (kèo cụ thể, số R, bằng chứng). Bài học có nguyên nhân rõ + số liệu → CẬP NHẬT NGAY theo A1 mục 0(k)(1) và QUY_TRINH Bước 5 (người dùng xác nhận 04/12): mục 14 + bộ máy + ca kiểm + ghi A1 6 tab + metadata + đọc ngược, báo người dùng kèm bảng đối chiếu. Đề xuất do RR TUẦN ÂM (mục 0(k)(2)) hoặc đổi ngưỡng/trọng số không xuất phát từ bài học trận cụ thể → chỉ trình, chờ duyệt.
- KHÔNG cập nhật tab 'Tổng kết RR tuần' sau mỗi lượt chấm.

## 4. Tổng kết RR tuần (chỉ khi người dùng ra lệnh)
Codex tổng hợp đúng mẫu tuần (7 phần ở N200, thẻ tính riêng, chấp góc dòng riêng, danh sách review CHỜ DUYỆT) và lập kế hoạch ghi; Claude ghi; Codex đọc ngược kiểm.

## 4a. Chi tiết mẫu Tổng kết RR tuần (chuyển từ lịch 'Tổng kết RR tuần', giữ nguyên yêu cầu)
- Tuần = Thứ Hai → Chủ nhật vừa qua (giờ VN), khóa 'dd/mm–dd/mm/yyyy'. Gộp mọi kèo đã chấm của 6 tab bóng đá (bỏ NBA và 'Kèo đã vào'). RR chung TRỪ THẺ (mục 29); kèo thẻ bảng riêng theo loại trận (cân bằng < 100 / chênh vừa 100–199 / quá lệch ≥ 200 Elo, trận lớn, PL); chấp góc FT (mục 30) dòng riêng.
- Mục 0(k): CHỈ tổng hợp + lập đề xuất 'CHỜ DUYỆT' – không sửa football/rules/*, model.py, corner_style.py, lineup.py, j1/*, d28/*, A1, siêu dữ liệu, ngưỡng, trọng số, tier.
- (A) Bài học đã tự cập nhật trong tuần: `git log -p --since=<đầu tuần> -- football/rules/quy_chuan.md football/rules/engine.py football/model.py football/rules/kiem_thu.py`; mỗi bài học: ngày áp, nội dung, mục A1, số kèo đổi tier/Ưu tiên/TOP + RR, đánh giá giúp/hại/chưa đủ mẫu.
- (B) RR tuần: mục 8 bản thử (a)(b) so 'tier cách cũ'; mục 26e ROI Ưu tiên vs tổng vs không ưu tiên; mục 27 cờ đội hình; mục 28 cờ lối đá góc; kèo chấp A/B; mục 29 ngưỡng chênh Elo kèo thẻ; ghi chú 'Agent Reach'; nhóm âm nhiều/âm 2 tuần liên tiếp.
- (C) Gộp (A)+(B) thành danh sách review: 'vấn đề – số liệu (số kèo, RR, ROI, z) – đề xuất (giữ/sửa/bỏ/bổ sung) – CHỜ DUYỆT'; nói thẳng khi mẫu nhỏ.
- (8) Kiểm 2 lỗ hổng đồng bộ: (a) toàn văn A1 6 tab vs quy_chuan.md (`rules/a1_sync.py results/a1_meta.json <tệp_notes>`); (b) trọng số 40% mô hình / 30% mẫu co / 30% công bằng (thiếu giá cửa kia 55/45): tính lại pm_gia=(evm+1)/odds, pe, EV=pe·odds−1 so ev đã lưu (lệch > 0,001 là lỗi; 'pm' lưu là xác suất ở giá 2,00 – không dùng). Không ảnh hưởng → 1 dòng; có → báo đầu tin.
- (9) Kiểm quy tắc lệch thị trường mục 8: kq.json {"<tab>:<dòng>": BA} → `python3 -B rules/kiem_lech_tt.py results/engine_*.json --kq kq.json`; đối chiếu 3–5 kèo bị chặn trên sheet; RR nhóm bị chặn vs giữ lại vs sát ngưỡng 6–8 điểm; sai → báo đầu tin (CHỜ DUYỆT).
- Ghi tab 'Tổng kết RR tuần': mỗi tuần 2 mục trong ô chọn B1: '<khóa tuần>' = bản tóm tắt 7 phần (1. RR chính trừ thẻ; 2. Theo ngày; 3. Theo loại kèo A/B + Chấp góc FT; 4. Kèo thẻ riêng; 5. Nguyên nhân chính; 6. Bài học đã cập nhật; 7. Review CHỜ DUYỆT), mỗi bảng ≤ ~8 dòng, ý '• ...' ở cột O, ô +/−/% ghi văn bản bắt đầu bằng nháy đơn; '<khóa tuần> • chi tiết' = bảng gốc dài, nối tiếp dưới vùng N:V. Thêm 2 khóa vào data validation B1, đặt B1 = bản tóm tắt. KHÔNG ghi khung A–H.
- Báo người dùng ngắn: 2 lỗ hổng, (9), RR tuần (chung trừ thẻ + thẻ riêng + chấp góc), so tuần trước, bài học đã cập nhật, danh sách review CHỜ DUYỆT. Người dùng duyệt rồi mới sửa theo mục 0(i)(j).
