# Bài học đang theo dõi (chưa đưa vào A1)

Cập nhật 04/12/2026 (Claude 01, theo Nam). Nguồn: tệp Codex "5 bài học Codex tự rút, 02–04/12/2026".
Chỉ đưa vào A1 khi có đủ dữ liệu (nhiều trận, RR rõ). Bài đã có trong A1 thì ghi mục tương ứng.

| # | Bài học Codex | Đánh giá | Trạng thái |
|---|---|---|---|
| 1 | Đặt bằng chứng bất lợi mạnh nhất (mẫu cùng sân, độ lớn các lần thua) cạnh nhãn Ưu tiên | Mới 3 cửa (Palace, MU, Madrid), 2 thua 1 thắng. Mẫu cùng sân đã ghi ở mục 31 ("cùng sân x/m"). Chưa đủ dữ liệu để thành quy tắc hạ tier | Theo dõi: gắn cờ khi mẫu cùng sân ≤ 40% mà kèo là Ưu tiên; xét lại khi đủ 30 kèo |
| 2 | Tính lại lợi thế theo giá thực tế lúc quyết định | Đã có: A1 mục 6 (có giá thì chấm lại ngay), mục 8 (hòa vốn = 1/odds giá người dùng), chốt T−20 chấm lại theo giá mới | Đã có trong A1, không bổ sung |
| 3 | Hai TOP cùng phụ thuộc một diễn biến (Xỉu góc H1 + Xỉu góc FT cùng trận) | Mới 1 trận (Barcelona – Atlético). Hợp lý nhưng chưa đủ dữ liệu | Theo dõi: đếm các khung có 2 TOP cùng trận cùng hướng góc; xét lại khi đủ 20 khung |
| 4 | Báo RR Ưu tiên/TOP trước tổng mô hình; tách RR thẻ | Đã có: A1 mục 26(a) báo theo thứ tự TOP → 2 kèo ưu tiên → tier → toàn bộ; mục 29 RR thẻ riêng. Nhận xét "lỗ tập trung ở tier B" mới 1 ngày (03/12) | Thứ tự báo đã có; phần tier B theo dõi ở RR tuần |
| 5 | Nhiều kèo góc cùng thua → rà kỳ vọng tổng góc | Đã có: A1 mục 26 (z ≥ 1,5); trận Tottenham – Fulham chưa chạm ngưỡng | Đã có trong A1, không bổ sung |

## 6. Trần hạ 1 bậc ở lượt chốt T−20 (ĐX1) – CHẠY SONG SONG 14–28/12/2026 (Nam duyệt 14/12)
- Nguồn: rà 16 kèo đổi tier A/B tuần 07–14/12 (/mnt/project-files/rr_tuan_07-14-12/nguyen_nhan_ha_tier.md). Nguyên nhân chính kèo thắng bị hạ: hạ chồng 2–3 bậc trong một lượt chốt (mục 27(f) + mục 8 tính trùng tin đội hình; B rơi thẳng C khi EV < 5%).
- ĐX1: lượt chốt hạ tối đa 1 bậc so với phân tích trước (A→B, B→C+, C+→C); ngoại lệ vẫn hạ thẳng: 14(1) giá đi ngược, 26(e) lệch trụ cột, thiếu nguồn, thiếu/chờ giá, EV lúc chốt < 2%. Gồm ĐX2 (không cộng mục 8 với 27) và ĐX3 (EV 3,5–5% → C+).
- Cách chạy: rules/doi_tier.py tính 'tier nếu áp ĐX1' (tier_dx1) và in dòng 'Song song ĐX1 … CHƯA ÁP' trong mục 35 của báo cáo RR ngày (ket_qua.py) và RR tuần. KHÔNG đổi tier, Sheet, Ưu tiên, TOP, A1.
- Mốc xét: tuần 07–14/12 RR do đổi tier −4,05R → nếu áp ĐX1 −1,86R. Đến 28/12 (hoặc đủ ≥ 30 kèo đổi tier A/B đã chấm) báo Nam; ĐX1 vẫn dương thì đề xuất áp chính thức (sửa đồng bộ A1 = quy chuẩn = bộ máy, mục 0(j)). ĐX4 (giữ ngưỡng 27(f) 0,90; tỷ lệ < 0,75 phải kiểm lại nguồn đội hình) theo dõi cùng đợt.
