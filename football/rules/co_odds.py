"""CỜ ODDS LẠ (Nam chọn 23/12/2026 "Gắn cờ cảnh báo, giữ nguyên tier"; trận từ 26/12/2026 giờ VN) – ĐANG THỬ.

Chỉ là cảnh báo: KHÔNG đổi tier, R đề xuất, Ưu tiên, Sheet hay A1. Căn cứ: 1.275 kèo 25/11–23/12 và 13.014 trận cũ
(/mnt/project-files/odds_la_23-12/theo_giai/). Ngưỡng cố định, không chỉnh trong thời gian thử.

  • NHOM: mỗi chỗ lạ gồm điều kiện, giải được báo cờ và lý do ngắn. `giai` rỗng = chỉ ghi để đo ở mọi giải, không báo Nam.
    Giải bị loại khỏi cờ là giải mà kèo của mình ở chỗ đó đã lãi hoặc hòa; vẫn đo dưới tên '(không báo cờ)'.
  • gan(rows): ghi o['co_odds'] = danh sách mã cờ được báo. tin(o, cua): dòng 'CỜ ODDS LẠ …' cho kèo tier B trở lên.
  • bao_cao(): thắng–thua, RR 1R của kèo có cờ và không cờ, từ results/ket_qua_*.json.
CLI: python3 -B rules/co_odds.py [--tu 2026-12-26] [--den 2027-01-12]
"""
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from rules import r_de_xuat as RDX                                      # noqa: E402

NGAY = dt.date(2026, 12, 26)
AB = ('A', 'B')
TAT_CA = ('CL', 'EL', 'PL', 'LL', 'BL', 'SA', 'PT', 'NL', 'J1')
_CHAP = ('hc', 'chc')
_RR = {'Thắng': lambda x: x - 1, 'Thắng nửa': lambda x: (x - 1) / 2, 'Hoàn': lambda x: 0.0, 'Hòa': lambda x: 0.0,
       'Thua nửa': lambda x: -0.5, 'Thua': lambda x: -1.0}


def _yeu(o, hc):
    """Cửa chọn là đội được chấp (hc: mốc chấp bàn theo đội nhà, âm = nhà chấp)."""
    return bool(hc) and o['mk'] in _CHAP and o['side'] == (1 if hc < 0 else 0)


def _gia_yen(o):
    t = o.get('truoc_chot') or {}
    return (t.get('odds') is not None and t.get('line') == o['line'] and t.get('side') == o['side']
            and abs(o['odds'] - t['odds']) < 0.05 - 1e-9)


def _tru(*bo):
    return tuple(g for g in TAT_CA if g not in bo)


NHOM = {
    'chap_goc_doi_yeu': dict(
        ten='chấp góc cầm đội yếu, đội mạnh đá sân nhà', giai=_tru('BL', 'J1'),
        dk=lambda o, hc: o['mk'] == 'chc' and _yeu(o, hc) and hc < 0),
    'xiu_goc_lech_suc': dict(
        ten='Xỉu góc FT khi đội nhà chấp từ 1,25 bàn', giai=_tru('CL', 'LL', 'J1'),
        dk=lambda o, hc: o['mk'] == 'cor' and o['side'] == 1 and hc is not None and hc <= -1.25),
    'xiu_the_can_suc': dict(
        ten='Xỉu thẻ khi hai đội cân sức', giai=_tru('BL', 'J1'),
        dk=lambda o, hc: o['mk'] == 'card' and o['side'] == 1 and hc is not None and abs(hc) < 0.75),
    'll_doi_yeu': dict(
        ten='La Liga cầm đội yếu ở chấp bàn', giai=('LL',),
        dk=lambda o, hc: o['tab'] == 'LL' and o['mk'] == 'hc' and _yeu(o, hc)),
    'bl_xiu': dict(
        ten='BL chọn Xỉu bàn', giai=('BL',),
        dk=lambda o, hc: o['tab'] == 'BL' and o['mk'] == 'tot' and o['side'] == 1),
    # Nhóm nghi ngờ: chỉ đo, không báo.
    'the_gia_cao': dict(ten='thẻ giá từ 2,15', giai=(), dk=lambda o, hc: o['mk'] == 'card' and o['odds'] >= 2.15),
    'tai_the_lech_suc': dict(ten='Tài thẻ khi chấp từ 1,25 bàn', giai=(),
                             dk=lambda o, hc: o['mk'] == 'card' and o['side'] == 0 and hc is not None and abs(hc) >= 1.25),
    'pl_chap_goc': dict(ten='PL chấp góc, phong độ từ 65% mà giá không theo', giai=(),
                        dk=lambda o, hc: o['tab'] == 'PL' and o['mk'] == 'chc' and (o.get('ps') or 0) >= 0.65
                        and o.get('pf') is not None and o['pf'] <= 0.5),
    'll_chap_goc_yen': dict(ten='La Liga chấp góc, giá đứng yên', giai=(),
                            dk=lambda o, hc: o['tab'] == 'LL' and o['mk'] == 'chc' and _gia_yen(o)),
    'j1_goc_thap': dict(ten='J1 góc FT mốc dưới 9,5', giai=(), dk=lambda o, hc: o['tab'] == 'J1' and o['mk'] == 'cor' and o['line'] < 9.5),
    'j1_chap_ban': dict(ten='J1 chấp bàn giá 1,90–2,02', giai=(),
                        dk=lambda o, hc: o['tab'] == 'J1' and o['mk'] == 'hc' and 1.90 <= o['odds'] < 2.02),
}


def _ngay(o):
    return RDX.ngay_vn(o['kick']) if o.get('kick') else None


def _du(o):
    return o.get('odds') is not None and o.get('line') is not None and o.get('side') in (0, 1)


def _moc_chap(rows):
    """Mốc chấp bàn theo đội nhà của từng trận; trận thiếu mốc → không có khóa."""
    return {str(o['mid']): o['line'] for o in rows if o.get('mk') == 'hc' and o.get('line') is not None}


def xet(o, hc):
    """(mã báo cờ, mã chỉ đo) của một kèo có giá."""
    if not _du(o):
        return [], []
    dinh = [m for m, n in NHOM.items() if n['dk'](o, hc)]
    return [m for m in dinh if o['tab'] in NHOM[m]['giai']], [m for m in dinh if o['tab'] not in NHOM[m]['giai']]


def gan(rows):
    """Ghi cờ vào hồ sơ dòng (trận từ 26/12). Không đụng trường nào khác."""
    moc = _moc_chap(rows)
    for o in rows:
        o.pop('co_odds', None)
        ngay = _ngay(o)
        if ngay and ngay >= NGAY and (co := xet(o, moc.get(str(o['mid'])))[0]):
            o['co_odds'] = co
    return rows


def tin(o, cua):
    """Dòng tin báo cho kèo tier B trở lên có cờ; kèo khác trả None (chỉ ghi hồ sơ)."""
    if o.get('t') not in AB or not o.get('co_odds'):
        return None
    return (f"CỜ ODDS LẠ (ĐANG THỬ, không đổi tier) {o['tab']}{o['row']} {o['time']} {o['lab'][:38]} {cua}"
            f" • tier {o['t']}: {'; '.join(NHOM[m]['ten'] for m in o['co_odds'])}")


def _tong(ds):
    return (f"{sum(r > 0 for _, r in ds)}–{sum(r < 0 for _, r in ds)}, {sum(r for _, r in ds):+.2f}R".replace('.', ',')
            if ds else 'chưa có kèo')


def _dong(ten, ds):
    return f"| {ten} | {len(ds)} | {_tong(ds)} | {_tong([x for x in ds if x[0].get('t') in AB])} |"


def bao_cao(tu=None, den=None, thu_muc=None):
    """Kèo có cờ so với không cờ, vốn 1R mỗi kèo ở giá chốt. Kèo rung không tính."""
    tu, den = max(str(tu or NGAY), str(NGAY)), str(den or '9999')
    ds = []
    for f in sorted(Path(thu_muc or ROOT / 'results').glob('ket_qua_*.json')):
        d = json.loads(f.read_text(encoding='utf-8'))
        if not isinstance(d, dict) or not tu <= str(d.get('ngay')) <= den:
            continue
        moc = _moc_chap(d['keo'])
        for o in d['keo']:
            if _du(o) and o.get('res') in _RR:
                ds.append((o, _RR[o['res']](o['odds']), *xet(o, moc.get(str(o['mid'])))))
    dau = f'CỜ ODDS LẠ (ĐANG THỬ, vốn 1R mỗi kèo, từ {NGAY:%d/%m/%Y})'
    if not ds:
        return dau + ': chưa có kèo nào được chấm'
    lay = lambda dk: [(o, r) for o, r, co, do in ds if dk(co, do)]
    dong = [dau, '| Nhóm | Số kèo | Thắng–thua, RR | Riêng A/B |', '|---|---:|---|---|',
            _dong('Có cờ', lay(lambda co, do: co)), _dong('Không cờ', lay(lambda co, do: not co))]
    dong += [_dong('Cờ: ' + n['ten'], x) for m, n in NHOM.items() if (x := lay(lambda co, do: m in co))]
    dong += [_dong('Chỉ đo: ' + n['ten'] + (' (không báo cờ)' if n['giai'] else ''), x)
             for m, n in NHOM.items() if (x := lay(lambda co, do: m in do))]
    return '\n'.join(dong)


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--tu')
    ap.add_argument('--den')
    a = ap.parse_args()
    print(bao_cao(a.tu, a.den))
