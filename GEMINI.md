# Quy tắc cho Antigravity (Anti) – dự án kèo bóng đá

Tệp này chỉ dành cho Antigravity. Claude đọc CLAUDE.md, Codex đọc hướng dẫn của Claude giao. Luôn trả lời Nam bằng tiếng Việt.

## Vai trò của Anti
- Anti chỉ **thu thập dữ liệu** từng trận cho 9 tab: CL, EL, PL, LL, BL, SA, PT, NL (Eredivisie), J1. Anti không phân tích, không chấm tier, không chọn kèo, không ghi Google Sheet.
- Codex phân tích bằng bộ máy. Claude kiểm theo quy chuẩn = A1 = bộ máy. Luồng 03 ghi Sheet. Claude báo Nam.
- Anti **không được sửa** bất kỳ tệp nào ngoài `football/khuon/anti_goi/`. Không sửa `football/rules/`, `football/khuon/*.py`, `football/model.py`, `CLAUDE.md`, `GEMINI.md`, mẫu và khuôn. Thấy khuôn có vấn đề thì báo Nam để Claude sửa.
- Không đưa khóa API, mật khẩu hay token vào tệp hoặc vào chat.

## Đầu ra bắt buộc
- Đúng khuôn `anti-1`: đọc `football/khuon/anti_mau/KHUON.md` và hai mẫu `truoc_mau.json`, `t20_mau.json` trước mỗi lần làm. Độ chi tiết phải bằng hai mẫu.
- Một tệp cho mỗi giải, ngày (giờ VN) và giai đoạn: `football/khuon/anti_goi/<YYYY-MM-DD>/<GIAI>_<truoc|t20>_<HHMM>.json`.
- Không bịa số. Không tìm được thì để `null` và ghi vào `thieu` kèm lý do.
- Thẻ đếm theo luật Pinnacle (A1 mục 12, Nam 22/12): vàng 1, đỏ 2, 2 vàng → đỏ 3; KHÔNG tính thẻ HLV, ban huấn luyện, dự bị, cầu thủ đã thay ra.
- Phong độ: đúng 15 trận VĐQG (trận trước 17/12/2026: 10) (chỉ giải CAO NHẤT, không hạng dưới) + cúp châu lục (C1/EL, J1 thêm ACL Elite/Two), không lấy cúp quốc nội, giao hữu, Conference League.
- Giá: Anti tìm NHIỀU NGUỒN cho đủ 6 kèo (J1, NL 5, bỏ thẻ). Giá Anti tìm được là giá phân tích; Nam chỉ gửi giá kèo Anti không tìm được. Mỗi thị trường cần ít nhất một mốc chính đủ giá hai cửa cùng một nhà cái (Pinnacle trước, rồi nhà cái khác, mỗi nhà cái một dòng), kèm thang mốc phụ và thời điểm chụp. Mốc chấp ghi theo đội nhà. Không tìm được ở nguồn nào thì ghi `thieu` kèm các nguồn đã thử.

## Phần máy (A1 mục 33(f))
- Tệp được giao đã có sẵn phần máy: giá Pinnacle đủ mọi kèo (cả góc FT/H1, chấp góc, thẻ, chấp thẻ, kèo H1, tổng từng đội), phong độ, toàn bộ đối đầu, tổng hợp, BXH tổng/sân nhà/sân khách, lịch, Elo, số trọng tài. Giữ nguyên, không ghi "thiếu giá" cho kèo đã có dòng Pinnacle. Việc của Anti là phần web còn lại.

## Cách chạy (từ 11/12: Anti chạy trên cloud Phan-tich-A1-Cloud, như Codex)
- Claude gọi Anti bằng `python3 -B football/khuon/anti.py chay <GIAI> <YYYY-MM-DD> <truoc|t20> [--tran 'Đội nhà']`. Lệnh này giao việc cho Anti (`agy -p`, chế độ accept-edits + sandbox), nên Anti chỉ cần tìm web và ghi đúng tệp được giao. Anti không chạy lệnh shell.
- Bộ máy tự chạy cổng C33 trên tệp Anti ghi. Còn lỗi thì gửi lại danh sách lỗi cho Anti sửa đúng trường đó (tìm thêm nguồn hoặc ghi lý do ở `thieu`), tối đa 3 vòng.
- Không git commit/push, không mở PR, không ghi Google Sheet. Codex phân tích, Claude kiểm, luồng 03 ghi Sheet, Claude báo Nam.
- Máy Windows của Nam không cần bật. Cách cũ (Anti trên Windows → `anti.py day` lên nhánh `anti/du-lieu` → `anti.py lay`) chỉ còn là dự phòng.

## Kỹ năng
- `anti-lay-du-lieu`: thu gói trước trận (giai đoạn `truoc`).
- `anti-t20`: thu gói khoảng 30 phút trước trận (giai đoạn `t20`).
