# QUY TRÌNH CHUẨN – PHÂN TÍCH KÈO BÓNG ĐÁ (mọi giải, mọi ngày)

Một quy trình duy nhất, chạy đúng thứ tự, không sửa tay. **Quy trình này KHÔNG chứa quy chuẩn phân tích**: quy chuẩn nằm ở A1 = `rules/quy_chuan.md` và bộ máy `rules/engine.py` + `model.py`. Khuôn chỉ nạp dữ liệu, gọi bộ máy, ghi sheet, chấm kết quả. Sửa quy chuẩn chỉ theo mục 0(i)(j)(k) của A1.

Yêu cầu dạng: *"phân tích kèo <giải> ngày <dd/mm>"* (có thể thêm *"trận <đội>"*) → làm 5 bước dưới đây.
Mã giải: PL, LL, BL, J1, CL, EL (khai báo ở `khuon/giai.py`; giải mới chỉ thêm 1 dòng ở đây, mục 0g).

Cài bộ đọc HTML cho nguồn dự phòng bằng `python3 -m pip install -r khuon/requirements.txt`.

## Bước 0 – Kiểm A1 = bộ máy (bắt buộc, mục 0i)
1. Đọc siêu dữ liệu `quy_chuan_a1` 6 tab (get_spreadsheet, fields `sheets.properties.sheetId`, `sheets.developerMetadata`) → `results/a1_meta.json` dạng `{"100": "<mã>", ...}`.
2. Mọi lệnh dưới đây chạy với `A1_META=results/a1_meta.json`. Lệch → bộ chạy tự DỪNG và báo; báo ngay người dùng, không phân tích.

## Bước 1 – Lên kế hoạch
0. Elo (mục 25): `python3 khuon/elo_moi.py` – cập nhật ClubElo mỗi ngày phân tích (đọc bảng toàn cầu trên clubelo.com vì api.clubelo.com bị ngắt ở proxy). Đội chưa khớp tên → bộ chạy dừng và chỉ tên cần thêm vào `khuon/elo_alias.json`.
1. Giá: chấp/tài xỉu bàn chỉ lấy **Pinnacle** (Odds API, mục 6) → lưu `khuon/gia/<YYYY-MM-DD>/pinnacle_<mã odds>.json`; lần lấy trước (nếu có) đổi tên `..._truoc.json` (mục 14(1)). Odds API có hạn mức – kiểm `x-requests-remaining` (gọi /v4/sports không tốn lượt).
   Khi thiếu tệp Odds API, khuôn tự nạp giá Pinnacle từ Arcadia guest. `pinnacle_web.py <PL|LL|BL|J1|CL|EL> <tệp ra>` lưu HTTP của Odds API, www.pinnacle.com và hai đầu Arcadia trong tệp `*_http.json`. Chỉ ghép giá khi cùng hai đội theo thứ tự nhà/khách và cùng giờ UTC. Thiếu nguồn Pinnacle thì ghi chờ giá. FotMob là nguồn chính của lịch, trận mẫu, xG, H2H, BXH, lực lượng, đội hình và trọng tài. Khi API lỗi, khuôn thử trang công khai và xác minh ID, hai đội, giờ đá trước khi dùng chi tiết trận. ESPN chỉ bù số góc/thẻ còn thiếu ở trận mẫu đã khớp. Tin bổ sung có thể nạp qua `KHUON_LUC_LUONG` theo giải, ngày VN và đội. Bản đọc có `kiem_luc_utc` và mỗi phần tử `players` có `name`, `status` (out/in/unknown), `reason` (injury/suspension/doubt) và `source`. Khi có bằng chứng về mục tiêu, điền `goal` và `sources`. Mục tiêu chưa xác minh vẫn có bối cảnh và nguồn BXH nếu tìm được.
2. Giá người dùng gửi (góc FT, góc H1, thẻ, chấp góc) → `khuon/gia/<ngày>/nguoi_dung.json`:
   `{"PL": {"Arsenal – Manchester City": {"cor": [10.5, 1.90, 1.90], "h1": [4.5, 1.85, 1.95], "card": [4.5, 1.80, 2.00], "chc": [-1.5, 1.95, 1.85]}}}` (mốc chấp góc theo đội nhà; cách đọc kèo người dùng theo mục 30a).
3. Lưu bản đọc thành JSON `valueRanges` của `batchGet`. Đọc CL ở AN150:BI399 và vùng phong độ/trọng tài từ BM. Các tab còn lại dùng AQ150:BL399 và vùng phong độ/trọng tài từ BP. Xem `khuon/giai.py` để lấy cột đầu/cuối. Đọc cả các ô trống đã cấp cho ngày chạy. Có thể lập sơ đồ phụ bằng `python3 khuon/doc_sheet.py so-do doc_lai.json so_do.json`. Đọc B1, nhãn và công thức tràn A5/L5 theo cấu hình hiển thị. Nếu có bản đọc công thức hoặc quy tắc B1, gửi kèm `formulas` dạng {ô: công thức} hoặc `dataValidation` trong khối đọc tương ứng. Khi truyền `--rr-row`, đọc cả vùng đích N:V của bảng RR.
4. Tính chất trận (nếu có thông tin rõ, mục 23c/24): `rules/tinh_chat_<dd-mm>.json`.

## Bước 2 – Phân tích (bộ máy chung)
```
A1_META=results/a1_meta.json python3 -B khuon/chay.py --ngay <YYYY-MM-DD> --giai PL,LL --so-do <so_do.json> --doc-lai <doc_lai.json> [--tran <đội>]
```
Mọi lượt phân tích, chốt và chấm tự gọi `rules/cong_chan.py` trước khi xuất `results/ke_hoach_ghi_*.json`. Cổng kiểm A1 và ca kiểm ý nghĩa, áp kế hoạch vào bản sao ô đã đọc, rồi chạy audit, kiểm lệch thị trường và kiểm đủ. Mục được phép thiếu dữ liệu phải có lý do tại ô tương ứng. Cổng chỉ xuất kế hoạch khi **ĐẠT 0 lỗi**. Mỗi kế hoạch là danh sách `{cell, value}` có tên tab trong địa chỉ A1. Hồ sơ lưu thêm tại `results/ho_so/<YYYY-MM-DD>/<tab>/<mã A1 + phiên bản lượt>`. Có thể thêm `--bien-ban <tệp.json>` để lưu kết quả kỹ thuật cả khi cổng chặn. Nếu bị chặn, lệnh thoát mã 1, báo mục, trận, ô và lý do. Dừng lượt đó và báo lỗi cho 01, không gửi kế hoạch cho 03.

Kiểm lại một kế hoạch có sẵn mà không xuất tệp:
```
A1_META=results/a1_meta.json python3 -B rules/cong_chan.py --ngay <YYYY-MM-DD> --giai J1 --engine <engine.json> --sheet-engine <sheet_engine.json> --doc-lai <doc_lai.json> --ke-hoach <ke_hoach.json>
```

## Bước 3 – Luồng 03 ghi Sheet, worker đọc lại và kiểm
1. Luồng 03 dùng từng ô trong `ke_hoach_ghi_<dd-mm>.json`. Chạy `python3 tools/ghi_sheet_sa.py <kế hoạch>` để đếm trước. Kế hoạch trước trận bỏ qua các cột kết quả và khung công thức A–H.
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
1. Ghi `results/ke_hoach_ghi_ket_qua_<dd-mm>.json` (CL ghi AW:AX, các tab khác ghi AZ:BA). Trận chưa đủ số liệu → 'Chờ số liệu', đặt lịch kiểm lại.
2. Kèo người dùng đã vào thật (tab 'Kèo đã vào'): ghi J (Kết quả), K (diễn biến), L (giờ cập nhật).
3. Sau mỗi lượt chấm, gửi bảng **RÀ SOÁT RR SAU TRẬN** theo mục 26(d) cho luồng 03 ghi vào N:V ở tab 'Tổng kết RR tuần'. Đọc vùng để xác định khối trống và truyền `--rr-row <dòng>` khi lập kế hoạch. Tổng kết tuần 7 phần vẫn chạy theo lịch riêng.

## Bước 5 – Rút bài học (mục 0k)
1. Xem `ung_vien_bai_hoc` trong `results/ket_qua_<dd-mm>.json` (nhóm |z| ≥ 1,5; kèo Ưu tiên/TOP thua).
2. Có nguyên nhân rõ, có số liệu → **cập nhật ngay** theo mục 0(j): mục 14 `rules/quy_chuan.md` + bộ máy + ca kiểm `rules/kiem_thu.py` + `python3 rules/a1_sync.py --ma-muc` (ghim registry) + `python3 -B rules/quet_nguong.py` + ghi A1 lên 6 tab + siêu dữ liệu + đọc ngược toàn văn + `python3 -B rules/doi_chieu.py` + commit. Áp từ lần phân tích kế tiếp, không chấm lại kèo đã đá. Dao động ngẫu nhiên → chỉ ghi nhận.
3. **Cuối tuần** (Tổng kết RR tuần): gộp bài học đã cập nhật + RR tuần thành danh sách review **CHỜ NGƯỜI DÙNG DUYỆT**; chỉ sửa sau khi người dùng báo.

## Không được
- Sửa quy chuẩn ngoài mục 0(j)(k); chỉnh tier bằng tay; dùng giá quy đổi/tự đoán; báo kèo khi bước kiểm chưa ĐẠT; ghi đè cột kết quả hoặc khung công thức A–H.
