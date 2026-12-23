"""A1 mục 38 (Nam 18/12/2026, "/#", mọi tab kèo): HIỂN THỊ THAY ĐỔI LÚC CHỐT T−20 Ở KHUNG A5.

Lượt chốt T−20 lưu ẢNH TRƯỚC CHỐT của từng dòng kèo vào cột `truoc_chot` (BN; CL BK) dạng
    '<tier>|<cửa như cột AS>|<odds>|<nhãn TOP như AY>|<Ưu tiên n>' (trận từ 24/12 thêm '|<R đề xuất>', mục 46)
(chỉ ghi khi lượt chốt làm đổi tier, cửa/mốc, odds, TOP hoặc Ưu tiên; dòng không đổi để trống = trước chốt giống hiện tại).
Lượt chấm ghi kết quả của CỬA TRƯỚC CHỐT vào cột `kq_truoc` (BO; CL BL) khi cửa/mốc trước chốt khác cửa chốt.

Khung A5 (bộ máy dựng, không gõ tay):
  (a) NHẬN ĐỊNH & TIER – cột Tier: kèo đổi tier ghi 'C → B' (màu theo tier mới); TOP/Ưu tiên lấy theo bản chốt
      (kèo mất TOP/Ưu tiên thì ô trống, kèo mới nhận thì hiện nhãn mới).
  (b) ★ KÈO ƯU TIÊN MỖI KHUNG GIỜ (TOP 1 – TOP 2) và (c) 2 KÈO / HƯỚNG ƯU TIÊN MỖI TRẬN: mỗi suất TOP/Ưu tiên
      chuyển sang kèo khác ở lượt chốt ghi ngay trong ô 'trước → sau': Trận A → B • cửa → cửa • odds → odds •
      tier → tier; không có kèo nào nhận suất → giữ dòng kèo lúc đầu, cột Tier 'B → C'; kèo hạ khỏi A/B thì ô TOP
      (và ô TOP khung giờ, Ưu tiên ở khối 2 kèo ưu tiên) để TRỐNG (Nam 19/12 09:18, "/#").
  (d) KẾT QUẢ CÁC TRẬN • RR: theo bản chốt T−20 (như cũ).
  (e) BẢNG RR THEO NHÓM: mỗi nhóm 2 dòng – '<nhóm>' (theo phân tích trước trận) và '<nhóm>, 20p trước trận'
      (theo bản chốt). RR tuần chia cùng cách (khuon/rr_tuan… dùng rules/doi_chot.tach_truoc_chot).
"""
import re

from rules import r_de_xuat as RDX

SEP = '|'
NHAN_CHOT = ', 20p trước trận'
TIEU_DE_TOP = '★ KÈO ƯU TIÊN MỖI KHUNG GIỜ (TOP 1 – TOP 2)'
NHAN_TOP_KHOI = f'HSTACK("{TIEU_DE_TOP}"'
TIEU_DE_UT = '2 KÈO / HƯỚNG ƯU TIÊN MỖI TRẬN'
DAU_HIEU = 'fT;LAMBDA('   # khung đã có mục 38


def _so(x):
    return '' if x in (None, '') else f'{float(x):g}'.replace('.', ',')


def anh_o(tier, cua, odds, top, uu, r=None):
    """Giá trị ô BN: ảnh trước chốt. r: R đề xuất mục 46 (None: trận hệ cũ, ảnh 5 trường)."""
    return SEP.join(str(x or '').replace(SEP, '/') for x in (tier, cua, _so(odds), top, uu, *(() if r is None else (_so(r),))))


def doc_anh(s):
    p = (str(s or '').split(SEP) + [''] * 6)[:6]
    return dict(t=p[0], cua=p[1], odds=p[2], top=p[3], uu=p[4], r=p[5]) if s else None


def o_truoc_chot(truoc, sau):
    """truoc/sau: dict t, cua, odds, top, uu (cửa như cột AS). Trả '' khi lượt chốt không đổi gì cần hiển thị."""
    k = ('t', 'cua', 'top', 'uu')
    if all(str(truoc.get(x) or '') == str(sau.get(x) or '') for x in k) and _so(truoc.get('odds')) == _so(sau.get('odds'))\
            and _so(truoc.get('r')) == _so(sau.get('r')):
        return ''
    return anh_o(truoc.get('t'), truoc.get('cua'), truoc.get('odds'), truoc.get('top'), truoc.get('uu'),
                 None if truoc.get('r') is None and sau.get('r') is None else truoc.get('r') or 0)


# Nam 19/12 ("/#", sửa 09:18): suất TOP/Ưu tiên không có kèo nhận ở lượt chốt vẫn GIỮ dòng kèo lúc đầu (trận, cửa, odds,
# Tier 'B → C', kết quả); kèo đó bị hạ khỏi A/B thì để TRỐNG ô TOP (khối TOP) và ô TOP khung giờ + Ưu tiên (khối 2 kèo ưu tiên).
# Chỉ kèo A/B lúc chốt (kể cả C lên B trở lên) mới mang nhãn TOP 1/2, Ưu tiên. kG = khóa suất cũ của kèo còn A/B.
KG = 'kG;IF(REGEXMATCH(TO_TEXT(ti);"^(A|B)$");kT;"#");'
NHAN_CU = 'MAP(ks;LAMBDA(k;REGEXEXTRACT(k;"[^|]*$")))'
NHAN_SUAT = 'MAP(ks;LAMBDA(k;IF(IFNA(XMATCH(k;kN);0)+IFNA(XMATCH(k;kG);0);REGEXEXTRACT(k;"[^|]*$");"")))'
TOP_UT_CU = 'IF(i;INDEX(nt;i);INDEX(ntT;j))'
TOP_UT = 'IF(i;INDEX(nt;i);IF(IFNA(XMATCH(k;kG);0);INDEX(ntT;j);""))'
_KT = ('kT;IF(dd*(tPT<>"");g&"|"&tPT;"#");', 'kT;IF(dd*(uPT<>"");g&"|"&tr&"|"&uPT;"#");')


def bo_suat_ha_tier(f):
    """Khung mục 38 cũ (18/12: nhãn TOP/Ưu tiên giữ cho kèo đã về C; bản 19/12 sáng: xóa hẳn dòng) → giữ dòng, trống
    nhãn khi kèo hạ khỏi A/B. Chạy lại không đổi."""
    if DAU_HIEU not in f or (f.count(NHAN_SUAT) == 2 and TOP_UT in f):
        return f
    f = f.replace('SUM(--(kG<>"#"))=0;', 'SUM(--(kT<>"#"))=0;').replace(
        'VSTACK(kN;kG);VSTACK(kN;kG)<>"#"', 'VSTACK(kN;kT);VSTACK(kN;kT)<>"#"')
    if KG not in f:
        for k in _KT:
            if f.count(k) != 1:
                raise ValueError('C38.5 A5: không thấy đúng 1 khóa suất trước chốt kT của khối TOP/Ưu tiên')
            f = f.replace(k, k + KG)
    if f.count(NHAN_CU) != 2 or f.count(TOP_UT_CU) != 1:
        raise ValueError('C38.5 A5: không thấy đủ cột nhãn TOP/Ưu tiên của hai khối để để trống nhãn kèo hạ khỏi A/B')
    return f.replace(NHAN_CU, NHAN_SUAT).replace(TOP_UT_CU, TOP_UT)


RX_TOP = re.compile(r'(?i)★ TOP [12] KHUNG [0-9:]+')
RX_UU = re.compile(r'^Ưu tiên [12]')


def trang_thai_o(cells, col, row):
    """Trạng thái hiển thị của một dòng từ các ô AS/AT/AW/AY (CL lệch cột) – dùng cho ảnh trước/sau chốt."""
    g = lambda k: cells.get(f"{col[k]}{row}")
    ay = str(g('ket_luan') or '')
    m, u = RX_TOP.search(ay), RX_UU.search(ay)
    def so(k):
        try:
            return float(str(g(k)).replace(',', '.')) if g(k) not in (None, '') else None
        except ValueError:
            return None
    return dict(t=str(g('tier') or ''), cua=str(g('phan_tich') or ''), odds=so('gia'), r=so('nguon'),
                top=m[0] if m else '', uu=u[0] if u else '')


def ke_hoach_bn(before_cells, blocks, ds, giai):
    """Lượt chốt: ô BN (CL BK) của từng dòng được chốt = ảnh trước chốt khi lượt chốt đổi tier/cửa/odds/TOP/Ưu tiên.
    Ô BN đã có ảnh (chốt lại) → giữ ảnh lần chốt đầu; ô chưa đọc → bỏ qua (in cảnh báo ở chot.py).
    before_cells: {tab: {ô: giá trị}} (cong_chan.ban_doc); blocks: kế hoạch ghi của lượt chốt; ds: [(mã, dòng)]."""
    from khuon.ke_hoach import dia_chi, o_gia_tri
    sau = {t: dict(c) for t, c in before_cells.items()}
    for t, c, v in o_gia_tri(blocks):
        sau.setdefault(t, {})[c] = v
    out, thieu = [], []
    for ma, row in ds:
        cf = giai[ma]
        col, tab = cf['cot'], cf['tab']
        o = f"{col['truoc_chot']}{row}"
        cu = before_cells.get(tab, {})
        if o not in cu:
            thieu.append(f'{tab}!{o}')
            continue
        if str(cu.get(o) or '').strip():
            continue
        v = o_truoc_chot(trang_thai_o(cu, col, row), trang_thai_o(sau.get(tab, {}), col, row))
        if v:
            out.append(dict(cell=dia_chi(tab, o), value=v))
    return out, thieu


def keo_truoc_chot(b):
    """Kèo lúc phân tích trước trận của dòng hồ sơ b (truoc_chot của lượt chốt); không chốt → chính b."""
    tr = b.get('truoc_chot')
    if not b.get('chot') or not tr:
        return b
    return dict(b, t=tr.get('t'), side=tr.get('side'), line=tr.get('line'), odds=tr.get('odds'),
                pri=tr.get('pri'), top=tr.get('top'), r37=None,   # phân tích trước trận: vốn theo tier (không R gợi ý)
                **({'rdx': dict(r=tr['r'])} if tr.get('r') is not None else {}))   # từ 24/12: R đề xuất lúc phân tích (mục 46)


def doi_cua(b):
    tr = b.get('truoc_chot') or {}
    return bool(b.get('chot') and tr) and (tr.get('side'), tr.get('line')) != (b.get('side'), b.get('line'))


def ghep_nhom(truoc, sau):
    """(e) RR ngày/tuần: mỗi nhóm 2 dòng – '<nhóm>' theo phân tích trước trận, '<nhóm>, 20p trước trận' theo bản chốt."""
    out = {}
    for k in list(dict.fromkeys([*truoc, *sau])):
        out[k] = truoc.get(k)
        out[k + NHAN_CHOT] = sau.get(k)
    return out


# ---------------- khung A5 ----------------
def _r(c, het):
    return f'${c}$150:${c}${het}'


def _chung(c, het):
    """Biến dùng chung của khối TOP / Ưu tiên (trong ARRAYFORMULA(LET(...)))."""
    r = lambda k: _r(c[k], het)
    return (f'dd;{r("ngay")}=ngay;g;IF(ISNUMBER({r("gio")});TEXT({r("gio")};"hh:mm");{r("gio")});tr;{r("tran")};'
            f'cs;{r("phan_tich")};odn;IF({r("gia")}="";"";{r("gia")});ti;IF({r("tier")}="";"";{r("tier")});'
            f'ay;{r("ket_luan")};sn;IF({r("truoc_chot")}="";"";{r("truoc_chot")});'
            f'kqs;IF({r("ket_qua")}<>"";{r("ket_qua")};IF({r("gia")}="";"Chờ giá";"Chưa đá"));tts;IF({r("thuc_te")}="";"";{r("thuc_te")});'
            'f;LAMBDA(k;MAP(sn;LAMBDA(x;IFERROR(REGEXEXTRACT(x;"^(?:[^|]*\\|){"&k&"}([^|]*)");""))));'
            'tT;IF(sn="";ti;f(0));cT;IF(sn="";cs;f(1));oT;IF(sn="";odn;f(2));'
            f'kqT;IF(sn="";kqs;IF({r("kq_truoc")}<>"";{r("kq_truoc")};IF((cT=cs)+({r("ket_qua")}="");kqs;"Chờ số liệu")));'
            've;LAMBDA(o;n;IF(TO_TEXT(o)=TO_TEXT(n);n;TO_TEXT(o)&" → "&TO_TEXT(n)));')


def _cot(keys, kN, kT, arrN, arrO, khi_bo=None):
    """Một cột hiển thị của suất TOP/Ưu tiên: không đổi → giá trị hiện tại; chuyển sang kèo khác hoặc đổi cửa/odds/tier
    → 'trước → sau'; không có kèo nào nhận suất → giữ dòng kèo lúc đầu (nhãn TOP/Ưu tiên trống nếu kèo hạ khỏi A/B)
    (giá trị trước chốt; cột Tier ghi 'trước → tier chốt
    của chính kèo đó')."""
    bo = khi_bo or f'INDEX({arrO};j)'
    return (f'MAP({keys};LAMBDA(k;LET(i;IFNA(XMATCH(k;{kN});0);j;IFNA(XMATCH(k;{kT});0);'
            f'IF(i;IF(j;ve(INDEX({arrO};j);INDEX({arrN};i));INDEX({arrN};i));IF(j;{bo};"")))))')


def khoi_top(c, het):
    top = 'MAP(ay;LAMBDA(x;IFERROR(UPPER(REGEXEXTRACT(x;"(?i)TOP [12]"));"")))'
    data = ('ARRAYFORMULA(LET(' + _chung(c, het) +
            f'tN;{top};tPT;IF(sn="";tN;MAP(f(3);LAMBDA(x;IFERROR(UPPER(REGEXEXTRACT(x;"(?i)TOP [12]"));""))));'
            'kN;IF(dd*(tN<>"");g&"|"&tN;"#");kT;IF(dd*(tPT<>"");g&"|"&tPT;"#");' + KG +
            'IF(SUM(--(kN<>"#"))+SUM(--(kT<>"#"))=0;HSTACK("Chưa có kèo TOP cho ngày này";"";"";"";"";"";"";"");'
            'LET(ks;SORT(UNIQUE(FILTER(VSTACK(kN;kT);VSTACK(kN;kT)<>"#")));'
            'HSTACK(MAP(ks;LAMBDA(k;REGEXEXTRACT(k;"^[^|]*")));' + NHAN_SUAT + ';'
            + _cot('ks', 'kN', 'kT', 'tr', 'tr') + ';'
            + _cot('ks', 'kN', 'kT', 'cs', 'cT') + ';'
            + _cot('ks', 'kN', 'kT', 'odn', 'oT') + ';'
            + _cot('ks', 'kN', 'kT', 'ti', 'tT', 've(INDEX(tT;j);INDEX(ti;j))') + ';'
            'MAP(ks;LAMBDA(k;LET(i;IFNA(XMATCH(k;kN);0);j;IFNA(XMATCH(k;kT);0);IF(i;INDEX(kqs;i);INDEX(kqT;j)))));'
            'MAP(ks;LAMBDA(k;LET(i;IFNA(XMATCH(k;kN);0);j;IFNA(XMATCH(k;kT);0);INDEX(tts;IF(i;i;j))))))))))')
    return data


def khoi_uu_tien(c, het):
    uu = 'MAP(ay;LAMBDA(x;IFERROR(REGEXEXTRACT(x;"^Ưu tiên [12]");"")))'
    nhan_top = 'MAP(ay;LAMBDA(x;IFERROR(REGEXEXTRACT(x;"(?i)★ TOP [12] KHUNG [0-9:]+");"")))'
    data = ('ARRAYFORMULA(LET(' + _chung(c, het) +
            f'uN;{uu};uPT;IF(sn="";uN;f(4));nt;{nhan_top};ntT;IF(sn="";nt;f(3));'
            'kN;IF(dd*(uN<>"");g&"|"&tr&"|"&uN;"#");kT;IF(dd*(uPT<>"");g&"|"&tr&"|"&uPT;"#");' + KG +
            'IF(SUM(--(kN<>"#"))+SUM(--(kT<>"#"))=0;HSTACK("Không có kèo Ưu tiên";"";"";"";"";"";"";"");'
            'LET(ks;SORT(UNIQUE(FILTER(VSTACK(kN;kT);VSTACK(kN;kT)<>"#")));'
            'HSTACK(MAP(ks;LAMBDA(k;REGEXEXTRACT(k;"^[^|]*\\|([^|]*)")));'
            + _cot('ks', 'kN', 'kT', 'cs', 'cT') + ';'
            + _cot('ks', 'kN', 'kT', 'odn', 'oT') + ';'
            + _cot('ks', 'kN', 'kT', 'ti', 'tT', 've(INDEX(tT;j);INDEX(ti;j))') + ';'
            'MAP(ks;LAMBDA(k;LET(i;IFNA(XMATCH(k;kN);0);j;IFNA(XMATCH(k;kT);0);IF(i;INDEX(kqs;i);INDEX(kqT;j)))));'
            'MAP(ks;LAMBDA(k;LET(i;IFNA(XMATCH(k;kN);0);j;IFNA(XMATCH(k;kT);0);' + TOP_UT + ')));'
            'MAP(ks;LAMBDA(k;LET(i;IFNA(XMATCH(k;kN);0);j;IFNA(XMATCH(k;kT);0);INDEX(tts;IF(i;i;j)))));'
            + NHAN_SUAT + ')))))')
    return data


def _thay_khoi(f, tieu_de, moi):
    """Thay phần dữ liệu của khối (ngay sau dòng tiêu đề cột) đến trước 'MAKEARRAY(1;8…' kế tiếp."""
    i = f.index(f'HSTACK("{tieu_de}"')
    j = f.index('HSTACK("', i + 10)          # dòng tiêu đề cột
    j = f.index(';', f.index(')', j)) + 1   # hết HSTACK tiêu đề cột (không có ngoặc lồng)
    k = f.index(';MAKEARRAY(1;8;LAMBDA(r;c;""))', j)
    return f[:j] + moi + f[k:]


def them_doi_chot(formula, c, het):
    """Đổi khung A5 sang mục 38. c = cấu hình cột (GIAI[ma]['cot']); chạy lại không đổi."""
    # sửa lỗi 18/12: odds khối TOP/Ưu tiên từng bị TEXT(…;"0,0##") làm hiện "0.02" – giữ số gốc
    f = re.sub(r'odn;IF\((\$[A-Z]+\$150:\$[A-Z]+\$\d+)="";"";TEXT\(\1;"0,0##"\)\)', r'odn;IF(\1="";"";\1)', formula)
    from rules.rr_tier import them_r37
    if DAU_HIEU in f:
        return them_r37(bo_suat_ha_tier(f), _r(c['ket_luan'], het))   # Nam 19/12: bỏ suất kèo hạ C; vốn = R gợi ý
    r = lambda k: _r(c[k], het)
    # (a) cột Tier của NHẬN ĐỊNH & TIER
    cu = f'IF({r("tier")}="";"";{r("tier")});{r("nguon")}'
    if f.count(cu) != 1:
        raise ValueError('C38.1 A5: không thấy đúng 1 cột Tier của khối NHẬN ĐỊNH & TIER')
    moi = (f'MAP({r("tier")};{r("truoc_chot")};LAMBDA(t;s;LET(p;IFERROR(REGEXEXTRACT(s;"^([^|]*)\\|");"");'
           f'IF(OR(p="";p=t);t;p&" → "&t))));{r("nguon")}')
    f = f.replace(cu, moi)
    # (b)(c) khối TOP và Ưu tiên
    f = _thay_khoi(f, TIEU_DE_TOP, khoi_top(c, het))
    f = _thay_khoi(f, TIEU_DE_UT, khoi_uu_tien(c, het))
    # (e) bảng RR theo nhóm: 2 dòng / nhóm
    a = f.find('ff;LAMBDA(lbl;m;LET(')
    het_ff = '"0.0%")))));'
    b = f.find(het_ff, a)
    if a < 0 or b < 0 or 'pl;plgoc*vn;' not in f:
        raise ValueError('C38.3 A5: không thấy định nghĩa ff / pl theo tier (mục 17) để tách dòng 20p trước trận')
    cu_ff = f[a:b + len(het_ff)]
    than = cu_ff[len('ff;LAMBDA(lbl;m;'):-2]
    for a, b in (('kq', 'xK'), ('od', 'xO'), ('pl', 'xP'), ('vn', 'xV'), ('chot', 'xC')):
        than = re.sub(rf'(?<![A-Za-z$]){a}(?![A-Za-z(])', b, than)
    gg = f'gg;LAMBDA(lbl;m;xK;xO;xP;xV;xC;{than});'
    tier, ngay = r('tier'), r('ngay')
    rx = lambda col, n: f'MAP({col};LAMBDA(x;IFERROR(REGEXEXTRACT(x;"^(?:[^|]*\\|){{{n}}}([^|]*)");"")))'
    sn = f'IF({r("truoc_chot")}="";"";{r("truoc_chot")})'
    truoc = (f'sn;{sn};tiT;IF(sn="";{tier};{rx("sn", 0)});'
             f'odT;IF(sn="";od;IFERROR(VALUE({rx("sn", 2)});0));'
             f'kqT;IF(sn="";kq;IF({r("kq_truoc")}<>"";{r("kq_truoc")};IF({rx("sn", 1)}=keo;kq;IF(kq="";"";"Chờ số liệu"))));'
             f'vnT;IF(IFERROR(1*{ngay};0)>=46374;IF(tiT="A";1,5;IF(tiT="B";1;IF(tiT="C+";0,5;0,25)));1);'
             'plT;IF(REGEXMATCH(kqT;"^Thắng nửa");(odT-1)/2;IF(REGEXMATCH(kqT;"^Thắng");odT-1;'
             'IF(REGEXMATCH(kqT;"^Thua nửa");-0,5;IF(REGEXMATCH(kqT;"^Thua");-1;0))))*vnT;'
             'chotT;REGEXMATCH(kqT;"^(Thắng|Thua|Hoàn)");'
             f'uuT;IF(sn="";uu;{rx("sn", 4)}<>"");tpT;IF(sn="";tp;REGEXMATCH({rx("sn", 3)};"(?i)TOP"));')
    f = f.replace(cu_ff, truoc + gg + 'ff;LAMBDA(lbl;m;gg(lbl;m;kq;od;pl;vn;chot));'
                  'fT;LAMBDA(lbl;m;gg(lbl;m;kqT;odT;plT;vnT;chotT));', 1)
    the = 'NOT(REGEXMATCH(keo;"(?i)thẻ"))'
    nhom = [('★ TOP khung giờ (trừ thẻ)', f'tp*{the}', f'tpT*{the}'),
            ('2 kèo ưu tiên/trận (trừ thẻ)', f'uu*{the}', f'uuT*{the}')]
    nhom += [(f'Tier {t} (trừ thẻ)', f'({tier}="{t}")*{the}', f'(tiT="{t}")*{the}') for t in ('A', 'B', 'C+', 'C')]
    nhom += [('Toàn bộ kèo có odds (trừ thẻ)', f'(od>1)*{the}', f'(odT>1)*{the}'),
             ('KÈO THẺ • RR RIÊNG (mục 29)', '(od>1)*REGEXMATCH(keo;"(?i)thẻ")', '(odT>1)*REGEXMATCH(keo;"(?i)thẻ")')]
    for lbl, m_sau, m_truoc in nhom:
        cu = f'ff("{lbl}";{m_sau})'
        if f.count(cu) != 1:
            raise ValueError(f'C38.3 A5: không thấy đúng 1 dòng "{lbl}" của BẢNG RR THEO NHÓM')
        f = f.replace(cu, f'fT("{lbl}";{m_truoc});ff("{lbl}{NHAN_CHOT}";{m_sau})')
    return them_r37(f, r('ket_luan'))   # Nam 19/12: dòng 20p trước trận lấy vốn = R gợi ý mục 37


def loi_doi_chot(formula):
    """Cổng C38: khung chuẩn A5 phải có mục 38."""
    f = str(formula)
    if 'BẢNG RR THEO NHÓM' not in f or 'ff;LAMBDA(' not in f:
        return []
    errs = []
    if DAU_HIEU not in f or NHAN_CHOT not in f:
        errs.append('C38.3 A5 bảng RR chưa tách dòng ", 20p trước trận"')
    if 'kT;IF(dd*(tPT<>"")' not in f or 'kT;IF(dd*(uPT<>"")' not in f:
        errs.append('C38.2 A5 khối TOP/Ưu tiên chưa ghi chuyển suất lúc chốt')
    if KG not in f or f.count(NHAN_SUAT) != 2 or TOP_UT not in f or 'VSTACK(kN;kG)' in f:
        errs.append('C38.5 A5 khối TOP/Ưu tiên: kèo hạ khỏi A/B lúc chốt phải giữ dòng, để trống nhãn TOP/Ưu tiên (Nam 19/12)')
    if '"0,0##"' in f:
        errs.append('C38.2 A5 odds khối TOP/Ưu tiên bị định dạng TEXT sai (hiện 0.02) – phải giữ số odds gốc')
    return errs


# ---------------- màu tier (định dạng có điều kiện cột D khung A5) ----------------
RX_MAU_CU = re.compile(r'=AND\(\$D5="(A|B|C\+?)";\$A5<>"Trận"\)')


def dk_mau_tier(t):
    """Ô Tier 'C → B' tô màu theo tier sau mũi tên (tier mới)."""
    return f'=AND(REGEXMATCH(TO_TEXT($D5);"(^|→ ){re.escape(t)}$");$A5<>"Trận")'


def ke_hoach_mau_tier(sheets, sheet_ids):
    """requests updateConditionalFormatRule: đổi quy tắc màu tier '=AND($D5="B";…)' sang so tier sau mũi tên.
    sheets: spreadsheets.get(fields=sheets(properties(sheetId),conditionalFormats))['sheets']."""
    req = []
    for sh in sheets:
        sid = sh['properties']['sheetId']
        if sid not in sheet_ids:
            continue
        for i, rule in enumerate(sh.get('conditionalFormats', [])):
            cond = (rule.get('booleanRule') or {}).get('condition') or {}
            v = (cond.get('values') or [{}])[0].get('userEnteredValue', '')
            m = RX_MAU_CU.fullmatch(v)
            if m:
                moi = __import__('copy').deepcopy(rule)
                moi['booleanRule']['condition']['values'][0]['userEnteredValue'] = dk_mau_tier(m[1])
                req.append({'updateConditionalFormatRule': {'index': i, 'sheetId': sid, 'rule': moi}})
    return req


def loi_mau_tier(sheets, sheet_ids):
    """Cổng C38.4: còn quy tắc màu tier so khớp tuyệt đối (ô 'C → B' sẽ không được tô màu)."""
    return [f'C38.4 sheet {r["updateConditionalFormatRule"]["sheetId"]}: quy tắc màu tier #{r["updateConditionalFormatRule"]["index"]} '
            'chưa tô theo tier sau mũi tên' for r in ke_hoach_mau_tier(sheets, sheet_ids)]


# Nam 19/12 09:19: ô Tier ở khối ★ TOP (cột F) cũng tô màu theo tier mới ('B → C' tô màu C); khối 2 kèo ưu tiên dùng cột D
# nên đã theo quy tắc màu tier cột D.
RX_MAU_D = re.compile(r'=AND\(REGEXMATCH\(TO_TEXT\(\$D5\);"\(\^\|→ \)(A|B|C\\\+|C)\$"\);\$A5<>"Trận"\)')


def dk_mau_tier_top(t):
    return (f'=AND(REGEXMATCH(TO_TEXT($F5);"(^|→ ){t}$");COUNTIF($A$5:$A5;"{TIEU_DE_TOP[:28]}*")>0;'
            f'COUNTIF($A$5:$A5;"{TIEU_DE_UT[:14]}*")=0)')


def _dk(rule):
    return (((rule.get('booleanRule') or {}).get('condition') or {}).get('values') or [{}])[0].get('userEnteredValue', '')


def ke_hoach_mau_tier_top(sheets, sheet_ids):
    """requests: màu tier cho cột Tier (F) của khối ★ TOP, cùng màu quy tắc tier cột D, đặt ĐẦU danh sách (index 0)
    để thắng luật tô nền sọc dòng chẵn (bài học 03 ghi 19/12). Luật đã có mà đứng sau luật sọc → xóa rồi thêm lại ở đầu."""
    req = []
    for sh in sheets:
        sid = sh['properties']['sheetId']
        if sid not in sheet_ids:
            continue
        rules = sh.get('conditionalFormats', [])
        soc = next((i for i, r in enumerate(rules) if 'ISEVEN(MATCH(' in _dk(r)), len(rules))
        xoa, them = [], []
        for t_rule in rules:
            m = RX_MAU_D.fullmatch(_dk(t_rule))
            if not m or any(x.get('startColumnIndex') != 3 for x in t_rule.get('ranges', [])):
                continue
            moi_dk = dk_mau_tier_top(m[1])
            co = [i for i, r in enumerate(rules) if _dk(r) == moi_dk]
            if co and all(i < soc for i in co):
                continue
            xoa += co
            them.append({'ranges': [{'sheetId': sid, 'startRowIndex': 4, 'endRowIndex': 800, 'startColumnIndex': 5, 'endColumnIndex': 6}],
                         'booleanRule': {'condition': {'type': 'CUSTOM_FORMULA', 'values': [{'userEnteredValue': moi_dk}]},
                                         'format': t_rule['booleanRule'].get('format', {})}})
        req += [{'deleteConditionalFormatRule': {'sheetId': sid, 'index': i}} for i in sorted(set(xoa), reverse=True)]
        req += [{'addConditionalFormatRule': {'index': 0, 'rule': r}} for r in them]
    return req


def loi_mau_tier_top(sheets, sheet_ids):
    """Cổng C38.6: cột Tier khối ★ TOP chưa tô màu theo tier mới."""
    return [f'C38.6 sheet {r["addConditionalFormatRule"]["rule"]["ranges"][0]["sheetId"]}: cột Tier khối ★ TOP chưa có màu '
            '(hoặc đứng sau luật nền sọc) ' + r['addConditionalFormatRule']['rule']['booleanRule']['condition']['values'][0]['userEnteredValue']
            for r in ke_hoach_mau_tier_top(sheets, sheet_ids) if 'addConditionalFormatRule' in r]
