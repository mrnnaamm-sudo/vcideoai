"""GIÁ CHẠY • CHẠY THỬ (Nam 28/12/2026 20:56 "nếu nó nhảy vào B trở lên thì phải cảnh báo"; 21:01 "Áp dụng 3 cái cho mục chạy thử
ghi rõ ra nếu có các kèo trùng như này, áp cho 50 kèo trùng rồi báo lại và chỉ áp cho khung T-20"; 21:06 "Đáng xem cho tín hiệu tốt
còn Cẩn thận cho tín hiệu xấu"; trận từ 29/12/2026 giờ VN) – ĐANG THỬ.

CHỈ ở lượt chốt T−20, chỉ theo dõi: KHÔNG đổi tier, R đề xuất, Ưu tiên, Sheet hay A1. Chỉ xét kèo chấp bàn cả trận (hc).
Căn cứ (BAI_HOC_THEO_DOI mục 24): 54 kèo chấp bàn A/B 25/11–28/12 đủ giá mở, tới giá đóng chạy về phía mình 14–2,
gần yên 13–5, chạy ngược 9–6. Mẫu nhỏ, tìm ra sau khi biết kết quả nên chỉ nhắc soi lại, không tự bỏ kèo.

  • Thước đo: giá 1X2 bet365, thiếu thì BetMGM (BetExplorer) lúc mở và lúc chốt, bỏ biên, sức đội nhà = P(thắng) + P(hòa)/2.
    chay = phần đội được chọn tăng thêm, tính bằng điểm %; ≤ −NGUONG là chạy ngược. Ngưỡng cố định trong thời gian thử.
  • Ba dấu hiệu: 1 giá chạy về phía mình; 2 giá chạy ngược mà số người vắng không giải thích được (gồm thiếu tin lực lượng);
    3 giá chạy ngược khi đội mình vắng nhiều hơn từ CHENH_VANG người.
  • NHAN: mỗi kèo trùng ghi 'Đáng xem' (dấu hiệu 1, 3) hoặc 'Cẩn thận' (dấu hiệu 2), theo thắng thua mọi tier trước 29/12:
    35–13, 13–8 và 8–17. Dấu hiệu 3 yếu nhất. Nhãn cố định trong thời gian thử, không đổi theo từng kèo.
  • gan(rows): ghi o['gia_chay']; không lấy được giá thì ghi lý do, không làm hỏng lượt chốt.
  • muc_tin(rows, cua): mục riêng trong tin chốt, đủ ba dấu hiệu, chỉ kèo tier B trở lên. tin(o, cua): dòng cảnh báo dưới kèo, chỉ dấu hiệu 2.
  • DU_KEO kèo tier B trở lên trùng dấu hiệu đầu tiên (cả ba gộp lại, theo giờ đá, đã chấm) thì báo Nam NGAY, xét một lần.
    Kèo C+/C chỉ nằm trong hồ sơ, đếm riêng để tham khảo. So với kèo tier B trở lên giá gần yên cùng thời gian.
CLI: python3 -B rules/gia_chay.py [--tu 2026-12-29] [--den 2027-01-30]
"""
import datetime as dt
import json
import re
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from khuon.dinh_danh import utc                                         # noqa: E402
from rules import r_de_xuat as RDX                                      # noqa: E402
from rules.co_odds import AB, _RR                                       # noqa: E402
from rules.quant_b2 import BE, UA, _ghep                                # noqa: E402

NGAY = dt.date(2026, 12, 29)
NGUONG = 3.0        # điểm %
CHENH_VANG = 2      # đội mình vắng nhiều hơn từ 2 người thì coi là giá chạy có lý do lực lượng
HAN = 40            # giây, cả lượt
DU_KEO = 50
TEN_MUC = 'GIÁ CHẠY • CHẠY THỬ'
DAU_HIEU = {1: 'giá chạy VỀ PHÍA MÌNH', 2: 'giá chạy NGƯỢC MÌNH, số người vắng không giải thích được',
            3: 'giá chạy NGƯỢC MÌNH, đội mình vắng nhiều hơn'}
NHAN = {1: 'Đáng xem', 2: 'Cẩn thận', 3: 'Đáng xem'}
NHA_CAI = ('bet365', 'betmgm')      # bet365 trước; thiếu lịch sử giá thì dùng BetMGM
G = 'https://www.betexplorer.com'


def _tai(duong, ref=''):
    r = urllib.request.Request(f'{G}/{duong}', headers=dict(UA, **{'X-Requested-With': 'XMLHttpRequest', 'Referer': f'{G}/{ref}'}))
    with urllib.request.urlopen(r, timeout=8) as f:
        return f.read().decode()


def doc_o(html, nha_cai):
    """Ba ô giá 1X2 của một nhà cái trong bảng so giá: {'1'|'0'|'2': thuộc tính ô}."""
    ra = {}
    for td in re.findall(r'<td[^>]*data-odd="[^>]*>', html):
        a = dict(re.findall(r'data-(odd|pos|bookie|oid|bid|bt|sc|hcp)="([^"]*)"', td))
        if a.get('bookie', '').startswith(nha_cai) and a.get('pos') in ('1', '0', '2') and a.get('odd'):
            ra.setdefault(a['pos'], a)
    return ra


def gia_mo(mo, nay):
    """Giá mở đủ ba cửa. Trang không lưu lịch sử một cửa (KHÔNG có nghĩa là giá đứng yên) → suy từ hai cửa kia, coi biên
    nhà cái không đổi (sai số thử trên trận cũ: trung bình 0,6 điểm); thiếu từ hai cửa → None."""
    if mo.count(None) > 1:
        return None
    if None in mo:
        q = sum(1 / x for x in nay) - sum(1 / x for x in mo if x)
        if not .02 < q < .97:
            return None
        mo = [x or round(1 / q, 2) for x in mo]
    return mo


def lay_1x2(giai, tran, tai=_tai):
    """{i: {'nha_cai', 'mo': [nhà, hòa, khách], 'nay': [...]}} cho các trận [(nhà, khách, giờ UTC)] chưa đá của một giải."""
    ds = re.findall(r'href="/(football/[^"]+/([A-Za-z0-9]{8})/)"[^>]*>\s*<span>([^<]+)</span>\s*-\s*<span>([^<]+)</span>',
                    tai(f'football/{BE[giai]}/fixtures/'))

    def mot(x):
        k = _ghep(x[:2], [d[2:] for d in ds])
        if k is None:
            return None
        ref, ma = ds[k][:2]
        bang = json.loads(tai(f'match-odds/{ma}/0/1x2/odds/', ref)).get('odds') or ''
        for nha_cai in NHA_CAI:
            o = doc_o(bang, nha_cai)
            if len(o) < 3 or sum('oid' in a for a in o.values()) < 2:
                continue
            mo, nay = [], [float(o[p]['odd']) for p in '102']
            for a in (o[p] for p in '102'):
                su = 'oid' in a and json.loads(tai('archive-odds/' + '/'.join(a[t] for t in ('oid', 'bid', 'bt', 'sc', 'hcp')) + '/', ref))
                mo.append(float(su[-1]['odd']) if su else None)      # dòng cuối là giá mở
            if du := gia_mo(mo, nay):
                return dict(nha_cai=nha_cai, mo=du, nay=nay, suy=None in mo)
        return None
    with ThreadPoolExecutor(4) as ex:
        return {i: b for i, b in enumerate(ex.map(mot, tran)) if b}


def suc_nha(gia):
    q = [1 / x for x in gia]
    return (q[0] + q[1] / 2) / sum(q)


def _vang(o):
    """Số người xác nhận vắng [nhà, khách]; thiếu tin một đội → None."""
    ll = o.get('luc_luong') or []
    ds = [((x.get('players') or {}).get('out') if isinstance(x, dict) and x.get('du_luc_luong') is not False else None) for x in ll]
    return [len(x) for x in ds] if len(ds) == 2 and None not in ds else None


def xet(o, gia):
    """Hồ sơ giá chạy của một kèo chấp bàn; chay âm = giá chạy ngược đội được chọn."""
    chay = 100 * (suc_nha(gia['nay']) - suc_nha(gia['mo'])) * (1 if o['side'] == 0 else -1)
    v = _vang(o)
    return dict(nha_cai=gia.get('nha_cai'), mo=gia['mo'], nay=gia['nay'], suy=bool(gia.get('suy')), chay=round(chay, 1), vang=v,
                hon=(v[o['side']] - v[1 - o['side']]) if v else None)


def _trong(o):
    return (o.get('mk') == 'hc' and o.get('kick') and o.get('side') in (0, 1) and o.get('odds') is not None
            and RDX.ngay_vn(o['kick']) >= NGAY)


def gan(rows, lay=lay_1x2):
    """Gắn o['gia_chay'] vào dòng chấp bàn có giá. Lỗi mạng chỉ ghi lại, không dừng lượt. Không đụng trường nào khác."""
    luc = dt.datetime.now(dt.timezone.utc)
    viec = {}
    for o in rows:
        o.pop('gia_chay', None)
        if _trong(o) and (utc(o['kick']) > luc or lay is not lay_1x2):
            viec.setdefault(o['tab'], []).append(o)
    if not viec:
        return rows
    ex, het = ThreadPoolExecutor(len(viec)), time.time() + HAN
    cho = {g: ex.submit(lay, g, [(*o['lab'].replace(' (Khách)', '').split(' (Nhà) – '), o['kick']) for o in ds]) for g, ds in viec.items()}
    for g, ds in viec.items():
        try:
            gia = cho[g].result(timeout=max(.1, het - time.time()))
            for i, o in enumerate(ds):
                o['gia_chay'] = xet(o, gia[i]) if i in gia else dict(loi='không có giá mở của trận')
        except Exception as exc:
            for o in ds:
                o['gia_chay'] = dict(loi=type(exc).__name__)
    ex.shutdown(wait=False, cancel_futures=True)
    return rows


def _so(x, p=2):
    return f'{x:.{p}f}'.replace('.', ',')


def nhom(g):
    """Dấu hiệu 1, 2, 3 của một kèo; 0 = giá gần yên; None = không có giá mở."""
    if not g or 'loi' in g:
        return None
    if g['chay'] >= NGUONG:
        return 1
    if g['chay'] > -NGUONG:
        return 0
    return 3 if g['hon'] is not None and g['hon'] >= CHENH_VANG else 2      # thiếu tin lực lượng = chưa tìm ra lý do


def _doi(o):
    return o['lab'].replace(' (Khách)', '').split(' (Nhà) – ')


def chu(o):
    """Giá chạy và số người vắng của một kèo có dấu hiệu, viết cho người đọc; None khi giá gần yên."""
    g, n = o['gia_chay'], nhom(o['gia_chay'])
    if n is None:
        return 'chưa lấy được giá mở kèo, chưa kiểm được'
    if n == 0:
        return None
    doi, cua = _doi(o), o['side'] if n == 1 else 1 - o['side']              # về phía mình: nêu giá đội mình; chạy ngược: giá đội kia
    k = 2 * cua
    gia = f"giá {doi[cua]} thắng từ {'khoảng ' if g['suy'] else ''}{_so(g['mo'][k])} thành {_so(g['nay'][k])} ({_so(abs(g['chay']), 1)} điểm)"
    return gia + (f" • vắng: {doi[o['side']]} {g['vang'][o['side']]} người, {doi[1 - o['side']]} {g['vang'][1 - o['side']]} người"
                  if g['vang'] else ' • thiếu tin lực lượng')


def tin(o, cua):
    """Dòng cảnh báo ngay dưới kèo: chỉ dấu hiệu 2, tier B trở lên."""
    if o.get('t') not in AB or nhom(o.get('gia_chay')) != 2:
        return None
    return (f"CỜ GIÁ CHẠY NGƯỢC – {NHAN[2]} (ĐANG THỬ, không đổi tier) {o['tab']}{o['row']} {o['time']} {o['lab'][:38]} {cua} • tier {o['t']}: "
            f"{chu(o)} • PHẢI soi ai vắng, mất tuyến nào trước khi vào")


def muc_tin(rows, cua, thu_muc=None):
    """Mục riêng của tin chốt T−20: kèo chấp bàn tier B trở lên trùng dấu hiệu, và tiến độ tới DU_KEO kèo."""
    hc = sorted((o for o in rows if _trong(o) and o.get('t') in AB and o.get('gia_chay')), key=lambda o: (o['kick'], o['tab'], o['row']))
    if not hc:
        return []
    ra = [f'{TEN_MUC} (chấp bàn tier B trở lên, chỉ theo dõi, không đổi tier/R)']
    for n, ten in DAU_HIEU.items():
        ds = [o for o in hc if nhom(o['gia_chay']) == n]
        if ds:
            ra += [f'Dấu hiệu {n} – {ten}:'] + [f"- {NHAN[n]} • {o['time']} {' – '.join(_doi(o))}: {cua(o)} @{_so(o['odds'])}, tier {o['t']} • {chu(o)}" for o in ds]
    if len(ra) == 1:
        ra.append('Không có kèo nào trùng dấu hiệu.')
    ra += [f"Chưa kiểm được (thiếu giá mở): {' – '.join(_doi(o))}, {cua(o)}" for o in hc if nhom(o['gia_chay']) is None]
    return ra + [tien_do(thu_muc)]


def _ket_qua(tu=None, den=None, thu_muc=None):
    """[(kèo, RR 1R ở giá chốt)] kèo chấp bàn đã chấm có hồ sơ giá chạy, theo giờ đá. Kèo rung không tính."""
    tu, den, ra = max(str(tu or NGAY), str(NGAY)), str(den or '9999'), []
    for f in Path(thu_muc or ROOT / 'results').glob('ket_qua_*.json'):
        d = json.loads(f.read_text(encoding='utf-8'))
        if isinstance(d, dict) and tu <= str(d.get('ngay')) <= den:
            ra += [(o, _RR[o['res']](o['odds'])) for o in d['keo'] if o.get('mk') == 'hc' and o.get('gia_chay') and o.get('res') in _RR]
    return sorted(ra, key=lambda x: (x[0]['kick'], x[0]['tab'], x[0]['row']))


def trung(ds):
    """DU_KEO kèo tier B trở lên trùng dấu hiệu đầu tiên theo giờ đá: xét đúng một lần, kèo sau đó không đổi kết luận."""
    return [(o, r) for o, r in ds if o.get('t') in AB and nhom(o['gia_chay'])][:DU_KEO]


def _tong(ds):
    return (f"{sum(r > 0 for r in ds)}–{sum(r < 0 for r in ds)}, {sum(ds):+.2f}R".replace('.', ',') if ds else 'chưa có kèo')


def tien_do(thu_muc=None):
    ds = trung(_ket_qua(thu_muc=thu_muc))
    if not ds:
        return f'Tới nay: 0/{DU_KEO} kèo trùng đã chấm.'
    dau = f'ĐỦ {DU_KEO} KÈO TRÙNG, BÁO NAM: ' if len(ds) == DU_KEO else f'Tới nay: {len(ds)}/{DU_KEO} kèo trùng đã chấm. '
    return dau + 'Thắng–thua, 1R mỗi kèo: ' + '; '.join(f"dấu hiệu {n} {_tong([r for o, r in ds if nhom(o['gia_chay']) == n])}" for n in DAU_HIEU) + '.'


def bao_cao(tu=None, den=None, thu_muc=None):
    """Bảng theo dấu hiệu, vốn 1R mỗi kèo ở giá chốt: phần tính vào DU_KEO kèo, kèo A/B giá yên cùng thời gian, và C/C+ để tham khảo."""
    ds = _ket_qua(tu, den, thu_muc)
    dau = f'{TEN_MUC} (chấp bàn cả trận, lúc chốt T−20, vốn 1R mỗi kèo, từ {NGAY:%d/%m/%Y})'
    if not ds:
        return dau + ': chưa có kèo nào được chấm'
    t, het = trung(ds), None
    if len(t) == DU_KEO:
        het = t[-1][0]['kick']                                              # nhóm so sánh dừng cùng lúc với kèo thứ DU_KEO
    trong = [(o, r) for o, r in ds if het is None or o['kick'] <= het]
    dong = [dau, '| Giá từ lúc mở tới lúc chốt | Tier B trở lên | C+ và C (tham khảo) |', '|---|---|---|']
    for n, ten in {**DAU_HIEU, 0: 'giá gần yên, để so sánh'}.items():
        ab = [r for o, r in (t if n else trong) if o.get('t') in AB and nhom(o['gia_chay']) == n]
        c = [r for o, r in trong if o.get('t') not in AB and nhom(o['gia_chay']) == n]
        dong.append(f"| {f'{n}. {NHAN[n]}: ' if n else ''}{ten} | {len(ab)} kèo: {_tong(ab)} | {len(c)} kèo: {_tong(c)} |")
    loi = sum(nhom(o['gia_chay']) is None for o, _ in trong)
    return '\n'.join(dong + ([f'Không lấy được giá mở: {loi} kèo'] if loi else []) + [tien_do(thu_muc)])


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--tu')
    ap.add_argument('--den')
    a = ap.parse_args()
    print(bao_cao(a.tu, a.den))
