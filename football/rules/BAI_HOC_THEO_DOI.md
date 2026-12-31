# Bài học đang theo dõi (chưa đưa vào A1)

Cập nhật 04/12/2026 (Claude 01, theo Nam). Nguồn: tệp Codex "5 bài học Codex tự rút, 02–04/12/2026".
Chỉ đưa vào A1 khi có đủ dữ liệu (nhiều trận, RR rõ). Bài đã có trong A1 thì ghi mục tương ứng.

| # | Bài học Codex | Đánh giá | Trạng thái |
|---|---|---|---|
| 1 | Đặt bằng chứng bất lợi mạnh nhất (mẫu cùng sân, độ lớn các lần thua) cạnh nhãn Ưu tiên | Mới 3 cửa (Palace, MU, Madrid), 2 thua 1 thắng. Mẫu cùng sân đã ghi ở mục 31 ("cùng sân x/m"). Chưa đủ dữ liệu để thành quy tắc hạ tier | Theo dõi: gắn cờ khi mẫu cùng sân ≤ 40% mà kèo là Ưu tiên; xét lại khi đủ 30 kèo |
| 2 | Tính lại lợi thế theo giá thực tế lúc quyết định | Đã có: A1 mục 6 (có giá thì chấm lại ngay), mục 8 (hòa vốn = 1/odds giá người dùng), chốt T−20 chấm lại theo giá mới | Đã có trong A1, không bổ sung |
| 3 | Hai TOP cùng phụ thuộc một diễn biến (Xỉu góc H1 + Xỉu góc FT cùng trận) | Mới 1 trận (Barcelona – Atlético). Hợp lý nhưng chưa đủ dữ liệu | Theo dõi: đếm các khung có 2 TOP cùng trận cùng hướng góc; xét lại khi đủ 20 khung |
| 4 | Báo RR Ưu tiên/TOP trước tổng mô hình; tách RR thẻ | Đã có: A1 mục 26(a) báo theo thứ tự TOP → 2 kèo ưu tiên → tier → toàn bộ; mục 29 RR thẻ riêng. Nhận xét "lỗ tập trung ở tier B" mới 1 ngày (03/12) | Thứ tự báo đã có; phần tier B theo dõi ở RR tuần |
| 5 | Nhiều kèo góc cùng thua → rà kỳ vọng tổng góc | Đã có: A1 mục 26 (z ≥ 1,5); trận Tottenham – Fulham chưa chạm ngưỡng | Đã có trong A1, không bổ sung |

## 6. Trần hạ 1 bậc ở lượt chốt T−20 (ĐX1) – CHẠY SONG SONG 14/12/2026–30/01/2027 (Nam duyệt 14/12; Nam 25/12 22:08 dời hạn)
- Nguồn: rà 16 kèo đổi tier A/B tuần 07–14/12 (/mnt/project-files/rr_tuan_07-14-12/nguyen_nhan_ha_tier.md). Nguyên nhân chính kèo thắng bị hạ: hạ chồng 2–3 bậc trong một lượt chốt (mục 27(f) + mục 8 tính trùng tin đội hình; B rơi thẳng C khi EV < 5%).
- ĐX1: lượt chốt hạ tối đa 1 bậc so với phân tích trước (A→B, B→C+, C+→C); ngoại lệ vẫn hạ thẳng: 14(1) giá đi ngược, 26(e) lệch trụ cột, thiếu nguồn, thiếu/chờ giá, EV lúc chốt < 2%. Gồm ĐX2 (không cộng mục 8 với 27) và ĐX3 (EV 3,5–5% → C+).
- Cách chạy: rules/doi_tier.py tính 'tier nếu áp ĐX1' (tier_dx1) và in dòng 'Song song ĐX1 … CHƯA ÁP' trong mục 35 của báo cáo RR ngày (ket_qua.py) và RR tuần. KHÔNG đổi tier, Sheet, Ưu tiên, TOP, A1.
- Mốc xét: tuần 07–14/12 RR do đổi tier −4,05R → nếu áp ĐX1 −1,86R. 31/01/2027 báo Nam (cần ≥ 30 kèo đổi tier A/B đã chấm); ĐX1 vẫn dương thì đề xuất áp chính thức (sửa đồng bộ A1 = quy chuẩn = bộ máy, mục 0(j)). ĐX4 (giữ ngưỡng 27(f) 0,90; tỷ lệ < 0,75 phải kiểm lại nguồn đội hình) theo dõi cùng đợt.

## 7. Review tuần 07–14/12/2026 – Nam duyệt 14/12 08:39 (trừ thẻ; ĐX1–ĐX4 vẫn chạy thử, chưa áp)
| Mục review | Đã duyệt | Cách áp |
|---|---|---|
| Chấp góc FT âm hai tuần (73 kèo −9,50R) | Rà kịch bản nổ sớm, theo dõi RR kèo gỡ mục 34 | Đã có trong A1 34(f)/34(h); RR tuần sau tách RR kèo gỡ |
| Tier B âm hai tuần (28 kèo −0,17R) | Rà ca hạ chồng T−20 cùng ĐX1 | Theo dõi trong ĐX1 chạy thử (mục 6), không đổi A1 |
| Chấp bàn A/B (12 kèo +7,82R) | Thu thêm mẫu trước khi chỉnh điều kiện | Theo dõi, xét lại khi ≥ 30 kèo |
| Mục 26(e) Ưu tiên (19 kèo +1,78R) | Giữ ghi nhận nhãn mất lúc chốt, tích lũy bảng trước/sau | Theo dõi bằng mục 35 + RR tuần |
| Mục 8 A/B sát 6–8 điểm (12 kèo −0,03R) | Giữ ngưỡng 8 điểm | Không đổi |
| Mục 35 hạ khỏi A/B | Theo dõi ĐX1 song song | Mục 6, báo Nam 31/01/2027 |
| Kiểm (9) công cụ lịch sử | Kiểm theo phiên bản trọng số | ĐÃ ÁP: rules/kiem_lech_tt.py dùng góc FT 10/30/60 chỉ từ 11/12 15:57 (PR 86), trước đó 40/30/30 → 09–14/12 0 cảnh báo |
Mục thẻ (thẻ toàn bộ, thẻ vào T1): CHƯA duyệt, giữ chờ.

## 8. Siết chấp góc FT khi XI khớp < 80% (A1 mục 37(a)) – THEO DÕI 23/12/2026–30/01/2027 (Nam 22/12 06:21; Nam 25/12 22:08 dời hạn)
- Quy tắc đang áp dụng bình thường từ trận 23/12: lượt chốt T−20 có đội XI khớp mô phỏng < 80% → chấp góc FT về C, không xét vắng ai. Trong thời gian theo dõi không siết thêm, không nới.
- Đo trên hồ sơ chốt (`xi_chot`, `steps`) + `ket_qua_*.json`: chấp góc FT có đội < 80% lấy TIER NẾU KHÔNG SIẾT (tier ngay trước bước '37(a)'), thắng–thua, RR 1R của kèo bị hạ khỏi A/B; so với nhóm từ 80%. Tách riêng: góc FT, góc H1 (vẫn theo điều kiện vắng chủ lực), kèo bàn, kèo mở rộng.
- 31/01/2027 báo Nam. Dưới 80% vẫn thua nhiều → giữ luật vĩnh viễn, không xem xét thêm; không còn thua nhiều → trình số liệu để Nam quyết. Mốc nền 05–21/12: A/B < 80% thua 9/9, từ 80% trở lên 3–1.

## 9. Cầu dao A/B La Liga và chạy thử mô hình mới (A1 mục 43) – THEO DÕI từ 23/12/2026 (Nam 22/12 09:39)
- Cầu dao đang áp thật cho La Liga. Đo: kèo có trường `truoc_cau_dao` trong hồ sơ (tier A/B trước khi khóa) thắng–thua, RR 1R nếu vẫn vào; trạng thái từng thị trường: `python3 -B rules/cau_dao.py`.
- Chạy thử V2/G2/Elo từ 150 (`rules/thu_43.py`): không chỉnh tham số trong thời gian thử. 31/01/2027 báo Nam; cần khoảng 125 trận.
- Mốc nền 23/11–22/12: mọi kèo La Liga trừ thẻ −18,73R/180 kèo, A/B −9,42R.

## 10. Đợt đo trước khi khóa quy chuẩn (Nam 22/12/2026) – KHÔNG đổi quy tắc nào
Đo trên 23/11–22/12, 5 giải ngoài La Liga; báo cáo đủ: /mnt/project-files/nang_cap_6_giai_22-12/ (KET_QUA_A.md, KET_QUA_B.md).
- Máy so với giá Pinnacle bỏ biên: máy đoán 54,2%, thực tế 54,5%; sai số Brier thấp hơn giá 0,0036, khoảng 95% từ −0,0085 đến +0,0012. Chưa chứng minh được máy hơn giá.
- Giá lúc phân tích so với T−20: trung bình −4,0% (A/B −3,5%), xấp xỉ biên nhà cái. Chưa có dấu hiệu bắt được giá tốt sớm.

| Phương án đã đo | Kết quả | Quyết định |
|---|---|---|
| K1 cầm chấp góc đội yếu hơn từ 50 Elo → tối đa C+ | Sau mục 37(a), 40 chỉ còn 4 kèo đổi, đều thua | Ghi nhận |
| K2 Xỉu góc H1 khi Elo lệch trên 150; K5 ĐX1; K6 mục 37(a) chỉ hạ 1 bậc cho góc FT/H1 (6/6 thắng) | Mẫu quá nhỏ | Ghi nhận |
| K3 chấp bàn C+ → C; K4 trần tier Europa League | Không có lợi rõ | Không áp |
| K7 thêm Elo vào hiệu góc | RR theo tier +0,83R, khoảng 95% từ −4,98 đến +6,47R | Ghi nhận |
| K8 thêm Elo vào hiệu bàn | RR theo tier −7,40R, A/B giảm cả 4 tuần | Không áp |
| V2/G2 (mục 43(d)) cho PL, BL, J1 | PL kèo bàn hơn giá, chưa chứng minh hơn máy hiện tại | Đo lại khi có thêm trận |

Hiệu bàn và hiệu góc của máy thấp hơn thực tế khi hai đội lệch trên 150 Elo (góc 1,2 trước 23/11, 2,2 sau 23/11); K7 chữa được một phần nhưng chưa thành lời khi tính theo giá. Mã đo lại: B_mo_hinh/ma/.

## 11. Xỉu góc FT (A1 mục 40(a), tối đa C) – khi nào mở khóa (Nam hỏi 22/12/2026)
- Nguyên nhân thua: máy gần như chưa đoán được tổng góc. Trên 615 trận 5 giải ngoài La Liga, tương quan dự báo và thực tế 0,09; máy báo dưới 8,5 góc (trung bình 8,1) thì thực tế 9,4. Cả 9 kèo Xỉu góc A/B (2 thắng, 7 thua) đều trước 12/12, khi công thức chưa co dự báo về mốc nhà cái.
- Từ 12/12 (đã co về mốc): Xỉu góc 43 kèo, 22 thắng, 19 thua, +0,93R, không kèo nào lên A/B. Khóa C hiện gần như không cắt mất kèo A/B nào.
- Đo lại 31/01/2027 trên trận từ 22/12, gồm bản góc G2 (mã: /mnt/project-files/nang_cap_6_giai_22-12/B_mo_hinh/ma/). Chỉ trình Nam mở khóa khi đủ cả hai: (1) dự báo góc của máy hoặc G2 sai ít hơn giá trên trận mới, khoảng 95% không qua 0; (2) ít nhất 50 kèo Xỉu góc có giá, RR 1R dương. Thiếu một điều kiện thì giữ khóa. Không tự mở.
- Đo cùng ngày 31/01/2027: TÀI THẺ (mục 5 khóa A/B, tối đa C+). Tính lại theo cách đếm thẻ mới (mục 12), 61 kèo Tài thẻ có hồ sơ: 35 thắng, 21 thua, 5 hoàn, +8,81R; riêng 34 kèo từ 12/12 +10,46R; 14 kèo đạt lọc C+: 8 thắng, 3 thua, 3 hoàn, +3,76R. Đủ 30 kèo Tài thẻ C+ mà RR 1R vẫn dương thì trình Nam cho lên B. Xỉu thẻ cùng cách đo: 32 kèo −7,66R, giữ khóa.

## 12. Kèo rung giờ nghỉ (A1 mục 45, Nam 22/12/2026) – THEO DÕI từ 23/12/2026
- Hệ số học trên 1.940 trận (PL, BL, LL, J1, C1, EL, mùa 2025/26–2026/27), so với cách chỉ chia đều kỳ vọng trước trận. Mức giảm sai số log mỗi trận: bàn 0,013 ± 0,004; góc 0,094 ± 0,013; thẻ 0,007 ± 0,003. Nghĩa là đoán góc hiệp 2 tốt lên rõ, bàn và thẻ chỉ tốt lên ít.
- Chưa so được với giá live vì không có kho giá live cũ, nên CHƯA biết lời hay lỗ. Sổ `results/rung/` ghi mọi cửa đã tính để so sau.
- Phần tin vào máy theo loại kèo (Nam 22/12 19:30 yêu cầu xếp tier hợp tính chất từng kèo). Đo trên 1.940 trận, kiểm chéo 5 phần: chênh của máy so với mốc chỉ biết tỉ số và thẻ đỏ đúng được bao nhiêu (1 = đúng hết, 0 = vô ích). Chấp bàn 1,13 ± 0,26; hai đội ghi bàn 1,42 ± 0,54; góc đội khách 1,31 ± 0,31; chấp góc 0,87 ± 0,25; góc đội nhà 0,77 ± 0,26; góc cả trận 0,70 ± 0,29; Tài/Xỉu bàn 0,64 ± 0,45; thẻ 0,32 ± 0,56. Hai loại cuối chưa phân biệt được với 0. Bốn loại góc gộp một mức vì khác nhau chưa rõ. Mốc này KHÔNG phải giá live thật nên chỉ tin tối đa một nửa. Đủ 50 kèo thì so lại từng loại với giá live (`bao_cao` có in riêng). Mã đo và dữ liệu: /mnt/project-files/01_dau_nao/a1_45_22-12/do_he_so/.
- Đủ 50 kèo VÀO ĐƯỢC đã chấm: `python3 -B khuon/rung.py bao_cao`, báo Nam. Sai số máy không thấp hơn giá live thì nói thẳng là không có lợi thế. Không tự đổi ngưỡng.
- Tier kèo rung (Nam 22/12 19:27) chia theo EV như mục 8: A ≥ 10%, B ≥ 5%, C+ ≥ 2%. CHƯA có số đo cho thấy tier A ăn hơn tier B; báo cáo 50 kèo phải tách RR theo tier và nói rõ điều này.
- Theo dõi (23/12, Sporting CP 0–1 Estoril, góc H1 4–2): máy thấp hơn giá live nhiều ở góc đội mạnh đang bị dẫn (Xỉu tổng góc 13: máy 65%, giá 48%; Xỉu góc Sporting 10: 71% và 49%; Estoril +5 góc: 72% và 50%). Trần lệch 15 điểm đã chặn cả ba. Nghi máy tính thiếu mức ép góc của đội mạnh bị dẫn; mới một trận, chưa kết luận, không đổi hệ số. Khi đủ 50 kèo xem riêng nhóm này.

## 13. Anti soi ngược kèo A/B (Nam 23/12/2026) – ĐANG THỬ, chỉ ghi để đo
- Thử 22/12 trên 8 kèo C+ của hai trận: Anti báo nguy cả 8 (7 kèo mức cao), chỉ 4 kèo thua → không giúp chọn. Tin tìm được thì thật (8/8 tin thật, giả phân loại đúng). Hồ sơ: /mnt/project-files/thu_anti_4_viec_22-12/.
- Từ 23/12: mỗi trận bắt chọn đúng MỘT kèo nguy nhất và cho khả năng thua riêng từng kèo. Sổ `results/anti_viec/<ngày>_soi.json`.
- Đủ 30 kèo "nguy nhất" đã chấm: `python3 -B khuon/anti_viec.py bao_cao`, báo Nam. Nhóm nguy nhất không thua nhiều hơn hẳn nhóm A/B còn lại → đề xuất bỏ việc này.

## 14. Cờ odds lạ theo từng giải, từng kèo (Nam 23/12/2026) – ĐANG THỬ từ trận 26/12, chỉ cảnh báo
- Nam chọn "Gắn cờ cảnh báo, giữ nguyên tier". Bộ máy `rules/co_odds.py`; KHÔNG đổi tier, R, Ưu tiên, Sheet, A1. Ngưỡng cố định, không chỉnh trong thời gian thử.
- Căn cứ: 1.275 kèo 25/11–23/12 (tìm ra sau khi biết kết quả, nên số lỗ dưới đây thường đẹp hơn thực tế sẽ gặp) và 13.014 trận cũ. Hồ sơ: /mnt/project-files/odds_la_23-12/theo_giai/.

| Cờ báo Nam | Giải | Mốc nền, thắng–thua, RR 1R | Trận cũ |
|---|---|---|---|
| Chấp góc cầm đội yếu, đội mạnh đá sân nhà | trừ BL, J1 | 29–42, −16,60R (A/B 1–8) | Phong độ tính thiếu góc đội mạnh sân nhà 1,0–3,2 góc, cả 5 giải |
| Xỉu góc FT khi đội nhà chấp từ 1,25 bàn | trừ CL, LL, J1 | 5–16, −11,85R | Tổng góc cao hơn phong độ 0,4–0,6 |
| Xỉu thẻ khi chấp dưới 0,75 | trừ BL, J1 | 5–17, −12,75R | Tổng thẻ cao hơn phong độ 0,1–0,4 |
| Cầm đội yếu ở chấp bàn | LL | 12–17, −5,42R | ROI −4,6%, lỗ 7/8 mùa |
| Chọn Xỉu bàn | BL | 6–11, −3,35R | Xỉu 2,5 ROI −9,7%, lỗ 8/8 mùa |

- Cả năm cờ: 166 kèo, 57–103, −49,98R (A/B 6–14); kèo không cờ 589–467, +62,52R. Giải bị trừ là giải kèo của mình ở chỗ đó đã lãi hoặc hòa, hoặc chưa có kèo (J1); vẫn đo dưới dòng 'Chỉ đo'. Serie A, Liga Portugal gắn cờ theo số trận cũ, chưa có kèo của mình để kiểm. Eredivisie (thêm 24/12) gắn cờ theo số chung của các giải, chưa đo riêng.
- Chỉ đo, không báo: thẻ giá từ 2,15; Tài thẻ khi chấp từ 1,25; PL chấp góc phong độ từ 65% mà giá không theo; La Liga chấp góc giá đứng yên; J1 góc FT mốc dưới 9,5; J1 chấp bàn giá 1,90–2,02.
- Báo Nam 31/01/2027: `python3 -B rules/co_odds.py --den 2027-01-30`. So kèo có cờ với không cờ, tách A/B, nói rõ số kèo. Chỉ đề xuất hạ tier khi trận mới vẫn lỗ cùng chiều; Nam quyết.

## 15. Phong độ và lịch sử đối đầu (Nam 24/12/2026) – ĐANG THỬ từ trận 26/12, chỉ cảnh báo và ghi nhận
- Nam duyệt cả bốn phần bổ sung (15:49), không duyệt L3, L4, L5. Bộ máy `rules/phong_do_thu.py`; KHÔNG đổi tier, R, Ưu tiên, Sheet, A1. Hệ số, ngưỡng cố định trong thời gian thử. Hồ sơ: /mnt/project-files/phong_do_doi_dau_24-12/.
- Căn cứ: 41.124 trận 6 giải 2005–12/2026, Claude và Codex tính riêng. Odds đã tính gần hết phong độ và đối đầu: thêm cả hai vào sau giá không giải thích thêm được gì.

| Phần | Nội dung | Trận cũ | Mốc xem lại |
|---|---|---|---|
| B1 | Cờ ăn may, chấp bàn FT: đội chọn ăn may hơn từ 0,6 bàn (10 trận, bàn trừ 0,30 × sút trúng đích) | Đội ít ăn may hơn: lệch từ 0,6 ROI −0,1% (13.120 trận), từ 1 bàn +2,1% ± 2,3 (5.415); đội ăn may từ 1 bàn −9,2% | 100 kèo dính cờ |
| B2 | Thẻ: cộng lệch đối đầu, hệ số 0,25 | Sai số ngoài mẫu 2,005 → 2,002 thẻ, rất nhỏ | 31/01/2027 |
| B3 | Góc, thẻ, chênh góc theo 30 trận co về mức giải | Ngoài mẫu so với 15 trận: tổng góc và thẻ gần như không đổi, chênh góc 3,31 → 3,27 | 31/01/2027 |
| B4 | Chấp bàn theo đội trội đối đầu ở PT, J1 | PT từ 1 bàn +4,9% (790 trận); J1 kèo thắng trận +6,0% (746) | 100 trận |

- Chạy ngược kèo thật 25/11–23/12 (64–66 kèo mỗi loại, sai số trung bình máy → bản thử): tổng góc 2,90 → 3,01; thẻ 1,61 → 1,70, có đối đầu 1,68; chênh góc 4,08 → 3,83. Chỉ chênh góc có dấu hiệu tốt hơn máy.
- L1 (bỏ 14(8), 14(8b), 20(d) ở chấp bàn): không đủ căn cứ, giữ. Nhóm bị hạ trừ nhóm giữ +2,2 / −0,4 / −1,1 điểm %, đều trong sai số; trên 817 kèo thật chỉ chạm 4 kèo chấp bàn, tránh được khoảng 1,5R.
- L2 (chuyển trọng số mẫu mục 8 sang giá): chạy lại trận cũ không khá hơn, chấp bàn −4,0% → −4,4%, Tài/Xỉu 2,5 −9,0% → −9,5%, La Liga −5,0% → −9,8%. Không đề xuất nữa.
- Trả lời mục 31(g): 71 trận có đủ đối đầu, ủng hộ −2,2R (151 kèo), phản bác +0,6R (138 kèo). Không nâng đối đầu thành tiêu chí chính.

## 16. Rà các tiêu chí còn lại (Nam 24/12/2026, Claude làm) – sửa hai lỗi máy, phần yếu ĐANG ĐO từ trận 26/12
- Căn cứ: 34.372 trận 5 giải (football-data.co.uk, đo từ 2015), 1.750 trận FotMob, 965 kèo thật trừ thẻ 27/11–23/12. Hồ sơ, mã đo: /mnt/project-files/nang_cap_tieu_chi_24-12/.
- Lỗi máy 1, đã sửa: XI chính thức có một tên viết khác (Andy/Andrew Robertson, Joe/Joseph Scally) thì cả mục 27 để trống và kèo mất Ưu tiên. 12–23/12 có 20 lượt đội bị, sau sửa ghép được 16; 4 lượt còn lại là cầu thủ J1 không có trong mẫu. `lineup.ghep_xi`.
- Lỗi máy 2, đã sửa: derby nhận theo một chữ, nên Man City–Leeds, Man City–Liverpool, Barcelona–Atlético, Celta–Alavés bị coi là derby (thẻ ×1,15), Köln–Gladbach bị sót. `rules/derby.py` đòi đủ tên.

| Tiêu chí | Trận cũ | Kèo thật ngoài La Liga (vốn 1R) | Kết luận |
|---|---|---|---|
| Chấp góc, dao động 1,3 lần | Thật khoảng 1,7, máy quá tự tin | EV từ 2%: +2,37R → +3,37R (105 kèo) | Đo song song |
| Góc H1, dao động 1,3, không kéo về mốc | Thật 1,10; kéo nửa về mốc giảm sai số | EV từ 5%: +5,48R → +4,32R | Đo song song |
| Thẻ, dao động 1,6 | Thật 1,34 (PL 1,21, PT 1,57) | EV từ 2%: +3,74R → +5,46R (66 kèo) | Đo song song |
| Trọng tài tính đủ | PL 6.994 trận: co lại theo số trận tốt hơn | +3,74R → +0,11R, ngược với trận cũ | Đo song song |
| Mục 27 hạ bậc vì đội hình yếu | Không có dữ liệu | 71 kèo bị hạ vẫn 40–27, +9,52R | Đo song song |
| Mục 8 lọc lệch, 28, 30(c), 14(1) | – | Kèo bị hạ bởi 28, 30(c), 14(1): 47 kèo, −17,05R | Giữ |
| Elo 25%, xG 50%, sân nhà 60%, lịch nghỉ, xoay tua | Đổi không có lời sau giá | Không khác biệt | Giữ |

- Mẫu kèo thật nhỏ, chưa bản nào chứng minh có lời. La Liga không tính vì đang chạy mục 44.
- Báo Nam 31/01/2027: `python3 -B rules/do_tieu_chi.py --den 2027-01-30`. Nam quyết, không tự áp.
- Chưa xử lý: tệp `rules/tinh_chat_<ngày>.json` (trận quyết định, hết động lực) không ai lập từ 28/11 nên phần đó của mục 23(c), 24 không chạy; ít trận kiểu này trong đợt thử.

### 16b. Trọng số và giới hạn lệch giá 8 điểm (Nam 24/12/2026 16:36: chỉ đo, chưa loại bỏ gì)
- Kèo thật 27/11–23/12 trừ La Liga, 562 kèo dùng 40/30/30. RR theo R đề xuất: đang chạy +49,6R; 35/35/30 +51,7R; 40/35/25 +52,8R; mọi mức giảm sâu hơn đều thấp hơn. Chênh 2–3R là quá nhỏ; 30.882 trận cũ không bản nào hơn rõ.
- Giới hạn lệch giá quá 8 điểm: 127 kèo bị hạ, 71–49, +13,7R (ROI 11%, A/B giữ lại 42%). Bỏ hẳn: RR theo R đề xuất +49,8R → +58,1R nhưng vốn 164R → 268R, ROI 30% → 22%. Nới lên 10 hoặc 12 điểm không tăng RR.
- Mục 27: 37 kèo C+ bị đẩy xuống C thắng 23–13, +8,4R; tính theo R đề xuất thì bỏ bước này không tăng RR.
- Giữ nguyên quy tắc, `rules/do_tieu_chi.py` đo từ trận 26/12 tới 30/01/2027, 31/01 báo Nam cùng các phần ở mục 16. Số liệu: /mnt/project-files/nang_cap_tieu_chi_24-12/trong_so_va_ha_bac/.

## 17. Độ tin từng loại kèo (Nam 25/12/2026 "Ý 4 ok triển khai thử") – ĐANG THỬ từ trận 26/12, chỉ hiện thông tin
- `rules/do_tin.py`: tin chốt T−20 thêm một dòng cho kèo tier B trở lên, nói loại kèo đó ở tier A/B đến nay thắng thua ra sao. KHÔNG đổi tier, R, Ưu tiên, Sheet, A1. Theo loại kèo, không theo giải.
- Căn cứ: 1.275 kèo 25/11–23/12, vốn 1R mỗi kèo (`results/do_tin_nen.json`); đã chấm lại 1.089 kèo bàn và góc từ tỉ số, số góc: lệch 0. Sau mỗi lượt chấm số tự cập nhật.

| Loại kèo | Mức | Tier A/B | Mọi tier | Mọi tier, tới 06/12 → từ 07/12 |
|---|---|---|---|---|
| Chấp bàn | CAO | 36–13, +19,4R | 116–93, +16,6R | +14,3R → +2,4R |
| Tài/Xỉu bàn | VỪA | 18–13, +5,5R | 113–98, +15,8R | +19,7R → −3,9R |
| Góc H1 | CHƯA ĐỦ SỐ | 14–4, +8,3R | 121–99, +5,4R | −7,8R → +13,2R |
| Góc cả trận | CHƯA ĐỦ SỐ | 8–9, −2,2R | 107–108, −14,1R | −14,3R → +0,3R |
| Chấp góc | THẤP | 4–15, −11,2R | 92–91, −10,5R | +0,3R → −10,8R |
| Thẻ | CHƯA ĐỦ SỐ | 3–6, −3,6R | 86–72, −1,0R | −6,4R → +5,4R |

- "Kèo bàn hơn kèo góc" KHÔNG còn đúng cho cả nhóm: từ 07/12 kèo bàn −1,5R, kèo góc +2,7R. Chỉ chấp bàn (tốt) và chấp góc (xấu) giữ cùng chiều ở A/B cả hai giai đoạn. Sai số xác suất máy so với giá chưa phân biệt được rõ ở loại nào khi tính mọi tier.
- Chấp góc A/B: 9 trong 15 kèo thua có đội khớp XI dưới 80%, nay mục 37(a) đưa về C; 10 kèo còn lại 4–6 (6 kèo không đo được XI). Mức THẤP phần lớn là số của quy tắc cũ, xem lại khi có kèo mới.
- Ngưỡng mức đặt sau khi đã thấy số liệu; cố định trong thời gian thử. CAO cần 30 kèo A/B, THẤP cần 15, cả hai phải rõ ở khoảng 95%.
- La Liga 5 kèo chính từ 23/12 chấm cách mới (mục 44) nên đếm riêng từ 0.
- Báo Nam 31/01/2027: `python3 -B rules/do_tin.py --den 2027-01-30`; xem kèo báo CAO có thật sự ăn hơn các mức khác không.

## 18. Điểm sức mạnh đội hình (Nam 25/12/2026, Claude làm) – ĐANG THỬ từ trận 26/12, chỉ hiện thông tin
- `rules/diem_xi.py`: 100đ = đội hình mạnh nhất đủ người. Mỗi cầu thủ một giá trị (giá trị chuyển nhượng, điểm trận, bàn và kiến tạo kỳ vọng, tỉ lệ ra sân); mất ai trừ phần chênh với người thay. Mô phỏng trừ tin vắng (nghi ngờ trừ nửa), khóa ở lượt phân tích. KHÔNG đổi tier, R, Ưu tiên, Sheet, A1.
- Căn cứ: 3.742 trận 7 giải, trọng số chọn trên 2025/26, kiểm trên 2026/27. Hồ sơ, mã đo: /mnt/project-files/diem_doi_hinh_25-12/.

| Hai đội lệch thêm 10đ | 2025/26 | 2026/27 | Cả hai | % khớp, cả hai |
|---|---|---|---|---|
| Hiệu xG so với giá sớm | +0,06 (t 2,6) | +0,17 (t 4,4) | +0,10 (t 4,9) | t 3,0 |
| Hiệu bàn so với giá sớm | +0,07 (t 2,0) | +0,20 (t 3,5) | +0,12 (t 3,8) | t 2,8 |
| Hiệu bàn so với giá đóng | +0,03 (t 0,7) | +0,15 (t 2,5) | +0,07 (t 2,2) | t 1,6 |

- Đưa cả hai vào cùng lúc thì % khớp không thêm gì. SA, NL, J1 yếu hơn, chưa kết luận riêng.
- Giá sau khi có đội hình (ý 3, Nam nhắc rất nguy hiểm): lệch từ 10đ thì giá đóng đã theo đúng chiều ở 55% trận. Đánh theo đội ít mất hơn ở giá đóng, lệch từ 8đ: −49,8R rồi +2,5R; chỉ trận giá đứng yên: +0,2R rồi +13,9R, sai số trùm qua 0. KHÔNG dùng chọn kèo.
- Tin vắng thật tháng 12: báo vắng chắc 689 lượt, 10 lượt vẫn đá chính; nghi ngờ 243 lượt, 40 lượt đá chính (16%), nên trừ nửa có thể còn nhẹ. Nam quyết sau khi có thêm số.
- Báo Nam 31/01/2027: `python3 -B rules/diem_xi.py --den 2027-01-30`.
- Kết hợp % khớp với điểm (Nam 25/12 "vẫn kết hợp với % khớp"), 2.340 trận: trộn hai số thành một điểm thì đoán kém hơn điểm riêng (sai số xG mùa kiểm: điểm 1,329; trộn 75/25 1,332; trộn 50/50 1,336; % khớp 1,342), vì hai số trùng nhau nhiều (tương quan 0,81). Vì vậy giữ hai số riêng và đọc chung bằng nhãn `diem_xi.ket_hop`. Theo nhóm, xG so với kỳ vọng giá sớm: khớp từ 80% +0,05 (1.458 lượt đội); khớp dưới 80% mà điểm giữ +0,01 (2.395); khớp dưới 80% và điểm tụt mạnh −0,12 ± 0,07 (827), hai mùa cùng chiều.
- Mốc tụt mạnh: trận cũ −20đ, bản chạy thật −12đ, vì trận cũ thiếu tin vắng nên điểm tụt lớn hơn (giữa −12 so với −8); hai mốc cùng ứng khoảng một phần sáu lượt đội. Kèo thật 19–22/12 mới 31 trận, chưa đủ kết luận.

## 19. Dịp Giáng sinh (Nam 26/12/2026) – chỉ cảnh báo, không đổi quy tắc
- 20 mùa Ngoại hạng Anh 2005/06–2025/26 (bỏ 2020/21), 26/12: 160 trận so với 2.660 trận nền. Bàn 2,77 và 2,73; góc 10,94 và 10,75; thẻ 3,64 và 3,65: không khác ngày thường.
- Chủ nhà 18/12–04/01 (739 trận) thắng 41,0%, giá ngụ ý 44,0%; chấp chủ nhà −10,4% vốn, chấp khách +2,2%. Đầu tháng 9 cũng lệch gần vậy (−8,8%), Championship cùng dịp không có, nên chưa dùng chọn kèo.
- Rủi ro thật nằm ở đội hình: ốm lây, kỷ luật, xoay tua, treo giò. Danh sách soi và số liệu: /mnt/project-files/giang_sinh_26-12/.

## 20. Kèo Tài vào trận câm rồi ra Xỉu (Nam 24–28/12/2026) – ĐANG GHI SỔ từ trận 28/12, không đổi quy tắc
- Nam hỏi cách tránh kèo báo Tài mà trận tịt hoặc ghi sớm rồi im. Đã thử trên 47.470 trận 12 giải (football-data.co.uk, 2015–12/2026): lọc theo giá, phong độ, sút, góc, bàn hiệp 1, thời tiết, ngày nghỉ và 13 mô hình. Không cách nào chỉ ra trước được trận câm.
- Cách khá nhất (hồi quy trên giá chốt và 13 số đo sút, góc, bàn), thử theo từng mùa, chỉ dùng số trước trận, kèo Tài EV từ 5% ở vùng giá cân, 2.444 kèo: nghi 907/1.336 kèo câm (68%) nhưng cũng nghi 709/1.108 kèo thắng (64%).
- Đổi các kèo bị nghi sang Xỉu ở giá chuẩn: 12 giải +4,6% (1.616 kèo, z 2,0); riêng PL, BL, SA, PT, NL +2,4% (805 kèo, z 0,7); mùa 2026/27 −17% (34 kèo). Không giới hạn vùng giá thì 12 giải +1,5%, 5 giải +1,2%. Số +5,1% và +9,0% nói trước đó là trên vùng đã chọn sau khi nhìn kết quả, không dùng làm căn cứ.
- Điều chắc hơn: máy báo Tài càng mạnh càng hay lỗ. Tài EV từ 5% lỗ khoảng 8% (12 giải), Tài EV dưới 5% lỗ khoảng 3%.
- Kèo thật 05–26/12 (PL, LL, BL): 37 kèo soi được, nghi 4/17 kèo câm và 7/17 kèo thắng.
- Đang làm: `rules/soi_tai.py`, ket_qua.py in số đếm kèo câm mọi tab sau mỗi lượt chấm. Đủ 50 kèo câm thì chạy `python3 -B rules/soi_tai.py`, báo Nam NGAY ở chat chính, không chờ 31/01/2027 (Nam 28/12). Báo lãi lỗ trên mọi kèo Tài cùng thời gian, gồm cả kèo thắng. Không đưa gợi ý đổi sang Xỉu vào tin chốt. Số liệu và mã thử: /mnt/project-files/tim_loc_tai_xiu_28-12/.

## 21. Giá vào so với giá đóng (Nam 28/12/2026 "Chạy thử đi") – ĐANG THỬ, chỉ để đo
- 25/11–27/12, kèo bàn tier A/B lần chốt cuối, giá đóng bet365 đúng mốc: 85/89 kèo, giá vào kém giá đóng (đã bỏ biên) 2,7% (95% −3,8 … −1,6), 19 kèo tốt hơn giá đóng; cửa ngược kém 3,1%; C+/C kém 2,5%. RR 1R của chính các kèo đó +23,7R: hai thước đo trái nhau, chưa đủ mẫu.
- Bet365 so với trung bình thị trường (104 kèo) và Pinnacle (26 kèo) lệch trung bình 0,1 điểm %. Góc, thẻ không có giá đóng nên từ 29/12 chụp Pinnacle 2 phút và 1 phút trước giờ đá (`khuon/chup_gia.py --gio-da`).
- Hồ sơ, mã đo: /mnt/project-files/gia_dong_28-12/. Báo 31/01/2027: `python3 -B rules/do_luong.py 2026-12-29 2027-01-30`, mục 4. KHÔNG dùng chọn kèo.

## 22. Quant B chạy thử (Nam 28/12/2026 "Phần này cho chạy thử trước", "ghi riêng biệt thành Quant B chạy thử") – ĐANG THỬ từ trận 29/12, chỉ trên giấy
- Vì sao: 148 kèo A/B 25/11–28/12 lãi 18,7R (1R mỗi kèo) nhưng chấp bàn +20,0R, các loại khác −1,3R; giá chấp bàn từ lúc phân tích tới giờ đá dịch về phía máy 1,5% (95% −0,3 … 3,5), thấp hơn 2,1% nhà cái ăn. Chưa chứng minh được lợi thế.
- Cửa 1: 150 kèo chấp bàn đầu tiên, mọi tier, EV từ 2%, đủ 9 tab (Nam 28/12 15:39 thêm La Liga, trước trận đầu tiên của đợt thử); giá vào và giá sát giờ đều Pinnacle, cùng mốc. Độ lệch chuẩn 6,8%: giá dịch thật 2% thì khoảng 95% khả năng nhận ra, 1% thì 43%, không có gì thì qua nhầm 2–3%. Hạn 28/02/2027.
- Cửa 2: 200 kèo mới sau cửa 1, giá vào tốt hơn giá công bằng sát giờ. Cửa 3: 500 kèo vào mức nhỏ, có sổ riêng do Nam quyết khi tới bước đó, KHÔNG lấy số từ tab 'Kèo đã vào' (Nam 28/12 16:36). Lãi lỗ không làm điều kiện vì cần khoảng 17.000 kèo mới thấy lợi thế 2%.
- Bản giấy chọn khi EV từ 2% sau khi chỉ tin máy một nửa phần lệch khỏi giá. Mức một nửa là chọn trước, vì số đo cũ là 52% cho cả máy nhưng dao động rất rộng (−33 … 143) và có thể bằng 0. Áp ngược kèo cũ: 103/195 kèo chấp bàn được chọn, khoảng 13–28 kèo mỗi tuần đủ trận.
- Thử lại trên 11 trận 26–28/12: chấm khớp kết quả đã lưu 11/11.
- Báo cáo: "Phân tích bóng đá A1 theo hướng quant: báo cáo tổng hợp". Hồ sơ, mã: /mnt/project-files/quant_28-12/.

## 23. Quant B, đủ loại kèo (Nam 28/12/2026 14:31–15:06: mỗi loại kèo một cách tính riêng, thử các mô hình định lượng trên trận cũ; "cứ chạy thử đã") – ĐANG THỬ từ trận 29/12, chỉ trên giấy
- Thử 9 mô hình bàn thắng trên 41.212 trận, 16 giải, 07/2019–12/2026 (Elo, pi-rating, Dixon–Coles, Dixon–Coles theo cú sút, hai bộ lọc Kalman, hồi quy gộp, học máy LightGBM, trung bình): không cái nào đoán hơn giá mở Pinnacle; vào theo chúng tại Pinnacle lỗ 2,5–4,4% ở chấp bàn, 4,0–7,9% ở Tài/Xỉu. Vì vậy chấp bàn và Tài/Xỉu lấy giá Pinnacle làm giá hợp lý, lời đến từ mua ở nhà trả cao hơn.
- Vào sát giờ, giá cao nhất thị trường hơn giá hợp lý từ 2%: chấp bàn +2,0% (95% 0,2 … 4,0; 8.649 kèo), Tài/Xỉu +2,3% (0,2 … 4,8; 8.980 kèo). Ngưỡng 1% chỉ +1,3% và +1,8%, sát 0. Số này lấy giá cao nhất trong rất nhiều nhà, bốn nhà đang dùng sẽ ít kèo hơn.
- Dự đoán giá chạy từ mở tới đóng có tác dụng nhưng chỉ dùng được khi vào sớm, Nam chọn vào T−20 nên không dùng.
- BTTS và kèo hiệp 1: nửa giá Pinnacle, nửa suy từ giá cả trận; hệ số học trên 35.448 trận. Góc: hồi quy Poisson trên góc và cú sút 15 trận cộng giá bàn, học trên 38.967 trận, tương quan với góc thật 0,16 (tổng) và 0,40 (chênh lệch).
- Chạy lại luật đã khóa trên 132 trận 25/11–28/12, chỉ giá Pinnacle: góc cả trận 12 kèo +0,37R, chấp góc 14 kèo −0,51R, góc H1 15 kèo +5,92R. Quá ít để kết luận. Góc H1 lấy nửa số của máy hiện tại nên không phải số độc lập.
- Soi thử 131 trận sắp đá 28/12: 10 kèo chấp bàn, 8 kèo Tài/Xỉu từ 2%, khoảng một phần bảy số trận có kèo; kèo bàn H1 1 kèo, BTTS 0. Góc hiệp 1, BTTS nhiều khả năng không đủ 150 kèo trước 28/02/2027.
- Lọc giá gãy: bet365 có lúc để sót một mốc chưa sửa (Benfica – Sporting Tài 2,75 @1,90 trong khi Tài 3 @1,88), nhìn như lời 9%; máy bỏ mốc lạc quá 3 điểm so với các mốc khác của chính nhà đó.
- Điều kiện đi tiếp (Nam 28/12 15:34, đặt trước trận đầu tiên): 150 kèo tự lọc đầu tiên có lời. Lãi lỗ của 150 kèo dao động khoảng ±16% nên có lời vẫn có thể do may; vì vậy luôn báo kèm giá vào so với giá sát giờ. Tốc độ khoảng 0,15–0,25 kèo mỗi trận.
- Hồ sơ, mã nghiên cứu: /mnt/project-files/quant_28-12/thu_mo_hinh/.
- Ghi tab sau mỗi lượt (Nam 28/12 16:00): kèo dự kiến, kèo T−20, kèo rung giờ nghỉ, kết quả, RR ngày, RR tuần, gom qua kho chung /mnt/project-files/quant_b_tab. Kèo rung lấy từ sổ `results/rung` (giá Pinnacle live, giá hợp lý theo mục 45, EV từ 2%, bỏ thẻ), có bộ 150 kèo riêng, xét một lần như kèo T−20 (Nam 30/12 06:53); không gộp hai bộ vì hai cách tính khác nhau, bên lời sẽ che bên lỗ.
- Một tab (Nam 28/12 16:30): phần đo chấp bàn mục 22 gộp vào tab 'Quant B chạy thử' (sheetId 212), chỉ đổi chỗ hiện; luật, hai sổ và hai mốc 150 kèo vẫn riêng.

**Tuổi giá Pinnacle (Nam 29/12/2026 02:03–02:04: "Vậy ko cách nào lấy sát giờ đá đc à", "Ok làm thử đi đã").** Trang Pinnacle công khai giữ một bản khoảng 15 phút, trong khi 1xBet và Stake gần như không trễ. Lời dự kiến chỉ khoảng 2%, nên giá Pinnacle lệch một điểm phần trăm là đủ tạo ra lời giả. Cách miễn phí đang thử: so trang cả giải với trang riêng của trận, lấy bản mới hơn; lúc chốt giá cũ quá 3 phút thì đợi bản mới tới T−18, không kịp thì không vào. T−18 vì bản lấy muộn hơn còn giữ tới giờ đá, làm hỏng ảnh giá sát giờ. Sổ `results/quant_b2.json` ghi `tuoi` (giây, lúc vào), `bo_cu` (kèo đã bỏ vì giá cũ), `dong_tuoi` (giây, giá đóng); ảnh giá đóng ghi `moc` và giá 1xBet, Stake (`khac`). Sau khoảng 30 trận: xem bao nhiêu trận không kịp và giá đóng cũ bao lâu, rồi mới xét có cần mua nguồn giá. Kèo Marítimo – Braga khóa trước quy định này nên giữ nguyên, không có số tuổi.

## 24. Giá chạy, ba dấu hiệu (Nam 28/12/2026 12:50–21:01) – ĐANG THỬ từ trận 29/12, chỉ lượt chốt T−20, chỉ theo dõi
- Nam hỏi kèo trùng kịch bản cũ có chặn được cú lừa không, rồi bảo truy ngược: lấy kèo đặc biệt, tra tin trước trận, đối soát với giá và kết quả. Kèo trùng kịch bản (855 cặp) cùng kết quả 50,8%, ngang may rủi, nên không dùng.
- Giá 1X2 bet365 từ lúc mở tới giờ đá, kèo chấp bàn cả trận 25/11–28/12, vốn 1R mỗi kèo. A/B (54 kèo đủ giá mở): chạy về phía mình từ 3 điểm 14–2 (+9,6R), gần yên 13–5 (+6,8R), chạy ngược 9–6 (+2,5R). Mọi tier: về 35–13, yên 41–43, ngược 38–38.
- So với số người vắng (trận từ 05/12, mọi tier): chạy ngược mà đội mình vắng nhiều hơn từ 2 người 13–8; chạy ngược mà số vắng không giải thích được 8–17, gần hết là C/C+ (A/B chỉ 2 kèo, 1–1). Đếm đầu người bỏ sót chất lượng: Union Berlin 1–5 Hoffenheim vắng 7–6 nhưng Union mất gần cả hàng thủ.
- Trang giá không lưu lịch sử của một số ô; ô đó KHÔNG có nghĩa là đứng yên (24/32 ô kiểm chéo với football-data đã đổi giá). Bộ máy suy từ hai cửa kia, thiếu hai cửa thì dùng BetMGM, vẫn thiếu thì báo chưa kiểm được.
- Trận cũ: 41.170 trận từ 2019/20, đi theo giá từ 8 điểm +2,8% (481 trận), dưới mức đó lỗ cả hai phía; 824 trận 24/11–28/12 ngoài danh sách chỉ huề hoặc lỗ nhẹ. Vì vậy chỉ là dấu hiệu soi lại, không dùng để chọn hay bỏ kèo.
- Mẫu nhỏ, tìm ra sau khi biết kết quả. Tài/Xỉu và chấp góc không có dấu hiệu này. Hồ sơ, mã: /mnt/project-files/kich_ban_trung_28-12/. 
- Nhãn (Nam 28/12 21:06 "Đáng xem cho tín hiệu tốt còn Cẩn thận cho tín hiệu xấu"): dấu hiệu 1 Đáng xem (35–13, +17,1R), dấu hiệu 2 Cẩn thận (8–17, −9,0R), dấu hiệu 3 Đáng xem (13–8, +4,8R; yếu nhất, A/B mới 2 kèo). Số mọi tier trước 29/12, vốn 1R mỗi kèo; dấu hiệu 2, 3 chỉ tính trận từ 05/12 có danh sách vắng. Nhãn giữ cố định tới khi đủ 50 kèo.
- Đợt thử (Nam 28/12 21:01): 50 kèo tier B trở lên đầu tiên trùng một trong ba dấu hiệu, xét một lần, rồi báo Nam ngay: `python3 -B rules/gia_chay.py`. Tốc độ cũ: 22 kèo (tính tới T−20) đến 34 kèo (tính tới giờ đá) trong gần 5 tuần, nên 50 kèo khoảng 2 tháng. Dưới 20 kèo mỗi dấu hiệu thì chưa kết luận riêng từng dấu hiệu.

## 25. Phân loại kèo trước trận: lợi thế giá, nghi bịp, nghi ăn may, kèo mù (Nam 29/12/2026) – ĐANG THỬ, Nam 29/12 16:38 "Ok ghi vào": hiện nhãn nghi dưới kèo tier B trở lên từ trận 30/12, xét cùng 150 trận ở mục 27
- Luật khóa trước khi xem đợt kiểm; ngưỡng đặt trên mùa 2019–2023, kiểm trên 2024–12/2026 và 2005–2018, 18 giải, 98.581 trận đủ số liệu. Claude và Codex tính riêng, khớp chiều ở mọi ô, lệch lớn nhất 0,6 điểm % ở các nhóm chính.
- Lãi lỗ vốn 1R (đặt ngưỡng / kiểm 2024–26 / kiểm 2005–18): không nghi −3,4 / −3,9 / −4,6%; chỉ nghi bịp −5,3 / −5,3 / −4,1%; chỉ nghi ăn may −7,3 / −2,5 / −7,5%; dính cả hai −8,4 / −8,7 / −9,9% (3.546 kèo ở hai đợt kiểm, −9,7%, 95% −12,6 … −6,6).
- Theo tiêu chuẩn khóa trước, từng nhãn riêng KHÔNG ĐẠT ở cả hai đợt kiểm. Dính cả hai kém hơn hẳn khi gộp hai đợt (−5,3 điểm, 95% −8,3 … −2,3) nhưng đó là phép thử phụ; riêng 2024–26 khoảng 95% còn chứa 0.
- Không nghi vẫn lỗ bằng tiền nhà cái ăn: nhãn giúp tránh, không tạo lời. Chỉ mua giá cao hơn giá hợp lý từ 2% có lãi: +4,8% (2.461 kèo 2024–26, 95% 1,0 … 8,5), tách riêng chấp bàn, Tài/Xỉu thì khoảng 95% đều chứa 0; lấy giá cao nhất của nhiều nhà nên thực tế thấp hơn. Bet365 một mình chỉ 0,5% số cửa đạt mức này.
- Kèo thật 25/11–29/12: 145 kèo A/B có giá hai cửa, trung bình −4,0% so với giá hợp lý, 0 kèo đạt 2%. Chấp bàn A/B nghi bịp 10–6 (+2,0R, 17 kèo), không nghi 20–6 (+12,3R, 28 kèo). Nghi ăn may chỉ 9 kèo, 8–1, ngược chiều trận cũ. Mẫu quá nhỏ.
- Góc, thẻ, BTTS, kèo hiệp 1 không có giá cũ để thử nên không gắn nhãn. Chạy tay: `python3 -B rules/loai_keo.py <ngày>`. Luật, mã, số liệu: /mnt/project-files/phan_loai_keo_29-12/.
- SỬA SAU QC (29/12): (a) Football-Data báo giá Pinnacle của họ trễ từ 23/07/2025. Tách theo ngày đó, nhóm lợi thế giá ≥ 2%: chỉ Pinnacle +5,7% → −0,4%; chỉ Betfair Exchange +5,4% → +11,4%; trung bình thị trường +6,0% → +9,0%. Số +4,8% ở trên là số trộn. Từ nay không lấy Pinnacle của Football-Data sau ngày đó làm giá chuẩn. (b) "0/145 kèo đạt 2%" không đo được máy đoán giỏi hay kém, vì giá vào và giá chuẩn cùng nguồn. (c) `ps` của máy đếm thấp ở mốc phần tư, khác luật khóa; loai_keo.py đã đếm lại từ mẫu trận. Chấp bàn A/B: lệch giá 13–6, không lệch 11–3, 9 kèo thiếu mẫu (thay 10–6 và 20–6).

## 26. Góp ý của bên QC cho phần phân loại kèo (Nam 29/12/2026) – đã phản biện, chỉ đo, không đổi quy tắc
- Lệnh đo: `python3 -B rules/do_qc.py` (chỉ đọc). Tới 29/12, 810 kèo trừ thẻ, 20 ngày: sai số máy trừ giá +0,3 phần nghìn (95% −3,2 … +4,7); chấp bàn −0,1 (−11,5 … +12,7). Máy đúng hoàn toàn mỗi khi lệch giá cũng cần khoảng 1.600–2.000 trận mới nhận ra, nên phép thử chính vẫn là Quant B (giá vào so với giá sát giờ, 150 kèo). Riêng 26 kèo chấp bàn A/B máy đoán tốt hơn giá −29,2 (95% −46,7 … −12,6), một trong nhiều nhóm nhỏ nên chỉ theo dõi. Claude và Codex tính riêng, khớp.
- EV đủ năm trạng thái: 652 kèo dựng lại được, trung bình 4,10% → 4,09%, 3 kèo đổi phía ở mốc 5%, không có A/B. Không phải nguồn lỗi.
- MỐC PHẦN TƯ: `model.rate` tính nửa thắng 0,5, nửa thua 0 trên cả lượt nên hai cửa đều bị thấp. 85 kèo chấp bàn: phong độ 55,8% → 61,7% nếu đếm theo tiền thu về, EV 6,5% → 8,3%, 10 kèo tier C vượt mốc EV 5%. 63 kèo có kết quả: đếm lại chưa đoán tốt hơn (+1,1; 95% −1,6 … +4,2). CHƯA sửa bộ máy (khóa quy chuẩn), đo tiếp, 31/01/2027 báo Nam quyết.
- Phong độ điều chỉnh theo đối thủ, mức chuyển hóa sút riêng từng giải từng mùa: thử trên 18 giải, 2024–26 khoảng 95% đều chứa 0, không hơn cách đang dùng. Không xây.
- Báo cáo: "Phản biện bản QC: thống kê và phân loại kèo". Hồ sơ, mã: /mnt/project-files/phan_loai_keo_29-12/qc/.

## 27. Giá tối thiểu dưới kèo (Nam 29/12/2026 16:35 "Ok phần này chạy thử trên 150 trận") – ĐANG THỬ từ trận 30/12, chỉ hiện thêm thông tin
- `rules/gia_toi_thieu.py`: kèo chấp bàn, Tài/Xỉu bàn cả trận. Mức vào = giá Pinnacle bỏ biên × 1,02, làm tròn lên; so với giá cao nhất ở Pinnacle, 1xBet, Stake, bet365. Căn cứ: mục 25, 26 (mua giá cao hơn giá hợp lý là nhóm duy nhất có lãi trên trận cũ).
- Hiện dưới kèo tier B trở lên ở tin phân tích và tin chốt; hồ sơ lượt chốt giữ `gia_tt` cho mọi tier để chấm. Không đổi tier, R, Ưu tiên.
- Luật khóa: 150 trận đầu tiên đã chấm có ít nhất một kèo so được giá lúc chốt, xét một lần, lãi lỗ 1R ở giá cao nhất lúc chốt, đủ giá so với chưa đủ giá, tách tier. Thử lúc 16:40 29/12 trên trận 30–31/12: 0/26 kèo đủ giá, nên nhóm đủ giá có thể rất ít sau 150 trận; ít hơn 50 kèo thì không được kết luận lời lỗ, chỉ nêu tỉ lệ kèo đủ giá.

## 28. R thử: kèo nên giảm hay giữ R (Nam 29/12/2026 16:29–16:53) – ĐANG THỬ từ trận 30/12, chỉ hiện thêm R thử cạnh R đề xuất
- Mục tiêu của Nam: nhận ra từng kèo có vấn đề để giảm R, kèo có lợi thế thì giữ hoặc tăng, không giảm đồng loạt. Luật bảy dấu hiệu khóa 29/12 trong đầu `rules/nhan_r.py`.
- Trên 471 kèo cũ có R (25/11–29/12, trừ thẻ; 415 mức R là dựng lại), Claude tính, vốn 1R: A/B nhiều điểm tốt 24–11 (+11,5R), bình thường 31–28 (−0,1R), nhiều điểm xấu 2–8 (−6,2R). Codex tính riêng cùng chiều, nhóm xấu A/B 6 kèo (khác ở cách đọc giá khi đổi mốc và kèo thiếu hồ sơ).
- CHƯA đủ căn cứ: mọi tier chênh tốt trừ xấu +6 đến +8 điểm %, may rủi khoảng 30–35%. 10 kèo xấu A/B gồm 4 kèo EV từ 15% đêm 27/11 và 6 kèo chấp góc, hai lỗi đã siết sau đó. Từ 14/12 nhóm tốt A/B chỉ 6–5. Cờ odds lạ và loại kèo một phần tìm ra từ chính các kèo này. Riêng dấu hiệu D4 (đội hình, lối đá, phong độ 5 trận) đi NGƯỢC dự kiến ở cả hai giai đoạn (Codex: −13 điểm %, khoảng 95% −37 … +9); giữ trong luật vì đã khóa, bảng 150 trận tách riêng từng dấu hiệu để soi lại.
- Vì vậy tin chỉ giảm hoặc giữ, KHÔNG tăng R; bản tăng 1/4 cho kèo nhiều điểm tốt và bản thêm trần 15R một đêm chỉ đo trong sổ. Kèo A/B gần đây hiếm khi bị giảm vì điều kiện lên A/B đã lọc phần lớn điểm xấu.
- Tiêu chuẩn khóa trước, xét một lần ở 150 trận đầu tiên có kèo tính: GIẢM cần từ 30 kèo nhiều điểm xấu (mọi tier), lỗ, may rủi không quá 5%; TĂNG cần từ 30 kèo A/B nhiều điểm tốt, lãi, may rủi không quá 5% (xáo nhãn trong từng ngày). Không đạt thì không đề xuất đổi R theo hướng đó.
- Hồ sơ, mã đo: /mnt/project-files/quan_ly_rui_ro_29-12/r_thu/.

## 29. Biến động giá ảnh hưởng tới kèo ra sao (Nam 30/12/2026 00:43) – ĐANG THỬ từ trận 31/12, chỉ theo dõi
Đo trên lịch sử giá OddsPapi của 232 trận đã phân tích (24/11–27/12), 1.124 kèo máy, giá trung vị bảy nhà hay đổi giá sớm. Claude và Codex viết hai bộ mã riêng, phần trước trận ra cùng kết quả; phép chấm khớp sổ máy 1.115/1.115 kèo. "Điểm" là điểm % khả năng ăn theo giá.
- Trước trận, toàn thị trường: giá chạy bao nhiêu thì khả năng ăn nhìn chung đổi gần theo bấy nhiêu, nhưng lúc mình thấy thì giá đã tính vào rồi. Từ 24 tiếng tới T−20, chạy từ 5 điểm: khả năng ăn theo giá 50 lên 57, ăn thật 54,7% (khoảng 95% 44,8–64,9). Vào theo hướng chạy ở giá cuối: −0,020R mỗi kèo (−0,077 … +0,035). Không có ô nào lời rõ.
- Kèo máy, chấp bàn cả trận, 24 tiếng tới T−20: giá chạy về phía mình +0,205R mỗi kèo (108), chạy ngược −0,073R (117), chênh 0,278R (0,039 … 0,509), cùng chiều ở hai nửa thời gian. Chấp góc cũng chênh 0,340R. Tài/Xỉu bàn, Tài/Xỉu góc, góc H1: chưa thấy. Gộp năm loại còn chứa 0, và khi chỉ giữ kèo có giờ giá không muộn hơn T−20 thì chênh gộp gần bằng 0. Có khoảng 1.400 phép so sánh nên vài khoảng không chứa 0 có thể do may.
- Giờ nhảy: 58% số lần nhảy của chấp bàn và 45% của Tài/Xỉu bàn trong 3 tiếng cuối rơi vào T−80 tới T−50 (rải đều thì chỉ 17%), trùng lúc thường ra đội hình. Kèo góc nhảy trong 20 phút cuối. Đội vắng nhiều trụ cột hơn thì giá giảm trung bình 0,7 điểm (36 trận).
- Trong trận (đo lại bằng `rules/bien_dong.py` trên 119 trận): một bàn trong 30 phút đầu đổi giá chấp và giá Tài/Xỉu khoảng 21 điểm, phút 31–60 khoảng 25 điểm; thẻ đỏ khoảng 12–23 điểm nhưng chỉ có 9 lần. Kèo chấp của máy bị thủng lưới trước trong 30 phút đầu: giá còn cho 32%, ăn thật 29% (34 kèo). Codex, đủ 230 trận: bị dẫn trong 15 phút đầu ăn 32,6% (19,8–46,2) trên 50 kèo; Xỉu gặp bàn trong 15 phút đầu ăn 28,6% (48 kèo).
- Nhảy không có bàn hay thẻ đỏ: CHƯA thấy báo trước bàn trong 10 phút sau (chấp 7,1% so với 11,5% lúc bình thường; Tài/Xỉu 78,7% so với 78,0%); phần lớn là giá Xỉu rơi theo giờ.
- LƯU Ý khi đọc giá trong trận: nhà cái tính mốc chấp từ tỉ số lúc đó, không từ 0–0. Kèo −0,5 đang dẫn 1–0 phải xem mốc +0,5.
- Nguồn đứng giá (30/12/2026, theo mục 31): từ một tiếng trước giờ đá trở đi, nhà nào quá 60 phút không đổi giá kèo nào thì nhật ký không lấy nhà đó.
- Đo tiếp trên trận thật: sổ `results/bien_dong.json`, xét một lần ở 150 trận đầu, tách tier B trở lên với C+/C.
- Đã gỡ mục NHIỀU NHÀ (so nhà nào trả cao hơn, PR 294): sai ý Nam. Số đo cũ của phần đó vẫn giữ ở /mnt/project-files/do_gia_29-12/lai_lo/.
- Hồ sơ, mã đo, báo cáo đủ bảng: /mnt/project-files/do_gia_29-12/bien_dong/.

## 30. Đội đủ người lại bị coi là "thiếu nguồn lực lượng" (30/12/2026, Benfica – Sporting, lượt chốt) – CHỈ GHI NHẬN, chờ Nam quyết, không đổi quy tắc
- FotMob bỏ hẳn mục `unavailable` của Benfica (đội không có ai vắng), gói Anti ghi cả ba người từng đau đều trở lại (`in`), không ai `out`. Mục 7 chỉ coi là đủ nguồn khi có danh sách `unavailable`, kể cả danh sách rỗng, nên cả trận về C theo mục 0(l).
- Hậu quả lượt này: Sporting +2,5 góc @1,826 công thức B xuống C, 0R; Tài 3 bàn @1,917 còn 0R. Theo dõi kết quả hai kèo này và đếm thêm các trận gặp cùng tình huống.
- Riêng J1 đã có cách "nhóm đã rà không có ai = xác nhận không có" (A1 33(g)). Có nên áp cho các tab khác ở lượt T−20 khi đã có đội hình chính thức hay không là việc Nam quyết.

## 31. Quant B so giá 18 nhà (Nam 30/12/2026 14:40–15:11: "Nếu chỉ lấy pinacle làm mốc rồi đi so vs các nhà cái khác thì thật sự đủ để phân tích ko", "ok làm đi") – ĐANG THỬ từ trận 31/12, chỉ trên giấy
- Lấy giá: một lượt OddsPapi trả về mọi nhà (thử thật Coventry – Brentford 30/12: 1 lượt, 290 nhà). Tháng 12 phân tích 161 trận trong 27 ngày, khoảng 185 trận mỗi tháng, thêm khoảng 20 lượt lấy lịch; gói miễn phí 250 lượt vừa đủ, tháng dày trận có thể hết.
- Đo trên lịch sử giá 232 trận 24/11–27/12, giá lúc T−20, vốn 1R, khoảng 95% lấy mẫu lại theo trận, đã bỏ nhà quá 60 phút không đổi giá: 18 nhà 320 kèo, +11,8% (−1 … 25), giá vào hơn giá sát giờ 2,9%; ba nhà cùng cách lấy giá 77 kèo, −1,6% (−27 … 24), 2,6%. Dòng ba nhà không giống hẳn cách cũ vì kèo góc của cách cũ còn dùng nửa mô hình góc.
- Bốn loại kèo bàn có hai mốc (84 kèo): +1,4% (−21 … 25), hơn giá sát giờ 3,5%. Sáu loại BTTS, góc chỉ dựa vào Pinnacle (236 kèo): +14,8% (1 … 31), hơn giá sát giờ 2,7%. Phần lời thật còn dao động rất rộng, số đáng tin hơn là giá vào so với giá sát giờ.
- Khi giá giữa của sáu nhà khác lệch Pinnacle lúc T−20, Pinnacle đi về phía đó 0,41 phần chênh (0,23–0,59), chiều ngược lại 0,25 (0,08–0,44): không nên tin riêng Pinnacle khi có mốc thứ hai. Góc và BTTS chỉ 30/232 trận có đủ nhà châu Á nên đành dùng một mốc.
- GIÁ ĐỨNG IM: từ chiều 29/12 giá CMD368 trên OddsPapi không đổi 206–326 phút ở năm trận, sinh ra 7 kèo lời dự kiến 2–7% không có thật (chấm lại còn ra +4,99R). Trên 232 trận trước đó CMD368 không sinh kèo nào. Vì vậy có luật 60 phút; siết 30 phút hay nới 120 phút kết quả gần như nhau.
- Chạy lại 8 trận 28–29/12: cách cũ vào 3 kèo, thắng cả 3, +2,92R; 18 nhà 5 kèo, 3 thắng 2 thua, +1,83R. Quá ít để so. Hai kèo góc của cách cũ do mô hình góc chọn, giá Pinnacle không ủng hộ, nên cách mới không có hai kèo này.
- Cách cũ ghi sổ ngầm tiếp từ 3/150 (`results/quant_b2.json`) để so hai cách trên cùng các trận. Nhiều kèo cùng một trận thì thắng thua đi theo nhau, nên khoảng tin cậy luôn lấy mẫu theo trận.
- Mã đo: /mnt/project-files/quant_b_18/do_30-12/. Dữ liệu: /mnt/project-files/do_gia_29-12/tho/.

## 32. LỖI MÁY 31/12: KHUNG CHỐT SAU SO NHẦM GIÁ CỦA KHUNG TRƯỚC (đã sửa)
- Mỗi lượt chốt lấy giá Pinnacle mới cho CẢ giải và ghi đè, nên trận khung sau cùng giải bị mất giá lúc phân tích: 03:15 31/12, Villa – Liverpool bị so với giá 02:04 thay vì giá lúc phân tích. Mục 14(1) vì vậy có thể bỏ sót kèo bị giá đi ngược.
- 31/12 đã trả lại giá lúc phân tích và chạy lại trước khi báo Nam, không kèo nào đổi tier.
- Sửa: `khuon/chot.py` giữ giá đang có của trận ngoài khung; ca kiểm mục 14. Chỉ sửa lỗi máy, không đổi quy tắc, A1.
- Các ngày trước 31/12 có hai khung chốt cùng giải CHƯA rà lại.

## 33. Price action áp vào giá kèo (Nam 01/01/2027 00:00–00:24) – ĐANG THỬ phần phá vỡ giá từ trận 02/01/2027, hiện trong tin chốt, ghi sổ sau trận
- Luật khóa trước khi đo. Đợt 1: 232 trận đã phân tích (24/11–26/12/2026). Đợt 2: 400 trận khác bốc ngẫu nhiên từ PL, LL, BL, SA, PT, NL (01/01–23/11/2026), xét một lần. Chấp bàn và Tài/Xỉu bàn cả trận, giá đổi sang khả năng ăn đã bỏ biên. Codex viết mã riêng, các số chính trùng.
- Chín mẫu kinh điển (xu hướng đỉnh đáy, phá vỡ, phá vỡ giả, hỗ trợ kháng cự, pin bar, nhấn chìm, hồi trong xu hướng, cao trào, quán tính): giá vào ở Pinnacle đều kém giá sát giờ 1,9–3,2% ở cả hai đợt. Xu hướng đỉnh đáy +0,172R đợt 1 còn +0,013R (−0,083 … +0,113) đợt 2. KHÔNG dùng.
- Phá vỡ vùng đi ngang 6 giờ (cao tối đa 3 điểm) đi tiếp 56,7% / 55,3% (khoảng 95% đợt 2 52,0–58,6), đồng xu 48,3 / 50,9%; trong T−90 tới T−40 là 63,7 / 58,9%. SBOBET, SingBet đều không theo: 53,0 / 51,5%; cả hai theo: 57,4 / 60,8%. Ngược câu "80% phá vỡ thất bại" của Al Brooks.
- Hỗ trợ kháng cự, Fibonacci, hai nhịp bằng nhau: không khác mức ngẫu nhiên ở cả hai đợt. Chờ giá hồi 0,03 từ T−60 không hơn vào ngay (−0,05%, 232 trận).
- Kèo máy có cấu trúc giá thuận lúc T−20 +0,224R (97), ngược −0,021R (72), chênh 0,245R (−0,007 … +0,500), 232 trận: CHƯA đủ để dùng, ghi sổ tiếp, cần khoảng 350 kèo mỗi nhóm.
- Phần ĐẠT: Pinnacle nhảy từ 1,5 điểm trong 15 phút (T−90 tới T−40) mà một trong năm nhà 1xBet, Stake, SBOBET, SingBet, Betano còn giá cao hơn giá hợp lý từ 2%. Giá vào so với giá sát giờ: đợt 1 +4,85% (3,77 … 5,96), 86 kèo, +0,195R; đợt 2 (250 trận) +4,58% (3,12 … 6,35), 65 kèo, +0,264R (0,033 … 0,484). Nhà đó hạ giá trong 15 phút sau: 83% / 91%. Codex tính riêng đợt 2 ra cùng 65 kèo, +4,58%; tính cả 7 kèo thiếu giá sát giờ thì lãi +0,242R (0,013 … 0,459); chỉ lấy giá mới đổi trong 10 phút +4,71%, vào trễ 5 phút +5,45%, bỏ SingBet và SBOBET +3,97%.
- LƯU Ý: đối chứng cùng luật giá nhưng Pinnacle KHÔNG nhảy cũng +3,47% / +3,75%, lãi +0,037R / +0,180R. Gộp hai đợt, phá vỡ hơn đối chứng 1,1 điểm (−0,2 … +2,5): lợi thế chủ yếu đến từ việc so giá nhiều nhà, cú phá vỡ chỉ có thể thêm chút ít. Số này là giá trong lịch sử, chưa chắc bấm vào được.
- Đo tiếp: `rules/pha_vo.py`, sổ `results/pha_vo.json`, xét một lần ở 150 kèo giấy đầu (ĐẠT khi khoảng 95% của giá vào so với giá sát giờ nằm hẳn trên 0 và lãi trung bình dương). Đạt mới trình bước bắt giá thật lúc ra đội hình.
- Dòng ĐƯỜNG GIÁ trong tin chốt (Nam 01/01/2027 01:07, 01:09): OddsPapi không cho xem lịch sử giá trước giờ đá (lỗi 403), nên lúc chốt đọc lịch sử từng phút của bet365 ở BetExplorer (giờ Trung Âu, đã đối chiếu Coventry – Brentford 31/12 khớp từng phút). Nhãn KHÔNG báo thắng thua: trên 232 trận, kèo máy có cú nhảy về phía mình +0,06R (102 kèo), ngược +0,04R (114), đứng yên +0,02R (134), riêng kèo chấp +0,17R (48) và 0,00R (65), khoảng 95% chồng nhau. Vì vậy phần "nên làm" chỉ nói giá còn tốt hay đã trễ và khi nào phải đọc lại ai vắng. Sổ giữ nhãn của từng kèo để đo lại.
- Báo cáo: "Price action áp dụng vào odds bóng đá". Luật, mã, số liệu: /mnt/project-files/price_action_01-01/.

## 34. Liquidity và ý "odds đẹp là odds kết liễu người vào" (Nam 01/01/2027 00:10–00:24) – ĐANG THỬ phần độ dày giá từ trận 01/01/2027, chỉ cảnh báo và đo
- Luật kiểm khóa trước khi xem số; Claude và Codex tính riêng. Trận cũ: 142.882 trận 18 giải (2005–18 / 2019–23 / 2024–12/2026), 1R mỗi kèo, chấp bàn và Tài/Xỉu ở giá 40–60%.
- Đẹp so với phong độ (ăn kèo cao hơn giá từ 15 điểm): thắng ít hơn kèo khác 0,8 / 1,3 / 1,0 điểm (Codex 1,2 / 1,2 / 0,5; đợt cuối khoảng 95% chứa 0). Bẫy nhẹ, từ 2024 chưa chắc còn. Đây chính là nhãn NGHI BỊP mục 25.
- Đẹp so với nhà cái khác (trả gần bằng giá hợp lý trở lên): +0,2 / +1,0% so với −6,0 / −5,8% ở nhà trả kém, hai người tính cùng kết luận. Đẹp thật, không phải bẫy. Odds dài ra từ lúc mở, odds tròn 2,00: không thấy gì.
- Odds càng cao càng lỗ: trên 10,00 lỗ 24–37%, 5–10 lỗ 13–20%, tới 1,50 lỗ 1–2% (thắng hòa thua, bet365).
- Độ dày giá = các nhà ra giá lệch nhau ít hay nhiều. Kèo mỏng kém kèo dày 2,2 / 1,5 / 1,6% (Codex 3,8 / 2,5 / 2,2%, cả ba đợt khoảng 95% dưới 0). Phong độ đẹp mà mỏng: −6,6 / −6,9 / −8,8% (tìm ra sau khi xem số).
- Kèo máy 232 trận 24/11–27/12: năm loại kèo của phần thử, mỏng −0,032R, dày +0,064R, chênh −0,096R (95% −0,235 … +0,043); Codex tính cả thẻ −0,022R tới −0,035R; riêng A/B chưa thấy chênh. CHƯA đủ để hạ tier hay giảm R.
- Đã thử và KHÔNG dùng: quét đỉnh đáy kiểu SMC (58 lần, +0,005R, thua giá sát giờ 1,7%); chờ giá hồi sau cú nhảy (giá Pinnacle đi tiếp 8–17% cú nhảy chứ không hồi); mức cược tối đa Pinnacle (đi theo giải và giờ, hai cửa luôn bằng nhau).
- Tiền chờ trên sàn Betfair, Tài/Xỉu 2,5, 125 trận (chỉ tải được một phần): lệch một bên thì giá Pinnacle nhích đúng hướng 0,4 điểm trong 20 phút cuối (95% −0,1 … +1,0), Betfair không chạy trước Pinnacle, trận ít hay nhiều tiền chờ kèo máy không khác. KHÔNG dùng.
- `rules/do_day.py`: đọc lại bản giá 18 nhà của lượt chốt, không tốn lượt. Mọi kèo tier B trở lên có dòng `ĐỘ DÀY GIÁ` dưới kèo: nhãn, con số, nghĩa và cách làm (Nam 01/01 00:58). Xét một lần ở 150 trận đầu: riêng 150 trận mới mỏng phải kém dày, và gộp 232 trận cũ khoảng 95% nằm hẳn dưới 0; không đạt thì dừng. Riêng 150 trận khó đủ sức kết luận vì phần chênh nhỏ, nên mới có điều kiện gộp.
- Báo cáo: "Liquidity áp dụng vào mô hình phân tích bóng đá". Luật, mã, số liệu: /mnt/project-files/liquidity_01-01/.

## 35. Mục ghi sổ hiện trong tin chốt (Nam 01/01/2027 01:09 "Ghi cái gì cũng phải báo hết ra khi báo tin T-20") – ĐANG THỬ từ trận 02/01/2027, chỉ hiện để Nam đọc
- `rules/so_ghi.py` chỉ đọc hồ sơ ngày và in, không ghi gì. Mỗi dòng là một phần thử đang đo: mục 31 (đối đầu), mục 36(b) (giá có tin hay không), 42(c) (góc từng đội), 43 (hai mục La Liga), BAI_HOC 15 (vận may, góc 30 trận, đội trội), 16 (đổi cách tính, kèo bị hạ), 20 (Tài dễ câm), 23 và 31 (Quant B cách cũ), 24 (giá chạy C+/C), 26 (giá tụt, đếm theo tiền), soi ngược của Anti.
- Ngưỡng tô màu đặt cho dễ đọc, KHÔNG phải kết quả đo: đối đầu từ 60% xanh, tới 40% đỏ, dưới 4 trận trắng; giá tụt 0,05 mà EV còn từ 5% xanh, từ 2% vàng; góc 30 trận sát mốc dưới 0,25 góc vàng.
- Chưa mục nào có số liệu chứng minh giúp chọn kèo. Riêng cách soi Tài dễ câm trên trận cũ nghi gần như đều cả kèo câm lẫn kèo thắng (68% và 64%, mục 20), nên dòng đó ghi kèm câu nhắc.
- Không hiện được trước giờ đá: giá đóng, kèo rung (có tin riêng giờ nghỉ).
- Gộp cách báo (Nam 01/01/2027 01:19 "nhiều quá có phần nào gộp đc gộp lại 1 chỗ nhìn cho dễ", "Ko phải kiểu phần nào tựa nhau có thể gộp lại 1 chỗ thôi"): `rules/the_keo.py` xếp mọi dấu hiệu vào bốn nhóm; năm phần nói hướng giá (R thử, nhãn giá, biến động, giá chạy, đường giá) thành một ý, trái chiều nhau thì ghi "lên xuống không rõ hướng". Chỉ là cách báo, từng phần thử vẫn đo riêng.
