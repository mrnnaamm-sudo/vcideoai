"""BẢNG ĐỐI CHIẾU A1 ↔ BỘ MÁY. Mỗi mục trong A1 (rules/quy_chuan.md) phải có đúng 1 dòng ở đây và ngược lại.
loai: 'cham' = bộ máy chấm (engine.grade ghi bước kiểm có mã 'buoc'), 'mo_hinh' = model.py, 'du_lieu' = khâu nạp dữ liệu (run_day + kiểm đầu vào),
'xep' = engine.rank, 'trinh_bay' = khuôn ghi sheet (run_day), 'quy_trinh' = việc theo lịch (chốt kèo / chấm kết quả / tổng kết).
thi_truong: những thị trường bắt buộc phải có bước kiểm này trong dòng 'Đã kiểm quy chuẩn'."""
# Mục 0(h): DANH SÁCH THỊ TRƯỜNG. 'chinh_thuc' = đã tích hợp đủ 4 nơi, được chấm/xếp/báo; 'cho_tich_hop' = kèo mới đang thêm: chỉ lưu giá, KHÔNG chấm, KHÔNG Ưu tiên/TOP, KHÔNG tính RR.
MARKETS={'hc':('Chấp bàn FT','chinh_thuc'),'tot':('Tài/Xỉu bàn FT','chinh_thuc'),'cor':('Góc FT','chinh_thuc'),'h1':('Góc H1','chinh_thuc'),
         'card':('Thẻ FT','chinh_thuc'),'chc':('Chấp góc FT','chinh_thuc'),
         # mục 39 (Nam 21/12, "/#"): kèo mở rộng theo mục 0(h)
         'btts':('BTTS FT','chinh_thuc'),'tgn':('Góc đội nhà FT','chinh_thuc'),'tgk':('Góc đội khách FT','chinh_thuc'),
         'hc_h1':('Chấp bàn H1','chinh_thuc'),'tot_h1':('Tài/Xỉu bàn H1','chinh_thuc')}
def official(mk): return MARKETS.get(mk,(None,'cho_tich_hop'))[1]=='chinh_thuc'
# Mã phiên bản A1 mà bộ máy đang áp (rules/a1_sync.py). Chỉ đổi CÙNG LÚC với quy_chuan.md + A1 các tab.
A1_VERSION='643d1567c1c1'
# Mục 32(f) (Nam 18/12): MỌI việc giao Codex, mọi tab, chạy mô hình này ở mức suy luận này (tools/codex_chay.sh, tools/codex_cau_hinh.py).
CODEX_MO_HINH='gpt-6.3-astra'
CODEX_SUY_LUAN='high'
# Mục 1: giải được lấy vào mẫu 15 trận (trận trước 17/12: 10) (VĐQG + C1/EL; ACL với giải châu Á) – KHÔNG cúp quốc nội, giao hữu, Conference League
from khuon.giai import CUP_CHAU_LUC, VDQG
MAU_GIAI=(*VDQG.values(),*CUP_CHAU_LUC)
# Mục 0(j): MÃ TỪNG MỤC của A1 mà bộ máy đã cài đúng ý. Sửa/bổ sung mục nào → sửa bộ máy + ca kiểm (rules/kiem_thu.py) của mục đó rồi mới ghim mã mới (python3 rules/a1_sync.py --ma-muc).
MUC_HASH={"đầu": "c656364a4952", "0": "c3854edd591d", "1": "56faf0a9c2c3", "2": "50256dcae16a", "3": "d10da4adccc6", "4": "658296451e0e", "5": "1f62da4fcdf9", "6": "25179eca30e8", "7": "5c199614424f", "8": "8e09e8271615", "9": "d16aee37363f", "10": "67a5260315d9", "11": "1ce05d97aac1", "12": "75efdfd4c60d", "13": "927f114cfa64", "14": "3e48f530da2a", "15": "f1764f438a5d", "16": "cf37705765d5", "17": "9aa97860f0a3", "18": "1fe254a5447f", "19": "acd1417d3bb4", "20": "5e67b42f9c6e", "21": "2c6531a1a9dc", "22": "e7a687db3807", "23": "d85f36f1aafc", "24": "0a40c7974de7", "25": "06f00223529f", "26": "96d2f1448608", "27": "6fd52a95bdce", "28": "7d5ed5190a55", "29": "84f34252117f", "30": "6bdf4a9ba79f", "31": "64bbca7a18a4", "32": "f4794bcbe0df", "33": "c49f1f252bcd", "34": "4ae2de82b938", "35": "ad722a2e9e19", "36": "ffb11244cdd6", "37": "4b514f02a1f9", "38": "8c6a642d8f42", "39": "eb7352d58033", "40": "742105737ac5", "41": "6b5a52deee32", "42": "a204c62b8f06", "43": "80974442b248", "44": "cc018eb56b69", "45": "c006acbb3b56", "46": "2db3ea466296"}
ALL=('hc','tot','cor','h1','chc','card')
RR=('hc','tot','cor','h1','chc')
REG={
 0:dict(loai='quy_trinh',noi='khuon/nguon.py: REQUIRED, resolve, apply; khuon/chay.py, rules/a1_sync.py, rules/audit.py, rules/noi_dung.py và khuon/kiem_du.py'),
 1:dict(loai='du_lieu',noi='khuon/nap.mau10 + khuon/giai.mau_tran (15 trận từ 17/12, trước đó 10): mẫu VĐQG + C1/EL (ACL với giải châu Á); audit kiểm đầu vào'),
 2:dict(loai='du_lieu',noi='run_day: bù số liệu từ trận C1/EL gần nhất'),
 3:dict(loai='trinh_bay',noi='khối phong độ trong dải vung_phong_do của khuon/giai.py (cong_chan.khoi_bo_sung chỉ cấp dòng trong dải; cổng C3.2)'),
 4:dict(loai='trinh_bay',noi='nap.py / nguon_web.py (J.League, PitchLabStats); nap.py / nguon_web.py (J.League, PitchLabStats); khối trọng tài trong dải vung_trong_tai của khuon/giai.py, khung đọc ở khuon/hien_thi.py (phong_do.py / noi_dung.py)'),
 5:dict(loai='cham',buoc='5',thi_truong=('card',)),
 6:dict(loai='cham',buoc='6',thi_truong=ALL),
 7:dict(loai='cham',buoc='7',thi_truong=ALL,noi='nap.luc_luong / nguon_web.py (án J1, Transfermarkt); AV và BK dòng chấp bàn, trạng thái 7 trên mọi kèo'),
 8:dict(loai='cham',buoc='8',thi_truong=RR),
 9:dict(loai='cham',buoc='9',thi_truong=ALL,noi='engine.rank sau H2H'),
 10:dict(loai='trinh_bay',noi='định dạng có điều kiện của tab'),
 11:dict(loai='du_lieu',noi='tái dùng tệp đã tải (g/, d28/fm, j1/fm)'),
 12:dict(loai='mo_hinh',noi='khuon/nap.the_su_kien, diem_the (luật Pinnacle: vàng + 2×đỏ theo sự kiện, bỏ HLV/dự bị/hiệp phụ; mẫu phong độ, đối đầu, anti_may, ket_qua dùng chung); cổng C33.8'),
 13:dict(loai='quy_trinh',noi='lịch chấm kết quả sau trận (chỉ 06:07 sáng có trận, cách gọn mục 6)'),
 14:dict(loai='cham',buoc=('14(8)','14(8b)','14(2)','14(1)'),thi_truong={'hc':('14(8)','14(8b)','14(2)','14(1)'),'tot':('14(8b)','14(1)'),'cor':('14(8b)',),'h1':('14(8b)',),'chc':('14(8)','14(8b)','14(2)')}),
 15:dict(loai='cham',buoc='15',thi_truong=ALL),
 16:dict(loai='cham',buoc='16',thi_truong=ALL),
 17:dict(loai='trinh_bay',noi='khung hiển thị chung theo B1 (khuon/hien_thi.py: A5 6 khối, I5 căn cứ, kết luận, phong độ, trọng tài); cổng C17.8 + nghiệm thu thật tools/kiem_hien_thi.py; RR theo tier (Nam 18/12): rules/rr_tier.py – khung A5 hien_thi.them_rr_tier (cổng C17.9 loi_rr_tier), khuon/ket_qua.py, rules/doi_tier.py; vốn = R gợi ý mục 37 (Nam 19/12): rr_tier.von/r_goi_y/them_r37 (cổng C17.10 loi_r37), trinh_bay.payload ghi AY'),
 18:dict(loai='cham',buoc='8',thi_truong=RR,noi='C+ trong model.tier; tổng kết tuần theo lịch'),
 19:dict(loai='mo_hinh',noi='model.evaluate, model.chc_eval'),
 20:dict(loai='cham',buoc='20(d)',thi_truong=('hc',),noi='(a)(b) trong model.vblend'),
 21:dict(loai='mo_hinh',noi='model.evaluate tham số coef (trận khác giải)'),
 22:dict(loai='mo_hinh',noi='model.evaluate tham số xg'),
 23:dict(loai='cham',buoc='23',thi_truong=RR,noi='nap.lich / nguon_web.sports_table; AV đủ nghỉ, trận kế, BXH và cờ (a)(b)(c)'),
 24:dict(loai='cham',buoc='24',thi_truong=('card',)),
 25:dict(loai='du_lieu',noi='ClubElo / Elo ước tính; dùng ở 14(2), 16, 23, 29'),
 26:dict(loai='quy_trinh',noi='review/ sau mỗi lượt chấm; khuon/ket_qua.grp: kỳ vọng/độ lệch chuẩn theo vốn tier mục 17 (rules/rr_tier.py)'),
 27:dict(loai='cham',buoc='7',thi_truong=ALL,noi='nap.doi_hinh / nguon_web.py (J.League, Sports Mole) / nguon_web.py (J.League, Sports Mole); BK và bằng chứng XI'),
 28:dict(loai='cham',buoc='28',thi_truong=('cor','h1')),
 29:dict(loai='cham',buoc='29',thi_truong=('card',)),
 30:dict(loai='cham',buoc='30(c)',thi_truong=('chc',)),
 31:dict(loai='cham',buoc='31',thi_truong=ALL,noi='rules/h2h.py / nap.doi_dau; AV/AY mọi kèo kể cả mốc tham chiếu, tóm tắt 1 dòng ở AV chấp bàn; chỉ ghi chú'),
 32:dict(loai='trinh_bay',noi='32(f) Codex: registry.CODEX_MO_HINH/CODEX_SUY_LUAN, tools/codex_chay.sh, tools/codex_cau_hinh.py (gọi từ khoi_phuc_dang_nhap.sh); khuon/gon.py (ax, luc_luong, doi_chieu_xi, key_lech, lich, GIOI_HAN, loi_nguon); trinh_bay.bk_text/truoc_tran; engine 27(f) ngưỡng 0,95; cổng C32.1–C32.3 (rules/noi_dung.GON_loi, cong_chan); khung: hien_thi.lam_sach_khung + cổng C32.4 (hien_thi.loi_nguon_khung)'),
 33:dict(loai='du_lieu',noi='khuon/anti.py: khuôn anti-1 (kiem_goi = cổng C33), nap → bản giá Pinnacle bàn + bản tin KHUON_LUC_LUONG + gia/anti_tham_chieu.json; chay.py tự gọi, nap.anti_luc_luong; mẫu khuon/anti_mau/; ca kiểm 33; 33(g) J1: _kiem_khung_luc_luong (C33.13) + _tin_doi → checked_categories (nap.luc_luong)'),
 34:dict(loai='cham',buoc='34',thi_truong=(),noi='engine.gia_dinh_no_som (trong rank, chỉ lượt chốt, dòng chấp góc; không đổi tier/Ưu tiên/TOP); trinh_bay ns34; cổng C34 noi_dung.loi_34 + chot.py; chot.py in giả định + kèo gỡ live cho tin báo; 34(h): engine.keo_chet_som (mọi kèo A/B lượt chốt, NS34H_GO kèo gỡ theo kịch bản), trinh_bay/chay ns34h, cổng C34.4–C34.6 noi_dung.loi_34h, gon.rut_gon_ay bỏ bằng chứng mẫu 34h, chot.py in KÈO CHẾT SỚM 34h'),
 35:dict(loai='quy_trinh',noi='rules/doi_tier.py (la_doi_ab, dung_lai từ results/ho_so, gan_ket_qua, bang_ngay, ra_soat_tuan, đề xuất chờ duyệt); khuon/chot.py lưu truoc_chot + ô BM (CL BJ); khuon/ket_qua.py mục dưới bảng RR ngày + bù ô BM; khung A5 khối 7 khuon/hien_thi.khoi_35; cổng C35.1 hien_thi.loi_khung'),
 36:dict(loai='quy_trinh',noi='rules/thu_36.py (shadow, nhan_gia, ly_do_doi, dong_ghi_chu, bao_cao; ĐANG THỬ 15/12–30/01, chỉ ghi nhận); khuon/chay.py + khuon/chot.py gắn hồ sơ dòng và in SHADOW 36 / NHÃN GIÁ 36 / LÝ DO ĐỔI TIER 36; ghi chú ô C1 qua cong_chan.ghi_chu_tier_ke_hoach + khuon/ghi_chu_tier (phần Theo dõi ĐANG THỬ); rules/doi_tier.py ly_do_36; khuon/ket_qua.py báo cáo ngày'),
 38:dict(loai='trinh_bay',noi='rules/doi_chot.py: them_doi_chot (khung A5 qua khuon/hien_thi.a5_chuan / ke_hoach_j1: cột Tier cũ → mới, khối TOP/Ưu tiên trước → sau, RR 2 dòng/nhóm), ke_hoach_bn (ô BN/CL BK qua khuon/chot.py), keo_truoc_chot + ghep_nhom (khuon/ket_qua.py: ô BO/CL BL, RR ngày/tuần 2 dòng), ke_hoach_mau_tier (màu tier); bo_suat_ha_tier + khóa kG (Nam 19/12: giữ dòng, trống nhãn TOP/Ưu tiên của kèo hạ khỏi A/B, C38.5), ke_hoach_mau_tier_top (màu tier cột F khối TOP, C38.6); cổng C38 trong hien_thi.loi_khung'),
 39:dict(loai='mo_hinh',noi='rules/keo_mo_rong.py (mã, số đo từng trận, xu hướng 14(8b), mục 15, chấm sau trận, H2H, chữ cửa) + model.mo_rong_eval (BTTS Poisson, H1 = FT × tỷ lệ bàn H1, góc đội NB co về mốc 10/30/60); khuon/anti_may.pinnacle_giai (BTTS trận đặc biệt, góc đội team_total, chấp/Tài Xỉu H1) + khuon/chay.gia_may; nap.py g1f/g1a; khối 5 dòng riêng trong vùng kèo chính (chay.py dong_keo); ket_qua.so_do; h2h.gia_tri; cổng C39 (noi_dung.loi_39, anti.py C39.2 đối chiếu Anti↔máy)'),
 37:dict(loai='cham',buoc='37(a)',thi_truong=(),noi='engine._grade bước 37(a) (chỉ lượt chốt, kèo góc, XI chính thức < 80% + vắng tấn công → C; chấp góc FT từ 23/12: < 80% → C, engine.ap37_chc); engine.r_goi_y trong rank (37b, chỉ ghi chú R gợi ý); khuon/gon.xi_chot; lineup.team_report pos; khuon/chay.py hồ sơ xi_chot/r37; khuon/chot.py in KIỂM T−20 37(a) + R GỢI Ý 37'),
 40:dict(loai='cham',buoc='40',thi_truong=(),noi='engine.ap40 + grade bước 40 (Xỉu góc FT, Xỉu thẻ tối đa C; thiếu giá → BỎ) + rank không gán TOP từ 22/12; ca kiểm 40'),
 41:dict(loai='cham',buoc='41',thi_truong=(),noi='model.mo_rong_eval ban=\'41\' (BTTS, góc đội khách 60/20/20 không co) + engine bước 41 (chấp bàn H1 EV ≥ 8% mới lên B) + nap.chi_so_them; ca kiểm 41'),
 42:dict(loai='quy_trinh',noi='rules/thu_42.py (ĐANG THỬ 22/12–30/01: chấp góc bỏ lọc lệch, La Liga co mô hình 25/50%, chấp góc đối chiếu góc từng đội; chỉ tính từ hồ sơ, không đổi tier); ca kiểm 42'),
 43:dict(loai='cham',buoc='43',thi_truong=(),noi='rules/cau_dao.py (trang_thai, cap_nhat; sổ results/cau_dao_LL.json do khuon/ket_qua.py nối) + engine bước 43 (chỉ La Liga, trận từ 23/12: 30 kèo gần nhất máy kém giá → tối đa C+); rules/thu_43.py (ĐANG THỬ: V2, G2, Elo từ 150, chỉ tính từ hồ sơ); ca kiểm 43'),
 44:dict(loai='cham',buoc='44',thi_truong=(),noi='rules/la_liga_44.py (6 tiêu chí, tier, siết chấp bàn, nạp trận mới, cu44, chan_han, bao_cao) + khuon/chay.py (chuan_bi, tieu_chi, cham_x, ho_so_cu) + engine bước 44 + khuon/trinh_bay.py (AV/AY) + kiem_lech_tt.loi_ho_so + khuon/ket_qua.py (ghi_rr, dong_cu); chỉ La Liga, trận từ 23/12; ca kiểm 44'),
 45:dict(loai='quy_trinh',noi='rules/keo_rung.py (truoc_tran, hiep_2, cham, cho_gia, keo_goc, ket_qua, bao_cao) + khuon/rung.py (canh, cham, bao_cao, rr; sổ results/rung/); rules/khung_rung.py (khối KÈO RUNG + RR kèo rung, cổng C45.5) + tools/ghi_rung.py + khuon/ket_qua.py; chỉ kèo giờ nghỉ, không đổi kèo trước trận; engine.ap34h + noi_dung.loi_34h ngừng 34(h) từ 23/12; ca kiểm 45'),
 46:dict(loai='trinh_bay',noi='rules/r_de_xuat.py (tinh, cua_dong, gan gọi từ engine.rank; loi_ho_so C46.1–C46.2, loi_ay C09.7, them_khung + loi_khung C46.3; rr_moi) – ô AX khuon/gon.ax, chữ AY khuon/trinh_bay, vốn RR rr_tier.von_dong + doi_chot + doi_tier + khung_rung + keo_rung; tin báo chỉ A/B: khuon/chot.py, khuon/chay.py, khuon/rung.py; chỉ đặt vốn, không đổi tier'),
}
# Mục 0(h): PHẦN CHUNG mọi loại kèo (kể cả kèo mới) bắt buộc dùng: mẫu 15 trận (mục 1, khâu dữ liệu), giá (6), công thức tier (8),
# đủ số liệu (15), bất thường (16), xu hướng 5 trận (14(8b)), lịch (23), đội hình (27), đối đầu (31, chỉ ghi chú) và xếp Ưu tiên/TOP (9).
COMMON=('6','7','8','15','16','14(8b)','23','27','31','9')
EXTRA={'hc_h1':('14(8)',)}   # kèo mới: {'mã': ('mục riêng', ...)} – mục riêng của loại kèo mới (nếu có)
def need(mk):
    if mk not in ALL and mk!='card':                      # loại kèo mới: phần chung + mục riêng
        return list(dict.fromkeys(list(COMMON)+list(EXTRA.get(mk,()))))
    out=_need_old(mk)
    return [m for m in out if m!='9']+['9']
def _need_old(mk):
    """Các bước kiểm bắt buộc phải xuất hiện cho thị trường mk (lấy thẳng từ bảng đối chiếu)."""
    out=[]
    for m,r in REG.items():
        if r['loai']!='cham': continue
        tt=r.get('thi_truong',())
        if isinstance(tt,dict): out+=list(tt.get(mk,()))
        elif mk in tt: out+=[r['buoc']] if isinstance(r['buoc'],str) else list(r['buoc'])
    return list(dict.fromkeys(out))
