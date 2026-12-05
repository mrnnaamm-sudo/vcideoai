"""Dựng lại dòng hồ sơ ngày khớp Sheet (giá trị đã ghi sau lượt chốt chưa commit). Dùng: patch_rows.py <doc_lai.json> <dd-mm> <MÃ:dòng,dòng;MÃ:...>"""
import json,re,sys
sys.path.insert(0,'.')
from khuon.trinh_bay import chk, vn_num
from khuon.giai import GIAI
doc,dk,spec=sys.argv[1:4]
blocks=json.load(open(doc))
eng=json.load(open(f'results/engine_{dk}.json')); se=json.load(open(f'results/sheet_engine_{dk}.json'))
def steps_kiem(ay,orig_steps=None,orig_kiem=None):
    line=ay.partition(' • Đã kiểm quy chuẩn: ')[2].split(' • [',1)[0].removesuffix('.')
    o={st[0]:st for st in (orig_steps or [])}; ok=orig_kiem or {}
    steps=[];kiem={}
    for part in line.split('; '):
        m,_,res=part.partition(' ')
        if m in o:
            sub={m:ok[m]} if m in ok else None
            if vn_num(chk([tuple(o[m])],sub)).removeprefix(' • Đã kiểm quy chuẩn: ')==part:
                steps.append(list(o[m]))
                if m in ok: kiem[m]=ok[m]
                continue
        s1,k1,_=steps_kiem0(part)
        steps+=s1; kiem.update(k1)
    return steps,kiem,line
def steps_kiem0(ay):
    line=ay
    steps=[];kiem={}
    for part in line.split('; '):
        m,_,res=part.partition(' ')
        if res=='✓': steps.append([m,'x',None]); kiem[m]='✓'
        elif res.startswith('= '): steps.append([m,'tier '+res[2:],None]); kiem[m]='✓'
        elif res.startswith('→ '): steps.append([m,'x',res[2:]]); kiem[m]='✓'
        elif res.startswith('thiếu dữ liệu'):
            d=res.partition(' → ')[2] or None; steps.append([m,'thiếu dữ liệu',d]); kiem[m]='thiếu dữ liệu'
        elif m=='9': steps.append([m,res,None])
        else: steps.append([m,res,None]); kiem[m]=res
    return steps,kiem,line
n=0
for part in spec.split(';'):
    ma,rows=part.split(':'); tab=GIAI[ma]['tab']
    blk=next(b for b in blocks if b['range'].strip("'").startswith(tab) and 'AQ150' in b['range'])
    vals=blk['values']
    for r in map(int,rows.split(',')):
        row=vals[r-150]+['']*30
        asy=row[2:9]; odl=row[11:20]; bk=row[20] or None; bl=row[21] or None
        ay=asy[6]; t=asy[4]
        ob=next(b for b in eng if b['tab']==ma and b['row']==r)
        steps,kiem,line=steps_kiem(ay,ob.get('steps'),ob.get('kiem'))
        assert vn_num(chk([tuple(s) for s in steps],kiem)).removeprefix(' • Đã kiểm quy chuẩn: ')==line,(ma,r,line)
        pri=re.match(r'Ưu tiên (\d)',ay); top=re.search(r'★ TOP \d khung \d\d:\d\d',ay)
        d=se[ma][str(r)]
        d.update(asy=asy,odl=odl,bk=bk,bl=bl,t=t,steps=steps,kiem=kiem,pri=pri.group(1) if pri else None,top=top.group(0) if top else None)
        for b in eng:
            if b['tab']==ma and b['row']==r:
                b.update(t=t,steps=steps,kiem=kiem,pri=d['pri'],top=d['top'])
                try:
                    pass   # giữ số liệu engine (kiem_lech_tt dùng cặp xác suất–giá gốc)
                except Exception: pass
        n+=1
json.dump(eng,open(f'results/engine_{dk}.json','w'),ensure_ascii=False)
json.dump(se,open(f'results/sheet_engine_{dk}.json','w'),ensure_ascii=False)
print('đã dựng lại',n,'dòng')
