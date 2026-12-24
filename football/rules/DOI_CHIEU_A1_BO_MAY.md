# BẢNG ĐỐI CHIẾU QUY CHUẨN CHUNG: A1 ↔ BỘ MÁY
Lập lúc 24/12/2026 22:36 (giờ VN) • Mã phiên bản quy chuẩn: **8a684d05ea3d** • Bộ máy ghim: **8a684d05ea3d**
**KẾT LUẬN: ĐỒNG BỘ – A1 và bộ máy giống hệt nhau**

## 1. A1 trên từng tab
| Tab | Mã A1 trên tab | So với bộ máy | Toàn văn A1 so với bộ máy |
|---|---|---|---|
| Champions League | 8a684d05ea3d | KHỚP | TRÙNG TỪNG KÝ TỰ |
| Ngoại hạng Anh | 8a684d05ea3d | KHỚP | TRÙNG TỪNG KÝ TỰ |
| La Liga | 8a684d05ea3d | KHỚP | TRÙNG TỪNG KÝ TỰ |
| Bundesliga | 8a684d05ea3d | KHỚP | TRÙNG TỪNG KÝ TỰ |
| Europa League | 8a684d05ea3d | KHỚP | TRÙNG TỪNG KÝ TỰ |
| J1 League | 8a684d05ea3d | KHỚP | TRÙNG TỪNG KÝ TỰ |
| Serie A | 8a684d05ea3d | KHỚP | TRÙNG TỪNG KÝ TỰ |
| Liga Portugal | 8a684d05ea3d | KHỚP | TRÙNG TỪNG KÝ TỰ |
| Eredivisie | 8a684d05ea3d | KHỚP | TRÙNG TỪNG KÝ TỰ |

## 2. Ca kiểm ý nghĩa: 352/352 ĐẠT

## 3. Từng mục: mã A1 = mã bộ máy
| Mục | Nội dung | Mã A1 | Mã bộ máy | Khớp | Bộ máy thực hiện | Ca kiểm |
|---|---|---|---|---|---|---|
| đầu | QUY CHUẨN CHUNG – ÁP DỤNG GIỐNG NHAU CHO MỌI TAB BÓNG ĐÁ (trừ tab NBA), MỌI GIẢI | c656364a4952 | c656364a4952 | ✔ | Phần mở đầu – phạm vi áp dụng (mọi tab bóng đá, trừ NBA, RR tuần, Kèo đã vào) | 0/0 |
| 0 | A1 = BỘ MÁY (bắt buộc, từ 27/11 tối) | c3854edd591d | c3854edd591d | ✔ | Quy trình theo lịch • khuon/nguon.py: REQUIRED, resolve, apply; khuon/chay.py, rules/a1_sync.py, rules/audit.py, rules/noi_dung.py và khuon/kiem_du.py | 25/25 |
| 1 | Dữ liệu | 56faf0a9c2c3 | 56faf0a9c2c3 | ✔ | Khâu nạp dữ liệu (run_day) + kiểm đầu vào (audit) • khuon/nap.mau10 + khuon/giai.mau_tran (15 trận từ 17/12, trước đó 10): mẫu VĐQG + C1/EL (ACL với giải châu Á); audit kiểm đầu vào | 7/7 |
| 2 | Bù số liệu | 50256dcae16a | 50256dcae16a | ✔ | Khâu nạp dữ liệu (run_day) + kiểm đầu vào (audit) • run_day: bù số liệu từ trận C1/EL gần nhất | 3/3 |
| 3 | Bảng phong độ (cột L trở đi) | d10da4adccc6 | d10da4adccc6 | ✔ | Khuôn ghi sheet • khối phong độ trong dải vung_phong_do của khuon/giai.py (cong_chan.khoi_bo_sung chỉ cấp dòng trong dải; cổng C3.2) | 2/2 |
| 4 | Khối 'TRỌNG TÀI CÁC TRẬN' ngay dưới bảng phong độ | 658296451e0e | 658296451e0e | ✔ | Khuôn ghi sheet • nap.py / nguon_web.py (J.League, PitchLabStats); nap.py / nguon_web.py (J.League, PitchLabStats); khối trọng tài trong dải vung_trong_tai của khuon/giai.py, khung đọc ở khuon/hien_thi.py (phong_do.py / noi_dung.py) | 5/5 |
| 5 | Kèo thẻ BẮT BUỘC xét trọng tài và tính chất trận (mục 24). LỌC VÀO KÈO THẺ (Nam | 1f62da4fcdf9 | 1f62da4fcdf9 | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '5' • áp cho: Thẻ | 12/12 |
| 6 | Trước trận | 25179eca30e8 | 25179eca30e8 | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '6' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc, Thẻ | 13/13 |
| 7 | Tin lực lượng | 5c199614424f | 5c199614424f | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '7' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc, Thẻ • nap.luc_luong / nguon_web.py (án J1, Transfermarkt); AV và BK dòng chấp bàn, trạng thái 7 trên mọi kèo | 10/10 |
| 8 | Chấm kèo (BẢN THỬ từ 28/11 – (a)(b), so sánh với cách cũ ở tổng kết tuần 30/11) | 8e09e8271615 | 8e09e8271615 | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '8' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc | 21/21 |
| 9 | Mỗi trận tối đa 2 kèo ưu tiên ('Ưu tiên 1 • …', 'Ưu tiên 2 • …') và CHỈ chọn từ | d16aee37363f | d16aee37363f | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '9' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc, Thẻ • engine.rank sau H2H | 15/15 |
| 10 | Trình bày thống nhất | 67a5260315d9 | 67a5260315d9 | ✔ | Khuôn ghi sheet • định dạng có điều kiện của tab | 1/1 |
| 11 | Tái sử dụng dữ liệu đã có trong file trước, chỉ tra web phần mới/thiếu. | 1ce05d97aac1 | 1ce05d97aac1 | ✔ | Khâu nạp dữ liệu (run_day) + kiểm đầu vào (audit) • tái dùng tệp đã tải (g/, d28/fm, j1/fm) | 1/1 |
| 12 | Cách đếm thẻ – THEO LUẬT PINNACLE (Nam 22/12/2026, mọi tab kèo, thay bản 11/12) | 75efdfd4c60d | 75efdfd4c60d | ✔ | Mô hình xác suất (model.py) • khuon/nap.the_su_kien, diem_the (luật Pinnacle: vàng + 2×đỏ theo sự kiện, bỏ HLV/dự bị/hiệp phụ; mẫu phong độ, đối đầu, anti_may, ket_qua dùng chung); cổng C33.8 | 5/5 |
| 13 | Sau trận | 927f114cfa64 | 927f114cfa64 | ✔ | Quy trình theo lịch • lịch chấm kết quả sau trận (chỉ 06:07 sáng có trận, cách gọn mục 6) | 3/3 |
| 14 | Bài học đã rút (C1 25–26/11) | 3e48f530da2a | 3e48f530da2a | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '14(8), 14(8b), 14(2), 14(1)' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc | 15/15 |
| 15 | TRẬN KHÔNG ĐỦ SỐ LIỆU | f1764f438a5d | f1764f438a5d | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '15' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc, Thẻ | 5/5 |
| 16 | KIỂM TRA KÈO BẤT THƯỜNG (bắt buộc trước khi chấm tier) | cf37705765d5 | cf37705765d5 | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '16' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc, Thẻ | 17/17 |
| 17 | BỐ CỤC BẮT BUỘC MỖI TAB (mọi giải, mọi ngày, giống hệt tab Champions League) | 9aa97860f0a3 | 9aa97860f0a3 | ✔ | Khuôn ghi sheet • khung hiển thị chung theo B1 (khuon/hien_thi.py: A5 6 khối, I5 căn cứ, kết luận, phong độ, trọng tài); cổng C17.8 + nghiệm thu thật tools/kiem_hien_thi.py; RR theo tier (Nam 18/12): rules/rr_tier.py – khung A5 hien_thi.them_rr_tier (cổng C17.9 loi_rr_tier), khuon/ket_qua.py, rules/doi_tier.py; vốn = R gợi ý mục 37 (Nam 19/12): rr_tier.von/r_goi_y/them_r37 (cổng C17.10 loi_r37), trinh_bay.payload ghi AY | 17/17 |
| 18 | RR LÀ THƯỚC ĐO HIỆU QUẢ PHÂN TÍCH | 1fe254a5447f | 1fe254a5447f | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '8' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc • C+ trong model.tier; tổng kết tuần theo lịch | 22/22 |
| 19 | MÔ HÌNH XÁC SUẤT (mẫu tối đa 15 trận/đội theo mục 1) | acd1417d3bb4 | acd1417d3bb4 | ✔ | Mô hình xác suất (model.py) • model.evaluate, model.chc_eval | 1/1 |
| 20 | SÂN NHÀ / SÂN KHÁCH (bắt buộc tách) | 5e67b42f9c6e | 5e67b42f9c6e | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '20(d)' • áp cho: Chấp bàn • (a)(b) trong model.vblend | 4/4 |
| 21 | HỆ SỐ GIẢI (thông số PHỤ, chỉ dùng khi hai đội khác giải – cúp châu Âu) | 2c6531a1a9dc | 2c6531a1a9dc | ✔ | Mô hình xác suất (model.py) • model.evaluate tham số coef (trận khác giải) | 1/1 |
| 22 | xG (khi tra được) | e7a687db3807 | e7a687db3807 | ✔ | Mô hình xác suất (model.py) • model.evaluate tham số xg | 2/2 |
| 23 | ĐỘNG LỰC & LỊCH THI ĐẤU (ghi ở AV dòng chấp bàn của mọi trận, kể cả khi không gắn cờ) | d85f36f1aafc | d85f36f1aafc | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '23' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc • nap.lich / nguon_web.sports_table; AV đủ nghỉ, trận kế, BXH và cờ (a)(b)(c) | 7/7 |
| 24 | TÍNH CHẤT TRẬN CHO KÈO THẺ (nhân vào kỳ vọng thẻ) | 0a40c7974de7 | 0a40c7974de7 | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '24' • áp cho: Thẻ | 5/5 |
| 25 | RANKING SỨC MẠNH & ĐỊNH NGHĨA ĐỘI LỚN | 06f00223529f | 06f00223529f | ✔ | Khâu nạp dữ liệu (run_day) + kiểm đầu vào (audit) • ClubElo / Elo ước tính; dùng ở 14(2), 16, 23, 29 | 2/2 |
| 26 | RÀ SOÁT RR SAU MỖI TRẬN/MỖI LƯỢT CHẤM (bắt buộc) | 96d2f1448608 | 96d2f1448608 | ✔ | Quy trình theo lịch • review/ sau mỗi lượt chấm; khuon/ket_qua.grp: kỳ vọng/độ lệch chuẩn theo vốn tier mục 17 (rules/rr_tier.py) | 5/5 |
| 27 | ĐỘI HÌNH GIẢ ĐỊNH MẠNH NHẤT (tiêu chí phụ, áp dụng từ 28/11). (a) Vài giờ trước | 6fd52a95bdce | 6fd52a95bdce | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '7' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc, Thẻ • nap.doi_hinh / nguon_web.py (J.League, Sports Mole) / nguon_web.py (J.League, Sports Mole); BK và bằng chứng XI | 23/23 |
| 28 | LỐI ĐÁ & TỶ LỆ CHUYỂN ĐỔI RA GÓC (tiêu chí bắt buộc cho kèo góc FT và góc H1, áp | 7d5ed5190a55 | 7d5ed5190a55 | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '28' • áp cho: Góc FT, Góc H1 | 3/3 |
| 29 | KÈO THẺ – RR RIÊNG & ƯU TIÊN THEO TÍNH CHẤT TRẬN (áp dụng từ 28/11, theo người d | 84f34252117f | 84f34252117f | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '29' • áp cho: Thẻ | 7/7 |
| 30 | CHẤP GÓC FT (thị trường thứ 6, mọi giải, từ 28/11 theo người dùng). (a) CÁCH NGƯ | 6bdf4a9ba79f | 6bdf4a9ba79f | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '30(c)' • áp cho: Chấp góc | 1/1 |
| 31 | LỊCH SỬ ĐỐI ĐẦU – H2H (tiêu chí phụ, CHỈ GHI CHÚ – là dữ kiện bổ sung giúp phân | 64bbca7a18a4 | 64bbca7a18a4 | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '31' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc, Thẻ • rules/h2h.py / nap.doi_dau; AV/AY mọi kèo kể cả mốc tham chiếu, tóm tắt 1 dòng ở AV chấp bàn; chỉ ghi chú | 23/23 |
| 32 | TRÌNH BÀY TINH GỌN (người dùng 04/12/2026 23 | f4794bcbe0df | f4794bcbe0df | ✔ | Khuôn ghi sheet • 32(f) Codex: registry.CODEX_MO_HINH/CODEX_SUY_LUAN, tools/codex_chay.sh, tools/codex_cau_hinh.py (gọi từ khoi_phuc_dang_nhap.sh); khuon/gon.py (ax, luc_luong, doi_chieu_xi, key_lech, lich, GIOI_HAN, loi_nguon); trinh_bay.bk_text/truoc_tran; engine 27(f) ngưỡng 0,95; cổng C32.1–C32.3 (rules/noi_dung.GON_loi, cong_chan); khung: hien_thi.lam_sach_khung + cổng C32.4 (hien_thi.loi_nguon_khung) | 10/10 |
| 33 | ĐẦU VÀO TỪ ANTIGRAVITY (Anti) – KHUÔN DỮ LIỆU VÀ LƯỢT T−20 (Nam 11/12, mọi tab, | c49f1f252bcd | c49f1f252bcd | ✔ | Khâu nạp dữ liệu (run_day) + kiểm đầu vào (audit) • khuon/anti.py: khuôn anti-1 (kiem_goi = cổng C33), nap → bản giá Pinnacle bàn + bản tin KHUON_LUC_LUONG + gia/anti_tham_chieu.json; chay.py tự gọi, nap.anti_luc_luong; mẫu khuon/anti_mau/; ca kiểm 33; 33(g) J1: _kiem_khung_luc_luong (C33.13) + _tin_doi → checked_categories (nap.luc_luong) | 21/21 |
| 34 | GIẢ ĐỊNH NỔ BÀN SỚM CHO KÈO CHẤP GÓC – KÈO GỠ LIVE; MỞ RỘNG 34(h) KÈO CHẾT SỚM C | 4ae2de82b938 | 4ae2de82b938 | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '34' • engine.gia_dinh_no_som (trong rank, chỉ lượt chốt, dòng chấp góc; không đổi tier/Ưu tiên/TOP); trinh_bay ns34; cổng C34 noi_dung.loi_34 + chot.py; chot.py in giả định + kèo gỡ live cho tin báo; 34(h): engine.keo_chet_som (mọi kèo A/B lượt chốt, NS34H_GO kèo gỡ theo kịch bản), trinh_bay/chay ns34h, cổng C34.4–C34.6 noi_dung.loi_34h, gon.rut_gon_ay bỏ bằng chứng mẫu 34h, chot.py in KÈO CHẾT SỚM 34h | 2/2 |
| 35 | KÈO ĐỔI TIER A/B LÚC CHỐT T−20 – ĐÁNH GIÁ TRONG RR NGÀY VÀ RR TUẦN (Nam 13/12, m | ad722a2e9e19 | ad722a2e9e19 | ✔ | Quy trình theo lịch • rules/doi_tier.py (la_doi_ab, dung_lai từ results/ho_so, gan_ket_qua, bang_ngay, ra_soat_tuan, đề xuất chờ duyệt); khuon/chot.py lưu truoc_chot + ô BM (CL BJ); khuon/ket_qua.py mục dưới bảng RR ngày + bù ô BM; khung A5 khối 7 khuon/hien_thi.khoi_35; cổng C35.1 hien_thi.loi_khung | 7/7 |
| 36 | THEO DÕI ĐANG THỬ – SHADOW, NHÃN BIẾN ĐỘNG GIÁ, LÝ DO ĐỔI TIER (Nam duyệt 15/12, | bf64898e34e8 | bf64898e34e8 | ✔ | Quy trình theo lịch • rules/thu_36.py (shadow, nhan_gia, ly_do_doi, dong_ghi_chu, bao_cao; ĐANG THỬ 15–28/12, chỉ ghi nhận); khuon/chay.py + khuon/chot.py gắn hồ sơ dòng và in SHADOW 36 / NHÃN GIÁ 36 / LÝ DO ĐỔI TIER 36; ghi chú ô C1 qua cong_chan.ghi_chu_tier_ke_hoach + khuon/ghi_chu_tier (phần Theo dõi ĐANG THỬ); rules/doi_tier.py ly_do_36; khuon/ket_qua.py báo cáo ngày | 3/3 |
| 37 | KIỂM T−20 – KÈO GÓC THEO XI CHÍNH THỨC VÀ R GỢI Ý (Nam 15/12/2026, mọi tab kèo, | 4b514f02a1f9 | 4b514f02a1f9 | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '37(a)' • engine._grade bước 37(a) (chỉ lượt chốt, kèo góc, XI chính thức < 80% + vắng tấn công → C; chấp góc FT từ 23/12: < 80% → C, engine.ap37_chc); engine.r_goi_y trong rank (37b, chỉ ghi chú R gợi ý); khuon/gon.xi_chot; lineup.team_report pos; khuon/chay.py hồ sơ xi_chot/r37; khuon/chot.py in KIỂM T−20 37(a) + R GỢI Ý 37 | 5/5 |
| 38 | HIỂN THỊ THAY ĐỔI LÚC CHỐT T−20 VÀ RR HAI DÒNG MỖI NHÓM (Nam 18/12/2026, "/#", m | 8c6a642d8f42 | 8c6a642d8f42 | ✔ | Khuôn ghi sheet • rules/doi_chot.py: them_doi_chot (khung A5 qua khuon/hien_thi.a5_chuan / ke_hoach_j1: cột Tier cũ → mới, khối TOP/Ưu tiên trước → sau, RR 2 dòng/nhóm), ke_hoach_bn (ô BN/CL BK qua khuon/chot.py), keo_truoc_chot + ghep_nhom (khuon/ket_qua.py: ô BO/CL BL, RR ngày/tuần 2 dòng), ke_hoach_mau_tier (màu tier); bo_suat_ha_tier + khóa kG (Nam 19/12: giữ dòng, trống nhãn TOP/Ưu tiên của kèo hạ khỏi A/B, C38.5), ke_hoach_mau_tier_top (màu tier cột F khối TOP, C38.6); cổng C38 trong hien_thi.loi_khung | 6/6 |
| 39 | KÈO MỞ RỘNG – BTTS, GÓC TỔNG TỪNG ĐỘI, CHẤP BÀN H1, TÀI/XỈU BÀN H1 (Nam 21/12/20 | eb7352d58033 | eb7352d58033 | ✔ | Mô hình xác suất (model.py) • rules/keo_mo_rong.py (mã, số đo từng trận, xu hướng 14(8b), mục 15, chấm sau trận, H2H, chữ cửa) + model.mo_rong_eval (BTTS Poisson, H1 = FT × tỷ lệ bàn H1, góc đội NB co về mốc 10/30/60); khuon/anti_may.pinnacle_giai (BTTS trận đặc biệt, góc đội team_total, chấp/Tài Xỉu H1) + khuon/chay.gia_may; nap.py g1f/g1a; khối 5 dòng riêng trong vùng kèo chính (chay.py dong_keo); ket_qua.so_do; h2h.gia_tri; cổng C39 (noi_dung.loi_39, anti.py C39.2 đối chiếu Anti↔máy) | 7/7 |
| 40 | ĐIỀU CHỈNH THEO REVIEW RR 4 TUẦN 23/11–21/12 (Nam duyệt 21/12/2026 09 | 742105737ac5 | 742105737ac5 | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '40' • engine.ap40 + grade bước 40 (Xỉu góc FT, Xỉu thẻ tối đa C; thiếu giá → BỎ) + rank không gán TOP từ 22/12; ca kiểm 40 | 4/4 |
| 41 | NÂNG CẤP KÈO MỞ RỘNG THEO BACKTEST (Nam duyệt 21/12/2026 15 | 1ed387f05788 | 1ed387f05788 | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '41' • model.mo_rong_eval ban='41' (BTTS, góc đội khách 60/20/20 không co) + engine bước 41 (chấp bàn H1 EV ≥ 8% mới lên B) + nap.chi_so_them; ca kiểm 41 | 3/3 |
| 42 | THỬ SONG SONG LA LIGA VÀ CHẤP GÓC FT (Nam duyệt 21/12/2026 15 | 7e85db501583 | 7e85db501583 | ✔ | Quy trình theo lịch • rules/thu_42.py (ĐANG THỬ 22/12–03/01: chấp góc bỏ lọc lệch, La Liga co mô hình 25/50%, chấp góc đối chiếu góc từng đội; chỉ tính từ hồ sơ, không đổi tier); ca kiểm 42 | 1/1 |
| 43 | CẦU DAO TIER A/B LA LIGA VÀ CHẠY THỬ MÔ HÌNH MỚI (Nam duyệt 22/12/2026 09 | 25ca34b629ad | 25ca34b629ad | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '43' • rules/cau_dao.py (trang_thai, cap_nhat; sổ results/cau_dao_LL.json do khuon/ket_qua.py nối) + engine bước 43 (chỉ La Liga, trận từ 23/12: 30 kèo gần nhất máy kém giá → tối đa C+); rules/thu_43.py (ĐANG THỬ: V2, G2, Elo từ 150, chỉ tính từ hồ sơ); ca kiểm 43 | 4/4 |
| 44 | BỘ QUY CHUẨN RIÊNG LA LIGA – 6 TIÊU CHÍ CHIA ĐỀU (Nam duyệt 22/12/2026 14 | 6b5638541128 | 6b5638541128 | ✔ | Bộ máy chấm (engine.grade) • bước kiểm '44' • rules/la_liga_44.py (6 tiêu chí, tier, siết chấp bàn, nạp trận mới, cu44, chan_han, bao_cao) + khuon/chay.py (chuan_bi, tieu_chi, cham_x, ho_so_cu) + engine bước 44 + khuon/trinh_bay.py (AV/AY) + kiem_lech_tt.loi_ho_so + khuon/ket_qua.py (ghi_rr, dong_cu); chỉ La Liga, trận từ 23/12; ca kiểm 44 | 9/9 |
| 45 | KÈO RUNG GIỜ NGHỈ (Nam 22/12/2026, "/#", mọi tab kèo, trận đá từ 23/12/2026 giờ | c006acbb3b56 | c006acbb3b56 | ✔ | Quy trình theo lịch • rules/keo_rung.py (truoc_tran, hiep_2, cham, cho_gia, keo_goc, ket_qua, bao_cao) + khuon/rung.py (canh, cham, bao_cao, rr; sổ results/rung/); rules/khung_rung.py (khối KÈO RUNG + RR kèo rung, cổng C45.5) + tools/ghi_rung.py + khuon/ket_qua.py; chỉ kèo giờ nghỉ, không đổi kèo trước trận; engine.ap34h + noi_dung.loi_34h ngừng 34(h) từ 23/12; ca kiểm 45 | 11/11 |
| 46 | R ĐỀ XUẤT – VỐN TÍNH RR CỦA MỌI KÈO (Nam 23/12/2026, "/#", mọi tab kèo, trận đá | 720a1a9de319 | 720a1a9de319 | ✔ | Khuôn ghi sheet • rules/r_de_xuat.py (tinh, cua_dong, gan gọi từ engine.rank; loi_ho_so C46.1–C46.2, loi_ay C09.7, them_khung + loi_khung C46.3; rr_moi) – ô AX khuon/gon.ax, chữ AY khuon/trinh_bay, vốn RR rr_tier.von_dong + doi_chot + doi_tier + khung_rung + keo_rung; tin báo chỉ A/B: khuon/chot.py, khuon/chay.py, khuon/rung.py; chỉ đặt vốn, không đổi tier | 5/5 |

## 4. Chi tiết từng mục (văn bản A1 nguyên văn + bộ máy)

### Mục đầu — ✔ khớp (mã c656364a4952)
**A1:**

QUY CHUẨN CHUNG – ÁP DỤNG GIỐNG NHAU CHO MỌI TAB BÓNG ĐÁ (trừ tab NBA), MỌI GIẢI, MỌI NGÀY (bản 04/12/2026 – A1 = BỘ MÁY). Đây là bộ quy chuẩn CHUẨN, BẮT BUỘC áp đủ mục 0–31 cho mọi kèo, mọi giải, mọi ngày; không được bỏ sót mục nào. Bổ sung quy chuẩn ở tab nào thì áp ngay cho tất cả các tab bóng đá và các ngày sau; ngày cũ không chỉnh lại.

**Bộ máy:** Phần mở đầu – phạm vi áp dụng (mọi tab bóng đá, trừ NBA, RR tuần, Kèo đã vào)

### Mục 0 — ✔ khớp (mã c3854edd591d)
**A1:**

0. A1 = BỘ MÁY (bắt buộc, từ 27/11 tối): (a) Văn bản A1 này giống hệt tệp rules/quy_chuan.md trong kho mã; mọi kèo chỉ được chấm bằng bộ máy chung rules/engine.py (không giải nào cài quy tắc riêng, KHÔNG chỉnh tier bằng tay); bảng đối chiếu rules/registry.py ghi mỗi mục 0–31 được thực hiện ở đâu (bộ máy chấm, mô hình, nạp dữ liệu, xếp ưu tiên, trình bày hay lịch chạy). (b) Thứ tự chấm cố định: mục 6 (giá) → 15 (đủ số liệu) → 16 (bất thường) → 8 (tier; thẻ theo 5, 24, 29) → 28 (góc) → 30(c) (chấp góc) → 14(8) → 14(8b) → 14(2) → 20(d) → 27 (đội hình) → 14(1) (giá đi ngược) → 23 (lịch) → 31 (đối đầu, chỉ ghi chú) → 34 (giả định nổ bàn sớm kèo chấp góc + 34(h) kèo chết sớm mọi kèo, chỉ lượt chốt, chỉ ghi chú) → 9 (Ưu tiên/TOP). (c) Mỗi kèo ghi cuối cột kết luận dòng 'Đã kiểm quy chuẩn: …' liệt kê từng mục đã kiểm và kết quả, ghi 'thiếu dữ liệu' khi thiếu đầu vào thay cho dấu ✓. (d) Sau khi ghi sheet: đọc ngược sheet và chạy rules/audit.py – chỉ báo kèo cho người dùng khi ĐẠT 0 lỗi (đủ mục bắt buộc cho từng thị trường theo bảng đối chiếu, kiểm nội dung mục 4, 7, 23, 27 từng trận (hoặc ghi thiếu có lý do) và mục 31 trên AV/AY mọi kèo, tier trên sheet = bộ máy, Ưu tiên/TOP chỉ từ tier B trở lên, tối đa 2 Ưu tiên/trận, A1 ↔ bảng đối chiếu khớp). (e) PHẠM VI: mọi tab kèo bóng đá – Champions League, Ngoại hạng Anh, La Liga, Bundesliga, Europa League, J1 League, Serie A, Liga Portugal, Eredivisie (9 tab từ 24/12/2026; mã SA = Serie A, PT = Liga Portugal (Nam 22/12), NL = Eredivisie (Nam 24/12, bỏ kèo thẻ theo mục 29(g)), dùng nguyên bộ quy chuẩn chung) và MỌI TAB GIẢI MỚI; KHÔNG áp cho tab 'Tổng kết RR tuần' và 'Kèo đã vào' – hai tab này chỉ GHI KẾT QUẢ, không được làm thay đổi A1 hay bộ máy (mục 0k). (f) MỌI THAY ĐỔI – rút bài học mới (ghi mục 14), cập nhật/bổ sung quy chuẩn phân tích, thêm tab kèo mới – đều phải sửa CÙNG LÚC và GIỐNG HỆT ở HAI PHÍA: (1) A1 của TẤT CẢ các tab kèo bóng đá (Champions League, Ngoại hạng Anh, La Liga, Bundesliga, Europa League, J1 League, Serie A, Liga Portugal, Eredivisie và mọi tab giải mới – cùng một văn bản, không tab nào khác tab nào); (2) BỘ MÁY, gồm văn bản gốc rules/quy_chuan.md (= A1), bộ chấm rules/engine.py + model.py, bảng đối chiếu rules/registry.py và ca kiểm ý nghĩa rules/kiem_thu.py. Bài học chỉ ghi chữ mà chưa vào bộ máy thì CHƯA có hiệu lực. Thiếu ở bất kỳ tab hay thành phần nào thì bước kiểm báo lỗi và không được báo kèo. MỌI YÊU CẦU CỦA NGƯỜI DÙNG LÀ GIAO CHUNG (Nam 05/12): áp ngay cho MỌI phiên, luồng và lịch, mở trước hay sau khi giao; không được báo 'luồng trước/sau nên không cập nhật'; trước mỗi việc đọc lại hướng dẫn Project + CLAUDE.md; yêu cầu nào không thuộc A1/bộ máy thì ghi ngay vào hướng dẫn Project + CLAUDE.md để mọi phiên nắm đủ. (g) TAB KÈO MỚI: chỉ thêm phần nạp dữ liệu (nguồn mẫu theo mục 1, khớp tên đội với giá Pinnacle, vị trí dòng); dùng nguyên bộ máy, khuôn ghi sheet và bước kiểm chung; A1 chép nguyên văn từ tab Champions League. (h) KÈO MỚI HOÀN TOÀN (loại kèo chưa có trong danh sách thị trường) – PHÂN TÍCH ĐÚNG BẰNG QUY CHUẨN CHUNG, KHÔNG ẢNH HƯỞNG KÈO ĐANG CÓ. MÃ THỊ TRƯỜNG: hc = Chấp bàn FT; tot = Tài/Xỉu bàn FT; cor = Góc FT; h1 = Góc H1; card = Thẻ FT; chc = Chấp góc FT; btts = BTTS FT (hai đội cùng ghi bàn); tgn = Góc đội nhà FT; tgk = Góc đội khách FT; hc_h1 = Chấp bàn H1; tot_h1 = Tài/Xỉu bàn H1 (năm mã sau theo mục 39). (1) PHẢI PHÂN TÍCH: loại kèo mới bắt buộc dùng PHẦN CHUNG của quy chuẩn như mọi kèo – mẫu 15 trận VĐQG + C1/EL/ACL (mục 1), tách sân (20), giá nhà cái thật (6), công thức xác suất ước tính/EV/tier A–B–C+–C (8, 18b), đủ số liệu (15), kèo bất thường (16), xu hướng 5 trận (14(8b)), lịch thi đấu (23), đội hình (27), Elo (25), xếp Ưu tiên/TOP (9) – cộng thêm mô hình xác suất riêng cho loại kèo đó (theo cách mục 19) và mục riêng nếu cần (ví dụ cờ lối đá mục 28 cho kèo góc). Kèo mới được chấm tier, được xét Ưu tiên/TOP và tính RR chung như kèo khác. (2) KHÔNG ẢNH HƯỞNG: thêm kèo mới KHÔNG được sửa bất kỳ ngưỡng, trọng số, thứ tự chấm hay danh sách mục bắt buộc nào của các thị trường đang có; danh sách mục bắt buộc của thị trường đang có được KHÓA (rules/khoa_thi_truong.json) – lệch là lỗi. Bước kiểm HỒI QUY: tier của mọi kèo cũ (giá không đổi) phải giữ nguyên như trước khi thêm kèo mới; Ưu tiên/TOP chỉ được thay đổi do kèo mới đủ điều kiện cạnh tranh theo mục 9. (3) CÁCH THÊM: làm cùng lúc cho TẤT CẢ các tab – A1 (thêm mã vào danh sách trên + cách người dùng ghi kèo, mô hình, mục riêng, vị trí ghi) + bộ máy (mô hình + đưa vào đường chấm chung) + bảng đối chiếu (phần chung + mục riêng) + khuôn sheet. Trạng thái 'CHỜ TÍCH HỢP' chỉ dùng tạm trong lúc đang dựng mô hình (chỉ lưu giá, chưa chấm, chưa báo, chưa tính RR); dựng xong phải chuyển ngay sang chính thức và chạy bước kiểm. (4) Bổ sung giá cho kèo còn thiếu của thị trường đã có KHÔNG phải thay đổi quy chuẩn: chỉ nhập giá rồi chạy lại bộ máy và bước kiểm. (i) A1 VÀ BỘ MÁY LUÔN GIỐNG HỆT – LỆCH LÀ DỪNG: bộ máy là đường phân tích DUY NHẤT cho mọi tab kèo bóng đá; bộ máy chỉ được thay đổi CÙNG LÚC và GIỐNG HỆT A1 (sửa đổi, bổ sung quy chuẩn, kèo mới hoàn toàn, bài học rút ra). Mỗi bản quy chuẩn có MÃ PHIÊN BẢN (12 ký tự đầu SHA-256 của văn bản A1 = rules/quy_chuan.md); bộ máy ghim mã này (registry.A1_VERSION) và mỗi tab kèo mang mã này trong siêu dữ liệu 'quy_chuan_a1' ghi cùng lúc với ô A1; ô A1 có cảnh báo khi sửa tay. TRƯỚC MỖI LẦN PHÂN TÍCH và trong bước kiểm, bộ chạy (rules/a1_sync.py) đối chiếu: mã của văn bản A1 = mã bộ máy = mã trên TẤT CẢ các tab; khi cần kiểm toàn văn thì so ghi chú A1 từng tab với quy_chuan.md từng ký tự. Lệch bất kỳ chỗ nào → NGỪNG PHÂN TÍCH NGAY, không chấm, không ghi sheet, không báo kèo, báo người dùng tab/nơi lệch; chỉ phân tích tiếp khi đã đồng bộ lại đủ A1 mọi tab + bộ máy. (j) SỬA ĐỔI – BỔ SUNG – BÀI HỌC PHẢI ĐỦ VÀ ĐÚNG Ý Ở CẢ A1 LẪN BỘ MÁY: (1) SỬA ĐỔI một quy chuẩn: nội dung mới phải giống nhau ở A1 và bộ máy – sửa ngưỡng, điều kiện, cách hạ tier, thị trường áp dụng trong A1 thì sửa đúng chỗ đó trong bộ máy, không bên nào còn giữ bản cũ. (2) BỔ SUNG quy chuẩn mới: thêm ĐẦY ĐỦ và ĐÚNG Ý ở cả hai – A1 ghi rõ điều kiện, tác động (hạ mấy bậc / tối đa tier nào / chỉ ghi chú, không nâng) và thị trường áp dụng; bộ máy cài đúng điều kiện và tác động đó, có bước kiểm hiện trong dòng 'Đã kiểm quy chuẩn'. (3) BÀI HỌC RÚT RA (mục 14) làm y như bổ sung quy chuẩn: chỉ có hiệu lực khi đã vào cả A1 lẫn bộ máy. (4) CÁCH KIỂM: mỗi mục 0–31 có MÃ MỤC riêng (12 ký tự đầu SHA-256 của chính văn bản mục đó) ghim trong bộ máy (registry.MUC_HASH) → sửa chữ mục nào trong A1 mà bộ máy chưa cập nhật mục đó (hoặc ngược lại) thì bộ chạy báo ĐÚNG MỤC bị lệch và DỪNG. Mỗi quy chuẩn do bộ máy chấm có CA KIỂM Ý NGHĨA (rules/kiem_thu.py): ví dụ dựng sẵn ghi rõ 'theo A1 thì kèo như thế này phải ra kết quả gì' – mọi ca phải ĐẠT trước mỗi lần phân tích; sửa đổi/bổ sung/bài học ở mục nào thì phải sửa/thêm ca kiểm của mục đó theo đúng ý mới; mục bộ máy chấm mà không có ca kiểm, hoặc có ca không đạt → DỪNG. (5) Sau mỗi lần sửa đổi/bổ sung/bài học: lập lại bảng đối chiếu A1 ↔ bộ máy (rules/DOI_CHIEU_A1_BO_MAY.md: từng mục A1, chỗ bộ máy thực hiện, ca kiểm ý nghĩa và kết quả, mã từng tab) và gửi người dùng xem. (k) BÀI HỌC SAU TRẬN CẬP NHẬT NGAY – RR TUẦN ÂM THÌ CHỜ DUYỆT (theo người dùng 28/11): mọi tab kèo bóng đá chỉ phân tích theo A1 + bộ máy; tab 'Tổng kết RR tuần' và 'Kèo đã vào' chỉ GHI KẾT QUẢ, bộ máy không đọc chúng để chấm kèo. (1) BÀI HỌC RÚT RA SAU MỖI TRẬN / MỖI LƯỢT CHẤM: BẮT BUỘC cập nhật LIÊN TỤC, NGAY, không cần chờ duyệt – để kinh nghiệm không bị mất và không lặp lại sai lầm. Chỉ rút bài học khi có nguyên nhân rõ, có số liệu (không lấy dao động ngẫu nhiên làm bài học); ghi vào mục 14 của A1 và cài vào bộ máy CÙNG LÚC theo mục 0(j) (điều kiện, tác động, thị trường, ca kiểm, mã mục, ghi A1 đủ các tab, đọc ngược kiểm toàn văn); áp từ lần phân tích kế tiếp, không chấm lại kèo đã chốt/đã đá; báo người dùng bài học mới kèm bảng đối chiếu. (2) RR TUẦN ÂM (tổng kết tuần mục 18: nhóm RR âm nhiều hoặc âm 2 tuần liên tiếp) = dấu hiệu quy chuẩn cho mọi tab đang có vấn đề → chỉ LẬP ĐỀ XUẤT 'CHỜ DUYỆT' ghi ở tab 'Tổng kết RR tuần' và báo người dùng; người dùng tự review và báo khi nào sửa; không tự sửa A1, bộ máy, ngưỡng hay trọng số vì RR tuần.
### Nguồn dữ liệu và chuỗi dự phòng
Áp cho CL, EL, PL, LL, BL, SA, PT, NL và J1 ở phân tích, chốt và chấm. Chỉ thêm nguồn web đã trả HTTP 200, đọc được dữ liệu đúng trận/đội, có mốc thời gian và có đối chiếu trong results/nguon_kiem_cloud.json. FM = FotMob trang công khai. Thử API FotMob trước khi chuyển trang công khai và giữ mã trả về trong dấu vết; API 401 ở lượt kiểm 04/12. Bản tin và giá đã lưu được đối chiếu là đầu vào có mốc kiểm, dùng đúng giải, đội và ngày; các miền bị chặn chỉ nằm trong báo cáo kiểm nguồn.

| Mục | Chuỗi theo thứ tự |
|---|---|
| 1–3 Phong độ/kết quả; 15 góc FT/H1; 29 thẻ | FM → ESPN theo đúng hai đội, giờ UTC, loại giải và kỳ thi đấu |
| 4 Phân công trọng tài | FM → J.League chính thức (J1), đúng cặp đội và giờ đá |
| 4 Hồ sơ thẻ trọng tài | FM (12 tháng) → PitchLabStats (J1, cùng giải, cùng mùa với trung bình giải, từ 10 trận). Ghi mùa, ngày trận gần nhất trong mẫu và cỡ mẫu. Ghi lý do khi thiếu đỏ/lỗi |
| 6 Giá bàn | Giá người dùng gửi → bản giá Pinnacle có thời điểm → Pinnacle Arcadia guest (dữ liệu công khai của www.pinnacle.com) → gói Anti (nhà cái khác, mục 33). Chỉ ghép đúng nhà/khách và UTC |
| 6 Giá góc/thẻ | Giá do người dùng gửi → gói Anti (mốc chính đủ hai cửa cùng nhà cái, Pinnacle trước), đúng trận/cửa/mốc |
| 7 Lực lượng/chấn thương/treo giò | FM → bản tin đã đối chiếu theo ngày, giải và đội → J.League chính thức (án theo trận J1) → Transfermarkt JAP1 (bổ sung trường hợp có lý do và mốc ngày). Danh sách án chỉ xác nhận phần treo giò. Risk of suspension ghi riêng là nguy cơ ở vòng sau. Ghi tên, lý do, mốc cập nhật hoặc mốc kiểm, ngày trở lại khi có |
| 27 XI dự kiến | FM → bản tin đã đối chiếu → XI đã công bố của J.League (J1) → Sports Mole (Team News, đủ hai XI dự kiến, đúng trận và có ngày cập nhật) |
| 27 XI chính thức | FM → ESPN → J.League chính thức (J1), mỗi đội đủ 11 starter |
| 22 xG | FM cho cả hai đội, lưu số trận thực có xG. Từ 6 trận mỗi đội mới đủ để trộn xG |
| 23 BXH/mục tiêu | FM → ESPN → Sports Mole (preview có mốc cập nhật và BXH cùng giải trước giờ đá). Ghi “suy từ BXH”, điểm so với mốc cạnh tranh và số trận còn theo lịch mùa khi có. Cờ hết động lực cần bằng chứng riêng |
| 23 Lịch/nghỉ/xoay tua | FM → ESPN |
| 25 Elo | ClubElo web cho đội có dữ liệu ClubElo; Elo BXH FM cho J1 theo mục 25 |
| 31 H2H | FM → ESPN. Ghi số lần có lãi tương đương/số trận có đủ dữ liệu, tách toàn mẫu và mẫu đúng sân nhà hiện tại |
| 13 Thực tế sau trận | FM → ESPN cho bàn FT, góc FT/H1 và thẻ |

(l) Cổng nguồn bắt buộc. Từng mục lưu trạng thái, nguồn đã dùng, giờ kiểm UTC và danh sách nguồn đã thử trong engine và sheet_engine. Khi hết chuỗi ghi “Thiếu nguồn” trên Sheet; danh sách nguồn đã thử chỉ lưu trong hồ sơ (mục 32). Mỗi kèo thiếu mục bắt buộc tối đa C, bỏ Ưu tiên/TOP, ghi lý do ở AY. Khi nguồn khả dụng chưa công bố XI chính thức hoặc trọng tài trước giờ đá, ghi “Chưa công bố” (nguồn đã thử lưu hồ sơ, mục 32). XI chính thức chờ công bố hợp lệ ở phân tích; đến chốt T−20 phải có XI chính thức hai đội. Trọng tài chưa công bố làm kèo thẻ tối đa C. Kết quả chưa công bố thì chờ; kết quả thiếu sau khi thử nguồn thì giữ trạng thái chờ, mức C trong hồ sơ chấm, bỏ Ưu tiên/TOP của lượt chấm và không tính RR.

| Thị trường | Phân tích (thêm vào mục chung) | Chốt (thêm vào mục chung) | Chấm |
|---|---|---|---|
| Chung | Phong độ, giá, lực lượng, BXH/mục tiêu, lịch/nghỉ, XI dự kiến, H2H, trạng thái XI chính thức | Phong độ, giá, lực lượng, BXH/mục tiêu, lịch/nghỉ, H2H, XI chính thức | Chờ số đã xác minh |
| Chấp bàn / Tài Xỉu bàn | xG | xG | Bàn FT |
| Tài Xỉu góc FT / Chấp góc FT | Góc FT | Góc FT | Góc FT |
| Tài Xỉu góc H1 | Góc H1 | Góc H1 | Góc H1 |
| Thẻ | Trọng tài, hồ sơ trọng tài, thẻ | Trọng tài, hồ sơ trọng tài, thẻ | Vàng + 2×đỏ |

### Bài học 04/12
| Lỗi gặp | Nguyên nhân | Cách chặn trong bộ máy | Ca trong kiem_thu.py |
|---|---|---|---|
| 01 Metadata A1 cũ; cổng ĐẠT khi thiếu metadata | Kiểm tùy chọn bản đọc | require kiểm đủ mọi tab kèo ở cổng và audit | 13.1 |
| 02 Kế hoạch vùng được trình ghi đếm 0 | Hai định dạng lệch | Xuất từng ô, kiểm đầu vào trình ghi | 13.2 |
| 03 CL lệch cột, PL trùng chấp góc, BL trùng tên/khối | Áp sơ đồ chung và đối chiếu tên thô | Bảng cột theo giải, khóa ngày/trận/thị trường/đội, chọn khối mới đúng cặp | 13.3 |
| 04 J1 thiếu lực lượng/XI và ghi trùng cầu thủ | ESPN không bù tin đội khi FotMob API 401; dùng nhầm XI trận trước | Đọc FM công khai, gộp từng cầu thủ, đối chiếu XI có nguồn | 13.4, 14.4 |
| 05 Lịch, xoay tua và mục tiêu 8/10 trận J1 thiếu | Tin mục tiêu rời hoặc thiếu căn cứ BXH | Lưu lịch cả hai phía, suy có căn cứ hoặc nêu thiếu | 13.5, 14.3 |
| 06 J1 và các tab thiếu H2H có kiểm chứng | Đường ESPN thay FotMob bỏ H2H, mất phút 90/ID | Hai nguồn theo trường, cùng sân riêng, kiểm AET/Pen | 13.6 |
| 07 Phong độ thiếu cúp châu lục hoặc lẫn giải hạng dưới | Danh mục giải cứng, thiếu vòng loại | Chọn giải cao nhất theo đội, giữ C1/EL/ACL Elite/Two | 13.7 |
| 08 H1 dưới 8 mẫu vẫn có giá và tier | Hồ sơ không mang cỡ mẫu sau bù | Kiểm cỡ mẫu FT/H1 so khối phong độ; chặn mốc/giá | 13.8 |
| 09 xG và trọng tài thiếu số/lý do | Đọc tổng hợp không đối chiếu mẫu gốc | Đếm số trận xG, chuẩn hóa nhãn và lý do từng trường trọng tài | 13.9 |
| 10 Nhãn chốt, mẫu và ô tràn cũ | Cấu hình hiển thị bỏ tab hoặc mô phỏng thiếu ô | Kiểm lại nhãn/công thức và B1 theo tab | 13.10 |
| 11 Dấu ✓ khi thiếu và Ưu tiên/TOP sai | Suy trạng thái từ câu chữ; audit chỉ so ô | Trạng thái có cấu trúc, kiểm nội dung AV/AY/BK và nhãn | 13.11, 14.2 |
| 12 Giá và cache thỉnh thoảng khớp sai trận | Ghép một đội hoặc chỉ kiểm ID | Xác minh hai đội, giờ UTC, kiểm HTTP Arcadia, loại cache sai | 13.12 |
| 13 Thiếu hồ sơ và lỗi kỹ thuật không vào biên bản | Đầu vào thiếu gây traceback | Dừng rõ tên tệp và lưu biên bản, lưu hồ sơ mỗi lượt đạt | 13.13 |
| 14 Chấm kết quả thiếu chỉ tiêu | Dữ liệu chưa ra hoặc nguồn thiếu một trường | Thử đủ chuỗi cho chỉ tiêu thực tế, giữ chờ và bảo toàn RR | 14.5 |

**Bộ máy:** Quy trình theo lịch • khuon/nguon.py: REQUIRED, resolve, apply; khuon/chay.py, rules/a1_sync.py, rules/audit.py, rules/noi_dung.py và khuon/kiem_du.py

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Các mục 7, 23, 27 có lý do thiếu dữ liệu và trạng thái đúng
- ✔ ĐẠT — C00.2/C02.2: Truy nguồn FotMob thật trên AX, không chấp nhận chỉ điền nhãn
- ✔ ĐẠT — C00.1/C00.3: kế hoạch có đúng ghi chú và metadata A1 cho mọi tab kèo (9 tab)
- ✔ ĐẠT — Cổng thiếu mục bắt buộc phải chặn và không có kế hoạch
- ✔ ĐẠT — Cổng đủ dữ liệu và lý do thiếu hợp lệ thì xuất đúng kế hoạch
- ✔ ĐẠT — Cổng chặn dấu ✓ khi không có dữ liệu
- ✔ ĐẠT — Cổng chặn FotMob API 401 khi chưa thử trang công khai
- ✔ ĐẠT — Audit so ô theo giá trị: Sheet đổi "0,0" thành 0 không phải lệch, mốc khác nhau vẫn lệch
- ✔ ĐẠT — Kế hoạch A1 xuất JSON có requests là MẢNG đối tượng, không phải chuỗi
- ✔ ĐẠT — 13.1 – A1 thiếu biến, thiếu tab chặn cổng và audit
- ✔ ĐẠT — 13.2 – Cổng → trình ghi khô, giá trị khớp và từ chối trùng/rỗng/lạ
- ✔ ĐẠT — Trình ghi đọc lại đủ ô trong các URL đã mã hóa dưới giới hạn
- ✔ ĐẠT — 13.13 – CLI thiếu đầu vào báo tên tệp và lưu biên bản
- ✔ ĐẠT — 14.1 – Nguồn chính lỗi, dùng nguồn kế với đầy đủ dấu vết
- ✔ ĐẠT — 16.7 – Chuỗi nguồn mới: ưu tiên, dấu vết và nhóm giá thị trường
- ✔ ĐẠT — Mục 0(l) – ô đủ mọi lý do thiếu nguồn hiện hành; mục thiếu theo A1 cũ ghi thêm không chặn (11/12)
- ✔ ĐẠT — A1 = bộ máy – mọi mục A1 có phần bộ máy và ca kiểm (thiếu → cổng chặn)
- ✔ ĐẠT — Mục 0(e)(g)(i) – 9 tab: A1, bộ máy và mọi nguồn cùng một danh sách; Serie A, Liga Portugal, Eredivisie chấm y hệt giải khác
- ✔ ĐẠT — FotMob lỗi khi lấy trang đội → coi như thiếu nguồn, lượt không sập (22/12)
- ✔ ĐẠT — Cờ odds lạ (ĐANG THỬ) – đúng giải và loại kèo, từ 26/12, không đổi tier/R; báo cáo tách có cờ và không cờ
- ✔ ĐẠT — Phong độ + đối đầu thử (ĐANG THỬ) – cờ ăn may đúng cửa, từ 26/12, không đổi tier/R; kỳ vọng 30 trận không nhìn trước; đối đầu PT/J1 cùng giải
- ✔ ĐẠT — Đo song song tiêu chí còn yếu (ĐANG THỬ) – khớp EV máy, trừ La Liga, từ 26/12, không đổi tier/R
- ✔ ĐẠT — Đo trọng số 35/35/30, 40/35/25 và bản bỏ giới hạn lệch 8 điểm (ĐANG THỬ) – khớp tier máy, giữ bước hạ khác, trừ La Liga
- ✔ ĐẠT — Kèo mới hoàn toàn thiếu hàm xu hướng 5 trận → bộ máy dừng, không chấm
- ✔ ĐẠT — Kèo mới hoàn toàn được chấm bằng phần chung (6, 8, 15, 16, 14(8b), 23, 27)

### Mục 1 — ✔ khớp (mã 56faf0a9c2c3)
**A1:**

1. Dữ liệu: 8–15 TRẬN GẦN NHẤT (mặc định 15, TỐI ĐA 15 – Nam 15/12/2026: mở rộng từ 10 lên 15 để một trận đột biến không kéo lệch mẫu; áp cho trận đá từ 17/12/2026 giờ VN, trận trước đó giữ mẫu 10) mỗi đội theo ngày đá thực tế, gồm giải VĐQG (giải cao nhất của nước đó) + C1 (Champions League) + Europa League (kể cả vòng loại). Không lấy cúp quốc nội, giao hữu, Conference League. Giải châu Á (J1 League…): cúp châu lục = AFC Champions League Elite/Two, tính như cúp châu Âu (bỏ sót ACL là sai mục 1 – lỗi J1 27/11).

**Bộ máy:** Khâu nạp dữ liệu (run_day) + kiểm đầu vào (audit) • khuon/nap.mau10 + khuon/giai.mau_tran (15 trận từ 17/12, trước đó 10): mẫu VĐQG + C1/EL (ACL với giải châu Á); audit kiểm đầu vào

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mẫu chỉ VĐQG + C1/EL (+ACL); không cúp quốc nội
- ✔ ĐẠT — C01.1: ACL Two và Elite East là hai nhãn riêng
- ✔ ĐẠT — 13.7 – Primary league theo hạng, vòng loại và loại cúp quốc nội
- ✔ ĐẠT — Mục 1 – cỡ mẫu 10/15 theo ngày đá của dòng kèo, trận 16/12 chỉ cần 10 (16/12)
- ✔ ĐẠT — Mục 1 – gói Anti: phong độ chỉ VĐQG cao nhất + cúp châu lục; cúp quốc nội/hạng dưới → chặn (Nam 11/12)
- ✔ ĐẠT — Mục 1 (Nam 15/12): mẫu 15 trận VĐQG + cúp châu lục cho trận từ 17/12 (giờ VN), trước đó 10; bù số liệu tối đa đúng số mẫu
- ✔ ĐẠT — Mục 1/33 C33.8: gói Anti trận từ 17/12 cần 15 trận phong độ (8–14 phải có lý do), trận trước 17/12 giữ 10

### Mục 2 — ✔ khớp (mã 50256dcae16a)
**A1:**

2. Bù số liệu: FotMob là nguồn chính. Thử API FotMob; khi trả 401 hoặc lỗi, đọc JSON nhúng trên trang công khai đúng ID giải/đội/trận. Bổ sung từng trường theo chuỗi đã kiểm ở mục 0(l). Ghi rõ nguồn, thời điểm và lý do nếu còn thiếu. Nếu vẫn thiếu góc/góc H1/thẻ, lùi dần trong các trận cúp châu lục hợp lệ có số cho đủ số trận mẫu mục 1 (15; trận trước 17/12: 10); đánh dấu '• BÙ SỐ LIỆU' và liệt kê mẫu H1 riêng nếu khác mẫu FT. không để trống nếu còn nguồn. Không dùng số liệu giả (toàn 0).

**Bộ máy:** Khâu nạp dữ liệu (run_day) + kiểm đầu vào (audit) • run_day: bù số liệu từ trận C1/EL gần nhất

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — C02.2/C11.1: API 401 dùng __NEXT_DATA__, từ chối ID khác, tái dùng cache
- ✔ ĐẠT — C02.1–2: ESPN chỉ bù dữ liệu H1/thẻ thiếu, giữ góc FT và xG FotMob
- ✔ ĐẠT — C02.1: Mẫu H1 bù độc lập, trận cúp chỉ bù ô thiếu

### Mục 3 — ✔ khớp (mã d10da4adccc6)
**A1:**

3. Bảng phong độ (cột L trở đi): số trận mẫu mục 1/đội (15; trận trước 17/12: 10) + dòng 'TB n TRẬN' (T-H-B, bàn H1/FT, góc H1/H2/FT, góc đội/đối thủ, vàng, đỏ, thẻ quy đổi, cầm bóng, sút, sút trúng, phạm lỗi, cứu thua) + cột 'Ghi chú' chỉ ghi chỉ số thiếu và lý do, xG; không ghi tên nguồn hay mã trận (mục 32).

**Bộ máy:** Khuôn ghi sheet • khối phong độ trong dải vung_phong_do của khuon/giai.py (cong_chan.khoi_bo_sung chỉ cấp dòng trong dải; cổng C3.2)

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — C03.1/C20.1: TB ghi đúng số quan sát và T–H–B theo từng sân
- ✔ ĐẠT — C3.2/C4.2 – phong độ/trọng tài ngoài dải khung đọc bị chặn

### Mục 4 — ✔ khớp (mã 658296451e0e)
**A1:**

4. Khối 'TRỌNG TÀI CÁC TRẬN' ngay dưới bảng phong độ: tên, phạm vi mẫu ('12 tháng' hoặc 'mùa …, qua …' – không ghi tên nguồn, mục 32), số trận, vàng TB 12 tháng (FotMob) hoặc TB mùa ghi rõ (PitchLabStats cho J1) so với TB giải cùng phạm vi, đỏ, lỗi/trận, nếu chưa biết tên ghi 'Chưa công bố' kèm lý do (nguồn đã thử lưu hồ sơ), đánh giá (NHẸ TAY / TRUNG BÌNH / CHẶT TAY / MẪU MỎNG / CHỜ CÔNG BỐ) và ảnh hưởng tới kèo thẻ.

**Bộ máy:** Khuôn ghi sheet • nap.py / nguon_web.py (J.League, PitchLabStats); nap.py / nguon_web.py (J.League, PitchLabStats); khối trọng tài trong dải vung_trong_tai của khuon/giai.py, khung đọc ở khuon/hien_thi.py (phong_do.py / noi_dung.py)

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Trọng tài chưa công bố chỉ đạt khi có lý do
- ✔ ĐẠT — C04.1/C04.2: Khối trọng tài J1 có nguồn/lý do và nhãn đúng
- ✔ ĐẠT — 16.4 – J.League: trọng tài đúng trận và giờ đá
- ✔ ĐẠT — 16.5 – PitchLabStats: khớp trọng tài, mẫu thẻ cùng mùa trước trận
- ✔ ĐẠT — C3.2/C4.2 – J1 L5 đọc thêm dải mở rộng (chạy lại không đổi); ghi ngoài dải bị chặn

### Mục 5 — ✔ khớp (mã 1f62da4fcdf9)
**A1:**

5. Kèo thẻ BẮT BUỘC xét trọng tài và tính chất trận (mục 24). LỌC VÀO KÈO THẺ (Nam 11/12, thay quy tắc B/C+ cũ; review RR 23/11–06/12: thẻ 90 kèo −6,38R, trong đó giá > 2,0 có 17 kèo −10,78R và Tài thẻ trận quá lệch 14 kèo −8,68R; kèo đạt lọc dưới đây 31 kèo +13,38R, hai tuần đều dương): (T1) kèo thẻ chỉ VÀO (Tier C+, ½R mô phỏng) khi đủ cả: giá cửa chọn ≤ 2,0; xác suất mô hình (EV mô hình + 1)/giá trừ xác suất công bằng ≥ 5 điểm % (thiếu giá cửa kia → không vào); trọng tài đủ mẫu ≥ 10 trận và không ngược cửa chọn từ 0,5 vàng/trận trở lên (lệch theo cửa chọn > −0,5). Thiếu một điều kiện → Tier C (không vào). Các giới hạn mục 24 và 29 (trận QUÁ LỆCH, derby/trận quyết định với Xỉu thẻ, tin lực lượng, kèo bất thường) áp tiếp sau T1. (T3) TẠM KHÓA Tier A/B cho kèo thẻ: thẻ tối đa C+, không có nhãn 'Thẻ ưu tiên' cho đến khi có ≥ 30 kèo thẻ đã vào với RR dương (xét lại ở tổng kết tuần). (T2, chờ backtest) Hạ kỳ vọng thẻ 0,2 thẻ (mô hình đang dự báo cao hơn thực tế +0,22) – chưa áp. Kèo thẻ tính RR RIÊNG (mục 29): RR thẻ chính thức = kèo thẻ đã VÀO (C+); RR toàn bộ kèo thẻ ghi kèm để tham khảo.

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '5' • áp cho: Thẻ

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Thẻ đạt T1 (giá ≤ 2,0, mô hình lệch thị trường ≥ 5 điểm, trọng tài đủ mẫu không ngược) → C+ (½R); khóa A/B (T3, Nam 11/12)
- ✔ ĐẠT — Thẻ: trọng tài thiếu mẫu (< 10 trận) → không lên B
- ✔ ĐẠT — Biên T1: giá thẻ 2,00 → C+; 2,01 → C (không vào)
- ✔ ĐẠT — Biên T1: mô hình lệch thị trường 5,1 điểm → C+; 4,9 điểm → C
- ✔ ĐẠT — T3: thẻ không lên A/B kể cả mẫu 90%, trọng tài +1,0, kỳ vọng lệch mốc 2,0
- ✔ ĐẠT — T1: Tài thẻ giá 2,30 dù EV cao → C (không vào)
- ✔ ĐẠT — Biên: trọng tài đủ 10 trận → C+; 9 trận → C (không vào)
- ✔ ĐẠT — T1: thiếu xác suất công bằng (thiếu giá cửa kia) → C
- ✔ ĐẠT — Thẻ C+: trọng tài ngược −0,49 → C+; −0,51 → C
- ✔ ĐẠT — T1 không xét mẫu co: mẫu co thấp vẫn C+ khi đạt T1
- ✔ ĐẠT — T1: mô hình ngược chiều (EV mô hình < 0) → C
- ✔ ĐẠT — T1: không có sàn giá – giá 1,60 lệch 7,5 điểm → C+

### Mục 6 — ✔ khớp (mã 25179eca30e8)
**A1:**

6. Trước trận: cập nhật liên tục; chốt 20 phút trước giờ đá cho mọi trận của khung (người dùng 01/12, xác nhận 04/12) (trọng tài, đội hình, odds, chấn thương), phân tích lại đủ 6 thị trường (chấp bàn, tài xỉu bàn, góc FT, góc H1, thẻ, chấp góc FT; J1, Eredivisie bỏ thẻ theo mục 29g), xếp lại tier, gửi người dùng 2 kèo tự tin nhất mỗi khung. Kèo/mốc/odds KHÔNG tìm được thì BỎ TRỐNG (không tự đoán, không bịa), người dùng sẽ tự điền; khi có giá thì chấm lại ngay theo đủ mục 8, 15, 16. Nguồn giá: người dùng đã gửi giá kèo nào (mọi thị trường, kể cả chấp bàn và tài xỉu bàn) thì CHỈ dùng giá người dùng gửi để phân tích, không tìm thêm giá từ nguồn khác (Nam 08/12, mọi tab); chấp bàn và tài xỉu bàn người dùng chưa gửi giá thì lấy Pinnacle (Odds API) mới nhất, không có Pinnacle thì lấy giá nhà cái khác trong gói Anti; góc FT, góc H1, thẻ, chấp góc lấy giá Anti tìm được từ nhiều nguồn (gói Anti mục 33, mốc chính đủ hai cửa cùng một nhà cái, ưu tiên Pinnacle) khi người dùng chưa gửi (Nam 11/12: người dùng chỉ gửi giá khi Anti không tìm được); KHÔNG dùng giá quy đổi từ 1X2 hay giá tự ước tính (có giá quy đổi → coi như chờ giá, tier C). CÁCH GỌN (Nam 05/12, tiết kiệm token; sửa 23/12): CHỈ cho lượt chấm 06:07 (mục 13) – bộ máy (Codex) chạy toàn bộ lượt chấm, cổng chặn ĐẠT 0 lỗi, Claude chỉ kiểm cơ bản đúng A1 = bộ máy (mã A1, cổng, kế hoạch đúng vùng; không phân tích lại sâu, không tự tính lại), rồi luồng 03 ghi + đọc ngược và báo một tin. KIỂM KỸ LƯỢT CHỐT (Nam 23/12, mọi tab): lượt chốt 20 phút trước giờ đá, cổng ĐẠT 0 lỗi xong Claude soi từng kèo (đội hình chính thức, giá, EV, từng bước tier, Ưu tiên, lý do đổi tier; A/B trước) rồi mới ghi và báo, chậm nhất 8 phút trước giờ đá; không chỉnh tier tay. Phân tích người dùng yêu cầu (kể cả khi người dùng gửi giá) vẫn làm ĐẦY ĐỦ.

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '6' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc, Thẻ

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Giá quy đổi từ 1X2 (không phải giá nhà cái) → coi như chờ giá, C
- ✔ ĐẠT — C06.1/C17.6: thiếu T−20, thiếu tên khối RR hoặc sai thứ tự hiển thị bị báo lỗi
- ✔ ĐẠT — 13.12 – Hai đội + giờ UTC, loại cache sai ID trận theo cặp đội
- ✔ ĐẠT — 16.8 – Pinnacle công khai: đúng trận và giá FT từ Arcadia khi Odds API 401
- ✔ ĐẠT — Mục 6 – tên Pinnacle (Arcadia) khớp FotMob ở 6 giải (Alaves, Deportivo La Coruna, Bayern Munich, Bodø, Białystok…)
- ✔ ĐẠT — C06.4 – kế hoạch xóa trống giá/mốc/cửa đang có trên Sheet bị chặn; điền giá hoặc giữ nguyên thì qua
- ✔ ĐẠT — Mục 6 – giá nhà cái ghi giờ đá lệch ≤ 3 giờ vẫn khớp đúng cặp đội (Man Utd – Coventry 15:00 vs 15:30), khác ngày/đảo sân không khớp
- ✔ ĐẠT — C06.5 – mọi kèo người dùng gửi giá phải có đúng mốc + giá trong bộ máy và ô giá trên Sheet, thiếu/lệch là chặn, chỉ xét trận trong lượt (08/12)
- ✔ ĐẠT — Mục 6 – người dùng đã gửi giá chấp/tài xỉu bàn thì chỉ dùng giá đó, không lấy Pinnacle (Nam 08/12)
- ✔ ĐẠT — Mục 6/33 – Nam chưa gửi giá: góc/thẻ/chấp góc lấy giá Anti nhiều nguồn (Pinnacle trước); Nam gửi thì chỉ giá Nam (Nam 11/12)
- ✔ ĐẠT — Ảnh giá sát giờ: bỏ trận đang đá và ngày khác, đo đúng ảnh cuối trước giờ đá, đúng mốc kể cả mốc phụ
- ✔ ĐẠT — Giá Pinnacle: lỗi 401/5xx/mạng nhất thời thì thử lại tối đa 3 lần, không mất giá cả giải
- ✔ ĐẠT — Mục 6, 25 – tên đội Serie A, Liga Portugal, Eredivisie khớp giữa các nguồn và có ClubElo

### Mục 7 — ✔ khớp (mã 5c199614424f)
**A1:**

7. Tin lực lượng: chấn thương, treo giò, đội hình dự kiến. Ghi riêng hai đội ở AV dòng chấp bàn. Nếu API FotMob lỗi, đọc trang trận công khai để lấy tin lực lượng, đội hình, trọng tài và BXH; đối chiếu nguồn khác khi có. Khi đội có danh sách `unavailable` trong dữ liệu đội hình FotMob, mục lực lượng của đội đủ nguồn kể cả danh sách rỗng. Nhóm trống ghi “không”; nguồn và giờ kiểm lưu trong hồ sơ, không ghi lên Sheet (mục 32). Trên Sheet chỉ ghi tên TRỤ CỘT vắng/nghi ngờ (cầu thủ ít ra sân chỉ ghi số lượng), sơ đồ và trụ cột có thể dự bị theo mục 32(c). Cầu thủ nghi ngờ hoặc có tin mâu thuẫn vẫn ghi “chưa xác nhận”, không làm danh sách thành thiếu nguồn. Đội thiếu khóa `unavailable` thì thử nguồn kế tiếp theo mục 0(l); hết chuỗi ghi “Thiếu nguồn” (các nguồn đã thử lưu hồ sơ). Đội hình FotMob có `lineupType` là `predicted` và đủ 11 người được dùng cho XI dự kiến mục 27. Bỏ qua XI trận trước (`lastStarting11`/`lastMatch`) khi xét XI dự kiến.

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '7' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc, Thẻ • nap.luc_luong / nguon_web.py (án J1, Transfermarkt); AV và BK dòng chấp bàn, trạng thái 7 trên mọi kèo

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Tin lực lượng phản bác (hạ) → hạ 1 bậc
- ✔ ĐẠT — Thiếu khối lực lượng bị báo lỗi
- ✔ ĐẠT — C07.1: Án Yuta Arai đi vào lực lượng Tokyo Verdy đúng ngày
- ✔ ĐẠT — 13.4 – Hợp nhất từng cầu thủ, mâu thuẫn và XI trận trước
- ✔ ĐẠT — 15.1 – Danh sách vắng FotMob đủ kể cả nhóm trống và danh sách rỗng
- ✔ ĐẠT — 15.2 – Cầu thủ nghi ngờ vẫn ghi chưa xác nhận trong danh sách đủ
- ✔ ĐẠT — 15.3 – Thiếu khóa unavailable thì thử nguồn kế, XI trận trước không dùng
- ✔ ĐẠT — 16.1 – J.League: đúng giải, đội, ngày áp án và giờ công bố
- ✔ ĐẠT — 16.2 – Transfermarkt JAP1: án hiện tại, nguy cơ vòng sau và độ phủ
- ✔ ĐẠT — Mục 7/33 – XI dự kiến từ gói Anti bỏ qua XI trận trước (lastStarting11), lấy nguồn dự kiến kế tiếp (11/12)

### Mục 8 — ✔ khớp (mã 8e09e8271615)
**A1:**

8. Chấm kèo (BẢN THỬ từ 28/11 – (a)(b), so sánh với cách cũ ở tổng kết tuần 30/11): (a) mẫu = tỷ lệ đạt trong các trận mẫu mục 1 của hai đội (15 trận/đội; trận trước 17/12: 10) (gộp, tính hoàn/thắng-thua nửa); MẪU CO VỀ THỊ TRƯỜNG = (mẫu + xác suất công bằng nhà cái)/2 trước khi tính EV và lợi thế; hòa vốn = 1/odds (giá người dùng nếu có). (b) Xác suất mô hình theo mục 19. Xác suất công bằng = (1/odds cửa chọn) ÷ (1/odds cửa chọn + 1/odds cửa kia). Xác suất ước tính = 40% mô hình + 30% mẫu đã co + 30% công bằng (thiếu giá cửa kia: 55% mô hình + 45% mẫu); RIÊNG kèo GÓC FT (Nam duyệt 11/12 sau backtest 178 kèo góc 23/11–06/12: mô hình góc FT dự báo kém hơn thị trường, Brier 0,2437 so với 0,2360 sau sửa, RR 1R −18,06R → −5,11R, tốt hơn ở cả hai tuần): kỳ vọng góc co 50% về mốc thị trường trước khi tính xác suất mô hình (λ = (kỳ vọng + mốc)/2, phương sai 1,35λ) và trọng số 10% mô hình + 30% mẫu đã co + 60% công bằng; góc H1 và chấp góc giữ 40/30/30 (backtest không cải thiện); EV% = xác suất ước tính × odds − 1. Tier A: EV ≥ 10%, EV mô hình ≥ 10%, lệch so với thị trường (ước tính − công bằng) ≤ 8 điểm %, mẫu thô nghiêng hơn thị trường, mẫu đã co ≥ hòa vốn, tin tức/trọng tài không phản bác. Kèo đạt A/B mà lệch thị trường > 8 điểm → tối đa C+, không Ưu tiên/TOP (rà soát 28/11: nhóm lệch > 8 điểm 12 kèo ROI −23,8%, dự báo thắng 63% – thực tế 40%). Tier B: EV ≥ 5%, EV mô hình > 0, mẫu thô nghiêng hơn thị trường, mẫu đã co ≥ hòa vốn. C+ (mục 18b): EV ≥ 2%, mẫu đã co ≥ hòa vốn +3 điểm, odds ≥ 1,65, mô hình cùng chiều, mẫu ≥ 8 trận (dưới 8 → C). Mô hình NGƯỢC CHIỀU → tối đa C. Kèo thẻ vẫn theo mục 5. Chờ giá: kèo chưa có giá thật luôn tier C (không vào); nếu mẫu ≥ 65% và mô hình ≥ 58% thì ghi 'đủ B chờ giá' để chấm lại ngay khi có giá. Kết luận ghi 'mẫu x% / hòa vốn y% • EV +z% (mô hình w%) • kỳ vọng …' và '[Thử mục 8 (a)(b); tier cách cũ: …]'. Cách cũ (để so sánh): A = mẫu ≥ hòa vốn +25 điểm & EV ≥ 12%; B = mẫu ≥ hòa vốn +9 điểm, mẫu ≥ 55%, EV ≥ 5%.

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '8' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Kèo chuẩn đủ điều kiện (EV ≥ 10%, EV mô hình ≥ 10%, lệch thị trường ≤ 12, mẫu nghiêng hơn thị trường) → A
- ✔ ĐẠT — EV 6% (≥ 5%), mô hình > 0 → B
- ✔ ĐẠT — Lệch thị trường > 8 điểm → tối đa C+ (rà soát 28/11)
- ✔ ĐẠT — Mẫu thô KHÔNG nghiêng hơn thị trường → không A/B
- ✔ ĐẠT — Mô hình ngược chiều (EV mô hình < 0) → tối đa C
- ✔ ĐẠT — C+: EV 3%, mẫu co ≥ hòa vốn +3, odds ≥ 1,65, mô hình cùng chiều → C+
- ✔ ĐẠT — Chưa có giá thật → luôn C (đủ B ghi "B chờ giá")
- ✔ ĐẠT — Biên A: EV 10,01% → A; EV 9,99% → B
- ✔ ĐẠT — Biên A: EV mô hình 10,01% → A; 9,99% → B
- ✔ ĐẠT — Biên lệch thị trường: 7,99 điểm → giữ A; 8,01 điểm → C+
- ✔ ĐẠT — Biên lệch thị trường ở tier B: 8,01 điểm → C+; 7,99 → B
- ✔ ĐẠT — Biên B: EV 5,01% → B; 4,99% → C+
- ✔ ĐẠT — Biên C+: odds 1,65 → C+; 1,64 → C
- ✔ ĐẠT — Biên C+: mẫu co ≥ hòa vốn + 3 điểm → C+; + 2 điểm → C
- ✔ ĐẠT — Biên "B chờ giá": mẫu 65% + mô hình 58% → ghi đủ B chờ giá; 64,9% hoặc 57,9% → không
- ✔ ĐẠT — Biên C+: EV 2,01% → C+; 1,99% → C
- ✔ ĐẠT — Trọng số ước tính 40/30/30 (thiếu giá cửa kia 55/45) và mẫu đã co = (mẫu + công bằng)/2 – đúng như A1 mục 8(b)
- ✔ ĐẠT — C+ cần mẫu ≥ 8 trận: 8 trận → C+; 7 trận → C
- ✔ ĐẠT — Kết luận có tier cách cũ để so sánh (mục 8)
- ✔ ĐẠT — Mục 8 – cổng kiểm lệch thị trường tính EV góc FT theo trọng số 10/30/60 (PR 86, 11/12)
- ✔ ĐẠT — Mục 8 (Nam 11/12): góc FT co kỳ vọng 50% về mốc + trọng số 10/30/60; góc H1 giữ 40/30/30

### Mục 9 — ✔ khớp (mã d16aee37363f)
**A1:**

9. Mỗi trận tối đa 2 kèo ưu tiên ('Ưu tiên 1 • …', 'Ưu tiên 2 • …') và CHỈ chọn từ tier B trở lên; trận không có kèo B ghi 'KHÔNG VÀO'; trận đó có kèo C+ ở thị trường khác thì kết luận các dòng còn lại ghi 'C+ ½R ở kèo khác: <tên kèo>' (không ghi chung chung để khỏi đọc nhầm thành tier của dòng); câu chữ tier trong kết luận phải khớp tier của chính dòng đó (C → 'C • không vào', C+ → 'C+ • ½R'), lệch thì cổng chặn (C09.7). Mỗi khung giờ '★ TOP 1 khung hh:mm' và '★ TOP 2 khung hh:mm' cũng chỉ từ tier B trở lên, xếp theo Tier (A trước) rồi EV% cao nhất; khi hai kèo cùng tier chênh EV ≤ 2 điểm thì ưu tiên kèo góc (góc FT, góc H1, chấp góc) (bài học RR kỳ 0); kèo ⚠ bất thường không được Ưu tiên; cửa đội có nguy cơ xoay tua (mục 23b) không được làm TOP; KÈO THẺ KHÔNG chiếm Ưu tiên 1/2/TOP (Ưu tiên thẻ 25–27/11: 1T–5B, −4,25R) – kèo thẻ có nhãn riêng 'Thẻ ưu tiên' theo mục 29; kèo GÓC H1 được ưu tiên khi chọn Ưu tiên/TOP nếu EV chênh ≤ 2 điểm (Ưu tiên góc H1 25–27/11: 6T–1B, +3,99R). (g) Ghi chú thay đổi tier (Nam 05/12, mọi tab kèo): mỗi lượt phân tích lại hoặc chốt làm đổi tier, Ưu tiên hay TOP của kèo đã có trên Sheet thì bộ máy tự thêm ghi chú ô (note, không ghi giá trị) vào ô C1 của tab (ô tên giải cạnh ô chọn ngày; ô cố định, không phụ thuộc ngày đang chọn ở B1 – khối hiển thị dịch dòng theo ngày nên không ghim theo dòng khối), mỗi phần ghi rõ ngày, liệt kê từng kèo: trận, cửa, tier cũ → mới, nhãn cũ → mới, lý do; đồng thời báo lại Nam. Ghi chú GIỮ LỊCH SỬ (Nam 05/12): bộ máy đọc ghi chú C1 và cột A hiện có, phần mới ghi lên đầu rồi nối các ghi chú 9(g) cũ phía sau (không ghi đè, không lặp khi chạy lại); ghi chú 9(g) cũ còn ở cột A được chuyển vào C1 và xóa ở ô cũ. Đổi tier là kết quả quy chuẩn, chỉ cần báo, không sửa tay. Lượt chốt chỉ được đổi tier/Ưu tiên/TOP của trận đang chốt; lượt chấm không đổi tier/Ưu tiên/TOP (cổng C09.5).

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '9' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc, Thẻ • engine.rank sau H2H

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mỗi trận tối đa 2 Ưu tiên, chỉ tier A/B
- ✔ ĐẠT — Cùng tier, EV kém ≤ 2 điểm → kèo góc xếp TOP trên kèo bàn
- ✔ ĐẠT — Cùng tier, EV kém ≤ 2 điểm → góc H1 xếp TOP trên góc FT; kém > 2 điểm → giữ góc FT
- ✔ ĐẠT — Cửa có nguy cơ xoay tua không làm TOP
- ✔ ĐẠT — Chọn Ưu tiên: kèo góc cùng tier, EV kém ≤ 2 điểm → xếp trên kèo bàn
- ✔ ĐẠT — C00.2/C09.1: Lý do xếp hạng nằm sau mục 31, chốt thiếu kiểm tra kép ghi lý do
- ✔ ĐẠT — C09.2: Một trận yêu cầu chốt kéo cả khung vào một lần xếp TOP
- ✔ ĐẠT — 13.11 – Trạng thái dữ liệu và nhãn Ưu tiên thẻ trên ô
- ✔ ĐẠT — 14.2 – Hết chuỗi, tier C, bỏ Ưu tiên/TOP và cổng bắt lỗi
- ✔ ĐẠT — Mục 9(g) – ghi chú C1 luôn có lý do: EV mới + nhận định khi AY không có câu Mục 8/9 (11/12)
- ✔ ĐẠT — Mục 9(g) – đổi tier/Ưu tiên/TOP so với Sheet → ghi chú ô C1 (không ghi giá trị); không đổi → không ghi
- ✔ ĐẠT — Mục 9(g) – ghi chú ghim ô C1 (không phụ thuộc ngày chọn), nối lịch sử (phần mới lên đầu), chuyển + xóa ghi chú 9(g) cũ ở cột A, chạy lại không trùng
- ✔ ĐẠT — C09.5 – lượt chốt/phân tích không đổi tier/Ưu tiên/TOP dòng ngoài trận của lượt; lượt chấm không đổi AW/AY
- ✔ ĐẠT — C09.7 – AY khớp tier AW của chính dòng: trận có C+ ở kèo khác ghi "C+ ½R ở kèo khác: <kèo>"; cụm "C+ ½R mô phỏng" bị chặn (05/12)
- ✔ ĐẠT — Mục 9(g) – ghi chú C1 vượt trần: phần cũ lưu nguyên văn vào hồ sơ ghi_chu_9g_luu (19/12)

### Mục 10 — ✔ khớp (mã 67a5260315d9)
**A1:**

10. Trình bày thống nhất: Tier A nền xanh lá chữ trắng, B xanh dương chữ trắng, C nền xám chữ đen đậm (KHÔNG làm mờ chữ dòng tier C); Ưu tiên 1 vàng đậm, Ưu tiên 2 vàng nhạt; TOP 1 đỏ, TOP 2 cam; KHÔNG VÀO chữ đỏ; KHÔNG ĐỦ SỐ LIỆU và ⚠ KÈO BẤT THƯỜNG nền hồng chữ đỏ đậm; dòng TB xanh nhạt chữ đậm; KQ Thắng xanh/Thua đỏ/Hòa xám; trọng tài NHẸ TAY xanh, CHẶT TAY đỏ, TRUNG BÌNH vàng; BÙ SỐ LIỆU nghiêng xám; tiêu đề nền xanh đậm chữ trắng; mốc 1 số lẻ, odds 2 số lẻ. Câu chữ dạng 'Kèo @odds • mẫu x% / hòa vốn y% • kết luận'; không dán link.

**Bộ máy:** Khuôn ghi sheet • định dạng có điều kiện của tab

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — C10.2: Mốc nguyên một số lẻ, ¼ giữ đúng hai, EV dương không ghi EV thấp sai

### Mục 11 — ✔ khớp (mã 1ce05d97aac1)
**A1:**

11. Tái sử dụng dữ liệu đã có trong file trước, chỉ tra web phần mới/thiếu.

**Bộ máy:** Khâu nạp dữ liệu (run_day) + kiểm đầu vào (audit) • tái dùng tệp đã tải (g/, d28/fm, j1/fm)

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mục 11 – tệp FotMob còn hạn được dùng lại, không tra web lại

### Mục 12 — ✔ khớp (mã 75efdfd4c60d)
**A1:**

12. Cách đếm thẻ – THEO LUẬT PINNACLE (Nam 22/12/2026, mọi tab kèo, thay bản 11/12): vàng = 1; đỏ trực tiếp = 2; 1 vàng rồi đỏ trực tiếp = 3; 2 vàng → đỏ = 3 (vàng đầu 1 + đỏ 2, thẻ vàng thứ hai không cộng riêng); mỗi cầu thủ tối đa 3. CHỈ tính thẻ của cầu thủ đang thi đấu trên sân, trong 90 phút và bù giờ; KHÔNG tính thẻ của HLV, ban huấn luyện (FotMob ghi 'Coach'), cầu thủ dự bị trên ghế và cầu thủ đã được thay ra ('Not on pitch'), KHÔNG tính thẻ ở hiệp phụ. Áp như nhau cho mẫu phong độ, đối đầu, gói Anti và chấm kết quả. Đếm theo danh sách sự kiện thẻ FotMob, có sự kiện thì không bù theo thống kê tổng (thống kê tổng gồm cả thẻ HLV, dự bị); trận không có sự kiện mới dùng vàng + 2 × đỏ của thống kê tổng. Áp cho mọi trận chấm từ 22/12/2026; kết quả thẻ đã chấm trước đó giữ nguyên, chỉ chấm lại khi sổ ghi sai số thẻ. Giới hạn: thẻ rút sau tiếng còi hết giờ Pinnacle không tính nhưng nguồn không tách được. Nguồn luật: Pinnacle, Betting Rules, Soccer Market Rules, Bookings.

**Bộ máy:** Mô hình xác suất (model.py) • khuon/nap.the_su_kien, diem_the (luật Pinnacle: vàng + 2×đỏ theo sự kiện, bỏ HLV/dự bị/hiệp phụ; mẫu phong độ, đối đầu, anti_may, ket_qua dùng chung); cổng C33.8

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mục 12 – chấm kết quả quy đổi thẻ vàng thứ hai như mẫu, bù đỏ thống kê tổng có mà sự kiện thiếu (09/12)
- ✔ ĐẠT — Mục 12 – đếm thẻ: vàng 1, đỏ 2, vàng rồi đỏ trực tiếp 3, 2 vàng→đỏ 3, không tính hiệp phụ (theo sự kiện, luật Pinnacle)
- ✔ ĐẠT — Mục 12 – lượt chấm đếm thẻ theo sự kiện: vàng thứ hai không vào cột đỏ (11/12)
- ✔ ĐẠT — Mục 12 – thẻ HLV, dự bị, cầu thủ đã thay ra không tính cho đội (luật Pinnacle, Nam 22/12)
- ✔ ĐẠT — Mục 12 – lượt chấm: thẻ HLV / không trên sân không tính (luật Pinnacle, Nam 22/12)

### Mục 13 — ✔ khớp (mã 927f114cfa64)
**A1:**

13. Sau trận: cập nhật kết quả liên tục (H1/FT, góc H1/FT, thẻ theo đội), chấm mọi kèo; chưa đủ số liệu ghi 'Chờ số liệu' và hẹn kiểm tra lại đến khi đủ; tính RR (TOP, Ưu tiên, Tier A/B/C, toàn bộ), chốt vé ở tab 'Kèo đã vào'. Lịch chấm tự động chỉ chạy 06:07 giờ VN những sáng có trận chờ chấm (Nam 05/12 bỏ 18:07; Nam 23/12 bỏ chạy hằng ngày), gom mọi trận đã đá xong (giờ đá + 2h15) chưa chấm, làm theo cách gọn ở mục 6; không có trận chờ chấm → báo một dòng, dừng.

**Bộ máy:** Quy trình theo lịch • lịch chấm kết quả sau trận (chỉ 06:07 sáng có trận, cách gọn mục 6)

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — C13.1/C26.1/C30.4: Kèo ¼ dùng đúng giá chốt, giữ EV và lý do chờ riêng
- ✔ ĐẠT — 14.5 – Thiếu chỉ tiêu sau trận, giữ chờ và không tính RR
- ✔ ĐẠT — Mục 13 – ghi chú kết quả + nguyên nhân vé 'Kèo đã vào' theo mẫu dòng 34 (khuon/ve_that.py)

### Mục 14 — ✔ khớp (mã 3e48f530da2a)
**A1:**

14. Bài học đã rút (C1 25–26/11): Tier C lỗ −7,67 RR → không vào Tier C; kèo thẻ thua nhiều → quy tắc mục 5; Tài góc/Tài bàn khi đội vắng mũi nhọn (Gala–Villa) → nay xử lý theo mục 27 (tối đa hạ 1 bậc, không hạ thẳng C); kèo chấp cho đội dưới cơ có trận thua ≤ −4 trong mẫu (PSV +2,5 thua 1–5) → ĐÃ BỎ hạ C từ 27/11, chỉ ghi lưu ý (xem (2)); Tài thẻ mốc thấp giá cao: Atlético–Viking Tài 3,5 thẻ @2,62 (từng chấm A, Ưu tiên 2) THUA – chỉ 3 thẻ; PSG–Roma Tài 3,5 thẻ @2,55 THUA – 2 thẻ → nhà cái đã định giá ít thẻ, mẫu đội không thắng được giá. RR kỳ 0 (25–26/11): Tier A +0,93R, Tier B +6,37R (giữ cách chọn B), Tier C −7,67R (áp mục 18b), thẻ −7,47R (siết mục 5), góc H1/góc FT ROI tốt nhất (13,6%/10,8%) → ưu tiên góc khi chọn TOP. KỲ 1 – EUROPA LEAGUE 27/11 (90 kèo): TOP 2T–2B −0,09R; 2 kèo ưu tiên 7T–11B −5,25R; Tier A 1T–1B −0,06R; Tier B 7T–10B −4,24R; Tier C 40T–28B–3H +6,71R; C+ ½R 4T–1H (+1,83R thực tế); toàn bộ +2,41R. Bài học: (1) KÈO BỊ THỊ TRƯỜNG ĐI NGƯỢC TRƯỚC GIỜ ĐÁ: Pinnacle dịch mốc chấp ngược cửa mình ≥ ¼ trái hoặc giá cửa mình tăng ≥ 5% kèm tin lực lượng (Sturm +1,5 khi Hoffenheim lên −1,75; Real Sociedad +0,5 khi Mateta trở lại) → cả 2 thua → từ nay hạ thẳng xuống C, bỏ khỏi Ưu tiên/TOP (không chỉ hạ 1 bậc). (2) Cửa dưới có giá thật, thực sự nhận chấp trước đội mạnh hơn ≥ 150 Elo gốc (chưa cộng sân nhà) thua 2/3 (Sturm, Omonia; Jagiellonia thắng) trong khi 5 kèo cửa dưới bị hạ C theo bài học PSV (Hapoel, Levski, Lech, Celje, Lillestrøm) thắng cả 5 → ĐÃ BỎ hạ C theo bài học PSV từ 27/11 (bỏ lỡ +4,51R), chỉ ghi lưu ý trong kết luận. (3) Hai kèo ưu tiên cùng kịch bản trong 1 trận (cửa dưới nhận chấp + Xỉu bàn: Sturm/Omonia) thua cùng lúc −4R → ghi chú tương quan, ĐỀ XUẤT chờ người dùng duyệt. (4) Xỉu góc FT ưu tiên thua 3/4 (Celta, Dinamo, Sunderland – đội mạnh hơn dồn ép tạo góc) → theo dõi (mục 28 cờ DỒN ÉP TẠO GÓC). (5) Tier C dương kỳ này, âm kỳ 0 → dao động lớn, chưa đổi ngưỡng. (6) TÁCH KÈO THẺ (mục 29, tuần 23–29/11): bỏ thẻ ra thì RR chung +8,93R (ROI 6,2%), 2 kèo ưu tiên B+ +5,61R (ROI 14,0%) > tổng kèo; nhóm yếu nhất còn lại là CHẤP A/B 7T–8B–2H −1,46R → kèo chấp A/B bắt buộc qua kiểm tra đội hình (mục 27) và giá Pinnacle lúc chốt, tuần sau vẫn âm thì siết B chấp. (7) RÀ SOÁT SÂU 27/11 (trừ thẻ): ưu tiên đã chốt 7T–11B −5,25R vì chọn theo MẪU THÔ (mẫu dự báo 67%, thực tế 42%, thị trường 51% sát nhất); chấm lại bằng bản thử mục 8 thì ưu tiên 13T–8B–2H +3,69R, thêm quy tắc giá đi ngược thì +5,69R → giữ bản thử; 4 kèo Xỉu góc ưu tiên thua đều bị bản thử chấm C/C+ → kèo góc chỉ ưu tiên khi bản thử chấm B trở lên. (8) PHONG ĐỘ 5 TRẬN GẦN NHẤT (từ 27/11, người dùng chất vấn Shimizu +0,5 J1): mẫu mục 1 + tách sân có thể che mất sa sút ngắn hạn. Đội được chọn ở kèo chấp bàn/chấp góc (hoặc đội mình theo) có ≤ 2 điểm VÀ ghi ≤ 2 bàn trong 5 trận gần nhất, trong khi đối thủ ≥ 4 điểm → kèo theo đội đó tối đa C+ (½R), không Ưu tiên/TOP; ghi rõ số điểm/bàn 5 trận trong kết luận. (8b) XU HƯỚNG 5 TRẬN CỦA CHÍNH KÈO: với mọi kèo đạt B trở lên, tính tỷ lệ đạt của kèo đó trong 5 trận gần nhất của hai đội (gộp); ≤ 40% trong khi mẫu mục 1 nghiêng cửa mình → hạ 1 bậc (A → B, B → C+), ghi 'Mục 14(8b): 5 trận gần nhất x/y'. Rà soát 27/11 tối: MU–Brentford Xỉu 4,5 góc H1 (4/10) hạ A → B. (8c) Tin lực lượng/Agent Reach ỦNG HỘ kèo chỉ ghi điểm cộng, KHÔNG nâng tier (mục 27e) – đã sửa 2 kèo J1 bị nâng sai C → C+. Bài học mới sau mỗi trận/lượt chấm được thêm NGAY vào mục này và vào bộ máy, áp cho mọi tab từ lần phân tích kế tiếp (mục 0k(1)), làm theo mục 0(j).

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '14(8), 14(8b), 14(2), 14(1)' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Đội được chọn ≤ 2 điểm và ≤ 2 bàn trong 5 trận, đối thủ ≥ 4 điểm → tối đa C+
- ✔ ĐẠT — Biên: đội chọn 2 điểm/2 bàn, đối thủ 4 điểm → tối đa C+
- ✔ ĐẠT — Biên: đội chọn 3 điểm → không áp 14(8)
- ✔ ĐẠT — Biên: đối thủ 3 điểm → không áp 14(8)
- ✔ ĐẠT — Biên: đội chọn ghi 3 bàn (2 điểm) → không áp 14(8)
- ✔ ĐẠT — Xu hướng 5 trận gần nhất của chính kèo ≤ 40% → hạ 1 bậc (A → B)
- ✔ ĐẠT — Biên: 5 trận gần nhất đạt đúng 40% (4/10) → hạ 1 bậc
- ✔ ĐẠT — Biên: đạt 50% (5/10) → không hạ
- ✔ ĐẠT — Biên: 4/9 (44%, có 1 trận hoàn) → không hạ
- ✔ ĐẠT — Cửa dưới nhận chấp trước đội mạnh hơn ≥ 150 Elo → chỉ ghi lưu ý, KHÔNG hạ
- ✔ ĐẠT — Biên: chênh đúng 150 Elo gốc → ghi lưu ý; 149 → không
- ✔ ĐẠT — Biên: đội NHÀ nhận chấp trước khách mạnh hơn đúng 150 Elo → lưu ý; 149 → không
- ✔ ĐẠT — C14.2: Giá chờ và cửa không được chấp đều không gắn cảnh báo Elo
- ✔ ĐẠT — Giá Pinnacle đi ngược cửa chọn trước giờ đá → hạ thẳng C
- ✔ ĐẠT — Tin lực lượng ỦNG HỘ kèo chỉ ghi điểm cộng, KHÔNG nâng tier

### Mục 15 — ✔ khớp (mã f1764f438a5d)
**A1:**

15. TRẬN KHÔNG ĐỦ SỐ LIỆU: đội nào có dưới 8 trận đủ số liệu góc/thẻ (J1 bỏ thẻ nên chỉ xét góc; trận người dùng không gửi giá thẻ, vd EL 11/12 người dùng bỏ kèo thẻ, cũng chỉ xét góc) (đã bù hết trận cúp châu Âu tìm được) → TOÀN BỘ kèo của trận đó xếp Tier C và cột kết luận ghi đầu dòng 'KHÔNG ĐỦ SỐ LIỆU PHÂN TÍCH (đội … chỉ có n trận có số liệu)'. Kèo đã có giá (người dùng gửi) VẪN ghi đủ cửa, mốc, giá trên Sheet; thiếu số liệu chỉ làm kèo xếp C, không vào, không làm mất giá (người dùng 08/12; góc H1 dưới 8 mẫu cũng vậy).

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '15' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc, Thẻ

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Đội có dưới 8 trận đủ số liệu góc/thẻ → cả trận C, ghi KHÔNG ĐỦ SỐ LIỆU
- ✔ ĐẠT — J1 chỉ xét số liệu góc (thiếu thẻ vẫn đủ)
- ✔ ĐẠT — Biên: đúng 8 trận đủ số liệu → vẫn chấm; 7 trận → C
- ✔ ĐẠT — 13.8 – Đếm mẫu FT/H1 và kiểm mốc/giá hồ sơ cũ
- ✔ ĐẠT — Mục 15 – trận không có giá thẻ (người dùng bỏ kèo thẻ) chỉ xét số liệu góc (08/12)

### Mục 16 — ✔ khớp (mã cf37705765d5)
**A1:**

16. KIỂM TRA KÈO BẤT THƯỜNG (bắt buộc trước khi chấm tier): odds ảnh hưởng rất lớn tới kèo. Đánh dấu '⚠ KÈO BẤT THƯỜNG' khi: (a) kèo chấp sâu (+2,5/+3/+4 trở lên) mà odds cửa dưới ≥ 2,3–2,4 – TÙY ĐỐI THỦ: đội lớn theo ranking sức mạnh mục 25 (ClubElo ≥ 1800: Arsenal, Barca, Bayern, Real, Man City, PSG, Inter, Liverpool…) gặp đội cửa dưới quá yếu, ít tên tuổi thì chấp sâu và odds cao là BÌNH THƯỜNG; chỉ BẤT THƯỜNG khi hai đội sức mạnh gần nhau mà nhà cái vẫn cho chấp sâu với odds cao; (b) mốc rất thấp/rất dễ ăn (ví dụ Tài 0,5–1,5 bàn, Xỉu mốc rất cao, Tài góc/thẻ mốc thấp) mà odds lại cao; (c) KIỂM TRA GIÁ: (1) odds cao hơn giá Pinnacle/mặt bằng các nhà cái khác từ 15% trở lên (ví dụ Pinnacle 1,90 mà nhà cái cho 2,20 → +16%) → nghi giá cũ chưa cập nhật tin lực lượng, giá sai hoặc giá mồi – chỉ kiểm tra được khi có giá Pinnacle/nhà cái khác; (2) tổng 1/odds hai cửa: 1,02–1,10 là bình thường (1,90–1,90 → 1,053); dưới 1,00 là giá lỗi/giá cũ (2,10–2,05 → 0,964) → bất thường; trên 1,12 là giá quá xấu (1,60–1,60 → 1,25) → không bất thường nhưng không đáng vào; (d) odds/mốc biến động mạnh trong ngày mà không có tin lực lượng giải thích; (e) KÈO NGƯỢC PHONG ĐỘ RÕ RỆT: xem giá cả hai cửa cùng phong độ, đối chiếu công–thủ hai đội (bàn: A ghi với B lọt và ngược lại; góc: đánh giá cả hai đội; thẻ: TB thẻ hai đội × hệ số trọng tài). CHỈ coi là bất thường khi chênh lệch RÕ RỆT: phong độ nghiêng rất mạnh một cửa (mẫu ≥ 70% hoặc kỳ vọng vượt mốc từ 1,5 trở lên) mà giá cửa đó vẫn rất cao (≥ 2,30) – kiểu Atlético–Viking Tài 3,5 thẻ @2,62 (mẫu 70%) → thua. (f) KHÔNG coi là bất thường: giá 1,60–2,15 ở các mốc cơ bản (góc H1 4,5; thẻ 3,5–4,5; bàn 2,5–3,5; góc FT 9–10,5); mốc nhà cái cho sát kỳ vọng (kèo thẻ còn phụ thuộc diễn biến, tính cách trận); đội ghi nhiều gặp đội thủ chắc với giá cân bằng; giá lệch nhưng cùng chiều phong độ (Juventus Xỉu thẻ 1,47; Real Sociedad +0,5 @1,83); đội lớn châu Âu gặp đội nhỏ hơn được nhà cái tôn trọng (Olympiacos–Milan đồng banh @2,08 dù Olympiacos phong độ tốt) – CHỈ áp cho đội lớn gặp đội nhỏ (định nghĩa ở mục 25); hai đội lớn gặp nhau thì phải xét thêm nhiều yếu tố (lực lượng, động lực, sân nhà, đối đầu, vị trí bảng xếp hạng) rồi mới kết luận. Khi lệch nhẹ chỉ ghi 'lưu ý', không hạ tier. Bộ máy tự kiểm: (a) chấp ≥ 2,5 mà cửa dưới ≥ 2,30 khi hai đội chênh < 150 Elo; (b) Tài bàn mốc ≤ 1,5 mà giá ≥ 1,70; (c2) tổng 1/odds hai cửa < 1,00; (e) mẫu ≥ 70% hoặc kỳ vọng vượt mốc ≥ 1,5 theo cửa chọn mà giá ≥ 2,30; (g) đội mạnh hơn ≥ 200 Elo (tính sân nhà) chỉ chấp ≤ 1 mà giá đội mạnh ≥ 2,10; (c1)(d) kiểm qua mục 14(1) khi có 2 lần giá Pinnacle. (g) ĐỘI MẠNH GẶP ĐỘI YẾU MÀ KÈO CHẤP QUÁ NÔNG: đội mạnh (cả vị thế lẫn phong độ) gặp đội yếu/phong độ kém, đáng lẽ phải chấp sâu nhưng nhà cái chỉ cho chấp 0,5–1 mà giá đội mạnh lại cao bất thường → bất thường, không theo đội mạnh. Lưu ý so sánh trình độ giải. Kèo bất thường: tối đa Tier C, không chọn Ưu tiên/TOP; ghi đầu cột kết luận '⚠ KÈO BẤT THƯỜNG (lý do)', kiểm tra lại tin lực lượng, đội hình, giá các nhà cái khác trước khi kết luận và báo người dùng.

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '16' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc, Thẻ

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — (c2) Tổng 1/odds hai cửa < 1,00 → ⚠ bất thường, tối đa C
- ✔ ĐẠT — (b) Tài bàn mốc ≤ 1,5 mà giá ≥ 1,70 → bất thường, C
- ✔ ĐẠT — (e) Mẫu ≥ 70% mà giá ≥ 2,30 → bất thường, C
- ✔ ĐẠT — (a) Chấp ≥ 2,5 giữa hai đội chênh < 150 Elo mà cửa dưới ≥ 2,30 → bất thường, C
- ✔ ĐẠT — (g) Đội mạnh hơn ≥ 200 Elo chỉ chấp ≤ 1 mà giá ≥ 2,10 → bất thường, C
- ✔ ĐẠT — Kèo bất thường không được Ưu tiên/TOP
- ✔ ĐẠT — Biên (e): mẫu 70% @2,30 → bất thường; mẫu 69% @2,30 → không
- ✔ ĐẠT — Biên (e): mẫu 72% @2,29 → không bất thường
- ✔ ĐẠT — Biên (b): Tài 1,5 @1,70 → bất thường; @1,69 → không
- ✔ ĐẠT — Biên (g): chênh 200 Elo, chấp 1 @2,10 → bất thường; chênh 199 → không; @2,09 → không
- ✔ ĐẠT — Biên (a): chấp 2,5, cửa dưới @2,30, chênh 149 Elo → bất thường; 150 → không
- ✔ ĐẠT — Biên (c2): tổng 1/odds = 1,00 trở lên → không bất thường
- ✔ ĐẠT — (a) chỉ áp khi chấp từ 2,5: chấp 2,25 cửa dưới @2,30 chênh 149 → không bất thường
- ✔ ĐẠT — (a) cửa dưới @2,29 → không bất thường
- ✔ ĐẠT — (e) Tài: kỳ vọng vượt mốc 1,5 mà giá @2,30 → bất thường; vượt 1,4 → không
- ✔ ĐẠT — (e) Xỉu: kỳ vọng thấp hơn mốc 1,5 mà giá @2,30 → bất thường; 1,4 → không
- ✔ ĐẠT — C16.2: chưa có đối chứng giá, đã kiểm khía cạnh số nhưng không hiện ✓

### Mục 17 — ✔ khớp (mã 9aa97860f0a3)
**A1:**

17. BỐ CỤC BẮT BUỘC MỖI TAB (mọi giải, mọi ngày, giống hệt tab Champions League): khung hiển thị A5 gồm đủ 6 khối theo thứ tự: (1) DANH SÁCH KÈO • GIỜ VIỆT NAM (6 thị trường/trận – J1, Eredivisie 5, ô thiếu để trống); (2) NHẬN ĐỊNH & TIER (trận, cửa, odds, tier, nguồn, mẫu mục 1, cột TOP khung giờ, cột Ưu tiên); (3) ★ KÈO ƯU TIÊN MỖI KHUNG GIỜ (TOP 1 – TOP 2 của từng khung, kèm kết quả và thực tế); (4) 2 KÈO / HƯỚNG ƯU TIÊN MỖI TRẬN (kèm kết quả, TOP, thực tế); (5) KẾT QUẢ CÁC TRẬN • RR: mỗi trận ghi tỷ số H1|FT, Ưu tiên 1 → KQ, Ưu tiên 2 → KQ, RR 2 kèo ưu tiên, góc FT, thẻ FT, TOP → KQ; trận không có kèo B ghi 'Không vào'; (6) BẢNG RR THEO NHÓM: ★ TOP khung giờ, 2 kèo ưu tiên/trận, Tier A, Tier B, Tier C, toàn bộ kèo có odds (tất cả TRỪ THẺ) và dòng 'KÈO THẺ • RR RIÊNG (mục 29)' – cột Thắng/Thua/Hoàn/Chờ số liệu/Đã chốt/Tổng RR/ROI. Quy ước RR – ĐO THEO TIER (Nam 18/12/2026, mọi tab kèo, mọi RR ngày, RR tuần và mọi bảng RR theo nhóm; thay quy ước 1R/kèo vì 1R cho mọi kèo làm RR bị nhiễu, kèo C kéo lệch kết quả): vốn mỗi kèo theo tier của chính kèo lúc chấm – Tier A = 1,5R; Tier B = 1R; Tier C+ = 0,5R; Tier C = 0,25R (kèo không có tier tính như C; kèo thẻ cũng theo tier của nó). RR một kèo = vốn × kết quả 1R (thắng = odds−1; thắng nửa = (odds−1)/2; hoàn = 0; thua nửa = −0,5; thua = −1); Tổng RR nhóm = cộng RR từng kèo; ROI = tổng RR / tổng vốn đã chốt. Áp cho kèo có ngày đá (giờ VN) từ 18/12/2026; kèo trước ngày đó giữ 1R/kèo, không chấm lại. Tiêu đề cột nhóm ghi 'R theo tier: A 1,5 • B 1 • C+ 0,5 • C 0,25; trước 18/12: 1R'. Bộ máy: rules/rr_tier.py (khung A5 hien_thi.them_rr_tier, khuon/ket_qua.py, rules/doi_tier.py), cổng C17.9. VỐN = R GỢI Ý (Nam 19/12/2026, "/#", mọi tab, kèo đá từ 19/12): kèo có dòng 'R GỢI Ý 37' ở lượt chốt T−20 thì vốn của kèo = đúng số R gợi ý đó (kể cả 0R) cho mọi RR theo bản chốt – dòng '<nhóm>, 20p trước trận' của bảng RR ngày, RR 2 kèo ưu tiên, mục 35, RR tuần; kèo không có R gợi ý tính theo tier như trên; dòng '<nhóm>' theo phân tích trước trận giữ vốn theo tier lúc phân tích. Lượt chốt ghi cụm 'R gợi ý <x>R' trong kết luận AY (Champions League: AV), khung A5 đọc cụm này làm vốn (rules/rr_tier.them_r37, khuon/trinh_bay.payload, khuon/ket_qua.py, rules/doi_tier.py; cổng C17.10). TỪ TRẬN 24/12/2026 (Nam 23/12, "/#"): vốn mọi kèo = R ĐỀ XUẤT mục 46, thay cả vốn theo tier và R gợi ý ở trên; RR mới lũy kế riêng, không cộng bản cũ; cột 'Giá lúc' của khối (2) đổi thành 'R đề xuất'. KHÔNG áp cho tab 'Kèo đã vào' (tiền thật); Shadow ĐANG THỬ mục 36 giữ 'RR nếu vào 1R' đến hết đợt thử. Sau trận ghi cột Thực tế (H1 x–y | FT x–y | Góc H1 n | Góc FT a–b = n | Vàng a–b = n thẻ | Đỏ…) và cột Kết quả (Thắng/Thua/Hoàn/Thắng nửa/Thua nửa/Chờ số liệu) để bảng RR tự tính. Tab mới hoặc ngày mới phải dựng đủ 6 khối này trước khi phân tích; thiếu khối nào là sai quy chuẩn. KHỐI KÈO RUNG (Nam 22/12/2026 22:45, "/#", mọi tab): khối 'KÈO RUNG' nằm ngay dưới khối (4); khối (5) thêm dòng '<trận> • kèo rung'; khối (6) thêm các dòng nhóm '… kèo rung' và hai dòng cộng, chi tiết mục 45(j).

**Bộ máy:** Khuôn ghi sheet • khung hiển thị chung theo B1 (khuon/hien_thi.py: A5 6 khối, I5 căn cứ, kết luận, phong độ, trọng tài); cổng C17.8 + nghiệm thu thật tools/kiem_hien_thi.py; RR theo tier (Nam 18/12): rules/rr_tier.py – khung A5 hien_thi.them_rr_tier (cổng C17.9 loi_rr_tier), khuon/ket_qua.py, rules/doi_tier.py; vốn = R gợi ý mục 37 (Nam 19/12): rr_tier.von/r_goi_y/them_r37 (cổng C17.10 loi_r37), trinh_bay.payload ghi AY

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — C17.6/C17.7: Bản thiếu nhãn và tiêu đề RR có lỗi xác định theo ô
- ✔ ĐẠT — C17.8: Mục ghi chú 9(g) trong kế hoạch không bị tính là ô giá trị (A66 chốt J1 05/12)
- ✔ ĐẠT — 13.3 – CL lệch cột, tìm chấp góc ngoài vùng, dùng khối BL mới nhất
- ✔ ĐẠT — 13.10 – Kiểm L3 trên bản mô phỏng trước/sau áp kế hoạch
- ✔ ĐẠT — C17.7 – Công thức theo giải giữ ngày cũ, batchUpdate áp B1 đúng tab
- ✔ ĐẠT — C17.8 – khung có danh sách ngày cứng (lỗi 04/12) bị cổng chặn ở I1/I5/L5
- ✔ ĐẠT — C17.8 – bộ máy dựng khung chung: mọi ngày ≥ mốc, ngày cũ giữ nguyên, chạy lại không đổi
- ✔ ĐẠT — C17.8 – tab CL lệch 3 cột: khung chung dời đúng cột dữ liệu và dải phong độ
- ✔ ĐẠT — C17.7 – giá trị thật trên Sheet: khối có tiêu đề mà trống / #REF! bị chặn
- ✔ ĐẠT — C17.8 – thiếu bản đọc công thức khung thì không lập kế hoạch
- ✔ ĐẠT — C17.7 – định dạng khung mọi tab như tab chuẩn PL (cột A–K), bổ sung đúng quy tắc thiếu, chạy lại không đổi
- ✔ ĐẠT — C17.7 – B1 CL lấy danh sách ngày từ vùng (ONE_OF_RANGE) → không sửa quy tắc, vẫn dựng khung
- ✔ ĐẠT — C17.7 – tab CL kiểm khối phong độ/trọng tài ở J5 (không kiểm L5 như các tab khác)
- ✔ ĐẠT — Mục 17 RR theo tier (Nam 18/12): A 1,5R • B 1R • C+ 0,5R • C 0,25R, ROI = RR/vốn, trước 18/12 giữ 1R
- ✔ ĐẠT — C17.9 – khung A5 bảng RR ngày tính RR theo tier (CL lệch cột), chạy lại không đổi, khung cũ bị chặn
- ✔ ĐẠT — C17.10 (Nam 19/12) – kèo có R gợi ý mục 37 lúc chốt: vốn RR = số R gợi ý (0R → 0); không có → theo tier; trước chốt giữ tier; khung A5 đọc AY
- ✔ ĐẠT — Mục 17 – khung hiển thị Serie A, Liga Portugal, Eredivisie dựng trên tab trống giống hệt Bundesliga

### Mục 18 — ✔ khớp (mã 1fe254a5447f)
**A1:**

18. RR LÀ THƯỚC ĐO HIỆU QUẢ PHÂN TÍCH: RR cao trên mọi nhóm kèo = cách phân tích đang tốt; RR thấp/âm = BẮT BUỘC lập đề xuất đổi cách phân tích và báo người dùng; chỉ đổi khi người dùng duyệt (mục 0k(2)). (a) TỔNG KẾT TUẦN: mỗi tuần 1 lần gộp RR của mọi tab kèo bóng đá (theo giải, theo nhóm TOP/Ưu tiên/Tier A/B/C, theo thị trường chấp/bàn/góc FT/góc H1, theo lý do chọn; kèo thẻ tổng kết RIÊNG theo mục 29; kèo rung giờ nghỉ có dòng riêng và được cộng vào RR tuần theo mục 45(j)), ghi vào tab 'Tổng kết RR tuần', đề xuất bài học và chỉnh ngưỡng/quy tắc (CHỜ DUYỆT, mục 0k) nếu nhóm nào RR âm 2 tuần liên tiếp. (b) NÂNG RR TIER C cho MỌI TAB KÈO BÓNG ĐÁ (không chỉ khuyên bỏ): số liệu đầu tiên đã có kết quả (C1 25–26/11; Europa, Ngoại hạng Anh, La Liga, Bundesliga cộng dồn ngay khi có kết quả) – Tier C 25T–28B = −7,67R (thẻ −3,24; bàn −1,67; góc FT −1,32; góc H1 −1,10; chấp −0,34; lý do 'không lợi thế' −2,64, 'mẫu mỏng' −2,18, 'trọng tài ngược' −1,50) vì kèo C chỉ nhỉnh hòa vốn nên ra kết quả như tung đồng xu. Cách nâng: (1) TÌM MỐC TỐI ƯU: với mỗi kèo C, thử các mốc/cửa thay thế (mốc ¼, mốc ±1, cửa ngược, chấp châu Á thay 1X2) và chọn mốc có lợi thế lớn nhất so với giá – chỉ giữ nếu lợi thế ≥ +5 điểm; (2) ĐỐI CHIẾU KÉP: mẫu tỷ lệ + kỳ vọng công–thủ (mục 16e) + trọng tài (kèo thẻ) phải CÙNG CHIỀU mới được xét C+; lệch chiều thì loại hẳn, không để C tham khảo; (3) LOẠI GIÁ THẤP: không chọn cửa C có odds < 1,65 (biên nhà cái nuốt hết lợi thế); (4) MẪU ĐỦ: kèo C do mẫu mỏng chỉ xét lại khi đã bù đủ ≥ 8 trận; (5) PHÂN HẠNG C+ / C: C+ = lợi thế +5 đến +9 điểm, đủ (2)(3)(4), ghi 'C+ • ½R' trong kết luận (khuyến nghị nửa vốn; trận từ 24/12 ghi 'C+ • <x>R' theo mục 46); C còn lại ghi 'C • không vào' (từ 24/12: 'C • <x>R', 0R mới ghi 'C • không vào'). Bảng RR tính riêng C+ và C để theo dõi; nếu C+ RR dương 2 tuần liên tiếp thì đề xuất nâng ngưỡng B xuống tương ứng, nếu âm thì đề xuất siết điều kiện C+ (chờ duyệt, mục 0k). (c) Thay đổi cách phân tích do RR tuần chỉ áp sau khi người dùng duyệt; khi đó ghi rõ vào mục 14 và áp cho mọi tab kèo bóng đá theo mục 0(j).

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '8' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc • C+ trong model.tier; tổng kết tuần theo lịch

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — C18.1/C18.2/C26.2: báo RR theo nhóm, Brier và trạng thái truy nguyên cho luồng ghi
- ✔ ĐẠT — Kèo chuẩn đủ điều kiện (EV ≥ 10%, EV mô hình ≥ 10%, lệch thị trường ≤ 12, mẫu nghiêng hơn thị trường) → A
- ✔ ĐẠT — EV 6% (≥ 5%), mô hình > 0 → B
- ✔ ĐẠT — Lệch thị trường > 8 điểm → tối đa C+ (rà soát 28/11)
- ✔ ĐẠT — Mẫu thô KHÔNG nghiêng hơn thị trường → không A/B
- ✔ ĐẠT — Mô hình ngược chiều (EV mô hình < 0) → tối đa C
- ✔ ĐẠT — C+: EV 3%, mẫu co ≥ hòa vốn +3, odds ≥ 1,65, mô hình cùng chiều → C+
- ✔ ĐẠT — Chưa có giá thật → luôn C (đủ B ghi "B chờ giá")
- ✔ ĐẠT — Biên A: EV 10,01% → A; EV 9,99% → B
- ✔ ĐẠT — Biên A: EV mô hình 10,01% → A; 9,99% → B
- ✔ ĐẠT — Biên lệch thị trường: 7,99 điểm → giữ A; 8,01 điểm → C+
- ✔ ĐẠT — Biên lệch thị trường ở tier B: 8,01 điểm → C+; 7,99 → B
- ✔ ĐẠT — Biên B: EV 5,01% → B; 4,99% → C+
- ✔ ĐẠT — Biên C+: odds 1,65 → C+; 1,64 → C
- ✔ ĐẠT — Biên C+: mẫu co ≥ hòa vốn + 3 điểm → C+; + 2 điểm → C
- ✔ ĐẠT — Biên "B chờ giá": mẫu 65% + mô hình 58% → ghi đủ B chờ giá; 64,9% hoặc 57,9% → không
- ✔ ĐẠT — Biên C+: EV 2,01% → C+; 1,99% → C
- ✔ ĐẠT — Trọng số ước tính 40/30/30 (thiếu giá cửa kia 55/45) và mẫu đã co = (mẫu + công bằng)/2 – đúng như A1 mục 8(b)
- ✔ ĐẠT — C+ cần mẫu ≥ 8 trận: 8 trận → C+; 7 trận → C
- ✔ ĐẠT — Kết luận có tier cách cũ để so sánh (mục 8)
- ✔ ĐẠT — Mục 8 – cổng kiểm lệch thị trường tính EV góc FT theo trọng số 10/30/60 (PR 86, 11/12)
- ✔ ĐẠT — Mục 8 (Nam 11/12): góc FT co kỳ vọng 50% về mốc + trọng số 10/30/60; góc H1 giữ 40/30/30

### Mục 19 — ✔ khớp (mã acd1417d3bb4)
**A1:**

19. MÔ HÌNH XÁC SUẤT (mẫu tối đa 15 trận/đội theo mục 1): (a) Bàn thắng – Poisson: tấn công/phòng ngự mỗi đội lấy theo mục 20 (sân nhà/sân khách), trộn xG theo mục 22, nhân hệ số giải mục 21; λ đội nhà = (tấn công nhà + phòng ngự khách)/2, λ đội khách = (tấn công khách + phòng ngự nhà)/2; hiệu số kỳ vọng = 75% từ số liệu + 25% từ Elo (mục 25): (Elo nhà − Elo khách + 65)/220 bàn. Tính đủ kèo châu Á ¼ (thắng/thua nửa, hoàn). (b) Góc FT: kỳ vọng = (góc đội nhà được hưởng + góc đội khách để đối thủ hưởng)/2 + (góc đội khách được hưởng + góc đội nhà để đối thủ hưởng)/2; phân phối nhị thức âm (phương sai 1,35 × TB). (c) Góc H1: TB góc H1 hai đội (tách sân), phương sai 1,3 × TB. (d) Thẻ: TB thẻ trận hai đội (tách sân) × hệ số trọng tài (vàng TB trọng tài ÷ TB giải, khi ≥ 10 trận) × hệ số tính chất trận (mục 24), phương sai 1,6 × TB. (e) Mô hình chỉ là một thành phần của EV (mục 8), không thay thế mẫu và tin tức.

**Bộ máy:** Mô hình xác suất (model.py) • model.evaluate, model.chc_eval

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mục 19 – Poisson + 25% Elo (Δ+65)/220, góc FT chéo nhà/khách, thẻ TB × trọng tài × tính chất

### Mục 20 — ✔ khớp (mã 5e67b42f9c6e)
**A1:**

20. SÂN NHÀ / SÂN KHÁCH (bắt buộc tách): (a) Trong các trận mẫu mục 1 (15 trận gần nhất), đội nhà lấy các trận SÂN NHÀ, đội khách lấy các trận SÂN KHÁCH; số liệu dùng = trọng số cùng sân × TB cùng sân + phần còn lại × TB cả mẫu, trọng số cùng sân = 60% khi có ≥ 5 trận cùng sân (ít hơn giảm theo tỷ lệ: 4 trận 48%, 3 trận 36%…). (b) Lợi thế sân nhà ≈ +65 Elo (≈ 0,3 bàn) đã tính trong mô hình; sân trung lập bỏ lợi thế này. (c) Bảng phong độ ghi thêm thành tích sân nhà của đội nhà và sân khách của đội khách (T-H-B, bàn ghi/lọt). (d) Đội khách chấp từ 1 trái trở lên mà thắng cách biệt ≥ mốc chấp ở dưới 50% trận sân khách → hạ 1 bậc; đội nhà nhận chấp mà thua ≤ 1 bàn ở ≥ 70% trận sân nhà → ghi điểm cộng cho cửa dưới.

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '20(d)' • áp cho: Chấp bàn • (a)(b) trong model.vblend

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Đội khách chấp ≥ 1 mà thắng cách biệt ≥ mốc < 50% trận sân khách → hạ 1 bậc
- ✔ ĐẠT — Biên: khách chấp 1 thắng cách biệt đúng 50% trận sân khách → không hạ; 33% → hạ
- ✔ ĐẠT — Biên: khách chấp 1 thắng cách biệt 4/9 trận sân khách (44%) → hạ
- ✔ ĐẠT — Nhà nhận chấp thua ≤ 1 bàn ở 70% trận sân nhà → điểm cộng; 6/9 (67%) → không

### Mục 21 — ✔ khớp (mã 2c6531a1a9dc)
**A1:**

21. HỆ SỐ GIẢI (thông số PHỤ, chỉ dùng khi hai đội khác giải – cúp châu Âu): hệ số riêng theo bảng UEFA 5 năm (kassiesa, mùa 26/27): Anh 108,2; Ý 92,6; TBN 87,9; Đức 85,4; Pháp 72,7; BĐN 69,8; Bỉ 64,1; Hà Lan 56,4; Thổ 53,9; Hy Lạp 47,6; Séc 46,3; Ba Lan 45,7; Na Uy 41,4; Đan Mạch 40,8; Síp 35,4; Thụy Sĩ 32,2; Áo 29,7; Hungary 29,3; Croatia 27,9; Thụy Điển 27,0; Scotland 26,9; Israel 24,1; Slovenia 23,6; Bulgaria 22,1; Armenia 15,8. Hệ số điều chỉnh = (hệ số giải đội A ÷ hệ số giải đội B)^0,08, giới hạn 0,93–1,07, nhân vào kỳ vọng bàn của đội A và chia cho đội B. Chỉ là thông số phụ: ở cúp châu Âu mỗi đội có toan tính và sức mạnh riêng, không dùng hệ số giải để lật kết luận khi mẫu, mô hình và tin tức cùng chiều. Cập nhật bảng hệ số mỗi tháng.

**Bộ máy:** Mô hình xác suất (model.py) • model.evaluate tham số coef (trận khác giải)

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mục 21 – bảng hệ số đúng 25 giải A1, chỉ khi khác giải, mũ 0,08, giới hạn 0,93–1,07

### Mục 22 — ✔ khớp (mã e7a687db3807)
**A1:**

22. xG (khi tra được): lấy xG ghi/lọt của từng trận trong mẫu mục 1 (FotMob/SofaScore); đội có ≥ 6 trận có xG thì tấn công = 50% bàn thực tế + 50% xG ghi, phòng ngự = 50% bàn lọt + 50% xG lọt; dưới 6 trận không dùng. Ghi xG TB vào bảng phong độ.

**Bộ máy:** Mô hình xác suất (model.py) • model.evaluate tham số xg

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — C22.1: Kashiwa thiếu đường xG, mô hình nhận xG làm đổi EV khi giữ odds
- ✔ ĐẠT — 13.9 – Cỡ mẫu xG thực, nhãn trọng tài và lý do từng trường

### Mục 23 — ✔ khớp (mã d85f36f1aafc)
**A1:**

23. ĐỘNG LỰC & LỊCH THI ĐẤU (ghi ở AV dòng chấp bàn của mọi trận, kể cả khi không gắn cờ): số ngày nghỉ từ trận trước, trận kế tiếp (đối thủ, giải, cách mấy ngày), vị trí bảng xếp hạng/mục tiêu (đua vô địch, suất châu Âu, trụ hạng, đã chắc đi tiếp/bị loại). Lịch chỉ xét VĐQG + C1/EL (ACL với giải châu Á), bỏ cúp quốc nội. (a) Nghỉ < 3 ngày hoặc vừa đá C1/EL/ACL cách ≤ 4,5 ngày → đội đó mệt, ghi lưu ý; (b) trận kế tiếp cách ≤ 4 ngày lịch là C1/EL/ACL, hoặc gặp đội Elo ≥ 1800, hoặc derby (danh sách rules/derby.json) → NGUY CƠ XOAY TUA: không chọn cửa đội đó (chấp bàn/chấp góc) làm TOP, kèo theo cửa đối thủ được ghi điểm cộng; (c) đội hết động lực (đã chắc suất/đã bị loại/giữa bảng cuối mùa – ghi vào rules/tinh_chat_<ngày>.json) mà phải chấp từ 1 trái trở lên → không theo, tối đa C; (d) mục 23 chỉ hạ hoặc cộng điểm khi có thông tin rõ, không tự đoán đội hình.

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '23' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc • nap.lich / nguon_web.sports_table; AV đủ nghỉ, trận kế, BXH và cờ (a)(b)(c)

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Đội được chọn có nguy cơ xoay tua (trận C1/EL/ACL, Elo ≥ 1800 hoặc derby ≤ 4 ngày) → không làm TOP, tier giữ nguyên
- ✔ ĐẠT — (c) Đội hết động lực mà phải chấp ≥ 1 → tối đa C
- ✔ ĐẠT — Thiếu khối lịch bị báo lỗi
- ✔ ĐẠT — C23.1: Tính đúng nghỉ và xoay tua từ lịch, bỏ cúp quốc nội
- ✔ ĐẠT — 13.5 – Mục tiêu có nguồn và trạng thái xác nhận riêng
- ✔ ĐẠT — 14.3 – Mục tiêu suy từ BXH, số điểm và số trận còn lại
- ✔ ĐẠT — 16.6 – Sports Mole: preview đúng trận, hai XI, khoảng cách BXH và số trận còn

### Mục 24 — ✔ khớp (mã 0a40c7974de7)
**A1:**

24. TÍNH CHẤT TRẬN CHO KÈO THẺ (nhân vào kỳ vọng thẻ): derby/kình địch ×1,15; trận quyết định (đua vô địch, trụ hạng, phải thắng mới đi tiếp, loại trực tiếp) ×1,10; hai đội phạm lỗi nhiều (TB ≥ 13 lỗi/trận mỗi đội) ×1,05; trận chênh lệch lớn (Elo chênh ≥ 250) ×0,92; trận hết động lực ×0,92. Tài thẻ chỉ xét B khi hệ số ≥ 1,0; derby/trận quyết định thì không vào Xỉu thẻ. Ghi hệ số đã dùng trong cột kết luận kèo thẻ (derby lấy từ rules/derby.json; trận quyết định, phạm lỗi nhiều, hết động lực ghi vào rules/tinh_chat_<ngày>.json khi phân tích). Bộ máy: Tài thẻ có hệ số < 1,0 tối đa C+; derby/trận quyết định → Xỉu thẻ tier C.

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '24' • áp cho: Thẻ

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Tài thẻ khi hệ số tính chất < 1,0 (hết động lực) → tối đa C+
- ✔ ĐẠT — Derby / trận quyết định → không vào Xỉu thẻ (C)
- ✔ ĐẠT — Biên: Tài thẻ hệ số đúng 1,0 → giữ C+
- ✔ ĐẠT — Hệ số: derby ×1,15; trận quyết định ×1,10; phạm lỗi nhiều ×1,05; hết động lực ×0,92
- ✔ ĐẠT — Derby: đủ tên hai đội mới tính (Man City–Liverpool không phải, Köln–Gladbach phải)

### Mục 25 — ✔ khớp (mã 06f00223529f)
**A1:**

25. RANKING SỨC MẠNH & ĐỊNH NGHĨA ĐỘI LỚN: dùng ClubElo (clubelo.com, cập nhật trước mỗi ngày phân tích; Opta Power Rankings để đối chiếu khi tra được). ĐỘI LỚN = Elo ≥ 1800 (khoảng top 45 châu Âu). ĐỘI LỚN GẶP ĐỘI NHỎ = đội lớn hơn đối thủ ≥ 150 Elo → chấp sâu/odds cao cửa dưới là bình thường (mục 16a, 16f). Hai đội chênh < 150 Elo = sức mạnh gần nhau → chấp sâu với odds cao là BẤT THƯỜNG; hai đội đều ≥ 1800 = đội lớn gặp nhau → xét thêm lực lượng, động lực, sân nhà, đối đầu, bảng xếp hạng. Ghi Elo hai đội trong kết luận kèo chấp. Giải không có ClubElo (J1…): Elo ước tính = 1500 + 110 × hiệu số bàn/trận theo bảng xếp hạng.

**Bộ máy:** Khâu nạp dữ liệu (run_day) + kiểm đầu vào (audit) • ClubElo / Elo ước tính; dùng ở 14(2), 16, 23, 29

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mục 25 – Elo ước tính = 1500 + 110 × hiệu số/trận khi không có ClubElo
- ✔ ĐẠT — Mục 25 – Málaga/Mallorca và Paris Saint-Germain/Paris FC lấy đúng Elo của từng đội

### Mục 26 — ✔ khớp (mã 96d2f1448608)
**A1:**

26. RÀ SOÁT RR SAU MỖI TRẬN/MỖI LƯỢT CHẤM (bắt buộc): (a) Với từng nhóm (TOP, 2 kèo ưu tiên, Tier A, B, C+, C, toàn bộ – đều TRỪ THẺ; thêm theo thị trường chấp/bàn/góc FT/góc H1; kèo thẻ rà soát RIÊNG theo mục 29) so RR THỰC TẾ với RR KỲ VỌNG = tổng (vốn × EV lúc chốt), vốn theo tier mục 17; độ lệch chuẩn = √Σ vốn²·[p(odds−1)² + (1−p) − EV²]; z = (thực tế − kỳ vọng)/độ lệch chuẩn. (b) |z| < 1,5: dao động bình thường, ghi nhận. |z| ≥ 1,5: BẤT THƯỜNG → bắt buộc tìm nguyên nhân. |z| ≥ 2: bắt buộc tìm nguyên nhân; có nguyên nhân rõ thì rút bài học và cập nhật ngay vào A1 + bộ máy (mục 0k(1), 0(j)), không chờ tổng kết tuần. Áp cho cả RR tăng bất thường (tìm xem có phải may mắn hay quy tắc đang loại nhầm kèo tốt, ví dụ nhóm bị hạ C nhưng thắng nhiều). (c) Cách tìm nguyên nhân: hiệu chuẩn (tỷ lệ thắng dự báo của mẫu/mô hình/thị trường so với thực tế, Brier); RR theo mức lệch so với thị trường; theo thị trường; theo lý do hạ/nâng tier (PSV, Gala–Villa, thẻ, thiếu số liệu); từng kèo thua lớn: tin lực lượng, xoay tua, giá đi ngược trước giờ đá, diễn biến (thẻ đỏ, phạt đền) hay ngẫu nhiên. (d) Ghi bảng 'RÀ SOÁT RR SAU TRẬN' vào tab 'Tổng kết RR tuần' (nhóm, số kèo, RR thực tế, kỳ vọng, chênh lệch, độ lệch chuẩn, z, đánh giá; hiệu chuẩn; nguyên nhân; xử lý) và báo người dùng ngay sau mỗi lượt chấm. (e) KIỂM SOÁT KÈO ƯU TIÊN (bắt buộc, theo yêu cầu người dùng): kèo Ưu tiên/TOP là kèo trọng tâm, phải tốt hơn tổng kèo. Sau mỗi ngày so ROI '2 kèo ưu tiên' với ROI 'tổng kèo' và 'kèo không ưu tiên'; Ưu tiên ROI thấp hơn tổng kèo hoặc âm → bắt buộc rà soát TỪNG kèo ưu tiên thua (vì sao chọn, mẫu/mô hình/thị trường nói gì, tin lực lượng, giá đi ngược, diễn biến) và ghi nguyên nhân; có bài học rõ thì cập nhật ngay theo mục 0k(1). Cộng dồn 25–27/11: Ưu tiên B+ 24T–19B–2H +2,36R (ROI +5,2%) vs tổng kèo +2,04R (ROI +1,1%), kèo không ưu tiên +3,17R (ROI +2,5%); ngày 27/11 Ưu tiên −5,25R trong khi tổng +2,41R → chưa đạt. Mỗi kèo Ưu tiên khi chốt phải qua bảng kiểm tra kép: đội hình chính thức/dự kiến không phản bác (mục 27); lối đá không phản bác với kèo góc (mục 28); giá Pinnacle không đi ngược (mục 14); mô hình và mẫu đã co cùng chiều, EV ≥ 5%; không phải kèo thẻ; lý do chọn ghi rõ trong kết luận. (Nam 11/12) Ở lượt chốt T−20, so với lần phân tích trước của chính kèo đó (cùng cửa): mốc đi ngược cửa chọn từ ¼ trở lên hoặc giá cửa chọn tăng từ 0,05 trở lên (mọi kèo trừ thẻ, kể cả góc và chấp góc), hoặc đội hình chính thức lệch trụ cột so với đội hình mô phỏng (27f) mà kiểm mục 27 không ra 'ủng hộ' → BỎ nhãn Ưu tiên/TOP của kèo đó (không đổi tier, ghi lý do). Hai kèo Ưu tiên/TOP cùng trận vẫn được giữ nếu lượt chốt không thấy giá hay đội hình bất thường.

**Bộ máy:** Quy trình theo lịch • review/ sau mỗi lượt chấm; khuon/ket_qua.grp: kỳ vọng/độ lệch chuẩn theo vốn tier mục 17 (rules/rr_tier.py)

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — C26.3: Ưu tiên lúc chốt thiếu xác minh đội hình hoặc giá bị chặn
- ✔ ĐẠT — C26.1: nhóm không có EV chốt ghi thiếu, không gộp lẫn mẫu số
- ✔ ĐẠT — Mục 26(e) – đội hình có cờ than_trong (lệch trụ cột 27(f)) không làm lỗi kiểm tra kép; cặp chỉ số có ⚠ vẫn chặn Ưu tiên
- ✔ ĐẠT — Mục 26(e) lúc chốt (Nam 11/12): mốc ngược ≥ ¼ hoặc giá cửa chọn tăng ≥ 0,05 so với lần phân tích → bỏ Ưu tiên/TOP
- ✔ ĐẠT — Mục 26 – kỳ vọng và độ lệch chuẩn theo vốn tier mục 17

### Mục 27 — ✔ khớp (mã 6fd52a95bdce)
**A1:**

27. ĐỘI HÌNH GIẢ ĐỊNH MẠNH NHẤT (tiêu chí phụ, áp dụng từ 28/11). (a) Vài giờ trước trận, dựng cho mỗi đội 1 đội hình 11 người mạnh nhất có thể ra sân, dựa trên các trận mẫu mục 1: số phút, số trận đá chính, điểm FotMob, giá trị cầu thủ, các trận quan trọng (C1/EL, đại chiến) → chỉ số chất lượng từng cầu thủ; giữ sơ đồ quen thuộc (số hậu vệ/tiền vệ/tiền đạo hay dùng nhất). (b) Xác suất ra sân: vắng chắc chắn (chấn thương, treo giò được xác nhận) = 0; tin nghi ngờ/chưa xác thực xếp theo % độ tin tưởng (mặc định 50%); xoay tua do lịch dày (mục 23), trận ít quan trọng hoặc trước trận lớn → giảm 10–30% cho trụ cột. (c) Đối chiếu với đội hình dự kiến có nguồn theo mục 0(l) (độ trùng x/11) và lấy trung bình hai nguồn. (d) Tính chỉ số TẤN CÔNG (tiền vệ + tiền đạo), PHÒNG NGỰ (thủ môn + hậu vệ) và TỔNG so với đội hình trung bình trong các trận mẫu: ≤ 0,90 = YẾU HƠN mẫu (mẫu đang đánh giá cao đội này), ≥ 1,10 = MẠNH HƠN mẫu. Ghi vào cột BK gọn theo mục 32(c): sơ đồ, ba chỉ số, độ khớp XI dự kiến, trụ cột có thể dự bị – không liệt kê cả đội hình; kết luận AY của kèo liên quan ghi kết quả. Nếu chưa đủ dữ liệu, ghi lý do ở BK và trạng thái 'thiếu dữ liệu' ở dòng kiểm. (e) Ảnh hưởng tối đa ±1 bậc tier: đội hình phản bác kèo → hạ 1 bậc (A → B, B → C+, C+ → C). Bộ máy áp: chấp bàn – đội mình theo có tấn công hoặc phòng ngự ≤ 0,90; chấp góc – đội mình theo có tấn công ≤ 0,90; Tài bàn/góc/góc H1 – một trong hai đội tấn công ≤ 0,90; Xỉu bàn – một trong hai đội phòng ngự ≤ 0,90 (chỉ số = trung bình đội hình giả định và XI dự kiến có nguồn); đội hình ủng hộ kèo → chỉ ghi 'điểm cộng', không nâng tier. Hai nguồn lệch nhau (trùng ≤ 6/11 hoặc chênh ngược chiều > 0,2) → chưa hạ, ghi ⚠ và chờ đội hình chính thức. (f) Khi có đội hình chính thức (thường công bố khoảng 1 giờ trước trận; đối chiếu lúc chốt, 20 phút trước giờ đá): so với đội hình giả định (ai vào/ra), tính lại chỉ số; nếu xác nhận yếu hơn mẫu ≥ 10% ở phần phản bác kèo → hạ 1 bậc, bỏ khỏi Ưu tiên/TOP; ghi kết quả đối chiếu vào AY. ĐỘ KHỚP (người dùng 04/12): ghi 'XI chính thức khớp mô phỏng x/11 (p%)' kèm người vào/ra. LỆCH TRỤ CỘT (trụ cột = đội hình mạnh nhất từ các trận mẫu + 6 cầu thủ chỉ số cao nhất): trụ cột mô phỏng đá chính nhưng chính thức dự bị, hoặc ngược lại → ghi '⚠ lệch trụ cột: … → thận trọng' và đánh giá lại THẬN TRỌNG HƠN: ngưỡng phản bác của đội đó nâng từ 0,90 lên 0,95, kèo có đội hình phản bác bỏ khỏi Ưu tiên/TOP. (g) Đây chỉ là 1 tiêu chí phụ bên cạnh mẫu, mô hình, thị trường; không tự tạo kèo và không dùng một mình để phán đoán. Sau mỗi tuần rà soát RR các kèo có/không có cờ đội hình để đánh giá tiêu chí.

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '7' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc, Thẻ • nap.doi_hinh / nguon_web.py (J.League, Sports Mole) / nguon_web.py (J.League, Sports Mole); BK và bằng chứng XI

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Đội hình giả định phản bác (tấn công đội mình theo ≤ 0,90) → hạ 1 bậc
- ✔ ĐẠT — Đội hình ủng hộ → chỉ điểm cộng, KHÔNG nâng (B giữ B)
- ✔ ĐẠT — Hai nguồn đội hình lệch (⚠) → chưa hạ
- ✔ ĐẠT — 27(f)+32: XI chính thức lệch trụ cột → thận trọng: 0,93 bị hạ (ngưỡng 0,95), không lệch thì 0,93 giữ
- ✔ ĐẠT — Biên: chỉ số đội hình 0,90 → hạ; 0,91 → không
- ✔ ĐẠT — BK mất lý do hoặc để trống bị báo lỗi
- ✔ ĐẠT — C27.3: XI chính thức phản bác hạ đúng 1 bậc và bỏ Ưu tiên/TOP dù còn B
- ✔ ĐẠT — C27.3: đối chiếu XI vào/ra so lượt trước, tính lại số trùng
- ✔ ĐẠT — 14.4 – XI chưa công bố hợp lệ khi phân tích, chốt bắt buộc hai đội
- ✔ ĐẠT — 16.3 – J.League: 11 starter mỗi đội, đúng trận, bỏ XI thiếu người
- ✔ ĐẠT — Mục 27(c)(d) – XI dự kiến nguồn ngoài ghép tên viết khác (tên đệm/họ), không ghép khi mơ hồ (11/12)
- ✔ ĐẠT — Mục 27(b)/32(c) (19/12): cầu thủ vắng viết bí danh trong ngoặc hoặc tên gọi tắt (Oli ~ Oliver) vẫn ghép đúng người trong mẫu, không còn ở XI mô phỏng/“có thể dự bị”, mục 7 ghi đúng trụ cột vắng
- ✔ ĐẠT — Ghép tên XI chính thức viết khác với mẫu: đủ người thì mục 27 chạy, tên lạ hoặc đã dùng để trống
- ✔ ĐẠT — Tin lực lượng phản bác (hạ) → hạ 1 bậc
- ✔ ĐẠT — Thiếu khối lực lượng bị báo lỗi
- ✔ ĐẠT — C07.1: Án Yuta Arai đi vào lực lượng Tokyo Verdy đúng ngày
- ✔ ĐẠT — 13.4 – Hợp nhất từng cầu thủ, mâu thuẫn và XI trận trước
- ✔ ĐẠT — 15.1 – Danh sách vắng FotMob đủ kể cả nhóm trống và danh sách rỗng
- ✔ ĐẠT — 15.2 – Cầu thủ nghi ngờ vẫn ghi chưa xác nhận trong danh sách đủ
- ✔ ĐẠT — 15.3 – Thiếu khóa unavailable thì thử nguồn kế, XI trận trước không dùng
- ✔ ĐẠT — 16.1 – J.League: đúng giải, đội, ngày áp án và giờ công bố
- ✔ ĐẠT — 16.2 – Transfermarkt JAP1: án hiện tại, nguy cơ vòng sau và độ phủ
- ✔ ĐẠT — Mục 7/33 – XI dự kiến từ gói Anti bỏ qua XI trận trước (lastStarting11), lấy nguồn dự kiến kế tiếp (11/12)

### Mục 28 — ✔ khớp (mã 7d5ed5190a55)
**A1:**

28. LỐI ĐÁ & TỶ LỆ CHUYỂN ĐỔI RA GÓC (tiêu chí bắt buộc cho kèo góc FT và góc H1, áp dụng từ 28/11; kèo góc đang có RR tốt nhất). (a) Từ các trận mẫu mục 1 (FotMob, tách sân theo mục 20), ghi cho mỗi đội: cầm bóng %; hướng tấn công cánh trái + phải / trung lộ % (≥ 72% cánh = ĐÁ CÁNH, ≤ 66% = TRUNG LỘ); số quả tạt/trận (≥ 20 tạt nhiều, ≤ 13 ít tạt) và số quả tạt đối thủ được phép thực hiện; chạm bóng trong vòng cấm đối thủ (ghi/để lọt); số cú đánh đầu (≥ 2,5 cú + tạt ≥ 17 = TẠT CÁNH ĐÁNH ĐẦU); cú sút bị chặn; góc được hưởng/để đối thủ hưởng FT và H1. (b) TỶ LỆ CHUYỂN ĐỔI RA GÓC: góc/quả tạt (≥ 0,33 cao, ≤ 0,20 thấp), góc/chạm bóng vòng cấm; và chiều ngược lại cho phòng ngự (góc thủng/quả tạt của đối thủ). (c) KỲ VỌNG GÓC THEO LỐI ĐÁ mỗi đội = trung bình của [(tạt của đội + tạt đối thủ cho phép)/2 × (chuyển đổi của đội + chuyển đổi đối thủ để thủng)/2] và cách tính tương tự với chạm bóng vòng cấm; cộng hai đội = kỳ vọng FT; H1 theo tỷ lệ góc H1 của hai đội. Cầm bóng dự kiến = (cầm bóng đội nhà + 100 − cầm bóng đội khách)/2. (d) CỜ LỐI ĐÁ: DỒN ÉP TẠO GÓC (một đội dự kiến cầm bóng ≥ 57%, đá cánh/tạt nhiều, đối thủ để chạm vòng cấm ≥ 27/trận) → bất lợi Xỉu góc (bài học EL 27/11: đội mạnh dồn ép làm thua Xỉu góc); TẠT GẶP ĐỐI THỦ CHO TẠT (đội tạt ≥ 17 gặp đối thủ cho tạt ≥ 21 và dự kiến ≥ 5,8 góc) → bất lợi Xỉu góc; HAI ĐỘI ĐÁ CÁNH + TẠT NHIỀU (cánh ≥ 72% và tạt ≥ 17 cả hai) → bất lợi Xỉu góc; HAI ĐỘI ÍT TẠT (≤ 15), HAI ĐỘI ĐÁ TRUNG LỘ (≤ 66%) hoặc HAI ĐỘI CHUYỂN ĐỔI THẤP (góc/tạt ≤ 0,22) → bất lợi Tài góc. (e) Ảnh hưởng (giống mục 27): cờ phản bác kèo đang chọn → hạ 1 bậc (A → B, B → C+, C+ → C) và bỏ khỏi Ưu tiên/TOP nếu xuống dưới B; cờ ủng hộ → chỉ ghi nhận, KHÔNG tính điểm cộng, không nâng tier và không dùng làm lý do chọn Ưu tiên/TOP (Nam 11/12, review RR 23/11–06/12: kèo góc có cờ ủng hộ 30 kèo −10,68R, z −2,23; kèo bị cờ phản bác 20 kèo −9,75R nên GIỮ hạ bậc khi phản bác); kỳ vọng theo lối đá gần như trùng mô hình mục 19 nên KHÔNG dùng riêng con số kỳ vọng để đổi tier, chỉ dùng cờ. Ghi vào cột BL 'Lối đá & góc (mục 28)' ở dòng Góc FT và Góc H1 của mỗi trận, và tóm tắt trong kết luận AY của kèo góc ưu tiên. (f) Kiểm chứng ban đầu trên 18 trận EL 27/11: cờ lối đá đúng 6 – sai 3 – hoàn 1 (mẫu rất nhỏ); 3 kèo Xỉu góc FT thua (Beşiktaş, Celta, Dinamo) không bị cờ nào bắt → tiếp tục theo dõi, tổng kết tuần 30/11 so RR kèo góc có cờ ủng hộ / phản bác / trung tính để chỉnh ngưỡng.

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '28' • áp cho: Góc FT, Góc H1

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Góc: cờ lối đá PHẢN BÁC cửa chọn → hạ 1 bậc (A → B)
- ✔ ĐẠT — Góc: cờ lối đá ỦNG HỘ → chỉ ghi nhận, không tính điểm cộng, không nâng
- ✔ ĐẠT — C28.1/C28.2: Hồ sơ lối đá thiếu không được kết luận trung tính hay ✓

### Mục 29 — ✔ khớp (mã 84f34252117f)
**A1:**

29. KÈO THẺ – RR RIÊNG & ƯU TIÊN THEO TÍNH CHẤT TRẬN (áp dụng từ 28/11, theo người dùng). (a) Kèo thẻ phụ thuộc nhiều vào diễn biến trên sân (thẻ đỏ, tỷ số, cách điều hành) nên không đòi hỏi RR cao như các kèo khác, nhưng KHÔNG được bỏ qua: mọi trận vẫn phân tích đủ mục 4, 5, 24 (trọng tài, mẫu đội, tính chất trận). (b) TÁCH RR: kèo thẻ KHÔNG tính vào khung RR chung (TOP, 2 kèo ưu tiên, Tier A/B/C, toàn bộ kèo, rà soát mục 26, tổng kết tuần mục 18); có bảng 'KÈO THẺ • RR RIÊNG' ở mỗi tab và ở tab 'Tổng kết RR tuần' (theo tier, Tài/Xỉu, loại trận). Các kèo còn lại (chấp, bàn, góc FT, góc H1) phải phân tích chuẩn xác và được đánh giá bằng RR chung. (c) PHÂN LOẠI TRẬN cho kèo thẻ theo Elo (mục 25), chênh = |Elo nhà + 65 − Elo khách|: CÂN BẰNG < 100; CHÊNH VỪA 100–199; QUÁ LỆCH ≥ 200. TRẬN LỚN = hai đội ≥ 1800, derby/kình địch, trận quyết định (mục 24). NGOẠI HẠNG ANH = giải tranh chấp quyết liệt. Ghi loại trận ở cột BL dòng kèo thẻ. (d) ƯU TIÊN THẺ (TẠM KHÓA từ 11/12 theo mục 5 T3 – thẻ tối đa C+, không gắn nhãn; quy tắc dưới đây áp lại khi mở khóa): chỉ ở trận CÂN BẰNG, TRẬN LỚN hoặc Ngoại hạng Anh (chênh < 200); mỗi trận tối đa 1 kèo nhãn 'Thẻ ưu tiên' (nhãn riêng, không chiếm chỗ Ưu tiên 1/2 và TOP khung giờ), phải đạt tier B theo mục 5. Trận QUÁ LỆCH: kèo thẻ tối đa C, không ưu tiên (nhất là Tài thẻ). Trận CHÊNH VỪA ngoài PL/trận lớn: tối đa B, không ưu tiên. (e) Số liệu nền tuần 23–29/11 (36 kèo thẻ C1 + EL): toàn bộ −6,89R; trận cân bằng 7T–4B +1,93R (Tài thẻ 6T–2B +3,18R); chênh vừa 6T–6B −0,75R; quá lệch 3T–10B −8,07R (Tài thẻ 1T–7B −6,29R) → xác nhận quy tắc. Khi tách thẻ, RR chung tuần từ +2,04R lên +8,93R (ROI 6,2%), 2 kèo ưu tiên B+ +5,61R (ROI 14,0%). (f) Tổng kết tuần so RR thẻ theo loại trận để chỉnh ngưỡng chênh Elo. (g) J1 LEAGUE: kèo thẻ khó đoán → TẠM BỎ QUA kèo thẻ ở tab J1 theo người dùng (27/11); dòng thứ 5 mỗi trận J1 dùng cho chấp góc FT (mục 30). EREDIVISIE (Nam 24/12/2026): Pinnacle không mở kèo thẻ cho giải này → BỎ kèo thẻ, không tìm giá, không chấm; các thị trường còn lại như giải khác.

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '29' • áp cho: Thẻ

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Trận QUÁ LỆCH (chênh ≥ 200 Elo) → thẻ tối đa C
- ✔ ĐẠT — Trận CHÊNH VỪA ngoài PL/trận lớn → thẻ tối đa B
- ✔ ĐẠT — Biên: chênh 200 Elo → QUÁ LỆCH (C); 199 → CHÊNH VỪA (giữ C+)
- ✔ ĐẠT — Biên: CHÊNH VỪA ngoài PL/trận lớn bị giới hạn B (không lên A)
- ✔ ĐẠT — T3: không còn nhãn Thẻ ưu tiên (khóa B) – kể cả trận cân bằng / Ngoại hạng Anh
- ✔ ĐẠT — J1 bỏ kèo thẻ
- ✔ ĐẠT — Mục 29(g) – Eredivisie bỏ kèo thẻ như J1; giải khác vẫn chấm

### Mục 30 — ✔ khớp (mã 6bdf4a9ba79f)
**A1:**

30. CHẤP GÓC FT (thị trường thứ 6, mọi giải, từ 28/11 theo người dùng). (a) CÁCH NGƯỜI DÙNG GỬI: 'Đội X -1,5 góc ft - 1,90 - 1,92' = kèo Chấp/Được chấp (dấu −/+) – giá của chính cửa đó – giá cửa ngược lại (ví dụ 'Kobe -2,5 góc ft - 1,90 - 1,92' → Kobe −2,5 @1,90, Chiba +2,5 @1,92). Viết tắt KHÔNG có dấu ('A 0,5 góc - 1,98 - 2,11') = đội A CHẤP: A −0,5 @1,98, đội B +0,5 @2,11; có dấu '+' = A được chấp. Ghi mốc theo đội nhà ở cột BF (nhà −1,5 → '-1,5'). (b) MÔ HÌNH: góc mỗi đội ~ nhị thức âm (phương sai 1,3 × TB), TB = (góc đội được hưởng + góc đối thủ để thủng)/2 theo mẫu tách sân mục 20; mẫu = hiệu số góc (đội – đối thủ) các trận mẫu mục 1 của hai đội; tier theo mục 8 bản thử (a)(b) như các kèo khác; tính vào RR chung (không phải kèo thẻ). (c) MỤC 28 áp cho chấp góc: kỳ vọng góc theo lối đá từng đội ghi ở cột BL; cờ 'NHIỀU GÓC CHO đội X' / DỒN ÉP TẠO GÓC của đội X phản bác cửa đối thủ của X được chấp → hạ 1 bậc (A → B, B → C+, C+ → C); ủng hộ → chỉ ghi điểm cộng. Mục 27: đội vắng cầu thủ chạy cánh/tạt chính → điểm trừ cho cửa đội đó chấp. (d) VỊ TRÍ GHI: tab châu Âu (EL, PL, LL, BL, SA, PT, NL; tab C1 lệch 3 cột sang trái: AN:BI) khối 'CHẤP GÓC FT' ở dòng 200–249, hết dòng thì dùng tiếp 400–599 (nới 04/12), cùng cột AQ:BL (AQ ngày, AR trận, AS kèo, AT odds, AU hiệu số góc các trận mẫu, AV căn cứ, AW tier, AX nguồn, AY kết luận, AZ/BA kết quả; BB–BJ danh sách kèo, BE = 'Chấp góc FT'); tab J1 dùng dòng thứ 5 mỗi trận. Kèo chấp góc được xét Ưu tiên/TOP như kèo khác (mỗi trận tối đa 2 Ưu tiên). (e) CHẤM: hiệu số góc FT (nhà – khách) + mốc; mốc ¼ chia đôi như chấp bàn.

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '30(c)' • áp cho: Chấp góc

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Chấp góc: cờ NHIỀU GÓC CHO / DỒN ÉP của đối thủ → hạ 1 bậc

### Mục 31 — ✔ khớp (mã 64bbca7a18a4)
**A1:**

31. LỊCH SỬ ĐỐI ĐẦU – H2H (tiêu chí phụ, CHỈ GHI CHÚ – là dữ kiện bổ sung giúp phân tích chính xác hơn, KHÔNG phải tiêu chí xếp tier cho từng trận (người dùng 08/12), áp dụng cho MỌI kèo ở mọi tab, gồm hc, tot, cor, h1, card, chc và kèo mới theo mục 0(h), từ 04/12 theo người dùng). (a) NGUỒN: phần H2H trên trang trận FotMob, dự phòng ESPN theo mục 0(l), lấy tối đa 10 trận gần nhất đã đá trước giờ đá ở mọi giải chính thức (bỏ giao hữu); trận cũ hơn 5 năm chỉ lưu để tham khảo, KHÔNG tính % và cờ; trận phân định bằng hiệp phụ dùng tỷ số sau 90 phút nếu có hoặc xác định từ sự kiện FotMob; thiếu tỷ số này thì loại khỏi % kèo bàn và cờ (trận luân lưu tính là hòa). Dưới 3 trận trong 5 năm → ghi 'H2H MỎNG', không gắn cờ. Trang trận FotMob có phần H2H nhưng không có trận chính thức nào trong 5 năm (chưa gặp nhau, chỉ giao hữu hoặc trận cũ) là nguồn đã trả lời: ghi 'H2H 5 năm không có trận đủ điều kiện' (08/12). (b) TÓM TẮT MỘT DÒNG, ở AV dòng chấp bàn mỗi trận: 'H2H 5 năm: n trận • Đội nhà xT-yH-zB • TB a bàn • b góc • c thẻ • Cờ: …'; chỉ ghi trung bình góc/thẻ khi có số liệu, nêu số trận nếu chỉ có một phần. Dưới 3 trận ghi 'H2H MỎNG'. Chi tiết từng trận chỉ lưu ngoài Sheet. (c) XÁC SUẤT KÈO HIỆN TẠI ÁP VÀO LỊCH SỬ: lấy đúng kèo đang xét (cùng cửa, cùng mốc); kèo chờ giá dùng cửa/mốc tham chiếu mô hình và ghi rõ 'theo mốc tham chiếu'; có giá thật thì tính lại. Nếu mô hình thiếu đầu vào để xác định cửa/mốc hoặc thiếu số liệu thị trường mới từng trận, ghi rõ. Sau đó chấm trên từng trận đối đầu trong 5 năm như chấm kết quả mục 13 (thắng/thua nửa, hoàn tính như mục 8a) theo góc nhìn hai đội hiện tại (bất kể trận đó đá sân nào), ghi 'Mục 31: H2H x/n (p%) • cùng sân y/m (q%)' (cùng sân = các trận đội nhà hiện tại đá sân nhà). Chấp bàn và Tài/Xỉu bàn tính theo tỷ số FT; góc FT, góc H1, chấp góc và thẻ chỉ tính khi có số liệu từng trận, thiếu thì ghi 'chưa có số liệu góc/thẻ từng trận'. (d) CỜ ĐỐI ĐẦU – chỉ khi có từ 4 trận trong 5 năm: KHẮC TINH = một đội không thắng từ 4 lần gặp liên tiếp gần nhất; DỚP SÂN NHÀ = đội khách không thắng từ 3 lần gần nhất đến sân đội nhà hiện tại; ĐÁ TỆ KHI GẶP = đội đạt từ 10/15 điểm trong 5 trận mẫu gần nhất nhưng không thắng từ 3 trong 4 lần gặp gần nhất; CẦU TÀI/XỈU = từ 80% số trận đối đầu, hoặc cả 3 lần gặp gần nhất ở sân đội nhà hiện tại, cùng nằm một phía của mốc Tài/Xỉu bàn hiện tại; XEN KẼ TÀI/XỈU = 4 lần gặp gần nhất lần lượt Tài – Xỉu xen nhau (ghi cửa theo cầu cho lần này). (e) TÁC ĐỘNG: CHỈ GHI CHÚ (người dùng chọn 04/12) – kết quả/cờ H2H không đổi tier hoặc Ưu tiên/TOP; thiếu hoặc không có dữ liệu H2H chỉ ghi 'thiếu dữ liệu' ở dòng kiểm, KHÔNG phải mục bắt buộc của mục 0(l), KHÔNG hạ tier, KHÔNG bỏ Ưu tiên/TOP (người dùng nhấn lại 08/12: H2H đang quan sát, không dùng xếp tier). Bộ máy ghi bước '31' trong dòng 'Đã kiểm quy chuẩn' của mọi kèo. (f) TRÌNH BÀY: mọi kèo ghi cùng chuỗi ngắn mục (c) ở AV và AY, thêm tên cờ nếu liên quan, gồm cả kèo chờ giá hoặc thiếu số liệu. Chỉ dòng chấp bàn có thêm dòng tóm tắt (b) ở AV. (g) THEO DÕI ĐỂ ĐỀ XUẤT (người dùng 04/12): lưu % H2H của kèo (mục c) cùng kết quả mọi kèo; khi đủ 50–100 trận có H2H đủ điều kiện, so tỷ lệ đúng/RR của nhóm H2H ủng hộ và phản bác với nhóm không có H2H, báo người dùng kèm đề xuất có nên nâng H2H thành tiêu chí chính ảnh hưởng tier hay không. Trước khi người dùng duyệt, H2H vẫn chỉ ghi chú (mục e).

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '31' • áp cho: Chấp bàn, Tài/Xỉu bàn, Góc FT, Góc H1, Chấp góc, Thẻ • rules/h2h.py / nap.doi_dau; AV/AY mọi kèo kể cả mốc tham chiếu, tóm tắt 1 dòng ở AV chấp bàn; chỉ ghi chú

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Lọc H2H: bỏ giao hữu, mới nhất trước, trận cũ hơn 5 năm chỉ tham khảo
- ✔ ĐẠT — % kèo hiện tại: Nhà −0,5 thắng 4/5 trận H2H 5 năm (80%), cùng sân 3/3 (100%)
- ✔ ĐẠT — % tính thắng nửa như mục 8a: Nhà −0,75 → 2 thắng + 2 thắng nửa = 3/5 (60%)
- ✔ ĐẠT — Tài/Xỉu theo tỷ số FT: Tài 2,5 đạt 2/5 (40%)
- ✔ ĐẠT — Góc/thẻ không có số liệu từng trận → ghi chưa có số liệu
- ✔ ĐẠT — Cờ KHẮC TINH (Khach không thắng ≥ 4 lần liên tiếp) và DỚP SÂN NHÀ (≥ 3 lần) khi có ≥ 4 trận/5 năm
- ✔ ĐẠT — Cờ XEN KẼ TÀI/XỈU: 4 lần gặp gần nhất T-X-T-X → theo cầu lần này Xỉu
- ✔ ĐẠT — Cờ CẦU TÀI/XỈU: ≥ 80% trận cùng phía mốc; 3/5 (60%) → không cờ
- ✔ ĐẠT — Cờ ĐÁ TỆ KHI GẶP: Khach 10/15 điểm mà không thắng 4/4 lần gặp; 9/15 → không
- ✔ ĐẠT — Dưới 4 trận trong 5 năm → không gắn cờ; dưới 3 → H2H MỎNG
- ✔ ĐẠT — Trận hiệp phụ không tính %; trận luân lưu tính hòa
- ✔ ĐẠT — Tóm tắt một dòng, không chứa từng trận và thêm TB khi có
- ✔ ĐẠT — Kèo góc chờ giá dùng cửa/mốc mô hình
- ✔ ĐẠT — Kèo thẻ và dừng sớm vẫn ghi kết quả H2H
- ✔ ĐẠT — Thị trường mới sử dụng số đo đã chuẩn hóa
- ✔ ĐẠT — CHỈ GHI CHÚ: cờ đối đầu phản bác không hạ tier (A giữ A), ủng hộ không nâng (B giữ B); có bước 31 trong dòng kiểm
- ✔ ĐẠT — Không có dữ liệu đối đầu → vẫn ghi bước 31 (chưa có dữ liệu), tier không đổi
- ✔ ĐẠT — AV/AY sai khác bị báo lỗi
- ✔ ĐẠT — C31.1: Tỷ số hiệp phụ có dữ liệu 90 phút, tính đúng bàn bù giờ
- ✔ ĐẠT — C31.1: Trận cùng ngày đã kết thúc trước giờ xét được giữ, tập rỗng ghi H2H MỎNG
- ✔ ĐẠT — 13.6 – Đọc ID nhiều kiểu URL, AET/Pen và lý do thiếu 90 phút
- ✔ ĐẠT — Mục 31(a) – không có trận đối đầu đủ điều kiện 5 năm là đủ nguồn, không áp 0(l) (08/12)
- ✔ ĐẠT — Mục 31 – mọi câu H2H bộ máy ghi đều được cổng nhận, kể cả thiếu tỷ số H1

### Mục 32 — ✔ khớp (mã f4794bcbe0df)
**A1:**

32. TRÌNH BÀY TINH GỌN (người dùng 04/12/2026 23:20; áp mọi tab kèo hiện có và tab/kèo mới theo mục 0(h)). (a) KHÔNG GHI NGUỒN LÊN SHEET: các ô phân tích kèo (AU, AV, AX, AY, BK, BL; tab C1 lệch 3 cột) không ghi tên nguồn, tên trang web, đường dẫn, mã HTTP hay danh sách 'đã thử'; chỉ ghi dữ liệu chính. Hồ sơ nguồn đầy đủ (nguồn, giờ kiểm, chuỗi đã thử, đường dẫn trận, giờ chụp giá) lưu trong engine/sheet_engine (nguon_chi_tiet, fotmob, nguon_muc, price_src); cổng chặn kiểm bằng chứng trên hồ sơ này. Cột AX chỉ ghi 'Giá lúc HH:MM dd/mm' (giá chấp/tài xỉu bàn), 'Giá người dùng gửi' hoặc 'Chờ giá'; trận từ 24/12/2026 cột này là R ĐỀ XUẤT (mục 46), giờ lấy giá chỉ giữ trong hồ sơ. (b) TINH GỌN CHỮ: bỏ chữ thừa không giúp phân tích; mục 23 ghi số nghỉ, trận kế tiếp, BXH, mục tiêu với khoảng cách điểm ngắn gọn; lối đá (mục 28/30) chỉ giữ cầm bóng, tỷ lệ cánh/trung lộ, tạt, góc FT/H1, số trận cùng sân. Giới hạn độ dài mỗi ô (ký tự): AU 300, AV 450 (dòng chấp bàn 1.600 vì chứa H2H, mục 7, mục 23), AX 40, AY 1.100, BK 600, BL 900; vượt là cổng chặn, phải rút gọn thay vì kéo dài ô. (c) ĐỘI HÌNH: không liệt kê cả 11 người. Mục 7 (AV dòng chấp bàn) mỗi đội ghi: chấn thương, treo giò, nghi ngờ – chỉ tên trụ cột, cầu thủ ít ra sân chỉ ghi số lượng; đội hình dự kiến/chính thức + sơ đồ + trụ cột có thể dự bị (có trong đội hình mạnh nhất nhưng không ở XI dự kiến, không vắng). Cột BK mỗi đội: sơ đồ, chỉ số tấn công/phòng ngự/tổng, độ khớp XI dự kiến x/11, trụ cột có thể dự bị; khi có XI chính thức ghi độ khớp % và lệch trụ cột theo mục 27(f). Trụ cột = đội hình mạnh nhất từ các trận mẫu (mục 27a) + 6 cầu thủ chỉ số cao nhất. (d) BỘ MÁY: khuon/gon.py (ax, luc_luong, doi_chieu_xi, key_lech, lich, GIOI_HAN, loi_nguon); cổng C32.1 (còn tên nguồn/link), C32.2 (vượt độ dài), C32.3 (kế hoạch phân tích/chốt từ 05/12 thiếu hồ sơ nguon_chi_tiet). Khối phong độ: cột cuối là 'Ghi chú' (chỉ số thiếu + lý do, xG), khối trọng tài: cột 'Phạm vi mẫu'; ô L3 chỉ ghi mẫu và giờ chốt; cổng C32.1 kiểm cả hai khối. KHUNG (hàng 1–5, mọi tab, cả nhánh công thức của ngày cũ): không còn tên nguồn/link, không tiêu đề 'Nguồn' (cột AX khối nhận định ghi 'Giá lúc', tiêu đề cũ đổi 'Ghi chú'/'Phạm vi mẫu'); bộ máy tự làm sạch khi dựng khung (khuon/hien_thi.lam_sach_khung), cổng C32.4 chặn nếu còn. VÙNG DÒNG (nới 04/12, mọi tab): kèo chính 150–199, 250–399 rồi 600–2199 (J1 150–399 rồi 600–2199), chấp góc 200–249 rồi 400–599; khung hiển thị đọc 150–2199 (khuon/dinh_danh.HET_KEO). Ô chọn ngày B1 tự có ngày mới: 8 tab danh sách ngày được bộ máy thêm ngày mỗi lượt, tab C1 lấy danh sách từ cột ngày duy nhất của danh sách kèo. (e) QUYỀN: chỉ Claude sửa, bổ sung quy chuẩn = A1 = bộ máy. Mỗi việc giao Codex phải yêu cầu Codex đọc kỹ toàn văn rules/quy_chuan.md hiện hành trước khi chạy và ghi mã phiên bản đã đọc vào biên bản; Codex chỉ đọc và làm theo, không sửa, không bổ sung bất cứ phần nào ảnh hưởng quy chuẩn, A1, bộ máy, cổng chặn hay ca kiểm (chỉ được đề xuất cho Claude). (f) MÔ HÌNH CODEX (Nam 18/12/2026 07:50, mọi tab kèo, mọi lượt từ nay): MỌI việc giao Codex – phân tích, chốt T−20, chấm kết quả, tính RR ngày/tuần, backtest, kiểm/đối chiếu A1, audit, kế hoạch ghi Sheet, lượt chạy theo lịch – đều gọi 'codex exec -m gpt-6.3-astra -c model_reasoning_effort=high' qua tools/codex_chay.sh (luôn đóng stdin), dùng gói ChatGPT hiện có, KHÔNG chuyển sang API trả phí. tools/khoi_phuc_dang_nhap.sh ghi sẵn mô hình và mức suy luận vào ~/.codex/config.toml. Gói không còn mô hình này → chạy mô hình mặc định và báo Nam một dòng. Biên bản mỗi lượt Codex ghi mô hình đã chạy. Không đổi ngưỡng, trọng số, tier hay quy tắc chấm.

**Bộ máy:** Khuôn ghi sheet • 32(f) Codex: registry.CODEX_MO_HINH/CODEX_SUY_LUAN, tools/codex_chay.sh, tools/codex_cau_hinh.py (gọi từ khoi_phuc_dang_nhap.sh); khuon/gon.py (ax, luc_luong, doi_chieu_xi, key_lech, lich, GIOI_HAN, loi_nguon); trinh_bay.bk_text/truoc_tran; engine 27(f) ngưỡng 0,95; cổng C32.1–C32.3 (rules/noi_dung.GON_loi, cong_chan); khung: hien_thi.lam_sach_khung + cổng C32.4 (hien_thi.loi_nguon_khung)

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — C32.2 – ô AV chấp bàn rút gọn dần chữ mục tiêu dài, giữ Mục 7/23 và cờ (a)(b)(c) (11/12)
- ✔ ĐẠT — C32.2 – XI chính thức: AY chỉ % khớp + số trụ cột lệch, BK tên gọn (không vượt giới hạn ô khi chốt)
- ✔ ĐẠT — C32.2 – ô BK bộ máy sinh luôn ≤ 600 ký tự: rút gọn dần, giữ sơ đồ, 3 chỉ số, % khớp, cảnh báo trụ cột (05/12)
- ✔ ĐẠT — C32.4 – khung hàng 1–5 (cả nhánh ngày cũ) không còn tên nguồn/tiêu đề Nguồn; bộ máy tự làm sạch, giá trị tràn bỏ qua
- ✔ ĐẠT — Mục 32 – vùng dòng nới (chấp góc 400–599, kèo chính tới 2199) và B1 CL tự lấy ngày từ danh sách
- ✔ ĐẠT — Mục 32 – Sheet không tên nguồn/link, ô không vượt giới hạn, đội hình gọn (trụ cột), XI chính thức % khớp + lệch trụ cột
- ✔ ĐẠT — C32.2 – AY quá dài (BL 19/12 AY226 thật): rút ≤ 1.100, giữ nguyên cụm Đã kiểm + H2H mục 31 cho cổng (19/12)
- ✔ ĐẠT — Mục 32(b) – ô BL lối đá quá 900 ký tự: bỏ phần Cờ trùng kết luận, giữ kết luận (14/12 Real Madrid–Osasuna)
- ✔ ĐẠT — Mục 32(a) C32.1 – câu giá đi ngược mục 14(1) trong kết luận không chứa tên nhà cái/nguồn (chốt J1 13/12 AY265)
- ✔ ĐẠT — Mục 32(f) (Nam 18/12): mọi việc giao Codex (phân tích, chốt, chấm, RR, backtest, kiểm, kế hoạch ghi, lịch) chạy gpt-6.3-astra suy luận high qua tools/codex_chay.sh; config.toml khóa sẵn; tài liệu không còn codex exec trần

### Mục 33 — ✔ khớp (mã c49f1f252bcd)
**A1:**

33. ĐẦU VÀO TỪ ANTIGRAVITY (Anti) – KHUÔN DỮ LIỆU VÀ LƯỢT T−20 (Nam 11/12, mọi tab, mọi giai đoạn). (a) VAI TRÒ: Anti chỉ THU THẬP dữ liệu từng trận, không chấm, không xếp tier, không ghi Sheet. Codex chạy bộ máy và phân tích; Claude kiểm đúng A1 = bộ máy; luồng 03 ghi Sheet. Gói của Anti theo khuôn 'anti-1' (khuon/anti.py, mẫu khuon/anti_mau/), một tệp JSON cho mỗi giải, ngày và giai đoạn 'truoc' (phân tích trước trận) hoặc 't20' (chốt 20 phút trước giờ đá), đặt tại khuon/anti_goi/<YYYY-MM-DD theo giờ VN>/ và chỉ được chuyển khi 'python3 khuon/anti.py kiem <tệp>' ĐẠT 0 lỗi. (b) TRƯỜNG BẮT BUỘC MỖI TRẬN (độ chi tiết theo mẫu Nam 10/12 Arsenal – Real Madrid và CL T−20): định danh (đội nhà, đội khách, giờ đá UTC+7, vòng, sân) và thời điểm thu; Elo hai đội (mục 25); trọng tài chính, quốc tịch, mẫu 12 tháng (số trận, vàng/trận, TB giải, đỏ, pen, lỗi/trận), mẫu cùng giải mùa này khi có, tổ VAR – chưa công bố thì ghi lý do (mục 4); BXH giải đang đá và BXH VĐQG của mỗi đội, mục tiêu/động lực có căn cứ (mục 23); trận gần nhất (tỷ số, giải), số ngày nghỉ, trận kế tiếp (đối thủ, giải, cách mấy ngày) (mục 23); trạng thái đội hình (chính thức/dự kiến/chưa công bố, giờ dự kiến công bố), XI dự kiến kèm sơ đồ và điểm khác nhau giữa các nguồn, danh sách triệu tập chính thức khi CLB công bố (mục 27); lực lượng từng cầu thủ: lý do, trạng thái (vắng/nghi ngờ/sẵn sàng), tình trạng tập lại, mâu thuẫn giữa nguồn, án treo giò áp ở giải nào – án chỉ ở giải quốc nội thì không tính vắng ở cúp châu Âu và ngược lại (mục 7); giá 6 thị trường (J1, Eredivisie 5; giải/ngày người dùng bỏ thẻ thì bỏ thẻ): mốc chính đang hiển thị, đủ giá hai cửa CÙNG một nhà cái, thời điểm chụp, cùng thang mốc phụ (mục 6); phong độ 15 trận VĐQG + cúp châu lục mỗi đội (mục 1; trận trước 17/12: 10): ngày giờ, giải, sân, đối thủ, tỷ số H1/FT, góc H1/FT từng đội, vàng/đỏ từng đội, xG/xGA, cú sút, sút trúng đích, ghi chú thẻ HLV/không trên sân (mục 12); đối đầu chính thức (bỏ giao hữu) với tỷ số H1/FT, góc, thẻ, đội chủ nhà và độ phủ dữ liệu (mục 31); danh sách mục thiếu/cần cập nhật sát giờ kèm lý do. Trường không tìm được: để null và ghi vào danh sách 'thieu' (đường dẫn trường + lý do) – không bịa, không để trống im lặng. (c) LƯỢT T−20: gói 't20' chụp trong 35 phút trước giờ đá (Anti chạy khoảng T−35 đến T−25), gồm: mỗi kèo đã phân tích – mốc gốc, giá hai cửa ở ĐÚNG mốc gốc hiện tại (lấy từ thang mốc phụ), mốc chính hiện tại và giá, mức lệch; đội hình chính thức đủ 11 + 11, dự bị, danh sách vắng; trọng tài/VAR; tin lực lượng mới. Codex đánh giá lại từng kèo so với lần phân tích trước (giá cùng mốc, mốc chính, đội hình chính thức so XI dự kiến theo mục 27(f), lực lượng) bằng chot.py, không chỉnh tier tay. (d) CÁCH BỘ MÁY DÙNG GÓI (khuon/anti.py tự nạp khi chạy chay.py/chot.py, không cần chuyển tay): giá người dùng gửi luôn là giá duy nhất (mục 6); chấp bàn và tài xỉu bàn người dùng chưa gửi giá → giá Pinnacle trong gói là 'bản giá Pinnacle có thời điểm' của chuỗi giá mục 0(l) (lượt chốt chỉ nhận khi chụp không quá 20 phút, quá hạn thì bộ máy tự lấy Pinnacle mới); giá góc FT, góc H1, thẻ, chấp góc trong gói LÀ giá phân tích khi người dùng chưa gửi (Nam 11/12: người dùng chỉ gửi khi Anti không tìm được) – chọn mốc chính đủ hai cửa cùng một nhà cái, Pinnacle trước rồi nhà cái khác; không có Pinnacle cho chấp/tài xỉu bàn thì cũng lấy nhà cái khác trong gói; lượt chốt dùng bản gói mới nhất (t20 trước truoc); Anti phải tìm NHIỀU NGUỒN để có đủ kèo và giá; giá phụ và nhà cái thứ hai dùng đối chiếu mục 16(c); lực lượng, XI dự kiến/chính thức và mục tiêu trong gói là 'bản tin đã đối chiếu' (mục 7, 23, 27), FotMob vẫn là nguồn chính; phong độ, trọng tài, đối đầu trong gói chỉ để Codex đối chiếu với số bộ máy tự nạp – lệch thì ghi lưu ý trong biên bản, không ghi đè số bộ máy. Không ghi nguồn lên Sheet (mục 32). (e) CỔNG C33: có gói cho ngày phân tích thì mọi gói phải ĐẠT khuôn (đủ trường hoặc có lý do ở 'thieu', đúng giải/ngày, hai đội và giờ đá khớp lịch, thu trước giờ đá, gói t20 đúng khung thời gian, đủ 11 cầu thủ mỗi XI có ghi, giá hai cửa > 1, phong độ không lẫn cúp quốc nội/giao hữu) – sai là dừng lượt, báo tệp, trận, trường, lý do. Không có gói → bộ máy tự nạp như trước (không chặn). Gói chỉ là dữ liệu đầu vào: không đổi ngưỡng, trọng số, thứ tự chấm hay danh sách mục bắt buộc (mục 0(h)(2)). (f) PHẦN MÁY CỦA GÓI (Nam 11/12 sau bài HSV – Schalke, mọi tab): số liệu có nguồn gốc máy đọc được thì bộ máy lấy thẳng, Anti không tìm tay và không được ghi thiếu: (1) giá Pinnacle – một lần gọi toàn giải leagues/<id>/matchups + leagues/<id>/markets/straight (Arcadia), gồm trận cha và trận con 'Corners'/'Bookings' cùng parentId: đủ 6 kèo phân tích (chấp/tài xỉu bàn, tài xỉu góc FT, góc H1, chấp góc, thẻ) với mốc chính và toàn bộ mốc phụ, cùng kèo thêm để đối chiếu (chấp/tài xỉu bàn H1, chấp góc H1, chấp thẻ, 1X2 FT/H1/thẻ, tổng bàn/góc/thẻ từng đội) và danh sách thị trường Pinnacle đang mở lúc chụp; (2) FotMob – phong độ theo mục 1 (15 trận) và TOÀN BỘ đối đầu chính thức (bỏ giao hữu), mỗi trận đọc tỷ số H1 (sự kiện HT), góc H1/FT, vàng, đỏ (thiếu trong thống kê thì đếm sự kiện thẻ), xG, sút, trúng đích; BXH tổng/sân nhà/sân khách; trọng tài 12 tháng; Elo; lịch; (3) bảng tổng hợp máy tính lại từ chính các dòng của gói: phong độ mẫu mục 1 / chỉ VĐQG / cùng sân (T-H-B, bàn, H1, xG/xGA, sút, góc đội/đối thủ/tổng và góc H1, vàng) và đối đầu toàn bộ + 5 năm (T-H-B theo đội nhà, số trận cùng chủ nhà, TB bàn, góc FT/H1, thẻ quy đổi, độ phủ). Anti chỉ bổ sung phần web: BXH chữ, mục tiêu, Elo hạng và xác suất ClubElo, lịch, chi tiết trọng tài và tổ VAR, XI dự kiến từ ít nhất 2 nguồn, lực lượng từng cầu thủ, giá nhà cái khác. Sau lượt Anti, bộ máy ghi đè lại phần máy (số máy là chuẩn, lệch thì ghi biên bản) rồi mới kiểm cổng. Cổng C33.11: Pinnacle đang mở thị trường mà gói thiếu mốc chính Pinnacle → chặn (không được ghi 'thiếu giá'). C33.12: gói trước trận thiếu bảng tổng hợp, tổng hợp không khớp số tính lại, hoặc thiếu BXH sân nhà/sân khách không có lý do → chặn. (g) KHUNG LỰC LƯỢNG J1 (Nam 12/12, CHỈ tab J1 League; các tab khác giữ nguyên): FotMob không có danh sách vắng của J1 nên Anti phải rà TOÀN BỘ trang có tin lực lượng (trang CLB, J.League tin/kỷ luật, Transfermarkt, báo Nhật, trang dự đoán…) và ghi 'luc_luong_kiem' cho mỗi đội: các nhóm đã xác nhận (chấn thương, treo giò, nghi ngờ), ít nhất 2 trang đã rà kèm ngày tin, thời điểm rà. Nhóm đã rà mà không có ai = nguồn bổ sung xác nhận không có trường hợp (mục 7), nên mục lực lượng không còn bị coi là 'Thiếu nguồn' (mục 0(l)) chỉ vì nhóm đó trống. Cổng C33.13: gói J1 (trước trận và T−20) thiếu khung hoặc chưa đủ 3 nhóm / 2 nguồn → chặn, trả Anti rà tiếp (không miễn bằng 'thieu'). Không đổi ngưỡng, trọng số hay tier.

**Bộ máy:** Khâu nạp dữ liệu (run_day) + kiểm đầu vào (audit) • khuon/anti.py: khuôn anti-1 (kiem_goi = cổng C33), nap → bản giá Pinnacle bàn + bản tin KHUON_LUC_LUONG + gia/anti_tham_chieu.json; chay.py tự gọi, nap.anti_luc_luong; mẫu khuon/anti_mau/; ca kiểm 33; 33(g) J1: _kiem_khung_luc_luong (C33.13) + _tin_doi → checked_categories (nap.luc_luong)

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mục 33(d) – gói t20 thiếu kèo thì lùi về giá gói trước gần nhất, không xóa giá đang có (12/12)
- ✔ ĐẠT — Mục 33(e) – lượt chỉ kiểm gói của giải trong lượt, gói giải khác cùng ngày không chặn (12/12)
- ✔ ĐẠT — Mục 33 – hai mẫu Anti chuẩn (tệp Nam 10/12) đạt khuôn anti-1
- ✔ ĐẠT — C33 – thiếu trường không lý do / cúp quốc nội trong phong độ → chặn; ghi lý do ở thieu → đạt
- ✔ ĐẠT — C33 – gói t20 ngoài khung 35 phút hoặc XI thiếu người → chặn
- ✔ ĐẠT — Mục 33(d) – giá Pinnacle bàn vào bản giá; mọi giá vào tham chiếu (giá phân tích góc/thẻ qua gia_chinh); bản tin lực lượng + XI chính thức
- ✔ ĐẠT — Mục 33(d) – giá người dùng vẫn đứng trước bản giá Pinnacle trong chuỗi giá
- ✔ ĐẠT — Mục 33(e) – không có gói → không chặn, bộ máy nạp như cũ
- ✔ ĐẠT — Mục 33(d) – gộp giá giữ bản mới nhất, bản cũ sang _truoc (14(1))
- ✔ ĐẠT — Mục 33 – Anti trên cloud: gói ĐẠT chép thư mục chung, lay lấy về, quyền hạn chế (Nam 11/12)
- ✔ ĐẠT — Mục 33(f) – Pinnacle một lần gọi toàn giải đủ 6 kèo gồm trận con Corners/Bookings + mốc phụ
- ✔ ĐẠT — C33.11 – Pinnacle mở kèo mà gói ghi thiếu giá → chặn; phần máy bù → đạt (HSV–S04 11/12)
- ✔ ĐẠT — C33.12 – tổng hợp phong độ/đối đầu do máy tính, sửa tay → chặn
- ✔ ĐẠT — Mục 33 – tom-tat ưu tiên mốc chính Pinnacle hơn nguồn dự phòng
- ✔ ĐẠT — C33.8 – gói Anti phải bỏ thẻ HLV/không trên sân khỏi vang/do (mục 12)
- ✔ ĐẠT — Mục 33(g) – J1 bắt buộc khung lực lượng đủ 3 nhóm (C33.13); nhóm đã rà không có ai = xác nhận không có (Nam 12/12)
- ✔ ĐẠT — Anti việc chạy đều – máy đếm câu tìm thật, thiếu thì trả lại trong cùng hội thoại
- ✔ ĐẠT — Anti việc chạy đều – kiểm chéo không lộ số máy, soi ngược chọn một kèo nguy nhất
- ✔ ĐẠT — Anti việc chạy đều – gộp trọng tài FotMob viết hai tên
- ✔ ĐẠT — Anti việc chạy đều – số liệu trọng tài, Elo đủ 9 giải
- ✔ ĐẠT — Anti việc chạy đều – trọng tài: đúng một cách đếm thẻ, lệch thì chỉ ra trận

### Mục 34 — ✔ khớp (mã 4ae2de82b938)
**A1:**

34. GIẢ ĐỊNH NỔ BÀN SỚM CHO KÈO CHẤP GÓC – KÈO GỠ LIVE; MỞ RỘNG 34(h) KÈO CHẾT SỚM CHO MỌI KÈO (Nam 13/12, 34(h) Nam 14/12, mọi tab kèo, CHỈ lượt chốt 20 phút trước giờ đá; phân tích trước trận không áp). Bài học 12/12: Levante −0,5 góc FT (chấp bàn đồng banh) và Newcastle −1 góc FT (chấp bàn ½) đều tier B, TOP 1, cùng thua vì đội chấp góc ghi 2–3 bàn rất sớm, hết hứng tấn công nên góc yếu. Người dùng vào kèo chấp góc ngay khi có phân tích chốt T−20, nên giả định này KHÔNG để né kèo mà để chuẩn bị sẵn KÈO GỠ: kèo gốc đã vào rồi đội chấp góc mới nổ sớm thì vào thêm kèo nào live để gỡ. (a) PHẠM VI: kèo chấp góc FT (mục 30) tier A hoặc B có giá, cửa đang chọn là đội ĐI CHẤP góc (mốc theo cửa chọn < 0) HOẶC đội ĐƯỢC CHẤP góc ở kèo căng chỉ +0,5 / +1 / +1,5 góc (Nam 13/12 06:57; từ +2 góc trở lên không áp); giả định luôn xét đội mình đã chọn nổ bàn sớm; chấp góc H1 chưa là thị trường phân tích, khi thêm theo mục 0(h) thì áp như chấp góc FT. (b) THỰC LỰC TƯƠNG ĐƯƠNG (hai đội yếu, hai đội trung bình hay hai đội mạnh gặp nhau) = mốc chấp bàn chính của trận (dòng chấp bàn, giá thật hoặc mốc tham chiếu khi chờ giá) có trị tuyệt đối ≤ 0,5 (đồng banh, ¼, ½); thiếu dòng chấp bàn thì dùng hiệu số bàn kỳ vọng của mô hình (mục 19) ≤ 0,5. (c) GIẢ ĐỊNH: kèo gốc đã vào; đội mình chọn (đội chấp góc, hoặc đội được chấp góc ở kèo căng) dẫn ≥ 2 bàn trước khoảng phút 30 → lui về phòng thủ giữ tỉ số, giảm ép, ít tạt, góc yếu, kèo gốc bất lợi. Bộ máy lấy bằng chứng từ mẫu mục 1 của chính đội đó: số trận thắng cách biệt ≥ 2 bàn; trong các trận đó kèo chấp góc ở đúng mốc gốc thắng bao nhiêu, Xỉu góc FT ở mốc góc FT hiện tại đạt bao nhiêu, góc trung bình của đội và đối thủ. (d) KÈO GỠ (vào live sau khi nổ sớm, giá live tại thời điểm đó): hai lựa chọn – cửa ĐỐI THỦ ở kèo chấp góc live (gỡ trực tiếp: đối thủ bị dẫn sẽ dâng lên, ăn nhiều góc hơn) và Xỉu góc live (góc yếu thì tổng góc thấp); có từ 3 trận mẫu thắng ≥ 2 bàn thì chọn lựa chọn đạt nhiều hơn trong các trận đó (cửa đối thủ ăn góc = số trận kèo gốc thua; bằng nhau thì cửa đối thủ), lựa chọn còn lại ghi trong ngoặc; dưới 3 trận thì gỡ bằng cửa đối thủ chấp góc live, ghi '(mẫu mỏng)'. CÁCH ĐI: đội chấp góc dẫn ≥ 2 bàn trước phút 30 → vào kèo gỡ, tiền gỡ không vượt tiền kèo gốc (gỡ một phần, không gấp thếp); chưa dẫn ≥ 2 bàn đến phút 30 → giữ kèo gốc, không gỡ. (e) GHI SHEET (gọn, không ghi nguồn – mục 32): đầu phần ghi chú của ô kết luận dòng chấp góc: '⚡ GIẢ ĐỊNH NỔ SỚM (mục 34): chấp bàn <mốc> – đã vào <đội> <mốc góc có dấu> góc; <đội> dẫn ≥ 2 bàn trước 30' → lui về giữ tỉ số, góc yếu • mẫu thắng ≥ 2 bàn <n>/<số trận mẫu>: <mốc góc> góc <thắng>/<n>, Xỉu góc <mốc> <đạt>/<n>, góc TB <đội>–<đối thủ> <x>–<y> • gỡ: <kèo gỡ live> (hoặc <lựa chọn còn lại>) • live: dẫn ≥ 2 bàn trước 30' → vào kèo gỡ, tiền ≤ kèo gốc; chưa → giữ, không gỡ'; ô kết luận vượt giới hạn (mục 32) thì bỏ phần '(hoặc …)' trước, rồi bỏ góc TB, rồi rút 'lui về giữ tỉ số,', giữ kèo gỡ chính và cách đi; dòng 'Đã kiểm quy chuẩn' có '34' (áp hoặc không áp kèm lý do) ở mọi dòng chấp góc lượt chốt. Tin báo Nam ở lượt chốt phải nêu giả định và kèo gỡ của từng kèo được áp. (f) CHỈ CẢNH BÁO + KÈO GỠ: không đổi tier, Ưu tiên, TOP (cổng C09.5 giữ nguyên); theo dõi RR các kèo được áp và kèo gỡ trong 20–30 kèo rồi báo Nam đề xuất (mục 0(k)). (g) CỔNG C34 (rules/noi_dung.loi_34, khuon/chot.py): lượt chốt thiếu bước 34 hoặc hồ sơ giả định ở dòng chấp góc (C34.1), điều kiện áp sai hoặc mốc chấp bàn lệch dòng chấp bàn (C34.2), áp mà kết luận thiếu kịch bản/kèo gỡ/cách đi live hoặc ghi giả định ở kèo không đủ điều kiện (C34.3) → dừng lượt. (h) [NGỪNG ÁP cho trận đá từ 23/12/2026 giờ VN – Nam 22/12/2026: đã có kèo rung giờ nghỉ mục 45 thì bỏ phần này; (a)–(g) vẫn giữ; hồ sơ trận trước 23/12 vẫn kiểm theo phần này] MỞ RỘNG – KÈO CHẾT SỚM CHO MỌI KÈO, ĐI RUNG ĐỂ GỠ (Nam 14/12, mọi tab, CHỈ lượt chốt T−20): trận diễn biến bất ngờ làm kèo gốc chết từ sớm (đi Xỉu mà nổ Tài sớm, đi Tài mà trận chết, đi chấp mà đội kia nổ bàn/góc) thì không gỡ được bằng chính kèo gốc – phân tích chốt phải ghi sẵn kịch bản và kèo gỡ đi rung. (1) PHẠM VI: mọi kèo tier A hoặc B có giá ở lượt chốt – chấp bàn FT, Tài/Xỉu bàn FT, góc FT, góc H1, thẻ FT (giải còn kèo thẻ), chấp góc FT khi chưa áp 34(a)–(g) (đã áp 34(a)–(g) thì chỉ giữ 34(a)–(g)); thị trường mới (mục 0(h)) thêm điều kiện riêng khi tích hợp. (2) ĐIỀU KIỆN KÍCH HOẠT 'CHẾT SỚM' (L = mốc kèo gốc): Xỉu bàn – ≥ max(2, ⌈L⌉−1) bàn trước 30'; Tài bàn – 0–0 hết H1 (L < 3) hoặc ≤ 1 bàn hết H1 (L ≥ 3); Xỉu góc FT – ≥ ⌈L/2⌉ góc trước 30'; Tài góc FT – ≤ ⌊L/4⌋ góc hết H1; Xỉu góc H1 – ≥ max(2, ⌈L⌉−1) góc trước 25'; Tài góc H1 – ≤ 1 góc đến 35'; Xỉu thẻ – ≥ ⌈L/2⌉ thẻ quy đổi hết H1; Tài thẻ – 0 thẻ hết H1; chấp bàn – đội mình chấp hoặc đồng banh (mốc theo cửa chọn ≤ 0): đối thủ dẫn trước 30', đội mình được chấp +x: đối thủ dẫn ≥ ⌈x⌉+1 bàn trước HT; chấp góc – đối thủ hơn đội mình ≥ 3 góc hết H1 (được chấp +x góc: ≥ ⌈x⌉+3). (3) BẰNG CHỨNG TỪ MẪU 10 TRẬN (mục 1): trận mẫu 'chết rõ' = kèo gốc thua cách mốc ≥ 1 đơn vị (Tài/Xỉu: tổng ≤ L−1 hoặc ≥ L+1, mẫu cả hai đội; chấp bàn: hiệu số + mốc ≤ −1; chấp góc: ≤ −2, mẫu đội mình chọn); trong các trận đó đếm cửa gỡ khác thị trường ăn bao nhiêu ở mốc hiện tại của dòng đó. (4) KÈO GỠ: chỉ xét cửa hợp lô-gíc với kịch bản – Xỉu bàn chết: Tài góc FT; Tài bàn chết: Xỉu góc FT; Xỉu góc FT chết: Tài bàn; Tài góc FT chết: Xỉu bàn; Xỉu góc H1 chết: Tài góc FT; Tài góc H1 chết: Xỉu góc FT; chấp bàn chết: đội mình chấp góc (bị dẫn phải dâng ép), Tài bàn, Tài góc FT; chấp góc chết: đối thủ chấp bàn, Tài góc FT. Cửa đạt ≥ 3 trận chết rõ và ≥ 60% thì chọn cửa có tỉ lệ cao nhất (bằng nhau thì nhiều trận hơn), ghi '(mốc live gần <mốc dòng>)'; không cửa nào đạt thì gỡ MẶC ĐỊNH bằng cửa ngược cùng thị trường live (Xỉu bàn → Tài bàn live, Tài bàn → Xỉu bàn live, Xỉu/Tài góc → Tài/Xỉu góc live, góc H1 → góc H1 live, thẻ → thẻ live; chấp bàn → Tài bàn live; chấp góc → Tài góc live), ghi '(mẫu mỏng)' khi dưới 3 trận chết rõ, '(mặc định)' khi đủ trận mà không cửa nào đạt. (5) CÁCH ĐI RUNG: kích hoạt trước mốc phút → vào kèo gỡ ở mốc live gần mốc ghi nhất có giá ≥ 1,80 (giá thấp hơn → bỏ gỡ), tiền gỡ ½ kèo gốc, không vượt kèo gốc (gỡ một phần, không gấp thếp); chưa kích hoạt đến mốc phút → giữ kèo gốc, không gỡ. (6) GHI SHEET (gọn, không nguồn – mục 32): đầu phần ghi chú ô kết luận: '⚡ KÈO CHẾT SỚM (mục 34h): đã vào <cửa gốc>; chết sớm khi <điều kiện> • mẫu chết rõ <k>/<n>: <cửa gỡ> <ăn>/<số trận> (tối đa 2 cửa) • gỡ: <kèo gỡ>, giá ≥ 1,80, tiền ½ kèo gốc (≤ kèo gốc) • live: <điều kiện> → vào gỡ; đến <mốc phút> chưa xảy ra → giữ, không gỡ'; ô vượt giới hạn thì bỏ phần bằng chứng mẫu trước, giữ kèo gỡ và cách đi; dòng 'Đã kiểm quy chuẩn' có '34h' (áp hoặc không áp kèm lý do) ở mọi dòng kèo lượt chốt; tin báo Nam ở lượt chốt nêu từng dòng 'KÈO CHẾT SỚM 34h'. (7) CHỈ GHI CHÚ + KÈO GỠ: không đổi tier, Ưu tiên, TOP (cổng C09.5 giữ nguyên); kiểm lại 09–14/12 (43 ca kích hoạt, số liệu hết H1, mốc live ước tính): kèo gốc thua 38/43 – điều kiện bắt đúng kèo chết; kèo gỡ ăn 19/43 – CHƯA thấy lợi thế nên tiền gỡ chỉ ½ kèo gốc; theo dõi RR kèo gỡ 20–30 lần áp rồi báo Nam đề xuất (mục 0(k)). (8) CỔNG (rules/noi_dung.loi_34h, khuon/chot.py, từ ngày 15/12): lượt chốt thiếu bước 34h hoặc hồ sơ ở dòng kèo (C34.4), điều kiện áp sai (C34.5), áp mà kết luận thiếu kịch bản/kèo gỡ/cách đi live hoặc ghi kèo chết sớm ở kèo không đủ điều kiện (C34.6) → dừng lượt.

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '34' • engine.gia_dinh_no_som (trong rank, chỉ lượt chốt, dòng chấp góc; không đổi tier/Ưu tiên/TOP); trinh_bay ns34; cổng C34 noi_dung.loi_34 + chot.py; chot.py in giả định + kèo gỡ live cho tin báo; 34(h): engine.keo_chet_som (mọi kèo A/B lượt chốt, NS34H_GO kèo gỡ theo kịch bản), trinh_bay/chay ns34h, cổng C34.4–C34.6 noi_dung.loi_34h, gon.rut_gon_ay bỏ bằng chứng mẫu 34h, chot.py in KÈO CHẾT SỚM 34h

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mục 34 – lượt chốt: chấp góc A/B đội đi chấp góc, chấp bàn ≤ ½ → giả định nổ sớm + kèo gỡ live, không đổi tier; cổng C34 (Levante/Newcastle 12/12)
- ✔ ĐẠT — Mục 34(h) – lượt chốt: mọi kèo A/B có giá → kịch bản chết sớm + kèo gỡ đi rung (theo mẫu hoặc mặc định), không đổi tier; cổng C34.4–C34.6 (Nam 14/12)

### Mục 35 — ✔ khớp (mã ad722a2e9e19)
**A1:**

35. KÈO ĐỔI TIER A/B LÚC CHỐT T−20 – ĐÁNH GIÁ TRONG RR NGÀY VÀ RR TUẦN (Nam 13/12, mọi tab kèo, áp cho mọi RR ngày và RR tuần từ 13/12; các ngày đã chốt có hồ sơ từ 11/12 (đã nối Anti) được tính bù). Người dùng thường nhận phân tích chốt 20 phút trước giờ đá rồi mới vào kèo, nên kèo đổi tier ở lượt chốt là kèo quyết định vào hay bỏ. (a) KÈO ĐỔI TIER A/B: cùng trận, cùng thị trường, tier ở lần phân tích cuối trước lượt chốt khác tier ở lượt chốt T−20 và ít nhất một phía là A hoặc B: lên (C/C+ → B, C/C+ → A), xuống (B → C/C+, A → C/C+), đổi trong nhóm vào (A → B, B → A); đổi giữa C và C+ không tính. Kèo đổi cửa hoặc mốc ở lượt chốt vẫn tính, ghi cửa trước. Lượt chốt (khuon/chot.py) lưu ảnh tier phân tích trước vào hồ sơ dòng (truoc_chot; chốt lại thì giữ ảnh lần phân tích trước) và ghi ô cột BM (Champions League: BJ) của dòng kèo dạng 'C → B' (đổi cửa thì thêm ' • trước: <cửa> @<giá>'), không đổi tier thì để trống; ngày cũ chưa có trường này thì bộ máy dựng lại từ các bản hồ sơ đã lưu (results/ho_so) và lượt chấm ghi bù ô BM. (b) RR NGÀY: khung A5 có khối 7 'KÈO ĐỔI TIER A/B LÚC CHỐT T−20 (mục 35)' ngay dưới BẢNG RR THEO NHÓM: hai dòng tổng 'Lên A/B lúc chốt (vào)' và 'Hạ khỏi A/B lúc chốt (bỏ) • RR nếu vào' (thắng, thua, hoàn, chờ, đã chốt, RR theo tier mục 17, ROI), rồi từng kèo: trận, cửa, odds, tier trước → chốt, kết quả, RR theo tier (vốn theo tier chốt, mục 17), đánh giá, thực tế. Đánh giá nên vào hay nên bỏ: tier chốt A/B mà thắng = 'Vào đúng – thắng', thua = 'Vào sai – thua'; tier chốt C/C+ mà thắng = 'Bỏ lỡ kèo thắng', thua = 'Bỏ đúng – tránh thua'; hoàn = 'Hoàn'. Báo cáo chấm (khuon/ket_qua.py, rules/doi_tier.py) ghi cùng mục này dưới bảng RR ngày, thêm 'RR do đổi tier' = (vốn theo tier chốt − vốn theo tier phân tích trước) × RR 1R của kèo, vốn theo mục 17 (từ 18/12: A 1,5R, B 1R, C+ 0,5R, C 0,25R; trước 18/12: A/B 1R, C+ ½R, C 0; trận từ 24/12: R đề xuất lúc chốt − R đề xuất lúc phân tích, mục 46). (c) RR TUẦN: rà toàn bộ kèo đổi tier A/B các ngày trong tuần (rules/doi_tier.py tuan): theo ngày; nhóm lên / xuống / A↔B (số kèo, thắng–thua, RR theo tier mục 17, RR do đổi tier); theo thị trường, giải, lý do đổi (giá đi ngược, đội hình chính thức, trọng tài, lệch thị trường, giá/EV lúc chốt); số kèo thắng bị bỏ lỡ do hạ khỏi A/B; độ ổn định (số kèo đổi tier mỗi ngày, số kèo đổi cả cửa/mốc, chiều đổi). Kết luận việc đổi tier ở lượt chốt làm tăng hay giảm RR, có làm bỏ lỡ kèo thắng không. (d) BÀI HỌC CHỜ DUYỆT: dưới 10 kèo đổi tier A/B đã chấm chỉ ghi theo dõi; từ 10 kèo trở lên lập đề xuất (ví dụ kèo lên A/B ở T−20 âm → chỉ vào ½R; kèo bị hạ vẫn thắng nhiều → rà điều kiện hạ) ghi ở báo cáo RR tuần và báo Nam; CHỈ áp sau khi Nam duyệt (mục 0k(2)), khi đó sửa đồng bộ theo mục 0(j). (e) CHỈ GHI VÀ ĐÁNH GIÁ KẾT QUẢ: không đổi tier, Ưu tiên, TOP, ngưỡng hay quy tắc; lượt chấm chỉ ghi kết quả và ô BM (cổng C09.5 giữ nguyên). (f) CỔNG C35: khung A5 của tab thiếu khối 7 (C35.1, rules/cong_chan qua khuon/hien_thi.loi_khung) → dừng lượt phân tích/chốt; bản đọc thiếu cột BM ở lượt chốt thì không ghi ô BM, lượt chấm ghi bù.

**Bộ máy:** Quy trình theo lịch • rules/doi_tier.py (la_doi_ab, dung_lai từ results/ho_so, gan_ket_qua, bang_ngay, ra_soat_tuan, đề xuất chờ duyệt); khuon/chot.py lưu truoc_chot + ô BM (CL BJ); khuon/ket_qua.py mục dưới bảng RR ngày + bù ô BM; khung A5 khối 7 khuon/hien_thi.khoi_35; cổng C35.1 hien_thi.loi_khung

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mục 35(a) – đổi tier có A/B (C→B, B→C, B→A, A→B, C+→A) mới tính; C↔C+ không tính
- ✔ ĐẠT — Mục 35(b) – đánh giá vào/bỏ + RR 1R + RR do đổi tier (vốn A/B 1R, C+ ½R, C 0) và bảng dưới RR ngày
- ✔ ĐẠT — Mục 35(a) – lượt chốt lưu tier phân tích trước, chốt lại giữ ảnh cũ, ô BM "B → C • trước: …"
- ✔ ĐẠT — Mục 35(d) – dưới 10 kèo đã chấm chỉ theo dõi; từ 10 kèo lập đề xuất CHỜ DUYỆT
- ✔ ĐẠT — Mục 35(d) – ĐX1 chạy song song: chỉ báo tier nếu hạ tối đa 1 bậc, không đổi tier
- ✔ ĐẠT — Mục 35(b)(f) – khung A5 có khối 7 đọc cột BM (CL BJ), chèn một lần; thiếu khối → C35.1
- ✔ ĐẠT — Mục 35 – RR theo vốn tier chốt; RR do đổi tier = (vốn chốt − vốn trước) × RR 1R, vốn mục 17 từ 18/12

### Mục 36 — ✔ khớp (mã bf64898e34e8)
**A1:**

36. THEO DÕI ĐANG THỬ – SHADOW, NHÃN BIẾN ĐỘNG GIÁ, LÝ DO ĐỔI TIER (Nam duyệt 15/12, mọi tab kèo, chạy song song 15/12–28/12/2026, 29/12 báo Nam kết quả; ý 'nhãn biến số thường / rủi ro gãy kèo' để sau khi có số liệu). CHỈ GHI NHẬN: không đổi tier, Ưu tiên, TOP, ngưỡng, trọng số hay quy tắc (cổng C09.5 giữ nguyên); mọi chữ Nam nhìn thấy (tin báo, ghi chú ô, báo cáo) phải có chữ 'ĐANG THỬ'. Bộ máy: rules/thu_36.py. (a) SHADOW (phân tích trước trận và lượt chốt T−20): kèo có giá thuộc chấp bàn, Tài/Xỉu bàn, góc FT, góc H1, chấp góc (thẻ khóa A/B theo mục 5 nên không xét), tier công thức mục 8 đạt A hoặc B nhưng tier cuối là C+ hoặc C chỉ vì 1–2 bước hạ BIÊN, EV ước tính còn ≥ 2%, không bất thường (mục 16). Bước hạ biên: cờ lối đá 28 / 30(c), xu hướng 5 trận 14(8b), đội khách chấp 20(d), phong độ ngắn 14(8), lệch thị trường 8–10 điểm (mục 8; > 10 điểm là cứng). Hạ vì giá đi ngược 14(1), đội hình 27, tin lực lượng 7, mục 23(c), thiếu nguồn 0(l), mẫu < 8 trận, chờ giá thì không phải Shadow. Kèo Shadow lưu hồ sơ dòng (trường 'shadow'), ghi vào ghi chú ô C1 của tab (phần 'Theo dõi ĐANG THỬ', không gõ vào cột A–Z hay AW–AY), KHÔNG vào danh sách A/B, KHÔNG có R; tin báo phân tích và tin chốt T−20 tách 'Kèo chính (A/B)' và một dòng 'Shadow theo dõi (ĐANG THỬ)' để Nam tự quyết vào tiền lẻ hay quan sát (khuon/chay.py, khuon/chot.py in dòng 'SHADOW 36'). (b) NHÃN BIẾN ĐỘNG GIÁ (CHỈ lượt chốt T−20): so giá cửa chọn với phân tích trước – giá đổi ≥ 0,05, mốc đổi ≥ ¼ hoặc đổi cửa là 'giá động'; giá động kèm tin cấu trúc (đội hình chính thức phản bác/ủng hộ, tin lực lượng chấn thương/treo giò/vắng, trọng tài) = 'có lô-gíc', không kèm tin = 'nhiễu' (có thể là tiền lớn nên chỉ ghi nhận, KHÔNG dùng để chặn hay bù việc hạ bậc); giá không động = 'ổn định'. Lưu hồ sơ dòng (trường 'nhan_gia'), in dòng 'NHÃN GIÁ 36' và ghi chú C1. (c) LÝ DO ĐỔI TIER (CHỈ lượt chốt T−20): mọi kèo có tier lúc chốt khác tier phân tích trước lưu trường 'ly_do_doi_tier' trong hồ sơ ngày: '<tier cũ> → <tier mới>: <công thức mục 8 lúc chốt nếu đổi> ; <từng bước hạ> ; <nhãn giá> ; <đổi cửa/mốc>', in dòng 'LÝ DO ĐỔI TIER 36', ghi chú C1 và bảng đổi tier mục 35 (rules/doi_tier.py). (d) BÁO CÁO: lượt chấm (khuon/ket_qua.py) in báo cáo ngày; cuối đợt chạy 'python3 -B rules/thu_36.py 2026-12-15 2026-12-28': Shadow (thắng–thua, RR nếu vào 1R), kèo bị hạ khỏi A/B lúc chốt nhưng vẫn về theo nhóm lý do, kết quả theo nhãn giá. Kiểm lại hồ sơ 03–16/12 trước khi áp: 39 kèo Shadow/734 dòng, 17 kèo đã chấm 6 thắng – 11 thua, −5,06R nếu vào 1R – vì vậy Shadow KHÔNG có R mặc định. Đề xuất chỉ lập khi mỗi nhóm có ≥ 10 kèo đã chấm và CHỜ NAM DUYỆT (mục 0k(2)). (e) Tên vai trò chuẩn trong tài liệu, tin báo và biên bản: 01 (Đầu não, chat chính), 02 (Rà soát), 03 (Ghi Sheet bằng script khóa), Anti (thu dữ liệu), Codex (chạy bộ máy).

**Bộ máy:** Quy trình theo lịch • rules/thu_36.py (shadow, nhan_gia, ly_do_doi, dong_ghi_chu, bao_cao; ĐANG THỬ 15–28/12, chỉ ghi nhận); khuon/chay.py + khuon/chot.py gắn hồ sơ dòng và in SHADOW 36 / NHÃN GIÁ 36 / LÝ DO ĐỔI TIER 36; ghi chú ô C1 qua cong_chan.ghi_chu_tier_ke_hoach + khuon/ghi_chu_tier (phần Theo dõi ĐANG THỬ); rules/doi_tier.py ly_do_36; khuon/ket_qua.py báo cáo ngày

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mục 36(a) – SHADOW: công thức A/B, hạ còn C+/C chỉ vì 1–2 bước biên, EV ≥ 2%; bước cứng/thẻ/thiếu nguồn không Shadow; ĐANG THỬ, không R
- ✔ ĐẠT — Mục 36(b)(c) – nhãn giá lúc chốt ổn định/nhiễu/có lô-gíc (chỉ ghi nhận) + lý do đổi tier trong hồ sơ dòng
- ✔ ĐẠT — Mục 36 – phần Theo dõi ĐANG THỬ ghi vào note ô C1 (không ghi giá trị), chạy lại không trùng

### Mục 37 — ✔ khớp (mã 4b514f02a1f9)
**A1:**

37. KIỂM T−20 – KÈO GÓC THEO XI CHÍNH THỨC VÀ R GỢI Ý (Nam 15/12/2026, mọi tab kèo, CHỈ lượt chốt 20 phút trước giờ đá; phân tích trước trận đo RR theo tier mục 17, không áp mục này; căn cứ review RR 23/11–14/12). (a) KÈO GÓC (góc FT, góc H1, chấp góc FT): khi đã có XI chính thức đủ 11 người, so với đội hình mô phỏng lúc phân tích (mục 27); đội nào khớp DƯỚI 80% (≤ 8/11) VÀ vắng từ 2 chủ lực hàng công trở lên HOẶC vắng chủ lực chạy cánh (chủ lực = trụ cột mục 27(a); hàng công = tiền đạo theo FotMob hoặc thường đá tuyến tấn công; cánh = thường đá tuyến tấn công lệch biên) → mọi kèo góc của trận về tier C ngay, ghi bước '37(a)' kèm tên người vắng; vắng 1 chủ lực hàng công hoặc chủ lực cánh mà XI khớp TỪ 80% trở lên (và các trường hợp lệch còn lại: khớp < 80% chỉ vắng 1 tiền đạo giữa, hoặc khớp < 80% không vắng chủ lực hàng công) → CHƯA về C, giữ tier và gắn cờ 'ĐÁNH GIÁ SÂU' (Nam 15/12 18:13) – lượt chốt phải đánh giá chi tiết (vai trò người vắng, người thay, hướng tấn công cánh, góc của đội khi thiếu người này) rồi mới giữ hoặc hạ, tin báo chốt nêu rõ RIÊNG CHẤP GÓC FT (Nam 22/12/2026, "/#", mọi tab, trận đá từ 23/12): chỉ cần MỘT đội có XI chính thức khớp mô phỏng DƯỚI 80% (≤ 8/11) → về tier C ngay, KHÔNG xét vắng ai; góc FT, góc H1 giữ điều kiện vắng người như trên; kèo bàn, thẻ không áp mục này. Căn cứ đo so với XI MÔ PHỎNG 05–21/12 (Claude và Codex tính độc lập): chấp góc A/B có đội khớp < 80% thua 9/9 (−9R), từ 80% trở lên 3 thắng 1 thua; chấp bàn A/B khớp < 80% thắng 15 thua 2 nên không siết kèo bàn; mẫu nhỏ, xem lại ở RR tuần (số cũ −1,84R/14 và +6,16R/7 so với XI DỰ KIẾN, không dùng nữa). CÁCH TÍNH % KHỚP: số người trùng chia 11; người đá chính viết tên khác (tên gọi tắt, sai chính tả, cùng họ) được ghép với đội hình mô phỏng, người không trùng ai hoặc không có trong mẫu tính là lệch, không bỏ trống. Chưa có XI chính thức đủ 11 người hoặc không có đội hình mô phỏng → không áp. (b) R GỢI Ý (chỉ trận trước 24/12/2026; từ 24/12 thay bằng R ĐỀ XUẤT mục 46, bỏ các mức cộng trừ và trần 2R/kèo, 2,5R/trận): lượt chốt ghi cho từng kèo tier A/B/C+ có giá một số R gợi ý (lẻ được) để Nam tham khảo; Nam tự quyết số R vào. Gốc A/B 1R, C+ 0,5R, C không vào; +0,3 tier A; +0,3 Ưu tiên 1 (TOP không cộng); +0,2 chấp bàn hoặc Tài bàn (ổn định tốt 3 tuần); −0,5 chấp góc FT, Xỉu góc FT, Tài góc H1, thẻ (ổn định xấu 3 tuần); −0,5 chấp góc có cờ mục 30(c) phản bác; giữ trong 0–2R/kèo, mỗi trận tối đa 2,5R (cắt từ kèo tier thấp, không Ưu tiên, EV thấp trước). Không đổi tier, Ưu tiên, TOP; tin báo chốt nêu từng dòng 'R GỢI Ý 37' và 'KIỂM T−20 37(a)' của chot.py. Từ 19/12 (Nam 19/12, "/#") số R gợi ý = vốn tính RR ngày/tuần của kèo theo bản chốt (mục 17) và được ghi trong kết luận AY 'R gợi ý <x>R'. Mức cộng/trừ xem lại ở mỗi buổi RR tuần; đổi mức phải qua Nam duyệt. (c) BỘ MÁY: rules/engine.py (_grade bước 37(a), r_goi_y trong rank), khuon/gon.xi_chot, lineup.team_report (vị trí cầu thủ), khuon/chay.py lưu xi_chot/r37 vào hồ sơ dòng, khuon/chot.py in tin báo; ca kiểm mục 37.

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '37(a)' • engine._grade bước 37(a) (chỉ lượt chốt, kèo góc, XI chính thức < 80% + vắng tấn công → C; chấp góc FT từ 23/12: < 80% → C, engine.ap37_chc); engine.r_goi_y trong rank (37b, chỉ ghi chú R gợi ý); khuon/gon.xi_chot; lineup.team_report pos; khuon/chay.py hồ sơ xi_chot/r37; khuon/chot.py in KIỂM T−20 37(a) + R GỢI Ý 37

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mục 37(b) – lượt chốt: R gợi ý theo tier, Ưu tiên 1, nhóm ổn định tốt/xấu, 30(c) phản bác; trần 2R/kèo, 2,5R/trận; phân tích trước trận không có
- ✔ ĐẠT — Mục 37(b) (Nam 19/12) – R gợi ý là vốn tính RR ngày/tuần của kèo; ghi trong kết luận AY lúc chốt
- ✔ ĐẠT — Mục 37(a) (Nam 22/12) – chấp góc FT trận từ 23/12: một đội XI khớp < 80% → C, không xét vắng ai; góc FT/H1, kèo bàn, trận trước đó và lượt phân tích không đổi
- ✔ ĐẠT — Mục 37(a) (Nam 22/12) – % khớp XI vẫn tính được khi có người đá chính viết tên khác hoặc không có trong mẫu (Betis 22/12)
- ✔ ĐẠT — Mục 37(a) – lượt chốt: kèo góc, XI chính thức khớp < 80% và vắng ≥ 2 chủ lực hàng công hoặc chủ lực cánh → C; vắng 1 chủ lực khi khớp ≥ 80% (hoặc các trường hợp còn lại) → không hạ, đánh giá sâu; phân tích trước trận và kèo bàn không áp

### Mục 38 — ✔ khớp (mã 8c6a642d8f42)
**A1:**

38. HIỂN THỊ THAY ĐỔI LÚC CHỐT T−20 VÀ RR HAI DÒNG MỖI NHÓM (Nam 18/12/2026, "/#", mọi tab kèo, mọi ngày từ nay; Nam duyệt bản thử J1 16/12 trên Sheet TEST). Lượt chốt T−20 đổi tier, cửa/mốc, odds, TOP khung giờ hoặc Ưu tiên thì khung A5 phải cho Nam thấy ngay cái cũ và cái mới. (a) ẢNH TRƯỚC CHỐT: lượt chốt (khuon/chot.py) ghi ô cột BN (Champions League: BK) của từng dòng kèo có thay đổi dạng '<tier>|<cửa như cột AS>|<odds>|<nhãn TOP>|<Ưu tiên n>' (trận từ 24/12 thêm '|<R đề xuất>', mục 46; cột R đề xuất hiện 'cũ → mới') lấy từ bản đọc Sheet trước chốt; dòng không đổi để trống; chốt lại thì giữ ảnh lần chốt đầu. Lượt chấm (khuon/ket_qua.py) chấm thêm kèo lúc phân tích trước trận (cửa, mốc, odds, tier, Ưu tiên, TOP trước chốt); lượt chốt đổi cửa/mốc thì ghi kết quả cửa trước chốt vào ô cột BO (Champions League: BL). (b) NHẬN ĐỊNH & TIER: cột Tier của kèo đổi tier ghi '<tier cũ> → <tier mới>' (ví dụ 'C → B') và tô màu theo tier mới; cột TOP khung giờ và Ưu tiên theo bản chốt – kèo mất TOP/Ưu tiên thì để trống, kèo khác nhận thì hiện ở kèo đó. (c) ★ KÈO ƯU TIÊN MỖI KHUNG GIỜ (TOP 1 – TOP 2) và 2 KÈO / HƯỚNG ƯU TIÊN MỖI TRẬN: mỗi suất TOP/Ưu tiên chuyển sang kèo khác ở lượt chốt ghi ngay trong ô 'trước → sau': Trận 'A → B', Cửa / hướng '+0,5 FT → -0,5 góc FT', Odds '1,9 → 1,8', Tier 'B → B'; ô không đổi ghi như cũ; kết quả và thực tế theo kèo đang giữ suất. Không có kèo nào nhận suất thì giữ nguyên dòng kèo lúc đầu (khung, trận, cửa, odds lúc phân tích), cột Tier ghi '<tier cũ> → <tier chốt của chính kèo đó>' (ví dụ 'B → C'), kết quả theo cửa lúc phân tích; nếu kèo đó bị hạ khỏi A/B lúc chốt (ví dụ 'B → C', 'A → C+') thì để TRỐNG ô TOP ở khối ★ TOP và để trống ô TOP khung giờ, Ưu tiên ở khối 2 KÈO / HƯỚNG ƯU TIÊN (Nam 19/12/2026, "/#": chỉ kèo A/B lúc chốt, kể cả kèo từ C lên B trở lên, mới mang nhãn TOP 1/2 và Ưu tiên); kèo còn A/B giữ nhãn. Cổng C38.5 chặn khung còn ghi nhãn TOP/Ưu tiên cho kèo đã hạ khỏi A/B. Ô Tier ở khối ★ TOP và khối 2 KÈO ƯU TIÊN tô màu theo tier mới (ví dụ 'B → C' tô màu C; cổng C38.6). (d) KẾT QUẢ CÁC TRẬN • RR: theo bản chốt T−20. (e) BẢNG RR THEO NHÓM và RR TUẦN: mỗi nhóm hai dòng liền nhau – '<nhóm>' tính theo phân tích trước trận (tier, cửa, odds, TOP, Ưu tiên trước chốt; vốn theo tier trước chốt mục 17) và '<nhóm>, 20p trước trận' tính theo bản chốt T−20 – cho ★ TOP khung giờ (trừ thẻ), 2 kèo ưu tiên/trận (trừ thẻ), Tier A, Tier B, Tier C+, Tier C (trừ thẻ), toàn bộ kèo có odds (trừ thẻ) và KÈO THẺ • RR RIÊNG (mục 29); RR ngày của khuon/ket_qua.py (RÀ SOÁT RR SAU TRẬN) và bảng RR tuần cũng tách hai dòng mỗi nhóm (rules/doi_chot.ghep_nhom, hồ sơ ket_qua_<dd-mm>.json nhom_hien). Khối 7 mục 35 giữ nguyên. (f) CHỈ HIỂN THỊ VÀ ĐO: không đổi cách xếp tier, Ưu tiên, TOP hay ngưỡng (cổng C09.5 giữ nguyên). Bộ máy: rules/doi_chot.py (khung A5 qua khuon/hien_thi, ô BN qua khuon/chot.py, ô BO và nhóm RR qua khuon/ket_qua.py, màu tier). (g) CỔNG C38 (khuon/hien_thi.loi_khung): khung A5 chưa có cột Tier 'cũ → mới' hoặc khối TOP/Ưu tiên chưa đọc ảnh trước chốt (C38.2), bảng RR chưa tách dòng ', 20p trước trận' (C38.3), quy tắc màu tier còn so khớp tuyệt đối (C38.4) → dừng lượt.

**Bộ máy:** Khuôn ghi sheet • rules/doi_chot.py: them_doi_chot (khung A5 qua khuon/hien_thi.a5_chuan / ke_hoach_j1: cột Tier cũ → mới, khối TOP/Ưu tiên trước → sau, RR 2 dòng/nhóm), ke_hoach_bn (ô BN/CL BK qua khuon/chot.py), keo_truoc_chot + ghep_nhom (khuon/ket_qua.py: ô BO/CL BL, RR ngày/tuần 2 dòng), ke_hoach_mau_tier (màu tier); bo_suat_ha_tier + khóa kG (Nam 19/12: giữ dòng, trống nhãn TOP/Ưu tiên của kèo hạ khỏi A/B, C38.5), ke_hoach_mau_tier_top (màu tier cột F khối TOP, C38.6); cổng C38 trong hien_thi.loi_khung

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mục 38 – khung A5: Tier "cũ → mới", khối TOP/Ưu tiên đọc ảnh trước chốt, RR 2 dòng/nhóm (8 nhóm), CL lệch cột, chạy lại không đổi
- ✔ ĐẠT — C38.3 – khung A5 chưa tách dòng ", 20p trước trận" bị cổng chặn
- ✔ ĐẠT — Mục 38(a) – lượt chốt ghi ô BN ảnh trước chốt khi đổi tier/cửa/odds/TOP/Ưu tiên; không đổi để trống; chốt lại giữ ảnh đầu; ô chưa đọc báo thiếu
- ✔ ĐẠT — Mục 38(a)(e) – lượt chấm chấm kèo lúc phân tích (cửa/odds/tier trước chốt), RR ngày 2 dòng/nhóm theo vốn tier từng bản
- ✔ ĐẠT — C38.4 – màu tier tô theo tier sau mũi tên
- ✔ ĐẠT — C38.5 (Nam 19/12) – khối TOP/Ưu tiên giữ dòng kèo hạ khỏi A/B lúc chốt (Tier B → C) nhưng để trống nhãn TOP/Ưu tiên; khung cũ tự sửa, cổng chặn

### Mục 39 — ✔ khớp (mã eb7352d58033)
**A1:**

39. KÈO MỞ RỘNG – BTTS, GÓC TỔNG TỪNG ĐỘI, CHẤP BÀN H1, TÀI/XỈU BÀN H1 (Nam 21/12/2026, "/#", mọi tab kèo, mọi trận đá từ ngày 21/12/2026 giờ VN; kèo mới hoàn toàn theo mục 0(h)). (a) MÃ VÀ CÁCH GHI: btts = BTTS FT – cửa 1 'BTTS Có' (cả hai đội ghi bàn trong 90 phút), cửa 2 'BTTS Không'; bộ máy quy về Tài/Xỉu 0,5 trên biến 0/1 (Có = Tài). tgn / tgk = tổng góc FT của riêng đội nhà / đội khách – cửa 1 Tài, cửa 2 Xỉu, ghi 'Tài 5,5 góc <đội>'. hc_h1 = chấp bàn châu Á hiệp 1 (mốc theo đội nhà, cửa 1 đội nhà, cửa 2 đội khách, ghi '<đội> -0,25 H1'). tot_h1 = Tài/Xỉu bàn hiệp 1 (ghi 'Tài 1,25 bàn H1'). Mỗi trận có MỘT KHỐI 5 DÒNG LIỀN NHAU RIÊNG (btts, tgn, tgk, hc_h1, tot_h1) trong vùng kèo chính (mục 17), không xen vào khối kèo đang có; cột thị trường ghi 'BTTS FT', 'Góc đội nhà FT', 'Góc đội khách FT', 'Chấp bàn H1', 'Tài/Xỉu bàn H1'. Trận đã phân tích trước khi có mục này được bổ sung khối ở lượt phân tích lại/chốt kế tiếp. (b) MÔ HÌNH (theo cách mục 19): BTTS = P(nhà ghi ≥ 1) × P(khách ghi ≥ 1) từ bàn kỳ vọng FT của mô hình mục 19 (Poisson độc lập). H1 = bàn kỳ vọng FT từng đội × tỷ lệ bàn H1/FT của hai mẫu (dưới 8 trận có tỷ số H1 thì 0,44; kẹp 0,35–0,55), Poisson độc lập → ma trận tỷ số H1 cho chấp bàn H1 và Tài/Xỉu bàn H1. Góc đội = (góc đội đó được hưởng + góc đối thủ để đối phương hưởng)/2, có tách sân (mục 20), co 50% về mốc nhà cái, nhị thức âm phương sai 1,3 × trung bình; trọng số mục 8 như góc FT (10/30/60). BTTS và H1 dùng trọng số chung 40/30/30. Mẫu mục 8(a) = kết quả của chính kèo trên 15 trận mỗi đội: BTTS từng trận; góc đội nhà = góc được hưởng ở mẫu đội nhà và góc để đối thủ hưởng ở mẫu đội khách (góc đội khách ngược lại); tỷ số H1 từng trận. Công thức tier A–B–C+–C, lệch thị trường > 8 điểm → tối đa C+, C+ cần ≥ 8 trận: giữ nguyên mục 8, 18b. (c) MỤC CHUNG VÀ RIÊNG: áp đủ phần chung mục 0(h)(1) – 6, 7, 8, 15, 16, 14(8b), 23, 27, 31, 9. Mục 15 thêm: mỗi đội ≥ 8 trận có góc (kèo góc đội) hoặc có tỷ số H1 (kèo H1), thiếu → C, không vào. Chấp bàn H1 áp thêm 14(8) và cờ xoay tua 23(b) như chấp bàn FT; mục 27 xét cửa BTTS Có / Tài bàn H1 như Tài bàn (đội hình yếu phòng ngự ủng hộ, yếu tấn công phản bác), chấp bàn H1 như chấp bàn FT. Mục 14(1), 16(b)(g), 20(d), 28, 30, 34, 34(h), 37(a) CHƯA áp cho kèo mở rộng (chưa có số liệu kiểm chứng; bổ sung theo mục 0(k) khi có). Kèo mở rộng được chấm tier, xét Ưu tiên/TOP mục 9 và tính RR chung mục 17 như kèo khác; KHÔNG đổi ngưỡng, trọng số, thứ tự chấm hay mục bắt buộc của kèo đang có (rules/khoa_thi_truong.json, kiểm hồi quy tier kèo cũ). (d) H2H mục 31: BTTS theo tỷ số 90 phút, góc đội theo góc từng đội, chấp và Tài/Xỉu H1 theo tỷ số hiệp 1 của trận đối đầu. (e) GIÁ (mục 6): giá người dùng → Pinnacle lấy bằng máy (khuon/anti_may: BTTS = trận đặc biệt 'Both Teams To Score?', góc đội = tổng góc từng đội của trận con Corners, chấp/Tài Xỉu H1 = kỳ 1 của trận chính; mốc chính) → gói Anti. Anti VẪN tự tìm giá 5 kèo mở rộng trên web ở ít nhất 2 nhà cái khác Pinnacle, ghi vào keo_them của gói; bộ máy ĐỐI CHIẾU CHÉO Anti ↔ Pinnacle máy (cổng C39.2): cùng mốc mà giá lệch > 0,15, khác mốc chính, Anti không tìm được hoặc Pinnacle chưa mở → ghi cảnh báo vào hồ sơ gói và báo Nam một dòng (không chặn); giá phân tích vẫn là Pinnacle máy, Pinnacle chưa mở thì dùng giá Anti. Thiếu giá sau khi đã thử hết → để trống cửa, mốc, giá, chấm theo mốc tham chiếu mô hình (C, chờ giá) và hỏi Nam một lần. (f) CHẤM SAU TRẬN (mục 13): BTTS theo tỷ số 90 phút; chấp và Tài/Xỉu bàn H1 theo tỷ số hiệp 1; góc đội theo góc FT từng đội; RR theo tier mục 17 (bản chốt theo R gợi ý mục 37(b) nếu có), có dòng riêng từng kèo trong bảng RR theo nhóm. (g) BỘ MÁY: rules/keo_mo_rong.py, model.mo_rong_eval, khuon/anti_may.py, khuon/anti.py (keo_them, doi_chieu_39), khuon/chay.py (gia_may, khối dòng riêng), khuon/nap.py (tỷ số H1 từng trận mẫu), khuon/ket_qua.py, rules/h2h.py, rules/engine.py, rules/registry.py (MARKETS, EXTRA); ca kiểm 39 trong rules/kiem_thu.py.

**Bộ máy:** Mô hình xác suất (model.py) • rules/keo_mo_rong.py (mã, số đo từng trận, xu hướng 14(8b), mục 15, chấm sau trận, H2H, chữ cửa) + model.mo_rong_eval (BTTS Poisson, H1 = FT × tỷ lệ bàn H1, góc đội NB co về mốc 10/30/60); khuon/anti_may.pinnacle_giai (BTTS trận đặc biệt, góc đội team_total, chấp/Tài Xỉu H1) + khuon/chay.gia_may; nap.py g1f/g1a; khối 5 dòng riêng trong vùng kèo chính (chay.py dong_keo); ket_qua.so_do; h2h.gia_tri; cổng C39 (noi_dung.loi_39, anti.py C39.2 đối chiếu Anti↔máy)

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mục 39(b) – mô hình kèo mở rộng: BTTS Poisson, góc đội (được hưởng + đối thủ để hưởng)/2, H1 = FT × tỷ lệ bàn H1 của mẫu (0,44 khi < 8 trận), mẫu theo từng trận
- ✔ ĐẠT — Mục 39(c) – kèo mở rộng chấm bằng phần chung (6, 15, 16, 8, 14(8b), 23, 27…); dưới 8 trận có tỷ số H1 → C; chấp H1 áp 14(8)
- ✔ ĐẠT — Mục 39(d)(f) – chấm sau trận BTTS/H1/góc đội đúng số đo; H2H theo góc nhìn đội nhà hiện tại
- ✔ ĐẠT — Mục 39(e) – giá Pinnacle máy gồm BTTS trận đặc biệt + kèo H1; đối chiếu chéo Anti ↔ Pinnacle C39.2 (lệch > 0,15, thiếu một bên); gia_chinh đọc keo_them
- ✔ ĐẠT — Mục 39(a)/0(h)(2) – nhãn 5 thị trường trên Sheet nhận đúng mã, khối 5 kèo ở cuối danh sách mọi giải, mục bắt buộc kèo cũ không đổi
- ✔ ĐẠT — Tương thích (Nam 21/12) – mẫu cũ không có chỉ số theo hiệp, mẫu mới, mẫu trộn/ESPN None: v1 giữ nguyên kết quả, v2 không lỗi, thiếu số thì lùi về công thức cũ
- ✔ ĐẠT — Mục 39(e) – cột AX kèo mở rộng giá Pinnacle máy ghi "Giá lúc <giờ VN>", không ghi nhầm "Giá người dùng gửi" (lỗi PL 22/12 AX650–654)

### Mục 40 — ✔ khớp (mã 742105737ac5)
**A1:**

40. ĐIỀU CHỈNH THEO REVIEW RR 4 TUẦN 23/11–21/12 (Nam duyệt 21/12/2026 09:15, mọi tab kèo, áp cho trận đá từ 22/12/2026 giờ VN; trận trước đó giữ quy tắc cũ; căn cứ báo cáo danh_gia_a1_4tuan). (a) XỈU GÓC FT TỐI ĐA C (không vào): 4 tuần Xỉu góc FT 124 kèo −13,2R (âm 3/4 tuần); áp sau cùng trong lượt chấm, không bước nào nâng lại; Tài góc FT giữ nguyên; kèo góc đội mục 39 chưa áp. (b) XỈU THẺ TỐI ĐA C (không vào): Xỉu thẻ 61 kèo −13,6R, âm cả trước và sau lọc T1; Tài thẻ giữ lọc T1 + khóa A/B T3 mục 5. (c) KÈO THIẾU GIÁ – BỎ: kèo vẫn thiếu giá sau khi đã tìm hết chuỗi nguồn (giá Nam gửi → Pinnacle máy → gói Anti) thì BỎ kèo: để trống cửa/mốc/giá, tier C, ghi 'Mục 40(c): thiếu giá … BỎ kèo', không vào, không tính RR, KHÔNG gom hỏi Nam (đặc biệt kèo thẻ); thay quy định hỏi Nam một lần ở mục 6/39(e) và QUY_TRINH bước 3. Nam tự gửi giá thì vẫn phân tích lại ngay theo mục 6. (d) BỎ NHÃN TOP: không còn '★ TOP 1/2 khung hh:mm'; Ưu tiên 1/2 mỗi trận (mục 9) giữ nguyên; tin báo chốt vẫn xếp thứ tự ưu tiên chung mọi kèo B trở lên của khung (hướng dẫn Project mục 12). Lý do: 4 tuần TOP 47 kèo +0,6R (ROI +1,3%) không hơn A/B thường (ROI +15%). Các chỗ khác trong A1 nhắc TOP (mục 9, 10, 13, 17, 23(b), 26, 38) chỉ còn áp cho trận trước 22/12; khối ★ TOP ở khung A5 và nhóm RR '★ TOP khung giờ' không còn kèo mới (hiện 'Chưa có kèo TOP') cho tới khi bộ máy dựng khung mới gỡ khối. Mục 23(b) cửa xoay tua chỉ còn ghi chú. (e) BỘ MÁY: rules/engine.py (ap40, NGAY_40, bước '40' trong grade, rank không gán TOP); ca kiểm 40 trong rules/kiem_thu.py.

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '40' • engine.ap40 + grade bước 40 (Xỉu góc FT, Xỉu thẻ tối đa C; thiếu giá → BỎ) + rank không gán TOP từ 22/12; ca kiểm 40

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mục 40(a) – Xỉu góc FT trận từ 22/12 tối đa C (trận trước 22/12 giữ tier cũ); Tài góc FT không đổi
- ✔ ĐẠT — Mục 40(b) – Xỉu thẻ đạt lọc T1 (C+) trận từ 22/12 → C; trận trước 22/12 giữ C+
- ✔ ĐẠT — Mục 40(c) – kèo thiếu giá trận từ 22/12: tier C, ghi BỎ kèo (không vào, không hỏi giá)
- ✔ ĐẠT — Mục 40(d) – bỏ nhãn TOP trận từ 22/12: vẫn xếp Ưu tiên 1/2, không gán ★ TOP; trận trước 22/12 giữ TOP

### Mục 41 — ✔ khớp (mã 1ed387f05788)
**A1:**

41. NÂNG CẤP KÈO MỞ RỘNG THEO BACKTEST (Nam duyệt 21/12/2026 15:00–15:09, mọi tab kèo, trận đá từ 22/12/2026 giờ VN; căn cứ backtest 252 trận 23/11–21/12 sáu giải + giá thật Pinnacle 78 trận 12–21/12, thư mục danh_gia_a1_4tuan/backtest_5keo). Sửa mục 39(b) như sau, phần còn lại của mục 39 giữ nguyên. (a) BTTS: mô hình giữ Poisson độc lập; trọng số mục 8 đổi 40/30/30 → 60/20/20 (mô hình/mẫu/thị trường) – Brier toàn tập giảm có ý nghĩa. (b) GÓC ĐỘI KHÁCH (tgk): KHÔNG co kỳ vọng về mốc nhà cái, nhị thức âm phương sai 1,3 × trung bình, trọng số 60/20/20 – giá thật T−20 +9,1R/37 kèo, Brier giảm. Góc đội nhà (tgn) GIỮ co 50% và 10/30/60 (bản mới −3,7R/37 kèo). (c) CHẤP BÀN H1: giữ mô hình và trọng số 40/30/30 (32 cấu hình – λ H1 trực tiếp từ xG/bàn H1, tỷ lệ H1 riêng, Dixon–Coles – không cải thiện RR); kèo chỉ lên B/A khi EV ≥ 8%, dưới 8% tối đa C+ (EV ≥ 5%: 25 kèo −3,7R; EV ≥ 8%: 15 kèo −1,1R). (d) TÀI/XỈU BÀN H1: giữ tỷ lệ bàn H1 chung (tỷ lệ riêng từng đội Brier tốt hơn nhưng giá thật +8,9R so với +10,4R) – theo dõi, backtest lại 04/01/2027 cùng góc đội nhà. (e) DỮ LIỆU: mẫu mỗi trận có thêm chỉ số FotMob theo hiệp (góc H1 từng đội, xG/npxG H1 và FT, xG bóng chết, sút trúng, cơ hội lớn, chạm vòng cấm, số quả tạt, tỷ lệ tấn công cánh, phút ghi/thủng bàn, phạt đền); thiếu số → để trống, không thay bằng 0; mẫu cũ/ESPN thiếu trường vẫn chấm đúng như trước. (f) BỘ MÁY: model.mo_rong_eval (ban='41' mặc định, W41; 'v1' bản trước mục 41 chỉ để đối chiếu), rules/engine.py bước '41', khuon/nap.chi_so_them; ca kiểm 41 + ca tương thích 39 trong rules/kiem_thu.py.

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '41' • model.mo_rong_eval ban='41' (BTTS, góc đội khách 60/20/20 không co) + engine bước 41 (chấp bàn H1 EV ≥ 8% mới lên B) + nap.chi_so_them; ca kiểm 41

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mục 41(a)(b) – BTTS và góc đội khách trọng số 60/20/20, góc khách không co về mốc; góc đội nhà, chấp/Tài Xỉu H1 giữ mô hình cũ
- ✔ ĐẠT — Mục 41(c) – chấp bàn H1 EV < 8% không lên B (tối đa C+), trận trước 22/12 giữ quy tắc cũ
- ✔ ĐẠT — Mục 41 – cổng kiểm EV mục 8 nhận trọng số 60/20/20 cho BTTS/góc đội khách (và trọng số cũ cho hồ sơ trước), góc đội nhà vẫn 10/30/60

### Mục 42 — ✔ khớp (mã 7e85db501583)
**A1:**

42. THỬ SONG SONG LA LIGA VÀ CHẤP GÓC FT (Nam duyệt 21/12/2026 15:18, ĐANG THỬ 22/12/2026–03/01/2027, mọi tab có kèo liên quan; căn cứ phản biện bản Codex 21/12). KHÔNG đổi tier, Ưu tiên, R, Sheet hay quy tắc đang áp; không đặt trần C+ theo giải/thị trường/mốc. Bộ máy chỉ tính lại từ hồ sơ engine và kết quả đã chấm: (a) chấp góc FT bỏ RIÊNG bước hạ C+ vì lệch thị trường > 8 điểm (mục 8), giữ mọi bước hạ khác; (b) La Liga – chấp bàn, Tài/Xỉu bàn, góc H1, chấp góc – co xác suất mô hình 25% và 50% về xác suất thị trường bỏ biên rồi tính lại EV, lệch, công thức tier mục 8 (góc FT giữ làm đối chứng), chọn mức co theo Brier/log loss chứ không theo kèo thắng nào còn lại; (c) chấp góc FT đối chiếu chiều với hiệu kỳ vọng góc hai đội do thị trường tổng góc từng đội (mục 39) hàm ý: 'đồng chiều'/'ngược chiều'. Song song, Codex backtest lại 4 tuần 23/11–21/12 bằng hồ sơ engine (số chưa làm tròn), tách nhóm thêm/bớt, bỏ từng giải/tuần. 04/01/2027 báo Nam; chỉ đề xuất áp phần qua được cả backtest lẫn 2 tuần chạy thử. Bộ máy: rules/thu_42.py (bien_the_a, bien_the_b, bien_the_c, bao_cao); ca kiểm 42.

**Bộ máy:** Quy trình theo lịch • rules/thu_42.py (ĐANG THỬ 22/12–03/01: chấp góc bỏ lọc lệch, La Liga co mô hình 25/50%, chấp góc đối chiếu góc từng đội; chỉ tính từ hồ sơ, không đổi tier); ca kiểm 42

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mục 42 – thử song song (ĐANG THỬ): (a) chấp góc bỏ riêng lọc lệch giữ bước hạ khác; (b) La Liga co mô hình 25/50% chỉ hc/tot/h1/chc; (c) chấp góc đối chiếu chiều với thị trường góc từng đội

### Mục 43 — ✔ khớp (mã 25ca34b629ad)
**A1:**

43. CẦU DAO TIER A/B LA LIGA VÀ CHẠY THỬ MÔ HÌNH MỚI (Nam duyệt 22/12/2026 09:39, CHỈ La Liga, trận đá từ 23/12/2026 giờ VN; tab khác không đổi; căn cứ rà soát La Liga 22/12). TỪ MỤC 44 (Nam duyệt 22/12/2026 14:53): phần (a) KHÔNG còn hạ tier ở La Liga; sổ (b) và chạy thử (d) vẫn chạy bằng kết quả bộ cũ chấm song song, phần (a) chỉ có hiệu lực lại khi Nam bảo quay về bộ cũ. Mục đích: giảm lỗ trước, không hứa tăng lãi. (a) CẦU DAO: với từng thị trường chấp bàn, Tài/Xỉu bàn, góc FT, góc H1, chấp góc FT, lấy 30 kèo La Liga gần nhất của chính thị trường đó đã chấm, đá trước ngày của trận đang chấm (mọi tier có giá, bỏ kèo hoàn), so sai số Brier của xác suất ước tính (EV + 1)/odds với sai số của giá nhà cái bỏ biên, cùng cửa đã chọn. Máy kém giá (sai số lớn hơn) hoặc chưa đủ 30 kèo → KHÓA: kèo tier A/B của thị trường đó về tối đa C+, ghi bước '43' kèm số đo; máy không kém giá → tự mở, tier giữ nguyên. Áp sau cùng, sau mục 40 và 41; không bước nào nâng lại; tier C+ và C không đổi. Áp cả phân tích trước trận và lượt chốt T−20. (b) SỔ: results/cau_dao_LL.json, lượt chấm (khuon/ket_qua.py) tự nối kèo vừa chấm; phải commit cùng hồ sơ ngày. Kèo thẻ (mục 5) và kèo mở rộng (mục 39) không thuộc cầu dao. (c) Trạng thái ngày 22/12/2026: khóa chấp bàn, góc FT, góc H1, chấp góc FT; mở Tài/Xỉu bàn. Kiểm lại cả mùa trên kèo bàn: La Liga 36 kèo A/B −10,17R còn 11 kèo −3,09R. Chưa áp giải khác vì ở Bundesliga cầu dao sẽ khóa nhầm kèo đang lãi. (d) CHẠY THỬ (ĐANG THỬ): chỉ ghi nhận, KHÔNG đổi tier, Ưu tiên, R, Sheet. V2 (bàn theo đối thủ, có sút, npxG, tự hiệu chuẩn), G2 (góc theo đối thủ, sân nhà, Elo) và đối chứng Elo từ 150; tham số khóa ngày 22/12/2026, không chỉnh trong thời gian thử. 04/01/2027 báo Nam tiến độ; chỉ kết luận khi có khoảng 125 trận La Liga mới, muốn áp phải Nam duyệt. Bộ máy: rules/cau_dao.py, rules/engine.py (bước 43), rules/thu_43.py; ca kiểm 43.

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '43' • rules/cau_dao.py (trang_thai, cap_nhat; sổ results/cau_dao_LL.json do khuon/ket_qua.py nối) + engine bước 43 (chỉ La Liga, trận từ 23/12: 30 kèo gần nhất máy kém giá → tối đa C+); rules/thu_43.py (ĐANG THỬ: V2, G2, Elo từ 150, chỉ tính từ hồ sơ); ca kiểm 43

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mục 43(a) – cầu dao: 30 kèo gần nhất đá trước ngày xét, máy kém giá hoặc chưa đủ thì khóa, không kém thì tự mở
- ✔ ĐẠT — Mục 43(a) – bước 43 chỉ hạ A/B La Liga về C+ từ trận 23/12; giải khác, trận trước đó, thị trường mở giữ nguyên
- ✔ ĐẠT — Mục 43(b) – lượt chấm nối sổ cầu dao đúng dòng, chạy lại không nhân đôi
- ✔ ĐẠT — Mục 43(d) – chạy thử V2/G2 (ĐANG THỬ): dự báo khóa đúng bản đã backtest 22/12

### Mục 44 — ✔ khớp (mã 6b5638541128)
**A1:**

44. BỘ QUY CHUẨN RIÊNG LA LIGA – 6 TIÊU CHÍ CHIA ĐỀU (Nam duyệt 22/12/2026 14:53, ÁP CHÍNH THỨC, CHỈ La Liga, trận đá từ 23/12/2026 giờ VN, trận đầu tiên 02/01/2027; các tab khác giữ nguyên cách phân tích, mục này ghi ở A1 mọi tab chỉ để quy chuẩn đồng bộ). Áp cho 5 kèo chính: chấp bàn, Tài/Xỉu bàn, góc FT, góc H1, chấp góc FT. Kèo thẻ (mục 5) và kèo mở rộng (mục 39–41) của La Liga giữ như cũ. (a) SÁU TIÊU CHÍ, mỗi tiêu chí góp đều 1/6, mỗi tiêu chí cho một xác suất của cửa. Kèo bàn: giá hai cửa bỏ biên; phong độ 15 trận (tỷ lệ mẫu ăn đúng mốc, mục 1 và 8(a), không co); xG và Elo (xác suất mô hình mục 19, 22); sức công và sức thủ của đội cập nhật sau từng trận La Liga từ mùa 2018/19; đội hình (sức 11 người đá chính, hàng công so đội hình quen, độ quen nhau, hàng thủ đối thủ); 5 trận La Liga gần nhất (mức tạo và để lọt cơ hội). Kèo góc: giá góc bỏ biên; góc 15 trận; trung bình góc (mô hình mục 19, 30); sức phạt góc của đội (góc H1 thêm góc hiệp 1); cú sút; thế trận suy từ giá chấp bàn và Tài/Xỉu bàn của chính trận. (b) Thiếu một tiêu chí → chia đều cho các tiêu chí còn lại, không tự điền số. Riêng khi sổ số liệu chưa có trận La Liga gần nhất của một trong hai đội → 'thiếu số liệu đội', kèo tối đa C. (c) TIER: xác suất gộp = trung bình các tiêu chí; EV = xác suất gộp × giá − 1 tính cho cả hai cửa, chọn cửa EV cao hơn; A khi EV ≥ 10%, B từ 5%, C+ từ 2%, còn lại C. (d) CHẤP BÀN chỉ giữ A/B khi đủ cả hai, thiếu một thì tối đa C+: (1) cả 5 tiêu chí ngoài giá cùng cho cửa đã chọn cao hơn xác suất của giá (thiếu số của một tiêu chí cũng là chưa đủ); (2) cầm đội được chấp thì mốc phải từ +1 bàn trở lên (đồng banh, +0,25, +0,5, +0,75 không đạt); cầm đội chấp không giới hạn mốc nhưng ghi riêng để theo dõi. (e) BƯỚC HẠ CÒN GIỮ: đội hình phản bác (27), giá đi ngược (14(1)), 37(a), Xỉu góc FT tối đa C (40(a)), thiếu giá thì bỏ (40(c)), bất thường (16), thiếu nguồn bắt buộc (0(l)), lực lượng (7), hết động lực (23(c)), đủ mẫu (15). KHÔNG áp cho 5 kèo này của La Liga: trọng số và điều kiện mẫu của mục 8, trần C+ khi lệch thị trường > 8 điểm, bước hạ 14(8), 14(8b), 20(d), 28, 30(c) (vẫn ghi chú để đọc), cầu dao 43(a). Ưu tiên 1/2 (mục 9), 26(e), R gợi ý (37(b)), kèo gỡ (34) như mọi tab; 26(e) không đòi riêng mẫu co và mô hình. (f) HAI MỐC: phân tích trước trận, chưa có đội hình chính thức thì tiêu chí đội hình dùng mức thường của đội; chốt T−20 dùng giá mới và đội hình chính thức, tính lại đủ 6 tiêu chí. (g) HẠN 2 TUẦN CÓ GIẢI: chỉ đếm tuần có vòng La Liga, tuần nghỉ không tính: vòng 02–05/01 và vòng 09–12/01/2027. Chấm xong trận 03:00 ngày 12/01/2027 thì báo Nam ngay. ỔN = tổng RR các kèo B trở lên (vốn như báo cáo RR) dương. Chưa ổn hoặc chưa có kèo nào được chấm mà Nam chưa quyết → cổng chặn mọi lượt phân tích và chốt La Liga; KHÔNG tự chạy tiếp, KHÔNG tự đổi quy tắc, không tự quay lại bộ cũ. (h) ĐƯỜNG LUI: mỗi kèo vẫn chấm song song bằng bộ cũ (mục 8, các bước hạ, 43(a)), lưu 'cu44' trong hồ sơ để so sánh và nuôi sổ cầu dao; Nam bảo quay lại thì chỉ đổi một công tắc qua PR. (i) SỐ ĐÃ THỬ trên 35 trận 23/11–22/12 (kèo B trở lên, 1R/kèo): T−20 17 kèo 9–8 +0,6R so bộ cũ 9 kèo 2–7 −5,1R; bản cuối 35 trận 31 kèo −2,6R so bộ cũ 20 kèo −9,1R; bộ này được chỉnh sau khi biết kết quả nên thực tế có thể kém hơn. (k) BỘ MÁY: rules/la_liga_44.py, sổ results/la_liga_44_nen.json (nền, không sửa tay), la_liga_44_tran.json (trận mới, tự nối trước mỗi lượt), la_liga_44_rr.json (RR, lượt chấm tự nối, PHẢI commit cùng hồ sơ ngày); rules/engine.py bước '44'; cổng kiểm lại từng kèo ở rules/kiem_lech_tt.py; báo cáo: python3 -B rules/la_liga_44.py bao_cao; ca kiểm 44.

**Bộ máy:** Bộ máy chấm (engine.grade) • bước kiểm '44' • rules/la_liga_44.py (6 tiêu chí, tier, siết chấp bàn, nạp trận mới, cu44, chan_han, bao_cao) + khuon/chay.py (chuan_bi, tieu_chi, cham_x, ho_so_cu) + engine bước 44 + khuon/trinh_bay.py (AV/AY) + kiem_lech_tt.loi_ho_so + khuon/ket_qua.py (ghi_rr, dong_cu); chỉ La Liga, trận từ 23/12; ca kiểm 44

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mục 44(a)(b)(c) – La Liga: 6 tiêu chí chia đều, thiếu thì chia đều phần còn lại, ngưỡng A 10% / B 5% / C+ 2%
- ✔ ĐẠT — Mục 44 – phạm vi: chỉ La Liga, 5 kèo chính, trận từ 23/12; một công tắc đưa về bộ cũ
- ✔ ĐẠT — Mục 44(d) – chấp bàn: đủ 5 tiêu chí cao hơn giá; cầm đội được chấp phải từ +1; đội chấp không giới hạn mốc
- ✔ ĐẠT — Mục 44(e) – bước cũ 8, 14(8), 14(8b), 20(d), 28, 30(c), 43 không hạ; 27, 14(1), 40(a), thiếu số liệu đội vẫn hạ
- ✔ ĐẠT — Mục 44 – cổng tính lại tier, EV, cửa, giá từ hồ sơ; hồ sơ sửa tay bị chặn
- ✔ ĐẠT — Mục 44(h) – bộ cũ chấm song song nuôi sổ cầu dao; sổ RR nối đúng, không nhân đôi
- ✔ ĐẠT — Mục 44(g) – hết 2 tuần có giải mà chưa ổn thì chặn lượt La Liga chờ Nam
- ✔ ĐẠT — Mục 44 – lý do ở ô kết luận khớp EV và bước hạ, bản nhận định ngắn đủ số, cổng bắt câu sai
- ✔ ĐẠT — Mục 44(a)(b) – sổ số liệu nền, thiếu trận mới nhất thì báo thiếu, ghép tên đội hình

### Mục 45 — ✔ khớp (mã c006acbb3b56)
**A1:**

45. KÈO RUNG GIỜ NGHỈ (Nam 22/12/2026, "/#", mọi tab kèo, trận đá từ 23/12/2026 giờ VN). Hết hiệp 1 máy lấy số liệu của chính trận đó, đối chiếu giá live và kết luận kèo nào vào được cho phần còn lại, hoặc bỏ. (a) PHẠM VI: MỌI trận đã phân tích, không phụ thuộc kết quả T−20 – trận toàn tier C, trận có kèo từ B trở lên, trận có kèo đã chết sớm. Không đổi tier, Ưu tiên, R gợi ý hay các dòng RR của kèo trước trận; không mang tier trước trận sang; kèo rung có tier riêng ở (e). (b) SỐ LIỆU: tỉ số, góc, cú sút, trúng đích, thẻ (đếm theo mục 12), thẻ đỏ của hiệp 1; xG hiệp 1 nếu có, chỉ để đọc. Thiếu số nào thì bỏ phần chỉnh đó, không tự điền; thiếu tỉ số hoặc kỳ vọng trước trận thì không có kèo. (c) CÁCH TÍNH: kỳ vọng bàn, góc, thẻ trước trận suy từ giá trước trận trong hồ sơ (thiếu giá thì dùng mô hình mục 19, 30) × phần thường rơi vào hiệp 2 × chỉnh theo hiệp 1. Hệ số học từ 1.940 trận của 6 giải mùa 2025/26 và 2026/27: đội bị dẫn ăn thêm 17–24% góc, đội đang dẫn giảm 21–25% góc; hơn một người tăng 44% bàn và 55% góc (thiếu người thì giảm tương ứng); sút nhiều hơn mức thường thì tăng bàn và góc. (d) GIÁ LIVE: chỉ dùng giá chụp SAU khi hết hiệp 1; mỗi loại kèo lấy mốc có hai giá cân nhau nhất. Loại kèo xét: chấp bàn, Tài/Xỉu bàn, hai đội ghi bàn, góc cả trận, chấp góc, góc từng đội, thẻ (giải còn kèo thẻ). Chấp bàn và chấp góc live tính lại từ 0–0 lúc vào; Tài/Xỉu tính cả trận. (e) KẾT LUẬN: xác suất dùng = phần tin vào máy × xác suất máy + phần còn lại × giá live bỏ biên. PHẦN TIN VÀO MÁY THEO TÍNH CHẤT TỪNG LOẠI KÈO (Nam 22/12 19:30; đo trên 1.940 trận, máy so với mốc chỉ biết tỉ số và thẻ đỏ): chấp bàn và hai đội ghi bàn 50%; góc cả trận, chấp góc, góc từng đội 45%; Tài/Xỉu bàn 30%; thẻ 15%. Vì vậy trong khoảng giá được vào, Tài/Xỉu bàn cao nhất tier B, thẻ cao nhất C+. EV = xác suất dùng × giá − 1. TIER KÈO RUNG (Nam 22/12 19:27, mọi kèo rung đều có tier, cùng mức EV mục 8): A khi EV ≥ 10%, B khi EV ≥ 5%, C+ khi EV ≥ 2%, còn lại C; giá ngoài 1,80–2,60 hoặc máy cao hơn giá quá 15 điểm % (nghi thiếu tin) → C. VÀO ĐƯỢC chỉ khi tier A hoặc B; C+ và C không vào. Tối đa 2 kèo mỗi trận, mỗi nhóm bàn/góc/thẻ một kèo. Mỗi kèo ghi GIÁ TỐI THIỂU (xác suất dùng cho EV còn 2%, không dưới 1,80): nhà cái trả thấp hơn thì bỏ. Không kèo nào đạt thì ghi BỎ. (f) KHÔNG CÓ GIÁ MỚI trong 9 phút: không đề xuất vào, chỉ báo cho mốc cân nhất giá nào thì đạt tier B, giá nào thì đạt tier A, giá nào thì bỏ. HIỆP 2 ĐÃ ĐÁ mà chưa tính xong: không gửi kèo. (g) KÈO TRƯỚC TRẬN tier A/B: báo kèm tình trạng sau hiệp 1 và khả năng còn ăn; kèo rung ngược cửa ghi '(gỡ)', cùng cửa ghi '(vào thêm)'. Phần này thay 34(h). (h) TIN BÁO NAM trong giờ nghỉ, gộp các trận nghỉ cùng lúc, kèo tốt nhất đứng đầu, mỗi kèo ghi rõ tier; luôn có câu 'Kèo rung chưa có số liệu chứng minh lời'. Nam tự quyết vào hay không và vào bao nhiêu. (i) SỔ results/rung/<ngày>.json, chấm ở lượt chấm sáng, vốn theo tier như mục 17 (A 1,5R, B 1R; trận từ 24/12/2026 = R đề xuất mục 46, ghi cạnh Ưu tiên ở khối KÈO RUNG và trong tin báo), tách RR theo tier; C+ chấm để theo dõi, không tính vào RR kèo vào; ghi cả cửa không đề xuất để so sai số của máy với giá live. Đủ 50 kèo đã chấm thì báo Nam lời/lỗ và máy có hơn giá live không; chưa đủ thì không kết luận, không tự đổi ngưỡng. (j) TRÊN SHEET, RR NGÀY VÀ RR TUẦN (Nam 22/12 22:45, thay cách "không cộng vào RR ngày/tuần"): kèo rung VÀO ĐƯỢC (tier A, B) của mỗi trận xếp Ưu tiên 1, 2 theo EV và ghi vào khối 'KÈO RUNG' của tab giải, ngay dưới khối '2 KÈO / HƯỚNG ƯU TIÊN MỖI TRẬN' (trận, cửa, odds, tier, kết quả, số liệu hết hiệp 1, thực tế, Ưu tiên); C+ và C không ghi. KẾT QUẢ CÁC TRẬN • RR thêm dòng '<trận> • kèo rung'. BẢNG RR THEO NHÓM thêm '2 kèo ưu tiên/trận (trừ thẻ) kèo rung', 'Tier A (trừ thẻ) kèo rung', 'Tier B (trừ thẻ) kèo rung' và hai dòng cộng '2 kèo ưu tiên/trận (trừ thẻ), 20p trước trận + kèo rung', 'Toàn bộ kèo có odds (trừ thẻ), 20p trước trận + kèo rung' = RR ngày có cả kèo rung; các dòng cũ giữ nguyên cách tính. RR tuần gộp cùng cách. Dữ liệu ở vùng dòng riêng 2200–2699 (J1 2200–2299), ngoài vùng kèo trước trận, ghi sau mỗi khung nghỉ và sau lượt chấm. (k) TIẾT KIỆM TOKEN: canh, lấy số liệu và tính là chương trình thường, không gọi Codex hay Anti. (l) BỘ MÁY: rules/keo_rung.py, khuon/rung.py (canh, cham, bao_cao, rr), rules/khung_rung.py (khung A5, nhóm RR; cổng C45.5), tools/ghi_rung.py (ghi Sheet, đọc ngược); engine.ap34h; ca kiểm 45.

**Bộ máy:** Quy trình theo lịch • rules/keo_rung.py (truoc_tran, hiep_2, cham, cho_gia, keo_goc, ket_qua, bao_cao) + khuon/rung.py (canh, cham, bao_cao, rr; sổ results/rung/); rules/khung_rung.py (khối KÈO RUNG + RR kèo rung, cổng C45.5) + tools/ghi_rung.py + khuon/ket_qua.py; chỉ kèo giờ nghỉ, không đổi kèo trước trận; engine.ap34h + noi_dung.loi_34h ngừng 34(h) từ 23/12; ca kiểm 45

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mục 45(b)(c) – kỳ vọng hiệp 2 từ giá trước trận và hiệp 1; thiếu số thì không tự điền
- ✔ ĐẠT — Mục 45(e)(f) – EV ≥ 5%, giá 1,80–2,60, lệch ≤ 15 điểm, mỗi nhóm một kèo, giá tối thiểu; khoảng giá khi chờ giá
- ✔ ĐẠT — Mục 45(e)(f)(h) – mỗi kèo rung có tier A/B/C+/C theo EV, chỉ A/B được vào, tier hiện trong tin
- ✔ ĐẠT — Mục 45(e) – phần tin vào máy theo loại kèo, Tài/Xỉu bàn cao nhất B, thẻ cao nhất C+
- ✔ ĐẠT — Mục 45(d)(i) – chấp live tính từ hiệp 2, Tài/Xỉu cả trận, sổ vốn theo tier
- ✔ ĐẠT — Mục 45(j) – khung A5: khối KÈO RUNG, dòng kết quả, dòng nhóm kèo rung và hai dòng cộng; dòng cũ giữ nguyên
- ✔ ĐẠT — Mục 45(j) – ghi Sheet: chỉ tier A/B, đúng vùng, chạy lại không nhân đôi
- ✔ ĐẠT — Mục 45(j) – RR ngày và RR tuần có dòng kèo rung và dòng cộng
- ✔ ĐẠT — Mục 45(b)(d) – chỉ bảng live đang mở, giá chụp sau hết hiệp 1, nhận đúng giờ nghỉ
- ✔ ĐẠT — Mục 45(a)(f)(g) – trận toàn tier C vẫn xét, không giá mới thì không đề xuất, báo tình trạng kèo trước trận
- ✔ ĐẠT — Mục 45(g) – ngừng 34(h) từ trận 23/12, cổng chặn nếu còn ghi

### Mục 46 — ✔ khớp (mã 720a1a9de319)
**A1:**

46. R ĐỀ XUẤT – VỐN TÍNH RR CỦA MỌI KÈO (Nam 23/12/2026, "/#", mọi tab kèo, trận đá từ 24/12/2026 giờ VN; thay vốn theo tier mục 17 và R gợi ý mục 37(b)). (a) Bộ máy đề xuất một số R cho TỪNG kèo có giá, ở cả phân tích trước trận, lượt chốt T−20 và kèo rung mục 45. Chính số R đó là vốn tính RR ngày, RR tuần và mọi bảng RR: RR một kèo = R đề xuất × kết quả 1R mục 17; 0R thì RR = 0, kèo vẫn đếm thắng/thua. (b) TRẦN: C+ tối đa 0,8R; C tối đa 0,5R; tier B trở lên không có mức tối thiểu hay tối đa, không còn trần theo trận. (c) CÁCH TÍNH: R = 15 × EV ÷ (odds − 1) × hệ số tier (A, B 1; C+ 0,5; C 0,25); chấp góc FT nhân thêm 0,5, bị lối đá mục 30(c) phản bác thì nhân 0,5 lần nữa; làm tròn 0,1R rồi áp trần. EV là EV đang dùng để xếp tier của chính kèo (La Liga theo mục 44, kèo rung theo mục 45). Lời kỳ vọng càng cao và giá càng thấp (dễ ăn hơn) thì R càng lớn. (d) 0R khi: EV dưới 2%; kèo thẻ tier C; kèo tier C do bất thường mục 16, thiếu nguồn bắt buộc, hoặc do mục 14(1), 15, 23(c), 28, 30(c), 37(a), 40; kèo rung tier C+ và C (không vào). Kèo chưa có giá ghi 'Chờ giá', không tính RR. (e) KHÓA: R lưu trong hồ sơ ngày trước giờ đá, không tính lại sau khi có kết quả. Lượt chốt tính lại R theo giá và đội hình mới; dòng '<nhóm>' của bảng RR dùng R lúc phân tích, dòng '<nhóm>, 20p trước trận' dùng R lúc chốt. (f) TRÊN SHEET: cột 'Giá lúc' (AX; Champions League AU) cạnh Tier đổi thành 'R đề xuất', ghi R của mọi kèo; đổi lúc chốt thì hiện 'cũ → mới'. Giờ lấy giá giữ trong hồ sơ (price_src). Ngày trước 24/12 giữ nguyên cột và cách tính cũ. (g) TIN BÁO NAM chỉ nêu R đề xuất của kèo tier B trở lên; R của C+ và C chỉ ghi trên Sheet. (h) RR BẢN MỚI lũy kế từ 0 từ 24/12/2026, KHÔNG cộng chung với RR cũ; tuần 21–27/12 tách hai bản. Kết quả và RR trước 24/12 giữ nguyên. Không áp cho tab 'Kèo đã vào' (tiền thật) và Shadow mục 36. (i) CĂN CỨ: thử lại trên 666 kèo đã chốt 05–23/12, cách này ROI +17,8% trên vốn 138,4R (05–14/12 +21,4%, 15–23/12 +11,4%), cách cũ +3,3% trên 229R; hệ số chọn trên chính số liệu này và chỉ có 43 kèo A/B nên CHƯA chứng minh sẽ lời; xem lại ở RR tuần, đổi hệ số phải qua Nam duyệt. (j) CHỈ LÀ CÁCH ĐẶT VỐN: không đổi tier, Ưu tiên, ngưỡng, trọng số. Bộ máy: rules/r_de_xuat.py (engine.rank ghi rdx; lệnh python3 -B rules/r_de_xuat.py in RR bản mới), khuon/gon.ax, khuon/trinh_bay, rules/rr_tier.von_dong, rules/doi_chot.py, rules/doi_tier.py, rules/khung_rung.py, tools/ghi_rung.py; cổng C46.1–C46.3, C09.7.

**Bộ máy:** Khuôn ghi sheet • rules/r_de_xuat.py (tinh, cua_dong, gan gọi từ engine.rank; loi_ho_so C46.1–C46.2, loi_ay C09.7, them_khung + loi_khung C46.3; rr_moi) – ô AX khuon/gon.ax, chữ AY khuon/trinh_bay, vốn RR rr_tier.von_dong + doi_chot + doi_tier + khung_rung + keo_rung; tin báo chỉ A/B: khuon/chot.py, khuon/chay.py, khuon/rung.py; chỉ đặt vốn, không đổi tier

**Ca kiểm ý nghĩa (theo A1 thì phải ra):**
- ✔ ĐẠT — Mục 46 – R đề xuất: công thức, trần C+ 0,8R và C 0,5R, A/B không trần, các trường hợp 0R, chỉ trận từ 24/12
- ✔ ĐẠT — Mục 46 – vốn RR = R đã khóa trong hồ sơ (0R → 0); trước 24/12 giữ cách cũ; mục 35, ĐX1 theo R; kỳ có hai bản thì tách
- ✔ ĐẠT — Mục 46 – ô R đề xuất, chữ kết luận, ảnh trước chốt, tin báo chỉ tier B trở lên; cổng C46.1, C46.2, C09.7
- ✔ ĐẠT — C46.3 – khung A5 cột R đề xuất và vốn RR theo ô này từ 24/12; ngày cũ giữ nguyên
- ✔ ĐẠT — Mục 46 – kèo rung dùng cùng cách tính R, chỉ tier A/B
