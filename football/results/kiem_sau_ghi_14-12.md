# Kiểm sau ghi ngày 14/12/2026

Mã SHA-256 của quy chuẩn (12 ký tự đầu) **`59f07fc7a40d`**. Luồng 03 đã ghi 2.812 ô theo thông tin bàn giao. Lượt kiểm dùng `results/doc_lai.json` và kế hoạch rỗng `[]` (0 ô thay đổi), trên 4 trận, 24 kèo của PL, LL, BL. Phần hiển thị được kiểm theo công thức và cấu hình có trong bản đọc.

| Lệnh | Kết quả |
|---|---|
| `python3 -B rules/a1_sync.py results/a1_meta.json` | Đồng bộ metadata 6 tab, mã `59f07fc7a40d` |
| `python3 -B rules/kiem_thu.py` | 250/250 ca đạt |
| `A1_META=results/a1_meta.json python3 -B rules/cong_chan.py --ngay 2026-12-14 --giai PL,LL,BL --engine results/engine_14-12.json --sheet-engine results/sheet_engine_14-12.json --doc-lai results/doc_lai.json --ke-hoach <rong.json>` | Đạt 0 lỗi, 24 kèo, 0 ô thay đổi |
| `python3 -B khuon/doc_sheet.py aw results/doc_lai.json <aw.json>` | Trích AW của 4 tab trong bản đọc, tier khớp 24/24 dòng thuộc lượt kiểm |
| `A1_META=results/a1_meta.json python3 -B rules/audit.py results/sheet_engine_14-12.json <keo.json> --phong-do <phong_do.json> --trong-tai <trong_tai.json> --hien-thi <hien_thi.json>` | Đạt 0 lỗi, 24 kèo. Bốn tệp kiểm được trích từ bản đọc |
| `python3 -B rules/kiem_lech_tt.py results/engine_14-12.json` | Đúng A1 trên 20 kèo có giá hai cửa. Ba kèo bị giới hạn do lệch thị trường |
| `A1_META=results/a1_meta.json python3 -B khuon/kiem_du.py --ngay 2026-12-14 --giai PL,LL,BL --mo-phong <mo_phong.json>` | Đạt 0 lỗi với bản đọc và kế hoạch rỗng |

## Ưu tiên từng trận theo AY

| Giờ VN | Giải | Trận | Ưu tiên 1 | Ưu tiên 2 |
|---|---|---|---|---|
| 00:30 | LL | Real Sociedad – Getafe | Getafe +1 FT @1,94 (A, EV +11,3%) | Getafe +2,5 góc FT @1,86 (B, EV +7,5%) |
| 01:30 | BL | Werder Bremen – Bayer Leverkusen | KHÔNG VÀO Ưu tiên/TOP | — |
| 02:00 | PL | Crystal Palace – Manchester United | Tài 3 bàn FT @1,85 (B, EV +8,1%) | Xỉu 4,5 góc H1 @1,92 (B, EV +6,0%) |
| 03:00 | LL | Real Madrid – Osasuna | Xỉu 3,75 bàn FT @1,93 (A, EV +10,2%) | — |

## TOP từng khung giờ theo AY

| Giờ VN | TOP 1 | TOP 2 |
|---|---|---|
| 00:30 | Real Sociedad – Getafe · Getafe +1 FT @1,94 (A) | Real Sociedad – Getafe · Getafe +2,5 góc FT @1,86 (B) |
| 01:30 | — | — |
| 02:00 | Crystal Palace – Manchester United · Tài 3 bàn FT @1,85 (B) | Crystal Palace – Manchester United · Xỉu 4,5 góc H1 @1,92 (B) |
| 03:00 | Real Madrid – Osasuna · Xỉu 3,75 bàn FT @1,93 (A) | — |

## Kèo chờ giá

| Giờ VN | Giải | Trận | Thị trường | Mốc tham chiếu | Tier |
|---|---|---|---|---|---|
| 00:30 | LL | Real Sociedad – Getafe | Tài/Xỉu thẻ FT | Xỉu 5,5 | C |
| 03:00 | LL | Real Madrid – Osasuna | Tài/Xỉu thẻ FT | Xỉu 4,5 | C |
