"""BƯỚC 2 – PHÂN TÍCH (một lệnh cho mọi giải, mọi ngày):
  A1_META=results/a1_meta.json python3 -B khuon/chay.py --ngay 2026-11-29 --giai PL,LL,BL,J1 --so-do <so_do.json> --doc-lai <doc_lai.json> [--tran Arsenal]
Đầu vào giá: khuon/gia/<ngay>/pinnacle_<mã odds>.json (Odds API, mới nhất), pinnacle_<mã odds>_truoc.json (lần trước – mục 14(1)),
             khuon/gia/<ngay>/nguoi_dung.json (giá góc FT/góc H1/thẻ/chấp góc người dùng gửi).
--doc-lai: các vùng ô đã đọc theo cấu hình khuon/giai.py. --so-do kiểm chéo sơ đồ dòng khi có.
Đầu ra: engine, sheet_engine và ke_hoach_ghi_<dd-mm>.json (mảng {cell, value})."""
import json,os,sys,math,argparse,datetime as dt
sys.dont_write_bytecode=True
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT); sys.path.insert(0,ROOT)
from rules import a1_sync, cong_chan
from model import evaluate,chc_eval,mo_rong_eval
from rules import keo_mo_rong as MR
from gen3 import best
from rules.engine import grade,ghi_kiem_du_lieu,rank,pts5,so_mau_15
from rules import h2h as H2H
from rules import thu_36 as TH36
from rules import la_liga_44 as L44
from rules import co_odds as CO, diem_xi as DXI, doi_tier as DT, gia_toi_thieu as GTT, loai_keo as LK, nhan_r as NR, phong_do_thu as PDT, quant_b as QB, quant_b2 as QB2, r_de_xuat as RDX
from rules import registry as REG
from khuon.giai import GIAI, mau_tran_kick
from khuon import nguon as NG
from khuon.nap import nap_ngay,mean_fouls
from khuon.dinh_danh import cung_tran, doi_key, dong_keo, khoa_keo, utc
from khuon.ke_hoach import dia_chi
from khuon import hien_thi as HT
from khuon.trinh_bay import payload,bk_text,chk,doi_chieu_xi
from khuon import gon as GON
from khuon.phong_do import du_lieu
from pathlib import Path
from functools import lru_cache
ap=argparse.ArgumentParser(); ap.add_argument('--ngay',required=True); ap.add_argument('--giai',required=True); ap.add_argument('--tran',action='append'); ap.add_argument('--chot',action='store_true'); ap.add_argument('--ban-truoc'); ap.add_argument('--so-do'); ap.add_argument('--ma-tep',help='hậu tố tệp kết quả (mặc định dd-mm)')
ap.add_argument('--doc-lai',required=True,help='JSON các vùng đã đọc để mô phỏng AQ:BL, BP:CO và BP:BZ')
ap.add_argument('--thu-muc-ket-qua',type=Path,default=Path('results'))
ap.add_argument('--thu-muc-gia',type=Path,help='thư mục giá của ngày')
ap.add_argument('--bien-ban',type=Path,help='biên bản kiểm kỹ thuật, kể cả khi cổng chặn')
ap.add_argument('--ho-so-chot',help='hồ sơ engine đã ghi để khóa định danh dòng khi chốt')
a=ap.parse_args()
try:
    QC=a1_sync.require(os.environ.get('A1_META'),os.environ.get('A1_NOTES'))
except a1_sync.Lech as exc:
    cong_chan.bao_loi([str(exc)],a.bien_ban)
NGAY=a.ngay; D=dt.date.fromisoformat(NGAY); DK=a.ma_tep or D.strftime('%d-%m'); SER=(D-dt.date(1899,12,30)).days
GD=a.thu_muc_gia or Path(f'khuon/gia/{NGAY}')
if D<dt.date(2026,12,4):
    cong_chan.bao_loi(['Ngày trước 04/12/2026: dùng hồ sơ lịch sử đã lưu'])
# Mục 44: bộ quy chuẩn riêng La Liga – hết hạn chạy thử mà chưa ổn thì dừng chờ Nam; nạp số liệu các trận vừa đá xong.
_LL44=[m for m in a.giai.split(',') if L44.ap(m,'hc',NGAY+'T12:00:00+07:00')]
if _LL44:
    if (ly:=L44.chan_han(NGAY)):
        cong_chan.bao_loi([ly+' (giải khác: chạy lại không kèm LL)'],a.bien_ban)
    _n44,_canh44=L44.nap_moi()
    print(f'[mục 44] sổ La Liga thêm {_n44} trận'+(' • CẢNH BÁO: '+'; '.join(_canh44) if _canh44 else ''),file=sys.stderr)
# Mục 33(d): gói Antigravity của ngày (nếu có) – cổng C33 kiểm khuôn rồi chuyển vào chỗ bộ máy đọc; không có gói → như cũ.
from khuon import anti as ANTI
try:
    ANTI_NAP=ANTI.nap(NGAY,thu_muc_gia=GD,giai=set(a.giai.split(',')))
except ANTI.LoiGoi as exc:
    cong_chan.bao_loi([str(exc)],a.bien_ban)
if ANTI_NAP:
    print(f"[Anti] {len(ANTI_NAP['goi'])} gói, {ANTI_NAP['tran']} trận; giá Pinnacle bàn từ gói: {ANTI_NAP['gia_pinnacle'] or 'không đổi'}",file=sys.stderr)
UO=json.load(open(f'{GD}/nguoi_dung.json')) if os.path.exists(f'{GD}/nguoi_dung.json') else {}
TC=json.load(open(f'rules/tinh_chat_{DK}.json')) if os.path.exists(f'rules/tinh_chat_{DK}.json') else {}
BEFORE=cong_chan.doc_bat_buoc(a.doc_lai,a.bien_ban)
from tools.doc_ban_doc import bo_sung as _bo_sung_doc
BEFORE=_bo_sung_doc(BEFORE,a.giai.split(','))   # mục 17: thiếu khung/dải → đọc bổ sung chuẩn (chỉ GET)
CELLS,_=cong_chan.ban_doc(BEFORE)
SO=cong_chan.doc_bat_buoc(a.so_do,a.bien_ban) if a.so_do else {}
BASE=cong_chan.doc_bat_buoc(a.ho_so_chot,a.bien_ban) if a.ho_so_chot else []
KNOWN={tuple(b['identity']):b['row'] for b in BASE if b.get('identity')}
if len(KNOWN)!=sum(bool(b.get('identity')) for b in BASE):
    cong_chan.bao_loi(['Hồ sơ chốt trùng khóa ngày/trận/thị trường/đội'])

OUT=a.thu_muc_ket_qua
_BAN_TRUOC=cong_chan.doc_bat_buoc(a.ban_truoc,a.bien_ban) if a.ban_truoc else []
PREV={x['mid']:x.get('xi') for x in _BAN_TRUOC if x['mk']=='hc'}
PREV_DXI={x['mid']:[(q or {}).get('diem_xi') for q in x.get('xi_chi_tiet') or (None,None)] for x in _BAN_TRUOC if x['mk']=='hc'}   # điểm đội hình mô phỏng, khóa trước giờ công bố
# Nam 11/12 (3.4): giá/mốc lần phân tích trước để lượt chốt so – engine.gia_nguoc
PREV_GIA={(x['mid'],x['mk']):dict(line=x.get('line'),side=x.get('side'),odds=x.get('odds')) for x in _BAN_TRUOC}
for _ma in a.giai.split(','):
    if a.so_do and _ma not in SO:
        cong_chan.bao_loi([f'{a.so_do}: sơ đồ dòng chưa có tab {_ma}'])
    col=GIAI[_ma]['cot']
    seen=CELLS[GIAI[_ma]['tab']]
    for row,day,label in SO.get(_ma,[]):
        if (not cong_chan.equal_cell(seen.get(f'{col["ngay"]}{row}'),day)
                or seen.get(f'{col["tran"]}{row}')!=label):
            cong_chan.bao_loi([f'{a.so_do}: {_ma} dòng {row} lệch bản đọc {a.doc_lai}'])
def pin(path,hn,an,kick):
    try:
        entries=json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError,ValueError):
        return None
    if not isinstance(entries,list):
        return None
    for event in entries:
        try:
            if not cung_tran(hn,an,kick,event['home_team'],event['away_team'],event['commence_time']):
                continue
            book=next(b for b in event['bookmakers'] if b['key']=='pinnacle')
        except (KeyError,TypeError,ValueError,StopIteration):
            continue
        price=dict(stamp=book.get('last_update'),source=event.get('nguon','Odds API'),
                   http=event.get('http'),giu_gia_truoc=event.get('giu_gia_truoc'))
        for market,name,first,second in (('hc','spreads',event['home_team'],event['away_team']),
                                        ('tot','totals','Over','Under')):
            try:
                offers=next(m['outcomes'] for m in book['markets'] if m['key']==name)
                offers={x['name']:x for x in offers}
                a,b=offers[first],offers[second]
                line,one,two=(float(a['point']),float(a['price']),float(b['price']))
                other=float(b['point'])
            except (KeyError,TypeError,ValueError,StopIteration):
                continue
            if (all(math.isfinite(v) for v in (line,one,two,other)) and min(one,two)>1
                    and line==(-other if market=='hc' else other)):
                price[market]=(line,one,two)
        return price
    return None


def snapshot_ok(price,market,closing):
    if not price or not price.get(market) or not price.get('stamp'):
        return False
    if not closing:
        return True
    try:
        age=(dt.datetime.now(dt.timezone.utc)-utc(price['stamp'])).total_seconds()
    except ValueError:
        return False
    return not price.get('giu_gia_truoc') and 0<=age<=20*60


def moved(o1,o2,mk,side):
    """Mục 14(1) – y hệt bộ chạy chuẩn: mốc dịch ngược ≥ ¼ hoặc giá cửa mình tăng ≥ 5%."""
    if not o1 or not o2 or mk not in o1 or mk not in o2: return None
    (l1,a1,b1),(l2,a2,b2)=o1[mk],o2[mk]
    back=((l2-l1>=0.25) if side==0 else (l1-l2>=0.25)) if mk=='hc' else ((l2-l1<=-0.25) if side==0 else (l2-l1>=0.25))
    p1,p2=(a1,a2) if side==0 else (b1,b2)
    return dict(back=back or ((l1==l2) and p2>=p1*1.05),txt=f"giá nhà cái lần trước → lần chốt: mốc {l1:g} → {l2:g}, giá cửa chọn {p1} → {p2}")
ANTI_TC=None
def anti_odds(ma,hn,an,market):
    """Mục 6/33 (Nam 11/12): giá Anti tìm được – khuon/anti.gia_chinh."""
    global ANTI_TC
    if ANTI_TC is None:
        p=GD/'anti_tham_chieu.json'
        ANTI_TC=json.loads(p.read_text(encoding='utf-8')) if p.exists() else {}
    return ANTI.gia_chinh(ANTI_TC,ma,hn,an,market)
MAY_P={}
def gia_may(ma,hn,an,kick,market):
    """Mục 39(e): giá kèo mở rộng Pinnacle Arcadia lấy bằng máy (một lần gọi toàn giải), dòng mốc chính."""
    from khuon import anti_may
    if ma not in MAY_P:
        try:
            MAY_P[ma]=anti_may.pinnacle_giai(ma)
        except (RuntimeError,OSError,ValueError,KeyError) as exc:
            WARN.append(f'{ma}: Pinnacle Arcadia (kèo mở rộng) lỗi: {exc}'); MAY_P[ma]={}
    t=anti_may.tim_pinnacle(MAY_P[ma],hn,an,kick) if MAY_P[ma] else None
    if not t:
        return None
    for g in t['keo_them']:
        if MR.TU_MAY.get(g['tt'])==market and g.get('loai_moc')=='chinh':
            od=MR.lay_gia_may(g)
            if od and MR.hop_le(od):
                return od,g.get('thoi_diem'),'Pinnacle'
    return None
def user_odds(ma,hn,an):
    for k,v in UO.get(ma,{}).items():
        h,_,w=k.partition(' – ')
        if (doi_key(h),doi_key(w))==(doi_key(hn),doi_key(an)): return v
    return {}
CAP={}
BETS=[];MATCH={};SLOT={};WARN=[]; MATCH_DATA={}
for ma in a.giai.split(','):
    cf=GIAI[ma]; tt=cf['tt']
    try:
        MATCH_DATA[ma]=nap_ngay(ma,NGAY,a.tran,refresh=a.chot)
    except (RuntimeError,OSError,ValueError,KeyError) as exc:
        cong_chan.bao_loi([f'{ma}: {exc}'],a.bien_ban)
    if not MATCH_DATA[ma]:
        cong_chan.bao_loi([f'{ma} {NGAY}: không có trận khớp lịch FotMob'],a.bien_ban)
    status_path=GD/f"pinnacle_{cf['odds']}_http.json"
    source_log=cong_chan.doc_bat_buoc(status_path) if status_path.exists() else {}
    @lru_cache(maxsize=1)
    def arcadia():
        from khuon.pinnacle_web import lay_gia
        path=OUT/f'pinnacle_{cf["odds"]}_{DK}_arcadia.json'
        status=lay_gia(ma,path)
        return path,status

    for r in MATCH_DATA[ma]:
        markets=[m for m in tt if (m!='chc' or ma=='J1') and not MR.la_mo_rong(m)]
        mo_rong=[m for m in tt if MR.la_mo_rong(m)]   # mục 39(d): khối dòng riêng 5 kèo mở rộng trong vùng kèo chính
        identity={mk:khoa_keo(NGAY,r['mid'],mk,r['th'],r['ta']) for mk in tt}
        row_history={mk:KNOWN[key] for mk,key in identity.items() if key in KNOWN}
        current=CELLS[cf['tab']]
        try:
            rmap=dong_keo(current,cf['cot'],SER,r['lab'],markets,cf['vung_chinh'],
                          CAP.setdefault(ma,set()),known=row_history)
            if 'chc' not in rmap:
                rmap.update(dong_keo(current,cf['cot'],SER,r['lab'],['chc'],cf['vung_chc'],
                                     CAP[ma],known=row_history))
            if mo_rong:
                rmap.update(dong_keo(current,cf['cot'],SER,r['lab'],mo_rong,cf['vung_chinh'],
                                     CAP[ma],known=row_history))
        except ValueError as exc:
            cong_chan.bao_loi([f'{ma}: {exc}'],a.bien_ban)
        hn,an=r['hn'],r['an']; eh,ea=r['elo'][0][0],r['elo'][1][0]
        # Giá và nguồn dùng tên chuẩn của fixture. Giữ nhãn đã có trên dòng
        # đọc lại để đổi tên từ nhà cung cấp không làm thay hàng loạt ô.
        old_label=current.get(f'{cf["cot"]["tran"]}{rmap["hc"]}')
        if isinstance(old_label,str) and old_label.endswith(' (Khách)') and ' (Nhà) – ' in old_label:
            shown_home,shown_away=old_label.removesuffix(' (Khách)').split(' (Nhà) – ',1)
            r.update(hn=shown_home,an=shown_away,lab=old_label)
        shown_h,shown_a=r['hn'],r['an']
        snapshot=pin(f"{GD}/pinnacle_{cf['odds']}.json",hn,an,r['kick'])
        P1=pin(f"{GD}/pinnacle_{cf['odds']}_truoc.json",hn,an,r['kick'])
        def current_price(market):
            path,status=arcadia()
            price=pin(path,hn,an,r['kick'])
            return price if price and price.get(market) and not price.get('giu_gia_truoc') else None
        prices={}; price_traces={}; od={}
        U=user_odds(ma,hn,an)
        for market in tt:
            if MR.la_mo_rong(market):
                # Mục 39(e): giá người dùng → Pinnacle Arcadia lấy bằng máy (khuon/anti_may) → gói Anti (đối chiếu chéo C39.2).
                value=U.get(market)
                def may_price(market=market):
                    q=gia_may(ma,hn,an,r['kick'],market)
                    if q:
                        prices[market]={market:q[0],'stamp':q[1],'source':NG.ARC}
                        return q[0]
                    return None
                def anti_mr(market=market):
                    q=anti_odds(ma,hn,an,market)
                    if q:
                        prices[market]={market:q[0],'stamp':q[1],'source':f'Anti {q[2]}'}
                        return q[0]
                    return None
                selected,price_traces[market]=NG.resolve('price',{
                    NG.USER:lambda value=value:tuple(value) if MR.hop_le(value) else None,
                    NG.ARC:may_price,NG.ANTI:anti_mr},market=market)
                if selected:
                    od[market]=tuple(selected)
                continue
            if market in ('hc','tot'):
                value=U.get(market)
                def user_price(value=value,market=market):
                    ok=(isinstance(value,(list,tuple)) and len(value)==3 and all(
                        isinstance(v,(float,int)) and math.isfinite(v) for v in value) and min(value[1:])>1)
                    return {market:tuple(float(v) for v in value),'stamp':None,'source':NG.USER} if ok else None
                # Mục 6 (Nam 08/12): người dùng đã gửi giá thì chỉ dùng giá đó, không tìm thêm nguồn.
                def anti_price(market=market):
                    q=anti_odds(ma,hn,an,market)
                    return {market:q[0],'stamp':q[1],'source':f'Anti {q[2]}'} if q else None
                selected,price_traces[market]=NG.resolve('price',{
                    NG.USER:user_price,
                    NG.PIN:lambda:snapshot if snapshot_ok(snapshot,market,a.chot) else None,
                    NG.ARC:lambda:current_price(market),
                    NG.ANTI:anti_price},market=market)
                if selected:
                    prices[market]=selected
                    od[market]=selected[market]
            else:
                value=U.get(market)
                def anti_other(market=market):
                    q=anti_odds(ma,hn,an,market)
                    if q:
                        prices[market]={market:q[0],'stamp':q[1],'source':f'Anti {q[2]}'}
                        return q[0]
                    return None
                selected,price_traces[market]=NG.resolve('price',{NG.USER:lambda:tuple(value)
                    if isinstance(value,(list,tuple)) and len(value)==3 and all(
                        isinstance(v,(float,int)) and math.isfinite(v) for v in value) and min(value[1:])>1 else None,
                    NG.ANTI:anti_other},
                    market=market)
                if selected:
                    od[market]=selected
        odds_text='; '.join(f'{k} {v}' for k,v in source_log.items())
        H1,A1=r.get('mau_h1',(r['H'],r['A']))
        n_h1=tuple(sum(q.get('h1') is not None for q in R) for R in (H1,A1))
        h1_od=od.pop('h1',None)
        ref=r['ref']
        mid=f"{ma}{r['mid']}"
        tcm=TC.get(mid,{}) or TC.get(r['lab'],{})
        derby=bool(tcm.get('derby') or r['derby'])
        decisive=bool(tcm.get('quyet_dinh'))
        many_fouls=bool(tcm.get('nhieu_loi')) or all(
            (avg:=mean_fouls(sample)) is not None and avg>=13 for sample in (r['H'],r['A']))
        no_motivation=bool(tcm.get('het_dong_luc') or tcm.get('het_dong_luc_doi'))
        char=(0.92 if abs(eh-ea)>=250 else 1.0)*(1.15 if derby else 1.0)*(1.10 if decisive else 1.0)*(1.05 if many_fouls else 1.0)*(0.92 if no_motivation else 1.0)
        kv0,_=evaluate(r['H'],r['A'],{},ref,(eh,ea),r.get('coef',(None,None)),r['xg'],char)
        if 'hc' not in od:          # Mốc tham chiếu nội bộ cho mẫu mục 8 khi chờ giá.
            d=kv0['lh']-kv0['la']; od['hc']=(-round(d*4)/4 if abs(d)>=0.125 else 0.0,None,None)
        if 'tot' not in od: od['tot']=(math.floor(kv0['tot'])+0.5,None,None)
        for k in('cor','card'):
            if k not in od: od[k]=(math.floor(kv0[k])+0.5,None,None)
        chc=od.pop('chc',None)
        if 'card' not in tt: od.pop('card',None)
        kv,ev=evaluate(r['H'],r['A'],{k:v for k,v in od.items() if not MR.la_mo_rong(k)},ref,(eh,ea),r.get('coef',(None,None)),r['xg'],char)
        if 'h1' in tt and min(n_h1)>=8:
            kv_h1,_=evaluate(H1,A1,{},ref,(eh,ea),r.get('coef',(None,None)),r['xg'],char)
            od['h1']=h1_od or (math.floor(kv_h1['h1'])+0.5,None,None)
            _,ev_h1=evaluate(H1,A1,{'h1':od['h1']},ref,(eh,ea),r.get('coef',(None,None)),r['xg'],char)
            kv['h1']=kv_h1['h1']; ev.update(ev_h1)
        ev['chc']=chc_eval(r['H'],r['A'],*(chc if chc else (None,None,None)),kv)
        if any(MR.la_mo_rong(m) for m in tt):
            # Mục 39: mốc tham chiếu khi chờ giá – BTTS 0,5; góc đội ⌊kỳ vọng⌋+0,5; chấp H1 theo hiệu số H1 mô hình; Tài/Xỉu H1 ⌊kỳ vọng⌋+0,5.
            kv_mr=dict(kv); mo_rong_eval(r['H'],r['A'],{},kv_mr)
            ref_mr={'btts':MR.MOC_BTTS,'hc_h1':-round((kv_mr['lh1']-kv_mr['la1'])*4)/4 if abs(kv_mr['lh1']-kv_mr['la1'])>=0.125 else 0.0,
                    'tot_h1':math.floor(kv_mr['lh1']+kv_mr['la1'])+0.5}
            for g in MR.GOC:
                if g in kv_mr: ref_mr[g]=math.floor(kv_mr[g])+0.5
            od_mr={m:od.get(m) or (ref_mr.get(m),None,None) for m in tt if MR.la_mo_rong(m)}
            ev.update(mo_rong_eval(r['H'],r['A'],od_mr,kv))
        MATCH[mid]=[]; SLOT[mid]=f"{r['gio']}"
        xi=[q['mine'] if q else None for q in r['lineup_raw']]
        comparison=PREV.get(mid) or [None,None]
        official=[dict(q,mine=before or q['mine']) if q else None for q,before in zip(r['lineup_raw'],comparison)]
        if a.chot:   # điểm đội hình (ĐANG THỬ): so XI chính thức với mô phỏng đã khóa ở lượt phân tích
            official=[dict(q,diem_xi=DXI.khoa(q.get('diem_xi'),t)) if q else None for q,t in zip(official,PREV_DXI.get(mid) or (None,None))]
        bk=bk_text(r,official)
        # mục 27(f)+32: XI chính thức lệch trụ cột so với mô phỏng → thận trọng (ngưỡng phản bác 0,95)
        lineup=tuple(dict(L,than_trong=bool(GON.key_lech(q))) if L else L for L,q in zip(r['lineup'],official))
        # mục 31: đối đầu – chỉ ghi chú (cờ CẦU/XEN KẼ theo mốc Tài/Xỉu bàn hiện tại; ĐÁ TỆ KHI GẶP theo điểm 5 trận mẫu)
        p5=(pts5(r['H']) if len(r['H'])>=5 else None,pts5(r['A']) if len(r['A'])>=5 else None)
        h2h_th=r.get('h2h_th',r['th'])
        hh=H2H.tom_tat(r['h2h'],h2h_th,r.get('h2h_ta',r['ta']),shown_h,shown_a,p5,od['tot'][0])
        h2h=dict(ds=r['h2h'],th=h2h_th,co=hh['co'],txt=hh['txt'])
        b44=None
        if L44.ap(ma,'hc',r['kick']):   # mục 44: số liệu đội/đội hình của trận cho 6 tiêu chí
            b44=L44.chuan_bi((r['th'],r['ta']),r['kick'],(r['H'],r['A']),[q if q and len(set(q))==11 else None for q in (r['xi_chinh_thuc'] or (None,None))],od.get('hc'),od.get('tot'))
            if b44['thieu']: WARN.append(f"MỤC 44 THIẾU SỐ LIỆU – {r['lab']}: {b44['thieu']} → 5 kèo chính tối đa C. Chạy `python3 -B rules/la_liga_44.py nap` rồi chạy lại lượt này.")
        for mk in tt:
            if mk=='h1' and min(n_h1)<8 and h1_od and all(n_h1):
                # Mục 15 (Nam 08/12): có giá người dùng thì vẫn ghi cửa/mốc/giá trên mẫu hiện có; mục 15 xếp C.
                _,ev_it=evaluate(H1,A1,{'h1':h1_od},ref,(eh,ea),r.get('coef',(None,None)),r['xg'],char)
                x=ev_it['h1']; s=best(x)
            elif mk=='h1' and min(n_h1)<8:
                x=dict(line=None,sides=[])
                s=dict.fromkeys(('side','odds','ps','psa','pm','pf','ev','evm'))
            elif mk in ev:
                x=ev[mk]; s=best(x)
            else:
                continue
            cu44=None
            if b44 and mk in L44.THI_TRUONG and s['odds']:   # mục 44: chọn cửa và EV theo 6 tiêu chí; giữ bản bộ cũ để so sánh
                cu44=(x,s)
                x=L44.cham_x(mk,x,L44.tieu_chi(mk,x,b44['kv'],b44['phan_tan']),b44['thieu'])
                s=best(x)
            P2=prices.get(mk)
            odds_trace=dict((P2 or {}).get('http') or source_log,selected=(P2 or {}).get('source'))
            price_trace=dict(price_traces[mk], thoi_diem_nguon=(P2 or {}).get('stamp'))
            provenance=dict(r['nguon_muc'],price=price_trace,h2h=r['h2h_traces'][mk])
            H,A=(H1,A1) if mk=='h1' else (r['H'],r['A'])
            h2h_moc=(x['line'],s['side'])
            if mk=='h1' and x['line'] is None and all(n_h1):
                # Dữ liệu dưới 8 trận chỉ dùng tính H2H theo tham chiếu, vẫn chặn chấm giá.
                kv_h1,_=evaluate(H1,A1,{},ref,(eh,ea),r.get('coef',(None,None)),r['xg'],char)
                ref_line=h1_od[0] if h1_od else math.floor(kv_h1['h1'])+0.5
                ref_od=h1_od or (ref_line,None,None)
                _,ref_eval=evaluate(H1,A1,{'h1':ref_od},ref,(eh,ea),r.get('coef',(None,None)),r['xg'],char)
                pick=best(ref_eval['h1'])
                h2h_moc=(ref_line,pick['side'])
            BETS.append(dict(league=ma,tab=ma,row=rmap[mk],mid=mid,mk=mk,x=x,s=s,H=H,A=A,n_h1=n_h1 if mk=='h1' else None,
                nguon_h1=(' • '.join(dict.fromkeys(q['nguon_h1'] for q in H+A if q.get('nguon_h1'))) or None) if mk=='h1' else None,
                nguon_ft=next((q['nguon_ft'] for q in H+A if q.get('nguon_ft')),None) if mk in ('cor','h1','chc','tgn','tgk') else None,
                h2h_nguon=r.get('h2h_nguon'),
                names=([shown_h],[shown_a]),flags=r['cs']['fl'],cs=r['cs'],kv=kv,
                price_src=((f"Anti {P2.get('stamp') or 'thiếu giờ chụp'} • {P2['source'][5:]}")
                           if P2 and str(P2.get('source','')).startswith('Anti ') else
                           ('Pinnacle '+(P2.get('stamp') or ('thiếu giờ chụp, ngày '+NGAY))+' • '+P2['source'])
                           if mk in('hc','tot') and P2 and P2.get('source')!=NG.USER else
                           ('Pinnacle '+(P2.get('stamp') or 'thiếu giờ chụp')+' • '+NG.ARC) if P2 and P2.get('source')==NG.ARC else 'người dùng') if s['odds'] else None,
                move=moved(P1,P2,mk,s['side']) if mk in('hc','tot') and P2 and P2.get('source') not in (NG.USER,None)
                     and not str(P2.get('source')).startswith('Anti ') else None,elo=(eh,ea),sched=r['sched'],lineup=lineup,
                cu44=cu44 and dict(x=cu44[0],s=cu44[1],move=moved(P1,P2,mk,cu44[1]['side']) if mk in('hc','tot') and P2 and P2.get('source') not in (NG.USER,None)
                     and not str(P2.get('source')).startswith('Anti ') else None),
                card=dict(ref=ref,kv_card=kv.get('card'),char=char,elo=(eh,ea),big=(eh>=1800 and ea>=1800) or derby or decisive,pl=(ma=='PL')),
                time=r['gio'],lab=r['lab'],hn=shown_h,an=shown_a,od=od,bk=bk,h2h=h2h,h2h_moc=h2h_moc,luc_luong=r.get('luc_luong'),nguon_tran=' • '.join(filter(None,(r.get('nguon_tran'),odds_text))),tinh_chat=dict(tcm,derby=derby,quyet_dinh=decisive,nhieu_loi=many_fouls,het_dong_luc=no_motivation),
                fotmob=r['fotmob'],xg=r['xg'],chot=a.chot,gia_truoc=PREV_GIA.get((mid,mk)) if a.chot else None,identity=identity[mk],kick=r['kick'],
                odds_sources=odds_trace,nguon_muc=provenance,xi_chinh_thuc=r['xi_chinh_thuc'],
                xi_chot=[GON.xi_chot(q) for q in official] if a.chot else None,
                samples=[r['H'],r['A']] if mk=='hc' else None,
                n_ft=so_mau_15(ma,r['H'],r['A'],can_the='card' in U),
                xi=xi,xi_chi_tiet=official,lineup_review=' | '.join(f'{nm}: {doi_chieu_xi(q,ngan=True)}' for nm,q in zip((shown_h,shown_a),official) if q and q.get('fm_pred_type')=='standard' and q.get('agree') is not None),lineup_official=(bool(r['xi_chinh_thuc']),)*2))

for b in BETS:
    if not REG.official(b['mk']): b.update(t='—',steps=[('0(h)','chờ tích hợp',None)],notes=[]); MATCH[b['mid']].append(b); continue
    if b['mk']=='h1' and b['x']['line'] is None:
        nh,na=b['n_h1']
        nm_=mau_tran_kick(b.get('kick'))   # mục 1: 15 trận từ 17/12, trước đó 10
        note=f"Góc H1: {b['hn']} {nh}/{nm_}, {b['an']} {na}/{nm_} • chờ số liệu góc H1"
        b['kiem']={'15':'thiếu dữ liệu'}
        b.update(ghi_kiem_du_lieu(b,dict(t='C',steps=[('15',note,'C')],notes=[note])))
    else:
        if b['cu44']:
            b['cu44']=L44.ho_so_cu(cu:=dict(b,**b['cu44'],kiem={}),grade(cu),NG.apply)
        b.update(grade(b))
        if b.get('nodata') is not None:
            b['notes'][0]='KHÔNG ĐỦ SỐ LIỆU PHÂN TÍCH ('+ ', '.join(
                f'{nm} chỉ có {count} trận có số liệu' for nm,count in zip((b['hn'],b['an']),b['n_ft'])
                if count<8)+')'
            # Mục 15 (Nam 08/12): thiếu số liệu không làm mất giá – giữ cửa, mốc, giá; chỉ xếp C, không vào.
    MATCH[b['mid']].append(b)
rank(MATCH,SLOT)
SRC='FotMob: mẫu VĐQG + cúp châu lục, Elo ClubElo/BXH FotMob'
SRC+=' • Giá: người dùng gửi (chấp/tài xỉu bàn chưa có giá người dùng thì Pinnacle)'
PAY=payload({mid:[b for b in bs if b['x']['line'] is not None] for mid,bs in MATCH.items()},SER,SRC)
for b in BETS:
    if b['mk']=='h1' and b['x']['line'] is None:
        note=b['notes'][0]
        why=NG.reason(b['mk'],'chot' if b['chot'] else 'phan_tich',b['nguon_muc'])
        pending=' • Mục 27 XI chính thức • '+NG.text(b['nguon_muc']['xi']) if (
            b['nguon_muc']['xi']['trang_thai']==NG.PENDING) else ''
        PAY.setdefault(b['tab'],{})[b['row']]=dict(
            mau=sorted({q['lg'] for q in b['H']+b['A']}),price_src=None,mk='h1',
            asy=['','',note,H2H.ghi_buoc(b),'C','Chờ giá','KHÔNG ĐỦ SỐ LIỆU PHÂN TÍCH • '+note+' • C • không vào • '+H2H.ghi_buoc(b)+(' • '+why if why else '')+pending+chk(b['steps'],b['kiem'])],
            odl=[SER,b['time'],f"{b['time']} • {b['lab']}",'Góc H1','','','','',''],
            bl='thiếu dữ liệu – dưới 8 mẫu góc H1 • '+b['cs']['txt'],bk=None,nguon_chi_tiet=' • '.join(filter(None,(SRC,b['nguon_tran'],b['h2h_nguon'],b['nguon_ft'],b['nguon_h1']))),fotmob=b['fotmob'],chot=b['chot'],lab=b['lab'],ser=SER,pri=None,top=None,t='C',mid=b['mid'],steps=b['steps'],abn=None,identity=b['identity'],kiem=b['kiem'],nguon_muc=b['nguon_muc'])
out=[dict(tab=b['tab'],row=b['row'],mid=b['mid'],mk=b['mk'],time=b['time'],lab=b['lab'],side=b['s']['side'],line=b['x']['line'],odds=b['s']['odds'],
          ps=b['s']['ps'],psa=b['s']['psa'],pm=b['s']['pm'],pf=b['s']['pf'],ev=b['s']['ev'],evm=b['s']['evm'],t=b['t'],tier_truoc_nguon=b.get('tier_truoc_nguon'),steps=b['steps'],notes=b['notes'],
          pri=b.get('pri'),top=b.get('top'),abn=b.get('abn'),sides=[dict(side=z['side'],odds=z['odds']) for z in b['x']['sides']],price_src=b['price_src'],elo=b['elo'],
          h2h=H2H.ghi_buoc(b),h2h_moc=b['h2h_moc'],h2h_matches=b['h2h']['ds'] if b['mk']=='hc' else None,xi=b['xi'] if b['mk']=='hc' else None,fotmob=b['fotmob'],xg=b['xg'],kv=b['kv'],chot=b['chot'],
          identity=b['identity'],kick=b['kick'],n_ft=b['n_ft'],kiem=b['kiem'],odds_sources=b['odds_sources'],nguon_muc=b['nguon_muc'],xi_chinh_thuc=b['xi_chinh_thuc'],
          **({'mau_tran':b['samples'],'luc_luong':b['luc_luong'],'lich':b['sched'],'xi_chi_tiet':b['xi_chi_tiet']} if b['mk']=='hc' else {}),
          **({'n_h1':b['n_h1']} if b['mk']=='h1' else {}),
          **({'ns34':b['ns34']} if b.get('ns34') is not None else {}),
          **({'ns34h':b['ns34h']} if b.get('ns34h') is not None else {}),
          **({'r37':b['r37']} if b.get('r37') else {}),
          **({'rdx':b['rdx']} if b.get('rdx') else {}),   # mục 46: R đề xuất, khóa trước giờ đá
          **({'truoc_cau_dao':b['truoc_cau_dao']} if b.get('truoc_cau_dao') else {}),
          **({'b44':b['x']['b44'],'cu44':b['cu44']} if b['x'].get('b44') else {}),   # mục 44: 6 tiêu chí + kết quả bộ cũ
          **({'xi_chot':b['xi_chot']} if b.get('xi_chot') else {}),
          **({'nguon_h1':b['nguon_h1']} if b['nguon_h1'] else {}))
     for b in BETS]
TH36.gan(out,lambda o:None)   # mục 36 (ĐANG THỬ 15/12–30/01): nhãn SHADOW vào hồ sơ dòng – không đổi tier/Ưu tiên/TOP/Sheet AW–AY
CO.gan(out)   # CỜ ODDS LẠ (ĐANG THỬ, trận từ 26/12): chỉ cảnh báo – không đổi tier/R/Ưu tiên/Sheet
PDT.gan(out)   # CỜ ĂN MAY (ĐANG THỬ, trận từ 26/12): chỉ cảnh báo – không đổi tier/R/Ưu tiên/Sheet
# kế hoạch ghi: AQ:AY, BB:BJ, BK:BL theo từng đoạn dòng liền nhau (không đụng AZ:BA kết quả)
KH=[]
for ma,rows in PAY.items():
    tab=GIAI[ma]['tab']; rs=sorted(rows)
    seg=[]
    for r in rs:
        if seg and r!=seg[-1]+1:
            KH.append((ma,seg)); seg=[]
        seg.append(r)
    if seg: KH.append((ma,seg))
PLAN=[]
for ma,seg in KH:
    tab=GIAI[ma]['tab']; c=GIAI[ma]['cot']; P=PAY[ma]; r0,r1=seg[0],seg[-1]
    PLAN.append(dict(range=dia_chi(tab,f'{c["ngay"]}{r0}:{c["ket_luan"]}{r1}'),values=[[P[r]['ser'],P[r]['lab']]+P[r]['asy'] for r in seg]))
    PLAN.append(dict(range=dia_chi(tab,f'{c["danh_sach"]}{r0}:{c["het_danh_sach"]}{r1}'),values=[P[r]['odl'] for r in seg]))
    PLAN.append(dict(range=dia_chi(tab,f'{c["xi"]}{r0}:{c["loi_da"]}{r1}'),values=[[P[r]['bk'] or '',P[r]['bl'] or ''] for r in seg]))
form={}; refs={}
# Hồ sơ ngày dùng chung cho mọi giải: giữ nguyên bản ghi của giải KHÔNG chạy lượt này (lịch chốt đọc một tệp/ngày).
_giai=set(a.giai.split(','))
_cu=lambda f,mac: cong_chan.doc(OUT/f) if (OUT/f).exists() else mac
_eng=[o for o in _cu(f'engine_{DK}.json',[]) if o.get('tab') not in _giai]+out
_pay=dict({k:v for k,v in _cu(f'sheet_engine_{DK}.json',{}).items() if k not in _giai},**PAY)
records=[(OUT/f'engine_{DK}.json',_eng),(OUT/f'sheet_engine_{DK}.json',_pay)]
for ma,M in MATCH_DATA.items():
    form[ma],refs[ma]=du_lieu(ma,NGAY,M)
    records.extend(((OUT/f'phong_do_{ma}_{DK}.json',form[ma]),
                    (OUT/f'phong_do_{ma}_{DK}_trong_tai.json',refs[ma])))
try:
    PLAN.extend(cong_chan.khoi_bo_sung(BEFORE,form,refs))
    # A1 mục 17: bộ máy tự dựng khung hiển thị chung cho ngày mới + thêm ngày vào ô chọn B1 (khuon/hien_thi.py)
    _khung,_b1=HT.ke_hoach_tu_ban_doc(BEFORE,a.giai.split(','),D)
    PLAN.extend(_khung)
    if _b1: PLAN.append({'requests':_b1})
except ValueError as exc:
    cong_chan.bao_loi([str(exc)],a.bien_ban)
path=OUT/f'ke_hoach_ghi_{DK}.json'
count=cong_chan.xuat(path,D,out,PAY,BEFORE,PLAN,giai=a.giai.split(','),ho_so=records,bien_ban=a.bien_ban)
print(f'Mã quy chuẩn {QC} • {len(BETS)} kèo • {len(MATCH)} trận • kế hoạch ghi {count} ô → {path}')
for w in WARN: print('⚠',w)
for b in BETS:
    if b['t'] in('A','B') or b.get('top') or b.get('pri'):
        print(b['tab'],b['row'],b['time'],b['lab'][:40],b['mk'],b['s']['odds'],b['t'],b.get('pri') or '',b.get('top') or '')
for o in out:   # mục 46: phần kèo chính nêu R đề xuất của tier B trở lên
    if (d:=RDX.tin(o,DT.cua(o))):
        print(d)
if not a.chot:   # bảng nhỏ kèo C+/C có R (Nam 25/12); lượt chốt do chot.py in
    print(*RDX.bang_nho(out,DT.cua),sep='\n')
if not a.chot:
    LK.gan(out); NR.gan(out)   # nghi bịp/ăn may; R thử, giảm hay giữ (ĐANG THỬ): lượt chốt do chot.py gắn và in
    print(*NR.tin_c(out,DT.cua),sep='\n')
_dk=None if a.chot else QB2.du_kien(out,OUT,DK)   # lấy giá bốn nhà một lần cho Quant B và giá tối thiểu; hồ sơ, kế hoạch đã xuất ở trên
for o in out:   # cờ odds lạ, cờ ăn may, nghi bịp/ăn may, giá tối thiểu (ĐANG THỬ): chỉ báo kèo tier B trở lên
    for d in (CO.tin(o,DT.cua(o)),PDT.tin(o,DT.cua(o)),LK.tin(o,DT.cua(o)),GTT.tin(o,DT.cua(o)),NR.tin(o,DT.cua(o))):
        if d:
            print(d)
if not a.chot:   # điểm sức mạnh đội hình mô phỏng (ĐANG THỬ); lượt chốt do chot.py in
    for o in out:
        if (d:=DXI.tin(o)):
            print(d)
for o in out:   # mục 36: tin báo tách 'Kèo chính (A/B)' và dòng 'Shadow theo dõi' (ĐANG THỬ, không có R)
    if (o.get('shadow') or {}).get('ap'):
        print(f"SHADOW 36 (ĐANG THỬ) {o['tab']}{o['row']} {o['time']} {o['lab'][:38]}: {o['shadow']['txt']}")
if not a.chot:   # QUANT B • CHẠY THỬ (Nam 28/12): mục riêng cuối tin, chỉ trên giấy; lượt chốt do chot.py in
    print(*QB.muc_tin(out),*QB2.muc_tin(out,q=_dk),sep='\n')
