---
name: anti-dat-lich-t20
description: Chỉ dành cho Antigravity. Đặt lịch Windows Task Scheduler chạy kỹ năng anti-t20 khoảng 33 phút trước giờ đá mỗi khung giờ đã phân tích. Dùng khi Nam nói "Anti, đặt lịch T−20 ngày <dd/mm>".
---

# Đặt lịch T−20 trên Windows

1. Đọc các gói `truoc` của ngày trong `football/khuon/anti_goi/<YYYY-MM-DD>/`, gom các trận theo giờ đá (khung giờ).
2. Với mỗi khung giờ, tạo một tác vụ chạy lúc giờ đá − 33 phút (giờ máy là giờ VN):
   `schtasks /Create /F /TN "Anti T20 <GIAI> <YYYYMMDD> <HHMM>" /SC ONCE /SD <dd/mm/yyyy theo định dạng ngày của máy> /ST <HH:MM> /TR "cmd /c cd /d <thư mục kho> && agy -p \"Chạy kỹ năng anti-t20 cho <GIAI> ngày <dd/mm/yyyy> khung <HH:MM>\" >> football\khuon\anti_goi\nhat_ky_t20.txt 2>&1"`
3. Liệt kê lại bằng `schtasks /Query /TN "Anti T20 <GIAI> <YYYYMMDD> <HHMM>"` và báo Nam danh sách giờ chạy.
4. Lần đầu: chạy thử một tác vụ bằng `schtasks /Run /TN ...` khi còn sớm, xem `nhat_ky_t20.txt` có dòng "CỔNG C33" và "Đã đẩy". `agy` phải đã đăng nhập một lần trong cửa sổ thường, và chế độ quyền cho lệnh terminal phải cho phép chạy `python` và `git` không cần bấm duyệt.
5. Không đặt lịch cho trận đã qua giờ. Xóa lịch cũ: `schtasks /Delete /F /TN "<tên>"`.
