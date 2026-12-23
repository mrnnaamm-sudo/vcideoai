#!/usr/bin/env python3
"""GHI KÈO RUNG VÀO TAB GIẢI (A1 mục 45(j)) – luồng 03 chạy sau mỗi khung nghỉ và sau lượt chấm.

Đọc sổ results/rung/<ngày>.json, lấy kèo VÀO ĐƯỢC (tier A/B), ghi vào vùng dòng riêng GIAI[ma]['vung_rung'] của tab giải
(không chạm vùng kèo trước trận, không ghi cột danh sách kèo). Trận đã có trên Sheet thì ghi đè đúng dòng của nó, nên
chạy lại không nhân đôi; kèo đã bị bỏ khỏi sổ thì dòng cũ của trận đó được xóa trống. Ghi xong đọc ngược, lệch → mã 1.

  python3 -B tools/ghi_rung.py --ngay 2026-12-26 [--so /mnt/project-files/rung/2026-12-26.json]               chạy thử
  python3 -B tools/ghi_rung.py --ngay 2026-12-26 [--so …] --thuc-hien                                         ghi thật
Khóa: GOOGLE_SHEETS_SA_B64 như tools/ghi_sheet_sa.py."""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'tools'))
import ghi_sheet_sa as G                                               # noqa: E402
from khuon.giai import GIAI                                            # noqa: E402
from khuon.ke_hoach import coord, dia_chi                              # noqa: E402
from rules import r_de_xuat as RDX                                     # noqa: E402
from rules.keo_rung import CANH_BAO, phan_tram, so                     # noqa: E402
from rules.khung_rung import keo_vao                                   # noqa: E402

VN = dt.timezone(dt.timedelta(hours=7))
O = ('ngay', 'tran', 'phan_tich', 'gia', 'mau_keo', 'can_cu', 'tier', 'nguon', 'ket_luan', 'thuc_te', 'ket_qua', 'gio')


def _cap(v):
    return f'{v[0]}–{v[1]}' if v else 'chưa có'


def dong(ngay, x, t):
    """Giá trị các cột O của một kèo vào được x thuộc trận t trong sổ."""
    kick = dt.datetime.fromisoformat(t['kick'].replace('Z', '+00:00')).astimezone(VN)
    goc = next(k for k in t['keo'] if k['vao'] and (k['mk'], k['cua']) == (x['mk'], x['cua']))
    h = t['h1']
    gia_luc = dt.datetime.fromtimestamp(t['luc_gia'], VN).strftime('Giá lúc %H:%M %d/%m') if t.get('luc_gia') else ''
    may = f"máy {phan_tram(goc['pm'])}, giá {phan_tram(goc['pf'])}, EV {so(round(100 * goc['ev'], 1), True)}%"
    r_dx = f" • R đề xuất {RDX.chu(x['von'])}" if RDX.ap(ngay) else ''   # mục 46
    return dict(ngay=(ngay - dt.date(1899, 12, 30)).days, tran=x['tran'], phan_tich=x['cua'], gia=round(x['odds'], 3),
                mau_keo=f"H1 {_cap(h.get('ban'))} • góc {_cap(h.get('goc'))} • sút {_cap(h.get('sut'))} • thẻ vàng {_cap(h.get('vang'))}"
                        + (f" • THẺ ĐỎ {_cap(h['do'])}" if sum(h.get('do') or [0]) else ''),
                can_cu=f'{may} • {CANH_BAO}', tier=x['t'], nguon=x['von'] if RDX.ap(ngay) else gia_luc,
                ket_luan=f"Ưu tiên {x['pri']} • KÈO RUNG giờ nghỉ • tier {x['t']}{r_dx} • {may} • dưới {so(round(goc['san'], 2))} thì bỏ",
                thuc_te=t.get('thuc_te') or '', ket_qua=x['res'] if t.get('ft') else '',
                gio=round((kick.hour * 60 + kick.minute) / 1440, 9))


def ke_hoach(ngay, so_ngay, ma, vung):
    """vung: {dòng: [ngày, trận]} hiện có trong vung_rung. → {dòng: dict cột hoặc None (xóa trống)}."""
    s = (ngay - dt.date(1899, 12, 30)).days
    keo = {}
    for x in keo_vao(so_ngay, [ma]):
        keo.setdefault(x['tran'], []).append(dong(ngay, x, so_ngay[x['mid']]))
    ra = {}
    cua_ngay = {f"{t['nha']} (Nhà) – {t['khach']} (Khách)" for t in so_ngay.values() if t['tab'] == ma}
    dau, cuoi = GIAI[ma]['vung_rung']
    trong = iter(r for r in range(dau, cuoi + 1) if r not in vung)
    for tran in sorted(cua_ngay):
        cu = [r for r, (n, ten) in sorted(vung.items()) if n == s and ten == tran]
        moi = keo.get(tran, [])
        for d in moi:
            r = cu.pop(0) if cu else next(trong, None)
            if r is None:
                raise ValueError(f'{ma}: vùng kèo rung {dau}–{cuoi} đã đầy')
            ra[r] = d
        ra.update(dict.fromkeys(cu))
    return ra


def doc_vung(tok, ma):
    cf, c = GIAI[ma], GIAI[ma]['cot']
    dau, cuoi = cf['vung_rung']
    vr = G.goi(tok, 'GET', '/values:batchGet', params={'ranges': [dia_chi(cf['tab'], f"{c['ngay']}{dau}:{c['kq_truoc']}{cuoi}")],
                                                       'valueRenderOption': 'UNFORMATTED_VALUE'})['valueRanges'][0]
    return {dau + i: row for i, row in enumerate(vr.get('values', [])) if any(v not in ('', None) for v in row)}


def lech(ke, vung, ma):
    """Ô đọc ngược khác kế hoạch."""
    c = GIAI[ma]['cot']
    c0 = coord(c['ngay'] + '1')[0]
    ra = []
    for r, d in ke.items():
        for k in O:
            i = coord(c[k] + '1')[0] - c0
            co = (vung.get(r) or [])[i:i + 1] or ['']
            muon = '' if d is None else d[k]
            if co[0] != muon and not (isinstance(muon, float) and isinstance(co[0], (int, float)) and abs(co[0] - muon) < 1e-6):
                ra.append(f'{c[k]}{r}: có {co[0]!r}, cần {muon!r}')
    return ra


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--ngay', required=True, type=dt.date.fromisoformat)
    ap.add_argument('--so', type=Path)
    ap.add_argument('--thuc-hien', action='store_true')
    a = ap.parse_args(argv)
    tep = a.so or ROOT / 'results/rung' / f'{a.ngay}.json'
    if not tep.exists():
        sys.exit(f'Không có sổ kèo rung {tep}')
    so_ngay = json.loads(tep.read_text(encoding='utf-8'))
    tok, _ = G.lay_token()
    ke = {}
    for ma in sorted({t['tab'] for t in so_ngay.values()}):
        ke[ma] = ke_hoach(a.ngay, so_ngay, ma, {r: row[:2] for r, row in doc_vung(tok, ma).items()})
        for r, d in ke[ma].items():
            print(f"{GIAI[ma]['tab']} dòng {r}: " + (f"{d['tran']} • {d['phan_tich']} @{so(d['gia'])} • {d['tier']} • {d['ket_qua'] or 'chờ kết quả'}" if d else 'xóa trống'))
    data = [{'range': dia_chi(GIAI[ma]['tab'], f"{GIAI[ma]['cot'][k]}{r}"), 'values': [['' if d is None else d[k]]]}
            for ma, x in ke.items() for r, d in x.items() for k in O]
    if not data:
        print('Không có kèo rung tier A/B để ghi')
        return
    if not a.thuc_hien:
        print(f'CHẠY THỬ – {len(data)} ô, chưa ghi. Thêm --thuc-hien để ghi thật.')
        return
    G.goi(tok, 'POST', '/values:batchUpdate', {'valueInputOption': 'RAW', 'data': data})
    loi = [f"{GIAI[ma]['tab']}!{e}" for ma, x in ke.items() for e in lech(x, doc_vung(tok, ma), ma)]
    print(f'ĐÃ GHI {len(data)} ô, đọc ngược lệch {len(loi)} ô')
    if loi:
        print('\n'.join(loi))
        sys.exit(1)


if __name__ == '__main__':
    main()
