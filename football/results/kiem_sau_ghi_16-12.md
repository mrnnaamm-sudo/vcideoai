# Kiểm sau ghi J1 ngày 16/12/2026

**ĐẠT 0 lỗi trên 2 trận, 10 kèo.** Đã đọc toàn văn `rules/quy_chuan.md`, SHA-256 (12 ký tự đầu) **`7a6f53463277`**. Theo bàn giao luồng 03, đã ghi 1.366 ô, đọc ngược lệch 0 và nghiệm thu hiển thị ĐẠT.

Lượt kiểm dùng `results/doc_lai.json`, `results/engine_16-12.json`, `results/sheet_engine_16-12.json` và kế hoạch rỗng `[]`. Các tệp audit và mô phỏng được trích từ bản đọc bằng hàm mô phỏng của cổng.

| Lệnh | Kết quả |
|---|---|
| `python3 -B rules/a1_sync.py results/a1_meta.json` | Metadata 6 tab đồng bộ |
| `python3 -B rules/kiem_thu.py` | 262/262 ca đạt |
| `python3 -B rules/cong_chan.py --ngay 2026-12-16 --giai J1 --engine results/engine_16-12.json --sheet-engine results/sheet_engine_16-12.json --doc-lai results/doc_lai.json --ke-hoach rong.json` | ĐẠT 0 lỗi, 10 kèo, kế hoạch 0 ô |
| `python3 -B khuon/doc_sheet.py aw results/doc_lai.json aw.json` | AW300–AW309 khớp 10/10 tier |
| `python3 -B rules/audit.py results/sheet_engine_16-12.json keo.json --phong-do phong_do.json --trong-tai trong_tai.json --hien-thi hien_thi.json` | ĐẠT 0 lỗi trên 10 kèo, gồm phong độ, trọng tài và cấu hình hiển thị |
| `python3 -B rules/kiem_lech_tt.py results/engine_16-12.json` | 4 kèo có giá hai cửa chấm đúng A1. Dòng 301 hạ B → C+ vì lệch 10,5 điểm phần trăm |
| `python3 -B khuon/kiem_du.py --ngay 2026-12-16 --giai J1 --mo-phong mo_phong.json` | ĐẠT 0 lỗi |

## Ưu tiên từng trận theo AY

| Trận | Ưu tiên 1 | Ưu tiên 2 |
|---|---|---|
| Gamba Osaka – Kashiwa Reysol | **KHÔNG VÀO Ưu tiên/TOP**. Xỉu 2,75 bàn FT @2,04 là C+ ½R (AY301) | — |
| Kashima Antlers – Machida Zelvia | **Machida Zelvia 0 FT @2,10**, B, EV +6,2% (AY305) | — |

**TOP khung 17:00 giờ Việt Nam theo AY** · TOP 1 Machida Zelvia 0 FT @2,10, B (AY305). TOP 2 trống.

## Kèo chờ giá

Cả 6 dòng đang ở tier C. Cửa và mốc dưới đây là tham chiếu mô hình trong AY.

| Trận | Tài/Xỉu góc FT | Tài/Xỉu góc H1 | Chấp góc FT |
|---|---|---|---|
| Gamba Osaka – Kashiwa Reysol (302–304) | Xỉu 10,5 | Tài 4,5 | Kashiwa Reysol −1 |
| Kashima Antlers – Machida Zelvia (307–309) | Tài 9,5 | Tài 4,5 | Machida Zelvia +1,5 |
