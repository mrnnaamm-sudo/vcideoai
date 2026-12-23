"""A1 mục 45(j) (Nam 22/12/2026 22:45, "/#", mọi tab kèo): KÈO RUNG trong khung A5, RR ngày và RR tuần.

Kèo rung VÀO ĐƯỢC (tier A/B) nằm ở vùng dòng riêng GIAI[ma]['vung_rung'], cùng ý nghĩa cột với vùng kèo trước trận:
ngày, trận, cửa, giá, tier, giờ, mẫu kèo = số liệu hết hiệp 1, ghi chú bắt đầu 'Ưu tiên 1/2', thực tế, kết quả. KHÔNG ghi
cột danh sách kèo, nên DANH SÁCH KÈO, NHẬN ĐỊNH & TIER và mọi nhóm RR trước trận giữ nguyên.

Khung A5:
  (1) khối KÈO RUNG ngay dưới 2 KÈO / HƯỚNG ƯU TIÊN MỖI TRẬN;
  (2) KẾT QUẢ CÁC TRẬN • RR: thêm dòng '<trận> • kèo rung';
  (3) BẢNG RR THEO NHÓM: thêm dòng '<nhóm> kèo rung' và hai dòng cộng '…, 20p trước trận + kèo rung' (RR ngày).
Ghi/đọc Sheet: tools/ghi_rung.py. RR ngày/tuần bằng số: nhom_rung(), dùng ở khuon/ket_qua.py và khuon/rung.py rr."""
import copy

from rules import r_de_xuat as RDX
from rules.rr_tier import von

TIEU_DE = 'KÈO RUNG'
RUNG = ' kèo rung'
CONG = ', 20p trước trận + kèo rung'
UT, TB = '2 kèo ưu tiên/trận (trừ thẻ)', 'Toàn bộ kèo có odds (trừ thẻ)'
TEN_KQ = {1: 'Thắng', .5: 'Thắng nửa', 0: 'Hoàn', -.5: 'Thua nửa', -1: 'Thua', None: 'Chờ số liệu'}
TRONG = 'MAKEARRAY(1;8;LAMBDA(r;c;""))'
DAU_HIEU = 'ruR;LAMBDA('
_NEO_KQ = 'HSTACK("KẾT QUẢ CÁC TRẬN • RR"'
_NEO_BANG = 'HSTACK("BẢNG RR THEO NHÓM"'
_NEO_HAM = 'VSTACK(HSTACK("Trận";"Tỷ số (H1 | FT)"'
THE = 'REGEXMATCH(ruC;"(?i)thẻ")'


def _vung(cot, dai):
    return lambda k: f'${cot[k]}${dai[0]}:${cot[k]}${dai[1]}'


def khoi_rung(cot, dai):
    """Khối (1): tiêu đề + bảng kèo rung của ngày, xếp theo giờ, trận, Ưu tiên."""
    r = _vung(cot, dai)
    trong = '"";' * 6 + '""'
    return (f'HSTACK("{TIEU_DE}";{trong});'
            'HSTACK("Trận";"Cửa / hướng";"Odds";"Tier";"Kết quả";"Hết hiệp 1";"Thực tế";"Ưu tiên");'
            f'IF(COUNTIF({r("ngay")};ngay)=0;HSTACK("Chưa có kèo rung cho ngày này";{trong});ARRAYFORMULA(CHOOSECOLS(SORT(FILTER(HSTACK({r("tran")};{r("phan_tich")};{r("gia")};{r("tier")};'
            f'IF({r("ket_qua")}="";"Chờ kết quả";{r("ket_qua")});{r("mau_keo")};IF({r("thuc_te")}="";"";{r("thuc_te")});'
            f'IFERROR(REGEXEXTRACT({r("ket_luan")};"^Ưu tiên [12]");"")&IF(ISNUMBER({r("nguon")});" • "&{r("nguon")}&"R";"");{r("gio")}&"|"&{r("tran")}&"|"&{r("ket_luan")});'
            f'{r("ngay")}=ngay);9;TRUE);1;2;3;4;5;6;7;8)));{TRONG};')


def _bien(cot, dai):
    """Biến và hàm RR của vùng kèo rung, đặt trong LET của khối KẾT QUẢ/BẢNG RR. ruR(nhãn; lọc kèo rung; lọc kèo trước trận
    theo bản chốt, 0 = không cộng): cùng cách đếm với gg()."""
    r = _vung(cot, dai)
    dem = lambda dau: (f'SUM(m*ruD*(ruO>1)*REGEXMATCH(ruK;"^{dau}"))+SUM(n*dd*(od>1)*REGEXMATCH(kq;"^{dau}"))')   # noqa: E731
    return (f'ruD;{r("ngay")}=ngay;ruT;{r("tran")};ruC;{r("phan_tich")};ruO;IFERROR(1*{r("gia")};0);'
            f'ruK;{r("ket_qua")};ruA;{r("thuc_te")};ruG;{r("tier")};ruN;{r("ket_luan")};'
            'ruV;IF(ruG="A";1,5;IF(ruG="B";1;IF(ruG="C+";0,5;0,25)));'
            'ruP;ruV*IF(REGEXMATCH(ruK;"^Thắng nửa");(ruO-1)/2;IF(REGEXMATCH(ruK;"^Thắng");ruO-1;'
            'IF(REGEXMATCH(ruK;"^Thua nửa");-0,5;IF(REGEXMATCH(ruK;"^Thua");-1;0))));'
            'ruX;REGEXMATCH(ruK;"^(Thắng|Thua|Hoàn)");'
            f'ruR;LAMBDA(lbl;m;n;LET(w;{dem("Thắng")};l;{dem("Thua")};h;{dem("Hoàn")};p;{dem("Chờ")};k;w+l+h;'
            's;SUM(m*ruD*(ruO>1)*ruP)+SUM(n*dd*(od>1)*pl);v;SUM(m*ruD*(ruO>1)*ruX*ruV)+SUM(n*dd*(od>1)*chot*vn);'
            'HSTACK(lbl;w;l;h;p;k;rr(s;k);IF(v=0;"";TEXT(s/v;"0.0%")))));')


def _dong_tran():
    """Khối (2): mỗi trận có kèo rung một dòng, cùng cột với KẾT QUẢ CÁC TRẬN."""
    ut = lambda so: (f'IFERROR(INDEX(FILTER(ruC&" → "&IF(ruK="";"chưa có";ruK);ruT=x;ruD;REGEXMATCH(ruN;"^Ưu tiên {so}"));1);"")')   # noqa: E731
    tt = lambda rx: f'IFERROR(REGEXEXTRACT(INDEX(FILTER(ruA;ruT=x;ruD);1);"{rx}");"")'   # noqa: E731
    return ('IF(SUM(--ruD)=0;' + TRONG + ';LET(rds;UNIQUE(FILTER(ruT;ruD));HSTACK(rds&" •' + RUNG + '";'
            'MAP(rds;LAMBDA(x;IFERROR(REGEXEXTRACT(INDEX(FILTER(ruA;ruT=x;ruD);1);"H1 [0-9]+–[0-9]+ \\| FT [0-9]+–[0-9]+");"Chờ kết quả")));'
            f'MAP(rds;LAMBDA(x;{ut(1)}));MAP(rds;LAMBDA(x;{ut(2)}));'
            'MAP(rds;LAMBDA(x;rr(SUM((ruT=x)*ruD*ruP);SUM((ruT=x)*ruD*ruX))));'
            f'MAP(rds;LAMBDA(x;{tt("Góc FT ([0-9]+–[0-9]+ = [0-9]+)")}));MAP(rds;LAMBDA(x;{tt("Vàng [0-9]+–[0-9]+[^|]*")}));'
            'MAP(rds;LAMBDA(x;"")))));')


def _dong_nhom(f, nhan):
    """Vị trí hết dòng ff("<nhãn>, 20p trước trận";…) của bảng RR + điều kiện lọc của nó."""
    dau = f'ff("{nhan}, 20p trước trận";'
    if f.count(dau) != 1:
        raise ValueError(f'C45.5 A5: không thấy đúng 1 dòng "{nhan}, 20p trước trận" của BẢNG RR THEO NHÓM')
    i = j = f.index(dau) + len(dau)
    sau = 1
    while sau:
        sau += {'(': 1, ')': -1}.get(f[j], 0) if not _trong_chuoi(f, i, j) else 0
        j += 1
    return j, f[i:j - 1]


def _trong_chuoi(f, tu, j):
    return f.count('"', tu, j) % 2 == 1


def them_khoi_rung(formula, cot, dai):
    """Chèn kèo rung vào khung A5 đã có mục 38; chạy lại không đổi."""
    if DAU_HIEU in formula:   # đã có: dựng lại riêng khối KÈO RUNG (bản 22/12 22:57 báo #VALUE! ở ngày chưa có kèo rung)
        i, j = formula.index(f'HSTACK("{TIEU_DE}";'), formula.index(_NEO_KQ)
        return formula[:i] + khoi_rung(cot, dai) + formula[j:]
    f = formula
    for neo in (_NEO_KQ, _NEO_BANG, _NEO_HAM):
        if f.count(neo) != 1:
            raise ValueError(f'C45.5 A5: không thấy đúng 1 chỗ {neo} để thêm kèo rung')
    the = f'NOT({THE})'
    for nhan, m in ((UT, f'REGEXMATCH(ruN;"^Ưu tiên [12]")*{the}'), ('Tier A (trừ thẻ)', f'(ruG="A")*{the}'),
                    ('Tier B (trừ thẻ)', f'(ruG="B")*{the}')):
        j, _ = _dong_nhom(f, nhan)
        f = f[:j] + f';ruR("{nhan}{RUNG}";{m};0)' + f[j:]
    j, loc_tb = _dong_nhom(f, TB)
    _, loc_ut = _dong_nhom(f, UT)
    f = (f[:j] + f';ruR("{UT}{CONG}";REGEXMATCH(ruN;"^Ưu tiên [12]")*{the};{loc_ut})'
         + f';ruR("{TB}{CONG}";1*{the};{loc_tb})' + f[j:])
    i = f.index(_NEO_BANG)
    neo_trong = TRONG + ';'
    i -= len(neo_trong) if f.endswith(neo_trong, 0, i) else 0
    f = f[:i] + _dong_tran() + f[i:]
    f = f.replace(_NEO_HAM, _bien(cot, dai) + _NEO_HAM)
    return f.replace(_NEO_KQ, khoi_rung(cot, dai) + _NEO_KQ)


def loi_khung_rung(formula):
    """Cổng C45.5: khung A5 phải có khối KÈO RUNG đúng chỗ, dòng kết quả và các dòng RR kèo rung."""
    f = str(formula)
    if _NEO_BANG not in f:
        return []
    a, b, c = f.find('HSTACK("2 KÈO / HƯỚNG ƯU TIÊN'), f.find(f'HSTACK("{TIEU_DE}";'), f.find(_NEO_KQ)
    if not 0 <= a < b < c:
        return ['C45.5 A5 thiếu khối KÈO RUNG ngay dưới 2 KÈO / HƯỚNG ƯU TIÊN MỖI TRẬN']
    if '=0;HSTACK("Chưa có kèo rung cho ngày này"' not in f[b:c]:
        return ['C45.5 A5 khối KÈO RUNG báo lỗi ở ngày chưa có kèo rung']
    thieu = [n for n in (UT + RUNG, 'Tier A (trừ thẻ)' + RUNG, 'Tier B (trừ thẻ)' + RUNG, UT + CONG, TB + CONG)
             if f.count(f'ruR("{n}";') != 1]
    return [f'C45.5 A5 BẢNG RR THEO NHÓM thiếu dòng {", ".join(thieu)}'] if thieu else []


# ---------- màu tiêu đề khối ----------
_DK_TIEU_DE = 'BẢNG RR THEO NHÓM)")'


def ke_hoach_mau_tieu_de(sheets, sheet_ids):
    """requests: thêm KÈO RUNG vào quy tắc tô nền tiêu đề khối (cùng nền với KẾT QUẢ CÁC TRẬN); đã có → []."""
    req = []
    for sh in sheets:
        sid = sh['properties']['sheetId']
        for i, rule in enumerate(sh.get('conditionalFormats', []) if sid in sheet_ids else ()):
            gt = ((rule.get('booleanRule') or {}).get('condition') or {}).get('values') or [{}]
            v = gt[0].get('userEnteredValue', '')
            if '|KẾT QUẢ CÁC TRẬN|' in v and v.endswith(_DK_TIEU_DE):
                moi = copy.deepcopy(rule)
                moi['booleanRule']['condition']['values'][0]['userEnteredValue'] = v.replace(_DK_TIEU_DE, _DK_TIEU_DE[:-3] + f'|{TIEU_DE}$)")')
                req.append({'updateConditionalFormatRule': {'index': i, 'sheetId': sid, 'rule': moi}})
    return req


# ---------- số cho RR ngày / RR tuần ----------
def keo_vao(so_ngay, giai=None):
    """Sổ một ngày {mid: trận} → danh sách kèo VÀO ĐƯỢC, mỗi trận xếp Ưu tiên 1/2 theo EV."""
    ra = []
    for mid, t in so_ngay.items():
        if giai and t['tab'] not in giai:
            continue
        for i, x in enumerate(sorted((x for x in t.get('keo') or () if x['vao']), key=lambda x: -x['ev']), 1):
            v, kq = (x.get('r') or 0.0) if RDX.ap(RDX.ngay_vn(t['kick'])) else von(x['t']), x.get('kq')   # mục 46: vốn = R đề xuất
            r1 = None if kq is None else kq * (x['odds'] - 1) if kq > 0 else float(kq)
            ra.append(dict(mid=mid, tab=t['tab'], tran=f"{t['nha']} (Nhà) – {t['khach']} (Khách)", mk=x['mk'], cua=x['cua'], odds=x['odds'], t=x['t'], r=x.get('r'),
                           ev=x['ev'], pe=x['p'], pri=i, res=TEN_KQ[kq], von=v, rr_1r=r1, rr=None if r1 is None else r1 * v))
    return ra


def nhom_rung(rung, truoc=()):
    """Các nhóm RR kèo rung. truoc = kèo trước trận theo bản chốt (ket_qua_keo) để ra hai dòng cộng RR ngày/tuần.
    → {nhãn: danh sách kèo}, chỉ nhóm có kèo rung."""
    if not rung:
        return {}
    nc = [o for o in rung if o['mk'] != 'card']
    cu = [o for o in truoc if o['mk'] != 'card']
    ra = {'Ưu tiên' + RUNG: nc, **{f'Tier {t}{RUNG}': [o for o in nc if o['t'] == t] for t in 'AB'},
          'Ưu tiên' + CONG: [o for o in cu if o.get('pri')] + nc, 'Toàn bộ (trừ thẻ)' + CONG: cu + nc}
    return {k: v for k, v in ra.items() if v}
