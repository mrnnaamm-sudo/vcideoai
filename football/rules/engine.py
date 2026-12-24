"""QUY CHUẨN CHUNG – BỘ MÁY CHẤM DUY NHẤT cho mọi giải (C1, EL, PL, LL, BL, J1 và giải mới).
Mọi tab phải chấm qua grade() + rank(); không giải nào được tự cài riêng quy tắc hay sửa tier bằng tay.
Thứ tự áp (cố định): mục 6 → mục 8 → mục 5/29 (thẻ) → mục 28 (góc) → mục 30(c) (chấp góc) → mục 14(8) → mục 14(8b) → mục 7/27 (tin lực lượng) → mục 9 (Ưu tiên/TOP).
Mỗi kèo trả về danh sách bước kiểm (steps) để đối chiếu: mục nào đã áp, kết quả, có đổi tier không."""
import sys,os,math
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from model import tier,tier_old
from corner_style import verdict_flags
from khuon.giai import BO_THE, GIAI, mau_tran_kick
from rules import cau_dao as CD
from rules import keo_mo_rong as MR
from rules import la_liga_44 as L44
from rules import r_de_xuat as RDX
DOWN={'A':'B','B':'C+','C+':'C','C':'C'}
ORD={'A':0,'B':1,'C+':2,'C':3}
RR_CHUNG=('hc','tot','cor','h1','chc')   # mục 29(b): thẻ tính RR riêng
NGAY_37_CHC='2026-12-23'   # mục 37(a) (Nam 22/12): chấp góc FT, XI khớp < 80% → C, không xét vắng ai
NGAY_45='2026-12-23'   # mục 45 (Nam 22/12): kèo rung giờ nghỉ thay 34(h) cho trận đá từ 23/12 giờ VN
NGAY_40='2026-12-22'   # mục 40 (Nam 21/12, review RR 4 tuần): áp cho trận đá từ 22/12 giờ VN


def ap40(b):
    """Mục 40: trận đá từ 22/12/2026 (giờ VN). Không có giờ đá → không áp (hồ sơ cũ/ca kiểm cũ)."""
    return _tu_ngay(b,NGAY_40)

def ap34h(b):
    """Mục 34(h) chỉ còn áp cho trận đá trước 23/12/2026 (giờ VN); từ đó thay bằng kèo rung mục 45."""
    return not _tu_ngay(b,NGAY_45)

def ap37_chc(b):
    """Mục 37(a), chấp góc FT: trận đá từ 23/12/2026 (giờ VN)."""
    return _tu_ngay(b,NGAY_37_CHC)

def _ngay_vn(b):
    """Ngày đá giờ VN 'YYYY-MM-DD'; không có giờ đá → None; giờ đá không đọc được → '9999'."""
    import datetime as _d
    k=b.get('kick')
    if not k:
        return None
    try:
        t=_d.datetime.fromisoformat(str(k).replace('Z','+00:00'))
    except ValueError:
        return '9999'
    if t.tzinfo is not None:
        t=t.astimezone(_d.timezone(_d.timedelta(hours=7)))
    return t.date().isoformat()

def _tu_ngay(b,ngay):
    return (_ngay_vn(b) or '')>=ngay

def pts5(R): return sum(3 if q['gf']>q['ga'] else (1 if q['gf']==q['ga'] else 0) for q in R[:5])
def goals5(R): return sum(q['gf'] for q in R[:5])

def trend5(mk,x,s,H,A):
    """Mục 14(8b): tỷ lệ thắng của CHÍNH kèo này trong 5 trận gần nhất mỗi đội (mẫu xếp mới → cũ)."""
    home_side=(s['side']==0)
    if mk in('hc','chc'):
        L0=x['line'] if home_side else -x['line']
        def v(q,mine):
            if mk=='chc' and q.get('cf') is None: return None
            m=(q['gf']-q['ga']) if mk=='hc' else (q['cf']-q['ca'])
            return (m+L0) if mine else (-m+L0)
        vv=[v(q,home_side) for q in H[:5]]+[v(q,not home_side) for q in A[:5]]
    else:
        L0=x['line']
        def v(q):
            k={'tot':q['gf']+q['ga'],'cor':q.get('cor'),'h1':q.get('h1')}[mk]
            return None if k is None else ((k-L0) if home_side else (L0-k))
        vv=[v(q) for q in H[:5]]+[v(q) for q in A[:5]]
    vv=[z for z in vv if z is not None]
    return sum(z>0 for z in vv),sum(z<0 for z in vv)

def elo_class(eh,ea,big=False):
    g=abs(eh+65-ea)
    return ('CÂN BẰNG' if g<100 else ('CHÊNH VỪA' if g<200 else 'QUÁ LỆCH')),round(g)

def check16(b):
    mk,x,s=b['mk'],b['x'],b['s']
    if not s['odds']: return None
    oo=[z['odds'] for z in x['sides'] if z['odds']]
    if len(oo)==2 and 1/oo[0]+1/oo[1]<1.0: return f"tổng 1/odds {1/oo[0]+1/oo[1]:.3f} < 1,00 – giá lỗi/giá cũ (16c)"
    eh,ea=b.get('elo') or (None,None)
    if mk=='hc' and eh and ea:
        Lh=x['line']; gap=eh+65-ea
        dog_side=0 if Lh>0 else 1; dog_odds=x['sides'][dog_side]['odds']
        if abs(Lh)>=2.5 and dog_odds and dog_odds>=2.3 and abs(gap)<150: return f"chấp sâu {abs(Lh):g} giữa hai đội gần sức (Elo chênh {abs(gap):.0f}) mà cửa dưới @{dog_odds} (16a)"
        strong=0 if gap>0 else 1
        if abs(gap)>=200 and s['side']==strong and abs(Lh)<=1 and s['odds']>=2.10: return f"đội mạnh hơn {abs(gap):.0f} Elo chỉ chấp {abs(Lh):g} mà giá {s['odds']} (16g)"
    if mk=='tot' and s['side']==0 and x['line']<=1.5 and s['odds']>=1.7: return "mốc Tài rất thấp mà giá cao (16b)"
    if s['odds']>=2.30 and mk!='card':
        kvk={'tot':'tot','cor':'cor','h1':'h1'}.get(mk); kvv=b['kv'].get(kvk) if kvk else None
        far=(kvv is not None and ((kvv-x['line']>=1.5) if s['side']==0 else (x['line']-kvv>=1.5)))
        if s['ps']>=0.70 or far: return f"phong độ nghiêng rất mạnh (mẫu {s['ps']*100:.0f}%) mà giá vẫn {s['odds']} (16e)"
    return None

def so_mau_15(league,H,A,can_the=True):
    """Mục 15: số trận đủ số liệu góc; thêm thẻ khi trận có phân tích kèo thẻ (J1, Eredivisie bỏ thẻ 29g;
    trận người dùng không gửi giá thẻ – vd EL 11/12 Nam bỏ kèo thẻ – chỉ xét góc)."""
    need=('cor',) if league in BO_THE or not can_the else ('cor','cards')
    return tuple(sum(all(q.get(k) is not None for k in need) for q in R) for R in (H,A))


def _grade(b):
    """b: dict(league, tab, row, mk, x, s, H, A, names=(tên nhà[], tên khách[]), flags=[cờ lối đá],
       price_src='nhà cái'|'quy đổi'|None, news=[dict(how='down'|'C'|'note', muc, why)],
       card=dict(ref=..., kv_card, elo=(eh,ea), big, pl) cho kèo thẻ)."""
    mk,x,s=b['mk'],b['x'],b['s']; steps=[]; notes=[]
    status=b.setdefault('kiem',{})
    def step(muc,kq,doi=None,*,state='✓'):
        steps.append((muc,kq,doi))
        status[muc]=state
    # mục 29(g): J1, Eredivisie bỏ kèo thẻ
    if mk=='card' and b['league'] in BO_THE:
        step('29(g)',f"{'J1' if b['league']=='J1' else GIAI[b['league']]['ten']} bỏ kèo thẻ"); return dict(t='C',steps=steps,notes=notes)
    # mục 6: chỉ giá nhà cái thật
    if s['odds'] and b.get('price_src')=='quy đổi':
        step('6','giá quy đổi từ 1X2 – không phải giá nhà cái → coi như chờ giá','C')
        return dict(t='C',steps=steps,notes=['Mục 6: giá quy đổi từ 1X2, không phải giá nhà cái → chờ giá thật mới chấm'])
    step('6','giá nhà cái' if s['odds'] else 'chưa có giá',state='✓' if s['odds'] else 'thiếu dữ liệu')
    if not s['odds'] and ap40(b):
        notes.append('Mục 40(c): thiếu giá sau khi đã tìm hết nguồn → BỎ kèo (không vào, không tính RR, không hỏi giá)')
    H,A=b['H'],b['A']
    # mục 15: không đủ số liệu góc/thẻ (< 8 trận) → cả trận C
    nmin=min(b.get('n_ft') or so_mau_15(b['league'],H,A))
    if mk=='h1':
        nmin=min(nmin,*(sum(q.get('h1') is not None for q in R) for R in (H,A)))
    if mk in MR.GOC+MR.H1:   # mục 39(c): kèo góc đội cần góc, kèo H1 cần tỷ số H1 từng trận
        nmin=min(nmin,*MR.so_mau(mk,H,A))
    if nmin<8:
        step('15',f'chỉ {nmin} trận đủ số liệu','C',state='thiếu dữ liệu'); b['nodata']=nmin
        return dict(t='C',steps=steps,notes=[f"KHÔNG ĐỦ SỐ LIỆU PHÂN TÍCH (chỉ {nmin} trận có số liệu góc/thẻ)"])
    step('15',f"đủ số liệu ({nmin}/{mau_tran_kick(b.get('kick'))})")
    # mục 16: kèo bất thường → tối đa C, không Ưu tiên/TOP
    abn=check16(b)
    if abn: step('16','⚠ '+abn,'tối đa C'); b['abn']=abn
    elif not s['odds']:
        step('16','chưa đánh giá – chưa có giá thật',state='chưa đánh giá')
    elif b.get('fotmob') and not b.get('move'):
        step('16','thiếu dữ liệu – mục 16(c1)(d) chờ đối chứng; các điều kiện số đã kiểm',state='thiếu dữ liệu')
        notes.append('Mục 16(c1)(d): thiếu dữ liệu – chưa có giá đối chứng/cặp giá trước và sau')
    else: step('16','không bất thường')
    # mục 8 (+5 cho thẻ)
    if mk=='card':
        c=b['card']; ref=c.get('ref'); pick_tai=(s['side']==0)
        if ref and ref.get('rm',0)>=10 and ref.get('ryc') is not None and ref.get('ravg') is not None:
            d=ref['ryc']-ref['ravg']; d_pick=d if pick_tai else -d
            ref_ok=d_pick>-0.5
        else: d_pick=None; ref_ok=None
        tc=b.get('tinh_chat') or {}
        f24=(1.15 if tc.get('derby') else 1)*(1.10 if tc.get('quyet_dinh') else 1)*(1.05 if tc.get('nhieu_loi') else 1)*(0.92 if tc.get('het_dong_luc') else 1)
        kvc=c.get('kv_card')
        if 'char' in c:
            f24=c['char']
        elif kvc is not None:
            kvc*=f24
        cdev=abs(kvc-x['line']) if kvc is not None else None
        # mục 5 (Nam 11/12, review RR 23/11–06/12: thẻ 90 kèo −6,38R; lọc dưới đây 31 kèo +13,38R):
        # (T1) chỉ VÀO khi giá ≤ 2,0 VÀ mô hình − công bằng ≥ 5 điểm VÀ trọng tài đủ mẫu ≥ 10 trận, không ngược cửa ≥ 0,5;
        # đạt → C+ (½R), không đạt → C (không vào). (T3) tạm khóa tier A/B thẻ → không có 'Thẻ ưu tiên'.
        pmh=(s['evm']+1)/s['odds'] if (s['odds'] and s.get('evm') is not None) else None
        lech=(pmh-s['pf']) if (pmh is not None and s.get('pf') is not None) else None
        ly=[]
        if not s['odds'] or s['odds']>2.0: ly.append('giá > 2,0' if s['odds'] else 'chưa có giá')
        if lech is None or lech<0.05: ly.append('mô hình lệch thị trường < 5 điểm' if lech is not None else 'thiếu xác suất công bằng')
        if d_pick is None: ly.append('trọng tài thiếu mẫu (< 10 trận)')
        elif not ref_ok: ly.append(f'trọng tài ngược cửa {d_pick:+.2f}')
        t='C' if ly else 'C+'
        step('5',(f"trọng tài lệch {d_pick:+.2f} theo cửa chọn" if d_pick is not None else 'trọng tài thiếu mẫu')+
             (f"; lệch mô hình {lech*100:+.1f} điểm" if lech is not None else '')+
             ('; không vào (T1): '+', '.join(ly) if ly else '; đạt lọc T1 → C+ (½R); khóa A/B (T3)'),t,
             state='✓' if d_pick is not None else 'thiếu dữ liệu')
        # mục 24: Tài thẻ chỉ xét B khi hệ số ≥ 1,0; derby/trận quyết định không vào Xỉu thẻ
        if pick_tai and f24<1.0 and t in('A','B'): t='C+'
        if (not pick_tai) and (tc.get('derby') or tc.get('quyet_dinh')): t='C'
        step('24',f"hệ số tính chất trận {f24:.2f}"+(' (derby)' if tc.get('derby') else '')+(' (trận quyết định)' if tc.get('quyet_dinh') else ''),t)
        cls,g=elo_class(*c['elo'])
        cap='C' if cls=='QUÁ LỆCH' else ('B' if (cls=='CHÊNH VỪA' and not c.get('big') and not c.get('pl')) else 'A')
        if ORD[t]<ORD[cap]: t=cap
        uu=(t in('A','B') and (cls=='CÂN BẰNG' or c.get('big') or (c.get('pl') and g<200)))
        step('29',f"{cls} (chênh {g})"+(f" → tối đa {cap}" if cap!='A' else '')+f"; {'Thẻ ưu tiên' if uu else 'không ưu tiên'}",t)
        if uu: notes.append('Thẻ ưu tiên (mục 29, RR riêng)')
        for n in b.get('news',[]):
            if n['how']=='C' and t!='C': t='C'; step(n['muc'],n['why'],'C'); notes.append(n['why'])
            elif n['how']=='down' and t!='C': t=DOWN[t]; step(n['muc'],n['why'],t); notes.append(n['why'])
            elif n['how']=='note': notes.append(n['why'])
        if (not pick_tai) and t!='C' and ap40(b):
            t='C'; step('40','Xỉu thẻ tối đa C (review RR 4 tuần: Xỉu thẻ 61 kèo −13,6R)','C')
            notes.append('Mục 40(b): Xỉu thẻ tối đa C (không vào)')
        if b.get('abn') and t!='C': t='C'; notes.insert(0,f"⚠ KÈO BẤT THƯỜNG ({b['abn']})"); uu=False
        if t!='B':
            uu=False
            notes[:]=[n for n in notes if not n.startswith('Thẻ ưu tiên')]
        return dict(t=t,steps=steps,notes=notes,card_pri=uu)
    m44=x.get('b44')   # mục 44 (Nam 22/12, chỉ La Liga): tier theo 6 tiêu chí; các bước 8, 28, 30(c), 14(8), 14(8b), 20(d) chỉ ghi chú
    if m44:
        t=L44.tier(s['ev']); b['t_old']=None
        step('8','không áp – La Liga chấm theo mục 44',state='không áp')
        step('44',f"tier {t} – {L44.mo_ta(mk,s['side'],m44)}, EV {s['ev']*100:+.1f}%")
        if m44['thieu'] and t!='C':
            t='C'; step('44','thiếu số liệu đội: '+m44['thieu'],'C',state='thiếu dữ liệu')
            notes.append('Mục 44: thiếu số liệu đội ('+m44['thieu']+') → C, không vào')
    else:
        t=tier(s,mk)
        to=tier_old(s,mk) if s['odds'] else 'C'; b['t_old']='C' if to=='B?' else to      # mục 8: tier cách cũ để so sánh ở tổng kết tuần
    if t=='B?':
        t='C'; step('8','đủ "B chờ giá" (mẫu ≥ 65%, mô hình ≥ 58%) – chấm lại khi có giá','C')
    elif not m44: step('8',f"tier {t}")
    # mục 8: lệch thị trường (ước tính − công bằng) > 8 điểm → tối đa C+ (rà soát 28/11: nhóm lệch > 8 điểm 12 kèo ROI −23,8%)
    if not m44 and t in('A','B') and s.get('gap') is not None and s['gap']>0.08:
        t='C+'; step('8',f"lệch thị trường {s['gap']*100:.1f} điểm > 8 → tối đa C+",t)
        notes.append(f"Mục 8: ước tính lệch thị trường {s['gap']*100:.1f} điểm (> 8) → tối đa C+, không Ưu tiên/TOP")
    # mục 8: C+ cần mẫu ≥ 8 trận (La Liga mục 44: đủ mẫu do mục 15 kiểm)
    if not m44 and t=='C+' and s.get('n',10)<8:
        t='C'; step('8',f"mẫu chỉ {s.get('n')} trận (< 8) → C+ không đạt",t)
    # mục 28: cờ lối đá cho góc FT/H1
    style=(b.get('cs') or {}).get('m')
    if 'cs' in b and mk in('cor','h1','chc') and (not style or (mk=='h1' and style.get('h1') is None)):
        step('30(c)' if mk=='chc' else '28','thiếu dữ liệu – xem BL',state='thiếu dữ liệu')
    elif mk in('cor','h1'):
        v,why=verdict_flags('Tài' if s['side']==0 else 'Xỉu',b.get('flags') or [])
        if v=='phản bác' and m44:
            step('28','cờ lối đá phản bác – chỉ ghi chú (mục 44): '+'; '.join(why)); notes.append('Mục 28: lối đá phản bác (chỉ ghi chú)')
        elif v=='phản bác' and t in('A','B','C+'):
            b['style_contra']=True
            t=DOWN[t]; step('28','cờ lối đá PHẢN BÁC: '+'; '.join(why),t); notes.append('Mục 28: cờ lối đá PHẢN BÁC ('+'; '.join(why)+') → hạ 1 bậc')
        else:
            step('28',f"lối đá {v}")
            if v=='ủng hộ': notes.append('Mục 28: lối đá ủng hộ (chỉ ghi nhận, không tính điểm cộng)')
    # mục 30(c): cờ NHIỀU GÓC CHO / DỒN ÉP của đối thủ phản bác cửa mình
    if mk=='chc' and ('cs' not in b or style):
        mine,opp=(b['names'][0],b['names'][1]) if s['side']==0 else (b['names'][1],b['names'][0])
        hit=lambda f,ns:(('NHIỀU GÓC CHO' in f or 'DỒN ÉP' in f) and any(n and n in f for n in ns))
        contra=[f for f in (b.get('flags') or []) if hit(f,opp)]; sup=[f for f in (b.get('flags') or []) if hit(f,mine)]
        backed_line=x['line'] if s['side']==0 else -x['line']
        contra=contra if backed_line>0 else []
        if contra and m44:
            step('30(c)','cờ phản bác – chỉ ghi chú (mục 44): '+'; '.join(contra)); notes.append('Mục 30(c): lối đá phản bác (chỉ ghi chú)')
        elif contra and t in('A','B','C+'):
            b['style_contra']=True
            t=DOWN[t]; step('30(c)','cờ phản bác: '+'; '.join(contra),t); notes.append('Mục 30(c): '+'; '.join(contra)+' → hạ 1 bậc')
        else:
            step('30(c)','phản bác' if contra else ('ủng hộ' if sup else 'trung tính'))
            if sup: notes.append('Mục 30(c): cờ lối đá ủng hộ (điểm cộng, không nâng)')
    # mục 14(8): phong độ ngắn hạn của đội được chọn
    if mk in('hc','chc','hc_h1'):
        RB,RO=(H,A) if s['side']==0 else (A,H)
        pb,gb,po=pts5(RB),goals5(RB),pts5(RO)
        if m44: step('14(8)',f"đội chọn {pb}đ/{gb} bàn, đối thủ {po}đ – chỉ ghi chú (mục 44)")
        elif pb<=2 and gb<=2 and po>=4 and ORD[t]<ORD['C+']:
            t='C+'; step('14(8)',f"đội chọn {pb}đ/{gb} bàn 5 trận, đối thủ {po}đ → tối đa C+",t)
            notes.append(f"Mục 14(8): đội được chọn chỉ {pb} điểm, ghi {gb} bàn trong 5 trận gần nhất (đối thủ {po} điểm) → tối đa C+, bỏ Ưu tiên/TOP")
        else: step('14(8)',f"đội chọn {pb}đ/{gb} bàn, đối thủ {po}đ – đạt")
    # mục 14(8b): xu hướng 5 trận gần nhất của chính kèo – áp cho MỌI kèo trừ thẻ (kể cả kèo mới, mục 0h)
    if mk!='card':
        if mk in RR_CHUNG: w,l=trend5(mk,x,s,H,A)
        elif MR.la_mo_rong(mk): w,l=MR.trend5(mk,x,s,H,A)   # mục 39: hàm kết quả từng trận chung
        elif b.get('trend_fn'):            # kèo mới: bộ nạp dữ liệu phải cung cấp hàm kết quả từng trận (dương = cửa chọn thắng)
            vv=[z for z in (b['trend_fn'](q,True) for q in H[:5])]+[z for z in (b['trend_fn'](q,False) for q in A[:5])]
            vv=[z for z in vv if z is not None]; w,l=sum(z>0 for z in vv),sum(z<0 for z in vv)
        else: raise ValueError(f"mục 0(h): kèo mới '{mk}' thiếu hàm xu hướng cho mục 14(8b) – chưa được chấm")
        if m44 and w+l: step('14(8b)',f"5 trận gần nhất {w}/{w+l} – chỉ ghi chú (mục 44)")
        elif w+l and w/(w+l)<=0.40 and t in('A','B'):
            t=DOWN[t]; step('14(8b)',f"5 trận gần nhất {w}/{w+l}",t)
            notes.append(f"Mục 14(8b): 5 trận gần nhất của hai đội chỉ đạt {w}/{w+l} ({w/(w+l):.0%}) ở kèo này → hạ 1 bậc")
        else: step('14(8b)',f"5 trận gần nhất {w}/{w+l} – đạt" if w+l else 'không đủ số liệu',
                   state='✓' if w+l else 'thiếu dữ liệu')
    # mục 14(2): cửa dưới nhận chấp trước đội mạnh hơn ≥ 150 Elo → chỉ ghi lưu ý (không hạ)
    if mk in('hc','chc') and b.get('elo') and all(b['elo']):
        g=b['elo'][0]-b['elo'][1]
        dog=bool(s['odds']) and ((s['side']==1 and x['line']<0 and g>=150) or (s['side']==0 and x['line']>0 and g<=-150))
        if dog: notes.append(f"Mục 14(2): cửa dưới gặp đội mạnh hơn {abs(g):.0f} Elo – lưu ý (EL 27/11 thua 2/3), không hạ")
        step('14(2)','lưu ý cửa dưới' if dog else 'không áp',state='✓' if dog else 'không áp')
    # mục 20(d): đội khách chấp ≥ 1 trái mà thắng cách biệt ≥ mốc ở < 50% trận sân khách → hạ 1 bậc
    if mk=='hc':
        Lh=x['line']
        if Lh>=1 and s['side']==1:
            aw=[q for q in A if not q['home']]; ok=sum(1 for q in aw if q['gf']-q['ga']>=Lh)
            if m44: step('20(d)',f"khách chấp: {ok}/{len(aw)} – chỉ ghi chú (mục 44)")
            elif aw and ok/len(aw)<0.5 and t in('A','B','C+'):
                t=DOWN[t]; step('20(d)',f"khách chấp {Lh:g}: thắng cách biệt ≥ mốc {ok}/{len(aw)} trận sân khách",t)
                notes.append(f"Mục 20(d): đội khách chấp {Lh:g} trái nhưng chỉ thắng cách biệt ≥ mốc {ok}/{len(aw)} trận sân khách → hạ 1 bậc")
            else: step('20(d)',f"khách chấp: {ok}/{len(aw)} – đạt")
        elif Lh>0 and s['side']==0:
            hm=[q for q in H if q['home']]; ok=sum(1 for q in hm if q['gf']-q['ga']>=-1)
            if hm and ok/len(hm)>=0.7: notes.append(f"Mục 20(d): đội nhà nhận chấp thua ≤ 1 bàn ở {ok}/{len(hm)} trận sân nhà → điểm cộng")
            step('20(d)','nhà nhận chấp – ghi chú')
        else: step('20(d)','không áp',state='không áp')
    # mục 27: đội hình giả định (tối đa ±1 bậc, ủng hộ không nâng)
    LH,LA=b.get('lineup') or (None,None)
    if (LH or LA) and mk!='card':
        lo=lambda L,p:bool(L and L[p][0]<=(0.95 if L.get('than_trong') else 0.90) and not L[p][1])   # 27(f): lệch trụ cột → 0,95
        warn=[nm for L,nm in ((LH,b['hn']),(LA,b['an'])) if L and (L['att'][1] or L['def'][1])]
        con=[];sup=[]
        if mk in('hc','chc','hc_h1'):
            Lm,Lo,nm,no=(LH,LA,b['hn'],b['an']) if s['side']==0 else (LA,LH,b['an'],b['hn'])
            if mk in('hc','hc_h1'):
                if lo(Lm,'att'): con.append(f"{nm} tấn công {Lm['att'][0]:.2f}")
                if lo(Lm,'def'): con.append(f"{nm} phòng ngự {Lm['def'][0]:.2f}")
                if lo(Lo,'att') or lo(Lo,'def'): sup.append(f"{no} yếu hơn mẫu")
            else:
                if lo(Lm,'att'): con.append(f"{nm} tấn công {Lm['att'][0]:.2f} (ít góc hơn)")
                if lo(Lo,'att'): sup.append(f"{no} tấn công {Lo['att'][0]:.2f}")
        elif s['side']==0:   # Tài
            for L,nm in ((LH,b['hn']),(LA,b['an'])):
                if lo(L,'att'): con.append(f"{nm} tấn công {L['att'][0]:.2f}")
                if mk in('tot','tot_h1','btts') and lo(L,'def'): sup.append(f"{nm} phòng ngự {L['def'][0]:.2f}")
        else:                # Xỉu
            for L,nm in ((LH,b['hn']),(LA,b['an'])):
                if mk in('tot','tot_h1','btts') and lo(L,'def'): con.append(f"{nm} phòng ngự {L['def'][0]:.2f}")
                if lo(L,'att'): sup.append(f"{nm} tấn công {L['att'][0]:.2f}")
        b['lineup_contra']=bool(con)
        official=b.get('lineup_official')
        official_contra=(any(ok and any(text.startswith(nm+' ') for text in con)
                             for ok,nm in zip(official,(b['hn'],b['an'])))
                         if isinstance(official,(list,tuple)) else bool(official and con))
        if official_contra:
            b['no_pri']='đội hình chính thức phản bác (mục 27f)'
        elif con and any(L and L.get('than_trong') for L in (LH,LA)):
            b['no_pri']='XI chính thức lệch trụ cột và đội hình phản bác (mục 27f)'
        if con and t in('A','B','C+'):
            t=DOWN[t]; step('27','đội hình PHẢN BÁC: '+', '.join(con)+' (≤ 0,90)',t)
            notes.append('Mục 27: đội hình giả định phản bác ('+', '.join(con)+' ≤ 0,90 so với mẫu) → hạ 1 bậc')
        else:
            step('27','phản bác nhưng đã ở C' if con else ('ủng hộ' if sup else 'trung tính')+(' (⚠ hai nguồn lệch: '+', '.join(warn)+')' if warn else ''))
            if sup: notes.append('Mục 27: đội hình ủng hộ ('+', '.join(sup)+') – điểm cộng, không nâng')
    elif mk!='card': step('27','thiếu dữ liệu – chưa đủ nguồn đối chiếu đội hình, xem BK',state='thiếu dữ liệu')
    # mục 14(1): giá Pinnacle đi ngược trước giờ đá → C
    mv=b.get('move')
    if mk in('hc','tot'):
        if mv and mv['back'] and t!='C':
            t='C'; step('14(1)','giá đi ngược: '+mv['txt'],'C'); notes.append('Mục 14(1): '+mv['txt']+' → giá đi ngược cửa chọn, hạ thẳng C')
        else: step('14(1)',(mv['txt']+' – không đi ngược') if mv else 'mới 1 lần giá – kiểm lại lúc chốt',
                   state='✓' if mv else 'thiếu dữ liệu')
    # mục 44 (d): chấp bàn La Liga giữ A/B khi 5 tiêu chí ngoài giá cùng cao hơn giá và (cầm đội được chấp) mốc từ +1
    if m44 and mk=='hc' and t in('A','B') and (ly:=L44.siet_chap_ban(s['side'],x['line'],m44['tc'])):
        t='C+'; step('44','chấp bàn: '+ly+' → tối đa C+','C+')
        notes.append('Mục 44: chấp bàn '+ly+' → tối đa C+')
    # mục 23: lịch thi đấu – xoay tua (không làm TOP), mệt (ghi chú)
    sh,sa=b.get('sched') or (None,None)
    for S_,nm,side_ in ((sh,b['hn'],0),(sa,b['an'],1)):
        if not S_: continue
        if S_['tired']: notes.append(f"Mục 23(a): {nm} vừa đá {S_['prev']} cách {S_['rest']:.1f} ngày (mệt)")
        if S_['rot']:
            backs=(mk in('hc','chc','hc_h1') and s['side']==side_)
            if backs: b['noTOP']=True; notes.append(f"Mục 23(b): {nm} đá {S_['next']} → NGUY CƠ XOAY TUA"+('' if ap40(b) else f", không chọn cửa {nm} làm TOP"))
            elif mk in('hc','chc','hc_h1'): notes.append(f"Mục 23(b): {nm} đá {S_['next']} → nguy cơ xoay tua, điểm cộng cho cửa đối thủ")
    tc=b.get('tinh_chat') or {}
    if mk=='hc' and tc.get('het_dong_luc_doi'):
        Lm=x['line'] if s['side']==0 else -x['line']; nm=b['hn'] if s['side']==0 else b['an']
        if nm in tc['het_dong_luc_doi'] and Lm<=-1 and t!='C':
            t='C'; step('23(c)','chấp từ 1 trái, hết động lực','C'); notes.append(f"Mục 23(c): {nm} hết động lực mà phải chấp {abs(Lm):g} → không theo, tối đa C")
    step('23','xoay tua: '+(', '.join(nm for S_,nm in ((sh,b['hn']),(sa,b['an'])) if S_ and S_['rot']) or 'không'))
    # mục 37(a) (Nam 15/12 18:13, CHỈ lượt chốt T−20, kèo góc FT / góc H1 / chấp góc FT), xét từng đội có XI chính thức:
    # • VỀ C NGAY: XI khớp mô phỏng < 80% (≤ 8/11) VÀ (vắng ≥ 2 chủ lực hàng công HOẶC vắng chủ lực chạy cánh).
    # • ĐÁNH GIÁ SÂU (giữ tier, chưa về C): còn lại mà có vắng chủ lực hàng công/cánh (vd 1 người khi khớp ≥ 80%)
    #   hoặc XI khớp < 80% – lượt chốt phải đánh giá chi tiết rồi kết luận trong tin báo.
    # • CHẤP GÓC FT (Nam 22/12, trận đá từ 23/12): một đội khớp < 80% là VỀ C NGAY, không xét vắng ai.
    if mk in('cor','h1','chc') and b.get('chot'):
        xc=b.get('xi_chot') or (None,None)
        hit=[];sau=[];siet=mk=='chc' and ap37_chc(b)
        for q,nm in zip(xc,(b.get('hn'),b.get('an'))):
            if not q: continue
            vt=list(q.get('vang_tc') or []); vc=list(q.get('vang_canh') or [])
            mo=(f"{nm} khớp {q['khop']}/11 ({round(q['khop']*100/11)}%)"+(f", vắng chủ lực hàng công: {', '.join(vt)}" if vt else '')
                +(f" (cánh: {', '.join(vc)})" if vc else ''))
            if q['khop']<XI37_KHOP*11 and (siet or len(vt)>=2 or vc): hit.append(mo)
            elif vt or q['khop']<XI37_KHOP*11: sau.append(mo)
        if hit and t!='C':
            t='C'; step('37(a)','; '.join(hit)+' → C','C')
            notes.append('Mục 37(a): XI chính thức khớp mô phỏng < 80%'+('' if siet else ' và vắng ≥ 2 chủ lực hàng công hoặc chủ lực cánh')+' – '+'; '.join(hit)+(' → chấp góc về C' if siet else ' → kèo góc về C'))
        elif hit: step('37(a)','; '.join(hit)+' – đã ở C')
        elif sau:
            step('37(a)','ĐÁNH GIÁ SÂU – '+'; '.join(sau)+' (chưa về C)',state='đánh giá sâu')
            notes.append('Mục 37(a) ĐÁNH GIÁ SÂU: '+'; '.join(sau)+' – đánh giá chi tiết vai trò người vắng, người thay, hướng tấn công cánh trước khi giữ tier')
        else: step('37(a)','XI chính thức đạt' if any(xc) else 'chưa có XI chính thức – không áp',
                   state='✓' if any(xc) else 'không áp')
    # mục 16 (áp sau cùng): tối đa C
    if b.get('abn') and t!='C': t='C'; notes.insert(0,f"⚠ KÈO BẤT THƯỜNG ({b['abn']})")
    # mục 7/27: tin lực lượng – chỉ hạ hoặc ghi chú, không nâng (mục 27e)
    for n in b.get('news',[]):
        if n['how']=='C' and t!='C': t='C'; step(n['muc'],n['why'],'C'); notes.append(n['why'])
        elif n['how']=='down' and t!='C': t=DOWN[t]; step(n['muc'],n['why'],t); notes.append(n['why'])
        else:
            notes.append(n['why']); step(n['muc'],'ghi chú (không nâng tier)')
    # mục 40(a) (Nam 21/12): Xỉu góc FT tối đa C – áp sau cùng, không bước nào nâng lại
    if mk=='cor' and s['side']==1 and t!='C' and ap40(b):
        t='C'; step('40','Xỉu góc FT tối đa C (review RR 4 tuần: Xỉu góc FT 124 kèo −13,2R)','C')
        notes.append('Mục 40(a): Xỉu góc FT tối đa C (không vào)')
    # mục 41(c) (Nam 21/12): chấp bàn H1 lên B/A cần EV ≥ 8% (backtest giá thật 12–21/12: EV ≥ 5% 25 kèo −3,7R; EV ≥ 8% 15 kèo −1,1R)
    if mk=='hc_h1' and t in ('A','B') and (s.get('ev') or 0)<0.08 and ap40(b):
        t='C+'; step('41','Chấp bàn H1: EV dưới 8% → tối đa C+','C+')
        notes.append('Mục 41(c): chấp bàn H1 cần EV ≥ 8% mới lên B')
    # mục 43 (Nam 22/12): cầu dao La Liga – thị trường mà 30 kèo gần nhất máy kém giá thì tối đa C+; áp sau cùng
    if not m44 and b.get('tab') in CD.GIAI and mk in CD.THI_TRUONG and t in ('A','B') and _tu_ngay(b,CD.NGAY_AP):   # mục 44: bộ mới thay cầu dao
        st=CD.trang_thai(b['tab'],mk,_ngay_vn(b)); vi=CD.ly_do(b['tab'],mk,st)
        if st['khoa']:
            b['truoc_cau_dao']=t
            t='C+'; step('43','cầu dao khóa A/B – '+vi+' → tối đa C+','C+')
            notes.append('Mục 43: cầu dao La Liga khóa A/B – '+vi+' → tối đa C+')
        else: step('43','cầu dao mở – '+vi)
    return dict(t=t,steps=steps,notes=notes)

def grade(b):
    return ghi_kiem_du_lieu(b,_grade(b))

def ghi_kiem_du_lieu(b,kq):
    """Các bước phải hiển thị cả khi đường chấm kết thúc sớm."""
    from rules import h2h
    steps=kq['steps']
    notes=kq['notes']
    status=b.setdefault('kiem',{})
    got={m for m,_,_ in steps}
    teams=b.get('luc_luong') or ()
    status['7']='✓' if len(teams)==2 and all(x['du'] for x in teams) else 'thiếu dữ liệu'
    if '7' not in got:
        steps.append(('7','đã ghi lực lượng' if len(teams)==2 and all(x['du'] for x in teams)
                      else 'thiếu dữ liệu – xem mục 7 ở AV dòng chấp bàn',None))
    if '23' not in got:
        steps.append(('23','xem lịch và cờ ở AV dòng chấp bàn',None))
    sched=b.get('sched') or ()
    status['23']='✓' if len(sched)==2 and all(x and x.get('rest') is not None and x.get('next')
            and x.get('rank') and x.get('goal') and (x.get('goal_confirmed',True) or x.get('goal_basis')=='BXH') for x in sched) else 'thiếu dữ liệu'
    if status['23']!='✓':
        steps[:]=[(m,'thiếu dữ liệu – '+k,d) if m=='23' else (m,k,d) for m,k,d in steps]
    if '27' not in got:
        steps.append(('27','chưa đánh giá – đường chấm kết thúc sớm, xem BK',None))
    official=b.get('lineup_official')
    chua_chot=b.get('chot') and isinstance(official,(tuple,list)) and not all(official)
    status['27']=('thiếu dữ liệu' if not all(b.get('lineup') or (None,None)) else
                  'chưa đánh giá' if '27' not in got else 'thiếu dữ liệu' if chua_chot else '✓')
    if status['27']=='thiếu dữ liệu':
        steps[:]=[(m,'thiếu dữ liệu – xem lý do ở BK'+(' • '+k if d else ''),d) if m=='27' else (m,k,d) for m,k,d in steps]
    if b.get('mk') in ('cor','h1','chc'):
        code='30(c)' if b['mk']=='chc' else '28'
        if not any(m==code for m,_,_ in steps):
            steps.append((code,'chưa đánh giá – đường chấm kết thúc sớm, xem BL',None))
            status[code]='chưa đánh giá'
    h=h2h.ghi_buoc(b)
    hh=b.get('h2h')
    line,side=b.get('h2h_moc',(b['x']['line'],b['s']['side']))
    ds=hh['ds'] if hh else ()
    missing=(line is None or side is None or not hh
             or not any(not q.get('cu') and h2h.gia_tri(b['mk'],q,hh['th']) is not None for q in ds))
    status['31']='thiếu dữ liệu' if missing else '✓'
    steps.append(('31','thiếu dữ liệu' if missing else 'chỉ ghi chú',None))
    notes.append(h)
    return kq

def gia_nguoc(b):
    """Nam 11/12 (đề xuất 3.4, mọi kèo trừ thẻ): lúc chốt so với lần phân tích trước (b['gia_truoc'] = line/side/odds),
    cùng cửa mà mốc đi ngược ≥ ¼ hoặc giá cửa chọn tăng ≥ 0,05 → trả lý do (bỏ Ưu tiên/TOP, không đổi tier)."""
    g=b.get('gia_truoc'); s=b.get('s') or {}
    if not b.get('chot') or not g or g.get('side')!=s.get('side') or b.get('mk')=='card':
        return None
    l1,l2=g.get('line'),(b.get('x') or {}).get('line'); o1,o2=g.get('odds'),s.get('odds')
    side=s.get('side')
    if l1 is not None and l2 is not None and l1!=l2:
        d=l2-l1
        if b['mk'] in ('hc','chc','hc_h1'): back=(d>=0.25) if side==0 else (-d>=0.25)
        else: back=(d<=-0.25) if side==0 else (d>=0.25)
        if back: return f'mốc đi ngược cửa chọn so với lần phân tích ({l1:g} → {l2:g})'
    elif o1 and o2 and o2-o1>=0.05-1e-9:
        return f'giá cửa chọn tăng bất thường so với lần phân tích ({o1:g} → {o2:g})'
    return None


def kiem_uu_tien(b):
    """Mục 26(e) tại lúc chốt. Trả lý do cụ thể nếu chưa qua kiểm tra kép."""
    if b.get('no_pri'):
        return b['no_pri']
    if not b.get('chot') or b['mk']=='card' or b['t'] not in ('A','B'):
        return None
    lineup=b.get('lineup') or ()
    if (len(lineup)!=2 or not all(lineup) or b.get('lineup_contra') or
            any(part[1] for L in lineup for part in L.values() if isinstance(part,(tuple,list)))):   # bỏ cờ than_trong (bool) của 27(f)
        return 'mục 26(e): đội hình thiếu đối chiếu hoặc phản bác'
    # Nam 11/12 (đề xuất 3.4): lúc chốt, đội hình chính thức lệch trụ cột so với lần phân tích (27f) mà không ủng hộ kèo → bỏ nhãn
    if (any(isinstance(L,dict) and L.get('than_trong') for L in lineup)
            and not any(m=='27' and str(k).startswith('ủng hộ') for m,k,_ in (b.get('steps') or []))):
        return 'mục 26(e): đội hình chính thức lệch trụ cột so với lần phân tích, không ủng hộ kèo'
    nguoc=gia_nguoc(b)
    if nguoc:
        return 'mục 26(e): '+nguoc
    if b['mk'] in ('cor','h1','chc') and (not (b.get('cs') or {}).get('m') or b.get('style_contra')):
        return 'mục 26(e): lối đá thiếu dữ liệu hoặc phản bác'
    if b['mk'] in ('hc','tot') and (not b.get('move') or b['move']['back']):
        return 'mục 26(e): thiếu cặp giá nhà cái 2 lần chụp hoặc giá đi ngược'   # C32.1: không ghi tên nguồn lên Sheet
    s=b['s']
    if (b.get('x') or {}).get('b44'):   # mục 44: tier đã theo EV 6 tiêu chí, không đòi riêng mẫu co và mô hình
        return None if s['odds'] and (s['ev'] or 0)>=0.05 else 'mục 26(e): EV chưa đạt'
    if not s['odds'] or (s['ev'] or 0)<0.05 or (s['evm'] or 0)<=0 or s['psa']<1/s['odds']:
        return 'mục 26(e): mẫu co, mô hình hoặc EV chưa đạt'
    return None


def _order(c):
    c.sort(key=lambda o:(ORD[o['t']],-(o['s']['ev'] or 0)))
    for i in range(len(c)):
        b=c[i]
        if b['mk'] in ('cor','h1','chc'):
            continue
        for j in range(i+1,len(c)):
            g=c[j]
            if g['t']!=b['t'] or (b['s']['ev'] or 0)-(g['s']['ev'] or 0)>0.02000001:
                break
            if g['mk'] in ('cor','h1','chc'):
                c.insert(i,c.pop(j))
                break
    # mục 9: trong nhóm góc, kèo GÓC H1 đứng trước góc FT/chấp góc cùng tier khi EV chênh ≤ 2 điểm
    for i in range(len(c)):
        b=c[i]
        if b['mk'] not in ('cor','chc'):
            continue
        for j in range(i+1,len(c)):
            g=c[j]
            if g['t']!=b['t'] or (b['s']['ev'] or 0)-(g['s']['ev'] or 0)>0.02000001:
                break
            if g['mk']=='h1':
                c.insert(i,c.pop(j))
                break


XI37_KHOP=0.80   # mục 37(a): XI chính thức khớp mô phỏng dưới 80% (≤ 8/11)
NS34_DUOC=1.5      # mục 34(a): cửa được chấp góc chỉ áp khi mốc +0,5 / +1 / +1,5 (kèo căng)
NS34_MOC=0.5       # mục 34(b): |mốc chấp bàn chính| ≤ 0,5 (đồng banh, ¼, ½) = hai đội thực lực tương đương
NS34_CACH=2        # mục 34(c): 'nổ sớm' = đội chấp góc dẫn ≥ 2 bàn (trước khoảng phút 30)
NS34_MAU=3         # mục 34(d): ≥ 3 trận mẫu thắng cách biệt ≥ 2 bàn mới chọn kèo gỡ theo mẫu; ít hơn → gỡ bằng cửa đối thủ chấp góc live


def _vn(x): return (f"{x:g}").replace('.',',')
def _sg(x): return ('+' if x>0 else '')+_vn(x)


def gia_dinh_no_som(rows):
    """Mục 34 (Nam 13/12, chỉ lượt chốt T−20, mọi tab): kèo chấp góc FT tier A/B mà cửa chọn là đội ĐI CHẤP góc
    hoặc được chấp +0,5 / +1 / +1,5 góc (kèo căng), và
    hai đội thực lực tương đương (|mốc chấp bàn| ≤ 0,5; thiếu dòng chấp bàn thì |hiệu số bàn kỳ vọng| ≤ 0,5)
    → kèo gốc đã vào lúc chốt; giả định đội chấp góc nổ bàn sớm (dẫn ≥ 2 bàn trước ~phút 30: giảm ép, góc yếu) → ghi KÈO GỠ live + cách đi.
    Chỉ cảnh báo + đề xuất: KHÔNG đổi tier, Ưu tiên, TOP. Ghi b['ns34'] (cấu trúc cho cổng C34) và bước '34'."""
    hc=next((b for b in rows if b['mk']=='hc' and (b.get('x') or {}).get('line') is not None),None)
    cor=next((b for b in rows if b['mk']=='cor' and (b.get('x') or {}).get('line') is not None),None)
    for b in rows:
        if b['mk']!='chc' or not b.get('chot') or 'steps' not in b:
            continue
        b.pop('ns34',None)   # chạy lại rank không ghi trùng
        b['steps'][:]=[z for z in b['steps'] if z[0]!='34']; b['notes'][:]=[n for n in b['notes'] if not n.startswith('⚡ GIẢ ĐỊNH NỔ SỚM')]
        x,s=b['x'],b['s']
        if x.get('line') is None or s.get('side') is None:
            b['steps'].append(('34','không áp – chưa có mốc chấp góc',None)); continue
        side=s['side']; lc=x['line'] if side==0 else -x['line']
        hc_line=hc['x']['line'] if hc else None
        sup=(b.get('kv') or {}).get('sup')
        ngang=(abs(hc_line)<=NS34_MOC+1e-9) if hc_line is not None else (sup is not None and abs(sup)<=NS34_MOC+1e-9)
        can=('chấp bàn '+_vn(hc_line)+('' if hc and hc['s'].get('odds') else ' (tham chiếu)')) if hc_line is not None else (
            f"hiệu số bàn kỳ vọng {_vn(round(sup,2))}" if sup is not None else 'thiếu mốc chấp bàn')
        ap=b['t'] in ('A','B') and bool(s.get('odds')) and lc<=NS34_DUOC+1e-9 and ngang
        rec=dict(ap=ap,hc_line=hc_line,sup=None if hc_line is not None else sup,lc=lc,tier=b['t'])
        if not ap:
            why=('tier '+b['t'] if b['t'] not in ('A','B') else 'chờ giá' if not s.get('odds') else
                 f'cửa chọn được chấp +{_vn(lc)} góc (> +1,5)' if lc>NS34_DUOC+1e-9 else 'hai đội chênh ('+can+')')
            b['ns34']=rec
            b['steps'].append(('34','không áp – '+why,None)); continue
        R=b['H'] if side==0 else b['A']; nm,no=(b['hn'],b['an']) if side==0 else (b['an'],b['hn'])
        big=[q for q in R if q.get('gf') is not None and q['gf']-q['ga']>=NS34_CACH and q.get('cf') is not None and q.get('ca') is not None]
        thang=sum(1 for q in big if q['cf']-q['ca']+lc>0); hoa=sum(1 for q in big if q['cf']-q['ca']+lc==0)
        doi_thu=len(big)-thang-hoa                 # kèo gốc thua trong các trận đó = cửa đối thủ ăn góc
        go=[(doi_thu,f"{no} chấp góc live",'doi_thu')]
        xiu_txt=''
        if cor and cor['x'].get('line') is not None:
            L=cor['x']['line']; du=[q for q in big if q.get('cor') is not None]
            xiu=sum(1 for q in du if q['cor']<L)
            go.append((xiu if len(du)==len(big) else -1,'Xỉu góc live','xiu'))
            xiu_txt=f", Xỉu góc {_vn(L)} {xiu}/{len(du)}"
        tb=(f", góc TB {_vn(round(sum(q['cf'] for q in big)/len(big),1))}–{_vn(round(sum(q['ca'] for q in big)/len(big),1))}"
            if big else '')
        if len(big)>=NS34_MAU:
            best=max(go,key=lambda z:z[0]); mong=''
        else:
            best=go[0]; mong=' (mẫu mỏng)'   # mẫu < 3 trận: gỡ trực tiếp bằng cửa đối thủ chấp góc live
        chon=best[1]+mong; khac=[z[1] for z in go if z is not best]
        txt=(f"⚡ GIẢ ĐỊNH NỔ SỚM (mục 34): {can} – đã vào {nm} {_sg(lc)} góc; {nm} dẫn ≥ 2 bàn trước 30' → lui về giữ tỉ số, góc yếu"
             f" • mẫu thắng ≥ 2 bàn {len(big)}/{len(R)}: {_sg(lc)} góc {thang}/{len(big)}{xiu_txt}{tb}"
             f" • gỡ: {chon}"+(f" (hoặc {', '.join(khac)})" if khac else '')+
             " • live: dẫn ≥ 2 bàn trước 30' → vào kèo gỡ, tiền ≤ kèo gốc; chưa → giữ, không gỡ")
        rec.update(doi=nm,doi_thu=no,mau=len(big),thang=thang,go=chon,khac=khac,txt=txt)
        b['ns34']=rec
        b['notes'].insert(0,txt)
        b['steps'].append(('34','áp – kèo gỡ khi nổ sớm: '+chon+' (không đổi tier)',None))


NS34H_MAU=3        # mục 34(h): ≥ 3 trận mẫu 'chết rõ' mới chọn kèo gỡ theo mẫu
NS34H_TL=0.6       # mục 34(h): kèo gỡ theo mẫu phải đạt ≥ 60% trong các trận chết rõ
NS34H_GIA=1.8      # mục 34(h): giá live tối thiểu của kèo gỡ
NS34H_TT=('hc','tot','cor','h1','card','chc')
_TEN_TT={'tot':'bàn','cor':'góc','h1':'góc H1','card':'thẻ'}
# mục 34(h): (thị trường, cửa gốc) → (kèo gỡ khác thị trường được xét theo mẫu, kèo gỡ mặc định live). cửa: 1 = Xỉu, 0 = Tài, 'x' = đội chọn
NS34H_GO={('tot',1):(('cor:tai',),'Tài bàn live'), ('tot',0):(('cor:xiu',),'Xỉu bàn live'),
          ('cor',1):(('tot:tai',),'Tài góc live'), ('cor',0):(('tot:xiu',),'Xỉu góc live'),
          ('h1',1):(('cor:tai',),'Tài góc H1 live'), ('h1',0):(('cor:xiu',),'Xỉu góc H1 live'),
          ('card',1):((),'Tài thẻ live'), ('card',0):((),'Xỉu thẻ live'),
          ('hc','x'):(('chc:doi','tot:tai','cor:tai'),'Tài bàn live'),
          ('chc','x'):(('hc:doi_thu','cor:tai'),'Tài góc live')}


def _gt(mk,q):
    """Giá trị tổng của trận mẫu cho thị trường tài/xỉu (None = thiếu số liệu)."""
    if mk=='tot':
        return None if q.get('gf') is None or q.get('ga') is None else q['gf']+q['ga']
    return q.get({'cor':'cor','h1':'h1','card':'cards'}[mk])


def _hs(mk,q):
    """Hiệu số (bàn / góc) của trận mẫu theo góc nhìn đội của mẫu."""
    a,b=('gf','ga') if mk=='hc' else ('cf','ca')
    return None if q.get(a) is None or q.get(b) is None else q[a]-q[b]


def _cua(o,side,ten):
    """Nhãn cửa của dòng o (side 0 = Tài / đội nhà). ten = (đội nhà, đội khách)."""
    L=o['x']['line']
    if o['mk'] in ('hc','chc'):
        return f"{ten[side]} {_sg(L if side==0 else -L)} {'bàn' if o['mk']=='hc' else 'góc'}"
    return f"{'Tài' if side==0 else 'Xỉu'} {_TEN_TT[o['mk']]} {_vn(L)}"


def _an(o,side,doi,q):
    """Cửa (o, side) có ăn ở trận mẫu q (q thuộc đội doi: 0 nhà, 1 khách) với mốc hiện tại không; None = thiếu số liệu."""
    L=o['x']['line']
    if o['mk'] in ('hc','chc'):
        h=_hs(o['mk'],q)
        if h is None: return None
        m=h+(L if doi==0 else -L)          # hiệu số + mốc, theo góc nhìn đội của mẫu (mốc dòng tính cho đội nhà)
        return m>0 if side==doi else m<0
    v=_gt(o['mk'],q)
    if v is None: return None
    return v>L if side==0 else v<L


def _kich_ban(mk,side,L,ten):
    """Điều kiện kích hoạt 'kèo chết sớm' (mục 34h) và mốc thời gian chờ."""
    if mk=='tot':
        return ((f"≥ {max(2,math.ceil(L)-1)} bàn trước 30'","30'") if side==1 else
                ("0–0 hết H1" if L<3 else "≤ 1 bàn hết H1","HT"))
    if mk=='cor':
        return ((f"≥ {math.ceil(L/2)} góc trước 30'","30'") if side==1 else (f"≤ {math.floor(L/4)} góc hết H1","HT"))
    if mk=='h1':
        return ((f"≥ {max(2,math.ceil(L)-1)} góc trước 25'","25'") if side==1 else ("≤ 1 góc đến 35'","35'"))
    if mk=='card':
        return ((f"≥ {math.ceil(L/2)} thẻ quy đổi hết H1","HT") if side==1 else ("0 thẻ hết H1","HT"))
    doi,doi_thu=ten[side],ten[1-side]; lx=L if side==0 else -L
    if mk=='hc':
        return ((f"{doi_thu} dẫn trước 30'","30'") if lx<=0 else (f"{doi_thu} dẫn ≥ {math.ceil(lx)+1} bàn trước HT","HT"))
    k=3 if lx<=0 else math.ceil(lx)+3
    return (f"{doi_thu} hơn {doi} ≥ {k} góc hết H1","HT")


def keo_chet_som(rows):
    """Mục 34(h) (Nam 14/12, chỉ lượt chốt T−20, mọi tab): MỌI kèo tier A/B có giá (chấp bàn, Tài/Xỉu bàn, góc FT, góc H1, thẻ,
    chấp góc chưa áp 34(a–g)) → ghi sẵn kịch bản 'kèo chết sớm' + KÈO GỠ ĐI RUNG: điều kiện kích hoạt (phút, tỉ số, số góc/thẻ),
    kèo gỡ chọn theo mẫu 10 trận (trận mẫu kèo gốc 'chết rõ' – cửa nào của các thị trường khác trong trận ăn nhiều nhất, ≥ 3 trận
    và ≥ 60%; không đạt → cửa ngược cùng thị trường live), mốc/giá live (≥ 1,80) và tiền (½ kèo gốc, tối đa bằng kèo gốc).
    Chỉ ghi chú: KHÔNG đổi tier, Ưu tiên, TOP. Ghi b['ns34h'] (cổng C34.4–C34.6) và bước '34h'."""
    for b in rows:
        if b['mk'] not in NS34H_TT or not b.get('chot') or 'steps' not in b:
            continue
        b.pop('ns34h',None)
        b['steps'][:]=[z for z in b['steps'] if z[0]!='34h']; b['notes'][:]=[n for n in b['notes'] if not n.startswith('⚡ KÈO CHẾT SỚM')]
        x,s=b['x'],b['s']
        if not ap34h(b):
            continue
        if x.get('line') is None or s.get('side') is None:
            b['steps'].append(('34h','không áp – chưa có mốc',None)); continue
        if b['mk']=='chc' and (b.get('ns34') or {}).get('ap'):
            b['ns34h']=dict(ap=False,ly_do='34a')
            b['steps'].append(('34h','không áp – đã có giả định nổ sớm 34(a–g)',None)); continue
        ap=b['t'] in ('A','B') and bool(s.get('odds'))
        if not ap:
            b['ns34h']=dict(ap=False,ly_do='tier' if b['t'] not in ('A','B') else 'gia')
            b['steps'].append(('34h','không áp – '+('tier '+b['t'] if b['t'] not in ('A','B') else 'chờ giá'),None)); continue
        mk,side,L=b['mk'],s['side'],x['line']; ten=(b['hn'],b['an'])
        if mk in ('hc','chc'):
            mau=[(side,q) for q in (b['H'] if side==0 else b['A'])]
            lx=L if side==0 else -L; nguong=-1 if mk=='hc' else -2
            chet=[(d,q) for d,q in mau if _hs(mk,q) is not None and _hs(mk,q)+lx<=nguong]
        else:
            mau=[(0,q) for q in b['H']]+[(1,q) for q in b['A']]
            chet=[(d,q) for d,q in mau if _gt(mk,q) is not None and (_gt(mk,q)-L>=1 if side==1 else L-_gt(mk,q)>=1)]
        ung=[]
        for spec in NS34H_GO[(mk,side if mk not in ('hc','chc') else 'x')][0]:
            m2,ai=spec.split(':')
            o=next((r for r in rows if r is not b and r['mk']==m2 and (r.get('x') or {}).get('line') is not None),None)
            if o is None: continue
            sd={'tai':0,'xiu':1,'doi':side,'doi_thu':1-side}[ai]
            kq=[_an(o,sd,d,q) for d,q in chet]; kq=[k for k in kq if k is not None]
            if kq:
                ung.append((sum(kq),len(kq),_cua(o,sd,ten),o['x']['line']))
        ung.sort(key=lambda z:(-z[0]/z[1],-z[1]))
        dat=[z for z in ung if z[1]>=NS34H_MAU and z[0]/z[1]>=NS34H_TL-1e-9]
        kich,moc=_kich_ban(mk,side,L,ten)
        goc=_cua(b,side,ten)
        if dat:
            best=dat[0]; go=f"{best[2]} (mốc live gần {_vn(best[3])})"; theo='mau'
        else:
            go=NS34H_GO[(mk,side if mk not in ('hc','chc') else 'x')][1].replace('<X>',ten[side]).replace('<Y>',ten[1-side])
            go+=' (mẫu mỏng)' if len(chet)<NS34H_MAU else ' (mặc định)'; theo='mac_dinh'
        bc=', '.join(f"{z[2]} {z[0]}/{z[1]}" for z in ung[:2])
        txt=(f"⚡ KÈO CHẾT SỚM (mục 34h): đã vào {goc}; chết sớm khi {kich}"
             f" • mẫu chết rõ {len(chet)}/{len(mau)}"+(f": {bc}" if bc else '')+
             f" • gỡ: {go}, giá ≥ {NS34H_GIA:.2f}".replace('.',',')+", tiền ½ kèo gốc (≤ kèo gốc)"
             f" • live: {kich} → vào gỡ; đến {moc} chưa xảy ra → giữ, không gỡ")
        b['ns34h']=dict(ap=True,kich=kich,moc=moc,mau=len(mau),chet=len(chet),go=go,theo=theo,
                        ung=[dict(cua=z[2],an=z[0],n=z[1]) for z in ung[:4]],txt=txt)
        b['notes'].insert(0,txt)
        b['steps'].append(('34h','áp – kèo chết sớm, gỡ: '+go+' (không đổi tier)',None))


R37_GOC={'A':1.0,'B':1.0,'C+':0.5}   # mục 37(b): mức gốc theo tier (C = không vào)
R37_CONG={'A':0.3,'pri1':0.3,'nhom_tot':0.2}   # tier A; Ưu tiên 1; chấp bàn hoặc Tài bàn (ổn định tốt 3 tuần)
R37_TRU={'nhom_xau':0.5,'30c':0.5}   # chấp góc FT, Xỉu góc FT, Tài góc H1, thẻ (ổn định xấu 3 tuần); mục 30(c) phản bác
R37_TRAN=2.5; R37_TRAN_KEO=2.0   # trần mỗi trận / mỗi kèo


def r_goi_y(rows):
    """Mục 37(b) (Nam 15/12, CHỈ lượt chốt T−20, mọi tab): số R GỢI Ý cho từng kèo tier A/B/C+ để Nam tham khảo
    (Nam tự quyết số R vào; phân tích trước trận đo RR theo tier mục 17). Không đổi tier, Ưu tiên, TOP. Ghi b['r37']."""
    for b in rows:
        b.pop('r37',None)
        if (not b.get('chot') or 'steps' not in b or b.get('t') not in R37_GOC or not (b.get('s') or {}).get('odds')
                or _tu_ngay(b,RDX.NGAY.isoformat())):   # từ 24/12: R đề xuất mục 46 thay
            continue
        mk,side=b['mk'],b['s'].get('side')
        r=R37_GOC[b['t']]; ly=[f"{b['t']} {_vn(r)}R"]
        if b['t']=='A': r+=R37_CONG['A']; ly.append('tier A +0,3')
        if b.get('pri')==1: r+=R37_CONG['pri1']; ly.append('Ưu tiên 1 +0,3')
        if mk=='hc' or (mk=='tot' and side==0):
            r+=R37_CONG['nhom_tot']; ly.append(('chấp bàn' if mk=='hc' else 'Tài bàn')+' +0,2')
        if mk in ('chc','card') or (mk=='cor' and side==1) or (mk=='h1' and side==0):
            r-=R37_TRU['nhom_xau']; ly.append({'chc':'chấp góc','card':'thẻ','cor':'Xỉu góc FT','h1':'Tài góc H1'}[mk]+' −0,5')
        if mk=='chc' and b.get('style_contra'):
            r-=R37_TRU['30c']; ly.append('mục 30(c) phản bác −0,5')
        b['r37']=dict(r=round(min(R37_TRAN_KEO,max(0.0,r)),1),ly=ly)
    co=sorted((b for b in rows if b.get('r37')),key=lambda o:(ORD[o['t']],-(1 if o.get('pri') else 0),-((o['s'].get('ev')) or 0)))
    tong=0.0
    for b in co:
        con=max(0.0,round(R37_TRAN-tong,1))
        if b['r37']['r']>con:
            b['r37']['ly'].append(f'trần {_vn(R37_TRAN)}R/trận → {_vn(con)}R'); b['r37']['r']=con
        tong+=b['r37']['r']
    for b in rows:
        if b.get('r37'):
            b['r37']['txt']=f"R gợi ý {_vn(b['r37']['r'])}R ("+', '.join(b['r37']['ly'])+')'


def rank(matches,slot_of):
    """Mục 9: tối đa 2 Ưu tiên/trận, 2 TOP/khung, thẻ tính riêng."""
    from khuon.nguon import apply

    slots={}
    for mid,rows in matches.items():
        for b in rows:
            for key in ('pri','top','dp'):
                b.pop(key,None)
            apply(b)
            b['rank_reason']=kiem_uu_tien(b)
        gia_dinh_no_som(rows)   # mục 34: chỉ lượt chốt, sau cổng nguồn, chỉ ghi chú (trước mục 9)
        keo_chet_som(rows)      # mục 34(h): mọi kèo A/B lượt chốt – kịch bản chết sớm + kèo gỡ đi rung, chỉ ghi chú
        eligible=[b for b in rows if b['mk']!='card' and b['t'] in ('A','B')
                  and b['s']['odds'] and not b.get('abn') and not b['rank_reason']]
        _order(eligible)
        for i,b in enumerate(eligible):
            if i>=2:
                b['dp']=True
                continue
            b['pri']=i+1
            if b['s']['odds'] and not b.get('noTOP') and not ap40(b):   # mục 40(d): bỏ nhãn TOP từ 22/12
                slots.setdefault(slot_of[mid],[]).append(b)
        picks=eligible[:2]
        hc=next((b for b in picks if b['mk']=='hc'),None)
        under=next((b for b in picks if b['mk']=='tot' and b['s']['side']==1),None)
        if hc and under and (hc['x']['line'] if hc['s']['side']==0 else -hc['x']['line'])>0:
            for b in (hc,under):
                if 'notes' in b:
                    b['notes'].append('Mục 14(3): hai ưu tiên cùng kịch bản cửa dưới nhận chấp + Xỉu bàn, có tương quan')
    for sl,c in slots.items():
        _order(c)
        for i,b in enumerate(c[:2]):
            b['top']=f'★ TOP {i+1} khung {sl}'
    for rows in matches.values():
        r_goi_y(rows)   # mục 37(b): chỉ lượt chốt của trận trước 24/12
        RDX.gan(rows)   # mục 46: R đề xuất mọi kèo của trận từ 24/12, sau Ưu tiên/TOP, không đổi tier/nhãn
        for b in rows:
            if 'steps' not in b:
                continue
            k=b['rank_reason'] or ('thẻ RR riêng' if b['mk']=='card' else 'ngoài tiêu chí xếp hạng')
            if b.get('pri'):
                k=f"Ưu tiên {b['pri']}"+(f" • {b['top']}" if b.get('top') else '')
                k+=' • đã qua mục 26(e)' if b.get('chot') else ' • sơ bộ, kiểm kép lúc chốt'
            b['steps'].append(('9',k,None))
            if b['rank_reason']:
                b['notes'].append('Mục 9: '+k)
