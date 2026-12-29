"""GIÁ TỐI THIỂU • CHẠY THỬ (Nam 29/12/2026 16:35 "Ok phần này chạy thử trên 150 trận"; mọi tab, trận từ 30/12/2026 giờ VN) – ĐANG THỬ.

Chỉ hiện thêm một dòng dưới kèo chấp bàn, Tài/Xỉu bàn cả trận tier B trở lên: KHÔNG đổi tier, R đề xuất, Ưu tiên, Sheet hay A1.
  • Giá hợp lý = giá Pinnacle của đúng cửa, đúng mốc, bỏ biên. Giá tối thiểu = giá hợp lý × 1,02, làm tròn lên 0,01.
  • Giá cao nhất đang có: Pinnacle, 1xBet, Stake, bet365 (bảng giá quant_b2 vừa lấy, không gọi mạng thêm); kèo Nam đã gửi giá thì chỉ dùng giá đó.
  • ĐỦ GIÁ khi giá cao nhất từ mức tối thiểu; không lấy được bảng giá thì tính mức tối thiểu theo hồ sơ và ghi chưa so được giá.
  • gan(keo, bang): ghi o['gia_tt'] cho kèo mọi tier (lượt chốt giữ trong hồ sơ để chấm). tin(o, cua): dòng trong tin.
  • DU_TRAN trận đầu tiên (theo giờ đá, đã chấm, có ít nhất một kèo so được giá ở lượt chốt) thì báo Nam NGAY, xét đúng một lần.
CLI: python3 -B rules/gia_toi_thieu.py [--csv <tệp>]   (--csv: danh sách từng kèo để gửi kèm báo cáo 150 trận)
"""
import datetime as dt
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from khuon import nguon as NG                                          # noqa: E402
from rules import loai_keo as LK, r_de_xuat as RDX                      # noqa: E402
from rules.co_odds import AB, _RR                                       # noqa: E402

NGAY = dt.date(2026, 12, 30)
DU_TRAN = 150
CU = 180                                                                # giây, giá Pinnacle cũ hơn thì ghi rõ trong dòng
TEN = 'GIÁ TỐI THIỂU (ĐANG THỬ, không đổi tier/R)'
_so = LK._so


def _trong(o):
    return (o.get('mk') in ('hc', 'tot') and o.get('kick') and o.get('side') in (0, 1) and o.get('pf') and None not in (o.get('odds'), o.get('line'))
            and RDX.ngay_vn(o['kick']) >= NGAY)


def _xet(o, gia, tuoi):
    g = LK.gia_tot(o, gia) if gia else None
    ly = g[2] if g else 1 / o['pf']
    r = dict(min=math.ceil(100 * (1 + LK.LOI) * ly - 1e-9) / 100, ly=round(ly, 4), gia=None, nha=None, dat=None)
    if g:
        r.update(gia=g[0], nha=g[1])
        if (o.get('odds_sources') or {}).get('selected') == NG.USER:
            r.update(gia=o['odds'], nha='giá Nam gửi')
        r['dat'] = r['gia'] >= r['min'] - 1e-9
        if tuoi is not None:
            r['tuoi'] = tuoi
    return r


def gan(keo, bang):
    """bang: {mid: (bảng giá các nhà, tuổi giá Pinnacle tính bằng giây)}. Lỗi ở đây không được làm hỏng lượt chốt; không đụng trường nào khác."""
    for o in keo:
        o.pop('gia_tt', None)
        try:
            if _trong(o):
                o['gia_tt'] = _xet(o, *bang.get(o.get('mid'), (None, None)))
        except Exception as exc:
            print(f'Giá tối thiểu: chưa tính được {o.get("lab")} – {exc}', file=sys.stderr)


def chu(o):
    r = o['gia_tt']
    s = f"vào từ {_so(r['min'])}"
    if r['dat'] is None:
        return s + ' • chưa so được giá các nhà'
    s += f" • cao nhất đang có {_so(r['gia'])} {r['nha']} → {'ĐỦ GIÁ' if r['dat'] else 'CHƯA ĐỦ GIÁ'}"
    return s + (f" (giá Pinnacle cũ {math.ceil(r['tuoi'] / 60)} phút, xem lại trước khi vào)" if (r.get('tuoi') or 0) > CU else '')


def tin(o, cua):
    if o.get('t') not in AB or not o.get('gia_tt'):
        return None
    return f"{TEN} {o['tab']}{o['row']} {o['time']} {o['lab'][:38]} {cua} • tier {o['t']}: {chu(o)}"


def _ket_qua(thu_muc=None):
    """[(kèo, lãi 1R ở giá cao nhất lúc chốt)] của DU_TRAN trận đầu tiên, và số trận."""
    ds = []
    for f in Path(thu_muc or ROOT / 'results').glob('ket_qua_*.json'):
        d = json.loads(f.read_text(encoding='utf-8'))
        if isinstance(d, dict):
            ds += [(o, _RR[o['res']](o['gia_tt']['gia'])) for o in d['keo']
                   if o.get('mk') in ('hc', 'tot') and (o.get('gia_tt') or {}).get('dat') is not None and o.get('res') in _RR]
    tran = sorted({(o['kick'], o['mid']) for o, _ in ds})[:DU_TRAN]
    return [(o, r) for o, r in ds if (o['kick'], o['mid']) in set(tran)], len(tran)


def tien_do(thu_muc=None):
    """Một dòng sau mỗi lượt chấm; đủ DU_TRAN trận thì kèm bảng để báo Nam."""
    ds, n = _ket_qua(thu_muc)
    if n < DU_TRAN:
        return f'{TEN}: {n}/{DU_TRAN} trận đã chấm, {sum(o["gia_tt"]["dat"] for o, _ in ds)}/{len(ds)} kèo đủ giá.'
    return f'ĐỦ {DU_TRAN} TRẬN GIÁ TỐI THIỂU, BÁO NAM:\n' + bang(ds)


def bang(ds):
    from rules.gia_chay import _tong
    dong = ['| Lúc chốt, 1R mỗi kèo ở giá cao nhất | Tier B trở lên | C+ và C | Tất cả |', '|---|---|---|---|']
    for ten, dat in (('Đủ giá', True), ('Chưa đủ giá', False)):
        v = [(o['t'] in AB, r) for o, r in ds if o['gia_tt']['dat'] is dat]
        o_ = lambda x: f'{len(x)} kèo: {_tong(x)}'
        dong.append(f"| {ten} | {o_([r for ab, r in v if ab])} | {o_([r for ab, r in v if not ab])} | {o_([r for _, r in v])} |")
    dong += ['', '| Nhãn lúc chốt | Tier B trở lên | C+ và C | Tất cả |', '|---|---|---|---|']
    for ten, loc in (('Nghi nặng (cả hai)', ('nang',)), ('Nghi bịp', ('bip',)), ('Nghi ăn may', ('may',)), ('Không nghi', ('mu', 'loi')), ('Thiếu số liệu', ('thieu',))):
        v = [(o['t'] in AB, r) for o, r in ds if (o.get('loai_keo') or {}).get('nhan', 'thieu') in loc]
        dong.append(f"| {ten} | {o_([r for ab, r in v if ab])} | {o_([r for ab, r in v if not ab])} | {o_([r for _, r in v])} |")
    return '\n'.join(dong)


def ghi_csv(ds, tep):
    import csv
    from rules import doi_tier as DT
    with open(tep, 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f)
        w.writerow(['Giờ đá (UTC)', 'Giải', 'Trận', 'Kèo', 'Tier', 'Giá trong hồ sơ', 'Giá tối thiểu', 'Giá cao nhất lúc chốt', 'Nhà cái', 'Đủ giá', 'Nhãn', 'Kết quả', 'Lãi lỗ 1R ở giá cao nhất'])
        for o, r in sorted(ds, key=lambda x: (x[0]['kick'], x[0]['tab'], x[0]['row'])):
            g = o['gia_tt']
            w.writerow([o['kick'], o['tab'], o['lab'], DT.cua(o), o['t'], o['odds'], g['min'], g['gia'], g['nha'], 'có' if g['dat'] else 'không',
                        LK.TEN[(o.get('loai_keo') or {}).get('nhan', 'thieu')], o['res'], round(r, 3)])


if __name__ == '__main__':
    ds_, n_ = _ket_qua()
    print(tien_do())
    if ds_ and n_ < DU_TRAN:
        print(bang(ds_))
    if '--csv' in sys.argv:
        ghi_csv(ds_, sys.argv[sys.argv.index('--csv') + 1])
