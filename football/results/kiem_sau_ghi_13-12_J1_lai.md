# Kiểm sau ghi J1 ngày 13/12/2026

**Dừng tại `J1 League!BF269`.** Bản đọc hiển thị `-2`, kế hoạch ghi và hồ sơ ghi `-2,0`. Đây là khác biệt chuỗi hiển thị của mốc chấp góc FT. Hai chuỗi cùng giá trị số nên audit chấp nhận. Đây là ô đầu tiên khác khi so chuỗi với kế hoạch 4.781 ô của luồng 03.

Đã đọc toàn văn `rules/quy_chuan.md`, SHA-256 (12 ký tự đầu) **`bab7ec3f9da1`**. Kiểm 19 trận, 107 kèo trên `results/doc_lai.json` với kế hoạch rỗng `[]`.

| Lệnh | Kết quả |
|---|---|
| `python3 -B rules/a1_sync.py results/a1_meta.json` | Đồng bộ metadata 6 tab |
| `python3 -B rules/kiem_thu.py` | 251/251 ca đạt |
| `python3 -B rules/cong_chan.py --ngay 2026-12-13 --giai PL,LL,BL,J1 --engine … --sheet-engine … --doc-lai … --ke-hoach <rong.json>` | Đạt 0 lỗi, 107 kèo, kế hoạch 0 ô |
| `python3 -B khuon/doc_sheet.py aw results/doc_lai.json <aw.json>` | AW khớp 107/107 dòng (PL 30, LL 24, BL 18, J1 35) |
| `python3 -B rules/audit.py results/sheet_engine_13-12.json <keo.json> --phong-do <phong_do.json> --trong-tai <trong_tai.json> --hien-thi <hien_thi.json>` | Đạt 0 lỗi trên 107 kèo |
| `python3 -B rules/kiem_lech_tt.py results/engine_13-12.json` | Đúng A1 trên 95 kèo có giá hai cửa, 13 kèo bị giới hạn theo mục 8 |
| `python3 -B khuon/kiem_du.py --ngay 2026-12-13 --giai PL,LL,BL,J1 --mo-phong <mo_phong.json>` | Đạt 0 lỗi trên bản đọc với kế hoạch rỗng |
| So PL, LL, BL với bản lưu Git `af5d34d` | Cả hai hồ sơ ngày và toàn bộ 5 vùng đọc mỗi tab giống bản lưu |

Mục Ưu tiên, TOP theo AY và lực lượng của 7 trận J1 chưa được lập bảng vì lượt kiểm dừng ở ô BF269.
