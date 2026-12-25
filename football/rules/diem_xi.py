"""ĐIỂM SỨC MẠNH ĐỘI HÌNH (Nam 25/12/2026, mọi tab, trận từ 26/12/2026 giờ VN) – ĐANG THỬ.

Chỉ hiện thông tin và ghi để đo: KHÔNG đổi tier, R đề xuất, Ưu tiên, Sheet hay A1. Căn cứ: 3.742 trận 7 giải 2025–12/2026
(/mnt/project-files/diem_doi_hinh_25-12/). Trọng số cố định, không chỉnh trong thời gian thử.

  • Mỗi cầu thủ một giá trị riêng: giá trị chuyển nhượng, điểm trận, bàn + kiến tạo kỳ vọng mỗi 90 phút, tỉ lệ ra sân.
  • 100đ = đội hình mạnh nhất, đủ người, theo sơ đồ đội đã dùng trong mẫu. Mất ai thì trừ phần chênh với người thay.
  • mp = điểm mô phỏng sau khi trừ tin vắng (vắng chắc trừ đủ, nghi ngờ trừ nửa), khóa ở lượt phân tích trước khi có đội hình.
    ct = điểm đội hình chính thức. chênh = ct − mp là phần bất ngờ.
CLI: python3 -B rules/diem_xi.py [--tu 2026-12-26] [--den 2027-01-30]
"""
import collections
import datetime as dt
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import lineup as LU                                                      # noqa: E402
from rules import r_de_xuat as RDX                                       # noqa: E402

NGAY = dt.date(2026, 12, 26)
W = dict(mv=0.018, rt=0.017, xg=0.042, sh=0.026)   # khớp trên mùa 2025/26, kiểm trên mùa 2026/27
RT_NEN, RT_PHUT, XG_NEN, XG_PHUT = 6.6, 450, 0.15, 400
NGUOI_MOI = dict(rt=-0.05, sh=0.0)               # người đá chính chưa có trong mẫu
BAN_MOI_10D = 0.11                               # hai đội lệch thêm 10đ ≈ 0,11 bàn (khoảng 0,06–0,18)
MUC = ((-4, 'nhẹ'), (-12, 'mức hay gặp'), (-16, 'nhiều'), (-999, 'rất nhiều'))   # 62 lượt đội 19–23/12: giữa −8, một phần mười từ −14
IT_PHUT = 270
KHOP_CAO, TUT_MANH = 9, -12                       # 9/11 = trên 80% như mục 37(a); −12đ là khoảng một phần sáu lượt đội tụt nặng nhất
TUYEN = ('GK', 'DEF', 'MID', 'FWD')
CONG = ('MID', 'FWD')


# ---------- giá trị cầu thủ ----------
def _chi_so(d, pid):
    """(bàn kỳ vọng không tính phạt đền + kiến tạo kỳ vọng) của một cầu thủ trong một trận FotMob."""
    s = {}
    for nhom in ((((d.get('content') or {}).get('playerStats') or {}).get(str(pid)) or {}).get('stats') or ()):
        for ten, o in (nhom.get('stats') or {}).items():
            s.setdefault(ten, ((o or {}).get('stat') or {}).get('value'))
    xg = s.get('xG Non-penalty') if s.get('xG Non-penalty') is not None else s.get('Expected goals (xG)')
    return (xg or 0) + (s.get('Expected assists (xA)') or 0)


def gia_tri(mv, mv_max, diem_phut, phut, xg, pos, ty_le):
    """Giá trị một cầu thủ (đơn vị tương đối). diem_phut = tổng điểm trận × phút."""
    rt = (diem_phut + RT_NEN * RT_PHUT) / (phut + RT_PHUT) - RT_NEN
    dong_gop = (xg * 90 + XG_NEN * XG_PHUT) / (phut + XG_PHUT) if pos in CONG else 0
    return max(0.0, W['mv'] * math.sqrt(mv / mv_max) + W['rt'] * rt + W['xg'] * dong_gop + W['sh'] * min(1, ty_le * 1.25))


def bang(files, tid):
    """(P, XIs) như mục 27, thêm P[pid]['v'] = giá trị cầu thủ. files xếp trận mới nhất trước."""
    P, XIs = LU.player_table(files, tid)
    them = collections.defaultdict(lambda: [0.0, 0.0, 0.0])              # điểm × phút, xG + xA, giá trị mới nhất
    for f in files:
        try:
            d = json.load(open(f, encoding='utf-8'))
        except (OSError, ValueError):
            continue
        lu = (d.get('content') or {}).get('lineup') or {}
        t = lu.get(LU.side_of(d, tid)) or {}
        if len(t.get('starters') or ()) != 11 or lu.get('lineupType') != 'standard':
            continue
        for chinh, ds in ((True, t['starters']), (False, t.get('subs') or ())):
            for p in ds:
                x, m = them[p['id']], LU.mins_of(p, chinh)
                x[0] += ((p.get('performance') or {}).get('rating') or RT_NEN) * m
                x[1] += _chi_so(d, p['id'])
                x[2] = x[2] or p.get('marketValue') or 0
    mv_max = max([x[2] for x in them.values()] + [1])
    for pid, r in P.items():
        x = them[pid]
        r['v'] = gia_tri(x[2], mv_max, x[0], r['mins'], x[1], r['pos'], r['mins'] / (90 * max(1, len(XIs))))
    return P, XIs, mv_max


def so_do(P, XIs):
    """Các sơ đồ (hậu vệ, tiền vệ, tiền đạo) đội đã đá từ 2 trận trong mẫu, thêm sơ đồ trung bình mục 27."""
    c = collections.Counter(tuple(sum(P[p]['pos'] == g for p in xi) for g in TUYEN[1:]) for xi in XIs)
    s = LU.shape(P, XIs)
    return sorted({k for k, n in c.items() if n >= 2 and sum(k) == 10} | {tuple(s[g] for g in TUYEN[1:])})


def manh_nhat(P, sd, vang=()):
    """11 người tổng giá trị cao nhất theo một trong các sơ đồ, bỏ người vắng."""
    theo = {g: [] for g in TUYEN}
    for pid in sorted((p for p in P if p not in vang), key=lambda p: (-P[p]['v'], str(p))):
        theo[P[pid]['pos']].append(pid)
    tot = None
    for k in sd:
        xi = theo['GK'][:1] + [p for g, n in zip(TUYEN[1:], k) for p in theo[g][:n]]
        con = sorted((p for g in TUYEN[1:] for p in theo[g] if p not in xi), key=lambda p: -P[p]['v'])
        xi += con[:11 - len(xi)]
        tong = sum(P[p]['v'] for p in xi)
        if tot is None or tong > tot[0]:
            tot = (tong, xi)
    return tot[1]


def _diem(P, xi, goc):
    """(chung, tấn công, phòng ngự) thang 100 so với đội hình mạnh nhất goc; hai phần sau lấy trung bình mỗi người để đổi sơ đồ không làm lệch."""
    tb = lambda ds, cong: (lambda v: sum(v) / len(v) if v else 0)([P[p]['v'] for p in ds if (P[p]['pos'] in CONG) == cong])
    chung = sum(P[p]['v'] for p in xi) / sum(P[p]['v'] for p in goc)
    return [min(100.0, 100 * chung)] + [min(100.0, 100 * tb(xi, c) / (tb(goc, c) or 1)) for c in (True, False)]


# ---------- hồ sơ một đội ----------
def _doi_chinh_thuc(P, r, next_path, tid, mv_max):
    """(danh sách pid XI chính thức, tên người mới, tập pid ngồi dự bị hoặc None) – None khi chưa có hoặc không đủ tên."""
    if r.get('fm_pred_type') != 'standard':
        return None
    d = json.load(open(next_path, encoding='utf-8')) if next_path else {}
    lu = (d.get('content') or {}).get('lineup') or {}
    t = (lu.get(LU.side_of(d, tid)) or {}) if lu.get('lineupType') == 'standard' else {}
    xi, moi = [], []

    def them(pid, ten, mv, pos):
        if pid not in P:
            P[pid] = dict(name=ten, pos=pos, mins=0, v=max(0.0, W['mv'] * math.sqrt(min(1, (mv or 0) / mv_max)) + W['rt'] * NGUOI_MOI['rt']
                                                           + (W['xg'] * XG_NEN if pos in CONG else 0)))
            moi.append(ten)
        xi.append(pid)
    st = t.get('starters') or ()
    if len(st) == 11:
        for p in st:
            u = p.get('usualPlayingPositionId')
            them(p['id'], p['name'], p.get('marketValue'), LU.POS.get(u, 'MID'))
    else:
        ten = list(r.get('xi_nguon_names') or ()) or list(r.get('fm_names') or ())
        if len(set(ten)) != 11:
            return None
        for n, pid in zip(ten, LU.ghep_xi(ten, P)):
            them(pid if pid is not None else 'moi:' + n, n, 0, 'MID')
    db = {p['id'] for p in t.get('subs') or ()} if t.get('subs') else None
    return (xi, moi, db) if len(set(xi)) == 11 else None


def cham(files, tid, next_path, r, du_tin=True):
    """Hồ sơ điểm của một đội. r = LU.team_report (cần r['vang'] = {tên: 0 | 0.5})."""
    P, XIs, mv_max = bang(files, tid)
    if not P or len(XIs) < 8:
        return None
    sd = so_do(P, XIs)
    goc = manh_nhat(P, sd)
    vang = {pid: r['vang'][q['name']] for pid, q in P.items() if q['name'] in (r.get('vang') or {})}
    duoi = manh_nhat(P, sd, vang)                                         # mọi người nghi ngờ đều vắng
    tren = manh_nhat(P, sd, {p for p, a in vang.items() if a == 0})       # người nghi ngờ đều đá
    mp = [(a + b) / 2 for a, b in zip(_diem(P, tren, goc), _diem(P, duoi, goc))]
    mat = {p: 100 - _diem(P, manh_nhat(P, sd, {p}), goc)[0] for p in goc}
    lam = lambda ds: [round(x, 1) for x in ds]
    out = dict(mp=lam(mp), du_tin=bool(du_tin), vang=[[P[p]['name'], round(mat[p], 1), a] for p, a in vang.items() if p in mat],
               vang_ten=[P[p]['name'] for p in vang], it=[P[p]['name'] for p in goc if P[p]['mins'] < IT_PHUT],
               tru_cot=[[P[p]['name'], round(mat[p], 1)] for p in sorted(goc, key=lambda p: -mat[p])])
    if ct := _doi_chinh_thuc(P, r, next_path, tid, mv_max):
        xi, moi, db = ct
        out.update(ct=lam(_diem(P, xi, goc)), moi=moi,
                   thieu=[[P[p]['name'], round(mat[p], 1), 'không đá chính' if db is None else 'dự bị' if p in db else 'không có tên']
                          for p in sorted(goc, key=lambda p: -mat[p]) if p not in xi],
                   xi_ten=[P[p]['name'] for p in xi],
                   doi_so_do=tuple(sum(P[p]['pos'] == g for p in xi) for g in TUYEN[1:]) not in sd)
    return out


def khoa(moi, truoc):
    """Lượt chốt: giữ điểm mô phỏng và tin vắng của lượt phân tích trước (Nam 25/12: khóa trước khi có đội hình)."""
    if not moi:
        return moi
    if truoc and truoc.get('mp'):
        moi = dict(moi, **{k: truoc[k] for k in ('mp', 'vang', 'vang_ten', 'du_tin') if k in truoc}, khoa=truoc.get('khoa', True))
    else:
        moi = dict(moi, khoa=False)
    if 'ct' in moi:
        moi['tro_lai'] = [n for n in moi['vang_ten'] if n in moi['xi_ten']]
        moi['chenh'] = [round(a - b, 1) for a, b in zip(moi['ct'], moi['mp'])]
    return moi


# ---------- tin báo ----------
def _s(x, dau=False):
    return f"{x:{'+' if dau else ''}.0f}".replace('-', '−').replace('+0', '0').replace('−0', '0')


def _p(x):
    return f'{x:.1f}'.replace('.', ',')


def muc(chenh):
    return 'mạnh hơn mô phỏng' if chenh > 2 else 'như mô phỏng' if chenh >= -2 else next(t for m, t in MUC if chenh >= m)


def ket_hop(khop, chenh):
    """Đọc chung % khớp và điểm (Nam 25/12 "vẫn kết hợp với % khớp"): khớp cho biết đổi mấy người, điểm cho biết mất bao nhiêu sức."""
    if khop is None:
        return None
    if khop >= KHOP_CAO:
        return 'mất trụ cột lớn' if chenh <= TUT_MANH else 'ít đổi'
    return 'yếu đi rõ' if chenh <= TUT_MANH else 'đổi nhiều người, sức tụt không nhiều'


def _doi(ten, d, khop):
    if not d:
        return f'{ten}: không chấm được (thiếu mẫu cầu thủ)'
    ghi = [] if d['du_tin'] else ['thiếu tin lực lượng']
    if 'ct' not in d:
        vang = [f"{n} {'nghi ngờ' if a else 'vắng'} −{_p(m / 2 if a else m)}đ" for n, m, a in sorted(d['vang'], key=lambda x: -x[1]) if m >= 0.5][:4]
        return f"{ten} mô phỏng {_s(d['mp'][0])}đ" + (f" ({', '.join(vang + ghi)})" if vang or ghi else '')
    if d.get('khoa') is False:
        ghi.append('không có bản mô phỏng trước')
    truoc = {n for n, _, _ in d['vang']}
    thieu = [f"{n} {tt} −{_p(m)}đ" for n, m, tt in d['thieu'] if m >= 1 and n not in truoc][:3]
    biet = [n for n, m, _ in d['thieu'] if m >= 1 and n in truoc][:3]
    if biet:
        ghi.append('đã trừ trước: ' + ', '.join(biet))
    if d.get('tro_lai'):
        ghi.append('trở lại: ' + ', '.join(d['tro_lai'][:3]))
    if d.get('moi'):
        ghi.append('chưa có số liệu: ' + ', '.join(d['moi'][:3]))
    if d.get('doi_so_do'):
        ghi.append('đổi sơ đồ')
    c = d['chenh']
    dong = (f"{ten} mô phỏng {_s(d['mp'][0])}đ → chính thức {_s(d['ct'][0])}đ ({_s(c[0], True)}, {muc(c[0])}; tấn công {_s(c[1], True)}, phòng ngự {_s(c[2], True)})"
            + (f', khớp {khop}/11 ({khop * 100 / 11:.0f}%) → {ket_hop(khop, c[0]).upper()}' if khop is not None else ''))
    return dong + ''.join(f'; {x}' for x in (['bất ngờ thiếu ' + ', '.join(thieu)] if thieu else []) + ghi)


def _ngay(o):
    return RDX.ngay_vn(o['kick']) if o.get('kick') else None


def ho_so(o):
    """[điểm đội nhà, điểm đội khách] của dòng chấp bàn, trận từ 26/12; không có → None."""
    q = o.get('xi_chi_tiet') or ()
    ngay = _ngay(o)
    if o.get('mk') != 'hc' or len(q) != 2 or not ngay or ngay < NGAY:
        return None
    ds = [(x or {}).get('diem_xi') for x in q]
    return ds if any(ds) else None


def lech(ds):
    """Đội nhà mất nhiều hơn đội khách bao nhiêu điểm bất ngờ (dương = đội khách được lợi); thiếu một đội → None."""
    return None if None in ds or any('chenh' not in d for d in ds) else round(ds[1]['chenh'][0] - ds[0]['chenh'][0], 1)


def tin(o):
    """Một dòng mỗi trận (đọc từ dòng chấp bàn). Dòng khác trả None."""
    ds = ho_so(o)
    if not ds:
        return None
    ten = [x.split(' (')[0] for x in o['lab'].split(' – ')]
    khop = [(x or {}).get('khop') for x in (o.get('xi_chot') or (None, None))]
    dong = (f"ĐIỂM ĐỘI HÌNH (ĐANG THỬ, không đổi tier) {o['tab']}{o['row']} {o['time']} {' – '.join(ten)}: "
            + ' • '.join(_doi(t, d, k) for t, d, k in zip(ten, ds, khop)))
    l = lech(ds)
    if l is not None:
        dong += (f" • {ten[0] if l > 0 else ten[1]} mất nhiều hơn {_s(abs(l))}đ, khoảng {f'{abs(l) / 10 * BAN_MOI_10D:.2f}'.replace('.', ',')} bàn, giá có thể đã tính một phần"
                 if abs(l) >= 5 else ' • hai đội tụt gần như nhau')
    return dong


# ---------- báo cáo sau trận ----------
def bao_cao(tu=None, den=None, thu_muc=None):
    """Hiệu bàn so với mốc chấp lúc chốt theo điểm lệch hai đội và theo % khớp; kèo A/B theo đội được chọn."""
    from rules import phong_do_thu as PDT
    tran = {}
    for o in PDT._doc_ket_qua(str(tu or NGAY), str(den or '9999'), thu_muc):
        ds, ban = ho_so(o), PDT.that(o.get('az')).get('ban')
        if ds and ban and (l := lech(ds)) is not None:
            tran[str(o['mid'])] = (o, l, ban[0] - ban[1] + o['line'])
    dau = f'ĐIỂM ĐỘI HÌNH (ĐANG THỬ, từ {NGAY:%d/%m/%Y})'
    if not tran:
        return dau + ': chưa có trận nào được chấm'
    so = lambda x: f'{x:+.2f}'.replace('.', ',')
    # nhìn từ đội mất nhiều điểm hơn: âm = đội đó đá kém hơn mốc chấp
    kem = lambda dk: [(h if l > 0 else -h) for _, l, h in tran.values() if dk(abs(l))]
    dong = [dau, '| Hai đội lệch nhau | Trận | Đội mất nhiều hơn so với mốc chấp |', '|---|---:|---|']
    for ten, dk in (('dưới 5đ', lambda x: x < 5), ('5–10đ', lambda x: 5 <= x < 10), ('từ 10đ', lambda x: x >= 10)):
        if v := kem(dk):
            dong.append(f'| {ten} | {len(v)} | {so(sum(v) / len(v))} bàn |')
    nhom = collections.defaultdict(list)                                  # mỗi đội một lượt, theo nhãn kết hợp
    for o, _, h in tran.values():
        for i, (d, x) in enumerate(zip(ho_so(o), o.get('xi_chot') or (None, None))):
            if n := ket_hop((x or {}).get('khop'), d['chenh'][0]):
                nhom[n].append(h if i == 0 else -h)
    dong += [f'Kết hợp % khớp và điểm, {n}: {len(v)} lượt đội, {so(sum(v) / len(v))} bàn so với mốc chấp' for n, v in sorted(nhom.items())]
    ab = collections.defaultdict(list)
    for o, l, _ in tran.values():
        if o.get('t') in ('A', 'B') and o.get('res') in PDT._RR and abs(l) >= 5:
            ab['cầm đội mất ít hơn' if (l > 0) == (o['side'] == 1) else 'cầm đội mất nhiều hơn'].append(PDT._RR[o['res']](o['odds']))
    dong += [f'Chấp bàn A/B, {k}: {len(v)} kèo, {PDT._tong(v)}' for k, v in sorted(ab.items())]
    return '\n'.join(dong + ['Căn cứ trận cũ: lệch 10đ đi kèm khoảng 0,11 bàn; cần vài trăm trận mới kết luận được.'])


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--tu')
    ap.add_argument('--den')
    a = ap.parse_args()
    print(bao_cao(a.tu, a.den))
