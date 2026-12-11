# Biên bản chấm kết quả và RR 05–06/12/2026

Đã đọc toàn văn quy chuẩn cùng QUY_TRINH.md, DIEU_PHOI_CODEX.md mục 3/4/4a và quy_trinh_cham_02.md. SHA-256 của quy chuẩn bắt đầu bằng **6713f8cafc5a**. **ĐỒNG BỘ** với metadata và toàn văn ghi chú A1 của sáu tab. 223 ca kiểm ý nghĩa đạt. Bản đọc chuẩn lúc 00:05 UTC ngày 11/12, bộ máy HEAD 2dedda9.

## Nghiệm thu kế hoạch ngày

| Ngày/phần | Trận | Có RR | Dừng chốt | Ô thay đổi | Cổng cuối | Kiểm đủ |
| --- | --- | --- | --- | --- | --- | --- |
| 05/12 | 14 | 84 | 0 | 144 | ĐẠT 0 lỗi | ĐẠT 0 lỗi |
| 06/12 | 12 | 40 | 30 | 140 | ĐẠT 0 lỗi | ĐẠT 0 lỗi |
| 06/12 • J1 | 4 | 0 | 20 | 40 | ĐẠT 0 lỗi | ĐẠT 0 lỗi |

- 05/12 PL/LL/BL: 84 kèo định giá và chấm qua cổng. 72 dòng cần ghi, 12 dòng đã có kết quả trên Sheet được giữ nguyên. Cả 12 kết quả khớp bộ chấm.
- Phục hồi 42 dòng từ hồ sơ repo và ba lượt chốt đã qua cổng. PL 220, 300–304 từ chot_1930/lan4. LL 211, 255–259 từ chot_2000. BL 195–199, 209–213, 250–269 từ chot_2130. Giá, cửa, mốc, tier và nhãn theo Sheet. Đội hình đối chiếu BK và 11 người mỗi đội từ FotMob đúng ID. 25 dòng giữ xác suất/EV nguyên độ chính xác từ hồ sơ khớp. 17 dòng dùng EV làm tròn ghi ở AY và kiểm xác suất mô hình suy ra với AV/AY. RR dùng giá chốt chính xác của Sheet. [Đối chiếu 42 dòng](doi_chieu_phuc_hoi_luot3.json)
- Lần đầu 05/12 xuất lỗi nguyên văn dưới đây. Bản dựng đã có bước 8 hạ C+ từ AY261. Lượt phục hồi đầu tiên thêm trùng bước khi gắn lý do. Đã sửa dữ liệu bước kiểm để khớp nguyên văn AY261 và chạy lại cổng. [Nhật ký lần đầu](chay_cham_05-12_lan_dau.log)

> BL RB Leipzig (Nhà) – Mainz 05 (Khách) AY261: mục 0(j) trạng thái kiểm lệch bước có dữ liệu

- 06/12 PL/LL/BL: 30 kèo trong các khung Nam dừng chốt lúc 21:53 và 23:32 ngày 05/12 có AZ thực tế và BA «Không chốt (Nam dừng lịch chốt)». Năm trận là Forest–Brighton, Villarreal–Sociedad, Frankfurt–Bremen, Brentford–Man City và Barcelona–Celta. LL 279 và 284 thiếu giá, bỏ qua.
- 06/12 J1: dùng bản phân tích lúc 11:17 cho cả engine và sheet_engine của J1. 20 dòng 230–249 có AZ thực tế và BA «Không chốt (Nam dừng lịch chốt J1)». Tiền lệ đúng nằm trong ke_hoach_sua_BA_210-229.json của cham_05-12_1807. Kế hoạch 06:07 và tệp repo nguyên thủy vẫn chứa nhãn chờ.
- Cả ba kế hoạch đã chạy lại rules/cong_chan.py và kiểm đối chiếu AZ/BA bằng chế độ chấm trên mô phỏng. kiem_du.py --sau-tran đạt 0 lỗi. Trình đọc doc_ke_hoach nhận đủ cả năm tệp. Bảng RR ngày lấy từ công thức A5 theo AZ/BA, như mẫu CL 09/12. Công thức hiện có chỉ tính các trạng thái thắng/thua/hoàn.
- Kế hoạch tuần nối tiếp sau hàng 295. Vùng đích N296:V722 kiểm tra còn trống. Tab hiện có 300 hàng. Kế hoạch tuần mở rộng 422 hàng trước khi ghi N:V trong cùng batchUpdate, rồi thêm khóa chi tiết vào data validation B1. B1 giữ mục hiện chọn. Khung tuần dùng công thức A4 đọc tới hàng 2000. Google Sheet chưa được ghi. Không commit.

[05/12](ke_hoach_ghi_05-12.json) · [06/12](ke_hoach_ghi_06-12.json) · [J1 06/12](ke_hoach_ghi_06-12_J1.json) · [Vé thật](ke_hoach_ve.json) · [Kế hoạch tuần](ke_hoach_rr_tuan.json) · [Báo cáo tuần](rr_tuan_30-11_06-12.md)

## RR ngày theo giải

Thắng/thua gồm cả nửa. Chấp góc tính trong RR chung và hiện dòng riêng. Kèo thẻ tách mục 29. Phần vốn mô hình chỉ lấy kèo chung với A/B 1R, C+ 0,5R, C 0R.

### 05/12 • PL

| Nhóm | Kèo | T–B–H | RR | ROI | Kỳ vọng | ĐLC | z |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Toàn bộ trừ thẻ | 25 | 15–8–2 | +5,36 | +21,4% | +1,23 | +4,73 | +0,87 |
| Ưu tiên | 0 | — | — | — | — | — | — |
| Không ưu tiên | 25 | 15–8–2 | +5,36 | +21,4% | +1,23 | +4,73 | +0,87 |
| TOP | 0 | — | — | — | — | — | — |
| Tier A | 1 | 1–0–0 | +1,15 | +115,0% | +0,13 | +1,07 | +0,95 |
| Tier B | 1 | 1–0–0 | +0,45 | +45,1% | +0,10 | +0,94 | +0,37 |
| Tier C+ | 8 | 6–1–1 | +4,42 | +55,2% | +0,78 | +2,64 | +1,38 |
| Tier C | 15 | 7–7–1 | −0,66 | −4,4% | +0,23 | +3,65 | −0,24 |
| Chấp bàn | 5 | 3–2–0 | +0,52 | +10,3% | +0,48 | +2,23 | +0,02 |
| Tài/Xỉu bàn | 5 | 3–1–1 | +2,41 | +48,2% | +0,01 | +2,22 | +1,08 |
| Góc FT | 5 | 3–1–1 | +1,52 | +30,4% | +0,30 | +2,00 | +0,61 |
| Góc H1 | 5 | 3–2–0 | +0,33 | +6,6% | +0,02 | +2,03 | +0,15 |
| Chấp góc FT | 5 | 3–2–0 | +0,58 | +11,6% | +0,41 | +2,08 | +0,08 |
| Thẻ riêng | 5 | 4–1–0 | +2,30 | +46,0% | +0,19 | +2,05 | +1,03 |

Vốn mô hình 6 R, lãi/lỗ +3,81 R, ROI +63,5%.

### 05/12 • LL

| Nhóm | Kèo | T–B–H | RR | ROI | Kỳ vọng | ĐLC | z |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Toàn bộ trừ thẻ | 15 | 4–11–0 | −5,96 | −39,7% | +0,34 | +3,73 | −1,69 |
| Ưu tiên | 0 | — | — | — | — | — | — |
| Không ưu tiên | 15 | 4–11–0 | −5,96 | −39,7% | +0,34 | +3,73 | −1,69 |
| TOP | 0 | — | — | — | — | — | — |
| Tier A | 0 | — | — | — | — | — | — |
| Tier B | 1 | 0–1–0 | −1,00 | −100,0% | +0,07 | +0,90 | −1,19 |
| Tier C+ | 3 | 1–2–0 | −0,88 | −29,3% | +0,27 | +1,71 | −0,67 |
| Tier C | 11 | 3–8–0 | −4,08 | −37,1% | +0,00 | +3,19 | −1,28 |
| Chấp bàn | 3 | 1–2–0 | −0,37 | −12,3% | +0,21 | +1,76 | −0,33 |
| Tài/Xỉu bàn | 3 | 0–3–0 | −2,00 | −66,7% | −0,04 | +1,77 | −1,11 |
| Góc FT | 3 | 1–2–0 | −1,29 | −43,0% | +0,01 | +1,58 | −0,82 |
| Góc H1 | 3 | 1–2–0 | −1,42 | −47,3% | −0,01 | +1,54 | −0,92 |
| Chấp góc FT | 3 | 1–2–0 | −0,88 | −29,3% | +0,17 | +1,69 | −0,62 |
| Thẻ riêng | 3 | 1–2–0 | −1,04 | −34,7% | +0,11 | +1,62 | −0,71 |

Vốn mô hình 2.5 R, lãi/lỗ −1,44 R, ROI −57,6%.

### 05/12 • BL

| Nhóm | Kèo | T–B–H | RR | ROI | Kỳ vọng | ĐLC | z |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Toàn bộ trừ thẻ | 30 | 14–15–1 | −2,13 | −7,1% | +1,29 | +5,17 | −0,66 |
| Ưu tiên | 0 | — | — | — | — | — | — |
| Không ưu tiên | 30 | 14–15–1 | −2,13 | −7,1% | +1,29 | +5,17 | −0,66 |
| TOP | 0 | — | — | — | — | — | — |
| Tier A | 0 | — | — | — | — | — | — |
| Tier B | 1 | 1–0–0 | +0,52 | +52,0% | +0,05 | +1,02 | +0,46 |
| Tier C+ | 5 | 3–2–0 | +0,75 | +15,0% | +0,67 | +2,12 | +0,04 |
| Tier C | 24 | 10–13–1 | −3,40 | −14,2% | +0,56 | +4,61 | −0,86 |
| Chấp bàn | 6 | 4–2–0 | +1,69 | +28,2% | +0,45 | +2,33 | +0,53 |
| Tài/Xỉu bàn | 6 | 4–2–0 | +1,80 | +30,0% | +0,44 | +2,40 | +0,57 |
| Góc FT | 6 | 1–4–1 | −3,10 | −51,7% | −0,13 | +2,21 | −1,35 |
| Góc H1 | 6 | 1–5–0 | −3,80 | −63,3% | −0,18 | +2,47 | −1,46 |
| Chấp góc FT | 6 | 4–2–0 | +1,28 | +21,3% | +0,71 | +2,13 | +0,27 |
| Thẻ riêng | 6 | 2–4–0 | −2,40 | −40,0% | +0,05 | +2,20 | −1,12 |

Vốn mô hình 3.5 R, lãi/lỗ +0,89 R, ROI +25,6%.

### 05/12 • J1, bản đọc có sẵn

| Nhóm | Kèo | T–B–H | RR | ROI | Kỳ vọng | ĐLC | z |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Toàn bộ trừ thẻ | 5 | 1–4–0 | −2,98 | −59,6% | — | — | — |
| Ưu tiên | 0 | — | — | — | — | — | — |
| Không ưu tiên | 5 | 1–4–0 | −2,98 | −59,6% | — | — | — |
| TOP | 0 | — | — | — | — | — | — |
| Tier A | 0 | — | — | — | — | — | — |
| Tier B | 0 | — | — | — | — | — | — |
| Tier C+ | 0 | — | — | — | — | — | — |
| Tier C | 5 | 1–4–0 | −2,98 | −59,6% | — | — | — |
| Chấp bàn | 1 | 1–0–0 | +1,02 | +102,0% | — | — | — |
| Tài/Xỉu bàn | 1 | 0–1–0 | −1,00 | −100,0% | — | — | — |
| Góc FT | 1 | 0–1–0 | −1,00 | −100,0% | — | — | — |
| Góc H1 | 1 | 0–1–0 | −1,00 | −100,0% | — | — | — |
| Chấp góc FT | 1 | 0–1–0 | −1,00 | −100,0% | — | — | — |
| Thẻ riêng | 0 | — | — | — | — | — | — |

Vốn mô hình 0 R, lãi/lỗ +0,00 R, ROI —.

### 06/12 • PL

| Nhóm | Kèo | T–B–H | RR | ROI | Kỳ vọng | ĐLC | z |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Toàn bộ trừ thẻ | 15 | 8–6–1 | +0,96 | +6,4% | +0,73 | +3,68 | +0,06 |
| Ưu tiên | 0 | — | — | — | — | — | — |
| Không ưu tiên | 15 | 8–6–1 | +0,96 | +6,4% | +0,73 | +3,68 | +0,06 |
| TOP | 0 | — | — | — | — | — | — |
| Tier A | 0 | — | — | — | — | — | — |
| Tier B | 2 | 2–0–0 | +1,97 | +98,5% | +0,19 | +1,40 | +1,28 |
| Tier C+ | 4 | 1–3–0 | −2,09 | −52,3% | +0,31 | +1,83 | −1,31 |
| Tier C | 9 | 5–3–1 | +1,08 | +12,0% | +0,23 | +2,87 | +0,30 |
| Chấp bàn | 3 | 3–0–0 | +2,38 | +79,3% | +0,21 | +1,68 | +1,29 |
| Tài/Xỉu bàn | 3 | 2–1–0 | +1,05 | +35,0% | +0,09 | +1,68 | +0,57 |
| Góc FT | 3 | 1–2–0 | −1,27 | −42,3% | −0,02 | +1,57 | −0,79 |
| Góc H1 | 3 | 2–1–0 | +0,80 | +26,7% | +0,10 | +1,60 | +0,43 |
| Chấp góc FT | 3 | 0–2–1 | −2,00 | −66,7% | +0,35 | +1,68 | −1,40 |
| Thẻ riêng | 3 | 1–2–0 | −1,00 | −33,3% | −0,10 | +1,62 | −0,55 |

Vốn mô hình 4 R, lãi/lỗ +0,92 R, ROI +23,1%.

### 06/12 • LL

| Nhóm | Kèo | T–B–H | RR | ROI | Kỳ vọng | ĐLC | z |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Toàn bộ trừ thẻ | 10 | 6–4–0 | +0,99 | +9,9% | +0,17 | +2,98 | +0,28 |
| Ưu tiên | 0 | — | — | — | — | — | — |
| Không ưu tiên | 10 | 6–4–0 | +0,99 | +9,9% | +0,17 | +2,98 | +0,28 |
| TOP | 0 | — | — | — | — | — | — |
| Tier A | 0 | — | — | — | — | — | — |
| Tier B | 1 | 1–0–0 | +0,99 | +99,0% | +0,08 | +0,99 | +0,92 |
| Tier C+ | 3 | 0–3–0 | −3,00 | −100,0% | +0,25 | +1,73 | −1,88 |
| Tier C | 6 | 5–1–0 | +3,00 | +50,1% | −0,16 | +2,22 | +1,43 |
| Chấp bàn | 2 | 1–1–0 | −0,01 | −0,5% | +0,27 | +1,43 | −0,20 |
| Tài/Xỉu bàn | 2 | 2–0–0 | +1,70 | +84,8% | −0,01 | +1,30 | +1,31 |
| Góc FT | 2 | 0–2–0 | −2,00 | −100,0% | −0,04 | +1,39 | −1,41 |
| Góc H1 | 2 | 2–0–0 | +1,58 | +79,0% | −0,05 | +1,25 | +1,30 |
| Chấp góc FT | 2 | 1–1–0 | −0,27 | −13,6% | −0,01 | +1,29 | −0,21 |
| Thẻ riêng | 0 | — | — | — | — | — | — |

Vốn mô hình 2.5 R, lãi/lỗ −0,51 R, ROI −20,4%.

### 06/12 • BL

| Nhóm | Kèo | T–B–H | RR | ROI | Kỳ vọng | ĐLC | z |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Toàn bộ trừ thẻ | 10 | 4–4–2 | −0,07 | −0,7% | +0,21 | +2,94 | −0,10 |
| Ưu tiên | 0 | — | — | — | — | — | — |
| Không ưu tiên | 10 | 4–4–2 | −0,07 | −0,7% | +0,21 | +2,94 | −0,10 |
| TOP | 0 | — | — | — | — | — | — |
| Tier A | 1 | 1–0–0 | +1,07 | +107,0% | +0,11 | +1,03 | +0,93 |
| Tier B | 0 | — | — | — | — | — | — |
| Tier C+ | 1 | 0–1–0 | −0,50 | −50,0% | +0,06 | +1,07 | −0,53 |
| Tier C | 8 | 3–3–2 | −0,64 | −8,0% | +0,04 | +2,54 | −0,27 |
| Chấp bàn | 2 | 1–1–0 | +0,30 | +15,0% | +0,05 | +1,40 | +0,18 |
| Tài/Xỉu bàn | 2 | 1–1–0 | +0,07 | +3,5% | +0,14 | +1,38 | −0,05 |
| Góc FT | 2 | 1–1–0 | −0,21 | −10,5% | +0,03 | +1,30 | −0,18 |
| Góc H1 | 2 | 1–1–0 | −0,23 | −11,5% | +0,01 | +1,16 | −0,21 |
| Chấp góc FT | 2 | 0–0–2 | +0,00 | +0,0% | −0,01 | +1,34 | +0,01 |
| Thẻ riêng | 2 | 2–0–0 | +1,40 | +70,0% | +0,13 | +1,15 | +1,10 |

Vốn mô hình 1.5 R, lãi/lỗ +0,82 R, ROI +54,7%.

### 06/12 • J1

| Nhóm | Kèo | T–B–H | RR | ROI | Kỳ vọng | ĐLC | z |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Toàn bộ trừ thẻ | 0 | — | — | — | — | — | — |
| Ưu tiên | 0 | — | — | — | — | — | — |
| Không ưu tiên | 0 | — | — | — | — | — | — |
| TOP | 0 | — | — | — | — | — | — |
| Tier A | 0 | — | — | — | — | — | — |
| Tier B | 0 | — | — | — | — | — | — |
| Tier C+ | 0 | — | — | — | — | — | — |
| Tier C | 0 | — | — | — | — | — | — |
| Chấp bàn | 0 | — | — | — | — | — | — |
| Tài/Xỉu bàn | 0 | — | — | — | — | — | — |
| Góc FT | 0 | — | — | — | — | — | — |
| Góc H1 | 0 | — | — | — | — | — | — |
| Chấp góc FT | 0 | — | — | — | — | — | — |
| Thẻ riêng | 0 | — | — | — | — | — | — |

Vốn mô hình 0 R, lãi/lỗ +0,00 R, ROI —.

## Từng trận và từng kèo

Số thẻ vàng gồm hai lần cảnh cáo khi bị truất quyền vì vàng thứ hai. Cột đỏ ghi đỏ trực tiếp. Kèo có R dùng đúng giá đang ở Sheet.

### 05/12 • BL • 02:30 • Bayern München – Paderborn

H1 1–0 | FT 1–0 | Góc H1 3.0 | Góc FT 7–4 = 11 | Vàng 2–1 | Đỏ 0–0 | Quy đổi 2–1
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/match/5881244)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 190 | Chấp bàn | Paderborn +2,25 FT @1,909 | C | — | Thắng (đã có trên Sheet) | +0,91 |
| 191 | Tài/Xỉu bàn | Xỉu 4,25 bàn FT @1,87 | C | — | Thắng (đã có trên Sheet) | +0,87 |
| 192 | Góc FT | Xỉu 11 góc FT @1,78 | C | — | Hoàn (đã có trên Sheet) | +0,00 |
| 193 | Góc H1 | Xỉu 4,5 góc H1 @2,2 | C | — | Thắng (đã có trên Sheet) | +1,20 |
| 208 | Chấp góc FT | Paderborn +5,5 góc FT @1,86 | C | — | Thắng (đã có trên Sheet) | +0,86 |
| 194 | Thẻ riêng | Xỉu 2,5 thẻ FT @1,78 | C | — | Thua (đã có trên Sheet) | −1,00 |

### 05/12 • BL • 21:30 • Augsburg – 1. FC Köln

H1 0–0 | FT 2–0 | Góc H1 6.0 | Góc FT 7–2 = 9 | Vàng 2–3 | Đỏ 0–0 | Quy đổi 2–3
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5881242)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 195 | Chấp bàn | 1. FC Köln +0,5 FT @1,885 | C+ | — | Thua | −1,00 |
| 196 | Tài/Xỉu bàn | Tài 3,25 bàn FT @1,99 | C | — | Thua | −1,00 |
| 197 | Góc FT | Xỉu 10 góc FT @1,9 | C | — | Thắng | +0,90 |
| 198 | Góc H1 | Xỉu 4,5 góc H1 @1,98 | C | — | Thua | −1,00 |
| 209 | Chấp góc FT | 1. FC Köln +1 góc FT @1,71 | C | — | Thua | −1,00 |
| 199 | Thẻ riêng | Tài 3,5 thẻ FT @1,727 | C | — | Thắng | +0,73 |

### 05/12 • BL • 21:30 • Bayer Leverkusen – Borussia Mönchengladbach

H1 0–1 | FT 3–1 | Góc H1 12.0 | Góc FT 14–2 = 16 | Vàng 1–1 | Đỏ 0–0 | Quy đổi 1–1
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5881243)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 250 | Chấp bàn | Borussia Mönchengladbach +1,5 FT @1,98 | C+ | — | Thua | −1,00 |
| 251 | Tài/Xỉu bàn | Xỉu 3,75 bàn FT @2,03 | C | — | Thua nửa | −0,50 |
| 252 | Góc FT | Xỉu 10,5 góc FT @1,79 | C | — | Thua | −1,00 |
| 253 | Góc H1 | Xỉu 4,5 góc H1 @2,1 | C | — | Thua | −1,00 |
| 210 | Chấp góc FT | Borussia Mönchengladbach +4,5 góc FT @1,8 | C | — | Thua | −1,00 |
| 254 | Thẻ riêng | Tài 3,5 thẻ FT @1,81 | C | — | Thua | −1,00 |

### 05/12 • BL • 21:30 • Freiburg – Hoffenheim

H1 1–1 | FT 1–1 | Góc H1 3.0 | Góc FT 3–5 = 8 | Vàng 3–1 | Đỏ 0–0 | Quy đổi 3–1
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5881247)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 255 | Chấp bàn | Hoffenheim +0,5 FT @2,04 | C | — | Thắng | +1,04 |
| 256 | Tài/Xỉu bàn | Xỉu 3,25 bàn FT @1,84 | C | — | Thắng | +0,84 |
| 257 | Góc FT | Tài 9,5 góc FT @1,88 | C | — | Thua | −1,00 |
| 258 | Góc H1 | Tài 4,5 góc H1 @1,92 | C | — | Thua | −1,00 |
| 211 | Chấp góc FT | Hoffenheim +1,5 góc FT @1,74 | C | — | Thắng | +0,74 |
| 259 | Thẻ riêng | Tài 3,5 thẻ FT @1,87 | C+ | — | Thắng | +0,87 |

### 05/12 • BL • 21:30 • RB Leipzig – Mainz 05

H1 1–1 | FT 1–3 | Góc H1 5.0 | Góc FT 6–6 = 12 | Vàng 0–2 | Đỏ 0–0 | Quy đổi 0–2
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5881248)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 260 | Chấp bàn | Mainz 05 +0,75 FT @1,901 | C | — | Thắng | +0,90 |
| 261 | Tài/Xỉu bàn | Tài 3,25 bàn FT @2,07 | C+ | — | Thắng | +1,07 |
| 262 | Góc FT | Xỉu 10,5 góc FT @1,71 | C | — | Thua | −1,00 |
| 263 | Góc H1 | Xỉu 4,5 góc H1 @2,02 | C | — | Thua | −1,00 |
| 212 | Chấp góc FT | Mainz 05 +2 góc FT @1,75 | C+ | — | Thắng | +0,75 |
| 264 | Thẻ riêng | Tài 3 thẻ FT @1,71 | C | — | Thua | −1,00 |

### 05/12 • BL • 21:30 • Union Berlin – Hamburger SV

H1 1–1 | FT 1–2 | Góc H1 3.0 | Góc FT 3–4 = 7 | Vàng 2–1 | Đỏ 0–0 | Quy đổi 2–1
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5881250)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 265 | Chấp bàn | Hamburger SV +0,25 FT @1,84 | C | — | Thắng | +0,84 |
| 266 | Tài/Xỉu bàn | Tài 2,75 bàn FT @2,04 | B | — | Thắng nửa | +0,52 |
| 267 | Góc FT | Tài 9,5 góc FT @1,83 | C | — | Thua | −1,00 |
| 268 | Góc H1 | Tài 4,5 góc H1 @1,9 | C | — | Thua | −1,00 |
| 213 | Chấp góc FT | Hamburger SV +1 góc FT @1,93 | C+ | — | Thắng | +0,93 |
| 269 | Thẻ riêng | Tài 4 thẻ FT @1,95 | C | — | Thua | −1,00 |

### 05/12 • LL • 03:00 • Deportivo Alavés – Espanyol

H1 1–1 | FT 2–2 | Góc H1 9.0 | Góc FT 9–7 = 16 | Vàng 4–2 | Đỏ 0–1 | Quy đổi 4–4
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/match/5868151)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 250 | Chấp bàn | Espanyol +0,5 FT @2,13 | C | — | Thắng (đã có trên Sheet) | +1,13 |
| 251 | Tài/Xỉu bàn | Xỉu 2,25 bàn FT @2,08 | C | — | Thua (đã có trên Sheet) | −1,00 |
| 252 | Góc FT | Xỉu 9,5 góc FT @1,9 | C | — | Thua (đã có trên Sheet) | −1,00 |
| 253 | Góc H1 | Xỉu 4,5 góc H1 @1,83 | B | — | Thua (đã có trên Sheet) | −1,00 |
| 210 | Chấp góc FT | Espanyol +1,5 góc FT @1,78 | C | — | Thua (đã có trên Sheet) | −1,00 |
| 254 | Thẻ riêng | Tài 5,5 thẻ FT @1,96 | C | — | Thắng (đã có trên Sheet) | +0,96 |

### 05/12 • LL • 20:00 • Racing Santander – Deportivo A Coruña

H1 1–1 | FT 1–2 | Góc H1 6.0 | Góc FT 7–11 = 18 | Vàng 0–2 | Đỏ 0–0 | Quy đổi 0–2
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/match/5868157)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 255 | Chấp bàn | Racing Santander -0,25 FT @2,14 | C | — | Thua | −1,00 |
| 256 | Tài/Xỉu bàn | Tài 3,25 bàn FT @2,1 | C | — | Thua nửa | −0,50 |
| 257 | Góc FT | Tài 10,5 góc FT @1,71 | C | — | Thắng | +0,71 |
| 258 | Góc H1 | Tài 4,5 góc H1 @1,58 | C | — | Thắng | +0,58 |
| 211 | Chấp góc FT | Deportivo A Coruña 0 góc FT @2,12 | C+ | — | Thắng | +1,12 |
| 259 | Thẻ riêng | Tài 4,5 thẻ FT @1,8 | C | — | Thua | −1,00 |

### 05/12 • LL • 22:15 • Rayo Vallecano – Levante

H1 1–0 | FT 2–1 | Góc H1 5.0 | Góc FT 10–6 = 16 | Vàng 2–0 | Đỏ 0–0 | Quy đổi 2–0
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5868158)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 260 | Chấp bàn | Levante +0,75 FT @1,833 | C | — | Thua nửa | −0,50 |
| 261 | Tài/Xỉu bàn | Xỉu 2,75 bàn FT @1,952 | C | — | Thua nửa | −0,50 |
| 262 | Góc FT | Xỉu 10 góc FT @1,88 | C+ | — | Thua | −1,00 |
| 263 | Góc H1 | Xỉu 4,5 góc H1 @1,95 | C | — | Thua | −1,00 |
| 212 | Chấp góc FT | Levante +1,5 góc FT @1,96 | C+ | — | Thua | −1,00 |
| 264 | Thẻ riêng | Tài 4,5 thẻ FT @1,89 | C | — | Thua | −1,00 |

### 05/12 • PL • 19:30 • Chelsea – Liverpool

H1 1–0 | FT 3–0 | Góc H1 7.0 | Góc FT 7–3 = 10 | Vàng 4–5 | Đỏ 0–0 | Quy đổi 4–5
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/match/5795548)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 300 | Chấp bàn | Liverpool -0,5 FT @2,06 | C | — | Thua | −1,00 |
| 301 | Tài/Xỉu bàn | Xỉu 3 bàn FT @2,12 | C | — | Hoàn | +0,00 |
| 302 | Góc FT | Tài 10 góc FT @1,76 | C+ | — | Hoàn | +0,00 |
| 303 | Góc H1 | Tài 4,5 góc H1 @1,71 | C | — | Thắng | +0,71 |
| 220 | Chấp góc FT | Liverpool -0,5 góc FT @1,91 | C | — | Thua | −1,00 |
| 304 | Thẻ riêng | Tài 4,5 thẻ FT @1,72 | C | — | Thắng | +0,72 |

PL 304: Bradley Barcola nhận vàng phút 51 và vàng thứ hai phút 60. Kết quả ghi 5 vàng cho Liverpool, 0 đỏ trực tiếp. Tài 4,5 thẻ @1,72 thắng +0,72 R.

### 05/12 • PL • 22:00 • AFC Bournemouth – Hull City

H1 0–1 | FT 0–2 | Góc H1 10.0 | Góc FT 13–2 = 15 | Vàng 1–2 | Đỏ 0–0 | Quy đổi 1–2
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5795545)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 305 | Chấp bàn | Hull City +1,25 FT @2,15 | A | — | Thắng | +1,15 |
| 306 | Tài/Xỉu bàn | Xỉu 2,75 bàn FT @1,943 | C | — | Thắng | +0,94 |
| 307 | Góc FT | Xỉu 10,5 góc FT @1,82 | C | — | Thua | −1,00 |
| 308 | Góc H1 | Xỉu 4,5 góc H1 @2 | C | — | Thua | −1,00 |
| 221 | Chấp góc FT | Hull City +3,5 góc FT @1,97 | C | — | Thua | −1,00 |
| 309 | Thẻ riêng | Tài 4,5 thẻ FT @1,95 | C | — | Thua | −1,00 |

### 05/12 • PL • 22:00 • Aston Villa – Crystal Palace

H1 0–3 | FT 3–3 | Góc H1 4.0 | Góc FT 12–0 = 12 | Vàng 1–5 | Đỏ 0–0 | Quy đổi 1–5
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5795546)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 310 | Chấp bàn | Crystal Palace +1 FT @1,917 | C+ | — | Thắng | +0,92 |
| 311 | Tài/Xỉu bàn | Tài 3 bàn FT @1,909 | C | — | Thắng | +0,91 |
| 312 | Góc FT | Tài 10 góc FT @1,82 | C | — | Thắng | +0,82 |
| 313 | Góc H1 | Tài 4,5 góc H1 @1,82 | C | — | Thua | −1,00 |
| 222 | Chấp góc FT | Aston Villa -2,5 góc FT @1,87 | C | — | Thắng | +0,87 |
| 314 | Thẻ riêng | Tài 4,5 thẻ FT @1,87 | C | — | Thắng | +0,87 |

### 05/12 • PL • 22:00 • Leeds United – Ipswich Town

H1 1–0 | FT 2–1 | Góc H1 3.0 | Góc FT 3–2 = 5 | Vàng 2–3 | Đỏ 0–0 | Quy đổi 2–3
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5795550)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 315 | Chấp bàn | Ipswich Town +1,25 FT @1,901 | B | — | Thắng nửa | +0,45 |
| 316 | Tài/Xỉu bàn | Xỉu 2,75 bàn FT @1,885 | C | — | Thua nửa | −0,50 |
| 317 | Góc FT | Xỉu 9,5 góc FT @1,83 | C+ | — | Thắng | +0,83 |
| 318 | Góc H1 | Xỉu 4,5 góc H1 @1,72 | C | — | Thắng | +0,72 |
| 223 | Chấp góc FT | Ipswich Town +2,5 góc FT @1,87 | C | — | Thắng | +0,87 |
| 319 | Thẻ riêng | Tài 4 thẻ FT @1,92 | C | — | Thắng | +0,92 |

### 05/12 • PL • 22:00 • Manchester United – Coventry City

H1 3–0 | FT 3–1 | Góc H1 3 | Góc FT 4–5 = 9 | Vàng 1–2 | Đỏ 0–0 | Quy đổi 1–2
Nguồn theo chỉ tiêu chấm: FT ESPN / góc FT ESPN / góc H1 ESPN / thẻ ESPN. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5795551) · [ESPN](https://site.api.espn.com/apis/site/v2/sports/soccer/eng.1/summary?event=401879210)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 320 | Chấp bàn | Coventry City +0,75 FT @1,98 | C+ | — | Thua | −1,00 |
| 321 | Tài/Xỉu bàn | Tài 3,25 bàn FT @2,06 | C+ | — | Thắng | +1,06 |
| 322 | Góc FT | Xỉu 10 góc FT @1,87 | C+ | — | Thắng | +0,87 |
| 323 | Góc H1 | Xỉu 4,5 góc H1 @1,9 | C+ | — | Thắng | +0,90 |
| 224 | Chấp góc FT | Coventry City +3 góc FT @1,84 | C+ | — | Thắng | +0,84 |
| 324 | Thẻ riêng | Xỉu 3,5 thẻ FT @1,79 | C | — | Thắng | +0,79 |

### 06/12 • BL • 00:30 • Eintracht Frankfurt – Werder Bremen

H1 1–1 | FT 2–1 | Góc H1 7.0 | Góc FT 13–1 = 14 | Vàng 1–3 | Đỏ 0–0 | Quy đổi 1–3
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5881245)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 270 | Chấp bàn | Werder Bremen +0,5 FT @1,82 | A | Ưu tiên 1 / ★ TOP 1 khung 00:30 | Không chốt (Nam dừng lịch chốt) | — |
| 271 | Tài/Xỉu bàn | Tài 3,25 bàn FT @1,855 | C | — | Không chốt (Nam dừng lịch chốt) | — |
| 272 | Góc FT | Tài 10,5 góc FT @1,96 | C | — | Không chốt (Nam dừng lịch chốt) | — |
| 273 | Góc H1 | Xỉu 4,5 góc H1 @2,03 | C | — | Không chốt (Nam dừng lịch chốt) | — |
| 214 | Chấp góc FT | Eintracht Frankfurt -1,5 góc FT @1,96 | C | — | Không chốt (Nam dừng lịch chốt) | — |
| 274 | Thẻ riêng | Tài 3,5 thẻ FT @1,72 | C | — | Không chốt (Nam dừng lịch chốt) | — |

### 06/12 • BL • 21:30 • Schalke 04 – Borussia Dortmund

H1 0–1 | FT 0–1 | Góc H1 3.0 | Góc FT 2–4 = 6 | Vàng 3–1 | Đỏ 0–0 | Quy đổi 3–1
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5881249)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 275 | Chấp bàn | Schalke 04 +0,75 FT @2,14 | C+ | — | Thua nửa | −0,50 |
| 276 | Tài/Xỉu bàn | Xỉu 2,75 bàn FT @2,07 | A | — | Thắng | +1,07 |
| 277 | Góc FT | Tài 9,5 góc FT @1,9 | C | — | Thua | −1,00 |
| 278 | Góc H1 | Xỉu 4,5 góc H1 @1,77 | C | — | Thắng | +0,77 |
| 215 | Chấp góc FT | Schalke 04 +2 góc FT @1,75 | C | — | Hoàn | +0,00 |
| 279 | Thẻ riêng | Xỉu 4,5 thẻ FT @1,7 | C | — | Thắng | +0,70 |

### 06/12 • BL • 23:30 • Elversberg – VfB Stuttgart

H1 3–0 | FT 5–2 | Góc H1 4.0 | Góc FT 6–7 = 13 | Vàng 3–2 | Đỏ 0–0 | Quy đổi 3–2
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5881246)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 280 | Chấp bàn | Elversberg +0,5 FT @1,8 | C | — | Thắng | +0,80 |
| 281 | Tài/Xỉu bàn | Xỉu 3,5 bàn FT @1,833 | C | — | Thua | −1,00 |
| 282 | Góc FT | Tài 10,5 góc FT @1,79 | C | — | Thắng | +0,79 |
| 283 | Góc H1 | Tài 4,5 góc H1 @1,61 | C | — | Thua | −1,00 |
| 216 | Chấp góc FT | VfB Stuttgart -1 góc FT @2,03 | C | — | Hoàn | +0,00 |
| 284 | Thẻ riêng | Tài 3,5 thẻ FT @1,7 | C | — | Thắng | +0,70 |

### 06/12 • LL • 00:30 • Villarreal – Real Sociedad

H1 0–0 | FT 3–1 | Góc H1 10.0 | Góc FT 8–6 = 14 | Vàng 1–1 | Đỏ 0–0 | Quy đổi 1–1
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5868160)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 265 | Chấp bàn | Real Sociedad +0,5 FT @1,962 | C | — | Không chốt (Nam dừng lịch chốt) | — |
| 266 | Tài/Xỉu bàn | Xỉu 3,25 bàn FT @2,07 | C | — | Không chốt (Nam dừng lịch chốt) | — |
| 267 | Góc FT | Tài 11 góc FT @1,94 | C | — | Không chốt (Nam dừng lịch chốt) | — |
| 268 | Góc H1 | Tài 4,5 góc H1 @1,59 | C | — | Không chốt (Nam dừng lịch chốt) | — |
| 213 | Chấp góc FT | Real Sociedad +1,5 góc FT @1,8 | C+ | — | Không chốt (Nam dừng lịch chốt) | — |
| 269 | Thẻ riêng | Tài 4,5 thẻ FT @1,96 | C | — | Không chốt (Nam dừng lịch chốt) | — |

### 06/12 • LL • 03:00 • Barcelona – Celta Vigo

H1 1–0 | FT 4–1 | Góc H1 3.0 | Góc FT 2–3 = 5 | Vàng 1–5 | Đỏ 0–0 | Quy đổi 1–5
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5868154)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 270 | Chấp bàn | Celta Vigo +2,25 FT @1,909 | C+ | — | Không chốt (Nam dừng lịch chốt) | — |
| 271 | Tài/Xỉu bàn | Xỉu 3,75 bàn FT @2 | A | Ưu tiên 1 / ★ TOP 1 khung 03:00 | Không chốt (Nam dừng lịch chốt) | — |
| 272 | Góc FT | Xỉu 10 góc FT @1,77 | C | — | Không chốt (Nam dừng lịch chốt) | — |
| 273 | Góc H1 | Xỉu 4,5 góc H1 @1,88 | C+ | — | Không chốt (Nam dừng lịch chốt) | — |
| 214 | Chấp góc FT | Celta Vigo +5,5 góc FT @1,8 | C+ | — | Không chốt (Nam dừng lịch chốt) | — |
| 274 | Thẻ riêng | Tài 3,5 thẻ FT @2,1 | C | — | Không chốt (Nam dừng lịch chốt) | — |

### 06/12 • LL • 20:00 • Osasuna – Elche

H1 1–0 | FT 2–0 | Góc H1 4.0 | Góc FT 1–11 = 12 | Vàng 1–1 | Đỏ 0–0 | Quy đổi 1–1
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5868156)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 275 | Chấp bàn | Elche +0,5 FT @2,09 | C+ | — | Thua | −1,00 |
| 276 | Tài/Xỉu bàn | Xỉu 2,5 bàn FT @1,826 | C | — | Thắng | +0,83 |
| 277 | Góc FT | Xỉu 8,5 góc FT @2 | C+ | — | Thua | −1,00 |
| 278 | Góc H1 | Xỉu 4,5 góc H1 @1,66 | C | — | Thắng | +0,66 |
| 215 | Chấp góc FT | Elche +1,5 góc FT @1,727 | C | — | Thắng | +0,73 |
| 279 | Thẻ riêng | — | C | — | Không có giá | — |

### 06/12 • LL • 22:15 • Athletic Club – Real Madrid

H1 0–0 | FT 1–1 | Góc H1 3.0 | Góc FT 8–4 = 12 | Vàng 6–3 | Đỏ 0–1 | Quy đổi 6–5
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5868152)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 280 | Chấp bàn | Athletic Club +1 FT @1,99 | B | — | Thắng | +0,99 |
| 281 | Tài/Xỉu bàn | Xỉu 3,25 bàn FT @1,87 | C | — | Thắng | +0,87 |
| 282 | Góc FT | Xỉu 9,5 góc FT @1,92 | C | — | Thua | −1,00 |
| 283 | Góc H1 | Xỉu 4,5 góc H1 @1,92 | C | — | Thắng | +0,92 |
| 216 | Chấp góc FT | Real Madrid -1 góc FT @1,92 | C+ | — | Thua | −1,00 |
| 284 | Thẻ riêng | — | C | — | Không có giá | — |

### 06/12 • PL • 00:30 • Nottingham Forest – Brighton & Hove Albion

H1 0–0 | FT 0–0 | Góc H1 3.0 | Góc FT 5–4 = 9 | Vàng 1–2 | Đỏ 0–0 | Quy đổi 1–2
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5795553)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 325 | Chấp bàn | Brighton & Hove Albion -0,25 FT @2,11 | C+ | — | Không chốt (Nam dừng lịch chốt) | — |
| 326 | Tài/Xỉu bàn | Xỉu 2,5 bàn FT @1,962 | C | — | Không chốt (Nam dừng lịch chốt) | — |
| 327 | Góc FT | Xỉu 9,5 góc FT @1,91 | C | — | Không chốt (Nam dừng lịch chốt) | — |
| 328 | Góc H1 | Xỉu 4,5 góc H1 @1,78 | C | — | Không chốt (Nam dừng lịch chốt) | — |
| 225 | Chấp góc FT | Nottingham Forest 0 góc FT @2,05 | C | — | Không chốt (Nam dừng lịch chốt) | — |
| 329 | Thẻ riêng | Xỉu 4,5 thẻ FT @1,77 | C+ | — | Không chốt (Nam dừng lịch chốt) | — |

### 06/12 • PL • 03:00 • Brentford – Manchester City

H1 0–1 | FT 1–1 | Góc H1 7.0 | Góc FT 7–4 = 11 | Vàng 1–1 | Đỏ 0–0 | Quy đổi 1–1
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5795547)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 330 | Chấp bàn | Brentford +0,5 FT @1,826 | C | — | Không chốt (Nam dừng lịch chốt) | — |
| 331 | Tài/Xỉu bàn | Tài 3 bàn FT @1,87 | C | — | Không chốt (Nam dừng lịch chốt) | — |
| 332 | Góc FT | Xỉu 10 góc FT @1,82 | C | — | Không chốt (Nam dừng lịch chốt) | — |
| 333 | Góc H1 | Xỉu 4,5 góc H1 @1,84 | C | — | Không chốt (Nam dừng lịch chốt) | — |
| 226 | Chấp góc FT | Brentford +2 góc FT @1,74 | C | — | Không chốt (Nam dừng lịch chốt) | — |
| 334 | Thẻ riêng | Tài 3,5 thẻ FT @1,63 | C | — | Không chốt (Nam dừng lịch chốt) | — |

### 06/12 • PL • 21:00 • Everton – Fulham

H1 1–1 | FT 2–2 | Góc H1 7.0 | Góc FT 11–5 = 16 | Vàng 1–2 | Đỏ 0–0 | Quy đổi 1–2
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/match/5795549)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 335 | Chấp bàn | Fulham +0,25 FT @1,962 | C | — | Thắng nửa | +0,48 |
| 336 | Tài/Xỉu bàn | Xỉu 2,5 bàn FT @1,813 | C+ | — | Thua | −1,00 |
| 337 | Góc FT | Tài 9,5 góc FT @1,73 | C | — | Thắng | +0,73 |
| 338 | Góc H1 | Tài 4,5 góc H1 @1,9 | C | — | Thắng | +0,90 |
| 227 | Chấp góc FT | Fulham 0 góc FT @2,07 | C | — | Thua | −1,00 |
| 339 | Thẻ riêng | Tài 3,5 thẻ FT @1,9 | C | — | Thua | −1,00 |

### 06/12 • PL • 21:00 • Newcastle United – Sunderland

H1 0–1 | FT 0–1 | Góc H1 7.0 | Góc FT 16–0 = 16 | Vàng 3–3 | Đỏ 0–0 | Quy đổi 3–3
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/match/5795552)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 340 | Chấp bàn | Sunderland +0,75 FT @1,909 | C+ | — | Thắng | +0,91 |
| 341 | Tài/Xỉu bàn | Xỉu 2,25 bàn FT @2,07 | C | — | Thắng | +1,07 |
| 342 | Góc FT | Xỉu 9,5 góc FT @1,9 | C+ | — | Thua | −1,00 |
| 343 | Góc H1 | Xỉu 4,5 góc H1 @1,81 | C+ | — | Thua | −1,00 |
| 228 | Chấp góc FT | Sunderland +1,5 góc FT @1,81 | C | — | Thua | −1,00 |
| 344 | Thẻ riêng | Xỉu 5,5 thẻ FT @1,72 | C | — | Thua | −1,00 |

### 06/12 • PL • 23:30 • Tottenham Hotspur – Arsenal

H1 1–0 | FT 1–1 | Góc H1 3.0 | Góc FT 3–3 = 6 | Vàng 2–1 | Đỏ 0–0 | Quy đổi 2–1
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai / thẻ FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5795554)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 345 | Chấp bàn | Tottenham Hotspur +0,5 FT @1,99 | B | — | Thắng | +0,99 |
| 346 | Tài/Xỉu bàn | Xỉu 2,5 bàn FT @1,98 | B | — | Thắng | +0,98 |
| 347 | Góc FT | Tài 10 góc FT @1,85 | C | — | Thua | −1,00 |
| 348 | Góc H1 | Xỉu 4,5 góc H1 @1,9 | C | — | Thắng | +0,90 |
| 229 | Chấp góc FT | Tottenham Hotspur 0 góc FT @2 | C | — | Hoàn | +0,00 |
| 349 | Thẻ riêng | Xỉu 4,5 thẻ FT @2 | C | — | Thắng | +1,00 |

### 06/12 • J1 • 12:00 • Sanfrecce Hiroshima – Vissel Kobe

H1 0–0 | FT 0–1 | Góc H1 4.0 | Góc FT 14–1 = 15 | Vàng 3–2 | Đỏ 1–0 | Quy đổi 5–2
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5803691)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 230 | Chấp bàn | Vissel Kobe +0,5 FT @1,935 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 231 | Tài/Xỉu bàn | Tài 3 bàn FT @2,03 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 232 | Góc FT | Xỉu 9,5 góc FT @1,88 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 233 | Góc H1 | Xỉu 4,5 góc H1 @1,85 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 234 | Chấp góc FT | Sanfrecce Hiroshima -1,5 góc FT @1,78 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |

### 06/12 • J1 • 13:00 • Gamba Osaka – Yokohama F. Marinos

H1 0–0 | FT 0–0 | Góc H1 5.0 | Góc FT 5–6 = 11 | Vàng 0–5 | Đỏ 0–0 | Quy đổi 0–5
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5803688)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 235 | Chấp bàn | Yokohama F. Marinos +0,25 FT @1,862 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 236 | Tài/Xỉu bàn | Xỉu 2,75 bàn FT @2,02 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 237 | Góc FT | Xỉu 9,5 góc FT @1,84 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 238 | Góc H1 | Tài 4,5 góc H1 @1,88 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 239 | Chấp góc FT | Gamba Osaka -1 góc FT @1,93 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |

### 06/12 • J1 • 14:00 • Kashiwa Reysol – Avispa Fukuoka

H1 1–0 | FT 1–0 | Góc H1 4.0 | Góc FT 5–3 = 8 | Vàng 0–2 | Đỏ 0–0 | Quy đổi 0–2
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5803689)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 245 | Chấp bàn | Kashiwa Reysol -1 FT @1,893 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 246 | Tài/Xỉu bàn | Tài 2,5 bàn FT @1,926 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 247 | Góc FT | Xỉu 9,5 góc FT @1,74 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 248 | Góc H1 | Xỉu 4,5 góc H1 @1,76 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 249 | Chấp góc FT | Avispa Fukuoka +2,5 góc FT @1,83 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |

### 06/12 • J1 • 14:00 • Machida Zelvia – Fagiano Okayama

H1 0–0 | FT 1–1 | Góc H1 3.0 | Góc FT 8–4 = 12 | Vàng 1–1 | Đỏ 0–0 | Quy đổi 1–1
Nguồn theo chỉ tiêu chấm: FT FotMob trang công khai / góc FT FotMob trang công khai / góc H1 FotMob trang công khai. [FotMob](https://www.fotmob.com/api/data/matchDetails?matchId=5803690)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả | R |
| --- | --- | --- | --- | --- | --- | --- |
| 240 | Chấp bàn | Machida Zelvia -0,5 FT @1,885 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 241 | Tài/Xỉu bàn | Xỉu 2,5 bàn FT @1,847 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 242 | Góc FT | Tài 9,5 góc FT @2 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 243 | Góc H1 | Tài 4,5 góc H1 @1,98 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 244 | Chấp góc FT | Fagiano Okayama +1,5 góc FT @1,83 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |

### 05/12 • J1 • JEF United Ichihara-Chiba (Nhà) – Kashima Antlers (Khách)

H1 1–1 | FT 3–2 | Góc H1 3.0 | Góc FT 4–4 = 8 | Vàng 1–2 | Đỏ 0–0 | Quy đổi 1–2 · [FotMob](https://www.fotmob.com/match/5803687)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả trên Sheet | R |
| --- | --- | --- | --- | --- | --- | --- |
| 205 | Chấp bàn FT | JEF United Ichihara-Chiba +0,5 FT @2,02 | C | — | Thắng | +1,02 |
| 206 | Tài/Xỉu bàn FT | Xỉu 2,5 bàn FT @1,98 | C | — | Thua | −1,00 |
| 207 | Góc FT | Tài 8,5 góc FT @1,67 | C | — | Thua | −1,00 |
| 208 | Góc H1 | Tài 4,5 góc H1 @2,03 | C | — | Thua | −1,00 |
| 209 | Chấp góc FT | Kashima Antlers -1,5 góc FT @1,8 | C | — | Thua | −1,00 |

### 05/12 • J1 • Tokyo Verdy 1969 (Nhà) – Kyoto Sanga (Khách)

H1 0–0 | FT 1–0 | Góc H1 2.0 | Góc FT 5–4 = 9 | Vàng 1–4 | Đỏ 0–0 | Quy đổi 1–4 · [FotMob](https://www.fotmob.com/match/5803693)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả trên Sheet | R |
| --- | --- | --- | --- | --- | --- | --- |
| 210 | Chấp bàn FT | Kyoto Sanga -0,25 FT @2,04 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 211 | Tài/Xỉu bàn FT | Tài 2,25 bàn FT @2,02 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 212 | Góc FT | Xỉu 9,5 góc FT @1,85 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 213 | Góc H1 | Xỉu 4,5 góc H1 @1,83 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 214 | Chấp góc FT | Kyoto Sanga 0 góc FT @1,94 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |

### 05/12 • J1 • Urawa Red Diamonds (Nhà) – Nagoya Grampus (Khách)

H1 0–0 | FT 0–0 | Góc H1 8.0 | Góc FT 10–4 = 14 | Vàng 1–1 | Đỏ 0–0 | Quy đổi 1–1 · [FotMob](https://www.fotmob.com/match/5803692)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả trên Sheet | R |
| --- | --- | --- | --- | --- | --- | --- |
| 215 | Chấp bàn FT | Nagoya Grampus +0,25 FT @1,847 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 216 | Tài/Xỉu bàn FT | Xỉu 2,75 bàn FT @2,01 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 217 | Góc FT | Tài 9,5 góc FT @1,94 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 218 | Góc H1 | Xỉu 4,5 góc H1 @1,78 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 219 | Chấp góc FT | Nagoya Grampus +1,5 góc FT @1,8 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |

### 05/12 • J1 • V-Varen Nagasaki (Nhà) – Shimizu S-Pulse (Khách)

H1 0–0 | FT 2–2 | Góc H1 9.0 | Góc FT 8–6 = 14 | Vàng 1–0 | Đỏ 0–0 | Quy đổi 1–0 · [FotMob](https://www.fotmob.com/match/5803694)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả trên Sheet | R |
| --- | --- | --- | --- | --- | --- | --- |
| 220 | Chấp bàn FT | V-Varen Nagasaki 0 FT @2,12 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 221 | Tài/Xỉu bàn FT | Tài 2,25 bàn FT @1,943 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 222 | Góc FT | Tài 9,5 góc FT @1,9 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 223 | Góc H1 | Tài 4,5 góc H1 @1,9 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 224 | Chấp góc FT | V-Varen Nagasaki 0 góc FT @1,9 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |

### 05/12 • J1 • Cerezo Osaka (Nhà) – Mito Hollyhock (Khách)

H1 0–0 | FT 1–1 | Góc H1 1.0 | Góc FT 5–3 = 8 | Vàng 2–2 | Đỏ 0–0 | Quy đổi 2–2 · [FotMob](https://www.fotmob.com/match/5803686)

| Dòng | Thị trường | Cửa @giá | Tier | Ưu tiên/TOP | Kết quả trên Sheet | R |
| --- | --- | --- | --- | --- | --- | --- |
| 225 | Chấp bàn FT | Mito Hollyhock +0,5 FT @2 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 226 | Tài/Xỉu bàn FT | Xỉu 2,75 bàn FT @1,877 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 227 | Góc FT | Xỉu 8,5 góc FT @2,06 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 228 | Góc H1 | Xỉu 4,5 góc H1 @1,69 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |
| 229 | Chấp góc FT | Mito Hollyhock +1,5 góc FT @1,8 | C | — | Không chốt (Nam dừng lịch chốt J1) | — |

## Vé thật dòng 40–45

| Dòng | Cửa vé | Giá | Kết quả | Lãi/lỗ ròng | Kế hoạch |
| --- | --- | --- | --- | --- | --- |
| 40 | Liverpool −0,5 góc FT | 1,87 | Thua | −170.000 đ | Kế hoạch J/K/L |
| 41 | Hull City +1,5 FT + Tài 2,5 FT (Union Berlin – Hamburger SV) | 3,481 | Thắng | +446.580 đ | Hai chân đều thắng; J/K/L đang chờ |
| 42 | Elche +0,5 FT | 2,08 | Thua | −150.000 đ | Kế hoạch J/K/L |
| 43 | Xỉu 3 bàn FT | 1,81 | Thắng | +147.420 đ | Kế hoạch J/K/L |
| 44 | Manchester United Tài 1,5 góc H1 | 2,53 | Thắng | +229.500 đ | Kế hoạch J/K/L |
| 45 | Schalke 04 Tài 2,5 thẻ FT | 2,00 | Thắng | +150.000 đ | Kế hoạch J/K/L |

Vé 41: Hull thắng Bournemouth 2–0; Union Berlin–Hamburger SV kết thúc 1–2. Hai chân thắng đủ, vé @3,481 vốn 180.000 đ, lãi +446.580 đ. Năm vé có kế hoạch J/K/L lãi +206.920 đ. Cả sáu vé đã đối chiếu lãi +653.500 đ. [Đầu vào hai chân](ve_41_xien.json) · [Nguồn vé](nguon_ve.json)

Trình sinh vé dừng riêng dòng 41 với lỗi nguyên văn:

> ValueError: Cửa vé chưa hỗ trợ: 'Hull City +1,5 FT + Tài 2,5 FT (Union Berlin – Hamburger SV)' (dòng 41)

## Kèo chờ và bài học

Tuần còn 0 dòng có giá chờ kết quả sau mô phỏng. Có 70 dòng dừng chốt trong bản tuần, gồm 20 dòng J1 ngày 05/12 đã có BA. Một dòng PL 03/12 và hai dòng LL 06/12 thiếu giá.
Nhóm C+ ngày 06/12 có 8 kèo, −5,59 R, z −2,27; hai kèo Xỉu góc cùng trận Newcastle–Sunderland góp −2,00 R. Tier B cùng ngày 3/3 thắng, +2,96 R, z +1,57; mẫu nhỏ và ba kèo thuộc hai trận. [Đề xuất bài học](de_xuat_bai_hoc_05-06-12.md)

RR tuần chung −0,09 R / 180 kèo, ROI −0,05%, **CHỜ DUYỆT**. Thẻ riêng −0,44 R / 31 kèo. Chấp góc −3,66 R / 36 kèo.

## Git status cuối lượt

```text
 M football/results/a1_meta.json
?? football/results/engine_05-12-cham-luot2.json
?? football/results/engine_05-12-luot4.json
?? football/results/engine_06-12-cham-luot2.json
?? football/results/engine_06-12-j1-luot4.json
?? football/results/ho_so/2026-12-05/BL/6713f8cafc5a-20261211T004241Z-8bb80b0b5793/
?? football/results/ho_so/2026-12-05/BL/6713f8cafc5a-20261211T005144Z-abf18f028bac/
?? football/results/ho_so/2026-12-05/LL/6713f8cafc5a-20261211T004241Z-8bb80b0b5793/
?? football/results/ho_so/2026-12-05/LL/6713f8cafc5a-20261211T005144Z-abf18f028bac/
?? football/results/ho_so/2026-12-05/PL/6713f8cafc5a-20261211T004241Z-8bb80b0b5793/
?? football/results/ho_so/2026-12-05/PL/6713f8cafc5a-20261211T005144Z-abf18f028bac/
?? football/results/ho_so/2026-12-06/BL/6713f8cafc5a-20261211T003928Z-511a0422bf70/
?? football/results/ho_so/2026-12-06/J1/6713f8cafc5a-20261211T003928Z-9a630d8a4cb9/
?? football/results/ho_so/2026-12-06/LL/6713f8cafc5a-20261211T003928Z-511a0422bf70/
?? football/results/ho_so/2026-12-06/PL/6713f8cafc5a-20261211T003928Z-511a0422bf70/
?? football/results/ke_hoach_ghi_ket_qua_05-12-luot4.json
?? football/results/ke_hoach_ghi_ket_qua_06-12-j1-luot4.json
?? football/results/ke_hoach_ghi_ket_qua_06-12.json
?? football/results/ket_qua_05-12-luot4.json
?? football/results/ket_qua_06-12-j1-luot4.json
?? football/results/ket_qua_06-12.json
?? football/results/sheet_engine_05-12-cham-luot2.json
?? football/results/sheet_engine_05-12-luot4.json
?? football/results/sheet_engine_06-12-cham-luot2.json
?? football/results/sheet_engine_06-12-j1-luot4.json
```
