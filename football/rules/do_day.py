"""ĐỘ DÀY GIÁ (Liquidity) • CHẠY THỬ (Nam 01/01/2027 00:24 "Nếu có các phương pháp, mô hình lqan đến Liquidity … hiệu quả có thể áp dụng vào mô hình
hóng đá hiện tại thì có thể chạy thử"; mọi tab, trận từ 01/01/2027 giờ VN tới khi đủ 150 trận) – ĐANG THỬ, chỉ cảnh báo và đo.

KHÔNG đổi tier, R đề xuất, Ưu tiên, kèo, Sheet, A1, Quant B; không gửi app; không gọi mạng thêm: đọc lại bản giá 18 nhà mà rules/quant_b3.py đã lưu lúc chốt.
Luật khóa 01/01/2027, trước kèo đầu tiên:
  • Độ phân tán = độ lệch chuẩn, tính bằng điểm %, của khả năng ăn (đã bỏ tiền lời nhà cái) ở đúng loại kèo, đúng mốc, giữa các nhà còn đổi giá trong
    60 phút; cần từ 4 nhà. Các nhà càng lệch nhau thì kèo càng MỎNG, càng gần nhau thì càng DÀY.
  • Hai ngưỡng của từng loại kèo (NGUONG) chia ba phần bằng nhau trên 232 trận 24/11–27/12. Loại chưa đủ số cũ (BTTS, góc từng đội, kèo hiệp 1 bàn): chỉ hiện nhãn, không vào sổ.
  • Đẹp mà mỏng: kèo MỎNG đồng thời có nhãn NGHI BỊP hay NGHI NẶNG của rules/loai_keo.py (phong độ đẹp hơn giá từ 15 điểm). Đây là nhóm lỗ nhiều nhất trên
    142.882 trận cũ, chỉ đếm riêng.
  • Xét ĐÚNG MỘT LẦN ở 150 trận đầu tiên có kèo xếp được, 1R mỗi kèo ở giá máy chốt, mọi tier: chỉ đề xuất với Nam khi kèo mỏng kém kèo dày ở riêng 150 trận
    mới VÀ gộp với 232 trận cũ (results/do_day_nen.json) khoảng 95% của phần chênh nằm hẳn dưới 0. Không đạt thì báo Nam và dừng.
Căn cứ: BAI_HOC_THEO_DOI mục 34. Luật kiểm, mã, số liệu: /mnt/project-files/liquidity_01-01/.
Sổ: results/do_day.json (nối lúc chấm) → commit cùng hồ sơ ngày. Mọi lỗi ở đây không được làm hỏng lượt chốt hay lượt chấm.
CLI: python3 -B rules/do_day.py              (nối sổ, in tiến độ; đủ 150 trận thì in bảng và chữ BÁO NAM)
     python3 -B rules/do_day.py <YYYY-MM-DD> (in lại cảnh báo của ngày từ hồ sơ và bản giá đã lưu)
"""
import gzip
import json
import random
import statistics as st
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from rules import doi_tier as DT, loai_keo as LK, quant_b2 as QB2, quant_b3 as QB3      # noqa: E402
from rules.phong_do_thu import _RR                                       # noqa: E402

TU, DU_TRAN, IT_NHA = '2027-01-01', 150, 4
NGUONG = {'hc': (0.55, 0.81), 'tot': (0.65, 0.87), 'cor': (0.98, 1.33), 'chc': (0.62, 1.11), 'h1': (1.31, 1.57)}
# loại chưa đủ kèo máy cũ: chỉ hiện nhãn cho Nam đọc (Nam 01/01 00:58), KHÔNG vào sổ 150 trận; ngưỡng lấy ở mốc cân nhất của 232 trận cũ
NGUONG_PHU = {'btts': (0.87, 1.13), 'tgn': (1.43, 1.85), 'tgk': (1.58, 1.97), 'hc_h1': (0.6, 0.86), 'tot_h1': (0.77, 1.02)}
MOC = {**NGUONG, **NGUONG_PHU}
AB = ('A', 'B')
TEN = 'ĐỘ DÀY GIÁ (ĐANG THỬ, không đổi tier/R)'
TEN_SO = 'Độ dày giá (ĐANG THỬ)'
SO, NEN = ROOT / 'results' / 'do_day.json', ROOT / 'results' / 'do_day_nen.json'


def phan_tan(gia, mk, moc):
    """(độ phân tán theo điểm %, số nhà) ở đúng mốc. gia: {nhà: {loại: {mốc: [giá 1, giá 2]}}} đã bỏ nhà đứng im; dưới IT_NHA nhà thì None."""
    q = [100 * QB3._q(g) for b, v in gia.items() if b in QB3.TEN and (b, mk) not in QB3.BO and (g := v.get(mk, {}).get(str(float(moc)))) and max(g) < 15]
    return (st.pstdev(q), len(q)) if len(q) >= IT_NHA else None


def nhom(mk, d):
    a, b = MOC[mk]
    return 'day' if d <= a else 'mong' if d > b else 'vua'


def anh(o, kho=QB3.KHO):
    """Bản giá 18 nhà lúc chốt của một trận, đã bỏ nhà đứng im; chưa lấy được hay lấy sau giờ đá thì None. o: dòng chấp bàn mang qb3."""
    fid = (o.get('qb3') or {}).get('fid')
    f = Path(kho) / 'anh' / QB2.ngay_vn(o['kick']) / f'{fid}.json.gz'
    if not fid or not f.exists():
        return None
    x = json.loads(gzip.decompress(f.read_bytes()))
    if QB3.utc(x['luc']) >= QB3.utc(o['kick']):
        return None
    cu = QB3.dung_im(x['gia'], x['luc'])
    return {b: v for b, v in x['gia'].items() if b not in cu}


def soi(keo, kho=QB3.KHO, loai=NGUONG):
    """[(kèo, hồ sơ độ dày)] cho kèo có giá của các trận trong đợt thử; không sửa kèo."""
    bang, ra = {}, []
    for o in keo:
        if QB3.trong_dot(o) and QB2.ngay_vn(o['kick']) >= TU and (g := anh(o, kho)):
            bang[o['mid']] = g
    for o in keo:
        if o.get('mid') in bang and o.get('mk') in loai and o.get('odds') and o.get('side') in (0, 1) and o.get('line') is not None:
            if d := phan_tan(bang[o['mid']], o['mk'], o['line']):
                ra.append((o, dict(d=round(d[0], 2), nha=d[1], nhom=nhom(o['mk'], d[0]), dep=(o.get('loai_keo') or {}).get('nhan') in ('bip', 'nang'))))
    return ra


CHU = {'day': ('🟢 DÀY', 'các nhà ra giá gần như nhau, giá đáng tin. Không có cảnh báo, vào theo tier và R như thường (dày không có nghĩa là chắc thắng)'),
       'vua': ('🟡 VỪA', 'các nhà lệch nhau ở mức bình thường. Vào theo tier và R như thường'),
       'mong': ('🟠 MỎNG', 'các nhà chưa thống nhất giá, loại này lỗ nhiều hơn trên trận cũ. Xem lại kèo, đừng tăng tiền, có vào thì lấy nhà trả cao nhất'),
       'dep': ('🔴 ĐẸP MÀ MỎNG', 'phong độ đẹp hơn giá nhiều mà các nhà chưa thống nhất giá, đúng kiểu odds đẹp dễ chết. Nên bỏ qua hoặc vào nhẹ'),
       None: ('⚪ CHƯA ĐO ĐƯỢC', 'không đủ giá các nhà ở kèo này. Đừng coi là an toàn, cũng không phải kèo xấu')}


def tin(keo, kho=QB3.KHO):
    """Một dòng cho MỖI kèo tier B trở lên, chép ngay dưới kèo: nhãn, con số, nghĩa là gì và nên làm gì (Nam 01/01/2027 00:58 "phải giải thích rõ ra để … biết kèo đó ổn không")."""
    ra = []
    try:
        do = {id(o): r for o, r in soi(keo, kho, MOC)}
        for o in keo:
            if o.get('t') not in AB or not o.get('odds') or not o.get('kick') or QB2.ngay_vn(o['kick']) < TU:
                continue
            r = do.get(id(o))
            nhan, nghia = CHU['dep' if r and r['nhom'] == 'mong' and r['dep'] else r and r['nhom']]
            if o.get('mk') not in NGUONG:
                nghia = nghia.replace(', loại này lỗ nhiều hơn trên trận cũ', '')
            so = f" ({r['nha']} nhà lệch nhau {LK._so(r['d'])} điểm; loại kèo này tới {LK._so(MOC[o['mk']][0])} là dày, trên {LK._so(MOC[o['mk']][1])} là mỏng{'' if o['mk'] in NGUONG else ', chưa kiểm lãi lỗ ở loại này'})" if r else ''
            ra.append(f"{TEN} {o['tab']}{o['row']} {o['time']} {o['lab'][:38]} {DT.cua(o)} • tier {o['t']}: {nhan}{so}: {nghia}.")
    except Exception as exc:
        print(f'Độ dày giá: chưa soi được – {type(exc).__name__}', file=sys.stderr)
    return ra


# ---------- sổ ----------
def doc_so():
    return json.loads(SO.read_text(encoding='utf-8')) if SO.exists() else {}


def noi(so, dong, kho=QB3.KHO):
    """Nối kèo đã chấm; kèo đã có thì khóa. Sổ: {trận: {tab, lab, kick, keo: [...]}}."""
    for o, r in soi(dong, kho):
        if o.get('res') not in _RR or o['odds'] <= 1:
            continue
        x = so.setdefault(o['mid'], dict(tab=o['tab'], lab=o['lab'], kick=o['kick'], keo=[]))
        if not any(k['mk'] == o['mk'] for k in x['keo']):
            x['keo'].append(dict(mk=o['mk'], line=o['line'], side=o['side'], odds=o['odds'], t=o['t'], kq=o['res'], rr=round(_RR[o['res']](o['odds']), 4), **r))
    return so


def nap(thu_muc=None):
    so, dong = doc_so(), []
    cu = json.dumps(so, sort_keys=True)
    for f in sorted(Path(thu_muc or ROOT / 'results').glob('ket_qua_*.json')):
        q = json.loads(f.read_text(encoding='utf-8'))
        if isinstance(q, dict) and str(q.get('ngay')) >= TU:
            dong += q.get('keo') or []
    noi(so, dong)
    if json.dumps(so, sort_keys=True) != cu:
        SO.write_text(json.dumps(so, ensure_ascii=False, indent=1), encoding='utf-8')
    return so


def _chenh(tran, lan=4000):
    """tran: [(số kèo mỏng, tổng RR mỏng, số kèo dày, tổng RR dày)] mỗi trận một dòng → (chênh mỗi kèo mỏng − dày, 2,5%, 97,5%), lấy mẫu lại theo trận."""
    f = lambda v: (sum(x[1] for x in v) / n - sum(x[3] for x in v) / m) if (n := sum(x[0] for x in v)) and (m := sum(x[2] for x in v)) else None
    if f(tran) is None:
        return None
    r = random.Random(2027)
    ds = sorted(x for _ in range(lan) if (x := f(r.choices(tran, k=len(tran)))) is not None)
    return f(tran), ds[int(.025 * len(ds))], ds[int(.975 * len(ds))]


def _tran(keo):
    m, d = ([k['rr'] for k in keo if k['nhom'] == n] for n in ('mong', 'day'))
    return len(m), sum(m), len(d), sum(d)


def tien_do(so):
    ds = sorted((v for v in so.values() if v['keo']), key=lambda v: (v['kick'], v['lab']))[:DU_TRAN]
    if len(ds) < DU_TRAN:
        dem = {n: sum(k['nhom'] == n for v in ds for k in v['keo']) for n in ('day', 'vua', 'mong')}
        return f"{TEN_SO}: {len(ds)}/{DU_TRAN} trận đã chấm, {dem['day']} kèo dày, {dem['vua']} vừa, {dem['mong']} mỏng."
    ra = [f'ĐỦ {DU_TRAN} TRẬN ĐỘ DÀY GIÁ, BÁO NAM (1R mỗi kèo, giá máy chốt):', '| Nhóm | Tier B trở lên | Mọi tier |', '|---|---|---|']
    o_ = lambda v: f"{len(v)} kèo, {LK._so(sum(v), 1)}R" + (f" ({LK._so(100 * sum(v) / len(v), 1)}% mỗi kèo)" if v else '')
    for ten, loc in (('Dày', lambda k: k['nhom'] == 'day'), ('Vừa', lambda k: k['nhom'] == 'vua'), ('Mỏng', lambda k: k['nhom'] == 'mong'),
                     ('Mỏng mà phong độ đẹp hơn giá', lambda k: k['nhom'] == 'mong' and k['dep'])):
        v = [k for x in ds for k in x['keo'] if loc(k)]
        ra.append(f"| {ten} | {o_([k['rr'] for k in v if k['t'] in AB])} | {o_([k['rr'] for k in v])} |")
    moi = [_tran(v['keo']) for v in ds]
    a, b = _chenh(moi), _chenh(moi + [tuple(x) for x in json.loads(NEN.read_text(encoding='utf-8'))['tran']])
    for ten, x in (('Riêng 150 trận mới', a), ('Gộp 232 trận cũ', b)):
        ra.append(f"{ten}: mỏng trừ dày {LK._so(x[0], 3)}R mỗi kèo (95% {LK._so(x[1], 3)} … {LK._so(x[2], 3)})." if x else f'{ten}: chưa đủ hai nhóm để so.')
    ra.append('ĐẠT: trình Nam cách dùng.' if a and b and a[0] < 0 and b[2] < 0 else 'KHÔNG ĐẠT: báo Nam và dừng phần này.')
    return '\n'.join(ra)


if __name__ == '__main__':
    if sys.argv[1:]:
        hs = json.loads((ROOT / 'results' / f'engine_{sys.argv[1][8:]}-{sys.argv[1][5:7]}.json').read_text(encoding='utf-8'))
        print(*(tin(hs) or ['Không có kèo nào từ tier B trở lên.']), sep='\n')
    else:
        print(tien_do(nap()))
