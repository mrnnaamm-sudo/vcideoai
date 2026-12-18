"""A1 mục 38 (Nam 18/12/2026, "/#", mọi tab kèo): HIỂN THỊ THAY ĐỔI LÚC CHỐT T−20 Ở KHUNG A5.

Lượt chốt T−20 lưu ẢNH TRƯỚC CHỐT của từng dòng kèo vào cột `truoc_chot` (BN; CL BK) dạng
    '<tier>|<cửa như cột AS>|<odds>|<nhãn TOP như AY>|<Ưu tiên n>'
(chỉ ghi khi lượt chốt làm đổi tier, cửa/mốc, odds, TOP hoặc Ưu tiên; dòng không đổi để trống = trước chốt giống hiện tại).
Lượt chấm ghi kết quả của CỬA TRƯỚC CHỐT vào cột `kq_truoc` (BO; CL BL) khi cửa/mốc trước chốt khác cửa chốt.

Khung A5 (bộ máy dựng, không gõ tay):
  (a) NHẬN ĐỊNH & TIER – cột Tier: kèo đổi tier ghi 'C → B' (màu theo tier mới); TOP/Ưu tiên lấy theo bản chốt
      (kèo mất TOP/Ưu tiên thì ô trống, kèo mới nhận thì hiện nhãn mới).
  (b) ★ KÈO ƯU TIÊN MỖI KHUNG GIỜ (TOP 1 – TOP 2) và (c) 2 KÈO / HƯỚNG ƯU TIÊN MỖI TRẬN: mỗi suất TOP/Ưu tiên
      chuyển sang kèo khác ở lượt chốt ghi ngay trong ô 'trước → sau': Trận A → B • cửa → cửa • odds → odds •
      tier → tier; không có kèo nào nhận suất → giữ kèo lúc đầu, chỉ cột Tier ghi 'B → C' (Nam sửa 18/12 11:13).
  (d) KẾT QUẢ CÁC TRẬN • RR: theo bản chốt T−20 (như cũ).
  (e) BẢNG RR THEO NHÓM: mỗi nhóm 2 dòng – '<nhóm>' (theo phân tích trước trận) và '<nhóm>, 20p trước trận'
      (theo bản chốt). RR tuần chia cùng cách (khuon/rr_tuan… dùng rules/doi_chot.tach_truoc_chot).
"""
import re

SEP = '|'
NHAN_CHOT = ', 20p trước trận'
TIEU_DE_TOP = '★ KÈO ƯU TIÊN MỖI KHUNG GIỜ (TOP 1 – TOP 2)'
TIEU_DE_UT = '2 KÈO / HƯỚNG ƯU TIÊN MỖI TRẬN'
DAU_HIEU = 'fT;LAMBDA('   # khung đã có mục 38


def _so(x):
    return '' if x in (None, '') else f'{float(x):g}'.replace('.', ',')


def anh_o(tier, cua, odds, top, uu):
    """Giá trị ô BN: ảnh trước chốt."""
    return SEP.join(str(x or '').replace(SEP, '/') for x in (tier, cua, _so(odds), top, uu))


def doc_anh(s):
    p = (str(s or '').split(SEP) + [''] * 5)[:5]
    return dict(t=p[0], cua=p[1], odds=p[2], top=p[3], uu=p[4]) if s else None


def o_truoc_chot(truoc, sau):
    """truoc/sau: dict t, cua, odds, top, uu (cửa như cột AS). Trả '' khi lượt chốt không đổi gì cần hiển thị."""
    k = ('t', 'cua', 'top', 'uu')
    if all(str(truoc.get(x) or '') == str(sau.get(x) or '') for x in k) and _so(truoc.get('odds')) == _so(sau.get('odds')):
        return ''
    return anh_o(truoc.get('t'), truoc.get('cua'), truoc.get('odds'), truoc.get('top'), truoc.get('uu'))


# ---------------- khung A5 ----------------
def _r(c, het):
    return f'${c}$150:${c}${het}'


def _chung(c, het):
    """Biến dùng chung của khối TOP / Ưu tiên (trong ARRAYFORMULA(LET(...)))."""
    r = lambda k: _r(c[k], het)
    return (f'dd;{r("ngay")}=ngay;g;IF(ISNUMBER({r("gio")});TEXT({r("gio")};"hh:mm");{r("gio")});tr;{r("tran")};'
            f'cs;{r("phan_tich")};odn;IF({r("gia")}="";"";TEXT({r("gia")};"0,0##"));ti;IF({r("tier")}="";"";{r("tier")});'
            f'ay;{r("ket_luan")};sn;IF({r("truoc_chot")}="";"";{r("truoc_chot")});'
            f'kqs;IF({r("ket_qua")}<>"";{r("ket_qua")};IF({r("gia")}="";"Chờ giá";"Chưa đá"));tts;IF({r("thuc_te")}="";"";{r("thuc_te")});'
            'f;LAMBDA(k;MAP(sn;LAMBDA(x;IFERROR(REGEXEXTRACT(x;"^(?:[^|]*\\|){"&k&"}([^|]*)");""))));'
            'tT;IF(sn="";ti;f(0));cT;IF(sn="";cs;f(1));oT;IF(sn="";odn;f(2));'
            f'kqT;IF(sn="";kqs;IF({r("kq_truoc")}<>"";{r("kq_truoc")};IF((cT=cs)+({r("ket_qua")}="");kqs;"Chờ số liệu")));'
            've;LAMBDA(o;n;IF(TO_TEXT(o)=TO_TEXT(n);n;TO_TEXT(o)&" → "&TO_TEXT(n)));')


def _cot(keys, kN, kT, arrN, arrO, khi_bo=None):
    """Một cột hiển thị của suất TOP/Ưu tiên: không đổi → giá trị hiện tại; chuyển sang kèo khác hoặc đổi cửa/odds/tier
    → 'trước → sau'; không có kèo nào nhận suất → giữ kèo lúc đầu (giá trị trước chốt; cột Tier ghi 'trước → tier chốt
    của chính kèo đó')."""
    bo = khi_bo or f'INDEX({arrO};j)'
    return (f'MAP({keys};LAMBDA(k;LET(i;IFNA(XMATCH(k;{kN});0);j;IFNA(XMATCH(k;{kT});0);'
            f'IF(i;IF(j;ve(INDEX({arrO};j);INDEX({arrN};i));INDEX({arrN};i));IF(j;{bo};"")))))')


def khoi_top(c, het):
    top = 'MAP(ay;LAMBDA(x;IFERROR(UPPER(REGEXEXTRACT(x;"(?i)TOP [12]"));"")))'
    data = ('ARRAYFORMULA(LET(' + _chung(c, het) +
            f'tN;{top};tPT;IF(sn="";tN;MAP(f(3);LAMBDA(x;IFERROR(UPPER(REGEXEXTRACT(x;"(?i)TOP [12]"));""))));'
            'kN;IF(dd*(tN<>"");g&"|"&tN;"#");kT;IF(dd*(tPT<>"");g&"|"&tPT;"#");'
            'ks;SORT(UNIQUE(FILTER(VSTACK(kN;kT);VSTACK(kN;kT)<>"#")));'
            'HSTACK(MAP(ks;LAMBDA(k;REGEXEXTRACT(k;"^[^|]*")));MAP(ks;LAMBDA(k;REGEXEXTRACT(k;"[^|]*$")));'
            + _cot('ks', 'kN', 'kT', 'tr', 'tr') + ';'
            + _cot('ks', 'kN', 'kT', 'cs', 'cT') + ';'
            + _cot('ks', 'kN', 'kT', 'odn', 'oT') + ';'
            + _cot('ks', 'kN', 'kT', 'ti', 'tT', 've(INDEX(tT;j);INDEX(ti;j))') + ';'
            'MAP(ks;LAMBDA(k;LET(i;IFNA(XMATCH(k;kN);0);j;IFNA(XMATCH(k;kT);0);IF(i;INDEX(kqs;i);INDEX(kqT;j)))));'
            'MAP(ks;LAMBDA(k;LET(i;IFNA(XMATCH(k;kN);0);j;IFNA(XMATCH(k;kT);0);INDEX(tts;IF(i;i;j))))))))')
    return f'IFERROR({data};HSTACK("Chưa có kèo TOP cho ngày này";"";"";"";"";"";"";""))'


def khoi_uu_tien(c, het):
    uu = 'MAP(ay;LAMBDA(x;IFERROR(REGEXEXTRACT(x;"^Ưu tiên [12]");"")))'
    nhan_top = 'MAP(ay;LAMBDA(x;IFERROR(REGEXEXTRACT(x;"(?i)★ TOP [12] KHUNG [0-9:]+");"")))'
    data = ('ARRAYFORMULA(LET(' + _chung(c, het) +
            f'uN;{uu};uPT;IF(sn="";uN;f(4));nt;{nhan_top};ntT;IF(sn="";nt;f(3));'
            'kN;IF(dd*(uN<>"");g&"|"&tr&"|"&uN;"#");kT;IF(dd*(uPT<>"");g&"|"&tr&"|"&uPT;"#");'
            'ks;SORT(UNIQUE(FILTER(VSTACK(kN;kT);VSTACK(kN;kT)<>"#")));'
            'HSTACK(MAP(ks;LAMBDA(k;REGEXEXTRACT(k;"^[^|]*\\|([^|]*)")));'
            + _cot('ks', 'kN', 'kT', 'cs', 'cT') + ';'
            + _cot('ks', 'kN', 'kT', 'odn', 'oT') + ';'
            + _cot('ks', 'kN', 'kT', 'ti', 'tT', 've(INDEX(tT;j);INDEX(ti;j))') + ';'
            'MAP(ks;LAMBDA(k;LET(i;IFNA(XMATCH(k;kN);0);j;IFNA(XMATCH(k;kT);0);IF(i;INDEX(kqs;i);INDEX(kqT;j)))));'
            'MAP(ks;LAMBDA(k;LET(i;IFNA(XMATCH(k;kN);0);j;IFNA(XMATCH(k;kT);0);IF(i;INDEX(nt;i);INDEX(ntT;j)))));'
            'MAP(ks;LAMBDA(k;LET(i;IFNA(XMATCH(k;kN);0);j;IFNA(XMATCH(k;kT);0);INDEX(tts;IF(i;i;j)))));'
            'MAP(ks;LAMBDA(k;REGEXEXTRACT(k;"[^|]*$"))))))')
    return f'IFERROR({data};HSTACK("Không có kèo Ưu tiên";MAKEARRAY(1;7;LAMBDA(r;c;""))))'


def _thay_khoi(f, tieu_de, moi):
    """Thay phần dữ liệu của khối (ngay sau dòng tiêu đề cột) đến trước 'MAKEARRAY(1;8…' kế tiếp."""
    i = f.index(f'HSTACK("{tieu_de}"')
    j = f.index('HSTACK("', i + 10)          # dòng tiêu đề cột
    j = f.index(';', f.index(')', j)) + 1   # hết HSTACK tiêu đề cột (không có ngoặc lồng)
    k = f.index(';MAKEARRAY(1;8;LAMBDA(r;c;""))', j)
    return f[:j] + moi + f[k:]


def them_doi_chot(formula, c, het):
    """Đổi khung A5 sang mục 38. c = cấu hình cột (GIAI[ma]['cot']); chạy lại không đổi."""
    f = formula
    if DAU_HIEU in f:
        return f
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
    return f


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
    return errs
