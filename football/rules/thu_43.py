"""A1 mục 43(d) (Nam duyệt 22/12/2026): CHẠY THỬ BẢN MÔ HÌNH MỚI CHO LA LIGA (ĐANG THỬ, trận đá từ 23/12/2026).

Chỉ tính lại từ hồ sơ engine và kết quả đã đá; KHÔNG đổi tier, Ưu tiên, R, Sheet. Tham số khóa ngày 22/12/2026, không chỉnh theo
kết quả trong thời gian thử. Mỗi trận chỉ dùng dữ liệu các trận kết thúc trước giờ đá.

  • V2   – bàn: Poisson theo đối thủ trên 380 trận La Liga gần nhất (bán rã 270 ngày, co 8, Elo làm nền), bàn thắng trộn nửa npxG,
           phòng ngự trộn 25% số cú sút, rồi tự hiệu chuẩn hiệu bàn theo các trận trước trong mùa (ridge 40).
  • G2   – góc FT/H1: Poisson theo đối thủ (bán rã 150 ngày) + phần dư sân nhà và Elo học từ các trận trước (ridge 60).
  • E150 – đối chứng: khi Elo lệch từ 150 thì hiệu bàn = (Elo nhà + 65 − Elo khách)/100, tổng bàn và các trận khác giữ bản đang áp.

CLI: python3 -B rules/thu_43.py nap                      – nạp thêm trận La Liga đã xong (FotMob, ClubElo) vào results/thu_43_LL.json
     python3 -B rules/thu_43.py 2026-12-23 2027-01-04 [--ra bao_cao_43.md]
Cần khoảng 125 trận mới để kết luận; trước đó chỉ báo tiến độ.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

for _b in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):   # ma trận nhỏ: 1 luồng là đủ; nhiều luồng thì hai lượt
    os.environ.setdefault(_b, '1')                                          # chạy cùng lúc tranh CPU và treo ngay ở ca kiểm 43(d)
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from khuon import fotmob as FM, nap
from rules import thu_42 as T42
import model as M

TEP = ROOT / 'results' / 'thu_43_LL.json'
DANG_THU = 'ĐANG THỬ'
COT = ('gf', 'sut', 'npxg', 'goc', 'goc_h1')           # mỗi trận: [nhà, khách] theo từng cột
BAN, GOC = ('hc', 'tot'), ('chc', 'cor', 'h1')
KET_THUC = 135 / 1440                                  # trận được coi là xong sau giờ đá 135 phút
SO_TRAN_CAN = 125


def _ngay(utc):
    return nap.utc(utc).timestamp() / 86400


# ---------- dữ liệu ----------
def doc():
    return json.loads(TEP.read_text(encoding='utf-8'))


def luu(d):
    tran = ',\n'.join(json.dumps(r, ensure_ascii=False) for r in d['tran'])
    elo = ',\n'.join(f'{json.dumps(k)}: {json.dumps(v)}' for k, v in sorted(d['elo'].items()))
    TEP.write_text(f'{{"ten": {json.dumps(d["ten"], ensure_ascii=False)},\n"tran": [\n{tran}\n],\n"elo": {{\n{elo}\n}}}}\n',
                   encoding='utf-8')


def _elo_ngay(ngay, ten):
    """{mã đội: Elo} của bảng ClubElo ngày `ngay` (trước ngày đá)."""
    html = urllib.request.urlopen(urllib.request.Request(f'https://clubelo.com/{ngay}', headers={'User-Agent': 'Mozilla/5.0'}),
                                  timeout=30).read().decode()
    if f'<h1>{ngay}</h1>' not in html:
        raise ValueError(f'ClubElo không trả bảng ngày {ngay}')
    el = {n: int(v) for n, v in re.findall(
        r'alt="ESP"(?:(?!</tr>).)*?<span class="Ast">([^<]+)</span></a></td><td class="r">(\d{3,4})</td>', html, re.S)}
    out = {t: el.get(nap._elo_key(n)) for t, n in ten.items()}
    if None in out.values():
        raise ValueError(f'ClubElo {ngay} thiếu: {[ten[t] for t, v in out.items() if v is None]}')
    return out


def nap_them():
    d = doc()
    co = {r['id'] for r in d['tran']}
    moi = [f for f in FM.giai(87, None)['fixtures']['allMatches']
           if f['status'].get('finished') and not f['status'].get('cancelled') and str(f['id']) not in co]
    for f in sorted(moi, key=lambda f: f['status']['utcTime']):
        md = FM.tran(str(f['id']), True)
        S, S1 = nap.stats_of(md['content']), nap.stats_of(md['content'], 'FirstHalf')
        cap = {'gf': tuple(int(x) for x in md['header']['status']['scoreStr'].split(' - ')), 'sut': nap._pair(S.get('total_shots')),
               'npxg': nap._pair(S.get('expected_goals_non_penalty')), 'goc': nap._pair(S.get('corners')),
               'goc_h1': nap._pair(S1.get('corners'))}
        if cap['goc'] is None or cap['goc_h1'] is None:
            print(f"Bỏ {f['home']['name']} – {f['away']['name']}: FotMob thiếu số góc", file=sys.stderr)
            continue
        d['tran'].append(dict(id=str(f['id']), utc=f['status']['utcTime'], h=str(f['home']['id']), a=str(f['away']['id']), mua=True,
                              **{k: list(v) if v else [None, None] for k, v in cap.items()}))
    d['tran'].sort(key=lambda r: r['utc'])
    for r in d['tran']:
        ngay = str(dt.date.fromisoformat(r['utc'][:10]) - dt.timedelta(days=1))
        if r['mua'] and ngay not in d['elo']:
            d['elo'][ngay] = _elo_ngay(ngay, d['ten'])
    luu(d)
    print(f"Sổ thử 43: thêm {len(d['tran']) - len(co)} trận, tổng {len(d['tran'])}")


# ---------- mô hình ----------
def _hieu(a):
    return a[:, 0] - a[:, 1]


def _cap(tong, hieu):
    v = np.clip(hieu, .3 - tong, tong - .3)
    return np.c_[tong + v, tong - v] / 2


def _poisson(X, y, w, nen, co):
    """Hồi quy Poisson có phạt về `nen`; w = trọng số thời gian."""
    ok = np.isfinite(y)
    X, y, w = X[ok], y[ok], w[ok]
    b = nen.copy()
    b[0] = np.log(y.mean())
    pen = np.full(len(b), co * y.mean())
    pen[:2] = .001
    for _ in range(20):
        mu = np.exp(X @ b)
        buoc = np.linalg.solve((X.T * (w * mu)) @ X + np.diag(pen), X.T @ (w * (y - mu)) - pen * (b - nen))
        b += buoc
        if np.max(abs(buoc)) < 1e-7:
            return b
    raise ValueError('Poisson không hội tụ')


def du_bao(d):
    """{mã trận: dict(V2=[bàn nhà, khách], G2=[góc FT nhà, khách, góc H1 nhà, khách], elo=[nhà, khách])} cho các trận mùa này."""
    ds = d['tran']
    doi = sorted({t for r in ds for t in (r['h'], r['a'])})
    vt = {t: i for i, t in enumerate(doi)}
    n = len(doi)
    X = np.zeros((2 * len(ds), 2 * n + 2))
    for j, r in enumerate(ds):
        for i, (s, t) in enumerate(((r['h'], r['a']), (r['a'], r['h']))):
            X[2 * j + i, [0, 1, 2 + vt[s], 2 + n + vt[t]]] = [1, 1 - 2 * i, 1, 1]
    Y = {k: np.array([v for r in ds for v in r[k]], float) for k in COT}
    ts = np.array([_ngay(r['utc']) for r in ds])
    mua = [j for j, r in enumerate(ds) if r['mua']]
    tho_ban, tho_goc, elo = [], [], []
    for j in mua:
        ix = np.flatnonzero(ts <= ts[j] - KET_THUC)[-380:]
        i = (2 * ix[:, None] + np.arange(2)).ravel()
        A = X[2 * j:2 * j + 2]
        tuoi = np.repeat(ts[ix] - ts[j], 2)
        bang = d['elo'][str(dt.date.fromisoformat(ds[j]['utc'][:10]) - dt.timedelta(days=1))]
        tb = np.mean(list(bang.values()))
        e = np.array([bang.get(t, tb) - tb for t in doi])
        khong, nen = np.zeros(2 * n + 2), np.r_[0, 0, e, -e] / 2 * .004
        w = 2 ** (tuoi / 270)
        g, npx = Y['gf'][i], Y['npxg'][i]
        ok = np.isfinite(npx)
        g = np.where(ok, .5 * g + .5 * npx * g[ok].mean() / npx[ok].mean(), g)
        b, sut = _poisson(X[i], g, w, nen, 8), _poisson(X[i], Y['sut'][i], w, khong, 8)
        b[2 + n:] = .75 * b[2 + n:] + .25 * sut[2 + n:]
        tho_ban.append(np.exp(A @ b))
        w = 2 ** (tuoi / 150)
        tho_goc.append(np.concatenate([np.exp(A @ _poisson(X[i], Y[k][i], w, khong, 8)) for k in ('goc', 'goc_h1')]))
        elo.append([bang[ds[j]['h']], bang[ds[j]['a']]])
    tho_ban, tho_goc, elo = map(np.array, (tho_ban, tho_goc, elo))
    tm = ts[mua]
    truoc = [np.flatnonzero(tm <= t - KET_THUC) for t in tm]
    that = {k: _hieu(np.array([ds[j][k] for j in mua], float)) for k in ('gf', 'goc', 'goc_h1')}

    def phan_du(Z, x, y, ridge):
        return np.array([Z[j] @ np.linalg.solve(Z[i].T @ Z[i] + ridge * np.eye(2), Z[i].T @ (y - x)[i]) for j, i in enumerate(truoc)])
    mot = np.ones(len(mua))
    x = _hieu(tho_ban)
    v2 = _cap(tho_ban.sum(1), x + phan_du(np.c_[mot, x], x, that['gf'], 40))
    g2 = []
    for c, k in ((0, 'goc'), (2, 'goc_h1')):
        a = tho_goc[:, c:c + 2]
        g2.append(_cap(a.sum(1), _hieu(a) + phan_du(np.c_[mot, _hieu(elo) / 100], _hieu(a), that[k], 60)))
    g2 = np.hstack(g2)
    return {ds[j]['id']: dict(V2=v2[k].tolist(), G2=g2[k].tolist(), elo=elo[k].tolist()) for k, j in enumerate(mua)}


def _pmf(mean, r, n):
    return np.array(M.nb_pmf(mean, r * mean, n)) if r > 1 else np.array([M.pois(mean, k) for k in range(n)])


def xac_suat(mk, tb, line):
    """[P thắng, P thua] quy đổi (nửa thắng = 0,5) của cửa 1 theo trung bình `tb` = [nhà, khách]; phân phối như bộ máy (mục 19)."""
    if mk in ('cor', 'h1'):
        tong = (sum(tb) + line) / 2 if mk == 'cor' else sum(tb)
        p = _pmf(tong, 1.35 if mk == 'cor' else 1.3, 40)
        v = np.arange(40) - line
    else:
        r, n = (1.3, 40) if mk == 'chc' else (1, 11)
        p = np.outer(_pmf(tb[0], r, n), _pmf(tb[1], r, n)).ravel()
        k = np.arange(n)
        v = np.add.outer(k, k).ravel() - line if mk == 'tot' else np.subtract.outer(k, k).ravel() + line
    y = np.clip(2 * v, -1, 1)
    return np.array([(p * y.clip(0)).sum(), (p * (-y).clip(0)).sum()])


def cham(P, odds, ps, mk):
    """Trộn mục 8 → dict(pe cửa 1, side, tier, ev, odds). Tier là công thức mục 8 và mục 40(a), chưa có các bước hạ khác."""
    pf = 1 / odds / (1 / odds).sum()
    psa = (pf + ps) / 2
    evm = P * (odds - 1) - P[::-1]
    a = .1 if mk == 'cor' else .4
    pe = a * (1 + evm) / odds + .3 * psa + (.7 - a) * pf
    ev = pe * odds - 1
    s = int(np.argmax(ev))
    t = T42.cong_thuc_8(ev[s], evm[s], pe[s] - pf[s], ps[s], pf[s], psa[s], odds[s])
    if mk == 'cor' and s == 1:
        t = 'C'
    return dict(pe=pe[0], pf=pf[0], side=s, t=t, odds=odds[s])


# ---------- báo cáo ----------
def _mau(H, A, mk, line):
    """Tỷ lệ mẫu mục 8(a) của hai cửa trên các trận mẫu (nhà, khách)."""
    if mk in ('hc', 'chc'):
        f, g = ('gf', 'ga') if mk == 'hc' else ('cf', 'ca')
        v = [M.settle(s * (r[f] - r[g]) + line) for R, s in ((H, 1), (A, -1)) for r in R if None not in (r.get(f), r.get(g))]
    else:
        v = [(r['gf'] + r['ga']) if mk == 'tot' else r.get(mk) for r in H + A]
        v = [M.settle(x - line) for x in v if x is not None]
    return np.array([M.rate(v)[0], M.rate([-x for x in v])[0]])


def bao_cao(tu, den):
    d = doc()
    tran = {r['id']: r for r in d['tran']}
    db = du_bao(d)
    ho = {k: o for k, o in T42.nap_ho_so(tu, den).items() if o.get('tab') == 'LL'}
    mau = {mid: o['mau_tran'] for (_, mid, _), o in ho.items() if o.get('mau_tran')}
    dong, cho = [], set()
    for (_, mid, mk), o in ho.items():
        so = mid.removeprefix('LL')
        odds = {z['side']: z['odds'] for z in o.get('sides') or []}
        if mk not in BAN + GOC or o.get('line') is None or not odds.get(0) or not odds.get(1) or mid not in mau:
            continue
        if so not in db:
            cho.add(so)
            continue
        r, u, kv = tran[so], db[so], o['kv']
        odds = np.array([odds[0], odds[1]])
        ps = _mau(*mau[mid], mk, o['line'])
        cu = [kv['lh'], kv['la']] if mk in BAN else [kv['ch'], kv['ca_']] if mk == 'chc' else \
            [kv['cor'] / 2] * 2 if mk == 'cor' else [kv['h1'] / 2] * 2
        if mk in BAN:
            lech = u['elo'][0] - u['elo'][1]
            e150 = cu if mk == 'tot' or abs(lech) < 150 else _cap(np.array([sum(cu)]), np.array([(lech + 65) / 100]))[0]
            ban = dict(A1=cu, E150=e150, moi=u['V2'])
        else:
            ban = dict(A1=cu, moi=u['G2'][2:] if mk == 'h1' else u['G2'][:2])
        cot = dict(hc='gf', tot='gf', chc='goc', cor='goc', h1='goc_h1')[mk]
        that = r[cot][0] - r[cot][1] + o['line'] if mk in ('hc', 'chc') else sum(r[cot]) - o['line']
        y = float(np.clip(2 * that, -1, 1))
        dong.append(dict(id=so, mk=mk, y=y, **{k: cham(xac_suat(mk, v, o['line']), odds, ps, mk) for k, v in ban.items()}))
    return dong, len(cho)


def bang(tu, den):
    dong, cho = bao_cao(tu, den)
    n = len({r['id'] for r in dong})
    ra = [f'# Mục 43(d): chạy thử bản mới cho La Liga ({DANG_THU}) {tu} đến {den}', '',
          f'{n}/{SO_TRAN_CAN} trận đã có kết quả' + (f', {cho} trận có hồ sơ nhưng chưa có trong sổ (chạy lệnh nap)' if cho else '')
          + '. Sai số càng thấp càng tốt; A/B chỉ áp công thức mục 8 và 40(a), mỗi kèo 1R.', '',
          '| Nhóm | Bản | Kèo | Sai số Brier | A/B | Thắng | Thua | R |', '|---|---|---:|---:|---:|---:|---:|---:|']
    for ten, mks in (('Bàn', BAN), ('Góc', GOC)):
        a = [r for r in dong if r['mk'] in mks and r['y'] != 0]
        if not a:
            continue
        sai = lambda f: np.mean([(f(r) - (r['y'] + 1) / 2) ** 2 for r in a])
        ra.append(f"| {ten} | Giá nhà cái | {len(a)} | {sai(lambda r: r['A1']['pf']):.4f} |  |  |  |  |")
        for k, nhan in (('A1', 'Đang áp'), ('E150', 'Elo từ 150'), ('moi', 'V2' if mks is BAN else 'G2')):
            if k not in a[0]:
                continue
            v = [(r[k], r['y'] * (1 - 2 * r[k]['side'])) for r in dong if r['mk'] in mks and r[k]['t'] in T42.AB]
            R = [(z['odds'] - 1) * y if y > 0 else y for z, y in v]
            ra.append(f"| {ten} | {nhan} | {len(a)} | {sai(lambda r: r[k]['pe']):.4f} | {len(R)} | {sum(x > 0 for x in R)} | "
                      f"{sum(x < 0 for x in R)} | {sum(R):+.2f} |")
    return '\n'.join(ra)


def main():
    if sys.argv[1:2] == ['nap']:
        return nap_them()
    ap = argparse.ArgumentParser()
    ap.add_argument('tu')
    ap.add_argument('den')
    ap.add_argument('--ra', type=Path)
    x = ap.parse_args()
    txt = bang(x.tu, x.den)
    if x.ra:
        x.ra.write_text(txt + '\n', encoding='utf-8')
    print(txt)


if __name__ == '__main__':
    main()
