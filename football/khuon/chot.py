"""CHỐT KÈO TRƯỚC TRẬN – 1 lệnh (tiết kiệm token, người dùng 29/11). Gói Bước 1.1 + 2 + gộp dòng của QUY_TRINH:
python3 -B khuon/chot.py --ngay <YYYY-MM-DD> --tran PL:Everton,LL:Valencia --so-do <so_do.json> --nguon 'Pinnacle 29/11 18:00 (pinnacle.com)' [--khong-gia]
1) giá Pinnacle mới cho từng giải (tệp cũ → _truoc; trang Pinnacle công khai, không tốn lượt Odds API);
2) chạy chay.py --tran cho từng trận (A1_META bắt buộc);
3) gộp: chỉ thay các dòng của trận được chốt trong engine_/sheet_engine_<dd-mm>.json, giữ nguyên ke_hoach_ghi gốc;
4) ghi results/chot_<dd-mm>_<hhmm>.json = các ô THAY ĐỔI cần update_values (ô null bỏ qua) + in thay đổi tier/TOP/Ưu tiên.
Sau đó: ghi các vùng lên sheet → đọc AW150:AW399 các tab đã chốt → audit.py + kiem_lech_tt.py → commit/push."""
import json,os,re,sys,shutil,argparse,subprocess,datetime as dt
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from khuon.giai import GIAI
ap=argparse.ArgumentParser(); ap.add_argument('--ngay',required=True); ap.add_argument('--tran',required=True); ap.add_argument('--so-do',required=True)
ap.add_argument('--nguon',required=True); ap.add_argument('--khong-gia',action='store_true')
a=ap.parse_args(); D=dt.date.fromisoformat(a.ngay); DK=D.strftime('%d-%m'); G=f'khuon/gia/{a.ngay}'
if not os.environ.get('A1_META'): raise SystemExit('DỪNG – thiếu A1_META')
TR=[x.split(':',1) for x in a.tran.split(',')]; F=['engine','sheet_engine','ke_hoach_ghi']
BK={f:json.load(open(f'results/{f}_{DK}.json')) for f in F}
if not a.khong_gia:
    for ma in sorted({m for m,_ in TR}):
        o=f"{G}/pinnacle_{GIAI[ma]['odds']}.json"; shutil.copy(o,o.replace('.json','_truoc.json'))
        r=subprocess.run([sys.executable,'khuon/pinnacle_web.py',ma,o,o.replace('.json','_truoc.json')],capture_output=True,text=True)
        print('[giá]',ma,(r.stdout.strip().splitlines() or [r.stderr[-200:]])[-1])
NEW={}
env=dict(os.environ,KHUON_GIA_NGUON=a.nguon)
for ma,doi in TR:
    r=subprocess.run([sys.executable,'-B','khuon/chay.py','--ngay',a.ngay,'--giai',ma,'--so-do',a.so_do,'--tran',doi],capture_output=True,text=True,env=env)
    if r.returncode: [json.dump(BK[f],open(f'results/{f}_{DK}.json','w'),ensure_ascii=False,default=str) for f in F]; raise SystemExit(f'DỪNG – chay.py {ma} {doi}: {r.stderr[-500:]}')
    NEW[(ma,doi)]={f:json.load(open(f'results/{f}_{DK}.json')) for f in F}
    if not NEW[(ma,doi)]['engine']: raise SystemExit(f'DỪNG – không tìm thấy trận {doi} ({ma})')
keep={}
for (ma,_),N in NEW.items(): keep.setdefault(ma,set()).update(o['row'] for o in N['engine'])
isk=lambda o:o['row'] in keep.get(o['tab'],())
EN=[o for N in NEW.values() for o in N['engine']]
json.dump([o for o in BK['engine'] if not isk(o)]+EN,open(f'results/engine_{DK}.json','w'),ensure_ascii=False,default=str)
SO=BK['sheet_engine']
for (ma,_),N in NEW.items():
    for r in keep[ma]:
        for k in (str(r),r):
            if k in N['sheet_engine'].get(ma,{}): SO[ma][str(r)]=N['sheet_engine'][ma][k]
json.dump(SO,open(f'results/sheet_engine_{DK}.json','w'),ensure_ascii=False,default=str)
json.dump(BK['ke_hoach_ghi'],open(f'results/ke_hoach_ghi_{DK}.json','w'),ensure_ascii=False,default=str)
for o in EN:
    p=next((x for x in BK['engine'] if x['tab']==o['tab'] and x['row']==o['row']),{})
    f=lambda b:f"{b.get('mk')} {b.get('line')}/{b.get('side')} @{b.get('odds')} {b.get('t')} {b.get('pri') or ''} {b.get('top') or ''}".strip()
    print(('ĐỔI ' if f(p)!=f(o) else '    ')+f"{o['tab']}{o['row']} {o['time']} {o['lab'][:38]}: {f(p)} → {f(o)}")
RX=r"'?(.*?)'?!([A-Z]+)(\d+):([A-Z]+)(\d+)"; OLD=[(re.match(RX,k['range']).groups(),k['values']) for k in BK['ke_hoach_ghi']]; P=[]
code={v['tab']:k for k,v in GIAI.items()}
for N in NEW.values():
    for k in N['ke_hoach_ghi']:
        tab,c1,r1,c2,_=re.match(RX,k['range']).groups(); r1=int(r1); o=None
        for (t,a1,s1,_,e1),vals in OLD:
            if t==tab and a1==c1 and int(s1)<=r1<=int(e1): o=vals[r1-int(s1):]; break
        if o is None: o=[[]]*len(k['values'])
        V=[[None if (j<len(x) and x[j]==y) else y for j,y in enumerate(b)] if (r1+i) in keep[code[tab]] else [None]*len(b) for i,(x,b) in enumerate(zip(o,k['values']))]
        rows=[i for i,v in enumerate(V) if any(y is not None for y in v)]
        if rows: P.append(dict(range=f"'{tab}'!{c1}{r1+rows[0]}:{c2}{r1+rows[-1]}",values=V[rows[0]:rows[-1]+1]))
out=f"results/chot_{DK}_{dt.datetime.now(dt.timezone(dt.timedelta(hours=7))).strftime('%H%M')}.json"
json.dump(P,open(out,'w'),ensure_ascii=False); print(f'{len(P)} vùng thay đổi → {out}:',', '.join(f"{p['range']} ({sum(y is not None for v in p['values'] for y in v)} ô)" for p in P))
