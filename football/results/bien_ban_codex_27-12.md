# Phân tích trước trận · 27/12/2026 · Giờ Việt Nam

**5 trận · 55 kèo · 1 A, 5 B, 7 C+, 42 C.** Có giá hai cửa cho 54 kèo. BỎ duy nhất thẻ FT Santa Clara – Estrela da Amadora. Chưa chốt T−20, cả 10 đội chưa công bố XI chính thức.

## Kiểm tra và nguồn

- Codex (GPT-6, phiên này không xác minh được mã triển khai chi tiết) đã đọc toàn văn mục 0–46. `a1_sync.py` xác nhận A1 **643d1567c1c1** đồng bộ bộ máy và metadata 9 tab. Theo 01, 354 ca đã đạt. Không chạy lại riêng vì mã không đổi.
- **Cổng ĐẠT 0 lỗi · 5.315 ô** gồm PL 4.252 ô cho 44 kèo, PT 1.063 ô cho 11 kèo. Audit và kiểm đủ đạt 0 lỗi trên bản mô phỏng áp kế hoạch vào `doc_lai.json` (55 kèo, 150 trận mẫu + 10 dòng TB, 5 trọng tài, khung hiển thị). Không ghi Google Sheet.
- `kiem_lech_tt.py` xác nhận đúng 50 kèo ngoài thẻ. Sáu kèo giữ A/B và sáu kèo B xuống C+ do lệch trên 8 điểm %. Thẻ xét riêng. Không có lỗi cổng hoặc audit.
- **Giá Pinnacle ngày 26/12/2026, giờ VN.** P1 qua gói Anti cho 6 thị trường chính, PL lúc **06:15:42**, PT lúc **06:11:50**. P2 qua Arcadia guest cho 5 thị trường mở rộng, PL lúc **06:22:38**, PT lúc **06:22:39**. Khớp mốc và hai giá với gói ở cả 54 kèo. Mục 16(c1,d) còn thiếu đối chứng, mục 14(1) chờ lần giá kế tiếp. C39.2 có 21 cảnh báo thiếu giá web ngoài Pinnacle để so chéo, không chặn.
- **Anti ↔ máy.** Khớp 150/150 lượt theo mã, giờ, giải, sân, đối thủ, bàn và góc H1/FT, vàng/đỏ, xG, sút và trúng đích. Mỗi đội đủ 15 trận có xG và góc H1. Khớp 5/5 trọng tài về tên, cỡ mẫu 12 tháng, vàng, TB giải, đỏ và lỗi. Anti thiếu tổng phạt đền 12 tháng. Dữ liệu máy từ FotMob công khai. XI dự kiến PL khớp FotMob trong gói, PT dùng bản tin Anti.
- **H2H mục 31.** Khớp danh sách 30 trận gần nhất sau giới hạn 10 trận/cặp, gồm 6 trận cũ của Hull. Trong 24 trận thuộc 5 năm gần nhất, tỷ số H1/FT, góc FT và thẻ quy đổi khớp. Góc H1 khớp 22 trận, cùng thiếu 2 trận. Cột H2H ghi số lần có lãi tương đương trên mẫu quyết định, toàn mẫu rồi cùng sân, loại hoàn. H2H chỉ ghi chú.

## Kèo chính A/B

| Giờ | Trận | Ưu tiên 1 | Ưu tiên 2 | B dự phòng |
|---|---|---|---|---|
| 00:30 | Hull City – Liverpool | KHÔNG VÀO | — | — |
| 03:00 | Newcastle United – Manchester City | Newcastle United +0,5 FT @1,952 · B · 1,3R | — | — |
| 21:00 | Coventry City – Chelsea | Coventry City +0,75 FT @2,05 · B · 1,4R | — | — |
| 22:30 | Santa Clara – Estrela da Amadora | KHÔNG VÀO | — | — |
| 23:30 | Manchester United – Nottingham Forest | Nottingham Forest +0,5 FT @1,847 · A · 2,2R | Xỉu 4,5 góc H1 @1,885 · B · 0,9R | Tài 3 bàn FT @2,03 · B · 0,8R · Nottingham Forest +1,5 góc FT @1,885 · B · 0,5R |

**Shadow theo dõi (ĐANG THỬ)** chỉ có Hull City +1,25 FT @1,87. Mục 8 hạ B xuống C+ vì lệch 9,2 điểm %. Shadow không cộng vốn riêng. Các cờ và điểm đội hình dưới đây chỉ để theo dõi.

**Cách đọc bảng.** XS mô hình = (1 + EV mô hình) / giá, kèm `pm` gốc trong ngoặc nếu khác sau làm tròn do hoàn hoặc ăn/thua nửa. EV tổng hợp dùng để xếp tier. HV là hòa vốn. Mức R lấy từ `rdx` mục 46, thẻ tính RR riêng. Mũi tên chỉ bước hạ thực tế. Kèo giữ nguyên ghi điều kiện chính.

## 00:30 · PL · Hull City – Liverpool

Hull bất bại 7 trận sân nhà trong mẫu. Cả ba kèo đạt B ban đầu đều vượt ngưỡng lệch thị trường. Cờ lối đá ủng hộ Tài góc, phản bác Hull nhận chấp góc. Hai đánh giá hàng thủ Liverpool lệch nhau nên mục 27 chưa hạ.

**Hull City** · #9 (24 điểm) · Elo 1690 · 15 trận, 5T-6H-4B, bàn 20–16 · sân nhà 7 trận, 2T-5H-0B, bàn 10–6 · xG 1,08/1,50 · nghỉ 7,1 ngày, tiếp gặp Leeds ngày 30/12 (nguy cơ xoay tua).

- Chấn thương — Lewie Coyle, Matt Targett, Eliot Matazo, Elliot Stroud, Hidemasa Morita, Tim Iroegbunam, Oli McBurnie. Treo giò — không. Chưa xác nhận — Ryan Giles.
- XI dự kiến 5-3-2 (khớp 10/11, công/thủ/tổng 1,07/1/1,04) — Konstantinos Tzolakis, Semi Ajayi, John Egan, Nobel Mendy, Brooke Norton-Cuffy, Lucas Herrington, Matt Crooks, Lucas Gourna-Douath, Regan Slater, Mohamed Belloumi, Ilyas Ansah.

**Liverpool** · #4 (29 điểm) · Elo 1934 · 15 trận, 9T-2H-4B, bàn 32–20 · sân khách 7 trận, 4T-1H-2B, bàn 17–12 · xG 2,11/1,42 · nghỉ 7 ngày, tiếp gặp Aston Villa ngày 31/12 (nguy cơ xoay tua).

- Chấn thương — Wataru Endo, Hugo Ekitiké. Treo giò — Ronald Araujo. Chưa xác nhận — Virgil van Dijk, Giovanni Leoni, Conor Bradley, Ryan Gravenberch.
- XI dự kiến 4-2-3-1 (khớp 8/11, công/thủ/tổng 1,12/0,92/1,05) — Alisson Becker, Dominik Szoboszlai, Jérémy Jacquet, Joseph Gomez, Miloš Kerkez, Trey Nyoni, Alexis Mac Allister, Bradley Barcola, Florian Wirtz, Cody Gakpo, Alexander Isak.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL705 00:30 Hull City – Liverpool: Hull City mô phỏng 95đ (Oli McBurnie vắng −4,5đ, Ryan Giles nghi ngờ −0,3đ) • Liverpool mô phỏng 96đ (Ronald Araujo vắng −3,1đ, Virgil van Dijk nghi ngờ −1,1đ)

**Trọng tài** Darren England · 12 tháng, 45 trận · 4,22 vàng/trận so với TB giải 3,89 · 2 đỏ · 22,27 lỗi/trận · TRUNG BÌNH. Hệ số mục 24 ×1,00.

H2H 5 năm, 0 trận · Hull City 0T-0H-0B · H2H MỎNG. Anti có 6 trận, cả 6 quá 5 năm.

| Dòng | Cửa và mốc | Giá | Nguồn | XS mô hình (pm) | EV | Tier | R | H2H · cùng sân | Căn cứ và bước hạ |
|---|---|---:|---|---:|---:|---|---:|---|---|
| PL705 | Hull City +1,25 FT | 1,87 | P1 | 68,47% (68,09%) | +14,76% | C+ | 0,8R | — | Mục 8 · B → C+ do lệch 9,2 điểm % > 8 |
| PL706 | Xỉu 3,25 bàn FT | 1,87 | P1 | 57,84% (57,45%) | +2,86% | C | 0,1R | — | Mục 8 · mẫu co 54,30% < HV 53,48% + 3 điểm % |
| PL707 | Tài 10,5 góc FT | 1,826 | P1 | 52,77% | -0,52% | C | 0R | — | Mục 8 · EV < 2% |
| PL708 | Tài 5 góc H1 | 1,962 | P1 | 67,37% (67,24%) | +15,13% | C+ | 0,8R | — | Mục 8 · B → C+ do lệch 10,8 điểm % > 8 |
| PL709 | Tài 4 thẻ FT | 1,769 | P1 | 57,61% (56,61%) | -1,77% | C | 0R | — | Mục 5 · T1 chỉ +3,8 điểm % < 5 |
| PL405 | Hull City +2,5 góc FT | 1,877 | P1 | 54,49% | -4,11% | C | 0R | — | Mục 8 · EV < 2%, 30(c) phản bác, giữ C |
| PL710 | BTTS Có | 1,629 | P2 | 60,45% | -2,82% | C | 0R | — | Mục 8 · EV < 2% |
| PL711 | Tài 3,5 góc Hull City | 1,613 | P2 | 56,18% | -6,36% | C | 0R | — | Mục 8 · EV < 2% |
| PL712 | Tài 6,5 góc Liverpool | 1,833 | P2 | 51,26% | -5,06% | C | 0R | — | Mục 8 · EV < 2% |
| PL713 | Hull City +0,5 H1 | 1,952 | P2 | 63,43% | +12,57% | C+ | 0,8R | — | Mục 8 · B → C+ do lệch 8,1 điểm % > 8 |
| PL714 | Xỉu 1,25 bàn H1 | 2,00 | P2 | 52,90% | -1,55% | C | 0R | — | Mục 8 · EV < 2% |

C39.2 thiếu giá đối chứng ngoài Pinnacle cho cả 5 kèo mở rộng.

## 03:00 · PL · Newcastle United – Manchester City

Man City chỉ thắng 1/6 trận sân khách trong mẫu. Newcastle +0,5 có mẫu co 58,3% so với HV 51,2%, nhưng chỉ đạt 3/10 lần đối đầu. Hồ sơ nghi ngờ ghi hai cách viết Daniel Burn và Dan Burn, cần đối chiếu khi có XI.

> CỜ ĂN MAY (ĐANG THỬ, không đổi tier) PL715 03:00 Newcastle United (Nhà) – Manchester Ci Newcastle United +0,5 • tier B: đội được chọn +0,8 bàn/trận so với mức sút trúng đích, đối thủ −0,2, lệch +1,0

**Newcastle United** · #8 (25 điểm) · Elo 1869 · 15 trận, 7T-3H-5B, bàn 23–19 · sân nhà 7 trận, 2T-2H-3B, bàn 8–9 · xG 1,25/1,45 · nghỉ 7,3 ngày, tiếp gặp Nottm Forest ngày 31/12 (nguy cơ xoay tua).

- Chấn thương — Ewen Jaouen, Valentino Livramento. Treo giò — Yoane Wissa. Chưa xác nhận — Amar Dedić, Daniel Burn / Dan Burn.
- XI dự kiến 4-2-3-1 (khớp 8/11, công/thủ/tổng 1,1/1,02/1,06) — Lukás Hornícek, Lewis Miley, Malick Thiaw, Sven Botman, Lewis Hall, Nico González, Jacob Ramsey, Jacob Murphy, Joelinton, Harvey Barnes, Matias Fernandez-Pardo.

**Manchester City** · #2 (31 điểm) · Elo 1991 · 15 trận, 5T-5H-5B, bàn 29–27 · sân khách 6 trận, 1T-2H-3B, bàn 9–12 · xG 1,99/1,19 · nghỉ 7,2 ngày, tiếp gặp Everton ngày 30/12 (nguy cơ xoay tua).

- Chấn thương — Mateo Kovačić. Treo giò — không. Chưa xác nhận — không.
- XI dự kiến 4-2-3-1 (khớp 8/11, công/thủ/tổng 1,02/1/1,02) — Gianluigi Donnarumma, Matheus Nunes, Marc Guéhi, Abdukodir Khusanov, Nico O'Reilly, Elliot Anderson, Ayyoub Bouaddi, Antoine Semenyo, Enzo Fernández, Jérémy Doku, Erling Haaland.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL715 03:00 Newcastle United – Manchester City: Newcastle United mô phỏng 100đ • Manchester City mô phỏng 100đ

**Trọng tài** Stuart Attwell · 12 tháng, 43 trận · 4,72 vàng/trận so với TB giải 3,89 · 3 đỏ · 22,49 lỗi/trận · CHẶT TAY. Hệ số mục 24 ×1,00.

H2H 5 năm, 10 trận · Newcastle United 2T-1H-7B · TB 3,0 bàn · 11,8 góc · 4,2 thẻ · Cờ KHẮC TINH, ĐÁ TỆ KHI GẶP. Anti có 14 trận trong 5 năm, máy lấy 10.

| Dòng | Cửa và mốc | Giá | Nguồn | XS mô hình (pm) | EV | Tier | R | H2H · cùng sân | Căn cứ và bước hạ |
|---|---|---:|---|---:|---:|---|---:|---|---|
| PL715 | Newcastle United +0,5 FT | 1,952 | P1 | 57,61% | +8,42% | **B** | 1,3R | 3/10 (30%) · 3/6 (50%) | Mục 8 · đạt B · Ưu tiên 1 |
| PL716 | Xỉu 3 bàn FT | 2,02 | P1 | 53,20% (53,31%) | +0,65% | C | 0R | 4/8 (50%) · 3/5 (60%) | Mục 8 · EV < 2% |
| PL717 | Xỉu 10 góc FT | 2,02 | P1 | 53,47% (53,52%) | -1,23% | C | 0R | 1/9 (11%) · 0/6 (0%) | Mục 8 · EV < 2%, 40(a) trần C |
| PL718 | Xỉu 4,5 góc H1 | 2,01 | P1 | 54,17% | +1,76% | C | 0R | 0/10 (0%) · 0/6 (0%) | Mục 8 · EV < 2% |
| PL719 | Tài 5 thẻ FT | 1,885 | P1 | 63,29% (62,89%) | +4,62% | C+ | 0,4R | 3/10 (30%) · 2/6 (33%) | Mục 5 · T1 đạt (+12,9 điểm %), T3 khóa A/B |
| PL406 | Newcastle United +0,5 góc FT | 1,935 | P1 | 62,44% | +5,54% | C | 0,1R | 1/10 (10%) · 0/6 (0%) | Mục 8 · mẫu co 49,52% < HV 51,68% |
| PL720 | BTTS Không | 2,65 | P2 | 39,71% | -0,01% | C | 0R | 4/10 (40%) · 2/6 (33%) | Mục 8 · EV < 2% |
| PL721 | Xỉu 4,5 góc Newcastle United | 1,901 | P2 | 48,23% | -5,07% | C | 0R | 6/10 (60%) · 3/6 (50%) | Mục 8 · EV < 2% |
| PL722 | Xỉu 5,5 góc Manchester City | 1,763 | P2 | 67,11% | +10,26% | C+ | 0,8R | 2/10 (20%) · 0/6 (0%) | Mục 8 · B → C+ do lệch 9,4 điểm % > 8 |
| PL723 | Newcastle United +0,25 H1 | 1,862 | P2 | 58,29% (57,54%) | +0,51% | C | 0R | 3/10 (30%) · 3/6 (50%) | Mục 8 · EV < 2% |
| PL724 | Xỉu 1,25 bàn H1 | 1,885 | P2 | 55,75% (55,20%) | -3,50% | C | 0R | 3,5/10 (35%) · 3,5/6 (58%) | Mục 8 · EV < 2% |

C39.2 thiếu giá đối chứng ngoài Pinnacle cho góc từng đội và hai kèo bàn H1.

## 21:00 · PL · Coventry City – Chelsea

Chelsea thua 4/6 trận sân khách. Mẫu co cho Coventry +0,75 chỉ nhỉnh hơn HV (48,85% so với 48,78%). Jack Rudoni vẫn có trong XI dự kiến dù chưa chắc ra sân.

**Coventry City** · #15 (16 điểm) · Elo 1700 · 15 trận, 5T-1H-9B, bàn 17–31 · sân nhà 8 trận, 4T-0H-4B, bàn 12–17 · xG 1,16/1,75 · nghỉ 8 ngày, tiếp gặp Brentford ngày 31/12 (nguy cơ xoay tua).

- Chấn thương — Josh Eccles, Haji Wright, Taiwo Awoniyi. Treo giò — không. Chưa xác nhận — Jack Rudoni.
- XI dự kiến 3-4-2-1 (khớp 8/11, công/thủ/tổng 1,03/1,08/1,05) — Carl Rushworth, Bobby Thomas, Aurèle Amenda, Ethan Pinnock, Milan van Ewijk, Victor Torp, Gustavo Hamer, Stephen Mfuni, Caleb Yirenkyi, Jack Rudoni, Brandon Thomas-Asante.

**Chelsea** · #10 (23 điểm) · Elo 1873 · 15 trận, 6T-2H-7B, bàn 27–27 · sân khách 6 trận, 1T-1H-4B, bàn 8–12 · xG 1,41/1,61 · nghỉ 5,8 ngày, tiếp gặp Ipswich ngày 31/12.

- Chấn thương — Aaron Anselmino, Jorrel Hato, Reece James, Emanuel Emegha, Jamie Gittens. Treo giò — Levi Colwill. Chưa xác nhận — không. Sẵn sàng — João Pedro.
- XI dự kiến 4-2-3-1 (khớp 8/11, công/thủ/tổng 0,99/1,04/1,01) — Emiliano Martínez, Malo Gusto, Josh Acheampong, Wesley Fofana, Pep Chavarría, Moisés Caicedo, Roméo Lavia, Estêvão, Morgan Rogers, Pedro Neto, Danny Welbeck.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL725 21:00 Coventry City – Chelsea: Coventry City mô phỏng 96đ (Jack Rudoni nghi ngờ −3,5đ) • Chelsea mô phỏng 98đ (Levi Colwill vắng −2,4đ)

**Trọng tài** Farai Hallam · 12 tháng, 42 trận · 3,95 vàng/trận so với TB giải 3,81 · 0 đỏ · 23,31 lỗi/trận · TRUNG BÌNH. Hệ số mục 24 ×1,00.

H2H 5 năm, 0 trận · Coventry City 0T-0H-0B · H2H MỎNG. Anti và máy đều không có trận đủ điều kiện.

| Dòng | Cửa và mốc | Giá | Nguồn | XS mô hình (pm) | EV | Tier | R | H2H · cùng sân | Căn cứ và bước hạ |
|---|---|---:|---|---:|---:|---|---:|---|---|
| PL725 | Coventry City +0,75 FT | 2,05 | P1 | 61,10% (61,23%) | +9,49% | **B** | 1,4R | — | Mục 8 · đạt B · Ưu tiên 1 |
| PL726 | Tài 3 bàn FT | 1,943 | P1 | 51,31% (50,98%) | -0,09% | C | 0R | — | Mục 8 · EV < 2% |
| PL727 | Xỉu 10 góc FT | 1,909 | P1 | 54,79% (54,54%) | -0,45% | C | 0R | — | Mục 8 · EV < 2%, 40(a) trần C |
| PL728 | Xỉu 4,5 góc H1 | 1,962 | P1 | 56,99% | +2,66% | C | 0,1R | — | Mục 8 · mẫu co 50,59% < HV 50,97% + 3 điểm % |
| PL729 | Tài 4 thẻ FT | 2,05 | P1 | 54,25% (54,44%) | +3,44% | C | 0R | — | Mục 5 · T1 giá 2,05 > 2 |
| PL407 | Coventry City +1,5 góc FT | 1,962 | P1 | 56,82% | +2,93% | C | 0,1R | — | Mục 8 · mẫu co 50,82% < HV 50,97% + 3 điểm % |
| PL730 | BTTS Có | 1,606 | P2 | 63,43% | -1,94% | C | 0R | — | Mục 8 · EV < 2% |
| PL731 | Tài 3,5 góc Coventry City | 1,654 | P2 | 53,14% | -5,38% | C | 0R | — | Mục 8 · EV < 2% |
| PL732 | Xỉu 5,5 góc Chelsea | 1,935 | P2 | 56,63% | +3,66% | C | 0,1R | — | Mục 8 · mẫu co 49,32% < HV 51,68% + 3 điểm % |
| PL733 | Coventry City +0,25 H1 | 2,10 | P2 | 56,92% (57,42%) | +4,90% | C | 0,2R | — | Mục 8 · mẫu 43,3% < thị trường 46%, EV < 5% |
| PL734 | Xỉu 1,25 bàn H1 | 1,885 | P2 | 57,99% (57,44%) | +0,07% | C | 0R | — | Mục 8 · EV < 2% |

C39.2 thiếu giá đối chứng ngoài Pinnacle cho cả 5 kèo mở rộng.

## 22:30 · PT · Santa Clara – Estrela da Amadora

Hai kèo góc Estrela đạt B ban đầu đều vượt ngưỡng lệch. Anti gửi đủ 11 tên mỗi đội. Santa Clara chỉ ghép được 10 tên vào mẫu, chưa ghép Emanuel Fernandes (Anti ghi tên khác là Emanuel Moreira), nên máy chỉ dùng mô phỏng, chưa có tỷ lệ khớp. Estrela khớp 5/11. Sports Mole xếp Jefferson Encada đá chính dù tin CLB trong gói ghi vắng. Cần kiểm lại XI.

**Santa Clara** · #4 (26 điểm) · Elo 1578 · 15 trận, 7T-5H-3B, bàn 21–13 · sân nhà 8 trận, 2T-4H-2B, bàn 12–9 · xG 1,29/1,08 · nghỉ 6,8 ngày, tiếp gặp Sporting CP ngày 03/01.

- Chấn thương — Lucas Soares, MT. Treo giò — không. Chưa xác nhận — không.
- XI dự kiến 4-2-3-1 (chưa đủ để so, công/thủ/tổng 1,07/1,02/1,05) — Lucas França, Tiago Duarte, Henrique Silva, Emanuel Fernandes, Guilherme Romão, Djé Tavares, Pedro Ferreira, Brenner, Vasconcelos, Sorriso, Gonçalo Paciência.

**Estrela da Amadora** · #14 (15 điểm) · Elo 1483 · 15 trận, 3T-6H-6B, bàn 22–27 · sân khách 7 trận, 1T-3H-3B, bàn 12–14 · xG 1,19/1,47 · nghỉ 6,9 ngày, tiếp gặp Estoril ngày 12/01.

- Chấn thương — Jefferson Encada, Max Scholze, Abraham Marcus. Treo giò — không. Chưa xác nhận — Jeremy Arévalo.
- XI dự kiến 4-2-3-1 (khớp 5/11, công/thủ/tổng 0,93/0,87/0,9) — David Grilo, Jefferson Encada, Stefan Leković, Bernardo Schappo, Lucas Mincarelli Davin, Joan Jordán, Kevin Höög Jansson, Robinho, Lovro Zvonarek, Ianis Stoica, Rodrigo Dudok.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PT170 22:30 Santa Clara – Estrela da Amadora: Santa Clara mô phỏng 97đ (Lucas Soares vắng −2,6đ) • Estrela da Amadora mô phỏng 89đ (Abraham Marcus vắng −8,0đ, Max Scholze vắng −3,4đ)

**Trọng tài** Miguel Nogueira · 12 tháng, 36 trận · 4,78 vàng/trận so với TB giải 4,96 · 5 đỏ · 25,72 lỗi/trận · TRUNG BÌNH. Hệ số mục 24 ×1,00.

H2H 5 năm, 4 trận · Santa Clara 1T-2H-1B · TB 0,5 bàn · 8,8 góc · 4,5 thẻ · Cờ CẦU XỈU. Anti và máy cùng dùng 4 trận.

| Dòng | Cửa và mốc | Giá | Nguồn | XS mô hình (pm) | EV | Tier | R | H2H · cùng sân | Căn cứ và bước hạ |
|---|---|---:|---|---:|---:|---|---:|---|---|
| PT170 | Estrela da Amadora +0,5 FT | 1,893 | P1 | 53,11% | -0,34% | C | 0R | 3/4 (75%) · 1/2 (50%) | Mục 8 · EV < 2% |
| PT171 | Tài 2,5 bàn FT | 2,04 | P1 | 52,20% | +1,09% | C | 0R | 0/4 (0%) · 0/2 (0%) | Mục 8 · EV < 2% |
| PT172 | Tài 9,5 góc FT | 1,943 | P1 | 46,89% | -4,33% | C | 0R | 1/4 (25%) · 1/2 (50%) | Mục 8 · EV < 2% |
| PT173 | Xỉu 4,5 góc H1 | 1,806 | P1 | 60,61% | +1,35% | C | 0R | 2/4 (50%) · 1/2 (50%) | Mục 8 · EV < 2% |
| PT174 | Thẻ FT · BỎ | — | — | 53,31%* | — | C | — | 4/4 (100%) · 2/2 (100%) * | Mục 40(c) · BỎ vì thiếu giá, không RR |
| PT202 | Estrela da Amadora +1,5 góc FT | 1,971 | P1 | 68,31% | +15,83% | C+ | 0,6R | 2/4 (50%) · 1/2 (50%) | Mục 8 · B → C+ do lệch 11,1 điểm % > 8 |
| PT175 | BTTS Có | 1,855 | P2 | 55,03% | +0,91% | C | 0R | 0/4 (0%) · 0/2 (0%) | Mục 8 · EV < 2% |
| PT176 | Xỉu 5,5 góc Santa Clara | 1,87 | P2 | 60,17% | +0,65% | C | 0R | 2/4 (50%) · 1/2 (50%) | Mục 8 · EV < 2% |
| PT177 | Tài 3,5 góc Estrela da Amadora | 1,763 | P2 | 67,21% | +10,96% | C+ | 0,8R | 2/4 (50%) · 1/2 (50%) | Mục 8 · B → C+ do lệch 9,8 điểm % > 8 |
| PT178 | Santa Clara -0,25 H1 | 2,04 | P2 | 43,84% (44,06%) | -6,99% | C | 0R | 0/4 (0%) · 0/2 (0%) | Mục 8 · EV < 2% |
| PT179 | Xỉu 1 bàn H1 | 1,862 | P2 | 54,16% (52,80%) | -3,09% | C | 0R | 4/4 (100%) · 2/2 (100%) | Mục 8 · EV < 2% |

\* PT174 thiếu giá thẻ sau khi kiểm nguồn lúc 06:22:39 ngày 26/12. Máy để trống cửa, mốc, giá. XS và H2H chỉ tham chiếu Xỉu 5,5 thẻ.

C39.2 thiếu giá đối chứng ngoài Pinnacle cho góc từng đội.

## 23:30 · PL · Manchester United – Nottingham Forest

Forest +0,5 có mẫu co 64,8% so với HV 54,1%. Xỉu góc H1 được Ưu tiên 2 vì EV cách chấp góc chưa tới 2 điểm % (mục 9), dù H2H chỉ 0/8. Mục 27 ghi hai nguồn lệch ở cả hai đội nên chưa hạ, cần kiểm hàng thủ Forest khi có XI.

> CỜ ĂN MAY (ĐANG THỬ, không đổi tier) PL735 23:30 Manchester United (Nhà) – Nottingham F Nottingham Forest +0,5 • tier A: đội được chọn −0,2 bàn/trận so với mức sút trúng đích, đối thủ −0,9, lệch +0,6

> CỜ ODDS LẠ (ĐANG THỬ, không đổi tier) PL408 23:30 Manchester United (Nhà) – Nottingham F Nottingham Forest +1,5 góc FT • tier B: chấp góc cầm đội yếu, đội mạnh đá sân nhà

**Manchester United** · #20 (11 điểm) · Elo 1824 · 15 trận, 2T-4H-9B, bàn 19–37 · sân nhà 6 trận, 2T-2H-2B, bàn 11–15 · xG 1,74/2,16 · nghỉ 7 ngày, tiếp gặp Sunderland ngày 31/12.

- Chấn thương — Leny Yoro, Carlos Baleba, Manuel Ugarte, Benjamin Šeško. Treo giò — không. Chưa xác nhận — Lisandro Martínez, Matthijs de Ligt, Bryan Mbeumo.
- XI dự kiến 4-2-3-1 (khớp 6/11, công/thủ/tổng 1,02/0,94/0,99) — Senne Lammens, Noussair Mazraoui, Harry Maguire, Luke Shaw, Diogo Dalot, Andrey Santos, Kobbie Mainoo, Patrick Dorgu, Bruno Fernandes, Mason Mount, Marcus Rashford.

**Nottingham Forest** · #13 (18 điểm) · Elo 1803 · 15 trận, 4T-6H-5B, bàn 17–20 · sân khách 8 trận, 1T-4H-3B, bàn 9–14 · xG 1,73/1,41 · nghỉ 7,1 ngày, tiếp gặp Newcastle ngày 31/12 (nguy cơ xoay tua).

- Chấn thương — Nicolò Savona, James McAtee, Chris Wood. Treo giò — không. Chưa xác nhận — Nicolás Domínguez. Sẵn sàng — Murillo.
- XI dự kiến 3-4-2-1 (khớp 8/11, công/thủ/tổng 1,09/0,87/0,99) — Matz Sels, Jair Cunha, Nikola Milenković, Ousmane Diomande, Daniel Muñoz, Xaver Schlager, Ibrahim Sangaré, Luca Netz, Dan Ndoye, Morgan Gibbs-White, Liam Delap.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL735 23:30 Manchester United – Nottingham Forest: Manchester United mô phỏng 94đ (Bryan Mbeumo nghi ngờ −2,1đ, Leny Yoro vắng −3,6đ) • Nottingham Forest mô phỏng 97đ (James McAtee vắng −2,8đ)

**Trọng tài** Andy Madley · 12 tháng, 45 trận · 3,36 vàng/trận so với TB giải 3,89 · 5 đỏ · 22,96 lỗi/trận · NHẸ TAY. Hệ số mục 24 ×1,00.

H2H 5 năm, 10 trận · Manchester United 6T-1H-3B · TB 3,1 bàn · 11,0 góc · 3,6 thẻ · Cờ CẦU TÀI. Anti có 11 trận trong 5 năm, máy lấy 10. Cùng thiếu góc H1 ngày 26/01 và 02/02/2023 giờ VN.

| Dòng | Cửa và mốc | Giá | Nguồn | XS mô hình (pm) | EV | Tier | R | H2H · cùng sân | Căn cứ và bước hạ |
|---|---|---:|---|---:|---:|---|---:|---|---|
| PL735 | Nottingham Forest +0,5 FT | 1,847 | P1 | 63,64% | +12,18% | **A** | 2,2R | 4/10 (40%) · 1/4 (25%) | Mục 8 · đạt A · Ưu tiên 1 |
| PL736 | Tài 3 bàn FT | 2,03 | P1 | 56,23% (56,39%) | +5,19% | **B** | 0,8R | 4/8 (50%) · 3/4 (75%) | Mục 8 · đạt B · dự phòng |
| PL737 | Xỉu 10 góc FT | 1,826 | P1 | 62,78% (62,28%) | +4,74% | C | 0R | 3/9 (33%) · 2/4 (50%) | Mục 40(a) · Xỉu góc FT C+ → C |
| PL738 | Xỉu 4,5 góc H1 | 1,885 | P1 | 61,08% | +5,43% | **B** | 0,9R | 0/8 (0%) · 0/3 (0%) | Mục 8 · đạt B · Ưu tiên 2 |
| PL739 | Xỉu 4 thẻ FT | 1,99 | P1 | 57,08% (57,04%) | +0,40% | C | 0R | 6/8 (75%) · 3/4 (75%) | Mục 5 · T1 đạt (+9 điểm %), T3 khóa A/B. 40(b) Xỉu thẻ C+ → C |
| PL408 | Nottingham Forest +1,5 góc FT | 1,885 | P1 | 60,57% | +6,35% | **B** | 0,5R | 5/10 (50%) · 1/4 (25%) | Mục 8 · đạt B · dự phòng |
| PL740 | BTTS Có | 1,535 | P2 | 67,67% | +0,92% | C | 0R | 5/10 (50%) · 3/4 (75%) | Mục 8 · EV < 2% |
| PL741 | Xỉu 5,5 góc Manchester United | 1,901 | P2 | 61,76% | +1,45% | C | 0R | 6/10 (60%) · 2/4 (50%) | Mục 8 · EV < 2% |
| PL742 | Xỉu 3,5 góc Nottingham Forest | 2,14 | P2 | 49,26% | +0,58% | C | 0R | 4/10 (40%) · 3/4 (75%) | Mục 8 · EV < 2% |
| PL743 | Nottingham Forest +0,25 H1 | 1,781 | P2 | 61,61% (60,50%) | +4,27% | C | 0,2R | 4/10 (40%) · 2/4 (50%) | Mục 8 · mẫu co 58,78% < HV 56,15% + 3 điểm % |
| PL744 | Tài 1,25 bàn H1 | 2,02 | P2 | 54,44% (54,52%) | +0,27% | C | 0R | 3/10 (30%) · 2/4 (50%) | Mục 8 · EV < 2% |

C39.2 thiếu giá đối chứng ngoài Pinnacle cho cả 5 kèo mở rộng.

## R ĐỀ XUẤT 46 · C+ và C trên 0R

| Trận | C+ | C |
|---|---|---|
| Hull City – Liverpool | Hull City +1,25 @1,87 • 0,8R<br>Tài 5 góc H1 @1,962 • 0,8R<br>Hull City +0,5 H1 @1,952 • 0,8R | Xỉu 3,25 bàn @1,87 • 0,1R |
| Newcastle United – Manchester City | Xỉu 5,5 góc Manchester City @1,763 • 0,8R<br>Tài 5 thẻ @1,885 • 0,4R | Newcastle United +0,5 góc FT @1,935 • 0,1R |
| Coventry City – Chelsea | Không có | Coventry City +0,25 H1 @2,1 • 0,2R<br>Coventry City +1,5 góc FT @1,962 • 0,1R<br>Xỉu 4,5 góc H1 @1,962 • 0,1R<br>Xỉu 5,5 góc Chelsea @1,935 • 0,1R |
| Santa Clara – Estrela da Amadora | Tài 3,5 góc Estrela da Amadora @1,763 • 0,8R<br>Estrela da Amadora +1,5 góc FT @1,971 • 0,6R | Không có |
| Manchester United – Nottingham Forest | Không có | Nottingham Forest +0,25 H1 @1,781 • 0,2R |

Tổng theo hồ sơ gồm A 2,2R, B 4,9R, C+ 5R và C 0,9R. Trong đó thẻ 0,4R tính riêng. R là vốn tính RR của lượt phân tích, chưa chứng minh lợi nhuận.

Hồ sơ trong `results/` gồm [biên bản cổng](bien_ban_27-12.json), [log](chay_27-12.log), [kế hoạch](ke_hoach_ghi_27-12.json), [engine](engine_27-12.json), [sheet_engine](sheet_engine_27-12.json) và [bản mô phỏng](audit_27-12/mo_phong.json).
