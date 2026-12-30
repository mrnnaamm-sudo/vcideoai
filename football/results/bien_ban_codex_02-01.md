# Phân tích trước trận · 02/01/2027 · giờ Việt Nam

**ĐẠT 0 lỗi** ở cổng và audit mô phỏng. Kế hoạch **12.756 ô** cho 12 trận, 132 kèo. Đã kiểm 90 kèo có đủ giá hai cửa, gồm 1 A, 9 B, 12 C+ và 68 C. Thêm 42 kèo C bị BỎ theo mục 40(c), không tính RR. Không có trận ngày 01/01 trong phạm vi giao.

Codex (GPT-6, phiên hiện tại) đã đọc toàn văn A1 mục 0–46. Mã `643d1567c1c1` khớp bộ máy và metadata 9 tab trong `a1_meta.json`. Dùng `doc_lai_02-01.json` và `so_do_02-01.json` do 01 chuẩn bị. C33 đã nạp 3 gói trước trận. Chỉ kiểm trên bản sao áp kế hoạch, chưa ghi hay đọc ngược Sheet thật.

## Dừng ở bước rà soát lực lượng · báo 01

**Fiorentina – Lazio, SA160.** Cổng và audit đã đạt trước khi rà thủ công. Gói Anti ghi hai tên kèm biệt danh là `Víctor Valdepeñas (Valde)` và `Pedro Gonçalves (Pote)`. Hồ sơ máy tách thành bốn tên. Trong `luc_luong[0].players.out` có cả `Valde` và `Víctor Valdepeñas`, đồng thời `Pote` ở `out` còn `Pedro Gonçalves` ở `unknown`. Có dấu hiệu đếm trùng và khác trạng thái. Chưa xác định ảnh hưởng đến chỉ số đội hình. Giữ nguyên đầu ra để 01 kiểm tra. Nguyên văn phần Fiorentina trong AV160 của kế hoạch

> Fiorentina: chấn thương: không trụ cột (+5 ít ra sân) • treo giò: Christ Inao Oulaï • nghi ngờ: João Mário (+2 ít ra sân) • đội hình dự kiến 4-3-3, trụ cột có thể dự bị: João Mário, Nicolò Fagioli, Franco Mastantuono

**Cagliari – Genoa, SA150.** FotMob dự kiến Junior Messias đá chính, Anti báo vắng. Gói Anti đã ghi rõ mâu thuẫn này

> xi_fotmob chưa cập nhật (vẫn xếp đá chính và không có trong xi_fotmob.vang)

Các bảng dưới đây lưu kết quả máy đã xuất trước khi phát hiện vấn đề. Chưa chốt T−20, không chuyển kế hoạch đi ghi Sheet.

## Ưu tiên sơ bộ theo mục 9

7 trận có kèo A/B, 9 suất Ưu tiên. Liverpool – Coventry còn một kèo B ngoài hai suất. R đề xuất theo mục 46 của cả 10 kèo A/B cộng lại là 11,4R. Không gắn TOP.

| Giờ | Giải | Trận | Ưu tiên 1 | Ưu tiên 2 |
| --- | --- | --- | --- | --- |
| 03:00 | PL | Leeds United – Everton | Everton +2 góc FT @1,813 · B · 0,6R | — |
| 18:30 | SA | Cagliari – Genoa | Tài 0,75 bàn H1 @1,781 · B · 1,2R | — |
| 19:30 | PL | Brighton & Hove Albion – Manchester United | KHÔNG VÀO | — |
| 20:00 | LL | Rayo Vallecano – Atlético Madrid | Tài 2,75 bàn FT @1,962 · B · 0,8R | — |
| 21:00 | SA | Fiorentina – Lazio | Tài 3 bàn FT @2 · B · 1,1R | — |
| 21:00 | SA | Torino – Venezia | KHÔNG VÀO | — |
| 22:00 | PL | Arsenal – Ipswich Town | KHÔNG VÀO | — |
| 22:00 | PL | Brentford – Crystal Palace | Crystal Palace +0,75 FT @2,04 · B · 1,1R | — |
| 22:00 | PL | Liverpool – Coventry City | Coventry City +0,75 H1 @2,02 · B · 1,5R | Xỉu 3,5 bàn FT @1,935 · B · 1,3R |
| 22:00 | PL | Nottingham Forest – Fulham | KHÔNG VÀO | — |
| 22:00 | PL | Sunderland – Hull City | Tài 1 bàn H1 @2,1 · A · 1,4R | Hull City +0,5 FT @1,833 · B · 1,5R |
| 22:15 | LL | Levante – Valencia | KHÔNG VÀO | — |

**ĐANG THỬ** · 5 kèo B chưa đủ giá tối thiểu theo bảng thử gồm PL885, PL896, PL915, LL391 và SA161. PL420 có cờ odds lạ. PL915 và SA161 có nhãn NGHI BỊP. Máy không in dòng CỜ ĂN MAY. Shadow SA202 được theo dõi riêng, không cộng R cho Shadow. Các nhãn thử không thay tier hay R mục 46.

## Cách đọc 12 bảng

- Giờ lấy giá ngày 30/12/2026 theo VN. **P** là Pinnacle trong gói Anti, **A** là Pinnacle Arcadia guest do máy lấy. Giữ nguyên giá cửa chọn. BTTS Có là cả hai đội ghi bàn, mốc nhị phân 0,5. H1 là hiệp một, FT là 90 phút và bù giờ.
- XS mô hình lấy từ `pm`. XS gộp dùng để tính EV, hiển thị từ (1 + EV) / giá. Riêng 5 kèo chính mỗi trận La Liga dùng trung bình 6 tiêu chí mục 44. EV và xác suất hiển thị đã làm tròn, tier và R lấy từ máy.
- **BỎ** nghĩa là thiếu giá sau khi tra hết nguồn. Cửa, mốc và giá giao dịch để trống. XS mô hình và đối đầu ở dòng này chỉ xét mốc tham chiếu ghi trong cột H2H. H2H ghi toàn mẫu rồi đến cùng sân, không thay tier. 0/0 nghĩa là không có mẫu tính tỷ lệ. Cột tier nêu thứ tự và lý do hạ nếu có.
- Mỗi đội dùng 15 trận gần nhất theo mục 1. T–H–B là thắng, hòa, bại. Mẫu cùng sân xét theo vai trò nhà hoặc khách hiện tại. Các cặp số trong phần kỳ vọng theo thứ tự nhà – khách. XI FotMob là dự kiến, chưa có XI chính thức. Mục 16(c1)(d) chưa đủ giá đối chứng hoặc hai lần giá cho 90 kèo có giá.

## 1. 03:00 · PL · Leeds United – Everton

Everton +2 góc đạt 8/10 ở nhóm 5 trận gần nhất của hai đội. Mô hình dự báo Leeds hơn 1,16 góc. Cờ lối đá trung tính, nhưng Everton có nguy cơ xoay tua và cửa này không đạt ở cả hai lần gặp cùng sân.

- **Leeds United** · #4 (30 điểm), Elo 1838. 15 trận 7–4–4, bàn 24–12. Sân nhà 7 trận 5–2–0, bàn 14–3. xG ghi/lọt 1,61/1,02 (15 trận). 3,02 ngày nghỉ, sau đó gặp Man City ngày 07/01 (sau 5 ngày).
  - Vắng · Brenden Aaronson (chấn thương), Mateo Joseph (chấn thương). Chưa xác nhận · Gabriel Gudmundsson.
  - XI dự kiến 3-4-2-1 · James Trafford, James Justin, Nico Elvedi, Tarik Muharemović, Jayden Bogle, Ilia Gruev, Ao Tanaka, Melvin Bard, Sean Longstaff, Harry Wilson, Dominic Calvert-Lewin.
  - Mục 27 · tấn công 0,94 • phòng ngự 0,97 • tổng 0,95 • khớp 8/11 • có thể dự bị: Ethan Ampadu, Gabriel Gudmundsson, Noah Okafor.
- **Everton** · #13 (19 điểm), Elo 1800. 15 trận 3–5–7, bàn 13–22. Sân khách 8 trận 1–2–5, bàn 6–14. xG ghi/lọt 1,28/1,54 (15 trận). 2,99 ngày nghỉ (mệt), sau đó gặp Aston Villa ngày 06/01 (sau 4 ngày) · nguy cơ xoay tua.
  - Vắng · Christian Nørgaard (chấn thương). Chưa xác nhận · Hayden Hackney. Sẵn sàng · Jack Grealish.
  - XI dự kiến 4-2-3-1 · Jordan Pickford, Merlin Röhl, James Tarkowski, Jarrad Branthwaite, Vitaliy Mykolenko, Harrison Armstrong, Hayden Hackney, Tyler Dibling, Kiernan Dewsbury-Hall, Tyrique George, Thierno Barry.
  - Mục 27 · tấn công 1,02 • phòng ngự 0,98 • tổng 1 • khớp 9/11 • có thể dự bị: James Garner.
- **Trọng tài** · Farai Hallam · 41 trận/12 tháng, 3,93 vàng/trận so với 3,83 của giải, 0 đỏ, 23,15 lỗi/trận · TRUNG BÌNH. Thẻ chênh vừa, hệ số ×1,00, kỳ vọng 4,37. Thiếu giá nên không qua T1.
- **H2H 5 năm** · 5 trận • Leeds United 1T-2H-2B • TB 1,8 bàn • 9,4 góc • 3,6 thẻ • Cờ ĐÁ TỆ KHI GẶP, CẦU XỈU. Anti thiếu góc H1, máy bù tổng từ ESPN (ngày VN) 18/02/23 = 7, 12/02/22 = 5.
- **Kỳ vọng** · Bàn FT 1,62–0,95, tổng H1 1,05. Góc FT 5,28–4,12, tổng H1 4,81. Cờ mục 28/30 theo thứ tự góc FT, góc H1, chấp góc là trung tính / trung tính / trung tính.
- Mục 27 · trung tính (⚠ hai nguồn lệch: Leeds United). Chờ XI chính thức để kiểm lại.
- C39.2 trong gói Anti · btts, tgn, tgk, hc_h1, tot_h1 thiếu nguồn web thứ hai.

| Dòng | Cửa và mốc hoặc thị trường bỏ | Giá | Nguồn VN | XS mô hình | XS gộp | EV | Tier và lý do | R46 | H2H / cùng sân |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PL855 | Everton +0,5 FT | 2,08 | P 22:44:44 | 46,9% | 47,6% | -1,00% | C · EV < 2% | 0R | 4/5 (80%) / 1/2 (50%) |
| PL856 | Tài 2,25 bàn FT | 1,826 | P 22:44:44 | 53,8% | 52,4% | -4,29% | C · EV < 2% | 0R | 1/5 (20%) / 0/2 (0%) |
| PL857 | Xỉu 9,5 góc FT | 2,01 | P 22:44:44 | 53,7% | 49,0% | -1,49% | C · EV < 2% · trần C §40(a) | 0R | 3/5 (60%) / 1/2 (50%) |
| PL858 | Tài 4,5 góc H1 | 1,901 | P 22:44:44 | 50,6% | 50,0% | -4,93% | C · EV < 2% | 0R | 4/5 (80%) / 1/2 (50%) |
| PL859 | Thẻ FT | — | — | 57,6% | — | — | C · BỎ 40(c) | — | 3/5 (60%) / 1/2 (50%) (tham chiếu Xỉu 4,5) |
| PL420 | Everton +2 góc FT | 1,813 | P 22:44:44 | 60,1% | 58,9% | +6,76% | B · Ưu tiên 1 | 0,6R | 3/5 (60%) / 0/2 (0%) |
| PL860 | BTTS Không | 1,826 | A 22:59:07 | 50,7% | 52,0% | -4,99% | C · EV < 2% | 0R | 3/5 (60%) / 1/2 (50%) |
| PL861 | Xỉu 5,5 góc Leeds United | 1,943 | A 22:59:07 | 55,7% | 52,3% | +1,70% | C · EV < 2% | 0R | 3/5 (60%) / 0/2 (0%) |
| PL862 | Tài 3,5 góc Everton | 1,746 | A 22:59:07 | 56,3% | 55,9% | -2,45% | C · EV < 2% | 0R | 3/5 (60%) / 0/2 (0%) |
| PL863 | Everton +0,25 H1 | 1,885 | A 22:59:07 | 52,1% | 50,6% | -4,53% | C · EV < 2% | 0R | 3/5 (60%) / 1,5/2 (75%) |
| PL864 | Xỉu 1 bàn H1 | 1,787 | A 22:59:07 | 53,3% | 54,6% | -2,45% | C · EV < 2% | 0R | 2/3 (67%) / 1/1 (100%) |

## 2. 18:30 · SA · Cagliari – Genoa

Tài 0,75 bàn H1 đạt 8/10 gần nhất, XS mô hình 64,0%. Tài 4,5 góc Genoa lệch thị trường 10,9 điểm nên xuống C+. Genoa +0,5 góc có EV dương nhưng mẫu co 52,0% dưới hòa vốn 53,3%.

- **Cagliari** · #13 (17 điểm), Elo 1644. 15 trận 4–2–9, bàn 10–22. Sân nhà 7 trận 2–2–3, bàn 3–5. xG ghi/lọt 1,08/1,78 (15 trận). 12,90 ngày nghỉ, sau đó gặp Napoli ngày 08/01 (sau 6 ngày).
  - Vắng · Raphael Kofler (chấn thương), Yerry Mina (chấn thương), Joseph Liteta (chấn thương), Mattia Felici (chấn thương), Kevin Carlos (chấn thương). Chưa xác nhận · Riyad Idrissi. Sẵn sàng · Harry Winks, Michel Ndary Adopo.
  - XI dự kiến 3-5-2 · Elia Caprile, Zé Pedro, Roberto Gagliardini, Juan Rodríguez, Yukinari Sugawara, Michel Ndary Adopo, Harry Winks, Alessandro Deiola, Adam Obert, M'Bala Nzola, Daniel Maldini.
  - Mục 27 · tấn công 0,97 • phòng ngự 0,96 • tổng 0,96 • khớp 8/11 • có thể dự bị: Alessandro Romano, Jacopo Fazzini, Paul Mendy.
- **Genoa** · #14 (17 điểm), Elo 1671. 15 trận 5–2–8, bàn 15–25. Sân khách 7 trận 2–0–5, bàn 5–13. xG ghi/lọt 0,97/1,51 (15 trận). 12,77 ngày nghỉ, sau đó gặp Monza ngày 06/01 (sau 4 ngày).
  - Vắng · Lorenzo Colombo (chấn thương), Junior Messias (chấn thương), Joi Xheto Nuredini (chấn thương). Sẵn sàng · Leo Østigård.
  - XI dự kiến 3-4-2-1 · Justin Bijlow, Kingsley Ehizibue, Alessandro Marcandalli, Johan Vásquez, Mikael Egill Ellertsson, Morten Frendrup, Djibril Sow, Mario Mitaj, Junior Messias, Hamed Traorè, Milutin Osmajić.
  - Mục 27 · tấn công 1,07 • phòng ngự 0,97 • tổng 1,03 • khớp 9/11 • có thể dự bị: Leo Østigård, Tommaso Baldanzi.
- **Trọng tài** · Valerio Crezzini · 21 trận/12 tháng, 3,86 vàng/trận so với 4,44 của giải, 2 đỏ, 28,48 lỗi/trận · NHẸ TAY. Thẻ cân bằng, hệ số ×1,00, kỳ vọng 3,02. Thiếu giá nên không qua T1.
- **H2H 5 năm** · 9 trận • Cagliari 1T-5H-3B • TB 2,4 bàn • 7,3 góc • 5,3 thẻ • Cờ KHẮC TINH, DỚP SÂN NHÀ. Anti thiếu góc H1, máy bù tổng từ ESPN (ngày VN) 24/04/22 = 3.
- **Kỳ vọng** · Bàn FT 1,24–1,14, tổng H1 1,30. Góc FT 4,30–5,48, tổng H1 4,03. Cờ mục 28/30 theo thứ tự góc FT, góc H1, chấp góc là phản bác / ủng hộ / trung tính.
- Mục 27 · trung tính (⚠ hai nguồn lệch: Cagliari). Chờ XI chính thức để kiểm lại.
- C39.2 trong gói Anti · tgn, tgk, hc_h1 thiếu nguồn web thứ hai · tot_h1 mốc web [0.5, 1.5] khác mốc Pinnacle 0.75.

| Dòng | Cửa và mốc hoặc thị trường bỏ | Giá | Nguồn VN | XS mô hình | XS gộp | EV | Tier và lý do | R46 | H2H / cùng sân |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SA150 | Genoa 0 FT | 2,02 | P 22:37:03 | 47,5% | 48,8% | -1,51% | C · EV < 2% | 0R | 3/4 (75%) / 0/1 (0%) |
| SA151 | Tài 2 bàn FT | 1,893 | P 22:37:03 | 55,4% | 54,5% | +3,08% | C · mẫu co 55,2% < hòa vốn + 3 đ% | 0,1R | 5/8 (62%) / 2/3 (67%) |
| SA152 | Tài 9 góc FT | 1,901 | P 22:37:03 | 51,2% | 50,5% | -4,03% | C · EV < 2% | 0R | 2/9 (22%) / 1/4 (25%) |
| SA153 | Xỉu 4 góc H1 | 1,971 | P 22:37:03 | 53,9% | 53,1% | +4,59% | C+ | 0,4R | 4/7 (57%) / 2/3 (67%) |
| SA154 | Thẻ FT | — | — | 64,8% | — | — | C · BỎ 40(c) | — | 1/9 (11%) / 0/4 (0%) (tham chiếu Xỉu 3,5) |
| SA200 | Genoa +0,5 góc FT | 1,877 | P 22:37:03 | 68,4% | 58,2% | +9,15% | C · mẫu co 52,0% < hòa vốn + 3 đ% | 0,2R | 4/9 (44%) / 3/4 (75%) |
| SA155 | BTTS Có | 2,09 | A 22:59:11 | 48,2% | 46,7% | -2,33% | C · EV < 2% | 0R | 4/9 (44%) / 3/4 (75%) |
| SA156 | Xỉu 4,5 góc Cagliari | 1,917 | A 22:59:11 | 56,2% | 51,0% | -2,24% | C · EV < 2% | 0R | 6/9 (67%) / 2/4 (50%) |
| SA157 | Tài 4,5 góc Genoa | 2,09 | A 22:59:11 | 60,9% | 55,6% | +16,25% | B · §8 lệch thị trường 10,9 đ% > 8 → C+ | 0,8R | 4/9 (44%) / 2/4 (50%) |
| SA158 | Genoa 0 H1 | 1,99 | A 22:59:11 | 48,3% | 49,4% | -1,74% | C · EV < 2% | 0R | 2/3 (67%) / 0/1 (0%) |
| SA159 | Tài 0,75 bàn H1 | 1,781 | A 22:59:11 | 64,0% | 59,5% | +6,04% | B · Ưu tiên 1 | 1,2R | 4/9 (44%) / 1,5/4 (38%) |

## 3. 19:30 · PL · Brighton & Hove Albion – Manchester United

Trong 5 kèo có giá, BTTS Không có EV cao nhất (+1,84%), dưới ngưỡng 2% của C+. Cả 5 thị trường góc đều thiếu giá.

- **Brighton & Hove Albion** · #3 (34 điểm), Elo 1897. 15 trận 9–3–3, bàn 29–7. Sân nhà 6 trận 5–0–1, bàn 16–2. xG ghi/lọt 1,92/1,22 (15 trận). 3,71 ngày nghỉ, sau đó gặp Bournemouth ngày 06/01 (sau 4 ngày) · nguy cơ xoay tua.
  - Vắng · Stefanos Tzimas (chấn thương), Lewis Dunk (chấn thương), Malick Junior Yalcouyé (chấn thương), Evan Ferguson (chấn thương), Zadok Yohanna (chấn thương). Chưa xác nhận · Kaoru Mitoma.
  - XI dự kiến 4-2-3-1 · Bart Verbruggen, Ferdi Kadıoğlu, Luka Vušković, Pascal Struijk, Jaouen Hadjam, Pascal Groß, Chema Andrés, Diego Gómez, Jack Hinshelwood, Maxim De Cuyper, Charalampos Kostoulas.
  - Mục 27 · tấn công 1,02 • phòng ngự 1,02 • tổng 1,02 • khớp 9/11 • có thể dự bị: Olivier Boscagli, Yasin Ayari.
- **Manchester United** · #17 (14 điểm), Elo 1828. 15 trận 3–4–8, bàn 21–35. Sân khách 8 trận 0–2–6, bàn 8–20. xG ghi/lọt 1,72/2,14 (15 trận). 5,83 ngày nghỉ, sau đó gặp Newcastle ngày 08/01 (sau 6 ngày).
  - Vắng · Carlos Baleba (chấn thương), Leny Yoro (chấn thương), Manuel Ugarte (chấn thương), Benjamin Šeško (chấn thương). Chưa xác nhận · Joshua Zirkzee, Matheus Cunha (chấn thương), Matthijs de Ligt (chấn thương).
  - XI dự kiến 4-2-3-1 · Senne Lammens, Noussair Mazraoui, Harry Maguire, Luke Shaw, Diogo Dalot, Youri Tielemans, Kobbie Mainoo, Bryan Mbeumo, Bruno Fernandes, Mason Mount, Marcus Rashford.
  - Mục 27 · tấn công 1,02 • phòng ngự 0,98 • tổng 1 • khớp 8/11 • có thể dự bị: Amad Diallo, Matheus Cunha.
- **Trọng tài** · Paul Tierney · 21 trận/12 tháng, 3,71 vàng/trận so với 3,89 của giải, 2 đỏ, 22,14 lỗi/trận · TRUNG BÌNH. Thẻ chênh vừa, hệ số ×1,00, kỳ vọng 4,63. Thiếu giá nên không qua T1.
- **H2H 5 năm** · 10 trận • Brighton & Hove Albion 6T-1H-3B • TB 3,1 bàn • 8,2 góc • 4,3 thẻ. Anti có 13 trận trong 5 năm, máy lấy 10 theo §31. FA Cup 23/04/23 (FM-4141880, luân lưu) có góc 8–3 toàn trận ở Anti và 7–2 sau 90 phút ở máy.
- **Kỳ vọng** · Bàn FT 2,16–1,18, tổng H1 1,49. Góc FT 5,03–4,67, tổng H1 3,53. Cờ mục 28/30 theo thứ tự góc FT, góc H1, chấp góc là trung tính / trung tính / trung tính.
- C39.2 trong gói Anti · btts xscores.com 1.56/2.3 lệch Pinnacle 1.529/2.51 > 0,15 · tgn, tgk cả hai thiếu giá · hc_h1, tot_h1 thiếu nguồn web thứ hai.

| Dòng | Cửa và mốc hoặc thị trường bỏ | Giá | Nguồn VN | XS mô hình | XS gộp | EV | Tier và lý do | R46 | H2H / cùng sân |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PL865 | Brighton & Hove Albion -0,75 FT | 1,84 | P 22:44:44 | 53,9% | 52,6% | -3,27% | C · EV < 2% | 0R | 4/10 (40%) / 1/5 (20%) |
| PL866 | Xỉu 3 bàn FT | 2,07 | P 22:44:44 | 46,2% | 47,0% | -2,76% | C · EV < 2% | 0R | 3/7 (43%) / 3/3 (100%) |
| PL867 | Góc FT | — | — | 52,1% | — | — | C · BỎ 40(c) | — | 8/10 (80%) / 3/5 (60%) (tham chiếu Xỉu 9,5) |
| PL868 | Góc H1 | — | — | 54,5% | — | — | C · BỎ 40(c) | — | 7/10 (70%) / 3/5 (60%) (tham chiếu Xỉu 3,5) |
| PL869 | Thẻ FT | — | — | 53,6% | — | — | C · BỎ 40(c) | — | 7/10 (70%) / 4/5 (80%) (tham chiếu Xỉu 4,5) |
| PL421 | Chấp góc FT | — | — | 57,5% | — | — | C · BỎ 40(c) | — | 6/10 (60%) / 2/5 (40%) (tham chiếu Manchester United +1) |
| PL870 | BTTS Không | 2,51 | A 22:59:07 | 38,7% | 40,6% | +1,84% | C · EV < 2% | 0R | 4/10 (40%) / 4/5 (80%) |
| PL871 | Góc đội nhà | — | — | 57,6% | — | — | C · BỎ 40(c) | — | 6/10 (60%) / 2/5 (40%) (tham chiếu Xỉu 5,5) |
| PL872 | Góc đội khách | — | — | 48,3% | — | — | C · BỎ 40(c) | — | 4/10 (40%) / 2/5 (40%) (tham chiếu Tài 4,5) |
| PL873 | Brighton & Hove Albion -0,25 H1 | 1,746 | A 22:59:07 | 53,7% | 55,1% | -3,82% | C · EV < 2% | 0R | 3/10 (30%) / 1/5 (20%) |
| PL874 | Tài 1,25 bàn H1 | 1,84 | A 22:59:07 | 52,2% | 50,3% | -7,47% | C · EV < 2% | 0R | 4/10 (40%) / 1/5 (20%) |

## 4. 20:00 · LL · Rayo Vallecano – Atlético Madrid

Tài 2,75 bàn có XS gộp 53,6% so với hòa vốn 51,0%. Rayo +0,75 có EV cao hơn nhưng mức nhận chấp dưới +1 khiến mục 44(d) giới hạn ở C+. Mẫu cùng sân của Rayo có 6/8 trận thua không quá một bàn hoặc có điểm.

- **Rayo Vallecano** · #11 (21 điểm), Elo 1726. 15 trận 6–2–7, bàn 19–29. Sân nhà 8 trận 5–0–3, bàn 13–15. xG ghi/lọt 1,43/1,51 (15 trận). 13,00 ngày nghỉ, sau đó gặp Deportivo A Coruña ngày 09/01 (sau 7 ngày).
  - Vắng · Augusto Batalla (chấn thương), Luiz Felipe (chấn thương). Chưa xác nhận · Florian Lejeune (chấn thương).
  - XI dự kiến 4-3-3 · Emil Audero, Andrei Rațiu, Mujaid Sadick, Pathé Ciss, Adrià Pedrosa, Isi Palazón, Óscar Valentín, Unai López, Jorge de Frutos, Sergio Camello, Álvaro García.
  - Mục 27 · tấn công 1,09 • phòng ngự 1,07 • tổng 1,08 • khớp 10/11 • có thể dự bị: Florian Lejeune, Pedro Díaz.
- **Atlético Madrid** · #3 (38 điểm), Elo 1910. 15 trận 8–3–4, bàn 27–18. Sân khách 8 trận 5–2–1, bàn 14–6. xG ghi/lọt 1,64/1,23 (15 trận). 12,91 ngày nghỉ, sau đó gặp Racing Santander ngày 09/01 (sau 7 ngày).
  - Chưa xác nhận · Juan Musso, Álex Baena (chấn thương), Morten Hjulmand, Alexander Sørloth. Sẵn sàng · Julián Álvarez, Dávid Hancko.
  - XI dự kiến 4-3-3 · Jan Oblak, Marcos Llorente, Cristian Romero, Dávid Hancko, Alejandro Grimaldo, Pablo Barrios, Koke, Johnny Cardoso, Giuliano Simeone, Kang-In Lee, Arnau Ortiz.
  - Mục 27 · tấn công 0,99 • phòng ngự 0,99 • tổng 0,99 • khớp 8/11 • có thể dự bị: Marc Pubill, Álex Baena, Julián Álvarez.
- **Trọng tài** · Chưa công bố · RFEF chưa công bố tổ trọng tài và VAR. Thẻ chênh vừa, hệ số ×1,00, kỳ vọng 4,55. Thiếu giá nên không qua T1.
- **H2H 5 năm** · 10 trận • Rayo Vallecano 1T-2H-7B • TB 3,1 bàn • 10,0 góc • 4,1 thẻ. Anti thiếu góc H1, máy bù tổng từ ESPN (ngày VN) 19/10/22 = 4, 20/03/22 = 5, 02/01/22 = 4.
- **Kỳ vọng** · Bàn FT 1,26–1,72, tổng H1 1,50. Góc FT 5,37–5,63, tổng H1 4,98. Cờ mục 28/30 theo thứ tự góc FT, góc H1, chấp góc là trung tính / trung tính / trung tính.
- C39.2 trong gói Anti · btts, tgn, tgk, hc_h1, tot_h1 thiếu nguồn web thứ hai.

| Dòng | Cửa và mốc hoặc thị trường bỏ | Giá | Nguồn VN | XS mô hình | XS gộp | EV | Tier và lý do | R46 | H2H / cùng sân |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LL390 | Rayo Vallecano +0,75 FT | 2,01 | P 22:37:03 | 57,3% | 59,8% | +20,14% | A · §44 nhận chấp dưới +1 → C+ | 0,8R | 3/10 (30%) / 2/5 (40%) |
| LL391 | Tài 2,75 bàn FT | 1,962 | P 22:37:03 | 51,5% | 53,6% | +5,11% | B · Ưu tiên 1 | 0,8R | 4/10 (40%) / 2/5 (40%) |
| LL392 | Tài 10 góc FT | 1,82 | P 22:37:03 | 52,4% | 53,2% | -3,09% | C · EV < 2% | 0R | 4/8 (50%) / 2/4 (50%) |
| LL393 | Tài 5 góc H1 | 2 | P 22:37:03 | 45,6% | 47,9% | -4,30% | C · EV < 2% | 0R | 5/9 (56%) / 3/4 (75%) |
| LL394 | Thẻ FT | — | — | 54,8% | — | — | C · BỎ 40(c) | — | 7/10 (70%) / 3/5 (60%) (tham chiếu Xỉu 4,5) |
| LL237 | Rayo Vallecano +0,5 góc FT | 1,917 | P 22:37:03 | 52,7% | 50,5% | -3,17% | C · EV < 2% | 0R | 4/10 (40%) / 2/5 (40%) |
| LL395 | BTTS Có | 1,735 | A 22:59:09 | 58,7% | 56,8% | -1,39% | C · EV < 2% | 0R | 5/10 (50%) / 2/5 (40%) |
| LL396 | Xỉu 4,5 góc Rayo Vallecano | 1,99 | A 22:59:09 | 47,3% | 47,5% | -5,42% | C · EV < 2% | 0R | 6/10 (60%) / 3/5 (60%) |
| LL397 | Tài 5,5 góc Atlético Madrid | 1,962 | A 22:59:09 | 48,0% | 48,5% | -4,91% | C · EV < 2% | 0R | 5/10 (50%) / 2/5 (40%) |
| LL398 | Rayo Vallecano +0,25 H1 | 2,09 | A 22:59:09 | 52,2% | 46,8% | -2,16% | C · EV < 2% | 0R | 3,5/10 (35%) / 2,5/5 (50%) |
| LL399 | Tài 1,25 bàn H1 | 2,15 | A 22:59:09 | 52,7% | 47,4% | +1,83% | C · EV < 2% | 0R | 6/10 (60%) / 3/5 (60%) |

**Mục 44** · Mỗi tiêu chí góp 1/6. Hai cột cuối là đội hình và 5 trận gần nhất với kèo bàn, cú sút và thế trận với kèo góc. Dùng mức đội hình thường trước khi có XI chính thức.

| Dòng | Giá bỏ biên | Mẫu 15 | xG và Elo / TB góc | Sức đội / góc | XI / sút | 5 trận / thế trận |
| --- | --- | --- | --- | --- | --- | --- |
| LL390 | 48,6% | 54,2% | 57,3% | 61,7% | 61,8% | 75,1% |
| LL391 | 49,5% | 44,2% | 51,5% | 58,7% | 55,9% | 61,7% |
| LL392 | 52,5% | 51,7% | 52,4% | 58,9% | 61,9% | 42,2% |
| LL393 | 46,9% | 44,0% | 45,6% | 53,9% | 57,1% | 39,6% |
| LL237 | 49,5% | 46,7% | 52,7% | 51,3% | 58,9% | 44,0% |

## 5. 21:00 · SA · Fiorentina – Lazio

Tổng kỳ vọng 3,38 bàn. Tài 3 có mẫu co 57,6% so với hòa vốn 50%, nhưng chỉ đạt 2/5 trong đối đầu có phân thắng thua ở mốc này. Bảng thử yêu cầu giá 2,09.

- **Fiorentina** · #17 (12 điểm), Elo 1698. 15 trận 3–3–9, bàn 21–30. Sân nhà 8 trận 1–3–4, bàn 11–17. xG ghi/lọt 1,73/1,29 (15 trận). 13,10 ngày nghỉ, sau đó gặp Milan ngày 06/01 (sau 4 ngày) · nguy cơ xoay tua.
  - Vắng · Valde (chấn thương), Christ Inao Oulaï (treo giò), Fabiano Parisi (chấn thương), Pote (chấn thương), Víctor Valdepeñas (chấn thương). Chưa xác nhận · Marin Pongračić (chấn thương), Pedro Gonçalves, João Mário.
  - XI dự kiến 4-3-3 · David de Gea, Dodô, Radu Drăgușin, Viery, Álex Jiménez, Marco Brescianini, Cher Ndour, Arthur Atta, Wilfried Gnonto, Mateo Pellegrino, Alieu Njie.
  - Mục 27 · tấn công 0,94 • phòng ngự 1 • tổng 0,96 • khớp 8/11 • có thể dự bị: João Mário, Nicolò Fagioli, Franco Mastantuono.
- **Lazio** · #1 (42 điểm), Elo 1832. 15 trận 12–3–0, bàn 39–15. Sân khách 7 trận 6–1–0, bàn 22–7. xG ghi/lọt 1,78/1,34 (15 trận). 14,85 ngày nghỉ, sau đó gặp Inter ngày 07/01 (sau 5 ngày).
  - Vắng · Alessio Furlanetto (chấn thương), Danilho Doekhi (chấn thương), Josip Šutalo (chấn thương). Chưa xác nhận · Kenneth Taylor, Matteo Cancellieri. Sẵn sàng · Nicolò Rovella.
  - XI dự kiến 4-3-3 · Christos Mandas, Romano Floriani, Diogo Leite, Oliver Provstgaard, Nuno Tavares, Fisayo Dele-Bashiru, Reda Belahyane, Nicolò Rovella, Gustav Isaksen, Tijjani Noslin, Mattia Zaccagni.
  - Mục 27 · tấn công 1,01 • phòng ngự 1,02 • tổng 1,01 • khớp 9/11 • có thể dự bị: Kenneth Taylor, Davide Frattesi.
- **Trọng tài** · Luca Pairetto · 25 trận/12 tháng, 4,40 vàng/trận so với 3,65 của giải, 5 đỏ, 24,08 lỗi/trận · CHẶT TAY. Thẻ cân bằng, hệ số ×1,00, kỳ vọng 5,26. Thiếu giá nên không qua T1.
- **H2H 5 năm** · 9 trận • Fiorentina 4T-2H-3B • TB 2,7 bàn • 10,4 góc • 5,9 thẻ • Cờ KHẮC TINH, DỚP SÂN NHÀ, ĐÁ TỆ KHI GẶP. Anti thiếu góc H1, máy bù tổng từ ESPN (ngày VN) 30/01/23 = 3, 11/10/22 = 8, 06/02/22 = 5.
- **Kỳ vọng** · Bàn FT 1,41–1,97, tổng H1 1,55. Góc FT 5,17–5,06, tổng H1 4,78. Cờ mục 28/30 theo thứ tự góc FT, góc H1, chấp góc là trung tính / trung tính / trung tính.
- C39.2 trong gói Anti · tgn, tgk, hc_h1 thiếu nguồn web thứ hai · tot_h1 mốc web [0.5, 1.5] khác mốc Pinnacle 1.25.

| Dòng | Cửa và mốc hoặc thị trường bỏ | Giá | Nguồn VN | XS mô hình | XS gộp | EV | Tier và lý do | R46 | H2H / cùng sân |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SA160 | Lazio -0,25 FT | 1,794 | P 22:37:03 | 56,2% | 57,8% | +3,65% | C+ | 0,3R | 3/9 (33%) / 2/5 (40%) |
| SA161 | Tài 3 bàn FT | 2 | P 22:37:03 | 54,7% | 53,8% | +7,51% | B · Ưu tiên 1 | 1,1R | 2/5 (40%) / 1/2 (50%) |
| SA162 | Xỉu 10 góc FT | 1,813 | P 22:37:03 | 51,8% | 52,7% | -4,38% | C · EV < 2% · trần C §40(a) | 0R | 3/8 (38%) / 1/5 (20%) |
| SA163 | Xỉu 4,5 góc H1 | 1,87 | P 22:37:03 | 49,8% | 50,6% | -5,38% | C · EV < 2% | 0R | 3/9 (33%) / 1/5 (20%) |
| SA164 | Thẻ FT | — | — | 58,3% | — | — | C · BỎ 40(c) | — | 4/9 (44%) / 3/5 (60%) (tham chiếu Xỉu 5,5) |
| SA201 | Lazio 0 góc FT | 1,926 | P 22:37:03 | 48,9% | 49,6% | -4,44% | C · EV < 2% | 0R | 4/9 (44%) / 2/5 (40%) |
| SA165 | BTTS Có | 1,546 | A 22:59:11 | 65,0% | 65,0% | +0,51% | C · EV < 2% | 0R | 5/9 (56%) / 2/5 (40%) |
| SA166 | Xỉu 4,5 góc Fiorentina | 2,01 | A 22:59:11 | 49,0% | 47,8% | -3,87% | C · EV < 2% | 0R | 6/9 (67%) / 2/5 (40%) |
| SA167 | Tài 4,5 góc Lazio | 1,82 | A 22:59:11 | 54,7% | 53,6% | -2,38% | C · EV < 2% | 0R | 4/9 (44%) / 2/5 (40%) |
| SA168 | Lazio -0,25 H1 | 2,05 | A 22:59:11 | 48,6% | 49,1% | +0,64% | C · EV < 2% | 0R | 4/9 (44%) / 3/5 (60%) |
| SA169 | Tài 1,25 bàn H1 | 1,99 | A 22:59:11 | 54,0% | 50,8% | +1,02% | C · EV < 2% | 0R | 2/9 (22%) / 1/5 (20%) |

## 6. 21:00 · SA · Torino – Venezia

Venezia +1 góc có EV +13,5% nhưng lệch thị trường 9,4 điểm, xuống C+ và được theo dõi Shadow. Tài 3,5 góc Venezia có mẫu co 55,8% dưới hòa vốn 58,7%.

- **Torino** · #11 (19 điểm), Elo 1692. 15 trận 5–4–6, bàn 21–23. Sân nhà 7 trận 3–1–3, bàn 9–11. xG ghi/lọt 1,16/1,49 (15 trận). 13,00 ngày nghỉ, sau đó gặp Juventus ngày 06/01 (sau 4 ngày) · nguy cơ xoay tua.
  - Vắng · Ardian Ismajli (chấn thương), Rafik Belghali (chấn thương), Rolando Mandragora (chấn thương). Chưa xác nhận · Duván Zapata. Sẵn sàng · Pietro Comuzzo.
  - XI dự kiến 3-5-2 · Lucas Perri, Saúl Coco, Cristiano Biraghi, Nathan Patterson, Gaetano Oristanio, Cesare Casadei, Eray Cömert, Daniel Bragança, Gvidas Gineitis, Ché Adams, Giovanni Simeone.
  - Mục 27 · tấn công 0,97 • phòng ngự 0,95 • tổng 0,96 • khớp 8/11 • có thể dự bị: Pietro Comuzzo, Alessio Cacciamani, Nikola Vlašić.
- **Venezia** · #19 (11 điểm), Elo 1647. 15 trận 3–2–10, bàn 11–26. Sân khách 7 trận 0–1–6, bàn 3–14. xG ghi/lọt 1,43/1,68 (15 trận). 13,00 ngày nghỉ, sau đó gặp Roma ngày 06/01 (sau 4 ngày) · nguy cơ xoay tua.
  - Vắng · Juan Jesus (treo giò). Chưa xác nhận · Bartol Franjić, Marin Šverko (chấn thương).
  - XI dự kiến 3-4-2-1 · Filip Stanković, Redouane Halhal, Matías Moreno, Armel Bella-Kotchap, Antoine Hainaut, Toma Bašić, Matteo Dagasso, Ridgeciano Haps, Toni Fernández, Gianluca Busio, Akor Adams.
  - Mục 27 · tấn công 0,98 • phòng ngự 1,1 • tổng 1,03 • khớp 7/11 • có thể dự bị: Simon Sohm, Kike Pérez, John Yeboah.
- **Trọng tài** · Claudio Giuseppe Allegretta · 23 trận/12 tháng, 4,22 vàng/trận so với 4,44 của giải, 3 đỏ, 26,61 lỗi/trận · TRUNG BÌNH. Thẻ chênh vừa, hệ số ×1,00, kỳ vọng 2,61. Thiếu giá nên không qua T1.
- **H2H 5 năm** · 3 trận • Torino 1T-1H-1B • TB 2,0 bàn • 8,0 góc • 4,7 thẻ. Anti thiếu góc H1, máy bù tổng từ ESPN (ngày VN) 13/02/22 = 6.
- **Kỳ vọng** · Bàn FT 1,55–1,23, tổng H1 1,10. Góc FT 4,54–4,94, tổng H1 4,75. Cờ mục 28/30 theo thứ tự góc FT, góc H1, chấp góc là trung tính / trung tính / trung tính.
- C39.2 trong gói Anti · tgn, tgk, hc_h1 thiếu nguồn web thứ hai · tot_h1 mốc web [0.5, 1.5] khác mốc Pinnacle 1.

| Dòng | Cửa và mốc hoặc thị trường bỏ | Giá | Nguồn VN | XS mô hình | XS gộp | EV | Tier và lý do | R46 | H2H / cùng sân |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SA170 | Torino -0,25 FT | 1,98 | P 22:37:03 | 51,0% | 50,1% | -0,80% | C · EV < 2% | 0R | 1/3 (33%) / 0/2 (0%) |
| SA171 | Tài 2,5 bàn FT | 2,06 | P 22:37:03 | 52,4% | 50,2% | +3,39% | C · mẫu co 50,3% < hòa vốn + 3 đ% | 0,1R | 1/3 (33%) / 1/2 (50%) |
| SA172 | Xỉu 9,5 góc FT | 1,833 | P 22:37:03 | 53,3% | 53,5% | -1,99% | C · EV < 2% · trần C §40(a) | 0R | 2/3 (67%) / 1/2 (50%) |
| SA173 | Tài 4,5 góc H1 | 1,99 | P 22:37:03 | 49,6% | 49,0% | -2,45% | C · EV < 2% | 0R | 1/3 (33%) / 1/2 (50%) |
| SA174 | Thẻ FT | — | — | 44,8% | — | — | C · BỎ 40(c) | — | 2/3 (67%) / 1/2 (50%) (tham chiếu Tài 2,5) |
| SA202 | Venezia +1 góc FT | 1,98 | P 22:37:03 | 65,8% | 57,3% | +13,51% | B · §8 lệch thị trường 9,4 đ% > 8 → C+ | 0,5R | 1/3 (33%) / 0/2 (0%) |
| SA175 | BTTS Có | 1,781 | A 22:59:11 | 55,6% | 54,9% | -2,22% | C · EV < 2% | 0R | 2/3 (67%) / 2/2 (100%) |
| SA176 | Xỉu 5,5 góc Torino | 1,671 | A 22:59:11 | 61,4% | 57,6% | -3,78% | C · EV < 2% | 0R | 2/3 (67%) / 1/2 (50%) |
| SA177 | Tài 3,5 góc Venezia | 1,704 | A 22:59:11 | 68,9% | 63,5% | +8,22% | C · mẫu co 55,8% < hòa vốn + 3 đ% | 0,4R | 1/3 (33%) / 1/2 (50%) |
| SA178 | Torino 0 H1 | 1,671 | A 22:59:11 | 54,1% | 61,2% | +2,24% | C · mô hình ngược | 0,1R | 0/1 (0%) / 0/1 (0%) |
| SA179 | Xỉu 1 bàn H1 | 1,87 | A 22:59:11 | 51,8% | 52,4% | -1,95% | C · EV < 2% | 0R | 1/2 (50%) / 0/1 (0%) |

## 7. 22:00 · PL · Arsenal – Ipswich Town

Ba kèo Ipswich +2, BTTS Có và Ipswich +1 H1 đều có EV trên 10%. Mức lệch so với thị trường lần lượt là 14,5, 9,8 và 9,2 điểm phần trăm, nên cả ba dừng ở C+.

- **Arsenal** · #1 (38 điểm), Elo 2023. 15 trận 7–7–1, bàn 26–18. Sân nhà 7 trận 4–2–1, bàn 15–10. xG ghi/lọt 1,74/1,43 (15 trận). 5,83 ngày nghỉ, sau đó gặp Brentford ngày 06/01 (sau 4 ngày) · nguy cơ xoay tua.
  - Chưa xác nhận · Jurriën Timber, Bukayo Saka.
  - XI dự kiến 4-3-3 · David Raya, Ben White, William Saliba, Gabriel, Riccardo Calafiori, Martin Ødegaard, Declan Rice, Mikel Merino, Max Dowman, Kai Havertz, Christos Tzolis.
  - Mục 27 · tấn công 0,97 • phòng ngự 1,04 • tổng 1 • khớp 8/11 • có thể dự bị: Ezri Konsa, Jurriën Timber, Bruno Guimarães, Noni Madueke.
- **Ipswich Town** · #20 (13 điểm), Elo 1680. 15 trận 2–4–9, bàn 14–29. Sân khách 8 trận 1–1–6, bàn 8–18. xG ghi/lọt 1,04/1,84 (15 trận). 7,00 ngày nghỉ, sau đó gặp Coventry ngày 07/01 (sau 5 ngày).
  - Vắng · Darnell Furlong (chấn thương), Exequiel Palacios (chấn thương). Chưa xác nhận · Saša Lukić, Jaden Philogene.
  - XI dự kiến 4-3-3 · Christian Walton, Abdoul Ouattara, Issa Diop, Dara O'Shea, Leif Davis, Florentino, Azor Matusiwa, Saša Lukić, Abdul Fatawu, Zian Flemming, Jack Clarke.
  - Mục 27 · tấn công 1,02 • phòng ngự 0,93 • tổng 0,98 • khớp 9/11 • có thể dự bị: Julio Enciso, Emersonn.
- **Trọng tài** · Robert Jones · 38 trận/12 tháng, 3,89 vàng/trận so với 3,89 của giải, 0 đỏ, 23,21 lỗi/trận · TRUNG BÌNH. Thẻ quá lệch, hệ số ×0,92, kỳ vọng 3,96. Thiếu giá nên không qua T1.
- **H2H 5 năm** · 3 trận • Arsenal 3T-0H-0B • TB 3,7 bàn • 7,7 góc • 2,0 thẻ. Khớp trong cùng phạm vi.
- **Kỳ vọng** · Bàn FT 2,06–1,05, tổng H1 1,65. Góc FT 6,07–3,94, tổng H1 4,89. Cờ mục 28/30 theo thứ tự góc FT, góc H1, chấp góc là trung tính / trung tính / trung tính.
- C39.2 trong gói Anti · tgn, tgk cả hai thiếu giá · hc_h1, tot_h1 thiếu nguồn web thứ hai.

| Dòng | Cửa và mốc hoặc thị trường bỏ | Giá | Nguồn VN | XS mô hình | XS gộp | EV | Tier và lý do | R46 | H2H / cùng sân |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PL875 | Ipswich Town +2 FT | 1,901 | P 22:44:44 | 72,0% | 65,0% | +23,50% | B · §8 lệch thị trường 14,5 đ% > 8 → C+ | 0,8R | 1/2 (50%) / 1/1 (100%) |
| PL876 | Xỉu 3,25 bàn FT | 1,893 | P 22:44:44 | 56,5% | 53,7% | +1,63% | C · EV < 2% | 0R | 1/3 (33%) / 1/1 (100%) |
| PL877 | Góc FT | — | — | 55,7% | — | — | C · BỎ 40(c) | — | 2/3 (67%) / 1/1 (100%) (tham chiếu Xỉu 10,5) |
| PL878 | Góc H1 | — | — | 48,1% | — | — | C · BỎ 40(c) | — | 3/3 (100%) / 1/1 (100%) (tham chiếu Xỉu 4,5) |
| PL879 | Thẻ FT | — | — | 51,4% | — | — | C · BỎ 40(c) | — | 0/3 (0%) / 0/1 (0%) (tham chiếu Tài 3,5) |
| PL422 | Chấp góc FT | — | — | 54,8% | — | — | C · BỎ 40(c) | — | 1/3 (33%) / 0/1 (0%) (tham chiếu Ipswich Town +2,5) |
| PL880 | BTTS Có | 2,16 | A 22:59:07 | 56,9% | 53,6% | +15,77% | B · §8 lệch thị trường 9,8 đ% > 8 → C+ | 0,8R | 1/3 (33%) / 0/1 (0%) |
| PL881 | Góc đội nhà | — | — | 56,7% | — | — | C · BỎ 40(c) | — | 2/3 (67%) / 1/1 (100%) (tham chiếu Xỉu 6,5) |
| PL882 | Góc đội khách | — | — | 53,0% | — | — | C · BỎ 40(c) | — | 0/3 (0%) / 0/1 (0%) (tham chiếu Tài 3,5) |
| PL883 | Ipswich Town +1 H1 | 1,735 | A 22:59:07 | 65,6% | 63,9% | +10,91% | B · §8 lệch thị trường 9,2 đ% > 8 → C+ | 0,8R | 0/2 (0%) / 0/0 (0%) |
| PL884 | Tài 1,5 bàn H1 | 2,07 | A 22:59:07 | 49,0% | 46,1% | -4,58% | C · EV < 2% | 0R | 2/3 (67%) / 0/1 (0%) |

## 8. 22:00 · PL · Brentford – Crystal Palace

Crystal Palace +0,75 đạt 9/10 trong nhóm gần nhất và 7/9 lần đối đầu. Mẫu đã co 53,6% vượt hòa vốn 49,0%. Giá 2,04 vẫn thấp hơn ngưỡng thử 2,17.

- **Brentford** · #7 (26 điểm), Elo 1860. 15 trận 5–7–3, bàn 25–16. Sân nhà 8 trận 3–3–2, bàn 14–9. xG ghi/lọt 1,46/1,70 (15 trận). 7,00 ngày nghỉ, sau đó gặp Arsenal ngày 06/01 (sau 4 ngày) · nguy cơ xoay tua.
  - Vắng · Aaron Hickey (chấn thương), Jannik Schuster (chấn thương), Rico Henry (chấn thương), Callum Wilson (chấn thương). Chưa xác nhận · Nathan Collins (chấn thương).
  - XI dự kiến 4-2-3-1 · Ellery Balcombe, Michael Kayode, Kristoffer Ajer, Sepp van den Berg, Keane Lewis-Potter, Yehor Yarmoliuk, Vitaly Janelt, Dango Ouattara, Mikkel Damsgaard, Jaidon Anthony, Igor Thiago.
  - Mục 27 · tấn công 1,05 • phòng ngự 0,94 • tổng 1 • khớp 9/11 • có thể dự bị: Caoimhín Kelleher, Mamadou Sangaré.
- **Crystal Palace** · #19 (13 điểm), Elo 1795. 15 trận 2–6–7, bàn 21–33. Sân khách 8 trận 0–4–4, bàn 12–21. xG ghi/lọt 1,33/1,84 (15 trận). 5,83 ngày nghỉ, sau đó gặp Chelsea ngày 07/01 (sau 5 ngày).
  - Vắng · Cheick Oumar Doucouré (chấn thương), Ben Chilwell (chấn thương), Chadi Riad (chấn thương), Honest Ahanor (chấn thương), Quinten Timber (chấn thương), Ismaïla Sarr (chấn thương), Jean-Philippe Mateta (chấn thương).
  - XI dự kiến 3-4-2-1 · Dean Henderson, Chris Richards, Axel Disasi, Jaydee Canvot, Anan Khalaili, Adam Wharton, Daichi Kamada, Tyrick Mitchell, Darío Osorio, Yéremi Pino, Edward Nketiah.
  - Mục 27 · tấn công 1 • phòng ngự 1,09 • tổng 1,03 • khớp 9/11 • có thể dự bị: Dwight McNeil.
- **Trọng tài** · Lewis Smith · 43 trận/12 tháng, 3,58 vàng/trận so với 3,83 của giải, 1 đỏ, 20,23 lỗi/trận · TRUNG BÌNH. Thẻ chênh vừa, hệ số ×1,00, kỳ vọng 4,12. Thiếu giá nên không qua T1.
- **H2H 5 năm** · 9 trận • Brentford 2T-5H-2B • TB 2,4 bàn • 11,2 góc • 2,9 thẻ • Cờ DỚP SÂN NHÀ. Anti thiếu góc H1, máy bù tổng từ ESPN (ngày VN) 18/02/23 = 5, 31/08/22 = 5, 12/02/22 = 6.
- **Kỳ vọng** · Bàn FT 1,88–1,38, tổng H1 1,38. Góc FT 5,95–4,04, tổng H1 4,05. Cờ mục 28/30 theo thứ tự góc FT, góc H1, chấp góc là ủng hộ / phản bác / phản bác.
- C39.2 trong gói Anti · btts, hc_h1, tot_h1 thiếu nguồn web thứ hai · tgn, tgk cả hai thiếu giá.

| Dòng | Cửa và mốc hoặc thị trường bỏ | Giá | Nguồn VN | XS mô hình | XS gộp | EV | Tier và lý do | R46 | H2H / cùng sân |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PL885 | Crystal Palace +0,75 FT | 2,04 | P 22:44:44 | 56,2% | 52,6% | +7,38% | B · Ưu tiên 1 | 1,1R | 7/9 (78%) / 4/5 (80%) |
| PL886 | Tài 3 bàn FT | 1,917 | P 22:44:44 | 52,3% | 51,4% | -1,42% | C · EV < 2% | 0R | 2/7 (29%) / 1/4 (25%) |
| PL887 | Góc FT | — | — | 49,6% | — | — | C · BỎ 40(c) | — | 8/9 (89%) / 4/5 (80%) (tham chiếu Tài 9,5) |
| PL888 | Góc H1 | — | — | 62,2% | — | — | C · BỎ 40(c) | — | 3/9 (33%) / 2/5 (40%) (tham chiếu Xỉu 4,5) |
| PL889 | Thẻ FT | — | — | 61,4% | — | — | C · BỎ 40(c) | — | 8/9 (89%) / 4/5 (80%) (tham chiếu Xỉu 4,5) |
| PL423 | Chấp góc FT | — | — | 57,3% | — | — | C · BỎ 40(c) | — | 7/9 (78%) / 4/5 (80%) (tham chiếu Crystal Palace +2,5) |
| PL890 | BTTS Có | 1,602 | A 22:59:07 | 63,6% | 62,6% | +0,29% | C · EV < 2% | 0R | 7/9 (78%) / 4/5 (80%) |
| PL891 | Góc đội nhà | — | — | 50,6% | — | — | C · BỎ 40(c) | — | 5/9 (56%) / 3/5 (60%) (tham chiếu Xỉu 5,5) |
| PL892 | Góc đội khách | — | — | 62,4% | — | — | C · BỎ 40(c) | — | 3/9 (33%) / 1/5 (20%) (tham chiếu Xỉu 4,5) |
| PL893 | Crystal Palace +0,25 H1 | 2,12 | A 22:59:07 | 53,2% | 47,6% | +0,88% | C · EV < 2% | 0R | 4,5/9 (50%) / 1,5/5 (30%) |
| PL894 | Xỉu 1,25 bàn H1 | 1,862 | A 22:59:07 | 51,3% | 49,9% | -7,05% | C · EV < 2% | 0R | 5,5/9 (61%) / 3/5 (60%) |

## 9. 22:00 · PL · Liverpool – Coventry City

Coventry +0,75 H1 giảm từ A xuống B do chỉ đạt 4/10 gần nhất. Xỉu 3,5 FT đạt 7/10. Xỉu 1,5 H1 cũng đạt B nhưng EV thấp nhất trong ba kèo, ngoài hai suất Ưu tiên. Chưa có H2H đủ điều kiện.

- **Liverpool** · #5 (30 điểm), Elo 1930. 15 trận 8–3–4, bàn 27–18. Sân nhà 8 trận 5–1–2, bàn 15–8. xG ghi/lọt 2,09/1,38 (15 trận). 6,90 ngày nghỉ, sau đó gặp Sunderland ngày 06/01 (sau 4 ngày).
  - Vắng · Ryan Gravenberch (chấn thương), Wataru Endo (chấn thương), Hugo Ekitiké (chấn thương). Chưa xác nhận · Cody Gakpo, Bradley Barcola, Virgil van Dijk (chấn thương), Conor Bradley. Sẵn sàng · Florian Wirtz (đã trở lại sau cúm), Miloš Kerkez.
  - XI dự kiến 4-2-3-1 · Alisson Becker, Jeremie Frimpong, Joseph Gomez, Jérémy Jacquet, Miloš Kerkez, Trey Nyoni, Alexis Mac Allister, Rio Ngumoha, Dominik Szoboszlai, Víctor Muñoz, Alexander Isak.
  - Mục 27 · tấn công 1 • phòng ngự 1,03 • tổng 1,01 • khớp 7/11 • có thể dự bị: Ronald Araujo, Virgil van Dijk, Florian Wirtz, Bradley Barcola.
- **Coventry City** · #16 (16 điểm), Elo 1696. 15 trận 5–1–9, bàn 18–33. Sân khách 7 trận 1–1–5, bàn 5–14. xG ghi/lọt 1,16/1,83 (15 trận). 6,04 ngày nghỉ, sau đó gặp Ipswich ngày 07/01 (sau 5 ngày).
  - Vắng · Josh Eccles (chấn thương), Haji Wright (chấn thương), Taiwo Awoniyi (chấn thương). Chưa xác nhận · Jack Rudoni.
  - XI dự kiến 3-4-2-1 · Carl Rushworth, Aurèle Amenda, Bobby Thomas, Ethan Pinnock, Milan van Ewijk, Victor Torp, Gustavo Hamer, Stephen Mfuni, Tatsuhiro Sakamoto, Yann Gboho, Sidiki Cherif.
  - Mục 27 · tấn công 0,98 • phòng ngự 1,07 • tổng 1,02 • khớp 6/11 • có thể dự bị: Jay Dasilva, Jack Rudoni, Caleb Yirenkyi, Matt Grimes.
- **Trọng tài** · Tony Harrington · 27 trận/12 tháng, 3,85 vàng/trận so với 3,89 của giải, 3 đỏ, 21,33 lỗi/trận · TRUNG BÌNH. Thẻ quá lệch, hệ số ×1,00, kỳ vọng 3,50. Thiếu giá nên không qua T1.
- **H2H 5 năm** · 0 trận • Liverpool 0T-0H-0B • H2H MỎNG. Khớp trong cùng phạm vi.
- **Kỳ vọng** · Bàn FT 2,03–1,07, tổng H1 1,32. Góc FT 7,04–3,54, tổng H1 4,89. Cờ mục 28/30 theo thứ tự góc FT, góc H1, chấp góc là phản bác / ủng hộ / phản bác.
- Mục 27 · trung tính (⚠ hai nguồn lệch: Coventry City). Chờ XI chính thức để kiểm lại.
- C39.2 trong gói Anti · btts, hc_h1, tot_h1 thiếu nguồn web thứ hai · tgn, tgk cả hai thiếu giá.

| Dòng | Cửa và mốc hoặc thị trường bỏ | Giá | Nguồn VN | XS mô hình | XS gộp | EV | Tier và lý do | R46 | H2H / cùng sân |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PL895 | Coventry City +1,75 FT | 1,98 | P 22:44:44 | 68,4% | 58,6% | +16,11% | B · §8 lệch thị trường 10,3 đ% > 8 → C+ | 0,8R | không có trận |
| PL896 | Xỉu 3,5 bàn FT | 1,935 | P 22:44:44 | 62,6% | 55,7% | +7,87% | B · Ưu tiên 2 | 1,3R | không có trận |
| PL897 | Góc FT | — | — | 52,6% | — | — | C · BỎ 40(c) | — | thiếu mẫu (tham chiếu Xỉu 10,5) |
| PL898 | Góc H1 | — | — | 52,0% | — | — | C · BỎ 40(c) | — | thiếu mẫu (tham chiếu Tài 4,5) |
| PL899 | Thẻ FT | — | — | 56,2% | — | — | C · BỎ 40(c) | — | thiếu mẫu (tham chiếu Xỉu 3,5) |
| PL424 | Chấp góc FT | — | — | 56,5% | — | — | C · BỎ 40(c) | — | thiếu mẫu (tham chiếu Coventry City +4) |
| PL900 | BTTS Có | 1,709 | A 22:59:07 | 57,0% | 56,5% | -3,52% | C · EV < 2% | 0R | không có trận |
| PL901 | Góc đội nhà | — | — | 56,5% | — | — | C · BỎ 40(c) | — | thiếu mẫu (tham chiếu Xỉu 7,5) |
| PL902 | Góc đội khách | — | — | 45,6% | — | — | C · BỎ 40(c) | — | thiếu mẫu (tham chiếu Tài 3,5) |
| PL903 | Coventry City +0,75 H1 | 2,02 | A 22:59:07 | 63,7% | 54,6% | +10,30% | A · §14(8b) 5 trận 4/10 → B · Ưu tiên 1 | 1,5R | thiếu tỷ số H1 |
| PL904 | Xỉu 1,5 bàn H1 | 1,833 | A 22:59:07 | 61,9% | 57,4% | +5,17% | B | 0,9R | thiếu tỷ số H1 |

## 10. 22:00 · PL · Nottingham Forest – Fulham

Fulham +0,5 đạt B theo công thức. Chỉ số tấn công của Fulham bằng 0,80 so với mẫu, dưới ngưỡng 0,90 của mục 27 nên máy hạ một bậc.

- **Nottingham Forest** · #14 (18 điểm), Elo 1797. 15 trận 4–5–6, bàn 15–20. Sân nhà 7 trận 3–2–2, bàn 8–6. xG ghi/lọt 1,64/1,34 (15 trận). 5,94 ngày nghỉ, sau đó gặp Hull ngày 06/01 (sau 4 ngày).
  - Vắng · Nicolò Savona (chấn thương), Chris Wood (chấn thương). Chưa xác nhận · Jair Cunha, Xaver Schlager.
  - XI dự kiến 3-4-2-1 · Matz Sels, Nikola Milenković, Ousmane Diomande, Murillo, Daniel Muñoz, Ibrahim Sangaré, Xaver Schlager, Luca Netz, Dan Ndoye, Morgan Gibbs-White, Liam Delap.
  - Mục 27 · tấn công 1,09 • phòng ngự 0,91 • tổng 1,01 • khớp 9/11 • có thể dự bị: Neco Williams, Jair Cunha, James McAtee.
- **Fulham** · #18 (13 điểm), Elo 1775. 15 trận 2–7–6, bàn 13–23. Sân khách 8 trận 1–5–2, bàn 7–10. xG ghi/lọt 1,31/1,69 (15 trận). 7,00 ngày nghỉ, sau đó gặp Tottenham ngày 07/01 (sau 5 ngày).
  - Vắng · Benjamin Lecomte (chấn thương), Ryan Sessegnon (chấn thương), Joshua King (chấn thương), Oscar Bobb (chấn thương).
  - XI dự kiến 4-2-3-1 · Bernd Leno, Kenny Tete, David Affengruber, Calvin Bassey, Timothy Castagne, Sander Berge, Harrison Reed, Macauley Zepa, Manuel Ángel, Alex Iwobi, Rodrigo Muniz.
  - Mục 27 · tấn công 0,8 (YẾU HƠN mẫu) • phòng ngự 0,96 • tổng 0,87 (YẾU HƠN mẫu) • khớp 7/11 • có thể dự bị: Antonee Robinson, Shea Charles, Gonzalo García.
- **Trọng tài** · Jarred Gillett · 46 trận/12 tháng, 3,98 vàng/trận so với 3,89 của giải, 1 đỏ, 21,33 lỗi/trận · TRUNG BÌNH. Thẻ cân bằng, hệ số ×1,00, kỳ vọng 3,86. Thiếu giá nên không qua T1.
- **H2H 5 năm** · 9 trận • Nottingham Forest 2T-1H-6B • TB 2,4 bàn • 10,0 góc • 3,4 thẻ • Cờ KHẮC TINH. Anti thiếu góc H1, máy bù tổng từ ESPN (ngày VN) 11/02/23 = 3.
- **Kỳ vọng** · Bàn FT 1,46–1,13, tổng H1 1,09. Góc FT 4,85–4,91, tổng H1 4,56. Cờ mục 28/30 theo thứ tự góc FT, góc H1, chấp góc là trung tính / trung tính / trung tính.
- C39.2 trong gói Anti · btts, hc_h1, tot_h1 thiếu nguồn web thứ hai · tgn, tgk cả hai thiếu giá.

| Dòng | Cửa và mốc hoặc thị trường bỏ | Giá | Nguồn VN | XS mô hình | XS gộp | EV | Tier và lý do | R46 | H2H / cùng sân |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PL905 | Fulham +0,5 FT | 1,926 | P 22:44:44 | 55,4% | 54,6% | +5,25% | B · §27 công Fulham 0,80 ≤ 0,90 → C+ | 0,4R | 7/9 (78%) / 3/4 (75%) |
| PL906 | Xỉu 2,5 bàn FT | 1,787 | P 22:44:44 | 52,2% | 54,0% | -3,48% | C · EV < 2% | 0R | 5/9 (56%) / 2/4 (50%) |
| PL907 | Góc FT | — | — | 51,8% | — | — | C · BỎ 40(c) | — | 4/9 (44%) / 1/4 (25%) (tham chiếu Xỉu 9,5) |
| PL908 | Góc H1 | — | — | 53,5% | — | — | C · BỎ 40(c) | — | 5/8 (62%) / 1/4 (25%) (tham chiếu Xỉu 4,5) |
| PL909 | Thẻ FT | — | — | 49,8% | — | — | C · BỎ 40(c) | — | 4/9 (44%) / 3/4 (75%) (tham chiếu Tài 3,5) |
| PL425 | Chấp góc FT | — | — | 55,1% | — | — | C · BỎ 40(c) | — | 3/9 (33%) / 2/4 (50%) (tham chiếu Nottingham Forest +0,5) |
| PL910 | BTTS Có | 1,877 | A 22:59:07 | 51,9% | 52,0% | -2,35% | C · EV < 2% | 0R | 3/9 (33%) / 2/4 (50%) |
| PL911 | Góc đội nhà | — | — | 51,6% | — | — | C · BỎ 40(c) | — | 5/9 (56%) / 2/4 (50%) (tham chiếu Xỉu 4,5) |
| PL912 | Góc đội khách | — | — | 52,2% | — | — | C · BỎ 40(c) | — | 7/9 (78%) / 3/4 (75%) (tham chiếu Tài 4,5) |
| PL913 | Fulham +0,25 H1 | 1,833 | A 22:59:07 | 56,5% | 54,2% | -0,70% | C · EV < 2% | 0R | 4,5/9 (50%) / 1/4 (25%) |
| PL914 | Xỉu 1 bàn H1 | 1,833 | A 22:59:07 | 51,8% | 52,8% | -3,24% | C · EV < 2% | 0R | 2/5 (40%) / 2/3 (67%) |

## 11. 22:00 · PL · Sunderland – Hull City

Tài 1 bàn H1 là kèo A duy nhất. Mô hình dự báo 1,37 bàn hiệp một, nhóm gần nhất đạt 5/5 sau khi loại hoàn. H2H chỉ đạt 1/6. Hai đội đều có cảnh báo lệch nguồn đội hình, cần kiểm lại lúc chốt.

- **Sunderland** · #15 (17 điểm), Elo 1730. 15 trận 3–6–6, bàn 12–20. Sân nhà 7 trận 1–4–2, bàn 6–9. xG ghi/lọt 1,31/1,71 (15 trận). 7,00 ngày nghỉ, sau đó gặp Liverpool ngày 06/01 (sau 4 ngày) · nguy cơ xoay tua.
  - Vắng · Thomas Meunier (chấn thương), Alan Browne (chấn thương), Romaine Mundle (chấn thương), Granit Xhaka (chấn thương), Brian Brobbey (chấn thương). Chưa xác nhận · Chris Rigg, Enzo Le Fée, Chemsdine Talbi (chấn thương). Sẵn sàng · Nilson Angulo.
  - XI dự kiến 3-5-2 · Robin Roefs, Nordi Mukiele, Kevin Danso, Luke O'Nien, Trai Hume, Habib Diarra, Jules Ahoka, Noah Sadiki, Reinildo, Timur Tuterov, Nilson Angulo.
  - Mục 27 · tấn công 1,09 • phòng ngự 1,09 • tổng 1,09 • khớp 9/11 • có thể dự bị: Enzo Le Fée, Chemsdine Talbi.
- **Hull City** · #10 (25 điểm), Elo 1685. 15 trận 4–6–5, bàn 20–22. Sân khách 7 trận 2–1–4, bàn 9–10. xG ghi/lọt 1,10/1,63 (15 trận). 3,81 ngày nghỉ, sau đó gặp Nottm Forest ngày 06/01 (sau 4 ngày).
  - Vắng · Eliot Matazo (chấn thương), Elliot Stroud (chấn thương), Hidemasa Morita (chấn thương), Tim Iroegbunam (chấn thương), Oli McBurnie (chấn thương). Chưa xác nhận · Nobel Mendy (chấn thương), Lewie Coyle (chấn thương), Matt Targett (chấn thương). Sẵn sàng · Brooke Norton-Cuffy, Lucas Gourna-Douath.
  - XI dự kiến 4-2-3-1 · Konstantinos Tzolakis, Paddy McNair, Semi Ajayi, John Egan, Ryan Giles, Regan Slater, Matt Crooks, Mohamed Belloumi, Joe Gelhardt, Sorba Thomas, Ilyas Ansah.
  - Mục 27 · tấn công 1,02 • phòng ngự 0,9 (YẾU HƠN mẫu) • tổng 0,97 • khớp 8/11 • có thể dự bị: Nobel Mendy, Lucas Gourna-Douath, Brooke Norton-Cuffy.
- **Trọng tài** · Samuel Barrott · 48 trận/12 tháng, 3,77 vàng/trận so với 3,89 của giải, 2 đỏ, 20,15 lỗi/trận · TRUNG BÌNH. Thẻ chênh vừa, hệ số ×1,00, kỳ vọng 4,72. Thiếu giá nên không qua T1.
- **H2H 5 năm** · 7 trận • Sunderland 3T-2H-2B • TB 2,1 bàn • 10,0 góc • 3,7 thẻ • Cờ CẦU XỈU. Khớp trong cùng phạm vi.
- **Kỳ vọng** · Bàn FT 1,37–1,29, tổng H1 1,37. Góc FT 5,69–4,09, tổng H1 4,60. Cờ mục 28/30 theo thứ tự góc FT, góc H1, chấp góc là trung tính / trung tính / trung tính.
- Mục 27 · trung tính (⚠ hai nguồn lệch: Sunderland, Hull City). Chờ XI chính thức để kiểm lại.
- C39.2 trong gói Anti · btts, hc_h1, tot_h1 thiếu nguồn web thứ hai · tgn, tgk cả hai thiếu giá.

| Dòng | Cửa và mốc hoặc thị trường bỏ | Giá | Nguồn VN | XS mô hình | XS gộp | EV | Tier và lý do | R46 | H2H / cùng sân |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PL915 | Hull City +0,5 FT | 1,833 | P 22:44:44 | 61,0% | 59,0% | +8,23% | B · Ưu tiên 2 | 1,5R | 4/7 (57%) / 3/4 (75%) |
| PL916 | Tài 2,25 bàn FT | 2 | P 22:44:44 | 55,8% | 49,9% | -0,13% | C · EV < 2% | 0R | 1/7 (14%) / 1/4 (25%) |
| PL917 | Góc FT | — | — | 51,6% | — | — | C · BỎ 40(c) | — | 3/7 (43%) / 2/4 (50%) (tham chiếu Xỉu 9,5) |
| PL918 | Góc H1 | — | — | 52,8% | — | — | C · BỎ 40(c) | — | 4/6 (67%) / 2/4 (50%) (tham chiếu Xỉu 4,5) |
| PL919 | Thẻ FT | — | — | 47,8% | — | — | C · BỎ 40(c) | — | 1/7 (14%) / 1/4 (25%) (tham chiếu Tài 4,5) |
| PL426 | Chấp góc FT | — | — | 55,1% | — | — | C · BỎ 40(c) | — | 4/6 (67%) / 2/3 (67%) (tham chiếu Hull City +2) |
| PL920 | BTTS Có | 2,02 | A 22:59:07 | 54,0% | 51,6% | +4,15% | C · mẫu co 48,6% < hòa vốn + 3 đ% | 0,2R | 2/7 (29%) / 1/4 (25%) |
| PL921 | Góc đội nhà | — | — | 52,6% | — | — | C · BỎ 40(c) | — | 4/7 (57%) / 2/4 (50%) (tham chiếu Xỉu 5,5) |
| PL922 | Góc đội khách | — | — | 61,5% | — | — | C · BỎ 40(c) | — | 5/7 (71%) / 3/4 (75%) (tham chiếu Xỉu 4,5) |
| PL923 | Hull City +0,25 H1 | 1,763 | A 22:59:07 | 58,4% | 56,0% | -1,32% | C · EV < 2% | 0R | 4/7 (57%) / 2,5/4 (62%) |
| PL924 | Tài 1 bàn H1 | 2,1 | A 22:59:07 | 57,1% | 52,5% | +10,15% | A · Ưu tiên 1 | 1,4R | 1/6 (17%) / 1/3 (33%) |

## 12. 22:15 · LL · Levante – Valencia

Levante đồng banh và Tài 2,5 bàn đều có EV dương dưới 5%, dừng ở C+. Derby có hệ số thẻ 1,15, chưa có trọng tài hay giá thẻ.

- **Levante** · #18 (13 điểm), Elo 1679. 15 trận 2–6–7, bàn 22–28. Sân nhà 8 trận 2–3–3, bàn 18–19. xG ghi/lọt 1,25/2,06 (15 trận). 12,91 ngày nghỉ, sau đó gặp Real Madrid ngày 10/01 (sau 8 ngày).
  - Vắng · Nacho Pérez (treo giò), Manuel Sánchez (chấn thương). Chưa xác nhận · Jeremy Toljan, Oriol Rey.
  - XI dự kiến 4-1-4-1 · Mathew Ryan, Jeremy Toljan, Aïssa Mandi, Adrián De La Fuente, Marc Santos, Roger Brugué, Dani Requena, Jon Olasagasti, Enzo Bardeli, Iván Romero, Petar Ratkov.
  - Mục 27 · tấn công 1,06 • phòng ngự 0,91 • tổng 1 • khớp 9/11 • có thể dự bị: Thiago Fernández.
- **Valencia** · #15 (17 điểm), Elo 1753. 15 trận 4–4–7, bàn 15–24. Sân khách 8 trận 4–2–2, bàn 11–8. xG ghi/lọt 1,01/1,44 (15 trận). 14,00 ngày nghỉ, sau đó gặp Málaga ngày 10/01 (sau 8 ngày).
  - Vắng · Jesús Vázquez (chấn thương), Aliou Dieng (chấn thương), Diego López (chấn thương). Sẵn sàng · Arnaut Danjuma, Ilias Akhomach.
  - XI dự kiến 4-2-3-1 · Stole Dimitrievski, Arnau Martínez, César Tárrega, José Copete, José Gayà, Pablo Maffeo, Javier Guerra, Pepelu, Luis Rioja, Umar Sadiq, Arnaut Danjuma.
  - Mục 27 · tấn công 0,93 • phòng ngự 1,19 (MẠNH HƠN mẫu) • tổng 1,04 • khớp 9/11 • có thể dự bị: Guido Rodríguez, Filip Ugrinic.
- **Trọng tài** · Chưa công bố · RFEF chưa công bố tổ trọng tài và VAR. Thẻ cân bằng, hệ số ×1,15, kỳ vọng 5,46. Thiếu giá nên không qua T1.
- **H2H 5 năm** · 3 trận • Levante 0T-1H-2B • TB 1,7 bàn • 6,7 góc • 7,7 thẻ. Anti thiếu góc H1, máy bù tổng từ ESPN (ngày VN) 30/04/22 = 4.
- **Kỳ vọng** · Bàn FT 1,48–1,60, tổng H1 1,28. Góc FT 4,96–4,07, tổng H1 4,61. Cờ mục 28/30 theo thứ tự góc FT, góc H1, chấp góc là trung tính / trung tính / trung tính.
- C39.2 trong gói Anti · btts, tgn, tgk, hc_h1, tot_h1 thiếu nguồn web thứ hai.

| Dòng | Cửa và mốc hoặc thị trường bỏ | Giá | Nguồn VN | XS mô hình | XS gộp | EV | Tier và lý do | R46 | H2H / cùng sân |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LL600 | Levante 0 FT | 1,909 | P 22:37:03 | 47,4% | 54,8% | +4,54% | C+ | 0,4R | 0/2 (0%) / 0/1 (0%) |
| LL601 | Tài 2,5 bàn FT | 2 | P 22:37:03 | 59,6% | 52,4% | +4,79% | C+ | 0,4R | 0/3 (0%) / 0/1 (0%) |
| LL602 | Xỉu 9,5 góc FT | 1,926 | P 22:37:03 | 55,8% | 52,4% | +0,98% | C · EV < 2% · trần C §40(a) | 0R | 3/3 (100%) / 1/1 (100%) |
| LL603 | Xỉu 4,5 góc H1 | 1,806 | P 22:37:03 | 52,6% | 52,5% | -5,21% | C · EV < 2% | 0R | 3/3 (100%) / 1/1 (100%) |
| LL604 | Thẻ FT | — | — | 55,5% | — | — | C · BỎ 40(c) | — | 0/3 (0%) / 0/1 (0%) (tham chiếu Xỉu 5,5) |
| LL238 | Valencia +1,5 góc FT | 1,806 | P 22:37:03 | 57,7% | 54,9% | -0,85% | C · EV < 2% | 0R | 2/3 (67%) / 1/1 (100%) |
| LL605 | BTTS Có | 1,763 | A 22:59:09 | 61,7% | 59,1% | +4,17% | C · mẫu co 55,6% < hòa vốn + 3 đ% | 0,2R | 1/3 (33%) / 0/1 (0%) |
| LL606 | Xỉu 5,5 góc Levante | 1,735 | A 22:59:09 | 58,2% | 56,3% | -2,40% | C · EV < 2% | 0R | 2/3 (67%) / 1/1 (100%) |
| LL607 | Xỉu 3,5 góc Valencia | 2,13 | A 22:59:09 | 44,6% | 44,3% | -5,56% | C · EV < 2% | 0R | 2/3 (67%) / 1/1 (100%) |
| LL608 | Levante 0 H1 | 1,98 | A 22:59:09 | 48,4% | 49,4% | -2,09% | C · EV < 2% | 0R | 0/1 (0%) / 0/0 (0%) |
| LL609 | Tài 1 bàn H1 | 1,909 | A 22:59:09 | 54,5% | 52,6% | +0,34% | C · EV < 2% | 0R | 0/2 (0%) / 0/1 (0%) |

**Mục 44** · Mỗi tiêu chí góp 1/6. Hai cột cuối là đội hình và 5 trận gần nhất với kèo bàn, cú sút và thế trận với kèo góc. Dùng mức đội hình thường trước khi có XI chính thức.

| Dòng | Giá bỏ biên | Mẫu 15 | xG và Elo / TB góc | Sức đội / góc | XI / sút | 5 trận / thế trận |
| --- | --- | --- | --- | --- | --- | --- |
| LL600 | 51,2% | 45,0% | 47,4% | 61,2% | 61,7% | 62,2% |
| LL601 | 48,5% | 56,7% | 59,6% | 49,8% | 51,0% | 48,8% |
| LL602 | 49,8% | 56,7% | 55,8% | 55,0% | 43,0% | 54,3% |
| LL603 | 51,9% | 56,7% | 52,6% | 56,6% | 43,6% | 53,5% |
| LL238 | 52,4% | 53,3% | 57,7% | 57,3% | 47,9% | 60,7% |

## Kiểm tra và đối chiếu

- 360 dòng phong độ của 24 đội khớp mã trận, ngày, sân, đối thủ, tỷ số H1/FT, góc H1/FT, vàng, đỏ, xG, sút và sút trúng. Cơ cấu gồm 335 lượt VĐQG, 17 Champions League và 8 Europa League. Không đội nào dưới 15 trận.
- 10 trọng tài khớp tên và các chỉ số 12 tháng. Cả hai trận LL đều chưa công bố. Đối đầu khớp 98 mã trận trong giới hạn 10 trận/cặp, 77 trận thuộc 5 năm. Máy bù 15 tổng góc H1 và dùng số góc 90 phút ở một trận có hiệp phụ. Không ghi đè số máy.
- 56 cảnh báo C39.2 tại lúc thu gói gồm 40 thiếu giá web để đối chứng, 12 thiếu giá ở cả hai nguồn, 3 khác mốc bàn H1 và 1 lệch giá BTTS. Nguồn ở từng dòng là nguồn máy dùng khi phân tích.
- Thiếu giá ở cả 12 kèo thẻ và 30 kèo góc của 6 trận PL từ 19:30. Cả 10 dòng mục 44 có đủ 6 tiêu chí. Không có yêu cầu nạp lại sổ La Liga.
- Không có lỗi chặn. ValueError của Fulham – Arsenal là tình huống giả lập tại `rules/kiem_thu.py`. 12 dòng OSError thuộc kho chung biến động giá, để 01 xử lý theo chỉ dẫn. Không chạy lại.
- Tệp cùng thư mục gồm [kế hoạch](ke_hoach_ghi_02-01.json), [engine](engine_02-01.json), [sheet_engine](sheet_engine_02-01.json), [biên bản cổng](bien_ban_02-01.json) và [nhật ký](chay_02-01.log).

### Đồng bộ A1, audit và kiểm lệch thị trường

```text
Biến động giá: chưa lập được nhật ký Fulham (Nhà) – Arsenal (Khách) – ValueError
ĐỒNG BỘ – mã phiên bản 643d1567c1c1
Biến động giá: chưa lập được nhật ký Fulham (Nhà) – Arsenal (Khách) – ValueError
ĐẠT – 0 lỗi 132 kèo
Đã kiểm 90 kèo có giá hai cửa (90 sau khi áp, 0 trước khi áp – giữ nguyên).
Nhóm: bị chặn 6 • A/B giữ (lệch ≤ 8) 10 • sát ngưỡng 6–8 điểm 6
  chặn: PL875 Arsenal (Nhà) – Ipswich Town (Khách) • hc @1.901 lệch 14.5 • B → C+
  chặn: PL880 Arsenal (Nhà) – Ipswich Town (Khách) • btts @2.16 lệch 9.8 • B → C+
  chặn: PL883 Arsenal (Nhà) – Ipswich Town (Khách) • hc_h1 @1.735 lệch 9.2 • B → C+
  chặn: PL895 Liverpool (Nhà) – Coventry City (Khách) • hc @1.98 lệch 10.3 • B → C+
  chặn: SA157 Cagliari (Nhà) – Genoa (Khách) • tgk @2.09 lệch 10.9 • B → C+
  chặn: SA202 Torino (Nhà) – Venezia (Khách) • chc @1.98 lệch 9.4 • B → C+
ĐÚNG – quy tắc lệch thị trường chấm đúng A1 ở mọi kèo sau khi áp.
```

## Nhật ký nguyên văn của bộ máy

Giữ cả nhãn bị rút ngắn khi máy in. Bảng C+/C có R nằm sau các dòng R ĐỀ XUẤT 46. Khối QUANT B cuối nhật ký chỉ theo dõi trên giấy.

```text
Biến động giá: chưa lập được nhật ký Fulham (Nhà) – Arsenal (Khách) – ValueError
[mục 44] sổ La Liga thêm 0 trận
[Anti] 3 gói, 12 trận; giá Pinnacle bàn từ gói: ['LL Levante – Valencia', 'LL Rayo Vallecano – Atlético Madrid', 'PL Arsenal – Ipswich Town', 'PL Brentford – Crystal Palace', 'PL Brighton & Hove Albion – Manchester United', 'PL Leeds United – Everton', 'PL Liverpool – Coventry City', 'PL Nottingham Forest – Fulham', 'PL Sunderland – Hull City', 'SA Cagliari – Genoa', 'SA Fiorentina – Lazio', 'SA Torino – Venezia']
Biến động giá: chưa lập được nhật ký Fulham (Nhà) – Arsenal (Khách) – ValueError
Mục 9(g)/36 ghi chú C1 → 'Serie A'!C1:
Theo dõi ĐANG THỬ (mục 36: Shadow, nhãn giá, lý do đổi tier – không đổi tier, không vào tiền mặc định) ngày 02/01/2027:
• SHADOW Torino – Venezia: Chấp góc FT Venezia +1 góc FT – công thức B → C+ (8: lệch thị trường 9.4 điểm > 8)
CỔNG ĐẠT – 0 lỗi • 02/01/2027 • 132 kèo
Mã quy chuẩn 643d1567c1c1 • 132 kèo • 12 trận • kế hoạch ghi 12756 ô → results/ke_hoach_ghi_02-01.json
PL 420 03:00 Leeds United (Nhà) – Everton (Khách) chc 1.813 B 1 
PL 885 22:00 Brentford (Nhà) – Crystal Palace (Khách) hc 2.04 B 1 
PL 896 22:00 Liverpool (Nhà) – Coventry City (Khách) tot 1.935 B 2 
PL 903 22:00 Liverpool (Nhà) – Coventry City (Khách) hc_h1 2.02 B 1 
PL 904 22:00 Liverpool (Nhà) – Coventry City (Khách) tot_h1 1.833 B  
PL 915 22:00 Sunderland (Nhà) – Hull City (Khách) hc 1.833 B 2 
PL 924 22:00 Sunderland (Nhà) – Hull City (Khách) tot_h1 2.1 A 1 
LL 391 20:00 Rayo Vallecano (Nhà) – Atlético Madrid ( tot 1.962 B 1 
SA 159 18:30 Cagliari (Nhà) – Genoa (Khách) tot_h1 1.781 B 1 
SA 161 21:00 Fiorentina (Nhà) – Lazio (Khách) tot 2.0 B 1 
R ĐỀ XUẤT 46 PL420 03:00 Leeds United (Nhà) – Everton (Khách) Everton +2 góc FT @1,813 • tier B: 0,6R (15 × EV 6,8% ÷ 0,813 × 0,5 (chấp góc))
R ĐỀ XUẤT 46 PL885 22:00 Brentford (Nhà) – Crystal Palace (Khác Crystal Palace +0,75 @2,04 • tier B: 1,1R (15 × EV 7,4% ÷ 1,04)
R ĐỀ XUẤT 46 PL896 22:00 Liverpool (Nhà) – Coventry City (Khách Xỉu 3,5 bàn @1,935 • tier B: 1,3R (15 × EV 7,9% ÷ 0,935)
R ĐỀ XUẤT 46 PL903 22:00 Liverpool (Nhà) – Coventry City (Khách Coventry City +0,75 H1 @2,02 • tier B: 1,5R (15 × EV 10,3% ÷ 1,02)
R ĐỀ XUẤT 46 PL904 22:00 Liverpool (Nhà) – Coventry City (Khách Xỉu 1,5 bàn H1 @1,833 • tier B: 0,9R (15 × EV 5,2% ÷ 0,833)
R ĐỀ XUẤT 46 PL915 22:00 Sunderland (Nhà) – Hull City (Khách) Hull City +0,5 @1,833 • tier B: 1,5R (15 × EV 8,2% ÷ 0,833)
R ĐỀ XUẤT 46 PL924 22:00 Sunderland (Nhà) – Hull City (Khách) Tài 1 bàn H1 @2,1 • tier A: 1,4R (15 × EV 10,1% ÷ 1,1)
R ĐỀ XUẤT 46 LL391 20:00 Rayo Vallecano (Nhà) – Atlético Madrid Tài 2,75 bàn @1,962 • tier B: 0,8R (15 × EV 5,1% ÷ 0,962)
R ĐỀ XUẤT 46 SA159 18:30 Cagliari (Nhà) – Genoa (Khách) Tài 0,75 bàn H1 @1,781 • tier B: 1,2R (15 × EV 6% ÷ 0,781)
R ĐỀ XUẤT 46 SA161 21:00 Fiorentina (Nhà) – Lazio (Khách) Tài 3 bàn @2 • tier B: 1,1R (15 × EV 7,5% ÷ 1)
BẢNG R KÈO C+ VÀ C
| Trận | C+ | C |
|---|---|---|
| Cagliari – Genoa | Tài 4,5 góc Genoa @2,09 • 0,8R; Xỉu 4 góc H1 @1,971 • 0,4R | Genoa +0,5 góc FT @1,877 • 0,2R; Tài 2 bàn @1,893 • 0,1R |
| Rayo Vallecano – Atlético Madrid | Rayo Vallecano +0,75 @2,01 • 0,8R | Không có |
| Fiorentina – Lazio | Lazio -0,25 @1,794 • 0,3R | Không có |
| Torino – Venezia | Venezia +1 góc FT @1,98 • 0,5R | Tài 3,5 góc Venezia @1,704 • 0,4R; Tài 2,5 bàn @2,06 • 0,1R; Torino 0 H1 @1,671 • 0,1R |
| Arsenal – Ipswich Town | Ipswich Town +2 @1,901 • 0,8R; BTTS Có @2,16 • 0,8R; Ipswich Town +1 H1 @1,735 • 0,8R | Không có |
| Liverpool – Coventry City | Coventry City +1,75 @1,98 • 0,8R | Không có |
| Nottingham Forest – Fulham | Fulham +0,5 @1,926 • 0,4R | Không có |
| Sunderland – Hull City | Không có | BTTS Có @2,02 • 0,2R |
| Levante – Valencia | Levante 0 @1,909 • 0,4R; Tài 2,5 bàn @2 • 0,4R | BTTS Có @1,763 • 0,2R |

Tổng R: C+ 7,2R • C 1,3R
R THỬ KÈO C+ VÀ C (ĐANG THỬ, không thay R đề xuất): giảm 6/19 kèo, các kèo còn lại giữ R
- Cagliari – Genoa, Genoa +0,5 góc FT • C: GIẢM còn 0,1R (R đề xuất 0,2R) • Điểm xấu: kèo chấp góc tier A/B tới nay 4 thắng 15 thua, lỗ 11,2R
- Rayo Vallecano – Atlético Madrid, Rayo Vallecano +0,75 • C+: GIẢM còn 0,4R (R đề xuất 0,8R) • Điểm xấu: lời dự kiến tới 20%, cao bất thường, dễ là máy tính sai; thuộc nhóm kèo từng thua nhiều: La Liga cầm đội yếu ở chấp bàn • Điểm tốt: kèo chấp bàn tier A/B tới nay 38 thắng 14 thua, lãi 20,0R
- Torino – Venezia, Venezia +1 góc FT • C+: GIẢM còn 0,3R (R đề xuất 0,5R) • Điểm xấu: thuộc nhóm kèo từng thua nhiều: chấp góc cầm đội yếu, đội mạnh đá sân nhà; kèo chấp góc tier A/B tới nay 4 thắng 15 thua, lỗ 11,2R • Điểm tốt: máy tính 66% và phong độ 15 trận 55%, đều cao hơn mức 48% của giá
- Arsenal – Ipswich Town, BTTS Có • C+: GIẢM còn 0,4R (R đề xuất 0,8R) • Điểm xấu: lời dự kiến tới 16%, cao bất thường, dễ là máy tính sai; kèo hai đội ghi bàn tier A/B tới nay 0 thắng 3 thua, lỗ 3,0R • Điểm tốt: máy tính 57% và phong độ 15 trận 54%, đều cao hơn mức 44% của giá
- Sunderland – Hull City, BTTS Có • C: GIẢM còn 0,1R (R đề xuất 0,2R) • Điểm xấu: kèo hai đội ghi bàn tier A/B tới nay 0 thắng 3 thua, lỗ 3,0R
- Levante – Valencia, BTTS Có • C: GIẢM còn 0,1R (R đề xuất 0,2R) • Điểm xấu: kèo hai đội ghi bàn tier A/B tới nay 0 thắng 3 thua, lỗ 3,0R
Biến động giá: chưa giữ được giá PL5795600 – OSError
Biến động giá: chưa giữ được giá PL5795596 – OSError
Biến động giá: chưa giữ được giá PL5795603 – OSError
Biến động giá: chưa giữ được giá PL5795604 – OSError
Biến động giá: chưa giữ được giá LL5868187 – OSError
Biến động giá: chưa giữ được giá PL5795598 – OSError
Biến động giá: chưa giữ được giá PL5795601 – OSError
Biến động giá: chưa giữ được giá SA5749808 – OSError
Biến động giá: chưa giữ được giá SA5749802 – OSError
Biến động giá: chưa giữ được giá LL5868184 – OSError
Biến động giá: chưa giữ được giá PL5795597 – OSError
Biến động giá: chưa giữ được giá SA5749804 – OSError
CỜ ODDS LẠ (ĐANG THỬ, không đổi tier) PL420 03:00 Leeds United (Nhà) – Everton (Khách) Everton +2 góc FT • tier B: chấp góc cầm đội yếu, đội mạnh đá sân nhà
R THỬ (ĐANG THỬ, không thay R đề xuất) PL420 03:00 Leeds United (Nhà) – Everton (Khách) Everton +2 góc FT • tier B: GIẢM còn 0,3R (R đề xuất 0,6R) • Điểm xấu: thuộc nhóm kèo từng thua nhiều: chấp góc cầm đội yếu, đội mạnh đá sân nhà; kèo chấp góc tier A/B tới nay 4 thắng 15 thua, lỗ 11,2R • Điểm tốt: máy tính 60% và phong độ 15 trận 63%, đều cao hơn mức 52% của giá
GIÁ TỐI THIỂU (ĐANG THỬ, không đổi tier/R) PL885 22:00 Brentford (Nhà) – Crystal Palace (Khác Crystal Palace +0,75 • tier B: vào từ 2,17 • cao nhất đang có 2,10 1xBet → CHƯA ĐỦ GIÁ
R THỬ (ĐANG THỬ, không thay R đề xuất) PL885 22:00 Brentford (Nhà) – Crystal Palace (Khác Crystal Palace +0,75 • tier B: GIỮ 1,1R • Điểm tốt: máy tính 56% và phong độ 15 trận 54%, đều cao hơn mức 47% của giá; kèo chấp bàn tier A/B tới nay 38 thắng 14 thua, lãi 20,0R
GIÁ TỐI THIỂU (ĐANG THỬ, không đổi tier/R) PL896 22:00 Liverpool (Nhà) – Coventry City (Khách Xỉu 3,5 bàn • tier B: vào từ 2,07 • cao nhất đang có 1,97 1xBet → CHƯA ĐỦ GIÁ
R THỬ (ĐANG THỬ, không thay R đề xuất) PL896 22:00 Liverpool (Nhà) – Coventry City (Khách Xỉu 3,5 bàn • tier B: GIỮ 1,3R • Điểm tốt: máy tính 63% và phong độ 15 trận 53%, đều cao hơn mức 49% của giá; kèo Tài/Xỉu bàn tier A/B tới nay 18 thắng 14 thua, lãi 4,5R
R THỬ (ĐANG THỬ, không thay R đề xuất) PL903 22:00 Liverpool (Nhà) – Coventry City (Khách Coventry City +0,75 H1 • tier B: GIỮ 1,5R • Điểm tốt: máy tính 64% và phong độ 15 trận 50%, đều cao hơn mức 47% của giá • Điểm xấu: 5 trận gần nhất ít ăn cửa này
R THỬ (ĐANG THỬ, không thay R đề xuất) PL904 22:00 Liverpool (Nhà) – Coventry City (Khách Xỉu 1,5 bàn H1 • tier B: GIỮ 0,9R • Điểm tốt: máy tính 62% và phong độ 15 trận 57%, đều cao hơn mức 51% của giá • Điểm xấu: kèo Tài/Xỉu bàn H1 tier A/B tới nay 1 thắng 2 thua, lỗ 1,6R
NGHI BỊP (ĐANG THỬ, không đổi tier/R) PL915 22:00 Sunderland (Nhà) – Hull City (Khách) Hull City +0,5 • tier B: phong độ ăn kèo 73%, giá nhà cái chỉ cho 53%
GIÁ TỐI THIỂU (ĐANG THỬ, không đổi tier/R) PL915 22:00 Sunderland (Nhà) – Hull City (Khách) Hull City +0,5 • tier B: vào từ 1,95 • cao nhất đang có 1,85 bet365 → CHƯA ĐỦ GIÁ
R THỬ (ĐANG THỬ, không thay R đề xuất) PL915 22:00 Sunderland (Nhà) – Hull City (Khách) Hull City +0,5 • tier B: GIỮ 1,5R • Điểm tốt: máy tính 61% và phong độ 15 trận 63%, đều cao hơn mức 53% của giá; kèo chấp bàn tier A/B tới nay 38 thắng 14 thua, lãi 20,0R
R THỬ (ĐANG THỬ, không thay R đề xuất) PL924 22:00 Sunderland (Nhà) – Hull City (Khách) Tài 1 bàn H1 • tier A: GIỮ 1,4R • Điểm tốt: máy tính 57% và phong độ 15 trận 55%, đều cao hơn mức 45% của giá • Điểm xấu: kèo Tài/Xỉu bàn H1 tier A/B tới nay 1 thắng 2 thua, lỗ 1,6R
GIÁ TỐI THIỂU (ĐANG THỬ, không đổi tier/R) LL391 20:00 Rayo Vallecano (Nhà) – Atlético Madrid Tài 2,75 bàn • tier B: vào từ 2,06 • cao nhất đang có 1,97 1xBet → CHƯA ĐỦ GIÁ
R THỬ (ĐANG THỬ, không thay R đề xuất) LL391 20:00 Rayo Vallecano (Nhà) – Atlético Madrid Tài 2,75 bàn • tier B: GIỮ 0,8R • Điểm tốt: kèo Tài/Xỉu bàn tier A/B tới nay 18 thắng 14 thua, lãi 4,5R • Điểm xấu: phong độ 15 trận chỉ 44%, thấp hơn mức 50% của giá
R THỬ (ĐANG THỬ, không thay R đề xuất) SA159 18:30 Cagliari (Nhà) – Genoa (Khách) Tài 0,75 bàn H1 • tier B: GIỮ 1,2R • Điểm tốt: máy tính 64% và phong độ 15 trận 58%, đều cao hơn mức 54% của giá • Điểm xấu: kèo Tài/Xỉu bàn H1 tier A/B tới nay 1 thắng 2 thua, lỗ 1,6R
NGHI BỊP (ĐANG THỬ, không đổi tier/R) SA161 21:00 Fiorentina (Nhà) – Lazio (Khách) Tài 3 bàn • tier B: phong độ ăn kèo 67%, giá nhà cái chỉ cho 49%
GIÁ TỐI THIỂU (ĐANG THỬ, không đổi tier/R) SA161 21:00 Fiorentina (Nhà) – Lazio (Khách) Tài 3 bàn • tier B: vào từ 2,09 • cao nhất đang có 2,03 1xBet → CHƯA ĐỦ GIÁ
R THỬ (ĐANG THỬ, không thay R đề xuất) SA161 21:00 Fiorentina (Nhà) – Lazio (Khách) Tài 3 bàn • tier B: GIỮ 1,1R • Điểm tốt: máy tính 55% và phong độ 15 trận 58%, đều cao hơn mức 49% của giá; kèo Tài/Xỉu bàn tier A/B tới nay 18 thắng 14 thua, lãi 4,5R
ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL855 03:00 Leeds United – Everton: Leeds United mô phỏng 100đ (Gabriel Gudmundsson nghi ngờ −0,4đ) • Everton mô phỏng 100đ
ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL865 19:30 Brighton & Hove Albion – Manchester United: Brighton & Hove Albion mô phỏng 100đ • Manchester United mô phỏng 96đ (Leny Yoro vắng −2,9đ, Matheus Cunha nghi ngờ −1,1đ)
ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL875 22:00 Arsenal – Ipswich Town: Arsenal mô phỏng 100đ (Jurriën Timber nghi ngờ −0,3đ) • Ipswich Town mô phỏng 97đ (Exequiel Palacios vắng −1,9đ)
ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL885 22:00 Brentford – Crystal Palace: Brentford mô phỏng 100đ • Crystal Palace mô phỏng 97đ (Jean-Philippe Mateta vắng −3,1đ)
ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL895 22:00 Liverpool – Coventry City: Liverpool mô phỏng 97đ (Bradley Barcola nghi ngờ −1,4đ, Virgil van Dijk nghi ngờ −1,3đ) • Coventry City mô phỏng 96đ (Jack Rudoni nghi ngờ −3,9đ)
ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL905 22:00 Nottingham Forest – Fulham: Nottingham Forest mô phỏng 97đ (Xaver Schlager nghi ngờ −1,6đ, Jair Cunha nghi ngờ −1,4đ) • Fulham mô phỏng 92đ (Joshua King vắng −3,0đ, Oscar Bobb vắng −2,5đ)
ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL915 22:00 Sunderland – Hull City: Sunderland mô phỏng 98đ (Enzo Le Fée nghi ngờ −2,0đ, Brian Brobbey vắng −0,6đ) • Hull City mô phỏng 94đ (Oli McBurnie vắng −4,2đ, Nobel Mendy nghi ngờ −1,4đ)
ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) LL390 20:00 Rayo Vallecano – Atlético Madrid: Rayo Vallecano mô phỏng 100đ (Florian Lejeune nghi ngờ −0,3đ) • Atlético Madrid mô phỏng 98đ (Álex Baena nghi ngờ −1,9đ)
ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) LL600 22:15 Levante – Valencia: Levante mô phỏng 96đ (Nacho Pérez vắng −1,3đ, Manuel Sánchez vắng −1,2đ) • Valencia mô phỏng 100đ
ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) SA150 18:30 Cagliari – Genoa: Cagliari mô phỏng 100đ • Genoa mô phỏng 98đ (Junior Messias vắng −2,4đ)
ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) SA160 21:00 Fiorentina – Lazio: Fiorentina mô phỏng 98đ (João Mário nghi ngờ −0,6đ, Pote nghi ngờ −0,4đ) • Lazio mô phỏng 97đ (Kenneth Taylor nghi ngờ −2,0đ)
ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) SA170 21:00 Torino – Venezia: Torino mô phỏng 95đ (Ardian Ismajli vắng −2,6đ, Rolando Mandragora vắng −2,6đ) • Venezia mô phỏng 97đ (Juan Jesus vắng −3,2đ)
SHADOW 36 (ĐANG THỬ) SA202 21:00 Torino (Nhà) – Venezia (Khách): 👁 SHADOW (ĐANG THỬ – mục 36): Chấp góc FT Venezia +1 góc FT @1,98 – công thức đạt B, hạ còn C+ chỉ vì 8: lệch thị trường 9.4 điểm > 8 • EV 13,5% • không vào A/B, R đề xuất chỉ ghi trên Sheet, Nam tự quyết vào tiền lẻ hay theo dõi
QUANT B • CHẠY THỬ (chỉ trên giấy, không phải kèo để vào)
• 20:00 Rayo Vallecano – Atlético Madrid: Rayo Vallecano +0,75 @2,01 • Quant B CHỌN
• 21:00 Fiorentina – Lazio: Lazio -0,25 @1,794 • Quant B không chọn, chỉ đo giá
• 22:00 Arsenal – Ipswich Town: Ipswich Town +2 @1,901 • Quant B CHỌN
• 22:00 Brentford – Crystal Palace: Crystal Palace +0,75 @2,04 • Quant B không chọn, chỉ đo giá
• 22:00 Liverpool – Coventry City: Coventry City +1,75 @1,98 • Quant B CHỌN
• 22:00 Nottingham Forest – Fulham: Fulham +0,5 @1,926 • Quant B không chọn, chỉ đo giá
• 22:00 Sunderland – Hull City: Hull City +0,5 @1,833 • Quant B CHỌN
• 22:15 Levante – Valencia: Levante 0 @1,909 • Quant B không chọn, chỉ đo giá
Tới nay: 5/150 kèo đo xong, giá dịch về phía máy trung bình −0,0%. Đang đo, chưa kết luận. Kèo Quant B chọn: 2 thắng, 1 thua, 0 hoàn, +1,05R nếu vào 1R mỗi kèo.
Quant B, đủ loại kèo, chọn trên giấy theo giá tốt nhất (dự kiến, chỉ tính khi chốt T−20):
• 18:30 Cagliari – Genoa: Xỉu 4 góc H1 @2,06 1xBet (giá hợp lý 1,988), Tài 9 góc FT @1,901 Pinnacle (giá hợp lý 1,847)
• 20:00 Rayo Vallecano – Atlético Madrid: Xỉu 4,5 góc Rayo Vallecano @1,99 Pinnacle (giá hợp lý 1,912), Atlético Madrid -1 góc FT @2,07 Pinnacle (giá hợp lý 1,99)
• 22:15 Levante – Valencia: Valencia +1 góc FT @1,99 Pinnacle (giá hợp lý 1,946)
• Không có kèo nào đủ lời: Leeds United – Everton, Brighton & Hove Albion – Manchester United, Fiorentina – Lazio, Torino – Venezia, Arsenal – Ipswich Town, Brentford – Crystal Palace, Liverpool – Coventry City, Nottingham Forest – Fulham, Sunderland – Hull City.
• Đã soi 10 loại kèo mỗi trận ở Pinnacle, 1xBet, Stake; Brighton & Hove Albion – Manchester United thiếu số góc cả trận, góc đội nhà, góc đội khách, chấp góc, góc H1; Arsenal – Ipswich Town thiếu số góc cả trận, góc đội nhà, góc đội khách, chấp góc, góc H1; Brentford – Crystal Palace thiếu số góc cả trận, góc đội nhà, góc đội khách, chấp góc, góc H1; Liverpool – Coventry City thiếu số góc cả trận, góc đội nhà, góc đội khách, chấp góc, góc H1; Nottingham Forest – Fulham thiếu số góc cả trận, góc đội nhà, góc đội khách, chấp góc, góc H1; Sunderland – Hull City thiếu số góc cả trận, góc đội nhà, góc đội khách, chấp góc, góc H1.
```

## Claude kiểm, 30/12 23:15

- Fiorentina: `lineup.team_report` ghép bằng tên gốc có bí danh (`ten_goc`), nên Valde/Valdepeñas và Pote/Pedro Gonçalves về đúng một cầu thủ (Valde vắng, Pote nghi ngờ). Chỉ số đội hình, tier và R không đổi; chỉ số người vắng ở ô chữ đếm dư. Kế hoạch giữ nguyên.
- Luồng 03 đã ghi 12.756 ô, 0 ô lệch. Cổng chạy lại trên bản đọc Sheet thật với kế hoạch rỗng: ĐẠT 0 lỗi.
- Trọng tài, Elo: Anti đối chiếu khớp hết; La Liga chưa công bố trọng tài.
