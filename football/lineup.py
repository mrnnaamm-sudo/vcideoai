"""Mục 27 – Đội hình giả định mạnh nhất & chỉ số sức mạnh đội hình (tiêu chí phụ).
Dữ liệu: FotMob matchDetails của 10 trận gần nhất (đội hình ra sân, phút, điểm, giá trị) + trận sắp đá (vắng mặt, đội hình dự kiến)."""
import difflib, json, math, re, unicodedata
CHU_LA=str.maketrans({'ø':'o','ł':'l','đ':'d','ı':'i','ß':'ss','æ':'ae'})   # chữ NFKD không tách được
POS={0:'GK',1:'DEF',2:'MID',3:'FWD'}
def side_of(d,tid):
    g=d['general']; return 'homeTeam' if str(g['homeTeam']['id'])==str(tid) else 'awayTeam'
def mins_of(p,starter):
    ev=(p.get('performance') or {}).get('substitutionEvents') or []
    if starter:
        out=[e['time'] for e in ev if e.get('type')=='subOut']
        return min(out) if out else 90
    inn=[e['time'] for e in ev if e.get('type')=='subIn']
    return max(0,90-min(inn)) if inn else 0
def player_table(match_files,tid):
    P={}; XIs=[]
    for f in match_files:
        try: d=json.load(open(f))
        except Exception: continue
        lu=(d.get('content') or {}).get('lineup') or {}
        t=lu.get(side_of(d,tid)) or {}
        st=t.get('starters') or []
        if len(st)!=11 or lu.get('lineupType')!='standard': continue
        xi=[]
        for starter,lst in ((True,st),(False,t.get('subs') or [])):
            for p in lst:
                pid=p['id']; m=mins_of(p,starter)
                r=P.setdefault(pid,dict(name=p['name'],pos=POS.get(p.get('usualPlayingPositionId'),'MID') if p.get('usualPlayingPositionId') is not None else ('GK' if p.get('positionId')==11 else 'MID'),
                                       mv=p.get('marketValue') or 0,mins=0,starts=0,rt=[],tc=0,canh=0))
                if p.get('positionId')==11: r['pos']='GK'
                r['mins']+=m; r['starts']+=1 if starter else 0
                hl=p.get('horizontalLayout') or {}
                if starter and (hl.get('x') or 0)>=0.6:   # mục 37(a): đá tuyến tấn công (x ≥ 0,6); cánh khi lệch biên |y−0,5| ≥ 0,25
                    r['tc']+=1; r['canh']+=1 if abs((hl.get('y') if hl.get('y') is not None else 0.5)-0.5)>=0.25 else 0
                rt=(p.get('performance') or {}).get('rating')
                if rt and m>=20: r['rt'].append(rt)
                if p.get('marketValue'): r['mv']=p['marketValue']
                if starter: xi.append(pid)
        XIs.append(xi)
    n=max(1,len(XIs))
    mvmax=max([r['mv'] for r in P.values()]+[1])
    for r in P.values():
        rating=sum(r['rt'])/len(r['rt']) if r['rt'] else 6.5
        q=0.5*math.sqrt(r['mv']/mvmax)+0.5*min(1,max(0,(rating-5.5)/2.5))
        r['q']=q; r['share']=r['mins']/(90*n); r['I']=q*min(1,r['share']*1.25); r['rating']=rating
    return P,XIs
def shape(P,XIs):
    """Số cầu thủ mỗi tuyến hay dùng nhất (trung bình làm tròn của 10 trận)."""
    if not XIs: return {'GK':1,'DEF':4,'MID':4,'FWD':2}
    cnt={'DEF':0,'MID':0,'FWD':0}
    for xi in XIs:
        for p in xi:
            g=P[p]['pos']
            if g!='GK': cnt[g]+=1
    sh={g:round(v/len(XIs)) for g,v in cnt.items()}
    while sum(sh.values())>10: sh[max(sh,key=sh.get)]-=1
    while sum(sh.values())<10: sh['MID']+=1
    sh['GK']=1; return sh
def pick_xi(P,avail,sh=None):
    """Đội hình theo sơ đồ quen thuộc (sh), mỗi tuyến chọn cầu thủ có I×P cao nhất; thiếu người thì lấy tuyến bên cạnh."""
    sh=sh or {'GK':1,'DEF':4,'MID':4,'FWD':2}
    c=sorted(((r['I']*avail.get(pid,1.0),pid) for pid,r in P.items() if avail.get(pid,1.0)>=0.5),reverse=True)
    xi=[]
    for g in ('GK','DEF','MID','FWD'):
        xi+= [pid for s,pid in c if P[pid]['pos']==g][:sh[g]]
    rest=[pid for s,pid in c if pid not in xi and P[pid]['pos']!='GK']
    while len(xi)<11 and rest: xi.append(rest.pop(0))
    return xi
def strength(P,xi,part):
    grp={'att':('MID','FWD'),'def':('GK','DEF'),'all':('GK','DEF','MID','FWD')}[part]
    return sum(P[p]['q'] for p in xi if p in P and P[p]['pos'] in grp)
def availability(next_file,tid,rotation=0.0):
    """Xác suất ra sân: vắng chắc chắn (chấn thương/treo giò có ngày trở lại sau trận) = 0; 'Doubtful'/'A few days' = 0,5;
       rotation (0–0,3): giảm xác suất của cầu thủ trụ cột khi lịch dày/trận sau quan trọng hơn."""
    if next_file is None:
        return {},[],[],None
    d=json.load(open(next_file)); lu=(d.get('content') or {}).get('lineup') or {}
    t=lu.get(side_of(d,tid)) or {}
    av={}; outs=[]
    for p in t.get('unavailable') or []:
        u=p.get('unavailability') or {}; er=str(u.get('expectedReturn') or '')
        pr=0.5 if re.search(r'Doubtful|few days|Questionable',er,re.I) else 0.0
        av[p['id']]=pr; outs.append((p['name'],u.get('type'),er,pr))
    pred=[p['id'] for p in (t.get('starters') or [])] if lu.get('lineupType') in ('predicted','standard') else []
    return av,outs,pred,lu.get('lineupType')
def _name(name):
    text=unicodedata.normalize('NFKD',name.casefold().translate(CHU_LA))
    return ''.join(c for c in text if c.isalnum())


def _tu(name):
    text=unicodedata.normalize('NFKD',name.casefold().translate(CHU_LA))
    return {w for w in re.split(r'[^a-z0-9]+',''.join(c for c in text if not unicodedata.combining(c))) if len(w)>=2}


def bien_the(name):
    """Khóa tên gồm cả bí danh trong ngoặc (vd 'Alex Souza (Alex Negueba)' → hai khóa), để cầu thủ vắng
    được ghép đúng với tên trong mẫu FotMob (sự cố Kyoto 19/12)."""
    name=str(name or '')
    keys={_name(name.split(' (',1)[0])}
    keys|={_name(x) for x in re.findall(r'\(([^()]{3,40})\)',name)}
    return {k for k in keys if k}


def _tu_khop(a,b):
    """Hai từ tên coi là một: trùng, hoặc tên gọi tắt là tiền tố tên đầy đủ (vd 'oli' ~ 'oliver', từ ngắn ≥ 3 ký tự)."""
    return a==b or min(len(a),len(b))>=3 and (a.startswith(b) or b.startswith(a))


TEN_HAI_CACH=[{'abdul fatawu','fatawu issahaku'}]   # cùng một người, hai trang ghi hai tên không chứa nhau (Ipswich, chốt 22:00 02/01/2027)


def khop_ten(name,P):
    """Ghép tên XI dự kiến (nguồn ngoài) với cầu thủ trong mẫu: trùng khóa trước; không trùng thì tập từ của một bên
    chứa trọn bên kia (vd 'Henry Heroki Mochizuki' ~ 'Henry Mochizuki', 'Juanpe Jiménez' ~ 'Juanpe'), rồi mới tới tên
    gọi tắt là tiền tố (vd 'Oli McBurnie' ~ 'Oliver McBurnie', 19/12); cần một từ dài ≥ 4 trùng hẳn và chỉ một ứng viên."""
    by_name={_name(p['name']):pid for pid,p in P.items()}
    if _name(name) in by_name: return by_name[_name(name)]
    for nhom in TEN_HAI_CACH:
        if ' '.join(tu_ten(name)) in nhom:
            c=[pid for pid,p in P.items() if ' '.join(tu_ten(p['name'])) in nhom]
            if len(c)==1: return c[0]
    w=_tu(name)
    if not w: return None
    c=[pid for pid,p in P.items() if (v:=_tu(p['name'])) and (v<=w or w<=v) and max(map(len,v&w),default=0)>=4]
    if c: return c[0] if len(c)==1 else None
    def gan(v):
        nho,lon=(w,v) if len(w)<=len(v) else (v,w)
        return max(map(len,v&w),default=0)>=4 and all(any(_tu_khop(a,b) for b in lon) for a in nho)
    c=[pid for pid,p in P.items() if (v:=_tu(p['name'])) and gan(v)]
    return c[0] if len(c)==1 else None


def tim_cau_thu(names,P):
    """pid trong mẫu của một cầu thủ theo mọi cách viết (tên, bí danh trong ngoặc, tên gốc): trùng khóa trước, rồi khop_ten."""
    keys=set().union(*(bien_the(n) for n in names)) if names else set()
    for pid,r in P.items():
        if _name(r['name']) in keys: return pid
    for n in names:
        for v in [str(n).split(' (',1)[0],*re.findall(r'\(([^()]{3,40})\)',str(n))]:
            if (pid:=khop_ten(v,P)) is not None: return pid
    return None


def tu_ten(name):
    text=unicodedata.normalize('NFKD',str(name).casefold().translate(CHU_LA))
    return re.findall(r'[a-z0-9]+',''.join(c for c in text if not unicodedata.combining(c)))


def cung_nguoi(a,b):
    """Hai cách viết tên của một cầu thủ trong cùng đội: trùng họ (từ cuối ≥ 4 ký tự, vd Joe/Joseph Scally), tên này
    chứa trọn tên kia, tên gọi tắt là tiền tố (Chupe ~ Chupete) hoặc sai chính tả nhỏ (Ishihara ~ Ishikara)."""
    x,y=tu_ten(a),tu_ten(b)
    if not x or not y: return False
    if set(x)<=set(y) or set(y)<=set(x) or x[-1]==y[-1] and len(x[-1])>=4: return True
    if len(x)==len(y)==1 and min(len(x[0]),len(y[0]))>=4 and (x[0].startswith(y[0]) or y[0].startswith(x[0])): return True
    return difflib.SequenceMatcher(None,' '.join(x),' '.join(y)).ratio()>=0.85


def ghep_xi(names,P):
    """pid của từng tên trong XI (None nếu không có trong mẫu), mỗi cầu thủ chỉ dùng một lần. Tên khop_ten không nhận
    (tên gọi khác, sai chính tả: 'Andy Robertson' ~ 'Andrew Robertson', 'Taishi Senba' ~ 'Taishi Semba') được ghép với
    cầu thủ còn lại của đội khi chỉ có MỘT người khớp cung_nguoi (cùng cách tính % khớp mục 37(a)); mơ hồ thì để trống."""
    out=[]
    for n in names:
        pid=khop_ten(n,P); out.append(pid if pid not in out else None)
    con={i:[pid for pid,p in P.items() if pid not in out and cung_nguoi(n,p['name'])] for i,n in enumerate(names) if out[i] is None}
    for i,c in con.items():
        if len(c)==1 and sum(c[0] in d for d in con.values())==1: out[i]=c[0]
    return out


def team_report(match_files,tid,next_file,rotation=0.0,extra=None,personnel=None):
    P,XIs=player_table(match_files,tid)
    if not P: return None
    sh=shape(P,XIs); best=pick_xi(P,{},sh)
    av,outs,fm_pred,ltype=availability(next_file,tid,rotation)
    extra=extra or {}
    named=extra.get('xi_names') or []
    if named and (not fm_pred or extra.get('xi_kind')=='standard' and ltype!='standard'):
        fm_pred=[pid for pid in ghep_xi(named,P) if pid is not None]
        ltype=extra['xi_kind']
    for category,probability in (('injury',0.0),('suspension',0.0),('doubt',0.5)):
        for name in extra.get(category,()):
            if (pid:=tim_cau_thu([name],P)) is not None and pid not in av:
                av[pid]=probability
    if personnel is not None:
        for state,weight in (('out',0.0),('in',1.0),('unknown',0.5)):
            for p in personnel[state]:
                if (pid:=tim_cau_thu([p['name'],*(p.get('ten_goc') or [])],P)) is not None:
                    av[pid]=weight
    if rotation:
        top=sorted(P,key=lambda p:-P[p]['I'])[:6]
        for p in top: av[p]=min(av.get(p,1.0),1-rotation)
    mine=pick_xi(P,av,sh)
    official_ids=fm_pred if ltype=='standard' else []
    fm_names=[P[p]['name'] for p in fm_pred if p in P]
    if len(fm_names)!=11:
        fm_pred=[]
    res={}
    for part in ('att','def','all'):
        b=strength(P,best,part) or 1
        samp=[strength(P,x,part)/b for x in XIs] or [1]
        sm=sum(samp)/len(samp)
        res[part]=dict(best=1.0,sample=sm,mine=strength(P,mine,part)/b,fm=(strength(P,fm_pred,part)/b if len(fm_pred)==11 else None))
        res[part]['rel']=res[part]['mine']/sm if sm else 1
        if res[part]['fm'] is not None and sm: res[part]['rel_fm']=res[part]['fm']/sm
    agree=len(set(mine)&set(fm_pred)) if len(fm_pred)==11 else None
    key=[P[p]['name'] for p in sorted(P,key=lambda p:-P[p]['I'])[:6]]
    missing=[P[p]['name'] for p in best if p not in mine]
    return dict(pos={r['name']:r['pos'] for r in P.values()},vai={r['name']:('canh' if r['canh']*2>=max(r['starts'],1) and r['canh'] else 'tc' if r['tc']*2>=max(r['starts'],1) and r['tc'] else '') for r in P.values()},shape=sh,xi_nguon_names=named,xi_source=extra.get('xi_source'),fm_names=fm_names,official_unknown=bool(official_ids and not fm_pred),best=[P[p]['name'] for p in best],mine=[P[p]['name'] for p in mine],fm_pred_type=ltype,agree=agree,key=key,missing=missing,outs=outs,vang={P[p]['name']:a for p,a in av.items() if p in P and a in (0.0,0.5)},idx=res,n=len(XIs))
def compare_official(match_files,tid,next_file,mine_names):
    """Khi có đội hình chính thức: so với đội hình giả định, tính lại chỉ số."""
    P,XIs=player_table(match_files,tid); best=pick_xi(P,{},shape(P,XIs))
    av,outs,off,ltype=availability(next_file,tid)
    if ltype not in ('standard',) or len(off)<11: return None
    names={P[p]['name']:p for p in P}
    diff_in=[P[p]['name'] if p in P else str(p) for p in off if p in P and P[p]['name'] not in mine_names]
    diff_out=[n for n in mine_names if names.get(n) not in off]
    res={}
    for part in ('att','def','all'):
        b=strength(P,best,part) or 1; sm=sum(strength(P,x,part)/b for x in XIs)/max(1,len(XIs))
        res[part]=strength(P,off,part)/b/sm if sm else 1
    return dict(vao=diff_in,ra=diff_out,rel=res)
