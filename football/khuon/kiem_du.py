"""Kiểm checklist ngày trên bản đọc lại hoặc bản mô phỏng kế hoạch."""
import argparse
import datetime as dt
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from khuon.giai import GIAI
from khuon.ke_hoach import addr, coord, equal_cell
from khuon.trinh_bay import chk, vn_num
from rules.noi_dung import loi_keo, loi_trong_tai, loi_phong_do, loi_hien_thi


def kiem(payload, sim, giai, *, engine=None):
    errors = []
    indexed = {(b['tab'],str(b['row'])): b for b in engine or ()}
    if engine is not None and len(indexed) != len(engine):
        errors.append('Mục 17 AQ:BL: trùng dòng trong engine')
    if engine is not None and set(indexed) != {(ma,str(r)) for ma,rows in payload.items() for r in rows}:
        errors.append('Mục 17 AQ:BL: danh sách dòng engine và sheet_engine khác nhau')
    for ma in giai:
        rows = sim['keo'].get(ma,{})
        if set(rows) != set(payload.get(ma,{})) or not rows:
            errors.append(f'{ma} AQ:BL: thiếu dòng kèo')
        form = sim['phong_do'].get(ma,[])
        refs = sim['trong_tai'].get(ma,[])
        matches = defaultdict(list)
        h1_form = {r[1]:re.search(r'Góc H1 (\d+)/(\d+)',r[25] or '')
                   for r in form if len(r)==26 and str(r[2]).startswith('TB ')}
        for r,d in rows.items():
            matches[d['mid']].append(d['mk'])
            b = indexed.get((ma,str(r)))
            if b is None:
                continue
            prefix = f'{ma} {d["lab"]}'
            if any(b.get(k)!=d.get(k) for k in ('mid','mk','lab','t','steps','pri','top','fotmob')):
                errors.append(f'{prefix} AW{r}:AY{r}: mục 0/17 hồ sơ engine lệch sheet_engine')
            label=' • Đã kiểm quy chuẩn: '
            seen=(d['asy'][6] or '').partition(label)[2].split(' • [',1)[0].removesuffix('.')
            if seen!=vn_num(chk(b['steps'])).removeprefix(label):
                errors.append(f'{prefix} AY{r}: mục 0(j) trạng thái kiểm lệch bước có dữ liệu')
            if d['mk']=='h1':
                teams = d['lab'].replace(' (Nhà)','').replace(' (Khách)','').split(' – ')
                counts = [h1_form.get(f'{team} • {d["lab"]}') for team in teams]
                if not all(m and 0<=int(m[1])<=int(m[2])<=10 for m in counts) or (
                        tuple(int(m[1]) for m in counts)!=tuple(b.get('n_h1') or ())):
                    errors.append(f'{prefix} AU{r}/CO: mục 3/15 cỡ mẫu góc H1 không khớp')
                elif min(int(m[1]) for m in counts)<8 and (
                        b.get('line') is not None or d['t']!='C' or 'chờ số liệu góc H1' not in d['asy'][6]):
                    errors.append(f'{prefix} AY{r}: mục 15 góc H1 dưới 8 mẫu phải chờ số liệu')
        for mid, markets in matches.items():
            if sorted(markets)!=sorted(GIAI[ma]['tt']):
                errors.append(f'{ma} {mid} AQ:BL: mục 17/31 thiếu hoặc trùng thị trường của trận')
        errors.extend(f'{ma} {e}' for e in loi_keo(rows))
        errors.extend(f'{ma} BP:CO {e}' for e in loi_phong_do(rows,form))
        errors.extend(f'{ma} BP:BZ {e}' for e in loi_trong_tai({d['lab'] for d in rows.values()},refs))
        if 'hien_thi' in sim:
            errors.extend(f'{ma} {e}' for e in loi_hien_thi(sim['hien_thi'].get(ma,{})))
    return errors


def kiem_ket_qua(cells, rows, rr):
    errors = []
    for o in rows:
        r = o['row']
        tab = GIAI[o['tab']]['tab']
        az, ba = (cells[tab].get(f'{c}{r}') for c in ('AZ','BA'))
        expected = '' if o['res']=='Không có giá' else o['res']
        if not az or az!=o['az'] or ba!=expected:
            errors.append(f'{tab} {o["lab"]} AZ{r}:BA{r}: mục 13 thiếu thực tế, kết quả hoặc lý do chờ')
    if rr is not None:
        start, table = rr
        weekly = cells['Tổng kết RR tuần']
        first = coord('N1')[0]
        if any(not equal_cell(v,weekly.get(addr(c,r))) for r,line in enumerate(table,start)
               for c,v in enumerate(line,first)):
            errors.append(f'Tổng kết RR tuần N{start}:V{start+len(table)-1}: mục 26(d) thiếu bảng RR')
    return errors


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--ngay',required=True,type=dt.date.fromisoformat)
    ap.add_argument('--giai',required=True)
    ap.add_argument('--sau-tran',action='store_true')
    ap.add_argument('--ma-tep')
    ap.add_argument('--mo-phong',help='JSON gồm keo, phong_do, trong_tai theo mã giải')
    a = ap.parse_args()
    dk = a.ma_tep or a.ngay.strftime('%d-%m')
    leagues = a.giai.split(',')
    errors = []

    def read(path, fallback):
        try:
            return json.loads(Path(path).read_text(encoding='utf-8'))
        except OSError:
            errors.append(f'Thiếu {path}')
            return fallback

    engine = [o for o in read(f'results/engine_{dk}.json',[]) if o['tab'] in leagues]
    payload = {ma: rows for ma,rows in read(f'results/sheet_engine_{dk}.json',{}).items() if ma in leagues}
    if a.mo_phong:
        sim = read(a.mo_phong,dict(keo={},phong_do={},trong_tai={}))
    else:
        read(f'results/ke_hoach_ghi_{dk}.json',[])
        sim = dict(keo=payload,
                   phong_do={ma:read(f'results/phong_do_{ma}_{dk}.json',[]) for ma in leagues},
                   trong_tai={ma:read(f'results/phong_do_{ma}_{dk}_trong_tai.json',[]) for ma in leagues})
    errors.extend(kiem(payload,sim,leagues,engine=engine))
    if a.sau_tran:
        read(f'results/ke_hoach_ghi_ket_qua_{dk}.json',[])
    print(f'=== VÙNG SHEET PHẢI ĐỌC LẠI (B1 = {a.ngay:%d/%m/%Y}) ===')
    for ma in leagues:
        print(f'{GIAI[ma]["tab"]}: B1, AQ150:AY399, BB150:BL399, TOP/Ưu tiên, phong độ và trọng tài ở L'
              + (' • AZ:BA và RR ngày' if a.sau_tran else ''))
    if errors:
        print('CHƯA ĐỦ')
        for error in errors:
            print(' -',error)
    else:
        print('ĐẠT – 0 lỗi')
    return bool(errors)


if __name__=='__main__':
    sys.exit(main())
