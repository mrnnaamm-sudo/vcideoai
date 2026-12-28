"""A1 mục 45 (Nam 22/12/2026, "/#", mọi tab kèo): KÈO RUNG GIỜ NGHỈ – tính kèo cho phần còn lại của trận khi hết hiệp 1.

Xét MỌI trận đã phân tích, không phụ thuộc kết quả T−20: trận toàn tier C, trận có kèo A/B, trận có kèo đã chết sớm.
Tách hẳn khỏi kèo trước trận: không đổi tier, Ưu tiên, R gợi ý, RR ngày/tuần của kèo trước trận. Sổ riêng results/rung/<ngày>.json.

Cách tính:
  1. Kỳ vọng trước trận (bàn, góc, thẻ) suy từ giá trước trận đã lưu trong hồ sơ; thiếu giá thì dùng kỳ vọng của mô hình (kv).
  2. Kỳ vọng hiệp 2 = kỳ vọng trước trận × tỷ lệ hiệp 2 × chỉnh theo hiệp 1 (tỉ số, thẻ đỏ, cú sút, góc, thẻ). Hệ số HE_SO học trên
     1.940 trận 6 giải mùa 2025/26–2026/27 (Poisson, co ridge). Kiểm ngoài mẫu: góc tốt lên rõ, bàn và thẻ chỉ tốt lên ít.
  3. Xác suất dùng = TIN_MAY[loại kèo] × máy + phần còn lại × giá live bỏ biên; EV = xác suất × giá − 1.
  4. Tier riêng của kèo rung theo EV (cùng mức EV mục 8): A ≥ 10%, B ≥ 5%, C+ ≥ 2%, còn lại C. Chỉ A/B được đề xuất vào.
CHƯA CÓ SỐ LIỆU CHỨNG MINH LỜI so với giá live: mọi tin phải giữ câu CANH_BAO."""
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from model import ev_margin, nb_pmf, pois, settle                       # noqa: E402
from rules import r_de_xuat as RDX                                      # noqa: E402
from rules.rr_tier import von                                           # noqa: E402

CANH_BAO = 'Kèo rung chưa có số liệu chứng minh lời'
HE_SO = {
    'g': dict(ty_le=.54, c=.0722, sut=.1387, sut_dt=-.0381, thua1=.1233, thua2=-.0101, dan1=-.0636, dan2=-.0363, do=.3617),
    'c': dict(ty_le=.54, c=.0063, goc=.0848, sut=.047, thua1=.1583, thua2=.213, dan1=-.2382, dan2=-.2922, do=.438),
    'k': dict(ty_le=.65, c=-.0494, the=-.0467, sat=.1278, cach3=-.2221),
}
SUT_H1 = (1.5268, .7473)       # cú sút H1 kỳ vọng của một đội = exp(a) × (bàn kỳ vọng cả trận)^b
GOC_H1, THE_H1 = .4697, .3273  # phần góc, thẻ rơi vào H1
PT_GOC_DOI, PT_GOC_TONG, PT_THE = 1.31, 1.17, 1.25   # phương sai / trung bình

EV_A = .10            # tier A
EV_VAO = .05          # tier B: EV tối thiểu để đề xuất vào
EV_SAN = .02          # tier C+; giá tối thiểu còn chấp nhận = (1 + EV_SAN) / xác suất dùng
GIA_MIN, GIA_MAX = 1.80, 2.60   # 1,80 như mục 34(h)
# Phần tin vào máy theo loại kèo = nửa hệ số đo được (trần 1): trên 1.940 trận, chênh của máy so với mốc chỉ biết tỉ số và thẻ đỏ
# đúng được bao nhiêu (kiểm chéo 5 phần). Nửa còn lại dành cho giá live vì chưa có giá live cũ để đo. Hệ quả ở giá 1,80–2,60:
# Tài/Xỉu bàn cao nhất B, thẻ cao nhất C+.
TIN_MAY = {'hc': .50, 'btts': .50, 'cor': .45, 'chc': .45, 'tgn': .45, 'tgk': .45, 'tot': .30, 'card': .15}
LECH_MAX = .15        # máy cao hơn giá quá 15 điểm % → nghi thiếu tin, bỏ
TOI_DA = 2            # kèo tối đa mỗi trận, mỗi nhóm một kèo
BIEN = .975           # xác suất bỏ biên ≈ BIEN / giá, dùng khi chưa có giá live mới
NHOM = {'hc': 'ban', 'tot': 'ban', 'btts': 'ban', 'cor': 'goc', 'chc': 'goc', 'tgn': 'goc', 'tgk': 'goc', 'card': 'the'}
TEN = {'hc': 'Chấp bàn', 'tot': 'Tài/Xỉu bàn', 'btts': 'Hai đội ghi bàn', 'cor': 'Góc cả trận', 'chc': 'Chấp góc',
       'tgn': 'Góc đội nhà', 'tgk': 'Góc đội khách', 'card': 'Thẻ cả trận'}
TINH_LAI = ('hc', 'chc')       # chấp live tính lại từ 0–0 lúc vào, không cộng tỉ số/góc hiệp 1


def so(x, dau=False):
    s = f'{x:+g}' if dau and x else f'{x:g}'
    return s.replace('.', ',')


def phan_tram(x):
    return f'{100 * x:.0f}%'


# ---------- phân phối ----------
def _tong(m, pt=1.0):
    return dict(enumerate(nb_pmf(m, m * pt)))


def _hieu(a, b, pt=1.0):
    pa, pb = nb_pmf(a, a * pt), nb_pmf(b, b * pt)
    d = {}
    for i, p in enumerate(pa):
        for j, q in enumerate(pb):
            d[i - j] = d.get(i - j, 0) + p * q
    return d


def _ev(dist, line, odds, side, chap):
    """EV mỗi đơn vị. chap: mốc tính cho đội nhà; tổng: cửa 0 = Tài, 1 = Xỉu."""
    if side == 0:
        return ev_margin(dist, line if chap else -line, odds)
    return ev_margin({-k: p for k, p in dist.items()}, -line if chap else line, odds)


def xac_suat(dist, line, odds, side, chap):
    """Xác suất quy đổi như engine: (EV + 1) / giá."""
    return (_ev(dist, line, odds, side, chap) + 1) / odds


# ---------- kỳ vọng trước trận ----------
def _cua(b):
    s = {z.get('side'): z.get('odds') for z in (b or {}).get('sides') or ()}
    return (b['line'], s[0], s[1]) if b and b.get('line') is not None and s.get(0) and s.get(1) else None


def _do(f, lo, hi):
    """Nghiệm của hàm tăng f trên [lo, hi]."""
    for _ in range(40):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) < 0 else (lo, m)
    return (lo + hi) / 2


def _can_bang(dist, line, o1, o2, chap):
    """Chênh EV hai cửa ở giá bỏ biên: 0 khi phân phối khớp giá."""
    p = (1 / o1) / (1 / o1 + 1 / o2)
    return _ev(dist, line, 1 / p, 0, chap)


def _hai_doi(tong, hieu, pt_tong, pt_doi, mac_dinh):
    """(kỳ vọng nhà, khách) khớp giá tổng và giá chấp; thiếu giá nào thì giữ tổng/hiệu của mac_dinh."""
    if not mac_dinh and not (tong and hieu):
        return None
    T = _do(lambda m: _can_bang(_tong(m, pt_tong), *tong, False), .3, 20) if tong else sum(mac_dinh)
    if hieu:
        S = _do(lambda s: _can_bang(_hieu((T + s) / 2, (T - s) / 2, pt_doi), *hieu, True), -.94 * T, .94 * T)
    else:
        S = (mac_dinh[0] - mac_dinh[1]) * T / sum(mac_dinh)
    return [(T + S) / 2, (T - S) / 2]


def truoc_tran(keo):
    """keo: {mã: dòng hồ sơ engine của trận}. → {'g': [nhà, khách], 'c': [...]|None, 'k': tổng thẻ|None}."""
    kv = next((b['kv'] for b in keo.values() if b.get('kv')), {})
    cap = lambda a, b: [kv[a], kv[b]] if kv.get(a) and kv.get(b) else None   # noqa: E731
    the = _cua(keo.get('card'))
    return dict(g=_hai_doi(_cua(keo.get('tot')), _cua(keo.get('hc')), 1, 1, cap('lh', 'la')),
                c=_hai_doi(_cua(keo.get('cor')), _cua(keo.get('chc')), 1.35, 1.3, cap('ch', 'ca_')),
                k=_do(lambda m: _can_bang(_tong(m, 1.6), *the, False), .3, 15) if the else kv.get('card'))


# ---------- kỳ vọng hiệp 2 ----------
def hiep_2(tt, h1):
    """h1: ban, goc, sut, do (cặp [nhà, khách]), the (điểm thẻ mục 12). Thiếu số nào thì bỏ phần chỉnh đó, không thay bằng 0."""
    if not tt.get('g'):
        return None
    hs = h1['ban'][0] - h1['ban'][1]
    do = h1.get('do') or [0, 0]
    sut = h1.get('sut')
    goc = h1.get('goc')
    ra = dict(g=[], c=[], k=None)
    for i in (0, 1):
        d = hs if i == 0 else -hs
        the_tran = 'thua1' if d == -1 else 'thua2' if d <= -2 else 'dan1' if d == 1 else 'dan2' if d >= 2 else None
        hon = max(-1, min(1, do[1 - i] - do[i]))
        ds = [(sut[j] - math.exp(SUT_H1[0]) * tt['g'][j] ** SUT_H1[1]) / 5 for j in (0, 1)] if sut else [0, 0]
        w = HE_SO['g']
        ra['g'].append(max(.05, tt['g'][i] * w['ty_le'] * math.exp(
            w['c'] + w['sut'] * ds[i] + w['sut_dt'] * ds[1 - i] + (w[the_tran] if the_tran else 0) + w['do'] * hon)))
        if tt.get('c') and goc:
            w = HE_SO['c']
            ra['c'].append(max(.2, tt['c'][i] * w['ty_le'] * math.exp(
                w['c'] + w['goc'] * (goc[i] - GOC_H1 * tt['c'][i]) / 3 + w['sut'] * ds[i]
                + (w[the_tran] if the_tran else 0) + w['do'] * hon)))
    if tt.get('k') and h1.get('the') is not None:
        w = HE_SO['k']
        ra['k'] = tt['k'] * w['ty_le'] * math.exp(w['c'] + w['the'] * (h1['the'] - THE_H1 * tt['k']) / 2
                                                 + w['sat'] * (abs(hs) <= 1) + w['cach3'] * (abs(hs) >= 3))
    ra['c'] = ra['c'] or None
    return ra


def phan_phoi(mk, h2, h1, *, ca_tran=False):
    """Phân phối của số đo dùng để trả thưởng kèo mk; None nếu thiếu số liệu. Chấp live chỉ tính từ lúc vào;
    ca_tran=True cộng lại hiệp 1 (dùng cho kèo gốc đã vào trước trận)."""
    if mk in ('hc', 'tot', 'btts'):
        a, b = h2['g']
        ban = h1['ban']
        if mk == 'hc':
            d, cong = _hieu(a, b), ban[0] - ban[1] if ca_tran else 0
        elif mk == 'tot':
            d, cong = _tong(a + b), sum(ban)
        else:
            p = (1 if ban[0] else 1 - pois(a, 0)) * (1 if ban[1] else 1 - pois(b, 0))
            return {1: p, 0: 1 - p}
    elif mk in ('cor', 'chc', 'tgn', 'tgk'):
        if not h2.get('c'):
            return None
        a, b = h2['c']
        goc = h1['goc']
        if mk == 'chc':
            d, cong = _hieu(a, b, PT_GOC_DOI), goc[0] - goc[1] if ca_tran else 0
        elif mk == 'cor':
            d, cong = _tong(a + b, PT_GOC_TONG), sum(goc)
        else:
            i = int(mk == 'tgk')
            d, cong = _tong((a, b)[i], PT_GOC_DOI), goc[i]
    elif mk == 'card' and h2.get('k'):
        d, cong = _tong(h2['k'], PT_THE), h1['the']
    else:
        return None
    return {k + cong: p for k, p in d.items()}


# ---------- chọn kèo ----------
def tier(ev, odds, lech):
    """Tier kèo rung (mục 45(e)): theo EV, cùng mức mục 8; giá ngoài khoảng hoặc máy lệch giá quá LECH_MAX → C."""
    if not GIA_MIN <= odds <= GIA_MAX or lech > LECH_MAX:
        return 'C'
    return 'A' if ev >= EV_A else 'B' if ev >= EV_VAO else 'C+' if ev >= EV_SAN else 'C'


def cua(mk, line, side, ten):
    if mk in ('hc', 'chc'):
        moc = line if side == 0 else -line
        return f"{ten[side]} {so(moc, True) if moc else '0'} {'góc ' if mk == 'chc' else ''}(tính từ hiệp 2)"
    if mk == 'btts':
        return 'Hai đội cùng ghi bàn: ' + ('Có' if side == 0 else 'Không')
    dv = {'tot': 'bàn', 'cor': 'góc', 'card': 'thẻ', 'tgn': f'góc {ten[0]}', 'tgk': f'góc {ten[1]}'}[mk]
    return f"{'Tài' if side == 0 else 'Xỉu'} {so(line)} {dv} (cả trận)"


def cham(gia, h2, h1, ten):
    """gia: {mã: [mốc, giá cửa 0, giá cửa 1]} mốc cân nhất của giá live MỚI. → mọi cửa đã tính, tốt nhất đứng đầu."""
    ra = []
    for mk, (line, *odds) in gia.items():
        d = phan_phoi(mk, h2, h1)
        if not d:
            continue
        for side in (0, 1):
            o, oo = odds[side], odds[1 - side]
            pf = (1 / o) / (1 / o + 1 / oo)
            pm = xac_suat(d, line, o, side, mk in ('hc', 'chc'))
            p = TIN_MAY[mk] * pm + (1 - TIN_MAY[mk]) * pf
            ev = p * o - 1
            ly = ('giá ngoài 1,80–2,60' if not GIA_MIN <= o <= GIA_MAX else
                  'máy lệch giá quá nhiều' if pm - pf > LECH_MAX else 'không đủ lời' if ev < EV_VAO else None)
            ra.append(dict(mk=mk, line=line, side=side, odds=o, pm=pm, pf=pf, p=p, ev=ev, t=tier(ev, o, pm - pf), san=max(GIA_MIN, (1 + EV_SAN) / p),
                           cua=cua(mk, line, side, ten), ly_do=ly, vao=False))
    for x in ra:   # mục 46: R đề xuất, chỉ tier A/B được vào nên tier khác 0R
        x['r'] = RDX.tinh(x['t'], x['ev'], x['odds'], x['mk'], bo=None if x['t'] in ('A', 'B') else 'kèo rung chỉ vào tier A/B')['r']
    ra.sort(key=lambda x: -x['ev'])
    nhom = set()
    for x in ra:
        if x['ly_do'] is None:
            if NHOM[x['mk']] in nhom or len(nhom) >= TOI_DA:
                x['ly_do'] = 'đã có kèo cùng nhóm tốt hơn'
            else:
                nhom.add(NHOM[x['mk']])
                x['vao'] = True
    return ra


def cho_gia(h2, h1, ten):
    """Không có giá live đủ mới: giá mà nhà cái phải trả thì kèo mới đạt đúng ngưỡng của cham() (mốc cân nhất theo máy)."""
    ra = []
    for mk in ('tot', 'hc', 'cor', 'chc'):
        d = phan_phoi(mk, h2, h1)
        if not d:
            continue
        chap, w = mk in TINH_LAI, TIN_MAY[mk]
        moc = [x / 2 for x in range(-15, 60)] if not chap else [x / 2 for x in range(-12, 13)]
        line = min(moc, key=lambda x: abs(_ev(d, x, 2.0, 0, chap)))
        for side in (0, 1):
            tu = lambda ev: max(GIA_MIN, _do(lambda o: w * xac_suat(d, line, o, side, chap) * o + (1 - w) * BIEN - 1 - ev, 1.01, 15))   # noqa: E731,B023
            san, san_a = tu(EV_VAO), tu(EV_A)
            # máy lệch giá quá LECH_MAX thì bỏ: giá cao hơn mức này là dấu hiệu thiếu tin
            tran = min(GIA_MAX, _do(lambda o: xac_suat(d, line, o, side, chap) - BIEN / o - LECH_MAX, 1.01, 15))   # noqa: B023
            if san < tran:
                ra.append(dict(mk=mk, line=line, side=side, san=san, san_a=san_a if san_a < tran else None, tran=tran, cua=cua(mk, line, side, ten)))
    return ra


def keo_goc(b, h2, h1):
    """Kèo trước trận sau hiệp 1: (trạng thái, xác suất còn ăn)."""
    mk, line, side = b['mk'], b.get('line'), b.get('side')
    if line is None or side is None or not b.get('odds'):
        return None
    if mk in ('h1', 'hc_h1', 'tot_h1'):
        v = {'h1': sum(h1['goc']) if h1.get('goc') else None, 'hc_h1': h1['ban'][0] - h1['ban'][1], 'tot_h1': sum(h1['ban'])}[mk]
        if v is None:
            return None
        s = v + line if mk == 'hc_h1' else v - line
        s = settle(s if side == 0 else -s)
        return ('đã ăn' if s > 0 else 'hòa' if s == 0 else 'đã thua', None)
    d = phan_phoi(mk, h2, h1, ca_tran=True)
    if not d:
        return None
    if mk not in ('hc', 'chc'):      # số đếm chỉ tăng: qua mốc rồi thì ngã ngũ, không phải 'gần chết'
        kq = {settle(k - line if side == 0 else line - k) for k, x in d.items() if x > 0}
        if len(kq) == 1 and abs(max(kq)) == 1:
            return ('đã ăn' if max(kq) > 0 else 'đã thua', None)
    p = xac_suat(d, line, 2.0, side, mk in ('hc', 'chc'))
    return ('gần chết' if p < .15 else 'đang bất lợi' if p < .45 else 'còn cân' if p < .6 else 'đang thuận', p)


# ---------- chấm ----------
def ket_qua(x, h1, ft):
    """x: cửa đã ghi sổ; ft: ban, goc, the cả trận. → 1 / .5 / 0 / −.5 / −1 hoặc None nếu thiếu số liệu."""
    mk, line, side = x['mk'], x['line'], x['side']
    goc, goc1 = ft.get('goc'), h1.get('goc')
    if mk in ('cor', 'chc', 'tgn', 'tgk') and not (goc and goc1) or mk == 'card' and ft.get('the') is None:
        return None
    hieu = lambda v: v[0] - v[1]   # noqa: E731
    v = {'hc': lambda: hieu(ft['ban']) - hieu(h1['ban']), 'tot': lambda: sum(ft['ban']), 'btts': lambda: int(min(ft['ban']) > 0),
         'chc': lambda: hieu(goc) - hieu(goc1), 'cor': lambda: sum(goc), 'tgn': lambda: goc[0], 'tgk': lambda: goc[1],
         'card': lambda: ft['the']}[mk]()
    v = v + line if mk in TINH_LAI else v - line
    return settle(v if side == 0 else -v)


def rr(kq, odds):
    return None if kq is None else kq * (odds - 1) if kq > 0 else float(kq)


def _von(x):
    return von(x['t']) if x.get('r') is None else x['r']   # sổ trước 24/12 chưa có R đề xuất


def _dong_rr(ten, keo):
    if not keo:
        return None
    v = sum(_von(x) for x in keo)
    r = sum(_von(x) * rr(x['kq'], x['odds']) for x in keo)
    return (f"{ten}: {len(keo)} kèo, thắng {sum(x['kq'] > 0 for x in keo)} – thua {sum(x['kq'] < 0 for x in keo)}, "
            f"{so(round(r, 2), True)}R trên vốn {so(v)}R")


def bao_cao(so_ngay):
    """so_ngay: nội dung các tệp sổ. Kèo đề xuất vào tính vốn theo tier (mục 17); mọi cửa đã tính dùng để so sai số máy với giá live."""
    tran = [t for s in so_ngay for t in s.values()]
    moi = [x for t in tran for x in t.get('keo') or () if x.get('kq') is not None]
    vao = [x for x in moi if x['vao']]
    dong = [f"KÈO RUNG (mục 45): {len(tran)} trận đã xem, {len(vao)} kèo đề xuất đã chấm"]
    if vao:
        dong.append(_dong_rr('Tổng', vao))
        for t in 'AB':
            dong.append(_dong_rr(f'  • Tier {t}', [x for x in vao if x['t'] == t]))
        for n, ten in (('ban', 'Bàn'), ('goc', 'Góc'), ('the', 'Thẻ')):
            dong.append(_dong_rr(f'  • {ten}', [x for x in vao if NHOM[x['mk']] == n]))
    dong.append(_dong_rr('Tier C+ (không vào, chỉ theo dõi)', [x for x in moi if x['t'] == 'C+']))
    dong = [d for d in dong if d]
    # mỗi mốc một cửa để không đếm đôi; bỏ kèo hòa/nửa
    do = [x for x in moi if x['side'] == 0 and abs(x['kq']) == 1]
    if do:
        s = {k: sum((x[k] - (x['kq'] > 0)) ** 2 for x in do) / len(do) for k in ('pm', 'pf', 'p')}
        dong.append(f"Sai số trên {len(do)} mốc: máy {s['pm']:.4f}, giá live {s['pf']:.4f}, xác suất dùng {s['p']:.4f} (thấp hơn là tốt hơn)")
        for mk in TEN:
            g = [x for x in do if x['mk'] == mk]
            if g:
                dong.append(f"  • {TEN[mk]} ({len(g)} mốc): " + ', '.join(
                    f"{ten} {sum((x[k] - (x['kq'] > 0)) ** 2 for x in g) / len(g):.4f}" for k, ten in (('pm', 'máy'), ('pf', 'giá live'))))
    if len(vao) < 50:
        dong.append(f'Mới {len(vao)}/50 kèo, chưa đủ để kết luận lời hay lỗ')
    return dong


def doc_so(thu_muc=None):
    return [json.loads(f.read_text(encoding='utf-8')) for f in sorted(Path(thu_muc or ROOT / 'results/rung').glob('*.json'))]


if __name__ == '__main__':
    print('\n'.join(bao_cao(doc_so())))
