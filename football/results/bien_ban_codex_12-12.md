# Biên bản phân tích trước trận 12/12/2026

Giờ Việt Nam (UTC+7). Đã đọc toàn văn `rules/quy_chuan.md`, SHA-256 rút gọn `9a48ff37aaac`. Metadata A1 đồng bộ đủ sáu tab. 241 ca kiểm ý nghĩa ĐẠT. C33 ĐẠT 0 lỗi với bốn gói Anti, đủ 14 trận. ClubElo cập nhật 1.702 đội, 0 đội đổi Elo.

| Lượt | Kết quả cổng | Trận / kèo | Ô kế hoạch |
|---|---|---:|---:|
| LL, BL, J1, PL | BỊ CHẶN, 3 lỗi C32.2 của J1 | 14 / 81 trong phạm vi | 0 xuất từ lượt gộp |
| LL, BL, PL | ĐẠT, 0 lỗi | 11 / 66 | 7.733 |

Kế hoạch ba tab `ke_hoach_ghi_12-12_LL-BL-PL.json` gồm 2.109 ô LL, 3.515 ô BL, 2.109 ô PL và một mục chứa yêu cầu cấu hình. Tệp có hậu tố ba tab để dễ nhận diện phạm vi. Cả BL 02:30 và LL 03:00 đã qua cổng.

### J1 bị chặn

Cổng ghi các lỗi sau trong `bien_ban_12-12.json`.

```
 - J1 250: C32.2 AV dài 1742 ký tự > 1600 (tinh gọn)
 - J1 255: C32.2 AV dài 1680 ký tự > 1600 (tinh gọn)
 - J1 260: C32.2 AV dài 1606 ký tự > 1600 (tinh gọn)
```

AV250 thuộc chấp bàn Cerezo Osaka – Machida Zelvia. AV255 thuộc chấp bàn Shimizu S-Pulse – Vissel Kobe. AV260 thuộc chấp bàn Gamba Osaka – Tokyo Verdy. Bộ máy dừng xuất J1 ở C32.2. Theo A1, kèo, tier, Ưu tiên và TOP của ba trận này chưa đủ điều kiện công bố. J1 bỏ kèo thẻ theo mục 29(g).

### TOP từng khung giờ

- **02:30** • ★ TOP 1 Hamburger SV – Schalke 04 • Hamburger SV -0,25 FT @1,98 (B, EV +5,2%)
- **03:00** • Không có TOP.
- **12:00** • J1 bị chặn.
- **14:00** • J1 bị chặn.
- **20:00** • ★ TOP 1 Levante – Deportivo Alavés • Xỉu 9,5 góc FT @1,917 (B, EV +8,6%) • ★ TOP 2 Levante – Deportivo Alavés • Tài 2,5 bàn FT @1,99 (B, EV +7,1%)
- **21:30** • ★ TOP 1 VfB Stuttgart – Union Berlin • Xỉu 3,5 bàn FT @1,917 (B, EV +6,8%)
- **22:00** • ★ TOP 1 Ipswich Town – Newcastle United • Newcastle United -0,5 góc FT @1,82 (B, EV +8,8%) • ★ TOP 2 Liverpool – Leeds United • Leeds United +0,5 FT @2,03 (B, EV +5,3%)
- **22:15** • ★ TOP 1 Villarreal – Rayo Vallecano • Rayo Vallecano +0,75 FT @2,1 (B, EV +13,0%) • ★ TOP 2 Villarreal – Rayo Vallecano • Rayo Vallecano +2 góc FT @1,909 (B, EV +8,4%)

### Kèo chờ giá

- LL 20:00 Levante – Deportivo Alavés và LL 22:15 Villarreal – Rayo Vallecano cùng chờ giá Tài/Xỉu thẻ FT. Pinnacle chưa mở hai kèo tại thời điểm gói, Anti chưa tìm được giá hai cửa cùng nhà cái khác.
- J1 chờ xử lý lỗi cổng. Các khung 12:00 và 14:00 chưa có kế hoạch qua kiểm.

### Chi tiết từng trận

Giá ghi theo cửa bộ máy chọn, thời điểm chụp theo giờ VN ngày 11/12. XM là xác suất mô hình. Mốc trong cột cửa/mốc theo chính cửa chọn. Ở cột đối chiếu, các số lần lượt là Anti/máy và dấu → chỉ giá trị hai phía. So phong độ theo ID trên mẫu chính, góc H1 so tổng từng trận. H2H so các trận chính thức trong 5 năm, tối đa 10, theo phạm vi mục 31. Thẻ quy đổi và những trường thiếu được giữ theo số máy.

#### 02:30 • BL • Hamburger SV – Schalke 04

**Ưu tiên 1 Hamburger SV -0,25 FT @1,98 (B, EV +5,2%).**

| Thị trường | Cửa và mốc | Giá | Nguồn và giờ giá | XM | EV | Tier | Lý do và H2H |
|---|---|---:|---|---:|---:|:---:|---|
| Chấp bàn FT | Hamburger SV -0,25 FT | 1,98 | Pinnacle (gói Anti truoc) 13:51:28 11/12 | 56,7% | +5,2% | B | mẫu 55,0% / EV mô hình +12,4% • H2H 2/5 (40%) • cùng sân 1/3 (33%) • Cờ: KHẮC TINH, DỚP SÂN NHÀ |
| Tài/Xỉu bàn FT | Tài 2,75 bàn FT | 2,01 | Pinnacle (gói Anti truoc) 13:51:28 11/12 | 54,4% | +1,0% | C | mẫu co 46,7% / hòa vốn 49,8% • chưa đạt mục 8 • H2H 3/5 (60%) • cùng sân 2/3 (67%) • Cờ: KHẮC TINH, DỚP SÂN NHÀ |
| Góc FT | Xỉu 9,5 góc FT | 1,893 | Anti Pinnacle 13:51:28 11/12 | 57,3% | +4,8% | C+ | mẫu co 57,7% • mức C+ theo mục 8 • H2H 2/5 (40%) • cùng sân 1/3 (33%) • Cờ: KHẮC TINH, DỚP SÂN NHÀ |
| Góc H1 | Tài 4,5 góc H1 | 1,971 | Anti Pinnacle 13:51:28 11/12 | 52,4% | -1,6% | C | mẫu co 48,8% / hòa vốn 50,7% • chưa đạt mục 8 • H2H 2/4 (50%) • cùng sân 1/2 (50%) • Cờ: KHẮC TINH, DỚP SÂN NHÀ |
| Thẻ FT | Xỉu 4 thẻ FT | 1,855 | Anti Pinnacle 13:51:28 11/12 | 48,0% | -2,5% | C | 5 trọng tài lệch -0.91 theo cửa chọn • mẫu 66,7% • kỳ vọng 4.49 thẻ • H2H 0/4 (0%) • cùng sân 0/2 (0%) • Cờ: KHẮC TINH, DỚP SÂN NHÀ |
| Chấp góc FT | Schalke 04 +0,5 góc FT | 1,909 | Anti Pinnacle 13:51:28 11/12 | 53,2% | -1,0% | C | mẫu co 52,3% / hòa vốn 52,4% • chưa đạt mục 8 • H2H 4/5 (80%) • cùng sân 2/3 (67%) • Cờ: KHẮC TINH, DỚP SÂN NHÀ |

- **Trọng tài** • Richard Hempel • 12 tháng, 22 trận • 5,45 vàng/trận (giải 4,54), 3 đỏ trong mẫu, 27,18 lỗi/trận • chặt tay.
- **H2H** • H2H 5 năm: 5 trận • Hamburger SV 2T-3H-0B • TB 4,0 bàn • 11,8 góc • 6,0 thẻ • Cờ: KHẮC TINH, DỚP SÂN NHÀ.
- **Lịch và BXH** • Hamburger SV nghỉ 6.2 ngày, #11 (16 điểm) (Bundesliga), kế Bundesliga gặp Elversberg ngày 19/12 (sau 7 ngày) • Schalke 04 nghỉ 5.2 ngày, #16 (7 điểm) (Bundesliga), kế Bundesliga gặp M'gladbach ngày 21/12 (sau 9 ngày).
- **Hamburger SV** • chấn thương/vắng Warmed Omari, Bilal Nadir, Miro Muheim, Nicolai Remberg, Yussuf Poulsen · nghi ngờ Albert Sambi Lokonga, Fábio Vieira. XI 3-4-2-1 • Daniel Heuer Fernandes, Nicolás Capaldo, Mario Vušković, Sebastiaan Bornauw, Zakaria El Ouahdi, Albert Grønbæk, Martin Adeline, David Møller Wolfe, Alexander Røssing, Fábio Vieira, Patson Daka.
- **Schalke 04** • chấn thương/vắng Ayman Gülasi, Maximilian Wöber, Ron Schallenberg, Bryan Lasme, Junior Dina Ebimbe. XI 3-4-2-1 • Loris Karius, Mertcan Ayhan, Nikola Katić, Hasan Kuruçay, Vitalie Becker, Soufian El-Faouzi, Dejan Ljubičić, Robin Gosens, Kenan Karaman, Adil Aouchiche, Moussa Sylla.
- **Đối chiếu BL_truoc_1351.json** • nhà 10/10 • vàng 4 (FM 5881183, [0, 1] → [0, 3]); đỏ 2 (FM 5881183, [0, 1] → [0, 0]) | khách 10/10 • vàng 1 (FM 5881182, [1, 1] → [1, 3]); đỏ 1 (FM 5881182, [0, 1] → [0, 0]). Trọng tài khớp. H2H 5 năm 5/5 khớp • gói lưu 22 trận toàn bộ.

#### 03:00 • LL • Elche – Sevilla

**KHÔNG VÀO theo Ưu tiên.**

| Thị trường | Cửa và mốc | Giá | Nguồn và giờ giá | XM | EV | Tier | Lý do và H2H |
|---|---|---:|---|---:|---:|:---:|---|
| Chấp bàn FT | Elche +0,5 FT | 1,943 | Pinnacle (gói Anti truoc) 13:51:30 11/12 | 57,5% | +4,6% | C | mẫu co 52,6% / hòa vốn 51,5% • chưa đạt mục 8 • H2H 3/5 (60%) • cùng sân 2/2 (100%) • Cờ: KHẮC TINH |
| Tài/Xỉu bàn FT | Tài 2,5 bàn FT | 1,962 | Pinnacle (gói Anti truoc) 13:51:30 11/12 | 57,4% | +3,5% | C | mẫu co 49,8% / hòa vốn 51,0% • chưa đạt mục 8 • H2H 3/5 (60%) • cùng sân 1/2 (50%) • Cờ: KHẮC TINH |
| Góc FT | Xỉu 9 góc FT | 1,833 | Anti Pinnacle 13:51:30 11/12 | 70,3% | +16,0% | C+ | 8 lệch thị trường 11.1 điểm > 8 → tối đa C+ • H2H 2/4 (50%) • cùng sân 0/2 (0%) • Cờ: KHẮC TINH |
| Góc H1 | Xỉu 4 góc H1 | 1,935 | Anti Pinnacle 13:51:30 11/12 | 64,7% | +12,5% | C+ | 8 lệch thị trường 9.6 điểm > 8 → tối đa C+ • H2H 2/4 (50%) • cùng sân 0/2 (0%) • Cờ: KHẮC TINH |
| Thẻ FT | Tài 5 thẻ FT | 1,813 | Anti Pinnacle 13:51:30 11/12 | 54,1% | -0,3% | C | 5 trọng tài thiếu mẫu (< 10 trận) → không lên C+/B • Mục 0(l) • 4 hồ sơ thẻ trọng tài Thiếu nguồn • mẫu 62,5% • kỳ vọng 5.66 thẻ • H2H 4/5 (80%) • cùng sân 1/2 (50%) • Cờ: KHẮC TINH |
| Chấp góc FT | Sevilla +0,5 góc FT | 1,84 | Anti Pinnacle 13:51:30 11/12 | 48,2% | -4,0% | C | mẫu co 58,2% / hòa vốn 54,3% • chưa đạt mục 8 • H2H 3/5 (60%) • cùng sân 0/2 (0%) • Cờ: KHẮC TINH |

- **Trọng tài** • Jon Ander González Esteban • 12 tháng, 7 trận • 5,43 vàng/trận (giải 4,43), 2 đỏ trong mẫu, 23,57 lỗi/trận • mẫu mỏng.
- **H2H** • H2H 5 năm: 5 trận • Elche 0T-3H-2B • TB 3,0 bàn • 10,0 góc • 6,2 thẻ • Cờ: KHẮC TINH.
- **Lịch và BXH** • Elche nghỉ 5.3 ngày, #19 (11 điểm) (LaLiga), kế LaLiga gặp Deportivo Alavés ngày 21/12 (sau 9 ngày) • Sevilla nghỉ 4.0 ngày, #5 (25 điểm) (LaLiga), kế LaLiga gặp Racing Santander ngày 19/12 (sau 7 ngày).
- **Elche** • treo giò Facundo Buonanotte · chấn thương/vắng Rubén Sánchez · nghi ngờ Yago Santiago, Adam Boayar. XI 4-3-3 • Matías Dituro, Buba Sangaré, Federico Redondo, Víctor Chust, Roy Revivo, Gonzalo Villar, Javi Morcillo, Martim Neto, Lucas Cepeda, Fer Niño, Germán Valera.
- **Sevilla** • chấn thương/vắng José Ángel Carmona, Alfon González, Nico Guillén · nghi ngờ Marcão, Miguel Sierra. XI 4-2-3-1 • Odysseas Vlachodimos, Juan Iglesias, Andrés López, Kike Salas, Gabriel Suazo, Giorgi Kochorashvili, Lucien Agoumé, Rubén Vargas, Youssouf Fofana, Félix Correia, Lucas Stassin.
- **Đối chiếu LL_truoc_1351.json** • nhà 10/10 • vàng 2 (FM 5868123, [4, 0] → [5, 0]) | khách 10/10 • vàng 3 (FM 5868085, [4, 2] → [7, 2]); đỏ 1 (FM 5868085, [1, 0] → [0, 0]). Trọng tài khớp. H2H 5 năm 5/5 • tổng góc H1 2 (FM 3629331, thiếu → 3); thẻ quy đổi 1 (FM 4837147, 7 → 8) • gói lưu 12 trận toàn bộ.

#### 12:00 • J1 • Cerezo Osaka – Machida Zelvia

**Bị chặn C32.2.** Chưa công bố hướng cược, tier hay Ưu tiên.

- **Trọng tài** • Chưa công bố trong cả hai nguồn.
- **H2H** • 6 trận trong gói • đội nhà 0-2-4 T-H-B • 3 cùng sân.
- **Cerezo Osaka** • treo giò Ayumu Ohata · chấn thương/vắng Masaya Shibayama · nghi ngờ Solomon Sakuragawa, Thiago Andrade, Shinji Kagawa, Shunta Tanaka. XI 4-4-2 • thiếu XI dự kiến đã xác minh.
- **Machida Zelvia** • nghi ngờ Koki Ogawa, Takahiro Akimoto, Hotaka Nakamura. XI 3-4-2-1 • Kosei Tani, Daihachi Okamura, Kim Min-Tae, Gen Shōji, Henry Mochizuki, Hiroyuki Mae, Neta Lavi, Yuki Soma, Tete Yengi, Takuma Nishimura, Mitchell Duke.
- **Đối chiếu J1_truoc_1407.json** • nhà 10/10 • vàng 1 (FM 5803628, [3, 2] → [3, 3]) | khách 10/10 • vàng 1 (FM 5803653, [1, 1] → [1, 2]). Trọng tài khớp. H2H 5 năm 6/6 khớp • gói lưu 8 trận toàn bộ.

#### 12:00 • J1 • Shimizu S-Pulse – Vissel Kobe

**Bị chặn C32.2.** Chưa công bố hướng cược, tier hay Ưu tiên.

- **Trọng tài** • Chưa công bố trong cả hai nguồn.
- **H2H** • 7 trận trong gói • đội nhà 2-2-3 T-H-B • 3 cùng sân.
- **Shimizu S-Pulse** • chấn thương/vắng Sodai Hasukawa, Kei Ishikawa. XI 3-4-2-1 • thiếu XI dự kiến đã xác minh.
- **Vissel Kobe** • chấn thương/vắng Niina Tominaga, Takahiro Ogihara · nghi ngờ Daiju Sasaki. XI 4-3-3 • thiếu XI dự kiến đã xác minh.
- **Đối chiếu J1_truoc_1407.json** • nhà 10/10 • vàng 2 (FM 5803616, [1, 2] → [2, 2]); đỏ 1 (FM 5803624, [1, 0] → [0, 0]) | khách 10/10 • vàng 1 (FM 5803691, [2, 2] → [2, 3]). Trọng tài khớp. H2H 5 năm 7/7 khớp • gói lưu 27 trận toàn bộ.

#### 14:00 • J1 • Gamba Osaka – Tokyo Verdy

**Bị chặn C32.2.** Chưa công bố hướng cược, tier hay Ưu tiên.

- **Trọng tài** • Chưa công bố trong cả hai nguồn.
- **H2H** • 6 trận trong gói • đội nhà 3-3-0 T-H-B • 3 cùng sân.
- **Gamba Osaka** • chấn thương/vắng Daichi Hayashi, Genta Miura, Eli Adams. XI 4-1-4-1 • Jun Ichimori, Soya Fujiwara, Shinnosuke Nakatani, Shogo Sasaki, Shinya Nakano, Juanpe, Ryoya Yamashita, Shuto Abe, Rin Mito, Ryotaro Meshino, Deniz Hümmet.
- **Tokyo Verdy** • chấn thương/vắng Kazuya Miyahara. XI 4-4-2 • Matheus Vidotto, Yosuke Uchida, Naoki Hayashi, Maaya Sako, Shuhei Mizoguchi, Yuya Fukuda, Koki Morita, Rei Hirakawa, Issei Kumatoriya, Ryosuke Shirai, Kazunari Ichimi.
- **Đối chiếu J1_truoc_1407.json** • nhà 10/10 khớp | khách 10/10 • vàng 1 (FM 5803636, [0, 3] → [1, 3]). Trọng tài khớp. H2H 5 năm 6/6 khớp • gói lưu 8 trận toàn bộ.

#### 20:00 • LL • Levante – Deportivo Alavés

**Ưu tiên 1 Xỉu 9,5 góc FT @1,917 (B, EV +8,6%) • Ưu tiên 2 Tài 2,5 bàn FT @1,99 (B, EV +7,1%).**

| Thị trường | Cửa và mốc | Giá | Nguồn và giờ giá | XM | EV | Tier | Lý do và H2H |
|---|---|---:|---|---:|---:|:---:|---|
| Chấp bàn FT | Deportivo Alavés 0 FT | 1,935 | Pinnacle (gói Anti truoc) 13:51:30 11/12 | 52,1% | +1,5% | C | mẫu co 54,4% / hòa vốn 51,7% • chưa đạt mục 8 • H2H 1/5 (20%) • cùng sân 0/3 (0%) • Cờ: DỚP SÂN NHÀ |
| Tài/Xỉu bàn FT | Tài 2,5 bàn FT | 1,99 | Pinnacle (gói Anti truoc) 13:51:30 11/12 | 57,2% | +7,1% | B | mẫu 60,0% / EV mô hình +13,9% • H2H 2/7 (29%) • cùng sân 1/4 (25%) • Cờ: DỚP SÂN NHÀ, CẦU XỈU |
| Góc FT | Xỉu 9,5 góc FT | 1,917 | Anti Pinnacle 13:51:30 11/12 | 61,1% | +8,6% | B | mẫu 65,0% / EV mô hình +17,1% • Mục 28: lối đá ủng hộ (điểm cộng, không nâng) • H2H 4/7 (57%) • cùng sân 2/4 (50%) • Cờ: DỚP SÂN NHÀ |
| Góc H1 | Xỉu 4,5 góc H1 | 1,806 | Anti Pinnacle 13:51:30 11/12 | 61,6% | +1,6% | C | mẫu co 53,5% / hòa vốn 55,4% • chưa đạt mục 8 • H2H 3/6 (50%) • cùng sân 2/4 (50%) • Cờ: DỚP SÂN NHÀ |
| Thẻ FT | Xỉu 4,5 (tham chiếu) | — | — | 53,7% | — | C | Thiếu giá hai cửa và trọng tài chưa công bố • H2H 3/7 (43%) • cùng sân 1/4 (25%) (theo mốc tham chiếu Xỉu 4,5) • Cờ: DỚP SÂN NHÀ |
| Chấp góc FT | Levante -0,5 góc FT | 1,909 | Anti Pinnacle 13:51:30 11/12 | 60,0% | +4,3% | C | mẫu co 52,4% / hòa vốn 52,4% • chưa đạt mục 8 • H2H 2/7 (29%) • cùng sân 2/4 (50%) • Cờ: DỚP SÂN NHÀ |

- **Trọng tài** • Chưa công bố.
- **H2H** • H2H 5 năm: 7 trận • Levante 4T-2H-1B • TB 1,9 bàn • 11,0 góc • 6,4 thẻ • Cờ: DỚP SÂN NHÀ, CẦU XỈU.
- **Lịch và BXH** • Levante nghỉ 6.9 ngày, #18 (12 điểm) (LaLiga), kế LaLiga gặp Getafe ngày 21/12 (sau 9 ngày) • Deportivo Alavés nghỉ 7.7 ngày, #9 (20 điểm) (LaLiga), kế LaLiga gặp Elche ngày 21/12 (sau 9 ngày).
- **Levante** • chấn thương/vắng Oriol Rey, Jeremy Toljan, Manuel Sánchez. XI 4-4-2 • Mathew Ryan, Nacho Pérez, Aïssa Mandi, Adrián De La Fuente, Marc Santos, Víctor García, Dani Requena, Jon Olasagasti, Thiago Fernández, Roger Brugué, Iván Romero.
- **Deportivo Alavés** • chấn thương/vắng Lander Pinillos, Facundo Garcés, Hugo Novoa, Mikel Rodríguez, Lucas Boyé. XI 4-4-2 • Antonio Sivera, Nahuel Tenaglia, Ville Koski, Jonny Otto, Abderrahman Rebbach, Ángel Pérez, Antonio Blanco, Pablo Ibáñez, Denis Suárez, Toni Martínez, Aitor Mañas.
- **Đối chiếu LL_truoc_1351.json** • nhà 10/10 • vàng 5 (FM 5868067, [3, 2] → [2, 1]); đỏ 1 (FM 5868085, [0, 1] → [0, 0]) | khách 10/10 • vàng 3 (FM 5868101, [2, 1] → [2, 2]); đỏ 1 (FM 5868148, [0, 1] → [0, 0]). Trọng tài khớp. H2H 5 năm 7/7 • góc FT 1 (FM 4187704, (5, 6) → (4.0, 5.0)); tổng góc H1 1 (FM 3629462, thiếu → 3); thẻ quy đổi 1 (FM 4187704, 10 → 2.0) • gói lưu 16 trận toàn bộ.

#### 21:30 • BL • Borussia Dortmund – Augsburg

**KHÔNG VÀO theo Ưu tiên.**

| Thị trường | Cửa và mốc | Giá | Nguồn và giờ giá | XM | EV | Tier | Lý do và H2H |
|---|---|---:|---|---:|---:|:---:|---|
| Chấp bàn FT | Augsburg +1 FT | 2,04 | Pinnacle (gói Anti truoc) 13:51:28 11/12 | 62,4% | +22,2% | C+ | 8 lệch thị trường 12.1 điểm > 8 → tối đa C+ • H2H 4/7 (57%) • cùng sân 1/3 (33%) |
| Tài/Xỉu bàn FT | Tài 3,5 bàn FT | 2,03 | Pinnacle (gói Anti truoc) 13:51:28 11/12 | 53,6% | -0,5% | C | mẫu co 44,0% / hòa vốn 49,3% • chưa đạt mục 8 • H2H 2/9 (22%) • cùng sân 2/4 (50%) |
| Góc FT | Xỉu 10 góc FT | 1,99 | Anti Pinnacle 13:51:28 11/12 | 55,0% | +2,3% | C | mẫu co 50,2% / hòa vốn 50,3% • chưa đạt mục 8 • H2H 2/7 (29%) • cùng sân 0/3 (0%) |
| Góc H1 | Xỉu 4,5 góc H1 | 1,99 | Anti Pinnacle 13:51:28 11/12 | 48,8% | -2,5% | C | mẫu co 51,1% / hòa vốn 50,3% • chưa đạt mục 8 • H2H 2/9 (22%) • cùng sân 0/4 (0%) |
| Thẻ FT | Tài 3,5 thẻ FT | 2,11 | Anti Pinnacle 13:51:28 11/12 | 48,1% | +2,4% | C | 5 trọng tài lệch -0.55 theo cửa chọn • mẫu 60,0% • kỳ vọng 3.76 thẻ • mục 29 QUÁ LỆCH (chênh 237) → tối đa C; không ưu tiên • H2H 5/9 (56%) • cùng sân 2/4 (50%) |
| Chấp góc FT | Augsburg +2,5 góc FT | 1,962 | Anti Pinnacle 13:51:28 11/12 | 78,3% | +27,4% | C+ | 8 lệch thị trường 16.9 điểm > 8 → tối đa C+ • H2H 4/9 (44%) • cùng sân 1/4 (25%) |

- **Trọng tài** • Bastian Dankert • 12 tháng, 28 trận • 3,21 vàng/trận (giải 3,76), 2 đỏ trong mẫu, 20,54 lỗi/trận • nhẹ tay.
- **H2H** • H2H 5 năm: 9 trận • Borussia Dortmund 5T-2H-2B • TB 3,0 bàn • 11,2 góc • 4,0 thẻ.
- **Lịch và BXH** • Borussia Dortmund nghỉ 2.8 ngày, #1 (27 điểm) (Bundesliga), kế Bundesliga gặp RB Leipzig ngày 20/12 (sau 8 ngày) • Augsburg nghỉ 7.0 ngày, #8 (18 điểm) (Bundesliga), kế Bundesliga gặp Paderborn ngày 19/12 (sau 7 ngày).
- **Borussia Dortmund** • chấn thương/vắng Emre Can, Luca Reggiani, Giannis Konstantelias, Justin Lerma, Samuele Inácio, Konstantinos Karetsas, Gregor Kobel, Marcel Sabitzer · nghi ngờ Waldemar Anton, Daniel Svensson, Maximilian Beier. XI 3-5-2 • Gregor Kobel, Joane Gadou, Filippo Mane, Nico Schlotterbeck, Maximilian Beier, Jobe Bellingham, Joey Veerman, Felix Nmecha, Ramy Bensebaini, Fábio Silva, Serhou Guirassy.
- **Augsburg** • chấn thương/vắng Faik Sakar, Steve Mounié, Chrislain Matsima · nghi ngờ Jeffrey Gouweleeuw, Noahkai Banks. XI 3-4-2-1 • Finn Dahmen, Juma Bah, Yannik Keitel, Calvin Brackelmann, Marius Wolf, Robin Fellhauer, Fabian Rieder, Hennes Behrens, Anton Kade, Alexis Claude-Maurice, Rodrigo Ribeiro.
- **Đối chiếu BL_truoc_1351.json** • nhà 10/10 • vàng 1 (FM 5881215, [3, 1] → [3, 2]) | khách 10/10 • vàng 3 (FM 5881161, [1, 1] → [2, 2]); đỏ 1 (FM 5881224, [0, 0] → [1, 0]). Trọng tài khớp. H2H 5 năm 9/9 • tổng góc H1 2 (FM 3624581, thiếu → 6) • gói lưu 31 trận toàn bộ.

#### 21:30 • BL • 1. FC Köln – RB Leipzig

**KHÔNG VÀO theo Ưu tiên.**

| Thị trường | Cửa và mốc | Giá | Nguồn và giờ giá | XM | EV | Tier | Lý do và H2H |
|---|---|---:|---|---:|---:|:---:|---|
| Chấp bàn FT | 1. FC Köln +0,5 FT | 1,943 | Pinnacle (gói Anti truoc) 13:51:28 11/12 | 56,4% | +3,8% | C | mẫu co 52,6% / hòa vốn 51,5% • chưa đạt mục 8 • H2H 2/7 (29%) • cùng sân 1/3 (33%) • Cờ: KHẮC TINH |
| Tài/Xỉu bàn FT | Xỉu 3,5 bàn FT | 1,877 | Pinnacle (gói Anti truoc) 13:51:28 11/12 | 57,1% | +2,1% | C | mẫu co 53,4% / hòa vốn 53,3% • chưa đạt mục 8 • H2H 2/7 (29%) • cùng sân 2/3 (67%) • Cờ: KHẮC TINH |
| Góc FT | Xỉu 10 góc FT | 2 | Anti Pinnacle 13:51:28 11/12 | 52,2% | +2,2% | C+ | mẫu co 53,2% • mức C+ theo mục 8 • H2H 4/7 (57%) • cùng sân 3/3 (100%) • Cờ: KHẮC TINH |
| Góc H1 | Xỉu 4,5 góc H1 | 1,971 | Anti Pinnacle 13:51:28 11/12 | 49,2% | -2,7% | C | mẫu co 51,3% / hòa vốn 50,7% • chưa đạt mục 8 • H2H 4/7 (57%) • cùng sân 3/3 (100%) • Cờ: KHẮC TINH |
| Thẻ FT | Xỉu 3,5 thẻ FT | 2,02 | Anti Pinnacle 13:51:28 11/12 | 49,9% | -3,2% | C | 5 trọng tài lệch +0.24 theo cửa chọn • mẫu 45,0% • kỳ vọng 3.88 thẻ • H2H 2/7 (29%) • cùng sân 0/3 (0%) • Cờ: KHẮC TINH |
| Chấp góc FT | RB Leipzig -1 góc FT | 1,901 | Anti Pinnacle 13:51:28 11/12 | 50,6% | -4,5% | C | mẫu co 49,9% / hòa vốn 52,6% • chưa đạt mục 8 • H2H 3/7 (43%) • cùng sân 1/3 (33%) • Cờ: KHẮC TINH |

- **Trọng tài** • Robert Hartmann • 12 tháng, 25 trận • 3,52 vàng/trận (giải 3,76), 2 đỏ trong mẫu, 23,20 lỗi/trận • trung bình.
- **H2H** • H2H 5 năm: 7 trận • 1. FC Köln 0T-2H-5B • TB 3,9 bàn • 9,7 góc • 5,3 thẻ • Cờ: KHẮC TINH.
- **Lịch và BXH** • 1. FC Köln nghỉ 7.0 ngày, #13 (13 điểm) (Bundesliga), kế Bundesliga gặp Mainz ngày 19/12 (sau 7 ngày) • RB Leipzig nghỉ 3.8 ngày, #5 (22 điểm) (Bundesliga), kế Bundesliga gặp Dortmund ngày 20/12 (sau 8 ngày).
- **1. FC Köln** • chấn thương/vắng Ellyes Skhiri, Alessio Castro-Montes, Joël Schmied, Timo Hübers, Thijs Dallinga · nghi ngờ Rav van den Berg, Imad Rondić. XI 4-4-2 • Marvin Schwäbe, Sebastian Sebulonsen, Jahmai Simpson-Pusey, Luka Lochoshvili, Borna Sosa, Jan Thielmann, Ísak Jóhannesson, Paul Okon-Engstler, Mikey Moore, Marius Bülter, Saïd El Mala.
- **RB Leipzig** • chấn thương/vắng Maxime Estève, Assan Ouédraogo, Nicolas Seiwald, Marc Guiu. XI 4-2-3-1 • Ørjan Håskjold Nyland, Benjamin Henrichs, Willi Orbán, Castello Lukeba, Max Finkgräfe, Rocco Reitz, Neil El Aynaoui, Andrija Maksimović, Christopher Nkunku, Tidiam Gomis, Rômulo.
- **Đối chiếu BL_truoc_1351.json** • nhà 10/10 • vàng 1 (FM 5881242, [2, 2] → [3, 2]) | khách 10/10 khớp. Trọng tài khớp. H2H 5 năm 7/7 • tổng góc H1 3 (FM 3624559, thiếu → 5); thẻ quy đổi 2 (FM 4221797, 6 → 8) • gói lưu 16 trận toàn bộ.

#### 21:30 • BL • Paderborn – Elversberg

**KHÔNG VÀO theo Ưu tiên.**

| Thị trường | Cửa và mốc | Giá | Nguồn và giờ giá | XM | EV | Tier | Lý do và H2H |
|---|---|---:|---|---:|---:|:---:|---|
| Chấp bàn FT | Paderborn -0,25 FT | 2,08 | Pinnacle (gói Anti truoc) 13:51:28 11/12 | 56,0% | +4,4% | C | mẫu co 46,0% / hòa vốn 48,1% • chưa đạt mục 8 • H2H 2/6 (33%) • cùng sân 1/3 (33%) |
| Tài/Xỉu bàn FT | Tài 3 bàn FT | 1,813 | Pinnacle (gói Anti truoc) 13:51:28 11/12 | 58,5% | +3,0% | C | mẫu co 56,2% / hòa vốn 55,2% • chưa đạt mục 8 • H2H 4/5 (80%) • cùng sân 1/2 (50%) |
| Góc FT | Tài 10 góc FT | 1,806 | Anti Pinnacle 13:51:28 11/12 | 50,4% | -2,8% | C | mẫu co 58,7% / hòa vốn 55,4% • chưa đạt mục 8 • H2H 1/6 (17%) • cùng sân 1/3 (33%) |
| Góc H1 | Xỉu 4,5 góc H1 | 1,99 | Anti Pinnacle 13:51:28 11/12 | 50,2% | -2,9% | C | mẫu co 48,6% / hòa vốn 50,3% • chưa đạt mục 8 • H2H 3/6 (50%) • cùng sân 1/3 (33%) |
| Thẻ FT | Xỉu 3,5 thẻ FT | 1,909 | Anti Pinnacle 13:51:28 11/12 | 84,1% | +25,6% | C+ | 5 trọng tài lệch +1.37 theo cửa chọn • mẫu 65,0% • kỳ vọng 1.88 thẻ • H2H 1/6 (17%) • cùng sân 1/3 (33%) |
| Chấp góc FT | Elversberg +0,5 góc FT | 1,885 | Anti Pinnacle 13:51:28 11/12 | 55,6% | +0,1% | C | mẫu co 52,6% / hòa vốn 53,1% • chưa đạt mục 8 • H2H 3/6 (50%) • cùng sân 2/3 (67%) |

- **Trọng tài** • Florian Badstübner • 12 tháng, 28 trận • 2,39 vàng/trận (giải 3,76), 3 đỏ trong mẫu, 20,93 lỗi/trận • nhẹ tay.
- **H2H** • H2H 5 năm: 6 trận • Paderborn 2T-1H-3B • TB 4,0 bàn • 8,2 góc • 5,3 thẻ.
- **Lịch và BXH** • Paderborn nghỉ 7.8 ngày, #14 (13 điểm) (Bundesliga), kế Bundesliga gặp Augsburg ngày 19/12 (sau 7 ngày) • Elversberg nghỉ 5.9 ngày, #10 (16 điểm) (Bundesliga), kế Bundesliga gặp Hamburger SV ngày 19/12 (sau 7 ngày).
- **Paderborn** • chấn thương/vắng Laurin Curda, Timur Gayret, Gabriel Vidović · nghi ngờ Sebastian Klaas, Nyamekye Awortwie-Grant. XI 3-4-2-1 • thiếu XI dự kiến đã xác minh.
- **Elversberg** • chấn thương/vắng Luis Seifert, Nicholas Mickelson · nghi ngờ Cole Campbell. XI 4-2-3-1 • Nicolas Kristof, Luca Sirch, Lukas Pinckert, Maximilian Rohr, Lasse Günther, Felix Keidel, Łukasz Poręba, Lukas Petkov, Francis Onyeka, Tom Zimmerschied, Noel Futkeu.
- **Đối chiếu BL_truoc_1351.json** • nhà 10/10 • vàng 2 (FM 5881203, [1, 2] → [1, 3]); đỏ 1 (FM 5881221, [0, 1] → [0, 0]) | khách 10/10 • vàng 2 (FM 5881211, [0, 3] → [0, 5]); đỏ 1 (FM 5881211, [0, 1] → [0, 0]). Trọng tài khớp. H2H 5 năm 6/6 khớp.

#### 21:30 • BL • VfB Stuttgart – Union Berlin

**Ưu tiên 1 Xỉu 3,5 bàn FT @1,917 (B, EV +6,8%).**

| Thị trường | Cửa và mốc | Giá | Nguồn và giờ giá | XM | EV | Tier | Lý do và H2H |
|---|---|---:|---|---:|---:|:---:|---|
| Chấp bàn FT | Union Berlin +1,5 FT | 1,84 | Pinnacle (gói Anti truoc) 13:51:28 11/12 | 66,5% | +13,6% | C+ | 8 lệch thị trường 8.7 điểm > 8 → tối đa C+ • H2H 8/10 (80%) • cùng sân 4/5 (80%) • Cờ: DỚP SÂN NHÀ |
| Tài/Xỉu bàn FT | Xỉu 3,5 bàn FT | 1,917 | Pinnacle (gói Anti truoc) 13:51:28 11/12 | 57,9% | +6,8% | B | mẫu 65,0% / EV mô hình +10,9% • H2H 8/10 (80%) • cùng sân 4/5 (80%) • Cờ: DỚP SÂN NHÀ, CẦU XỈU |
| Góc FT | Xỉu 10,5 góc FT | 1,87 | Anti Pinnacle 13:51:28 11/12 | 56,1% | +0,3% | C | mẫu co 53,0% / hòa vốn 53,5% • chưa đạt mục 8 • H2H 8/10 (80%) • cùng sân 4/5 (80%) • Cờ: DỚP SÂN NHÀ |
| Góc H1 | Xỉu 5 góc H1 | 1,813 | Anti Pinnacle 13:51:28 11/12 | 59,9% | +2,3% | C | mẫu co 55,3% / hòa vốn 55,2% • chưa đạt mục 8 • H2H 7/9 (78%) • cùng sân 3/4 (75%) • Cờ: DỚP SÂN NHÀ |
| Thẻ FT | Tài 4 thẻ FT | 2,04 | Anti Pinnacle 13:51:28 11/12 | 60,7% | +10,6% | C | 5 trọng tài lệch +0.40 theo cửa chọn • mẫu 60,0% • kỳ vọng 5.10 thẻ • mục 29 QUÁ LỆCH (chênh 209) → tối đa C; không ưu tiên • H2H 6/10 (60%) • cùng sân 4/5 (80%) • Cờ: DỚP SÂN NHÀ |
| Chấp góc FT | Union Berlin +3 góc FT | 1,99 | Anti Pinnacle 13:51:28 11/12 | 60,2% | +9,7% | C+ | 30(c) cờ phản bác: VfB Stuttgart tạt 24/trận gặp đối thủ cho tạt 24/trận, dự kiến 6.3 góc → NHIỀU GÓC CHO VfB Stuttgart (bất lợi Xỉu góc) • H2H 9/10 (90%) • cùng sân 5/5 (100%) • Cờ: DỚP SÂN NHÀ |

- **Trọng tài** • Dr. Matthias Jöllenbeck • 12 tháng, 25 trận • 4,16 vàng/trận (giải 3,76), 4 đỏ trong mẫu, 20,48 lỗi/trận • chặt tay.
- **H2H** • H2H 5 năm: 10 trận • VfB Stuttgart 4T-3H-3B • TB 3,0 bàn • 8,5 góc • 4,7 thẻ • Cờ: DỚP SÂN NHÀ, CẦU XỈU.
- **Lịch và BXH** • VfB Stuttgart nghỉ 2.8 ngày, #12 (14 điểm) (Bundesliga), kế Bundesliga gặp Freiburg ngày 20/12 (sau 8 ngày) • Union Berlin nghỉ 7.0 ngày, #17 (7 điểm) (Bundesliga), kế Bundesliga gặp Hoffenheim ngày 20/12 (sau 8 ngày).
- **VfB Stuttgart** • chấn thương/vắng Jeff Chabot, Yanik Spalt · nghi ngờ Justin Diehl, Maximilian Mittelstädt. XI 3-5-2 • Dennis Seimen, Luca Jaquez, Ameen Al Dakhil, Ramon Hendriks, Jamie Leweling, Grischa Prömel, Atakan Karazor, Angelo Stiller, Chris Führich, Ermedin Demirović, Bilal El Khannouss.
- **Union Berlin** • chấn thương/vắng Josip Juranović, Andrik Markgraf, Felix Uduokhai, Stanley N'Soki · nghi ngờ Robert Skov, Rani Khedira. XI 3-4-3 • Frederik Rønnow, Zeno Van Den Bosch, Leopold Querfeld, Tom Rothe, Janik Haberer, Michel Aebischer, András Schäfer, Derrick Köhn, Jeong Woo-Yeong, Emmanuel Latte Lath, Andrej Ilić.
- **Đối chiếu BL_truoc_1351.json** • nhà 10/10 • vàng 2 (FM 5881207, [4, 4] → [4, 5]) | khách 10/10 khớp. Trọng tài khớp. H2H 5 năm 10/10 • tổng góc H1 2 (FM 3624619, thiếu → 2); thẻ quy đổi 2 (FM 4340453, 4 → 6) • gói lưu 17 trận toàn bộ.

#### 22:00 • PL • Fulham – Brentford

**KHÔNG VÀO theo Ưu tiên.**

| Thị trường | Cửa và mốc | Giá | Nguồn và giờ giá | XM | EV | Tier | Lý do và H2H |
|---|---|---:|---|---:|---:|:---:|---|
| Chấp bàn FT | Fulham +0,25 FT | 1,909 | Pinnacle (gói Anti truoc) 14:07:10 11/12 | 53,5% | -2,1% | C | mẫu co 48,1% / hòa vốn 52,4% • chưa đạt mục 8 • H2H 5/8 (62%) • cùng sân 3/4 (75%) • Cờ: KHẮC TINH |
| Tài/Xỉu bàn FT | Xỉu 2,75 bàn FT | 1,901 | Pinnacle (gói Anti truoc) 14:07:10 11/12 | 54,0% | +2,0% | C | mẫu co 55,5% / hòa vốn 52,6% • chưa đạt mục 8 • H2H 2/8 (25%) • cùng sân 0/4 (0%) • Cờ: KHẮC TINH, CẦU TÀI |
| Góc FT | Xỉu 10 góc FT | 1,971 | Anti Pinnacle 14:07:10 11/12 | 56,4% | +1,4% | C | mẫu co 47,8% / hòa vốn 50,7% • chưa đạt mục 8 • H2H 3/7 (43%) • cùng sân 1/3 (33%) • Cờ: KHẮC TINH |
| Góc H1 | Xỉu 4,5 góc H1 | 1,943 | Anti Pinnacle 14:07:10 11/12 | 52,9% | -3,5% | C | mẫu co 46,7% / hòa vốn 51,5% • chưa đạt mục 8 • H2H 4/8 (50%) • cùng sân 2/4 (50%) • Cờ: KHẮC TINH |
| Thẻ FT | Xỉu 4,5 thẻ FT | 1,73 | Anti Pinnacle 14:07:10 11/12 | 51,7% | -3,1% | C | 5 trọng tài lệch -0.20 theo cửa chọn • mẫu 70,0% • kỳ vọng 4.76 thẻ • H2H 4/8 (50%) • cùng sân 1/4 (25%) • Cờ: KHẮC TINH |
| Chấp góc FT | Brentford +0,5 góc FT | 1,833 | Anti Pinnacle 14:07:10 11/12 | 53,3% | -1,8% | C | mẫu co 55,8% / hòa vốn 54,6% • chưa đạt mục 8 • H2H 5/8 (62%) • cùng sân 2/4 (50%) • Cờ: KHẮC TINH |

- **Trọng tài** • Chris Kavanagh • 12 tháng, 55 trận • 4,07 vàng/trận (giải 3,87), 5 đỏ trong mẫu, 22,71 lỗi/trận • trung bình.
- **H2H** • H2H 5 năm: 8 trận • Fulham 4T-2H-2B • TB 3,1 bàn • 10,4 góc • 4,1 thẻ • Cờ: KHẮC TINH, CẦU TÀI.
- **Lịch và BXH** • Fulham nghỉ 6.0 ngày, #16 (13 điểm) (Premier League), kế Premier League gặp Leeds ngày 19/12 (sau 7 ngày) • Brentford nghỉ 6.8 ngày, #6 (22 điểm) (Premier League), kế Premier League gặp Newcastle ngày 19/12 (sau 7 ngày).
- **Fulham** • treo giò Calvin Bassey · chấn thương/vắng Benjamin Lecomte, Ryan Sessegnon, Hugo Larsson, Oscar Bobb · nghi ngờ Joachim Andersen, Emile Smith Rowe, Josh King. XI 4-2-3-1 • Bernd Leno, Timothy Castagne, David Affengruber, Kenny Tete, Antonee Robinson, Sander Berge, Shea Charles, Jorge Cuenca, Tom Cairney, César Palacios, Rodrigo Muniz.
- **Brentford** • chấn thương/vắng Aaron Hickey, Nathan Collins, Antoni Milambo, Callum Wilson · nghi ngờ Rico Henry. XI 4-2-3-1 • Caoimhín Kelleher, Michael Kayode, Kristoffer Ajer, Sepp van den Berg, Keane Lewis-Potter, Mamadou Sangaré, Vitaly Janelt, Jaidon Anthony, Mikkel Damsgaard, Dango Ouattara, Igor Thiago.
- **Đối chiếu PL_truoc_1407.json** • nhà 10/10 • vàng 1 (FM 5795529, [2, 3] → [2, 6]); đỏ 1 (FM 5795529, [0, 1] → [0, 0]) | khách 10/10 • vàng 1 (FM 5795476, [2, 3] → [4, 3]); đỏ 1 (FM 5795476, [2, 0] → [1, 0]). Trọng tài khớp. H2H 5 năm 8/8 • tổng góc H1 1 (FM 3900955, thiếu → 4) • gói lưu 21 trận toàn bộ.

#### 22:00 • PL • Ipswich Town – Newcastle United

**Ưu tiên 1 Newcastle United -0,5 góc FT @1,82 (B, EV +8,8%).**

| Thị trường | Cửa và mốc | Giá | Nguồn và giờ giá | XM | EV | Tier | Lý do và H2H |
|---|---|---:|---|---:|---:|:---:|---|
| Chấp bàn FT | Ipswich Town +0,25 FT | 2,12 | Pinnacle (gói Anti truoc) 14:07:10 11/12 | 48,3% | -3,5% | C | mẫu co 41,8% / hòa vốn 47,2% • chưa đạt mục 8 • H2H 0/2 (0%) • cùng sân 0/1 (0%) |
| Tài/Xỉu bàn FT | Xỉu 2,75 bàn FT | 1,98 | Pinnacle (gói Anti truoc) 14:07:10 11/12 | 52,0% | -0,2% | C | mẫu co 49,5% / hòa vốn 50,5% • chưa đạt mục 8 • H2H 0/2 (0%) • cùng sân 0/1 (0%) |
| Góc FT | Xỉu 10 góc FT | 1,8 | Anti Pinnacle 14:07:10 11/12 | 69,0% | +11,9% | C+ | 8 lệch thị trường 9.2 điểm > 8 → tối đa C+ • H2H 1/2 (50%) • cùng sân 1/1 (100%) |
| Góc H1 | Xỉu 4,5 góc H1 | 1,855 | Anti Pinnacle 14:07:10 11/12 | 72,1% | +15,3% | C+ | 8 lệch thị trường 11.4 điểm > 8 → tối đa C+ • H2H 1/2 (50%) • cùng sân 1/1 (100%) |
| Thẻ FT | Tài 4 thẻ FT | 1,758 | Anti Pinnacle 14:07:10 11/12 | 62,9% | +7,7% | C+ | 5 trọng tài lệch +0.22 theo cửa chọn • mẫu 75,0% • kỳ vọng 5.27 thẻ • H2H 1/2 (50%) • cùng sân 0/1 (0%) |
| Chấp góc FT | Newcastle United -0,5 góc FT | 1,82 | Anti Pinnacle 14:07:10 11/12 | 68,3% | +8,8% | B | mẫu 60,0% / EV mô hình +24,3% • H2H 1/2 (50%) • cùng sân 0/1 (0%) |

- **Trọng tài** • Peter Bankes • 12 tháng, 45 trận • 4,09 vàng/trận (giải 3,87), 5 đỏ trong mẫu, 22,33 lỗi/trận • trung bình.
- **H2H** • H2H 5 năm: 2 trận • Ipswich Town 0T-0H-2B • TB 3,5 bàn • 8,0 góc • 3,5 thẻ • H2H MỎNG.
- **Lịch và BXH** • Ipswich Town nghỉ 7.0 ngày, #17 (12 điểm) (Premier League), kế Premier League gặp Brighton ngày 20/12 (sau 8 ngày) • Newcastle United nghỉ 6.0 ngày, #12 (19 điểm) (Premier League), kế Premier League gặp Brentford ngày 19/12 (sau 7 ngày).
- **Ipswich Town** • chấn thương/vắng Exequiel Palacios · nghi ngờ Darnell Furlong. XI 3-4-2-1 • Christian Walton, Dara O'Shea, Issa Diop, Jacob Greaves, Abdoul Ouattara, Florentino, Saša Lukić, Leif Davis, Abdul Fatawu, Julio Enciso, Emersonn.
- **Newcastle United** • treo giò Amar Dedić · chấn thương/vắng Ewen Jaouen · nghi ngờ Sean Steur, Valentino Livramento. XI 4-2-3-1 • Lukás Hornícek, Amar Dedić, Malick Thiaw, Daniel Burn, Lewis Hall, Lewis Miley, Jacob Ramsey, Anthony Elanga, Joseph Willock, Harvey Barnes, William Osula.
- **Đối chiếu PL_truoc_1407.json** • nhà 10/10 • vàng 2 (FM 5795458, [1, 2] → [3, 2]); đỏ 1 (FM 5795458, [1, 0] → [0, 0]) | khách 10/10 • vàng 3 (FM 5795503, [2, 2] → [4, 3]); đỏ 2 (FM 5795503, [1, 0] → [0, 0]). Trọng tài khớp. H2H 5 năm 2/2 khớp • gói lưu 4 trận toàn bộ.

#### 22:00 • PL • Liverpool – Leeds United

**Ưu tiên 1 Leeds United +0,5 FT @2,03 (B, EV +5,3%).**

| Thị trường | Cửa và mốc | Giá | Nguồn và giờ giá | XM | EV | Tier | Lý do và H2H |
|---|---|---:|---|---:|---:|:---:|---|
| Chấp bàn FT | Leeds United +0,5 FT | 2,03 | Pinnacle (gói Anti truoc) 14:07:10 11/12 | 53,0% | +5,3% | B | mẫu 60,0% / EV mô hình +7,7% • H2H 3/5 (60%) • cùng sân 2/3 (67%) • Cờ: ĐÁ TỆ KHI GẶP |
| Tài/Xỉu bàn FT | Xỉu 2,75 bàn FT | 1,893 | Pinnacle (gói Anti truoc) 14:07:10 11/12 | 54,4% | -2,1% | C | mẫu co 48,1% / hòa vốn 52,8% • chưa đạt mục 8 • H2H 1/5 (20%) • cùng sân 1/3 (33%) • Cờ: ĐÁ TỆ KHI GẶP, CẦU TÀI |
| Góc FT | Xỉu 10 góc FT | 2,01 | Anti Pinnacle 14:07:10 11/12 | 54,3% | +0,7% | C | mẫu co 47,2% / hòa vốn 49,8% • chưa đạt mục 8 • H2H 3/5 (60%) • cùng sân 1/3 (33%) • Cờ: ĐÁ TỆ KHI GẶP |
| Góc H1 | Xỉu 4,5 góc H1 | 2 | Anti Pinnacle 14:07:10 11/12 | 60,9% | +4,4% | C | mẫu co 45,9% / hòa vốn 50,0% • chưa đạt mục 8 • H2H 4/5 (80%) • cùng sân 2/3 (67%) • Cờ: ĐÁ TỆ KHI GẶP |
| Thẻ FT | Tài 4 thẻ FT | 1,935 | Anti Pinnacle 14:07:10 11/12 | 62,1% | +5,7% | C | 5 trọng tài lệch +0.83 theo cửa chọn • mẫu 50,0% • kỳ vọng 5.20 thẻ • H2H 1/5 (20%) • cùng sân 0/3 (0%) • Cờ: ĐÁ TỆ KHI GẶP |
| Chấp góc FT | Leeds United +2,5 góc FT | 1,909 | Anti Pinnacle 14:07:10 11/12 | 56,0% | +4,1% | C+ | mẫu co 57,4% • mức C+ theo mục 8 • H2H 2/5 (40%) • cùng sân 0/3 (0%) • Cờ: ĐÁ TỆ KHI GẶP |

- **Trọng tài** • Stuart Attwell • 12 tháng, 43 trận • 4,70 vàng/trận (giải 3,87), 3 đỏ trong mẫu, 22,28 lỗi/trận • chặt tay.
- **H2H** • H2H 5 năm: 5 trận • Liverpool 2T-2H-1B • TB 4,4 bàn • 9,6 góc • 2,6 thẻ • Cờ: ĐÁ TỆ KHI GẶP, CẦU TÀI.
- **Lịch và BXH** • Liverpool nghỉ 2.8 ngày, #3 (25 điểm) (Premier League), kế Premier League gặp Tottenham ngày 20/12 (sau 8 ngày) • Leeds United nghỉ 7.0 ngày, #5 (23 điểm) (Premier League), kế Premier League gặp Fulham ngày 19/12 (sau 7 ngày).
- **Liverpool** • treo giò Alexis Mac Allister, Bradley Barcola · chấn thương/vắng Giovanni Leoni, Ryan Gravenberch, Hugo Ekitiké · nghi ngờ Conor Bradley, Virgil van Dijk. XI 4-2-3-1 • Alisson Becker, Ronald Araujo, Jérémy Jacquet, Virgil van Dijk, Miloš Kerkez, Trey Nyoni, Dominik Szoboszlai, Víctor Muñoz, Florian Wirtz, Federico Chiesa, Alexander Isak.
- **Leeds United** • chấn thương/vắng Daniel James, Mateo Joseph · nghi ngờ Noah Okafor. XI 3-4-2-1 • James Trafford, James Justin, Nico Elvedi, Tarik Muharemović, Jayden Bogle, Ethan Ampadu, Ao Tanaka, Gabriel Gudmundsson, Sean Longstaff, Harry Wilson, Dominic Calvert-Lewin.
- **Đối chiếu PL_truoc_1407.json** • nhà 10/10 • vàng 3 (FM 5795548, [3, 4] → [5, 4]); đỏ 1 (FM 5795548, [1, 0] → [0, 0]) | khách 10/10 • vàng 3 (FM 5795465, [4, 1] → [5, 1]). Trọng tài khớp. H2H 5 năm 5/5 • tổng góc H1 1 (FM 3610113, thiếu → 1) • gói lưu 9 trận toàn bộ.

#### 22:15 • LL • Villarreal – Rayo Vallecano

**Ưu tiên 1 Rayo Vallecano +0,75 FT @2,1 (B, EV +13,0%) • Ưu tiên 2 Rayo Vallecano +2 góc FT @1,909 (B, EV +8,4%).**

| Thị trường | Cửa và mốc | Giá | Nguồn và giờ giá | XM | EV | Tier | Lý do và H2H |
|---|---|---:|---|---:|---:|:---:|---|
| Chấp bàn FT | Rayo Vallecano +0,75 FT | 2,1 | Pinnacle (gói Anti truoc) 13:51:30 11/12 | 63,7% | +13,0% | B | mẫu 50,0% / EV mô hình +33,3% • 14(8b) 5 trận gần nhất 3/10 • H2H 5/10 (50%) • cùng sân 2/5 (40%) • Cờ: DỚP SÂN NHÀ |
| Tài/Xỉu bàn FT | Xỉu 3 bàn FT | 2,01 | Pinnacle (gói Anti truoc) 13:51:30 11/12 | 56,4% | +6,3% | B | mẫu 57,1% / EV mô hình +13,3% • H2H 6/8 (75%) • cùng sân 3/4 (75%) • Cờ: DỚP SÂN NHÀ |
| Góc FT | Tài 10,5 góc FT | 1,855 | Anti Pinnacle 13:51:30 11/12 | 56,8% | -0,9% | C | mẫu co 50,8% / hòa vốn 53,9% • chưa đạt mục 8 • H2H 3/10 (30%) • cùng sân 2/5 (40%) • Cờ: DỚP SÂN NHÀ |
| Góc H1 | Tài 5 góc H1 | 1,971 | Anti Pinnacle 13:51:30 11/12 | 57,3% | +5,6% | B | mẫu 61,5% / EV mô hình +13,1% • H2H 4/8 (50%) • cùng sân 2/3 (67%) • Cờ: DỚP SÂN NHÀ |
| Thẻ FT | Xỉu 5,5 (tham chiếu) | — | — | 56,8% | — | C | Thiếu giá hai cửa và trọng tài chưa công bố • H2H 6/10 (60%) • cùng sân 4/5 (80%) (theo mốc tham chiếu Xỉu 5,5) • Cờ: DỚP SÂN NHÀ |
| Chấp góc FT | Rayo Vallecano +2 góc FT | 1,909 | Anti Pinnacle 13:51:30 11/12 | 60,7% | +8,4% | B | mẫu 66,7% / EV mô hình +16,4% • H2H 6/8 (75%) • cùng sân 5/5 (100%) • Cờ: DỚP SÂN NHÀ |

- **Trọng tài** • Chưa công bố.
- **H2H** • H2H 5 năm: 10 trận • Villarreal 5T-2H-3B • TB 2,6 bàn • 10,1 góc • 5,3 thẻ • Cờ: DỚP SÂN NHÀ.
- **Lịch và BXH** • Villarreal nghỉ 3.9 ngày, #8 (21 điểm) (LaLiga), kế LaLiga gặp Osasuna ngày 20/12 (sau 8 ngày) • Rayo Vallecano nghỉ 2.8 ngày, #13 (18 điểm) (LaLiga), kế LaLiga gặp Málaga ngày 20/12 (sau 8 ngày).
- **Villarreal** • chấn thương/vắng Nathan Saliba, Tajon Buchanan · nghi ngờ Renato Veiga, Alassane Diatta, Ilias Akhomach, Carlos Romero. XI 4-4-2 • Péter Gulácsi, Alex Freeman, Santiago Mouriño, Logan Costa, Carlos Romero, Tajon Buchanan, Carlos Maciá, Pape Gueye, Tani Oluwaseyi, Georges Mikautadze, Alberto Moleiro.
- **Rayo Vallecano** • treo giò Unai López · chấn thương/vắng Augusto Batalla, Luiz Felipe. XI 4-2-3-1 • Emil Audero, Andrei Rațiu, Florian Lejeune, Pathé Ciss, Adrià Pedrosa, Gnangoro Bouare, Unai López, Jorge de Frutos, Pedro Díaz, Álvaro García, Isi Palazón.
- **Đối chiếu LL_truoc_1351.json** • nhà 10/10 • vàng 3 (FM 5868110, [3, 3] → [3, 5]); đỏ 3 (FM 5868110, [1, 1] → [1, 0]) | khách 10/10 • vàng 1 (FM 5868095, [2, 6] → [3, 6]). Trọng tài khớp. H2H 5 năm 10/10 • tổng góc H1 3 (FM 3629263, thiếu → 5); thẻ quy đổi 1 (FM 3629452, 7 → 8) • gói lưu 21 trận toàn bộ.

### Lỗi và giới hạn

- Bộ máy đã có thay đổi cục bộ ở `khuon/nap.py` từ trước lượt này, xử lý trọng tài FotMob trả null. Đối chiếu A1 và 241 ca ý nghĩa đều đạt. Giữ nguyên mã và các gói Anti đầu vào.
- Chênh lệch chính giữa Anti và máy nằm ở vàng/đỏ trong phong độ và độ phủ góc H1 ở H2H. Riêng H2H Levante – Alavés có trận FM 4187704 lệch cả góc FT và thẻ quy đổi. Xem chênh lệch trọng tài, nếu có, tại từng trận.
- Hồ sơ phong độ trong engine có tỷ số FT, góc FT/tổng H1, vàng, đỏ và xG. Đối chiếu trên các trường đó; `—` trong bảng kèo là giá trị chưa có. Các gói giữ thông tin tổ VAR và chi tiết dự kiến của từng nguồn.
- Lượt này dùng `doc_lai.json` và `so_do.json` có sẵn. Mọi đầu ra bàn giao nằm trong `results/`.
- Cerezo Osaka (12:00) có danh sách trận trước trong gói (FotMob (lastStarting11)), cần rà lại trước khi dùng mục 27.
- Machida Zelvia (12:00) có danh sách trận trước trong gói (FotMob (lastStarting11)), cần rà lại trước khi dùng mục 27.
- Shimizu S-Pulse (12:00) có danh sách trận trước trong gói (FotMob (lastStarting11)), cần rà lại trước khi dùng mục 27.
- Vissel Kobe (12:00) có danh sách trận trước trong gói (FotMob (lastStarting11)), cần rà lại trước khi dùng mục 27.
- Gamba Osaka (14:00) có danh sách trận trước trong gói (FotMob (lastStarting11)), cần rà lại trước khi dùng mục 27.
- Tokyo Verdy (14:00) có danh sách trận trước trong gói (FotMob (lastStarting11)), cần rà lại trước khi dùng mục 27.
