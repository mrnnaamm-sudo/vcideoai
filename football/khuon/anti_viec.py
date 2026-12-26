"""VIỆC CHẠY ĐỀU CỦA ANTI (Nam 23/12/2026, mọi tab) – ngoài gói dữ liệu anti.py. KHÔNG đổi tier, RR, Sheet, A1.

  python3 -B khuon/anti_viec.py cheo --ngay 2026-12-26 [--tran 'PL:Arsenal,...']
      Kiểm chéo kết quả (lượt chấm, SAU ket_qua.py, TRƯỚC khi gửi luồng 03): Anti tìm nguồn ngoài FotMob, máy so.
  python3 -B khuon/anti_viec.py so_lieu --tu 2027-01-02 --den 2027-01-06   # cả 9 giải; thêm --giai PL,LL nếu chỉ cần vài giải
      Trước mỗi vòng của mọi giải: trọng tài mùa này, phân công, Elo các đội sắp đá.
  python3 -B khuon/anti_viec.py soi --ngay 2026-12-26 [--tran ...]
      ĐANG THỬ: soi ngược kèo A/B (sau lượt phân tích). Mỗi trận chọn MỘT kèo nguy nhất. Chỉ ghi để đo.
  python3 -B khuon/anti_viec.py cham_soi --ngay 2026-12-26     chấm sổ soi (sau ket_qua.py)
  python3 -B khuon/anti_viec.py bao_cao                        cộng dồn sổ soi

Chống làm hời hợt (Nam 23/12): máy ĐẾM số lần search_web Anti thật sự gọi (đọc từ luồng sự kiện của agy, không tin lời
khai) và soi ô trống, thiếu câu trích. Chưa đủ → trả lại đúng chỗ thiếu trong cùng hội thoại, tối đa VONG vòng.
Số Anti tìm khác số máy → Anti phải kiểm lại bằng nguồn khác, KHÔNG được báo cho nó biết số của máy.
Anti làm trong thư mục tạm riêng (không thấy kết quả đã chấm). Không chạy cùng lúc với `anti.py chay` trên một máy:
anti.py nối tiếp hội thoại gần nhất (-c)."""
import argparse
import datetime as dt
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from khuon import espn, fotmob as FM, nap                                 # noqa: E402
from khuon.anti import CO_AGY                                          # noqa: E402
from khuon.dinh_danh import doi_key                                    # noqa: E402
from khuon.giai import GIAI                                            # noqa: E402

VN = dt.timezone(dt.timedelta(hours=7))
SO = ROOT / 'results/anti_viec'
VONG = 3                # số vòng tối đa, kể cả vòng đầu
PHUT = 9                # phút tối đa mỗi vòng
NHOM = 4                # số trận mỗi hội thoại
TIM = dict(cheo=12, soi=15, so_lieu=25)      # số lần tìm tối thiểu: mỗi trận (cheo, soi), mỗi giải (so_lieu)
THUA = ('Thua', 'Thua nửa')

LUAT = """
LỆNH BẮT BUỘC, KHÔNG ĐƯỢC LÀM QUA LOA:
- Máy đếm số lần bạn thật sự gọi search_web. Tối thiểu {n} lần, mỗi lần một câu tìm KHÁC nhau. Thiếu là bị trả lại làm tiếp.
- Chưa thấy số thì chưa được dừng: đổi trang, đổi ngôn ngữ (Anh, Tây Ban Nha, Đức, Ý, Bồ, Trung, Việt), đổi cách hỏi, tìm tường thuật từng phút rồi tự ĐẾM. Chỉ được để null sau khi đã thử hết các hướng, và phải ghi đủ các câu đã tìm vào thieu.
- KHÔNG BỊA để lấp chỗ trống. Mỗi con số, mỗi tin phải có câu trích thật thấy trong kết quả tìm, tên trang và ngày. Tự kiểm lại bằng nguồn độc lập thứ hai trước khi chốt; hai nguồn lệch thì ghi mau_thuan.
- Chỉ dùng search_web và công cụ ghi tệp. KHÔNG chạy shell (bị chặn, hỏng cả lượt), không gọi subagent, không đọc tệp ngoài thư mục hiện tại.
- Giờ hiện tại: {gio} giờ Việt Nam. Ghi JSON hợp lệ vào {tep}, đúng khuôn:
{khuon}
"""


class LoiAnti(Exception):
    pass


def lay_dem(lines):
    """Từ luồng stream-json của agy: (mã hội thoại, tập câu đã tìm xong, trạng thái cuối)."""
    ma, cau, tt = None, set(), None
    for ln in lines:
        try:
            e = json.loads(ln)
        except ValueError:
            continue
        ma = ma or e.get('conversation_id')
        s = e.get('step_update') or {}
        if s.get('tool_name') == 'search_web' and s.get('state') == 'DONE':
            q = ((s.get('tool_info') or {}).get('parameters') or {}).get('query')
            if q:
                cau.add(' '.join(q.lower().split()))
        if e.get('event') == 'result':
            tt = (e.get('result') or {}).get('status')
    return ma, cau, tt


def giao(de, khuon, toi_thieu, kiem, goi=None):
    """Giao đề, đếm số lần tìm thật, trả lại tới khi kiem(doc) hết lỗi hoặc hết VONG. → (doc, số lần tìm, lỗi còn lại, số vòng)."""
    goi = goi or _agy
    cho = Path(tempfile.mkdtemp(prefix='anti_viec_'))
    tep = cho / 'ra.json'
    prompt = de + LUAT.format(n=toi_thieu, gio=dt.datetime.now(VN).strftime('%H:%M %d/%m/%Y'), tep=tep, khuon=khuon)
    ma, cau, d, loi, v = None, set(), None, [], 0
    for v in range(1, VONG + 1):
        moi, them, tt = lay_dem(goi(prompt, ma, cho))
        ma = ma or moi
        cau |= them
        if ma is None:
            raise LoiAnti('agy không trả lời (chưa đăng nhập hoặc hết hạn mức) – xem `agy login --status`, `agy usage`')
        try:
            d = json.loads(tep.read_text(encoding='utf-8'))
            loi = kiem(d)
        except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError) as exc:
            d, loi = None, [f'tệp {tep} thiếu hoặc sai khuôn: {exc!r}']
        if len(cau) < toi_thieu:
            loi = [f'mới tìm {len(cau)}/{toi_thieu} câu khác nhau'] + loi
        if not loi:
            break
        prompt = ('BỊ TRẢ LẠI, CHƯA XONG. Máy kiểm thấy:\n- ' + '\n- '.join(loi[:40]) +
                  '\nTìm tiếp ngay bằng các câu tìm MỚI chưa dùng, trang khác, ngôn ngữ khác, làm từng mục một tới khi có số '
                  f'thật, rồi cập nhật {tep}. Không bịa: không có câu trích thật thì giữ null. Không chạy shell.')
    return d, len(cau), loi, v


def _agy(prompt, ma, cwd):
    cmd = ['agy', *(['--conversation', ma] if ma else []), '-p', prompt, *CO_AGY,
           '--print-timeout', f'{PHUT}m', '--output-format', 'stream-json']
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=PHUT * 60 + 60)
    except FileNotFoundError as exc:
        raise LoiAnti('máy chưa có agy') from exc
    except subprocess.TimeoutExpired as exc:
        out = exc.stdout or b''
        return (out.decode('utf-8', 'replace') if isinstance(out, bytes) else out).splitlines()
    return r.stdout.splitlines()


# ------------------------------------------------------------------ chung
def ho_so(ngay):
    p = ROOT / 'results' / f'engine_{ngay[8:10]}-{ngay[5:7]}.json'
    if not p.exists():
        raise LoiAnti(f'chưa có {p.name}')
    return json.loads(p.read_text(encoding='utf-8'))


def cac_tran(rows, chon=None):
    """{mid: {tab, nha, khach, time, fid, keo: [...]}} theo hồ sơ ngày; chon = 'PL:Arsenal,...' (đội nhà)."""
    loc = {tuple(x.strip().split(':', 1)) for x in chon.split(',')} if chon else None
    loc = {(a, doi_key(b)) for a, b in loc} if loc else None
    ra = {}
    for r in rows:
        nha, khach = [re.sub(r'\s*\((Nhà|Khách)\)\s*$', '', x) for x in r['lab'].split(' – ', 1)]
        if loc and (r['tab'], doi_key(nha)) not in loc:
            continue
        ra.setdefault(r['mid'], dict(tab=r['tab'], nha=nha, khach=khach, time=r['time'],
                                     fid=str(r['mid'])[len(r['tab']):], keo=[]))['keo'].append(r)
    return ra


def _luu(ten, d):
    SO.mkdir(parents=True, exist_ok=True)
    p = SO / ten
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    return p


def _cap(v):
    return isinstance(v, list) and len(v) == 2 and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in v)


def _trich(xs, muc):
    return any(muc in str(n.get('muc')) and len(str(n.get('trich') or '')) >= 12 for n in xs or [])


# ------------------------------------------------------------------ việc 2: kiểm chéo kết quả
MUC = (('ht', 'tỉ số hiệp 1'), ('ft', 'tỉ số 90 phút'), ('goc_h1', 'góc hiệp 1'), ('goc_ft', 'góc cả trận'), ('the', 'điểm thẻ'))
KHUON_CHEO = ('{"tran":[{"so":1,"ht":[0,0],"ft":[0,0],"goc_h1":[0,0],"goc_ft":[0,0],'
              '"co_the":true,"the":[{"ten":"","doi":"nha|khach","phut":0,"loai":"vang|vang_thu_hai|do_truc_tiep","tren_san":true}],'
              '"nguon":[{"muc":"ht|ft|goc_h1|goc_ft|the","trang":"","url":"","trich":"","ngay":""}],"mau_thuan":[],'
              '"thieu":[{"muc":"","cau_da_tim":[]}]}]} (cặp số theo thứ tự đội nhà, đội khách; co_the=false khi có nguồn nói trận không có thẻ)')


def diem_the_anti(t):
    """Điểm thẻ từng đội theo A1 mục 12 từ danh sách của Anti; chưa rõ → None."""
    if t.get('co_the') is False:
        return [0, 0]
    if not t.get('the'):
        return None
    d = [0, 0]
    for c in t['the']:
        if c.get('doi') not in ('nha', 'khach') or c.get('loai') not in ('vang', 'vang_thu_hai', 'do_truc_tiep'):
            return None
        if c.get('tren_san') is False:   # phút trên 90 là bù giờ; trận có hiệp phụ thì so_may không so thẻ
            continue
        d[c['doi'] == 'khach'] += 1 if c['loai'] == 'vang' else 2
    return d


def so_may(md):
    """Số của máy (FotMob, cùng nguồn lượt chấm); đá hiệp phụ/luân lưu → chỉ so tỉ số."""
    st = md['header']['status']
    if not st.get('finished'):
        return None
    ngan = ((st.get('reason') or {}).get('short') or 'FT').upper()
    phu = ngan in ('AET', 'ET') or 'PEN' in ngan
    ft = nap.ty_so_ky(md, 90) if phu else tuple(int(x) for x in st['scoreStr'].split(' - '))
    r = dict(ht=nap.ty_so_ky(md, 45), ft=ft, goc_h1=None, goc_ft=None, the=None)
    if not phu:
        for k, ky in (('goc_h1', 'FirstHalf'), ('goc_ft', 'All')):
            r[k] = nap._pair((nap.stats_of(md['content'], ky) or {}).get('corners'))
        t = nap.the_su_kien(md)
        r['the'] = [t[0][i] + 2 * t[1][i] for i in (0, 1)] if t else None
    return {k: [int(x) for x in v] if v else None for k, v in r.items()}


def so_sanh(anti, may):
    a = dict(anti, the=diem_the_anti(anti))
    ra = {}
    for k, _ in MUC:
        x, y = a.get(k), may.get(k)
        ra[k] = 'máy thiếu' if y is None else 'Anti thiếu' if not _cap(x) else 'khớp' if [int(i) for i in x] == y else 'LỆCH'
    return ra


def kiem_cheo(d, ds, may):
    """Lỗi để trả lại Anti: ô trống, thiếu trích, số lệch máy (không nói số của máy)."""
    loi = []
    co = {t.get('so'): t for t in d['tran']}
    for i, m in enumerate(ds, 1):
        ten = f"trận {i} {m['nha']} – {m['khach']}"
        t = co.get(i)
        if not t:
            loi.append(ten + ': chưa làm')
            continue
        ss = so_sanh(t, may[m['fid']])
        for k, nhan in MUC:
            if ss[k] == 'Anti thiếu':
                loi.append(f'{ten}: thiếu {nhan} (tìm tường thuật từng phút rồi đếm)')
            elif ss[k] == 'LỆCH':
                loi.append(f'{ten}: {nhan} cần kiểm lại từ đầu bằng ít nhất 2 nguồn khác nguồn đã dùng')
            elif ss[k] == 'khớp' and not _trich(t.get('nguon'), k):
                loi.append(f'{ten}: {nhan} chưa có câu trích nguồn (muc="{k}")')
    return loi


def cheo(ngay, chon=None, goi=None):
    ds, may = [], {}
    for m in cac_tran(ho_so(ngay), chon).values():
        s = so_may(FM.tran(m['fid'], False))
        if s:
            ds.append(m)
            may[m['fid']] = s
    if not ds:
        print('KIỂM CHÉO: chưa có trận đã đá xong')
        return []
    ra = []
    for j in range(0, len(ds), NHOM):
        nhom = ds[j:j + NHOM]
        de = ('Bạn là người kiểm chéo kết quả bóng đá, nguồn thứ hai độc lập. KHÔNG dùng FotMob. Tìm số THẬT của các trận đã đá xong '
              f'(ngày {ngay}, giờ Việt Nam; giờ địa phương có thể là hôm trước):\n' +
              '\n'.join(f"{i}. {m['nha']} – {m['khach']}, {GIAI[m['tab']]['ten']}, {m['time']}" for i, m in enumerate(nhom, 1)) +
              '\nMỗi trận cần: tỉ số hiệp 1, tỉ số 90 phút, phạt góc hiệp 1 từng đội, phạt góc cả trận từng đội, từng thẻ phạt '
              '(tên, đội, phút, loại; HLV, dự bị, người đã thay ra thì tren_san=false).\n'
              'Góc hiệp 1 hay bị bỏ sót: tìm totalcorner (HT corners), protipster, 365scores, vavel, bài thống kê giờ nghỉ, trang Trung '
              'Quốc kiểu qiumiwu (第1个角球), tường thuật từng phút của Sky Sports, ESPN, BBC, Marca, AS, kicker, Gazzetta, A Bola, '
              'rồi đếm từng quả tới hết bù giờ hiệp 1.')
        d, n, loi, v = giao(de, KHUON_CHEO, TIM['cheo'] * len(nhom), lambda x, n=nhom: kiem_cheo(x, n, may), goi)
        co = {t.get('so'): t for t in (d or {}).get('tran') or []}
        for i, m in enumerate(nhom, 1):
            t = co.get(i) or {}
            ra.append(dict(mid=m['tab'] + m['fid'], tran=f"{m['nha']} – {m['khach']}", tab=m['tab'], so_lan_tim_nhom=n, vong=v,
                           so_sanh=so_sanh(t, may[m['fid']]), may=may[m['fid']], anti=t))
    p = _luu(f'{ngay}_cheo.json', ra)
    for x in ra:
        s = x['so_sanh']
        lech = [f"{nhan} (máy {x['may'][k]}, Anti {diem_the_anti(x['anti']) if k == 'the' else x['anti'].get(k)})"
                for k, nhan in MUC if s[k] == 'LỆCH']
        thieu = [nhan for k, nhan in MUC if s[k] == 'Anti thiếu']
        print(f"KIỂM CHÉO {x['tab']} {x['tran']}: " + ('LỆCH ' + '; '.join(lech) if lech else 'khớp ' +
              f"{sum(v == 'khớp' for v in s.values())}/{len(MUC)} mục") + (f" • Anti chưa tìm ra: {', '.join(thieu)}" if thieu else ''))
    print('Lưu', p.relative_to(ROOT))
    return ra


# ------------------------------------------------------------------ việc 4: trọng tài, phân công, Elo
KHUON_SL = ('{"trong_tai":[{"ten":"tên đầy đủ","tran":0,"vang":0,"do":0,"pen":null,"trang":"","trich":"","tung_tran":[{"ngay":"YYYY-MM-DD","tran":"Đội nhà – Đội khách","vang":0,"do":0}]}],'
            '"phan_cong":[{"tran":"Đội nhà – Đội khách","trong_tai":"tên hoặc Chưa công bố","trang":"","trich":"","ngay":""}],'
            '"elo":[{"doi":"đúng tên trong đề","elo":0,"trich":"","ngay":""}],"thieu":[{"muc":"","cau_da_tim":[]}]}')


def _tu(s):
    s = unicodedata.normalize('NFD', str(s).lower().replace('đ', 'd'))
    return {w for w in re.findall(r'[a-z]+', ''.join(c for c in s if not unicodedata.combining(c))) if len(w) > 2}


# FotMob ghi sai mã trọng tài: {mã sai: mã đúng}. Málaga – Villarreal 17/09/2026 ghi "Miguel Ángel Chua Ortiz", thật là Ortiz Arias.
MA_TT_SAI = {1001083402: 1001071534}


def the_tung_cach(md):
    """Vàng, đỏ của một trận theo năm cách đếm các trang hay dùng: ((vàng, đỏ), ...).
    1. mọi thẻ của cầu thủ, kể cả dự bị, thẻ vàng đầu của người bị 2 vàng vẫn tính; 2. như 1, bỏ dự bị;
    3. thống kê tổng (2 vàng chỉ còn 1 đỏ); 4. như 1, thêm HLV;
    5. như 1, thẻ vàng thứ hai vừa tính vàng vừa tính đỏ (biên bản J.League)."""
    s = nap.stats_of(md['content'], 'All') or {}
    tong = tuple(int(sum(nap._pair(s.get(k)) or (0, 0))) for k in ('yellow_cards', 'red_cards'))
    ev = [e for e in ((md['content'].get('matchFacts') or {}).get('events') or {}).get('events') or [] if e.get('type') == 'Card']
    if not ev:
        return (tong,) * 5

    def dem(bo):
        c = [str(e.get('card')).replace(' ', '').lower() for e in ev
             if (e.get('cardDescription') or {}).get('localizedKey') not in bo]
        return sum(x in nap.THE_VANG for x in c), sum(x in nap.THE_DO for x in c)
    ct = dem(('coach',))
    v2 = sum(str(e.get('card')).replace(' ', '').lower() in ('yellowred', 'secondyellow') for e in ev)
    return ct, dem(nap.THE_NGOAI_SAN), tong, dem(()), (ct[0] + v2, ct[1])


def tt_espn(giai, m):
    """Tên trọng tài từ ESPN khi FotMob bỏ trống; không tìm ra đúng một trận → None."""
    t0 = dt.datetime.fromisoformat(m['status']['utcTime'][:10])
    for lui in (0, 1):   # ngày của ESPN theo giờ Mỹ
        try:
            for e in espn.lich_ngay(giai, (t0 - dt.timedelta(days=lui)).strftime('%Y%m%d')):
                doi = {c['homeAway']: _tu(c['team']['displayName']) for c in e['competitions'][0]['competitors']}
                if all(doi.get(k, set()) & _tu(m[k]['name']) for k in ('home', 'away')):
                    o = (espn.tran(giai, e['id']).get('gameInfo') or {}).get('officials') or []
                    return next((x.get('displayName') or x.get('fullName') for x in o), None)
        except (RuntimeError, KeyError, TypeError, ValueError):
            continue
    return None


def dem_trong_tai(giai):
    """Đếm từ trang trận FotMob mùa này, gộp theo trọng tài: [{ten, tran, vang, do, cach, ds}].
    vang/do = thẻ của cầu thủ; cach = tổng theo từng cách đếm (the_tung_cach); ds = từng trận [ngày, trận, vàng, đỏ]."""
    xong = [m for m in FM.giai(GIAI[giai]['fotmob'])['fixtures']['allMatches']
            if m['status'].get('finished') and not m['status'].get('cancelled')]

    def mot(m):
        try:
            md = FM.tran(str(m['id']))
            R = md['content']['matchFacts']['infoBox'].get('Referee') or {}
            ten = R.get('text') or tt_espn(giai, m)
            ma = MA_TT_SAI.get(R.get('id'), R.get('id'))
            return (ma or ten, None if R.get('id') in MA_TT_SAI else ten, the_tung_cach(md), m) if ten else None
        except (RuntimeError, KeyError, TypeError, ValueError):
            return None
    g = {}
    with ThreadPoolExecutor(6) as ex:
        for x in ex.map(mot, xong):
            if x:
                ma, ten, cach, m = x
                a = g.setdefault(ma, dict(ten=[], tran=0, vang=0, do=0, cach=[[0, 0] for _ in cach], ds=[]))
                a['ten'] += [ten] if ten and ten not in a['ten'] else []
                a['tran'] += 1
                for c, (v, d) in zip(a['cach'], cach):
                    c[0] += v
                    c[1] += d
                a['vang'], a['do'] = a['cach'][0]
                a['ds'].append([m['status']['utcTime'][:10], f"{m['home']['name']} – {m['away']['name']}", *cach[0]])
    return gop_ten(g.values())


def gop_ten(ds):
    """Gộp các dòng cùng người: mọi từ của tên ngắn nằm trong tên dài và chỉ khớp đúng một người."""
    ds = sorted(ds, key=lambda a: -max(len(_tu(t)) for t in a['ten']))
    ra = []
    for a in ds:
        tu = set().union(*map(_tu, a['ten']))
        c = [b for b in ra if len(tu) >= 2 and tu <= set().union(*map(_tu, b['ten']))]
        if len(c) == 1:
            c[0]['ten'] += a['ten']
            for k in ('tran', 'vang', 'do'):
                c[0][k] += a[k]
            if a.get('cach'):
                c[0]['cach'] = [[x + y for x, y in zip(u, v)] for u, v in zip(c[0]['cach'], a['cach'])]
                c[0]['ds'] = c[0]['ds'] + a['ds']
        else:
            ra.append(dict(a, ten=list(a['ten'])))
    return sorted(ra, key=lambda a: -a['tran'])


def tim_ten(ten, ds):
    t = _tu(ten)
    diem = sorted(((len(t & set().union(*map(_tu, a['ten']))), i) for i, a in enumerate(ds)), reverse=True)
    if not diem or diem[0][0] < min(2, len(t)) or (len(diem) > 1 and diem[1][0] == diem[0][0]):
        return None
    return ds[diem[0][1]]


def khop_tt(a, x, thieu=0):
    """Số trọng tài của Anti khớp máy khi trùng đúng một cách đếm (the_tung_cach); thieu = số trận không nguồn nào ghi trọng tài
    → Anti được nhiều hơn trong khoảng đó."""
    if not x or any(not isinstance(x.get(k), (int, float)) for k in ('tran', 'vang', 'do')):
        return False
    if x['tran'] == a['tran']:
        return [x['vang'], x['do']] in [list(c) for c in a.get('cach') or [(a['vang'], a['do'])]]
    return a['tran'] < x['tran'] <= a['tran'] + thieu and x['vang'] >= a['vang'] and x['do'] >= a['do']


def soi_tung_tran(a, x):
    """Chỉ ra đúng trận làm lệch: so bảng từng trận của Anti (tung_tran) với máy → [chuỗi]."""
    ra, con = [], list((x or {}).get('tung_tran') or [])
    for ngay, tran, v, d in a.get('ds') or []:
        t0 = dt.date.fromisoformat(ngay)

        def dung(t):
            try:
                return abs((dt.date.fromisoformat(str(t.get('ngay'))[:10]) - t0).days) <= 1 and _tu(t.get('tran')) & _tu(tran)
            except ValueError:
                return False
        t = next((t for t in con if dung(t)), None)
        if t is None:
            ra.append(f'{ngay} {tran}: Anti không có')
            continue
        con.remove(t)
        if (t.get('vang'), t.get('do')) != (v, d):
            ra.append(f"{ngay} {tran}: máy {v} vàng {d} đỏ, Anti {t.get('vang')} vàng {t.get('do')} đỏ")
    return ra + [f"{t.get('ngay')} {t.get('tran')}: máy không có" for t in con]


def bang_bxh(giai):
    """BXH FotMob (giải tính Elo theo bảng, mục 25): {tên: (hạng, điểm, hiệu số)}."""
    tb = FM.giai(GIAI[giai]['fotmob'])['table'][0]['data']['table']['all']
    return {x['name']: (x['idx'], x['pts'], x['goalConDiff']) for x in tb}


def so_lieu(giai, tu, den, goi=None):
    sap = [m for m in FM.giai(GIAI[giai]['fotmob'])['fixtures']['allMatches']
           if not m['status'].get('finished') and tu <= nap.vn(m['status']['utcTime']).strftime('%Y-%m-%d') <= den]
    if not sap:
        print(f'SỐ LIỆU {giai}: không có trận từ {tu} đến {den}')
        return None
    dem = dem_trong_tai(giai)
    da_xong = sum(bool(m['status'].get('finished')) and not m['status'].get('cancelled')
                  for m in FM.giai(GIAI[giai]['fotmob'])['fixtures']['allMatches'])
    thieu_tt = da_xong - sum(a['tran'] for a in dem)
    bxh = bang_bxh(giai) if GIAI[giai]['elo'] == 'bxh' else None   # J1: ClubElo không có, Elo tính từ bảng xếp hạng
    pham_vi = ', chỉ vòng phân hạng và vòng trong, không tính vòng loại' if giai in ('CL', 'EL') else ''
    can = [a for a in dem if a['tran'] >= 3 and a['ten']][:15]
    doi = sorted({m[s]['name'] for m in sap for s in ('home', 'away')})
    ten_tran = [f"{m['home']['name']} – {m['away']['name']} ({nap.vn(m['status']['utcTime']).strftime('%d/%m %H:%M')} giờ VN)" for m in sap]

    def kiem(d):
        loi = []
        for a in can:
            t = [x for x in d['trong_tai'] if tim_ten(x['ten'], dem) is a]
            if not t or any(t[0].get(k) is None for k in ('tran', 'vang', 'do')):
                loi.append(f"trọng tài {max(a['ten'], key=len)}: thiếu số trận, vàng hoặc đỏ mùa này")
            elif not khop_tt(a, t[0], thieu_tt):
                tt = t[0].get('tung_tran') or []
                du = len(tt) == t[0]['tran'] and all(sum(y.get(k) or 0 for y in tt) == t[0][k] for k in ('vang', 'do'))
                loi.append(f"trọng tài {max(a['ten'], key=len)}: số trận/vàng/đỏ chưa đúng, chỉ tính {GIAI[giai]['ten']} mùa này{pham_vi}. " + (
                    'Đọc lại tường thuật từng trận trong tung_tran, sửa trận sai' if du else
                    'Các trang tổng hợp đếm khác nhau nên KHÔNG chép số tổng: tìm từng trận người này bắt, ghi đủ vào tung_tran '
                    '(ngày, trận, thẻ vàng, thẻ đỏ của cầu thủ theo tường thuật) rồi tự cộng'))
            elif not t[0].get('trich'):
                loi.append(f"trọng tài {max(a['ten'], key=len)}: chưa có câu trích")
        if bxh is None:
            co = {x.get('doi'): x.get('elo') for x in d['elo']}
            loi += [f'Elo {x}: thiếu' for x in doi if not co.get(x)]
        else:
            co = {x.get('doi'): x for x in d['bxh']}
            loi += [f'bảng xếp hạng {x}: thiếu hoặc cần kiểm lại hạng, điểm, hiệu số' for x in doi
                    if tuple((co.get(x) or {}).get(k) for k in ('hang', 'diem', 'hieu_so')) != bxh.get(x)]
        if len(d['phan_cong']) < len(sap):
            loi.append(f"phân công: mới {len(d['phan_cong'])}/{len(sap)} trận (chưa công bố thì ghi rõ Chưa công bố)")
        return loi

    de = (f"Bạn thu thập số liệu {GIAI[giai]['ten']} mùa 2026/27. KHÔNG dùng FotMob.\n"
          '1. Từng trọng tài dưới đây: số trận, tổng thẻ vàng, tổng thẻ đỏ của CẦU THỦ (không tính HLV), số phạt đền CHỈ ở giải này mùa này' + pham_vi + ' (WhoScored, Transfermarkt, '
          'worldfootball, zerozero, footystats...): ' + '; '.join(max(a['ten'], key=len) for a in can) +
          '\n2. Trọng tài được phân công cho các trận sắp tới (trang liên đoàn, báo thể thao bản địa):\n- ' + '\n- '.join(ten_tran) +
          ('\n3. Điểm Elo hiện tại trên clubelo.com của: ' if bxh is None else
           '\n3. Bảng xếp hạng hiện tại (hạng, điểm, hiệu số bàn thắng bại) của: ') + '; '.join(doi))
    khuon = KHUON_SL if bxh is None else re.sub(r'"elo":\[.*?\]', '"bxh":[{"doi":"đúng tên trong đề","hang":0,"diem":0,"hieu_so":0,"trich":""}]', KHUON_SL)
    d, n, loi, v = giao(de, khuon, TIM['so_lieu'], kiem, goi)
    if d is None:
        raise LoiAnti('Anti không ghi được tệp số liệu: ' + '; '.join(loi))
    bang = []
    for a in can:
        t = next((x for x in d['trong_tai'] if tim_ten(x['ten'], dem) is a), None)
        bang.append(dict(ten=max(a['ten'], key=len), may={k: a[k] for k in ('tran', 'vang', 'do')}, anti=t,
                         khop=khop_tt(a, t, thieu_tt), may_cach=a['cach'], may_tung_tran=a['ds'],
                         lech=[] if khop_tt(a, t, thieu_tt) else soi_tung_tran(a, t)))
    elo = []
    for x in d.get('elo') or []:
        e = nap.elo_club(x.get('doi') or '')
        elo.append(dict(x, may=e[0] if e else None))
    p = _luu(f'{tu}_so_lieu_{giai}.json', dict(giai=giai, tu=tu, den=den, thu_luc=dt.datetime.now(VN).isoformat(timespec='minutes'),
             so_lan_tim=n, vong=v, con_thieu=loi, trong_tai=bang, elo=elo, bxh=[dict(x, may=bxh.get(x.get('doi'))) for x in d.get('bxh') or []] if bxh else None, phan_cong=d['phan_cong'], thieu=d.get('thieu')))
    print(f"SỐ LIỆU {giai} {tu}–{den}: trọng tài khớp {sum(b['khop'] for b in bang)}/{len(bang)} • phân công đã có "
          f"{sum('chưa' not in str(x.get('trong_tai')).lower() for x in d['phan_cong'])}/{len(sap)} • " +
          (f'Elo {len(elo)}/{len(doi)}' if bxh is None else 'BXH khớp ' + str(sum(
              (x.get('hang'), x.get('diem'), x.get('hieu_so')) == bxh.get(x.get('doi')) for x in d['bxh'])) + f'/{len(doi)}'))
    lech = [f"{x['doi']} máy {x['may']}, web {x['elo']}" for x in elo if x.get('elo') and (x['may'] is None or abs(x['may'] - x['elo']) > 3)]
    if lech:
        print('Elo máy cũ hoặc thiếu (chạy khuon/elo_moi.py trước lượt phân tích): ' + '; '.join(lech))
    for b in bang:
        if not b['khop']:
            print(f"  Trọng tài {b['ten']}: máy {b['may']}, Anti " + (str({k: b['anti'].get(k) for k in ('tran', 'vang', 'do')}) if b['anti'] else 'chưa có'))
            for x in b['lech']:
                print('    ' + x)
    print('Lưu', p.relative_to(ROOT))
    return p


# ------------------------------------------------------------------ việc 1 (ĐANG THỬ): soi ngược kèo A/B
KHUON_SOI = ('{"tran":[{"so":1,"bang_chung":[{"keo":["K1"],"noi_dung":"","vi_sao_thua":"","nang":"cao|vua|thap","trang":"","url":"",'
             '"ngay":"","trich":"nguyên văn","so_nguon":1}],"trai_chieu":[{"keo":["K1"],"noi_dung":"","trang":"","ngay":"","trich":""}],'
             '"kha_nang_thua":{"K1":0},"nguy_nhat":"K1","vi_sao_chon":""}]}')


def keo_ab(m):
    from rules.doi_tier import cua
    from rules.thu_36 import TT
    return [dict(ma=f'K{i}', mk=r['mk'], side=r['side'], line=r['line'], row=r['row'], tier=r['t'], odds=r['odds'],
                 ten=f"{TT.get(r['mk'], r['mk'])}: {cua(r)}")
            for i, r in enumerate([r for r in m['keo'] if r.get('t') in ('A', 'B') and r.get('odds')], 1)]


def kiem_soi(d, ds):
    loi = []
    co = {t.get('so'): t for t in d['tran']}
    for i, m in enumerate(ds, 1):
        ten, ma = f"trận {i} {m['nha']} – {m['khach']}", [k['ma'] for k in m['ab']]
        t = co.get(i)
        if not t:
            loi.append(ten + ': chưa làm')
            continue
        bc = t.get('bang_chung') or []
        if len(bc) < 4:
            loi.append(f'{ten}: mới {len(bc)} bằng chứng, cần ít nhất 4 (lực lượng, xoay tua, họp báo, động lực)')
        loi += [f"{ten}: bằng chứng \"{str(b.get('noi_dung'))[:50]}\" thiếu câu trích hoặc ngày"
                for b in bc if len(str(b.get('trich') or '')) < 12 or not b.get('ngay')]
        if not t.get('trai_chieu'):
            loi.append(ten + ': chưa tìm bằng chứng trái chiều')
        if t.get('nguy_nhat') not in ma or not t.get('vi_sao_chon'):
            loi.append(f'{ten}: phải chọn đúng MỘT kèo nguy nhất trong {", ".join(ma)} và nói vì sao')
        kn = t.get('kha_nang_thua') or {}
        if any(not isinstance(kn.get(k), (int, float)) or not 0 < kn[k] < 100 for k in ma):
            loi.append(f'{ten}: thiếu khả năng thua (1–99) của từng kèo')
        elif len(ma) > 1 and len({kn[k] for k in ma}) == 1:
            loi.append(f'{ten}: mọi kèo cùng một khả năng thua, phải phân biệt')
    return loi


def soi(ngay, chon=None, goi=None):
    ds = [dict(m, ab=keo_ab(m)) for m in cac_tran(ho_so(ngay), chon).values()]
    bo = [f"{m['nha']} – {m['khach']}" for m in ds if not m['ab']]
    ds = [m for m in ds if m['ab']]
    if bo:
        print('SOI NGƯỢC (ĐANG THỬ): không có kèo A/B ở ' + '; '.join(bo))
    ten = f'{ngay}_soi.json'
    cu = json.loads((SO / ten).read_text(encoding='utf-8')) if (SO / ten).exists() else []
    moi = []
    for j in range(0, len(ds), NHOM):
        nhom = ds[j:j + NHOM]
        de = ('Bạn là người PHẢN BIỆN kèo bóng đá: tìm bằng chứng THẬT cho thấy kèo có thể thua. Không khen kèo.\n' + '\n'.join(
            f"{i}. {m['nha']} – {m['khach']}, {GIAI[m['tab']]['ten']}, {m['time']} ngày {ngay} giờ Việt Nam. Kèo: " +
            '; '.join(f"({k['ma']}) {k['ten']}, giá {k['odds']}" for k in m['ab']) for i, m in enumerate(nhom, 1)) +
            '\nRà đủ 4 nhóm mỗi trận: chấn thương/treo giò/trở lại trong 72 giờ; xoay tua và lịch kế tiếp; họp báo hai HLV (nguyên văn, '
            'cả câu ngược ý); động lực, phong độ, số bàn và số góc các trận gần đây. Ưu tiên báo và trang CLB bản địa.\n'
            'BẮT BUỘC phân biệt: cảnh báo mọi kèo như nhau là vô dụng. Cho khả năng thua (1–99) RIÊNG từng kèo rồi chọn đúng MỘT kèo '
            'nguy nhất mỗi trận. Tin cầu thủ trở lại thì phải kiểm người đó có khả năng đá chính không. Kiểm lại tỉ số hiệp 1 và số góc trước khi dẫn.')
        d, n, loi, v = giao(de, KHUON_SOI, TIM['soi'] * len(nhom), lambda x, n=nhom: kiem_soi(x, n), goi)
        co = {t.get('so'): t for t in (d or {}).get('tran') or []}
        for i, m in enumerate(nhom, 1):
            t = co.get(i)
            if not t or t.get('nguy_nhat') not in [k['ma'] for k in m['ab']]:
                print(f"SOI NGƯỢC (ĐANG THỬ) {m['tab']} {m['nha']} – {m['khach']}: Anti chưa đạt sau {v} vòng, không ghi sổ")
                continue
            moi.append(dict(mid=m['tab'] + m['fid'], tab=m['tab'], tran=f"{m['nha']} – {m['khach']}", keo=m['ab'], anti=t,
                            so_lan_tim_nhom=n, vong=v, con_loi=loi, luc=dt.datetime.now(VN).isoformat(timespec='minutes')))
            k = next(k for k in m['ab'] if k['ma'] == t['nguy_nhat'])
            print(f"SOI NGƯỢC (ĐANG THỬ, không đổi tier) {m['tab']} {m['nha']} – {m['khach']}: nguy nhất {k['ten']} – {t['vi_sao_chon']}")
    if moi:
        ma = {x['mid'] for x in moi}
        print('Lưu', _luu(ten, [x for x in cu if x['mid'] not in ma] + moi).relative_to(ROOT))
    return moi


def cham_soi(ngay):
    p, q = SO / f'{ngay}_soi.json', ROOT / 'results' / f'ket_qua_{ngay[8:10]}-{ngay[5:7]}.json'
    if not p.exists():
        print('SOI NGƯỢC: ngày này không có sổ')
        return
    if not q.exists():
        raise LoiAnti(f'chưa có {q.name}, chạy khuon/ket_qua.py trước')
    kq, so_ = json.loads(q.read_text(encoding='utf-8')), json.loads(p.read_text(encoding='utf-8'))
    tra = {}
    for r in kq['keo'] + (kq.get('keo_truoc_chot') or []):       # bản chốt trước, rồi bản phân tích (cửa/mốc đã đổi)
        b = r.get('b') or r
        if r.get('res'):
            tra.setdefault((b['mid'], b['mk'], b['side'], b['line']), (r['res'], r.get('rr_1r')))
    for x in so_:
        for k in x['keo']:
            k['res'], k['rr_1r'] = tra.get((x['mid'], k['mk'], k['side'], k['line']), (None, None))
    _luu(p.name, so_)
    bao_cao()


def bao_cao():
    nhom = {'Kèo Anti chọn nguy nhất': [], 'Kèo A/B còn lại': []}
    for p in sorted(SO.glob('*_soi.json')):
        for x in json.loads(p.read_text(encoding='utf-8')):
            for k in x['keo']:
                if k.get('res'):
                    nhom['Kèo Anti chọn nguy nhất' if k['ma'] == x['anti']['nguy_nhat'] else 'Kèo A/B còn lại'].append(k)
    print('SOI NGƯỢC (ĐANG THỬ), cộng dồn:')
    for t, ks in nhom.items():
        print(f"  {t}: {len(ks)} kèo, thua {sum(k['res'] in THUA for k in ks)}, RR nếu vào 1R {sum(k.get('rr_1r') or 0 for k in ks):+.2f}")
    print('  Cảnh báo chỉ có ích khi nhóm nguy nhất thua nhiều hơn hẳn nhóm còn lại; dưới 30 kèo mỗi nhóm thì chưa kết luận.')
    return nhom


def main(argv=None):
    ap = argparse.ArgumentParser(prog='anti_viec.py')
    ap.add_argument('viec', choices=('cheo', 'so_lieu', 'soi', 'cham_soi', 'bao_cao'))
    for a in ('--ngay', '--tran', '--giai', '--tu', '--den'):
        ap.add_argument(a)
    x = ap.parse_args(argv)
    try:
        if x.viec == 'bao_cao':
            bao_cao()
        elif x.viec == 'so_lieu':
            if not (x.tu and x.den):
                ap.error('so_lieu cần --tu --den (không ghi --giai = cả 9 giải)')
            hong = 0
            for g in (x.giai.split(',') if x.giai else GIAI):   # một giải hỏng không chặn giải sau
                try:
                    so_lieu(g, x.tu, x.den)
                except LoiAnti as exc:
                    hong = 1
                    print(f'ANTI KHÔNG CHẠY ĐƯỢC (so_lieu {g}): {exc}')
            return hong
        elif not x.ngay:
            ap.error(f'{x.viec} cần --ngay')
        else:
            {'cheo': cheo, 'soi': soi}[x.viec](x.ngay, x.tran) if x.viec != 'cham_soi' else cham_soi(x.ngay)
    except LoiAnti as exc:
        print(f'ANTI KHÔNG CHẠY ĐƯỢC ({x.viec}): {exc}')
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
