"""Đọc dữ liệu cục bộ, ghi kết quả dưới out. Chạy python3 -B out/tinh_rr.py."""
from collections import Counter, defaultdict
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path
import hashlib
import json
import math
import re
import subprocess
import unicodedata

OUT = Path(__file__).resolve().parent
ROOT = OUT.parent
FOOT = ROOT / 'repo/football'
RESULTS = FOOT / 'results'
PIN = '3c8da27'
MARKETS = dict(zip(('hc','tot','cor','h1','chc','card'),
                   ('Chấp bàn FT','Tài/Xỉu bàn FT','Góc FT','Góc H1','Chấp góc FT','Thẻ FT (vàng + 2×đỏ)')))
NAMES = {v:k for k,v in MARKETS.items()}
RESULT = {'Thắng': 1, 'Thắng nửa': .5, 'Hoàn': 0, 'Hòa': 0, 'Thua nửa': -.5, 'Thua': -1}
AB = ('A','B')
ONE = {'Ưu tiên A/B': (62,12.12),'Không ưu tiên': (257,.11),'TOP': (26,5.05),
       'A':(11,2.22),'B':(59,11.52),'C+':(30,-3.58),'C':(219,2.06),'Tổng':(319,12.23)}
DAY = dict(zip(range(46351,46356), [(36,6.09),(36,1.01),(72,1.83),(80,5.49),(95,-2.19)]))
PRI_DAY = dict(zip(DAY,[(11,6.50),(11,4.36),(18,-5.25),(10,5.43),(12,1.08)]))
LEAGUE = dict(zip(('CL','EL','PL','LL','BL','J1'), [(72,7.10),(72,1.83),(50,5.75),(35,-5.93),(40,.89),(50,2.59)]))
MK = dict(zip(list(MARKETS)[:5], [(71,7.40),(71,10.98),(71,-3.49),(71,-6.67),(35,4.01)]))
AB_MK = dict(zip(MK, [(27,4.44),(17,3.70),(13,-.16),(10,6.95),(3,-1.19)]))
CARD = {'Tổng thẻ':(59,-5.94),'Cân bằng':(21,.82),'Chênh vừa':(21,1.70),'Quá lệch':(17,-8.46),'Tài':(39,-1.74),'Xỉu':(20,-4.20)}

def read(path):
    return json.loads(path.read_text())

def git(*args):
    return subprocess.check_output(['git','-C',str(ROOT/'repo'),*args], text=True)

def number(x):
    try:
        return float(str(x).strip().replace('−','-').replace(',','.'))
    except ValueError:
        return None

def match_num(pattern, s):
    m = re.search(pattern, s, re.I)
    return number(m[1]) if m else None

def pct(pattern,s):
    n = match_num(pattern,s)
    return n/100 if n is not None else None

def norm(s):
    return re.sub(r'[^a-z0-9]+',' ',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))).strip()

def cash(r,o):
    return float(Decimal(str(r))*(Decimal(str(o))-1)) if r>0 else r

def daystr(k):
    return (date(1899,12,30)+timedelta(days=k)).strftime('%d/%m')

def clubpair(s):
    return tuple(norm(x) for x in re.split(r'\s*\(Nhà\)\s*[–-]\s*|\s*\(Khách\)\s*',s) if x)

def label_side(b):
    if b['mk'] not in ('hc','chc'):
        return 0 if b['pick'].startswith('Tài') else 1 if b['pick'].startswith('Xỉu') else None
    m = re.search(r'([+−-]?\d+(?:[,.]\d+)?)\s*(?:góc\s*)?FT\s*$',b['pick'],re.I)
    if m and b['line']:
        ln=number(m[1])
        if ln==b['line']: return 0
        if ln==-b['line']: return 1
    prices=[i for i,o in enumerate(b['prices']) if o==b['odds']]
    if len(prices)==1:
        return prices[0]
    if m:
        team=norm(b['pick'][:m.start()])
        names=clubpair(b['match'])
        sides=[i for i,n in enumerate(names) if team and (team in n or n in team)]
        if len(sides)==1: return sides[0]
    return None

def compatible(b,e):
    return (b['mk']==e['mk'] and e.get('odds')==b['odds'] and e.get('line')==b['line']
            and e.get('side')==b['side'] and b['side'] is not None
            and ('lab' not in e or clubpair(e['lab'])==clubpair(b['match'])))

def sheet_data():
    archived = read(RESULTS/'rr_tuan_23-29_tach_the.json')['cards']
    records, skipped = [], []
    card_index=0
    for tab in LEAGUE:
        for row, values in enumerate(read(ROOT/f'sheet_{tab}.json')['values'],150):
            if not values or not str(values[0]).isdigit() or not 46351<=int(values[0])<=46360:
                continue
            a=list(map(str,values))+['']*(22-len(values))
            d, match, pick, odds, au,av,t,ax,ay,az,res,*_ = a
            d=int(d)
            mk=NAMES[a[14]]
            o=number(odds)
            b=dict(id=f'{tab}:{row}',tab=tab,row=row,day=d,match=match,pick=pick,odds=o,au=au,av=av,t=t,ax=ax,ay=ay,
                   az=az,res=res,mk=mk,line=number(a[15]),prices=[number(a[17]),number(a[19])],bk=a[20],bl=a[21],time=a[12],
                   pri=bool(re.search(r'\bƯu tiên [12]\b',ay,re.I)),top=bool(re.match(r'^(?:Ưu tiên [12]\s*[.•|]?\s*)?★\s*TOP\s*\d',ay,re.I)),
                   old=re.search(r'tier cách cũ:\s*(C\+|[ABC])',ay,re.I))
            b['old']=b['old'][1].upper() if b['old'] else None
            b['side']=label_side(b)
            b['ev']=pct(r'\bEV\s*([+−-]?\d+(?:[,.]\d+)?)\s*%',ay)
            b['ps']=pct(r'Gộp\s+(\d+(?:[,.]\d+)?)\s*%',av)
            pm_text=pct(r'\(mô hình\s+(\d+(?:[,.]\d+)?)\s*%\)',ay)
            b['pm_display']=pm_text if pm_text is not None else pct(r'/\s*mô hình\s+(\d+(?:[,.]\d+)?)\s*%',av)
            b['pf_av']=pct(r'thị trường[^.;\n]*?bỏ biên\)?\s*[:=]?\s*(\d+(?:[,.]\d+)?)\s*%',av)
            b['pf']=None
            if b['side'] is not None and o and b['prices'][b['side']]==o and all(b['prices']):
                b['pf']=b['prices'][1-b['side']]/sum(b['prices'])
            if mk=='card':
                b['card_pri']=bool(re.search(r'\bThẻ ưu tiên\b',ay,re.I))
                b['elo_class'],b['elo_source'],b['elo_gap']=None,None,None
                for label in ('Cân bằng','Chênh vừa','Quá lệch'):
                    if label.upper() in b['bl'].upper():
                        b['elo_class'],b['elo_source']=label,'BL'
                        b['elo_gap']=match_num(r'chênh\s+(\d+)',b['bl'])
                if b['elo_class'] is None:
                    q=re.search(r'Elo\s+(\d{4})\s*[–-]\s*(\d{4})',av)
                    if q:
                        b['elo_gap']=abs(int(q[1])+65-int(q[2]))
                        b['elo_source']='AV'
                if tab in ('CL','EL'):
                    arc=archived[card_index]
                    card_index+=1
                    assert arc[0]==daystr(d) and arc[3]==o and cash(RESULT[res],o)==cash({'W':1,'HW':.5,'L':-1,'HL':-.5,'H':0}[arc[5]],o), (b['id'],arc)
                    b['elo_archive']=arc
                if b['elo_gap'] is not None and b['elo_class'] is None:
                    g=b['elo_gap']
                    b['elo_class']='Cân bằng' if g<100 else 'Chênh vừa' if g<200 else 'Quá lệch'
            issues=[]
            if o is None or o<=1: issues.append('thiếu giá hợp lệ')
            if res not in RESULT: issues.append('chưa chấm')
            if issues:
                skipped.append(dict(id=b['id'],day=d,mk=mk,match=match,pick=pick,res=res,odds=o,reasons=issues))
                continue
            b['r']=RESULT[res]
            b['rr']=cash(b['r'],o)
            records.append(b)
    return records, skipped

def stats(rows, key='ev', stake=1):
    n=len(rows)
    rs=math.fsum(b['rr'] for b in rows)*stake
    scored=[b for b in rows if b.get(key) is not None]
    ev=math.fsum(b[key] for b in scored)*stake
    rr_ev=math.fsum(b['rr'] for b in scored)*stake
    var=math.fsum((1+b[key])/b['odds']*(b['odds']-1)**2+1-(1+b[key])/b['odds']-b[key]**2 for b in scored)
    sd=math.sqrt(max(var,0))*stake
    return dict(n=n,rr=rs,roi=rs/(n*stake) if n else None,stake=n*stake,outcomes=dict(Counter(b['res'] for b in rows)),
                n_ev=len(scored),rr_ev=rr_ev,ev=ev if scored else None,delta=rr_ev-ev if scored else None,sd=sd if scored else None,
                z=(rr_ev-ev)/sd if sd else None,ids=[b['id'] for b in rows])

def groups(rows, test):
    return [b for b in rows if test(b)]

def by(rows, checks):
    return {str(k):stats(groups(rows,f)) for k,f in checks.items()}

def flag(b,which):
    y=b['ay'].lower()
    if which=='27':
        sections=re.findall(r'(?:mục 27(?:\([a-z]\))?:\s*|(?:^|•\s*))((?:đội hình|phản bác)[^•\n]*)',y)
        seq=' | '.join(s for s in sections if 'không phản bác' not in s)
        if re.search(r'phản bác|hạ.*bậc',seq): return 'Phản bác'
        if 'ủng hộ' in seq or 'điểm cộng' in seq: return 'Ủng hộ'
    else:
        seq=' | '.join(s.lower() for s in re.findall(r'(?:Mục (?:28|30\(c\)):\s*[^•]+|(?:→\s*)?(?:cờ )?lối đá(?: góc)?\s*:?\s*(?:ủng hộ|phản bác|trung tính)[^•|\n]*)',b['ay']+' • '+b['bl'],re.I))
        if 'phản bác' in seq: return 'Phản bác'
        if 'ủng hộ' in seq: return 'Ủng hộ'
        if 'trung tính' in seq: return 'Trung tính'
    e=b.get('engine')
    if e:
        for m,k,_ in e['steps']:
            if m!=which: continue
            for word in ('Phản bác','Ủng hộ','Trung tính'):
                if word.lower() in k.lower(): return word
    if which=='27' and b['bk'] and b['day']>=46354 and 'chưa có đội hình' not in b['bk'].lower():
        return 'Có BK, chưa rõ cờ'
    return 'Thiếu cờ lưu'

def attach_engine(rows):
    source_files=list(sorted(RESULTS.glob('engine_*.json')))
    engine=defaultdict(list)
    for file in source_files:
        for e in read(file):
            e=dict(e,source=file.name)
            engine[f"{e['tab']}:{e['row']}"].append(e)
    for i,m in enumerate(read(RESULTS/'el_27-11_res3.json')):
        for j,mk in enumerate(('hc','tot','cor','h1','card')):
            x=m['ev'].get(mk)
            if not x: continue
            for s in x['sides']:
                engine[f'EL:{150+5*i+j}'].append(dict(s,mk=mk,line=x['line'],source='el_27-11_res3.json',steps=[]))
    for b in rows:
        candidates=[e for e in engine[b['id']] if compatible(b,e) and e.get('ev') is not None]
        if candidates:
            e=min(candidates,key=lambda e:(abs(e['ev']-b['ev']) if b['ev'] is not None else 0,-bool(e.get('H'))))
            if b['ev'] is None or abs(e['ev']-b['ev'])<=.00051:
                b['engine']=e
                if b['ev'] is not None:
                    b['ev']=e['ev']
        b['engine_other']=[e['source'] for e in candidates if e is not b.get('engine')]
        b['prob_source']=None
        b['pm']=None
        if b.get('engine') and b['engine'].get('evm') is not None:
            e=b['engine']
            b['ps'],b['pf'],b['pm']=e['ps'],e['pf'],(1+e['evm'])/b['odds']
            b['prob_source']=e['source']
        elif b['day']>=46353 and b['pm_display'] is not None:
            b['pm']=b['pm_display']
            if b['pf'] is None:
                b['pf']=b['pf_av']
            b['prob_source']='Sheet (làm tròn)'
        if b['ev'] is not None and b['pf_av'] is not None:
            b['gap_av']=(1+b['ev'])/b['odds']-b['pf_av']
        else:
            b['gap_av']=None
        b['gap']=(1+b['ev'])/b['odds']-b['pf'] if b['ev'] is not None and b['pf'] is not None else None

def compare(ref, actual):
    return {str(k):dict(n_cu=n,rr_cu=r,n_moi=actual[str(k)]['n'],rr_moi=actual[str(k)]['rr'],
                        dn=actual[str(k)]['n']-n,drr=actual[str(k)]['rr']-r,
                        status='KHỚP' if n==actual[str(k)]['n'] and abs(r-actual[str(k)]['rr'])<=.020000001 else 'LỆCH')
            for k,(n,r) in ref.items()}

def brier(rows, probability, binary=False):
    use=[b for b in rows if b.get(probability) is not None and (abs(b['r'])==1 if binary else True)]
    # y tương đương tại đúng giá, y=(RR+1)/odds; Brier nhị phân tính riêng trên thắng/thua đủ.
    scores=[(b[probability]-(b['r']>0 if binary else (1+b['rr'])/b['odds']))**2 for b in use]
    return dict(n=len(scores),score=math.fsum(scores)/len(scores) if scores else None)

def weights(rows):
    eligible=[b.copy() for b in rows if all(b.get(k) is not None for k in ('ps','pm','pf'))]
    result={}
    for b in eligible:
        b['psa']=(b['ps']+b['pf'])/2
    baseline=set()
    for name,w in {'40/30/30':(.4,.3,.3),'30/20/50':(.3,.2,.5),'20/20/60':(.2,.2,.6)}.items():
        for b in eligible:
            b['p_alt']=sum(wi*b[k] for wi,k in zip(w,('pm','psa','pf')))
            b['ev_alt']=b['p_alt']*b['odds']-1
        selected=[b for b in eligible if b['ev_alt']>=.05-1e-12]
        ids={b['id'] for b in selected}
        if name=='40/30/30':
            baseline=ids
        result[name]=dict(soft=brier(eligible,'p_alt'),binary=brier(eligible,'p_alt',True),ev5=stats(selected,'ev_alt'),
                          entered=sorted(ids-baseline),left=sorted(baseline-ids))
    return dict(total=stats(rows),matched=stats(eligible),
                sources=dict(Counter(b['prob_source'] for b in eligible)),
                missing=[b['id'] for b in rows if not all(b.get(k) is not None for k in ('ps','pm','pf'))],
                weights=result)

def old_test(rows):
    ok=[b for b in rows if b['old']]
    now=[b for b in ok if b['t'] in AB]
    old=[b for b in ok if b['old'] in AB]
    return dict(coverage=stats(ok),missing=stats([b for b in rows if not b['old']]),
                now=stats(now),old=stats(old),now_all=stats([b for b in rows if b['t'] in AB]),
                common=stats([b for b in now if b['old'] in AB]),added=stats([b for b in now if b['old'] not in AB]),
                removed=stats([b for b in old if b['t'] not in AB]),
                matrix={f'{a} → {c}': stats([b for b in ok if b['old']==a and b['t']==c]) for a,c in
                        sorted(set((b['old'],b['t']) for b in ok))})

def summarize(records, skipped):
    rows=[b for b in records if b['day']<=46355 and b['mk']!='card']
    cards=[b for b in records if b['day']<=46355 and b['mk']=='card']
    late=[b for b in records if b['day']>=46358 and b['mk']!='card']
    two=[b for b in rows if b['day']>=46354]
    ab=lambda b:b['t'] in AB
    pri=lambda b:b['pri'] and ab(b)
    main=by(rows,{'Tổng':lambda b:True,'Ưu tiên A/B':pri,'Không ưu tiên':lambda b:not pri(b),'TOP':lambda b:b['top'],
                  'A/B':ab,'Ưu tiên nhãn':lambda b:b['pri'],**{t:lambda b,t=t:b['t']==t for t in ('A','B','C+','C')}})
    # TOP có thể được viết ở đầu AY sau hoặc trước nhãn ưu tiên. Đếm theo nhãn chốt.
    day=by(rows,{d:lambda b,d=d:b['day']==d for d in DAY})
    pri_day=by(rows,{d:lambda b,d=d:b['day']==d and pri(b) for d in DAY})
    nonpri_day=by(rows,{d:lambda b,d=d:b['day']==d and not pri(b) for d in DAY})
    league=by(rows,{t:lambda b,t=t:b['tab']==t for t in LEAGUE})
    markets=by(rows,{m:lambda b,m=m:b['mk']==m for m in MK})
    ab_mk=by(rows,{m:lambda b,m=m:b['mk']==m and ab(b) for m in MK})
    card_groups=by(cards,{'Tổng thẻ':lambda b:True,**{k:lambda b,k=k:b['elo_class']==k for k in ('Cân bằng','Chênh vừa','Quá lệch')},
                         'Thiếu Elo':lambda b:b['elo_class'] is None,'Tài':lambda b:b['pick'].startswith('Tài'),
                         'Xỉu':lambda b:b['pick'].startswith('Xỉu'),'PL':lambda b:b['tab']=='PL',
                         'Trận lớn xác nhận BL':lambda b:'TRẬN LỚN' in b['bl'].upper(),
                         'Hai Elo ≥ 1800 trong hồ sơ C1/EL':lambda b:b.get('elo_archive') and b['elo_archive'][8],
                         'Thẻ ưu tiên':lambda b:b['card_pri'],**{t:lambda b,t=t:b['t']==t for t in ('A','B','C+','C')}})
    def archived_class(b):
        if b['elo_class']: return b['elo_class']
        if 'elo_archive' not in b: return None
        g=b['elo_archive'][6]
        return 'Cân bằng' if g<100 else 'Chênh vừa' if g<200 else 'Quá lệch'
    card_legacy=by(cards,{k:lambda b,k=k:archived_class(b)==k for k in ('Cân bằng','Chênh vừa','Quá lệch',None)})
    gap=by(rows,{'<0':lambda b:b['gap_av'] is not None and b['gap_av']<0,
                 '0–4':lambda b:b['gap_av'] is not None and 0<=b['gap_av']<.04,
                 '4–8':lambda b:b['gap_av'] is not None and .04<=b['gap_av']<=.08,
                 '>8':lambda b:b['gap_av'] is not None and b['gap_av']>.08,'Thiếu':lambda b:b['gap_av'] is None})
    lineup=by(two,{k:lambda b,k=k:flag(b,'27')==k for k in ('Ủng hộ','Phản bác','Trung tính','Có BK, chưa rõ cờ','Thiếu cờ lưu')})
    style=by([b for b in two if b['mk'] in ('cor','h1','chc')],{k:lambda b,k=k:flag(b,'30(c)' if b['mk']=='chc' else '28')==k
             for k in ('Ủng hộ','Phản bác','Trung tính','Thiếu cờ lưu')})
    caps=[b for b in two+late if 'lệch thị trường' in b['ay'].lower() and re.search(r'tối đa C\+',b['ay'],re.I)]
    capcheck=dict(block=stats(caps),week=stats([b for b in caps if b['day']<=46355]),
                  late=stats([b for b in caps if b['day']>=46358]),
                  final_Cplus=stats([b for b in caps if b['t']=='C+']),final_C=stats([b for b in caps if b['t']=='C']),
                  retained=stats([b for b in two+late if ab(b) and b['gap'] is not None and b['gap']<=.08]),
                  edge=stats([b for b in two+late if ab(b) and b['gap'] is not None and .06<b['gap']<=.08]),
                  potential=[b['id'] for b in two+late if ab(b) and b['gap'] is not None and b['gap']>.08])
    handicap={'A/B':stats([b for b in rows if b['mk']=='hc' and ab(b)]),
              'C+ ½R':stats([b for b in rows if b['mk']=='hc' and b['t']=='C+'],stake=.5)}
    common=[b.copy() for b in two if ab(b) and all(b.get(k) is not None for k in ('ps','pm','pf','ev'))]
    for b in common:
        b['psa']=(b['ps']+b['pf'])/2
        b['pe']=(1+b['ev'])/b['odds']
    calibration={k:dict(soft=brier(common,k),binary=brier(common,k,True)) for k in ('ps','psa','pm','pf','pe')}
    calibration['ids']=[b['id'] for b in common]
    calibration['sources']=dict(Counter(b['prob_source'] for b in common))
    test=old_test(two)
    comparisons={k:compare(ref,act) for k,ref,act in [('chinh',ONE,main),('ngay',DAY,day),('uu_tien_ngay',PRI_DAY,pri_day),
                 ('giai',LEAGUE,league),('thi_truong',MK,markets),('AB_thi_truong',AB_MK,ab_mk),('the',CARD,card_groups),
                 ('the_Elo_bo_sung',{k:CARD[k] for k in ('Cân bằng','Chênh vừa','Quá lệch')},card_legacy),
                 ('muc_6',{'now':(20,6.36),'old':(33,4.84)},test)]}
    outcomes=main['Tổng']['outcomes']
    wlh=[sum(outcomes.get(k,0) for k in ks) for ks in [('Thắng','Thắng nửa'),('Thua','Thua nửa'),('Hoàn','Hòa')]]
    comparisons['ket_qua']=dict(cu=[169,138,12],moi=wlh,status='KHỚP' if wlh==[169,138,12] else 'LỆCH')
    comparisons['roi']=dict(cu=3.8,moi=round(100*main['Tổng']['roi'],1),status='KHỚP' if round(100*main['Tổng']['roi'],1)==3.8 else 'LỆCH')
    all_noncard=[b for b in records if b['mk']!='card']
    return dict(groups=main,days=day,pri_days=pri_day,nonpri_days=nonpri_day,leagues=league,markets=markets,ab_markets=ab_mk,
                cards=card_groups,cards_legacy=card_legacy,gap=gap,lineup=lineup,style=style,style_28=by([b for b in two if b['mk'] in ('cor','h1')],{k:lambda b,k=k:flag(b,'28')==k for k in ('Ủng hộ','Phản bác','Trung tính','Thiếu cờ lưu')}),
                style_30=by([b for b in two if b['mk']=='chc'],{k:lambda b,k=k:flag(b,'30(c)')==k for k in ('Ủng hộ','Phản bác','Trung tính','Thiếu cờ lưu')}),
                cap=capcheck,handicap=handicap,
                calibration=calibration,old=test,comparisons=comparisons,skipped=skipped,
                weights={k:weights(v) for k,v in [('all',all_noncard),('week',rows),('late',late),('01-12',[b for b in all_noncard if b['day']==46357])]},
                losses=[b['id'] for b in rows if b['r']<0 and (ab(b) or b['pri'] or b['top'])],
                card_losses=[b['id'] for b in cards if b['r']<0 and (ab(b) or b['pri'] or b['top'] or b['card_pri'])])

if __name__=='__main__':
    from backtest import extensions
    records,skipped=sheet_data()
    attach_engine(records)
    data=summarize(records,skipped)
    data.update(extensions(records))
    data['version']=dict(worktree=git('rev-parse','HEAD').strip(),commit=PIN,
                         a1=hashlib.sha256(git('show',f'{PIN}:football/rules/quy_chuan.md').encode()).hexdigest()[:12],
                         metadata=__import__('json').loads(git('show',f'{PIN}:football/results/a1_meta.json')))
    data['rows']={b['id']:b for b in records}
    data['history']=git('log','--format=%h %s','--since=2026-11-23T00:00:00+07:00','--until=2026-11-29T23:59:59+07:00',PIN,'--','football/rules/quy_chuan.md','football/rules/engine.py','football/model.py','football/rules/kiem_thu.py').splitlines()
    data['skip_counts']=dict(Counter(reason for b in skipped for reason in b['reasons']))
    (OUT/'so_lieu.json').write_text(json.dumps(data,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
