# Mẫu lịch chấm 06:07 (chạy một lần, chỉ sáng có trận)

Nam 23/12/2026: "Lịch 6h07 sáng thì hôm nào có trận mới chạy thôi". Lịch chấm hằng ngày đã tắt. Mỗi sáng có trận chờ chấm có đúng một lịch chạy một lần.

## Cách tạo
- KHI NÀO: tạo cùng lúc với lịch chốt T−20 và lịch kèo rung, ngay khi trận được giao phân tích.
- SÁNG NÀO: sáng đầu tiên mà 06:07 giờ VN không sớm hơn giờ đá + 2h15. Trận đá từ 03:53 trở đi (VN) thì để sáng hôm sau. Ví dụ: trận 21:00 26/12 và trận 03:00 27/12 cùng chấm sáng 27/12; trận 04:00 27/12 chấm sáng 28/12.
- KHÔNG TRÙNG: xem danh sách lịch trước. Đã có 'Chấm 06:07 <dd/mm>' cho sáng đó thì thôi, lượt chấm tự gom mọi trận đã đá xong.
- LỊCH: tên 'Chấm 06:07 <dd/mm>', chạy một lần lúc `<YYYY-MM-DD>T06:07:00[Asia/Ho_Chi_Minh]`, gửi vào luồng 02 – Rà soát hiện hành (luồng khác tạo thì đặt đích là phiên luồng 02, hoặc nhắn luồng 02 tạo).
- HẠN: sáng cuối là 31/01/2027 (Nam 25/12 22:08 cho chạy thử tới 31/01, thay hạn 12/01). Sau đó không tạo, chờ Nam.
- Lượt chấm còn kèo 'Chờ số liệu' hoặc trận chưa xong → tạo lượt 06:07 sáng kế tiếp (trong hạn trên). Trận hoãn sang ngày khác thì tạo lịch theo giờ đá mới.

## Nội dung lịch (chép nguyên)
```text
LỊCH CHẤM 06:07 VN, chạy một lần (Nam 23/12/2026: chỉ chạy sáng có trận; hạn sáng 31/01/2027).
1) git fetch origin main, lấy main mới nhất; bash football/tools/khoi_phuc_dang_nhap.sh; kiểm codex login status NGAY và gọi thử một lệnh Codex thật (login status vẫn báo đã đăng nhập khi phiên đã bị thu hồi); mất phiên → báo 01/Nam một dòng. Đọc lại hướng dẫn Project, CLAUDE.md, DIEU_PHOI_CODEX.md mục 2b và 3, A1 hiện hành (quy chuẩn khóa từ 22/12, 9 tab; mục 45 kèo rung; La Liga mục 43/44). Kiểm A1 bằng /mnt/project-files/02_ra_soat/cong_cu/kiem_a1.py + rules/a1_sync.py. A1 lệch → dừng, báo.
2) Tìm mọi trận đã đá xong (giờ đá + 2h15) mà Sheet chưa có kết quả (tools/doc_ban_doc.py đủ CL,EL,PL,LL,BL,SA,PT,NL,J1). Không có (vd hoãn) → báo Nam 1 dòng, dừng (vẫn làm bước 2b nếu có sổ kèo rung chưa chấm).
2b) KÈO RUNG (A1 45(j)) – làm TRƯỚC ket_qua.py: với mỗi ngày có results/rung/<YYYY-MM-DD>.json chưa chấm, chạy python3 -B khuon/rung.py cham --ngay <YYYY-MM-DD> (giao Codex cùng lượt).
3) Codex chấm theo football/khuon/DIEU_PHOI_CODEX.md mục 3 (khuon/ket_qua.py từng ngày, mẫu prompt /mnt/project-files/02_ra_soat/mau_prompt_cham.txt, điền ngày, giải, trận, mã A1 trên main; thư mục /mnt/project-files/cham_<dd-mm>_0607/), chạy env -u GOOGLE_SHEETS_SA_B64 -u GOOGLE_SA_JSON, Codex không sửa mã/quy chuẩn, không ghi Sheet. Cổng ĐẠT 0 lỗi → Claude kiểm cơ bản (6a) → KIỂM CHÉO bằng Anti (Nam 23/12, DIEU_PHOI mục 2c; Claude chạy ngầm, tối đa ~20 phút): python3 -B khuon/anti_viec.py cheo --ngay <YYYY-MM-DD>, có LỆCH thì xử lý theo mục 2c trước khi ghi; có results/anti_viec/<YYYY-MM-DD>_soi.json thì chạy thêm python3 -B khuon/anti_viec.py cham_soi --ngay <YYYY-MM-DD> → luồng 03 ghi + đọc ngược + nghiệm thu.
3b) Có kèo rung A/B: chép sổ đã chấm sang /mnt/project-files/rung/<YYYY-MM-DD>.json, nhắn 03 chạy lại python3 -B tools/ghi_rung.py --ngay <YYYY-MM-DD> --so /mnt/project-files/rung/<YYYY-MM-DD>.json --thuc-hien.
3b2) QUANT B (Nam 28/12 16:00, trận từ 29/12): sau rung.py cham và ket_qua.py, chạy python3 -B rules/quant_b2.py gom, nhắn 03 ghi tab 'Quant B chạy thử' (lệnh ở DIEU_PHOI_CODEX.md mục 4a).
3c) Commit engine, ket_qua_*.json, results/rung/*, results/cau_dao_LL.json, results/la_liga_44_rr.json, results/la_liga_44_tran.json, results/anti_viec/*, results/quant_b.json, results/quant_b2.json, results/quant_b3.json, results/bien_dong.json, results/do_day.json, khuon/gia/<ngày>/anh/ → PR → gộp.
3d) Có trận La Liga: kiểm results/la_liga_44_tran.json và results/la_liga_44_rr.json đã có đủ các trận vừa chấm, đã commit, và không kèo La Liga nào ghi 'thiếu số liệu đội'; sai thì báo Nam một dòng và sửa ngay.
4) Báo Nam MỘT tin: số trận/kèo đã chấm, RR ngày theo từng nhóm tier, vốn = R đề xuất của từng kèo (A1 mục 46, trận từ 24/12; dòng phân tích và 20p trước trận, A/B riêng; đếm đủ cả kèo 0R; số R từng kèo chỉ nêu cho tier B trở lên), RR bản mới lũy kế từ 24/12 (python3 -B rules/r_de_xuat.py, không cộng RR cũ), A/B thắng–thua, mục 35, RR kèo rung và RR ngày đã cộng kèo rung, trạng thái cau_dao.py nếu có La Liga, một dòng "Kiểm chéo: khớp x/y mục" hoặc mục lệch, lỗi. Kèo rung đủ 50 kèo → rung.py bao_cao, báo Nam.
5) Còn kèo chờ số liệu hoặc trận chưa xong → tạo lượt 06:07 sáng kế tiếp theo football/khuon/mau_lich_cham.md (không sau 31/01/2027).
6) KHÔNG báo riêng các phần đang thử (độ tin, điểm đội hình, cờ odds lạ, cờ ăn may, giá chạy, tiêu chí còn yếu, mục 36, ĐX1, La Liga, Quant B): chúng vẫn chạy và ghi số như cũ, Nam nhận MỘT tin chung lúc 09:00 ngày 31/01/2027 ở chat chính (Nam 25/12). RIÊNG Quant B có một mục cuối tin chấm (Nam 28/12 16:01, sửa 29/12 06:46): bảng nhỏ liệt kê TỪNG kèo của ngày, cả kèo T−20 và kèo rung (trận, kèo, giá, kết quả, RR 1R), rồi một dòng RR ngày và cộng dồn x/150 kèo; không có kèo thì ghi không có. NGOẠI LỆ (Nam 28/12): ket_qua.py in 'ĐỦ 50 KÈO TÀI BỊ CÂM' thì chạy `python3 -B rules/soi_tai.py` và báo Nam bảng đó NGAY ở chat chính, không chờ 31/01; in 'ĐỦ 150 TRẬN R THỬ, BÁO NAM' thì làm y vậy với `python3 -B rules/nhan_r.py`; in 'ĐỦ 150 TRẬN GIÁ TỐI THIỂU, BÁO NAM' thì làm y vậy với `python3 -B rules/gia_toi_thieu.py`; in 'ĐỦ 50 KÈO TRÙNG, BÁO NAM' thì làm y vậy với `python3 -B rules/gia_chay.py` (Nam 28/12 21:01). Riêng sáng 31/01/2027: gộp hồ sơ vào main trước 08:45 để tin chung có đủ số; không tạo lịch chấm nào sau lượt này, chờ Nam.
Không tự tổng kết RR tuần (chỉ khi Nam bảo).
```
