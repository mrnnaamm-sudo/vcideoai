# Crystal Palace – Arsenal · Ngoại hạng Anh · 02:00 ngày 28/12/2026 (VN)

**Ưu tiên 1 sơ bộ – BTTS Có @1,855 · A · 1,8R.** Không có Ưu tiên 2. Cả hai bên cùng ghi bàn ở 5/5 trận gần nhất của mỗi đội, tổng cộng 22/30 trận mẫu. Máy dự báo Palace 1,28 bàn và Arsenal 1,86 bàn. Rủi ro chính là Palace thiếu Mateta, còn Strand Larsen chưa chắc ra sân. XI chính thức chưa công bố.

**Kiểm tra.** Đã đọc toàn văn A1 `643d1567c1c1`, đồng bộ bộ máy và 9/9 tab theo `a1_meta.json`. Claude báo 354 ca đạt, không chạy lại riêng. Cổng **ĐẠT 0 lỗi, 1 trận, 11 kèo, 1.063 ô giá trị**. Audit 11/11 và kiểm đủ đạt 0 lỗi trên bản mô phỏng áp kế hoạch. Kiểm lệch đúng 10/10 kèo ngoài thẻ, hai dòng 745 và 748 bị giới hạn C+. Không ghi Google Sheet. Codex (GPT-6, phiên không hiển thị mã biến thể chi tiết).

## Từng kèo và R ĐỀ XUẤT 46

Giờ VN ngày 27/12/2026. **P1** là Pinnacle trong gói Anti lúc **06:51:16**. **P2** là Pinnacle Arcadia guest lúc **06:56:05**. XS là xác suất mô hình, EV là giá trị kỳ vọng sau khi kết hợp mô hình, mẫu và giá thị trường. H2H ghi toàn mẫu / sân Palace, loại hoàn và tính nửa theo mục 31.

| Dòng PL | Cửa và mốc | Giá | Nguồn | XS | EV | Tier | R | H2H | Lý do xếp và hạ tier |
|---|---|---:|---|---:|---:|---|---:|---|---|
| 750 | BTTS Có FT | 1,855 | P2 | 60,93% | +10,29% | A | 1,8R | 6/10 (60%) / 2/4 (50%) | §8, 41(a) giữ A. Mẫu co 62,61% > hòa vốn 53,91%, EV mô hình +13,02%, lệch 7,57 điểm ≤ 8. |
| 745 | Crystal Palace +1,25 FT | 2,05 | P1 | 65,77% | +16,69% | C+ | 0,8R | 4/10 (40%) / 1/4 (25%) | §8 B → C+ vì lệch 9,3 điểm > 8. §14(2) và xoay tua chỉ lưu ý. |
| 746 | Tài 3 bàn FT | 2,03 | P1 | 49,52% | +2,05% | C+ | 0,1R | 5/9 (56%) / 1/3 (33%) | Kỳ vọng 3,14 bàn, EV dưới ngưỡng B. |
| 747 | Tài 10 góc FT | 1,99 | P1 | 45,14% | -3,93% | C | 0R | 1/9 (11%) / 0/4 (0%) | Kỳ vọng 9,66 góc, mô hình ngược cửa. §28 trung tính. |
| 748 | Xỉu 4,5 góc H1 | 1,833 | P1 | 67,54% | +10,21% | C+ | 0,8R | 7/10 (70%) / 3/4 (75%) | §8 B → C+ vì lệch 8,8 điểm > 8. §28 trung tính, kỳ vọng 3,73 góc. |
| 749 | Tài 3,5 thẻ FT | 1,741 | P1 | 61,23% | +1,05% | C+ | 0R | 2/10 (20%) / 2/4 (50%) | §5 đạt T1 (+6,7 điểm, trọng tài −0,24), T3 khóa A/B. §24 ×1,00. §29 RR riêng. EV < 2% nên 0R. |
| 409 | Crystal Palace +2,5 góc FT | 1,935 | P1 | 61,81% | +6,02% | C | 0,1R | 8/10 (80%) / 3/4 (75%) | Mẫu co 51,19% < hòa vốn 51,68%. §30(c) trung tính, §46 nhân 0,5 cho chấp góc. |
| 751 | Tài 3,5 góc Crystal Palace FT | 1,917 | P2 | 50,27% | -5,43% | C | 0R | 3/10 (30%) / 0/4 (0%) | Mô hình ngược cửa, chỉ 3/10 ở mẫu gần. |
| 752 | Xỉu 6,5 góc Arsenal FT | 1,699 | P2 | 66,52% | +5,49% | C | 0,3R | 8/10 (80%) / 3/4 (75%) | Mẫu co 55,85% < hòa vốn 58,86% dù dự báo 5,59 góc. |
| 753 | Crystal Palace +0,5 H1 | 2,01 | P2 | 61,00% | +7,62% | C | 0,3R | 3/10 (30%) / 1/4 (25%) | Mẫu co 49,04% < hòa vốn 49,75%. EV cũng dưới 8% của §41(c). |
| 754 | Tài 1,25 bàn H1 | 2,03 | P2 | 49,92% | -4,20% | C | 0R | 4/10 (40%) / 1/4 (25%) | Mẫu thô 40% dưới thị trường 47,27%, EV âm. |

Cả 11 kèo có giá hai cửa. Ngoài hai dòng B → C+ và kèo thẻ theo mục 5, các dòng giữ tier mục 8. **BỎ vì thiếu giá – 0**. Các kèo C có R dương vẫn giữ tier C theo máy. R dùng tính RR, không bảo đảm có lãi.

- **Shadow 36 (ĐANG THỬ)** gồm Palace +1,25 FT và Xỉu 4,5 góc H1. Cả hai chỉ bị hạ ở mục 8. R trong bảng thuộc kèo C+ gốc, Shadow không cộng R riêng.
- **CỜ ODDS LẠ và CỜ ĂN MAY (ĐANG THỬ)** không phát sinh. Chấp bàn không đạt A/B. Mục 16(c1)(d) chưa đủ giá đối chứng và cặp giá trước/sau, cần kiểm lại lúc chốt.
- **ĐIỂM ĐỘI HÌNH (ĐANG THỬ)** Palace mô phỏng 95đ (Mateta vắng −3,2đ, Strand Larsen nghi ngờ −0,7đ), Arsenal 100đ. Không đổi tier.

## Dữ liệu trận và đối chiếu Anti ↔ máy

FotMob công khai, máy kiểm lúc 06:56:04–05 ngày 27/12 (API 403). Mẫu, trọng tài và XI dự kiến khớp gói `PL_truoc_0651.json`.

| Đội | Phong độ 15 trận (T–H–B) | Đúng sân | xG ghi/lọt | BXH, lịch |
|---|---|---|---|---|
| Palace | 10 PL + 5 EL, 2–5–8, bàn 22–35 | Nhà 6, 2–1–3, bàn 8–11 | 1,40/1,89 | Hạng 19, 12đ, kém vị trí an toàn 1đ. Nghỉ 7,2 ngày, gặp Bournemouth 31/12, có nguy cơ xoay tua. |
| Arsenal | 10 PL + 5 C1, 8–6–1, bàn 28–17 | Khách 7, 3–4–0, bàn 10–7 | 1,77/1,41 | Đầu bảng, 37đ. Nghỉ 7,1 ngày, gặp Fulham 31/12. |

- **Phong độ** khớp 30/30 trận về định danh, sân, tỷ số và góc H1/FT, thẻ, xG, sút và trúng đích. Elo 1.792–2.027, chênh 170 sau lợi thế sân nhà. Cờ góc mục 28 và 30(c) trung tính.
- **Trọng tài Paul Tierney** (Anh, VAR John Brooks). Mẫu 12 tháng khớp 20 trận, 3,65 vàng/trận so với giải 3,89, 2 đỏ, 21,90 lỗi/trận. Trung bình, hệ số 0,938, trận chênh vừa, kỳ vọng 4,59 thẻ. Thiếu số phạt đền 12 tháng.
- **H2H mục 31** có cờ KHẮC TINH. Palace 0 thắng, 2 hòa, 8 thua trong 10 trận gần nhất, 4 trận sân nhà. Trung bình 3,4 bàn, 8,4 góc và 2,0 thẻ. Anti có 11 trận trong 5 năm (1–2–8), máy lấy 10 theo quy chuẩn nên loại trận Palace thắng 3–0 ngày 05/04/2022 giờ VN. Mười trận chung khớp tỷ số, góc FT và thẻ quy đổi. Góc H1 khớp 8/8 trận có số, máy bù ESPN 4 góc ngày 19/03/2023 và 3 góc ngày 06/08/2022. Chỉ ghi chú.
- **C39.2** khớp mốc và hai giá Pinnacle 11/11. William Hill BTTS Có/Không 1,70/2,05 so với Pinnacle 1,855/2,00, cửa Có lệch 0,155. Bốn kèo mở rộng còn lại thiếu giá web đối chứng. Gói ghi giờ William Hill và FOX Sports là 06:58, muộn hơn lượt máy. FOX Sports dùng mốc 2,5 bàn, khác mốc 3. Giữ nguyên giá máy.

### Lực lượng và XI dự kiến

Không ghi nhận treo giò hai bên. Chờ XI chính thức, dự kiến 00:45 ngày 28/12. Mục 27 không hạ tier. Chỉ số phòng ngự mô phỏng và XI dự kiến lệch nhau ở cả Palace (1,11 và 0,81) lẫn Arsenal (0,83 và 1,05).

- **Palace 3-4-2-1** · Henderson — Richards, Disasi, Lerma — Mingueza, Wharton, Kamada, McNeil — Osorio, Pino — Nketiah. Khớp mô phỏng 8/11, công/thủ/tổng 1,04/0,96/1,02. Vắng Mateta (gân kheo), Chilwell, Riad, Ahanor, Doucouré, Quinten Timber và Sarr. Mitchell (gối) và Strand Larsen (cổ chân) chưa xác nhận. FotMob liệt kê Larsen chấn thương, tin khác còn để ngỏ. Sports Mole chọn Khalaili thay McNeil.
- **Arsenal 4-2-3-1** · Raya — White, Saliba, Gabriel, Hincapié — Rice, Bruno Guimarães — Madueke, Ødegaard, Tzolis — Havertz. Khớp 7/11, công/thủ/tổng 1,08/0,94/1,02. Saka tập lại sau chấn thương đùi, chưa chắc thi đấu. Evening Standard chọn Jurriën Timber thay White.

**Lỗi bộ máy – 0.** Không sửa gói Anti, mã hoặc tier. Hồ sơ giữ nguyên tên `ke_hoach_ghi_28-12.json`, `engine_28-12.json`, `sheet_engine_28-12.json`.
