# Kiểm sau ghi Sheet ngày 12/12/2026

**ĐẠT 0 lỗi trên bản đọc ngược** của PL, LL, BL và J1. Đã đọc toàn văn `rules/quy_chuan.md`. SHA-256 (12 ký tự đầu) **`59f07fc7a40d`** khớp A1 hiện hành và siêu dữ liệu của 6 tab trong `results/a1_meta.json`.

Bản đọc `results/doc_lai_sau_ghi_12-12.json` khớp hồ sơ `engine_12-12.json` và `sheet_engine_12-12.json` theo các bước kiểm dưới đây. Mọi thao tác với Sheet đều dựa trên bản đọc có sẵn. Phần hiển thị được kiểm qua công thức và giá trị A5/L5 trong bản đọc. Việc nghiệm thu toàn bộ vùng tràn bằng tab tạm cần thao tác ghi Sheet nên nằm ngoài lượt kiểm chỉ đọc.

## Kết quả lệnh

| Lệnh | Kết quả |
|---|---|
| `rules/cong_chan.py`, ngày 2026-12-12, gộp PL,LL,BL,J1, kế hoạch `[]` | `CỔNG ĐẠT – 0 lỗi • 12/12/2026 • 81 kèo` |
| `khuon/doc_sheet.py aw` và `so-do` trên bản đọc ngược | Mỗi lệnh thoát 0. Các dòng đúng ngày và tier AW khớp đầu vào kiểm. |
| `rules/audit.py` với kèo, trọng tài, phong độ và hiển thị trích từ bản đọc | `ĐẠT – 0 lỗi 81 kèo` |
| `rules/kiem_lech_tt.py results/engine_12-12.json` | **ĐẠT 0 lỗi**, kiểm 67 kèo có giá hai cửa trong phạm vi mục 8. Sáu kèo bị chặn đúng ngưỡng. |
| `khuon/kiem_du.py --mo-phong` trên bản đọc với kế hoạch rỗng | `ĐẠT – 0 lỗi` |

| Tab | Trận | Dòng kèo | Đội có đủ 10 trận và dòng TB | Dòng trọng tài | B1 đang chọn và có trong danh sách |
|---|---:|---:|---:|---:|---|
| PL | 3 | 18 | 6 | 3 | 12/12/2026 |
| LL | 3 | 18 | 6 | 3 | 12/12/2026 |
| BL | 5 | 30 | 10 | 5 | 12/12/2026 |
| J1 | 3 | 15 | 6 | 3 | 12/12/2026 |
| **Tổng** | **14** | **81** | **28** | **14** | **4/4 tab** |

- Cả 81 dòng có nhận định và tier. Năm dòng chờ giá, tier C, có ô cửa và giá để trống theo mục 6. Đó là thẻ FT tại LL `AS294:AT294` (Levante – Deportivo Alavés), `AS299:AT299` (Villarreal – Rayo Vallecano) và góc FT, góc H1, chấp góc FT tại J1 `AS262:AT264` (Gamba Osaka – Tokyo Verdy).
- Trọng tài có 9 dòng ghi tên và 5 dòng ghi “Chưa công bố” kèm lý do, gồm 2 trận LL và 3 trận J1.
- Xác nhận **PL!C1, LL!C1 và BL!C1** đều có phần **“Thay đổi tier/Ưu tiên/TOP ngày 12/12/2026 (mục 9g):”** trong ghi chú ô.

## Ưu tiên từng trận

Cửa, giá hiển thị và nhãn lấy từ cột AY của bản đọc Sheet. Các kèo có nhãn Ưu tiên hoặc TOP đều tier B.

| Tab | Giờ VN | Trận | Ưu tiên 1 | Ưu tiên 2 |
|---|---|---|---|---|
| PL | 22:00 | Fulham – Brentford | KHÔNG VÀO (`AY350`) | — |
| PL | 22:00 | Ipswich Town – Newcastle United | Newcastle United -0,5 góc FT @1,82 (`AY231`) | — |
| PL | 22:00 | Liverpool – Leeds United | Leeds United +0,5 FT @2,03 (`AY360`) | — |
| LL | 03:00 | Elche – Sevilla | KHÔNG VÀO (`AY285`) | — |
| LL | 20:00 | Levante – Deportivo Alavés | Tài 2,5 bàn FT @1,99 (`AY291`) | — |
| LL | 22:15 | Villarreal – Rayo Vallecano | Rayo Vallecano +0,75 FT @2,10 (`AY295`) | Rayo Vallecano +2 góc FT @1,91 (`AY219`) |
| BL | 02:30 | Hamburger SV – Schalke 04 | Hamburger SV -0,25 FT @1,98 (`AY285`) | — |
| BL | 21:30 | Borussia Dortmund – Augsburg | KHÔNG VÀO (`AY290`) | — |
| BL | 21:30 | 1. FC Köln – RB Leipzig | KHÔNG VÀO (`AY295`) | — |
| BL | 21:30 | Paderborn – Elversberg | KHÔNG VÀO (`AY300`) | — |
| BL | 21:30 | VfB Stuttgart – Union Berlin | Xỉu 3,5 bàn FT @1,92 (`AY306`) | — |
| J1 | 12:00 | Cerezo Osaka – Machida Zelvia | KHÔNG VÀO (`AY250`) | — |
| J1 | 12:00 | Shimizu S-Pulse – Vissel Kobe | KHÔNG VÀO (`AY255`) | — |
| J1 | 14:00 | Gamba Osaka – Tokyo Verdy | KHÔNG VÀO (`AY260`) | — |

## TOP từng khung giờ

| Tab | Giờ VN | TOP 1 | TOP 2 |
|---|---|---|---|
| PL | 22:00 | Newcastle United -0,5 góc FT @1,82 (`AY231`) | Leeds United +0,5 FT @2,03 (`AY360`) |
| LL | 03:00 | — | — |
| LL | 20:00 | Tài 2,5 bàn FT @1,99 (`AY291`) | — |
| LL | 22:15 | Rayo Vallecano +0,75 FT @2,10 (`AY295`) | Rayo Vallecano +2 góc FT @1,91 (`AY219`) |
| BL | 02:30 | Hamburger SV -0,25 FT @1,98 (`AY285`) | — |
| BL | 21:30 | Xỉu 3,5 bàn FT @1,92 (`AY306`) | — |
| J1 | 12:00 | — | — |
| J1 | 14:00 | — | — |
