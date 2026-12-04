"""NẠP DỮ LIỆU DỰ PHÒNG từ ESPN khi FotMob lỗi (QUY_TRINH Bước 1: FotMob lỗi → ESPN). Cùng khuôn đầu ra với khuon/nap.nap_ngay
để bộ máy chấm y hệt; chỉ nạp dữ liệu, KHÔNG đổi quy chuẩn.
Có: 10 trận mẫu (mục 1–2: VĐQG + ACL; trận thiếu góc bỏ, lùi thêm), bàn, góc FT, thẻ, H1 bàn, Elo BXH (mục 25, bảng ESPN mùa hiện tại),
    lịch mệt/xoay tua (mục 23), đối đầu (mục 31, tối đa 10 trận, có góc/thẻ/H1 từng trận).
Không có (ghi rõ ở báo cáo): xG (mô hình chỉ dùng bàn thắng), góc H1 khi ESPN thiếu bình luận và không có mẫu bổ sung,
    đội hình dự kiến (mục 27 → 'thiếu dữ liệu đội hình'), hồ sơ lối đá (mục 28 → 'thiếu số liệu'), trọng tài (→ 'Chưa công bố')."""
import json,os,sys,datetime as dt
from functools import lru_cache
from pathlib import Path
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from khuon import espn as E
from khuon import fotmob as FM
from khuon.giai import GIAI
from khuon.nap import vn,norm,is_derby,xgsum,elo_club,doi_dau as doi_dau_fotmob
NGUON='ESPN'
MAU={'jpn.1':'J1 League','eng.1':'English Premier League','esp.1':'Spanish LALIGA','ger.1':'German Bundesliga','ita.1':'Italian Serie A','fra.1':'French Ligue 1',
     'uefa.champions':'UEFA Champions League','uefa.europa':'UEFA Europa League','afc.champions':'ACL','afc.cup':'ACL','afc.championstwo':'ACL'}
CUP=('UEFA Champions League','UEFA Europa League','ACL')
CUP_SLUGS={slug for slug,nm in MAU.items() if nm in CUP}
NGUON_H1='góc H1: FotMob (Sheet phong độ 28–29/11)'
NGUON_H1_WEB='góc H1: FotMob (trang trận)'
NGUON_FT_WEB='góc FT: FotMob (trang trận)'

def khoa_h1(doi,ngay,doi_thu):
    ngay=dt.datetime.strptime(ngay,'%d/%m/%Y').date()
    return norm(doi),ngay,norm(doi_thu)

@lru_cache(maxsize=1)
def doc_goc_h1_bo_sung():
    """[Nhà, ngày, khách, góc H1, góc FT nhà, góc FT khách, mã trang FotMob (nếu đã kiểm trực tiếp)]."""
    p=Path(__file__).with_name('gia')/'goc_h1_bo_sung.json'
    out={}
    if p.exists():
        for nha,ngay,khach,h1,cf,ca,*trang in json.loads(p.read_text(encoding='utf-8')):
            for a,b,goc in ((nha,khach,(cf,ca)),(khach,nha,(ca,cf))):
                k=khoa_h1(a,ngay,b)
                v=(h1,*goc,*trang)
                if k in out and out[k]!=v:
                    raise ValueError(f'Góc H1 bổ sung mâu thuẫn: {a}, {ngay}, {b}')
                out[k]=v
    return out

def ghep_goc_h1(doi,R,H1,bo_sung):
    """Ghép trong mẫu FT; vẫn dùng các trận cúp ESPN có H1 để bù tối đa 10 trận."""
    mau={q['mid']:q for q in H1}
    da_ghep=False
    for q in R:
        v=bo_sung.get(khoa_h1(doi,q['date'],q['opp']))
        if v and len(v)==4:
            h1,cf,ca,_=v
            if 0<=h1<=cf+ca:
                if (cf,ca)!=(q['cf'],q['ca']):
                    q.update(cf=cf,ca=ca,cor=cf+ca,nguon_ft=NGUON_FT_WEB)
                q.update(h1=h1,nguon_h1=NGUON_H1_WEB)
                da_ghep=True
        if q['h1'] is not None:
            mau[q['mid']]=q
            continue
        if v is None or len(v)!=3:
            continue
        h1,cf,ca=v
        if (cf,ca,cf+ca)!=(q['cf'],q['ca'],q['cor']) or not 0<=h1<=cf+ca:
            continue
        q.update(h1=h1,nguon_h1=NGUON_H1)
        mau[q['mid']]=q
        da_ghep=True
    if not da_ghep:
        return H1
    trong_mau=[q for q in R if q['mid'] in mau]
    ids={q['mid'] for q in trong_mau}
    return (trong_mau+[q for q in H1 if q['mid'] not in ids])[:10]

def _slug(e): return (e.get('league') or {}).get('slug') or ''
def _status(e):
    return (e['competitions'][0].get('status') or e.get('status') or {}).get('type',{})

def _hop_le(e):
    return not any(x in _status(e).get('name','') for x in ('CANCEL','POSTP','ABANDON','SUSPEND'))

def _xong(e):
    return _hop_le(e) and _status(e).get('completed')
def _so(c):
    s=c.get('score'); s=s.get('value') if isinstance(s,dict) else s
    try: return int(float(s))
    except Exception: return None
def ban_ghi(e,tid):
    """Một trận mẫu ESPN → bản ghi khuôn bộ máy (gf, ga, cf, ca, cor, h1, cards, home…)."""
    sl=_slug(e); d=E.tran(sl,e['id'],True); t=E.thong_ke(d)
    cs=d['header']['competitions'][0]['competitors']; nha=next(c for c in cs if c.get('homeAway')=='home')
    home=str(nha['team']['id'])==str(tid); i,j=(0,1) if home else (1,0)
    gf,ga=(t['ft'][i],t['ft'][j]); g=t['goc_ft']; v=t['vang']; r=t['do']
    cor_ok=g[0] is not None and g[1] is not None
    cards=(v[0]+v[1]+2*((r[0] or 0)+(r[1] or 0))) if v[0] is not None and v[1] is not None else None
    opp=next(c for c in cs if str(c['team']['id'])!=str(tid))['team']['displayName']
    lg=MAU[sl]
    return dict(mid=str(e['id']),slug=sl,nguon=NGUON,lg=lg,acl=(lg=='ACL'),date=vn(e['date']).strftime('%d/%m/%Y'),opp=opp,home=home,gf=gf,ga=ga,
        cf=g[i] if cor_ok else None,ca=g[j] if cor_ok else None,cor=(g[0]+g[1]) if cor_ok else None,h1=t['goc_h1'],
        cards=int(cards) if cards is not None else None,xgf=None,xga=None,ht=(t['h1'][i],t['h1'][j]) if None not in t['h1'] else None,t=t,i=i,j=j)
def mau10(tid,kick,can_the=False):
    """Bù mẫu FT bằng trận cũ có số liệu, bù H1 riêng bằng cúp châu lục."""
    ev=sorted((e for e in E.lich_doi(tid) if _slug(e) in MAU and _xong(e) and e['date']<kick),
              key=lambda e:e['date'],reverse=True)
    du=[]; thieu=[]; h1=[]
    for idx,e in enumerate(ev):
        if len(du)==10 and (len(h1)==10 or _slug(e) not in CUP_SLUGS):
            continue
        try: r=ban_ghi(e,tid)
        except (RuntimeError,ValueError,KeyError,StopIteration): continue
        if idx>=10: r['bu_so_lieu']=True
        if r['cor'] is not None and (not can_the or r['cards'] is not None):
            if len(du)<10: du.append((idx,r))
        elif len(thieu)<10:
            thieu.append((idx,r))
        if r['h1'] is not None and len(h1)<10 and (idx<10 or r['lg'] in CUP):
            h1.append(r)
    # Khi hết lịch, giữ trận thiếu để còn số liệu bàn và kiểm mục 15 bằng số mẫu thật.
    R=[r for _,r in sorted(du+thieu[:10-len(du)])]
    return R,h1

def lich(tid,kick,team_name,slug,elo_mode):
    """Mục 23: nghỉ sau trận trước, xoay tua theo cúp, Elo ≥ 1800 hoặc derby."""
    ev=sorted((e for e in E.lich_doi(tid) if _slug(e) in MAU and _hop_le(e)),key=lambda e:e['date'])
    p=next((e for e in reversed(ev) if _xong(e) and e['date']<kick),None)
    n=next((e for e in ev if e['date']>kick),None)
    f=lambda s:dt.datetime.fromisoformat(s.replace('Z','+00:00'))
    k=f(kick); rest=(k-f(p['date'])).total_seconds()/86400 if p else None
    dn=(vn(n['date']).date()-vn(kick).date()).days if n else None
    rot=False; next_txt=None
    if n:
        ns=_slug(n)
        opp=next(c['team'] for c in n['competitions'][0]['competitors'] if str(c['team']['id'])!=str(tid))
        nm=opp['displayName']; next_txt=f"{MAU[ns]} gặp {nm} sau {dn} ngày"
        if dn<=4:
            eo=elo_bxh(slug,opp['id']) if elo_mode=='bxh' and ns==slug else elo_club(nm)
            rot=MAU[ns] in CUP or bool(eo and eo[0]>=1800) or is_derby(team_name,nm)
    return dict(rest=rest,prev=p and MAU[_slug(p)],next=next_txt,
                tired=bool(p and (rest<3 or (MAU[_slug(p)] in CUP and rest<=4.5))),rot=rot)

@lru_cache(maxsize=None)
def elo_bxh(slug,tid):
    """Mục 25: 1500 + 110 × hiệu số bàn/trận theo BXH mùa hiện tại (ESPN standings)."""
    import subprocess
    p=os.path.join(E.D,f'st_{slug}.json')
    if not os.path.exists(p) or __import__('time').time()-os.path.getmtime(p)>3*3600:
        subprocess.run(['curl','-s','-m','40',f'https://site.api.espn.com/apis/v2/sports/soccer/{slug}/standings','-o',p])
    for c in json.load(open(p)).get('children',[]):
        for e in c['standings']['entries']:
            if str(e['team']['id'])==str(tid):
                s={x['name']:x.get('value') for x in e['stats']}
                return 1500+110*s['pointDifferential']/max(1,s['gamesPlayed']),'Elo ước tính (BXH ESPN)'
    return None
def doi_dau(th,ta,kick):
    from rules import h2h as H2H
    ds={}
    for season in range(int(kick[:4]),2015,-1):
        try: events=E.lich_doi_mua(th,season,6*3600 if season==int(kick[:4]) else None)
        except RuntimeError: continue
        for e in events:
            sl=_slug(e); comp=MAU.get(sl,sl)
            if not _xong(e) or e['date']>=kick or not H2H.chinh_thuc(comp): continue
            cs={c['homeAway']:c for c in e['competitions'][0]['competitors']}
            h,a=cs['home'],cs['away']
            if {str(h['team']['id']),str(a['team']['id'])}!={str(th),str(ta)}: continue
            eid=str(e['id']); stn=_status(e).get('name','')
            hg,ag=_so(h),_so(a)
            if hg is None or ag is None: continue
            ds[eid]=dict(date=e['date'][:10],comp=comp,home_id=str(h['team']['id']),away_id=str(a['team']['id']),
                         home=h['team']['displayName'],away=a['team']['displayName'],hg=hg,ag=ag,
                         ket_thuc='Pen' if 'PEN' in stn else ('AET' if 'AET' in stn or 'EXTRA' in stn else 'FT'),
                         fid=eid,slug=sl)
        if len(ds)>=H2H.TOI_DA: break
    out=H2H.loc(ds.values(),kick)
    for q in out:
        try: t=E.thong_ke(E.tran(q['slug'] or 'jpn.1',q['fid'],True))
        except (RuntimeError,ValueError,KeyError,StopIteration): continue
        if None not in t['h1']: q['h1']=tuple(t['h1'])
        if None not in t['goc_ft']: q['cor']=tuple(int(x) for x in t['goc_ft'])
        if t['goc_h1'] is not None: q['cor_h1']=t['goc_h1']
        if None not in t['vang']: q['cards']=int(t['vang'][0]+t['vang'][1]+2*((t['do'][0] or 0)+(t['do'][1] or 0)))
    return out

def doi_dau_j1(hn,an,kick):
    """Mục 31 trên trang trận FotMob khi đường API chính trả lỗi."""
    def ten(nm):
        nm=norm(nm).replace('.', '').removesuffix(' fc')
        nm={'tokyo verdy 1969':'tokyo verdy', 'jef united ichihara-chiba':'jef united chiba'}.get(nm,nm)
        return ''.join(c for c in nm if c.isalnum())
    try:
        fixtures=FM.trang_cong_khai('/leagues/223/matches/j-league')['fixtures']['allMatches']
        matches=[m for m in fixtures if m['status']['utcTime'][:10]==kick[:10]
                 and (ten(m['home']['name']),ten(m['away']['name']))==(ten(hn),ten(an))]
        if len(matches)!=1:
            return None
        m=matches[0]
        d=FM.tran_cong_khai(m['id'],False)
        if (d.get('content') or {}).get('h2h') is not None:
            th,ta=m['home']['id'],m['away']['id']
            return doi_dau_fotmob(d,kick,th,ta,tai_tran=FM.tran_cong_khai),th,ta
    except (RuntimeError,KeyError):
        pass
    return None

def nap_ngay(ma,ngay,chi_tran=None):
    """ngay: 'YYYY-MM-DD' theo GIỜ VIỆT NAM (quét 2 ngày scoreboard ESPN quanh ngày đó)."""
    cf=GIAI[ma]; slug=E.SLUG[ma]; d0=dt.date.fromisoformat(ngay); M={}
    bo_sung=doc_goc_h1_bo_sung() if ma=='J1' else {}
    for dd in (d0-dt.timedelta(days=1),d0):
        for e in E.lich_ngay(ma,dd.strftime('%Y%m%d')):
            if vn(e['date']).strftime('%Y-%m-%d')==ngay and _hop_le(e): M[e['id']]=e
    M=sorted(M.values(),key=lambda e:(e['date'],e['id']))
    out=[]
    for e in M:
        cs=e['competitions'][0]['competitors']; h=next(c for c in cs if c['homeAway']=='home'); a=next(c for c in cs if c['homeAway']=='away')
        th,ta=str(h['team']['id']),str(a['team']['id']); hn,an=h['team']['displayName'],a['team']['displayName']
        if chi_tran and not any(norm(chi_tran) in norm(x) for x in (hn,an)): continue
        kick=e['date']; H,H1=mau10(th,kick,'card' in cf['tt']); A,A1=mau10(ta,kick,'card' in cf['tt'])
        if bo_sung:
            H1=ghep_goc_h1(hn,H,H1,bo_sung)
            A1=ghep_goc_h1(an,A,A1,bo_sung)
        if cf['elo']=='bxh': eh=elo_bxh(slug,th); ea=elo_bxh(slug,ta)
        else: raise SystemExit('DỪNG – nạp ESPN hiện chỉ hỗ trợ giải Elo theo BXH (J1); giải ClubElo cần khớp tên ClubElo')
        h2h_web=doi_dau_j1(hn,an,kick) if ma=='J1' else None
        h2h,h2h_th,h2h_ta=h2h_web if h2h_web is not None else (doi_dau(th,ta,kick),th,ta)
        out.append(dict(giai=ma,mid=str(e['id']),kick=kick,gio=vn(kick).strftime('%H:%M'),ngay=vn(kick).strftime('%d/%m/%Y'),nguon=NGUON,
            hn=hn,an=an,th=th,ta=ta,lab=f"{hn} (Nhà) – {an} (Khách)",H=H,A=A,mau_h1=(H1,A1),elo=(eh,ea),xg=(xgsum(H),xgsum(A)),
            ref=None,lineup=(None,None),lineup_raw=(None,None),cs=dict(fl=[],txt='Lối đá (mục 28): thiếu số liệu – nguồn ESPN không có hồ sơ lối đá',m={}),
            sched=(lich(th,kick,hn,slug,cf['elo']),lich(ta,kick,an,slug,cf['elo'])),derby=is_derby(hn,an),
            h2h=h2h,h2h_th=h2h_th,h2h_ta=h2h_ta,
            h2h_nguon='FotMob (đối đầu H2H, trang trận)' if h2h_web is not None else 'ESPN (đối đầu H2H, ngoại lệ mục 31a)'))
    return out
if __name__=='__main__':
    for r in nap_ngay(sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else None):
        print(r['ngay'],r['gio'],r['lab'],'| mẫu',len(r['H']),len(r['A']),'| góc',sum(q['cor'] is not None for q in r['H']),sum(q['cor'] is not None for q in r['A']),
              '| Elo',[round(x[0]) for x in r['elo'] if x],'| H2H',len(r['h2h']),'| lịch',[(round(s['rest'] or 0,1),s['tired'],s['rot']) for s in r['sched']])
