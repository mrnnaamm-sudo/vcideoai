"""KHỐI PHONG ĐỘ 10 TRẬN (cột BP:CS của tab, công thức L5 lọc theo $B$1) – cùng định dạng j1/form.py.
python3 -B khuon/phong_do.py <mã giải> <YYYY-MM-DD> <tệp ra> [<dòng bắt đầu>]
Có <dòng bắt đầu> (dòng trống đầu tiên sau khối đã có ở cột BP) → thêm results/ke_hoach_phong_do_<mã>_<dd-mm>.json (vùng BP:CO cần ghi).
Mỗi đội: 10 dòng trận mẫu (mục 1–2, như bộ máy dùng) + 1 dòng 'TB 10 trận'."""
import json,sys,os,datetime as dt
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from khuon import nap, fotmob as FM
from corner_style import stats_of,_num
def pair(St,k,i,j):
    v=St.get(k); return (_num(v[i]),_num(v[j])) if v else (None,None)
def n(x): return '' if x is None else (int(x) if float(x).is_integer() else str(x).replace('.',','))
def ht_of(c,home):
    try:
        ev=c['matchFacts']['events']['events']
        gl=[e for e in ev if e.get('type')=='Goal' and ((e.get('time') or 0)<=45 or str(e.get('timeStr','')).startswith('45+'))]
        hh=sum(1 for e in gl if e.get('isHome')); aa=len(gl)-hh; return (hh,aa) if home else (aa,hh)
    except Exception: return None
def main(ma,ngay,out,dong=None):
    d0=dt.date.fromisoformat(ngay); SER=(d0-dt.date(1899,12,30)).days
    F=[]; M=nap.nap_ngay(ma,ngay)
    for m in M:
        for nm,R in ((m['hn'],m['H']),(m['an'],m['A'])):
            lab=f"{nm} • {m['hn']} (Nhà) – {m['an']} (Khách)"; rows=[]
            for q in R:
                home=q['home']; i,j=(0,1) if home else (1,0)
                if q.get('nguon')=='ESPN':        # số liệu từ khuon/espn.thong_ke
                    t=q['t']; P=lambda k:(t[k][i],t[k][j]) if t.get(k) else (None,None)
                    c1t=q.get('h1'); cf=(q['cf'],q['ca']); y=P('vang'); rd=P('do'); sh=P('sut'); so=P('sut_trung'); fo=P('pham_loi'); sv=(None,None)
                    po=P('cam_bong')[0]; ht=q.get('ht')
                else:
                    d=FM.tran(q['mid'],True); c=d['content']
                    A=stats_of(c); H1=stats_of(c,'FirstHalf')
                    c1=pair(H1,'corners',i,j); cf=pair(A,'corners',i,j); y=pair(A,'yellow_cards',i,j); rd=pair(A,'red_cards',i,j)
                    sh=pair(A,'total_shots',i,j); so=pair(A,'ShotsOnTarget',i,j); fo=pair(A,'fouls',i,j); sv=pair(A,'keeper_saves',i,j)
                    po=pair(A,'BallPossesion',i,j)[0]; ht=ht_of(c,home)
                    c1t=sum(c1) if None not in c1 else None
                cft=sum(cf) if None not in cf else None
                ry=(rd[0] or 0,rd[1] or 0)
                lg='ACL Elite' if q.get('acl') else q['lg'] if q['lg']!='J1' else 'J1 League'
                if q.get('bu_so_lieu'): lg+=' • BÙ SỐ LIỆU'
                nguon=' • '.join(filter(None,(q.get('nguon','FotMob'),q.get('nguon_ft'),q.get('nguon_h1'))))
                rows.append([SER,lab,q['date'],q['opp'],'Nhà' if home else 'Khách',lg,
                  'Thắng' if q['gf']>q['ga'] else ('Hòa' if q['gf']==q['ga'] else 'Thua'),
                  f"{ht[0]}–{ht[1]}" if ht else '',f"{q['gf']}–{q['ga']}",n(c1t),n(cft-c1t if (cft is not None and c1t is not None) else None),n(cft),n(cf[0]),n(cf[1]),
                  n(y[0]),n(y[1]),n((y[0] or 0)+(y[1] or 0)) if y[0] is not None else '',n(ry[0]),n(ry[1]),n((y[0] or 0)+(y[1] or 0)+2*(ry[0]+ry[1])) if y[0] is not None else '',
                  n(po),f"{n(sh[0])}–{n(sh[1])}" if sh[0] is not None else '',f"{n(so[0])}–{n(so[1])}" if so[0] is not None else '',
                  f"{n(fo[0])}–{n(fo[1])}" if fo[0] is not None else '',f"{n(sv[0])}–{n(sv[1])}" if sv[0] is not None else '',nguon])
            def avg(ix):
                v=[float(str(x[ix]).replace(',','.')) for x in rows if x[ix]!='']; return (f"{sum(v)/len(v):.1f}".replace('.',',')) if v else ''
            gf=sum(q['gf'] for q in R)/len(R) if R else None
            ga=sum(q['ga'] for q in R)/len(R) if R else None
            diem=f"{gf:.1f}–{ga:.1f}".replace('.',',') if R else ''
            nguon_tb=R[0].get('nguon','FotMob') if R else 'FotMob'
            nguon_goc=dict.fromkeys(q[k] for k in ('nguon_ft','nguon_h1') for q in R if q.get(k))
            F+=rows+[[SER,lab,f'TB {len(R)} trận','','','','','',diem,*[avg(k) for k in range(9,21)],'','','','',
                      ' • '.join((nguon_tb,*nguon_goc))]]
    json.dump(F,open(out,'w'),ensure_ascii=False); print(len(F),'dòng →',out)
    TT=[]
    for m in M:
        r=m['ref'] or {}; nm=r.get('name') or ''
        yc,avg,rm=r.get('ryc'),r.get('ravg'),r.get('rm') or 0
        source=r.get('source') or m.get('nguon_tran','FotMob')
        if not nm: label='CHỜ CÔNG BỐ'
        elif rm<10 or yc is None or avg is None: label='MẪU MỎNG'
        else: label='CHẶT TAY' if yc>=avg*1.1 else 'NHẸ TAY' if yc<=avg*0.9 else 'TRUNG BÌNH'
        if ma=='J1': effect='J1 không chấm thẻ theo mục 29(g)'
        else: effect='Theo mục 5 (trọng tài) trong bộ máy' if label not in ('MẪU MỎNG','CHỜ CÔNG BỐ') else 'Chưa đủ mẫu trọng tài để xét B/C+ theo mục 5'
        why='thiếu dữ liệu – nguồn chưa công bố trọng tài • ' if not nm else ''
        TT.append([SER,f"{m['gio']} • {m['lab']}",nm or 'Chưa công bố',source,rm or '',
                   n(round(yc,2)) if yc is not None else '',n(round(avg,2)) if avg is not None else '',
                   n(r.get('red')),n(r.get('fouls')),label,why+effect])
    json.dump(TT,open(out.replace('.json','_trong_tai.json'),'w'),ensure_ascii=False)
    if dong:
        from khuon.giai import GIAI
        tab=GIAI[ma]['tab']; d=int(dong); kh=f"results/ke_hoach_phong_do_{ma}_{d0.strftime('%d-%m')}.json"
        json.dump([dict(range=f"'{tab}'!BP{d}:CO{d+len(F)-1}",values=F)],open(kh,'w'),ensure_ascii=False); print('kế hoạch ghi',f"'{tab}'!BP{d}:CO{d+len(F)-1}",'→',kh)
if __name__=='__main__': main(*sys.argv[1:])
