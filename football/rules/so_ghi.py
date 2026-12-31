"""MỤC GHI SỔ TRONG TIN CHỐT T−20 (Nam 01/01/2027 01:09 "Ghi cái gì cũng phải báo hết ra khi báo tin T-20") – ĐANG THỬ, mọi tab, trận từ 02/01/2027.

Các phần thử trước nay chỉ ghi sổ để đo, nay in ra cho kèo tier B trở lên của khung đang chốt, mỗi mục một dòng, đầu dòng là tốt hay xấu:
  🟢 tốt • 🟡 bình thường • 🔴 xấu • ⚪ chưa đủ số để nói.
CHỈ đọc hồ sơ ngày và in: KHÔNG đổi tier, R đề xuất, Ưu tiên, Sheet, A1 hay hồ sơ ngày, và không đổi luật khóa của phần thử nào.
Ngưỡng tô màu ở tệp này chỉ để dễ đọc, không dùng để đo. Mục nào lỗi hay mất mạng thì in ⚪, các mục khác vẫn chạy.
Không làm được trước giờ đá nên không có ở đây: giá đóng (chụp 2 phút và 1 phút trước giờ đá), sổ kèo rung (giờ nghỉ có tin riêng).
CLI: python3 -B rules/so_ghi.py <YYYY-MM-DD> --gio 03:00[,03:15] [--khong-mang]   (chạy sau chot.py và sau quant_b2.py cho-gia)
"""
import argparse
import datetime as dt
import json
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from rules import cau_dao as CD, do_qc as QC, do_tieu_chi as TC, loai_keo as LK, phong_do_thu as PDT, r_de_xuat as RDX, soi_tai as ST, thu_42 as T42   # noqa: E402
from rules.doi_tier import cua                                          # noqa: E402

AB = ('A', 'B')
DAU = 'MỤC GHI SỔ (ĐANG THỬ, không đổi tier/R)'
TOT, VUA, XAU, CHUA = '🟢', '🟡', '🔴', '⚪'
MANG = 'chưa tải được số liệu'
_so = lambda x, n=1: f'{x:.{n}f}'.replace('.', ',').replace('-', '−')
_ten = lambda o: o['lab'].replace(' (Nhà)', '').replace(' (Khách)', '')


# ---------- từng mục: trả (màu, chữ) hoặc None khi mục không áp cho loại kèo ----------
def doi_dau(o):
    """Mục 31: tỉ lệ ăn đúng cửa, đúng mốc trong các trận hai đội gặp nhau 5 năm qua."""
    m = re.search(r'H2H ([\d,]+)/(\d+) \((\d+)%\)', o.get('h2h') or '')
    if not m:
        return CHUA, 'Đối đầu: chưa có số liệu cho loại kèo này'
    an, n, pt = m[1], int(m[2]), int(m[3])
    mau = CHUA if n < 4 else TOT if pt >= 60 else XAU if pt <= 40 else VUA
    return mau, f"Đối đầu: cửa này ăn {an}/{n} trận hai đội gặp nhau" + (', quá ít trận' if n < 4 else '')


def cong_thuc(o):
    """Trọng số 35/35/30, 40/35/25 và cách tính góc H1, chấp góc đang đo: đổi cách tính thì kèo còn ở B trở lên không."""
    con = []
    if TC.du_so_8(o):
        con += [(c := TC.cham_8(o, w, bo))[0] == o['side'] and c[1] in AB for _, w, bo in TC.BAN_8[1:3]]
    if TC.du_so(o):
        con += [(c := TC.chon(o, f(o)))[0] == o['side'] and c[1] >= .05 for _, f in TC.BAN[o['mk']][1:]]
    if not con:
        return None
    n = sum(con)
    chu = 'vẫn chọn kèo này ở mức A/B' if n == len(con) else 'kèo chỉ mạnh ở vài cách tính' if n else 'kèo mạnh chỉ theo cách tính đang chạy'
    return (TOT if n == len(con) else VUA if n else XAU), f'Đổi cách tính: {n}/{len(con)} cách thử khác giữ kèo này, {chu}'


def gia_tut(o):
    """Góp ý QC: giá vào thấp hơn 0,05 thì kèo còn mạnh không (EV còn từ 5%, từ 2%)."""
    if o.get('mk') == 'card' or o.get('ev') is None:
        return None
    thap = _so(o['odds'] - .05, 2)
    if QC.giu_ev(o, .05, .05):
        return TOT, f'Giá tụt: nhà của bạn chỉ trả {thap} thì kèo vẫn đủ mạnh như tier B'
    if QC.giu_ev(o, .05, .02):
        return VUA, f'Giá tụt: trả {thap} thì còn lời dự kiến nhưng dưới mức tier B'
    return XAU, f'Giá tụt: trả {thap} là gần như hết lời dự kiến, chỉ vào khi còn gần {_so(o["odds"], 2)}'


def dem_tien(o):
    """Góp ý QC: phong độ mốc phần tư đếm theo tiền thu về."""
    moi = QC.ev_moc(o)
    if moi is None:
        return None
    d = moi - o['ev']
    if abs(d) < .005:
        return VUA, 'Phong độ đếm theo tiền thu về: như cách máy đang đếm'
    return (TOT, 'Phong độ đếm theo tiền thu về: tốt hơn cách máy đang đếm') if d > 0 else (XAU, 'Phong độ đếm theo tiền thu về: kém hơn cách máy đang đếm')


def kem_may(o):
    """B1: đội được chọn ăn may ít hơn đối thủ (chiều ngược lại đã có dòng CỜ ĂN MAY)."""
    a = o.get('an_may') or {}
    if o.get('mk') != 'hc' or a.get('lech') is None or a.get('co'):
        return None
    if a['lech'] <= -PDT.NGUONG_MAY + 1e-9:
        return TOT, 'Vận may: đội mình chọn gần đây kém may hơn đối thủ, kết quả thấp hơn mức sút trúng đích'
    return VUA, 'Vận may: hai đội ngang nhau'


def goc_tung_doi(o, cung):
    """Mục 42(c): giá góc từng đội có cùng chiều với cửa chấp góc không."""
    if o.get('mk') != 'chc':
        return None
    c = (T42.bien_the_c(o, cung) or {}).get('chieu')
    return {'đồng chiều': (TOT, 'Góc từng đội: giá góc của hai đội ủng hộ cửa này'),
            'ngược chiều': (XAU, 'Góc từng đội: giá góc của hai đội nghiêng về cửa kia')}.get(c, (CHUA, 'Góc từng đội: chưa có đủ giá để so'))


def goc_30(o, ls):
    """B2: góc trung bình 30 trận mỗi đội so với mốc."""
    if o.get('mk') not in ('cor', 'chc') or o.get('tab') not in PDT.CSV:
        return None
    if ls is None:
        return CHUA, f'Góc 30 trận: {MANG}'
    ten = [ST.DOI[o['tab']].get(int(x)) for x in o['identity'][3:5]]
    k = PDT.ky_vong_30(ls, (PDT._ngay(o), *ten)) if all(ten) else None
    if not k:
        return CHUA, 'Góc 30 trận: chưa đủ 30 trận mỗi đội'
    hieu = (k['chc'] + o['line'] if o['mk'] == 'chc' else k['cor'] - o['line']) * (1 if o['side'] == 0 else -1)
    chu = f"khoảng {_so(k['cor'])} góc cả trận" if o['mk'] == 'cor' else f"đội nhà {'hơn' if k['chc'] >= 0 else 'kém'} khoảng {_so(abs(k['chc']))} góc"
    if abs(hieu) < .25:
        return VUA, f'Góc 30 trận: {chu}, sát mốc'
    return (TOT, f'Góc 30 trận: {chu}, ủng hộ') if hieu > 0 else (XAU, f'Góc 30 trận: {chu}, ngược cửa này')


def doi_dau_troi(o):
    """B4: Liga Portugal, J1, đội trội đối đầu cùng giải."""
    if o.get('mk') != 'hc' or o.get('tab') not in PDT.B4_GIAI:
        return None
    c = PDT.doi_dau_troi(o)
    if c is None:
        return VUA, 'Đội trội khi gặp nhau: không đội nào trội hẳn'
    return (TOT, 'Đội trội khi gặp nhau: là đội mình chọn') if c == o['side'] else (XAU, 'Đội trội khi gặp nhau: là đối thủ')


def tai_cam(o, ls):
    """Sổ kèo Tài bị câm: mô hình thứ hai có nghi kèo Tài không."""
    if o.get('mk') != 'tot' or o.get('side') != 0:
        return None
    r = ST.soi(o, ls, ST.he_so()) if ls and o.get('tab') in ST.DOI else None
    if r is None:
        return CHUA, 'Tài dễ câm: ' + (MANG if o.get('tab') in ST.DOI and ls is None else 'chưa có số liệu để soi')
    duoi = '(cách soi này trên trận cũ còn nghi nhầm nhiều)'
    return (XAU, f'Tài dễ câm: bị nghi, số cú sút không ủng hộ nhiều bàn {duoi}') if r['nghi'] else (TOT, f'Tài dễ câm: không bị nghi {duoi}')


def ly_gia(o):
    """Mục 36(b): giá đổi từ lúc phân tích có tin đi kèm không."""
    g = (o.get('nhan_gia') or {}).get('nhan')
    return {'ổn định': (TOT, 'Giá từ lúc phân tích: ổn định'), 'có lô-gíc': (VUA, 'Giá từ lúc phân tích: có đổi, có tin lực lượng hoặc đội hình đi kèm'),
            'nhiễu': (XAU, 'Giá từ lúc phân tích: có đổi mà không thấy tin gì giải thích')}.get(g)


def cau_dao(o):
    """Sổ mục 43: 30 kèo La Liga gần nhất cùng loại, máy đoán kém hay hơn giá."""
    if o.get('tab') not in CD.GIAI or o.get('mk') not in CD.THI_TRUONG:
        return None
    st = CD.trang_thai(o['tab'], o['mk'], str(PDT._ngay(o)))
    if st['chenh'] is None:
        return CHUA, f"Máy so với giá ở La Liga: mới {st['n']}/{CD.SO_KEO} kèo"
    return (XAU if st['khoa'] else TOT), f"Máy so với giá ở La Liga: {CD.SO_KEO} kèo gần nhất cùng loại máy đoán {'kém hơn' if st['khoa'] else 'không kém'} giá nhà cái"


def la_liga_43(o, db):
    """Mục 43(d): bản mô hình mới cho La Liga chọn cửa nào."""
    if o.get('tab') != 'LL' or o.get('mk') not in ('hc', 'tot', 'chc', 'cor', 'h1'):
        return None
    from rules import thu_43 as T43
    import numpy as np
    u = (db or {}).get(str(o['mid']).removeprefix('LL'))
    gia = TC._gia(o)
    if not u or not all(gia) or len(o.get('mau_tran') or ()) != 2:
        return CHUA, f'Mô hình mới La Liga: {MANG}'
    tb = u['V2'] if o['mk'] in T43.BAN else u['G2'][2:] if o['mk'] == 'h1' else u['G2'][:2]
    r = T43.cham(T43.xac_suat(o['mk'], tb, o['line']), np.array(gia), T43._mau(*o['mau_tran'], o['mk'], o['line']), o['mk'])
    if r['side'] != o['side']:
        return XAU, 'Mô hình mới La Liga: chọn cửa ngược lại'
    return (TOT, 'Mô hình mới La Liga: cùng cửa, cũng ở mức A/B') if r['t'] in AB else (VUA, 'Mô hình mới La Liga: cùng cửa nhưng chưa tới mức B')


def anti_soi(o, so):
    """Soi ngược của Anti ở lượt phân tích; so None là ngày này không có sổ."""
    m = next((m for m in so or () if m['mid'] == o['mid']), None)
    k = next((k for k in (m or {}).get('keo', ()) if (k['mk'], k['side'], k['line']) == (o['mk'], o['side'], o['line'])), None)
    if not k:
        return CHUA, 'Anti tìm lý do thua: chưa soi kèo này (mới lên B hoặc đổi mốc sau lúc soi)'
    if m['anti']['nguy_nhat'] != k['ma']:
        return TOT, 'Anti tìm lý do thua: không phải kèo nguy nhất của trận'
    ly = m['anti']['vi_sao_chon']
    for x in m['keo']:
        ly = re.sub(rf"\b{x['ma']}\b(?: \([^)]*\))?", x['ten'].split(': ', 1)[-1], ly)
    return (XAU, f'Anti tìm lý do thua: kèo nguy nhất trong {len(m["keo"])} kèo. {ly}') if len(m['keo']) > 1 else (VUA, f'Anti tìm lý do thua: {ly}')


# ---------- cả khung ----------
def dong_keo(o, cung, ls=None, db=None, soi=None):
    """Các dòng của một kèo; mục hỏng thì thành ⚪, không làm hỏng cả khối."""
    muc = (('Đối đầu', lambda: doi_dau(o)), ('Đổi cách tính', lambda: cong_thuc(o)), ('Giá tụt', lambda: gia_tut(o)),
           ('Giá từ lúc phân tích', lambda: ly_gia(o)), ('Vận may', lambda: kem_may(o)), ('Phong độ đếm theo tiền thu về', lambda: dem_tien(o)),
           ('Tài dễ câm', lambda: tai_cam(o, ls)), ('Góc từng đội', lambda: goc_tung_doi(o, cung)), ('Góc 30 trận', lambda: goc_30(o, ls)),
           ('Đội trội khi gặp nhau', lambda: doi_dau_troi(o)), ('Máy so với giá ở La Liga', lambda: cau_dao(o)),
           ('Mô hình mới La Liga', lambda: la_liga_43(o, db)), ('Anti tìm lý do thua', lambda: anti_soi(o, soi)))
    ra = []
    for ten, f in muc:
        try:
            r = f()
        except Exception as exc:
            print(f'Mục ghi sổ, {ten}: {_ten(o)} lỗi {type(exc).__name__}: {exc}', file=sys.stderr)
            r = CHUA, f'{ten}: chưa tính được'
        if r:
            ra.append(f'{r[0]} {r[1]}')
    return ra


def bi_ha(o):
    """Kèo dưới B chỉ vì một bước hạ đang được đo; đã có dòng Shadow thì không nhắc lại."""
    if o.get('t') in AB or not o.get('odds') or o.get('tab') == 'LL' or (o.get('shadow') or {}).get('ap'):
        return None
    if T42.tier_cong_thuc(o) not in AB:
        return None
    ly = [chu for dk, chu in ((TC.bi_ha_lech(o), 'máy lệch giá quá xa'), (TC.bi_ha_27(o), 'đội hình yếu')) if dk]
    return ', '.join(ly) or None


def cuoi_tin(keo):
    """Phần chung của khung: kèo bị hạ đang đo, giá chạy của chấp bàn C+/C, Quant B cách cũ."""
    from rules import gia_chay as GC, quant_b2 as QB2
    ra = [f"🔴 Bị hạ tier, chỉ theo dõi: {_ten(o)}, {cua(o)} @{_so(o['odds'], 2)}, còn {o['t']} vì {ly}" for o in keo if (ly := bi_ha(o))]
    for o in keo:
        dh = GC.nhom(o['gia_chay']) if o.get('t') not in AB and o.get('gia_chay') else None
        if dh:
            ra.append(f"{TOT if GC.NHAN[dh] == 'Đáng xem' else XAU} Giá chạy ở kèo {o['t']}: {_ten(o)}, {cua(o)}, {GC.DAU_HIEU[dh].lower()}")
    q = {o['mid']: o for o in keo if o.get('qb2')}
    cu = [f"{_ten(o)}, {QB2.ten_keo(o['lab'], k)} @{QB2._gia(k['odds'])} {k['nha']}" for o in q.values() for k in o['qb2']['chon']]
    if q:
        ra.append(f"{CHUA} Quant B cách cũ (ba nhà, chỉ đếm để so, không vào): " + ('; '.join(cu) or 'không chọn kèo nào'))
    return ra


def _lich_su(giai, ngay, mang):
    """(sổ góc thẻ, sổ sút) của giải ở football-data; mất mạng → (None, None)."""
    if giai not in PDT.CSV or not mang:
        return None, None
    p = Path(tempfile.gettempdir()) / 'so_ghi_lich_su'
    try:
        PDT.tai_lich_su(giai, ngay, p)
        return PDT.doc_lich_su(giai, p), ST.doc_csv(giai, p)
    except (OSError, ValueError) as exc:
        print(f'Mục ghi sổ: chưa tải được lịch sử {giai}: {exc}', file=sys.stderr)
        return None, None


def _du_bao_43(keo, mang):
    """Dự báo bản mới La Liga cho các trận sắp đá; chỉ thêm trận vào bản trong bộ nhớ, không ghi sổ thu_43_LL.json."""
    if not mang or not any(o['tab'] == 'LL' for o in keo):
        return None
    try:
        from rules import thu_43 as T43
        d = T43.doc()
        for o in {o['mid']: o for o in keo if o['tab'] == 'LL'}.values():
            _, i, _, h, a = map(str, o['identity'])
            if all(r['id'] != i for r in d['tran']):
                d['tran'].append(dict(id=i, utc=o['kick'], h=h, a=a, mua=True, **{k: [None, None] for k in T43.COT}))
                ng = str(dt.date.fromisoformat(o['kick'][:10]) - dt.timedelta(days=1))
                if ng not in d['elo']:
                    d['elo'][ng] = T43._elo_ngay(ng, d['ten'])
        d['tran'].sort(key=lambda r: r['utc'])
        return T43.du_bao(d)
    except Exception as exc:
        print(f'Mục ghi sổ: chưa tính được mô hình mới La Liga: {type(exc).__name__}: {exc}', file=sys.stderr)
        return None


def bao(rows, ngay, gio, mang=True, soi=None):
    rows = LK.bu_mau(rows)                                              # mẫu trận chỉ nằm ở một dòng mỗi trận
    keo = [o for o in rows if o.get('time') in gio and o.get('chot')]
    ab = [o for o in keo if o.get('t') in AB and o.get('odds')]
    ngay = dt.date.fromisoformat(str(ngay))
    ls = {g: _lich_su(g, ngay, mang) for g in {o['tab'] for o in ab if o['mk'] in ('cor', 'chc') or o['mk'] == 'tot' and o['side'] == 0}}
    db = _du_bao_43(ab, mang)
    ra = [f'{DAU}: {len(ab)} kèo tier B trở lên, khung {", ".join(gio)}']
    for o in ab:
        a, b = ls.get(o['tab'], (None, None))
        ra += [f"KÈO {o['tab']} {o['time']} {_ten(o)}: {cua(o)} @{_so(o['odds'], 2)}, tier {o['t']}"]
        ra += ['  ' + d for d in dong_keo(o, [x for x in rows if x['mid'] == o['mid']], b if o['mk'] == 'tot' else a, db, soi)]
    try:
        chung = cuoi_tin(keo)
    except Exception as exc:
        print(f'Mục ghi sổ, phần chung lỗi {type(exc).__name__}: {exc}', file=sys.stderr)
        chung = [f'{CHUA} Phần chung: chưa tính được']
    return ra + ['CHUNG CẢ KHUNG'] + ['  ' + d for d in chung] + ['--- XONG MỤC GHI SỔ ---']


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('ngay')
    ap.add_argument('--gio', required=True, help='giờ đá theo giờ VN, nhiều giờ cách nhau dấu phẩy')
    ap.add_argument('--khong-mang', action='store_true')
    a = ap.parse_args(argv)
    d = dt.date.fromisoformat(a.ngay)
    f = ROOT / 'results' / f'engine_{d:%d-%m}.json'
    s = ROOT / 'results' / 'anti_viec' / f'{a.ngay}_soi.json'
    print(*bao(json.loads(f.read_text(encoding='utf-8')), a.ngay, a.gio.split(','), not a.khong_mang,
               json.loads(s.read_text(encoding='utf-8')) if s.exists() else None), sep='\n')


if __name__ == '__main__':
    main()
