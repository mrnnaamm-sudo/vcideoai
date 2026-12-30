"""BIẾN ĐỘNG GIÁ • CHẠY THỬ (Nam 30/12/2026 00:43 "mục tiêu theo dõi giá của tôi là xem thử biến động giá như vậy gây ảnh hưởng đến kèo ntn";
mọi tab, trận từ 31/12/2026 giờ VN) – ĐANG THỬ, chỉ để đo: KHÔNG đổi tier, R đề xuất, Ưu tiên, Sheet, A1, Quant B; không gửi app.

  • Trước trận: lượt phân tích và lượt chốt giữ lại bảng giá đã lấy sẵn (Pinnacle, 1xBet, Stake, bet365, không gọi mạng thêm) ở kho chung.
    Lúc chốt, mỗi kèo có một số: khả năng ăn theo giá các nhà đã tăng hay giảm bao nhiêu điểm % từ lúc phân tích, đúng cửa, đúng mốc, cùng nhà.
  • Sau trận: tải lịch sử giá của bảy nhà hay đổi giá sớm (OddsPapi, không tốn lượt), ghi nhật ký từng trận: giá từng kèo lúc 24 tiếng, 3 tiếng, 1 tiếng,
    20 phút, 1 phút trước giờ đá; mỗi lần giá nhảy trước trận kèm giờ; trong trận thì mỗi bàn, thẻ đỏ làm giá đổi bao nhiêu, kèo mình còn bao nhiêu
    khả năng ăn, và các lần giá nhảy mà không có bàn hay thẻ đỏ.
  • Bậc (điểm %): dưới 1,5 gần yên; từ 1,5 có chạy; từ 3 chạy mạnh. Về mình = khả năng ăn tăng, ngược mình = giảm. Cố định trong đợt thử.
  • Xét ĐÚNG MỘT LẦN ở 150 trận đầu đã chấm, tách tier B trở lên với C+/C, trước khi đề xuất dùng giá nhảy vào việc gì.
Lấy lịch trận của một giải tốn 1 lượt OddsPapi (gói miễn phí 250 lượt/tháng), một lịch dùng cho nhiều trận; hết lượt thì bỏ, KHÔNG mua thêm.
Khóa ở biến môi trường ODDSPAPI_KEY, không bao giờ in ra. Mọi lỗi ở đây không được làm hỏng lượt phân tích, chốt hay chấm.
Sổ: results/bien_dong.json (nối lúc chấm) → commit cùng hồ sơ ngày.
CLI: python3 -B rules/bien_dong.py                    (nối sổ, in tiến độ)
     python3 -B rules/bien_dong.py chup <YYYY-MM-DD>  (giữ giá hiện tại cho các trận chưa đá đã phân tích của ngày VN đó)
"""
import bisect
import datetime as dt
import difflib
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

TU, DEN, DU = '2026-12-31', '2027-06-30', 150
CO, MANH, NHAY_TRAN = 1.5, 3.0, 4.0                                     # điểm %: có chạy, chạy mạnh, một lần nhảy trong trận
SO = ROOT / 'results' / 'bien_dong.json'
KHO = Path('/mnt/project-files/bien_dong_gia')                          # lịch, bảng giá các lượt, dùng chung mọi luồng
DUNG_IM = 60                                                            # phút
MA = {'PL': 17, 'LL': 8, 'BL': 35, 'CL': 7, 'EL': 679, 'SA': 23, 'PT': 238, 'NL': 37, 'J1': 196}
GOC = ('pinnacle', 'sbobet', 'singbet', 'cmd368', 'sabasports', 'mansion88', 'dafabet')
LOAI = ('hc', 'tot', 'cor', 'chc', 'h1')
MOC = (1440, 180, 60, 20, 1)                                            # phút trước giờ đá
TEN_MUC = 'BIẾN ĐỘNG GIÁ • CHẠY THỬ (chỉ theo dõi, không đổi tier/R)'
AB = ('A', 'B')


# ---------- OddsPapi ----------
_LUC = [0.0]


def goi(duong, lan=2, **p):
    """Gọi OddsPapi, cách nhau trên 3 giây. Lỗi không kèm địa chỉ vì địa chỉ có khóa."""
    khoa = os.environ.get('ODDSPAPI_KEY')
    if not khoa:
        raise RuntimeError('máy này chưa có khóa OddsPapi')
    loi = ''
    for _ in range(lan):
        time.sleep(max(0, 3.2 - (time.time() - _LUC[0])))
        try:
            u = f'https://api.oddspapi.io/v4/{duong}?' + urllib.parse.urlencode(dict(p, apiKey=khoa))
            with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60) as r:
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


def _ghi(tep, du_lieu):
    tep.parent.mkdir(parents=True, exist_ok=True)
    tam = tep.with_name(f'{tep.name}.{os.getpid()}.tam')
    tam.write_text(json.dumps(du_lieu, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    os.replace(tam, tep)


def ma_keo(goi=goi, kho=KHO):
    """{mã kèo OddsPapi: [loại, mốc, [mã cửa 1, mã cửa 2]]} của năm loại đang đo."""
    f = kho / 'ma_keo.json'
    if not f.exists():
        loai = {('Asian Handicap', 'fulltime'): 'hc', ('Over Under Full Time', 'fulltime'): 'tot', ('Corners - Over Under Full Time', 'fulltime'): 'cor',
                ('Corners - Handicap', 'fulltime'): 'chc', ('Corners - Over Under First Half', 'p1'): 'h1'}
        _ghi(f, {str(m['marketId']): [loai[m['marketName'], m['period']], float(m['handicap']), [str(o['outcomeId']) for o in m['outcomes']]]
                 for m in goi('markets') if m['sportId'] == 10 and not m['playerProp'] and (m['marketName'], m['period']) in loai})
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
        x = goi('fixtures', tournamentId=MA[giai], **{'from': f'{nay - dt.timedelta(days=7):%Y-%m-%dT00:00:00Z}', 'to': f'{nay + dt.timedelta(days=30):%Y-%m-%dT00:00:00Z}'})
        _ghi(f, [dict(id=t['fixtureId'], nha=t['participant1Name'], khach=t['participant2Name'], kick=t['startTime']) for t in x])
    return json.loads(f.read_text(encoding='utf-8'))


# ---------- đo ----------
def _q(g):
    return g[1] / (g[0] + g[1])


def dich(cu, moi, k):
    """Kèo k (mk, line, side) giữa hai bảng giá {nhà: {loại: {mốc: [giá 1, giá 2]}}}: (điểm % khả năng ăn đổi, số nhà cùng chiều, số nhà). Không so được thì None."""
    v = []
    for nha in cu:
        a, b = (next((g for m, g in (t.get(nha, {}).get(k['mk']) or {}).items() if abs(float(m) - k['line']) < .01), None) for t in (cu, moi))
        if a and b and all(a) and all(b):
            v.append(100 * (_q(b) - _q(a)) * (1 if k['side'] == 0 else -1))
    if not v:
        return None
    x = st.median(v)
    return round(x, 2), sum(y * x > 0 for y in v), len(v)


def huong(x):
    return 'yen' if abs(x) < CO else 've' if x > 0 else 'nguoc'


# Đo trên 1.124 kèo máy của 232 trận 25/11–27/12, giá từ 24 tiếng trước tới T−20, vốn 1R mỗi kèo (BAI_HOC_THEO_DOI mục 29)
TRAN_CU = ('Trận cũ (24/11–27/12): kèo chấp bàn được giá chạy về phía mình lời 0,21R mỗi kèo (108 kèo), bị chạy ngược lỗ 0,07R (117 kèo); '
           'Tài/Xỉu bàn và góc chưa thấy khác rõ. Mẫu còn ít, chưa dùng để bỏ hay thêm kèo.')
TEN_HUONG = {'ve': 'chạy về phía mình', 'nguoc': 'chạy ngược mình', 'yen': 'gần đứng yên'}


# ---------- lượt phân tích, lượt chốt ----------
def trong_dot(o):
    return o.get('kick') and o.get('mid') and TU <= QB2.ngay_vn(o['kick']) <= DEN


def _keo(o):
    return trong_dot(o) and o.get('mk') in LOAI and o.get('side') in (0, 1) and None not in (o.get('line'), o.get('odds'))


def giu(keo, bang, luot, kho=KHO):
    """Giữ bảng giá của lượt này. Lượt chốt thì thêm o['bd'] = {chay, cung, nha, tu} so với bảng cũ nhất đang có."""
    for mid in {o['mid'] for o in keo if trong_dot(o)}:
        try:
            gia = {n: {mk: {str(m): g for m, g in b[mk].items()} for mk in LOAI if isinstance(b.get(mk), dict)} for n, b in (bang.get(mid) or ({},))[0].items() if b}
            if not gia:
                continue
            f = kho / 'anh' / f'{mid}.json'
            anh = json.loads(f.read_text(encoding='utf-8')) if f.exists() else []
            nay = f'{dt.datetime.now(dt.timezone.utc):%Y-%m-%dT%H:%M:%SZ}'
            if luot == 'chot':
                goc = next((a for a in anh if a['luot'] != 'chot'), None)
                for o in keo:
                    if o.get('mid') == mid:
                        o.pop('bd', None)
                        if _keo(o) and goc and (d := dich(goc['gia'], gia, o)):
                            o['bd'] = dict(zip(('chay', 'cung', 'nha'), d), tu=goc['luc'])
            _ghi(f, anh + [dict(luc=nay, luot=luot, gia=gia)])
        except Exception as exc:
            print(f'Biến động giá: chưa giữ được giá {mid} – {type(exc).__name__}', file=sys.stderr)


def _diem(x):
    return QB2._so(abs(x)).lstrip('+')


def muc_tin(keo, so=None):
    """Mục riêng trong tin chốt T−20: mọi kèo tier B trở lên, và kèo C+/C có R khi giá chạy từ MANH điểm."""
    ds = sorted((o for o in keo if _keo(o) and (o['t'] in AB or (o.get('bd') and abs(o['bd']['chay']) >= MANH and (o.get('rdx') or {}).get('r')))),
                key=lambda o: (utc(o['kick']), o['lab'], o['t']))
    if not any(_keo(o) for o in keo):
        return []
    ra = [TEN_MUC]
    for o in ds:
        d, dau = o.get('bd'), f"• {utc(o['kick']).astimezone(QB2.VN):%H:%M} {o['lab'].replace(' (Nhà)', '').replace(' (Khách)', '')}, {DT.cua(o)} (tier {o['t']}): "
        if not d:
            ra.append(dau + 'chưa so được, không có giá đúng mốc này lúc phân tích')
        else:
            h = huong(d['chay'])
            ra.append(dau + TEN_HUONG[h] + ('' if h == 'yen' else f" {_diem(d['chay'])} điểm, {d['cung']}/{d['nha']} nhà cùng chiều")
                      + f" từ {utc(d['tu']).astimezone(QB2.VN):%H:%M %d/%m}")
    if not ds:
        ra.append('• Không có kèo tier B trở lên và không có kèo nào giá chạy mạnh.')
    return ra + [TRAN_CU, tien_do(so if so is not None else doc_so())]


# ---------- nhật ký sau trận ----------
class Gia:
    """Lịch sử giá một trận: khả năng ăn cửa 1 tại một thời điểm, đúng mốc, cùng tập nhà khi so hai thời điểm."""

    def __init__(self, tho, ma, da=None):
        self.s, self.doi, self.da = {}, {}, da
        for b, v in tho.items():
            for i, m in v['markets'].items():
                if i not in ma:
                    continue
                mk, moc, cua = ma[i]
                hai = []
                for c in cua:
                    ls = sorted((utc(p['createdAt']).timestamp(), p['price'] if p['active'] and p['price'] > 1 else None)
                                for p in ((m['outcomes'].get(c) or {}).get('players') or {}).get('0') or [])
                    hai.append(([x[0] for x in ls], [x[1] for x in ls]))
                if len(hai) == 2 and hai[0][0] and hai[1][0]:
                    self.s.setdefault((mk, float(moc)), {})[b] = hai
                    self.doi.setdefault(b, set()).update(hai[0][0], hai[1][0])
        self.doi = {b: sorted(v) for b, v in self.doi.items()}

    def dung_im(self, b, t):
        """Từ một tiếng trước giờ đá trở đi, nhà nào quá DUNG_IM phút không đổi giá kèo nào thì nguồn đã đứng, không lấy (CMD368 đêm 29/12, BAI_HOC mục 31)."""
        return self.da is not None and t >= self.da - 3600 and t - self.doi[b][bisect.bisect_right(self.doi[b], t) - 1] > 60 * DUNG_IM

    def nha(self, k, t):
        ra = {}
        for b, hai in self.s.get(k, {}).items():
            g = [gia[i] if (i := bisect.bisect_right(luc, t) - 1) >= 0 else None for luc, gia in hai]
            if all(g) and not self.dung_im(b, t):
                ra[b] = _q(g)
        return ra

    def cap(self, k, *t):
        """[q tại từng thời điểm] theo trung vị cùng tập từ ba nhà; thiếu thì chỉ Pinnacle; vẫn thiếu thì None."""
        v = [self.nha(k, x) for x in t]
        chung = set.intersection(*map(set, v))
        chung = chung if len(chung) >= 3 else chung & {'pinnacle'}
        return [st.median(x[b] for b in chung) for x in v] if chung else None

    def moc_giua(self, mk, t):
        c = [(abs(q[0] - .5), k) for k in self.s if k[0] == mk and (q := self.cap(k, t))]
        return min(c)[1] if c else None


def nhay_truoc(g, da):
    """Các lần giá nhảy từ CO điểm trong 5 phút, từ 3 tiếng tới 1 phút trước giờ đá, ở mốc cân nhất của chấp bàn và Tài/Xỉu bàn."""
    ra = []
    for mk in ('hc', 'tot'):
        k = g.moc_giua(mk, da - 180 * 60)
        p = 175
        while k and p >= 1:
            c = g.cap(k, da - (p + 5) * 60, da - p * 60)
            if c and abs(c[1] - c[0]) * 100 >= CO:
                ra.append(dict(phut=-p, mk=mk, line=k[1], tu=round(c[0], 4), den=round(c[1], 4)))
                p -= 10
            else:
                p -= 1
    return sorted(ra, key=lambda x: x['phut'])


def _hieu(sk, t):
    """Đội nhà đang hơn mấy bàn ở lúc t. Kèo chấp trong trận nhà cái tính lại từ tỉ số lúc đó: mốc trước trận +0,5, đội nhà dẫn 1–0 thì xem mốc +1,5."""
    return sum(1 if s['nha'] else -1 for s in sk if s['ten'] == 'bàn thắng' and s['t'] <= t)


def viec_tran(g, sk):
    """Mỗi bàn, thẻ đỏ: giá kèo cân nhất đổi bao nhiêu điểm, từ 3 phút trước tới 4 phút sau, vẫn đúng kèo đó (cửa 1: chủ nhà hoặc Tài)."""
    ra = []
    for e in sk:
        x = dict(phut=e['phut'], viec=e['ten'], nha=e['nha'])
        t0, t1 = e['t'] - 180, e['t'] + 240
        for mk in ('hc', 'tot'):
            if k := g.moc_giua(mk, t0):
                a, b = g.nha(k, t0), g.nha((mk, k[1] + (_hieu(sk, t1) - _hieu(sk, t0) if mk == 'hc' else 0)), t1)
                if (n := set(a) & set(b)) and (len(n) >= 3 or 'pinnacle' in n):
                    x[mk] = round(100 * (st.median(b[i] for i in n) - st.median(a[i] for i in n)), 1)
        ra.append(x)
    return ra


def nhay_la(g, da, het, sk, phut):
    """Trong trận, giá nhảy từ NHAY_TRAN điểm trong một phút, từ ba nhà cùng chiều, mà ±4 phút không có bàn, thẻ đỏ.
    Cách nhau từ 10 phút, chỉ tính tới phút 80 vì cuối trận giá tự rơi theo giờ."""
    ra = []
    for mk in ('hc', 'tot'):
        t = da + 120
        while t < het and phut(t) <= 80:
            t += 60
            if any(abs(s['t'] - t) <= 240 for s in sk) or not (k := g.moc_giua(mk, t - 60)):
                continue
            a = g.nha(k, t - 60)
            d = [100 * (q - a[n]) for n, q in g.nha(k, t).items() if n in a]
            if len(d) >= 3 and abs(m := st.median(d)) >= NHAY_TRAN and sum(x * m > 0 for x in d) >= 3:
                ra.append(dict(phut=phut(t), mk=mk, line=k[1], chay=round(m, 1)))
                t += 540
    return sorted(ra, key=lambda x: x['phut'])


def su_kien(tran):
    """(giờ bóng lăn thật, giờ hết trận, [bàn, thẻ đỏ kèm giờ thật], hàm đổi giờ thật ra phút thi đấu) từ dữ liệu FotMob; giờ hiệp đấu ghi theo giờ địa phương nên quy về giờ đá."""
    kick, h = utc(tran['header']['status']['utcTime']), tran['header']['status']['halfs']
    doc = lambda s: dt.datetime.strptime(s, '%d.%m.%Y %H:%M:%S').replace(tzinfo=dt.timezone.utc)
    lech = round((doc(h['firstHalfStarted']) - kick).total_seconds() / 900) * 900
    t1, t2, het = (doc(h[x]).timestamp() - lech for x in ('firstHalfStarted', 'secondHalfStarted', 'secondHalfEnded'))
    ra = []
    for e in tran['content']['matchFacts']['events']['events']:
        do = e.get('type') == 'Card' and 'Red' in str(e.get('card'))
        if (e.get('type') == 'Goal' or do) and e.get('time') is not None:
            p = e['time'] + (e.get('overloadTime') or 0)
            ra.append(dict(t=(t1 + p * 60) if e['time'] <= 45 else t2 + (p - 45) * 60, ten='thẻ đỏ' if do else 'bàn thắng', nha=bool(e.get('isHome')), phut=e['time']))
    return t1, het, ra, lambda t: int(min(45, max(0, (t - t1) / 60)) if t < t2 else min(90, 45 + (t - t2) / 60))


def nhat_ky(ds, tho, ma, tran):
    """Nhật ký một trận. ds: các dòng kèo đã chấm; tho: lịch sử giá các nhà; tran: dữ liệu FotMob."""
    da, het, sk, phut = su_kien(tran)
    g = Gia(tho, ma, da)
    keo = []
    for o in ds:
        k = (o['mk'], float(o['line']))
        x = dict(mk=o['mk'], line=k[1], side=o['side'], odds=o['odds'], t=o['t'], r=(o.get('rdx') or {}).get('r'), kq=o.get('res'))
        for p in MOC:
            if q := g.cap(k, da - p * 60):
                x[f'q{p}'] = round(q[0] if o['side'] == 0 else 1 - q[0], 4)
        for ten, a, b in (('chay24', 1440, 20), ('chay3', 180, 20), ('cuoi', 20, 1)):
            if c := g.cap(k, da - a * 60, da - b * 60):
                x[ten] = round(100 * (c[1] - c[0]) * (1 if o['side'] == 0 else -1), 2)
        if o['mk'] in ('hc', 'tot'):                                    # sau mỗi bàn, thẻ đỏ: khả năng ăn còn lại của đúng kèo này theo giá các nhà
            for e in sk:
                t = e['t'] + 240
                if t < het and (q := g.cap((o['mk'], k[1] + (_hieu(sk, t) if o['mk'] == 'hc' else 0)), t)):
                    x.setdefault('sau', []).append([e['phut'], round(q[0] if o['side'] == 0 else 1 - q[0], 4)])
        keo.append(x)
    return dict(keo=keo, truoc=nhay_truoc(g, da), viec=viec_tran(g, sk), la=nhay_la(g, da, het, sk, phut))


def tai(fid, goi=goi):
    ra = {}
    for i in range(0, len(GOC), 3):
        ra.update(goi('historical-odds', fixtureId=fid, bookmakers=','.join(GOC[i:i + 3])).get('bookmakers') or {})
    return ra


def _lap(giai, ds, goi=goi, kho=KHO):
    from khuon import fotmob as FM
    o = ds[0]
    ten = (*o['lab'].replace(' (Khách)', '').split(' (Nhà) – '), o['kick'])
    fid = tim(lich(giai, goi, kho), *ten) or tim(lich(giai, goi, kho, moi=True), *ten)
    if not fid:
        raise RuntimeError('OddsPapi không có trận này')
    return nhat_ky(ds, tai(fid, goi), ma_keo(goi, kho), FM.tran(o['identity'][1]))


def doc_so():
    return json.loads(SO.read_text(encoding='utf-8')) if SO.exists() else {}


def noi(so, dong, lap=_lap):
    nhom = {}
    for o in dong:
        if _keo(o) and o.get('res'):
            nhom.setdefault(o['mid'], []).append(o)
    for mid, ds in nhom.items():
        if mid not in so:
            try:
                so[mid] = dict(tab=ds[0]['tab'], lab=ds[0]['lab'], kick=ds[0]['kick'], **lap(ds[0]['tab'], ds))
            except Exception as exc:
                print(f"Biến động giá: chưa lập được nhật ký {ds[0]['lab']} – {exc if isinstance(exc, RuntimeError) else type(exc).__name__}", file=sys.stderr)
    return so


def nap(thu_muc=None):
    so, dong = doc_so(), []
    cu = len(so)
    for f in sorted(Path(thu_muc or ROOT / 'results').glob('ket_qua_*.json')):
        q = json.loads(f.read_text(encoding='utf-8'))
        if isinstance(q, dict) and str(q.get('ngay')) >= TU:
            dong += q.get('keo') or []
    noi(so, dong)
    if len(so) != cu:
        SO.write_text(json.dumps(so, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    return so


# ---------- báo ----------
LAI = {'Thắng': lambda o: o - 1, 'Thắng nửa': lambda o: (o - 1) / 2, 'Hoàn': lambda o: 0.0, 'Thua nửa': lambda o: -.5, 'Thua': lambda o: -1.0}


def _dau(so):
    return sorted(so.values(), key=lambda r: (utc(r['kick']), r['lab']))[:DU]


def bang(so):
    """Bảng: giá chạy trong 3 tiếng tới T−20 (và 24 tiếng) với thắng thua, vốn 1R mỗi kèo."""
    dong = ['| Giá chạy tới T−20 | Tier B trở lên | C+ và C |', '|---|---|---|']
    keo = [k for r in _dau(so) for k in r['keo'] if k['kq'] in LAI]

    def o(v):
        lai = [LAI[k['kq']](k['odds']) for k in v]
        return f"{sum(x > 0 for x in lai)}–{sum(x < 0 for x in lai)}, {QB2._so(sum(lai))}R" if v else '0 kèo'
    for ten, cot in (('24 tiếng', 'chay24'), ('3 tiếng', 'chay3')):
        for h in ('ve', 'yen', 'nguoc'):
            v = [k for k in keo if cot in k and huong(k[cot]) == h]
            dong.append(f"| {ten}: {TEN_HUONG[h]} | {o([k for k in v if k['t'] in AB])} | {o([k for k in v if k['t'] not in AB])} |")
    return '\n'.join(dong)


def tien_do(so):
    n = min(len(so), DU)
    if n < DU:
        return f'Tới nay: {n}/{DU} trận.'
    return f'ĐỦ {DU} TRẬN BIẾN ĐỘNG GIÁ, BÁO NAM:\n' + bang(so)


def cua_ngay(so, ngay):
    """Tin chấm: một dòng mỗi trận của ngày VN, giá chạy mạnh nhất trước trận và các lần nhảy trong trận không có bàn, thẻ đỏ."""
    ra = []
    for r in sorted((r for r in so.values() if QB2.ngay_vn(r['kick']) == ngay), key=lambda r: (utc(r['kick']), r['lab'])):
        ten, chu = r['lab'].replace(' (Nhà)', '').replace(' (Khách)', ''), []
        for k in r['keo']:
            if k['t'] in AB and 'chay3' in k:
                x = k['chay3']
                chu.append(f"{DT.cua(dict(k, lab=r['lab']))} {k['kq'].lower()}, giá {TEN_HUONG[huong(x)]}" + (f' {_diem(x)} điểm' if huong(x) != 'yen' else '') + ' trong 3 tiếng cuối')
        chu.append(f"3 tiếng cuối giá nhảy {len(r['truoc'])} lần; trong trận {len(r['viec'])} lần có bàn hoặc thẻ đỏ, {len(r['la'])} lần giá nhảy không rõ lý do" + (f" (phút {', '.join(str(x['phut']) for x in r['la'])})" if r['la'] else ''))
        ra.append(f"• {ten}: " + '; '.join(chu))
    return ra


if __name__ == '__main__':
    if sys.argv[1:2] == ['chup']:
        n = sys.argv[2]
        hs = json.loads((ROOT / 'results' / f'engine_{n[8:]}-{n[5:7]}.json').read_text(encoding='utf-8'))
        b_ = {}
        QB2.quet(hs, bang=b_)
        giu(hs, b_, 'phan_tich')
        print(f'Đã giữ giá {len(b_)} trận ngày {n}')
    else:
        s_ = nap()
        print(TEN_MUC, tien_do(s_), sep='\n')
        if s_ and len(s_) < DU:
            print(bang(s_))
