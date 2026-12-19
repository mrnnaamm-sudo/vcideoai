"""A1 mục 9(g): ghi chú thay đổi tier/Ưu tiên/TOP dưới phần kèo Ưu tiên (Nam 05/12).

Mỗi lượt phân tích lại/chốt: so tier (AW) và nhãn Ưu tiên/TOP (đầu AY) đang có trên Sheet với kế hoạch.
Có thay đổi → thêm một ghi chú ô (note, không ghi giá trị để không chặn khối công thức A5) vào ô tiêu đề
'2 KÈO / HƯỚNG ƯU TIÊN MỖI TRẬN' của khung hiển thị khi B1 = ngày của lượt.
Vị trí tiêu đề theo khung chuẩn: dòng 15 + 2 × số kèo trong danh sách ngày + max(số nhãn TOP, 1)."""
import re

from khuon.giai import GIAI
from khuon.dinh_danh import HET_KEO
from khuon.ke_hoach import equal_cell

NHAN = re.compile(r'^((?:Ưu tiên \d|★ TOP \d khung \d{1,2}:\d{2})(?: • )?)+')
LY_DO = re.compile(r'(hạ theo [^•]+|Mục 9: [^•]+|Mục 8: [^•]+|Mục 0\(l\) • [^•]+)')


def nhan(ay):
    m = NHAN.match(str(ay or ''))
    return m.group(0).strip(' •') if m else ''


def dong_tieu_de(so_keo, so_top):
    return 15 + 2*so_keo + max(so_top, 1)


def _ten(ay):
    phan = NHAN.sub('', str(ay or '')).split(' • ')
    return next((x.split(' @', 1)[0] for x in phan if ' @' in x), phan[0])


def _ly_do_ev(ay):
    """Lý do dự phòng (11/12): khi AY không có câu 'Mục 8/9/hạ theo', ghi EV mới + câu nhận định ngay sau kỳ vọng
    (vd 'EV +1,4% • EV dưới 2% sau khi co mẫu về thị trường', 'EV +5,7% • kèo thẻ RR riêng (mục 29)')."""
    phan = [x.strip() for x in str(ay or '').split(' • ')]
    ev = next((x.split(' (', 1)[0] for x in phan if x.startswith('EV ')), None)
    i = next((k for k, x in enumerate(phan) if x.startswith('kỳ vọng')), None)
    nd = phan[i + 1] if i is not None and i + 1 < len(phan) and not re.match(r'^(C\+?|B|A|tier |Mục )', phan[i + 1]) else None
    return [x for x in (ev, nd) if x]


DAU_GHI_CHU = ('Thay đổi tier', 'Ghi chú thay đổi tier', 'Theo dõi ĐANG THỬ')
GIOI_HAN_GHI_CHU = 20000   # 19/12: nâng từ 8.000 (J1 chạm trần); phần vượt được lưu nguyên văn ở LUU_GHI_CHU, không mất lịch sử
from pathlib import Path as _Path
LUU_GHI_CHU = _Path(__file__).resolve().parents[1] / 'results' / 'ghi_chu_9g_luu'


def luu_phan_cu(ma, text, thu_muc=None):
    """Mục 9(g) giữ lịch sử: phần ghi chú bị đẩy khỏi ô C1 được nối vào results/ghi_chu_9g_luu/<giải>.txt (không trùng)."""
    d = _Path(thu_muc) if thu_muc else LUU_GHI_CHU
    d.mkdir(parents=True, exist_ok=True)
    p = d / f'{ma}.txt'
    cu = p.read_text(encoding='utf-8') if p.exists() else ''
    if text.strip() and text.strip() not in cu:
        p.write_text(text.strip() + ('\n\n' + cu if cu else '\n'), encoding='utf-8')
    return p


def la_ghi_chu_9g(text):
    return str(text or '').lstrip().startswith(DAU_GHI_CHU)


def ke_hoach(cells_truoc, cells_sau, ngay_serial, ma, dong, ngay_txt, notes_cu=None, them=(), thu_muc_luu=None):
    """cells_*: {ô: giá trị} của tab; dong: các dòng kèo của lượt; notes_cu: {ô cột A: ghi chú} đọc từ Sheet
    (None = bản đọc cũ không có ghi chú → chỉ ghi phần mới). Ghi chú 9(g) GHIM THEO KHỐI: luôn đặt ở ô tiêu đề
    '2 KÈO / HƯỚNG ƯU TIÊN' hiện tại của ngày; lịch sử cũ (mọi ghi chú 9(g) ở cột A) được NỐI sau phần mới, ô cũ
    lệch vị trí được xóa ghi chú. them: dòng theo dõi ĐANG THỬ mục 36 (Shadow, lý do đổi tier, nhãn giá) – nối sau
    phần 9(g) của lượt. Trả danh sách mục ghi chú (có thể rỗng)."""
    cf = GIAI[ma]; col = cf['cot']
    dong_doi = []
    for r in sorted(dong):
        cu_t, moi_t = cells_truoc.get(f"{col['tier']}{r}"), cells_sau.get(f"{col['tier']}{r}")
        cu_ay, moi_ay = cells_truoc.get(f"{col['ket_luan']}{r}"), cells_sau.get(f"{col['ket_luan']}{r}")
        if cu_t in ('', None):
            continue   # dòng mới phân tích lần đầu: không phải thay đổi
        cu_n, moi_n = nhan(cu_ay), nhan(moi_ay)
        if equal_cell(cu_t, moi_t) and cu_n == moi_n:
            continue
        tran = str(cells_sau.get(f"{col['tran']}{r}") or '').replace(' (Nhà)', '').replace(' (Khách)', '')
        phan = [f"tier {cu_t} → {moi_t}" if not equal_cell(cu_t, moi_t) else f"giữ tier {moi_t}"]
        if cu_n != moi_n:
            phan.append(f"{cu_n or 'không nhãn'} → {moi_n or 'bỏ nhãn'}")
        ly_do = LY_DO.findall(str(moi_ay or '')) or _ly_do_ev(moi_ay)
        dong_doi.append(f"• {tran}: {_ten(moi_ay)} – {'; '.join(phan)}" + (f" ({'; '.join(x.strip() for x in ly_do[:2])})" if ly_do else ''))
    cu = {c: v for c, v in (notes_cu or {}).items() if c not in ('A1', 'B1') and la_ghi_chu_9g(v)}
    if not dong_doi and not cu and not them:
        return []
    so_keo = sum(1 for r in range(150, HET_KEO+1) if equal_cell(cells_sau.get(f"{col['danh_sach']}{r}"), ngay_serial))
    so_top = sum(1 for r in range(150, HET_KEO+1)
                 if equal_cell(cells_sau.get(f"{col['danh_sach']}{r}"), ngay_serial)
                 and '★ TOP' in nhan(cells_sau.get(f"{col['ket_luan']}{r}")))
    o = 'C1'   # mục 9(g): ô cố định, không phụ thuộc ngày chọn ở B1 (khối hiển thị dịch dòng theo ngày)
    moi = f"Thay đổi tier/Ưu tiên/TOP ngày {ngay_txt} (mục 9g):\n" + '\n'.join(dong_doi) if dong_doi else ''
    if them:
        from rules.thu_36 import TIEU_DE_C1
        moi = '\n'.join(filter(None, (moi, f"{TIEU_DE_C1} ngày {ngay_txt}:", *dict.fromkeys(them))))
    # Ghi chú cũ đã chứa đúng phần mới (chạy lại kế hoạch) → không nối trùng.
    phan = [moi] if moi and not any(moi in str(v) for v in cu.values()) else []
    for c in sorted(cu, key=lambda c: (c != o, int(c[1:]))):  # C1 (lịch sử hiện có) trước, rồi cột A theo dòng
        if not any(cu[c].strip() in x for x in phan):
            phan.append(cu[c].strip())
    gia_tri = '\n\n'.join(phan)
    if len(gia_tri) > GIOI_HAN_GHI_CHU:   # phần cũ nhất (cuối ô) lưu nguyên văn vào hồ sơ trước khi cắt
        duoi = '\n\n… lịch sử cũ hơn lưu ở hồ sơ ghi_chu_9g_luu'
        giu = GIOI_HAN_GHI_CHU - len(duoi)
        luu_phan_cu(ma, gia_tri[giu:], thu_muc_luu)
        gia_tri = gia_tri[:giu] + duoi
    out = [] if gia_tri == str(cu.get(o, '')).strip() else [dict(tab=cf['tab'], cell=o, field='note', value=gia_tri)]
    return out + [dict(tab=cf['tab'], cell=c, field='note', value='') for c in sorted(cu) if c != o]
