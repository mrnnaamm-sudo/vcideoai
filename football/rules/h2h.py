"""MỤC 31 – LỊCH SỬ ĐỐI ĐẦU (H2H), tiêu chí phụ, CHỈ GHI CHÚ (người dùng 04/12: không đổi tier, không đổi Ưu tiên/TOP).
Hàm thuần (không gọi mạng) để kiểm thử được: dữ liệu vào là danh sách trận đối đầu đã chuẩn hoá (khuon/nap.doi_dau tạo từ FotMob).
Mỗi trận: dict(date='YYYY-MM-DD', comp, home_id, away_id, home, away, hg, ag, ket_thuc='FT'|'AET'|'Pen', h1=(h,a)|None,
               cor=(góc đội nhà sân đó, góc đội khách)|None, cor_h1=tổng góc H1|None, cards=tổng thẻ quy đổi|None)."""
import datetime as dt,os,sys
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from model import settle,rate
from rules import keo_mo_rong as MR
TOI_DA=10; NAM=5; MONG=3; CO_TOI_THIEU=4
GIAO_HUU=('friendl','giao hữu','club friendlies')
def chinh_thuc(comp): return not any(k in (comp or '').lower() for k in GIAO_HUU)
def loc(ds,kick):
    """(a) Trận chính thức đã đá trước giờ đá, mới nhất trước, tối đa 10; đánh dấu trận cũ hơn 5 năm (chỉ tham khảo)."""
    k=dt.date.fromisoformat(kick[:10]); moc=k.replace(year=k.year-NAM, day=28 if k.month==2 and k.day==29 else k.day)
    out=[dict(q,cu=dt.date.fromisoformat(q['date'])<moc) for q in ds if q.get('kick',q['date'])<(kick if q.get('kick') else kick[:10]) and chinh_thuc(q.get('comp')) and q.get('hg') is not None]
    out.sort(key=lambda q:q.get('kick',q['date']),reverse=True)
    return out[:TOI_DA]
def _tinh(q,th):
    """Bàn của đội nhà HIỆN TẠI (th) và đội khách hiện tại trong trận đối đầu q (bất kể sân)."""
    a,b=q.get('score90') or (q['hg'],q['ag'])
    return (a,b) if str(q['home_id'])==str(th) else (b,a)
def thb(q,th):
    if q.get('ket_thuc')=='Pen' and not q.get('score90'): return 'H'                       # hoà sau 90' (luân lưu)
    a,b=_tinh(q,th); return 'T' if a>b else ('H' if a==b else 'B')
def tinh_duoc(q): return q.get('ket_thuc')!='AET' or q.get('score90') is not None                 # trận hiệp phụ không có tỷ số 90' → không tính % và cờ
def gia_tri(mk,q,th):
    """Số đo của kèo trên trận đối đầu q, theo góc nhìn đội nhà HIỆN TẠI. None = không có số liệu."""
    if mk in ('hc','tot') and not tinh_duoc(q): return None
    a,b=_tinh(q,th); nha_san=str(q['home_id'])==str(th)
    if mk=='hc': return 0 if q.get('ket_thuc')=='Pen' and not q.get('score90') else a-b
    if mk=='tot': return a+b if q.get('ket_thuc')!='Pen' or q.get('score90') or a==b else None
    if mk=='chc':
        if not q.get('cor'): return None
        c1,c2=q['cor']; return (c1-c2) if nha_san else (c2-c1)
    if mk=='cor': return sum(q['cor']) if q.get('cor') else None
    if mk=='h1': return q.get('cor_h1')
    if mk=='card': return q.get('cards')
    if MR.la_mo_rong(mk):   # mục 39: BTTS / góc đội / chấp và Tài Xỉu bàn H1
        if not tinh_duoc(q) or (q.get('ket_thuc')=='Pen' and not q.get('score90') and mk=='btts' and a!=b): return None
        h1=q.get('h1'); h1=(tuple(h1) if nha_san else (h1[1],h1[0])) if h1 else None
        cor=q.get('cor'); cor=(tuple(cor) if nha_san else (cor[1],cor[0])) if cor else None
        return MR.gia_tri_h2h(mk,a,b,h1,cor)
    return (q.get('markets') or {}).get(mk)
def ket_qua(mk,line,side,v):
    """Như chấm kèo (mục 13) và cách tính mẫu mục 8(a): thắng/thua nửa, hoàn."""
    if mk in('hc','chc','hc_h1'): x=(v+line) if side==0 else (-v-line)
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
        k=_chuoi(L,lambda q:thb(q,th)!=('T' if str(tid)==str(th) else 'B'))
        if k>=4: F.append(f"KHẮC TINH: {nm} không thắng {k} lần gặp {ot} gần nhất")
    S=[q for q in L if str(q['home_id'])==str(th)]
    k=_chuoi(S,lambda q:thb(q,th)!='B')
    if k>=3: F.append(f"DỚP SÂN NHÀ: {an} không thắng {k} lần gần nhất đến sân {hn}")
    for tid,nm,p in ((th,hn,pts5[0]),(ta,an,pts5[1])):
        if p is None or p<10: continue
        w=sum(1 for q in L[:4] if thb(q,th)!=('T' if str(tid)==str(th) else 'B'))
        if w>=3: F.append(f"ĐÁ TỆ KHI GẶP: {nm} đang {p}/15 điểm 5 trận nhưng không thắng {w}/4 lần gặp gần nhất")
    if line_tot is not None:
        def tx_at(q):
            v=gia_tri('tot',q,th)
            return '?' if v is None else 'T' if v>line_tot else 'X' if v<line_tot else '='
        tx=[tx_at(q) for q in L]
        for c,nm in(('T','TÀI'),('X','XỈU')):
            s3=[tx_at(q) for q in S[:3]]
            if sum(1 for z in tx if z==c)/len(tx)>=0.8: F.append(f"CẦU {nm}: {sum(1 for z in tx if z==c)}/{len(tx)} trận đối đầu {nm.lower()} mốc {line_tot:g}")
            elif len(s3)==3 and all(z==c for z in s3): F.append(f"CẦU {nm}: 3 lần gần nhất ở sân {hn} đều {nm.lower()} mốc {line_tot:g}")
        t4=tx[:4]
        if len(t4)==4 and set(t4)=={'T','X'} and all(t4[i]!=t4[i+1] for i in range(3)):
            F.append(f"XEN KẼ TÀI/XỈU: 4 lần gặp gần nhất {'-'.join(t4)} (mốc {line_tot:g}) → theo cầu lần này {'Xỉu' if t4[0]=='T' else 'Tài'}")
    return F
def co_ngan(flags):
    return ' • Cờ: '+', '.join(dict.fromkeys(f.split(':',1)[0] for f in flags)) if flags else ''

def tom_tat(ds,th,ta,hn,an,pts5=(None,None),line_tot=None):
    """Một dòng trong AV chấp bàn. Giữ lịch sử có cấu trúc ở dữ liệu nguồn."""
    gan=[q for q in ds if not q.get('cu') and tinh_duoc(q)]
    w=sum(thb(q,th)=='T' for q in gan)
    d=sum(thb(q,th)=='H' for q in gan)
    flags=co(ds,th,ta,hn,an,pts5,line_tot)
    mong=len(gan)<MONG
    txt=f"H2H 5 năm: {len(gan)} trận • {hn} {w}T-{d}H-{len(gan)-w-d}B"
    for key,unit in (('tot','bàn'),('cor','góc'),('card','thẻ')):
        values=[v for q in gan if (v:=gia_tri(key,q,th)) is not None]
        if values:
            tb=f"{sum(values)/len(values):.1f}".replace('.',',')
            txt+=f" • {'TB ' if unit=='bàn' else ''}{tb} {unit}"
            if len(values)<len(gan): txt+=f" ({len(values)}/{len(gan)} trận)"
    return dict(n=len(gan),mong=mong,co=flags,txt=txt+(' • H2H MỎNG' if mong else '')+co_ngan(flags))

def ghi_keo(mk,line,side,ds,th):
    """Tỷ lệ theo cửa/mốc, kể cả giá tham chiếu do bộ máy cung cấp."""
    if line is None or side is None:
        return 'Mục 31: H2H thiếu dữ liệu để xác định cửa/mốc tham chiếu'
    a,b=ty_le(mk,line,side,ds,th)
    f=lambda r:f"{r[0]:g}/{r[1]} ({r[2]*100:.0f}%)".replace('.',',') if r else '–'
    if a is None:
        reason='chưa có số liệu góc/thẻ từng trận' if mk in ('cor','h1','card','chc','tgn','tgk') else ('chưa có tỷ số H1 từng trận' if mk in ('hc_h1','tot_h1') else (
            'chưa có số liệu thị trường từng trận' if any(not q.get('cu') and tinh_duoc(q) for q in ds)
            else 'không có trận đủ điều kiện trong 5 năm'))
        return 'Mục 31: H2H '+reason
    return f"Mục 31: H2H {f(a)} • cùng sân {f(b)}"

def ghi_buoc(b):
    hh=b.get('h2h')
    if hh is None:
        return 'Mục 31: H2H chưa có dữ liệu nguồn đối đầu'
    s=b['s']
    line,side=b.get('h2h_moc',(b['x']['line'],s['side']))
    kq=ghi_keo(b['mk'],line,side,hh['ds'],hh['th'])
    if line is not None and side is not None and not s['odds']:
        if b['mk'] in ('hc','chc','hc_h1'):
            team=b['hn'] if side==0 else b['an']
            ref=f"{team} {line if side==0 else -line:+g}"
        else:
            ref=f"{'Tài' if side==0 else 'Xỉu'} {line:g}"
        kq+=f" (theo mốc tham chiếu {ref.replace('.',',')})"
    flags=hh.get('co') or []
    if b['mk']!='tot':
        flags=[f for f in flags if not f.startswith(('CẦU','XEN KẼ'))]
    return kq+co_ngan(flags)
