# Biên bản nghiệm thu sau ghi v2 — Codex 10

Nghiệm thu tại `/home/user/vcideoai/football` cho bản v2 do luồng 03 ghi. Đã đọc toàn văn `rules/quy_chuan.md`, mã A1 `6713f8cafc5a` (SHA-256 `6713f8cafc5a9dc96a6dde816a7fae4298179e7b1220be4ee7abf7e487765308`).

## Kết quả theo ngày

| Giải và ngày | Số dòng kèo đọc ngược | Cổng kế hoạch rỗng, gồm C06.5 | Audit | Kiểm lệch thị trường | Kiểm độ đủ | Nghiệm thu |
|---|---:|---|---|---|---|---|
| CL 09/12/2026 | 54 | ĐẠT, 0 lỗi | ĐẠT, 0 lỗi | ĐẠT, 0 lỗi · 45 kèo | ĐẠT, 0 lỗi | ĐẠT |
| CL 10/12/2026 | 54 | ĐẠT, 0 lỗi | ĐẠT, 0 lỗi | ĐẠT, 0 lỗi · 45 kèo | ĐẠT, 0 lỗi | ĐẠT |
| EL 11/12/2026 | 108 | ĐẠT, 0 lỗi | ĐẠT, 0 lỗi | ĐẠT, 0 lỗi · 90 kèo | ĐẠT, 0 lỗi | ĐẠT |

Cả 12 lệnh kiểm theo ngày trả mã thoát `0`. Không có lỗi nguyên văn. Cổng xác nhận kế hoạch có 0 ô ghi ở cả ba ngày. Số kèo ở bước kiểm lệch thị trường chỉ tính các kèo thuộc phạm vi của `rules/kiem_lech_tt.py`, tức các thị trường ngoài kèo thẻ có giá và xác suất công bằng.

Bản đọc ghi nhận B1 của CL là `09/12/2026` và B1 của EL là `11/12/2026`. Công thức ở J5 của CL và L5 của EL có chuỗi `TRỌNG TÀI CÁC TRẬN`. Dòng hướng dẫn của `kiem_du.py` vẫn in `phong độ và trọng tài ở L` cho CL. Hai lượt CL đều kết thúc bằng `ĐẠT – 0 lỗi`. Nghiệm thu dùng bản đọc và kế hoạch rỗng theo yêu cầu. Giá trị hiển thị khi chuyển B1 sang 10/12 chưa được kiểm bằng cách đổi ngày trên Sheet.

## Đối chiếu riêng giá Nam gửi

| Giải và ngày | Cột giá | Kèo Nam gửi | Có giá trên Sheet đúng dòng engine | Lệch |
|---|---|---:|---:|---:|
| CL 09/12/2026 | AQ | 54 | 54 | 0 |
| CL 10/12/2026 | AQ | 54 | 54 | 0 |
| EL 11/12/2026 | AT | 90 | 90 | 0 |
| **Tổng** | | **198** | **198** | **0** |

Đối chiếu từng mục trong `khuon/gia/<ngày>/nguoi_dung.json` theo cặp đội và thị trường để tìm duy nhất một dòng engine. Từ bản đọc ngược, kiểm ngày, trận, thị trường và ô giá tại đúng dòng đó. Đồng thời đối chiếu mốc và giá hai cửa trong engine với dữ liệu Nam gửi, rồi so giá Sheet với giá cửa engine chọn. Chi tiết 198 ô nằm trong [doi_chieu_gia.tsv](/tmp/w/codex10_nt/doi_chieu_gia.tsv).

## Lệnh và dấu vết

```sh
export A1_META=/tmp/w/a1_meta.json A1_NOTES=/tmp/w/a1_notes.json PYTHONDONTWRITEBYTECODE=1
python3 -B rules/kiem_thu.py
python3 -B rules/a1_sync.py /tmp/w/a1_meta.json /tmp/w/a1_notes.json
python3 tools/doc_ban_doc.py --giai CL,EL --ra /tmp/w/doc_lai_sau_ghi.json
python3 -B /tmp/w/codex10_nt/tach_ban_doc.py
```

```text
221 ca kiểm ý nghĩa – ĐẠT
ĐỒNG BỘ – mã phiên bản 6713f8cafc5a
10 vùng → /tmp/w/doc_lai_sau_ghi.json
CL 09-12: 54 dòng kèo đọc ngược
CL 10-12: 54 dòng kèo đọc ngược
EL 11-12: 108 dòng kèo đọc ngược
```

Bốn lệnh trên trả mã thoát `0`. Script tách chạy nguyên trạng. Theo biên bản 06, audit dùng kèo và hiển thị trích từ bản đọc, kèm hồ sơ phong độ và trọng tài theo ngày trong `results/phong_do_*` bọc dưới mã giải. `kiem_du.py` dùng tệp mô phỏng trích từ bản đọc mới.

Lệnh theo ngày với `dd` lần lượt là `09`, `10`, `11` và `giai` lần lượt là `CL`, `CL`, `EL`.

```sh
nt=/tmp/w/codex10_nt
python3 -B rules/cong_chan.py --ngay "2026-12-${dd}" --giai "$giai" --engine "results/engine_${dd}-12.json" --sheet-engine "results/sheet_engine_${dd}-12.json" --doc-lai /tmp/w/doc_lai_sau_ghi.json --ke-hoach /tmp/w/rong.json --bien-ban "$nt/cong_${dd}.json"
python3 -B rules/audit.py "results/sheet_engine_${dd}-12.json" "$nt/keo_${dd}.json" --trong-tai "$nt/trong_tai_${dd}.json" --phong-do "$nt/phong_do_${dd}.json" --hien-thi "$nt/hien_thi_${dd}.json"
python3 -B rules/kiem_lech_tt.py "results/engine_${dd}-12.json"
python3 -B khuon/kiem_du.py --ngay "2026-12-${dd}" --giai "$giai" --mo-phong "$nt/sim_${dd}.json"
```

Nhật ký nguyên văn, mã thoát và biên bản JSON của cổng nằm trong `/tmp/w/codex10_nt/`. SHA-256 của bản đọc ngược là `c464ba2f6d683c4204ac052151a53c8848c74fdaaaed19f5e4a108665a7a517a`.

## Git status

`git status --short --untracked-files=all` và SHA-256 của `git diff --binary HEAD` trùng nhau trước và sau nghiệm thu. Chỉ đọc Sheet và lưu đầu ra trong `/tmp/w`.

```text
 M results/engine_09-12.json
 M results/engine_10-12.json
 M results/engine_11-12.json
 M results/ke_hoach_ghi_09-12.json
 M results/ke_hoach_ghi_10-12.json
 M results/ke_hoach_ghi_11-12.json
 M results/sheet_engine_09-12.json
 M results/sheet_engine_10-12.json
 M results/sheet_engine_11-12.json
?? results/ho_so/2026-12-09/CL/6713f8cafc5a-20261208T073758Z-fb2df18372d0/a1_meta.json
?? results/ho_so/2026-12-09/CL/6713f8cafc5a-20261208T073758Z-fb2df18372d0/a1_notes.json
?? results/ho_so/2026-12-09/CL/6713f8cafc5a-20261208T073758Z-fb2df18372d0/doc_lai.json
?? results/ho_so/2026-12-09/CL/6713f8cafc5a-20261208T073758Z-fb2df18372d0/engine.json
?? results/ho_so/2026-12-09/CL/6713f8cafc5a-20261208T073758Z-fb2df18372d0/ke_hoach.json
?? results/ho_so/2026-12-09/CL/6713f8cafc5a-20261208T073758Z-fb2df18372d0/phong_do_CL_09-12.json
?? results/ho_so/2026-12-09/CL/6713f8cafc5a-20261208T073758Z-fb2df18372d0/phong_do_CL_09-12_trong_tai.json
?? results/ho_so/2026-12-09/CL/6713f8cafc5a-20261208T073758Z-fb2df18372d0/sheet_engine.json
?? results/ho_so/2026-12-10/CL/6713f8cafc5a-20261208T073815Z-fe601e7d1a2c/a1_meta.json
?? results/ho_so/2026-12-10/CL/6713f8cafc5a-20261208T073815Z-fe601e7d1a2c/a1_notes.json
?? results/ho_so/2026-12-10/CL/6713f8cafc5a-20261208T073815Z-fe601e7d1a2c/doc_lai.json
?? results/ho_so/2026-12-10/CL/6713f8cafc5a-20261208T073815Z-fe601e7d1a2c/engine.json
?? results/ho_so/2026-12-10/CL/6713f8cafc5a-20261208T073815Z-fe601e7d1a2c/ke_hoach.json
?? results/ho_so/2026-12-10/CL/6713f8cafc5a-20261208T073815Z-fe601e7d1a2c/phong_do_CL_10-12.json
?? results/ho_so/2026-12-10/CL/6713f8cafc5a-20261208T073815Z-fe601e7d1a2c/phong_do_CL_10-12_trong_tai.json
?? results/ho_so/2026-12-10/CL/6713f8cafc5a-20261208T073815Z-fe601e7d1a2c/sheet_engine.json
?? results/ho_so/2026-12-11/EL/6713f8cafc5a-20261208T073356Z-0f9e16594d0d/a1_meta.json
?? results/ho_so/2026-12-11/EL/6713f8cafc5a-20261208T073356Z-0f9e16594d0d/a1_notes.json
?? results/ho_so/2026-12-11/EL/6713f8cafc5a-20261208T073356Z-0f9e16594d0d/doc_lai.json
?? results/ho_so/2026-12-11/EL/6713f8cafc5a-20261208T073356Z-0f9e16594d0d/engine.json
?? results/ho_so/2026-12-11/EL/6713f8cafc5a-20261208T073356Z-0f9e16594d0d/ke_hoach.json
?? results/ho_so/2026-12-11/EL/6713f8cafc5a-20261208T073356Z-0f9e16594d0d/phong_do_EL_11-12.json
?? results/ho_so/2026-12-11/EL/6713f8cafc5a-20261208T073356Z-0f9e16594d0d/phong_do_EL_11-12_trong_tai.json
?? results/ho_so/2026-12-11/EL/6713f8cafc5a-20261208T073356Z-0f9e16594d0d/sheet_engine.json
```
