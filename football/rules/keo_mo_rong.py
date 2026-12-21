"""A1 MỤC 39 – KÈO MỞ RỘNG (Nam 21/12/2026, "/#", mọi tab, mọi trận): BTTS, góc tổng từng đội, chấp bàn H1, Tài/Xỉu bàn H1.
Kèo mới hoàn toàn theo mục 0(h): dùng nguyên phần chung của quy chuẩn (mẫu 15 trận, giá thật, công thức tier mục 8,
đủ số liệu 15, bất thường 16, xu hướng 14(8b), lịch 23, đội hình 27, H2H 31, Ưu tiên/TOP 9) + mô hình riêng dưới đây.
Hàm thuần, không gọi mạng, để engine/model/h2h/ket_qua/trình bày dùng chung một định nghĩa."""
import math

MA = ('btts', 'tgn', 'tgk', 'hc_h1', 'tot_h1')
TEN = {'btts': 'BTTS FT', 'tgn': 'Góc đội nhà FT', 'tgk': 'Góc đội khách FT',
       'hc_h1': 'Chấp bàn H1', 'tot_h1': 'Tài/Xỉu bàn H1'}
NHAN = {'btts': ('btts', 'btts ft', 'hai đội ghi bàn', 'hai đội cùng ghi bàn'),
        'tgn': ('góc đội nhà ft', 'góc đội nhà', 'tổng góc đội nhà'),
        'tgk': ('góc đội khách ft', 'góc đội khách', 'tổng góc đội khách'),
        'hc_h1': ('chấp bàn h1', 'chấp h1'), 'tot_h1': ('tài/xỉu bàn h1', 'tài xỉu bàn h1', 'tài/xỉu h1')}
CHAP = ('hc_h1',)                 # kèo chấp (dương = cửa đội nhà thắng); còn lại là kèo Tài/Xỉu trên một số đo
GOC = ('tgn', 'tgk')              # đo bằng số góc → mục 15 cần góc; mô hình như góc FT mục 8 (co 50% về mốc, 10/30/60)
H1 = ('hc_h1', 'tot_h1')          # đo bằng tỷ số hiệp 1 → mục 15 cần tỷ số H1 từng trận
TU_NGAY = 46377                   # số ngày Sheet của 21/12/2026 – áp từ trận ngày này
MOC_BTTS = 0.5                    # BTTS quy về Tài/Xỉu 0,5 trên biến 0/1 (Có = Tài)
TY_LE_H1 = 0.44                   # tỷ lệ bàn H1/FT mặc định khi mẫu < 8 trận có tỷ số H1
DON_VI = {'btts': '', 'tgn': 'góc', 'tgk': 'góc', 'hc_h1': '', 'tot_h1': 'bàn H1'}
# Pinnacle Arcadia (khuon/anti_may: mã keo_them) → mã bộ máy
TU_MAY = {'tt_goc_nha': 'tgn', 'tt_goc_khach': 'tgk', 'hc_h1': 'hc_h1', 'tot_h1': 'tot_h1', 'btts': 'btts'}


def la_mo_rong(mk):
    return mk in MA


def gia_tri(mk, q, nha):
    """Số đo của kèo trên một trận mẫu q (góc nhìn đội của mẫu); nha=True nếu q thuộc mẫu đội nhà HIỆN TẠI.
    Kèo chấp: hiệu số theo đội của mẫu. None = trận thiếu số liệu."""
    if mk == 'btts':
        return None if q.get('gf') is None else int(q['gf'] > 0 and q['ga'] > 0)
    if mk in H1:
        a, b = q.get('g1f'), q.get('g1a')
        if a is None or b is None:
            return None
        return a - b if mk == 'hc_h1' else a + b
    if mk in GOC:
        # góc của đội nhà hiện tại: mẫu nhà lấy góc được hưởng, mẫu khách lấy góc khách để đối thủ hưởng (và ngược lại)
        own = (mk == 'tgn') == nha
        return q.get('cf') if own else q.get('ca')
    raise KeyError(mk)


def ket_qua_mau(mk, line, side, q, nha):
    """Kết quả cửa side (0 = Tài/Có/đội nhà, 1 = Xỉu/Không/đội khách) trên trận mẫu q: dương thắng, âm thua."""
    v = gia_tri(mk, q, nha)
    if v is None:
        return None
    if mk in CHAP:
        m = v if nha else -v                    # hiệu số theo đội nhà hiện tại
        return (m + line) if side == 0 else (-m - line)
    return (v - line) if side == 0 else (line - v)


def trend5(mk, x, s, H, A):
    """Mục 14(8b) cho kèo mở rộng: thắng/thua của chính kèo ở 5 trận gần nhất mỗi đội."""
    vv = [ket_qua_mau(mk, x['line'], s['side'], q, True) for q in H[:5]]
    vv += [ket_qua_mau(mk, x['line'], s['side'], q, False) for q in A[:5]]
    vv = [z for z in vv if z is not None]
    return sum(z > 0 for z in vv), sum(z < 0 for z in vv)


def so_mau(mk, H, A):
    """Mục 15: số trận mỗi đội có đủ số đo riêng của kèo (góc với kèo góc đội, tỷ số H1 với kèo H1)."""
    return tuple(sum(gia_tri(mk, q, nha) is not None for q in R) for R, nha in ((H, True), (A, False)))


def ty_le_h1(H, A):
    """Tỷ lệ bàn H1/FT của hai mẫu (mục 39(b)); dưới 8 trận có tỷ số H1 → 0,44; kẹp 0,35–0,55."""
    rs = [q for q in H + A if q.get('g1f') is not None and q.get('g1a') is not None]
    ft = sum(q['gf'] + q['ga'] for q in rs)
    if len(rs) < 8 or ft <= 0:
        return TY_LE_H1
    return max(0.35, min(0.55, sum(q['g1f'] + q['g1a'] for q in rs) / ft))


def so_do_ket_qua(mk, ft, ht, cor):
    """Chấm sau trận (mục 13): số đo của kèo từ tỷ số FT, H1 và góc (nhà, khách)."""
    if mk == 'btts':
        return None if ft is None else int(ft[0] > 0 and ft[1] > 0)
    if mk == 'hc_h1':
        return None if ht is None else ht[0] - ht[1]
    if mk == 'tot_h1':
        return None if ht is None else ht[0] + ht[1]
    if mk == 'tgn':
        return None if cor is None else cor[0]
    if mk == 'tgk':
        return None if cor is None else cor[1]
    return None


def gia_tri_h2h(mk, a, b, h1, cor_nha):
    """Mục 31 cho kèo mở rộng; a,b = bàn 90' của đội nhà/khách HIỆN TẠI; h1 = (H1 nhà, H1 khách) hiện tại;
    cor_nha = (góc đội nhà hiện tại, góc đội khách hiện tại)."""
    if mk == 'btts':
        return int(a > 0 and b > 0)
    if mk in H1:
        if not h1:
            return None
        return h1[0] - h1[1] if mk == 'hc_h1' else h1[0] + h1[1]
    if mk in GOC:
        if not cor_nha:
            return None
        return cor_nha[0] if mk == 'tgn' else cor_nha[1]
    return None


def cua(mk, line, side, hn, an, lg):
    if mk == 'btts':
        return 'BTTS Có' if side == 0 else 'BTTS Không'
    if mk == 'hc_h1':
        l = line if side == 0 else -line
        t = hn if side == 0 else an
        return f"{t} {('+' if l > 0 else '') + lg(l) if l != 0 else '0'} H1"
    if mk == 'tot_h1':
        return f"{'Tài' if side == 0 else 'Xỉu'} {lg(line)} bàn H1"
    doi = hn if mk == 'tgn' else an
    return f"{'Tài' if side == 0 else 'Xỉu'} {lg(line)} góc {doi}"


def hai_cua(mk, hn, an):
    """Tên hai cửa ở cột thị trường (cửa 1 / cửa 2)."""
    if mk == 'btts':
        return 'Có', 'Không'
    if mk == 'hc_h1':
        return hn, an
    return 'Tài', 'Xỉu'


def ky_vong(mk, kv, lg, f2):
    if mk == 'btts':
        return f"xác suất BTTS mô hình {kv['btts'] * 100:.0f}%"
    if mk == 'hc_h1':
        return f"mô hình H1 {f2(kv['lh1'])}–{f2(kv['la1'])} bàn"
    if mk == 'tot_h1':
        return f"kỳ vọng {lg(round(kv['lh1'] + kv['la1'], 2))} bàn H1"
    return f"kỳ vọng {lg(round(kv[mk], 1))} góc"


def pmf_nhi_phan(p):
    return [1 - p, p]


def lay_gia_may(row):
    """Một dòng giá anti_may (keo_them) → (mốc, giá cửa 1, giá cửa 2) theo quy ước bộ máy."""
    try:
        return float(row['moc']), float(row['gia1']), float(row['gia2'])
    except (KeyError, TypeError, ValueError):
        return None


def hop_le(od):
    return (isinstance(od, (list, tuple)) and len(od) == 3 and all(isinstance(v, (int, float)) and math.isfinite(v) for v in od)
            and min(od[1:]) > 1)
