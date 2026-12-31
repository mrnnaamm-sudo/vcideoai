"""QUANT B • CHẠY THỬ, PHẦN MỞ RỘNG (Nam 28/12/2026 14:31–15:06; trận từ 29/12/2026 tới khi đủ 150 kèo, chậm nhất 30/06/2027 giờ VN) – chạy trên giấy.

TỪ TRẬN 31/12/2026 (Nam 30/12 15:11 "ok làm đi"): kèo T−20 trong tin là cách so giá 18 nhà ở rules/quant_b3.py, có sổ 150 kèo riêng. Cách dưới đây giữ
nguyên luật, ghi SỔ NGẦM để so hai cách, không hiện trong tin chốt, không cộng RR của tab. Bản dự kiến lúc phân tích, kèo rung và tab Sheet vẫn ở tệp này.
CHỈ đo và hiện trong mục 'QUANT B • CHẠY THỬ' cuối tin: KHÔNG đổi tier, R đề xuất, Ưu tiên, kèo trong tin, A1, không gửi app,
không ghi 9 tab kèo. Phần cũ (rules/quant_b.py: 150 kèo chấp bàn, máy so với giá sát giờ) giữ nguyên luật, đếm riêng.
Đủ 10 loại kèo, mọi giải kể cả La Liga; bỏ kèo thẻ. Luật khóa 28/12/2026, không chỉnh giữa chừng:
  • VÀO KÈO lúc chốt T−20, khi đã có đội hình chính thức. Lượt phân tích chỉ hiện bản dự kiến, không vào sổ.
  • Giá hợp lý (xác suất công bằng) theo từng nhóm:
      1. chấp bàn, Tài/Xỉu bàn cả trận: giá Pinnacle đã bỏ tiền lời của nhà cái, đúng mốc đó.
      2. BTTS, chấp bàn hiệp 1, Tài/Xỉu bàn hiệp 1: nửa giá Pinnacle của chính kèo, nửa suy từ giá cả trận (Dixon–Coles,
         hiệu chỉnh trên 35.448 trận 2019–2026).
      3. góc cả trận, góc từng đội, chấp góc: nửa giá Pinnacle, nửa mô hình góc (góc và cú sút 15 trận + giá bàn, học trên
         38.967 trận).
      4. góc hiệp 1: nửa giá Pinnacle, nửa máy hiện tại, chỉ ở mốc máy đã chấm.
  • Giá vào: soi MỌI mốc, hai cửa, của Pinnacle, 1xBet, Stake; lấy giá cao nhất. Mỗi trận mỗi loại tối đa một kèo, EV cao nhất và từ 2%.
    Từ 30/12/2026 không vào ở bet365: nguồn giá ghi tên 'bet365.us' và chỉ khớp 12/30 mốc với nguồn khác. Sổ lúc đó chưa có kèo nào ở nhà này.
    Chỉ mốc Pinnacle đang mở, giá hợp lý 40–60% (vùng đã thử trên trận cũ). Nhà khác lệch Pinnacle quá 5 điểm ở mốc đó, hoặc mốc đó lạc quá 3 điểm so với
    các mốc còn lại của chính nhà đó, thì coi là giá cũ chưa sửa, không lấy.
  • Tuổi giá (Nam 29/12/2026 02:04, từ lượt chốt sau đó): trang Pinnacle công khai có thể cũ tới 15 phút trong khi nhà khác gần như không trễ. Lúc
    chốt, giá Pinnacle cũ quá 3 phút thì chưa vào: lệnh cho-gia đợi bản mới rồi soi lại cả bốn nhà, chậm nhất T−18; không kịp thì không vào, không
    tính vào 150 kèo. T−18 vì bản lấy muộn hơn sẽ còn giữ tới giờ đá, làm hỏng ảnh giá sát giờ. Kèo khóa trước quy định này giữ nguyên.
  • Mỗi kèo 1R trên giấy. Xét mỗi nhóm ĐÚNG MỘT LẦN, khoảng 98,75% vì có bốn nhóm, lấy mẫu lại theo trận, cận dưới trên 0 mới ĐẠT.
    Nhóm 1: 50 kèo đầu, đo giá vào so với giá hợp lý Pinnacle sát giờ đá (số này ít dao động nên 50 kèo đủ đọc).
    Nhóm 2–4: 150 kèo đầu, đo bằng lãi lỗ thật; hết hạn chưa đủ thì là chưa đủ bằng chứng.
  • ĐIỀU KIỆN ĐI TIẾP (Nam 28/12 15:34): 150 kèo tự lọc đầu tiên của mọi nhóm gộp lại, xét ĐÚNG MỘT LẦN. Lãi lỗ dương → báo Nam và trình
    bước tiếp theo; không dương → báo Nam và dừng, không chạy thêm cho tới khi đẹp. Luôn báo kèm khoảng 95% và giá vào so với giá sát giờ,
    vì 150 kèo có lãi vẫn có thể do may. Kết luận từng nhóm ở trên là số phụ.
  • KÈO RUNG CŨNG ĐO ĐỦ 150 (Nam 30/12 06:53): 150 kèo rung đầu tiên đã chấm, xét ĐÚNG MỘT LẦN, cùng cách đọc như trên. Hai bộ 150 riêng vì
    kèo rung tính từ số liệu hiệp 1 và giá live, kèo T−20 tính từ giá các nhà trước trận; gộp thì cách lời che cách lỗ. Bộ nào đủ trước báo trước.
Sổ: results/quant_b2.json (nối lúc chấm, kèo khóa từ bản chốt) → commit cùng hồ sơ ngày.
CLI: python3 -B rules/quant_b2.py            (nối sổ, in tiến độ)
     python3 -B rules/quant_b2.py soi 2026-12-29 [PL,PT]    (soi thử trên hồ sơ ngày, không ghi gì)
     python3 -B rules/quant_b2.py cho-gia 2026-12-29  (ngay sau chot.py: đợi giá Pinnacle mới, soi lại, in lại phần này để đưa vào tin)
     python3 -B rules/quant_b2.py gom [ngày,...]  (sau mỗi lượt phân tích, chốt, kèo rung, chấm: đưa phần của máy này vào kho chung;
                                                  kèm ngày thì soi bổ sung bản dự kiến cho hồ sơ cũ chưa có)
     python3 -B rules/quant_b2.py tab <tệp>    (luồng 03: dựng tab 'Quant B chạy thử' từ kho chung → tools/ghi_sheet_sa.py)
TAB SHEET (Nam 28/12 16:00): ghi sau mỗi lượt, gồm kèo dự kiến, kèo T−20, kèo rung giờ nghỉ, kết quả, RR ngày, RR tuần. Kèo rung lấy từ sổ
results/rung (giá Pinnacle live, giá hợp lý mục 45, EV từ 2%), có bộ 150 kèo riêng; kèo dự kiến không tính RR.
MỘT TAB (Nam 28/12 16:30): phần đo chấp bàn của rules/quant_b.py gộp vào đây, một dòng ở bảng 1 và các dòng 'Chỉ đo giá' ở bảng 4, không tính RR.
"""
import datetime as dt
import difflib
import json
import math
import random
import re
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from khuon import chup_gia, gia_tuoi                                    # noqa: E402
from khuon.dinh_danh import cung_tran, doi_key, utc                     # noqa: E402
from khuon.giai import GIAI                                             # noqa: E402
from rules import do_luong as DL                                        # noqa: E402
from rules import doi_tier as DT                                        # noqa: E402
from rules import quant_b as QB                                         # noqa: E402

TU, DEN, EV_MIN = '2026-12-29', '2027-06-30', 0.02
DU_CHUNG = 150                          # Nam 28/12 15:34: đủ 150 kèo tự lọc, có lời thì mới sang bước tiếp theo
DU_KEO = {1: 50, 2: 150, 3: 150, 4: 150}
KHONG_MUA = ('bet365',)                  # vẫn lấy giá để so, không chọn kèo ở đây
TUOI_MAX, HAN_CHO = 180, 18              # giây giá Pinnacle được cũ lúc chốt; phút trước giờ đá thì thôi đợi bản mới
P_MIN, P_MAX, LECH_MAX, LECH_BANG, THIEU_MAX, PHUT = 0.40, 0.60, 0.05, 0.03, 0.10, 10
SO = ROOT / 'results' / 'quant_b2.json'
TAB, SHEET, SHEET_CU = 'Quant B chạy thử', 212, 211      # 211: tab riêng cũ của phần đo chấp bàn, đã ẩn
VN = dt.timezone(dt.timedelta(hours=7))
NHOM = {'hc': 1, 'tot': 1, 'btts': 2, 'hc_h1': 2, 'tot_h1': 2, 'cor': 3, 'tgn': 3, 'tgk': 3, 'chc': 3, 'h1': 4}
TEN_NHOM = {1: 'Chấp bàn, Tài/Xỉu bàn', 2: 'BTTS, kèo bàn hiệp 1', 3: 'Góc cả trận, góc đội, chấp góc', 4: 'Góc hiệp 1'}
TEN = {'hc': 'chấp bàn', 'tot': 'Tài/Xỉu bàn', 'btts': 'BTTS', 'hc_h1': 'chấp bàn H1', 'tot_h1': 'Tài/Xỉu H1', 'cor': 'góc cả trận',
       'tgn': 'góc đội nhà', 'tgk': 'góc đội khách', 'chc': 'chấp góc', 'h1': 'góc H1'}
CHAP = ('hc', 'hc_h1', 'chc')

# ---------- hệ số đã khóa ----------
RHO, H1 = -0.06, 0.444                  # Dixon–Coles; phần bàn rơi vào hiệp 1
# p = 1/(1+e^−z), z = b0 + b1·logit(p suy từ giá cả trận) + b2·(T − 2,7) + b3·|s| + b4·s; T tổng bàn, s cách biệt (nhà − khách)
HIEU_CHINH = {
    ('btts', 0.5): (0.12968, 0.86858, 0.09176, -0.09996, 0.00694),
    ('tot_h1', 0.5): (0.06428, 0.98111, 0.12009, 0.02915, -0.01106),
    ('tot_h1', 0.75): (0.05014, 0.9796, 0.13756, 0.02163, -0.00874),
    ('tot_h1', 1.0): (0.02198, 0.97009, 0.18809, 0.00573, -0.00448),
    ('tot_h1', 1.25): (-0.0331, 0.93532, 0.17455, -0.01429, 0.00342),
    ('tot_h1', 1.5): (-0.07787, 0.91818, 0.17035, -0.02192, 0.00677),
    ('tot_h1', 1.75): (-0.07736, 0.9608, 0.14802, -0.00913, 0.00503),
    ('tot_h1', 2.0): (-0.06224, 1.00446, 0.13766, 0.01684, -0.00334),
    ('hc_h1', -1.0): (0.12581, 1.10363, 0.06815, -0.00949, -0.00693),
    ('hc_h1', -0.75): (0.11948, 1.09597, 0.01747, -0.00801, -0.00033),
    ('hc_h1', -0.5): (0.08445, 1.09066, -0.00321, 0.03912, -0.02928),
    ('hc_h1', -0.25): (0.04618, 1.08715, -0.00981, 0.03394, -0.02993),
    ('hc_h1', 0.0): (-0.00452, 1.06586, -0.02669, 0.00442, -0.0231),
    ('hc_h1', 0.25): (-0.02419, 1.01323, -0.04052, 0.00013, 0.04653),
    ('hc_h1', 0.5): (-0.02856, 1.00635, -0.04727, 0.00294, 0.05664),
    ('hc_h1', 0.75): (-0.10899, 1.0538, -0.06718, 0.08854, 0.06992),
    ('hc_h1', 1.0): (0.00546, 1.01815, -0.09606, -0.0053, 0.00548),
}
GOC_NHA = (0.7081, 0.19315, 0.14201, 0.00895, 0.09591, 0.18191, -0.03746, 0.04907)
GOC_KHACH = (0.45119, 0.20343, 0.18222, -0.02002, 0.13361, 0.17464, -0.038, 0.07532)
R_TONG, R_DOI, R_HIEU = 80, 12, 7.5     # độ phân tán nhị thức âm; hiệu góc rộng hơn vì hai đội tương quan −0,19


# ---------- xác suất ----------
def _logit(p):
    return math.log(p / (1 - p))


def _an(phan_phoi, moc):
    """Xác suất thắng quy về phần tiền không hoàn, của cửa 'giá trị + mốc > 0'; kèo nửa mốc tách đôi. phan_phoi: {giá trị: p}."""
    w = lo = 0.0
    for m in ((moc - .25, moc + .25) if abs(moc * 2 % 1) > .01 else (moc,)):
        w += sum(p for x, p in phan_phoi.items() if x + m > 1e-9)
        lo += sum(p for x, p in phan_phoi.items() if x + m < -1e-9)
    return w / (w + lo)


def _ti_so(T, s, phan=1.0, G=13):
    """{(nhà, khách): p} Dixon–Coles với tổng bàn T, cách biệt s."""
    a, b = (max((T + s) / 2 * phan, .05), max((T - s) / 2 * phan, .05))
    P = lambda m: [math.exp(-m) * m ** k / math.factorial(k) for k in range(G)]
    A, B = P(a), P(b)
    M = {(i, j): A[i] * B[j] for i in range(G) for j in range(G)}
    for o, h in {(0, 0): 1 - a * b * RHO, (0, 1): 1 + a * RHO, (1, 0): 1 + b * RHO, (1, 1): 1 - RHO}.items():
        M[o] *= h
    t = sum(M.values())
    return {k: v / t for k, v in M.items()}


def _gop(M, f):
    d = {}
    for (i, j), p in M.items():
        d[f(i, j)] = d.get(f(i, j), 0) + p
    return d


def _tim(f, dich, lo, hi):
    """f tăng dần: chia đôi."""
    for _ in range(26):
        g = (lo + hi) / 2
        lo, hi = (g, hi) if f(g) < dich else (lo, g)
    return (lo + hi) / 2


def suy_ban(hc, tot):
    """Tổng bàn T và cách biệt s mà giá cả trận đang nói tới. hc, tot: (mốc, xác suất cửa 1)."""
    T, s = 2.7, 0.0
    for _ in range(4):
        T = _tim(lambda t: _an(_gop(_ti_so(t, max(-t + .2, min(t - .2, s))), lambda i, j: i + j), -tot[0]), tot[1], 1.0, 6.5)
        s = _tim(lambda d: _an(_gop(_ti_so(T, d), lambda i, j: i - j), hc[0]), hc[1], -T + .2, T - .2)
    return T, s


def phu(mk, moc, T, s):
    """BTTS và kèo bàn hiệp 1 suy từ giá cả trận; mốc không có hệ số thì None."""
    b = HIEU_CHINH.get((mk, float(moc)))
    if not b:
        return None
    if mk == 'btts':
        p = sum(v for (i, j), v in _ti_so(T, s).items() if i and j)
    else:
        M = _ti_so(T, s, H1)
        p = _an(_gop(M, lambda i, j: i - j), moc) if mk == 'hc_h1' else _an(_gop(M, lambda i, j: i + j), -moc)
    z = b[0] + b[1] * _logit(min(max(p, .02), .98)) + b[2] * (T - 2.7) + b[3] * abs(s) + b[4] * s
    return 1 / (1 + math.exp(-z))


def _nb(m, r, n=45):
    p = r / (r + m)
    v, ra = p ** r, {}
    for k in range(n):
        ra[k] = v
        v *= (k + r) / (k + 1) * (1 - p)
    return ra


def goc(nha, khach, T, s):
    """Góc kỳ vọng hai đội. nha, khach: {cf, ca, sf, sa} trung bình 15 trận (góc được, góc chịu, sút, bị sút)."""
    def m(b, x, y, s):
        z = (1, math.log(x['cf']), math.log(y['ca']), math.log(x['sf']), math.log(y['sa']), s, abs(s), T)
        return math.exp(sum(u * v for u, v in zip(b, z)))
    return m(GOC_NHA, nha, khach, s), m(GOC_KHACH, khach, nha, -s)


def goc_p(mk, moc, g):
    if mk == 'chc':
        A, B = _nb(g[0], R_HIEU, 40), _nb(g[1], R_HIEU, 40)
        d = {}
        for i, p in A.items():
            for j, q in B.items():
                d[i - j] = d.get(i - j, 0) + p * q
        return _an(d, moc)
    return _an(_nb(sum(g), R_TONG) if mk == 'cor' else _nb(g[mk == 'tgk'], R_DOI), -moc)


# ---------- giá các nhà ----------
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36', 'Accept': 'application/json'}
XBET = {'PL': 88637, 'LL': 127733, 'BL': 96463, 'SA': 110163, 'PT': 3007689, 'NL': 2018750, 'CL': 118587, 'EL': 118593}
XBET_TEN = {'PL': 'England', 'LL': 'Spain', 'BL': 'Germany', 'SA': 'Italy', 'PT': 'Portugal', 'NL': 'Netherlands', 'CL': 'Champions', 'EL': 'Europa'}
STAKE = {'PL': ('england', 'premier-league'), 'LL': ('spain', 'la-liga'), 'SA': ('italy', 'serie-a'), 'PT': ('portugal', 'primeira-liga'),
         'BL': ('germany', 'bundesliga'), 'NL': ('netherlands', 'eredivisie'), 'CL': ('international-clubs', 'uefa-champions-league'),
         'EL': ('international-clubs', 'uefa-europa-league')}
BE = {'PL': 'england/premier-league', 'LL': 'spain/laliga', 'BL': 'germany/bundesliga', 'SA': 'italy/serie-a', 'PT': 'portugal/liga-portugal',
      'NL': 'netherlands/eredivisie', 'CL': 'europe/champions-league', 'EL': 'europe/europa-league', 'J1': 'japan/j1-league'}
STAKE_MA = {'16': 'hc', '18': 'tot', '29': 'btts', '66': 'hc_h1', '68': 'tot_h1', '166': 'cor', '177': 'h1'}

# Tên đội nhà cái viết khác hẳn FotMob (sau khi qua dinh_danh.doi_key); chữ chung không đủ để coi là cùng đội
TEN_KHAC = {'internazionale milano': 'inter', 'sporting clube de portugal': 'sporting cp', 'manchester utd': 'manchester united',
            'ath bilbao': 'athletic club', 'atl madrid': 'atletico madrid', 'dep a coruna': 'deportivo a coruna',
            'deportivo de a coruna': 'deportivo a coruna', 'hamburger': 'hamburger sv', 'rasenballsport leipzig': 'rb leipzig',
            'n e c': 'nec nijmegen', 'nijmegen': 'nec nijmegen', 'b monchengladbach': 'borussia monchengladbach', 'g a eagles': 'go ahead eagles',
            'sittard': 'fortuna sittard', 'psg': 'paris saint germain', 'stade rennais': 'rennes', 'plzen': 'viktoria plzen',
            'din zagreb': 'dinamo zagreb', 'h beer sheva': 'hapoel be er sheva', 'royale union sg': 'union saint gilloise', 'verdy': 'tokyo verdy'}
CHU_CHUNG = {'real', 'city', 'united', 'sporting', 'club', 'sc', 'cd', 'de', 'da', 'ac', 'athletic', 'atletico', 'borussia', 'racing',
             'manchester', 'madrid', 'union', 'sparta', 'dinamo', 'saint', 'fc', 'sv', 'osaka', 'tokyo', 'yokohama', 'milan', 'berlin', 'vitoria'}


def _lay(url, body=None):
    r = urllib.request.Request(url, json.dumps(body).encode() if body else None, dict(UA, **({'Content-Type': 'application/json'} if body else {})))
    with urllib.request.urlopen(r, timeout=8) as f:
        return json.loads(f.read())


def _ghep(ten, ung_vien):
    """Khớp một cặp đội với danh sách của nhà cái (tên viết khác nhau): cả hai đội cùng giống và chỉ một trận hợp nhất."""
    def khoa(n):
        n = doi_key(n)
        return TEN_KHAC.get(n, n)

    def giong(a, b):
        a, b = khoa(a), khoa(b)
        if a == b:
            return 1.0
        x, y = set(a.split()), set(b.split())
        return .9 if (x <= y or y <= x or (x & y) - CHU_CHUNG) else difflib.SequenceMatcher(None, a, b).ratio()
    diem = sorted(((min(giong(ten[0], u[0]), giong(ten[1], u[1])), i) for i, u in enumerate(ung_vien)), reverse=True)
    if not diem or diem[0][0] < .88 or len(diem) > 1 and diem[1][0] == diem[0][0]:
        return None
    return diem[0][1]


def _them(b, mk, moc, cua, gia):
    if gia and gia > 1:
        b.setdefault(mk, {}).setdefault(float(moc) + 0.0, [None, None])[cua] = float(gia)


def doc_xbet(v, b, goc_=False, h1=False):
    """Đọc một bảng GetGameZip của 1xBet vào b = {mã: {mốc: [giá cửa 1, giá cửa 2]}}; mốc chấp ghi theo đội nhà."""
    tong, chap = (('h1', None) if h1 else ('cor', 'chc')) if goc_ else (('tot_h1', 'hc_h1') if h1 else ('tot', 'hc'))
    MA = {17: {9: (tong, 0, 1), 10: (tong, 1, 1)}, 99: {3827: (tong, 0, 1), 3828: (tong, 1, 1)},
          2: {7: (chap, 0, 1), 8: (chap, 1, -1)}, 2854: {3829: (chap, 0, 1), 3830: (chap, 1, -1)}}
    if goc_ and not h1:
        MA |= {15: {11: ('tgn', 0, 1), 12: ('tgn', 1, 1)}, 62: {13: ('tgk', 0, 1), 14: ('tgk', 1, 1)}}
    if not goc_ and not h1:
        MA[19] = {180: ('btts', 0, 0), 181: ('btts', 1, 0)}
    for g in v.get('GE') or ():
        for x in (x for cot in g.get('E') or () for x in cot):
            mk, cua, dau = MA.get(g['G'], {}).get(x['T'], (None, 0, 0))
            if mk and not x.get('B'):
                _them(b, mk, .5 if mk == 'btts' else (x.get('P') or 0) * dau, cua, x.get('C'))
    return b


def gia_xbet(giai, tran):
    """{i: bảng giá} cho các trận [(nhà, khách, giờ UTC)]; mỗi trận tối đa 4 lần gọi."""
    G = 'https://1xbet.com/service-api/LineFeed/'
    ds = _lay(f'{G}Get1x2_VZip?sports=1&champs={XBET[giai]}&count=50&lng=en&mode=4&getEmpty=true').get('Value') or []
    ds = [x for x in ds if XBET_TEN[giai] in str(x.get('L')) and x.get('O1') and x.get('O2') and not x.get('TG')]
    ra = {}
    zip_ = lambda i: _lay(f'{G}GetGameZip?id={i}&lng=en&isSubGames=true&GroupEvents=true&countevents=1000&grMode=4&country=1').get('Value') or {}
    for i, (nha, khach, kick) in enumerate(tran):
        gan = [x for x in ds if abs(x['S'] - utc(kick).timestamp()) <= 3 * 3600]
        k = _ghep((nha, khach), [(x['O1'], x['O2']) for x in gan])
        if k is None:
            continue
        v = zip_(gan[k]['CI'])
        b = doc_xbet(v, {})
        for s in v.get('SG') or ():
            loai, hiep, ten = s.get('TG') or '', s.get('P') or 0, s.get('PN') or ''
            if loai in ('', 'Corners') and (hiep == 1 or loai and not hiep and not ten):
                doc_xbet(zip_(s['CI']), b, goc_=bool(loai), h1=hiep == 1)
        ra[i] = b
    return ra


def gia_stake(giai, tran):
    q = ('query($c:String!,$t:String!,$g:[String!]!){slugTournament(sport:"soccer",category:$c,tournament:$t){fixtureList(type:active,limit:40)'
         '{data{... on SportFixtureDataMatch{startTime competitors{name}}} groups(groups:$g,status:[active]){templates(limit:60){extId '
         'markets(limit:60){status specifiers outcomes{active odds}}}}}}}')
    c, t = STAKE[giai]
    d = _lay('https://stake.com/_api/v1/graphql', dict(query=q, variables=dict(c=c, t=t, g=['goals', 'AsianLines', 'CardsCorners'])))
    return doc_stake(((d.get('data') or {}).get('slugTournament') or {}).get('fixtureList') or [], tran)


def doc_stake(ds, tran):
    ds = [f for f in ds if len((f.get('data') or {}).get('competitors') or ()) == 2]
    ra = {}
    for i, (nha, khach, kick) in enumerate(tran):
        gan = [f for f in ds if abs((parsedate_to_datetime(f['data']['startTime']) - utc(kick)).total_seconds()) <= 3 * 3600]
        k = _ghep((nha, khach), [tuple(c['name'] for c in f['data']['competitors']) for f in gan])
        if k is None:
            continue
        b = ra[i] = {}
        for t in (t for g in gan[k]['groups'] for t in g['templates'] if t['extId'] in STAKE_MA):
            for m in t['markets']:
                moc = re.fullmatch(r'(?:total|hcp)=(-?[\d.]+)', m.get('specifiers') or '')
                mk = STAKE_MA[t['extId']]
                if m['status'] == 'active' and len(m['outcomes']) == 2 and (moc or mk == 'btts'):
                    for cua, o in enumerate(m['outcomes']):
                        if o['active']:
                            _them(b, mk, moc[1] if moc else .5, cua, o['odds'])
    return ra


def doc_365(o, bang_):
    """Đọc các bảng so giá BetExplorer {'ah'|'ou'|'bts': html} của một trận, lấy cột bet365."""
    for loai, h in bang_.items():
        mk = {'ah': 'hc', 'ou': 'tot', 'bts': 'btts'}[loai]
        for r in re.findall(r'<tr[^>]*data-bid="549"[^>]*>(.*?)</tr>', h or '', re.S):
            g = re.findall(r'data-odd="([\d.]+)"', r)
            m = re.search(r'doubleparameter[^>]*>\s*([-+\d., ]+)', r)
            if len(g) == 2 and (m or mk == 'btts'):
                moc = [float(x) for x in m[1].split(',')] if m and mk != 'btts' else [.5]
                for cua in (0, 1):
                    _them(o, mk, sum(moc) / len(moc), cua, float(g[cua]))
    return o


def gia_365(giai, tran):
    G = 'https://www.betexplorer.com'
    lay = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=dict(UA, **{'X-Requested-With': 'XMLHttpRequest'})), timeout=8).read().decode()
    h = lay(f'{G}/football/{BE[giai]}/fixtures/')
    ds = [(n, k, i) for i, n, k in re.findall(r'href="/football/[^"]+/([A-Za-z0-9]{8})/"[^>]*>\s*<span>([^<]+)</span>\s*-\s*<span>([^<]+)</span>', h)]

    def mot(x):
        k = _ghep(x[:2], [d[:2] for d in ds])
        if k is None:
            return {}
        return doc_365({}, {b: json.loads(lay(f'{G}/match-odds/{ds[k][2]}/1/{b}/odds/?lang=en')).get('odds') for b in ('ah', 'ou', 'bts')})
    with ThreadPoolExecutor(3) as ex:
        return {i: b for i, b in enumerate(ex.map(mot, tran)) if b}


def lay_gia(giai, tran):
    """Giá ba nhà cho các trận [(nhà, khách, giờ UTC)] của một giải → ([{nhà cái: bảng}], [nhà cái lỗi]). Tổng cộng không quá 45 giây."""
    def pin():
        luc, T = dt.datetime.now(dt.timezone.utc), gia_tuoi.doc(giai, tran)
        ds = [t for n in sorted({ngay_vn(k) for *_, k in tran}) for t in chup_gia.anh(giai, n, luc, T)]
        ra = {}
        for i, x in enumerate(tran):
            t = next((t for t in ds if cung_tran(*x, t['nha'], t['khach'], t['start'])), None)
            if t:
                ra[i] = {mk: {float(m[0]): [m[1], m[2]] for m in v} for mk, v in t['gia'].items() if mk in NHOM}
                ra[i]['chinh'] = {mk: float(m[0]) for mk, v in t['gia'].items() for m in v if m[3]}
                ra[i]['moc'] = t['moc']
        return ra
    viec = {'Pinnacle': pin}
    if giai in XBET:
        viec['1xBet'] = lambda: gia_xbet(giai, tran)
    if giai in STAKE:
        viec['Stake'] = lambda: gia_stake(giai, tran)
    if giai in BE:
        viec['bet365'] = lambda: gia_365(giai, tran)
    ex = ThreadPoolExecutor(len(viec))
    cho, het, ra, loi = {k: ex.submit(f) for k, f in viec.items()}, time.time() + 45, [{} for _ in tran], []
    for k, f in cho.items():
        try:
            for i, b in f.result(timeout=max(.1, het - time.time())).items():
                ra[i][k] = b
        except Exception:
            loi.append(k)
    ex.shutdown(wait=False, cancel_futures=True)
    return ra, loi


# ---------- soi kèo ----------
def ngay_vn(kick):
    return utc(kick).astimezone(VN).date().isoformat()


def phong_do(o, thu_muc=None):
    """Trung bình góc và cú sút 15 trận của hai đội, đọc tệp phong độ của lượt phân tích; thiếu dưới 5 trận thì None."""
    n = ngay_vn(o['kick'])
    f = Path(thu_muc or ROOT / 'results') / f"phong_do_{o['tab']}_{n[8:]}-{n[5:7]}.json"
    if not f.exists():
        return None
    dong, ra = json.loads(f.read_text(encoding='utf-8')), []
    for doi in o['lab'].replace(' (Khách)', '').split(' (Nhà) – '):
        x = []
        for r in dong:
            sut = re.fullmatch(r'(\d+)–(\d+)', str(r[21])) if len(r) > 21 else None
            if r[1] == f"{doi} • {o['lab']}" and re.fullmatch(r'\d\d/\d\d/\d{4}', str(r[2])) and sut and all(isinstance(v, (int, float)) for v in r[12:14]):
                x.append((r[12], r[13], int(sut[1]), int(sut[2])))
        if len(x) < 5:
            return None
        ra.append(dict(zip(('cf', 'ca', 'sf', 'sa'), (max(sum(c) / len(x), .5) for c in zip(*x)))))
    return ra


def _cong_bang(g):
    return (1 / g[0]) / (1 / g[0] + 1 / g[1]) if g and g[0] and g[1] else None


def cong_bang(gia, may_h1=None, pd=None):
    """{mã: {mốc: (giá hợp lý cửa 1, riêng Pinnacle)}} ở mọi mốc Pinnacle đang mở mà nhóm đó có đủ số liệu."""
    P = gia.get('Pinnacle') or {}
    chinh = P.get('chinh') or {}
    pin = {mk: {m: _cong_bang(g) for m, g in P.get(mk, {}).items() if _cong_bang(g)} for mk in NHOM}
    T = s = g = None
    if chinh.get('hc') in pin['hc'] and chinh.get('tot') in pin['tot']:
        T, s = suy_ban((chinh['hc'], pin['hc'][chinh['hc']]), (chinh['tot'], pin['tot'][chinh['tot']]))
        g = goc(*pd, T, s) if pd else None
    ra = {}
    for mk, moc in pin.items():
        for m, p in moc.items():
            if NHOM[mk] == 1:
                rieng = p
            elif NHOM[mk] == 2:
                rieng = phu(mk, m, T, s) if T else None
            elif NHOM[mk] == 3:
                rieng = goc_p(mk, m, g) if g else None
            else:
                rieng = may_h1[1] if may_h1 and may_h1[0] == m else None
            if rieng is not None:
                ra.setdefault(mk, {})[m] = ((p + rieng) / 2, p)
    return ra


def soi(gia, may_h1=None, pd=None):
    """Soi mọi loại, mọi mốc, mọi nhà: {'chon': [kèo], 'xet': {mã: [mốc chính, giá hợp lý, riêng Pinnacle]}, 'thieu': [mã]}."""
    cb = cong_bang(gia, may_h1, pd)
    chinh = (gia.get('Pinnacle') or {}).get('chinh') or {}
    chon, xet, thieu = [], {}, []
    for mk in NHOM:
        if not cb.get(mk):
            thieu.append(mk)
            continue
        m0 = chinh.get(mk) if chinh.get(mk) in cb[mk] else min(cb[mk], key=lambda m: abs(cb[mk][m][1] - .5))
        xet[mk] = [m0, *(round(x, 5) for x in cb[mk][m0])]
        lech = {nha: sorted(_cong_bang(g) - cb[mk][m][1] for m, g in b.get(mk, {}).items() if m in cb[mk] and _cong_bang(g)) for nha, b in gia.items()}
        tot = None
        for m, (p, pin) in cb[mk].items():
            for nha, b in gia.items():
                if nha in KHONG_MUA:
                    continue
                g = b.get(mk, {}).get(m)
                rieng = _cong_bang(g)
                if rieng is None or abs(rieng - pin) > LECH_MAX:        # thiếu một cửa hoặc lệch quá: không tin mốc này của nhà đó
                    continue
                if len(lech[nha]) > 2 and abs(rieng - pin - lech[nha][len(lech[nha]) // 2]) > LECH_BANG:      # bậc giá gãy
                    continue
                for cua in (0, 1):
                    q = p if cua == 0 else 1 - p
                    ev = q * g[cua] - 1
                    if P_MIN <= q <= P_MAX and ev >= EV_MIN and (tot is None or ev > tot['ev']):
                        tot = dict(mk=mk, side=cua, line=m, odds=g[cua], nha=nha, p=round(q, 5), pin=round(pin if cua == 0 else 1 - pin, 5), ev=round(ev, 5))
        if tot:
            chon.append(tot)
    return dict(chon=sorted(chon, key=lambda k: -k['ev']), xet=xet, thieu=thieu)


def trong_dot(o):
    return o.get('mk') == 'hc' and o.get('kick') and o.get('mid') and TU <= ngay_vn(o['kick']) <= DEN


def quet(keo, lay=lay_gia, thu_muc=None, bang=None):
    """Soi mọi trận trong danh sách kèo: {mid: kết quả soi + nhà cái có giá}. Trận đã đá thì bỏ. bang (dict): nhận thêm bảng giá gốc {mid: (giá, tuổi giá Pinnacle)}."""
    luc = dt.datetime.now(dt.timezone.utc)
    hc = [o for o in keo if trong_dot(o) and (utc(o['kick']) > luc or lay is not lay_gia)]
    h1 = {}
    for o in keo:
        if o.get('mk') == 'h1' and o.get('odds') and o.get('ev') is not None and o.get('line') is not None:
            p = (1 + o['ev']) / o['odds']
            h1[o['mid']] = (float(o['line']), p if o['side'] == 0 else 1 - p)
    ra = {}
    for giai in sorted({o['tab'] for o in hc}):
        ds = [o for o in hc if o['tab'] == giai]
        gia, loi = lay(giai, [(*o['lab'].replace(' (Khách)', '').split(' (Nhà) – '), o['kick']) for o in ds])
        nay = dt.datetime.now(dt.timezone.utc)
        for o, g in zip(ds, gia):
            ra[o['mid']] = dict(soi(g, h1.get(o['mid']), phong_do(o, thu_muc)), nha=[k for k in g if g[k]], loi=loi, luc=f'{nay:%Y-%m-%dT%H:%M:%SZ}')
            if moc := (g.get('Pinnacle') or {}).get('moc'):
                ra[o['mid']]['tuoi'] = max(0, round((nay - utc(moc)).total_seconds()))
            if bang is not None:
                bang[o['mid']] = (g, ra[o['mid']].get('tuoi'))
    return ra


def cu(q):
    """Giá Pinnacle lúc soi đã cũ quá mức cho vào kèo (bản không ghi tuổi là bản khóa trước 29/12 02:04, giữ nguyên)."""
    return (q.get('tuoi') or 0) > TUOI_MAX


def loc_cu(q):
    """Lượt chốt: giá Pinnacle cũ thì không vào kèo nào, giữ các kèo đó ở bo_cu để biết đã bỏ gì."""
    return dict(q, chon=[], bo_cu=q['chon']) if cu(q) else q


def gan(keo, chot=True):
    """Gắn kết quả soi vào dòng chấp bàn của từng trận để hồ sơ ngày giữ lại . Lỗi ở đây không được làm hỏng lượt chốt."""
    from rules import bien_dong as BD, gia_toi_thieu as GTT             # hai tệp đó nạp quant_b2 nên chỉ nạp ngược lúc cần
    bang = {}
    try:
        q = quet(keo, bang=bang)
        for o in keo:
            if o.get('mk') == 'hc' and o.get('mid') in q:
                o['qb2'] = dict(loc_cu(q[o['mid']]) if chot else q[o['mid']], chot=chot)
    except Exception as exc:
        print(f'Quant B mở rộng: chưa soi được – {exc}', file=sys.stderr)
    GTT.gan(keo, bang)                                                  # giá tối thiểu (Nam 29/12): dùng lại đúng bảng giá vừa lấy, không gọi mạng thêm
    BD.giu(keo, bang, 'chot' if chot else 'phan_tich')                  # biến động giá (Nam 30/12): giữ bảng giá, so với lúc phân tích


def cho_gia(tep, ngu=time.sleep, doc=gia_tuoi.doc, quet_=None):
    """Sau lượt chốt: trận nào giá Pinnacle còn cũ thì đợi bản mới (chậm nhất T−18) rồi soi lại bốn nhà, ghi vào hồ sơ ngày. Trả về hồ sơ."""
    def nap_():
        return json.loads(tep.read_text(encoding='utf-8'))

    def luu(kq):                                                        # đọc lại ngay trước khi ghi để không đè việc khác trên hồ sơ
        hs = nap_()
        for o in hs:
            if o.get('mk') == 'hc' and o.get('mid') in kq:
                o['qb2'] = dict(kq[o['mid']], chot=True)
        tep.write_text(json.dumps(hs, ensure_ascii=False, default=str), encoding='utf-8')
    hs, han = nap_(), lambda o: utc(o['kick']).timestamp() - 60 * HAN_CHO
    con = {o['mid']: o for o in hs if trong_dot(o) and (o.get('qb2') or {}).get('chot') and cu(o['qb2']) and time.time() < utc(o['kick']).timestamp()}
    while con:
        for mid in [m for m, o in con.items() if time.time() >= han(o)]:
            luu({mid: dict(con.pop(mid)['qb2'], het_cho=True)})
        hen = []
        for giai in sorted({o['tab'] for o in con.values()}):
            ds = {m: (*o['lab'].replace(' (Khách)', '').split(' (Nhà) – '), o['kick']) for m, o in con.items() if o['tab'] == giai}
            T = doc(giai, list(ds.values())).values()
            gia = {m: next((t for t in T if t['nha'] and cung_tran(*x, t['nha'], t['khach'], t['start'])), None) for m, x in ds.items()}
            moi = [m for m, t in gia.items() if t and time.time() - t['moc'] <= TUOI_MAX - 60]    # chừa một phút để lấy ba nhà kia
            if moi:
                q = {m: loc_cu(v) for m, v in (quet_ or quet)([o for o in hs if o.get('mid') in moi]).items()}
                luu(q)
                for m in q:
                    if not cu(q[m]):
                        con.pop(m)
            hen += [x for m, t in gia.items() if m in con and t and (x := gia_tuoi.lan_moi([t], time.time(), han(con[m])))]
        if con:                                                         # không còn bản nào kịp hết hạn thì thôi, không ngồi đợi suông
            if not hen:
                luu({m: dict(o['qb2'], het_cho=True) for m, o in con.items()})
                break
            ngu(max(min(hen) - time.time(), 1))
    return nap_()


def du_kien(keo, thu_muc, ma_tep):
    """Lượt phân tích: soi bản dự kiến và giữ ở results/quant_b2_du_kien_<dd-mm>.json để gom() đưa lên tab. None khi chưa soi được."""
    from rules import bien_dong as BD, gia_toi_thieu as GTT
    bang = {}
    try:
        q, f = quet(keo, thu_muc=thu_muc, bang=bang), Path(thu_muc) / f'quant_b2_du_kien_{ma_tep}.json'
        lab = {o['mid']: {k: o[k] for k in ('tab', 'lab', 'kick')} for o in keo if trong_dot(o)}
        cu = json.loads(f.read_text(encoding='utf-8')) if f.exists() else {}
        f.write_text(json.dumps(dict(cu, **{i: dict(v, **lab[i]) for i, v in q.items()}), ensure_ascii=False), encoding='utf-8')
        return q
    except Exception as exc:
        print(f'Quant B mở rộng: chưa giữ được bản dự kiến – {exc}', file=sys.stderr)
        return None
    finally:
        GTT.gan(keo, bang)
        BD.giu(keo, bang, 'phan_tich')


# ---------- mục riêng trong tin ----------
def _so(v, p=1):
    return f'{v:+.{p}f}'.replace('.', ',').replace('-', '−')


def _gia(v):
    x = f'{v:.3f}'
    return (x[:-1] if x.endswith('0') else x).replace('.', ',')


def ten_keo(lab, k):
    return DT.cua(dict(k, lab=lab)).replace(' FT', '') if k['mk'] in ('hc', 'tot') else DT.cua(dict(k, lab=lab))


def muc_tin(keo, chot=False, so=None, q=None):
    """Các dòng nối vào sau mục QUANT B cũ. Lượt phân tích: soi ngay, ghi là dự kiến; lượt chốt: đọc bản đã gắn."""
    hc = sorted((o for o in keo if trong_dot(o)), key=lambda o: (utc(o['kick']), o['lab']))
    if not hc:
        return []
    try:
        if q is None:
            q = {o['mid']: o['qb2'] for o in hc if o.get('qb2')} if chot else quet(keo)
        ra = ['Quant B, đủ loại kèo, chọn trên giấy theo giá tốt nhất ' + ('(vào lúc T−20, 1R mỗi kèo):' if chot else '(dự kiến, chỉ tính khi chốt T−20):')]
        khong, thieu, trong, loi, doi, tre = [], [], [], set(), [], []
        for o in hc:
            tran, r = o['lab'].replace(' (Nhà)', '').replace(' (Khách)', ''), q.get(o['mid'])
            loi |= set((r or {}).get('loi') or ())
            if not r or 'Pinnacle' not in r['nha']:
                trong.append(tran)
                continue
            if chot and cu(r):
                (tre if r.get('het_cho') else doi).append(f"{tran} (cũ {r['tuoi'] // 60} phút)")
                continue
            if r['chon']:
                ra.append(f"• {utc(o['kick']).astimezone(VN):%H:%M} {tran}: " + ', '.join(
                    f"{ten_keo(o['lab'], k)} @{_gia(k['odds'])} {k['nha']} (giá hợp lý {_gia(1 / k['p'])})" for k in r['chon']))
            else:
                khong.append(tran)
            if r['thieu']:
                thieu.append(f"{tran} thiếu số {', '.join(TEN[m] for m in r['thieu'])}")
        if khong:
            ra.append('• Không có kèo nào đủ lời: ' + ', '.join(khong) + '.')
        if doi:
            ra.append('• ĐANG ĐỢI GIÁ PINNACLE MỚI, chưa vào kèo: ' + ', '.join(doi) + '. Chạy cho-gia để có kết quả.')
        if tre:
            ra.append('• Không vào vì giá Pinnacle cũ, không kịp làm mới: ' + ', '.join(tre) + '.')
        if trong:
            ra.append('• Chưa có giá để soi: ' + ', '.join(trong) + '.')
        nha = [n for n in ('Pinnacle', '1xBet', 'Stake') if any(n in (q.get(o['mid']) or {}).get('nha', ()) for o in hc)]
        if nha:
            ra.append(f"• Đã soi {len(NHOM)} loại kèo mỗi trận ở {', '.join(nha)}" + ('; ' + '; '.join(thieu) if thieu else '')
                      + (f"; lỗi lấy giá {', '.join(sorted(loi))}" if loi else '') + '.')
        if chot:
            ra.append(tien_do((so if so is not None else doc_so())['keo']))
        return ra
    except Exception as exc:
        return [f'• Quant B, đủ loại kèo: chưa lập được, {exc}']


# ---------- sổ, chấm, tổng kết ----------
def cham(k, az):
    """(chữ, lãi 1R, số dùng để chấm cửa 1) theo ô kết quả 'H1 1–0 | FT 2–1 | Góc H1 5 | Góc FT 6–4 = 10'; thiếu số thì None."""
    cap = lambda nhan: (m := re.search(rf'(?:^|\| ){nhan} (\d+)[–-](\d+)', az or '')) and (int(m[1]), int(m[2]))
    mk = k['mk']
    if mk == 'h1':
        m = re.search(r'Góc H1 (\d+)(?:\.0)?(?= |$)', az or '')
        v = int(m[1]) if m else None
    else:
        x = cap('Góc FT' if NHOM[mk] == 3 else 'H1' if mk.endswith('_h1') else 'FT')
        v = None if not x else x[0] - x[1] if mk in CHAP else x[0] if mk == 'tgn' else x[1] if mk == 'tgk' else int(min(x) > 0) if mk == 'btts' else sum(x)
    if v is None:
        return None
    hieu = (v + k['line'] if mk in CHAP else v - k['line']) * (1 if k['side'] == 0 else -1)
    phan = [hieu] if abs(hieu * 2 % 1) < .01 else [hieu - .25, hieu + .25]
    thang = sum((x > 1e-9) - (x < -1e-9) for x in phan) / len(phan)
    rr = sum(k['odds'] - 1 if x > 1e-9 else -1 if x < -1e-9 else 0 for x in phan) / len(phan)
    return {1: 'Thắng', .5: 'Thắng nửa', 0: 'Hoàn', -.5: 'Thua nửa', -1: 'Thua'}[thang], rr


def gia_dong(r, k, anh):
    """(giá hợp lý Pinnacle của cửa đã vào ở ảnh cuối trong 10 phút trước giờ đá, đúng mốc; số giây từ lúc Pinnacle ra bản giá tới giờ đá)."""
    nha, khach = r['lab'].replace(' (Khách)', '').split(' (Nhà) – ')
    for a in anh:
        con = (utc(r['kick']) - utc(a['luc_utc'])).total_seconds()
        if a['giai'] != r['tab'] or not 0 < con <= 60 * PHUT:
            continue
        t = next((t for t in a['tran'] if cung_tran(nha, khach, r['kick'], t['nha'], t['khach'], t['start'])), None)
        g = next((g for g in (t or {}).get('gia', {}).get(k['mk'], ()) if g[0] == k['line']), None)
        if g:
            p = _cong_bang(g[1:3])
            return round(p if k['side'] == 0 else 1 - p, 5), round((utc(r['kick']) - utc(t['moc'])).total_seconds()) if t.get('moc') else None
    return None


def doc_so():
    return json.loads(SO.read_text(encoding='utf-8')) if SO.exists() else dict(keo={})


def noi(so, dong, anh=()):
    """Nối các dòng chấp bàn đã chấm (mang qb2 của lượt chốt) vào sổ. Kèo có trong sổ thì khóa, chỉ điền giá đóng và kết quả còn thiếu."""
    for o in dong:
        q = o.get('qb2')
        if not trong_dot(o) or not q or not q.get('chot') or utc(q['luc']) >= utc(o['kick']):
            continue
        r = so.setdefault(o['mid'], dict(tab=o['tab'], lab=o['lab'], kick=o['kick'], luc=q['luc'], nha=q['nha'], chon=q['chon'], xet=q['xet'], **{k: q[k] for k in ('tuoi', 'bo_cu') if k in q}))
        for k in r['chon']:
            if 'dong' not in k and (p := gia_dong(r, k, anh)):
                k['dong'], tuoi = p
                if tuoi is not None:
                    k['dong_tuoi'] = tuoi
            if 'kq' not in k and (c := cham(k, o.get('az'))):
                k['kq'], k['rr'] = c[0], round(c[1], 4)
        if 'az' not in r and re.search(r'FT \d', o.get('az') or ''):
            r['az'] = o['az']
    return so


def nap(thu_muc=None):
    d = doc_so()
    cu, dong = json.dumps(d, sort_keys=True), []
    for f in sorted(Path(thu_muc or ROOT / 'results').glob('ket_qua_*.json')):
        q = json.loads(f.read_text(encoding='utf-8'))
        if isinstance(q, dict) and str(q.get('ngay')) >= TU:
            dong += q.get('keo') or []
    noi(d['keo'], dong, DL.doc_anh(TU, DEN) if dong else ())
    if json.dumps(d, sort_keys=True) != cu:
        SO.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
    return d


def khoang(cum, lan=10000, duoi=.00625):
    """Khoảng tin cậy (mặc định 98,75%) của trung bình mỗi kèo, lấy mẫu lại theo trận. cum: [[giá trị các kèo cùng trận]]."""
    if len(cum) < 10:
        return None
    r, c = random.Random(28), [(sum(x), len(x)) for x in cum]
    tb = sorted((lambda z: sum(a for a, _ in z) / sum(n for _, n in z))(r.choices(c, k=len(c))) for _ in range(lan))
    return tb[int(lan * duoi)], tb[int(lan * (1 - duoi))]


def xet(so, nhom, luc=None):
    """Tiến độ một nhóm: dict(nhan, n, thieu, gia = giá vào so với giá đóng, rr, khoang). Đủ số kèo đo được thì chốt trên đúng số kèo đầu đó."""
    luc = luc or dt.datetime.now(dt.timezone.utc)
    do_duoc = 'dong' if nhom == 1 else 'rr'
    ds, n = [], 0
    for r in sorted(so.values(), key=lambda r: (utc(r['kick']), r['lab'])):
        for k in r['chon']:
            if NHOM[k['mk']] == nhom and n < DU_KEO[nhom] and utc(r['kick']) <= luc:
                ds.append((r, k))
                n += do_duoc in k
    tri = lambda k: k['odds'] * k['dong'] - 1 if nhom == 1 else k['rr']
    cum = {}
    for r, k in ds:
        if do_duoc in k:
            cum.setdefault((r['kick'], r['lab']), []).append(tri(k))
    v, thieu, kh = [x for c in cum.values() for x in c], len(ds) - n, khoang(list(cum.values()))
    if n == DU_KEO[nhom]:
        nhan = 'KHÔNG KẾT LUẬN, thiếu số quá 10%' if thieu > THIEU_MAX * len(ds) else 'ĐẠT' if kh and kh[0] > 0 else 'CHƯA ĐẠT'
    else:
        nhan = 'CHƯA ĐỦ BẰNG CHỨNG' if luc.astimezone(VN).date().isoformat() > DEN else 'ĐANG ĐO'
    dong = [k['odds'] * k['dong'] - 1 for _, k in ds if 'dong' in k]
    rr = [k['rr'] for _, k in ds if 'rr' in k]
    return dict(nhan=nhan, n=n, thieu=thieu, tb=sum(v) / len(v) if v else None, khoang=kh, gia=sum(dong) / len(dong) if dong else None,
                keo=len(ds), da_cham=len(rr), rr=sum(rr))


def chung(so):
    """Điều kiện đi tiếp: 150 kèo đã chấm đầu tiên của mọi nhóm. dict(nhan, n, rr, khoang 95%, gia = giá vào so với giá sát giờ, co_gia)."""
    ds = [((r['kick'], r['lab']), k) for r in sorted(so.values(), key=lambda r: (utc(r['kick']), r['lab'])) for k in r['chon'] if 'rr' in k][:DU_CHUNG]
    cum = {}
    for t, k in ds:
        cum.setdefault(t, []).append(k['rr'])
    n, rr, gia = len(ds), sum(k['rr'] for _, k in ds), [k['odds'] * k['dong'] - 1 for _, k in ds if 'dong' in k]
    return dict(n=n, rr=rr, khoang=khoang(list(cum.values()), duoi=.025), gia=sum(gia) / len(gia) if gia else None, co_gia=len(gia),
                nhan='ĐANG ĐO' if n < DU_CHUNG else 'CÓ LỜI, trình bước tiếp theo' if rr > 1e-9 else 'KHÔNG CÓ LỜI, dừng')


def tien_do(so, luc=None, ten='Sổ kèo chọn tới nay'):
    """Dòng tổng theo điều kiện 150 kèo, kèm lãi lỗ từng nhóm; đủ 150 kèo thì thêm phần để báo Nam."""
    c = chung(so)
    if not c['n']:
        return f'{ten}: 0/{DU_CHUNG} kèo.'
    nhom = [f"{TEN_NHOM[n]} {x['da_cham']} kèo {_so(x['rr'], 2)}R" for n in TEN_NHOM if (x := xet(so, n, luc))['da_cham']]
    ra = f"{ten}: {c['n']}/{DU_CHUNG} kèo, {_so(c['rr'], 2)}R ({'; '.join(nhom)})."
    if c['n'] == DU_CHUNG:
        pt = lambda v: _so(100 * v) + '%'
        ra += (f" ĐỦ {DU_CHUNG} KÈO, BÁO NAM: {c['nhan']}. Lãi mỗi kèo {pt(c['rr'] / c['n'])}, khoảng 95% từ {pt(c['khoang'][0])} tới {pt(c['khoang'][1])}"
               + (f"; giá vào so với giá sát giờ {pt(c['gia'])} trên {c['co_gia']} kèo" if c['gia'] is not None else '') + '.')
    return ra


# ---------- kho chung cho tab Sheet ----------
# Các lượt chạy ở nhiều máy khác nhau: mỗi lượt gom phần mình vào kho chung, luồng 03 dựng tab từ kho nên không lượt nào xóa số của lượt khác.
KHO = Path('/mnt/project-files/quant_b_tab')
GIU = ('luc', 'nha', 'chon', 'xet', 'tuoi', 'bo_cu')
MOI = '2026-12-31'                       # từ ngày này kèo T−20 trong tin và trong RR là cách 18 nhà (rules/quant_b3.py); cách ở tệp này ghi sổ ngầm


def rung_chon(t):
    """Kèo rung Quant B (Nam 28/12 16:00) từ sổ kèo rung giờ nghỉ: giá Pinnacle live, giá hợp lý mục 45, EV từ 2%, mỗi loại một kèo, bỏ thẻ."""
    ra = {}
    for k in t.get('keo') or ():
        if k['mk'] in NHOM and k.get('odds') and k.get('ev') is not None and k['ev'] >= EV_MIN and P_MIN <= k['p'] <= P_MAX and k['ev'] > ra.get(k['mk'], dict(ev=0))['ev']:
            ra[k['mk']] = k
    chon = []
    for k in sorted(ra.values(), key=lambda k: -k['ev']):
        c = dict(mk=k['mk'], cua=k['cua'], odds=k['odds'], p=k['p'], ev=k['ev'], nha='Pinnacle')
        if k.get('kq') is not None:
            c['kq'] = {1: 'Thắng', .5: 'Thắng nửa', 0: 'Hoàn', -.5: 'Thua nửa', -1: 'Thua'}[k['kq']]
            c['rr'] = round(k['kq'] * (k['odds'] - 1) if k['kq'] > 0 else k['kq'], 4)
        chon.append(c)
    return chon


def so_rung(thu_muc=None):
    """Sổ kèo rung Quant B từ trận 29/12, cùng dạng sổ T−20 để dùng chung cách xét 150 kèo."""
    return {t['tab'] + str(i): dict(kick=t['kick'], lab=f"{t['nha']} (Nhà) – {t['khach']} (Khách)", chon=rung_chon(t))
            for f in sorted((Path(thu_muc or ROOT / 'results') / 'rung').glob('*.json')) if f.stem >= TU
            for i, t in json.loads(f.read_text(encoding='utf-8')).items() if TU <= ngay_vn(t['kick']) <= DEN and t.get('keo')}


def tien_do_rung(thu_muc=None):
    return tien_do(so_rung(thu_muc), ten='Sổ kèo rung tới nay')


def tin_rung(ds, thu_muc=None):
    """Mục Quant B trong tin giờ nghỉ (Nam 29/12/2026 06:46: kèo rung Quant B phải có trong tin báo). ds: các trận vừa tính xong của sổ kèo rung."""
    ds = [t for t in ds if TU <= ngay_vn(t['kick']) <= DEN]
    if not ds:
        return []
    ra = ['QUANT B • KÈO RUNG, CHẠY THỬ (mức nhỏ bằng nhau, chưa có số liệu chứng minh lời)']
    for t in ds:
        ten, vao = f"{t['nha']} – {t['khach']}", {x['cua'] for x in t.get('keo') or () if x.get('vao')}
        chon = rung_chon(t)
        if not t.get('keo'):
            ra.append(f'• {ten}: không có kèo, ' + ('chưa có giá live mới' if t.get('trang_thai') == 'CHỜ GIÁ' else 'không kịp hoặc thiếu số liệu'))
        elif not chon:
            ra.append(f'• {ten}: không có kèo nào đủ lời')
        for k in chon:
            ra.append(f"• {ten}: {k['cua']} @{_gia(k['odds'])} Pinnacle, chỉ vào khi giá từ {_gia(math.ceil(round((1 + EV_MIN) / k['p'] * 100, 6)) / 100)}"
                      + (' (đã có ở kèo rung chính, đừng vào hai lần)' if k['cua'] in vao else ''))
    return ra + [tien_do_rung(thu_muc)]


def _do_day(r):
    """Dòng sổ có bao nhiêu số đo: bản nhiều hơn là bản mới hơn."""
    return sum((x in k) for k in r['chon'] for x in ('dong', 'kq')) + ('az' in r)


def gom(thu_muc=None, kho=None, soi_ngay=()):
    """Gom kèo dự kiến, kèo T−20, kèo rung, kết quả có trên máy này vào kho chung. Trả về số trận có thay đổi.
    soi_ngay: ngày cần soi bổ sung bản dự kiến cho hồ sơ chạy từ trước khi máy tự lưu."""
    thu_muc, kho = Path(thu_muc or ROOT / 'results'), Path(kho or KHO)
    moi = {}

    def tran(mid, x):
        return moi.setdefault(mid, dict(tab=x['tab'], lab=x['lab'], kick=x['kick']))
    for f in sorted(thu_muc.glob('engine_*.json')):
        if not re.fullmatch(r'engine_\d\d-\d\d\.json', f.name):
            continue
        hs = json.loads(f.read_text(encoding='utf-8'))
        for o in (o for o in hs if trong_dot(o)):
            q = o.get('qb2')
            if q and q.get('chot') and utc(q['luc']) < utc(o['kick']):
                tran(o['mid'], o)['t20'] = {k: q[k] for k in GIU if k in q}
            if (q := o.get('qb3')) and utc(q['luc']) < utc(o['kick']):
                tran(o['mid'], o)['t18'] = {k: q[k] for k in (*GIU, 'dung_im', 'loi') if k in q}
        if any(trong_dot(o) and ngay_vn(o['kick']) in soi_ngay for o in hs):
            du_kien(hs, thu_muc, f.stem[7:])
    for f in sorted(thu_muc.glob('quant_b2_du_kien_*.json')):
        for mid, q in json.loads(f.read_text(encoding='utf-8')).items():
            tran(mid, q)['du_kien'] = {k: q[k] for k in GIU if k in q}
    for f in sorted((thu_muc / 'rung').glob('*.json')):
        if f.stem >= TU:
            for i, t in json.loads(f.read_text(encoding='utf-8')).items():
                if TU <= ngay_vn(t['kick']) <= DEN and t.get('keo'):
                    tran(t['tab'] + str(i), dict(t, lab=f"{t['nha']} (Nhà) – {t['khach']} (Khách)"))['rung'] = dict(chon=rung_chon(t))
    if (f := thu_muc / SO.name).exists():
        for mid, r in json.loads(f.read_text(encoding='utf-8'))['keo'].items():
            tran(mid, r)['so'] = r
    if (f := thu_muc / 'quant_b3.json').exists():
        for mid, r in json.loads(f.read_text(encoding='utf-8'))['keo'].items():
            tran(mid, r)['so18'] = r
    if (f := thu_muc / QB.SO.name).exists():
        for mid, r in json.loads(f.read_text(encoding='utf-8'))['keo'].items():
            if not r.get('bo'):
                tran(mid, r)['do'] = r
    n = 0
    for mid, m in moi.items():
        f = kho / ngay_vn(m['kick']) / f'{mid}.json'
        cu = json.loads(f.read_text(encoding='utf-8')) if f.exists() else {}
        x = dict(cu, **{k: m[k] for k in ('tab', 'lab', 'kick')})
        for k in ('du_kien', 't20', 't18'):
            if k in m and (k not in cu or m[k]['luc'] > cu[k]['luc']):
                x[k] = m[k]
        for k in ('so', 'so18'):
            if k in m and (k not in cu or _do_day(m[k]) > _do_day(cu[k])):
                x[k] = m[k]
        if 'do' in m and ('do' not in cu or sum(k in m['do'] for k in ('dong', 'kq')) >= sum(k in cu['do'] for k in ('dong', 'kq'))):
            x['do'] = m['do']
        if 'rung' in m and ('rung' not in cu or sum('kq' in k for k in m['rung']['chon']) >= sum('kq' in k for k in cu['rung']['chon'])):
            x['rung'] = m['rung']
        if x != cu:
            f.parent.mkdir(parents=True, exist_ok=True)
            tam = f.with_suffix('.tam')
            tam.write_text(json.dumps(x, ensure_ascii=False), encoding='utf-8')
            tam.replace(f)
            n += 1
    return n


def doc_kho(kho=None):
    return {f.stem: json.loads(f.read_text(encoding='utf-8')) for f in sorted(Path(kho or KHO).glob('20??-??-??/*.json'))}


# ---------- tab Sheet ----------
D_NHOM, D_NGAY, D_TUAN, D_CT = 6, 16, 33, 48     # dòng đầu của bốn bảng
SO_NGAY, SO_TUAN, HET_DONG = 14, 12, 3000
DAU_NHOM = ['Nhóm kèo', '', '', 'Kèo đã chọn', 'Đo xong', 'Cần đủ', 'Lãi lỗ (1R mỗi kèo)', 'Giá vào so với giá hợp lý sát giờ', 'Xét bằng', 'Trung bình', 'Khoảng 98,75%', 'Đọc']
DAU_RR = ['Trận đã soi', 'Kèo vào lúc T−20', 'Thắng – hoàn – thua', 'RR T−20', 'Kèo rung', 'Thắng – hoàn – thua, kèo rung', 'RR kèo rung', 'RR cộng cả hai', 'RR cộng dồn', 'Còn chờ kết quả', 'Chỉ đo giá, RR tính riêng']
DAU_CT = ['Lúc', 'Giờ đá (VN)', 'Giải', 'Trận', 'Kèo', 'Nhà cái', 'Giá', 'Giá hợp lý', 'Lời dự kiến', 'Giá hợp lý sát giờ đá', 'Kết quả', 'RR (1R)']


def _t20(m, so='so', chot='t20'):
    """Dòng sổ của trận: bản đã chấm nếu có, không thì bản chốt T−20 còn chờ. so18, t18: cách 18 nhà; trận không lấy được giá thì None."""
    q = m.get(chot)
    return m.get(so) or (dict(q, tab=m['tab'], lab=m['lab'], kick=m['kick']) if q and not q.get('loi') else None)


def bang(tran, luc=None):
    """Toàn bộ chữ của tab: {ô: chữ}. Dựng lại từ kho mỗi lần nên chạy lại không nhân đôi."""
    luc, o = luc or dt.datetime.now(dt.timezone.utc), {}
    ngay = {i: ngay_vn(m['kick']) for i, m in tran.items()}
    so_cu = {i: r for i, m in tran.items() if (r := _t20(m))}
    so_moi = {i: r for i, m in tran.items() if ngay[i] >= MOI and (r := _t20(m, 'so18', 't18'))}
    so = {**{i: r for i, r in so_cu.items() if ngay[i] < MOI}, **so_moi}    # kèo T−20 đã báo trong tin: tính RR
    pt = lambda v: '—' if v is None else _so(100 * v) + '%'
    rung = {i: m['rung']['chon'] for i, m in tran.items() if m.get('rung')}

    def dong(r, v):
        for c in range(12):
            o[f'{QB.COT[c]}{r}'] = v[c] if c < len(v) else ''

    def rr(ks):
        v = [k['rr'] for k in ks if 'rr' in k]
        return _so(sum(v), 2) + 'R' if v else '—'

    def thb(ks):
        v = [k['rr'] for k in ks if 'rr' in k]
        return f'{sum(x > 0 for x in v)} – {sum(x == 0 for x in v)} – {sum(x < 0 for x in v)}' if v else '—'
    o['A1'] = 'QUANT B • CHẠY THỬ (chưa áp vào kèo thật)'
    o['A2'] = ('Chạy trên giấy từ trận 29/12/2026, đủ 9 tab kèo, không có kèo thẻ, mỗi kèo 1R. Phân tích trước trận: dự kiến, không tính RR. Chốt T−20: kèo vào. '
               'Từ 31/12/2026 kèo T−20 chọn theo giá 18 nhà, đếm lại từ 0; dòng "Cách cũ" là cách ba nhà, ghi ngầm để so, từ 31/12 không cộng RR. '
               'Dòng "Chỉ đo giá" là kèo chấp bàn máy chọn, chỉ để xem giá có đi theo máy không, không phải kèo để vào; có RR 1R mỗi kèo nhưng tính riêng, không cộng vào RR T−20 và kèo rung. Kèo T−20 và kèo rung mỗi bên đo đủ 150 kèo riêng, bên nào có lời thì bên đó mới sang bước tiếp theo. Không cộng vào RR của các tab kèo.')
    o[f'A{D_NHOM - 2}'] = '1. TỪNG NHÓM KÈO'
    dong(D_NHOM - 1, DAU_NHOM)
    for i, n in enumerate(TEN_NHOM):
        x = xet(so_moi, n, luc)
        dong(D_NHOM + i, [TEN_NHOM[n], '', '', str(x['keo']), str(x['n']), str(DU_KEO[n]), f"{_so(x['rr'], 2)}R" if x['da_cham'] else '—', pt(x['gia']),
                          'Giá vào' if n == 1 else 'Lãi lỗ', pt(x['tb']), f"{pt(x['khoang'][0])} tới {pt(x['khoang'][1])}" if x['khoang'] else 'Chưa đủ 10 trận',
                          'Chưa kết luận' if x['nhan'] == 'ĐANG ĐO' else x['nhan']])
    c = chung(so_moi)
    dong(D_NHOM + len(TEN_NHOM), ['Tất cả kèo T−20, 18 nhà, điều kiện đi tiếp', '', '', str(sum(len(r['chon']) for r in so_moi.values())), str(c['n']), str(DU_CHUNG), f"{_so(c['rr'], 2)}R" if c['n'] else '—',
                                  pt(c['gia']), 'Lãi lỗ dương', pt(c['rr'] / c['n'] if c['n'] else None),
                                  f"{pt(c['khoang'][0])} tới {pt(c['khoang'][1])} (95%)" if c['khoang'] else 'Chưa đủ 10 trận', 'Chưa kết luận' if c['n'] < DU_CHUNG else c['nhan']])
    c = chung({i: dict(kick=tran[i]['kick'], lab=tran[i]['lab'], chon=v) for i, v in rung.items()})
    dong(D_NHOM + len(TEN_NHOM) + 1, ['Kèo rung giờ nghỉ, đủ 150 kèo riêng', '', '', str(sum(map(len, rung.values()))), str(c['n']), str(DU_CHUNG), f"{_so(c['rr'], 2)}R" if c['n'] else '—',
                                      '—', 'Lãi lỗ dương', pt(c['rr'] / c['n'] if c['n'] else None),
                                      f"{pt(c['khoang'][0])} tới {pt(c['khoang'][1])} (95%)" if c['khoang'] else 'Chưa đủ 10 trận', 'Chưa kết luận' if c['n'] < DU_CHUNG else c['nhan']])
    do = {i: m['do'] for i, m in tran.items() if 'do' in m}
    nhan, n, _, tb, kh = QB.xet(do, luc)
    dong(D_NHOM + len(TEN_NHOM) + 2, ['Đo riêng chấp bàn: máy có biết trước giá không', '', '', str(len(do)), str(n), str(QB.DU_KEO), rr(do.values()), '—', 'Giá đi về phía máy', pt(tb),
                                      f'{pt(kh[0])} tới {pt(kh[1])} (95%)' if kh else 'Chưa đủ 10 trận', 'Chưa kết luận' if nhan.startswith('ĐANG') else nhan])
    c = chung(so_cu)
    dong(D_NHOM + len(TEN_NHOM) + 3, ['Cách cũ, ba nhà, ghi ngầm để so', '', '', str(sum(len(r['chon']) for r in so_cu.values())), str(c['n']), str(DU_CHUNG), f"{_so(c['rr'], 2)}R" if c['n'] else '—',
                                      pt(c['gia']), 'Lãi lỗ, chỉ để so', pt(c['rr'] / c['n'] if c['n'] else None),
                                      f"{pt(c['khoang'][0])} tới {pt(c['khoang'][1])} (95%)" if c['khoang'] else 'Chưa đủ 10 trận', 'Chưa kết luận' if c['n'] < DU_CHUNG else c['nhan']])

    def bang_rr(d0, so_dong, ky):                                       # ky: ngày → khóa kỳ; mới nhất ở trên
        cac = sorted({ky(ngay[i]) for i in tran if i in so or i in rung or i in do}, reverse=True)
        for j in range(so_dong):
            if j >= len(cac):
                dong(d0 + j, [])
                continue
            k = cac[j]
            trong, toi = [i for i in tran if ky(ngay[i]) == k], [i for i in tran if ky(ngay[i]) <= k]
            a, b = [x for i in trong if i in so for x in so[i]['chon']], [x for i in trong for x in rung.get(i, ())]
            cd = [x for i in toi if i in so for x in so[i]['chon']] + [x for i in toi for x in rung.get(i, ())]
            dong(d0 + j, [k[1], str(sum(i in so for i in trong)), str(len(a)), thb(a), rr(a), str(len(b)), thb(b), rr(b), rr(a + b), rr(cd), str(sum('rr' not in x for x in a + b)),
                          f'{len(d)} kèo, {rr(d)}' if (d := [do[i] for i in trong if i in do and 'rr' in do[i]]) else '—'])
    thu2 = lambda n: dt.date.fromisoformat(n) - dt.timedelta(days=dt.date.fromisoformat(n).weekday())
    o[f'A{D_NGAY - 2}'] = f'2. RR TỪNG NGÀY ({SO_NGAY} ngày gần nhất)'
    dong(D_NGAY - 1, ['Ngày', *DAU_RR])
    bang_rr(D_NGAY, SO_NGAY, lambda n: (n, f'{dt.date.fromisoformat(n):%d/%m/%Y}'))
    o[f'A{D_TUAN - 2}'] = f'3. RR TỪNG TUẦN (thứ Hai tới Chủ nhật, {SO_TUAN} tuần gần nhất)'
    dong(D_TUAN - 1, ['Tuần', *DAU_RR])
    bang_rr(D_TUAN, SO_TUAN, lambda n: (thu2(n).isoformat(), f'{thu2(n):%d/%m}–{thu2(n) + dt.timedelta(days=6):%d/%m/%Y}'))
    o[f'A{D_CT - 2}'] = '4. CHI TIẾT TỪNG KÈO (mới nhất ở trên)'
    dong(D_CT - 1, DAU_CT)
    r = D_CT
    for i, m in sorted(tran.items(), key=lambda x: (-utc(x[1]['kick']).timestamp(), x[1]['lab'])):
        dau = [f"{utc(m['kick']).astimezone(VN):%d/%m %H:%M}", GIAI[m['tab']]['tab'], m['lab'].replace(' (Nhà)', '').replace(' (Khách)', '')]
        qua, az = utc(m['kick']) <= luc, (m.get('so') or m.get('so18') or {}).get('az')
        ds = []
        for lan, q in (('Dự kiến', m.get('du_kien')), ('Vào T−20', so.get(i)), ('Cách cũ, ngầm', so_cu.get(i) if ngay[i] >= MOI else None)):
            for k in (q or {}).get('chon', ()):
                if lan == 'Dự kiến':
                    kq = cham(k, az) if az else None
                    cuoi = ['—', kq[0] if kq else 'Chờ kết quả' if i in so else 'Không vào, thiếu lượt chốt' if qua else 'Chờ chốt T−20', 'Không tính']
                else:
                    cuoi = [_gia(1 / k['dong']) if 'dong' in k else 'Thiếu giá' if 'az' in q else 'Chờ giờ đá', k.get('kq') or 'Chờ kết quả', _so(k['rr'], 2) + 'R' + (', không cộng' if lan.startswith('Cách') else '') if 'rr' in k else '—']
                ds.append([lan, *dau, ten_keo(m['lab'], k), k['nha'], _gia(k['odds']), _gia(1 / k['p']), pt(k['ev']), *cuoi])
            if q and not q['chon'] and (lan == 'Vào T−20' or lan == 'Dự kiến' and i not in so):
                ds.append([lan, *dau, 'Giá Pinnacle cũ, không vào' if lan != 'Dự kiến' and cu(q) else 'Không có kèo đủ lời' if 'Pinnacle' in q['nha'] else 'Chưa có giá để soi'])
        if (loi := (m.get('t18') or {}).get('loi')) and i not in so:
            ds.append(['Vào T−20', *dau, f'Không vào, chưa lấy được giá 18 nhà ({loi})'])
        for k in rung.get(i, ()):
            ds.append(['Kèo rung', *dau, k['cua'], k['nha'], _gia(k['odds']), _gia(1 / k['p']), pt(k['ev']), '—', k.get('kq') or 'Chờ kết quả', _so(k['rr'], 2) + 'R' if 'rr' in k else '—'])
        if k := m.get('do'):
            ds.append(['Chỉ đo giá', *dau, ten_keo(m['lab'], dict(k, mk='hc')), 'Pinnacle', _gia(k['odds']), _gia(1 / k['pf']), '—',
                       _gia(1 / k['dong']['pf']) if 'dong' in k else 'Thiếu giá' if qua else 'Chờ giờ đá', k.get('kq') or 'Chờ kết quả', rr([k])])
        for d in ds:
            if r < HET_DONG:
                dong(r, d)
                r += 1
    for i in range(r, min(r + 40, HET_DONG + 1)):                       # dọn dòng thừa của lần ghi trước
        dong(i, [])
    return o


def chieu_cao(o):
    """Requests chỉnh chiều cao dòng, gửi kèm mỗi lần ghi: dòng tiêu đề đủ hai dòng chữ, dòng chi tiết tự giãn theo tên kèo dài."""
    cuoi = max(int(k[1:]) for k in o)
    dong = lambda a, b: dict(sheetId=SHEET, dimension='ROWS', startIndex=a - 1, endIndex=b)
    return [{'updateDimensionProperties': dict(range=dong(r, r), properties=dict(pixelSize=cao), fields='pixelSize')}
            for r, cao in ((1, 32), (2, 42), *((d - 1, 38) for d in (D_NHOM, D_NGAY, D_TUAN, D_CT)))] + [{'autoResizeDimensions': dict(dimensions=dong(D_CT, cuoi))}]


# Màu bảng chi tiết theo cột 'Lúc' (Nam 30/12/2026 22:28 "làm màu vào để t còn phân biệt"): (màu ô đầu, màu cả dòng)
MAU = {'Dự kiến': ('D0D5DB', 'F3F4F6'), 'Vào T−20': ('8FD19E', 'E3F5E7'), 'Kèo rung': ('F9BE7C', 'FEF0DD'), 'Chỉ đo giá': ('93C1F0', 'E4F0FC'), 'Cách cũ, ngầm': ('C9B3E6', 'F2ECFA')}


def to_mau():
    """Requests thêm luật tô màu tự động, chỉ gửi MỘT lần cho mỗi tab; dòng mới, dòng đổi chỗ tự có màu. Luật đứng trước thắng nên ô đầu ghi trước."""
    mau = lambda h: dict(zip(('red', 'green', 'blue'), (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))))
    luat = [(ten, m[j], cot, j == 0) for j, cot in ((0, 1), (1, 12)) for ten, m in MAU.items()]
    return [{'addConditionalFormatRule': dict(index=i, rule=dict(
        ranges=[dict(sheetId=SHEET, startRowIndex=D_CT - 1, endRowIndex=HET_DONG, startColumnIndex=0, endColumnIndex=cot)],
        booleanRule=dict(condition=dict(type='CUSTOM_FORMULA', values=[dict(userEnteredValue=f'=$A{D_CT}="{ten}"')]),
                         format=dict(backgroundColor=mau(m), **({'textFormat': dict(bold=True)} if dam else {})))))} for i, (ten, m, cot, dam) in enumerate(luat)]


def dung_tab(doi=False):
    """Requests tạo tab và định dạng, chỉ dùng một lần. doi=True: tab đã có, xếp lại bố cục."""
    ra = QB.khung_tab(SHEET, TAB, 12, [D_NHOM, D_NGAY, D_TUAN, D_CT], [(D_NHOM, len(TEN_NHOM) + 4), (D_NGAY, SO_NGAY), (D_TUAN, SO_TUAN)],
                      [(r, 0, 3) for r in range(D_NHOM - 1, D_NHOM + len(TEN_NHOM) + 4)], HET_DONG)
    if doi:
        ca = dict(sheetId=SHEET)
        ten = lambda i, t, **kw: {'updateSheetProperties': dict(properties=dict(sheetId=i, title=t, **kw), fields=','.join(('title', *kw)))}
        ra[:1] = [ten(SHEET_CU, 'Quant B chạy thử (bản cũ)', hidden=True), ten(SHEET, TAB), {'updateSheetProperties': dict(properties=dict(sheetId=SHEET, gridProperties=dict(rowCount=HET_DONG)), fields='gridProperties.rowCount')},
                  {'unmergeCells': dict(range=ca)}, {'updateCells': dict(range=ca, fields='userEnteredFormat')}]
    return ra if doi else ra + to_mau()                                 # đổi bố cục không xóa luật màu đã có


def main(argv):
    if argv[:1] == ['soi']:
        E = json.loads((ROOT / f'results/engine_{argv[1][8:]}-{argv[1][5:7]}.json').read_text(encoding='utf-8'))
        giai = argv[2].split(',') if len(argv) > 2 else list(GIAI)
        print(*muc_tin([o for o in E if o['tab'] in giai]), sep='\n')
        return
    if argv[:1] in (['dung-tab'], ['doi-tab']):
        Path(argv[1]).write_text(json.dumps([dict(requests=dung_tab(argv[0] == 'doi-tab'))], ensure_ascii=False), encoding='utf-8')
        return
    if argv[:1] == ['mau']:                                             # mau <tệp>: luật tô màu bảng chi tiết, gửi một lần
        Path(argv[1]).write_text(json.dumps([dict(requests=to_mau())], ensure_ascii=False), encoding='utf-8')
        return
    if argv[:1] == ['gom']:                                             # gom [ngày cần soi bổ sung,...]
        print(f"Quant B: gom {gom(soi_ngay=argv[1].split(',') if len(argv) > 1 else ())} trận có thay đổi vào kho chung")
        return
    if argv[:1] == ['cho-gia']:
        from rules import do_day as DD, quant_b3 as QB3
        tep = ROOT / f'results/engine_{argv[1][8:]}-{argv[1][5:7]}.json'
        con = lambda hs: [o for o in hs if trong_dot(o) and (o.get('qb2') or {}).get('chot') and utc(o['kick']) > dt.datetime.now(dt.timezone.utc)]
        hs = QB3.chay(tep)
        if tin := QB3.muc_tin([o for o in hs if QB3.da_chot(o)]):                                   # 18 nhà (Nam 30/12): in ngay để đưa vào tin, không đợi phần dưới
            chua = {o['mid'] for o in hs if QB3.da_chot(o)}                                         # độ dày giá (Nam 01/01): dòng ĐỘ DÀY GIÁ của mỗi kèo B trở lên chép ngay dưới kèo, không gọi mạng thêm
            print(*tin, *DD.tin([o for o in hs if o.get('mid') in chua]), '', '--- XONG PHẦN ĐƯA VÀO TIN. Dưới đây là cách cũ, ghi sổ ngầm, KHÔNG chép vào tin ---', sep='\n', flush=True)
        print(*muc_tin(con(cho_gia(tep)), chot=True), sep='\n')
        return
    if argv[:1] == ['tab']:
        tran = doc_kho()
        o = bang(tran)
        k = dict(QB.ke_hoach(o, TAB), batch_update_requests=chieu_cao(o))
        Path(argv[1]).write_text(json.dumps(k, ensure_ascii=False, indent=0), encoding='utf-8')
        print(f"Kế hoạch ghi tab '{TAB}': {len(tran)} trận, {len(k['changes'])} ô → {argv[1]}")
        return
    print(tien_do(nap()['keo']), tien_do_rung(), sep='\n')


if __name__ == '__main__':
    main(sys.argv[1:])
