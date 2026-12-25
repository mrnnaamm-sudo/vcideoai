"""A1 mục 35 (Nam 13/12, mọi tab kèo): KÈO ĐỔI TIER A/B GIỮA PHÂN TÍCH TRƯỚC TRẬN VÀ LƯỢT CHỐT T−20.

Bộ máy duy nhất cho:
  • lượt chốt (khuon/chot.py): lưu ảnh tier phân tích trước (`truoc_chot`) vào hồ sơ dòng và ghi ô cột BM
    (CL: BJ) 'C → B' khi đổi tier có A/B; khung A5 khối 7 đọc cột này (khuon/mau_a5_khung.txt);
  • RR ngày (khuon/ket_qua.py): mục 'KÈO ĐỔI TIER A/B LÚC CHỐT T−20' dưới bảng RR – thắng/thua, RR theo tier,
    đánh giá vào/bỏ;
  • RR tuần: rà toàn bộ thay đổi trong tuần, RR do đổi tier, kèo thắng bị bỏ lỡ, độ ổn định → đề xuất CHỜ DUYỆT.
Chỉ ghi/đánh giá kết quả: không đổi tier, Ưu tiên, TOP, ngưỡng hay quy tắc (mục 35(e), 0k(2)).

CLI (chỉ đọc hồ sơ, không ghi Sheet):
  python3 -B rules/doi_tier.py ngay 2026-12-13 [--doc-lai doc_lai.json] [--ket-qua results/ket_qua_13-12.json]
        [--ke-hoach ke_hoach_BM.json]           → bảng ngày (markdown) + kế hoạch bù ô BM (dòng thiếu)
  python3 -B rules/doi_tier.py tuan 2026-12-07 2026-12-14 [--doc-lai doc_lai.json] [--ra bao_cao.md]
"""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

AB = ('A', 'B')
VON = {'A': 1.0, 'B': 1.0, 'C+': 0.5, 'C': 0.0}   # vốn cũ (trước 18/12): A/B 1R, C+ ½R, C không vào (mục 8, 18b)
from rules import rr_tier as RT   # từ 18/12 (mục 17): A 1,5R • B 1R • C+ 0,5R • C 0,25R


def von_doi(t, ngay=None):
    """Vốn dùng cho 'RR do đổi tier': trước 18/12 bảng VON cũ, từ 18/12 vốn theo tier mục 17."""
    d = RT._ngay(ngay)
    if d is not None and d < RT.NGAY_AP:
        return VON.get(t, 0)
    return RT.von(t)
XONG = ('Thắng', 'Thua', 'Hoàn')
TIEU_DE = 'KÈO ĐỔI TIER A/B LÚC CHỐT T−20 (mục 35)'
from rules import keo_mo_rong as MR
TT = {'hc': 'Chấp bàn', 'tot': 'Tài/Xỉu bàn', 'cor': 'Góc FT', 'h1': 'Góc H1', 'chc': 'Chấp góc FT', 'card': 'Thẻ', **MR.TEN}


def la_doi_ab(truoc, chot):
    """(a) Đổi tier có A/B: hai tier khác nhau và ít nhất một phía là A hoặc B (C ↔ C+ không tính)."""
    return bool(truoc) and bool(chot) and truoc != chot and (truoc in AB or chot in AB)


def chieu(truoc, chot):
    if chot in AB and truoc not in AB:
        return 'lên'          # lên A/B lúc chốt → vào
    if truoc in AB and chot not in AB:
        return 'xuống'        # hạ khỏi A/B lúc chốt → bỏ (C+ chỉ ½R)
    return 'A↔B'              # vẫn vào


def anh(b):
    """Ảnh kèo dùng so sánh (hồ sơ dòng engine)."""
    return dict(t=b.get('t'), side=b.get('side'), line=b.get('line'), odds=b.get('odds'),
                pri=b.get('pri'), top=b.get('top'), cua=cua(b),
                **({'r': RT.RDX.r_cua(b)} if b.get('rdx') else {}))   # mục 46: R đề xuất lúc đó


DON_VI = {'tot': 'bàn', 'cor': 'góc FT', 'h1': 'góc H1', 'card': 'thẻ', 'chc': 'góc FT', 'hc': ''}


def _so(x):
    return f'{x:g}'.replace('.', ',')


def cua(b):
    """Cửa ngắn như cột AS: 'Chelsea +0,75', 'Xỉu 9,5 góc FT' (mốc chấp theo đội nhà, cửa 1 = đội khách)."""
    line, side, mk = b.get('line'), b.get('side'), b.get('mk')
    if line is None or side is None:
        return 'chờ giá'
    if MR.la_mo_rong(mk):   # mục 39
        ten = str(b.get('lab') or ' – ').replace(' (Nhà)', '').replace(' (Khách)', '').split(' – ')
        ten = ten if len(ten) == 2 else ['', '']
        return MR.cua(mk, line, side, ten[0], ten[1], _so)
    if mk in ('hc', 'chc'):
        ten = str(b.get('lab') or ' – ').replace(' (Nhà)', '').replace(' (Khách)', '').split(' – ')
        l = line if side == 0 else -line
        moc = '0' if l == 0 else ('+' if l > 0 else '') + _so(l)
        return f"{ten[side] if len(ten) > side else side} {moc} {DON_VI[mk]}".strip()
    return f"{'Tài' if side == 0 else 'Xỉu'} {_so(line)} {DON_VI.get(mk, '')}".strip()


def nhan_o(truoc, chot):
    """Giá trị ô BM: 'C → B'; đổi cửa/mốc lúc chốt thì thêm ' • trước: <mốc>/<cửa> @<giá>' (không có mũi tên)."""
    s = f"{truoc['t']} → {chot['t']}"
    if (truoc.get('side'), truoc.get('line')) != (chot.get('side'), chot.get('line')) and truoc.get('line') is not None:
        s += f" • trước: {truoc.get('cua')} @{_so(truoc['odds']) if truoc.get('odds') else 'chờ giá'}"
    return s


def rr_1r(res, odds):
    """Quy ước RR mục 17: thắng odds−1, thắng nửa (odds−1)/2, hoàn 0, thua nửa −0,5, thua −1."""
    res = str(res or '')
    if not res.startswith(XONG) or not odds:
        return None
    if res.startswith('Thắng nửa'):
        return (odds - 1) / 2
    if res.startswith('Thua nửa'):
        return -0.5
    return odds - 1 if res.startswith('Thắng') else -1.0 if res.startswith('Thua') else 0.0


def danh_gia(truoc, chot, res):
    """Đánh giá sau trận: kèo đổi tier lúc chốt nên vào hay nên bỏ (mục 35(b))."""
    if not res or not str(res).startswith(XONG):
        return 'Chờ kết quả'
    thang, thua = str(res).startswith('Thắng'), str(res).startswith('Thua')
    if chot in AB:
        return 'Vào đúng – thắng' if thang else 'Vào sai – thua' if thua else 'Hoàn'
    return 'Bỏ lỡ kèo thắng' if thang else 'Bỏ đúng – tránh thua' if thua else 'Hoàn'


# ĐX1 – trần hạ 1 bậc ở lượt chốt T−20: CHẠY SONG SONG (Nam duyệt 14/12, 14/12–30/01, Nam 25/12 22:08; rules/BAI_HOC_THEO_DOI.md #6).
# Chỉ tính 'tier nếu áp ĐX1' để so trong báo cáo RR ngày/tuần; KHÔNG đổi tier, Sheet, Ưu tiên, TOP (mục 35(d)(e)).
BAC = ('A', 'B', 'C+', 'C')
DX1_NGOAI_LE = ('14(1)', '26(e)', 'hiếu nguồn', 'chờ giá', 'hiếu giá')


def tier_dx1(truoc, chot, notes=(), ev=None):
    """Tier lúc chốt nếu áp ĐX1: hạ tối đa 1 bậc so với phân tích trước; ngoại lệ vẫn hạ thẳng (giá đi ngược 14(1),
    lệch trụ cột 26(e), thiếu nguồn, thiếu/chờ giá, EV lúc chốt < 2%)."""
    if truoc not in BAC or chot not in BAC or BAC.index(chot) - BAC.index(truoc) <= 1:
        return chot
    s = ' '.join(str(x) for x in notes or ())
    if any(k in s for k in DX1_NGOAI_LE) or (ev is not None and ev < 0.02):
        return chot
    return BAC[BAC.index(truoc) + 1]


def khoa(b):
    ident = b.get('identity')
    return (b['tab'], str(b.get('mid') or (ident[1] if ident else b.get('lab'))), b['mk'])


def tu_chot(p, o):
    """Lượt chốt: ảnh tier phân tích trước của dòng o. Dòng trước đã là bản chốt (chốt lại) → giữ ảnh cũ."""
    if p.get('chot') and p.get('truoc_chot'):
        return p['truoc_chot']
    return anh(p) if p else None


def o_bm(o):
    """Giá trị ô cột đổi tier của dòng chốt o ('' khi không đổi tier A/B)."""
    tr = o.get('truoc_chot')
    if not tr or not la_doi_ab(tr.get('t'), o.get('t')):
        return ''
    return nhan_o(tr, anh(o))


def _phien(p):
    """Thời điểm của thư mục hồ sơ '<mã A1>-<YYYYmmddTHHMMSSZ>-<uuid>'."""
    parts = p.name.split('-')
    return parts[1] if len(parts) > 2 else p.name


def dung_lai(ngay, thu_muc=ROOT / 'results', engine=None, giai=None):
    """Dựng danh sách đổi tier A/B của một ngày từ hồ sơ (ưu tiên trường truoc_chot của hồ sơ ngày; ngày cũ dùng các
    bản lưu results/ho_so/<ngày>/<giải>/<phiên>/engine.json theo thời gian: tier phân tích trước = bản cuối chưa chốt,
    tier chốt = bản chốt cuối). Trả (danh sách, ghi chú thiếu)."""
    ngay = dt.date.fromisoformat(str(ngay))
    thu_muc = Path(thu_muc)
    lich_su = {}   # khóa → [(phiên, dòng)]
    for p in sorted((thu_muc / 'ho_so' / ngay.isoformat()).glob('*/*/engine.json'), key=lambda q: _phien(q.parent)):
        for b in json.loads(p.read_text(encoding='utf-8')):
            if b.get('mk') and b.get('tab'):
                lich_su.setdefault(khoa(b), []).append((_phien(p.parent), b))
    hien = thu_muc / f'engine_{ngay:%d-%m}.json'
    if engine is None and hien.exists():
        engine = json.loads(hien.read_text(encoding='utf-8'))
    cuoi = {khoa(b): b for b in engine or ()}
    out, thieu = [], []
    for k in sorted(set(lich_su) | set(cuoi)):
        if giai and k[0] not in giai:
            continue
        bs = [b for _, b in lich_su.get(k, [])]
        chot = cuoi.get(k) if cuoi.get(k, {}).get('chot') else next((b for b in reversed(bs) if b.get('chot')), None)
        if not chot:
            continue
        truoc = chot.get('truoc_chot') or next((anh(b) for b in reversed(bs) if not b.get('chot')), None)
        if not truoc:
            thieu.append(f"{k[0]} {chot.get('lab')} {k[2]}: thiếu bản phân tích trước chốt")
            continue
        if la_doi_ab(truoc.get('t'), chot.get('t')):
            t1 = tier_dx1(truoc.get('t'), chot.get('t'), chot.get('notes'), chot.get('ev'))
            out.append(dict(ngay=ngay.isoformat(), tab=k[0], row=chot.get('row'), lab=chot.get('lab'), mk=k[2], time=chot.get('time'),
                            truoc=truoc, chot=anh(chot), odds=chot.get('odds'), o=nhan_o(truoc, anh(chot)),
                            r37=RT.r_goi_y(chot),   # Nam 19/12: vốn = R gợi ý mục 37 của lượt chốt (nếu có)
                            r_dx1=RT.RDX.cua_dong(chot, t1)['r'] if chot.get('rdx') else None,   # mục 46: R nếu áp ĐX1
                            ly_do=ly_do(chot),
                            ly_do_36=chot.get('ly_do_doi_tier'),   # mục 36 (ĐANG THỬ): lý do chi tiết lưu ở hồ sơ lượt chốt
                            t_dx1=t1))
    return out, thieu


def ly_do(b):
    """Lý do đổi tier (để gom nhóm ở RR tuần): giá/mốc, đội hình, trọng tài hay mô hình/EV."""
    s = ' '.join(str(x) for x in (b.get('notes') or []))
    for key, nhom in (('14(1)', 'giá đi ngược'), ('26(e)', 'giá đi ngược'), ('27', 'đội hình chính thức'),
                      ('trọng tài', 'trọng tài'), ('lệch thị trường', 'lệch thị trường'), ('8b', 'xu hướng 5 trận')):
        if key in s:
            return nhom
    return 'giá/EV lúc chốt'


def ket_qua_sheet(before):
    """{(mã, dòng): (kết quả BA, odds AT, ô BM)} từ bản đọc Sheet."""
    from khuon.giai import GIAI
    from rules.cong_chan import ban_doc
    cells, _ = ban_doc(before)
    out = {}
    for ma, cf in GIAI.items():
        c, col = cells.get(cf['tab'], {}), cf['cot']
        for k, v in c.items():
            if k.startswith(col['ket_qua']) and k[len(col['ket_qua']):].isdigit():
                r = int(k[len(col['ket_qua']):])
                try:
                    odds = float(str(c.get(f"{col['gia']}{r}") or '').replace(',', '.'))
                except ValueError:
                    odds = None
                out[(ma, r)] = (v, odds, c.get(f"{col['doi_tier']}{r}"))
    return out


def gan_ket_qua(ds, ket_qua=None, sheet=None, ngay=None):
    """Gắn kết quả/RR cho từng kèo đổi tier: ưu tiên hồ sơ chấm (ket_qua_<dd-mm>.json), sau đó cột BA trên Sheet."""
    kq = {(o['tab'], o['row']): o for o in (ket_qua or [])}
    for d in ds:
        res, odds = None, d.get('odds')
        if (d['tab'], d['row']) in kq:
            res = kq[(d['tab'], d['row'])].get('res')
        elif sheet and (d['tab'], d['row']) in sheet:
            res, o2, _ = sheet[(d['tab'], d['row'])]
            odds = odds or o2
        d['res'] = res if res not in (None, '', 'Không có giá') else 'Chưa đá'
        d['rr_1r'] = rr_1r(d['res'], odds)
        ngay_d = d.get('ngay') or ngay
        # mục 17 (từ 18/12): RR theo vốn tier chốt; từ 19/12 kèo có R gợi ý mục 37 → vốn = R gợi ý; trước 18/12 1R
        t1 = d.get('t_dx1') or d['chot']['t']
        if RT.RDX.ap(RT._ngay(ngay_d)):   # mục 46 (từ 24/12): vốn = R đề xuất lúc chốt, lúc phân tích, và R nếu áp ĐX1
            v, v0 = (d['chot'].get('r') or 0.0, d['truoc'].get('r') or 0.0)
            v1 = v if d.get('r_dx1') is None else d['r_dx1']
        else:
            v = RT.von(d['chot']['t'], ngay_d, d.get('r37'))
            v0, v1 = von_doi(d['truoc']['t'], ngay_d), von_doi(t1, ngay_d)
        d['rr'] = None if d['rr_1r'] is None else d['rr_1r'] * v
        d['danh_gia'] = danh_gia(d['truoc']['t'], d['chot']['t'], d['res'])
        d['chieu'] = chieu(d['truoc']['t'], d['chot']['t'])
        # RR do đổi tier = (vốn theo tier chốt − vốn theo tier phân tích trước) × RR 1R (cùng cửa chốt)
        d['rr_doi'] = None if d['rr'] is None else ((v if RT.RDX.ap(RT._ngay(ngay_d)) else von_doi(d['chot']['t'], ngay_d)) - v0) * d['rr_1r']
        d['rr_dx1'] = None if d['rr'] is None else (v1 - v0) * d['rr_1r']
        d['doi_cua'] = (d['truoc'].get('side'), d['truoc'].get('line')) != (d['chot'].get('side'), d['chot'].get('line'))
    return ds


def tong(ds):
    def g(rows):
        xong = [d for d in rows if d['rr'] is not None]
        return dict(n=len(rows), xong=len(xong), thang=sum(str(d['res']).startswith('Thắng') for d in xong),
                    thua=sum(str(d['res']).startswith('Thua') for d in xong), rr=sum(d['rr'] for d in xong),
                    rr_doi=sum(d['rr_doi'] for d in xong), rr_dx1=sum(d.get('rr_dx1') or 0 for d in xong),
                    khac_dx1=sum((d.get('t_dx1') or d['chot']['t']) != d['chot']['t'] for d in rows))
    return {'lên': g([d for d in ds if d['chieu'] == 'lên']), 'xuống': g([d for d in ds if d['chieu'] == 'xuống']),
            'A↔B': g([d for d in ds if d['chieu'] == 'A↔B']), 'tất cả': g(ds)}


def _r(x):
    return '—' if x is None else f'{round(x, 2) + 0:+.2f}'


def bang_ngay(ngay, ds):
    """(b) Mục RR ngày: bảng markdown + các dòng cho bảng 'RÀ SOÁT RR SAU TRẬN' (9 cột)."""
    t = tong(ds)
    ten_rr = 'RR theo R đề xuất' if RT.RDX.ap(RT._ngay(ngay)) else 'RR theo tier'
    md = [f'### {TIEU_DE} – {dt.date.fromisoformat(str(ngay)):%d/%m/%Y}', '']
    if not ds:
        md.append('Không có kèo đổi tier A/B giữa phân tích trước trận và lượt chốt.')
    else:
        md += ['| Tab | Trận | Kèo lúc chốt | Odds | Tier trước → chốt | Kết quả | ' + ten_rr + ' | Đánh giá |',
               '|---|---|---|---:|---|---|---:|---|']
        for d in sorted(ds, key=lambda x: (x['tab'], str(x.get('time')), x['row'] or 0)):
            md.append(f"| {d['tab']} | {d['lab']} | {TT.get(d['mk'], d['mk'])} {d['chot']['cua']} | {_so(d['odds']) if d['odds'] else ''} | "
                      f"{d['o']} | {d['res']} | {_r(d['rr'])} | {d['danh_gia']} |")
        md += ['', f"Lên A/B (vào): {t['lên']['n']} kèo, đã chấm {t['lên']['xong']} ({t['lên']['thang']}T–{t['lên']['thua']}B), "
                   f"RR {_r(t['lên']['rr'])} • Hạ khỏi A/B (bỏ): {t['xuống']['n']} kèo, đã chấm {t['xuống']['xong']} "
                   f"({t['xuống']['thang']} kèo thắng bị bỏ lỡ), RR nếu vào {_r(t['xuống']['rr'])} • A↔B: {t['A↔B']['n']} kèo, "
                   f"RR {_r(t['A↔B']['rr'])} • RR do đổi tier (vốn chốt − vốn trước): {_r(t['tất cả']['rr_doi'])}",
               '', dong_dx1(ds)]
        md += [f"Lý do đổi tier (mục 36 – ĐANG THỬ) {d['lab']} {TT.get(d['mk'], d['mk'])}: {d['ly_do_36']}" for d in ds if d.get('ly_do_36')]
    rows = [[TIEU_DE, '', '', '', '', '', '', '', ''],
            ['Kèo (tab • trận • thị trường)', 'Tier trước → chốt', 'Odds', 'Kết quả', ten_rr, 'RR do đổi tier', '', 'Đánh giá', '']]
    for d in ds:
        rows.append([f"{d['tab']} • {d['lab']} • {TT.get(d['mk'], d['mk'])}", d['o'], d['odds'] or '', d['res'],
                     d['rr'] if d['rr'] is not None else '', d['rr_doi'] if d['rr_doi'] is not None else '', '',
                     d['danh_gia'], ''])
    if not ds:
        rows.append(['Không có kèo đổi tier A/B', '', '', '', '', '', '', '', ''])
    return '\n'.join(md), rows


def dong_dx1(ds):
    """Dòng so sánh chạy song song ĐX1 (chỉ báo cáo, chưa áp)."""
    t = tong(ds)['tất cả']
    kh = [d for d in ds if (d.get('t_dx1') or d['chot']['t']) != d['chot']['t']]
    ct = '; '.join(f"{d['lab']} {TT.get(d['mk'], d['mk'])}: {d['chot']['t']} → {d['t_dx1']} ({d['res']})" for d in kh)
    return (f"Song song ĐX1 (trần hạ 1 bậc lúc chốt – CHƯA ÁP, theo dõi 14/12–30/01): {len(kh)} kèo khác tier"
            + (f" – {ct}" if ct else '') + f" • RR do đổi tier hiện hành {_r(t['rr_doi'])} | nếu áp ĐX1 {_r(t['rr_dx1'])}")


def ke_hoach_bm(ds, before):
    """Bù ô cột đổi tier (ngày cũ, hoặc lượt chốt có bản đọc thiếu cột): chỉ ô ĐÃ ĐỌC và đang khác giá trị cần có."""
    from khuon.giai import GIAI
    from khuon.ke_hoach import dia_chi, equal_cell
    from rules.cong_chan import ban_doc
    cells, _ = ban_doc(before)
    out = []
    for d in ds:
        cf = GIAI[d['tab']]
        o = f"{cf['cot']['doi_tier']}{d['row']}"
        c = cells.get(cf['tab'], {})
        if d['row'] and o in c and not equal_cell(c[o], d['o']):
            out.append(dict(cell=dia_chi(cf['tab'], o), value=d['o']))
    return out


def ra_soat_tuan(tu, den, theo_ngay):
    """(c) RR tuần: tổng hợp mọi kèo đổi tier A/B, RR do đổi tier, kèo thắng bị bỏ lỡ, độ ổn định, đề xuất CHỜ DUYỆT."""
    ds = [d for v in theo_ngay.values() for d in v]
    t = tong(ds)
    ten_rr = 'RR theo R đề xuất' if RT.RDX.ap(tu) else 'RR theo tier'
    xong = [d for d in ds if d['rr'] is not None]
    md = [f'## Rà soát đổi tier A/B lúc chốt T−20 • {tu:%d/%m}–{den:%d/%m/%Y} (mục 35(c))', '']
    md.append('| Ngày | Kèo đổi | Lên A/B (T–B, RR) | Hạ khỏi A/B (thắng bị bỏ lỡ, RR nếu vào) | RR do đổi tier |')
    md.append('|---|---:|---|---|---:|')
    for ngay, v in sorted(theo_ngay.items()):
        g = tong(v)
        md.append(f"| {ngay:%d/%m} | {len(v)} | {g['lên']['thang']}–{g['lên']['thua']}, {_r(g['lên']['rr'])} | "
                  f"{g['xuống']['thang']}, {_r(g['xuống']['rr'])} | {_r(g['tất cả']['rr_doi'])} |")
    md += ['', '| Nhóm | Số kèo | Đã chấm | Thắng–Thua | ' + ten_rr + ' | RR do đổi tier |', '|---|---:|---:|---|---:|---:|']
    for k in ('lên', 'xuống', 'A↔B', 'tất cả'):
        g = t[k]
        md.append(f"| {k} | {g['n']} | {g['xong']} | {g['thang']}–{g['thua']} | {_r(g['rr'])} | {_r(g['rr_doi'])} |")
    theo = {}
    for d in xong:
        for key in (('thị trường', TT.get(d['mk'], d['mk'])), ('lý do', d.get('ly_do') or '—'), ('giải', d['tab'])):
            theo.setdefault(key, []).append(d)
    md += ['', '| Theo | Nhóm | Số kèo | RR do đổi tier |', '|---|---|---:|---:|']
    for (loai, ten), v in sorted(theo.items()):
        md.append(f"| {loai} | {ten} | {len(v)} | {_r(sum(d['rr_doi'] for d in v))} |")
    bo_lo = [d for d in xong if d['chieu'] == 'xuống' and str(d['res']).startswith('Thắng')]
    md += ['', f"Kèo thắng bị bỏ lỡ do hạ khỏi A/B: {len(bo_lo)}"
           + (' – ' + '; '.join(f"{d['tab']} {d['lab']} {TT.get(d['mk'])} ({d['o']}, {_r(d['rr'])})" for d in bo_lo) if bo_lo else '')]
    so_ngay = len(theo_ngay) or 1
    md.append(f"Độ ổn định: {len(ds)} kèo đổi tier A/B trong {so_ngay} ngày có chốt; "
              f"{sum(d['doi_cua'] for d in ds)} kèo đổi cả cửa/mốc lúc chốt; chiều đổi lên {t['lên']['n']} / xuống {t['xuống']['n']} / A↔B {t['A↔B']['n']}.")
    md += ['', dong_dx1(ds)]
    md += ['', '### Đề xuất (CHỜ NAM DUYỆT – mục 35(d), 0k(2); không tự đổi tier, ngưỡng hay quy tắc)']
    md += de_xuat(t, len(xong))
    return '\n'.join(md)


def de_xuat(t, n_xong):
    """Đề xuất có điều kiện số liệu; dưới 10 kèo đã chấm chỉ ghi theo dõi (không lấy dao động làm bài học)."""
    if n_xong < 10:
        return [f'- Mới {n_xong} kèo đổi tier A/B đã chấm (< 10): chưa đủ để rút bài học; tiếp tục theo dõi, '
                'giữ nguyên cách đổi tier ở lượt chốt.']
    out = []
    len_, xuong = t['lên'], t['xuống']
    if len_['xong'] and len_['rr'] < 0:
        out.append(f"- Kèo lên A/B lúc chốt âm ({_r(len_['rr'])} trên {len_['xong']} kèo): đề xuất chỉ vào ½R kèo vừa lên A/B "
                   'ở T−20 hoặc giữ tier phân tích trước khi lý do lên chỉ là dao động giá ≤ 0,05.')
    if xuong['xong'] and xuong['rr'] > 0:
        out.append(f"- Kèo bị hạ khỏi A/B vẫn thắng ({xuong['thang']} kèo, RR nếu vào {_r(xuong['rr'])}): đề xuất rà lại "
                   'điều kiện hạ ở lượt chốt (giá/đội hình) – có thể đang loại nhầm kèo tốt.')
    if t['tất cả']['rr_doi'] >= 0 and not out:
        out.append(f"- Đổi tier lúc chốt đang có lợi (RR do đổi tier {_r(t['tất cả']['rr_doi'])}): giữ nguyên.")
    return out or [f"- RR do đổi tier {_r(t['tất cả']['rr_doi'])}: chưa có quy luật rõ, tiếp tục theo dõi."]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest='lenh', required=True)
    n = sub.add_parser('ngay'); n.add_argument('ngay')
    w = sub.add_parser('tuan'); w.add_argument('tu'); w.add_argument('den')
    for p in (n, w):
        p.add_argument('--doc-lai'); p.add_argument('--thu-muc-ket-qua', default=str(ROOT / 'results'))
        p.add_argument('--ra')
    n.add_argument('--ket-qua'); n.add_argument('--ke-hoach')
    a = ap.parse_args()
    sheet = ket_qua_sheet(json.loads(Path(a.doc_lai).read_text(encoding='utf-8'))) if a.doc_lai else None
    if a.lenh == 'ngay':
        ds, thieu = dung_lai(a.ngay, a.thu_muc_ket_qua)
        kq = json.loads(Path(a.ket_qua).read_text(encoding='utf-8')).get('keo') if a.ket_qua else None
        md, _ = bang_ngay(a.ngay, gan_ket_qua(ds, kq, sheet))
        if a.ke_hoach:
            if sheet is None:
                raise SystemExit('DỪNG – cần --doc-lai (đọc cả cột đổi tier) để lập kế hoạch bù ô')
            Path(a.ke_hoach).write_text(json.dumps(ke_hoach_bm(ds, json.loads(Path(a.doc_lai).read_text(encoding='utf-8'))),
                                                   ensure_ascii=False, indent=1), encoding='utf-8')
    else:
        tu, den = dt.date.fromisoformat(a.tu), dt.date.fromisoformat(a.den)
        theo, thieu = {}, []
        d = tu
        while d <= den:
            ds, th = dung_lai(d, a.thu_muc_ket_qua)
            thieu += th
            if ds:
                kq_path = Path(a.thu_muc_ket_qua) / f'ket_qua_{d:%d-%m}.json'
                kq = json.loads(kq_path.read_text(encoding='utf-8')).get('keo') if kq_path.exists() else None
                theo[d] = gan_ket_qua(ds, kq, sheet)
            d += dt.timedelta(days=1)
        # mục 46: tuần có cả ngày trước và từ 24/12 → hai bản RR riêng, không cộng chung
        md = '\n\n'.join(ra_soat_tuan(x, y, {k: v for k, v in theo.items() if x <= k <= y}) for x, y in RT.RDX.tach_ky(tu, den))
    if thieu:
        md += '\n\nThiếu hồ sơ: ' + '; '.join(thieu)
    if a.ra:
        Path(a.ra).write_text(md + '\n', encoding='utf-8')
    print(md)


if __name__ == '__main__':
    main()
