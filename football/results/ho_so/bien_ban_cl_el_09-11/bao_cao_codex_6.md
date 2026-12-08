# Biên bản nghiệm thu sau ghi — Codex 06

Thư mục chạy `/home/user/vcideoai/football`. Đã đọc lại toàn văn `rules/quy_chuan.md`, mã `673be51ba471` (SHA-256 `673be51ba471d8297c6af139bccda5864de74375e6b5664ca313ce1e671d0889`), và đối chiếu lệnh kiểm từng ngày với biên bản 5.

| Ngày | Kèo kiểm | Cổng kế hoạch rỗng | Audit | Kiểm lệch thị trường | Kiểm độ đủ | Nghiệm thu |
|---|---:|---|---|---|---|---|
| CL 09/12/2026 | 54 | ĐẠT, 0 lỗi | ĐẠT, 0 lỗi | ĐẠT, 0 lỗi | ĐẠT, 0 lỗi | ĐẠT |
| CL 10/12/2026 | 54 | ĐẠT, 0 lỗi | ĐẠT, 0 lỗi | ĐẠT, 0 lỗi | ĐẠT, 0 lỗi | ĐẠT |
| EL 11/12/2026 | 108 | ĐẠT, 0 lỗi | ĐẠT, 0 lỗi | ĐẠT, 0 lỗi | ĐẠT, 0 lỗi | ĐẠT |

Audit của cả hai ngày CL đều trả về 0 lỗi. Bản đọc mới xác nhận công thức có chuỗi `TRỌNG TÀI CÁC TRẬN` ở `J5` của CL và `L5` của EL. Ô `L5` của CL hiển thị `Ngày lịch sử`. B1 lúc đọc là `09/12/2026` ở CL và `11/12/2026` ở EL. Các lượt kiểm theo ngày dùng kế hoạch rỗng và dữ liệu trích từ bản đọc theo cách của biên bản 5.

Dòng hướng dẫn của `khuon/kiem_du.py` vẫn in nguyên văn `phong độ và trọng tài ở L` cho CL. Đây là chuỗi cố định ở dòng 171. Cả hai lượt kiểm CL đều trả mã 0 và `ĐẠT – 0 lỗi`.

## Kiểm bộ máy và đọc ngược

```sh
python3 -B rules/kiem_thu.py
```

Mã thoát `0`.

```text
217 ca kiểm ý nghĩa – ĐẠT
```

```sh
python3 -B rules/a1_sync.py /tmp/w/a1_meta.json /tmp/w/a1_notes.json
```

Mã thoát `0`.

```text
ĐỒNG BỘ – mã phiên bản 673be51ba471
```

```sh
PYTHONDONTWRITEBYTECODE=1 python3 tools/doc_ban_doc.py --giai CL,EL --ra /tmp/w/doc_lai_sau_ghi.json
```

Mã thoát `0`.

```text
10 vùng → /tmp/w/doc_lai_sau_ghi.json
```

```sh
printf '[]\n' > /tmp/w/rong.json
python3 -B /tmp/w/codex5_nghiem_thu/tach_ban_doc.py
```

Mã thoát `0`.

```text
CL 09-12: 54 dòng kèo đọc ngược
CL 10-12: 54 dòng kèo đọc ngược
EL 11-12: 108 dòng kèo đọc ngược
```

Đầu vào phong độ và trọng tài cho audit dùng hai tệp `results/phong_do_*` theo ngày, bọc dưới khóa mã giải như biên bản 5. `kiem_du.py` dùng tệp mô phỏng trích từ bản đọc mới. Nhật ký đầy đủ của các lệnh nằm trong `/tmp/w/codex6_nghiem_thu/`.

## CL 09/12/2026

### Cổng kế hoạch rỗng

```sh
A1_META=/tmp/w/a1_meta.json python3 -B rules/cong_chan.py --ngay 2026-12-09 --giai CL --engine results/engine_09-12.json --sheet-engine results/sheet_engine_09-12.json --doc-lai /tmp/w/doc_lai_sau_ghi.json --ke-hoach /tmp/w/rong.json
```

Mã thoát `0`.

```text
CỔNG ĐẠT – 0 lỗi • 09/12/2026 • 54 kèo
```

### Audit

```sh
A1_META=/tmp/w/a1_meta.json python3 -B rules/audit.py results/sheet_engine_09-12.json /tmp/w/codex5_nghiem_thu/keo_09.json --trong-tai /tmp/w/codex5_nghiem_thu/trong_tai_09.json --phong-do /tmp/w/codex5_nghiem_thu/phong_do_09.json --hien-thi /tmp/w/codex5_nghiem_thu/hien_thi_09.json
```

Mã thoát `0`.

```text
ĐẠT – 0 lỗi 54 kèo
```

### Kiểm lệch thị trường

```sh
python3 -B rules/kiem_lech_tt.py results/engine_09-12.json
```

Mã thoát `0`.

```text
Đã kiểm 45 kèo có giá hai cửa (45 sau khi áp, 0 trước khi áp – giữ nguyên).
Nhóm: bị chặn 12 • A/B giữ (lệch ≤ 8) 1 • sát ngưỡng 6–8 điểm 0
ĐÚNG – quy tắc lệch thị trường chấm đúng A1 ở mọi kèo sau khi áp.
```

### Kiểm độ đủ

```sh
python3 -B khuon/kiem_du.py --ngay 2026-12-09 --giai CL --mo-phong /tmp/w/codex5_nghiem_thu/sim_09.json
```

Mã thoát `0`.

```text
=== VÙNG SHEET PHẢI ĐỌC LẠI (B1 = 09/12/2026) ===
Champions League: B1, AN150:AV2199, AY150:BI2199, TOP/Ưu tiên, phong độ và trọng tài ở L
ĐẠT – 0 lỗi
```

## CL 10/12/2026

### Cổng kế hoạch rỗng

```sh
A1_META=/tmp/w/a1_meta.json python3 -B rules/cong_chan.py --ngay 2026-12-10 --giai CL --engine results/engine_10-12.json --sheet-engine results/sheet_engine_10-12.json --doc-lai /tmp/w/doc_lai_sau_ghi.json --ke-hoach /tmp/w/rong.json
```

Mã thoát `0`.

```text
CỔNG ĐẠT – 0 lỗi • 10/12/2026 • 54 kèo
```

### Audit

```sh
A1_META=/tmp/w/a1_meta.json python3 -B rules/audit.py results/sheet_engine_10-12.json /tmp/w/codex5_nghiem_thu/keo_10.json --trong-tai /tmp/w/codex5_nghiem_thu/trong_tai_10.json --phong-do /tmp/w/codex5_nghiem_thu/phong_do_10.json --hien-thi /tmp/w/codex5_nghiem_thu/hien_thi_10.json
```

Mã thoát `0`.

```text
ĐẠT – 0 lỗi 54 kèo
```

### Kiểm lệch thị trường

```sh
python3 -B rules/kiem_lech_tt.py results/engine_10-12.json
```

Mã thoát `0`.

```text
Đã kiểm 40 kèo có giá hai cửa (40 sau khi áp, 0 trước khi áp – giữ nguyên).
Nhóm: bị chặn 6 • A/B giữ (lệch ≤ 8) 7 • sát ngưỡng 6–8 điểm 2
ĐÚNG – quy tắc lệch thị trường chấm đúng A1 ở mọi kèo sau khi áp.
```

### Kiểm độ đủ

```sh
python3 -B khuon/kiem_du.py --ngay 2026-12-10 --giai CL --mo-phong /tmp/w/codex5_nghiem_thu/sim_10.json
```

Mã thoát `0`.

```text
=== VÙNG SHEET PHẢI ĐỌC LẠI (B1 = 10/12/2026) ===
Champions League: B1, AN150:AV2199, AY150:BI2199, TOP/Ưu tiên, phong độ và trọng tài ở L
ĐẠT – 0 lỗi
```

## EL 11/12/2026

### Cổng kế hoạch rỗng

```sh
A1_META=/tmp/w/a1_meta.json python3 -B rules/cong_chan.py --ngay 2026-12-11 --giai EL --engine results/engine_11-12.json --sheet-engine results/sheet_engine_11-12.json --doc-lai /tmp/w/doc_lai_sau_ghi.json --ke-hoach /tmp/w/rong.json
```

Mã thoát `0`.

```text
CỔNG ĐẠT – 0 lỗi • 11/12/2026 • 108 kèo
```

### Audit

```sh
A1_META=/tmp/w/a1_meta.json python3 -B rules/audit.py results/sheet_engine_11-12.json /tmp/w/codex5_nghiem_thu/keo_11.json --trong-tai /tmp/w/codex5_nghiem_thu/trong_tai_11.json --phong-do /tmp/w/codex5_nghiem_thu/phong_do_11.json --hien-thi /tmp/w/codex5_nghiem_thu/hien_thi_11.json
```

Mã thoát `0`.

```text
ĐẠT – 0 lỗi 108 kèo
```

### Kiểm lệch thị trường

```sh
python3 -B rules/kiem_lech_tt.py results/engine_11-12.json
```

Mã thoát `0`.

```text
Đã kiểm 70 kèo có giá hai cửa (70 sau khi áp, 0 trước khi áp – giữ nguyên).
Nhóm: bị chặn 23 • A/B giữ (lệch ≤ 8) 1 • sát ngưỡng 6–8 điểm 1
ĐÚNG – quy tắc lệch thị trường chấm đúng A1 ở mọi kèo sau khi áp.
```

### Kiểm độ đủ

```sh
python3 -B khuon/kiem_du.py --ngay 2026-12-11 --giai EL --mo-phong /tmp/w/codex5_nghiem_thu/sim_11.json
```

Mã thoát `0`.

```text
=== VÙNG SHEET PHẢI ĐỌC LẠI (B1 = 11/12/2026) ===
Europa League: B1, AQ150:AY2199, BB150:BL2199, TOP/Ưu tiên, phong độ và trọng tài ở L
ĐẠT – 0 lỗi
```

## Lỗi nguyên văn

Tất cả lệnh kiểm trả mã thoát 0. Không có lỗi.

## Git status

`git status --short --untracked-files=all` và `git diff --binary HEAD` giống nhau trước và sau nghiệm thu. Bốn tệp đang sửa đã có trong trạng thái ban đầu. Các lệnh chỉ đọc Sheet và chỉ ghi tệp đầu ra vào `/tmp/w`.

```text
 M elo/elo_all.json
 M khuon/giai.py
 M rules/kiem_thu.py
 M rules/noi_dung.py
?? khuon/gia/2026-12-09/nguoi_dung.json
?? khuon/gia/2026-12-10/nguoi_dung.json
?? khuon/gia/2026-12-11/nguoi_dung.json
?? results/engine_09-12.json
?? results/engine_10-12.json
?? results/engine_11-12.json
?? results/ho_so/2026-12-09/CL/673be51ba471-20261208T064836Z-d123ac7557f6/a1_meta.json
?? results/ho_so/2026-12-09/CL/673be51ba471-20261208T064836Z-d123ac7557f6/doc_lai.json
?? results/ho_so/2026-12-09/CL/673be51ba471-20261208T064836Z-d123ac7557f6/engine.json
?? results/ho_so/2026-12-09/CL/673be51ba471-20261208T064836Z-d123ac7557f6/ke_hoach.json
?? results/ho_so/2026-12-09/CL/673be51ba471-20261208T064836Z-d123ac7557f6/phong_do_CL_09-12.json
?? results/ho_so/2026-12-09/CL/673be51ba471-20261208T064836Z-d123ac7557f6/phong_do_CL_09-12_trong_tai.json
?? results/ho_so/2026-12-09/CL/673be51ba471-20261208T064836Z-d123ac7557f6/sheet_engine.json
?? results/ho_so/2026-12-10/CL/673be51ba471-20261208T070542Z-f5d0969c72ca/a1_meta.json
?? results/ho_so/2026-12-10/CL/673be51ba471-20261208T070542Z-f5d0969c72ca/doc_lai.json
?? results/ho_so/2026-12-10/CL/673be51ba471-20261208T070542Z-f5d0969c72ca/engine.json
?? results/ho_so/2026-12-10/CL/673be51ba471-20261208T070542Z-f5d0969c72ca/ke_hoach.json
?? results/ho_so/2026-12-10/CL/673be51ba471-20261208T070542Z-f5d0969c72ca/phong_do_CL_10-12.json
?? results/ho_so/2026-12-10/CL/673be51ba471-20261208T070542Z-f5d0969c72ca/phong_do_CL_10-12_trong_tai.json
?? results/ho_so/2026-12-10/CL/673be51ba471-20261208T070542Z-f5d0969c72ca/sheet_engine.json
?? results/ho_so/2026-12-11/EL/673be51ba471-20261208T070100Z-deba58616f6d/a1_meta.json
?? results/ho_so/2026-12-11/EL/673be51ba471-20261208T070100Z-deba58616f6d/doc_lai.json
?? results/ho_so/2026-12-11/EL/673be51ba471-20261208T070100Z-deba58616f6d/engine.json
?? results/ho_so/2026-12-11/EL/673be51ba471-20261208T070100Z-deba58616f6d/ke_hoach.json
?? results/ho_so/2026-12-11/EL/673be51ba471-20261208T070100Z-deba58616f6d/phong_do_EL_11-12.json
?? results/ho_so/2026-12-11/EL/673be51ba471-20261208T070100Z-deba58616f6d/phong_do_EL_11-12_trong_tai.json
?? results/ho_so/2026-12-11/EL/673be51ba471-20261208T070100Z-deba58616f6d/sheet_engine.json
?? results/ke_hoach_ghi_09-12.json
?? results/ke_hoach_ghi_10-12.json
?? results/ke_hoach_ghi_11-12.json
?? results/phong_do_CL_09-12.json
?? results/phong_do_CL_09-12_trong_tai.json
?? results/phong_do_CL_10-12.json
?? results/phong_do_CL_10-12_trong_tai.json
?? results/phong_do_EL_11-12.json
?? results/phong_do_EL_11-12_trong_tai.json
?? results/pinnacle_soccer_uefa_champs_league_09-12_arcadia.json
?? results/pinnacle_soccer_uefa_champs_league_09-12_arcadia_http.json
?? results/pinnacle_soccer_uefa_europa_league_11-12_arcadia.json
?? results/pinnacle_soccer_uefa_europa_league_11-12_arcadia_http.json
?? results/sheet_engine_09-12.json
?? results/sheet_engine_10-12.json
?? results/sheet_engine_11-12.json
```
