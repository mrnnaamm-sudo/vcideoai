# Phân tích lại trước trận · 31/12/2026 giờ Việt Nam · PL và PT

**ĐẠT 0 lỗi · 8 trận · 88 kèo · 8.478 ô dự kiến.** Có 82 kèo đủ giá hai cửa, 6 kèo BỎ ở Estoril – Alverca. Trong 88 dòng có 2 A, 8 B, 14 C+ và 64 C, kể cả 6 dòng BỎ. Chưa chốt T−20. Không ghi Google Sheet.

Đã đọc toàn văn A1 §0–46. Mã `643d1567c1c1` đồng bộ với bộ máy và metadata 9 tab. Codex dựa trên GPT-6, phiên này không cung cấp mã triển khai để xác nhận riêng `gpt-6.3-astra` mức high. 01 đã báo 357 ca đạt, không chạy lại riêng.

**Kiểm tra** · C33 ĐẠT, máy nạp 5 gói, 8 trận. Audit mô phỏng 88/88 ĐẠT 0 lỗi sau khi áp kế hoạch lên bản đọc, gồm cả trọng tài, phong độ và hiển thị. Kiểm lệch thị trường ĐÚNG 75/75 kèo có giá ngoài thẻ, 7 kèo bị hạ khi vượt 8 điểm %, 10 A/B giữ lại. Không ghi nhận lỗi bộ máy.

## Kèo chính và R ĐỀ XUẤT 46

| Giờ VN · Trận | Ưu tiên 1 | Ưu tiên 2 |
|---|---|---|
| 02:30 · Coventry City – Brentford | **A** · Coventry City +1 góc FT @1,952 · 0,8R | — |
| 02:30 · Crystal Palace – AFC Bournemouth | **B** · Tài 5,5 góc AFC Bournemouth @1,943 · 1,4R | — |
| 02:30 · Fulham – Arsenal | **B** · Xỉu 5,5 góc Arsenal @1,877 · 1,6R | — |
| 02:30 · Manchester United – Sunderland | **B** · Sunderland +0,5 H1 @1,775 · 1,6R | **B** · Xỉu 4,5 góc H1 @1,847 · 1,1R |
| 02:30 · Newcastle United – Nottingham Forest | **B** · Xỉu 4,5 góc H1 @1,893 · 1,1R | — |
| 03:15 · Aston Villa – Liverpool | **A** · BTTS Không @3,04 · 0,8R | **B** · Tài 5,5 góc Liverpool @1,971 · 1,1R |
| 03:15 · Ipswich Town – Chelsea | KHÔNG VÀO | — |
| 03:15 · Estoril – Alverca | **B** · Xỉu 1 bàn H1 @2,04 · 0,9R | **B** · Alverca 0 FT @1,962 · 0,9R |

A/B cộng 11,3R. Bảng dưới chỉ liệt kê C+/C có R dương. Thẻ tính RR riêng, không gắn TOP. R là vốn mô phỏng theo §46.

| Trận | C+ | C |
|---|---|---|
| Coventry City – Brentford | Xỉu 4,5 góc H1 @1,885 • 0,8R<br>Xỉu 5,5 góc Brentford @1,752 • 0,8R | Coventry City +0,5 @2,1 • 0,1R |
| Crystal Palace – AFC Bournemouth | Xỉu 4,5 góc H1 @1,901 • 0,8R<br>AFC Bournemouth -1 góc FT @1,84 • 0,5R | Không có |
| Fulham – Arsenal | Fulham +0,5 H1 @1,87 • 0,7R<br>BTTS Có @1,926 • 0,5R | Fulham +1 @2,08 • 0,5R<br>Fulham +1,5 góc FT @1,935 • 0,2R |
| Manchester United – Sunderland | Sunderland +1 @1,885 • 0,8R<br>Xỉu 5,5 góc Manchester United @2,14 • 0,3R<br>Sunderland +2,5 góc FT @1,901 • 0,2R | BTTS Có @1,735 • 0,2R |
| Newcastle United – Nottingham Forest | Không có | Xỉu 4,5 góc Nottingham Forest @1,645 • 0,3R |
| Aston Villa – Liverpool | Tài 5 góc H1 @1,926 • 0,8R | Xỉu 3,25 bàn @1,971 • 0,2R |
| Estoril – Alverca | Alverca 0 H1 @1,943 • 0,2R | Không có |
| Ipswich Town – Chelsea | Tài 4,5 thẻ @1,82 • 0,6R | Xỉu 5,5 góc Chelsea @1,84 • 0,3R<br>Ipswich Town +0,5 H1 @1,806 • 0,3R<br>Xỉu 3 bàn @2 • 0,1R<br>Xỉu 4,5 góc H1 @1,847 • 0,1R |

Tổng R · C+ 7R • C 2,3R

## Đối chiếu dữ liệu và thay đổi

- So với `/tmp/w/cu/engine_31-12.json` theo mã trận, thị trường và hai đội. 28/88 dòng đổi tier hoặc R, gồm 15 đổi cả hai, 2 chỉ đổi tier và 11 chỉ đổi R. Có thêm 37 kèo đủ giá và 6 kèo mới được xếp Ưu tiên. Các dòng thay đổi nằm dưới bảng từng trận. Quant B chạy riêng, chấp FT giữ giá lượt đầu.
- Gói mới `PL_truoc_1542.json` và `PT_truoc_1547.json` ngày 28/12. Phong độ khớp 239/239 lượt về trận, sân, tỷ số, góc H1/FT, vàng, đỏ, sút và sút trúng. Hai trận khác xG ghi/lọt **Anti → máy** gồm Sunderland gặp Everton 26/12 (1,00/1,56 → 1,04/1,41) và Liverpool gặp Hull City 27/12 (2,63/1,32 → 2,91/1,56). Giữ số máy.
- 8/8 trọng tài khớp tên và thống kê 12 tháng. H2H khớp 61 mã trận trong phạm vi máy lấy tối đa 10/cặp, 40 trận trong 5 năm. Tỷ số, góc FT và thẻ quy đổi khớp trong 5 năm. Anti thiếu góc H1 ở 4 trận, máy bù từ ESPN cho Bournemouth – Palace 31/12/2022 (4), Forest – Newcastle 18/03/2023 (3), Newcastle – Forest 06/08/2022 (7), Villa – Liverpool 11/05/2022 (2).
- C39.2 có 38 cảnh báo trong 2 gói mới. 35 thiếu giá web đối chiếu, 2 thiếu cả hai nguồn góc đội PT, 1 BTTS Palace – Bournemouth lệch trên 0,15 (SportOddsHub 1,63/2,19 so với Pinnacle 1,571/2,48). Giữ giá máy. §16(c1)(d) còn thiếu đối chứng ở 66 dòng có giá ngoài chấp bàn FT và tổng bàn FT.
- **BỎ §40(c)** · Estoril – Alverca chưa có giá đủ hai cửa ở góc FT, góc H1, thẻ, chấp góc và góc riêng mỗi đội. Cả 6 dòng để trống cửa/mốc/giá, tier C, 0R, không tính RR. XS và H2H ở các dòng này chỉ theo mốc tham chiếu (TC).

## Chi tiết 11 thị trường mỗi trận

Đơn vị đ% là điểm phần trăm. Giá Pinnacle ngày 28/12/2026, giờ VN. **Anti** là bản chụp trong gói, **Arc** là Arcadia guest. XS mô hình ghi `pm`, sau dấu / là XS quy từ EV mô hình khi khác do hoàn hoặc nửa kèo. EV là EV ước tính dùng xếp tier. H2H §31 ghi toàn mẫu · cùng sân theo cửa đang xét, chỉ để tham khảo. Các bước hạ trong bảng thuộc lượt này.

XI chính thức chưa công bố ở cả 8 trận. XI dự kiến từ FotMob cho PL và bản tin đã đối chiếu cho PT. † đánh dấu người còn tên trong XI nguồn dù hồ sơ lực lượng ghi treo giò. Điểm đội hình và các cờ ĐANG THỬ không đổi tier, R hay Ưu tiên.

### 02:30 · PL · Coventry City – Brentford

**Mẫu** · Coventry City 15 (8 cùng sân) · Brentford 15 (7 cùng sân). Elo 1696–1860. Nguy cơ xoay tua §23 · Coventry City.  
**Trọng tài** · Josh Smith · 45 trận/12 tháng · 3,93 vàng/trận so với 3,82 của giải · 4 đỏ · 21,89 lỗi/trận · TRUNG BÌNH.  
H2H 5 năm · 0 trận • Coventry City 0T-0H-0B • H2H MỎNG

- **Coventry City** · Chấn thương Josh Eccles, Haji Wright, Taiwo Awoniyi, Luke Woolfenden · Treo giò Caleb Yirenkyi · Nghi ngờ —.  
  XI dự kiến 3-4-2-1 (khớp 7/11) · Carl Rushworth, Aurèle Amenda, Bobby Thomas, Ethan Pinnock, Milan van Ewijk, Victor Torp, Gustavo Hamer, Stephen Mfuni, Tatsuhiro Sakamoto, Yann Gboho, Sidiki Cherif.
- **Brentford** · Chấn thương Aaron Hickey, Jannik Schuster, Nathan Collins, Rico Henry, Callum Wilson · Treo giò — · Nghi ngờ —.  
  XI dự kiến 4-2-3-1 (khớp 9/11) · Ellery Balcombe, Michael Kayode, Kristoffer Ajer, Sepp van den Berg, Keane Lewis-Potter, Yehor Yarmoliuk, Vitaly Janelt, Dango Ouattara, Mikkel Damsgaard, Jaidon Anthony, Igor Thiago.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL785 02:30 Coventry City – Brentford: Coventry City mô phỏng 99đ (Caleb Yirenkyi vắng −0,6đ) • Brentford mô phỏng 100đ

| Dòng · Cửa và mốc | Giá · nguồn giờ VN | XS mô hình | EV | Tier · R | Căn cứ và bước hạ | H2H §31 |
|---|---|---:|---:|---|---|---|
| PL785 · Coventry City +0,5 FT | @2,1 · Anti 15:42:55 | 51,71% | +4,19% | C · 0,1R | mẫu co 50% < hòa vốn 48% + 3 đ% | Không có |
| PL786 · Tài 3 bàn FT | @2,03 · Anti 15:42:55 | 49,54% / 49,38% | -0,41% | C · 0R | EV dưới 2% | Không có |
| PL787 · Xỉu 10 góc FT | @1,87 · Anti 15:42:55 | 61,03% / 61,39% | +1,99% | C · 0R | EV dưới 2% | Không có |
| PL788 · Xỉu 4,5 góc H1 | @1,885 · Anti 15:42:55 | 65,30% | +9,56% | C+ · 0,8R | B → C+ (§8 lệch 8,1 đ%) | Không có |
| PL789 · Xỉu 3,5 thẻ FT | @1,962 · Anti 15:42:55 | 50,73% | -0,52% | C · 0R | T1 +2,0 đ%, dưới 5 đ% | Không có |
| PL413 · Coventry City +1 góc FT | @1,952 · Anti 15:42:55 | 62,94% / 63,08% | +10,40% | A · 0,8R | §8 đạt A · Ưu tiên 1 | Không có |
| PL790 · BTTS Có | @1,629 · Arc 15:55:06 | 61,59% | -2,25% | C · 0R | mẫu ≤ thị trường | Không có |
| PL791 · Xỉu 4,5 góc Coventry City | @1,725 · Arc 15:55:06 | 56,15% | -3,83% | C · 0R | mô hình ngược chiều | Không có |
| PL792 · Xỉu 5,5 góc Brentford | @1,752 · Arc 15:55:06 | 73,34% | +16,28% | C+ · 0,8R | B → C+ (§8 lệch 12,9 đ%) | Không có |
| PL793 · Coventry City +0,25 H1 | @1,971 · Arc 15:55:06 | 53,85% / 54,00% | -2,06% | C · 0R | mẫu ≤ thị trường | Không có |
| PL794 · Xỉu 1,25 bàn H1 | @1,833 · Arc 15:55:06 | 52,81% / 53,61% | -6,55% | C · 0R | mô hình ngược chiều | Không có |

**Đổi so với lượt trước**

- PL788 · Xỉu 4,5 góc H1 · C 0R → **C+ 0,8R** · mới có giá, EV +9,56%.
- PL413 · Coventry City +1 góc FT · C 0R → **A 0,8R** · mới có giá, EV +10,40% · thêm Ưu tiên 1.
- PL792 · Xỉu 5,5 góc Brentford · C 0R → **C+ 0,8R** · mới có giá, EV +16,28%.

### 02:30 · PL · Crystal Palace – AFC Bournemouth

**Mẫu** · Crystal Palace 15 (7 cùng sân) · AFC Bournemouth 15 (7 cùng sân). Elo 1795–1855. Nguy cơ xoay tua §23 · Crystal Palace, AFC Bournemouth.  
**Trọng tài** · Andrew Kitchen · 50 trận/12 tháng · 3,04 vàng/trận so với 3,82 của giải · 4 đỏ · 22,32 lỗi/trận · NHẸ TAY.  
H2H 5 năm · 8 trận • Crystal Palace 2T-3H-3B • TB 2,0 bàn • 10,0 góc • 4,6 thẻ • Cờ KHẮC TINH

- **Crystal Palace** · Chấn thương Chadi Riad, Honest Ahanor, Cheick Oumar Doucouré, Quinten Timber, Ismaïla Sarr, Jean-Philippe Mateta · Treo giò — · Nghi ngờ Ben Chilwell.  
  XI dự kiến 3-4-2-1 (khớp 9/11) · Dean Henderson, Chris Richards, Axel Disasi, Jaydee Canvot, Anan Khalaili, Adam Wharton, Daichi Kamada, Tyrick Mitchell, Darío Osorio, Yéremi Pino, Edward Nketiah.
- **AFC Bournemouth** · Chấn thương Alex Tóth, Juanlu Sánchez · Treo giò Adrien Truffert · Nghi ngờ —. **⚠ XI nguồn vẫn có Adrien Truffert, mô phỏng đã loại.**  
  XI dự kiến 4-2-3-1 (khớp 9/11) · Djordje Petrović, Adam Smith, James Hill, António Silva, Adrien Truffert †, Tyler Adams, Alex Scott, Marcus Tavernier, Junior Kroupi, Justin Kluivert, Rayan.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL795 02:30 Crystal Palace – AFC Bournemouth: Crystal Palace mô phỏng 97đ (Jean-Philippe Mateta vắng −3,1đ) • AFC Bournemouth mô phỏng 95đ (Adrien Truffert vắng −5,0đ)

| Dòng · Cửa và mốc | Giá · nguồn giờ VN | XS mô hình | EV | Tier · R | Căn cứ và bước hạ | H2H §31 |
|---|---|---:|---:|---|---|---|
| PL795 · AFC Bournemouth -0,5 FT | @2,07 · Anti 15:42:55 | 47,73% | +0,01% | C · 0R | mô hình ngược chiều | 3/8 (38%) · 1/4 (25%) |
| PL796 · Tài 2,75 bàn FT | @1,833 · Anti 15:42:55 | 56,37% / 56,88% | -0,80% | C · 0R | mẫu ≤ thị trường | 1,5/8 (19%) · 1/4 (25%) |
| PL797 · Tài 10 góc FT | @1,917 · Anti 15:42:55 | 47,31% / 47,55% | -4,00% | C · 0R | mô hình ngược chiều | 4/8 (50%) · 3/4 (75%) |
| PL798 · Xỉu 4,5 góc H1 | @1,901 · Anti 15:42:55 | 64,47% | +10,45% | C+ · 0,8R | B → C+ (§8 lệch 8,5 đ%) | 3/8 (38%) · 1/4 (25%) |
| PL799 · Tài 4 thẻ FT | @1,99 · Anti 15:42:55 | 49,32% / 49,36% | +1,33% | C · 0R | T1 +1,4 đ%, dưới 5 đ%, trọng tài −0,78 | 4/6 (67%) · 2/3 (67%) |
| PL414 · AFC Bournemouth -1 góc FT | @1,84 · Anti 15:42:55 | 69,12% / 69,56% | +10,58% | C+ · 0,5R | B → C+ (§8 lệch 8,6 đ%) | 4/8 (50%) · 1/4 (25%) |
| PL800 · BTTS Có | @1,571 · Arc 15:55:06 | 62,69% | -2,11% | C · 0R | mô hình ngược chiều | 1/8 (12%) · 1/4 (25%) |
| PL801 · Xỉu 4,5 góc Crystal Palace | @1,735 · Arc 15:55:06 | 61,98% | -1,42% | C · 0R | EV dưới 2% | 4/8 (50%) · 1/4 (25%) |
| PL802 · Tài 5,5 góc AFC Bournemouth | @1,943 · Arc 15:55:06 | 59,52% | +8,69% | B · 1,4R | §8 đạt B · Ưu tiên 1 | 3/8 (38%) · 1/4 (25%) |
| PL803 · AFC Bournemouth -0,25 H1 | @2,12 · Arc 15:55:06 | 46,36% / 45,83% | -1,68% | C · 0R | mô hình ngược chiều | 3/8 (38%) · 2/4 (50%) |
| PL804 · Tài 1,25 bàn H1 | @2,05 · Arc 15:55:06 | 50,35% / 50,14% | -4,41% | C · 0R | mẫu ≤ thị trường | 3/8 (38%) · 1/4 (25%) |

**Đổi so với lượt trước**

- PL798 · Xỉu 4,5 góc H1 · C 0R → **C+ 0,8R** · mới có giá, EV +10,45%.
- PL414 · AFC Bournemouth -1 góc FT · C 0R → **C+ 0,5R** · mới có giá, EV +10,58%.
- PL802 · Tài 5,5 góc AFC Bournemouth · C 0R → **B 1,4R** · mới có giá, EV +8,69% · thêm Ưu tiên 1.

### 02:30 · PL · Fulham – Arsenal

**Mẫu** · Fulham 15 (7 cùng sân) · Arsenal 15 (8 cùng sân). Elo 1775–2024. Nguy cơ xoay tua §23 · không.  
**Trọng tài** · Craig Pawson · 41 trận/12 tháng · 3,32 vàng/trận so với 3,89 của giải · 5 đỏ · 22,15 lỗi/trận · NHẸ TAY.  
H2H 5 năm · 8 trận • Fulham 1T-2H-5B • TB 2,8 bàn • 10,1 góc • 3,5 thẻ • Cờ KHẮC TINH, XEN KẼ TÀI/XỈU

- **Fulham** · Chấn thương Benjamin Lecomte, Ryan Sessegnon, Joshua King, Oscar Bobb · Treo giò — · Nghi ngờ —.  
  XI dự kiến 4-2-3-1 (khớp 8/11) · Bernd Leno, Kenny Tete, David Affengruber, Calvin Bassey, Timothy Castagne, Sander Berge, Harrison Reed, Gonzalo García, Manuel Ángel, Alex Iwobi, Rodrigo Muniz.
- **Arsenal** · Chấn thương — · Treo giò — · Nghi ngờ Myles Lewis-Skelly, Bukayo Saka.  
  XI dự kiến 4-3-3 (khớp 7/11) · David Raya, Ben White, William Saliba, Gabriel, Riccardo Calafiori, Martin Ødegaard, Declan Rice, Mikel Merino, Max Dowman, Kai Havertz, Christos Tzolis.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL805 02:30 Fulham – Arsenal: Fulham mô phỏng 92đ (Joshua King vắng −3,0đ, Oscar Bobb vắng −2,5đ) • Arsenal mô phỏng 100đ

| Dòng · Cửa và mốc | Giá · nguồn giờ VN | XS mô hình | EV | Tier · R | Căn cứ và bước hạ | H2H §31 |
|---|---|---:|---:|---|---|---|
| PL805 · Fulham +1 FT | @2,08 · Anti 15:42:55 | 60,60% / 60,15% | +18,09% | C · 0,5R | B → C+ (§8 lệch 9,8 đ%) → C (§27 công Fulham 0,87) | 3/5 (60%) · 2/3 (67%) |
| PL806 · Xỉu 2,75 bàn FT | @1,893 · Anti 15:42:55 | 51,59% / 51,90% | -0,85% | C · 0R | mô hình ngược chiều | 2/8 (25%) · 2/4 (50%) |
| PL807 · Tài 9,5 góc FT | @1,833 · Anti 15:42:55 | 48,74% | -3,01% | C · 0R | mô hình ngược chiều | 4/8 (50%) · 2/4 (50%) |
| PL808 · Xỉu 4,5 góc H1 | @1,826 · Anti 15:42:55 | 55,08% | -3,80% | C · 0R | mẫu ≤ thị trường | 5/8 (62%) · 3/4 (75%) |
| PL809 · Xỉu 3,5 thẻ FT | @1,893 · Anti 15:42:55 | 57,17% | -0,50% | C · 0R | T1 +6,7 đ%, đạt, T3 tối đa C+ → C (§40(b) Xỉu thẻ) | 3/8 (38%) · 2/4 (50%) |
| PL415 · Fulham +1,5 góc FT | @1,935 · Anti 15:42:55 | 65,28% | +9,67% | C · 0,2R | B → C+ (§14(8b) đạt 4/10) → C (§27 công Fulham 0,87) | 3/8 (38%) · 1/4 (25%) |
| PL810 · BTTS Có | @1,926 · Arc 15:55:06 | 55,40% | +5,75% | C+ · 0,5R | B → C+ (§27 công Fulham 0,87) | 5/8 (62%) · 2/4 (50%) |
| PL811 · Tài 3,5 góc Fulham | @1,676 · Arc 15:55:06 | 57,13% | -4,45% | C · 0R | mô hình ngược chiều | 5/8 (62%) · 3/4 (75%) |
| PL812 · Xỉu 5,5 góc Arsenal | @1,877 · Arc 15:55:06 | 61,75% | +9,08% | B · 1,6R | §8 đạt B · Ưu tiên 1 | 3/8 (38%) · 1/4 (25%) |
| PL813 · Fulham +0,5 H1 | @1,87 · Arc 15:55:06 | 61,30% | +8,04% | C+ · 0,7R | B → C+ (§27 công Fulham 0,87) | 5/8 (62%) · 3/4 (75%) |
| PL814 · Tài 1 bàn H1 | @1,714 · Arc 15:55:06 | 55,44% / 58,39% | -3,34% | C · 0R | mẫu ≤ thị trường | 3/5 (60%) · 2/3 (67%) |

**Đổi so với lượt trước**

- PL805 · Fulham +1 FT · C+ 0,8R → **C 0,5R** · @2,06 → @2,08, EV +14,92% → +18,09%, vẫn vướng §8, thêm §27.
- PL415 · Fulham +1,5 góc FT · C 0R → **C 0,2R** · mới có giá, EV +9,67%.
- PL810 · BTTS Có · C 0R → **C+ 0,5R** · @1,847 → @1,926, EV +1,66% → +5,75%, giá và mẫu tăng, §27 hạ B xuống C+.
- PL812 · Xỉu 5,5 góc Arsenal · C 0R → **B 1,6R** · mới có giá, EV +9,08% · thêm Ưu tiên 1.
- PL813 · Fulham +0,5 H1 · C+ 0,6R → **C+ 0,7R** · @1,855 → @1,87, EV +6,81% → +8,04%, vượt 8% §41, vẫn bị §27 hạ.

### 02:30 · PL · Manchester United – Sunderland

**Mẫu** · Manchester United 15 (7 cùng sân) · Sunderland 15 (8 cùng sân). Elo 1829–1730. Nguy cơ xoay tua §23 · Manchester United.  
**Trọng tài** · Stuart Attwell · 44 trận/12 tháng · 4,64 vàng/trận so với 3,89 của giải · 3 đỏ · 22,64 lỗi/trận · CHẶT TAY.  
H2H 5 năm · 2 trận • Manchester United 1T-1H-0B • TB 1,0 bàn • 9,0 góc • 4,0 thẻ • H2H MỎNG

- **Manchester United** · Chấn thương Carlos Baleba, Manuel Ugarte, Benjamin Šeško · Treo giò — · Nghi ngờ Matheus Cunha, Matthijs de Ligt, Lisandro Martínez, Leny Yoro, Patrick Dorgu.  
  XI dự kiến 4-2-3-1 (khớp 8/11) · Senne Lammens, Noussair Mazraoui, Harry Maguire, Luke Shaw, Diogo Dalot, Youri Tielemans, Kobbie Mainoo, Bryan Mbeumo, Bruno Fernandes, Mason Mount, Marcus Rashford.
- **Sunderland** · Chấn thương Alan Browne, Granit Xhaka, Brian Brobbey, Chemsdine Talbi, Thomas Meunier · Treo giò Nilson Angulo · Nghi ngờ Chris Rigg, Enzo Le Fée, Romaine Mundle, Omar Alderete. **⚠ XI nguồn vẫn có Nilson Angulo, mô phỏng đã loại.**  
  XI dự kiến 3-5-2 (khớp 8/11) · Robin Roefs, Nordi Mukiele, Kevin Danso, Luke O'Nien, Trai Hume, Habib Diarra, Jules Ahoka, Noah Sadiki, Reinildo, Timur Tuterov, Nilson Angulo †.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL815 02:30 Manchester United – Sunderland: Manchester United mô phỏng 97đ (Leny Yoro nghi ngờ −1,4đ, Matheus Cunha nghi ngờ −1,1đ) • Sunderland mô phỏng 95đ (Enzo Le Fée nghi ngờ −2,0đ, Nilson Angulo vắng −2,0đ, Brian Brobbey vắng −0,6đ)

| Dòng · Cửa và mốc | Giá · nguồn giờ VN | XS mô hình | EV | Tier · R | Căn cứ và bước hạ | H2H §31 |
|---|---|---:|---:|---|---|---|
| PL815 · Sunderland +1 FT | @1,885 · Anti 15:42:55 | 67,71% / 68,33% | +16,61% | C+ · 0,8R | B → C+ (§8 lệch 10,1 đ%) | 1/2 (50%) · 0/1 (0%) |
| PL816 · Tài 2,75 bàn FT | @1,833 · Anti 15:42:55 | 56,96% / 57,46% | -1,85% | C · 0R | mẫu ≤ thị trường | 0/2 (0%) · 0/1 (0%) |
| PL817 · Xỉu 9,5 góc FT | @1,926 · Anti 15:42:55 | 55,20% | +2,76% | C · 0R | C+ → C (§40(a) Xỉu góc FT) | 1/2 (50%) · 1/1 (100%) |
| PL818 · Xỉu 4,5 góc H1 | @1,847 · Anti 15:42:55 | 62,39% | +5,97% | B · 1,1R | §8 đạt B · Ưu tiên 2 | 1/2 (50%) · 1/1 (100%) |
| PL819 · Tài 4,5 thẻ FT | @1,952 · Anti 15:42:55 | 55,84% | +1,12% | C+ · 0R | T1 +7,0 đ%, đạt, T3 tối đa C+, EV < 2% | 1/2 (50%) · 1/1 (100%) |
| PL416 · Sunderland +2,5 góc FT | @1,901 · Anti 15:42:55 | 54,09% | +3,86% | C+ · 0,2R | §18b đủ C+ | 2/2 (100%) · 1/1 (100%) |
| PL820 · BTTS Có | @1,735 · Arc 15:55:06 | 63,90% | +4,64% | C · 0,2R | mẫu ≤ thị trường | 0/2 (0%) · 0/1 (0%) |
| PL821 · Xỉu 5,5 góc Manchester United | @2,14 · Arc 15:55:06 | 52,64% | +3,80% | C+ · 0,3R | §18b đủ C+ | 1/2 (50%) · 1/1 (100%) |
| PL822 · Xỉu 3,5 góc Sunderland | @1,775 · Arc 15:55:06 | 55,94% | -3,99% | C · 0R | mô hình ngược chiều | 1/2 (50%) · 1/1 (100%) |
| PL823 · Sunderland +0,5 H1 | @1,775 · Arc 15:55:06 | 65,12% | +8,35% | B · 1,6R | §8 đạt B · §41 EV ≥ 8% · Ưu tiên 1 | 1/2 (50%) · 0/1 (0%) |
| PL824 · Tài 1,25 bàn H1 | @2,06 · Arc 15:55:06 | 54,86% / 54,62% | +1,55% | C · 0R | mẫu ≤ thị trường | 1/2 (50%) · 1/1 (100%) |

**Đổi so với lượt trước**

- PL818 · Xỉu 4,5 góc H1 · C 0R → **B 1,1R** · mới có giá, EV +5,97% · thêm Ưu tiên 2.
- PL819 · Tài 4,5 thẻ FT · C 0R → **C+ 0R** · mới có giá, EV +1,12%.
- PL416 · Sunderland +2,5 góc FT · C 0R → **C+ 0,2R** · mới có giá, EV +3,86%.
- PL821 · Xỉu 5,5 góc Manchester United · C 0R → **C+ 0,3R** · mới có giá, EV +3,80%.
- PL823 · Sunderland +0,5 H1 · C+ 0,8R → **B 1,6R** · @1,758 → @1,775, EV +7,60% → +8,35%, qua ngưỡng 8% §41, thêm Ưu tiên 1.
- PL824 · Tài 1,25 bàn H1 · C 0,1R → **C 0R** · @2,05 → @2,06, EV +2,36% → +1,55%, XS giảm, EV xuống dưới 2%.

### 02:30 · PL · Newcastle United – Nottingham Forest

**Mẫu** · Newcastle United 15 (8 cùng sân) · Nottingham Forest 15 (8 cùng sân). Elo 1864–1797. Nguy cơ xoay tua §23 · Newcastle United.  
**Trọng tài** · Simon Hooper · 34 trận/12 tháng · 4,47 vàng/trận so với 3,89 của giải · 2 đỏ · 21,94 lỗi/trận · CHẶT TAY.  
H2H 5 năm · 9 trận • Newcastle United 6T-2H-1B • TB 3,4 bàn • 9,3 góc • 4,2 thẻ • Cờ KHẮC TINH

- **Newcastle United** · Chấn thương Ewen Jaouen, Valentino Livramento · Treo giò — · Nghi ngờ Malick Thiaw.  
  XI dự kiến 4-2-3-1 (khớp 9/11) · Lukás Hornícek, Lewis Miley, Sven Botman, Daniel Burn, Lewis Hall, Nico González, Jacob Ramsey, Jacob Murphy, Aladji Bamba, Harvey Barnes, Matias Fernandez-Pardo.
- **Nottingham Forest** · Chấn thương Nicolò Savona, Chris Wood · Treo giò — · Nghi ngờ Nicolás Domínguez.  
  XI dự kiến 3-4-2-1 (khớp 9/11) · Matz Sels, Jair Cunha, Ousmane Diomande, Murillo, Daniel Muñoz, Ibrahim Sangaré, Xaver Schlager, Luca Netz, Dan Ndoye, Morgan Gibbs-White, Liam Delap.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL825 02:30 Newcastle United – Nottingham Forest: Newcastle United mô phỏng 98đ (Malick Thiaw nghi ngờ −1,9đ) • Nottingham Forest mô phỏng 100đ

| Dòng · Cửa và mốc | Giá · nguồn giờ VN | XS mô hình | EV | Tier · R | Căn cứ và bước hạ | H2H §31 |
|---|---|---:|---:|---|---|---|
| PL825 · Nottingham Forest +0,25 FT | @2,04 · Anti 15:42:55 | 53,03% / 52,91% | +1,36% | C · 0R | mẫu ≤ thị trường | 2/9 (22%) · 1/4 (25%) |
| PL826 · Xỉu 2,5 bàn FT | @1,99 · Anti 15:42:55 | 48,69% | -2,66% | C · 0R | mô hình ngược chiều | 4/9 (44%) · 2/4 (50%) |
| PL827 · Xỉu 10 góc FT | @1,813 · Anti 15:42:55 | 58,48% / 59,02% | +1,94% | C · 0R | EV dưới 2% | 5/8 (62%) · 1/4 (25%) |
| PL828 · Xỉu 4,5 góc H1 | @1,893 · Anti 15:42:55 | 62,58% | +6,76% | B · 1,1R | §8 đạt B · Ưu tiên 1 | 5/9 (56%) · 1/4 (25%) |
| PL829 · Tài 4,5 thẻ FT | @1,775 · Anti 15:42:55 | 59,48% | -1,45% | C+ · 0R | T1 +5,6 đ%, đạt, T3 tối đa C+, EV < 2% | 4/9 (44%) · 2/4 (50%) |
| PL417 · Nottingham Forest +1,5 góc FT | @1,862 · Anti 15:42:55 | 49,61% | -3,59% | C · 0R | mô hình ngược chiều | 4/9 (44%) · 1/4 (25%) |
| PL830 · BTTS Không | @2,18 · Arc 15:55:06 | 44,74% | -3,15% | C · 0R | mô hình ngược chiều | 2/9 (22%) · 2/4 (50%) |
| PL831 · Xỉu 5,5 góc Newcastle United | @1,855 · Arc 15:55:06 | 55,62% | -2,12% | C · 0R | EV dưới 2% | 4/9 (44%) · 0/4 (0%) |
| PL832 · Xỉu 4,5 góc Nottingham Forest | @1,645 · Arc 15:55:06 | 67,99% | +5,65% | C · 0,3R | giá dưới 1,65 (mục 18b) | 8/9 (89%) · 3/4 (75%) |
| PL833 · Nottingham Forest +0,25 H1 | @1,735 · Arc 15:55:06 | 57,68% / 59,19% | -1,13% | C · 0R | mẫu ≤ thị trường | 4/9 (44%) · 1,5/4 (38%) |
| PL834 · Tài 1 bàn H1 | @1,794 · Arc 15:55:06 | 55,93% / 57,95% | +0,11% | C · 0R | EV dưới 2% | 4/7 (57%) · 2/4 (50%) |

**Đổi so với lượt trước**

- PL828 · Xỉu 4,5 góc H1 · C 0R → **B 1,1R** · mới có giá, EV +6,76% · thêm Ưu tiên 1.
- PL829 · Tài 4,5 thẻ FT · C 0R → **C+ 0R** · mới có giá, EV -1,45%.
- PL832 · Xỉu 4,5 góc Nottingham Forest · C 0R → **C 0,3R** · mới có giá, EV +5,65%.

### 03:15 · PL · Aston Villa – Liverpool

**Mẫu** · Aston Villa 15 (8 cùng sân) · Liverpool 15 (7 cùng sân). Elo 1902–1930. Nguy cơ xoay tua §23 · Aston Villa.  
**Trọng tài** · Andy Madley · 45 trận/12 tháng · 3,40 vàng/trận so với 3,89 của giải · 5 đỏ · 23,07 lỗi/trận · NHẸ TAY.  
H2H 5 năm · 9 trận • Aston Villa 1T-3H-5B • TB 3,6 bàn • 9,4 góc • 2,7 thẻ • Cờ DỚP SÂN NHÀ, ĐÁ TỆ KHI GẶP, CẦU TÀI, XEN KẼ TÀI/XỈU

- **Aston Villa** · Chấn thương Victor Nilsson Lindelöf, Amadou Onana, Leon Goretzka · Treo giò João Gomes · Nghi ngờ —.  
  XI dự kiến 4-2-3-1 (khớp 9/11) · Zion Suzuki, Matty Cash, Taylor Harwood-Bellis, Tyrone Mings, Ian Maatsen, Boubacar Kamara, Ross Barkley, John McGinn, Emiliano Buendía, Johan Manzambi, Nicolas Jackson.
- **Liverpool** · Chấn thương Wataru Endo, Ryan Gravenberch, Hugo Ekitiké · Treo giò Miloš Kerkez · Nghi ngờ Virgil van Dijk, Conor Bradley. **⚠ XI nguồn vẫn có Miloš Kerkez, mô phỏng đã loại.**  
  XI dự kiến 4-2-3-1 (khớp 7/11) · Alisson Becker, Jeremie Frimpong, Joseph Gomez, Jérémy Jacquet, Miloš Kerkez †, Trey Nyoni, Alexis Mac Allister, Rio Ngumoha, Dominik Szoboszlai, Víctor Muñoz, Alexander Isak.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL835 03:15 Aston Villa – Liverpool: Aston Villa mô phỏng 95đ (João Gomes vắng −2,3đ) • Liverpool mô phỏng 94đ (Miloš Kerkez vắng −4,5đ, Virgil van Dijk nghi ngờ −1,3đ)

| Dòng · Cửa và mốc | Giá · nguồn giờ VN | XS mô hình | EV | Tier · R | Căn cứ và bước hạ | H2H §31 |
|---|---|---:|---:|---|---|---|
| PL835 · Aston Villa 0 FT | @1,971 · Anti 15:42:55 | 50,98% / 51,16% | -0,24% | C · 0R | EV dưới 2% | 1/6 (17%) · 1/3 (33%) |
| PL836 · Xỉu 3,25 bàn FT | @1,971 · Anti 15:42:55 | 56,22% / 56,30% | +4,38% | C · 0,2R | mẫu co 52% < hòa vốn 51% + 3 đ% | 4/9 (44%) · 0,5/5 (10%) |
| PL837 · Tài 11 góc FT | @2,01 · Anti 15:42:55 | 51,03% / 51,00% | -1,93% | C · 0R | EV dưới 2% | 3/8 (38%) · 2/5 (40%) |
| PL838 · Tài 5 góc H1 | @1,926 · Anti 15:42:55 | 60,64% / 60,92% | +10,29% | C+ · 0,8R | B → C+ (§8 lệch 8,4 đ%) | 1/8 (12%) · 0/5 (0%) |
| PL839 · Xỉu 4,5 thẻ FT | @1,73 · Anti 15:42:55 | 58,56% | -2,68% | C · 0R | T1 +3,4 đ%, dưới 5 đ% | 7/9 (78%) · 5/5 (100%) |
| PL418 · Liverpool 0 góc FT | @1,82 · Anti 15:42:55 | 57,27% / 57,78% | +1,32% | C · 0R | EV dưới 2% | 6/9 (67%) · 4/5 (80%) |
| PL840 · BTTS Không | @3,04 · Arc 15:55:06 | 37,45% | +10,38% | A · 0,8R | §8 đạt A · Ưu tiên 1 | 3/9 (33%) · 0/5 (0%) |
| PL841 · Xỉu 5,5 góc Aston Villa | @1,671 · Arc 15:55:06 | 53,87% | -5,04% | C · 0R | mô hình ngược chiều | 7/9 (78%) · 4/5 (80%) |
| PL842 · Tài 5,5 góc Liverpool | @1,971 · Arc 15:55:06 | 56,75% | +7,05% | B · 1,1R | §8 đạt B · Ưu tiên 2 | 5/9 (56%) · 3/5 (60%) |
| PL843 · Aston Villa 0 H1 | @1,943 · Arc 15:55:06 | 50,65% / 51,18% | -0,04% | C · 0R | mô hình ngược chiều | 3/8 (38%) · 2/4 (50%) |
| PL844 · Tài 1,25 bàn H1 | @1,775 · Arc 15:55:06 | 53,53% / 54,58% | -6,61% | C · 0R | mô hình ngược chiều | 5/9 (56%) · 4/5 (80%) |

**Đổi so với lượt trước**

- PL836 · Xỉu 3,25 bàn FT · C 0,1R → **C 0,2R** · @1,971 → @1,971, EV +3,74% → +4,38%, giá Tài 1,862 → 1,917 làm XS công bằng Xỉu tăng.
- PL842 · Tài 5,5 góc Liverpool · B 1,2R → **B 1,1R** · @1,99 → @1,971, EV +7,94% → +7,05%, giá giảm, EV giảm.

### 03:15 · PL · Ipswich Town – Chelsea

**Mẫu** · Ipswich Town 15 (7 cùng sân) · Chelsea 15 (7 cùng sân). Elo 1680–1876. Nguy cơ xoay tua §23 · Ipswich Town, Chelsea.  
**Trọng tài** · Darren England · 45 trận/12 tháng · 4,27 vàng/trận so với 3,89 của giải · 2 đỏ · 22,24 lỗi/trận · TRUNG BÌNH.  
H2H 5 năm · 2 trận • Ipswich Town 1T-1H-0B • TB 3,0 bàn • 15,0 góc • 6,0 thẻ • H2H MỎNG

- **Ipswich Town** · Chấn thương Exequiel Palacios · Treo giò — · Nghi ngờ Emersonn, Darnell Furlong.  
  XI dự kiến 4-3-3 (khớp 9/11) · Christian Walton, Abdoul Ouattara, Issa Diop, Dara O'Shea, Leif Davis, Florentino, Azor Matusiwa, Saša Lukić, Abdul Fatawu, Zian Flemming, Jack Clarke.
- **Chelsea** · Chấn thương Aaron Anselmino, Jorrel Hato, Reece James, Emanuel Emegha · Treo giò — · Nghi ngờ João Pedro.  
  XI dự kiến 4-2-3-1 (khớp 7/11) · Emiliano Martínez, Malo Gusto, Josh Acheampong, Maxence Lacroix, Pep Chavarría, Jordan Henderson, Moisés Caicedo, Cole Palmer, Morgan Rogers, Pedro Neto, Jamie Gittens.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PL845 03:15 Ipswich Town – Chelsea: Ipswich Town mô phỏng 97đ (Emersonn nghi ngờ −1,5đ, Exequiel Palacios vắng −1,9đ) • Chelsea mô phỏng 99đ (João Pedro nghi ngờ −1,0đ)

| Dòng · Cửa và mốc | Giá · nguồn giờ VN | XS mô hình | EV | Tier · R | Căn cứ và bước hạ | H2H §31 |
|---|---|---:|---:|---|---|---|
| PL845 · Ipswich Town +1 FT | @1,917 · Anti 15:42:55 | 64,74% / 65,22% | +11,09% | C · 0R | A → C+ (§14(8) chỉ 1đ, 1 bàn/5 trận, đối thủ 10đ) → C (§14(1) giá đi ngược) | 2/2 (100%) · 1/1 (100%) |
| PL846 · Xỉu 3 bàn FT | @2 · Anti 15:42:55 | 54,34% | +2,14% | C · 0,1R | mẫu co 49% < hòa vốn 50% + 3 đ% | 1/2 (50%) · 1/1 (100%) |
| PL847 · Xỉu 10 góc FT | @1,826 · Anti 15:42:55 | 59,37% / 59,88% | +0,13% | C · 0R | EV dưới 2% | 0/2 (0%) · 0/1 (0%) |
| PL848 · Xỉu 4,5 góc H1 | @1,847 · Anti 15:42:55 | 62,18% | +3,04% | C · 0,1R | mẫu co 52% < hòa vốn 54% + 3 đ% | 1/2 (50%) · 1/1 (100%) |
| PL849 · Tài 4,5 thẻ FT | @1,82 · Anti 15:42:55 | 61,26% | +6,69% | C+ · 0,6R | T1 +8,8 đ%, đạt, T3 tối đa C+ | 1/2 (50%) · 1/1 (100%) |
| PL419 · Ipswich Town +1,5 góc FT | @1,847 · Anti 15:42:55 | 54,22% | -2,46% | C · 0R | EV dưới 2% | 0/2 (0%) · 0/1 (0%) |
| PL850 · BTTS Không | @2,35 · Arc 15:55:06 | 41,08% | -2,21% | C · 0R | mô hình ngược chiều | 1/2 (50%) · 1/1 (100%) |
| PL851 · Xỉu 4,5 góc Ipswich Town | @1,625 · Arc 15:55:06 | 60,24% | -3,59% | C · 0R | mô hình ngược chiều | 2/2 (100%) · 1/1 (100%) |
| PL852 · Xỉu 5,5 góc Chelsea | @1,84 · Arc 15:55:06 | 61,46% | +6,58% | C · 0,3R | mẫu co 54% < hòa vốn 54% + 3 đ% | 0/2 (0%) · 0/1 (0%) |
| PL853 · Ipswich Town +0,5 H1 | @1,806 · Arc 15:55:06 | 65,70% | +5,41% | C · 0,3R | mẫu ≤ thị trường | 2/2 (100%) · 1/1 (100%) |
| PL854 · Xỉu 1,25 bàn H1 | @1,917 · Arc 15:55:06 | 56,21% / 56,59% | -1,01% | C · 0R | mẫu ≤ thị trường | 0,5/2 (25%) · 0,5/1 (50%) |

**Đổi so với lượt trước**

- PL845 · Ipswich Town +1 FT · C 0,3R → **C 0R** · @2,02 → @1,917, EV +7,02% → +11,09%, mốc +0,75 → +1, §14(1) khóa R.
- PL846 · Xỉu 3 bàn FT · C 0R → **C 0,1R** · @1,926 → @2, EV -0,61% → +2,14%, giá tăng, EV vượt 2%.
- PL848 · Xỉu 4,5 góc H1 · C 0R → **C 0,1R** · mới có giá, EV +3,04%.
- PL849 · Tài 4,5 thẻ FT · C 0R → **C+ 0,6R** · mới có giá, EV +6,69%.
- PL852 · Xỉu 5,5 góc Chelsea · C 0R → **C 0,3R** · mới có giá, EV +6,58%.
- PL853 · Ipswich Town +0,5 H1 · C 0R → **C 0,3R** · @2,1 → @1,806, EV +0,80% → +5,41%, mốc +0,25 → +0,5, EV vượt 2%.

### 03:15 · PT · Estoril – Alverca

**Mẫu** · Estoril 14 (7 cùng sân) · Alverca 15 (7 cùng sân). Estoril mới đá 14 trận giải, trận Marítimo dời đến 05/01/2027 và không có cúp châu lục để bù. Elo 1501–1546. Nguy cơ xoay tua §23 · không.  
**Trọng tài** · Cláudio Pereira · 29 trận/12 tháng · 5,34 vàng/trận so với 4,97 của giải · 4 đỏ · 28,76 lỗi/trận · TRUNG BÌNH.  
H2H 5 năm · 2 trận • Estoril 1T-1H-0B • TB 3,5 bàn • 9,0 góc • 5,0 thẻ • H2H MỎNG

- **Estoril** · Chấn thương Fabrício Garcia, Isra Salazar · Treo giò Ferro · Nghi ngờ —.  
  XI dự kiến 5-4-1 (khớp 7/11) · Martin Turk, Stélios Andreou, Xavi Sintes, Samuel Amissah, Ricard Sánchez, Axel Camblan, Rafik Guitane, Jordan Holsgrove, Antef Tsoungui, João Carvalho, Yanis Begraoui.
- **Alverca** · Chấn thương Sabit Abdulai, Bastien Meupiyou, Zé Rafael · Treo giò Davy Gui · Nghi ngờ —.  
  XI dự kiến 3-4-3 (khớp 8/11) · Matheus Mendes, Steven Baseya, Sergi Gómez, Julián Martínez, Diogo Spencer, Rayan Lucas, Ian Luccas, Isaac James, André Vidigal, Dawda Camara, Chiquinho.

ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) PT280 03:15 Estoril – Alverca: Estoril mô phỏng 97đ (Ferro vắng −3,3đ) • Alverca mô phỏng 97đ (Davy Gui vắng −2,6đ)

| Dòng · Cửa và mốc | Giá · nguồn giờ VN | XS mô hình | EV | Tier · R | Căn cứ và bước hạ | H2H §31 |
|---|---|---:|---:|---|---|---|
| PT280 · Alverca 0 FT | @1,962 · Anti 15:47:18 | 55,28% / 55,53% | +6,04% | B · 0,9R | §8 đạt B · Ưu tiên 2 | 0/1 (0%) · 0/1 (0%) |
| PT281 · Xỉu 2,5 bàn FT | @1,962 · Anti 15:47:18 | 49,80% | -3,54% | C · 0R | mô hình ngược chiều | 1/2 (50%) · 0/1 (0%) |
| PT282 · Góc FT · BỎ | — · kiểm 15:55:06 | 53,94% | — | C · 0R | §40(c) BỎ, thiếu giá | 2/2 (100%) · 1/1 (100%) (TC Xỉu 10,5) |
| PT283 · Góc H1 · BỎ | — · kiểm 15:55:06 | 61,70% | — | C · 0R | §40(c) BỎ, thiếu giá | 1/2 (50%) · 0/1 (0%) (TC Xỉu 5,5) |
| PT284 · Thẻ FT · BỎ | — · kiểm 15:55:06 | 53,86% | — | C · 0R | §40(c) BỎ, thiếu giá | 0/2 (0%) · 0/1 (0%) (TC Xỉu 4,5) |
| PT208 · Chấp góc FT · BỎ | — · kiểm 15:55:06 | 54,40% | — | C · 0R | §40(c) BỎ, thiếu giá | 2/2 (100%) · 1/1 (100%) (TC Alverca +1,5) |
| PT285 · BTTS Không | @2,23 · Arc 15:55:07 | 45,81% | -0,94% | C · 0R | mẫu ≤ thị trường | 0/2 (0%) · 0/1 (0%) |
| PT286 · Góc đội nhà FT · BỎ | — · kiểm 15:55:07 | 52,27% | — | C · 0R | §40(c) BỎ, thiếu giá | 2/2 (100%) · 1/1 (100%) (TC Xỉu 5,5) |
| PT287 · Góc đội khách FT · BỎ | — · kiểm 15:55:07 | 52,91% | — | C · 0R | §40(c) BỎ, thiếu giá | 1/2 (50%) · 0/1 (0%) (TC Xỉu 4,5) |
| PT288 · Alverca 0 H1 | @1,943 · Arc 15:55:07 | 52,83% / 53,52% | +2,96% | C+ · 0,2R | §18b đủ C+ | 1/2 (50%) · 0/1 (0%) |
| PT289 · Xỉu 1 bàn H1 | @2,04 · Arc 15:55:07 | 56,09% / 55,73% | +6,47% | B · 0,9R | §8 đạt B · Ưu tiên 1 | 0/1 (0%) · 0/1 (0%) |

CỜ ĂN MAY (ĐANG THỬ, không đổi tier) PT280 03:15 Estoril (Nhà) – Alverca (Khách) Alverca 0 • tier B: đội được chọn +0,3 bàn/trận so với mức sút trúng đích, đối thủ −1,0, lệch +1,2

## Cờ và Shadow · ĐANG THỬ

**CỜ ODDS LẠ** · Không có. **CỜ ĂN MAY** · 1 dòng PT280, đã ghi tại trận. **Shadow §36** · 4 kèo theo dõi, không cộng thêm R.

- PL788 · Coventry City – Brentford · Xỉu 4,5 góc H1 @1,885 · EV +9,56% · B → C+ (§8 lệch 8,1 đ%).
- PL798 · Crystal Palace – AFC Bournemouth · Xỉu 4,5 góc H1 @1,901 · EV +10,45% · B → C+ (§8 lệch 8,5 đ%).
- PL414 · Crystal Palace – AFC Bournemouth · AFC Bournemouth -1 góc FT @1,84 · EV +10,58% · B → C+ (§8 lệch 8,6 đ%).
- PL838 · Aston Villa – Liverpool · Tài 5 góc H1 @1,926 · EV +10,29% · B → C+ (§8 lệch 8,4 đ%).

## Quant B · Dự kiến trước trận

```text
QUANT B • CHẠY THỬ (chỉ trên giấy, không phải kèo để vào)
• 02:30 Coventry City – Brentford: Coventry City +0,5 @2,02 • Quant B không chọn, chỉ đo giá
• 02:30 Fulham – Arsenal: Fulham +1 @2,06 • Quant B CHỌN
• 02:30 Manchester United – Sunderland: Sunderland +1 @1,847 • Quant B CHỌN
• 03:15 Estoril – Alverca: Alverca 0 @1,962 • Quant B không chọn, chỉ đo giá
• 03:15 Ipswich Town – Chelsea: Ipswich Town +0,75 @2,02 • Quant B không chọn, chỉ đo giá
Tới nay: 0/150 kèo đo xong, chưa có gì để kết luận.
Quant B, đủ loại kèo, chọn trên giấy theo giá tốt nhất (dự kiến, chỉ tính khi chốt T−20):
• 02:30 Coventry City – Brentford: Xỉu 4,5 góc H1 @1,92 1xBet (giá hợp lý 1,85)
• 02:30 Crystal Palace – AFC Bournemouth: Xỉu 4,5 góc H1 @1,95 1xBet (giá hợp lý 1,857), AFC Bournemouth -1 góc FT @1,84 Pinnacle (giá hợp lý 1,802)
• 02:30 Newcastle United – Nottingham Forest: Xỉu 2,75 bàn @1,894 1xBet (giá hợp lý 1,837)
• 03:15 Aston Villa – Liverpool: Tài 5 góc H1 @1,926 Pinnacle (giá hợp lý 1,885)
• 03:15 Ipswich Town – Chelsea: Xỉu 4,5 góc H1 @1,94 1xBet (giá hợp lý 1,874), Chelsea -2 góc FT @2,17 Pinnacle (giá hợp lý 2,11)
• Không có kèo nào đủ lời: Fulham – Arsenal, Manchester United – Sunderland, Estoril – Alverca.
• Đã soi 10 loại kèo mỗi trận ở Pinnacle, 1xBet, Stake, bet365; Estoril – Alverca thiếu số góc cả trận, góc đội nhà, góc đội khách, chấp góc, góc H1.
```
