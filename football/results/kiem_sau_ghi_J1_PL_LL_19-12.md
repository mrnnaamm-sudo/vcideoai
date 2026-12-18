# Kiểm sau ghi ngày 19/12/2026 · J1, PL, LL

**ĐẠT · 0 lỗi trên 16 trận, 86 kèo.** Có 9 Ưu tiên, 7 trận không có A/B và 32 kèo chờ giá. Theo 03, đã ghi 15.210 ô, đọc ngược lệch 0, nghiệm thu hiển thị ĐẠT. Lượt kiểm này chỉ dùng bản đọc đã lưu.

Đã đọc toàn văn `rules/quy_chuan.md`, SHA-256 rút gọn **`26ecb6ea8e60`**. Bỏ riêng mục 32(f) trong bộ nhớ cho đúng mã lúc lập kế hoạch `87ea2e9d3a7f`. Codex chạy `gpt-6.3-astra`, mức `high`.

## Lệnh và kết quả

Dùng `A1_META=results/a1_meta.json` và `python3 -B` cho mọi lệnh. `$G` là mã giải, `$D` là thư mục tạm, `$T=$D/$G`. `$D/rong.json` chứa `[]`. Tệp `$T/sheet_engine.json` chỉ giữ giải đang kiểm từ `results/sheet_engine_19-12.json`. Hàm `rules.cong_chan._mo_phong` trích dữ liệu từ bản đọc sau ghi với kế hoạch rỗng.

| Lệnh hoặc đối chiếu | J1 League · J1 | Ngoại hạng Anh · PL | La Liga · LL |
|---|---|---|---|
| Số ô 03 đã ghi | 9.430 | 3.853 | 1.927 |
| `rules/a1_sync.py results/a1_meta.json` | Đồng bộ 6/6 tab | Đồng bộ | Đồng bộ |
| `rules/kiem_thu.py` | Đạt 272/272 ca chung | Đạt | Đạt |
| `rules/cong_chan.py --ngay 2026-12-19 --giai $G --engine results/engine_19-12.json --sheet-engine results/sheet_engine_19-12.json --doc-lai results/doc_lai_sau_J1_PL_LL.json --ke-hoach $D/rong.json` | 50 kèo, 0 lỗi | 24 kèo, 0 lỗi | 12 kèo, 0 lỗi |
| `khuon/doc_sheet.py aw results/doc_lai_sau_J1_PL_LL.json $T/aw.json` so với hai hồ sơ | Khớp 50/50 | Khớp 24/24 | Khớp 12/12 |
| `rules/audit.py $T/sheet_engine.json $T/keo.json --phong-do $T/phong_do.json --trong-tai $T/trong_tai.json --hien-thi $T/hien_thi.json` | 0 lỗi · 320 dòng phong độ, 10 trọng tài | 0 lỗi · 128 và 4 | 0 lỗi · 64 và 2 |
| `rules/kiem_lech_tt.py results/engine_19-12.json` | Đúng 20/20, chặn 0 | Đúng 20/20, chặn 4 | Đúng 10/10, chặn 0 |
| `khuon/kiem_du.py --ngay 2026-12-19 --giai $G --mo-phong $T/sim.json` | Đạt, 0 lỗi | Đạt, 0 lỗi | Đạt, 0 lỗi |

Lệnh kiểm lệch chạy trên 75 kèo có giá hai cửa ngoài thẻ, gồm 25 kèo Bundesliga. Bảng chỉ tính ba giải yêu cầu. PL bị giới hạn tier đúng mục 8 ở dòng 240, 242, 243 và 615.

B1 đang chọn 16/12 ở J1 và 15/12 ở PL, LL. Cả ba danh sách đều có 19/12/2026.

## Kèo chính (A/B) · Ưu tiên và TOP theo AY

Giờ Việt Nam. Mỗi trận có tối đa một Ưu tiên trong lượt này. **KHÔNG VÀO** nghĩa là không có A/B. Dấu — chỉ khung không có TOP.

| Giờ | Giải | Trận | Ưu tiên 1 · giá theo AY | TOP khung | Ô |
|---|---|---|---|---|---|
| 11:00 | J1 | JEF United Chiba – Cerezo Osaka | B · JEF United Chiba 0 FT @1,85 | 1 | AY310 |
| 11:00 | J1 | Kyoto Sanga FC – Fagiano Okayama FC | KHÔNG VÀO | | AY315 |
| 12:00 | J1 | Mito Hollyhock – FC Tokyo | KHÔNG VÀO | — | AY320 |
| 12:00 | J1 | Nagoya Grampus – Sanfrecce Hiroshima | KHÔNG VÀO | — | AY325 |
| 12:30 | J1 | V-Varen Nagasaki – Urawa Red Diamonds | A · V-Varen Nagasaki +0,75 FT @1,89 | 1 | AY335 |
| 12:30 | J1 | Avispa Fukuoka – Shimizu S-Pulse | A · Tài 2 bàn FT @1,93 | 2 | AY331 |
| 13:00 | J1 | Vissel Kobe – Yokohama F.Marinos | B · Yokohama F.Marinos +0,5 FT @1,89 | 1 | AY345 |
| 13:00 | J1 | Kashima Antlers – Tokyo Verdy | B · Tokyo Verdy +0,75 FT @2,10 | 2 | AY340 |
| 14:00 | J1 | Gamba Osaka – Machida Zelvia | B · Xỉu 2,5 bàn FT @1,94 | 1 | AY351 |
| 14:00 | J1 | Kawasaki Frontale – Kashiwa Reysol | KHÔNG VÀO | | AY355 |
| 19:30 | PL | Brentford – Newcastle United | KHÔNG VÀO | — | AY600 |
| 20:00 | LL | Sevilla – Racing Santander | A · Racing Santander +1 FT @2,01 | 1 | AY335 |
| 22:00 | PL | Leeds United – Fulham | B · Fulham +0,5 FT @2,08 | 1 | AY610 |
| 22:00 | PL | Manchester City – Hull City | B · Xỉu 3,5 bàn FT @1,83 | 2 | AY616 |
| 22:00 | PL | AFC Bournemouth – Coventry City | KHÔNG VÀO | | AY605 |
| 22:15 | LL | Valencia – Espanyol | KHÔNG VÀO | — | AY340 |

## Kèo chờ giá theo AX · 32 dòng tier C

- **J1 · 30** — Cả 10 trận J1 liệt kê trên đều chờ cùng 3 thị trường gồm Tài/Xỉu góc FT, Tài/Xỉu góc H1 và chấp góc FT.
- **PL · 0** — Đủ giá 24/24 kèo.
- **LL · 2** — Sevilla – Racing Santander (AX339) và Valencia – Espanyol (AX344) đều chờ Tài/Xỉu thẻ FT.

## Shadow theo dõi (ĐANG THỬ) · 3 kèo

Theo `shadow.ap=true` trong hồ sơ, cả ba từ B xuống C+, ngoài Ưu tiên/TOP và không có R mặc định. J1 không có.

| Giờ | Trận | Kèo theo dõi · giá AY | Lý do hạ |
|---|---|---|---|
| 20:00 | LL · Sevilla – Racing Santander | Xỉu 4,5 góc H1 @1,93 (AY338) | Mục 28 · Sevilla dự kiến nhiều góc |
| 22:00 | PL · AFC Bournemouth – Coventry City | Coventry City +3 góc FT @1,97 (AY241) | Mục 30(c) · Bournemouth dồn ép tạo góc |
| 22:00 | PL · Leeds United – Fulham | Fulham +1,5 góc FT @1,91 (AY242) | Mục 8 · lệch thị trường 9,5 điểm phần trăm |
