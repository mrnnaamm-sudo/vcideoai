# Dự án kèo bóng đá (thư mục football/)
- Luôn trả lời người dùng bằng tiếng Việt.
- Mọi yêu cầu phân tích kèo / chốt kèo / chấm kết quả / rút bài học của BẤT KỲ giải nào, ngày nào: làm ĐÚNG theo `football/khuon/QUY_TRINH.md` (5 bước). Không tự nghĩ cách khác, không hỏi lại những gì quy trình đã quy định.
- Quy chuẩn phân tích = ghi chú A1 các tab = `football/rules/quy_chuan.md` = bộ máy (`football/rules/engine.py`, `football/model.py`). Không sửa quy chuẩn ngoài mục 0(i)(j)(k); A1 lệch bộ máy → dừng và báo.
- Google Sheet: "Make money online" (ID 1tsZy2D0UZ3xv0nt0xKVtpeFOLX1sNcVbAUgBjNY6ibE). Tab 'Tổng kết RR tuần' và 'Kèo đã vào' chỉ ghi kết quả. Tab 'Tổng kết RR tuần' chỉ cập nhật 1 lần/tuần ở buổi tổng kết cuối tuần, không cập nhật sau mỗi lượt chấm ngày (RR ngày ghi ở các tab kèo).
- Không đưa khóa API vào kho mã hay vào chat (Odds API: proxy tự gắn khóa, gọi không kèm apiKey).
- Lịch tự động (người dùng 29/11 – sắp hết token): CHỈ chạy (1) check/chốt lại kèo trước giờ đấu mỗi trận có lịch. TẠM TẮT (2) chấm kết quả + RR ngày theo lịch tự động và (3) tổng kết tuần – chỉ làm khi người dùng bảo; bật lại khi người dùng báo. Ngoài loại (1) không tự động làm việc khác. Hết token thì người dùng báo bỏ trận nào; token có lại thì lịch chạy tiếp.
