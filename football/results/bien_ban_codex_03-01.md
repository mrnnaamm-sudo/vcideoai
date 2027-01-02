# Biên bản Codex · 03/01/2027 (giờ Việt Nam)

Đã đọc toàn văn `rules/quy_chuan.md` (mục 0–46). Mã A1 `643d1567c1c1` khớp SHA-256 của văn bản, `registry.A1_VERSION` và mã yêu cầu.

**Cổng và [audit mô phỏng](audit_03-01.log) ĐẠT 0 lỗi.** 14 trận (PL 3, LL 4, SA 5, PT 2) · 154 kèo · [14.882 ô kế hoạch](ke_hoach_ghi_03-01.json) và 2 ghi chú C1. **8 A, 11 B, 27 C+, 108 C.** Có 147 kèo đủ giá hai cửa.

Codex `gpt-6.3-astra` (high, theo nhật ký phiên) chạy `chay.py` đúng 1 lần, mã thoát 0. Máy dùng Poisson cho bàn, nhị thức âm cho góc và thẻ, mục 39–41 cho kèo mở rộng. LL áp mục 44 đủ 6 tiêu chí cho 20 kèo chính. [Kiểm lệch](kiem_lech_tt_03-01.log) ĐÚNG trên 140 kèo ngoài thẻ. Con số 26 bị giới hạn và 13 A/B trong kiểm lệch dùng bản cũ chạy song song cho 20 kèo LL này. Bảng dưới lấy tier cuối từ [hồ sơ máy](engine_03-01.json).

## 19 kèo A/B trước trận · 9 trận · 16 nhãn Ưu tiên

| Giờ VN | Dòng | Trận | Cửa và mốc | Giá | EV | Tier | Ưu tiên | R đề xuất |
|---|---|---|---|---:|---:|:---:|:---:|---:|
| 02:45 | SA193 | Monza – Milan | Xỉu 4 góc H1 | 1,862 | +7,73% | B | 1 | 1,3R |
| 02:45 | SA199 | Monza – Milan | Tài 1 bàn H1 | 1,73 | +7,74% | B | 2 | 1,6R |
| 02:45 | SA191 | Monza – Milan | Tài 2,75 bàn FT | 2,03 | +6,62% | B | — | 1R |
| 03:00 | LL620 | Espanyol – Barcelona | Espanyol +2,25 FT | 1,877 | +29,07% | A | 1 | 5R |
| 03:00 | LL621 | Espanyol – Barcelona | Xỉu 3,75 bàn FT | 2,04 | +19,47% | A | 2 | 2,8R |
| 03:00 | LL240 | Espanyol – Barcelona | Espanyol +3,5 góc FT | 1,87 | +15,81% | A | — | 1,4R |
| 18:30 | SA258 | Inter – Sassuolo | Sassuolo +0,75 H1 | 2,09 | +12,43% | A | 1 | 1,7R |
| 18:30 | SA255 | Inter – Sassuolo | BTTS Có | 1,735 | +6,02% | B | 2 | 1,2R |
| 20:00 | LL241 | Villarreal – Sevilla | Sevilla +1,5 góc FT | 1,935 | +7,72% | B | 1 | 0,6R |
| 21:00 | PL935 | Chelsea – Newcastle United | Newcastle United +0,5 FT | 2,11 | +11,18% | A | 1 | 1,5R |
| 21:00 | PL428 | Chelsea – Newcastle United | Newcastle United +1,5 góc FT | 1,926 | +9,45% | B | 2 | 0,8R |
| 21:00 | SA260 | Como – Lecce | Lecce +1,75 FT | 1,926 | +11,67% | A | 1 | 1,9R |
| 21:00 | SA261 | Como – Lecce | Xỉu 3,25 bàn FT | 1,87 | +7,45% | B | 2 | 1,3R |
| 21:00 | SA266 | Como – Lecce | Xỉu 6,5 góc Como | 2,01 | +5,76% | B | — | 0,9R |
| 22:15 | LL641 | Real Madrid – Getafe | Xỉu 3,5 bàn FT | 2,01 | +22,58% | A | 1 | 3,4R |
| 22:15 | LL640 | Real Madrid – Getafe | Getafe +2,5 FT | 2,02 | +29,00% | B | 2 | 4,3R |
| 22:30 | PT301 | Moreirense – Académico Viseu | Tài 2,25 bàn FT | 1,82 | +5,21% | B | 1 | 1R |
| 23:30 | PL945 | Manchester City – Tottenham Hotspur | Tottenham Hotspur +0,75 FT | 1,99 | +12,05% | A | 1 | 1,8R |
| 23:30 | PL946 | Manchester City – Tottenham Hotspur | Xỉu 3 bàn FT | 1,862 | +8,82% | B | 2 | 1,5R |

Dấu — là kèo ngoài hai suất Ưu tiên của trận. LL640 hạ A xuống B vì chỉ số tấn công Getafe 0,76 (mục 27). EV và R là ước tính trước trận, chưa chốt T−20.

**Bỏ 7 kèo thẻ FT thiếu giá** theo 40(c), tier C, 0R, không tính RR. Villarreal – Sevilla (LL634), Real Madrid – Getafe (LL644), Inter – Sassuolo (SA254), Como – Lecce (SA264), Udinese – Atalanta (SA274), Sporting CP – Santa Clara (PT294), Moreirense – Académico Viseu (PT304).

## Đối chiếu 4 gói Anti ngày 03/01 với máy

- **Phong độ khớp 420/420** lượt của 28 đội, mỗi đội 15 trận (363 VĐQG, 43 C1, 14 EL). Đã so mã trận, giờ, sân, đối thủ, bàn và góc H1/FT, vàng, đỏ, xG, sút và sút trúng đích.
- **Trọng tài khớp 13/14** gồm 11 hồ sơ 12 tháng và 2 trận chưa công bố (LL634, LL644). **Roma – Frosinone** có ghi chú Anti về Giovanni Ayroldi thay Michael Fabbri, thiếu mẫu 12 tháng của Ayroldi. Máy vẫn dùng Fabbri (8 trận, 4,88 vàng/trận), SA184 có giá nhưng C, 0R. Cần kiểm lại phân công khi chốt.
- **Đối đầu** khớp 123 mã trận sau giới hạn 10/cặp từ 305 trận Anti. Trong 106 trận thuộc 5 năm, tỷ số H1 khớp hết. Anti thiếu 19 tổng góc H1 mà máy có, cả hai thiếu 6. Real Sociedad – Osasuna ngày 14/01/2026 đá đến luân lưu, góc Anti 7–3, máy 6–2.
- **Sporting CP và Santa Clara** có hai trận hiệp phụ ngày 19/12/2025 và 19/12/2024. Theo thứ tự chủ nhà từng trận, Anti ghi 2–3 và 2–1, máy dùng tỷ số 90 phút 2–2 và 1–1. Anti có góc 2–6 và 8–4, thẻ 6 và 9, máy thiếu số 90 phút. Máy còn thiếu 2 thẻ mà Anti ghi ở mỗi trận Sporting CP – Santa Clara (27/01/2022) và Académico Viseu – Moreirense (14/08/2022). Sáu kèo góc/thẻ Moreirense – Académico Viseu thiếu H2H. Chỉ ghi nhận, giữ nguyên số máy.

## Cảnh báo

- C39.2 thiếu giá web đối chứng cho 70/70 kèo mở rộng, cả 70 có giá máy. 147 kèo có giá chờ đối chứng mục 16(c1)(d). XI chính thức chưa công bố.
- **ĐANG THỬ** · 10/11 kèo có ngưỡng giá thử chưa đạt (PL935, PL945, PL946, LL621, LL640, LL641, SA191, SA260, SA261, PT301). LL620 chỉ đạt ở 1xBet 1,97, giá máy 1,877. Cờ odds lạ ở PL428, LL620, LL241, LL640. Cờ ăn may ở PL935. Máy gắn cờ “NGHI BỊP” do mẫu lệch giá ở PL945, PL946, LL620, LL621, LL641, SA191, SA261. Shadow gồm PL938, PL948, SA204, SA263. Giữ nguyên tier, Ưu tiên và R mục 46.
- [Nhật ký chạy](chay_03-01.log) ghi 14 cảnh báo lưu biến động giá và lỗi giá Stake ở phần thử sau cổng. Các dòng Fulham – Arsenal, Đường giá và Độ dày giá đầu nhật ký là ca kiểm giả lập. Audit áp kế hoạch vào bản sao `/tmp/lam/doc_lai.json`. Máy tự sinh bản tổng hợp `khuon/anti_goi/2027-01-03/luc_luong.json`. Không chỉnh gói gốc, không ghi Google Sheet, không commit/push.

<details><summary>Cảnh báo sau cổng, nguyên văn</summary>

```text
Biến động giá: chưa giữ được giá SA5749806 – OSError
Biến động giá: chưa giữ được giá PL5795595 – OSError
Biến động giá: chưa giữ được giá LL5868190 – OSError
Biến động giá: chưa giữ được giá LL5868188 – OSError
Biến động giá: chưa giữ được giá SA5749803 – OSError
Biến động giá: chưa giữ được giá PT5887734 – OSError
Biến động giá: chưa giữ được giá SA5749809 – OSError
Biến động giá: chưa giữ được giá SA5749800 – OSError
Biến động giá: chưa giữ được giá PL5795599 – OSError
Biến động giá: chưa giữ được giá PL5795602 – OSError
Biến động giá: chưa giữ được giá LL5868189 – OSError
Biến động giá: chưa giữ được giá LL5868183 – OSError
Biến động giá: chưa giữ được giá PT5887721 – OSError
Biến động giá: chưa giữ được giá SA5749805 – OSError
• Đã soi 10 loại kèo mỗi trận ở Pinnacle, 1xBet, Stake; lỗi lấy giá Stake.
```
</details>

<details><summary>Mục 46 · 27 C+ và 19 C có R dương</summary>

| Trận | C+ | C |
|---|---|---|
| Roma – Frosinone | Tài 4,5 góc Frosinone @2,1 • 0,8R · Frosinone +3 góc FT @1,893 • 0,8R · Frosinone +0,75 H1 @1,806 • 0,6R · BTTS Không @3,74 • 0,2R | Frosinone +1,5 @1,885 • 0,5R · Xỉu 4,25 bàn @1,98 • 0,2R |
| AFC Bournemouth – Aston Villa | Aston Villa 0 H1 @2,24 • 0,3R | Không có |
| Real Sociedad – Osasuna | Osasuna +0,75 @2,1 • 0,8R | BTTS Có @1,633 • 0,2R · Osasuna +0,25 H1 @2,13 • 0,1R |
| Monza – Milan | Xỉu 4,5 góc Milan @1,794 • 0,8R · Monza +0,5 góc FT @1,962 • 0,2R | BTTS Có @1,735 • 0,2R |
| Espanyol – Barcelona | Xỉu 6,5 góc Barcelona @1,971 • 0,8R · Espanyol +1 H1 @1,862 • 0,8R | Xỉu 1,75 bàn H1 @1,794 • 0,2R |
| Sporting CP – Santa Clara | Santa Clara +1,5 @1,87 • 0,8R · Santa Clara +0,75 H1 @1,813 • 0,8R · Santa Clara +3,5 góc FT @1,826 • 0,7R | Tài 2,5 góc Santa Clara @1,637 • 0,5R · Xỉu 1,25 bàn H1 @1,877 • 0,3R · Xỉu 2,75 bàn @2,04 • 0,1R |
| Inter – Sassuolo | Sassuolo +2 @1,833 • 0,8R · Tài 2,5 góc Sassuolo @1,725 • 0,8R | Xỉu 3,5 bàn @2,03 • 0,1R |
| Villarreal – Sevilla | Sevilla +0,5 @2 • 0,4R | Sevilla +0,25 H1 @1,917 • 0,1R |
| Chelsea – Newcastle United | Xỉu 5 góc H1 @1,763 • 0,7R · Tài 5 thẻ @1,935 • 0,7R | Newcastle United +0,25 H1 @1,98 • 0,2R |
| Como – Lecce | Tài 2,5 góc Lecce @1,685 • 0,8R | Lecce +0,75 H1 @1,962 • 0,1R |
| Udinese – Atalanta | Xỉu 4,5 góc Atalanta @1,935 • 0,8R | Udinese -0,5 góc FT @1,98 • 0,2R · Tài 1,25 bàn H1 @2,09 • 0,2R · Tài 2,75 bàn @1,855 • 0,1R |
| Real Madrid – Getafe | Xỉu 1,5 bàn H1 @1,935 • 0,8R · BTTS Có @2,51 • 0,5R | Getafe +1,25 H1 @1,794 • 0,5R |
| Moreirense – Académico Viseu | Tài 1 bàn H1 @1,952 • 0,2R | Tài 4 góc H1 @1,769 • 0,1R · BTTS Có @1,787 • 0,1R |
| Manchester City – Tottenham Hotspur | Tài 3,5 góc Tottenham Hotspur @1,685 • 0,8R · Tottenham Hotspur +2 góc FT @1,98 • 0,7R · Xỉu 5 góc H1 @1,806 • 0,7R · Tottenham Hotspur +0,25 H1 @2,08 • 0,4R | Không có |
</details>
