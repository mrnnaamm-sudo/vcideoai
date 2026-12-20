# Kiểm sau ghi trước trận ngày 21–22/12/2026

**ĐẠT · 0 lỗi · 6 trận, 36 kèo, AW khớp 36/36.** Theo 03, ngày 21/12 ghi 3.748 ô, ngày 22/12 ghi 1.926 ô. Cả hai lượt đọc ngược lệch 0 và nghiệm thu hiển thị ĐẠT.

Codex (GPT-6) đã đọc toàn văn `rules/quy_chuan.md`, SHA-256 rút gọn `8ba8712b2c39`. Chạy `python3 -B` với `A1_META=results/a1_meta.json`. `rules/a1_sync.py results/a1_meta.json` đồng bộ 6/6 tab. `rules/kiem_thu.py` đạt 286/286 ca.

## Lệnh và kết quả

| Lệnh hoặc chỉ tiêu | 21/12 LL | 21/12 BL | 22/12 PL | 22/12 LL |
|---|---:|---:|---:|---:|
| Trận / kèo | 3 / 18 | 1 / 6 | 1 / 6 | 1 / 6 |
| `rules/cong_chan.py --ngay $N --giai $G --engine $E --sheet-engine $S --doc-lai $D --ke-hoach $R` | 0 lỗi | 0 lỗi | 0 lỗi | 0 lỗi |
| `khuon/doc_sheet.py aw $D $T/aw.json` · AW khớp | 18/18 | 6/6 | 6/6 | 6/6 |
| `rules/audit.py $T/sheet_engine.json $T/keo.json --phong-do $T/phong_do.json --trong-tai $T/trong_tai.json --hien-thi $T/hien_thi.json` | 0 lỗi | 0 lỗi | 0 lỗi | 0 lỗi |
| Dòng phong độ / trọng tài | 96 / 3 | 28 / 1 | 32 / 1 | 32 / 1 |
| `rules/kiem_lech_tt.py $E` · đúng / đã kiểm | 15/15 | 5/5 | 5/5 | 5/5 |
| `khuon/kiem_du.py --ngay $N --giai $G --mo-phong $T/sim.json` | 0 lỗi | 0 lỗi | 0 lỗi | 0 lỗi |

`$N` là ngày YYYY-MM-DD, `$G` là mã giải. Trong `results/`, `$E` và `$S` là `engine_<dd-mm>.json` và `sheet_engine_<dd-mm>.json`. `$D` là `doc_lai_sau_21-23.json` sau cả hai lượt ghi. `$T` chứa hồ sơ tạm từng ngày/giải và dữ liệu đọc lại từ `rules.cong_chan._mo_phong` với kế hoạch `$R` bằng `[]`.

Kiểm lệch thị trường chạy trên hồ sơ ngày, tách theo giải trong bảng. Cả 4 kèo vượt ngưỡng đều được hạ đúng mục 8. B1 đang chọn 20/12 ở cả ba tab và có đủ ngày cần kiểm trong danh sách.

## Kèo chính (A/B) · Ưu tiên từng trận và TOP theo AY

Giờ Việt Nam, giá theo AY. Dấu — là không có suất. KHÔNG VÀO là trận không có A/B.

| Ngày, giờ | Giải | Trận | Ưu tiên 1 | Ưu tiên 2 |
|---|---|---|---|---|
| 21/12 00:30 | LL | Deportivo Alavés – Elche | B · Elche +0,75 FT @1,83 (AY365) | — |
| 21/12 00:30 | LL | Getafe – Levante | KHÔNG VÀO (AY370) | — |
| 21/12 01:30 | BL | Schalke 04 – Borussia Mönchengladbach | KHÔNG VÀO (AY370) | — |
| 21/12 03:00 | LL | Deportivo A Coruña – Real Madrid | KHÔNG VÀO (AY375) | — |
| 22/12 03:00 | PL | Chelsea – Aston Villa | B · Aston Villa +0,5 FT @1,82 (AY645) | — |
| 22/12 03:00 | LL | Athletic Club – Real Betis | A · Real Betis +0,5 FT @1,98 (AY380) | B · Xỉu 4,5 góc H1 @2,02 (AY383) |

| Khung giờ | TOP 1 | TOP 2 |
|---|---|---|
| 21/12 00:30 | Elche +0,75 FT | — |
| 21/12 01:30 | — | — |
| 21/12 03:00 | — | — |
| 22/12 03:00 | Real Betis +0,5 FT | Athletic Club – Real Betis · Xỉu 4,5 góc H1 |

AY645 PL ghi Aston Villa có nguy cơ xoay tua theo mục 23(b), nên chỉ có Ưu tiên 1.

**Chờ giá** · 21/12 không có. Ngày 22/12 lúc 03:00, LL có 1 kèo **Athletic Club – Real Betis · Thẻ FT** (AX384, tier C).

## Shadow theo dõi (ĐANG THỬ)

Hồ sơ khớp ghi chú C1. Cả 3 kèo chấp góc FT đều từ B xuống C+ theo mục 8, chỉ theo dõi, không có R mặc định.

| Ngày, giờ | Trận | Cửa và giá trong hồ sơ | Lệch thị trường |
|---|---|---|---:|
| 21/12 00:30 | Deportivo Alavés – Elche | Elche +1,5 góc FT @1,833 | 10,0 điểm % |
| 21/12 03:00 | Deportivo A Coruña – Real Madrid | Deportivo A Coruña +3,5 góc FT @1,885 | 9,4 điểm % |
| 22/12 03:00 | Chelsea – Aston Villa | Aston Villa +1,5 góc FT @1,917 | 8,8 điểm % |
