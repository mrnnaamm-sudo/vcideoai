"""Cổng xuất kế hoạch. Chỉ đọc bản sao ô Sheet và áp thay đổi trong bộ nhớ."""
import argparse
import datetime as dt
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path
from tempfile import NamedTemporaryFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from khuon import kiem_du
from khuon.giai import GIAI
from khuon.ke_hoach import addr, coord, equal_cell, grid, simulate
from rules import a1_sync, audit, kiem_lech_tt

def doc(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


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
    tab, span = block['range'].rsplit('!', 1)
    first, _, last = span.partition(':')
    c0, r0 = coord(first)
    c1, r1 = coord(last or first)
    if c1 < c0 or r1 < r0:
        raise ValueError(f'{tab} {span}: vùng đảo chiều')
    return tab.strip("'"), c0, r0, c1, r1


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
    if isinstance(plan, dict):
        return {plan['tab']: plan['changes']}
    updates = defaultdict(list)
    for block in plan:
        tab, c0, r0, c1, r1 = _range(block)
        values = block['values']
        if len(values) != r1-r0+1 or any(len(row) != c1-c0+1 for row in values):
            raise ValueError(f"{block['range']}: kích thước values khác phạm vi ghi")
        for r, row in enumerate(values, r0):
            updates[tab].extend(dict(cell=addr(c,r), value=value)
                                for c, value in enumerate(row,c0) if value is not None)
    return updates


def chi_o_doi(before, plan):
    cells,_=ban_doc(before)
    result=[]
    for block in plan:
        tab,c0,r0,_,_=_range(block)
        values=[[None if equal_cell(cells[tab].get(addr(c,r)),v) else v
                 for c,v in enumerate(row,c0)] for r,row in enumerate(block['values'],r0)]
        if any(v is not None for row in values for v in row):
            result.append(dict(block,values=values))
    return result


def _row(cells, first, last, r):
    return [cells[addr(c,r)] for c in range(coord(first+'1')[0],coord(last+'1')[0]+1)]


def _norm(values, expected):
    return [v if equal_cell(seen, v) else seen for seen, v in zip(values, expected)]


def _mo_phong(before, plan, ngay, payload):
    cells, areas = ban_doc(before)
    # Đối chiếu sơ đồ dòng với bản đọc hiện tại trước khi áp giá trị mới.
    serial = (ngay-dt.date(1899,12,30)).days
    for ma, rows in payload.items():
        tab=GIAI[ma]['tab']
        for r,d in rows.items():
            placed=[cells[tab].get(f'{c}{r}','') for c in ('AQ','AR')]
            if any(v not in ('',None) for v in placed) and _norm(placed,[serial,d['lab']])!=[serial,d['lab']]:
                raise ValueError(f'{tab} {d["lab"]} AQ{r}:AR{r}: dòng đã có trận hoặc ngày khác')
    for tab, changes in _updates(plan).items():
        try:
            cells[tab] = simulate(cells[tab], changes)
        except ValueError as exc:
            raise ValueError(f'{tab}: {exc}') from exc
    sim = dict(keo={}, phong_do={}, trong_tai={})
    for ma, expected in payload.items():
        tab = GIAI[ma]['tab']
        C = cells[tab]
        observed = {}
        for r, d in expected.items():
            try:
                identity = _row(C,'AQ','AR',int(r))
                if _norm(identity, [serial, d['lab']]) != [serial, d['lab']]:
                    raise ValueError(f'{tab} {d["lab"]} AQ{r}:AR{r}: sai ngày hoặc trận')
                observed[r] = dict(d, asy=_norm(_row(C,'AS','AY',int(r)),d['asy']),
                                   odl=_norm(_row(C,'BB','BJ',int(r)),d['odl']),
                                   bk=C[f'BK{r}'], bl=C[f'BL{r}'])
            except KeyError as exc:
                raise ValueError(f'{tab} {d["lab"]} {exc}: ô kèo chưa có trong bản đọc') from exc
        sim['keo'][ma] = observed
        for key, end in (('phong_do','CO'),('trong_tai','BZ')):
            sim[key][ma] = [_row(C,'BP',end,r) for r in _bp_rows(areas[tab],end)
                            if equal_cell(C[f'BP{r}'], serial)]
    return sim, cells


def _bp_rows(areas, end):
    bounds = (coord('BP1')[0], coord(end+'1')[0])
    return sorted({r for c0,r0,c1,r1 in areas if (c0,c1)==bounds for r in range(r0,r1+1)})


def khoi_bo_sung(before, form, refs):
    """Dùng lại nhóm của ngày/trận trong bản đọc, hoặc cấp đoạn trống đủ dài."""
    cells, areas = ban_doc(before)
    plans = []
    for ma, data in form.items():
        tab = GIAI[ma]['tab']
        C = cells[tab]
        for end, rows in (('CO',data),('BZ',refs[ma])):
            endcol = coord(end+'1')[0]
            width = endcol - coord('BP1')[0] + 1
            positions = _bp_rows(areas[tab],end)
            groups = defaultdict(list)
            for row in rows:
                groups[(row[0],row[1])].append(row)
            used = set()
            for (serial, label), group in groups.items():
                old = [r for r in positions if equal_cell(C[f'BP{r}'],serial) and C[f'BQ{r}']==label]
                allowed = set(old) | {r for r in positions if not any(v not in ('',None)
                                                                      for v in _row(C,'BP',end,r))}
                n = len(group)
                starts = old[:1] + positions
                start = next((r for r in starts if set(range(r,r+n)) <= allowed-used), None)
                if start is None:
                    raise ValueError(f'{tab} {label} BP:{end}: không có {n} dòng trống liền nhau trong bản đọc')
                new = set(range(start,start+n))
                for r in set(old)-new:
                    plans.append(dict(range=f"'{tab}'!BP{r}:{end}{r}", values=[['']*width]))
                plans.append(dict(range=f"'{tab}'!BP{start}:{end}{start+n-1}",values=group))
                used.update(new)
    return plans


def kiem(ngay, engine, payload, before, plan, *, giai, ket_qua=None, rr=None, meta=None, notes=None):
    """Kiểm chính kế hoạch sẽ ghi. A1 gọi toàn bộ ca kiem_thu."""
    errors = []
    try:
        a1_sync.check(meta or os.environ.get('A1_META'), notes or os.environ.get('A1_NOTES'))
    except (a1_sync.Lech, OSError, ValueError) as exc:
        errors.append(str(exc))
    try:
        payload = {ma: {str(r): d for r,d in rows.items()} for ma,rows in payload.items()}
        sim, cells = _mo_phong(before,plan,ngay,payload)
        errors.extend(audit.kiem(payload,sim['keo']))
        errors.extend(kiem_lech_tt.kiem(engine,ngay)[0])
        errors.extend(kiem_du.kiem(payload,sim,giai,engine=engine))
        if ket_qua is not None:
            errors.extend(kiem_du.kiem_ket_qua(cells,ket_qua,rr))
    except (KeyError, IndexError, TypeError, ValueError, OSError) as exc:
        errors.append(f'Mục 0/17: dữ liệu mô phỏng không hợp lệ: {exc}')
    return list(dict.fromkeys(errors))


def bao_loi(errors):
    print(f'CỔNG BỊ CHẶN – {len(errors)} lỗi', file=sys.stderr)
    for error in errors:
        print(f' - {error}', file=sys.stderr)
    raise SystemExit(1)


def xuat(path, ngay, engine, payload, before, plan, *, ho_so=(), **options):
    errors = kiem(ngay,engine,payload,before,plan,**options)
    if errors:
        bao_loi(errors)
    for filename, data in ho_so:
        ghi(filename,data)
    if path is not None:
        ghi(path,plan)
    print(f'CỔNG ĐẠT – 0 lỗi • {ngay:%d/%m/%Y} • {len(engine)} kèo')


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--ngay', required=True, type=dt.date.fromisoformat)
    ap.add_argument('--giai',required=True)
    ap.add_argument('--engine', required=True)
    ap.add_argument('--sheet-engine', required=True)
    ap.add_argument('--doc-lai', required=True)
    ap.add_argument('--ke-hoach', required=True)
    args = ap.parse_args()
    leagues = args.giai.split(',')
    xuat(None,args.ngay,[d for d in doc(args.engine) if d['tab'] in leagues],
         {ma: rows for ma,rows in doc(args.sheet_engine).items() if ma in leagues},
         doc(args.doc_lai),doc(args.ke_hoach),giai=leagues)


if __name__ == '__main__':
    main()
