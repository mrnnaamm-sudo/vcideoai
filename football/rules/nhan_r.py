"""R THỬ, KÈO NÊN GIẢM HAY GIỮ R (Nam 29/12/2026 16:29 "kèo chưa ổn thì giảm số R còn ổn có lợi thế thì có thể tăng thêm R hoặc giữ nguyên",
16:49 "Phần này sẽ cần test trên 150 trận rồi mới có các phương án tiếp theo", 16:52 "phần test vẫn ghi số R vào nhé",
16:53 "phải ghi rõ ra đừng ghi chưa ổn hay ổn": tin ghi thẳng GIẢM còn mấy R hay GIỮ mấy R, kèm điểm tốt, điểm xấu bằng số cụ thể;
mọi tab, trận từ 30/12/2026 giờ VN) – ĐANG THỬ.

Tin phân tích và tin chốt hiện thêm nhãn kèm R thử cạnh R đề xuất: KHÔNG đổi tier, R đề xuất, RR, Ưu tiên, Sheet hay A1.
Nhãn và R thử khóa trong hồ sơ dòng (nhan_r) ở lượt chốt; kết quả trận chỉ dùng để tính lãi lỗ. LUẬT KHÓA 29/12/2026, không chỉnh giữa chừng.

Kèo tính: có R đề xuất trên 0 lúc chốt, trừ thẻ. Điểm = tổng bảy dấu hiệu, thiếu số liệu thì 0:
  D1 đồng thuận: mô hình (pm) và phong độ (psa) đều cao hơn giá bỏ biên (pf) từ 2 điểm % → +1; một trong hai thấp hơn giá → −1.
  D2 giá chạy từ lần phân tích trước tới lúc chốt, cùng cửa cùng mốc: 1/giá tăng từ 1 điểm % (về phía mình) → +1, giảm từ 1 điểm % → −1.
  D3 EV từ 15% → −1 (lệch giá quá nhiều thường là máy sai).
  D4 bước 28, 30(c), 14(8), 14(8b), 20(d), 27, 37(a) hạ bậc hoặc ghi 'phản bác' → −1; không có mà 27, 28, 30(c) ghi 'ủng hộ' → +1.
  D5 dính CỜ ODDS LẠ → −1.   D6 dính CỜ ĂN MAY → −1.
  D7 loại kèo đó ở tier A/B, chỉ các ngày trước ngày đá: tổng lãi 1R ÷ (số kèo + 20) từ +5% → +1, từ −5% trở xuống → −1.
Nhãn: từ +2 'ổn'; từ −1 trở xuống 'chưa ổn'; còn lại 'thường'.
R thử hiện trong tin (GIU): ổn giữ nguyên, thường giữ nguyên, chưa ổn × 0,5; trần A/B 2R, C+ 0,8R, C 0,5R; làm tròn 0,1R, thấp nhất 0,1R (không bỏ kèo).
Đo thêm trong sổ, không hiện trong tin: TANG = như GIU nhưng ổn × 1,25; DEM = GIU thêm trần 15R một đêm (12:00 trưa tới 12:00 trưa hôm sau),
  tính dần theo giờ đá, chỉ cắt khi quá: chưa ổn trước, rồi thường, ổn cuối cùng.
Đủ DU_TRAN trận đầu tiên (theo giờ đá, đã chấm, có ít nhất một kèo tính) thì báo Nam NGAY, xét đúng một lần theo ket_luan().
CLI: python3 -B rules/nhan_r.py [--csv <tệp>]
"""
import collections
import datetime as dt
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from rules import co_odds as CO, do_tin as DTIN, phong_do_thu as PDT, r_de_xuat as RDX    # noqa: E402
from rules.co_odds import AB, _RR                                       # noqa: E402

NGAY = dt.date(2026, 12, 30)
DU_TRAN = 150
TRAN_DEM, SAN = 15.0, 0.1
TRAN_KEO = {'C+': 0.8, 'C': 0.5}                                        # A/B: 2R
HE_SO = {'GIU': {'ổn': 1.0, 'thường': 1.0, 'chưa ổn': 0.5}, 'TANG': {'ổn': 1.25, 'thường': 1.0, 'chưa ổn': 0.5}}
TEN_NHAN = {'ổn': 'Nhiều điểm tốt (giữ R)', 'thường': 'Bình thường (giữ R)', 'chưa ổn': 'Nhiều điểm xấu (giảm R)'}
_XAU = {'27': 'đội hình bất lợi cho cửa này', '28': 'lối đá hai đội bất lợi cho cửa này', '30(c)': 'thế trận góc bất lợi cho cửa này',
        '14(8)': 'đội được chọn đang sa sút', '14(8b)': '5 trận gần nhất ít ăn cửa này', '20(d)': 'đội nhà hay thua đậm trên sân mình',
        '37(a)': 'đội hình chính thức khác xa dự kiến'}
_TOT = {'27': 'đội hình có lợi cho cửa này', '28': 'lối đá hai đội có lợi cho cửa này', '30(c)': 'thế trận góc có lợi cho cửa này'}
TEN_R = {'NAY': 'R đề xuất đang dùng', 'GIU': 'R thử ghi trong tin', 'TANG': 'R thử, kèo nhiều điểm tốt tăng 1/4', 'DEM': 'R thử, thêm trần 15R một đêm'}
NHAN = ('ổn', 'thường', 'chưa ổn')
BUOC = ('28', '30(c)', '14(8)', '14(8b)', '20(d)', '27', '37(a)')
TEN = 'R THỬ (ĐANG THỬ, không đổi tier/R đề xuất)'
MIN_KEO, P_DAT = 30, 0.05
_so = lambda x, n=1, dau=False: f'{x:{"+" if dau else ""}.{n}f}'.replace('.', ',')


# ---------- nhãn, chỉ dùng số có trước giờ đá ----------
def _d1(o):
    if None in (o.get('pm'), o.get('psa'), o.get('pf')):
        return 0
    thap = min(o['pm'] - o['pf'], o['psa'] - o['pf'])
    return 1 if thap >= 0.02 - 1e-9 else -1 if thap < -1e-9 else 0


def _d2(o):
    t = o.get('truoc_chot') or {}
    if not t.get('odds') or t.get('side') != o['side'] or t.get('line') != o['line']:
        return 0
    chay = 1 / o['odds'] - 1 / t['odds']
    return 1 if chay >= 0.01 - 1e-9 else -1 if chay <= -0.01 + 1e-9 else 0


def _buoc(o):
    """(mã bước bất lợi, mã bước có lợi)."""
    b = [(s[0], str(s[1]).lower(), s[2]) for s in o.get('steps') or () if s[0] in BUOC]
    return [m for m, chu, ha in b if ha or 'phản bác' in chu], [m for m, chu, _ in b if 'ủng hộ' in chu and m in _TOT]


def _d4(o):
    xau, tot = _buoc(o)
    return -1 if xau else int(bool(tot))


def _d7(o, ngay, cu):
    v = [r for n, r in cu.get(o['mk'], ()) if n < ngay]
    q = sum(v) / (len(v) + 20)
    return 1 if q >= 0.05 - 1e-9 else -1 if q <= -0.05 + 1e-9 else 0


def diem(o, hc, ngay, cu):
    """Bảy dấu hiệu của một kèo. hc: mốc chấp bàn của trận; cu: {loại kèo: [(ngày, lãi 1R)]} của kèo A/B đã chấm."""
    return dict(D1=_d1(o), D2=_d2(o), D3=-int((o.get('ev') or 0) >= 0.15 - 1e-9), D4=_d4(o), D5=-int(bool(CO.xet(o, hc)[0])),
                D6=-int(bool((PDT.an_may(o) or {}).get('co'))), D7=_d7(o, ngay, cu))


def nhan(d):
    s = sum(d.values())
    return 'ổn' if s >= 2 else 'chưa ổn' if s <= -1 else 'thường'


def _cu(thu_muc=None):
    cu = collections.defaultdict(list)
    for o in DTIN.doc(thu_muc):
        if o['t'] in AB:
            cu[o['mk']].append((o['ngay'], _RR[o['res']](o['odds'])))
    return cu


def _tinh(o):
    """Kèo có trong phép thử: trận từ NGAY, có giá, có R đề xuất trên 0, trừ thẻ."""
    return bool(o.get('mk') not in (None, 'card') and o.get('kick') and RDX.ngay_vn(o['kick']) >= NGAY and CO._du(o) and (RDX.r_cua(o) or 0) > 0)


def r_thu(o, n, cach='GIU'):
    return max(SAN, round(min(TRAN_KEO.get(o['t'], 2.0), RDX.r_cua(o) * HE_SO[cach][n]) + 1e-9, 1))


def _nhan_dong(o, hc, cu):
    ngay = str(RDX.ngay_vn(o['kick']))
    d = diem(o, hc, ngay, cu)
    v = [r for n, r in cu.get(o['mk'], ()) if n < ngay]
    return dict(n=nhan(d), d=d, r=r_thu(o, nhan(d)), lk=[sum(r > 0 for r in v), sum(r < 0 for r in v), round(sum(v), 1)],
                cl=[CO.NHOM[m]['ten'] for m in CO.xet(o, hc)[0]])


def gan(keo, thu_muc=None):
    """Ghi o['nhan_r'], chạy sau khi R đề xuất đã xong. Lỗi ở đây không được làm hỏng lượt; không đụng trường nào khác."""
    for o in keo:
        o.pop('nhan_r', None)
    try:
        moc, cu = CO._moc_chap(keo), _cu(thu_muc)
    except Exception as exc:
        print(f'R thử: chưa tính được – {exc}', file=sys.stderr)
        return
    for o in keo:
        try:
            if _tinh(o):
                o['nhan_r'] = _nhan_dong(o, moc.get(str(o['mid'])), cu)
        except Exception as exc:
            print(f'R thử: chưa tính được {o.get("lab")} – {exc}', file=sys.stderr)


# ---------- chữ trong tin ----------
def _pt(x, gia):
    """Hai số %; làm tròn mà trùng nhau thì thêm một số lẻ."""
    n = int(round(100 * x) == round(100 * gia))
    return _so(100 * x, n) + '%', _so(100 * gia, n) + '%'


def ly_do(o):
    """(các điểm tốt, các điểm xấu) bằng lời kèm số cụ thể."""
    d, tot, xau = o['nhan_r']['d'], [], []
    if d['D1']:
        ten = (('máy tính', o['pm']), ('phong độ 15 trận', o['psa']))
        if d['D1'] > 0:
            tot.append(f"{' và '.join(f'{k} {_so(100 * x, 0)}%' for k, x in ten)}, đều cao hơn mức {_so(100 * o['pf'], 0)}% của giá")
        else:
            xau += ['{} chỉ {}, thấp hơn mức {} của giá'.format(k, *_pt(x, o['pf'])) for k, x in ten if x < o['pf'] - 1e-9]
    if d['D2']:
        gia = f"từ {_so(o['truoc_chot']['odds'], 2)} {'xuống' if d['D2'] > 0 else 'lên'} {_so(o['odds'], 2)}"
        (tot if d['D2'] > 0 else xau).append(('giá chạy về phía mình ' if d['D2'] > 0 else 'giá chạy ngược mình ') + gia)
    if d['D3']:
        xau.append(f"lời dự kiến tới {_so(100 * o['ev'], 0)}%, cao bất thường, dễ là máy tính sai")
    ma = _buoc(o)[d['D4'] > 0]
    if d['D4']:
        (tot if d['D4'] > 0 else xau).append(', '.join(dict.fromkeys((_TOT if d['D4'] > 0 else _XAU)[m] for m in ma)))
    if d['D5']:
        xau.append('thuộc nhóm kèo từng thua nhiều: ' + ', '.join(o['nhan_r']['cl']))
    if d['D6']:
        xau.append('đội được chọn gần đây thắng nhờ may, ghi bàn nhiều hơn mức sút trúng đích')
    t, b, lai = o['nhan_r']['lk']
    if d['D7']:
        (tot if d['D7'] > 0 else xau).append(f"kèo {DTIN.TEN.get(o['mk'], o['mk'])} tier A/B tới nay {t} thắng {b} thua, {'lãi' if lai > 0 else 'lỗ'} {_so(abs(lai))}R")
    return tot, xau


def lenh(o):
    """GIẢM còn mấy R, hay GIỮ mấy R."""
    r, m, n = RDX.r_cua(o), o['nhan_r']['r'], o['nhan_r']['n']
    if m < r:
        return f"GIẢM còn {RDX.chu(m)} (R đề xuất {RDX.chu(r)})" + ('' if n == 'chưa ổn' else ', vì mỗi kèo tối đa 2R')
    return f'GIỮ {RDX.chu(r)}' + (', đã ở mức thấp nhất dù nhiều điểm xấu' if n == 'chưa ổn' else '')


def chu(o):
    tot, xau = ly_do(o)
    return ' • '.join([lenh(o)] + [f'{k}: {"; ".join(v)}' for k, v in (('Điểm xấu', xau), ('Điểm tốt', tot))[::1 if o['nhan_r']['n'] == 'chưa ổn' else -1] if v]
                      + ([] if tot or xau else ['không có điểm tốt hay xấu nào rõ']))


def tin(o, cua):
    """Dòng dưới mọi kèo tier B trở lên có R."""
    if o.get('t') not in AB or not o.get('nhan_r'):
        return None
    return f"R THỬ (ĐANG THỬ, không thay R đề xuất) {o['tab']}{o['row']} {o['time']} {o['lab'][:38]} {cua} • tier {o['t']}: {chu(o)}"


def tin_c(keo, cua):
    """Dưới bảng nhỏ C+/C: chỉ liệt kê kèo bị giảm R; kèo còn lại giữ R nên chỉ đếm."""
    ds = [o for o in keo if o.get('t') in ('C+', 'C') and o.get('nhan_r')]
    if not ds:
        return []
    chua = sorted((o for o in ds if o['nhan_r']['r'] < RDX.r_cua(o)), key=lambda o: (o['kick'], o['tab'], o['row']))
    dong = [f"R THỬ KÈO C+ VÀ C (ĐANG THỬ, không thay R đề xuất): giảm {len(chua)}/{len(ds)} kèo, các kèo còn lại giữ R"]
    return dong + [f"- {o['lab'].replace(' (Nhà)', '').replace(' (Khách)', '')}, {cua(o)} • {o['t']}: {chu(o)}" for o in chua]


# ---------- R trong sổ ----------
def _dem(o):
    """Đêm cá cược: 12:00 trưa tới 12:00 trưa hôm sau, giờ VN (UTC+7)."""
    return (dt.datetime.fromisoformat(o['kick'].replace('Z', '+00:00')) + dt.timedelta(hours=7 - 12)).date()


def dat_r(keo):
    """x['R'] bốn cách. DEM đi theo giờ đá: tới khung nào chỉ biết kèo của khung đó và số R đã dùng trước trong đêm."""
    khung, dung = collections.defaultdict(list), collections.Counter()
    for x in keo:
        g = x['r']
        x['R'] = dict(NAY=RDX.r_cua(x['o']), GIU=g, TANG=r_thu(x['o'], x['nhan'], 'TANG'), DEM=g)
        khung[x['o']['kick']].append(x)
    for k in sorted(khung):
        ds, dem = khung[k], _dem(khung[k][0]['o'])
        qua = lambda: sum(x['R']['DEM'] for x in ds) > TRAN_DEM - dung[dem] + 1e-6
        for n in reversed(NHAN):
            while qua() and (c := [x for x in ds if x['nhan'] == n and x['R']['DEM'] > SAN + 1e-6]):
                b = max(c, key=lambda x: (x['R']['DEM'], x['o']['t'] not in AB, str(x['o']['mid']), x['o']['mk']))
                b['R']['DEM'] = round(b['R']['DEM'] - 0.1, 1)
        dung[dem] += sum(x['R']['DEM'] for x in ds)


# ---------- sổ ----------
def doc(thu_muc=None, toi_da=DU_TRAN):
    """(kèo của toi_da trận đầu tiên, số trận). Mỗi kèo: o, nhan, d, lai (vốn 1R), R bốn cách. Hồ sơ đã khóa nhan_r lúc chốt thì dùng đúng bản đó."""
    cu, ds = _cu(thu_muc), {}
    tep = [json.loads(f.read_text(encoding='utf-8')) for f in Path(thu_muc or ROOT / 'results').glob('ket_qua_*.json')]
    for d in sorted((d for d in tep if isinstance(d, dict) and d.get('keo')), key=lambda d: str(d.get('ngay'))):
        moc = CO._moc_chap(d['keo'])
        for o in d['keo']:
            if o.get('res') not in _RR or not _tinh(o):
                continue
            b = o.get('nhan_r') or _nhan_dong(o, moc.get(str(o['mid'])), cu)
            ds[str(o['mid']), o['mk']] = dict(o=o, d=b['d'], nhan=b['n'], r=b['r'], lai=_RR[o['res']](o['odds']))
    tran = sorted({(x['o']['kick'], str(x['o']['mid'])) for x in ds.values()})[:toi_da]
    keo = [x for x in ds.values() if (x['o']['kick'], str(x['o']['mid'])) in set(tran)]
    keo.sort(key=lambda x: (x['o']['kick'], str(x['o']['mid']), x['o']['mk']))
    dat_r(keo)
    return keo, len(tran)


def _hoan_vi(keo, n, lan=4000):
    """(chênh lãi 1R của nhãn n so với phần còn lại, xác suất may rủi ra chênh ít nhất như vậy khi xáo nhãn trong từng ngày)."""
    def chenh(la):
        a = [x['lai'] for x, d in zip(keo, la) if d]
        b = [x['lai'] for x, d in zip(keo, la) if not d]
        return (sum(a) / len(a) - sum(b) / len(b)) if a and b else None
    la, ngay, rn = [x['nhan'] == n for x in keo], collections.defaultdict(list), random.Random(2912)
    goc = chenh(la)
    if goc is None:
        return None, None
    for i, x in enumerate(keo):
        ngay[_dem(x['o'])].append(i)
    dem, h = 0, 1 if n == 'ổn' else -1
    for _ in range(lan):
        moi = la[:]
        for vi in ngay.values():
            v = [la[i] for i in vi]
            rn.shuffle(v)
            for i, y in zip(vi, v):
                moi[i] = y
        dem += h * chenh(moi) >= h * goc - 1e-12
    return goc, (dem + 1) / (lan + 1)


def rui_ro(keo, cach):
    """Vốn, lãi, mức sụt sâu nhất (gộp theo giờ đá), đêm tệ nhất, đêm nhiều R nhất."""
    gio, dem, von = collections.Counter(), collections.Counter(), collections.Counter()
    for x in keo:
        r = x['R'][cach]
        gio[x['o']['kick']] += r * x['lai']
        dem[_dem(x['o'])] += r * x['lai']
        von[_dem(x['o'])] += r
    c = dinh = sut = 0.0
    for k in sorted(gio):
        c += gio[k]
        dinh = max(dinh, c)
        sut = max(sut, dinh - c)
    v = sum(von.values())
    return dict(von=v, lai=c, roi=c / v if v else 0.0, sut=sut, dem_te=min(dem.values(), default=0.0), dem_r=max(von.values(), default=0.0))


def ket_luan(keo):
    """Tiêu chuẩn khóa trước, xét một lần. Không đạt thì không được đề xuất đổi R theo nhãn."""
    ab = [x for x in keo if x['o']['t'] in AB]
    chua, on = [x for x in keo if x['nhan'] == 'chưa ổn'], [x for x in ab if x['nhan'] == 'ổn']
    (_, p1), (_, p2) = _hoan_vi(keo, 'chưa ổn'), _hoan_vi(ab, 'ổn')
    giam = len(chua) >= MIN_KEO and sum(x['lai'] for x in chua) < 0 and p1 is not None and p1 <= P_DAT
    tang = len(on) >= MIN_KEO and sum(x['lai'] for x in on) > 0 and p2 is not None and p2 <= P_DAT
    pc = lambda p: '–' if p is None else _so(100 * p) + '%'
    return giam, tang, [
        f"GIẢM R kèo nhiều điểm xấu: {'ĐẠT' if giam else 'CHƯA ĐẠT'} (cần từ {MIN_KEO} kèo mọi tier, lỗ, và may rủi không quá 5%; đang có {len(chua)} kèo, "
        f"{_so(sum(x['lai'] for x in chua), 1, True)}R, may rủi {pc(p1)})",
        f"TĂNG R kèo nhiều điểm tốt: {'ĐẠT' if tang else 'CHƯA ĐẠT'} (cần từ {MIN_KEO} kèo A/B, lãi, và may rủi không quá 5%; đang có {len(on)} kèo, "
        f"{_so(sum(x['lai'] for x in on), 1, True)}R, may rủi {pc(p2)})"]


def bang(keo):
    def o_(v):
        if not v:
            return 'chưa có'
        lai = sum(x['lai'] for x in v)
        return f"{len(v)} kèo: {sum(x['lai'] > 0 for x in v)}–{sum(x['lai'] < 0 for x in v)}, {_so(lai, 1, True)}R"
    dong = ['| Nhóm (1R mỗi kèo) | Tier B trở lên | C+ và C | Tất cả |', '|---|---|---|---|']
    for n in NHAN:
        v = [x for x in keo if x['nhan'] == n]
        dong.append(f"| {TEN_NHAN[n]} | {o_([x for x in v if x['o']['t'] in AB])} | {o_([x for x in v if x['o']['t'] not in AB])} | {o_(v)} |")
    dong += ['', '| Cách đặt R | Tổng R | Lãi | Lãi trên vốn | Sụt sâu nhất | Đêm tệ nhất | Đêm nhiều R nhất | Kèo tăng / giảm R |', '|---|---|---|---|---|---|---|---|']
    for c, ten in TEN_R.items():
        k = rui_ro(keo, c)
        dong.append(f"| {ten} | {_so(k['von'])} | {_so(k['lai'], 1, True)} | {_so(100 * k['roi'], 1, True)}% | {_so(k['sut'])} | {_so(k['dem_te'], 1, True)} | {_so(k['dem_r'])} | "
                    f"{sum(x['R'][c] > x['R']['NAY'] + 1e-6 for x in keo)} / {sum(x['R'][c] < x['R']['NAY'] - 1e-6 for x in keo)} |")
    dong += ['', '| Dấu hiệu (1R mỗi kèo) | Điểm tốt | Điểm xấu |', '|---|---|---|']
    for i, ten in enumerate(('Máy và phong độ so với giá', 'Giá chạy', 'EV từ 15%', 'Đội hình, lối đá, phong độ 5 trận', 'Cờ odds lạ', 'Cờ ăn may', 'Loại kèo đang lãi hay lỗ'), 1):
        dong.append(f"| {ten} | {o_([x for x in keo if x['d'][f'D{i}'] > 0])} | {o_([x for x in keo if x['d'][f'D{i}'] < 0])} |")
    return '\n'.join(dong)


def tien_do(thu_muc=None):
    """Một dòng sau mỗi lượt chấm; đủ DU_TRAN trận thì kèm bảng và kết luận để báo Nam."""
    keo, n = doc(thu_muc)
    if n < DU_TRAN:
        dem = collections.Counter(x['nhan'] for x in keo)
        return f"{TEN}: {n}/{DU_TRAN} trận đã chấm, {len(keo)} kèo có R ({dem['chưa ổn']} kèo nhiều điểm xấu, {dem['ổn']} kèo nhiều điểm tốt)."
    return f'ĐỦ {DU_TRAN} TRẬN R THỬ, BÁO NAM:\n' + bang(keo) + '\n\n' + '\n'.join(ket_luan(keo)[2])


def ghi_csv(keo, tep):
    import csv
    from rules import doi_tier as DT
    Path(tep).parent.mkdir(parents=True, exist_ok=True)
    with open(tep, 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f)
        w.writerow(['Giờ đá (UTC)', 'Giải', 'Trận', 'Loại kèo', 'Kèo', 'Tier', 'Giá', 'EV', *(f'D{i}' for i in range(1, 8)), 'Nhãn', *TEN_R.values(), 'Kết quả', 'Lãi lỗ 1R'])
        for x in keo:
            o = x['o']
            w.writerow([o['kick'], o['tab'], o['lab'], DTIN.TEN.get(o['mk'], o['mk']), DT.cua(o), o['t'], o['odds'], o.get('ev'), *x['d'].values(), TEN_NHAN[x['nhan']],
                        *(x['R'][c] for c in TEN_R), o['res'], round(x['lai'], 3)])


if __name__ == '__main__':
    keo_, n_ = doc()
    print(tien_do())
    if keo_ and n_ < DU_TRAN:
        print(bang(keo_))
    if '--csv' in sys.argv:
        ghi_csv(keo_, sys.argv[sys.argv.index('--csv') + 1])
