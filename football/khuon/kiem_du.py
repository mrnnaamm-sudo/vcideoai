"""Kiểm checklist ngày trên bản đọc lại hoặc bản mô phỏng kế hoạch."""
import argparse
import datetime as dt
import json
import re
from collections import Counter
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from khuon.giai import GIAI
from khuon.ke_hoach import addr, coord, equal_cell
from khuon.trinh_bay import chk, vn_num
from rules.noi_dung import loi_keo, loi_trong_tai, loi_phong_do, loi_hien_thi


RR_TAB="Tổng kết RR tuần"


def kiem(payload, sim, giai, *, engine=None):
    errors = []
    indexed = {(b['tab'],str(b['row'])): b for b in engine or ()}
    if engine is not None and len(indexed) != len(engine):
        errors.append('Mục 17 AQ:BL: trùng dòng trong engine')
    if engine is not None and set(indexed) != {(ma,str(r)) for ma,rows in payload.items() for r in rows}:
        errors.append('Mục 17 AQ:BL: danh sách dòng engine và sheet_engine khác nhau')
    keys=[tuple(o['identity']) for o in engine or () if o.get('identity')]
    if len(keys)!=len(set(keys)):
        errors.append('Mục 17: trùng khóa ngày, trận, thị trường, đội')
    match_details={b['mid']:b for b in engine or () if b['mk']=='hc'}
    for ma in giai:
        cot=GIAI[ma]['cot']
        rows = sim['keo'].get(ma,{})
        if set(rows) != set(payload.get(ma,{})) or not rows:
            errors.append(f'{ma} {cot["ngay"]}:{cot["loi_da"]}: thiếu dòng kèo')
        form = sim['phong_do'].get(ma,[])
        refs = sim['trong_tai'].get(ma,[])
        matches = defaultdict(list)
        h1_form = {r[1]:re.search(r'Góc H1 (\d+)/(\d+)',r[25] or '')
                   for r in form if len(r)==26 and str(r[2]).startswith('TB ')}
        ft_form=Counter(r[1] for r in form if len(r)==26 and not str(r[2]).startswith('TB ')
                        and r[11] not in ('',None) and (ma=='J1' or r[19] not in ('',None)))
        # Mục 15 (08/12): trận không có giá thẻ chỉ xét số liệu góc
        ft_goc=Counter(r[1] for r in form if len(r)==26 and not str(r[2]).startswith('TB ')
                       and r[11] not in ('',None))
        co_the={o['mid'] for o in engine or () if o.get('mk')=='card' and o.get('odds')}
        ser_tran={}
        for r,d in rows.items():
            matches[d['mid']].append(d['mk'])
            ser_tran[d['mid']]=(d.get('odl') or [None])[0]
            b = indexed.get((ma,str(r)))
            if b is None:
                continue
            prefix = f'{ma} {d["lab"]}'
            if any(b.get(k)!=d.get(k) for k in ('mid','mk','lab','t','steps','pri','top','fotmob','identity','kiem','nguon_muc')):
                errors.append(f'{prefix} AW{r}:AY{r}: mục 0/17 hồ sơ engine lệch sheet_engine')
            label=' • Đã kiểm quy chuẩn: '
            seen=(d['asy'][6] or '').partition(label)[2].split(' • [',1)[0].removesuffix('.')
            if seen!=vn_num(chk(b['steps'],b.get('kiem'))).removeprefix(label):
                errors.append(f'{prefix} AY{r}: mục 0(j) trạng thái kiểm lệch bước có dữ liệu')
            current=match_details.get(b['mid'],{})
            status=b.get('kiem') or {}
            sourced=b.get('nguon_muc') or {}
            if (sourced.get('xi',{}).get('trang_thai')=='Đủ nguồn' and
                    (len(b.get('xi_chinh_thuc') or ())!=2 or
                     not all(len(set(x))==11 for x in b['xi_chinh_thuc']))):
                errors.append(f'{prefix} dòng {r}: mục 27 dấu vết chính thức thiếu 11 cầu thủ mỗi đội')
            if current.get('luc_luong') is not None and status.get('7')=='✓' and not (
                    len(current['luc_luong'])==2 and all(x.get('du') for x in current['luc_luong'])):
                errors.append(f'{prefix} dòng {r}: mục 7 có ✓ khi chưa đối chiếu đủ lực lượng')
            if current.get('lich') is not None and status.get('23')=='✓' and not (
                    len(current['lich'])==2 and all(s.get('rank') and (s.get('goal_confirmed') or s.get('goal_basis')=='BXH')
                    and s.get('goal_source') and s.get('rest') is not None and s.get('next') for s in current['lich'])):
                errors.append(f'{prefix} dòng {r}: mục 23 có ✓ khi thiếu lịch, BXH hoặc mục tiêu có nguồn')
            if 'h2h_moc' in b and b.get('identity') and status.get('31')=='✓':
                from rules.h2h import gia_tri
                line,side=b['h2h_moc']
                if line is None or side is None or not any(not q.get('cu')
                        and gia_tri(b['mk'],q,b['identity'][3]) is not None for q in current.get('h2h_matches') or ()):
                    errors.append(f'{prefix} dòng {r}: mục 31 có ✓ khi thiếu đối đầu của thị trường')
            if b['mk']=='hc' and b.get('mau_tran'):
                from khuon.nap import xgsum
                if list(b['xg'])!=[xgsum(sample) for sample in b['mau_tran']]:
                    errors.append(f'{prefix} dòng {r}: mục 22 xG engine lệch mẫu từng trận')
            teams = d['lab'].replace(' (Nhà)','').replace(' (Khách)','').split(' – ')
            ft=tuple((ft_form if ma!='J1' and b.get('mid') in co_the else ft_goc)[f'{team} • {d["lab"]}'] for team in teams)
            if b.get('n_ft') is not None and tuple(b['n_ft'])!=ft:
                errors.append(f'{prefix} dòng {r}: mục 15 số mẫu FT sau bù lệch khối phong độ')
            if min(ft)<8 and (d['t']!='C' or 'KHÔNG ĐỦ SỐ LIỆU PHÂN TÍCH' not in str(d['asy'][6])):
                errors.append(f'{prefix} dòng {r}: mục 15 dưới 8 mẫu FT, cả trận phải C (vẫn ghi giá người dùng)')
            if d['mk']=='h1':
                counts = [h1_form.get(f'{team} • {d["lab"]}') for team in teams]
                if not all(m and 0<=int(m[1])<=int(m[2])<=15 for m in counts) or (
                        tuple(int(m[1]) for m in counts)!=tuple(b.get('n_h1') or ())):
                    errors.append(f'{prefix} AU{r}/CO: mục 3/15 cỡ mẫu góc H1 không khớp')
                elif min(int(m[1]) for m in counts)<8 and (d['t']!='C' or not any(
                        k in str(d['asy'][6]) for k in ('chờ số liệu góc H1','KHÔNG ĐỦ SỐ LIỆU PHÂN TÍCH'))):
                    errors.append(f'{prefix} AY{r}: mục 15 góc H1 dưới 8 mẫu phải chờ số liệu')
        for mid, markets in matches.items():
            from rules import keo_mo_rong as MR
            cu=[m for m in GIAI[ma]['tt'] if not MR.la_mo_rong(m)]   # mục 39: trận trước 21/12, và trận 21/12 đã phân tích trước khi có mục 39, không có khối kèo mở rộng
            if sorted(markets)!=sorted(GIAI[ma]['tt']) and not (sorted(markets)==sorted(cu) and int(ser_tran.get(mid) or MR.TU_NGAY+1)<=MR.TU_NGAY):
                errors.append(f'{ma} {mid} AQ:BL: mục 17/31 thiếu hoặc trùng thị trường của trận')
        errors.extend(f'{ma} {e}' for e in loi_keo(rows,tab=ma))
        errors.extend(f'{ma} {cot["khoi"]}:{cot["het_phong_do"]} {e}' for e in loi_phong_do(rows,form))
        errors.extend(f'{ma} {cot["khoi"]}:{cot["het_trong_tai"]} {e}' for e in loi_trong_tai({d['lab'] for d in rows.values()},refs,
                      gon=any('nguon_chi_tiet' in d for d in rows.values())))   # mục 32 chỉ áp lượt theo khuôn mới
        if ma in sim.get('hien_thi',{}):
            errors.extend(f'{ma} {e}' for e in loi_hien_thi(sim['hien_thi'][ma],ma=ma,partial=True))
    return errors


def kiem_ket_qua(cells, rows, rr):
    errors = []
    for o in rows:
        r = o['row']
        tab = GIAI[o['tab']]['tab']
        az_col, ba_col = (GIAI[o['tab']]['cot'][key] for key in ('thuc_te','ket_qua'))
        az,ba = cells[tab].get(f'{az_col}{r}'),cells[tab].get(f'{ba_col}{r}')
        if data:=o.get('nguon_cham'):
            from khuon import nguon as NG
            errors.extend(f"{tab} dòng {r}: {e}" for e in NG.validate(o['mk'],'cham',data))
            why=NG.reason(o['mk'],'cham',data)
            if why and (o['rr'] is not None or o['t']!='C' or o.get('pri') or o.get('top') or why not in (az or '')):
                errors.append(f'{tab} dòng {r}: mục 0(l) kết quả thiếu nguồn phải chờ, bỏ RR và Ưu tiên/TOP')
        expected = '' if o['res']=='Không có giá' else o['res']
        if not az or az!=o['az'] or ba!=expected:
            errors.append(f'{tab} {o["lab"]} {az_col}{r}:{ba_col}{r}: mục 13 thiếu thực tế, kết quả hoặc lý do chờ')
    if rr is not None:
        start, table = rr
        weekly = cells[RR_TAB]
        first = coord('N1')[0]
        if any(not equal_cell(v,weekly.get(addr(c,r))) for r,line in enumerate(table,start)
               for c,v in enumerate(line,first)):
            errors.append(f'Tổng kết RR tuần N{start}:V{start+len(table)-1}: mục 26(d) thiếu bảng RR')
    return errors


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--ngay',required=True,type=dt.date.fromisoformat)
    ap.add_argument('--giai',required=True)
    ap.add_argument('--thu-muc-ket-qua',type=Path,default=Path('results'))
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

    engine = [o for o in read(a.thu_muc_ket_qua/f'engine_{dk}.json',[]) if o['tab'] in leagues]
    payload = {ma: rows for ma,rows in read(a.thu_muc_ket_qua/f'sheet_engine_{dk}.json',{}).items() if ma in leagues}
    if a.mo_phong:
        sim = read(a.mo_phong,dict(keo={},phong_do={},trong_tai={}))
    else:
        read(a.thu_muc_ket_qua/f'ke_hoach_ghi_{dk}.json',[])
        sim = dict(keo=payload,
                   phong_do={ma:read(a.thu_muc_ket_qua/f'phong_do_{ma}_{dk}.json',[]) for ma in leagues},
                   trong_tai={ma:read(a.thu_muc_ket_qua/f'phong_do_{ma}_{dk}_trong_tai.json',[]) for ma in leagues})
    errors.extend(kiem(payload,sim,leagues,engine=engine))
    if a.sau_tran:
        read(a.thu_muc_ket_qua/f'ke_hoach_ghi_ket_qua_{dk}.json',[])
    print(f'=== VÙNG SHEET PHẢI ĐỌC LẠI (B1 = {a.ngay:%d/%m/%Y}) ===')
    for ma in leagues:
        cf=GIAI[ma]
        c=cf['cot']
        print(f"{cf['tab']}: B1, {c['ngay']}150:{c['ket_luan']}2199, {c['danh_sach']}150:{c['loi_da']}2199, "
              f"TOP/Ưu tiên, phong độ và trọng tài ở L"
              + (f" • {c['thuc_te']}:{c['ket_qua']} và RR ngày" if a.sau_tran else ''))
    if errors:
        print('CHƯA ĐỦ')
        for error in errors:
            print(' -',error)
    else:
        print('ĐẠT – 0 lỗi')
    return bool(errors)


if __name__=='__main__':
    sys.exit(main())
