"""ĐO BỘ MÁY (Nam 22/12/2026, đợt khóa quy chuẩn): chỉ đọc kết quả đã chấm, KHÔNG đổi tier, Ưu tiên, R, Sheet hay A1.

Trả lời hai câu cho từng giải và từng loại kèo:
  1. Xác suất máy có đúng không, có hơn giá nhà cái đã bỏ biên không (Brier, càng thấp càng tốt).
  2. Giá lúc phân tích có tốt hơn giá T−20 không: CLV = giá lúc phân tích × xác suất công bằng T−20 − 1.
     Chỉ tính khi cùng mốc; đổi mốc thì đếm chiều chạy.
  3. Giá đã chọn có tốt hơn giá SÁT GIỜ ĐÁ không: dùng ảnh Pinnacle cuối cùng trước bóng lăn (khuon/chup_gia.py),
     tra đúng mốc đã vào kể cả mốc phụ. Trận không có ảnh thì không tính.
  4. Giá đã chọn so với GIÁ ĐÓNG: như câu 3 nhưng chỉ dùng ảnh chụp trong 10 phút trước giờ đá, tách từng loại kèo
     (chup_gia.py --gio-da, ảnh ở ANH_DONG, từ trận 29/12/2026).
Khoảng 95% lấy mẫu lại theo TRẬN vì các kèo cùng trận không độc lập. Kèo thẻ tách riêng (mục 29).
CLI: python3 -B rules/do_luong.py 2026-12-23 2027-01-30 [--ket-qua 'results/ket_qua_*.json']
"""
import argparse
import glob
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from khuon.dinh_danh import cung_tran, utc
DIEM = {'Thắng': 1.0, 'Thắng nửa': 0.75, 'Thua nửa': 0.25, 'Thua': 0.0}   # hoàn không tính
TEN = {'hc': 'Chấp bàn', 'tot': 'Tài/Xỉu bàn', 'cor': 'Góc FT', 'h1': 'Góc H1', 'chc': 'Chấp góc', 'card': 'Thẻ',
       'btts': 'BTTS', 'tgn': 'Góc đội nhà', 'tgk': 'Góc đội khách', 'hc_h1': 'Chấp bàn H1', 'tot_h1': 'Tài/Xỉu bàn H1'}
ANH_DONG = Path('/mnt/project-files/gia_dong_anh')     # ảnh 2 phút và 1 phút trước giờ đá, thư mục chung của dự án
PHUT_DONG = 10
KEO_CHAP = ('hc', 'chc', 'hc_h1')


def doc(tu, den, mau):
    """Kèo đã chấm trong khoảng ngày; trùng trận và loại kèo thì lấy tệp ghi sau cùng."""
    ra = {}
    for f in sorted(glob.glob(mau), key=lambda p: Path(p).stat().st_mtime):
        d = json.load(open(f, encoding='utf-8'))
        if not isinstance(d, dict) or not tu <= str(d.get('ngay')) <= den:
            continue
        for o in d.get('keo') or ():
            ra[(o.get('mid') or o.get('lab'), o['mk'])] = o
    return list(ra.values())


def xac_suat(o):
    """(xác suất máy, xác suất giá bỏ biên, kết quả) hoặc None khi thiếu số."""
    if o.get('ev') is None or not o.get('odds') or o.get('pf') is None or o.get('res') not in DIEM:
        return None
    return (1 + o['ev']) / o['odds'], o['pf'], DIEM[o['res']]


def clv(o):
    """('gia', CLV) khi cùng mốc; ('moc', +1 thuận / −1 ngược) khi đổi mốc; None khi không đo được."""
    t = o.get('truoc_chot') or {}
    if not t.get('odds') or not o.get('chot') or t.get('side') is None or None in (t.get('line'), o.get('line')):
        return None
    if t['line'] == o['line']:
        if o.get('pf') is None:
            return None
        return 'gia', t['odds'] * (o['pf'] if t['side'] == o['side'] else 1 - o['pf']) - 1
    d = o['line'] - t['line']                 # mốc chấp ghi theo đội nhà; mốc Tài/Xỉu là tổng
    thuan = (d < 0) if o['mk'] in KEO_CHAP else (d > 0)
    return 'moc', 1 if thuan == (t['side'] == 0) else -1


def doc_anh(tu, den, goc=None):
    """Mọi ảnh giá trong khoảng ngày, mới nhất đứng trước."""
    ra = []
    for g in ([Path(goc)] if goc else [ROOT / 'khuon/gia', ANH_DONG]):
        for f in g.glob('*/anh/*.json'):
            if tu <= f.parts[-3] <= den:
                ra.append(json.loads(f.read_text(encoding='utf-8')))
    return sorted(ra, key=lambda a: a['luc_utc'], reverse=True)


def clv_sat_gio(o, keo, anh, phut=None):
    """CLV của keo = {side, line, odds} so với ảnh giá cuối trước giờ đá của trận o; None khi thiếu ảnh hoặc mốc.
    phut: chỉ nhận ảnh chụp trong ngần ấy phút trước giờ đá."""
    if None in (keo.get('side'), keo.get('line'), keo.get('odds')) or not o.get('kick'):
        return None
    nha, khach = (x.strip() for x in o['lab'].replace(' (Khách)', '').split(' (Nhà) – '))
    for a in anh:
        if a['giai'] != o['tab'] or utc(a['luc_utc']) >= utc(o['kick']):
            continue
        if phut and (utc(o['kick']) - utc(a['luc_utc'])).total_seconds() > 60 * phut:
            continue
        t = next((t for t in a['tran'] if cung_tran(nha, khach, o['kick'], t['nha'], t['khach'], t['start'])), None)
        if t is None:
            continue
        g = next((g for g in t['gia'].get(o['mk'], ()) if g[0] == keo['line']), None)
        if g is None:
            return None
        return keo['odds'] * (1 / g[1 + keo['side']]) / (1 / g[1] + 1 / g[2]) - 1
    return None


def khoang(nhom, ham, lan=2000):
    """Khoảng 95% của ham(danh sách) khi lấy mẫu lại theo trận."""
    tran = list(nhom.values())
    if len(tran) < 10:
        return None
    r = random.Random(1)
    v = sorted(ham([x for g in r.choices(tran, k=len(tran)) for x in g]) for _ in range(lan))
    return v[int(lan * .025)], v[int(lan * .975)]


def _tb(v):
    return sum(v) / len(v)


def _nhom(rows, khoa):
    g = defaultdict(list)
    for o, x in rows:
        g[khoa(o)].append((o, x))
    return sorted(g.items())


def _theo_tran(rows):
    g = defaultdict(list)
    for o, x in rows:
        g[o.get('mid') or o.get('lab')].append(x)
    return g


def _so(v, p=1):
    return f'{v:+.{p}f}'.replace('.', ',').replace('-', '−')


def bao_cao(keo, anh=()):
    P = [(o, x) for o in keo if (x := xac_suat(o))]
    C = [(o, x) for o in keo if (x := clv(o))]
    ra = [f'# Đo bộ máy • {len(keo)} kèo đã chấm • {len({o.get("mid") or o.get("lab") for o in keo})} trận', '',
          '## 1. Xác suất máy so với giá nhà cái và kết quả', '',
          '| Nhóm | Kèo | Trận | Máy | Giá | Thật | Sai số máy − giá (×1000) | 95% | Đọc |', '|---|---:|---:|---:|---:|---:|---:|---|---|']

    def dong(ten, rows):
        if not rows:
            return
        X = [x for _, x in rows]
        ham = lambda L: 1000 * _tb([(m - y) ** 2 - (g - y) ** 2 for m, g, y in L])
        T = _theo_tran(rows)
        k = khoang(T, ham)
        doc_ = 'ít trận' if k is None else 'máy hơn giá' if k[1] < 0 else 'máy kém giá' if k[0] > 0 else 'chưa phân biệt được'
        ra.append(f'| {ten} | {len(X)} | {len(T)} | ' + ' | '.join(f'{100 * _tb([x[i] for x in X]):.1f}%'.replace('.', ',') for i in range(3))
                  + f' | {_so(ham(X))} | {"–" if k is None else _so(k[0]) + " … " + _so(k[1])} | {doc_} |')

    chinh = [r for r in P if r[0]['mk'] != 'card']
    dong('Tất cả, trừ thẻ', chinh)
    dong('Tier A/B, trừ thẻ', [r for r in chinh if r[0]['t'] in ('A', 'B')])
    for t, r in _nhom(chinh, lambda o: o['tab']):
        dong(t, r)
    for t, r in _nhom(P, lambda o: TEN.get(o['mk'], o['mk'])):
        dong(t, r)
    ra += ['', '## 2. Giá lúc phân tích so với giá T−20', '',
           '| Nhóm | Cùng mốc | CLV trung bình | 95% | Mốc chạy thuận | Mốc chạy ngược |', '|---|---:|---:|---|---:|---:|']

    def dong_clv(ten, rows):
        if not rows:
            return
        gia = [(o, x[1]) for o, x in rows if x[0] == 'gia']
        moc = [x[1] for _, x in rows if x[0] == 'moc']
        k = khoang(_theo_tran(gia), lambda L: 100 * _tb(L)) if gia else None
        ra.append(f'| {ten} | {len(gia)} | {_so(100 * _tb([x for _, x in gia])) + "%" if gia else "–"} | '
                  f'{"–" if k is None else _so(k[0]) + "% … " + _so(k[1]) + "%"} | {moc.count(1)} | {moc.count(-1)} |')

    cc = [r for r in C if r[0]['mk'] != 'card']
    dong_clv('Tất cả, trừ thẻ', cc)
    dong_clv('Tier A/B lúc phân tích', [r for r in cc if (r[0].get('truoc_chot') or {}).get('t') in ('A', 'B')])
    for t, r in _nhom(cc, lambda o: o['tab']):
        dong_clv(t, r)
    for t, r in _nhom(C, lambda o: TEN.get(o['mk'], o['mk'])):
        dong_clv(t, r)
    ra += ['', '## 3. So với giá sát giờ đá', '']
    muc3 = []
    for ten, lay in (('Giá lúc phân tích', lambda o: o.get('truoc_chot') or {}), ('Giá chốt T−20', lambda o: o if o.get('chot') else {})):
        S = [(o, ('gia', x)) for o in keo if o['mk'] != 'card' and (x := clv_sat_gio(o, lay(o), anh)) is not None]
        muc3 += [(ten, S), (ten + ', tier A/B', [r for r in S if lay(r[0]).get('t') in ('A', 'B')])]
    if any(S for _, S in muc3):
        ra += ['| Nhóm | Kèo | CLV trung bình | 95% |', '|---|---:|---:|---|']
        for ten, S in muc3:
            if S:
                gia = [(o, x[1]) for o, x in S]
                k = khoang(_theo_tran(gia), lambda L: 100 * _tb(L))
                ra.append(f'| {ten} | {len(gia)} | {_so(100 * _tb([x for _, x in gia]))}% | '
                          f'{"–" if k is None else _so(k[0]) + "% … " + _so(k[1]) + "%"} |')
    else:
        ra.append('Chưa có trận nào vừa được chấm vừa có ảnh giá sát giờ.')
    ra += ['', f'## 4. So với giá đóng (ảnh trong {PHUT_DONG} phút trước giờ đá)', '']
    dong4 = []
    for ten, lay in (('Giá lúc phân tích', lambda o: o.get('truoc_chot') or {}), ('Giá chốt T−20', lambda o: o if o.get('chot') else {})):
        S = [(o, x) for o in keo if (x := clv_sat_gio(o, lay(o), anh, PHUT_DONG)) is not None]
        ab = [r for r in S if lay(r[0]).get('t') in ('A', 'B')]
        for t, r in [('mọi loại, trừ thẻ', [r for r in S if r[0]['mk'] != 'card']), ('tier A/B, trừ thẻ', [r for r in ab if r[0]['mk'] != 'card'])] \
                + _nhom(S, lambda o: TEN.get(o['mk'], o['mk'])) + [(t + ', tier A/B', r) for t, r in _nhom(ab, lambda o: TEN.get(o['mk'], o['mk']))]:
            if r:
                k = khoang(_theo_tran(r), lambda L: 100 * _tb(L))
                dong4.append(f'| {ten}, {t} | {len(r)} | {_so(100 * _tb([x for _, x in r]))}% | '
                             f'{"–" if k is None else _so(k[0]) + "% … " + _so(k[1]) + "%"} | {sum(x > 0 for _, x in r)} |')
    ra += ['| Nhóm | Kèo | CLV trung bình | 95% | Kèo CLV dương |', '|---|---:|---:|---|---:|'] + dong4 if dong4 else ['Chưa có trận nào có ảnh giá đóng.']
    ra += ['', 'CLV dương nghĩa là giá đã chọn tốt hơn giá công bằng về sau. Biên nhà cái làm CLV của kèo chọn ngẫu nhiên âm khoảng 2–4%.']
    return '\n'.join(ra)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('tu'); ap.add_argument('den')
    ap.add_argument('--ket-qua', default=str(ROOT / 'results/ket_qua_*.json'))
    a = ap.parse_args(argv)
    keo = doc(a.tu, a.den, a.ket_qua)
    if not keo:
        print(f'Chưa có kèo đã chấm từ {a.tu} đến {a.den}')
        return 1
    print(bao_cao(keo, doc_anh(a.tu, a.den)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
