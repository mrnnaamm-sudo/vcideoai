# Biên bản Codex · Ngoại hạng Anh · 26/12/2026
Phân tích trước trận lúc 06:00 ngày 25/12/2026 (giờ Việt Nam). **5 trận · 55 kèo · 4 B · 5 C+ · 46 C · không có A.** XI chính thức chưa công bố. Chưa chốt T−20.

## Kết quả kiểm tra
- Đã đọc toàn văn A1 mục 0–46. Mã `8a684d05ea3d` đồng bộ bộ máy và metadata 9 tab qua `a1_sync.py`. Không chạy riêng lại 354 ca đã đạt theo 01. Phiên Codex dùng GPT-6, không xác minh được định danh bản triển khai chi tiết.
- **Cổng ĐẠT 0 lỗi · 5.315 ô.** Audit trên bản mô phỏng áp kế hoạch vào `doc_lai.json` đạt 0 lỗi, đủ 55 kèo, 160 dòng phong độ gồm 10 dòng TB, 5 trọng tài và khung hiển thị. Không ghi Google Sheet.
- `kiem_lech_tt.py` xác nhận đúng 50 kèo ngoài thẻ, 4 B giữ nguyên, 2 B xuống C+ do lệch thị trường (PL401, PL692). Năm kèo thẻ xét riêng. BỎ vì thiếu giá mục 40(c) **0/55**.
- CỜ ODDS LẠ và CỜ ĂN MAY (ĐANG THỬ) đều không phát sinh. ĐIỂM ĐỘI HÌNH và Shadow (ĐANG THỬ) chỉ để theo dõi. Không đổi tier, R hay Ưu tiên.

## Cách đọc
Giá Pinnacle hai cửa đều khớp gói `PL_truoc_0550.json` thu lúc 05:52:34 ngày 25/12. **P1** qua Anti lúc **05:50:53** cho 6 thị trường chính. **P2** từ Arcadia guest lúc **06:00:27** cho 5 kèo mở rộng. C39.2 cảnh báo thiếu nguồn web ngoài Pinnacle để đối chứng cả 25 kèo mở rộng. FotMob công khai cung cấp XI dự kiến, phong độ và trọng tài. Mục 16(c1,d) còn chờ đối chứng giá, mục 14(1) chờ lần giá tiếp theo.
**XS mô hình** theo kết luận máy (EV mô hình + 1) / giá. Cột **pm** là giá trị gốc trong hồ sơ, có thể khác khi hoàn tiền hoặc ăn/thua nửa. **EV** là EV tổng hợp xếp tier. HV là hòa vốn, đ% là điểm phần trăm. **R ĐỀ XUẤT 46** lấy từ `rdx` của từng dòng. R của C/C+ phục vụ hồ sơ, Shadow không cộng vốn riêng.
**H2H mục 31** ghi số lần có lãi tương đương / mẫu và tỷ lệ theo đúng mốc, toàn bộ rồi cùng sân trong 5 năm. Hoàn không tính vào mẫu quyết định, 0/0 không có tỷ lệ. Cờ H2H chỉ ghi chú. BTTS Có/Không là kèo hai đội cùng ghi bàn FT. T1 xét lợi thế mô hình so với thị trường từ 5 đ% và giá ≤ 2,00 cùng điều kiện trọng tài. Cột cuối ghi lý do xếp hoặc từng bước hạ, dấu → chỉ chuyển bậc hoặc bước lọc.

## Đối chiếu Anti với máy
- Khớp 150/150 lượt mẫu của 10 đội theo mã trận, giờ, giải, sân, đối thủ, bàn và góc H1/FT, vàng/đỏ, xG, sút và trúng đích. Mỗi đội có đủ 15 trận, gồm cả 15 trận có xG và góc H1. XI FotMob dự kiến khớp cả 10 đội. Khớp 5/5 trọng tài về tên, số trận, vàng, TB giải, đỏ và lỗi. Anti thiếu số phạt đền 12 tháng.
- Khớp thứ tự 10 trận đối đầu gần nhất mỗi cặp, trong đó 27 trận thuộc 5 năm. Tỷ số H1/FT và thẻ quy đổi khớp trên 27 trận. Những khác biệt về góc ghi dưới từng cặp. Giữ số máy theo mục 33(d).

## 19:30 · Aston Villa – Leeds United

**Ưu tiên — KHÔNG VÀO** (không có A/B). EV cao nhất chỉ +0,12%. Máy ghi nhận mô phỏng và XI dự kiến Leeds còn lệch nên chưa hạ theo chỉ số công 0,88.

**Aston Villa** · #7 (25 điểm) · Elo 1898 · nghỉ 4,7 ngày · 15 trận, 7T-6H-2B, bàn 33–18 · sân nhà 8 trận, 4T-4H-0B, bàn 18–8 · xG ghi/lọt 1,82/1,40.
- Chấn thương — Victor Nilsson Lindelöf, Amadou Onana, Leon Goretzka. Treo giò — João Gomes. Chưa xác nhận — không.
- XI dự kiến 4-2-3-1 · khớp mô phỏng 10/11 · công/thủ/tổng 0,98/1,05/1,01. Zion Suzuki, Matty Cash, Taylor Harwood-Bellis, Tyrone Mings, Ian Maatsen, Boubacar Kamara, Ross Barkley, Alysson Edward, John McGinn, Johan Manzambi, Nicolas Jackson. Có thể dự bị — Pau Torres.

**Leeds United** · #5 (27 điểm) · Elo 1835 · nghỉ 6,9 ngày · 15 trận, 6T-6H-3B, bàn 21–12 · sân khách 7 trận, 1T-3H-3B, bàn 6–8 · xG ghi/lọt 1,67/1,15.
- Chấn thương — Brenden Aaronson, Mateo Joseph. Treo giò — Ethan Ampadu. Chưa xác nhận — Anton Stach, Gabriel Gudmundsson, Jean-Mattéo Bahoya.
- XI dự kiến 3-4-2-1 · khớp mô phỏng 8/11 · công/thủ/tổng 0,88/1,05/0,95. James Trafford, James Justin, Nico Elvedi, Tarik Muharemović, Jayden Bogle, Ilia Gruev, Ao Tanaka, Melvin Bard, Sean Longstaff, Harry Wilson, Dominic Calvert-Lewin. Có thể dự bị — Gabriel Gudmundsson, Noah Okafor, Anton Stach.

**ĐIỂM ĐỘI HÌNH (ĐANG THỬ)** · Aston Villa mô phỏng 96đ (João Gomes vắng −2,3đ) • Leeds United mô phỏng 93đ (Ethan Ampadu vắng −3,2đ, Gabriel Gudmundsson nghi ngờ −1,1đ, Anton Stach nghi ngờ −0,8đ).

**Trọng tài** · Robert Jones (trung bình), 38 trận/12 tháng, 3,87 vàng/trận so với TB giải 3,89, 0 đỏ, 23,24 lỗi/trận. Hệ số tính chất ×1,00, kỳ vọng 4,20 thẻ.

**H2H 5 năm · 6 trận • Aston Villa 3T-3H-0B • TB 2,8 bàn • 10,3 góc • 6,3 thẻ • Cờ KHẮC TINH, DỚP SÂN NHÀ, ĐÁ TỆ KHI GẶP.** Máy bổ sung góc H1 qua ESPN ngày 14/01/2023 (6) và 11/03/2022 (5). Ngày 10/02/2022 cả hai nguồn đều thiếu. Độ phủ 3/6 → 5/6.

| PL | Cửa và mốc | Giá | Nguồn | XS mô hình | pm | EV | Tier | R46 | H2H · cùng sân | Căn cứ và bước hạ |
|---:|---|---:|:---:|---:|---:|---:|:---:|---:|---|---|
| 655 | Leeds United +0,25 FT | 2 | P1 | 48,76% | 48,76% | -3,13% | C | 0R | 1,5/6 (25%) · 1/3 (33%) | EV < 2% |
| 656 | Tài 2,5 bàn FT | 1,885 | P1 | 54,45% | 54,45% | -1,14% | C | 0R | 4/6 (67%) · 2/3 (67%) | EV < 2% |
| 657 | Tài 9,5 góc FT | 1,82 | P1 | 52,21% | 52,21% | -3,39% | C | 0R | 3/6 (50%) · 2/3 (67%) | EV < 2% |
| 658 | Tài 4,5 góc H1 | 1,909 | P1 | 48,06% | 48,06% | -4,66% | C | 0R | 4/5 (80%) · 2/2 (100%) | EV < 2% |
| 659 | Xỉu 4 thẻ FT | 2,07 | P1 | 52,15% | 52,41% | -1,99% | C | 0R | 0/5 (0%) · 0/2 (0%) | T1 trượt vì giá > 2,00. Xỉu thẻ trần C |
| 400 | Aston Villa -0,5 góc FT | 1,82 | P1 | 56,57% | 56,57% | -2,49% | C | 0R | 3/6 (50%) · 1/3 (33%) | EV < 2% |
| 660 | BTTS Không | 2,21 | P2 | 42,81% | 42,81% | -3,32% | C | 0R | 2/6 (33%) · 0/3 (0%) | EV < 2% |
| 661 | Tài 5,5 góc Aston Villa | 2,13 | P2 | 48,18% | 48,18% | -5,88% | C | 0R | 3/6 (50%) · 2/3 (67%) | EV < 2% |
| 662 | Tài 4,5 góc Leeds United | 1,99 | P2 | 48,45% | 48,45% | -2,73% | C | 0R | 2/6 (33%) · 2/3 (67%) | EV < 2% |
| 663 | Aston Villa -0,25 H1 | 2,24 | P2 | 43,80% | 44,85% | -2,72% | C | 0R | 3/6 (50%) · 2/3 (67%) | EV < 2% |
| 664 | Tài 1 bàn H1 | 1,787 | P2 | 57,98% | 55,88% | +0,12% | C | 0R | 1/2 (50%) · 1/1 (100%) | EV < 2% |

## 22:00 · Everton – Sunderland

**Ưu tiên** · 1. Sunderland +0,5 FT @2 (B, 1,5R) · 2. Tài 3,5 góc Sunderland @1,758 (B, 1,5R). Everton có nguy cơ xoay tua trước trận Man City. Sunderland có kỳ vọng 4,60 góc. Hai đội đá cánh và tạt nhiều, bất lợi cho Xỉu góc FT và H1. Mô phỏng và XI dự kiến Sunderland còn lệch.

**Shadow 36 (ĐANG THỬ)** · Sunderland +1,5 góc FT @1,99, EV +12,23%. Công thức B xuống C+ vì lệch 8,9 điểm. Không thuộc nhóm Ưu tiên.

**Everton** · #14 (18 điểm) · Elo 1810 · nghỉ 6,0 ngày · 15 trận, 3T-6H-6B, bàn 16–23 · sân nhà 6 trận, 2T-3H-1B, bàn 9–8 · xG ghi/lọt 1,32/1,63.
- Chấn thương — Christian Nørgaard. Treo giò — James Garner. Chưa xác nhận — không.
- XI dự kiến 4-2-3-1 · khớp mô phỏng 10/11 · công/thủ/tổng 0,98/0,98/0,98. Jordan Pickford, Merlin Röhl, James Tarkowski, Jarrad Branthwaite, Vitaliy Mykolenko, Harrison Armstrong, Hayden Hackney, Tyler Dibling, Kiernan Dewsbury-Hall, Tyrique George, Thierno Barry.

**Sunderland** · #16 (14 điểm) · Elo 1720 · nghỉ 6,0 ngày · 15 trận, 3T-6H-6B, bàn 12–21 · sân khách 8 trận, 2T-2H-4B, bàn 6–12 · xG ghi/lọt 1,36/1,62.
- Chấn thương — Alan Browne, Granit Xhaka, Brian Brobbey, Chemsdine Talbi. Treo giò — không. Chưa xác nhận — Wilson Isidor, Enzo Le Fée, Daniel Ballard, Romaine Mundle, Chris Rigg.
- XI dự kiến 3-4-2-1 · khớp mô phỏng 8/11 · công/thủ/tổng 1,05/1,05/1,05. Robin Roefs, Kevin Danso, Luke O'Nien, Nordi Mukiele, Thomas Meunier, Noah Sadiki, Jules Ahoka, Reinildo, Habib Diarra, Nilson Angulo, Timur Tuterov. Có thể dự bị — Trai Hume, Enzo Le Fée, Malick Fofana.

**ĐIỂM ĐỘI HÌNH (ĐANG THỬ)** · Everton mô phỏng 95đ (James Garner vắng −5,3đ) • Sunderland mô phỏng 97đ (Enzo Le Fée nghi ngờ −1,9đ).

**Trọng tài** · Tony Harrington (trung bình), 28 trận/12 tháng, 3,93 vàng/trận so với TB giải 3,89, 3 đỏ, 21,61 lỗi/trận. Hệ số tính chất ×1,00, kỳ vọng 4,33 thẻ.

**H2H 5 năm · 3 trận • Everton 0T-2H-1B • TB 2,7 bàn • 4,7 góc • 4,0 thẻ.** FA Cup 10/01/2026, FM 5089905 có luân lưu. Anti ghi góc toàn trận 0–7, máy lấy H1 0–3 cộng H2 0–1 thành 0–4 trong 90 phút. TB góc lần lượt 5,67 và 4,67.

| PL | Cửa và mốc | Giá | Nguồn | XS mô hình | pm | EV | Tier | R46 | H2H · cùng sân | Căn cứ và bước hạ |
|---:|---|---:|:---:|---:|---:|---:|:---:|---:|---|---|
| 665 | Sunderland +0,5 FT | 2 | P1 | 56,29% | 56,29% | +9,99% | B | 1,5R | 3/3 (100%) · 2/2 (100%) | Ưu tiên 1 · mẫu co 59,42% ≥ HV 50,00% · gần nhất 8/10 |
| 666 | Tài 2,25 bàn FT | 1,926 | P1 | 57,54% | 57,31% | +1,55% | C | 0R | 1/3 (33%) · 1/2 (50%) | EV < 2% |
| 667 | Xỉu 9,5 góc FT | 1,98 | P1 | 50,69% | 50,69% | -0,47% | C | 0R | 3/3 (100%) · 2/2 (100%) | EV < 2% · 28 phản bác · trần C 40(a) |
| 668 | Xỉu 4,5 góc H1 | 1,847 | P1 | 53,41% | 53,41% | -3,44% | C | 0R | 3/3 (100%) · 2/2 (100%) | EV < 2% · 28 phản bác |
| 669 | Tài 4 thẻ FT | 1,87 | P1 | 50,14% | 49,60% | -3,91% | C | 0R | 1/2 (50%) · 0/1 (0%) | T1 trượt (−0,8 đ% < 5) |
| 401 | Sunderland +1,5 góc FT | 1,99 | P1 | 58,81% | 58,81% | +12,23% | C+ | 0,5R | 3/3 (100%) · 2/2 (100%) | B → C+ theo 8, lệch 8,9 đ% > 8. Shadow ĐANG THỬ |
| 670 | BTTS Có | 1,962 | P2 | 54,83% | 54,83% | +3,91% | C | 0,2R | 3/3 (100%) · 2/2 (100%) | Mẫu co 51,22% < HV + 3 đ% (53,97%) |
| 671 | Xỉu 5,5 góc Everton | 1,909 | P2 | 55,20% | 55,20% | +1,14% | C | 0R | 3/3 (100%) · 2/2 (100%) | EV < 2% |
| 672 | Tài 3,5 góc Sunderland | 1,758 | P2 | 64,00% | 64,00% | +7,36% | B | 1,5R | 2/3 (67%) · 1/2 (50%) | Ưu tiên 2 · mẫu co 60,01% ≥ HV 56,88% · gần nhất 6/10 |
| 673 | Sunderland +0,25 H1 | 1,885 | P2 | 57,40% | 56,75% | +0,40% | C | 0R | 1/3 (33%) · 1/2 (50%) | EV < 2% |
| 674 | Tài 1 bàn H1 | 2,08 | P2 | 50,20% | 50,90% | +0,47% | C | 0R | 0/0 · 0/0 | EV < 2% |

## 22:00 · Fulham – Brighton & Hove Albion

**Ưu tiên — KHÔNG VÀO** (không có A/B). Fulham suy yếu hàng công. Brighton có nguy cơ xoay tua trước trận Tottenham. Xỉu góc riêng Brighton vẫn ở C vì mẫu co dưới hòa vốn.

**Fulham** · #17 (13 điểm) · Elo 1785 · nghỉ 7,0 ngày · 15 trận, 2T-7H-6B, bàn 13–20 · sân nhà 6 trận, 1T-2H-3B, bàn 6–9 · xG ghi/lọt 1,35/1,59.
- Chấn thương — Benjamin Lecomte, Ryan Sessegnon, Joshua King, Oscar Bobb. Treo giò — Antonee Robinson, Shea Charles. Chưa xác nhận — Hugo Larsson, Emile Smith Rowe.
- XI dự kiến 4-2-3-1 · khớp mô phỏng 9/11 · công/thủ/tổng 0,83/0,94/0,87. Bernd Leno, Timothy Castagne, David Affengruber, Calvin Bassey, Kenny Tete, Sander Berge, Harrison Reed, Kevin, Tom Cairney, Alex Iwobi, Rodrigo Muniz. Có thể dự bị — Gonzalo García.

**Brighton & Hove Albion** · #3 (30 điểm) · Elo 1891 · nghỉ 6,0 ngày · 15 trận, 8T-3H-4B, bàn 28–11 · sân khách 8 trận, 3T-2H-3B, bàn 11–8 · xG ghi/lọt 1,84/1,41.
- Chấn thương — Lewis Dunk, Malick Junior Yalcouyé, Evan Ferguson, Kaoru Mitoma, Zadok Yohanna. Treo giò — không. Chưa xác nhận — Stefanos Tzimas.
- XI dự kiến 4-2-3-1 · khớp mô phỏng 10/11 · công/thủ/tổng 1,02/1,03/1,03. Bart Verbruggen, Ferdi Kadıoğlu, Luka Vušković, Pascal Struijk, Olivier Boscagli, Pascal Groß, Chema Andrés, Diego Gómez, Jack Hinshelwood, Maxim De Cuyper, Charalampos Kostoulas. Có thể dự bị — Yasin Ayari.

**ĐIỂM ĐỘI HÌNH (ĐANG THỬ)** · Fulham mô phỏng 83đ (Joshua King vắng −3,4đ, Antonee Robinson vắng −3,0đ, Shea Charles vắng −2,4đ, Oscar Bobb vắng −2,4đ) • Brighton & Hove Albion mô phỏng 100đ.

**Trọng tài** · Thomas Kirk (chặt tay), 34 trận/12 tháng, 4,24 vàng/trận so với TB giải 3,81, 3 đỏ, 21,71 lỗi/trận. Hệ số tính chất ×1,00, kỳ vọng 4,16 thẻ.

**H2H 5 năm · 8 trận • Fulham 5T-2H-1B • TB 2,6 bàn • 9,5 góc • 3,5 thẻ • Cờ DỚP SÂN NHÀ, CẦU TÀI.** Máy bổ sung góc H1 qua ESPN ngày 18/02/2023 (5) và 31/08/2022 (1). Độ phủ 6/8 → 8/8.

| PL | Cửa và mốc | Giá | Nguồn | XS mô hình | pm | EV | Tier | R46 | H2H · cùng sân | Căn cứ và bước hạ |
|---:|---|---:|:---:|---:|---:|---:|:---:|---:|---|---|
| 675 | Fulham +0,5 FT | 2 | P1 | 53,58% | 53,58% | +2,82% | C | 0,1R | 7/8 (88%) · 4/4 (100%) | Mẫu co 51,08% < HV + 3 đ% (53,00%) · 27 phản bác |
| 676 | Xỉu 2,75 bàn FT | 1,806 | P1 | 54,08% | 53,49% | +0,02% | C | 0R | 3/8 (38%) · 0/4 (0%) | EV < 2% |
| 677 | Xỉu 10 góc FT | 1,826 | P1 | 56,47% | 55,96% | -3,35% | C | 0R | 3/6 (50%) · 2/4 (50%) | EV < 2% · trần C 40(a) |
| 678 | Xỉu 4,5 góc H1 | 1,87 | P1 | 59,90% | 59,90% | +4,05% | C | 0,2R | 3/8 (38%) · 2/4 (50%) | Mẫu co 55,21% < HV + 3 đ% (56,48%) |
| 679 | Xỉu 4 thẻ FT | 1,735 | P1 | 54,25% | 53,07% | -2,66% | C | 0R | 5/7 (71%) · 3/3 (100%) | T1 trượt (−0,9 đ% < 5). Xỉu thẻ trần C |
| 402 | Fulham +0,5 góc FT | 1,917 | P1 | 62,70% | 62,70% | +8,01% | C+ | 0,3R | 3/8 (38%) · 2/4 (50%) | B → C+ theo 27, công Fulham 0,83 ≤ 0,90 |
| 680 | BTTS Không | 2,16 | P2 | 44,99% | 44,99% | +0,13% | C | 0R | 2/8 (25%) · 1/4 (25%) | EV < 2% |
| 681 | Tài 4,5 góc Fulham | 1,917 | P2 | 49,94% | 49,94% | -2,62% | C | 0R | 3/8 (38%) · 2/4 (50%) | EV < 2% · 27 phản bác |
| 682 | Xỉu 4,5 góc Brighton & Hove Albion | 2,11 | P2 | 55,74% | 55,74% | +9,18% | C | 0,3R | 3/8 (38%) · 1/4 (25%) | Mẫu co 47,16% < HV 47,39% |
| 683 | Fulham +0,25 H1 | 1,847 | P2 | 55,67% | 54,82% | -1,96% | C | 0R | 4/8 (50%) · 2,5/4 (62%) | EV < 2% · 27 phản bác |
| 684 | Xỉu 1 bàn H1 | 2,07 | P2 | 46,73% | 47,34% | -1,07% | C | 0R | 3/5 (60%) · 1/2 (50%) | EV < 2% |

## 22:00 · Ipswich Town – Brentford

**Ưu tiên — KHÔNG VÀO** (không có A/B). Hàng thủ Brentford ở 0,81 và Kelleher treo giò. Xỉu góc riêng Brentford vượt ngưỡng lệch thị trường. H2H chỉ có 2 trận.

**Ipswich Town** · #19 (12 điểm) · Elo 1678 · nghỉ 6,0 ngày · 15 trận, 2T-3H-10B, bàn 16–34 · sân nhà 6 trận, 1T-2H-3B, bàn 6–11 · xG ghi/lọt 1,10/2,09.
- Chấn thương — Darnell Furlong, Exequiel Palacios. Treo giò — không. Chưa xác nhận — Leif Davis, Jaden Philogene, Saša Lukić.
- XI dự kiến 3-4-2-1 · khớp mô phỏng 9/11 · công/thủ/tổng 0,97/1,01/0,99. Christian Walton, Dara O'Shea, Issa Diop, Jacob Greaves, Abdoul Ouattara, Azor Matusiwa, Florentino, Leif Davis, Abdul Fatawu, Julio Enciso, Emersonn. Có thể dự bị — Jack Clarke.

**Brentford** · #6 (25 điểm) · Elo 1863 · nghỉ 7,1 ngày · 15 trận, 5T-7H-3B, bàn 26–17 · sân khách 7 trận, 2T-4H-1B, bàn 12–8 · xG ghi/lọt 1,50/1,72.
- Chấn thương — Aaron Hickey, Jannik Schuster, Nathan Collins, Rico Henry, Callum Wilson. Treo giò — Caoimhín Kelleher. Chưa xác nhận — không.
- XI dự kiến 4-2-3-1 · khớp mô phỏng 10/11 · công/thủ/tổng 1,07/0,81/0,95. Hákon Rafn Valdimarsson, Michael Kayode, Kristoffer Ajer, Sepp van den Berg, Keane Lewis-Potter, Mamadou Sangaré, Vitaly Janelt, Dango Ouattara, Mikkel Damsgaard, Jaidon Anthony, Igor Thiago. Có thể dự bị — Kevin Schade.

**ĐIỂM ĐỘI HÌNH (ĐANG THỬ)** · Ipswich Town mô phỏng 94đ (Leif Davis nghi ngờ −2,3đ, Exequiel Palacios vắng −2,0đ) • Brentford mô phỏng 92đ (Caoimhín Kelleher vắng −8,3đ).

**Trọng tài** · Craig Pawson (nhẹ tay), 41 trận/12 tháng, 3,46 vàng/trận so với TB giải 3,89, 5 đỏ, 22,17 lỗi/trận. Hệ số tính chất ×1,00, kỳ vọng 4,28 thẻ.

**H2H 5 năm · 2 trận • Ipswich Town 0T-0H-2B • TB 4,0 bàn • 10,0 góc • 5,0 thẻ • H2H MỎNG.** Không thấy chênh lệch ở hai trận trong 5 năm.

| PL | Cửa và mốc | Giá | Nguồn | XS mô hình | pm | EV | Tier | R46 | H2H · cùng sân | Căn cứ và bước hạ |
|---:|---|---:|:---:|---:|---:|---:|:---:|---:|---|---|
| 685 | Ipswich Town +0,75 FT | 2,03 | P1 | 54,68% | 54,76% | +3,61% | C | 0,1R | 0/2 (0%) · 0/1 (0%) | Mẫu co 49,07% < HV 49,26% |
| 686 | Xỉu 3 bàn FT | 1,901 | P1 | 52,49% | 51,91% | -0,89% | C | 0R | 1/2 (50%) · 1/1 (100%) | EV < 2% · 27 phản bác |
| 687 | Xỉu 10 góc FT | 1,82 | P1 | 61,43% | 60,91% | -1,01% | C | 0R | 1/2 (50%) · 0/1 (0%) | EV < 2% · trần C 40(a) |
| 688 | Xỉu 4,5 góc H1 | 1,855 | P1 | 63,88% | 63,88% | +5,50% | C | 0,2R | 0/2 (0%) · 0/1 (0%) | Mẫu co 53,69% < HV 53,91% |
| 689 | Xỉu 4,5 thẻ FT | 1,935 | P1 | 58,93% | 58,93% | +3,00% | C | 0R | 1/2 (50%) · 0/1 (0%) | T1 đạt (+9,7 đ%) → C+ giữ qua 24, 29 → C theo 40(b) Xỉu thẻ |
| 403 | Ipswich Town +1 góc FT | 1,885 | P1 | 57,01% | 56,64% | +1,98% | C | 0R | 1/1 (100%) · 0/0 | EV < 2% |
| 690 | BTTS Có | 1,637 | P2 | 59,81% | 59,81% | -2,54% | C | 0R | 1/2 (50%) · 0/1 (0%) | EV < 2% |
| 691 | Xỉu 4,5 góc Ipswich Town | 1,746 | P2 | 58,37% | 58,37% | -2,98% | C | 0R | 0/2 (0%) · 0/1 (0%) | EV < 2% |
| 692 | Xỉu 5,5 góc Brentford | 1,735 | P2 | 69,13% | 69,13% | +11,01% | C+ | 0,8R | 1/2 (50%) · 0/1 (0%) | B → C+ theo 8, lệch 10,1 đ% > 8. Vượt 10 đ%, ngoài Shadow ĐANG THỬ |
| 693 | Ipswich Town +0,25 H1 | 2,13 | P2 | 50,41% | 50,96% | -2,84% | C | 0R | 0,5/2 (25%) · 0/1 (0%) | EV < 2% |
| 694 | Tài 1,25 bàn H1 | 1,962 | P2 | 52,34% | 52,17% | -2,11% | C | 0R | 1/2 (50%) · 0/1 (0%) | EV < 2% |

## 22:00 · Tottenham Hotspur – AFC Bournemouth

**Ưu tiên** · 1. AFC Bournemouth 0 H1 @2,22 (B, 1R) · 2. AFC Bournemouth +0,25 FT @1,909 (B, 1,2R). Tottenham có nguy cơ xoay tua trước trận Brighton, mô phỏng và XI dự kiến Tottenham còn lệch. Hai Ưu tiên cùng theo Bournemouth, có rủi ro cùng thua nếu Tottenham dẫn H1 và thắng FT.

**Tottenham Hotspur** · #12 (20 điểm) · Elo 1812 · nghỉ 6,9 ngày · 15 trận, 5T-5H-5B, bàn 17–14 · sân nhà 8 trận, 3T-3H-2B, bàn 11–8 · xG ghi/lọt 1,39/0,94.
- Chấn thương — Tosin Adarabioyo, Xavi Simons, Mykhaylo Mudryk, Sávio, Wilson Odobert, Richarlison. Treo giò — không. Chưa xác nhận — không.
- XI dự kiến 4-2-3-1 · khớp mô phỏng 9/11 · công/thủ/tổng 1,06/1/1,03. Antonín Kinský, Pedro Porro, Jan Paul van Hecke, Micky van de Ven, Andrew Robertson, Sandro Tonali, Mateus Fernandes, Mohammed Kudus, James Maddison, Lucá Williams-Barnett, Omar Marmoush. Có thể dự bị — Archie Gray, Dominic Solanke.

**AFC Bournemouth** · #11 (23 điểm) · Elo 1860 · nghỉ 7,0 ngày · 15 trận, 10T-2H-3B, bàn 28–14 · sân khách 6 trận, 5T-0H-1B, bàn 13–8 · xG ghi/lọt 2,13/1,34.
- Chấn thương — Alex Tóth, Juanlu Sánchez. Treo giò — không. Chưa xác nhận — Julián Araujo.
- XI dự kiến 4-2-3-1 · khớp mô phỏng 9/11 · công/thủ/tổng 1,07/1,05/1,06. Djordje Petrović, Adam Smith, James Hill, António Silva, Adrien Truffert, Tyler Adams, Alex Scott, Rayan, Junior Kroupi, Marcus Tavernier, Evanilson. Có thể dự bị — Justin Kluivert, Ryan Christie.

**ĐIỂM ĐỘI HÌNH (ĐANG THỬ)** · Tottenham Hotspur mô phỏng 100đ • AFC Bournemouth mô phỏng 100đ.

**Trọng tài** · Samuel Barrott (trung bình), 48 trận/12 tháng, 3,77 vàng/trận so với TB giải 3,89, 2 đỏ, 20,06 lỗi/trận. Hệ số tính chất ×1,05, kỳ vọng 4,68 thẻ.

**H2H 5 năm · 8 trận • Tottenham Hotspur 3T-1H-4B • TB 3,4 bàn • 12,0 góc • 4,6 thẻ • Cờ KHẮC TINH, XEN KẼ TÀI/XỈU.** Máy bổ sung 9 góc H1 qua ESPN ngày 29/10/2022. Độ phủ 7/8 → 8/8.

| PL | Cửa và mốc | Giá | Nguồn | XS mô hình | pm | EV | Tier | R46 | H2H · cùng sân | Căn cứ và bước hạ |
|---:|---|---:|:---:|---:|---:|---:|:---:|---:|---|---|
| 695 | AFC Bournemouth +0,25 FT | 1,909 | P1 | 60,01% | 59,71% | +7,44% | B | 1,2R | 4,5/8 (56%) · 2,5/4 (62%) | Ưu tiên 2 · mẫu co 56,42% ≥ HV 52,38% · gần nhất 6/10 |
| 696 | Xỉu 2,75 bàn FT | 1,943 | P1 | 52,22% | 52,06% | +1,79% | C | 0R | 3/8 (38%) · 1/4 (25%) | EV < 2% |
| 697 | Xỉu 10,5 góc FT | 1,847 | P1 | 52,19% | 52,19% | -3,91% | C | 0R | 5/8 (62%) · 3/4 (75%) | EV < 2% · trần C 40(a) |
| 698 | Xỉu 5 góc H1 | 1,758 | P1 | 56,59% | 55,54% | -1,13% | C | 0R | 3/8 (38%) · 3/4 (75%) | EV < 2% |
| 699 | Tài 4 thẻ FT | 1,826 | P1 | 55,52% | 54,79% | -0,06% | C | 0R | 3/4 (75%) · 2/2 (100%) | T1 trượt (+3,2 đ% < 5) |
| 404 | AFC Bournemouth +1,5 góc FT | 1,855 | P1 | 56,14% | 56,14% | +2,91% | C+ | 0,1R | 4/8 (50%) · 3/4 (75%) | Đạt C+ mục 8, EV < 5% |
| 700 | BTTS Không | 2,4 | P2 | 43,02% | 43,02% | +4,42% | C+ | 0,2R | 3/8 (38%) · 1/4 (25%) | Đạt C+ mục 8, EV < 5% |
| 701 | Xỉu 5,5 góc Tottenham Hotspur | 2,01 | P2 | 51,69% | 51,69% | +1,70% | C | 0R | 4/8 (50%) · 3/4 (75%) | EV < 2% |
| 702 | Tài 4,5 góc AFC Bournemouth | 2,02 | P2 | 51,18% | 51,18% | +1,52% | C | 0R | 5/8 (62%) · 3/4 (75%) | EV < 2% |
| 703 | AFC Bournemouth 0 H1 | 2,22 | P2 | 49,97% | 52,05% | +8,52% | B | 1R | 5/7 (71%) · 2/3 (67%) | Ưu tiên 1 · mẫu co 52,74% ≥ HV 45,05% · gần nhất 5/8 |
| 704 | Xỉu 1,25 bàn H1 | 1,735 | P2 | 58,70% | 57,32% | -3,13% | C | 0R | 3/8 (38%) · 1,5/4 (38%) | EV < 2% |

Hồ sơ cùng thư mục gồm [kết quả cổng](bien_ban_PL_26-12.json), [nhật ký](chay_PL_26-12.log), [bộ máy](engine_26-12.json), [nội dung ô](sheet_engine_26-12.json) và [kế hoạch](ke_hoach_ghi_26-12.json).
