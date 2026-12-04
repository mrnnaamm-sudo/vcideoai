"""NẠP DỮ LIỆU CHUNG cho mọi giải, mọi ngày (mục 1, 2, 19–25, 27, 28, 31): FotMob → hồ sơ trận theo khuôn bộ máy chấm.
nap_ngay(ma_giai, 'YYYY-MM-DD') → danh sách trận (giờ VN) với H, A (10 trận mẫu), Elo, xG, trọng tài, đội hình (mục 27), lối đá (mục 28), lịch (mục 23)."""
import json,os,sys,datetime as dt,re,unicodedata
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from khuon import fotmob as FM
from khuon.giai import GIAI,ten_mau,CUP_CHAU_LUC
from corner_style import stats_of,_num,match_row,profile_venue,matchup,flags,summary
import lineup as LU
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def vn(t): return dt.datetime.fromisoformat(t.replace('Z','+00:00'))+dt.timedelta(hours=7)
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
def toks(s): return {w for w in re.split(r'[^a-z0-9]+',norm(s)) if len(w)>=4 and w not in('borussia','club','real','united','city','sport','football')}
ELO_ALL=json.load(open(os.path.join(ROOT,'elo/elo_all.json'))); MAP=json.load(open(os.path.join(ROOT,'elo/map.json')))
DERBY=json.load(open(os.path.join(ROOT,'rules/derby.json')))
def is_derby(a,b): return any((toks(a)&toks(x) and toks(b)&toks(y)) or (toks(a)&toks(y) and toks(b)&toks(x)) for x,y in DERBY)
ALIAS=json.load(open(os.path.join(ROOT,'khuon','elo_alias.json'))) if os.path.exists(os.path.join(ROOT,'khuon','elo_alias.json')) else {}
def _w(s): return [w for w in re.split(r'[^a-z0-9]+',norm(s)) if w]
STOP={'fc','afc','cf','sc','ac','club','de','the','sv','vfl','vfb','tsg','fsv','1','04','05','1899','1846','1848','1910'}
def elo_club(name):
    """ClubElo đã lưu (elo/elo_all.json). Khớp: bảng alias → map cũ → trùng tên → mọi từ của tên ClubElo đều có trong tên FotMob (duy nhất).
    Không khớp chắc chắn → None (bộ chạy DỪNG và báo, không trộn thang Elo ước tính với ClubElo)."""
    for k in (ALIAS.get(name),MAP.get(name),name):
        if k and k in ELO_ALL: return ELO_ALL[k][1],'ClubElo'
    nw=set(_w(name.replace('Manchester','Man')))-STOP
    c=[k for k in ELO_ALL if (set(_w(k))-STOP) and (set(_w(k))-STOP)<=nw]
    if len(c)==1: return ELO_ALL[c[0]][1],'ClubElo'
    return None
def elo_bxh(lg,tid):
    """Mục 25: giải không có ClubElo → 1500 + 110 × hiệu số bàn/trận theo bảng xếp hạng."""
    try: tb=lg['table'][0]['data']['table']['all']
    except Exception: return None
    for r in tb:
        if str(r['id'])==str(tid):
            gf,ga=map(int,r['scoresStr'].split('-')); return 1500+110*(gf-ga)/max(1,r['played']),'Elo ước tính (BXH)'
    return None
def _pair(values):
    if values is None or len(values)!=2:
        return None
    pair=tuple(_num(v) for v in values)
    return pair if all(v is not None for v in pair) else None


def _red(md,S):
    red=_pair(S.get('red_cards'))
    st=md['header']['status']
    return red or _pair([st.get('numberOfHomeRedCards'),st.get('numberOfAwayRedCards')])


def ty_so_ky(md,phut):
    """Điểm kết thúc hiệp của FotMob xác nhận các bàn trước mốc, kể cả bù giờ."""
    events=(((md['content'].get('matchFacts') or {}).get('events') or {}).get('events') or [])
    end=next((i for i,e in enumerate(events) if e.get('type')=='Half' and e.get('time')==phut),None)
    if end is None:
        return None
    goals=[e for e in events[:end] if e.get('type')=='Goal']
    if goals:
        score=goals[-1].get('newScore')
        return tuple(score) if score and len(score)==2 else None
    return (0,0)


def thong_ke_mau(md,giai):
    """Chỉ ghép ESPN vào trường góc/thẻ còn thiếu của cùng trận."""
    from khuon.nap_espn import goc_the

    c=md['content']; S=stats_of(c); S1=stats_of(c,'FirstHalf')
    c1=_pair(S1.get('corners'))
    values={'cf_ca':_pair(S.get('corners')), 'h1':sum(c1) if c1 else None,
            'yellow_cards':_pair(S.get('yellow_cards')), 'red_cards':_red(md,S)}
    fields={'cf_ca':'góc FT','h1':'góc H1','yellow_cards':'vàng','red_cards':'đỏ'}
    extra,es=goc_the(md,giai,[k for k,v in values.items() if v is None])
    source=md['_fotmob']['source']
    sources={}
    for k,v in values.items():
        if v is not None:
            sources[k]=f'{fields[k]}: {source}'
            continue
        v=extra.get(k)
        values[k]=v if k=='h1' else _pair(v)
        if values[k] is not None:
            sources[k]=f'{fields[k]}: {es}'
        else:
            sources[k]=f'{fields[k]} thiếu – {source} không có số'+(f'; {es}' if es else '')
    values['xg']=_pair(S.get('expected_goals'))
    sources['xg']='xG: '+source if values['xg'] else 'xG thiếu – FotMob không công bố'
    return values,sources


def ban_ghi(mid,tid,tour_name):
    """Một trận mẫu từ FotMob, kèm nguồn từng nhóm thống kê."""
    d=FM.tran(mid,True)
    g=d['general']
    if str(tid) not in {str(g[k]['id']) for k in ('homeTeam','awayTeam')}:
        raise ValueError(f'FotMob trận {mid} không có đội {tid}')
    home=str(g['homeTeam']['id'])==str(tid)
    i,j=(0,1) if home else (1,0)
    score=tuple(int(x) for x in d['header']['status']['scoreStr'].split(' - '))
    stat,src=thong_ke_mau(d,tour_name)
    cor=stat['cf_ca']; c1=stat['h1']; yc=stat['yellow_cards']; rc=stat['red_cards']; xg=stat['xg']
    if c1 is not None and cor and c1>sum(cor):
        c1=None
        src['h1']='góc H1 thiếu – mâu thuẫn với tổng góc FT'
    return dict(mid=str(mid),lg=tour_name,acl=tour_name.startswith('ACL'),
        date=vn(d['header']['status']['utcTime']).strftime('%d/%m/%Y'),
        opp=g['awayTeam' if home else 'homeTeam']['name'],home=home,gf=score[i],ga=score[j],
        cf=cor[i] if cor else None,ca=cor[j] if cor else None,cor=sum(cor) if cor else None,
        h1=c1,yc=(yc[i],yc[j]) if yc else None,rc=(rc[i],rc[j]) if rc else None,
        cards=sum(yc)+2*sum(rc) if yc and rc else None,
        xgf=xg[i] if xg else None,xga=xg[j] if xg else None,
        fouls=(_pair(stats_of(d['content']).get('fouls')) or (None,None))[i],
        nguon=d['_fotmob']['source'],nguon_ft=src['cf_ca'],nguon_h1=src['h1'],nguon_so_lieu=src)


def bo_mau(base,older,key):
    """Bù trận thiếu bằng trận cúp khác có số, giữ tối đa 10 trận."""
    available=iter(q for q in older if q.get(key) is not None)
    filled=[q if q.get(key) is not None else next(available,q) for q in base]
    for candidate in available:
        if len(filled)>=10:
            break
        filled.append(candidate)
    return filled


def mau10(tid,kick,*,can_the=False):
    """Mẫu FT 10 trận và mẫu riêng H1; chỉ lùi vào cúp châu lục có số thật."""
    fx=FM.doi(tid)['fixtures']['allFixtures']['fixtures']
    fin=[f for f in fx if f['status'].get('finished') and not f['status'].get('cancelled')
         and f['status']['utcTime']<kick and ten_mau(f['tournament'])]
    fin=sorted({f['id']:f for f in fin}.values(),key=lambda f:f['status']['utcTime'],reverse=True)
    def read(f):
        try:
            r=ban_ghi(f['id'],tid,ten_mau(f['tournament']))
            r['_ft_ok']=1 if r['cor'] is not None and (not can_the or r['cards'] is not None) else None
            return r
        except (RuntimeError,KeyError,ValueError,TypeError) as exc:
            print(f"⚠ Mẫu đội {tid}, trận {f['id']}: {exc}",file=sys.stderr)
            return None
    with ThreadPoolExecutor(max_workers=8) as pool:
        base=[r for r in pool.map(read,fin[:10]) if r]
        older=[]
        if len(base)<10 or any(r['h1'] is None or r['_ft_ok'] is None for r in base):
            cups=[f for f in fin[10:] if ten_mau(f['tournament']) in CUP_CHAU_LUC]
            older=[dict(r,bu_so_lieu=True) for r in pool.map(read,cups) if r]
    R=bo_mau(base,older,'_ft_ok')
    H1=bo_mau(base,older,'h1')
    for sample in (R,H1):
        sample.sort(key=lambda q:dt.datetime.strptime(q['date'],'%d/%m/%Y'),reverse=True)
    return R,[FM.duong_dan_tran(q['mid']) for q in R],fx,H1

def lich(fx,kick,team_name,elo_of):
    """Mục 23 (y hệt bộ chạy 28/11): mệt / nguy cơ xoay tua (trận kế tiếp ≤ 4 ngày là C1/EL/ACL, gặp đội Elo ≥ 1800 hoặc derby)."""
    fx=sorted((x for x in fx if ten_mau(x['tournament']) and not any(x['status'].get(k) for k in ('cancelled','postponed'))),
              key=lambda x:x['status']['utcTime'])
    prev=[x for x in fx if x['status'].get('finished') and x['status']['utcTime'][:19]<kick[:19]]
    nxt=[x for x in fx if x['status']['utcTime']>kick]
    p=prev[-1] if prev else None; n=nxt[0] if nxt else None
    k=dt.datetime.fromisoformat(kick.replace('Z','+00:00')); f=lambda x:dt.datetime.fromisoformat(x['status']['utcTime'].replace('Z','+00:00'))
    rest=(k-f(p)).total_seconds()/86400 if p else None; dn=(vn(n['status']['utcTime']).date()-vn(kick).date()).days if n else None
    cup=lambda x:ten_mau(x['tournament']) in CUP_CHAU_LUC
    eo=(elo_of(n) or (0,))[0] if n else 0
    rot=bool(n and dn<=4 and (cup(n) or eo>=1800 or is_derby(team_name,n['opponent']['name'])))
    return dict(rest=rest,prev=p and p['tournament']['name'],next=n and f"{n['tournament']['name']} gặp {n['opponent']['name']} ngày {vn(n['status']['utcTime']):%d/%m} (sau {dn} ngày)",
                next_utc=n and n['status']['utcTime'],tired=bool(p and (rest<3 or (cup(p) and rest<=4.5))),rot=rot)
def trong_tai(md):
    """Mục 4/5: trọng tài và vàng TB/trận so với TB giải (FotMob)."""
    try: R=md['content']['matchFacts']['infoBox']['Referee']
    except Exception: return None
    st={s['type']:s for s in R.get('stats',[])}
    y=st.get('yellowCards'); m=st.get('matches')
    rd=st.get('redCards') or {}; fouls=st.get('fouls') or {}
    if not R.get('text'): return None
    if not y: return dict(name=R['text'],ryc=None,ravg=None,rm=0)
    return dict(name=R.get('text'),ryc=y.get('value'),ravg=y.get('average'),rm=(m or {}).get('value',0),red=rd.get('value'),fouls=fouls.get('value'))
def hang(lg,tid):
    tb=(lg.get('table') or [])
    for group in tb:
        rows=group.get('data',{}).get('table',{}).get('all',[])
        for pos,r in enumerate(rows,1):
            if str(r.get('id'))!=str(tid): continue
            pts=r.get('pts')
            pos=r.get('idx') or pos
            return f"#{pos}"+(f' ({pts} điểm)' if pts is not None else '')
    return None

def luc_luong(md,tid,bo_sung=None):
    lu=(md.get('content') or {}).get('lineup') or {}
    team=next((lu.get(k) for k in ('homeTeam','awayTeam') if str((lu.get(k) or {}).get('id'))==str(tid)),None) or {}
    parts=[]
    verified=bo_sung or {}
    for k,label,predicate in (('injury','chấn thương',lambda v:'inj' in v),
                              ('suspension','treo giò',lambda v:'susp' in v),
                              ('doubt','nghi ngờ',lambda v:'doubt' in v or 'questionable' in v)):
        names=[]
        for p in team.get('unavailable') or []:
            u=p.get('unavailability') or {}
            reason=' '.join(str(u.get(key) or '') for key in ('type','expectedReturn')).lower()
            doubtful='doubt' in reason or 'questionable' in reason or 'few days' in reason
            if (doubtful if k=='doubt' else not doubtful and predicate(reason)):
                names.append(p['name'])
        extra=verified.get(k)
        if not names and extra: names.extend(extra)
        if names: result=', '.join(dict.fromkeys(names))
        elif k=='suspension' and extra==[]:
            result='không có tên trong danh sách án vòng này (J.League)'
        elif isinstance(team.get('unavailable'),list):
            result='FotMob không liệt kê'
        else: result='thiếu dữ liệu – nguồn chưa công bố/xác nhận'
        parts.append(f"{label} {result}")
    starters=team.get('starters') or []
    kind=lu.get('lineupType')
    if len(starters)==11 and kind in ('standard','predicted'):
        parts.append(('đội hình chính thức' if kind=='standard' else 'đội hình dự kiến')+
                     f" {team.get('formation') or ''}: "+', '.join(p['name'] for p in starters))
    elif verified.get('pred'):
        parts.append('đội hình dự kiến từ nguồn báo chí, chưa chính thức: '+verified['pred'])
    else:
        parts.append('thiếu dữ liệu – chưa có đội hình dự kiến/chính thức'+
                     (' (FotMob chỉ nêu XI trận trước)' if kind=='lastStarting11' else ''))
    return dict(du=all('thiếu dữ liệu' not in p for p in parts),txt=' • '.join(parts))

def doi_hinh(files,tid,next_path,min_mau=10,*,extra=None,rotation=0.0):
    """Mục 27: đội hình giả định + FotMob dự kiến/chính thức (lineup.team_report)."""
    r=LU.team_report(files,str(tid),next_path,rotation=rotation,extra=extra)
    if not r or r['n']<min_mau or len(r['mine'])!=11: return None,None
    out={}
    for part in('att','def','all'):
        x=r['idx'][part]; a,b=x.get('rel'),x.get('rel_fm')
        v=(a+b)/2 if (a is not None and b is not None) else (a if a is not None else b)
        warn=(r.get('agree') is not None and r['agree']<=6 and r.get('fm_pred_type')!='standard') or (a is not None and b is not None and (a-1)*(b-1)<0 and abs(a-b)>0.2 and r.get('fm_pred_type')!='standard')
        if r.get('fm_pred_type')=='standard' and b is not None: v,warn=b,False      # mục 27(f): có đội hình chính thức → dùng chính thức
        out[part]=(v,warn)
    if r.get('agree') is None:
        r['unconfirmed']=True
        return None,r
    if any(v is None for v,_ in out.values()):
        return None,r
    return out,r
def loi_da(files_h,files_a,th,ta,hn,an,min_mau=1):
    """Mục 28: hồ sơ lối đá & chuyển đổi ra góc từ 10 trận mẫu."""
    RH=[x for x in (match_row(p,str(th)) for p in files_h) if x]; RA=[x for x in (match_row(p,str(ta)) for p in files_a) if x]
    if not RH or not RA: return dict(fl=[],txt='Lối đá (mục 28): thiếu dữ liệu – trang trận mẫu không có thống kê góc',m={})
    PH,PA=profile_venue(RH,True),profile_venue(RA,False); m=matchup(PH,PA)
    txt=summary(hn,an,PH,PA,m)
    F=flags(PH,PA,m,hn,an) if m else []
    if m is None or min(len(RH),len(RA))<min_mau or (min_mau>1 and any(P[k] is None for P in (PH,PA) for k in ('xf','xa','tbf','tba','poss','wide','head'))):
        return dict(fl=[],txt=f'Lối đá (mục 28): thiếu dữ liệu – chỉ dùng để tham khảo ({len(RH)}/10 và {len(RA)}/10 trận có góc và thiếu hồ sơ chi tiết) • '+txt,m={})
    return dict(fl=F,txt=txt,m=m)
def doi_dau(md,kick,th,ta,chi_tiet=True,*,tai_tran=None):
    """Lịch đối đầu FotMob và thống kê 90 phút của từng trận."""
    from rules import h2h as H2H
    ds=[]
    for m in (((md.get('content') or {}).get('h2h') or {}).get('matches') or []):
        st=m.get('status') or {}
        if not st.get('finished') or st.get('cancelled') or not st.get('scoreStr'):
            continue
        try:
            hg,ag=(int(z) for z in st['scoreStr'].split(' - '))
        except ValueError:
            continue
        sh=((st.get('reason') or {}).get('short') or 'FT').upper()
        ds.append(dict(date=st['utcTime'][:10],kick=st['utcTime'],comp=(m.get('league') or {}).get('name'),
            home_id=str(m['home']['id']),away_id=str(m['away']['id']),home=m['home']['name'],away=m['away']['name'],
            hg=hg,ag=ag,ket_thuc='Pen' if 'PEN' in sh else ('AET' if sh in ('AET','ET') else 'FT'),
            fid=(m.get('matchUrl') or '').rpartition('#')[2]))
    ds=H2H.loc(ds,kick)
    def detail(q):
        if not q['fid'] or q.get('cu'):
            return
        try:
            d=(tai_tran or FM.tran)(q['fid'],True)
            c=d['content']; S1=stats_of(c,'FirstHalf')
            q['h1']=ty_so_ky(d,45)
            if q['ket_thuc'] in ('AET','Pen'):
                q['score90']=ty_so_ky(d,90)
                S2=stats_of(c,'SecondHalf')
                def pair90(key):
                    p1,p2=_pair(S1.get(key)),_pair(S2.get(key))
                    return tuple(a+b for a,b in zip(p1,p2)) if p1 and p2 else None
                cor,y,r=(pair90(k) for k in ('corners','yellow_cards','red_cards'))
            else:
                S=stats_of(c)
                cor,y,r=_pair(S.get('corners')),_pair(S.get('yellow_cards')),_red(d,S)
            c1=_pair(S1.get('corners'))
            q.update(cor=cor,cor_h1=sum(c1) if c1 else None,cards=sum(y)+2*sum(r) if y and r else None)
        except (RuntimeError,KeyError,ValueError,TypeError) as exc:
            q['thieu_chi_tiet']=str(exc)
    if chi_tiet:
        with ThreadPoolExecutor(max_workers=8) as pool:
            list(pool.map(detail,ds))
    return ds

def mean_fouls(R):
    v=[r['fouls'] for r in R if r.get('fouls') is not None]
    return sum(v)/len(v) if len(v)>=8 else None


def xgsum(R):
    v=[r for r in R if r.get('xgf') is not None and r.get('xga') is not None]
    return dict(n=len(v),xgf=sum(r['xgf'] for r in v)/len(v),xga=sum(r['xga'] for r in v)/len(v)) if v else None
def nap_ngay(ma,ngay,chi_tran=None,*,refresh=False):
    """Ngày và giờ VN. Lỗi nguồn chính được báo tại điểm nạp."""
    return _nap_fotmob(ma,ngay,chi_tran,refresh=refresh)


@lru_cache(maxsize=1)
def nguon_bo_sung():
    path=os.environ.get('KHUON_LUC_LUONG')
    p=Path(path) if path else Path(ROOT)/'results'/'nguon_bo_sung_J1_04-06.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() or path else {}


def _extra(source,name):
    key=lambda x: re.sub(r'[^a-z0-9]','',norm(x).removesuffix(' 1969').replace('ichihara','').removesuffix(' fc'))
    return next((r for n,r in source.items() if key(n)==key(name)),{})

def _nap_fotmob(ma,ngay,chi_tran,*,refresh=False):
    cf=GIAI[ma]
    lg=FM.giai(cf['fotmob'])
    M=[m for m in lg['fixtures']['allMatches'] if vn(m['status']['utcTime']).strftime('%Y-%m-%d')==ngay and not m['status'].get('cancelled')]
    if chi_tran:
        M=[m for m in M if any(str(m['id'])==q or any(norm(q) in norm(m[s]['name'])
                                                   for s in ('home','away')) for q in chi_tran)]
    M.sort(key=lambda m:(m['status']['utcTime'],str(m['id'])))
    out=[]
    for m in M:
        kick=m['status']['utcTime']; th,ta=str(m['home']['id']),str(m['away']['id']); hn,an=m['home']['name'],m['away']['name']
        md=FM.tran(m['id'],False,max_age=0 if refresh else 1800); nxt=FM.duong_dan_tran(m['id'])
        with ThreadPoolExecutor(max_workers=2) as pool:
            home=pool.submit(mau10,th,kick,can_the='card' in cf['tt'])
            away=pool.submit(mau10,ta,kick,can_the='card' in cf['tt'])
            H,fh,fxh,HH=home.result()
            A,fa,fxa,AH=away.result()
        evidence=nguon_bo_sung()
        updates=evidence.get(ma,{}).get(ngay,{})
        eh_tin,ea_tin=(_extra(updates,nm) for nm in (hn,an))
        if (eh_tin or ea_tin) and not evidence.get('kiem_luc_utc'):
            raise ValueError('Mục 7/23 thiếu thời điểm kiểm nguồn bổ sung')
        if cf['elo']=='clubelo':
            eh=elo_club(hn); ea=elo_club(an)
            thieu=[n_ for n_,e_ in ((hn,eh),(an,ea)) if not e_]
            if thieu: raise SystemExit(f"DỪNG – chưa khớp Elo (mục 25) cho: {thieu}. Thêm vào khuon/elo_alias.json dạng {{\"Tên FotMob\": \"Tên ClubElo\"}} rồi chạy lại.")
        else: eh=elo_bxh(lg,th); ea=elo_bxh(lg,ta)
        def eof(f):
            opp=f['opponent']
            if cf['elo']=='bxh' and str(f['tournament'].get('leagueId'))==str(cf['fotmob']):
                return elo_bxh(lg,opp.get('id'))
            return elo_club(opp['name'])
        if not eh or not ea:
            raise RuntimeError(f'Mục 25 thiếu Elo/BXH FotMob cho {hn} – {an}')
        sched=tuple(dict(lich(fx,kick,nm,eof),rank=hang(lg,tid),goal=tin.get('goal'))
                    for fx,nm,tid,tin in ((fxh,hn,th,eh_tin),(fxa,an,ta,ea_tin)))
        LH,rh=doi_hinh(fh,th,nxt,extra=eh_tin,rotation=0.2 if sched[0]['rot'] else 0.0)
        LA,ra=doi_hinh(fa,ta,nxt,extra=ea_tin,rotation=0.2 if sched[1]['rot'] else 0.0)
        starts=md['_fotmob']
        tin_src=tuple(dict.fromkeys(eh_tin.get('sources',[])+ea_tin.get('sources',[])))
        source=f"{starts['source']}: {starts['url']} (API {starts['api']}; {starts['checked_utc']})"
        ll=(luc_luong(md,th,eh_tin),luc_luong(md,ta,ea_tin))
        if tin_src:
            source+=' • mục 7/23 bổ sung ('+evidence['kiem_luc_utc']+'): '+'; '.join(tin_src)
        ref=trong_tai(md)
        if ref:
            ref['source']=f"{starts['source']}: {starts['url']}"
        out.append(dict(giai=ma,mid=str(m['id']),kick=kick,gio=vn(kick).strftime('%H:%M'),ngay=vn(kick).strftime('%d/%m/%Y'),
            hn=hn,an=an,th=th,ta=ta,lab=f"{hn} (Nhà) – {an} (Khách)",H=H,A=A,mau_h1=(HH,AH),elo=(eh,ea),xg=(xgsum(H),xgsum(A)),
            ref=ref,lineup=(LH,LA),lineup_raw=(rh,ra),cs=loi_da(fh,fa,th,ta,hn,an,min_mau=8),
            sched=sched,luc_luong=ll,nguon_tran=source,fotmob=starts,h2h_nguon=f"H2H: {starts['source']}",
            derby=is_derby(hn,an),h2h=doi_dau(md,kick,th,ta)))
    return out
if __name__=='__main__':
    ma,ngay=sys.argv[1],sys.argv[2]
    R=nap_ngay(ma,ngay,sys.argv[3] if len(sys.argv)>3 else None)
    for r in R: print(r['gio'],r['lab'],'| mẫu',len(r['H']),len(r['A']),'| Elo',r['elo'],'| TT',(r['ref'] or {}).get('name'),'| lối đá',len(r['cs']['fl']))
