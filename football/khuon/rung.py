"""KÈO RUNG GIỜ NGHỈ (A1 mục 45, Nam 22/12/2026, mọi tab): canh từng trận tới hết hiệp 1, lấy số liệu + giá live, tính kèo.
Chương trình thường, không gọi Codex/Anti nên canh không tốn token.

  python3 -B khuon/rung.py canh --ngay 2026-12-26 --tran 'PL:Arsenal,PL:Chelsea' [--phut 9]
      Bắt đầu khoảng phút 44. Hết --phut mà còn trận thì in 'CÒN CANH' → gọi lại đúng lệnh đó (trận xong không làm lại).
      Trận nào tính xong là in và thoát ngay để báo Nam trước khi đá lại.
  python3 -B khuon/rung.py cham --ngay 2026-12-26      chấm sổ kèo rung (lượt chấm 06:07, TRƯỚC khuon/ket_qua.py)
  python3 -B khuon/rung.py rr --tu 2026-12-21 --den 2026-12-27   RR tuần: nhóm kèo rung và RR cộng cả kèo rung
  python3 -B khuon/rung.py bao_cao                     cộng dồn mọi ngày

Nguồn: ESPN (tỉ số, góc, sút, thẻ, trạng thái nghỉ – cập nhật vài giây); FotMob bổ sung xG (chỉ để đọc).
Giá live Pinnacle công khai nằm sau bộ đệm tới 15 phút: chỉ nhận giá có thời điểm SAU khi hết hiệp 1 (giờ nghỉ giá gần như
đứng yên). Không có giá đủ mới → không đề xuất vào, chỉ báo mức giá phải đạt để Nam tự so với nhà cái."""
import argparse
import datetime as dt
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from khuon import espn, fotmob, nap_espn                               # noqa: E402
from khuon.anti_may import LID, _stat, dec                             # noqa: E402
from khuon.dinh_danh import cung_tran, doi_key                         # noqa: E402
from khuon.pinnacle_web import B                                       # noqa: E402
from rules import keo_rung as KR, khung_rung as KG, quant_b2 as QB2, r_de_xuat as RDX   # noqa: E402
from rules.cong_chan import ghi                                        # noqa: E402

VN = dt.timezone(dt.timedelta(hours=7))
CHO_GIA = 9 * 60        # giây chờ giá mới kể từ lúc thấy hết hiệp 1; quá thì báo mức giá phải đạt
CHO_GOC = 6 * 60        # đã có giá bàn mới mà bảng góc live còn giá cũ: chờ thêm tới mốc này rồi mới chốt
NHIP = 30               # giây giữa hai lần hỏi
XONG = ('ĐỦ GIÁ', 'CHỜ GIÁ', 'QUÁ GIỜ', 'THIẾU SỐ LIỆU')


def tep_so(ngay):
    return ROOT / 'results/rung' / f'{ngay}.json'


def doc(tep):
    return json.loads(tep.read_text(encoding='utf-8')) if tep.exists() else {}


def luu(ngay, mid, t):
    tep = tep_so(ngay)
    tep.parent.mkdir(parents=True, exist_ok=True)
    ghi(tep, {**doc(tep), mid: t})


# ---------- số liệu hiệp 1 ----------
def _cap(st, ten, k):
    v = [(st.get(x) or {}).get(k) for x in ten]
    return [int(float(x)) for x in v] if None not in v and '' not in v else None


def so_lieu_espn(d):
    """Tóm tắt trận đang đá: trạng thái (H1/NGHỈ/H2/XONG/CHƯA) và cặp [nhà, khách]."""
    c = d['header']['competitions'][0]
    ten = nap_espn.names(c)
    diem = {x['homeAway']: x.get('score') for x in c['competitors']}
    st = {t['team']['displayName']: {x['name']: x['displayValue'] for x in t.get('statistics', [])}
          for t in (d.get('boxscore') or {}).get('teams', [])}
    k, s = c['status'].get('period'), c['status']['type']
    nghi = s.get('name') == 'STATUS_HALFTIME' or 'half' in str(s.get('description')).lower() and 'time' in str(s.get('description')).lower()
    tt = ('XONG' if s.get('completed') else 'CHƯA' if s.get('state') == 'pre' else 'NGHỈ' if nghi else 'H1' if k == 1 else 'H2')
    vang, do = _cap(st, ten, 'yellowCards'), _cap(st, ten, 'redCards')
    return dict(tt=tt, phut=c['status'].get('displayClock'), ten=list(ten),
                ban=[int(diem['home']), int(diem['away'])] if None not in (diem.get('home'), diem.get('away')) else None,
                goc=_cap(st, ten, 'wonCorners'), sut=_cap(st, ten, 'totalShots'), trung=_cap(st, ten, 'shotsOnTarget'),
                vang=vang, do=do, the=sum(vang) + 2 * sum(do) if vang and do else None)


def xg_fotmob(mid, ban):
    """xG hiệp 1 để đọc; trang công khai có thể cũ tới 10 phút nên chỉ nhận khi tỉ số khớp."""
    try:
        d = fotmob.trang_cong_khai(f'/match/{mid}')
        if [t.get('score') for t in d['header']['teams']] == ban:
            return _stat(d, 'FirstHalf', 'expected_goals')
    except (RuntimeError, KeyError, TypeError):
        pass
    return None


# ---------- giá live ----------
def _arcadia(duong):
    """→ (dữ liệu, thời điểm dữ liệu). Thời điểm = lúc nhận trừ tuổi bản lưu (header Age)."""
    try:
        with urlopen(Request(f'{B}/{duong}', headers={'User-Agent': 'Mozilla/5.0'}), timeout=12) as r:
            return json.loads(r.read()), time.time() - int(r.headers.get('Age') or 0)
    except (OSError, ValueError):
        return None, 0


def tim_live(lid, nha, khach, kick):
    """Trận cha trên Pinnacle và các bảng live của nó: {id: 'Regular'|'Corners'|'Bookings'|'btts'}."""
    M, _ = _arcadia(f'leagues/{lid}/matchups')
    cha = None
    for m in M or ():
        p = {x['alignment']: x['name'] for x in (m.get('parent') or m).get('participants', []) if x.get('alignment')}
        if m.get('type') == 'matchup' and p.get('home') and cung_tran(nha, khach, kick, p['home'], p['away'], m['startTime']):
            cha = m.get('parentId') or m['id']
            break
    if not cha:
        return None
    return dict(cha=cha, lid=lid, bang=bang_live(_arcadia(f'matchups/{cha}/related')[0] or ()))


def bang_live(M):
    live = {str(m['id']): m.get('units') or 'Regular' for m in M if m.get('type') == 'matchup' and m.get('isLive')}
    co = {}
    for m in M:
        if (m.get('special') or {}).get('description') == 'Both Teams To Score?' and str(m.get('parentId')) in live:
            live[str(m['id'])] = 'btts'
            co[str(m['id'])] = next((x['id'] for x in m['participants'] if x['name'] == 'Yes'), None)
    return dict(live=live, co=co)


def doc_gia(K, bang):
    """Bảng kèo Pinnacle → {mã: [mốc, giá cửa 0, giá cửa 1]}, mỗi loại lấy mốc có hai giá cân nhau nhất.
    Chỉ bảng LIVE: bảng trước trận vẫn còn trong kết quả sau giờ đá nhưng là giá cũ."""
    ra = {}
    for k in K or ():
        dv = bang['live'].get(str(k.get('matchupId')))
        if not dv or k.get('period') != 0 or k.get('status') not in ('open', None):
            continue
        pr = {x.get('designation'): x for x in k['prices']}
        loai = k['type']
        if dv == 'btts' and loai == 'moneyline':
            co = bang['co'].get(str(k['matchupId']))
            gia = sorted(k['prices'], key=lambda x: x.get('participantId') != co)
            mk, g = 'btts', [.5, *(dec(x['price']) for x in gia)] if len(gia) == 2 and gia[0].get('participantId') == co else None
        elif loai == 'spread' and {'home', 'away'} <= pr.keys():
            mk = {'Regular': 'hc', 'Corners': 'chc'}.get(dv)
            g = [pr['home']['points'], dec(pr['home']['price']), dec(pr['away']['price'])]
        elif loai in ('total', 'team_total') and {'over', 'under'} <= pr.keys():
            mk = ({'Regular': 'tot', 'Corners': 'cor', 'Bookings': 'card'}.get(dv) if loai == 'total'
                  else {'home': 'tgn', 'away': 'tgk'}.get(k.get('side')) if dv == 'Corners' else None)
            g = [pr['over']['points'], dec(pr['over']['price']), dec(pr['under']['price'])]
        else:
            continue
        if mk and g and (mk not in ra or abs(g[1] - g[2]) < abs(ra[mk][1] - ra[mk][2])):
            ra[mk] = g
    return ra


def gia_live(p, sau):
    """Hỏi các bảng giá khác nhau của cùng trận (mỗi bảng có bản lưu riêng), giữ bản chụp SAU thời điểm sau (giây UTC).
    Một loại kèo có ở nhiều bảng thì dùng bản mới nhất. → ({mã: giá}, thời điểm cũ nhất đang dùng)."""
    con = [i for i, dv in p['bang']['live'].items() if dv in ('Regular', 'Corners', 'Bookings')]
    duong = [f"matchups/{p['cha']}/markets/related/straight", f"leagues/{p['lid']}/markets/straight", 'sports/29/markets/live/straight',
             *(f'matchups/{i}/markets/{x}straight' for i in con for x in ('', 'related/'))]
    with ThreadPoolExecutor(6) as ex:
        ban = sorted((r for r in ex.map(_arcadia, duong) if r[1] >= sau), key=lambda r: r[1])
    ra, luc = {}, {}
    for K, t in ban:
        for mk, g in doc_gia(K, p['bang']).items():
            ra[mk], luc[mk] = g, t
    return ra, min(luc.values(), default=None)


# ---------- một trận ----------
def tran_cua_ngay(ngay, chon=None, engine=None):
    """Các trận trong hồ sơ ngày: {mid: {tab, nha, khach, kick, keo: {mã: dòng}}}."""
    d = dt.date.fromisoformat(ngay)
    keo = engine if engine is not None else doc(ROOT / f'results/engine_{d:%d-%m}.json') or []   # chưa phân tích ngày này → rỗng
    ra = {}
    for b in keo:
        if not b.get('kick'):
            continue
        nha, khach = b['lab'].replace(' (Nhà)', '').replace(' (Khách)', '').split(' – ')
        t = ra.setdefault(str(b['identity'][1]), dict(tab=b['tab'], nha=nha, khach=khach, kick=b['kick'], keo={}))
        t['keo'][b['mk']] = b
    if chon:
        muon = {(x.split(':', 1)[0], doi_key(x.split(':', 1)[1])) for x in chon.split(',')}
        thieu = muon - {(t['tab'], doi_key(t['nha'])) for t in ra.values()}
        if thieu:
            print('KHÔNG CÓ TRONG HỒ SƠ NGÀY (chưa phân tích hoặc sai tên):', ', '.join(f'{a}:{b}' for a, b in sorted(thieu)))
        ra = {i: t for i, t in ra.items() if (t['tab'], doi_key(t['nha'])) in muon}
    return ra


def tinh(t, h1, gia, ky=None):
    """Bản ghi sổ của một trận từ số liệu hiệp 1 và giá live đủ mới (gia rỗng → chỉ có mức giá phải đạt)."""
    ten = [t['nha'], t['khach']]
    h2 = KR.hiep_2(ky or KR.truoc_tran(t['keo']), h1) if h1.get('ban') else None
    ra = dict(tab=t['tab'], nha=t['nha'], khach=t['khach'], kick=t['kick'], h1=h1, h2=h2, gia=gia)
    if not h2:
        return dict(ra, trang_thai='THIẾU SỐ LIỆU', keo=[], goc=[])
    goc = []
    for b in t['keo'].values():
        if b.get('t') in ('A', 'B') and (k := KR.keo_goc(b, h2, h1)):
            from rules.doi_tier import cua
            goc.append(dict(mk=b['mk'], line=b['line'], side=b['side'], cua=cua(b), odds=b['odds'], t=b['t'], tt=k[0], p=k[1]))
    return dict(ra, trang_thai='ĐỦ GIÁ' if gia else 'CHỜ GIÁ', goc=goc, keo=KR.cham(gia, h2, h1, ten),
                cho_gia=[] if gia else KR.cho_gia(h2, h1, ten))


def _quan_he(x, goc):
    for g in goc:
        if g['mk'] == x['mk']:
            return ' • ngược kèo trước trận (gỡ)' if g['side'] != x['side'] else ' • cùng cửa kèo trước trận (vào thêm)'
    return ''


def _gia(x):
    return f'{x:.2f}'.replace('.', ',')


def _r_dx(x):
    return '' if x.get('r') is None else f", R đề xuất {RDX.chu(x['r'])}"   # mục 46


def tin(t):
    """Phần tin báo Nam của một trận."""
    h, cap = t['h1'], lambda v: f'{v[0]}–{v[1]}' if v else 'chưa có'
    ra = [f"{t['nha']} {cap(h.get('ban'))} {t['khach']} (hết hiệp 1)"]
    if t['trang_thai'] in ('QUÁ GIỜ', 'THIẾU SỐ LIỆU'):
        return ra + ['Không có kèo: ' + ('hiệp 2 đã đá trước khi tính xong' if t['trang_thai'] == 'QUÁ GIỜ' else 'thiếu số liệu trước trận hoặc hiệp 1')]
    xg = f" • xG {'–'.join(_gia(x) for x in h['xg'])}" if h.get('xg') else ''
    ra.append(f"Góc {cap(h.get('goc'))} • sút {cap(h.get('sut'))}, trúng {cap(h.get('trung'))}{xg} • thẻ vàng {cap(h.get('vang'))}"
              + (f" • THẺ ĐỎ {cap(h['do'])}" if sum(h.get('do') or [0]) else ''))
    if t['trang_thai'] == 'CHỜ GIÁ':
        ra.append('Chưa có giá live mới, KHÔNG đề xuất vào. Tier tùy giá nhà cái đang trả:')
        ra += [f"  • {x['cua']}: tier B từ {_gia(x['san'])}" + (f", tier A từ {_gia(x['san_a'])}" if x['san_a'] else '') + f", quá {_gia(x['tran'])} thì bỏ" for x in t['cho_gia']] or ['  • không có cửa nào']
    else:
        for x in (x for x in t['keo'] if x['vao']):
            ra.append(f"VÀO ĐƯỢC, TIER {x['t']}: {x['cua']} @{_gia(x['odds'])}{_r_dx(x)}, dưới {_gia(x['san'])} thì bỏ • máy {KR.phan_tram(x['pm'])}, "
                      f"giá {KR.phan_tram(x['pf'])}, EV {KR.so(round(100 * x['ev'], 1), True)}%{_quan_he(x, t['goc'])}")
        if not any(x['vao'] for x in t['keo']):
            x = t['keo'][0] if t['keo'] else None
            ra.append('BỎ, không kèo nào đủ lời' + (f": tốt nhất {x['cua']} @{_gia(x['odds'])}, EV {KR.so(round(100 * x['ev'], 1), True)}%, tier {x['t']} ({x['ly_do']})" if x else ''))
    if t.get('thieu_goc') and t['gia']:
        ra.append('Chưa có giá góc live mới nên chưa xét kèo góc')
    for g in t['goc']:
        ra.append(f"Kèo trước trận {g['cua']} ({g['t']}): {g['tt']}" + (f", còn khoảng {KR.phan_tram(g['p'])}" if g['p'] is not None else ''))
    return ra


# ---------- canh ----------
def canh(ngay, chon, phut, engine=None, slug=None, lid=None):
    han = time.time() + phut * 60
    tran = {i: t for i, t in tran_cua_ngay(ngay, chon, engine).items() if doc(tep_so(ngay)).get(i, {}).get('trang_thai') not in XONG}
    for t in tran.values():
        g = slug or espn.SLUG[t['tab']]
        d, url = nap_espn.tim_tran(g, t['nha'], t['khach'], t['kick'])
        t.update(slug=g, eid=url.rsplit('=', 1)[1] if url else None,
                 pin=tim_live(lid or LID[t['tab']], t['nha'], t['khach'], t['kick']))
        if not t['eid']:
            print(f"KHÔNG TÌM THẤY TRÊN ESPN: {t['nha']} – {t['khach']}, không canh được")
    tran = {i: t for i, t in tran.items() if t['eid']}
    xong = []
    while tran and not xong and time.time() < han:
        for i, t in list(tran.items()):
            try:
                h1 = so_lieu_espn(espn.tran(t['slug'], t['eid'], da_xong=False, max_age=5))
            except (RuntimeError, KeyError, TypeError, ValueError):
                continue
            cu = doc(tep_so(ngay)).get(i, {})
            if h1['tt'] in ('H2', 'XONG'):
                r = dict(tab=t['tab'], nha=t['nha'], khach=t['khach'], kick=t['kick'], h1=cu.get('h1') or {}, keo=[], goc=[], trang_thai='QUÁ GIỜ')
            elif h1['tt'] != 'NGHỈ':
                continue
            else:
                nghi = cu.get('nghi') or time.time()
                h1['xg'] = (cu.get('h1') or {}).get('xg') or xg_fotmob(i, h1['ban'])
                if t['pin'] and not t['pin']['bang']['live']:
                    t['pin']['bang'] = bang_live(_arcadia(f"matchups/{t['pin']['cha']}/related")[0] or ())
                gia, luc = gia_live(t['pin'], nghi) if t['pin'] else ({}, None)
                r = dict(tinh(t, h1, gia), nghi=nghi, luc_gia=luc, luc_tinh=time.time())
                r['thieu_goc'] = bool(t['pin'] and 'Corners' in t['pin']['bang']['live'].values() and not {'cor', 'chc'} & gia.keys())
                cho = CHO_GIA if not gia else CHO_GOC if r['thieu_goc'] else 0
                if r['trang_thai'] != 'THIẾU SỐ LIỆU' and time.time() < nghi + cho:
                    luu(ngay, i, dict(r, trang_thai='ĐANG CHỜ GIÁ'))   # nhớ giờ nghỉ khi lệnh được gọi lại
                    continue
            luu(ngay, i, r)
            xong.append(r)
            del tran[i]
        if tran and not xong:
            time.sleep(NHIP)
    xong.sort(key=lambda r: -max((x['ev'] for x in r['keo'] if x['vao']), default=-1))
    for r in xong:
        print('\n'.join(tin(r)), end='\n\n')
        if r.get('nghi'):
            print(f"[đo] từ lúc thấy hết hiệp 1 tới lúc tính xong {r['luc_tinh'] - r['nghi']:.0f} giây"
                  + (f", giá chụp sau hết hiệp 1 {r['luc_gia'] - r['nghi']:.0f} giây" if r['luc_gia'] else ', chưa có giá mới'))
    if any(r['keo'] or r.get('cho_gia') for r in xong):
        print(KR.CANH_BAO)
    try:                                   # phần chạy thử, hỏng thì tin kèo rung chính vẫn nguyên
        if qb := QB2.tin_rung(xong):
            print('\n' + '\n'.join(qb))
    except (KeyError, TypeError, ValueError) as e:
        print(f'[đo] Quant B kèo rung lỗi: {e!r}')
    print('CÒN CANH: ' + ','.join(f"{t['tab']}:{t['nha']}" for t in tran.values()) if tran else 'HẾT TRẬN CANH')


# ---------- chấm ----------
def cham(ngay):
    from khuon.ket_qua import chu_thuc_te, so_do, so_lieu
    S = doc(tep_so(ngay))
    tran = tran_cua_ngay(ngay) if S else {}
    for i, t in S.items():
        if not t.get('keo') or i not in tran:
            continue
        b = next(iter(tran[i]['keo'].values()))
        r = so_lieu(i, (b['identity'][3], b['identity'][4], b['kick']), t['tab'], (t['nha'], t['khach']))
        if not r['ft']:
            print(f"{t['nha']} – {t['khach']}: chưa có kết quả")
            continue
        ft = t['ft'] = dict(ban=list(r['ft']), goc=r['stats'].get('cf_ca'), the=so_do('card', r, 0))
        t['thuc_te'] = chu_thuc_te(r)
        for x in t['keo']:
            x['kq'] = KR.ket_qua(x, t['h1'], ft)
            if x['vao']:
                ten = {1: 'thắng', .5: 'thắng nửa', 0: 'hòa', -.5: 'thua nửa', -1: 'thua', None: 'chờ số liệu'}[x['kq']]
                print(f"{t['nha']} – {t['khach']}: {x['cua']} (tier {x['t']}) @{_gia(x['odds'])} → {ten}")
    if S:
        ghi(tep_so(ngay), S)
    print('\n'.join(KR.bao_cao([S])) if S else f'Không có kèo rung ngày {ngay}')


def rr_ky(tu, den, thu_muc=None):
    """RR kèo rung một kỳ; kỳ có cả ngày trước và từ 24/12 thì hai bản RR riêng, không cộng (mục 46)."""
    return [d for x, y in RDX.tach_ky(tu, den) for d in _rr_mot_ban(str(x), str(y), thu_muc)]


def _rr_mot_ban(tu, den, thu_muc=None):
    """RR của một kỳ (tuần): kèo rung + kèo trước trận theo bản chốt lấy từ results/ket_qua_*.json của từng ngày."""
    from khuon.ket_qua import dong_rr, grp
    goc = Path(thu_muc or ROOT / 'results')
    trong = lambda ngay: tu <= str(ngay) <= den   # noqa: E731
    rung = [o for f in sorted((goc / 'rung').glob('*.json')) if trong(f.stem) for o in KG.keo_vao(doc(f))]
    truoc, co_ngay = {}, set()
    for f in sorted(goc.glob('ket_qua_*.json')):
        d = doc(f)
        if isinstance(d, dict) and trong(d.get('ngay')):
            co_ngay.add(d['ngay'])
            truoc.update({(d['ngay'], o['tab'], o['row']): o for o in d['keo']})
    thieu = {f.stem for f in (goc / 'rung').glob('*.json') if trong(f.stem)} - co_ngay
    dong = [f'RR KÈO RUNG {tu} → {den}'] + [f'  • {ten}: {dong_rr(grp(x))}' for ten, x in KG.nhom_rung(rung, truoc.values()).items()]
    if not rung:
        dong.append('  • không có kèo rung vào được')
    if thieu:
        dong.append('Thiếu hồ sơ chấm trước trận của ngày ' + ', '.join(sorted(thieu)) + ': dòng cộng chưa đủ')
    return dong


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('viec', choices=('canh', 'cham', 'bao_cao', 'rr'))
    ap.add_argument('--tu')
    ap.add_argument('--den')
    ap.add_argument('--ngay')
    ap.add_argument('--tran')
    ap.add_argument('--phut', type=float, default=9)
    a = ap.parse_args(argv)
    if a.viec == 'bao_cao':
        print('\n'.join(KR.bao_cao(KR.doc_so())))
    elif a.viec == 'rr':
        if not (a.tu and a.den):
            ap.error('thiếu --tu, --den')
        print('\n'.join(rr_ky(a.tu, a.den)))
    elif not a.ngay:
        ap.error('thiếu --ngay')
    elif a.viec == 'cham':
        cham(a.ngay)
    else:
        canh(a.ngay, a.tran, a.phut)


if __name__ == '__main__':
    main()
