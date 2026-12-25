"""A1 mục 36 (Nam duyệt 15/12, mọi tab kèo): THEO DÕI ĐANG THỬ – SHADOW, NHÃN BIẾN ĐỘNG GIÁ, LÝ DO ĐỔI TIER.

Chạy song song 15/12/2026–30/01/2027 (Nam 25/12 22:08): chỉ gắn nhãn, ghi hồ sơ/ghi chú ô C1 và báo; KHÔNG đổi tier, Ưu tiên, TOP, ngưỡng,
trọng số hay quy tắc (cổng C09.5 giữ nguyên). Mọi chữ Nam nhìn thấy đều có 'ĐANG THỬ'.

  • shadow(o)       – (a) kèo rớt khỏi A/B chỉ vì 1–2 bước hạ BIÊN → nhánh SHADOW (không vào A/B, không có R).
  • nhan_gia(o, tr) – (b) lượt chốt: giá/mốc đổi so với phân tích trước 'có lô-gíc' (kèm tin cấu trúc) hay 'nhiễu'.
  • ly_do_doi(o, tr)– (c) lý do đổi tier từ phân tích trước → chốt (tier cũ → mới, bước hạ/nâng, công thức, nhãn giá).
  • bao_cao(...)    – (d) tổng kết: Shadow thắng/thua, RR nếu vào 1R; kèo bị hạ nhưng vẫn về theo lý do; nhãn giá.

CLI (chỉ đọc hồ sơ, không ghi Sheet):
  python3 -B rules/thu_36.py 2026-12-15 2027-01-30 [--ra bao_cao_36.md]
"""
import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

DANG_THU = 'ĐANG THỬ'
TU, DEN = dt.date(2026, 12, 15), dt.date(2027, 1, 30)      # hạn thử (Nam 25/12 22:08, thay 28/12); 31/01 báo Nam kết quả
AB = ('A', 'B')
RR_TT = ('hc', 'tot', 'cor', 'h1', 'chc')                   # thẻ khóa A/B (mục 5 T3) → không xét Shadow
BIEN = ('28', '30(c)', '14(8b)', '20(d)', '14(8)')          # bước hạ biên: lối đá, xu hướng 5 trận, sân khách, phong độ ngắn
GAP_BIEN = 0.10                                             # lệch thị trường 8–10 điểm = lệch nhẹ (> 10 điểm là cứng)
EV_MIN = 0.02                                               # EV ước tính còn ≥ 2% mới là Shadow
SO_BIEN = 2                                                 # tối đa 2 bước hạ biên
GIA_DONG = 0.05                                             # giá cửa chọn đổi ≥ 0,05 hoặc mốc đổi ≥ ¼ = giá có động
TIN_CAU_TRUC = ('chấn thương', 'treo giò', 'vắng', 'nghi ngờ', 'trọng tài', 'đội hình chính thức', 'trụ cột', 'XI chính thức')
from rules import keo_mo_rong as MR
TT = {'hc': 'Chấp bàn', 'tot': 'Tài/Xỉu bàn', 'cor': 'Góc FT', 'h1': 'Góc H1', 'chc': 'Chấp góc FT', 'card': 'Thẻ', **MR.TEN}


def _steps(o):
    return [tuple(z) + (None,) * (3 - len(z)) for z in (o.get('steps') or ())]


def tier_cong_thuc(o):
    """Tier mục 8 trước mọi bước hạ (bước '8' đầu tiên 'tier X')."""
    for m, k, _ in _steps(o):
        if m == '8' and str(k).startswith('tier '):
            return str(k)[5:].strip()
    return None


def _gap(k):
    m = re.search(r'lệch thị trường ([\d.,]+) điểm', str(k))
    return float(m.group(1).replace(',', '.')) / 100 if m else None


def buoc_ha(o):
    """Các bước làm hạ tier (mục, nội dung, biên?) theo thứ tự chấm."""
    out = []
    for m, k, d in _steps(o):
        if d in (None, '') or m in ('34', '34h', '9', '31'):
            continue
        if m == '8' and 'lệch thị trường' in str(k):
            g = _gap(k)
            out.append((m, k, g is not None and g <= GAP_BIEN + 1e-9))
        elif m == '8':
            out.append((m, k, False))                        # mẫu < 8 trận, B chờ giá → không phải biên
        else:
            out.append((m, k, m in BIEN))
    t0 = o.get('tier_truoc_nguon')
    if t0 and t0 != o.get('t'):
        out.append(('0(l)', 'thiếu nguồn mục bắt buộc', False))
    return out


def _ngan(m, k):
    k = str(k).split(' → ')[0].split(' (≤')[0]
    return f"{m}: {k[:70]}"


def _so(x):
    return f'{x:g}'.replace('.', ',')


def cua(o):
    from rules.doi_tier import cua as _cua
    return _cua(o)


def shadow(o):
    """(a) SHADOW: kèo có giá, thị trường RR, tier công thức A/B nhưng tier cuối C+/C chỉ vì 1–2 bước hạ BIÊN, EV ≥ 2%,
    không bất thường (16), không thiếu nguồn, không giá đi ngược 14(1). Trả None nếu không xét; dict(ap=…)."""
    if o.get('mk') not in RR_TT or not o.get('odds') or o.get('t') not in ('C+', 'C') or o.get('abn'):
        return None
    goc = tier_cong_thuc(o)
    if goc not in AB:
        return None
    ha = buoc_ha(o)
    ev = o.get('ev')
    ap = 1 <= len(ha) <= SO_BIEN and all(b for _, _, b in ha) and ev is not None and ev >= EV_MIN - 1e-9
    ly = [_ngan(m, k) for m, k, _ in ha]
    rec = dict(ap=ap, goc=goc, t=o.get('t'), ly_do=ly, ev=ev)
    if ap:
        rec['txt'] = (f"👁 SHADOW ({DANG_THU} – mục 36): {TT.get(o['mk'], o['mk'])} {cua(o)} @{_so(o['odds'])} – công thức đạt "
                      f"{goc}, hạ còn {o['t']} chỉ vì {'; '.join(ly)} • EV {_so(round(ev * 100, 1))}% • không vào A/B, {'R đề xuất chỉ ghi trên Sheet' if o.get('rdx') else 'không có R'}, "
                      "Nam tự quyết vào tiền lẻ hay theo dõi")
    return rec


def nhan_gia(o, truoc):
    """(b) Lượt chốt: so giá/mốc cửa chọn với phân tích trước. 'ổn định' | 'có lô-gíc' | 'nhiễu' (chỉ ghi nhận)."""
    if not truoc or not o.get('chot') or o.get('mk') == 'card':
        return None
    l1, l2, o1, o2 = truoc.get('line'), o.get('line'), truoc.get('odds'), o.get('odds')
    if l1 is None or l2 is None or not o1 or not o2:
        return None
    cung_cua = truoc.get('side') == o.get('side')
    dong = (not cung_cua) or abs(l2 - l1) >= 0.25 - 1e-9 or abs(o2 - o1) >= GIA_DONG - 1e-9
    if not dong:
        return dict(nhan='ổn định', txt=f"giá ổn định ({_so(o1)} → {_so(o2)})")
    can = []
    for m, k, d in _steps(o):
        s = str(k)
        if (m == '27' and ('PHẢN BÁC' in s or 'ủng hộ' in s)) or (m in ('7', '4', '27(f)', '26(e)') and d) \
                or any(w in s for w in TIN_CAU_TRUC if m not in ('9', '31', '34', '34h')):
            can.append(m)
    can += ['tin' for n in (o.get('notes') or ()) if any(w in str(n) for w in TIN_CAU_TRUC[:5])][:1]
    if o.get('xi_chinh_thuc') and any(m == '27' for m in can):
        can.append('XI')
    mo = f"{truoc.get('cua') or ''} @{_so(o1)} → {cua(o)} @{_so(o2)}".strip()
    if can:
        return dict(nhan='có lô-gíc', can=sorted(set(can)), txt=f"giá động CÓ LÔ-GÍC (khớp tin/XI/trọng tài: {', '.join(sorted(set(can)))}) – {mo}")
    return dict(nhan='nhiễu', txt=f"giá động NHIỄU (không kèm tin cấu trúc; có thể là tiền lớn – chỉ ghi nhận) – {mo}")


def ly_do_doi(o, truoc):
    """(c) Lý do đổi tier phân tích trước → chốt (mọi đổi tier, kể cả C ↔ C+). None khi không đổi."""
    if not truoc or not truoc.get('t') or truoc.get('t') == o.get('t'):
        return None
    goc = tier_cong_thuc(o)
    phan = [_ngan(m, k) for m, k, _ in buoc_ha(o)]
    if goc and goc != truoc.get('t'):
        phan.insert(0, f"8: công thức lúc chốt {goc} (EV {(o.get('ev') or 0) * 100:+.1f}%)")
    if o.get('b44'):
        phan.insert(0, f"44: EV 6 tiêu chí lúc chốt {(o.get('ev') or 0) * 100:+.1f}%")
    g = o.get('nhan_gia') or nhan_gia(o, truoc)
    if g and g['nhan'] != 'ổn định':
        phan.append(g['txt'])
    if (truoc.get('side'), truoc.get('line')) != (o.get('side'), o.get('line')):
        phan.append(f"đổi cửa/mốc (trước: {truoc.get('cua')})")
    return f"{truoc['t']} → {o['t']}: " + ('; '.join(phan) if phan else 'giá/EV lúc chốt')


def dong_ghi_chu(o):
    """Các dòng ghi chú ô C1 (mục 9(g) – phần theo dõi ĐANG THỬ) cho một dòng hồ sơ."""
    ten = str(o.get('lab') or '').replace(' (Nhà)', '').replace(' (Khách)', '')
    out = []
    if (o.get('shadow') or {}).get('ap'):
        sh = o['shadow']
        out.append(f"• SHADOW {ten}: {TT.get(o['mk'], o['mk'])} {cua(o)} – công thức {sh['goc']} → {sh['t']} ({'; '.join(sh['ly_do'])})")
    if o.get('ly_do_doi_tier'):
        out.append(f"• Lý do đổi tier {ten} {TT.get(o['mk'], o['mk'])}: {o['ly_do_doi_tier']}")
    g = o.get('nhan_gia') or {}
    if g.get('nhan') in ('có lô-gíc', 'nhiễu') and not o.get('ly_do_doi_tier'):
        out.append(f"• Giá {ten} {TT.get(o['mk'], o['mk'])}: {g['txt']}")
    return out


TIEU_DE_C1 = f'Theo dõi {DANG_THU} (mục 36: Shadow, nhãn giá, lý do đổi tier – không đổi tier, không vào tiền mặc định)'


def gan(rows, truoc_cua=None):
    """Gắn shadow (mọi lượt) và nhãn giá + lý do đổi tier (lượt chốt, cần ảnh truoc_chot) vào hồ sơ dòng."""
    for o in rows:
        sh = shadow(o)
        if sh is not None:
            o['shadow'] = sh
        else:
            o.pop('shadow', None)
        tr = o.get('truoc_chot') if truoc_cua is None else truoc_cua(o)
        if o.get('chot') and tr:
            g = nhan_gia(o, tr)
            if g:
                o['nhan_gia'] = g
            ld = ly_do_doi(o, tr)
            if ld:
                o['ly_do_doi_tier'] = ld
            else:
                o.pop('ly_do_doi_tier', None)
    return rows


# ---- (d) Báo cáo cuối đợt ----
def _kq(thu_muc, ngay):
    p = Path(thu_muc) / f'ket_qua_{ngay:%d-%m}.json'
    if not p.exists():
        return {}
    return {(o['tab'], o['row']): o for o in json.loads(p.read_text(encoding='utf-8')).get('keo') or ()}


def bao_cao(tu=TU, den=DEN, thu_muc=ROOT / 'results'):
    from rules.doi_tier import rr_1r, dung_lai
    sh, ha, gia = [], [], {'có lô-gíc': [], 'nhiễu': [], 'ổn định': []}
    d = tu
    while d <= den:
        p = Path(thu_muc) / f'engine_{d:%d-%m}.json'
        rows = json.loads(p.read_text(encoding='utf-8')) if p.exists() else []
        kq = _kq(thu_muc, d)
        for o in rows:
            if o.get('shadow') is None and o.get('mk') in RR_TT:
                s = shadow(o)
                if s:
                    o['shadow'] = s
            res = (kq.get((o['tab'], o['row'])) or {}).get('res')
            if (o.get('shadow') or {}).get('ap'):
                sh.append(dict(ngay=d, o=o, res=res, rr=rr_1r(res, o.get('odds'))))
            g = (o.get('nhan_gia') or {}).get('nhan')
            if g in gia:
                gia[g].append(dict(ngay=d, o=o, res=res, rr=rr_1r(res, o.get('odds'))))
        ds, _ = dung_lai(d, thu_muc)
        for x in ds:
            if x['truoc']['t'] in AB and x['chot']['t'] not in AB:
                res = (kq.get((x['tab'], x['row'])) or {}).get('res')
                ch = next((o for o in rows if o['tab'] == x['tab'] and o['row'] == x['row']), {})
                ha.append(dict(ngay=d, x=x, res=res, rr=rr_1r(res, x.get('odds')),
                               ly=ch.get('ly_do_doi_tier') or x.get('ly_do')))
        d += dt.timedelta(days=1)

    def tong(v):
        xong = [z for z in v if z['rr'] is not None]
        return (f"{len(v)} kèo, đã chấm {len(xong)} ({sum(str(z['res']).startswith('Thắng') for z in xong)}T–"
                f"{sum(str(z['res']).startswith('Thua') for z in xong)}B), RR nếu vào 1R {sum(z['rr'] for z in xong):+.2f}")
    md = [f'## Theo dõi {DANG_THU} mục 36 • {tu:%d/%m}–{den:%d/%m/%Y} (chỉ ghi nhận, chưa áp)', '',
          f'- Shadow: {tong(sh)}']
    md += [f"  - {z['ngay']:%d/%m} {z['o']['tab']} {z['o']['lab']} {TT.get(z['o']['mk'])} {cua(z['o'])} @{_so(z['o']['odds'])} "
           f"({z['o']['shadow']['goc']} → {z['o']['t']}): {z['res'] or 'chưa chấm'}" for z in sh]
    md.append(f'- Bị hạ khỏi A/B lúc chốt: {tong(ha)}; vẫn về (thắng): '
              f"{sum(str(z['res']).startswith('Thắng') for z in ha)}")
    nhom = {}
    for z in ha:
        k = re.sub(r'^[A-C+]+ → [A-C+]+: ', '', str(z['ly'] or '—')).split(';')[0].split(':')[0]
        nhom.setdefault(k, []).append(z)
    md += [f"  - Lý do '{k}': {tong(v)}" for k, v in sorted(nhom.items())]
    for k, v in gia.items():
        md.append(f'- Nhãn giá lúc chốt {k}: {tong(v)}')
    md += ['', 'Đề xuất (CHỜ NAM DUYỆT, mục 0k(2)): chỉ lập khi đủ ≥ 10 kèo đã chấm mỗi nhóm; dưới mức đó tiếp tục theo dõi.']
    return '\n'.join(md)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('tu', nargs='?', default=str(TU)); ap.add_argument('den', nargs='?', default=str(DEN))
    ap.add_argument('--thu-muc-ket-qua', default=str(ROOT / 'results')); ap.add_argument('--ra')
    a = ap.parse_args()
    md = bao_cao(dt.date.fromisoformat(a.tu), dt.date.fromisoformat(a.den), a.thu_muc_ket_qua)
    if a.ra:
        Path(a.ra).write_text(md + '\n', encoding='utf-8')
    print(md)


if __name__ == '__main__':
    main()
