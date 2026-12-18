# Bundesliga · Phân tích trước trận 19/12/2026 (giờ Việt Nam)

Codex chạy theo yêu cầu ngày 18/12. Đã đọc toàn văn `rules/quy_chuan.md`. SHA-256 rút gọn **87ea2e9d3a7f** khớp bộ máy và metadata 6 tab. Đạt 270/270 ca kiểm, C33 đạt 0 lỗi.

**Cổng mô phỏng ĐẠT 0 lỗi** trên `doc_lai.json` và `so_do.json` có sẵn. Kế hoạch gồm **4.400 ô** tab Bundesliga, kèm ghi chú C1 và danh sách ngày B1. Không đọc lại hay ghi Google Sheet. Không có lỗi bộ máy do cổng báo.

## Kèo chính (A/B)

5 trận, 30 kèo · 0 A · 7 B · 4 C+ · 19 C · **0 kèo chờ giá**. C không vào. Thẻ tính riêng, cả 5 đều C. Bộ lọc T1 yêu cầu XS mô hình cao hơn thị trường ít nhất 5 điểm phần trăm, giá ≤ 2,00 và trọng tài đủ mẫu, không ngược cửa từ 0,5 vàng/trận.

| Giờ | TOP 1 | TOP 2 |
|---|---|---|
| 02:30 | Werder Bremen +4,5 góc FT @1,943 · EV +8,4% | Không có kèo thứ hai đạt B |
| 21:30 | Leverkusen – Frankfurt, Xỉu 4 bàn FT @1,926 · EV +9,8% | Frankfurt +1,25 bàn FT @1,971 · EV +7,8% |

Hai TOP 21:30 cùng trận và có tương quan. Nếu Leverkusen thắng đậm, cả hai có thể cùng thua. Mục 14(3) chỉ ghi nhận.

**Shadow theo dõi (ĐANG THỬ, mục 36)** · Bayern – Bremen có 2 kèo từ B xuống C+ do lệch thị trường trên 8 điểm phần trăm. Bremen +1,5 bàn @1,99 lệch 9,7 điểm và Xỉu 5 góc H1 @1,826 lệch 8,4 điểm. Theo dõi riêng, không tính vào A/B, không có R mặc định. Khung 21:30 không có.

## Cách đọc và nguồn

- Cả 30 dòng dùng **Pinnacle lúc 07:41:43 ngày 18/12/2026** (UTC+7), gói Anti `BL_truoc_0741.json` thu lúc 07:43:22. Đã khớp mốc và cả hai giá từng kèo. Chưa có cặp giá đối chứng hoặc lần chụp thứ hai để kiểm mục 16(c1)(d) và 14(1).
- XS mô hình theo giá = (1 + EV mô hình) / giá, như kết luận của máy. EV trong bảng đã phối hợp mô hình, mẫu và thị trường theo mục 8. H2H ghi số lần đạt tương đương trên mẫu tính được, toàn bộ trước rồi cùng sân. Mục 31 chỉ ghi chú. Mẫu số có thể giảm do hoàn kèo hoặc thiếu số liệu.
- Mẫu theo thứ tự thắng–hòa–bại, bàn ghi–lọt. Bayern có 10 trận Bundesliga + 5 C1, Leverkusen có 10 Bundesliga + 5 EL. **8 đội còn lại chỉ có 13/15** vì nguồn mùa 2026/27 mới có 13 vòng Bundesliga và các đội này không dự C1/EL. Tất cả đủ tối thiểu 8 trận.
- XI chính thức chưa công bố. Độ khớp là số người có mặt trong cả XI dự kiến FotMob và XI mô phỏng. Cầu thủ nghi ngờ chưa xác nhận, vẫn có thể xuất hiện trong XI dự kiến. Chưa áp các bước dành riêng cho chốt T−20.
- **Anti → máy** ghi tổng thẻ quy đổi của cả hai bên trong mẫu mỗi đội. Anti tổng hợp thống kê trận, máy chuẩn hóa sự kiện theo mục 12, gồm thẻ ngoài sân và cách tính vàng thứ hai. Giữ số máy. Cả 134 lượt trận trong mẫu phong độ khớp trận, sân, bàn H1/FT, góc H1/FT, xG, sút và sút trúng. Cả 5 trọng tài khớp tên và số liệu 12 tháng, trung bình giải 3,76 vàng/trận.

## 02:30 · Bayern München – Werder Bremen

**Ưu tiên** · 1. Werder Bremen +4,5 góc FT

| Thị trường | Cửa và mốc | Giá | XS mô hình | EV | Tier | Lý do | H2H toàn bộ · cùng sân |
|---|---|---:|---:|---:|:---:|---|---|
| Chấp bàn FT | Werder Bremen +1,5 | 1,99 | 62,3% | +17,0% | C+ | B → C+ do lệch 9,7 điểm phần trăm | 2/8 (25%) · 1/4 (25%) |
| T/X bàn FT | Xỉu 3,75 | 1,98 | 52,5% | -3,0% | C | Mẫu co 44,2% dưới hòa vốn 50,5% | 4/8 (50%) · 2/4 (50%) |
| T/X góc FT | Tài 10,5 | 1,943 | 48,0% | -3,6% | C | EV mô hình âm | 4/8 (50%) · 3/4 (75%) |
| T/X góc H1 | Xỉu 5 | 1,826 | 65,0% | +9,6% | C+ | B → C+ do lệch 8,4 điểm phần trăm | 5/8 (62%) · 2/4 (50%) |
| T/X thẻ FT | Xỉu 3 | 1,885 | 61,2% | +1,5% | C | Đạt T1 nhưng chênh 361 Elo, hệ số 0,92 | 2/4 (50%) · 2/3 (67%) |
| Chấp góc FT | Werder Bremen +4,5 | 1,943 | 59,3% | +8,4% | B | Dự kiến 7,2–3,5 góc, mẫu đạt 68% | 5/8 (62%) · 3/4 (75%) |

- **Trọng tài** Timo Gerach · 17 trận, 3,88 vàng/trận, 2 đỏ, 19,88 lỗi/trận · trung bình.
- **H2H 5 năm** · 8 trận • Bayern München 7T-0H-1B • TB 3,8 bàn • 9,1 góc • 2,8 thẻ • KHẮC TINH, XEN KẼ TÀI/XỈU
- **Đối chiếu H2H** · ESPN bù 1 góc H1 ngày 09/11/2022, độ phủ 7/8 → 8/8.

**Bayern München** · 15 trận, 6T-6H-3B, 36–23 · nhà 7 trận, 3T-3H-1B, 22–11 · Thẻ Anti → máy 42 → 43 (vàng/đỏ khác ở 2 trận).

- Máy cảnh báo hai nguồn đánh giá XI Bayern khác nhau (mục 27).
- Chấn thương — Harry Kane (+4 ít ra sân) • treo giò — Joshua Kimmich • chưa chắc thi đấu — Michael Olise, Lennart Karl.
- XI dự kiến 4-2-3-1 (khớp 10/11) · Jonas Urbig, Josip Stanišić, Dayot Upamecano, Jonathan Tah, Nathaniel Brown, Tom Bischof, Aleksandar Pavlović, Michael Olise, Lennart Karl, Alphonso Davies, Luis Díaz.

**Werder Bremen** · 13 trận, 5T-4H-4B, 25–23 · khách 6 trận, 1T-2H-3B, 8–12 · Thẻ Anti → máy 44 → 46 (vàng/đỏ khác ở 3 trận).

- Chấn thương — Olivier Deman, Youri Regeer (+6 ít ra sân) • treo giò — Marco Friedl • không có ca nghi ngờ • có thể dự bị — Eren Dinkçi.
- XI dự kiến 4-2-3-1 (khớp 10/11) · Karl Hein, Arthur, Amos Pieper, Oskar Wójcik, Mick Schmetgens, Ludovit Reis, Senne Lynen, Justin Njinmah, Chuki, Marco Grüll, Niclas Füllkrug.

## 21:30 · Augsburg – Paderborn

**Ưu tiên** · KHÔNG VÀO, không có A/B

| Thị trường | Cửa và mốc | Giá | XS mô hình | EV | Tier | Lý do | H2H toàn bộ · cùng sân |
|---|---|---:|---:|---:|:---:|---|---|
| Chấp bàn FT | Paderborn +0,75 | 2,15 | 54,4% | +9,3% | C | B → C+ vì 4/10 gần nhất, xuống C vì chỉ số tấn công 0,86 | Không có trận |
| T/X bàn FT | Xỉu 3,5 | 1,926 | 55,5% | -1,3% | C | Mẫu co 46,4% dưới hòa vốn 51,9% | Không có trận |
| T/X góc FT | Tài 10 | 1,877 | 48,5% | -4,2% | C | EV mô hình âm | Không có trận |
| T/X góc H1 | Tài 4,5 | 1,826 | 54,2% | -1,3% | C | EV mô hình âm, Paderborn yếu hơn mẫu ở hàng công | Không có trận |
| T/X thẻ FT | Xỉu 3,5 | 1,917 | 54,1% | -1,4% | C | XS mô hình chỉ hơn thị trường 4,5 điểm phần trăm | Không có trận |
| Chấp góc FT | Augsburg -1,5 | 1,926 | 51,9% | -4,1% | C | Mẫu co 47,6% dưới hòa vốn 51,9% | Không có trận |

- **Trọng tài** Harm Osmers · 26 trận, 3,73 vàng/trận, 1 đỏ, 20,85 lỗi/trận · trung bình.
- **H2H 5 năm** · 0 trận • Augsburg 0T-0H-0B • H2H MỎNG
- **Đối chiếu H2H** · Hai bên đều không có trận chính thức trong 5 năm. Các lần gặp từ 2020 trở về trước chỉ để tham khảo.

**Augsburg** · 13 trận, 5T-3H-5B, 31–25 · nhà 7 trận, 3T-3H-1B, 14–8 · Thẻ Anti → máy 50 → 56 (vàng/đỏ khác ở 4 trận).

- Hai cầu thủ ít ra sân chấn thương • không ai treo giò • chưa chắc thi đấu — Robin Fellhauer (+6 ít ra sân) • có thể dự bị — Han-Noah Massengo, Michael Gregoritsch.
- XI dự kiến 3-4-2-1 (khớp 8/11) · Finn Dahmen, Juma Bah, Chrislain Matsima, Calvin Brackelmann, Marius Wolf, Robin Fellhauer, Fabian Rieder, Hennes Behrens, Anton Kade, Mert Kömür, Rodrigo Ribeiro.

**Paderborn** · 13 trận, 3T-4H-6B, 17–21 · khách 6 trận, 0T-3H-3B, 2–10 · Thẻ Anti → máy 38 → 40 (vàng/đỏ khác ở 2 trận).

- Chấn thương — Laurin Curda (+1 ít ra sân) • không ai treo giò • chưa chắc thi đấu — Mattes Hansen (+2 ít ra sân) • có thể dự bị — Raphael Obermair, Laurin Ulrich, Gabriel Vidović, Marvin Pieringer.
- XI dự kiến 3-1-4-2 (khớp 7/11) · Nahuel Noll, Felix Götze, Tjark Scheller, Mattes Hansen, Santiago Castañeda, Jano ter Horst, Ruben Müller, Tom Baack, Clemens Lippmann, Stefano Marino, Steffen Tigges.

## 21:30 · Bayer Leverkusen – Eintracht Frankfurt

**Ưu tiên** · 1. Xỉu 4 bàn FT · 2. Eintracht Frankfurt +1,25 FT · B dự phòng vì đủ hai ưu tiên — Eintracht Frankfurt +3 góc FT

| Thị trường | Cửa và mốc | Giá | XS mô hình | EV | Tier | Lý do | H2H toàn bộ · cùng sân |
|---|---|---:|---:|---:|:---:|---|---|
| Chấp bàn FT | Eintracht Frankfurt +1,25 | 1,971 | 60,2% | +7,8% | B | Dự kiến 2,27–1,47 bàn, mẫu đạt 55% | 1,5/9 (17%) · 0,5/5 (10%) |
| T/X bàn FT | Xỉu 4 | 1,926 | 58,7% | +9,8% | B | Kỳ vọng 3,7 bàn, mẫu đạt 72% | 3/6 (50%) · 3/3 (100%) |
| T/X góc FT | Xỉu 10,5 | 1,99 | 48,0% | -4,2% | C | Kỳ vọng 11,5 góc, EV mô hình âm | 5/9 (56%) · 3/5 (60%) |
| T/X góc H1 | Tài 5 | 1,885 | 57,6% | +1,7% | C | EV dưới 2% | 4/7 (57%) · 2/5 (40%) |
| T/X thẻ FT | Tài 4 | 1,84 | 51,3% | -4,3% | C | XS mô hình kém thị trường 0,4 điểm phần trăm | 2/7 (29%) · 2/5 (40%) |
| Chấp góc FT | Eintracht Frankfurt +3 | 1,80 | 63,1% | +5,8% | B | Kỳ vọng 6,6–4,8 góc, mẫu đạt 67% | 7/9 (78%) · 4/5 (80%) |

- **Trọng tài** Daniel Siebert · 33 trận, 3,67 vàng/trận, 3 đỏ, 22,30 lỗi/trận · trung bình.
- **H2H 5 năm** · 9 trận • Bayer Leverkusen 8T-0H-1B • TB 4,1 bàn • 10,0 góc • 3,2 thẻ • KHẮC TINH, DỚP SÂN NHÀ
- **Đối chiếu H2H** · ESPN bù 5 góc H1 ngày 15/10/2022 và 2 góc H1 ngày 03/05/2022, độ phủ 7/9 → 9/9. H2H bất lợi cho Frankfurt +1,25, chỉ đạt 0,5/5 cùng sân.

**Bayer Leverkusen** · 15 trận, 12T-0H-3B, 36–15 · nhà 7 trận, 5T-0H-2B, 17–7 · Thẻ Anti → máy 67 → 69 (vàng/đỏ khác ở 3 trận).

- Hai cầu thủ ít ra sân chấn thương • không ai treo giò • 1 cầu thủ ít ra sân chưa chắc thi đấu • có thể dự bị — Facundo Medina, Malik Tillman, Patrik Schick.
- XI dự kiến 4-2-3-1 (khớp 8/11) · Mark Flekken, Jarell Quansah, Loïc Badé, Edmond Tapsoba, Miguel Gutiérrez, Equi Fernández, Aleix García, Moussa Diaby, Ibrahim Maza, Afonso Moreira, Christian Kofane.

**Eintracht Frankfurt** · 13 trận, 5T-5H-3B, 22–25 · khách 7 trận, 1T-4H-2B, 12–17 · Thẻ Anti → máy 59 → 63 (vàng/đỏ khác ở 4 trận).

- Chấn thương — Robin Koch (+2 ít ra sân) • không ai treo giò • 2 cầu thủ ít ra sân chưa chắc thi đấu • có thể dự bị — Ritsu Doan.
- XI dự kiến 4-4-2 (khớp 9/11) · Noah Atubolu, Ansgar Knauff, Jeremiaha Maluze, Lilian Brassier, Elias Baum, Farès Chaïbi, Noël Aséko, Raphael Onyedika, Can Uzun, Younes Ebnoutalib, Jonathan Burkardt.

## 21:30 · Elversberg – Hamburger SV

**Ưu tiên** · 1. Tài 3 bàn FT

| Thị trường | Cửa và mốc | Giá | XS mô hình | EV | Tier | Lý do | H2H toàn bộ · cùng sân |
|---|---|---:|---:|---:|:---:|---|---|
| Chấp bàn FT | Hamburger SV +0,5 | 2,15 | 50,7% | +3,7% | C | Mẫu co chỉ hơn hòa vốn 1,2 điểm phần trăm | 2/4 (50%) · 0/2 (0%) |
| T/X bàn FT | Tài 3 | 1,833 | 61,1% | +7,3% | B | Kỳ vọng 3,7 bàn, mẫu đạt 68% | 1/3 (33%) · 1/1 (100%) |
| T/X góc FT | Xỉu 10,5 | 1,794 | 52,5% | -2,8% | C | EV mô hình âm | 2/4 (50%) · 1/2 (50%) |
| T/X góc H1 | Tài 4,5 | 1,752 | 60,8% | -1,1% | C | EV dưới 2%, mẫu 54% dưới hòa vốn | 1/4 (25%) · 1/2 (50%) |
| T/X thẻ FT | Tài 4 | 1,847 | 54,1% | -2,2% | C | XS mô hình chỉ hơn thị trường 2,7 điểm phần trăm | 2/4 (50%) · 2/2 (100%) |
| Chấp góc FT | Hamburger SV +2 | 1,84 | 80,7% | +23,3% | C+ | Lệch 15,6 điểm phần trăm, vượt cả ngưỡng 10 của mục 36 (ĐANG THỬ) | 3/4 (75%) · 1/2 (50%) |

- **Trọng tài** Daniel Schlager · 28 trận, 3,96 vàng/trận, 1 đỏ, 20,29 lỗi/trận · trung bình.
- **H2H 5 năm** · 4 trận • Elversberg 2T-1H-1B • TB 2,5 bàn • 11,0 góc • 4,5 thẻ
- **Đối chiếu H2H** · Ngày 26/10/2024 có 6 → 7 thẻ, trung bình 4,25 → 4,50 thẻ/trận.

**Elversberg** · 13 trận, 6T-1H-6B, 26–27 · nhà 6 trận, 4T-0H-2B, 17–11 · Thẻ Anti → máy 49 → 52 (vàng/đỏ khác ở 3 trận).

- Chấn thương — Cole Campbell • không ai treo giò • không có ca nghi ngờ • có thể dự bị — David Mokwa.
- XI dự kiến 4-2-3-1 (khớp 10/11) · Nicolas Kristof, Luca Sirch, Lukas Pinckert, Maximilian Rohr, Lasse Günther, Felix Keidel, Łukasz Poręba, Lukas Petkov, Francis Onyeka, Tom Zimmerschied, Noel Futkeu.

**Hamburger SV** · 13 trận, 5T-1H-7B, 13–28 · khách 7 trận, 2T-0H-5B, 6–18 · Thẻ Anti → máy 55 → 57 (vàng/đỏ khác ở 4 trận).

- Chấn thương — Warmed Omari (+3 ít ra sân) • không ai treo giò • 1 cầu thủ ít ra sân chưa chắc thi đấu • có thể dự bị — Albert Sambi Lokonga, Patson Daka.
- XI dự kiến 3-1-4-2 (khớp 8/11) · Daniel Heuer Fernandes, Mario Vušković, Martin Adeline, Sebastiaan Bornauw, Zakaria El Ouahdi, Nicolás Capaldo, Fábio Vieira, Albert Grønbæk, David Møller Wolfe, Otto Stange, Alexander Røssing.

## 21:30 · Mainz 05 – 1. FC Köln

**Ưu tiên** · 1. Köln +0,5 FT · 2. Tài 3 bàn FT

| Thị trường | Cửa và mốc | Giá | XS mô hình | EV | Tier | Lý do | H2H toàn bộ · cùng sân |
|---|---|---:|---:|---:|:---:|---|---|
| Chấp bàn FT | 1. FC Köln +0,5 | 1,909 | 60,0% | +7,4% | B | Dự kiến 1,74–1,68 bàn, mẫu đạt 62% | 6/7 (86%) · 2/3 (67%) |
| T/X bàn FT | Tài 3 | 1,952 | 55,8% | +5,5% | B | Kỳ vọng 3,4 bàn, mẫu đạt 62% | 2/6 (33%) · 1/3 (33%) |
| T/X góc FT | Xỉu 10,5 | 1,84 | 53,4% | -3,9% | C | EV mô hình âm | 3/7 (43%) · 1/3 (33%) |
| T/X góc H1 | Tài 5 | 2,01 | 49,1% | -4,0% | C | EV mô hình âm | 3/6 (50%) · 1/2 (50%) |
| T/X thẻ FT | Xỉu 4 | 2,05 | 55,7% | +6,0% | C | Giá trên 2,00 và trọng tài chỉ có 6 trận | 0/6 (0%) · 0/3 (0%) |
| Chấp góc FT | 1. FC Köln +2 | 1,909 | 55,4% | +2,7% | C+ | Mẫu co 56,0% vượt hòa vốn 52,4%, EV dưới 5% | 5/7 (71%) · 2/3 (67%) |

- **Trọng tài** Max Burda · 6 trận, 4 vàng/trận, 1 đỏ, 24,33 lỗi/trận · mẫu mỏng.
- **H2H 5 năm** · 7 trận • Mainz 05 1T-3H-3B • TB 2,6 bàn • 10,4 góc • 6,4 thẻ • KHẮC TINH
- **Đối chiếu H2H** · Ngày 24/08/2025 có 4 → 5 thẻ, ngày 15/04/2023 có 5 → 6. Trung bình 6,14 → 6,43 thẻ/trận. ESPN bù 3 góc H1 ngày 22/10/2022, độ phủ 6/7 → 7/7.

**Mainz 05** · 13 trận, 5T-1H-7B, 25–28 · nhà 7 trận, 1T-1H-5B, 10–17 · Thẻ Anti → máy 49 → 51 (vàng/đỏ khác ở 2 trận).

- Chấn thương — Kacper Potulski (+3 ít ra sân) • không ai treo giò • 1 cầu thủ ít ra sân chưa chắc thi đấu • có thể dự bị — Phillipp Mwene, Kaishu Sano, Lee Jae-Sung, Sheraldo Becker.
- XI dự kiến 3-5-2 (khớp 7/11) · Robin Zentner, Danny da Costa, Fabio Gruber, Stefan Posch, Silvan Widmer, Eric Martel, Dominik Kohr, Nadiem Amiri, Anthony Caci, Ransford Königsdörffer, Phillip Tietz.

**1. FC Köln** · 13 trận, 4T-4H-5B, 20–18 · khách 6 trận, 0T-2H-4B, 4–11 · Thẻ Anti → máy 57 → 58 (vàng/đỏ khác ở 1 trận).

- Chấn thương — Marvin Schwäbe (+7 ít ra sân) • không ai treo giò • chưa chắc thi đấu — Mikey Moore (+3 ít ra sân) • có thể dự bị — Borna Sosa.
- XI dự kiến 3-4-2-1 (khớp 9/11) · Ron-Robert Zieler, Sebastian Sebulonsen, Jahmai Simpson-Pusey, Luka Lochoshvili, Ísak Jóhannesson, Tom Krauß, Paul Okon-Engstler, Gideon Mensah, Mikey Moore, Linton Maina, Saïd El Mala.

---
Hồ sơ trong `results/` gồm `bien_ban_BL_19-12.json`, `ke_hoach_ghi_BL_19-12.json`, `engine_19-12.json` và `sheet_engine_19-12.json`. Hai tệp engine giữ nguyên tên.
