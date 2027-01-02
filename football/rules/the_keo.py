"""THẺ KÈO: gộp mọi dấu hiệu của tin chốt T−20 vào một chỗ (Nam 01/01/2027 01:19 "nhiều quá có phần nào gộp đc gộp lại 1 chỗ nhìn cho dễ").

Nam 01:19 nói rõ thêm: "Ko phải kiểu phần nào tựa nhau có thể gộp lại 1 chỗ thôi" → gộp theo NHÓM giống nhau, KHÔNG bỏ mục nào.
Chỉ đổi CÁCH BÁO: đọc hồ sơ ngày và in, KHÔNG đổi tier, R, Ưu tiên, Sheet, A1, hồ sơ hay luật đo của phần thử nào. Mỗi kèo tier B trở lên một thẻ, bốn nhóm:
  Giá • Phong độ • Đội hình • Loại kèo, cách tính. Mỗi ý có màu 🟢 tốt, 🟡 bình thường, 🔴 xấu, ⚪ chưa đủ số. Các phần thử cùng nói hướng giá đi thì gộp thành một ý.
  👉 R thử và giá nên lấy.
Cuối bản in là khối THEO DÕI, KHÔNG VÀO. Chạy sau quant_b2.py cho-gia (độ dày giá đọc bản giá của lệnh đó).
CLI: python3 -B rules/the_keo.py <YYYY-MM-DD> --gio 22:00[,22:15] [--khong-mang]
"""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from rules import (bien_dong as BD, co_odds as CO, diem_xi as DXI, do_day as DD, do_tin as DTIN, gia_chay as GC, gia_toi_thieu as GTT, nhan_r as NR, pha_vo as PV,   # noqa: E402
                   r_de_xuat as RDX, so_ghi as SG)
from rules.doi_tier import cua                                          # noqa: E402
from rules.so_ghi import AB, CHUA, TOT, VUA, XAU, _so, _ten             # noqa: E402

TRUNG = ('Giá từ lúc phân tích', 'Vận may', 'Anti tìm lý do thua')      # đã gộp vào ý khác của thẻ


def huong_gia(o):
    """Hướng giá kèm chữ Nam chọn 28/12 21:06 cho GIÁ CHẠY: Đáng xem (dấu hiệu 1, 3), Cẩn thận (dấu hiệu 2). Dấu hiệu 3 không phải tin xấu nên không tô đỏ."""
    mau, chu = _huong_gia(o)
    n = GC.nhom(o.get('gia_chay'))
    return (VUA if n == 3 and mau == XAU else mau), (f'**{GC.NHAN[n]}:** ' if n in GC.NHAN else '') + chu


def _huong_gia(o):
    """Gộp giá từ lúc phân tích, biến động bốn nhà, giá chạy từ lúc mở, đường giá trong ngày và nhãn có tin hay không."""
    t, d = o.get('truoc_chot') or {}, []
    dau = lambda x, nguong: d.append(1 if x >= nguong else -1 if x <= -nguong else 0)
    cung = t.get('odds') and t.get('side') == o['side'] and t.get('line') == o['line']
    if cung:
        dau(100 * (1 / o['odds'] - 1 / t['odds']), 1 - 1e-9)
    if o.get('bd'):
        d.append({'ve': 1, 'nguoc': -1}.get(BD.huong(o['bd']['chay']), 0))
    if (n := GC.nhom(o.get('gia_chay'))) is not None:
        d.append({1: 1, 2: -1, 3: -1}.get(n, 0))
    if (o.get('duong_gia') or {}).get('n'):
        d.append({'ve': 1, 'nguoc': -1}.get(o['duong_gia']['n'], 0))
    if not d:
        return CHUA, 'hướng giá'
    so = f" ({_so(t['odds'], 2)} → {_so(o['odds'], 2)} từ lúc phân tích)" if cung and t['odds'] != o['odds'] else ''
    g = o.get('duong_gia') or {}
    if g.get('phut') is not None and g.get('nhay') is not None and not g.get('troi'):
        so += f", nhảy {_so(abs(g['nhay']))} điểm lúc {PV._gio(o, g['phut'])}" + (' rồi trả lại' if g['n'] == 'quay' else '')
    if 1 in d and -1 in d:
        return VUA, 'giá lên xuống không rõ hướng' + so
    if 1 in d:
        return TOT, 'giá chạy về phía mình' + so
    if -1 in d:
        them = ', đội mình vắng nhiều hơn' if n == 3 else ', chưa thấy tin giải thích' if n == 2 or (o.get('nhan_gia') or {}).get('nhan') == 'nhiễu' else ''
        return XAU, 'giá chạy ngược mình' + so + them
    return VUA, ('giá không đổi hướng' if so else 'giá đứng yên') + so


def loai_keo(o):
    """Gộp ĐỘ TIN và điểm thắng thua loại kèo của R thử."""
    d, x = o.get('do_tin'), ((o.get('nhan_r') or {}).get('d') or {}).get('D7')
    if not d or not d['n']:
        return CHUA, 'thắng thua loại kèo'
    chu = f"{DTIN.TEN[o['mk']]} A/B tới nay {d['thang']} thắng {d['thua']} thua"
    if d['muc'] == 'CHƯA ĐỦ SỐ':
        return {1: TOT, -1: XAU}.get(x, CHUA), chu + ' (còn ít kèo)'
    return {'CAO': TOT, 'THẤP': XAU}.get(d['muc'], VUA), chu


def phong_do(o):
    """Phong độ, máy, vận may, nghi bịp, lời cao bất thường, odds lạ."""
    ra, d, n = [], (o.get('nhan_r') or {}).get('d') or {}, (o.get('loai_keo') or {}).get('nhan')
    if d.get('D1'):
        ra.append((TOT, 'máy và phong độ đều cao hơn giá') if d['D1'] > 0 else (XAU, 'máy hoặc phong độ thấp hơn giá'))
    elif d:
        ra.append((VUA, 'máy và phong độ ngang giá'))
    if n in ('bip', 'nang'):
        ra.append((XAU, f"nghi bịp: phong độ ăn {_so(100 * o['loai_keo']['f'], 0)}%, giá chỉ cho {_so(100 * o['pf'], 0)}%"))
    may = o.get('an_may') or {}
    if n in ('may', 'nang') or may.get('co'):
        ra.append((XAU, 'nghi ăn may: kết quả gần đây đẹp hơn mức sút trúng đích'))
    elif (k := SG.kem_may(o)):
        ra.append((k[0], 'đội mình chọn đang kém may hơn đối thủ') if k[0] == TOT else (VUA, 'vận may hai đội ngang nhau'))
    if d.get('D3'):
        ra.append((XAU, 'lời dự kiến cao bất thường, dễ là máy tính sai'))
    if o.get('co_odds'):
        ra.append((XAU, 'odds lạ: ' + '; '.join(CO.NHOM[m]['ten'] for m in o['co_odds'])))
    return ra


def doi_hinh(o, hc):
    """Bước đội hình, lối đá của máy và điểm đội hình; điểm chỉ xét tốt xấu cho kèo chấp bàn."""
    ra, d4 = [], ((o.get('nhan_r') or {}).get('d') or {}).get('D4')
    if d4:
        ma = NR._buoc(o)[d4 > 0]
        ra.append((TOT if d4 > 0 else XAU, ', '.join(dict.fromkeys((NR._TOT if d4 > 0 else NR._XAU)[m] for m in ma))))
    ds = DXI.ho_so(hc) if hc else None
    l = DXI.lech(ds) if ds else None
    if l is None:
        return ra + [(CHUA, 'điểm đội hình')]
    if abs(l) < 5 or o['mk'] not in ('hc', 'hc_h1'):
        return ra + [(VUA, 'hai đội hụt gần như nhau' if abs(l) < 5 else f"{_ten(o).split(' – ')[0 if l > 0 else 1]} hụt đội hình nhiều hơn")]
    doi = _ten(o).split(' – ')[0 if l > 0 else 1]
    return ra + [((TOT if (l > 0) == (o['side'] == 1) else XAU), f'{doi} hụt đội hình nhiều hơn {_so(abs(l), 0)} điểm')]


def muc_gia(o, day):
    """Độ dày giá và giá tối thiểu."""
    nhom = day and ('dep' if day['nhom'] == 'mong' and day['dep'] else day['nhom'])
    ra = [{'day': (TOT, 'giá dày, các nhà ra gần như nhau'), 'vua': (VUA, 'độ dày bình thường'), 'mong': (XAU, 'giá mỏng, các nhà chưa thống nhất'),
           'dep': (XAU, 'đẹp mà mỏng: phong độ đẹp nhưng các nhà chưa thống nhất giá')}.get(nhom, (CHUA, 'độ dày giá'))]
    g = o.get('gia_tt')
    if g:
        ra.append((CHUA, 'giá tối thiểu') if g['dat'] is None else (TOT, f"đủ giá ở {g['nha']}") if g['dat'] else
                  (XAU, f"chưa đủ giá, cao nhất đang có {_so(g['gia'], 2)}"))
    return ra


def nen(o, day):
    """R thử, giá nên lấy; chỉ lấy lại kết luận các phần thử đã có, không đặt luật mới."""
    r = RDX.r_cua(o)
    v = ['R thử: ' + (f"GIẢM còn {RDX.chu(o['nhan_r']['r'])}" if o['nhan_r']['r'] < r else f'GIỮ {RDX.chu(r)}')] if o.get('nhan_r') else []
    if o.get('gia_tt'):
        v.append(f"nên lấy giá từ {_so(o['gia_tt']['min'], 2)}" + (' (giá Pinnacle đang cũ, xem lại trước khi vào)' if (o['gia_tt'].get('tuoi') or 0) > GTT.CU else ''))
    if day and day['nhom'] == 'mong':
        v.append('đẹp mà mỏng nên bỏ hoặc vào nhẹ' if day['dep'] else 'đừng tăng tiền, chọn nhà trả cao nhất')
    return ' • '.join(v) or 'theo tier và R'


def _an_toan(ten, f, trong):
    try:
        return f()
    except Exception as exc:
        print(f'Thẻ kèo, {ten}: lỗi {type(exc).__name__}: {exc}', file=sys.stderr)
        return trong


NHOM = ('Giá', 'Phong độ', 'Đội hình', 'Loại kèo, cách tính')
# mục của so_ghi → (nhóm, chữ ngắn theo màu); màu không có ở đây thì ghi tên mục
GHI = {'Giá tụt': ('Giá', {TOT: 'giá tụt 0,05 vẫn đủ mạnh', VUA: 'giá tụt 0,05 thì dưới mức tier B', XAU: 'giá tụt 0,05 là gần hết lời'}),
       'Đối đầu': ('Phong độ', {}), 'Phong độ đếm theo tiền thu về': ('Phong độ', {}), 'Tài dễ câm': ('Phong độ', {TOT: 'Tài dễ câm: không bị nghi', XAU: 'Tài dễ câm: bị nghi ít bàn'}),
       'Góc từng đội': ('Phong độ', {}), 'Góc 30 trận': ('Phong độ', {}), 'Đội trội khi gặp nhau': ('Phong độ', {}),
       'Đổi cách tính': ('Loại kèo, cách tính', {TOT: 'đổi cách tính vẫn giữ kèo', VUA: 'đổi cách tính lúc giữ lúc không', XAU: 'đổi cách tính thì mất kèo'}),
       'Máy so với giá ở La Liga': ('Loại kèo, cách tính', {}), 'Mô hình mới La Liga': ('Loại kèo, cách tính', {})}


def y(o, cung, day, ghi):
    """{nhóm: [(màu, chữ)]} đủ mọi ý của một kèo."""
    hc = next((x for x in cung if x['mk'] == 'hc'), None)
    pd = _an_toan('phong độ', lambda: phong_do(o), [(CHUA, 'phong độ')])
    may = [x for x in pd if x[1].startswith(('lời dự kiến', 'odds lạ'))]                # thuộc nhóm cách tính
    ra = {'Giá': [_an_toan('hướng giá', lambda: huong_gia(o), (CHUA, 'hướng giá'))] + _an_toan('mức giá', lambda: muc_gia(o, day), [(CHUA, 'mức giá')]),
          'Phong độ': [x for x in pd if x not in may],
          'Đội hình': _an_toan('đội hình', lambda: doi_hinh(o, hc), [(CHUA, 'đội hình')]),
          'Loại kèo, cách tính': [_an_toan('loại kèo', lambda: loai_keo(o), (CHUA, 'thắng thua loại kèo'))] + may}
    for d in ghi:
        mau, chu = d.split(' ', 1)
        ten = chu.split(':')[0]
        if ten not in TRUNG:
            nhom, ngan = GHI.get(ten, ('Loại kèo, cách tính', {}))
            chu = chu.replace('Đối đầu: cửa này', 'đối đầu').replace(' trận hai đội gặp nhau', ' trận')
            ra[nhom].append((mau, ngan.get(mau) or (lambda c: c[0].lower() + c[1:])(chu if mau != CHUA else ten)))
    return {n: list(dict.fromkeys(v)) for n, v in ra.items()}


def the(o, i, cung, day, ghi):
    ds = y(o, cung, day, ghi)
    t = (o.get('truoc_chot') or {}).get('t')
    ra = [f"**{i}. {o['time']} {_ten(o)}: {cua(o)} @{_so(o['odds'], 2)} • {o['t']} • {RDX.chu(RDX.r_cua(o) or 0)}**" + (f" ({t} → {o['t']})" if t and t != o['t'] else ''),
          'Lý do: <Claude viết>']
    for n in NHOM:
        if ds[n]:
            ra.append(f'**{n}:** ' + ' • '.join(f"{m} {c}{' chưa đủ số' if m == CHUA else ''}" for m, c in ds[n]))
    if a := next((d.split(': ', 1)[1] for d in ghi if ' Anti tìm lý do thua: ' in d and d[0] in (VUA, XAU)), None):
        ra.append('**Dễ thua nếu:** <Claude viết một câu từ lời Anti> [' + a + ']')
    return ra + ['👉 ' + _an_toan('nên làm', lambda: nen(o, day), 'theo tier và R')]


def xep(ds):
    """Thứ tự ưu tiên chung của khung (mục 9): tier A trước, EV cao trước, chênh EV tới 2 điểm thì kèo góc trước."""
    goc = {'cor', 'h1', 'chc'}
    ds = sorted(ds, key=lambda b: (b['t'], -(b.get('ev') or 0)))
    doi = True
    while doi:
        doi = False
        for i, (a, b) in enumerate(zip(ds, ds[1:])):
            if a['t'] == b['t'] and a['mk'] not in goc and b['mk'] in goc and (a.get('ev') or 0) - (b.get('ev') or 0) <= .02:
                ds[i], ds[i + 1], doi = b, a, True
                break
    return ds


def theo_doi(keo):
    """Khối THEO DÕI, KHÔNG VÀO: mỗi loại một dòng."""
    sh = [f"{_ten(o)}, {cua(o)}" for o in keo if (o.get('shadow') or {}).get('ap')]
    nhom = {}
    for d in SG.cuoi_tin(keo):
        dau, chu = d.split(' ', 1)[1].split(': ', 1)
        nhom.setdefault('Bị hạ tier' if dau.startswith('Bị hạ') else 'Giá chạy ở kèo C+, C' if dau.startswith('Giá chạy') else 'Quant B cách cũ', []).append(chu)
    nhay = [d[2:] for d in PV.muc_tin(keo) if d.startswith('• ') and 'giá nhảy' in d]
    ra = [f"• {ten}: {'; '.join(v)}" for ten, v in (('Shadow (suýt lên A/B)', sh), *nhom.items(), ('Phá vỡ giá', nhay)) if v]
    return ra or ['• Không có']


def bao(rows, ngay, gio, mang=True, soi=None, kho=None):
    rows = SG.LK.bu_mau(rows)
    keo = [o for o in rows if o.get('time') in gio and o.get('chot')]
    ab = xep([o for o in keo if o.get('t') in AB and o.get('odds') and o.get('mk') != 'card'])
    day = _an_toan('độ dày giá', lambda: {(o['mid'], o['mk']): r for o, r in (DD.soi(rows, loai=DD.MOC) if kho is None else DD.soi(rows, kho, DD.MOC))}, {})
    ghi, nay = {}, None
    for d in SG.bao(rows, ngay, gio, mang, soi):                        # dòng của so_ghi đi theo từng kèo, cùng thứ tự hồ sơ
        if d.startswith('KÈO '):
            nay = d
            ghi[nay] = []
        elif d == 'CHUNG CẢ KHUNG':
            break
        elif nay:
            ghi[nay].append(d.strip())
    khoa = lambda o: f"KÈO {o['tab']} {o['time']} {_ten(o)}: {cua(o)} @{_so(o['odds'], 2)}, tier {o['t']}"
    ra = [f"KÈO CHÍNH: {len(ab)} kèo A/B (🟢 tốt, 🟡 bình thường, 🔴 xấu, ⚪ chưa đủ số; bốn nhóm dưới mỗi kèo ĐANG THỬ, không đổi tier/R)" if ab else 'KHÔNG có kèo A/B']
    for i, o in enumerate(ab, 1):
        ra += [''] + the(o, i, [x for x in rows if x['mid'] == o['mid']], day.get((o['mid'], o['mk'])), ghi.get(khoa(o), []))
    return ra + ['', 'THEO DÕI, KHÔNG VÀO (ĐANG THỬ)'] + _an_toan('theo dõi', lambda: theo_doi(keo), ['• chưa tính được']) + ['--- XONG THẺ KÈO ---']


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('ngay')
    ap.add_argument('--gio', required=True)
    ap.add_argument('--khong-mang', action='store_true')
    a = ap.parse_args(argv)
    f = ROOT / 'results' / f'engine_{dt.date.fromisoformat(a.ngay):%d-%m}.json'
    s = ROOT / 'results' / 'anti_viec' / f'{a.ngay}_soi.json'
    print(*bao(json.loads(f.read_text(encoding='utf-8')), a.ngay, a.gio.split(','), not a.khong_mang,
               json.loads(s.read_text(encoding='utf-8')) if s.exists() else None), sep='\n')


if __name__ == '__main__':
    main()
