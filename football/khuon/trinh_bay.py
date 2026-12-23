"""KHUÔN GHI SHEET CHUNG (mục 10, 17, 0c): cùng câu chữ cho mọi tab – AS:AY (kèo, odds, mẫu, căn cứ, tier, nguồn, kết luận + dòng 'Đã kiểm quy chuẩn'),
BB:BJ (danh sách kèo), BL (lối đá/thẻ/chấp góc), BK (đội hình mục 27); AV có thêm % đối đầu mục 31 (dòng chấp bàn: tóm tắt H2H + cờ)."""
import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gen3 import line_text,f2,pc,sg,lg
from corner_style import verdict_flags
from rules import h2h as H2H
from khuon import gon as GON
from khuon.giai import mau_tran_kick
from rules import keo_mo_rong as MR
from rules import la_liga_44 as L44
NM={'hc':'Chấp bàn FT','tot':'Tài/Xỉu bàn FT','cor':'Góc FT','h1':'Góc H1','card':'Thẻ FT (vàng + 2×đỏ)','chc':'Chấp góc FT',**MR.TEN}
def chk(steps,status=None):
    def result(m,k,d):
        if status and m in status and status[m]!='✓':
            return status[m]+(' → '+d if d and status[m]=='thiếu dữ liệu' else '')
        if status and m in status:
            return '→ '+d if d else '= '+k.removeprefix('tier ') if m=='8' else '✓'
        if k.startswith(('thiếu dữ liệu','chưa có','mới 1 lần giá','chờ số liệu','không đủ số liệu','trọng tài thiếu mẫu','không có trận đủ điều kiện')):
            return 'thiếu dữ liệu'+(' → '+d if d else '')
        if k.startswith(('chưa đánh giá','chờ tích hợp','không áp')): return k.split(' – ',1)[0]
        if m=='9': return k
        if d: return '→ '+d
        if m=='8': return '= '+k.replace('tier ','')
        return '✓'
    return ' • Đã kiểm quy chuẩn: '+'; '.join(f"{m} {result(m,k,d)}" for m,k,d in steps)
def moc_hien_thi(moc):
    return ("%.1f"%moc).replace(".",",") if moc%0.5==0 else lg(moc)
def vn_num(t): return re.sub(r'(\d)\.(\d)',r'\1,\2',t) if isinstance(t,str) else t
def full_names(lab): a,b=lab.split(' – '); return a.replace(' (Nhà)',''),b.replace(' (Khách)','')
def cua_chc(b):
    x,s=b['x'],b['s']; l=x['line'] if s['side']==0 else -x['line']; tn=b['hn'] if s['side']==0 else b['an']
    return f"{tn} {('+' if l>0 else '')+lg(l) if l!=0 else '0'} góc FT"
def base_of(b):
    x,s,kv=b['x'],b['s'],b['kv']
    if x.get('b44'):   # mục 44 (La Liga): 6 tiêu chí thay 'mẫu/mô hình'
        c,base=base_of(dict(b,x={k:v for k,v in x.items() if k!='b44'}))
        return c,vn_num(L44.chu_ay(c,b,base.rsplit(' • ',1)[1]))
    if b['mk']=='chc':
        c=cua_chc(b); kvs=f"kỳ vọng góc {lg(round(kv['ch'],1))}–{lg(round(kv['ca_'],1))}"
        return c,(f"{c} @{f2(s['odds'])} • mẫu {pc(s['ps'])} / hòa vốn {pc(1/s['odds'])} • EV {sg(s['ev'])} (mô hình {pc((s['evm']+1)/s['odds'])}) • {kvs}" if s['odds'] else f"{c} (chờ giá) • mẫu {pc(s['ps'])} • mô hình {pc(s['pm'])} • {kvs}")
    return line_text(b['mk'],x,s,b['hn'],b['an'],kv)
def reason_c(b):
    s=b['s']
    if b['x'].get('b44'): return L44.ly_do(b)
    ha=[f"hạ theo mục {m}" for m,k,d in b.get('steps',[]) if d in('C+','C') and m not in('15',)]
    if ha and s['odds'] is not None and (s['ev'] or 0)>=0.02: return '; '.join(dict.fromkeys(ha))
    if s['odds'] is None: return 'chờ giá (mục 6: không tự đoán giá)'
    if s['evm'] is not None and s['evm']<=0: return 'mô hình ngược chiều'
    if s['pf'] and s['ps']<=s['pf']: return 'mẫu không nghiêng hơn thị trường'
    if (s['ev'] or 0)<0.02:
        return 'EV dưới 2% sau khi co mẫu về thị trường'
    if s['odds']<1.65:
        return 'giá dưới 1,65 (mục 18b)'
    if s['psa']<1/s['odds']+0.03:
        return f"mẫu co {pc(s['psa'])} chưa hơn hòa vốn {pc(1/s['odds'])} đủ 3 điểm"
    return 'chưa đạt đồng thời các điều kiện mục 8/18b'
def au_of(b):
    mk,x,H,A=b['mk'],b['x'],b['H'],b['A']; h_,a_=b['hn'],b['an']
    if mk=='chc':
        f=lambda R:', '.join(('+' if v>0 else '')+str(int(v)) for v in [q['cf']-q['ca'] for q in R if q.get('cf') is not None])
        return f"Hiệu số góc {len(H)}/{len(A)} trận – {h_}: {f(H)}; {a_}: {f(A)}."
    if mk=='hc':
        f=lambda R:', '.join(('+' if v>0 else '')+str(v) for v in [q['gf']-q['ga'] for q in R])
        return f"Hiệu số {len(H)}/{len(A)} trận – {h_}: {f(H)}; {a_}: {f(A)}."
    if MR.la_mo_rong(mk): return au_mo_rong(b)
    key={'tot':None,'cor':'cor','h1':'h1','card':'cards'}[mk]; L=x['line']
    def vals(R): return [(q['gf']+q['ga']) if mk=='tot' else q[key] for q in R if (mk=='tot' or q.get(key) is not None)]
    def d(nm,v): return f"{nm} TB {lg(round(sum(v)/len(v),1))}, Tài {sum(1 for z in v if z>L)}/{len(v)}" if v else f"{nm} không có số liệu"
    moc='mốc' if b['s']['odds'] else 'mốc tham chiếu mô hình'
    return f"Mẫu VĐQG + cúp châu lục ({len(H)}–{len(A)} trận; {moc} {lg(L)}): {d(h_,vals(H))}; {d(a_,vals(A))}."
def au_mo_rong(b):
    """Mục 39: mẫu của kèo mở rộng (AU) – tỷ lệ/TB từng đội trên mẫu 15 trận."""
    mk,x,H,A=b['mk'],b['x'],b['H'],b['A']; h_,a_=b['hn'],b['an']; L=x['line']
    if mk=='hc_h1':
        f=lambda R:', '.join(('+' if v>0 else '')+str(v) for v in [q['g1f']-q['g1a'] for q in R if q.get('g1f') is not None])
        return f"Hiệu số H1 {MR.so_mau(mk,H,A)[0]}/{MR.so_mau(mk,H,A)[1]} trận – {h_}: {f(H)}; {a_}: {f(A)}."
    vh=[v for v in (MR.gia_tri(mk,q,True) for q in H) if v is not None]
    va=[v for v in (MR.gia_tri(mk,q,False) for q in A) if v is not None]
    moc='mốc' if b['s']['odds'] else 'mốc tham chiếu mô hình'
    if mk=='btts':
        d=lambda nm,v:f"{nm} BTTS {sum(v)}/{len(v)}" if v else f"{nm} không có số liệu"
        return f"Mẫu VĐQG + cúp châu lục ({len(H)}–{len(A)} trận): {d(h_,vh)}; {d(a_,va)}."
    nhan={'tgn':(f'góc {h_} được hưởng',f'góc {a_} để đối thủ hưởng'),'tgk':(f'góc {h_} để đối thủ hưởng',f'góc {a_} được hưởng'),
          'tot_h1':(f'{h_} bàn H1',f'{a_} bàn H1')}[mk]
    d=lambda nm,v:f"{nm} TB {lg(round(sum(v)/len(v),1))}, Tài {sum(1 for z in v if z>L)}/{len(v)}" if v else f"{nm} không có số liệu"
    return f"Mẫu VĐQG + cúp châu lục ({len(vh)}–{len(va)} trận; {moc} {lg(L)}): {d(nhan[0],vh)}; {d(nhan[1],va)}."
def truoc_tran(b,muc=0):
    """muc 0 đầy đủ; muc ≥ 1 rút gọn chữ mục tiêu (C32.2 – ô AV chấp bàn không vượt GIOI_HAN['AV_hc'])."""
    teams=b.get('luc_luong') or (None,None)
    sched=b.get('sched') or (None,None)
    het=(b.get('tinh_chat') or {}).get('het_dong_luc_doi') or []
    luc_luong=[]; lich=[]
    raws=b.get('xi_chi_tiet') or (None,None)
    for nm,ll,S,raw in zip((b['hn'],b['an']),teams,sched,raws):
        luc_luong.append(GON.luc_luong(nm,ll,raw))
        S=S or {}
        rest=S.get('rest')
        nghi=f"nghỉ {lg(round(rest,1))} ngày" if rest is not None else 'thiếu dữ liệu – chưa xác định trận trước'
        nxt=S.get('next') or 'thiếu dữ liệu – nguồn chưa ghi trận kế tiếp đủ điều kiện'
        bxh=S.get('rank') or 'thiếu dữ liệu – nguồn chưa có BXH'
        a=('mệt' if S['tired'] else 'không cờ mệt') if rest is not None else 'chưa đánh giá mệt'
        b_=('nguy cơ xoay tua' if S['rot'] else 'không cờ xoay tua') if S.get('next') else 'chưa đánh giá xoay tua'
        goal=S.get('goal') or 'thiếu dữ liệu – chưa có mục tiêu được xác nhận'
        if S.get('goal') and not (S.get('goal_confirmed',True) or S.get('goal_basis')=='BXH'):
            goal+='; thiếu dữ liệu – '+S['goal_reason']
        goal=GON.muc_tieu_gon(goal,muc)
        c='hết động lực đã xác nhận' if nm in het else 'chưa có căn cứ gắn cờ hết động lực'
        lich.append(GON.lich(f"{nm}: {nghi}, kế tiếp {nxt}, BXH {bxh}, mục tiêu {goal}, (a) {a}, (b) {b_}, (c) {c}"))
    return 'Mục 7: '+' | '.join(luc_luong)+'\nMục 23: '+' | '.join(lich)
def av_of(b):
    s=b['s']
    t=f"Gộp {pc(s['ps'])} (mẫu) / mô hình {pc(s['pm'] if not s['odds'] else (s['evm']+1)/s['odds'])}"+(f" so với hòa vốn {pc(1/s['odds'])}; thị trường (bỏ biên) {pc(s['pf'])}" if s['odds'] and s['pf'] else '')+'.'
    if b['x'].get('b44'): t=L44.chu_av(b)
    if b['mk'] in ('hc','tot') and b.get('xg'):
        parts=[]
        for name,xg in zip((b['hn'],b['an']),b['xg']):
            parts.append(f"{name} {xg['n']}/{mau_tran_kick(b.get('kick'))}, xG ghi/lọt {f2(xg['xgf'])}/{f2(xg['xga'])} – "+
                         ('trộn 50%' if xg['n']>=6 else 'dưới 6 trận, chưa trộn') if xg else
                         f'{name} thiếu dữ liệu – chưa có xG mẫu')
        t+=' Mục 22: '+' | '.join(parts)+'.'
    if b['mk']=='hc': t+=f" Elo {round(b['elo'][0])}–{round(b['elo'][1])} (mục 25, chênh {round(b['elo'][0]+65-b['elo'][1]):+d} tính sân nhà)."
    if b['mk']=='card' and b.get('card') and b['card'].get('ref'):
        r=b['card']['ref']
        if r.get('ryc'): t+=f" Trọng tài {r['name']}: {lg(r['ryc'])} vàng/trận (TB giải {lg(r['ravg'])}, {r['rm']} trận)."
        else: t+=f" Trọng tài {r.get('name') or 'chưa công bố'}: chưa có số liệu."
    t+='\n'+H2H.ghi_buoc(b)
    if b['mk']=='hc':
        hh=b.get('h2h')
        if hh: t+='\n'+hh['txt']
        cap=GON.GIOI_HAN['AV_hc']
        for muc in range(4):            # C32.2: rút gọn dần chữ mục tiêu khi ô vượt giới hạn, giữ đủ mục 7/23
            tt=t+'\n'+truoc_tran(b,muc)
            if len(tt)<=cap: break
        t=tt
        if len(t)>cap and b['x'].get('b44'): t=t.replace(L44.chu_av(b),L44.chu_av(b,ngan=True),1)
    return t
def bk_text(b,raw):
    """Mục 27(d) + 32: cột BK gọn – sơ đồ, chỉ số, độ khớp XI; không liệt kê cả 11 người.
    Mục 32(b): ô BK không vượt GON.GIOI_HAN['BK']; nếu bản đầy đủ quá dài thì rút gọn dần
    (nhãn chỉ số ngắn → tên vào/ra XI tối đa 3 người/đội → chỉ % khớp + số trụ cột lệch),
    giữ đủ sơ đồ, ba chỉ số, độ khớp XI, cảnh báo trụ cột và lý do thiếu dữ liệu."""
    cap=GON.GIOI_HAN['BK']
    txt=''
    for muc in range(4):
        txt=_bk_text(b,raw,muc)
        if len(txt)<=cap: return txt
    return txt
def _bk_text(b,raw,muc=0):
    out=[]
    ll=b.get('luc_luong') or (None,None)
    for r,nm,personnel in zip(raw,(b['hn'],b['an']),ll):
        if not r:
            out.append(f"{nm}: chưa đủ dữ liệu – "+b.get('ly_do_doi_hinh','chưa có hồ sơ trận mẫu mục 1 hoặc tình trạng lực lượng'))
            continue
        ch=r.get('fm_pred_type')=='standard' and not r.get('unconfirmed')
        def idx(part):
            x=r['idx'][part]
            v=x.get('rel_fm')
            rel=x['rel'] if v is None else (v if ch else (x['rel']+v)/2)
            label=(('YẾU HƠN mẫu' if rel<=0.90 else 'MẠNH HƠN mẫu' if rel>=1.10 else 'tương đương mẫu') if muc==0
                   else ('yếu hơn' if rel<=0.90 else 'mạnh hơn' if rel>=1.10 else '≈ mẫu'))
            return f"{lg(round(rel,2))} ({label})"
        so_do=(personnel or {}).get('so_do') or '-'.join(str(r['shape'][g]) for g in ('DEF','MID','FWD'))
        mode='XI chính thức' if ch else ('mô phỏng + XI dự kiến' if r.get('agree') is not None else 'mô phỏng')
        out.append(f"{nm} {so_do} ({mode}): tấn công {idx('att')} • phòng ngự {idx('def')} • tổng {idx('all')}"
                   +(f" • khớp XI dự kiến {r['agree']}/11" if r.get('agree') is not None and not ch else ''))
        if ch:
            out[-1]+=' • '+(GON.doi_chieu_xi(r,True) if muc>=3 else GON.doi_chieu_xi(r,toi_da=3) if muc==2 else doi_chieu_xi(r))
        else:
            db=GON.du_bi(r,personnel)
            if db: out[-1]+=' • trụ cột có thể dự bị: '+', '.join(db[:GON.TRU_COT_TOI_DA])
        if r.get('unconfirmed'):
            reason='XI chính thức có cầu thủ ngoài mẫu' if r.get('official_unknown') else 'chưa có XI dự kiến/chính thức đủ để đối chiếu'
            out[-1]+=f" • thiếu dữ liệu – {reason} (chỉ số sơ bộ)"
    return 'ĐỘI HÌNH (mục 27) • '+' | '.join(out)
def doi_chieu_xi(r, ngan=False):
    return GON.doi_chieu_xi(r, ngan)


def payload(MATCH,ser,src_txt):
    from rules import r_de_xuat as RDX, rr_tier as RT
    PAY={}
    for mid,bs in MATCH.items():
        hasB=any(o['t'] in('A','B') and o['mk']!='card' and not o.get('abn') for o in bs)
        for b in bs:
            s=b['s']; c,base=base_of(b); t=b['t']; notes=list(b['notes']); pre=[]
            if not s['odds']:
                base='Tham chiếu mô hình • '+base.split(' • ',1)[1]
                if any(m=='8' and 'B chờ giá' in k for m,k,_ in b['steps']):
                    pre.append('đủ B chờ giá')
            if b.get('nodata') is not None: pre.append(notes.pop(0))
            if b.get('abn'): pre.append(next((n for n in notes if n.startswith('⚠')),'⚠ KÈO BẤT THƯỜNG')); notes=[n for n in notes if not n.startswith('⚠')]
            if b['mk']=='hc' and not hasB:   # mục 9 'KHÔNG VÀO'; C+ ở kèo KHÁC ghi rõ tên kèo để không đọc nhầm thành tier dòng này (C09.7)
                khac=[NM[o['mk']] for o in bs if o is not b and o['t']=='C+' and o['mk']!='card']
                pre.append('KHÔNG VÀO Ưu tiên/TOP (trận không có A/B)'+((' • C+ ở kèo khác: ' if b.get('rdx') else ' • C+ ½R ở kèo khác: ')+', '.join(dict.fromkeys(khac)) if khac else ''))
            if b['mk']=='card':
                if b.get('card_pri'): pre.append('Thẻ ưu tiên (mục 29, RR riêng)')
                core=f"{base} • kèo thẻ RR riêng (mục 29) • tier {t}"+('' if t in('A','B') else (f" • {RDX.chu(RDX.r_cua(b))}" if t=='C+' and b.get('rdx') else ' • ½R' if t=='C+' else ' • không vào'))
            elif t in('A','B'):
                if b.get('pri'): pre.append(f"Ưu tiên {b['pri']}")
                if b.get('top'): pre.append(b['top'])
                core=base+(' • tier B dự phòng (trận đã đủ 2 ưu tiên)' if b.get('dp') else '')
            elif t=='C+': pre.append(RDX.chu_ay(b) if b.get('rdx') else 'C+ • ½R'); core=base+(' • '+L44.ly_do(b) if b['x'].get('b44') else f" • mẫu (co về thị trường) {pc(s['psa'])}, giá ≥ 1,65 (mục 18b)")
            else: core=base+' • '+reason_c(b)+' • '+(RDX.chu_ay(b) if b.get('rdx') else 'C • không vào')
            if b.get('r37'):   # mục 37(b) + Nam 19/12: R gợi ý lượt chốt = vốn tính RR (khung A5 đọc cụm này)
                pre.append(RT.o_r37(b['r37']['r']))
            if b.get('rdx') and t in ('A','B'):   # mục 46: R đề xuất = vốn tính RR
                pre.append(RDX.chu_ay(b))
            if b.get('lineup_review'):
                notes.append('Mục 27(f): '+b['lineup_review'])
            if b['mk']=='hc': notes.insert(0,f"Mục 25: Elo gốc {round(b['elo'][0])}–{round(b['elo'][1])}")
            ay=' • '.join(pre+[core]+notes)+chk(b['steps'],b.get('kiem'))+(f" • [Thử mục 8 (a)(b); tier cách cũ: {b['t_old']}]" if b.get('t_old') and b['mk']!='card' else '')+'.'
            ay=GON.rut_gon_ay(ay)   # mục 32 C32.2: rút cụm dài khi vượt giới hạn
            fh,fa=full_names(b['lab']); x=b['x']
            c1,c2=MR.hai_cua(b['mk'],fh,fa) if MR.la_mo_rong(b['mk']) else (fh,fa) if b['mk'] in('hc','chc') else ('Tài','Xỉu')
            o1,o2=x['sides'][0]['odds'],x['sides'][1]['odds']
            thi_truong=[moc_hien_thi(x['line']),c1,o1 or '',c2,o2 or ''] if o1 or o2 else ['']*5
            odl=[ser,b['time'],f"{b['time']} • {b['lab']}",NM[b['mk']],*thi_truong]
            if b['mk'] in('cor','h1'):
                v,why=verdict_flags('Tài' if s['side']==0 else 'Xỉu',b['flags'] or [])
                m=b['cs'].get('m') or {}
                if not m or (b['mk']=='h1' and m.get('h1') is None): v='chưa đánh giá'
                tail=f" • Kèo đang chọn: {c}{(' @'+f2(s['odds'])) if s['odds'] else ''} (tier {t}) → lối đá {v.upper() if v=='phản bác' else v}"+(': điểm cộng (không nâng tier)' if v=='ủng hộ' else '')
                bl=(b['cs']['txt'] if b['mk']=='cor' else (f"Góc H1 theo lối đá: {lg(round(m['h1'],1))} (FT {lg(round(m['tot'],1))})" if m.get('h1') is not None else b['cs']['txt']+' • Góc H1 theo lối đá: thiếu dữ liệu – chưa có tỷ lệ góc H1 đủ hai phía'))+(tail if s['odds'] else '')
            elif b['mk']=='chc':
                kq=next((k for mm,k,d in b['steps'] if mm=='30(c)'),'')
                bl=f"Chấp góc (mục 30): kỳ vọng mô hình {lg(round(b['kv']['ch'],1))}–{lg(round(b['kv']['ca_'],1))} • {b['cs']['txt']}"+(f" • kèo đang chọn {c} (tier {t}) → cờ lối đá: {kq}" if s['odds'] else '')
            elif b['mk']=='card': bl='KÈO THẺ (mục 29, RR riêng): '+next((k for mm,k,d in b['steps'] if mm in('29','29(g)')),'')
            else: bl=''
            bl=GON.bl_gon(bl,b['cs']['txt'])
            mau=sorted({q.get('lg') for q in b['H']+b['A'] if q.get('lg')})
            nguon=' • '.join(filter(None,(src_txt,b.get('price_src'),b.get('nguon_tran'),b.get('h2h_nguon'),b.get('nguon_ft'),b.get('nguon_h1'))))
            PAY.setdefault(b['tab'],{})[b['row']]=dict(mau=mau,price_src=b.get('price_src'),mk=b['mk'],
                asy=[c if s['odds'] else '',s['odds'] or '',vn_num(au_of(b)),vn_num(av_of(b)),t,GON.ax(b),vn_num(ay)],odl=odl,bl=vn_num(bl),nguon_chi_tiet=nguon,
                bk=vn_num(b.get('bk')) if b['mk']=='hc' else None,lab=b['lab'],ser=ser,
                pri=b.get('pri'),top=b.get('top'),t=t,mid=mid,fotmob=b.get('fotmob'),chot=b.get('chot'),steps=b['steps'],abn=b.get('abn'),identity=b.get('identity'),kiem=b.get('kiem'),nguon_muc=b.get('nguon_muc'),
                **({'ns34':b['ns34']} if b.get('ns34') is not None else {}),   # mục 34 (cổng C34)
                **({'ns34h':b['ns34h']} if b.get('ns34h') is not None else {}))   # mục 34(h) (cổng C34.4–C34.6)
    return PAY
