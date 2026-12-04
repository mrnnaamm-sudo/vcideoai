# QUY TRÌNH CHUẨN – PHÂN TÍCH KÈO BÓNG ĐÁ (mọi giải, mọi ngày)

Một quy trình duy nhất, chạy đúng thứ tự, không sửa tay. **Quy trình này KHÔNG chứa quy chuẩn phân tích**: quy chuẩn nằm ở A1 = `rules/quy_chuan.md` và bộ máy `rules/engine.py` + `model.py`. Khuôn chỉ nạp dữ liệu, gọi bộ máy, ghi sheet, chấm kết quả. Sửa quy chuẩn chỉ theo mục 0(i)(j)(k) của A1.

Yêu cầu dạng: *"phân tích kèo <giải> ngày <dd/mm>"* (có thể thêm *"trận <đội>"*) → làm 5 bước dưới đây.
Mã giải: PL, LL, BL, J1, CL, EL (khai báo ở `khuon/giai.py`; giải mới chỉ thêm 1 dòng ở đây, mục 0g).

## Bước 0 – Kiểm A1 = bộ máy (bắt buộc, mục 0i)
1. Đọc siêu dữ liệu `quy_chuan_a1` 6 tab (get_spreadsheet, fields `sheets.properties.sheetId`, `sheets.developerMetadata`) → `results/a1_meta.json` dạng `{"100": "<mã>", ...}`.
2. Mọi lệnh dưới đây chạy với `A1_META=results/a1_meta.json`. Lệch → bộ chạy tự DỪNG và báo; báo ngay người dùng, không phân tích.

## Bước 1 – Lên kế hoạch
0. Elo (mục 25): `python3 khuon/elo_moi.py` – cập nhật ClubElo mỗi ngày phân tích (đọc bảng toàn cầu trên clubelo.com vì api.clubelo.com bị ngắt ở proxy). Đội chưa khớp tên → bộ chạy dừng và chỉ tên cần thêm vào `khuon/elo_alias.json`.
1. Giá: chấp/tài xỉu bàn chỉ lấy **Pinnacle** (Odds API, mục 6) → lưu `khuon/gia/<YYYY-MM-DD>/pinnacle_<mã odds>.json`; lần lấy trước (nếu có) đổi tên `..._truoc.json` (mục 14(1)). Odds API có hạn mức – kiểm `x-requests-remaining` (gọi /v4/sports không tốn lượt).
   **HẾT LƯỢT / MẤT NGUỒN → TỰ CHUYỂN NGUỒN THAY THẾ, KHÔNG DỪNG, KHÔNG CHỜ HỎI (người dùng 28/11).** Thứ tự nguồn giá Pinnacle: (1) Odds API; (2) trang Pinnacle công khai – `python3 khuon/pinnacle_web.py <PL|LL|BL|J1|CL|EL> khuon/gia/<ngày>/pinnacle_<mã odds>_web.json <tệp Odds API cũ để khớp tên>` (cùng định dạng Odds API, không cần khóa); (3) chỉ khi cả hai hỏng mới để 'chờ giá' (mục 6). Ghi rõ nguồn và giờ lấy ở cột AX. FotMob là nguồn chính của lịch, trận mẫu, xG, H2H, BXH, lực lượng, đội hình và trọng tài. Khi API trả 401/lỗi, `khuon/fotmob.py` tự đọc `__NEXT_DATA__` trên trang công khai, kiểm đúng ID và lưu `data/fm`. ESPN chỉ bù góc/thẻ còn thiếu ở trận cũ đã khớp. Tin lực lượng bổ sung dùng J.League, Football LAB hoặc tin CLB, có thể nạp hồ sơ đã xác minh qua `KHUON_LUC_LUONG`. AX và CO ghi nguồn, mục thiếu và lý do.
2. Giá người dùng gửi (góc FT, góc H1, thẻ, chấp góc) → `khuon/gia/<ngày>/nguoi_dung.json`:
   `{"PL": {"Arsenal – Manchester City": {"cor": [10.5, 1.90, 1.90], "h1": [4.5, 1.85, 1.95], "card": [4.5, 1.80, 2.00], "chc": [-1.5, 1.95, 1.85]}}}` (mốc chấp góc theo đội nhà; cách đọc kèo người dùng theo mục 30a).
3. Sơ đồ dòng: đọc `AQ150:AR399` của tab giải → lưu `{mã: values}` → `python3 khuon/doc_sheet.py so-do <vào> <so_do.json>`.
   Lưu thêm bản đọc ô dưới dạng mảng `valueRanges` của `batchGet` vào `doc_lai.json` (mỗi phần tử có `range` và `values`, ô trống có thể lược cuối dòng). Đọc `AQ150:BL399` và hai vùng đã cấu hình trong L5 cho phong độ (`BP:CO`) và trọng tài (`BP:BZ`), gồm cả các dòng trống dành cho lượt này. Ví dụ J1 dùng `BP2600:CO3099` và `BP2520:BZ2560`. Chốt/chấm đọc lại bản mới. Khi truyền `--rr-row`, đọc cả vùng đích N:V của bảng RR.
4. Tính chất trận (nếu có thông tin rõ, mục 23c/24): `rules/tinh_chat_<dd-mm>.json`.

## Bước 2 – Phân tích (bộ máy chung)
```
A1_META=results/a1_meta.json python3 -B khuon/chay.py --ngay <YYYY-MM-DD> --giai PL,LL --so-do <so_do.json> --doc-lai <doc_lai.json> [--tran <đội>]
```
Mọi lượt phân tích, chốt và chấm tự gọi `rules/cong_chan.py` trước khi xuất `results/ke_hoach_ghi_*.json`. Cổng kiểm A1 và ca kiểm ý nghĩa, áp kế hoạch vào bản sao ô đã đọc, rồi chạy audit, kiểm lệch thị trường và kiểm đủ. Mục được phép thiếu dữ liệu phải có lý do tại ô tương ứng. Cổng chỉ xuất kế hoạch khi **ĐẠT 0 lỗi**. Nếu bị chặn, lệnh thoát mã 1, báo mục, trận, ô và lý do. Dừng lượt đó và báo lỗi cho 01, không gửi kế hoạch cho 03.

Kiểm lại một kế hoạch có sẵn mà không xuất tệp:
```
A1_META=results/a1_meta.json python3 -B rules/cong_chan.py --ngay <YYYY-MM-DD> --giai J1 --engine <engine.json> --sheet-engine <sheet_engine.json> --doc-lai <doc_lai.json> --ke-hoach <ke_hoach.json>
```

## Bước 3 – Luồng 03 ghi Sheet, worker đọc lại và kiểm
1. Ghi đúng từng vùng trong `ke_hoach_ghi_<dd-mm>.json` (update_values; ô `null` bỏ qua). Không ghi cột AZ:BA, không ghi khung A–H.
   **MỌI tab (PL, LL, BL, J1, CL, EL):** kế hoạch đã gồm phong độ 10 trận và trọng tài, dùng lại dòng của cùng ngày/trận hoặc cấp vùng trống liền nhau trong bản đọc. Trọng tài chưa công bố phải có lý do, cập nhật khi có tên thật. Hết vùng trống thì đọc thêm phạm vi sau khi nới FILTER trong L5 và chạy lại.
   **Ô chọn ngày B1 (mọi tab):** ngày mới phân tích phải có trong danh sách thả xuống của B1 (setDataValidation ONE_OF_LIST, dạng dd/mm/yyyy, giữ các ngày cũ) – thiếu thì thêm ngay khi ghi sheet.
   Đối chiếu checklist 75 mục theo giai đoạn phân tích, chốt, sau trận và cuối tuần. Đọc đầy đủ AS:AY, BB:BJ, BK:BL, BP:CO, BP:BZ và cấu hình hiển thị. `rules/audit.py` kiểm dữ liệu đọc lại, dấu vết FotMob, lý do thiếu, H2H từng kèo, đội hình, lịch, lối đá, trọng tài và Ưu tiên/TOP. `khuon/kiem_du.py` kiểm độ đủ của khối trận và phong độ. Đối chiếu B1, các khối tràn và metadata trên Sheet trước khi nghiệm thu.
2. Chạy `A1_META=results/a1_meta.json python3 -B rules/audit.py results/sheet_engine_<dd-mm>.json <keo_doc_lai.json> --trong-tai <trong_tai.json> --phong-do <phong_do.json> --hien-thi <hien_thi.json>` và `python3 -B rules/kiem_lech_tt.py results/engine_<dd-mm>.json`. Bản mô phỏng của `kiem_du.py --mo-phong` dùng cùng dữ liệu với các khóa `keo`, `phong_do`, `trong_tai`, `hien_thi`. Bản mô phỏng chỉ xác nhận các ô đã áp kế hoạch và bằng chứng có sẵn.
3. **Chỉ báo kèo khi ĐẠT 0 lỗi**: TOP 1–2 mỗi khung giờ, Ưu tiên mỗi trận, kèo KHÔNG VÀO; nói rõ kèo nào đang chờ giá.
4. Chốt 20 phút trước giờ đá cho mọi trận của khung (mục 6, 27f; người dùng 01/12, xác nhận 04/12): lấy đội hình chính thức (FotMob tự cập nhật) + giá mới → chạy lại Bước 2–3 cho cả khung đó qua `chot.py` để xếp chung TOP. Không chỉnh tier tay.
   **Lệnh gộp (tiết kiệm token):** `A1_META=results/a1_meta.json python3 -B khuon/chot.py --ngay <YYYY-MM-DD> --tran PL:<đội>,LL:<đội> --so-do <so_do.json> --doc-lai <doc_lai.json> --nguon 'Pinnacle <dd/mm hh:mm> (pinnacle.com)'` → lấy giá, chạy bộ máy, gộp dòng, ra `results/ke_hoach_ghi_chot_<dd-mm>_<hhmm>.json` (chỉ ô thay đổi) → ghi sheet → đọc AW tab đó → audit + kiem_lech_tt → commit.

## Bước 4 – Sau trận: kết quả + RR
```
A1_META=results/a1_meta.json python3 -B khuon/ket_qua.py --ngay <YYYY-MM-DD> --doc-lai <doc_lai.json> [--giai PL]
```
1. Ghi `results/ke_hoach_ghi_ket_qua_<dd-mm>.json` (cột AZ 'Thực tế', BA 'Kết quả'). Trận chưa đủ số liệu → 'Chờ số liệu', đặt lịch kiểm lại.
2. Kèo người dùng đã vào thật (tab 'Kèo đã vào'): ghi J (Kết quả), K (diễn biến), L (giờ cập nhật).
3. Sau mỗi lượt chấm, gửi bảng **RÀ SOÁT RR SAU TRẬN** theo mục 26(d) cho luồng 03 ghi vào N:V ở tab 'Tổng kết RR tuần'. Đọc vùng để xác định khối trống và truyền `--rr-row <dòng>` khi lập kế hoạch. Tổng kết tuần 7 phần vẫn chạy theo lịch riêng.

## Bước 5 – Rút bài học (mục 0k)
1. Xem `ung_vien_bai_hoc` trong `results/ket_qua_<dd-mm>.json` (nhóm |z| ≥ 1,5; kèo Ưu tiên/TOP thua).
2. Có nguyên nhân rõ, có số liệu → **cập nhật ngay** theo mục 0(j): mục 14 `rules/quy_chuan.md` + bộ máy + ca kiểm `rules/kiem_thu.py` + `python3 rules/a1_sync.py --ma-muc` (ghim registry) + `python3 -B rules/quet_nguong.py` + ghi A1 lên 6 tab + siêu dữ liệu + đọc ngược toàn văn + `python3 -B rules/doi_chieu.py` + commit. Áp từ lần phân tích kế tiếp, không chấm lại kèo đã đá. Dao động ngẫu nhiên → chỉ ghi nhận.
3. **Cuối tuần** (Tổng kết RR tuần): gộp bài học đã cập nhật + RR tuần thành danh sách review **CHỜ NGƯỜI DÙNG DUYỆT**; chỉ sửa sau khi người dùng báo.

## Không được
- Sửa quy chuẩn ngoài mục 0(j)(k); chỉnh tier bằng tay; dùng giá quy đổi/tự đoán; báo kèo khi bước kiểm chưa ĐẠT; ghi đè cột kết quả hoặc khung công thức A–H.
