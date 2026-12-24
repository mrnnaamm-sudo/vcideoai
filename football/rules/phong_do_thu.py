"""PHONG ĐỘ + ĐỐI ĐẦU, bốn phần bổ sung (Nam duyệt 24/12/2026 15:49; trận từ 26/12/2026 giờ VN) – ĐANG THỬ.

Chỉ cảnh báo và ghi nhận: KHÔNG đổi tier, R đề xuất, Ưu tiên, Sheet hay A1. Căn cứ: 41.124 trận cũ
(/mnt/project-files/phong_do_doi_dau_24-12/). Hệ số, ngưỡng cố định, không chỉnh trong thời gian thử.

  • B1 CỜ ĂN MAY (chấp bàn FT): m = TB 10 trận của (hiệu bàn − 0,30 × hiệu sút trúng đích). Đội được chọn ăn may hơn đối thủ
    từ 0,6 bàn → cảnh báo. gan(rows) ghi o['an_may']; tin(o, cua) là dòng tin báo cho kèo tier B trở lên.
  • B2, B3 (đo sau trận, PL LL BL SA PT NL; NL không có kèo thẻ): góc, thẻ, chênh góc tính theo 30 trận co về mức giải; thẻ cộng thêm phần đối đầu.
    So với kỳ vọng của máy và số thật. Lịch sử lấy football-data.co.uk, chỉ dùng trận trước ngày đá.
  • B4 (đo sau trận, PT và J1): chấp bàn theo đội trội đối đầu cùng giải 5 năm.
CLI: python3 -B rules/phong_do_thu.py [--tu 2026-12-26] [--den 2027-01-12] [--lich-su <thư mục csv>] [--bo-lich-su]
"""
import collections
import csv
import datetime as dt
import json
import re
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from rules import r_de_xuat as RDX                                      # noqa: E402

NGAY = dt.date(2026, 12, 26)
AB = ('A', 'B')
N_MAY, N_MAY_MIN, HS_SUT, NGUONG_MAY = 10, 8, 0.30, 0.6
DU_KEO = 100                                    # đủ số kèo dính cờ thì báo Nam xét hạ tier
# B2, B3: hệ số khớp trên 39.688 trận 2001–12/2026. Kỳ vọng = mức giải + hệ số × (TB 30 trận − mức giải) [+ hệ số đối đầu × lệch].
HS_GOC, HS_CHENH, HS_THE, HS_THE_DD, HS_DD = 0.714, 0.723, 0.895, 0.920, 0.250
N_DAI, N_GIAI = 30, 420
CSV = {'PL': 'E0', 'LL': 'SP1', 'BL': 'D1', 'SA': 'I1', 'PT': 'P1', 'NL': 'N1'}
B4_GIAI = {'PT': ('Liga Portugal',), 'J1': ('J. League', 'J1 League')}   # khớp đúng tên, không lấy hạng dưới hay cúp
B4_NGUONG = 0.6
BAN_THU = {'card': (('thẻ 30 trận', 'card'), ('thẻ 30 trận + đối đầu', 'card_dd')),
           'cor': (('tổng góc 30 trận', 'cor'),), 'chc': (('chênh góc 30 trận', 'chc'),)}


def _ngay(o):
    return RDX.ngay_vn(o['kick']) if o.get('kick') else None


def _du(o):
    return o.get('odds') is not None and o.get('line') is not None and o.get('side') in (0, 1)


def _so(x, dau=True):
    return f"{x:{'+' if dau else ''}.1f}".replace('.', ',').replace('-', '−')


# ---------- B1 ----------
def may_doi(mau):
    """(mức ăn may mỗi trận, số trận) của một đội trong 10 trận gần nhất đủ sút trúng đích; dưới 8 trận → None."""
    du = [m for m in mau or [] if None not in (m.get('gf'), m.get('ga'), m.get('sotf'), m.get('sota'))]
    du = sorted(du, key=lambda m: dt.datetime.strptime(m['date'], '%d/%m/%Y'))[-N_MAY:]
    if len(du) < N_MAY_MIN:
        return None
    return sum(m['gf'] - m['ga'] - HS_SUT * (m['sotf'] - m['sota']) for m in du) / len(du), len(du)


def an_may(o):
    """Hồ sơ ăn may của kèo chấp bàn FT; thiếu số liệu → None. lech > 0 nghĩa là đội được chọn ăn may hơn."""
    if o.get('mk') != 'hc' or not _du(o) or len(o.get('mau_tran') or ()) != 2:
        return None
    doi = [may_doi(m) for m in o['mau_tran']]
    if None in doi:
        return None
    lech = doi[o['side']][0] - doi[1 - o['side']][0]
    return dict(doi=[round(d[0], 2) for d in doi], n=[d[1] for d in doi], lech=round(lech, 2), co=lech >= NGUONG_MAY - 1e-9)


def gan(rows):
    """Ghi trường an_may vào hồ sơ dòng chấp bàn (trận từ 26/12). Không đụng trường nào khác."""
    for o in rows:
        o.pop('an_may', None)
        ngay = _ngay(o)
        if ngay and ngay >= NGAY and (a := an_may(o)):
            o['an_may'] = a
    return rows


def tin(o, cua):
    """Dòng tin báo cho kèo chấp bàn tier B trở lên có cờ; kèo khác trả None (chỉ ghi hồ sơ)."""
    a = o.get('an_may') or {}
    if o.get('t') not in AB or not a.get('co'):
        return None
    chon, kia = a['doi'][o['side']], a['doi'][1 - o['side']]
    return (f"CỜ ĂN MAY (ĐANG THỬ, không đổi tier) {o['tab']}{o['row']} {o['time']} {o['lab'][:38]} {cua} • tier {o['t']}: "
            f"đội được chọn {_so(chon)} bàn/trận so với mức sút trúng đích, đối thủ {_so(kia)}, lệch {_so(a['lech'])}")


# ---------- kết quả ----------
_RR = {'Thắng': lambda x: x - 1, 'Thắng nửa': lambda x: (x - 1) / 2, 'Hoàn': lambda x: 0.0, 'Hòa': lambda x: 0.0,
       'Thua nửa': lambda x: -0.5, 'Thua': lambda x: -1.0}


def _rr_cua(hieu, odds):
    """RR 1R của một cửa khi hiệu so với mốc là hieu (bội số 0,25)."""
    nua = [max(-1, min(1, 2 * (hieu + d))) for d in ((-0.25, 0.25) if round(hieu * 4) % 2 else (0, 0))]
    return sum((odds - 1) / 2 if x > 0 else -0.5 if x < 0 else 0.0 for x in nua)


def _gia(o, side):
    return next((s.get('odds') for s in o.get('sides') or () if s.get('side') == side), None)


def that(az):
    """Số thật từ ô kết quả: bàn, góc từng đội, tổng thẻ quy đổi (luật Pinnacle). Thiếu phần nào thì không có khóa đó."""
    out = {}
    for ten, mau in (('ban', r'FT (\d+)–(\d+)'), ('goc', r'Góc FT (\d+)–(\d+)'), ('the', r'Quy đổi (\d+)–(\d+)')):
        if m := re.search(mau, az or ''):
            out[ten] = (int(m[1]), int(m[2]))
    return out


def _doc_ket_qua(tu, den, thu_muc):
    ds = []
    for f in sorted(Path(thu_muc or ROOT / 'results').glob('ket_qua_*.json')):
        d = json.loads(f.read_text(encoding='utf-8'))
        if isinstance(d, dict) and tu <= str(d.get('ngay')) <= den:
            ds += [o for o in d['keo'] if _du(o)]
    return ds


def _tong(ds):
    return (f"{sum(r > 0 for r in ds)}–{sum(r < 0 for r in ds)}, {sum(ds):+.2f}R".replace('.', ',') if ds else 'chưa có kèo')


# ---------- B2, B3 ----------
def _mua(ngay):
    return ngay.year if ngay.month >= 7 else ngay.year - 1


def tai_lich_su(giai, ngay, thu_muc):
    """Tải kết quả 6 mùa gần nhất của giải vào thư mục tạm; mùa cũ đã có thì dùng lại."""
    p = Path(thu_muc)
    p.mkdir(parents=True, exist_ok=True)
    for nam in range(_mua(ngay) - 5, _mua(ngay) + 1):
        ma = f'{nam % 100:02d}{(nam + 1) % 100:02d}'
        f = p / f'{ma}_{CSV[giai]}.csv'
        if nam == _mua(ngay) or not f.exists():
            req = urllib.request.Request(f'https://football-data.co.uk/mmz4281/{ma}/{CSV[giai]}.csv', headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=30) as r:
                f.write_bytes(r.read())


def doc_lich_su(giai, thu_muc):
    """[(ngày, nhà, khách, bàn nhà, bàn khách, góc nhà, góc khách, thẻ)] theo thứ tự ngày; bỏ trận thiếu số."""
    ds = []
    for f in sorted(Path(thu_muc).glob(f'*_{CSV[giai]}.csv')):
        for r in csv.DictReader(f.read_text(encoding='latin-1').splitlines()):
            r = {str(k).replace('ï»¿', ''): v for k, v in r.items()}
            try:
                ng = dt.datetime.strptime(r['Date'], '%d/%m/%Y' if len(r['Date']) > 8 else '%d/%m/%y').date()
                s = [int(float(r[k])) for k in ('FTHG', 'FTAG', 'HC', 'AC', 'HY', 'AY', 'HR', 'AR')]
            except (KeyError, TypeError, ValueError):
                continue
            ds.append((ng, r['HomeTeam'], r['AwayTeam'], *s[:4], s[4] + s[5] + 2 * (s[6] + s[7])))
    return sorted(ds, key=lambda x: x[0])


def _chu(ten):
    return {w for w in re.split(r'[^a-z0-9]+', _khong_dau(ten)) if len(w) >= 3}


def _khong_dau(s):
    import unicodedata
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')


def tim_tran(ls, ngay, lab, so):
    """Trận trong lịch sử khớp ngày (±1), tỉ số và số góc; nhiều trận khớp thì phải trùng chữ trong tên. Không chắc → None."""
    ung = [x for x in ls if abs((x[0] - ngay).days) <= 1 and x[3:5] == so.get('ban') and x[5:7] == so.get('goc')]
    if len(ung) > 1:
        nha, khach = (_chu(t.replace('(Nhà)', '').replace('(Khách)', '')) for t in lab.split(' – ', 1))
        ung = [x for x in ung if _chu(x[1]) & nha or _chu(x[2]) & khach]
    return ung[0] if len(ung) == 1 else None


def ky_vong_30(ls, tran):
    """Kỳ vọng góc, chênh góc, thẻ (không và có đối đầu) chỉ từ trận trước ngày đá; đội dưới 30 trận → None."""
    ng, nha, khach = tran[:3]
    truoc = [x for x in ls if x[0] < ng]
    cua = lambda t: [(x[5], x[6], x[7]) if x[1] == t else (x[6], x[5], x[7]) for x in truoc if t in x[1:3]][-N_DAI:]
    a, b, giai = cua(nha), cua(khach), truoc[-N_GIAI:]
    if min(len(a), len(b)) < N_DAI:
        return None
    tb = lambda ds: sum(ds) / len(ds)
    goc = (tb([x[0] + x[1] for x in a]) + tb([x[0] + x[1] for x in b])) / 2
    the = (tb([x[2] for x in a]) + tb([x[2] for x in b])) / 2
    chenh = tb([x[0] - x[1] for x in a]) - tb([x[0] - x[1] for x in b])
    g_goc, g_chenh, g_the = tb([x[5] + x[6] for x in giai]), tb([x[5] - x[6] for x in giai]), tb([x[7] for x in giai])
    dd = [x[7] for x in truoc if {x[1], x[2]} == {nha, khach} and (ng - x[0]).days <= 1826]
    lech_dd = sum(v - the for v in dd) / (len(dd) + 4)
    return dict(cor=g_goc + HS_GOC * (goc - g_goc), chc=g_chenh + HS_CHENH * chenh, card=g_the + HS_THE * (the - g_the),
                card_dd=g_the + HS_THE_DD * (the - g_the) + HS_DD * lech_dd, n_dd=len(dd))


def _dong_so(ten, may, moi, that_):
    n = len(that_)
    sai = lambda ds: sum(abs(x - y) for x, y in zip(ds, that_)) / n
    return f'| {ten} | {n} | {sai(may):.2f} | {sai(moi):.2f} |'.replace('.', ',')


def bao_cao_30(ds, thu_muc=None, tai=True):
    """B2, B3: sai số trung bình (góc hoặc thẻ mỗi trận) và RR 1R nếu chọn cửa theo từng con số, ở giá lúc chốt."""
    keo = [o for o in ds if o['tab'] in CSV and o['mk'] in ('cor', 'card', 'chc') and o.get('kv') and _ngay(o)]
    if not keo:
        return ['B2, B3 (góc, thẻ 30 trận): chưa có kèo nào được chấm']
    thu_muc = Path(thu_muc or Path(tempfile.gettempdir()) / 'phong_do_thu_csv')
    cot, rr, thieu, LS = collections.defaultdict(lambda: ([], [], [])), collections.defaultdict(lambda: ([], [])), 0, {}
    for giai in sorted({o['tab'] for o in keo}):
        try:
            if tai:
                tai_lich_su(giai, max(_ngay(o) for o in keo), thu_muc)
            LS[giai] = doc_lich_su(giai, thu_muc)
        except OSError as exc:
            LS[giai] = []
            print(f'B2, B3: chưa tải được lịch sử {giai} – {exc}', file=sys.stderr)
    for o in keo:
        so, kv = that(o.get('az')), o['kv']
        x = tim_tran(LS[o['tab']], _ngay(o), o['lab'], so)
        k = ky_vong_30(LS[o['tab']], x) if x else None
        thuc = {'cor': lambda: sum(so['goc']), 'chc': lambda: so['goc'][0] - so['goc'][1],
                'card': lambda: sum(so['the']) if 'the' in so else None}[o['mk']]() if k else None
        may = kv.get(o['mk']) if o['mk'] != 'chc' else kv['ch'] - kv['ca_'] if None not in (kv.get('ch'), kv.get('ca_')) else None
        if None in (thuc, may):
            thieu += 1
            continue
        for ten, khoa in BAN_THU[o['mk']]:
            for d, v in zip(cot[ten], (may, k[khoa], thuc)):
                d.append(v)
            for i, dk in enumerate((may, k[khoa])):
                hieu = dk + o['line'] if o['mk'] == 'chc' else dk - o['line']
                that_hieu = thuc + o['line'] if o['mk'] == 'chc' else thuc - o['line']
                side = 0 if hieu > 0 else 1
                if (g := _gia(o, side)):
                    rr[ten][i].append(_rr_cua(that_hieu if side == 0 else -that_hieu, g))
    dong = ['B2, B3: máy so với mẫu 30 trận (sai số trung bình mỗi trận, càng nhỏ càng tốt)',
            '| Con số | Trận | Máy | Bản thử |', '|---|---:|---:|---:|'] + [_dong_so(t, *v) for t, v in cot.items()]
    dong += [f'Chọn cửa theo {t}: máy {_tong(a)}; bản thử {_tong(b)}' for t, (a, b) in rr.items()]
    return dong + ([f'Chưa khớp hoặc thiếu số: {thieu} kèo (nguồn thường chậm 2–4 ngày)'] if thieu else [])


# ---------- B4 ----------
def doi_dau_troi(o):
    """Cửa của đội trội đối đầu cùng giải 5 năm (0 nhà, 1 khách) khi hiệu bàn co ≥ 0,6; không có → None."""
    ten = B4_GIAI.get(o.get('tab'))
    if not ten or o.get('mk') != 'hc' or len(o.get('identity') or ()) != 5:
        return None
    nha = str(o['identity'][3])
    ds = [x for x in o.get('h2h_matches') or () if not x.get('cu') and x.get('comp') in ten
          and None not in (x.get('hg'), x.get('ag'))]
    tong = sum((x['hg'] - x['ag']) * (1 if str(x['home_id']) == nha else -1) for x in ds) / (len(ds) + 4)
    return None if abs(tong) < B4_NGUONG else 0 if tong > 0 else 1


def bao_cao(tu=None, den=None, thu_muc=None, lich_su=None, tai=True, dai=True):
    tu, den = max(str(tu or NGAY), str(NGAY)), str(den or '9999')
    ds = _doc_ket_qua(tu, den, thu_muc)
    dau = f'PHONG ĐỘ + ĐỐI ĐẦU (ĐANG THỬ, vốn 1R mỗi kèo, từ {NGAY:%d/%m/%Y})'
    if not ds:
        return dau + ': chưa có kèo nào được chấm'
    hc = [(o, an_may(o), _RR[o['res']](o['odds'])) for o in ds if o['mk'] == 'hc' and o.get('res') in _RR]
    lay = lambda dk: [(o, r) for o, a, r in hc if dk(a)]
    dong = [dau, '| B1 chấp bàn | Số kèo | Thắng–thua, RR | Riêng A/B |', '|---|---:|---|---|']
    for ten, dk in (('Có cờ ăn may (lệch từ +0,6)', lambda a: a and a['co']),
                    ('Ở giữa', lambda a: a and not a['co'] and a['lech'] > -NGUONG_MAY + 1e-9),
                    ('Đội ít ăn may hơn (từ −0,6)', lambda a: a and a['lech'] <= -NGUONG_MAY + 1e-9),
                    ('Thiếu số sút', lambda a: a is None)):
        x = lay(dk)
        dong.append(f"| {ten} | {len(x)} | {_tong([r for _, r in x])} | {_tong([r for o, r in x if o.get('t') in AB])} |")
    n = len(lay(lambda a: a and a['co']))
    dong.append(f'ĐỦ {DU_KEO} KÈO DÍNH CỜ: báo Nam xét có hạ tier không' if n >= DU_KEO else f'Còn {DU_KEO - n} kèo dính cờ nữa thì báo Nam')
    for giai in B4_GIAI:
        rr = [_rr_cua((so['ban'][0] - so['ban'][1] + o['line']) * (1 if c == 0 else -1), g) for o in ds
              if o['tab'] == giai and (c := doi_dau_troi(o)) is not None and (g := _gia(o, c)) and 'ban' in (so := that(o.get('az')))]
        dong.append(f'B4 {giai}, chấp bàn theo đội trội đối đầu: {len(rr)} trận, {_tong(rr)}')
    return '\n'.join(dong + (bao_cao_30(ds, lich_su, tai) if dai else []))


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--tu')
    ap.add_argument('--den')
    ap.add_argument('--lich-su', help='thư mục CSV có sẵn, không tải')
    ap.add_argument('--bo-lich-su', action='store_true', help='bỏ phần B2, B3')
    a = ap.parse_args()
    print(bao_cao(a.tu, a.den, lich_su=a.lich_su, tai=not a.lich_su, dai=not a.bo_lich_su))
