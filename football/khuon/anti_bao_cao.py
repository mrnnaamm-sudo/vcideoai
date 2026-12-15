"""Xuất gói Anti (khuôn anti-1) ra báo cáo Markdown đủ bảng như mẫu HSV – Schalke (Nam 11/12).

python3 khuon/anti_bao_cao.py <gói.json> <tệp ra .md>
Chỉ đọc gói; không phân tích, không ghi Sheet. Không in đường dẫn nguồn (mục 32 chỉ áp cho Sheet; báo cáo giữ tên nguồn Anti ghi).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from khuon.anti import TEN_TT, kiem_goi  # noqa: E402
from khuon.anti_may import TEN_THEM  # noqa: E402


def _c(x):
    if x is None:
        return '—'
    if isinstance(x, (list, tuple)):
        return '-'.join(_c(v) for v in x)
    if isinstance(x, float):
        return f'{x:g}'.replace('.', ',')
    return str(x).replace('|', '/').replace('\n', ' ')


def bang(head, rows):
    out = ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)]
    out += ['| ' + ' | '.join(_c(v) for v in r) + ' |' for r in rows]
    return '\n'.join(out)


def _tong(t):
    if not t:
        return ['—'] * 9
    return [t['so_tran'], t['t_h_b'], f"{t['ban']} ({_c(t['ban_tb'][0])}/{_c(t['ban_tb'][1])})", t.get('h1'),
            f"{_c(t['xg_tb'][0])} / {_c(t['xg_tb'][1])}", f"{_c(t['sut_tb'])} / {_c(t['trung_dich_tb'])}",
            ' / '.join(_c(v) for v in t['goc_tb']), t.get('goc_h1_tb'), ' / '.join(_c(v) for v in t['vang_tb'])]


def tran_md(d, m):
    L = [f"## {m['nha']} – {m['khach']}",
         f"- Giờ đá: {m['gio_da']} (giờ VN) • {m.get('vong') or '—'} • Sân: {m.get('san') or '—'}",
         f"- Gói {d['giai_doan']} chụp {d['thu_luc']}; phần máy {m.get('may_luc') or '—'}; FotMob {m.get('ma_fotmob') or '—'}", '']
    e = m.get('elo') or {}
    ce = e.get('ce')
    ce = f"{ce.get('nha'):.1%} / {ce.get('hoa'):.1%} / {ce.get('khach'):.1%}" if isinstance(ce, dict) and None not in ce.values() else ce
    bx, bm = m.get('bxh') or {}, m.get('bxh_may') or {}
    L += ['### 1. Tổng quan, BXH, Elo, mục tiêu', bang(['Hạng mục', m['nha'], m['khach']], [
        ['Elo (hạng)', f"{_c(e.get('nha'))} (#{_c(e.get('hang_nha'))})", f"{_c(e.get('khach'))} (#{_c(e.get('hang_khach'))})"],
        ['ClubElo thắng–hòa–thua', ce, ''],
        ['BXH giải đang đá', (bx.get('nha') or {}).get('giai_dang_da'), (bx.get('khach') or {}).get('giai_dang_da')],
        ['BXH VĐQG', (bx.get('nha') or {}).get('vdqg'), (bx.get('khach') or {}).get('vdqg')],
        ['BXH sân nhà / sân khách (máy)', ((bm.get('nha') or {}).get('bxh_san') or {}).get('san_nha'),
         ((bm.get('khach') or {}).get('bxh_san') or {}).get('san_khach')],
        ['Mục tiêu (Anti)', (bx.get('nha') or {}).get('muc_tieu'), (bx.get('khach') or {}).get('muc_tieu')],
        ['Mục tiêu (máy suy từ BXH)', (bm.get('nha') or {}).get('muc_tieu_may'), (bm.get('khach') or {}).get('muc_tieu_may')]]), '']
    lc = m.get('lich') or {}
    rows = []
    for b, ten in (('nha', m['nha']), ('khach', m['khach'])):
        x = lc.get(b) or {}
        tr, tk = x.get('tran_truoc') or {}, x.get('tran_ke') or {}
        rows.append([ten, f"{tr.get('thoi_gian', '')[:16]} {tr.get('giai', '')} {tr.get('san', '')} gặp {tr.get('doi_thu', '')} {tr.get('ty_so', '')}",
                     x.get('ngay_nghi'), f"{tk.get('thoi_gian', '')[:16]} {tk.get('giai', '')} {tk.get('san', '')} gặp {tk.get('doi_thu', '')}",
                     tk.get('cach_ngay')])
    L += ['### 2. Lịch và ngày nghỉ', bang(['Đội', 'Trận trước', 'Ngày nghỉ', 'Trận kế', 'Cách (ngày)'], rows), '']
    t = m.get('trong_tai') or {}
    m12 = t.get('mau_12_thang') or {}
    L += ['### 3. Trọng tài', bang(['Mục', 'Giá trị'], [
        ['Trọng tài', f"{t.get('ten')} ({t.get('quoc_tich') or '—'})"],
        ['Mẫu 12 tháng', f"{_c(m12.get('tran'))} trận, {_c(m12.get('vang_tb'))} vàng/trận (TB giải {_c(m12.get('tb_giai'))}), "
                         f"{_c(m12.get('do'))} đỏ, {_c(m12.get('pen'))} pen, {_c(m12.get('loi_tb'))} lỗi/trận"],
        *[[f"Theo giải: {x.get('pham_vi')}", f"{_c(x.get('tran'))} trận, {_c(x.get('vang_tb'))} vàng/trận, {_c(x.get('do'))} đỏ, "
                                            f"{_c(x.get('pen'))} pen, {_c(x.get('loi_tb'))} lỗi/trận"] for x in t.get('mau_theo_giai') or []],
        ['Sự nghiệp', t.get('su_nghiep')], ['Tổ VAR', t.get('to_var')], ['Ghi chú', t.get('ghi_chu')]]), '']
    dh = m.get('doi_hinh') or {}
    L += ['### 4. Đội hình', f"Trạng thái: {dh.get('trang_thai')} • dự kiến công bố {dh.get('du_kien_cong_bo') or '—'}", '']
    rows = []
    for b, ten in (('nha', m['nha']), ('khach', m['khach'])):
        x = dh.get(b) or {}
        xf = (m.get('xi_fotmob') or {}).get(b) or {}
        if xf.get('xi'):
            rows.append([ten, f"FotMob (máy, {xf.get('loai') or 'dự kiến'})", xf.get('so_do'), ', '.join(xf['xi']),
                         'Vắng FotMob: ' + ', '.join(f"{v['ten']} ({v.get('loai')}, {v.get('tro_lai')})" for v in xf.get('vang') or [])])
        for n in x.get('nguon_du_kien') or []:
            rows.append([ten, n.get('nguon'), n.get('so_do'), ', '.join(n.get('xi') or []), n.get('khac_biet')])
        if x.get('chinh_thuc'):
            rows.append([ten, 'CHÍNH THỨC', x.get('so_do'), ', '.join(x['chinh_thuc']), ''])
        if x.get('trieu_tap'):
            rows.append([ten, 'Danh sách triệu tập', '', ', '.join(x['trieu_tap']), f"{len(x['trieu_tap'])} cầu thủ"])
    L += [bang(['Đội', 'Nguồn', 'Sơ đồ', 'XI', 'Khác biệt giữa nguồn'], rows), '']
    rows = []
    for b, ten in (('nha', m['nha']), ('khach', m['khach'])):
        for p in (m.get('luc_luong') or {}).get(b) or []:
            rows.append([ten, p.get('ten'), p.get('trang_thai'), p.get('loai'), p.get('ly_do'), p.get('tap_lai'),
                         p.get('ap_dung_giai') or p.get('du_kien_tro_lai'), p.get('mau_thuan')])
    L += ['### 5. Lực lượng', bang(['Đội', 'Cầu thủ', 'Trạng thái', 'Loại', 'Lý do', 'Tập lại', 'Án/ngày trở lại', 'Mâu thuẫn nguồn'], rows), '']
    g = [x for x in m.get('gia') or []]
    rows = [[TEN_TT.get(x['tt'], x['tt']), x.get('ky', 'FT'), 'Mốc chính' if x['loai_moc'] == 'chinh' else 'Mốc phụ', x['nha_cai'],
             x['moc'], x['cua1'], x['gia1'], x['cua2'], x['gia2'], x.get('thoi_diem', '')[:16]]
            for x in sorted(g, key=lambda x: (list(TEN_TT).index(x['tt']) if x['tt'] in TEN_TT else 9, x['nha_cai'] != 'Pinnacle',
                                              x['loai_moc'] != 'chinh', x['moc']))]
    L += [f"### 6. Giá 6 kèo phân tích (Pinnacle đang mở: {', '.join(k for k in m.get('pinnacle_mo') or [] if k in TEN_TT) or '—'})",
          bang(['Thị trường', 'Kỳ', 'Loại mốc', 'Nhà cái', 'Mốc', 'Cửa 1', 'Giá 1', 'Cửa 2', 'Giá 2', 'Chụp'], rows), '']
    rows = [[TEN_THEM.get(x['tt'], x['tt']), x.get('ky', 'FT'), 'Mốc chính' if x['loai_moc'] == 'chinh' else 'Mốc phụ', x['nha_cai'],
             x['moc'], x['cua1'], x['gia1'], (f"Hòa {_c(x['hoa'])} • " if x.get('hoa') else '') + x['cua2'], x['gia2']]
            for x in sorted(m.get('keo_them') or [], key=lambda x: (x['tt'], x['loai_moc'] != 'chinh', x['moc']))]
    L += ['### 7. Kèo thêm để đối chiếu (Pinnacle)', bang(['Thị trường', 'Kỳ', 'Loại mốc', 'Nhà cái', 'Mốc', 'Cửa 1', 'Giá 1', 'Cửa 2', 'Giá 2'], rows), '']
    if m.get('gia_tham_khao'):
        L += ['Tham khảo nhà cái khác: ' + '; '.join(json.dumps(x, ensure_ascii=False) for x in m['gia_tham_khao']), '']
    th = m.get('tong_hop') or {}
    rows = []
    for b, ten in (('nha', m['nha']), ('khach', m['khach'])):
        for k, nh in (('muoi_tran', 'Mẫu mục 1'), ('chi_vdqg', 'Chỉ VĐQG'), ('cung_san', 'Sân nhà' if b == 'nha' else 'Sân khách')):
            rows.append([f'{ten} – {nh}', *_tong((th.get(b) or {}).get(k))])
    L += ['### 8. Tổng hợp phong độ', bang(['Mẫu', 'Số trận', 'T-H-B', 'Bàn (TB)', 'H1', 'xG / xGA TB', 'Sút / trúng đích TB',
                                           'Góc TB đội / đ.thủ / tổng', 'Góc H1 TB', 'Vàng TB đội / đ.thủ / tổng'], rows), '']
    for b, ten in (('nha', m['nha']), ('khach', m['khach'])):
        rows = [[i + 1, r['thoi_gian'][:16].replace('T', ' '), r['giai'], r['nhom'], r['san'], r['doi_thu'], r.get('h1'), r.get('ft'),
                 r.get('goc_h1'), r.get('goc_ft'), r.get('vang'), r.get('do'), r.get('xg'), r.get('sut'), r.get('trung_dich'), r.get('ma_tran')]
                for i, r in enumerate((m.get('phong_do') or {}).get(b) or [])]
        L += [f'### 9{"a" if b == "nha" else "b"}. Phong độ mẫu mục 1 – {ten} (số [đội, đối thủ])',
              bang(['#', 'Ngày giờ VN', 'Giải', 'Nhóm', 'Sân', 'Đối thủ', 'H1', 'FT', 'Góc H1', 'Góc FT', 'Vàng', 'Đỏ', 'xG', 'Sút', 'Trúng đích', 'Mã'], rows), '']
    dd = m.get('doi_dau') or {}
    rows = [[i + 1, r['thoi_gian'][:10], r.get('giai'), r.get('chu_nha'), r.get('khach'), r.get('h1'), r.get('ft'),
             r.get('goc_h1'), r.get('goc_ft'), r.get('vang'), r.get('do'), r.get('ma_tran')] for i, r in enumerate(dd.get('tran') or [])]
    L += [f"### 10. Đối đầu chính thức ({dd.get('do_phu')}; số [chủ nhà, khách])",
          bang(['#', 'Ngày', 'Giải', 'Chủ nhà', 'Khách', 'H1', 'FT', 'Góc H1', 'Góc FT', 'Vàng', 'Đỏ', 'Mã'], rows), '']
    hh = th.get('doi_dau') or {}
    rows = [[n, x.get('so_tran'), x.get('doi_nha_t_h_b'), x.get('cung_chu_nha'), x.get('ban_tb'), f"{_c(x.get('goc_ft_tb'))} ({x.get('co_goc_ft')} trận)",
             f"{_c(x.get('goc_h1_tb'))} ({x.get('co_goc_h1')} trận)", f"{_c(x.get('the_quy_doi_tb'))} ({x.get('co_the')} trận)"]
            for n, x in (('Toàn bộ', hh.get('toan_bo') or {}), ('5 năm', hh.get('nam_nam') or {}))]
    L += ['Tổng hợp đối đầu:', bang(['Mẫu', 'Số trận', f"{m['nha']} T-H-B", f"Cùng chủ nhà {m['nha']}", 'TB bàn', 'TB góc FT', 'TB góc H1', 'TB thẻ quy đổi'], rows), '']
    L += ['### 11. Mục thiếu (đã thử nguồn, có lý do)', bang(['Trường', 'Lý do'], [[x.get('muc'), x.get('ly_do')] for x in m.get('thieu') or []]), '']
    return '\n'.join(L)


def bao_cao(p):
    d = json.loads(Path(p).read_text(encoding='utf-8'))
    loi = kiem_goi(d, Path(p).name)
    head = [f"# Báo cáo gói Anti – {d['giai']} ngày {d['ngay']} ({d['giai_doan']})", '',
            f"- Tệp: `{Path(p).name}` • khuôn {d.get('khuon')} • chụp {d.get('thu_luc')}",
            f"- Cổng C33: {'ĐẠT 0 lỗi' if not loi else 'CHƯA ĐẠT – ' + '; '.join(loi)}", '']
    return '\n'.join(head + [tran_md(d, m) for m in d.get('tran') or []])


if __name__ == '__main__':
    Path(sys.argv[2]).write_text(bao_cao(sys.argv[1]), encoding='utf-8')
    print('Đã xuất', sys.argv[2])
