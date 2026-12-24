---
name: anti-t20
description: Chỉ dành cho Antigravity. Thu gói T−20 (khuôn anti-1, giai đoạn t20) cho các trận sắp đá: kèo và giá sát giờ, giá ở đúng mốc đã phân tích, đội hình chính thức. Ghi đúng tệp được giao; bộ máy tự kiểm C33. Dùng khi lịch T−20 gọi hoặc Nam nói "Anti, T−20 <giải> <đội nhà>".
---

# Thu gói T−20

Chạy trong khoảng 35 đến 25 phút trước giờ đá (giờ VN). Gói chụp sớm hơn 35 phút bị cổng C33.2 chặn.

1. Đọc `football/khuon/anti_mau/KHUON.md` và `football/khuon/anti_mau/t20_mau.json`.
2. Mốc gốc: lấy từ gói `truoc` gần nhất của trận trong `football/khuon/anti_goi/<ngày>/` , hoặc theo mốc Nam đã gửi. Mốc Nam gửi luôn đứng trước.
3. Với từng trận của khung: chụp lại giá 6 thị trường (J1, NL 5, bỏ thẻ) từ nhiều nguồn (Pinnacle trước, rồi nhà cái khác): mốc chính hiện tại + thang mốc phụ; với mỗi thị trường điền `t20.keo_goc` gồm `moc_goc`, `gia_moc_goc` (giá ở đúng mốc gốc, đọc từ thang mốc phụ), `moc_chinh_hien_tai`, `gia_moc_chinh`, `lech`.
4. Đội hình chính thức đủ 11 + 11, dự bị, danh sách vắng; trọng tài + VAR; tin lực lượng mới. XI chưa công bố thì ghi `thieu` với lý do và giờ dự kiến.
5. Các khối còn lại (Elo, BXH, lịch) chép từ gói `truoc` nếu không đổi. Gói t20 không cần phong độ và đối đầu.
6. Ghi `football/khuon/anti_goi/<YYYY-MM-DD>/<GIAI>_t20_<HHMM>.json`. Không chạy lệnh shell: bộ máy tự chạy cổng C33 và gửi lại lỗi nếu có (khi chạy trên cloud bằng `anti.py chay`).
7. Báo một dòng: trận, giờ chụp giá, kèo đổi mốc, XI chính thức có/chưa.
