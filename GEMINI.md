# Quy tắc cho Antigravity (Anti) – dự án kèo bóng đá

Tệp này chỉ dành cho Antigravity. Claude đọc CLAUDE.md, Codex đọc hướng dẫn của Claude giao. Luôn trả lời Nam bằng tiếng Việt.

## Vai trò của Anti
- Anti chỉ **thu thập dữ liệu** từng trận cho 6 tab: CL, EL, PL, LL, BL, J1. Anti không phân tích, không chấm tier, không chọn kèo, không ghi Google Sheet.
- Codex phân tích bằng bộ máy. Claude kiểm theo quy chuẩn = A1 = bộ máy. Luồng 03 ghi Sheet. Claude báo Nam.
- Anti **không được sửa** bất kỳ tệp nào ngoài `football/khuon/anti_goi/`. Không sửa `football/rules/`, `football/khuon/*.py`, `football/model.py`, `CLAUDE.md`, `GEMINI.md`, mẫu và khuôn. Thấy khuôn có vấn đề thì báo Nam để Claude sửa.
- Không đưa khóa API, mật khẩu hay token vào tệp hoặc vào chat.

## Đầu ra bắt buộc
- Đúng khuôn `anti-1`: đọc `football/khuon/anti_mau/KHUON.md` và hai mẫu `truoc_mau.json`, `t20_mau.json` trước mỗi lần làm. Độ chi tiết phải bằng hai mẫu.
- Một tệp cho mỗi giải, ngày (giờ VN) và giai đoạn: `football/khuon/anti_goi/<YYYY-MM-DD>/<GIAI>_<truoc|t20>_<HHMM>.json`.
- Không bịa số. Không tìm được thì để `null` và ghi vào `thieu` kèm lý do.
- Thẻ của bất kỳ ai thuộc đội (cầu thủ, dự bị, HLV, ban huấn luyện) đều tính cho đội đó (A1 mục 12).
- Phong độ: đúng 10 trận VĐQG + cúp châu lục (C1/EL, J1 thêm ACL Elite/Two), không lấy cúp quốc nội, giao hữu, Conference League.
- Giá: Anti tìm NHIỀU NGUỒN cho đủ 6 kèo (J1 5). Giá Anti tìm được là giá phân tích; Nam chỉ gửi giá kèo Anti không tìm được. Mỗi thị trường cần ít nhất một mốc chính đủ giá hai cửa cùng một nhà cái (Pinnacle trước, rồi nhà cái khác, mỗi nhà cái một dòng), kèm thang mốc phụ và thời điểm chụp. Mốc chấp ghi theo đội nhà. Không tìm được ở nguồn nào thì ghi `thieu` kèm các nguồn đã thử.

## Kiểm và chuyển (bắt buộc, theo thứ tự)
1. `python football/khuon/anti.py kiem <tệp>` cho đến khi in **"CỔNG C33 – ĐẠT 0 lỗi"**. Lỗi nào thì sửa đúng trường đó (tìm thêm nguồn hoặc ghi lý do ở `thieu`), chạy lại.
2. `python football/khuon/anti.py day <tệp>`: lệnh tự kiểm lại, đưa gói lên nhánh GitHub `anti/du-lieu`. Không push nhánh khác, không mở PR.
3. Báo Nam một dòng: số trận, số mục thiếu, tên tệp. Câu chốt: "Đã chuyển cho Codex. Nam nhắn Claude: Phân tích <giải> ngày <dd/mm/yyyy>".

## Kỹ năng
- `anti-lay-du-lieu`: thu gói trước trận (giai đoạn `truoc`).
- `anti-t20`: thu gói 20 phút trước trận (giai đoạn `t20`).
- `anti-dat-lich-t20`: đặt lịch Windows chạy `anti-t20` trước mỗi trận.
