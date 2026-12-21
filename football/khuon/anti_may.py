"""A1 mục 33(f) – PHẦN MÁY của gói Anti (Nam 11/12, mọi tab): số liệu lấy thẳng từ nguồn gốc bằng mã, không để Anti tìm tay.

1) GIÁ PINNACLE ĐỦ MỌI KÈO – một lần gọi toàn giải (guest.api.arcadia.pinnacle.com, không khóa):
   /leagues/{lid}/matchups (trận cha + trận con units 'Corners'/'Bookings' có parentId = trận cha) và
   /leagues/{lid}/markets/straight (mọi kèo đang mở, mốc chính isAlternate=false + mốc phụ).
   → gia (6 kèo phân tích: hc, tot, cor, h1, chc, card – mốc chính + mốc phụ) và keo_them (chấp/tài xỉu H1, chấp góc H1,
     chấp thẻ, 1X2 FT/H1/thẻ, tổng từng đội bàn/góc/thẻ) và pinnacle_mo (thị trường Pinnacle đang mở lúc chụp – cổng C33.11).
2) FOTMOB (bộ máy khuon/nap.py, cùng mẫu mục 1 với bộ máy): phong độ 15 trận mỗi đội (trận trước 17/12: 10) và toàn bộ đối đầu chính thức, mỗi trận
   đọc stats.Periods.All/FirstHalf (góc, vàng, đỏ, xG, sút, trúng đích) và tỷ số H1 (sự kiện HT); trọng tài 12 tháng; Elo; lịch.
   BXH tổng/sân nhà/sân khách từ bảng giải FotMob.
3) TỔNG HỢP (tong_hop): phong độ mẫu mục 1 / chỉ VĐQG / sân nhà-khách, đối đầu toàn bộ + 5 năm – tính lại từ chính các dòng của gói.

CLI: python3 khuon/anti_may.py <GIAI> <YYYY-MM-DD> [--tran 'Đội nhà,...'] [--ra tệp.json]  (in khung gói dựng sẵn)
"""
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from khuon.dinh_danh import cung_tran, doi_key  # noqa: E402

VN = dt.timezone(dt.timedelta(hours=7))
B = 'https://guest.api.arcadia.pinnacle.com/0.1'
LID = {'J1': 2157, 'PL': 1980, 'LL': 2196, 'BL': 1842, 'CL': 2627, 'EL': 2630}
THEM = ('hc_h1', 'tot_h1', 'chc_h1', 'card_hc', 'ml', 'ml_h1', 'card_ml',
        'tt_ban_nha', 'tt_ban_khach', 'tt_goc_nha', 'tt_goc_khach', 'tt_the_nha', 'tt_the_khach', 'btts')
TEN_THEM = {'hc_h1': 'Chấp bàn H1', 'tot_h1': 'Tài/Xỉu bàn H1', 'chc_h1': 'Chấp góc H1', 'card_hc': 'Chấp thẻ FT',
            'ml': '1X2 FT', 'ml_h1': '1X2 H1', 'card_ml': '1X2 thẻ FT', 'tt_ban_nha': 'Tổng bàn đội nhà',
            'tt_ban_khach': 'Tổng bàn đội khách', 'tt_goc_nha': 'Tổng góc đội nhà', 'tt_goc_khach': 'Tổng góc đội khách',
            'tt_the_nha': 'Tổng thẻ đội nhà', 'tt_the_khach': 'Tổng thẻ đội khách', 'btts': 'BTTS FT (hai đội ghi bàn)'}
# (đơn vị trận con, loại kèo, kỳ) → mã thị trường. Trận cha có units 'Regular'.
MAP = {('Regular', 'spread', 0): 'hc', ('Regular', 'total', 0): 'tot', ('Corners', 'total', 0): 'cor',
       ('Corners', 'total', 1): 'h1', ('Corners', 'spread', 0): 'chc', ('Bookings', 'total', 0): 'card',
       ('Regular', 'spread', 1): 'hc_h1', ('Regular', 'total', 1): 'tot_h1', ('Corners', 'spread', 1): 'chc_h1',
       ('Bookings', 'spread', 0): 'card_hc', ('Regular', 'moneyline', 0): 'ml', ('Regular', 'moneyline', 1): 'ml_h1',
       ('Bookings', 'moneyline', 0): 'card_ml'}
TT_DOI = {'Regular': 'ban', 'Corners': 'goc', 'Bookings': 'the'}
DUOI = {'hc': '', 'chc': ' góc', 'card_hc': ' thẻ', 'hc_h1': ' H1', 'chc_h1': ' góc H1'}
TAI = {'tot': '', 'cor': ' góc', 'h1': ' góc H1', 'card': ' thẻ', 'tot_h1': ' H1'}


def dec(a):
    return round(1 + a / 100, 3) if a > 0 else round(1 + 100 / abs(a), 3)


def so(x):
    return f'{x:+g}'.replace('.', ',') if x else '0'


def _get(url):
    from khuon.pinnacle_web import get
    code, body = get(url)
    if code != 200 or body is None:
        raise RuntimeError(f'Pinnacle Arcadia {url.rsplit("/0.1/", 1)[-1]}: HTTP {code}')
    return json.loads(body)


def pinnacle_giai(giai, *, matchups=None, markets=None, now=None):
    """Mọi trận cha của giải → {id, nha, khach, start, gia, keo_them, pinnacle_mo}. Một lần gọi mỗi endpoint cho cả giải."""
    M = matchups if matchups is not None else _get(f'{B}/leagues/{LID[giai]}/matchups')
    K = markets if markets is not None else _get(f'{B}/leagues/{LID[giai]}/markets/straight')
    now = now or dt.datetime.now(VN).isoformat(timespec='seconds')
    cha = {m['id']: m for m in M if m.get('type') == 'matchup' and not m.get('parentId') and not m.get('isLive')}
    don_vi = {m['id']: (m['parentId'], m.get('units') or 'Regular') for m in M
              if m.get('type') == 'matchup' and m.get('parentId') in cha and (m.get('units') in ('Corners', 'Bookings'))}
    don_vi.update({i: (i, 'Regular') for i in cha})
    out = {}
    for i, m in cha.items():
        p = {x['alignment']: x['name'] for x in m.get('participants', [])}
        out[i] = dict(id=i, nha=p.get('home'), khach=p.get('away'), start=m.get('startTime'), gia=[], keo_them=[], pinnacle_mo=[])
    for k in K:
        if k.get('matchupId') not in don_vi or k.get('status', 'open') != 'open':
            continue
        pid, unit = don_vi[k['matchupId']]
        t = out[pid]
        hn, an = t['nha'], t['khach']
        pr = {(x.get('designation') or x.get('participantId')): x for x in k.get('prices', [])}
        loai = 'phu' if k.get('isAlternate') else 'chinh'
        base = dict(ky='H1' if k.get('period') == 1 else 'FT', loai_moc=loai, nha_cai='Pinnacle', thoi_diem=now)
        if k['type'] == 'team_total':
            side = k.get('side')
            if side not in ('home', 'away') or not {'over', 'under'} <= pr.keys() or k.get('period') != 0:
                continue
            tt = f"tt_{TT_DOI[unit]}_{'nha' if side == 'home' else 'khach'}"
            pt = pr['over']['points']
            row = dict(base, tt=tt, moc=pt, cua1=f"Tài {so(pt).lstrip('+')}", gia1=dec(pr['over']['price']),
                       cua2=f"Xỉu {so(pt).lstrip('+')}", gia2=dec(pr['under']['price']))
        else:
            tt = MAP.get((unit, k['type'], k.get('period')))
            if not tt:
                continue
            if k['type'] == 'spread' and {'home', 'away'} <= pr.keys():
                pt = pr['home']['points']
                row = dict(base, tt=tt, moc=pt, cua1=f'{hn} {so(pt)}{DUOI[tt]}', gia1=dec(pr['home']['price']),
                           cua2=f'{an} {so(-pt)}{DUOI[tt]}', gia2=dec(pr['away']['price']))
            elif k['type'] == 'total' and {'over', 'under'} <= pr.keys():
                pt = pr['over']['points']
                row = dict(base, tt=tt, moc=pt, cua1=f"Tài {so(pt).lstrip('+')}{TAI[tt]}", gia1=dec(pr['over']['price']),
                           cua2=f"Xỉu {so(pt).lstrip('+')}{TAI[tt]}", gia2=dec(pr['under']['price']))
            elif k['type'] == 'moneyline' and {'home', 'away'} <= pr.keys():
                row = dict(base, tt=tt, moc=0, cua1=hn, gia1=dec(pr['home']['price']), cua2=an, gia2=dec(pr['away']['price']),
                           hoa=dec(pr['draw']['price']) if 'draw' in pr else None)
            else:
                continue
        if row['gia1'] <= 1 or row['gia2'] <= 1:
            continue
        (t['gia'] if tt in ('hc', 'tot', 'cor', 'h1', 'chc', 'card') else t['keo_them']).append(row)
        if loai == 'chinh' and tt not in t['pinnacle_mo']:
            t['pinnacle_mo'].append(tt)
    # A1 mục 39 (Nam 21/12): BTTS – trận đặc biệt 'Both Teams To Score?' gắn với trận cha (Có = Tài 0,5 trên biến 0/1)
    dac_biet = {m['id']: m for m in M if m.get('type') == 'special' and (m.get('parent') or {}).get('id') in out
                and (m.get('special') or {}).get('description') == 'Both Teams To Score?'}
    for k in K:
        m = dac_biet.get(k.get('matchupId'))
        if not m or k.get('status', 'open') != 'open' or k.get('type') != 'moneyline':
            continue
        ten = {x['id']: x.get('name') for x in m.get('participants', [])}
        gia = {ten.get(x.get('participantId')): x.get('price') for x in k.get('prices', [])}
        if gia.get('Yes') is None or gia.get('No') is None:
            continue
        t = out[m['parent']['id']]
        row = dict(ky='FT', loai_moc='chinh', nha_cai='Pinnacle', thoi_diem=now, tt='btts', moc=0.5,
                   cua1='BTTS Có', gia1=dec(gia['Yes']), cua2='BTTS Không', gia2=dec(gia['No']))
        if row['gia1'] > 1 and row['gia2'] > 1 and not any(g['tt'] == 'btts' for g in t['keo_them']):
            t['keo_them'].append(row)
            t['pinnacle_mo'].append('btts')
    for t in out.values():
        for f in ('gia', 'keo_them'):
            t[f].sort(key=lambda g: (g['tt'], g['loai_moc'] != 'chinh', g['moc']))
    return out


def tim_pinnacle(P, hn, an, kick):
    return next((t for t in P.values() if t['nha'] and cung_tran(hn, an, kick, t['nha'], t['khach'], t['start'])), None)


# ---------------- FotMob ----------------
def _stat(md, per, key):
    try:
        for grp in md['content']['stats']['Periods'][per]['stats']:
            for s in grp.get('stats', []):
                if s.get('key') == key and isinstance(s.get('stats'), list) and len(s['stats']) == 2 and None not in s['stats']:
                    return [float(x) if key == 'expected_goals' else int(x) for x in s['stats']]
    except (KeyError, TypeError, ValueError):
        return None
    return None


def chi_tiet_tran(mid):
    """Một trận FotMob → số [chủ nhà, khách]: h1, ft, góc H1/FT, vàng, đỏ, xG, sút, trúng đích."""
    from khuon import fotmob as FM
    md = FM.tran(str(mid), True, max_age=30 * 86400)
    teams = md['header']['teams']
    ev = ((md.get('content') or {}).get('matchFacts') or {}).get('events', {}).get('events', [])
    ht = next((e for e in ev if e.get('type') == 'Half' and e.get('halfStrShort') == 'HT'), None)
    info = ((md.get('content') or {}).get('matchFacts') or {}).get('infoBox') or {}
    the = [e for e in ev if e.get('type') == 'Card' and e.get('isHome') in (True, False)]

    def dem(loai):          # dự phòng khi stats không có thẻ: đếm sự kiện thẻ (mục 12: ai thuộc đội cũng tính)
        if not the:
            return None
        return [sum(1 for e in the if e['isHome'] is h and e.get('card') in loai) for h in (True, False)]
    return dict(nha=teams[0]['name'], khach=teams[1]['name'], nha_id=str(teams[0]['id']),
                utc=md['header']['status'].get('utcTime'), giai=md['general'].get('leagueName'),
                vong=md['general'].get('leagueRoundName'), san=(info.get('Stadium') or {}).get('name'),
                ft=[teams[0].get('score'), teams[1].get('score')],
                h1=[ht['homeScore'], ht['awayScore']] if ht else None,
                goc_ft=_stat(md, 'All', 'corners'), goc_h1=_stat(md, 'FirstHalf', 'corners'),
                vang=_stat(md, 'All', 'yellow_cards') or dem(('Yellow', 'YellowRed')),
                do=_stat(md, 'All', 'red_cards') or dem(('Red', 'YellowRed')),
                xg=_stat(md, 'All', 'expected_goals'), sut=_stat(md, 'All', 'total_shots'),
                trung_dich=_stat(md, 'All', 'ShotsOnTarget'))


def _vn(utc):
    return dt.datetime.fromisoformat(str(utc).replace('Z', '+00:00')).astimezone(VN).isoformat(timespec='minutes')


def _nhom(lg, acl=False):
    s = (lg or '').lower()
    if acl or 'afc' in s:
        return 'ACL'
    if 'europa' in s:
        return 'EL'
    if 'champions' in s:
        return 'C1'
    return 'VĐQG'


def _dao(x, nha):
    return None if x is None else (list(x) if nha else [x[1], x[0]])


def phong_do_doi(rows, thieu, ben):
    out = []
    for r in rows:
        try:
            c = chi_tiet_tran(r['mid'])
        except Exception as exc:  # noqa: BLE001 – ghi lý do, không đoán
            thieu.append(dict(muc=f'phong_do.{ben}', ly_do=f"FotMob trận {r.get('mid')} lỗi: {str(exc)[:120]}"))
            continue
        nha = not r.get('home') is False and r.get('home', True)
        row = dict(thoi_gian=_vn(c['utc']), giai=c['giai'] or r.get('lg'), nhom=_nhom(r.get('lg'), r.get('acl')),
                   san='Nhà' if nha else 'Khách', doi_thu=r.get('opp') or (c['khach'] if nha else c['nha']),
                   ma_tran=f"FM-{r['mid']}", nguon_so='FotMob stats.Periods (máy)')
        for f in ('h1', 'ft', 'goc_h1', 'goc_ft', 'vang', 'do', 'xg', 'sut', 'trung_dich'):
            row[f] = _dao(c[f], nha)
            if row[f] is None:
                thieu.append(dict(muc=f'phong_do.{ben}.{f}', ly_do=f"FotMob FM-{r['mid']} không có {f}"))
        out.append(row)
    out.sort(key=lambda x: x['thoi_gian'], reverse=True)
    return out


def h2h_toan_bo(mid, kick):
    """Toàn bộ đối đầu chính thức FotMob (content.h2h.matches) trước giờ đá, bỏ giao hữu – mục 31 đủ lịch sử, không chỉ mẫu 10."""
    from khuon import fotmob as FM
    md = FM.tran(str(mid), False, max_age=1800)
    out = []
    for x in ((md.get('content') or {}).get('h2h') or {}).get('matches') or []:
        lg = ((x.get('league') or {}).get('name') or '')
        t = (x.get('status') or {}).get('utcTime') or (x.get('time') or {}).get('utcTime')
        if not (x.get('finished') or (x.get('status') or {}).get('finished')) or 'friendl' in lg.lower() or not t or t >= kick:
            continue
        fid = str(x.get('matchUrl', '')).rsplit('#', 1)[-1]
        sc = str((x.get('status') or {}).get('scoreStr') or '')
        hg, ag = (int(v) for v in sc.replace(' ', '').split('-')) if sc.count('-') == 1 else (None, None)
        out.append(dict(kick=t, comp=lg, home=x['home']['name'], away=x['away']['name'], fid=fid if fid.isdigit() else None,
                        hg=hg, ag=ag))
    return out


def doi_dau(h2h, thieu):
    tran = []
    for h in h2h or []:
        row = dict(thoi_gian=_vn(h.get('kick') or h.get('date')), giai=h.get('comp'), chu_nha=h.get('home'),
                   khach=h.get('away'), ma_tran=f"FM-{h.get('fid')}" if h.get('fid') else None, ft=[h.get('hg'), h.get('ag')])
        if None in row['ft']:
            row['ft'] = None
        c = None
        if h.get('fid'):
            try:
                c = chi_tiet_tran(h['fid'])
            except Exception:  # noqa: BLE001
                c = None
        for f in ('h1', 'goc_h1', 'goc_ft', 'vang', 'do'):
            row[f] = (c or {}).get(f)
        if c and c.get('ft') and None not in c['ft']:
            row['ft'] = list(c['ft'])
        if c and c.get('san'):
            row['san'] = c['san']
        if row['h1'] is None and h.get('h1'):
            row['h1'] = list(h['h1'])
        for f in ('h1', 'goc_h1', 'goc_ft', 'vang'):
            if row[f] is None:
                thieu.append(dict(muc=f'doi_dau.tran.{f}', ly_do=f"{row['thoi_gian'][:10]} {row['chu_nha']}–{row['khach']}: FotMob không có {f}"))
        tran.append(row)
    tran.sort(key=lambda x: x['thoi_gian'], reverse=True)
    co_goc = sum(1 for r in tran if r['goc_ft'])
    return dict(tran=tran, do_phu=f'{len(tran)} trận chính thức (FotMob), {co_goc}/{len(tran)} có góc FT, '
                                  f"{sum(1 for r in tran if r['goc_h1'])}/{len(tran)} có góc H1")


def bxh_san(giai, team_id):
    """Thứ hạng + thành tích tổng / sân nhà / sân khách từ bảng giải FotMob."""
    from khuon import fotmob as FM
    from khuon.giai import GIAI
    try:
        lg = FM.giai(GIAI[giai]['fotmob'])
    except Exception:  # noqa: BLE001
        return {}
    out = {}
    for tb in lg.get('table') or []:
        data = tb.get('data') or {}
        tables = [data.get('table')] if data.get('table') else [x.get('table') for x in data.get('tables') or []]
        for t in tables:
            for k, ten in (('all', 'tong'), ('home', 'san_nha'), ('away', 'san_khach')):
                for r in (t or {}).get(k) or []:
                    if str(r.get('id')) == str(team_id):
                        out[ten] = (f"#{r.get('idx')} ({r.get('played')}tr: {r.get('wins')}T-{r.get('draws')}H-{r.get('losses')}B, "
                                    f"{r.get('scoresStr')}, {r.get('pts')}đ)")
    return out


def _tb(xs):
    xs = [x for x in xs if x is not None]
    return round(sum(xs) / len(xs), 2) if xs else None


def _tong_mot(rows):
    n = len(rows)
    if not n:
        return None
    ft = [r['ft'] for r in rows if r.get('ft')]
    w = sum(1 for a, b in ft if a > b)
    d = sum(1 for a, b in ft if a == b)
    h1 = [r['h1'] for r in rows if r.get('h1')]
    gc = [r['goc_ft'] for r in rows if r.get('goc_ft')]
    g1 = [r['goc_h1'] for r in rows if r.get('goc_h1')]
    v = [r['vang'] for r in rows if r.get('vang')]
    return dict(so_tran=n, t_h_b=f'{w}-{d}-{len(ft) - w - d}', ban=f"{sum(a for a, _ in ft)}-{sum(b for _, b in ft)}",
                ban_tb=[_tb([a for a, _ in ft]), _tb([b for _, b in ft])],
                h1=f"{sum(a for a, _ in h1)}-{sum(b for _, b in h1)}" if h1 else None,
                xg_tb=[_tb([r['xg'][0] for r in rows if r.get('xg')]), _tb([r['xg'][1] for r in rows if r.get('xg')])],
                sut_tb=_tb([r['sut'][0] for r in rows if r.get('sut')]),
                trung_dich_tb=_tb([r['trung_dich'][0] for r in rows if r.get('trung_dich')]),
                goc_tb=[_tb([a for a, _ in gc]), _tb([b for _, b in gc]), _tb([a + b for a, b in gc])],
                goc_h1_tb=_tb([a + b for a, b in g1]),
                vang_tb=[_tb([a for a, _ in v]), _tb([b for _, b in v]), _tb([a + b for a, b in v])])


def tong_hop(m):
    """Tổng hợp tính lại từ chính các dòng của gói (không nhập tay)."""
    out = {}
    pd = m.get('phong_do') or {}
    for b, san in (('nha', 'Nhà'), ('khach', 'Khách')):
        rows = [r for r in pd.get(b) or [] if isinstance(r, dict)]
        out[b] = dict(muoi_tran=_tong_mot(rows), chi_vdqg=_tong_mot([r for r in rows if r.get('nhom') == 'VĐQG']),
                      cung_san=_tong_mot([r for r in rows if r.get('san') == san]))
    dd = [r for r in (m.get('doi_dau') or {}).get('tran') or [] if isinstance(r, dict) and r.get('ft')]
    gio = m.get('gio_da')
    try:
        moc = dt.datetime.fromisoformat(gio) - dt.timedelta(days=5 * 365 + 1)
    except (TypeError, ValueError):
        moc = None

    def h2h(rows):
        if not rows:
            return None
        nha = doi_key(m.get('nha') or '')
        thang = sum(1 for r in rows if (r['ft'][0] > r['ft'][1]) == (doi_key(r['chu_nha']) == nha) and r['ft'][0] != r['ft'][1])
        hoa = sum(1 for r in rows if r['ft'][0] == r['ft'][1])
        gc = [sum(r['goc_ft']) for r in rows if r.get('goc_ft')]
        g1 = [sum(r['goc_h1']) for r in rows if r.get('goc_h1')]
        the = [r['vang'][0] + r['vang'][1] + 2 * sum(r.get('do') or [0, 0]) for r in rows if r.get('vang')]
        return dict(so_tran=len(rows), doi_nha_t_h_b=f'{thang}-{hoa}-{len(rows) - thang - hoa}',
                    cung_chu_nha=sum(1 for r in rows if doi_key(r['chu_nha']) == nha),
                    ban_tb=_tb([sum(r['ft']) for r in rows]), goc_ft_tb=_tb(gc), co_goc_ft=len(gc), goc_h1_tb=_tb(g1),
                    co_goc_h1=len(g1), the_quy_doi_tb=_tb(the), co_the=len(the))
    out['doi_dau'] = dict(toan_bo=h2h(dd), nam_nam=h2h([r for r in dd if moc and dt.datetime.fromisoformat(r['thoi_gian']) >= moc]))
    return out


def dung_khung(giai, ngay, tran=None, *, pinnacle=None, now=None):
    """Khung gói anti-1 dựng sẵn từ máy: định danh, Elo, lịch, trọng tài (số), BXH tổng/nhà/khách, phong độ, đối đầu,
    giá Pinnacle đủ kèo, tổng hợp. Anti chỉ bổ sung phần web (lực lượng, XI dự kiến nhiều nguồn, BXH chữ, mục tiêu, tổ VAR…)."""
    from khuon import nap
    now = now or dt.datetime.now(VN).isoformat(timespec='seconds')
    R = nap.nap_ngay(giai, ngay, [x.strip() for x in tran.split(',')] if tran else None)
    try:
        P = pinnacle if pinnacle is not None else pinnacle_giai(giai, now=now)
        loi_pin = None
    except Exception as exc:  # noqa: BLE001
        P, loi_pin = {}, str(exc)[:200]
    out = []
    for r in R:
        thieu = []
        kick = r['kick']
        m = dict(nha=r['hn'], khach=r['an'], gio_da=_vn(kick), ma_fotmob=r['mid'], vong=None, san=None)
        try:
            c = None
            from khuon import fotmob as FM
            md = FM.tran(str(r['mid']), False, max_age=1800)
            m['vong'] = md['general'].get('leagueRoundName')
            m['san'] = ((md['content']['matchFacts'].get('infoBox') or {}).get('Stadium') or {}).get('name')
            lu = md['content'].get('lineup') or {}
            m['xi_fotmob'] = {b: dict(so_do=(lu.get(s) or {}).get('formation'), xi=[q.get('name') for q in (lu.get(s) or {}).get('starters') or []],
                                      vang=[dict(ten=q.get('name'), loai=(q.get('unavailability') or {}).get('type'),
                                                 tro_lai=(q.get('unavailability') or {}).get('expectedReturn'))
                                            for q in (lu.get(s) or {}).get('unavailable') or []],
                                      loai=lu.get('lineupType'))
                              for b, s in (('nha', 'homeTeam'), ('khach', 'awayTeam'))}
        except Exception:  # noqa: BLE001
            c = None
        (eh, _), (ea, _) = r['elo']
        m['elo'] = dict(nha=eh, khach=ea)
        rf = r.get('ref') or {}
        m['trong_tai'] = dict(ten=rf.get('name'), mau_12_thang=dict(tran=rf.get('rm'), vang_tb=rf.get('ryc'), tb_giai=rf.get('ravg'),
                                                                     do=rf.get('red'), loi_tb=rf.get('fouls'))) if rf.get('name') else None
        bx = {}
        for b, tid, s in (('nha', r['th'], r['sched'][0]), ('khach', r['ta'], r['sched'][1])):
            bx[b] = dict(bxh_san=bxh_san(giai, tid), muc_tieu_may=s.get('goal'), hang_may=s.get('rank'))
        m['bxh_may'] = bx
        m['lich_may'] = [dict(nghi=round(s['rest'], 2) if s.get('rest') is not None else None, tran_ke=s.get('next'),
                              tran_ke_utc=s.get('next_utc')) for s in r['sched']]
        m['phong_do'] = dict(nha=phong_do_doi(r['H'], thieu, 'nha'), khach=phong_do_doi(r['A'], thieu, 'khach'))
        try:
            hh = h2h_toan_bo(r['mid'], kick) or r.get('h2h')
        except Exception:  # noqa: BLE001
            hh = r.get('h2h')
        m['doi_dau'] = doi_dau(hh, thieu)
        p = tim_pinnacle(P, r['hn'], r['an'], kick)
        if p:
            m['gia'], m['keo_them'], m['pinnacle_mo'] = p['gia'], p['keo_them'], p['pinnacle_mo']
            # Tên đội trong cửa theo FotMob (C33.7 so đội nhà): Pinnacle có thể gọi khác (vd 'Deportivo La Coruna')
            doi_ten = [(p['nha'], r['hn']), (p['khach'], r['an'])]
            for g in m['gia'] + m['keo_them']:
                for c in ('cua1', 'cua2'):
                    if isinstance(g, dict) and isinstance(g.get(c), str):
                        for cu, moi in doi_ten:
                            if cu and cu != moi and g[c].startswith(cu):
                                g[c] = moi + g[c][len(cu):]
        else:
            m['gia'], m['keo_them'], m['pinnacle_mo'] = [], [], []
            thieu.append(dict(muc='pinnacle_mo', ly_do=f'Pinnacle Arcadia chưa mở trận này lúc {now}' + (f' ({loi_pin})' if loi_pin else '')))
        m['tong_hop'] = tong_hop(m)
        m['thieu'] = thieu
        m['may_luc'] = now
        out.append(m)
    return out


def ap_may(goi, khung):
    """Sau khi Anti ghi: phần máy là chuẩn – thay giá Pinnacle, phong độ, đối đầu bằng số máy (ghi chú khi Anti ghi khác),
    giữ giá nhà cái khác Anti tìm, tính lại tong_hop. Trả danh sách lệch để báo."""
    lech = []
    for m in goi.get('tran') or []:
        k = next((x for x in khung if doi_key(x['nha']) == doi_key(m.get('nha', '')) and doi_key(x['khach']) == doi_key(m.get('khach', ''))), None)
        if not k:
            continue
        if k['gia']:
            khac = [g for g in m.get('gia') or [] if isinstance(g, dict) and 'pinnacle' not in str(g.get('nha_cai', '')).lower()]
            m['gia'] = k['gia'] + khac
            m['keo_them'] = k['keo_them'] + [g for g in m.get('keo_them') or [] if 'pinnacle' not in str(g.get('nha_cai', '')).lower()]
        m['pinnacle_mo'] = k['pinnacle_mo']
        for f in ('phong_do', 'doi_dau'):
            if k.get(f) and json.dumps(m.get(f), sort_keys=True, default=str) != json.dumps(k[f], sort_keys=True, default=str):
                lech.append(f"{m['nha']}–{m['khach']}: {f} của Anti khác FotMob – dùng số máy")
                m[f] = k[f]
        for f in ('ma_fotmob', 'bxh_may', 'lich_may', 'may_luc', 'xi_fotmob'):
            if k.get(f) is not None:
                m[f] = k[f]
        for b in ('nha', 'khach'):
            if isinstance((m.get('bxh') or {}).get(b), dict):
                san = (((k.get('bxh_may') or {}).get(b) or {}).get('bxh_san') or {}).get('san_nha' if b == 'nha' else 'san_khach')
                if san:
                    m['bxh'][b].setdefault('san', san)
        da = {(x.get('muc'), x.get('ly_do')) for x in m.get('thieu') or [] if isinstance(x, dict)}
        m['thieu'] = [x for x in m.get('thieu') or [] if not (isinstance(x, dict) and str(x.get('muc', '')).startswith(('gia.', 'phong_do', 'doi_dau'))
                                                         and _da_co(m, x['muc']))] + [x for x in k['thieu'] if (x['muc'], x['ly_do']) not in da]
        m['tong_hop'] = tong_hop(m)
    return lech


def _da_co(m, muc):
    """Mục 'thieu' của Anti về giá đã có mốc chính Pinnacle (máy lấy được) → bỏ lý do thiếu sai."""
    if muc.startswith('gia.'):
        tt = muc.split('.')[1]
        return any(g.get('tt') == tt and g.get('loai_moc') == 'chinh' for g in m.get('gia') or [])
    return False


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(prog='anti_may.py')
    ap.add_argument('giai'); ap.add_argument('ngay'); ap.add_argument('--tran'); ap.add_argument('--ra')
    x = ap.parse_args(argv)
    k = dung_khung(x.giai, x.ngay, x.tran)
    s = json.dumps(k, ensure_ascii=False, indent=1, default=str)
    if x.ra:
        Path(x.ra).write_text(s, encoding='utf-8')
        print(f'{len(k)} trận → {x.ra}')
    else:
        print(s)
    return 0


if __name__ == '__main__':
    sys.exit(main())
