# Ngoại hạng Anh · Phân tích lại trước trận 30–31/12/2026

**Không kèo nào đổi cửa, mốc, giá hai cửa, EV, tier, R hay Ưu tiên.** Cả hai lượt có 1 A, 0 B, 2 C+ và 30 C. Kèo chính duy nhất vẫn là **Hull City +0,5 FT @2,03 · EV +12,02% · A · 1,8R · Ưu tiên 1**.

Đã đọc toàn văn A1, `a1_sync.py` đồng bộ **643d1567c1c1**. Codex dùng GPT-6, chưa xác minh được mã biến thể. Không chạy lại ca kiểm. Chỉ lập kế hoạch trên bản đọc cục bộ, không ghi Google Sheet.

| Ngày VN | Cổng | Kèo | Ô kế hoạch | Dòng kèo PL | Phong độ | Trọng tài |
|---|---|---:|---:|---|---|---|
| 30/12 | ĐẠT · 0 lỗi | 11 | 1.063 | 410, 755–764 | 4184–4215 | 3240 |
| 31/12 | ĐẠT · 0 lỗi | 22 | 2.126 | 414, 795–804 và 416, 815–824 | 4312–4343 và 4376–4407 | 3244, 3246 |

Đã đối chiếu ngày và cặp đội của cả **3.189 ô**. Chỉ có ba trận được giao, không có ghi chú mới hay ô ngoài phạm vi. `kiem_lech_tt.py` báo **ĐÚNG** cho 10 kèo đủ giá mỗi ngày. Sáu hồ sơ ngày giữ nguyên SHA-256.

Hai gói `PL_truoc_0730.json` ghi đủ bốn án treo giò. XI dự kiến FotMob vẫn có cả bốn người, nhưng máy đã loại họ khỏi XI mô phỏng. Các thay đổi về lực lượng không làm mục 27 hạ tier. Giá chấp và tổng bàn FT có thêm lần đối chiếu, không đi ngược cửa chọn.

**Cách đọc** · So `engine_30-12.json` và `engine_31-12.json` với bản cùng ngày có đuôi `-treo-gio`. Mỗi cột ghi cửa và mốc @giá · EV · tier · R đề xuất. 13 dòng thiếu giá ở cả hai lượt được bỏ theo mục 40(c), không tính RR. Dấu — là thiếu giá và EV. Mốc ghi “tham chiếu” chỉ dùng cho mô hình. BTTS Có tương ứng mốc nội bộ 0,5.

**Theo dõi ĐANG THỬ** · ĐIỂM ĐỘI HÌNH bên dưới là điểm mô phỏng trên 100, không dùng để xếp tier. Cả hai lượt đều không có CỜ ODDS LẠ hay Shadow. CỜ ĂN MAY chỉ xuất hiện ở Hull City +0,5 và giữ nguyên.

## Hull City – Leeds United · 02:30 ngày 30/12

**Ưu tiên 1** giữ Hull City +0,5 FT. Không có Ưu tiên 2. **ĐIỂM ĐỘI HÌNH** Hull 95,6 → 90,2, Leeds 98,4 → 98,4. Brooke Norton-Cuffy và Lucas Gourna-Douath treo giò. Nobel Mendy nghi ngờ, máy tính nửa mức trừ và vẫn xếp anh trong XI mô phỏng. Chỉ số công của Hull giảm 1,14 → 1,12, thủ giữ 0,91. Mục 27 trung tính, hai nguồn XI còn lệch.

> CỜ ĂN MAY (ĐANG THỬ, không đổi tier) PL755 02:30 Hull City (Nhà) – Leeds United (Khách) Hull City +0,5 • tier A: đội được chọn +1,2 bàn/trận so với mức sút trúng đích, đối thủ +0,5, lệch +0,7

| Dòng · thị trường | Lượt trước | → Lượt này |
|---|---|---|
| 755 · Chấp bàn FT | Hull City +0,5 FT @2,03 · +12,02% · A · 1,8R | Hull City +0,5 FT @2,03 · +12,02% · A · 1,8R |
| 756 · Tổng bàn FT | Xỉu 2,25 bàn FT @2 · -5,64% · C · 0R | Xỉu 2,25 bàn FT @2 · -5,64% · C · 0R |
| 757 · Góc FT | Tài 9,5 góc FT @1,82 · -3,15% · C · 0R | Tài 9,5 góc FT @1,82 · -3,15% · C · 0R |
| 758 · Góc H1 | Tài 4,5 góc H1 @1,935 · -4,19% · C · 0R | Tài 4,5 góc H1 @1,935 · -4,19% · C · 0R |
| 759 · Thẻ FT | Tài 3,5 (tham chiếu) · — · C · 0R | Tài 3,5 (tham chiếu) · — · C · 0R |
| 410 · Chấp góc FT | Hull City +1 góc FT @1,99 · +3,36% · C · 0R | Hull City +1 góc FT @1,99 · +3,36% · C · 0R |
| 760 · BTTS FT | BTTS Có @1,952 · -2,75% · C · 0R | BTTS Có @1,952 · -2,75% · C · 0R |
| 761 · Góc nhà FT | Xỉu 4,5 góc Hull City @1,637 · -6,12% · C · 0R | Xỉu 4,5 góc Hull City @1,637 · -6,12% · C · 0R |
| 762 · Góc khách FT | Xỉu 5,5 góc Leeds United @1,8 · +3,17% · C · 0,1R | Xỉu 5,5 góc Leeds United @1,8 · +3,17% · C · 0,1R |
| 763 · Chấp bàn H1 | Hull City +0,25 H1 @1,787 · -0,77% · C · 0R | Hull City +0,25 H1 @1,787 · -0,77% · C · 0R |
| 764 · Tổng bàn H1 | Tài 1 bàn H1 @2,02 · -4,12% · C · 0R | Tài 1 bàn H1 @2,02 · -4,12% · C · 0R |

## Crystal Palace – AFC Bournemouth · 02:30 ngày 31/12

**Không có Ưu tiên** ở cả hai lượt. **ĐIỂM ĐỘI HÌNH** Palace 94,4 → 95,3 khi Jørgen Strand Larsen từ vắng chuyển sang nghi ngờ. Bournemouth 100 → 95 vì Adrien Truffert treo giò. Máy đã đối chiếu được XI Bournemouth, khớp 9/11. Mục 27 chuyển từ thiếu dữ liệu sang trung tính ở các kèo có giá. Cả năm kèo này đều có EV dưới 2%.

| Dòng · thị trường | Lượt trước | → Lượt này |
|---|---|---|
| 795 · Chấp bàn FT | AFC Bournemouth -0,5 FT @1,943 · -2,80% · C · 0R | AFC Bournemouth -0,5 FT @1,943 · -2,80% · C · 0R |
| 796 · Tổng bàn FT | Tài 2,75 bàn FT @1,82 · +0,31% · C · 0R | Tài 2,75 bàn FT @1,82 · +0,31% · C · 0R |
| 797 · Góc FT | Xỉu 10,5 (tham chiếu) · — · C · 0R | Xỉu 10,5 (tham chiếu) · — · C · 0R |
| 798 · Góc H1 | Tài 3,5 (tham chiếu) · — · C · 0R | Tài 3,5 (tham chiếu) · — · C · 0R |
| 799 · Thẻ FT | Xỉu 4,5 (tham chiếu) · — · C · 0R | Xỉu 4,5 (tham chiếu) · — · C · 0R |
| 414 · Chấp góc FT | Crystal Palace +3 (tham chiếu) · — · C · 0R | Crystal Palace +3 (tham chiếu) · — · C · 0R |
| 800 · BTTS FT | BTTS Có @1,581 · -0,93% · C · 0R | BTTS Có @1,581 · -0,93% · C · 0R |
| 801 · Góc nhà FT | Xỉu 3,5 (tham chiếu) · — · C · 0R | Xỉu 3,5 (tham chiếu) · — · C · 0R |
| 802 · Góc khách FT | Xỉu 6,5 (tham chiếu) · — · C · 0R | Xỉu 6,5 (tham chiếu) · — · C · 0R |
| 803 · Chấp bàn H1 | AFC Bournemouth -0,25 H1 @2,01 · -3,47% · C · 0R | AFC Bournemouth -0,25 H1 @2,01 · -3,47% · C · 0R |
| 804 · Tổng bàn H1 | Tài 1,25 bàn H1 @2,03 · -3,10% · C · 0R | Tài 1,25 bàn H1 @2,03 · -3,10% · C · 0R |

## Manchester United – Sunderland · 02:30 ngày 31/12

**Không có Ưu tiên** ở cả hai lượt. **ĐIỂM ĐỘI HÌNH** Manchester United 94,1 → 94,1, Sunderland 97,3 → 94,1. Nilson Angulo treo giò. Chỉ số công Sunderland giảm 1,12 → 0,94, mục 27 vẫn trung tính và hai nguồn XI lệch. Cả hai lượt, Sunderland +1 FT bị giới hạn C+ vì lệch thị trường 11,0 điểm % (mục 8). Sunderland +0,5 H1 cũng dừng ở C+ vì EV 7,60% dưới ngưỡng 8% (mục 41).

| Dòng · thị trường | Lượt trước | → Lượt này |
|---|---|---|
| 815 · Chấp bàn FT | Sunderland +1 FT @1,847 · +16,57% · C+ · 0,8R | Sunderland +1 FT @1,847 · +16,57% · C+ · 0,8R |
| 816 · Tổng bàn FT | Tài 2,75 bàn FT @1,833 · -1,40% · C · 0R | Tài 2,75 bàn FT @1,833 · -1,40% · C · 0R |
| 817 · Góc FT | Xỉu 9,5 (tham chiếu) · — · C · 0R | Xỉu 9,5 (tham chiếu) · — · C · 0R |
| 818 · Góc H1 | Tài 3,5 (tham chiếu) · — · C · 0R | Tài 3,5 (tham chiếu) · — · C · 0R |
| 819 · Thẻ FT | Xỉu 5,5 (tham chiếu) · — · C · 0R | Xỉu 5,5 (tham chiếu) · — · C · 0R |
| 416 · Chấp góc FT | Sunderland +2,5 (tham chiếu) · — · C · 0R | Sunderland +2,5 (tham chiếu) · — · C · 0R |
| 820 · BTTS FT | BTTS Có @1,714 · +4,48% · C · 0,2R | BTTS Có @1,714 · +4,48% · C · 0,2R |
| 821 · Góc nhà FT | Xỉu 5,5 (tham chiếu) · — · C · 0R | Xỉu 5,5 (tham chiếu) · — · C · 0R |
| 822 · Góc khách FT | Xỉu 3,5 (tham chiếu) · — · C · 0R | Xỉu 3,5 (tham chiếu) · — · C · 0R |
| 823 · Chấp bàn H1 | Sunderland +0,5 H1 @1,758 · +7,60% · C+ · 0,8R | Sunderland +0,5 H1 @1,758 · +7,60% · C+ · 0,8R |
| 824 · Tổng bàn H1 | Tài 1,25 bàn H1 @2,05 · +2,36% · C · 0,1R | Tài 1,25 bàn H1 @2,05 · +2,36% · C · 0,1R |

## Lưu ý đối chiếu

- C39.2 có 14 cảnh báo trên 15 kèo mở rộng. BTTS Có Hull – Leeds ở BetVictor 1,80 lệch Pinnacle 1,952. Chín kèo thiếu giá web đối chiếu, bốn kèo góc đội ngày 31/12 thiếu giá cả hai nguồn.
- Theo mục 33(d), giữ số bộ máy. Trận Palace – Bournemouth ngày 31/12/2022 có 4 góc H1 trong máy, Anti thiếu số. Trận Sunderland làm khách Everton ngày 26/12/2026 có xG ghi/lọt 1,04/1,41 trong máy, Anti ghi 1,00/1,56.
