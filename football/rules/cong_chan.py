"""Cổng xuất kế hoạch. Chỉ đọc bản sao ô Sheet và áp thay đổi trong bộ nhớ."""
import argparse
import datetime as dt
import json
import os
import sys
from collections import defaultdict
from pathlib import Path
from tempfile import NamedTemporaryFile
from uuid import uuid4

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from khuon import hien_thi as HT, kiem_du
from khuon.giai import GIAI
from khuon.dinh_danh import HET_KEO, doi_key, nhan_tran, thi_truong
from khuon.ke_hoach import (
    addr, coord, dia_chi, equal_cell, grid, ke_hoach_o, o_gia_tri, requests_ke_hoach, simulate, tach_o,
)
from rules import a1_sync, audit, kiem_lech_tt, la_liga_44 as L44, r_de_xuat as RDX

def doc(path):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError,ValueError) as exc:
        raise ValueError(f'{path}: {exc}') from exc


def doc_bat_buoc(path,bien_ban=None):
    try:
        return doc(path)
    except ValueError as exc:
        bao_loi([str(exc)],bien_ban)


def ghi(path, value):
    """Đổi tên cùng thư mục để luồng đọc chỉ thấy tệp JSON hoàn chỉnh."""
    path = Path(path)
    with NamedTemporaryFile(mode='w', encoding='utf-8', dir=path.parent, delete=False) as tmp:
        temp = Path(tmp.name)
        try:
            json.dump(value, tmp, ensure_ascii=False, default=str)
            tmp.close()
            temp.replace(path)
        finally:
            temp.unlink(missing_ok=True)


def _range(block):
    raw_tab, span = block['range'].rsplit('!',1)
    first, _, last = span.partition(':')
    tab,first = tach_o(f'{raw_tab}!{first}')
    c0,r0 = coord(first)
    c1, r1 = coord(last or first)
    if c1 < c0 or r1 < r0:
        raise ValueError(f'{block["range"]}: vùng đảo chiều')
    return tab,c0,r0,c1,r1


def ban_doc(blocks):
    """Danh sách range/values từ get_values, gồm cả phạm vi ô trống đã đọc."""
    cells = defaultdict(dict)
    areas = defaultdict(list)
    for block in blocks:
        tab, c0, r0, c1, r1 = _range(block)
        normalized = dict(block, range=f'{tab}!{addr(c0,r0)}:{addr(c1,r1)}')
        cells[tab].update(grid(normalized))
        areas[tab].append((c0, r0, c1, r1))
    return cells, areas


def _updates(plan):
    updates = defaultdict(list)
    for tab, cell, value in o_gia_tri(plan):
        updates[tab].append(dict(cell=cell,value=value))
    return updates


def chi_o_doi(before, plan):
    cells,_ = ban_doc(before)
    return [dict(cell=dia_chi(t,c),value=v) for t,c,v in o_gia_tri(plan)
            if not equal_cell(cells[t].get(c),v)]


def _row(cells, first, last, r):
    return [cells[addr(c,r)] for c in range(coord(first+'1')[0],coord(last+'1')[0]+1)]


def _norm(values, expected):
    return [v if equal_cell(seen, v) else seen for seen, v in zip(values, expected)]


def _validation_b1(plan):
    rules = {}
    for request in requests_ke_hoach(plan):
        if 'setDataValidation' not in request:
            continue
        update = request['setDataValidation']
        area = update['range']
        if (area.get('startRowIndex', 0) <= 0 < area.get('endRowIndex', 1)
                and area.get('startColumnIndex', 0) <= 1 < area.get('endColumnIndex', 2)):
            rules[area['sheetId']] = update.get('rule')
    return rules


def _mo_phong(before, plan, ngay, payload):
    cells, areas = ban_doc(before)
    serial = (ngay-dt.date(1899,12,30)).days
    for ma, rows in payload.items():
        tab = GIAI[ma]['tab']
        col = GIAI[ma]['cot']
        for r,d in rows.items():
            placed = [cells[tab].get(f'{col[k]}{r}','') for k in ('ngay','tran','thi_truong')]
            if (any(v not in ('',None) for v in placed)
                    and (not equal_cell(placed[0],serial) or nhan_tran(placed[1])!=nhan_tran(d['lab'])
                         or (placed[2] and thi_truong(placed[2])!=d['mk']))):
                raise ValueError(f'{tab} {d["lab"]} dòng {r}: dòng đã có ngày, trận hoặc thị trường khác')
    updates = _updates(plan)
    validation = _validation_b1(plan)
    for tab, changes in updates.items():
        try:
            cells[tab] = simulate(cells[tab], changes)
        except ValueError as exc:
            raise ValueError(f'{tab}: {exc}') from exc
    con_lai = _loi_dong_thua(cells,ngay,payload)
    if con_lai:
        raise ValueError('; '.join(con_lai))
    sim = dict(keo={}, phong_do={}, trong_tai={})
    for ma, expected in payload.items():
        cf = GIAI[ma]
        tab, col = cf['tab'], cf['cot']
        C = cells[tab]
        observed = {}
        for r,d in expected.items():
            try:
                identity = _row(C,col['ngay'],col['tran'],int(r))
                if _norm(identity,[serial,d['lab']]) != [serial,d['lab']]:
                    raise ValueError(f'{tab} {d["lab"]} dòng {r}: sai ngày hoặc trận')
                observed[r] = dict(d, asy=_norm(_row(C,col['phan_tich'],col['ket_luan'],int(r)),d['asy']),
                                   odl=_norm(_row(C,col['danh_sach'],col['het_danh_sach'],int(r)),d['odl']),
                                   bk=C[f'{col["xi"]}{r}'], bl=C[f'{col["loi_da"]}{r}'])
            except KeyError as exc:
                raise ValueError(f'{tab} {d["lab"]} {exc}: ô kèo chưa có trong bản đọc') from exc
        sim['keo'][ma] = observed
        labels = {nhan_tran(d['lab']) for d in expected.values()}
        for key,end in (('phong_do','het_phong_do'),('trong_tai','het_trong_tai')):
            rows = [[r,_row(C,col['khoi'],col[end],r)] for r in _bp_rows(areas[tab],col['khoi'],col[end])
                    if equal_cell(C[f'{col["khoi"]}{r}'],serial)
                    and nhan_tran(str(C[f'{col["nhom"]}{r}']).split(' • ',1)[-1]) in labels]
            blocks = _nhom_lien_tiep(rows)
            latest = {_khoi_key(block[0][1]):block for block in blocks}
            sim[key][ma] = [row for block in latest.values() for _,row in block]
        slots = {v for v in cf['hien_thi'].values()} | {'A2','A3','L1'}
        changed_cells = {c['cell'] for c in updates[tab]}
        display = {k:C[k] for k in slots if k in C}
        for block in before:
            if _range(block)[0]!=tab:
                continue
            for cell,formula in (block.get('formulas') or {}).items():
                if cell in slots and cell not in changed_cells:
                    display[cell]=dict(value=display.get(cell,''),formula=formula)
            if 'dataValidation' in block:
                display['B1'] = dict(value=C.get('B1'),dataValidation=block['dataValidation'])
                display['ngay'] = [ngay.strftime('%d/%m/%Y')]
        if cf['sheet'] in validation:
            display['B1'] = dict(value=C.get('B1'),dataValidation=validation[cf['sheet']])
            display['ngay'] = [ngay.strftime('%d/%m/%Y')]
        if display:
            sim.setdefault('hien_thi',{})[ma] = display
        khung = HT.cong_thuc_ban_doc(before, tab)
        khung.update({c['cell']:c['value'] for c in updates[tab] if coord(c['cell'])[1]<=5})
        sim.setdefault('khung',{})[ma] = khung
        sim.setdefault('o_ghi',{})[ma] = [c['cell'] for c in updates[tab]]
    return sim, cells


def _loi_dong_thua(cells,ngay,payload):
    if ngay<dt.date(2026,12,4):
        return []
    serial=(ngay-dt.date(1899,12,30)).days
    errors=[]
    for ma,rows in payload.items():
        cf=GIAI[ma]
        C=cells[cf['tab']]
        col=cf['cot']
        keys={(nhan_tran(d['lab']),d['mk']):int(r) for r,d in rows.items()}
        for r in range(150,HET_KEO+1):
            label=C.get(f'{col["tran"]}{r}')
            if not label or not equal_cell(C.get(f'{col["ngay"]}{r}'),serial):
                continue
            key=nhan_tran(label),thi_truong(C.get(f'{col["thi_truong"]}{r}'))
            if key in keys and r!=keys[key]:
                errors.append(f'{cf["tab"]} {label}: trùng {key[1]} ở dòng {keys[key]} và {r}')
    return errors


def _bp_rows(areas,first,end):
    bounds = (coord(first+'1')[0],coord(end+'1')[0])
    return sorted({r for c0,r0,c1,r1 in areas if (c0,c1)==bounds for r in range(r0,r1+1)})


def _khoi_key(row):
    prefix, sep, label = str(row[1]).partition(' • ')
    return (str(row[0]),doi_key(prefix),nhan_tran(label)) if sep else (str(row[0]),row[1])


def _nhom_lien_tiep(rows):
    groups=[]
    for r,row in rows:
        if (not groups or r!=groups[-1][-1][0]+1
                or _khoi_key(row)!=_khoi_key(groups[-1][-1][1])
                or (len(groups[-1][-1][1])==26 and str(groups[-1][-1][1][2]).startswith('TB '))):
            groups.append([])
        groups[-1].append((r,row))
    return groups


def khoi_bo_sung(before, form, refs):
    """Sử dụng khối mới nhất của mỗi đội/trận, giữ các khối lịch sử bên ngoài."""
    cells, areas = ban_doc(before)
    plans = []
    for ma,data in form.items():
        cf = GIAI[ma]
        tab, col = cf['tab'], cf['cot']
        first = col['khoi']
        C = cells[tab]
        for end,rows,dai in ((col['het_phong_do'],data,cf.get('vung_phong_do')),
                             (col['het_trong_tai'],refs[ma],cf.get('vung_trong_tai'))):
            width = coord(end+'1')[0]-coord(first+'1')[0]+1
            positions = _bp_rows(areas[tab],first,end)
            if dai:   # A1 mục 3/4: chỉ cấp dòng trong dải khung hiển thị đọc (giai.py)
                positions = [r for r in positions if r in HT.dong_dai(dai)]
            old_rows = [(r,_row(C,first,end,r)) for r in positions]
            old_groups = {_khoi_key(block[0][1]):[r for r,_ in block]
                          for block in _nhom_lien_tiep([(r,row) for r,row in old_rows if row[0] and row[1]])}
            empty = {r for r,row in old_rows if all(v in ('',None) for v in row)}
            used = set()
            groups = defaultdict(list)
            for row in rows:
                groups[_khoi_key(row)].append(row)
            for key,group in groups.items():
                old = old_groups.get(key,[])
                allowed = (set(old)|empty)-used
                n = len(group)
                starts = old[:1] if old else positions
                start = next((r for r in starts if set(range(r,r+n)) <= allowed),None)
                if start is None:
                    raise ValueError(f'{tab} {group[0][1]} {first}:{end}: không có {n} dòng liền nhau trong bản đọc'
                                     + (f' thuộc dải {dai} (đọc đủ dải, xem hien_thi.vung_doc)' if dai else ''))
                new = set(range(start,start+n))
                for r in sorted(set(old)-new):
                    plans.append(dict(range=dia_chi(tab,f'{first}{r}:{end}{r}'),values=[['']*width]))
                plans.append(dict(range=dia_chi(tab,f'{first}{start}:{end}{start+n-1}'),values=group))
                used.update(new)
    return plans


def loi_mat_gia(before, plan):
    """C06.4: ô giá/mốc/cửa đang có trên Sheet (dòng kèo 150–HET_KEO) không được bị kế hoạch xóa trống
    (vd. tên đội nguồn giá không khớp → bộ máy tưởng chờ giá)."""
    cells,_ = ban_doc(before)
    errors = []
    for cf in GIAI.values():
        col = cf['cot']
        first = coord(col['danh_sach']+'1')[0]
        watch = {coord(col['gia']+'1')[0]:'giá (cột phân tích)'}
        watch.update({first+i:ten for i,ten in ((4,'mốc'),(5,'cửa 1'),(6,'giá 1'),(7,'cửa 2'),(8,'giá 2'))})
        for change in _updates(plan).get(cf['tab'],()):
            c,r = coord(change['cell'])
            if c not in watch or not 150<=r<=HET_KEO or change['value'] not in ('',None):
                continue
            old = cells[cf['tab']].get(change['cell'])
            if old not in ('',None):
                tran = cells[cf['tab']].get(f"{col['tran']}{r}",'')
                errors.append(f"{cf['tab']} {change['cell']} ({tran}): C06.4 kèo đang có {watch[c]} '{old}' "
                              f"bị kế hoạch xóa trống – kiểm khớp tên đội nguồn giá (khuon/dinh_danh.py)")
    return errors


def _ngay_o(v):
    """Ô ngày của dòng kèo (số ngày Google Sheets hoặc dd/mm/yyyy) → date; không đọc được → None."""
    try:
        return dt.date(1899,12,30)+dt.timedelta(days=int(float(v)))
    except (TypeError, ValueError):
        try:
            return dt.datetime.strptime(str(v),'%d/%m/%Y').date()
        except ValueError:
            return None


def loi_tier_ay(before, plan):
    """C09.7: câu chữ tier trong kết luận AY phải khớp tier AW của CHÍNH dòng đó (chỉ kiểm ô AY kế hoạch ghi):
    tier C ghi 'C • không vào' (tier khác không có cụm này); C+ ghi 'C+ • ½R'; tier khác C+ không được có 'C+ • ½R'; cụm cũ 'C+ ½R mô phỏng'
    (đọc nhầm thành tier dòng) bị chặn – C+ ở kèo khác của trận ghi 'C+ ½R ở kèo khác: <tên kèo>'.
    Trận từ 24/12 (mục 46): C+ ghi 'C+ • <x>R'; C ghi 'C • <x>R' hoặc 'C • không vào' (0R); A/B ghi 'R đề xuất <x>R'; số R phải khớp ô R đề xuất."""
    cells,_ = ban_doc(before)
    errors = []
    for cf in GIAI.values():
        col = cf['cot']
        moi = {c['cell']:c['value'] for c in _updates(plan).get(cf['tab'],())}
        c_ay = coord(col['ket_luan']+'1')[0]
        for cell,ay in moi.items():
            c,r = coord(cell)
            if c!=c_ay or not 150<=r<=HET_KEO or ay in ('',None):
                continue
            o_t = f"{col['tier']}{r}"
            t = str(moi.get(o_t) if moi.get(o_t) is not None else cells[cf['tab']].get(o_t,'')).strip()
            ay = str(ay)
            lay = lambda k: moi.get(o) if moi.get(o := f'{col[k]}{r}') is not None else cells[cf['tab']].get(o, '')   # noqa: B023,E731
            if RDX.ap(_ngay_o(lay('ngay'))):
                sai = RDX.loi_ay(ay, t, lay('nguon'))
                if sai:
                    errors.append(f"{cf['tab']} {cell} ({lay('tran')}): C09.7 kết luận lệch tier {t or '(trống)'} – {sai}")
                continue
            sai = ('C+ ½R mô phỏng' in ay and 'cụm cũ "C+ ½R mô phỏng" đọc nhầm thành tier dòng') or \
                  (t!='C+' and 'C+ • ½R' in ay and 'có "C+ • ½R"') or \
                  (t=='C' and 'C • không vào' not in ay and 'thiếu "C • không vào"') or \
                  (t!='C' and 'C • không vào' in ay and 'có "C • không vào"') or \
                  (t=='C+' and 'C+ • ½R' not in ay and 'thiếu "C+ • ½R"')
            if sai:
                tran = cells[cf['tab']].get(f"{col['tran']}{r}",'')
                errors.append(f"{cf['tab']} {cell} ({tran}): C09.7 kết luận lệch tier {t or '(trống)'} – {sai}")
    return errors


def loi_ngoai_pham_vi(before, plan, engine, *, cham=False):
    """C09.5: lượt chốt/phân tích chỉ được đổi tier (AW) và kết luận Ưu tiên/TOP (AY) ở đúng các dòng kèo
    của lượt (engine); lượt chấm (cham=True) không được đổi AW/AY dòng nào. Chặn việc một lượt ghi đè làm
    mất Ưu tiên/TOP của trận khác (Nam 05/12)."""
    cells,_ = ban_doc(before)
    pham_vi = {(GIAI[b['tab']]['tab'], int(b['row'])) for b in (engine or ()) if b.get('tab') in GIAI and b.get('row')}
    errors = []
    for cf in GIAI.values():
        col = cf['cot']
        watch = {coord(col['tier']+'1')[0]:'tier', coord(col['ket_luan']+'1')[0]:'kết luận/Ưu tiên/TOP'}
        for change in _updates(plan).get(cf['tab'],()):
            c,r = coord(change['cell'])
            if c not in watch or not 150<=r<=HET_KEO or change['value'] is None:
                continue
            old = cells[cf['tab']].get(change['cell'])
            if old in ('',None) or equal_cell(old,change['value']):
                continue
            if cham or (cf['tab'],r) not in pham_vi:
                tran = cells[cf['tab']].get(f"{col['tran']}{r}",'')
                luot = 'lượt chấm chỉ ghi kết quả' if cham else 'dòng ngoài phạm vi lượt'
                errors.append(f"{cf['tab']} {change['cell']} ({tran}): C09.5 {luot} – kế hoạch đổi {watch[c]} đang có "
                              f"'{str(old)[:40]}' (giữ Ưu tiên/TOP của trận khác)")
    return errors


def loi_gia_nguoi_dung(ngay, engine, giai, keo=None, *, gia=None):
    """C06.5 (Nam 08/12): mọi kèo người dùng đã gửi giá phải mang đúng mốc + giá đó trong bộ máy và ô giá trên Sheet
    (bản mô phỏng/đọc ngược). Thiếu hoặc lệch bất kỳ kèo nào → chặn. Chỉ xét trận có trong engine của lượt."""
    from khuon.dinh_danh import doi_key
    path = Path(gia) if gia else Path(__file__).resolve().parents[1]/'khuon'/'gia'/ngay.isoformat()/'nguoi_dung.json'
    if not path.exists():
        return []
    user = json.loads(path.read_text(encoding='utf-8'))
    errors = []
    for ma in giai:
        for label, markets in (user.get(ma) or {}).items():
            h, _, w = label.partition(' – ')
            key = (doi_key(h), doi_key(w))
            if not any(b.get('tab')==ma and nhan_tran(b.get('lab'))==key for b in engine):
                continue   # trận ngoài lượt (chốt --tran): không xét
            for mk, value in markets.items():
                rec = [b for b in engine if b.get('tab')==ma and b.get('mk')==mk
                       and nhan_tran(b.get('lab'))==key]
                if not rec:
                    errors.append(f'{ma} {label} {mk}: C06.5 có giá người dùng nhưng bộ máy không có kèo'); continue
                b = rec[0]
                line, o1, o2 = (float(v) for v in value)
                odds = [z.get('odds') for z in b.get('sides') or []]
                if b.get('line') is None or float(b['line'])!=line or odds!=[o1,o2] or not b.get('odds'):
                    errors.append(f'{ma} dòng {b.get("row")} {label} {mk}: C06.5 giá người dùng {value} chưa ghi đúng '
                                  f'(bộ máy mốc {b.get("line")}, giá {odds}, cửa chọn {b.get("odds")})')
                    continue
                if keo is not None:
                    d = (keo.get(ma) or {}).get(str(b['row'])) or (keo.get(ma) or {}).get(b['row'])
                    shown = (d or {}).get('asy',[None,None])[1] if d else None
                    if d is None or not equal_cell(shown, b['odds']):
                        errors.append(f'{ma} dòng {b["row"]} {label} {mk}: C06.5 ô giá trên Sheet {shown!r} ≠ giá người dùng {b["odds"]}')
    return errors


def kiem(ngay, engine, payload, before, plan, *, giai, ket_qua=None, rr=None, meta=None, notes=None):
    """Kiểm chính kế hoạch sẽ ghi. A1 gọi toàn bộ ca kiem_thu."""
    errors = []
    try:
        a1_sync.require(meta or os.environ.get('A1_META'), notes or os.environ.get('A1_NOTES'))
    except (a1_sync.Lech, OSError, ValueError) as exc:
        return [str(exc)]
    try:
        payload = {ma: {str(r): d for r,d in rows.items()} for ma,rows in payload.items()}
        sim, cells = _mo_phong(before,plan,ngay,payload)
        errors.extend(loi_mat_gia(before,plan))
        errors.extend(loi_ngoai_pham_vi(before,plan,engine,cham=ket_qua is not None))
        errors.extend(loi_tier_ay(before,plan))
        errors.extend(audit._kiem(payload,sim['keo'],ngay=ngay))
        if ngay>=dt.date(2026,12,4):
            if ket_qua is None and ke_hoach_o(plan):
                errors.extend(f"{b['tab']} dòng {b['row']}: mục 0(l) thiếu hồ sơ chuỗi nguồn"
                              for b in engine if not b.get('nguon_muc'))
            errors.extend(kiem_lech_tt.kiem(engine,ngay)[0])
            if ket_qua is None:
                errors.extend(RDX.loi_ho_so(engine,payload))   # mục 46: R đề xuất đúng cách tính, đúng trần, khớp Sheet
            if ket_qua is None:   # mục 44: lý do ghi ở ô kết luận phải khớp EV và bước hạ trong hồ sơ
                errors.extend(f"{b['tab']} dòng {b['row']} {b['mk']}: {z}" for b in engine
                              for z in L44.loi_chu(b,((payload.get(b['tab'],{}).get(str(b['row'])) or {}).get('asy') or ['']*7)[6]))
            if ket_qua is None and any(b.get('tab') in L44.GIAI for b in engine) and (ly:=L44.chan_han(ngay)):   # mục 44(g)
                errors.append(ly)
            if ket_qua is None and ngay>=dt.date(2026,12,8):   # C06.5: đủ giá người dùng trên bộ máy và Sheet
                errors.extend(loi_gia_nguoi_dung(ngay,engine,giai,sim.get('keo')))
            errors.extend(kiem_du.kiem(payload,sim,giai,engine=engine))
            if ket_qua is None and ngay>=dt.date(2026,12,5):   # mục 32: kế hoạch phân tích/chốt phải theo khuôn tinh gọn
                errors.extend(f"{ma} dòng {r}: C32.3 kế hoạch chưa theo khuôn tinh gọn mục 32 (thiếu hồ sơ nguon_chi_tiet)"
                              for ma,rows in payload.items() for r,d in rows.items() if 'nguon_chi_tiet' not in d)
            if ket_qua is None:   # A1 mục 17/3/4: khung hiển thị chung + dải phong độ/trọng tài (C17.8, C3.2, C4.2)
                for ma in payload:
                    errors.extend(HT.loi_khung(ma,sim['khung'][ma],[(ngay-dt.date(1899,12,30)).days]))
                    errors.extend(HT.loi_nguon_khung(ma,sim['khung'][ma]))   # mục 32(d) C32.4
                    errors.extend(HT.loi_dai(ma,sim['o_ghi'][ma]))
        if ket_qua is not None:
            errors.extend(kiem_du.kiem_ket_qua(cells,ket_qua,rr))
    except (KeyError, IndexError, TypeError, ValueError, OSError) as exc:
        errors.append(f'Mục 0/17: dữ liệu mô phỏng không hợp lệ: {exc}')
    return list(dict.fromkeys(errors))


def bao_loi(errors,bien_ban=None):
    if bien_ban:
        Path(bien_ban).parent.mkdir(parents=True,exist_ok=True)
        ghi(bien_ban,dict(ket_qua='BỊ CHẶN',loi=errors))
    print(f'CỔNG BỊ CHẶN – {len(errors)} lỗi', file=sys.stderr)
    for error in errors:
        print(f' - {error}', file=sys.stderr)
    raise SystemExit(1)


def ghi_chu_tier_ke_hoach(before, plan, ngay, engine, theo_doi=None):
    """A1 mục 9(g): ghi chú thay đổi tier/Ưu tiên/TOP so với Sheet (ô C1). Mục 36 (ĐANG THỬ): nối phần theo dõi
    Shadow / lý do đổi tier / nhãn giá của các dòng trong lượt (theo_doi; mặc định mọi dòng engine)."""
    from khuon import ghi_chu_tier as GC
    from rules import thu_36
    truoc,_ = ban_doc(before)
    updates = _updates(plan)
    serial = (ngay-dt.date(1899,12,30)).days
    out = []
    for ma, cf in GIAI.items():
        dong = {int(b['row']) for b in engine if b.get('tab')==ma and b.get('row')}
        if not dong:
            continue
        sau = simulate(dict(truoc[cf['tab']]), updates.get(cf['tab'],[]))
        notes = next((b['ghi_chu_cot_a'] for b in before if _range(b)[0]==cf['tab'] and 'ghi_chu_cot_a' in b), None)
        them = [x for b in (engine if theo_doi is None else theo_doi) if b.get('tab')==ma for x in thu_36.dong_ghi_chu(b)]
        out += GC.ke_hoach(truoc[cf['tab']], sau, serial, ma, dong, f'{ngay:%d/%m/%Y}', notes, them)
    return out


def xuat(path, ngay, engine, payload, before, plan, *, ho_so=(), bien_ban=None, theo_doi=None, **options):
    errors = kiem(ngay,engine,payload,before,plan,**options)
    if errors:
        bao_loi(errors,bien_ban)
    cells = ke_hoach_o(plan)
    ghi_chu = ghi_chu_tier_ke_hoach(before,plan,ngay,engine,theo_doi) if options.get('ket_qua') is None else []
    if path is not None:
        path=Path(path)
        version=f'{a1_sync.version()}-{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}-{uuid4().hex[:12]}'
        for ma in options['giai']:
            archive=path.parent/'ho_so'/str(ngay)/ma/version
            archive.mkdir(parents=True)
            ghi(archive/'engine.json',[b for b in engine if b['tab']==ma])
            ghi(archive/'sheet_engine.json',{ma:payload[ma]})
            ghi(archive/'doc_lai.json',[b for b in before if _range(b)[0] in (GIAI[ma]['tab'],kiem_du.RR_TAB)])
            ghi(archive/'ke_hoach.json',[c for c in cells if tach_o(c['cell'])[0] in (GIAI[ma]['tab'],kiem_du.RR_TAB)])
            ghi(archive/'a1_meta.json',doc(options.get('meta') or os.environ['A1_META']))
            notes=options.get('notes') or os.environ.get('A1_NOTES')
            if notes:
                ghi(archive/'a1_notes.json',doc(notes))
            for filename,data in ho_so:
                if not Path(filename).name.startswith(('engine_','sheet_engine_')):
                    if Path(filename).name.startswith('phong_do_') and not Path(filename).name.startswith(f'phong_do_{ma}_'):
                        continue
                    ghi(archive/Path(filename).name,data)
    for filename, data in ho_so:
        ghi(filename,data)
    if path is not None:
        requests = requests_ke_hoach(plan)
        ghi(path,[*cells,*ghi_chu, {'requests':requests}] if requests else [*cells,*ghi_chu])
        for g in ghi_chu:
            print(f"Mục 9(g)/36 ghi chú C1 → '{g['tab']}'!{g['cell']}:\n{g['value']}" if g['value']
                  else f"Mục 9(g) chuyển ghi chú cũ khỏi '{g['tab']}'!{g['cell']} (khối dịch dòng) → xóa ở ô cũ")
    if bien_ban:
        Path(bien_ban).parent.mkdir(parents=True,exist_ok=True)
        ghi(bien_ban,dict(ket_qua='ĐẠT',loi=[],ngay=str(ngay),keo=len(engine),o=len(cells)))
    print(f'CỔNG ĐẠT – 0 lỗi • {ngay:%d/%m/%Y} • {len(engine)} kèo')
    return len(cells)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--ngay', required=True, type=dt.date.fromisoformat)
    ap.add_argument('--giai',required=True)
    ap.add_argument('--engine', required=True)
    ap.add_argument('--sheet-engine', required=True)
    ap.add_argument('--doc-lai', required=True)
    ap.add_argument('--ke-hoach', required=True)
    ap.add_argument('--bien-ban',type=Path)
    args = ap.parse_args()
    leagues = args.giai.split(',')
    inputs = []
    errors = []
    for path in (args.engine,args.sheet_engine,args.doc_lai,args.ke_hoach):
        try:
            inputs.append(doc(path))
        except ValueError as exc:
            errors.append(str(exc))
    if errors:
        try:
            a1_sync.require(os.environ.get('A1_META'),os.environ.get('A1_NOTES'))
        except a1_sync.Lech as exc:
            errors.append(str(exc))
        bao_loi(errors,args.bien_ban)
    engine,payload,before,plan=inputs
    xuat(None,args.ngay,[d for d in engine if d['tab'] in leagues],
         {ma:rows for ma,rows in payload.items() if ma in leagues},
         before,plan,giai=leagues,bien_ban=args.bien_ban)


if __name__ == '__main__':
    try:
        main()
    except (TypeError,AttributeError,KeyError,ValueError) as exc:
        bao_loi([f'Đầu vào cổng không hợp lệ: {exc}'])
