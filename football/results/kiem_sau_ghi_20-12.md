# Kiểm sau ghi ngày 20/12/2026

**ĐẠT · 0 lỗi trên 12 trận, 72 kèo.** Cột AW khớp cả hai hồ sơ. Theo 03, đã ghi 11.452 ô, đọc ngược lệch 0 và nghiệm thu hiển thị ĐẠT cả 3 tab. Lượt này chỉ kiểm bản đọc đã lưu.

Codex (GPT-6) đã đọc toàn văn `rules/quy_chuan.md` · SHA-256 rút gọn `8ba8712b2c39`. Dùng `A1_META=results/a1_meta.json` và `python3 -B`. `rules/a1_sync.py results/a1_meta.json` đồng bộ 6/6 tab. `rules/kiem_thu.py` đạt 286/286 ca.

## Lệnh và kết quả từng giải

| Lệnh hoặc chỉ tiêu | Bundesliga (BL) | Ngoại hạng Anh (PL) | La Liga (LL) |
|---|---|---|---|
| Số ô 03 đã ghi | 2.785 | 4.815 | 3.852 |
| `rules/cong_chan.py --ngay 2026-12-20 --giai $G --engine $E --sheet-engine $S --doc-lai $D --ke-hoach $R` | 18 kèo, 0 lỗi | 30 kèo, 0 lỗi | 24 kèo, 0 lỗi |
| `khuon/doc_sheet.py aw $D $T/aw.json` | Khớp 18/18 | Khớp 30/30 | Khớp 24/24 |
| `rules/audit.py $T/sheet_engine.json $T/keo.json --phong-do $T/phong_do.json --trong-tai $T/trong_tai.json --hien-thi $T/hien_thi.json` | 0 lỗi | 0 lỗi | 0 lỗi |
| Dòng phong độ / trọng tài | 92 / 3 | 160 / 5 | 128 / 4 |
| `rules/kiem_lech_tt.py results/engine_20-12.json` | Đúng 15/15, chặn 2 | Đúng 25/25, chặn 4 | Đúng 20/20, chặn 3 |
| `khuon/kiem_du.py --ngay 2026-12-20 --giai $G --mo-phong $T/sim.json` | ĐẠT, 0 lỗi | ĐẠT, 0 lỗi | ĐẠT, 0 lỗi |

Trong `results/`, `$E`, `$S`, `$D` lần lượt là `engine_20-12.json`, `sheet_engine_20-12.json`, `doc_lai_sau_20-12.json`. Với mỗi mã giải `$G`, thư mục tạm `$T` chứa phần hồ sơ của giải và dữ liệu trích bằng `rules.cong_chan._mo_phong` với kế hoạch `$R` bằng `[]`.

Kiểm lệch chạy trên hồ sơ chung, tính 60 kèo ngoài thẻ có giá hai cửa. Cả 9 kèo vượt ngưỡng đều bị giới hạn đúng mục 8. B1 cả ba tab đang chọn 19/12 và đều có 20/12/2026 trong danh sách.

## Kèo chính (A/B) · Ưu tiên từng trận và TOP từng khung giờ

Giờ Việt Nam. Giữ giá và nhãn TOP theo AY từng tab, kể cả khi trùng giờ giữa các giải. **KHÔNG VÀO** nghĩa là trận không có A/B. Dấu — là không có suất tương ứng.

| Giờ | Giải | Trận | Ưu tiên 1 | Ưu tiên 2 | TOP theo AY |
|---|---|---|---|---|---|
| 00:30 | BL | RB Leipzig – Borussia Dortmund | B · Borussia Dortmund +0,75 FT @1,94 (AY355) | — | TOP 1 · ƯT1 |
| 00:30 | LL | Osasuna – Villarreal | KHÔNG VÀO (AY345) | — | — |
| 00:30 | PL | Liverpool – Tottenham Hotspur | A · Xỉu 3,25 bàn FT @1,89 (AY621) | — | TOP 1 · ƯT1 |
| 03:00 | LL | Barcelona – Real Sociedad | KHÔNG VÀO (AY350) | — | — |
| 20:00 | LL | Rayo Vallecano – Málaga | A · Málaga +1 FT @1,91 (AY355) | — | TOP 1 · ƯT1 |
| 21:00 | PL | Brighton & Hove Albion – Ipswich Town | A · Ipswich Town +1,5 FT @1,99 (AY625) | — | TOP 1 · ƯT1 |
| 21:00 | PL | Nottingham Forest – Everton | B · Everton +1,5 góc FT @1,87 (AY246) | — | — |
| 21:00 | PL | Sunderland – Crystal Palace | A · Tài 2,5 bàn FT @2,05 (AY636) | — | TOP 2 · ƯT1 |
| 21:30 | BL | Freiburg – VfB Stuttgart | KHÔNG VÀO (AY360) | — | — |
| 22:15 | LL | Celta Vigo – Atlético Madrid | B · Xỉu 4 góc H1 @1,87 (AY363) | — | TOP 1 · ƯT1 |
| 23:30 | BL | Union Berlin – Hoffenheim | B · Xỉu 4,5 góc H1 @1,91 (AY368) | — | TOP 1 · ƯT1 |
| 23:30 | PL | Arsenal – Manchester United | A · Manchester United +1,5 FT @1,88 (AY640) | B · Xỉu 4,5 góc H1 @1,96 (AY643) | TOP 1 · ƯT1, TOP 2 · ƯT2 |

## Chờ giá · 2 kèo

- 20:00 · LL · Rayo Vallecano – Málaga — Thẻ FT (AX359).
- 22:15 · LL · Celta Vigo – Atlético Madrid — Thẻ FT (AX364).

## Shadow theo dõi (ĐANG THỬ) · 2 kèo

Chỉ theo dõi, ngoài nhóm A/B và không có R.

- 00:30 · BL · RB Leipzig – Borussia Dortmund — Borussia Dortmund +1 góc FT @1,943 (dòng 231), B → C+ do lệch thị trường 8,3 điểm %.
- 21:00 · PL · Brighton & Hove Albion – Ipswich Town — Xỉu 4,5 góc H1 @1,926 (dòng 628), B → C do lệch thị trường 9,2 điểm % và cờ lối đá phản bác.
