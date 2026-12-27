# Biên bản Codex · PL và PT · 31/12/2026 giờ Việt Nam

**ĐẠT 0 lỗi** · 8/8 trận, 88 dòng, 8.478 ô dự kiến. Có 45 kèo đủ giá hai cửa (1 A, 3 B, 6 C+, 35 C). BỎ 43 kèo thiếu giá (§40c). Phân tích trước trận, chưa chốt T−20. Không ghi Google Sheet.

Đã đọc toàn văn A1 §0–46. Mã `643d1567c1c1` khớp bộ máy và metadata 9 tab. Phiên Codex dựa trên GPT-6. Cấu hình §32(f) trong registry là `gpt-6.3-astra`, mức `high`, không có xác nhận riêng về mã triển khai của phiên. Không chạy lại riêng 354 ca 01 đã báo đạt.

**Kiểm tra** · 2 gói Anti trước trận qua C33. Audit bản mô phỏng từ `doc_lai_31-12.json` + `ke_hoach_ghi_31-12.json` đạt 0 lỗi trên 88 dòng, gồm phong độ, trọng tài và hiển thị. `kiem_lech_tt.py` xác nhận 45/45 đúng quy tắc, 3 B → C+ do lệch trên 8 điểm, 4 A/B giữ nguyên. Không có lỗi cổng hay lỗi bộ máy được ghi nhận.

## Kèo chính (A/B) · Ưu tiên từng trận

| Giờ VN | Trận | Ưu tiên 1 | Ưu tiên 2 |
|---|---|---|---|
| 02:30 | Coventry City – Brentford | KHÔNG VÀO | — |
| 02:30 | Crystal Palace – AFC Bournemouth | KHÔNG VÀO | — |
| 02:30 | Fulham – Arsenal | KHÔNG VÀO | — |
| 02:30 | Manchester United – Sunderland | KHÔNG VÀO | — |
| 02:30 | Newcastle United – Nottingham Forest | KHÔNG VÀO | — |
| 03:15 | Aston Villa – Liverpool | BTTS Không @3,05 · A · 0,8R | Tài 5,5 góc Liverpool @1,99 · B · 1,2R |
| 03:15 | Ipswich Town – Chelsea | KHÔNG VÀO | — |
| 03:15 | Estoril – Alverca | Xỉu 1 bàn H1 @2,04 · B · 0,9R | Alverca 0 FT @1,962 · B · 0,9R |

**R ĐỀ XUẤT 46** · A/B 3,8R, C+ 4R, C 0,8R. Tổng 8,6R để đo RR. Kèo C+/C có R vẫn nằm ngoài Ưu tiên. Hai dòng Shadow dưới đây không cộng R riêng. Chưa có bằng chứng bảo đảm lợi nhuận.

**CỜ ODDS LẠ (ĐANG THỬ)** · Không có.

CỜ ĂN MAY (ĐANG THỬ, không đổi tier) PT280 03:15 Estoril (Nhà) – Alverca (Khách) Alverca 0 • tier B: đội được chọn +0,3 bàn/trận so với mức sút trúng đích, đối thủ −1,0, lệch +1,2

**Shadow theo dõi (ĐANG THỬ, §36)** · Fulham +1 FT @2,06 (lệch 9,0 điểm) và Tài 5 góc H1 Aston Villa – Liverpool @1,926 (8,4 điểm). Cả hai B → C+. Sunderland +1 FT lệch 11,0 điểm, vượt khoảng theo dõi.

## Đọc bảng và đối chiếu nguồn

- Giá ngày **27/12/2026**, giờ VN, giữ độ chính xác gốc. **Anti** là Pinnacle qua gói trước trận, **Arcadia** là Pinnacle Arcadia guest do máy lấy. Cả 45 cặp giá và mốc khớp gói. Chưa có hai lần giá đủ để kết luận biến động §14(1), §16(c1)(d).
- **C39.2** có 39 cảnh báo, gồm 24 thiếu giá web đối chiếu, 14 thiếu cả hai phía và 1 lệch BTTS Manchester United – Sunderland (bet365 1,80/1,95 so với Pinnacle 1,714/2,13).
- **XS mô hình** ghi theo cửa chọn ở giá thực, bằng (1 + EV mô hình) / giá. Số trong ngoặc là `pm` của hồ sơ khi khác sau làm tròn do hoàn hoặc ăn/thua nửa. **EV** là EV tổng hợp dùng xếp tier. §8 ghi tier ban đầu hoặc lý do dừng ở C. Mũi tên chỉ bước hạ.
- **H2H §31** ghi số lần có lãi tương đương trên mẫu tính được, toàn mẫu / cùng sân, loại hoàn khỏi mẫu tính tỷ lệ. Cờ chỉ để đọc. Dòng **BỎ** để trống cửa, mốc, giá, EV và R. Phần tham chiếu chỉ phục vụ XS và H2H, không tính RR. Thẻ còn thiếu giá cho T1, khóa A/B (§5, 24, 29).
- **Anti ↔ máy** đã so 239 lượt trận của 16 đội theo ID, sân, đối thủ, giờ, bàn và góc H1/FT, thẻ, xG, sút và trúng đích. Đã so 8 trọng tài, 61 trận đối đầu theo giới hạn 10/cặp, trong đó 40 trận thuộc 5 năm. Khớp ngoài các lưu ý dưới từng trận. Giữ số máy.
- **Lực lượng** theo FotMob và Anti. XI dự kiến từ Anti (PL 07:00:18, PT 07:05:18 ngày 27/12), chưa có XI chính thức. “Khớp” so với mô phỏng §27. Khi máy ghép chưa đủ 11 tên, chỉ số dựa trên mô phỏng. ĐIỂM ĐỘI HÌNH, các cờ và Shadow đều ĐANG THỬ, không đổi tier.

**Lưu ý lịch** · Dữ liệu chụp trước Coventry – Chelsea, Manchester United – Nottingham Forest và Crystal Palace – Arsenal ở vòng 17. Phong độ và lực lượng 6 đội này chưa phản ánh các trận đó. XI dự kiến của cả Aston Villa và Chelsea cùng ghi Emiliano Martínez, cần xác minh khi công bố đội hình.

## 1. 02:30 · PL · Coventry City – Brentford

Coventry có 6/8 trận sân nhà không thua quá một bàn, nhưng lợi thế sau khi co mẫu chưa đủ lên C+. Brentford hơn 159 Elo gốc.

**Phong độ T-H-B** · Coventry City 15 trận, 5-1-9, bàn 17-31 (cùng sân 4-0-4, bàn 12-17) · Brentford 15 trận, 5-7-3, bàn 25-16 (cùng sân 2-4-1, bàn 11-7). Nguy cơ xoay tua ở Coventry City.

- **Coventry City** · chấn thương Josh Eccles, Haji Wright, Taiwo Awoniyi, Luke Woolfenden · treo giò không · nghi ngờ Jack Rudoni.  
  XI dự kiến 3-4-2-1 (khớp 9/11) · Carl Rushworth, Milan van Ewijk, Bobby Thomas, Liam Kitching, Stephen Mfuni, Victor Torp, Matt Grimes, Tatsuhiro Sakamoto, Jack Rudoni, Ephron Mason-Clark, Brandon Thomas-Asante.
- **Brentford** · chấn thương Aaron Hickey, Jannik Schuster, Nathan Collins, Rico Henry, Callum Wilson · treo giò không · nghi ngờ không.  
  XI dự kiến 4-2-3-1 (khớp 9/11) · Caoimhín Kelleher, Michael Kayode, Sepp van den Berg, Kristoffer Ajer, Keane Lewis-Potter, Yehor Yarmoliuk, Vitaly Janelt, Dango Ouattara, Mikkel Damsgaard, Kevin Schade, Igor Thiago.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL785 02:30 Coventry City – Brentford: Coventry City mô phỏng 96đ (Jack Rudoni nghi ngờ −3,5đ) • Brentford mô phỏng 100đ

**Trọng tài** · Josh Smith, 12 tháng, 45 trận, 3,98 vàng/trận so với giải 3,81, 4 đỏ, 21,82 lỗi/trận, TRUNG BÌNH. CÂN BẰNG (chênh 94), hệ số thẻ ×1,00.  
H2H 5 năm · 0 trận • Coventry City 0T-0H-0B • H2H MỎNG

**Anti ↔ máy** · Khớp phong độ, trọng tài và H2H trong phạm vi so.

| Dòng | Cửa và mốc | Giá | Nguồn, giờ VN | XS mô hình | EV | Tier | R §46 | Xếp tier | H2H toàn bộ / cùng sân |
|---|---|---:|---|---:|---:|---|---:|---|---|
| PL785 | Coventry City +0,5 FT | 2,02 | Anti 06:58:25 | 52,7% | 2,1% | C | 0,1R | §8 mẫu co < hòa vốn + 3 đ | Không có |
| PL786 | Xỉu 3 bàn FT | 1,855 | Anti 06:58:25 | 53,5% (52,6%) | -2,7% | C | 0R | §8 mô hình ngược chiều | Không có |
| PL790 | BTTS Không | 2,35 | Arcadia 07:10:57 | 39,9% | -3,5% | C | 0R | §8 mô hình ngược chiều | Không có |
| PL793 | Coventry City +0,25 H1 | 1,917 | Arcadia 07:10:57 | 54,9% (54,4%) | -3,0% | C | 0R | §8 mẫu ≤ thị trường | Không có |
| PL794 | Xỉu 1,25 bàn H1 | 1,82 | Arcadia 07:10:57 | 54,8% (53,9%) | -6,2% | C | 0R | §8 mô hình ngược chiều | Không có |

**BỎ vì thiếu giá · C · §40(c)**

| Dòng | Thị trường | Mốc tham chiếu §31 | XS tham chiếu | H2H toàn bộ / cùng sân |
|---|---|---|---:|---|
| PL787 | Góc FT | Tài 8,5 | 47,4% | chưa có số liệu góc/thẻ từng trận |
| PL788 | Góc H1 | Tài 3,5 | 53,5% | chưa có số liệu góc/thẻ từng trận |
| PL789 | Thẻ FT | Xỉu 3,5 | 49,8% | chưa có số liệu góc/thẻ từng trận |
| PL413 | Chấp góc FT | Brentford +0,5 | 55,4% | chưa có số liệu góc/thẻ từng trận |
| PL791 | Góc nhà FT | Xỉu 4,5 | 55,7% | chưa có số liệu góc/thẻ từng trận |
| PL792 | Góc khách FT | Xỉu 4,5 | 58,2% | chưa có số liệu góc/thẻ từng trận |

## 2. 02:30 · PL · Crystal Palace – AFC Bournemouth

Bournemouth thắng 5/7 trận sân khách trong mẫu. Chấp nửa bàn vẫn thiếu lợi thế ở giá hiện tại.

**Phong độ T-H-B** · Crystal Palace 15 trận, 2-5-8, bàn 22-35 (cùng sân 2-1-3, bàn 8-11) · AFC Bournemouth 15 trận, 9-2-4, bàn 25-15 (cùng sân 5-0-2, bàn 13-9). Nguy cơ xoay tua ở Crystal Palace, AFC Bournemouth.

- **Crystal Palace** · chấn thương Ben Chilwell, Jørgen Strand Larsen, Jean-Philippe Mateta, Chadi Riad, Honest Ahanor, Cheick Oumar Doucouré, Quinten Timber, Ismaïla Sarr · treo giò không · nghi ngờ Tyrick Mitchell.  
  XI dự kiến 3-4-2-1 (khớp 8/11) · Dean Henderson, Chris Richards, Axel Disasi, Jefferson Lerma, Óscar Mingueza, Adam Wharton, Daichi Kamada, Tyrick Mitchell, Darío Osorio, Yéremi Pino, Eddie Nketiah.
- **AFC Bournemouth** · chấn thương Alex Tóth, Juanlu Sánchez, Romain Faivre, Julian Araujo · treo giò không · nghi ngờ không.  
  XI dự kiến 4-2-3-1 (chỉ ghép được 9/11 tên, sơ bộ) · Djordje Petrović, Adam Smith, Bafodé Diakité, Marcos Senesi, Adrien Truffert, Tyler Adams, Alex Scott, Antoine Semenyo, Justin Kluivert, Marcus Tavernier, Evanilson.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL795 02:30 Crystal Palace – AFC Bournemouth: Crystal Palace mô phỏng 94đ (Jean-Philippe Mateta vắng −3,2đ, Jørgen Strand Larsen vắng −1,3đ) • AFC Bournemouth mô phỏng 100đ

**Trọng tài** · Andrew Kitchen, 12 tháng, 50 trận, 3,04 vàng/trận so với giải 3,81, 4 đỏ, 22,32 lỗi/trận, NHẸ TAY. CÂN BẰNG (chênh 2), hệ số thẻ ×1,00.  
H2H 5 năm · 8 trận • Crystal Palace 2T-3H-3B • TB 2,0 bàn • 10,0 góc • 4,6 thẻ • Cờ KHẮC TINH

**Anti ↔ máy** · H2H 31/12/2022 thiếu góc H1 trong Anti, máy bù ESPN 4 góc. Các phần còn lại khớp.

| Dòng | Cửa và mốc | Giá | Nguồn, giờ VN | XS mô hình | EV | Tier | R §46 | Xếp tier | H2H toàn bộ / cùng sân |
|---|---|---:|---|---:|---:|---|---:|---|---|
| PL795 | AFC Bournemouth -0,5 FT | 1,943 | Anti 06:58:25 | 48,1% | -2,8% | C | 0R | §8 mô hình ngược chiều | 3/8 (38%) / 1/4 (25%) |
| PL796 | Tài 2,75 bàn FT | 1,82 | Anti 06:58:25 | 58,5% (57,9%) | 0,3% | C | 0R | §8 EV < 2% | 1,5/8 (19%) / 1/4 (25%) |
| PL800 | BTTS Có | 1,581 | Arcadia 07:10:57 | 63,8% | -0,9% | C | 0R | §8 EV < 2% | 1/8 (12%) / 1/4 (25%) |
| PL803 | AFC Bournemouth -0,25 H1 | 2,01 | Arcadia 07:10:57 | 46,7% (46,8%) | -3,5% | C | 0R | §8 mô hình ngược chiều | 3/8 (38%) / 2/4 (50%) |
| PL804 | Tài 1,25 bàn H1 | 2,03 | Arcadia 07:10:57 | 51,9% (52,1%) | -3,1% | C | 0R | §8 mẫu ≤ thị trường | 3/8 (38%) / 1/4 (25%) |

**BỎ vì thiếu giá · C · §40(c)**

| Dòng | Thị trường | Mốc tham chiếu §31 | XS tham chiếu | H2H toàn bộ / cùng sân |
|---|---|---|---:|---|
| PL797 | Góc FT | Xỉu 10,5 | 55,5% | 4/8 (50%) / 1/4 (25%) |
| PL798 | Góc H1 | Tài 3,5 | 52,0% | 7/8 (88%) / 4/4 (100%) |
| PL799 | Thẻ FT | Xỉu 4,5 | 57,6% | 4/8 (50%) / 2/4 (50%) |
| PL414 | Chấp góc FT | Crystal Palace +3 | 56,3% | 4/7 (57%) / 3/4 (75%) |
| PL801 | Góc nhà FT | Xỉu 3,5 | 52,6% | 4/8 (50%) / 1/4 (25%) |
| PL802 | Góc khách FT | Xỉu 6,5 | 56,8% | 5/8 (62%) / 3/4 (75%) |

## 3. 02:30 · PL · Fulham – Arsenal

Fulham nhận một bàn FT nhưng mức lệch thị trường vượt trần. Cửa nhận nửa bàn H1 chưa qua ngưỡng riêng §41(c). XI dự kiến từ Sports Mole dùng 4-2-3-1, hồ sơ đội ghi 3-4-2-1.

**Phong độ T-H-B** · Fulham 15 trận, 2-7-6, bàn 13-23 (cùng sân 1-2-4, bàn 6-13) · Arsenal 15 trận, 8-6-1, bàn 28-17 (cùng sân 3-4-0, bàn 10-7). Nguy cơ xoay tua ở Fulham.

- **Fulham** · chấn thương Benjamin Lecomte, Ryan Sessegnon, Joshua King, Oscar Bobb · treo giò không · nghi ngờ Hugo Larsson, Emile Smith Rowe.  
  XI dự kiến 4-2-3-1 (chỉ ghép được 10/11 tên, sơ bộ) · Bernd Leno, Kenny Tete, David Affengruber, Jorge Cuenca, Antonee Robinson, Sander Berge, Shea Charles, Harry Wilson, Alex Iwobi, Kevin, Rodrigo Muniz.
- **Arsenal** · chấn thương không · treo giò không · nghi ngờ Bukayo Saka.  
  XI dự kiến 4-2-3-1 (khớp 7/11) · David Raya, Ben White, William Saliba, Gabriel Magalhães, Riccardo Calafiori, Bruno Guimarães, Declan Rice, Noni Madueke, Martin Ødegaard, Christos Tzolis, Kai Havertz.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL805 02:30 Fulham – Arsenal: Fulham mô phỏng 92đ (Joshua King vắng −3,0đ, Oscar Bobb vắng −2,5đ) • Arsenal mô phỏng 100đ

**Trọng tài** · Craig Pawson, 12 tháng, 41 trận, 3,46 vàng/trận so với giải 3,89, 5 đỏ, 22,17 lỗi/trận, NHẸ TAY. CHÊNH VỪA (chênh 187), hệ số thẻ ×0,92.  
H2H 5 năm · 8 trận • Fulham 1T-2H-5B • TB 2,8 bàn • 10,1 góc • 3,5 thẻ • Cờ KHẮC TINH, XEN KẼ TÀI/XỈU

**Anti ↔ máy** · Khớp phong độ, trọng tài và H2H trong phạm vi so.

| Dòng | Cửa và mốc | Giá | Nguồn, giờ VN | XS mô hình | EV | Tier | R §46 | Xếp tier | H2H toàn bộ / cùng sân |
|---|---|---:|---|---:|---:|---|---:|---|---|
| PL805 | Fulham +1 FT | 2,06 | Anti 06:58:25 | 59,5% (59,9%) | 14,9% | C+ | 0,8R | B → C+ · §8 lệch 9,0 đ > 8 | 3/5 (60%) / 2/3 (67%) |
| PL806 | Xỉu 2,75 bàn FT | 1,926 | Anti 06:58:25 | 51,4% (51,2%) | -1,8% | C | 0R | §8 mô hình ngược chiều | 2/8 (25%) / 2/4 (50%) |
| PL810 | BTTS Có | 1,847 | Arcadia 07:10:57 | 55,5% | 1,7% | C | 0R | §8 EV < 2% | 5/8 (62%) / 2/4 (50%) |
| PL813 | Fulham +0,5 H1 | 1,855 | Arcadia 07:10:57 | 61,0% | 6,8% | C+ | 0,6R | B → C+ · §41(c) EV < 8% | 5/8 (62%) / 3/4 (75%) |
| PL814 | Xỉu 1,25 bàn H1 | 1,714 | Arcadia 07:10:57 | 55,1% (53,7%) | -7,2% | C | 0R | §8 mô hình ngược chiều | 3,5/8 (44%) / 1,5/4 (38%) |

**BỎ vì thiếu giá · C · §40(c)**

| Dòng | Thị trường | Mốc tham chiếu §31 | XS tham chiếu | H2H toàn bộ / cùng sân |
|---|---|---|---:|---|
| PL807 | Góc FT | Tài 9,5 | 48,2% | 4/8 (50%) / 2/4 (50%) |
| PL808 | Góc H1 | Xỉu 4,5 | 55,6% | 5/8 (62%) / 3/4 (75%) |
| PL809 | Thẻ FT | Xỉu 3,5 | 60,7% | 3/8 (38%) / 2/4 (50%) |
| PL415 | Chấp góc FT | Arsenal +0,5 | 53,5% | 6/8 (75%) / 3/4 (75%) |
| PL811 | Góc nhà FT | Xỉu 4,5 | 50,5% | 6/8 (75%) / 2/4 (50%) |
| PL812 | Góc khách FT | Tài 4,5 | 50,0% | 6/8 (75%) / 3/4 (75%) |

## 4. 02:30 · PL · Manchester United – Sunderland

Manchester United lọt 37 bàn trong 15 trận. Sunderland +1 FT bị giới hạn do lệch thị trường, +0,5 H1 thiếu ngưỡng §41(c). Mẫu không ủng hộ đủ BTTS Có và Tài H1. Hai nguồn §27 lệch ở Sunderland, Chemsdine Talbi có tên trong XI dự kiến dù nằm trong danh sách vắng.

**Phong độ T-H-B** · Manchester United 15 trận, 2-4-9, bàn 19-37 (cùng sân 2-2-2, bàn 11-15) · Sunderland 15 trận, 3-6-6, bàn 12-20 (cùng sân 2-2-4, bàn 6-11). Nguy cơ xoay tua ở Manchester United.

- **Manchester United** · chấn thương Matthijs de Ligt, Leny Yoro, Carlos Baleba, Manuel Ugarte, Benjamin Šeško · treo giò không · nghi ngờ Lisandro Martínez, Bryan Mbeumo.  
  XI dự kiến 4-2-3-1 (khớp 7/11) · Senne Lammens, Noussair Mazraoui, Harry Maguire, Lisandro Martínez, Luke Shaw, Mason Mount, Kobbie Mainoo, Amad Diallo, Bruno Fernandes, Matheus Cunha, Joshua Zirkzee.
- **Sunderland** · chấn thương Brian Brobbey, Daniel Ballard, Alan Browne, Granit Xhaka, Chemsdine Talbi, Romaine Mundle · treo giò không · nghi ngờ Chris Rigg, Enzo Le Fée, Wilson Isidor.  
  XI dự kiến 3-4-2-1 (khớp 8/11) · Robin Roefs, Nordi Mukiele, Kevin Danso, Luke O'Nien, Reinildo, Jules Ahoka, Noah Sadiki, Trai Hume, Chemsdine Talbi, Enzo Le Fée, Wilson Isidor.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL815 02:30 Manchester United – Sunderland: Manchester United mô phỏng 94đ (Bryan Mbeumo nghi ngờ −2,1đ, Leny Yoro vắng −3,6đ) • Sunderland mô phỏng 97đ (Enzo Le Fée nghi ngờ −2,0đ, Brian Brobbey vắng −0,6đ)

**Trọng tài** · Stuart Attwell, 12 tháng, 43 trận, 4,72 vàng/trận so với giải 3,89, 3 đỏ, 22,49 lỗi/trận, CHẶT TAY. CHÊNH VỪA (chênh 158), hệ số thẻ ×1,00.  
H2H 5 năm · 2 trận • Manchester United 1T-1H-0B • TB 1,0 bàn • 9,0 góc • 4,0 thẻ • H2H MỎNG

**Anti ↔ máy** · Sunderland gặp Everton ngày 26/12, xG ghi–lọt 1,00–1,56 → 1,04–1,41. Các phần còn lại khớp.

| Dòng | Cửa và mốc | Giá | Nguồn, giờ VN | XS mô hình | EV | Tier | R §46 | Xếp tier | H2H toàn bộ / cùng sân |
|---|---|---:|---|---:|---:|---|---:|---|---|
| PL815 | Sunderland +1 FT | 1,847 | Anti 06:58:25 | 69,7% (68,9%) | 16,6% | C+ | 0,8R | B → C+ · §8 lệch 11,0 đ > 8 | 1/2 (50%) / 0/1 (0%) |
| PL816 | Tài 2,75 bàn FT | 1,833 | Anti 06:58:25 | 58,8% (58,3%) | -1,4% | C | 0R | §8 mẫu ≤ thị trường | 0/2 (0%) / 0/1 (0%) |
| PL820 | BTTS Có | 1,714 | Arcadia 07:10:57 | 65,0% | 4,5% | C | 0,2R | §8 mẫu ≤ thị trường | 0/2 (0%) / 0/1 (0%) |
| PL823 | Sunderland +0,5 H1 | 1,758 | Arcadia 07:10:57 | 65,7% | 7,6% | C+ | 0,8R | B → C+ · §41(c) EV < 8% | 1/2 (50%) / 0/1 (0%) |
| PL824 | Tài 1,25 bàn H1 | 2,05 | Arcadia 07:10:57 | 56,6% (56,8%) | 2,4% | C | 0,1R | §8 mẫu ≤ thị trường | 1/2 (50%) / 1/1 (100%) |

**BỎ vì thiếu giá · C · §40(c)**

| Dòng | Thị trường | Mốc tham chiếu §31 | XS tham chiếu | H2H toàn bộ / cùng sân |
|---|---|---|---:|---|
| PL817 | Góc FT | Xỉu 9,5 | 55,6% | 1/2 (50%) / 1/1 (100%) |
| PL818 | Góc H1 | Tài 3,5 | 53,3% | 1/2 (50%) / 0/1 (0%) |
| PL819 | Thẻ FT | Xỉu 5,5 | 56,3% | 2/2 (100%) / 1/1 (100%) |
| PL416 | Chấp góc FT | Sunderland +2,5 | 56,4% | 2/2 (100%) / 1/1 (100%) |
| PL821 | Góc nhà FT | Xỉu 5,5 | 53,7% | 1/2 (50%) / 1/1 (100%) |
| PL822 | Góc khách FT | Xỉu 3,5 | 54,7% | 1/2 (50%) / 1/1 (100%) |

## 5. 02:30 · PL · Newcastle United – Nottingham Forest

Forest chỉ thắng 1/8 trận sân khách. Cả 5 kèo có giá đều dưới ngưỡng EV của C+.

**Phong độ T-H-B** · Newcastle United 15 trận, 6-3-6, bàn 22-21 (cùng sân 2-2-4, bàn 9-11) · Nottingham Forest 15 trận, 4-6-5, bàn 17-20 (cùng sân 1-4-3, bàn 9-14). Nguy cơ xoay tua ở Newcastle United.

- **Newcastle United** · chấn thương Ewen Jaouen, Valentino Livramento · treo giò không · nghi ngờ Daniel Burn, Amar Dedić, Sven Botman.  
  XI dự kiến 4-2-3-1 (khớp 8/11) · Lukás Hornícek, Lewis Miley, Malick Thiaw, Sven Botman, Lewis Hall, Nico González, Jacob Ramsey, Jacob Murphy, Joelinton, Harvey Barnes, Yoane Wissa.
- **Nottingham Forest** · chấn thương Nicolò Savona, James McAtee, Chris Wood · treo giò không · nghi ngờ Nicolás Domínguez.  
  XI dự kiến 3-4-2-1 (chỉ ghép được 8/11 tên, sơ bộ) · Matz Sels, Nikola Milenković, Jair Cunha, Morato, Neco Williams, Nicolás Domínguez, Elliot Anderson, Luca Netz, Dilane Bakwa, Morgan Gibbs-White, Liam Delap.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL825 02:30 Newcastle United – Nottingham Forest: Newcastle United mô phỏng 98đ (Daniel Burn nghi ngờ −0,2đ) • Nottingham Forest mô phỏng 97đ (James McAtee vắng −2,8đ)

**Trọng tài** · Simon Hooper, 12 tháng, 35 trận, 4,49 vàng/trận so với giải 3,89, 2 đỏ, 21,74 lỗi/trận, CHẶT TAY. CHÊNH VỪA (chênh 126), hệ số thẻ ×1,00.  
H2H 5 năm · 9 trận • Newcastle United 6T-2H-1B • TB 3,4 bàn • 9,3 góc • 4,2 thẻ • Cờ KHẮC TINH

**Anti ↔ máy** · H2H 18/03/2023 thiếu góc H1 trong Anti, máy bù ESPN 3 góc. H2H 06/08/2022 thiếu góc H1 trong Anti, máy bù ESPN 7 góc. Các phần còn lại khớp.

| Dòng | Cửa và mốc | Giá | Nguồn, giờ VN | XS mô hình | EV | Tier | R §46 | Xếp tier | H2H toàn bộ / cùng sân |
|---|---|---:|---|---:|---:|---|---:|---|---|
| PL825 | Nottingham Forest +0,25 FT | 1,98 | Anti 06:58:25 | 54,1% (54,0%) | 0,5% | C | 0R | §8 mẫu ≤ thị trường | 2/9 (22%) / 1/4 (25%) |
| PL826 | Tài 2,5 bàn FT | 1,806 | Anti 06:58:25 | 53,5% | -3,8% | C | 0R | §8 mô hình ngược chiều | 5/9 (56%) / 2/4 (50%) |
| PL830 | BTTS Có | 1,658 | Arcadia 07:10:57 | 57,0% | -4,8% | C | 0R | §8 mô hình ngược chiều | 7/9 (78%) / 2/4 (50%) |
| PL833 | Nottingham Forest +0,25 H1 | 1,704 | Arcadia 07:10:57 | 59,9% (58,2%) | -1,7% | C | 0R | §8 EV < 2% | 4/9 (44%) / 1,5/4 (38%) |
| PL834 | Tài 1 bàn H1 | 1,714 | Arcadia 07:10:57 | 60,2% (57,3%) | -0,7% | C | 0R | §8 EV < 2% | 4/7 (57%) / 2/4 (50%) |

**BỎ vì thiếu giá · C · §40(c)**

| Dòng | Thị trường | Mốc tham chiếu §31 | XS tham chiếu | H2H toàn bộ / cùng sân |
|---|---|---|---:|---|
| PL827 | Góc FT | Tài 8,5 | 49,3% | 6/9 (67%) / 4/4 (100%) |
| PL828 | Góc H1 | Xỉu 4,5 | 61,7% | 5/9 (56%) / 1/4 (25%) |
| PL829 | Thẻ FT | Xỉu 5,5 | 52,4% | 6/9 (67%) / 3/4 (75%) |
| PL417 | Chấp góc FT | Nottingham Forest +1,5 | 53,8% | 4/9 (44%) / 1/4 (25%) |
| PL831 | Góc nhà FT | Xỉu 5,5 | 57,2% | 4/9 (44%) / 0/4 (0%) |
| PL832 | Góc khách FT | Tài 3,5 | 51,6% | 3/9 (33%) / 1/4 (25%) |

## 6. 03:15 · PL · Aston Villa – Liverpool

Máy đánh giá cửa **BTTS Không** có lợi thế ở giá 3,05. Cửa này chỉ đạt 3/9 lần đối đầu và 0/5 tại sân Villa. Liverpool được dự báo 6,24 góc, vượt mốc 5,5. Tài góc H1 vượt trần lệch thị trường, Xỉu bàn FT thiếu biên mẫu co. Cả hai XI chỉ được so sơ bộ.

**Phong độ T-H-B** · Aston Villa 15 trận, 7-6-2, bàn 29-18 (cùng sân 4-4-0, bàn 14-8) · Liverpool 15 trận, 8-3-4, bàn 27-18 (cùng sân 3-2-2, bàn 12-10). Nguy cơ xoay tua ở Aston Villa.

- **Aston Villa** · chấn thương Amadou Onana, Leon Goretzka · treo giò João Gomes · nghi ngờ Victor Nilsson Lindelöf.  
  XI dự kiến 4-2-3-1 (chỉ ghép được 7/11 tên, sơ bộ) · Emiliano Martínez, Matty Cash, Ezri Konsa, Pau Torres, Lucas Digne, Boubacar Kamara, Ross Barkley, Leon Bailey, John McGinn, Johan Manzambi, Nicolas Jackson.
- **Liverpool** · chấn thương Wataru Endo, Giovanni Leoni, Hugo Ekitiké · treo giò Miloš Kerkez · nghi ngờ Conor Bradley, Virgil van Dijk, Ryan Gravenberch, Florian Wirtz, Cody Gakpo, Bradley Barcola, Joe Gomez.  
  XI dự kiến 4-2-3-1 (chỉ ghép được 8/11 tên, sơ bộ) · Alisson Becker, Dominik Szoboszlai, Ronald Araujo, Ibrahima Konaté, Andrew Robertson, Ryan Gravenberch, Alexis Mac Allister, Mohamed Salah, Florian Wirtz, Cody Gakpo, Alexander Isak.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL835 03:15 Aston Villa – Liverpool: Aston Villa mô phỏng 96đ (João Gomes vắng −2,3đ) • Liverpool mô phỏng 89đ (Florian Wirtz nghi ngờ −2,6đ, Miloš Kerkez vắng −4,5đ, Bradley Barcola nghi ngờ −1,4đ, Virgil van Dijk nghi ngờ −1,3đ)

**Trọng tài** · Andy Madley, 12 tháng, 45 trận, 3,36 vàng/trận so với giải 3,89, 5 đỏ, 22,96 lỗi/trận, NHẸ TAY. CÂN BẰNG (chênh 37), hệ số thẻ ×1,00.  
H2H 5 năm · 9 trận • Aston Villa 1T-3H-5B • TB 3,6 bàn • 9,4 góc • 2,7 thẻ • Cờ DỚP SÂN NHÀ, ĐÁ TỆ KHI GẶP, CẦU TÀI, XEN KẼ TÀI/XỈU

**Anti ↔ máy** · Liverpool gặp Hull City ngày 27/12, xG ghi–lọt 2,63–1,32 → 2,91–1,56. H2H 11/05/2022 thiếu góc H1 trong Anti, máy bù ESPN 2 góc. Các phần còn lại khớp.

| Dòng | Cửa và mốc | Giá | Nguồn, giờ VN | XS mô hình | EV | Tier | R §46 | Xếp tier | H2H toàn bộ / cùng sân |
|---|---|---:|---|---:|---:|---|---:|---|---|
| PL835 | Aston Villa 0 FT | 1,98 | Anti 06:58:25 | 51,1% (51,0%) | -0,6% | C | 0R | §8 EV < 2% | 1/6 (17%) / 1/3 (33%) |
| PL836 | Xỉu 3,25 bàn FT | 1,971 | Anti 06:58:25 | 56,3% (56,2%) | 3,7% | C | 0,1R | §8 mẫu co < hòa vốn + 3 đ | 4/9 (44%) / 0,5/5 (10%) |
| PL837 | Tài 10,5 góc FT | 1,826 | Anti 06:58:25 | 53,6% | -1,3% | C | 0R | §8 mô hình ngược chiều | 4/9 (44%) / 2/5 (40%) |
| PL838 | Tài 5 góc H1 | 1,926 | Anti 06:58:25 | 60,9% (60,6%) | 10,3% | C+ | 0,8R | B → C+ · §8 lệch 8,4 đ > 8 | 1/8 (12%) / 0/5 (0%) |
| PL418 | Liverpool 0 góc FT | 1,82 | Anti 06:58:25 | 57,8% (57,3%) | 1,2% | C | 0R | §8 EV < 2% | 6/9 (67%) / 4/5 (80%) |
| PL840 | BTTS Không | 3,05 | Arcadia 07:10:57 | 37,5% | 10,3% | A | 0,8R | §8 giữ A | 3/9 (33%) / 0/5 (0%) |
| PL841 | Xỉu 5,5 góc Aston Villa | 1,667 | Arcadia 07:10:57 | 53,9% | -5,0% | C | 0R | §8 mô hình ngược chiều | 7/9 (78%) / 4/5 (80%) |
| PL842 | Tài 5,5 góc Liverpool | 1,99 | Arcadia 07:10:57 | 56,7% | 7,9% | B | 1,2R | §8 giữ B | 5/9 (56%) / 3/5 (60%) |
| PL843 | Aston Villa 0 H1 | 1,943 | Arcadia 07:10:57 | 51,2% (50,6%) | -0,7% | C | 0R | §8 mô hình ngược chiều | 3/8 (38%) / 2/4 (50%) |
| PL844 | Xỉu 1,25 bàn H1 | 2,08 | Arcadia 07:10:57 | 46,1% (46,5%) | -8,1% | C | 0R | §8 mô hình ngược chiều | 2/9 (22%) / 0,5/5 (10%) |

**BỎ vì thiếu giá · C · §40(c)**

| Dòng | Thị trường | Mốc tham chiếu §31 | XS tham chiếu | H2H toàn bộ / cùng sân |
|---|---|---|---:|---|
| PL839 | Thẻ FT | Xỉu 4,5 | 59,3% | 7/9 (78%) / 5/5 (100%) |

## 7. 03:15 · PL · Ipswich Town – Chelsea

Chelsea thua 4/6 trận sân khách, nhưng mẫu co của Ipswich +0,75 còn dưới hòa vốn. Hai nguồn §27 lệch ở Ipswich.

**Phong độ T-H-B** · Ipswich Town 15 trận, 2-4-9, bàn 14-29 (cùng sân 1-3-3, bàn 6-11) · Chelsea 15 trận, 6-2-7, bàn 27-27 (cùng sân 1-1-4, bàn 8-12). Nguy cơ xoay tua ở Ipswich Town, Chelsea.

- **Ipswich Town** · chấn thương Darnell Furlong, Exequiel Palacios · treo giò không · nghi ngờ không.  
  XI dự kiến 3-4-2-1 (khớp 7/11) · Christian Walton, Dara O'Shea, Issa Diop, Jacob Greaves, Abdoul Ouattara, Azor Matusiwa, Florentino, Leif Davis, Daizen Maeda, Julio Enciso, Zian Flemming.
- **Chelsea** · chấn thương Jamie Gittens, Aaron Anselmino, Jorrel Hato, Reece James, Emanuel Emegha · treo giò không · nghi ngờ không.  
  XI dự kiến 4-2-3-1 (khớp 9/11) · Emiliano Martínez, Malo Gusto, Maxence Lacroix, Levi Colwill, Pep Chavarría, Moisés Caicedo, Roméo Lavia, Cole Palmer, Morgan Rogers, Pedro Neto, João Pedro.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL845 03:15 Ipswich Town – Chelsea: Ipswich Town mô phỏng 98đ (Exequiel Palacios vắng −1,9đ) • Chelsea mô phỏng 100đ

**Trọng tài** · Darren England, 12 tháng, 45 trận, 4,22 vàng/trận so với giải 3,89, 2 đỏ, 22,27 lỗi/trận, TRUNG BÌNH. CHÊNH VỪA (chênh 126), hệ số thẻ ×1,00.  
H2H 5 năm · 2 trận • Ipswich Town 1T-1H-0B • TB 3,0 bàn • 15,0 góc • 6,0 thẻ • H2H MỎNG

**Anti ↔ máy** · Khớp phong độ, trọng tài và H2H trong phạm vi so.

| Dòng | Cửa và mốc | Giá | Nguồn, giờ VN | XS mô hình | EV | Tier | R §46 | Xếp tier | H2H toàn bộ / cùng sân |
|---|---|---:|---|---:|---:|---|---:|---|---|
| PL845 | Ipswich Town +0,75 FT | 2,02 | Anti 06:58:25 | 60,1% | 7,0% | C | 0,3R | §8 mẫu co < hòa vốn + 3 đ | 2/2 (100%) / 1/1 (100%) |
| PL846 | Xỉu 3 bàn FT | 1,926 | Anti 06:58:25 | 54,3% (53,8%) | -0,6% | C | 0R | §8 EV < 2% | 1/2 (50%) / 1/1 (100%) |
| PL850 | BTTS Không | 2,33 | Arcadia 07:10:57 | 40,5% | -4,0% | C | 0R | §8 mô hình ngược chiều | 1/2 (50%) / 1/1 (100%) |
| PL853 | Ipswich Town +0,25 H1 | 2,1 | Arcadia 07:10:57 | 55,1% (55,6%) | 0,8% | C | 0R | §8 mẫu ≤ thị trường | 2/2 (100%) / 1/1 (100%) |
| PL854 | Xỉu 1,25 bàn H1 | 1,862 | Arcadia 07:10:57 | 54,7% (54,1%) | -5,0% | C | 0R | §8 mẫu ≤ thị trường | 0,5/2 (25%) / 0,5/1 (50%) |

**BỎ vì thiếu giá · C · §40(c)**

| Dòng | Thị trường | Mốc tham chiếu §31 | XS tham chiếu | H2H toàn bộ / cùng sân |
|---|---|---|---:|---|
| PL847 | Góc FT | Xỉu 9,5 | 55,5% | 0/2 (0%) / 0/1 (0%) |
| PL848 | Góc H1 | Xỉu 4,5 | 59,7% | 1/2 (50%) / 1/1 (100%) |
| PL849 | Thẻ FT | Xỉu 5,5 | 53,1% | 1/2 (50%) / 0/1 (0%) |
| PL419 | Chấp góc FT | Ipswich Town +2 | 57,8% | 0/2 (0%) / 0/1 (0%) |
| PL851 | Góc nhà FT | Xỉu 3,5 | 51,8% | 0/2 (0%) / 0/1 (0%) |
| PL852 | Góc khách FT | Xỉu 5,5 | 58,1% | 0/2 (0%) / 0/1 (0%) |

## 8. 03:15 · PT · Estoril – Alverca

Estoril chỉ ghi 2 bàn H1 sau 14 trận, tổng kỳ vọng H1 khoảng 0,98. Alverca ghi 21 bàn sau 15 trận, Estoril lọt 26 sau 14 trận. Chấp 0 H1 chỉ đạt C+ do EV dưới ngưỡng B. Cờ ăn may của Alverca FT đang thử.

**Phong độ T-H-B** · Estoril 14 trận, 1-3-10, bàn 9-26 (cùng sân 1-3-3, bàn 5-8) · Alverca 15 trận, 5-3-7, bàn 21-21 (cùng sân 3-0-4, bàn 11-11). Estoril mới đá 14 trận VĐQG mùa này, không dự cúp châu Âu. Trận Marítimo hoãn do bão Bruna tới 05/01/2027.

- **Estoril** · chấn thương Fabrício Garcia, Isra Salazar · treo giò không · nghi ngờ không.  
  XI dự kiến 5-4-1 (khớp 7/11) · Martin Turk, Ricard Sánchez, Stélios Andreou, Ferro, Samuel Amissah, Axel Camblan, Rafik Guitane, Jordan Holsgrove, Antef Tsoungui, João Carvalho, Yanis Begraoui.
- **Alverca** · chấn thương Sabit Abdulai, Bastien Meupiyou, Zé Rafael · treo giò Davy Gui · nghi ngờ Nabil Touaizi.  
  XI dự kiến 3-4-3 (khớp 8/11) · Matheus Mendes, Julián Martínez, Sergi Gómez, Steven Baseya, Diogo Spencer, Rayan Lucas, Ian Luccas, Isaac James, André Vidigal, Dawda Camara, Chiquinho.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PT280 03:15 Estoril – Alverca: Estoril mô phỏng 100đ • Alverca mô phỏng 97đ (Davy Gui vắng −2,6đ)

**Trọng tài** · Cláudio Pereira, 12 tháng, 30 trận, 5,20 vàng/trận so với giải 4,96, 4 đỏ, 28,87 lỗi/trận, TRUNG BÌNH. CÂN BẰNG (chênh 20), hệ số thẻ ×1,00.  
H2H 5 năm · 2 trận • Estoril 1T-1H-0B • TB 3,5 bàn • 9,0 góc • 5,0 thẻ • H2H MỎNG

**Anti ↔ máy** · Khớp phong độ, trọng tài và H2H trong phạm vi so.

| Dòng | Cửa và mốc | Giá | Nguồn, giờ VN | XS mô hình | EV | Tier | R §46 | Xếp tier | H2H toàn bộ / cùng sân |
|---|---|---:|---|---:|---:|---|---:|---|---|
| PT280 | Alverca 0 FT | 1,962 | Anti 07:05:10 | 55,5% (55,3%) | 6,0% | B | 0,9R | §8 giữ B | 0/1 (0%) / 0/1 (0%) |
| PT281 | Xỉu 2,5 bàn FT | 1,962 | Anti 07:05:10 | 49,8% | -3,5% | C | 0R | §8 mô hình ngược chiều | 1/2 (50%) / 0/1 (0%) |
| PT285 | BTTS Không | 2,23 | Arcadia 07:10:58 | 45,8% | -0,9% | C | 0R | §8 mẫu ≤ thị trường | 0/2 (0%) / 0/1 (0%) |
| PT288 | Alverca 0 H1 | 1,943 | Arcadia 07:10:58 | 53,5% (52,8%) | 3,0% | C+ | 0,2R | §8 đạt C+, EV < 5% | 1/2 (50%) / 0/1 (0%) |
| PT289 | Xỉu 1 bàn H1 | 2,04 | Arcadia 07:10:58 | 55,7% (56,1%) | 6,5% | B | 0,9R | §8 giữ B | 0/1 (0%) / 0/1 (0%) |

**BỎ vì thiếu giá · C · §40(c)** · Góc H1 đủ điều kiện “B chờ giá” ở §8, vẫn BỎ.

| Dòng | Thị trường | Mốc tham chiếu §31 | XS tham chiếu | H2H toàn bộ / cùng sân |
|---|---|---|---:|---|
| PT282 | Góc FT | Xỉu 10,5 | 53,9% | 2/2 (100%) / 1/1 (100%) |
| PT283 | Góc H1 | Xỉu 5,5 | 61,7% | 1/2 (50%) / 0/1 (0%) |
| PT284 | Thẻ FT | Xỉu 4,5 | 55,6% | 0/2 (0%) / 0/1 (0%) |
| PT208 | Chấp góc FT | Alverca +1,5 | 54,4% | 2/2 (100%) / 1/1 (100%) |
| PT286 | Góc nhà FT | Xỉu 5,5 | 52,3% | 2/2 (100%) / 1/1 (100%) |
| PT287 | Góc khách FT | Xỉu 4,5 | 52,9% | 1/2 (50%) / 0/1 (0%) |

## BẢNG R KÈO C+ VÀ C

| Trận | C+ | C |
|---|---|---|
| Coventry City – Brentford | Không có | Coventry City +0,5 @2,02 • 0,1R |
| Fulham – Arsenal | Fulham +1 @2,06 • 0,8R; Fulham +0,5 H1 @1,855 • 0,6R | Không có |
| Manchester United – Sunderland | Sunderland +1 @1,847 • 0,8R; Sunderland +0,5 H1 @1,758 • 0,8R | BTTS Có @1,714 • 0,2R; Tài 1,25 bàn H1 @2,05 • 0,1R |
| Aston Villa – Liverpool | Tài 5 góc H1 @1,926 • 0,8R | Xỉu 3,25 bàn @1,971 • 0,1R |
| Estoril – Alverca | Alverca 0 H1 @1,943 • 0,2R | Không có |
| Ipswich Town – Chelsea | Không có | Ipswich Town +0,75 @2,02 • 0,3R |

Tổng R: C+ 4R • C 0,8R

Hồ sơ gốc · [Cổng](bien_ban_31-12.json) · [Nhật ký](chay_31-12.log) · [Máy](engine_31-12.json) · [Nội dung ô](sheet_engine_31-12.json) · [Kế hoạch](ke_hoach_ghi_31-12.json).
