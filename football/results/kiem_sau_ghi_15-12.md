# Kiểm sau ghi ngày 15/12/2026

Đã đọc toàn văn `rules/quy_chuan.md`. Mã SHA-256 (12 ký tự đầu) là **`59f07fc7a40d`**. Luồng 03 đã ghi **1.406 ô** theo bàn giao. Lượt kiểm sau ghi dùng `results/doc_lai.json`, hai hồ sơ ngày 15/12 và kế hoạch rỗng `[]` trên **2 trận, 12 kèo** của PL và LL. Lượt này thực hiện **0 lượt ghi lên Google Sheet**.

| Lệnh | Kết quả |
|---|---|
| `python3 -B rules/a1_sync.py results/a1_meta.json` | Đồng bộ metadata 6 tab, mã `59f07fc7a40d` |
| `python3 -B rules/kiem_thu.py` | 250/250 ca đạt |
| `A1_META=results/a1_meta.json python3 -B rules/cong_chan.py --ngay 2026-12-15 --giai PL,LL --engine results/engine_15-12.json --sheet-engine results/sheet_engine_15-12.json --doc-lai results/doc_lai.json --ke-hoach <rong.json>` | Đạt 0 lỗi trên 12 kèo với kế hoạch 0 ô |
| `python3 -B khuon/doc_sheet.py aw results/doc_lai.json <aw.json>` | Trích AW của 4 tab có trong bản đọc. Tier khớp 6/6 dòng PL và 6/6 dòng LL của ngày 15/12 |
| `A1_META=results/a1_meta.json python3 -B rules/audit.py results/sheet_engine_15-12.json <keo.json> --phong-do <phong_do.json> --trong-tai <trong_tai.json> --hien-thi <hien_thi.json>` | Đạt 0 lỗi trên 12 kèo, gồm kèo, phong độ, trọng tài và cấu hình hiển thị từ bản đọc |
| `python3 -B rules/kiem_lech_tt.py results/engine_15-12.json` | Chấm đúng A1 trên 10 kèo có giá hai cửa thuộc phạm vi kiểm. Dòng LL226 bị giới hạn từ B xuống C+ vì lệch thị trường 9,7 điểm phần trăm, vượt ngưỡng 8 |
| `A1_META=results/a1_meta.json python3 -B khuon/kiem_du.py --ngay 2026-12-15 --giai PL,LL --mo-phong <mo_phong.json>` | Đạt 0 lỗi với bản đọc và kế hoạch rỗng |

Các tệp tạm cho audit và kiểm độ đủ được trích bằng hàm mô phỏng của cổng chặn. Kết quả hiển thị trong biên bản dựa trên công thức và cấu hình có trong bản đọc.

## Ưu tiên từng trận theo AY

| Giờ VN | Giải | Trận | Ưu tiên 1 | Ưu tiên 2 |
|---|---|---|---|---|
| 03:00 | PL | Hull City – Tottenham Hotspur | Xỉu 2,5 bàn FT @1,93 (B, EV +7,0%) | Hull City +0,75 FT @1,83 (B, EV +5,2%) |
| 03:00 | LL | Espanyol – Celta Vigo | Xỉu 4 góc H1 @1,96 (B, EV +5,8%) | — |

## TOP từng khung giờ theo AY

| Giờ VN | TOP 1 | TOP 2 |
|---|---|---|
| 03:00 | Espanyol – Celta Vigo · Xỉu 4 góc H1 @1,96 (B, EV +5,8%) | Hull City – Tottenham Hotspur · Xỉu 2,5 bàn FT @1,93 (B, EV +7,0%) |

## Kèo chờ giá

| Giờ VN | Giải | Trận | Thị trường | Mốc tham chiếu | Tier |
|---|---|---|---|---|---|
| 03:00 | LL | Espanyol – Celta Vigo | Tài/Xỉu thẻ FT | Xỉu 5,5 | C |
