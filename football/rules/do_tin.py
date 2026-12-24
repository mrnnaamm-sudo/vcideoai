"""ĐỘ TIN TỪNG LOẠI KÈO (Nam 25/12/2026 "Ý 4 ok triển khai thử"; trận từ 26/12/2026 giờ VN) – ĐANG THỬ.

Hai kèo cùng tier B chưa chắc đáng tin như nhau. Lượt chốt T−20 in thêm một dòng cho kèo tier B trở lên: loại kèo đó
ở tier A/B đến nay thắng thua ra sao. CHỈ hiện thông tin: KHÔNG đổi tier, R đề xuất, Ưu tiên, Sheet hay A1.
Theo loại kèo, không theo giải. Ngưỡng cố định, không chỉnh trong thời gian thử.

  • Nguồn: results/do_tin_nen.json (1.275 kèo 25/11–23/12/2026, đã khử trùng) + mọi results/ket_qua_*.json sau đó,
    nên sau mỗi lượt chấm số tự cập nhật. Lãi tính vốn 1R mỗi kèo ở giá chốt. Kèo rung không tính.
  • Mức: CAO = từ 30 kèo A/B và lãi rõ (cả khoảng 95% trên 0), cả loại kèo cũng lãi;
         THẤP = từ 15 kèo A/B và lỗ rõ (cả khoảng 95% dưới 0), cả loại kèo cũng lỗ (cảnh báo sớm hơn khen);
         CHƯA ĐỦ SỐ = dưới 30 kèo A/B; VỪA = còn lại.
  • La Liga từ 23/12 chấm 5 kèo chính bằng cách riêng (mục 44) nên đếm riêng, không trộn hai cách.
CLI: python3 -B rules/do_tin.py [--den 2027-01-11]
"""
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from rules import la_liga_44 as LL44                                    # noqa: E402
from rules.co_odds import AB, NGAY, _RR, _ngay                          # noqa: E402

HET_NEN = '2026-12-23'
MIN_CAO, MIN_THAP = 30, 15
TEN = {'hc': 'chấp bàn', 'tot': 'Tài/Xỉu bàn', 'cor': 'góc cả trận', 'h1': 'góc H1', 'chc': 'chấp góc', 'card': 'thẻ',
       'btts': 'hai đội ghi bàn', 'tgn': 'góc đội nhà', 'tgk': 'góc đội khách', 'hc_h1': 'chấp bàn H1',
       'tot_h1': 'Tài/Xỉu bàn H1'}


def _loai(o):
    """(cách chấm riêng của La Liga?, loại kèo)."""
    return bool(o.get('kick')) and bool(LL44.ap(o['tab'], o['mk'], o['kick'])), o['mk']


def doc(thu_muc=None, den=None):
    """Kèo đã chấm có giá, mỗi trận một dòng cho mỗi loại; trùng thì lấy tệp ngày sau."""
    thu_muc, ra = Path(thu_muc or ROOT / 'results'), {}
    nen = json.loads((ROOT / 'results/do_tin_nen.json').read_text(encoding='utf-8'))
    for d in nen['keo']:
        o = dict(zip(nen['cot'], d))
        ra[o['ngay'], o['tab'], o['tran'], o['mk']] = o
    for f in sorted(thu_muc.glob('ket_qua_*.json')):
        d = json.loads(f.read_text(encoding='utf-8'))
        if not isinstance(d, dict) or not HET_NEN < str(d.get('ngay')):
            continue
        for o in d['keo']:
            if o.get('odds') is not None and o.get('res') in _RR:
                ra[str(d['ngay']), o['tab'], str(o['mid']), o['mk']] = dict(o, ngay=str(d['ngay']))
    return [o for o in ra.values() if o['ngay'] <= str(den or '9999')]


def _dem(ds):
    r = [_RR[o['res']](o['odds']) for o in ds]
    n, tb = len(r), sum(r) / len(r) if r else 0.0
    sai = 1.96 * math.sqrt(sum((x - tb) ** 2 for x in r) / (n - 1) / n) if n > 1 else math.inf
    return dict(n=n, thang=sum(x > 0 for x in r), thua=sum(x < 0 for x in r), rr=sum(r), duoi=tb - sai, tren=tb + sai)


def muc(ab, ca):
    """Mức tin từ số đếm tier A/B (ab) và mọi tier (ca) của một loại kèo."""
    if ab['n'] >= MIN_THAP and ab['tren'] < 0 and ca['rr'] < 0:
        return 'THẤP'
    if ab['n'] < MIN_CAO:
        return 'CHƯA ĐỦ SỐ'
    return 'CAO' if ab['duoi'] > 0 and ca['rr'] > 0 else 'VỪA'


def bang(keo):
    """{loại: dict(ab, ca, muc)} trên danh sách kèo đã chấm."""
    nhom = {}
    for o in keo:
        nhom.setdefault(_loai(o), []).append(o)
    ra = {}
    for k, ds in nhom.items():
        ab, ca = _dem([o for o in ds if o['t'] in AB]), _dem(ds)
        ra[k] = dict(ab=ab, ca=ca, muc=muc(ab, ca))
    return ra


def gan(rows, thu_muc=None):
    """Ghi o['do_tin'] cho kèo tier B trở lên có giá của trận từ 26/12. Không đụng trường nào khác."""
    b = None
    for o in rows:
        o.pop('do_tin', None)
        ngay = _ngay(o)
        if o.get('t') not in AB or o.get('odds') is None or not ngay or ngay < NGAY:
            continue
        b = bang(doc(thu_muc)) if b is None else b
        x = b.get(_loai(o)) or dict(ab=_dem([]), muc='CHƯA ĐỦ SỐ')
        o['do_tin'] = dict(muc=x['muc'], n=x['ab']['n'], thang=x['ab']['thang'], thua=x['ab']['thua'], rieng=_loai(o)[0])
    return rows


def chu(o):
    d = o['do_tin']
    ten = TEN[o['mk']] + (' La Liga (cách chấm mới)' if d['rieng'] else '')
    if not d['n']:
        return f"{d['muc']} • {ten} tier A/B chưa có kèo nào được chấm"
    return f"{d['muc']} • {ten} tier A/B đến nay {d['thang']} thắng, {d['thua']} thua"


def tin(o, cua):
    """Dòng tin báo chốt cho kèo tier B trở lên; kèo khác trả None."""
    if o.get('t') not in AB or not o.get('do_tin'):
        return None
    return f"ĐỘ TIN (ĐANG THỬ, không đổi tier) {o['tab']}{o['row']} {o['time']} {o['lab'][:38]} {cua} • tier {o['t']}: {chu(o)}"


def _tong(d):
    return f"{d['n']} kèo, {d['thang']}–{d['thua']}, {d['rr']:+.1f}R".replace('.', ',')


def bao_cao(thu_muc=None, den=None):
    """Mức tin hiện tại từng loại kèo, và kèo A/B từ 26/12 theo mức đã báo lúc chốt."""
    keo = doc(thu_muc, den)
    b = bang(keo)
    dong = ['ĐỘ TIN TỪNG LOẠI KÈO (ĐANG THỬ, vốn 1R mỗi kèo, từ 25/11/2026)',
            '| Loại kèo | Mức | Tier A/B | Mọi tier |', '|---|---|---|---|']
    for k in sorted(b, key=lambda k: (k[0], list(TEN).index(k[1]))):
        dong.append(f"| {TEN[k[1]]}{' La Liga (cách mới)' if k[0] else ''} | {b[k]['muc']} | {_tong(b[k]['ab'])} | {_tong(b[k]['ca'])} |")
    bao = [o for o in keo if o.get('do_tin') and o['t'] in AB]
    phan = [f"{m}: {_tong(_dem(ds))}" for m in ('CAO', 'VỪA', 'THẤP', 'CHƯA ĐỦ SỐ')
            if (ds := [o for o in bao if o['do_tin']['muc'] == m])]
    dong.append('Kèo A/B từ 26/12 theo mức đã báo lúc chốt: ' + ('; '.join(phan) or 'chưa có kèo nào được chấm'))
    return '\n'.join(dong)


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--den')
    print(bao_cao(den=ap.parse_args().den))
