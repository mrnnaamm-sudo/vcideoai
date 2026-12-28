"""CỜ GIÁ CHẠY NGƯỢC (Nam 28/12/2026 20:56 "nếu nó nhảy vào B trở lên thì phải cảnh báo"; trận từ 29/12/2026 giờ VN) – ĐANG THỬ.

Chỉ là cảnh báo ở lượt chốt T−20: KHÔNG đổi tier, R đề xuất, Ưu tiên, Sheet hay A1. Chỉ xét kèo chấp bàn cả trận (hc).
Căn cứ (BAI_HOC_THEO_DOI mục 24): 54 kèo chấp bàn A/B 25/11–28/12 đủ giá mở, tới giá đóng chạy về phía mình 14–2,
gần yên 13–5, chạy ngược 9–6. Mẫu nhỏ, tìm ra sau khi biết kết quả nên chỉ nhắc soi lại, không tự bỏ kèo.

  • Thước đo: giá 1X2 bet365, thiếu thì BetMGM (BetExplorer) lúc mở và lúc chốt, bỏ biên, sức đội nhà = P(thắng) + P(hòa)/2.
    chay = phần đội được chọn tăng thêm, tính bằng điểm %; ≤ −NGUONG là chạy ngược. Ngưỡng cố định trong thời gian thử.
  • gan(rows): ghi o['gia_chay']; không lấy được giá thì ghi lý do, không làm hỏng lượt chốt.
  • tin(o, cua): dòng cảnh báo cho kèo tier B trở lên; kèo C+/C chỉ nằm trong hồ sơ.
  • bao_cao(): thắng–thua, RR 1R theo chiều giá, từ results/ket_qua_*.json.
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


def chu(o):
    """Câu cảnh báo; None khi giá không chạy ngược từ NGUONG điểm."""
    g = o['gia_chay']
    if 'loi' in g:
        return 'chưa lấy được giá mở kèo, chưa kiểm được chiều giá'
    if g['chay'] > -NGUONG:
        return None
    doi = o['lab'].replace(' (Khách)', '').split(' (Nhà) – ')
    kia, k = doi[1 - o['side']], 2 if o['side'] == 0 else 0
    dau = f"giá {kia} thắng từ {'khoảng ' if g['suy'] else ''}{_so(g['mo'][k])} thành {_so(g['nay'][k])}, chạy ngược kèo {_so(-g['chay'], 1)} điểm"
    if g['vang'] is None:
        return dau + ' • thiếu tin lực lượng, PHẢI tìm lý do trước khi vào'
    vang = f" • vắng: {doi[o['side']]} {g['vang'][o['side']]} người, {kia} {g['vang'][1 - o['side']]} người"
    return dau + vang + (' • đội mình vắng nhiều hơn, giá đã trừ' if g['hon'] >= CHENH_VANG
                         else ' • số người vắng KHÔNG giải thích được, PHẢI soi ai vắng, mất tuyến nào trước khi vào')


def tin(o, cua):
    """Dòng tin chốt cho kèo tier B trở lên; kèo khác trả None (chỉ ghi hồ sơ)."""
    if o.get('t') not in AB or not o.get('gia_chay') or not (c := chu(o)):
        return None
    return f"CỜ GIÁ CHẠY NGƯỢC (ĐANG THỬ, không đổi tier) {o['tab']}{o['row']} {o['time']} {o['lab'][:38]} {cua} • tier {o['t']}: {c}"


def _tong(ds):
    return (f"{sum(r > 0 for r in ds)}–{sum(r < 0 for r in ds)}, {sum(ds):+.2f}R".replace('.', ',') if ds else 'chưa có kèo')


def bao_cao(tu=None, den=None, thu_muc=None):
    """Kèo chấp bàn đã chấm theo chiều giá, vốn 1R mỗi kèo ở giá chốt. Kèo rung không tính."""
    tu, den = max(str(tu or NGAY), str(NGAY)), str(den or '9999')
    nhom = {t: [] for t in ('Chạy ngược, vắng không giải thích được', 'Chạy ngược, đội mình vắng nhiều hơn', 'Chạy ngược, thiếu tin lực lượng',
                            'Gần yên', 'Chạy về phía mình')}
    loi = 0
    for f in sorted(Path(thu_muc or ROOT / 'results').glob('ket_qua_*.json')):
        d = json.loads(f.read_text(encoding='utf-8'))
        if not isinstance(d, dict) or not tu <= str(d.get('ngay')) <= den:
            continue
        for o in d['keo']:
            g = o.get('gia_chay')
            if o.get('mk') != 'hc' or not g or o.get('res') not in _RR:
                continue
            if 'loi' in g:
                loi += 1
                continue
            ten = ('Chạy về phía mình' if g['chay'] >= NGUONG else 'Gần yên' if g['chay'] > -NGUONG else 'Chạy ngược, thiếu tin lực lượng'
                   if g['hon'] is None else 'Chạy ngược, đội mình vắng nhiều hơn' if g['hon'] >= CHENH_VANG else 'Chạy ngược, vắng không giải thích được')
            nhom[ten].append((o.get('t') in AB, _RR[o['res']](o['odds'])))
    dau = f'GIÁ CHẠY NGƯỢC (ĐANG THỬ, chấp bàn cả trận, vốn 1R mỗi kèo, từ {NGAY:%d/%m/%Y})'
    if not any(nhom.values()):
        return dau + ': chưa có kèo nào được chấm'
    return '\n'.join([dau, '| Giá từ lúc mở tới lúc chốt | Số kèo | Thắng–thua, RR | Riêng A/B |', '|---|---:|---|---|']
                     + [f"| {t} | {len(x)} | {_tong([r for _, r in x])} | {_tong([r for ab, r in x if ab])} |" for t, x in nhom.items() if x]
                     + ([f'Không lấy được giá mở: {loi} kèo'] if loi else []))


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--tu')
    ap.add_argument('--den')
    a = ap.parse_args()
    print(bao_cao(a.tu, a.den))
