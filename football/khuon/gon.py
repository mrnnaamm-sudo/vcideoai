"""MỤC 32 – TRÌNH BÀY TINH GỌN (người dùng 04/12/2026 23:20, mọi tab):
Sheet chỉ ghi dữ liệu chính – không tên nguồn, link, tên trang, mã HTTP, 'đã thử'. Hồ sơ nguồn đầy đủ lưu trong
engine/sheet_engine (khóa nguon_chi_tiet, fotmob, nguon_muc, price_src) để cổng chặn kiểm. Đội hình: sơ đồ + tên
trụ cột vắng/nghi ngờ/có thể dự bị, không liệt kê cả 11 người. Mỗi ô có giới hạn độ dài (GIOI_HAN)."""
import difflib
import re
import unicodedata
from datetime import datetime, timedelta, timezone

# Giới hạn ký tự mỗi ô (C32.2). AV dòng chấp bàn chứa thêm H2H + mục 7 + mục 23 nên rộng hơn.
GIOI_HAN = {'AU': 300, 'AV_hc': 1600, 'AV': 450, 'AX': 40, 'AY': 1100, 'BK': 600, 'BL': 900}
# Dấu hiệu nguồn/link không được xuất hiện trên Sheet (C32.1)
_NGUON = re.compile(r'https?://|www\.|\.com\b|\.jp\b|\(đã thử|\bAPI \d{3}\b|\bArcadia\b|\bOdds API\b'
                    r'|\bFotMob\b|\bESPN\b|\bPinnacle\b|\bPitchLab|\bTransfermarkt\b|\bClubElo\b|\bSports Mole\b'
                    r'|\bJ\.League\b|nguồn bổ sung|\(nguồn ')
_VN = timezone(timedelta(hours=7))
TRU_COT_TOI_DA = 4
_CHU_LA = str.maketrans({'ø': 'o', 'ł': 'l', 'đ': 'd', 'ı': 'i', 'ß': 'ss', 'æ': 'ae'})   # chữ NFKD không tách được


def loi_nguon(text):
    m = _NGUON.search(str(text or ''))
    return m[0] if m else None


def gio_vn(stamp):
    m = re.search(r'(\d{4}-\d\d-\d\dT\d\d:\d\d(?::\d\d)?(?:\.\d+)?(?:Z|[+-]\d\d:\d\d)?)', str(stamp or ''))
    if not m:
        return None
    t = datetime.fromisoformat(m[1].replace('Z', '+00:00'))
    t = t if t.tzinfo else t.replace(tzinfo=timezone.utc)
    return t.astimezone(_VN).strftime('%H:%M %d/%m')


MO_RONG = ('btts', 'tgn', 'tgk', 'hc_h1', 'tot_h1')   # rules.keo_mo_rong.MA


def ax(b):
    """Cột AX: chỉ thời điểm giá (dữ liệu chính), không tên nguồn."""
    s = b['s']
    if not s.get('odds'):
        return 'Chờ giá'
    # Giá Pinnacle máy: chấp/tài xỉu bàn và 5 kèo mở rộng mục 39 (btts, tgn, tgk, hc_h1, tot_h1 – Arcadia).
    if str(b.get('price_src') or '').startswith('Pinnacle') and (b['mk'] in ('hc', 'tot') or b['mk'] in MO_RONG):
        gio = gio_vn(b.get('price_src'))
        return f'Giá lúc {gio}' if gio else 'Giá sát giờ (thiếu giờ chụp)'
    if str(b.get('price_src') or '').startswith('Anti'):
        gio = gio_vn(b.get('price_src'))
        return f'Giá lúc {gio}' if gio else 'Giá sát giờ (thiếu giờ chụp)'
    return 'Giá người dùng gửi'


def tru_cot(raw):
    """Cầu thủ quan trọng = đội hình mạnh nhất từ 10 trận mẫu + 6 chỉ số cao nhất (mục 27a)."""
    if not raw:
        return None
    return list(dict.fromkeys([*(raw.get('best') or ()), *(raw.get('key') or ())]))


def _ds(names, quan_trong):
    if quan_trong is None:
        chinh, phu = list(names), []
    else:
        chinh = [n for n in names if n in quan_trong]
        phu = [n for n in names if n not in quan_trong]
    them = len(chinh) - TRU_COT_TOI_DA if len(chinh) > TRU_COT_TOI_DA else 0
    txt = ', '.join(chinh[:TRU_COT_TOI_DA]) + (f' +{them}' if them else '')
    if phu:
        txt = (txt + ' ' if txt else 'không trụ cột ') + f'(+{len(phu)} ít ra sân)'
    return txt or 'không'


def du_bi(raw, ll):
    """Trụ cột có thể bị thay ra: có trong đội hình mạnh nhất nhưng không ở XI dự kiến/giả định, không vắng."""
    if not raw:
        return []
    vang = {n for st in ('out',) for r in ((ll or {}).get('players') or {}).get(st, ()) for n in [r['name'], *(r.get('ten_goc') or ())]}
    fm = raw.get('fm_names') or ()
    xi = fm if len(fm) == 11 else ((ll or {}).get('xi') or {}).get('players') or ()
    if not xi:                                           # A1 32(c): chưa có XI dự kiến → không suy 'có thể dự bị' từ mô phỏng
        return []
    import lineup as LU                                  # tên XI nguồn ngoài có thể viết khác (mục 27, 11/12)
    co = lambda p, ds: p in ds or LU.tim_cau_thu(list(ds), {0: {'name': p}}) is not None or LU.khop_ten(p, {i: {'name': n} for i, n in enumerate(ds)}) is not None
    return [p for p in raw.get('best') or () if not co(p, xi) and not co(p, vang)]


def luc_luong(nm, ll, raw):
    """Mục 7 gọn: sơ đồ + trụ cột chấn thương/treo giò/nghi ngờ + trụ cột có thể dự bị."""
    if not ll:
        return f'{nm}: thiếu dữ liệu – chưa nhận được tin lực lượng'
    qt = tru_cot(raw)
    by = ll.get('players') or {}
    nhom = {'injury': [], 'suspension': [], 'doubt': []}
    for st in ('out', 'unknown'):
        for rec in by.get(st, ()):
            ten = rec['name']
            if qt:                                       # ghép tên vắng (bí danh, tên gọi tắt) với trụ cột trong mẫu (19/12)
                import lineup as LU
                i = LU.tim_cau_thu([ten, *(rec.get('ten_goc') or ())], {k: {'name': n} for k, n in enumerate(qt)})
                ten = qt[i] if i is not None else ten
            for reason in dict.fromkeys(e['reason'] for e in rec.get('evidence', ()) if e['reason'] in nhom):
                nhom[reason].append(ten)
    thieu = set(ll.get('nhom_thieu') or ())
    parts = []
    so_do = ll.get('so_do') or (raw and '-'.join(str(raw['shape'][g]) for g in ('DEF', 'MID', 'FWD')
                                                if isinstance(raw.get('shape'), dict)))
    for key, label in (('injury', 'chấn thương'), ('suspension', 'treo giò'), ('doubt', 'nghi ngờ')):
        if label in thieu and not nhom[key]:
            parts.append(f'{label}: thiếu dữ liệu – chưa xác nhận đủ danh sách')
        else:
            parts.append(f'{label}: {_ds(nhom[key], qt)}')
    xi = ll.get('xi') or {}
    loai = 'chính thức' if xi.get('kind') == 'standard' else 'dự kiến' if xi else None
    if loai:
        db = du_bi(raw, ll)
        parts.append(f"đội hình {loai} {so_do or ''}".rstrip() + (f", trụ cột có thể dự bị: {', '.join(db[:TRU_COT_TOI_DA])}" if db else ''))
    else:
        parts.append('đội hình: thiếu dữ liệu – chưa có đội hình dự kiến/chính thức'
                     + (f' (sơ đồ quen dùng {so_do})' if so_do else ''))
    return f'{nm}: ' + ' • '.join(parts)


# C32.2: cụm chữ dài trong AY được rút khi ô vượt giới hạn (giữ nguyên ý, không bỏ mục kiểm)
_RUT_AY = ((' – chưa có giá đối chứng/cặp giá trước và sau', ''), (' (ngưỡng phản bác 0,95)', ''),
           ('nguy cơ xoay tua, điểm cộng cho cửa đối thủ', 'nguy cơ xoay tua, cộng cửa đối thủ'),
           ('Champions League', 'C1'), ('Europa League', 'EL'), ('đội hình giả định phản bác', 'đội hình phản bác'),
           ('H2H không có trận đủ điều kiện trong 5 năm', 'H2H 5 năm không có trận đủ điều kiện'),
           (' – lưu ý ', ' '), ('KHÔNG VÀO Ưu tiên/TOP (trận không có A/B)', 'KHÔNG VÀO (trận không có A/B)'))


def rut_gon_ay(text, cap=None):
    cap = cap or GIOI_HAN['AY']
    for a, b in _RUT_AY:
        if len(text) <= cap:
            break
        text = text.replace(a, b)
    if len(text) > cap:   # mục 34(e): bỏ lựa chọn gỡ phụ '(hoặc …)', giữ kèo gỡ chính và cách đi live
        text = re.sub(r"( • gỡ: [^•]*?) \(hoặc [^)]*\)", r"\1", text)
    if len(text) > cap:   # rồi bỏ góc TB trong bằng chứng mục 34
        text = re.sub(r"(⚡ GIẢ ĐỊNH NỔ SỚM \(mục 34\)[^•]*• [^•]*?), góc TB [\d,]+–[\d,]+", r"\1", text)
    if len(text) > cap:   # cuối cùng rút câu kịch bản mục 34
        text = text.replace(" → lui về giữ tỉ số, góc yếu •", " → góc yếu •")
    if len(text) > cap:   # mục 34(h)(6): bỏ bằng chứng mẫu, giữ kịch bản, kèo gỡ và cách đi live
        text = re.sub(r"(⚡ KÈO CHẾT SỚM \(mục 34h\)[^•]*?) • mẫu chết rõ [^•]*?(?= • )", r"\1", text)
    if len(text) > cap:
        text = text.replace(", tiền ½ kèo gốc (≤ kèo gốc) •", ", tiền ½ kèo gốc •")
    # 19/12 (BL Bayern – Bremen chấp góc 1.286 ký tự). KHÔNG gom/đổi cụm 'Đã kiểm quy chuẩn' (cổng 0(j)/C31/C07/C23/C27
    # đọc nguyên văn) và KHÔNG bỏ 'Mục 31: H2H' (cổng C31 đòi AV/AY cùng nội dung H2H).
    if len(text) > cap:   # mục 37(a): chi tiết đánh giá sâu nằm ở tin báo chốt; ô chỉ giữ cờ + người vắng
        text = text.replace(' – đánh giá chi tiết vai trò người vắng, người thay, hướng tấn công cánh trước khi giữ tier', '')
    if len(text) > cap:
        text = text.replace('khớp mô phỏng ', 'khớp ').replace(' → thận trọng', '')
    if len(text) > cap:   # bỏ dòng thử nghiệm mục 8 (a)(b) – chỉ để theo dõi, không ảnh hưởng tier
        text = re.sub(r" • \[Thử mục 8 \(a\)\(b\); tier cách cũ: [^\]]*\]", '', text)
    for muc in (r'Mục 16\(c1\)\(d\): [^•]*', r'Mục 23\(a\): [^•]*', r'Mục 27: đội hình ủng hộ [^•]*',
                r'Mục 14\(2\): cửa dưới [^•]*'):
        if len(text) <= cap:   # cuối cùng bỏ ghi chú phụ (dữ kiện bổ sung, không xếp tier); bước kiểm vẫn còn ở cụm 'Đã kiểm'
            break
        text = re.sub(r' • ' + muc + r'(?= • |\.$)', '', text, count=1)
    return text


def ho(name):
    """Tên gọn của cầu thủ (mục 32): họ/tên cuối, giữ tiền tố 'ter/van/de…'."""
    w = str(name).split()
    if len(w) >= 3 and w[-2].lower() in ('ter', 'van', 'de', 'da', 'di', 'von', 'der', 'den', 'la', 'le', 'dos', 'del'):
        return ' '.join(w[-2:])
    return w[-1] if w else str(name)


def _ds_xi(ten, toi_da=None):
    """Danh sách tên gọn; toi_da → chỉ ghi toi_da tên đầu và số người còn lại."""
    if toi_da is None or len(ten) <= toi_da:
        return ', '.join(ten) or '–'
    return ', '.join(ten[:toi_da]) + f' +{len(ten) - toi_da}'


def doi_chieu_xi(r, ngan=False, toi_da=None):
    """Mục 27(f) gọn: % khớp XI chính thức với đội hình mô phỏng + trụ cột lệch (thận trọng).
    ngan=True (cột AY): chỉ % khớp + số trụ cột lệch; chi tiết vào/ra ghi ở BK bằng tên gọn."""
    off, mine = r.get('fm_names') or [], r.get('mine') or []
    same = len(set(off) & set(mine))
    vao = [ho(p) for p in off if p not in mine]
    ra = [ho(p) for p in mine if p not in off]
    lech = key_lech(r)
    txt = f"khớp mô phỏng {same}/11 ({round(same*100/11)}%)"
    if ngan:
        return txt + (f" • ⚠ lệch {len(lech)} trụ cột → thận trọng" if lech else '')
    if vao or ra:
        txt += f", vào {_ds_xi(vao, toi_da)}, ra {_ds_xi(ra, toi_da)}"
    if lech:
        nhom = {}
        for x in lech:
            kieu = 'dự bị' if x.endswith(' dự bị') else 'đá chính'
            nhom.setdefault(kieu, []).append(ho(x[:-len(kieu) - 1]))
        txt += ' • ⚠ lệch trụ cột: ' + '; '.join(', '.join(v) + ' ' + k for k, v in nhom.items()) + ' → thận trọng'
    return txt


def _tu_ten(name):
    text = unicodedata.normalize('NFKD', str(name).casefold().translate(_CHU_LA))
    return re.findall(r'[a-z0-9]+', ''.join(c for c in text if not unicodedata.combining(c)))


def _cung_nguoi(a, b):
    """Hai cách viết tên của một cầu thủ trong cùng đội: trùng họ (từ cuối ≥ 4 ký tự, vd Joe/Joseph Scally), tên này
    chứa trọn tên kia, tên gọi tắt là tiền tố (Chupe ~ Chupete) hoặc sai chính tả nhỏ (Ishihara ~ Ishikara)."""
    x, y = _tu_ten(a), _tu_ten(b)
    if not x or not y:
        return False
    if set(x) <= set(y) or set(y) <= set(x) or x[-1] == y[-1] and len(x[-1]) >= 4:
        return True
    if len(x) == len(y) == 1 and min(len(x[0]), len(y[0])) >= 4 and (x[0].startswith(y[0]) or y[0].startswith(x[0])):
        return True
    return difflib.SequenceMatcher(None, ' '.join(x), ' '.join(y)).ratio() >= 0.85


def _ghep_xi_thieu(fm, ten, mine):
    """Tên trong đội hình mô phỏng ứng với những người đá chính chưa ghép được vào mẫu (ghép 1–1, tên trùng hẳn trước)."""
    def bo(ds, con):
        for hop in (lambda a, b: _tu_ten(a) == _tu_ten(b), _cung_nguoi):
            for a in list(ds):
                b = next((q for q in con if hop(a, q)), None)
                if b is not None:
                    ds.remove(a)
                    con.remove(b)
                    yield b
    la = list(ten)
    list(bo(la, list(fm)))
    return set(bo(la, [p for p in mine if p not in fm]))


def xi_chot(r):
    """Mục 37(a) (Nam 15/12 18:13, lượt chốt T−20): so XI chính thức với đội hình mô phỏng lúc phân tích.
    Trả dict(khop=số người trùng /11, vang_tc=[chủ lực (trụ cột mục 27a) hàng công vắng: tiền đạo FotMob hoặc
    thường đá tuyến tấn công], vang_canh=[trong đó người thường đá cánh tấn công]) hoặc None khi chưa có XI chính thức
    đủ 11 người hoặc không có đội hình mô phỏng. Người đá chính không ghép được vào mẫu (tên viết khác, cầu thủ mới)
    được đối chiếu tên với đội hình mô phỏng; không trùng ai thì tính là lệch, không bỏ trống % khớp (Nam 22/12)."""
    if not r or r.get('fm_pred_type') != 'standard' or not r.get('mine'):
        return None
    fm, ten = list(r.get('fm_names') or ()), list(r.get('xi_nguon_names') or ())
    if len(fm) != 11 and len(set(ten)) != 11:
        return None
    mine, pos, vai = list(r['mine']), r.get('pos') or {}, r.get('vai') or {}
    off = set(fm) if len(fm) == 11 else set(fm) | _ghep_xi_thieu(fm, ten, mine)
    cl = set(tru_cot(r) or ())
    vang = [p for p in mine if p not in off and p in cl and (pos.get(p) == 'FWD' or vai.get(p) in ('tc', 'canh'))]
    return dict(khop=len(off & set(mine)), vang_tc=vang, vang_canh=[p for p in vang if vai.get(p) == 'canh'])


def key_lech(r):
    """Trụ cột mô phỏng đá chính nhưng chính thức dự bị, hoặc ngược lại."""
    if not r or r.get('fm_pred_type') != 'standard' or len(r.get('fm_names') or ()) != 11:
        return []
    qt = set(tru_cot(r) or ())
    off, mine = set(r['fm_names']), set(r.get('mine') or ())
    return ([f'{p} dự bị' for p in r['mine'] if p in qt and p not in off]
            + [f'{p} đá chính' for p in r['fm_names'] if p in qt and p not in mine])


_LICH = ((r'\(suy từ BXH(?: ESPN)?: ', '('), (r'kém đầu bảng (\d+) điểm', r'kém đầu \1đ'),
         (r'([+-]?\d+) điểm so với mốc suất đi tiếp/châu lục', r'\1đ so suất châu lục/đi tiếp'),
         (r'([+-]?\d+) điểm so với mốc xuống hạng', r'\1đ so nhóm xuống hạng'),
         (r', còn (\d+) trận theo lịch mùa', r', còn \1 trận'),
         (r'\(c\) chưa có căn cứ gắn cờ hết động lực', '(c) không cờ hết động lực'))


def muc_tieu_gon(goal, muc=0):
    """C32.2 (11/12): chữ mục tiêu (mục 23) trong ô AV rút gọn dần – muc 0 giữ nguyên; 1 cắt ở dấu ';' đầu, ≤ 160 ký tự;
    2 giữ ý chính trước ' – ', ≤ 90 ký tự; 3 ≤ 50 ký tự. Hồ sơ bộ máy vẫn giữ bản đầy đủ."""
    goal = str(goal or '')
    if muc <= 0:
        return goal
    if muc >= 2 and ' – ' in goal and not goal.startswith('thiếu dữ liệu'):
        goal = goal.split(' – ', 1)[0]
    goal = goal.split(';', 1)[0].strip()
    cap = (160, 90, 50)[min(muc, 3) - 1]
    if len(goal) > cap:
        goal = goal[:cap - 1].rsplit(' ', 1)[0].rstrip(',;– ') + '…'
    return goal


def lich(text):
    """Mục 23 gọn (chỉ chữ hiển thị; hồ sơ giữ nguyên)."""
    for a, b in _LICH:
        text = re.sub(a, b, text)
    return text


def thieu(values):
    """Phong độ (mục 32): chỉ giữ ghi chú 'x thiếu – chưa công bố', bỏ tên nguồn."""
    out = []
    for v in values:
        v = str(v or '')
        if ' thiếu' in v or v.startswith('thiếu'):
            nhan = v.split(' – ', 1)[0].split(':', 1)[0].strip()
            nhan = nhan if ' thiếu' in nhan or nhan.startswith('thiếu') else nhan + ' thiếu'
            ly_do = v.split(' – ', 1)[1].strip() if ' – ' in v else ''
            out.append(f"{nhan} – {ly_do if ly_do and not loi_nguon(ly_do) else 'chưa công bố'}")
    return list(dict.fromkeys(out))


def pham_vi_trong_tai(source, ryc):
    """Khối trọng tài (mục 32): cột 'Phạm vi mẫu' thay cho nguồn."""
    import re as _re
    m = _re.search(r'mùa ([^,•]+), qua ([^•]+)', str(source or ''))
    if m:
        return f'mùa {m[1].strip()}, qua {m[2].strip()}'
    return '12 tháng' if ryc is not None else '–'


def bl_gon(bl, cs_txt):
    """Mục 32(b) – ô BL (lối đá) quá GIOI_HAN: bỏ phần 'Cờ: …' trong hồ sơ lối đá (cờ đã nêu ở kết luận
    'kèo đang chọn … → cờ lối đá'), còn dài thì cắt phần mô tả, luôn giữ kết luận ở cuối."""
    cap = GIOI_HAN['BL']
    bl = str(bl or '')
    if len(bl) <= cap or not cs_txt or cs_txt not in bl:
        return bl
    i = cs_txt.find(' | Cờ: ')
    ngan = cs_txt[:i] if i >= 0 else cs_txt
    bl = bl.replace(cs_txt, ngan, 1)
    if len(bl) > cap:
        du = len(bl) - cap + 1
        bl = bl.replace(ngan, ngan[:max(0, len(ngan) - du)].rstrip() + '…', 1)
    return bl
