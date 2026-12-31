"""PHÁ VỠ GIÁ • CHẠY THỬ (Nam 01/01/2027 00:24 "Nếu có các phương pháp, mô hình lqan đến Price Action … hiệu quả có thể áp dụng vào mô hình bóng đá hiện tại
thì có thể chạy thử"; 01:07 "Phải giải thích rõ ra để tao bik khi nào mày báo tin thì tao bám vào đấy để bik kèo đó ổn ko chứ"; 01:09 "Ghi cái gì cũng phải
báo hết ra khi báo tin T-20"; mọi tab) – ĐANG THỬ: KHÔNG đổi tier, R đề xuất, Ưu tiên, Sheet, A1, Quant B; không gửi app.

LÚC CHỐT T−20 (hiện trong tin):
  • gan(): đo. tin(): một dòng ĐƯỜNG GIÁ cho MỖI kèo tier B trở lên: nhãn, giá vừa đi đâu, nghĩa là gì, nên làm gì. muc_tin(): mục riêng, cú nhảy của từng trận và sổ.
  • Đường giá lấy từ lịch sử từng phút của bet365 (thiếu thì BetMGM) ở BetExplorer, giờ Trung Âu, đúng mốc hoặc mốc gần nhất. OddsPapi không cho xem lịch sử
    trước giờ đá. Cú nhảy = khả năng ăn đổi từ 1,5 điểm trong 15 phút, từ 90 phút trước giờ đá; còn giữ từ 1 điểm thì là về phía mình hay ngược, dưới thì trả lại;
    không có cú nhảy còn giữ mà cả ngày đã trôi từ 3 điểm thì cũng ghi về phía mình hay ngược.
  • Nhãn chỉ nói về giá, KHÔNG nói kèo thắng hay thua: 232 trận cũ, kèo chấp có cú nhảy về phía mình +0,17R (48 kèo), ngược 0,00R (65), khoảng 95% chồng nhau;
    Tài/Xỉu không khác. Thứ đo được là GIÁ: nhà nào còn trả từ giá hợp lý × 1,02 thì hơn giá sát giờ 4–5%.

SAU TRẬN (ghi sổ, trận từ 02/01/2027 giờ VN):
  • Kèo giấy "phá vỡ lúc ra đội hình": chấp bàn và Tài/Xỉu bàn cả trận. Mỗi phút từ T−90 tới T−40, mốc Pinnacle gần 50% nhất; khả năng ăn (đã bỏ biên)
    của một cửa tăng từ 1,5 điểm trong 15 phút thì 1 phút sau tìm giá cao nhất cùng mốc cùng cửa ở 1xBet, Stake, SBOBET, SingBet, Betano (hai cửa đang mở,
    giá cửa này đổi lần cuối không quá 60 phút). Giá × khả năng ăn theo Pinnacle lúc đó ≥ 1,02 thì vào 1R. Mỗi trận mỗi loại kèo tối đa một kèo, kèo đầu tiên.
  • Đo: giá vào so với giá hợp lý 1 phút trước giờ đá, lãi lỗ vốn 1R, nhà đó có hạ giá trong 15 phút sau không (giá còn sống hay giá chết).
  • Cấu trúc giá: với kèo máy đã chọn, đường giá 24 tiếng tới T−20 có hai đỉnh và hai đáy gần nhất cùng cao dần (thuận) hay cùng thấp dần (ngược); và nhãn ĐƯỜNG GIÁ
    đã báo Nam lúc chốt.
  • Luật kèo giấy khóa trước khi đo (/mnt/project-files/price_action_01-01/LUAT.md), không chỉnh giữa chừng; xét ĐÚNG MỘT LẦN ở 150 kèo giấy đầu tiên.
Lịch sử giá OddsPapi sau trận, 2 lần gọi mỗi trận, không tốn lượt; lịch trận dùng chung với bien_dong. Khóa ở biến ODDSPAPI_KEY, không in ra.
Lỗi ở đây không được làm hỏng lượt chấm. Sổ: results/pha_vo.json (nối lúc chấm) → commit cùng hồ sơ ngày.
CLI: python3 -B rules/pha_vo.py   (nối sổ, in tiến độ)
"""
import datetime as dt
import json
import math
import random
import re
import statistics as st
import sys
import time
from bisect import bisect_right
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from khuon.dinh_danh import utc                                         # noqa: E402
from rules import bien_dong as BD                                       # noqa: E402

TU, DEN, DU = '2027-01-02', '2027-06-30', 150
KHUNG, CUA_SO, NHAY, TRE, TUOI, LOI = (-90, -40), 15, 1.5, 1, 60, 1.02  # phút, phút, điểm %, phút, phút, lời dự kiến tối thiểu
NHA = ('1xbet', 'stake', 'sbobet', 'singbet', 'betano')
LOAI = ('hc', 'tot')
SO = ROOT / 'results' / 'pha_vo.json'
TEN = 'PHÁ VỠ GIÁ • CHẠY THỬ (Price action, không đổi tier/R)'
TEN_KEO = 'ĐƯỜNG GIÁ (ĐANG THỬ, không đổi tier/R)'
MUON = {'hc_h1': 'hc', 'tot_h1': 'tot'}                                 # kèo hiệp 1 đọc theo đường giá kèo cả trận cùng cửa
GIU, TROI, GAN_MOC, HAN = 1.0, 3.0, .5, 45                               # điểm % còn giữ sau cú nhảy; điểm % trôi cả ngày; lệch mốc tối đa; giây cho cả lượt


# ---------- giá: {loại: {mốc: {nhà: [(phút, giá) cửa 1, (phút, giá) cửa 2]}}}, phút tính từ giờ đá, giá None = đang khóa ----------
def doc_gia(tho, ma, kick):
    goc, ra = utc(kick).timestamp(), {}
    for nha, v in tho.items():
        for mid, m in (v.get('markets') or {}).items():
            loai, moc, cua = ma.get(mid, (None, None, None))
            if loai not in LOAI:
                continue
            hai = []
            for c in cua:
                x = sorted((((utc(p['createdAt']).timestamp() - goc) / 60, p['price'] if p.get('active') and (p.get('price') or 0) > 1 else None)
                            for p in ((m['outcomes'].get(c) or {}).get('players') or {}).get('0', [])), key=lambda y: y[0])
                hai.append(([y[0] for y in x if y[0] < 0], [y[1] for y in x if y[0] < 0]))
            if all(x[0] for x in hai):
                ra.setdefault(loai, {}).setdefault(float(moc), {})[nha] = hai
    return ra


def _luc(s, z):
    j = bisect_right(s[0], z) - 1
    return (s[1][j], z - s[0][j]) if j >= 0 else (None, None)


def kha_nang(d, z):
    """% khả năng ăn cửa 1 theo Pinnacle lúc z, đã bỏ biên; đang khóa hay chưa có thì None."""
    p = d.get('pinnacle')
    a, b = (_luc(s, z)[0] for s in p) if p else (None, None)
    return 100 * b / (a + b) if a and b else None


def moc_chinh(cac_moc, z):
    c = [(abs(q - 50), m) for m, d in cac_moc.items() if (q := kha_nang(d, z)) is not None]
    return min(c)[1] if c else None


def keo_pha_vo(cac_moc):
    """Kèo giấy đầu tiên của một loại kèo, hoặc None. ăn = khả năng ăn của cửa đã chọn."""
    for z in range(KHUNG[0], KHUNG[1] + 1):
        m = moc_chinh(cac_moc, z)
        if m is None:
            continue
        d = cac_moc[m]
        nay, truoc, vao = kha_nang(d, z), kha_nang(d, z - CUA_SO), kha_nang(d, z + TRE)
        if truoc is None or vao is None or abs(nay - truoc) < NHAY:
            continue
        cua, chon = (0 if nay > truoc else 1), None
        an = lambda q: (q if cua == 0 else 100 - q) / 100
        for nha in NHA:
            if nha in d:
                gia, tuoi = _luc(d[nha][cua], z + TRE)
                if gia and tuoi <= TUOI and _luc(d[nha][1 - cua], z + TRE)[0] and gia * an(vao) >= LOI and (chon is None or gia > chon[0]):
                    chon = (gia, nha)
        if chon:
            dong, sau = kha_nang(d, -1), _luc(d[chon[1]][cua], z + TRE + 15)[0]
            return dict(line=m, side=cua, odds=chon[0], nha=chon[1], phut=z + TRE, dich=round(abs(nay - truoc), 2), loi=round(100 * (chon[0] * an(vao) - 1), 2),
                        dong=None if dong is None else round(100 * (chon[0] * an(dong) - 1), 2), ha=sau is None or sau < chon[0] - 1e-9)
    return None


def cau_truc(cac_moc, line, side, t=-20, k=1.0):
    """1: hai đỉnh và hai đáy gần nhất cùng cao dần theo cửa của kèo (thuận); −1: cùng thấp dần (ngược); 0: không rõ; None: thiếu giá Pinnacle."""
    d = next((v for m, v in cac_moc.items() if abs(m - line) < .01), None)
    if not d or 'pinnacle' not in d or kha_nang(d, t) is None:
        return None
    gio = [-1440] + sorted({z for s in d['pinnacle'] for z in s[0] if -1440 < z <= t})
    p = [q for z in gio if (q := kha_nang(d, z)) is not None]
    dinh, day, cao, thap, chieu = [], [], p[0], p[0], 0
    for q in p[1:]:
        if chieu >= 0:
            cao = max(cao, q)
        if chieu <= 0:
            thap = min(thap, q)
        if chieu >= 0 and cao - q >= k - 1e-9:
            dinh.append(cao); chieu, thap = -1, q
        elif chieu <= 0 and q - thap >= k - 1e-9:
            day.append(thap); chieu, cao = 1, q
    if len(dinh) < 2 or len(day) < 2:
        return 0
    a, b = dinh[-1] - dinh[-2], day[-1] - day[-2]
    return (1 if a > 0 and b > 0 else -1 if a < 0 and b < 0 else 0) * (1 if side == 0 else -1)


def cham(loai, line, side, ft):
    """Kết quả từ tỉ số cả trận: 1 ăn, .5 ăn nửa, 0 hoàn, −.5 thua nửa, −1 thua."""
    h, a = ft
    moc = [line] if (4 * line) % 2 == 0 else [line - .25, line + .25]
    f = lambda m: (h - a + m) if loai == 'hc' else (h + a - m)
    return sum((x > 0) - (x < 0) for x in map(f, moc)) / len(moc) * (1 if side == 0 else -1)


def lai(kq, odds):
    return kq * (odds - 1) if kq > 0 else kq


# ---------- lượt chốt T−20 ----------
def doc_bx(html, nha):
    """Bảng so giá BetExplorer của một nhà: {mốc: {cửa 0|1: thuộc tính ô}}, mốc chấp tính theo đội nhà."""
    ra = {}
    for td in re.findall(r'<td[^>]*data-odd="[^>]*>', html):
        a = dict(re.findall(r'data-(odd|pos|bookie|oid|bid|bt|sc|hcp|created)="([^"]*)"', td))
        m = re.fullmatch(r'E-[25]-2-0-(-?[\d.]+)-0', a.get('hcp', ''))
        if m and a.get('bookie', '').startswith(nha) and a.get('pos') in ('1', '2') and a.get('odd'):
            ra.setdefault(float(m[1]), {})[int(a['pos']) - 1] = a
    return {m: v for m, v in ra.items() if len(v) == 2}


def chuoi_bx(a, su, da):
    """(phút, giá) của một cửa từ lịch sử (giờ Trung Âu, mới nhất trước) và giá đang có."""
    CET = ZoneInfo('Europe/Prague')

    def phut(ngay, thang, gio, ph):
        t = [dt.datetime(n, thang, ngay, gio, ph, tzinfo=CET) for n in (da.year - 1, da.year, da.year + 1)]
        return min(((x - da).total_seconds() / 60 for x in t), key=abs)
    x = []
    for r in su or []:
        d, g = r['date'].split()
        x.append((phut(int(d.split('.')[0]), int(d.split('.')[1]), *map(int, g.split(':'))), float(r['odd'])))
    if a.get('created'):
        d, m, _, g, p = map(int, a['created'].split(','))
        x.append((phut(d, m, g, p), float(a['odd'])))
    x.sort(key=lambda y: y[0])
    return [y[0] for y in x], [y[1] for y in x]


def lay_duong(viec, tai=None):
    """{(mã trận, loại): (mốc đọc được, hai cửa)}; viec: {giải: [kèo chấp bàn, Tài/Xỉu bàn]}. Lỗi một trận không ảnh hưởng trận khác."""
    from rules import gia_chay as GC
    tai, het, ra = tai or GC._tai, time.time() + HAN, {}
    ex = ThreadPoolExecutor(8)

    def mot(o, ref, ma):
        html = json.loads(tai(f"match-odds/{ma}/0/{'ah' if o['mk'] == 'hc' else 'ou'}/odds/", ref)).get('odds') or ''
        for nha in GC.NHA_CAI:
            b = doc_bx(html, nha)
            m = min(b, key=lambda x: abs(x - o['line']), default=None)
            if m is None or abs(m - o['line']) > GAN_MOC:
                continue
            hai = []
            for a in (b[m][0], b[m][1]):
                su = json.loads(tai('archive-odds/' + '/'.join(a[t] for t in ('oid', 'bid', 'bt', 'sc', 'hcp')) + '/', ref)) if 'oid' in a else []
                hai.append(chuoi_bx(a, su, utc(o['kick'])))
            if all(x[0] for x in hai):
                return m, hai
        return None

    def giai_(giai, ds):
        ls = re.findall(r'href="/(football/[^"]+/([A-Za-z0-9]{8})/)"[^>]*>\s*<span>([^<]+)</span>\s*-\s*<span>([^<]+)</span>', tai(f'football/{GC.BE[giai]}/fixtures/'))
        viec_ = []
        for o in ds:
            k = GC._ghep(o['lab'].replace(' (Khách)', '').split(' (Nhà) – '), [d[2:] for d in ls])
            if k is not None:
                viec_.append((o, *ls[k][:2]))
        return viec_
    try:
        buoc = [ex.submit(giai_, g, ds) for g, ds in viec.items()]
        con = []
        for f in buoc:
            try:
                con += [(x[0], ex.submit(mot, *x)) for x in f.result(max(.1, het - time.time()))]
            except Exception as exc:
                print(f'Đường giá: chưa mở được lịch giải – {type(exc).__name__}', file=sys.stderr)
        for o, f in con:
            try:
                if x := f.result(max(.1, het - time.time())):
                    ra[o['mid'], o['mk']] = x
            except Exception as exc:
                print(f"Đường giá: chưa có {o['lab'][:40]} {o['mk']} – {type(exc).__name__}", file=sys.stderr)
    finally:
        ex.shutdown(wait=False, cancel_futures=True)
    return ra


def xet_duong(hai, z):
    """Cú nhảy lớn nhất từ T−90 tới lúc z, tính cho cửa 0: {n, nhay, phut, con, ngay}. n: 've' | 'nguoc' | 'quay' | 'yen'."""
    d, z = {'pinnacle': hai}, int(z)
    nay = kha_nang(d, z)
    if nay is None:
        return None
    c = [(abs(a - b), t, a - b, b) for t in range(min(KHUNG[0], z), z + 1) if None not in (a := kha_nang(d, t), b := kha_nang(d, t - CUA_SO))]
    dau = next((q for t in (-1440, -720, -360) if (q := kha_nang(d, t)) is not None), None)
    r = dict(n='yen', ngay=None if dau is None else round(nay - dau, 1))
    if c and max(c)[0] >= NHAY:
        _, t, nhay, goc = max(c)
        con = (nay - goc) * (1 if nhay > 0 else -1)
        r.update(nhay=round(nhay, 1), phut=t, con=round(nay - goc, 1), n='quay' if con < GIU else 've' if nhay > 0 else 'nguoc')
    if r['n'] in ('yen', 'quay') and abs(r['ngay'] or 0) >= TROI:           # không có cú nhảy còn giữ nhưng cả ngày đã trôi xa
        r.update(n='ve' if r['ngay'] > 0 else 'nguoc', troi=True)
    return r


def gan(keo, lay=lay_duong, nay=None):
    """Gắn o['duong_gia'] cho kèo chấp bàn, Tài/Xỉu bàn của lượt chốt, tính theo cửa đã chọn. Lỗi mạng không làm hỏng lượt chốt; không đụng trường khác."""
    nay, viec = nay or time.time(), {}
    for o in keo:
        o.pop('duong_gia', None)
        if o.get('mk') in LOAI and o.get('kick') and o.get('mid') and o.get('side') in (0, 1) and o.get('line') is not None and utc(o['kick']).timestamp() > nay:
            viec.setdefault(o['tab'], []).append(o)
    try:
        D = lay(viec) if viec else {}
        for o in keo:
            if o.get('side') in (0, 1) and (x := D.get((o.get('mid'), MUON.get(o.get('mk'), o.get('mk'))))):
                z = (nay - utc(o['kick']).timestamp()) / 60
                r = xet_duong(x[1] if o['side'] == 0 else x[1][::-1], z)
                if r:
                    o['duong_gia'] = dict(r, moc=x[0], ct=cau_truc({x[0]: {'pinnacle': x[1]}}, x[0], o['side'], t=z))
    except Exception as exc:
        print(f'Đường giá: chưa đo được – {type(exc).__name__}', file=sys.stderr)
    return keo


_d = lambda x: f'{abs(x):.1f}'.replace('.', ',')
_g = lambda x: f'{x:.3f}'.rstrip('0').replace('.', ',') if round(x, 2) != x else f'{x:.2f}'.replace('.', ',')


def _gio(o, phut):
    return f"{utc(o['kick']).astimezone(BD.QB2.VN) + dt.timedelta(minutes=phut):%H:%M}"


def nhan(o):
    """(nhãn, nghĩa, nên làm gì) của một kèo."""
    r, g, b = o.get('duong_gia'), o.get('gia_tt') or {}, o.get('bd')
    tu = f"từ {_g(g['min'])}" if g.get('min') else ''
    if not r and b:                                                     # góc và kèo thiếu lịch sử: chỉ biết giá lúc phân tích và lúc chốt ở bốn nhà
        r = dict(n='yen' if abs(b['chay']) < NHAY or 2 * b['cung'] <= b['nha'] else 've' if b['chay'] > 0 else 'nguoc', tu=1)
    if not r:
        return '⚪ CHƯA ĐO ĐƯỢC', 'loại kèo này không có lịch sử giá từng phút' if o.get('mk') not in (*LOAI, *MUON) else 'chưa lấy được lịch sử giá', 'coi như không có nhãn này, xem tier, R và các dòng khác'
    luc = f"cả ngày giá trôi {_d(r['ngay'])} điểm, không phải một cú nhảy" if r.get('troi') else f"lúc {_gio(o, r['phut'])} giá nhảy {_d(r['nhay'])} điểm" if r.get('phut') is not None else f"từ lúc phân tích tới giờ giá đổi {_d(b['chay'])} điểm, {b['cung']}/{b['nha']} nhà cùng chiều" if r['n'] != 'yen' else ''
    if r['n'] == 've':
        if g.get('dat'):
            return '🟢 VỀ PHÍA MÌNH, CÒN GIÁ', f"{luc}, thị trường nghiêng về kèo này mà {g['nha']} vẫn trả {_g(g['gia'])}", f"vào sớm ở nhà đó theo đúng R, vì nhà chậm giá hay hạ trong 15 phút. Dưới {_g(g['min'])} thì thôi"
        return '🟡 VỀ PHÍA MÌNH, ĐÃ TRỄ GIÁ' if g.get('dat') is False else '🟡 VỀ PHÍA MÌNH', f'{luc}, thị trường nghiêng về kèo này' + (', nhưng giá đã tính xong tin đó' if g.get('dat') is False else ', chưa so được giá các nhà'), (f'chỉ vào ở nhà còn trả {tu}' if tu else 'chỉ vào khi giá chưa thấp hơn lúc phân tích') + ', không đuổi giá thấp hơn'
    if r['n'] == 'nguoc':
        return '🟠 NGƯỢC KÈO MÌNH', f'{luc}, thị trường nghiêng sang cửa kia, thường do đội hình', 'đọc lại ai vắng. Bên mình mất người quan trọng thì bỏ hoặc vào nhẹ, không rõ lý do thì đừng tăng tiền'
    if r['n'] == 'quay':
        return '⚪ NHẢY RỒI TRẢ LẠI', f'{luc} rồi quay về gần chỗ cũ, coi như chưa có tin mới', 'vào theo tier và R' + (f', ở nhà trả {tu}' if tu else '')
    return '⚪ ĐỨNG YÊN', 'từ lúc phân tích tới giờ giá gần như không đổi' if r.get('tu') else '90 phút qua không có cú nhảy nào, thị trường chưa có tin mới', 'vào theo tier và R' + (f', ở nhà trả {tu}' if tu else '')


def _them(o):
    """Phần số ghi kèm: cả ngày giá dịch bao nhiêu, cấu trúc đỉnh đáy, đọc ở mốc nào."""
    r, v = o.get('duong_gia'), []
    huong = lambda x: 'gần như không đổi' if abs(x) < 1 else f"{'về phía mình' if x > 0 else 'ngược mình'} {_d(x)} điểm"
    if r:
        if r['ngay'] is not None and not r.get('troi'):
            v.append(f"cả ngày {huong(r['ngay'])}")
        v.append('đỉnh đáy 24 giờ ' + {1: 'thuận kèo', -1: 'ngược kèo'}.get(r['ct'], 'chưa rõ hướng'))
        if o['mk'] in MUON:
            v.append('đọc theo kèo cả trận')
        elif abs(r['moc'] - float(o['line'])) > .01:
            v.append(f"đọc ở mốc gần nhất {_g(r['moc']) if o['mk'] == 'tot' else 'chấp ' + _g(abs(r['moc']))}")
    return f" ({'; '.join(v)})" if v else ''


def tin(keo):
    """Một dòng cho MỖI kèo tier B trở lên, chép ngay dưới kèo."""
    ra = []
    for o in keo:
        try:
            if o.get('t') in BD.AB and o.get('odds') and o.get('kick'):
                a, b, c = nhan(o)
                ra.append(f"{TEN_KEO} {o['tab']}{o['row']} {o['time']} {o['lab'][:38]} {BD.DT.cua(o)} • tier {o['t']}: {a}: {b}{_them(o)}. Nên làm: {c}.")
        except Exception as exc:
            print(f'Đường giá: chưa viết được dòng – {type(exc).__name__}', file=sys.stderr)
    return ra


def gia_cham(o, kho=None):
    """Nhà còn giá chậm ở phía cú nhảy, theo bảng giá lúc chốt đã giữ: (giá, nhà, giá tối thiểu) | (None, None, giá tối thiểu) | None."""
    f = (kho or BD.KHO) / 'anh' / f"{o['mid']}.json"
    anh = json.loads(f.read_text(encoding='utf-8')) if f.exists() else []
    if not anh or anh[-1]['luot'] != 'chot':
        return None
    lay = lambda n: next((g for m, g in (anh[-1]['gia'].get(n, {}).get(o['mk']) or {}).items() if abs(float(m) - float(o['line'])) < .01 and all(g)), None)
    p, cua = lay('Pinnacle'), o['side'] if o['duong_gia']['con'] > 0 else 1 - o['side']
    if not p:
        return None
    toi = math.ceil(100 * LOI * sum(p) / p[1 - cua] - 1e-9) / 100
    c = max(((g[cua], n) for n in anh[-1]['gia'] if n not in ('Pinnacle', 'bet365') and (g := lay(n))), default=None)
    return (*(c if c and c[0] >= toi else (None, None)), toi)


def muc_tin(keo, so=None, kho=None):
    """Mục riêng cuối tin chốt: cú nhảy của mọi trận trong lượt (kể cả trận không có kèo tier B trở lên) và tiến độ sổ."""
    ds = sorted((o for o in keo if o.get('mk') in LOAI and o.get('kick') and o.get('odds')), key=lambda o: (utc(o['kick']), o['lab'], o['mk']))
    if not ds:
        return []
    ten = lambda o: o['lab'].replace(' (Nhà)', '').replace(' (Khách)', '')
    ra, yen, thieu = [TEN, 'Nhãn chỉ nói giá vừa đi đâu và còn tốt hay đã trễ, không nói kèo sẽ thắng hay thua.'], [], []
    for o in ds:
        r = o.get('duong_gia')
        loai = 'kèo chấp' if o['mk'] == 'hc' else 'Tài/Xỉu'
        if not r or r.get('nhay') is None:
            (yen if r else thieu).append((ten(o), loai))
            continue
        dau = f"• {o['time']} {ten(o)}, {loai}: lúc {_gio(o, r['phut'])} giá nhảy {_d(r['nhay'])} điểm về "
        cua = lambda s: BD.DT.cua(dict(o, side=s))
        if r['n'] == 'quay' or r.get('troi'):
            ra.append(dau + f"{cua(o['side'] if r['nhay'] > 0 else 1 - o['side'])} rồi trả lại.")
            continue
        try:
            c = gia_cham(o, kho)
        except Exception:
            c = None
        ra.append(dau + cua(o['side'] if r['con'] > 0 else 1 - o['side']) + '. ' + ('Chưa so được giá các nhà.' if not c else
                  f'Còn nhà chậm giá: {c[1]} trả {_g(c[0])}, vào từ {_g(c[2])}.' if c[0] else f'1xBet, Stake không còn trả đủ {_g(c[2])}, vào bây giờ là trễ.'))
    for dau, v in (('• Không có cú nhảy: ', yen), ('• Chưa có lịch sử giá: ', thieu)):
        if v:                                                           # trận đủ cả hai loại kèo thì chỉ ghi tên trận
            ra.append(dau + '; '.join(t if len(x) > 1 else f'{t} ({x[0]})' for t in dict.fromkeys(t for t, _ in v) if (x := [b for a, b in v if a == t])) + '.')
    return ra + ['Sổ kèo giấy (máy lập sau trận từ giá năm nhà). ' + tien_do(so if so is not None else doc_so())]


# ---------- sổ ----------
def _lap(giai, ds, goi=BD.goi, kho=BD.KHO):
    from khuon import fotmob as FM
    o = ds[0]
    ten = (*o['lab'].replace(' (Khách)', '').split(' (Nhà) – '), o['kick'])
    fid = BD.tim(BD.lich(giai, goi, kho), *ten) or BD.tim(BD.lich(giai, goi, kho, moi=True), *ten)
    if not fid:
        raise RuntimeError('OddsPapi không có trận này')
    tho = {}
    for nhom in (('pinnacle', '1xbet', 'stake'), ('sbobet', 'singbet', 'betano')):
        tho.update(goi('historical-odds', fixtureId=fid, bookmakers=','.join(nhom)).get('bookmakers') or {})
    return mot_tran(ds, doc_gia(tho, BD.ma_keo(goi, kho), o['kick']), ti_so(FM.tran(o['identity'][1])))


def ti_so(tran):
    """Tỉ số 90 phút, cùng cách lượt chấm (khuon/ket_qua.py)."""
    from khuon import nap as N
    h = tran['header']
    ngan = str(((h.get('status') or {}).get('reason') or {}).get('short') or '').upper()
    ft = N.ty_so_ky(tran, 90) if ngan in ('AET', 'ET') or 'PEN' in ngan else tuple(int(t['score']) for t in h['teams'])
    if not ft:
        raise RuntimeError('chưa có tỉ số 90 phút')
    return ft


def mot_tran(ds, gia, ft):
    if not any('pinnacle' in d for v in gia.values() for d in v.values()):
        raise RuntimeError('chưa có lịch sử giá Pinnacle')
    giay = []
    for loai, v in gia.items():
        if x := keo_pha_vo(v):
            x['kq'] = cham(loai, x['line'], x['side'], ft)
            giay.append(dict(mk=loai, **x, lai=round(lai(x['kq'], x['odds']), 3)))
    may = [dict(mk=o['mk'], line=o['line'], side=o['side'], odds=o['odds'], t=o['t'], kq=o['res'], ct=c, dg=(o.get('duong_gia') or {}).get('n')) for o in ds
           if o['mk'] in LOAI and None not in (o.get('line'), o.get('side'), o.get('odds')) and (c := cau_truc(gia.get(o['mk'], {}), float(o['line']), o['side'])) is not None]
    return dict(ft=list(ft), giay=giay, may=may)


def doc_so():
    return json.loads(SO.read_text(encoding='utf-8')) if SO.exists() else {}


def noi(so, dong, lap=_lap):
    nhom = {}
    for o in dong:
        if TU <= BD.QB2.ngay_vn(o['kick']) <= DEN and o.get('res'):
            nhom.setdefault(o['mid'], []).append(o)
    for mid, ds in nhom.items():
        if mid not in so:
            try:
                so[mid] = dict(tab=ds[0]['tab'], lab=ds[0]['lab'], kick=ds[0]['kick'], **lap(ds[0]['tab'], ds))
            except Exception as exc:
                print(f"Phá vỡ giá: chưa lập được {ds[0]['lab']} – {exc if isinstance(exc, RuntimeError) else type(exc).__name__}", file=sys.stderr)
    return so


def nap(thu_muc=None):
    so, dong = doc_so(), []
    cu = len(so)
    for f in sorted(Path(thu_muc or ROOT / 'results').glob('ket_qua_*.json')):
        q = json.loads(f.read_text(encoding='utf-8'))
        if isinstance(q, dict) and str(q.get('ngay')) >= '2027-01-01':
            dong += q.get('keo') or []
    noi(so, dong)
    if len(so) != cu:
        SO.write_text(json.dumps(so, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    return so


# ---------- báo ----------
def khoang(nhom, lan=3000):
    """Trung bình và khoảng 95% lấy mẫu lại theo trận; nhom: danh sách các số của từng trận."""
    rng, tb = random.Random(1), lambda v: sum(map(sum, v)) / max(1, sum(map(len, v)))
    x = sorted(tb(rng.choices(nhom, k=len(nhom))) for _ in range(lan))
    return tb(nhom), x[int(.025 * lan)], x[int(.975 * lan)]


def tien_do(so):
    tran = sorted(so.values(), key=lambda r: (utc(r['kick']), r['lab']))
    nhom, n = [], 0
    for r in tran:
        v = [k for k in r['giay'] if k['dong'] is not None][:DU - n]
        n += len(v)
        if v:
            nhom.append(v)
    keo = [k for v in nhom for k in v]
    p = BD.QB2._so
    s = f'Tới nay: {n}/{DU} kèo giấy, {len(so)} trận'
    if keo:
        s += (f"; {sum(k['lai'] > 0 for k in keo)} ăn, {sum(k['lai'] < 0 for k in keo)} thua, {p(sum(k['lai'] for k in keo))}R; giá vào hơn giá sát giờ {p(st.mean(k['dong'] for k in keo))}%; "
              f"nhà cái hạ giá ngay sau đó {sum(k['ha'] for k in keo)}/{n} kèo")
    for ten, c in (('thuận', 1), ('ngược', -1)):
        v = [BD.LAI[k['kq']](k['odds']) for r in tran for k in r['may'] if k['ct'] == c and k['kq'] in BD.LAI]
        if v:
            s += f"\nKèo máy có cấu trúc giá {ten}: {len(v)} kèo, {p(sum(v))}R"
    v = {n: [BD.LAI[k['kq']](k['odds']) for r in tran for k in r['may'] if k.get('dg') == n and k['kq'] in BD.LAI] for n in ('ve', 'nguoc', 'quay', 'yen')}
    if any(v.values()):
        s += '\nTheo nhãn ĐƯỜNG GIÁ lúc chốt: ' + ', '.join(f"{t} {len(v[n])} kèo {p(sum(v[n]))}R" for n, t in (('ve', 'về phía mình'), ('nguoc', 'ngược'), ('quay', 'trả lại'), ('yen', 'đứng yên')) if v[n])
    if n < DU:
        return s
    g, l = khoang([[k['dong'] for k in v] for v in nhom]), khoang([[k['lai'] for k in v] for v in nhom])
    dat = g[1] > 0 and l[0] > 0
    return (f'ĐỦ {DU} KÈO PHÁ VỠ GIÁ, BÁO NAM:\n{s}\nGiá vào so với giá sát giờ {p(g[0])}% (khoảng 95% {p(g[1])} tới {p(g[2])}); lãi mỗi kèo {p(l[0])}R ({p(l[1])} tới {p(l[2])}).\n'
            + ('ĐẠT: xét bước tiếp theo, thử bắt giá thật lúc ra đội hình.' if dat else 'CHƯA ĐẠT: dừng, không áp.'))


if __name__ == '__main__':
    s_ = nap()
    print(TEN, tien_do(s_), sep='\n')
