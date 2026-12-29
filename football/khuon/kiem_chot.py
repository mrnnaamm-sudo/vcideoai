"""BẢNG KIỂM KỸ LƯỢT CHỐT T−20 cho Claude (Nam 23/12/2026) – chỉ đọc, không đổi kèo, không ghi Sheet.

Sau khi chot.py qua cổng, lệnh này gom một chỗ những gì Claude phải soi từng kèo và tự đối chiếu:
  • EV, xác suất công bằng, trần lệch thị trường tính lại độc lập (rules/kiem_lech_tt.py);
  • giá Pinnacle lúc chạy so với giá đã chốt, EV ở giá mới (giữ nguyên xác suất);
  • đội hình chính thức trong hồ sơ so với ESPN;
  • tier trước → chốt, từng bước hạ tier, lý do, R đề xuất (trận trước 24/12: R gợi ý).
Dòng '⚠' là chỗ phải tra tiếp trước khi báo Nam; không có '⚠' vẫn phải đọc từng kèo A/B.
  python3 -B khuon/kiem_chot.py --ngay 2026-12-26 --tran 'PL:Everton,PL:Fulham' [--anh <tệp ảnh giá>] [--khong-mang]
"""
import argparse
import datetime as dt
import json
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from khuon.dinh_danh import doi_key
from rules import co_odds as CO, do_tin as DTIN, gia_chay as GC, gia_toi_thieu as GTT, loai_keo as LK, kiem_lech_tt, nhan_r as NR, r_de_xuat as RDX
from rules.doi_tier import cua

GIA_GIAM = 0.03      # giá đang có thấp hơn giá chốt từ 3% thì nhắc


def _ten(s):
    s = unicodedata.normalize('NFKD', s.replace('ø', 'o').replace('đ', 'd').replace('ł', 'l'))
    return ''.join(c for c in s if not unicodedata.combining(c)).lower().replace('-', ' ').split()


def khac_xi(a, b):
    """Người của a không ghép được với ai trong b (trùng ít nhất một phần tên dài hơn 2 chữ)."""
    con = [set(t for t in _ten(x) if len(t) > 2) for x in b]
    ra = []
    for ten in sorted(a, key=lambda x: -len(_ten(x))):
        t = set(x for x in _ten(ten) if len(x) > 2)
        hop = max(con, key=lambda c: len(c & t), default=set())
        if hop & t:
            con.remove(hop)
        else:
            ra.append(ten)
    return ra


def gia_moi(o, anh):
    """Giá hiện tại đúng mốc của kèo và mốc chính hiện tại."""
    nha, khach = _doi(o)
    t = next((t for t in anh if doi_key(t['nha']) == doi_key(nha) and doi_key(t['khach']) == doi_key(khach)), None)
    dong = (t or {}).get('gia', {}).get(o['mk'], [])
    dung = next((d for d in dong if abs(d[0] - o['line']) < 1e-9), None) if o.get('line') is not None else None
    if o['mk'] == 'btts':
        dung = dong[0] if dong else None
    return dung and dung[1 + o['side']], next((d[0] for d in dong if d[3]), None)


def _doi(o):
    nha, khach = o['lab'].split(' – ')
    return nha.replace(' (Nhà)', ''), khach.replace(' (Khách)', '')


def lay_anh(giai, ngay):
    from khuon import chup_gia
    return chup_gia.anh(giai, ngay, dt.datetime.now(dt.timezone.utc))


def xi_espn(o):
    from khuon import nap_espn
    from khuon.espn import SLUG
    nha, khach = _doi(o)
    doc, _ = nap_espn.tim_tran(SLUG[o['tab']], nha, khach, o['kick'])
    return nap_espn.xi(doc, *nap_espn.names(doc['header']['competitions'][0])) if doc else None


def dong_keo(o, anh):
    """(các dòng in, các cảnh báo) của một kèo."""
    nhan = f"{o['tab']}{o['row']} {cua(o)}"
    if not o.get('odds'):
        return [f'  {nhan}: thiếu giá, bỏ'], []
    canh, tr = [], o.get('truoc_chot') or {}
    truoc = f"{tr['cua']} @{tr['odds']} {tr['t']} → " if tr else ''
    pe = (o['ev'] + 1) / o['odds']
    dong = [f"  {nhan}: {truoc}@{o['odds']} {o['t']} • EV {o['ev']:+.1%} • xác suất {pe:.1%}, giá công bằng {o['pf']:.1%}, "
            f"mẫu {o['ps']:.1%}, mô hình {o['pm']:.1%}" + (f" • {o['r37']['txt']}" if o.get('r37') else '')
            + (f" • R đề xuất {RDX.chu(o['rdx']['r'])} ({o['rdx']['ly']})" if o.get('rdx') else '')
            + (f" • Ưu tiên {o['pri']}" if o.get('pri') else '')]
    ha = [f'{m}: {k} → {d}' for m, k, d in o['steps'] if d]
    if ha or o['t'] in ('A', 'B'):
        dong.append('      hạ tier: ' + ('; '.join(ha) or 'không'))
    if o.get('co_odds'):
        dong.append('      cờ odds lạ (ĐANG THỬ, không đổi tier): ' + '; '.join(CO.NHOM[m]['ten'] for m in o['co_odds']))
    if (o.get('an_may') or {}).get('co'):
        dong.append(f"      cờ ăn may (ĐANG THỬ, không đổi tier): đội được chọn ăn may hơn {o['an_may']['lech']:.1f} bàn/trận".replace('.', ','))
    if o.get('gia_chay') and (c := GC.chu(o)):
        n = GC.nhom(o['gia_chay'])
        dong.append(f"      giá chạy (ĐANG THỬ, không đổi tier): {f'{GC.NHAN[n]}, {GC.DAU_HIEU[n]}' if n else 'thiếu số liệu'} • {c}")
    if (o.get('loai_keo') or {}).get('nhan') in ('nang', 'bip', 'may'):
        dong.append(f"      {LK.TEN[o['loai_keo']['nhan']].lower()} (ĐANG THỬ, không đổi tier): {LK.chu(o)}")
    if o.get('gia_tt'):
        dong.append('      giá tối thiểu (ĐANG THỬ, không đổi tier): ' + GTT.chu(o))
    if o.get('nhan_r'):
        dong.append('      R thử (ĐANG THỬ, không thay R đề xuất): ' + NR.chu(o))
    if o.get('do_tin'):
        dong.append('      độ tin (ĐANG THỬ, không đổi tier): ' + DTIN.chu(o))
    if o.get('ly_do_doi_tier'):
        dong.append('      đổi tier: ' + o['ly_do_doi_tier'])
    if anh is not None and o['mk'] != 'card':
        moi, chinh = gia_moi(o, anh)
        if chinh is None:
            dong.append('      giá lúc kiểm: nhà cái không còn mở kèo này')
            if o['t'] in ('A', 'B'):
                canh.append(f'{nhan}: không lấy được giá lúc kiểm (kèo đã đóng hoặc không khớp tên trận)')
        elif moi is None:
            dong.append(f'      giá lúc kiểm: không còn mốc này (mốc chính {chinh})')
            if o['t'] in ('A', 'B'):
                canh.append(f'{nhan}: nhà cái không còn mốc đã chốt (mốc chính {chinh})')
        else:
            ev = pe * moi - 1
            dong.append(f'      giá lúc kiểm: @{moi} • EV ở giá này {ev:+.1%} • mốc chính {chinh}')
            if o['t'] in ('A', 'B') and (moi <= o['odds'] * (1 - GIA_GIAM) or ev < 0.02):
                canh.append(f"{nhan}: giá tụt {o['odds']} → {moi}, EV còn {ev:+.1%}")
    return dong, canh


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--ngay', required=True)
    ap.add_argument('--tran', required=True, help='MÃ:Đội nhà, cách nhau dấu phẩy')
    ap.add_argument('--engine')
    ap.add_argument('--anh', help='dùng tệp ảnh giá có sẵn thay vì lấy giá mới')
    ap.add_argument('--khong-mang', action='store_true')
    a = ap.parse_args(argv)
    ngay = dt.date.fromisoformat(a.ngay)
    tep = Path(a.engine) if a.engine else ROOT / 'results' / f'engine_{ngay:%d-%m}.json'
    chon = {(m, doi_key(d)) for m, d in (x.strip().split(':', 1) for x in a.tran.split(','))}
    rows = [o for o in json.loads(tep.read_text(encoding='utf-8')) if (o['tab'], doi_key(_doi(o)[0])) in chon]
    thieu = chon - {(o['tab'], doi_key(_doi(o)[0])) for o in rows}
    canh = [f'{m}:{d} không có trong hồ sơ ngày' for m, d in sorted(thieu)]
    canh += kiem_lech_tt.kiem(rows, ngay)[0]
    canh += [f"{o['tab']}{o['row']} chưa phải bản chốt" for o in rows if not o.get('chot')]
    gia = {}
    for ma in {o['tab'] for o in rows}:
        try:
            gia[ma] = (json.loads(Path(a.anh).read_text(encoding='utf-8'))['tran'] if a.anh
                       else None if a.khong_mang else lay_anh(ma, a.ngay))
        except Exception as exc:
            gia[ma] = None
            canh.append(f'{ma}: không lấy được giá lúc kiểm ({exc})')
    for lab in dict.fromkeys(o['lab'] for o in rows):
        nhom = [o for o in rows if o['lab'] == lab]
        o = nhom[0]
        print(f"\n{o['time']} {o['tab']} {lab}")
        xi, khop = o.get('xi_chinh_thuc'), o.get('xi_chot') or [None, None]
        for i, doi in enumerate(_doi(o)):
            k = khop[i]
            print(f"  XI {doi}: " + (', '.join(xi[i]) if xi and xi[i] else 'CHƯA CÓ XI CHÍNH THỨC')
                  + (f" • khớp mô phỏng {k['khop']}/11, vắng công {k['vang_tc'] or 'không'}, vắng cánh {k['vang_canh'] or 'không'}" if k else ''))
            if not (xi and xi[i]):
                canh.append(f'{lab}: {doi} chưa có XI chính thức')
        if xi and all(xi) and not a.khong_mang:
            try:
                hai = xi_espn(o)
            except Exception as exc:
                hai = None
                print(f'  ESPN: lỗi {exc}')
            if hai:
                for i, doi in enumerate(_doi(o)):
                    lech = khac_xi(xi[i], hai[i])
                    print(f'  ESPN {doi}: trùng {11 - len(lech)}/11' + (f' • hồ sơ có, ESPN không: {", ".join(lech)}; ESPN: {", ".join(hai[i])}' if lech else ''))
                    if lech:
                        canh.append(f'{lab}: XI {doi} lệch ESPN {len(lech)} người ({", ".join(lech)})')
            else:
                print('  ESPN: chưa có XI để đối chiếu')
        for o in sorted(nhom, key=lambda o: ('A', 'B', 'C+', 'C').index(o['t'])):
            dong, c = dong_keo(o, gia.get(o['tab']))
            print('\n'.join(dong))
            canh += c
    print('\n' + ('\n'.join('⚠ ' + c for c in canh) if canh else 'KIỂM MÁY: không có cảnh báo; Claude vẫn đọc từng kèo A/B.'))
    return bool(canh)


if __name__ == '__main__':
    sys.exit(main())
