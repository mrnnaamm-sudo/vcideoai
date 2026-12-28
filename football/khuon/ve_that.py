"""Vé thật tab 'Kèo đã vào': sinh ô J (kết quả), K (ghi chú kết quả + nguyên nhân), L (giờ cập nhật) THEO MẪU DÒNG 34.

Nam 05/12/2026: ghi chú K của mọi vé từ nay phải giống hệt cách trình bày dòng 34 – phân tích kết quả cuối trận theo khuôn:
  [1] Số liệu trận : FT a–b (H1 c–d | Góc H1 e–f = n | Góc FT g–h = n | Vàng i–j = n | Đỏ 0 hoặc x–y)
  [2] Kết quả vé   : → <cửa vé đúng cột D> THẮNG/THUA/… (<số đo quyết định>, lãi/lỗ ròng ±X đ)
                     cash out: – nếu giữ vé: … → cash out thực nhận I đ (lãi/lỗ ròng ±Y đ), cao/thấp hơn Z đ so với giữ vé
  [3] Nguyên nhân  : • Bộ máy: <cửa mô hình> @giá <tier/Ưu tiên/TOP lúc chốt, đổi tier + lý do nếu có>;
                     mẫu p% / hòa vốn q%, EV ±e%, kỳ vọng …; vé @giá
  [4] Điều kiện vé : • cần … để thắng (tự tính theo mốc vé)
Tab 'Kèo đã vào' chỉ GHI KẾT QUẢ (A1 0(e)(k)): mô-đun này không được rules/engine đọc, không ảnh hưởng chấm tier.
CHỈ chạy khi Nam bảo (Nam 28/12/2026 16:36); không lấy số của tab này để đo vốn hay hiệu quả.

Dùng: python3 -B khuon/ve_that.py --vao <ve.json> --ra <ke_hoach.json>     (ve.json = danh sách vé, xem MAU_VAO)
      python3 -B khuon/ve_that.py --tu-kiem                                  (tái tạo đúng từng ký tự ô K34)
"""
import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from model import settle as _settle

TAB = "'Kèo đã vào'"
KQ = {1: 'Thắng', .5: 'Thắng nửa', 0: 'Hoàn tiền', -.5: 'Thua nửa', -1: 'Thua'}

MAU_VAO = {   # dòng 34 – cũng là ca tự kiểm
    'dong': 34, 'tran': 'Arsenal – Manchester City', 'cua': 'Tài 4,5 góc H1', 'gia': 1.88, 'tien': 222000,
    'kq': {'ft': [2, 2], 'ht': [1, 1], 'h1': [1, 2], 'goc': [6, 3], 'vang': [4, 4], 'do': [0, 0]},
    'may': {'cua': 'Tài 4,5 góc H1', 'gia': 1.90, 'tier': 'C+', 'chot': '22:30',
            'truoc': {'tier': 'B', 'top': 1}, 'ly_do': 'đội hình chính thức Arsenal vắng Saka, Zubimendi → tấn công 0,86 so với mẫu, mục 27',
            'mau': 60, 'hoa_von': 53, 'ev': 5.5, 'ky_vong': '5,5 góc H1'},
    'cap_nhat': '30/11/2026 22:57',
}
K34 = ('FT 2–2 (H1 1–1 | Góc H1 1–2 = 3 | Góc FT 6–3 = 9 | Vàng 4–4 = 8 | Đỏ 0) → Tài 4,5 góc H1 THUA '
       '(3 góc, lỗ ròng −222.000 đ) • Bộ máy: Tài 4,5 góc H1 @1,90 là TOP 1 (tier B) tới lúc chốt 22:30 thì HẠ xuống C+ '
       '(đội hình chính thức Arsenal vắng Saka, Zubimendi → tấn công 0,86 so với mẫu, mục 27); mẫu 60% / hòa vốn 53%, '
       'EV +5,5%, kỳ vọng 5,5 góc H1; vé @1,88 • cần ≥ 5 góc H1 để thắng')


# ---------- định dạng ----------
def so(x, le=None):
    """Số kiểu Việt: 1.234.567,5 ; le = số chữ số thập phân cố định."""
    if le is None:
        le = 0 if abs(x - round(x)) < 1e-9 else 2
    s = f'{abs(x):,.{le}f}'.replace(',', '#').replace('.', ',').replace('#', '.')
    return ('−' if x < -1e-9 else '') + s


def tien(x):
    return ('+' if x > 1e-9 else '') + so(x) + ' đ'


def gia(x):
    s = f'{x:.3f}'.rstrip('0')
    if len(s.split('.')[1]) < 2:
        s = f'{x:.2f}'
    return s.replace('.', ',')


def pt(x, dau=False):
    s = so(x, 0 if abs(x - round(x)) < 1e-9 else 1)
    return ('+' if dau and x > 1e-9 else '') + s + '%'


def cap(p):
    return '–'.join(str(int(v)) for v in p)


# ---------- đọc cửa vé ----------
RE_TOT = re.compile(r'^(?:(?P<doi>.+?) )?(?P<ben>Tài|Xỉu) (?P<moc>[\d,]+) (?P<dv>góc H1|góc|bàn|thẻ vàng|thẻ)(?: FT)?$')
RE_HC = re.compile(r'^(?P<doi>.+?) (?P<moc>[+\-−]?[\d,]+) (?P<dv>góc )?FT$')


def _num(s):
    return float(s.replace('−', '-').replace(',', '.'))


def _chuan(s):
    return re.sub(r'[^a-z0-9à-ỹđ ]', '', s.lower())


def tim_doi(ten, tran, chi_dinh=None):
    nha, khach = [t.strip() for t in tran.split('–')]
    if chi_dinh in ('nha', 'khach'):
        return (0, nha) if chi_dinh == 'nha' else (1, khach)
    t = _chuan(ten)
    hit = [(i, n) for i, n in enumerate((nha, khach)) if t and (t in _chuan(n) or _chuan(n) in t
           or set(t.split()) <= set(_chuan(n).split()))]
    if len(hit) != 1:
        raise ValueError(f"Không xác định được đội '{ten}' trong '{tran}' – thêm trường doi='nha'|'khach'")
    return hit[0]


def doc_cua(ve):
    cua = ve['cua'].strip()
    if m := RE_TOT.match(cua):
        d = dict(loai='tot', ben=m['ben'], moc=_num(m['moc']), dv=m['dv'], doi=None)
        if m['doi']:
            d['doi'] = tim_doi(m['doi'], ve['tran'], ve.get('doi'))
        return d
    if m := RE_HC.match(cua):
        return dict(loai='hc', moc=_num(m['moc']), dv='góc' if m['dv'] else 'bàn',
                    doi=tim_doi(m['doi'], ve['tran'], ve.get('doi')))
    raise ValueError(f"Cửa vé chưa hỗ trợ: '{cua}' (dòng {ve.get('dong')})")


def _cap_do(kq, dv):
    if dv == 'bàn':
        return kq['ft']
    if dv == 'góc':
        return kq.get('goc')
    if dv == 'góc H1':
        return kq.get('h1')
    if dv == 'thẻ vàng':
        return kq.get('vang')
    if dv == 'thẻ':
        v, d = kq.get('vang'), kq.get('do')
        return [a + 2 * b for a, b in zip(v, d)] if v is not None and d is not None else None


def so_do(c, kq):
    p = _cap_do(kq, c['dv'])
    if p is None:
        raise ValueError(f"Thiếu số liệu {c['dv']} để chấm vé")
    if c['loai'] == 'hc':
        i = c['doi'][0]
        if isinstance(p, (int, float)):
            raise ValueError('Chấp cần cặp số nhà–khách')
        return p[i] - p[1 - i]
    if c['doi'] is not None:
        return p[c['doi'][0]]
    return p if isinstance(p, (int, float)) else sum(p)


def ket_qua(c, v):
    delta = v + c['moc'] if c['loai'] == 'hc' else (v - c['moc'] if c['ben'] == 'Tài' else c['moc'] - v)
    return _settle(delta)


def lai(r, ve):
    t, g = ve['tien'], ve['gia']
    return {1: t * (g - 1), .5: t * (g - 1) / 2, 0: 0, -.5: -t / 2, -1: -t}[r]


# ---------- các phần của ghi chú ----------
def phan_so_lieu(kq):
    def mot(nhan, p):
        if p is None:
            return f'{nhan} chờ số liệu'
        if isinstance(p, (int, float)):
            return f'{nhan} {int(p)}'
        return f'{nhan} {cap(p)} = {int(sum(p))}'
    do = kq.get('do')
    do_txt = 'Đỏ chờ số liệu' if do is None else ('Đỏ 0' if not any(do) else f'Đỏ {cap(do)}')
    return (f"FT {cap(kq['ft'])} (H1 {cap(kq['ht'])} | {mot('Góc H1', kq.get('h1'))} | {mot('Góc FT', kq.get('goc'))} | "
            f"{mot('Vàng', kq.get('vang'))} | {do_txt})")


def mo_ta_so_do(c, v):
    dv = 'góc' if c['dv'] == 'góc H1' else c['dv']
    if c['loai'] == 'hc':
        ten = c['doi'][1]
        return (f'{ten} hòa' if dv == 'bàn' else f'{ten} hòa số {dv}') if v == 0 else (f'{ten} hơn {int(v)} {dv}' if v > 0 else f'{ten} kém {int(-v)} {dv}')
    if c['doi'] is not None:
        return f"{c['doi'][1]} {int(v)} {dv}"
    return f'{int(v)} {dv}'


def dieu_kien(c):
    """Bảng kết quả theo số đo nguyên → câu điều kiện của vé."""
    if c['loai'] == 'hc':
        rng = range(-8, 9)
    else:
        rng = range(0, int(c['moc']) + 6)
    nhom = []
    for v in rng:
        r = ket_qua(c, v)
        if nhom and nhom[-1][0] == r:
            nhom[-1][2] = v
        else:
            nhom.append([r, v, v])
    lo0, hi0 = rng[0], rng[-1]
    dv = c['dv']
    if c['loai'] == 'hc':
        ten = f"hiệu số {dv} {c['doi'][1]}"
    elif c['doi'] is not None:
        ten = f"{dv} của {c['doi'][1]}"
    else:
        ten = dv

    def khoang(lo, hi):
        a, b = lo == lo0, hi == hi0
        f = lambda x: so(x)
        if c['loai'] == 'hc':
            if a and b: return 'mọi'
            if a: return f'≤ {f(hi)}'
            if b: return f'≥ {f(lo)}'
            return f'= {f(lo)}' if lo == hi else f'{f(lo)} đến {f(hi)}'
        if a and b: return 'mọi'
        if a: return f'≤ {f(hi)}'
        if b: return f'≥ {f(lo)}'
        return f'đúng {f(lo)}' if lo == hi else f'{f(lo)}–{f(hi)}'

    if len(nhom) == 2 and {nhom[0][0], nhom[1][0]} == {1, -1}:
        th = next(n for n in nhom if n[0] == 1)
        if c['loai'] == 'hc':
            return f'cần {ten} {khoang(th[1], th[2])} để thắng'
        return f'cần {khoang(th[1], th[2])} {ten} để thắng'
    phan = sorted(nhom, key=lambda n: -n[0])
    if c['loai'] == 'hc':
        return f'{ten}: ' + ', '.join(f'{khoang(lo, hi)} = {KQ[r].lower()}' for r, lo, hi in phan)
    return ', '.join(f'{khoang(lo, hi)} {ten} = {KQ[r].lower()}' for r, lo, hi in phan)


def nhan_ut(d):
    if not d:
        return ''
    if d.get('top'):
        return f"TOP {d['top']}"
    if d.get('uu_tien'):
        return f"Ưu tiên {d['uu_tien']}"
    return ''


BAC = ['C', 'C+', 'B', 'A']


def phan_bo_may(ve):
    m = ve.get('may')
    if not m:
        return f"Bộ máy: không có kèo cùng thị trường trên tab giải; vé @{gia(ve['gia'])}"
    s = f"Bộ máy: {m['cua']} @{gia(m['gia'])} "
    tr = m.get('truoc')
    if tr:
        nc = nhan_ut(tr)
        huong = 'HẠ xuống' if BAC.index(m['tier']) < BAC.index(tr['tier']) else (
            'NÂNG lên' if BAC.index(m['tier']) > BAC.index(tr['tier']) else 'giữ')
        moi = m['tier'] + (f", {nhan_ut(m)}" if nhan_ut(m) else '')
        s += (f"là {nc} (tier {tr['tier']})" if nc else f"là tier {tr['tier']}") + f" tới lúc chốt {m['chot']} thì {huong} {moi}"
        if m.get('ly_do'):
            s += f" ({m['ly_do']})"
    else:
        s += f"tier {m['tier']}"
        if m.get('uu_tien'):
            s += f", Ưu tiên {m['uu_tien']}"
        if m.get('top'):
            s += f", ★ TOP {m['top']}" + (f" khung {m['khung']}" if m.get('khung') else '')
        if not m.get('uu_tien') and not m.get('top'):
            s += ', không vào Ưu tiên/TOP'
        if m.get('chot'):
            s += f" lúc chốt {m['chot']}"
        if m.get('ly_do'):
            s += f" ({m['ly_do']})"
    s += f"; mẫu {pt(m['mau'])} / hòa vốn {pt(m['hoa_von'])}, EV {pt(m['ev'], True)}"
    if m.get('ky_vong'):
        s += f", kỳ vọng {m['ky_vong']}"
    return s + f"; vé @{gia(ve['gia'])}"


def ghi_chu(ve):
    """Trả (J, K) theo mẫu dòng 34."""
    c = doc_cua(ve)
    v = so_do(c, ve['kq'])
    r = ket_qua(c, v)
    l = lai(r, ve)
    nhan_lai = 'lỗ ròng' if l < 0 else 'lãi ròng'
    kq_vé = f"{ve['cua']} {KQ[r].upper()} ({mo_ta_so_do(c, v)}, {nhan_lai} {tien(l)})"
    if ve.get('cash_out') not in (None, ''):
        co = ve['cash_out']; lc = co - ve['tien']; ch = co - (ve['tien'] + l)
        p2 = (f" – nếu giữ vé: {kq_vé} → cash out thực nhận {so(co)} đ ({'lỗ ròng' if lc < 0 else 'lãi ròng'} {tien(lc)}), "
              f"{'cao' if ch >= 0 else 'thấp'} hơn {so(abs(ch))} đ so với giữ vé")
        j = 'Cash out'
    else:
        p2 = f' → {kq_vé}'
        j = KQ[r]
    k = f"{phan_so_lieu(ve['kq'])}{p2} • {phan_bo_may(ve)} • {dieu_kien(c)}"
    return j, k


def ke_hoach(ves, bay_gio=None):
    gio = bay_gio or (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=7)).strftime('%d/%m/%Y %H:%M')
    out = []
    for ve in ves:
        j, k = ghi_chu(ve)
        d = ve['dong']
        out += [{'cell': f'{TAB}!J{d}', 'value': j}, {'cell': f'{TAB}!K{d}', 'value': k},
                {'cell': f'{TAB}!L{d}', 'value': f"{ve.get('cap_nhat') or gio} GMT+7"}]
    return out


def tu_kiem():
    loi = []
    j, k = ghi_chu(MAU_VAO)
    if j != 'Thua' or k != K34:
        loi.append(f'Dòng 34 không tái tạo đúng:\n  có : {k}\n  cần: {K34}')
    ca = [  # (cửa, trận, kq tối thiểu, số đo → kết quả)
        ('Fulham +0,75 FT', 'Tottenham Hotspur – Fulham', {'ft': [1, 1]}, 'Thắng'),
        ('Fulham +0,75 FT', 'Tottenham Hotspur – Fulham', {'ft': [2, 1]}, 'Thua nửa'),
        ('Kawasaki Frontale +2 góc FT', 'FC Tokyo – Kawasaki Frontale', {'ft': [1, 0], 'goc': [8, 7]}, 'Thắng'),
        ('Kawasaki Frontale Tài 5,5 góc FT', 'FC Tokyo – Kawasaki Frontale', {'ft': [1, 0], 'goc': [8, 7]}, 'Thắng'),
        ('Xỉu 4,5 góc H1', 'Deportivo Alavés – Espanyol', {'ft': [2, 2], 'h1': [5, 4]}, 'Thua'),
        ('Tài 3 bàn FT', 'Werder Bremen – Borussia Mönchengladbach', {'ft': [2, 1]}, 'Hoàn tiền'),
        ('Tài 3,25 bàn FT', 'Freiburg – RB Leipzig', {'ft': [2, 1]}, 'Thua nửa'),
    ]
    for cua, tran, kq, can in ca:
        c = doc_cua({'cua': cua, 'tran': tran})
        r = KQ[ket_qua(c, so_do(c, kq))]
        if r != can:
            loi.append(f'{cua} với {kq}: ra {r}, cần {can}')
    if dieu_kien(doc_cua({'cua': 'Tài 3 bàn FT', 'tran': 'A – B'})) != '≥ 4 bàn = thắng, đúng 3 bàn = hoàn tiền, ≤ 2 bàn = thua':
        loi.append('Điều kiện Tài 3 bàn sai')
    return loi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--vao', type=Path)
    ap.add_argument('--ra', type=Path)
    ap.add_argument('--tu-kiem', action='store_true')
    a = ap.parse_args()
    if a.tu_kiem or not a.vao:
        loi = tu_kiem()
        print('Tự kiểm mẫu dòng 34:', 'ĐẠT' if not loi else 'LỖI'); [print(' -', x) for x in loi]
        sys.exit(bool(loi))
    plan = ke_hoach(json.loads(a.vao.read_text()))
    txt = json.dumps(plan, ensure_ascii=False, indent=1)
    (a.ra.write_text(txt) if a.ra else print(txt))


if __name__ == '__main__':
    main()
