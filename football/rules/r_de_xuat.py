"""A1 mục 46 (Nam 23/12/2026, "/#", mọi tab kèo): R ĐỀ XUẤT – số R của từng kèo, cũng là vốn tính RR.

Áp cho kèo của trận đá từ 24/12/2026 (giờ VN), cả phân tích trước trận, lượt chốt T−20 và kèo rung mục 45. Trận trước đó giữ
nguyên cách cũ (vốn theo tier mục 17, R gợi ý mục 37(b)); hai bản RR không cộng chung.

Cách tính: R = 15 × EV / (odds − 1) × hệ số tier (A, B: 1 • C+: 0,5 • C: 0,25), chấp góc FT nhân thêm 0,5 (bị mục 30(c)
phản bác thì nhân 0,5 lần nữa), làm tròn 0,1R.
Trần: C+ 0,8R • C 0,5R • A, B không có mức tối thiểu hay tối đa.
0R: EV dưới 2%; chưa có giá; kèo tier C vì một quy tắc bắt bỏ (VE_C), vì thiếu nguồn hoặc là kèo thẻ.
Chỉ đặt vốn: không đổi tier, Ưu tiên, ngưỡng hay trọng số. R khóa trong hồ sơ trước giờ đá ('rdx'), không tính lại sau kết quả.

RR bản mới lũy kế từ 0 (chỉ đọc hồ sơ):  python3 -B rules/r_de_xuat.py [--tu 2026-12-24] [--den 2027-01-03]
"""
import datetime as dt
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

NGAY = dt.date(2026, 12, 24)
SERIAL = (NGAY - dt.date(1899, 12, 30)).days   # 46380: số ngày Google Sheets
HE_SO = 15
HE_SO_TIER = {'A': 1.0, 'B': 1.0, 'C+': 0.5, 'C': 0.25}
TRAN = {'C+': 0.8, 'C': 0.5}
HE_SO_CHC = 0.5
EV_MIN = 0.02
# Bước chấm đưa kèo THẲNG về C hoặc phản bác cửa chọn: 14(1) giá đi ngược, 15 thiếu mẫu, 23(c) hết động lực, 28 và 30(c) lối đá
# phản bác, 37(a) đội hình lệch, 40 nhóm kèo bị khóa C.
VE_C = ('14(1)', '15', '23(c)', '28', '30(c)', '37(a)', '40')


def _vn(x):
    return f'{float(x):g}'.replace('.', ',')


def chu(r):
    """'1,2R'"""
    return _vn(r) + 'R'


def ap(ngay):
    """Kèo của ngày đá này (date hoặc 'YYYY-MM-DD', giờ VN) thuộc hệ R đề xuất."""
    if ngay is None:
        return False
    if isinstance(ngay, dt.datetime):
        ngay = ngay.date()
    return (ngay if isinstance(ngay, dt.date) else dt.date.fromisoformat(str(ngay)[:10])) >= NGAY


def ngay_vn(kick):
    t = dt.datetime.fromisoformat(str(kick).replace('Z', '+00:00'))
    return (t.astimezone(dt.timezone(dt.timedelta(hours=7))) if t.tzinfo else t).date()


def tinh(t, ev, odds, mk, phan_bac=False, bo=None):
    """→ dict(r, ly). bo: lý do bắt buộc 0R (nếu có)."""
    if not odds or odds <= 1 or ev is None:
        return dict(r=0.0, ly='chưa có giá')
    if bo is None and ev < EV_MIN:
        bo = 'EV dưới 2%'
    if bo:
        return dict(r=0.0, ly=bo)
    r = HE_SO * ev / (odds - 1) * HE_SO_TIER.get(t, HE_SO_TIER['C'])
    ly = f"{HE_SO} × EV {_vn(round(100 * ev, 1))}% ÷ {_vn(round(odds - 1, 3))}"
    if t not in ('A', 'B'):
        ly += f" × {_vn(HE_SO_TIER.get(t, HE_SO_TIER['C']))} (tier {t})"
    if mk == 'chc':
        r *= HE_SO_CHC
        ly += ' × 0,5 (chấp góc)'
        if phan_bac:
            r *= HE_SO_CHC
            ly += ' × 0,5 (lối đá phản bác)'
    tran = TRAN.get(t, TRAN['C'] if t not in ('A', 'B') else None)
    if tran is not None and r > tran:
        r = tran
        ly += f", trần {t} {chu(tran)}"
    return dict(r=math.floor(r * 10 + 0.5 + 1e-9) / 10, ly=ly)


def _bo(b, t):
    """Lý do 0R của kèo tier C (None nếu không có)."""
    if t != 'C':
        return None
    if b.get('abn'):
        return 'kèo bất thường (mục 16)'
    if b['mk'] == 'card':
        return 'kèo thẻ tier C không vào (mục 5)'
    if b.get('tier_truoc_nguon') not in (None, 'C'):
        return 'thiếu nguồn bắt buộc'
    buoc = next((z[0] for z in b.get('steps') or () if z[2] == 'C' and z[0] in VE_C), None)
    return f'về C theo mục {buoc}' if buoc else None


def cua_dong(b, t=None):
    """R đề xuất của một dòng kèo (dòng đang chấm có 's', hoặc dòng hồ sơ ngày). t: tier giả định (ĐX1)."""
    s = b.get('s') or b
    t = t or b.get('t')
    pb = any(z[0] == '30(c)' and 'phản bác' in str(z[1]) for z in b.get('steps') or ())
    return tinh(t, s.get('ev'), s.get('odds'), b['mk'], pb, _bo(b, t))


def gan(rows):
    """Bộ máy: ghi b['rdx'] cho mọi kèo của trận đá từ 24/12, chạy sau khi tier và Ưu tiên đã xong."""
    for b in rows:
        b.pop('rdx', None)
        if b.get('kick') and 'steps' in b and ap(ngay_vn(b['kick'])):
            b['rdx'] = cua_dong(b)


def r_cua(b):
    """Số R đã khóa trong hồ sơ dòng; không có → None."""
    r = (b.get('rdx') or {}).get('r')
    return None if r is None else float(r)


def chu_ay(b):
    """Cụm ghi trong kết luận AY: 'C+ • 0,6R', 'C • 0,3R', 'C • không vào' (0R), 'R đề xuất 1,2R' (A/B)."""
    r, t = r_cua(b), b['t']
    if t in ('A', 'B'):
        return 'R đề xuất ' + chu(r)
    return 'C • không vào' if t == 'C' and not r else f'{t} • {chu(r)}'


_SO_R = r'(\d+(?:,\d)?)R'


def loi_ay(ay, t, o_r):
    """C09.7 cho trận từ 24/12: chữ tier và số R trong kết luận phải khớp tier và ô R đề xuất của chính dòng."""
    try:
        r = float(str(o_r).replace(',', '.'))
    except ValueError:
        r = 0.0   # 'Chờ giá'
    c = re.search(r'(?<![+\w])C • ' + _SO_R, ay)
    cp = re.search(r'C\+ • ' + _SO_R, ay)
    ab = re.search('R đề xuất ' + _SO_R, ay)
    bo = 'C • không vào' in ay
    co = {'C': cp or ab, 'C+': c or ab or bo}.get(t, c or cp or bo)
    if co:
        return 'có chữ của tier khác'
    m = {'C': c, 'C+': cp}.get(t, ab)
    if t == 'C' and bo and not m:
        return f'ghi "không vào" nhưng ô R đề xuất là {chu(r)}' if r else None
    if not m:
        return 'thiếu số R đề xuất'
    return None if float(m[1].replace(',', '.')) == r else f'ghi {m[1]}R, ô R đề xuất là {chu(r)}'


def tin(b, cua):
    """Dòng tin báo Nam: chỉ kèo tier A/B; kèo khác → None."""
    if b.get('t') not in ('A', 'B') or r_cua(b) is None:
        return None
    return (f"R ĐỀ XUẤT 46 {b['tab']}{b['row']} {b['time']} {b['lab'][:38]} {cua} @{_vn(b['odds'])} • tier {b['t']}: "
            f"{chu(r_cua(b))} ({b['rdx']['ly']})")


def bang_nho(rows, cua):
    """Bảng nhỏ cuối tin phân tích và tin chốt (Nam 25/12): mỗi trận một dòng, cột C+ và cột C, đủ mọi kèo có R trên 0R.
    cua(b) = chữ cửa chọn; trận không có kèo nào thì bỏ dòng; cả lượt không có → danh sách rỗng."""
    tran = {}
    for b in rows:
        if b.get('t') in ('C+', 'C') and b.get('odds') and (r_cua(b) or 0) > 0:
            tran.setdefault((b['kick'], b['lab']), []).append(b)
    if not tran:
        return []

    def o(ds, t):
        ds = sorted((b for b in ds if b['t'] == t), key=lambda b: (-r_cua(b), b['row']))
        return '; '.join(f"{cua(b)} @{_vn(b['odds'])} • {chu(r_cua(b))}" for b in ds) or 'Không có'

    tong = {t: chu(round(sum(r_cua(b) for ds in tran.values() for b in ds if b['t'] == t), 1)) for t in ('C+', 'C')}
    ten = lambda lab: lab.replace(' (Nhà)', '').replace(' (Khách)', '')   # noqa: E731
    return (['BẢNG R KÈO C+ VÀ C', '| Trận | C+ | C |', '|---|---|---|']
            + [f"| {ten(k[1])} | {o(ds, 'C+')} | {o(ds, 'C')} |" for k, ds in sorted(tran.items())]
            + ['', f"Tổng R: C+ {tong['C+']} • C {tong['C']}"])


# ---------------- cổng chặn ----------------
def loi_ho_so(engine, payload=None):
    """C46.1: mọi kèo từ 24/12 có R đúng công thức, đúng trần. C46.2: ô 'R đề xuất' trên Sheet = R trong hồ sơ."""
    loi = []
    for b in engine:
        if not b.get('kick') or not ap(ngay_vn(b['kick'])):
            continue
        o, r = f"{b['tab']} dòng {b['row']} {b['mk']}", r_cua(b)
        if r is None:
            loi.append(f'{o}: C46.1 thiếu R đề xuất')
            continue
        if r != cua_dong(b)['r'] or r < 0 or r > TRAN.get(b['t'], math.inf):
            loi.append(f"{o}: C46.1 R đề xuất {chu(r)} sai cách tính hoặc vượt trần tier {b['t']}")
        d = (payload or {}).get(b['tab'], {})
        d = d.get(str(b['row'])) or d.get(b['row'])
        if d and d['asy'][5] != (r if b.get('odds') else 'Chờ giá'):
            loi.append(f"{o}: C46.2 ô R đề xuất ghi {d['asy'][5]!r}, hồ sơ {chu(r)}")
    return loi


# ---------------- khung A5, A3 ----------------
NHAN_TIER = 'Tier theo mục 8 • A/B: xét Ưu tiên • Mọi kèo có R đề xuất, dùng luôn để tính RR • C+ tối đa 0,8R • C tối đa 0,5R'
TIEU_DE_NHOM = 'Nhóm (vốn = R đề xuất từng kèo; RR mới từ 24/12, không cộng bản cũ)'
_TU = f'ngay>={SERIAL}'
_DAU = 'xR;IF(ISNUMBER('
RX_TIER = re.compile(r'"Tier theo mục 8 [^"]*½R[^"]*"')


def nhan_a3(chuoi_cu, ngay_b1):
    """Ô A3: chữ mới khi ngày chọn từ 24/12, chữ cũ cho ngày trước đó."""
    return f'IF({ngay_b1}>={SERIAL};"{NHAN_TIER}";{chuoi_cu})'


def _mot(f, cu, moi, ten, n=1):
    if f.count(cu) != n:
        raise ValueError(f'C46.3 A5: cần đúng {n} chỗ {ten}, thấy {f.count(cu)}')
    return f.replace(cu, moi)


def _bien(f, ten, cot_ngay, moi):
    """Bọc định nghĩa LET '<ten>;<biểu thức cũ>;' thành IF(ngày kèo ≥ 24/12; moi; biểu thức cũ)."""
    dau = f';{ten};IF('
    if f.count(dau) != 1:
        raise ValueError(f'C46.3 A5: không thấy đúng 1 định nghĩa {ten}')
    i = f.index(dau) + len(ten) + 2
    j, sau, trong = i, 0, False
    while True:
        c = f[j]
        if c == '"':
            trong = not trong
        elif not trong and c in '()':
            sau += 1 if c == '(' else -1
        elif not trong and c == ';' and sau == 0:
            break
        j += 1
    return f'{f[:i]}IF(IFERROR(1*{cot_ngay};0)>={SERIAL};{moi};{f[i:j]}){f[j:]}'


def them_khung(formula, cot, het, dai_rung):
    """Khung A5: cột 'R đề xuất' thay 'Giá lúc', vốn RR = R đề xuất cho ngày từ 24/12; ngày trước giữ nguyên. Chạy lại không đổi.
    Chỉ sửa phần khung chuẩn (đoạn có khối KÈO RUNG); nhánh công thức riêng của ngày cũ nằm sau không đụng."""
    if _DAU in formula:
        return formula
    from rules.doi_chot import NHAN_TOP_KHOI
    r = lambda k: f'${cot[k]}$150:${cot[k]}${het}'   # noqa: E731
    v = lambda k: f'${cot[k]}${dai_rung[0]}:${cot[k]}${dai_rung[1]}'   # noqa: E731
    moc = formula.index(NHAN_TOP_KHOI)
    dau, f = formula[:moc], formula[moc:]
    dau = _mot(dau, '"Tier";"Giá lúc";', f'"Tier";IF({_TU};"R đề xuất";"Giá lúc");', 'tiêu đề Giá lúc')
    dau, n = RX_TIER.subn(lambda m: f'IF({_TU};"{NHAN_TIER}";{m[0]})', dau)
    if n != 1:
        raise ValueError(f'C46.3 A5: cần đúng 1 dòng chú thích tier, thấy {n}')
    # cột R: số → '1,2R'; lượt chốt đổi R → '0,8R → 1,2R' (trường thứ 6 của ảnh trước chốt); chữ (Chờ giá, ngày cũ) giữ nguyên
    neo = f'{r("nguon")};{r("mau_keo")}'
    dau = _mot(dau, neo, f'MAP({r("nguon")};{r("truoc_chot")};LAMBDA(x;s;LET({_DAU}x);TO_TEXT(x)&"R";x);'
                         'p;IFERROR(REGEXEXTRACT(s;"^(?:[^|]*\\|){5}([^|]+)")&"R";"");'
                         f'IF(OR(p="";p=xR;NOT(ISNUMBER(x)));xR;p&" → "&xR))));{r("mau_keo")}', 'cột Giá lúc')
    so_ax = lambda c: f'IF(ISNUMBER({c});{c};0)'   # noqa: E731
    f = _bien(f, 'vn', r('ngay'), so_ax(r('nguon')))
    f = _bien(f, 'vnT', r('ngay'), f'IF(sn="";{so_ax(r("nguon"))};IFERROR(VALUE(MAP(sn;LAMBDA(x;IFERROR(REGEXEXTRACT(x;'
                                   '"^(?:[^|]*\\|){5}([^|]*)");""))));0))')
    f = _bien(f, 'ruV', v('ngay'), so_ax(v('nguon')))
    from rules.rr_tier import TIEU_DE_NHOM as CU
    cu = CU[len('HSTACK('):]
    n = f.count(cu)
    if n not in (1, 2):
        raise ValueError(f'C46.3 A5: thấy {n} tiêu đề nhóm RR theo tier')
    f = f.replace(cu, f'IF({_TU};"{TIEU_DE_NHOM}";{cu})')
    f = _mot(f, '"RR theo tier";"Đánh giá"', f'IF({_TU};"RR";"RR theo tier");"Đánh giá"', 'tiêu đề RR theo tier')
    return dau + f


def loi_khung(formula):
    """Cổng C46.3: khung chuẩn A5 hiện R đề xuất và lấy đúng số đó làm vốn RR."""
    f = str(formula)
    if 'BẢNG RR THEO NHÓM' not in f or 'ff;LAMBDA(' not in f:
        return []
    can = {'cột R đề xuất': f'IF({_TU};"R đề xuất";"Giá lúc")', 'giá trị R đề xuất': _DAU, 'tiêu đề nhóm RR mới': TIEU_DE_NHOM,
           'vốn = R đề xuất': f';0)>={SERIAL};IF(ISNUMBER(', 'vốn trước chốt = R đề xuất': f';0)>={SERIAL};IF(sn="";'}
    return [f'C46.3 A5 thiếu {k}' for k, v in can.items() if v not in f]


# ---------------- RR bản mới ----------------
def tach_ky(tu, den):
    """[(từ, đến)] tách ở mốc 24/12: kỳ có cả hai bản thì tính riêng từng bản, không cộng."""
    tu, den = (x if isinstance(x, dt.date) else dt.date.fromisoformat(str(x)) for x in (tu, den))
    return [(tu, NGAY - dt.timedelta(days=1)), (NGAY, den)] if tu < NGAY <= den else [(tu, den)]


def rr_moi(tu=None, den=None, thu_muc=None):
    """Bảng RR lũy kế của bản mới từ hồ sơ chấm: mỗi nhóm hai dòng (trước trận; 20p trước trận) và kèo rung."""
    from khuon.ket_qua import dong_rr, grp, nhom_rr
    from rules import doi_chot as DC, khung_rung as KG
    goc = Path(thu_muc or ROOT / 'results')
    tu, den = max(str(tu or NGAY), str(NGAY)), str(den or '9999')
    chot, truoc, rung = {}, {}, {}
    for f in sorted(goc.glob('ket_qua_*.json')):
        d = json.loads(f.read_text(encoding='utf-8'))
        if not isinstance(d, dict) or not tu <= str(d.get('ngay')) <= den:
            continue
        for ten, ds in ((chot, d['keo']), (truoc, d.get('keo_truoc_chot') or d['keo'])):
            ten.update({(d['ngay'], o['tab'], o['row']): o for o in ds})
        rung.update({(d['ngay'], o['mid'], o['mk']): o for o in d.get('keo_rung') or ()})
    nhom = DC.ghep_nhom(nhom_rr(list(truoc.values())), nhom_rr(list(chot.values())))
    nhom.update({k: grp(x) for k, x in KG.nhom_rung(list(rung.values()), chot.values()).items()})
    ngay = sorted({k[0] for k in chot})
    dau = f"RR BẢN MỚI (vốn = R đề xuất, lũy kế từ 0, từ {NGAY:%d/%m/%Y})"
    if not ngay:
        return [dau + ': chưa có trận nào được chấm']
    return [f'{dau}: {len(ngay)} ngày {ngay[0]} → {ngay[-1]}'] + [f'  • {k}: {dong_rr(g)}' for k, g in nhom.items() if g]


if __name__ == '__main__':
    import argparse
    ap_ = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap_.add_argument('--tu')
    ap_.add_argument('--den')
    a_ = ap_.parse_args()
    print('\n'.join(rr_moi(a_.tu, a_.den)))
