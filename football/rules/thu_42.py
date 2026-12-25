"""A1 mục 42 (Nam duyệt 21/12/2026 15:18, 6 tab kèo): THỬ SONG SONG – LA LIGA VÀ CHẤP GÓC FT (ĐANG THỬ 22/12/2026–30/01/2027).

Chỉ tính lại từ hồ sơ engine (results/ho_so/<ngày>/<giải>/<lượt>/engine.json) và kết quả đã chấm; KHÔNG đổi tier, Ưu tiên,
R, Sheet hay quy tắc đang áp. 31/01/2027 báo Nam: bản nào qua được cả backtest 4 tuần lẫn thời gian chạy thử mới đề xuất áp.

  • bien_the_a(o)          – (a) chấp góc FT: bỏ RIÊNG bước hạ C+ vì lệch thị trường > 8 điểm (mục 8); giữ mọi bước khác.
  • bien_the_b(o, a)       – (b) La Liga (chấp bàn, Tài/Xỉu bàn, góc H1, chấp góc): co xác suất mô hình a (0,25 / 0,50) về
                              xác suất thị trường bỏ biên, tính lại EV, EV mô hình, lệch, công thức tier mục 8, rồi giữ số
                              bậc bị hạ bởi các bước khác như bản gốc (xấp xỉ, ghi rõ trong báo cáo).
  • bien_the_c(o, cung_tran) – (c) chấp góc FT: đối chiếu chiều với thị trường tổng góc từng đội (mục 39 tgn/tgk cùng trận):
                              'đồng chiều' / 'ngược chiều' / None (thiếu giá).
  • bao_cao(tu, den, kq)   – gom hồ sơ lượt cuối mỗi trận + kết quả → RR 1R mỗi bản so bản đang áp.
CLI: python3 -B rules/thu_42.py 2026-12-22 2027-01-30 --ket-qua '/mnt/project-files/cham_*/ket_qua_*.json' [--ra bao_cao_42.md]
"""
import argparse
import glob
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from rules import la_liga_44 as L44                                     # noqa: E402

DANG_THU = 'ĐANG THỬ'
AB = ('A', 'B')
THANG = ['C', 'C+', 'B', 'A']
W_MO_HINH = 0.4                       # hc, tot, h1, chc: trọng số mô hình mục 8 (40/30/30)
LL_THI_TRUONG = ('hc', 'tot', 'h1', 'chc')   # góc FT giữ làm đối chứng (Codex 21/12)
MUC_CO = (0.25, 0.50)


def _steps(o):
    return [tuple(z) + (None,) * (3 - len(z)) for z in (o.get('steps') or ())]


def tier_cong_thuc(o):
    for m, k, _ in _steps(o):
        if m == '8' and str(k).startswith('tier '):
            return str(k)[5:].strip()
    return None


def _la_buoc_lech(m, k, d):
    return m == '8' and d == 'C+' and 'lệch thị trường' in str(k)


def so_bac_ha_khac(o):
    """Số bậc tier cuối thấp hơn tier công thức do các bước KHÔNG phải lọc lệch thị trường."""
    goc = tier_cong_thuc(o)
    cuoi = o.get('truoc_cau_dao') or o.get('t')      # mục 43: cầu dao không phải bước hạ của riêng kèo
    if goc not in THANG or cuoi not in THANG:
        return 0
    lech = any(_la_buoc_lech(*s) for s in _steps(o))
    sau_lech = 'C+' if (lech and goc in AB) else goc
    return max(0, THANG.index(sau_lech) - THANG.index(cuoi))


def _ha(t, n):
    return THANG[max(0, THANG.index(t) - n)]


def bien_the_a(o):
    """(a) Chấp góc FT bỏ riêng lọc lệch > 8 điểm. Trả tier thử (bằng tier gốc nếu bước lọc không chạm kèo)."""
    if o.get('mk') != 'chc' or not o.get('odds'):
        return None
    if not any(_la_buoc_lech(*s) for s in _steps(o)):
        return o.get('t')
    goc = tier_cong_thuc(o)
    if goc not in AB:
        return o.get('t')
    return _ha(goc, so_bac_ha_khac(o))


def cong_thuc_8(ev, evm, gap, ps, pf, psa, odds, n_ok=True):
    """Công thức tier mục 8 (model.tier, nhánh không phải thẻ)."""
    ea = psa - 1 / odds
    same = (pf is None) or ps > pf
    if ev >= 0.10 and evm >= 0.10 and gap is not None and gap <= 0.08 and same and ea >= 0:
        t = 'A'
    elif ev >= 0.05 and evm > 0 and same and ea >= 0:
        t = 'B'
    elif ev >= 0.02 and ea >= 0.03 and odds >= 1.65 and evm > 0 and n_ok and same:
        t = 'C+'
    else:
        t = 'C'
    if t in AB and gap is not None and gap > 0.08:      # lọc lệch thị trường mục 8
        t = 'C+'
    return t


def bien_the_b(o, a):
    """(b) La Liga co mô hình a về thị trường. Trả dict(t, ev, gap) hoặc None nếu không xét."""
    if o.get('tab') != 'LL' or o.get('mk') not in LL_THI_TRUONG or not o.get('odds'):
        return None
    pm, pf, ps, psa, odds = o.get('pm'), o.get('pf'), o.get('ps'), o.get('psa'), o['odds']
    if None in (pm, pf, ps, psa) or o.get('ev') is None:
        return None
    pe = (o['ev'] + 1) / odds
    pm2 = (1 - a) * pm + a * pf
    pe2 = pe - W_MO_HINH * a * (pm - pf)
    ev2, evm2, gap2 = pe2 * odds - 1, pm2 * odds - 1, pe2 - pf
    t = cong_thuc_8(ev2, evm2, gap2, ps, pf, psa, odds)
    return dict(t=_ha(t, so_bac_ha_khac(o)), ev=ev2, gap=gap2)


def _nb_tai(lam, line, var_k=1.3):
    from model import nb_pmf
    pmf = nb_pmf(lam, lam * var_k)
    th = sum(p for k, p in enumerate(pmf) if k > line + 1e-9)
    hoa = sum(p for k, p in enumerate(pmf) if abs(k - line) < 1e-9)
    return th / max(1e-9, 1 - hoa)


def ky_vong_thi_truong(line, o_tai, o_xiu):
    """Kỳ vọng góc một đội mà giá Tài/Xỉu (bỏ biên) hàm ý, NB phương sai 1,3× (tìm nhị phân)."""
    p = (1 / o_tai) / (1 / o_tai + 1 / o_xiu)
    lo, hi = 0.2, 20.0
    for _ in range(50):
        mid = (lo + hi) / 2
        if _nb_tai(mid, line) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def _gia_tong(o):
    s = {x.get('side'): x.get('odds') for x in (o.get('sides') or [])}
    return (o.get('line'), s.get(0), s.get(1)) if None not in (o.get('line'), s.get(0), s.get(1)) else None


def bien_the_c(o, cung_tran):
    """(c) Chấp góc: hiệu kỳ vọng góc (nhà − khách) theo thị trường tổng góc từng đội so với cửa chọn."""
    if o.get('mk') != 'chc' or not o.get('odds') or o.get('line') is None:
        return None
    g = {x['mk']: _gia_tong(x) for x in cung_tran if x.get('mk') in ('tgn', 'tgk')}
    if not g.get('tgn') or not g.get('tgk'):
        return None
    hieu = ky_vong_thi_truong(*g['tgn']) - ky_vong_thi_truong(*g['tgk'])
    # line theo đội nhà (âm = nhà chấp); cửa nhà thắng khi hiệu + line > 0
    bien = hieu + o['line']
    nha = o.get('side') == 0
    dong = (bien > 0) == nha if abs(bien) > 1e-9 else None
    return dict(hieu=hieu, bien=bien, chieu=None if dong is None else ('đồng chiều' if dong else 'ngược chiều'))


def _rr(res, odds):
    return {'Thắng': odds - 1, 'Thắng nửa': (odds - 1) / 2, 'Hoàn': 0.0, 'Thua nửa': -0.5, 'Thua': -1.0}.get(res)


def nap_ho_so(tu, den):
    """Hồ sơ lượt cuối mỗi (ngày, mid, mk) trong [tu, den]."""
    out = {}
    for ngay in sorted(p.name for p in (ROOT / 'results' / 'ho_so').glob('20??-??-??')):
        if not (tu <= ngay <= den):
            continue
        for f in sorted(glob.glob(str(ROOT / 'results' / 'ho_so' / ngay / '*' / '*' / 'engine.json')),
                        key=lambda p: Path(p).parent.name.split('-')[1]):      # tên thư mục <mã A1>-<giờ UTC>-<mã>: xếp theo giờ
            try:
                rows = json.load(open(f))
            except (OSError, ValueError):
                continue
            for o in rows:
                out[(ngay, str(o.get('mid')), o.get('mk'))] = dict(L44.nhu_cu(o), _ngay=ngay)   # mục 44: La Liga nhìn theo bộ cũ
    return out


def nap_ket_qua(mau):
    kq = {}
    for f in sorted(glob.glob(mau)):
        try:
            d = json.load(open(f))
        except (OSError, ValueError):
            continue
        for r in d.get('keo', []):
            if r.get('res'):
                kq[(str(r.get('mid')), r.get('mk'))] = r['res']
    return kq


def bao_cao(tu, den, mau_kq):
    ho = nap_ho_so(tu, den)
    kq = nap_ket_qua(mau_kq)
    theo_tran = {}
    for (ngay, mid, mk), o in ho.items():
        theo_tran.setdefault((ngay, mid), []).append(o)
    nhom = {}

    def cong(ten, vao, o):
        res = kq.get((str(o.get('mid')), o.get('mk')))
        res = L44.NGUOC.get(res) if o.get('dao44') else res
        r = _rr(res, o['odds']) if res else None
        g = nhom.setdefault(ten, dict(keo=0, thang=0, thua=0, rr=0.0, chua=0))
        if not vao:
            return
        g['keo'] += 1
        if r is None:
            g['chua'] += 1
            return
        g['rr'] += r
        g['thang'] += r > 0
        g['thua'] += r < 0

    for (ngay, mid), rows in theo_tran.items():
        for o in rows:
            if not o.get('odds'):
                continue
            if o.get('mk') == 'chc':
                cong('Chấp góc – bản đang áp (A/B)', o.get('t') in AB, o)
                ta = bien_the_a(o)
                cong('Chấp góc – (a) bỏ lọc lệch (A/B)', ta in AB, o)
                c = bien_the_c(o, rows)
                if c and o.get('t') in AB:
                    cong(f"Chấp góc A/B – (c) {c['chieu']}", True, o)
            if o.get('tab') == 'LL' and o.get('mk') in LL_THI_TRUONG:
                cong('La Liga – bản đang áp (A/B)', o.get('t') in AB, o)
                for a in MUC_CO:
                    b = bien_the_b(o, a)
                    cong(f'La Liga – (b) co {int(a * 100)}% (A/B)', bool(b) and b['t'] in AB, o)
    dong = [f'# Mục 42 – thử song song La Liga và chấp góc ({DANG_THU}) {tu} → {den}', '',
            '| Bản | Kèo A/B | Thắng | Thua | Chưa chấm | RR 1R |', '|---|---:|---:|---:|---:|---:|']
    for ten in sorted(nhom):
        g = nhom[ten]
        dong.append(f"| {ten} | {g['keo']} | {g['thang']} | {g['thua']} | {g['chua']} | {g['rr']:+.2f} |")
    dong += ['', 'Ghi chú: (b) giữ số bậc bị hạ bởi bước khác như bản gốc (xấp xỉ); (c) chỉ xét khi có giá cả tgn và tgk cùng trận.']
    return '\n'.join(dong)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('tu'); ap.add_argument('den')
    ap.add_argument('--ket-qua', default='/mnt/project-files/cham_*/ket_qua_*.json')
    ap.add_argument('--ra')
    x = ap.parse_args()
    txt = bao_cao(x.tu, x.den, x.ket_qua)
    if x.ra:
        Path(x.ra).write_text(txt + '\n', encoding='utf-8')
    print(txt)
