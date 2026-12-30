"""QUANT B • CHẠY THỬ, SO GIÁ 18 NHÀ (Nam 30/12/2026 14:40–15:11 "Nếu thế thì phải lấy từ 6-10 nhà cái mới có thể đủ dữ liệu", "ok làm đi";
mọi tab, 10 loại kèo trừ thẻ, trận từ 31/12/2026 tới khi đủ 150 kèo, chậm nhất 30/06/2027 giờ VN) – chạy trên giấy.

Đây là phần chọn kèo Quant B hiện trong tin chốt T−20. KHÔNG đổi tier, R đề xuất, Ưu tiên, kèo chính, A1, 9 tab kèo; không gửi app.
Cách cũ (rules/quant_b2.py, ba nhà) giữ nguyên luật, ghi sổ ngầm, đếm tiếp để so hai cách. Luật khóa 30/12/2026, trước kèo đầu tiên:
  • Lấy giá: OddsPapi gói miễn phí (250 lượt/tháng, đặt lại 07:00 VN ngày 1), MỘT lượt mỗi trận trả về mọi nhà, chỉ gọi ở lượt chốt khi còn không quá
    75 phút tới giờ đá; bản đã lấy giữ ở kho chung, chạy lại thì đọc bản đó. Hết lượt thì bỏ trận, không tính, KHÔNG mua thêm.
  • Nhà quá 60 phút không đổi giá nào thì bỏ cả nhà đó ở trận đó (đêm 29/12 giá CMD368 đứng im 3–5 tiếng, sinh ra 7 kèo không có thật).
  • Giá hợp lý (đã bỏ tiền lời của nhà cái, đúng mốc đó, không tính nhà đang mua):
      1. chấp bàn, Tài/Xỉu bàn, cả trận và hiệp 1: hai số, trung vị của các nhà GOC (cần từ 3 nhà) và riêng Pinnacle; cả hai phải đồng ý.
      2. BTTS và các kèo góc: riêng Pinnacle, vì các nhà châu Á trong GOC ít khi mở loại này (30/232 trận cũ).
  • Vào ở nhà trả cao nhất trong 18 nhà, trừ bet365 (hai nguồn ghi khác nhau) và Pinnacle (đang làm mốc): lời dự kiến từ 2% theo mọi số ở trên,
    giá hợp lý 40–60%, nhà mua lệch không quá 5 điểm. Mỗi trận mỗi loại tối đa một kèo, 1R.
  • Xét như cách cũ: 150 kèo đã chấm đầu tiên gộp mọi loại, ĐÚNG MỘT LẦN, có lời thì trình bước tiếp theo, không thì dừng. Số phụ: giá vào so với
    giá hợp lý 1 phút trước giờ đá (lịch sử giá OddsPapi sau trận, không tốn lượt; hai số thì lấy số xấu hơn).
Đo trước khi khóa, 232 trận 24/11–27/12: 320 kèo, lãi 11,8% mỗi kèo (95% −1 … 25), giá vào hơn giá sát giờ 2,9%; cũng luật này với ba nhà: 77 kèo, −1,6%.
Khóa ở biến môi trường ODDSPAPI_KEY, không bao giờ in ra. Mọi lỗi ở đây không được làm hỏng lượt chốt hay lượt chấm.
Sổ: results/quant_b3.json (nối lúc chấm, kèo khóa từ bản chốt) → commit cùng hồ sơ ngày.
CLI: python3 -B rules/quant_b2.py cho-gia <ngày>   (ngay sau chot.py: gọi phần này trước, in khối để đưa vào tin)
     python3 -B rules/quant_b3.py                  (nối sổ, in tiến độ)
     python3 -B rules/quant_b3.py thu <GIAI> "<nhà>" "<khách>" <giờ UTC>   (soi thử một trận, tốn 1 lượt nếu chưa có bản lưu, không ghi sổ)
"""
import datetime as dt
import gzip
import json
import math
import os
import re
import statistics as st
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from khuon.dinh_danh import utc                                         # noqa: E402
from rules import bien_dong as BD                                       # noqa: E402
from rules import quant_b2 as QB2                                       # noqa: E402

TU, DEN, EV_MIN = '2026-12-31', '2027-06-30', 0.02
P_MIN, P_MAX, LECH_MAX, IT_NHA = 0.40, 0.60, 0.05, 3
DUNG_IM, SOM, DE_DANH, HAN_GIAY = 60, 75, 5, 100     # phút không đổi giá; phút sớm nhất trước giờ đá; lượt chừa lại; giây cho một lượt chốt
SO = ROOT / 'results' / 'quant_b3.json'
KHO = Path('/mnt/project-files/quant_b_18')          # danh mục kèo và bản giá đã lấy, dùng chung mọi máy
TEN = {'pinnacle': 'Pinnacle', 'sbobet': 'SBOBET', 'singbet': 'Singbet', 'cmd368': 'CMD368', 'sabasports': 'Sabasports', 'mansion88': 'Mansion88',
       'dafabet': 'Dafabet', 'stake': 'Stake', '1xbet': '1xBet', 'bet365': 'bet365', 'unibet': 'Unibet', 'betano': 'Betano', 'betsson': 'Betsson',
       'marathonbet': 'Marathonbet', 'draftkings': 'DraftKings', 'fonbet': 'Fonbet', 'betway': 'Betway', 'ladbrokes': 'Ladbrokes'}
GOC = BD.GOC
KHONG_MUA = ('bet365', 'pinnacle')
BO = {('ladbrokes', 'chc')}                          # chấp góc Ladbrokes là kèo ba cửa, không cùng loại
HAI_MOC = ('hc', 'tot', 'hc_h1', 'tot_h1')
LOAI = tuple(QB2.NHOM)
DANH_MUC = {('Asian Handicap', 'fulltime'): 'hc', ('Over Under Full Time', 'fulltime'): 'tot', ('Both Teams To Score', 'fulltime'): 'btts',
            ('Asian Handicap First Half', 'p1'): 'hc_h1', ('Over Under First Half', 'p1'): 'tot_h1', ('Corners - Over Under Full Time', 'fulltime'): 'cor',
            ('Corners - Over Under Team 1', 'fulltime'): 'tgn', ('Corners - Over Under Team 2', 'fulltime'): 'tgk', ('Corners - Handicap', 'fulltime'): 'chc',
            ('Corners - Over Under First Half', 'p1'): 'h1'}
DAU = 'Quant B, so giá 18 nhà, chọn trên giấy theo nhà trả cao nhất (vào lúc T−20, 1R mỗi kèo):'
TEN_SO = 'Sổ kèo 18 nhà tới nay'


# ---------- nguồn ----------
def con_luot(goi=BD.goi):
    x = goi('account')['subscriptions'][0]
    return int(x['request_limit']) - int(x['request_count'])


def _ghi(tep, du_lieu):
    tep.parent.mkdir(parents=True, exist_ok=True)
    tam = tep.with_name(f'{tep.name}.{os.getpid()}.tam')
    chu = json.dumps(du_lieu, ensure_ascii=False, separators=(',', ':')).encode()
    tam.write_bytes(gzip.compress(chu) if tep.suffix == '.gz' else chu)
    os.replace(tam, tep)


def ma_keo(goi=BD.goi, kho=KHO):
    """{mã kèo OddsPapi: [loại, mốc, [mã cửa 1, mã cửa 2]]} của mười loại; danh mục giữ ở kho chung."""
    f = kho / 'ma_keo.json'
    if not f.exists():
        _ghi(f, {str(m['marketId']): [DANH_MUC[m['marketName'], m['period']], .5 if m['marketName'] == 'Both Teams To Score' else float(m['handicap']), [str(o['outcomeId']) for o in m['outcomes']]]
                 for m in goi('markets') if m['sportId'] == 10 and not m['playerProp'] and (m['marketName'], m['period']) in DANH_MUC})
    return json.loads(f.read_text(encoding='utf-8'))


def doc(d, ma):
    """Bản giá một trận → {nhà cái: {'luc': lần đổi giá gần nhất, loại: {mốc: [giá cửa 1, giá cửa 2]}}}, chỉ giá đang mở đủ hai cửa. Mốc chấp ghi theo đội nhà."""
    ra = {}
    for nha, v in (d.get('bookmakerOdds') or {}).items():
        if v.get('suspended') or not v.get('bookmakerIsActive', True):
            continue
        b, luc = {}, []
        for i, m in (v.get('markets') or {}).items():
            if i not in ma or not m.get('marketActive', True):
                continue
            mk, moc, cua = ma[i]
            g = [((m['outcomes'].get(c) or {}).get('players') or {}).get('0') or {} for c in cua]
            luc += [x['changedAt'] for x in g if x.get('changedAt')]
            if len(g) == 2 and all(x.get('active') and (x.get('price') or 0) > 1 for x in g):
                b.setdefault(mk, {})[str(float(moc))] = [x['price'] for x in g]
        if b and luc:
            ra[nha] = dict(b, luc=max(luc, key=utc))
    return ra


def dung_im(gia, luc):
    """Các nhà quá DUNG_IM phút chưa đổi giá nào tính tới lúc lấy."""
    return [b for b in TEN if b in gia and (utc(luc) - utc(gia[b]['luc'])).total_seconds() > 60 * DUNG_IM]


# ---------- luật chọn ----------
def _q(g):
    return g[1] / (g[0] + g[1])


def hop_ly(gia, mk, moc, mua=None):
    """Các xác suất hợp lý cửa 1 phải cùng thỏa: [Pinnacle] hoặc [trung vị nhà gốc, Pinnacle]; thiếu một số thì None."""
    g = lambda b: gia.get(b, {}).get(mk, {}).get(moc) if b != mua else None
    if not g('pinnacle'):
        return None
    if mk not in HAI_MOC:
        return [_q(g('pinnacle'))]
    v = [_q(x) for b in GOC if (x := g(b))]
    return [st.median(v), _q(g('pinnacle'))] if len(v) >= IT_NHA else None


def chon(gia):
    """gia: {nhà: {loại: {mốc: [giá 1, giá 2]}}} đã bỏ nhà đứng im → mỗi loại tối đa một kèo, lời dự kiến cao nhất."""
    ra = []
    for mk in LOAI:
        tot = None
        for b in TEN:
            if b in KHONG_MUA or (b, mk) in BO:
                continue
            for moc, g in gia.get(b, {}).get(mk, {}).items():
                q = hop_ly(gia, mk, moc, b)
                if not q or any(not P_MIN <= x <= P_MAX or abs(_q(g) - x) > LECH_MAX for x in q):
                    continue
                for cua in (0, 1):
                    p = min(x if cua == 0 else 1 - x for x in q)
                    ev = g[cua] * p - 1
                    if ev >= EV_MIN and (tot is None or ev > tot['ev']):
                        tot = dict(mk=mk, side=cua, line=float(moc), odds=g[cua], nha=b, p=round(p, 5), pin=round(q[-1] if cua == 0 else 1 - q[-1], 5), ev=round(ev, 5))
        if tot:
            ra.append(dict(tot, nha=TEN[tot['nha']]))
    return sorted(ra, key=lambda k: -k['ev'])


# ---------- lượt chốt ----------
def trong_dot(o):
    return o.get('mk') == 'hc' and o.get('kick') and o.get('mid') and TU <= QB2.ngay_vn(o['kick']) <= DEN


def da_chot(o):
    return trong_dot(o) and ('truoc_chot' in o or (o.get('qb2') or {}).get('chot')) and utc(o['kick']) > dt.datetime.now(dt.timezone.utc)


def soi(giai, nha, khach, kick, goi=BD.goi, kho=KHO, lich=BD.lich, luc=None, con=None):
    """Lấy giá (đọc bản đã lưu nếu có) và chọn kèo một trận."""
    luc = luc or dt.datetime.now(dt.timezone.utc)
    fid = BD.tim(lich(giai), nha, khach, kick) or BD.tim(lich(giai, moi=True), nha, khach, kick)
    if not fid:
        raise RuntimeError('OddsPapi không có trận này')
    f = kho / 'anh' / QB2.ngay_vn(kick) / f'{fid}.json.gz'
    if f.exists():
        x = json.loads(gzip.decompress(f.read_bytes()))
    else:
        if (utc(kick) - luc).total_seconds() > 60 * SOM:
            raise RuntimeError('chưa tới giờ chốt')
        if (con if con is not None else con_luot(goi)) <= DE_DANH:
            raise RuntimeError('hết lượt miễn phí tháng này')
        ma, d = ma_keo(goi, kho), goi('odds', fixtureId=fid, oddsFormat='decimal')
        x = dict(giai=giai, nha=nha, khach=khach, kick=kick, luc=f'{dt.datetime.now(dt.timezone.utc):%Y-%m-%dT%H:%M:%SZ}', gia=doc(d, ma))
        _ghi(f, x)
    cu = dung_im(x['gia'], x['luc'])
    gia = {b: v for b, v in x['gia'].items() if b in TEN and b not in cu}
    if 'pinnacle' not in gia:
        raise RuntimeError('Pinnacle không có giá mới')
    return dict(fid=fid, luc=x['luc'], nha=[TEN[b] for b in TEN if b in gia], dung_im=[TEN[b] for b in cu], chon=chon(gia), xet={})


def chay(tep, soi=soi, con_luot=con_luot):
    """Ngay sau chot.py: soi các trận chưa đá đã chốt của hồ sơ ngày, ghi `qb3` vào dòng chấp bàn, trả về hồ sơ."""
    nap_ = lambda: json.loads(tep.read_text(encoding='utf-8'))
    ds = sorted((o for o in nap_() if da_chot(o) and 'chon' not in (o.get('qb3') or {})), key=lambda o: o['kick'])
    kq, con, het = {}, None, time.time() + HAN_GIAY
    for o in ds:
        try:
            if time.time() > het:
                raise RuntimeError('hết giờ, ưu tiên lượt chốt')
            con = con_luot() if con is None else con - 2                # một lượt lấy giá, có khi thêm một lượt lấy lịch
            kq[o['mid']] = soi(o['tab'], *o['lab'].replace(' (Khách)', '').split(' (Nhà) – '), o['kick'], con=con)
        except Exception as exc:
            kq[o['mid']] = dict(loi=str(exc)[:80] if isinstance(exc, RuntimeError) else type(exc).__name__, luc=f'{dt.datetime.now(dt.timezone.utc):%Y-%m-%dT%H:%M:%SZ}')
    hs = nap_()                                                         # đọc lại ngay trước khi ghi để không đè việc khác trên hồ sơ
    for o in hs:
        if o.get('mk') == 'hc' and o.get('mid') in kq:
            o['qb3'] = kq[o['mid']]
    if kq:
        tep.write_text(json.dumps(hs, ensure_ascii=False, default=str), encoding='utf-8')
    return hs


def muc_tin(keo, so=None):
    """Các dòng nối dưới khối QUANT B trong tin chốt T−20."""
    hc = sorted((o for o in keo if trong_dot(o)), key=lambda o: (utc(o['kick']), o['lab']))
    if not hc:
        return []
    ra, khong, hong, doi, im = [DAU], [], [], [], []
    for o in hc:
        tran, r = o['lab'].replace(' (Nhà)', '').replace(' (Khách)', ''), o.get('qb3')
        if not r:
            doi.append(tran)
        elif r.get('loi'):
            hong.append(f"{tran} ({r['loi']})")
        else:
            if r['chon']:
                ra.append(f"• {utc(o['kick']).astimezone(QB2.VN):%H:%M} {tran}: " + '; '.join(
                    f"{QB2.ten_keo(o['lab'], k)} @{QB2._gia(k['odds'])} {k['nha']} (giá hợp lý {QB2._gia(1 / k['p'])}, chỉ vào khi giá từ {QB2._gia(gia_min(k))})" for k in r['chon']))
            else:
                khong.append(f"{tran} ({len(r['nha'])} nhà)")
            if r['dung_im']:
                im.append(f"{tran}: {', '.join(r['dung_im'])}")
    if khong:
        ra.append('• Không nhà nào trả cao hơn đủ 2%: ' + ', '.join(khong) + '.')
    if im:
        ra.append('• Đã bỏ nhà để giá đứng im quá 60 phút: ' + '; '.join(im) + '.')
    if hong:
        ra.append('• Chưa lấy được giá, không vào, không tính: ' + ', '.join(hong) + '.')
    if doi:
        ra.append('• CHƯA SOI: ' + ', '.join(doi) + '. Chạy rules/quant_b2.py cho-gia để có kết quả.')
    return ra + [tien_do(so if so is not None else doc_so()['keo'])]


def gia_min(k):
    return math.ceil(round((1 + EV_MIN) / k['p'] * 100, 6)) / 100


def tien_do(so, luc=None):
    return QB2.tien_do(so, luc, ten=TEN_SO)


# ---------- sổ, chấm ----------
def doc_so():
    return json.loads(SO.read_text(encoding='utf-8')) if SO.exists() else dict(keo={})


def gia_dong(r, goi=BD.goi, kho=KHO):
    """Giá hợp lý của từng kèo ở 1 phút trước giờ đá, từ lịch sử giá sau trận (không tốn lượt); hai số thì lấy số xấu hơn cho mình."""
    ma, moc_, luc = ma_keo(goi, kho), {}, utc(r['kick']) - dt.timedelta(minutes=1)
    nha = GOC if any(k['mk'] in HAI_MOC for k in r['chon']) else GOC[:1]
    for i in range(0, len(nha), 3):
        for b, v in (goi('historical-odds', fixtureId=r['fid'], bookmakers=','.join(nha[i:i + 3])).get('bookmakers') or {}).items():
            for m, z in v['markets'].items():
                if m not in ma or not any(k['mk'] == ma[m][0] and k['line'] == ma[m][1] for k in r['chon']):
                    continue
                g = []
                for c in ma[m][2]:
                    ls = [p for p in ((z['outcomes'].get(c) or {}).get('players') or {}).get('0') or [] if utc(p['createdAt']) <= luc]
                    p = max(ls, key=lambda p: utc(p['createdAt'])) if ls else {}
                    g.append(p.get('price') if p.get('active') else None)
                if len(g) == 2 and all(g):
                    moc_.setdefault(b, {}).setdefault(ma[m][0], {})[str(float(ma[m][1]))] = g
    ma_nha = {v: k for k, v in TEN.items()}
    ra = []
    for k in r['chon']:
        q = hop_ly(moc_, k['mk'], str(k['line']), ma_nha[k['nha']])
        ra.append(round(min(x if k['side'] == 0 else 1 - x for x in q), 5) if q else None)
    return ra


def noi(so, dong, gia_dong=gia_dong, han=90):
    """Nối dòng chấp bàn đã chấm vào sổ. Kèo đã có thì khóa, chỉ điền kết quả và giá sát giờ còn thiếu (tối đa `han` giây, còn lại để lần chấm sau)."""
    het = time.time() + han
    for o in dong:
        q = o.get('qb3')
        if not trong_dot(o) or not q or q.get('loi') or utc(q['luc']) >= utc(o['kick']):
            continue
        r = so.setdefault(o['mid'], dict(tab=o['tab'], lab=o['lab'], kick=o['kick'], **{k: q[k] for k in ('fid', 'luc', 'nha', 'dung_im', 'chon', 'xet')}))
        for k in r['chon']:
            if 'rr' not in k and (c := QB2.cham(k, o.get('az'))):
                k['kq'], k['rr'] = c[0], round(c[1], 4)
        if 'az' not in r and re.search(r'FT \d', o.get('az') or ''):
            r['az'] = o['az']
        if 'az' in r and any('dong' not in k for k in r['chon']) and time.time() < het:
            try:
                for k, p in zip(r['chon'], gia_dong(r)):
                    if p and 'dong' not in k:
                        k['dong'] = p
            except Exception as exc:
                print(f"Quant B 18 nhà: chưa có giá sát giờ {r['lab']} – {exc if isinstance(exc, RuntimeError) else type(exc).__name__}", file=sys.stderr)
    return so


def nap(thu_muc=None):
    d, dong = doc_so(), []
    cu = json.dumps(d, sort_keys=True)
    for f in sorted(Path(thu_muc or ROOT / 'results').glob('ket_qua_*.json')):
        q = json.loads(f.read_text(encoding='utf-8'))
        if isinstance(q, dict) and str(q.get('ngay')) >= TU:
            dong += q.get('keo') or []
    noi(d['keo'], dong)
    if json.dumps(d, sort_keys=True) != cu:
        SO.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
    return d


if __name__ == '__main__':
    if sys.argv[1:2] == ['thu']:
        r = soi(*sys.argv[2:6])
        print(len(r['nha']), 'nhà •', r['luc'], '• đứng im:', ', '.join(r['dung_im']) or 'không')
        for k in r['chon']:
            print(QB2.ten_keo(f'{sys.argv[3]} (Nhà) – {sys.argv[4]} (Khách)', k), k)
        print('Còn', con_luot(), 'lượt tháng này')
    else:
        print(tien_do(nap()['keo']))
