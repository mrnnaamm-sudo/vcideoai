"""A1 mục 44 (Nam duyệt 22/12/2026 14:53): BỘ QUY CHUẨN RIÊNG LA LIGA – 6 TIÊU CHÍ CHIA ĐỀU. CHỈ tab La Liga.

Áp cho 5 kèo chính (chấp bàn, Tài/Xỉu bàn, góc FT, góc H1, chấp góc FT) của trận đá từ NGAY_AP (giờ VN). Mỗi tiêu chí cho một
xác suất của cửa 0 (Tài / đội nhà); trung bình cộng → EV từng cửa → chọn cửa EV cao hơn → tier A ≥ 10%, B ≥ 5%, C+ ≥ 2%.

  • Kèo bàn: gia (giá bỏ biên), mau (15 trận), xg (xG + Elo của mô hình), suc (sức công/thủ của đội), dh (đội hình), pd5 (5 trận).
  • Kèo góc: gia, mau, xg (trung bình góc của mô hình), suc (sức phạt góc), sut (cú sút), tran (thế trận suy từ giá bàn của trận).
  • Chấp bàn: tier A/B phải có đủ 5 tiêu chí ngoài giá cùng cao hơn giá; cầm đội được chấp thì mốc từ +1 → thiếu một thì C+.

Số liệu đội/cầu thủ (suc, dh, pd5, sut) tính dần từng trận La Liga từ mùa 2018/19 bằng cap_nhat():
  results/la_liga_44_nen.json  – trạng thái sau 3.150 trận (đến 21/12/2026) + hệ số từng tiêu chí (học trước 23/11/2026), không sửa tay;
  results/la_liga_44_tran.json – các trận sau đó, nối thêm trước mỗi lượt phân tích (nap_moi) và phải commit cùng hồ sơ ngày.
Thiếu số của trận La Liga gần nhất của một trong hai đội → tiêu chí đó bỏ trống và kèo tối đa C (không tự điền số).

Chạy thử có hạn (Nam 22/12): đếm 2 vòng đấu La Liga từ 02/01/2027; hết hạn mà RR kèo B trở lên không dương và Nam chưa quyết
(QUYET_DINH) → chan_han() chặn lượt phân tích La Liga, không tự chạy tiếp, không tự đổi. Quay lại bộ cũ: BO_MOI = False (qua PR,
chỉ khi Nam bảo) – hồ sơ mỗi kèo luôn lưu kết quả bộ cũ ở 'cu44' và sổ cầu dao mục 43 vẫn được nuôi.

CLI: python3 -B rules/la_liga_44.py nap | bao_cao
"""
import datetime as dt
import gzip
import json
import math
import re
import sys
import time
import unicodedata
import urllib.request
from collections import Counter
from difflib import SequenceMatcher
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from lineup import khop_ten                                                       # noqa: E402

GIAI = ('LL',)
THI_TRUONG = ('hc', 'tot', 'cor', 'h1', 'chc')
BAN = ('hc', 'tot')
NGAY_AP = '2026-12-23'
BO_MOI = True                            # False = quay lại bộ cũ (mục 8 + các bước hạ + mục 43). Chỉ đổi khi Nam bảo.
TU, HET = '2027-01-02', '2027-01-12'     # 2 tuần có trận La Liga: vòng 02–05/01 và vòng 09–12/01 (giờ VN)
QUYET_DINH = None                        # điền 'tiep' khi Nam bảo chạy tiếp sau mốc báo
NGUONG = (('A', .10), ('B', .05), ('C+', .02))
MOC_DOI_YEU = 1.0                        # chấp bàn: cầm đội được chấp phải từ +1 bàn
TEN = dict(gia='giá', mau='phong độ 15 trận', xg='xG và Elo', suc='sức đội', dh='đội hình', pd5='5 trận gần nhất',
           sut='cú sút', tran='thế trận')
TEN_GOC = dict(TEN, gia='giá góc', mau='góc 15 trận', xg='trung bình góc', suc='sức phạt góc')
THU_TU = dict(ban=('gia', 'mau', 'xg', 'suc', 'dh', 'pd5'), goc=('gia', 'mau', 'xg', 'suc', 'sut', 'tran'))
# Mã đội: nguồn phong độ của bộ máy → nguồn số liệu mục 44 (mùa 2026/27). Đội mới lên hạng phải thêm ở đây.
DOI = {8315: '93', 9906: '1068', 8634: '83', 9910: '85', 9783: '90', 9866: '96', 10268: '3751', 8558: '88', 8305: '2922',
       8581: '1538', 9864: '99', 8371: '97', 8696: '87', 8370: '101', 8603: '244', 8633: '86', 8560: '89', 8302: '243',
       10267: '94', 10205: '102'}
# Tên hai nguồn viết khác hẳn (đối chiếu bằng phép loại trừ trên đội hình tháng 12/2026).
BI_DANH = dict(andreslopez='332246', youssefenriquez='382532', chupe='388602')
GOI = 'https://site.api.espn.com/apis/site/v2/sports/soccer/esp.1/summary?event={}'
LICH = 'https://sports.core.api.espn.com/v2/sports/soccer/leagues/esp.1/events?dates={}-{}&limit=300'
VN = dt.timezone(dt.timedelta(hours=7))


def tep_nen(thu_muc=None):
    return Path(thu_muc or ROOT / 'results') / 'la_liga_44_nen.json'


def tep_tran(thu_muc=None):
    return Path(thu_muc or ROOT / 'results') / 'la_liga_44_tran.json'


def tep_rr(thu_muc=None):
    return Path(thu_muc or ROOT / 'results') / 'la_liga_44_rr.json'


def ngay_vn(kick):
    t = dt.datetime.fromisoformat(str(kick).replace('Z', '+00:00'))
    return (t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)).astimezone(VN).date().isoformat()


def ap(tab, mk, kick):
    return BO_MOI and tab in GIAI and mk in THI_TRUONG and bool(kick) and ngay_vn(kick) >= NGAY_AP


# ---------------------------------------------------------------- trạng thái đội và cầu thủ
LOAI = dict(goal=(.03, 1.0, .10), cor=(.02, 1.0, .10), h1=(.02, 1.0, .10), sh=(.04, .8, .10))   # nhịp cập nhật, giữ qua mùa, đội mới
K_CT, MOI_CT, HOI = .045, -.03, .004


def moi_tao(mu, hs_xg):
    """Trạng thái rỗng trước trận đầu tiên; mu[loại] = (log TB nhà, log TB khách)."""
    return dict(mu={k: list(v) for k, v in mu.items()}, hs_xg=hs_xg, mua_dau=None, doi={}, cau_thu={}, den=None, n=0)


def chi_so_xg(gf, sh, sot, hs):
    """Chỉ số tạo cơ hội trộn bàn thắng và cú sút (nguồn nhiều mùa không có xG)."""
    if None in (gf, sh, sot):
        return None
    return hs * (.30 * gf + .70 * (.24 * sot + .04 * (sh - sot)))


def _doi(st, tid, ten=''):
    return st['doi'].setdefault(tid, dict(ten=ten, mua=None, r={}, tm=None, xi=[], pd=[], tran=None))


def _suc(st, tid, loai, mua):
    """(công, thủ) của đội trước trận ở mùa `mua`; qua mùa thì co theo LOAI, đội không đá mùa trước thì theo đội mới lên."""
    _, giu, moi = LOAI[loai]
    d = st['doi'].get(tid)
    if d is None or d['mua'] is None or loai not in d['r']:
        return (0., 0.) if mua == st['mua_dau'] else (-moi, -moi)
    if d['mua'] == mua:
        return tuple(d['r'][loai])
    return tuple(v * giu for v in d['r'][loai]) if d['mua'] == mua - 1 else (-moi, -moi)


def ky_vong(st, h, a, mua, loai):
    (hc, ht), (ac, at) = _suc(st, h, loai, mua), _suc(st, a, loai, mua)
    m = st['mu'][loai]
    return math.exp(m[0] + hc - at), math.exp(m[1] + ac - ht)


def _tb(v):
    v = list(v)
    return sum(v) / len(v)


def _dong_gop(st, pid):
    c = st['cau_thu'].get(pid, {}).get('c', ())
    return (sum(c) + .08 * 5) / (len(c) + 5)


def _suc_ct(st, tid, xi):
    """(công, thủ) trung bình 11 người; cầu thủ chưa có số lấy mức quen của đội trừ một chút."""
    q = st['doi'].get(tid, {}).get('tm') or (-.1, -.1)
    ct = st['cau_thu']
    lay = lambda p, k, j: ct[p][k] if p in ct and ct[p].get('a') is not None else q[j] + MOI_CT
    return _tb(lay(p, 'a', 0) for p in xi), _tb(lay(p, 'd', 1) for p in xi)


def dac_trung_xi(st, tid, xi):
    """Đội hình ra sân: a/d sức công/thủ 11 người, da/dd lệch so mức quen, cong = hàng công so đội hình quen, quen = độ quen nhau.
    xi None (chưa có đội hình chính thức) → mức thường của đội."""
    d = st['doi'].get(tid) or {}
    tm = d.get('tm')
    if tm is None:
        return None
    if xi is None:
        return dict(a=tm[0], d=tm[1], dd=0., cong=1., quen=st['quen_tb'])
    a, th = _suc_ct(st, tid, xi)
    truoc = d['xi']
    if len(truoc) < 5:
        return None
    s = sum(_dong_gop(st, p) for p in xi)
    return dict(a=a, d=th, dd=th - tm[1], cong=s / _tb(sum(_dong_gop(st, p) for p in z) for z in truoc),
                quen=_tb(_tb(p in z for z in truoc) for p in xi))


def pd5(st, tid):
    """(tạo cơ hội, để lọt) trung bình 5 trận La Liga gần nhất; cần ≥ 10 trận trong sổ."""
    q = (st['doi'].get(tid) or {}).get('pd') or []
    if len(q) < 10 or any(v is None for z in q[-5:] for v in z):
        return None
    return _tb(z[0] for z in q[-5:]), _tb(z[1] for z in q[-5:])


def cap_nhat(st, x):
    """Cộng một trận đã xong. x: id, utc, mua, doi [nhà, khách], ten, gf, sh, sot, cor, h1 (mỗi thứ [nhà, khách]),
    xi [[11 mã], [11 mã]], ct [[mã, tên, bàn, kiến tạo, sút, trúng đích] người có ra sân] từng đội."""
    mua, tids = x['mua'], x['doi']
    if st['mua_dau'] is None:
        st['mua_dau'] = mua
    xg = [chi_so_xg(x['gf'][j], x['sh'][j], x['sot'][j], st['hs_xg']) for j in (0, 1)]
    y = dict(goal=xg, cor=x['cor'], h1=x['h1'], sh=x['sh'])
    moi = {tid: {} for tid in tids}
    for loai, (k, _, _) in LOAI.items():
        s = [list(_suc(st, tid, loai, mua)) for tid in tids]
        if None not in y[loai]:
            lh, la = ky_vong(st, *tids, mua, loai)
            eh, ea = (y[loai][0] - lh) / max(lh, .3), (y[loai][1] - la) / max(la, .3)
            s[0][0] += k * eh; s[1][1] -= k * eh; s[1][0] += k * ea; s[0][1] -= k * ea
            st['mu'][loai][0] += HOI * eh; st['mu'][loai][1] += HOI * ea
        for tid, v in zip(tids, s):
            moi[tid][loai] = v
    for tid, ten in zip(tids, x['ten']):
        d = _doi(st, tid, ten)
        d.update(ten=ten, mua=mua, r=moi[tid], tran=x['utc'])
    ct = st['cau_thu']
    for j, ds in enumerate(x['ct']):
        for p, ten, *_ in ds:
            ct.setdefault(p, dict(a=None, d=None, c=[])).update(ten=ten, doi=tids[j])
    if all(len(z) == 11 for z in x['xi']):
        s = [_suc_ct(st, tid, xi) for tid, xi in zip(tids, x['xi'])]
        for tid, xi in zip(tids, x['xi']):                    # cầu thủ mới nhận mức khởi điểm trước khi cập nhật
            q = st['doi'][tid].get('tm') or (-.1, -.1)
            for p in xi:
                if ct.setdefault(p, dict(a=None, d=None, c=[], ten='', doi=tid))['a'] is None:
                    ct[p].update(a=q[0] + MOI_CT, d=q[1] + MOI_CT)
        if None not in xg:
            m = st['mu']['ct']
            lh, la = math.exp(m[0] + s[0][0] - s[1][1]), math.exp(m[1] + s[1][0] - s[0][1])
            eh, ea = (xg[0] - lh) / max(lh, .3), (xg[1] - la) / max(la, .3)
            for p in x['xi'][0]:
                ct[p]['a'] += K_CT * eh; ct[p]['d'] -= K_CT * ea
            for p in x['xi'][1]:
                ct[p]['a'] += K_CT * ea; ct[p]['d'] -= K_CT * eh
            m[0] += HOI * eh; m[1] += HOI * ea
            for tid, xi in zip(tids, x['xi']):
                d = st['doi'][tid]
                v = (_tb(ct[p]['a'] for p in xi), _tb(ct[p]['d'] for p in xi))
                d['tm'] = list(v if d.get('tm') is None else (.8 * o + .2 * n for o, n in zip(d['tm'], v)))
        for tid, xi in zip(tids, x['xi']):
            st['doi'][tid]['xi'] = (st['doi'][tid]['xi'] + [list(xi)])[-15:]
    for j, tid in enumerate(tids):
        st['doi'][tid]['pd'] = (st['doi'][tid]['pd'] + [[xg[j], xg[1 - j]]])[-15:]
        for p, _, ban, kt, sut, td in x['ct'][j]:
            ct[p]['c'] = (ct[p]['c'] + [.3 * ban + .7 * (.24 * td + .04 * (sut - td)) + .1 * kt])[-20:]
    st['den'], st['n'] = [x['utc'], x['id']], st['n'] + 1
    return st


@lru_cache(maxsize=4)
def _trang_thai(nen, _m1, tran, _m2):
    st = json.loads(Path(nen).read_text(encoding='utf-8'))
    if Path(tran).exists():
        for x in json.loads(Path(tran).read_text(encoding='utf-8')):
            cap_nhat(st, x)
    return st


def trang_thai(thu_muc=None):
    a, b = tep_nen(thu_muc), tep_tran(thu_muc)
    return _trang_thai(str(a), a.stat().st_mtime_ns, str(b), b.stat().st_mtime_ns if b.exists() else 0)


# ---------------------------------------------------------------- xác suất của từng tiêu chí
def _poisson(m, n=11):
    p = [math.exp(-m + k * math.log(m) - math.lgamma(k + 1)) for k in range(n)]
    s = sum(p)
    return [v / s for v in p]


def _an(pmf, moc):
    """Xác suất ăn mốc (bỏ phần hoàn) của phân phối {giá trị: xác suất}; mốc ¼ tách hai nửa."""
    qs = (moc,) if round(moc * 4) % 2 == 0 else (moc - .25, moc + .25)
    w = sum(p for q in qs for v, p in pmf.items() if v > q)
    l = sum(p for q in qs for v, p in pmf.items() if v < q)
    return w / (w + l)


def p_ban(lh, la, mk, moc):
    """Cửa 0: chấp bàn = đội nhà + mốc; Tài/Xỉu = Tài."""
    ph, pa, d = _poisson(lh), _poisson(la), {}
    for i, p in enumerate(ph):
        for j, q in enumerate(pa):
            v = i - j if mk == 'hc' else i + j
            d[v] = d.get(v, 0) + p * q
    return _an(d, -moc if mk == 'hc' else moc)


def _nb(m, r, n=31):
    p = r / (r + m)
    return [math.exp(math.lgamma(k + r) - math.lgamma(r) - math.lgamma(k + 1) + r * math.log(p) + k * math.log1p(-p))
            for k in range(n)]


def p_goc(lh, la, mk, moc, phan_tan):
    r, c = phan_tan['h1' if mk == 'h1' else 'ft']
    tong = _nb(lh + la, r)
    if mk != 'chc':
        return _an(dict(enumerate(tong)), moc)
    a, b, d = lh / (lh + la) * c, la / (lh + la) * c, {}
    lb = lambda x, y: math.lgamma(x) + math.lgamma(y) - math.lgamma(x + y)
    for n, pn in enumerate(tong):
        for h in range(n + 1):
            q = math.exp(math.lgamma(n + 1) - math.lgamma(h + 1) - math.lgamma(n - h + 1) + lb(h + a, n - h + b) - lb(a, b))
            d[2 * h - n] = d.get(2 * h - n, 0) + pn * q
    return _an(d, -moc)


def bo_bien(o0, o1):
    return (1 / o0) / (1 / o0 + 1 / o1) if o0 and o1 else None


def ban_tu_gia(hc, tot):
    """Bàn kỳ vọng hai đội suy từ giá chấp bàn và Tài/Xỉu bàn: hc, tot = (mốc, giá cửa 0, giá cửa 1). Thiếu giá → None."""
    if not hc or not tot or not all(hc[1:]) or not all(tot[1:]):
        return None
    dich = bo_bien(*hc[1:]), bo_bien(*tot[1:])
    f = lambda z: (p_ban(math.exp(z[0]), math.exp(z[1]), 'hc', hc[0]) - dich[0],
                   p_ban(math.exp(z[0]), math.exp(z[1]), 'tot', tot[0]) - dich[1])
    ch, tg = -hc[0], max(tot[0], .8)                       # khởi điểm: chênh = mốc chấp, tổng = mốc Tài/Xỉu
    z = [math.log(max(.15, (tg + ch) / 2)), math.log(max(.15, (tg - ch) / 2))]
    for _ in range(60):
        e = f(z)
        if max(map(abs, e)) < 1e-9:
            break
        h = 1e-5
        g = [f([z[0] + h, z[1]]), f([z[0], z[1] + h])]
        j = [[(g[c][r] - e[r]) / h for c in (0, 1)] for r in (0, 1)]
        det = j[0][0] * j[1][1] - j[0][1] * j[1][0]
        if abs(det) < 1e-12:
            return None
        b = [(e[0] * j[1][1] - e[1] * j[0][1]) / det, (e[1] * j[0][0] - e[0] * j[1][0]) / det]
        w = min(1., .5 / max(map(abs, b), default=1)) if max(map(abs, b)) else 1.
        z = [min(2.3, max(-3.5, z[i] - w * b[i])) for i in (0, 1)]
    return (math.exp(z[0]), math.exp(z[1])) if max(map(abs, f(z))) < 1e-4 else None


def _hq(w, *cot):
    return math.exp(sum(a * b for a, b in zip(w, cot)))


def ky_vong_tran(st, h, a, mua, xi=(None, None), ban=None):
    """Kỳ vọng (nhà, khách) theo từng tiêu chí: {'suc','dh','pd5'} bàn; {('suc'|'sut'|'tran','ft'|'h1')} góc. Thiếu → None."""
    hs, lg, out = st['he_so'], math.log, {}
    g = ky_vong(st, h, a, mua, 'goal')
    cap = lambda w, f: tuple(_hq(w, 1, 1 - j, *f(j)) for j in (0, 1))
    out['suc'] = cap(hs['suc'], lambda j: (lg(g[j]),))
    x = [dac_trung_xi(st, t, z) for t, z in zip((h, a), xi)]
    out['dh'] = None
    if all(x):
        m = st['mu']['ct']
        out['dh'] = cap(hs['dh'], lambda j: (m[j] + x[j]['a'] - x[1 - j]['d'], lg(min(1.5, max(.5, x[j]['cong']))),
                                             x[j]['quen'], x[1 - j]['quen'], -x[1 - j]['dd']))
    p = pd5(st, h), pd5(st, a)
    out['pd5'] = cap(hs['pd5'], lambda j: (lg(p[j][0]), lg(p[1 - j][1]))) if all(p) and all(v > 0 for z in p for v in z) else None
    c, c1, s = (ky_vong(st, h, a, mua, k) for k in ('cor', 'h1', 'sh'))
    out['suc', 'ft'] = cap(hs['suc_ft'], lambda j: (lg(c[j]),))
    out['suc', 'h1'] = cap(hs['suc_h1'], lambda j: (lg(c1[j]), lg(c[j])))
    for y in ('ft', 'h1'):
        out['sut', y] = cap(hs['sut_' + y], lambda j: (lg(s[j]),))
        out['tran', y] = cap(hs['tran_' + y], lambda j: (lg(ban[j] / ban[1 - j]), lg(ban[0] * ban[1]))) if ban else None
    return out


# ---------------------------------------------------------------- chấm kèo
def tier(ev):
    return next((t for t, m in NGUONG if ev is not None and ev >= m), 'C')


def gop(tc):
    v = [p for p in tc.values() if p is not None]
    return _tb(v) if v else None


def siet_chap_ban(side, line, tc):
    """Lý do chấp bàn không giữ được A/B; None khi đạt cả hai điều kiện."""
    q = lambda p: p if side == 0 else 1 - p
    ngoai = {k: tc.get(k) for k in THU_TU['ban'] if k != 'gia'}
    kem = [TEN[k] for k, p in ngoai.items() if p is None or tc.get('gia') is None or q(p) <= q(tc['gia'])]
    ly = []
    if kem:
        ly.append('chưa đủ 5 tiêu chí cao hơn giá (' + ', '.join(kem) + ')')
    duoc = line if side == 0 else -line
    if 0 <= duoc < MOC_DOI_YEU:
        ly.append('cầm đội được chấp dưới 1 bàn' if duoc else 'mốc đồng banh')
    return '; '.join(ly) or None


def _pt(v):
    return f'{v * 100:.0f}%'


def mo_ta(mk, side, b44):
    """'6 tiêu chí TB 62% (giá 49%, phong độ 15 trận 56%, …)' của cửa đã chọn."""
    ten = TEN if mk in BAN else TEN_GOC
    q = lambda p: p if side == 0 else 1 - p
    co = [(k, p) for k, p in b44['tc'].items() if p is not None]
    thieu = [ten[k] for k, p in b44['tc'].items() if p is None]
    return (f"{len(co)} tiêu chí TB {_pt(q(b44['p0']))} (" + ', '.join(f'{ten[k]} {_pt(q(p))}' for k, p in co) + ')'
            + (' – thiếu ' + ', '.join(thieu) if thieu else ''))


def cham_x(mk, x, tc, thieu=None):
    """Bản sao kết quả thị trường của model.evaluate/chc_eval với xác suất gộp, EV theo 6 tiêu chí và hồ sơ 'b44'."""
    p0 = gop(tc)
    sides = []
    for s in x['sides']:
        pe = p0 if s['side'] == 0 else 1 - p0
        sides.append(dict(s, pe=pe, ev=pe * s['odds'] - 1 if s['odds'] else None,
                          gap=pe - s['pf'] if s['odds'] and s.get('pf') else None))
    return dict(x, sides=sides, b44=dict(tc={k: None if v is None else round(v, 6) for k, v in tc.items()}, p0=round(p0, 6),
                                         thieu=thieu))


def tieu_chi(mk, x, kv, phan_tan):
    """Xác suất cửa 0 theo từng tiêu chí. x: kết quả thị trường của bộ máy (mẫu ps, mô hình pm, giá); kv: ky_vong_tran."""
    s0, s1 = x['sides']
    mau = None if s0.get('ps') is None or s1.get('ps') is None else (s0['ps'] + 1 - s1['ps']) / 2
    tc = dict(gia=bo_bien(s0['odds'], s1['odds']), mau=mau, xg=s0.get('pm'))
    if mk in BAN:
        tc.update({k: p_ban(*kv[k], mk, x['line']) if kv and kv[k] else None for k in ('suc', 'dh', 'pd5')})
    else:
        y = 'h1' if mk == 'h1' else 'ft'
        tc.update({k: p_goc(*kv[k, y], mk, x['line'], phan_tan) if kv and kv[k, y] else None for k in ('suc', 'sut', 'tran')})
    return tc


# ---------------------------------------------------------------- nối với bộ máy
def _khoa(s):
    s = ''.join(c for c in unicodedata.normalize('NFKD', str(s).lower()) if c.isalnum())
    return s


def ghep_xi(st, tid, ten):
    """11 tên đội hình chính thức → mã cầu thủ của sổ: bí danh, cầu thủ của đội (khop_ten, rồi họ duy nhất trong đội), cầu thủ
    trùng tên ở đội khác (chuyển đội). Không có trong sổ → tính như cầu thủ mới. Trả (mã, số ghép được)."""
    ct = st['cau_thu']
    cung = {p: dict(name=c['ten']) for p, c in ct.items() if c.get('doi') == tid and c.get('ten')}
    khac = {_khoa(c['ten']): p for p, c in ct.items() if c.get('doi') != tid and c.get('ten')}
    ho = Counter(_khoa(c['name'].split()[-1]) for c in cung.values())
    out = [BI_DANH.get(_khoa(t)) for t in ten]
    out = [p if p in cung else None for p in out]

    def theo_ho(t, con):
        h = _khoa(str(t).split()[-1])
        return next((p for p, c in con.items() if ho[h] == 1 and _khoa(c['name'].split()[-1]) == h), None)
    for cach in (khop_ten, theo_ho, lambda t, con: khac.get(_khoa(t))):
        for i, t in enumerate(ten):
            if out[i] is None:
                out[i] = cach(t, {k: v for k, v in cung.items() if k not in out})
    n = sum(p is not None for p in out)
    return [p or 'moi:' + str(t) for p, t in zip(out, ten)], n


def _tran_moi_nhat(mau):
    """Giờ đá trận La Liga gần nhất trong mẫu phong độ của một đội."""
    ks = [q['identity'][2] for q in mau or () if q.get('lg') and 'laliga' in _khoa(q['lg']) and q.get('identity')]
    return max(ks) if ks else None


def chuan_bi(ids, kick, mau, xi_ten=(None, None), hc=None, tot=None, thu_muc=None):
    """Số liệu mục 44 của một trận: ids = mã đội (nhà, khách) của bộ máy; mau = mẫu phong độ hai đội (để kiểm sổ đã đủ trận mới);
    xi_ten = 11 tên đội hình chính thức từng đội hoặc None; hc/tot = (mốc, giá, giá). Trả dict(kv, thieu, xi)."""
    st = trang_thai(thu_muc)
    doi = [DOI.get(int(i)) for i in ids]
    thieu = [f'chưa có mã đội {i}' for i, d in zip(ids, doi) if d is None]
    for d, m in zip(doi, mau):
        moi = _tran_moi_nhat(m)
        co = d and (st['doi'].get(d) or {}).get('tran')
        if d and moi and (not co or dt.datetime.fromisoformat(moi.replace('Z', '+00:00'))
                          - dt.datetime.fromisoformat(co.replace('Z', '+00:00')) > dt.timedelta(hours=12)):
            thieu.append(f"{(st['doi'].get(d) or {}).get('ten') or d} chưa có số trận {ngay_vn(moi)[8:]}/{ngay_vn(moi)[5:7]}")
    if thieu:
        return dict(kv=None, thieu='; '.join(thieu), xi=None, phan_tan=st['phan_tan'])
    t = dt.datetime.fromisoformat(kick.replace('Z', '+00:00'))
    xi, ghep = [], []
    for d, ten in zip(doi, xi_ten):
        ma, n = ghep_xi(st, d, ten) if ten and len(set(ten)) == 11 else (None, None)
        xi.append(ma if n is not None and n >= 8 else None)    # ghép dưới 8/11 người → dùng mức thường, không đoán
        ghep.append(n)
    kv = ky_vong_tran(st, *doi, t.year if t.month >= 7 else t.year - 1, xi, ban_tu_gia(hc, tot))
    return dict(kv=kv, thieu=None, xi=ghep, phan_tan=st['phan_tan'])


def ho_so_cu(b, kq, nguon_apply):
    """Kết quả bộ cũ của một dòng (đã qua engine.grade và cổng nguồn 0(l)) → 'cu44' lưu trong hồ sơ."""
    b.update(kq)
    nguon_apply(b)
    s = b['s']
    return dict({k: s[k] for k in ('side', 'odds', 'ps', 'psa', 'pm', 'pf', 'ev', 'evm')}, line=b['x']['line'], t=b['t'],
                steps=b['steps'], notes=[n for n in b['notes'] if n.startswith('Mục 8:')],
                **({'truoc_cau_dao': b['truoc_cau_dao']} if b.get('truoc_cau_dao') else {}))


def nhu_cu(o):
    """Dòng hồ sơ nhìn theo bộ cũ (cho các bảng chạy thử mục 42); 'dao44' = cửa bộ cũ ngược cửa đang dùng."""
    cu = o.get('cu44')
    return dict(o, **cu, dao44=cu['side'] != o['side']) if cu else o


def loi_ho_so(o):
    """Lỗi chấm mục 44 của một dòng hồ sơ engine (cổng chặn gọi qua kiem_lech_tt): tính lại từ 6 tiêu chí đã lưu."""
    can = ap(o['tab'], o['mk'], o.get('kick')) and bool(o.get('odds'))
    m = o.get('b44')
    if not m:
        return ['mục 44: kèo La Liga chưa chấm theo 6 tiêu chí'] if can else []
    if not can:
        return ['mục 44: chỉ áp cho 5 kèo chính của La Liga từ ' + NGAY_AP]
    loi, tc, od = [], m['tc'], {s['side']: s['odds'] for s in o['sides']}
    q = lambda p: p if o['side'] == 0 else 1 - p
    if tuple(tc) != THU_TU['ban' if o['mk'] in BAN else 'goc']:
        loi.append('mục 44: sai bộ tiêu chí')
    gia = bo_bien(od.get(0), od.get(1))
    if (gia is None) != (tc['gia'] is None) or gia is not None and abs(gia - tc['gia']) > 1e-5:
        loi.append('mục 44: tiêu chí giá không khớp giá hai cửa')
    if tc['xg'] is not None and o.get('pm') is not None and abs(q(tc['xg']) - o['pm']) > 1e-5:
        loi.append('mục 44: tiêu chí mô hình không khớp hồ sơ')
    p0 = gop(tc)
    if p0 is None or abs(p0 - m['p0']) > 1e-5 or abs(q(p0) * o['odds'] - 1 - o['ev']) > 1e-4:
        return loi + ['mục 44: xác suất gộp hoặc EV không khớp trung bình các tiêu chí']
    kia = od.get(1 - o['side'])
    if kia and (1 - q(p0)) * kia - 1 > o['ev'] + 1e-4:
        loi.append('mục 44: chưa chọn cửa có EV cao hơn')
    cao = tier(o['ev'] + 1e-6)
    if m['thieu']:
        cao = 'C'
    elif o['mk'] == 'hc' and cao in ('A', 'B') and siet_chap_ban(o['side'], o['line'], tc):
        cao = 'C+'
    bac = ('C', 'C+', 'B', 'A')
    if bac.index(o['t']) > bac.index(cao):
        loi.append(f"mục 44: tier {o['t']} cao hơn mức cho phép {cao} (EV {o['ev'] * 100:.1f}%)")
    ha = [z for z in o['steps'] if z[2] in bac]
    if not ha and not o.get('abn') and o['t'] != cao and not o.get('tier_truoc_nguon', o['t']) == cao:
        loi.append(f"mục 44: tier {o['t']} khác {cao} mà không có bước hạ")
    if any(z[0] in ('8', '28', '30(c)', '14(8)', '14(8b)', '20(d)', '43') for z in ha):
        loi.append('mục 44: còn bước hạ của bộ cũ')
    return loi


def chu_ev(ev):
    """EV một số lẻ; khi làm tròn khiến con số nhảy qua ngưỡng tier (1,96% thành 2,0%) thì ghi hai số lẻ để khỏi đọc nhầm."""
    return f"{ev * 100:+.{1 if tier(round(ev, 3)) == tier(ev) else 2}f}%"


def chu_ay(c, b, ky_vong_txt):
    """Đầu ô AY của kèo chấm theo mục 44."""
    s, m = b['s'], b['x']['b44']
    n = sum(v is not None for v in m['tc'].values())
    return f"{c} @{s['odds']:.2f} • {n} tiêu chí {_pt(s['pe'])} / hòa vốn {_pt(1 / s['odds'])} • EV {chu_ev(s['ev'])} • {ky_vong_txt}"


def ly_do(b):
    """Lý do kèo mục 44 nằm ở C+/C, đúng thứ tự đã xét: EV chưa tới mức, rồi từng bước hạ, rồi thiếu nguồn bắt buộc."""
    m, muc_ev = b['x']['b44'], tier(b['s']['ev'])
    if muc_ev == 'C':
        return 'EV dưới 2% (mục 44)'
    ly = ['thiếu số liệu đội (mục 44)'] if m['thieu'] else []
    for muc in dict.fromkeys(z[0] for z in b.get('steps', ()) if z[2] in ('C+', 'C')):
        if muc == '44':
            if not m['thieu']:
                ly.append('chấp bàn chưa đủ điều kiện (mục 44)')
        else:
            ly.append('không đủ mẫu (mục 15)' if muc == '15' else f'hạ theo mục {muc}')
    if muc_ev == 'C+':
        ly.insert(0, 'EV từ 2% đến dưới 5% (mục 44)')
    if b['t'] == 'C' and b.get('tier_truoc_nguon', 'C') != 'C':
        ly.append('chưa đủ nguồn bắt buộc (mục 0(l))')
    if b.get('abn'):
        ly.append('kèo bất thường (mục 16)')
    return '; '.join(ly) or 'xem các mục đã kiểm'


def loi_chu(o, ay):
    """Lỗi câu chữ kết luận của kèo mục 44 so với hồ sơ: lý do theo EV phải đúng mức EV, kèo C/C+ phải có lý do cụ thể."""
    if not o.get('b44') or not ay:
        return []
    ev, loi = tier(o['ev']), []
    if ('EV dưới 2%' in ay) != (ev == 'C'):
        loi.append(f"mục 44: câu 'EV dưới 2%' không khớp EV {o['ev'] * 100:+.1f}%")
    if o['t'] in ('C', 'C+') and ('EV từ 2% đến dưới 5%' in ay) != (ev == 'C+'):
        loi.append(f"mục 44: câu 'EV từ 2% đến dưới 5%' không khớp EV {o['ev'] * 100:+.1f}%")
    if 'xem các mục đã kiểm' in ay:
        loi.append('mục 44: kèo hạ tier mà không nêu được lý do')
    if f"EV {chu_ev(o['ev'])}".replace('.', ',') not in ay:
        loi.append('mục 44: EV trên Sheet khác hồ sơ')
    return loi


TEN_NGAN = dict(gia='giá', mau='phong độ', xg='xG', suc='sức đội', dh='đội hình', pd5='5 trận', sut='sút', tran='thế trận')


def chu_av(b, ngan=False):
    """Câu 6 tiêu chí ở ô AV; ngan=True khi ô chấp bàn vượt giới hạn độ dài (C32.2) – vẫn đủ số của từng tiêu chí."""
    s = b['s']
    if ngan:
        m, q = b['x']['b44'], lambda p: p if s['side'] == 0 else 1 - p
        return (f"Mục 44: TB {_pt(q(m['p0']))} / hòa vốn {_pt(1 / s['odds'])} ("
                + ', '.join(f"{TEN_NGAN[k]} {'thiếu' if p is None else round(q(p) * 100)}" for k, p in m['tc'].items()) + ').')
    return f"Mục 44: {mo_ta(b['mk'], s['side'], b['x']['b44'])} so với hòa vốn {_pt(1 / s['odds'])}."


# ---------------------------------------------------------------- lấy trận mới
def _tai(url):
    loi = None
    for lan in range(4):
        time.sleep(2 * lan)                                   # nguồn chập chờn: nghỉ 2, 4, 6 giây rồi thử lại
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={'Accept-Encoding': 'gzip', 'User-Agent': 'python'}), timeout=12)
            b = r.read()
            return json.loads(gzip.decompress(b) if b[:2] == b'\x1f\x8b' else b)
        except (OSError, ValueError) as exc:
            loi = exc
    raise OSError(f'{url.split("?")[0]}: {loi}')


def doc_tran(eid, tai=_tai):
    """Một trận đã xong → dòng cho cap_nhat; None khi chưa đá xong. Thiếu số thống kê → ValueError (chưa nối, lượt sau lấy lại)."""
    x = tai(GOI.format(eid))
    c = x['header']['competitions'][0]
    if not c['status']['type'].get('completed'):
        return None
    t = {q['homeAway']: q for q in c['competitors']}
    t = [t['home'], t['away']]
    tid = [q['team']['id'] for q in t]
    st = {b['team']['id']: {s['name']: float(s['displayValue']) for s in b.get('statistics', [])
                            if s['name'] in ('totalShots', 'shotsOnTarget', 'wonCorners')}
          for b in (x.get('boxscore') or {}).get('teams', [])}
    ro = {r['team']['id']: r.get('roster') or [] for r in x.get('rosters') or []}
    try:
        sh, sot, cor = ([st[i][k] for i in tid] for k in ('totalShots', 'shotsOnTarget', 'wonCorners'))
    except KeyError as exc:
        raise ValueError(f'trận {eid} chưa có đủ số thống kê ({exc})') from exc
    ten = [q['team']['displayName'] for q in t]
    goc = [(q['time'].get('displayValue') or '', q['text'].split('.')[0][7:].strip()) for q in x.get('commentary') or []
           if q['text'].startswith('Corner,')]
    tong, h1 = Counter(n for _, n in goc), Counter(n for m, n in goc if re.match(r'\d+', m) and int(re.match(r'\d+', m)[0]) <= 45)
    ban = [int(q['score']) for q in t]
    if not goc and sum(cor) > 0:
        raise ValueError(f'trận {eid} chưa có diễn biến góc')
    giong = lambda a, b: SequenceMatcher(None, a.lower(), b.lower()).ratio()
    k = (list(tong) + ['', ''])[:2]
    if len(tong) <= 2 and tong:
        if giong(k[0], ten[0]) + giong(k[1], ten[1]) < giong(k[0], ten[1]) + giong(k[1], ten[0]):
            k = k[::-1]
        cor = [tong.get(n, 0) for n in k]                     # góc đếm từ diễn biến trận (khớp nguồn chấm hơn ô thống kê)
        g1 = [h1.get(n, 0) for n in k]
    else:
        g1 = [0, 0] if not tong else [None, None]
    xi, ct = [], []
    for i in tid:
        chi = lambda p: {q['name']: q.get('value') or 0 for q in p.get('stats') or []}
        ra = [(p, chi(p)) for p in ro.get(i, []) if p.get('starter') or p.get('subbedIn')]
        xi.append([p['athlete']['id'] for p, _ in ra if p.get('starter')])
        ct.append([[p['athlete']['id'], p['athlete'].get('displayName') or '', *(int(s.get(n, 0)) for n in
                   ('totalGoals', 'goalAssists', 'totalShots', 'shotsOnTarget'))] for p, s in ra])
    if any(len(z) != 11 for z in xi):
        raise ValueError(f'trận {eid} chưa có đủ đội hình')
    d = dt.datetime.fromisoformat(c['date'].replace('Z', '+00:00'))
    return dict(id=str(eid), utc=c['date'], mua=d.year if d.month >= 7 else d.year - 1, doi=tid, ten=ten, gf=ban,
                sh=[int(v) for v in sh], sot=[int(v) for v in sot], cor=[int(v) for v in cor], h1=g1, xi=xi, ct=ct)


def nap_moi(thu_muc=None, tai=_tai, bay_gio=None):
    """Nối mọi trận La Liga đã xong sau trận cuối trong sổ. Trả (số trận thêm, [cảnh báo]). Không tải được → sổ giữ nguyên."""
    st = trang_thai(thu_muc)
    nay = (bay_gio or dt.datetime.now(dt.timezone.utc))
    co = json.loads(tep_tran(thu_muc).read_text(encoding='utf-8')) if tep_tran(thu_muc).exists() else []
    da = {x['id'] for x in co} | set(st['cuoi'])               # 'cuoi' = 40 trận cuối đã nằm trong tệp nền
    tu = dt.datetime.fromisoformat(st['nen_den'].replace('Z', '+00:00')) - dt.timedelta(days=1)
    ids, canh = [], []
    try:
        moc = [tu + dt.timedelta(days=30 * i) for i in range((nay - tu).days // 30 + 1)] + [nay + dt.timedelta(days=1)]
        for a, b in zip(moc, moc[1:]):
            r = tai(LICH.format(a.strftime('%Y%m%d'), b.strftime('%Y%m%d')))
            ids += [i['$ref'].split('/events/')[1].split('?')[0] for i in r.get('items', [])]
    except (OSError, ValueError, KeyError) as exc:
        return 0, [f'chưa lấy được lịch trận đã đá: {exc}']
    moi = []
    for i in dict.fromkeys(ids):
        if i in da:
            continue
        try:
            x = doc_tran(i, tai)
        except (OSError, ValueError, KeyError) as exc:
            canh.append(str(exc))
            continue
        if x:
            moi.append(x)
    if moi:
        ds = sorted(co + moi, key=lambda x: (x['utc'], x['id']))
        tep_tran(thu_muc).write_text('[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in ds) + '\n]\n',
                                     encoding='utf-8')
    return len(moi), canh


# ---------------------------------------------------------------- theo dõi RR và mốc báo Nam
def _doc_rr(thu_muc=None):
    p = tep_rr(thu_muc)
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else []


NGUOC = {'Thắng': 'Thua', 'Thắng nửa': 'Thua nửa', 'Hoàn': 'Hoàn', 'Thua nửa': 'Thắng nửa', 'Thua': 'Thắng'}


def ket_qua_cu(o):
    """Kết quả của kèo theo bộ cũ (cùng mốc, có thể khác cửa) suy từ kết quả kèo đang dùng; không chấm được → None."""
    cu = o.get('cu44')
    if not cu or o.get('res') not in NGUOC:
        return None
    return o['res'] if cu['side'] == o['side'] else NGUOC[o['res']]


def lai(res, odds):
    return {'Thắng': odds - 1, 'Thắng nửa': (odds - 1) / 2, 'Hoàn': 0., 'Thua nửa': -.5, 'Thua': -1.}[res]


def dong_cu(rows):
    """Các dòng đã chấm nhìn theo bộ cũ: nuôi tiếp sổ cầu dao mục 43 để quay lại được bất cứ lúc nào."""
    out = []
    for o in rows:
        res = ket_qua_cu(o)
        out.append(dict(o, **o['cu44'], res=res) if res else o)
    return out


def ghi_rr(rows, thu_muc=None):
    """Nối kèo La Liga vừa chấm (dòng của khuon/ket_qua.py) vào results/la_liga_44_rr.json. Trả số dòng mới/đổi."""
    so = {(r['mid'], r['mk']): r for r in _doc_rr(thu_muc)}
    truoc = dict(so)
    for o in rows:
        if not o.get('b44') or o.get('rr') is None or o.get('res') not in NGUOC or not o.get('odds'):
            continue
        cu, k = o.get('cu44') or {}, dt.datetime.fromisoformat(o['kick'].replace('Z', '+00:00')).astimezone(VN)
        r = dict(ngay=k.date().isoformat(), gio=k.strftime('%H:%M'), mid=o['mid'], mk=o['mk'], tran=re.sub(r' \((Nhà|Khách)\)', '', o['lab']),
                 side=o['side'], line=o['line'], odds=o['odds'], t=o['t'], ev=round(o['ev'], 4), res=o['res'], von=o.get('von'),
                 rr=round(o['rr'], 4), chot=bool(o.get('chot')))
        if o['mk'] == 'hc' and (o['line'] if o['side'] == 0 else -o['line']) < 0:
            r['doi_manh'] = True
        if cu and cu.get('odds'):
            r['cu'] = dict(side=cu['side'], odds=cu['odds'], t=cu['t'], res=ket_qua_cu(o))
        so[o['mid'], o['mk']] = r
    n = sum(truoc.get(k) != v for k, v in so.items())
    if n:
        ds = sorted(so.values(), key=lambda r: (r['ngay'], r['gio'], r['mid'], r['mk']))
        tep_rr(thu_muc).write_text('[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False) for r in ds) + '\n]\n', encoding='utf-8')
    return n


def _ab(rows):
    return [r for r in rows if r['t'] in ('A', 'B')]


def on_dinh(rows):
    """Ổn = có kèo B trở lên đã chấm và tổng RR (vốn như báo cáo RR) dương."""
    ab = _ab(rows)
    return bool(ab) and sum(r['rr'] for r in ab) > 0


def chan_han(ngay, thu_muc=None):
    """Lý do chặn lượt phân tích/chốt La Liga của ngày đá `ngay` sau mốc báo; None khi được chạy."""
    ngay = ngay.isoformat() if isinstance(ngay, dt.date) else ngay
    if not BO_MOI or QUYET_DINH or ngay <= HET:
        return None
    rows = [r for r in _doc_rr(thu_muc) if TU <= r['ngay'] <= HET]
    if on_dinh(rows):
        return None
    ab = _ab(rows)
    so = f"{len(ab)} kèo B trở lên, RR {sum(r['rr'] for r in ab):+.2f}R".replace('.', ',') if ab else 'chưa có kèo B trở lên nào được chấm'
    return (f'Mục 44: hết 2 tuần chạy bộ La Liga mới (đến {HET[8:]}/{HET[5:7]}/{HET[:4]}) mà chưa ổn ({so}) – DỪNG, báo Nam quyết '
            'chạy tiếp hay quay lại bộ cũ; không tự chạy, không tự đổi')


def _dem(ds):
    v = [z for z in ds if z is not None]
    return f"{len(v)} kèo {sum(z > 0 for z in v)}–{sum(z < 0 for z in v)}–{sum(z == 0 for z in v)} {sum(v):+.2f}R".replace('.', ',')


def bao_cao(tu=TU, den=HET, thu_muc=None):
    rows = [r for r in _doc_rr(thu_muc) if tu <= r['ngay'] <= den]
    ab = _ab(rows)
    cu = [r['cu'] for r in rows if r.get('cu') and r['cu']['t'] in ('A', 'B') and r['cu']['res']]
    out = [f'# Bộ quy chuẩn La Liga (mục 44), trận đá {tu} đến {den}', '',
           f"{len({r['mid'] for r in rows})} trận, {len(rows)} kèo đã chấm. Thắng–thua–hoàn, mỗi kèo 1R:", '',
           f"- Bộ mới, B trở lên: {_dem(lai(r['res'], r['odds']) for r in ab)}; theo vốn báo cáo {sum(r['rr'] for r in ab):+.2f}R".replace('.', ','),
           f"- Bộ cũ chấm song song, A/B (gồm cầu dao mục 43): {_dem(lai(r['res'], r['odds']) for r in cu)}"]
    for mk, ten in (('hc', 'Chấp bàn'), ('tot', 'Tài/Xỉu bàn'), ('cor', 'Góc FT'), ('h1', 'Góc H1'), ('chc', 'Chấp góc FT')):
        out.append(f"- {ten}, B trở lên: {_dem(lai(r['res'], r['odds']) for r in ab if r['mk'] == mk)}")
    out.append(f"- Chấp bàn cầm đội mạnh (theo dõi riêng): {_dem(lai(r['res'], r['odds']) for r in ab if r.get('doi_manh'))}")
    for t in ('A', 'B', 'C+', 'C'):
        out.append(f"- Tier {t}: {_dem(lai(r['res'], r['odds']) for r in rows if r['t'] == t)}")
    out += ['', 'Kết luận: ' + ('ỔN, RR kèo B trở lên dương.' if on_dinh(rows) else 'CHƯA ỔN – báo Nam quyết, không tự chạy tiếp, không tự đổi.')]
    return '\n'.join(out)


def main():
    lenh = sys.argv[1] if len(sys.argv) > 1 else ''
    if lenh == 'nap':
        n, canh = nap_moi()
        st = trang_thai()
        print(f"Thêm {n} trận; sổ có {st['n']} trận, trận cuối {ngay_vn(st['den'][0])}")
        for c in canh:
            print('CẢNH BÁO:', c)
    elif lenh == 'bao_cao':
        print(bao_cao(*(sys.argv[2:4] if len(sys.argv) > 3 else ())))
    else:
        raise SystemExit(__doc__)


if __name__ == '__main__':
    main()
