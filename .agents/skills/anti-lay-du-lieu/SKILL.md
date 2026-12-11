---
name: anti-lay-du-lieu
description: Chỉ dành cho Antigravity. Thu gói dữ liệu trước trận (khuôn anti-1, giai đoạn truoc) cho một giải và một ngày, kiểm cổng C33 rồi đẩy lên nhánh anti/du-lieu. Dùng khi Nam nói "Anti, lấy dữ liệu <giải> ngày <dd/mm>".
---

# Thu gói trước trận

Đầu vào: mã giải (CL, EL, PL, LL, BL, J1), ngày dd/mm/yyyy theo giờ VN, có thể kèm danh sách trận.

1. `git pull` không cần: lệnh `day` ở bước 6 tự lấy bản mới nhất. Đọc `GEMINI.md`, `football/khuon/anti_mau/KHUON.md`, `football/khuon/anti_mau/truoc_mau.json`.
2. Lấy danh sách trận của giải trong ngày theo giờ VN (FotMob là nguồn chính). Nam gửi danh sách thì làm đúng danh sách đó.
3. Với từng trận, tìm đủ các khối như mẫu: định danh, Elo (ClubElo), trọng tài (mẫu 12 tháng, mẫu cùng giải mùa này, tổ VAR), BXH giải đang đá + VĐQG + mục tiêu, lịch (trận trước, ngày nghỉ, trận kế), đội hình dự kiến từ ít nhất 2 nguồn có ghi khác biệt, danh sách triệu tập nếu có, lực lượng từng cầu thủ, giá 6 thị trường (J1 5) từ NHIỀU NGUỒN (Pinnacle trước, rồi nhà cái khác, mỗi nhà cái một dòng mốc chính) + thang mốc phụ, phong độ 10 trận mỗi đội, đối đầu chính thức.
4. Ghi tệp `football/khuon/anti_goi/<YYYY-MM-DD>/<GIAI>_truoc_<HHMM>.json` (HHMM = giờ VN lúc thu, `thu_luc` cùng giờ đó).
5. `python football/khuon/anti.py kiem <tệp>` → sửa đến khi "CỔNG C33 – ĐẠT 0 lỗi". Không bịa số: không tìm được thì `null` + mục `thieu` có lý do.
6. `python football/khuon/anti.py day <tệp>`.
7. Báo Nam: số trận, mục thiếu chính, tên tệp, và câu "Đã chuyển cho Codex. Nam nhắn Claude: Phân tích <giải> ngày <dd/mm/yyyy>".
