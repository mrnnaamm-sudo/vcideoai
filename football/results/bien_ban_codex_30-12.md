# Phân tích trước trận ngày 30/12/2026 · Giờ Việt Nam

**Cổng ĐẠT · 0 lỗi · 5.315 ô kế hoạch · 5 trận · 55 kèo.** PL có 33 dòng, PT có 22 dòng. Đã đọc toàn văn A1 và chạy `a1_sync.py` với `results/a1_meta.json`, đồng bộ mã **643d1567c1c1**. Claude đã kiểm 354 ca đạt. Phiên Codex dùng GPT-6, chưa xác minh được mã biến thể gpt-6.3-astra.

- Hai gói Anti qua C33. Đã áp kế hoạch lên bản sao `doc_lai_30-12.json`. Audit đủ kèo, trọng tài, phong độ, hiển thị đạt 0 lỗi trên 55 dòng. Kiểm đủ đạt 0 lỗi. Không ghi hay nghiệm thu hiển thị trực tiếp trên Google Sheet.
- Kiểm lệch thị trường đúng A1 trên 50 kèo có giá hai cửa. Ba kèo bị giới hạn ở mục 8, bốn kèo giữ A/B. Tổng cộng **1 A, 3 B, 5 C+, 46 C**. Cả 5 kèo thẻ thuộc C, **BỎ theo 40(c)** vì Pinnacle chưa mở và Anti không có giá thay thế đủ hai cửa. Không tính RR.
- C39.2 cảnh báo 24/25 kèo mở rộng thiếu giá web đối chiếu. Riêng BTTS Benfica có thêm bet365. Ở 50 kèo có giá, mốc và giá hai cửa Pinnacle trong gói đều khớp máy. Mục 16(c1)(d) còn thiếu giá đối chứng hoặc chuỗi giá theo thời gian. API FotMob trả 403, máy dùng trang công khai.

## Kèo chính và Ưu tiên sơ bộ

| Trận | Ưu tiên 1 | Ưu tiên 2 | A/B khác |
|---|---|---|---|
| Hull City – Leeds United | A · Hull City +0,5 FT @2,03 · 1,8R | — | — |
| Tottenham Hotspur – Brighton & Hove Albion | B · Xỉu 1 bàn H1 @2,15 · 1,2R | B · Xỉu 2,75 bàn FT @1,855 · 1,4R | B · Xỉu 4,5 góc Brighton & Hove Albion @1,877 · 1,1R |
| Everton – Manchester City | KHÔNG VÀO | — | — |
| Casa Pia AC – Famalicão | KHÔNG VÀO | — | — |
| Benfica – Sporting CP | KHÔNG VÀO | — | — |

> CỜ ĂN MAY (ĐANG THỬ, không đổi tier) PL755 02:30 Hull City (Nhà) – Leeds United (Khách) Hull City +0,5 • tier A: đội được chọn +1,2 bàn/trận so với mức sút trúng đích, đối thủ +0,5, lệch +0,7

**CỜ ODDS LẠ (ĐANG THỬ)** không có. Cảnh báo bất thường mục 16(e) của BTTS Không ở Tottenham thuộc quy tắc riêng, đã giới hạn kèo ở C.

**Shadow 36 (ĐANG THỬ)** gồm Everton +0,75 FT @2,03 và Everton +1,5 góc FT @1,943. Cả hai từ B xuống C+, không có vốn riêng cho Shadow. R ở bảng dưới thuộc hồ sơ kèo chính theo mục 46.

## R ĐỀ XUẤT 46

Vốn A/B là 5,5R, C+ là 2,4R và C là 0,4R, cộng 8,3R. Bảng sau chỉ liệt kê C+/C trên 0R. Đây là số máy dùng để tính RR trước trận.

| Trận | C+ | C |
|---|---|---|
| Hull City – Leeds United | — | Xỉu 5,5 góc Leeds United @1,80 · 0,1R |
| Tottenham Hotspur – Brighton & Hove Albion | Xỉu 4,5 góc H1 @1,98 · 0,3R | Tottenham Hotspur -0,5 góc FT @1,813 · 0,1R |
| Everton – Manchester City | Everton +0,75 FT @2,03 · 0,6R<br>Everton +1,5 góc FT @1,943 · 0,5R<br>Xỉu 5,5 góc Manchester City @2,00 · 0,8R | Everton +0,25 H1 @2,10 · 0,1R |
| Casa Pia AC – Famalicão | — | — |
| Benfica – Sporting CP | Sporting CP +2 góc FT @1,935 · 0,2R | Sporting CP +0,75 FT @2,00 · 0,1R |

## Chi tiết 11 thị trường mỗi trận

Giá chụp **27/12/2026**. **G** là Pinnacle trong gói Anti trước trận, **P** là Pinnacle Arcadia guest do máy lấy. XS là xác suất mô hình, EV dùng xác suất đã phối hợp. H2H mục 31 ghi số lần có lãi tương đương trên mẫu tính được, theo thứ tự toàn mẫu và cùng sân. Cờ H2H chỉ để tham khảo. Dòng thẻ chỉ có XS và H2H theo mốc tham chiếu, không có cửa hay mốc giao dịch.

Cả 10 đội đủ 15 trận có xG mỗi đội. Thành tích theo thứ tự thắng–hòa–bại, bàn ghi–lọt. XI dự kiến PL lấy từ FotMob, PT từ bản tin Anti đã đối chiếu. Chưa công bố XI chính thức. Máy không ghi nhận án treo giò ở 10 đội. Tên và hồ sơ trọng tài 12 tháng khớp cả 5 trận. Giữ số máy ở các chỗ lệch Anti bên dưới.

### PL · 02:30 · Hull City – Leeds United

Hull bất bại 8 trận sân nhà trong mẫu. Hai nguồn đội hình lệch ở cả hai đội theo mục 27, chưa hạ tier. Leeds dồn ép tạo góc, hai đội đá cánh và tạt nhiều.

- **Hull City** · 15 trận · 4T-7H-4B, bàn 20–17 · sân nhà 8 trận, 2T-6H-0B, bàn 11–7. Lewie Coyle, Matt Targett, Eliot Matazo, Elliot Stroud, Hidemasa Morita, Tim Iroegbunam, Oli McBurnie vắng do chấn thương. Ryan Giles chưa xác nhận khả năng ra sân.
  - XI dự kiến 4-3-3, khớp mô phỏng 10/11 — Konstantinos Tzolakis, Brooke Norton-Cuffy, Semi Ajayi, John Egan, Nobel Mendy, Matt Crooks, Lucas Gourna-Douath, Regan Slater, Mohamed Belloumi, Ilyas Ansah, Sorba Thomas.
- **Leeds United** · 15 trận · 6T-5H-4B, bàn 20–13 · sân khách 8 trận, 1T-3H-4B, bàn 6–10. Brenden Aaronson, Mateo Joseph vắng do chấn thương. Anton Stach, Gabriel Gudmundsson, Jean-Mattéo Bahoya chưa xác nhận khả năng ra sân. Ethan Ampadu sẵn sàng.
  - XI dự kiến 3-4-2-1, khớp mô phỏng 8/11 — James Trafford, James Justin, Nico Elvedi, Tarik Muharemović, Jayden Bogle, Ilia Gruev, Ao Tanaka, Melvin Bard, Sean Longstaff, Harry Wilson, Dominic Calvert-Lewin.
- ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL755 02:30 Hull City – Leeds United: Hull City mô phỏng 96đ (Oli McBurnie vắng −4,4đ) • Leeds United mô phỏng 98đ (Gabriel Gudmundsson nghi ngờ −1,0đ, Anton Stach nghi ngờ −0,6đ)
- **Trọng tài** Thomas Bramall · 39 trận · 3,69 vàng/trận so với giải 3,89 · 6 đỏ · 20,82 lỗi/trận · TRUNG BÌNH.
- H2H 5 năm · 4 trận • Hull City 0T-2H-2B • TB 3,0 bàn • 11,2 góc • 3,8 thẻ • Cờ KHẮC TINH, XEN KẼ TÀI/XỈU.
- **Anti → máy** · xG Hull City gặp Liverpool 27/12/2026 ghi/lọt 1,32–2,63 → 1,56–2,91 · H2H khớp.

| Dòng | Cửa và mốc | Giá | Nguồn và giờ | XS | EV | Tier | R 46 | H2H · cùng sân | Lý do hoặc bước hạ |
|---|---|---:|---|---:|---:|:---:|---:|---|---|
| PL755 | Hull City +0,5 FT | 2,03 | G 06:53:08 | 59,57% | +12,02% | A | 1,8R | 2/4 (50%) · 2/2 (100%) | Ưu tiên 1 |
| PL756 | Xỉu 2,25 bàn FT | 2,00 | G 06:53:08 | 48,42% | -5,64% | C | 0R | 1,5/4 (38%) · 1/2 (50%) | EV < 2% |
| PL757 | Tài 9,5 góc FT | 1,82 | G 06:53:08 | 48,54% | -3,15% | C | 0R | 3/4 (75%) · 2/2 (100%) | EV < 2% |
| PL758 | Tài 4,5 góc H1 | 1,935 | G 06:53:08 | 50,42% | -4,19% | C | 0R | 2/4 (50%) · 1/2 (50%) | EV < 2% |
| PL759 | Thẻ FT · BỎ | — | Kiểm 07:06:12 | 50,24% | — | C | — | 2/4 (50%) · 1/2 (50%) | 40(c) thiếu giá. Tham chiếu Tài 3,5 |
| PL410 | Hull City +1 góc FT | 1,99 | G 06:53:08 | 55,10% | +3,36% | C | 0R | 0/1 (0%) · 0/1 (0%) | C từ mục 8, mẫu co chỉ hơn hòa vốn 1,8 điểm. 30(c) phản bác, làm tròn 0R |
| PL760 | BTTS Có | 1,952 | P 07:06:12 | 50,34% | -2,75% | C | 0R | 2/4 (50%) · 1/2 (50%) | EV < 2% |
| PL761 | Xỉu 4,5 góc Hull City | 1,637 | P 07:06:12 | 53,49% | -6,12% | C | 0R | 1/4 (25%) · 0/2 (0%) | EV < 2% |
| PL762 | Xỉu 5,5 góc Leeds United | 1,80 | P 07:06:12 | 58,79% | +3,17% | C | 0,1R | 1/4 (25%) · 0/2 (0%) | Mẫu co chỉ hơn hòa vốn 2,3 điểm |
| PL763 | Hull City +0,25 H1 | 1,787 | P 07:06:12 | 58,65% | -0,77% | C | 0R | 2,5/4 (62%) · 1,5/2 (75%) | EV < 2% |
| PL764 | Tài 1 bàn H1 | 2,02 | P 07:06:12 | 48,37% | -4,12% | C | 0R | 1/3 (33%) · 0/1 (0%) | EV < 2% |

### PL · 02:30 · Tottenham Hotspur – Brighton & Hove Albion

Hai đội có nguy cơ xoay tua. Mục 27 ghi hai nguồn lệch ở Tottenham. Hai ưu tiên cùng theo hướng ít bàn, trong khi H2H có cờ CẦU TÀI.

- **Tottenham Hotspur** · 15 trận · 6T-5H-4B, bàn 18–12 · sân nhà 8 trận, 4T-3H-1B, bàn 12–6. Tosin Adarabioyo, Xavi Simons, Mykhaylo Mudryk, Sávio, Wilson Odobert vắng do chấn thương.
  - XI dự kiến 4-2-3-1, khớp mô phỏng 9/11 — Antonín Kinský, Pedro Porro, Jan Paul van Hecke, Micky van de Ven, Destiny Udogie, Sandro Tonali, Mateus Fernandes, Mohammed Kudus, James Maddison, Lucá Williams-Barnett, Dominic Solanke.
- **Brighton & Hove Albion** · 15 trận · 9T-3H-3B, bàn 29–7 · sân khách 8 trận, 4T-2H-2B, bàn 12–4. Lewis Dunk, Malick Junior Yalcouyé, Evan Ferguson, Kaoru Mitoma, Zadok Yohanna vắng do chấn thương. Stefanos Tzimas chưa xác nhận khả năng ra sân.
  - XI dự kiến 4-2-3-1, khớp mô phỏng 10/11 — Bart Verbruggen, Ferdi Kadıoğlu, Luka Vušković, Pascal Struijk, Olivier Boscagli, Chema Andrés, Pascal Groß, Diego Gómez, Jack Hinshelwood, Maxim De Cuyper, Charalampos Kostoulas.
- ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL765 02:30 Tottenham Hotspur – Brighton & Hove Albion: Tottenham Hotspur mô phỏng 100đ • Brighton & Hove Albion mô phỏng 100đ
- **Trọng tài** Jarred Gillett · 45 trận · 3,89 vàng/trận so với giải 3,89 · 1 đỏ · 21,24 lỗi/trận · TRUNG BÌNH.
- H2H 5 năm · 10 trận • Tottenham Hotspur 4T-2H-4B • TB 3,4 bàn • 11,1 góc • 4,2 thẻ • Cờ KHẮC TINH, CẦU TÀI.
- **Anti → máy** · phong độ khớp · H2H Anti thiếu tổng góc H1, máy có 6 góc ngày 08/10/2022, 6 góc ngày 16/04/2022 · máy lấy 10 trận mới nhất trong 11 trận 5 năm.

| Dòng | Cửa và mốc | Giá | Nguồn và giờ | XS | EV | Tier | R 46 | H2H · cùng sân | Lý do hoặc bước hạ |
|---|---|---:|---|---:|---:|:---:|---:|---|---|
| PL765 | Brighton & Hove Albion 0 FT | 1,82 | G 06:53:08 | 54,51% | +0,17% | C | 0R | 4/8 (50%) · 2/4 (50%) | EV < 2% |
| PL766 | Xỉu 2,75 bàn FT | 1,855 | G 06:53:08 | 60,45% | +7,84% | B | 1,4R | 3/10 (30%) · 1/5 (20%) | Ưu tiên 2 |
| PL767 | Xỉu 10 góc FT | 2,00 | G 06:53:08 | 52,30% | -2,95% | C | 0R | 3/9 (33%) · 1/4 (25%) | EV < 2%, Xỉu góc FT tối đa C theo 40(a) |
| PL768 | Xỉu 4,5 góc H1 | 1,98 | G 06:53:08 | 54,83% | +4,43% | C+ | 0,3R | 1/9 (11%) · 0/5 (0%) | C+ từ mục 8 |
| PL769 | Thẻ FT · BỎ | — | Kiểm 07:06:12 | 60,29% | — | C | — | 7/10 (70%) · 3/5 (60%) | 40(c) thiếu giá. Tham chiếu Xỉu 4,5 |
| PL411 | Tottenham Hotspur -0,5 góc FT | 1,813 | G 06:53:08 | 64,08% | +4,47% | C | 0,1R | 4/10 (40%) · 2/5 (40%) | Mẫu co dưới hòa vốn |
| PL770 | BTTS Không | 2,34 | P 07:06:12 | 49,95% | +15,79% | C | 0R | 3/10 (30%) · 1/5 (20%) | B → C+ theo 8 (lệch 8,9 điểm). 16(e) tối đa C vì mẫu 73% mà giá 2,34 |
| PL771 | Xỉu 5,5 góc Tottenham Hotspur | 1,794 | P 07:06:12 | 50,51% | -3,46% | C | 0R | 5/10 (50%) · 3/5 (60%) | EV < 2% |
| PL772 | Xỉu 4,5 góc Brighton & Hove Albion | 1,877 | P 07:06:12 | 60,21% | +6,72% | B | 1,1R | 3/10 (30%) · 1/5 (20%) | Đạt B, ngoài hai suất ưu tiên |
| PL773 | Brighton & Hove Albion 0 H1 | 1,806 | P 07:06:12 | 52,59% | -1,83% | C | 0R | 3/7 (43%) · 1/2 (50%) | EV < 2% |
| PL774 | Xỉu 1 bàn H1 | 2,15 | P 07:06:12 | 54,79% | +9,33% | B | 1,2R | 1/6 (17%) · 1/3 (33%) | Ưu tiên 1 |

### PL · 03:15 · Everton – Manchester City

Hai đội có nguy cơ xoay tua. Mục 27 trung tính. Ba kèo từ B xuống C+, chỉ hai kèo Everton thuộc Shadow (ĐANG THỬ).

- **Everton** · 15 trận · 3T-5H-7B, bàn 15–24 · sân nhà 7 trận, 2T-3H-2B, bàn 9–10. Christian Nørgaard vắng do chấn thương. James Garner sẵn sàng.
  - XI dự kiến 4-2-3-1, khớp mô phỏng 9/11 — Jordan Pickford, Merlin Röhl, James Tarkowski, Jarrad Branthwaite, Vitaliy Mykolenko, Harrison Armstrong, Hayden Hackney, Tyler Dibling, Kiernan Dewsbury-Hall, Jack Grealish, Thierno Barry.
- **Manchester City** · 15 trận · 6T-5H-4B, bàn 29–24 · sân khách 7 trận, 2T-2H-3B, bàn 11–13. Mateo Kovačić vắng do chấn thương.
  - XI dự kiến 4-2-3-1, khớp mô phỏng 10/11 — Gianluigi Donnarumma, Abdukodir Khusanov, Rúben Dias, Marc Guéhi, Joško Gvardiol, Enzo Fernández, Elliot Anderson, Iliman Ndiaye, Rayan Cherki, Jérémy Doku, Erling Haaland.
- ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL775 03:15 Everton – Manchester City: Everton mô phỏng 100đ • Manchester City mô phỏng 100đ
- **Trọng tài** Chris Kavanagh · 55 trận · 4,15 vàng/trận so với giải 3,89 · 5 đỏ · 22,71 lỗi/trận · TRUNG BÌNH.
- H2H 5 năm · 9 trận • Everton 0T-3H-6B • TB 2,7 bàn • 10,9 góc • 4,1 thẻ • Cờ KHẮC TINH.
- **Anti → máy** · xG Everton gặp Sunderland 26/12/2026 ghi/lọt 1,56–1 → 1,41–1,04 · H2H Anti thiếu tổng góc H1, máy có 3 góc ngày 31/12/2022, 3 góc ngày 27/02/2022.

| Dòng | Cửa và mốc | Giá | Nguồn và giờ | XS | EV | Tier | R 46 | H2H · cùng sân | Lý do hoặc bước hạ |
|---|---|---:|---|---:|---:|:---:|---:|---|---|
| PL775 | Everton +0,75 FT | 2,03 | G 06:53:08 | 58,51% | +8,04% | C+ | 0,6R | 3/9 (33%) · 1/5 (20%) | B → C+ theo 14(8b), 5 trận mỗi đội chỉ đạt 4/10 |
| PL776 | Tài 3 bàn FT | 2,02 | G 06:53:08 | 46,85% | -3,27% | C | 0R | 2/8 (25%) · 2/4 (50%) | EV < 2% |
| PL777 | Tài 10 góc FT | 1,84 | G 06:53:08 | 49,27% | -4,28% | C | 0R | 5/9 (56%) · 3/5 (60%) | EV < 2% |
| PL778 | Tài 4,5 góc H1 | 1,806 | G 06:53:08 | 54,05% | -3,39% | C | 0R | 6/9 (67%) · 3/5 (60%) | EV < 2% |
| PL779 | Thẻ FT · BỎ | — | Kiểm 07:06:12 | 53,78% | — | C | — | 4/9 (44%) · 2/5 (40%) | 40(c) thiếu giá. Tham chiếu Xỉu 4,5 |
| PL412 | Everton +1,5 góc FT | 1,943 | G 06:53:08 | 68,12% | +13,04% | C+ | 0,5R | 2/9 (22%) · 2/5 (40%) | B → C+ theo 8, lệch 9,4 điểm |
| PL780 | BTTS Có | 1,649 | P 07:06:12 | 59,73% | -0,87% | C | 0R | 4/9 (44%) · 2/5 (40%) | EV < 2% |
| PL781 | Tài 4,5 góc Everton | 2,17 | P 07:06:12 | 52,11% | -0,27% | C | 0R | 3/9 (33%) · 2/5 (40%) | EV < 2% |
| PL782 | Xỉu 5,5 góc Manchester City | 2,00 | P 07:06:12 | 59,82% | +11,38% | C+ | 0,8R | 2/9 (22%) · 2/5 (40%) | B → C+ theo 8, lệch 8,6 điểm |
| PL783 | Everton +0,25 H1 | 2,10 | P 07:06:12 | 56,04% | +3,19% | C | 0,1R | 3,5/9 (39%) · 2/5 (40%) | Mẫu co dưới hòa vốn |
| PL784 | Xỉu 1,25 bàn H1 | 1,80 | P 07:06:12 | 60,22% | -0,78% | C | 0R | 5,5/9 (61%) · 3/5 (60%) | EV < 2% |

### PT · 01:45 · Casa Pia AC – Famalicão

**Thiếu nguồn mục 7** về chấn thương và nghi ngờ của Casa Pia. Mục 0(l) giới hạn cả trận ở C, 0R. Các kèo có giá đã là C từ công thức.

- **Casa Pia AC** · 15 trận · 2T-5H-8B, bàn 10–25 · sân nhà 7 trận, 0T-1H-6B, bàn 2–17. Thiếu xác nhận về chấn thương và nghi ngờ.
  - XI dự kiến 4-2-3-1, khớp mô phỏng 10/11 — Patrick Sequeira, André Geraldes, Khaly, David Sousa, Pedro Silva Rosas, Selvi Clua, Lawrence Ofori, Jérémy Livolant, João Rego, Mohamed El Boukammiri, Cassiano.
- **Famalicão** · 15 trận · 4T-5H-6B, bàn 23–25 · sân khách 8 trận, 2T-3H-3B, bàn 13–13. Finn van Breemen vắng do chấn thương. Leny Meyer, Pato Salas chưa xác nhận khả năng ra sân. Mathias De Amorim, Óscar Aranda sẵn sàng.
  - XI dự kiến 4-2-3-1, khớp mô phỏng 10/11 — Lazar Carević, Rodrigo Pinheiro, Víctor Rofino, Léo Realpe, Pedro Bondo, Tommie van de Looi, Mathias De Amorim, Gil Dias, Pedro Santos, Óscar Aranda, Georgios Koutsias.
- ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PT260 01:45 Casa Pia AC – Famalicão: Casa Pia AC mô phỏng 100đ (thiếu tin lực lượng) • Famalicão mô phỏng 99đ (Finn van Breemen vắng −1,2đ)
- **Trọng tài** Luís Godinho · 36 trận · 4,83 vàng/trận so với giải 4,96 · 5 đỏ · 27,78 lỗi/trận · TRUNG BÌNH.
- H2H 5 năm · 8 trận • Casa Pia AC 2T-2H-4B • TB 2,0 bàn • 11,0 góc • 5,6 thẻ • Cờ KHẮC TINH, CẦU XỈU.
- **Anti → máy** · phong độ khớp · H2H Anti thiếu tổng góc H1, máy có 4 góc ngày 14/03/2023.

| Dòng | Cửa và mốc | Giá | Nguồn và giờ | XS | EV | Tier | R 46 | H2H · cùng sân | Lý do hoặc bước hạ |
|---|---|---:|---|---:|---:|:---:|---:|---|---|
| PT260 | Famalicão -0,25 FT | 2,05 | G 07:00:43 | 51,85% | -2,01% | C | 0R | 4/8 (50%) · 1/4 (25%) | EV < 2% |
| PT261 | Tài 2,25 bàn FT | 1,82 | G 07:00:43 | 58,22% | -1,26% | C | 0R | 2/8 (25%) · 0/4 (0%) | EV < 2% |
| PT262 | Tài 9,5 góc FT | 1,813 | G 07:00:43 | 48,60% | -3,89% | C | 0R | 4/8 (50%) · 2/4 (50%) | EV < 2% |
| PT263 | Xỉu 4,5 góc H1 | 1,833 | G 07:00:43 | 52,79% | -5,19% | C | 0R | 5/8 (62%) · 2/4 (50%) | EV < 2% |
| PT264 | Thẻ FT · BỎ | — | Kiểm 07:06:13 | 61,13% | — | C | — | 4/8 (50%) · 3/4 (75%) | 40(c) thiếu giá. Tham chiếu Xỉu 5,5 |
| PT206 | Famalicão -0,5 góc FT | 1,847 | G 07:00:43 | 53,88% | -2,16% | C | 0R | 2/8 (25%) · 1/4 (25%) | EV < 2% |
| PT265 | BTTS Có | 1,855 | P 07:06:13 | 55,29% | -1,27% | C | 0R | 4/8 (50%) · 2/4 (50%) | EV < 2% |
| PT266 | Xỉu 4,5 góc Casa Pia AC | 1,806 | P 07:06:13 | 54,66% | -3,52% | C | 0R | 1/8 (12%) · 0/4 (0%) | EV < 2% |
| PT267 | Tài 4,5 góc Famalicão | 1,676 | P 07:06:13 | 58,87% | -3,16% | C | 0R | 3/8 (38%) · 1/4 (25%) | EV < 2% |
| PT268 | Famalicão 0 H1 | 1,735 | P 07:06:13 | 54,91% | -1,43% | C | 0R | 4/4 (100%) · 1/1 (100%) | EV < 2% |
| PT269 | Tài 1 bàn H1 | 1,971 | P 07:06:13 | 51,77% | -0,76% | C | 0R | 2/4 (50%) · 1/3 (33%) | EV < 2% |

### PT · 03:45 · Benfica – Sporting CP

Derby, hệ số thẻ 1,15. Mục 27 ghi hai nguồn lệch ở Sporting, chưa hạ tier. Trọng tài chặt tay, ngược hướng Xỉu thẻ tham chiếu 0,71 vàng/trận.

- **Benfica** · 15 trận · 13T-0H-2B, bàn 44–18 · sân nhà 7 trận, 7T-0H-0B, bàn 23–5. Leandro Barreiro, Jhon Durán, Rafa Silva chưa xác nhận khả năng ra sân. Tomás Araújo sẵn sàng.
  - XI dự kiến 4-2-3-1, khớp mô phỏng 9/11 — Anatoliy Trubin, Alexander Bah, Tomás Araújo, Clément Lenglet, Samuel Dahl, Fredrik Aursnes, João Palhinha, Andreas Schjelderup, Claudio Echeverri, Gianluca Prestianni, Vangelis Pavlidis.
- **Sporting CP** · 15 trận · 8T-4H-3B, bàn 27–16 · sân khách 8 trận, 5T-2H-1B, bàn 13–4. Nuno Santos vắng do chấn thương. Maxi Araújo, Luis Suárez sẵn sàng.
  - XI dự kiến 4-2-3-1, khớp mô phỏng 7/11 — Kaique Pereira, Iván Fresneda, Eduardo Felicíssimo, Gonçalo Inácio, Salvador Blopa, Sergi Altimira, Silas Andersen, Luís Guilherme, Rodrigo Zalazar, Flávio Gonçalves, Luis Suárez.
- ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PT270 03:45 Benfica – Sporting CP: Benfica mô phỏng 100đ • Sporting CP mô phỏng 100đ
- **Trọng tài** Fábio Veríssimo · 30 trận · 5,67 vàng/trận so với giải 4,96 · 2 đỏ · 26,80 lỗi/trận · CHẶT TAY.
- H2H 5 năm · 10 trận • Benfica 2T-5H-3B • TB 2,3 bàn • 11,1 góc (8/10 trận) • 7,0 thẻ (6/10 trận) • Cờ KHẮC TINH, DỚP SÂN NHÀ, ĐÁ TỆ KHI GẶP, CẦU XỈU.
- **Anti → máy** · phong độ khớp · H2H ngày 25/05/2025 và 12/01/2025, Anti có góc 7–8 và 10–7, thẻ quy đổi 6 và 2. Ngày 03/04 và 01/03/2024, Anti có 5 thẻ mỗi trận. Máy thiếu số tương ứng trong thời gian chính thức nên loại riêng các chỉ tiêu đó. Trận 25/05/2025 dùng 1–1 sau 90 phút, Anti ghi 1–3 sau hiệp phụ · máy lấy 10 trận mới nhất trong 15 trận 5 năm.

| Dòng | Cửa và mốc | Giá | Nguồn và giờ | XS | EV | Tier | R 46 | H2H · cùng sân | Lý do hoặc bước hạ |
|---|---|---:|---|---:|---:|:---:|---:|---|---|
| PT270 | Sporting CP +0,75 FT | 2,00 | G 07:00:43 | 56,85% | +2,87% | C | 0,1R | 8/10 (80%) · 4/4 (100%) | Mẫu co dưới hòa vốn |
| PT271 | Tài 3,25 bàn FT | 1,98 | G 07:00:43 | 46,18% | -2,38% | C | 0R | 1/10 (10%) · 1/4 (25%) | EV < 2% |
| PT272 | Xỉu 9,5 góc FT | 1,962 | G 07:00:43 | 52,81% | -2,87% | C | 0R | 3/8 (38%) · 2/3 (67%) | EV < 2%, Xỉu góc FT tối đa C theo 40(a) |
| PT273 | Xỉu 4,5 góc H1 | 1,833 | G 07:00:43 | 54,98% | -4,50% | C | 0R | 1/6 (17%) · 1/2 (50%) | EV < 2% |
| PT274 | Thẻ FT · BỎ | — | Kiểm 07:06:13 | 50,33% | — | C | — | 2/6 (33%) · 0/2 (0%) | 40(c) thiếu giá. Tham chiếu Xỉu 5,5 |
| PT207 | Sporting CP +2 góc FT | 1,935 | G 07:00:43 | 56,29% | +3,86% | C+ | 0,2R | 2/8 (25%) · 1/3 (33%) | C+ từ mục 8 |
| PT275 | BTTS Không | 2,61 | P 07:06:13 | 36,76% | -2,61% | C | 0R | 2/10 (20%) · 0/4 (0%) | EV < 2% |
| PT276 | Xỉu 5,5 góc Benfica | 1,99 | P 07:06:13 | 53,79% | -0,03% | C | 0R | 2/8 (25%) · 1/3 (33%) | EV < 2% |
| PT277 | Tài 3,5 góc Sporting CP | 1,87 | P 07:06:13 | 54,72% | +1,51% | C | 0R | 5/8 (62%) · 1/3 (33%) | EV < 2% |
| PT278 | Sporting CP +0,25 H1 | 2,09 | P 07:06:13 | 54,91% | -0,01% | C | 0R | 6/10 (60%) · 2,5/4 (62%) | EV < 2% |
| PT279 | Xỉu 1,25 bàn H1 | 1,99 | P 07:06:13 | 57,11% | +0,96% | C | 0R | 5/10 (50%) · 2,5/4 (62%) | EV < 2% |

**Hồ sơ** · `bien_ban_30-12.json`, `chay_30-12.log`, `ke_hoach_ghi_30-12.json`, `engine_30-12.json`, `sheet_engine_30-12.json` trong `results/`. Không có lỗi chặn. Chưa chốt T−20.
