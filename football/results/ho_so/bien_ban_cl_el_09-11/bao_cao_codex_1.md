# Biên bản Codex 01 – CL 09–10/12 và EL 11/12/2026

- Đã đọc toàn văn `rules/quy_chuan.md` và `khuon/QUY_TRINH.md`, cùng hướng dẫn `CLAUDE.md`. Lệnh `python3 -B rules/a1_sync.py /tmp/w/a1_meta.json /tmp/w/a1_notes.json` thoát 0 và in **ĐỒNG BỘ – mã phiên bản 673be51ba471**.
- ClubElo cập nhật **1.702 đội**, **1.196 đội đổi điểm**, giữ đủ các đội cũ. Chạy nguyên `python3 khuon/elo_moi.py` trong bản sao tạm vì lệnh còn tự ghi `elo/ngay_cap_nhat.txt`. Đưa bảng đầu ra `elo/elo_all.json` vào repo. Đường ghép Elo hiện hành nhận diện đủ 72 tên FotMob trong ba nhóm trận, không phát hiện alias cần thêm. [ClubElo](https://clubelo.com/ENG).
- Đã kiểm 36 cặp đội, ID và giờ UTC theo lịch và trang trận FotMob, rồi quy đổi sang UTC+7. API FotMob lịch trả 401 ở cả hai giải. Trang công khai và bảng xếp hạng trả 200. Mỗi BXH có 36 đội và tất cả đã đá 5 trận khi kiểm. Tệp nạp ở `/tmp/w/luc_luong.json`, giờ kiểm **2026-12-08T06:47:05+00:00**. Tệp `/tmp/w/doi_chieu_codex_1.json` lưu đối chiếu danh tính, giờ và các điểm cần rà soát.

## Kết quả bộ chạy

| Lệnh | Kết quả | Kế hoạch ghi và hồ sơ engine |
|---|---|---|
| CL 09/12 | **ĐẠT 0 lỗi**, thoát 0, 9 trận, 54 kèo, 6.327 ô. Không cần chạy lại. `/tmp/w/chay_cl09.txt` và `/tmp/w/bien_ban_cl09.json` | `results/ke_hoach_ghi_09-12.json` và `results/engine_09-12.json` |
| EL 11/12 | **Dừng trước khi chạy cổng.** `khuon/giai.py:18–19` khai báo `card` cho EL. `khuon/chay.py:228` chấm theo danh sách thị trường và `khuon/nap.py:931–944` còn đọc trọng tài/hồ sơ. Lệnh giao không có tùy chọn bỏ hai phần này. Điều này xảy ra kể cả khi tệp giá người dùng bỏ thị trường thẻ. | `results/ke_hoach_ghi_11-12.json` và `results/engine_11-12.json` chưa sinh |

Claude 01 cần bổ sung cách chạy EL 11/12 bỏ thị trường `card` và bỏ nạp trọng tài/hồ sơ trọng tài, đồng bộ máy và cổng theo A1 nếu cần. Đây là vấn đề cấu hình và đường chạy. Kết quả CL đã qua cổng mô phỏng cục bộ. Lượt này chỉ đọc ảnh chụp Sheet. Giá bàn CL lấy từ Pinnacle Arcadia guest (HTTP 200 cho cả matchups và markets). Giá người dùng được đọc từ các tệp đã giao. Endpoint danh mục Odds API trả 401, không gọi endpoint giá trả phí.

CL 10/12 thuộc phần tìm nguồn và không có lệnh phân tích riêng trong nhiệm vụ.

## Nguồn và dữ liệu còn thiếu từng trận

Liên kết FotMob theo cặp là trang trận đã đối chiếu UTC. BXH dùng để suy vị trí, khoảng cách điểm hạng 8/24 và số trận còn lại. Các nhóm lực lượng trống từ FotMob/UEFA nghĩa là nguồn không ghi nhận trường hợp. Mục bỏ trống hoặc ghi thiếu trong bảng là chưa đủ chứng cứ. Án EL chỉ ghi khi có chứng cứ áp dụng cho đúng vòng hoặc bằng chứng cụ thể giúp loại án quốc nội. XI EL là bản dự báo trước trận.

Đã kiểm lịch giải chính thức và tài liệu kỷ luật UEFA, chuỗi FotMob, bản tin đội hình UEFA/Starting11, nguồn chuyên biệt theo trận và một số nguồn CLB. Báo cáo UEFA vòng 5 không xác nhận toàn bộ án vòng 6. Bản đội hình 26/11 của GolMates bị loại vì sai vòng. Các nguồn truy cập qua công cụ web được kiểm qua nội dung trang hoặc kết quả lập chỉ mục; proxy shell trả 403 với một số miền. [Lịch CL của UEFA](https://www.uefa.com/uefachampionsleague/fixtures-results/) · [Lịch EL của UEFA](https://www.uefa.com/uefaeuropaleague/fixtures-results/) · [BXH CL](https://www.fotmob.com/leagues/42/table/champions-league?season=2026-2027) · [BXH EL](https://www.fotmob.com/leagues/73/table/europa-league?season=2026-2027).

| Giải, ngày VN | Trận và nguồn đã dùng | Mục còn thiếu hoặc cần kiểm lại |
|---|---|---|
| CL 09/12 | Viking – Feyenoord. [FotMob trận](https://www.fotmob.com/matches/viking-vs-feyenoord/2w94o3) · [UEFA lực lượng và XI dự kiến (2026-12-07)](https://www.uefa.com/uefachampionsleague/news/02ac-223fe667cad3-596597a381b6-1000--champions-league-predicted-line-ups-matchday-6-team-news/) | Viking – Nicholas D'Agostino: FotMob doubt, UEFA injury<br>Feyenoord – Jordan Bos: FotMob doubt, UEFA injury / Bart Nieuwkoop: FotMob doubt, UEFA injury / Jeremiah St. Juste: FotMob doubt, UEFA injury |
| CL 09/12 | Villarreal – Sabah FK. [FotMob trận](https://www.fotmob.com/matches/villarreal-vs-sabah-fk/5wm5ptg0) · [UEFA lực lượng và XI dự kiến (2026-12-07)](https://www.uefa.com/uefachampionsleague/news/02ac-223fe667cad3-596597a381b6-1000--champions-league-predicted-line-ups-matchday-6-team-news/) | Đủ các mục theo nguồn trước trận |
| CL 09/12 | AEK Athens – Galatasaray. [FotMob trận](https://www.fotmob.com/matches/aek-athens-vs-galatasaray/2g2t3p) · [UEFA lực lượng và XI dự kiến (2026-12-07)](https://www.uefa.com/uefachampionsleague/news/02ac-223fe667cad3-596597a381b6-1000--champions-league-predicted-line-ups-matchday-6-team-news/) | AEK Athens – Barnabás Varga: FotMob injury, UEFA doubt<br>Galatasaray – Victor Osimhen: FotMob doubt, UEFA injury |
| CL 09/12 | Aston Villa – Paris Saint-Germain. [FotMob trận](https://www.fotmob.com/matches/paris-saint-germain-vs-aston-villa/3c9nwd) · [UEFA lực lượng và XI dự kiến (2026-12-07)](https://www.uefa.com/uefachampionsleague/news/02ac-223fe667cad3-596597a381b6-1000--champions-league-predicted-line-ups-matchday-6-team-news/) | Aston Villa – Matteo Ruggeri: FotMob injury, UEFA doubt |
| CL 09/12 | Barcelona – Manchester City. [FotMob trận](https://www.fotmob.com/matches/manchester-city-vs-barcelona/2eydul) · [UEFA lực lượng và XI dự kiến (2026-12-07)](https://www.uefa.com/uefachampionsleague/news/02ac-223fe667cad3-596597a381b6-1000--champions-league-predicted-line-ups-matchday-6-team-news/) | Đủ các mục theo nguồn trước trận |
| CL 09/12 | Bayern München – Slavia Prague. [FotMob trận](https://www.fotmob.com/matches/slavia-prague-vs-bayern-munchen/2kbsdy) · [UEFA lực lượng và XI dự kiến (2026-12-07)](https://www.uefa.com/uefachampionsleague/news/02ac-223fe667cad3-596597a381b6-1000--champions-league-predicted-line-ups-matchday-6-team-news/) | Đủ các mục theo nguồn trước trận |
| CL 09/12 | Manchester United – RB Leipzig. [FotMob trận](https://www.fotmob.com/matches/manchester-united-vs-rb-leipzig/86k1lsb) · [UEFA lực lượng và XI dự kiến (2026-12-07)](https://www.uefa.com/uefachampionsleague/news/02ac-223fe667cad3-596597a381b6-1000--champions-league-predicted-line-ups-matchday-6-team-news/) | Đủ các mục theo nguồn trước trận |
| CL 09/12 | Roma – Sporting CP. [FotMob trận](https://www.fotmob.com/matches/roma-vs-sporting-cp/2tdzqd) · [UEFA lực lượng và XI dự kiến (2026-12-07)](https://www.uefa.com/uefachampionsleague/news/02ac-223fe667cad3-596597a381b6-1000--champions-league-predicted-line-ups-matchday-6-team-news/) | Sporting CP – Nuno Santos: FotMob doubt, UEFA injury |
| CL 09/12 | Napoli – Club Brugge. [FotMob trận](https://www.fotmob.com/matches/club-brugge-vs-napoli/2qsupc) · [UEFA lực lượng và XI dự kiến (2026-12-07)](https://www.uefa.com/uefachampionsleague/news/02ac-223fe667cad3-596597a381b6-1000--champions-league-predicted-line-ups-matchday-6-team-news/) | Napoli – Alisson Santos: FotMob doubt, UEFA injury<br>Club Brugge – Joel Ordóñez: FotMob doubt, UEFA injury |
| CL 10/12 | Real Betis – Como. [FotMob trận](https://www.fotmob.com/matches/real-betis-vs-como/2wxn08) · [UEFA lực lượng và XI dự kiến (2026-12-07)](https://www.uefa.com/uefachampionsleague/news/02ac-223fe667cad3-596597a381b6-1000--champions-league-predicted-line-ups-matchday-6-team-news/) | Đủ các mục theo nguồn trước trận |
| CL 10/12 | Slovan Bratislava – Shakhtar Donetsk. [FotMob trận](https://www.fotmob.com/matches/slovan-bratislava-vs-shakhtar-donetsk/21ts92) · [UEFA lực lượng và XI dự kiến (2026-12-07)](https://www.uefa.com/uefachampionsleague/news/02ac-223fe667cad3-596597a381b6-1000--champions-league-predicted-line-ups-matchday-6-team-news/) | Đủ các mục theo nguồn trước trận |
| CL 10/12 | Arsenal – Real Madrid. [FotMob trận](https://www.fotmob.com/matches/real-madrid-vs-arsenal/2tfkqo) · [UEFA lực lượng và XI dự kiến (2026-12-07)](https://www.uefa.com/uefachampionsleague/news/02ac-223fe667cad3-596597a381b6-1000--champions-league-predicted-line-ups-matchday-6-team-news/) | Arsenal – Bukayo Saka: FotMob doubt, UEFA injury / Martín Zubimendi: FotMob doubt, UEFA injury<br>Real Madrid – Raúl Asencio: FotMob doubt, UEFA injury |
| CL 10/12 | Borussia Dortmund – Inter. [FotMob trận](https://www.fotmob.com/matches/inter-vs-borussia-dortmund/2t2j4i) · [UEFA lực lượng và XI dự kiến (2026-12-07)](https://www.uefa.com/uefachampionsleague/news/02ac-223fe667cad3-596597a381b6-1000--champions-league-predicted-line-ups-matchday-6-team-news/) | Borussia Dortmund – Konstantinos Karetsas: FotMob injury, UEFA doubt |
| CL 10/12 | LASK – Fenerbahçe. [FotMob trận](https://www.fotmob.com/matches/fenerbahce-vs-lask/2vsqgh) · [UEFA lực lượng và XI dự kiến (2026-12-07)](https://www.uefa.com/uefachampionsleague/news/02ac-223fe667cad3-596597a381b6-1000--champions-league-predicted-line-ups-matchday-6-team-news/) | Đủ các mục theo nguồn trước trận |
| CL 10/12 | Lens – Bodø/Glimt. [FotMob trận](https://www.fotmob.com/matches/bodoglimt-vs-lens/2dxuyl) · [UEFA lực lượng và XI dự kiến (2026-12-07)](https://www.uefa.com/uefachampionsleague/news/02ac-223fe667cad3-596597a381b6-1000--champions-league-predicted-line-ups-matchday-6-team-news/) | Đủ các mục theo nguồn trước trận |
| CL 10/12 | Liverpool – FC Porto. [FotMob trận](https://www.fotmob.com/matches/liverpool-vs-fc-porto/2t1qoh) · [UEFA lực lượng và XI dự kiến (2026-12-07)](https://www.uefa.com/uefachampionsleague/news/02ac-223fe667cad3-596597a381b6-1000--champions-league-predicted-line-ups-matchday-6-team-news/) | Liverpool – Conor Bradley: FotMob doubt, UEFA injury / Cody Gakpo: FotMob injury, UEFA doubt |
| CL 10/12 | PSV Eindhoven – Atlético Madrid. [FotMob trận](https://www.fotmob.com/matches/psv-eindhoven-vs-atletico-madrid/2ueh59) · [UEFA lực lượng và XI dự kiến (2026-12-07)](https://www.uefa.com/uefachampionsleague/news/02ac-223fe667cad3-596597a381b6-1000--champions-league-predicted-line-ups-matchday-6-team-news/) | PSV Eindhoven – Sami Ouaissa: FotMob doubt, UEFA injury |
| CL 10/12 | VfB Stuttgart – Lille. [FotMob trận](https://www.fotmob.com/matches/lille-vs-vfb-stuttgart/2yfr5h) · [UEFA lực lượng và XI dự kiến (2026-12-07)](https://www.uefa.com/uefachampionsleague/news/02ac-223fe667cad3-596597a381b6-1000--champions-league-predicted-line-ups-matchday-6-team-news/) | Đủ các mục theo nguồn trước trận |
| EL 11/12 | Anderlecht – Hoffenheim. [FotMob trận](https://www.fotmob.com/matches/hoffenheim-vs-anderlecht/2cn28e) · [Starting11 đội hình vòng 6 (trận 2026-12-10, kiểm 2026-12-08)](https://starting11.com/europa-league) | Anderlecht – án treo giò đúng trận<br>Hoffenheim – án treo giò đúng trận · Ozan Kabak: FotMob có nhãn án, chưa rõ áp dụng đúng giải/trận |
| EL 11/12 | Ararat Armenia – NEC Nijmegen. [FotMob trận](https://www.fotmob.com/matches/nec-nijmegen-vs-ararat-armenia/4vov28l4) · [Starting11 đội hình vòng 6 (trận 2026-12-10, kiểm 2026-12-08)](https://starting11.com/europa-league) · [Starting11 lực lượng trước trận (trận 2026-12-10, kiểm 2026-12-08)](https://starting11.com/europa-league) | Ararat Armenia – án treo giò đúng trận, nghi ngờ<br>NEC Nijmegen – án treo giò đúng trận |
| EL 11/12 | AZ Alkmaar – Sturm Graz. [FotMob trận](https://www.fotmob.com/matches/sturm-graz-vs-az-alkmaar/3dzxgz) · [Starting11 đội hình vòng 6 (trận 2026-12-10, kiểm 2026-12-08)](https://starting11.com/europa-league) | AZ Alkmaar – án treo giò đúng trận<br>Sturm Graz – án treo giò đúng trận |
| EL 11/12 | Hapoel Beer Sheva – Juventus. [FotMob trận](https://www.fotmob.com/matches/hapoel-beer-sheva-vs-juventus/36trhd) · [Starting11 đội hình vòng 6 (trận 2026-12-10, kiểm 2026-12-08)](https://starting11.com/europa-league) · [All Football dẫn TuttoJuve, trước trận EL (2026-12-08)](https://m.dongqiudi.com/en/news/363984) | Hapoel Beer Sheva – án treo giò đúng trận<br>Juventus – án treo giò đúng trận |
| EL 11/12 | Jagiellonia Białystok – Crystal Palace. [FotMob trận](https://www.fotmob.com/matches/jagiellonia-biaystok-vs-crystal-palace/15c8la) · [Starting11 đội hình vòng 6 (trận 2026-12-10, kiểm 2026-12-08)](https://starting11.com/europa-league) · [SoccerNews án đúng trận EL (2026-12-05)](https://www.soccernews.com/soccer-stats/english-premier-league/injuries-suspensions/) | Jagiellonia Białystok – chấn thương, án treo giò đúng trận, nghi ngờ<br>Crystal Palace – XI dự kiến · XI đã tìm có Yéremy Pino đang thụ án |
| EL 11/12 | Marseille – Celta Vigo. [FotMob trận](https://www.fotmob.com/matches/marseille-vs-celta-vigo/2tx08b) · [Starting11 đội hình vòng 6 (trận 2026-12-10, kiểm 2026-12-08)](https://starting11.com/europa-league) · [Periódico de Vigo, tin lực lượng đúng trận (2026-12-07)](https://periodico.top/vigo/iago-aspas-y-alvaro-nunez-bajas-para-el-partido-del-celta-contra-el-marsella) · [RC Celta, bản tin y tế đối chiếu trận FotMob (2026-12-07)](https://rccelta.es/equipos/primer-equipo/parte-medico/) | Marseille – án treo giò đúng trận<br>Celta Vigo – án treo giò đúng trận, XI dự kiến · XI đã tìm có Iago Aspas, báo và CLB xác nhận chấn thương |
| EL 11/12 | NK Celje – Olympiacos. [FotMob trận](https://www.fotmob.com/matches/nk-celje-vs-olympiacos/1gcmi4) · [Forebet đội hình và án vòng 6 (2026-12-07)](https://www.forebet.com/en/football-match-previews/33070-formidable-away-streak-meets-surging-home-surge-celje-face-olympiacos-fc-in-finely-poised-europa-league-clash) · [Starting11 đội hình vòng 6 (trận 2026-12-10, kiểm 2026-12-08)](https://starting11.com/europa-league) | Olympiacos – án treo giò đúng trận |
| EL 11/12 | Omonia Nicosia – Celtic. [FotMob trận](https://www.fotmob.com/matches/omonia-nicosia-vs-celtic/2o4oem) · [Forebet đội hình vòng 6 (2026-12-07)](https://www.forebet.com/en/football-match-previews/33062-fine-margins-in-nicosia-celtic-seek-a-clinical-edge-against-stubborn-omonia) · [Starting11 đội hình vòng 6 (trận 2026-12-10, kiểm 2026-12-08)](https://starting11.com/europa-league) | Omonia Nicosia – án treo giò đúng trận<br>Celtic – án treo giò đúng trận |
| EL 11/12 | Rennes – Dinamo Zagreb. [FotMob trận](https://www.fotmob.com/matches/rennes-vs-dinamo-zagreb/3b64cn) · [Starting11 đội hình vòng 6 (trận 2026-12-10, kiểm 2026-12-08)](https://starting11.com/europa-league) · [Starting11 lực lượng trước trận (trận 2026-12-10, kiểm 2026-12-08)](https://starting11.com/europa-league) | Rennes – án treo giò đúng trận<br>Dinamo Zagreb – chấn thương, án treo giò đúng trận |
| EL 11/12 | Milan – Sunderland. [FotMob trận](https://www.fotmob.com/matches/sunderland-vs-milan/2eemte) · [Starting11 đội hình vòng 6 (trận 2026-12-10, kiểm 2026-12-08)](https://starting11.com/europa-league) | Milan – án treo giò đúng trận · Nirash Perera: FotMob có nhãn án, chưa rõ áp dụng đúng giải/trận<br>Sunderland – án treo giò đúng trận · Thomas Meunier: FotMob có nhãn án, chưa rõ áp dụng đúng giải/trận |
| EL 11/12 | AFC Bournemouth – Viktoria Plzeň. [FotMob trận](https://www.fotmob.com/matches/viktoria-plzen-vs-afc-bournemouth/1sfl8q) · [Starting11 đội hình vòng 6 (trận 2026-12-10, kiểm 2026-12-08)](https://starting11.com/europa-league) · [SoccerNews án đúng trận EL (2026-11-27)](https://www.soccernews.com/soccer-stats/english-premier-league/injuries-suspensions/) · [Forebet XI vòng 6 (2026-12-07)](https://www.forebet.com/en/football-match-previews/33074-group-leaders-bournemouth-face-resurgent-viktoria-plzen-form-trends-and-key-selection-calls) | Viktoria Plzeň – án treo giò đúng trận |
| EL 11/12 | Bayer Leverkusen – Beşiktaş. [FotMob trận](https://www.fotmob.com/matches/bayer-leverkusen-vs-besiktas/2sf8er) · [Starting11 đội hình vòng 6 (trận 2026-12-10, kiểm 2026-12-08)](https://starting11.com/europa-league) · [Sofascore, phạm vi án ở Bundesliga (kiểm 2026-12-08)](https://www.sofascore.com/football/player/facundo-medina/860307) | Bayer Leverkusen – án treo giò đúng trận<br>Beşiktaş – án treo giò đúng trận |
| EL 11/12 | Benfica – OFI Crete. [FotMob trận](https://www.fotmob.com/matches/ofi-crete-vs-benfica/2jfs4j) · [Starting11 đội hình vòng 6 (trận 2026-12-10, kiểm 2026-12-08)](https://starting11.com/europa-league) | Benfica – án treo giò đúng trận<br>OFI Crete – án treo giò đúng trận |
| EL 11/12 | Lech Poznań – Ferencváros. [FotMob trận](https://www.fotmob.com/matches/lech-poznan-vs-ferencvaros/w8auw) · [Starting11 đội hình vòng 6 (trận 2026-12-10, kiểm 2026-12-08)](https://starting11.com/europa-league) · [SoccerNews án đúng trận EL (2026-11-27)](https://www.soccernews.com/soccer-stats/uefa-europa-league/injuries-suspensions/) | Lech Poznań – án treo giò đúng trận |
| EL 11/12 | Levski Sofia – Lillestrøm. [FotMob trận](https://www.fotmob.com/matches/lillestrom-vs-levski-sofia/2f4zca) · [Starting11 Dugout (cập nhật 2026-12-07)](https://dugout.starting11.com/predicted-lineups/uel-2026-27/gameweek-6) | Levski Sofia – án treo giò đúng trận<br>Lillestrøm – án treo giò đúng trận |
| EL 11/12 | Lyon – Union St.Gilloise. [FotMob trận](https://www.fotmob.com/matches/union-stgilloise-vs-lyon/2ljprp) · [Starting11 đội hình vòng 6 (trận 2026-12-10, kiểm 2026-12-08)](https://starting11.com/europa-league) | Lyon – án treo giò đúng trận<br>Union St.Gilloise – án treo giò đúng trận |
| EL 11/12 | Real Sociedad – Torreense. [FotMob trận](https://www.fotmob.com/matches/real-sociedad-vs-torreense/b99g5i2) · [Starting11 đội hình vòng 6 (trận 2026-12-10, kiểm 2026-12-08)](https://starting11.com/europa-league) · [FútbolFantasy án đúng trận EL (2026-11-26)](https://www.futbolfantasy.com/laliga/noticias/155597-la-sancion-europea-de-jon-martin-favorece-sus-opciones-d) | Torreense – án treo giò đúng trận |
| EL 11/12 | Salzburg – Sparta Prague. [FotMob trận](https://www.fotmob.com/matches/salzburg-vs-sparta-prague/3e7b4x) · [Starting11 đội hình vòng 6 (trận 2026-12-10, kiểm 2026-12-08)](https://starting11.com/europa-league) | Salzburg – án treo giò đúng trận<br>Sparta Prague – án treo giò đúng trận |

## Tier, Ưu tiên và TOP trong hồ sơ máy

CL 09/12 có 52 tier C, 1 tier C+ và 1 tier B. Bảng dưới dùng đúng kết quả engine. Kèo EL chưa qua bộ chạy.

| Trận CL 09/12 | Chấp bàn | T/X bàn | Góc FT | Góc H1 | Thẻ | Chấp góc | Ưu tiên / TOP |
|---|---|---|---|---|---|---|---|
| Villarreal – Sabah FK | C | C | C | C | C | C | — |
| Viking – Feyenoord | C | C | C | C | C | C | — |
| Bayern München – Slavia Prague | C | C | C | C | C | C | — |
| Barcelona – Manchester City | C | C | C | C | C | C | — |
| Roma – Sporting CP | C | C | C | C | C | C | — |
| Aston Villa – Paris Saint-Germain | C | C | C+ | C | C | B | Ưu tiên 1, ★ TOP 1 khung 03:00, Aston Villa +0.5 góc FT @2.13 |
| Manchester United – RB Leipzig | C | C | C | C | C | C | — |
| Napoli – Club Brugge | C | C | C | C | C | C | — |
| AEK Athens – Galatasaray | C | C | C | C | C | C | — |

18 trận EL 11/12 ở bảng nguồn đều chưa có tier, Ưu tiên hay TOP từ engine.

## Git status cuối lượt

Ba tệp giá `nguoi_dung.json` dưới đây đã có trước công việc và vẫn chưa tracked. Bộ chạy CL còn tự tạo cache FotMob/ESPN trong `data/` thuộc diện Git bỏ qua. Bộ quy chuẩn và mã giữ nguyên. Không ghi Google Sheet.

```text
 M elo/elo_all.json
?? khuon/gia/2026-12-09/nguoi_dung.json
?? khuon/gia/2026-12-10/nguoi_dung.json
?? khuon/gia/2026-12-11/nguoi_dung.json
?? results/engine_09-12.json
?? results/ho_so/2026-12-09/CL/673be51ba471-20261208T064836Z-d123ac7557f6/a1_meta.json
?? results/ho_so/2026-12-09/CL/673be51ba471-20261208T064836Z-d123ac7557f6/doc_lai.json
?? results/ho_so/2026-12-09/CL/673be51ba471-20261208T064836Z-d123ac7557f6/engine.json
?? results/ho_so/2026-12-09/CL/673be51ba471-20261208T064836Z-d123ac7557f6/ke_hoach.json
?? results/ho_so/2026-12-09/CL/673be51ba471-20261208T064836Z-d123ac7557f6/phong_do_CL_09-12.json
?? results/ho_so/2026-12-09/CL/673be51ba471-20261208T064836Z-d123ac7557f6/phong_do_CL_09-12_trong_tai.json
?? results/ho_so/2026-12-09/CL/673be51ba471-20261208T064836Z-d123ac7557f6/sheet_engine.json
?? results/ke_hoach_ghi_09-12.json
?? results/phong_do_CL_09-12.json
?? results/phong_do_CL_09-12_trong_tai.json
?? results/pinnacle_soccer_uefa_champs_league_09-12_arcadia.json
?? results/pinnacle_soccer_uefa_champs_league_09-12_arcadia_http.json
?? results/sheet_engine_09-12.json
```
