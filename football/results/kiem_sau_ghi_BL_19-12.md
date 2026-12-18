# Kiểm sau ghi Bundesliga · 19/12/2026

**ĐẠT · 0 lỗi trên 5 trận, 30 kèo.** Đã đọc toàn văn `rules/quy_chuan.md`, SHA-256 rút gọn `87ea2e9d3a7f`. Theo luồng 03, đã ghi 4.400 ô, đọc ngược lệch 0 và nghiệm thu hiển thị ĐẠT.

**B1** trong bản đọc đang chọn 14/12/2026. Danh sách có 19/12/2026. Các bảng dưới lấy nhãn và giá hiển thị tại AY của các dòng ngày 19/12, giờ Việt Nam.

## Lệnh và kết quả

Các lệnh dùng `A1_META=results/a1_meta.json`. `$D` là thư mục tạm chứa `rong.json` (`[]`), bản trích AW và dữ liệu do `rules.cong_chan._mo_phong` trích từ bản đọc sau ghi với kế hoạch rỗng.

| Lệnh | Kết quả |
|---|---|
| `python3 -B rules/a1_sync.py results/a1_meta.json` | Bộ máy và metadata 6 tab đồng bộ |
| `python3 -B rules/kiem_thu.py` | Đạt 270/270 ca |
| `python3 -B rules/cong_chan.py --ngay 2026-12-19 --giai BL --engine results/engine_19-12.json --sheet-engine results/sheet_engine_19-12.json --doc-lai results/doc_lai_sau_BL.json --ke-hoach $D/rong.json` | 0 lỗi, 30 kèo, 0 ô ghi |
| `python3 -B khuon/doc_sheet.py aw results/doc_lai_sau_BL.json $D/aw.json` | AW226–230 và AW330–354 khớp 30/30 với hai hồ sơ · 0 A, 7 B, 4 C+, 19 C |
| `python3 -B rules/audit.py results/sheet_engine_19-12.json $D/keo.json --phong-do $D/phong_do.json --trong-tai $D/trong_tai.json --hien-thi $D/hien_thi.json` | 0 lỗi trên 30 kèo, 144 dòng phong độ, 5 dòng trọng tài và cấu hình hiển thị |
| `python3 -B rules/kiem_lech_tt.py results/engine_19-12.json` | Đúng A1 trên 25 kèo ngoài thẻ. Quy tắc lệch thị trường hạ B → C+ ở dòng 330, 333 và 229 (lần lượt 9,7, 8,4 và 15,6 điểm phần trăm) |
| `python3 -B khuon/kiem_du.py --ngay 2026-12-19 --giai BL --mo-phong $D/mo_phong.json` | Đủ dữ liệu theo quy chuẩn, 0 lỗi |

## Ưu tiên từng trận theo AY

| Giờ | Trận | Ưu tiên 1 · B | Ưu tiên 2 · B |
|---|---|---|---|
| 02:30 | Bayern München – Werder Bremen | Werder Bremen +4,5 góc FT @1,94 · EV +8,4% (AY226) | — |
| 21:30 | Augsburg – Paderborn | **KHÔNG VÀO** (AY335) | — |
| 21:30 | Bayer Leverkusen – Eintracht Frankfurt | Xỉu 4 bàn FT @1,93 · EV +9,8% (AY341) | Eintracht Frankfurt +1,25 bàn FT @1,97 · EV +7,8% (AY340) |
| 21:30 | Elversberg – Hamburger SV | Tài 3 bàn FT @1,83 · EV +7,3% (AY346) | — |
| 21:30 | Mainz 05 – 1. FC Köln | 1. FC Köln +0,5 bàn FT @1,91 · EV +7,4% (AY350) | Tài 3 bàn FT @1,95 · EV +5,5% (AY351) |

AY228 ghi Eintracht Frankfurt +3 góc FT là B dự phòng vì trận đã đủ hai Ưu tiên.

## TOP khung giờ theo AY

| Giờ | TOP 1 | TOP 2 |
|---|---|---|
| 02:30 | Werder Bremen +4,5 góc FT @1,94 (AY226) | Không có |
| 21:30 | Leverkusen – Frankfurt, Xỉu 4 bàn FT @1,93 (AY341) | Eintracht Frankfurt +1,25 bàn FT @1,97 (AY340) |

**Kèo chờ giá · 0/30.** Cả 30 dòng đều có giá, AX ghi 07:41 ngày 18/12.
