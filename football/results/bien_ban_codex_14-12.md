# Biên bản Codex — Phân tích trước trận 14/12/2026

- Đã đọc toàn văn `rules/quy_chuan.md`. SHA-256 rút gọn `59f07fc7a40d`, khớp metadata A1 cả 6 tab. 250 ca kiểm ý nghĩa đạt. C33 nhận 3 gói Anti cho 4 trận.
- **Cổng ĐẠT 0 lỗi**, 4 trận, 24 kèo, **2.812 ô**. Ô lối đá dài nhất cột BL là La Liga BL327 (894/900 ký tự). Bundesliga dài nhất BL225 (629/900).
- Kế hoạch tại `results/ke_hoach_ghi_14-12.json`, biên bản kỹ thuật tại `results/bien_ban_14-12.json`. Mô phỏng dùng `results/so_do.json` và `results/doc_lai.json` đã có dữ liệu 13/12 sau ghi. Không đọc lại hay ghi Google Sheet.
- **Chờ giá thẻ FT** ở Real Sociedad – Getafe và Real Madrid – Osasuna. Pinnacle chưa mở ở ảnh chụp, Anti chưa tìm được cặp giá hai cửa từ nhà cái khác. Cửa/mốc trong bảng là tham chiếu mô hình, giá và EV để trống.

## TOP từng khung giờ Việt Nam

| Giờ | TOP 1 | TOP 2 |
|---|---|---|
| 00:30 | Getafe +1 FT @1,943 (A, EV +11,3%) | Getafe +2,5 góc FT @1,862 (B, EV +7,5%) |
| 01:30 | — | — |
| 02:00 | Tài 3 bàn FT @1,847 (B, EV +8,1%) | Xỉu 4,5 góc H1 @1,917 (B, EV +6,0%) |
| 03:00 | Xỉu 3,75 bàn FT @1,926 (A, EV +10,2%) | — |

## Chi tiết từng trận

XS mô hình lấy từ trường `pm` và EV lấy từ `ev` của bộ máy. Giờ lấy giá theo giờ Việt Nam ngày 12/12/2026. H2H từng kèo ghi số lần có lãi tương đương trên toàn mẫu / cùng sân. Các ảnh chụp giá thiếu đối chứng trước–sau theo mục 16(c1)(d).

Đối chiếu Anti ↔ máy theo ID. Cả 8 mẫu đội đều trùng 10/10 trận. Tỷ số H1/FT, góc FT, tổng góc H1, xG, sút và sút trúng khớp trong mẫu phong độ đã đối chiếu. H2H trùng cả 10 ID gần nhất ở mỗi trận. Anti lưu lịch sử dài hơn, bộ máy dùng các trận đủ điều kiện trong 5 năm theo mục 31. Thẻ H2H Anti được quy từ vàng + 2 × đỏ, phía máy đếm theo mục 12. Biên bản giữ kết quả bộ máy.

### 00:30 — Real Sociedad – Getafe (LL)

- **Ưu tiên** 1. Getafe +1 FT @1,943 (A, EV +11,3%) · 2. Getafe +2,5 góc FT @1,862 (B, EV +7,5%)
- **Trọng tài** Chưa công bố theo cả Anti và bộ máy. Anti ghi CTA/RFEF chưa công bố phân công vòng 16 tại thời điểm thu.
- **Lực lượng và XI dự kiến** Real Sociedad 4-1-4-1, ít ra sân có 2 chấn thương, 1 treo giò và 2 nghi ngờ. Sarr và Óskarsson có thể dự bị. Getafe 5-3-2, Djené chấn thương, Boselli và Terrats treo giò, thêm 4 chấn thương và 2 nghi ngờ ở nhóm ít ra sân. XI chính thức chưa công bố.
- **H2H** 5 năm, 9 trận • Real Sociedad 3T-3H-3B • TB 2,3 bàn • 6,4 góc • 4,4 thẻ.
- **Anti ↔ máy** Phong độ lệch số vàng/đỏ 2/1 trận của Sociedad, 4/2 của Getafe. H2H Anti lưu 30 trận, máy dùng 9 trong 5 năm. Trong 10 ID trùng, 1 trận ngoài 5 năm chỉ Anti có tỷ số H1, góc FT và thẻ. Máy có thêm tổng góc H1 ở 2 trận.

| Thị trường | Cửa và mốc | Giá | Nguồn và giờ VN | XS mô hình | EV | Tier | Lý do | H2H toàn mẫu / cùng sân |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | Getafe +1 FT | 1,943 | Pinnacle / Anti · 15:19:37 12/12 | 60,5% | +11,3% | A | Mẫu 68,8%, hòa vốn 51,5%, EV mô hình +18,3% | 6/7 (86%) / 3/4 (75%) |
| T/X bàn FT | Tài 2,75 bàn FT | 2,05 | Pinnacle / Anti · 15:19:37 12/12 | 51,5% | +1,2% | C | EV dưới 2% sau khi co mẫu về thị trường | 2,5/9 (28%) / 1,5/5 (30%) |
| T/X góc FT | Tài 10 góc FT | 1,893 | Pinnacle / Anti · 15:19:37 12/12 | 47,4% | -3,4% | C | Mô hình ngược chiều | 0/8 (0%) / 0/5 (0%) |
| T/X góc H1 | Xỉu 4,5 góc H1 | 1,943 | Pinnacle / Anti · 15:19:37 12/12 | 55,0% | -0,4% | C | EV dưới 2% sau khi co mẫu về thị trường | 9/9 (100%) / 5/5 (100%) |
| T/X thẻ FT | Xỉu 5,5 (tham chiếu) | — | Chờ giá | 56,2% | — | C | Thiếu giá hai cửa và trọng tài chưa công bố, trượt T1 | 7/9 (78%) / 3/5 (60%) |
| Chấp góc FT | Getafe +2,5 góc FT | 1,862 | Pinnacle / Anti · 15:19:37 12/12 | 64,5% | +7,5% | B | Mẫu 60%, hòa vốn 53,7%, EV mô hình +20,1%, lối đá trung tính | 4/9 (44%) / 2/5 (40%) |

### 01:30 — Werder Bremen – Bayer Leverkusen (BL)

- **Ưu tiên** KHÔNG VÀO Ưu tiên/TOP. Werder +0,5 và Tài thẻ 4 ở tier C+, thẻ theo RR riêng.
- **Trọng tài** Sören Storks, chặt tay. Mẫu 12 tháng có 24 trận, 4,71 vàng/trận so với 3,76 của giải, 2 đỏ và 20,46 lỗi/trận. Các trường chung khớp Anti. VAR Robert Kampka theo Anti.
- **Lực lượng và XI dự kiến** Cả hai dự kiến 4-2-3-1. Werder có Deman chấn thương, Arthur nghi ngờ và có thể dự bị. Leverkusen có Medina treo giò, Schick nghi ngờ, Equi Fernández và Schick có thể dự bị. XI chính thức chưa công bố.
- **H2H** 5 năm, 8 trận • Werder Bremen 1T-3H-4B • TB 3,5 bàn • 9,4 góc • 4,6 thẻ • Cờ: ĐÁ TỆ KHI GẶP, XEN KẼ TÀI/XỈU.
- **Anti ↔ máy** Phong độ lệch số vàng/đỏ 2/0 trận của Werder, 2/1 của Leverkusen. Ví dụ FM-5881201, vàng 4–2 ↔ 5–4 và đỏ 0–1 ↔ 0–0 theo góc nhìn Leverkusen. H2H Anti lưu 32 trận, máy dùng 8 trong 5 năm. Trong 10 ID trùng, 2 trận ngoài 5 năm chỉ Anti có tỷ số H1, góc FT và thẻ. Máy có thêm tổng góc H1 ở 2 trận.

| Thị trường | Cửa và mốc | Giá | Nguồn và giờ VN | XS mô hình | EV | Tier | Lý do | H2H toàn mẫu / cùng sân |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | Werder Bremen +0,5 FT | 2,03 | Pinnacle / Anti · 15:19:37 12/12 | 56,1% | +6,3% | C+ | Mẫu 5 trận gần nhất của hai đội chỉ đạt 3/10, hạ B xuống C+ (mục 14(8b)) | 4/8 (50%) / 2/4 (50%) |
| T/X bàn FT | Xỉu 3,5 bàn FT | 1,909 | Pinnacle / Anti · 15:19:37 12/12 | 53,4% | -1,1% | C | Mẫu không nghiêng hơn thị trường | 4/8 (50%) / 1/4 (25%) |
| T/X góc FT | Tài 10 góc FT | 1,826 | Pinnacle / Anti · 15:19:37 12/12 | 47,2% | -3,6% | C | Mô hình ngược chiều | 2/6 (33%) / 0/3 (0%) |
| T/X góc H1 | Xỉu 4,5 góc H1 | 1,962 | Pinnacle / Anti · 15:19:37 12/12 | 49,9% | -2,4% | C | Mô hình ngược chiều | 4/8 (50%) / 3/4 (75%) |
| T/X thẻ FT | Tài 4 thẻ FT | 1,862 | Pinnacle / Anti · 15:19:37 12/12 | 73,1% | +8,8% | C+ | Đạt T1, trọng tài cao hơn TB giải 0,95 vàng/trận, T3 giới hạn C+ | 4/7 (57%) / 1/3 (33%) |
| Chấp góc FT | Bayer Leverkusen -1,5 góc FT | 1,855 | Pinnacle / Anti · 15:19:37 12/12 | 52,8% | -1,6% | C | Mô hình ngược chiều | 6/8 (75%) / 3/4 (75%) |

### 02:00 — Crystal Palace – Manchester United (PL)

- **Ưu tiên** 1. Tài 3 bàn FT @1,847 (B, EV +8,1%) · 2. Xỉu 4,5 góc H1 @1,917 (B, EV +6,0%)
- **Trọng tài** Simon Hooper, chặt tay. Mẫu 12 tháng có 35 trận, 4,51 vàng/trận so với 3,87 của giải, 2 đỏ và 21,71 lỗi/trận. Các trường chung khớp Anti. VAR Paul Howard theo Anti.
- **Lực lượng và XI dự kiến** Palace 3-4-2-1, có 2 chấn thương và 2 nghi ngờ ở nhóm ít ra sân. Khalaili, Timber và McNeil có thể dự bị. Man United 4-2-3-1, Yoro chấn thương, Mainoo nghi ngờ, Heaven, Mainoo và Amad Diallo có thể dự bị. XI chính thức chưa công bố.
- **H2H** 5 năm, 10 trận • Crystal Palace 4T-2H-4B • TB 2,2 bàn • 9,6 góc • 4,3 thẻ.
- **Anti ↔ máy** Phong độ lệch số vàng/đỏ 3/2 trận của Palace, 4/3 của Man United. H2H Anti lưu 29 trận, máy dùng 10 trong 5 năm. Trong 10 ID trùng, máy có thêm tổng góc H1 ở 2 trận. Các chỉ số H2H chung còn lại khớp.

| Thị trường | Cửa và mốc | Giá | Nguồn và giờ VN | XS mô hình | EV | Tier | Lý do | H2H toàn mẫu / cùng sân |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | Crystal Palace +0,25 FT | 1,971 | Pinnacle / Anti · 15:19:37 12/12 | 59,1% | +3,9% | C | Mẫu không nghiêng hơn thị trường | 5/10 (50%) / 3/5 (60%) |
| T/X bàn FT | Tài 3 bàn FT | 1,847 | Pinnacle / Anti · 15:19:37 12/12 | 60,4% | +8,1% | B | Mẫu 68,8%, hòa vốn 54,1%, EV mô hình +13,2%, kỳ vọng 3,7 bàn | 1/6 (17%) / 1/4 (25%) |
| T/X góc FT | Xỉu 10 góc FT | 1,943 | Pinnacle / Anti · 15:19:37 12/12 | 50,1% | -2,1% | C | Mô hình ngược chiều | 6/9 (67%) / 4/5 (80%) |
| T/X góc H1 | Xỉu 4,5 góc H1 | 1,917 | Pinnacle / Anti · 15:19:37 12/12 | 58,7% | +6,0% | B | Mẫu 65%, hòa vốn 52,2%, EV mô hình +12,5%, lối đá trung tính | 6/10 (60%) / 3/5 (60%) |
| T/X thẻ FT | Tài 4 thẻ FT | 1,741 | Pinnacle / Anti · 15:19:37 12/12 | 77,7% | +18,9% | C+ | Đạt T1, trọng tài cao hơn TB giải 0,64 vàng/trận, T3 giới hạn C+ | 6/9 (67%) / 3/5 (60%) |
| Chấp góc FT | Crystal Palace +0,5 góc FT | 1,962 | Pinnacle / Anti · 15:19:37 12/12 | 52,8% | +0,3% | C | EV dưới 2% sau khi co mẫu về thị trường | 4/10 (40%) / 3/5 (60%) |

### 03:00 — Real Madrid – Osasuna (LL)

- **Ưu tiên** 1. Xỉu 3,75 bàn FT @1,926 (A, EV +10,2%)
- **Trọng tài** Chưa công bố theo cả Anti và bộ máy. Anti ghi CTA/RFEF chưa công bố phân công vòng 16 tại thời điểm thu.
- **Lực lượng và XI dự kiến** Cả hai dự kiến 4-2-3-1. Real Madrid có Tchouaméni treo giò, Konaté, Valverde và Mbappé có thể dự bị. Osasuna có Abel Bretones và Moi Gómez chấn thương. XI chính thức chưa công bố.
- **H2H** 5 năm, 10 trận • Real Madrid 7T-2H-1B • TB 3,1 bàn • 9,8 góc • 5,1 thẻ • Cờ: DỚP SÂN NHÀ.
- **Anti ↔ máy** Phong độ lệch số vàng/đỏ 3/1 trận của Real Madrid, 2/1 của Osasuna. H2H Anti lưu 27 trận, máy dùng 10 trong 5 năm. Trong 10 ID trùng, máy có thêm tổng góc H1 ở 3 trận, thẻ quy đổi lệch 3 trận (ví dụ FM-4837116, 3 ↔ 4).

| Thị trường | Cửa và mốc | Giá | Nguồn và giờ VN | XS mô hình | EV | Tier | Lý do | H2H toàn mẫu / cùng sân |
|---|---|---:|---|---:|---:|---|---|---|
| Chấp bàn FT | Osasuna +2,5 FT | 1,909 | Pinnacle / Anti · 15:19:37 12/12 | 75,2% | +21,2% | C+ | Ước tính lệch thị trường 12,6 điểm %, giới hạn C+ (mục 8) | 8/10 (80%) / 3/5 (60%) |
| T/X bàn FT | Xỉu 3,75 bàn FT | 1,926 | Pinnacle / Anti · 15:19:37 12/12 | 60,1% | +10,2% | A | Mẫu 70%, hòa vốn 51,9%, EV mô hình +16,2%, kỳ vọng 3,4 bàn | 6/10 (60%) / 3/5 (60%) |
| T/X góc FT | Tài 10,5 góc FT | 1,87 | Pinnacle / Anti · 15:19:37 12/12 | 45,9% | -4,2% | C | Mô hình ngược chiều | 3/10 (30%) / 2/5 (40%) |
| T/X góc H1 | Xỉu 5 góc H1 | 1,82 | Pinnacle / Anti · 15:19:37 12/12 | 67,3% | +11,0% | C | Lệch thị trường 9,4 điểm %, cờ dồn ép tạo góc phản bác cửa Xỉu (mục 8 và 28) | 6/10 (60%) / 3/5 (60%) |
| T/X thẻ FT | Xỉu 4,5 (tham chiếu) | — | Chờ giá | 55,6% | — | C | Thiếu giá hai cửa và trọng tài chưa công bố, trượt T1 | 4/10 (40%) / 3/5 (60%) |
| Chấp góc FT | Osasuna +5 góc FT | 1,935 | Pinnacle / Anti · 15:19:37 12/12 | 62,1% | +10,7% | C | Lệch thị trường 8,2 điểm %, lối đá Real Madrid phản bác cửa Osasuna (mục 8 và 30(c)) | 7/10 (70%) / 2/5 (40%) |

## Lỗi

Cổng chặn ghi 0 lỗi. Các chênh lệch số liệu Anti ↔ máy nằm ở từng trận phía trên.
