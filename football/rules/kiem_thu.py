"""CA KIỂM Ý NGHĨA (mục 0j): mỗi quy chuẩn bộ máy chấm có ví dụ dựng sẵn 'theo A1 thì kèo như thế này phải ra kết quả gì'.
Mọi ca phải ĐẠT trước mỗi lần phân tích (a1_sync.check chạy file này). Sửa đổi/bổ sung/bài học ở mục nào → sửa/thêm ca của mục đó."""
import copy,sys,os
import shutil as _sh,glob as _gl,sys as _sy; _sy.dont_write_bytecode=True
[_sh.rmtree(_p,ignore_errors=True) for _p in _gl.glob(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))),'**','__pycache__'),recursive=True)]   # không dùng mã biên dịch cũ: bộ máy chạy đúng mã nguồn hiện tại
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rules import engine, registry

def _q(gf,ga,home=True,cf=6,ca=4,cor=10,h1=4,cards=4): return dict(gf=gf,ga=ga,home=home,cf=cf,ca=ca,cor=cor,h1=h1,cards=cards)
def _s(side=0,odds=2.0,ps=0.65,psa=0.60,pm=0.60,pf=0.50,ev=0.16,evm=0.12,gap=0.08):
    return dict(side=side,odds=odds,ps=ps,psa=psa,pm=pm,pf=pf,pe=psa,ev=ev,evm=evm,gap=gap,n=10,edge=ps-1/odds if odds else None)
def bet(mk='hc',line=-0.5,side=0,o2=1.85,**kw):
    """Kèo chuẩn: nhà mạnh, phong độ tốt, mọi điều kiện ĐẠT → tier A (từ đó mỗi ca chỉ đổi đúng một yếu tố)."""
    s=_s(side=side,**{k:v for k,v in kw.items() if k in('odds','ps','psa','pm','pf','ev','evm','gap')})
    oth=dict(s,side=1-side,odds=o2)
    sides=[s,oth] if side==0 else [oth,s]
    H=[_q(2,0,True) for _ in range(10)]; A=[_q(0,2,False) for _ in range(10)]
    if mk in('tot','cor','h1'):   # Tài: hai đội nhiều bàn/góc
        H=[_q(3,1,True,cor=12,h1=6) for _ in range(10)]; A=[_q(2,2,False,cor=12,h1=6) for _ in range(10)]
        if side==1: H=[_q(0,0,True,cor=6,h1=2) for _ in range(10)]; A=[_q(0,1,False,cor=6,h1=2) for _ in range(10)]
    b=dict(league='PL',tab='T',row=1,mk=mk,x=dict(line=line,sides=sides),s=s,H=H,A=A,names=(['Nha'],['Khach']),hn='Nha',an='Khach',
           flags=[],kv={'tot':2.5,'cor':10,'h1':4.5},elo=(1700,1650),sched=(None,None),lineup=(None,None),price_src='Pinnacle',move=None,news=[])
    for k,v in kw.items():
        if k not in s: b[k]=v
    return b
def card(side=0,line=4.5,refd=0.6,kvc=5.3,elo=(1700,1680),pl=True,big=False,tc=None,ps=0.72,rm=12,**kw):
    b=bet('card',line=line,side=side,ps=ps,**kw)
    b['card']=dict(ref=dict(rm=rm,ryc=4.0+refd,ravg=4.0),kv_card=kvc,elo=elo,pl=pl,big=big); b['tinh_chat']=tc or {}
    return b
G=lambda b:engine.grade(copy.deepcopy(b) if 'trend_fn' not in b else b)
T=lambda b:G(b)['t']
def st(b,m): return [z for z in G(b)['steps'] if z[0]==m]

CASES=[
 ('8','Kèo chuẩn đủ điều kiện (EV ≥ 10%, EV mô hình ≥ 10%, lệch thị trường ≤ 12, mẫu nghiêng hơn thị trường) → A', lambda: T(bet())=='A'),
 ('8','EV 6% (≥ 5%), mô hình > 0 → B', lambda: T(bet(ev=0.06,evm=0.03))=='B'),
 ('8','Lệch thị trường > 8 điểm → tối đa C+ (rà soát 28/11)', lambda: T(bet(gap=0.15))=='C+'),
 ('8','Mẫu thô KHÔNG nghiêng hơn thị trường → không A/B', lambda: T(bet(ps=0.45))=='C'),
 ('8','Mô hình ngược chiều (EV mô hình < 0) → tối đa C', lambda: T(bet(evm=-0.02,ev=0.06))=='C'),
 ('8','C+: EV 3%, mẫu co ≥ hòa vốn +3, odds ≥ 1,65, mô hình cùng chiều → C+', lambda: T(bet(ev=0.03,evm=0.01,psa=0.54,odds=2.0))=='C+'),
 ('8','Chưa có giá thật → luôn C (đủ B ghi "B chờ giá")', lambda: T(bet(odds=None,ps=0.7,pm=0.6,ev=None,evm=None))=='C'),
 ('6','Giá quy đổi từ 1X2 (không phải giá nhà cái) → coi như chờ giá, C', lambda: T(bet(price_src='quy đổi'))=='C'),
 ('15','Đội có dưới 8 trận đủ số liệu góc/thẻ → cả trận C, ghi KHÔNG ĐỦ SỐ LIỆU', lambda: (lambda b:(b['H'].__setitem__(slice(0,3),[dict(q,cor=None) for q in b['H'][:3]]),G(b))[1])(bet()) ['t']=='C'),
 ('15','J1 chỉ xét số liệu góc (thiếu thẻ vẫn đủ)', lambda: T(bet(league='J1',H=[dict(_q(2,0,True),cards=None) for _ in range(10)]))=='A'),
 ('16','(c2) Tổng 1/odds hai cửa < 1,00 → ⚠ bất thường, tối đa C', lambda: T(bet(odds=2.10,o2=2.05))=='C'),
 ('16','(b) Tài bàn mốc ≤ 1,5 mà giá ≥ 1,70 → bất thường, C', lambda: T(bet('tot',line=1.5,odds=1.8,o2=2.0))=='C'),
 ('16','(e) Mẫu ≥ 70% mà giá ≥ 2,30 → bất thường, C', lambda: T(bet(ps=0.72,odds=2.4,o2=1.6))=='C'),
 ('16','(a) Chấp ≥ 2,5 giữa hai đội chênh < 150 Elo mà cửa dưới ≥ 2,30 → bất thường, C', lambda: T(bet(line=-2.5,o2=2.4,odds=1.6))=='C'),
 ('16','(g) Đội mạnh hơn ≥ 200 Elo chỉ chấp ≤ 1 mà giá ≥ 2,10 → bất thường, C', lambda: T(bet(line=-1,odds=2.2,o2=1.7,elo=(1900,1600)))=='C'),
 ('16','Kèo bất thường không được Ưu tiên/TOP', lambda: (lambda o:(engine.rank({'m':[o]},{'m':'20:00'}),o.get('pri'))[1])(dict(bet(odds=2.10,o2=2.05),t='B',abn='x')) is None),
 ('5','Thẻ đạt T1 (giá ≤ 2,0, mô hình lệch thị trường ≥ 5 điểm, trọng tài đủ mẫu không ngược) → C+ (½R); khóa A/B (T3, Nam 11/12)', lambda: T(card())=='C+'),
 ('5','Thẻ: trọng tài thiếu mẫu (< 10 trận) → không lên B', lambda: (lambda b:(b['card'].__setitem__('ref',None),T(b))[1])(card())!='B'),
 ('24','Tài thẻ khi hệ số tính chất < 1,0 (hết động lực) → tối đa C+', lambda: T(card(tc={'het_dong_luc':True},kvc=5.9))=='C+'),
 ('24','Derby / trận quyết định → không vào Xỉu thẻ (C)', lambda: T(card(side=1,line=4.5,refd=-0.6,kvc=3.7,tc={'derby':True}))=='C'),
 ('29','Trận QUÁ LỆCH (chênh ≥ 200 Elo) → thẻ tối đa C', lambda: T(card(elo=(1900,1600)))=='C'),
 ('29','Trận CHÊNH VỪA ngoài PL/trận lớn → thẻ tối đa B', lambda: T(card(elo=(1750,1550),pl=False))in('B','C+','C')),
 ('29(g)','J1 bỏ kèo thẻ', lambda: T(card(league='J1'))=='C' and st(card(league='J1'),'29(g)')),
 ('28','Góc: cờ lối đá PHẢN BÁC cửa chọn → hạ 1 bậc (A → B)', lambda: T(bet('cor',line=10.5,side=1,flags=['DỒN ÉP TẠO GÓC → bất lợi Xỉu góc']))=='B'),
 ('28','Góc: cờ lối đá ỦNG HỘ → chỉ ghi nhận, không tính điểm cộng, không nâng', lambda: T(bet('cor',line=10.5,side=1,ev=0.06,evm=0.03,flags=['HAI ĐỘI ÍT TẠT → bất lợi Tài góc']))=='B' and any('chỉ ghi nhận' in n for n in G(bet('cor',line=10.5,side=1,ev=0.06,evm=0.03,flags=['HAI ĐỘI ÍT TẠT → bất lợi Tài góc']))['notes'])),
 ('30(c)','Chấp góc: cờ NHIỀU GÓC CHO / DỒN ÉP của đối thủ → hạ 1 bậc', lambda: T(bet('chc',line=1.5,flags=['NHIỀU GÓC CHO Khach']))=='B'),
 ('14(8)','Đội được chọn ≤ 2 điểm và ≤ 2 bàn trong 5 trận, đối thủ ≥ 4 điểm → tối đa C+', lambda: T(bet(H=[_q(0,1,True)]*5+[_q(2,0,True)]*5,A=[_q(1,0,False)]*5+[_q(0,2,False)]*5))=='C+'),
 ('14(8b)','Xu hướng 5 trận gần nhất của chính kèo ≤ 40% → hạ 1 bậc (A → B)', lambda: T(bet('tot',line=2.5,H=[_q(1,0,True)]*5+[_q(3,1,True)]*5,A=[_q(0,1,False)]*5+[_q(2,2,False)]*5))=='B'),
 ('14(2)','Cửa dưới nhận chấp trước đội mạnh hơn ≥ 150 Elo → chỉ ghi lưu ý, KHÔNG hạ', lambda: (lambda g:g['t']=='A' and any('14(2)' in n for n in g['notes']))(G(bet(line=-1.5,side=1,elo=(1900,1650),H=[_q(0,0,True)]*10,A=[_q(0,0,False)]*10)))),
 ('20(d)','Đội khách chấp ≥ 1 mà thắng cách biệt ≥ mốc < 50% trận sân khách → hạ 1 bậc', lambda: T(bet(line=1,side=1,elo=(1600,1700),H=[_q(0,3,True)]*10,A=[_q(3,0,True)]*5+[_q(1,1,False)]*5))=='B'),
 ('27','Đội hình giả định phản bác (tấn công đội mình theo ≤ 0,90) → hạ 1 bậc', lambda: T(bet(lineup=({'att':(0.85,False),'def':(1.0,False)},{'att':(1.0,False),'def':(1.0,False)})))=='B'),
 ('27','Đội hình ủng hộ → chỉ điểm cộng, KHÔNG nâng (B giữ B)', lambda: T(bet(ev=0.06,evm=0.03,lineup=({'att':(1.0,False),'def':(1.0,False)},{'att':(0.8,False),'def':(0.8,False)})))=='B'),
 ('27','Hai nguồn đội hình lệch (⚠) → chưa hạ', lambda: T(bet(lineup=({'att':(0.85,True),'def':(1.0,False)},{'att':(1.0,False),'def':(1.0,False)})))=='A'),
 ('27','27(f)+32: XI chính thức lệch trụ cột → thận trọng: 0,93 bị hạ (ngưỡng 0,95), không lệch thì 0,93 giữ', lambda: T(bet(lineup=({'att':(0.93,False),'def':(1.0,False),'than_trong':True},{'att':(1.0,False),'def':(1.0,False)})))=='B' and T(bet(lineup=({'att':(0.93,False),'def':(1.0,False)},{'att':(1.0,False),'def':(1.0,False)})))=='A'),
 ('14(8c)','Tin lực lượng ỦNG HỘ kèo chỉ ghi điểm cộng, KHÔNG nâng tier', lambda: T(bet(ev=0.06,evm=0.03,news=[dict(how='note',muc='7',why='tin ủng hộ')]))=='B'),
 ('7','Tin lực lượng phản bác (hạ) → hạ 1 bậc', lambda: T(bet(news=[dict(how='down',muc='7',why='vắng trụ cột')]))=='B'),
 ('14(1)','Giá Pinnacle đi ngược cửa chọn trước giờ đá → hạ thẳng C', lambda: T(bet(move=dict(back=True,txt='mốc dịch ngược ¼')))=='C'),
 ('23','Đội được chọn có nguy cơ xoay tua (trận C1/EL/ACL, Elo ≥ 1800 hoặc derby ≤ 4 ngày) → không làm TOP, tier giữ nguyên', lambda: (lambda b:(lambda g:g['t']=='A' and b.get('noTOP'))(engine.grade(b)))(bet(sched=(dict(tired=False,rot=True,next='C1 sau 3 ngày',prev='',rest=6),None)))),
 ('23','(c) Đội hết động lực mà phải chấp ≥ 1 → tối đa C', lambda: T(bet(line=-1,tinh_chat={'het_dong_luc_doi':['Nha']}))=='C'),
 ('9','Mỗi trận tối đa 2 Ưu tiên, chỉ tier A/B', lambda: (lambda os_:(engine.rank({'m':os_},{'m':'20:00'}),[o.get('pri') for o in os_])[1])([dict(bet(),t=t) for t in('B','A','B','C')])==[2,1,None,None]),
 ('9','Cùng tier, EV kém ≤ 2 điểm → kèo góc xếp TOP trên kèo bàn', lambda: (lambda a,c:(engine.rank({'m1':[a],'m2':[c]},{'m1':'20:00','m2':'20:00'}),c.get('top'))[1])(dict(bet(ev=0.10),t='B'),dict(bet('cor',line=9.5,ev=0.09),t='B'))=='★ TOP 1 khung 20:00'),
 ('9','Cùng tier, EV kém ≤ 2 điểm → góc H1 xếp TOP trên góc FT; kém > 2 điểm → giữ góc FT', lambda: (lambda a,c:(engine.rank({'m1':[a],'m2':[c]},{'m1':'20:00','m2':'20:00'}),c.get('top'))[1])(dict(bet('cor',line=9.5,ev=0.07),t='B'),dict(bet('h1',line=4.5,ev=0.06),t='B'))=='★ TOP 1 khung 20:00' and (lambda a,c:(engine.rank({'m1':[a],'m2':[c]},{'m1':'20:00','m2':'20:00'}),c.get('top'))[1])(dict(bet('cor',line=9.5,ev=0.09),t='B'),dict(bet('h1',line=4.5,ev=0.06),t='B'))!='★ TOP 1 khung 20:00'),
 ('9','Cửa có nguy cơ xoay tua không làm TOP', lambda: (lambda o:(engine.rank({'m':[o]},{'m':'20:00'}),o.get('top'))[1])(dict(bet(),t='A',noTOP=True)) is None),
 ('0(h)','Kèo mới hoàn toàn thiếu hàm xu hướng 5 trận → bộ máy dừng, không chấm', lambda: _raises(lambda: engine.grade(bet('x1',line=0.5)))),
 ('0(h)','Kèo mới hoàn toàn được chấm bằng phần chung (6, 8, 15, 16, 14(8b), 23, 27)', lambda: set(registry.COMMON)<= {m for m,_,_ in engine.grade(bet('x1',line=0.5,trend_fn=lambda q,h:1))['steps']}|{'23','9'}),
 ('1','Mẫu chỉ VĐQG + C1/EL (+ACL); không cúp quốc nội', lambda: 'Spanish Copa del Rey' not in registry.MAU_GIAI and 'UEFA Champions League' in registry.MAU_GIAI),
]

# ---- CA BIÊN NGƯỠNG: mỗi con số trong A1 được kiểm ở hai phía (đúng ngưỡng / vừa qua ngưỡng) → bộ máy đổi số mà A1 không đổi là bị bắt ----
def _tot(hw,aw):   # Tài 2,5: 5 trận gần nhất – hw trận nhà nổ Tài, aw trận khách nổ Tài; 5 trận cũ đều nổ
    H=[_q(3,1,True)]*hw+[_q(1,0,True)]*(5-hw)+[_q(3,1,True)]*5; A=[_q(2,2,False)]*aw+[_q(0,1,False)]*(5-aw)+[_q(2,2,False)]*5
    return bet('tot',line=2.5,H=H,A=A)
def _f8(hres,ares):  # 14(8): kết quả 5 trận gần nhất đội chọn (nhà) / đối thủ
    return bet(H=hres+[_q(2,0,True)]*5,A=ares+[_q(0,2,False)]*(10-len(ares)))
W,D_,L_=_q(1,0,True),_q(1,1,True),_q(0,1,True); WA,DA,LA=_q(1,0,False),_q(1,1,False),_q(0,1,False)
def _20d(k):  # khách chấp 1: 6 trận sân khách, k trận thắng cách biệt ≥ 1
    A=[_q(3,0,True)]*4+[_q(3,0,False)]+[_q(1,0,False)]*(k-1)+[_q(1,1,False)]*(6-k)
    return bet(line=1,side=1,elo=(1600,1700),H=[_q(0,3,True)]*10,A=A)
def _c25(eh): return bet(line=-2.5,odds=1.6,o2=2.30,ps=0.75,psa=0.70,pf=0.6,elo=(eh,1700),H=[_q(4,0,True)]*10,A=[_q(0,4,False)]*10)
def _lu(v): return bet(lineup=({'att':(v,False),'def':(1.0,False)},{'att':(1.0,False),'def':(1.0,False)}))
def _h15(k): b=bet(); b['H']=[dict(q,cor=None) for q in b['H'][:k]]+b['H'][k:]; return b
CASES+=[
 ('14(8b)','Biên: 5 trận gần nhất đạt đúng 40% (4/10) → hạ 1 bậc', lambda: T(_tot(2,2))=='B'),
 ('14(8b)','Biên: đạt 50% (5/10) → không hạ', lambda: T(_tot(3,2))=='A'),
 ('8','Biên A: EV 10,01% → A; EV 9,99% → B', lambda: T(bet(ev=0.1001))=='A' and T(bet(ev=0.0999))=='B'),
 ('8','Biên A: EV mô hình 10,01% → A; 9,99% → B', lambda: T(bet(evm=0.1001))=='A' and T(bet(evm=0.0999))=='B'),
 ('8','Biên lệch thị trường: 7,99 điểm → giữ A; 8,01 điểm → C+', lambda: T(bet(gap=0.0799))=='A' and T(bet(gap=0.0801))=='C+'),
 ('8','Biên lệch thị trường ở tier B: 8,01 điểm → C+; 7,99 → B', lambda: T(bet(ev=0.06,evm=0.03,gap=0.0801))=='C+' and T(bet(ev=0.06,evm=0.03,gap=0.0799))=='B'),
 ('8','Biên B: EV 5,01% → B; 4,99% → C+', lambda: T(bet(ev=0.0501,evm=0.03))=='B' and T(bet(ev=0.0499,evm=0.03))=='C+'),
 ('8','Biên C+: odds 1,65 → C+; 1,64 → C', lambda: T(bet(ev=0.03,evm=0.01,psa=0.65,ps=0.66,pf=0.6,odds=1.65,o2=2.3))=='C+' and T(bet(ev=0.03,evm=0.01,psa=0.65,ps=0.66,pf=0.6,odds=1.64,o2=2.3))=='C'),
 ('8','Biên C+: mẫu co ≥ hòa vốn + 3 điểm → C+; + 2 điểm → C', lambda: T(bet(ev=0.03,evm=0.01,psa=0.531))=='C+' and T(bet(ev=0.03,evm=0.01,psa=0.52))=='C'),
 ('15','Biên: đúng 8 trận đủ số liệu → vẫn chấm; 7 trận → C', lambda: T(_h15(2))=='A' and T(_h15(3))=='C'),
 ('16','Biên (e): mẫu 70% @2,30 → bất thường; mẫu 69% @2,30 → không', lambda: T(bet(ps=0.70,odds=2.30,o2=1.6))=='C' and T(bet(ps=0.69,odds=2.30,o2=1.6))=='A'),
 ('16','Biên (e): mẫu 72% @2,29 → không bất thường', lambda: T(bet(ps=0.72,odds=2.29,o2=1.6))=='A'),
 ('16','Biên (b): Tài 1,5 @1,70 → bất thường; @1,69 → không', lambda: T(bet('tot',line=1.5,odds=1.70,o2=2.0))=='C' and T(bet('tot',line=1.5,odds=1.69,o2=2.0))!='C'),
 ('16','Biên (g): chênh 200 Elo, chấp 1 @2,10 → bất thường; chênh 199 → không; @2,09 → không', lambda: T(bet(line=-1,odds=2.10,o2=1.75,elo=(1835,1700)))=='C' and T(bet(line=-1,odds=2.10,o2=1.75,elo=(1834,1700)))=='A' and T(bet(line=-1,odds=2.09,o2=1.75,elo=(1835,1700)))=='A'),
 ('16','Biên (a): chấp 2,5, cửa dưới @2,30, chênh 149 Elo → bất thường; 150 → không', lambda: T(_c25(1784))=='C' and T(_c25(1785))=='A'),
 ('16','Biên (c2): tổng 1/odds = 1,00 trở lên → không bất thường', lambda: T(bet(odds=2.0,o2=2.0))=='A'),
 ('14(8)','Biên: đội chọn 2 điểm/2 bàn, đối thủ 4 điểm → tối đa C+', lambda: T(_f8([D_,D_,L_,L_,L_],[WA,DA,LA,LA,LA]))=='C+'),
 ('14(8)','Biên: đội chọn 3 điểm → không áp 14(8)', lambda: 'tối đa' not in str(st(_f8([W,L_,L_,L_,L_],[WA,DA,LA,LA,LA]),'14(8)'))),
 ('14(8)','Biên: đối thủ 3 điểm → không áp 14(8)', lambda: 'tối đa' not in str(st(_f8([D_,D_,L_,L_,L_],[WA,LA,LA,LA,LA]),'14(8)'))),
 ('14(8)','Biên: đội chọn ghi 3 bàn (2 điểm) → không áp 14(8)', lambda: 'tối đa' not in str(st(_f8([_q(2,2,True),_q(1,1,True),L_,L_,L_],[WA,DA,LA,LA,LA]),'14(8)'))),
 ('20(d)','Biên: khách chấp 1 thắng cách biệt đúng 50% trận sân khách → không hạ; 33% → hạ', lambda: T(_20d(3))=='A' and T(_20d(2))=='B'),
 ('27','Biên: chỉ số đội hình 0,90 → hạ; 0,91 → không', lambda: T(_lu(0.90))=='B' and T(_lu(0.91))=='A'),
 ('29','Biên: chênh 200 Elo → QUÁ LỆCH (C); 199 → CHÊNH VỪA (giữ C+)', lambda: T(card(elo=(1835,1700)))=='C' and T(card(elo=(1834,1700)))=='C+'),
 ('29','Biên: CHÊNH VỪA ngoài PL/trận lớn bị giới hạn B (không lên A)', lambda: 'tối đa B' in str(st(card(elo=(1834,1700),pl=False),'29'))),
 ('5','Biên T1: giá thẻ 2,00 → C+; 2,01 → C (không vào)', lambda: T(card())=='C+' and T(card(odds=2.01))=='C'),
 ('5','Biên T1: mô hình lệch thị trường 5,1 điểm → C+; 4,9 điểm → C', lambda: T(card(evm=0.102))=='C+' and T(card(evm=0.098))=='C'),
 ('5','T3: thẻ không lên A/B kể cả mẫu 90%, trọng tài +1,0, kỳ vọng lệch mốc 2,0', lambda: T(card(ps=0.9,kvc=6.5,refd=1.0))=='C+'),
 ('24','Biên: Tài thẻ hệ số đúng 1,0 → giữ C+', lambda: T(card(tc={}))=='C+'),
]

# ---- CA BIÊN bổ sung (quét đổi từng con số trong bộ máy) ----
def _cp(**k): return card(ps=0.65,**k)          # thẻ không đủ B → xét C+
def _pri(**k): g=G(card(**k)); return g.get('card_pri')
def _st24(tc): return str(st(card(tc=tc),'24'))
def _p8b():   # chấp −1: 4 thắng, 1 hòa (hoàn), 5 thua → 4/9 = 44%
    H=[_q(3,0,True)]*2+[_q(1,0,True)]+[_q(0,1,True)]*2+[_q(2,0,True)]*5; A=[_q(0,3,False)]*2+[_q(1,0,False)]*3+[_q(0,2,False)]*5
    return bet(line=-1,H=H,A=A)
def _142(eh): return G(bet(line=-1.5,side=1,elo=(eh,1700),H=[_q(0,3,True)]*10,A=[_q(2,0,False)]*10))
def _20d9(): A=[_q(3,0,True)]+[_q(3,0,False)]*4+[_q(1,1,False)]*5; return bet(line=1,side=1,elo=(1600,1700),H=[_q(0,3,True)]*10,A=A)
def _20dn(ok,n): H=[_q(1,1,True)]*ok+[_q(0,3,True)]*(n-ok)+[_q(1,1,False)]*(10-n); return G(bet(line=1,H=H,A=[_q(0,2,False)]*10,odds=2.0,o2=1.85))
def _far(kv,side=0): b=bet('tot',line=2.5,side=side,ps=0.6,odds=2.30,o2=1.62); b['kv']['tot']=kv; return b
CASES+=[
 ('29','T3: không còn nhãn Thẻ ưu tiên (khóa B) – kể cả trận cân bằng / Ngoại hạng Anh', lambda: _pri(elo=(1715,1681),pl=False)==False and _pri(elo=(1825,1700),pl=True)==False),
 ('5','T1: Tài thẻ giá 2,30 dù EV cao → C (không vào)', lambda: T(card(odds=2.3,evm=0.3))=='C'),
 ('16','(a) chỉ áp khi chấp từ 2,5: chấp 2,25 cửa dưới @2,30 chênh 149 → không bất thường', lambda: T(bet(line=-2.25,odds=1.6,o2=2.30,ps=0.75,psa=0.70,pf=0.6,elo=(1784,1700),H=[_q(4,0,True)]*10,A=[_q(0,4,False)]*10))=='A'),
 ('16','(a) cửa dưới @2,29 → không bất thường', lambda: T(bet(line=-2.5,odds=1.6,o2=2.29,ps=0.75,psa=0.70,pf=0.6,elo=(1784,1700),H=[_q(4,0,True)]*10,A=[_q(0,4,False)]*10))=='A'),
 ('16','(e) Tài: kỳ vọng vượt mốc 1,5 mà giá @2,30 → bất thường; vượt 1,4 → không', lambda: T(_far(4.0))=='C' and T(_far(3.9))!='C'),
 ('16','(e) Xỉu: kỳ vọng thấp hơn mốc 1,5 mà giá @2,30 → bất thường; 1,4 → không', lambda: T(_far(1.0,1))=='C' and T(_far(1.1,1))!='C'),
 ('5','Biên: trọng tài đủ 10 trận → C+; 9 trận → C (không vào)', lambda: T(card(rm=10))=='C+' and T(card(rm=9))=='C'),
 ('5','T1: thiếu xác suất công bằng (thiếu giá cửa kia) → C', lambda: T(card(pf=None))=='C'),
 ('5','Thẻ C+: trọng tài ngược −0,49 → C+; −0,51 → C', lambda: T(_cp(refd=-0.49))=='C+' and T(_cp(refd=-0.51))=='C'),
 ('5','T1 không xét mẫu co: mẫu co thấp vẫn C+ khi đạt T1', lambda: T(_cp(psa=0.40))=='C+'),
 ('5','T1: mô hình ngược chiều (EV mô hình < 0) → C', lambda: T(_cp(evm=-0.02))=='C'),
 ('5','T1: không có sàn giá – giá 1,60 lệch 7,5 điểm → C+', lambda: T(_cp(odds=1.6,o2=2.3,evm=0.0,pf=0.55))=='C+'),
 ('24','Hệ số: derby ×1,15; trận quyết định ×1,10; phạm lỗi nhiều ×1,05; hết động lực ×0,92', lambda: '1.15' in _st24({'derby':True}) and '1.10' in _st24({'quyet_dinh':True}) and '1.05' in _st24({'nhieu_loi':True}) and '0.92' in _st24({'het_dong_luc':True})),
 ('14(8b)','Biên: 4/9 (44%, có 1 trận hoàn) → không hạ', lambda: T(_p8b())=='A'),
 ('14(2)','Biên: chênh đúng 150 Elo gốc → ghi lưu ý; 149 → không', lambda: any('14(2)' in n for n in _142(1850)['notes']) and not any('14(2)' in n for n in _142(1849)['notes'])),
 ('14(2)','Biên: đội NHÀ nhận chấp trước khách mạnh hơn đúng 150 Elo → lưu ý; 149 → không', lambda: any('14(2)' in n for n in G(bet(line=1.5,elo=(1500,1650),H=[_q(2,0,True)]*10,A=[_q(0,2,False)]*10))['notes']) and not any('14(2)' in n for n in G(bet(line=1.5,elo=(1500,1649),H=[_q(2,0,True)]*10,A=[_q(0,2,False)]*10))['notes'])),
 ('20(d)','Biên: khách chấp 1 thắng cách biệt 4/9 trận sân khách (44%) → hạ', lambda: T(_20d9())=='B'),
 ('20(d)','Nhà nhận chấp thua ≤ 1 bàn ở 70% trận sân nhà → điểm cộng; 6/9 (67%) → không', lambda: any('20(d)' in n for n in _20dn(7,10)['notes']) and not any('20(d)' in n for n in _20dn(6,9)['notes'])),
 ('8','Biên "B chờ giá": mẫu 65% + mô hình 58% → ghi đủ B chờ giá; 64,9% hoặc 57,9% → không', lambda: 'chờ giá' in str(st(bet(odds=None,ps=0.65,pm=0.58,ev=None,evm=None),'8')) and 'chờ giá' not in str(st(bet(odds=None,ps=0.649,pm=0.58,ev=None,evm=None),'8')) and 'chờ giá' not in str(st(bet(odds=None,ps=0.65,pm=0.579,ev=None,evm=None),'8'))),
 ('8','Biên C+: EV 2,01% → C+; 1,99% → C', lambda: T(bet(ev=0.0201,evm=0.01,psa=0.54))=='C+' and T(bet(ev=0.0199,evm=0.01,psa=0.54))=='C'),
]

def _khong_doc_tab_ket_qua():
    """Mục 0(k): bộ máy (rules/*.py trừ kiem_thu, model.py, corner_style.py, lineup.py) không đọc tab 'Tổng kết RR tuần'/'Kèo đã vào' (sheetId 204, 206)."""
    import glob,re
    D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    fs=[f for f in glob.glob(os.path.join(D,'rules','*.py')) if not f.endswith(('kiem_thu.py','doi_chieu.py'))]+[os.path.join(D,x) for x in ('model.py','corner_style.py','lineup.py')]
    for f in fs:
        s=open(f).read()
        if re.search(r"Tổng kết RR tuần|Kèo đã vào",s): return False
    from rules import a1_sync
    return not ({204,206}&set(a1_sync.TABS))
CASES+=[('0(k)','Bộ máy không đọc tab Tổng kết RR tuần / Kèo đã vào và hai tab này không nằm trong danh sách tab kèo của A1', _khong_doc_tab_ket_qua)]

def _w8():
    """Mục 8(b): ước tính = 40% mô hình (ở đúng giá) + 30% mẫu đã co + 30% công bằng; thiếu giá cửa kia 55% mô hình + 45% mẫu; mẫu đã co = (mẫu + công bằng)/2."""
    from model import evaluate,chc_eval
    H=[_q(2,1,True,cf=6,ca=3,cor=9,h1=4,cards=4)]*5+[_q(1,1,True,cf=5,ca=5,cor=10,h1=5,cards=3)]*5
    A=[_q(0,1,False,cf=4,ca=6,cor=10,h1=4,cards=5)]*5+[_q(2,2,False,cf=5,ca=5,cor=11,h1=5,cards=4)]*5
    kv,ev=evaluate(H,A,{'hc':(-0.5,1.95,1.95),'tot':(2.5,1.90,2.00),'cor':(9.5,1.85,None)},None,(1700,1650),(None,None),(None,None),1.0)
    ev['chc']=chc_eval(H,A,-1.5,1.90,1.90,kv)
    ok=0
    for mk,x in ev.items():
        for s in x['sides']:
            if not s['odds']: continue
            pmg=(s['evm']+1)/s['odds']
            if s['pf'] is not None:
                if abs(s['psa']-(s['ps']+s['pf'])/2)>1e-9: return False
                pe=0.4*pmg+0.3*s['psa']+0.3*s['pf']
            else: pe=0.55*pmg+0.45*s['psa']
            if abs(pe*s['odds']-1-s['ev'])>1e-9: return False
            ok+=1
    return ok>=6
def _n8(n): b=bet(ev=0.03,evm=0.01,psa=0.54); b['s']['n']=n; return T(b)
def _pri_goc():
    a=dict(bet(ev=0.10),t='B',mk='hc'); c=dict(bet('cor',line=9.5,ev=0.085),t='B')
    engine.rank({'m':[a,c]},{'m':'20:00'}); return c.get('pri')==1 and a.get('pri')==2
CASES+=[
 ('8','Trọng số ước tính 40/30/30 (thiếu giá cửa kia 55/45) và mẫu đã co = (mẫu + công bằng)/2 – đúng như A1 mục 8(b)', _w8),
 ('8','C+ cần mẫu ≥ 8 trận: 8 trận → C+; 7 trận → C', lambda: _n8(8)=='C+' and _n8(7)=='C'),
 ('8','Kết luận có tier cách cũ để so sánh (mục 8)', lambda: (lambda b:(engine.grade(b),b.get('t_old') in('A','B','C+','C'))[1])(bet())),
 ('9','Chọn Ưu tiên: kèo góc cùng tier, EV kém ≤ 2 điểm → xếp trên kèo bàn', _pri_goc),
]

# ---- MỤC 31: ĐỐI ĐẦU (chỉ ghi chú) ----
from rules import h2h as H2H
def _m(d,hid,hg,ag,comp='Premier League',kt='FT',**k):
    return dict(date=d,comp=comp,home_id=hid,away_id='2' if hid=='1' else '1',home='Nha' if hid=='1' else 'Khach',away='Khach' if hid=='1' else 'Nha',hg=hg,ag=ag,ket_thuc=kt,**k)
# Nhà (id 1) không thua khách trong 5 lần gần nhất; ở sân Nhà khách thua cả 3; tổng bàn T-X-T-X ở 4 trận gần nhất (mốc 2,5)
_DS=[_m('2026-05-01','1',2,1),_m('2025-12-01','2',1,1),_m('2025-05-01','1',3,0),_m('2024-12-01','2',0,1),_m('2024-05-01','1',2,0),
     _m('2023-01-01','2',1,1,comp='Club Friendlies'),_m('2019-01-01','2',3,0)]
_K='2026-12-04T19:00:00Z'
def _ds(): return H2H.loc([dict(q) for q in _DS],_K)
def _hh(**k):
    ds=_ds(); t=H2H.tom_tat(ds,'1','2','Nha','Khach',(None,None),2.5); return dict(ds=ds,th='1',co=t['co'],txt=t['txt'])
CASES+=[
 ('31','Lọc H2H: bỏ giao hữu, mới nhất trước, trận cũ hơn 5 năm chỉ tham khảo', lambda: (lambda d:[q['date'] for q in d]==['2026-05-01','2025-12-01','2025-05-01','2024-12-01','2024-05-01','2019-01-01'] and d[-1]['cu'] and not d[0]['cu'])(_ds())),
 ('31','% kèo hiện tại: Nhà −0,5 thắng 4/5 trận H2H 5 năm (80%), cùng sân 3/3 (100%)', lambda: H2H.ghi_keo('hc',-0.5,0,_ds(),'1')=='Mục 31: H2H 4/5 (80%) • cùng sân 3/3 (100%)'),
 ('31','% tính thắng nửa như mục 8a: Nhà −0,75 → 2 thắng + 2 thắng nửa = 3/5 (60%)', lambda: H2H.ghi_keo('hc',-0.75,0,_ds(),'1').startswith('Mục 31: H2H 3/5 (60%)')),
 ('31','Tài/Xỉu theo tỷ số FT: Tài 2,5 đạt 2/5 (40%)', lambda: H2H.ghi_keo('tot',2.5,0,_ds(),'1').startswith('Mục 31: H2H 2/5 (40%)')),
 ('31','Góc/thẻ không có số liệu từng trận → ghi chưa có số liệu', lambda: 'chưa có số liệu góc/thẻ' in H2H.ghi_keo('cor',9.5,0,_ds(),'1')),
 ('31','Cờ KHẮC TINH (Khach không thắng ≥ 4 lần liên tiếp) và DỚP SÂN NHÀ (≥ 3 lần) khi có ≥ 4 trận/5 năm', lambda: (lambda F:any(f.startswith('KHẮC TINH: Khach') for f in F) and any(f.startswith('DỚP SÂN NHÀ: Khach không thắng 3') for f in F))(H2H.co(_ds(),'1','2','Nha','Khach'))),
 ('31','Cờ XEN KẼ TÀI/XỈU: 4 lần gặp gần nhất T-X-T-X → theo cầu lần này Xỉu', lambda: any('XEN KẼ' in f and 'lần này Xỉu' in f for f in H2H.co(_ds(),'1','2','Nha','Khach',line_tot=2.5))),
 ('31','Cờ CẦU TÀI/XỈU: ≥ 80% trận cùng phía mốc; 3/5 (60%) → không cờ', lambda: any(f.startswith('CẦU XỈU') for f in H2H.co(_ds(),'1','2','Nha','Khach',line_tot=4.5)) and not any(f.startswith('CẦU') for f in H2H.co(_ds(),'1','2','Nha','Khach',line_tot=2.5))),
 ('31','Cờ ĐÁ TỆ KHI GẶP: Khach 10/15 điểm mà không thắng 4/4 lần gặp; 9/15 → không', lambda: any(f.startswith('ĐÁ TỆ KHI GẶP: Khach') for f in H2H.co(_ds(),'1','2','Nha','Khach',(None,10))) and not any('ĐÁ TỆ' in f for f in H2H.co(_ds(),'1','2','Nha','Khach',(None,9)))),
 ('31','Dưới 4 trận trong 5 năm → không gắn cờ; dưới 3 → H2H MỎNG', lambda: H2H.co(_ds()[:3],'1','2','Nha','Khach',(10,10),2.5)==[] and H2H.tom_tat(_ds()[:2],'1','2','Nha','Khach')['mong']),
 ('31','Trận hiệp phụ không tính %; trận luân lưu tính hòa', lambda: H2H.ty_le('hc',-0.5,0,[dict(_m('2026-01-01','1',2,1,kt='AET'),cu=False)],'1')==(None,None) and H2H.thb(_m('2026-01-01','1',2,1,kt='Pen'),'1')=='H'),
 ('31','Tóm tắt một dòng, không chứa từng trận và thêm TB khi có', lambda: H2H.tom_tat(_ds(),'1','2','Nha','Khach')['txt'].startswith('H2H 5 năm: 5 trận • Nha 4T-1H-0B • TB 2,2 bàn') and '01/05/2026' not in H2H.tom_tat(_ds(),'1','2','Nha','Khach')['txt']),
 ('31','Kèo góc chờ giá dùng cửa/mốc mô hình', lambda: 'theo mốc tham chiếu Xỉu 9,5' in H2H.ghi_buoc(dict(mk='cor',x=dict(line=9.5),s=dict(side=1,odds=None),h2h=_hh()))),
 ('31','Kèo thẻ và dừng sớm vẫn ghi kết quả H2H', lambda: bool(st(card(h2h=_hh()),'31')) and bool(st(bet(H=[_q(0,0,cor=None)]*10,h2h=_hh()),'31'))),
 ('31','Thị trường mới sử dụng số đo đã chuẩn hóa', lambda: 'H2H 1/1 (100%)' in H2H.ghi_keo('moi',2.5,0,[dict(_ds()[0],markets={'moi':3})],'1')),
 ('31','CHỈ GHI CHÚ: cờ đối đầu phản bác không hạ tier (A giữ A), ủng hộ không nâng (B giữ B); có bước 31 trong dòng kiểm', lambda: T(bet(side=1,line=-0.5,h2h=_hh()))==T(bet(side=1,line=-0.5)) and T(bet(h2h=_hh()))=='A' and T(bet(ev=0.06,evm=0.03,h2h=_hh()))=='B' and bool(st(bet(h2h=_hh()),'31'))),
 ('31','Không có dữ liệu đối đầu → vẫn ghi bước 31 (chưa có dữ liệu), tier không đổi', lambda: 'thiếu dữ liệu' in str(st(bet(),'31')) and T(bet())=='A'),
]

from rules.noi_dung import loi_keo,loi_trong_tai
from khuon.trinh_bay import chk

def _readback():
    h='Mục 31: H2H 4/5 (80%) • cùng sân 3/3 (100%)'
    av='Mục 22: A thiếu dữ liệu – FotMob chưa có xG mẫu | B thiếu dữ liệu – FotMob chưa có xG mẫu. Elo 1540–1490.\n'+h+'\nH2H 5 năm: 5 trận • Nha 4T-1H-0B\nMục 7: A thiếu dữ liệu – nguồn chưa công bố | B thiếu dữ liệu – nguồn chưa công bố\nMục 23: A nghỉ 6 ngày, kế tiếp J1 sau 7 ngày, BXH #1, mục tiêu đang dẫn đầu, (a) không, (b) không, (c) không | B thiếu dữ liệu – nguồn chưa có lịch'
    ay='Mục 25: Elo 1540–1490 • '+h+chk([('7','thiếu dữ liệu',None),('23','thiếu dữ liệu',None),('27','thiếu dữ liệu',None),('31','chỉ ghi chú',None)])
    return dict(mk='hc',asy=['',1.9,'',av,'C','Pinnacle 2026-12-04T05:30:01Z • https://www.fotmob.com/match/5803685',ay],mid='PL5803685',t='C',steps=[('7','thiếu dữ liệu',None),('23','thiếu dữ liệu',None),('27','thiếu dữ liệu',None),('31','chỉ ghi chú',None),('9','ngoài tiêu chí xếp hạng',None)],fotmob={'source':'FotMob trang công khai','api':'401','url':'https://www.fotmob.com/match/5803685','checked_utc':'2026-12-04T05:44:21Z'},bk='A: chưa đủ dữ liệu – chưa có hồ sơ | B: chưa đủ dữ liệu – chưa có hồ sơ')

CASES+=[
 ('0','Các mục 7, 23, 27 có lý do thiếu dữ liệu và trạng thái đúng',lambda: not loi_keo({200:_readback()})),
 ('7','Thiếu khối lực lượng bị báo lỗi',lambda: (lambda d: (d['asy'].__setitem__(3,d['asy'][3].replace('Mục 7:','')),any('mục 7' in e for e in loi_keo({200:d})))[1])(_readback())),
 ('23','Thiếu khối lịch bị báo lỗi',lambda: (lambda d: (d['asy'].__setitem__(3,d['asy'][3].replace('Mục 23:','')),any('mục 23' in e for e in loi_keo({200:d})))[1])(_readback())),
 ('27','BK mất lý do hoặc để trống bị báo lỗi',lambda: any('mục 27' in e for e in loi_keo({200:dict(_readback(),bk='chưa có')}))),
 ('31','AV/AY sai khác bị báo lỗi',lambda: (lambda d:(d['asy'].__setitem__(6,d['asy'][6].replace('4/5 (80%)','2/5 (40%)')),any('AV/AY' in e for e in loi_keo({200:d})))[1])(_readback())),
 ('4','Trọng tài chưa công bố chỉ đạt khi có lý do',lambda: bool(loi_trong_tai(['A – B'],[])) and not loi_trong_tai(['A – B'],[[1,'12:00 • A – B','Chưa công bố','–','','','','','','CHỜ CÔNG BỐ','thiếu dữ liệu – trang trận để trống']]) and bool(loi_trong_tai(['A – B'],[[1,'12:00 • A – B','Chưa công bố','FotMob','','','','','','CHỜ CÔNG BỐ','thiếu dữ liệu – trang trận để trống']]))),
]

from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from urllib.error import HTTPError
from khuon import fotmob as FM, nap
from khuon.giai import ten_mau
from khuon.chot import tran_cung_khung
from khuon.ke_hoach import addr,changes,simulate
from khuon.ket_qua import ket_qua_keo,grp,bang_rr,hieu_chuan
from rules.noi_dung import loi_hien_thi
from khuon.phong_do import dong_trong_tai,thanh_tich
from khuon.trinh_bay import moc_hien_thi,reason_c
from model import evaluate


def _fm_401():
    attempted=[]
    def request(path):
        attempted.append(path)
        if path.startswith('/api/'):
            raise HTTPError(path,401,'Unauthorized',{},None)
        mid=5803685 if path.endswith('5803685') else 12
        return '<script id="__NEXT_DATA__">'+__import__('json').dumps({
            'props':{'pageProps':{'general':{'matchId':mid},'content':{}}}})+'</script>'
    with TemporaryDirectory() as directory, patch.object(FM,'D',directory), patch.object(FM,'_download',request):
        current=FM.tran(5803685,False)
        try:
            FM.tran(5803686,False)
        except RuntimeError:
            rejected=True
        else:
            rejected=False
        FM.tran(5803685,False)
        return rejected and len(attempted)==4 and current['_fotmob']['api']=='401'


def _source_keeps_fotmob():
    fixture={'content':{},'header':{'status':{'numberOfHomeRedCards':0,'numberOfAwayRedCards':0}},
             '_fotmob':{'source':'FotMob trang công khai'}}
    with patch('khuon.nap.stats_of',side_effect=[{'corners':[2,5],'expected_goals':[0.4,1.3]},{}]), \
            patch('khuon.nap_espn.goc_the',return_value=({'h1':4,'cf_ca':[11,11],'yellow_cards':[2,3]},'ESPN trận 3')) as espn:
        values,source=nap.thong_ke_mau(fixture,'J1 League')
    return ('cf_ca' not in espn.call_args.args[2] and values['cf_ca']==(2,5)
            and values['h1']==4 and values['xg']==(.4,1.3) and values['red_cards']==(0,0)
            and 'ESPN trận 3' in source['h1'] and 'FotMob' in source['cf_ca'])


def _aet_90():
    def g(minute,score): return {'type':'Goal','time':minute,'newScore':score}
    events=[g(38,[1,0]),g(90,[1,1]),{'type':'Half','time':90},g(91,[2,1])]
    p={'content':{'matchFacts':{'events':{'events':events}}}}
    q=dict(_ds()[0],hg=2,ag=1,ket_thuc='AET',score90=nap.ty_so_ky(p,90))
    return H2H.tinh_duoc(q) and H2H.thb(q,'1')=='H' and H2H.gia_tri('tot',q,'1')==2


def _official_contra():
    b=bet(lineup=({'att':(.88,False),'def':(1,False)},{'att':(1,False),'def':(1,False)}),
          lineup_official=True)
    b.update(engine.grade(b)); engine.rank({'x':[b]},{'x':'12:00'})
    return b['t']=='B' and not b.get('pri') and not b.get('top')


def _chot_phai_co_du_lieu():
    b=bet(chot=True); b.update(engine.grade(b))
    engine.rank({'x':[b]},{'x':'12:00'})
    return b['t']=='A' and not b.get('pri') and 'mục 26(e)' in b['rank_reason']


def _rr_ket_qua():
    bet0=dict(mk='hc',line=-.75,side=0,odds=2,chot=True,ev=.05,t='B')   # tier B = 1R (mục 17)
    row=ket_qua_keo(bet0,{'ft':(1,0),'ht':None,'stats':{},'source':{}})
    missing=ket_qua_keo(dict(bet0,mk='h1'),{'ft':(1,0),'ht':None,'stats':{},'source':{}})
    return row['res']=='Thắng nửa' and grp([row,missing])['ky_vong']==.05 and missing['res']=='Chờ số liệu'


def _xg_tier():
    rows=[_q(2,0)]*6+[ _q(1,0)]*4
    away=[_q(0,1,False)]*10
    od={'hc':(-1,1.9,2)}
    _,before=evaluate(rows,away,od)
    _,after=evaluate(rows,away,od,xg=({'n':6,'xgf':1,'xga':1},{'n':6,'xgf':1,'xga':1}))
    return before['hc']['sides'][0]['ev']>after['hc']['sides'][0]['ev']


def _rota_case():
    a=lambda day,comp,lid,finished: {'status':{'utcTime':f'2026-12-{day:02d}T09:00:00Z','finished':finished},
                                          'tournament':{'name':comp,'leagueId':lid},'opponent':{'name':'B'}}
    r=nap.lich([a(1,'AFC Champions League Two',9469,True),a(6,'Cup',9011,False),a(7,'J. League',223,False)],
               '2026-12-04T09:00:00Z','A',lambda f:(1900,'Elo'))
    return r['tired'] and r['rot'] and r['rest']==3 and '07/12' in r['next']


def _false_check_style():
    b=bet('cor',line=10.5,cs={'m':{}},flags=['bất lợi Tài'])
    out=engine.grade(b)
    return out['t']=='A' and '28 thiếu dữ liệu' in chk(out['steps']) and '28 ✓' not in chk(out['steps'])


def _no_prior_ranking():
    b=bet('hc',chot=True)
    b.update(engine.grade(b))
    engine.rank({'m':[b]},{'m':'12:00'})
    return '9'==b['steps'][-1][0] and '26(e)' in b['steps'][-1][1]


def _gamba_corr():
    d=bet('hc',line=0.25,side=0)
    u=bet('tot',side=1,line=2.75)
    for b in (d,u): b.update(engine.grade(b))
    engine.rank({'x':[d,u]},{'x':'12:00'})
    return all(any('14(3)' in n for n in b['notes']) for b in (d,u))


def _uy_tin_football_ref():
    m={'ref':None,'gio':'16:30','lab':'Nha – Khach','nguon_tran':'FotMob trang công khai'}
    row=dong_trong_tai(m,'J1',1)
    return row[9]=='CHỜ CÔNG BỐ' and '29(g)' in row[10] and not loi_trong_tai([m['lab']],[row])


CASES += [
 ('2','C02.2/C11.1: API 401 dùng __NEXT_DATA__, từ chối ID khác, tái dùng cache',_fm_401),
 ('2','C02.1–2: ESPN chỉ bù dữ liệu H1/thẻ thiếu, giữ góc FT và xG FotMob',_source_keeps_fotmob),
 ('2','C02.1: Mẫu H1 bù độc lập, trận cúp chỉ bù ô thiếu',
    lambda: nap.bo_mau([{'mid':1,'h1':2},{'mid':2,'h1':None}],[{'mid':3,'h1':3}],'h1')[-1]['mid']==3),
 ('1','C01.1: ACL Two và Elite East là hai nhãn riêng',lambda:
    ten_mau({'name':'AFC Champions League Two'})=='ACL Two' and ten_mau({'name':'AFC Champions League Elite East'})=='ACL Elite'),
 ('3','C03.1/C20.1: TB ghi đúng số quan sát và T–H–B theo từng sân',
    lambda: thanh_tich([_q(1,0),_q(2,2),_q(0,2)])=='3 trận, 1T-1H-1B, bàn ghi/lọt 3–4'),
 ('4','C04.1/C04.2: Khối trọng tài J1 có nguồn/lý do và nhãn đúng',_uy_tin_football_ref),
 ('7','C07.1: Án Yuta Arai đi vào lực lượng Tokyo Verdy đúng ngày',
    lambda: 'Yuta Arai' in nap.luc_luong({},None,nap._extra(nap.nguon_bo_sung()['J1']['2026-12-05'],'Tokyo Verdy'))['txt']),
 ('9','C00.2/C09.1: Lý do xếp hạng nằm sau mục 31, chốt thiếu kiểm tra kép ghi lý do',_no_prior_ranking),
 ('9','C09.2: Một trận yêu cầu chốt kéo cả khung vào một lần xếp TOP',
    lambda: tran_cung_khung([dict(tab='J1',mk='hc',time='12:00',lab=n+' (Nhà) – X (Khách)') for n in ('A','B')],[('J1','B')])=={'J1':{'A','B'}}),
 ('10','C10.2: Mốc nguyên một số lẻ, ¼ giữ đúng hai, EV dương không ghi EV thấp sai',
    lambda: moc_hien_thi(-1)=='-1,0' and moc_hien_thi(-.75)=='-0,75' and
    'EV dưới' not in reason_c(dict(bet(ev=.063,psa=.51),steps=[]))),
 ('13','C13.1/C26.1/C30.4: Kèo ¼ dùng đúng giá chốt, giữ EV và lý do chờ riêng',_rr_ket_qua),
 ('14(2)','C14.2: Giá chờ và cửa không được chấp đều không gắn cảnh báo Elo',
    lambda: not any('14(2)' in n for b in (bet(line=0,elo=(1900,1550),side=1),bet(line=-1,elo=(1900,1550),side=1,odds=None)) for n in G(b)['notes'])),
 ('14(3)','C14.3: Hai ưu tiên cửa dưới nhận chấp và Xỉu phải ghi tương quan',_gamba_corr),
 ('17','C17.6/C17.7: Bản thiếu nhãn và tiêu đề RR có lỗi xác định theo ô',
    lambda: not changes({'AQ1':'1','AT1':1.9},{'AQ1':1,'AT1':1.9}) and simulate({'AT1':1.9},[{'cell':'AT1','value':''}])['AT1']==''),
    # Chốt 05/12 12:00: kế hoạch chay.py có mục ghi chú 9(g) {field:'note'} ở cột A → không được tính là ô giá trị.
 ('17','C17.8: Mục ghi chú 9(g) trong kế hoạch không bị tính là ô giá trị (A66 chốt J1 05/12)',
    lambda: list(__import__('khuon.ke_hoach',fromlist=['o_gia_tri']).o_gia_tri(
        [{'cell':"'J1 League'!AT210",'value':1.9},{'tab':'J1 League','cell':'A66','field':'note','value':'Thay đổi tier'}]))
        ==[('J1 League','AT210',1.9)]),
 ('22','C22.1: Kashiwa thiếu đường xG, mô hình nhận xG làm đổi EV khi giữ odds',_xg_tier),
 ('23','C23.1: Tính đúng nghỉ và xoay tua từ lịch, bỏ cúp quốc nội',_rota_case),
 ('26','C26.3: Ưu tiên lúc chốt thiếu xác minh đội hình hoặc giá bị chặn',_chot_phai_co_du_lieu),
 ('27','C27.3: XI chính thức phản bác hạ đúng 1 bậc và bỏ Ưu tiên/TOP dù còn B',_official_contra),
 ('28','C28.1/C28.2: Hồ sơ lối đá thiếu không được kết luận trung tính hay ✓',_false_check_style),
 ('31','C31.1: Tỷ số hiệp phụ có dữ liệu 90 phút, tính đúng bàn bù giờ',_aet_90),
 ('31','C31.1: Trận cùng ngày đã kết thúc trước giờ xét được giữ, tập rỗng ghi H2H MỎNG',
    lambda: bool(H2H.loc([dict(_ds()[0],date='2026-12-04',kick='2026-12-04T00:00:00Z')],'2026-12-04T09:30:00Z')) and
    'H2H MỎNG' in H2H.tom_tat([],'1','2','Nha','Khach')['txt']),
 ('0','C00.2/C02.2: Truy nguồn FotMob thật trên AX, không chấp nhận chỉ điền nhãn',
    lambda: any('đã thử FotMob' in e for e in loi_keo({200:dict(_readback(),fotmob={})}))),
]


def _a1_six_tabs():
    from rules.a1_sync import ke_hoach_ghi,TABS,text,version
    all_tabs=ke_hoach_ghi()
    return ({entry['sheetId']:entry['tab'] for entry in all_tabs}==TABS
            and all(e['cell']=='A1' and e['value']==text() and
                    e['metadata']['quy_chuan_a1']==version() and len(e['requests'])==2 for e in all_tabs))


def _rr_ready():
    o={'mk':'hc','odds':2,'evm':0.1,'psa':0.6,'pf':0.5,'rr':1,'res':'Thắng','ev':0.05,'pe':0.525}
    g=grp([o]); calibration=hieu_chuan([o])
    tab=bang_rr('2026-12-04',{'Ưu tiên':g},calibration,['truy nguyên'])
    return abs(g['chenh']-.95)<1e-10 and abs(calibration['thị trường']['brier']-.25)<1e-10 and tab[-1][-1]=='Chờ xác minh nguyên nhân'


CASES += [
 ('0','C00.1/C00.3: kế hoạch có đúng ghi chú và metadata A1 cho mọi tab kèo (9 tab)',_a1_six_tabs),
 ('6','C06.1/C17.6: thiếu T−20, thiếu tên khối RR hoặc sai thứ tự hiển thị bị báo lỗi',
    lambda: any('L3' in e for e in loi_hien_thi({'L3':'cập nhật 1 giờ'})) and
    any('A5' in e and 'BẢNG RR' in e for e in loi_hien_thi({'A5':'Nhóm (1R/kèo)'}))),
 ('16','C16.2: chưa có đối chứng giá, đã kiểm khía cạnh số nhưng không hiện ✓',
    lambda: '16 thiếu dữ liệu' in chk(st(bet(fotmob={'api':'401'}),'16'))),
 ('18','C18.1/C18.2/C26.2: báo RR theo nhóm, Brier và trạng thái truy nguyên cho luồng ghi',_rr_ready),
 ('26','C26.1: nhóm không có EV chốt ghi thiếu, không gộp lẫn mẫu số',
    lambda: grp([{'rr':.5,'res':'Thắng nửa','pe':None,'ev':None}])['z'] is None),
 ('27','C27.3: đối chiếu XI vào/ra so lượt trước, tính lại số trùng',
    lambda: 'khớp mô phỏng 1/11 (9%), vào Á, ra C' in __import__('khuon.trinh_bay',fromlist=['doi_chieu_xi'])
       .doi_chieu_xi({'mine':['A','C'],'fm_names':['A','Á'],'agree':0})),
]


def _j1_l5_dai():
    from khuon import hien_thi as H
    from khuon.giai import GIAI
    cf=GIAI['J1']
    return [H._j1_loc(cf['cot'],cf[k],H.J1_HET) for k in ('vung_phong_do','vung_trong_tai')]


def _fixture_cong():
    from datetime import date,timedelta
    from khuon.giai import GIAI
    from khuon import nguon as NG

    ngay=date(2026,12,4)
    ser=(ngay-date(1899,12,30)).days
    match='A (Nhà) – B (Khách)'
    tab='J1 League'
    sheet={}
    engine=[]
    plan=[]
    before=[]
    base=_readback()
    for row,mk in enumerate(GIAI['J1']['tt'],200):
        d=copy.deepcopy(base)
        d['steps']=[('6','chưa có giá',None),('15','chỉ 7 trận đủ số liệu','C'),
                    ('7','thiếu dữ liệu',None),('23','thiếu dữ liệu',None),
                    ('27','thiếu dữ liệu',None),('31','chỉ ghi chú',None),
                    ('9','ngoài tiêu chí xếp hạng',None)]
        d['asy'][1]=''
        d['asy'][3]=d['asy'][3].replace('cùng sân 3/3 (100%)','cùng sân 3/3 (100%) (theo mốc tham chiếu)')
        conclusion='Mục 25: Elo 1540–1490 • Mục 31: H2H 4/5 (80%) • cùng sân 3/3 (100%) (theo mốc tham chiếu)'
        if mk=='h1':
            conclusion+=' • chờ số liệu góc H1'
        d['nguon_muc']={k:NG.report(NG.chain(k,mk)) for k in NG.REQUIRED[mk]['phan_tich']}
        conclusion+=' • '+NG.reason(mk,'phan_tich',d['nguon_muc'])
        d['asy'][6]=conclusion+' • C • không vào'+chk(d['steps'])
        d.update(mid='J1-fixture',mk=mk,lab=match,ser=ser,odl=[ser,'12:00',f'12:00 • {match}',mk]+['']*5)
        d['bl']='thiếu dữ liệu – FotMob chưa có thống kê lối đá' if mk in ('h1','cor','chc') else ''
        d['bk']=d['bk'] if mk=='hc' else ''
        sheet[str(row)]=d
        engine.append(dict(d,tab='J1',row=row,time='12:00',odds=None,line=None,n_h1=[7,7] if mk=='h1' else None))
        for first,last,values in (('AQ','AY',[ser,match]+d['asy']),
                                  ('BB','BJ',d['odl']),('BK','BL',[d['bk'],d['bl']])):
            span=f"'{tab}'!{first}{row}:{last}{row}"
            before.append(dict(range=span,values=[]))
            plan.append(dict(range=span,values=[values]))
    form=[]
    for name in ('A','B'):
        label=f'{name} • {match}'
        for i in range(1,11):
            stamp=(ngay-timedelta(days=i)).strftime('%d/%m/%Y')
            comp='ACL Elite' if i==1 else 'J1 League'
            src='xG thiếu – chưa công bố • góc H1 thiếu – chưa công bố'
            form.append([ser,label,stamp,f'Đội {i}','Nhà',comp,'Thắng','1–0','2–0',
                         *([3,4,7] if i<=7 else ['','',7]),4,3,1,2,3,0,0,3,50,
                         '8–6','5–4','4–3','3–2',src])
        form.append([ser,label,'TB 10 trận','','','sân nhà: 10 trận','10T','1–0','2–0',3,4,7,4,3,1,2,
                     3,0,0,3,50,'8–6','5–4','4–3','3–2',
                     'Góc H1 7/10; H2 7/10 • xG thiếu – chưa công bố (0/10 trận)'])
    ref=[ser,f'12:00 • {match}','Chưa công bố','–','','','','','','CHỜ CÔNG BỐ',
         'thiếu dữ liệu – nguồn chưa công bố trọng tài']
    for span,rows in (('BP2600:CO2621',form),('BP2530:BZ2530',[ref])):
        before.append(dict(range=f"'{tab}'!{span}",values=[]))
        plan.append(dict(range=f"'{tab}'!{span}",values=rows))
    # Khung hiển thị J1 (tổng quát theo ISNUMBER($B$1)) – cổng C17.8 bắt buộc có bản đọc công thức hàng 1–5.
    hang=[['']*12 for _ in range(5)]
    hang[1][0]='Mẫu 10 trận gần nhất (VĐQG + cúp châu lục)'; hang[2][0]='Tier theo mục 8 • C+'
    hang[0][11]='PHONG ĐỘ (VĐQG + cúp châu lục)'; hang[2][11]='Mẫu 10 trận VĐQG + cúp châu lục • Chốt 20 phút trước giờ đá'
    before.append(dict(range=f"'{tab}'!A1:L5",values=hang,
                       formulas=dict({c:'=IF(ISNUMBER($B$1);"khung";"")' for c in ('I1','I2','J2','I4','J4','I5')},
                                     I3='=IF(ISNUMBER($B$1);"Chốt giá và đội hình 20 phút trước giờ đá";"")',
                                     A5='=IF(ISNUMBER($B$1);"DANH SÁCH KÈO|NHẬN ĐỊNH & TIER|TOP 1|ƯU TIÊN MỖI TRẬN|'
                                        'KẾT QUẢ CÁC TRẬN|BẢNG RR THEO NHÓM|KÈO ĐỔI TIER A/B LÚC CHỐT T−20 (mục 35)|Tier C+|$AQ$150:$AQ$2199";"")',
                                     L5='=IF(ISNUMBER($B$1);"'+'|'.join(_j1_l5_dai())+'|TRỌNG TÀI CÁC TRẬN";"")')))
    return ngay,engine,{'J1':sheet},before,plan


def _ca_cong(kind):
    from contextlib import redirect_stderr,redirect_stdout
    from io import StringIO
    from rules import cong_chan

    ngay,engine,payload,before,plan=_fixture_cong()
    d=payload['J1']['200']
    ay=plan[0]['values'][0]
    expected=None
    if kind=='missing':
        d['asy'][3]=ay[5]=d['asy'][3].split('\nMục 23:')[0]
        expected='mục 23'
    elif kind=='check':
        d['steps'][2]=('7','đã ghi lực lượng',None)
        d['asy'][6]=ay[8]=d['asy'][6].replace('7 thiếu dữ liệu','7 ✓')
        expected='mục 7'
    elif kind=='401':
        trace=d['fotmob']
        d['asy'][5]=ay[7]=d['asy'][5].replace(trace['url'],'https://www.fotmob.com/api/data/matchDetails?matchId=5803685')
        trace.update(source='FotMob API',url=d['asy'][5].split(' • ')[-1])
        expected='trang công khai'
    stream=StringIO()
    # A1 gọi chính bộ ca này. Chỉ ngắt lời gọi lồng của kiem_thu, giữ kiểm A1 và các bước khác.
    with TemporaryDirectory() as tmp, redirect_stdout(stream), redirect_stderr(stream), \
            patch('rules.kiem_thu.run',return_value=(0,[])), patch.dict(os.environ,{'A1_META':'','A1_NOTES':''}):
        out=Path(tmp)/'ke_hoach_ghi_thu.json'
        meta=Path(tmp)/'a1.json'
        cong_chan.ghi(meta,{str(sid):registry.A1_VERSION for sid in cong_chan.a1_sync.TABS})
        try:
            cong_chan.xuat(out,ngay,engine,payload,before,plan,giai=['J1'],meta=meta)
        except SystemExit as exc:
            if expected and exc.code==1 and not out.exists() and expected in stream.getvalue():
                return True
            raise AssertionError(stream.getvalue()) from exc
        return expected is None and out.exists() and cong_chan.doc(out)==cong_chan.ke_hoach_o(plan)


CASES += [
    ('0','Cổng thiếu mục bắt buộc phải chặn và không có kế hoạch',lambda: _ca_cong('missing')),
    ('0','Cổng đủ dữ liệu và lý do thiếu hợp lệ thì xuất đúng kế hoạch',lambda: _ca_cong('pass')),
    ('0','Cổng chặn dấu ✓ khi không có dữ liệu',lambda: _ca_cong('check')),
    ('0','Cổng chặn FotMob API 401 khi chưa thử trang công khai',lambda: _ca_cong('401')),
]


def _ca_so_sheet():
    from rules import audit
    return (audit._so(['0','Tokyo','1,909'])==audit._so(['0,0','Tokyo',1.909])
            and audit._so('3')==audit._so('3,0') and audit._so('0,25')!=audit._so('0,5')
            and audit._so('-1')==audit._so('-1,0') and audit._so('Tài')!=audit._so('Xỉu'))
def _ca_a1_requests_mang():
    import json
    from rules import a1_sync
    kh=json.loads(json.dumps(a1_sync.ke_hoach_ghi(),ensure_ascii=False))
    return all(isinstance(e['requests'],list) and isinstance(e['requests'][0],dict) for e in kh)

CASES += [
    ('0','Audit so ô theo giá trị: Sheet đổi "0,0" thành 0 không phải lệch, mốc khác nhau vẫn lệch',_ca_so_sheet),
    ('0','Kế hoạch A1 xuất JSON có requests là MẢNG đối tượng, không phải chuỗi',_ca_a1_requests_mang),
]


def _ca13_a1():
    from rules import a1_sync, audit, cong_chan
    day,engine,payload,before,plan=_fixture_cong()
    with patch.dict(os.environ,{'A1_META':'','A1_NOTES':''}),             patch('rules.kiem_thu.run',return_value=(0,[])), TemporaryDirectory() as tmp:
        errors=cong_chan.kiem(day,engine,payload,before,plan,giai=['J1'])
        if not any('THIẾU MÃ A1' in e for e in errors):
            return False
        try:
            audit.kiem(payload,payload)
        except a1_sync.Lech:
            pass
        else:
            return False
        meta=Path(tmp)/'a1.json'
        cong_chan.ghi(meta,{'207':registry.A1_VERSION})
        return any('Champions League' in e for e in cong_chan.kiem(
                   day,engine,payload,before,plan,giai=['J1'],meta=meta))


def _ca13_writer():
    import subprocess
    from rules import cong_chan
    from tools.ghi_sheet_sa import doc_ke_hoach
    day,engine,payload,before,plan=_fixture_cong()
    with TemporaryDirectory() as tmp, patch('rules.kiem_thu.run',return_value=(0,[])):
        folder=Path(tmp)
        output=folder/'plan.json'
        meta=folder/'a1.json'
        cong_chan.ghi(meta,{str(sid):registry.A1_VERSION for sid in cong_chan.a1_sync.TABS})
        with patch('builtins.print'):
            count=cong_chan.xuat(output,day,engine,payload,before,plan,giai=['J1'],meta=meta)
        cmd=[sys.executable,'-B',str(Path(__file__).resolve().parents[1]/'tools/ghi_sheet_sa.py')]
        dry=subprocess.run([*cmd,str(output)],capture_output=True,text=True)
        blockfile=folder/'blocks.json'
        cong_chan.ghi(blockfile,plan)
        values,_,_=doc_ke_hoach([blockfile])
        bad=folder/'bad.json'
        cong_chan.ghi(bad,[{'typo':'AQ200'}])
        empty=folder/'empty.json'
        cong_chan.ghi(empty,[])
        def run(*args):
            return subprocess.run([*cmd,*map(str,args)],capture_output=True,text=True)
        return (dry.returncode==0 and f'Ô giá trị: {count} |' in dry.stdout
                and len(values)==count and run(bad).returncode!=0 and run(empty).returncode!=0
                and run(empty,'--cho-phep-rong').returncode==0
                and 'trùng' in run(output,blockfile).stderr)


def _ca13_doc_lai():
    from urllib.parse import urlencode
    from tools import ghi_sheet_sa as writer
    from khuon.ke_hoach import dia_chi

    ranges = [dia_chi("Ngoại hạng Anh", f'BZ{row}') for row in range(1, 501)]
    ranges += [dia_chi("Đội 'A'", 'A1'), dia_chi('Bundesliga', 'B1')]
    calls = []

    def fake_goi(token, method, path, *, params):
        url = writer.API + writer.SHEET_ID + path + '?' + urlencode(params, doseq=True)
        part = params['ranges']
        assert method == 'GET' and path == '/values:batchGet' and len(url) <= 7800
        kind = params['valueRenderOption']
        calls.append((kind, part))
        values = [['1,25']] if kind == 'FORMATTED_VALUE' else [['=5/4']]
        return {'valueRanges': [
            {'range': cell, 'values': values} if cell == ranges[0]
            else {'range': cell, 'values': [[]]} if cell == ranges[-1] else {'range': cell}
            for cell in part
        ]}

    with patch.object(writer, 'goi', side_effect=fake_goi):
        observed = writer.doc_lai('offline', iter(ranges))
    formatted = [part for kind, part in calls if kind == 'FORMATTED_VALUE']
    formulas = [part for kind, part in calls if kind == 'FORMULA']
    return (len(formatted) > 1 and formatted == formulas
            and [cell for part in formatted for cell in part] == ranges
            and list(observed) == ranges
            and observed[ranges[0]] == {'value': '1,25', 'formula': '=5/4'}
            and all(observed[cell] == {'value': '', 'formula': ''} for cell in ranges[1:]))


def _ca13_dong():
    from khuon.giai import GIAI
    from khuon.dinh_danh import dong_keo
    from rules.cong_chan import khoi_bo_sung, _loi_dong_thua
    from datetime import date
    col=GIAI['CL']['cot']
    if (col['ngay'],col['loi_da'],col['khoi'],col['het_phong_do'])!=('AN','BI','BM','CL'):
        return False
    label='FC Augsburg (Nhà) – Mainz (Khách)'
    data={'AN219':46362,'AO219':'Augsburg (Nhà) – Mainz (Khách)','BB219':'Chấp góc FT'}
    if dong_keo(data,col,46362,label,['chc'],[(200,249)],set())!={'chc':219}:
        return False
    data.update(AN359=46362,AO359=label,BB359='chc')
    if not _loi_dong_thua({'Champions League':data},date(2026,12,6),{'CL':{'219':dict(lab=label,mk='chc')}}):
        return False
    old=[46362,'FC Augsburg • '+label,'TB 0 trận']+['']*23
    new=[46362,'Augsburg • '+label,'TB 0 trận']+['']*23
    read=[dict(range=f"'Bundesliga'!BP{r}:CO{r}",values=[data])
          for r,data in ((2801,old),(2810,new),(2410,new))]
    plan=khoi_bo_sung(read,{'BL':[new]},{'BL':[]})   # 2410 ngoài dải khung đọc → không dùng
    return [x['range'] for x in plan]==["'Bundesliga'!BP2810:CO2810"]


def _ca13_luc_luong():
    from khuon.nap import luc_luong
    lineup={'lineupType':'lastStarting11','homeTeam':{'id':17,'unavailable':[
        {'name':'João Silva','unavailability':{'type':'injury'}},
        {'name':'Omar','unavailability':{'type':'suspension','expectedReturn':'09/12'}}],
        'starters':[{'name':str(i)} for i in range(11)]}}
    extra={'players':[dict(name='Joao Silva',status='in',reason='injury',source='CLB'),
                      dict(name='Kai',status='out',reason='injury',source='CLB'),
                      dict(name='Ben',status='in',reason='injury',source='CLB')]}
    evidence=luc_luong(dict(content=dict(lineup=lineup)),17,extra)
    return (evidence['du_luc_luong'] and not evidence['du'] and not evidence['xi'] and 'XI trận trước' in evidence['txt']
            and [r['name'] for r in evidence['players']['unknown']]==['João Silva']
            and sorted(r['name'] for r in evidence['players']['out'])==['Kai','Omar']
            and [r['name'] for r in evidence['players']['in']]==['Ben']
            and 'Omar (09/12)' in evidence['txt']
            and next(r for r in evidence['players']['out'] if r['name']=='Omar')['evidence'][0]['expected_return']=='09/12'
            and len(evidence['players']['unknown'][0]['evidence'])==2)


def _ca13_dong_luc():
    from khuon.nap import dong_luc
    league={'table':[{'data':{'leagueId':47,'leagueName':'PL','pageUrl':'/leagues/47/table/x',
              'table':{'all':[{'id':1,'idx':1,'pts':24},{'id':2,'idx':2,'pts':21},{'id':3,'idx':3,'pts':15}]},
              'legend':[{'tKey':'championsleague','indices':[0]},{'tKey':'relegation','indices':[2]}]}}]}
    a=dong_luc(league,2,{})
    c=dong_luc(league,2,dict(goal='đua suất châu Âu',sources=['CLB']))
    return (a['goal_source'].endswith('/47/table/x') and not a['goal_confirmed']
            and '-3 điểm so với mốc suất' in a['goal'] and c['goal_confirmed'] and c['goal_source']=='CLB')


def _ca13_h2h_pen():
    from khuon import nap, fotmob
    md={'content':{'h2h':{'matches':[dict(matchUrl=url,home=dict(id=1,name='A'),away=dict(id=2,name='B'),
               league=dict(name='FA Cup'),status=dict(utcTime=f'2026-01-0{i}T13:00:00Z',finished=True,
               scoreStr='4 - 2',reason={'short':k})) for i,url,k in (
                   (1,'/matches/a-v-b/abcd#802','AET'),(2,'/match/803','Pen'),
                   (3,'/api/data/matchDetails?matchId=804','AET'))]}}}
    def detail(fid,_):
        if fid=='804':
            return dict(content={})
        return dict(content={},header=dict(status={'scoreAfter90':'1 - 1'}))
    rows=nap.doi_dau(md,'2026-12-06T20:00:00Z',1,2,tai_tran=detail)
    return ([q['fid'] for q in rows]==['804','803','802'] and 'thieu_90' in rows[0]
            and H2H.gia_tri('tot',rows[0],1) is None and H2H.gia_tri('hc',rows[1],1)==0
            and H2H.gia_tri('tot',rows[2],1)==2 and fotmob.match_id('/matches/a/any#123')=='123')


def _ca13_mau():
    from khuon.nap import giai_quoc_noi
    from khuon.giai import ten_mau
    team={'details':dict(id=9,country='SUI',primaryLeagueId=432)}
    league={'details':dict(country='SUI',name='Super League',tier=1),
            'table':[{'data':dict(ccode='SUI',table={'all':[dict(id=9)]})}]}
    with patch('khuon.fotmob.giai',return_value=league):
        top=giai_quoc_noi(team)
        league['details']['tier']=2
        lower=giai_quoc_noi(team)
    return (not lower and ten_mau(dict(leagueId=432),top)=='VĐQG FotMob: Super League'
            and all(ten_mau(dict(leagueId=i)) for i in (262,71,118))
            and ten_mau(dict(name='Champions League Qualification'))=='UEFA Champions League'
            and ten_mau(dict(name='Europa League Qualification'))=='UEFA Europa League'
            and ten_mau(dict(name='Swiss Cup',leagueId=433),top) is None)


def _ca13_muc15():
    from khuon.kiem_du import kiem
    from rules.cong_chan import _mo_phong
    bad_h1=bet('h1',H=[dict(_q(1,0),h1=None)]*3+[_q(1,0)]*7)
    if T(bad_h1)!='C' or any(T(bet(mk,n_ft=(7,10)))!='C' for mk in ('hc','tot','cor','h1','chc')):
        return False
    day,engine,payload,before,plan=_fixture_cong()
    sim,_=_mo_phong(before,plan,day,payload)
    h1=next(b for b in engine if b['mk']=='h1')
    h1.update(odds=1.9,line=3.5)   # 08/12: thiếu mẫu vẫn được ghi giá người dùng, chỉ bắt buộc tier C
    giu_gia=[e for e in kiem(payload,sim,['J1'],engine=engine) if 'dưới 8 mẫu' in e]
    d=sim['keo']['J1'].get(h1['row']) or sim['keo']['J1'].get(str(h1['row']))
    d['t']='B'
    return not giu_gia and any('dưới 8 mẫu' in err for err in kiem(payload,sim,['J1'],engine=engine))


def _ca13_xg_ref():
    from khuon.nap import xgsum
    from khuon.phong_do import dong_trong_tai
    from rules.noi_dung import loi_trong_tai
    match=dict(lab='A – B',gio='12:00',nguon_tran='FotMob',ref=dict(name='A Ref',ryc=5,ravg=4,rm=12))
    ref=dong_trong_tai(match,'PL',46362)
    seen=xgsum([dict(xgf=1.2,xga=0.7)]*6+[dict(xgf=None,xga=None)]*4)
    wrong=list(ref)
    wrong[9]='CAO'
    return (seen['n']==6 and ref[9]=='CHẶT TAY' and 'đỏ, lỗi' in ref[10]
            and not loi_trong_tai({'A – B'},[ref]) and loi_trong_tai({'A – B'},[wrong]))


def _ca13_hien_thi():
    from rules.cong_chan import _mo_phong
    day,engine,payload,before,plan=_fixture_cong()
    addr="'J1 League'!L3"
    before.append(dict(range=addr,values=[['Chốt 1 tiếng']]))
    sim,_=_mo_phong(before,plan,day,payload)
    if not any('L3' in e for e in loi_hien_thi(sim['hien_thi']['J1'],partial=True)):
        return False
    sim,_=_mo_phong(before,[*plan,dict(range=addr,values=[['FotMob 401 • 20 phút']])],day,payload)
    return not loi_hien_thi(sim['hien_thi']['J1'],partial=True)


def _ca_hien_thi_theo_giai():
    from datetime import date
    from khuon.giai import GIAI
    from khuon.ke_hoach import (
        _doi_so, addr, b1_validation_request, dia_chi, hien_thi_format_requests, hien_thi_labels,
    )
    from rules.cong_chan import _mo_phong

    day = date(2026,12,5)
    old_dates = [{'userEnteredValue':d} for d in ('28/11/2026','29/11/2026')]
    old_rule = dict(strict=True, showCustomUi=True, condition=dict(type='ONE_OF_LIST',values=old_dates))
    for ma,cf in GIAI.items():
        tab, cot, slots = cf['tab'], cf['cot'], cf['hien_thi']
        a5 = ('=IF($B$1=46360;LET(ngay;$B$1;VSTACK(HSTACK("DANH SÁCH KÈO");'
              'HSTACK("NHẬN ĐỊNH & TIER");HSTACK("TOP 1");HSTACK("2 KÈO / HƯỚNG ƯU TIÊN MỖI TRẬN");'
              'HSTACK("Trận");FILTER(A150:A249;A150:A249=ngay);HSTACK("KẾT QUẢ CÁC TRẬN");'
              'MAKEARRAY(1;8;LAMBDA(r;c;""));HSTACK("Nhóm (1R/kèo)");'
              f'${cot["ngay"]}$150:${cot["ngay"]}$249;'
              f'ff("Tier C (trừ thẻ)";(${cot["tier"]}$150:${cot["tier"]}$249="C")*NOT(REGEXMATCH(keo;"(?i)thẻ")))));'
              '"Cũ")')
        l5 = ('=HSTACK("TRỌNG TÀI CÁC TRẬN";HSTACK("Trận";"Trọng tài";"Nguồn mẫu";'
              'MAKEARRAY(1;22;LAMBDA(r;c;""))))')
        source = {addr(c,4):'Tiêu đề' for c in range(12,37)}
        source.update({'A5':a5,'L5':l5,'A2':'Mẫu cũ','A3':'Tier cũ',
                       slots['nguon']:'FotMob 401 • 20 phút',
                       slots['chot']:'=IF($B$1=46360;"Chốt cũ";"Lịch sử")',
                       slots['ten_mau']:'Tiêu đề cũ'})
        options = dict(ngay=day,vung_phong_do=(2800,3199),vung_trong_tai=(3200,3400))
        labels = hien_thi_labels(ma,source,**options)
        for cell,formula in labels.items():
            condition, _, history = _doi_so(formula[1:],'IF')
            expected = source[cell][1:] if source[cell].startswith('=') else '"'+source[cell]+'"'
            if not condition.endswith('=46361') or history!=expected:
                return False
        if labels!=hien_thi_labels(ma,dict(source,**labels),**options):
            return False
        if not all(rule['addConditionalFormatRule']['rule']['ranges'][0]['sheetId']==cf['sheet']
                   for rule in hien_thi_format_requests(ma)):
            return False
        _, form, _ = _doi_so(labels['L5'][1:],'IF')
        first = cot['khoi']
        if not all(f'${first}${start}:${first}${end}=46361' in form
                   for start,end in (options['vung_phong_do'],options['vung_trong_tai'])):
            return False
        before = [dict(range=dia_chi(tab,c),values=[['cũ']],formulas={c:source[c]})
                  for c in labels]
        before.append(dict(range=dia_chi(tab,'B1'),values=[['29/11/2026']],dataValidation=old_rule))
        plan = [dict(cell=dia_chi(tab,c),value=v) for c,v in labels.items()]
        request = b1_validation_request(ma,old_rule,day)
        sim,_ = _mo_phong(before,[*plan,dict(requests=[request])],day,{ma:{}})
        display = sim['hien_thi'][ma]
        rule = display['B1']['dataValidation']
        if (display['A5']!=labels['A5'] or display['B1']['value']!='29/11/2026'
                or rule['condition']['values']!=[*old_dates,{'userEnteredValue':'05/12/2026'}]
                or len(old_rule['condition']['values'])!=2 or not rule['strict']):
            return False
    return True


def _ca13_trang_thai():
    from rules.noi_dung import loi_keo
    from khuon.trinh_bay import chk
    with_status=chk([('7','câu chữ bất kỳ',None)],{'7':'thiếu dữ liệu'})
    d=_readback()
    d.update(mk='card',t='A')
    d['asy'][1]=1.95
    d['asy'][3]='Ưu tiên 1 • '+d['asy'][3]
    return ('7 thiếu dữ liệu' in with_status
            and any('nhãn ưu tiên/TOP sai' in e for e in loi_keo({'220':d},tab='CL')))


def _ca13_dinh_danh():
    from khuon import fotmob
    from khuon.dinh_danh import cung_tran
    now='2026-12-06T13:00:00Z'
    if (not cung_tran('FC Augsburg','Brighton',now,'Augsburg','Brighton & Hove Albion','2026-12-06T14:00:00+01:00')
            or cung_tran('FC Augsburg','Brighton',now,'Augsburg','Other',now)):
        return False
    with TemporaryDirectory() as tmp, patch.object(fotmob,'D',tmp):
        def record(h,a,k):
            return dict(general=dict(matchId='5795544',homeTeam={'id':h},awayTeam={'id':a}),
                        header=dict(status={'utcTime':k}),content={})
        wrong=dict(record(1,2,now),_fotmob={'source':'old'})
        right=record(3,4,now)
        path=Path(fotmob.duong_dan_tran('5795544'))
        fotmob._save(path,wrong)
        import json
        with patch.object(fotmob,'_download',return_value=json.dumps(right)) as fetch:
            d=fotmob.tran('5795544',False,expected=(3,4,now))
            again=fotmob.tran('5795544',False,expected=(3,4,now))
        return d==again and d['general']['homeTeam']['id']==3 and fetch.call_count==1


def _ca13_bien_ban():
    import json,subprocess
    with TemporaryDirectory() as tmp:
        path=Path(tmp)/'log.json'
        gone=Path(tmp)/'engine_missing.json'
        proc=subprocess.run([sys.executable,'-B',str(Path(__file__).with_name('cong_chan.py')),
             '--ngay','2026-12-06','--giai','PL','--engine',str(gone),'--sheet-engine',str(gone),
             '--doc-lai',str(gone),'--ke-hoach',str(gone),'--bien-ban',str(path)],
             env=dict(os.environ,A1_META=''),capture_output=True,text=True)
        return proc.returncode==1 and 'engine_missing.json' in proc.stderr and 'Traceback' not in proc.stderr             and json.loads(path.read_text())['ket_qua']=='BỊ CHẶN'


CASES += [
    ('0','13.1 – A1 thiếu biến, thiếu tab chặn cổng và audit',_ca13_a1),
    ('0','13.2 – Cổng → trình ghi khô, giá trị khớp và từ chối trùng/rỗng/lạ',_ca13_writer),
    ('0','Trình ghi đọc lại đủ ô trong các URL đã mã hóa dưới giới hạn',_ca13_doc_lai),
    ('17','13.3 – CL lệch cột, tìm chấp góc ngoài vùng, dùng khối BL mới nhất',_ca13_dong),
    ('7','13.4 – Hợp nhất từng cầu thủ, mâu thuẫn và XI trận trước',_ca13_luc_luong),
    ('23','13.5 – Mục tiêu có nguồn và trạng thái xác nhận riêng',_ca13_dong_luc),
    ('31','13.6 – Đọc ID nhiều kiểu URL, AET/Pen và lý do thiếu 90 phút',_ca13_h2h_pen),
    ('1','13.7 – Primary league theo hạng, vòng loại và loại cúp quốc nội',_ca13_mau),
    ('15','13.8 – Đếm mẫu FT/H1 và kiểm mốc/giá hồ sơ cũ',_ca13_muc15),
    ('22','13.9 – Cỡ mẫu xG thực, nhãn trọng tài và lý do từng trường',_ca13_xg_ref),
    ('17','13.10 – Kiểm L3 trên bản mô phỏng trước/sau áp kế hoạch',_ca13_hien_thi),
    ('17','C17.7 – Công thức theo giải giữ ngày cũ, batchUpdate áp B1 đúng tab',_ca_hien_thi_theo_giai),
    ('9','13.11 – Trạng thái dữ liệu và nhãn Ưu tiên thẻ trên ô',_ca13_trang_thai),
    ('6','13.12 – Hai đội + giờ UTC, loại cache sai ID trận theo cặp đội',_ca13_dinh_danh),
    ('0','13.13 – CLI thiếu đầu vào báo tên tệp và lưu biên bản',_ca13_bien_ban),
]


def _ca14_fallback():
    from khuon import nguon as NG
    def fail():
        raise OSError('HTTP 403')
    value,trace=NG.resolve('corners',{NG.FM:fail,NG.ESPN:lambda:(4,5)})
    return (value==(4,5) and trace['nguon']==NG.ESPN
            and trace['da_thu']==[NG.FM,NG.ESPN] and bool(trace['kiem_luc_utc']))


def _ca14_gate():
    from khuon import nguon as NG
    from rules.engine import rank
    from rules.noi_dung import loi_keo

    data={k:NG.report(NG.chain(k,'hc')[:1], source=NG.chain(k,'hc')[0])
          for k in NG.REQUIRED['hc']['phan_tich']}
    _,data['h2h']=NG.resolve('h2h',{})          # H2H thiếu: chỉ ghi chú, KHÔNG hạ tier (Nam 08/12)
    h2h_only=dict(mk='hc',t='A',s={'odds':2.0,'ev':0.1},nguon_muc=dict(data),notes=[],steps=[])
    rank({'m2':[h2h_only]},{'m2':'12:00'})
    _,data['squad']=NG.resolve('squad',{})
    b=dict(mk='hc',t='A',s={'odds':2.0},nguon_muc=data,notes=[],steps=[])
    rank({'match':[b]},{'match':'12:00'})
    shown=' '.join(b['notes'])
    corrupt=_readback()
    corrupt.update(mk='hc',t='B',nguon_muc=data,pri=1)
    return (h2h_only['t']=='A' and b['t']=='C' and not b.get('pri') and not b.get('top')
            and 'lực lượng/chấn thương/treo giò Thiếu nguồn' in shown and 'H2H' not in shown and 'đã thử' not in shown
            and not NG.loi_keo(b,shown)
            and any('thiếu nguồn bắt buộc' in e for e in loi_keo({200:corrupt})))


def _ca14_bxh():
    from khuon.nap import dong_luc
    table=[dict(id=1,pts=33,played=17),dict(id=2,pts=22,played=17),dict(id=3,pts=20,played=17)]
    data={'leagueId':223,'legend':[{'tKey':'relegation','indices':[2]}],
          'table':{'all':table}}
    league={'table':[{'data':data}],'fixtures':{'allMatches':[
        {'home':{'id':2},'away':{'id':3}} for _ in range(38)]}}
    context=dong_luc(league,2,{},suy_bxh=True)
    return (context['goal_basis']=='BXH' and context['goal_source'] and not context['goal_confirmed']
            and all(t in context['goal'] for t in ('trụ hạng','kém đầu bảng 11','còn 21 trận')))


def _ca14_xi():
    from khuon import nguon as NG
    from khuon.nap_espn import xi
    data={k:NG.report(NG.chain(k,'hc')[:1],source=NG.chain(k,'hc')[0])
          for k in NG.REQUIRED['hc']['phan_tich']}
    _,data['xi']=NG.resolve('xi',{},pending=True)
    roster=lambda name,n:{'team':{'displayName':name},'roster':[
                 {'starter':True,'athlete':{'displayName':f'{name} {i}'}} for i in range(n)]}
    b=dict(mk='hc',t='B',nguon_muc=data)
    return (not NG.loi_keo(b,'') and any('XI chính thức' in e for e in NG.loi_keo(dict(b,chot=True),''))
            and xi({'rosters':[roster('A',10),roster('B',11)]},'A','B') is None
            and all(len(t)==11 for t in xi({'rosters':[roster('A',11),roster('B',11)]},'A','B')))


def _ca14_cham():
    from khuon import nguon as NG
    from khuon.ket_qua import ket_qua_keo
    o=ket_qua_keo(dict(mk='h1',t='A',pri=1,top='TOP',odds=2,chot=True),
                  {'nguon_cham':{'score_h1':NG.report(NG.chain('score_h1'))}})
    return (o['t']=='C' and o['pri'] is None and o['top'] is None and o['rr'] is None
            and 'Thiếu nguồn' in o['az'] and 'đã thử' not in o['az'])


CASES += [
    ('0','14.1 – Nguồn chính lỗi, dùng nguồn kế với đầy đủ dấu vết',_ca14_fallback),
    ('9','14.2 – Hết chuỗi, tier C, bỏ Ưu tiên/TOP và cổng bắt lỗi',_ca14_gate),
    ('23','14.3 – Mục tiêu suy từ BXH, số điểm và số trận còn lại',_ca14_bxh),
    ('27','14.4 – XI chưa công bố hợp lệ khi phân tích, chốt bắt buộc hai đội',_ca14_xi),
    ('13','14.5 – Thiếu chỉ tiêu sau trận, giữ chờ và không tính RR',_ca14_cham),
]


def _luc_luong_fotmob(home,kind='predicted'):
    from khuon.nap import luc_luong

    lineup=dict(lineupType=kind,homeTeam=home,awayTeam=dict(id=18,unavailable=[]))
    return luc_luong(dict(content=dict(lineup=lineup)),17)


def _ca15_danh_sach_vang():
    starters=[dict(name=f'Cầu thủ {i}') for i in range(11)]
    injury=dict(name='Kai',unavailability=dict(type='injury'))
    for unavailable in ([injury],[]):
        result=_luc_luong_fotmob(dict(id=17,starters=starters,unavailable=unavailable))
        if not (result['du_luc_luong'] and result['du'] and result['xi']['kind']=='predicted'
                and len(result['xi']['players'])==11
                and 'treo giò: FotMob không ghi nhận trường hợp' in result['txt']):
            return False
        if unavailable:
            if 'chấn thương: Kai' not in result['txt']:
                return False
        elif result['txt'].count('FotMob không ghi nhận trường hợp')!=3:
            return False
    return True


def _ca15_nghi_ngo():
    player=dict(name='Omar',unavailability=dict(type='injury',expectedReturn='Doubtful'))
    result=_luc_luong_fotmob(dict(id=17,unavailable=[player]))
    return (result['du_luc_luong'] and 'chưa xác nhận: Omar' in result['txt']
            and [p['name'] for p in result['players']['unknown']]==['Omar'])


def _ca15_khong_phu():
    from khuon import nguon as NG

    result=_luc_luong_fotmob(dict(id=17,starters=[dict(name=str(i)) for i in range(11)],
                                  subs=[],lastMatch=dict(id=123)),kind='lastStarting11')
    _,trace=NG.resolve('squad',{NG.FM:lambda:result if result['du_luc_luong'] else None})
    return (trace['trang_thai']==NG.MISSING and trace['da_thu']==list(NG.chain('squad'))
            and not result['xi'] and 'XI trận trước' in result['txt'])


CASES += [
    ('7','15.1 – Danh sách vắng FotMob đủ kể cả nhóm trống và danh sách rỗng',_ca15_danh_sach_vang),
    ('7','15.2 – Cầu thủ nghi ngờ vẫn ghi chưa xác nhận trong danh sách đủ',_ca15_nghi_ngo),
    ('7','15.3 – Thiếu khóa unavailable thì thử nguồn kế, XI trận trước không dùng',_ca15_khong_phu),
]


def _mau_web(name):
    from pathlib import Path
    from bs4 import BeautifulSoup
    return BeautifulSoup((Path(__file__).parent/'mau_nguon'/f'{name}.html').read_bytes(),'html.parser')


def _ca16_an():
    from khuon import nguon_web as W
    from khuon.dinh_danh import utc
    page=_mau_web('jleague_an')
    clubs=('Tokyo Verdy','Kyoto Sanga FC')
    now=utc('2026-12-04T08:11Z')
    sides,stamp,covers=W.jleague_bans(page,clubs,'2026-12-05T05:00Z',now)
    other,_,covers_other=W.jleague_bans(page,clubs,'2026-12-06T05:00Z',now)
    return ([(x['name'],x['status']) for x in sides[0]]==[('Yuta Arai','out')] and sides[1]==[]
            and covers and other==[[],[]] and not covers_other and utc(stamp)==utc('2026-12-03T10:00Z')
            and W.jleague_bans(page,clubs,'2026-12-05T05:00Z',utc('2026-12-03T09:00Z')) is None)


def _ca16_transfermarkt():
    from khuon import nguon_web as W
    from khuon.dinh_danh import utc
    from khuon.nap import luc_luong
    page=_mau_web('transfermarkt_j1')
    teams=('Tokyo Verdy','Kyoto Sanga FC')
    now=utc('2026-12-04T08:11Z')
    kick='2026-12-05T05:00Z'
    home,away=W.transfermarkt(page,teams,kick,now)
    out=[x['name'] for x in home if x['status']=='out']
    extras={'players':[dict(x,source=W.TRANSFER_J1) for x in home],'sources':[W.TRANSFER_J1]}
    info=luc_luong({},1,extras)
    return (out==['Yuta Arai'] and bool(away) and all(p['reason']=='risk' for p in away)
            and 'nguy cơ treo giò vòng sau' in info['txt'] and not info['players']['unknown']
            and not info['du_luc_luong'] and W.transfermarkt(page,teams,kick,utc('2026-12-06T05:00Z')) is None)


def _ca16_xi():
    from khuon import nguon_web as W
    from khuon.nap import luc_luong
    page=_mau_web('jleague_xi')
    match=('FC Tokyo','Kawasaki Frontale','2026-12-04T09:30Z')
    home,away=W.jleague_xi(page,*match)
    result=luc_luong({},1,dict(official=dict(players=home,source=W.JL),injury=[home[0]],sources=[W.JL]))
    wrong=W.jleague_xi(page,match[1],match[0],match[2])
    page.select_one('.o-lineup-widget__content__players__home-player__details__name').decompose()
    return (len(home)==len(away)==11 and home[0]=='Seung Gyu Kim' and away[0]=='SVEND BRODERSEN'
            and result['xi']['players']==home and result['xi']['kind']=='standard'
            and not result['players']['out'] and len(result['players']['in'])==11
            and wrong is None and W.jleague_xi(page,*match) is None)


def _ca16_ref():
    from khuon import nguon_web as W
    from khuon.phong_do import dong_trong_tai
    from rules.noi_dung import loi_trong_tai
    page=_mau_web('jleague_trong_tai')
    match=('FC Tokyo','Kawasaki Frontale','2026-12-04T09:30Z')
    ref=W.jleague_ref(page,*match)
    ref['source']=W.JL+'/en/match/j1/2026/120401/lineup/'
    label='FC Tokyo (Nhà) – Kawasaki Frontale (Khách)'
    row=dong_trong_tai(dict(lab=label,gio='16:30',ref=ref),'J1',46360)
    return (ref['name']=='IKEUCHI Akihiko' and not loi_trong_tai([label],[row])
            and W.jleague_ref(page,*match[:2],'2026-12-04T10:30Z') is None)


def _ca16_pitch():
    from khuon import nguon_web as W
    from khuon.dinh_danh import utc
    page=_mau_web('pitchlab_ikeuchi')
    kick='2026-12-04T09:30Z'
    now=utc('2026-12-04T08:11Z')
    ref=W.pitch_profile(page,'IKEUCHI Akihiko','J1 League',kick,now)
    return (ref['rm']==13 and ref['ryc']==3.85 and ref['ravg']==2.8 and ref['season']=='2026/27'
            and ref['as_of']=='2026-11-29'
            and W.pitch_profile(page,'Someone Else','J1 League',kick,now) is None
            and W.pitch_profile(page,'IKEUCHI Akihiko','J1 League','2026-11-28T09:30Z',now) is None)


def _ca16_sports_mole():
    from khuon import nguon_web as W
    from khuon.dinh_danh import utc
    page=_mau_web('sports_mole_xi')
    home,away,kick='Rayo Vallecano','Levante','2026-12-05T15:15Z'
    now=utc('2026-12-04T08:11Z')
    result=W.sports_preview(page,home,away,kick,now)
    result.update(url='https://www.sportsmole.co.uk/football/rayo-vallecano/preview/')
    context=W.sports_table(_mau_web('sports_mole_bxh'),home,'La Liga',result,'https://www.sportsmole.co.uk/football/la-liga/table.html')
    return (result['updated']=='2026-12-03T15:52:15+00:00' and [len(x) for x in result['xi']]==[11,11]
            and result['xi'][0][0]=='Audero' and result['xi'][1][0]=='Ryan'
            and W.sports_preview(page,home,away,'2026-12-06T15:15Z',now) is None
            and context['rank']=='#14 (15 điểm)' and not context['goal_confirmed']
            and 'hơn hạng 18 3 điểm, còn 25 trận' in context['goal'])


def _ca16_thu_tu():
    from khuon import nguon as ng
    expect={
        'squad':(ng.FM,ng.SNAP,ng.JLEAGUE,ng.TRANSFER),
        'pred':(ng.FM,ng.SNAP,ng.JLEAGUE,ng.SPORTSMOLE),
        'xi':(ng.FM,ng.ESPN,ng.JLEAGUE,ng.ANTI), 'ref':(ng.FM,ng.JLEAGUE),
        'ref_cards':(ng.FM,ng.PITCHLAB), 'table':(ng.FM,ng.ESPN,ng.SPORTSMOLE),
        'xg':(ng.FM,), 'price':(ng.USER,ng.PIN,ng.ARC,ng.ANTI),
    }
    for field,chain in expect.items():
        attempts=[]
        def try_source(name):
            attempts.append(name)
            return name if name==chain[-1] else None
        readers={name:lambda name=name:try_source(name) for name in chain}
        source,trace=ng.resolve(field,readers,market='hc')
        if ng.chain(field,'hc')!=chain or attempts!=list(chain) or source!=chain[-1] or trace['da_thu']!=attempts:
            return False
    return (ng.chain('price','cor')==(ng.USER,ng.ANTI) and ng.chain('price','cor',luc='2026-12-09T10:00:00+00:00')==(ng.USER,) and ng.chain('xi',league='PL')==(ng.FM,ng.ESPN,ng.ANTI)
            and ng.chain('price','tot',luc='2026-12-06T10:00:00+00:00')==(ng.PIN,ng.ARC)   # hồ sơ trước 08/12 giữ chuỗi cũ
            and ng.chain('pred',league='LL')==(ng.FM,ng.SNAP,ng.SPORTSMOLE)
            and ng.chain('ref_cards',league='J1')==(ng.FM,ng.PITCHLAB)
            and ng.chain('pred',league='J1')==(ng.FM,ng.SNAP,ng.JLEAGUE,ng.SPORTSMOLE)
            and ng.chain('table',league='J1')==(ng.FM,ng.ESPN,ng.SPORTSMOLE)
            and _ca16_sm_j1()
            and not ng.validate('hc','phan_tich',_vet_j1('2026-12-05T04:09:17+00:00',[ng.FM,ng.SNAP,ng.JLEAGUE]))
            and ng.validate('hc','phan_tich',_vet_j1('2026-12-05T04:30:00+00:00',[ng.FM,ng.SNAP,ng.JLEAGUE]))
            and not ng.validate('hc','phan_tich',_vet_j1('2026-12-05T04:30:00+00:00',[ng.FM,ng.SNAP,ng.JLEAGUE,ng.SPORTSMOLE])))


def _vet_j1(luc, pred):
    # Dấu vết J1: XI dự kiến kiểm trước mốc thêm Sports Mole (04:16Z) chấm theo chuỗi cũ; sau mốc phải đủ Sports Mole.
    from khuon import nguon as ng
    out={}
    for field in ng.REQUIRED['hc']['phan_tich']:
        tried=list(ng.chain(field,'hc',league='J1',luc=luc))
        out[field]=dict(trang_thai=ng.OK,nguon=tried[0],kiem_luc_utc=luc,da_thu=tried[:1],giai='J1')
    out['pred']=dict(trang_thai=ng.MISSING,nguon=None,kiem_luc_utc=luc,da_thu=list(pred),giai='J1')
    return out


def _ca16_sm_j1():
    # Sports Mole J1: trang lịch dùng tên rút gọn ('Urawa', 'Reysol'...), giờ London.
    from bs4 import BeautifulSoup
    from khuon import nguon_web as W
    html=('<a class="eventBlock" href="/football/j1-league/kashiwa-reysol-vs-avispa-fukuoka_game_264060.html">'
          '<span class="team-title">Reysol</span><span class="team-title">Avispa Fukuoka</span>'
          '<span class="date">Dec 6, 2026 · 7am</span></a>')
    block=BeautifulSoup(html,'html.parser').select_one('.eventBlock')
    return ('J1' in W.SM_LEAGUES and W.sports_event(block,'Kashiwa Reysol','Avispa Fukuoka','2026-12-06T07:00Z')
            and not W.sports_event(block,'Kashiwa Reysol','Avispa Fukuoka','2026-12-06T06:00Z')
            and not W.sports_event(block,'Avispa Fukuoka','Kashiwa Reysol','2026-12-06T07:00Z'))


def _ca16_pinnacle():
    from contextlib import redirect_stdout
    import io
    import json
    from pathlib import Path
    from tempfile import TemporaryDirectory
    from unittest.mock import patch
    from khuon.pinnacle_web import B, lay_gia

    sample=json.loads((Path(__file__).parent/'mau_nguon'/'pinnacle_arcadia.json').read_text(encoding='utf-8'))
    def get(url):
        if url.startswith(B+'/leagues/1980/'):
            endpoint=url.removeprefix(B+'/leagues/1980/')
            return 200,json.dumps(sample[endpoint]).encode()
        return (401,None) if 'the-odds-api.com' in url else (200,None)
    with TemporaryDirectory() as folder, patch('khuon.pinnacle_web.get',get), redirect_stdout(io.StringIO()):
        path=Path(folder)/'pinnacle.json'
        status=lay_gia('PL',path)
        event,=json.loads(path.read_text(encoding='utf-8'))
    spreads,totals=[market['outcomes'] for market in event['bookmakers'][0]['markets']]
    return (status['Odds API']==401 and event['commence_time']=='2026-12-06T16:30:00Z'
            and [(x['name'],x['point'],x['price']) for x in spreads]
                ==[('Tottenham Hotspur',0.5,1.943),('Arsenal',-0.5,1.962)]
            and [(x['name'],x['point'],x['price']) for x in totals]==[('Over',2.5,1.909),('Under',2.5,1.98)])


CASES += [
    ('7','16.1 – J.League: đúng giải, đội, ngày áp án và giờ công bố',_ca16_an),
    ('7','16.2 – Transfermarkt JAP1: án hiện tại, nguy cơ vòng sau và độ phủ',_ca16_transfermarkt),
    ('27','16.3 – J.League: 11 starter mỗi đội, đúng trận, bỏ XI thiếu người',_ca16_xi),
    ('4','16.4 – J.League: trọng tài đúng trận và giờ đá',_ca16_ref),
    ('4','16.5 – PitchLabStats: khớp trọng tài, mẫu thẻ cùng mùa trước trận',_ca16_pitch),
    ('23','16.6 – Sports Mole: preview đúng trận, hai XI, khoảng cách BXH và số trận còn',_ca16_sports_mole),
    ('0','16.7 – Chuỗi nguồn mới: ưu tiên, dấu vết và nhóm giá thị trường',_ca16_thu_tu),
    ('6','16.8 – Pinnacle công khai: đúng trận và giá FT từ Arcadia khi Odds API 401',_ca16_pinnacle),
]


def _raises(f):
    try: f(); return False
    except ValueError: return True

def run():
    """→ (số ca, danh sách lỗi). Kiểm thêm: mục nào bộ máy chấm mà không có ca kiểm."""
    err=[]
    for m,y,f in CASES:
        try: ok=bool(f())
        except Exception as e: ok=False; y+=f' (lỗi {type(e).__name__}: {e})'
        if not ok: err.append(f"ca kiểm mục {m} KHÔNG ĐẠT: {y}")
    have={m for m,_,_ in CASES}
    for m,r in registry.REG.items():
        if r['loai']!='cham': continue
        bb=[r['buoc']] if isinstance(r['buoc'],str) else list(r['buoc'])
        for b_ in bb:
            if b_ not in have: err.append(f"mục {m}: bước '{b_}' bộ máy chấm nhưng KHÔNG có ca kiểm ý nghĩa")
    return len(CASES),err

# ---- A1 mục 17/3/4: khung hiển thị chung theo ngày (lỗi 04/12: khối trống vì danh sách ngày cứng) ----
def _nguon_khung_cu():
    """Công thức kiểu cũ trên Sheet: nhánh mẫu mới chỉ cho danh sách ngày cứng."""
    ds='OR($B$1=46354;$B$1=46355;$B$1=46357;$B$1=46359)'
    src={'A2':'=IF(OR($B$1=46354;$B$1=46355);"Giờ Việt Nam";"Đang xem")','A3':'=IF(OR($B$1=46354;$B$1=46355);"Tier";"B")',
         'I1':'=IF(OR($B$1=46354;$B$1=46355);"CĂN CỨ & DỰ ĐOÁN";"ĐỐI CHIẾU ĐÚNG SÂN")',
         'I2':'=IF(OR($B$1=46354;$B$1=46355);"THỐNG KÊ / PHONG ĐỘ";"NHÀ • VĐQG")',
         'J2':'=IF(IF(ISNUMBER($B$1);$B$1;IFERROR(DATEVALUE($B$1);0))=46361;"NHẬN ĐỊNH";"KHÁCH • VĐQG")',
         'I3':'=IF(IF(ISNUMBER($B$1);$B$1;IFERROR(DATEVALUE($B$1);0))=46361;"Chốt";"T–H–B")',
         'I4':'=IF(OR($B$1=46354;$B$1=46355);"PHONG ĐỘ";"Phân tích sân nhà")',
         'J4':'=IF(OR($B$1=46354;$B$1=46355);"KẾT LUẬN";"Phân tích sân khách")',
         'A5':'=IF(IF(ISNUMBER($B$1);$B$1;IFERROR(DATEVALUE($B$1);0))=46361;LET(ngay;46361;VSTACK(1));"")',
         'I5':f'=IF({ds};LET(ngay;$B$1;FILTER($AV$150:$AV$249;$AQ$150:$AQ$249=ngay));"CĂN CỨ CHỌN KÈO")',
         'K5':f'=IF({ds};"";"x")','L5':f'=IF({ds};FILTER($BQ$2300:$CS$2519;$BP$2300:$BP$2519=$B$1);"")'}
    for i in range(29):
        src[addr(12+i,4)]=f'=IF(OR($B$1=46354;$B$1=46355);"h{i}";"o{i}")'
    return src


def _ca_khung_ngay_cung():
    from khuon import hien_thi as H
    src=_nguon_khung_cu()
    loi=H.loi_khung('LL',src,[46361])
    return any('I5' in e for e in loi) and any('I1' in e for e in loi) and any('L5' in e for e in loi)


def _ca_khung_dung_lai():
    from khuon import hien_thi as H
    src=_nguon_khung_cu()
    moi=H.ke_hoach_khung('LL',src,H.MAU_A5)
    gop=dict(src,**moi)
    ok=not H.loi_khung('LL',gop,[46361,46362,46400])            # mọi ngày ≥ mốc, kể cả ngày chưa có
    ok&=H.ke_hoach_khung('LL',gop,H.MAU_A5)=={}                  # chạy lại không đổi
    ok&=gop['I5'].endswith(src['I5'][1:]+')')                     # ngày cũ giữ nguyên công thức cũ
    ok&='46361' not in H._doi_so(gop['A5'][1:],'IF')[1]          # khung chuẩn không gắn ngày
    ok&='VSTACK($BP$2800:$BP$3199;$BP$3500:$BP$4999)=ngay' in gop['L5'] and '$BP$3200:$BP$3400=ngay' in gop['L5']
    return ok


def _ca_khung_cl():
    from khuon import hien_thi as H
    src={c:'=IF(OR($B$1=46351;$B$1=46352);"x";"y")' for c in ('A2','A3','I1','I4','J4','A5','I5','J5','J2','L3')}
    moi=H.ke_hoach_khung('CL',src,H.MAU_A5)
    gop=dict(src,**moi)
    return (not H.loi_khung('CL',gop,[46365]) and '$AN$150:$AN$2199' in gop['I5']
            and '$AN$150:$AN$2199=ngay' in H._doi_so(gop['A5'][1:],'IF')[1]
            and '$AY$150:$AY$2199=ngay' in H._doi_so(gop['A5'][1:],'IF')[1] and 'VSTACK($BM$3000:$BM$3399;$BM$3700:$BM$4999)=ngay' in gop['J5'])


def _ca_dai_phong_do():
    from khuon import hien_thi as H
    return (H.loi_dai('PL',['BP2850','BQ3210','AQ200'])==[]
            and any('BP2600' in e for e in H.loi_dai('PL',['BP2600'])))


def _ca_j1_dai_mo_rong():
    from khuon import hien_thi as H
    from khuon.giai import GIAI
    cot=GIAI['J1']['cot']
    cu='=IF(ISNUMBER($B$1);'+';'.join(H._j1_loc(cot,d,H.J1_HET) for d in H.J1_DAI_CU)+';"")'
    moi=H.ke_hoach_j1({'L5':cu})
    khung={c:'=IF(ISNUMBER($B$1);"x";"")' for c in ('I1','I2','J2','I3','I4','J4','A5','I5')}
    khung['A5']='=IF(ISNUMBER($B$1);"'+H.TIEU_DE_35+'";"")'   # mục 35: khung J1 có khối 7
    return (bool(moi) and H.ke_hoach_j1(moi)=={} and '$BP$3100:$BP$3300' in moi['L5'] and '$BQ$3400:$CS$4999' in moi['L5']
            and any('L5 chưa đọc đủ dải' in e for e in H.loi_khung('J1',dict(khung,L5=cu),[46362]))
            and not H.loi_khung('J1',dict(khung,**moi),[46362])
            and H.loi_dai('J1',['BP3150','BP2700'])==[] and H.loi_dai('J1',['BP3350']))


def _ca_format_khung():
    from khuon import hien_thi as H
    from khuon.giai import GIAI
    q=lambda f,c0,c1:{'ranges':[{'sheetId':0,'startRowIndex':4,'endRowIndex':399,'startColumnIndex':c0,'endColumnIndex':c1}],
                      'booleanRule':{'condition':{'type':'CUSTOM_FORMULA','values':[{'userEnteredValue':f}]},'format':{}}}
    pl=[q('=$A5="Trận"',0,8),q('=$M5="TB 10 TRẬN"',11,40),q('=$H5="Ưu tiên 1"',7,8)]
    sh=lambda ma,rules:{'properties':{'sheetId':GIAI[ma]['sheet']},'conditionalFormats':rules}
    thieu=H.format_thieu('EL',[sh('PL',pl),sh('EL',[q('=$A5="Trận"',0,8)])])
    moi=[x['addConditionalFormatRule']['rule'] for x in thieu]
    return (len(thieu)==1 and moi[0]['ranges'][0]['sheetId']==GIAI['EL']['sheet']
            and H.format_thieu('EL',[sh('PL',pl),sh('EL',[q('=$A5="Trận"',0,8)]+moi)])==[])


def _ca_b1_theo_vung():
    import datetime as _dt
    from khuon import hien_thi as H
    f={c:'=IF(OR($B$1=46351;$B$1=46352);"x";"y")' for c in ('A2','A3','I1','I4','J4','A5','I5','J5','J2','L3')}
    dv={'condition':{'type':'ONE_OF_RANGE','values':[{'userEnteredValue':"='Champions League'!$BK$5:$BK$5000"}]},'strict':True}
    cells,req=H.ke_hoach_tu_ban_doc([dict(range="'Champions League'!A1:AM5",values=[],formulas=f,dataValidation=dv)],
                                    ['CL'],_dt.date(2026,12,9))
    return bool(cells) and req==[]


def _ca_hien_thi_that():
    from khuon import hien_thi as H
    g={'A5':'DANH SÁCH KÈO • GIỜ VIỆT NAM','A6':'Trận','A7':'k1','A8':'k2','A10':'NHẬN ĐỊNH & TIER',
       'A11':'Tier','A12':'Trận','A13':'k1','A14':'k2','A16':'★ KÈO ƯU TIÊN MỖI KHUNG GIỜ (TOP 1 – TOP 2)',
       'A18':'2 KÈO / HƯỚNG ƯU TIÊN MỖI TRẬN','A19':'KÈO RUNG','A20':'KẾT QUẢ CÁC TRẬN • RR','A22':'BẢNG RR THEO NHÓM',
       'I12':H.NHAN_CAN_CU,'J12':H.NHAN_KET_LUAN,'I13':'cc1','I14':'cc2','J13':'kl1','J14':'kl2',
       'L20':'A • A – B','M20':'TB 10 trận','L21':'B • A – B','M21':'TB 10 trận','L25':'TRỌNG TÀI CÁC TRẬN • CHỈ SỐ THẺ','L26':'Trận','L27':'12:00 • A – B'}
    dung=H.loi_hien_thi_that('LL',g,2,1)
    trong=H.loi_hien_thi_that('LL',{k:v for k,v in g.items() if k not in ('I13','I14')},2,1)
    loi_ref=H.loi_hien_thi_that('LL',dict(g,M30='#REF!'),2,1)
    thieu_pd=H.loi_hien_thi_that('LL',{k:v for k,v in g.items() if k not in ('M20','M21')},2,1)
    thieu_tt=H.loi_hien_thi_that('LL',{k:v for k,v in g.items() if k!='L27'},2,1)
    xa=H.loi_hien_thi_that('LL',dict({k:v for k,v in g.items() if k not in ('L25','L26','L27')},
                                     L399='TRỌNG TÀI CÁC TRẬN • CHỈ SỐ THẺ',L400='Trận',L401='12:00 • A – B'),2,1)
    return (dung==[] and any('trống 2/2' in e for e in trong) and any('#REF!' in e for e in loi_ref)
            and any('0/2 đội' in e for e in thieu_pd) and any('trọng tài chỉ có 0/1' in e for e in thieu_tt) and xa==[])


def _ca_thieu_ban_doc_khung():
    from datetime import date
    from khuon import hien_thi as H
    try:
        H.ke_hoach_tu_ban_doc([dict(range="'La Liga'!AQ150:BL399",values=[])],['LL'],date(2026,12,6))
    except ValueError as exc:
        return 'thiếu công thức khung' in str(exc)
    return False


CASES += [
    ('17','C17.8 – khung có danh sách ngày cứng (lỗi 04/12) bị cổng chặn ở I1/I5/L5',_ca_khung_ngay_cung),
    ('17','C17.8 – bộ máy dựng khung chung: mọi ngày ≥ mốc, ngày cũ giữ nguyên, chạy lại không đổi',_ca_khung_dung_lai),
    ('17','C17.8 – tab CL lệch 3 cột: khung chung dời đúng cột dữ liệu và dải phong độ',_ca_khung_cl),
    ('17','C17.7 – giá trị thật trên Sheet: khối có tiêu đề mà trống / #REF! bị chặn',_ca_hien_thi_that),
    ('17','C17.8 – thiếu bản đọc công thức khung thì không lập kế hoạch',_ca_thieu_ban_doc_khung),
    ('3','C3.2/C4.2 – phong độ/trọng tài ngoài dải khung đọc bị chặn',_ca_dai_phong_do),
]


# ---- Đối chiếu A1 ↔ bộ máy 04/12: mục chưa có ca kiểm, sửa chỗ bộ máy làm khác A1 ----
def _ca11_tai_dung():
    import json as _j, tempfile
    from khuon import fotmob as F
    with tempfile.TemporaryDirectory() as tmp:
        path=os.path.join(tmp,'n_1.json')
        open(path,'w').write(_j.dumps({'_fotmob':{'source':'FotMob API'},'x':1}))
        with patch.object(F,'_download',side_effect=AssertionError('không được tải lại')):
            return F._get('/api/x','/x',path,3600,lambda d:'x' in d)['x']==1


def _ca12_dem_the():
    from khuon.nap import diem_the, the_su_kien
    md=lambda *c:{'content':{'matchFacts':{'events':{'events':[{'type':'Card','card':x,'isHome':i%2==0}
                                                                 for i,x in enumerate(c)]}}}}
    ev=the_su_kien(md('Yellow','YellowRed','Red'))   # nhà: vàng + đỏ trực tiếp; khách: thẻ vàng thứ hai (đỏ)
    phu=md('Yellow','Yellow')
    phu['content']['matchFacts']['events']['events'][1]['time']=104   # hiệp phụ
    return (diem_the(md('Yellow'))==1 and diem_the(md('Red'))==2 and diem_the(md('Yellow','Red'))==3
            and diem_the(md('Yellow','YellowRed'))==3 and diem_the(md('Yellow','Yellow','Red'))==4 and diem_the(phu)==1
            and diem_the({},(2,1),(0,1))==5 and diem_the(md('Lạ'),(1,0),(0,0))==1
            and ev==((1,0),(1,1)) and sum(ev[0])+2*sum(ev[1])==diem_the(md('Yellow','YellowRed','Red')))


def _ca12_cham_the_su_kien():
    """Lượt chấm (khuon/ket_qua.so_lieu) dùng cùng cách đếm mục 12 theo sự kiện: 2 vàng → đỏ = 1 vàng + 1 đỏ (3 điểm)."""
    from unittest.mock import patch
    from khuon import ket_qua as K, nap, fotmob as F
    ev=[{'type':'Card','card':x,'isHome':h} for x,h in (('Yellow',False),('YellowRed',False),('Yellow',True))]
    d={'header':{'status':{'finished':True,'scoreStr':'3 - 0','reason':{'short':'FT'},'utcTime':'2026-12-05T12:30:00Z'}},
       'content':{'matchFacts':{'events':{'events':ev}}}}
    st={'cf_ca':(7,3),'h1':7,'yellow_cards':(1,1),'red_cards':(0,1)}
    with patch.object(F,'tran',return_value=d), patch.object(nap,'thong_ke_mau',return_value=(dict(st),{k:'FotMob' for k in st})), \
         patch.object(nap,'ty_so_ky',return_value=(1,0)):
        r=K.so_lieu(1,(1,2,'2026-12-05T12:30:00Z'),'PL',['A','B'])
    s=r['stats']
    return s['yellow_cards']==(1,1) and s['red_cards']==(0,1) and K.so_do('card',r,0)==4

def _ca0l_ly_do_du():
    """Mục 0(l): ô phải có mọi mục thiếu nguồn hiện hành; ghi thêm mục thiếu theo A1 cũ không bị chặn, thiếu một mục thì chặn."""
    from unittest.mock import patch
    from khuon import nguon as N
    row=dict(mk='card',t='C',chot=False,nguon_muc={'xi':{'trang_thai':N.OK},'ref':{'trang_thai':N.OK}})
    why='Mục 0(l) • 4 hồ sơ thẻ trọng tài Thiếu nguồn'
    with patch.object(N,'validate',return_value=[]), patch.object(N,'reason',return_value=why):
        cu='Mục 9: Mục 0(l) • 31 H2H Thiếu nguồn; 4 hồ sơ thẻ trọng tài Thiếu nguồn'
        return (not N.loi_keo(row,cu) and bool(N.loi_keo(row,'Mục 9: Mục 0(l) • 31 H2H Thiếu nguồn'))
                and bool(N.loi_keo(dict(row,t='C+'),cu)))


def _ca12_chuan_hoa_ket_qua():
    """Mục 12 (22/12, Pinnacle): quy đổi vàng thứ hai như mẫu; đỏ của dự bị chỉ có ở thống kê tổng thì không bù."""
    from khuon.nap import the_chuan_hoa, diem_the
    md=lambda *c:{'content':{'matchFacts':{'events':{'events':[{'type':'Card','card':x,'isHome':h} for x,h in c]}}}}
    # Villarreal–Sabah: nhà 3 vàng + 1 vàng thứ hai, khách 1 đỏ trực tiếp; tổng FotMob vàng 2–0, đỏ 1–1
    v=md(('Yellow',True),('Yellow',True),('Yellow',True),('YellowRed',True),('Red',False))
    a=the_chuan_hoa(v,(2,0),(1,1))
    # AEK–Galatasaray: đỏ của cầu thủ dự bị khách chỉ có ở thống kê tổng (đỏ 1–2)
    k=md(*[('Yellow',True)]*3,('YellowRed',True),*[('Yellow',False)]*4,('Red',False))
    b=the_chuan_hoa(k,(2,4),(1,2))
    return (a==((3,0),(1,1)) and diem_the(v,(2,0),(1,1))==7 and b==((3,4),(1,1)) and diem_the(k,(2,4),(1,2))==11
            and the_chuan_hoa({},(1,2),(0,1))==((1,2),(0,1)))

def _ca33_cloud_chung_va_quyen():
    """Anti trên cloud: gói ĐẠT chép sang thư mục chung; lay lấy từ thư mục chung; agy không dùng --dangerously-skip-permissions."""
    import tempfile, shutil
    from khuon import anti
    cu=(anti.CHUNG,anti.THU_MUC,anti._git)
    with tempfile.TemporaryDirectory() as tmp:
        t=Path(tmp); anti.CHUNG=t/'chung'/'anti_goi'; anti.THU_MUC=t/'kho'; (t/'chung').mkdir()
        anti._git=lambda *a,**k: type('R',(),{'returncode':1})()
        try:
            src=t/'x'/'2026-12-10'/'CL_truoc_0900.json'; src.parent.mkdir(parents=True)
            shutil.copy2(Path(anti.__file__).parent/'anti_mau'/'truoc_mau.json',src)
            q=anti._sao_chung(src); r=anti.lay()
            ok=Path(q).exists() and (anti.THU_MUC/'2026-12-10'/'CL_truoc_0900.json').exists() and 'thư mục chung' in r
        finally:
            anti.CHUNG,anti.THU_MUC,anti._git=cu
    return ok and '--dangerously-skip-permissions' not in anti.CO_AGY and '--sandbox' in anti.CO_AGY

def _arc_mau():
    """Arcadia tổng hợp: trận cha + trận con Corners/Bookings (parentId) – như HSV–S04 11/12."""
    P=dict(type='matchup',id=1,participants=[dict(alignment='home',name='Hamburger SV'),dict(alignment='away',name='Schalke 04')],
           startTime='2026-12-11T19:30:00Z',units='Regular')
    C=dict(type='matchup',id=2,parentId=1,units='Corners',participants=[])
    Bk=dict(type='matchup',id=3,parentId=1,units='Bookings',participants=[])
    def sp(mid,per,pt,a,b,alt=False): return dict(matchupId=mid,period=per,type='spread',isAlternate=alt,status='open',
        prices=[dict(designation='home',points=pt,price=a),dict(designation='away',points=-pt,price=b)])
    def to(mid,per,pt,a,b,alt=False): return dict(matchupId=mid,period=per,type='total',isAlternate=alt,status='open',
        prices=[dict(designation='over',points=pt,price=a),dict(designation='under',points=pt,price=b)])
    K=[sp(1,0,-0.25,101,-110),to(1,0,2.75,101,-114),to(2,0,9.5,-109,-111),to(2,1,4.5,-103,-126),sp(2,0,-0.5,-114,-110),
       to(3,0,4.0,-105,-118),to(3,0,4.5,138,-178,True),sp(3,0,0.5,-152,112)]
    return [P,C,Bk],K


def _ca33_pinnacle_tran_con():
    """Mục 33(f): một lần gọi Arcadia toàn giải lấy đủ 6 kèo kể cả trận con Corners/Bookings; mốc phụ thẻ 4,5 vẫn giữ."""
    from khuon import anti_may
    M,K=_arc_mau()
    t=anti_may.pinnacle_giai('BL',matchups=M,markets=K,now='2026-12-11T10:40:00+07:00')[1]
    chinh={g['tt']:(g['moc'],g['gia1'],g['gia2']) for g in t['gia'] if g['loai_moc']=='chinh'}
    phu=[g for g in t['gia'] if g['loai_moc']=='phu']
    return (set(chinh)=={'hc','tot','cor','h1','chc','card'} and chinh['cor']==(9.5,1.917,1.901)
            and chinh['h1']==(4.5,1.971,1.794) and chinh['card'][0]==4.0 and phu and phu[0]['moc']==4.5
            and any(g['tt']=='card_hc' for g in t['keo_them']) and {'cor','h1','chc','card'}<=set(t['pinnacle_mo']))


def _ca33_chan_thieu_keo_pinnacle_mo():
    """C33.11: Pinnacle đang mở góc/thẻ mà gói ghi 'thiếu giá' (lỗi Anti 11/12 HSV–S04) → chặn; ap_may bù đúng → đạt."""
    import copy
    from khuon import anti, anti_may
    d=_anti_mau('truoc_mau.json'); m=d['tran'][0]
    m['pinnacle_mo']=['hc','tot','cor','h1','chc','card']
    m['gia']=[g for g in m['gia'] if g['tt']!='cor']
    m['thieu'].append(dict(muc='gia.cor',ly_do='hơn 10 nguồn không có cặp giá công khai'))
    chan=any('C33.11' in x and 'gia.cor' in x for x in anti.kiem_goi(d))
    k=copy.deepcopy(m); k['gia']=[dict(g,nha_cai='Pinnacle') for g in _anti_mau('truoc_mau.json')['tran'][0]['gia']
                                    if g['loai_moc']=='chinh' and 'pinnacle' in g['nha_cai'].lower()]
    k['keo_them']=[]; k['thieu']=[]; k['phong_do']=m['phong_do']; k['doi_dau']=m['doi_dau']
    anti_may.ap_may(d,[k])
    return chan and not any('C33.11' in x for x in anti.kiem_goi(d)) and not any(x['muc']=='gia.cor' for x in m['thieu'])


def _ca33_tong_hop_may():
    """C33.12: tong_hop phải đúng số tính lại từ phong_do/doi_dau; sửa tay → chặn."""
    from khuon import anti
    d=_anti_mau('truoc_mau.json'); ok=not anti.kiem_goi(d)
    d['tran'][0]['tong_hop']['nha']['muoi_tran']['so_tran']=9
    return ok and any('C33.12' in x and 'tong_hop' in x for x in anti.kiem_goi(d))


def _ca33_tom_tat_pinnacle_truoc():
    """tom-tat in mốc chính Pinnacle, không lấy mốc của nguồn dự phòng (lỗi 2,5 thay 2,75 ngày 11/12)."""
    import json as _js, tempfile
    from khuon import anti
    d=_anti_mau('truoc_mau.json'); m=d['tran'][0]
    pin=next(g for g in m['gia'] if g['tt']=='tot' and g['loai_moc']=='chinh' and 'pinnacle' in g['nha_cai'].lower())
    m['gia'].insert(0,dict(pin,nha_cai='Fox Sports',moc=pin['moc']-0.25))
    cu=anti.THU_MUC
    with tempfile.TemporaryDirectory() as tmp:
        anti.THU_MUC=Path(tmp); (Path(tmp)/d['ngay']).mkdir()
        (Path(tmp)/d['ngay']/'CL_truoc_0900.json').write_text(_js.dumps(d,ensure_ascii=False))
        try: tt=anti.tom_tat(d['ngay'])
        finally: anti.THU_MUC=cu
    return f"tot {pin['moc']:g} " in tt and f"tot {pin['moc']-0.25:g} " not in tt


def _ca01_phong_do_chi_vdqg_cao_nhat():
    """Mục 1 (Nam 11/12): 10 trận chỉ VĐQG cao nhất + cúp châu lục; DFB-Pokal hay 2. Bundesliga ghi nhãn VĐQG → C33.8 chặn."""
    from khuon import anti
    ok=True
    for ten in ('DFB Pokal','2. Bundesliga','EFL Championship'):
        d=_anti_mau('truoc_mau.json'); d['tran'][0]['phong_do']['nha'][0]['giai']=ten
        ok=ok and any('C33.8' in x and 'phong_do.nha[0].giai' in x for x in anti.kiem_goi(d))
    return ok


CASES+=[('12','Mục 12 – chấm kết quả quy đổi thẻ vàng thứ hai như mẫu, bù đỏ thống kê tổng có mà sự kiện thiếu (09/12)',_ca12_chuan_hoa_ket_qua)]


def _ca19_mo_hinh():
    from model import evaluate
    rec=lambda home:dict(gf=1,ga=1,cf=5,ca=5,cor=10,h1=4,cards=4,home=home)
    H=[rec(True) for _ in range(10)]; A=[rec(False) for _ in range(10)]
    kv,_=evaluate(H,A,{},None,(1800,1580),(None,None),(None,None),1.0)
    se=(1800-1580+65)/220
    return abs(kv['sup']-0.25*se)<1e-9 and abs(kv['tot']-2)<1e-9 and abs(kv['cor']-10)<1e-9 and abs(kv['card']-4)<1e-9


def _ca21_he_so_giai():
    import re as _re
    from model import COEF, lgf
    from khuon.nap import he_so_giai
    from rules.a1_sync import sections
    a1={k.strip() for k in _re.findall(r'([A-Za-zÀ-ỹ ]+) \d+,\d', sections()['21'].split(':',2)[2].split('Hệ số điều chỉnh')[0])}
    return (len(COEF)==len(a1)==25 and he_so_giai('Barcelona','Arsenal')==(87.9,108.2)
            and he_so_giai('Barcelona','Real Madrid')==(None,None)
            and lgf(108.2,15.8)==1.07 and lgf(15.8,108.2)==0.93 and abs(lgf(108.2,87.9)-(108.2/87.9)**0.08)<1e-12)


def _ca25_elo_bxh():
    from khuon.nap import elo_bxh
    lg={'table':[{'data':{'table':{'all':[{'id':7,'scoresStr':'20-10','played':10}]}}}]}
    return elo_bxh(lg,7)==(1500+110*1.0,'Elo ước tính (BXH)')


def _ca_moi_muc_co_ca():
    """A1 = bộ máy: mục nào của A1 cũng phải có phần bộ máy (registry) và ít nhất 1 ca kiểm ý nghĩa."""
    from rules.a1_sync import sections
    from rules import registry as R
    co={m.split('(')[0] for m,_,_ in CASES}
    for r in R.REG.values():
        for b in ([r['buoc']] if isinstance(r.get('buoc'),str) else r.get('buoc') or []):
            if any(m==b for m,_,_ in CASES):
                co.add(str([k for k,v in R.REG.items() if v is r][0]))
    thieu=[m for m in sections() if m!='đầu' and (m not in co or int(m) not in R.REG)]
    if thieu:
        raise AssertionError(f'Mục A1 chưa có bộ máy/ca kiểm: {thieu}')
    return True


CASES += [
    ('11','Mục 11 – tệp FotMob còn hạn được dùng lại, không tra web lại',_ca11_tai_dung),
    ('12','Mục 12 – đếm thẻ: vàng 1, đỏ 2, vàng rồi đỏ trực tiếp 3, 2 vàng→đỏ 3, không tính hiệp phụ (theo sự kiện, luật Pinnacle)',_ca12_dem_the),
    ('12','Mục 12 – lượt chấm đếm thẻ theo sự kiện: vàng thứ hai không vào cột đỏ (11/12)',_ca12_cham_the_su_kien),
    ('0','Mục 0(l) – ô đủ mọi lý do thiếu nguồn hiện hành; mục thiếu theo A1 cũ ghi thêm không chặn (11/12)',_ca0l_ly_do_du),
    ('19','Mục 19 – Poisson + 25% Elo (Δ+65)/220, góc FT chéo nhà/khách, thẻ TB × trọng tài × tính chất',_ca19_mo_hinh),
    ('21','Mục 21 – bảng hệ số đúng 25 giải A1, chỉ khi khác giải, mũ 0,08, giới hạn 0,93–1,07',_ca21_he_so_giai),
    ('25','Mục 25 – Elo ước tính = 1500 + 110 × hiệu số/trận khi không có ClubElo',_ca25_elo_bxh),
    ('4','C3.2/C4.2 – J1 L5 đọc thêm dải mở rộng (chạy lại không đổi); ghi ngoài dải bị chặn',_ca_j1_dai_mo_rong),
    ('17','C17.7 – định dạng khung mọi tab như tab chuẩn PL (cột A–K), bổ sung đúng quy tắc thiếu, chạy lại không đổi',_ca_format_khung),
    ('17','C17.7 – B1 CL lấy danh sách ngày từ vùng (ONE_OF_RANGE) → không sửa quy tắc, vẫn dựng khung',_ca_b1_theo_vung),
    ('0','A1 = bộ máy – mọi mục A1 có phần bộ máy và ca kiểm (thiếu → cổng chặn)',_ca_moi_muc_co_ca),
]

def _ca06_ten_pinnacle():
    from khuon.dinh_danh import doi_key
    cap=[('Alaves','Deportivo Alavés'),('Deportivo La Coruna','Deportivo A Coruña'),('Athletic Bilbao','Athletic Club'),
         ('Bayern Munich','Bayern München'),('FC Koln','1. FC Köln'),('Stuttgart','VfB Stuttgart'),('LASK Linz','LASK'),
         ('PSV','PSV Eindhoven'),('Internazionale','Inter'),('Bodo Glimt','Bodø/Glimt'),('AC Milan','Milan'),
         ('Union Saint-Gilloise','Union St.Gilloise'),('Celje','NK Celje'),('Olympiakos','Olympiacos'),
         ('Jagiellonia Bialystok','Jagiellonia Białystok'),('Lillestrom','Lillestrøm'),
         ('JEF United Ichihara-Chiba','JEF United Chiba'),('Brighton and Hove Albion','Brighton & Hove Albion')]
    khac=[('Real Madrid','Atlético Madrid'),('Inter','Inter Miami'),('Milan','AC Monza'),('Bayern München','Borussia Dortmund')]
    return all(doi_key(a)==doi_key(b) for a,b in cap) and all(doi_key(a)!=doi_key(b) for a,b in khac)


def _ca06_mat_gia():
    from rules.cong_chan import loi_mat_gia
    tab="La Liga"
    before=[dict(range=f"'{tab}'!AQ250:BJ250",values=[[46361,'Deportivo Alavés (Nhà) – Espanyol (Khách)','x',1.935]+['']*11
                                                      +['-0,5','Deportivo Alavés',1.99,'Espanyol',1.935]])]
    xoa=[dict(cell=f"'{tab}'!BH250",value=''),dict(cell=f"'{tab}'!AT250",value='')]
    giu=[dict(cell=f"'{tab}'!BH250",value=2.01),dict(cell=f"'{tab}'!AS250",value='y')]
    loi=loi_mat_gia(before,xoa)
    return len(loi)==2 and all('C06.4' in e for e in loi) and not loi_mat_gia(before,giu)


def _ca09_ngoai_pham_vi():
    from rules.cong_chan import loi_ngoai_pham_vi
    tab="Ngoại hạng Anh"
    before=[dict(range=f"'{tab}'!AQ305:AY306",values=[[46361,'AFC Bournemouth (Nhà) – Hull City (Khách)','','','','','B',
                                                       '','Ưu tiên 1 • ★ TOP 1 khung 22:00 • Hull City +1,25 FT'],
                                                      [46361,'AFC Bournemouth (Nhà) – Hull City (Khách)','','','','','C','','x']])]
    de=[dict(cell=f"'{tab}'!AW305",value='C'),dict(cell=f"'{tab}'!AY305",value='Hull City +1,25 FT')]
    trong=[dict(cell=f"'{tab}'!AW305",value='B'),dict(cell=f"'{tab}'!AZ305",value='H1 1–0')]
    eng=[dict(tab='PL',row=305)]
    return (len(loi_ngoai_pham_vi(before,de,[dict(tab='PL',row=306)]))==2
            and not loi_ngoai_pham_vi(before,de,eng)
            and len(loi_ngoai_pham_vi(before,de,eng,cham=True))==2
            and not loi_ngoai_pham_vi(before,trong,[],cham=True))


def _ca09_ay_khop_tier():
    """C09.7 (05/12, Rayo–Levante AY260): trận không có A/B, kèo chấp bàn tier C nhưng trận có C+ ở kèo khác →
    AY ghi 'C+ ½R ở kèo khác: <tên kèo>' (không còn 'C+ ½R mô phỏng' đọc nhầm thành tier dòng); cổng chặn AY lệch tier."""
    from unittest.mock import patch
    from khuon import trinh_bay as T
    from rules.cong_chan import loi_tier_ay
    def keo(mk,t,row):
        s=dict(odds=1.9,ps=0.55,psa=0.54,pf=0.5,pm=0.55,ev=0.01,evm=0.02,side=0)
        x=dict(line=0.5,sides=[dict(odds=1.9),dict(odds=1.9)])
        return dict(mk=mk,t=t,tab='LL',row=row,s=s,x=x,notes=[],steps=[('8','tier '+t,''),('30(c)','không áp','')],elo=(1700,1650),
                    lab='Rayo Vallecano (Nhà) – Levante (Khách)',time='22:15',H=[],A=[],kv=dict(ch=5.0,ca_=4.0),cs=dict(txt='x'),
                    hn='Rayo Vallecano',an='Levante')
    bs=[keo('hc','C',260),keo('chc','C+',212)]
    with patch.object(T,'base_of',lambda b:('cửa','cửa @1,90 • mẫu 55%')), patch.object(T,'au_of',lambda b:''), \
         patch.object(T,'av_of',lambda b:''), patch.object(T.GON,'ax',lambda b:''):
        pay=T.payload({'m1':bs},46361,'nguồn')['LL']
    ay_hc,ay_chc=pay[260]['asy'][6],pay[212]['asy'][6]
    tab="La Liga"
    before=[dict(range=f"'{tab}'!AQ260:AY260",values=[[46361,'Rayo Vallecano (Nhà) – Levante (Khách)','','','','','C','','']])]
    cu=[dict(cell=f"'{tab}'!AY260",value='KHÔNG VÀO Ưu tiên/TOP (trận không có A/B) • C+ ½R mô phỏng • x • C • không vào')]
    moi=[dict(cell=f"'{tab}'!AY260",value=ay_hc)]
    sai_tier=[dict(cell=f"'{tab}'!AW260",value='C+'),dict(cell=f"'{tab}'!AY260",value=ay_hc)]
    return ('C+ ½R ở kèo khác: Chấp góc FT' in ay_hc and 'C+ ½R mô phỏng' not in ay_hc and 'C • không vào' in ay_hc
            and 'C+ • ½R' in ay_chc and 'ở kèo khác' not in ay_chc
            and len(loi_tier_ay(before,cu))==1 and not loi_tier_ay(before,moi) and len(loi_tier_ay(before,sai_tier))==1)


def _ca09_ghi_chu_tier():
    from khuon import ghi_chu_tier as GC
    tab='La Liga'; n=18
    truoc={f'AW{r}':'C' for r in range(250,250+n)} | {f'BB{r}':46361 for r in range(250,250+n)}
    truoc |= {'AW250':'A','AY250':'Ưu tiên 1 • ★ TOP 1 khung 03:00 • Espanyol +0,5 FT @1,89 • mẫu',
              'AR250':'Deportivo Alavés (Nhà) – Espanyol (Khách)','AW251':'C','AY251':'Xỉu 2,25 bàn FT @1,94 • C'}
    sau=dict(truoc, AW250='C', AY250='Espanyol +0,5 FT @2,13 • hạ theo mục 8; hạ theo mục 27 • C • không vào')
    g=GC.ke_hoach(truoc,sau,46361,'LL',{250,251},'05/12/2026')
    khong=GC.ke_hoach(truoc,truoc,46361,'LL',{250,251},'05/12/2026')
    return (len(g)==1 and g[0]['cell']=='C1' and g[0]['field']=='note' and 'tier A → C' in g[0]['value']
            and 'Ưu tiên 1 • ★ TOP 1 khung 03:00 → bỏ nhãn' in g[0]['value'] and 'hạ theo mục 8' in g[0]['value']
            and 'Xỉu 2,25' not in g[0]['value'] and khong==[] and GC.dong_tieu_de(30,2)==77)



def _ca09g_noi_ghi_chu():
    """9(g): ghi chú ghim ô C1 (không phụ thuộc ngày chọn), nối lịch sử (C1 cũ rồi cột A), xóa ghi chú 9(g) cũ ở cột A, chạy lại không trùng."""
    from khuon import ghi_chu_tier as GC
    n=18
    truoc={f'AW{r}':'C' for r in range(250,250+n)} | {f'BB{r}':46361 for r in range(250,250+n)}
    truoc |= {'AW250':'A','AY250':'Ưu tiên 1 • ★ TOP 1 khung 03:00 • Espanyol +0,5 FT @1,89 • mẫu',
              'AR250':'Deportivo Alavés (Nhà) – Espanyol (Khách)'}
    sau=dict(truoc, AW250='C', AY250='Espanyol +0,5 FT @2,13 • hạ theo mục 8 • C • không vào')
    cu={'C1':'Thay đổi tier/Ưu tiên/TOP ngày 04/12/2026 (mục 9g):\n• cũ ở C1','A52':'Ghi chú thay đổi tier cũ A52',
        'A10':'ghi chú khác (không phải 9g)'}
    g=GC.ke_hoach(truoc,sau,46361,'LL',{250},'05/12/2026',cu)
    o={e['cell']:e['value'] for e in g}
    v=o.get('C1','')
    lai=GC.ke_hoach(sau,sau,46361,'LL',{250},'05/12/2026',{'C1':v})          # sau khi ghi: không đổi gì
    trung=GC.ke_hoach(truoc,sau,46361,'LL',{250},'05/12/2026',{'C1':v})      # chạy lại kế hoạch: không nối trùng
    return (set(o)=={'C1','A52'} and o['A52']=='' and v.startswith('Thay đổi tier/Ưu tiên/TOP ngày 05/12/2026')
            and v.index('05/12/2026') < v.index('cũ ở C1') < v.index('cũ A52') and 'không phải 9g' not in v
            and lai==[] and trung==[] and GC.ke_hoach(truoc,truoc,46361,'LL',{250},'05/12/2026',None)==[])


def _ca26e_doi_hinh_co_than_trong():
    """26(e) lúc chốt: lineup mang cờ than_trong (bool, 27(f)) không được làm lỗi; cờ ⚠ trong cặp chỉ số vẫn chặn Ưu tiên."""
    from rules.engine import kiem_uu_tien
    s=dict(odds=1.9,ev=0.08,evm=0.03,psa=0.56,side=0)
    L=lambda w=False,tt=False:dict(att=(1.0,w),def_=(1.0,False),than_trong=tt)
    def b(lineup,steps=(('27','ủng hộ (đội hình chính thức)',None),)):
        return dict(chot=True,mk='tot',t='B',lineup=lineup,move=dict(back=False),s=s,steps=list(steps))
    ok=kiem_uu_tien(b((L(tt=True),L())))
    lech=kiem_uu_tien(b((L(tt=True),L()),steps=(('27','trung tính',None),)))
    chan=kiem_uu_tien(b((L(w=True,tt=True),L())))
    from rules.noi_dung import GON_loi
    gia=kiem_uu_tien(dict(chot=True,mk='hc',t='B',lineup=(L(),L()),move=None,s=s))
    ay=dict(mk='hc',asy=['','','','','B','Giá lúc 21:40 05/12','Ưu tiên 1 • x • '+str(gia)],bk='',bl='')
    return gia and 'Pinnacle' not in gia and not any('C32.1' in e for e in GON_loi(ay)) and ok is None and chan=='mục 26(e): đội hình thiếu đối chiếu hoặc phản bác' and 'lệch trụ cột' in str(lech)



def _ca06_gio_lech_nha_cai():
    """Mục 6: giá Pinnacle ghi giờ đá lệch FotMob 30 phút vẫn khớp đúng trận; khác ngày hoặc đảo sân thì không."""
    from khuon.dinh_danh import cung_tran as c
    return (c('Manchester United','Coventry City','2026-12-05T15:00:00.000Z','Manchester United','Coventry City','2026-12-05T15:30:00Z')
            and not c('A','B','2026-12-05T15:00:00Z','A','B','2026-12-06T15:00:00Z')
            and not c('A','B','2026-12-05T15:00:00Z','B','A','2026-12-05T15:00:00Z'))


def _ca32_tinh_gon():
    from khuon import gon as G
    from rules.noi_dung import GON_loi
    raw=dict(best=['A','B','C'],key=['A','D'],fm_names=['A','X','C','E','F','G','H','I','J','K','L'],
             mine=['A','B','C','E','F','G','H','I','J','K','L'],fm_pred_type='standard',shape={'DEF':4,'MID':3,'FWD':3})
    ll=dict(players={'out':[dict(name='D',evidence=[dict(reason='injury')]),dict(name='Z',evidence=[dict(reason='injury')])],
                     'unknown':[],'in':[]},xi=dict(kind='predicted',players=['A','C']),so_do='4-3-3',nhom_thieu=[])
    t=G.luc_luong('Đội',ll,raw)
    xi=G.doi_chieu_xi(raw)
    sach=dict(mk='tot',asy=['','','Mẫu','Gộp 60%','B','Giá lúc 18:30 04/12','kết luận'],bk='',bl='',nguon_chi_tiet='Pinnacle 2026-12-04T11:30Z')
    ban=dict(sach,asy=['','','Mẫu','x'*451,'B','FotMob: https://www.fotmob.com/match/1','kết luận'])
    loi=GON_loi(ban)
    return (t.startswith('Đội: chấn thương: D (+1 ít ra sân)') and 'đội hình dự kiến 4-3-3, trụ cột có thể dự bị: B' in t
            and 'khớp mô phỏng 10/11 (91%)' in xi and '⚠ lệch trụ cột: B dự bị' in xi and G.key_lech(raw)==['B dự bị']
            and not GON_loi(sach) and any('C32.1 AX' in e for e in loi) and any('C32.2 AV' in e for e in loi)
            and G.ax(dict(mk='hc',s={'odds':1.9},price_src='Pinnacle 2026-12-04T11:30:32Z'))=='Giá lúc 18:30 04/12'
            and G.ax(dict(mk='cor',s={'odds':1.9}))=='Giá người dùng gửi' and G.ax(dict(mk='cor',s={'odds':None}))=='Chờ giá'
            and '(kém đầu 2đ' in G.lich('mục tiêu x (suy từ BXH: kém đầu bảng 2 điểm, còn 3 trận theo lịch mùa)'))


def _ca32_vung_b1():
    from khuon.dinh_danh import dong_keo, HET_KEO
    from khuon.giai import GIAI
    from khuon.ke_hoach import addr, coord
    from rules.noi_dung import loi_hien_thi
    cf=GIAI['EL']; col=cf['cot']
    first,last=coord(col['ngay']+'1')[0],coord(col['loi_da']+'1')[0]
    cells={addr(c,r):'' for r in range(150,HET_KEO+1) for c in range(first,last+1)}
    for r in range(200,250): cells[f"{col['ngay']}{r}"]=46350
    row=dong_keo(cells,col,46366,'A (Nhà) – B (Khách)',['chc'],cf['vung_chc'],set())
    rule=dict(strict=True,condition=dict(type='ONE_OF_RANGE',values=[{'userEnteredValue':"='Champions League'!$BK$5:$BK$5000"}]))
    b1=[e for e in loi_hien_thi({'B1':dict(value='',dataValidation=rule),'ngay':['10/12/2026']},ma='CL',partial=True) if 'B1' in e]
    return row=={'chc':400} and HET_KEO==2199 and not b1 and cf['vung_chinh'][-1]==(600,2199)

def _ca32_khung_sach():
    from khuon import hien_thi as H
    src={'L3':'FotMob nguồn chính • Odds bàn: Pinnacle • Trọng tài: FotMob 12 tháng','AJ4':'=IF(ISNUMBER($B$1);"Nguồn";"Tắc bóng")',
         'L5':'=VSTACK(HSTACK("Trận";"Trọng tài";"Nguồn mẫu");HSTACK("Tier";"Nguồn";"x"))','AM4':'=IF(1;"";"Nguồn / phạm vi")',
         'A3':'=IF(1;"a";"Nguồn và giờ odds được lưu cùng dữ liệu.")','AJ5':'FotMob','A2':'="Elo (không có ClubElo cho J1)"'}
    bad=H.loi_nguon_khung('PL',src)
    plan=H.lam_sach_khung(src,{'A5':'=HSTACK("Tier";"Nguồn";"Mẫu")'})
    fin=dict(src); fin.update(plan)
    return (len(bad)==6 and not any('AJ5' in e for e in bad) and not H.loi_nguon_khung('PL',fin) and 'AJ5' not in plan
            and plan['A5']=='=HSTACK("Tier";"Giá lúc";"Mẫu")' and '"Phạm vi mẫu"' in plan['L5'] and '"Ghi chú"' in plan['AJ4']
            and plan['L3'].endswith('Trọng tài: mẫu 12 tháng') and H.lam_sach_khung(fin,{})=={})

def _ca32_xi_gon():
    from khuon import gon as G
    from unittest.mock import patch
    mine=['Jano ter Horst','Raphael Obermair','Laurin Ulrich','Gabriel Vidović','Marvin Pieringer']+[f'Cầu thủ {i}' for i in range(6)]
    off=['Felix Götze','Tom Baack','Clemens Lippmann','Ruben Müller','Deniz Zeitler']+[f'Cầu thủ {i}' for i in range(6)]
    r={'mine':mine,'fm_names':off,'fm_pred_type':'standard'}
    with patch.object(G,'tru_cot',return_value=mine[:5]):
        bk,ay=G.doi_chieu_xi(r),G.doi_chieu_xi(r,ngan=True)
    dai='x'*1060+' • Mục 16(c1)(d): thiếu dữ liệu – chưa có giá đối chứng/cặp giá trước và sau'
    return (len(G.rut_gon_ay(dai))<=1100 and G.rut_gon_ay('ngắn – lưu ý ')=='ngắn – lưu ý '
            and ay=='khớp mô phỏng 6/11 (55%) • ⚠ lệch 5 trụ cột → thận trọng' and len(bk)<230
            and 'vào Götze, Baack' in bk and 'ter Horst, Obermair, Ulrich, Vidović, Pieringer dự bị' in bk)

def _ca32_bk_gioi_han():
    """C32.2 (05/12): ô BK do bộ máy sinh luôn ≤ GIOI_HAN['BK'] kể cả khi XI chính thức lệch nhiều người ở cả hai đội."""
    from khuon import gon as G, trinh_bay as T
    from unittest.mock import patch
    def doi(tag):
        mine=[f'Cầu Thủ Dài Tên {tag}{i} Nakamura' for i in range(11)]
        off=[f'Người Vào Rất Dài {tag}{i} Yamamoto' for i in range(9)]+mine[:2]
        idx={k:{'rel':1.02,'rel_fm':0.97} for k in ('att','def','all')}
        return {'mine':mine,'fm_names':off,'fm_pred_type':'standard','idx':idx,'shape':{'DEF':4,'MID':4,'FWD':2}}
    raw=[doi('A'),doi('B')]
    b={'hn':'Urawa Red Diamonds','an':'Nagoya Grampus','luc_luong':({'so_do':'4-4-2'},{'so_do':'3-4-2-1'})}
    with patch.object(G,'tru_cot',side_effect=lambda r: r['mine'][:6]):
        full=T._bk_text(b,raw,0); bk=T.bk_text(b,raw)
    return (len(full)>G.GIOI_HAN['BK'] and len(bk)<=G.GIOI_HAN['BK'] and bk.startswith('ĐỘI HÌNH (mục 27)')
            and bk.count('tấn công')==2 and bk.count('khớp mô phỏng 2/11')==2 and '4-4-2' in bk and '3-4-2-1' in bk
            and 'thận trọng' in bk)

def _ca32_av_muc_tieu():
    """C32.2 (11/12, J1 12/12): ô AV chấp bàn rút gọn dần chữ mục tiêu dài (bản tin Anti) để ≤ GIOI_HAN['AV_hc'],
    vẫn giữ Mục 7, Mục 23, cờ (a)(b)(c) và ý chính của mục tiêu; mục tiêu ngắn giữ nguyên."""
    from khuon import gon as G, trinh_bay as T
    dai='Đua trụ hạng – chỉ hơn nhóm xuống hạng 3 điểm, '+'không thắng 4 trận gần nhất, bão chấn thương, '*12+'; thêm ghi chú'
    S=lambda g:dict(rest=7,tired=False,rot=False,next='J. League gặp X ngày 19/12 (sau 7 ngày)',rank='#16 (19 điểm)',goal=g)
    b=dict(hn='Cerezo Osaka',an='Machida Zelvia',sched=(S(dai),S(dai)),luc_luong=(None,None),xi_chi_tiet=(None,None))
    full=T.truoc_tran(b,0); m1=T.truoc_tran(b,1); m2=T.truoc_tran(b,2)
    ngan=G.muc_tieu_gon('Đua vô địch',3)=='Đua vô địch' and G.muc_tieu_gon(dai,0)==dai
    return (ngan and len(full)>len(m1)>len(m2) and m2.count('mục tiêu Đua trụ hạng,')==2 and 'Mục 7:' in m2 and 'Mục 23:' in m2
            and m2.count('(c) không cờ hết động lực')==2 and len(G.muc_tieu_gon(dai,1))<=160)

def _ca33_t20_lui_goi_truoc():
    """33(d) 't20 trước truoc' (12/12 Ipswich – Newcastle): gói t20 thiếu một kèo → lấy giá gói trước gần nhất, không mất giá (C06.4)."""
    from khuon.anti import gia_chinh
    g=lambda tt,l,a,b:dict(tt=tt,loai_moc='chinh',ky='FT',moc=l,gia1=a,gia2=b,nha_cai='Pinnacle',thoi_diem='T')
    tc={'PL':{'Ipswich Town – Newcastle United':dict(gia=[g('cor',10.5,1.9,1.9)],
        gia_goi_truoc=[dict(goi='truoc.json',thu_luc='2026-12-12T10:00:00+07:00',gia=[g('card',4,1.758,2.09)])])}}
    the=gia_chinh(tc,'PL','Ipswich Town','Newcastle United','card')
    goc=gia_chinh(tc,'PL','Ipswich Town','Newcastle United','cor')
    return (the and the[0]==(4.0,1.758,2.09) and 'gói 2026-12-12T10:00' in the[2] and goc==((10.5,1.9,1.9),'T','Pinnacle')
            and gia_chinh(tc,'PL','Ipswich Town','Newcastle United','chc') is None)

CASES+=[('33','Mục 33(d) – gói t20 thiếu kèo thì lùi về giá gói trước gần nhất, không xóa giá đang có (12/12)',_ca33_t20_lui_goi_truoc)]


def _ca33_bo_xi_truoc():
    """Mục 7 + 33 (11/12, J1 12/12): XI dự kiến từ gói Anti bỏ qua nguồn 'FotMob (lastStarting11)'/lastMatch,
    lấy nguồn dự kiến kế tiếp đủ 11 người; chỉ có XI trận trước → không có XI dự kiến."""
    from khuon import anti as AN
    xi=lambda t:[f'{t}{i}' for i in range(11)]
    d=dict(giai_doan='truoc',thu_luc='2026-12-11T14:07:00+07:00')
    m=dict(doi_hinh=dict(nha=dict(nguon_du_kien=[dict(nguon='FotMob (lastStarting11)',so_do='4-4-2',xi=xi('A'))]),
                         khach=dict(nguon_du_kien=[dict(nguon='FotMob (lastStarting11)',so_do='3-4-2-1',xi=xi('B')),
                                                   dict(nguon='Forebet (11/12)',so_do='3-4-2-1',xi=xi('C'))])))
    n=AN._tin_doi(m,'nha',d); k=AN._tin_doi(m,'khach',d)
    return 'pred' not in n and k.get('pred','').startswith('3-4-2-1 • C0')

def _ca27_khop_ten():
    """Mục 27(c)(d) (11/12, J1 12/12): XI dự kiến nguồn ngoài ghép được tên viết khác (thêm/bớt tên đệm, họ),
    không ghép khi mơ hồ hoặc chỉ trùng từ ngắn."""
    import lineup as LU
    P={1:{'name':'Henry Mochizuki'},2:{'name':'Juanpe'},3:{'name':'Kosuke Nakamura'},4:{'name':'Takuma Nakamura'},5:{'name':'Shu Kurata'}}
    return (LU.khop_ten('Henry Heroki Mochizuki',P)==1 and LU.khop_ten('Juanpe Jiménez',P)==2
            and LU.khop_ten('Nakamura',P) is None and LU.khop_ten('Kosuke Nakamura',P)==3 and LU.khop_ten('Shu',P) is None
            and __import__('khuon.gon',fromlist=['du_bi']).du_bi({'best':['Henry Mochizuki','Juanpe','Shu Kurata']},
                {'xi':{'players':['Henry Heroki Mochizuki','Juanpe Jiménez']+[f'X{i}' for i in range(9)]}})==['Shu Kurata']
            and __import__('khuon.gon',fromlist=['du_bi']).du_bi({'best':['Shu Kurata'],'mine':['X']},{})==[])

def _ca27_ten_hai_cach():
    """Lỗi 02/01: nguồn đội hình ghi 'Fatawu Issahaku', mẫu ghi 'Abdul Fatawu' → máy tính nhầm là vắng (Ipswich khớp 6/11 thay vì 7/11)."""
    import lineup as LU
    P={1:{'name':'Abdul Fatawu'},2:{'name':'Jack Clarke'}}; Q={1:{'name':'Fatawu Issahaku'}}
    return (LU.khop_ten('Fatawu Issahaku',P)==1 and LU.khop_ten('Abdul Fatawu',Q)==1
            and LU.khop_ten('Abdul Rahman',P) is None and LU.khop_ten('Fatawu Issahaku',{2:{'name':'Jack Clarke'}}) is None)
CASES+=[('27','Ghép đúng cầu thủ có hai tên khác hẳn nhau (Abdul Fatawu / Fatawu Issahaku)',_ca27_ten_hai_cach)]

def _ca8_lech_tt_goc_ft():
    """Mục 8 (PR 86, 11/12): kiem_lech_tt (cổng) tính lại EV góc FT theo trọng số 10/30/60, kèo khác 40/30/30."""
    from rules import kiem_lech_tt as KL
    import datetime as _dt
    def row(mk,w):
        o,oo=1.9,1.95; pf=(1/o)/(1/o+1/oo); pm=0.6; ps=0.55; psa=(ps+pf)/2
        ev=o*(w[0]*pm+w[1]*psa+w[2]*pf)-1
        return dict(mk=mk,odds=o,pf=pf,sides=[{'odds':o},{'odds':oo}],side=0,evm=pm*o-1,ps=ps,psa=psa,ev=ev,
                    steps=[],time='21:00',tab='PL',row=300,lab='A – B',t='C',notes=[])
    ok=lambda r:not KL.kiem([r],_dt.date(2026,12,12))[0]
    return ok(row('cor',(0.1,0.3,0.6))) and ok(row('h1',(0.4,0.3,0.3))) and not ok(row('cor',(0.4,0.3,0.3)))

def _ca8_lech_tt_sang_nam():
    """Lỗi 30/12: chạy kiem_lech_tt theo tên tệp engine_02-01 bị hiểu là 02/01/2026 (trước mốc 10/30/60) → báo sai góc FT."""
    from rules import kiem_lech_tt as KL
    import datetime as _dt
    return KL.ngay_tep(2,1)==_dt.date(2027,1,2) and KL.ngay_tep(30,6)==_dt.date(2027,6,30) and KL.ngay_tep(31,12)==_dt.date(2026,12,31)
CASES+=[('8','kiem_lech_tt đọc đúng năm từ tên tệp engine_<dd-mm> khi sang 2027',_ca8_lech_tt_sang_nam)]

def _ca9g_ly_do_ev():
    """Mục 9(g) (11/12): ghi chú C1 luôn có lý do – AY không có câu Mục 8/9 thì lấy EV mới + nhận định sau kỳ vọng."""
    from khuon import ghi_chu_tier as GC
    ay='Xỉu 9,5 góc FT @1,92 • mẫu 65% / hòa vốn 52% • EV +1,4% (mô hình 57%) • kỳ vọng 8,8 góc • EV dưới 2% sau khi co mẫu về thị trường • C • không vào'
    tr={'AW300':'B','AY300':'Ưu tiên 1 • ★ TOP 1 khung 20:00 • '+ay.replace('• C •','• B •'),'AR300':'Levante (Nhà) – Alavés (Khách)'}
    sau={'AW300':'C','AY300':ay,'AR300':'Levante (Nhà) – Alavés (Khách)'}
    out=GC.ke_hoach(tr,sau,46368,'LL',{300},'12/12/2026',{})
    v=out[0]['value'] if out else ''
    return '(EV +1,4%; EV dưới 2% sau khi co mẫu về thị trường)' in v and 'tier B → C' in v

CASES+=[
    ('9','Mục 9(g) – ghi chú C1 luôn có lý do: EV mới + nhận định khi AY không có câu Mục 8/9 (11/12)',_ca9g_ly_do_ev),
    ('8','Mục 8 – cổng kiểm lệch thị trường tính EV góc FT theo trọng số 10/30/60 (PR 86, 11/12)',_ca8_lech_tt_goc_ft),
    ('27','Mục 27(c)(d) – XI dự kiến nguồn ngoài ghép tên viết khác (tên đệm/họ), không ghép khi mơ hồ (11/12)',_ca27_khop_ten),
    ('7','Mục 7/33 – XI dự kiến từ gói Anti bỏ qua XI trận trước (lastStarting11), lấy nguồn dự kiến kế tiếp (11/12)',_ca33_bo_xi_truoc),
    ('32','C32.2 – ô AV chấp bàn rút gọn dần chữ mục tiêu dài, giữ Mục 7/23 và cờ (a)(b)(c) (11/12)',_ca32_av_muc_tieu),
    ('32','C32.2 – XI chính thức: AY chỉ % khớp + số trụ cột lệch, BK tên gọn (không vượt giới hạn ô khi chốt)',_ca32_xi_gon),
    ('32','C32.2 – ô BK bộ máy sinh luôn ≤ 600 ký tự: rút gọn dần, giữ sơ đồ, 3 chỉ số, % khớp, cảnh báo trụ cột (05/12)',_ca32_bk_gioi_han),
    ('32','C32.4 – khung hàng 1–5 (cả nhánh ngày cũ) không còn tên nguồn/tiêu đề Nguồn; bộ máy tự làm sạch, giá trị tràn bỏ qua',_ca32_khung_sach),
    ('32','Mục 32 – vùng dòng nới (chấp góc 400–599, kèo chính tới 2199) và B1 CL tự lấy ngày từ danh sách',_ca32_vung_b1),
    ('32','Mục 32 – Sheet không tên nguồn/link, ô không vượt giới hạn, đội hình gọn (trụ cột), XI chính thức % khớp + lệch trụ cột',_ca32_tinh_gon),
    ('6','Mục 6 – tên Pinnacle (Arcadia) khớp FotMob ở 6 giải (Alaves, Deportivo La Coruna, Bayern Munich, Bodø, Białystok…)',_ca06_ten_pinnacle),
    ('6','C06.4 – kế hoạch xóa trống giá/mốc/cửa đang có trên Sheet bị chặn; điền giá hoặc giữ nguyên thì qua',_ca06_mat_gia),
    ('9','Mục 9(g) – đổi tier/Ưu tiên/TOP so với Sheet → ghi chú ô C1 (không ghi giá trị); không đổi → không ghi',_ca09_ghi_chu_tier),
    ('9','Mục 9(g) – ghi chú ghim ô C1 (không phụ thuộc ngày chọn), nối lịch sử (phần mới lên đầu), chuyển + xóa ghi chú 9(g) cũ ở cột A, chạy lại không trùng',_ca09g_noi_ghi_chu),
    ('6','Mục 6 – giá nhà cái ghi giờ đá lệch ≤ 3 giờ vẫn khớp đúng cặp đội (Man Utd – Coventry 15:00 vs 15:30), khác ngày/đảo sân không khớp',_ca06_gio_lech_nha_cai),
    ('26','Mục 26(e) – đội hình có cờ than_trong (lệch trụ cột 27(f)) không làm lỗi kiểm tra kép; cặp chỉ số có ⚠ vẫn chặn Ưu tiên',_ca26e_doi_hinh_co_than_trong),
    ('9','C09.5 – lượt chốt/phân tích không đổi tier/Ưu tiên/TOP dòng ngoài trận của lượt; lượt chấm không đổi AW/AY',_ca09_ngoai_pham_vi),
    ('9','C09.7 – AY khớp tier AW của chính dòng: trận có C+ ở kèo khác ghi "C+ ½R ở kèo khác: <kèo>"; cụm "C+ ½R mô phỏng" bị chặn (05/12)',_ca09_ay_khop_tier),
]

def _ca13_ve_mau34():
    """Mục 13 – vé tab 'Kèo đã vào': ghi chú K sinh bằng khuon/ve_that.py tái tạo đúng từng ký tự dòng 34 (Nam 05/12) và chấm đúng các mốc."""
    from khuon import ve_that
    return not ve_that.tu_kiem()

CASES+=[('13',"Mục 13 – ghi chú kết quả + nguyên nhân vé 'Kèo đã vào' theo mẫu dòng 34 (khuon/ve_that.py)",_ca13_ve_mau34)]

def _ca17_cl_j5():
    """C17.7 – tab CL: khối phong độ/trọng tài nằm ở J5 (khung CL lệch 3 cột), audit kiểm J5 chứ không kiểm L5 (08/12)."""
    from khuon.giai import GIAI
    k=GIAI['CL']['cot']['khoi']
    dung={'J5':{'formula':f'=FILTER(${k}$3000:${k}$3399) • TRỌNG TÀI CÁC TRẬN'},'L5':{'value':'Ngày lịch sử'}}
    thieu={'J5':{'formula':'=FILTER(X)'},'L5':{'value':'Ngày lịch sử'}}
    loi=lambda r:[e for e in loi_hien_thi(r,ma='CL',partial=True) if 'TRỌNG TÀI' in e]
    return not loi(dung) and any('J5' in e for e in loi(thieu)) and not any('J5' in e for e in [
        x for x in loi_hien_thi({'L5':{'formula':f'=FILTER(${GIAI["EL"]["cot"]["khoi"]}$3700) TRỌNG TÀI CÁC TRẬN'}},ma='EL',partial=True)])

CASES+=[('17','C17.7 – tab CL kiểm khối phong độ/trọng tài ở J5 (không kiểm L5 như các tab khác)',_ca17_cl_j5)]

def _ca06_gia_nguoi_dung_ban():
    """Mục 6 (Nam 08/12): người dùng gửi giá chấp/tài xỉu bàn → chỉ dùng giá đó, không gọi Pinnacle; chưa gửi → Pinnacle."""
    from khuon import nguon as ng
    goi=[]
    def pin():
        goi.append('pin'); return {'hc':(-0.5,1.9,1.9)}
    co,vet=ng.resolve('price',{ng.USER:lambda:{'hc':(-0.25,1.98,1.92),'source':ng.USER},ng.PIN:pin},market='hc')
    khong,vet2=ng.resolve('price',{ng.USER:lambda:None,ng.PIN:pin},market='hc')
    from khuon import gon as G
    return (co['hc']==(-0.25,1.98,1.92) and vet['nguon']==ng.USER and vet['da_thu']==[ng.USER] and goi==['pin']
            and khong['hc']==(-0.5,1.9,1.9) and vet2['da_thu']==[ng.USER,ng.PIN]
            and G.ax(dict(mk='hc',s={'odds':1.98},price_src='người dùng'))=='Giá người dùng gửi')

def _ca15_khong_gia_the():
    """Mục 15 (08/12): trận không có giá thẻ chỉ xét số liệu góc; có giá thẻ xét cả góc và thẻ; J1 chỉ góc."""
    from rules.engine import so_mau_15
    H=[dict(cor=10,cards=None)]*3+[dict(cor=10,cards=3)]*7
    A=[dict(cor=9,cards=2)]*10
    return (so_mau_15('EL',H,A,can_the=False)==(10,10) and so_mau_15('EL',H,A)==(7,10)
            and so_mau_15('J1',H,A)==(10,10))

def _ca31_khong_gap():
    """Mục 31(a) (08/12): FotMob trả lời không có trận đủ điều kiện 5 năm → đủ nguồn; không có phần H2H → đi tiếp chuỗi, hết chuỗi thiếu nguồn."""
    from khuon import nguon as ng
    du,vet=ng.resolve('h2h',{ng.FM:lambda:[],ng.ESPN:lambda:None})
    thieu,vet2=ng.resolve('h2h',{ng.FM:lambda:None,ng.ESPN:lambda:None})
    return (du==[] and vet['trang_thai']==ng.OK and vet['nguon']==ng.FM
            and thieu is None and vet2['trang_thai']==ng.MISSING
            and not ng.reason('hc','phan_tich',{k:(vet if k=='h2h' else ng.report([ng.chain(k,'hc')[0]],source=ng.chain(k,'hc')[0])) for k in ng.REQUIRED['hc']['phan_tich']})
            # H2H chỉ ghi chú (Nam 08/12): thiếu H2H cũng KHÔNG là mục bắt buộc 0(l), không hạ tier
            and all('h2h' not in ng.REQUIRED[mk][ph] for mk in ng.REQUIRED for ph in ('phan_tich','chot'))
            and not ng.reason('tot','phan_tich',{k:(vet2 if k=='h2h' else ng.report([ng.chain(k,'tot')[0]],source=ng.chain(k,'tot')[0])) for k in [*ng.REQUIRED['tot']['phan_tich'],'h2h']}))

def _ca06_c065():
    """C06.5 (08/12): kèo người dùng gửi giá mà bộ máy/Sheet thiếu hoặc lệch giá → cổng chặn; đủ đúng → qua."""
    import json,tempfile,datetime as dt
    from rules.cong_chan import loi_gia_nguoi_dung
    with tempfile.NamedTemporaryFile('w',suffix='.json',delete=False) as f:
        json.dump({'EL':{'Omonia Nicosia – Celtic':{'chc':[0.5,1.99,1.83]}}},f); p=f.name
    rec=dict(tab='EL',mk='chc',row=210,lab='Omonia Nicosia (Nhà) – Celtic (Khách)',line=0.5,odds=1.99,
             sides=[dict(side=0,odds=1.99),dict(side=1,odds=1.83)])
    ngay=dt.date(2026,12,11)
    dung=loi_gia_nguoi_dung(ngay,[rec],['EL'],{'EL':{'210':{'asy':['','1,99']}}},gia=p)
    mat=loi_gia_nguoi_dung(ngay,[dict(rec,odds=None,sides=[dict(side=0,odds=None),dict(side=1,odds=None)])],['EL'],gia=p)
    trong=loi_gia_nguoi_dung(ngay,[rec],['EL'],{'EL':{'210':{'asy':['','']}}},gia=p)
    thieu=loi_gia_nguoi_dung(ngay,[dict(rec,mk='tot')],['EL'],gia=p)          # trận trong lượt thiếu kèo có giá → chặn
    ngoai=loi_gia_nguoi_dung(ngay,[dict(rec,lab='Viking (Nhà) – Brann (Khách)')],['EL'],gia=p)  # trận ngoài lượt --tran → không xét
    return not dung and mat and trong and thieu and not ngoai

CASES+=[('6','C06.5 – mọi kèo người dùng gửi giá phải có đúng mốc + giá trong bộ máy và ô giá trên Sheet, thiếu/lệch là chặn, chỉ xét trận trong lượt (08/12)',_ca06_c065)]

CASES+=[('6','Mục 6 – người dùng đã gửi giá chấp/tài xỉu bàn thì chỉ dùng giá đó, không lấy Pinnacle (Nam 08/12)',_ca06_gia_nguoi_dung_ban),
        ('15','Mục 15 – trận không có giá thẻ (người dùng bỏ kèo thẻ) chỉ xét số liệu góc (08/12)',_ca15_khong_gia_the),
        ('31','Mục 31(a) – không có trận đối đầu đủ điều kiện 5 năm là đủ nguồn, không áp 0(l) (08/12)',_ca31_khong_gap)]


# ---- A1 mục 12 (Nam 22/12, luật Pinnacle): thẻ HLV, dự bị, cầu thủ đã thay ra không tính ----
def _ca12_khong_tinh_the_ngoai_san():
    from khuon.nap import diem_the, the_su_kien
    ev=[{'type':'Card','card':'Yellow','isHome':False,'cardDescription':{'localizedKey':'coach','defaultText':'Coach'}},
        {'type':'Card','card':'Yellow','isHome':True,'cardDescription':{'localizedKey':'not_on_pitch','defaultText':'Not on pitch'}},
        {'type':'Card','card':'Red','isHome':False}]
    md={'content':{'matchFacts':{'events':{'events':ev}}}}
    chi_hlv={'content':{'matchFacts':{'events':{'events':ev[:2]}}}}
    return the_su_kien(md)==((0,0),(0,1)) and diem_the(md,(1,1),(0,1))==2 and diem_the(chi_hlv,(1,1),(0,0))==0


# ---- A1 mục 33: gói dữ liệu Antigravity (khuôn anti-1, cổng C33) ----
def _anti_mau(ten):
    import json as _js
    return _js.loads((Path(__file__).resolve().parents[1]/'khuon'/'anti_mau'/ten).read_text(encoding='utf-8'))

def _ca33_mau_dat():
    """Hai mẫu chuẩn (dựng từ tệp Nam 10/12) đạt khuôn 0 lỗi."""
    from khuon.anti import kiem_goi
    return kiem_goi(_anti_mau('truoc_mau.json'))==[] and kiem_goi(_anti_mau('t20_mau.json'))==[]

def _ca33_thieu_truong_chan():
    """Thiếu trường bắt buộc không có lý do ở 'thieu' → chặn đúng mã; có lý do → đạt."""
    from khuon.anti import kiem_goi
    d=_anti_mau('truoc_mau.json'); m=d['tran'][0]
    m['trong_tai']['mau_12_thang'].pop('pen'); m['gia']=[g for g in m['gia'] if g['tt']!='cor']
    m['phong_do']['nha'][0]['nhom']='Cúp QG'
    loi=kiem_goi(d)
    ok1=any('C33.3' in x and 'pen' in x for x in loi) and any('C33.7' in x and 'gia.cor' in x for x in loi) \
        and any('C33.8' in x and 'nhom' in x for x in loi)
    m['phong_do']['nha'][0]['nhom']='VĐQG'
    m['thieu']+= [{'muc':'trong_tai.mau_12_thang.pen','ly_do':'nguồn không ghi pen'},{'muc':'gia.cor','ly_do':'nhà cái chưa mở kèo góc'}]
    return ok1 and kiem_goi(d)==[]

def _ca33_t20_khung_gio():
    """Gói t20 chụp sớm hơn 35 phút trước giờ đá, hoặc XI chưa đủ 11 → chặn."""
    from khuon.anti import kiem_goi
    d=_anti_mau('t20_mau.json'); d['thu_luc']='2026-12-09T23:30:00+07:00'
    a=any('C33.2' in x for x in kiem_goi(d))
    d=_anti_mau('t20_mau.json'); d['tran'][0]['doi_hinh']['nha']['xi']=d['tran'][0]['doi_hinh']['nha']['xi'][:10]
    b=any('C33.5' in x and 'xi' in x for x in kiem_goi(d))
    return a and b

def _ca33_nap_gia_va_tin():
    """Nạp gói: chỉ giá Pinnacle chấp/tài xỉu bàn vào bản giá (chay.pin đọc được); góc/thẻ chỉ vào tham chiếu; bản tin đủ lực lượng + XI chính thức."""
    import json as _js, tempfile, shutil
    from khuon import anti
    with tempfile.TemporaryDirectory() as tmp:
        g=Path(tmp)/'goi'/'2026-12-10'; g.mkdir(parents=True)
        for f in ('truoc_mau.json','t20_mau.json'):
            shutil.copy(Path(__file__).resolve().parents[1]/'khuon'/'anti_mau'/f,g/f)
        r=anti.nap('2026-12-10',thu_muc=Path(tmp)/'goi',thu_muc_gia=Path(tmp)/'gia')
        ev=_js.loads((Path(tmp)/'gia'/'pinnacle_soccer_uefa_champs_league.json').read_text())
        tc=_js.loads((Path(tmp)/'gia'/'anti_tham_chieu.json').read_text())
        tin=_js.loads((g/'luc_luong.json').read_text())
    keys={m['key'] for e in ev for m in e['bookmakers'][0]['markets']}
    ars=next(e for e in ev if e['home_team']=='Arsenal')
    hc=next(m for m in ars['bookmakers'][0]['markets'] if m['key']=='spreads')['outcomes']
    betis=tin['CL']['2026-12-10']['Real Betis']
    return (r['tran']==2 and keys=={'spreads','totals'} and hc[0]['point']==-0.25 and hc[0]['price']==2.03
            and any(x['tt']=='cor' for x in tc['CL']['Arsenal – Real Madrid']['gia'])
            and len(betis['official']['players'])==11
            and any(p['name']=='Bukayo Saka' and p['status']=='out' for p in tin['CL']['2026-12-10']['Arsenal']['players'])
            and tin.get('kiem_luc_utc'))

def _ca33_gia_nguoi_dung_truoc():
    """Gói Anti không vượt giá Nam: chuỗi giá bàn vẫn đặt giá người dùng trước bản giá Pinnacle (mục 6, 33(d))."""
    from khuon import nguon as NG
    return NG.SOURCES['price'][0]==NG.PIN and 'USER' in dir(NG)

def _ca33_khong_goi_khong_chan():
    """Không có gói cho ngày → nap trả None, bộ máy nạp như cũ."""
    import tempfile
    from khuon import anti
    with tempfile.TemporaryDirectory() as tmp:
        return anti.nap('2026-12-10',thu_muc=tmp,thu_muc_gia=tmp) is None

def _ca01_mau_theo_ngay_dong():
    """Mục 1 (16/12 J1 17:00): cỡ mẫu 10/15 theo ngày đá của dòng kèo (ser), không theo ô đầu dòng phong độ."""
    import datetime as dt
    from rules.noi_dung import loi_phong_do
    lab='A (Nhà) – B (Khách)'
    def rows(ngay):
        return {'150':dict(mk='hc',lab=lab,ser=(ngay-dt.date(1899,12,30)).days)}
    def form():
        out=[]
        for team in ('A','B'):
            g=f'{team} • {lab}'
            out+=[['DANH SÁCH KÈO',g,f'{30-i:02d}/11/2026','X','Nhà','J1 League']+['1']*20 for i in range(10)]
            out.append(['',g,'TB 10 trận']+['']*23)
        return out
    loi16=[e for e in loi_phong_do(rows(dt.date(2026,12,16)),form()) if 'mẫu dưới' in e]
    loi17=[e for e in loi_phong_do(rows(dt.date(2026,12,17)),form()) if 'mẫu dưới' in e]
    return not loi16 and len(loi17)==2

CASES+=[('1','Mục 1 – cỡ mẫu 10/15 theo ngày đá của dòng kèo, trận 16/12 chỉ cần 10 (16/12)',_ca01_mau_theo_ngay_dong)]


_AY226_BL_1912='Ưu tiên 1 • ★ TOP 1 khung 02:30 • Werder Bremen +4,5 góc FT @1,94 • mẫu 68% / hòa vốn 51% • EV +8,4% (mô hình 59%) • kỳ vọng góc 7,2–3,5 • ⚡ KÈO CHẾT SỚM (mục 34h): đã vào Werder Bremen +4,5 góc; chết sớm khi Bayern München hơn Werder Bremen ≥ 8 góc hết H1 • mẫu chết rõ 2/13: Tài góc 10,5 1/2, Bayern München -2 bàn 0/2 • gỡ: Tài góc live (mẫu mỏng), giá ≥ 1,80, tiền ½ kèo gốc (≤ kèo gốc) • live: Bayern München hơn Werder Bremen ≥ 8 góc hết H1 → vào gỡ; đến HT chưa xảy ra → giữ, không gỡ • Mục 16(c1)(d): thiếu dữ liệu – chưa có giá đối chứng/cặp giá trước và sau • Mục 14(2): cửa dưới gặp đội mạnh hơn 296 Elo – lưu ý (EL 27/11 thua 2/3), không hạ • Mục 27: đội hình ủng hộ (Bayern München tấn công 0.88) – điểm cộng, không nâng • Mục 37(a) ĐÁNH GIÁ SÂU: Bayern München khớp 8/11 (73%); Werder Bremen khớp 10/11 (91%), vắng chủ lực hàng công: Chuki – đánh giá chi tiết vai trò người vắng, người thay, hướng tấn công cánh trước khi giữ tier • Mục 31: H2H 5/8 (62%) • cùng sân 3/4 (75%) • Cờ: KHẮC TINH • Mục 27(f): Bayern München: khớp mô phỏng 8/11 (73%) • ⚠ lệch 2 trụ cột → thận trọng | Werder Bremen: khớp mô phỏng 10/11 (91%) • ⚠ lệch 1 trụ cột → thận trọng • Đã kiểm quy chuẩn: 6 ✓; 15 ✓; 16 thiếu dữ liệu; 8 = B; 30(c) ✓; 14(8) ✓; 14(8b) ✓; 14(2) ✓; 27 ✓; 23 ✓; 37(a) đánh giá sâu; 7 ✓; 31 ✓; 34 không áp; 34h ✓; 9 Ưu tiên 1 • ★ TOP 1 khung 02:30 • đã qua mục 26(e) • [Thử mục 8 (a)(b); tier cách cũ: B].'

def _ca32_ay_rut_them():
    """C32.2 (19/12 BL Bayern – Bremen AY226 chấp góc, nguyên văn 1.415 ký tự lượt chốt): rút gọn ≤ 1.100 mà vẫn giữ
    NGUYÊN cụm 'Đã kiểm quy chuẩn' (cổng 0(j), C07/C23/C27/C31 đọc nguyên văn) và 'Mục 31: H2H' (C31 đòi AV/AY khớp),
    giữ kịch bản/kèo gỡ/cách đi 34h và cờ 37(a)."""
    from khuon import gon
    a=_AY226_BL_1912; r=gon.rut_gon_ay(a)
    kiem=a.partition('Đã kiểm quy chuẩn: ')[2].split(' • [',1)[0].removesuffix('.')
    return (len(a)>1100 and len(r)<=1100 and kiem in r and 'Mục 31: H2H 5/8 (62%) • cùng sân 3/4 (75%) • Cờ: KHẮC TINH' in r
            and all(k in r for k in ('⚡ KÈO CHẾT SỚM (mục 34h)','gỡ:','live:','Mục 37(a) ĐÁNH GIÁ SÂU','Chuki'))
            and gon.rut_gon_ay('ngắn • Đã kiểm quy chuẩn: 6 ✓; 31 ✓.')=='ngắn • Đã kiểm quy chuẩn: 6 ✓; 31 ✓.')

CASES+=[('32','C32.2 – AY quá dài (BL 19/12 AY226 thật): rút ≤ 1.100, giữ nguyên cụm Đã kiểm + H2H mục 31 cho cổng (19/12)',_ca32_ay_rut_them)]


_AY_PL_3012='Tottenham Hotspur -0,5 góc FT @1,95 • mẫu 57% / hòa vốn 51% • EV +9,4% (mô hình 64%) • kỳ vọng góc 6–4,2 • hạ theo mục 27; hạ theo mục 37(a) • C • không vào • Mục 27: đội hình phản bác (Tottenham Hotspur tấn công 0.94 (ít góc hơn) ≤ 0,90 so với mẫu) → hạ 1 bậc • Mục 23(b): Tottenham Hotspur đá Premier League gặp Man City ngày 03/01 (sau 4 ngày) → NGUY CƠ XOAY TUA • Mục 23(b): Brighton & Hove Albion đá Premier League gặp Man United ngày 02/01 (sau 3 ngày) → nguy cơ xoay tua, cộng cửa đối thủ • Mục 37(a): XI chính thức khớp < 80% – Tottenham Hotspur khớp 7/11 (64%), vắng chủ lực hàng công: James Maddison, Mohammed Kudus, Dominic Solanke (cánh: Mohammed Kudus) → chấp góc về C • Mục 31: H2H 4/10 (40%) • cùng sân 2/5 (40%) • Cờ: KHẮC TINH • Mục 9: đội hình chính thức phản bác (mục 27f) • Mục 27(f): Tottenham Hotspur: khớp 7/11 (64%) • ⚠ lệch 4 trụ cột | Brighton & Hove Albion: khớp 9/11 (82%) • ⚠ lệch 2 trụ cột • Đã kiểm quy chuẩn: 6 ✓; 15 ✓; 16 thiếu dữ liệu; 8 = B; 30(c) ✓; 14(8) ✓; 14(8b) ✓; 14(2) không áp; 27 → C+; 23 ✓; 37(a) → C; 7 ✓; 31 ✓; 34 không áp; 9 đội hình chính thức phản bác (mục 27f).'

def _ca32_ay_ten_giai():
    """C32.2 (30/12 PL Tottenham – Brighton chấp góc, nguyên văn 1.298 ký tự, rút còn 1.112 bị cổng chặn): tên giải viết tắt ở bước cuối."""
    from khuon import gon
    a=_AY_PL_3012; r=gon.rut_gon_ay(a)
    kiem=a.partition('Đã kiểm quy chuẩn: ')[2].split(' • [',1)[0].removesuffix('.')
    return len(a)>1100 and len(r)<=1100 and kiem in r and 'Mục 31: H2H 4/10 (40%)' in r and 'Mục 37(a)' in r

CASES+=[('32','C32.2 – AY quá dài có hai câu xoay tua (PL 30/12 thật): viết tắt tên giải, giữ cụm Đã kiểm + H2H (30/12)',_ca32_ay_ten_giai)]


def _ca14_giu_gia_khung_sau():
    """Mục 14(1) (31/12): chốt khung 02:30 không được ghi đè giá lúc phân tích của trận 03:15 cùng giải."""
    import json as _js, tempfile
    from pathlib import Path
    from khuon import chot as CH
    ev=lambda h,a,k,g:dict(home_team=h,away_team=a,commence_time=k,gia=g)
    k1,k2,k3='2026-12-30T19:30:00Z','2026-12-30T20:15:00Z','2027-01-02T17:30:00Z'
    with tempfile.TemporaryDirectory() as tmp:
        t,c=Path(tmp)/'p.json',Path(tmp)/'p_truoc.json'
        c.write_text(_js.dumps([ev('AFC Bournemouth','Fulham',k1,1),ev('Aston Villa','Liverpool',k2,1)]))
        t.write_text(_js.dumps([ev('Bournemouth','Fulham',k1,2),ev('Aston Villa','Liverpool',k2,2),ev('Bournemouth','Aston Villa',k3,2)]))
        n=CH.giu_gia_khung_sau(t,c,[('AFC Bournemouth','Fulham','2026-12-30T19:30:00.000Z')])
        return n==1 and [e['gia'] for e in _js.loads(t.read_text())]==[2,1,2]

CASES+=[('14','Mục 14(1) – chốt khung trước giữ giá lúc phân tích của trận khung sau cùng giải (31/12)',_ca14_giu_gia_khung_sau)]


def _ca09_luu_ghi_chu():
    """Mục 9(g) giữ lịch sử (19/12 J1 C1 chạm trần): phần vượt trần được lưu nguyên văn vào hồ sơ, không mất."""
    import tempfile
    from khuon import ghi_chu_tier as GC
    with tempfile.TemporaryDirectory() as tmp:
        GC.luu_phan_cu('J1','cũ 1',tmp); p=GC.luu_phan_cu('J1','cũ 2',tmp); GC.luu_phan_cu('J1','cũ 2',tmp)
        t=p.read_text(encoding='utf-8')
    return GC.GIOI_HAN_GHI_CHU>=20000 and t.startswith('cũ 2') and 'cũ 1' in t and t.count('cũ 2')==1

CASES+=[('9','Mục 9(g) – ghi chú C1 vượt trần: phần cũ lưu nguyên văn vào hồ sơ ghi_chu_9g_luu (19/12)',_ca09_luu_ghi_chu)]


def _ca33_loc_giai():
    """12/12: lượt chốt chỉ kiểm gói của giải trong lượt – gói giải khác cùng ngày trượt khuôn không chặn; không lọc thì vẫn chặn."""
    import json as _js, tempfile, shutil
    from khuon import anti
    with tempfile.TemporaryDirectory() as tmp:
        g=Path(tmp)/'goi'/'2026-12-10'; g.mkdir(parents=True)
        shutil.copy(Path(__file__).resolve().parents[1]/'khuon'/'anti_mau'/'truoc_mau.json',g/'CL_truoc.json')
        (g/'J1_truoc.json').write_text(_js.dumps({'khuon':'anti-1','giai':'J1','ngay':'2026-12-10','tran':[]}))
        r=anti.nap('2026-12-10',thu_muc=Path(tmp)/'goi',thu_muc_gia=Path(tmp)/'gia',giai={'CL'})
        try:
            anti.nap('2026-12-10',thu_muc=Path(tmp)/'goi',thu_muc_gia=Path(tmp)/'gia'); chan=False
        except anti.LoiGoi:
            chan=True
        khac=anti.nap('2026-12-10',thu_muc=Path(tmp)/'goi',thu_muc_gia=Path(tmp)/'gia',giai={'PL'})
    return r and r['goi']==['CL_truoc.json'] and chan and khac is None

CASES+=[('33','Mục 33(e) – lượt chỉ kiểm gói của giải trong lượt, gói giải khác cùng ngày không chặn (12/12)',_ca33_loc_giai)]


def _ca33_gop_giu_moi_nhat():
    """Gộp giá: bản cũ hơn không đè bản mới; bản bị thay chuyển sang *_truoc.json (mục 14(1))."""
    import json as _js, tempfile
    from khuon import anti
    d=_anti_mau('truoc_mau.json'); m=d['tran'][0]
    ev=anti._odds_event(d,m)
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/'pin.json'
        newer=_js.loads(_js.dumps(ev)); newer['bookmakers'][0]['last_update']='2026-12-09T19:40:00Z'
        p.write_text(_js.dumps([newer]))
        a=anti._gop_odds(p,ev)                      # gói cũ hơn → không ghi
        older=_js.loads(_js.dumps(ev)); older['bookmakers'][0]['last_update']='2026-12-09T01:00:00Z'
        p.write_text(_js.dumps([older]))
        b=anti._gop_odds(p,ev)
        tr=_js.loads((Path(tmp)/'pin_truoc.json').read_text())
    return a is False and b is True and tr[0]['bookmakers'][0]['last_update']=='2026-12-09T01:00:00Z'

CASES+=[('12','Mục 12 – thẻ HLV, dự bị, cầu thủ đã thay ra không tính cho đội (luật Pinnacle, Nam 22/12)',_ca12_khong_tinh_the_ngoai_san),
        ('33','Mục 33 – hai mẫu Anti chuẩn (tệp Nam 10/12) đạt khuôn anti-1',_ca33_mau_dat),
        ('33','C33 – thiếu trường không lý do / cúp quốc nội trong phong độ → chặn; ghi lý do ở thieu → đạt',_ca33_thieu_truong_chan),
        ('33','C33 – gói t20 ngoài khung 35 phút hoặc XI thiếu người → chặn',_ca33_t20_khung_gio),
        ('33','Mục 33(d) – giá Pinnacle bàn vào bản giá; mọi giá vào tham chiếu (giá phân tích góc/thẻ qua gia_chinh); bản tin lực lượng + XI chính thức',_ca33_nap_gia_va_tin),
        ('33','Mục 33(d) – giá người dùng vẫn đứng trước bản giá Pinnacle trong chuỗi giá',_ca33_gia_nguoi_dung_truoc),
        ('33','Mục 33(e) – không có gói → không chặn, bộ máy nạp như cũ',_ca33_khong_goi_khong_chan),
        ('33','Mục 33(d) – gộp giá giữ bản mới nhất, bản cũ sang _truoc (14(1))',_ca33_gop_giu_moi_nhat),
        ('33','Mục 33 – Anti trên cloud: gói ĐẠT chép thư mục chung, lay lấy về, quyền hạn chế (Nam 11/12)',_ca33_cloud_chung_va_quyen),
        ('33','Mục 33(f) – Pinnacle một lần gọi toàn giải đủ 6 kèo gồm trận con Corners/Bookings + mốc phụ',_ca33_pinnacle_tran_con),
        ('33','C33.11 – Pinnacle mở kèo mà gói ghi thiếu giá → chặn; phần máy bù → đạt (HSV–S04 11/12)',_ca33_chan_thieu_keo_pinnacle_mo),
        ('33','C33.12 – tổng hợp phong độ/đối đầu do máy tính, sửa tay → chặn',_ca33_tong_hop_may),
        ('33','Mục 33 – tom-tat ưu tiên mốc chính Pinnacle hơn nguồn dự phòng',_ca33_tom_tat_pinnacle_truoc),
        ('1','Mục 1 – gói Anti: phong độ chỉ VĐQG cao nhất + cúp châu lục; cúp quốc nội/hạng dưới → chặn (Nam 11/12)',_ca01_phong_do_chi_vdqg_cao_nhat)]

def _ca12_cham_the_hlv():
    """Lượt chấm (ket_qua.so_lieu): thẻ HLV và thẻ cầu thủ không trên sân không tính (Nam 22/12)."""
    from unittest.mock import patch
    from khuon import ket_qua as K, nap, fotmob as F
    co=lambda k:{'localizedKey':k,'defaultText':k}
    ev=[{'type':'Card','card':'Yellow','isHome':False,'cardDescription':co('coach')},
        {'type':'Card','card':'Yellow','isHome':True,'cardDescription':co('not_on_pitch')},
        {'type':'Card','card':'Yellow','isHome':True}]
    d={'header':{'status':{'finished':True,'scoreStr':'1 - 0','reason':{'short':'FT'},'utcTime':'2026-12-05T12:30:00Z'}},
       'content':{'matchFacts':{'events':{'events':ev}}}}
    st={'cf_ca':(5,3),'h1':4,'yellow_cards':(1,0),'red_cards':(0,0)}
    with patch.object(F,'tran',return_value=d), patch.object(nap,'thong_ke_mau',return_value=(dict(st),{k:'FotMob' for k in st})), \
         patch.object(nap,'ty_so_ky',return_value=(1,0)):
        r=K.so_lieu(1,(1,2,'2026-12-05T12:30:00Z'),'PL',['A','B'])
    return r['stats']['yellow_cards']==(1,0) and K.so_do('card',r,0)==1

def _ca33_the_ngoai_san_goi():
    """C33.8: trận mẫu có thẻ HLV/không trên sân mà gói chưa xác nhận đã bỏ khỏi vang/do → chặn."""
    from khuon.anti import kiem_goi
    d=_anti_mau('truoc_mau.json')
    r=next(x for x in d['tran'][0]['phong_do']['khach'] if 'Coach' in (x.get('ghi_chu_the') or ''))
    r.pop('da_bo_the_ngoai_san')
    return any('C33.8' in x and 'da_bo_the_ngoai_san' in x for x in kiem_goi(d))

CASES+=[('12','Mục 12 – lượt chấm: thẻ HLV / không trên sân không tính (luật Pinnacle, Nam 22/12)',_ca12_cham_the_hlv),
        ('33','C33.8 – gói Anti phải bỏ thẻ HLV/không trên sân khỏi vang/do (mục 12)',_ca33_the_ngoai_san_goi)]

def _ca06_gia_anti():
    """Mục 6/33 (Nam 11/12): Nam chưa gửi → giá góc/thẻ/chấp góc lấy từ gói Anti (Pinnacle trước, rồi nhà cái khác); Nam gửi → chỉ giá Nam."""
    from khuon import anti, nguon as ng, gon
    d=_anti_mau('truoc_mau.json'); m=d['tran'][0]
    tc={'CL':{'Arsenal – Real Madrid':{'gia':m['gia']+[dict(tt='cor',ky='FT',loai_moc='chinh',nha_cai='bet365',moc=10.5,cua1='Tài',gia1=1.9,cua2='Xỉu',gia2=1.9,thoi_diem='2026-12-09T14:00:00+07:00')]}}}
    cor=anti.gia_chinh(tc,'CL','Arsenal','Real Madrid','cor'); h1=anti.gia_chinh(tc,'CL','Arsenal','Real Madrid','h1')
    chc=anti.gia_chinh(tc,'CL','Arsenal','Real Madrid','chc')
    chi_bet=anti.gia_chinh({'CL':{'Arsenal – Real Madrid':{'gia':[g for g in tc['CL']['Arsenal – Real Madrid']['gia'] if g['nha_cai']!='Pinnacle']}}},'CL','Arsenal','Real Madrid','cor')
    readers={ng.USER:lambda:(9.5,1.8,2.0),ng.ANTI:lambda:cor[0]}
    v_user,_=ng.resolve('price',readers,market='cor')
    v_anti,tr=ng.resolve('price',{ng.USER:lambda:None,ng.ANTI:lambda:cor[0]},market='cor')
    return (cor[0]==(9.5,1.893,1.935) and cor[2]=='Pinnacle' and h1[0]==(4.5,1.952,1.813) and chc[0]==(-1.0,1.917,1.877)
            and chi_bet[0]==(10.5,1.9,1.9) and v_user==(9.5,1.8,2.0) and v_anti==cor[0] and tr['nguon']==ng.ANTI
            and gon.ax(dict(mk='cor',s={'odds':1.9},price_src='Anti 2026-12-09T14:30:47+07:00 • Pinnacle'))=='Giá lúc 14:30 09/12')

def _ca26e_gia_nguoc():
    """Nam 11/12 (3.4): lúc chốt, so với lần phân tích trước – mốc ngược ≥ ¼ hoặc giá cửa chọn tăng ≥ 0,05 → bỏ Ưu tiên/TOP (mọi kèo trừ thẻ)."""
    from rules.engine import kiem_uu_tien, gia_nguoc
    L=lambda:dict(att=(1.0,False),def_=(1.0,False))
    def b(mk,side,l1,l2,o1,o2,chot=True):
        s=dict(odds=o2,ev=0.08,evm=0.03,psa=0.56,side=side)
        return dict(chot=chot,mk=mk,t='B',lineup=(L(),L()),move=dict(back=False),s=s,x=dict(line=l2),cs={'m':1},
                    gia_truoc=dict(line=l1,side=side,odds=o1),steps=[])
    return (gia_nguoc(b('cor',1,9.5,10.5,1.9,1.9)) is not None            # Xỉu góc, mốc lên 10,5 → ngược
            and gia_nguoc(b('cor',0,9.5,10.5,1.9,1.9)) is None            # Tài góc, mốc lên → thuận
            and gia_nguoc(b('h1',1,4.5,4.5,1.90,1.95)) is not None        # giá +0,05 → ngược
            and gia_nguoc(b('h1',1,4.5,4.5,1.90,1.94)) is None            # +0,04 → giữ
            and gia_nguoc(b('hc',0,-0.5,-0.25,1.9,1.9)) is not None       # đội nhà chấp ít đi ¼ → ngược
            and gia_nguoc(b('chc',1,-1.5,-1.75,1.9,1.9)) is not None      # khách được chấp ít đi → ngược
            and gia_nguoc(b('cor',1,9.5,10.5,1.9,1.9,chot=False)) is None  # không phải lượt chốt → không xét
            and 'mốc đi ngược' in str(kiem_uu_tien(b('cor',1,9.5,10.5,1.9,1.9))))

CASES+=[('26','Mục 26(e) lúc chốt (Nam 11/12): mốc ngược ≥ ¼ hoặc giá cửa chọn tăng ≥ 0,05 so với lần phân tích → bỏ Ưu tiên/TOP',_ca26e_gia_nguoc)]

def _ca8_goc_ft():
    """Mục 8 (Nam 11/12): góc FT co kỳ vọng 50% về mốc và trọng số 10/30/60; góc H1 giữ 40/30/30."""
    import model
    H=[dict(gf=1,ga=1,cf=6,ca=6,cor=13,h1=6,cards=4,home=True) for _ in range(10)]
    A=[dict(gf=1,ga=1,cf=6,ca=6,cor=13,h1=6,cards=4,home=False) for _ in range(10)]
    kv,out=model.evaluate(H,A,{'cor':(9.5,1.9,1.9),'h1':(4.5,1.9,1.9)})
    c=out['cor']['sides'][0]; h=out['h1']['sides'][0]
    lam=(kv['cor']+9.5)/2
    pm_co=(model.tot_ev(model.nb_pmf(lam,lam*1.35),9.5,1.9,True)+1)/1.9
    return (abs((c['evm']+1)/1.9-pm_co)<1e-9 and kv['cor']>lam
            and abs(c['pe']-(0.1*pm_co+0.3*c['psa']+0.6*c['pf']))<1e-9
            and abs(h['pe']-(0.4*(h['evm']+1)/1.9+0.3*h['psa']+0.3*h['pf']))<1e-9)

CASES+=[('8','Mục 8 (Nam 11/12): góc FT co kỳ vọng 50% về mốc + trọng số 10/30/60; góc H1 giữ 40/30/30',_ca8_goc_ft)]

CASES+=[('6','Mục 6/33 – Nam chưa gửi giá: góc/thẻ/chấp góc lấy giá Anti nhiều nguồn (Pinnacle trước); Nam gửi thì chỉ giá Nam (Nam 11/12)',_ca06_gia_anti)]

def _ca32_bl_gon():
    from khuon import gon as G
    from rules.noi_dung import GON_loi
    cs='Real Madrid: kiểm soát bóng (cầm bóng 61%) | Osasuna: phản công | Kỳ vọng góc theo lối đá: 10,5 FT | Cờ: '+'DỒN ÉP TẠO GÓC; '*60
    bl='Chấp góc (mục 30): kỳ vọng mô hình 7,1–3,2 • '+cs+' • kèo đang chọn Osasuna +5 góc FT (tier C) → cờ lối đá: cờ phản bác: DỒN ÉP'
    r=G.bl_gon(bl,cs); ngan='x'*20
    return (len(bl)>900 and len(r)<=900 and r.endswith('cờ lối đá: cờ phản bác: DỒN ÉP') and 'Kỳ vọng góc theo lối đá: 10,5 FT' in r
            and not any('C32.2' in e for e in GON_loi(dict(mk='chc',asy=['']*7,bk='',bl=r)))
            and G.bl_gon('ngắn • '+ngan,ngan)=='ngắn • '+ngan)
CASES+=[('32','Mục 32(b) – ô BL lối đá quá 900 ký tự: bỏ phần Cờ trùng kết luận, giữ kết luận (14/12 Real Madrid–Osasuna)',_ca32_bl_gon)]


def _ca33_khung_luc_luong_j1():
    """C33.13 (Nam 12/12, mục 33(g), chỉ J1): thiếu khung lực lượng → chặn; đủ 3 nhóm + 2 nguồn → đạt và nhóm trống
    thành 'nguồn bổ sung xác nhận không có trường hợp' (không còn Thiếu nguồn); tab khác không áp."""
    from khuon import anti, nap
    d=_anti_mau('truoc_mau.json'); pl=not any('C33.13' in x for x in anti.kiem_goi(d))
    d['giai']='J1'; m=d['tran'][0]
    chan=sum('C33.13' in x for x in anti.kiem_goi(d))==2
    kk=dict(nhom=['injury','suspension'],nguon=['Trang CLB 12/12','J.League kỷ luật 07/12'],thu_luc='2026-12-12T14:00:00+07:00')
    m['luc_luong_kiem']={'nha':kk,'khach':dict(kk,nhom=['injury','suspension','doubt'])}
    thieu_doubt=any('C33.13' in x and 'luc_luong_kiem.nha.nhom' in x for x in anti.kiem_goi(d))
    m['luc_luong_kiem']['nha']=dict(kk,nhom=['injury','suspension','doubt'])
    dat=not any('C33.13' in x for x in anti.kiem_goi(d))
    m['luc_luong']={'nha':[],'khach':[]}
    tin=anti._tin_doi(m,'nha',dict(d,thu_luc='2026-12-12T14:00:00+07:00'))
    ll=nap.luc_luong({'content':{},'_fotmob':{}},1,tin)
    return pl and chan and thieu_doubt and dat and ll['du_luc_luong'] and 'nghi ngờ: nguồn bổ sung xác nhận không có trường hợp' in ll['txt']
CASES+=[('33','Mục 33(g) – J1 bắt buộc khung lực lượng đủ 3 nhóm (C33.13); nhóm đã rà không có ai = xác nhận không có (Nam 12/12)',_ca33_khung_luc_luong_j1)]


def _ca34_no_som():
    """Mục 34 (Nam 13/12): chỉ lượt chốt; chấp góc tier A/B, cửa chọn đi chấp góc, |chấp bàn| ≤ 0,5 → ghi giả định + kèo gỡ live,
    không đổi tier/Ưu tiên; chênh ≥ ¾, được chấp góc, tier C+ hoặc phân tích trước → không áp. Cổng C34 bắt thiếu/sai."""
    from rules.noi_dung import loi_34
    def tran(hc_line=0.0,chot=True,t='B',side=0,line=-0.5):
        H=[_q(3,0,True,cf=5,ca=5,cor=9) for _ in range(4)]+[_q(1,1,True,cf=8,ca=3,cor=11) for _ in range(6)]
        c=bet('chc',line=line,side=side,H=H,A=[_q(1,1,False) for _ in range(10)],chot=chot)
        c.update(t=t,steps=[('8','tier '+t,None)],notes=[])
        h=bet('hc',line=hc_line); h.update(t='C',steps=[],notes=[])
        k=bet('cor',line=9.5,side=1,o2=1.9); k.update(t='C',steps=[],notes=[])
        engine.gia_dinh_no_som([h,c,k]); return c
    a=tran(); g=a['ns34']
    ok=(g['ap'] and g['mau']==4 and g['thang']==0 and g['go']=='Khach chấp góc live' and g['khac']==['Xỉu góc live'] and 'Xỉu góc 9,5 4/4' in g['txt'] and 'đã vào Nha -0,5 góc' in g['txt']
        and a['t']=='B' and a['notes'][0].startswith('⚡ GIẢ ĐỊNH NỔ SỚM (mục 34)') and 'live:' in a['notes'][0]
        and any(z[0]=='34' and z[1].startswith('áp') for z in a['steps']))
    khong=[tran(hc_line=-0.75),tran(t='C+'),tran(side=1,line=-2),tran(chot=False)]
    ok=ok and not khong[0]['ns34']['ap'] and not khong[1]['ns34']['ap'] and not khong[2]['ns34']['ap'] and 'ns34' not in khong[3]
    duoc=tran(side=1,line=-1.5)['ns34']   # khách được +1,5 góc (Nam 13/12) → áp
    ok=ok and tran(hc_line=0.5)['ns34']['ap'] and tran(hc_line=-0.5)['ns34']['ap'] and duoc['ap'] and 'đã vào Khach +1,5 góc' in duoc['txt'] and duoc['go']=='Nha chấp góc live (mẫu mỏng)'
    def d(b,ay=None,hc='0,0'):
        return dict(mk='chc',chot=True,t=b['t'],steps=b['steps'],ns34=b.get('ns34'),odl=[46370],
                    asy=['x',1.9,'','',b['t'],'',ay if ay is not None else ' • '.join(b['notes'])+' • Đã kiểm quy chuẩn: 34'])
    anc=lambda m:dict(odl=[46370,'','','',m])
    cong=(not loi_34(d(a),anc('0,0')) and any('C34.2' in e for e in loi_34(d(a),anc('-1,0')))
          and any('C34.3' in e for e in loi_34(d(a,ay='Ưu tiên 1'),anc('0,0')))
          and any('C34.1' in e for e in loi_34(dict(mk='chc',chot=True,t='B',steps=[],odl=[46370],asy=['x',1.9,'','','B','','']),None))
          and not loi_34(dict(mk='chc',chot=True,t='B',steps=[],odl=[46369],asy=['x',1.9,'','','B','','']),None))
    sai=d(a); sai['ns34']=dict(a['ns34'],ap=False)
    from khuon import gon as GON
    dai=GON.rut_gon_ay('x'*830+' • '+a['notes'][0])
    gon=len(dai)<=1100 and 'góc TB' not in dai and '(hoặc' not in dai and all(k in dai for k in ('⚡ GIẢ ĐỊNH NỔ SỚM (mục 34)','gỡ: Khach chấp góc live','live:'))
    return ok and cong and gon and any('C34.2' in e for e in loi_34(sai,anc('0,0')))
CASES+=[('34','Mục 34 – lượt chốt: chấp góc A/B đội đi chấp góc, chấp bàn ≤ ½ → giả định nổ sớm + kèo gỡ live, không đổi tier; cổng C34 (Levante/Newcastle 12/12)',_ca34_no_som)]


def _ca34h_chet_som():
    """Mục 34(h) (Nam 14/12): lượt chốt, mọi kèo A/B có giá → kịch bản chết sớm + kèo gỡ đi rung, không đổi tier.
    Xỉu bàn 2,5: mẫu chết rõ (≥ 3,5 bàn) 4 trận, Tài góc 9,5 ăn 4/4 → gỡ Tài góc 9,5; Tài bàn: không cửa đạt → Xỉu bàn live (mặc định);
    chấp bàn đội nhà -0,5: đối thủ dẫn trước 30'; tier C / phân tích trước / chấp góc đã áp 34(a–g) → không áp. Cổng C34.4–C34.6."""
    from rules.noi_dung import loi_34h
    from khuon import gon as GON
    def tran(mk='tot',side=1,line=2.5,t='B',chot=True,odds=1.9):
        H=[_q(3,1,True,cf=8,ca=4,cor=12) for _ in range(4)]+[_q(1,0,True,cf=5,ca=3,cor=8) for _ in range(6)]
        A=[_q(0,1,False,cf=3,ca=5,cor=8) for _ in range(10)]
        b=bet(mk,line=line,side=side,H=H,A=A,chot=chot); b.update(t=t,steps=[('8','tier '+t,None)],notes=[]); b['s']['odds']=odds
        k=bet('cor',line=9.5,side=0); k.update(t='C',steps=[],notes=[],H=H,A=A,chot=chot)
        h=bet('hc',line=-0.5,side=0); h.update(t='C',steps=[],notes=[],H=H,A=A,chot=chot)
        rows=[b,k,h] if mk!='hc' else [b,k]
        engine.keo_chet_som(rows); return b
    x=tran(); g=x['ns34h']
    ok=(g['ap'] and g['chet']==4 and g['theo']=='mau' and g['go'].startswith('Tài góc 9,5') and "≥ 2 bàn trước 30'" in g['kich']
        and x['t']=='B' and x['notes'][0].startswith('⚡ KÈO CHẾT SỚM (mục 34h)') and 'live:' in x['notes'][0] and 'giá ≥ 1,80' in x['notes'][0]
        and any(z[0]=='34h' and z[1].startswith('áp') for z in x['steps']))
    tai=tran(side=0,line=3.5)['ns34h']   # Tài 3,5: chết rõ = tổng ≤ 2,5 (16 trận) – Xỉu góc 9,5 ăn 16/16 → theo mẫu
    ok=ok and tai['ap'] and tai['go'].startswith('Xỉu góc 9,5') and tai['kich']=='≤ 1 bàn hết H1'
    hc=tran(mk='hc',side=0,line=-0.5)['ns34h']
    ok=ok and hc['ap'] and hc['kich']=="Khach dẫn trước 30'" and hc['go']=='Tài bàn live (mẫu mỏng)'
    the=tran(mk='card',side=1,line=4.5)['ns34h']
    ok=ok and the['ap'] and the['go'].startswith('Tài thẻ live')
    c=tran(t='C'); p=tran(chot=False)
    ok=ok and not c['ns34h']['ap'] and any(z[0]=='34h' and z[1].startswith('không áp') for z in c['steps']) and 'ns34h' not in p
    chc=bet('chc',line=-0.5,side=0,chot=True); chc.update(t='B',steps=[],notes=[],ns34=dict(ap=True))
    engine.keo_chet_som([chc]); ok=ok and chc['ns34h']['ap'] is False
    def d(b,ay=None,odl=46371):
        return dict(mk=b['mk'],chot=True,t=b['t'],steps=b['steps'],ns34h=b.get('ns34h'),ns34=b.get('ns34'),odl=[odl],
                    asy=['x',1.9,'','',b['t'],'',ay if ay is not None else ' • '.join(b['notes'])+' • Đã kiểm quy chuẩn: 34h'])
    sai=d(x); sai['ns34h']=dict(x['ns34h'],ap=False)
    cong=(not loi_34h(d(x)) and any('C34.6' in e for e in loi_34h(d(x,ay='Ưu tiên 1')))
          and any('C34.5' in e for e in loi_34h(sai))
          and any('C34.4' in e for e in loi_34h(dict(mk='tot',chot=True,t='B',steps=[],odl=[46371],asy=['x',1.9,'','','B','',''])))
          and not loi_34h(dict(mk='tot',chot=True,t='B',steps=[],odl=[46370],asy=['x',1.9,'','','B','','']))
          and not loi_34h(d(c)) and not loi_34h(d(chc)))
    dai=GON.rut_gon_ay('x'*850+' • '+x['notes'][0])
    gon=len(dai)<=1100 and 'mẫu chết rõ' not in dai and all(k in dai for k in ('⚡ KÈO CHẾT SỚM (mục 34h)','gỡ: Tài góc 9,5','live:'))
    return ok and cong and gon
CASES+=[('34','Mục 34(h) – lượt chốt: mọi kèo A/B có giá → kịch bản chết sớm + kèo gỡ đi rung (theo mẫu hoặc mặc định), không đổi tier; cổng C34.4–C34.6 (Nam 14/12)',_ca34h_chet_som)]


def _ca32_gia_nguoc_khong_ten_nguon():
    """C32.1 (lỗi chốt J1 13/12 11:00, AY265): mục 14(1) giá đi ngược chép câu giá vào kết luận – không được có tên nhà cái/nguồn."""
    import ast,inspect
    from khuon import gon as G
    src=open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'khuon','chay.py'),encoding='utf-8').read()
    fn=next(n for n in ast.walk(ast.parse(src)) if isinstance(n,ast.FunctionDef) and n.name=='moved')
    txt=next(ast.get_source_segment(src,k.value) for n in ast.walk(fn) if isinstance(n,ast.Call) for k in n.keywords if k.arg=='txt')
    b=bet(move=dict(back=True,txt=eval(txt,{},dict(l1=-0.5,l2=-0.25,p1=1.9,p2=2.05))))
    ay=' • '.join(G_ for G_ in G(b)['notes']) if False else ' • '.join(engine.grade(copy.deepcopy(b))['notes'])
    return T(b)=='C' and 'Mục 14(1)' in ay and not G.loi_nguon(ay)
CASES+=[('32','Mục 32(a) C32.1 – câu giá đi ngược mục 14(1) trong kết luận không chứa tên nhà cái/nguồn (chốt J1 13/12 AY265)',_ca32_gia_nguoc_khong_ten_nguon)]





# ---- A1 mục 35 (Nam 13/12): kèo đổi tier A/B lúc chốt T−20 – RR ngày / RR tuần, chỉ đánh giá kết quả ----
def _ca35_phan_loai():
    from rules import doi_tier as DT
    return (DT.la_doi_ab('C', 'B') and DT.la_doi_ab('B', 'C') and DT.la_doi_ab('B', 'A') and DT.la_doi_ab('A', 'B')
            and DT.la_doi_ab('C+', 'A') and not DT.la_doi_ab('C', 'C+') and not DT.la_doi_ab('C+', 'C')
            and not DT.la_doi_ab('B', 'B') and not DT.la_doi_ab(None, 'B')
            and DT.chieu('C', 'B') == 'lên' and DT.chieu('B', 'C+') == 'xuống' and DT.chieu('A', 'B') == 'A↔B')


def _ca35_danh_gia_rr():
    from rules import doi_tier as DT
    ds = [dict(tab='PL', row=300, lab='X – Y', mk='hc', time='22:00', odds=2.0, o='C → B',
               truoc=dict(t='C', side=0, line=-0.5), chot=dict(t='B', side=0, line=-0.5, cua='X -0,5')),
          dict(tab='PL', row=301, lab='X – Y', mk='tot', time='22:00', odds=1.9, o='B → C',
               truoc=dict(t='B', side=1, line=2.5), chot=dict(t='C', side=1, line=2.5, cua='Xỉu 2,5 bàn')),
          dict(tab='PL', row=302, lab='X – Y', mk='cor', time='22:00', odds=1.8, o='B → C+',
               truoc=dict(t='B', side=0, line=9.5), chot=dict(t='C+', side=0, line=9.5, cua='Tài 9,5 góc FT'))]
    kq = [dict(tab='PL', row=300, res='Thắng'), dict(tab='PL', row=301, res='Thắng'), dict(tab='PL', row=302, res='Thua')]
    DT.gan_ket_qua(ds, kq, ngay='2026-12-13')   # trước 18/12: vốn cũ A/B 1R, C+ ½R, C 0 (mục 35, 17)
    t = DT.tong(ds)
    md, rows = DT.bang_ngay('2026-12-13', ds)
    return (ds[0]['danh_gia'] == 'Vào đúng – thắng' and ds[1]['danh_gia'] == 'Bỏ lỡ kèo thắng'
            and ds[2]['danh_gia'] == 'Bỏ đúng – tránh thua'
            and abs(ds[0]['rr_doi'] - 1.0) < 1e-9          # C (0R) → B (1R), thắng @2,0: +1R nhờ đổi tier
            and abs(ds[1]['rr_doi'] + 0.9) < 1e-9          # B → C bỏ kèo thắng @1,9: −0,9R
            and abs(ds[2]['rr_doi'] - 0.5) < 1e-9          # B → C+ (½R) kèo thua: tránh được 0,5R
            and t['xuống']['thang'] == 1 and t['lên']['n'] == 1
            and DT.TIEU_DE in md and rows[0][0] == DT.TIEU_DE and len(rows) == 5
            and all(len(r) == 9 for r in rows)
            and abs(DT.rr_1r('Thắng nửa', 1.9) - 0.45) < 1e-9 and DT.rr_1r('Thua nửa', 1.9) == -0.5 and DT.rr_1r('Chưa đá', 2) is None)


def _ca35_chot_o_bm():
    from rules import doi_tier as DT
    p = dict(tab='PL', row=300, mk='tot', mid='m1', t='B', side=1, line=3.0, odds=2.01, lab='A – B')
    o = dict(tab='PL', row=300, mk='tot', mid='m1', t='C', side=1, line=3.25, odds=1.81, lab='A – B', chot=True)
    o['truoc_chot'] = DT.tu_chot(p, o)
    lai = dict(o, t='C', truoc_chot=None)                    # chốt lại lần 2: giữ ảnh phân tích trước (B)
    lai['truoc_chot'] = DT.tu_chot(o, lai)
    khong = dict(o, t='B'); khong['truoc_chot'] = DT.tu_chot(p, khong)
    return (DT.o_bm(o) == 'B → C • trước: Xỉu 3 bàn @2,01' and lai['truoc_chot']['t'] == 'B'
            and DT.o_bm(khong) == '' and '→' not in DT.o_bm(o).split(' • ', 1)[1])


def _ca35_de_xuat_cho_duyet():
    from rules import doi_tier as DT
    it = DT.de_xuat(dict(lên=dict(xong=3, rr=-2.0, thang=0), xuống=dict(xong=2, rr=1.5, thang=2),
                         **{'tất cả': dict(rr_doi=-3.5)}), 5)
    nhieu = DT.de_xuat(dict(lên=dict(xong=6, rr=-2.0, thang=1), xuống=dict(xong=6, rr=1.5, thang=4),
                            **{'tất cả': dict(rr_doi=-3.5)}), 12)
    return len(it) == 1 and 'chưa đủ' in it[0] and len(nhieu) == 2 and all('đề xuất' in x for x in nhieu)


def _ca35_dx1_song_song():
    from rules import doi_tier as DT
    ok = (DT.tier_dx1('B', 'C', [], 0.04) == 'C+' and DT.tier_dx1('A', 'C', [], 0.15) == 'B'
          and DT.tier_dx1('A', 'C+', [], 0.09) == 'B' and DT.tier_dx1('B', 'C+', [], 0.1) == 'C+'
          and DT.tier_dx1('B', 'C', ['Mục 14(1): giá đi ngược'], 0.1) == 'C'
          and DT.tier_dx1('B', 'C', [], 0.01) == 'C' and DT.tier_dx1('C', 'B') == 'B')
    d = dict(tab='LL', lab='X – Y', mk='tot', row=1, odds=1.9, truoc=dict(t='B'), chot=dict(t='C'), t_dx1='C+')
    DT.gan_ket_qua([d], [dict(tab='LL', row=1, res='Thắng')], ngay='2026-12-15')
    return ok and abs(d['rr_dx1'] - (-0.5 * 0.9)) < 1e-9 and abs(d['rr_doi'] + 0.9) < 1e-9 and 'CHƯA ÁP' in DT.dong_dx1([d])


def _ca35_khung_a5():
    from khuon import hien_thi as H
    import re as _re
    f = H.a5_chuan(H.MAU_A5)
    bo = _re.sub(r'"(?:[^"]|"")*"', '', f)
    cl = H.doi_cot(f, -3)
    co = H.TIEU_DE_35 in f and bo.count('(') == bo.count(')') and '$BM$150:$BM$2199' in f and '$BJ$150:$BJ$2199' in cl
    lai = H.them_khoi_35(f) == f                               # chạy lại không chèn trùng
    try:
        H.them_khoi_35('=VSTACK(1)'); chan = False
    except ValueError:
        chan = True
    loi = H.loi_khung('PL', {c: '=IF(' + H.dieu_kien(46361) + ';"x";"")' for c in ('A2', 'A3', 'I1', 'I4', 'J4', 'A5', 'I5', 'I2', 'J2', 'I3', 'K5', 'L5')}, [46369])
    return co and lai and chan and any('C35.1' in e for e in loi)


CASES += [('35', 'Mục 35(a) – đổi tier có A/B (C→B, B→C, B→A, A→B, C+→A) mới tính; C↔C+ không tính', _ca35_phan_loai),
          ('35', 'Mục 35(b) – đánh giá vào/bỏ + RR 1R + RR do đổi tier (vốn A/B 1R, C+ ½R, C 0) và bảng dưới RR ngày', _ca35_danh_gia_rr),
          ('35', 'Mục 35(a) – lượt chốt lưu tier phân tích trước, chốt lại giữ ảnh cũ, ô BM "B → C • trước: …"', _ca35_chot_o_bm),
          ('35', 'Mục 35(d) – dưới 10 kèo đã chấm chỉ theo dõi; từ 10 kèo lập đề xuất CHỜ DUYỆT', _ca35_de_xuat_cho_duyet),
          ('35', 'Mục 35(d) – ĐX1 chạy song song: chỉ báo tier nếu hạ tối đa 1 bậc, không đổi tier', _ca35_dx1_song_song),
          ('35', 'Mục 35(b)(f) – khung A5 có khối 7 đọc cột BM (CL BJ), chèn một lần; thiếu khối → C35.1', _ca35_khung_a5)]



# ---- A1 mục 36 (Nam 15/12, ĐANG THỬ 15/12–30/01): Shadow, nhãn giá, lý do đổi tier – chỉ ghi nhận ----
def _r36(**k):
    o=dict(tab='PL',row=300,mk='tot',lab='A (Nhà) – B (Khách)',time='22:00',side=1,line=2.5,odds=1.95,ev=0.06,t='C+',abn=None,
           steps=[('6','giá nhà cái',None),('8','tier B',None),('14(8b)','5 trận gần nhất 3/10','C+'),('27','trung tính',None)],notes=[])
    o.update(k); return o

def _ca36_shadow():
    from rules import thu_36 as T
    bien=T.shadow(_r36())
    hai=T.shadow(_r36(steps=[('8','tier A',None),('28','cờ lối đá PHẢN BÁC: x','B'),('14(8b)','5 trận 3/10','C+')]))
    ba=T.shadow(_r36(steps=[('8','tier A',None),('28','x','B'),('14(8b)','y','C+'),('20(d)','z','C')],t='C'))
    cung=T.shadow(_r36(steps=[('8','tier B',None),('14(1)','giá đi ngược','C')],t='C'))
    gap_nhe=T.shadow(_r36(steps=[('8','tier B',None),('8','lệch thị trường 9.4 điểm > 8 → tối đa C+','C+')]))
    gap_lon=T.shadow(_r36(steps=[('8','tier B',None),('8','lệch thị trường 12.0 điểm > 8 → tối đa C+','C+')]))
    ev_thap=T.shadow(_r36(ev=0.01)); the=T.shadow(_r36(mk='card')); ab=T.shadow(_r36(t='B'))
    nguon=T.shadow(_r36(tier_truoc_nguon='B',steps=[('8','tier B',None)],t='C'))
    cong_thuc_c=T.shadow(_r36(steps=[('8','tier C',None)],t='C'))
    return (bien['ap'] and 'ĐANG THỬ' in bien['txt'] and 'không có R' in bien['txt'] and hai['ap'] and not ba['ap']
            and not cung['ap'] and gap_nhe['ap'] and not gap_lon['ap'] and not ev_thap['ap'] and the is None and ab is None
            and not nguon['ap'] and cong_thuc_c is None)

def _ca36_nhan_gia_ly_do():
    from rules import thu_36 as T
    tr=dict(t='B',side=1,line=2.5,odds=1.95,cua='Xỉu 2,5 bàn')
    on=T.nhan_gia(_r36(chot=True,odds=1.97),tr)
    nhieu=T.nhan_gia(_r36(chot=True,odds=2.05),tr)
    logic=T.nhan_gia(_r36(chot=True,odds=2.05,steps=[('8','tier B',None),('27','đội hình PHẢN BÁC: A phòng ngự 0.85 (≤ 0,90)','C+')]),tr)
    pha=T.nhan_gia(_r36(chot=False,odds=2.05),tr)
    ld=T.ly_do_doi(_r36(chot=True,odds=2.05),tr); khong=T.ly_do_doi(_r36(chot=True,t='B'),tr)
    rows=T.gan([_r36(chot=True,odds=2.05,truoc_chot=tr)])
    ghi=T.dong_ghi_chu(rows[0])
    return (on['nhan']=='ổn định' and nhieu['nhan']=='nhiễu' and logic['nhan']=='có lô-gíc' and pha is None
            and ld.startswith('B → C+:') and '14(8b)' in ld and 'NHIỄU' in ld and khong is None
            and rows[0]['shadow']['ap'] and rows[0]['ly_do_doi_tier'] and any(x.startswith('• SHADOW') for x in ghi))

def _ca36_ghi_chu_c1():
    """Mục 36: phần Theo dõi ĐANG THỬ nối vào ghi chú C1 (note, không ghi giá trị); chạy lại không trùng; không đổi tier."""
    from khuon import ghi_chu_tier as GC
    cells={'AW300':'C+','AR300':'A (Nhà) – B (Khách)','AY300':'Xỉu 2,5 bàn FT @1,95 • C+ • ½R'}
    them=['• SHADOW A – B: Tài/Xỉu bàn Xỉu 2,5 bàn – công thức B → C+ (14(8b): 5 trận gần nhất 3/10)']
    g=GC.ke_hoach(cells,cells,46371,'PL',{300},'16/12/2026',{},them)
    v=g[0]['value'] if g else ''
    lai=GC.ke_hoach(cells,cells,46371,'PL',{300},'16/12/2026',{'C1':v},them)
    khong=GC.ke_hoach(cells,cells,46371,'PL',{300},'16/12/2026',{})
    return (len(g)==1 and g[0]['cell']=='C1' and g[0]['field']=='note' and v.startswith('Theo dõi ĐANG THỬ')
            and them[0] in v and lai==[] and khong==[])

CASES+=[('36','Mục 36(a) – SHADOW: công thức A/B, hạ còn C+/C chỉ vì 1–2 bước biên, EV ≥ 2%; bước cứng/thẻ/thiếu nguồn không Shadow; ĐANG THỬ, không R',_ca36_shadow),
        ('36','Mục 36(b)(c) – nhãn giá lúc chốt ổn định/nhiễu/có lô-gíc (chỉ ghi nhận) + lý do đổi tier trong hồ sơ dòng',_ca36_nhan_gia_ly_do),
        ('36','Mục 36 – phần Theo dõi ĐANG THỬ ghi vào note ô C1 (không ghi giá trị), chạy lại không trùng',_ca36_ghi_chu_c1)]


# ---- A1 mục 1 (Nam 15/12): mẫu 15 trận cho trận từ 17/12 (trước đó 10) ----
def _ca01_mau_15():
    from khuon.giai import mau_tran, mau_tran_kick
    from khuon.nap import bo_mau
    base=[dict(h1=1,_ft_ok=1) for _ in range(12)]
    older=[dict(h1=1,_ft_ok=1,bu_so_lieu=True) for _ in range(5)]
    return (mau_tran('16/12/2026')==10 and mau_tran('17/12/2026')==15 and mau_tran('2026-12-20')==15
            and mau_tran_kick('2026-12-16T17:00:00Z')==15 and mau_tran_kick('2026-12-16T16:59:00Z')==10
            and len(bo_mau(base,older,'h1',15))==15 and len(bo_mau(base,older,'h1',10))==12)

def _ca01_anti_c338_15():
    """C33.8: trận từ 17/12 cần 15 trận (8–14 phải có lý do); trận trước 17/12 giữ 10 (gói cũ vẫn qua)."""
    from khuon import anti as AN
    class K_:
        def __init__(s): s.loi=[]
        def them(s,ma,nhan,path,msg): s.loi.append((ma,path,msg))
    def chay(n,gio,thieu=()):
        k=K_(); rows=[dict() for _ in range(n)]
        AN._kiem_phong_do(k,dict(phong_do=dict(nha=rows,khach=rows)),'x',list(thieu),gio)
        return [x for x in k.loi if x[1] in ('phong_do.nha','phong_do.khach') and 'trận' in x[2]]
    import datetime as d
    moi=d.datetime(2026,12,18,12,tzinfo=d.timezone.utc); cu=d.datetime(2026,12,15,12,tzinfo=d.timezone.utc)
    return bool(chay(10,moi)) and not chay(15,moi) and not chay(10,cu) and bool(chay(12,cu))

CASES+=[('1','Mục 1 (Nam 15/12): mẫu 15 trận VĐQG + cúp châu lục cho trận từ 17/12 (giờ VN), trước đó 10; bù số liệu tối đa đúng số mẫu',_ca01_mau_15),
        ('1','Mục 1/33 C33.8: gói Anti trận từ 17/12 cần 15 trận phong độ (8–14 phải có lý do), trận trước 17/12 giữ 10',_ca01_anti_c338_15)]


# ---- A1 mục 37 (Nam 15/12, CHỈ lượt chốt T−20): kiểm XI kèo góc + R gợi ý ----
def _ca37a_xi_goc():
    def ca(q,mk='cor',chot=True):
        return bet(mk,line=9.5,side=0,chot=chot,xi_chot=[q,None]) if mk!='hc' else bet('hc',chot=chot,xi_chot=[q,None])
    hai=T(ca(dict(khop=8,vang_tc=['A','B'],vang_canh=[])))      # < 80%, vắng 2 chủ lực hàng công → C
    canh=T(ca(dict(khop=8,vang_tc=['W'],vang_canh=['W'])))      # < 80%, vắng chủ lực cánh → C
    x=ca(dict(khop=9,vang_tc=['W'],vang_canh=['W'])); sau=T(x)  # ≥ 80%, vắng 1 chủ lực cánh → đánh giá sâu, chưa C
    s=st(x,'37(a)')
    mot=T(ca(dict(khop=8,vang_tc=['A'],vang_canh=[])))          # < 80%, vắng 1 tiền đạo giữa → đánh giá sâu
    hai80=T(ca(dict(khop=9,vang_tc=['A','B'],vang_canh=[])))    # ≥ 80% dù vắng 2 → đánh giá sâu
    dat=st(ca(dict(khop=10,vang_tc=[],vang_canh=[])),'37(a)')
    phan_tich=st(ca(dict(khop=7,vang_tc=['T','U'],vang_canh=[]),chot=False),'37(a)')
    ban=T(ca(dict(khop=7,vang_tc=['T','U'],vang_canh=[]),mk='hc'))
    return (hai=='C' and canh=='C' and sau!='C' and any('ĐÁNH GIÁ SÂU' in str(z) for z in s) and mot!='C' and hai80!='C'
            and 'ĐÁNH GIÁ SÂU' not in str(dat) and phan_tich==[] and ban!='C')

def _ca37b_r_goi_y():
    def o(mk,t,side=0,pri=None,ev=0.06,**k):
        return dict(mk=mk,t=t,chot=True,steps=[],pri=pri,s=dict(odds=1.9,side=side,ev=ev),**k)
    rows=[o('hc','B',pri=1),o('chc','B'),o('chc','B',style_contra=True),o('cor','C+',side=1),o('tot','C')]
    engine.r_goi_y(rows)
    r=[x.get('r37',{}).get('r') for x in rows]
    tran=[o('hc','A',pri=1,ev=0.12),o('tot','A',pri=2,ev=0.11),o('h1','B',side=1)]
    engine.r_goi_y(tran)
    rt=[x['r37']['r'] for x in tran]
    pt=[dict(o('hc','B',pri=1),chot=False)]
    engine.r_goi_y(pt)
    return (r==[1.5,0.5,0.0,0.0,None] and rt==[1.8,0.7,0.0] and 'r37' not in pt[0]
            and rows[0]['r37']['txt'].startswith('R gợi ý 1,5R'))

def _ca37a_siet_chap_goc():
    """Nam 22/12: chấp góc FT, trận từ 23/12 – một đội khớp < 80% → C dù không vắng chủ lực; góc FT/H1, kèo bàn, trận cũ, lượt phân tích không đổi."""
    moi,cu='2026-12-22T17:30:00.000Z','2026-12-22T16:30:00.000Z'   # 00:30 23/12 và 23:30 22/12 giờ VN
    q8=dict(khop=8,vang_tc=[],vang_canh=[]); q9=dict(khop=9,vang_tc=[],vang_canh=[])
    def ca(mk,xi,kick=moi,chot=True): return bet(mk,line=-0.5 if mk in('chc','hc') else 9.5,chot=chot,xi_chot=xi,kick=kick)
    nen=T(ca('chc',[q9,q9])); g=G(ca('chc',[q9,q8]))
    return (nen in ('A','B') and T(ca('chc',[q8,q9]))=='C' and g['t']=='C' and any('không' not in n and '→ chấp góc về C' in n for n in g['notes'])
            and T(ca('chc',[q8,None]))=='C' and T(ca('chc',[None,None]))==nen and T(ca('chc',[q8,q8],kick=cu))==nen
            and T(ca('chc',[q8,q8],chot=False))==nen and all(T(ca(m,[q8,q8]))==T(ca(m,[q9,q9]))!='C' for m in ('cor','h1','hc')))

def _ca37a_khop_ten_thieu():
    """22/12 (Athletic – Betis: máy ra None dù có XI chính thức): người đá chính không ghép được vào mẫu vẫn ra % khớp."""
    from khuon import gon
    mine=['Álvaro Vallés','Natan','Fran García','Marc Bartra','Ángel Ortiz','Isco','Marc Roca','Nelson Deossa','Abdessamad Ezzalzouli','Juan Hernández','Troy Parrott']
    fm=['Álvaro Vallés','Natan','Marc Bartra','Júnior Firpo','Héctor Bellerín','Isco','Marc Roca','Nelson Deossa','Abdessamad Ezzalzouli','Aitor Ruibal']
    ten=['Álvaro Valles','Natan','Marc Bartra','Junior Firpo','Héctor Bellerín','Isco','Marc Roca','Nelson Deossa','Cucho Hernández','Abde Ezzalzouli','Aitor Ruibal']
    r=dict(fm_pred_type='standard',fm_names=fm,xi_nguon_names=ten,mine=mine,best=mine,key=[],pos={'Juan Hernández':'FWD','Troy Parrott':'FWD'},vai={})
    b=gon.xi_chot(r); la=gon.xi_chot(dict(r,xi_nguon_names=[*ten[:8],'Người Mới',*ten[9:]]))
    import lineup; c=lineup.cung_nguoi
    return (b==dict(khop=8,vang_tc=['Troy Parrott'],vang_canh=[]) and la['khop']==7
            and gon.xi_chot(dict(r,xi_nguon_names=ten[:10])) is None and gon.xi_chot(dict(r,mine=[])) is None
            and gon.xi_chot(dict(r,fm_pred_type='predicted')) is None
            and c('Joe Scally','Joseph Scally') and c('Hirokazu Ishikara','Hirokazu Ishihara') and c('Chupete','Chupe')
            and not c('Léo Pereira','Léo Ceará') and not c('Jacob Ramsey','Jacob Murphy'))

CASES+=[('37(a)','Mục 37(a) (Nam 22/12) – chấp góc FT trận từ 23/12: một đội XI khớp < 80% → C, không xét vắng ai; góc FT/H1, kèo bàn, trận trước đó và lượt phân tích không đổi',_ca37a_siet_chap_goc),
        ('37(a)','Mục 37(a) (Nam 22/12) – % khớp XI vẫn tính được khi có người đá chính viết tên khác hoặc không có trong mẫu (Betis 22/12)',_ca37a_khop_ten_thieu)]
CASES+=[('37(a)','Mục 37(a) – lượt chốt: kèo góc, XI chính thức khớp < 80% và vắng ≥ 2 chủ lực hàng công hoặc chủ lực cánh → C; vắng 1 chủ lực khi khớp ≥ 80% (hoặc các trường hợp còn lại) → không hạ, đánh giá sâu; phân tích trước trận và kèo bàn không áp',_ca37a_xi_goc),
        ('37','Mục 37(b) – lượt chốt: R gợi ý theo tier, Ưu tiên 1, nhóm ổn định tốt/xấu, 30(c) phản bác; trần 2R/kèo, 2,5R/trận; phân tích trước trận không có',_ca37b_r_goi_y)]


def _ca32f_codex_mo_hinh():
    """Mục 32(f) (Nam 18/12): mọi việc giao Codex chạy gpt-6.3-astra, suy luận high; không còn lệnh codex exec trần."""
    import subprocess, glob
    from rules import registry
    from tools.codex_cau_hinh import ap
    goc=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
    lenh=subprocess.run(['bash',os.path.join(goc,'tools','codex_chay.sh'),'--in-lenh'],capture_output=True,text=True).stdout
    cfg=ap('model = "gpt-5"\nfoo = 1\n\n[mcp_servers.x]\nmodel = "giu"\n')
    tep=[os.path.join(goc,'..','CLAUDE.md'),os.path.join(goc,'..','.claude','skills','phan-tich-keo','SKILL.md')]
    tep+=glob.glob(os.path.join(goc,'khuon','*.md'))+glob.glob(os.path.join(goc,'khuon','*.py'))+glob.glob(os.path.join(goc,'tools','*'))
    tran=[f'{os.path.basename(f)}: {d[:60]}' for f in tep if os.path.isfile(f)
          for d in open(f,encoding='utf-8',errors='ignore').read().splitlines()
          if 'codex exec' in d and 'gpt-6.3-astra' not in d and 'codex_chay.sh' not in d and os.path.basename(f)!='codex_chay.sh']
    van=open(os.path.join(goc,'rules','quy_chuan.md')).read()
    return (registry.CODEX_MO_HINH=='gpt-6.3-astra' and registry.CODEX_SUY_LUAN=='high'
            and 'codex exec -m gpt-6.3-astra -c model_reasoning_effort=high' in lenh and '</dev/null' in lenh
            and cfg.startswith('model = "gpt-6.3-astra"\nmodel_reasoning_effort = "high"\nfoo = 1') and 'model = "giu"' in cfg
            and cfg.count('gpt-5')==0 and not tran
            and "'codex exec -m gpt-6.3-astra -c model_reasoning_effort=high'" in van)

CASES+=[('32','Mục 32(f) (Nam 18/12): mọi việc giao Codex (phân tích, chốt, chấm, RR, backtest, kiểm, kế hoạch ghi, lịch) chạy gpt-6.3-astra suy luận high qua tools/codex_chay.sh; config.toml khóa sẵn; tài liệu không còn codex exec trần',_ca32f_codex_mo_hinh)]


def _ca27b_ghep_ten_vang():
    """Mục 27(b)/32(c) (19/12, Kyoto – Alex Souza (Alex Negueba); Man City – Hull: Oliver/Oli McBurnie): cầu thủ vắng chắc chắn
    viết bằng bí danh trong ngoặc hoặc tên gọi tắt vẫn ghép đúng người trong mẫu → loại khỏi XI mô phỏng; không ghép nhầm người khác."""
    import lineup as LU
    from khuon import gon
    P={1:{'name':'Oli McBurnie'},2:{'name':'Alex Negueba'},3:{'name':'Oliver Arblaster'},4:{'name':'Kodai Nagata'}}
    qt=['Kodai Nagata','Alex Negueba']
    ll=dict(players=dict(out=[dict(name='Alex Souza',ten_goc=['Alex Souza (Alex Negueba)'],evidence=[dict(reason='suspension')])],unknown=[],**{'in':[]}),xi=dict(kind='predicted',players=['Kodai Nagata']))
    raw=dict(best=qt,key=[],fm_names=[],shape={'DEF':3,'MID':4,'FWD':3})
    txt=gon.luc_luong('Kyoto',ll,raw)
    return (LU.tim_cau_thu(['Oliver McBurnie'],P)==1 and LU.tim_cau_thu(['Alex Souza (Alex Negueba)'],P)==2
            and LU.khop_ten('Oliver Smith',P) is None
            and gon.du_bi(raw,ll)==[] and 'treo giò: Alex Negueba' in txt)

CASES+=[('27','Mục 27(b)/32(c) (19/12): cầu thủ vắng viết bí danh trong ngoặc hoặc tên gọi tắt (Oli ~ Oliver) vẫn ghép đúng người trong mẫu, không còn ở XI mô phỏng/“có thể dự bị”, mục 7 ghi đúng trụ cột vắng',_ca27b_ghep_ten_vang)]
# ---- Mục 17 (Nam 18/12/2026): RR ĐO THEO TIER – A 1,5R • B 1R • C+ 0,5R • C 0,25R; trước 18/12 giữ 1R ----
def _ca17_rr_tier_von():
    import datetime as dt
    from rules import rr_tier as RT
    from khuon.ket_qua import ket_qua_keo, grp
    ok = (RT.von('A', '2026-12-18'), RT.von('B', '2026-12-19'), RT.von('C+', '2026-12-18'), RT.von('C', '2026-12-18'),
          RT.von('', '2026-12-18'), RT.von('A', '2026-12-17')) == (1.5, 1.0, 0.5, 0.25, 0.25, 1.0)
    ok &= RT.rr('Thắng', 2.0, 'A', '2026-12-18') == 1.5 and RT.rr('Thua', 2.0, 'C', '2026-12-18') == -0.25
    ok &= abs(RT.rr('Thắng nửa', 1.9, 'C+', '2026-12-18') - 0.225) < 1e-9 and RT.rr('Thua nửa', 1.9, 'A', '2026-12-18') == -0.75
    ok &= RT.rr('Thắng', 2.0, 'A', '2026-12-17') == 1.0 and RT.rr('Chưa đá', 2.0, 'A') is None
    kq = {'ft': (1, 0), 'ht': None, 'stats': {}, 'source': {}}
    base = dict(mk='hc', line=-0.5, side=0, odds=2.0, chot=True, ev=0.10)
    a = ket_qua_keo(dict(base, t='A'), kq, dt.date(2026, 12, 18))              # thắng: 1,5 × 1 = +1,5R
    c = ket_qua_keo(dict(base, t='C', side=1), kq, dt.date(2026, 12, 18))      # thua: 0,25 × −1 = −0,25R
    cu = ket_qua_keo(dict(base, t='A'), kq, dt.date(2026, 12, 17))             # trước 18/12: 1R
    g = grp([a, c])
    ok &= a['rr'] == 1.5 and a['rr_1r'] == 1.0 and c['rr'] == -0.25 and cu['rr'] == 1.0
    # ROI = tổng RR / tổng vốn = 1,25 / 1,75; mục 26: kỳ vọng = Σ vốn × EV
    ok &= abs(g['roi'] - 100 * 1.25 / 1.75) < 1e-9 and abs(g['ky_vong'] - (1.5 * 0.10 + 0.25 * 0.10)) < 1e-9
    return bool(ok)


def _ca17_rr_tier_khung():
    import re
    from khuon import hien_thi as H
    from rules import rr_tier as RT
    a5 = H.a5_chuan(H.MAU_A5)
    cl = H.doi_cot(a5, -3)
    ok = RT.loi_rr_tier(a5) == [] and RT.them_rr_tier(a5) == a5 and RT.loi_rr_tier(H.MAU_A5) != []
    ok &= 'pl;plgoc*vn;' in a5 and 'TEXT(s/v;"0.0%")' in a5 and f'>={RT.NGAY_AP_SERIAL};' in a5
    ok &= '$AW$150:$AW$' in a5.split('vn;IF(', 1)[1][:500] and '$AT$150:$AT$' in cl.split('vn;IF(', 1)[1][:500]
    # tên biến LET không được trùng địa chỉ ô (pl1 = ô PL1 → #NAME? đã gặp khi thử trên Sheet TEST 18/12)
    ok &= not re.search(r'[;(]pl1;', a5)
    return bool(ok)


def _ca35_rr_tier():
    from rules import doi_tier as DT
    def d(ngay):
        return dict(ngay=ngay, tab='PL', row=150, lab='X – Y', mk='hc', odds=2.0,
                    truoc=dict(t='C', side=0, line=-0.5), chot=dict(t='A', side=0, line=-0.5))
    moi, cu = DT.gan_ket_qua([d('2026-12-18'), d('2026-12-16')], [dict(tab='PL', row=150, res='Thắng')])
    return (moi['rr'] == 1.5 and abs(moi['rr_doi'] - 1.25) < 1e-9 and cu['rr'] == 1.0 and cu['rr_doi'] == 1.0
            and moi['rr_1r'] == 1.0)


CASES += [
    ('17', 'Mục 17 RR theo tier (Nam 18/12): A 1,5R • B 1R • C+ 0,5R • C 0,25R, ROI = RR/vốn, trước 18/12 giữ 1R', _ca17_rr_tier_von),
    ('17', 'C17.9 – khung A5 bảng RR ngày tính RR theo tier (CL lệch cột), chạy lại không đổi, khung cũ bị chặn', _ca17_rr_tier_khung),
    ('26', 'Mục 26 – kỳ vọng và độ lệch chuẩn theo vốn tier mục 17', _ca17_rr_tier_von),
    ('35', 'Mục 35 – RR theo vốn tier chốt; RR do đổi tier = (vốn chốt − vốn trước) × RR 1R, vốn mục 17 từ 18/12', _ca35_rr_tier),
]



# ---- Mục 38 (Nam 18/12/2026, "/#"): hiển thị đổi tier/TOP/Ưu tiên lúc chốt T−20 + RR 2 dòng/nhóm ----
def _ca38_khung():
    from khuon import hien_thi as H
    from khuon.giai import COT
    from rules import doi_chot as DC
    a5 = H.a5_chuan(H.MAU_A5)
    cl = H.doi_cot(a5, -3)
    ok = DC.loi_doi_chot(a5) == [] and DC.them_doi_chot(a5, COT, 2199) == a5 and a5.count('(') == a5.count(')')
    ok &= 'MAP($AW$150:$AW$2199;$BN$150:$BN$2199;LAMBDA(t;s;' in a5            # (b) cột Tier 'cũ → mới'
    ok &= '$BK$150:$BK$2199' in cl and '$BL$150:$BL$2199' in cl and '$BN$150' not in cl   # CL lệch 3 cột
    for nhom in ('★ TOP khung giờ (trừ thẻ)', '2 kèo ưu tiên/trận (trừ thẻ)', 'Tier A (trừ thẻ)', 'Tier B (trừ thẻ)',
                 'Tier C+ (trừ thẻ)', 'Tier C (trừ thẻ)', 'Toàn bộ kèo có odds (trừ thẻ)', 'KÈO THẺ • RR RIÊNG (mục 29)'):
        ok &= f'fT("{nhom}";' in a5 and f'ff("{nhom}, 20p trước trận";' in a5 and a5.index(f'fT("{nhom}";') < a5.index(f'ff("{nhom}, 20p')
    ok &= 'kT;IF(dd*(tPT<>"")' in a5 and 'kT;IF(dd*(uPT<>"")' in a5 and DC.TIEU_DE_TOP in a5
    # lỗi 18/12: odds khối TOP/Ưu tiên phải là số odds gốc (TEXT(…;"0,0##") làm hiện 0.02); khung lỗi cũ được sửa và bị cổng chặn
    ok &= 'odn;IF($AT$150:$AT$2199="";"";$AT$150:$AT$2199);' in a5 and '"0,0##"' not in a5
    loi = a5.replace('odn;IF($AT$150:$AT$2199="";"";$AT$150:$AT$2199);', 'odn;IF($AT$150:$AT$2199="";"";TEXT($AT$150:$AT$2199;"0,0##"));')
    ok &= bool(DC.loi_doi_chot(loi)) and DC.them_doi_chot(loi, COT, 2199) == a5
    # tên biến LET không trùng địa chỉ ô (bài học pl1 18/12)
    ok &= not __import__('re').search(r'[;(](?:[a-zA-Z]{1,3}\d+);', a5.split('ARRAYFORMULA(LET(', 1)[1])
    from rules.rr_tier import loi_rr_tier
    ok &= loi_rr_tier(a5) == []
    return bool(ok)


def _ca38_khung_cu_bi_chan():
    import re
    from khuon import hien_thi as H
    from rules import doi_chot as DC
    from rules.rr_tier import them_rr_tier
    cu = them_rr_tier(H.them_khoi_35(re.sub(r'LET\(ngay;\d{5};', 'LET(ngay;$B$1;', H.MAU_A5, count=1)))
    return bool(DC.loi_doi_chot(cu)) and any('C38.3' in e for e in DC.loi_doi_chot(cu))


def _ca38_anh_truoc_chot():
    from khuon.giai import GIAI
    from rules import doi_chot as DC
    tab = GIAI['J1']['tab']
    truoc = {'AS305': 'Machida Zelvia 0 FT', 'AT305': 2.1, 'AW305': 'B', 'AY305': 'Ưu tiên 1 • ★ TOP 1 khung 17:00 • …', 'BN305': '',
             'AS306': 'Tài 2,25 bàn FT', 'AT306': 1.926, 'AW306': 'C', 'AY306': 'x', 'BN306': '',
             'AS307': 'Tài 9,5 góc FT', 'AT307': 1.9, 'AW307': 'C', 'AY307': 'x', 'BN307': 'B|Tài 9,5 góc FT|2|★ TOP 2 khung 17:00|'}
    blocks = [dict(cell=f"'{tab}'!AS305", value='Kashima Antlers +0,25 FT'), dict(cell=f"'{tab}'!AT305", value=1.885),
              dict(cell=f"'{tab}'!AW305", value='C'), dict(cell=f"'{tab}'!AY305", value='KHÔNG VÀO Ưu tiên/TOP'),
              dict(cell=f"'{tab}'!AW307", value='C')]
    out, thieu = DC.ke_hoach_bn({tab: truoc}, blocks, [('J1', 305), ('J1', 306), ('J1', 307), ('J1', 308)], GIAI)
    a = DC.doc_anh(out[0]['value']) if out else {}
    return (len(out) == 1 and out[0]['cell'] == f"'{tab}'!BN305"
            and out[0]['value'] == 'B|Machida Zelvia 0 FT|2,1|★ TOP 1 khung 17:00|Ưu tiên 1'
            and a['t'] == 'B' and a['uu'] == 'Ưu tiên 1' and thieu == [f'{tab}!BN308'])   # 306 không đổi, 307 giữ ảnh cũ


def _ca38_rr_hai_dong():
    import datetime as dt
    from khuon.ket_qua import ket_qua_keo, nhom_rr
    from rules import doi_chot as DC
    kq = {'ft': (1, 1), 'ht': None, 'stats': {}, 'source': {}}
    b = dict(mk='hc', line=0.25, side=0, odds=1.885, chot=True, ev=0.03, t='C', pri=None, top=None, row=305, tab='J1',
             truoc_chot=dict(t='B', side=1, line=0.0, odds=2.1, pri=1, top='★ TOP 1 khung 17:00'))
    tr = DC.keo_truoc_chot(b)
    sau, truoc = ket_qua_keo(b, kq, dt.date(2026, 12, 18)), ket_qua_keo(tr, kq, dt.date(2026, 12, 18))
    g = DC.ghep_nhom(nhom_rr([truoc]), nhom_rr([sau]))
    ok = DC.doi_cua(b) and not DC.doi_cua(dict(b, truoc_chot=dict(b['truoc_chot'], side=0, line=0.25)))
    ok &= truoc['res'] == 'Hoàn' and sau['res'] == 'Thắng nửa' and tr['pri'] == 1 and DC.keo_truoc_chot(dict(b, chot=False)) is not tr
    ok &= list(g)[:2] == ['Toàn bộ (trừ thẻ)', 'Toàn bộ (trừ thẻ), 20p trước trận'] and g['Ưu tiên']['n'] == 1 and g['Ưu tiên, 20p trước trận'] is None
    ok &= g['Tier B']['n'] == 1 and g['Tier C, 20p trước trận']['n'] == 1 and abs(g['Tier C, 20p trước trận']['rr'] - 0.25 * 0.885 / 2) < 1e-9
    return bool(ok)


def _ca38_mau_tier():
    from rules import doi_chot as DC
    rule = lambda v: {'ranges': [{'sheetId': 207}], 'booleanRule': {'condition': {'type': 'CUSTOM_FORMULA', 'values': [{'userEnteredValue': v}]}, 'format': {}}}
    sheets = [{'properties': {'sheetId': 207}, 'conditionalFormats': [rule('=AND($D5="B";$A5<>"Trận")'), rule('=$H5="Ưu tiên 1"'),
                                                                     rule('=AND($D5="C+";$A5<>"Trận")')]}]
    req = DC.ke_hoach_mau_tier(sheets, {207})
    moi = [r['updateConditionalFormatRule']['rule']['booleanRule']['condition']['values'][0]['userEnteredValue'] for r in req]
    sau = [{'properties': {'sheetId': 207}, 'conditionalFormats': [rule(moi[0]), rule('=$H5="Ưu tiên 1"'), rule(moi[1])]}]
    return (len(req) == 2 and moi[0] == '=AND(REGEXMATCH(TO_TEXT($D5);"(^|→ )B$");$A5<>"Trận")' and 'C\\+$' in moi[1]
            and len(DC.loi_mau_tier(sheets, {207})) == 2 and DC.loi_mau_tier(sau, {207}) == []
            and sheets[0]['conditionalFormats'][0]['booleanRule']['condition']['values'][0]['userEnteredValue'].startswith('=AND($D5'))


def _ca38_bo_suat_ha_tier():
    """Nam 19/12 09:18 ("/#"): kèo hạ khỏi A/B lúc chốt vẫn giữ dòng ở khối TOP/2 kèo ưu tiên (Tier 'B → C'), chỉ để
    trống nhãn TOP/Ưu tiên; kèo còn A/B giữ nhãn. Khung cũ 18/12 và bản 19/12 sáng (xóa dòng) đều tự sửa, cổng chặn."""
    from khuon import hien_thi as H
    from khuon.giai import COT
    from rules import doi_chot as DC
    a5 = H.a5_chuan(H.MAU_A5)
    ok = a5.count(DC.KG) == 2 and a5.count(DC.NHAN_SUAT) == 2 and a5.count(DC.TOP_UT) == 1 and DC.NHAN_CU not in a5
    ok &= a5.count('VSTACK(kN;kT);VSTACK(kN;kT)<>"#"') == 2 and 'VSTACK(kN;kG)' not in a5 and a5.count('(') == a5.count(')')
    cu18 = a5.replace(DC.KG, '').replace(DC.NHAN_SUAT, DC.NHAN_CU).replace(DC.TOP_UT, DC.TOP_UT_CU)
    sang19 = cu18
    for k in DC._KT:
        sang19 = sang19.replace(k, k + DC.KG)
    sang19 = sang19.replace('SUM(--(kT<>"#"))=0;', 'SUM(--(kG<>"#"))=0;').replace('VSTACK(kN;kT);VSTACK(kN;kT)<>"#"', 'VSTACK(kN;kG);VSTACK(kN;kG)<>"#"')
    for cu in (cu18, sang19):
        ok &= any('C38.5' in e for e in DC.loi_doi_chot(cu)) and DC.them_doi_chot(cu, COT, 2199) == a5
    ok &= DC.loi_doi_chot(a5) == []
    # màu tier cột F khối ★ TOP (Nam 19/12 09:19): thêm ở đầu danh sách (trước luật nền sọc); luật đứng sau sọc → xóa, thêm lại
    rule = lambda v, c=3: {'ranges': [{'sheetId': 207, 'startColumnIndex': c}], 'booleanRule': {'condition': {'type': 'CUSTOM_FORMULA', 'values': [{'userEnteredValue': v}]}, 'format': {'k': v[-12:]}}}
    d = [rule('=AND(REGEXMATCH(TO_TEXT($D5);"(^|→ )' + t + '$");$A5<>"Trận")') for t in ('A', 'B', 'C')]
    soc = rule('=AND($A5<>"";ISEVEN(MATCH($A5;UNIQUE($A$5:$A$400);0)))', 0)
    sheets = [{'properties': {'sheetId': 207}, 'conditionalFormats': d + [soc]}]
    req = DC.ke_hoach_mau_tier_top(sheets, {207})
    moi = [r['addConditionalFormatRule']['rule'] for r in req]
    dung = [{'properties': {'sheetId': 207}, 'conditionalFormats': moi[::-1] + d + [soc]}]
    sai = [{'properties': {'sheetId': 207}, 'conditionalFormats': d + [soc] + moi}]
    rs = DC.ke_hoach_mau_tier_top(sai, {207})
    ok &= len(req) == 3 and all(r['addConditionalFormatRule']['index'] == 0 for r in req) and moi[1]['ranges'][0]['startColumnIndex'] == 5
    ok &= 'TO_TEXT($F5);"(^|→ )B$"' in moi[1]['booleanRule']['condition']['values'][0]['userEnteredValue']
    ok &= DC.ke_hoach_mau_tier_top(dung, {207}) == [] and DC.loi_mau_tier_top(dung, {207}) == [] and len(DC.loi_mau_tier_top(sheets, {207})) == 3
    ok &= [r['deleteConditionalFormatRule']['index'] for r in rs[:3]] == [6, 5, 4] and len(rs) == 6 and len(DC.loi_mau_tier_top(sai, {207})) == 3
    return bool(ok)


def _ca17_r37_von():
    """Nam 19/12 ("/#"): kèo có R gợi ý mục 37 ở lượt chốt → vốn RR = đúng số R gợi ý (kể cả 0R); không có → theo tier;
    dòng phân tích trước trận giữ vốn tier; khung A5 đọc 'R gợi ý xR' trong AY."""
    import datetime as dt
    from khuon import hien_thi as H
    from khuon.ket_qua import ket_qua_keo, grp
    from rules import doi_chot as DC, rr_tier as RT
    kq = {'ft': (1, 0), 'ht': None, 'stats': {}, 'source': {}}
    base = dict(mk='hc', line=-0.5, side=0, odds=2.0, chot=True, ev=0.10, t='B', r37=dict(r=1.2, ly=[]))
    a = ket_qua_keo(base, kq, dt.date(2026, 12, 19))                               # 1,2 × 1 = +1,2R
    z = ket_qua_keo(dict(base, r37=dict(r=0.0, ly=[])), kq, dt.date(2026, 12, 19))  # R gợi ý 0R → vốn 0
    c = ket_qua_keo(dict(base, t='C', r37=None), kq, dt.date(2026, 12, 19))        # không có R gợi ý → C 0,25R
    cu = ket_qua_keo(base, kq, dt.date(2026, 12, 18))                              # trước 19/12: theo tier B 1R
    tr = ket_qua_keo(DC.keo_truoc_chot(dict(base, truoc_chot=dict(t='A', side=0, line=-0.5, odds=2.0))), kq, dt.date(2026, 12, 19))
    ok = abs(a['rr'] - 1.2) < 1e-9 and z['rr'] == 0 and z['von'] == 0 and c['rr'] == 0.25 and cu['rr'] == 1.0
    ok &= RT.r_goi_y(dict(base, chot=False)) is None and tr['von'] == 1.5 and abs(grp([a, z])['von'] - 1.2) < 1e-9
    ok &= RT.o_r37(1.2) == 'R gợi ý 1,2R' and RT.o_r37(1.0) == 'R gợi ý 1R' and RT.von('B', '2026-12-19', 0.8) == 0.8
    giu, H.RDX.them_khung = H.RDX.them_khung, lambda f, *_: f   # phần khung của ngày trước 24/12 (mục 46 bọc ngoài)
    try:
        a5 = H.a5_chuan(H.MAU_A5)
    finally:
        H.RDX.them_khung = giu
    ok &= RT.loi_r37(a5) == [] and 'REGEXEXTRACT($AY$150:$AY$2199;"R gợi ý ([0-9]+)")' in a5
    ok &= 'REGEXEXTRACT($AV$150:$AV$2199;"R gợi ý ([0-9]+)")' in H.doi_cot(a5, -3)   # CL lệch 3 cột
    i = a5.index('vn;IF(IFERROR(1*')
    j = a5.index(';1);', i) + 4
    tier_cu = 'vn;IF(IFERROR(1*$AQ$150:$AQ$2199;0)>=46374;IF($AW$150:$AW$2199="A";1,5;IF($AW$150:$AW$2199="B";1;IF($AW$150:$AW$2199="C+";0,5;0,25)));1);'
    cu5 = a5[:i] + tier_cu + a5[j:]
    ok &= bool(RT.loi_r37(cu5)) and RT.them_r37(cu5, '$AY$150:$AY$2199') == a5 and RT.them_r37(a5, '$AY$150:$AY$2199') == a5
    ok &= a5.count('(') == a5.count(')') and 'vnT;IF(IFERROR(1*$AQ$150:$AQ$2199;0)>=46374;IF(tiT="A";1,5;' in a5   # dòng trước chốt theo tier
    return bool(ok)


CASES += [
    ('38', 'Mục 38 – khung A5: Tier "cũ → mới", khối TOP/Ưu tiên đọc ảnh trước chốt, RR 2 dòng/nhóm (8 nhóm), CL lệch cột, chạy lại không đổi', _ca38_khung),
    ('38', 'C38.3 – khung A5 chưa tách dòng ", 20p trước trận" bị cổng chặn', _ca38_khung_cu_bi_chan),
    ('38', 'Mục 38(a) – lượt chốt ghi ô BN ảnh trước chốt khi đổi tier/cửa/odds/TOP/Ưu tiên; không đổi để trống; chốt lại giữ ảnh đầu; ô chưa đọc báo thiếu', _ca38_anh_truoc_chot),
    ('38', 'Mục 38(a)(e) – lượt chấm chấm kèo lúc phân tích (cửa/odds/tier trước chốt), RR ngày 2 dòng/nhóm theo vốn tier từng bản', _ca38_rr_hai_dong),
    ('38', 'C38.4 – màu tier tô theo tier sau mũi tên', _ca38_mau_tier),
    ('38', 'C38.5 (Nam 19/12) – khối TOP/Ưu tiên giữ dòng kèo hạ khỏi A/B lúc chốt (Tier B → C) nhưng để trống nhãn TOP/Ưu tiên; khung cũ tự sửa, cổng chặn', _ca38_bo_suat_ha_tier),
    ('17', 'C17.10 (Nam 19/12) – kèo có R gợi ý mục 37 lúc chốt: vốn RR = số R gợi ý (0R → 0); không có → theo tier; trước chốt giữ tier; khung A5 đọc AY', _ca17_r37_von),
    ('37', 'Mục 37(b) (Nam 19/12) – R gợi ý là vốn tính RR ngày/tuần của kèo; ghi trong kết luận AY lúc chốt', _ca17_r37_von),
]


# ---- A1 mục 39 (Nam 21/12, "/#"): kèo mở rộng BTTS, góc đội, chấp/Tài Xỉu bàn H1 ----
def _mr_q(gf,ga,home,cf=6,ca=4,g1=(1,0)):
    return dict(_q(gf,ga,home,cf=cf,ca=ca,cor=cf+ca),g1f=g1[0],g1a=g1[1])
def _ca39_mo_hinh():
    import math
    from model import mo_rong_eval
    from rules import keo_mo_rong as MR
    H=[_mr_q(2,1,True,cf=7,ca=3,g1=(1,0)) for _ in range(15)]; A=[_mr_q(1,1,False,cf=4,ca=6,g1=(0,1)) for _ in range(15)]
    kv={'lh':1.6,'la':1.1}
    ev=mo_rong_eval(H,A,{'btts':(0.5,1.60,2.40),'tgn':(5.5,1.90,1.90),'tgk':(4.5,1.90,1.90),'hc_h1':(-0.25,2.00,1.85),'tot_h1':(1.25,1.95,1.90)},kv)
    p=(1-math.exp(-1.6))*(1-math.exp(-1.1))
    ok=abs(kv['btts']-p)<1e-9 and set(ev)==set(MR.MA)
    ok&=ev['btts']['sides'][0]['ps']==1.0                             # mọi trận mẫu đều BTTS
    ok&=kv['tgn']==(7+6)/2 and kv['tgk']==(4+3)/2                     # góc đội = (được hưởng + đối thủ để hưởng)/2
    ok&=abs(kv['ty_le_h1']-0.4)<1e-9 and abs(kv['lh1']-1.6*0.4)<1e-9  # H1 = FT × tỷ lệ bàn H1/FT của mẫu (2/5)
    ok&=ev['tgn']['sides'][0]['ps']==1.0 and ev['tgk']['sides'][0]['ps']==0.0   # 7 > 5,5 mọi trận; 3 < 4,5
    ok&=ev['hc_h1']['sides'][0]['ps']==1.0                            # nhà dẫn 1–0 H1, khách thua 0–1 H1
    # ít mẫu H1 → tỷ lệ mặc định 0,44
    kv2={'lh':1.6,'la':1.1}; mo_rong_eval([dict(q,g1f=None) for q in H],[dict(q,g1f=None) for q in A[:8]]+A[8:],{},kv2)
    return ok and kv2['ty_le_h1']==MR.TY_LE_H1
def _ca39_cham():
    from rules import keo_mo_rong as MR
    H=[_mr_q(2,1,True,g1=(1,1)) for _ in range(10)]; A=[_mr_q(1,2,False,g1=(0,0)) for _ in range(10)]
    def b(mk,line,side=0):
        x=bet(mk,line=line,side=side,ev=0.06,evm=0.03); x.update(H=copy.deepcopy(H),A=copy.deepcopy(A),kv={'lh':1.5,'la':1.2,'btts':0.55,'lh1':0.6,'la1':0.5,'tgn':6,'tgk':4})
        return x
    g=G(b('btts',0.5)); keys=[m for m,_,_ in g['steps']]
    ok=g['t']=='B' and all(m in keys for m in ('6','15','16','8','14(8b)','23','27'))
    w,l=MR.trend5('btts',dict(line=0.5),dict(side=0),H,A); ok&=(w,l)==(10,0)
    x=b('tot_h1',1.25); x['H']=[dict(q,g1f=None,g1a=None) for q in x['H']][:7]+x['H'][7:]
    g2=G(x); ok&=g2['t']=='C' and any(m=='15' and d=='C' for m,_,d in g2['steps'])   # dưới 8 trận có tỷ số H1 → C
    ok&=any(m=='14(8)' for m,_,_ in G(b('hc_h1',-0.25))['steps'])                       # chấp H1 áp 14(8)
    ok&=registry.need('hc_h1')[-1]!='' and set(registry.COMMON)<=set(registry.need('btts'))
    return ok
def _ca39_ket_qua_h2h():
    from rules import keo_mo_rong as MR, h2h
    from khuon.ket_qua import so_do
    r=dict(ft=(2,1),ht=(0,1),stats={'cf_ca':(7,3)})
    ok=[so_do(m,r,0) for m in MR.MA]==[1,7,3,-1,1]
    ok&=so_do('btts',dict(ft=(2,0),ht=(1,0),stats={}),0)==0
    q=dict(date='2025-01-01',kick='2025-01-01T15:00:00Z',home_id=2,away_id=1,hg=1,ag=3,ket_thuc='FT',h1=(1,0),cor=(5,8))
    # đội nhà hiện tại = id 1 (đá sân khách ở trận cũ): bàn 3–1, H1 0–1, góc 8–5
    ok&=h2h.gia_tri('btts',q,1)==1 and h2h.gia_tri('hc_h1',q,1)==-1 and h2h.gia_tri('tot_h1',q,1)==1
    ok&=h2h.gia_tri('tgn',q,1)==8 and h2h.gia_tri('tgk',q,1)==5
    ok&=h2h.ket_qua('hc_h1',0.25,0,-1)==-1
    return ok
def _ca39_gia_may_doi_chieu():
    from khuon import anti_may, anti
    M=[dict(id=10,type='matchup',participants=[dict(alignment='home',name='Nha'),dict(alignment='away',name='Khach')],startTime='2026-12-21T20:00:00Z'),
       dict(id=11,type='special',parent=dict(id=10),special=dict(description='Both Teams To Score?'),participants=[dict(id=111,name='Yes'),dict(id=112,name='No')])]
    K=[dict(matchupId=11,type='moneyline',period=0,prices=[dict(participantId=111,price=-200),dict(participantId=112,price=170)]),
       dict(matchupId=10,type='total',period=1,prices=[dict(designation='over',points=1.25,price=-105),dict(designation='under',points=1.25,price=-105)])]
    P=anti_may.pinnacle_giai('PL',matchups=M,markets=K,now='2026-12-21T08:00:00+07:00')
    kt=P[10]['keo_them']; bt=next(g for g in kt if g['tt']=='btts')
    ok=bt['gia1']==1.5 and bt['gia2']==2.7 and bt['moc']==0.5 and any(g['tt']=='tot_h1' for g in kt)
    m=dict(nha='Nha',khach='Khach',keo_them=kt+[dict(tt='btts',loai_moc='chinh',nha_cai='Bet365',moc=0.5,gia1=1.30,gia2=3.2)])
    w=anti.doi_chieu_39(m)
    ok&=any('btts' in x and 'lệch Pinnacle' in x for x in w) and any('tgn' in x and 'đều chưa có' in x for x in w)
    ok&=any('tot_h1' in x and 'Anti chưa tìm được' in x for x in w)
    tc={'PL':{'Nha – Khach':dict(gia=[],keo_them=kt)}}
    return ok and anti.gia_chinh(tc,'PL','Nha','Khach','tot_h1')[0]==(1.25,1.952,1.952)
def _ca39_khoi_dong_nhan():
    from khuon.dinh_danh import thi_truong
    from khuon.giai import GIAI
    from rules import keo_mo_rong as MR
    ok=[thi_truong(MR.TEN[m]) for m in MR.MA]==list(MR.MA)
    ok&=all(tuple(GIAI[g]['tt'][-5:])==MR.MA for g in GIAI)
    import json
    khoa=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'khoa_thi_truong.json')))
    return ok and all(registry.need(mk)==lst for mk,lst in khoa.items())   # không đổi mục bắt buộc kèo cũ
CASES+=[('39','Mục 39(b) – mô hình kèo mở rộng: BTTS Poisson, góc đội (được hưởng + đối thủ để hưởng)/2, H1 = FT × tỷ lệ bàn H1 của mẫu (0,44 khi < 8 trận), mẫu theo từng trận',_ca39_mo_hinh),
        ('39','Mục 39(c) – kèo mở rộng chấm bằng phần chung (6, 15, 16, 8, 14(8b), 23, 27…); dưới 8 trận có tỷ số H1 → C; chấp H1 áp 14(8)',_ca39_cham),
        ('39','Mục 39(d)(f) – chấm sau trận BTTS/H1/góc đội đúng số đo; H2H theo góc nhìn đội nhà hiện tại',_ca39_ket_qua_h2h),
        ('39','Mục 39(e) – giá Pinnacle máy gồm BTTS trận đặc biệt + kèo H1; đối chiếu chéo Anti ↔ Pinnacle C39.2 (lệch > 0,15, thiếu một bên); gia_chinh đọc keo_them',_ca39_gia_may_doi_chieu),
        ('39','Mục 39(a)/0(h)(2) – nhãn 5 thị trường trên Sheet nhận đúng mã, khối 5 kèo ở cuối danh sách mọi giải, mục bắt buộc kèo cũ không đổi',_ca39_khoi_dong_nhan)]

K40='2026-12-22T12:00:00Z'; K40_CU='2026-12-20T12:00:00Z'
def _ca40_top():
    a=dict(bet(ev=0.10,kick=K40),t='B'); c=dict(bet('cor',line=9.5,ev=0.09,kick=K40),t='B')
    engine.rank({'m1':[a],'m2':[c]},{'m1':'20:00','m2':'20:00'})
    a0=dict(bet(ev=0.10,kick=K40_CU),t='B')
    engine.rank({'m1':[a0]},{'m1':'20:00'})
    return a.get('pri')==1 and c.get('pri')==1 and not a.get('top') and not c.get('top') and a0.get('top')=='★ TOP 1 khung 20:00'
CASES+=[('40','Mục 40(a) – Xỉu góc FT trận từ 22/12 tối đa C (trận trước 22/12 giữ tier cũ); Tài góc FT không đổi',
         lambda: T(bet('cor',line=9.5,side=1,kick=K40))=='C' and T(bet('cor',line=9.5,side=1,kick=K40_CU))=='A' and T(bet('cor',line=9.5,kick=K40))==T(bet('cor',line=9.5))),
        ('40','Mục 40(b) – Xỉu thẻ đạt lọc T1 (C+) trận từ 22/12 → C; trận trước 22/12 giữ C+',
         lambda: T(card(side=1,kvc=3.6,refd=-0.6,kick=K40))=='C' and T(card(side=1,kvc=3.6,refd=-0.6,kick=K40_CU))=='C+'),
        ('40','Mục 40(c) – kèo thiếu giá trận từ 22/12: tier C, ghi BỎ kèo (không vào, không hỏi giá)',
         lambda: (lambda g:g['t']=='C' and any(n.startswith('Mục 40(c)') for n in g['notes']))(G(bet(odds=None,ps=0.7,pm=0.6,ev=None,evm=None,kick=K40)))),
        ('40','Mục 40(d) – bỏ nhãn TOP trận từ 22/12: vẫn xếp Ưu tiên 1/2, không gán ★ TOP; trận trước 22/12 giữ TOP',_ca40_top)]

# ---- Tương thích dữ liệu cũ/mới (Nam 21/12 14:34): chỉ số FotMob theo hiệp thêm vào mẫu, bản v2 chưa áp ----
MOI=('c1f','c1a','xg1f','xg1a','npxg1f','npxg1a','sot1f','sot1a','bc1f','bc1a','tb1f','tb1a','npxgf','npxga',
     'xgspf','xgspa','sotf','sota','bcf','bca','tbf','tba','crf','cra','wide','wide_a','penf','pena','phut_f','phut_a')
def _ca_mr_tuong_thich():
    import copy as _c
    from model import evaluate, mo_rong_eval
    od={'btts':(0.5,1.80,2.00),'tgn':(5.5,1.90,1.90),'tgk':(4.5,1.90,1.90),'hc_h1':(0.0,2.00,1.85),'tot_h1':(1.0,1.95,1.90)}
    def mau(home,moi):
        q=_mr_q(2,1,home,cf=6,ca=4,g1=(1,0)); q.update(xgf=1.6,xga=1.0)
        if moi: q.update(c1f=3,c1a=2,xg1f=0.7,xg1a=0.4,npxg1f=0.7,npxg1a=0.4,sot1f=2,sot1a=1,bc1f=1,bc1a=0,tb1f=12,tb1a=8,
                         npxgf=1.5,npxga=0.9,xgspf=0.3,xgspa=0.2,sotf=5,sota=3,bcf=2,bca=1,tbf=25,tba=15,crf=16,cra=14,
                         wide=0.7,wide_a=0.68,penf=0,pena=0,phut_f=[30,70],phut_a=[80])
        return q
    cu=[mau(True,False) for _ in range(15)],[mau(False,False) for _ in range(15)]
    moi=[mau(True,True) for _ in range(15)],[mau(False,True) for _ in range(15)]
    tron=(cu[0][:7]+moi[0][7:]),(moi[1][:5]+[dict(q,**{k:None for k in MOI}) for q in moi[1][5:]])   # trộn cũ/mới/None (ESPN)
    out={}
    for ten,(H,A) in (('cu',cu),('moi',moi),('tron',tron)):
        for ban in ('v1','v2'):
            kv,_=evaluate(_c.deepcopy(H),_c.deepcopy(A),{}); ev=mo_rong_eval(_c.deepcopy(H),_c.deepcopy(A),od,kv,ban=ban)
            if set(ev)!=set(od) or not all(0<s['pe']<1 for x in ev.values() for s in x['sides']): return False
            out[ten,ban]=(kv['btts'],kv['lh1'],kv['tgn'],ev['tgn']['sides'][0]['ev'])
    ok=out['cu','v1']==out['moi','v1']==out['tron','v1']     # bản đang áp (v1) không đổi khi mẫu có thêm trường
    ok&=out['cu','v2'][2]==out['cu','v1'][2]                 # v2 thiếu tạt → góc đội về công thức cũ, không lỗi
    return ok
CASES+=[('39','Tương thích (Nam 21/12) – mẫu cũ không có chỉ số theo hiệp, mẫu mới, mẫu trộn/ESPN None: v1 giữ nguyên kết quả, v2 không lỗi, thiếu số thì lùi về công thức cũ',_ca_mr_tuong_thich)]

def _ca39_ax_pinnacle():
    from khuon import gon
    from rules import keo_mo_rong as MR
    src='Pinnacle 2026-12-21T14:53:35+07:00 • Pinnacle Arcadia guest'
    ok=gon.MO_RONG==MR.MA
    ok&=all(gon.ax(dict(mk=mk,s={'odds':1.9},price_src=src))=='Giá lúc 14:53 21/12' for mk in MR.MA)
    ok&=gon.ax(dict(mk='btts',s={'odds':1.9},price_src='người dùng'))=='Giá người dùng gửi'
    return ok and gon.ax(dict(mk='cor',s={'odds':1.9},price_src=src))=='Giá người dùng gửi'   # góc/thẻ: giá Pinnacle đi qua gói Anti
CASES+=[('39','Mục 39(e) – cột AX kèo mở rộng giá Pinnacle máy ghi "Giá lúc <giờ VN>", không ghi nhầm "Giá người dùng gửi" (lỗi PL 22/12 AX650–654)',_ca39_ax_pinnacle)]

# ---- A1 mục 41 (Nam 21/12 15:00): nâng cấp kèo mở rộng theo backtest 252 trận ----
def _ca41_mo_hinh():
    import copy as _c
    from model import evaluate, mo_rong_eval, W41
    H=[_mr_q(2,1,True,cf=7,ca=3,g1=(1,0)) for _ in range(15)]; A=[_mr_q(1,1,False,cf=4,ca=6,g1=(0,1)) for _ in range(15)]
    od={'btts':(0.5,1.60,2.40),'tgn':(5.5,1.90,1.90),'tgk':(4.5,1.90,1.90),'hc_h1':(-0.25,2.00,1.85),'tot_h1':(1.25,1.95,1.90)}
    kv={'lh':1.6,'la':1.1}; e=mo_rong_eval(_c.deepcopy(H),_c.deepcopy(A),od,kv)
    kv1={'lh':1.6,'la':1.1}; e1=mo_rong_eval(_c.deepcopy(H),_c.deepcopy(A),od,kv1,ban='v1')
    s=e['btts']['sides'][0]; ok=W41==(0.6,0.2,0.2) and abs(s['pe']-(0.6*s['pm']+0.2*s['psa']+0.2*s['pf']))<1e-9
    k=e['tgk']['sides'][0]; ok&=abs(k['pe']-(0.6*k['pm']+0.2*k['psa']+0.2*k['pf']))<1e-9
    ok&=e['tgn']==e1['tgn'] and e['tot_h1']==e1['tot_h1'] and e['hc_h1']==e1['hc_h1']   # góc nhà, H1 giữ nguyên
    ok&=e['tgk']!=e1['tgk'] and e['btts']!=e1['btts']
    return ok
def _ca41_chap_h1():
    def mk(ev,kick):
        a=bet('hc_h1',line=-0.25,ev=ev,evm=0.03,kick=kick)
        a.update(H=[_mr_q(2,1,True) for _ in range(10)],A=[_mr_q(1,2,False) for _ in range(10)],kv={'lh':1.5,'la':1.2,'btts':0.55,'lh1':0.6,'la1':0.5,'tgn':6,'tgk':4})
        return G(a)
    co=lambda g:any(n.startswith('Mục 41(c)') for n in g['notes'])
    g,g8,gc=mk(0.06,K40),mk(0.09,K40),mk(0.06,K40_CU)
    return g['t']=='C+' and co(g) and g8['t'] in ('A','B') and not co(g8) and gc['t']=='B' and not co(gc)
CASES+=[('41','Mục 41(a)(b) – BTTS và góc đội khách trọng số 60/20/20, góc khách không co về mốc; góc đội nhà, chấp/Tài Xỉu H1 giữ mô hình cũ',_ca41_mo_hinh),
        ('41','Mục 41(c) – chấp bàn H1 EV < 8% không lên B (tối đa C+), trận trước 22/12 giữ quy tắc cũ',_ca41_chap_h1)]

def _ca41_cong_lech():
    import datetime as _d
    from rules import kiem_lech_tt as KL
    def o(mk,w):
        pm,ps,pf,od=0.55,0.6,0.5,2.0; psa=(ps+pf)/2; ev=od*(w[0]*pm+w[1]*psa+w[2]*pf)-1
        return dict(mk=mk,odds=od,pf=pf,ps=ps,psa=psa,evm=pm*od-1,ev=ev,time='03:00',tab='PL',row=650,lab='x',side=0,
                    sides=[dict(odds=2.0),dict(odds=2.0)],steps=[],notes=[],t='C')
    d=_d.date(2026,12,22)
    e41,_,_=KL.kiem([o('btts',(0.6,0.2,0.2)),o('tgk',(0.6,0.2,0.2)),o('btts',(0.4,0.3,0.3)),o('tgk',(0.1,0.3,0.6))],d)
    esai,_,_=KL.kiem([o('tgn',(0.6,0.2,0.2))],d)
    return not e41 and len(esai)==1
CASES+=[('41','Mục 41 – cổng kiểm EV mục 8 nhận trọng số 60/20/20 cho BTTS/góc đội khách (và trọng số cũ cho hồ sơ trước), góc đội nhà vẫn 10/30/60',_ca41_cong_lech)]

# ---- A1 mục 42 (Nam 21/12 15:18): thử song song La Liga + chấp góc, chỉ tính từ hồ sơ, không đổi tier ----
def _ca42_thu():
    from rules import thu_42 as T
    chc=dict(mk='chc',odds=1.9,t='C+',line=-1.5,side=1,steps=[['8','tier B',None],['8','lệch thị trường 11,0 điểm > 8 → tối đa C+','C+']])
    ok=T.bien_the_a(chc)=='B'
    chc2=dict(chc,steps=chc['steps']+[['30(c)','phản bác','C']],t='C'); ok&=T.bien_the_a(chc2)=='C+'
    ok&=T.bien_the_a(dict(chc,steps=[['8','tier C',None]],t='C'))=='C'
    ll=dict(tab='LL',mk='hc',odds=2.0,pm=0.62,pf=0.48,ps=0.6,psa=0.54,ev=0.4*0.62*2+0.3*0.54*2+0.3*0.48*2-1,t='C+',
            steps=[['8','tier B',None],['8','lệch thị trường 9,0 điểm > 8 → tối đa C+','C+']])
    b25=T.bien_the_b(ll,0.25); b50=T.bien_the_b(ll,0.5)
    ok&=b25['ev']<ll['ev'] and b50['ev']<b25['ev'] and b50['gap']<b25['gap']
    ok&=T.bien_the_b(dict(ll,tab='PL'),0.25) is None and T.bien_the_b(dict(ll,mk='cor'),0.25) is None
    lam=T.ky_vong_thi_truong(4.5,1.9,1.9); ok&=4.0<lam<5.5
    rows=[dict(mk='tgn',line=6.5,sides=[dict(side=0,odds=1.9),dict(side=1,odds=1.9)]),dict(mk='tgk',line=3.5,sides=[dict(side=0,odds=1.9),dict(side=1,odds=1.9)])]
    c=T.bien_the_c(dict(chc,line=-1.5,side=0),rows); ok&=c['chieu']=='đồng chiều' and T.bien_the_c(dict(chc,line=-1.5,side=1),rows)['chieu']=='ngược chiều'
    return ok
CASES+=[('42','Mục 42 – thử song song (ĐANG THỬ): (a) chấp góc bỏ riêng lọc lệch giữ bước hạ khác; (b) La Liga co mô hình 25/50% chỉ hc/tot/h1/chc; (c) chấp góc đối chiếu chiều với thị trường góc từng đội',_ca42_thu)]

# ---- Mục 25: tên đội phải khớp đúng dòng ClubElo của chính đội đó (22/12: Málaga từng trỏ Mallorca, PSG từng khớp Paris FC) ----
def _ca25_ten_elo():
    from khuon import nap
    dung={'Málaga':'Malaga','Mallorca':'Mallorca','Paris Saint-Germain':'Paris SG','Paris FC':'Paris FC'}
    return all(nap._elo_key(t)==k and nap.elo_club(t)==(nap.ELO_ALL[k][1],'ClubElo') for t,k in dung.items())
CASES+=[('25','Mục 25 – Málaga/Mallorca và Paris Saint-Germain/Paris FC lấy đúng Elo của từng đội',_ca25_ten_elo)]

# ---- A1 mục 43 (Nam 22/12): cầu dao tier A/B La Liga + chạy thử mô hình mới ----
def _ca43_trang_thai():
    """30 kèo gần nhất, chỉ kèo đá trước ngày xét; máy kém giá → khóa, không kém → mở, chưa đủ 30 → khóa."""
    from rules import cau_dao as C
    d=lambda n,pe,y:[dict(ngay=f'2026-11-{i%28+1:02d}',gio='20:00',mid=f'LL{i}',mk='hc',pe=pe,pf=0.5,y=y) for i in range(n)]
    kem,tot=d(30,0.7,0.0),d(30,0.7,1.0)
    return (C.trang_thai('LL','hc','2026-12-23',kem)['khoa'] and not C.trang_thai('LL','hc','2026-12-23',tot)['khoa']
            and C.trang_thai('LL','hc','2026-12-23',tot[:29])['khoa'] and C.trang_thai('LL','tot','2026-12-23',tot)['n']==0
            and not C.trang_thai('LL','hc','2026-12-23',kem+[dict(r,ngay='2026-12-01',mid='m'+r['mid']) for r in tot])['khoa']
            and C.trang_thai('LL','hc','2026-12-01',kem+[dict(r,ngay='2026-12-01',mid='m'+r['mid']) for r in tot])['khoa'])

def _ca43_engine():
    """Bước 43: chỉ La Liga, chỉ trận từ 23/12, chỉ hạ A/B về C+; thị trường mở thì giữ tier."""
    from unittest.mock import patch
    from rules import cau_dao as C, engine as E
    def cham(khoa,tab='LL',kick='2027-01-03T20:00:00Z'):
        b=bet(tab=tab,kick=kick)
        with patch.object(C,'trang_thai',return_value=dict(khoa=khoa,n=30,chenh=0.02 if khoa else -0.02)):
            r=E._grade(b)
        return r['t'],[x for x in r['steps'] if x[0]=='43'],b.get('truoc_cau_dao')
    goc=cham(False,'PL')[0]
    a,s,tr=cham(True); m,s2,tr2=cham(False)
    return (goc in ('A','B') and a=='C+' and s[0][2]=='C+' and tr==goc and m==goc and s2[0][2] is None and tr2 is None
            and cham(True,'PL')[:2]==(goc,[]) and cham(True,kick='2026-12-21T20:00:00Z')[:2]==(goc,[]))

def _ca43_so():
    """Lượt chấm nối sổ: chỉ La Liga + 5 thị trường, bỏ hoàn/chờ, chấm lại thay dòng cũ, chạy lại không đổi."""
    import tempfile
    from rules import cau_dao as C
    o=dict(tab='LL',mid='LL1',mk='hc',res='Thắng nửa',ev=0.05,odds=2.0,pf=0.5,kick='2027-01-03T20:00:00Z')
    with tempfile.TemporaryDirectory() as tmp:
        a=C.cap_nhat([o,dict(o,mk='card'),dict(o,tab='PL'),dict(o,mk='tot',res='Hoàn'),dict(o,mk='cor',res='Chờ số liệu')],tmp)
        r=C.doc('LL',tmp); b=C.cap_nhat([o],tmp); c=C.cap_nhat([dict(o,res='Thua')],tmp); r2=C.doc('LL',tmp)
    return a==1 and b==0 and c==1 and r==[dict(ngay='2027-01-04',gio='03:00',mid='LL1',mk='hc',pe=0.525,pf=0.5,y=0.75)] and r2[0]['y']==0.0 and len(r2)==1

def _ca43_thu():
    """Mô hình chạy thử: khóa số dự báo trận Athletic Club – Real Betis 22/12 (không ai chỉnh tham số trong thời gian thử)."""
    import importlib.util
    if importlib.util.find_spec('numpy') is None: return True          # bản thử chỉ ghi nhận: máy thiếu numpy không được chặn lượt phân tích
    from rules import thu_43 as T
    d=T.doc(); cu=[r for r in d['tran'] if r['utc']<='2026-12-21T20:00:00Z']
    x=T.du_bao(dict(d,tran=cu))['5868172']
    gan=lambda a,b:all(abs(p-q)<1e-3 for p,q in zip(a,b))
    P=T.xac_suat('hc',[1.5,1.0],-0.5)
    return gan(x['V2'],[1.6504,1.3397]) and gan(x['G2'],[6.9211,3.9437,2.8716,2.1433]) and abs(P.sum()-1)<1e-4 and T.DANG_THU in T.bang('2026-12-23','2026-12-23')

CASES+=[('43','Mục 43(a) – cầu dao: 30 kèo gần nhất đá trước ngày xét, máy kém giá hoặc chưa đủ thì khóa, không kém thì tự mở',_ca43_trang_thai),
        ('43','Mục 43(a) – bước 43 chỉ hạ A/B La Liga về C+ từ trận 23/12; giải khác, trận trước đó, thị trường mở giữ nguyên',_ca43_engine),
        ('43','Mục 43(b) – lượt chấm nối sổ cầu dao đúng dòng, chạy lại không nhân đôi',_ca43_so),
        ('43','Mục 43(d) – chạy thử V2/G2 (ĐANG THỬ): dự báo khóa đúng bản đã backtest 22/12',_ca43_thu)]

# ---- mục 44: bộ quy chuẩn riêng La Liga (Nam 22/12/2026 14:53)
TC44=dict(gia=.50,mau=.56,xg=.58,suc=.62,dh=.60,pd5=.64)             # TB 58,33% → @2,00 EV +16,7% (A)
def bet44(mk='hc',line=-0.5,side=0,odds=2.0,tc=None,thieu=None,tab='LL',kick='2027-01-02T13:00:00Z',**kw):
    """Kèo La Liga chấm theo 6 tiêu chí; tc = xác suất của cửa `side`; hai cửa cùng giá nên giá bỏ biên = 50%."""
    from rules import la_liga_44 as L
    b=bet(mk,line,side,o2=odds,odds=odds,tab=tab,kick=kick,**kw)
    tc=dict(zip(L.THU_TU['ban' if mk in L.BAN else 'goc'],(tc or TC44).values()))
    x=L.cham_x(mk,b['x'],{k:v if v is None or side==0 else 1-v for k,v in tc.items()},thieu)
    return dict(b,x=x,s=x['sides'][side])
def _ts44(ev): return dict.fromkeys(TC44,None)|dict(gia=.50,mau=(1+ev)/2*2-.50)       # hai tiêu chí, TB = (1+ev)/2 tại giá 2,00

def _ca44_tier():
    """TB 6 tiêu chí chia đều; A ≥ 10%, B ≥ 5%, C+ ≥ 2%; thiếu tiêu chí → chia đều phần còn lại; không dùng ngưỡng mẫu mục 8."""
    from rules import la_liga_44 as L
    s=bet44()['s']; g=lambda ev:G(bet44('tot',2.5,tc=_ts44(ev)))['t']
    return (abs(s['pe']-sum(TC44.values())/6)<1e-9 and abs(s['ev']-(2*s['pe']-1))<1e-9
            and abs(L.gop(dict(TC44,dh=None,pd5=None))-(.50+.56+.58+.62)/4)<1e-9
            and [g(e) for e in (.101,.099,.051,.049,.021,.019,-.05)]==['A','B','B','C+','C+','C','C']
            and G(bet44('tot',2.5,ps=.40,psa=.45,pm=.45,evm=-.1))['t']=='A' and L.gop(dict.fromkeys(TC44))is None)

def _ca44_pham_vi():
    """Chỉ La Liga, 5 kèo chính, trận từ 23/12/2026 giờ VN; tắt công tắc thì trở lại bộ cũ; bộ cũ chấm y như trước khi không có b44."""
    from unittest.mock import patch
    from rules import la_liga_44 as L
    k='2026-12-22T17:00:00Z'                                           # 00:00 ngày 23/12 giờ VN
    dung=all(L.ap('LL',m,k) for m in ('hc','tot','cor','h1','chc'))
    sai=any(L.ap(t,'hc',k) for t in ('PL','BL','J1','CL','EL')) or any(L.ap('LL',m,k) for m in ('card','btts','tgn','tgk','hc_h1','tot_h1'))
    with patch.object(L,'BO_MOI',False): tat=L.ap('LL','hc',k) or L.chan_han('2027-06-01')
    cu=G(bet(tab='PL',kick=k))
    return dung and not sai and not L.ap('LL','hc','2026-12-22T16:59:00Z') and not tat and not [z for z in cu['steps'] if z[0]=='44']

def _ca44_chap_ban():
    """Chấp bàn giữ A/B khi đủ cả 5 tiêu chí ngoài giá cao hơn giá và cầm đội được chấp từ +1; đội chấp mốc nào cũng được."""
    t=lambda line,side=0,**tc:G(bet44('hc',line,side,tc=dict(TC44,**tc)))['t']
    duoc=[t(l) for l in (0,.25,.5,.75,1,1.5)]; khach=[t(-l,1) for l in (0,.75,1)]; manh=[t(-.25),t(-1.5),t(.5,1)]
    kem=[t(1,suc=.49),t(1,suc=None),t(-1,mau=.50)]                   # thấp hơn, thiếu số, bằng giá
    khac=G(bet44('tot',2.5,tc=dict(TC44,suc=.49)))['t']                # Tài/Xỉu không siết
    b=[z for z in G(bet44('hc',.5))['steps'] if z[0]=='44' and z[2]=='C+']
    return (duoc==['C+']*4+['A','A'] and khach==['C+','C+','A'] and manh==['A']*3 and kem==['C+']*3 and khac=='A' and len(b)==1)

def _ca44_buoc():
    """Bước cũ 8, 14(8), 14(8b), 20(d), 28, 30(c), 43 không hạ; 27, 14(1), 40(a), thiếu số trận đội vẫn hạ."""
    from unittest.mock import patch
    from rules import cau_dao as C
    ha=lambda b:[z for z in G(b)['steps'] if z[2]]
    co=lambda b,m:any(z[0]==m for z in G(b)['steps'])
    kem=[_q(0,3,True) for _ in range(10)]; hay=[_q(3,0,False) for _ in range(10)]
    with patch.object(C,'trang_thai',side_effect=AssertionError('bước 43 không được gọi')):
        a=bet44('hc',-1,H=kem,A=hay,gap=.3); h=G(a)
        giu=(h['t']=='A' and not ha(a) and co(a,'14(8)') and co(a,'14(8b)') and not co(a,'43')
             and T(bet44('hc',1,1,H=hay,A=[_q(1,1,False) for _ in range(10)]))=='A')
        l=dict(att=(.80,False),**{'def':(1.0,False)}); d=dict(att=(1.0,False),**{'def':(1.0,False)})
        ha27=T(bet44('hc',-1,lineup=(l,d)))=='B'
        ha14=T(bet44('hc',-1,move=dict(back=True,txt='giá tăng')))=='C'
        xiu=T(bet44('cor',10,1))=='C' and T(bet44('cor',10,0))=='A'
        th=G(bet44('tot',2.5,thieu='Đội X chưa có số trận 21/12'))
    return giu and ha27 and ha14 and xiu and th['t']=='C' and any('thiếu số liệu đội' in n for n in th['notes'])

def _dong44(b,**kw):
    r=G(b); s=b['s']
    return dict(dict(tab='LL',mid='LL1',mk=b['mk'],kick=b['kick'],lab='A – B (Nhà)',side=s['side'],line=b['x']['line'],odds=s['odds'],ev=s['ev'],pm=b['x']['b44']['tc']['xg'] if s['side']==0 else 1-b['x']['b44']['tc']['xg'],
                sides=[dict(side=z['side'],odds=z['odds']) for z in b['x']['sides']],b44=b['x']['b44'],t=r['t'],steps=r['steps']),**kw)
def _ca44_cong():
    """Cổng tính lại từ hồ sơ: hồ sơ đúng 0 lỗi; sửa tier, EV, giá, chọn cửa kém, thiếu b44, áp nhầm giải đều bị bắt."""
    from rules import la_liga_44 as L
    o=_dong44(bet44('hc',1)); dung=[o,_dong44(bet44('hc',.5)),_dong44(bet44('cor',10,1)),_dong44(bet44('tot',2.5,thieu='x')),_dong44(bet44('chc',-1.5,1))]
    xau=[dict(o,t='B'),dict(o,ev=o['ev']+.01),dict(o,sides=[dict(side=0,odds=2.0),dict(side=1,odds=1.8)]),dict(o,b44=None),dict(o,tab='PL'),
         dict(_dong44(bet44('hc',.5)),t='B'),dict(_dong44(bet44('tot',2.5,thieu='x')),t='C+'),
         _dong44(bet44('tot',2.5,tc={k:1-v for k,v in TC44.items()})),dict(o,steps=o['steps']+[['28','x','B']])]
    return not any(L.loi_ho_so(z) for z in dung) and all(L.loi_ho_so(z) for z in xau) and L.loi_ho_so(dict(tab='PL',mk='hc',odds=2.0,kick=o['kick']))==[]

def _ca44_song_song():
    """Bộ cũ chấm song song: cửa ngược thì đảo kết quả, sổ cầu dao nhận bản cũ; sổ RR nối không nhân đôi, chấm lại thay dòng."""
    import tempfile
    from rules import la_liga_44 as L
    cu=dict(side=1,odds=1.9,ps=.5,psa=.5,pm=.5,pf=.5,ev=-.05,evm=-.05,line=1,t='C+',steps=[],notes=[])
    o=_dong44(bet44('hc',1),cu44=cu,res='Thắng nửa',rr=.75,von=1.5,chot=True); dc=L.dong_cu([o])[0]; nc=L.nhu_cu(o)
    with tempfile.TemporaryDirectory() as tmp:
        n=[L.ghi_rr([o,dict(o,tab='PL',b44=None,mid='P')],tmp),L.ghi_rr([o],tmp),L.ghi_rr([dict(o,res='Thua',rr=-1.5)],tmp)]; r=L._doc_rr(tmp)
    return (dc['res']=='Thua nửa' and dc['odds']==1.9 and dc['side']==1 and nc['dao44'] and nc['t']=='C+' and n==[1,0,1] and len(r)==1
            and (r[0]['ngay'],r[0]['gio'],r[0]['rr'],r[0]['cu']['res'])==('2027-01-02','20:00',-1.5,'Thắng') and 'doi_manh' not in r[0])

def _ca44_han():
    """Hết hạn thử 31/01/2027: RR kèo B trở lên không dương hoặc chưa có kèo → chặn chờ Nam; dương hoặc Nam cho chạy tiếp → không chặn."""
    import json, tempfile
    from unittest.mock import patch
    from rules import la_liga_44 as L
    def chay(ds,ngay='2027-02-01'):
        with tempfile.TemporaryDirectory() as tmp:
            L.tep_rr(tmp).write_text(json.dumps(ds)); return L.chan_han(ngay,tmp)
    r=lambda rr,t='B',ngay='2027-01-10':dict(ngay=ngay,gio='20:00',mid=f'{rr}{t}{ngay}',mk='hc',t=t,rr=rr,odds=2.0,res='Thắng')
    with patch.object(L,'QUYET_DINH','tiep'): tiep=chay([r(-1)])
    return (all([chay([]),chay([r(-1)]),chay([r(1),r(-1)]),chay([r(-1),r(5,'C+')]),chay([r(-1),r(5,ngay='2027-02-01')])])
            and 'báo Nam' in chay([r(-1)]) and not chay([r(-1)],'2027-01-16') and not chay([r(-1)],'2027-01-31') and not chay([r(1.2),r(-1)]) and not tiep)

def _ca44_chu():
    """Lý do ghi ở ô kết luận khớp EV và bước hạ; ô nhận định có bản ngắn đủ 6 số; cổng bắt câu sai."""
    from khuon import trinh_bay as TB
    from rules import la_liga_44 as L
    def cau(b,**kw):
        r=b|{k:v for k,v in G(b).items() if k in('t','steps')}|kw; return r,TB.reason_c(r)
    ev=lambda e,**kw:cau(bet44('tot',2.5,tc=_ts44(e)),**kw)
    r1,c1=ev(.10,t='C',tier_truoc_nguon='A'); r2,c2=ev(.03); r3,c3=ev(.01); _,c4=cau(bet44('hc',.5)); _,c5=cau(bet44('tot',2.5,thieu='x'))
    _,c6=cau(bet44('hc',1,move=dict(back=True,txt='giá tăng')))
    dung=(c1=='chưa đủ nguồn bắt buộc (mục 0(l))' and c2=='EV từ 2% đến dưới 5% (mục 44)' and c3=='EV dưới 2% (mục 44)'
          and c4=='chấp bàn chưa đủ điều kiện (mục 44)' and c5=='thiếu số liệu đội (mục 44)' and c6=='hạ theo mục 14(1)')
    o=dict(b44=dict(tc={}),ev=.10,t='C'); cau_=lambda x:L.loi_chu(o,f'… • EV +10,0% • {x} • C • không vào')
    cong=not cau_(c1) and cau_('EV dưới 2% (mục 44)') and cau_('EV từ 2% đến dưới 5% (mục 44)') and cau_('xem các mục đã kiểm') and L.loi_chu(o,'EV +9,0%')
    lam_tron=[L.chu_ev(x) for x in (.0196,.02,.0496,.0996,.1,.146,-.004)]==['+1.96%','+2.0%','+4.96%','+9.96%','+10.0%','+14.6%','-0.4%']
    b=bet44('hc',1); dai,ngan=L.chu_av(b),L.chu_av(b,ngan=True)
    return dung and bool(cong) and lam_tron and len(ngan)<110<len(dai) and all(str(round(v*100)) in ngan for v in TC44.values())

def _ca31_cau():
    """Mọi câu H2H bộ máy sinh ra phải được cổng nhận (21/12 Deportivo – Real Madrid, 20/12 Rayo – Málaga: thiếu tỷ số H1 bị chặn cả lượt);
    bước rút gọn AY không đổi câu này."""
    from khuon import gon
    from rules import h2h as H2, noi_dung as N
    tran=[dict(utc='2026-01-01T20:00:00Z',th=1,ta=2,gf=1,ga=0,cu=False)]; ra=set()
    for mk in ('hc','tot','cor','h1','card','chc','btts','tgn','tgk','hc_h1','tot_h1'):
        for ds in ([],tran):
            for moc,cua in ((1.5,0),(None,None)):
                try: ra.add(H2.ghi_keo(mk,moc,cua,ds,1))
                except KeyError: pass
    ra.add(H2.ghi_buoc({}))
    return len(ra)>=5 and any('tỷ số H1' in x for x in ra) and all(N._H2H.search(x) and N._H2H.search(gon.rut_gon_ay(x+' •'+' x'*900)) for x in ra)

def _ca44_so():
    """Sổ nền khóa đúng bản đã thử; xác suất kèo châu Á cộng đủ; thiếu trận mới nhất của đội → báo thiếu; ghép tên đội hình."""
    import shutil, tempfile
    from rules import la_liga_44 as L
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(L.tep_nen(),L.tep_nen(tmp)); st=L.trang_thai(tmp); q=lambda ngay:[dict(lg='LaLiga',identity=(1,2,ngay))]
        moi=st['doi'][L.DOI[8634]]['tran'],st['doi'][L.DOI[8633]]['tran']
        du=L.chuan_bi((8634,8633),'2027-01-10T20:00:00Z',(q(moi[0]),q(moi[1])),hc=(-.5,1.9,2.0),tot=(2.75,1.9,1.98),thu_muc=tmp)
        thieu=L.chuan_bi((8634,8633),'2027-01-10T20:00:00Z',(q('2027-01-05T20:00:00Z'),q(moi[1])),thu_muc=tmp)
    doi=[c['ten'] for c in st['cau_thu'].values() if c.get('doi')==L.DOI[8634] and c.get('ten')][:11]
    _,n=L.ghep_xi(st,L.DOI[8634],doi)
    x=dict(line=-.5,sides=[dict(side=0,odds=1.9,ps=.5,pm=.5),dict(side=1,odds=2.0,ps=.5,pm=.5)])
    tc=L.tieu_chi('hc',x,du['kv'],du['phan_tan'])
    p=[L.p_ban(1.6,1.1,'hc',m) for m in (-1,-.5,0,.5,1)]
    return (st['n']==3150 and not du['thieu'] and all(v is not None and 0<v<1 for v in tc.values()) and thieu['kv'] is None and '06/01' in thieu['thieu']
            and n==11 and p==sorted(p) and abs(L.p_ban(1.3,1.3,'hc',0)-.5)<1e-9)

CASES+=[('44','Mục 44(a)(b)(c) – La Liga: 6 tiêu chí chia đều, thiếu thì chia đều phần còn lại, ngưỡng A 10% / B 5% / C+ 2%',_ca44_tier),
        ('44','Mục 44 – phạm vi: chỉ La Liga, 5 kèo chính, trận từ 23/12; một công tắc đưa về bộ cũ',_ca44_pham_vi),
        ('44','Mục 44(d) – chấp bàn: đủ 5 tiêu chí cao hơn giá; cầm đội được chấp phải từ +1; đội chấp không giới hạn mốc',_ca44_chap_ban),
        ('44','Mục 44(e) – bước cũ 8, 14(8), 14(8b), 20(d), 28, 30(c), 43 không hạ; 27, 14(1), 40(a), thiếu số liệu đội vẫn hạ',_ca44_buoc),
        ('44','Mục 44 – cổng tính lại tier, EV, cửa, giá từ hồ sơ; hồ sơ sửa tay bị chặn',_ca44_cong),
        ('44','Mục 44(h) – bộ cũ chấm song song nuôi sổ cầu dao; sổ RR nối đúng, không nhân đôi',_ca44_song_song),
        ('44','Mục 44(g) – hết hạn thử 31/01/2027 mà chưa ổn thì chặn lượt La Liga chờ Nam',_ca44_han),
        ('44','Mục 44 – lý do ở ô kết luận khớp EV và bước hạ, bản nhận định ngắn đủ số, cổng bắt câu sai',_ca44_chu),
        ('31','Mục 31 – mọi câu H2H bộ máy ghi đều được cổng nhận, kể cả thiếu tỷ số H1',_ca31_cau),
        ('44','Mục 44(a)(b) – sổ số liệu nền, thiếu trận mới nhất thì báo thiếu, ghép tên đội hình',_ca44_so)]

# ---- Ảnh giá sát giờ đá (Nam 22/12): chỉ để đo, không đè ảnh cũ, không lấy giá đang đá ----
def _ca_anh_gia():
    import datetime as dt
    from khuon import chup_gia
    from rules import do_luong as DL
    g=lambda tt,moc,g1,g2,loai: dict(tt=tt,moc=moc,gia1=g1,gia2=g2,loai_moc=loai)
    t=lambda nha,khach,start: dict(nha=nha,khach=khach,start=start,gia=[g('hc',-0.5,1.9,2.0,'chinh'),g('hc',-0.25,1.7,2.2,'phu')],
                                   keo_them=[g('tt_goc_khach',4.5,2.0,1.8,'chinh')])
    luc=dt.datetime(2026,12,26,14,50,tzinfo=dt.timezone.utc)
    tran=chup_gia.anh('PL','2026-12-26',luc,{1:t('Fulham','Brighton','2026-12-26T15:00:00Z'),
                                            2:t('Aston Villa','Leeds United','2026-12-26T12:30:00Z'),    # đang đá → bỏ
                                            3:t('Arsenal','Everton','2026-12-27T15:00:00Z')})            # ngày khác → bỏ
    A=lambda gio,ds: dict(giai='PL',luc_utc=f'2026-12-26T{gio}:00Z',tran=ds)
    cu=[dict(tran[0],gia={'hc':[[-0.5,1.5,2.6,True]]})]
    o=dict(tab='PL',mk='hc',kick='2026-12-26T15:00:00Z',lab='Fulham (Nhà) – Brighton & Hove Albion (Khách)')
    anh=[A('15:20',cu),A('14:50',tran),A('10:00',cu)]                  # ảnh sau giờ đá và ảnh cũ hơn không được dùng
    x=DL.clv_sat_gio(o,dict(side=1,line=-0.25,odds=2.3),anh)
    return (len(tran)==1 and tran[0]['gia']['tgk']==[[4.5,2.0,1.8,True]] and abs(x-(2.3*(1/2.2)/(1/1.7+1/2.2)-1))<1e-9
            and DL.clv_sat_gio(o,dict(side=1,line=-1.0,odds=2.3),anh) is None
            and DL.clv_sat_gio(o,dict(side=1,line=-0.25,odds=2.3),anh,10)==x                       # ảnh đúng 10 phút trước vẫn là giá đóng
            and DL.clv_sat_gio(o,dict(side=1,line=-0.25,odds=2.3),anh,9) is None                    # xa hơn thì không
            and [f'{v:%Y-%m-%dT%H:%M}' for v in chup_gia.luc_chup('2026-12-27','00:30')]==['2026-12-26T17:28','2026-12-26T17:29'])
CASES+=[('6','Ảnh giá sát giờ: bỏ trận đang đá và ngày khác, đo đúng ảnh cuối trước giờ đá, đúng mốc kể cả mốc phụ',_ca_anh_gia)]

def _ca_arcadia_thu_lai():
    """Một lần 401 của Pinnacle không được làm mất giá cả giải; lỗi kéo dài và nguồn khác thì không thử vô ích."""
    from khuon import pinnacle_web as P
    cu=P._mot_lan,P.time.sleep
    def goi(url,tra):
        L=iter(tra); dem=[0]
        def gia(u): dem[0]+=1; return next(L)
        P._mot_lan=gia; return P.get(url),dem[0]
    try:
        P.time.sleep=lambda s:None
        ok,loi=(200,b'[]'),(401,None)
        return (goi(P.B+'/x',[loi,ok])==(ok,2) and goi(P.B+'/x',[('timeout',None),(503,None),ok])==(ok,3)
                and goi(P.B+'/x',[loi]*3)==(loi,3) and goi(P.B+'/x',[(403,None)])==((403,None),1)
                and goi('https://api.the-odds-api.com/v4/sports/',[loi])==(loi,1))
    finally: P._mot_lan,P.time.sleep=cu
CASES+=[('6','Giá Pinnacle: lỗi 401/5xx/mạng nhất thời thì thử lại tối đa 3 lần, không mất giá cả giải',_ca_arcadia_thu_lai)]

# ---- Mục 45 (Nam 22/12): kèo rung giờ nghỉ, thay 34(h) từ trận 23/12 ----
def _keo45(mk,line,a,b,side=0,t='C'):
    return dict(mk=mk,line=line,side=side,odds=(a,b)[side],sides=[dict(side=0,odds=a),dict(side=1,odds=b)],t=t,tab='PL',
                lab='Nha (Nhà) – Khach (Khách)',kick='2026-12-26T15:00:00Z',identity=['x','1',mk,'10','20'])
def _tran45(t='C'):
    return {b['mk']:b for b in (_keo45('hc',0,1.95,1.95,t=t),_keo45('tot',2.5,1.95,1.95,1,t),_keo45('cor',10,1.95,1.95),
                                _keo45('chc',0,1.95,1.95),_keo45('card',4.5,1.95,1.95))}
def _ca45_ky_vong():
    """Giá cân hai bên → hai đội bằng nhau; bị dẫn thì nhiều góc hơn, đội dẫn ít đi; hơn người thì tăng; thiếu số thì bỏ phần chỉnh."""
    from rules import keo_rung as R
    tt=R.truoc_tran(_tran45()); h=dict(ban=[0,0],goc=[2,3],sut=[5,5],do=[0,0],the=1)
    a=R.hiep_2(tt,h); b=R.hiep_2(tt,dict(h,ban=[0,1])); c=R.hiep_2(tt,dict(h,do=[0,1])); d=R.hiep_2(tt,dict(h,goc=None,the=None,sut=None))
    return (abs(tt['g'][0]-tt['g'][1])<.01 and 2.4<sum(tt['g'])<2.8 and 9.5<sum(tt['c'])<10.8 and b['c'][0]>a['c'][0]*1.1 and b['c'][1]<a['c'][1]*.85
            and c['g'][0]>a['g'][0]*1.3 and c['g'][1]<a['g'][1]*.8 and d['c'] is None and d['k'] is None and R.phan_phoi('cor',d,dict(h,goc=None)) is None
            and R.hiep_2(R.truoc_tran({}),h) is None)
def _ca45_chon():
    """EV ≥ 5%, giá 1,80–2,60, máy không cao hơn giá quá 15 điểm, mỗi nhóm một kèo, giá tối thiểu còn lời; không phụ thuộc tier trước trận."""
    from rules import keo_rung as R
    h=dict(ban=[0,1],goc=[3,2],sut=[8,3],do=[0,0],the=1); h2=R.hiep_2(R.truoc_tran(_tran45()),h); ten=['Nha','Khach']
    def gia(mk,line,side,lech):      # giá sao cho máy cao hơn xác suất của giá đúng `lech`
        p=R.xac_suat(R.phan_phoi(mk,h2,h),line,2,side,mk in R.TINH_LAI)-lech
        o=[0,0]; o[side]=.975/p; o[1-side]=.975/(1-p); return [line,*o]
    tot,cor,chc=(R.phan_phoi(m,h2,h) for m in ('tot','cor','chc'))
    g={'hc':gia('hc',0,0,.10),'cor':gia('cor',9.5,0,.10),'chc':gia('chc',-.5,0,.12)}
    v=[x for x in R.cham(g,h2,h,ten) if x['vao']]
    xa=R.cham({'cor':gia('cor',9.5,0,.17)},h2,h,ten); it=R.cham({'cor':gia('cor',9.5,0,.03)},h2,h,ten)
    return (len(v)==2 and {R.NHOM[x['mk']] for x in v}=={'ban','goc'} and all(x['ev']>=.05 and 1.8<=x['san']<x['odds'] and abs(x['san']*x['p']-1.02)<1e-9 or x['san']==1.8 for x in v)
            and not any(x['vao'] for x in xa+it) and any('lệch giá' in (x['ly_do'] or '') for x in xa) and tot and cor and chc
            and all(1.8<=x['san']<x['tran']<=2.6 and (x['san_a'] is None or x['san']<=x['san_a']<x['tran']) for x in R.cho_gia(h2,h,ten)))
def _ca45_tier():
    """Tier kèo rung theo EV; giá ngoài khoảng/máy lệch giá quá 15 điểm → C; chỉ A/B được vào; tier có trong tin; giá chờ đúng tier khi thế ngược lại."""
    from khuon import rung as G; from rules import keo_rung as R
    T=R.tier; h=dict(ban=[0,1],goc=[3,2],sut=[8,3],trung=[3,2],do=[0,0],vang=[1,0],the=1); ten=['Nha','Khach']
    h2=R.hiep_2(R.truoc_tran(_tran45()),h); x=[k for o in (1.85,1.95,2.05,2.15,2.25,2.35,2.45) for k in R.cham({'hc':[0,o,1/(.975**-1*1.0256-1/o)]},h2,h,ten)]
    t=G.tinh(dict(tab='PL',nha='Nha',khach='Khach',kick='x',keo=_tran45()),h,{}); a=[k for k in t['cho_gia'] if k['san_a']]
    def lai(k,o):                    # chấm lại đúng cửa ở giá o, giá kia sao cho tổng xác suất bỏ biên = BIEN/o
        kia=1/((1/o)/(R.BIEN/o)-1/o); g=[k['line'],o,kia] if k['side']==0 else [k['line'],kia,o]
        return next(z for z in R.cham({k['mk']:g},h2,h,ten) if z['side']==k['side'])['t']
    v=dict(t,trang_thai='ĐỦ GIÁ',cho_gia=[],gia=dict(tot=1),keo=[dict(cua='Tài 2,5',odds=2.1,san=1.9,pm=.6,pf=.47,ev=.12,t='A',mk='tot',side=0,vao=True,ly_do=None)])
    return ([T(.10,2,.1),T(.05,2,.1),T(.02,2,.1),T(.019,2,.1),T(.3,1.79,.1),T(.3,2.61,.1),T(.3,2,.151)]==['A','B','C+','C','C','C','C']
            and all(z['t'] in 'AB' for z in x if z['vao']) and any(z['vao'] for z in x) and not any(z['t'] in ('A','B') and z['ly_do'] for z in x)
            and a and all(lai(k,k['san_a']+.01)=='A' and (k['san_a']-k['san']<.03 or lai(k,k['san']+.01)=='B') for k in a)
            and 'VÀO ĐƯỢC, TIER A: Tài 2,5' in '\n'.join(G.tin(v)) and 'tier A từ' in '\n'.join(G.tin(t)))
def _ca45_loai():
    """Phần tin vào máy theo loại kèo: cùng độ chênh thì chấp bàn ≥ góc > Tài/Xỉu > thẻ; Tài/Xỉu cao nhất B, thẻ cao nhất C+."""
    from rules import keo_rung as R
    def cao(mk):                     # tier cao nhất đạt được trong khoảng giá, chênh máy – giá tới LECH_MAX
        w=R.TIN_MAY[mk]; return min((R.tier((R.BIEN/o+w*.15)*o-1,o,.15) for o in (1.8,2,2.3,2.6)),key=['A','B','C+','C'].index)
    h=dict(ban=[0,1],goc=[3,2],sut=[8,3],do=[0,0],the=1); h2=R.hiep_2(R.truoc_tran(_tran45()),h)
    x=[k for k in R.cham({'tot':[2.5,2.1,1.8],'card':[4.5,1.95,1.95],'hc':[0,1.95,1.95],'cor':[9.5,1.95,1.95]},h2,h,['Nha','Khach'])]
    return ({m:cao(m) for m in R.TIN_MAY}=={'hc':'A','btts':'A','cor':'A','chc':'A','tgn':'A','tgk':'A','tot':'B','card':'C+'} and set(R.TIN_MAY)==set(R.NHOM)
            and len(x)==8 and all(abs(k['p']-(R.TIN_MAY[k['mk']]*k['pm']+(1-R.TIN_MAY[k['mk']])*k['pf']))<1e-9 for k in x))
def _ca45_cham():
    """Chấp live tính từ hiệp 2, Tài/Xỉu tính cả trận; kèo gốc cộng cả hiệp 1; RR sổ riêng, vốn theo tier."""
    from rules import keo_rung as R
    h=dict(ban=[0,2],goc=[5,1],the=2); ft=dict(ban=[1,2],goc=[7,5],the=6)
    k=lambda mk,line,side:R.ket_qua(dict(mk=mk,line=line,side=side),h,ft)
    h2=R.hiep_2(R.truoc_tran(_tran45()),dict(h,sut=[5,5],do=[0,0])); goc=_keo45('hc',0,1.9,1.9)
    so={'1':dict(keo=[dict(mk='hc',line=-.5,side=0,odds=2.0,vao=True,t='A',kq=1,pm=.6,pf=.5,p=.55),dict(mk='cor',line=9,side=0,odds=1.9,vao=False,t='C+',kq=-1,pm=.4,pf=.5,p=.45)])}
    bc='\n'.join(R.bao_cao([so]))
    return (k('hc',-.5,0)==1 and k('chc',-.5,0)==-1 and k('chc',-1.75,1)==1 and k('tot',2.75,0)==.5 and k('cor',12,1)==0 and k('tgn',6.5,0)==1
            and k('btts',.5,0)==1 and k('card',5.5,1)==-1 and R.ket_qua(dict(mk='cor',line=9,side=0),h,dict(ban=[1,2])) is None
            and [R.keo_goc(dict(mk=m,line=l,side=s,odds=1.9),h2,x)[0] for m,l,s,x in (('btts',.5,1,dict(h,ban=[1,1])),('btts',.5,0,dict(h,ban=[1,1])),('tot',1.5,1,h),('tot',1.5,0,h),('cor',5.5,1,h))]==['đã thua','đã ăn','đã thua','đã ăn','đã thua']
            and R.keo_goc(dict(mk='tot',line=2,side=1,odds=1.9),h2,h)[1] is not None and R.keo_goc(dict(mk='btts',line=.5,side=1,odds=1.9),h2,h)[1] is not None
            and R.keo_goc(goc,h2,h)[1]<.15 and '+1,5R trên vốn 1,5R' in bc and 'Tier A: 1 kèo' in bc and 'Tier C+ (không vào, chỉ theo dõi): 1 kèo, thắng 0 – thua 1, -0,5R' in bc and '1/50' in bc and abs(R.rr(.5,1.9)-.45)<1e-9)
def _ca45_nguon():
    """Chỉ đọc bảng LIVE đang mở, kỳ cả trận, mốc cân giá nhất; giá cũ hơn giờ nghỉ bị bỏ; nhận đúng trạng thái nghỉ."""
    from khuon import rung as G
    M=[dict(id=1,type='matchup',isLive=False,units='Regular'),dict(id=2,type='matchup',isLive=True,units='Regular'),dict(id=3,type='matchup',isLive=True,units='Corners'),
       dict(id=4,type='special',parentId=2,special=dict(description='Both Teams To Score?'),participants=[dict(id=41,name='Yes'),dict(id=42,name='No')])]
    b=G.bang_live(M); p=lambda a,x,y:[dict(designation=a[0],points=x[0],price=y[0]),dict(designation=a[1],points=x[1],price=y[1])]
    OU,HA=('over','under'),('home','away')
    K=[dict(matchupId=1,period=0,type='total',status='open',prices=p(OU,(9,9),(100,100))),
       dict(matchupId=2,period=0,type='total',status='open',prices=p(OU,(2.5,2.5),(150,-200))),
       dict(matchupId=2,period=0,type='total',status='open',isAlternate=True,prices=p(OU,(2.25,2.25),(-105,-110))),
       dict(matchupId=2,period=1,type='spread',status='open',prices=p(HA,(0,0),(100,-120))),
       dict(matchupId=3,period=0,type='spread',status='open',prices=p(HA,(-1,1),(-110,-110))),
       dict(matchupId=3,period=0,type='team_total',side='away',status='open',prices=p(OU,(4.5,4.5),(-110,-110))),
       dict(matchupId=3,period=0,type='total',status='closed',prices=p(OU,(9,9),(-110,-110))),
       dict(matchupId=4,period=0,type='moneyline',prices=[dict(participantId=42,price=-150),dict(participantId=41,price=120)])]
    g=G.doc_gia(K,b)
    cu=G._arcadia
    try:
        G._arcadia=lambda d:(K,100 if 'related' in d else 50)
        moi,luc=G.gia_live(dict(cha=1,lid=9,bang=b),60); khong=G.gia_live(dict(cha=1,lid=9,bang=b),101)
    finally: G._arcadia=cu
    def doc(ten,ky,trang='in'):
        st=lambda c:[dict(name=n,displayValue=v) for n,v in dict(wonCorners=c,totalShots='6',shotsOnTarget='2',yellowCards='1',redCards='0').items()]
        return dict(header=dict(competitions=[dict(status=dict(period=ky,displayClock="45'",type=dict(name=ten,state=trang,completed=False,description='')),
                    competitors=[dict(homeAway='home',score='1',team=dict(displayName='A')),dict(homeAway='away',score='0',team=dict(displayName='B'))])]),
                    boxscore=dict(teams=[dict(team=dict(displayName='B'),statistics=st('2')),dict(team=dict(displayName='A'),statistics=st('4'))]))
    s=G.so_lieu_espn(doc('STATUS_HALFTIME',1))
    return (set(g)=={'tot','chc','tgk','btts'} and g['tot'][0]==2.25 and g['btts']==[.5,2.2,1.667] and set(moi)==set(g) and luc==100 and khong==({},None)
            and s['tt']=='NGHỈ' and s['ban']==[1,0] and s['goc']==[4,2] and s['the']==2
            and G.so_lieu_espn(doc('STATUS_FIRST_HALF',1))['tt']=='H1' and G.so_lieu_espn(doc('STATUS_SECOND_HALF',2))['tt']=='H2')
def _ca45_tin():
    """Trận toàn tier C vẫn xét; không có giá mới thì không có 'VÀO ĐƯỢC'; kèo A/B trước trận được báo tình trạng."""
    from khuon import rung as G
    h=dict(ban=[0,1],goc=[3,2],sut=[8,3],trung=[3,2],do=[0,0],vang=[1,0],the=1)
    t=lambda tier:dict(tab='PL',nha='Nha',khach='Khach',kick='x',keo=_tran45(tier))
    c=G.tinh(t('C'),h,{'tot':[2.5,2.3,1.65]}); b=G.tinh(t('B'),h,{})
    tc,tb='\n'.join(G.tin(c)),'\n'.join(G.tin(b))
    return (c['trang_thai']=='ĐỦ GIÁ' and c['keo'] and not c['goc'] and b['trang_thai']=='CHỜ GIÁ' and not b['keo'] and len(b['goc'])==2
            and 'KHÔNG đề xuất vào' in tb and 'VÀO ĐƯỢC' not in tb and 'Kèo trước trận Nha 0' in tb and 'Nha 0–1 Khach' in tc)
def _ca45_ngung34h():
    """34(h) ngừng cho trận từ 23/12: engine không ghi, cổng chặn nếu còn ghi; trận trước đó như cũ."""
    from rules.noi_dung import loi_34h
    def x(kick):
        b=bet('tot',line=2.5,side=1,chot=True); b.update(t='B',steps=[],notes=[],kick=kick); b['s']['odds']=1.9
        engine.keo_chet_som([b]); return any(z[0]=='34h' for z in b['steps'])
    d=lambda ay,steps=():dict(mk='tot',chot=True,t='B',steps=list(steps),odl=[46379],asy=['x',1.9,'','','B','',ay])
    return (x('2026-12-22T16:59:00Z') and not x('2026-12-22T17:00:00Z') and not loi_34h(d('')) and loi_34h(d('⚡ KÈO CHẾT SỚM (mục 34h)'))
            and loi_34h(d('',[('34h','áp',None)])))
def _so45():
    """Sổ một ngày: một trận PL hai kèo A/B đã chấm, một trận CL một kèo B chưa chấm, kèm kèo C+ không vào."""
    k=lambda mk,cua,odds,t,ev,vao,kq=None:dict(mk=mk,line=0,side=0,cua=cua,odds=odds,t=t,ev=ev,p=(1+ev)/odds,pm=.6,pf=.5,san=1.85,vao=vao,r={'A':1.5,'B':1.0}.get(t,0.0),**({} if kq is None else dict(kq=kq)))
    h=dict(ban=[0,1],goc=[3,2],sut=[8,3],vang=[1,0],do=[0,0])
    return {'1':dict(tab='PL',nha='Nha',khach='Khach',kick='2026-12-26T15:00:00Z',h1=h,ft=dict(ban=[1,2]),thuc_te='H1 0–1 | FT 1–2',
                     keo=[k('tot','Tài 2,5 bàn (cả trận)',1.95,'B',.06,True,-1),k('hc','Nha 0 (tính từ hiệp 2)',2.0,'A',.11,True,1),k('cor','Tài 9 góc (cả trận)',1.9,'C+',.03,False,1)]),
            '2':dict(tab='CL',nha='X',khach='Y',kick='2026-12-26T20:00:00Z',h1=h,keo=[k('chc','X -1 góc (tính từ hiệp 2)',1.9,'B',.07,True)])}
def _ca45_khung():
    """Khung A5: khối KÈO RUNG ngay dưới 2 KÈO / HƯỚNG ƯU TIÊN, dòng kết quả, dòng nhóm; dòng RR cũ giữ nguyên chữ; chạy lại không đổi."""
    import re
    from khuon import hien_thi as H
    from khuon.giai import COT,GIAI
    from rules import khung_rung as K
    f=H.a5_chuan(H.MAU_A5); bo=re.sub(r'"(?:[^"]|"")*"','',f); cl=H.doi_cot(f,-3)
    cu=re.sub(r';ruR\("[^;]*;.*?\)(?=;(?:ruR|fT|ff)\()','',f)     # bỏ dòng kèo rung → các dòng nhóm cũ còn nguyên
    nhom=re.findall(r'(?:fT|ff|ruR)\("([^"]+)";',f)
    i=nhom.index(K.UT+', 20p trước trận'); j=nhom.index(K.TB+', 20p trước trận')
    thieu=f.replace('HSTACK("KÈO RUNG";','HSTACK("X";')
    hong=f.replace('=0;HSTACK("Chưa có kèo rung','=1;HSTACK("Chưa có kèo rung')   # khung lỗi ở ngày trống → cổng chặn, dựng lại thì hết
    mau=[{'properties':{'sheetId':9},'conditionalFormats':[{'booleanRule':{'condition':{'values':[{'userEnteredValue':'=REGEXMATCH(TO_TEXT($A5);"^(★ KÈO|KẾT QUẢ CÁC TRẬN|BẢNG RR THEO NHÓM)")'}]}}}]}]
    r=K.ke_hoach_mau_tieu_de(mau,{9}); mau[0]['conditionalFormats'][0]=r[0]['updateConditionalFormatRule']['rule']
    return (not K.loi_khung_rung(f) and K.them_khoi_rung(f,COT,GIAI['PL']['vung_rung'])==f and bo.count('(')==bo.count(')') and len(f)<30000
            and nhom[i+1]==K.UT+K.RUNG and nhom[j+1:j+3]==[K.UT+K.CONG,K.TB+K.CONG] and len(re.findall(r'(?:fT|ff)\("',cu))==len(re.findall(r'(?:fT|ff)\("',f))==18
            and '$AQ$2200:$AQ$2699=ngay' in f and '$AN$2200:$AN$2699=ngay' in cl and not K.loi_khung_rung(cl)
            and hong!=f and K.loi_khung_rung(hong) and K.them_khoi_rung(hong,COT,GIAI['PL']['vung_rung'])==f
            and K.loi_khung_rung(thieu) and K.loi_khung_rung(f.replace('Tier A (trừ thẻ) kèo rung','x'))
            and '|KÈO RUNG$)")' in str(r) and not K.ke_hoach_mau_tieu_de(mau,{9})
            and all(v[0]>2199 and v[1]<min(a for a,_ in cf['vung_phong_do']) for cf in GIAI.values() for v in [cf['vung_rung']]))
def _ca45_ghi():
    """Ghi Sheet: chỉ kèo A/B, Ưu tiên theo EV, đúng vùng; chạy lại dùng lại dòng cũ, kèo bị bỏ thì xóa trống, ngày/tab khác không đụng."""
    import datetime as _dt
    from tools import ghi_rung as W
    d=_dt.date(2026,12,26); so=_so45(); s=46382
    a=W.ke_hoach(d,so,'PL',{2200:[s-1,'Nha (Nhà) – Khach (Khách)']})
    co={r:[x['ngay'],x['tran']] for r,x in a.items()}; co[2200]=[s-1,'Nha (Nhà) – Khach (Khách)']
    b=W.ke_hoach(d,so,'PL',co); so['1']['keo'][0]['vao']=False; c=W.ke_hoach(d,so,'PL',co); x,cl=a[2201],W.ke_hoach(d,_so45(),'CL',{})[2200]
    return (list(a)==[2201,2202] and a==b and c[2202] is None and c[2201]==x and x['tier']=='A' and x['ket_luan'].startswith('Ưu tiên 1 • KÈO RUNG')
            and x['ket_qua']=='Thắng' and x['ngay']==s and abs(x['gio']-22/24)<1e-6 and x['mau_keo'].startswith('H1 0–1 • góc 3–2') and a[2202]['ket_qua']=='Thua'
            and cl['ket_qua']=='' and cl['thuc_te']=='' and 'danh_sach' not in W.O)
def _ca45_rr():
    """RR ngày/tuần: dòng kèo rung riêng, dòng cộng = trước trận bản chốt + kèo rung (trừ thẻ); kèo C+ không tính; chưa chấm thì chờ."""
    import json,tempfile
    from pathlib import Path
    from khuon import rung as G
    from khuon.ket_qua import grp
    from rules import khung_rung as K
    so=_so45(); r=K.keo_vao(so); pl=K.keo_vao(so,['PL'])
    truoc=[dict(mk='hc',pri=1,t='B',tab='PL',row=1,res='Thắng',rr=.9,von=1,odds=1.9,ev=.06,pe=.55),dict(mk='tot',pri=None,t='C',tab='PL',row=2,res='Thua',rr=-.25,von=.25,odds=1.9,ev=0,pe=.5),
           dict(mk='card',pri=1,t='B',tab='PL',row=3,res='Thua',rr=-1,von=1,odds=1.9,ev=.06,pe=.55)]
    g={k:grp(v) for k,v in K.nhom_rung(pl,truoc).items()}
    with tempfile.TemporaryDirectory() as t:
        (Path(t)/'rung').mkdir(); (Path(t)/'rung/2026-12-26.json').write_text(json.dumps({'1':so['1']})); (Path(t)/'ket_qua_26-12.json').write_text(json.dumps(dict(ngay='2026-12-26',keo=truoc)))
        tuan='\n'.join(G.rr_ky('2026-12-21','2026-12-27',t)); rong='\n'.join(G.rr_ky('2026-12-28','2027-01-03',t))
    gan=lambda x,y:abs(x-y)<1e-9
    return (len(r)==3 and [o['pri'] for o in pl]==[1,2] and pl[0]['t']=='A' and r[2]['rr'] is None and r[2]['res']=='Chờ số liệu' and not K.nhom_rung([],truoc)
            and gan(g['Ưu tiên kèo rung']['rr'],.5) and gan(g['Tier A kèo rung']['rr'],1.5) and gan(g['Tier B kèo rung']['rr'],-1)
            and gan(g['Ưu tiên, 20p trước trận + kèo rung']['rr'],1.4) and gan(g['Toàn bộ (trừ thẻ), 20p trước trận + kèo rung']['rr'],1.15)
            and gan(g['Toàn bộ (trừ thẻ), 20p trước trận + kèo rung']['von'],3.75) and '+1.15R trên vốn 3.75R' in tuan and 'không có kèo rung' in rong)
CASES+=[('45','Mục 45(b)(c) – kỳ vọng hiệp 2 từ giá trước trận và hiệp 1; thiếu số thì không tự điền',_ca45_ky_vong),
        ('45','Mục 45(e)(f) – EV ≥ 5%, giá 1,80–2,60, lệch ≤ 15 điểm, mỗi nhóm một kèo, giá tối thiểu; khoảng giá khi chờ giá',_ca45_chon),
        ('45','Mục 45(e)(f)(h) – mỗi kèo rung có tier A/B/C+/C theo EV, chỉ A/B được vào, tier hiện trong tin',_ca45_tier),
        ('45','Mục 45(e) – phần tin vào máy theo loại kèo, Tài/Xỉu bàn cao nhất B, thẻ cao nhất C+',_ca45_loai),
        ('45','Mục 45(d)(i) – chấp live tính từ hiệp 2, Tài/Xỉu cả trận, sổ vốn theo tier',_ca45_cham),
        ('45','Mục 45(j) – khung A5: khối KÈO RUNG, dòng kết quả, dòng nhóm kèo rung và hai dòng cộng; dòng cũ giữ nguyên',_ca45_khung),
        ('45','Mục 45(j) – ghi Sheet: chỉ tier A/B, đúng vùng, chạy lại không nhân đôi',_ca45_ghi),
        ('45','Mục 45(j) – RR ngày và RR tuần có dòng kèo rung và dòng cộng',_ca45_rr),
        ('45','Mục 45(b)(d) – chỉ bảng live đang mở, giá chụp sau hết hiệp 1, nhận đúng giờ nghỉ',_ca45_nguon),
        ('45','Mục 45(a)(f)(g) – trận toàn tier C vẫn xét, không giá mới thì không đề xuất, báo tình trạng kèo trước trận',_ca45_tin),
        ('45','Mục 45(g) – ngừng 34(h) từ trận 23/12, cổng chặn nếu còn ghi',_ca45_ngung34h)]



# ---- Mục 46 (Nam 23/12/2026, "/#"): R đề xuất = vốn tính RR, trận từ 24/12 ----
def _b46(**k):
    b=dict(tab='PL',row=600,mid=1,mk='hc',side=0,line=-0.5,odds=1.9,ev=.08,t='B',steps=[],notes=[],kick='2026-12-26T15:00:00Z',lab='A (Nhà) – B (Khách)',time='22:00',chot=True)
    b.update(k)
    return b
def _ca46_tinh():
    """Công thức, hệ số tier, chấp góc, trần C+ 0,8 / C 0,5, A/B không trần, các trường hợp 0R; trận trước 24/12 không có R."""
    from rules import r_de_xuat as R
    r=lambda **k:R.cua_dong(_b46(**k))['r']
    pb=[('30(c)','cờ phản bác: x','C+')]
    ok=(r()==1.3 and r(t='A',ev=.12,odds=1.8)==2.3 and r(t='A',ev=.4,odds=1.7)==8.6 and r(mk='chc')==.7 and r(mk='chc',steps=pb)==.3
        and r(t='C+',ev=.04)==.3 and r(t='C+',ev=.2)==.8 and r(t='C',ev=.05)==.2 and r(t='C',ev=.3)==.5)
    ok&=all(r(**k)==0 for k in (dict(ev=.019),dict(ev=-.1,t='C'),dict(odds=None),dict(t='C',mk='card'),dict(t='C',abn='lệch'),dict(t='C',tier_truoc_nguon='B'),
        *(dict(t='C',steps=[(m,'x','C')]) for m in R.VE_C)))
    ok&=r(t='C',steps=[('27','đội hình','C')])>0 and r(t='C+',steps=[('28','x','C+')])>0
    a,b=_b46(steps=[]),_b46(kick='2026-12-23T16:59:00Z'); R.gan([a,b])
    return ok and R.r_cua(a)==1.3 and 'rdx' not in b and '15 × EV 8% ÷ 0,9' in a['rdx']['ly']
def _ca46_rr():
    """Vốn RR = R đã khóa trong hồ sơ (kể cả 0R), cả trước trận lẫn bản chốt; trước 24/12 giữ cách cũ; mục 35 và ĐX1 theo R."""
    import datetime as dt
    from khuon.ket_qua import ket_qua_keo
    from rules import doi_chot as DC,doi_tier as DT,r_de_xuat as R
    kq={'ft':(1,0),'ht':None,'stats':{},'source':{}}; d=dt.date(2026,12,26)
    a=_b46(rdx=dict(r=1.3),r37=dict(r=2.0),truoc_chot=dict(t='C+',side=0,line=-0.5,odds=2.0,r=.6)); gan=lambda x,y:abs(x-y)<1e-9
    x,y=ket_qua_keo(a,kq,d),ket_qua_keo(DC.keo_truoc_chot(a),kq,d)
    ok=gan(x['rr'],1.17) and x['von']==1.3 and gan(y['rr'],.6) and ket_qua_keo(dict(a,rdx=dict(r=0.0)),kq,d)['von']==0 and ket_qua_keo(a,kq,dt.date(2026,12,23))['von']==2.0
    k=dict(ngay='2026-12-26',tab='PL',row=600,lab='A – B',mk='hc',odds=2.0,t_dx1='C+',r_dx1=.8,truoc=dict(t='B',side=0,line=0,r=1.0),chot=dict(t='C',side=0,line=0,r=.2))
    z=DT.gan_ket_qua([k],[dict(tab='PL',row=600,res='Thắng')])[0]
    ok&=gan(z['rr'],.2) and gan(z['rr_doi'],-.8) and gan(z['rr_dx1'],-.2) and DT.anh(a)['r']==1.3 and 'r' not in DT.anh(dict(a,rdx=None))
    return ok and [str(u) for w in R.tach_ky('2026-12-21','2026-12-27') for u in w]==['2026-12-21','2026-12-23','2026-12-24','2026-12-27'] and len(R.tach_ky('2026-12-28','2027-01-03'))==1
def _ca46_hien_thi():
    """Ô AX = R đề xuất, chữ kết luận khớp; ảnh trước chốt có R; tin báo tier A/B, bảng nhỏ C+/C trên 0R; cổng bắt R sai, quá trần, lệch ô."""
    from khuon import gon
    from khuon.giai import COT
    from rules import doi_chot as DC,r_de_xuat as R
    a=_b46(); R.gan([a]); s=dict(a,s={'odds':1.9,'ev':.08}); c=_b46(t='C+',ev=.04); c0=_b46(t='C',ev=.01); R.gan([c,c0])
    ok=gon.ax(s)==1.3 and gon.ax(dict(s,s={'odds':None}))=='Chờ giá' and R.chu_ay(a)=='R đề xuất 1,3R' and R.chu_ay(c)=='C+ • 0,3R' and R.chu_ay(c0)=='C • không vào'
    ok&='1,3R' in R.tin(a,'A -0,5') and R.tin(c,'x') is None and R.tin(c0,'x') is None
    bg=R.bang_nho([c0,a,c],lambda b:'A -0,5'); ok&=len(bg)==6 and bg[3].endswith('| A -0,5 @1,9 • 0,3R | Không có |') and bg[5]=='Tổng R: C+ 0,3R • C 0R' and R.bang_nho([a,c0],str)==[]
    L=R.loi_ay
    ok&=L('Ưu tiên 1 • R đề xuất 1,3R • x','B',1.3) is None and L('C+ • 0,3R • x','C+','0,3') is None and L('x • C • không vào','C',0) is None and L('x • C • 0,2R','C',.2) is None and L('x • C • không vào','C','Chờ giá') is None
    ok&=all((L('R đề xuất 1,2R','B',1.3),L('x','C+',.3),L('C+ • 0,3R','C',.3),L('C • không vào','C',.3),L('C • không vào','B',0)))
    g=lambda t,r:{'AW9':t,'AS9':'A','AT9':1.9,'AX9':r,'AY9':'x'}; o=lambda x,y:DC.o_truoc_chot(DC.trang_thai_o(x,COT,9),DC.trang_thai_o(y,COT,9))
    ok&=o(g('C',.2),g('B',1.3))=='C|A|1,9|||0,2' and o(g('B',.8),g('B',1.3))=='B|A|1,9|||0,8' and o(g('B',.8),g('B','0,8'))=='' and o(g('C','Giá lúc 1'),g('B','Giá lúc 2'))=='C|A|1,9||'
    ok&=o(g('C',0),g('B',1))=='C|A|1,9|||0' and DC.doc_anh('C|A|1,9|||0,2')['r']=='0,2'
    p=lambda v:{'PL':{'600':{'asy':['A',1.9,'','','B',v,'']}}}
    sai=_b46(rdx=dict(r=1.4)); qua=_b46(t='C',ev=.3,rdx=dict(r=.9))
    return ok and R.loi_ho_so([a],p(1.3))==[] and all(R.loi_ho_so(*z) for z in (([a],p(1.2)),([sai],),([qua],),([_b46()],))) and R.loi_ho_so([_b46(kick='2026-12-23T12:00:00Z')])==[]
def _ca46_khung():
    """Khung A5: tiêu đề, giá trị, vốn RR theo ô R cho ngày từ 24/12; công thức ngày cũ còn nguyên bên trong; chạy lại không đổi; khung cũ bị chặn."""
    from khuon import hien_thi as H
    from khuon.giai import COT,GIAI
    R=H.RDX; giu=R.them_khung; R.them_khung=lambda f,*_:f
    try: cu=H.a5_chuan(H.MAU_A5)
    finally: R.them_khung=giu
    f=H.a5_chuan(H.MAU_A5); v=GIAI['PL']['vung_rung']
    import re
    chu=re.sub(r'"(?:[^"]|"")*"','',f)
    ok=R.loi_khung(f)==[] and len(R.loi_khung(cu))==5 and R.them_khung(cu,COT,2199,v)==f==R.them_khung(f,COT,2199,v) and chu.count('(')==chu.count(')')
    i=cu.index(';vn;')+4; ok&=cu[i:cu.index(';plgoc;',i)] in f and f.count(f'>={R.SERIAL};')==8
    ok&='IF(ngay>=46380;"R đề xuất";"Giá lúc")' in f and H.dieu_kien(1)[:-1]+'46380;"'+R.NHAN_TIER in H.khung_chuan('PL',{},H.MAU_A5)['A3']
    return bool(ok)
def _ca46_rung():
    """Kèo rung: A/B có R theo cùng cách tính, C+/C 0R; tin báo và sổ RR dùng R; sổ trước 24/12 theo tier."""
    from khuon import rung as G
    from rules import khung_rung as K,keo_rung as KR
    so=_so45()
    for t in so.values(): t['keo'][0]['r']=.7
    v=[o['von'] for o in K.keo_vao(so)]
    for t in so.values(): t['kick']='2026-12-23T15:00:00Z'
    x=KR.cham({'tot':[2.5,2.05,1.85],'cor':[9,2.0,1.9]},KR.hiep_2(dict(g=[1.5,1.2],c=[5.5,4.5],k=4),dict(ban=[0,1],goc=[3,2],sut=[8,3],vang=[1,0],do=[0,0])),dict(ban=[0,1],goc=[3,2],sut=[8,3],vang=[1,0],do=[0,0]),['N','K'])
    return v==[1.5,.7,.7] and [o['von'] for o in K.keo_vao(so)]==[1.5,1,1] and x and all((z['r']>0)==(z['t'] in('A','B')) for z in x) and G._r_dx(dict(r=1.2))==', R đề xuất 1,2R' and G._r_dx({})==''
CASES+=[('46','Mục 46 – R đề xuất: công thức, trần C+ 0,8R và C 0,5R, A/B không trần, các trường hợp 0R, chỉ trận từ 24/12',_ca46_tinh),
        ('46','Mục 46 – vốn RR = R đã khóa trong hồ sơ (0R → 0); trước 24/12 giữ cách cũ; mục 35, ĐX1 theo R; kỳ có hai bản thì tách',_ca46_rr),
        ('46','Mục 46 – ô R đề xuất, chữ kết luận, ảnh trước chốt, tin báo tier B trở lên, bảng nhỏ C+/C có R; cổng C46.1, C46.2, C09.7',_ca46_hien_thi),
        ('46','C46.3 – khung A5 cột R đề xuất và vốn RR theo ô này từ 24/12; ngày cũ giữ nguyên',_ca46_khung),
        ('46','Mục 46 – kèo rung dùng cùng cách tính R, chỉ tier A/B',_ca46_rung)]


# ---------- 9 TAB KÈO (Nam 22/12, 24/12): Serie A, Liga Portugal, Eredivisie dùng nguyên bộ chung ----------
def _ca0_doi_rong():
    """FotMob lỗi khi lấy trang đội → đội rỗng, lượt vẫn chạy (lỗi gặp khi thử Liga Portugal 22/12/2026)."""
    from khuon import nap
    return nap.giai_quoc_noi({'fixtures':{'allFixtures':{'fixtures':[]}}})=={}

def _ca0_du_tab():
    """Mục 0(e)(g)(i): danh sách tab A1 = danh sách giải của bộ máy; giải mới đủ mọi nguồn, không quy tắc riêng."""
    from khuon.giai import GIAI, VDQG
    from khuon import anti_may, espn, pinnacle_web, nap_espn, nguon_web
    from rules import la_liga_44 as L44, cau_dao, a1_sync
    ok={cf['sheet']:cf['tab'] for cf in GIAI.values()}==a1_sync.TABS and len(a1_sync.TABS)==9
    ok&=all(cf['tab'] in a1_sync.text() for cf in GIAI.values())
    ok&=all(set(b)==set(GIAI) for b in (anti_may.LID,pinnacle_web.LID,espn.SLUG)) and anti_may.LID==pinnacle_web.LID
    for ma in ('SA','PT','NL'):
        cf,chuan=GIAI[ma],GIAI['BL']
        ok&=cf['tt']==tuple(m for m in chuan['tt'] if m!='card' or ma!='NL')   # Eredivisie bỏ thẻ (29(g))
        ok&=all(cf[k]==chuan[k] for k in ('cot','vung_chinh','vung_chc','vung_phong_do','vung_trong_tai','elo','hien_thi'))
        ok&=VDQG[cf['fotmob']]==cf['mau'] and nap_espn.GIAI_ESPN[cf['mau']]==espn.SLUG[ma] and ma in nguon_web.SM_LEAGUES
        ok&=ma not in L44.GIAI and ma not in cau_dao.GIAI
        bl,moi=(G(bet(league=m,tab=m)) for m in ('BL',ma))
        ok&=bl['t']==moi['t'] and bl.get('steps')==moi.get('steps') and bl.get('notes')==moi.get('notes')
    return ok


def _ca0_khung_tab_moi():
    """Mục 17: khung hiển thị dựng trên tab trống cho SA/PT/NL giống hệt Bundesliga (khác mốc ngày; NL ghi 10 thị trường)."""
    from khuon import hien_thi as H
    from khuon.giai import GIAI
    ra={ma:H.ke_hoach_khung(ma,{},H.MAU_A5) for ma in ('BL','SA','PT','NL')}
    chuan=lambda ma:{c:v.replace(str(GIAI['BL']['hien_thi_moc']),str(GIAI[ma]['hien_thi_moc'])) for c,v in ra['BL'].items()}
    nl={c:v.replace('11 thị trường/trận','10 thị trường/trận') for c,v in chuan('NL').items()}
    return (ra['SA']==chuan('SA')==ra['PT'] and ra['NL']==nl!=chuan('NL') and not H.loi_khung('NL',ra['NL'],[46380,46396])
            and not H.loi_khung('SA',ra['SA'],[46379,46400]) and not H.loi_khung('PT',ra['PT'],[46379]))


def _ca6_ten_giai_moi():
    """Tên đội Pinnacle/ESPN/Sports Mole khớp FotMob; đủ ClubElo cho các đội có cách viết khác."""
    from khuon.dinh_danh import doi_key
    from khuon.nap import elo_club
    cap=[('AS Roma','Roma'),('Atalanta BC','Atalanta'),('Internazionale','Inter'),('AC Milan','Milan'),('Casa Pia','Casa Pia AC'),
         ('Academico de Viseu','Académico Viseu'),('Nacional da Madeira','Nacional'),('C.D. Nacional','Nacional'),('Sporting Lisbon','Sporting CP'),
         ('Estrela','Estrela da Amadora'),('Vitoria Guimaraes','Vitória de Guimarães'),('FC Famalicao','Famalicão'),('FC Porto','Porto'),
         ('PSV','PSV Eindhoven'),('Heerenveen','SC Heerenveen'),('Cambuur Leeuwarden','Cambuur'),('SC Cambuur','Cambuur'),('Groningen','FC Groningen'),
         ('Ajax Amsterdam','Ajax'),('Feyenoord Rotterdam','Feyenoord'),('AZ','AZ Alkmaar'),('Utrecht','FC Utrecht')]
    return all(doi_key(a)==doi_key(b) for a,b in cap) and all(elo_club(b) for _,b in cap)


def _ca29_bo_the():
    """Mục 29(g): J1 và Eredivisie không có kèo thẻ (C ngay), mẫu 15 trận chỉ xét góc; giải khác vẫn chấm thẻ."""
    from khuon.giai import BO_THE
    from rules.engine import so_mau_15
    H=[dict(_q(2,0,True),cards=None) for _ in range(10)]
    c={m:G(card(league=m)) for m in ('NL','J1','BL')}
    return (set(BO_THE)=={'NL','J1'} and all(c[m]['t']=='C' and any(s[0]=='29(g)' for s in c[m]['steps']) for m in BO_THE)
            and not any(s[0]=='29(g)' for s in c['BL']['steps']) and so_mau_15('NL',H,H)==(10,10) and so_mau_15('BL',H,H)==(0,0))


CASES+=[('0','Mục 0(e)(g)(i) – 9 tab: A1, bộ máy và mọi nguồn cùng một danh sách; Serie A, Liga Portugal, Eredivisie chấm y hệt giải khác',_ca0_du_tab),
        ('29(g)','Mục 29(g) – Eredivisie bỏ kèo thẻ như J1; giải khác vẫn chấm',_ca29_bo_the),
        ('17','Mục 17 – khung hiển thị Serie A, Liga Portugal, Eredivisie dựng trên tab trống giống hệt Bundesliga',_ca0_khung_tab_moi),
        ('6','Mục 6, 25 – tên đội Serie A, Liga Portugal, Eredivisie khớp giữa các nguồn và có ClubElo',_ca6_ten_giai_moi),
        ('0','FotMob lỗi khi lấy trang đội → coi như thiếu nguồn, lượt không sập (22/12)',_ca0_doi_rong)]


# ---- việc chạy đều của Anti (Nam 23/12): kiểm chéo, số liệu, soi ngược – không đổi tier ----
def _ca33_viec_giao_chat():
    """Máy đếm câu tìm thật (trùng câu chỉ tính một), thiếu/sai → trả lại cùng hội thoại, tối đa VONG vòng; đủ → dừng."""
    import json as _js
    from khuon import anti_viec as V
    def ev(q): return _js.dumps(dict(event='step_update',conversation_id='c1',step_update=dict(
        tool_name='search_web',state='DONE',tool_info=dict(parameters=dict(query=q)))))
    goi_lai=[]
    def lam(so_cau,ghi):
        def goi(prompt,ma,cho):
            goi_lai.append((ma,prompt)); i=len(goi_lai)
            if ghi: (cho/'ra.json').write_text(_js.dumps({'x':i}),encoding='utf-8')
            return [ev(f'cau {i} {j}') for j in range(so_cau)]+[ev(f'CAU  {i} 0'),'rác']
        return goi
    d,n,loi,v=V.giao('đề','{}',6,lambda x:[],lam(3,True)); ok=(n,loi,v)==(6,[],2) and d=={'x':2}
    ok=ok and goi_lai[0][0] is None and goi_lai[1][0]=='c1' and 'BỊ TRẢ LẠI' in goi_lai[1][1] and '3/6' in goi_lai[1][1]
    goi_lai.clear(); d,n,loi,v=V.giao('đề','{}',1,lambda x:[],lam(2,False))
    return ok and d is None and loi and v==V.VONG

def _ca33_viec_so_sanh():
    """Kiểm chéo: lệch thì bắt kiểm lại mà KHÔNG lộ số máy; điểm thẻ theo mục 12; soi ngược bắt chọn đúng một kèo."""
    from khuon import anti_viec as V
    the=[dict(ten='a',doi='khach',phut=42,loai='vang'),dict(ten='a',doi='khach',phut=55,loai='vang_thu_hai'),
         dict(ten='HLV',doi='nha',phut=60,loai='do_truc_tiep',tren_san=False)]
    t=dict(so=1,ht=[0,2],ft=[0,2],goc_h1=[4,0],goc_ft=None,the=the,nguon=[dict(muc=m,trich='câu trích dài đủ') for m in ('ht','ft','the')])
    may={'9':dict(ht=[0,2],ft=[0,2],goc_h1=[7,0],goc_ft=[8,0],the=[0,3])}
    m=dict(fid='9',nha='A',khach='B')
    loi=V.kiem_cheo({'tran':[t]},[m],may); ss=V.so_sanh(t,may['9'])
    ok=ss==dict(ht='khớp',ft='khớp',goc_h1='LỆCH',goc_ft='Anti thiếu',the='khớp') and len(loi)==2 and '7' not in ''.join(loi)
    bc=[dict(noi_dung='x',trich='câu trích dài đủ',ngay='21/12')]*4
    k=dict(so=1,bang_chung=bc,trai_chieu=[1],kha_nang_thua=dict(K1=60,K2=40),nguy_nhat='K1',vi_sao_chon='vì')
    ds=[dict(m,ab=[dict(ma='K1'),dict(ma='K2')])]
    return ok and not V.kiem_soi({'tran':[k]},ds) and V.kiem_soi({'tran':[dict(k,kha_nang_thua=dict(K1=60,K2=60))]},ds) \
        and V.kiem_soi({'tran':[dict(k,nguy_nhat='K1, K2')]},ds)

def _ca33_viec_trong_tai():
    """FotMob viết một trọng tài bằng hai tên → gộp; tên viết đầy đủ trên web khớp đúng người."""
    from khuon import anti_viec as V
    ds=V.gop_ten([dict(ten=['Miguel Nogueira'],tran=9,vang=41,do=2),dict(ten=['Miguel Bertolo Nogueira'],tran=2,vang=8,do=1),
                  dict(ten=['Miguel Fonseca'],tran=3,vang=15,do=2)])
    return [(a['tran'],a['vang'],a['do']) for a in ds]==[(11,49,3),(3,15,2)] and V.tim_ten('Miguel Bértolo Nogueira',ds) is ds[0]


def _ca33_viec_du_giai():
    """Không ghi --giai → chạy đủ 9 giải, một giải hỏng không chặn giải sau; trận FotMob thiếu trọng tài chỉ nới đúng số trận đó."""
    import contextlib, io
    from unittest import mock
    from khuon import anti_viec as V
    goi=[]
    def gia(g,tu,den):
        goi.append(g)
        if g=='LL': raise V.LoiAnti('thử')
    with mock.patch.object(V,'so_lieu',gia), contextlib.redirect_stdout(io.StringIO()):
        rc=V.main(['so_lieu','--tu','2027-01-02','--den','2027-01-05'])
    a=dict(tran=5,vang=20,do=1); x=dict(tran=6,vang=24,do=1)
    return (goi==list(V.GIAI) and len(goi)==9 and rc==1 and V.khop_tt(a,dict(a)) and not V.khop_tt(a,x)
            and V.khop_tt(a,x,1) and not V.khop_tt(a,dict(x,vang=19),1) and not V.khop_tt(a,dict(a,vang=21),9) and not V.khop_tt(a,None))


def _ca33_viec_cach_dem():
    """Trọng tài (Nam 23/12 15:00 "tìm cho kỹ mà đối chiếu"): các trang đếm thẻ khác nhau (2 vàng, dự bị, HLV) → khớp khi trùng đúng
    một cách đếm; còn lệch thì chỉ ra đúng trận."""
    from khuon import anti_viec as V
    the=[('Yellow',None),('YellowRed',None),('Yellow','coach'),('Yellow','not_on_pitch')]
    md=dict(content=dict(matchFacts=dict(events=dict(events=[dict(type='Card',card=c,cardDescription=dict(localizedKey=k) if k else None) for c,k in the])),
                         stats=dict(Periods=dict(All=dict(stats=[dict(stats=[dict(key='yellow_cards',stats=[1,0]),dict(key='red_cards',stats=[1,0])])])))))
    cach=V.the_tung_cach(md)
    a=dict(tran=1,vang=2,do=1,cach=[list(c) for c in cach],ds=[['2026-09-17','Málaga – Villarreal',2,1]])
    x=dict(tran=1,vang=2,do=1)
    tt=lambda v:dict(x,tung_tran=[dict(ngay='2026-09-17',tran='Málaga vs Villarreal',vang=v,do=1)])
    return (cach==((2,1),(1,1),(1,1),(3,1),(3,1)) and V.khop_tt(a,x) and V.khop_tt(a,dict(x,vang=1)) and V.khop_tt(a,dict(x,vang=3))
            and not V.khop_tt(a,dict(x,do=0)) and not V.khop_tt(a,dict(x,vang=4)) and V.soi_tung_tran(a,tt(2))==[]
            and 'máy 2 vàng 1 đỏ, Anti 4 vàng' in V.soi_tung_tran(a,tt(4))[0] and 'Anti không có' in V.soi_tung_tran(a,x)[0])


CASES+=[('33','Anti việc chạy đều – máy đếm câu tìm thật, thiếu thì trả lại trong cùng hội thoại',_ca33_viec_giao_chat),
        ('33','Anti việc chạy đều – kiểm chéo không lộ số máy, soi ngược chọn một kèo nguy nhất',_ca33_viec_so_sanh),
        ('33','Anti việc chạy đều – gộp trọng tài FotMob viết hai tên',_ca33_viec_trong_tai),
        ('33','Anti việc chạy đều – số liệu trọng tài, Elo đủ 9 giải',_ca33_viec_du_giai),
        ('33','Anti việc chạy đều – trọng tài: đúng một cách đếm thẻ, lệch thì chỉ ra trận',_ca33_viec_cach_dem)]



def _ca_co_odds():
    """Cờ odds lạ (Nam 23/12): đúng chỗ, đúng giải, từ 26/12 giờ VN; chỉ thêm trường co_odds, không đổi tier hay R."""
    import copy, json, tempfile
    from pathlib import Path
    from rules import co_odds as C
    def tran(tab,hc,mk,side,line,t='B',kick='2026-12-26T15:00:00.000Z',odds=1.9,**kw):
        chung=dict(tab=tab,mid=tab+'1',row=600,time='22:00',lab='X (Nhà) – Y (Khách)',kick=kick,rdx=dict(r=1.0))
        ds=[dict(chung,mk='hc',side=0,line=hc,odds=1.9,t='C')]
        if mk=='hc': ds=[]
        return ds+[dict(chung,mk=mk,side=side,line=line,odds=odds,t=t,**kw)]
    def co(*a,**kw):
        ds=tran(*a,**kw); goc=copy.deepcopy(ds); C.gan(ds); ra=ds[-1].pop('co_odds',[]); [o.pop('co_odds',None) for o in ds]
        return ra if ds==goc else 'ĐỔI TRƯỜNG KHÁC'
    ok=co('PL',-1.0,'chc',1,-2.5)==['chap_goc_doi_yeu'] and co('PL',1.0,'chc',0,2.5)==[] and co('PL',-1.0,'chc',0,-2.5)==[]
    ok&=co('BL',-1.0,'chc',1,-2.5)==[] and co('J1',-1.0,'chc',1,-2.5)==[]
    ok&=co('PL',-1.25,'cor',1,10)==['xiu_goc_lech_suc'] and co('PL',-1.0,'cor',1,10)==[] and co('LL',-1.5,'cor',1,10)==[]
    ok&=co('CL',0.5,'card',1,4.5)==['xiu_the_can_suc'] and co('CL',0.75,'card',1,4.5)==[] and co('CL',None,'card',1,4.5)==[]
    ok&=co('LL',None,'hc',1,-0.5)==['ll_doi_yeu'] and co('LL',None,'hc',0,-0.5)==[] and co('LL',None,'hc',0,0)==[] and co('PL',None,'hc',1,-0.5)==[]
    ok&=co('BL',-0.5,'tot',1,3.0)==['bl_xiu'] and co('BL',-0.5,'tot',0,3.0)==[] and co('PL',-0.5,'tot',1,3.0)==[]
    # ngày tính theo giờ VN: 25/12 17:30 UTC = 26/12 00:30
    ok&=co('PL',-1.0,'chc',1,-2.5,kick='2026-12-25T16:30:00.000Z')==[] and co('PL',-1.0,'chc',1,-2.5,kick='2026-12-25T17:30:00.000Z')!=[]
    ok&=co('PL',-1.0,'chc',1,-2.5,odds=None)==[]
    b=C.gan(tran('PL',-1.0,'chc',1,-2.5))[-1]; c=C.gan(tran('PL',-1.0,'chc',1,-2.5,t='C+'))[-1]
    ok&='ĐANG THỬ' in C.tin(b,'Y +2,5 góc') and C.tin(c,'') is None
    with tempfile.TemporaryDirectory() as td:
        keo=[dict(o,res=r) for o,r in zip(tran('PL',-1.0,'chc',1,-2.5),('Thắng','Thua'))]
        (Path(td)/'ket_qua_26-12.json').write_text(json.dumps(dict(ngay='2026-12-26',keo=keo)),encoding='utf-8')
        (Path(td)/'ket_qua_25-12.json').write_text(json.dumps(dict(ngay='2026-12-25',keo=keo)),encoding='utf-8')
        bc=C.bao_cao(thu_muc=td)
    return ok and '| Có cờ | 1 | 0–1, -1,00R | 0–1, -1,00R |' in bc and '| Không cờ | 1 | 1–0, +0,90R | chưa có kèo |' in bc
CASES+=[('0','Cờ odds lạ (ĐANG THỬ) – đúng giải và loại kèo, từ 26/12, không đổi tier/R; báo cáo tách có cờ và không cờ',_ca_co_odds)]


def _ca_do_tin():
    """Độ tin từng loại kèo (Nam 25/12): chỉ tier A/B trận từ 26/12; mức theo ngưỡng cố định; không đổi trường khác."""
    import copy, json, tempfile
    from pathlib import Path
    from rules import do_tin as T
    def keo(mk='hc',t='B',tab='PL',kick='2026-12-26T15:00:00.000Z',odds=1.9,mid='1',**kw):
        return dict(tab=tab,mid=mid,row=150,time='22:00',lab='X (Nhà) – Y (Khách)',mk=mk,side=0,line=0,t=t,odds=odds,kick=kick,rdx=dict(r=1.0),**kw)
    def loat(thang,thua,**kw):
        return [keo(mid=str(i),res='Thắng' if i<thang else 'Thua',ngay='2026-12-26',**kw) for i in range(thang+thua)]
    m=lambda *a,**kw:next(iter(T.bang(loat(*a,**kw)).values()))['muc']
    ok=m(25,5)=='CAO' and m(24,5)=='CHƯA ĐỦ SỐ' and m(17,14)=='VỪA' and m(2,13)=='THẤP' and m(2,12)=='CHƯA ĐỦ SỐ'
    ok&=m(25,5,t='C')=='CHƯA ĐỦ SỐ'                                            # chỉ đếm tier A/B
    bu=loat(25,5)+[dict(o,mid='c'+o['mid'],t='C') for o in loat(0,40)]          # cả loại kèo lỗ → không được CAO
    ok&=next(iter(T.bang(bu).values()))['muc']=='VỪA'
    with tempfile.TemporaryDirectory() as td:
        nen=T.bang(T.doc(td))
        (Path(td)/'ket_qua_23-12.json').write_text(json.dumps(dict(ngay='2026-12-23',keo=loat(9,0))),encoding='utf-8')
        ok&=T.bang(T.doc(td))==nen                                              # ngày đã có trong tệp nền không đếm lại
        moi=T.gan([keo(res='Thắng')],td); ds=json.dumps(dict(ngay='2026-12-26',keo=moi))
        for f in ('ket_qua_26-12.json','ket_qua_26-12_lai.json'): (Path(td)/f).write_text(ds,encoding='utf-8')
        sau=T.bang(T.doc(td)); k=(False,'hc')
        ok&=sau[k]['ab']['n']==nen[k]['ab']['n']+1 and T.bang(T.doc(td,'2026-12-25'))==nen
        ok&=f"{moi[0]['do_tin']['muc']}: 1 kèo, 1–0, +0,9R" in T.bao_cao(td)
        goc=[keo(),keo(t='C+'),keo(odds=None),keo(kick='2026-12-25T16:30:00.000Z'),keo(tab='LL',kick='2027-01-02T13:00:00.000Z'),keo('btts','A')]
        ra=T.gan(copy.deepcopy(goc),td); co=[o.pop('do_tin',None) for o in ra]
    ok&=ra==goc and [bool(x) for x in co]==[True,False,False,False,True,True]
    ok&=co[4]['rieng'] and co[4]['muc']=='CHƯA ĐỦ SỐ' and co[4]['n']==0         # La Liga cách chấm mới đếm riêng
    d=T.tin(dict(goc[0],do_tin=co[0]),'X 0'); d44=T.tin(dict(goc[4],do_tin=co[4]),'X 0')
    return ok and 'ĐANG THỬ' in d and 'thắng' in d and 'chưa có kèo nào' in d44 and T.tin(goc[1],'') is None and set(T.TEN)==set(__import__('rules.do_luong',fromlist=['TEN']).TEN)
CASES+=[('0','Độ tin từng loại kèo (ĐANG THỬ) – chỉ kèo A/B trận từ 26/12, La Liga cách mới đếm riêng, không đổi tier/R',_ca_do_tin)]


def _ca_an_may():
    """Phong độ + đối đầu thử (Nam 24/12): cờ ăn may đúng cửa, đúng ngưỡng, từ 26/12 giờ VN; kỳ vọng 30 trận chỉ dùng trận trước ngày đá;
    đối đầu PT/J1 chỉ lấy cùng giải; không đổi tier hay R."""
    import copy, datetime as dt, json, tempfile
    from pathlib import Path
    from rules import phong_do_thu as P
    def mau(gd,sut,n=15,thieu=0):   # 10 trận gần nhất có hiệu bàn gd, hiệu sút sut; trận cũ hơn lệch hẳn để bắt lỗi lấy sai trận
        ds=[dict(date=(dt.date(2026,12,20)-dt.timedelta(days=5*i)).strftime('%d/%m/%Y'),gf=3+(gd if i<10 else 9),ga=3,sotf=5+(sut if i<10 else 0),sota=5) for i in range(n)]
        for m in ds[:thieu]: m['sotf']=None
        return ds
    def keo(side=0,a=(1,0),b=(0,0),t='B',kick='2026-12-26T15:00:00.000Z',mk='hc',**kw):
        return dict(tab='PL',mid='1',row=600,time='22:00',lab='X (Nhà) – Y (Khách)',kick=kick,mk=mk,side=side,line=-0.5,odds=1.9,t=t,
                    rdx=dict(r=1.0),mau_tran=[mau(*a),mau(*b)],**kw)
    def co(*a,**kw):
        ds=[keo(*a,**kw)]; goc=copy.deepcopy(ds); P.gan(ds); ra=ds[0].pop('an_may',None)
        return ra if ds==goc else 'ĐỔI TRƯỜNG KHÁC'
    ok=co()=={'doi':[1.0,0.0],'n':[10,10],'lech':1.0,'co':True} and co(1)['lech']==-1.0 and not co(1)['co']
    ok&=co(a=(1,3))['lech']==0.1 and not co(a=(1,3))['co'] and co(a=(1,1),b=(0,-1))['lech']==0.4        # sút nhiều hơn thì không phải ăn may
    ok&=co(a=(0,-2))['co'] is True                                                                     # đúng 0,6 là có cờ
    ok&=co(a=(1,0,7)) is None and co(mk='chc') is None and co(kick='2026-12-25T16:30:00.000Z') is None and co(kick='2026-12-25T17:30:00.000Z')['co']
    b=P.gan([keo()])[0]; c=P.gan([keo(t='C+')])[0]
    ok&='ĐANG THỬ' in P.tin(b,'X -0,5') and 'lệch +1,0' in P.tin(b,'X -0,5') and P.tin(c,'') is None and P.tin(P.gan([keo(1)])[0],'') is None
    # RR quy từ hiệu so với mốc: thắng nửa, thua nửa, hoàn
    ok&=[round(P._rr_cua(h,1.9),3) for h in (1,0.25,0,-0.25,-1)]==[0.9,0.45,0.0,-0.5,-1.0]
    # B4: cùng giải mới tính, hạng dưới và cúp bỏ
    dd=lambda comp,n=4: [dict(comp=comp,home_id='1',away_id='2',hg=3,ag=0,cu=False)]*n
    j=lambda ds,tab='J1': P.doi_dau_troi(dict(tab=tab,mk='hc',identity=['d','m','hc','1','2'],h2h_matches=ds))
    ok&=j(dd('J. League'))==0 and j(dd('J. League 2')) is None and j(dd('Cup')) is None and j(dd('J. League',1))==0 and j(dd('J. League'),'PL') is None
    # B2, B3: trận cùng ngày hoặc sau không được lọt vào kỳ vọng
    ng=dt.date(2026,12,26); ls=[(ng-dt.timedelta(days=3*i),'X','Y',1,0,6,4,4) for i in range(40,0,-1)]; tr=(ng,'X','Y',2,1,20,20,20)
    k=P.ky_vong_30(ls+[tr],tr); k2=P.ky_vong_30(ls+[tr,(ng+dt.timedelta(days=1),'X','Y',0,0,30,30,30)],tr)
    ok&=k==k2 and abs(k['cor']-10)<1e-9 and abs(k['card']-4)<1e-9 and abs(k['card_dd']-4)<1e-9 and P.ky_vong_30(ls[-20:],tr) is None
    ok&=P.tim_tran(ls+[tr],ng,'X (Nhà) – Y (Khách)',dict(ban=(2,1),goc=(20,20)))==tr and P.tim_tran(ls+[tr],ng,'X – Y',dict(ban=(2,2),goc=(20,20))) is None
    with tempfile.TemporaryDirectory() as td:
        k1=dict(keo(),res='Thua',az='FT 0–1 | Góc FT 5–5 = 10'); k0=dict(keo(1),res='Thắng',az='FT 0–1 | Góc FT 5–5 = 10')
        (Path(td)/'ket_qua_26-12.json').write_text(json.dumps(dict(ngay='2026-12-26',keo=[k1,k0])),encoding='utf-8')
        (Path(td)/'ket_qua_25-12.json').write_text(json.dumps(dict(ngay='2026-12-25',keo=[k1])),encoding='utf-8')
        bc=P.bao_cao(thu_muc=td,dai=False)
    return ok and '| Có cờ ăn may (lệch từ +0,6) | 1 | 0–1, -1,00R | 0–1, -1,00R |' in bc and '| Đội ít ăn may hơn (từ −0,6) | 1 | 1–0, +0,90R |' in bc
CASES+=[('0','Phong độ + đối đầu thử (ĐANG THỬ) – cờ ăn may đúng cửa, từ 26/12, không đổi tier/R; kỳ vọng 30 trận không nhìn trước; đối đầu PT/J1 cùng giải',_ca_an_may)]


def _ca_ghep_xi_mo_phong():
    """Lỗi máy 24/12: XI chính thức viết tên khác FotMob đội thì cả mục 27 trống; ghép 1–1, không đoán khi mơ hồ, không dùng một người hai lần."""
    import lineup as LU
    P={i:dict(name=t) for i,t in enumerate(('Andrew Robertson','Joe Scally','Shuto Semba','Albert Grønbaek','Marcos Llorente','Diego Llorente'),1)}
    g=lambda *ten: LU.ghep_xi(list(ten),P)
    ok=g('Andy Robertson')==[1] and g('Joseph Scally')==[2] and g('Shuto Senba')==[3] and g('Albert Gronbaek')==[4]
    ok&=g('Marcos Llorente','Diego Llorente')==[5,6] and g('M. Nobody','Người Mới')==[None,None]
    ok&=g('Andrew Robertson','Andy Robertson')==[1,None]
    return ok
CASES+=[('27','Ghép tên XI chính thức viết khác với mẫu: đủ người thì mục 27 chạy, tên lạ hoặc đã dùng để trống',_ca_ghep_xi_mo_phong)]


def _ca_derby():
    """Lỗi máy 24/12: chỉ trùng một chữ (City, Atl, Celta) đã bị coi là derby; nay phải đủ các chữ của tên trong danh sách."""
    from rules.derby import is_derby as d
    khong=(('Manchester City','Liverpool'),('Leeds United','Manchester City'),('Barcelona','Atlético Madrid'),('Celta de Vigo','Deportivo Alavés'))
    co=(('Celta de Vigo','Deportivo A Coruña'),('1. FC Köln','Borussia Mönchengladbach'),('Manchester City','Manchester United'),
        ('Benfica','Sporting CP'),('Real Madrid','Atlético Madrid'),('Inter','Milan'))
    return not any(d(a,b) or d(b,a) for a,b in khong) and all(d(a,b) and d(b,a) for a,b in co)
CASES+=[('24','Derby: đủ tên hai đội mới tính (Man City–Liverpool không phải, Köln–Gladbach phải)',_ca_derby)]


def _ca_do_tieu_chi():
    """Đo song song tiêu chí yếu (24/12): bản 'máy đang chạy' ra đúng EV của model.py, bỏ La Liga, không sửa hồ sơ, cộng RR đúng."""
    import copy, json, tempfile
    from pathlib import Path
    import model
    from rules import do_tieu_chi as D
    def mau(lech): return [dict(gf=1+i%3,ga=(i+lech)%3,cf=4+i%4,ca=3+(i+lech)%4,cor=7+i%4+(i+lech)%4,h1=3+(i+lech)%4,cards=2+(i+lech)%5,home=i%2==0) for i in range(15)]
    H,A=mau(0),mau(1); ref=dict(ryc=4.6,ravg=4.0,rm=30)
    kv,ra=model.evaluate(H,A,dict(h1=(4.5,1.95,1.85),card=(4.0,1.9,1.9)),ref=ref)
    ra['chc']=model.chc_eval(H,A,-1.0,1.88,1.94,kv)
    ds=[]
    for mk,x in ra.items():
        s=max(x['sides'],key=lambda z:z['ev'])
        ds.append(dict(tab='PL',mk=mk,line=x['line'],side=s['side'],odds=s['odds'],ps=s['ps'],ev=s['ev'],t='C',kv=kv,kick='2026-12-26T15:00:00.000Z',
                       sides=[dict(side=z['side'],odds=z['odds']) for z in x['sides']],steps=[['27','đội hình yếu','C']],
                       az='FT 1–0 | Góc H1 6.0 | Góc FT 8–2 = 10 | Quy đổi 4–3',res='Thắng'))
    goc=copy.deepcopy(ds); ok=len(ds)==3
    for o in ds:
        cua,ev,_=D.chon(o,D.BAN[o['mk']][0][1](o))
        ok&=D.du_so(o) and cua==o['side'] and abs(ev-o['ev'])<1e-9
        ok&=any(abs(D.chon(o,f(o))[1]-ev)>1e-6 for _,f in D.BAN[o['mk']][1:]) and not D.du_so(dict(o,tab='LL'))
        ok&=D.hieu_that(o)=={'h1':1.5,'card':3.0,'chc':5.0}[o['mk']] and D.hieu_that(dict(o,az='Chờ số liệu')) is None
    with tempfile.TemporaryDirectory() as td:
        (Path(td)/'ket_qua_26-12.json').write_text(json.dumps(dict(ngay='2026-12-26',keo=ds+[dict(ds[0],tab='LL')])),encoding='utf-8')
        (Path(td)/'ket_qua_25-12.json').write_text(json.dumps(dict(ngay='2026-12-25',keo=ds)),encoding='utf-8')
        bc=D.bao_cao(thu_muc=td)
    return ok and ds==goc and 'ĐANG THỬ' in bc and '| Góc H1, máy đang chạy | 1 |' in bc and 'đội hình yếu: 3 kèo, 3–0' in bc
CASES+=[('0','Đo song song tiêu chí còn yếu (ĐANG THỬ) – khớp EV máy, trừ La Liga, từ 26/12, không đổi tier/R',_ca_do_tieu_chi)]


def _ca_do_trong_so():
    """Đo thêm (Nam 24/12 16:36, chỉ đo): bản 40/30/30 ra đúng tier máy; bỏ giới hạn 8 điểm đưa kèo về B nhưng giữ bước hạ khác; đổi trọng số đổi EV."""
    import copy
    from rules import do_tieu_chi as D
    def keo(pm,ps,o1=1.95,o2=1.95,steps=(),t='C+',**kw):   # cửa đầu được chọn
        pf=(1/o1)/(1/o1+1/o2); pe=.4*pm+.3*(ps+pf)/2+.3*pf
        return dict(dict(tab='PL',mk='hc',side=0,line=-0.5,odds=o1,ps=ps,ev=pe*o1-1,t=t,sides=[dict(side=0,odds=o1),dict(side=1,odds=o2)],
                    steps=[['8','tier B',None],*steps],az='FT 2–0 | Góc FT 5–5 = 10',res='Thắng'),**kw)
    lech=['8','lệch thị trường 10.0 điểm > 8 → tối đa C+','C+']
    a=keo(.68,.70,steps=[lech]); b=keo(.68,.70,steps=[lech,['27','đội hình yếu','C']],t='C'); c=keo(.58,.62,t='B')
    goc=copy.deepcopy([a,b,c])
    ok=D.cham_8(a,D.W)[:2]==(0,'C+') and D.cham_8(a,D.W,True)[:2]==(0,'B') and D.cham_8(a,D.W,True)[2]>D.cham_8(a,D.W)[2]>0
    ok&=D.cham_8(b,D.W)[1]=='C' and D.cham_8(b,D.W,True)[1]=='C+'                    # bước 27 vẫn hạ một bậc
    ok&=D.cham_8(c,D.W)[1]=='B'==D.cham_8(c,D.W,True)[1] and D.cham_8(c,(.4,.35,.25))[2]!=D.cham_8(c,(.1,.3,.6))[2]
    ok&=D.bi_ha_lech(a) and not D.bi_ha_lech(c) and not D.du_so_8(dict(a,tab='LL')) and D.hieu_that(a)==1.5
    bc='\n'.join(D.bao_cao_8([a,b,c,dict(a,tab='LL')]))
    return ok and [a,b,c]==goc and 'quá 8 điểm (mọi loại kèo): 2 kèo, 2–0' in bc and '| 35/35/30 | 3 |' in bc
CASES+=[('0','Đo trọng số 35/35/30, 40/35/25 và bản bỏ giới hạn lệch 8 điểm (ĐANG THỬ) – khớp tier máy, giữ bước hạ khác, trừ La Liga',_ca_do_trong_so)]


def _ca_diem_xi():
    """Điểm đội hình (Nam 25/12): mỗi trụ cột một mức trừ; vắng trừ đủ, nghi ngờ trừ nửa, trở lại thì cộng; mô phỏng khóa trước; không đổi tier/R."""
    import copy, json, tempfile
    from pathlib import Path
    from rules import diem_xi as D
    vt=[0]+[1]*4+[2]*4+[3]*2+[0,1,2,3]                        # 11 chính + 4 dự bị (thủ môn, hậu vệ, tiền vệ, tiền đạo)
    def nguoi(i,xg=None):
        hay={9:(100e6,8.0,.9),10:(40e6,7.0,.4)}.get(i,(20e6,6.8,.1) if i<11 else (8e6,6.4,.1))
        return dict(id=i,name=f'Cau{chr(65+i)} Thu{chr(65+i)}',usualPlayingPositionId=vt[i],marketValue=hay[0],performance=dict(rating=hay[1])),hay[2]
    def tran(chinh,loai='standard'):
        db=[i for i in range(15) if i not in chinh]
        ps={str(i):dict(stats=[dict(stats={'Expected goals (xG)':dict(stat=dict(value=nguoi(i)[1]))})]) for i in chinh}
        doi=lambda s,b:dict(starters=[nguoi(i)[0] for i in s],subs=[nguoi(i)[0] for i in b])
        return dict(general=dict(homeTeam=dict(id=1),awayTeam=dict(id=2)),content=dict(playerStats=ps,lineup=dict(lineupType=loai,homeTeam=doi(chinh,db),awayTeam=doi([],[]))))
    ten=lambda i:nguoi(i)[0]['name']
    with tempfile.TemporaryDirectory() as td:
        ghi=lambda n,d:(Path(td)/n).write_text(json.dumps(d),encoding='utf-8') and str(Path(td)/n)
        F=[ghi(f'm{k}.json',tran(list(range(11)))) for k in range(10)]
        def ho(chinh=None,vang=None):
            nx=ghi('n.json',tran(chinh)) if chinh else None
            return D.cham(F,'1',nx,dict(fm_pred_type='standard' if chinh else None,vang=vang or {}))
        du=ho(); mat=dict(map(tuple,du['tru_cot'])); sao,phu=ten(9),ten(10)
        ok=du['mp']==[100,100,100] and mat[sao]>mat[phu]>0 and 'ct' not in du
        v=ho(vang={sao:0.0}); n=ho(vang={sao:0.5})
        ok&=abs(100-v['mp'][0]-mat[sao])<.11 and abs((100-n['mp'][0])*2-mat[sao])<.21 and v['mp'][1]<100==v['mp'][2]
        khong_sao=[i for i in range(11) if i!=9]+[14]
        ve=D.khoa(ho(list(range(11))),v)                       # báo vắng nhưng đá chính → cộng lại đủ
        ok&=abs(ve['chenh'][0]-mat[sao])<.11 and ve['tro_lai']==[sao] and ve['khoa'] is True
        dung=D.khoa(ho(khong_sao),v); bat=D.khoa(ho(khong_sao),du)
        ok&=abs(dung['chenh'][0])<.11 and abs(bat['chenh'][0]+mat[sao])<.11 and bat['thieu'][0][::2]==[sao,'dự bị']
        ok&=D.khoa(ho(khong_sao,{sao:0.0}),du)['chenh']==bat['chenh']   # tin vắng ghi sau khi có đội hình không sửa mô phỏng
        ok&=D.khoa(ho(khong_sao),None)['khoa'] is False and D.khoa(None,v) is None
    o=dict(mk='hc',tab='PL',row=150,mid='1',time='19:30',lab='X (Nhà) – Y (Khách)',t='B',side=1,line=0.0,odds=1.9,res='Thắng',az='FT 0–1',
           kick='2026-12-26T12:30:00.000Z',xi_chi_tiet=[dict(diem_xi=bat),dict(diem_xi=dung)],xi_chot=[dict(khop=10),dict(khop=11)])
    goc=copy.deepcopy(o); d=D.tin(o)
    ok&='ĐANG THỬ' in d and f'bất ngờ thiếu {sao} dự bị' in d and 'khớp 10/11 (91%) → MẤT TRỤ CỘT LỚN' in d and 'khớp 11/11 (100%) → ÍT ĐỔI' in d and 'X mất nhiều hơn' in d and o==goc
    ok&=[D.ket_hop(*x) for x in ((8,-12),(8,-11.9),(9,-11.9),(None,-20))]==['yếu đi rõ','đổi nhiều người, sức tụt không nhiều','ít đổi',None]
    ok&=D.tin(dict(o,kick='2026-12-25T12:30:00.000Z')) is None and D.tin(dict(o,mk='tot')) is None
    with tempfile.TemporaryDirectory() as td:
        (Path(td)/'ket_qua_26-12.json').write_text(json.dumps(dict(ngay='2026-12-26',keo=[o])),encoding='utf-8')
        bc=D.bao_cao(thu_muc=td)
    return ok and '| 1 | -1,00 bàn |' in bc and 'cầm đội mất ít hơn: 1 kèo, 1–0' in bc and 'mất trụ cột lớn: 1 lượt đội, -1,00 bàn' in bc
CASES+=[('0','Điểm sức mạnh đội hình (ĐANG THỬ) – mức trừ riêng từng người, mô phỏng khóa trước, không đổi tier/R',_ca_diem_xi)]


def _ca_soi_tai():
    """Sổ kèo Tài bị câm (Nam 28/12): chỉ đếm Tài bàn cả trận từ 28/12 ra Xỉu; số đo chỉ dùng trận trước ngày đá; đủ 50 thì nhắc báo Nam."""
    import datetime as dt, json, tempfile
    from pathlib import Path
    from rules import soi_tai as S
    def keo(i, ban, side=0, mk='tot', **kw):
        return dict(dict(tab='PL', mid=str(i), row=150, mk=mk, side=side, line=2.75, odds=1.9, ev=0.06, t='B', kick='2026-12-28T15:00:00.000Z',
                         sides=[dict(side=0, odds=1.9), dict(side=1, odds=2.0)], az=f'FT {ban}–0 | Góc FT 5–5',
                         identity=['2026-12-28', str(i), mk, '8456', '8455']), **kw)
    ds = [keo(i, 0) for i in range(49)] + [keo(60, 3), keo(61, 5), keo(62, 0, side=1), keo(63, 0, mk='tot_h1')]
    with tempfile.TemporaryDirectory() as td:
        ghi = lambda ngay, q: (Path(td)/f'ket_qua_{ngay[8:]}.json').write_text(json.dumps(dict(ngay=ngay, keo=q)), encoding='utf-8')
        ghi('2026-12-27', [keo(90, 0)]); ghi('2026-12-28', ds)
        truoc = S.dem(td)
        ghi('2026-12-29', [keo(64, 1), keo(0, 0)])                            # trận chấm lại không đếm hai lần
        sau = S.dem(td); bang = S.bao_cao(td, lich_su=td)
    ok = '49/50 kèo câm trong 51 kèo Tài' in truoc and 'BÁO NAM' not in truoc
    ok &= '50/50 kèo câm trong 52 kèo Tài' in sau and 'BÁO NAM NGAY' in sau
    ok &= '| Không có số liệu để soi | 52 | 50 | 2 | 2–50, -48,65R |' in bang
    tr = lambda n, h, a: (dt.date(2026, 8, 1) + dt.timedelta(days=n), dict(HomeTeam=h, AwayTeam=a, FTHG=2, FTAG=1, HTHG=1, HTAG=0, HS=14, AS=9, HST=5, AST=3, HC=6, AC=4))
    ls = [tr(5*i, *(('Man City', 'Chelsea') if i % 2 else ('Chelsea', 'Man City'))) for i in range(12)]
    hs = S.he_so(); a = S.soi(keo(1, 0), ls, hs)
    nay = (dt.date(2026, 12, 28), dict(ls[0][1], FTHG=9, HS=40))
    ok &= a is not None and a == S.soi(keo(1, 7), ls + [nay], hs) and a['nghi'] == (a['p'] <= a['f']) and S.soi(keo(1, 0), ls[:7], hs) is None
    ok &= abs(S.f_tu_gia(2.5, 1.9, 1.9) - 0.5) < 1e-6 and S.f_tu_gia(3.0, 1.9, 1.9) > 0.5 > S.f_tu_gia(2.25, 1.9, 1.9)
    return ok and all(len(d) == len(set(d.values())) == (18 if g in ('BL', 'PT', 'NL') else 20) for g, d in S.DOI.items())
CASES+=[('0','Sổ kèo Tài bị câm (ĐANG THỬ) – đếm Tài ra Xỉu từ 28/12, đủ 50 báo Nam, số đo chỉ lấy trận trước, không đổi tier/R',_ca_soi_tai)]

def _ca_quant_b():
    """Quant B chạy thử (Nam 28/12): khóa cửa, mốc, giá của lượt phân tích đầu; đo bằng ảnh Pinnacle trong 10 phút trước giờ đá; xét một lần ở 150 kèo."""
    import datetime as dt
    from rules import quant_b as Q
    U = dt.timezone.utc
    def keo(i, **kw):
        return dict(dict(mk='hc', tab='PL', mid=f'PL{i}', lab='Fulham (Nhà) – Arsenal (Khách)', kick='2026-12-30T19:30:00Z', side=0, line=1.0, odds=2.06,
                         pf=0.468, ev=0.149, t='C+', sides=[dict(side=0, odds=2.06), dict(side=1, odds=1.813)], price_src='Pinnacle 2026-12-27'), **kw)
    so = Q.noi({}, [[keo(1), keo(2, tab='LL'), keo(3, ev=0.019), keo(4, price_src='Người dùng'), keo(5, kick='2026-12-28T15:00:00Z'), keo(6, mk='tot'),
                     keo(7, ev=0.03)], [keo(1, odds=1.9, line=0.75, side=1, chot=True, kick='2026-12-30T20:00:00Z')]])
    ok = set(so) == {'PL1', 'PL2', 'PL3', 'PL4', 'PL7'} and [m for m in sorted(so) if not so[m].get('bo')] == ['PL1', 'PL2', 'PL7']
    ok &= (so['PL1']['odds'], so['PL1']['line'], so['PL1']['side'], so['PL1']['kick'][11:16]) == (2.06, 1.0, 0, '20:00') and so['PL1']['b'] and not so['PL7']['b']
    A = lambda luc, g: dict(giai='PL', luc_utc=f'2026-12-30T{luc}:00Z', tran=[dict(nha='Fulham', khach='Arsenal', start='2026-12-30T20:00:00Z', gia=dict(hc=g))])
    anh = [A('20:01', [[1.0, 1.1, 9.0, True]]), A('19:59', [[0.75, 1.9, 2.0, True], [1.0, 1.9, 1.98, False]]), A('19:40', [[1.0, 2.5, 1.5, True]])]
    pf = (1 / 1.9) / (1 / 1.9 + 1 / 1.98)
    ok &= abs(Q.gia_dong(so['PL1'], anh)['pf'] - pf) < 1e-9 and Q.gia_dong(so['PL1'], anh[2:]) is None      # ảnh sau giờ đá, ảnh quá 10 phút: bỏ
    ok &= [Q.cham(dict(side=s, line=l, odds=2.0), f'FT {k} | Góc') for s, l, k in ((0, 1.0, '0–1'), (0, -0.25, '1–1'), (1, 0.75, '1–0'), (1, -0.5, '0–0'))] == \
        [('Hoàn', 0.0), ('Thua nửa', -0.5), ('Thua', -1.0), ('Thắng', 1.0)]
    def day(n, thieu, d):
        t0 = dt.datetime(2026, 12, 29, tzinfo=U); s = {}
        for i in range(n):
            s[str(i)] = dict(tab='PL', lab=f'T{i:03} (Nhà) – X (Khách)', kick=f'{t0 + dt.timedelta(hours=i):%Y-%m-%dT%H:%M:%SZ}', side=0, line=0.0, odds=2.0, pf=0.5, ev=0.05, b=True, t='C')
            if i >= thieu:
                s[str(i)]['dong'] = dict(odds=1.9, pf=0.5 * (1 + d + (0.05 if i % 2 else -0.05)), luc='')
        return s
    luc, het = dt.datetime(2027, 2, 1, tzinfo=U), dt.datetime(2027, 3, 1, tzinfo=U)
    x = lambda *a, l=luc: Q.xet(day(*a), l)[:3]
    ok &= x(149, 0, .02) == ('ĐANG ĐO, chưa kết luận', 149, 0) and x(150, 0, .02) == ('ĐẠT', 150, 0) and x(150, 0, 0)[0] == 'KHÔNG ĐẠT'
    ok &= x(180, 30, .02) == ('KHÔNG KẾT LUẬN, thiếu giá quá 10%', 150, 30) and x(100, 0, .02, l=het)[0] == 'CHƯA ĐỦ BẰNG CHỨNG'
    ok &= Q.xet(dict(day(150, 0, .02)), het)[3] == Q.xet(dict(day(400, 0, .02)), het)[3]                    # kèo thứ 151 trở đi không đổi kết luận
    m = Q.muc_tin([keo(1, chot=True, line=0.75, pf=0.5), keo(3)], chot=True, so=dict(so), luc=dt.datetime(2026, 12, 30, tzinfo=U))
    ok &= m[0].startswith('QUANT B • CHẠY THỬ') and len(m) == 3 and 'Fulham +1 @2,06 lúc phân tích, mốc nay là Fulham +0,75, thị trường đi về phía máy • Quant B CHỌN' in m[1]
    return ok and Q.muc_tin([keo(5, kick='2026-12-28T15:00:00Z')]) == []
CASES+=[('0','Quant B chạy thử (Nam 28/12) – khóa giá lượt phân tích đầu, đo bằng ảnh Pinnacle sát giờ, xét một lần ở 150 kèo, không đổi tier/R',_ca_quant_b)]


def _ca_gia_tuoi():
    """Nam 29/12 02:04: lấy bản Pinnacle mới hơn, giá cũ quá 3 phút lúc chốt thì đợi bản mới, không kịp thì không vào và không tính."""
    import datetime as dt, json, tempfile, time
    from pathlib import Path
    from khuon import chup_gia, gia_tuoi as G
    from rules import quant_b2 as Q
    luc = time.time()
    M = [dict(id=1, type='matchup', startTime='2099-01-01T15:00:00Z', participants=[dict(alignment='home', name='A'), dict(alignment='away', name='B')], units='Regular')]
    K = lambda gia: [dict(matchupId=1, key='s;0;s;0', type='spread', period=0, prices=[dict(designation='home', points=0, price=gia), dict(designation='away', points=0, price=-110)])]
    def lay(rieng):
        return lambda d: (M, luc, luc) if d.endswith('matchups') else (K(100), luc - 600, luc + 305) if d.startswith('leagues') else rieng(d)
    def hong(d):
        raise OSError('503')
    x = [('A', 'B', '2099-01-01T15:00:00Z')]
    moi, cu, loi = (G.doc('PL', x, lay(f))[1] for f in (lambda d: (K(120), luc - 40, luc + 865), lambda d: (K(120), luc - 800, luc + 105), hong))
    ok = moi['moc'] == luc - 40 and moi['gia'][0]['gia1'] == 2.2 and cu['moc'] == luc - 600 and cu['gia'][0]['gia1'] == 2.0 and cu['het'] == [luc + 305, luc + 105] and loi['het'] == [luc + 305]
    ok &= G.lan_moi([cu], luc, luc + 200) == luc + 106 and G.lan_moi([cu], luc, luc + 50) is None and G.lan_moi([moi], luc, luc + 400) == luc + 306
    kick = f'{dt.datetime.fromtimestamp(luc + 3000, dt.timezone.utc):%Y-%m-%dT%H:%M:%SZ}'
    q = lambda tuoi, **kw: dict(luc=kick, nha=['Pinnacle'], thieu=[], loi=[], xet={}, chon=[dict(mk='hc', side=0, line=-0.5, odds=2.04, nha='Stake', p=.513, pin=.513, ev=.046)], tuoi=tuoi, **kw)
    ok &= Q.loc_cu(q(180))['chon'] != [] and Q.loc_cu(q(181))['chon'] == [] and len(Q.loc_cu(q(181))['bo_cu']) == 1 and not Q.cu({k: v for k, v in q(0).items() if k != 'tuoi'})
    def chay(kick, doc):                                                # một trận chốt khi giá cũ 10 phút, quét lại thì giá mới 20 giây
        ngu = []
        with tempfile.TemporaryDirectory() as d:
            tep = Path(d) / 'engine_30-12.json'
            tep.write_text(json.dumps([dict(tab='PL', mk='hc', mid='PL1', lab='A (Nhà) – B (Khách)', kick=kick, tier='B', qb2=dict(Q.loc_cu(q(600)), chot=True))]), encoding='utf-8')
            hs = Q.cho_gia(tep, ngu=ngu.append, doc=doc, quet_=lambda ds: {'PL1': q(20)})
        return hs[0], ngu
    lan = []
    def doc(giai, tran):                                                # lần đầu còn bản cũ sắp hết hạn, lần sau có bản mới
        lan.append(1)
        return {1: dict(nha='A', khach='B', start=tran[0][2], moc=time.time() - (600 if len(lan) == 1 else 5), het=[time.time() + 60])}
    o, ngu = chay(kick, doc)
    ok &= len(o['qb2']['chon']) == 1 and o['qb2']['chot'] and o['tier'] == 'B' and len(ngu) == 1 and 55 < ngu[0] < 65
    o, ngu = chay(f'{dt.datetime.fromtimestamp(luc + 60 * 19, dt.timezone.utc):%Y-%m-%dT%H:%M:%SZ}',      # bản mới tới sau T−18: thôi, không vào
                  lambda g, t: {1: dict(nha='A', khach='B', start=t[0][2], moc=time.time() - 600, het=[time.time() + 305])})
    ok &= o['qb2']['chon'] == [] and o['qb2']['het_cho'] and not ngu and any('Giá Pinnacle cũ'.lower() in d.lower() for d in Q.muc_tin([o], chot=True, so=dict(keo={})))
    a = chup_gia.anh('PL', '2099-01-01', dt.datetime(2098, 1, 1, tzinfo=dt.timezone.utc), {1: moi})
    return bool(ok and a[0]['moc'] == f'{dt.datetime.fromtimestamp(luc - 40, dt.timezone.utc):%Y-%m-%dT%H:%M:%SZ}')
CASES+=[('0','Quant B, tuổi giá (Nam 29/12) – lấy bản Pinnacle mới hơn, giá cũ quá 3 phút lúc chốt thì đợi, không kịp T−18 thì không vào, không tính',_ca_gia_tuoi)]

def _ca_quant_b2():
    """Quant B đủ loại kèo (Nam 28/12): giá hợp lý từng nhóm, bỏ giá gãy, một kèo mỗi loại, chỉ vào sổ từ lượt chốt trước giờ đá, chấm đúng 10 loại."""
    import datetime as dt
    from rules import quant_b2 as Q
    U = dt.timezone.utc
    gan = lambda a, b, e=1e-3: abs(a - b) < e
    # đọc bảng giá ba nhà; mốc chấp ghi theo đội nhà
    X = lambda *g: dict(GE=[dict(G=n, E=[[dict(T=t, P=p, C=c) for t, p, c in cot] for cot in e]) for n, e in g])
    b = Q.doc_xbet(X((17, [[(9, 2.5, 1.9)], [(10, 2.5, 2.0)]]), (2, [[(7, None, 1.8), (7, -1, 3.0)], [(8, None, 2.1), (8, 1, 1.4)]]), (19, [[(180, None, 1.7)], [(181, None, 2.1)]])), {})
    Q.doc_xbet(X((15, [[(11, 4.5, 1.8)], [(12, 4.5, 2.0)]]), (2854, [[(3829, -0.5, 1.9)], [(3830, 0.5, 1.95)]])), b, goc_=True)
    Q.doc_xbet(X((99, [[(3827, 4.5, 1.85)], [(3828, 4.5, 1.95)]])), b, goc_=True, h1=True)
    ok = b == dict(tot={2.5: [1.9, 2.0]}, hc={0.0: [1.8, 2.1], -1.0: [3.0, 1.4]}, btts={0.5: [1.7, 2.1]}, tgn={4.5: [1.8, 2.0]}, chc={-0.5: [1.9, 1.95]}, h1={4.5: [1.85, 1.95]})
    tran = [('Hull City', 'Leeds United', '2026-12-29T19:30:00Z')]
    st = [dict(data=dict(startTime='Tue, 29 Dec 2026 19:30:00 GMT', competitors=[dict(name='Hull'), dict(name='Leeds')]), groups=[dict(templates=[
        dict(extId='16', markets=[dict(status='active', specifiers='hcp=-0.25', outcomes=[dict(active=True, odds=2.1), dict(active=True, odds=1.75)]),
                                  dict(status='suspended', specifiers='hcp=0', outcomes=[dict(active=True, odds=9), dict(active=True, odds=9)])])])])]
    ok &= Q.doc_stake(st, tran) == {0: dict(hc={-0.25: [2.1, 1.75]})} and Q.doc_stake(st, [('Hull City', 'Everton', tran[0][2])]) == {}
    h = ''.join(f'<tr data-bid="{i}"><td class="table-main__doubleparameter">{m}</td><td data-odd="{x}"></td><td data-odd="{y}"></td></tr>'
                for i, m, x, y in ((549, '0, -0.5', 2.1, 1.7), (549, '+1', 1.5, 2.5), (851, '+1', 9, 9)))
    ok &= Q.doc_365({}, dict(ah=h)) == dict(hc={-0.25: [2.1, 1.7], 1.0: [1.5, 2.5]})
    ds = [('Manchester Utd', 'Inter'), ('Manchester City', 'Sporting Clube de Portugal'), ('Home', 'Away')]
    ok &= [Q._ghep(t, ds) for t in (('Manchester United', 'Internazionale'), ('Manchester City', 'Sporting CP'), ('Manchester City', 'Inter'))] == [0, 1, None]
    # giá hợp lý: suy ngược rồi tính lại phải ra đúng giá cả trận; hiệu 0 và đối xứng
    T, s = Q.suy_ban((-0.5, 0.55), (2.5, 0.53))
    M = Q._ti_so(T, s)
    ok &= gan(Q._an(Q._gop(M, lambda i, j: i - j), -0.5), 0.55) and gan(Q._an(Q._gop(M, lambda i, j: i + j), -2.5), 0.53) and gan(sum(M.values()), 1, 1e-9)
    ok &= .4 < Q.phu('btts', .5, T, s) < .65 and Q.phu('tot_h1', 1.0, T, s) > Q.phu('tot_h1', 1.25, T, s) and Q.phu('hc_h1', 2.5, T, s) is None
    g = Q.goc(dict(cf=6, ca=4, sf=15, sa=10), dict(cf=4, ca=6, sf=10, sa=15), 2.7, 0.5)
    ok &= g[0] > g[1] and 9 < sum(g) < 12 and Q.goc_p('chc', -1.5, g) < Q.goc_p('chc', 0.0, g) and gan(Q.goc_p('chc', 0.0, (5, 5)), .5) and Q.goc_p('tgn', 4.5, g) > Q.goc_p('tgk', 4.5, g)
    # soi: nhóm 1 theo giá Pinnacle; bỏ bậc giá gãy, bỏ mốc thiếu một cửa; mỗi loại một kèo
    P = dict(chinh=dict(hc=-0.5, tot=3.0), hc={-0.5: [1.9, 2.0]}, tot={2.5: [1.541, 2.5], 2.75: [1.667, 2.24], 3.0: [1.862, 1.971], 3.25: [2.11, 1.741]}, h1={4.5: [1.9, 1.9]})
    gay = dict(tot={2.5: [1.53, 2.4], 2.75: [1.9, 1.95], 3.0: [1.93, 1.93], 3.25: [2.08, 1.73]}, hc={-0.5: [2.04, None]})
    r = Q.soi({'Pinnacle': P, '1xBet': gay, 'Stake': dict(hc={-0.5: [1.98, 1.85]})}, (4.5, 0.6))
    ok &= not Q.soi(dict(Pinnacle=P, bet365=dict(hc={-0.5: [2.04, 1.85]})))['chon']        # 30/12: không vào ở bet365
    ok &= [(k['mk'], k['side'], k['line'], k['odds'], k['nha']) for k in r['chon']] == [('h1', 0, 4.5, 1.9, 'Pinnacle')] and gan(r['xet']['h1'][1], .55)
    r = Q.soi(dict(Pinnacle=P, Stake=dict(hc={-0.5: [2.04, 1.85]})))
    ok &= [(k['mk'], k['side'], k['odds'], k['nha']) for k in r['chon']] == [('hc', 0, 2.04, 'Stake')] and gan(r['chon'][0]['ev'], 2.04 * 2 / 3.9 - 1) and 'h1' in r['thieu'] and 'card' not in Q.NHOM and len(Q.NHOM) == 10
    # chấm đủ loại
    az = 'H1 1–0 | FT 2–1 | Góc H1 5.0 | Góc FT 6–4 = 10 | Vàng 1–2'
    ca = lambda mk, side, line: Q.cham(dict(mk=mk, side=side, line=line, odds=2.0), az)[0]
    ok &= [ca(*x) for x in (('hc', 0, -1), ('hc', 1, -0.75), ('tot', 0, 2.75), ('btts', 1, .5), ('hc_h1', 0, -.5), ('tot_h1', 1, 1.25), ('cor', 1, 10.5), ('tgn', 0, 5.5),
                                  ('tgk', 0, 4.5), ('chc', 0, -2.25), ('h1', 0, 5))] == ['Hoàn', 'Thua nửa', 'Thắng nửa', 'Thua', 'Thắng', 'Thắng nửa', 'Thắng', 'Thắng', 'Thua', 'Thua nửa', 'Hoàn']
    ok &= Q.cham(dict(mk='h1', side=0, line=5, odds=2), 'FT 1–1 | Góc H1 chờ số liệu') is None
    # sổ: chỉ nhận lượt chốt trước giờ đá, khóa kèo lần đầu, giá đóng đúng mốc trong 10 phút
    keo = lambda i, luc='2026-12-29T19:12:00Z', chot=True, **kw: dict(mk='hc', tab='PL', mid=f'PL{i}', lab='Hull City (Nhà) – Leeds United (Khách)', kick='2026-12-29T19:30:00Z',
        az=az, qb2=dict(chot=chot, luc=luc, nha=['Pinnacle', 'Stake'], thieu=['h1'], loi=[], xet={}, chon=[dict(mk='hc', side=0, line=-0.5, odds=2.04, nha='Stake', p=.513, pin=.513, ev=.046, **kw)]))
    anh = [dict(giai='PL', luc_utc=f'2026-12-29T19:{m}:00Z', tran=[dict(nha='Hull City', khach='Leeds United', start='2026-12-29T19:30:00Z', gia=dict(hc=[[-0.5, *g, True]]))])
           for m, g in ((31, (5, 1.1)), (29, (1.8, 2.1)), (12, (3, 1.3)))]
    so = Q.noi({}, [keo(1), keo(2, luc='2026-12-29T19:31:00Z'), keo(3, chot=False), dict(keo(4), qb2=None)], anh)
    k = so['PL1']['chon'][0]
    ok &= list(so) == ['PL1'] and gan(k['dong'], 2.1 / 3.9) and (k['kq'], k['rr']) == ('Thắng', 1.04)
    ok &= Q.noi(dict(so), [dict(keo(1), qb2=dict(keo(1)['qb2'], chon=[]))], anh)['PL1']['chon'][0] is k
    def day(n, nhom_mk, rr, dong=.5):
        t0 = dt.datetime(2026, 12, 29, tzinfo=U)
        return {str(i): dict(tab='PL', lab=f'T{i:03} (Nhà) – X (Khách)', kick=f'{t0 + dt.timedelta(hours=i):%Y-%m-%dT%H:%M:%SZ}', chon=[dict(mk=nhom_mk, side=0, line=0, odds=2.0 + .1 * (i % 2), nha='1xBet',
                p=.5, ev=.03, rr=rr(i), kq='Thắng', dong=dong)]) for i in range(n)}
    luc = dt.datetime(2027, 2, 1, tzinfo=U)
    x = lambda n, mk, nh, rr, l=luc: Q.xet(day(n, mk, rr), nh, l)
    ok &= x(49, 'hc', 1, lambda i: 1)['nhan'] == 'ĐANG ĐO' and x(60, 'hc', 1, lambda i: -1)['nhan'] == 'ĐẠT' and x(60, 'hc', 1, lambda i: 0)['n'] == 50
    ok &= x(150, 'cor', 3, lambda i: 1 if i % 2 else -1)['nhan'] == 'CHƯA ĐẠT' and x(150, 'cor', 3, lambda i: 1 if i % 4 else -.9)['nhan'] == 'ĐẠT'
    ok &= x(20, 'h1', 4, lambda i: 1, dt.datetime(2027, 7, 2, tzinfo=U))['nhan'] == 'CHƯA ĐỦ BẰNG CHỨNG'
    c = lambda n, rr: Q.chung(day(n, 'tot', rr))
    ok &= c(149, lambda i: 1)['nhan'] == 'ĐANG ĐO' and c(150, lambda i: 1 if i % 2 else -.9)['nhan'].startswith('CÓ LỜI') and c(150, lambda i: 1 if i % 2 else -1)['nhan'].startswith('KHÔNG')
    ok &= c(300, lambda i: -.1 if i < 150 else 5) == c(150, lambda i: -.1) and 'BÁO NAM' in Q.tien_do(day(150, 'cor', lambda i: .1)) and 'BÁO NAM' not in Q.tien_do(day(149, 'cor', lambda i: .1))
    m = Q.muc_tin([keo(1), dict(keo(5), qb2=None)], chot=True, so=dict(keo=so))
    ok &= '02:30 Hull City – Leeds United: Hull City -0,5 @2,04 Stake (giá hợp lý 1,949)' in m[1] and 'Chưa có giá để soi' in m[2] and 'thiếu số góc H1' in m[3]
    ok &= Q.muc_tin([dict(keo(1), kick='2026-12-27T19:30:00Z')]) == [] and 'card' not in ''.join(m)
    # tab Sheet (Nam 28/12 16:00): gom từ nhiều máy vào kho chung, đủ dự kiến, T−20, kèo rung, kết quả, RR ngày, RR tuần
    import json, tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as thu:
        a, b, kho = (Path(thu) / x for x in 'abk')
        (a / 'rung').mkdir(parents=True), b.mkdir()
        ghi = lambda f, x: f.write_text(json.dumps(x), encoding='utf-8')
        ten = {k: keo(1)[k] for k in ('tab', 'lab', 'kick')}
        ghi(b / 'quant_b2_du_kien_30-12.json', {'PL1': dict(keo(1, '2026-12-28T09:00:00Z', False)['qb2'], **ten), 'PL9': dict(keo(1, '2026-12-28T09:00:00Z', False)['qb2'], **dict(ten, kick='2026-12-31T19:30:00Z'), chon=[])})
        Q.gom(b, kho)
        t = Q.bang(Q.doc_kho(kho), dt.datetime(2026, 12, 28, 10, tzinfo=U))
        ok &= [t[f'{c}49'] for c in 'ABEGKL'] == ['Dự kiến', '30/12 02:30', 'Hull City -0,5', '2,04', 'Chờ chốt T−20', 'Không tính'] and t['E48'] == 'Không có kèo đủ lời' and t['A16'] == '' and t['D12'] == '0'
        ghi(a / 'engine_30-12.json', [dict(keo(1), az=None)])
        r_ = lambda mk, ev, kq, p=.5: dict(mk=mk, line=1, side=0, odds=2.1, p=p, ev=ev, t='C', cua=f'Cửa {mk}', kq=kq)
        ghi(a / 'rung' / '2026-12-30.json', {'1': dict(tab='PL', nha='Hull City', khach='Leeds United', kick=ten['kick'], keo=[r_('hc', .03, .5), r_('hc', .025, 1), r_('card', .2, 1), r_('cor', .01, 1), r_('tot', .3, 1, .62)])})
        Q.gom(a, kho)
        t = Q.bang(Q.doc_kho(kho), luc)
        ok &= [t[f'{c}16'] for c in 'ABCDEFHK'] == ['30/12/2026', '1', '1', '—', '—', '1', '+0,55R', '1'] and [t[f'A{i}'] for i in range(48, 52)] == ['Dự kiến', 'Dự kiến', 'Vào T−20', 'Kèo rung']
        ghi(b / 'quant_b2.json', dict(keo=so)); (b / 'quant_b2_du_kien_30-12.json').unlink()
        ok &= Q.gom(b, kho) == 1 and Q.gom(b, kho) == 0 and Q.gom(a, kho) == 0                  # máy có hồ sơ cũ hơn không xóa số của máy kia
        t = Q.bang(Q.doc_kho(kho), luc)
        ok &= [t[f'{c}16'] for c in 'CDEHIJK'] == ['1', '1 – 0 – 0', '+1,04R', '+0,55R', '+1,59R', '+1,59R', '0'] and t['A33'] == '28/12–03/01/2027' and t['I33'] == '+1,59R'
        ok &= [t[f'{c}49'] for c in 'AKL'] == ['Dự kiến', 'Thắng', 'Không tính'] and [t[f'{c}50'] for c in 'AKL'] == ['Vào T−20', 'Thắng', '+1,04R'] and [t[f'E{i}'] for i in (10, 11, 13)] == ['0', '1', '1']
        # phần đo chấp bàn (rules/quant_b.py) gộp vào cùng tab (Nam 28/12 16:30): RR tính riêng (Nam 30/12 22:28), không đổi các số khác
        do = dict(ten, side=0, line=-0.5, odds=2.0, t='C', ev=.03, pf=.5, b=True, dong=dict(odds=1.9, pf=.51, luc=''), kq='Thắng', rr=1.0)
        ghi(a / 'quant_b.json', dict(keo=dict(PL1=do, PL7=dict(ten, bo='EV dưới 2%'))))
        ok &= Q.gom(a, kho) == 1 and Q.gom(a, kho) == 0
        t2 = Q.bang(Q.doc_kho(kho), luc)
        ok &= [t2[f'{c}12'] for c in 'DEFGJL'] == ['1', '1', '150', '+1,00R', '+2,0%', 'Chưa kết luận'] and [t2[f'{c}52'] for c in 'AEHJKL'] == \
            ['Chỉ đo giá', 'Hull City -0,5', '2,00', '1,961', 'Thắng', '+1,00R'] and [t[f'L{i}'] for i in (16, 33)] == ['—'] * 2 and [t2[f'L{i}'] for i in (16, 33)] == ['1 kèo, +1,00R'] * 2 and all(t[k] == t2[k] for k in t if int(k[1:]) != 12 and int(k[1:]) < 52 and k not in ('L16', 'L33'))
    # kèo rung Quant B có mặt trong tin giờ nghỉ (Nam 29/12 06:46): kèo, giá, giá tối thiểu, nhắc trùng kèo rung chính, không có thì nói rõ
    r1 = dict(tab='PL', nha='Hull City', khach='Leeds United', kick='2026-12-29T19:30:00Z', trang_thai='ĐỦ GIÁ', keo=[
        dict(mk='chc', cua='Leeds United +2,5 góc (tính từ hiệp 2)', odds=1.99, p=.537, ev=.069, vao=True), dict(mk='tgn', cua='Xỉu 10 góc Hull City (cả trận)', odds=1.8, p=.5717, ev=.029, vao=False),
        dict(mk='cor', cua='Tài 9 góc (cả trận)', odds=2.0, p=.505, ev=.01, vao=False)])
    r2 = dict(r1, nha='Everton', khach='Manchester City', keo=r1['keo'][2:]); r3 = dict(r2, keo=[], trang_thai='CHỜ GIÁ')
    with tempfile.TemporaryDirectory() as d:                             # kèo rung đo đủ 150 kèo riêng (Nam 30/12): chỉ đếm kèo đã chấm, trận từ 29/12
        (Path(d) / 'rung').mkdir()
        f = lambda ngay, n: (Path(d) / 'rung' / f'{ngay}.json').write_text(json.dumps({str(i): dict(r1, nha=f'Đội {i}', kick=f'{ngay}T10:00:00Z', keo=[dict(r1['keo'][0], kq=1)]) for i in range(n)}), encoding='utf-8')
        f('2026-12-28', 5); f('2026-12-30', 149); it = Q.tien_do_rung(d); f('2026-12-30', 151); du = Q.tien_do_rung(d)
        ok &= it.startswith('Sổ kèo rung tới nay: 149/150 kèo') and 'BÁO NAM' not in it and '150/150 kèo, +148,50R' in du and 'BÁO NAM: CÓ LỜI' in du
        m = Q.tin_rung([r1, r2, r3], d)
    ok &= len(m) == 6 and m[5] == du and t['F11'] == '150' and '@1,99 Pinnacle, chỉ vào khi giá từ 1,90 (đã có ở kèo rung chính' in m[1] and m[2].endswith('@1,80 Pinnacle, chỉ vào khi giá từ 1,79') \
        and 'không có kèo nào đủ lời' in m[3] and 'chưa có giá live mới' in m[4] and Q.tin_rung([dict(r1, kick='2026-12-28T10:00:00Z')]) == []
    m = [r['addConditionalFormatRule'] for r in Q.to_mau()]              # màu bảng chi tiết (Nam 30/12 22:28): mỗi loại dòng một màu, ô đầu đậm hơn đứng trước
    ok &= [x['index'] for x in m] == list(range(10)) and all(f'=$A48="{t[f"A{i}"]}"' in str(m) for i in range(48, 52)) and 'addConditionalFormatRule' not in str(Q.dung_tab(True))
    ok &= {x['rule']['ranges'][0]['sheetId'] for x in m} == {212} and len({str(x['rule']['booleanRule']['format']['backgroundColor']) for x in m}) == 10
    ok &= Q.dung_tab()[0]['addSheet']['properties']['sheetId'] == 212 and 'addSheet' not in str(Q.dung_tab(True)) and {r[k].get('range', r[k].get('dimensions'))['sheetId'] for r in Q.chieu_cao(t) for k in r} == {212}
    return bool(ok)
CASES+=[('0','Quant B đủ loại kèo (Nam 28/12) – giá hợp lý từng nhóm, giá tốt nhất bốn nhà, khóa ở lượt chốt, chấm 10 loại, không đổi tier/R',_ca_quant_b2)]

def _ca_quant_b3():
    """Quant B 18 nhà (Nam 30/12): bỏ nhà để giá đứng im, hai số cùng đồng ý, một lượt mỗi trận, hết lượt thì không vào, cách cũ thành sổ ngầm."""
    import contextlib, datetime as dt, io, json, tempfile
    from pathlib import Path
    from rules import quant_b2 as B, quant_b3 as Q
    Z = lambda t: f'{t:%Y-%m-%dT%H:%M:%SZ}'
    dm = [dict(marketId=i, sportId=10, playerProp=False, marketName=t, period=p, handicap=h, outcomes=[dict(outcomeId=10 * i), dict(outcomeId=10 * i + 1)])
          for i, (t, p, h) in enumerate((('Asian Handicap', 'fulltime', -.5), ('Corners - Over Under Full Time', 'fulltime', 9.5), ('Both Teams To Score', 'fulltime', 0), ('Asian Handicap', 'p1', 0)), 1)]
    ok = len(Q.DANH_MUC) == 10 and set(Q.DANH_MUC.values()) == set(Q.LOAI) and len(Q.TEN) == 18 and set(Q.GOC) < set(Q.TEN)
    # luật chọn
    g = {b: dict(hc={'-0.5': [1.95, 1.95]}) for b in Q.GOC[:4]}
    c = lambda **k: [(x['mk'], x['side'], x['odds'], x['nha']) for x in Q.chon({**g, **k})]
    ok &= c(betano=dict(hc={'-0.5': [2.05, 1.8]})) == [('hc', 0, 2.05, 'Betano')] and c(betano=dict(hc={'-0.5': [2.03, 1.8]})) == [] and c(bet365=dict(hc={'-0.5': [2.05, 1.8]})) == []
    ok &= c(betano=dict(hc={'-0.5': [2.05, 1.8]}), pinnacle=dict(hc={'-0.5': [2.05, 1.85]})) == []         # Pinnacle không đồng ý
    ok &= c(betano=dict(hc={'-0.5': [2.6, 1.5]})) == [] and c(cmd368=dict(hc={'-0.5': [2.06, 1.85]})) == [('hc', 0, 2.06, 'CMD368')]
    ok &= Q.chon({b: g[b] for b in Q.GOC[1:4]} | dict(betano=dict(hc={'-0.5': [2.05, 1.8]}))) == [] and Q.chon({b: g[b] for b in Q.GOC[:2]} | dict(betano=dict(hc={'-0.5': [2.05, 1.8]}))) == []
    goc = dict(pinnacle=dict(cor={'9.5': [1.9, 1.9]}, chc={'0.0': [1.9, 1.9]}))
    ok &= [(k['mk'], k['side'], k['nha'], k['p']) for k in Q.chon(dict(goc, fonbet=dict(cor={'9.5': [1.8, 2.05]}), ladbrokes=dict(chc={'0.0': [2.05, 1.8]})))] == [('cor', 1, 'Fonbet', .5)]
    with tempfile.TemporaryDirectory() as thu, contextlib.redirect_stderr(io.StringIO()):
        kho, nay = Path(thu) / 'k', dt.datetime.now(dt.timezone.utc)
        kick, so_goi = Z(nay + dt.timedelta(minutes=30)), []
        def bk(gia, phut, **kw):
            return dict(bookmakerIsActive=True, suspended=False, markets={'1': dict(marketActive=True, outcomes={str(10 + j): dict(players={'0': dict(active=True, price=x, changedAt=Z(nay - dt.timedelta(minutes=phut)))}) for j, x in enumerate(gia)})}, **kw)
        gia = dict({b: bk((1.95, 1.95), 3) for b in Q.GOC[:4]}, betano=bk((2.06, 1.8), 5), dafabet=bk((2.3, 1.7), 200), unibet=dict(bk((2.4, 1.6), 1), suspended=True))
        def goi(d, **p):
            so_goi.append(d)
            return dm if d == 'markets' else dict(bookmakerOdds=gia) if d == 'odds' else dict(subscriptions=[dict(request_limit=250, request_count=244)])
        lich = lambda giai, moi=False: [dict(id='id1', nha='Hull', khach='Leeds', kick=kick)]
        lay = lambda k=kick, **kw: Q.soi('PL', 'Hull City', 'Leeds United', k, goi=goi, kho=kho, lich=lich, **kw)
        def loi(f):
            try: f()
            except RuntimeError as e: return str(e)
        ok &= 'hết lượt' in loi(lambda: lay(con=5)) and 'chưa tới giờ' in loi(lambda: lay(con=50, luc=nay - dt.timedelta(hours=2))) and 'odds' not in so_goi
        r, r2 = lay(), lay(con=0)                                        # lần sau đọc bản lưu, không tốn lượt
        ok &= r == r2 and so_goi.count('odds') == 1 and r['dung_im'] == ['Dafabet'] and [(k['odds'], k['nha']) for k in r['chon']] == [(2.06, 'Betano')] and 'Unibet' not in r['nha']
        ok &= Q.ma_keo(goi, kho) == {'1': ['hc', -.5, ['10', '11']], '2': ['cor', 9.5, ['20', '21']], '3': ['btts', .5, ['30', '31']]}
        # hồ sơ ngày: chỉ trận đã chốt, một trận lỗi không làm hỏng trận khác, không đổi trường nào khác
        o = lambda i, **kw: dict(dict(mk='hc', tab='PL', mid=f'PL{i}', lab='Hull City (Nhà) – Leeds United (Khách)', kick=kick, t='C', truoc_chot=None), **kw)
        tep, cu = Path(thu) / 'engine.json', Q.TU
        Q.TU = B.ngay_vn(kick)
        try:
            hs = [o(1), o(2, lab='X (Nhà) – Y (Khách)'), {k: v for k, v in o(3).items() if k != 'truoc_chot'}, o(4, mk='tot')]
            tep.write_text(json.dumps(hs), encoding='utf-8')
            def soi_(giai, nha, *a, **kw):
                if nha == 'X': raise RuntimeError('OddsPapi không có trận này')
                return r
            sau = Q.chay(tep, soi=soi_, con_luot=lambda: 100)
            ok &= [('qb3' in x) for x in sau] == [True, True, False, False] and [{k: v for k, v in x.items() if k != 'qb3'} for x in sau] == hs and json.loads(tep.read_text(encoding='utf-8')) == sau
            m = Q.muc_tin(sau, dict())
            ok &= 'Hull City -0,5 @2,06 Betano (giá hợp lý 2,00, chỉ vào khi giá từ 2,04)' in m[1] and 'Dafabet' in m[2] and 'X – Y (OddsPapi không có trận này)' in m[3] and 'cho-gia' in m[4] and m[5] == 'Sổ kèo 18 nhà tới nay: 0/150 kèo.'
            hong = Q.chay(tep, soi=lambda *a, **k: 1 / 0, con_luot=lambda: 1 / 0)
            ok &= hong[0]['qb3']['chon'] == r['chon'] and hong[1]['qb3']['loi'] == 'ZeroDivisionError'
            # sổ và tab: 18 nhà tính RR, cách cũ ghi ngầm, trận lỗi giá không tính
            az = 'H1 1–0 | FT 2–1 | Góc H1 5.0 | Góc FT 6–4 = 10'
            so = Q.noi({}, [dict(sau[0], az=az), dict(sau[1], az=az)], gia_dong=lambda r: [.52])
            k = so['PL1']['chon'][0]
            ok &= list(so) == ['PL1'] and (k['kq'], k['rr'], k['dong']) == ('Thắng', 1.06, .52) and Q.noi({}, [dict(sau[0], az=az)], gia_dong=lambda r: 1 / 0)['PL1']['chon'][0]['rr'] == 1.06
            res = Path(thu) / 'results'; res.mkdir()
            cu2 = dict(luc=Z(nay), chot=True, nha=['Pinnacle'], xet={}, chon=[dict(mk='hc', side=1, line=-.5, odds=2.0, nha='Stake', p=.52, pin=.52, ev=.04)])
            (res / 'engine_30-12.json').write_text(json.dumps([dict(sau[0], qb2=cu2), sau[1]]), encoding='utf-8'); (res / 'quant_b3.json').write_text(json.dumps(dict(keo=so)), encoding='utf-8')
            moi, B.MOI = B.MOI, Q.TU
            try:
                ok &= B.gom(res, Path(thu) / 'tab') == 2 and B.gom(res, Path(thu) / 'tab') == 0
                t = B.bang(B.doc_kho(Path(thu) / 'tab'), nay + dt.timedelta(hours=5))
            finally:
                B.MOI = moi
            dong = {t[f'A{i}']: [t[f'{c}{i}'] for c in 'EFL'] for i in range(48, 52)}
            ok &= t['A10'].startswith('Tất cả kèo T−20, 18 nhà') and [t[f'{c}10'] for c in 'DEG'] == ['1', '1', '+1,06R'] and [t[f'{c}13'] for c in 'DE'] == ['1', '0']
            ok &= [t[f'{c}16'] for c in 'BCE'] == ['1', '1', '+1,06R'] and dong['Cách cũ, ngầm'] == ['Leeds United +0,5', 'Stake', '—'] and any('chưa lấy được giá 18 nhà' in v[0] for v in dong.values())
        finally:
            Q.TU = cu
        # giá sát giờ: hai số lấy số xấu hơn, chỉ bản trước giờ đá 1 phút
        ls = lambda x: [dict(createdAt=Z(utc_ - dt.timedelta(minutes=9)), price=x, active=True), dict(createdAt=Z(utc_), price=9, active=True)]
        utc_ = B.utc(kick)
        his = lambda d, fixtureId, bookmakers: dict(bookmakers={b: dict(markets={'1': dict(outcomes={'10': dict(players={'0': ls(1.9 if b == 'pinnacle' else 1.8)}), '11': dict(players={'0': ls(1.9)})})}) for b in bookmakers.split(',')})
        ok &= Q.gia_dong(dict(fid='id1', kick=kick, chon=[dict(mk='hc', side=0, line=-.5, nha='Betano')]), his, kho) == [.5]
    ok &= B.ngay_vn('2026-12-30T19:30:00Z') == Q.TU == B.MOI and Q.muc_tin([dict(mk='hc', mid='1', kick='2026-12-30T10:00:00Z')]) == []
    return bool(ok)
CASES+=[('0','Quant B 18 nhà (Nam 30/12) – bỏ nhà để giá đứng im, Pinnacle và giá giữa cùng đồng ý, một lượt mỗi trận, hết lượt thì không vào, cách cũ ghi ngầm, không đổi tier/R',_ca_quant_b3)]

def _ca_gia_chay():
    """Giá chạy (Nam 28/12): ba dấu hiệu, chỉ chấp bàn từ 29/12, chỉ báo tier B trở lên, đếm tới 50 kèo; thiếu lịch sử giá không coi là đứng yên; không đổi trường khác."""
    import copy, json, tempfile
    from pathlib import Path
    from rules import gia_chay as C
    def keo(side,t='B',mk='hc',kick='2026-12-29T19:30:00Z',vang=(2,2)):
        ll=[dict(du_luc_luong=True,players=dict(out=[dict(name=str(i)) for i in range(n)])) if n is not None else dict(txt='') for n in vang]
        return dict(tab='PL',mid='PL1',row=600,time='02:30',lab='Hull City (Nhà) – Leeds United (Khách)',kick=kick,mk=mk,side=side,line=0.5,odds=1.9,t=t,luc_luong=ll,rdx=dict(r=1.0))
    gia=dict(nha_cai='bet365',mo=[2.10,3.40,3.40],nay=[1.75,3.60,4.75],suy=False)
    def chay(o,lay=lambda g,ds:{0:gia}):
        goc=copy.deepcopy(o); C.gan([o],lay); r=o.pop('gia_chay',None); ok=o==goc
        if r: o['gia_chay']=r
        return o if ok else {}
    nguoc=chay(keo(1)); ve=chay(keo(0))
    ok=nguoc['gia_chay']['chay']<-6 and ve['gia_chay']['chay']==-nguoc['gia_chay']['chay'] and C.tin(ve,'x') is None
    thung=chay(keo(1,vang=(1,3))); thieu=chay(keo(1,vang=(None,3))); yen=chay(keo(1),lambda g,ds:{0:dict(gia,nay=gia['mo'])})
    ok&=[C.nhom(o['gia_chay']) for o in (ve,nguoc,thung,thieu,yen)]==[1,2,3,2,0]
    ok&='ĐANG THỬ' in C.tin(nguoc,'x') and 'từ 2,10 thành 1,75' in C.tin(nguoc,'x') and 'thiếu tin lực lượng' in C.tin(thieu,'x') and C.tin(thung,'x') is None
    ok&=C.tin(chay(keo(1,t='C+')),'x') is None and 'gia_chay' in chay(keo(1,t='C+')) and 'gia_chay' not in chay(keo(1,mk='chc'))
    ok&='gia_chay' not in chay(keo(1,kick='2026-12-28T16:30:00Z')) and 'gia_chay' in chay(keo(1,kick='2026-12-28T17:30:00Z'))
    def hong(g,ds): raise OSError('mạng')
    with tempfile.TemporaryDirectory() as td:
        muc=lambda *ds: '\n'.join(C.muc_tin(ds,lambda o:'CỬA',td))
        ok&=all('Chưa kiểm được' in muc(chay(keo(1),f)) and C.tin(chay(keo(1),f),'x') is None for f in (hong,lambda g,ds:{}))
        m=muc(ve,nguoc,thung,chay(keo(1,t='C+')))
        ok&=[x.split(' • ')[0] for x in m.split('\n') if x.startswith('- ')]==['- Đáng xem','- Cẩn thận','- Đáng xem'] and 'Cẩn thận' in C.tin(nguoc,'x')
        ok&=[m.count(f'Dấu hiệu {n}') for n in (1,2,3)]==[1,1,1] and m.count('CỬA')==3 and '0/50' in m and 'Hull City thắng từ 3,40' not in m
        ok&='Không có kèo nào trùng' in muc(yen) and muc(chay(keo(1,t='C')))==''
    # một cửa thiếu lịch sử: suy từ hai cửa kia; thiếu hai cửa: không biết
    nay=[1.75,3.60,4.75]; mo=C.gia_mo([None,3.40,3.40],nay)
    ok&=abs(sum(1/x for x in mo)-sum(1/x for x in nay))<.005 and C.gia_mo([None,None,3.4],nay) is None and C.gia_mo([2.1,3.4,3.4],nay)==[2.1,3.4,3.4]
    def o_(nha,p,odd,oid): return f'<td data-odd="{odd}" data-pos="{p}"" data-bookie="{nha}"'+(f' data-oid="{oid}" data-bid="549"" data-bt="1"" data-sc="2"" data-hcp="E">' if oid else '>')
    def tai(duong,ref=''):
        if 'fixtures' in duong: return '<a href="/football/england/premier-league/hull-leeds/ABCD1234/" ><span>Hull</span> - <span>Leeds</span></a>'
        if 'archive' in duong: return json.dumps([dict(date='28.12. 10:00',odd=9.0),dict(date='20.12. 10:00',odd={'a':3.4,'b':3.4,'c':2.0,'d':3.5,'e':3.5}[duong.split('/')[1]])])
        return json.dumps(dict(odds=bang))
    ds=[('Hull City','Leeds United','2026-12-29T19:30:00Z')]
    bang=o_('bet365.us',1,1.75,'')+o_('bet365.us',0,3.6,'a')+o_('bet365.us',2,4.75,'b')
    r=C.lay_1x2('PL',ds,tai)[0]; ok&=r['suy'] and r['nha_cai']=='bet365' and r['mo'][1:]==[3.4,3.4] and r['nay']==nay
    bang=o_('bet365.us',1,1.75,'')+o_('bet365.us',0,3.6,'')+o_('bet365.us',2,4.75,'b')+''.join(o_('betmgm.us',p,x,i) for p,x,i in ((1,1.8,'c'),(0,3.5,'d'),(2,4.5,'e')))
    r=C.lay_1x2('PL',ds,tai)[0]; ok&=r['nha_cai']=='betmgm' and r['mo']==[2.0,3.5,3.5] and not r['suy']
    bang=bang[:bang.index('<td data-odd="1.8"')]; ok&=C.lay_1x2('PL',ds,tai)=={}
    with tempfile.TemporaryDirectory() as td:
        ghi=lambda ds: (Path(td)/'ket_qua_30-12.json').write_text(json.dumps(dict(ngay='2026-12-30',keo=ds)),encoding='utf-8')
        ghi([dict(nguoc,res='Thua'),dict(ve,res='Thắng',t='C'),dict(yen,res='Thắng')]); bc=C.bao_cao(thu_muc=td)
        ok&='không giải thích được | 1 kèo: 0–1, -1,00R | 0 kèo' in bc and 'VỀ PHÍA MÌNH | 0 kèo: chưa có kèo | 1 kèo: 1–0, +0,90R' in bc and 'Tới nay: 1/50' in bc and 'BÁO NAM' not in bc
        # đủ 50 kèo B trở lên thì báo, kèo thứ 51 không đổi số
        ghi([dict(ve,res='Thắng',row=600+i) for i in range(49)]+[dict(thung,res='Thua',row=649)]); du=C.tien_do(td)
        ghi([dict(ve,res='Thắng',row=600+i) for i in range(49)]+[dict(thung,res='Thua',row=649),dict(thung,res='Thua',row=650)])
        ok&='ĐỦ 50 KÈO TRÙNG, BÁO NAM' in du and 'dấu hiệu 3 0–1' in du and C.tien_do(td)==du
    return bool(ok)
CASES+=[('0','Giá chạy, ba dấu hiệu (ĐANG THỬ, Nam 28/12) – chấp bàn tier B trở lên từ 29/12, đủ 50 kèo thì báo, thiếu lịch sử giá không coi là đứng yên, không đổi tier/R',_ca_gia_chay)]

def _ca_loai_keo():
    """Phân loại kèo trước trận (Nam 29/12): đúng ngưỡng đã khóa, thiếu số thì không đoán, không đổi trường nào của kèo."""
    import copy
    from rules import loai_keo as L
    tran=lambda gf,ga,sf,sa,n=10: [dict(date=f'{i+1:02d}/12/2026',gf=gf,ga=ga,sotf=sf,sota=sa) for i in range(n)]
    def keo(mk='hc',side=0,ps=.5,pf=.5,mau=None,line=-0.5):
        return dict(tab='PL',mid='1',time='02:30',lab='A (Nhà) – B (Khách)',kick='2026-12-31T19:30:00Z',mk=mk,side=side,line=line,odds=1.95,t='B',ps=ps,pf=pf,mau_tran=mau or [tran(1,1,4,4)]*2)
    gia=lambda x: {'Pinnacle':{'hc':{-0.5:[1.95,1.95]}},'1xBet':{'hc':{-0.5:[x,1.85]}}}
    may=[tran(3,1,4,4),tran(1,1,4,4)]
    n=lambda o,g=None: L.xep(o,g)['nhan']
    ok=[n(keo(ps=x)) for x in (.65,.64)]==['bip','mu'] and n(keo(mau=may))=='may' and n(keo(mau=may,side=1))=='mu' and n(keo(ps=.7,mau=may))=='nang'
    ok&=n(keo('tot',0,mau=[tran(3,1,4,4)]*2,line=2.5))=='may' and n(keo('tot',1,mau=[tran(3,1,4,4)]*2,line=2.5))=='mu'
    ok&=n(keo(),gia(2.04))=='loi' and n(keo(),gia(2.03))=='mu' and n(keo(ps=.7),gia(2.04))=='bip' and n(keo(),gia(2.6))=='mu' and n(keo(line=-0.75),gia(2.04))=='mu'
    ok&=n(keo(mau=[tran(1,1,4,4,7)]*2))=='thieu' and n(keo(ps=None))=='thieu' and n(keo(pf=.65))=='thieu' and n(keo('cor',line=9.5))=='chua_do'
    o=keo(ps=.7); goc=copy.deepcopy(o); r=L.soi([o],lambda g,ds:([gia(2.04)],[]))[0][1]; s=L.dong(o,r,'A -0,5')
    ok&=o==goc and s.startswith('NGHI BỊP') and 'phong độ 70%, giá lúc phân tích 50,0%' in s and 'giá Pinnacle hiện tại 50,0%' in s and 'cần giá từ 2,04' in s
    ok&=L.phong_do(keo(line=-0.25,ps=.4,mau=[tran(1,1,4,4),tran(2,1,4,4)]))==0 and L.phong_do(keo(line=0.25,ps=.4,mau=[tran(1,1,4,4),tran(2,1,4,4)]))==.5 and n(dict(keo(line=0.25),mau_tran=None))=='thieu'
    def hong(g,ds): raise OSError('mạng')
    import contextlib,io
    with contextlib.redirect_stderr(io.StringIO()): ok&=L.soi([keo()],hong)[0][1]['nhan']=='mu'
    return bool(ok)
CASES+=[('0','Phân loại kèo trước trận (ĐANG THỬ, Nam 29/12) – ngưỡng khóa, thiếu số thì không đoán, không đổi tier/R',_ca_loai_keo)]

def _ca_do_qc():
    """Đo theo góp ý QC (Nam 29/12): điểm sai số theo phần tiền, EV khi giá tụt, mốc phần tư đếm theo tiền thu về; chỉ đọc."""
    import copy
    from rules import do_qc as Q
    o=dict(ngay='2026-12-29',mk='hc',t='B',side=0,line=0.25,odds=2.0,ps=.25,pf=.5,ev=.06,res='Thắng nửa',
           mau_tran=[[dict(gf=1,ga=1)],[dict(gf=2,ga=1)]])
    goc=copy.deepcopy(o)
    ok=abs(Q.diem(o,.6)-.08)<1e-9 and Q.diem(dict(o,res='Hoàn'),.6)==0 and abs(Q.diem(dict(o,res='Thua'),.6)-.36)<1e-9
    ok&=abs(Q.hon_gia([o])[0]-1000*((1-.53)**2-.25))<1e-6
    ok&=Q.giu_ev(o,.01,.05) and not Q.giu_ev(o,.03,.05) and Q.giu_ev(o,.03,.02)
    ok&=abs(Q.phong_do_tien(o)-(.75+0)/2)<1e-9 and abs(Q.ev_moc(o)-(.06+.15*.125*2))<1e-9      # hòa: thắng nửa; đội kia thắng 1 bàn: thua
    ok&=Q.phong_do_tien(dict(o,line=0.5)) is None and Q.phong_do_tien(dict(o,ps=.4)) is None and Q.phong_do_tien(dict(o,mau_tran=None)) is None
    return bool(ok and o==goc and 'Mốc' not in Q.bao_cao([o]).split('3.')[0])
CASES+=[('0','Đo theo góp ý QC (Nam 29/12) – điểm sai số theo phần tiền, giá tụt, mốc phần tư, không đổi hồ sơ',_ca_do_qc)]

def _ca_gia_toi_thieu():
    """Giá tối thiểu (Nam 29/12): chỉ chấp bàn, Tài/Xỉu từ 30/12, chỉ hiện tier B trở lên, đếm 150 trận một lần, mất giá thì không coi là chưa đủ, không đổi trường khác."""
    import copy, json, tempfile
    from pathlib import Path
    from khuon import nguon as NG
    from rules import gia_toi_thieu as G, quant_b2 as Q
    def keo(mid='1',t='B',mk='hc',kick='2026-12-30T19:30:00Z',**k):
        return dict(dict(tab='PL',mid=mid,row=600,time='02:30',lab='A (Nhà) – B (Khách)',kick=kick,mk=mk,side=0,line=-0.5,odds=1.95,pf=.5,t=t),**k)
    bang=lambda x,tuoi=60: {'1':({'Pinnacle':{'hc':{-0.5:[1.95,1.95]},'tot':{-0.5:[1.95,1.95]}},'1xBet':{'hc':{-0.5:[x,1.85]}}},tuoi)}
    def chay(o,b):
        goc=copy.deepcopy(o); G.gan([o],b); r=o.pop('gia_tt',None); ok=o==goc
        if r: o['gia_tt']=r
        return o if ok else {}
    du,thieu=chay(keo(),bang(2.04)),chay(keo(),bang(2.03))
    ok=du['gia_tt']['dat'] is True and thieu['gia_tt']['dat'] is False and du['gia_tt']['min']==2.04
    ok&=all(x in G.tin(du,'x') for x in ('ĐANG THỬ','vào từ 2,04','1xBet → ĐỦ GIÁ')) and 'CHƯA ĐỦ GIÁ' in G.tin(thieu,'x') and 'cũ 6 phút' in G.tin(chay(keo(),bang(2.04,310)),'x')
    ok&=G.tin(chay(keo(t='C+'),bang(2.04)),'x') is None and 'gia_tt' in chay(keo(t='C'),bang(2.04))
    ok&=not any('gia_tt' in chay(o,bang(2.04)) for o in (keo(mk='cor'),keo(odds=None),keo(pf=None),keo(kick='2026-12-29T16:00:00Z'))) and 'gia_tt' in chay(keo(kick='2026-12-29T17:30:00Z'),bang(2.04))
    mat=chay(keo(),{}); nam=chay(keo(odds_sources=dict(selected=NG.USER)),bang(2.04))
    ok&=mat['gia_tt']['dat'] is None and 'chưa so được' in G.tin(mat,'x') and nam['gia_tt']['gia']==1.95 and nam['gia_tt']['dat'] is False
    hs=[keo(mk='hc')]; goc=Q.quet
    try:                                                                    # nối qua quant_b2: lỗi mạng không làm hỏng lượt, vẫn có mức tối thiểu
        def hong(*a,**k): raise OSError('mạng')
        import contextlib,io
        Q.quet=hong
        with contextlib.redirect_stderr(io.StringIO()): Q.gan(hs)
    finally: Q.quet=goc
    ok&=hs[0]['gia_tt']['min']==2.04 and hs[0]['gia_tt']['dat'] is None
    with tempfile.TemporaryDirectory() as td:
        def ghi(n):
            ds=[dict(chay(keo(),bang(2.04 if i%2 else 2.0)),mid=str(i),kick=f'2027-01-{1+i//24:02d}T{i%24:02d}:00:00Z',res='Thắng' if i<150 else 'Thua') for i in range(n)]
            (Path(td)/'ket_qua_01-01.json').write_text(json.dumps(dict(ngay='2027-01-01',keo=ds+[dict(mat,mid='z',res='Thua')])),encoding='utf-8')
            return G.tien_do(td)
        ok&='149/150 trận' in ghi(149) and 'BÁO NAM' not in ghi(149)
        m=ghi(160)
        ok&='ĐỦ 150 TRẬN GIÁ TỐI THIỂU, BÁO NAM' in m and '75 kèo: 75–0, +78,00R' in m and '–10' not in m and '| Thiếu số liệu |' in m
        G.ghi_csv(G._ket_qua(td)[0],Path(td)/'x.csv'); ok&=len((Path(td)/'x.csv').read_text(encoding='utf-8-sig').strip().splitlines())==151
    return bool(ok)
def _ca_nhan_nghi():
    """Cảnh báo nghi bịp, nghi ăn may (Nam 29/12 16:38): từ trận 30/12, chỉ hiện tier B trở lên, Tài/Xỉu mượn mẫu của dòng chấp bàn, không đổi trường khác."""
    import copy
    from rules import loai_keo as L
    tran=lambda gf,ga,sf,sa,n=10: [dict(date=f'{i+1:02d}/12/2026',gf=gf,ga=ga,sotf=sf,sota=sa) for i in range(n)]
    def keo(mk='hc',ps=.5,mau=None,t='B',kick='2026-12-30T19:30:00Z',side=0,line=-0.5):
        return dict(tab='PL',row=600,mid='1',time='02:30',lab='A (Nhà) – B (Khách)',kick=kick,mk=mk,side=side,line=line,odds=1.95,t=t,ps=ps,pf=.5,mau_tran=mau)
    def chay(*ds):
        goc=copy.deepcopy(list(ds)); L.gan(ds); r=[o.pop('loai_keo',None) for o in ds]; ok=list(ds)==goc
        for o,x in zip(ds,r):
            if x: o['loai_keo']=x
        return ds if ok else [{}]*len(ds)
    thuong,may=[tran(1,1,4,4)]*2,[tran(3,1,4,4),tran(1,1,4,4)]
    t=lambda *a,**k: L.tin(chay(keo(*a,**k))[0],'x')
    ok='NGHI BỊP' in t(ps=.7,mau=thuong) and 'phong độ ăn kèo 70%, giá nhà cái chỉ cho 50%' in t(ps=.7,mau=thuong) and 'ĐANG THỬ' in t(ps=.7,mau=thuong)
    ok&='NGHI ĂN MAY' in t(mau=may) and 'NGHI NẶNG' in t(ps=.7,mau=may) and t(mau=thuong) is None and t(ps=.7,mau=thuong,t='C+') is None
    ok&=t(ps=.7,mau=thuong,kick='2026-12-29T16:00:00Z') is None and chay(keo(ps=.7,mau=thuong,t='C'))[0]['loai_keo']['nhan']=='bip'
    hc,tot=chay(keo(mau=[tran(3,1,4,4)]*2),keo('tot',line=2.5))
    ok&=tot['loai_keo']['nhan']=='may' and 'mau_tran' in tot and tot['mau_tran'] is None and 'nhiều hơn mức cú sút' in L.tin(tot,'x')
    return bool(ok)
CASES+=[('0','Cảnh báo nghi bịp, nghi ăn may (ĐANG THỬ, Nam 29/12) – chỉ tier B trở lên từ 30/12, không đổi tier/R',_ca_nhan_nghi)]
def _ca_r_thu():
    """R thử (Nam 29/12 16:49–16:53): ghi thẳng GIẢM còn mấy R hay GIỮ mấy R kèm lý do, không bỏ kèo, không đổi trường khác, trần đêm không nhìn trước, đếm 150 trận một lần."""
    import copy, json, tempfile
    from pathlib import Path
    from rules import nhan_r as N
    def keo(mid='1',t='B',mk='tot',kick='2026-12-30T19:30:00Z',r=1.2,**k):
        return dict(dict(tab='PL',mid=mid,row=600,time='02:30',lab='A (Nhà) – B (Khách)',kick=kick,mk=mk,side=0,line=3.0,odds=1.92,pf=.5,pm=.55,psa=.55,ev=.06,t=t,steps=[],rdx=dict(r=r)),**k)
    def chay(td,o):
        goc=copy.deepcopy(o); N.gan([o],td); m=o.pop('nhan_r',None); ok=o==goc
        if m: o['nhan_r']=m
        return o if ok else {}
    with tempfile.TemporaryDirectory() as td:
        ha=[['27','đội hình PHẢN BÁC: X',None]]
        xau=chay(td,keo(pm=.45,steps=ha,truoc_chot=dict(side=0,line=3.0,odds=1.8)))
        s=N.tin(xau,'Tài 3')
        ok=all(x in s for x in ('ĐANG THỬ','GIẢM còn 0,6R (R đề xuất 1,2R)','máy tính chỉ 45%, thấp hơn mức 50% của giá','giá chạy ngược mình từ 1,80 lên 1,92','đội hình bất lợi')) and 'ỔN' not in s.upper().replace('KHÔNG','')
        giu=chay(td,keo()); ok&='GIỮ 1,2R' in N.tin(giu,'x') and 'Điểm tốt' in N.tin(giu,'x')
        ok&='tối đa 2R' in N.tin(chay(td,keo(r=2.6)),'x') and chay(td,keo(r=2.6))['nhan_r']['r']==2.0
        ok&=chay(td,keo(t='C',r=.1,pm=.4,steps=ha))['nhan_r']['r']==.1 and N.tin(chay(td,keo(t='C',r=.4,pm=.4,steps=ha)),'x') is None
        c=[chay(td,keo(t='C',r=.4,pm=.4,steps=ha)),chay(td,keo(t='C+',r=.4))]; d=N.tin_c(c,lambda o:'x'); ok&=len(d)==2 and 'giảm 1/2 kèo' in d[0] and 'GIẢM còn 0,2R' in d[1]
        ok&=not any('nhan_r' in chay(td,o) for o in (keo(mk='card'),keo(r=0),keo(odds=None),keo(kick='2026-12-29T16:00:00Z'))) and 'nhan_r' in chay(td,keo(kick='2026-12-29T17:30:00Z'))
        ok&=chay(td,keo(truoc_chot=dict(side=0,line=2.5,odds=1.5)))['nhan_r']['d']['D2']==0           # khác mốc thì không so giá
        ds=[dict(o=keo(mid=str(i),r=2.0,kick=f'2026-12-30T{g}:00:00Z'),nhan=n,r=2.0,lai=1.0,d={}) for i,(g,n) in enumerate([('17','thường')]*4+[('19','ổn')]*3+[('19','chưa ổn')])]
        N.dat_r(ds); ok&=[x['R']['DEM'] for x in ds]==[2.0]*4+[2.0]*3+[1.0] and all(x['R']['NAY']==2.0 for x in ds)
        def ghi(n,dao=0):                                                          # nhãn đã khóa lúc chốt thì sổ dùng đúng bản đó
            v=[dict(xau if i%2 else giu,mid=str(i),kick=f'2027-01-{1+i//24:02d}T{i%24:02d}:00:00Z',res='Thua' if (i+dao)%2 else 'Thắng') for i in range(n)]
            (Path(td)/'ket_qua_01-01.json').write_text(json.dumps(dict(ngay='2027-01-01',keo=v)),encoding='utf-8')
            return N.tien_do(td)
        ok&='149/150 trận' in ghi(149) and 'BÁO NAM' not in ghi(149)
        m=ghi(160); ok&='ĐỦ 150 TRẬN R THỬ, BÁO NAM' in m and '75 kèo: 0–75, -75,0R' in m and 'GIẢM R kèo nhiều điểm xấu: ĐẠT' in m and 'nhiều điểm tốt: ĐẠT' in m
        m=ghi(160,1); ok&='điểm xấu: CHƯA ĐẠT' in m and 'điểm tốt: CHƯA ĐẠT' in m
        N.ghi_csv(N.doc(td)[0],Path(td)/'x.csv'); ok&=len((Path(td)/'x.csv').read_text(encoding='utf-8-sig').strip().splitlines())==151
    return bool(ok)
CASES+=[('0','R thử (ĐANG THỬ, Nam 29/12) – ghi thẳng giảm hay giữ mấy R kèm lý do, không bỏ kèo, đếm 150 trận một lần, không đổi tier/R',_ca_r_thu)]
CASES+=[('0','Giá tối thiểu (ĐANG THỬ, Nam 29/12) – mức vào = giá hợp lý +2%, chỉ hiện tier B trở lên, đếm 150 trận một lần, không đổi tier/R',_ca_gia_toi_thieu)]


def _ca_bien_dong():
    """Nam 30/12: đo giá chạy ảnh hưởng tới kèo; đúng cửa, đúng mốc, cùng nhà; chỉ theo dõi, lỗi không hỏng lượt, đếm 150 trận một lần."""
    import copy, json, os, tempfile
    from datetime import datetime, timedelta, timezone
    from pathlib import Path
    from rules import bien_dong as B
    g = lambda *x: {n: {'hc': {'-0.5': list(v)}} for n, v in zip(('Pinnacle', '1xBet', 'Stake'), x)}
    cu, moi = g((2.0, 1.9), (2.0, 1.9), (2.0, 1.9)), g((1.8, 2.1), (1.85, 2.05), (2.02, 1.88))
    k = dict(mk='hc', line=-.5, side=0)
    d, n = B.dich(cu, moi, k), B.dich(cu, moi, dict(k, side=1))
    ok = d[1:] == (2, 3) and 3 < d[0] < 5 and n[0] == -d[0] and n[1:] == (2, 3) and B.dich(cu, moi, dict(k, line=-.75)) is None
    ok &= [B.huong(x) for x in (1.49, -1.49, 1.5, -1.5)] == ['yen', 'yen', 've', 'nguoc']
    keo = lambda i=1, kick='2027-01-02T19:30:00Z', t='B', **o: dict(dict(mk='hc', mid=f'm{i}', tab='PL', lab='Fulham (Nhà) – Arsenal (Khách)', kick=kick, t=t, side=0, line=-.5, odds=1.9, rdx={'r': 1.0}), **o)
    with tempfile.TemporaryDirectory() as td:
        kho, o = Path(td), keo()
        goc = copy.deepcopy(o)
        B.giu([o], {'m1': (moi, 5)}, 'chot', kho); ok &= o == goc and 'chưa so được' in '\n'.join(B.muc_tin([o], {}))       # chưa có giá lúc phân tích
        (kho / 'anh/m1.json').unlink(); B.giu([o], {'m1': (cu, 5)}, 'phan_tich', kho); ok &= o == goc
        B.giu([o], {'m1': (moi, 5)}, 'chot', kho); B.giu([o], {'m1': (moi, 5)}, 'chot', kho)                              # chốt lại vẫn so với lúc phân tích
        m = '\n'.join(B.muc_tin([o], {})); bd = o.pop('bd')
        ok &= o == goc and bd['chay'] == d[0] and m.startswith('BIẾN ĐỘNG GIÁ • CHẠY THỬ') and 'chạy về phía mình' in m
        ok &= '2/3 nhà' in m and '0/150 trận' in m and len(json.loads((kho / 'anh/m1.json').read_text(encoding='utf-8'))) == 3
        c = keo(t='C', bd=dict(chay=-3.4, cung=3, nha=3, tu='2027-01-02T09:00:00Z'))
        ok &= 'chạy ngược mình 3,4 điểm' in '\n'.join(B.muc_tin([c], {})) and 'Fulham –' not in '\n'.join(B.muc_tin([dict(c, rdx={'r': 0})], {}))
        B.giu([o], {}, 'chot', kho); B.giu([o], {'m1': None}, 'chot', kho); ok &= o == goc                                 # lỗi lấy giá không văng ra
        x = keo(2, '2026-12-29T19:30:00Z'); B.giu([x], {'m2': (cu, 5)}, 'phan_tich', kho); ok &= not (kho / 'anh/m2.json').exists() and B.muc_tin([x]) == []
        ok &= B.ma_keo(lambda *_: [dict(marketId=i, sportId=10, playerProp=False, period=p, marketName=t, handicap=h, outcomes=[dict(outcomeId=i), dict(outcomeId=i + 1)])
                                   for i, p, t, h in ((1, 'fulltime', 'Asian Handicap', -.5), (3, 'fulltime', 'Over Under Full Time', 2.5), (5, 'p1', 'Asian Handicap', 0))], kho) == {'1': ['hc', -.5, ['1', '2']], '3': ['tot', 2.5, ['3', '4']]}
    # một trận dựng sẵn: giá chạy trước trận, đội khách ghi bàn phút 20 (mốc chấp trong trận tính lại từ tỉ số), giá nhảy phút 60 không có việc gì
    da = datetime(2027, 1, 2, 19, 30, tzinfo=timezone.utc)
    luc = lambda p: f'{da + timedelta(minutes=p):%Y-%m-%dT%H:%M:%S.000Z}'
    gia = lambda ds, c: {'players': {'0': [dict(createdAt=luc(p), price=v[c] if v else 0, active=bool(v)) for p, v in ds]}}
    cho = lambda ds: {'outcomes': {'1': gia(ds, 0), '2': gia(ds, 1)}}
    tho = {b: {'markets': {'a': cho([(-2000, (2.0, 2.0)), (-65, (1.8, 2.25)), (-30, (1.8, 2.25)), (21, None)]), 'b': cho([(1, (6, 1.12)), (22, (3.0, 1.5)), (74, (2.4, 1.71))])}} for b in ('pinnacle', 'sbobet', 'singbet')}
    ma = {'a': ['hc', -.5, ['1', '2']], 'b': ['hc', -1.5, ['1', '2']]}
    gio = lambda p: f'{da + timedelta(minutes=p + 60):%d.%m.%Y %H:%M:%S}'                                                 # giờ địa phương nhanh hơn 1 tiếng
    tran = dict(header=dict(status=dict(utcTime=luc(0), halfs=dict(firstHalfStarted=gio(1), secondHalfStarted=gio(62), secondHalfEnded=gio(110)))),
                content=dict(matchFacts=dict(events=dict(events=[dict(type='Goal', time=20, isHome=False), dict(type='Card', card='Yellow', time=30, isHome=True)]))))
    r = B.nhat_ky([keo(res='Thua')], tho, ma, tran); q = r['keo'][0]
    ok &= q['q180'] == .5 and abs(q['q20'] - .5556) < 1e-4 and q['chay3'] == 5.56 and q['chay24'] == 5.56 and q['cuoi'] == 0
    ok &= [(x['phut'], x['mk']) for x in r['truoc']] == [(-66, 'hc')] and len(r['viec']) == 1 and r['viec'][0]['hc'] == round(100 * (1.5 / 4.5 - 2.25 / 4.05), 1)
    ok &= q['sau'] == [[20, .3333]] and [(x['phut'], x['line']) for x in r['la']] == [(57, -1.5)]
    im = dict(tho, cmd368={'markets': {'a': cho([(-2000, (2.0, 2.0)), (-300, (3.0, 1.5))])}})                          # một nhà đứng giá từ T−300 không được kéo lệch số
    G = B.Gia(im, ma, da.timestamp()); ok &= 'cmd368' in G.nha(('hc', -.5), da.timestamp() - 7200) and 'cmd368' not in G.nha(('hc', -.5), da.timestamp() - 1200)
    ok &= B.nhat_ky([keo(res='Thua')], im, ma, tran)['keo'][0]['chay3'] == 5.56
    dong = keo(res='Thua'); lap = lambda giai, ds: r
    so = B.noi({}, [dong, keo(3, '2026-12-29T19:30:00Z', res='Thua')], lap); ok &= list(so) == ['m1'] and 'không rõ lý do (phút 57)' in '\n'.join(B.cua_ngay(so, '2027-01-03'))
    def hong(*_): raise ValueError('x')
    ok &= B.noi({}, [dong], hong) == {} and B.noi(dict(so), [dong], hong) == so                                            # lỗi thì để lần chấm sau, đã có thì khóa
    nhieu = {f'm{i}': dict(so['m1'], lab=f'A{i} – B', kick='2027-01-02T19:30:00Z') for i in range(160)}
    ok &= 'ĐỦ 150 TRẬN BIẾN ĐỘNG GIÁ, BÁO NAM' in B.tien_do(nhieu) and '| 3 tiếng: chạy về phía mình | 0–150, −150,0R | 0 kèo |' in B.tien_do(nhieu) and 'BÁO NAM' not in B.tien_do(dict(list(nhieu.items())[:149]))
    khoa, os.environ['ODDSPAPI_KEY'] = os.environ.get('ODDSPAPI_KEY'), ''
    try:
        B.goi('account'); ok = False
    except RuntimeError as exc:
        ok &= 'chưa có khóa' in str(exc)
    finally:
        os.environ.pop('ODDSPAPI_KEY')
        if khoa is not None: os.environ['ODDSPAPI_KEY'] = khoa
    return bool(ok)
CASES+=[('0','Biến động giá chạy thử (Nam 30/12) – đúng cửa đúng mốc cùng nhà, bàn thắng tính lại mốc chấp, đếm 150 trận một lần, không đổi tier/R',_ca_bien_dong)]



def _ca_pha_vo():
    """Phá vỡ giá (Nam 01/01/2027): chỉ ghi sổ sau trận, đúng cửa đúng mốc, bỏ giá chết, một kèo mỗi loại, đếm 150 kèo một lần, lỗi không hỏng lượt chấm."""
    import copy
    from rules import pha_vo as V
    pin = [([-1500, -65], [2.0, 1.8]), ([-1500, -65], [1.9, 2.1])]                                        # T−65 cửa 1 tăng từ 48,7% lên 53,8%
    nha = lambda *g: [([z for z, _ in x], [v for _, v in x]) for x in g]
    cham_gia = nha([(-1400, 2.0), (-80, 2.02), (-55, 1.8)], [(-1400, 1.85), (-55, 2.0)])
    x = V.keo_pha_vo({-.5: {'pinnacle': pin, '1xbet': cham_gia}})
    ok = x['side'] == 0 and x['line'] == -.5 and x['odds'] == 2.02 and x['nha'] == '1xbet' and x['phut'] == -64 and x['ha'] and x['loi'] == x['dong'] == round(100 * (2.02 * 2.1 / 3.9 - 1), 2)
    dao = {.5: {n: d[::-1] for n, d in {'pinnacle': pin, '1xbet': cham_gia}.items()}}
    ok &= V.keo_pha_vo(dao)['side'] == 1                                                                  # đảo cửa thì chọn cửa kia
    chet = nha([(-1400, 2.0), (-200, 2.02)], [(-1400, 1.85)])
    khoa = nha([(-1400, 2.0), (-80, 2.02), (-66, None)], [(-1400, 1.85)])
    ok &= all(V.keo_pha_vo({-.5: {'pinnacle': pin, 'stake': g}}) is None for g in (chet, khoa))            # giá đứng quá 60 phút, giá đang khóa
    ok &= V.keo_pha_vo({-.5: {'pinnacle': pin, 'bet365': cham_gia}}) is None and V.keo_pha_vo({-.5: {'1xbet': cham_gia}}) is None
    yen = [([-1500, -65], [2.0, 1.96]), ([-1500, -65], [1.9, 1.94])]
    ok &= V.keo_pha_vo({-.5: {'pinnacle': yen, '1xbet': cham_gia}}) is None                               # dịch dưới 1,5 điểm
    ok &= [V.cham('hc', -.75, 0, (1, 0)), V.cham('hc', -.75, 1, (1, 0)), V.cham('tot', 2.5, 0, (1, 1)), V.cham('hc', 0, 0, (1, 1)), V.cham('hc', .25, 0, (0, 0))] == [.5, -.5, -1, 0, .5]
    ok &= V.lai(.5, 2.0) == .5 and V.lai(-.5, 2.0) == -.5
    gia = lambda qs: {-.5: {'pinnacle': [([-1500 + 100 * i for i in range(len(qs))], [100 / q for q in qs]), ([-1500 + 100 * i for i in range(len(qs))], [100 / (100 - q) for q in qs])]}}
    len_, xuong = [50, 53, 51, 55, 53, 56], [50, 47, 49, 45, 47, 44]
    ok &= [V.cau_truc(gia(len_), -.5, 0), V.cau_truc(gia(len_), -.5, 1), V.cau_truc(gia(xuong), -.5, 0), V.cau_truc(gia([50, 50.5]), -.5, 0), V.cau_truc(gia(len_), -1.5, 0)] == [1, -1, -1, 0, None]   # hai đỉnh, hai đáy cao dần hay thấp dần
    ma = {'a': ['hc', -.5, ['1', '2']], 'b': ['cor', 9.5, ['1', '2']]}
    p = lambda *g: {'players': {'0': [dict(createdAt=t, price=v, active=bool(v)) for t, v in g]}}
    tho = {'pinnacle': {'markets': {k: {'outcomes': {'1': p(('2027-01-02T18:30:00.000Z', 1.9), ('2027-01-02T19:40:00.000Z', 1.2)), '2': p(('2027-01-02T18:30:00.000Z', 2.0))}} for k in 'ab'}}}
    ok &= V.doc_gia(tho, ma, '2027-01-02T19:30:00Z') == {'hc': {-.5: {'pinnacle': [([-60.0], [1.9]), ([-60.0], [2.0])]}}}
    o = dict(mk='hc', mid='m1', tab='PL', lab='Fulham (Nhà) – Arsenal (Khách)', kick='2027-01-02T19:30:00Z', t='B', side=0, line=-.5, odds=1.9, res='Thắng', rdx={'r': 1.0})
    goc = copy.deepcopy(o)
    r = V.mot_tran([o], {'hc': {-.5: {'pinnacle': pin, '1xbet': cham_gia}}}, (2, 0))
    ok &= o == goc and r['giay'][0]['lai'] == 1.02 and r['may'][0]['ct'] == 0
    so = V.noi({}, [o, dict(o, mid='m2', kick='2027-01-01T10:00:00Z')], lambda *_: r); ok &= list(so) == ['m1']

    def hong(*_): raise ValueError('x')
    ok &= V.noi({}, [o], hong) == {} and V.noi(dict(so), [o], hong) == so
    nhieu = lambda n, lai: {f'm{i}': dict(so['m1'], lab=f'A{i}', giay=[dict(r['giay'][0], lai=lai)]) for i in range(n)}
    ok &= '149/150' in V.tien_do(nhieu(149, 1.0)) and 'BÁO NAM' not in V.tien_do(nhieu(149, 1.0))
    ok &= 'ĐỦ 150 KÈO PHÁ VỠ GIÁ, BÁO NAM' in V.tien_do(nhieu(160, 1.0)) and '\nĐẠT' in V.tien_do(nhieu(160, 1.0)) and 'CHƯA ĐẠT' in V.tien_do(nhieu(160, -1.0))
    return bool(ok)
CASES+=[('0','Phá vỡ giá chạy thử (Nam 01/01/2027) – chỉ ghi sổ sau trận, đúng cửa đúng mốc, bỏ giá chết, đếm 150 kèo một lần, không đổi tier/R',_ca_pha_vo)]


def _ca_duong_gia():
    """Đường giá trong tin chốt (Nam 01/01/2027 01:07, 01:09): đủ mọi kèo tier B trở lên, đúng chiều theo cửa, đúng giờ Trung Âu, không đổi trường khác, lỗi mạng không hỏng lượt chốt."""
    import copy, datetime as dt, json, tempfile
    from pathlib import Path
    from rules import pha_vo as V
    kick, nay = '2027-01-02T19:30:00Z', V.utc('2027-01-02T19:10:00Z').timestamp()
    td = lambda moc, pos, gia, gio: f'<td data-odd="{gia}" data-created="02,01,2027,{gio}"" data-pos="{pos}"" data-bookie="bet365.us"data-oid="o{pos}" data-bid="549"" data-bt="5"" data-sc="2"" data-hcp="E-5-2-0-{moc}-0">'
    b = V.doc_bx(td('-0.5', 1, '1.80', '19,40') + td('-0.5', 2, '2.05', '19,40') + td('-1', 1, '2.4', '19,40'), 'bet365')
    ok = list(b) == [-.5]
    x = V.chuoi_bx(b[-.5][0], [dict(date='02.01. 19:35', odd='1.90'), dict(date='31.12. 20:30', odd='1.95')], V.utc(kick))
    ok &= x == ([-2880.0, -55.0, -50.0], [1.95, 1.90, 1.80])                                              # giờ Trung Âu trừ một tiếng, qua năm mới vẫn đúng ngày
    ve = [([-1500, -65], [2.0, 1.8]), ([-1500, -65], [1.9, 2.1])]
    r = V.xet_duong(ve, -20); ok &= (r['n'], r['phut'], r['nhay']) == ('ve', -65, 5.1) and V.xet_duong(ve[::-1], -20)['n'] == 'nguoc'
    ok &= V.xet_duong([([-1500, -65, -45], [2.0, 1.8, 2.0]), ([-1500, -65, -45], [1.9, 2.1, 1.9])], -20)['n'] == 'quay'
    ok &= V.xet_duong([([-1500], [2.0]), ([-1500], [1.9])], -20)['n'] == 'yen' and V.xet_duong([([-1500, -300], [2.0, 1.8]), ([-1500, -300], [1.9, 2.1])], -20)['troi']
    o = lambda **k: dict(dict(mk='hc', mid='m1', tab='PL', row=600, time='02:30', lab='Fulham (Nhà) – Arsenal (Khách)', kick=kick, t='B', side=0, line=-.5, odds=1.9), **k)
    ds = [o(), o(side=1, line=-.5), o(mk='hc_h1', line=-.25), o(mk='btts', line=.5), o(mk='cor', line=9.5, bd=dict(chay=-2.0, cung=3, nha=4, tu=kick)), o(t='C'), o(gia_tt=dict(min=1.98, gia=2.02, nha='1xBet', dat=True)), o(gia_tt=dict(min=1.98, gia=1.9, nha='1xBet', dat=False))]
    goc = copy.deepcopy(ds)
    V.gan(ds, lay=lambda v: {('m1', 'hc'): (-.5, ve)}, nay=nay)
    ok &= [{k: v for k, v in d.items() if k != 'duong_gia'} for d in ds] == goc
    m = V.tin(ds)
    dau = ('🟡 VỀ PHÍA MÌNH:', '🟠 NGƯỢC', '🟡 VỀ PHÍA MÌNH:', '⚪ CHƯA ĐO', '🟠 NGƯỢC', '🟢 VỀ PHÍA MÌNH, CÒN GIÁ', '🟡 VỀ PHÍA MÌNH, ĐÃ TRỄ GIÁ')
    ok &= len(m) == 7 and all(d in x and 'Nên làm: ' in x and 'ĐANG THỬ' in x for d, x in zip(dau, m)) and 'lúc 01:25' in m[0]
    with tempfile.TemporaryDirectory() as t:
        f = Path(t) / 'anh' / 'm1.json'; f.parent.mkdir()
        gia = lambda g: f.write_text(json.dumps([dict(luc=kick, luot='chot', gia={'Pinnacle': {'hc': {'-0.5': [1.8, 2.1]}}, '1xBet': {'hc': {'-0.5': [g, 1.85]}}, 'bet365': {'hc': {'-0.5': [2.5, 1.5]}}})]), encoding='utf-8')
        gia(2.0); ok &= V.gia_cham(ds[0], Path(t)) == (2.0, '1xBet', 1.9) and V.gia_cham(ds[1], Path(t)) == (2.0, '1xBet', 1.9)
        ok &= 'Còn nhà chậm giá: 1xBet trả 2,00, vào từ 1,90' in '\n'.join(V.muc_tin(ds[:1], {}, Path(t)))
        gia(1.85); ok &= 'là trễ' in '\n'.join(V.muc_tin(ds[:1], {}, Path(t)))

    def hong(*_): raise OSError
    e = [o()]; V.gan(e, lay=hong, nay=nay); ok &= e == [o()] and 'CHƯA ĐO ĐƯỢC' in V.tin(e)[0] and 'Chưa có lịch sử giá' in '\n'.join(V.muc_tin(e, {}))
    ma = (Path(V.__file__).parents[1] / 'khuon' / 'chot.py').read_text(encoding='utf-8')
    return ok and all(k in ma for k in ('PV.gan(EN)', 'PV.tin(EN)', 'PV.muc_tin(EN)')), f'{m[0]}'


CASES+=[('0','Đường giá trong tin chốt T−20 (Nam 01/01/2027) – mỗi kèo tier B trở lên một dòng nhãn, nghĩa, nên làm gì; không đổi tier/R',_ca_duong_gia)]


def _ca_do_day():
    """Nam 01/01/2027: độ dày giá; nhà đứng im không tính, dưới 4 nhà thì không xếp, chỉ cảnh báo tier B trở lên, đếm 150 trận một lần, không sửa kèo."""
    import copy, gzip, json, tempfile
    from pathlib import Path
    from rules import do_day as D
    kick, moc = '2027-01-02T19:30:00Z', '2027-01-02T19:05:00Z'
    nha = ('pinnacle', 'sbobet', 'singbet', 'stake', '1xbet')
    gia = lambda *g: {b: dict(luc='2027-01-02T19:00:00Z', hc={'-0.5': list(x)}, cor={'9.5': [1.9, 1.9]}) for b, x in zip(nha, g)}
    sat, xa = gia(*[(2.0, 1.9)] * 5), gia((2.0, 1.9), (2.1, 1.8), (1.9, 2.0), (2.15, 1.75), (1.85, 2.05))
    ok = D.phan_tan(sat, 'hc', -.5) == (0.0, 5) and 2 < D.phan_tan(xa, 'hc', -.5)[0] < 4 and D.phan_tan(xa, 'hc', -.75) is None
    ok &= D.phan_tan({b: v for b, v in sat.items() if b in nha[:3]}, 'hc', -.5) is None
    ok &= [D.nhom('hc', x) for x in (.55, .56, .81, .82)] == ['day', 'vua', 'vua', 'mong'] and all(a < b for a, b in D.NGUONG.values()) and 'card' not in D.NGUONG
    keo = lambda i=1, mk='hc', t='B', kick=kick, **o: dict(dict(mk=mk, mid=f'm{i}', tab='PL', row=600 + i, time='02:30', lab='Fulham (Nhà) – Arsenal (Khách)', kick=kick, t=t, side=0,
                                                              line=-.5 if mk == 'hc' else 9.5, odds=1.9, loai_keo={'nhan': 'bip'} if mk == 'hc' else None, qb3={'fid': f'f{i}'} if mk == 'hc' else None), **o)
    with tempfile.TemporaryDirectory() as td:
        kho = Path(td)
        def luu(i, g, luc=moc, ngay='2027-01-03'):
            f = kho / 'anh' / ngay / f'f{i}.json.gz'; f.parent.mkdir(parents=True, exist_ok=True); f.write_bytes(gzip.compress(json.dumps(dict(luc=luc, gia=g)).encode()))
        luu(1, xa); luu(2, sat); luu(3, xa, luc='2027-01-02T19:31:00Z')
        ds = [keo(), keo(mk='cor', t='C'), keo(2), keo(3), keo(4), keo(5, kick='2026-12-30T19:30:00Z')]
        goc = copy.deepcopy(ds); m = D.tin(ds, kho)
        ok &= ds == goc and len(m) == 4 and m[0].startswith('ĐỘ DÀY GIÁ (ĐANG THỬ, không đổi tier/R) PL601') and [next(x for x in ('ĐẸP MÀ MỎNG', 'DÀY (', 'CHƯA ĐO ĐƯỢC') if x in y) for y in m] == ['ĐẸP MÀ MỎNG', 'DÀY (', 'CHƯA ĐO ĐƯỢC', 'CHƯA ĐO ĐƯỢC']
        ok &= '🟠 MỎNG' in D.tin([keo(loai_keo=None)], kho)[0] and 'CHƯA ĐO ĐƯỢC' in D.tin([keo(), keo(mk='card')], kho)[1]
        phu = {b: dict(v, btts={'0.5': [1.9, 1.9]}) for b, v in sat.items()}; luu(6, phu); b_ = [keo(6), keo(6, mk='btts', line=.5)]
        ok &= '🟢 DÀY' in D.tin(b_, kho)[1] and 'chưa kiểm lãi lỗ' in D.tin(b_, kho)[1] and [o['mk'] for o, _ in D.soi(b_, kho)] == ['hc']   # loại phụ chỉ hiện nhãn, không vào sổ
        ok &= D.tin([keo(t='C')], kho) == [] and [r['nhom'] for _, r in D.soi(ds, kho)] == ['mong', 'day', 'day']            # có bản giá sau giờ đá, thiếu bản giá, trận trước đợt thử: bỏ
        luu(1, dict(xa, stake=dict(xa['stake'], luc='2027-01-02T17:00:00Z'), **{'1xbet': dict(xa['1xbet'], luc='2027-01-02T17:00:00Z')}))
        ok &= 'CHƯA ĐO ĐƯỢC' in D.tin(ds, kho)[0]                                                                             # hai nhà đứng im, còn ba nhà
        luu(1, xa)
        cham = [dict(o, res='Thua') for o in ds]
        so = D.noi({}, cham, kho); lai = D.noi(copy.deepcopy(so), [dict(o, res='Thắng') for o in ds], kho)
        ok &= so == lai and list(so) == ['m1', 'm2'] and [k['rr'] for k in so['m1']['keo']] == [-1.0, -1.0] and D.noi({}, ds, kho) == {}
        (kho / 'anh/2027-01-03/f1.json.gz').write_bytes(b'x'); ok &= D.tin(ds, kho) == []                                     # bản giá hỏng không làm hỏng lượt
    k_ = lambda nhom, rr: dict(mk='hc', t='B', nhom=nhom, rr=rr, dep=False)
    so = {f'm{i:03}': dict(lab=str(i), kick=kick, keo=[k_('mong', -1), k_('day', .9)] if i % 3 else [k_('mong', .9), k_('day', -1)]) for i in range(160)}
    ok &= 'BÁO NAM' not in D.tien_do(dict(list(so.items())[:149])) and '149/150' in D.tien_do(dict(list(so.items())[:149]))
    ok &= 'BÁO NAM' in D.tien_do(so) and '| Mỏng | 150 kèo' in D.tien_do(so) and '\nĐẠT:' in D.tien_do(so)
    nguoc = {i: dict(v, keo=[dict(k, nhom='day' if k['nhom'] == 'mong' else 'mong') for k in v['keo']]) for i, v in so.items()}
    ok &= 'KHÔNG ĐẠT' in D.tien_do(nguoc)
    return bool(ok)
CASES+=[('0','Độ dày giá chạy thử (Nam 01/01/2027) – đúng mốc, bỏ nhà đứng im, từ 4 nhà, mỗi kèo tier B trở lên một dòng rõ nghĩa, xét một lần ở 150 trận, không đổi tier/R',_ca_do_day)]

def _ca_so_ghi():
    """Nam 01/01/2027 01:09: mọi mục đang ghi sổ phải hiện ở tin chốt; đúng màu tốt xấu, không sửa hồ sơ, mục hỏng không làm hỏng khối."""
    import contextlib, copy, io
    from rules import so_ghi as S
    ok = [S.doi_dau(dict(h2h=x))[0] for x in ('Mục 31: H2H 7/9 (78%) • cùng sân', 'H2H 2/5 (40%)', 'H2H 4/8 (50%)', 'H2H 1/1 (100%)', None)] == ['🟢', '🔴', '🟡', '⚪', '⚪']
    ok &= [S.gia_tut(dict(mk='hc', odds=2.0, ev=e))[0] for e in (.09, .06, .03)] == ['🟢', '🟡', '🔴'] and S.gia_tut(dict(mk='card', odds=2.0, ev=.09)) is None
    ok &= [S.ly_gia(dict(nhan_gia={'nhan': n}))[0] for n in ('ổn định', 'có lô-gíc', 'nhiễu')] == ['🟢', '🟡', '🔴'] and S.ly_gia({}) is None
    ok &= S.kem_may(dict(mk='hc', an_may=dict(lech=-.7, co=False)))[0] == '🟢' and S.kem_may(dict(mk='hc', an_may=dict(lech=.7, co=True))) is None
    k = lambda ma, side: dict(ma=ma, mk='tot', side=side, line=2.5, ten='Tài/Xỉu bàn: ' + ('Xỉu' if side else 'Tài') + ' 2,5 bàn')
    so = [dict(mid='m1', keo=[k('K1', 0), k('K2', 1)], anti=dict(nguy_nhat='K1', vi_sao_chon='K1 dễ thua'))]
    o = dict(mid='m1', tab='J1', mk='tot', side=0, line=2.5, odds=2.0, ev=.09, t='B', time='17:00', lab='X (Nhà) – Y (Khách)', chot=True, kick='2027-01-02T10:00:00Z')
    ok &= S.anti_soi(o, so)[0] == '🔴' and 'Tài 2,5 bàn dễ thua' in S.anti_soi(o, so)[1] and S.anti_soi(dict(o, side=1), so)[0] == '🟢' and S.anti_soi(dict(o, line=3.0), so)[0] == '⚪'
    ds = [o, dict(o, t='C', mk='hc', line=0), dict(o, time='19:00', mid='m2'), dict(o, chot=False, mid='m3')]; goc = copy.deepcopy(ds)
    ra = S.bao(ds, '2027-01-02', ['17:00'], False, so)
    ok &= ds == goc and ra[0].startswith('MỤC GHI SỔ (ĐANG THỬ, không đổi tier/R): 1 kèo') and sum(x.startswith('KÈO ') for x in ra) == 1 and ra[-1] == '--- XONG MỤC GHI SỔ ---'
    ok &= all(x.strip()[0] in '🟢🟡🔴⚪' for x in ra[2:-1] if x.startswith('  '))
    with contextlib.redirect_stderr(io.StringIO()):
        ok &= any('⚪ Anti tìm lý do thua: chưa tính được' == x for x in S.dong_keo(o, [o], soi=[{}]))
    return bool(ok)
CASES+=[('0','Mục ghi sổ trong tin chốt (Nam 01/01/2027) – mỗi mục một dòng tốt hay xấu, chỉ kèo B trở lên của khung đã chốt, không sửa hồ sơ, mục hỏng thành ⚪',_ca_so_ghi)]

def _ca_the_keo():
    """Nam 01/01/2027 01:19: phần giống nhau gộp một chỗ, không bỏ mục nào, không sửa hồ sơ; mục lỗi không làm hỏng thẻ."""
    import contextlib, copy, io, tempfile
    from pathlib import Path
    from rules import the_keo as T
    o = dict(mid='m1', tab='J1', row=600, mk='hc', side=0, line=-.5, odds=1.90, ev=.09, pf=.5, t='B', time='17:00', lab='X (Nhà) – Y (Khách)', chot=True, kick='2027-01-02T10:00:00Z',
             truoc_chot=dict(t='C', side=0, line=-.5, odds=2.0), rdx=dict(r=1.5), nhan_r=dict(r=.8, n='chưa ổn', d=dict(D1=1, D2=1, D3=0, D4=0, D5=0, D6=0, D7=1), lk=[3, 1, 1.0], cl=[]),
             do_tin=dict(muc='CAO', n=52, thang=38, thua=14, rieng=False), loai_keo=dict(nhan='bip', f=.7), gia_tt=dict(min=2.0, gia=1.9, nha='Stake', dat=False, tuoi=10), bd=dict(chay=2.0, cung=3, nha=3, tu='2027-01-01T10:00:00Z'))
    ds = [o, dict(o, mid='m2', t='C'), dict(o, mid='m3', time='19:00'), dict(o, mid='m4', chot=False)]; goc = copy.deepcopy(ds)
    with tempfile.TemporaryDirectory() as td, contextlib.redirect_stderr(io.StringIO()):
        ra = T.bao(ds, '2027-01-02', ['17:00'], False, None, Path(td)); hong = T.bao([dict(o, do_tin={'n': 1}, gia_chay=5)], '2027-01-02', ['17:00'], False, None, Path(td))
    m = '\n'.join(ra)
    ok = ds == goc and ra[0].startswith('KÈO CHÍNH: 1 kèo A/B') and m.count('Lý do:') == 1 and '(C → B)' in m and ra[-1] == '--- XONG THẺ KÈO ---'
    ok &= all(f'**{n}:**' in m for n in T.NHOM) and m.count('giá chạy về phía mình') == 1 and '🔴 nghi bịp' in m and '🔴 chưa đủ giá' in m and '38 thắng 14 thua' in m and '⚪ độ dày giá' in m
    ok &= '👉 R thử: GIẢM còn 0,8R • nên lấy giá từ 2' in m and hong[-1] == ra[-1] and '⚪ thắng thua loại kèo' in '\n'.join(hong)
    gc = lambda chay, hon: T.huong_gia(dict(o, odds=2.1, bd=None, gia_chay=dict(chay=chay, hon=hon)))
    ok &= [(x[0], x[1].split(':')[0]) for x in (gc(-4, 3), gc(-4, 0), gc(4, 0))] == [('🟡', '**Đáng xem'), ('🔴', '**Cẩn thận'), ('🟡', '**Đáng xem')]
    ok &= T.huong_gia(dict(o, bd=dict(o['bd'], chay=-3.0)))[0] == '🟡' and T.huong_gia(dict(o, odds=2.1, bd=None))[0] == '🔴' and T.huong_gia({'mk': 'cor', 'side': 0, 'line': 9})[0] == '⚪'
    return bool(ok)
CASES+=[('0','Thẻ kèo trong tin chốt (Nam 01/01/2027) – phần giống nhau gộp theo nhóm, hướng giá chỉ nói một lần, chỉ kèo B trở lên của khung đã chốt, không sửa hồ sơ',_ca_the_keo)]

if __name__=='__main__':
    n,e=run(); print(f"{n} ca kiểm ý nghĩa –",'ĐẠT' if not e else 'LỖI'); [print(' -',x) for x in e]; sys.exit(bool(e))
