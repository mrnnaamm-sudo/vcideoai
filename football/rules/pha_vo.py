"""PHÁ VỠ GIÁ • CHẠY THỬ (Nam 01/01/2027 00:24 "Nếu có các phương pháp, mô hình lqan đến Price Action … hiệu quả có thể áp dụng vào mô hình bóng đá hiện tại
thì có thể chạy thử"; mọi tab, trận từ 02/01/2027 giờ VN) – ĐANG THỬ, chỉ ghi sổ trên giấy SAU trận: KHÔNG đổi tier, R đề xuất, Ưu tiên, Sheet, A1,
Quant B; KHÔNG in gì trong tin phân tích hay tin chốt; không gửi app.

  • Kèo giấy "phá vỡ lúc ra đội hình": chấp bàn và Tài/Xỉu bàn cả trận. Mỗi phút từ T−90 tới T−40, mốc Pinnacle gần 50% nhất; khả năng ăn (đã bỏ biên)
    của một cửa tăng từ 1,5 điểm trong 15 phút thì 1 phút sau tìm giá cao nhất cùng mốc cùng cửa ở 1xBet, Stake, SBOBET, SingBet, Betano (hai cửa đang mở,
    giá cửa này đổi lần cuối không quá 60 phút). Giá × khả năng ăn theo Pinnacle lúc đó ≥ 1,02 thì vào 1R. Mỗi trận mỗi loại kèo tối đa một kèo, kèo đầu tiên.
  • Đo: giá vào so với giá hợp lý 1 phút trước giờ đá, lãi lỗ vốn 1R, nhà đó có hạ giá trong 15 phút sau không (giá còn sống hay giá chết).
  • Cấu trúc giá: với kèo máy đã chọn, đường giá 24 tiếng tới T−20 có hai đỉnh và hai đáy gần nhất cùng cao dần (thuận) hay cùng thấp dần (ngược).
  • Luật khóa trước khi đo (/mnt/project-files/price_action_01-01/LUAT.md), không chỉnh giữa chừng; xét ĐÚNG MỘT LẦN ở 150 kèo giấy đầu tiên.
Lịch sử giá OddsPapi sau trận, 2 lần gọi mỗi trận, không tốn lượt; lịch trận dùng chung với bien_dong. Khóa ở biến ODDSPAPI_KEY, không in ra.
Lỗi ở đây không được làm hỏng lượt chấm. Sổ: results/pha_vo.json (nối lúc chấm) → commit cùng hồ sơ ngày.
CLI: python3 -B rules/pha_vo.py   (nối sổ, in tiến độ)
"""
import json
import random
import statistics as st
import sys
from bisect import bisect_right
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from khuon.dinh_danh import utc                                         # noqa: E402
from rules import bien_dong as BD                                       # noqa: E402

TU, DEN, DU = '2027-01-02', '2027-06-30', 150
KHUNG, CUA_SO, NHAY, TRE, TUOI, LOI = (-90, -40), 15, 1.5, 1, 60, 1.02  # phút, phút, điểm %, phút, phút, lời dự kiến tối thiểu
NHA = ('1xbet', 'stake', 'sbobet', 'singbet', 'betano')
LOAI = ('hc', 'tot')
SO = ROOT / 'results' / 'pha_vo.json'
TEN = 'PHÁ VỠ GIÁ • CHẠY THỬ (Price action, chỉ ghi sổ, không đổi tier/R)'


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
    may = [dict(mk=o['mk'], line=o['line'], side=o['side'], odds=o['odds'], t=o['t'], kq=o['res'], ct=c) for o in ds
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
        s += f"\nKèo máy có cấu trúc giá {ten}: {len(v)} kèo" + (f', {p(sum(v))}R' if v else '')
    if n < DU:
        return s
    g, l = khoang([[k['dong'] for k in v] for v in nhom]), khoang([[k['lai'] for k in v] for v in nhom])
    dat = g[1] > 0 and l[0] > 0
    return (f'ĐỦ {DU} KÈO PHÁ VỠ GIÁ, BÁO NAM:\n{s}\nGiá vào so với giá sát giờ {p(g[0])}% (khoảng 95% {p(g[1])} tới {p(g[2])}); lãi mỗi kèo {p(l[0])}R ({p(l[1])} tới {p(l[2])}).\n'
            + ('ĐẠT: xét bước tiếp theo, thử bắt giá thật lúc ra đội hình.' if dat else 'CHƯA ĐẠT: dừng, không áp.'))


if __name__ == '__main__':
    s_ = nap()
    print(TEN, tien_do(s_), sep='\n')
