"""A1 mục 33 – Gói dữ liệu Antigravity (Anti) theo khuôn 'anti-1'.

Anti chỉ thu thập; bộ máy dùng gói như sau (mục 33(d)):
- giá chấp/tài xỉu bàn Pinnacle → bản giá Pinnacle có thời điểm (khuon/gia/<ngày>/pinnacle_<odds>.json, khuôn Odds API);
  giá người dùng vẫn đứng trước trong chuỗi giá nên giá Nam gửi luôn là giá duy nhất;
- mọi giá của gói → khuon/gia/<ngày>/anti_tham_chieu.json; gia_chinh() lấy giá phân tích cho góc FT, góc H1, thẻ, chấp góc
  (và chấp/tài xỉu bàn khi không có Pinnacle) khi người dùng chưa gửi (Nam 11/12: Nam chỉ gửi khi Anti không tìm được);
- lực lượng, XI dự kiến/chính thức, mục tiêu → bản tin đã đối chiếu (khuôn KHUON_LUC_LUONG) khuon/anti_goi/<ngày>/luc_luong.json.

CLI:
  python3 khuon/anti.py kiem <gói.json> [...]     # cổng C33 cho Anti: ĐẠT 0 lỗi mới được chuyển
  python3 khuon/anti.py nap <YYYY-MM-DD>          # kiểm mọi gói của ngày rồi chuyển vào bộ máy (chay.py/chot.py tự gọi)
  python3 khuon/anti.py tom-tat <YYYY-MM-DD>      # bảng ngắn cho Codex: gói, trận, giá, XI, mục thiếu
  python  khuon/anti.py day <gói.json> [...]      # (máy Nam/Antigravity) kiểm C33 rồi commit + đẩy lên nhánh anti/du-lieu
  python3 khuon/anti.py lay                       # lấy gói từ thư mục chung Project /mnt/project-files/anti_goi (+ nhánh anti/du-lieu)
  python3 khuon/anti.py chay <GIAI> <YYYY-MM-DD> <truoc|t20> [--tran 'Đội nhà,...'] [--phut 25]
                                                  # (cloud, cách chính từ 11/12) gọi Antigravity CLI `agy` không giao diện,
                                                  # chờ gói, kiểm C33; chưa đạt → đưa lỗi cho Anti sửa (tối đa 2 vòng);
                                                  # ĐẠT → chép sang thư mục chung cho mọi luồng
Khuôn đầy đủ: khuon/anti_mau/KHUON.md; mẫu: khuon/anti_mau/truoc_mau.json, khuon/anti_mau/t20_mau.json.
"""
import datetime as dt
import json
import math
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from khuon.giai import GIAI  # noqa: E402
from khuon.dinh_danh import doi_key  # noqa: E402

KHUON = 'anti-1'
GIAI_DOAN = ('truoc', 't20')
THI_TRUONG = ('hc', 'tot', 'cor', 'h1', 'card', 'chc')
TEN_TT = {'hc': 'Chấp bàn FT', 'tot': 'Tài/Xỉu bàn FT', 'cor': 'Tài/Xỉu góc FT', 'h1': 'Tài/Xỉu góc H1',
          'card': 'Tài/Xỉu thẻ FT', 'chc': 'Chấp góc FT'}
HANG_DUOI = re.compile(r'(^|\s)(2|3)\.\s*(bundesliga|liga)|2\. bundesliga|championship|league one|league two|segunda|hypermotion|'
                       r'laliga ?2|\bj2\b|\bj3\b|serie b|ligue 2|eerste divisie|liga portugal 2|cúp|pokal|fa cup|copa del rey|'
                       r'carabao|efl cup|emperor|levain|coupe de france|coppa italia|conference league', re.I)
NHOM_GIAI = ('VĐQG', 'C1', 'EL', 'ACL')          # mục 1: không cúp quốc nội, giao hữu, Conference League
TRANG_THAI_XI = ('chinh_thuc', 'du_kien', 'chua_cong_bo')
TRANG_THAI_CT = ('out', 'unknown', 'in')         # vắng / nghi ngờ / sẵn sàng
LOAI_CT = ('injury', 'suspension', 'doubt', 'available', 'illness', 'other')
T20_SOM_PHUT = 35                                 # mục 33(c): gói t20 chụp trong 35 phút trước giờ đá
VN = dt.timezone(dt.timedelta(hours=7))
THU_MUC = ROOT / 'khuon' / 'anti_goi'


class LoiGoi(ValueError):
    pass


def _tg(value):
    """Thời điểm ISO có múi giờ → datetime; sai → None."""
    if not isinstance(value, str):
        return None
    try:
        t = dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
    except ValueError:
        return None
    return t if t.tzinfo else None


def _so(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _cap(v):
    return isinstance(v, list) and len(v) == 2 and all(_so(x) for x in v)


def _goc(path):
    """'phong_do.nha[3].xg' → 'phong_do.nha.xg' (mục thiếu ghi theo đường không chỉ số)."""
    return re.sub(r'\[\d+\]', '', path)


class _Kiem:
    def __init__(self, ten):
        self.ten, self.loi = ten, []

    def them(self, ma, tran, truong, ly_do):
        self.loi.append(f'{ma} {self.ten} • {tran} • {truong}: {ly_do}')


def _thieu_set(m):
    out = set()
    for x in m.get('thieu') or []:
        if isinstance(x, dict) and isinstance(x.get('muc'), str) and isinstance(x.get('ly_do'), str) and x['ly_do'].strip():
            out.add(_goc(x['muc'].strip()))
    return out


def _co_ly_do(thieu, path):
    p = _goc(path)
    return any(p == t or p.startswith(t + '.') for t in thieu)


def kiem_goi(doc, ten='gói'):
    """Cổng C33: trả danh sách lỗi (rỗng = ĐẠT)."""
    K = _Kiem(ten)
    if not isinstance(doc, dict):
        K.them('C33.0', '-', 'tệp', 'không phải đối tượng JSON')
        return K.loi
    if doc.get('khuon') != KHUON:
        K.them('C33.0', '-', 'khuon', f"phải là '{KHUON}'")
    gd, ma = doc.get('giai_doan'), doc.get('giai')
    if gd not in GIAI_DOAN:
        K.them('C33.0', '-', 'giai_doan', f'phải là một trong {GIAI_DOAN}')
    if ma not in GIAI:
        K.them('C33.0', '-', 'giai', f'mã giải phải thuộc {sorted(GIAI)}')
    try:
        ngay = dt.date.fromisoformat(doc.get('ngay') or '')
    except (TypeError, ValueError):
        ngay = None
        K.them('C33.0', '-', 'ngay', 'cần YYYY-MM-DD (ngày giờ VN của giờ đá)')
    thu = _tg(doc.get('thu_luc'))
    if not thu:
        K.them('C33.0', '-', 'thu_luc', 'cần thời điểm ISO có múi giờ, vd 2026-12-09T14:30:48+07:00')
    tran = doc.get('tran')
    if not isinstance(tran, list) or not tran:
        K.them('C33.0', '-', 'tran', 'cần danh sách trận (ít nhất 1)')
        return K.loi
    tt = [m for m in GIAI[ma]['tt'] if m in THI_TRUONG] if ma in GIAI else list(THI_TRUONG)   # mục 39: kèo mở rộng nằm ở keo_them, kiểm riêng C39.2
    bo = set(doc.get('bo_thi_truong') or [])          # vd EL 11/12 Nam bỏ kèo thẻ
    if not bo <= set(THI_TRUONG):
        K.them('C33.0', '-', 'bo_thi_truong', f'chỉ gồm mã {THI_TRUONG}')
    tt = [m for m in tt if m not in bo]
    seen = set()
    for i, m in enumerate(tran):
        if not isinstance(m, dict):
            K.them('C33.1', f'trận {i + 1}', '-', 'không phải đối tượng')
            continue
        nha, khach = m.get('nha'), m.get('khach')
        nhan = f'{nha} – {khach}'
        thieu = _thieu_set(m)
        for x in m.get('thieu') or []:
            if not (isinstance(x, dict) and x.get('muc') and isinstance(x.get('ly_do'), str) and x['ly_do'].strip()):
                K.them('C33.1', nhan, 'thieu', "mỗi mục thiếu cần {'muc': đường trường, 'ly_do': lý do}")
        if not (isinstance(nha, str) and nha.strip() and isinstance(khach, str) and khach.strip()):
            K.them('C33.1', nhan, 'nha/khach', 'thiếu tên đội')
            continue
        key = (doi_key(nha), doi_key(khach))
        if key in seen:
            K.them('C33.1', nhan, '-', 'trận lặp trong gói')
        seen.add(key)
        gio = _tg(m.get('gio_da'))
        if not gio:
            K.them('C33.1', nhan, 'gio_da', 'cần giờ đá ISO có múi giờ (+07:00)')
        else:
            if ngay and gio.astimezone(VN).date() != ngay:
                K.them('C33.1', nhan, 'gio_da', f'ngày VN của giờ đá ≠ ngay {ngay}')
            if thu and thu >= gio:
                K.them('C33.2', nhan, 'thu_luc', 'thu sau giờ đá – không dùng cho phân tích trước trận')
            if thu and gd == 't20' and (gio - thu).total_seconds() > T20_SOM_PHUT * 60:
                K.them('C33.2', nhan, 'thu_luc', f'gói t20 phải chụp trong {T20_SOM_PHUT} phút trước giờ đá')
        for f in ('vong', 'san'):
            if not (isinstance(m.get(f), str) and m[f].strip()) and not _co_ly_do(thieu, f):
                K.them('C33.1', nhan, f, 'thiếu (hoặc ghi lý do ở thieu)')
        _kiem_elo(K, m, nhan, thieu)
        _kiem_trong_tai(K, m, nhan, thieu)
        _kiem_bxh_lich(K, m, nhan, thieu)
        _kiem_doi_hinh(K, m, nhan, thieu, gd)
        _kiem_luc_luong(K, m, nhan, thieu)
        _kiem_khung_luc_luong(K, m, nhan, ma)
        _kiem_gia(K, m, nhan, thieu, tt, gio, gd)
        _kiem_pinnacle_mo(K, m, nhan, tt)
        if gd == 'truoc':
            _kiem_phong_do(K, m, nhan, thieu, gio)
            _kiem_doi_dau(K, m, nhan, thieu, gio)
            _kiem_tong_hop(K, m, nhan, thieu)
        else:
            _kiem_t20(K, m, nhan, thieu, tt)
    return K.loi


def _kiem_pinnacle_mo(K, m, nhan, tt):
    """C33.11 (mục 33(f)): Pinnacle đang mở kèo (pinnacle_mo do máy chụp từ Arcadia, gồm trận con Corners/Bookings)
    mà gói thiếu mốc chính Pinnacle → chặn; không được ghi 'thiếu giá' cho kèo Pinnacle đang mở."""
    mo = m.get('pinnacle_mo')
    if mo is None:
        return
    if not isinstance(mo, list):
        K.them('C33.11', nhan, 'pinnacle_mo', 'danh sách mã thị trường Pinnacle đang mở (máy ghi)')
        return
    for mk in tt:
        if mk in mo and not any(isinstance(g, dict) and g.get('tt') == mk and g.get('loai_moc') == 'chinh'
                                and 'pinnacle' in str(g.get('nha_cai', '')).lower() for g in m.get('gia') or []):
            K.them('C33.11', nhan, f'gia.{mk}', f'Pinnacle đang mở {TEN_TT[mk]} mà gói thiếu mốc chính Pinnacle '
                                                 '(lấy trận con Corners/Bookings qua leagues/<id>/markets/straight)')
    from khuon.anti_may import THEM
    for j, g in enumerate(m.get('keo_them') or []):
        if not isinstance(g, dict) or g.get('tt') not in THEM:
            K.them('C33.11', nhan, f'keo_them[{j}].tt', f'mã kèo thêm phải thuộc {THEM}')
        elif _kiem_mot_gia(K, nhan, f'keo_them[{j}]', g) and g.get('loai_moc') not in ('chinh', 'phu'):
            K.them('C33.11', nhan, f'keo_them[{j}].loai_moc', "'chinh' hoặc 'phu'")


def _kiem_tong_hop(K, m, nhan, thieu):
    """C33.12 (mục 33(f)): bảng tổng hợp phong độ (mẫu mục 1 / chỉ VĐQG / cùng sân) + đối đầu (toàn bộ, 5 năm) và
    BXH sân nhà/sân khách – máy tính từ chính các dòng của gói, phải khớp."""
    from khuon.anti_may import tong_hop
    th = m.get('tong_hop')
    if not isinstance(th, dict):
        K.them('C33.12', nhan, 'tong_hop', 'thiếu bảng tổng hợp (máy tính: anti_may.tong_hop)')
    elif json.dumps(th, sort_keys=True) != json.dumps(tong_hop(m), sort_keys=True):
        K.them('C33.12', nhan, 'tong_hop', 'không khớp số tính lại từ phong_do/doi_dau – không sửa tay, để máy tính')
    for b in ('nha', 'khach'):
        x = (m.get('bxh') or {}).get(b)
        if not (isinstance(x, dict) and isinstance(x.get('san'), str) and x['san'].strip()) and not _co_ly_do(thieu, f'bxh.{b}.san'):
            K.them('C33.12', nhan, f'bxh.{b}.san', 'thiếu BXH sân nhà (đội nhà) / sân khách (đội khách)')


def _kiem_elo(K, m, nhan, thieu):
    e = m.get('elo')
    for b in ('nha', 'khach'):
        if not (isinstance(e, dict) and _so(e.get(b))) and not _co_ly_do(thieu, f'elo.{b}'):
            K.them('C33.1', nhan, f'elo.{b}', 'thiếu Elo (mục 25)')


def _kiem_trong_tai(K, m, nhan, thieu):
    r = m.get('trong_tai')
    if not isinstance(r, dict):
        if not _co_ly_do(thieu, 'trong_tai'):
            K.them('C33.3', nhan, 'trong_tai', 'thiếu khối trọng tài (mục 4)')
        return
    if not (isinstance(r.get('ten'), str) and r['ten'].strip()):
        if not (isinstance(r.get('ly_do_chua_cong_bo'), str) and r['ly_do_chua_cong_bo'].strip()):
            K.them('C33.3', nhan, 'trong_tai.ten', "chưa có tên thì ghi 'ly_do_chua_cong_bo'")
        return
    mau = r.get('mau_12_thang')
    for f in ('tran', 'vang_tb', 'tb_giai', 'do', 'pen', 'loi_tb'):
        if not (isinstance(mau, dict) and _so(mau.get(f))) and not _co_ly_do(thieu, f'trong_tai.mau_12_thang.{f}'):
            K.them('C33.3', nhan, f'trong_tai.mau_12_thang.{f}', 'thiếu số mẫu 12 tháng (mục 4)')
    for f in ('quoc_tich', 'to_var'):
        if not (isinstance(r.get(f), str) and r[f].strip()) and not _co_ly_do(thieu, f'trong_tai.{f}'):
            K.them('C33.3', nhan, f'trong_tai.{f}', 'thiếu (hoặc ghi lý do ở thieu)')
    mg = r.get('mau_theo_giai')
    if mg is None and not _co_ly_do(thieu, 'trong_tai.mau_theo_giai'):
        K.them('C33.3', nhan, 'trong_tai.mau_theo_giai', 'thiếu mẫu cùng giải mùa này (hoặc ghi lý do)')
    for j, x in enumerate(mg or []):
        if not (isinstance(x, dict) and isinstance(x.get('pham_vi'), str) and _so(x.get('tran')) and _so(x.get('vang_tb'))):
            K.them('C33.3', nhan, f'trong_tai.mau_theo_giai[{j}]', "cần 'pham_vi', 'tran', 'vang_tb'")


def _kiem_bxh_lich(K, m, nhan, thieu):
    for b in ('nha', 'khach'):
        x = (m.get('bxh') or {}).get(b)
        for f in ('giai_dang_da', 'vdqg', 'muc_tieu'):
            if not (isinstance(x, dict) and isinstance(x.get(f), str) and x[f].strip()) and not _co_ly_do(thieu, f'bxh.{b}.{f}'):
                K.them('C33.4', nhan, f'bxh.{b}.{f}', 'thiếu BXH/mục tiêu (mục 23)')
        lc = (m.get('lich') or {}).get(b)
        if not isinstance(lc, dict):
            if not _co_ly_do(thieu, f'lich.{b}'):
                K.them('C33.4', nhan, f'lich.{b}', 'thiếu lịch/nghỉ (mục 23)')
            continue
        tr = lc.get('tran_truoc')
        if not (isinstance(tr, dict) and _tg(tr.get('thoi_gian')) and tr.get('doi_thu') and tr.get('giai') and tr.get('ty_so')) \
                and not _co_ly_do(thieu, f'lich.{b}.tran_truoc'):
            K.them('C33.4', nhan, f'lich.{b}.tran_truoc', "cần 'thoi_gian' ISO, 'doi_thu', 'giai', 'ty_so'")
        if not _so(lc.get('ngay_nghi')) and not _co_ly_do(thieu, f'lich.{b}.ngay_nghi'):
            K.them('C33.4', nhan, f'lich.{b}.ngay_nghi', 'thiếu số ngày nghỉ')
        tk = lc.get('tran_ke')
        if not (isinstance(tk, dict) and _tg(tk.get('thoi_gian')) and tk.get('doi_thu') and tk.get('giai')) \
                and not _co_ly_do(thieu, f'lich.{b}.tran_ke'):
            K.them('C33.4', nhan, f'lich.{b}.tran_ke', "cần 'thoi_gian' ISO, 'doi_thu', 'giai'")


def _kiem_ten_list(K, nhan, path, xs, n=None):
    if not (isinstance(xs, list) and all(isinstance(x, str) and x.strip() for x in xs)):
        K.them('C33.5', nhan, path, 'cần danh sách tên cầu thủ')
        return False
    if n and len({doi_key(x) for x in xs}) != n:
        K.them('C33.5', nhan, path, f'cần đủ {n} cầu thủ khác nhau (đang {len(xs)})')
        return False
    return True


def _kiem_doi_hinh(K, m, nhan, thieu, gd):
    d = m.get('doi_hinh')
    if not isinstance(d, dict):
        K.them('C33.5', nhan, 'doi_hinh', 'thiếu khối đội hình (mục 27)')
        return
    st = d.get('trang_thai')
    if st not in TRANG_THAI_XI:
        K.them('C33.5', nhan, 'doi_hinh.trang_thai', f'phải thuộc {TRANG_THAI_XI}')
    if gd == 't20' and st != 'chinh_thuc' and not _co_ly_do(thieu, 'doi_hinh.trang_thai'):
        K.them('C33.5', nhan, 'doi_hinh.trang_thai', 'lượt T−20 cần XI chính thức (hoặc lý do ở thieu)')
    if st != 'chinh_thuc' and not (isinstance(d.get('du_kien_cong_bo'), str) and d['du_kien_cong_bo'].strip()) \
            and not _co_ly_do(thieu, 'doi_hinh.du_kien_cong_bo'):
        K.them('C33.5', nhan, 'doi_hinh.du_kien_cong_bo', 'chưa chính thức thì ghi giờ dự kiến công bố')
    for b in ('nha', 'khach'):
        x = d.get(b)
        if not isinstance(x, dict):
            K.them('C33.5', nhan, f'doi_hinh.{b}', 'thiếu')
            continue
        if not (isinstance(x.get('so_do'), str) and re.fullmatch(r'\d(-\d){2,4}', x['so_do'])) \
                and not _co_ly_do(thieu, f'doi_hinh.{b}.so_do'):
            K.them('C33.5', nhan, f'doi_hinh.{b}.so_do', "sơ đồ dạng '4-2-3-1'")
        if st == 'chinh_thuc':
            _kiem_ten_list(K, nhan, f'doi_hinh.{b}.xi', x.get('xi'), 11)
            if x.get('du_bi') is not None:
                _kiem_ten_list(K, nhan, f'doi_hinh.{b}.du_bi', x.get('du_bi'))
        else:
            nd = x.get('nguon_du_kien')
            if not (isinstance(nd, list) and nd) and not _co_ly_do(thieu, f'doi_hinh.{b}.nguon_du_kien'):
                K.them('C33.5', nhan, f'doi_hinh.{b}.nguon_du_kien', 'cần ít nhất 1 XI dự kiến (mục 27)')
            for j, p in enumerate(nd or []):
                if not isinstance(p, dict):
                    K.them('C33.5', nhan, f'doi_hinh.{b}.nguon_du_kien[{j}]', 'không phải đối tượng')
                    continue
                _kiem_ten_list(K, nhan, f'doi_hinh.{b}.nguon_du_kien[{j}].xi', p.get('xi'), 11)
                if not isinstance(p.get('khac_biet'), str):
                    K.them('C33.5', nhan, f'doi_hinh.{b}.nguon_du_kien[{j}].khac_biet',
                           "ghi điểm khác các nguồn khác ('' nếu không có)")
        if x.get('trieu_tap') is not None:
            _kiem_ten_list(K, nhan, f'doi_hinh.{b}.trieu_tap', x.get('trieu_tap'))


def _kiem_luc_luong(K, m, nhan, thieu):
    ll = m.get('luc_luong')
    for b in ('nha', 'khach'):
        xs = (ll or {}).get(b) if isinstance(ll, dict) else None
        if not isinstance(xs, list):
            if not _co_ly_do(thieu, f'luc_luong.{b}'):
                K.them('C33.6', nhan, f'luc_luong.{b}', 'cần danh sách (rỗng nếu đủ quân) (mục 7)')
            continue
        for j, p in enumerate(xs):
            path = f'luc_luong.{b}[{j}]'
            if not (isinstance(p, dict) and isinstance(p.get('ten'), str) and p['ten'].strip()):
                K.them('C33.6', nhan, path, "cần 'ten'")
                continue
            if p.get('trang_thai') not in TRANG_THAI_CT:
                K.them('C33.6', nhan, path + '.trang_thai', f"{p['ten']}: phải thuộc {TRANG_THAI_CT}")
            if p.get('loai') not in LOAI_CT:
                K.them('C33.6', nhan, path + '.loai', f"{p['ten']}: phải thuộc {LOAI_CT}")
            if not (isinstance(p.get('ly_do'), str) and p['ly_do'].strip()):
                K.them('C33.6', nhan, path + '.ly_do', f"{p['ten']}: ghi lý do (chấn thương gì / án gì)")
            if p.get('loai') == 'suspension' and not (isinstance(p.get('ap_dung_giai'), str) and p['ap_dung_giai'].strip()):
                K.them('C33.6', nhan, path + '.ap_dung_giai', f"{p['ten']}: án treo giò áp ở giải nào (mục 7)")


NHOM_LL = ('injury', 'suspension', 'doubt')   # A1 mục 33(g): khung lực lượng = đã kiểm đủ 3 nhóm mục 7
GIAI_KHUNG_LL = ('J1',)                       # giải FotMob không có danh sách vắng → khung lực lượng bắt buộc


def _kiem_khung_luc_luong(K, m, nhan, ma):
    """C33.13 (Nam 12/12, mục 33(g)): mỗi đội có 'luc_luong_kiem' = {nhom: đủ 3 nhóm, nguon: ≥ 2 trang + ngày tin, thu_luc}.
    Chỉ áp GIAI_KHUNG_LL (J1), bắt buộc, không miễn bằng 'thieu'."""
    if ma not in GIAI_KHUNG_LL:   # Nam 12/12: chỉ sửa tab J1, các tab khác giữ nguyên
        return
    kk = m.get('luc_luong_kiem')
    for b in ('nha', 'khach'):
        x = (kk or {}).get(b) if isinstance(kk, dict) else None
        path = f'luc_luong_kiem.{b}'
        if not isinstance(x, dict):
            K.them('C33.13', nhan, path, "cần khung lực lượng: {'nhom': ['injury','suspension','doubt'], 'nguon': [...], 'thu_luc'} – rà toàn bộ trang lực lượng (mục 33(g))")
            continue
        thieu_nhom = [n for n in NHOM_LL if n not in (x.get('nhom') or [])]
        if thieu_nhom:
            K.them('C33.13', nhan, path + '.nhom', f'chưa kiểm nhóm {thieu_nhom} – rà tiếp đến khi xác nhận đủ chấn thương, treo giò, nghi ngờ')
        nguon = [n for n in x.get('nguon') or [] if isinstance(n, str) and n.strip()]
        if len(nguon) < 2:
            K.them('C33.13', nhan, path + '.nguon', 'cần ít nhất 2 trang đã rà (tên trang + ngày tin)')
        if not _tg(x.get('thu_luc')):
            K.them('C33.13', nhan, path + '.thu_luc', 'thiếu thời điểm rà ISO có múi giờ')


def _kiem_mot_gia(K, nhan, path, g):
    ok = isinstance(g, dict) and _so(g.get('moc')) and _so(g.get('gia1')) and _so(g.get('gia2')) \
        and g['gia1'] > 1 and g['gia2'] > 1 and isinstance(g.get('cua1'), str) and isinstance(g.get('cua2'), str)
    if not ok:
        K.them('C33.7', nhan, path, "cần 'moc', 'cua1', 'gia1' > 1, 'cua2', 'gia2' > 1 (giá thập phân)")
    return ok


def _kiem_gia(K, m, nhan, thieu, tt, gio, gd):
    gia = m.get('gia')
    if not isinstance(gia, list):
        K.them('C33.7', nhan, 'gia', 'cần danh sách giá (mục 6)')
        return
    for j, g in enumerate(gia):
        path = f'gia[{j}]'
        if not isinstance(g, dict) or g.get('tt') not in THI_TRUONG:
            K.them('C33.7', nhan, path + '.tt', f'mã thị trường phải thuộc {THI_TRUONG}')
            continue
        if not _kiem_mot_gia(K, nhan, path, g):
            continue
        if g.get('loai_moc') not in ('chinh', 'phu'):
            K.them('C33.7', nhan, path + '.loai_moc', "'chinh' (mốc chính đang hiển thị) hoặc 'phu'")
        if not (isinstance(g.get('nha_cai'), str) and g['nha_cai'].strip()):
            K.them('C33.7', nhan, path + '.nha_cai', 'thiếu nhà cái')
        t = _tg(g.get('thoi_diem'))
        if not t:
            K.them('C33.7', nhan, path + '.thoi_diem', 'thiếu thời điểm chụp ISO có múi giờ')
        elif gio and t >= gio:
            K.them('C33.7', nhan, path + '.thoi_diem', 'chụp sau giờ đá')
        if g['tt'] in ('hc', 'chc') and doi_key(m['nha']) not in doi_key(g['cua1']):
            K.them('C33.7', nhan, path + '.cua1', "chấp: cửa 1 là đội nhà, mốc theo đội nhà (vd 'Arsenal -0,25')")
        if g['tt'] in ('tot', 'cor', 'h1', 'card') and not str(g['cua1']).lower().startswith(('tài', 'over')):
            K.them('C33.7', nhan, path + '.cua1', "tài/xỉu: cửa 1 là Tài (Over), cửa 2 là Xỉu")
    for mk in tt:
        chinh = [g for g in gia if isinstance(g, dict) and g.get('tt') == mk and g.get('loai_moc') == 'chinh']
        if not chinh and not _co_ly_do(thieu, f'gia.{mk}'):
            K.them('C33.7', nhan, f'gia.{mk}', f'thiếu mốc chính {TEN_TT[mk]} (hoặc lý do ở thieu – bỏ trống, không đoán)')
        if len({(g.get('nha_cai'), g.get('ky', 'FT')) for g in chinh}) < len(chinh):
            K.them('C33.7', nhan, f'gia.{mk}', 'nhiều mốc chính cùng nhà cái – chỉ một mốc chính mỗi nhà cái')


def _kiem_phong_do(K, m, nhan, thieu, gio):
    from khuon.giai import mau_tran_kick
    n_mau = mau_tran_kick(gio)   # mục 1 (Nam 15/12): 15 trận cho trận từ 17/12, trước đó 10
    pd = m.get('phong_do')
    for b in ('nha', 'khach'):
        rows = (pd or {}).get(b) if isinstance(pd, dict) else None
        if not isinstance(rows, list):
            K.them('C33.8', nhan, f'phong_do.{b}', f'cần {n_mau} trận VĐQG + cúp châu lục (mục 1)')
            continue
        if not (8 <= len(rows) <= n_mau) or (len(rows) < n_mau and not _co_ly_do(thieu, f'phong_do.{b}')):
            K.them('C33.8', nhan, f'phong_do.{b}', f'cần {n_mau} trận (8–{n_mau - 1} phải có lý do ở thieu), đang {len(rows)}')
        truoc = None
        for j, r in enumerate(rows):
            path = f'phong_do.{b}[{j}]'
            if not isinstance(r, dict):
                K.them('C33.8', nhan, path, 'không phải đối tượng')
                continue
            t = _tg(r.get('thoi_gian'))
            if not t:
                K.them('C33.8', nhan, path + '.thoi_gian', 'cần ISO có múi giờ')
            else:
                if gio and t >= gio:
                    K.them('C33.8', nhan, path + '.thoi_gian', 'trận mẫu không được sau giờ đá')
                if truoc and t > truoc:
                    K.them('C33.8', nhan, path + '.thoi_gian', 'xếp mới nhất trước')
                truoc = t
            if r.get('nhom') == 'VĐQG' and HANG_DUOI.search(str(r.get('giai') or '')):
                K.them('C33.8', nhan, path + '.giai', 'VĐQG chỉ lấy giải CAO NHẤT của nước đó – bỏ hạng dưới (2. Bundesliga, Championship…) (mục 1)')
            if r.get('nhom') not in NHOM_GIAI:
                K.them('C33.8', nhan, path + '.nhom', f'chỉ {NHOM_GIAI} – bỏ cúp quốc nội, giao hữu, Conference League (mục 1)')
            if r.get('san') not in ('Nhà', 'Khách'):
                K.them('C33.8', nhan, path + '.san', "'Nhà' hoặc 'Khách'")
            for f in ('giai', 'doi_thu'):
                if not (isinstance(r.get(f), str) and r[f].strip()):
                    K.them('C33.8', nhan, f'{path}.{f}', 'thiếu')
            if re.search(r'coach|hlv|not on pitch|không trên sân|ban huấn luyện', str(r.get('ghi_chu_the') or ''), re.I) \
                    and r.get('vang_gom_ngoai_san') is not True:
                K.them('C33.8', nhan, path + '.vang_gom_ngoai_san',
                       'trận có thẻ HLV/ban huấn luyện/không trên sân: cộng vào vang/do của đội đó và ghi vang_gom_ngoai_san=true (mục 12)')
            for f in ('h1', 'ft', 'goc_h1', 'goc_ft', 'vang', 'do', 'xg', 'sut', 'trung_dich'):
                if not _cap(r.get(f)) and not _co_ly_do(thieu, f'phong_do.{b}.{f}'):
                    K.them('C33.8', nhan, f'{path}.{f}', '[đội, đối thủ] hai số – thiếu thì null + lý do ở thieu')


def _kiem_doi_dau(K, m, nhan, thieu, gio):
    dd = m.get('doi_dau')
    if not isinstance(dd, dict) or not isinstance(dd.get('tran'), list):
        K.them('C33.9', nhan, 'doi_dau.tran', "cần danh sách (rỗng nếu chưa gặp chính thức) (mục 31)")
        return
    if not (isinstance(dd.get('do_phu'), str) and dd['do_phu'].strip()):
        K.them('C33.9', nhan, 'doi_dau.do_phu', 'ghi độ phủ dữ liệu (vd 4 trận, 2/4 có góc)')
    for j, r in enumerate(dd['tran']):
        path = f'doi_dau.tran[{j}]'
        if not isinstance(r, dict):
            K.them('C33.9', nhan, path, 'không phải đối tượng')
            continue
        if 'giao hữu' in str(r.get('giai', '')).lower() or 'friendl' in str(r.get('giai', '')).lower():
            K.them('C33.9', nhan, path + '.giai', 'giao hữu để ở doi_dau.giao_huu_bo, không vào mẫu chính thức')
        t = _tg(r.get('thoi_gian'))
        if not t or (gio and t >= gio):
            K.them('C33.9', nhan, path + '.thoi_gian', 'cần ISO có múi giờ, trước giờ đá')
        if not (isinstance(r.get('chu_nha'), str) and r['chu_nha'].strip()):
            K.them('C33.9', nhan, path + '.chu_nha', 'thiếu đội chủ nhà')
        for f in ('h1', 'ft'):
            if not _cap(r.get(f)) and not _co_ly_do(thieu, f'doi_dau.tran.{f}'):
                K.them('C33.9', nhan, f'{path}.{f}', '[chủ nhà, khách] hai số')


def _kiem_t20(K, m, nhan, thieu, tt):
    t = m.get('t20')
    if not isinstance(t, dict) or not isinstance(t.get('keo_goc'), list):
        K.them('C33.10', nhan, 't20.keo_goc', 'cần so mốc gốc ↔ hiện tại cho từng kèo đã phân tích (mục 33c)')
        return
    co = set()
    for j, k in enumerate(t['keo_goc']):
        path = f't20.keo_goc[{j}]'
        if not isinstance(k, dict) or k.get('tt') not in THI_TRUONG:
            K.them('C33.10', nhan, path + '.tt', f'mã thị trường phải thuộc {THI_TRUONG}')
            continue
        co.add(k['tt'])
        if not _so(k.get('moc_goc')):
            K.them('C33.10', nhan, path + '.moc_goc', 'thiếu mốc gốc (mốc lần phân tích trước)')
        g = k.get('gia_moc_goc')
        if not (_cap(g) and min(g) > 1) and not _co_ly_do(thieu, f't20.keo_goc.{k["tt"]}'):
            K.them('C33.10', nhan, path + '.gia_moc_goc', 'giá hai cửa ở đúng mốc gốc lúc T−20 (từ thang mốc phụ)')
        if not _so(k.get('moc_chinh_hien_tai')) or not (_cap(k.get('gia_moc_chinh')) and min(k['gia_moc_chinh']) > 1):
            K.them('C33.10', nhan, path, "cần 'moc_chinh_hien_tai' và 'gia_moc_chinh' [cửa 1, cửa 2]")
    for mk in tt:
        if mk not in co and not _co_ly_do(thieu, f't20.keo_goc.{mk}'):
            K.them('C33.10', nhan, f't20.keo_goc.{mk}', f'thiếu so sánh {TEN_TT[mk]} (hoặc lý do ở thieu)')


# ---------------------------------------------------------------- nạp vào bộ máy
def doc(path):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        raise LoiGoi(f'C33.0 {path}: không đọc được JSON ({exc})') from exc


def goi_ngay(ngay, thu_muc=None):
    d = Path(thu_muc or THU_MUC) / ngay
    return sorted(p for p in d.glob('*.json') if p.name not in ('luc_luong.json',)) if d.is_dir() else []


def _moi_nhat(docs):
    """Mỗi (giải, trận) giữ bản thu muộn nhất; t20 đứng sau truoc cùng thời điểm."""
    best = {}
    for path, d in docs:
        for m in d['tran']:
            k = (d['giai'], doi_key(m['nha']), doi_key(m['khach']))
            rank = (_tg(d['thu_luc']), d['giai_doan'] == 't20')
            if k not in best or rank > best[k][0]:
                best[k] = (rank, path, d, m)
    return best


def _odds_event(d, m):
    """Giá chấp/tài xỉu bàn Pinnacle (mốc chính) → một sự kiện khuôn Odds API mà chay.pin() đọc."""
    gio = _tg(m['gio_da']).astimezone(dt.timezone.utc)
    pick = {}
    for g in m['gia']:
        if g.get('tt') in ('hc', 'tot') and g.get('loai_moc') == 'chinh' and g.get('ky', 'FT') == 'FT' \
                and str(g.get('nha_cai', '')).lower().startswith('pinnacle'):
            pick[g['tt']] = g
    if not pick:
        return None
    stamp = min(_tg(g['thoi_diem']) for g in pick.values()).astimezone(dt.timezone.utc)
    markets = []
    if 'hc' in pick:
        g = pick['hc']
        markets.append({'key': 'spreads', 'outcomes': [
            {'name': m['nha'], 'price': g['gia1'], 'point': g['moc']},
            {'name': m['khach'], 'price': g['gia2'], 'point': -g['moc']}]})
    if 'tot' in pick:
        g = pick['tot']
        markets.append({'key': 'totals', 'outcomes': [
            {'name': 'Over', 'price': g['gia1'], 'point': g['moc']},
            {'name': 'Under', 'price': g['gia2'], 'point': g['moc']}]})
    return {'home_team': m['nha'], 'away_team': m['khach'],
            'commence_time': gio.isoformat().replace('+00:00', 'Z'),
            'nguon': f"Pinnacle (gói Anti {d['giai_doan']})",
            'bookmakers': [{'key': 'pinnacle', 'last_update': stamp.isoformat().replace('+00:00', 'Z'),
                            'markets': markets}]}


def _gop_odds(path, ev):
    """Thay sự kiện cùng trận nếu gói mới hơn; bản bị thay chuyển sang *_truoc.json (mục 14(1))."""
    try:
        cur = json.loads(path.read_text(encoding='utf-8')) if path.exists() else []
    except ValueError:
        cur = []
    if not isinstance(cur, list):
        cur = []
    same = lambda e: (doi_key(e.get('home_team', '')), doi_key(e.get('away_team', ''))) == \
        (doi_key(ev['home_team']), doi_key(ev['away_team']))
    old = next((e for e in cur if same(e)), None)

    def stamp(e):
        try:
            b = next(b for b in e['bookmakers'] if b['key'] == 'pinnacle')
            return _tg(b['last_update'])
        except (KeyError, StopIteration, TypeError):
            return None
    if old and stamp(old) and stamp(old) >= stamp(ev):
        return False
    if old:
        tp = path.with_name(path.stem + '_truoc.json')
        try:
            tr = json.loads(tp.read_text(encoding='utf-8')) if tp.exists() else []
        except ValueError:
            tr = []
        tr = [e for e in (tr if isinstance(tr, list) else []) if not same(e)] + [old]
        tp.write_text(json.dumps(tr, ensure_ascii=False, indent=1), encoding='utf-8')
    cur = [e for e in cur if not same(e)] + [ev]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(cur, ensure_ascii=False, indent=1), encoding='utf-8')
    return True


XI_TRUOC = re.compile(r'lastStarting11|lastMatch|last ?starting|XI trận trước', re.I)


def _tin_doi(m, b, d):
    """Một đội → khuôn bản tin KHUON_LUC_LUONG (nap.luc_luong / nap._extra)."""
    src = f"Antigravity {d['giai_doan']} {d['thu_luc']}"
    out = {'sources': [src], 'players': [], 'suspension': []}
    kk = (m.get('luc_luong_kiem') or {}).get(b) if isinstance(m.get('luc_luong_kiem'), dict) else None
    if d.get('giai') in GIAI_KHUNG_LL and isinstance(kk, dict) and kk.get('nhom'):
        # mục 33(g): nhóm đã rà mà không có ai = nguồn bổ sung xác nhận không có trường hợp (nap.luc_luong 'checked_categories')
        out['checked_categories'] = [n for n in NHOM_LL if n in kk['nhom']]
        out['checked_utc'] = kk.get('thu_luc') or d['thu_luc']
    for p in (m.get('luc_luong') or {}).get(b) or []:
        # nhóm hiển thị mục 7: chấn thương / treo giò / nghi ngờ (lý do cụ thể nằm ở detail)
        reason = 'doubt' if p['trang_thai'] == 'unknown' else \
            {'illness': 'injury', 'other': 'injury'}.get(p['loai'], p['loai'])
        detail = '; '.join(x for x in (p.get('ly_do'), p.get('tap_lai'), p.get('mau_thuan'),
                                        ('án ' + p['ap_dung_giai']) if p.get('ap_dung_giai') else None) if x)
        out['players'].append(dict(name=p['ten'], status=p['trang_thai'], reason=reason, source=src, detail=detail,
                                   expected_return=p.get('du_kien_tro_lai'), checked_utc=d['thu_luc']))
    bx = (m.get('bxh') or {}).get(b) or {}
    if bx.get('muc_tieu'):
        out['goal'] = bx['muc_tieu']
    dh = (m.get('doi_hinh') or {})
    x = dh.get(b) or {}
    if dh.get('trang_thai') == 'chinh_thuc' and isinstance(x.get('xi'), list) and len(x['xi']) == 11:
        out['official'] = {'players': x['xi'], 'source': src}
    # A1 mục 7: bỏ qua XI trận trước (lastStarting11/lastMatch) khi xét XI dự kiến (J1 12/12)
    nd = [p for p in x.get('nguon_du_kien') or [] if isinstance(p, dict) and len(p.get('xi') or []) == 11
          and not XI_TRUOC.search(str(p.get('nguon') or ''))]
    if nd:
        out['pred'] = f"{nd[0].get('so_do') or x.get('so_do') or ''} • " + ', '.join(nd[0]['xi'])
        out['pred_source'] = src
    return out


def nap(ngay, *, thu_muc=None, thu_muc_gia=None, ghi=True, giai=None):
    """Kiểm mọi gói của ngày (lỗi → LoiGoi) rồi chuyển vào chỗ bộ máy đọc. Trả tóm tắt; không có gói → None.
    giai (12/12): chỉ xét gói của các giải trong lượt – gói giải khác cùng ngày không chặn lượt này."""
    paths = goi_ngay(ngay, thu_muc)
    docs, loi = [], []
    for p in paths:
        d = doc(p)
        if giai and d.get('giai') not in giai:
            continue
        e = kiem_goi(d, p.name)
        if not e and d.get('ngay') != ngay:
            e = [f'C33.0 {p.name}: ngay {d.get("ngay")} ≠ thư mục {ngay}']
        loi += e
        docs.append((p, d))
    if not docs:
        return None
    if loi:
        raise LoiGoi('CỔNG C33 – gói Antigravity chưa đạt khuôn:\n - ' + '\n - '.join(loi))
    best = _moi_nhat(docs)
    cu = {}   # mục 33(d) "t20 trước truoc": giá của các gói cũ hơn cùng trận, mới nhất trước – gói mới thiếu kèo thì lùi về
    for path, d in docs:
        for m in d['tran']:
            k = (d['giai'], doi_key(m['nha']), doi_key(m['khach']))
            if k in best and best[k][1] != path:
                cu.setdefault(k, []).append(((_tg(d['thu_luc']), d['giai_doan'] == 't20'), path.name, d['thu_luc'],
                                             m.get('gia') or []))
    gd = Path(thu_muc_gia or ROOT / 'khuon' / 'gia' / ngay)
    tin = {}
    tham_chieu = {}
    gia_ghi = []
    stamps = []
    for (ma, _, _), (_, path, d, m) in sorted(best.items(), key=lambda kv: kv[0]):
        stamps.append(_tg(d['thu_luc']))
        lab = f"{m['nha']} – {m['khach']}"
        for b in ('nha', 'khach'):
            tin.setdefault(ma, {}).setdefault(ngay, {})[m[b]] = _tin_doi(m, b, d)
        tham_chieu.setdefault(ma, {})[lab] = dict(goi=path.name, giai_doan=d['giai_doan'], thu_luc=d['thu_luc'],
                                                 gia=m['gia'], keo_them=m.get('keo_them') or [],
                                                 gia_tham_khao=m.get('gia_tham_khao') or [],
                                                 gia_goi_truoc=[dict(goi=n, thu_luc=t, gia=g) for _, n, t, g in
                                                                sorted(cu.get((ma, doi_key(m['nha']), doi_key(m['khach'])), []),
                                                                       key=lambda x: x[0], reverse=True)],
                                                 t20=m.get('t20'), trong_tai=m.get('trong_tai'),
                                                 doi_hinh=m.get('doi_hinh'), thieu=m.get('thieu') or [])
        ev = _odds_event(d, m)
        if ev and ghi and _gop_odds(gd / f"pinnacle_{GIAI[ma]['odds']}.json", ev):
            gia_ghi.append(f'{ma} {lab}')
    tin['kiem_luc_utc'] = min(stamps).astimezone(dt.timezone.utc).isoformat()
    if ghi:
        out = Path(thu_muc or THU_MUC) / ngay / 'luc_luong.json'
        out.write_text(json.dumps(tin, ensure_ascii=False, indent=1), encoding='utf-8')
        gd.mkdir(parents=True, exist_ok=True)
        (gd / 'anti_tham_chieu.json').write_text(json.dumps(tham_chieu, ensure_ascii=False, indent=1), encoding='utf-8')
    return dict(goi=[p.name for p, _ in docs], tran=len(best), gia_pinnacle=gia_ghi, tin=tin)


MR_GOI = {'btts': 'btts', 'tgn': 'tt_goc_nha', 'tgk': 'tt_goc_khach', 'hc_h1': 'hc_h1', 'tot_h1': 'tot_h1'}   # mục 39


def doi_chieu_39(m):
    """Cổng C39.2 (mục 39(e), Nam 21/12): đối chiếu chéo giá 5 kèo mở rộng Anti tìm trên web với Pinnacle lấy bằng máy (mốc chính).
    Trả danh sách dòng cảnh báo (không chặn; giá phân tích vẫn là Pinnacle máy)."""
    out = []
    lab = f"{m.get('nha')}–{m.get('khach')}"
    rows = [g for g in m.get('keo_them') or [] if isinstance(g, dict)]
    for mk, tt in MR_GOI.items():
        pin = next((g for g in rows if g.get('tt') == tt and g.get('loai_moc') == 'chinh'
                    and str(g.get('nha_cai', '')).lower().startswith('pinnacle')), None)
        web = [g for g in rows if g.get('tt') == tt and not str(g.get('nha_cai', '')).lower().startswith('pinnacle')
               and all(_so(g.get(k)) for k in ('moc', 'gia1', 'gia2'))]
        if not pin and not web:
            out.append(f'C39.2 {lab} {mk}: cả Pinnacle máy và Anti đều chưa có giá')
        elif not pin:
            out.append(f'C39.2 {lab} {mk}: Pinnacle chưa mở – dùng giá Anti ({web[0].get("nha_cai")})')
        elif not web:
            out.append(f'C39.2 {lab} {mk}: Anti chưa tìm được giá web để đối chiếu (Pinnacle {pin["moc"]:g} {pin["gia1"]}/{pin["gia2"]})')
        else:
            cung = [g for g in web if abs(float(g['moc']) - float(pin['moc'])) < 1e-9]
            if not cung:
                out.append(f'C39.2 {lab} {mk}: mốc web {sorted({float(g["moc"]) for g in web})} khác mốc Pinnacle {pin["moc"]:g}')
            for g in cung:
                d = max(abs(float(g['gia1']) - pin['gia1']), abs(float(g['gia2']) - pin['gia2']))
                if d > 0.15:
                    out.append(f'C39.2 {lab} {mk}: {g.get("nha_cai")} {g["gia1"]}/{g["gia2"]} lệch Pinnacle {pin["gia1"]}/{pin["gia2"]} > 0,15')
    return out


def gia_chinh(tc, ma, hn, an, market):
    """Mục 6/33 (Nam 11/12): giá phân tích từ gói Anti – mốc chính đủ hai cửa cùng nhà cái, Pinnacle trước.
    tc = nội dung gia/<ngày>/anti_tham_chieu.json. Trả ((mốc, giá cửa 1, giá cửa 2), thời điểm, nhà cái) hoặc None."""
    ky = 'H1' if market in ('h1', 'hc_h1', 'tot_h1') else 'FT'
    ma_goi = MR_GOI.get(market, market)          # mục 39: kèo mở rộng nằm ở keo_them (mã máy)

    def chon(gia):
        rows = [g for g in gia or [] if isinstance(g, dict) and g.get('tt') == ma_goi
                and g.get('loai_moc') == 'chinh' and g.get('ky', ky) == ky]
        rows.sort(key=lambda g: not str(g.get('nha_cai', '')).lower().startswith('pinnacle'))
        for g in rows:
            line, o1, o2 = g.get('moc'), g.get('gia1'), g.get('gia2')
            if all(_so(x) for x in (line, o1, o2)) and min(o1, o2) > 1:
                return (float(line), float(o1), float(o2)), g.get('thoi_diem'), g.get('nha_cai')
        return None
    for k, v in (tc or {}).get(ma, {}).items():
        h, _, w = k.partition(' – ')
        if (doi_key(h), doi_key(w)) != (doi_key(hn), doi_key(an)):
            continue
        q = chon(v.get('gia')) or (chon(v.get('keo_them')) if market in MR_GOI else None)
        if q:
            return q
        for cu in v.get('gia_goi_truoc') or []:   # 33(d) t20 trước truoc: gói mới thiếu kèo → giá gói trước gần nhất
            q = chon(cu.get('gia'))
            if q:
                return q[0], q[1], f"{q[2]} (gói {cu.get('thu_luc')}, gói mới không có kèo này)"
    return None


def duong_luc_luong(ngay):
    """nap.py: bản tin Anti của ngày (nếu có) – dùng khi chưa đặt KHUON_LUC_LUONG."""
    p = THU_MUC / ngay / 'luc_luong.json'
    return str(p) if p.exists() else None


def tom_tat(ngay):
    lines = []
    for p in goi_ngay(ngay):
        d = doc(p)
        for m in d.get('tran') or []:
            gia = {}
            for g in sorted((g for g in m.get('gia') or [] if g.get('loai_moc') == 'chinh'),
                            key=lambda g: 'pinnacle' not in str(g.get('nha_cai', '')).lower()):
                gia.setdefault(g['tt'], g)          # mốc chính Pinnacle đứng trước nguồn dự phòng
            gs = ' | '.join(f"{k} {gia[k]['moc']:g} {gia[k]['gia1']}/{gia[k]['gia2']}" for k in THI_TRUONG if k in gia)
            xi = (m.get('doi_hinh') or {}).get('trang_thai')
            th = '; '.join(f"{x.get('muc')}: {x.get('ly_do')}" for x in m.get('thieu') or [])
            lines.append(f"{p.name} • {d.get('giai_doan')} {d.get('thu_luc')} • {m.get('nha')} – {m.get('khach')} "
                         f"{m.get('gio_da')} • XI {xi} • {gs} • thiếu: {th or 'không'}")
    return '\n'.join(lines)


NHANH = 'anti/du-lieu'


def _git(*args, check=True):
    import subprocess
    r = subprocess.run(['git', *args], cwd=ROOT.parent, capture_output=True, text=True)
    if check and r.returncode:
        raise LoiGoi(f"git {' '.join(args)} lỗi: {(r.stderr or r.stdout).strip()[:400]}")
    return r


def day(paths):
    """Máy Nam: kiểm C33, chép gói vào khuon/anti_goi/<ngày>/, dựng nhánh anti/du-lieu từ origin/main
    (giữ các gói cũ của nhánh), commit và đẩy. Không đụng tệp nào khác của kho."""
    import shutil
    import tempfile
    docs = [(Path(p), doc(p)) for p in paths]
    loi = [x for p, d in docs for x in kiem_goi(d, p.name)]
    if loi:
        raise LoiGoi('CỔNG C33 – CHƯA ĐẠT, không đẩy:\n - ' + '\n - '.join(loi))
    with tempfile.TemporaryDirectory() as tmp:
        keep = []
        for p, d in docs:                                  # giữ bản sao trước khi đổi nhánh
            q = Path(tmp) / p.name
            shutil.copy(p, q)
            keep.append((q, d))
        _git('fetch', 'origin', 'main')
        co_nhanh = _git('fetch', 'origin', NHANH, check=False).returncode == 0
        _git('checkout', '-B', NHANH, 'origin/main')
        if co_nhanh:
            _git('checkout', f'origin/{NHANH}', '--', 'football/khuon/anti_goi', check=False)
        dich = []
        for q, d in keep:
            out = THU_MUC / d['ngay'] / q.name
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(q, out)
            dich.append(str(out.relative_to(ROOT.parent)))
    _git('add', '--', 'football/khuon/anti_goi')
    if _git('diff', '--cached', '--quiet', check=False).returncode == 0:
        return dich
    ten = ', '.join(Path(x).name for x in dich)
    _git('commit', '-m', f'Anti: gói dữ liệu {ten}')
    _git('push', '-f', 'origin', NHANH)
    return dich


# Thư mục dùng chung của Project (mọi luồng cloud cùng thấy, không cần git push): Anti chạy ở luồng đã đăng nhập,
# các luồng khác (lịch chốt 02, Codex) lấy gói tại đây.
CHUNG = Path(os.environ.get('ANTI_CHUNG', '/mnt/project-files/anti_goi'))


def _sao_chung(p):
    """Chép gói đã ĐẠT C33 sang thư mục chung của Project (bỏ qua nếu không có thư mục chung)."""
    import shutil
    if not CHUNG.parent.is_dir():
        return None
    q = CHUNG / Path(p).parent.name / Path(p).name
    q.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(p, q)
    return str(q)


def lay():
    """Cloud: lấy gói Anti vào khuon/anti_goi/: (1) thư mục chung của Project, (2) nhánh anti/du-lieu (dự phòng). Không commit."""
    import shutil
    bao = []
    if CHUNG.is_dir():
        k = 0
        for q in CHUNG.glob('*/*.json'):
            if q.name == 'luc_luong.json':
                continue
            d = THU_MUC / q.parent.name / q.name
            if not d.exists():
                d.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(q, d)
                k += 1
        bao.append(f'{k} tệp mới từ thư mục chung')
    if _git('fetch', 'origin', NHANH, check=False).returncode == 0:
        _git('checkout', f'origin/{NHANH}', '--', 'football/khuon/anti_goi', check=False)
        _git('reset', '-q', '--', 'football/khuon/anti_goi', check=False)
        bao.append(f'nhánh {NHANH}')
    n = sum(1 for _ in THU_MUC.glob('*/*.json'))
    return f"Đã lấy gói Anti ({', '.join(bao) or 'không có nguồn'}): có {n} tệp"


PROMPT_ANTI = (
    "Bạn là Anti (Antigravity), worker THU THẬP DỮ LIỆU của dự án kèo bóng đá. Đọc kỹ GEMINI.md ở gốc kho, "
    "football/khuon/anti_mau/KHUON.md và mẫu football/khuon/anti_mau/{mau} trước khi làm. "
    "Nhiệm vụ: giai đoạn '{gd}', giải {giai}, ngày {ngay} (giờ VN){tran}. "
    "Tệp {out} ĐÃ CÓ PHẦN MÁY (A1 mục 33(f)): giá Pinnacle đủ mọi kèo kể cả góc FT/H1, chấp góc, thẻ, chấp thẻ, kèo H1, tổng từng đội "
    "(gia, keo_them, pinnacle_mo – một lần gọi Arcadia toàn giải gồm trận con Corners/Bookings), phong độ 15 trận (trận trước 17/12: 10) và toàn bộ đối đầu "
    "chính thức lấy thẳng từ FotMob stats.Periods (phong_do, doi_dau), tong_hop, bxh_may (BXH tổng/sân nhà/sân khách), lich_may, "
    "Elo, số trọng tài 12 tháng, xi_fotmob (XI dự kiến + danh sách vắng của FotMob). GIỮ NGUYÊN phần máy (bộ máy sẽ ghi đè lại bằng số máy); KHÔNG ghi 'thiếu giá' cho kèo đã có dòng Pinnacle. "
    "Việc của bạn: hoàn thiện tệp đúng khuôn anti-1 với độ chi tiết bằng mẫu – bxh (giai_dang_da, vdqg, muc_tieu, san = BXH sân nhà của đội nhà "
    "/ sân khách của đội khách, chép từ bxh_may), Elo hạng và xác suất thắng-hòa-thua ClubElo (elo.hang_nha, elo.hang_khach, elo.ce) nếu tìm được, "
    "lich (trận trước, ngày nghỉ, trận kế), trọng tài (quốc tịch, pen, mẫu theo giải, tổ VAR), doi_hinh (XI dự kiến từ ít nhất 2 nguồn, nguồn thứ nhất là xi_fotmob, "
    "khác biệt giữa nguồn), lich.tran_ke là trận kế TÍNH CẢ CÚP (xoay tua), luc_luong (từng cầu thủ: lý do, trạng thái, tập lại, mâu thuẫn nguồn – nhất là khi khác xi_fotmob.vang, án treo giò ở giải nào), "
    "{khung}"
    "giá nhà cái KHÁC Pinnacle để đối chiếu (mỗi nhà cái một dòng mốc chính), "
    "KÈO MỞ RỘNG A1 mục 39 (Nam 21/12, mọi trận): BTTS FT (Có/Không), tổng góc FT riêng đội nhà, tổng góc FT riêng đội khách, chấp bàn châu Á H1, "
    "Tài/Xỉu bàn H1 – VẪN tự tìm giá trên web ở ít nhất 2 nhà cái khác Pinnacle (oddschecker, oddsportal, các nhà cái công khai…), mỗi nhà cái một dòng "
    "trong keo_them với tt lần lượt 'btts' (moc 0.5, cua1 'BTTS Có', cua2 'BTTS Không'), 'tt_goc_nha', 'tt_goc_khach' (cua1 Tài, cua2 Xỉu), 'hc_h1' "
    "(moc theo đội nhà), 'tot_h1'; ky 'FT' hoặc 'H1', loai_moc 'chinh', nha_cai, gia1, gia2 (thập phân), thoi_diem, nguon; bộ máy đối chiếu chéo với Pinnacle "
    "(cổng C39.2) – không tìm được thì ghi 'thieu' muc 'keo_them.<tt>' kèm các trang đã thử, "
    "và 'thieu' cho phần thật sự không tìm được. "
    "Không bịa số. "
    "{t20}"
    "Chỉ dùng tìm kiếm web và công cụ sửa tệp; KHÔNG chạy lệnh shell (bộ máy tự chạy cổng C33 và gửi lại lỗi nếu có). "
    "KHÔNG sửa tệp nào khác ngoài {out}; không git commit/push; không ghi Google Sheet. "
    "Cuối cùng in một dòng: số trận, số mục thiếu, đường dẫn tệp."
)
PROMPT_KHUNG_J1 = "luc_luong_kiem – KHUNG LỰC LƯỢNG mỗi đội (A1 33(g)): rà TOÀN BỘ trang có tin lực lượng (trang CLB, J.League tin/kỷ luật, Transfermarkt, báo Nhật Nikkan/Sponichi/Hochi/Yahoo/Soccer King/Football Channel/SportsBull, Forebet, các trang dự đoán khác…), ghi {nhom: ['injury','suspension','doubt'] các nhóm đã xác nhận, nguon: ≥ 2 trang + ngày tin, thu_luc}; nhóm đã rà mà không có ai nghĩa là xác nhận không có trường hợp; J1 BẮT BUỘC đủ 3 nhóm (cổng C33.13), chưa đủ thì rà tiếp, không được bỏ, "
PROMPT_T20 = ("Mốc gốc lấy từ gói 'truoc' mới nhất cùng thư mục (hoặc giá Nam gửi trong football/khuon/gia/{ngay}/nguoi_dung.json – giá Nam đứng trước); "
              "giá hiện tại của cả mốc gốc và mốc chính đọc từ dòng Pinnacle máy vừa chụp (gia, mốc phụ). "
              "Điền t20.keo_goc, đội hình chính thức 11+11, dự bị, vắng, trọng tài/VAR, tin lực lượng mới (gói t20 phải trong 35 phút trước giờ đá). ")


# Quyền của Anti trên cloud: chỉ tự duyệt ghi tệp trong kho, shell bị hạn chế (không dùng --dangerously-skip-permissions).
MODEL_AGY = 'gemini-4-hydrogen-high'   # Nam 11/12: Gemini 4 Hydrogen (High), slug kiểm bằng `agy models`
CO_AGY = ('--model', MODEL_AGY, '--mode', 'accept-edits', '--sandbox')


def chay_anti(giai, ngay, gd, tran=None, phut=25, agy='agy'):
    """Cloud: gọi Antigravity CLI không giao diện để thu gói, rồi kiểm C33; chưa đạt → đưa lỗi cho Anti sửa (2 vòng)."""
    import subprocess
    if giai not in GIAI or gd not in GIAI_DOAN:
        raise LoiGoi(f'giải {giai} / giai đoạn {gd} không hợp lệ')
    hhmm = dt.datetime.now(VN).strftime('%H%M')
    out = THU_MUC / ngay / f'{giai}_{gd}_{hhmm}.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    rel = str(out.relative_to(ROOT.parent))
    prompt = PROMPT_ANTI.format(mau='t20_mau.json' if gd == 't20' else 'truoc_mau.json', gd=gd, giai=giai, ngay=ngay,
                                tran=(f", chỉ các trận có đội nhà: {tran}" if tran else ", mọi trận của giải trong ngày"),
                                out=rel, t20=PROMPT_T20.format(ngay=ngay) if gd == 't20' else '',
                                khung=PROMPT_KHUNG_J1 if giai in GIAI_KHUNG_LL else '')
    from khuon import anti_may
    khung = anti_may.dung_khung(giai, ngay, tran)          # phần máy: Pinnacle đủ kèo + FotMob (mục 33(f))
    if not khung:
        raise LoiGoi(f'FotMob không có trận {giai} ngày {ngay}' + (f' ({tran})' if tran else ''))
    thu = dt.datetime.now(VN).isoformat(timespec='seconds')
    out.write_text(json.dumps(dict(khuon=KHUON, giai_doan=gd, giai=giai, ngay=ngay, thu_luc=thu,
                                   ghi_chu='Phần máy dựng sẵn (anti_may); Anti bổ sung phần web.', tran=khung),
                              ensure_ascii=False, indent=1), encoding='utf-8')
    cmd = [agy, '-p', prompt, *CO_AGY, '--print-timeout', f'{phut}m']
    log = out.with_suffix('.log')
    for vong in range(3):
        r = subprocess.run(cmd, cwd=ROOT.parent, capture_output=True, text=True)
        if out.exists():
            try:
                g = doc(out)
                lech = anti_may.ap_may(g, khung)              # số máy là chuẩn; giữ phần web của Anti
                for m39 in g.get('tran') or []:               # mục 39(e): đối chiếu chéo Anti ↔ Pinnacle máy (C39.2)
                    m39['doi_chieu_39'] = doi_chieu_39(m39)
                    lech += m39['doi_chieu_39']
                g['thu_luc'] = thu
                out.write_text(json.dumps(g, ensure_ascii=False, indent=1), encoding='utf-8')
                if lech:
                    log.write_text((log.read_text(encoding='utf-8') if log.exists() else '') + '\nLệch Anti↔máy: ' + '; '.join(lech), encoding='utf-8')
            except (ValueError, OSError):
                pass
        log.write_text((log.read_text(encoding='utf-8') if log.exists() else '') +
                       f'\n=== vòng {vong + 1} rc={r.returncode}\n{r.stdout[-4000:]}\n{r.stderr[-2000:]}', encoding='utf-8')
        if 'auth' in (r.stderr or '').lower() and r.returncode:
            raise LoiGoi('Antigravity CLI chưa đăng nhập trên máy này – chạy `agy login --no-browser` và gửi Nam đường dẫn')
        loi = kiem_goi(doc(out), out.name) if out.exists() else [f'C33.0 {out.name}: Anti chưa ghi tệp']
        if not loi:
            _sao_chung(out)
            return str(out)
        if all('C33.2' in x for x in loi):          # sai khung giờ thu (vd đã qua giờ đá) – Anti không sửa được, dừng ngay
            break
        cmd = [agy, '-c', '-p', 'Cổng C33 còn lỗi, sửa đúng các trường sau rồi kiểm lại, không sửa tệp khác:\n' +
               '\n'.join(loi[:60]), *CO_AGY, '--print-timeout', f'{phut}m']
    raise LoiGoi('CỔNG C33 – gói Anti vẫn chưa đạt sau 3 vòng:\n - ' + '\n - '.join(loi[:40]))


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] not in ('kiem', 'nap', 'tom-tat', 'day', 'lay', 'chay'):
        print(__doc__)
        return 2
    if argv[0] == 'kiem':
        loi = []
        for p in argv[1:]:
            loi += kiem_goi(doc(p), Path(p).name)
        if loi:
            print('CỔNG C33 – CHƯA ĐẠT (%d lỗi):\n - ' % len(loi) + '\n - '.join(loi))
            return 1
        print(f'CỔNG C33 – ĐẠT 0 lỗi ({len(argv) - 1} gói)')
        return 0
    if argv[0] == 'chay':
        import argparse
        ap = argparse.ArgumentParser(prog='anti.py chay')
        ap.add_argument('giai'); ap.add_argument('ngay'); ap.add_argument('gd', choices=GIAI_DOAN)
        ap.add_argument('--tran'); ap.add_argument('--phut', type=int, default=25)
        x = ap.parse_args(argv[1:])
        try:
            print('ĐẠT – gói Anti:', chay_anti(x.giai, x.ngay, x.gd, x.tran, x.phut))
        except LoiGoi as exc:
            print(exc)
            return 1
        return 0
    if argv[0] in ('day', 'lay'):
        try:
            r = day(argv[1:]) if argv[0] == 'day' else lay()
        except LoiGoi as exc:
            print(exc)
            return 1
        print(r if isinstance(r, str) else 'Đã đẩy lên nhánh ' + NHANH + ': ' + ', '.join(r))
        return 0
    if argv[0] == 'nap':
        try:
            r = nap(argv[1])
        except LoiGoi as exc:
            print(exc)
            return 1
        print('Không có gói Anti cho ngày này' if r is None else
              f"Đã nạp {len(r['goi'])} gói, {r['tran']} trận; giá Pinnacle bàn ghi: {r['gia_pinnacle'] or 'không đổi'}")
        return 0
    print(tom_tat(argv[1]) or 'Không có gói Anti')
    return 0


if __name__ == '__main__':
    sys.exit(main())
