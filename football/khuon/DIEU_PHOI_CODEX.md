# ĐIỀU PHỐI CLAUDE → CODEX (người dùng 01/12/2026) – dùng cho LỆNH TỰ ĐỘNG và LỆNH GỬI TAY
Claude = điều phối (chuyển dữ liệu, GHI Google Sheets các vùng Codex chỉ định, commit/push). Codex = worker (đọc Sheet bằng connector Google Drive/Sheets của nó, kiểm A1, chạy bộ máy, chấm kèo, tính RR, lập kế hoạch ghi, audit). Không sửa A1, mã, ngưỡng, trọng số khi người dùng chưa yêu cầu.

## 0. Chuẩn bị (mỗi lượt)
- `codex --version` – thiếu → `npm install --global @openai/codex`. `codex login status` – chưa đăng nhập → DỪNG, báo 1 dòng "Codex chưa đăng nhập" (người dùng phải xác nhận `codex login --device-auth`).
- Gọi Codex: `cd /home/user/vcideoai && codex exec --sandbox workspace-write -c sandbox_workspace_write.network_access=true "<nhiệm vụ>" </dev/null` (LUÔN đóng stdin). Codex lỗi → báo ngắn bước bị kẹt + dòng lỗi.
- Năng lực đã kiểm (01/12): Codex ĐỌC được Sheet qua connector; GHI bị chặn ("MCP tool call requires approval, but approval policy is never") → Claude ghi. Lượt nào Codex ghi được thì để Codex làm xuyên suốt tới bước kiểm cuối.

## 1. Kiểm A1 = bộ máy (đầu mọi lượt)
Codex đọc ghi chú A1 + siêu dữ liệu `quy_chuan_a1` của 6 tab giải (Champions League, Europa League, Ngoại hạng Anh, La Liga, Bundesliga, J1 League) – nếu connector không đọc được ghi chú thì Claude đọc (get_spreadsheet, kết quả lớn tự lưu tệp) và đưa tệp tạm ngoài repo. Codex so toàn văn từng byte với football/rules/quy_chuan.md + `cd football && python3 -B rules/a1_sync.py <a1_meta>` + `python3 -B rules/kiem_thu.py`. Lệch/thiếu → DỪNG, báo tab/mục/tệp.

## 2. Chốt trước trận (60 phút trước khung giờ) – mọi trận của khung
- Chưa có results/engine_<dd-mm>.json (chưa phân tích ban đầu) → không làm gì, báo 1 dòng.
- Codex: `A1_META=<a1_meta> python3 -B khuon/chot.py --ngay <YYYY-MM-DD> --tran <MÃ:đội,...> --so-do <so_do> --nguon 'Pinnacle <dd/mm hh:mm> (pinnacle.com)'` (giá mới Pinnacle + nguồn dự phòng; ghi nguồn + thời điểm). Kiểm đội hình: BK có 'đội hình CHÍNH THỨC'? Chưa → ghi trạng thái 'chờ đội hình chính thức' trong báo cáo và Claude đặt 1 lần kiểm lại (send_later) ~20 phút trước giờ đá chỉ cho các trận đó.
- Codex đọc các vùng hiện có trên Sheet, so với results/chot_*.json, bỏ ô trùng (null) → kế hoạch ghi cuối. Claude ghi đúng các vùng đó.
- Codex đọc ngược AW150:AW249 các tab liên quan → `khuon/doc_sheet.py aw` → `rules/audit.py` (0 lỗi) + `rules/kiem_lech_tt.py` (ĐÚNG). Claude commit/push engine_/sheet_engine_/khuon/gia, xóa chot_*.json.
- Báo: kèo B/A, TOP từng khung, Ưu tiên, thay đổi so với lần trước, trận chờ đội hình.

## 3. Sau trận – chấm kết quả + RR (khi lịch chấm BẬT hoặc người dùng bảo)
- Codex xác minh kết quả (FotMob; thiếu số liệu → 'Chờ số liệu'), `python3 -B khuon/ket_qua.py --ngay <YYYY-MM-DD> --giai <mã>`: chấm từng kèo (Thắng/Thắng nửa/Hòa(hoàn)/Thua nửa/Thua), RR ngày; lập kế hoạch ghi AZ/BA + bảng RR các tab giải. Vé thật tab 'Kèo đã vào': ghi J/K/L theo mẫu dòng 29; cash-out dùng số tiền thực nhận (cột I). Tách RR mô hình và tiền thực tế.
- Claude ghi → Codex đọc ngược kiểm (giá trị đúng, không nhân đôi) + `kiem_du.py --sau-tran`. Rà bài học theo A1 (kèo cụ thể, số R, bằng chứng); đề xuất đổi quy chuẩn → trình người dùng, không tự sửa.
- KHÔNG cập nhật tab 'Tổng kết RR tuần' sau mỗi lượt chấm.

## 4. Tổng kết RR tuần (chỉ khi người dùng ra lệnh)
Codex tổng hợp đúng mẫu tuần (7 phần ở N200, thẻ tính riêng, chấp góc dòng riêng, danh sách review CHỜ DUYỆT) và lập kế hoạch ghi; Claude ghi; Codex đọc ngược kiểm.
