"""NHIỀU NHÀ • CHẠY THỬ (Nam 29–30/12/2026 "Ko quan trọng nhà cái tôi đặt cược, triển khai đc ko"; mọi tab, lượt chốt T−20).

CHỈ đo trên giấy: KHÔNG đổi tier, R đề xuất, Ưu tiên, kèo chính, Sheet, A1, Quant B; không gửi app.
Nguồn: OddsPapi gói miễn phí (250 lượt/tháng, đặt lại 07:00 VN ngày 1). Một trận tốn 1 lượt, một lần lấy lịch của một giải tốn 1 lượt; xem số lượt
còn lại và lịch sử giá sau trận không tốn lượt. Khóa lấy từ biến môi trường ODDSPAPI_KEY, không bao giờ in ra.
Luật khóa 30/12/2026, trước khi có kèo đầu tiên, không chỉnh giữa chừng:
  • Bốn loại kèo cả trận: chấp bàn, Tài/Xỉu bàn, tổng góc, chấp góc. Soi đúng 18 nhà đã đo trên 232 trận cũ. Không vào ở bet365 vì hai nguồn
    ghi giá bet365 khác nhau (30/12: chỉ khớp 12/30 mốc, trong khi Pinnacle, 1xBet, Stake khớp hết), chưa biết giá nào là thật.
  • Giá hợp lý không lấy một nhà làm gốc: trung vị xác suất đã bỏ tiền lời của bảy nhà đổi giá sớm (GOC), không tính nhà đang mua, cần từ 3 nhà.
  • Vào nhà trả cao nhất khi lời dự kiến từ 2%, giá hợp lý 40–60%, nhà mua lệch không quá 5 điểm; mỗi trận mỗi loại tối đa một kèo, 1R.
  • Xét ĐÚNG MỘT LẦN ở 150 kèo đầu đã chấm. Số chính: giá vào so với giá hợp lý 1 phút trước giờ đá (ít bị may rủi). Kèm lãi lỗ thật và khoảng 95%.
Hết lượt miễn phí thì trận đó bỏ qua, KHÔNG chuyển sang gói trả tiền. Mọi lỗi ở đây không được làm hỏng lượt chốt.
Sổ: results/nhieu_nha.json (nối lúc chấm) → commit cùng hồ sơ ngày.
CLI: python3 -B rules/nhieu_nha.py                              (nối sổ, in tiến độ)
     python3 -B rules/nhieu_nha.py thu <GIAI> "<nhà>" "<khách>" <giờ UTC>  (soi thử một trận, tốn 1 lượt, không ghi sổ)
"""
import datetime as dt
import difflib
import gzip
import json
import os
import statistics as st
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from khuon.dinh_danh import doi_key, utc                                # noqa: E402
from rules import doi_tier as DT                                        # noqa: E402
from rules import quant_b2 as QB2                                       # noqa: E402

TU, DEN, DU, EV_MIN = '2026-12-31', '2027-06-30', 150, 0.02
P_MIN, P_MAX, LECH_MAX, IT_NHA, DE_DANH = 0.40, 0.60, 0.05, 3, 5         # DE_DANH: chừa vài lượt cuối tháng cho việc tay
SO = ROOT / 'results' / 'nhieu_nha.json'
KHO = Path('/mnt/project-files/nhieu_nha')                              # lịch và ảnh giá dùng chung, ngoài repo
MA = {'PL': 17, 'LL': 8, 'BL': 35, 'CL': 7, 'EL': 679, 'SA': 23, 'PT': 238, 'NL': 37, 'J1': 196}
TEN = {'pinnacle': 'Pinnacle', 'sbobet': 'SBOBET', 'singbet': 'Singbet', 'cmd368': 'CMD368', 'sabasports': 'Sabasports', 'mansion88': 'Mansion88',
       'dafabet': 'Dafabet', 'stake': 'Stake', '1xbet': '1xBet', 'bet365': 'bet365', 'unibet': 'Unibet', 'betano': 'Betano', 'betsson': 'Betsson',
       'marathonbet': 'Marathonbet', 'draftkings': 'DraftKings', 'fonbet': 'Fonbet', 'betway': 'Betway', 'ladbrokes': 'Ladbrokes'}
GOC = ('pinnacle', 'sbobet', 'singbet', 'cmd368', 'sabasports', 'mansion88', 'dafabet')
BO = {('ladbrokes', 'chc')}                                             # chấp góc Ladbrokes là kèo ba cửa, không cùng loại
KHONG_MUA = ('bet365',)
HAN_GIAY = 60                                                           # tổng thời gian cho phần này trong một lượt chốt
LOAI = ('hc', 'tot', 'cor', 'chc')
TEN_MUC = 'NHIỀU NHÀ • CHẠY THỬ (chỉ trên giấy, không phải kèo để vào)'


# ---------- nguồn ----------
_LUC = [0.0]


def goi(duong, lan=2, **p):
    """Gọi OddsPapi, cách nhau trên 3 giây. Lỗi trả về không kèm địa chỉ vì địa chỉ có khóa."""
    khoa = os.environ.get('ODDSPAPI_KEY')
    if not khoa:
        raise RuntimeError('máy này chưa có khóa OddsPapi')
    loi = ''
    for _ in range(lan):
        time.sleep(max(0, 3.2 - (time.time() - _LUC[0])))
        try:
            u = f'https://api.oddspapi.io/v4/{duong}?' + urllib.parse.urlencode(dict(p, apiKey=khoa))
            with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=25) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            loi = f'OddsPapi trả lỗi {e.code}'
            if e.code != 429 and e.code < 500:
                break
        except (OSError, ValueError) as e:
            loi = f'OddsPapi không trả lời ({type(e).__name__})'
        finally:
            _LUC[0] = time.time()
    raise RuntimeError(loi)


def con_luot(goi=goi):
    x = goi('account')['subscriptions'][0]
    return int(x['request_limit']) - int(x['request_count'])


def _ghi(tep, du_lieu, nen=False):
    tep.parent.mkdir(parents=True, exist_ok=True)
    tam, chu = tep.with_name(f'{tep.name}.{os.getpid()}.tam'), json.dumps(du_lieu, ensure_ascii=False, separators=(',', ':')).encode()
    tam.write_bytes(gzip.compress(chu) if nen else chu)
    os.replace(tam, tep)


def ma_keo(goi=goi, kho=KHO):
    """{mã kèo OddsPapi: (loại, mốc, [mã cửa 1, mã cửa 2])} của bốn loại đang đo; danh mục giữ ở kho chung."""
    f = kho / 'ma_keo.json'
    if not f.exists():
        loai = {'Asian Handicap': 'hc', 'Over Under Full Time': 'tot', 'Corners - Over Under Full Time': 'cor', 'Corners - Handicap': 'chc'}
        _ghi(f, {str(m['marketId']): [loai[m['marketName']], float(m['handicap']), [str(o['outcomeId']) for o in m['outcomes']]]
                 for m in goi('markets') if m['sportId'] == 10 and not m['playerProp'] and m['period'] == 'fulltime' and m['marketName'] in loai})
    return json.loads(f.read_text(encoding='utf-8'))


def tim(ds, nha, khach, kick):
    """Mã trận OddsPapi: cùng giờ (lệch không quá 3 giờ), tên hai đội giống nhất và bỏ xa trận thứ nhì."""
    khoa = lambda n: QB2.TEN_KHAC.get(doi_key(n), doi_key(n))

    def giong(a, b):
        a, b = khoa(a), khoa(b)
        x, y = set(a.split()), set(b.split())
        return 1.0 if a == b else .9 if x <= y or y <= x or (x & y) - QB2.CHU_CHUNG else difflib.SequenceMatcher(None, a, b).ratio()
    diem = sorted(((giong(nha, f['nha']) + giong(khach, f['khach'])) / 2, f['id']) for f in ds if abs((utc(f['kick']) - utc(kick)).total_seconds()) <= 3 * 3600)[::-1]
    return diem[0][1] if diem and diem[0][0] >= .6 and (len(diem) == 1 or diem[0][0] - diem[1][0] >= .1) else None


def lich(giai, goi=goi, kho=KHO, moi=False):
    f = kho / f'lich_{giai}.json'
    if moi or not f.exists():
        nay = dt.datetime.now(dt.timezone.utc)
        x = goi('fixtures', tournamentId=MA[giai], **{'from': f'{nay - dt.timedelta(days=2):%Y-%m-%dT00:00:00Z}', 'to': f'{nay + dt.timedelta(days=30):%Y-%m-%dT00:00:00Z}'})
        _ghi(f, [dict(id=t['fixtureId'], nha=t['participant1Name'], khach=t['participant2Name'], kick=t['startTime']) for t in x])
    return json.loads(f.read_text(encoding='utf-8'))


def doc(d, ma):
    """Bản giá một trận → {nhà cái: {loại: {mốc: [giá cửa 1, giá cửa 2]}}}, chỉ giá đang mở đủ hai cửa. Mốc chấp ghi theo đội nhà."""
    ra = {}
    for b, v in (d.get('bookmakerOdds') or {}).items():
        if v.get('suspended') or not v.get('bookmakerIsActive', True):
            continue
        for i, m in (v.get('markets') or {}).items():
            if i not in ma or not m.get('marketActive', True):
                continue
            mk, moc, cua = ma[i]
            g = [((m['outcomes'].get(c) or {}).get('players') or {}).get('0') or {} for c in cua]
            if len(g) == 2 and all(x.get('active') and (x.get('price') or 0) > 1 for x in g):
                ra.setdefault(b, {}).setdefault(mk, {})[str(moc)] = [x['price'] for x in g]
    return ra


# ---------- luật chọn ----------
def _q(g):
    return g[1] / (g[0] + g[1])


def hop_ly(gia, mk, moc, tru=None):
    """Xác suất hợp lý cửa 1: trung vị của các nhà gốc, trừ nhà đang mua; chưa đủ ba nhà thì None."""
    v = [_q(gia[b][mk][moc]) for b in GOC if b != tru and moc in gia.get(b, {}).get(mk, {})]
    return st.median(v) if len(v) >= IT_NHA else None


def chon(gia):
    ra = []
    for mk in LOAI:
        tot = None
        for b in TEN:
            for moc, g in () if b in KHONG_MUA or (b, mk) in BO else gia.get(b, {}).get(mk, {}).items():
                q = hop_ly(gia, mk, moc, b)
                if q is None or not P_MIN <= q <= P_MAX or abs(_q(g) - q) > LECH_MAX:
                    continue
                for cua, p in enumerate((q, 1 - q)):
                    ev = g[cua] * p - 1
                    if ev >= EV_MIN and (tot is None or ev > tot['ev']):
                        tot = dict(mk=mk, side=cua, line=float(moc), odds=g[cua], nha=b, p=round(p, 5), ev=round(ev, 5))
        if tot:
            ra.append(tot)
    return sorted(ra, key=lambda k: -k['ev'])


# ---------- lượt chốt ----------
def trong_dot(o):
    return o.get('mk') == 'hc' and o.get('kick') and o.get('mid') and TU <= QB2.ngay_vn(o['kick']) <= DEN


def soi(giai, nha, khach, kick, goi=goi, kho=KHO):
    """Lấy giá và chọn kèo một trận: 1 lượt, thêm 1 lượt khi lịch của giải chưa có trận này."""
    fid = tim(lich(giai, goi, kho), nha, khach, kick) or tim(lich(giai, goi, kho, moi=True), nha, khach, kick)
    if not fid:
        raise RuntimeError('OddsPapi không có trận này')
    d, luc = goi('odds', fixtureId=fid, oddsFormat='decimal'), f'{dt.datetime.now(dt.timezone.utc):%Y-%m-%dT%H:%M:%SZ}'
    gia = doc(d, ma_keo(goi, kho))
    try:                                                                # giữ giá của mọi nhà để đo thêm sau này, hỏng thì thôi
        _ghi(kho / 'anh' / QB2.ngay_vn(kick) / f'{fid}_{luc.replace(":", "")}.json.gz', dict(giai=giai, nha=nha, khach=khach, kick=kick, luc=luc, gia=gia), nen=True)
    except OSError:
        pass
    return dict(fid=fid, luc=luc, so_nha=sum(b in gia for b in TEN), chon=chon(gia))


def gan(keo, soi=soi, con_luot=con_luot):
    """Gắn kết quả soi vào dòng chấp bàn của từng trận (`nn`) để hồ sơ ngày giữ lại."""
    try:
        ds = [o for o in keo if trong_dot(o) and utc(o['kick']) > dt.datetime.now(dt.timezone.utc)]
        con, het = con_luot() if ds else 0, time.time() + HAN_GIAY
        for o in sorted(ds, key=lambda o: o['kick']):
            if con <= DE_DANH:
                o['nn'] = dict(loi='hết lượt miễn phí tháng này')
                continue
            if time.time() > het:
                o['nn'] = dict(loi='hết giờ, ưu tiên lượt chốt')
                continue
            try:
                o['nn'] = soi(o['tab'], *o['lab'].replace(' (Khách)', '').split(' (Nhà) – '), o['kick'])
            except Exception as exc:
                o['nn'] = dict(loi=str(exc)[:80] if isinstance(exc, RuntimeError) else type(exc).__name__)
            con -= 2
    except Exception as exc:
        print(f'Nhiều nhà: chưa soi được – {exc if isinstance(exc, RuntimeError) else type(exc).__name__}', file=sys.stderr)


def muc_tin(keo, so=None):
    """Mục riêng trong tin chốt T−20; không có trận trong đợt đo thì trả về []."""
    hc = sorted((o for o in keo if trong_dot(o) and o.get('nn')), key=lambda o: (utc(o['kick']), o['lab']))
    if not hc:
        return []
    ra, khong, hong = [TEN_MUC], [], []
    for o in hc:
        tran, r = o['lab'].replace(' (Nhà)', '').replace(' (Khách)', ''), o['nn']
        if r.get('loi'):
            hong.append(f"{tran} ({r['loi']})")
        elif not r['chon']:
            khong.append(tran)
        else:
            ra.append(f"• {utc(o['kick']).astimezone(QB2.VN):%H:%M} {tran}: " + '; '.join(
                f"{DT.cua(dict(k, lab=o['lab']))} @{QB2._gia(k['odds'])} {TEN[k['nha']]} (giá hợp lý {QB2._gia(1 / k['p'])})" for k in r['chon']))
    if khong:
        ra.append('• Không nhà nào trả cao hơn đủ 2%: ' + ', '.join(khong) + '.')
    if hong:
        ra.append('• Chưa lấy được giá: ' + ', '.join(hong) + '.')
    return ra + [tien_do(so if so is not None else doc_so())]


# ---------- sổ, chấm ----------
def doc_so():
    return json.loads(SO.read_text(encoding='utf-8')) if SO.exists() else {}


def gia_dong(r, goi=goi, kho=KHO):
    """Giá hợp lý của từng kèo đã vào ở 1 phút trước giờ bóng lăn, từ lịch sử giá sau trận (không tốn lượt)."""
    ma, moc_ = ma_keo(goi, kho), {}
    luc = utc(r['kick']) - dt.timedelta(minutes=1)
    for i in range(0, len(GOC), 3):
        x = goi('historical-odds', fixtureId=r['fid'], bookmakers=','.join(GOC[i:i + 3]))
        for b, v in (x.get('bookmakers') or {}).items():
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
    ra = []
    for k in r['chon']:
        q = hop_ly(moc_, k['mk'], str(k['line']), k['nha'])
        ra.append(None if q is None else round(q if k['side'] == 0 else 1 - q, 5))
    return ra


def noi(so, dong, gia_dong=gia_dong):
    """Nối dòng chấp bàn đã chấm vào sổ. Kèo đã có thì khóa, chỉ điền kết quả và giá sát giờ còn thiếu."""
    for o in dong:
        q = o.get('nn')
        if not trong_dot(o) or not q or q.get('loi') or utc(q['luc']) >= utc(o['kick']):
            continue
        r = so.setdefault(o['mid'], dict(tab=o['tab'], lab=o['lab'], kick=o['kick'], luc=q['luc'], fid=q['fid'], chon=q['chon']))
        for k in r['chon']:
            if 'rr' not in k and (c := QB2.cham(k, o.get('az'))):
                k['kq'], k['rr'] = c[0], round(c[1], 4)
        if any('dong' not in k for k in r['chon']):
            try:
                for k, p in zip(r['chon'], gia_dong(r)):
                    if p and 'dong' not in k:
                        k['dong'] = p
            except Exception as exc:
                print(f"Nhiều nhà: chưa có giá sát giờ {r['lab']} – {exc if isinstance(exc, RuntimeError) else type(exc).__name__}", file=sys.stderr)
    return so


def nap(thu_muc=None):
    so, dong = doc_so(), []
    cu = json.dumps(so, sort_keys=True)
    for f in sorted(Path(thu_muc or ROOT / 'results').glob('ket_qua_*.json')):
        q = json.loads(f.read_text(encoding='utf-8'))
        if isinstance(q, dict) and str(q.get('ngay')) >= TU:
            dong += q.get('keo') or []
    noi(so, dong)
    if json.dumps(so, sort_keys=True) != cu:
        SO.write_text(json.dumps(so, ensure_ascii=False, indent=1), encoding='utf-8')
    return so


def tien_do(so):
    ds = [(r, k) for r in sorted(so.values(), key=lambda r: (utc(r['kick']), r['lab'])) for k in r['chon'] if 'rr' in k][:DU]
    if not ds:
        return f'Tới nay: 0/{DU} kèo.'
    gop = lambda tri: [[tri(k) for r, k in ds if r['lab'] == lab and r['kick'] == kick and tri(k) is not None] for lab, kick in dict.fromkeys((r['lab'], r['kick']) for r, _ in ds)]
    rr, gia = sum(k['rr'] for _, k in ds), [c for c in gop(lambda k: k['odds'] * k['dong'] - 1 if 'dong' in k else None) if c]
    pt, n = lambda v: QB2._so(100 * v) + '%', sum(map(len, gia))
    ra = f"Tới nay: {len(ds)}/{DU} kèo, {QB2._so(rr, 2)}R" + (f"; giá vào hơn giá sát giờ {pt(sum(map(sum, gia)) / n)} trên {n} kèo" if n else '') + '.'
    if len(ds) == DU:
        kg, kr = QB2.khoang(gia, duoi=.025), QB2.khoang(gop(lambda k: k['rr']), duoi=.025)
        dat = kg and kg[0] > 0 and n >= .9 * DU
        ra += (f" ĐỦ {DU} KÈO, BÁO NAM: giá vào {'ĐẠT' if dat else 'CHƯA ĐẠT'}" + (f", khoảng 95% từ {pt(kg[0])} tới {pt(kg[1])}" if kg else '')
               + (f"; lãi mỗi kèo {pt(rr / DU)}, khoảng 95% từ {pt(kr[0])} tới {pt(kr[1])}" if kr else '') + '.')
    return ra


if __name__ == '__main__':
    if sys.argv[1:2] == ['thu']:
        r = soi(*sys.argv[2:6])
        print(r['so_nha'], 'nhà •', r['luc'])
        for k in r['chon']:
            print(DT.cua(dict(k, lab=f'{sys.argv[3]} – {sys.argv[4]}')), k)
        print('Còn', con_luot(), 'lượt tháng này')
    else:
        print(TEN_MUC, tien_do(nap()), sep='\n')
