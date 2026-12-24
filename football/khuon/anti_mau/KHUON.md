# Khuôn dữ liệu Antigravity "anti-1" (A1 mục 33)

Áp cho cả 9 tab: CL, EL, PL, LL, BL, SA, PT, NL, J1. Mỗi tệp JSON là **một giải, một ngày (giờ VN của giờ đá), một giai đoạn**.

- Tên tệp: `football/khuon/anti_goi/<YYYY-MM-DD>/<GIAI>_<truoc|t20>_<HHMM>.json`, ví dụ `CL_truoc_1430.json`, `CL_t20_0025.json`. HHMM là giờ VN lúc thu.
- Kiểm trước khi chuyển: `python3 football/khuon/anti.py kiem <tệp>`. Chỉ chuyển khi in **"CỔNG C33 – ĐẠT 0 lỗi"**.
- Mẫu đúng độ chi tiết: `truoc_mau.json` (Arsenal – Real Madrid, trước trận) và `t20_mau.json` (Real Betis – Como, T−20).
- Không bịa số. Trường không tìm được thì để `null` và thêm vào `thieu` một mục `{"muc": "<đường trường>", "ly_do": "<lý do>"}`. Đường trường bỏ chỉ số, ví dụ `phong_do.khach.xg`, `gia.card`, `trong_tai.mau_12_thang.pen`.
- Thời điểm luôn ở dạng ISO có múi giờ, ví dụ `2026-12-10T03:00:00+07:00`. Giá dùng số thập phân, ví dụ `1.877`. Mốc dùng số, ví dụ `-0.25`.

## Phần đầu tệp

| Trường | Bắt buộc | Ghi chú |
|---|---|---|
| `khuon` | có | luôn `"anti-1"` |
| `giai_doan` | có | `"truoc"` (phân tích trước trận) hoặc `"t20"` (chụp trong 35 phút trước giờ đá) |
| `giai` | có | `CL`, `EL`, `PL`, `LL`, `BL`, `SA` (Serie A), `PT` (Liga Portugal), `NL` (Eredivisie, bỏ thẻ), `J1` |
| `ngay` | có | ngày VN của giờ đá, `YYYY-MM-DD` |
| `thu_luc` | có | thời điểm thu gói |
| `bo_thi_truong` | không | kèo người dùng bỏ, ví dụ `["card"]` (EL 11/12). J1, NL đã tự bỏ thẻ |
| `tran` | có | danh sách trận (mọi trận của giải trong ngày, hoặc đúng danh sách Nam giao) |

## Mỗi trận

| Trường | Nội dung |
|---|---|
| `nha`, `khach`, `gio_da`, `vong`, `san` | tên đội theo FotMob, giờ đá +07:00, vòng, sân (thành phố, sức chứa) |
| `elo` | `{"nha": 2034, "khach": 1995}` theo ClubElo (J1: Elo BXH) |
| `trong_tai` | `ten`, `quoc_tich`, `mau_12_thang` {`tran`, `vang_tb`, `tb_giai`, `do`, `pen`, `loi_tb`}, `mau_theo_giai` [{`pham_vi`, `tran`, `vang_tb`, `do`, `pen`, `loi_tb`}], `to_var`. Chưa công bố: bỏ `ten`, ghi `ly_do_chua_cong_bo` |
| `bxh.nha` / `bxh.khach` | `giai_dang_da` (hạng, T-H-B, bàn, điểm), `vdqg` (hạng, số trận, điểm, khoảng cách), `muc_tieu` (động lực có căn cứ) |
| `lich.nha` / `lich.khach` | `tran_truoc` {`thoi_gian`, `doi_thu`, `giai`, `san`, `ty_so`}, `ngay_nghi` (số ngày, vd 3.15), `tran_ke` {`thoi_gian`, `doi_thu`, `giai`, `cach_ngay`} |
| `doi_hinh` | `trang_thai`: `chinh_thuc` / `du_kien` / `chua_cong_bo`; `du_kien_cong_bo` (giờ). Mỗi đội: `so_do` ("4-2-3-1"); chính thức thì `xi` đủ 11 + `du_bi`; dự kiến thì `nguon_du_kien` [{`nguon`, `so_do`, `xi` 11 người, `khac_biet`}]; `trieu_tap` khi CLB công bố |
| `luc_luong.nha` / `.khach` | danh sách (rỗng nếu đủ quân). Mỗi người: `ten`, `loai` (`injury`/`suspension`/`doubt`/`available`/`illness`/`other`), `trang_thai` (`out` vắng / `unknown` nghi ngờ / `in` sẵn sàng), `ly_do`, `tap_lai`, `mau_thuan` (nguồn nói khác nhau), `du_kien_tro_lai`; treo giò bắt buộc `ap_dung_giai` (án chỉ ở giải quốc nội thì không vắng ở cúp châu Âu) |
| `luc_luong_kiem.nha` / `.khach` | **Chỉ J1, bắt buộc (A1 33(g), cổng C33.13)**: khung lực lượng sau khi rà toàn bộ trang lực lượng – `nhom` (nhóm đã xác nhận: `injury`, `suspension`, `doubt` – đủ cả 3), `nguon` (≥ 2 trang + ngày tin), `thu_luc` (ISO +07:00). Nhóm đã rà mà không có ai = xác nhận không có trường hợp |
| `gia` | danh sách giá. Mỗi dòng: `tt` (`hc` chấp bàn, `tot` tài xỉu bàn, `cor` góc FT, `h1` góc H1, `card` thẻ, `chc` chấp góc), `ky` (`FT`/`H1`), `loai_moc` (`chinh` = mốc chính đang hiển thị, `phu` = mốc phụ), `nha_cai`, `moc`, `cua1`, `gia1`, `cua2`, `gia2`, `thoi_diem`, `quy_tac` (tùy chọn). Chấp: cửa 1 là đội nhà, mốc theo đội nhà. Tài xỉu: cửa 1 là Tài. Mỗi thị trường của giải cần **một mốc chính đủ giá hai cửa cùng nhà cái**, kèm thang mốc phụ |
| `gia_tham_khao` | 1X2, chấp góc H1, chấp thẻ, nhà cái thứ hai… (chỉ đối chiếu) |
| `phong_do.nha` / `.khach` | **15 trận** (trận trước 17/12/2026: 10) VĐQG + C1/EL (J1: ACL), mới nhất trước, không cúp quốc nội, giao hữu, Conference League. Mỗi trận: `thoi_gian`, `giai`, `nhom` (`VĐQG`/`C1`/`EL`/`ACL`), `san` (`Nhà`/`Khách`), `doi_thu`, và các cặp [đội, đối thủ]: `h1`, `ft`, `goc_h1`, `goc_ft`, `vang`, `do`, `xg`, `sut`, `trung_dich`; `ghi_chu_the` |
| `doi_dau` | `tran` [{`thoi_gian`, `giai`, `san`, `chu_nha`, `h1`, `ft` (chủ nhà–khách), `goc_h1`, `goc_ft`, `vang`, `do`}], `giao_huu_bo` (giao hữu để riêng), `do_phu` |
| `thieu` | mục còn thiếu hoặc cần cập nhật sát giờ, mỗi mục có `ly_do` |
| `t20` (chỉ gói t20) | `chup_gia_luc`, `keo_goc` [{`tt`, `moc_goc` (mốc lần phân tích trước), `gia_moc_goc` [cửa 1, cửa 2] ở đúng mốc gốc lúc T−20, `moc_chinh_hien_tai`, `gia_moc_chinh`, `lech`}] cho mọi thị trường của giải |

## Đếm thẻ (A1 mục 12)

Theo luật Pinnacle (Nam 22/12): vàng = 1, đỏ trực tiếp = 2, 1 vàng rồi đỏ trực tiếp = 3, 2 vàng → đỏ = 3 (ghi vàng đầu vào `vang`, thẻ đỏ vào `do`; thẻ vàng thứ hai không ghi thêm vào `vang`). **KHÔNG tính thẻ của người không đang thi đấu: HLV, ban huấn luyện, dự bị trên ghế, cầu thủ đã thay ra ("Coach", "Not on pitch").** Trận có loại thẻ này: không cộng vào `vang`/`do`, ghi rõ ở `ghi_chu_the` và đặt `"da_bo_the_ngoai_san": true`. Thiếu cờ này thì cổng C33.8 chặn.

## Giá (A1 mục 6, 33(d))

Nam chỉ gửi giá khi Anti không tìm được (Nam 11/12). Vì vậy giá Anti tìm được **là giá phân tích** cho cả 6 kèo, trừ kèo Nam đã gửi giá (giá Nam luôn đứng trước).
- Anti phải tìm **nhiều nguồn** để có đủ kèo và giá: Pinnacle trước, rồi các nhà cái khác (bet365, nhà cái châu Á, trang so sánh kèo…). Mỗi nhà cái tìm được ghi một dòng `loai_moc: "chinh"` riêng.
- Bộ máy chọn mốc chính đủ hai cửa cùng một nhà cái, Pinnacle trước, rồi nhà cái khác theo thứ tự trong gói.
- Không tìm được kèo nào ở bất kỳ nguồn nào thì ghi `thieu` (`gia.<mã>` + các nguồn đã thử). Đó là kèo Claude sẽ hỏi Nam gửi giá.

## Phần máy (A1 mục 33(f), Nam 11/12)
`khuon/anti_may.py` dựng sẵn trước khi Anti làm (lệnh `anti.py chay` tự gọi), Anti giữ nguyên, bộ máy ghi đè lại sau lượt Anti:
- `gia` (6 kèo, mốc chính + mọi mốc phụ Pinnacle), `keo_them` (mã: hc_h1, tot_h1, chc_h1, card_hc, ml, ml_h1, card_ml, tt_ban_nha/khach, tt_goc_nha/khach, tt_the_nha/khach; 1X2 có thêm `hoa`), `pinnacle_mo` (thị trường Pinnacle đang mở lúc chụp). Nguồn: một lần gọi Arcadia `leagues/<id>/matchups` + `leagues/<id>/markets/straight`, gồm trận con Corners/Bookings (parentId).
- `phong_do`, `doi_dau` (toàn bộ đối đầu chính thức) từ FotMob `stats.Periods.All/FirstHalf` + sự kiện HT; mỗi dòng có `ma_tran` (FM-<id>).
- `tong_hop`: `nha`/`khach` → `muoi_tran`, `chi_vdqg`, `cung_san`; `doi_dau` → `toan_bo`, `nam_nam`. Máy tính, không sửa tay (C33.12).
- `bxh_may` (BXH tổng/sân nhà/sân khách), `lich_may`, `ma_fotmob`, `may_luc`. Anti chép BXH sân vào `bxh.<đội>.san`.
- Anti bổ sung: `elo.hang_nha`, `elo.hang_khach`, `elo.ce` (xác suất thắng-hòa-thua ClubElo) nếu tìm được.

## Lỗi cổng C33
- C33.11: Pinnacle đang mở kèo (theo `pinnacle_mo`) mà gói thiếu mốc chính Pinnacle. C33.12: thiếu/sai `tong_hop`, thiếu BXH sân nhà/sân khách.

| Mã | Phần |
|---|---|
| C33.0 | đầu tệp |
| C33.1 | định danh trận, Elo |
| C33.2 | thời điểm thu (trước giờ đá; t20 trong 35 phút) |
| C33.3 | trọng tài |
| C33.4 | BXH, mục tiêu, lịch, ngày nghỉ |
| C33.5 | đội hình |
| C33.6 | lực lượng |
| C33.7 | giá |
| C33.8 | phong độ 15 trận (trước 17/12: 10) |
| C33.9 | đối đầu |
| C33.10 | so sánh T−20 |
