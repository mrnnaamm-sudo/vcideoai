# Kiểm sau ghi ngày 13/12/2026

Mã SHA-256 của quy chuẩn (12 ký tự đầu) **`59f07fc7a40d`**. Kiểm 19 trận, 107 kèo của PL, LL, BL và J1 trên `results/doc_lai.json` bằng kế hoạch rỗng `[]`.

Luồng 03 báo đã ghi **13.217 ô** và đối chiếu ngược **0 lệch**. Lượt kiểm này dùng **0 ô thay đổi** và kiểm bằng chứng hiển thị có sẵn trong bản đọc.

| Lệnh | Kết quả |
|---|---|
| `python3 -B rules/a1_sync.py results/a1_meta.json` | Đồng bộ 6 tab theo metadata |
| `python3 -B rules/kiem_thu.py` | 249 ca đạt |
| `A1_META=results/a1_meta.json python3 -B rules/cong_chan.py --ngay 2026-12-13 --giai PL,LL,BL,J1 --engine results/engine_13-12.json --sheet-engine results/sheet_engine_13-12.json --doc-lai results/doc_lai.json --ke-hoach <rỗng.json>` | Đạt 0 lỗi, 107 kèo, 0 ô trong kế hoạch kiểm |
| `python3 -B khuon/doc_sheet.py aw results/doc_lai.json <aw.json>` | Trích AW 4 tab (2.050 dòng mỗi tab); khớp tier bộ máy ở 107/107 dòng của ngày |
| `A1_META=results/a1_meta.json python3 -B rules/audit.py results/sheet_engine_13-12.json <keo.json> --phong-do <phong_do.json> --trong-tai <trong_tai.json> --hien-thi <hien_thi.json>` | Đạt 0 lỗi trên 107 kèo; các tệp kiểm được trích từ bản đọc |
| `python3 -B rules/kiem_lech_tt.py results/engine_13-12.json` | Đúng A1 trên 95 kèo thuộc phạm vi kiểm có giá hai cửa; 13 kèo bị giới hạn do lệch thị trường |
| `python3 -B khuon/kiem_du.py --ngay 2026-12-13 --giai PL,LL,BL,J1 --mo-phong <mo_phong.json>` | Đạt 0 lỗi với bản đọc và kế hoạch rỗng |

## Ưu tiên từng trận theo AY

| Giờ VN | Giải | Trận | Ưu tiên 1 | Ưu tiên 2 |
|---|---|---|---|---|
| 00:30 | BL | Borussia Mönchengladbach – Eintracht Frankfurt | Tài 4,5 góc H1 @1,77 (B, EV +5,8%) | — |
| 00:30 | LL | Málaga – Barcelona | Xỉu 4 bàn FT @2,02 (B, EV +6,8%) | — |
| 00:30 | PL | Manchester City – Chelsea | KHÔNG VÀO | — |
| 03:00 | LL | Real Betis – Racing Santander | Xỉu 3,75 bàn FT @1,94 (A, EV +12,4%) | Xỉu 5 góc H1 @1,94 (B, EV +6,5%) |
| 11:00 | J1 | Yokohama F.Marinos – V-Varen Nagasaki | KHÔNG VÀO | — |
| 12:00 | J1 | Fagiano Okayama FC – Kashiwa Reysol | KHÔNG VÀO | — |
| 12:00 | J1 | Kyoto Sanga FC – JEF United Chiba | KHÔNG VÀO | — |
| 12:00 | J1 | Sanfrecce Hiroshima – Kashima Antlers | KHÔNG VÀO | — |
| 13:00 | J1 | Avispa Fukuoka – FC Tokyo | KHÔNG VÀO | — |
| 13:00 | J1 | Nagoya Grampus – Mito Hollyhock | KHÔNG VÀO | — |
| 13:00 | J1 | Urawa Red Diamonds – Kawasaki Frontale | KHÔNG VÀO | — |
| 20:00 | LL | Atlético Madrid – Valencia | KHÔNG VÀO | — |
| 21:00 | PL | Arsenal – AFC Bournemouth | KHÔNG VÀO | — |
| 21:00 | PL | Brighton & Hove Albion – Everton | Xỉu 2,75 bàn FT @1,98 (B, EV +6,0%) | — |
| 21:00 | PL | Sunderland – Nottingham Forest | KHÔNG VÀO | — |
| 21:30 | BL | Mainz 05 – Freiburg | Freiburg +0,25 FT @1,81 (B, EV +6,8%) | — |
| 22:15 | LL | Deportivo A Coruña – Athletic Club | KHÔNG VÀO | — |
| 23:30 | BL | Hoffenheim – Bayern München | KHÔNG VÀO | — |
| 23:30 | PL | Coventry City – Aston Villa | Coventry City +0,5 FT @1,89 (B, EV +10,0%) | — |

## TOP từng khung giờ theo AY

| Giờ VN | TOP 1 | TOP 2 |
|---|---|---|
| 00:30 | Borussia Mönchengladbach – Eintracht Frankfurt — Tài 4,5 góc H1 @1,77 (B, EV +5,8%) | Málaga – Barcelona — Xỉu 4 bàn FT @2,02 (B, EV +6,8%) |
| 03:00 | Real Betis – Racing Santander — Xỉu 3,75 bàn FT @1,94 (A, EV +12,4%) | Real Betis – Racing Santander — Xỉu 5 góc H1 @1,94 (B, EV +6,5%) |
| 11:00 | — | — |
| 12:00 | — | — |
| 13:00 | — | — |
| 20:00 | — | — |
| 21:00 | Brighton & Hove Albion – Everton — Xỉu 2,75 bàn FT @1,98 (B, EV +6,0%) | — |
| 21:30 | Mainz 05 – Freiburg — Freiburg +0,25 FT @1,81 (B, EV +6,8%) | — |
| 22:15 | — | — |
| 23:30 | Coventry City – Aston Villa — Coventry City +0,5 FT @1,89 (B, EV +10,0%) | — |

## Kèo chờ giá

| Giờ VN | Giải | Trận | Thị trường | Mốc tham chiếu | Tier |
|---|---|---|---|---|---|
| 20:00 | LL | Atlético Madrid – Valencia | Tài/Xỉu thẻ FT | Tài 4,5 | C |
| 22:15 | LL | Deportivo A Coruña – Athletic Club | Tài/Xỉu thẻ FT | Tài 4,5 | C |
