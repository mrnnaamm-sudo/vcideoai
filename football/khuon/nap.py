"""NẠP DỮ LIỆU CHUNG cho mọi giải, mọi ngày (mục 1, 2, 19–25, 27, 28, 31): FotMob → hồ sơ trận theo khuôn bộ máy chấm.
nap_ngay(ma_giai, 'YYYY-MM-DD') → danh sách trận (giờ VN) với H, A (mẫu mục 1: 15 trận từ 17/12, trước đó 10), Elo, xG, trọng tài, đội hình (mục 27), lối đá (mục 28), lịch (mục 23)."""
import json,os,sys,datetime as dt,re,unicodedata
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from khuon import fotmob as FM, nguon as NG, nap_espn as ES
from khuon import nguon_web as WEB
from khuon.giai import GIAI,ten_mau,CUP_CHAU_LUC,VDQG,MAU_TRAN,mau_tran
from khuon.dinh_danh import doi_key, utc
from corner_style import stats_of,_num,match_row,profile_venue,matchup,flags,summary
import lineup as LU
from rules import diem_xi as DXI
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def vn(t): return utc(t).astimezone(dt.timezone(dt.timedelta(hours=7)))
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
def toks(s): return {w for w in re.split(r'[^a-z0-9]+',norm(s)) if len(w)>=4 and w not in('borussia','club','real','united','city','sport','football')}
ELO_ALL=json.loads(Path(os.environ.get('KHUON_CLUBELO') or Path(ROOT)/'elo/elo_all.json').read_text(encoding='utf-8'))
MAP=json.load(open(os.path.join(ROOT,'elo/map.json')))
from rules.derby import is_derby                                        # noqa: E402
ALIAS=json.load(open(os.path.join(ROOT,'khuon','elo_alias.json'))) if os.path.exists(os.path.join(ROOT,'khuon','elo_alias.json')) else {}
def _w(s): return [w for w in re.split(r'[^a-z0-9]+',norm(s)) if w]
STOP={'fc','afc','cf','sc','ac','club','de','the','sv','vfl','vfb','tsg','fsv','1','04','05','1899','1846','1848','1910'}
def _elo_key(name):
    for k in (ALIAS.get(name),MAP.get(name),name):
        if k and k in ELO_ALL: return k
    nw=set(_w(name.replace('Manchester','Man')))-STOP
    c=[k for k in ELO_ALL if (set(_w(k))-STOP) and (set(_w(k))-STOP)<=nw]
    return c[0] if len(c)==1 else None
def quoc_gia(name):
    """Quốc gia giải của đội theo ClubElo (mục 21: chỉ dùng hệ số giải khi hai đội khác giải)."""
    k=_elo_key(name)
    return ELO_ALL[k][0] if k else None
QG_COEF={'Czech Republic':'Czechia'}
def he_so_giai(hn,an):
    """Mục 21: (hệ số giải nhà, hệ số giải khách) theo bảng A1; cùng giải hoặc ngoài bảng → (None, None)."""
    from model import COEF
    qh,qa=quoc_gia(hn),quoc_gia(an)
    if not qh or not qa or qh==qa: return (None,None)
    ch,ca=COEF.get(QG_COEF.get(qh,qh)),COEF.get(QG_COEF.get(qa,qa))
    return (ch,ca) if ch and ca else (None,None)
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


THE_VANG,THE_DO=('yellow',),('red','yellowred','secondyellow')
THE_NGOAI_SAN=('coach','not_on_pitch')   # mục 12 (Nam 22/12, luật Pinnacle): HLV, ban huấn luyện, dự bị, người đã thay ra
def the_su_kien(md):
    """Mục 12 (luật Pinnacle, Nam 22/12) theo sự kiện thẻ FotMob: ((vàng nhà, vàng khách), (đỏ nhà, đỏ khách)),
    điểm thẻ = vàng + 2×đỏ. Vàng 1; đỏ trực tiếp 2; vàng rồi đỏ trực tiếp 3; 2 vàng → đỏ 3 (vàng đầu 1 + đỏ 2, thẻ vàng
    thứ hai không cộng riêng). KHÔNG tính thẻ người không đang thi đấu (THE_NGOAI_SAN) và thẻ hiệp phụ (phút > 90).
    Không có sự kiện thẻ nào / loại thẻ lạ / không rõ đội → None."""
    ev=((((md.get('content') or {}).get('matchFacts') or {}).get('events') or {}).get('events') or [])
    cards=[e for e in ev if e.get('type')=='Card']
    if not cards:
        return None
    y,r=[0,0],[0,0]
    for e in cards:
        c=str(e.get('card') or '').replace(' ','').lower()
        if c not in THE_VANG+THE_DO or not isinstance(e.get('isHome'),bool):
            return None
        if (e.get('cardDescription') or {}).get('localizedKey') in THE_NGOAI_SAN or (e.get('time') or 0)>90:
            continue
        (r if c in THE_DO else y)[0 if e['isHome'] else 1]+=1
    return tuple(y),tuple(r)


def the_chuan_hoa(md,yc=None,rc=None):
    """Mục 12: vàng/đỏ theo sự kiện FotMob. Có sự kiện thì KHÔNG bù theo thống kê tổng: tổng của FotMob gồm cả thẻ
    HLV/dự bị mà Pinnacle không tính. Không có sự kiện → (yc, rc) thống kê tổng."""
    return the_su_kien(md) or ((tuple(yc),tuple(rc)) if yc and rc else None)


def diem_the(md,yc=None,rc=None):
    """Điểm thẻ trận theo mục 12 (the_chuan_hoa); không có sự kiện → vàng + 2×đỏ của thống kê tổng."""
    v=the_chuan_hoa(md,yc,rc)
    return sum(v[0])+2*sum(v[1]) if v else None


def ty_so_ky(md,phut):
    """Ưu tiên tỷ số theo hiệp, rồi tái dựng từ marker kết thúc hiệp."""
    facts=(md['content'].get('matchFacts') or {})
    events=((facts.get('events') or {}).get('events') or [])
    status=(md.get('header') or {}).get('status',{})
    keys=('halfTimeScore','scoreHT','htScore') if phut==45 else ('regularTimeScore','score90','scoreAfter90')
    for source in (status,facts):
        for key in keys:
            score=source.get(key)
            if isinstance(score,str):
                score=re.split(r'\s*[-–:]\s*',score)
            pair=_pair(score) if isinstance(score,(list,tuple)) else None
            if pair is not None:
                return tuple(map(int,pair))
    marker=next((i for i,e in enumerate(events) if e.get('type') in ('Half','PeriodEnd','EndOfPeriod')
                 and str(e.get('time'))==str(phut)),None)
    if marker is None and phut==90 and any((e.get('time') or 0)>90 and not e.get('overloadTime')
                                        for e in events if isinstance(e.get('time'),int)):
        # Các bàn bù giờ FotMob vẫn mang time=90 và overloadTime riêng.
        events=[e for e in events if isinstance(e.get('time'),int) and e['time']<=90]
        marker=len(events)
    if marker is None:
        return None
    goals=[e for e in events[:marker] if e.get('type')=='Goal']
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


def chi_so_them(d,i,j):
    """Nâng cấp kèo mở rộng (Nam 21/12, bước 1): chỉ số FotMob theo hiệp cho từng đội (i = đội mẫu, j = đối thủ).
    Thiếu số → None (không bao giờ thay bằng 0). Dùng cho BTTS (npxG), H1 (xG/sút trúng/góc H1) và góc đội (tạt, cánh)."""
    c=d['content']; S=stats_of(c); S1=stats_of(c,'FirstHalf')
    out={}
    def cap(key,src,tag):
        v=src.get(key)
        a,b=(_num(v[i]),_num(v[j])) if v and len(v)==2 else (None,None)
        out[tag+'f']=a; out[tag+'a']=b
    for key,tag in (('corners','c1'),('expected_goals','xg1'),('expected_goals_non_penalty','npxg1'),
                    ('ShotsOnTarget','sot1'),('big_chance','bc1'),('touches_opp_box','tb1')):
        cap(key,S1,tag)
    for key,tag in (('expected_goals_non_penalty','npxg'),('expected_goals_set_play','xgsp'),('ShotsOnTarget','sot'),
                    ('big_chance','bc'),('touches_opp_box','tb')):
        cap(key,S,tag)
    cr=S.get('accurate_crosses')
    from corner_style import _att
    out['crf'],out['cra']=((_att(cr[i])[1],_att(cr[j])[1]) if cr else (None,None))   # số quả tạt thử
    z=c.get('attackingZones') or {}
    side=lambda k:((z.get(k) or {}).get('total') or {})
    zi,zj=side('home' if i==0 else 'away'),side('away' if i==0 else 'home')
    out['wide']=(zi['left']+zi['right'])/100 if {'left','right'}<=zi.keys() else None
    out['wide_a']=(zj['left']+zj['right'])/100 if {'left','right'}<=zj.keys() else None
    shots=(c.get('shotmap') or {}).get('shots')
    if shots is None:
        out['penf']=out['pena']=None
    else:
        ids=[str(d['general'][k]['id']) for k in ('homeTeam','awayTeam')]
        pen=lambda t:sum(1 for s in shots if str(s.get('teamId'))==t and s.get('situation')=='Penalty')
        out['penf'],out['pena']=pen(ids[i]),pen(ids[j])
    ev=((c.get('matchFacts') or {}).get('events') or {}).get('events')
    if ev is None:
        out['phut_f']=out['phut_a']=None
    else:
        goals=[e for e in ev if e.get('type')=='Goal' and isinstance(e.get('time'),int)]
        mine=lambda e:bool(e.get('isHome'))==(i==0)
        out['phut_f']=[e['time'] for e in goals if mine(e)]
        out['phut_a']=[e['time'] for e in goals if not mine(e)]
    return out


def ban_ghi(mid,tid,tour_name,*,expected=None):
    """Một trận mẫu từ FotMob, kèm nguồn từng nhóm thống kê."""
    d=FM.tran(mid,True,expected=expected)
    g=d['general']
    if str(tid) not in {str(g[k]['id']) for k in ('homeTeam','awayTeam')}:
        raise ValueError(f'FotMob trận {mid} không có đội {tid}')
    home=str(g['homeTeam']['id'])==str(tid)
    i,j=(0,1) if home else (1,0)
    score=tuple(int(x) for x in d['header']['status']['scoreStr'].split(' - '))
    stat,src=thong_ke_mau(d,tour_name)
    cor=stat['cf_ca']; c1=stat['h1']; yc=stat['yellow_cards']; rc=stat['red_cards']; xg=stat['xg']
    yc0,rc0=yc,rc
    if yc and rc and the_su_kien(d):   # mục 12: cột vàng/đỏ theo sự kiện để vàng + 2×đỏ = thẻ quy đổi
        yc,rc=the_chuan_hoa(d,yc,rc)
    if c1 is not None and cor and c1>sum(cor):
        c1=None
        src['h1']='góc H1 thiếu – mâu thuẫn với tổng góc FT'
    try:
        ht=ty_so_ky(d,45)
    except (KeyError,TypeError,ValueError):
        ht=None
    if ht and (ht[0]>score[0] or ht[1]>score[1]):
        ht=None
    return dict(mid=str(mid),lg=tour_name,acl=tour_name.startswith('ACL'),
        identity=[g['homeTeam']['id'],g['awayTeam']['id'],d['header']['status']['utcTime']],
        date=vn(d['header']['status']['utcTime']).strftime('%d/%m/%Y'),
        opp=g['awayTeam' if home else 'homeTeam']['name'],home=home,gf=score[i],ga=score[j],
        cf=cor[i] if cor else None,ca=cor[j] if cor else None,cor=sum(cor) if cor else None,
        h1=c1,yc=(yc[i],yc[j]) if yc else None,rc=(rc[i],rc[j]) if rc else None,
        g1f=ht[i] if ht else None,g1a=ht[j] if ht else None,   # mục 39: tỷ số H1 (kèo chấp / Tài Xỉu bàn H1)
        cards=diem_the(d,yc0,rc0) if yc0 and rc0 else None,
        xgf=xg[i] if xg else None,xga=xg[j] if xg else None,
        fouls=(_pair(stats_of(d['content']).get('fouls')) or (None,None))[i],
        nguon=d['_fotmob']['source'],nguon_ft=src['cf_ca'],nguon_h1=src['h1'],nguon_so_lieu=src,
        **chi_so_them(d,i,j))


def ban_ghi_espn(f,tid,tour,es):
    kick=f['status']['utcTime']
    identity=[f['home']['id'],f['away']['id'],kick]
    i=0 if str(identity[0])==str(tid) else 1
    j=1-i
    stats={k:_pair(es[k]) for k in ('goc_ft','vang','do','ft')}
    cor,yc,rc,ft=(stats[k] for k in ('goc_ft','vang','do','ft'))
    if ft is None:
        raise ValueError('ESPN thiếu tỷ số FT')
    source=f"ESPN: {es['url']}"
    ht=_pair(es.get('h1')) if es.get('h1') is not None else None
    return dict(mid=str(f['id']),lg=tour,acl=tour.startswith('ACL'),identity=identity,
        date=vn(kick).strftime('%d/%m/%Y'),opp=f['opponent']['name'],home=i==0,gf=int(ft[i]),ga=int(ft[j]),
        cf=cor[i] if cor else None,ca=cor[j] if cor else None,cor=sum(cor) if cor else None,
        h1=es['goc_h1'],yc=(yc[i],yc[j]) if yc else None,rc=(rc[i],rc[j]) if rc else None,
        g1f=ht[i] if ht else None,g1a=ht[j] if ht else None,   # mục 39
        cards=sum(yc)+2*sum(rc) if yc and rc else None,xgf=None,xga=None,fouls=es['pham_loi'][i],
        nguon=source,nguon_ft=source if cor else 'thiếu góc FT',nguon_h1=source if es['goc_h1'] is not None else 'thiếu góc H1',
        nguon_so_lieu={k:source if value is not None else f'{label} thiếu – {source}' for k,label,value in (
            ('cf_ca','góc FT',cor),('h1','góc H1',es['goc_h1']),('yellow_cards','vàng',yc),('red_cards','đỏ',rc),
            ('xg','xG',None))},espn=es)


def bo_mau(base,older,key,n=MAU_TRAN):
    """Bù trận thiếu bằng trận cúp khác có số, giữ tối đa n trận (mục 1: 15 từ 17/12, trước đó 10)."""
    available=iter(q for q in older if q.get(key) is not None)
    filled=[q if q.get(key) is not None else next(available,q) for q in base]
    for candidate in available:
        if len(filled)>=n:
            break
        filled.append(candidate)
    return filled


def giai_quoc_noi(team):
    """Primary league hiện hành của đội, loại giải không cùng quốc gia/hạng dưới."""
    details=team.get('details') or {}   # FM.doi lỗi → đội rỗng, không làm sập cả lượt
    lid=details.get('primaryLeagueId')
    if lid in VDQG:
        return {lid:VDQG[lid]}
    if not lid:
        return {}
    league=FM.giai(lid)
    info=league['details']
    if not details.get('country') or info.get('country')!=details['country']:
        return {}
    groups=[g.get('data',{}) for g in league.get('table') or []]
    promotion=any('promotion' in tag.get('tKey','').lower()
                  for group in groups for tag in group.get('legend') or [])
    level=info.get('tier') or info.get('level')
    name=info.get('name') or details.get('primaryLeagueName') or ''
    if (level is not None and str(level)!='1') or promotion or not name:
        return {}
    # Bảng đấu quốc nội có mã quốc gia và đội hiện diện. Giải cúp không có vết này.
    if not any(group.get('ccode')==details['country'] and any(
            str(r.get('id'))==str(details['id']) for r in group.get('table',{}).get('all',[]))
               for group in groups):
        return {}
    return {lid:'VĐQG FotMob: '+name}


def mau10(tid,kick,*,can_the=False,team=None,vdqg=None,chau_a=None,espn_fixtures=None):
    """Mẫu FT N trận (mục 1: 15 từ 17/12, trước đó 10) và mẫu riêng H1; chỉ lùi vào cúp châu lục có số thật."""
    N=mau_tran(vn(kick).date())
    team=FM.doi(tid) if team is None else team
    vdqg=giai_quoc_noi(team) if vdqg is None else vdqg
    eligible=lambda f:f.get('ma_ten_mau') or ten_mau(f['tournament'],vdqg,chau_a=chau_a)
    fx=team['fixtures']['allFixtures']['fixtures']
    fin=[f for f in fx if f['status'].get('finished') and not f['status'].get('cancelled')
         and utc(f['status']['utcTime'])<utc(kick) and eligible(f)]
    fin=sorted({f['id']:f for f in fin}.values(),key=lambda f:f['status']['utcTime'],reverse=True)
    def read(f):
        try:
            pair=tuple((f.get(k) or {}).get('id') for k in ('home','away'))
            identity=(*pair,f['status']['utcTime']) if all(pair) else None
            try:
                if f.get('espn'):
                    raise RuntimeError('Trận bổ sung từ lịch ESPN')
                r=ban_ghi(f['id'],tid,eligible(f),expected=identity)
            except (RuntimeError,KeyError,ValueError,TypeError):
                if not identity or not all((f.get(k) or {}).get('name') for k in ('home','away')):
                    raise
                es=ES.tran_mau(eligible(f),f['home']['name'],f['away']['name'],identity[2])
                if not es:
                    raise
                r=ban_ghi_espn(f,tid,eligible(f),es)
            r['_ft_ok']=1 if r['cor'] is not None and (not can_the or r['cards'] is not None) else None
            return r
        except (RuntimeError,KeyError,ValueError,TypeError) as exc:
            print(f"⚠ Mẫu đội {tid}, trận {f['id']}: {exc}",file=sys.stderr)
            return None
    with ThreadPoolExecutor(max_workers=8) as pool:
        base=[r for r in pool.map(read,fin[:N]) if r]
        if len(base)<N and espn_fixtures:
            try:
                alternatives=espn_fixtures() or []
            except (RuntimeError,KeyError,ValueError,TypeError):
                alternatives=[]
            existing={utc(q['identity'][2]) for q in base}
            extras=[f for f in alternatives if f['status'].get('finished')
                    and utc(f['status']['utcTime'])<utc(kick) and utc(f['status']['utcTime']) not in existing]
            extras.sort(key=lambda f:utc(f['status']['utcTime']),reverse=True)
            base=sorted(base+[r for r in pool.map(read,extras[:N]) if r],
                        key=lambda q:utc(q['identity'][2]),reverse=True)[:N]
        older=[]
        if len(base)<N or any(r['h1'] is None or r['_ft_ok'] is None for r in base):
            cups=[f for f in fin[N:] if eligible(f) in CUP_CHAU_LUC]
            older=[dict(r,bu_so_lieu=True) for r in pool.map(read,cups) if r]
    R=bo_mau(base,older,'_ft_ok',N)
    H1=bo_mau(base,older,'h1',N)
    for sample in (R,H1):
        sample.sort(key=lambda q:dt.datetime.strptime(q['date'],'%d/%m/%Y'),reverse=True)
    return R,[FM.duong_dan_tran(q['mid']) for q in R],fx,H1

def lich(fx,kick,team_name,elo_of,vdqg=None,chau_a=None):
    """Mục 23 (y hệt bộ chạy 28/11): mệt / nguy cơ xoay tua (trận kế tiếp ≤ 4 ngày là C1/EL/ACL, gặp đội Elo ≥ 1800 hoặc derby)."""
    eligible=lambda f:f.get('ma_ten_mau') or ten_mau(f['tournament'],vdqg,chau_a=chau_a)
    fx=sorted((x for x in fx if eligible(x) and not any(x['status'].get(k) for k in ('cancelled','postponed'))),
              key=lambda x:utc(x['status']['utcTime']))
    prev=[x for x in fx if x['status'].get('finished') and utc(x['status']['utcTime'])<utc(kick)]
    nxt=[x for x in fx if utc(x['status']['utcTime'])>utc(kick)]
    p=prev[-1] if prev else None; n=nxt[0] if nxt else None
    k=dt.datetime.fromisoformat(kick.replace('Z','+00:00')); f=lambda x:dt.datetime.fromisoformat(x['status']['utcTime'].replace('Z','+00:00'))
    rest=(k-f(p)).total_seconds()/86400 if p else None; dn=(vn(n['status']['utcTime']).date()-vn(kick).date()).days if n else None
    cup=lambda x:eligible(x) in CUP_CHAU_LUC
    eo=(elo_of(n) or (0,))[0] if n else 0
    rot=bool(n and dn<=4 and (cup(n) or eo>=1800 or is_derby(team_name,n['opponent']['name'])))
    return dict(rest=rest,prev=p and p['tournament']['name'],next=n and f"{n['tournament']['name']} gặp {n['opponent']['name']} ngày {vn(n['status']['utcTime']):%d/%m} (sau {dn} ngày)",
                next_utc=n and n['status']['utcTime'],tired=bool(p and (rest<3 or (cup(p) and rest<=4.5))),rot=rot)
def trong_tai(md):
    """Mục 4/5: trọng tài và vàng TB/trận so với TB giải (FotMob)."""
    try: R=md['content']['matchFacts']['infoBox']['Referee']
    except Exception: return None
    if not isinstance(R,dict): return None   # FotMob để Referee = null khi chưa công bố (J1 12/12)
    st={s['type']:s for s in (R.get('stats') or []) if isinstance(s,dict)}
    y=st.get('yellowCards'); m=st.get('matches')
    rd=st.get('redCards') or {}; fouls=st.get('fouls') or {}
    if not R.get('text'): return None
    y=y or {}
    return dict(name=R.get('text'),ryc=y.get('value'),ravg=y.get('average'),rm=(m or {}).get('value') or 0,
                red=rd.get('value'),fouls=fouls.get('value'))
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

def dong_luc(lg,tid,tin,team=None,vdqg=None,*,suy_bxh=False):
    """Ghi vị trí và mục tiêu có căn cứ, không suy cờ hết động lực từ BXH."""
    tables=list(lg.get('table') or [])
    if team and vdqg:
        tables.extend(g for g in team.get('table') or [] if g.get('data',{}).get('leagueId') in vdqg)
    result=dict(rank=None,goal=None,goal_source=None,goal_confirmed=False,
                goal_reason='nguồn chưa có mục tiêu hoặc bảng xếp hạng phù hợp')
    for group in tables:
        data=group.get('data',{})
        rows=data.get('table',{}).get('all',[])
        rank=hang({'table':[group]},tid)
        if rank is None:
            continue
        lid=data.get('leagueId')
        url='https://www.fotmob.com'+data.get('pageUrl',f'/leagues/{lid}/table/x')
        result.update(rank=f"{rank} ({data.get('leagueName') or 'FotMob'})",rank_source=url)
        row=next(r for r in rows if str(r.get('id'))==str(tid))
        if row.get('pts') is None or not rows or rows[0].get('pts') is None:
            continue
        zones=[(tag,tag.get('indices') or []) for tag in data.get('legend') or []]
        drop=[i for tag,idx in zones if 'relegat' in tag.get('tKey','').lower() for i in idx if i<len(rows)]
        qual=[i for tag,idx in zones if any(k in tag.get('tKey','').lower()
              for k in ('championsleague','europaleague','afc','playoff','qualification')) for i in idx if i<len(rows)]
        details=[f"kém đầu bảng {rows[0]['pts']-row['pts']} điểm"]
        for indices,label in ((qual,'mốc suất đi tiếp/châu lục'),(drop,'mốc xuống hạng')):
            if indices and (border:=rows[min(drop) if indices is drop else max(qual)].get('pts')) is not None:
                details.append(f"{row['pts']-border:+d} điểm so với {label}")
        if suy_bxh:
            played=row.get('played')
            own=sum(str(tid) in {str((f.get(k) or {}).get('id')) for k in ('home','away')}
                    for f in lg.get('fixtures',{}).get('allMatches',[]))
            remaining=f", còn {own-played} trận theo lịch mùa" if played is not None and own>played else ''
            if qual or drop:
                if row['pts']==rows[0]['pts']:
                    target='giữ vị trí dẫn đầu và cạnh tranh chức vô địch'
                elif drop and row['pts']-rows[min(drop)]['pts']<=6:
                    target='cạnh tranh trụ hạng'
                elif qual and rows[max(qual)]['pts']-row['pts']<=6:
                    target='cạnh tranh/giữ suất châu lục hoặc đi tiếp'
                else:
                    target='cải thiện vị trí trên BXH'
                result.update(goal=f"{target} (suy từ BXH: {', '.join(details)}{remaining})",
                              goal_source=url,goal_basis='BXH',goal_confirmed=False,goal_reason=None)
                break
        result.update(goal='bối cảnh cạnh tranh theo BXH: '+', '.join(details)
                           +' (mục tiêu do đội công bố: chưa xác nhận)',
                      goal_source=url,goal_reason='chưa có tuyên bố mục tiêu của đội')
        break
    if tin.get('goal') and tin.get('sources'):
        result.update(goal=tin['goal'],goal_source='; '.join(tin['sources']),goal_confirmed=True,goal_basis='tin',goal_reason=None)
    return result


def luc_luong(md,tid,bo_sung=None):
    lu=(md.get('content') or {}).get('lineup') or {}
    team=next((lu.get(k) for k in ('homeTeam','awayTeam') if str((lu.get(k) or {}).get('id'))==str(tid)),None) or {}
    verified=bo_sung or {}
    facts={}
    fotmob=md.get('_fotmob') or {}
    source=fotmob.get('url') or 'FotMob'
    unavailable=team.get('unavailable')
    fm_covers_absences=isinstance(unavailable,list)
    extra_sources=verified.get('sources') or []
    pred_source=verified.get('pred_source') or '; '.join(extra_sources)
    def person(name):
        return doi_key(name.split(' (',1)[0])
    starters=team.get('starters') or []
    kind=lu.get('lineupType')

    def add(name,reason,state,refs,*,detail=None,eta=None,updated=None,checked=None):
        label,_,suffix=name.partition(' (')
        record=facts.setdefault(person(name),dict(name=label,evidence=[]))
        if suffix:  # giữ tên gốc có bí danh trong ngoặc để lineup.bien_the ghép đúng cầu thủ (Kyoto 19/12)
            record.setdefault('ten_goc',[]).append(name)
        record['evidence'].append(dict(reason=reason,state=state,sources=refs,detail=detail or suffix.removesuffix(')'),
                                       expected_return=eta,updated_utc=updated,checked_utc=checked))

    for p in (unavailable if fm_covers_absences else []):
        u=p.get('unavailability') or {}
        text=' '.join(str(u.get(k) or '') for k in ('type','expectedReturn')).lower()
        reason=('doubt' if any(k in text for k in ('doubt','questionable','few days','back in training','risk of suspension')) else
                'injury' if 'inj' in text else 'suspension' if 'susp' in text else 'doubt')
        add(p['name'],reason,'unknown' if reason=='doubt' else 'out',[source],
            detail=u.get('injuryName') or u.get('reason'),eta=u.get('expectedReturn'),
            updated=u.get('updatedAt'),checked=fotmob.get('checked_utc'))
    if extra_sources:
        for reason in ('injury','suspension','doubt','available'):
            for name in verified.get(reason) or []:
                add(name,reason,{'available':'in','doubt':'unknown'}.get(reason,'out'),extra_sources,
                    checked=verified.get('checked_utc'))
    for p in verified.get('players') or []:
        if p.get('reason')=='risk':
            continue
        if p.get('status') in ('out','in','unknown') and p.get('name') and p.get('source'):
            add(p['name'],p.get('reason','doubt'),p['status'],[p['source']],detail=p.get('detail'),
                eta=p.get('expected_return'),updated=p.get('updated_utc'),checked=p.get('checked_utc') or verified.get('checked_utc'))
    if kind=='standard':
        for p in starters:
            add(p['name'],'XI chính thức','in',[source])
    official=verified.get('official')
    if official:
        for name in official['players']:
            add(name,'XI chính thức','in',[official['source']])

    by_status={'out':[],'in':[],'unknown':[]}
    for record in facts.values():
        states={e['state'] for e in record['evidence']}
        starts_officially=any(e['reason']=='XI chính thức' for e in record['evidence'])
        state='in' if starts_officially else 'unknown' if len(states)>1 else states.pop()
        by_status[state].append(record)
    def show_person(record,records):
        facts=[]
        for e in records:
            facts.extend(x for x in (e['detail'],e['expected_return'],
                'cập nhật '+str(e['updated_utc']) if e['updated_utc'] else None) if x)
        return record['name']+(f" ({'; '.join(dict.fromkeys(facts))})" if facts else '')

    parts=[]
    complete=True
    for reason,label in (('injury','chấn thương'),('suspension','treo giò'),('doubt','nghi ngờ')):
        people=[show_person(r,relevant) for r in by_status['out']+by_status['unknown']
                if (relevant:=[e for e in r['evidence'] if e['reason']==reason])]
        attested=(reason in (verified.get('checked_categories') or []) and bool(extra_sources)
                  or reason=='suspension' and bool(verified.get('verified_bans')))
        if reason=='suspension' and verified.get('suspension')==[] and extra_sources:
            attested=True
        if people:
            parts.append(f"{label}: {', '.join(people)}")
        elif fm_covers_absences:
            parts.append(f'{label}: FotMob không ghi nhận trường hợp')
        elif attested:
            parts.append(f'{label}: nguồn bổ sung xác nhận không có trường hợp')
        else:
            parts.append(f'{label}: thiếu dữ liệu – nguồn chưa xác nhận đủ danh sách')
            complete=False
    for state,label in (('out','xác nhận vắng'),('in','xác nhận không vắng'),('unknown','chưa xác nhận')):
        if by_status[state]:
            parts.append(f"{label}: "+', '.join(r['name'] for r in by_status[state]))
    risk=[f"{p['name']} ({p['detail']})" for p in verified.get('players',[]) if p.get('reason')=='risk']
    if risk:
        parts.append('nguy cơ treo giò vòng sau: '+', '.join(risk))
    xi=None
    if official and kind!='standard':
        xi=dict(kind='standard',**official)
        parts.append('đội hình chính thức: '+', '.join(xi['players']))
    elif len(starters)==11 and kind in ('standard','predicted'):
        xi=dict(kind=kind,players=[p['name'] for p in starters],source=source)
        parts.append(('đội hình chính thức' if kind=='standard' else 'đội hình dự kiến')+
                     f" {team.get('formation') or ''}: "+', '.join(xi['players']))
    elif verified.get('pred') and pred_source:
        xi=dict(kind='predicted',players=pred_names(verified),source=pred_source)
        parts.append('đội hình dự kiến từ nguồn báo chí, chưa chính thức: '+verified['pred'])
    else:
        parts.append('thiếu dữ liệu – chưa có đội hình dự kiến/chính thức'+
                     (' (FotMob chỉ nêu XI trận trước)' if kind=='lastStarting11' else ''))
    return dict(du_luc_luong=complete,du=complete and xi is not None,
                txt=' • '.join(parts),players=by_status,xi=xi,so_do=team.get('formation') if xi else None,
                nhom_thieu=[label for label in ('chấn thương','treo giò','nghi ngờ')
                            if f'{label}: thiếu dữ liệu' in ' • '.join(parts)])


def pred_names(tin):
    return [name.strip() for name in tin.get('pred','').split('•')[-1].split(',') if name.strip()]


def doi_hinh(files,tid,next_path,min_mau=10,*,extra=None,rotation=0.0,personnel=None,du_tin=True):
    """Mục 27: đội hình giả định + FotMob dự kiến/chính thức (lineup.team_report)."""
    r=LU.team_report(files,str(tid),next_path,rotation=rotation,extra=extra,
                     personnel=personnel)
    if not r or r['n']<min_mau or len(r['mine'])!=11: return None,None
    try:   # ĐIỂM ĐỘI HÌNH (ĐANG THỬ, Nam 25/12): chỉ ghi thêm số, lỗi ở đây không được làm hỏng lượt chạy
        r['diem_xi']=DXI.cham(files,str(tid),next_path,r,du_tin)
    except Exception as exc:
        print(f'⚠ Điểm đội hình (ĐANG THỬ) đội {tid}: {exc!r}',file=sys.stderr)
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
    """Mục 28: hồ sơ lối đá & chuyển đổi ra góc từ mẫu mục 1 (15 trận từ 17/12, trước đó 10)."""
    RH=[x for x in (match_row(p,str(th)) for p in files_h) if x]; RA=[x for x in (match_row(p,str(ta)) for p in files_a) if x]
    if not RH or not RA: return dict(fl=[],txt='Lối đá (mục 28): thiếu dữ liệu – trang trận mẫu không có thống kê góc',m={})
    PH,PA=profile_venue(RH,True),profile_venue(RA,False); m=matchup(PH,PA)
    txt=summary(hn,an,PH,PA,m)
    F=flags(PH,PA,m,hn,an) if m else []
    if m is None or min(len(RH),len(RA))<min_mau or (min_mau>1 and any(P[k] is None for P in (PH,PA) for k in ('xf','xa','tbf','tba','poss','wide','head'))):
        return dict(fl=[],txt=f'Lối đá (mục 28): thiếu dữ liệu – chỉ dùng để tham khảo ({len(RH)}/{len(files_h)} và {len(RA)}/{len(files_a)} trận có góc và thiếu hồ sơ chi tiết) • '+txt,m={})
    return dict(fl=F,txt=txt,m=m)
def doi_dau(md,kick,th,ta,chi_tiet=True,*,tai_tran=None,giai=None):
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
            fid=str(m['id']) if m.get('id') else FM.match_id(m.get('matchUrl') or m.get('pageUrl'))))
    ids={str(th),str(ta)}
    ds=[q for q in ds if {q['home_id'],q['away_id']}==ids]
    seen=set()
    unique=[]
    for q in ds:
        key=q['fid'] or (q['home_id'],q['away_id'],q['kick'])
        if key not in seen:
            unique.append(q)
            seen.add(key)
    ds=H2H.loc(unique,kick)

    def detail(q):
        if q.get('cu'):
            return
        if not q['fid']:
            q['thieu_chi_tiet']='FotMob không có ID trận trong danh sách H2H'
            return
        try:
            identity=q['home_id'],q['away_id'],q['kick']
            d=tai_tran(q['fid'],True) if tai_tran else FM.tran(q['fid'],True,expected=identity)
            q['nguon']=d.get('_fotmob')
            c=d['content']; S1=stats_of(c,'FirstHalf')
            q['h1']=ty_so_ky(d,45)
            if q['ket_thuc'] in ('AET','Pen'):
                q['score90']=ty_so_ky(d,90)
                if q['score90'] is None:
                    q['thieu_90']='FotMob không có tỷ số 90 phút hoặc mốc kết thúc hiệp hai'
                    if q['ket_thuc']=='Pen' and q['hg']==q['ag']:
                        q['score90']=q['hg'],q['ag']
                        q.pop('thieu_90')
                S2=stats_of(c,'SecondHalf')
                def pair90(key):
                    p1,p2=_pair(S1.get(key)),_pair(S2.get(key))
                    return tuple(a+b for a,b in zip(p1,p2)) if p1 and p2 else None
                cor,y,r=(pair90(k) for k in ('corners','yellow_cards','red_cards'))
                the=diem_the(d,y,r) if y and r else None   # mục 12: chỉ thẻ trong 90 phút
            else:
                S=stats_of(c)
                cor,y,r=_pair(S.get('corners')),_pair(S.get('yellow_cards')),_red(d,S)
                the=diem_the(d,y,r) if y and r else None
            c1=_pair(S1.get('corners'))
            q.update(cor=cor,cor_h1=sum(c1) if c1 else None,cards=the)
            q['thieu_thong_ke']={k:'FotMob chưa có số trong thời gian chính thức'
                                for k in ('h1','cor','cor_h1','cards') if q[k] is None}
        except (RuntimeError,KeyError,ValueError,TypeError) as exc:
            q['thieu_chi_tiet']=str(exc)
        if giai and q['ket_thuc']=='FT' and any(q.get(k) is None for k in ('cor','cor_h1','cards')):
            tournament=q.get('comp') or ''
            domestic={'J. League':'J1 League','Premier League':'English Premier League',
                      'LaLiga':'Spanish LALIGA','Bundesliga':'German Bundesliga',
                      'Serie A':'Italian Serie A','Liga Portugal':'Portuguese Primeira Liga',
                      'Eredivisie':'Dutch Eredivisie'}
            eligible=domestic.get(tournament) or (tournament if tournament in ES.GIAI_ESPN else None)
            if eligible:
                try:
                    es=ES.tran_mau(eligible,q['home'],q['away'],q['kick'])
                except (RuntimeError,KeyError,ValueError,TypeError):
                    es=None
                if es and tuple(es['ft'])==(q['hg'],q['ag']):
                    y,r=_pair(es['vang']),_pair(es['do'])
                    stat={'cor':_pair(es['goc_ft']),'cor_h1':es['goc_h1'],
                          'cards':sum(y)+2*sum(r) if y and r else None}
                    for field,value in stat.items():
                        if q.get(field) is None and value is not None:
                            q[field]=value
                            q.setdefault('nguon_bo_sung',{})[field]=es['url']
                            q.get('thieu_thong_ke',{}).pop(field,None)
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


def anti_luc_luong(ngay):
    from khuon.anti import duong_luc_luong
    return duong_luc_luong(ngay)


@lru_cache(maxsize=4)
def nguon_bo_sung(path=None):
    p=Path(path) if path else Path(ROOT)/'results'/'nguon_bo_sung_J1_04-06.json'
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() or path else {}


def _extra(source,name):
    key=lambda x: doi_key(x.removesuffix(' 1969').replace('Ichihara',''))
    return next((r for n,r in source.items() if key(n)==key(name)),{})

def muc_bxh_espn(giai, name):
    data,url=ES.bxh(giai)
    for group in data.get('children',[]):
        rows=group.get('standings',{}).get('entries',[])
        pairs=[(row,{q['name']:q['value'] for q in row['stats'] if q['name'] in ('rank','points','gamesPlayed')}) for row in rows]
        selected=next((p for row,p in pairs if doi_key(row['team']['displayName'])==doi_key(name)),None)
        if not selected or 'points' not in selected or 'rank' not in selected:
            continue
        first=max(p['points'] for _,p in pairs)
        gap=int(first-selected['points'])
        played=int(selected['gamesPlayed'])
        goal='giữ vị trí dẫn đầu' if gap==0 else 'cải thiện vị trí và thu hẹp cách biệt'
        return dict(rank=f"#{int(selected['rank'])} ({int(selected['points'])} điểm)",
                    rank_source=url,goal=f'{goal} (suy từ BXH ESPN: kém đầu bảng {gap} điểm, đã đá {played} trận)',
                    goal_source=url,goal_basis='BXH',goal_confirmed=False,goal_reason=None)
    return None


def _sample_trace(field,samples,key,minimum,from_espn):
    counts=[sum(q.get(key) is not None for q in side) for side in samples]
    used=any(q.get(key) is not None and from_espn(q) for side in samples for q in side)
    use=NG.ESPN if used else NG.FM
    allowed=NG.chain(field)
    checked=allowed if used or min(counts)<minimum else allowed[:1]
    trace=NG.report(checked,source=use if min(counts)>=minimum else None)
    trace['so_mau']=counts
    return trace


def muc_mau(H,A,HH,AH):
    return {
        'form':_sample_trace('form',(H,A),'gf',8,lambda q:q.get('espn')),
        'corners':_sample_trace('corners',(H,A),'cor',8,lambda q:'espn.com' in q['nguon_ft']),
        'corners_h1':_sample_trace('corners_h1',(HH,AH),'h1',8,lambda q:'espn.com' in q['nguon_h1']),
        'cards':_sample_trace('cards',(H,A),'cards',8,lambda q:any('espn.com' in
                       q['nguon_so_lieu'][k] for k in ('yellow_cards','red_cards'))),
        'xg':_sample_trace('xg',(H,A),'xgf',6,lambda q:False),
    }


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
        @lru_cache(maxsize=1)
        def espn_match():
            return ES.tim_tran(cf['mau'],hn,an,kick)

        nxt=FM.duong_dan_tran(m['id'])
        try:
            md=FM.tran(m['id'],False,max_age=0 if refresh else 1800,expected=(th,ta,kick))
        except RuntimeError as failure:
            doc,url=espn_match()
            if not doc:
                raise RuntimeError(f'{hn} – {an}: nguồn chi tiết trận đều thiếu • {failure}') from failure
            nxt=None
            md=dict(general=dict(matchId=m['id'],homeTeam=m['home'],awayTeam=m['away']),
                    header={'status':m['status']},content={},
                    _fotmob=dict(source='ESPN',url=url,api='lỗi FotMob API và trang công khai',
                                 checked_utc=NG.now(),public_url=f'{FM.BASE}/match/{m["id"]}',
                                 identity=[th,ta,kick]))
        def team_fm(tid):
            try:
                return FM.doi(tid)
            except RuntimeError:
                return {'fixtures':{'allFixtures':{'fixtures':[]}}}

        with ThreadPoolExecutor(max_workers=2) as pool:
            jobs=[pool.submit(team_fm,tid) for tid in (th,ta)]
            teams=[job.result() for job in jobs]
            domestic=[giai_quoc_noi(team) for team in teams]
            home,away=[pool.submit(mau10,tid,kick,can_the='card' in cf['tt'],team=team,
                                   vdqg=vdqg,chau_a=ma=='J1',
                                   espn_fixtures=lambda name=name,tid=tid:ES.lich_doi(espn_match()[0],name,tid))
                       for tid,team,vdqg,name in zip((th,ta),teams,domestic,(hn,an))]
            H,fh,fxh,HH=home.result()
            A,fa,fxa,AH=away.result()
        evidence=nguon_bo_sung(os.environ.get('KHUON_LUC_LUONG') or anti_luc_luong(ngay))   # mục 33(d): bản tin gói Anti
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
        from rules import h2h as H2H

        def fetch_h2h():
            doc,url=espn_match()
            data=ES.h2h(doc,kick,{doi_key(hn):th,doi_key(an):ta})
            for q in data:
                q['nguon']=url
            return data or None

        eh_tin,ea_tin=(dict(x,checked_utc=evidence.get('kiem_luc_utc')) for x in (eh_tin,ea_tin))
        pending=NG.truoc_gio(kick)
        checked_at=dt.datetime.now(dt.timezone.utc)
        @lru_cache(maxsize=1)
        def jl_url():
            return WEB.jleague_url(hn,an,kick) if ma=='J1' else None

        def jl_read(suffix, parser):
            url=jl_url()
            if url:
                soup,observed=WEB.page(url+suffix)
                value=parser(soup,hn,an,kick)
                if value:
                    return value,url+suffix,observed
            return None

        @lru_cache(maxsize=1)
        def jl_xi():
            return WEB.read(lambda:jl_read('',WEB.jleague_xi))

        @lru_cache(maxsize=1)
        def sports_news():
            fixture=WEB.sports_fixture(ma,hn,an,kick)
            article=WEB.sports_news(fixture,hn,an,kick,checked_at)
            return (fixture,article) if article else None

        tins=[eh_tin,ea_tin]
        ids=(th,ta)
        def personnel():
            return tuple(luc_luong(md,tid,tin) for tid,tin in zip(ids,tins))

        def add_squad(source):
            if ma!='J1':
                return None
            if source==NG.JLEAGUE:
                result=WEB.jleague_discipline((hn,an),kick,checked_at)
                if not result:
                    return None
                teams,url,updated=result
            else:
                teams=WEB.transfer_j1((hn,an),kick)
                if not teams:
                    return None
                url,updated=WEB.TRANSFER_J1,None
            for tin,players in zip(tins,teams):
                tin['players']=[*tin.get('players',[]),*players]
                if source==NG.JLEAGUE:
                    tin['verified_bans']=url
            supplement=dict(nguon=source,url=url)
            if updated:
                supplement['thoi_diem_nguon']=updated
            else:
                supplement['kiem_luc_utc']=next(p['checked_utc'] for side in teams for p in side)
            supplements.append(supplement)
            return complete(personnel())

        def complete(data):
            return data if all(q['du_luc_luong'] for q in data) else None

        supplements=[]
        fm_ll=(luc_luong(md,th),luc_luong(md,ta))
        fm_xi=tuple(x['xi'] for x in fm_ll)
        official,xi_trace=NG.resolve('xi',{
            NG.FM:lambda:tuple(x['players'] for x in fm_xi)
                     if all(x and x['kind']=='standard' for x in fm_xi) else None,
            NG.ESPN:lambda:ES.xi(espn_match()[0],hn,an),
            NG.JLEAGUE:lambda:jl_xi()[0] if jl_xi() else None,
            # mục 33(d) (19/12 Kyoto – Okayama): XI chính thức 11+11 trong gói Anti t20 khi FotMob chỉ có XI trận trước
            NG.ANTI:lambda:tuple(t['official']['players'] for t in tins)
                     if all(len((t.get('official') or {}).get('players') or [])==11 for t in tins) else None},
            pending=pending,league=ma)
        fields=muc_mau(H,A,HH,AH)
        fields['xi']=xi_trace
        if xi_trace['nguon']==NG.ESPN:
            xi_trace['url']=espn_match()[1]
        elif xi_trace['nguon']==NG.FM:
            xi_trace['url']=md['_fotmob']['url']
        elif xi_trace['nguon']==NG.JLEAGUE:
            xi_trace.update(url=jl_xi()[1],thoi_diem_nguon=jl_xi()[2].isoformat() if jl_xi()[2] else None)
        elif xi_trace['nguon']==NG.ANTI:
            xi_trace['url']=tins[0]['official'].get('source') or NG.ANTI
        _,fields['squad']=NG.resolve('squad',{
            NG.FM:lambda:complete(fm_ll),
            NG.SNAP:lambda:complete(personnel()),
            NG.JLEAGUE:lambda:add_squad(NG.JLEAGUE),
            NG.TRANSFER:lambda:add_squad(NG.TRANSFER)},league=ma)
        if supplements:
            fields['squad']['bo_sung']=supplements
        if fields['squad']['nguon']==NG.FM:
            fields['squad'].update(thoi_diem_nguon=md['_fotmob']['checked_utc'],url=md['_fotmob']['url'])
        elif fields['squad']['nguon']==NG.SNAP:
            fields['squad'].update(thoi_diem_nguon=evidence.get('kiem_luc_utc'),
                url=list(dict.fromkeys(src for tin in (eh_tin,ea_tin) for src in tin.get('sources',[]))))
        def pred_fm():
            return tuple(x['players'] for x in fm_xi) if all(x and len(x['players'])==11 for x in fm_xi) else None
        def pred_news():
            pair=tuple(x['xi'] for x in personnel())
            return tuple(x['players'] for x in pair) if all(x and len(set(x['players']))==11 for x in pair) else None
        prediction,fields['pred']=NG.resolve('pred',{NG.FM:pred_fm,NG.SNAP:pred_news,
            NG.JLEAGUE:lambda:jl_xi()[0] if jl_xi() else None,
            NG.SPORTSMOLE:lambda:sports_news()[1]['xi'] if sports_news() else None},league=ma)
        if fields['pred']['nguon']==NG.SNAP:
            fields['pred'].update(thoi_diem_nguon=evidence['kiem_luc_utc'],
                url=list(dict.fromkeys(src for tin in (eh_tin,ea_tin) for src in tin.get('sources',[]))))
        elif fields['pred']['nguon']==NG.JLEAGUE:
            fields['pred']['url']=jl_xi()[1]
        elif fields['pred']['nguon']==NG.SPORTSMOLE:
            news=sports_news()[1]
            fields['pred'].update(url=news['url'],thoi_diem_nguon=news['updated'])
            for tin,players in zip(tins,prediction):
                tin.update(pred=', '.join(players),pred_source=news['url'])
        if official and xi_trace['nguon']!=NG.FM:
            for tin,players in zip(tins,official):
                tin['official']=dict(players=players,source=xi_trace['url'])
        ll=personnel()

        def sports_table(name):
            found=sports_news()
            if not found:
                return None
            (_,slug,league),news=found
            url=f'{WEB.SM}/football/{slug}/table.html'
            soup,observed=WEB.page(url)
            if observed is not None and observed<=utc(kick):
                return WEB.sports_table(soup,name,league,news,url)
            return None

        sched=[]; table_traces=[]; rest_traces=[]
        for fx,nm,tid,tin,team,vdqg in zip((fxh,fxa),(hn,an),(th,ta),(eh_tin,ea_tin),teams,domestic):
            context=dong_luc(lg,tid,tin,team,vdqg,suy_bxh=True)
            checked,table_trace=NG.resolve('table',{
                NG.FM:lambda:context if context['rank'] and context.get('goal_basis') else None,
                NG.ESPN:lambda:muc_bxh_espn(cf['mau'],nm),
                NG.SPORTSMOLE:lambda:sports_table(nm)},league=ma)
            if checked:
                context=checked
            primary=lich(fx,kick,nm,eof,vdqg,ma=='J1')
            def espn_rest():
                fx2=ES.lich_doi(espn_match()[0],nm,tid)
                if fx2:
                    res=lich(fx2,kick,nm,lambda f:elo_club(f['opponent']['name']))
                    if res['rest'] is not None and res['next']:
                        return res
                return None
            interval,rest_trace=NG.resolve('rest',{
                NG.FM:lambda:primary if primary['rest'] is not None and primary['next'] else None,
                NG.ESPN:espn_rest})
            sched.append(dict(interval or primary,**context))
            table_trace['url']=context.get('rank_source')
            rest_trace['url']=espn_match()[1] if rest_trace['nguon']==NG.ESPN else (team.get('_fotmob') or {}).get('url')
            table_traces.append(table_trace); rest_traces.append(rest_trace)
        for key,traces in (('table',table_traces),('rest',rest_traces)):
            chosen=max(traces,key=lambda x:len(x['da_thu']))
            if any(x['trang_thai']!=NG.OK for x in traces):
                chosen=NG.report(NG.chain(key,league=ma),league=ma)
            fields[key]=dict(chosen,hai_doi=traces)
        def xi_extra(index):
            if official:
                return dict(xi_names=official[index],xi_kind='standard',xi_source=fields['xi']['nguon'])
            xi=ll[index]['xi']
            if not fm_xi[index] and xi and len(set(xi['players']))==11:
                return dict(xi_names=xi['players'],xi_kind='predicted',xi_source=xi['source'])
            return None
        LH,rh=doi_hinh(fh,th,nxt,extra=xi_extra(0),rotation=0.2 if sched[0]['rot'] else 0.0,personnel=ll[0]['players'],du_tin=ll[0].get('du_luc_luong',True))
        LA,ra=doi_hinh(fa,ta,nxt,extra=xi_extra(1),rotation=0.2 if sched[1]['rot'] else 0.0,personnel=ll[1]['players'],du_tin=ll[1].get('du_luc_luong',True))
        h2h=doi_dau(md,kick,th,ta,giai=cf['mau'])
        h2h_fm_tra_loi=(md.get('_fotmob') or {}).get('source')!=NG.ESPN and 'h2h' in (md.get('content') or {})
        h2h_traces={}
        for mk in cf['tt']:
            stat={'cor':'cor','chc':'cor','h1':'cor_h1','card':'cards','tgn':'cor','tgk':'cor','hc_h1':'h1','tot_h1':'h1'}.get(mk)   # mục 39
            has=lambda rows:any(not q.get('cu') and H2H.gia_tri(mk,q,th) is not None for q in rows)
            clean=[q for q in h2h if stat not in q.get('nguon_bo_sung',{}) and not isinstance(q.get('nguon'),str)]
            def espn_h2h():
                supplement=fetch_h2h() or []
                if stat:
                    return h2h if has(h2h) else None
                return supplement if has(supplement) else None
            # Mục 31(a) (08/12): trang trận FotMob có phần H2H nhưng không có trận đủ điều kiện trong 5 năm
            # (không gặp nhau, chỉ giao hữu hoặc trận cũ) là nguồn đã trả lời → đủ nguồn, không áp 0(l).
            fm_khong_gap=(h2h_fm_tra_loi and not any(not q.get('cu') for q in h2h))
            supplement,h2h_traces[mk]=NG.resolve('h2h',{
                NG.FM:lambda:clean if has(clean) else ([] if fm_khong_gap else None),NG.ESPN:espn_h2h})
            if supplement is not None and h2h_traces[mk]['nguon']==NG.ESPN:
                h2h=H2H.loc(h2h+[q for q in supplement if not any(utc(q['kick'])==utc(t['kick']) for t in h2h)],kick)
        starts=md['_fotmob']
        tin_src=tuple(dict.fromkeys(
            src for tin in tins for src in
            [*(tin.get('sources') or []),tin.get('pred_source'),tin.get('verified_bans'),
             *(p['source'] for p in tin.get('players') or [] if p.get('source'))] if src))
        source=f"{starts['source']}: {starts['url']} (API {starts['api']}; {starts['checked_utc']})"
        if starts.get('public_url'):
            source+=' • đã thử '+starts['public_url']
        if tin_src:
            source+=' • mục 7/23/27 bổ sung: '+'; '.join(tin_src)
        primary_ref=trong_tai(md)
        jl_assignment=WEB.read(lambda:jl_read('lineup/',WEB.jleague_ref)) if not primary_ref and ma=='J1' else None
        ref,fields['ref']=NG.resolve('ref',{NG.FM:lambda:primary_ref,
            NG.JLEAGUE:lambda:jl_assignment[0] if jl_assignment else None},
            pending=pending and starts['source']!=NG.ESPN,league=ma)
        ref_url=jl_assignment[1] if jl_assignment else starts['url']
        if ref:
            fields['ref']['url']=ref_url
            ref['source']=f"{fields['ref']['nguon']}: {ref_url}"
        profile,fields['ref_cards']=NG.resolve('ref_cards',{
            NG.FM:lambda:primary_ref if primary_ref and primary_ref['rm']>=10
            and primary_ref['ryc'] is not None and primary_ref['ravg'] is not None else None,
            NG.PITCHLAB:lambda:WEB.pitch_ref(ref['name'],cf['mau'],kick) if ref else None
        },pending=pending and ref is None and starts['source']!=NG.ESPN,league=ma)
        if fields['ref_cards']['nguon']==NG.PITCHLAB:
            fields['ref_cards'].update(url=profile['source'],mua=profile['season'],mau_den=profile['as_of'])
            ref=dict(profile,source=f"{ref['source']} • {NG.PITCHLAB}: {profile['source']}"
                                    f" • mùa {profile['season']}, qua {profile['as_of']}")
        out.append(dict(giai=ma,mid=str(m['id']),kick=kick,gio=vn(kick).strftime('%H:%M'),ngay=vn(kick).strftime('%d/%m/%Y'),
            hn=hn,an=an,th=th,ta=ta,lab=f"{hn} (Nhà) – {an} (Khách)",H=H,A=A,mau_h1=(HH,AH),elo=(eh,ea),coef=he_so_giai(hn,an),xg=(xgsum(H),xgsum(A)),
            ref=ref,lineup=(LH,LA),lineup_raw=(rh,ra),cs=loi_da(fh,fa,th,ta,hn,an,min_mau=8),
            sched=sched,luc_luong=ll,nguon_tran=source,fotmob=starts,h2h_nguon=f"H2H: {starts['source']}",
            derby=is_derby(hn,an),h2h=h2h,h2h_traces=h2h_traces,nguon_muc=fields,
            xi_chinh_thuc=official))
    return out
if __name__=='__main__':
    ma,ngay=sys.argv[1],sys.argv[2]
    R=nap_ngay(ma,ngay,sys.argv[3] if len(sys.argv)>3 else None)
    for r in R: print(r['gio'],r['lab'],'| mẫu',len(r['H']),len(r['A']),'| Elo',r['elo'],'| TT',(r['ref'] or {}).get('name'),'| lối đá',len(r['cs']['fl']))
