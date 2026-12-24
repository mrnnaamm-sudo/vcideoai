---
name: phan-tich-keo
description: Phân tích kèo bóng đá theo quy trình chuẩn của dự án (mọi giải PL, LL, BL, Serie A, Liga Portugal, Eredivisie, J1, C1, EL; mọi ngày) – lên kế hoạch, chạy bộ máy quy chuẩn chung, ghi sheet, bước kiểm, báo kèo; sau trận chấm kết quả, tính RR, đo bộ máy. Dùng khi người dùng nói "phân tích kèo", "chốt kèo", "chấm kết quả", "tính RR", "rút bài học", "đo bộ máy" cho trận/ngày/giải bất kỳ, và khi lịch chốt T−20 hoặc lịch chấm chạy.
---
Skill này chỉ dẫn đường. Quy chuẩn phân tích nằm ở MỘT chỗ: A1 = `football/rules/quy_chuan.md` = bộ máy. Không chép ngưỡng, trọng số hay luật tier vào đây; thấy khác nhau thì A1 đúng.

## Trước mọi việc
1. Lấy `main` mới nhất, đọc `CLAUDE.md` và hướng dẫn Project hiện hành.
2. `bash football/tools/khoi_phuc_dang_nhap.sh`. Codex báo "refresh token was revoked" khi chạy thật, dù `codex login status` ghi đã đăng nhập → chạy ngầm `codex login --device-auth`, gửi Nam đường dẫn và mã.
3. Kiểm A1 = bộ máy: QUY_TRINH Bước 0. Lệch → dừng, báo Nam.

## Việc nào đọc gì
| Việc | Làm theo |
|---|---|
| Phân tích trận chưa đá; Nam gửi giá mới | `football/khuon/QUY_TRINH.md` Bước 0 → 3 |
| Chốt T−20 | `football/khuon/DIEU_PHOI_CODEX.md` mục 2 |
| Kèo rung giờ nghỉ | `football/khuon/DIEU_PHOI_CODEX.md` mục 2b |
| Chấm kết quả, RR ngày | `football/khuon/DIEU_PHOI_CODEX.md` mục 3, `QUY_TRINH.md` Bước 4 |
| RR tuần (chỉ khi Nam bảo) | `football/khuon/DIEU_PHOI_CODEX.md` mục 4, 4a |
| Đo xác suất máy và giá vào | từ `football/`: `python3 -B rules/do_luong.py <từ ngày> <đến ngày>` |

## Ai làm gì
- Anti lấy dữ liệu → Codex chạy bộ máy (`bash football/tools/codex_chay.sh "<nhiệm vụ>"`) → Claude kiểm → luồng 03 ghi Sheet → đọc ngược.
- Codex không sửa quy chuẩn, bộ máy, cổng, ca kiểm. Sau mỗi lượt Codex xem `git status`, có thay đổi ở các tệp đó thì hoàn nguyên.

## Chỉ báo xong khi
- Cổng `rules/cong_chan.py` ĐẠT 0 lỗi, 03 ghi xong, đọc ngược khớp, `rules/audit.py` 0 lỗi.
- Hồ sơ ngày (`results/engine_*`, `sheet_engine_*`, `ho_so/`, sổ La Liga) đã commit và gộp vào `main`.

## Báo Nam
Tiếng Việt, ngắn: kèo A/B xếp ưu tiên chung cả khung, Ưu tiên 1/2 từng trận, R đề xuất của kèo tier B trở lên (dòng `R ĐỀ XUẤT 46`), cuối tin phân tích và tin chốt chép bảng nhỏ `BẢNG R KÈO C+ VÀ C` (mọi kèo C+, C có R trên 0R), mọi kèo có R trên 0R có lý do viết bằng lời (B trở lên ngay dưới kèo, C+/C dưới bảng nhỏ), không EV hay % (DIEU_PHOI_CODEX.md mục 2, DÒNG LÝ DO), trận KHÔNG VÀO, thay đổi so với lần trước, lỗi nếu có. Không sửa tier tay. Không đổi quy chuẩn khi đang khóa (xem đầu `CLAUDE.md`), chỉ sửa lỗi máy.
