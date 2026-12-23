"""KHUNG HIỂN THỊ THEO NGÀY (A1 mục 17, 3, 4, 10) – bộ máy tự dựng cho MỌI ngày mới, mọi tab.

Lỗi 04/12: công thức hiển thị trên Sheet gắn danh sách ngày cứng (OR($B$1=46354;...)), nên ngày mới rơi
vào nhánh mẫu cũ và các khối "Căn cứ / Kết luận / Phong độ / Trọng tài" trống. Từ nay:
  • Mỗi tab có MỐC hiển thị (GIAI[ma]['hien_thi_moc']): mọi ngày ≥ mốc dùng MỘT khung chuẩn chung,
    không còn nhánh riêng cho từng ngày. Ngày cũ giữ nguyên công thức đang có (nhánh còn lại).
  • Khung chuẩn lấy dữ liệu theo ngày trong B1 từ vùng kèo 150–399 và hai dải cố định của phong độ
    (GIAI[ma]['vung_phong_do']) và trọng tài (GIAI[ma]['vung_trong_tai']). Bộ máy chỉ ghi phong độ /
    trọng tài vào hai dải này (cổng chặn kiểm), nên khung luôn đọc đủ.
  • Chạy lại nhiều lần cho cùng kết quả (bỏ nhánh khung chuẩn cũ rồi dựng lại).
  • loi_khung() là phép kiểm tĩnh của cổng chặn; loi_hien_thi_that() kiểm giá trị đã tính trên Sheet.
"""
from khuon.dinh_danh import HET_KEO
import re

from khuon.ke_hoach import _doi_so, addr, coord
from rules.rr_tier import loi_r37, loi_rr_tier, them_rr_tier
from rules.doi_chot import loi_doi_chot, them_doi_chot
from rules.khung_rung import loi_khung_rung, them_khoi_rung
from rules import r_de_xuat as RDX

NGAY = 'IF(ISNUMBER($B$1);$B$1;IFERROR(DATEVALUE($B$1);0))'
MAU_NGAY_CU = re.compile(r'IF\(ISNUMBER\(\$B\$1\);\$B\$1;IFERROR\(DATEVALUE\(\$B\$1\);0\)\)=(\d{5})$')


def dieu_kien(moc):
    return f'{NGAY}>={moc}'


def _chuoi(value):
    return '"' + value.replace('"', '""') + '"'


def _blank(width):
    return f'MAKEARRAY(1;{width};LAMBDA(r;c;""))'


def doi_cot(formula, delta, tu=43):
    """Dời mọi tham chiếu cột tuyệt đối từ cột `tu` (AQ) trở đi `delta` cột (tab CL lệch 3 cột trái)."""
    def sub(m):
        col = coord(m[1] + '1')[0]
        return m[0] if col < tu else '$' + addr(col + delta, 1)[:-1] + '$' + m[2]
    return re.sub(r'\$([A-Z]{1,3})\$(\d+)', sub, formula)


def _bo_nhanh_chuan(formula, moc):
    """Bỏ nhánh khung chuẩn đã dựng trước (idempotent) và nhánh một-ngày cũ (=<serial>) nếu có."""
    expr = formula[1:] if formula.startswith('=') else _chuoi(formula)
    for _ in range(3):
        if not expr.startswith('IF('):
            break
        try:
            cond, _val, rest = _doi_so(expr, 'IF')
        except ValueError:
            break
        if cond == dieu_kien(moc) or MAU_NGAY_CU.fullmatch(cond):
            expr = rest
            continue
        break
    return expr


def _khoi_cot(cot, nhan, cot_du_lieu, so_cot_sort=True):
    """Khối 1 cột: n+5 dòng trống (canh với khối NHẬN ĐỊNH & TIER của A5), tiêu đề, rồi dữ liệu theo ngày."""
    q, bb, ar, bc = cot['ngay'], cot['danh_sach'], cot['tran'], cot['gio']
    r = lambda c: f'${c}$150:${c}${HET_KEO}'
    gio = f'IF(ISNUMBER({r(bc)});TEXT({r(bc)};"hh:mm");{r(bc)})&"|"&{r(ar)}'
    data = (f'CHOOSECOLS(SORT(FILTER(HSTACK(IF({r(cot_du_lieu)}="";"";{r(cot_du_lieu)});{gio};ROW({r(cot_du_lieu)}));'
            f'{r(q)}=ngay);2;TRUE;3;TRUE);1)')
    return (f'VSTACK(MAKEARRAY(ROWS(FILTER({r(bb)};{r(bb)}=ngay))+5;1;LAMBDA(r;c;""));'
            f'{_chuoi(nhan)};IFNA({data};""))')


def _vstack(c0, c1, dai):
    """Vùng đọc của các dải: 1 dải → $C0$a:$C1$b; nhiều dải → VSTACK(...)."""
    parts = [f'${c0}${a}:${c1}${b}' for a, b in dai]
    return parts[0] if len(parts) == 1 else 'VSTACK(' + ';'.join(parts) + ')'


def dong_dai(dai):
    """Tập số dòng của các dải."""
    return {r for a, b in dai for r in range(a, b + 1)}


def _j1_loc(cot, dai, het):
    """Mệnh đề FILTER của L5 J1 (khung J1 riêng) cho các dải."""
    first = cot['khoi']
    nxt = addr(coord(first + '1')[0] + 1, 1)[:-1]
    return f'FILTER({_vstack(nxt, het, dai)};{_vstack(first, first, dai)}=$B$1)'


J1_DAI_CU = (((2300, 2519), (2600, 3099)), ((2520, 2560),))
J1_HET = 'CS'   # L5 J1 đọc BQ:CS cho cả phong độ và trọng tài (khung J1 riêng)


def ke_hoach_j1(source):
    """J1: L5 đọc thêm dải mở rộng (giai.py). Chỉ thay đúng mệnh đề FILTER của dải cũ; đã có → {}."""
    from khuon.giai import GIAI
    cf = GIAI['J1']
    cot, f = cf['cot'], str(source.get('L5', ''))
    new = f
    for cu, moi in ((J1_DAI_CU[0], cf['vung_phong_do']), (J1_DAI_CU[1], cf['vung_trong_tai'])):
        a, b = _j1_loc(cot, cu, J1_HET), _j1_loc(cot, moi, J1_HET)
        if b in new:
            continue
        if new.count(a) != 1:
            raise ValueError(f'C17.8 J1 L5: không thấy đúng 1 mệnh đề dải {cu} để mở rộng')
        new = new.replace(a, b)
    out = {} if new == f else {'L5': new}
    # Nới vùng kèo (04/12): mọi tham chiếu $150:$…$399 của khung J1 → $150:$…$HET_KEO
    for cell in ('A5', 'I5', 'J5', 'K5', 'L5'):
        cur = out.get(cell, str(source.get(cell, '')))
        moi = re.sub(r'(\$[A-Z]+\$150:\$[A-Z]+\$)399\b', r'\g<1>' + str(HET_KEO), cur)
        if cell == 'A5' and moi:
            moi = them_rr_tier(them_khoi_35(moi, HET_KEO))   # mục 35 khối 7 + mục 17 RR theo tier (khung J1 riêng)
            moi = them_doi_chot(moi, cf['cot'], HET_KEO)      # mục 38: đổi tier/TOP/Ưu tiên lúc chốt + RR 2 dòng/nhóm
            moi = them_khoi_rung(moi, cf['cot'], cf['vung_rung'])   # mục 45(j): khối KÈO RUNG + RR kèo rung
            moi = RDX.them_khung(moi, cf['cot'], HET_KEO, cf['vung_rung'])   # mục 46: ô R đề xuất, vốn RR = R đề xuất
        if moi != cur:
            out[cell] = moi
    a3 = str(source.get('A3', ''))
    if a3.startswith('=IF(ISNUMBER($B$1);') and RDX.NHAN_TIER not in a3:   # mục 46
        _, cu, rest = _doi_so(a3[1:], 'IF')
        out['A3'] = f"=IF(ISNUMBER($B$1);{RDX.nhan_a3(cu, '$B$1')};{rest})"
    return out


def _khoi_phong_do(cf, tieu_de, tieu_de_tt, cot_tt):
    """Khối phong độ (mẫu mục 1) + trọng tài theo ngày, đọc từ hai dải cố định của tab."""
    cot = cf['cot']
    first, end, ref_end = cot['khoi'], cot['het_phong_do'], cot['het_trong_tai']
    nxt = addr(coord(first + '1')[0] + 1, 1)[:-1]
    w = coord(end + '1')[0] - coord(first + '1')[0]
    wt = coord(ref_end + '1')[0] - coord(first + '1')[0]

    def loc(stop_col, dai, width):
        data, dates = _vstack(nxt, stop_col, dai), _vstack(first, first, dai)
        return f'IFNA(FILTER(ARRAYFORMULA(IF({data}="";"";{data}));{dates}=ngay);{_blank(width)})'
    return (f'LET(ngay;$B$1;trongtai;{loc(ref_end, cf["vung_trong_tai"], wt)};VSTACK(HSTACK(' + ';'.join(map(_chuoi, tieu_de)) +
            f');{loc(end, cf["vung_phong_do"], w)};{_blank(w)};HSTACK({_chuoi("TRỌNG TÀI CÁC TRẬN • CHỈ SỐ THẺ")};{_blank(w-1)});'
            f'HSTACK(' + ';'.join(map(_chuoi, tieu_de_tt)) + f';{_blank(w-wt)});'
            f'HSTACK(trongtai;MAKEARRAY(ROWS(trongtai);{w-wt};LAMBDA(r;c;"")))))')


TIEU_DE_PHONG_DO = ('Đội / trận sắp tới', 'Ngày lịch sử', 'Đối thủ', 'Sân', 'Giải', 'KQ', 'Bàn H1 (đội–đối thủ)',
                    'Bàn FT (đội–đối thủ)', 'Góc H1 tổng', 'Góc H2 tổng', 'Góc FT tổng', 'Góc đội', 'Góc đối thủ',
                    'Vàng đội', 'Vàng đối thủ', 'Vàng tổng', 'Đỏ đội', 'Đỏ đối thủ', 'Thẻ quy đổi (vàng+2×đỏ)',
                    'Cầm bóng %', 'Sút (đội–đối thủ)', 'Sút trúng (đội–đối thủ)', 'Phạm lỗi (đội–đối thủ)',
                    'Cứu thua (đội–đối thủ)', 'Ghi chú')
TIEU_DE_TRONG_TAI = ('Trận', 'Trọng tài', 'Phạm vi mẫu', 'Số trận', 'Vàng TB/trận', 'TB giải', 'Thẻ đỏ', 'Lỗi/trận',
                     'Đánh giá', 'Ghi chú thị trường')
NHAN_CAN_CU = 'CĂN CỨ • LỰC LƯỢNG • TRỌNG TÀI'
NHAN_KET_LUAN = 'KẾT LUẬN • ƯU TIÊN'
NHAN_TIER = 'Tier theo mục 8 • A/B: xét Ưu tiên/TOP • C+: ½R mô phỏng • C: không vào'


NEO_35 = 'ff("KÈO THẺ • RR RIÊNG (mục 29)";(od>1)*REGEXMATCH(keo;"(?i)thẻ"))'
TIEU_DE_35 = 'KÈO ĐỔI TIER A/B LÚC CHỐT T−20 (mục 35)'


def khoi_35(het=399):
    """A1 mục 35(b): khối 7 ngay dưới BẢNG RR THEO NHÓM – kèo đổi tier A/B lúc chốt (cột BM, CL BJ), dùng chung
    biến của khối 5–6 (dd, tran, keo, kq, tt, od, pl, ff). Chỉ đọc, không ghi giá trị."""
    bm = f'$BM$150:$BM${het}'
    kq_thang = 'REGEXMATCH(kq;"^Thắng")'
    kq_thua = 'REGEXMATCH(kq;"^Thua")'
    dg = (f'IF(NOT(xong);"Chờ kết quả";IF(vao;IF({kq_thang};"Vào đúng – thắng";IF({kq_thua};"Vào sai – thua";"Hoàn"));'
          f'IF({kq_thang};"Bỏ lỡ kèo thắng";IF({kq_thua};"Bỏ đúng – tránh thua";"Hoàn"))))')
    trong = 'MAKEARRAY(1;8;LAMBDA(r;c;""))'
    return (f';{trong};LET(dt;IF({bm}="";"";{bm});vao;REGEXMATCH(dt;"→ [AB]");xong;REGEXMATCH(kq;"^(Thắng|Thua|Hoàn)");'
            f'dg;{dg};VSTACK(HSTACK({_chuoi(TIEU_DE_35)};"";"";"";"";"";"";"");'
            'HSTACK("Nhóm (1R/kèo)";"Thắng";"Thua";"Hoàn";"Chờ số liệu";"Đã chốt";"Tổng RR";"ROI");'
            'ff("Lên A/B lúc chốt (vào)";(dt<>"")*vao);ff("Hạ khỏi A/B lúc chốt (bỏ) • RR nếu vào";(dt<>"")*NOT(vao));'
            'HSTACK("Trận";"Cửa / hướng";"Odds";"Tier trước → chốt";"Kết quả";"RR 1R";"Đánh giá";"Thực tế");'
            'IFNA(FILTER(HSTACK(tran;keo;IF(od>0;od;"");dt;IF(kq="";"Chưa đá";kq);IF(xong;TEXT(pl;"+0.00;-0.00;0.00");"");'
            'dg;IF(tt="";"";tt));dd;dt<>"");HSTACK("Không có kèo đổi tier A/B";"";"";"";"";"";"";""))))')


def them_khoi_35(formula, het=399):
    """Chèn khối 7 (mục 35) sau dòng 'KÈO THẺ • RR RIÊNG' của bảng RR; đã có thì giữ nguyên (chạy lại không đổi)."""
    if TIEU_DE_35 in formula:
        return formula
    if formula.count(NEO_35) != 1:
        raise ValueError('C17.8 A5: không thấy đúng 1 dòng "KÈO THẺ • RR RIÊNG" để chèn khối mục 35')
    return formula.replace(NEO_35, NEO_35 + khoi_35(het))


def a5_chuan(a5_mau):
    """Khung A5 (mục 17 + khối 7 mục 35) dùng ngày trong B1: lấy từ nhánh đã kiểm của mẫu, bỏ mọi ngày cứng."""
    out = re.sub(r'LET\(ngay;\d{5};', 'LET(ngay;$B$1;', a5_mau, count=1)
    out = them_rr_tier(them_khoi_35(out))   # mục 17 (Nam 18/12): RR theo tier
    out = re.sub(r'(\$[A-Z]+\$150:\$[A-Z]+\$)399\b', r'\g<1>' + str(HET_KEO), out)   # nới vùng kèo 04/12
    from khuon.giai import COT, GIAI
    out = them_doi_chot(out, COT, HET_KEO)   # mục 38 (Nam 18/12): đổi tier/TOP/Ưu tiên lúc chốt T−20 + RR 2 dòng/nhóm
    out = them_khoi_rung(out, COT, GIAI['PL']['vung_rung'])   # mục 45(j) (Nam 22/12): khối KÈO RUNG + RR kèo rung
    out = RDX.them_khung(out, COT, HET_KEO, GIAI['PL']['vung_rung'])   # mục 46 (Nam 23/12): ô R đề xuất, vốn RR = R đề xuất
    if re.search(r'(?<![\d$])4636\d(?!\d)', out):
        raise ValueError('Mẫu A5 còn ngày cứng')
    return out


def khung_chuan(ma, source, a5_mau):
    """Giá trị nhánh khung chuẩn (không có '=') cho từng ô hiển thị của tab `ma`."""
    from khuon.giai import CHOT_TEXT, GIAI, NGUON_TEXT, TRONG_TAI_TEXT
    cf = GIAI[ma]
    cot = cf['cot']
    so_tt = len(cf['tt'])
    a2 = (f'Giờ Việt Nam • Mẫu 15 trận gần nhất (VĐQG + cúp châu lục) • {so_tt} thị trường/trận • '
          'Odds trống = chờ giá • Thẻ: vàng 1, đỏ 2, vàng rồi đỏ trực tiếp 3, 2 vàng→đỏ 3, không tính HLV/dự bị')
    out = {'A2': _chuoi(a2), 'A3': RDX.nhan_a3(_chuoi(NHAN_TIER), NGAY), 'I1': _chuoi('CĂN CỨ & DỰ ĐOÁN')}
    can_cu = _khoi_cot(cot, NHAN_CAN_CU, cot['can_cu'])
    ket_luan = _khoi_cot(cot, NHAN_KET_LUAN, cot['ket_luan'])
    phong_do = _khoi_phong_do(cf, TIEU_DE_PHONG_DO, TIEU_DE_TRONG_TAI, cot['het_trong_tai'])
    a5 = a5_chuan(a5_mau)
    if ma == 'CL':
        a5 = doi_cot(a5, -3)
        out.update({'J2': _chuoi('PHONG ĐỘ 15 TRẬN GẦN NHẤT • VĐQG + cúp châu lục • TRỌNG TÀI CUỐI BẢNG'),
                    'L3': _chuoi(NGUON_TEXT + TRONG_TAI_TEXT),
                    'I4': _chuoi('PHONG ĐỘ • THỐNG KÊ • CĂN CỨ'), 'J4': _chuoi(NHAN_KET_LUAN),
                    'A5': a5, 'I5': f'LET(ngay;$B$1;{can_cu})',
                    'J5': f'IFNA(HSTACK(LET(ngay;$B$1;{ket_luan});{phong_do});"")'})
        for i, nhan in enumerate(TIEU_DE_PHONG_DO + ('',) * 4):
            out[addr(11 + i, 4)] = _chuoi(nhan)
        return out
    out.update({'I2': _chuoi('THỐNG KÊ / PHONG ĐỘ'),
                'J2': _chuoi('NHẬN ĐỊNH / RỦI RO • VĐQG + cúp châu lục'),
                'I3': _chuoi(CHOT_TEXT),
                'I4': _chuoi('PHONG ĐỘ • THỐNG KÊ • CĂN CỨ'), 'J4': _chuoi(NHAN_KET_LUAN),
                'A5': a5, 'I5': f'LET(ngay;$B$1;HSTACK({can_cu};{ket_luan}))', 'K5': '""',
                'L5': phong_do})
    for i, nhan in enumerate(TIEU_DE_PHONG_DO + ('',) * 4):
        out[addr(12 + i, 4)] = _chuoi(nhan)
    return out


def ke_hoach_khung(ma, source, a5_mau):
    """{ô: công thức mới} chỉ cho ô thay đổi: =IF(ngày ≥ mốc; khung chuẩn; công thức cũ của ngày cũ)."""
    from khuon.giai import GIAI
    moc = GIAI[ma]['hien_thi_moc']
    if moc is None:
        return {}
    out = {}
    for cell, val in khung_chuan(ma, source, a5_mau).items():
        old = source.get(cell, '')
        rest = _bo_nhanh_chuan(old, moc) if old != '' else '""'
        new = f'=IF({dieu_kien(moc)};{val};{rest})'
        if new != old:
            out[cell] = new
    return out


def loi_khung(ma, formulas, ngay_serials):
    """Kiểm tĩnh (cổng chặn C17.8): mọi ô hiển thị phải đi khung chuẩn ở mọi ngày phân tích."""
    from khuon.giai import GIAI
    cf = GIAI[ma]
    moc = cf['hien_thi_moc']
    errs = []
    if moc is None:   # J1: khung tổng quát theo ISNUMBER($B$1)
        for cell in ('I1', 'I2', 'J2', 'I3', 'I4', 'J4', 'A5', 'I5', 'L5'):
            f = str(formulas.get(cell, ''))
            if not f.startswith('=IF(ISNUMBER($B$1);'):
                errs.append(f'C17.8 {ma} {cell} không dùng khung chung theo ngày')
        l5 = str(formulas.get('L5', ''))
        for dai in (cf['vung_phong_do'], cf['vung_trong_tai']):
            if _j1_loc(cf['cot'], dai, J1_HET) not in l5:
                errs.append(f'C3.2/C4.2 {ma} L5 chưa đọc đủ dải {dai}')
        if TIEU_DE_35 not in str(formulas.get('A5', '')):
            errs.append(f'C35.1 {ma} A5 thiếu khối "{TIEU_DE_35}" dưới bảng RR')
        errs += [f'{e} ({ma})' for e in loi_rr_tier(formulas.get('A5', ''))]
        errs += [f'{e} ({ma})' for e in loi_doi_chot(formulas.get('A5', ''))]
        errs += [f'{e} ({ma})' for e in loi_r37(formulas.get('A5', ''))]
        errs += [f'{e} ({ma})' for e in loi_khung_rung(formulas.get('A5', ''))]
        errs += [f'{e} ({ma})' for e in RDX.loi_khung(formulas.get('A5', ''))]
        return errs
    o_can = ('A2', 'A3', 'I1', 'I4', 'J4', 'A5', 'I5') + (('J2', 'L3', 'J5') if ma == 'CL' else ('I2', 'J2', 'I3', 'K5', 'L5'))
    for cell in o_can:
        f = str(formulas.get(cell, ''))
        if not f.startswith(f'=IF({dieu_kien(moc)};'):
            errs.append(f'C17.8 {ma} {cell} chưa có khung chuẩn ngày ≥ {moc}')
            continue
        _, val, _ = _doi_so(f[1:], 'IF')
        if re.search(r'(?<![\d$])4636\d(?!\d)', val):
            errs.append(f'C17.8 {ma} {cell} khung chuẩn còn gắn ngày cứng')
        if cell == 'A5' and TIEU_DE_35 not in val:
            errs.append(f'C35.1 {ma} A5 thiếu khối "{TIEU_DE_35}" dưới bảng RR')
        if cell == 'A5':
            errs += [f'{e} ({ma})' for e in loi_rr_tier(val)]
            errs += [f'{e} ({ma})' for e in loi_doi_chot(val)]
            errs += [f'{e} ({ma})' for e in loi_r37(val)]
            errs += [f'{e} ({ma})' for e in loi_khung_rung(val)]
            errs += [f'{e} ({ma})' for e in RDX.loi_khung(val)]
    for s in ngay_serials:
        if s < moc:
            errs.append(f'C17.8 {ma} ngày {s} nhỏ hơn mốc khung chuẩn {moc}')
    return errs


def loi_dai(ma, plan_cells):
    """Phong độ / trọng tài của kế hoạch phải nằm trong dải cố định mà khung đọc (cổng chặn C3.2/C4.2)."""
    from khuon.giai import GIAI
    cf = GIAI[ma]
    if cf.get('vung_phong_do') is None:
        return []
    first = coord(cf['cot']['khoi'] + '1')[0]
    last = coord(cf['cot']['het_phong_do'] + '1')[0]
    hop = dong_dai(cf['vung_phong_do']) | dong_dai(cf['vung_trong_tai'])
    ten = lambda dai: ', '.join(f'{a}–{b}' for a, b in dai)
    errs = []
    for cell in plan_cells:
        c, r = coord(cell)
        if first <= c <= last and r >= 2000 and r not in hop:
            errs.append(f'C3.2/C4.2 {ma} {cell} ngoài dải phong độ {ten(cf["vung_phong_do"])} / trọng tài '
                        f'{ten(cf["vung_trong_tai"])}: khung không đọc được')
    return errs


def loi_hien_thi_that(ma, grid, so_keo, so_tran):
    """Kiểm giá trị ĐÃ TÍNH trên Sheet khi B1 = ngày (tools/kiem_hien_thi.py): khối nào có tiêu đề phải có nội dung.
    grid: {ô: giá trị hiển thị} vùng A5:AN3000 (CL: A5:AM3000)."""
    errs = []
    het = max([coord(k)[1] for k in grid] + [400])   # khối phong độ/trọng tài có thể tràn quá dòng 400
    col_a = [str(grid.get(f'A{r}', '')) for r in range(5, 401)]
    for r in range(5, het + 1):
        for c in range(1, 41):
            v = str(grid.get(addr(c, r), ''))
            if v.startswith('#') and v.rstrip('!?').upper() in ('#REF', '#N/A', '#ERROR', '#VALUE', '#NAME', '#DIV/0', '#NUM'):
                errs.append(f'C17.7 {ma} {addr(c, r)} lỗi công thức {v}')
    for nhan in ('DANH SÁCH KÈO', 'NHẬN ĐỊNH & TIER', 'KÈO ƯU TIÊN MỖI KHUNG GIỜ', 'ƯU TIÊN MỖI TRẬN',
                 'KẾT QUẢ CÁC TRẬN', 'BẢNG RR THEO NHÓM'):
        if not any(nhan in v for v in col_a):
            errs.append(f'C17.7 {ma} A5 thiếu khối {nhan}')
    if 'KÈO RUNG' not in col_a:   # so đúng cả ô: dòng RR và dòng kết quả cũng có chữ 'kèo rung'
        errs.append(f'C45.5 {ma} A5 thiếu khối KÈO RUNG')
    try:
        r_tier = 5 + next(i for i, v in enumerate(col_a) if v.startswith('NHẬN ĐỊNH & TIER'))
        r_ds = 5 + next(i for i, v in enumerate(col_a) if v.startswith('DANH SÁCH KÈO'))
    except StopIteration:
        return errs
    so_ds = sum(1 for r in range(r_ds + 2, r_tier) if grid.get(f'A{r}', ''))
    if so_ds != so_keo:
        errs.append(f'C17.7 {ma} DANH SÁCH KÈO hiện {so_ds}/{so_keo} kèo')
    hang = r_tier + 2   # dòng tiêu đề "Trận | Cửa / hướng"
    cot_cc, cot_kl = ('I', 'J')
    for cot, nhan in ((cot_cc, NHAN_CAN_CU), (cot_kl, NHAN_KET_LUAN)):
        if str(grid.get(f'{cot}{hang}', '')) != nhan:
            errs.append(f'C17.7 {ma} {cot}{hang} phải là tiêu đề "{nhan}" canh với khối NHẬN ĐỊNH & TIER')
        trong = [hang + i for i in range(1, so_keo + 1) if not str(grid.get(f'{cot}{hang + i}', '')).strip()]
        if trong:
            errs.append(f'C17.7 {ma} khối "{nhan}" trống {len(trong)}/{so_keo} dòng (từ {cot}{trong[0]})')
    # Khối phong độ bắt đầu ở L (CL: K) = 'Đội / trận sắp tới'; dòng TB nằm ở cột kế tiếp (M; CL: L).
    cot_pd, cot_tb = ('K', 'L') if ma == 'CL' else ('L', 'M')
    col_pd = [str(grid.get(f'{cot_pd}{r}', '')) for r in range(5, het + 1)]
    i_tt = next((i for i, v in enumerate(col_pd) if v.startswith('TRỌNG TÀI CÁC TRẬN')), None)
    if i_tt is None:
        errs.append(f'C4 {ma} thiếu khối TRỌNG TÀI CÁC TRẬN')
    else:   # A1 mục 4: mỗi trận một dòng trọng tài (tên hoặc 'Chưa công bố' + lý do), ngay dưới dòng tiêu đề cột
        so_tt = 0
        for v in col_pd[i_tt + 2:]:
            if not v.strip():
                break
            so_tt += 1
        if so_tt < so_tran:
            errs.append(f'C4 {ma} khối trọng tài chỉ có {so_tt}/{so_tran} trận')
    so_doi = sum(1 for r in range(5, het + 1) if str(grid.get(f'{cot_tb}{r}', '')).startswith('TB '))
    if so_doi < 2 * so_tran:
        errs.append(f'C3 {ma} khối phong độ chỉ có {so_doi}/{2 * so_tran} đội')
    return errs


MAU_A5 = (__import__('pathlib').Path(__file__).with_name('mau_a5_khung.txt')).read_text(encoding='utf-8').strip()


def o_khung(ma):
    """Vùng tiêu đề + ô neo khung phải đọc (giá trị + công thức) trước mỗi lượt."""
    return 'A1:AM5' if ma == 'CL' else 'A1:AN5'


def cong_thuc_ban_doc(before, tab):
    """{ô: công thức hoặc giá trị} của hàng 1–5 từ bản đọc (khối có 'formulas')."""
    from rules.cong_chan import _range
    out = {}
    for block in before:
        t, c0, r0, c1, r1 = _range(block)
        if t != tab or r0 > 5:
            continue
        values = block.get('values') or []
        for i, row in enumerate(values):
            for j, v in enumerate(row):
                if r0 + i <= 5 and v not in ('', None):
                    out[addr(c0 + j, r0 + i)] = v
        for cell, f in (block.get('formulas') or {}).items():
            if coord(cell)[1] <= 5:
                out[cell] = f
    return out


_LIT = re.compile(r'"((?:[^"]|"")*)"')
_TIEU_DE_NGUON = {'Nguồn mẫu': 'Phạm vi mẫu', 'Nguồn / phạm vi': 'Phạm vi', 'Nguồn': 'Ghi chú'}
_THAY_NGUON = (('(không có ClubElo cho J1)', '(J1 chưa có Elo câu lạc bộ)'),
               ('Nguồn và giờ odds được lưu cùng dữ liệu.', 'Giờ lấy giá ghi ở cột giá.'))


def _sach_chuoi(s):
    """Một chuỗi chữ của khung (mục 32 C32.4): bỏ tên nguồn / tiêu đề 'Nguồn'."""
    from khuon.giai import NGUON_TEXT, TRONG_TAI_TEXT
    if 'nguồn chính' in s or 'Odds bàn' in s:
        return NGUON_TEXT + (TRONG_TAI_TEXT if 'Trọng tài' in s else '')
    if s in _TIEU_DE_NGUON:
        return _TIEU_DE_NGUON[s]
    for a, b in _THAY_NGUON:
        s = s.replace(a, b)
    return s


def _o_khung_kiem(cell, v):
    """Ô khung cần kiểm/làm sạch: hàng 1–4 mọi ô; hàng 5 chỉ ô công thức (giá trị tràn bỏ qua)."""
    return coord(cell)[1] <= 4 or str(v).startswith('=')


def lam_sach(v):
    s = str(v)
    if not s.startswith('='):
        return _sach_chuoi(s)
    s = s.replace('"Tier";"Nguồn";', '"Tier";"Giá lúc";')   # cột AX (mục 32): chỉ giờ lấy giá
    return _LIT.sub(lambda m: '"' + _sach_chuoi(m[1].replace('""', '"')).replace('"', '""') + '"', s)


def lam_sach_khung(src, plan):
    """{ô: giá trị mới} – chạy sau khi dựng khung: mọi ô hàng 1–5 còn tên nguồn / tiêu đề 'Nguồn' được làm sạch."""
    out = dict(plan)
    for cell in set(src) | set(plan):
        cur = out.get(cell, src.get(cell, ''))
        if cur in ('', None) or not _o_khung_kiem(cell, cur):
            continue
        moi = lam_sach(cur)
        if moi != cur:
            out[cell] = moi
    return {c: v for c, v in out.items() if v != src.get(c)}


def loi_nguon_khung(ma, khung):
    """Cổng chặn C32.4: ô khung (hàng 1–4, công thức hàng 5) không được còn tên nguồn/link hay tiêu đề 'Nguồn'."""
    from khuon.gon import loi_nguon
    errs = []
    for cell, v in sorted(khung.items()):
        if v in ('', None) or not _o_khung_kiem(cell, v):
            continue
        s = str(v)
        chu = [m[1] for m in _LIT.finditer(s)] if s.startswith('=') else [s]
        for c in chu:
            hit = loi_nguon(c) or ('Nguồn' if re.match(r'\s*Nguồn\b', c) else None)
            if hit:
                errs.append(f'C32.4 {ma} {cell}: khung còn nguồn/tiêu đề nguồn ("{hit}")')
                break
    return errs


def ke_hoach_tu_ban_doc(before, giai, ngay):
    """Bộ máy dựng khung hiển thị + thêm ngày vào B1 cho mọi tab của lượt. Thiếu bản đọc → ValueError (cổng chặn)."""
    from khuon.giai import GIAI
    from khuon.ke_hoach import b1_validation_request, dia_chi
    from rules.cong_chan import _range
    cells, requests = [], []
    for ma in giai:
        cf = GIAI[ma]
        tab = cf['tab']
        src = cong_thuc_ban_doc(before, tab)
        can = ('A5', 'I5') + (('J5',) if ma == 'CL' else ('L5',))
        thieu = [c for c in can if not str(src.get(c, '')).startswith('=')]
        if thieu:
            raise ValueError(f'C17.8 {tab}: bản đọc thiếu công thức khung {", ".join(thieu)} (đọc {o_khung(ma)} kèm formulas)')
        khung = ke_hoach_j1(src) if ma == 'J1' else ke_hoach_khung(ma, src, MAU_A5)
        khung = lam_sach_khung(src, khung)   # mục 32(d) C32.4
        for cell, value in khung.items():
            cells.append(dict(cell=dia_chi(tab, cell), value=value))
        rule = next((b.get('dataValidation') for b in before
                     if _range(b)[0] == tab and b.get('dataValidation')), None)
        if rule is None:
            raise ValueError(f'C17.7 {tab}: bản đọc thiếu quy tắc ô chọn ngày B1 (dataValidation)')
        if rule.get('condition', {}).get('type') == 'ONE_OF_RANGE':
            continue   # CL: danh sách B1 tự lấy từ cột danh sách kèo (công thức trên Sheet) – không cần sửa quy tắc
        day = {'userEnteredValue': ngay.strftime('%d/%m/%Y')}
        if day not in rule.get('condition', {}).get('values', []) or not rule.get('strict'):
            requests.append(b1_validation_request(ma, rule, ngay))
    return cells, requests


def vung_doc(ma):
    """Danh sách vùng bắt buộc của bản đọc trước mỗi lượt (QUY_TRINH bước 1): khung A1:AN5 (kèm formulas + B1
    dataValidation), vùng kèo 150–399 và đủ các dải phong độ / trọng tài mà khung đọc."""
    from khuon.giai import GIAI
    cf = GIAI[ma]
    cot, tab = cf['cot'], cf['tab']
    q = lambda r: f"'{tab}'!{r}"
    out = [q(o_khung(ma)), q(f'AN150:BL{HET_KEO}' if ma == 'CL' else f'AQ150:BO{HET_KEO}')]   # BM (CL BJ): mục 35; BN:BO (CL BK:BL): mục 38
    for dai, het in ((cf['vung_phong_do'], cot['het_phong_do']), (cf['vung_trong_tai'], cot['het_trong_tai'])):
        out += [q(f"{cot['khoi']}{a}:{het}{b}") for a, b in dai]
    return out


def _khoa_quy_tac(rule):
    """Khóa so sánh quy tắc định dạng: điều kiện + vùng (không tính sheetId)."""
    br = rule.get('booleanRule', {}).get('condition', {})
    vung = tuple(sorted((r.get('startRowIndex'), r.get('endRowIndex'), r.get('startColumnIndex'), r.get('endColumnIndex'))
                        for r in rule.get('ranges', [])))
    return (br.get('type'), tuple(v.get('userEnteredValue', '') for v in br.get('values', [])), vung)


def format_thieu(ma, sheets):
    """Định dạng khung (mục 17): tab chuẩn PL là mẫu; mọi quy tắc của PL chỉ chạm cột A–K (khối A5/I5/J) phải có ở tab
    `ma` (cùng điều kiện). sheets: kết quả spreadsheets.get(fields=sheets(properties,conditionalFormats))['sheets'].
    Trả requests addConditionalFormatRule (đặt lên đầu, giữ thứ tự PL)."""
    from khuon.giai import GIAI
    by_id = {s['properties']['sheetId']: s.get('conditionalFormats', []) for s in sheets}
    mau = [r for r in by_id[GIAI['PL']['sheet']]
           if all((x.get('endColumnIndex') or 99) <= 11 for x in r.get('ranges', []))]
    sid = GIAI[ma]['sheet']
    co = {_khoa_quy_tac(r)[:2] for r in by_id.get(sid, [])}
    thieu = [r for r in mau if _khoa_quy_tac(r)[:2] not in co]
    out = []
    for r in reversed(thieu):
        moi = dict(r, ranges=[dict(x, sheetId=sid) for x in r['ranges']])
        out.append({'addConditionalFormatRule': {'index': 0, 'rule': moi}})
    return out
