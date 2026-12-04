"""KIỂM ĐỦ 9 PHẦN BẮT BUỘC cho MỌI tab kèo của một ngày (người dùng 29/11: 'không được thiếu bất cứ phần nào').
python3 -B khuon/kiem_du.py --ngay <YYYY-MM-DD> --giai PL,LL,BL,J1 [--sau-tran]
Kiểm tệp cục bộ, rồi in danh sách vùng sheet PHẢI đọc lại (get_values) để xác nhận có dữ liệu. Còn 1 mục thiếu → KHÔNG báo kèo/không báo xong."""
import json,os,sys,argparse,datetime as dt
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from khuon.giai import GIAI
from rules.noi_dung import loi_keo,loi_trong_tai
ap=argparse.ArgumentParser(); ap.add_argument('--ngay',required=True); ap.add_argument('--giai',required=True); ap.add_argument('--sau-tran',action='store_true')
ap.add_argument('--ma-tep'); ap.add_argument('--mo-phong',help='JSON gồm keo, phong_do, trong_tai theo mã giải')
a=ap.parse_args(); D=dt.date.fromisoformat(a.ngay); DK=a.ma_tep or D.strftime('%d-%m')
LOI=[]
def co(p): return os.path.exists(p) and os.path.getsize(p)>2
for p in (f'results/engine_{DK}.json',f'results/sheet_engine_{DK}.json',f'results/ke_hoach_ghi_{DK}.json'):
    if not co(p): LOI.append(f'thiếu {p} (danh sách trận/kèo/nhận định/tier/ưu tiên)')
E=json.load(open(f'results/engine_{DK}.json')) if co(f'results/engine_{DK}.json') else {}
sim=json.load(open(a.mo_phong)) if a.mo_phong else None
payload=json.load(open(f'results/sheet_engine_{DK}.json')) if co(f'results/sheet_engine_{DK}.json') else {}
for ma in a.giai.split(','):
    tab=GIAI[ma]['tab']
    f=f'results/phong_do_{ma}_{DK}.json'; t=f'results/phong_do_{ma}_{DK}_trong_tai.json'
    if not co(f): LOI.append(f'{ma}: thiếu phong độ 10 trận ({f})')
    else:
        F=sim['phong_do'].get(ma,[]) if sim is not None else json.load(open(f))
        from collections import Counter
        want={f'{nm} • {d["lab"]}' for d in payload.get(ma,{}).values() for nm in d['lab'].replace(' (Nhà)','').replace(' (Khách)','').split(' – ')}
        totals=Counter(r[1] for r in F if len(r)>2 and r[2]=='TB 10 trận')
        samples=Counter(r[1] for r in F if len(r)>2 and r[2] and not r[2].startswith('TB '))
        if not want or any(totals[nm]!=1 or samples[nm]!=10 for nm in want):
            LOI.append(f'{ma}: khối phong độ thiếu 10 trận hoặc dòng TB theo đội')
    if not co(t): LOI.append(f'{ma}: thiếu trọng tài ({t})')
    rows=sim['keo'].get(ma,{}) if sim is not None else payload.get(ma,{})
    if set(rows)!=set(payload.get(ma,{})) or not rows: LOI.append(f'{ma}: thiếu dòng kèo')
    LOI.extend(f'{ma} {e}' for e in loi_keo(rows))
    refs=sim['trong_tai'].get(ma,[]) if sim is not None else json.load(open(t)) if co(t) else []
    LOI.extend(f'{ma} {e}' for e in loi_trong_tai({d['lab'] for d in rows.values()},refs))
    if a.sau_tran and not co(f'results/ke_hoach_ket_qua_{DK}.json') and not any(x.startswith(f'ke_hoach_ket_qua_{DK}') for x in os.listdir('results')):
        LOI.append(f'{ma}: chưa chấm kết quả/RR')
print('=== VÙNG SHEET PHẢI ĐỌC LẠI (B1 = ngày %s) ==='%D.strftime('%d/%m/%Y'))
for ma in a.giai.split(','):
    tab=GIAI[ma]['tab']
    print(f"'{tab}': B1 có ngày trong ô chọn • AQ150:AY399 (trận, kèo, nhận định, tier) • BB150:BJ399 (danh sách kèo+giá) • "
          f"khung TOP mỗi khung giờ + Ưu tiên mỗi trận (2 kèo/hướng) • L5:L (phong độ 10 trận + dòng TB, đủ mọi đội) • "
          f"phần trọng tài dưới khối phong độ ở L (mỗi trận 1 dòng)"+(" • AZ:BA (Thực tế/Kết quả) + RR ngày" if a.sau_tran else ''))
if LOI:
    print('❌ CHƯA ĐỦ – không được báo kèo/báo xong:'); [print('  -',x) for x in LOI]; sys.exit(1)
print('✅ ĐẠT – 0 lỗi trên '+('bản mô phỏng' if sim is not None else 'tệp cục bộ'))
