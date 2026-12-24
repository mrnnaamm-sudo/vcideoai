# Hướng dẫn kết nối Antigravity (Anti) vào quy trình phân tích kèo

Cập nhật 11/12/2026. Áp cho cả 9 tab: CL, EL, PL, LL, BL, SA, PT, NL, J1.

Anti chạy **trên cloud 'Phan-tich-A1-Cloud'**, giống Codex. Máy Windows của Nam không cần bật, không cần mở Antigravity. Anti dùng gói Google của Nam (đăng nhập Google), không dùng API trả phí.

## Cài đặt (đã làm 11/12, chỉ lặp lại khi máy cloud dựng mới)
1. Môi trường cloud tự cài Antigravity CLI (`agy`) khi máy dựng mới (setup script: `[ -x "$HOME/.local/bin/agy" ] || (curl -fsSL https://antigravity.google/cli/install.sh | bash)`). Mạng đã mở `antigravity.google`, `accounts.google.com`, `dl.google.com` và máy chủ cập nhật của Antigravity.
2. Đăng nhập: Claude chạy ngầm `agy login --no-browser` rồi gửi Nam đường dẫn Google. Nam mở, chọn tài khoản, dán lại mã cho Claude. Kiểm: `agy login --status`. Giống Codex, máy cloud dựng mới thì phải đăng nhập lại một lần.
3. Hạn mức: `agy usage` (giới hạn 5 giờ và theo tuần của gói Google). Hết hạn mức thì chờ, không tự chuyển sang API trả phí.

## Nam giao trận X ngày Y: ai làm gì

### Lúc phân tích (Nam nhắn "Phân tích <giải> ngày <dd/mm/yyyy>")
1. **Claude** đọc hướng dẫn Project, CLAUDE.md, kiểm A1 9 tab đồng bộ.
2. **Anti** (Claude gọi `python3 -B khuon/anti.py chay <GIAI> <YYYY-MM-DD> truoc [--tran 'Đội nhà']`): tìm web nhiều nguồn, ghi gói khuôn `anti-1` đủ chi tiết như mẫu (Elo, trọng tài, BXH, lịch, XI dự kiến, lực lượng, giá 6 kèo nhiều nhà cái, phong độ 15 trận (trận trước 17/12: 10), đối đầu). Bộ máy kiểm cổng C33, còn lỗi thì đưa lại cho Anti sửa (tối đa 3 vòng). ĐẠT thì gói được chép sang thư mục chung `/mnt/project-files/anti_goi/<ngày>/`.
3. **Codex** chạy bộ máy (`chay.py`, tự nạp gói Anti): giá Anti là giá phân tích khi Nam chưa gửi; lực lượng, XI, mục tiêu từ gói. Codex chạy cổng chặn `rules/cong_chan.py` đến khi ĐẠT 0 lỗi và lập kế hoạch ghi.
4. **Claude** kiểm kế hoạch đúng quy chuẩn = A1 = bộ máy. Kèo thiếu giá thì gom hỏi Nam một lần.
5. **03** ghi Sheet bằng script khóa, đọc ngược, nghiệm thu hiển thị.
6. **Claude** báo Nam một tin: số trận, Ưu tiên, TOP khung giờ, kèo chờ giá.

### Lúc chốt T−20 (tự động, máy Nam tắt cũng chạy)
1. Lịch chốt trên cloud chạy khoảng **T−35**.
2. **Anti** chạy `anti.py chay <GIAI> <ngày> t20 --tran '<Đội nhà>' --phut 10`: chụp giá ở đúng mốc đã phân tích, mốc chính mới, XI chính thức, trọng tài, tin lực lượng mới. Gói phải chụp trong 35 phút trước giờ đá (C33.2).
3. **Codex** chạy `chot.py` (tự nạp gói t20), đánh giá lại so với lần phân tích trước, cổng chặn ĐẠT 0 lỗi.
4. **Claude (02)** kiểm kỹ từng kèo (Nam 23/12/2026, `DIEU_PHOI_CODEX.md` mục 2, dòng KIỂM KỸ), giao **03** ghi + đọc ngược, báo 01, rồi **Claude 01** báo Nam.
5. Anti lỗi hoặc chưa đăng nhập ở máy chạy lịch thì vẫn chốt như cũ (bộ máy tự lấy Pinnacle và FotMob), báo Nam một dòng.

### Việc chạy đều khác (Nam 23/12/2026)
Kiểm chéo kết quả, số liệu trọng tài/Elo cả 9 giải, soi ngược kèo A/B (đang thử): `khuon/anti_viec.py`, cách dùng ở `DIEU_PHOI_CODEX.md` mục 2c. Trên cloud Anti chỉ có tìm kiếm web, không mở được trang, nên mọi số phải kèm câu trích từ kết quả tìm.

## Quyền của Anti
- Model Gemini 4 Hydrogen (High) (`--model gemini-4-hydrogen-high`, settings.json do `tools/khoi_phuc_dang_nhap.sh` ghi). Chạy ở chế độ `--mode accept-edits --sandbox`: chỉ tìm web và ghi tệp được giao. Không chạy shell, không git push, không ghi Sheet, không sửa A1/bộ máy.
- Quy tắc: `GEMINI.md` (gốc kho) và kỹ năng `.agents/skills/anti-lay-du-lieu`, `.agents/skills/anti-t20`.

## Dự phòng: Anti trên Windows
Nếu cần chạy Anti trên máy Nam: mở kho trong Antigravity, nhờ Anti thu gói, rồi `python football/khuon/anti.py day <tệp>` đẩy lên nhánh `anti/du-lieu`. `anti.py lay` trên cloud lấy cả thư mục chung lẫn nhánh này.
