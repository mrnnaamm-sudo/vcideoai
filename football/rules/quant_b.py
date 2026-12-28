"""QUANT B • CHẠY THỬ (Nam 28/12/2026; trận từ 29/12/2026 tới hết 28/02/2027 giờ VN) – chạy trên giấy, chưa áp.

CHỈ đo và hiện một mục riêng: KHÔNG đổi tier, R đề xuất, Ưu tiên, kèo trong tin, A1, không gửi app, không ghi 9 tab kèo.
Câu hỏi duy nhất (cửa 1): máy có biết trước thị trường ở kèo chấp bàn cả trận không. Luật khóa 28/12/2026, không chỉnh giữa chừng:
  • Vào sổ đo: mỗi trận một kèo chấp bàn cả trận, mọi tier, EV từ 2%, giá Pinnacle, trừ La Liga. Lấy đúng cửa, mốc, giá của
    LƯỢT PHÂN TÍCH ĐẦU TIÊN (đọc từ lịch sử git của hồ sơ ngày); lượt sau có đổi cũng không thay.
  • Giá sát giờ đá: ảnh Pinnacle cuối cùng trước bóng lăn, trong 10 phút (khuon/chup_gia.py --gio-da), đúng mốc ban đầu.
    Giá dịch = xác suất công bằng sát giờ ÷ xác suất công bằng lúc vào − 1 (dương = về phía máy). Không thay bằng nhà khác.
  • Xét ĐÚNG MỘT LẦN khi đủ 150 kèo đo được đầu tiên: ĐẠT khi cận dưới khoảng 95% nằm trên 0. Thiếu giá quá 10% thì không
    kết luận. Hết 28/02/2027 chưa đủ 150 kèo thì là chưa đủ bằng chứng.
Quant B chọn (bản giấy, chỉ để xem): lấy giá làm gốc, tin máy một nửa phần lệch khỏi giá: p = giá + 50% × (máy − giá);
  chọn khi EV theo p từ 2%. Kèo được chọn luôn nằm trong sổ đo. Số này KHÔNG thay luật cửa 1.
Sổ: results/quant_b.json (giá vào khóa khi ghi lần đầu, giá sát giờ khóa khi đo được) → commit cùng hồ sơ ngày.
CLI: python3 -B rules/quant_b.py                                          (nối sổ, in tiến độ)
     python3 -B rules/quant_b.py tuan 2026-12-29 2027-01-03 --ra <tệp>     (RR tuần: kế hoạch ghi tab 'Quant B chạy thử')
"""
import argparse
import datetime as dt
import json
import random
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from khuon.dinh_danh import cung_tran, utc                              # noqa: E402
from khuon.giai import GIAI                                             # noqa: E402
from rules import do_luong as DL                                        # noqa: E402
from rules import doi_tier as DT                                        # noqa: E402

TU, DEN = '2026-12-29', '2027-02-28'
DU_KEO, EV_MIN, THIEU_MAX, PHUT, BO_GIAI = 150, 0.02, 0.10, 10, ('LL',)
TIN_MAY, EV_B = 0.5, 0.02
SO = ROOT / 'results' / 'quant_b.json'
TAB, SHEET = 'Quant B chạy thử', 211
VN = dt.timezone(dt.timedelta(hours=7))
TEN_MUC = 'QUANT B • CHẠY THỬ'


# ---------- vào sổ ----------
def ngay_vn(kick):
    return utc(kick).astimezone(VN).date().isoformat()


def _vao(o):
    """Dòng sổ cho kèo chấp bàn o ở lượt phân tích đầu; kèo không đủ điều kiện vẫn trả về với 'bo' = lý do (để khóa lượt đầu)."""
    if o.get('chot') and (o.get('truoc_chot') or {}).get('odds'):      # hồ sơ chỉ còn bản chốt: EV lượt đầu không còn
        t = o['truoc_chot']
        o = dict(o, side=t['side'], line=t['line'], odds=t['odds'], t=t['t'], ev=None, sides=[], price_src='')
    r = dict(tab=o['tab'], lab=o['lab'], kick=o['kick'], side=o.get('side'), line=o.get('line'), odds=o.get('odds'), t=o.get('t'),
             ev=o.get('ev'))
    if o['tab'] in BO_GIAI:
        r['bo'] = 'La Liga theo luật riêng'
    elif None in (r['side'], r['line'], r['odds'], r['ev']) or o.get('pf') is None:
        r['bo'] = 'thiếu giá hoặc EV lượt đầu'
    elif not str(o.get('price_src') or '').startswith('Pinnacle'):
        r['bo'] = 'giá vào không phải Pinnacle'
    elif r['ev'] < EV_MIN:
        r['bo'] = 'EV dưới 2%'
    else:
        r['pf'] = o['pf']
        r['b'] = ev_b(o['ev'], o['odds'], o['pf']) >= EV_B
    return r


def ev_b(ev, odds, pf):
    """EV của Quant B: giá công bằng cộng một nửa phần máy lệch khỏi giá."""
    return (pf + TIN_MAY * ((1 + ev) / odds - pf)) * odds - 1


def noi(so, ban):
    """Nối các bản hồ sơ (cũ trước, mới sau) vào sổ: trận đã có thì giữ giá lượt đầu, chỉ cập nhật giờ đá."""
    for keo in ban:
        for o in keo:
            if o.get('mk') != 'hc' or not o.get('kick') or not o.get('mid') or not TU <= ngay_vn(o['kick']) <= DEN:
                continue
            r = so.setdefault(o['mid'], None) or _vao(o)
            if r.get('dong') is None:
                r['kick'] = o['kick']
            so[o['mid']] = r
    return so


def _git(*a, **kw):
    return subprocess.run(['git', '-C', str(ROOT), *a], capture_output=True, text=True, timeout=60, **kw)


def ban_git(ngay):
    """Mọi bản đã commit của engine_<dd-mm>.json các ngày đã cho, cũ trước. Kho chép nông thì lấy thêm lịch sử."""
    if _git('rev-parse', '--is-shallow-repository').stdout.strip() == 'true':
        goc = Path(_git('rev-parse', '--absolute-git-dir').stdout.strip()) / 'shallow'
        bien = goc.read_text().split() if goc.exists() else []
        if any(_git('log', '-1', '--format=%cs', c).stdout.strip() > '2026-12-25' for c in bien):
            if _git('fetch', '-q', '--shallow-since=2026-12-25', 'origin', 'main').returncode:
                raise RuntimeError('kho chép nông, chưa lấy được lịch sử từ 25/12')
    for n in sorted(ngay):
        tep = f'results/engine_{n[8:]}-{n[5:7]}.json'
        if (ROOT / tep).exists():
            for c in _git('log', '--reverse', '--format=%H', '--', tep).stdout.split():
                q = _git('show', f'{c}:./{tep}')
                if q.returncode == 0:
                    yield json.loads(q.stdout)


# ---------- đo và chấm ----------
def gia_dong(r, anh):
    """Xác suất công bằng và giá cửa đã chọn ở ảnh Pinnacle cuối trước giờ đá có đúng mốc; None khi thiếu."""
    nha, khach = (x.strip() for x in r['lab'].replace(' (Khách)', '').split(' (Nhà) – '))
    for a in anh:                                                       # mới nhất đứng trước
        con = (utc(r['kick']) - utc(a['luc_utc'])).total_seconds()
        if a['giai'] != r['tab'] or not 0 < con <= 60 * PHUT:
            continue
        t = next((t for t in a['tran'] if cung_tran(nha, khach, r['kick'], t['nha'], t['khach'], t['start'])), None)
        g = next((g for g in (t or {}).get('gia', {}).get('hc', ()) if g[0] == r['line']), None)
        if g:
            return dict(odds=g[1 + r['side']], pf=(1 / g[1 + r['side']]) / (1 / g[1] + 1 / g[2]), luc=a['luc_utc'])
    return None


def cham(r, az):
    """Chấm kèo lượt đầu theo tỉ số trong ô kết quả 'FT 2–1 | …': (chữ, lãi 1R)."""
    m = re.search(r'FT (\d+)[–-](\d+)', az or '')
    if not m:
        return None
    hieu = (int(m[1]) - int(m[2])) * (1 if r['side'] == 0 else -1) + (r['line'] if r['side'] == 0 else -r['line'])
    ve = {0.25: (0.0, 0.5), 0.75: (0.5, 1.0)}.get(hieu % 1)
    phan = [hieu] if ve is None else [hieu - 0.25, hieu + 0.25]
    rr = sum((r['odds'] - 1) if x > 0 else -1 if x < 0 else 0 for x in phan) / len(phan)
    thang = sum((x > 0) - (x < 0) for x in phan) / len(phan)
    return {1: 'Thắng', .5: 'Thắng nửa', 0: 'Hoàn', -.5: 'Thua nửa', -1: 'Thua'}[thang], rr


def do(so, anh, ket_qua):
    """Điền giá sát giờ và kết quả còn thiếu; đã điền thì khóa."""
    for mid, r in so.items():
        if r.get('bo'):
            continue
        if not r.get('dong') and (g := gia_dong(r, anh)):
            r['dong'] = g
        if not r.get('kq') and (k := cham(r, ket_qua.get(mid))):
            r['kq'], r['rr'] = k[0], round(k[1], 4)
    return so


def doc_so():
    return json.loads(SO.read_text(encoding='utf-8')) if SO.exists() else dict(tuan=[], keo={})


def nap(thu_muc=None):
    """Đọc sổ, nối hồ sơ mới, đo, lưu lại. Ngày cũ hơn 10 ngày so với trận mới nhất trong sổ đã khóa nên không đọc lại."""
    d = doc_so()
    cu = json.dumps(d, sort_keys=True)
    dau = max((dt.date.fromisoformat(ngay_vn(r['kick'])) for r in d['keo'].values()), default=dt.date.fromisoformat(TU)) - dt.timedelta(days=10)
    moi_ngay = [(dau + dt.timedelta(days=i)).isoformat() for i in range((dt.date.fromisoformat(DEN) - dau).days + 1)]
    noi(d['keo'], ban_git([n for n in moi_ngay if n >= TU]))
    kq = {}
    for f in Path(thu_muc or ROOT / 'results').glob('ket_qua_*.json'):
        q = json.loads(f.read_text(encoding='utf-8'))
        if isinstance(q, dict) and str(q.get('ngay')) >= TU:
            kq |= {o['mid']: o['az'] for o in q.get('keo') or () if o['mk'] == 'hc' and o.get('mid') and o.get('az')}
    do(d['keo'], DL.doc_anh(TU, DEN), kq)
    if json.dumps(d, sort_keys=True) != cu:
        SO.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
    return d


# ---------- tổng kết ----------
def dich(r):
    return r['dong']['pf'] / r['pf'] - 1


def khoang(v, lan=10000):
    """Khoảng 95% của trung bình, lấy mẫu lại theo trận (mỗi trận một kèo), hạt giống cố định."""
    if len(v) < 10:
        return None
    r = random.Random(28)
    tb = sorted(sum(r.choices(v, k=len(v))) / len(v) for _ in range(lan))
    return tb[int(lan * .025)], tb[int(lan * .975)]


def da_da(so, luc=None):
    """Kèo trong sổ đo đã qua giờ đá, theo thứ tự giờ đá."""
    luc = luc or dt.datetime.now(dt.timezone.utc)
    return sorted((r for r in so.values() if not r.get('bo') and utc(r['kick']) <= luc), key=lambda r: (utc(r['kick']), r['lab']))


def xet(so, luc=None):
    """Kết quả cửa 1: (nhãn, số đo được, số thiếu, giá dịch TB, khoảng 95%). Đủ 150 thì chốt trên đúng 150 kèo đầu."""
    luc = luc or dt.datetime.now(dt.timezone.utc)
    ds, n = [], 0
    for r in da_da(so, luc):
        ds.append(r)
        n += bool(r.get('dong'))
        if n == DU_KEO:
            break
    v = [dich(r) for r in ds if r.get('dong')]
    thieu, k = len(ds) - n, khoang(v)
    if n == DU_KEO:
        nhan = 'KHÔNG KẾT LUẬN, thiếu giá quá 10%' if thieu > THIEU_MAX * len(ds) else 'ĐẠT' if k[0] > 0 else 'KHÔNG ĐẠT'
    else:
        nhan = 'CHƯA ĐỦ BẰNG CHỨNG' if luc.astimezone(VN).date().isoformat() > DEN else 'ĐANG ĐO, chưa kết luận'
    return nhan, n, thieu, (sum(v) / n if n else None), k


def _so(v, p=1):
    return f'{v:+.{p}f}'.replace('.', ',').replace('-', '−')


def _gia(v):
    """Giá luôn đủ hai số lẻ: 2,00 • 1,95 • 1,806."""
    x = f'{v:.3f}'
    return (x[:-1] if x.endswith('0') else x).replace('.', ',')


def _pt(v):
    return '—' if v is None else _so(100 * v) + '%'


def _kq(ds):
    """'3 thắng, 2 thua, 1 hoàn, +0,85R' của các kèo đã chấm (nửa kèo tính theo chiều)."""
    ds = [r for r in ds if r.get('kq')]
    if not ds:
        return None
    d = [sum(r['kq'].startswith(x) for r in ds) for x in ('Thắng', 'Thua', 'Hoàn')]
    return f"{d[0]} thắng, {d[1]} thua, {d[2]} hoàn, {_so(sum(r['rr'] for r in ds), 2)}R"


def tien_do(so, luc=None):
    nhan, n, thieu, tb, _ = xet(so, luc)
    ds = da_da(so, luc)
    if not ds:
        return f'Tới nay: 0/{DU_KEO} kèo đo xong, chưa có gì để kết luận.'
    ra = f'Tới nay: {n}/{DU_KEO} kèo đo xong' + (f' (thiếu giá {thieu})' if thieu else '')
    if tb is not None:
        ra += f', giá dịch về phía máy trung bình {_pt(tb)}'
    ra += f'. {nhan[0]}{nhan[1:].lower() if nhan.startswith("ĐANG") else nhan[1:]}.'
    if k := _kq([r for r in ds if r.get('b')]):
        ra += f' Kèo Quant B chọn: {k} nếu vào 1R mỗi kèo.'
    return ra


# ---------- mục riêng cuối tin phân tích và tin chốt ----------
def _doi_gia(r, o):
    """Giá đã đổi thế nào từ lượt phân tích đầu tới lượt chốt o, nhìn từ cửa đã vào sổ."""
    if o.get('line') is None or o.get('pf') is None or not o.get('odds'):
        return 'chưa có giá mới'
    if o['line'] == r['line']:
        gia = next((s['odds'] for s in o.get('sides') or () if s['side'] == r['side']), None)
        d = (o['pf'] if o['side'] == r['side'] else 1 - o['pf']) / r['pf'] - 1
        huong = 'giá gần như đứng yên' if abs(d) < 0.005 else f"giá đi {'về phía máy' if d > 0 else 'ngược máy'} {_pt(abs(d))[1:]}"
        return (f"nay {_gia(gia)}, " if gia else '') + huong
    thuan = (o['line'] < r['line']) == (r['side'] == 0)                 # mốc ghi theo đội nhà
    return f"mốc nay là {DT.cua(dict(o, side=r['side'], mk='hc')).replace(' FT', '')}, thị trường đi {'về phía máy' if thuan else 'ngược máy'}"


def muc_tin(keo, chot=False, so=None, luc=None):
    """Các dòng của mục riêng cuối tin. Lỗi đọc sổ không được làm hỏng lượt phân tích hay lượt chốt."""
    hc = [o for o in keo if o['mk'] == 'hc' and o.get('kick') and TU <= ngay_vn(o['kick']) <= DEN]
    if not hc:
        return []
    ra = [f'{TEN_MUC} (chỉ trên giấy, không phải kèo để vào)']
    try:
        if so is None:
            so = noi(doc_so()['keo'], ban_git({ngay_vn(o['kick']) for o in hc}))
        noi(so, [keo])                                                  # trận vừa phân tích, chưa commit
        dem = 0
        for o in sorted(hc, key=lambda o: (utc(o['kick']), o['lab'])):
            r = so[o['mid']]
            if r.get('bo'):
                continue
            dem += 1
            tran = o['lab'].replace(' (Nhà)', '').replace(' (Khách)', '')
            dong = f"• {utc(o['kick']).astimezone(VN):%H:%M} {tran}: {DT.cua(dict(r, mk='hc')).replace(' FT', '')} @{_gia(r['odds'])}"
            if chot:
                dong += f' lúc phân tích, {_doi_gia(r, o)}'
            ra.append(dong + (' • Quant B CHỌN' if r['b'] else ' • Quant B không chọn, chỉ đo giá'))
        if not dem:
            ra.append('• Không có kèo nào vào sổ đo ở lượt này.')
        ra.append(tien_do(so, luc))
    except Exception as exc:
        ra.append(f'• Chưa lập được mục này: {exc}')
    return ra


# ---------- tab Sheet ----------
THU_NGHIEM = [
    ('Quant B, cửa 1', 'Máy có biết trước thị trường ở chấp bàn không', 'Đủ 150 kèo, chậm nhất 28/02/2027', 'Xét chính, luật đã khóa'),
    ('La Liga, quy chuẩn riêng', '6 tiêu chí chia đều cho 5 loại kèo chính', '31/01/2027', 'Theo luật riêng anh đã duyệt'),
    ('Trần hạ một bậc lúc T−20', 'Kèo rớt nhiều bậc lúc chốt có nên chỉ rớt một', '31/01/2027', 'Thăm dò'),
    ('Shadow và nhãn giá', 'Kèo rớt hạng vì lỗi nhỏ có đáng giữ không', '31/01/2027', 'Thăm dò'),
    ('Chấp góc và La Liga, ba biến thể', 'Bỏ bước hạ lệch giá, co mô hình, so góc từng đội', '31/01/2027', 'Thăm dò'),
    ('Siết chấp góc khi đội hình lệch', 'Đội hình khớp dưới 80% thì bỏ chấp góc', '31/01/2027', 'Thăm dò'),
    ('Cờ odds lạ, cờ ăn may', 'Kèo dính cờ có thua nhiều hơn không', '31/01/2027, ăn may đủ 100 kèo', 'Thăm dò'),
    ('Tiêu chí còn yếu, hai bộ trọng số', 'Chấp góc, góc hiệp 1, thẻ, trọng tài', '31/01/2027', 'Thăm dò'),
    ('Độ tin từng loại kèo', 'Nhãn cao, vừa, thấp có đúng không', '31/01/2027', 'Thăm dò'),
    ('Điểm sức mạnh đội hình', 'Đội hình thật yếu đi có báo trước kết quả không', '31/01/2027', 'Thăm dò'),
    ('Kèo rung giờ nghỉ', 'Kèo giữa hiệp có lãi không', 'Đủ 50 kèo', 'Thăm dò'),
    ('Anti soi ngược', 'Kèo bị soi là nguy có thua nhiều hơn không', 'Đủ 30 kèo', 'Thăm dò'),
    ('Kèo Tài bị câm', 'Có đọc trước được trận Tài mà ra Xỉu không', 'Đủ 50 kèo câm', 'Thăm dò'),
]
COT = 'ABCDEFGHIJKL'
D_TUAN, SO_TUAN, D_THU, D_CT = 10, 12, 25, 42       # dòng tiêu đề bảng của ba mục
DAU_TUAN = ['Tuần', 'Kèo vào sổ', 'Đo được', 'Thiếu giá', 'Giá dịch trong tuần', 'Cộng dồn đo được', 'Giá dịch cộng dồn', 'Khoảng 95% cộng dồn',
            'Mọi kèo trong sổ (1R mỗi kèo)', 'Kèo Quant B chọn', 'Kết quả Quant B (1R mỗi kèo)', 'Đọc']
DAU_CT = ['Tuần', 'Giờ đá (VN)', 'Giải', 'Trận', 'Kèo lúc phân tích', 'Tier thật', 'Giá vào', 'Giá sát giờ đá', 'Giá dịch', 'Quant B', 'Kết quả', 'RR (1R)']


def _tuan_cua(r, tuan):
    n = ngay_vn(r['kick'])
    return next((_ten_tuan(t) for t in tuan if t[0] <= n <= t[1]), '')


def _ten_tuan(t):
    a, b = (dt.date.fromisoformat(x) for x in t)
    return f'{a:%d/%m}–{b:%d/%m/%Y}'


def bang(d, luc=None):
    """Toàn bộ chữ của tab: {ô: chữ}. Dựng lại từ sổ mỗi lần nên chạy lại không nhân đôi."""
    luc = luc or dt.datetime.now(dt.timezone.utc)
    so, tuan = d['keo'], sorted(d['tuan'])
    if len(tuan) > SO_TUAN:
        raise ValueError(f'quá {SO_TUAN} tuần, bảng tuần không đủ chỗ')
    o = {}

    def dong(r, v):
        for c in range(len(COT)):
            o[f'{COT[c]}{r}'] = v[c] if c < len(v) else ''
    nhan, n, thieu, tb, k = xet(so, luc)
    o['A1'] = 'QUANT B • CHẠY THỬ (chưa áp vào kèo thật)'
    o['A2'] = ('Chạy trên giấy từ trận 29/12/2026. Không đổi tier, R, Ưu tiên hay kèo trong tin. Cập nhật mỗi lần anh bảo tính RR tuần. '
               'Giá dịch dương nghĩa là sau khi máy chọn, thị trường đi theo máy.')
    o['A4'], o['B4'] = 'Cửa 1', (f'{nhan} • {n}/{DU_KEO} kèo đo xong, thiếu giá {thieu}'
                                 + (f' • giá dịch trung bình {_pt(tb)}' if tb is not None else '')
                                 + (f', khoảng 95% từ {_pt(k[0])} tới {_pt(k[1])}' if k else '') + ' • hạn 28/02/2027')
    o['A5'], o['B5'] = 'Cửa 2', 'Chưa mở. Cần 200 kèo mới sau khi cửa 1 đạt: giá vào phải tốt hơn giá công bằng sát giờ đá.'
    o['A6'], o['B6'] = 'Cửa 3', 'Chưa mở. Cần 500 vé thật mức nhỏ, giá mua được vẫn đạt như cửa 2.'
    o[f'A{D_TUAN - 2}'] = '1. TỔNG KẾT TỪNG TUẦN'
    dong(D_TUAN - 1, DAU_TUAN)
    xong = da_da(so, luc)
    for i in range(SO_TUAN):
        if i >= len(tuan):
            dong(D_TUAN + i, [])
            continue
        t = tuan[i]
        cd = [r for r in xong if ngay_vn(r['kick']) <= t[1]]
        w = [r for r in cd if ngay_vn(r['kick']) >= t[0]]
        dw, dc = [dich(r) for r in w if r.get('dong')], [dich(r) for r in cd if r.get('dong')]
        kc, b = khoang(dc), [r for r in w if r['b']]
        dong(D_TUAN + i, [_ten_tuan(t), str(len(w)), str(len(dw)), str(len(w) - len(dw)), _pt(sum(dw) / len(dw) if dw else None), f'{len(dc)}/{DU_KEO}',
                          _pt(sum(dc) / len(dc) if dc else None), f'{_pt(kc[0])} tới {_pt(kc[1])}' if kc else 'Chưa đủ 10 kèo', _kq(w) or '—',
                          str(len(b)), _kq(b) or '—', 'Chưa kết luận' if len(dc) < DU_KEO else nhan])
    o[f'A{D_THU - 2}'] = '2. SỔ THÍ NGHIỆM • phần nào đẹp vẫn phải thử tiếp trên kèo mới, chưa áp ngay'
    for i, (a, b, c, e) in enumerate([('Phần thử', 'Đang xem điều gì', 'Xét khi nào', 'Loại')] + THU_NGHIEM):
        dong(D_THU - 1 + i, [a, '', '', b, '', '', '', c, '', '', e])
    o[f'A{D_CT - 2}'] = '3. CHI TIẾT TỪNG KÈO TRONG SỔ ĐO'
    dong(D_CT - 1, DAU_CT)
    ct = sorted((r for r in so.values() if not r.get('bo')), key=lambda r: (utc(r['kick']), r['lab']))
    for i, r in enumerate(ct):
        qua = utc(r['kick']) <= luc
        dong(D_CT + i, [_tuan_cua(r, tuan), f"{utc(r['kick']).astimezone(VN):%d/%m %H:%M}", GIAI[r['tab']]['tab'],
                        r['lab'].replace(' (Nhà)', '').replace(' (Khách)', ''), DT.cua(dict(r, mk='hc')).replace(' FT', ''), r['t'], _gia(r['odds']),
                        _gia(r['dong']['odds']) if r.get('dong') else 'Thiếu giá' if qua else 'Chờ giờ đá', _pt(dich(r)) if r.get('dong') else '—',
                        'Chọn' if r['b'] else 'Không chọn', r.get('kq') or 'Chờ', _so(r['rr'], 2) + 'R' if r.get('kq') else '—'])
    for i in range(len(ct), len(ct) + 5):                               # dọn vài dòng dưới bảng
        dong(D_CT + i, [])
    return o


def ke_hoach(o):
    """Kế hoạch cho tools/ghi_sheet_sa.py; chữ có nháy đơn đứng đầu để Sheet không đổi thành ngày hay số."""
    return dict(tab=TAB, changes=[dict(cell=c, value="'" + v if v else '') for c, v in o.items()])


def khung_tab(sheet, ten, vi_tri, bang_, dong_ke, gop_o):
    """Requests tạo một tab 12 cột cùng kiểu: bang_ = dòng đầu các bảng, dong_ke = (dòng đầu, số dòng), gop_o = (dòng, cột đầu, cột cuối)."""
    mau = lambda h: dict(zip(('red', 'green', 'blue'), (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))))
    vung = lambda r0, r1, c0=0, c1=12: dict(sheetId=sheet, startRowIndex=r0 - 1, endRowIndex=r1, startColumnIndex=c0, endColumnIndex=c1)

    def kieu(v, nen=None, chu='000000', dam=False, co=10, **kw):
        f = dict(textFormat=dict(fontFamily='Arial', fontSize=co, bold=dam, foregroundColor=mau(chu)), wrapStrategy='WRAP', verticalAlignment='MIDDLE', **kw)
        if nen:
            f['backgroundColor'] = mau(nen)
        return {'repeatCell': dict(range=v, cell=dict(userEnteredFormat=f), fields='userEnteredFormat(' + ','.join(f) + ')')}
    dam = '1E3A59'
    ra = [{'addSheet': dict(properties=dict(sheetId=sheet, title=ten, index=vi_tri, gridProperties=dict(rowCount=400, columnCount=12, hideGridlines=True)))},
          kieu(vung(1, 400)), kieu(vung(1, 1), dam, 'FFFFFF', True, 15)]
    for i, w in enumerate((150, 110, 125, 270, 190, 120, 110, 180, 210, 110, 210, 170)):
        ra.append({'updateDimensionProperties': dict(range=dict(sheetId=sheet, dimension='COLUMNS', startIndex=i, endIndex=i + 1),
                                                     properties=dict(pixelSize=w), fields='pixelSize')})
    ra += [{'mergeCells': dict(range=vung(*v), mergeType='MERGE_ALL')} for v in
           [(r, r) for r in (1, 2, *(b - 2 for b in bang_))] + [(r, r, a, b) for r, a, b in gop_o]]
    ra += [kieu(vung(b - 2, b - 2), dam, 'FFFFFF', True, 11) for b in bang_]
    ra += [kieu(vung(b - 1, b - 1), 'D9E6F2', dam=True) for b in bang_]
    vien = dict(style='SOLID', color=mau('D0D7DE'))
    for a, b in [(d - 1, d + n - 1) for d, n in dong_ke] + [(bang_[-1] - 1, 400)]:
        ra.append({'updateBorders': dict(range=vung(a, b), innerHorizontal=vien, bottom=vien)})
    return ra


def dung_tab():
    """Requests tạo tab và định dạng, chỉ dùng một lần."""
    ra = khung_tab(SHEET, TAB, 11, [D_TUAN, D_THU, D_CT], [(D_TUAN, SO_TUAN), (D_THU, len(THU_NGHIEM))],
                   [(r, 1, 12) for r in (4, 5, 6)] + [(r, a, b) for r in range(D_THU - 1, D_THU + len(THU_NGHIEM)) for a, b in ((0, 3), (3, 7), (7, 10), (10, 12))])
    nen = {'red': 0xF2 / 255, 'green': 0xF9 / 255, 'blue': 1.0}
    return ra + [{'repeatCell': dict(range=dict(sheetId=SHEET, startRowIndex=3, endRowIndex=6, startColumnIndex=0, endColumnIndex=12),
                                     cell=dict(userEnteredFormat=dict(backgroundColor=nen)), fields='userEnteredFormat(backgroundColor)')}]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='viec')
    p = sub.add_parser('tuan')
    p.add_argument('tu'); p.add_argument('den'); p.add_argument('--ra', required=True)
    p = sub.add_parser('dung-tab')
    p.add_argument('--ra', required=True)
    a = ap.parse_args(argv)
    if a.viec == 'dung-tab':
        Path(a.ra).write_text(json.dumps([dict(requests=dung_tab())], ensure_ascii=False), encoding='utf-8')
        print(f"{len(dung_tab())} requests → {a.ra}")
        return 0
    d = nap()
    if a.viec == 'tuan':
        dt.date.fromisoformat(a.tu), dt.date.fromisoformat(a.den)
        if a.den >= TU:                                                 # tuần trước 29/12 chưa có gì để đo
            d['tuan'] = sorted([t for t in d['tuan'] if t[1] < a.tu or t[0] > a.den] + [[a.tu, a.den]])
            SO.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
        k = ke_hoach(bang(d))
        Path(a.ra).write_text(json.dumps(k, ensure_ascii=False, indent=0), encoding='utf-8')
        print(f"Kế hoạch ghi tab '{TAB}': {len(k['changes'])} ô → {a.ra}")
    bo = {}
    for r in d['keo'].values():
        bo[r.get('bo') or 'vào sổ đo'] = bo.get(r.get('bo') or 'vào sổ đo', 0) + 1
    print(TEN_MUC, '•', ', '.join(f'{k}: {v}' for k, v in sorted(bo.items(), key=lambda x: -x[1])))
    print(tien_do(d['keo']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
