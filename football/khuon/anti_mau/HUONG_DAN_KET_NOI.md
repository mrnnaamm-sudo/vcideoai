# Hướng dẫn kết nối Antigravity (Anti) vào quy trình phân tích kèo

Cập nhật 11/12/2026. Áp cho cả 6 tab: CL, EL, PL, LL, BL, J1.

## Quy trình sau khi kết nối

1. **Trước trận.** Nam nhắn Anti: `Anti, lấy dữ liệu CL ngày 16/12/2026`. Anti thu gói theo khuôn `anti-1` (chi tiết như hai tệp mẫu Nam gửi). Anti tự kiểm cổng C33 đến khi ĐẠT 0 lỗi, rồi tự đẩy gói lên GitHub (nhánh `anti/du-lieu`).
2. Nam nhắn Claude (chat 01): `Phân tích CL ngày 16/12/2026`. Claude kéo gói về, giao Codex chạy bộ máy. Bộ máy tự nạp gói, không cần chuyển tay. Claude kiểm theo A1 = bộ máy, luồng 03 ghi Sheet, rồi Claude báo Nam.
3. **T−20.** Nam nhắn Anti: `Anti, đặt lịch T−20 ngày 16/12/2026`. Windows tự chạy Anti khoảng 33 phút trước mỗi khung giờ. Anti chụp lại kèo, giá ở đúng mốc đã phân tích, mốc chính mới và đội hình chính thức, rồi đẩy gói t20. Lịch chốt trên cloud chạy đúng 20 phút trước giờ đá: Codex đánh giá lại so với lần phân tích trước, Claude kiểm, 03 ghi Sheet, Claude báo Nam.

Anti không gọi được Claude trên cloud. Vì vậy, ở bước trước trận, Nam vẫn nhắn Claude một câu sau khi Anti xong. Bước T−20 thì tự chạy hết.

## Cài đặt một lần (máy Windows của Nam)

### Bước 1. Cài công cụ
1. **Antigravity**: tải ở trang chính thức `https://antigravity.google` và đăng nhập tài khoản Google. Máy Nam đã có thư mục `.gemini`, có thể đã cài rồi.
2. **Python 3**: tải ở `https://www.python.org/downloads/`. Khi cài, tích **"Add python.exe to PATH"**.
3. **Git for Windows**: tải ở `https://git-scm.com/download/win`.
4. Mở PowerShell, kiểm: `python --version` và `git --version`.

### Bước 2. Tải kho mã riêng cho Anti
Dùng một thư mục riêng cho Anti để không lẫn với việc khác:
```
git clone https://github.com/mrnnaamm-sudo/vcideoai C:\Anti\vcideoai
```
Lần đầu đẩy lên GitHub, Windows sẽ mở cửa sổ đăng nhập GitHub. Đăng nhập tài khoản `mrnnaamm-sudo` là xong.

### Bước 3. Mở kho trong Antigravity
1. Antigravity → **Open Folder** → chọn `C:\Anti\vcideoai`.
2. Anti tự đọc quy tắc ở `GEMINI.md` (gốc kho) và ba kỹ năng trong `.agents/skills/`: `anti-lay-du-lieu`, `anti-t20`, `anti-dat-lich-t20`.
3. Kiểm: hỏi Anti `Liệt kê quy tắc và kỹ năng của dự án này`. Anti phải nêu được ba kỹ năng trên. Nếu chưa thấy, gõ `/skills reload` hoặc mở lại thư mục.

### Bước 4. Quyền chạy lệnh
Vào **Settings → Agent**. Mục quyền chạy lệnh terminal có các chế độ như Request Review / Always Proceed (tên có thể đổi theo phiên bản):
- Khuyên dùng: **Request Review** và thêm `python` và `git` vào danh sách cho phép (allowlist). Anti chạy hai lệnh này không cần bấm duyệt, lệnh khác vẫn hỏi.
- Lịch T−20 chạy không có người bấm duyệt. Vì vậy, `python` và `git` phải nằm trong allowlist.

### Bước 5. Antigravity CLI cho lịch T−20
1. Cài **Antigravity CLI (`agy`)** theo trang `https://antigravity.google/docs/cli`. Kiểm bằng `agy --version`.
2. Đăng nhập một lần: mở PowerShell ở `C:\Anti\vcideoai`, chạy `agy` và làm theo hướng dẫn. Chế độ không giao diện (`agy -p "..."`) dùng lại phiên đăng nhập này.
3. Đặt quyền công cụ của CLI cho phép `python` và `git` (trang Headless mode / CLI reference của Antigravity).

### Bước 6. Chạy thử
1. Trong Anti: `Anti, lấy dữ liệu <giải> ngày <ngày có trận sắp đá> trận <đội nhà>`.
2. Anti phải báo `CỔNG C33 – ĐẠT 0 lỗi` và `Đã đẩy lên nhánh anti/du-lieu`.
3. Nhắn Claude: `Phân tích <giải> ngày <dd/mm/yyyy> trận <đội nhà>`. Claude sẽ báo gói đã nạp và kết quả.
4. Đặt thử lịch: `Anti, đặt lịch T−20 ngày <dd/mm/yyyy>`. Bấm chạy thử một tác vụ trong Task Scheduler khi còn sớm, xem tệp `football\khuon\anti_goi\nhat_ky_t20.txt`.

## Câu lệnh dùng hằng ngày

| Việc | Nhắn ai | Câu |
|---|---|---|
| Thu dữ liệu trước trận | Anti | `Anti, lấy dữ liệu <giải> ngày <dd/mm/yyyy>` (có thể thêm `trận <đội nhà>, …`) |
| Phân tích | Claude (chat 01) | `Phân tích <giải> ngày <dd/mm/yyyy>` |
| Đặt lịch T−20 | Anti | `Anti, đặt lịch T−20 ngày <dd/mm/yyyy>` |
| Gửi giá | Claude (chat 01) | chỉ khi Claude báo kèo Anti không tìm được giá. Giá Nam gửi luôn đứng trước |
| T−20 làm tay | Anti | `Anti, T−20 <giải> <đội nhà>` (trong khoảng 35 đến 25 phút trước giờ đá) |

## Khi có lỗi
- **Anti báo C33 chưa đạt**: Anti tự sửa trường bị báo, tìm thêm nguồn hoặc ghi lý do ở `thieu`, rồi kiểm lại. Không cần Nam làm gì.
- **Đẩy GitHub lỗi đăng nhập**: chạy `git push` một lần trong PowerShell ở `C:\Anti\vcideoai` để đăng nhập lại.
- **Claude báo C33 chặn**: Claude sẽ dán tệp, trận, trường và lý do. Nam chuyển nguyên câu đó cho Anti.
- **Lịch T−20 không chạy**: mở Task Scheduler, xem tác vụ `Anti T20 …` và tệp `nhat_ky_t20.txt`. Máy phải bật và không ngủ lúc đó.
- **Không có gói Anti**: bộ máy vẫn tự lấy dữ liệu như trước, không chặn.

## Tệp trong kho
- `GEMINI.md`: quy tắc cho Anti.
- `.agents/skills/anti-*/SKILL.md`: ba kỹ năng của Anti.
- `football/khuon/anti_mau/KHUON.md`: khuôn dữ liệu chi tiết từng trường.
- `football/khuon/anti_mau/truoc_mau.json`, `t20_mau.json`: hai mẫu chuẩn dựng từ tệp Nam gửi.
- `football/khuon/anti.py`: kiểm (C33), đẩy (`day`), kéo (`lay`), nạp vào bộ máy (`nap`).
