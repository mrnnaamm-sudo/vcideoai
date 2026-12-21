import math
# ---------- distributions ----------
def pois(l,k): return math.exp(-l)*l**k/math.factorial(k)
def nb_pmf(mean,var,kmax=40):
    if var<=mean*1.001: return [pois(mean,k) for k in range(kmax)]
    p=mean/var; r=mean*p/(1-p)
    out=[]
    for k in range(kmax):
        out.append(math.exp(math.lgamma(k+r)-math.lgamma(r)-math.lgamma(k+1)+r*math.log(p)+k*math.log(1-p)))
    return out
def score_matrix(lh,la,n=11):
    return [[pois(lh,i)*pois(la,j) for j in range(n)] for i in range(n)]
# ---------- settlement EV for asian lines ----------
def split(line):
    f=line*4
    if abs(f-round(f))<1e-9 and int(round(f))%2!=0: return [line-0.25,line+0.25]
    return [line]
def ev_margin(dist,line,odds):
    """dist: dict margin->prob, bet wins if margin+line>0. returns EV per unit"""
    parts=split(line); ev=0
    for l in parts:
        e=0
        for m,p in dist.items():
            v=m+l
            e+=p*((odds-1) if v>0 else (0 if abs(v)<1e-9 else -1))
        ev+=e/len(parts)
    return ev
def ah_ev(M,line_home,odds,side):
    d={}
    for i,row in enumerate(M):
        for j,p in enumerate(row):
            m=(i-j) if side=='h' else (j-i)
            d[m]=d.get(m,0)+p
    return ev_margin(d,line_home if side=='h' else -line_home,odds)
def tot_ev(pmf,line,odds,over):
    d={}
    for k,p in enumerate(pmf):
        m=(k-line) if over else (line-k)
        d[round(m,2)]=d.get(round(m,2),0)+p
    # margin already includes line; ev_margin adds line, so pass 0 with split handled manually
    parts=split(line); ev=0
    for l in parts:
        e=0
        for k,p in enumerate(pmf):
            v=(k-l) if over else (l-k)
            e+=p*((odds-1) if v>0 else (0 if abs(v)<1e-9 else -1))
        ev+=e/len(parts)
    return ev
# ---------- sample hit rate (pooled 2 teams) ----------
def settle(v):
    if v>=0.5: return 1
    if abs(v-0.25)<1e-9: return .5
    if abs(v)<1e-9: return 0
    if abs(v+0.25)<1e-9: return -.5
    return -1
def rate(vals):
    W=sum(1 for s in vals if s==1);HW=sum(1 for s in vals if s==.5);HL=sum(1 for s in vals if s==-.5);L=sum(1 for s in vals if s==-1)
    den=W+HW+HL+L
    return ((W+0.5*HW)/den if den else 0),den
# ---------- venue blend ----------
def vblend(recs,key,home):
    A=[r[key] for r in recs if r.get(key) is not None]
    V=[r[key] for r in recs if r.get(key) is not None and r['home']==home]
    if not A: return None
    a=sum(A)/len(A)
    if not V: return a
    w=0.6*min(len(V),5)/5
    return w*sum(V)/len(V)+(1-w)*a
# ---------- league coefficient (UEFA 5y, kassiesa 26/27) ----------
COEF={'England':108.2,'Italy':92.6,'Spain':87.9,'Germany':85.4,'France':72.7,'Portugal':69.8,'Belgium':64.1,'Netherlands':56.4,
 'Turkey':53.9,'Greece':47.6,'Czechia':46.3,'Poland':45.7,'Norway':41.4,'Denmark':40.8,'Cyprus':35.4,'Switzerland':32.2,'Austria':29.7,
 'Hungary':29.3,'Croatia':27.9,'Sweden':27.0,'Scotland':26.9,'Israel':24.1,'Slovenia':23.6,
 'Bulgaria':22.1,'Armenia':15.8}   # đúng bảng A1 mục 21 (25 giải); giải ngoài bảng → không dùng hệ số
def lgf(ch,ca):
    if not ch or not ca: return 1.0
    return max(0.93,min(1.07,(ch/ca)**0.08))
# ---------- main evaluation ----------
def evaluate(H,A,od,ref=None,elo=(None,None),coef=(None,None),xg=(None,None),char=1.0):
    """H,A: list of match recs with gf,ga,cf,ca,cor,h1,cards,home.
       od: dict market-> (line, o_first, o_second) ; hc line is for home.
       returns list of dicts per market with both sides evaluated."""
    atk_h=vblend(H,'gf',True); def_h=vblend(H,'ga',True); atk_a=vblend(A,'gf',False); def_a=vblend(A,'ga',False)
    xh,xa=xg
    if xh and xh['n']>=6: atk_h=0.5*atk_h+0.5*xh['xgf']; def_h=0.5*def_h+0.5*xh['xga']
    if xa and xa['n']>=6: atk_a=0.5*atk_a+0.5*xa['xgf']; def_a=0.5*def_a+0.5*xa['xga']
    f=lgf(*coef)
    lh=(atk_h+def_a)/2*f; la=(atk_a+def_h)/2/f
    T=lh+la; S=lh-la
    if elo[0] and elo[1]:
        Se=(elo[0]-elo[1]+65)/220
        S=0.75*S+0.25*Se
    lh=max(0.15,(T+S)/2); la=max(0.15,(T-S)/2)
    M=score_matrix(lh,la)
    tot_pmf=[0]*21
    for i,row in enumerate(M):
        for j,p in enumerate(row): tot_pmf[i+j]+=p
    kv={'tot':T,'sup':lh-la,'lh':lh,'la':la}
    cf_h=vblend(H,'cf',True); ca_h=vblend(H,'ca',True); cf_a=vblend(A,'cf',False); ca_a=vblend(A,'ca',False)
    if None not in (cf_h,ca_h,cf_a,ca_a): kv['cor']=(cf_h+ca_a)/2+(cf_a+ca_h)/2
    else: kv['cor']=((vblend(H,'cor',True) or 0)+(vblend(A,'cor',False) or 0))/2
    kv['h1']=((vblend(H,'h1',True) or 0)+(vblend(A,'h1',False) or 0))/2
    rf=1.0
    if ref and ref.get('ryc') and ref.get('ravg') and (ref.get('rm') or 0)>=10: rf=ref['ryc']/ref['ravg']
    kv['rf']=rf; kv['char']=char
    kv['card']=((vblend(H,'cards',True) or 0)+(vblend(A,'cards',False) or 0))/2*rf*char
    out={}
    for mk,(line,o1,o2) in od.items():
        if line is None: continue
        if mk=='hc':
            sh=[settle(r['gf']-r['ga']+line) for r in H]+[settle(-(r['gf']-r['ga'])+line) for r in A]
            sa=[-s for s in sh]
            ps1,n=rate(sh); ps2,_=rate(sa)
            ev1=ah_ev(M,line,o1,'h') if o1 else None; ev2=ah_ev(M,line,o2,'a') if o2 else None
            pm1=None if o1 is None else (ev1+1)/o1; pm2=None if o2 is None else (ev2+1)/o2
            # model prob without price: win prob equiv at even odds
            pw1=ah_ev(M,line,2.0,'h')/2+0.5; pw2=ah_ev(M,line,2.0,'a')/2+0.5
        else:
            key={'tot':'tot','cor':'cor','h1':'h1','card':'cards'}[mk]
            vals=[(r['gf']+r['ga']) if mk=='tot' else r.get(key) for r in H+A]
            vals=[v for v in vals if v is not None]
            so=[settle(v-line) for v in vals]; su=[-s for s in so]
            ps1,n=rate(so); ps2,_=rate(su)
            if mk=='tot': pmf=tot_pmf
            elif mk=='cor':   # mục 8 (Nam 11/12): góc FT co kỳ vọng 50% về mốc thị trường trước khi tính xác suất
                lam=(kv['cor']+line)/2; pmf=nb_pmf(lam,lam*1.35)
            elif mk=='h1': pmf=nb_pmf(kv['h1'],kv['h1']*1.3)
            else: pmf=nb_pmf(kv['card'],kv['card']*1.6)
            ev1=tot_ev(pmf,line,o1,True) if o1 else None; ev2=tot_ev(pmf,line,o2,False) if o2 else None
            pm1=None if o1 is None else (ev1+1)/o1; pm2=None if o2 is None else (ev2+1)/o2
            pw1=tot_ev(pmf,line,2.0,True)/2+0.5; pw2=tot_ev(pmf,line,2.0,False)/2+0.5
        sides=[]
        for s,(o,oo,ps,pm,pw) in enumerate(((o1,o2,ps1,pm1,pw1),(o2,o1,ps2,pm2,pw2))):
            pf=None
            if o and oo: pf=(1/o)/(1/o+1/oo)
            if o:
                # (a) co mẫu về phía thị trường: mẫu dùng = (mẫu + xác suất công bằng)/2
                psa=(ps+pf)/2 if pf else ps
                w=(0.1,0.3,0.6) if mk=='cor' else (0.4,0.3,0.3)   # mục 8 (Nam 11/12): góc FT 10/30/60
                pe=w[0]*pm+w[1]*psa+w[2]*pf if pf else 0.55*pm+0.45*psa
                ev=pe*o-1; evm=pm*o-1
            else:
                pe=0.55*pw+0.45*ps; ev=None; evm=None
            sides.append(dict(side=s,odds=o,ps=ps,psa=((ps+pf)/2 if (o and pf) else ps),pm=pw,pf=pf,pe=pe,ev=ev,evm=evm,edge=(ps-1/o) if o else None,gap=(pe-pf) if (o and pf) else None,n=n))
        out[mk]=dict(line=line,sides=sides)
    return kv,out
def tier_old(sd,mk,n_ok=True,ref_ok=None,card_dev=None,refdev=None):
    """new mục 8 (+EV) and mục 18b"""
    o=sd['odds']; ps=sd['ps']
    if o is None:
        if ps>=0.65 and sd['pm']>=0.58: return 'B?'
        return 'C'
    e=sd['edge']; ev=sd['ev']; evm=sd['evm']
    if mk=='card':
        if ps>=0.70 and refdev is not None and refdev>=0.5 and card_dev is not None and card_dev>=0.6 and ev>=0.05 and evm>0: return 'B'
        if e>=0.05 and ev>=0.02 and o>=1.65 and evm>0 and ref_ok and n_ok: return 'C+'
        return 'C'
    if e>=0.25 and ev>=0.12 and evm>0: return 'A'
    if e>=0.09 and ps>=0.55 and ev>=0.05 and evm>0: return 'B'
    if e>=0.05 and ev>=0.02 and o>=1.65 and evm>0 and n_ok: return 'C+'
    return 'C'

def tier(sd,mk,n_ok=True,ref_ok=None,card_dev=None,refdev=None):
    """Mục 8 bản thử 27/11 (a)+(b): mẫu co về thị trường; A theo EV + mô hình + độ lệch thị trường"""
    o=sd['odds']; ps=sd['ps']
    if o is None:
        if ps>=0.65 and sd['pm']>=0.58: return 'B?'
        return 'C'
    ev=sd['ev']; evm=sd['evm']; pf=sd['pf']; gap=sd['gap']
    ea=sd['psa']-1/o
    if mk=='card':
        if ps>=0.70 and refdev is not None and refdev>=0.5 and card_dev is not None and card_dev>=0.6 and ev>=0.05 and evm>0: return 'B'
        if ea>=0.03 and ev>=0.02 and o>=1.65 and evm>0 and ref_ok and n_ok: return 'C+'
        return 'C'
    same=(pf is None) or ps>pf
    if ev>=0.10 and evm>=0.10 and gap is not None and gap<=0.08 and same and ea>=0: return 'A'
    if ev>=0.05 and evm>0 and same and ea>=0: return 'B'
    if ev>=0.02 and ea>=0.03 and o>=1.65 and evm>0 and n_ok and same: return 'C+'
    return 'C'

# ---------- mục 30: chấp góc FT ----------
def chc_eval(H,A,line,o1,o2,kv):
    """Chấp góc FT: góc mỗi đội ~ NB độc lập (phương sai 1,3×TB); mẫu = hiệu số góc 10 trận mỗi đội."""
    mh=(vblend(H,'cf',True)+vblend(A,'ca',False))/2; ma=(vblend(A,'cf',False)+vblend(H,'ca',True))/2
    kv['ch']=mh; kv['ca_']=ma
    ph=nb_pmf(mh,mh*1.3); pa=nb_pmf(ma,ma*1.3)
    dh={}
    for i,p in enumerate(ph):
        for j,q in enumerate(pa): dh[i-j]=dh.get(i-j,0)+p*q
    da={-k:v for k,v in dh.items()}
    if line is None:
        line=-round((mh-ma)*2)/2-0.5 if mh>=ma else round((ma-mh)*2)/2+0.5
    sh=[settle(r['cf']-r['ca']+line) for r in H if r['cf'] is not None]+[settle(-(r['cf']-r['ca'])+line) for r in A if r['cf'] is not None]
    sa=[-x for x in sh]; ps1,n=rate(sh); ps2,_=rate(sa)
    sides=[]
    for s,(o,oo,ps,d,l) in enumerate(((o1,o2,ps1,dh,line),(o2,o1,ps2,da,-line))):
        pw=ev_margin(d,l,2.0)/2+0.5
        pf=(1/o)/(1/o+1/oo) if (o and oo) else None
        if o:
            evm=ev_margin(d,l,o); pm=(evm+1)/o; psa=(ps+pf)/2 if pf else ps
            pe=0.4*pm+0.3*psa+0.3*pf if pf else 0.55*pm+0.45*psa; ev=pe*o-1
        else: evm=None; ev=None; pe=0.55*pw+0.45*ps; psa=ps
        sides.append(dict(side=s,odds=o,ps=ps,psa=psa,pm=pw,pf=pf,pe=pe,ev=ev,evm=evm,edge=(ps-1/o) if o else None,gap=(pe-pf) if (o and pf) else None,n=n))
    return dict(line=line,sides=sides)

# ---------- mục 39: kèo mở rộng (BTTS, góc đội, chấp/Tài Xỉu bàn H1) ----------
def _sides(o1,o2,ps1,ps2,pm1,pm2,pw1,pw2,n,w=(0.4,0.3,0.3)):
    sides=[]
    for s,(o,oo,ps,pm,pw) in enumerate(((o1,o2,ps1,pm1,pw1),(o2,o1,ps2,pm2,pw2))):
        pf=(1/o)/(1/o+1/oo) if (o and oo) else None
        if o:
            psa=(ps+pf)/2 if pf else ps
            pe=w[0]*pm+w[1]*psa+w[2]*pf if pf else 0.55*pm+0.45*psa
            ev=pe*o-1; evm=pm*o-1
        else:
            psa=ps; pe=0.55*pw+0.45*ps; ev=None; evm=None
        sides.append(dict(side=s,odds=o,ps=ps,psa=psa,pm=pw,pf=pf,pe=pe,ev=ev,evm=evm,edge=(ps-1/o) if o else None,gap=(pe-pf) if (o and pf) else None,n=n))
    return sides
# Bản nâng cấp kèo mở rộng (Nam 21/12 "Làm ngay cả 4 bước"): CHỈ dùng khi gọi ban='v2' (backtest); bộ máy vẫn chạy v1
# cho tới khi Nam duyệt số liệu backtest và A1 ghi nhận.
DC_RHO=-0.10        # Dixon–Coles: chỉnh xác suất tỷ số thấp (0-0, 1-0, 0-1, 1-1)
TY_LE_H1_GOC=0.45   # tỷ lệ xG H1/FT gốc để co
def dc_matrix(lh,la,rho=DC_RHO,n=11):
    M=score_matrix(lh,la,n)
    tau={(0,0):1-lh*la*rho,(0,1):1+lh*rho,(1,0):1+la*rho,(1,1):1-rho}
    for (i,j),t in tau.items(): M[i][j]*=max(0.0,t)
    z=sum(map(sum,M)); return [[p/z for p in r] for r in M]
def _tong(R,k):
    v=[q[k] for q in R if q.get(k) is not None]; return (sum(v),len(v))
def _ty_le_hiep(R,k1,k):
    """Tỷ lệ k1/k (vd xG H1/xG FT) trên các trận có đủ cả hai số."""
    rs=[q for q in R if q.get(k1) is not None and q.get(k) is not None]
    a=sum(q[k1] for q in rs); b=sum(q[k] for q in rs)
    return (a/b if b>0 else None),len(rs)
def ty_le_h1_doi(R,cong):
    """Tỷ lệ H1/FT riêng một đội (cong=True: phía tấn công xg1f/xgf; False: phía thủng xg1a/xga), co về 0,45 theo n/(n+10)."""
    r,n=_ty_le_hiep(R,'xg1f' if cong else 'xg1a','xgf' if cong else 'xga')
    if r is None:
        r,n=_ty_le_hiep(R,'g1f' if cong else 'g1a','gf' if cong else 'ga')
    if r is None: return TY_LE_H1_GOC
    w=n/(n+10); return max(0.30,min(0.60,w*r+(1-w)*TY_LE_H1_GOC))
def kv_v2(H,A,kv):
    """BTTS: λ trộn npxG (+0,09 bàn phạt đền/trận) khi ≥ 6 trận có npxG, ma trận Dixon–Coles.
    H1: tỷ lệ xG H1 riêng từng đội (tấn công của đội × phòng ngự đối thủ), ma trận Dixon–Coles.
    Góc đội: trộn (góc hưởng + góc đối thủ để hưởng)/2 với kiểu tạt (góc/quả tạt × quả tạt đối thủ để lọt);
    phương sai lấy từ chính mẫu (kẹp 1,0–1,8×)."""
    lh,la=kv['lh'],kv['la']
    def npx(R,k,home):
        n=sum(1 for q in R if q.get(k) is not None)
        return vblend(R,k,home) if n>=6 else None
    nh,nda=npx(H,'npxgf',True),npx(A,'npxga',False); na,ndh=npx(A,'npxgf',False),npx(H,'npxga',True)
    lhb=0.5*lh+0.5*((nh+nda)/2+0.09) if None not in (nh,nda) else lh
    lab=0.5*la+0.5*((na+ndh)/2+0.09) if None not in (na,ndh) else la
    Mb=dc_matrix(lhb,lab); kv['btts']=1-sum(Mb[0])-sum(r[0] for r in Mb)+Mb[0][0]
    kv['lh_btts'],kv['la_btts']=lhb,lab
    rh=(ty_le_h1_doi(H,True)+ty_le_h1_doi(A,False))/2; ra=(ty_le_h1_doi(A,True)+ty_le_h1_doi(H,False))/2
    kv['ty_le_h1']=(rh,ra); kv['lh1']=max(0.05,lh*rh); kv['la1']=max(0.05,la*ra)
    kv['M1']=dc_matrix(kv['lh1'],kv['la1'],n=8)
    for mk,(R,O,nha) in (('tgn',(H,A,True)),('tgk',(A,H,False))):
        cf,ca=vblend(R,'cf',nha),vblend(O,'ca',not nha)
        if None in (cf,ca): continue
        base=(cf+ca)/2
        rs=[q for q in R if q.get('cf') is not None and q.get('crf')]
        os_=[q for q in O if q.get('cra')]
        if len(rs)>=6 and len(os_)>=6:
            cpc=sum(q['cf'] for q in rs)/sum(q['crf'] for q in rs)
            style=cpc*sum(q['cra'] for q in os_)/len(os_)
            base=0.5*base+0.5*style
        v=[q['cf'] for q in R if q.get('cf') is not None]
        m=sum(v)/len(v) if v else None
        disp=max(1.0,min(1.8,(sum((x-m)**2 for x in v)/(len(v)-1))/m)) if v and len(v)>=6 and m else 1.3
        kv[mk]=base; kv[mk+'_disp']=disp
    return kv
W41=(0.6,0.2,0.2)   # mục 41: BTTS và góc đội khách – trọng số mô hình/mẫu/thị trường
def mo_rong_eval(H,A,od,kv,ban='41'):
    """Mục 39: od = {mã: (mốc, giá cửa 1, giá cửa 2)}; kv = kỳ vọng của evaluate (lh, la). Ghi thêm kv btts/lh1/la1/tgn/tgk.
    BTTS: Poisson độc lập lh, la (bản trận FT của evaluate) → P(cả hai ≥ 1); mẫu = tỷ lệ BTTS hai đội.
    H1: lh, la × tỷ lệ bàn H1/FT của hai mẫu (keo_mo_rong.ty_le_h1) → ma trận tỷ số H1; mẫu = tỷ số H1 từng trận.
    Góc đội: như chấp góc mục 30 (kỳ vọng góc đội = (góc được hưởng + góc đối thủ để hưởng)/2, NB phương sai 1,3×)
    và như góc FT mục 8 (co 50% về mốc thị trường, trọng số 10/30/60).
    Mục 41 (ban='41', mặc định): BTTS trọng số 60/20/20; góc đội KHÁCH không co về mốc, trọng số 60/20/20.
    ban='v1' = bản trước mục 41 (chỉ để backtest/đối chiếu hồ sơ cũ); ban='v2' = bản thử nghiệm backtest 21/12."""
    from rules import keo_mo_rong as MR
    lh,la=kv['lh'],kv['la']
    kv['btts']=(1-math.exp(-lh))*(1-math.exp(-la))
    if ban=='v2':
        kv_v2(H,A,kv); M1=kv.pop('M1')
    else:
        r1=MR.ty_le_h1(H,A); kv['ty_le_h1']=r1; kv['lh1']=max(0.05,lh*r1); kv['la1']=max(0.05,la*r1)
        cf_h,ca_h,cf_a,ca_a=vblend(H,'cf',True),vblend(H,'ca',True),vblend(A,'cf',False),vblend(A,'ca',False)
        if None not in (cf_h,ca_a): kv['tgn']=(cf_h+ca_a)/2
        if None not in (cf_a,ca_h): kv['tgk']=(cf_a+ca_h)/2
        M1=score_matrix(kv['lh1'],kv['la1'],8)
    out={}
    for mk,v in od.items():
        if mk not in MR.MA or v is None: continue
        line,o1,o2=v
        if line is None: continue
        if mk in MR.GOC and mk not in kv: continue
        if mk=='hc_h1':
            sh=[settle(z) for z in (MR.ket_qua_mau(mk,line,0,q,True) for q in H) if z is not None]
            sh+=[settle(z) for z in (MR.ket_qua_mau(mk,line,0,q,False) for q in A) if z is not None]
            ps1,n=rate(sh); ps2,_=rate([-x for x in sh])
            f=lambda o,side:ah_ev(M1,line,o,side)
            ev1=f(o1,'h') if o1 else None; ev2=f(o2,'a') if o2 else None
            pw1=f(2.0,'h')/2+0.5; pw2=f(2.0,'a')/2+0.5
            w=(0.4,0.3,0.3)
        else:
            vals=[MR.gia_tri(mk,q,True) for q in H]+[MR.gia_tri(mk,q,False) for q in A]
            vals=[z for z in vals if z is not None]
            so=[settle(z-line) for z in vals]; ps1,n=rate(so); ps2,_=rate([-x for x in so])
            if mk=='btts': pmf=[1-kv['btts'],kv['btts']]; w=W41 if ban=='41' else (0.4,0.3,0.3)
            elif mk=='tot_h1':
                pmf=[0]*16
                for i,row in enumerate(M1):
                    for j,p in enumerate(row): pmf[i+j]+=p
                w=(0.4,0.3,0.3)
            elif mk=='tgk' and ban=='41':
                lam=kv[mk]; pmf=nb_pmf(lam,lam*1.3); w=W41
            else:
                lam=(kv[mk]+line)/2; pmf=nb_pmf(lam,lam*kv.get(mk+'_disp',1.3)); w=(0.1,0.3,0.6)
            ev1=tot_ev(pmf,line,o1,True) if o1 else None; ev2=tot_ev(pmf,line,o2,False) if o2 else None
            pw1=tot_ev(pmf,line,2.0,True)/2+0.5; pw2=tot_ev(pmf,line,2.0,False)/2+0.5
        pm1=None if o1 is None else (ev1+1)/o1; pm2=None if o2 is None else (ev2+1)/o2
        out[mk]=dict(line=line,sides=_sides(o1,o2,ps1,ps2,pm1,pm2,pw1,pw2,n,w))
    return out
