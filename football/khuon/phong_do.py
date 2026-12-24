"""Xuất phong độ BP:CO và trọng tài BP:BZ từ cùng hồ sơ dùng chấm kèo."""
import datetime as dt
import json
import os
import sys

sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from khuon import nap, fotmob as FM, nguon as NG, gon as GON
from khuon.giai import BO_THE, GIAI
from corner_style import stats_of, _num


def n(x, decimals=1):
    if x is None:
        return ''
    return int(x) if float(x).is_integer() else f'{x:.{decimals}f}'.replace('.',',')


def format_pair(pair):
    return f'{n(pair[0])}–{n(pair[1])}' if pair is not None else ''


def avg(values):
    observed=[v for v in values if v is not None]
    return n(sum(observed)/len(observed)) if observed else ''


def avg_pair(values):
    observed=[v for v in values if v is not None]
    return '–'.join(str(avg(col)) for col in zip(*observed)) if observed else ''


def record(q):
    i,j=(0,1) if q['home'] else (1,0)
    external=q.get('espn')
    if external:
        S={}
        ht=nap._pair(external.get('h1'))
    else:
        md=FM.tran(q['mid'],expected=q.get('identity'))
        S=stats_of(md['content'])
        ht=nap.ty_so_ky(md,45)
    stats={'cầm bóng':('BallPossesion','cam_bong'),'sút':('total_shots','sut'),
           'sút trúng':('ShotsOnTarget','sut_trung'),'lỗi':('fouls','pham_loi'),'cứu thua':('keeper_saves',None)}
    out={}
    sources=GON.thieu(q['nguon_so_lieu'].values())   # mục 32: không ghi tên nguồn
    for label,(key,alt) in stats.items():
        p=nap._pair(external.get(alt) if external else S.get(key))
        out[label]=(p[i],p[j]) if p else None
        if p is None:
            sources.append(f'{label} thiếu – chưa công bố')
    if ht is None:
        sources.append('bàn H1 thiếu – chưa có mốc kết thúc hiệp')
    out['ht']=(ht[i],ht[j]) if ht else None
    out['xg']=(q['xgf'],q['xga']) if q.get('xgf') is not None else None
    if out['xg'] is not None:
        sources.append('xG ghi–lọt '+format_pair(out['xg']))
    out['nguon']=' • '.join(dict.fromkeys(sources)) or 'đủ số liệu'
    return out


def thanh_tich(rows):
    if not rows:
        return 'thiếu dữ liệu – mẫu không có trận'
    w=sum(q['gf']>q['ga'] for q in rows)
    d=sum(q['gf']==q['ga'] for q in rows)
    return f"{len(rows)} trận, {w}T-{d}H-{len(rows)-w-d}B, bàn ghi/lọt {sum(q['gf'] for q in rows)}–{sum(q['ga'] for q in rows)}"


def phong_do_team(ser,lab,R,H1,is_home):
    rows=[]; data=[]
    for q in R:
        p=record(q)
        data.append(p)
        lg=q['lg']+(' • BÙ SỐ LIỆU' if q.get('bu_so_lieu') else '')
        cft,c1=q['cor'],q['h1']
        h2=cft-c1 if cft is not None and c1 is not None else None
        y,r=q['yc'] or (None,None),q['rc'] or (None,None)
        win='Thắng' if q['gf']>q['ga'] else 'Hòa' if q['gf']==q['ga'] else 'Thua'
        rows.append([ser,lab,q['date'],q['opp'],'Nhà' if q['home'] else 'Khách',lg,win,
                     format_pair(p['ht']),f"{q['gf']}–{q['ga']}",n(c1),n(h2),n(cft),n(q['cf']),n(q['ca']),
                     n(y[0]),n(y[1]),n(sum(y)) if q['yc'] else '',n(r[0]),n(r[1]),n(q['cards']),
                     n(p['cầm bóng'][0]) if p['cầm bóng'] else '',
                     *(format_pair(p[k]) for k in ('sút','sút trúng','lỗi','cứu thua')),p['nguon']])
    def avg_col(col):
        return avg(float(str(row[col]).replace(',','.')) for row in rows if row[col]!='')
    base={q['mid'] for q in R}
    b=[q for q in H1 if q['mid'] not in base]
    h1_count=sum(q.get('h1') is not None for q in H1)
    h2_count=sum(row[10]!='' for row in rows)
    notes=[f'Góc H1 {h1_count}/{len(H1)}; H2 {h2_count}/{len(R)}',
           f"xG {avg_pair(p['xg'] for p in data) or 'thiếu – chưa công bố'} ({sum(p['xg'] is not None for p in data)}/{len(R)} trận)"]
    from khuon.giai import mau_tran
    if len(R)<mau_tran(ser):   # mục 1: 15 trận từ 17/12, trước đó 10
        notes.append(f'thiếu mẫu – chỉ có {len(R)} trận hợp lệ và chưa đủ trận cúp để bù')
    if b:
        notes.append('Mẫu H1 riêng • BÙ SỐ LIỆU: '+', '.join(
            f"{q['date']} {q['opp']} ({q['lg']}, H1 {n(q['h1'])})" for q in b))
    venue='sân nhà' if is_home else 'sân khách'
    same=thanh_tich([q for q in R if q['home']==is_home])
    rows.append([ser,lab,f'TB {len(R)} trận','','',f'{venue}: {same}',thanh_tich(R),
                 avg_pair(p['ht'] for p in data),avg_pair((q['gf'],q['ga']) for q in R),
                 avg(q['h1'] for q in H1),*(avg_col(i) for i in range(10,21)),
                 *(avg_pair(p[k] for p in data) for k in ('sút','sút trúng','lỗi','cứu thua')),
                 ' • '.join(notes)])
    return rows


def nhan_trong_tai(name,n,yellow,league_avg):
    if not name:
        return 'CHỜ CÔNG BỐ'
    if n<10 or yellow is None or league_avg is None:
        return 'MẪU MỎNG'
    if yellow>=league_avg*1.1:
        return 'CHẶT TAY'
    if yellow<=league_avg*0.9:
        return 'NHẸ TAY'
    return 'TRUNG BÌNH'


def dong_trong_tai(m,ma,ser):
    r=m['ref'] or {}
    nm=r.get('name')
    yc,avg_league,rm=r.get('ryc'),r.get('ravg'),r.get('rm') or 0
    source=r.get('source') or m['nguon_tran'].split(' • ',1)[0]
    label=nhan_trong_tai(nm,rm,yc,avg_league)
    if ma in BO_THE:
        effect=f"{'J1' if ma=='J1' else GIAI[ma]['ten']} bỏ kèo thẻ theo mục 29(g)"
    else:
        effect='Theo mục 5' if label not in ('MẪU MỎNG','CHỜ CÔNG BỐ') else 'Chưa đủ mẫu trọng tài để xét B/C+ theo mục 5'
    missing=[]
    if not nm:
        missing.append('trọng tài')
    else:
        missing.extend(k for k,v in [('số trận',rm or None),('vàng',yc),('TB giải',avg_league),
                                     ('đỏ',r.get('red')),('lỗi',r.get('fouls'))] if v is None)
    why=('thiếu dữ liệu – chưa công bố: '+', '.join(missing)+' • ') if missing else ''
    trace=(m.get('nguon_muc') or {}).get('ref')
    if trace and not nm and NG.text(trace)!=NG.PENDING:
        why=why.removesuffix(' • ')+f' ({NG.text(trace).lower()}) • '
    return [ser,f"{m['gio']} • {m['lab']}",nm or 'Chưa công bố',GON.pham_vi_trong_tai(source,yc),rm or '',
            n(yc,2),n(avg_league,2),n(r.get('red'),2),n(r.get('fouls'),2),label,why+effect]


def du_lieu(ma,ngay,M):
    d0=dt.date.fromisoformat(ngay)
    ser=(d0-dt.date(1899,12,30)).days
    form=[]
    for m in M:
        for nm,R,H1,home in zip((m['hn'],m['an']),(m['H'],m['A']),m['mau_h1'],(True,False)):
            form.extend(phong_do_team(ser,f"{nm} • {m['lab']}",R,H1,home))
    refs=[dong_trong_tai(m,ma,ser) for m in M]
    return form,refs


def xuat(ma,ngay,out,M,dong=None):
    form,refs=du_lieu(ma,ngay,M)
    for path,rows in ((out,form),(out.replace('.json','_trong_tai.json'),refs)):
        with open(path,'w',encoding='utf-8') as f:
            json.dump(rows,f,ensure_ascii=False)
        print(len(rows),'dòng →',path)
    if dong:
        tab=GIAI[ma]['tab']; col=GIAI[ma]['cot']; d=int(dong)
        day=dt.date.fromisoformat(ngay)
        path=f"results/ke_hoach_phong_do_{ma}_{day:%d-%m}.json"
        with open(path,'w',encoding='utf-8') as f:
            json.dump([dict(range=f"'{tab}'!{col['khoi']}{d}:{col['het_phong_do']}{d+len(form)-1}",values=form)],f,ensure_ascii=False)



def main(ma,ngay,out,dong=None):
    xuat(ma,ngay,out,nap.nap_ngay(ma,ngay),dong)


if __name__=='__main__':
    main(*sys.argv[1:])
