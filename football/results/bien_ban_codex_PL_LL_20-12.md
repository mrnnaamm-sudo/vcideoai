# PL và LL · Phân tích trước trận 20/12/2026 · Giờ Việt Nam

**Cổng ĐẠT · 0 lỗi · 9 trận · 54 kèo · 8.667 ô** (PL 4.815, LL 3.852). Đã kiểm lại sau khi đổi tên kế hoạch. 5 A, 3 B, 8 C+, 38 C. Có giá 52/54.

Codex chạy bộ máy, cấu hình phiên `gpt-6.3-astra` (high). Đã đọc toàn văn `rules/quy_chuan.md`, SHA-256 **8ba8712b2c39**. Đồng bộ với bộ máy và metadata 6 tab, 286/286 ca kiểm đạt. Chỉ mô phỏng trên `doc_lai.json` và `so_do.json` đã cấp. Không đọc lại hoặc ghi Google Sheet. Hai hồ sơ gộp giữ nguyên 18 dòng BL.

## Kèo chính A/B và TOP theo khung giờ

| Giờ | TOP 1 | TOP 2 |
|---|---|---|
| 00:30 | Liverpool – Tottenham · Xỉu 3,25 bàn FT @1,885 · A · EV +12,0% | — |
| 03:00 | — | — |
| 20:00 | Rayo – Málaga · Málaga +1 FT @1,909 · A · EV +12,5% | — |
| 21:00 | Brighton – Ipswich · Ipswich Town +1,5 FT @1,99 · A · EV +12,1% | Sunderland – Palace · Tài 2,5 bàn FT @2,05 · A · EV +10,8% |
| 22:15 | Celta – Atlético · Xỉu 4 góc H1 @1,87 · B · EV +7,6% | — |
| 23:30 | Arsenal – Man Utd · Manchester United +1,5 FT @1,877 · A · EV +11,2% | Arsenal – Man Utd · Xỉu 4,5 góc H1 @1,962 · B · EV +7,0% |

**Ưu tiên ngoài TOP** · 21:00 Forest – Everton, Everton +1,5 góc FT @1,87 · B · EV +8,6%. Osasuna – Villarreal và Barcelona – Real Sociedad không có A/B.

**Shadow theo dõi (ĐANG THỬ, mục 36)** · 21:00 Brighton – Ipswich, Xỉu 4,5 góc H1 @1,926 · EV +11,6%. B → C do lệch thị trường 9,2 điểm % và Brighton có thể dồn ép tạo góc (57% bóng, Ipswich cho đối thủ chạm bóng trong vòng cấm 28 lần/trận). Chỉ theo dõi, không có R.

**Chờ giá thẻ FT** · 20:00 Rayo – Málaga và 22:15 Celta – Atlético. Pinnacle chưa mở, Anti chưa có giá hai cửa cùng nhà cái. Xỉu 4,5 chỉ là mốc tham chiếu của mô hình cho XS và H2H. Cả hai giữ C, không tính EV.

## Cách đọc và đối chiếu

- Giá Pinnacle từ gói Anti trước trận đạt C33, ngày 19/12. PL chụp **16:27:49** (`PL_truoc_1627.json`, thu 16:29:49), LL **16:27:51** (`LL_truoc_1627.json`, thu 16:29:51). Khớp 52/52 giá đã chọn. Chưa đủ cặp giá để kiểm biến động và đối chứng mục 16(c1)(d).
- XS là xác suất mô hình. EV dùng xác suất ước tính của máy. HV là hòa vốn, đpt là điểm phần trăm. RR phân tích theo mục 17 dùng A 1,5R, B 1R, C+ 0,5R, C 0,25R cho thống kê. C không vào. Thẻ tính riêng. Chưa áp chốt T−20 hay R gợi ý.
- Phong độ FotMob đủ 15 trận/đội. Khớp 270/270 dòng về trận, sân, tỷ số H1/FT, tổng góc H1, góc FT, xG, sút và sút trúng. Có 68 dòng lệch vàng/đỏ, trong đó 49 dòng lệch cả tổng thẻ. Máy chuẩn hóa sự kiện theo mục 12. Số thẻ đối chiếu dưới đây theo chiều Anti → máy, tính cả hai đội trong từng trận mẫu.
- Trọng tài dùng mẫu 12 tháng. 7 hồ sơ khớp, Celta – Atlético cùng chưa công bố, Rayo – Málaga lệch. XI dự kiến từ FotMob, lực lượng theo hồ sơ máy và Anti. Chưa có XI chính thức.
- H2H mục 31 chỉ tham khảo. Đối chiếu 61 trận trong 5 năm sau giới hạn 10 trận/cặp, khớp tỷ số H1/FT. Cột H2H ghi số đạt tương đương trên mẫu **toàn bộ · cùng sân**, theo cửa và mốc của dòng. Dấu — là thiếu dữ liệu hoặc không có trận hợp lệ.

## 00:30 · PL · Liverpool – Tottenham Hotspur

**Ưu tiên 1 · Xỉu 3,25 bàn FT @1,885 · A · EV +12,0%**

Pinnacle qua Anti · 19/12 lúc 16:27:49 giờ VN cho các dòng có giá.

| Thị trường | Cửa và mốc | Giá | XS | EV | Tier | Lý do | H2H |
|---|---|---:|---:|---:|:---:|---|---|
| Chấp bàn FT | Tottenham Hotspur +0,5 FT | 1,98 | 53,7% | +3,5% | C | Mẫu co 53,1% chưa hơn HV 50,5% đủ 3 đpt | 3/10 (30%) · 1/6 (17%) |
| T/X bàn FT | Xỉu 3,25 bàn FT | 1,885 | 65,5% | +12,0% | A | Kỳ vọng 2,7 bàn, mẫu co 58,4% ≥ HV 53,1% | 3/10 (30%) · 1/6 (17%) |
| T/X góc FT | Tài 10,5 góc FT | 1,833 | 50,6% | -1,6% | C | EV âm, mô hình ngược chiều | 5/10 (50%) · 3/6 (50%) |
| T/X góc H1 | Xỉu 5 góc H1 | 1,87 | 56,6% | -4,8% | C | EV âm | 6/8 (75%) · 3/5 (60%) |
| T/X thẻ FT | Tài 4,5 thẻ FT | 1,833 | 57,7% | -3,8% | C+ | Đạt T1, mô hình hơn thị trường 5,6 đpt dù EV âm | 5/10 (50%) · 3/6 (50%) |
| Chấp góc FT | Tottenham Hotspur +1,5 góc FT | 1,917 | 56,8% | +1,7% | C | EV dưới 2% | 5/10 (50%) · 2/6 (33%) |

- **Trọng tài** · Chris Kavanagh, 55 trận, 4,11 vàng/trận so với giải 3,88, 5 đỏ, 22,82 lỗi/trận · trung bình.
- **Liverpool** · 15 trận, 8T-2H-5B, bàn 30–22 · sân nhà 8 trận, 4T-1H-3B. Chấn thương Wataru Endo, Giovanni Leoni, Ryan Gravenberch, Hugo Ekitiké · Chưa xác nhận Conor Bradley, Virgil van Dijk.
  - XI dự kiến 4-2-3-1 (khớp mô phỏng 9/11) · Alisson Becker, Dominik Szoboszlai, Ronald Araujo, Jérémy Jacquet, Miloš Kerkez, Trey Nyoni, Alexis Mac Allister, Cody Gakpo, Florian Wirtz, Bradley Barcola, Alexander Isak.
- **Tottenham Hotspur** · 15 trận, 5T-5H-5B, bàn 16–15 · sân khách 7 trận, 2T-2H-3B. Chấn thương Tosin Adarabioyo, Xavi Simons, Mykhaylo Mudryk, Sávio, Wilson Odobert · Chưa xác nhận Lucá Williams-Barnett.
  - XI dự kiến 4-2-3-1 (khớp mô phỏng 7/11 · ⚠ hai nguồn XI lệch) · Antonín Kinský, Pedro Porro, Jan Paul van Hecke, Micky van de Ven, Destiny Udogie, Sandro Tonali, Rodrigo Bentancur, Mohammed Kudus, James Maddison, Mathys Tel, Dominic Solanke.
- **H2H 5 năm** · 10 trận • Liverpool 7T-1H-2B • TB 4,5 bàn • 10,6 góc • 4,8 thẻ • KHẮC TINH, DỚP SÂN NHÀ.
- **Anti → máy, phong độ** · Liverpool lệch vàng/đỏ 5/15, tổng thẻ đổi ở 26/11 0→1, 05/11 2→3. Tottenham Hotspur lệch vàng/đỏ 5/15, tổng thẻ đổi ở 21/11 5→6, 07/11 5→6, 24/10 7→8, 19/09 3→4, 12/09 2→3.
- **Anti → máy, H2H** · Anti có 12 trận trong 5 năm, máy lấy 10 gần nhất · 15/03/26 thẻ 0→1 · 30/04/23 thẻ 5→6.

## 00:30 · LL · Osasuna – Villarreal

**Ưu tiên · KHÔNG VÀO (không có A/B)**

Pinnacle qua Anti · 19/12 lúc 16:27:51 giờ VN cho các dòng có giá.

| Thị trường | Cửa và mốc | Giá | XS | EV | Tier | Lý do | H2H |
|---|---|---:|---:|---:|:---:|---|---|
| Chấp bàn FT | Osasuna +0,25 FT | 2,06 | 51,8% | -0,9% | C | EV âm | 2,5/9 (28%) · 2,5/5 (50%) |
| T/X bàn FT | Xỉu 3 bàn FT | 1,82 | 55,9% | +1,2% | C | EV dưới 2% | 3/7 (43%) · 2/4 (50%) |
| T/X góc FT | Tài 10 góc FT | 1,926 | 45,0% | -3,7% | C | EV âm, mô hình ngược chiều | 2/7 (29%) · 1/4 (25%) |
| T/X góc H1 | Tài 4,5 góc H1 | 1,862 | 52,5% | -2,6% | C | EV âm, mô hình ngược chiều | 4/9 (44%) · 2/5 (40%) |
| T/X thẻ FT | Tài 5 thẻ FT | 1,806 | 56,1% | -3,5% | C | Trọng tài chỉ 8 trận, lợi thế 3,9 đpt | 4/6 (67%) · 2/3 (67%) |
| Chấp góc FT | Osasuna +0,5 góc FT | 1,87 | 65,7% | +2,2% | C | Mẫu 36,7% ≤ thị trường 50,7% | 5/9 (56%) · 3/5 (60%) |

- **Trọng tài** · Manuel Jesús Orellana Cid, 8 trận, 5 vàng/trận so với giải 4,42, 1 đỏ, 28 lỗi/trận · mẫu mỏng.
- **Osasuna** · 15 trận, 5T-3H-7B, bàn 16–29 · sân nhà 7 trận, 4T-2H-1B. Chấn thương Aitor Fernández · Chưa xác nhận Asier Bonel.
  - XI dự kiến 4-2-3-1 (khớp mô phỏng 8/11) · Sergio Herrera, Valentin Rosier, Flavien Boyomo, Alejandro Catena, Diego Rico, Jon Moncayola, Lucas Torró, Rubén García, Aimar Oroz, Raúl Moro, Ante Budimir.
- **Villarreal** · 15 trận, 9T-1H-5B, bàn 27–22 · sân khách 6 trận, 3T-0H-3B. Chấn thương Renato Veiga, Nathan Saliba, Tajon Buchanan · Chưa xác nhận Alassane Diatta.
  - XI dự kiến 4-2-3-1 (khớp mô phỏng 9/11) · Luíz Júnior, Alex Freeman, Santiago Mouriño, Logan Costa, Carlos Romero, Pape Gueye, Carlos Maciá, Nicolas Pépé, Alberto Moleiro, Tani Oluwaseyi, Georges Mikautadze.
- **H2H 5 năm** · 9 trận • Osasuna 1T-3H-5B • TB 3,2 bàn • 9,2 góc • 5,6 thẻ • KHẮC TINH, DỚP SÂN NHÀ.
- **Anti → máy, phong độ** · Osasuna lệch vàng/đỏ 3/15, tổng thẻ đổi ở 14/12 3→4, 29/11 5→6. Villarreal lệch vàng/đỏ 6/15, tổng thẻ đổi ở 22/11 10→11, 11/10 8→10, 20/09 2→3.
- **Anti → máy, H2H** · 31/01/26 thẻ 4→5 · 03/05/25 thẻ 5→6 · 24/11/24 thẻ 10→13 · 19/03/23 góc H1 thiếu → 4 · 18/10/22 góc H1 thiếu → 6 · 05/03/22 góc H1 thiếu → 8.

## 03:00 · LL · Barcelona – Real Sociedad

**Ưu tiên · KHÔNG VÀO (không có A/B)**

Pinnacle qua Anti · 19/12 lúc 16:27:51 giờ VN cho các dòng có giá.

| Thị trường | Cửa và mốc | Giá | XS | EV | Tier | Lý do | H2H |
|---|---|---:|---:|---:|:---:|---|---|
| Chấp bàn FT | Real Sociedad +2,5 FT | 1,877 | 78,3% | +21,5% | C+ | Lệch 12,8 đpt, trần C+ | 8/10 (80%) · 4/5 (80%) |
| T/X bàn FT | Xỉu 4,5 bàn FT | 1,813 | 63,6% | +3,4% | C | Mẫu 50,0% ≤ thị trường 53,5% | 9/10 (90%) · 5/5 (100%) |
| T/X góc FT | Xỉu 11 góc FT | 1,885 | 56,7% | -1,2% | C | EV âm | 4/9 (44%) · 2/5 (40%) |
| T/X góc H1 | Tài 5 góc H1 | 1,82 | 53,5% | -5,6% | C | EV âm, mô hình ngược chiều | 7/9 (78%) · 3/4 (75%) |
| T/X thẻ FT | Tài 3,5 thẻ FT | 1,943 | 49,8% | +4,0% | C | Trọng tài ngược 0,66 vàng, lợi thế 0,7 đpt, lệch 351 Elo | 6/10 (60%) · 3/5 (60%) |
| Chấp góc FT | Real Sociedad +4,5 góc FT | 1,833 | 89,2% | +31,9% | C+ | Lệch 20,3 đpt, trần C+ | 6/10 (60%) · 1/5 (20%) |

- **Trọng tài** · Francisco José Hernández Maeso, 38 trận, 3,76 vàng/trận so với giải 4,42, 3 đỏ, 23,97 lỗi/trận · nhẹ tay.
- **Barcelona** · 15 trận, 13T-0H-2B, bàn 52–18 · sân nhà 8 trận, 7T-0H-1B. Chấn thương Andreas Christensen, Frenkie de Jong, Hamza Abdelkarim, Lamine Yamal, Roony Bardghji · Chưa xác nhận Pedri, Xavi Espart.
  - XI dự kiến 4-2-3-1 (khớp mô phỏng 11/11) · Joan García, Jules Koundé, Pau Cubarsí, Eric García, Gerard Martín, Rodri, Dani Olmo, Karim Adeyemi, Fermín López, Anthony Gordon, Raphinha.
- **Real Sociedad** · 15 trận, 7T-2H-6B, bàn 31–27 · sân khách 7 trận, 2T-1H-4B. Chấn thương Ander Barrenetxea · Chưa xác nhận Álvaro Odriozola.
  - XI dự kiến 4-2-3-1 (khớp mô phỏng 8/11) · Alex Remiro, Héctor Fort, Jon Martín, Mamadou Sarr, Aihen Muñoz, Jon Gorrotxategi, Carlos Soler, Takefusa Kubo, Luka Sučić, Gonçalo Guedes, Mikel Oyarzabal.
- **H2H 5 năm** · 10 trận • Barcelona 7T-0H-3B • TB 2,4 bàn • 11,0 góc • 4,8 thẻ • DỚP SÂN NHÀ, CẦU XỈU.
- **Anti → máy, phong độ** · Barcelona lệch vàng/đỏ 4/15, tổng thẻ đổi ở 03/12 4→5, 29/11 3→4, 22/11 10→11, 17/10 7→8. Real Sociedad lệch vàng/đỏ 5/15, tổng thẻ đổi ở 14/12 10→11, 27/11 7→8, 02/11 6→7, 18/10 3→2, 15/10 3→4.
- **Anti → máy, H2H** · 22/08/22 góc H1 thiếu → 7 · 22/04/22 góc H1 thiếu → 3.

## 20:00 · LL · Rayo Vallecano – Málaga

**Ưu tiên 1 · Málaga +1 FT @1,909 · A · EV +12,5%**

Pinnacle qua Anti · 19/12 lúc 16:27:51 giờ VN cho các dòng có giá.

| Thị trường | Cửa và mốc | Giá | XS | EV | Tier | Lý do | H2H |
|---|---|---:|---:|---:|:---:|---|---|
| Chấp bàn FT | Málaga +1 FT | 1,909 | 62,5% | +12,5% | A | Kỳ vọng 1,75–1,28 bàn, mẫu co 61,3% ≥ HV 52,4% | — |
| T/X bàn FT | Xỉu 2,75 bàn FT | 2,1 | 47,3% | -2,1% | C | EV âm, mô hình ngược chiều | — |
| T/X góc FT | Tài 10,5 góc FT | 1,99 | 49,3% | -2,7% | C | EV âm, mô hình ngược chiều | chưa có số liệu góc/thẻ từng trận |
| T/X góc H1 | Xỉu 5 góc H1 | 1,752 | 55,2% | -5,9% | C | EV âm, mô hình ngược chiều | chưa có số liệu góc/thẻ từng trận |
| T/X thẻ FT | Chờ giá | — | 56,3% | — | C | Chờ giá và trọng tài theo máy | chưa có số liệu góc/thẻ từng trận |
| Chấp góc FT | Málaga +2,5 góc FT | 1,885 | 70,4% | +15,6% | C+ | Lệch 11,0 đpt, trần C+ | chưa có số liệu góc/thẻ từng trận |

- **Trọng tài** · Máy ghi “Chưa công bố” · Anti ghi Adrián Cordero Vega (6 trận, 4,83 vàng so với 4,42, 1 đỏ, 23,17 lỗi/trận), VAR Iván Caparrós Hernández. Mẫu dưới 10 trận.
- **Rayo Vallecano** · 15 trận, 5T-3H-7B, bàn 17–28 · sân nhà 8 trận, 4T-1H-3B. Chấn thương Augusto Batalla, Luiz Felipe, Florian Lejeune · Treo giò Pedro Díaz.
  - XI dự kiến 4-2-3-1 (khớp mô phỏng 10/11) · Emil Audero, Andrei Rațiu, Mujaid Sadick, Pathé Ciss, Adrià Pedrosa, Gnangoro Bouare, Unai López, Jorge de Frutos, Isi Palazón, Álvaro García, Sergio Camello.
- **Málaga** · 15 trận, 0T-5H-10B, bàn 13–38 · sân khách 7 trận, 0T-2H-5B. Chấn thương Rafita, Carlos Dotor, Dani Lorenzo, Julen Lobete, Diego Murillo · Treo giò Carlos Puga · Chưa xác nhận José Salinas, Aarón Ochoa.
  - XI dự kiến 4-4-2 (khớp mô phỏng 6/11 · ⚠ hai nguồn XI lệch) · Alfonso Herrero, Álex Pastor, Fernando Calero, Ángel Recio, Óscar González, David Larrubia, Jens-Lys Cajuste, Pablo Martínez, Juan Cruz, Chupe, Adrián Niño.
- **H2H 5 năm** · 0 trận • Rayo Vallecano 0T-0H-0B • H2H MỎNG.
- **Anti → máy, phong độ** · Rayo Vallecano lệch vàng/đỏ 2/15, tổng thẻ đổi ở 20/10 10→11. Málaga lệch vàng/đỏ 5/15, tổng thẻ đổi ở 24/10 3→4, 18/10 3→2, 06/09 6→7.
- **Anti → máy, H2H** · Cả hai không có trận hợp lệ trong 5 năm.

## 21:00 · PL · Brighton & Hove Albion – Ipswich Town

**Ưu tiên 1 · Ipswich Town +1,5 FT @1,99 · A · EV +12,1%**

Pinnacle qua Anti · 19/12 lúc 16:27:49 giờ VN cho các dòng có giá.

| Thị trường | Cửa và mốc | Giá | XS | EV | Tier | Lý do | H2H |
|---|---|---:|---:|---:|:---:|---|---|
| Chấp bàn FT | Ipswich Town +1,5 FT | 1,99 | 61,9% | +12,1% | A | Kỳ vọng 2,09–1,04 bàn, mẫu co 56,2% ≥ HV 50,3% | 1/2 (50%) · 1/1 (100%) |
| T/X bàn FT | Xỉu 3 bàn FT | 2,02 | 50,7% | +3,1% | C+ | Mẫu co 54,5%, HV 49,5%, đạt 18b | 2/2 (100%) · 1/1 (100%) |
| T/X góc FT | Xỉu 10 góc FT | 1,885 | 56,9% | +1,7% | C | EV dưới 2% | 0/1 (0%) · 0/1 (0%) |
| T/X góc H1 | Xỉu 4,5 góc H1 | 1,926 | 65,0% | +11,6% | C | Lệch 9,2 đpt, Brighton dồn ép tạo góc | 1/2 (50%) · 1/1 (100%) |
| T/X thẻ FT | Tài 4 thẻ FT | 1,885 | 61,0% | +5,8% | C | T1 đạt nhưng quá lệch (270 Elo) | 1/1 (100%) · 1/1 (100%) |
| Chấp góc FT | Ipswich Town +3,5 góc FT | 1,935 | 78,9% | +28,1% | C | Lệch 17,0 đpt, Brighton dồn ép tạo góc | 0/2 (0%) · 0/1 (0%) |

- **Trọng tài** · Adam Herczeg, 37 trận, 3,84 vàng/trận so với giải 3,81, 4 đỏ, 22,43 lỗi/trận · trung bình.
- **Brighton & Hove Albion** · 15 trận, 8T-3H-4B, bàn 28–11 · sân nhà 7 trận, 5T-1H-1B. Chấn thương Lewis Dunk, Malick Junior Yalcouyé, Evan Ferguson, Kaoru Mitoma, Zadok Yohanna · Chưa xác nhận Pascal Struijk, Stefanos Tzimas.
  - XI dự kiến 4-2-3-1 (khớp mô phỏng 9/11) · Bart Verbruggen, Ferdi Kadıoğlu, Luka Vušković, Michael Svoboda, Olivier Boscagli, Chema Andrés, Pascal Groß, Diego Gómez, Jack Hinshelwood, Maxim De Cuyper, Charalampos Kostoulas.
- **Ipswich Town** · 15 trận, 3T-3H-9B, bàn 18–31 · sân khách 8 trận, 1T-1H-6B. Chấn thương Darnell Furlong, Exequiel Palacios.
  - XI dự kiến 3-4-2-1 (khớp mô phỏng 8/11) · Christian Walton, Dara O'Shea, Issa Diop, Jacob Greaves, Abdoul Ouattara, Florentino, Azor Matusiwa, Leif Davis, Abdul Fatawu, Julio Enciso, Zian Flemming.
- **H2H 5 năm** · 2 trận • Brighton & Hove Albion 1T-1H-0B • TB 1,0 bàn • 10,5 góc • 5,5 thẻ • H2H MỎNG.
- **Anti → máy, phong độ** · Brighton & Hove Albion lệch vàng/đỏ 3/15, tổng thẻ đổi ở 13/12 4→5, 29/11 7→8. Ipswich Town lệch vàng/đỏ 2/15, tổng thẻ đổi ở 21/11 5→6.
- **Anti → máy, H2H** · Khớp trong phạm vi so sánh.

## 21:00 · PL · Nottingham Forest – Everton

**Ưu tiên 1 · Everton +1,5 góc FT @1,87 · B · EV +8,6%**

Pinnacle qua Anti · 19/12 lúc 16:27:49 giờ VN cho các dòng có giá.

| Thị trường | Cửa và mốc | Giá | XS | EV | Tier | Lý do | H2H |
|---|---|---:|---:|---:|:---:|---|---|
| Chấp bàn FT | Everton +0,25 FT | 2,05 | 51,1% | +2,1% | C | Mẫu co 50,5% chưa hơn HV 48,8% đủ 3 đpt | 6/8 (75%) · 3,5/4 (88%) |
| T/X bàn FT | Tài 2,25 bàn FT | 1,826 | 53,9% | -4,6% | C | EV âm, mô hình ngược chiều | 2/8 (25%) · 1/4 (25%) |
| T/X góc FT | Xỉu 9,5 góc FT | 2,02 | 50,2% | -2,2% | C | EV âm | 6/8 (75%) · 3/4 (75%) |
| T/X góc H1 | Tài 4,5 góc H1 | 1,893 | 54,5% | -0,2% | C | EV âm | 1/8 (12%) · 0/4 (0%) |
| T/X thẻ FT | Xỉu 4 thẻ FT | 1,769 | 54,6% | -4,6% | C | T1 thiếu lợi thế (2,0 đpt) | 3/8 (38%) · 3/4 (75%) |
| Chấp góc FT | Everton +1,5 góc FT | 1,87 | 64,4% | +8,6% | B | Kỳ vọng 5,1–4,9 góc, mẫu co 57,0% ≥ HV 53,5% | 7/8 (88%) · 3/4 (75%) |

- **Trọng tài** · Samuel Barrott, 48 trận, 3,73 vàng/trận so với giải 3,88, 2 đỏ, 19,83 lỗi/trận · trung bình.
- **Nottingham Forest** · 15 trận, 3T-6H-6B, bàn 15–20 · sân nhà 7 trận, 2T-2H-3B. Chấn thương Nicolò Savona, James McAtee, Nicolás Domínguez, Chris Wood · Treo giò Murillo.
  - XI dự kiến 3-4-2-1 (khớp mô phỏng 11/11) · Matz Sels, Jair Cunha, Nikola Milenković, Ousmane Diomande, Daniel Muñoz, Ryan Yates, Xaver Schlager, Neco Williams, Dan Ndoye, Morgan Gibbs-White, Liam Delap.
- **Everton** · 15 trận, 4T-6H-5B, bàn 17–21 · sân khách 8 trận, 1T-3H-4B. Chấn thương Christian Nørgaard · Chưa xác nhận Hayden Hackney.
  - XI dự kiến 4-2-3-1 (khớp mô phỏng 9/11) · Jordan Pickford, Jake O'Brien, James Tarkowski, Jarrad Branthwaite, Vitaliy Mykolenko, Harrison Armstrong, James Garner, Merlin Röhl, Kiernan Dewsbury-Hall, Jack Grealish, Thierno Barry.
- **H2H 5 năm** · 8 trận • Nottingham Forest 1T-2H-5B • TB 2,1 bàn • 8,5 góc • 4,5 thẻ • CẦU XỈU.
- **Anti → máy, phong độ** · Nottingham Forest lệch vàng/đỏ 1/15, tổng thẻ đổi ở 28/11 5→6. Everton lệch vàng/đỏ 6/15, tổng thẻ đổi ở 13/12 4→5, 03/12 7→9, 03/11 6→7, 24/10 4→6, 12/09 2→3.
- **Anti → máy, H2H** · 20/08/22 góc H1 thiếu → 4.

## 21:00 · PL · Sunderland – Crystal Palace

**Ưu tiên 1 · Tài 2,5 bàn FT @2,05 · A · EV +10,8%**

Pinnacle qua Anti · 19/12 lúc 16:27:49 giờ VN cho các dòng có giá.

| Thị trường | Cửa và mốc | Giá | XS | EV | Tier | Lý do | H2H |
|---|---|---:|---:|---:|:---:|---|---|
| Chấp bàn FT | Crystal Palace +0,25 FT | 1,877 | 54,0% | -1,6% | C | EV âm | 1,5/3 (50%) · 0/1 (0%) |
| T/X bàn FT | Tài 2,5 bàn FT | 2,05 | 60,6% | +10,8% | A | Kỳ vọng 3,1 bàn, mẫu co 52,0% ≥ HV 48,8% | 1/3 (33%) · 1/1 (100%) |
| T/X góc FT | Xỉu 9,5 góc FT | 1,971 | 53,7% | -3,8% | C | EV âm | 2/3 (67%) · 1/1 (100%) |
| T/X góc H1 | Xỉu 4,5 góc H1 | 1,833 | 70,7% | +12,4% | C | Lệch 10,1 đpt, Sunderland tạt 18 lần/trận | 2/3 (67%) · 1/1 (100%) |
| T/X thẻ FT | Xỉu 4,5 thẻ FT | 1,758 | 64,8% | +3,3% | C+ | Đạt T1, lợi thế 10,8 đpt, trọng tài nhẹ tay | 1/3 (33%) · 0/1 (0%) |
| Chấp góc FT | Sunderland -1,5 góc FT | 1,893 | 60,9% | +3,1% | C | Mẫu 50,0% ≤ thị trường 50,2% | 0/3 (0%) · 0/1 (0%) |

- **Trọng tài** · Andy Madley, 44 trận, 3,34 vàng/trận so với giải 3,88, 5 đỏ, 22,84 lỗi/trận · nhẹ tay.
- **Sunderland** · 15 trận, 3T-5H-7B, bàn 10–21 · sân nhà 7 trận, 1T-3H-3B. Chấn thương Alan Browne, Granit Xhaka, Chemsdine Talbi, Romaine Mundle · Chưa xác nhận Wilson Isidor, Noah Sadiki, Daniel Ballard, Enzo Le Fée, Chris Rigg.
  - XI dự kiến 3-4-2-1 (khớp mô phỏng 8/11 · ⚠ hai nguồn XI lệch) · Robin Roefs, Nordi Mukiele, Kevin Danso, Luke O'Nien, Thomas Meunier, Habib Diarra, Jules Ahoka, Reinildo, Trai Hume, Nilson Angulo, Brian Brobbey.
- **Crystal Palace** · 15 trận, 3T-4H-8B, bàn 23–34 · sân khách 8 trận, 0T-3H-5B. Chấn thương Chadi Riad, Honest Ahanor, Cheick Oumar Doucouré, Quinten Timber, Ismaïla Sarr · Chưa xác nhận Tyrick Mitchell.
  - XI dự kiến 3-4-2-1 (khớp mô phỏng 9/11) · Dean Henderson, Chris Richards, Axel Disasi, Jaydee Canvot, Óscar Mingueza, Adam Wharton, Daichi Kamada, Ben Chilwell, Darío Osorio, Yéremi Pino, Jean-Philippe Mateta.
- **H2H 5 năm** · 3 trận • Sunderland 1T-1H-1B • TB 1,3 bàn • 9,3 góc • 4,3 thẻ.
- **Anti → máy, phong độ** · Sunderland lệch vàng/đỏ 3/15, tổng thẻ đổi ở 08/11 9→10. Crystal Palace lệch vàng/đỏ 4/15, tổng thẻ đổi ở 27/11 7→8, 21/11 3→4, 23/10 5→4.
- **Anti → máy, H2H** · Khớp trong phạm vi so sánh.

## 22:15 · LL · Celta Vigo – Atlético Madrid

**Ưu tiên 1 · Xỉu 4 góc H1 @1,87 · B · EV +7,6%**

Pinnacle qua Anti · 19/12 lúc 16:27:51 giờ VN cho các dòng có giá.

| Thị trường | Cửa và mốc | Giá | XS | EV | Tier | Lý do | H2H |
|---|---|---:|---:|---:|:---:|---|---|
| Chấp bàn FT | Atlético Madrid -0,5 FT | 2,12 | 45,8% | -1,4% | C | EV âm, mô hình ngược chiều | 6/9 (67%) · 3/4 (75%) |
| T/X bàn FT | Tài 2,5 bàn FT | 2,03 | 53,4% | +4,4% | C | Mẫu co 52,3% chưa hơn HV 49,3% đủ 3 đpt | 2/9 (22%) · 1/4 (25%) |
| T/X góc FT | Xỉu 8,5 góc FT | 1,99 | 52,0% | +1,0% | C | EV dưới 2% | 1/9 (11%) · 1/4 (25%) |
| T/X góc H1 | Xỉu 4 góc H1 | 1,87 | 59,3% | +7,6% | B | Kỳ vọng 3,7 góc, mẫu co 61,6% ≥ HV 53,5% | 4/7 (57%) · 4/4 (100%) |
| T/X thẻ FT | Chờ giá | — | 54,6% | — | C | Chờ giá và trọng tài | 4/9 (44%) · 2/4 (50%) |
| Chấp góc FT | Atlético Madrid -0,5 góc FT | 1,862 | 51,4% | -4,1% | C | EV âm, mô hình ngược chiều | 2/9 (22%) · 1/4 (25%) |

- **Trọng tài** · Máy ghi “Chưa công bố” · Anti cũng chưa có phân công.
- **Celta Vigo** · 15 trận, 3T-5H-7B, bàn 17–21 · sân nhà 8 trận, 2T-2H-4B. Chấn thương Álvaro Núñez, Sebastián Cáceres, Iago Aspas · Treo giò Aleix Febas.
  - XI dự kiến 3-4-2-1 (khớp mô phỏng 9/11) · Ionuț Radu, Javi Rodríguez, Yoel Lago, Marcos Alonso, Javi Rueda, Hugo Burcio, Ilaix Moriba, Javi Galán, Pablo Durán, Hugo Álvarez, Ferrán Jutglà.
- **Atlético Madrid** · 15 trận, 8T-3H-4B, bàn 27–19 · sân khách 8 trận, 5T-2H-1B. Chấn thương Álex Baena, Morten Hjulmand · Chưa xác nhận Ademola Lookman, Alexander Sørloth, Julián Álvarez, Cristian Romero.
  - XI dự kiến 4-3-3 (khớp mô phỏng 9/11) · Jan Oblak, Marcos Llorente, Cristian Romero, Dávid Hancko, Alejandro Grimaldo, Johnny Cardoso, Koke, Pablo Barrios, Giuliano Simeone, Jonathan David, Kang-In Lee.
- **H2H 5 năm** · 9 trận • Celta Vigo 1T-2H-6B • TB 2,0 bàn • 10,3 góc • 5,3 thẻ.
- **Anti → máy, phong độ** · Celta Vigo lệch vàng/đỏ 2/15, tổng thẻ đổi ở 15/12 7→5, 23/10 4→5. Atlético Madrid lệch vàng/đỏ 4/15, tổng thẻ đổi ở 03/12 4→5, 31/10 0→1, 21/10 3→4, 14/10 4→5.
- **Anti → máy, H2H** · 11/09/22 góc H1 thiếu → 7 · 27/02/22 góc H1 thiếu → 4.

## 23:30 · PL · Arsenal – Manchester United

**Ưu tiên 1 · Manchester United +1,5 FT @1,877 · A · EV +11,2% / Ưu tiên 2 · Xỉu 4,5 góc H1 @1,962 · B · EV +7,0%**

Pinnacle qua Anti · 19/12 lúc 16:27:49 giờ VN cho các dòng có giá.

| Thị trường | Cửa và mốc | Giá | XS | EV | Tier | Lý do | H2H |
|---|---|---:|---:|---:|:---:|---|---|
| Chấp bàn FT | Manchester United +1,5 FT | 1,877 | 63,4% | +11,2% | A | Kỳ vọng 2,14–1,18 bàn, mẫu co 61,0% ≥ HV 53,3% | 7/10 (70%) · 3/6 (50%) |
| T/X bàn FT | Xỉu 3,25 bàn FT | 1,935 | 52,0% | -1,4% | C | EV âm | 5/10 (50%) · 2/6 (33%) |
| T/X góc FT | Xỉu 10 góc FT | 1,971 | 55,0% | +2,7% | C+ | Mẫu co 58,2%, HV 50,7%, đạt 18b | 4/10 (40%) · 2/6 (33%) |
| T/X góc H1 | Xỉu 4,5 góc H1 | 1,962 | 58,7% | +7,0% | B | Kỳ vọng 4,2 góc, mẫu co 55,6% ≥ HV 51,0% | 5/9 (56%) · 2/5 (40%) |
| T/X thẻ FT | Tài 4,5 thẻ FT | 2,09 | 44,0% | -4,8% | C | Giá > 2, mô hình thấp hơn thị trường, lệch 265 Elo | 5/10 (50%) · 3/6 (50%) |
| Chấp góc FT | Manchester United +3 góc FT | 1,901 | 72,2% | +22,0% | C+ | Lệch 14,2 đpt, trần C+ | 2/8 (25%) · 1/6 (17%) |

- **Trọng tài** · Jarred Gillett, 44 trận, 3,84 vàng/trận so với giải 3,88, 1 đỏ, 21,20 lỗi/trận · trung bình.
- **Arsenal** · 15 trận, 8T-6H-1B, bàn 27–16 · sân nhà 8 trận, 5T-2H-1B. Chấn thương Bukayo Saka.
  - XI dự kiến 4-2-3-1 (khớp mô phỏng 8/11 · ⚠ hai nguồn XI lệch) · David Raya, Jurriën Timber, William Saliba, Gabriel, Riccardo Calafiori, Declan Rice, Bruno Guimarães, Noni Madueke, Martin Ødegaard, Christos Tzolis, Kai Havertz.
- **Manchester United** · 15 trận, 2T-5H-8B, bàn 18–35 · sân khách 8 trận, 0T-2H-6B. Chấn thương Leny Yoro, Carlos Baleba, Manuel Ugarte, Benjamin Šeško · Chưa xác nhận Lisandro Martínez, Matthijs de Ligt, Matheus Cunha, Ayden Heaven.
  - XI dự kiến 4-2-3-1 (khớp mô phỏng 7/11) · Senne Lammens, Diogo Dalot, Harry Maguire, Ayden Heaven, Luke Shaw, Youri Tielemans, Andrey Santos, Mason Mount, Bruno Fernandes, Patrick Dorgu, Bryan Mbeumo.
- **H2H 5 năm** · 10 trận • Arsenal 6T-2H-2B • TB 3,0 bàn • 10,7 góc • 4,3 thẻ.
- **Anti → máy, phong độ** · Arsenal lệch vàng/đỏ 3/15, tổng thẻ đổi ở 29/11 8→9, 24/10 4→6, 10/10 5→6. Manchester United lệch vàng/đỏ 5/15, tổng thẻ đổi ở 05/12 3→4, 14/10 4→5.
- **Anti → máy, H2H** · 12/01/25 góc FT 12–2 → 7–1 (FA Cup có luân lưu) · 22/01/23 góc H1 thiếu → 7 · 04/09/22 góc H1 thiếu → 3.

## Hồ sơ kiểm tra

Không có lỗi cổng. Các khác biệt dữ liệu nêu trên được giữ làm lưu ý theo mục 33, không ghi đè số máy.

- [Biên bản kỹ thuật](bien_ban_PL_LL_20-12.json) · [Kế hoạch PL và LL](ke_hoach_ghi_PL_LL_20-12.json) gồm 8.667 ô giá trị, thêm một ghi chú C1 của PL và quy tắc chọn ngày B1 của hai tab.
- [Hồ sơ máy](engine_20-12.json) · [Hồ sơ mô phỏng](sheet_engine_20-12.json) · 30 dòng PL, 24 dòng LL và 18 dòng BL có sẵn.
