"""ĐO THEO GÓP Ý BÊN QC (Nam 29/12/2026) – chỉ đọc hồ sơ và in ra: KHÔNG đổi tier, R, Ưu tiên, Sheet hay A1, không ghi tệp nào.

  1. Máy so với giá cùng giờ: điểm sai số w×(1−p)² + l×p², w và l là phần tiền thắng, thua thật (hoàn 0, nửa kèo 0,5). Số âm là máy đoán tốt hơn giá.
     Khoảng 95% lấy mẫu lại theo NGÀY. Bỏ kèo thẻ. Dòng 0R vẫn tính vì đây là chấm dự báo, không phải chấm tiền.
  2. EV có bền không: kèo A/B còn giữ EV từ 5% và từ 2% khi giá vào thấp hơn 0,01 • 0,03 • 0,05.
  3. Mốc phần tư (±0,25, ±0,75…): phong độ máy đếm so với đếm theo tiền thu về. Máy tính nửa thắng 0,5, nửa thua 0 trên cả lượt nên ra thấp hơn;
     CHƯA sửa vì đang khóa quy chuẩn, chỉ đo xem đếm đúng thì EV đổi bao nhiêu và đoán có tốt hơn không.
CLI: python3 -B rules/do_qc.py [--tu 2026-11-25] [--den 2027-01-30]
"""
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import model                                                            # noqa: E402
from rules import do_luong as DL                                        # noqa: E402

PHAN = {'Thắng': (1, 0), 'Thắng nửa': (.5, 0), 'Hoàn': (0, 0), 'Thua nửa': (0, .5), 'Thua': (0, 1)}
TIN_PHONG_DO = 0.3 * 0.5                                                # mục 8: 30% mẫu, mẫu đã co một nửa về giá


def doc(tu, den, mau=None):
    """Kèo đã chấm, trừ thẻ, kèm ngày của tệp; trùng trận và loại kèo thì lấy tệp ghi sau cùng."""
    ra = {}
    for f in sorted((ROOT / 'results').glob('ket_qua_*.json') if mau is None else mau, key=lambda p: p.stat().st_mtime):
        d = json.loads(f.read_text(encoding='utf-8'))
        if isinstance(d, dict) and tu <= str(d.get('ngay')) <= den:
            for o in d.get('keo') or ():
                ra[(o.get('mid') or o.get('lab'), o['mk'])] = dict(o, ngay=d['ngay'])
    return [o for o in ra.values() if o['mk'] != 'card' and o.get('ev') is not None and o.get('pf') and o.get('odds') and o.get('res') in PHAN]


def diem(o, p):
    w, l = PHAN[o['res']]
    return w * (1 - p) ** 2 + l * p * p


def hon_gia(ds, p=lambda o: (1 + o['ev']) / o['odds'], nen=lambda o: o['pf'], lan=2000):
    """(chênh điểm × 1000, cận dưới, cận trên); dưới 10 ngày thì không có khoảng."""
    g = defaultdict(lambda: [0.0, 0.0])
    for o in ds:
        g[o['ngay']][0] += diem(o, p(o)) - diem(o, nen(o))
        g[o['ngay']][1] += sum(PHAN[o['res']])
    v = list(g.values())
    tinh = lambda x: 1000 * sum(a for a, _ in x) / (sum(b for _, b in x) or 1)
    if len(v) < 10:
        return tinh(v), None, None
    r = random.Random(1)
    b = sorted(tinh(r.choices(v, k=len(v))) for _ in range(lan))
    return tinh(v), b[int(lan * .025)], b[int(lan * .975)]


def giu_ev(o, giam, nguong):
    return (1 + o['ev']) / o['odds'] * (o['odds'] - giam) - 1 >= nguong - 1e-9


def phong_do_tien(o):
    """Tỉ lệ phong độ quy theo tiền thu về, chỉ cho chấp bàn mốc phần tư có mẫu trận; không dựng lại được ps của máy → None."""
    mau = o.get('mau_tran') or ()
    if o['mk'] != 'hc' or len(mau) != 2 or abs(o['line'] * 2 % 1) < 1e-9:
        return None
    v = [model.settle((1 if i == 0 else -1) * (t['gf'] - t['ga']) + o['line']) * (1 - 2 * o['side']) for i, m in enumerate(mau) for t in m]
    if not v or abs(model.rate(v)[0] - o['ps']) > .002:
        return None
    thu = [1 + (x * (o['odds'] - 1) if x > 0 else x) for x in v if x]
    return sum(thu) / len(thu) / o['odds'] if thu else None


def ev_moc(o):
    f = phong_do_tien(o)
    return None if f is None else o['ev'] + TIN_PHONG_DO * (f - o['ps']) * o['odds']


def bao_cao(ds):
    so = lambda x, n=1: f'{x:+.{n}f}'.replace('.', ',').replace('-', '−')
    ra = [f"ĐO THEO GÓP Ý QC • {len(ds)} kèo, {len({o['ngay'] for o in ds})} ngày", '1. Máy so với giá cùng giờ (×1000, âm là máy đoán tốt hơn):']
    nhom = [('Tất cả', ds), ('Tier A/B', [o for o in ds if o['t'] in ('A', 'B')])] + [(DL.TEN[k], [o for o in ds if o['mk'] == k]) for k in DL.TEN if k != 'card']
    for ten, x in nhom:
        if x:
            t, a, b = hon_gia(x)
            ra.append(f"- {ten}: {len(x)} kèo, {so(t)}" + (f" (95% {so(a)} … {so(b)})" if a is not None else ' (ít ngày)'))
    ab = nhom[1][1]
    ra.append(f'2. {len(ab)} kèo A/B khi giá vào thấp hơn:')
    ra += [f"- thấp hơn {str(g).replace('.', ',')}: còn {sum(giu_ev(o, g, .05) for o in ab)} kèo EV từ 5%, {sum(giu_ev(o, g, .02) for o in ab)} kèo từ 2%" for g in (.01, .03, .05)]
    q = [(o, e) for o in ds if (e := ev_moc(o)) is not None]
    if q:
        n = len(q)
        t, a, b = hon_gia([dict(o, moi=e) for o, e in q], p=lambda o: (1 + o['moi']) / o['odds'], nen=lambda o: (1 + o['ev']) / o['odds'])
        ra.append(f"3. Chấp bàn mốc phần tư: {n} kèo, EV trung bình {so(100 * sum(o['ev'] for o, _ in q) / n)}% → {so(100 * sum(e for _, e in q) / n)}% khi đếm theo tiền thu về; "
                  f"{sum(o['ev'] < .05 <= e for o, e in q)} kèo vượt mốc 5%; đếm lại so với cách đang chạy {so(t)}" + (f' (95% {so(a)} … {so(b)})' if a is not None else ' (ít ngày)'))
    return '\n'.join(ra)


if __name__ == '__main__':
    lay = lambda k, m: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else m
    print(bao_cao(doc(lay('--tu', '2026-11-25'), lay('--den', '2027-01-30'))))
