"""Các phép thử trên hồ sơ bộ máy và chuỗi trận mẫu lưu sẵn."""
from collections import Counter, defaultdict
from datetime import datetime
import math
import re
import sys

from tinh_rr import (AB, FOOT, RESULTS, RESULT, brier, cash, clubpair, compatible,
                     norm, number, read, stats, weights)

sys.path.insert(0,str(FOOT))
from model import rate, settle


def sample_sides(b,h,a):
    line=b['line']
    if b['mk'] in ('hc','chc'):
        gf,ga=('gf','ga') if b['mk']=='hc' else ('cf','ca')
        vals=lambda R,sgn:[sgn*(q[gf]-q[ga])+line if q.get(gf) is not None and q.get(ga) is not None else None for q in R]
        v=(vals(h,1),vals(a,-1))
    else:
        k=b['mk']
        v=tuple([(q['gf']+q['ga']-line if k=='tot' else q[k]-line if q.get(k) is not None else None) for q in R] for R in (h,a))
    sign=1 if b['side']==0 else -1
    return tuple([sign*settle(x) if x is not None else 0 for x in side] for side in v)


def form_index():
    data=defaultdict(lambda:defaultdict(list))
    for path in sorted(RESULTS.glob('phong_do_*.json')):
        if path.stem.endswith('_trong_tai'):
            continue
        for row in read(path):
            if len(row)<15 or not re.fullmatch(r'\d\d/\d\d/\d{4}',row[2]):
                continue
            side,lab=row[1].split(' • ',1)
            gf,ga=map(int,row[8].split('–'))
            data[(int(row[0]),clubpair(lab))][side].append(dict(
                gf=gf,ga=ga,cor=number(row[11]),h1=number(row[9]),cf=number(row[12]),ca=number(row[13]),
                day=row[2],opp=row[3],source=path.name))
    for sides in data.values():
        for q in sides.values():
            q.sort(key=lambda x:datetime.strptime(x['day'],'%d/%m/%Y'),reverse=True)
    return data


def recency(rows):
    form=form_index()
    data, rejected, sources = [], {}, Counter()
    for b in rows:
        if b['side'] is None or b['line'] is None or any(b.get(k) is None for k in ('pf','ps','pm')):
            continue
        eng=b.get('engine',{})
        possible=[]
        if eng.get('H') and eng.get('A'):
            possible.append((eng['H'],eng['A'],eng['source'],0.00001))
        f=form.get((b['day'],clubpair(b['match'])),{})
        if len(f)==2 and tuple(map(norm,f))==clubpair(b['match']):
            h,a=f.values()
            possible.append((h,a,h[0]['source'],.005001 if b['prob_source']=='Sheet (làm tròn)' else .00001))
        for h,a,src,tol in possible:
            if not (len(h)==len(a)==10):
                rejected[b['id']]='thiếu đủ 10 trận mỗi đội'
                continue
            vh,va=sample_sides(b,h,a)
            ps,n=rate(vh+va)
            if abs(ps-b['ps'])>tol:
                rejected[b['id']]=f'mẫu đều tái dựng {ps:.5f} khác xác suất đã lưu {b["ps"]:.5f}'
                continue
            if not n:
                continue
            combined=[(.9**i,v) for side in (vh,va) for i,v in enumerate(side) if v]
            pw=math.fsum(w*max(v,0) for w,v in combined)/math.fsum(w for w,_ in combined)
            z=dict(b,p_equal=.4*b['pm']+.15*ps+.45*b['pf'],p_recency=.4*b['pm']+.15*pw+.45*b['pf'],ps_equal=ps,ps_recency=pw,
                   source_recency=src,vec_h=vh,vec_a=va)
            for k in ('equal','recency'):
                z['ev_'+k]=z['p_'+k]*b['odds']-1
            data.append(z)
            rejected.pop(b['id'],None)
            sources[src]+=1
            break
    out={}
    for name,subset in [('all',data),('week',[b for b in data if b['day']<=46355]),('late',[b for b in data if b['day']>=46358])]:
        out[name]={k:dict(soft=brier(subset,'p_'+k),binary=brier(subset,'p_'+k,True),
                          ev5=stats([b for b in subset if b['ev_'+k]>=.05],'ev_'+k)) for k in ('equal','recency')}
    return dict(groups=out,sources=dict(sources),rejected=rejected,
                missing=[b['id'] for b in rows if b['id'] not in {q['id'] for q in data}],
                vectors={b['id']:{k:b[k] for k in ('ps_equal','ps_recency','vec_h','vec_a','source_recency','ev_equal','ev_recency')} for b in data},
                named_sample_games=sum(len(q) for f in form.values() for q in f.values()),
                named_sample_fixtures=len(form))


def audit_engine():
    info, mismatches, cap_errors = {}, [], []
    cap_keys=set()
    for p in sorted(RESULTS.glob('engine_*.json')):
        checks=Counter()
        d,m=map(int,re.search(r'engine_(\d\d)-(\d\d)',p.name).groups())
        for e in read(p):
            o=e.get('odds')
            if not o or e.get('evm') is None: continue
            pf=e.get('pf')
            psa=e['psa']; pm=(e['evm']+1)/o
            pe=.4*pm+.3*psa+.3*pf if pf is not None else .55*pm+.45*e['ps']
            checks['giá đúng']+=1
            checks['hai cửa' if pf is not None else 'một cửa']+=1
            oid=f"{e['tab']}:{e['row']}"
            err=abs(pe*o-1-e['ev'])
            if err>.001 or abs(psa-((e['ps']+pf)/2 if pf is not None else e['ps']))>.001:
                mismatches.append(dict(id=oid,file=p.name,ev_error=err))
            if e['mk']=='card' or pf is None:
                continue
            if pf is not None:
                oo=next((s['odds'] for s in e['sides'] if s['side']!=e['side']),None)
                if oo and abs(pf-oo/(oo+o))>1e-6:
                    cap_errors.append(dict(id=oid,file=p.name,issue='xác suất bỏ biên lệch giá'))
            if (m,d,e['time'])<(11,28,'10:40'):
                checks['trước 10:40']+=1
                continue
            checks['kiểm trần']+=1
            gap=(1+e['ev'])/o-pf
            pre=next((k[5:] for step,k,_ in e['steps'] if step=='8' and k.startswith('tier ')),None)
            cap=any(step=='8' and 'lệch thị trường' in k and t=='C+' for step,k,t in e['steps'])
            if cap:
                checks['bị chặn']+=1
                cap_keys.add(oid)
            if ((pre in AB and gap>.08)!=cap or
                    (cap and (e['t'] in AB or e.get('pri') or e.get('top'))) or
                    (e['t']=='A' and gap>.08)):
                cap_errors.append(dict(id=oid,file=p.name,issue='trần 8 điểm',gap=gap,t=e['t'],pre=pre))
        info[p.name]=dict(checks)
    return dict(files=info,weight_errors=mismatches,cap_errors=cap_errors,cap_ids=sorted(cap_keys),
                totals=dict(sum((Counter(a) for a in info.values()),Counter())))


def archived_results(sheet):
    by_id={b['id']:b for b in sheet}
    files, selection, conflicts = {}, [], []
    for path in sorted(RESULTS.glob('ket_qua_*.json')):
        raw=read(path)
        converted=[]
        for q in raw['keo'] if isinstance(raw,dict) else raw:
            if q['mk']=='card' or q.get('res') not in RESULT or not q.get('odds'):
                continue
            key=f"{q['tab']}:{q['row']}"
            x=by_id.get(key)
            r=RESULT[q['res']]
            line_ok=(compatible(x,q) if x and 'line' in q else bool(x and q.get('keo')==x['pick'] and q['odds']==x['odds']))
            same=bool(line_ok and x['res']==q['res'])
            b=dict(id=key,day=x['day'] if x else None,ev=q.get('ev'),odds=q['odds'],r=r,res=q['res'],rr=cash(r,q['odds']),
                   pm=(1+q['evm'])/q['odds'] if q.get('evm') is not None else None,ps=q.get('ps'),pf=q.get('pf'),
                   t=q['t'],pri=q.get('pri'),top=q.get('top'),source=path.name,sheet_same=same,prob_source=path.name)
            if b['pm'] is None and same and x.get('engine') and x['prob_source'] and q.get('ev') is not None and abs(q['ev']-x['engine']['ev'])<1e-9:
                for k in ('pm','ps','pf'):
                    b[k]=x[k]
                b['prob_source']=x['prob_source']
            if not same:
                conflicts.append(dict(id=key,file=path.name,archive_res=q['res'],sheet_res=x and x['res'],archive_odds=q['odds'],
                                      sheet_odds=x and x['odds']))
            converted.append(b)
        files[path.name]=stats(converted)
        selection.extend(converted)
    return dict(files=files,groups={k:weights(v) for k,v in [('all',selection),
                 ('week',[b for b in selection if b['day'] and b['day']<=46355]),
                 ('late',[b for b in selection if b['day'] and b['day']>=46358])]},conflicts=conflicts)


def extensions(records):
    rows=[b for b in records if b['mk']!='card']
    return dict(recency=recency(rows),engine_audit=audit_engine(),archive=archived_results(records),
                evidence={
                    'EL chấp đi ngược lúc chốt': stats([b for b in rows if b['id'] in ('EL:190','EL:200')]),
                    'EL chấp/bàn đi ngược lúc chốt (3 ca xác nhận)': stats([b for b in rows if b['id'] in ('EL:190','EL:200','EL:201')]),
                    'EL hai cặp cửa dưới và Xỉu cùng trận': stats([b for b in rows if b['id'] in ('EL:200','EL:201','EL:205','EL:206')]),
                    'EL Xỉu góc FT A/B':stats([b for b in rows if b['tab']=='EL' and b['mk']=='cor' and b['t'] in AB and b['pick'].startswith('Xỉu')]),
                    'EL A/B ngày 27':stats([b for b in rows if b['tab']=='EL' and b['t'] in AB]),
                    'tuần lưu trước 25–27':stats([b for b in rows if b['day']<=46353]),
                })
