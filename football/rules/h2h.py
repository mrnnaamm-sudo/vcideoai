"""MỤC 31 – LỊCH SỬ ĐỐI ĐẦU (H2H), tiêu chí phụ, CHỈ GHI CHÚ (người dùng 04/12: không đổi tier, không đổi Ưu tiên/TOP).
Hàm thuần (không gọi mạng) để kiểm thử được: dữ liệu vào là danh sách trận đối đầu đã chuẩn hoá (khuon/nap.doi_dau tạo từ FotMob).
Mỗi trận: dict(date='YYYY-MM-DD', comp, home_id, away_id, home, away, hg, ag, ket_thuc='FT'|'AET'|'Pen', h1=(h,a)|None,
               cor=(góc đội nhà sân đó, góc đội khách)|None, cor_h1=tổng góc H1|None, cards=tổng thẻ quy đổi|None)."""
import datetime as dt,os,sys
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from model import settle,rate
TOI_DA=10; NAM=5; MONG=3; CO_TOI_THIEU=4
GIAO_HUU=('friendl','giao hữu','club friendlies')
def chinh_thuc(comp): return not any(k in (comp or '').lower() for k in GIAO_HUU)
def loc(ds,kick):
    """(a) Trận chính thức đã đá trước giờ đá, mới nhất trước, tối đa 10; đánh dấu trận cũ hơn 5 năm (chỉ tham khảo)."""
    k=dt.date.fromisoformat(kick[:10]); moc=k.replace(year=k.year-NAM)
    out=[dict(q,cu=dt.date.fromisoformat(q['date'])<moc) for q in ds if q['date']<kick[:10] and chinh_thuc(q.get('comp')) and q.get('hg') is not None]
    out.sort(key=lambda q:q['date'],reverse=True)
    return out[:TOI_DA]
def _tinh(q,th):
    """Bàn của đội nhà HIỆN TẠI (th) và đội khách hiện tại trong trận đối đầu q (bất kể sân)."""
    return (q['hg'],q['ag']) if str(q['home_id'])==str(th) else (q['ag'],q['hg'])
def thb(q,th):
    if q.get('ket_thuc')=='Pen': return 'H'                       # hoà sau 90' (luân lưu)
    a,b=_tinh(q,th); return 'T' if a>b else ('H' if a==b else 'B')
def tinh_duoc(q): return q.get('ket_thuc')!='AET'                 # trận hiệp phụ không có tỷ số 90' → không tính % và cờ
def dong(q,th,tn,an):
    """(b) dd/mm/yyyy • giải • sân • FT (H1) • T/H/B theo đội nhà hiện tại."""
    d=dt.date.fromisoformat(q['date']).strftime('%d/%m/%Y'); san=f"sân {q['home']}"
    ft=f"{q['home']} {q['hg']}–{q['ag']} {q['away']}"+(f" (H1 {q['h1'][0]}–{q['h1'][1]})" if q.get('h1') else '')
    kt={'AET':" (sau hiệp phụ – không tính %)",'Pen':" (hoà 90', luân lưu)"}.get(q.get('ket_thuc'),'')
    return f"{d} • {q.get('comp') or '?'} • {san} • {ft}{kt} • {tn} {thb(q,th) if tinh_duoc(q) else '—'}"+(' (cũ > 5 năm, tham khảo)' if q.get('cu') else '')
def gia_tri(mk,q,th):
    """Số đo của kèo trên trận đối đầu q, theo góc nhìn đội nhà HIỆN TẠI. None = không có số liệu."""
    if not tinh_duoc(q): return None
    a,b=_tinh(q,th); nha_san=str(q['home_id'])==str(th)
    if mk=='hc': return a-b
    if mk=='tot': return q['hg']+q['ag']
    if mk=='chc':
        if not q.get('cor'): return None
        c1,c2=q['cor']; return (c1-c2) if nha_san else (c2-c1)
    if mk=='cor': return sum(q['cor']) if q.get('cor') else None
    if mk=='h1': return q.get('cor_h1')
    if mk=='card': return q.get('cards')
    return None
def ket_qua(mk,line,side,v):
    """Như chấm kèo (mục 13) và cách tính mẫu mục 8(a): thắng/thua nửa, hoàn."""
    if mk in('hc','chc'): x=(v+line) if side==0 else (-v-line)
    else: x=(v-line) if side==0 else (line-v)
    return settle(x)
def ty_le(mk,line,side,ds,th):
    """(c) % kèo hiện tại trên H2H (trong 5 năm) và trên các trận cùng sân. Trả (x,n,p),(y,m,q) hoặc None nếu không có số liệu."""
    gan=[q for q in ds if not q.get('cu')]
    def r(L):
        v=[ket_qua(mk,line,side,z) for z in (gia_tri(mk,q,th) for q in L) if z is not None]
        if not v: return None
        p,n=rate(v); x=sum(1 for s in v if s==1)+0.5*sum(1 for s in v if s==.5); return (x,n,p)
    return r(gan),r([q for q in gan if str(q['home_id'])==str(th)])
def _chuoi(L,f):
    k=0
    for q in L:
        if f(q): k+=1
        else: break
    return k
def co(ds,th,ta,hn,an,pts5=(None,None),line_tot=None):
    """(d) Cờ đối đầu – chỉ khi có ≥ 4 trận trong 5 năm (tính được tỷ số 90')."""
    L=[q for q in ds if not q.get('cu') and tinh_duoc(q)]
    if len(L)<CO_TOI_THIEU: return []
    F=[]
    for tid,nm,ot in ((th,hn,an),(ta,an,hn)):
        k=_chuoi(L,lambda q:thb(q,th)!=('T' if tid==th else 'B'))
        if k>=4: F.append(f"KHẮC TINH: {nm} không thắng {k} lần gặp {ot} gần nhất")
    S=[q for q in L if str(q['home_id'])==str(th)]
    k=_chuoi(S,lambda q:thb(q,th)!='B')
    if k>=3: F.append(f"DỚP SÂN NHÀ: {an} không thắng {k} lần gần nhất đến sân {hn}")
    for tid,nm,p in ((th,hn,pts5[0]),(ta,an,pts5[1])):
        if p is None or p<10: continue
        w=sum(1 for q in L[:4] if thb(q,th)!=('T' if tid==th else 'B'))
        if w>=3: F.append(f"ĐÁ TỆ KHI GẶP: {nm} đang {p}/15 điểm 5 trận nhưng không thắng {w}/4 lần gặp gần nhất")
    if line_tot is not None:
        tx=['T' if q['hg']+q['ag']>line_tot else ('X' if q['hg']+q['ag']<line_tot else '=') for q in L]
        for c,nm in(('T','TÀI'),('X','XỈU')):
            s3=['T' if q['hg']+q['ag']>line_tot else ('X' if q['hg']+q['ag']<line_tot else '=') for q in S[:3]]
            if sum(1 for z in tx if z==c)/len(tx)>=0.8: F.append(f"CẦU {nm}: {sum(1 for z in tx if z==c)}/{len(tx)} trận đối đầu {nm.lower()} mốc {line_tot:g}")
            elif len(s3)==3 and all(z==c for z in s3): F.append(f"CẦU {nm}: 3 lần gần nhất ở sân {hn} đều {nm.lower()} mốc {line_tot:g}")
        t4=tx[:4]
        if len(t4)==4 and '=' not in t4 and all(t4[i]!=t4[i+1] for i in range(3)):
            F.append(f"XEN KẼ TÀI/XỈU: 4 lần gặp gần nhất {'-'.join(t4)} (mốc {line_tot:g}) → theo cầu lần này {'Xỉu' if t4[0]=='T' else 'Tài'}")
    return F
def tom_tat(ds,th,ta,hn,an,pts5=(None,None),line_tot=None):
    """Khối hiển thị: danh sách (b) + cờ (d); dùng cho AV dòng đầu mỗi trận và ghi chú AY."""
    gan=[q for q in ds if not q.get('cu') and tinh_duoc(q)]
    if not ds: return dict(n=0,mong=True,co=[],txt='Mục 31 (H2H, chỉ ghi chú): chưa có trận đối đầu chính thức')
    w=sum(1 for q in gan if thb(q,th)=='T'); d=sum(1 for q in gan if thb(q,th)=='H'); l=len(gan)-w-d
    F=co(ds,th,ta,hn,an,pts5,line_tot); mong=len(gan)<MONG
    head=f"Mục 31 (H2H, chỉ ghi chú): {len(gan)} trận trong 5 năm – {hn} {w}T-{d}H-{l}B"+(' • H2H MỎNG (dưới 3 trận, không gắn cờ)' if mong else '')
    txt=head+(' • Cờ: '+'; '.join(F) if F else (' • không có cờ' if not mong else ''))+' • '+' | '.join(dong(q,th,hn,an) for q in ds)
    return dict(n=len(gan),mong=mong,co=F,txt=txt)
def ghi_keo(mk,line,side,ds,th):
    """(c) Chuỗi % cho từng kèo: 'Mục 31: H2H x/n (p%) • cùng sân y/m (q%)'."""
    a,b=ty_le(mk,line,side,ds,th)
    f=lambda r:(f"{r[0]:g}/{r[1]} ({r[2]*100:.0f}%)" if r else '–')
    if a is None: return 'Mục 31: H2H '+('chưa có số liệu góc/thẻ từng trận' if mk in('cor','h1','card','chc') and ds else 'không có trận trong 5 năm')
    return f"Mục 31: H2H {f(a)} • cùng sân {f(b)}"
