"""ĐO SONG SONG CÁC TIÊU CHÍ CÒN YẾU (24/12/2026; trận từ 26/12/2026 giờ VN) – ĐANG THỬ.

Chỉ tính lại từ hồ sơ sau trận: KHÔNG đổi tier, R đề xuất, Ưu tiên, Sheet hay A1. Căn cứ: 34.372 trận 5 giải và 965 kèo thật
(BAI_HOC_THEO_DOI mục 16). Hệ số cố định, không chỉnh trong thời gian thử. La Liga không tính (đang chạy bộ riêng mục 44).

  • Chấp góc FT: độ dao động góc mỗi đội 1,7 lần trung bình (máy 1,3).
  • Góc H1: kỳ vọng kéo một nửa về mốc nhà cái, độ dao động 1,1 (máy 1,3, không kéo).
  • Thẻ: độ dao động 1,3 (máy 1,6); trọng tài chỉ tính nửa phần lệch; và cả hai.
  • Mục 27: kèo bị hạ bậc vì đội hình yếu thắng thua ra sao.
Mỗi bản chọn cửa có EV cao nhất theo trọng số mục 8 (40/30/30), giá lúc chốt, vốn 1R.
CLI: python3 -B rules/do_tieu_chi.py [--tu 2026-12-26] [--den 2027-01-11] [--ket-qua <thư mục>]
"""
import collections
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import model                                                             # noqa: E402
from rules import phong_do_thu as PDT                                    # noqa: E402

NGAY = PDT.NGAY
BO_GIAI = ('LL',)                                # bộ riêng mục 44 tới 12/01/2027
W = (0.4, 0.3, 0.3)                              # mục 8: mô hình, mẫu, giá
AB = PDT.AB


def _tai_xiu(o, ky_vong, dao_dong):
    pmf = model.nb_pmf(ky_vong, ky_vong * dao_dong)
    return [(model.tot_ev(pmf, o['line'], g, cua == 0) + 1) / g for cua, g in enumerate(_gia(o))]


def _chap_goc(o, dao_dong):
    nha, khach = (model.nb_pmf(o['kv'][k], o['kv'][k] * dao_dong) for k in ('ch', 'ca_'))
    hieu = collections.defaultdict(float)
    for i, p in enumerate(nha):
        for j, q in enumerate(khach):
            hieu[i - j] += p * q
    nguoc, (g0, g1) = {-k: v for k, v in hieu.items()}, _gia(o)
    return [(model.ev_margin(hieu, o['line'], g0) + 1) / g0, (model.ev_margin(nguoc, -o['line'], g1) + 1) / g1]


def _the(o, dao_dong, phan_trong_tai=1.0):
    rf = o['kv'].get('rf') or 1.0
    return _tai_xiu(o, o['kv']['card'] / rf * (1 + (rf - 1) * phan_trong_tai), dao_dong)


# Bản đầu mỗi loại kèo là máy đang chạy (model.evaluate, model.chc_eval); ca kiểm so lại với xác suất máy đã ghi.
BAN = {
    'chc': (('Chấp góc, máy đang chạy', lambda o: _chap_goc(o, 1.3)),
            ('Chấp góc, dao động 1,7', lambda o: _chap_goc(o, 1.7))),
    'h1': (('Góc H1, máy đang chạy', lambda o: _tai_xiu(o, o['kv']['h1'], 1.3)),
           ('Góc H1, kéo nửa về mốc, dao động 1,1', lambda o: _tai_xiu(o, (o['kv']['h1'] + o['line']) / 2, 1.1))),
    'card': (('Thẻ, máy đang chạy', lambda o: _the(o, 1.6)),
             ('Thẻ, dao động 1,3', lambda o: _the(o, 1.3)),
             ('Thẻ, trọng tài tính nửa', lambda o: _the(o, 1.6, 0.5)),
             ('Thẻ, cả hai', lambda o: _the(o, 1.3, 0.5))),
}
CAN = {'chc': ('ch', 'ca_'), 'h1': ('h1',), 'card': ('card',)}


def _gia(o):
    return PDT._gia(o, 0), PDT._gia(o, 1)


def du_so(o):
    return (o.get('tab') not in BO_GIAI and o.get('mk') in BAN and o.get('line') is not None and o.get('ps') is not None
            and o.get('side') in (0, 1) and all(_gia(o)) and all((o.get('kv') or {}).get(k) for k in CAN[o['mk']]))


def hieu_that(o):
    """Số thật so với mốc, theo cửa đầu (nhà hoặc Tài); thiếu số → None."""
    so = PDT.that(o.get('az'))
    if o['mk'] == 'chc':
        return so['goc'][0] - so['goc'][1] + o['line'] if 'goc' in so else None
    if o['mk'] == 'card':
        return sum(so['the']) - o['line'] if 'the' in so else None
    m = re.search(r'Góc H1 (\d+)', o.get('az') or '')
    return int(m[1]) - o['line'] if m else None


def chon(o, pm):
    """(cửa, EV, xác suất ước tính cửa đầu) của cửa có EV cao nhất theo trọng số mục 8."""
    gia = _gia(o)
    ps = o['ps'] if o['side'] == 0 else 1 - o['ps']
    pf = (1 / gia[0]) / (1 / gia[0] + 1 / gia[1])
    pe = [W[0] * m + W[1] * (s + f) / 2 + W[2] * f for m, s, f in zip(pm, (ps, 1 - ps), (pf, 1 - pf))]
    ev = [p * g - 1 for p, g in zip(pe, gia)]
    cua = 0 if ev[0] >= ev[1] else 1
    return cua, ev[cua], pe[0]


def bi_ha_27(o):
    return any(str(s[0]) == '27' and len(s) > 2 and s[2] for s in o.get('steps') or ())


def bao_cao(tu=None, den=None, thu_muc=None):
    tu, den = str(tu or NGAY), str(den or '9999')
    ds = PDT._doc_ket_qua(tu, den, thu_muc)
    dau = f'TIÊU CHÍ CÒN YẾU, ĐO SONG SONG (ĐANG THỬ, vốn 1R mỗi kèo, từ {NGAY:%d/%m/%Y}, trừ La Liga)'
    if not ds:
        return dau + ': chưa có kèo nào được chấm'
    dong = [dau, '| Bản | Kèo | Sai số | EV từ 2% | EV từ 5% |', '|---|---:|---:|---|---|']
    for mk, ban in BAN.items():
        keo = [(o, h) for o in ds if o.get('mk') == mk and du_so(o) and (h := hieu_that(o)) is not None]
        for ten, tinh in ban:
            sai, ev2, ev5 = [], [], []
            for o, h in keo:
                cua, ev, pe0 = chon(o, tinh(o))
                rr = PDT._rr_cua(h if cua == 0 else -h, _gia(o)[cua])
                if abs(h) > 1e-9:
                    sai.append((pe0 - (h > 0)) ** 2)
                if ev >= 0.02:
                    ev2.append(rr)
                if ev >= 0.05:
                    ev5.append(rr)
            brier = f'{sum(sai) / len(sai):.4f}'.replace('.', ',') if sai else '–'
            dong.append(f'| {ten} | {len(keo)} | {brier} | {PDT._tong(ev2)} | {PDT._tong(ev5)} |')
    ha = [(o, PDT._RR[o['res']](o['odds'])) for o in ds if o.get('tab') not in BO_GIAI and o.get('res') in PDT._RR and bi_ha_27(o)]
    dong.append(f"Mục 27, kèo bị hạ bậc vì đội hình yếu: {len(ha)} kèo, {_tong_ha(ha)}")
    dong.append('Sai số là bình phương lệch giữa xác suất ước tính và kết quả, càng nhỏ càng tốt; giá tự nó khoảng 0,25.')
    return '\n'.join(dong)


def _tong_ha(ha):
    theo = [f"đang {t}: {PDT._tong([r for o, r in ha if o.get('t') == t])}" for t in ('B', 'C+', 'C') if any(o.get('t') == t for o, _ in ha)]
    return PDT._tong([r for _, r in ha]) + (f" ({'; '.join(theo)})" if theo else '')


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--tu')
    ap.add_argument('--den')
    ap.add_argument('--ket-qua', help='thư mục chứa ket_qua_*.json; bỏ trống = results/')
    a = ap.parse_args()
    print(bao_cao(a.tu, a.den, a.ket_qua))
