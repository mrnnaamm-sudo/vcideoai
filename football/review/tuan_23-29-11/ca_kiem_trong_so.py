"""Ca A1 8(b) độc lập. Chạy python3 -B out/ca_kiem_trong_so.py."""
from math import isclose
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'repo/football'))
from model import chc_eval, evaluate


def _q(gf, ga, home, cf, ca, h1):
    return dict(gf=gf, ga=ga, home=home, cf=cf, ca=ca, cor=cf + ca, h1=h1, cards=4)


def _close(a, b):
    return isclose(a, b, rel_tol=0, abs_tol=1e-9)


def _check(a, o, oo):
    pm_gia = (a['evm'] + 1) / o
    if oo is None:
        p = .55 * pm_gia + .45 * a['ps']
        return a['pf'] is None and _close(a['psa'], a['ps']) and _close(a['pe'], p) and _close(a['ev'], o*p - 1)
    cong_bang = oo / (o + oo)
    mau_co = (a['ps'] + cong_bang) / 2
    p = .4 * pm_gia + .3 * mau_co + .3 * cong_bang
    return (_close(a['pf'], cong_bang) and _close(a['psa'], mau_co)
            and _close(a['pe'], p) and _close(a['ev'], o*p - 1))


def _inputs():
    h = [_q(3, 0, True, 8, 3, 6)] * 6 + [_q(0, 1, False, 4, 7, 4)] * 4
    a = [_q(0, 2, False, 3, 7, 3)] * 7 + [_q(2, 1, True, 5, 3, 4)] * 3
    return h, a


def _hai_cua():
    h, a = _inputs()
    gia = {'hc': (-.75, 1.81, 2.15), 'tot': (2.75, 2.07, 1.79),
           'cor': (9.5, 1.91, 1.97), 'h1': (4.25, 1.96, 1.86), 'chc': (-1.25, 1.92, 1.88)}
    kv, bets = evaluate(h, a, {k:v for k,v in gia.items() if k != 'chc'})
    bets['chc'] = chc_eval(h, a, *gia['chc'], kv)
    # Mốc ¼ và giá khác 2 buộc ca kiểm phân biệt pm ở giá 2 với pm ở giá thực.
    ben_chap = bets['hc']['sides'][0]
    if _close(ben_chap['pm'], (1 + ben_chap['evm']) / ben_chap['odds']):
        return False
    return all(_check(s, gia[k][i+1], gia[k][2-i]) for k, bet in bets.items()
               for i, s in enumerate(bet['sides']))


def _mot_cua():
    h, a = _inputs()
    kv, bets = evaluate(h, a, {'h1': (4.5, 1.82, None)})
    ch = chc_eval(h, a, -1.5, None, 1.92, kv)
    h1 = bets['h1']['sides']
    return (_check(h1[0], 1.82, None) and h1[1]['ev'] is None
            and _check(ch['sides'][1], 1.92, None) and ch['sides'][0]['ev'] is None)


CASES = [
    ('8', 'Hai cửa: 40/30/30, mẫu co và mô hình ở đúng giá cho 5 thị trường', _hai_cua),
    ('8', 'Thiếu một cửa: 55/45, giữ mẫu thô, cửa thiếu giá không có EV', _mot_cua),
]

if __name__ == '__main__':
    for muc, desc, run in CASES:
        assert run(), f'Mục {muc} không đạt: {desc}'
        print(f'ĐẠT mục {muc} • {desc}')
