"""PHÂN LOẠI KÈO TRƯỚC TRẬN: lợi thế giá, nghi bịp, nghi ăn may, kèo mù (Nam 29/12/2026) – ĐANG THỬ.

Chỉ đọc hồ sơ ngày và in ra: KHÔNG đổi tier, R đề xuất, Ưu tiên, Sheet hay A1, không ghi tệp nào.
Từ trận 30/12/2026 (Nam 29/12 16:38 "Ok ghi vào"): chay.py/chot.py in dòng cảnh báo cho kèo tier B trở lên dính nhãn nghi (gan, tin); hồ sơ lượt chốt giữ o['loai_keo'];
xét chung 150 trận với rules/gia_toi_thieu.py.
Chỉ cho chấp bàn và Tài/Xỉu bàn cả trận; các loại kèo khác không có giá cũ để thử nên ghi 'chưa đo được'.
Luật khóa trước khi xem đợt kiểm: /mnt/project-files/phan_loai_keo_29-12/LUAT_KHOA.md. Ngưỡng cố định, không chỉnh trong thời gian thử.
  • NGHI BỊP: tỉ lệ ăn kèo 30 lượt gần nhất (nửa thắng tính thắng) cao hơn xác suất theo giá Pinnacle bỏ biên (pf) từ 15 điểm. Đây là dấu hiệu đo được, KHÔNG
    phải bằng chứng nhà cái cố ý.
  • NGHI ĂN MAY: 10 trận gần nhất, bàn thắng nhiều hơn mức 0,30 bàn mỗi cú sút trúng đích; chấp bàn lệch từ 1,0 bàn, Tài/Xỉu từ 0,6 bàn.
  • LỢI THẾ GIÁ: giá cao nhất ở Pinnacle, 1xBet, Stake, bet365, đúng mốc đó, hơn giá hợp lý từ 2% và không dính hai nhãn trên.
  • KÈO MÙ: không dính nhãn nào, tức là chưa có bằng chứng gì để vào.
CLI: python3 -B rules/loai_keo.py 2026-12-31 [PL,PT] [--khong-gia] [--moi-tier]   (xếp loại trận sắp đá; --khong-gia: không gọi mạng)
     python3 -B rules/loai_keo.py --bao-cao [--tu 2026-12-30] [--den 2027-01-30]  (thắng thua theo hai nhãn nghi, từ ket_qua_*.json)
"""
import datetime as dt
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from rules import phong_do_thu as PDT, r_de_xuat as RDX                 # noqa: E402

BAY, MAY_CHAP, MAY_TONG, NEN_TONG, LOI = 0.15, 1.0, 0.6, 0.1157, 0.02
P_MIN, P_MAX = 0.40, 0.60                                               # vùng đã thử trên trận cũ
AB = ('A', 'B')
NGAY = dt.date(2026, 12, 30)


def do_may(o):
    """Mức ăn may của cửa đang chọn, tính bằng bàn mỗi trận; thiếu số sút → None."""
    mau = o.get('mau_tran') or ()
    if len(mau) != 2:
        return None
    if o['mk'] == 'hc':
        d = [PDT.may_doi(m) for m in mau]
        return None if None in d else d[o['side']][0] - d[1 - o['side']][0]
    x = []
    for m in mau:
        du = [t for t in m if None not in (t.get('gf'), t.get('ga'), t.get('sotf'), t.get('sota'))]
        du = sorted(du, key=lambda t: dt.datetime.strptime(t['date'], '%d/%m/%Y'))[-PDT.N_MAY:]
        if len(du) < PDT.N_MAY_MIN:
            return None
        x += [t['gf'] + t['ga'] - PDT.HS_SUT * (t['sotf'] + t['sota']) for t in du]
    return (sum(x) / len(x) - NEN_TONG) * (1 - 2 * o['side'])


def phong_do(o):
    """Tỉ lệ ăn đúng mốc theo luật khóa: hoàn bỏ, nửa thắng tính thắng, nửa thua tính thua. Mốc nguyên, mốc nửa thì trùng ps của máy; mốc phần tư
    (±0,25, ±0,75…) ps của máy thấp hơn cách đếm này nên phải đếm lại từ mẫu trận, không có mẫu → None."""
    if abs(o['line'] * 2 % 1) < 1e-9:
        return o['ps']
    mau = o.get('mau_tran') or ()
    if len(mau) != 2:
        return None
    ds = [(1 if i == 0 or o['mk'] == 'tot' else -1, t) for i, m in enumerate(mau) for t in m if None not in (t.get('gf'), t.get('ga'))]
    v = [t['gf'] + t['ga'] - o['line'] if o['mk'] == 'tot' else dau * (t['gf'] - t['ga']) + o['line'] for dau, t in ds]
    return sum((x > 0) == (o['side'] == 0) for x in v) / len(v) if v else None


def _p(g):
    return (1 / g[0]) / (1 / g[0] + 1 / g[1]) if g and g[0] and g[1] else None


def gia_tot(o, gia):
    """(giá cao nhất, nhà, giá hợp lý) của đúng cửa, đúng mốc. gia: {nhà: {mã: {mốc: [cửa 0, cửa 1]}}}; Pinnacle không mở mốc đó → None."""
    from rules import quant_b2 as QB2
    lay = lambda nha: ((gia.get(nha) or {}).get(o['mk']) or {}).get(float(o['line']))
    p0 = _p(lay('Pinnacle'))
    if p0 is None:
        return None
    ds = [(g[o['side']], nha) for nha in gia if (g := lay(nha)) and _p(g) and abs(_p(g) - p0) <= QB2.LECH_MAX]
    p = p0 if o['side'] == 0 else 1 - p0
    return (*max(ds), 1 / p)


def xep(o, gia=None):
    """Hồ sơ phân loại của một kèo. nhan: 'nang' | 'bip' | 'may' | 'loi' | 'mu' | 'thieu' | 'chua_do'."""
    if o.get('mk') not in ('hc', 'tot'):
        return dict(nhan='chua_do')
    if o.get('side') not in (0, 1) or None in (o.get('line'), o.get('odds'), o.get('ps'), o.get('pf')):
        return dict(nhan='thieu')
    f = phong_do(o)
    if f is None:
        return dict(nhan='thieu')
    r = dict(f=f, lech=f - o['pf'], may=do_may(o), gia=gia_tot(o, gia) if gia else None)
    if not P_MIN <= o['pf'] <= P_MAX:
        return dict(r, nhan='thieu')
    bip = r['lech'] >= BAY - 1e-9
    may = r['may'] is not None and r['may'] >= (MAY_CHAP if o['mk'] == 'hc' else MAY_TONG) - 1e-9
    loi = r['gia'] is not None and r['gia'][0] / r['gia'][2] - 1 >= LOI - 1e-9
    nhan = 'nang' if bip and may else 'bip' if bip else 'may' if may else 'thieu' if r['may'] is None else 'loi' if loi else 'mu'
    return dict(r, nhan=nhan)


TEN = dict(nang='NGHI NẶNG (vừa bịp vừa ăn may)', bip='NGHI BỊP', may='NGHI ĂN MAY', loi='LỢI THẾ GIÁ', mu='KÈO MÙ', thieu='CHƯA ĐỦ SỐ LIỆU',
           chua_do='CHƯA ĐO ĐƯỢC')
_so = lambda x, n=2: f'{x:.{n}f}'.replace('.', ',').replace('-', '−')


def dong(o, r, cua):
    """Một dòng cho một kèo, gồm nhãn và con số đã dùng."""
    s = f"{TEN[r['nhan']]} • {o['time']} {o['lab'].replace(' (Nhà)', '').replace(' (Khách)', '')}: {cua} @{_so(o['odds'])}, tier {o['t']}"
    if 'lech' in r:
        s += f" • phong độ {r['f'] * 100:.0f}%, giá lúc phân tích {o['pf'] * 100:.1f}%".replace('.', ',')
        s += f" • ăn may {'+' if r['may'] > 0 else ''}{_so(r['may'], 1)} bàn" if r['may'] is not None else ' • thiếu số sút'
        ly = r['gia'][2] if r['gia'] else 1 / o['pf']                  # giá hợp lý hiện tại nếu lấy được, không thì theo giá lúc phân tích
        s += f" • giá Pinnacle hiện tại {100 / ly:.1f}%".replace('.', ',') if r['gia'] else ''
        s += f" • cần giá từ {_so(math.ceil(100 * (1 + LOI) * ly - 1e-9) / 100)}"
        if r['gia']:
            s += f", cao nhất đang có {_so(r['gia'][0])} {r['gia'][1]}"
    return s


def soi(keo, lay=None):
    """[(kèo, hồ sơ)] cho kèo chấp bàn, Tài/Xỉu có giá. lay = quant_b2.lay_gia thì so thêm giá các nhà; nhà lỗi hay mất mạng thì bỏ phần giá."""
    ds = [o for o in bu_mau(keo) if o.get('mk') in ('hc', 'tot') and o.get('odds')]
    bang = {}
    if lay:
        for giai in sorted({o['tab'] for o in ds}):
            tran = {o['mid']: (*o['lab'].replace(' (Khách)', '').split(' (Nhà) – '), o['kick']) for o in ds if o['tab'] == giai}
            try:
                bang.update(zip(tran, lay(giai, list(tran.values()))[0]))
            except Exception as exc:
                print(f'Chưa lấy được giá các nhà {giai}: {exc}', file=sys.stderr)
    return [(o, xep(o, bang.get(o['mid']))) for o in ds]


def gan(keo):
    """Khóa nhãn vào o['loai_keo'] của kèo chấp bàn, Tài/Xỉu có giá, trận từ NGAY. Không đụng trường khác, không gọi mạng, không làm hỏng lượt."""
    for o, b in zip(keo, bu_mau(keo)):
        o.pop('loai_keo', None)
        try:
            if o.get('mk') in ('hc', 'tot') and o.get('odds') and o.get('kick') and RDX.ngay_vn(o['kick']) >= NGAY:
                o['loai_keo'] = {k: v for k, v in xep(b).items() if k != 'gia'}
        except Exception as exc:
            print(f'Phân loại kèo: chưa xếp được {o.get("lab")} – {exc}', file=sys.stderr)


def chu(o):
    r = o['loai_keo']
    ly = []
    if r['nhan'] in ('nang', 'bip'):
        ly.append(f"phong độ ăn kèo {r['f'] * 100:.0f}%, giá nhà cái chỉ cho {o['pf'] * 100:.0f}%")
    if r['nhan'] in ('nang', 'may'):
        ly.append(f"10 trận gần nhất hai đội có số bàn {'ít' if o['side'] else 'nhiều'} hơn mức cú sút trúng đích cho thấy {_so(r['may'], 1)} bàn mỗi trận" if o['mk'] == 'tot' else
                  f"đội được chọn ăn may hơn đối thủ {_so(r['may'], 1)} bàn mỗi trận")
    return '; '.join(ly)


def tin(o, cua):
    """Dòng cảnh báo ngay dưới kèo: chỉ nhãn nghi, tier B trở lên."""
    if o.get('t') not in AB or (o.get('loai_keo') or {}).get('nhan') not in ('nang', 'bip', 'may'):
        return None
    return f"{TEN[o['loai_keo']['nhan']]} (ĐANG THỬ, không đổi tier/R) {o['tab']}{o['row']} {o['time']} {o['lab'][:38]} {cua} • tier {o['t']}: {chu(o)}"


def bu_mau(keo):
    """Hồ sơ chỉ giữ mẫu trận ở dòng chấp bàn: trả bản sao, dòng Tài/Xỉu cùng trận được dùng chung mẫu đó."""
    mau = {(o.get('mid'), o.get('kick')): o['mau_tran'] for o in keo if o.get('mk') == 'hc' and o.get('mau_tran')}
    return [o if o.get('mau_tran') else dict(o, mau_tran=mau.get((o.get('mid'), o.get('kick')))) for o in keo]


def bao_cao(tu='2026-12-30', den='2027-01-30', thu_muc=None):
    ds = [(o, xep(o)) for o in bu_mau(PDT._doc_ket_qua(tu, den, thu_muc)) if o.get('mk') in ('hc', 'tot') and o.get('res') in PDT._RR]
    dong_ = [f'PHÂN LOẠI KÈO (ĐANG THỬ) {tu} tới {den}, chấp bàn và Tài/Xỉu bàn, vốn 1R mỗi kèo:']
    for ten, loc in (('Nghi nặng', ('nang',)), ('Nghi bịp', ('bip',)), ('Nghi ăn may', ('may',)), ('Không nghi', ('mu', 'loi')), ('Chưa đủ số liệu', ('thieu',))):
        v = [(o['t'] in AB, PDT._RR[o['res']](o['odds'])) for o, r in ds if r['nhan'] in loc]
        dong_.append(f"- {ten}: {len(v)} kèo, {PDT._tong([x for _, x in v])} • tier A/B {PDT._tong([x for ab, x in v if ab])}")
    return '\n'.join(dong_)


def main(argv):
    if '--bao-cao' in argv:
        lay = lambda k, m: argv[argv.index(k) + 1] if k in argv else m
        return print(bao_cao(lay('--tu', '2026-12-30'), lay('--den', '2027-01-30')))
    from rules import doi_tier as DT, quant_b2 as QB2
    ngay = dt.date.fromisoformat(argv[0])
    giai = argv[1].split(',') if len(argv) > 1 and not argv[1].startswith('--') else None
    keo = [o for o in json.loads((ROOT / 'results' / f'engine_{ngay:%d-%m}.json').read_text(encoding='utf-8')) if not giai or o['tab'] in giai]
    ds = [(o, r) for o, r in soi(keo, None if '--khong-gia' in argv else QB2.lay_gia) if o['t'] in AB or '--moi-tier' in argv]
    print(f'PHÂN LOẠI KÈO {ngay:%d/%m} (ĐANG THỬ, không đổi tier hay R):')
    thu = list(TEN)
    for o, r in sorted(ds, key=lambda x: thu.index(x[1]['nhan'])):
        print('-', dong(o, r, DT.cua(o)))
    if not ds:
        print('- Không có kèo chấp bàn hay Tài/Xỉu bàn tier B trở lên.')


if __name__ == '__main__':
    main(sys.argv[1:])
