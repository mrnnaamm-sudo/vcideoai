# Kiểm sau ghi Sheet ngày 12/12/2026

**ĐẠT — 0 lỗi trên bản đọc ngược.** Đã đọc toàn văn `rules/quy_chuan.md`, SHA-256 rút gọn `9a48ff37aaac`. Kiểm 14 trận, 81 dòng kèo trên PL, LL, BL, J1 từ `doc_lai_sau_ghi_12-12.json`, đối chiếu hai hồ sơ ngày và `a1_meta.json`.

| Lệnh | Kết quả |
|---|---|
| `rules/cong_chan.py --giai PL,LL,BL,J1`, kế hoạch `[]` | ĐẠT, 0 lỗi. `CỔNG ĐẠT – 0 lỗi • 12/12/2026 • 81 kèo` |
| `khuon/doc_sheet.py aw` | ĐẠT, 0 lỗi. Trích cột AW và đối chiếu đủ 81 ô của ngày. |
| `rules/audit.py` với kèo, phong độ, trọng tài và hiển thị đọc ngược | ĐẠT, 0 lỗi. `ĐẠT – 0 lỗi 81 kèo` |
| `rules/kiem_lech_tt.py results/engine_12-12.json` | ĐẠT, 0 lỗi. Kiểm 67 kèo thuộc phạm vi lệnh, 8 kèo bị hạ theo ngưỡng lệch. `ĐÚNG – quy tắc lệch thị trường chấm đúng A1 ở mọi kèo sau khi áp.` |
| `khuon/kiem_du.py --giai PL,LL,BL,J1 --mo-phong` trên bản đọc ngược, kế hoạch rỗng | ĐẠT, 0 lỗi. `ĐẠT – 0 lỗi` |

Không có dòng lỗi. Đủ 14 trận, 81 dòng thị trường, 76 dòng có giá và 5 dòng chờ giá có lý do, 81 dòng nhận định và tier, 8 nhãn Ưu tiên, 8 nhãn TOP, 28 đội đủ 10 trận mẫu và dòng TB, 14 dòng trọng tài có thông tin hoặc lý do chờ công bố.

Danh sách thả xuống B1 của cả bốn tab đều có `12/12/2026`. PL, LL, BL đang chọn ngày này. **J1 League!B1 đang chọn `05/12/2026`**, nên khung J1 trong bản chụp đang hiển thị ngày 05/12. Các bảng dưới lấy nhãn trực tiếp từ cột AY của các dòng ngày 12/12. Bản đọc chỉ có hàng 1–5 của khung hiển thị, nên chưa xác nhận toàn bộ vùng kết quả tràn ở ngày 12/12.

## Ưu tiên từng trận

Giờ Việt Nam. Tất cả kèo có nhãn Ưu tiên và TOP đều là tier B. Địa chỉ trong ngoặc là ô AY trên tab tương ứng.

| Tab | Giờ | Trận | Ưu tiên 1 | Ưu tiên 2 |
|---|---|---|---|---|
| PL | 22:00 | Fulham – Brentford | Không vào | — |
| PL | 22:00 | Ipswich Town – Newcastle United | Newcastle United -0,5 góc FT @1,82 (AY231) | — |
| PL | 22:00 | Liverpool – Leeds United | Leeds United +0,5 FT @2,03 (AY360) | — |
| LL | 03:00 | Elche – Sevilla | Không vào | — |
| LL | 20:00 | Levante – Deportivo Alavés | Xỉu 9,5 góc FT @1,92 (AY292) | Tài 2,5 bàn FT @1,99 (AY291) |
| LL | 22:15 | Villarreal – Rayo Vallecano | Rayo Vallecano +0,75 FT @2,10 (AY295) | Rayo Vallecano +2 góc FT @1,91 (AY219) |
| BL | 02:30 | Hamburger SV – Schalke 04 | Hamburger SV -0,25 FT @1,98 (AY285) | — |
| BL | 21:30 | Borussia Dortmund – Augsburg | Không vào | — |
| BL | 21:30 | 1. FC Köln – RB Leipzig | Không vào | — |
| BL | 21:30 | Paderborn – Elversberg | Không vào | — |
| BL | 21:30 | VfB Stuttgart – Union Berlin | Xỉu 3,5 bàn FT @1,92 (AY306) | — |
| J1 | 12:00 | Cerezo Osaka – Machida Zelvia | Không vào | — |
| J1 | 12:00 | Shimizu S-Pulse – Vissel Kobe | Không vào | — |
| J1 | 14:00 | Gamba Osaka – Tokyo Verdy | Không vào | — |

## TOP từng khung giờ

| Giờ | Tab | TOP 1 | TOP 2 |
|---|---|---|---|
| 02:30 | BL | Hamburger SV -0,25 FT @1,98 (AY285) | — |
| 03:00 | LL | — | — |
| 12:00 | J1 | — | — |
| 14:00 | J1 | — | — |
| 20:00 | LL | Xỉu 9,5 góc FT @1,92 (AY292) | Tài 2,5 bàn FT @1,99 (AY291) |
| 21:30 | BL | Xỉu 3,5 bàn FT @1,92 (AY306) | — |
| 22:00 | PL | Newcastle United -0,5 góc FT @1,82 (AY231) | Leeds United +0,5 FT @2,03 (AY360) |
| 22:15 | LL | Rayo Vallecano +0,75 FT @2,10 (AY295) | Rayo Vallecano +2 góc FT @1,91 (AY219) |

**Chờ giá do thiếu nguồn (mục 6).** LL `AT294`, `AT299` là Thẻ FT của Levante – Deportivo Alavés và Villarreal – Rayo Vallecano. J1 `AT262:AT264` là Góc FT, Góc H1 và Chấp góc FT của Gamba Osaka – Tokyo Verdy.
