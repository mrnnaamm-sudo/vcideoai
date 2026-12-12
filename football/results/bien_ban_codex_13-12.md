# Biên bản Codex — 13/12/2026 (giờ Việt Nam)

- Đã đọc toàn văn `rules/quy_chuan.md`, SHA-256 rút gọn `59f07fc7a40d`. A1 khớp metadata 6 tab đã lưu. 249 ca kiểm ý nghĩa ĐẠT.
- C33 nhận 4 gói với 19 trận. ClubElo tải 1.702 đội, 0 thay đổi Elo và 0 trang lỗi.
- Lượt gộp LL, BL, J1, PL **ĐẠT 0 lỗi**, 19 trận, 107 kèo, **13.217 ô** và một mục yêu cầu cập nhật cấu hình trong kế hoạch. Không có tab bị chặn. Hồ sơ `engine_13-12.json` và `sheet_engine_13-12.json` chứa đủ bốn tab.
- Phạm vi xác nhận: PL 5 + LL 4 + BL 3 + J1 7 = **19 trận**. Con số 25 nêu trong yêu cầu cao hơn 6 trận so với danh sách giao, bốn gói Anti và lịch bộ máy nạp. Không có định danh cho sáu trận bổ sung trong các đầu vào này.
- Dùng bản đọc và sơ đồ có sẵn. Không đọc lại hoặc ghi Google Sheet. Kế hoạch và hồ sơ lưu trong `results/`. J1 phân tích 5 thị trường mỗi trận theo mục 29(g), toàn bộ 35 kèo J1 tier C, có lưu lý do thiếu nguồn lực lượng ở cả 7 trận.
- Kèo chờ giá: **Thẻ FT Atlético Madrid – Valencia (20:00)** và **Thẻ FT Deportivo A Coruña – Athletic Club (22:15)**. Cả hai có mốc tham chiếu Tài 4,5 của mô hình, giá và EV để trống.
- Lưu ý vận hành: bản làm việc có sẵn thay đổi trong `khuon/anti_may.py` liên quan đến chuẩn hóa tên đội trong cửa Pinnacle. Lượt này chạy trên bản được giao.

## TOP theo khung giờ

| Giờ VN | TOP 1 | TOP 2 |
|---|---|---|
| 00:30 | Borussia Mönchengladbach – Eintracht Frankfurt · Tài 4,5 góc H1 @1,769 · B · EV +5,8% | Málaga – Barcelona · Xỉu 4 bàn FT @2,02 · B · EV +6,8% |
| 03:00 | Real Betis – Racing Santander · Xỉu 3,75 bàn FT @1,943 · A · EV +12,4% | Real Betis – Racing Santander · Xỉu 5 góc H1 @1,943 · B · EV +6,5% |
| 11:00 | — | — |
| 12:00 | — | — |
| 13:00 | — | — |
| 20:00 | — | — |
| 21:00 | Brighton & Hove Albion – Everton · Xỉu 2,75 bàn FT @1,98 · B · EV +6,0% | — |
| 21:30 | Mainz 05 – Freiburg · Freiburg +0,25 FT @1,813 · B · EV +6,8% | — |
| 22:15 | — | — |
| 23:30 | Coventry City – Aston Villa · Coventry City +0,5 FT @1,893 · B · EV +10,0% | — |

## Từng trận và thị trường

P mô hình là giá trị `pm` trong engine. EV là EV theo xác suất ước tính của bộ máy. Mốc kèo chấp ghi theo cửa chọn. Nguồn giá ghi theo thời điểm VN, tất cả ảnh chụp ngày 12/12. H2H từng kèo lần lượt ghi toàn mẫu và cùng sân khi có số liệu.

Đối chiếu theo ID trận. Phong độ so bàn H1/FT, góc FT, tổng góc H1, vàng/đỏ, xG/xGA, sút và sút trúng khi có hàng phong độ. H2H Anti lưu mẫu rộng hơn, máy dùng tối đa 10 trận theo §31 và chuẩn hóa chỉ tiêu khi chấm. Số thẻ đối chiếu là phép cộng từ vàng/đỏ Anti, còn máy áp quy tắc mục 12 khi có tình huống thẻ. Chênh lệch được ghi theo các dòng trùng ID. Cả 38 mẫu phong độ theo đội đều khớp đủ 10 ID trận. Số thẻ là chênh lệch thường gặp, ví dụ Manchester City gặp Arsenal (FM-5795525), Anti ghi vàng 4–4, máy ghi 4–5 theo góc nhìn Manchester City. Hồ sơ giữ số bộ máy.

## PL — PL_truoc_1501.json

### 00:30 — Manchester City – Chelsea

- **Ưu tiên** KHÔNG VÀO
- **Trọng tài** Samuel Barrott (12 tháng, 48 trận, vàng 3,63 so TB giải 3,87, 2 đỏ, 19,73 lỗi/trận, TRUNG BÌNH)
- **Lực lượng / XI dự kiến** Manchester City: chấn thương: không • treo giò: không • nghi ngờ: không trụ cột (+1 ít ra sân) • đội hình dự kiến 4-2-3-1, trụ cột có thể dự bị: Iliman Ndiaye  /  Chelsea: chấn thương: không trụ cột (+4 ít ra sân) • treo giò: không • nghi ngờ: không trụ cột (+1 ít ra sân) • đội hình dự kiến 4-2-3-1, trụ cột có thể dự bị: Wesley Fofana, Estêvão. XI chính thức chưa công bố.
- **Đội hình mô phỏng** Manchester City 4-2-3-1 (mô phỏng + XI dự kiến): tấn công 1,01 (tương đương mẫu) • phòng ngự 1,01 (tương đương mẫu) • tổng 1,01 (tương đương mẫu) • khớp XI dự kiến 10/11 • trụ cột có thể dự bị: Iliman Ndiaye  /  Chelsea 4-2-3-1 (mô phỏng + XI dự kiến): tấn công 1,04 (tương đương mẫu) • phòng ngự 0,98 (tương đương mẫu) • tổng 1,02 (tương đương mẫu) • khớp XI dự kiến 9/11 • trụ cột có thể dự bị: Wesley Fofana, Estêvão
- **BXH và lịch** Manchester City #2 (27 điểm) (Premier League), nghỉ 3,9 ngày, Premier League gặp Hull ngày 19/12 (sau 6 ngày), cờ mệt / Chelsea #7 (22 điểm) (Premier League), nghỉ 7,2 ngày, Premier League gặp Aston Villa ngày 22/12 (sau 9 ngày).
- **Đối đầu** H2H 5 năm: 10 trận • Manchester City 7T-3H-0B • TB 2,8 bàn • 9,0 góc • 4,6 thẻ • Cờ: KHẮC TINH, DỚP SÂN NHÀ.
- **Anti ↔ máy** Phong độ trùng ID nhà/khách 10/10 Anti, 10 máy · 10/10 Anti, 10 máy. Manchester City (vàng khác số 1) / Chelsea (vàng khác số 5, đỏ khác số 3). Trọng tài Anti ↔ máy: khớp các trường chung. H2H Anti lưu 44 trận (13 trong 5 năm), máy lưu 10 (10 trong 5 năm trước lọc tỷ số 90 phút), trùng 10 ID · thẻ quy đổi khác số 2.

| Thị trường | Cửa và mốc | Giá | Nguồn · giờ VN | P mô hình | EV | Tier | Lý do | H2H |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | Chelsea +1 FT | 1,87 | Pinnacle / Anti · 15:01:59 12/12 | 65,5% | +14,9% | C+ | §8 lệch thị trường 9.3 điểm > 8 → tối đa C+ | 3/7 (43%) • cùng sân 2/4 (50%) |
| T/X bàn FT | Xỉu 3,25 bàn FT | 1,935 | Pinnacle / Anti · 15:01:59 12/12 | 63,7% | +8,4% | C | mẫu co 51% chưa hơn hòa vốn 52% đủ 3 điểm | 6,5/10 (65%) • cùng sân 4/6 (67%) |
| T/X góc FT | Xỉu 10 góc FT | 2,00 | Pinnacle / Anti · 15:01:59 12/12 | 52,7% | -3,9% | C | mẫu không nghiêng hơn thị trường | 6/9 (67%) • cùng sân 3/5 (60%) |
| T/X góc H1 | Xỉu 4,5 góc H1 | 1,99 | Pinnacle / Anti · 15:01:59 12/12 | 54,3% | -1,1% | C | mẫu không nghiêng hơn thị trường | 4/9 (44%) • cùng sân 2/5 (40%) |
| T/X thẻ FT | Tài 4 thẻ FT | 1,84 | Pinnacle / Anti · 15:01:59 12/12 | 50,7% | -2,0% | C | T1: mô hình lệch thị trường < 5 điểm | 4/6 (67%) • cùng sân 3/4 (75%) |
| Chấp góc FT | Chelsea +2,5 góc FT | 1,935 | Pinnacle / Anti · 15:01:59 12/12 | 76,4% | +23,6% | C+ | §8 lệch thị trường 14.9 điểm > 8 → tối đa C+ | 5/10 (50%) • cùng sân 2/6 (33%) |

### 21:00 — Arsenal – AFC Bournemouth

- **Ưu tiên** KHÔNG VÀO
- **Trọng tài** Andy Madley (12 tháng, 43 trận, vàng 3,40 so TB giải 3,87, 5 đỏ, 22,95 lỗi/trận, NHẸ TAY)
- **Lực lượng / XI dự kiến** Arsenal: chấn thương: không trụ cột (+1 ít ra sân) • treo giò: không • nghi ngờ: không • đội hình dự kiến 4-2-3-1, trụ cột có thể dự bị: Piero Hincapié, Viktor Gyökeres  /  AFC Bournemouth: chấn thương: không trụ cột (+2 ít ra sân) • treo giò: không • nghi ngờ: không • đội hình dự kiến 4-2-3-1, trụ cột có thể dự bị: Ryan Christie. XI chính thức chưa công bố.
- **Đội hình mô phỏng** Arsenal 4-2-3-1 (mô phỏng + XI dự kiến): tấn công 1,03 (tương đương mẫu) • phòng ngự 1,02 (tương đương mẫu) • tổng 1,03 (tương đương mẫu) • khớp XI dự kiến 9/11 • trụ cột có thể dự bị: Piero Hincapié, Viktor Gyökeres  /  AFC Bournemouth 4-2-3-1 (mô phỏng + XI dự kiến): tấn công 1,06 (tương đương mẫu) • phòng ngự 1,08 (tương đương mẫu) • tổng 1,07 (tương đương mẫu) • khớp XI dự kiến 10/11 • trụ cột có thể dự bị: Ryan Christie
- **BXH và lịch** Arsenal #1 (31 điểm) (Premier League), nghỉ 3,8 ngày, Premier League gặp Man United ngày 20/12 (sau 7 ngày), cờ mệt / AFC Bournemouth #8 (22 điểm) (Premier League), nghỉ 2,8 ngày, Premier League gặp Coventry ngày 19/12 (sau 6 ngày), cờ mệt.
- **Đối đầu** H2H 5 năm: 8 trận • Arsenal 5T-0H-3B • TB 3,5 bàn • 10,4 góc • 3,1 thẻ • Cờ: CẦU TÀI.
- **Anti ↔ máy** Phong độ trùng ID nhà/khách 10/10 Anti, 10 máy · 10/10 Anti, 10 máy. Arsenal (vàng khác số 2) / AFC Bournemouth (vàng khác số 3, đỏ khác số 2). Trọng tài Anti ↔ máy: khớp các trường chung. H2H Anti lưu 19 trận (8 trong 5 năm), máy lưu 10 (8 trong 5 năm trước lọc tỷ số 90 phút), trùng 10 ID · bàn H1 chỉ Anti 2, góc FT chỉ Anti 2, thẻ quy đổi chỉ Anti 2, tổng góc H1 chỉ máy 2.

| Thị trường | Cửa và mốc | Giá | Nguồn · giờ VN | P mô hình | EV | Tier | Lý do | H2H |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | AFC Bournemouth +0,75 FT | 2,10 | Pinnacle / Anti · 15:01:59 12/12 | 65,9% | +21,2% | C+ | §8 lệch thị trường 11.2 điểm > 8 → tối đa C+ | 3/8 (38%) • cùng sân 2/4 (50%) |
| T/X bàn FT | Tài 2,75 bàn FT | 2,03 | Pinnacle / Anti · 15:01:59 12/12 | 53,1% | -1,7% | C | mẫu không nghiêng hơn thị trường | 5/8 (62%) • cùng sân 2,5/4 (62%) |
| T/X góc FT | Xỉu 9,5 góc FT | 2,03 | Pinnacle / Anti · 15:01:59 12/12 | 47,9% | -3,5% | C | mô hình ngược chiều | 3/8 (38%) • cùng sân 2/4 (50%) |
| T/X góc H1 | Tài 4,5 góc H1 | 1,893 | Pinnacle / Anti · 15:01:59 12/12 | 54,0% | -5,3% | C | mẫu không nghiêng hơn thị trường | 4/8 (50%) • cùng sân 1/4 (25%) |
| T/X thẻ FT | Tài 3,5 thẻ FT | 1,833 | Pinnacle / Anti · 15:01:59 12/12 | 62,2% | +6,5% | C | Đạt T1, khóa A/B theo T3 · QUÁ LỆCH (chênh 215), tối đa C | 4/8 (50%) • cùng sân 2/4 (50%) |
| Chấp góc FT | AFC Bournemouth +2,5 góc FT | 1,87 | Pinnacle / Anti · 15:01:59 12/12 | 69,8% | +14,5% | C+ | §8 lệch thị trường 10.5 điểm > 8 → tối đa C+ | 5/8 (62%) • cùng sân 1/4 (25%) |

### 21:00 — Brighton & Hove Albion – Everton

- **Ưu tiên** 1. Xỉu 2,75 bàn FT @1,98 · B · EV +6,0%
- **Trọng tài** Darren England (12 tháng, 45 trận, vàng 4,22 so TB giải 3,87, 2 đỏ, 22,31 lỗi/trận, TRUNG BÌNH)
- **Lực lượng / XI dự kiến** Brighton & Hove Albion: chấn thương: không trụ cột (+6 ít ra sân) • treo giò: Chema Andrés • nghi ngờ: không • đội hình dự kiến 4-2-3-1, trụ cột có thể dự bị: Olivier Boscagli, Charalampos Kostoulas  /  Everton: chấn thương: không trụ cột (+1 ít ra sân) • treo giò: không • nghi ngờ: không • đội hình dự kiến 4-2-3-1, trụ cột có thể dự bị: James Tarkowski, Harrison Armstrong. XI chính thức chưa công bố.
- **Đội hình mô phỏng** Brighton & Hove Albion 4-2-3-1 (mô phỏng + XI dự kiến): tấn công 0,98 (tương đương mẫu) • phòng ngự 1,04 (tương đương mẫu) • tổng 1,01 (tương đương mẫu) • khớp XI dự kiến 9/11 • trụ cột có thể dự bị: Olivier Boscagli, Charalampos Kostoulas  /  Everton 4-2-3-1 (mô phỏng + XI dự kiến): tấn công 1,06 (tương đương mẫu) • phòng ngự 0,94 (tương đương mẫu) • tổng 1,01 (tương đương mẫu) • khớp XI dự kiến 9/11 • trụ cột có thể dự bị: James Tarkowski, Harrison Armstrong
- **BXH và lịch** Brighton & Hove Albion #4 (24 điểm) (Premier League), nghỉ 7,9 ngày, Premier League gặp Ipswich ngày 20/12 (sau 7 ngày) / Everton #13 (18 điểm) (Premier League), nghỉ 7 ngày, Premier League gặp Nottm Forest ngày 20/12 (sau 7 ngày).
- **Đối đầu** H2H 5 năm: 9 trận • Brighton & Hove Albion 3T-3H-3B • TB 3,1 bàn • 9,2 góc • 5,3 thẻ • Cờ: CẦU XỈU.
- **Anti ↔ máy** Phong độ trùng ID nhà/khách 10/10 Anti, 10 máy · 10/10 Anti, 10 máy. Brighton & Hove Albion (vàng khác số 2, đỏ khác số 1) / Everton (vàng khác số 4, đỏ khác số 2). Trọng tài Anti ↔ máy: khớp các trường chung. H2H Anti lưu 18 trận (9 trong 5 năm), máy lưu 10 (9 trong 5 năm trước lọc tỷ số 90 phút), trùng 10 ID · bàn H1 chỉ Anti 1, góc FT chỉ Anti 1, thẻ quy đổi chỉ Anti 1, tổng góc H1 chỉ máy 1, thẻ quy đổi khác số 1.

| Thị trường | Cửa và mốc | Giá | Nguồn · giờ VN | P mô hình | EV | Tier | Lý do | H2H |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | Everton +0,75 FT | 2,01 | Pinnacle / Anti · 15:01:59 12/12 | 52,1% | +2,4% | C | mẫu co 52% chưa hơn hòa vốn 50% đủ 3 điểm | 6/9 (67%) • cùng sân 4/4 (100%) |
| T/X bàn FT | Xỉu 2,75 bàn FT | 1,98 | Pinnacle / Anti · 15:01:59 12/12 | 54,3% | +6,0% | B | Mẫu 65,0%, hòa vốn 50,5%, kỳ vọng 2,7 bàn | 5/9 (56%) • cùng sân 3/4 (75%) |
| T/X góc FT | Xỉu 10 góc FT | 1,98 | Pinnacle / Anti · 15:01:59 12/12 | 48,1% | -4,1% | C | mô hình ngược chiều | 5/8 (62%) • cùng sân 1/3 (33%) |
| T/X góc H1 | Xỉu 4,5 góc H1 | 1,962 | Pinnacle / Anti · 15:01:59 12/12 | 44,9% | -4,9% | C | mô hình ngược chiều | 6/9 (67%) • cùng sân 3/4 (75%) |
| T/X thẻ FT | Tài 4 thẻ FT | 1,917 | Pinnacle / Anti · 15:01:59 12/12 | 67,2% | +7,7% | C+ | Đạt T1, khóa A/B theo T3 | 5/7 (71%) • cùng sân 3/4 (75%) |
| Chấp góc FT | Everton +3 góc FT | 1,847 | Pinnacle / Anti · 15:01:59 12/12 | 66,7% | +13,4% | C | §8 lệch thị trường 10.0 điểm > 8 → tối đa C+ · §30(c) cờ phản bác: Brighton & Hove Albion tạt 22/trận gặp đối thủ cho tạt 23/trận, dự kiến 6.2 góc → NHIỀU GÓC CHO Brighton & Hove Albion (bất lợi Xỉu góc) | 4/8 (50%) • cùng sân 0/3 (0%) |

### 21:00 — Sunderland – Nottingham Forest

- **Ưu tiên** KHÔNG VÀO
- **Trọng tài** Robert Jones (12 tháng, 38 trận, vàng 3,84 so TB giải 3,87, 0 đỏ, 23,32 lỗi/trận, TRUNG BÌNH)
- **Lực lượng / XI dự kiến** Sunderland: chấn thương: Enzo Le Fée, Granit Xhaka (+2 ít ra sân) • treo giò: không trụ cột (+1 ít ra sân) • nghi ngờ: Noah Sadiki (+3 ít ra sân) • đội hình dự kiến 4-2-3-1, trụ cột có thể dự bị: Nilson Angulo  /  Nottingham Forest: chấn thương: James McAtee (+2 ít ra sân) • treo giò: không • nghi ngờ: không • đội hình dự kiến 3-4-2-1, trụ cột có thể dự bị: Liam Delap. XI chính thức chưa công bố.
- **Đội hình mô phỏng** Sunderland 4-2-3-1 (mô phỏng + XI dự kiến): tấn công 0,83 (YẾU HƠN mẫu) • phòng ngự 1,16 (MẠNH HƠN mẫu) • tổng 0,98 (tương đương mẫu) • khớp XI dự kiến 9/11 • trụ cột có thể dự bị: Nilson Angulo  /  Nottingham Forest 3-4-2-1 (mô phỏng + XI dự kiến): tấn công 1 (tương đương mẫu) • phòng ngự 1,03 (tương đương mẫu) • tổng 1,01 (tương đương mẫu) • khớp XI dự kiến 10/11 • trụ cột có thể dự bị: Liam Delap
- **BXH và lịch** Sunderland #18 (12 điểm) (Premier League), nghỉ 2,8 ngày, Premier League gặp Crystal Palace ngày 20/12 (sau 7 ngày), cờ mệt / Nottingham Forest #15 (14 điểm) (Premier League), nghỉ 7,9 ngày, Premier League gặp Everton ngày 20/12 (sau 7 ngày).
- **Đối đầu** H2H 5 năm: 2 trận • Sunderland 1T-0H-1B • TB 3,0 bàn • 10,0 góc • 6,5 thẻ • H2H MỎNG.
- **Anti ↔ máy** Phong độ trùng ID nhà/khách 10/10 Anti, 10 máy · 10/10 Anti, 10 máy. Sunderland (vàng khác số 3, đỏ khác số 2) / Nottingham Forest (vàng khác số 1). Trọng tài Anti ↔ máy: khớp các trường chung. H2H Anti lưu 4 trận (2 trong 5 năm), máy lưu 4 (2 trong 5 năm trước lọc tỷ số 90 phút), trùng 4 ID · bàn H1 chỉ Anti 2, góc FT chỉ Anti 2, thẻ quy đổi chỉ Anti 2.

| Thị trường | Cửa và mốc | Giá | Nguồn · giờ VN | P mô hình | EV | Tier | Lý do | H2H |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | Sunderland +0,25 FT | 2,06 | Pinnacle / Anti · 15:01:59 12/12 | 56,1% | +5,5% | C+ | §27 đội hình PHẢN BÁC: Sunderland tấn công 0.83 (≤ 0,90) | 1/2 (50%) • cùng sân 0/1 (0%) |
| T/X bàn FT | Tài 2 bàn FT | 1,82 | Pinnacle / Anti · 15:01:59 12/12 | 56,0% | -1,9% | C | mẫu không nghiêng hơn thị trường | 1/2 (50%) • cùng sân 1/1 (100%) |
| T/X góc FT | Xỉu 9,5 góc FT | 1,82 | Pinnacle / Anti · 15:01:59 12/12 | 58,6% | -1,3% | C | EV dưới 2% sau khi co mẫu về thị trường | 1/2 (50%) • cùng sân 1/1 (100%) |
| T/X góc H1 | Xỉu 4,5 góc H1 | 1,741 | Pinnacle / Anti · 15:01:59 12/12 | 66,4% | +2,8% | C | mẫu co 54% chưa hơn hòa vốn 57% đủ 3 điểm | 1/2 (50%) • cùng sân 0/1 (0%) |
| T/X thẻ FT | Xỉu 4 thẻ FT | 2,02 | Pinnacle / Anti · 15:01:59 12/12 | 51,7% | +3,3% | C | T1: giá > 2,0, mô hình lệch thị trường < 5 điểm | 0/2 (0%) • cùng sân 0/1 (0%) |
| Chấp góc FT | Nottingham Forest 0 góc FT | 1,893 | Pinnacle / Anti · 15:01:59 12/12 | 56,0% | +2,8% | C | mẫu co 56% chưa hơn hòa vốn 53% đủ 3 điểm | 2/2 (100%) • cùng sân 1/1 (100%) |

### 23:30 — Coventry City – Aston Villa

- **Ưu tiên** 1. Coventry City +0,5 FT @1,893 · B · EV +10,0%
- **Trọng tài** Jarred Gillett (12 tháng, 43 trận, vàng 3,84 so TB giải 3,87, 1 đỏ, 21,21 lỗi/trận, TRUNG BÌNH)
- **Lực lượng / XI dự kiến** Coventry City: chấn thương: không trụ cột (+3 ít ra sân) • treo giò: không • nghi ngờ: không trụ cột (+1 ít ra sân) • đội hình dự kiến 4-2-3-1, trụ cột có thể dự bị: Jay Dasilva, Caleb Yirenkyi  /  Aston Villa: chấn thương: không trụ cột (+2 ít ra sân) • treo giò: không • nghi ngờ: không • đội hình dự kiến 4-2-3-1, trụ cột có thể dự bị: Boubacar Kamara, Alysson Edward. XI chính thức chưa công bố.
- **Đội hình mô phỏng** Coventry City 4-2-3-1 (mô phỏng + XI dự kiến): tấn công 1,04 (tương đương mẫu) • phòng ngự 1,03 (tương đương mẫu) • tổng 1,04 (tương đương mẫu) • khớp XI dự kiến 9/11 • trụ cột có thể dự bị: Jay Dasilva, Caleb Yirenkyi  /  Aston Villa 4-2-3-1 (mô phỏng + XI dự kiến): tấn công 0,94 (tương đương mẫu) • phòng ngự 1,07 (tương đương mẫu) • tổng 0,99 (tương đương mẫu) • khớp XI dự kiến 9/11 • trụ cột có thể dự bị: Boubacar Kamara, Alysson Edward
- **BXH và lịch** Coventry City #14 (15 điểm) (Premier League), nghỉ 8 ngày, Premier League gặp Bournemouth ngày 19/12 (sau 6 ngày) / Aston Villa #11 (19 điểm) (Premier League), nghỉ 4,9 ngày, Premier League gặp Chelsea ngày 22/12 (sau 9 ngày).
- **Đối đầu** H2H 5 năm: 1 trận • Coventry City 0T-0H-1B • TB 4,0 bàn • 10,0 góc • 6,0 thẻ • H2H MỎNG.
- **Anti ↔ máy** Phong độ trùng ID nhà/khách 10/10 Anti, 10 máy · 10/10 Anti, 10 máy. Coventry City (vàng khác số 3, đỏ khác số 1) / Aston Villa (vàng khác số 2). Trọng tài Anti ↔ máy: khớp các trường chung. H2H Anti lưu 1 trận (1 trong 5 năm), máy lưu 1 (1 trong 5 năm trước lọc tỷ số 90 phút), trùng 1 ID.

| Thị trường | Cửa và mốc | Giá | Nguồn · giờ VN | P mô hình | EV | Tier | Lý do | H2H |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | Coventry City +0,5 FT | 1,893 | Pinnacle / Anti · 15:01:59 12/12 | 62,8% | +10,0% | B | Mẫu 65,0%, hòa vốn 52,8%, mô hình 1,61–1,56 bàn | 0/1 (0%) • cùng sân 0/1 (0%) |
| T/X bàn FT | Tài 2,75 bàn FT | 1,813 | Pinnacle / Anti · 15:01:59 12/12 | 55,7% | -0,4% | C | EV dưới 2% sau khi co mẫu về thị trường | 1/1 (100%) • cùng sân 1/1 (100%) |
| T/X góc FT | Tài 10 góc FT | 2,02 | Pinnacle / Anti · 15:01:59 12/12 | 45,5% | -4,0% | C | mô hình ngược chiều | 0/0 (0%) • cùng sân 0/0 (0%) |
| T/X góc H1 | Xỉu 4,5 góc H1 | 1,847 | Pinnacle / Anti · 15:01:59 12/12 | 61,0% | +4,0% | C | mẫu co 55% chưa hơn hòa vốn 54% đủ 3 điểm | 1/1 (100%) • cùng sân 1/1 (100%) |
| T/X thẻ FT | Xỉu 4 thẻ FT | 1,855 | Pinnacle / Anti · 15:01:59 12/12 | 55,6% | +0,9% | C | T1: mô hình lệch thị trường < 5 điểm | 0/1 (0%) • cùng sân 0/1 (0%) |
| Chấp góc FT | Aston Villa -1 góc FT | 1,952 | Pinnacle / Anti · 15:01:59 12/12 | 51,7% | +0,1% | C | EV dưới 2% sau khi co mẫu về thị trường | 1/1 (100%) • cùng sân 1/1 (100%) |

## LL — LL_truoc_1449.json

### 00:30 — Málaga – Barcelona

- **Ưu tiên** 1. Xỉu 4 bàn FT @2,02 · B · EV +6,8%
- **Trọng tài** Miguel Sesma Espinosa (12 tháng, 28 trận, vàng 3,79 so TB giải 4,43, 4 đỏ, 26,89 lỗi/trận, NHẸ TAY)
- **Lực lượng / XI dự kiến** Málaga: chấn thương: Rafita, Carlos Dotor (+4 ít ra sân) • treo giò: không • nghi ngờ: không trụ cột (+1 ít ra sân) • đội hình dự kiến 5-3-2, trụ cột có thể dự bị: Adam Aznou, Joaquín Muñoz, Chupe  /  Barcelona: chấn thương: Lamine Yamal, Pedri (+6 ít ra sân) • treo giò: không • nghi ngờ: Pedri (+1 ít ra sân) • đội hình dự kiến 4-2-3-1, trụ cột có thể dự bị: Pedri, Anthony Gordon. XI chính thức chưa công bố.
- **Đội hình mô phỏng** Málaga 5-3-2 (mô phỏng + XI dự kiến): tấn công 1,09 (tương đương mẫu) • phòng ngự 0,99 (tương đương mẫu) • tổng 1,05 (tương đương mẫu) • khớp XI dự kiến 7/11 • trụ cột có thể dự bị: Adam Aznou, Joaquín Muñoz, Chupe  /  Barcelona 4-2-3-1 (mô phỏng + XI dự kiến): tấn công 0,9 (YẾU HƠN mẫu) • phòng ngự 1,11 (MẠNH HƠN mẫu) • tổng 0,98 (tương đương mẫu) • khớp XI dự kiến 9/11 • trụ cột có thể dự bị: Pedri, Anthony Gordon
- **BXH và lịch** Málaga #20 (5 điểm) (LaLiga), nghỉ 4,9 ngày, LaLiga gặp Rayo Vallecano ngày 20/12 (sau 7 ngày) / Barcelona #1 (45 điểm) (LaLiga), nghỉ 3,9 ngày, LaLiga gặp Real Sociedad ngày 20/12 (sau 7 ngày), cờ mệt.
- **Đối đầu** H2H 5 năm: 0 trận • Málaga 0T-0H-0B • H2H MỎNG.
- **Anti ↔ máy** Phong độ trùng ID nhà/khách 10/10 Anti, 10 máy · 10/10 Anti, 10 máy. Málaga (vàng khác số 4, đỏ khác số 2) / Barcelona (vàng khác số 3, đỏ khác số 1). Trọng tài Anti ↔ máy: khớp các trường chung. H2H Anti lưu 18 trận (0 trong 5 năm), máy lưu 10 (0 trong 5 năm trước lọc tỷ số 90 phút), trùng 10 ID · bàn H1 chỉ Anti 10, góc FT chỉ Anti 10, thẻ quy đổi chỉ Anti 10.

| Thị trường | Cửa và mốc | Giá | Nguồn · giờ VN | P mô hình | EV | Tier | Lý do | H2H |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | Málaga +2,25 FT | 1,935 | Pinnacle / Anti · 14:49:35 12/12 | 66,2% | +13,2% | C+ | §8 lệch thị trường 8.3 điểm > 8 → tối đa C+ | không có trận đủ điều kiện trong 5 năm |
| T/X bàn FT | Xỉu 4 bàn FT | 2,02 | Pinnacle / Anti · 14:49:35 12/12 | 56,6% | +6,8% | B | Mẫu 57,9%, hòa vốn 49,5%, kỳ vọng 3,8 bàn | không có trận đủ điều kiện trong 5 năm |
| T/X góc FT | Xỉu 10 góc FT | 1,962 | Pinnacle / Anti · 14:49:35 12/12 | 53,0% | -2,4% | C | EV dưới 2% sau khi co mẫu về thị trường | chưa có số liệu góc/thẻ từng trận |
| T/X góc H1 | Tài 4,5 góc H1 | 1,826 | Pinnacle / Anti · 14:49:35 12/12 | 53,8% | -1,9% | C | mô hình ngược chiều | chưa có số liệu góc/thẻ từng trận |
| T/X thẻ FT | Tài 3,5 thẻ FT | 2,12 | Pinnacle / Anti · 14:49:35 12/12 | 50,4% | +12,8% | C | T1: giá > 2,0, trọng tài ngược cửa -0.64 · QUÁ LỆCH (chênh 272), tối đa C | chưa có số liệu góc/thẻ từng trận |
| Chấp góc FT | Málaga +3,5 góc FT | 1,833 | Pinnacle / Anti · 14:49:35 12/12 | 83,4% | +24,4% | C+ | §8 lệch thị trường 16.2 điểm > 8 → tối đa C+ | chưa có số liệu góc/thẻ từng trận |

### 03:00 — Real Betis – Racing Santander

- **Ưu tiên** 1. Xỉu 3,75 bàn FT @1,943 · A · EV +12,4% / 2. Xỉu 5 góc H1 @1,943 · B · EV +6,5%
- **Trọng tài** Miguel Ángel Ortiz Arias (12 tháng, 39 trận, vàng 3,85 so TB giải 4,43, 8 đỏ, 21,51 lỗi/trận, NHẸ TAY)
- **Lực lượng / XI dự kiến** Real Betis: chấn thương: Pablo Fornals, Natan, Antony (+2 ít ra sân) • treo giò: không • nghi ngờ: không • đội hình dự kiến 4-2-3-1, trụ cột có thể dự bị: Héctor Bellerín, Troy Parrott  /  Racing Santander: chấn thương: Pablo Ramón (+4 ít ra sân) • treo giò: Pablo Ramón • nghi ngờ: không • đội hình dự kiến 4-2-3-1. XI chính thức chưa công bố.
- **Đội hình mô phỏng** Real Betis 4-2-3-1 (mô phỏng + XI dự kiến): tấn công 1 (tương đương mẫu) • phòng ngự 0,95 (tương đương mẫu) • tổng 0,98 (tương đương mẫu) • khớp XI dự kiến 9/11 • trụ cột có thể dự bị: Héctor Bellerín, Troy Parrott  /  Racing Santander 4-2-3-1 (mô phỏng + XI dự kiến): tấn công 1,05 (tương đương mẫu) • phòng ngự 0,94 (tương đương mẫu) • tổng 1 (tương đương mẫu) • khớp XI dự kiến 10/11
- **BXH và lịch** Real Betis #4 (30 điểm) (LaLiga), nghỉ 3,1 ngày, LaLiga gặp Athletic Club ngày 22/12 (sau 9 ngày), cờ mệt / Racing Santander #10 (20 điểm) (LaLiga), nghỉ 7,3 ngày, LaLiga gặp Sevilla ngày 19/12 (sau 6 ngày).
- **Đối đầu** H2H 5 năm: 0 trận • Real Betis 0T-0H-0B • H2H MỎNG.
- **Anti ↔ máy** Phong độ trùng ID nhà/khách 10/10 Anti, 10 máy · 10/10 Anti, 10 máy. Real Betis (vàng khác số 2) / Racing Santander (vàng khác số 3, đỏ khác số 1). Trọng tài Anti ↔ máy: khớp các trường chung. H2H Anti lưu 6 trận (0 trong 5 năm), máy lưu 6 (0 trong 5 năm trước lọc tỷ số 90 phút), trùng 6 ID · bàn H1 chỉ Anti 6, thẻ quy đổi chỉ Anti 2.

| Thị trường | Cửa và mốc | Giá | Nguồn · giờ VN | P mô hình | EV | Tier | Lý do | H2H |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | Racing Santander +1,25 FT | 1,901 | Pinnacle / Anti · 14:49:35 12/12 | 61,8% | +8,2% | B | Mẫu 60,0%, hòa vốn 52,6%, mô hình 2,04–1,29 bàn · dự phòng, trận đủ 2 ưu tiên | không có trận đủ điều kiện trong 5 năm |
| T/X bàn FT | Xỉu 3,75 bàn FT | 1,943 | Pinnacle / Anti · 14:49:35 12/12 | 61,9% | +12,4% | A | Mẫu 70,0%, hòa vốn 51,5%, kỳ vọng 3,3 bàn | không có trận đủ điều kiện trong 5 năm |
| T/X góc FT | Xỉu 11 góc FT | 1,893 | Pinnacle / Anti · 14:49:35 12/12 | 51,6% | -3,1% | C | mô hình ngược chiều | chưa có số liệu góc/thẻ từng trận |
| T/X góc H1 | Xỉu 5 góc H1 | 1,943 | Pinnacle / Anti · 14:49:35 12/12 | 59,3% | +6,5% | B | Mẫu 61,1%, hòa vốn 51,5%, kỳ vọng 4,7 góc H1 | chưa có số liệu góc/thẻ từng trận |
| T/X thẻ FT | Tài 4,5 thẻ FT | 2,09 | Pinnacle / Anti · 14:49:35 12/12 | 45,5% | -1,8% | C | T1: giá > 2,0, mô hình lệch thị trường < 5 điểm, trọng tài ngược cửa -0.58 · QUÁ LỆCH (chênh 202), tối đa C | chưa có số liệu góc/thẻ từng trận |
| Chấp góc FT | Racing Santander +3 góc FT | 1,971 | Pinnacle / Anti · 14:49:35 12/12 | 45,7% | -2,8% | C | mô hình ngược chiều | chưa có số liệu góc/thẻ từng trận |

### 20:00 — Atlético Madrid – Valencia

- **Ưu tiên** KHÔNG VÀO
- **Trọng tài** Chưa công bố (CHỜ CÔNG BỐ)
- **Lực lượng / XI dự kiến** Atlético Madrid: chấn thương: Álex Baena (+3 ít ra sân) • treo giò: không • nghi ngờ: không trụ cột (+1 ít ra sân) • đội hình dự kiến 4-4-2, trụ cột có thể dự bị: Alejandro Grimaldo, Julián Álvarez  /  Valencia: chấn thương: không trụ cột (+3 ít ra sân) • treo giò: không • nghi ngờ: không trụ cột (+4 ít ra sân) • đội hình dự kiến 4-4-2, trụ cột có thể dự bị: Guido Rodríguez, Hugo Duro. XI chính thức chưa công bố.
- **Đội hình mô phỏng** Atlético Madrid 4-4-2 (mô phỏng + XI dự kiến): tấn công 0,88 (YẾU HƠN mẫu) • phòng ngự 1 (tương đương mẫu) • tổng 0,92 (tương đương mẫu) • khớp XI dự kiến 8/11 • trụ cột có thể dự bị: Alejandro Grimaldo, Julián Álvarez  /  Valencia 4-4-2 (mô phỏng + XI dự kiến): tấn công 0,97 (tương đương mẫu) • phòng ngự 1,2 (MẠNH HƠN mẫu) • tổng 1,07 (tương đương mẫu) • khớp XI dự kiến 9/11 • trụ cột có thể dự bị: Guido Rodríguez, Hugo Duro
- **BXH và lịch** Atlético Madrid #3 (34 điểm) (LaLiga), nghỉ 3,7 ngày, LaLiga gặp Celta Vigo ngày 20/12 (sau 7 ngày), cờ mệt / Valencia #15 (16 điểm) (LaLiga), nghỉ 6,8 ngày, LaLiga gặp Espanyol ngày 19/12 (sau 6 ngày).
- **Đối đầu** H2H 5 năm: 9 trận • Atlético Madrid 8T-0H-1B • TB 2,8 bàn • 9,1 góc • 5,0 thẻ • Cờ: KHẮC TINH, DỚP SÂN NHÀ, ĐÁ TỆ KHI GẶP.
- **Anti ↔ máy** Phong độ trùng ID nhà/khách 10/10 Anti, 10 máy · 10/10 Anti, 10 máy. Atlético Madrid (vàng khác số 2) / Valencia (vàng khác số 5, đỏ khác số 3). Trọng tài Anti ↔ máy: khớp các trường chung. H2H Anti lưu 36 trận (9 trong 5 năm), máy lưu 10 (9 trong 5 năm trước lọc tỷ số 90 phút), trùng 10 ID · bàn H1 chỉ Anti 1, góc FT chỉ Anti 1, thẻ quy đổi chỉ Anti 1, tổng góc H1 chỉ máy 3, thẻ quy đổi khác số 1.

| Thị trường | Cửa và mốc | Giá | Nguồn · giờ VN | P mô hình | EV | Tier | Lý do | H2H |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | Valencia +1,5 FT | 1,909 | Pinnacle / Anti · 14:49:35 12/12 | 78,0% | +26,4% | C+ | §8 lệch thị trường 15.1 điểm > 8 → tối đa C+ | 4/9 (44%) • cùng sân 2/5 (40%) |
| T/X bàn FT | Xỉu 2,75 bàn FT | 2,02 | Pinnacle / Anti · 14:49:35 12/12 | 50,7% | -0,2% | C | EV dưới 2% sau khi co mẫu về thị trường | 3/9 (33%) • cùng sân 1/5 (20%) |
| T/X góc FT | Xỉu 10 góc FT | 1,917 | Pinnacle / Anti · 14:49:35 12/12 | 60,1% | +2,1% | C+ | mẫu (co về thị trường) 57%, giá ≥ 1,65 (mục 18b) | 6/8 (75%) • cùng sân 3/4 (75%) |
| T/X góc H1 | Xỉu 4,5 góc H1 | 1,935 | Pinnacle / Anti · 14:49:35 12/12 | 53,8% | +1,3% | C | EV dưới 2% sau khi co mẫu về thị trường | 5/9 (56%) • cùng sân 3/5 (60%) |
| T/X thẻ FT | Tài 4,5 (tham chiếu H2H) | — | Chờ giá | 47,8% | — | C | Pinnacle chưa mở kèo thẻ FT trong gói, thiếu giá hai cửa từ nguồn dự phòng và trọng tài chưa công bố | 4/9 (44%) • cùng sân 2/5 (40%) (theo mốc tham chiếu Tài 4,5) |
| Chấp góc FT | Valencia +4 góc FT | 1,813 | Pinnacle / Anti · 14:49:35 12/12 | 71,5% | +14,4% | C+ | §8 lệch thị trường 10.9 điểm > 8 → tối đa C+ | 7/8 (88%) • cùng sân 4/4 (100%) |

### 22:15 — Deportivo A Coruña – Athletic Club

- **Ưu tiên** KHÔNG VÀO
- **Trọng tài** Chưa công bố (CHỜ CÔNG BỐ)
- **Lực lượng / XI dự kiến** Deportivo A Coruña: chấn thương: không trụ cột (+1 ít ra sân) • treo giò: không • nghi ngờ: không trụ cột (+1 ít ra sân) • đội hình dự kiến 4-4-2, trụ cột có thể dự bị: Yeremay Hernández  /  Athletic Club: chấn thương: không trụ cột (+2 ít ra sân) • treo giò: Beñat Gerenabarrena • nghi ngờ: Aymeric Laporte (+2 ít ra sân) • đội hình dự kiến 4-2-3-1, trụ cột có thể dự bị: Aymeric Laporte, Hugo Rincón, Oihan Sancet, Nico Williams. XI chính thức chưa công bố.
- **Đội hình mô phỏng** Deportivo A Coruña 4-4-2 (mô phỏng + XI dự kiến): tấn công 1,07 (tương đương mẫu) • phòng ngự 1,02 (tương đương mẫu) • tổng 1,05 (tương đương mẫu) • khớp XI dự kiến 10/11 • trụ cột có thể dự bị: Yeremay Hernández  /  Athletic Club 4-2-3-1 (mô phỏng + XI dự kiến): tấn công 1 (tương đương mẫu) • phòng ngự 0,96 (tương đương mẫu) • tổng 0,98 (tương đương mẫu) • khớp XI dự kiến 7/11 • trụ cột có thể dự bị: Aymeric Laporte, Hugo Rincón, Oihan Sancet, Nico Williams
- **BXH và lịch** Deportivo A Coruña #12 (18 điểm) (LaLiga), nghỉ 8,1 ngày, LaLiga gặp Real Madrid ngày 21/12 (sau 8 ngày) / Athletic Club #6 (23 điểm) (LaLiga), nghỉ 3,8 ngày, LaLiga gặp Real Betis ngày 22/12 (sau 9 ngày).
- **Đối đầu** H2H 5 năm: 0 trận • Deportivo A Coruña 0T-0H-0B • H2H MỎNG.
- **Anti ↔ máy** Phong độ trùng ID nhà/khách 10/10 Anti, 10 máy · 10/10 Anti, 10 máy. Deportivo A Coruña (vàng khác số 2) / Athletic Club (vàng khác số 3). Trọng tài Anti ↔ máy: khớp các trường chung. H2H Anti lưu 12 trận (0 trong 5 năm), máy lưu 10 (0 trong 5 năm trước lọc tỷ số 90 phút), trùng 10 ID · bàn H1 chỉ Anti 10, thẻ quy đổi chỉ Anti 10, góc FT chỉ Anti 8.

| Thị trường | Cửa và mốc | Giá | Nguồn · giờ VN | P mô hình | EV | Tier | Lý do | H2H |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | Athletic Club -0,25 FT | 1,909 | Pinnacle / Anti · 14:49:35 12/12 | 55,7% | -0,4% | C | mẫu không nghiêng hơn thị trường | không có trận đủ điều kiện trong 5 năm |
| T/X bàn FT | Tài 2,5 bàn FT | 1,98 | Pinnacle / Anti · 14:49:35 12/12 | 55,1% | +2,3% | C | mẫu co 50% chưa hơn hòa vốn 51% đủ 3 điểm | không có trận đủ điều kiện trong 5 năm |
| T/X góc FT | Tài 10,5 góc FT | 2,02 | Pinnacle / Anti · 14:49:35 12/12 | 49,2% | -3,4% | C | mô hình ngược chiều | chưa có số liệu góc/thẻ từng trận |
| T/X góc H1 | Tài 4,5 góc H1 | 1,775 | Pinnacle / Anti · 14:49:35 12/12 | 54,6% | -3,0% | C | mô hình ngược chiều | chưa có số liệu góc/thẻ từng trận |
| T/X thẻ FT | Tài 4,5 (tham chiếu H2H) | — | Chờ giá | 48,4% | — | C | Pinnacle chưa mở kèo thẻ FT trong gói, thiếu giá hai cửa từ nguồn dự phòng và trọng tài chưa công bố | chưa có số liệu góc/thẻ từng trận (theo mốc tham chiếu Tài 4,5) |
| Chấp góc FT | Athletic Club -0,5 góc FT | 1,943 | Pinnacle / Anti · 14:49:35 12/12 | 48,8% | -4,8% | C | mô hình ngược chiều | chưa có số liệu góc/thẻ từng trận |

## BL — BL_truoc_1449.json

### 00:30 — Borussia Mönchengladbach – Eintracht Frankfurt

- **Ưu tiên** 1. Tài 4,5 góc H1 @1,769 · B · EV +5,8%
- **Trọng tài** Martin Petersen (12 tháng, 20 trận, vàng 4,40 so TB giải 3,76, 2 đỏ, 22,95 lỗi/trận, CHẶT TAY)
- **Lực lượng / XI dự kiến** Borussia Mönchengladbach: chấn thương: Lukas Ullrich (+4 ít ra sân) • treo giò: không • nghi ngờ: không trụ cột (+1 ít ra sân) • đội hình dự kiến 3-4-2-1, trụ cột có thể dự bị: Hugo Bolin  /  Eintracht Frankfurt: chấn thương: Robin Koch, Ritsu Doan (+2 ít ra sân) • treo giò: không • nghi ngờ: Ritsu Doan • đội hình dự kiến 4-4-2, trụ cột có thể dự bị: Ritsu Doan. XI chính thức chưa công bố.
- **Đội hình mô phỏng** Borussia Mönchengladbach 3-4-2-1 (mô phỏng + XI dự kiến): tấn công 1,09 (tương đương mẫu) • phòng ngự 1,02 (tương đương mẫu) • tổng 1,07 (tương đương mẫu) • khớp XI dự kiến 10/11 • trụ cột có thể dự bị: Hugo Bolin  /  Eintracht Frankfurt 4-4-2 (mô phỏng + XI dự kiến): tấn công 1,11 (MẠNH HƠN mẫu) • phòng ngự 0,96 (tương đương mẫu) • tổng 1,04 (tương đương mẫu) • khớp XI dự kiến 10/11 • trụ cột có thể dự bị: Ritsu Doan
- **BXH và lịch** Borussia Mönchengladbach #18 (5 điểm) (Bundesliga), nghỉ 7,1 ngày, Bundesliga gặp Schalke 04 ngày 21/12 (sau 8 ngày) / Eintracht Frankfurt #7 (19 điểm) (Bundesliga), nghỉ 7 ngày, Bundesliga gặp Leverkusen ngày 19/12 (sau 6 ngày).
- **Đối đầu** H2H 5 năm: 10 trận • Borussia Mönchengladbach 0T-4H-6B • TB 3,3 bàn • 9,5 góc • 4,1 thẻ • Cờ: KHẮC TINH, CẦU XỈU.
- **Anti ↔ máy** Phong độ trùng ID nhà/khách 10/10 Anti, 10 máy · 10/10 Anti, 10 máy. Borussia Mönchengladbach (vàng khác số 2, đỏ khác số 2) / Eintracht Frankfurt (vàng khác số 3, đỏ khác số 1). Trọng tài Anti ↔ máy: khớp các trường chung. H2H Anti lưu 33 trận (11 trong 5 năm), máy lưu 10 (10 trong 5 năm trước lọc tỷ số 90 phút), trùng 10 ID · tổng góc H1 chỉ máy 2.

| Thị trường | Cửa và mốc | Giá | Nguồn · giờ VN | P mô hình | EV | Tier | Lý do | H2H |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | Eintracht Frankfurt -0,25 FT | 1,952 | Pinnacle / Anti · 14:49:35 12/12 | 47,3% | -1,4% | C | mô hình ngược chiều | 6/10 (60%) • cùng sân 2/4 (50%) |
| T/X bàn FT | Tài 3,25 bàn FT | 1,813 | Pinnacle / Anti · 14:49:35 12/12 | 53,7% | -0,7% | C | mô hình ngược chiều | 2/10 (20%) • cùng sân 2/4 (50%) |
| T/X góc FT | Tài 10,5 góc FT | 2,00 | Pinnacle / Anti · 14:49:35 12/12 | 49,5% | -2,4% | C | mô hình ngược chiều | 2/10 (20%) • cùng sân 0/4 (0%) |
| T/X góc H1 | Tài 4,5 góc H1 | 1,769 | Pinnacle / Anti · 14:49:35 12/12 | 63,8% | +5,8% | B | Mẫu 70,0%, hòa vốn 56,5%, kỳ vọng 5,7 góc H1 | 4/10 (40%) • cùng sân 1/4 (25%) |
| T/X thẻ FT | Tài 4 thẻ FT | 1,901 | Pinnacle / Anti · 14:49:35 12/12 | 65,9% | +13,7% | C+ | Đạt T1, khóa A/B theo T3 | 5/10 (50%) • cùng sân 2/4 (50%) |
| Chấp góc FT | Eintracht Frankfurt 0 góc FT | 1,806 | Pinnacle / Anti · 14:49:35 12/12 | 61,6% | +9,6% | C+ | §8 lệch thị trường 8.5 điểm > 8 → tối đa C+ | 6/10 (60%) • cùng sân 2/4 (50%) |

### 21:30 — Mainz 05 – Freiburg

- **Ưu tiên** 1. Freiburg +0,25 FT @1,813 · B · EV +6,8%
- **Trọng tài** Sascha Stegemann (12 tháng, 30 trận, vàng 3,47 so TB giải 3,76, 4 đỏ, 20,60 lỗi/trận, TRUNG BÌNH)
- **Lực lượng / XI dự kiến** Mainz 05: chấn thương: Kacper Potulski (+4 ít ra sân) • treo giò: không • nghi ngờ: không trụ cột (+1 ít ra sân) • đội hình dự kiến 3-1-4-2, trụ cột có thể dự bị: Sheraldo Becker  /  Freiburg: chấn thương: Derry Scherhant (+1 ít ra sân) • treo giò: không trụ cột (+1 ít ra sân) • nghi ngờ: Jan-Niklas Beste • đội hình dự kiến 4-2-3-1, trụ cột có thể dự bị: Jan-Niklas Beste. XI chính thức chưa công bố.
- **Đội hình mô phỏng** Mainz 05 3-1-4-2 (mô phỏng + XI dự kiến): tấn công 1,05 (tương đương mẫu) • phòng ngự 0,9 (tương đương mẫu) • tổng 1 (tương đương mẫu) • khớp XI dự kiến 9/11 • trụ cột có thể dự bị: Sheraldo Becker  /  Freiburg 4-2-3-1 (mô phỏng + XI dự kiến): tấn công 0,97 (tương đương mẫu) • phòng ngự 1,02 (tương đương mẫu) • tổng 0,99 (tương đương mẫu) • khớp XI dự kiến 10/11 • trụ cột có thể dự bị: Jan-Niklas Beste
- **BXH và lịch** Mainz 05 #9 (16 điểm) (Bundesliga), nghỉ 8 ngày, Bundesliga gặp Köln ngày 19/12 (sau 6 ngày) / Freiburg #4 (24 điểm) (Bundesliga), nghỉ 8 ngày, Bundesliga gặp VfB Stuttgart ngày 20/12 (sau 7 ngày).
- **Đối đầu** H2H 5 năm: 9 trận • Mainz 05 0T-5H-4B • TB 2,1 bàn • 9,6 góc • 4,3 thẻ • Cờ: KHẮC TINH.
- **Anti ↔ máy** Phong độ trùng ID nhà/khách 10/10 Anti, 10 máy · 10/10 Anti, 10 máy. Mainz 05 (vàng khác số 1, đỏ khác số 2) / Freiburg (vàng khác số 2, đỏ khác số 2). Trọng tài Anti ↔ máy: khớp các trường chung. H2H Anti lưu 31 trận (9 trong 5 năm), máy lưu 10 (9 trong 5 năm trước lọc tỷ số 90 phút), trùng 10 ID · bàn H1 chỉ Anti 1, góc FT chỉ Anti 1, tổng góc H1 chỉ Anti 1, thẻ quy đổi chỉ Anti 1, tổng góc H1 chỉ máy 2, thẻ quy đổi khác số 1.

| Thị trường | Cửa và mốc | Giá | Nguồn · giờ VN | P mô hình | EV | Tier | Lý do | H2H |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | Freiburg +0,25 FT | 1,813 | Pinnacle / Anti · 14:49:35 12/12 | 62,6% | +6,8% | B | Mẫu 62,5%, hòa vốn 55,2%, mô hình 1,60–1,96 bàn | 6,5/9 (72%) • cùng sân 3/4 (75%) |
| T/X bàn FT | Tài 2,75 bàn FT | 1,952 | Pinnacle / Anti · 14:49:35 12/12 | 63,7% | +13,3% | C+ | §8 lệch thị trường 8.3 điểm > 8 → tối đa C+ | 2,5/9 (28%) • cùng sân 1/4 (25%) |
| T/X góc FT | Xỉu 9 góc FT | 2,01 | Pinnacle / Anti · 14:49:35 12/12 | 54,6% | +0,7% | C | EV dưới 2% sau khi co mẫu về thị trường | 4/9 (44%) • cùng sân 2/4 (50%) |
| T/X góc H1 | Tài 4,5 góc H1 | 2,02 | Pinnacle / Anti · 14:49:35 12/12 | 52,1% | -0,6% | C | EV dưới 2% sau khi co mẫu về thị trường | 5/9 (56%) • cùng sân 2/4 (50%) |
| T/X thẻ FT | Xỉu 3,5 thẻ FT | 1,901 | Pinnacle / Anti · 14:49:35 12/12 | 67,1% | +8,1% | C+ | Đạt T1, khóa A/B theo T3 | 3/9 (33%) • cùng sân 1/4 (25%) |
| Chấp góc FT | Freiburg +1 góc FT | 1,87 | Pinnacle / Anti · 14:49:35 12/12 | 65,1% | +13,0% | C+ | §8 lệch thị trường 9.8 điểm > 8 → tối đa C+ | 6/9 (67%) • cùng sân 2/4 (50%) |

### 23:30 — Hoffenheim – Bayern München

- **Ưu tiên** KHÔNG VÀO
- **Trọng tài** Felix Zwayer (12 tháng, 34 trận, vàng 4,29 so TB giải 3,76, 3 đỏ, 20,47 lỗi/trận, CHẶT TAY)
- **Lực lượng / XI dự kiến** Hoffenheim: chấn thương: không trụ cột (+4 ít ra sân) • treo giò: Ozan Kabak • nghi ngờ: Andrej Kramarić • đội hình dự kiến 3-4-2-1, trụ cột có thể dự bị: Wouter Burger, Tim Lemperle  /  Bayern München: chấn thương: Harry Kane, Michael Olise (+5 ít ra sân) • treo giò: Joshua Kimmich • nghi ngờ: không • đội hình dự kiến 4-2-3-1, trụ cột có thể dự bị: Jonas Urbig, Dayot Upamecano. XI chính thức chưa công bố.
- **Đội hình mô phỏng** Hoffenheim 3-4-2-1 (mô phỏng + XI dự kiến): tấn công 1,12 (MẠNH HƠN mẫu) • phòng ngự 0,85 (YẾU HƠN mẫu) • tổng 1,02 (tương đương mẫu) • khớp XI dự kiến 9/11 • trụ cột có thể dự bị: Wouter Burger, Tim Lemperle  /  Bayern München 4-2-3-1 (mô phỏng + XI dự kiến): tấn công 0,81 (YẾU HƠN mẫu) • phòng ngự 1,07 (tương đương mẫu) • tổng 0,92 (tương đương mẫu) • khớp XI dự kiến 7/11 • trụ cột có thể dự bị: Jonas Urbig, Dayot Upamecano
- **BXH và lịch** Hoffenheim #15 (13 điểm) (Bundesliga), nghỉ 2,9 ngày, Bundesliga gặp Union Berlin ngày 20/12 (sau 7 ngày), cờ mệt / Bayern München #2 (26 điểm) (Bundesliga), nghỉ 4,9 ngày, Bundesliga gặp Werder Bremen ngày 19/12 (sau 6 ngày).
- **Đối đầu** H2H 5 năm: 9 trận • Hoffenheim 1T-2H-6B • TB 3,9 bàn • 11,6 góc • 3,6 thẻ • Cờ: KHẮC TINH, CẦU TÀI.
- **Anti ↔ máy** Phong độ trùng ID nhà/khách 10/10 Anti, 10 máy · 10/10 Anti, 10 máy. Hoffenheim (vàng khác số 3, đỏ khác số 2) / Bayern München (vàng khác số 1). Trọng tài Anti ↔ máy: khớp các trường chung. H2H Anti lưu 33 trận (9 trong 5 năm), máy lưu 10 (9 trong 5 năm trước lọc tỷ số 90 phút), trùng 10 ID · bàn H1 chỉ Anti 1, góc FT chỉ Anti 1, thẻ quy đổi chỉ Anti 1, tổng góc H1 chỉ máy 2.

| Thị trường | Cửa và mốc | Giá | Nguồn · giờ VN | P mô hình | EV | Tier | Lý do | H2H |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | Hoffenheim +0,75 FT | 1,862 | Pinnacle / Anti · 14:49:35 12/12 | 60,9% | +7,7% | C+ | §27 đội hình PHẢN BÁC: Hoffenheim phòng ngự 0.85 (≤ 0,90) | 3/9 (33%) • cùng sân 2/5 (40%) |
| T/X bàn FT | Xỉu 3,75 bàn FT | 1,84 | Pinnacle / Anti · 14:49:35 12/12 | 63,9% | +9,0% | C+ | §27 đội hình PHẢN BÁC: Hoffenheim phòng ngự 0.85 (≤ 0,90) | 4/9 (44%) • cùng sân 2/5 (40%) |
| T/X góc FT | Tài 10,5 góc FT | 2,00 | Pinnacle / Anti · 14:49:35 12/12 | 51,1% | -3,5% | C | EV dưới 2% sau khi co mẫu về thị trường | 7/9 (78%) • cùng sân 3/5 (60%) |
| T/X góc H1 | Tài 4,5 góc H1 | 1,752 | Pinnacle / Anti · 14:49:35 12/12 | 60,9% | -4,7% | C | mẫu không nghiêng hơn thị trường | 6/9 (67%) • cùng sân 4/5 (80%) |
| T/X thẻ FT | Tài 3 thẻ FT | 1,781 | Pinnacle / Anti · 14:49:35 12/12 | 58,2% | +0,2% | C | Đạt T1, khóa A/B theo T3 · QUÁ LỆCH (chênh 210), tối đa C | 5/7 (71%) • cùng sân 3/4 (75%) |
| Chấp góc FT | Hoffenheim +2 góc FT | 1,855 | Pinnacle / Anti · 14:49:35 12/12 | 72,8% | +16,3% | C+ | §8 lệch thị trường 11.7 điểm > 8 → tối đa C+ | 3/9 (33%) • cùng sân 3/5 (60%) |

## J1 — J1_truoc_1449.json

### 11:00 — Yokohama F.Marinos – V-Varen Nagasaki

- **Ưu tiên** KHÔNG VÀO
- **Trọng tài** Chưa công bố (CHỜ CÔNG BỐ)
- **Lực lượng / XI dự kiến** Yokohama F.Marinos: chấn thương: Jeison Quiñónes • treo giò: không • nghi ngờ: Riku Yamane • đội hình dự kiến 3-4-3, trụ cột có thể dự bị: Riku Yamane, Toichi Suzuki, Taisei Inoue, Tomoki Kondo  /  V-Varen Nagasaki: chấn thương: thiếu dữ liệu – chưa xác nhận đủ danh sách • treo giò: không • nghi ngờ: thiếu dữ liệu – chưa xác nhận đủ danh sách • đội hình dự kiến 3-4-2-1, trụ cột có thể dự bị: Ikki Arai, Motoki Hasegawa, Kenshin Yasuda. XI chính thức chưa công bố.
- **Đội hình mô phỏng** Yokohama F.Marinos 3-4-3 (mô phỏng + XI dự kiến): tấn công 0,92 (tương đương mẫu) • phòng ngự 0,94 (tương đương mẫu) • tổng 0,93 (tương đương mẫu) • khớp XI dự kiến 8/11 • trụ cột có thể dự bị: Riku Yamane, Toichi Suzuki, Taisei Inoue, Tomoki Kondo  /  V-Varen Nagasaki 3-4-2-1 (mô phỏng + XI dự kiến): tấn công 1,09 (tương đương mẫu) • phòng ngự 0,94 (tương đương mẫu) • tổng 1,04 (tương đương mẫu) • khớp XI dự kiến 8/11 • trụ cột có thể dự bị: Ikki Arai, Motoki Hasegawa, Kenshin Yasuda
- **BXH và lịch** Yokohama F.Marinos #6 (28 điểm) (J. League), nghỉ 6,9 ngày, J. League gặp Vissel Kobe ngày 19/12 (sau 6 ngày) / V-Varen Nagasaki #19 (15 điểm) (J. League), nghỉ 7,9 ngày, J. League gặp Urawa Red Diamonds ngày 19/12 (sau 6 ngày).
- **Đối đầu** H2H 5 năm: 1 trận • Yokohama F.Marinos 1T-0H-0B • TB 5,0 bàn • H2H MỎNG.
- **Anti ↔ máy** Phong độ trùng ID nhà/khách 10/10 Anti, 10 máy · 10/10 Anti, 10 máy. Yokohama F.Marinos (vàng khác số 1). Trọng tài Anti ↔ máy: khớp các trường chung. H2H Anti lưu 5 trận (1 trong 5 năm), máy lưu 5 (1 trong 5 năm trước lọc tỷ số 90 phút), trùng 5 ID · bàn H1 chỉ Anti 4, góc FT chỉ Anti 2, thẻ quy đổi chỉ Anti 2.

| Thị trường | Cửa và mốc | Giá | Nguồn · giờ VN | P mô hình | EV | Tier | Lý do | H2H |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | V-Varen Nagasaki +0,75 FT | 1,917 | Pinnacle / Anti · 14:49:35 12/12 | 58,6% | +7,6% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · chưa đạt đồng thời các điều kiện mục 8/18b | 0/1 (0%) • cùng sân – |
| T/X bàn FT | Xỉu 2,75 bàn FT | 1,909 | Pinnacle / Anti · 14:49:35 12/12 | 58,9% | +5,8% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mẫu co 55% chưa hơn hòa vốn 52% đủ 3 điểm | 0/1 (0%) • cùng sân – |
| T/X góc FT | Tài 9,5 góc FT | 1,826 | Pinnacle / Anti · 14:49:35 12/12 | 51,9% | -2,0% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mô hình ngược chiều | chưa có số liệu góc/thẻ từng trận |
| T/X góc H1 | Tài 4,5 góc H1 | 1,909 | Pinnacle / Anti · 14:49:35 12/12 | 54,9% | +1,3% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · EV dưới 2% sau khi co mẫu về thị trường | chưa có số liệu góc/thẻ từng trận |
| Chấp góc FT | V-Varen Nagasaki +2 góc FT | 1,826 | Pinnacle / Anti · 14:49:35 12/12 | 57,5% | +2,3% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · §30(c) cờ phản bác: Yokohama F.Marinos tạt 20/trận gặp đối thủ cho tạt 24/trận, dự kiến 5.9 góc → NHIỀU GÓC CHO Yokohama F.Marinos (bất lợi Xỉu góc) | chưa có số liệu góc/thẻ từng trận |

### 12:00 — Kyoto Sanga FC – JEF United Chiba

- **Ưu tiên** KHÔNG VÀO
- **Trọng tài** Chưa công bố (CHỜ CÔNG BỐ)
- **Lực lượng / XI dự kiến** Kyoto Sanga FC: chấn thương: không trụ cột (+6 ít ra sân) • treo giò: Rafael Elias • nghi ngờ: thiếu dữ liệu – chưa xác nhận đủ danh sách • đội hình dự kiến 3-4-2-1, trụ cột có thể dự bị: Kodai Nagata, Alex Negueba  /  JEF United Chiba: chấn thương: không trụ cột (+1 ít ra sân) • treo giò: không • nghi ngờ: thiếu dữ liệu – chưa xác nhận đủ danh sách • đội hình dự kiến 4-4-2, trụ cột có thể dự bị: Eduardo. XI chính thức chưa công bố.
- **Đội hình mô phỏng** Kyoto Sanga FC 3-4-2-1 (mô phỏng): tấn công 1,01 (tương đương mẫu) • phòng ngự 0,97 (tương đương mẫu) • tổng 1 (tương đương mẫu) • trụ cột có thể dự bị: Kodai Nagata, Alex Negueba • thiếu dữ liệu – chưa có XI dự kiến/chính thức đủ để đối chiếu (chỉ số sơ bộ)  /  JEF United Chiba 4-4-2 (mô phỏng + XI dự kiến): tấn công 1 (tương đương mẫu) • phòng ngự 1,02 (tương đương mẫu) • tổng 1,01 (tương đương mẫu) • khớp XI dự kiến 10/11 • trụ cột có thể dự bị: Eduardo
- **BXH và lịch** Kyoto Sanga FC #11 (22 điểm) (J. League), nghỉ 8 ngày, J. League gặp Fagiano Okayama FC ngày 19/12 (sau 6 ngày) / JEF United Chiba #15 (19 điểm) (J. League), nghỉ 8 ngày, J. League gặp Cerezo Osaka ngày 19/12 (sau 6 ngày).
- **Đối đầu** H2H 5 năm: 1 trận • Kyoto Sanga FC 1T-0H-0B • TB 3,0 bàn • 12,0 góc • H2H MỎNG.
- **Anti ↔ máy** Phong độ trùng ID nhà/khách 10/10 Anti, 10 máy · 10/10 Anti, 10 máy. Kyoto Sanga FC (vàng khác số 1) / JEF United Chiba (vàng khác số 2). Trọng tài Anti ↔ máy: khớp các trường chung. H2H Anti lưu 23 trận (1 trong 5 năm), máy lưu 10 (1 trong 5 năm trước lọc tỷ số 90 phút), trùng 10 ID · bàn H1 chỉ Anti 9, góc FT chỉ Anti 8, thẻ quy đổi chỉ Anti 10.

| Thị trường | Cửa và mốc | Giá | Nguồn · giờ VN | P mô hình | EV | Tier | Lý do | H2H |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | Kyoto Sanga FC -0,25 FT | 1,917 | Pinnacle / Anti · 14:49:35 12/12 | 54,6% | -1,3% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mẫu không nghiêng hơn thị trường | 1/1 (100%) • cùng sân 1/1 (100%) |
| T/X bàn FT | Tài 2,5 bàn FT | 1,901 | Pinnacle / Anti · 14:49:35 12/12 | 55,0% | -0,5% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mẫu không nghiêng hơn thị trường | 1/1 (100%) • cùng sân 1/1 (100%) |
| T/X góc FT | Xỉu 9,5 góc FT | 1,926 | Pinnacle / Anti · 14:49:35 12/12 | 54,6% | +0,2% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · EV dưới 2% sau khi co mẫu về thị trường | 0/1 (0%) • cùng sân 0/1 (0%) |
| T/X góc H1 | Xỉu 4,5 góc H1 | 1,82 | Pinnacle / Anti · 14:49:35 12/12 | 62,6% | +4,3% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mẫu co 56% chưa hơn hòa vốn 55% đủ 3 điểm | chưa có số liệu góc/thẻ từng trận |
| Chấp góc FT | Kyoto Sanga FC -1 góc FT | 1,82 | Pinnacle / Anti · 14:49:35 12/12 | 60,4% | -1,8% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mẫu không nghiêng hơn thị trường | 1/1 (100%) • cùng sân 1/1 (100%) |

### 12:00 — Fagiano Okayama FC – Kashiwa Reysol

- **Ưu tiên** KHÔNG VÀO
- **Trọng tài** Chưa công bố (CHỜ CÔNG BỐ)
- **Lực lượng / XI dự kiến** Fagiano Okayama FC: chấn thương: không trụ cột (+3 ít ra sân) • treo giò: không • nghi ngờ: thiếu dữ liệu – chưa xác nhận đủ danh sách • đội hình dự kiến 3-4-2-1, trụ cột có thể dự bị: Haruka Motoyama  /  Kashiwa Reysol: chấn thương: không trụ cột (+4 ít ra sân) • treo giò: không • nghi ngờ: thiếu dữ liệu – chưa xác nhận đủ danh sách • đội hình dự kiến 3-4-2-1, trụ cột có thể dự bị: Kenshin Yuba. XI chính thức chưa công bố.
- **Đội hình mô phỏng** Fagiano Okayama FC 3-4-2-1 (mô phỏng + XI dự kiến): tấn công 1,09 (tương đương mẫu) • phòng ngự 0,98 (tương đương mẫu) • tổng 1,05 (tương đương mẫu) • khớp XI dự kiến 10/11 • trụ cột có thể dự bị: Haruka Motoyama  /  Kashiwa Reysol 3-4-2-1 (mô phỏng + XI dự kiến): tấn công 1,1 (tương đương mẫu) • phòng ngự 1,06 (tương đương mẫu) • tổng 1,08 (tương đương mẫu) • khớp XI dự kiến 10/11 • trụ cột có thể dự bị: Kenshin Yuba
- **BXH và lịch** Fagiano Okayama FC #9 (25 điểm) (J. League), nghỉ 6,9 ngày, J. League gặp Kyoto Sanga FC ngày 19/12 (sau 6 ngày) / Kashiwa Reysol #3 (37 điểm) (J. League), nghỉ 6,9 ngày, J. League gặp Gamba Osaka ngày 16/12 (sau 3 ngày).
- **Đối đầu** H2H 5 năm: 3 trận • Fagiano Okayama FC 1T-0H-2B • TB 2,7 bàn • 9,5 góc (2/3 trận) • 1,5 thẻ (2/3 trận).
- **Anti ↔ máy** Phong độ trùng ID nhà/khách 10/10 Anti, 10 máy · 10/10 Anti, 10 máy. Fagiano Okayama FC (vàng khác số 1) / Kashiwa Reysol (vàng khác số 2, đỏ khác số 1). Trọng tài Anti ↔ máy: khớp các trường chung. H2H Anti lưu 6 trận (3 trong 5 năm), máy lưu 6 (3 trong 5 năm trước lọc tỷ số 90 phút), trùng 6 ID · bàn H1 chỉ Anti 3, góc FT chỉ Anti 1, thẻ quy đổi chỉ Anti 2.

| Thị trường | Cửa và mốc | Giá | Nguồn · giờ VN | P mô hình | EV | Tier | Lý do | H2H |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | Kashiwa Reysol -0,5 FT | 1,885 | Pinnacle / Anti · 14:49:35 12/12 | 50,7% | -1,0% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mô hình ngược chiều | 2/3 (67%) • cùng sân 0/1 (0%) |
| T/X bàn FT | Xỉu 2,5 bàn FT | 2,01 | Pinnacle / Anti · 14:49:35 12/12 | 50,0% | -1,1% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · EV dưới 2% sau khi co mẫu về thị trường | 1/3 (33%) • cùng sân 0/1 (0%) |
| T/X góc FT | Tài 9,5 góc FT | 1,962 | Pinnacle / Anti · 14:49:35 12/12 | 53,7% | +0,5% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · EV dưới 2% sau khi co mẫu về thị trường | 1/2 (50%) • cùng sân 0/1 (0%) |
| T/X góc H1 | Tài 4,5 góc H1 | 1,952 | Pinnacle / Anti · 14:49:35 12/12 | 46,6% | -5,4% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mô hình ngược chiều | 1/2 (50%) • cùng sân 0/1 (0%) |
| Chấp góc FT | Fagiano Okayama FC +0,5 góc FT | 1,943 | Pinnacle / Anti · 14:49:35 12/12 | 54,3% | -2,4% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mẫu không nghiêng hơn thị trường | 1/2 (50%) • cùng sân 1/1 (100%) |

### 12:00 — Sanfrecce Hiroshima – Kashima Antlers

- **Ưu tiên** KHÔNG VÀO
- **Trọng tài** Chưa công bố (CHỜ CÔNG BỐ)
- **Lực lượng / XI dự kiến** Sanfrecce Hiroshima: chấn thương: không trụ cột (+3 ít ra sân) • treo giò: không trụ cột (+1 ít ra sân) • nghi ngờ: Hayato Araki • đội hình dự kiến 3-4-2-1, trụ cột có thể dự bị: Taishi Matsumoto  /  Kashima Antlers: chấn thương: không trụ cột (+3 ít ra sân) • treo giò: Kento Misao • nghi ngờ: thiếu dữ liệu – chưa xác nhận đủ danh sách • đội hình dự kiến 4-4-2, trụ cột có thể dự bị: Yuma Suzuki. XI chính thức chưa công bố.
- **Đội hình mô phỏng** Sanfrecce Hiroshima 3-4-2-1 (mô phỏng + XI dự kiến): tấn công 1,01 (tương đương mẫu) • phòng ngự 1,06 (tương đương mẫu) • tổng 1,03 (tương đương mẫu) • khớp XI dự kiến 10/11 • trụ cột có thể dự bị: Taishi Matsumoto  /  Kashima Antlers 4-4-2 (mô phỏng + XI dự kiến): tấn công 1,15 (MẠNH HƠN mẫu) • phòng ngự 1,05 (tương đương mẫu) • tổng 1,1 (tương đương mẫu) • khớp XI dự kiến 9/11 • trụ cột có thể dự bị: Yuma Suzuki
- **BXH và lịch** Sanfrecce Hiroshima #5 (32 điểm) (J. League), nghỉ 7 ngày, J. League gặp Nagoya Grampus ngày 19/12 (sau 6 ngày) / Kashima Antlers #8 (25 điểm) (J. League), nghỉ 8 ngày, J. League gặp Machida Zelvia ngày 16/12 (sau 3 ngày).
- **Đối đầu** H2H 5 năm: 8 trận • Sanfrecce Hiroshima 4T-3H-1B • TB 2,6 bàn • 11,0 góc • 3,4 thẻ.
- **Anti ↔ máy** Phong độ trùng ID nhà/khách 10/10 Anti, 10 máy · 10/10 Anti, 10 máy. Sanfrecce Hiroshima (vàng khác số 2) / Kashima Antlers (vàng khác số 3, đỏ khác số 1). Trọng tài Anti ↔ máy: khớp các trường chung. H2H Anti lưu 36 trận (8 trong 5 năm), máy lưu 10 (8 trong 5 năm trước lọc tỷ số 90 phút), trùng 10 ID · bàn H1 chỉ Anti 2, góc FT chỉ Anti 2, thẻ quy đổi chỉ Anti 2.

| Thị trường | Cửa và mốc | Giá | Nguồn · giờ VN | P mô hình | EV | Tier | Lý do | H2H |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | Kashima Antlers +0,25 FT | 2,04 | Pinnacle / Anti · 14:49:35 12/12 | 48,7% | -2,1% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mô hình ngược chiều | 2,5/8 (31%) • cùng sân 1,5/4 (38%) |
| T/X bàn FT | Xỉu 2,75 bàn FT | 1,943 | Pinnacle / Anti · 14:49:35 12/12 | 55,0% | -1,9% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mẫu không nghiêng hơn thị trường | 4/8 (50%) • cùng sân 2/4 (50%) |
| T/X góc FT | Tài 9,5 góc FT | 1,885 | Pinnacle / Anti · 14:49:35 12/12 | 53,7% | -0,5% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · EV dưới 2% sau khi co mẫu về thị trường | 5/8 (62%) • cùng sân 3/4 (75%) |
| T/X góc H1 | Tài 4,5 góc H1 | 1,952 | Pinnacle / Anti · 14:49:35 12/12 | 55,5% | +3,1% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mẫu co 54% chưa hơn hòa vốn 51% đủ 3 điểm | 5/6 (83%) • cùng sân 3/3 (100%) |
| Chấp góc FT | Kashima Antlers +1,5 góc FT | 1,826 | Pinnacle / Anti · 14:49:35 12/12 | 54,4% | -3,0% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mô hình ngược chiều | 5/8 (62%) • cùng sân 3/4 (75%) |

### 13:00 — Avispa Fukuoka – FC Tokyo

- **Ưu tiên** KHÔNG VÀO
- **Trọng tài** Chưa công bố (CHỜ CÔNG BỐ)
- **Lực lượng / XI dự kiến** Avispa Fukuoka: chấn thương: thiếu dữ liệu – chưa xác nhận đủ danh sách • treo giò: không • nghi ngờ: thiếu dữ liệu – chưa xác nhận đủ danh sách • đội hình dự kiến 3-4-2-1, trụ cột có thể dự bị: Yota Maejima, Yuma Tsujioka, Keiya Shiihashi  /  FC Tokyo: chấn thương: Kein Sato (+3 ít ra sân) • treo giò: không • nghi ngờ: thiếu dữ liệu – chưa xác nhận đủ danh sách • đội hình dự kiến 4-4-2, trụ cột có thể dự bị: Hayato Inamura, Hirokazu Ishihara, Shuto Nagano, Kota Tawaratsumida. XI chính thức chưa công bố.
- **Đội hình mô phỏng** Avispa Fukuoka 3-4-2-1 (mô phỏng + XI dự kiến): tấn công 1,11 (MẠNH HƠN mẫu) • phòng ngự 1,09 (tương đương mẫu) • tổng 1,1 (tương đương mẫu) • khớp XI dự kiến 8/11 • trụ cột có thể dự bị: Yota Maejima, Yuma Tsujioka, Keiya Shiihashi  /  FC Tokyo 4-4-2 (mô phỏng): tấn công 1,06 (tương đương mẫu) • phòng ngự 0,99 (tương đương mẫu) • tổng 1,03 (tương đương mẫu) • trụ cột có thể dự bị: Hayato Inamura, Hirokazu Ishihara, Shuto Nagano, Kota Tawaratsumida • thiếu dữ liệu – chưa có XI dự kiến/chính thức đủ để đối chiếu (chỉ số sơ bộ)
- **BXH và lịch** Avispa Fukuoka #20 (8 điểm) (J. League), nghỉ 7 ngày, J. League gặp Shimizu S-Pulse ngày 19/12 (sau 6 ngày) / FC Tokyo #1 (41 điểm) (J. League), nghỉ 8,9 ngày, J. League gặp Mito Hollyhock ngày 19/12 (sau 6 ngày).
- **Đối đầu** H2H 5 năm: 10 trận • Avispa Fukuoka 5T-2H-3B • TB 1,8 bàn • 6,7 góc (9/10 trận) • 3,3 thẻ (7/10 trận).
- **Anti ↔ máy** Phong độ trùng ID nhà/khách 10/10 Anti, 10 máy · 10/10 Anti, 10 máy. Avispa Fukuoka (vàng khác số 1) / FC Tokyo (vàng khác số 2, đỏ khác số 1). Trọng tài Anti ↔ máy: khớp các trường chung. H2H Anti lưu 19 trận (12 trong 5 năm), máy lưu 10 (10 trong 5 năm trước lọc tỷ số 90 phút), trùng 10 ID · thẻ quy đổi chỉ Anti 2.

| Thị trường | Cửa và mốc | Giá | Nguồn · giờ VN | P mô hình | EV | Tier | Lý do | H2H |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | FC Tokyo -1 FT | 1,80 | Pinnacle / Anti · 14:49:35 12/12 | 51,7% | -0,7% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mô hình ngược chiều | 1/8 (12%) • cùng sân 1/4 (25%) |
| T/X bàn FT | Tài 2,5 bàn FT | 1,99 | Pinnacle / Anti · 14:49:35 12/12 | 49,0% | +0,4% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mô hình ngược chiều | 3/10 (30%) • cùng sân 1/4 (25%) |
| T/X góc FT | Xỉu 9 góc FT | 1,794 | Pinnacle / Anti · 14:49:35 12/12 | 57,3% | -3,5% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · EV dưới 2% sau khi co mẫu về thị trường | 7/9 (78%) • cùng sân 3/4 (75%) |
| T/X góc H1 | Xỉu 4 góc H1 | 1,926 | Pinnacle / Anti · 14:49:35 12/12 | 52,8% | -4,0% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mẫu không nghiêng hơn thị trường | 4/5 (80%) • cùng sân 2/2 (100%) |
| Chấp góc FT | Avispa Fukuoka +1,5 góc FT | 1,909 | Pinnacle / Anti · 14:49:35 12/12 | 51,4% | -2,8% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mô hình ngược chiều | 6/9 (67%) • cùng sân 4/4 (100%) |

### 13:00 — Nagoya Grampus – Mito Hollyhock

- **Ưu tiên** KHÔNG VÀO
- **Trọng tài** Chưa công bố (CHỜ CÔNG BỐ)
- **Lực lượng / XI dự kiến** Nagoya Grampus: chấn thương: Haruya Fujii (+2 ít ra sân) • treo giò: không • nghi ngờ: thiếu dữ liệu – chưa xác nhận đủ danh sách • đội hình dự kiến 3-4-2-1, trụ cột có thể dự bị: Takuya Uchida, Yuya Yamagishi  /  Mito Hollyhock: chấn thương: không trụ cột (+3 ít ra sân) • treo giò: Takumi Mase • nghi ngờ: thiếu dữ liệu – chưa xác nhận đủ danh sách • đội hình dự kiến 4-4-2, trụ cột có thể dự bị: Yuri Tamura. XI chính thức chưa công bố.
- **Đội hình mô phỏng** Nagoya Grampus 3-4-2-1 (mô phỏng + XI dự kiến): tấn công 1 (tương đương mẫu) • phòng ngự 0,93 (tương đương mẫu) • tổng 0,97 (tương đương mẫu) • khớp XI dự kiến 8/11 • trụ cột có thể dự bị: Takuya Uchida, Yuya Yamagishi  /  Mito Hollyhock 4-4-2 (mô phỏng + XI dự kiến): tấn công 1,08 (tương đương mẫu) • phòng ngự 1,01 (tương đương mẫu) • tổng 1,04 (tương đương mẫu) • khớp XI dự kiến 9/11 • trụ cột có thể dự bị: Yuri Tamura
- **BXH và lịch** Nagoya Grampus #12 (22 điểm) (J. League), nghỉ 8 ngày, J. League gặp Sanfrecce Hiroshima ngày 19/12 (sau 6 ngày) / Mito Hollyhock #16 (19 điểm) (J. League), nghỉ 8 ngày, J. League gặp FC Tokyo ngày 19/12 (sau 6 ngày).
- **Đối đầu** H2H 5 năm: 0 trận • Nagoya Grampus 0T-0H-0B • H2H MỎNG.
- **Anti ↔ máy** Phong độ trùng ID nhà/khách 10/10 Anti, 10 máy · 10/10 Anti, 10 máy. Nagoya Grampus (vàng khác số 1). Trọng tài Anti ↔ máy: khớp các trường chung. H2H Anti lưu 2 trận (0 trong 5 năm), máy lưu 2 (0 trong 5 năm trước lọc tỷ số 90 phút), trùng 2 ID · bàn H1 chỉ Anti 2, góc FT chỉ Anti 2.

| Thị trường | Cửa và mốc | Giá | Nguồn · giờ VN | P mô hình | EV | Tier | Lý do | H2H |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | Mito Hollyhock +0,75 FT | 1,935 | Pinnacle / Anti · 14:49:35 12/12 | 57,6% | +3,0% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mẫu không nghiêng hơn thị trường | không có trận đủ điều kiện trong 5 năm |
| T/X bàn FT | Xỉu 2,5 bàn FT | 1,98 | Pinnacle / Anti · 14:49:35 12/12 | 60,0% | +8,9% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · chưa đạt đồng thời các điều kiện mục 8/18b | không có trận đủ điều kiện trong 5 năm |
| T/X góc FT | Xỉu 9 góc FT | 1,917 | Pinnacle / Anti · 14:49:35 12/12 | 59,7% | -2,4% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · EV dưới 2% sau khi co mẫu về thị trường | chưa có số liệu góc/thẻ từng trận |
| T/X góc H1 | Xỉu 4 góc H1 | 2,02 | Pinnacle / Anti · 14:49:35 12/12 | 59,0% | +1,8% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mẫu không nghiêng hơn thị trường | chưa có số liệu góc/thẻ từng trận |
| Chấp góc FT | Mito Hollyhock +2 góc FT | 1,935 | Pinnacle / Anti · 14:49:35 12/12 | 58,6% | +5,2% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mẫu co 54% chưa hơn hòa vốn 52% đủ 3 điểm | chưa có số liệu góc/thẻ từng trận |

### 13:00 — Urawa Red Diamonds – Kawasaki Frontale

- **Ưu tiên** KHÔNG VÀO
- **Trọng tài** Chưa công bố (CHỜ CÔNG BỐ)
- **Lực lượng / XI dự kiến** Urawa Red Diamonds: chấn thương: thiếu dữ liệu – chưa xác nhận đủ danh sách • treo giò: không • nghi ngờ: thiếu dữ liệu – chưa xác nhận đủ danh sách • đội hình dự kiến 4-3-3, trụ cột có thể dự bị: Yuta Miyamoto, Hayate Ueki  /  Kawasaki Frontale: chấn thương: Yuki Yamamoto (+2 ít ra sân) • treo giò: không • nghi ngờ: thiếu dữ liệu – chưa xác nhận đủ danh sách • đội hình dự kiến 4-2-3-1. XI chính thức chưa công bố.
- **Đội hình mô phỏng** Urawa Red Diamonds 4-3-3 (mô phỏng + XI dự kiến): tấn công 1,01 (tương đương mẫu) • phòng ngự 1,02 (tương đương mẫu) • tổng 1,01 (tương đương mẫu) • khớp XI dự kiến 9/11 • trụ cột có thể dự bị: Yuta Miyamoto, Hayate Ueki  /  Kawasaki Frontale 4-2-3-1 (mô phỏng + XI dự kiến): tấn công 1,03 (tương đương mẫu) • phòng ngự 1,15 (MẠNH HƠN mẫu) • tổng 1,08 (tương đương mẫu) • khớp XI dự kiến 11/11
- **BXH và lịch** Urawa Red Diamonds #10 (24 điểm) (J. League), nghỉ 8 ngày, J. League gặp V-Varen Nagasaki ngày 19/12 (sau 6 ngày) / Kawasaki Frontale #7 (28 điểm) (J. League), nghỉ 8,9 ngày, J. League gặp Kashiwa Reysol ngày 19/12 (sau 6 ngày).
- **Đối đầu** H2H 5 năm: 10 trận • Urawa Red Diamonds 3T-5H-2B • TB 3,2 bàn • 10,1 góc (8/10 trận) • 2,4 thẻ (7/10 trận) • Cờ: DỚP SÂN NHÀ.
- **Anti ↔ máy** Phong độ trùng ID nhà/khách 10/10 Anti, 10 máy · 10/10 Anti, 10 máy. Urawa Red Diamonds (vàng khác số 2, đỏ khác số 1) / Kawasaki Frontale (vàng khác số 1). Trọng tài Anti ↔ máy: khớp các trường chung. H2H Anti lưu 46 trận (15 trong 5 năm), máy lưu 10 (10 trong 5 năm trước lọc tỷ số 90 phút), trùng 10 ID · thẻ quy đổi chỉ Anti 2, góc FT chỉ Anti 1.

| Thị trường | Cửa và mốc | Giá | Nguồn · giờ VN | P mô hình | EV | Tier | Lý do | H2H |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | Kawasaki Frontale 0 FT | 2,11 | Pinnacle / Anti · 14:49:35 12/12 | 47,8% | +0,2% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mô hình ngược chiều | 2/5 (40%) • cùng sân 0/3 (0%) |
| T/X bàn FT | Xỉu 3 bàn FT | 2,00 | Pinnacle / Anti · 14:49:35 12/12 | 53,9% | +1,7% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · EV dưới 2% sau khi co mẫu về thị trường | 4/9 (44%) • cùng sân 4/5 (80%) |
| T/X góc FT | Tài 9,5 góc FT | 1,847 | Pinnacle / Anti · 14:49:35 12/12 | 52,2% | -0,1% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mô hình ngược chiều | 4/8 (50%) • cùng sân 2/5 (40%) |
| T/X góc H1 | Tài 4,5 góc H1 | 1,901 | Pinnacle / Anti · 14:49:35 12/12 | 51,3% | -1,5% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · mô hình ngược chiều | 3/7 (43%) • cùng sân 2/4 (50%) |
| Chấp góc FT | Urawa Red Diamonds -1 góc FT | 1,935 | Pinnacle / Anti · 14:49:35 12/12 | 54,3% | +2,6% | C | Thiếu nguồn lực lượng (§7, 0l), tối đa C · chưa đạt đồng thời các điều kiện mục 8/18b | 4/7 (57%) • cùng sân 3/4 (75%) |

