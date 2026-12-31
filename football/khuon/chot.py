"""CHỐT KÈO TRƯỚC TRẬN – 1 lệnh (tiết kiệm token, người dùng 29/11). Gói Bước 1.1 + 2 + gộp dòng của QUY_TRINH:
python3 -B khuon/chot.py --ngay <YYYY-MM-DD> --tran PL:Everton,LL:Valencia --so-do <so_do.json> --doc-lai <doc_lai.json> --nguon 'Pinnacle 29/11 18:00 (pinnacle.com)' [--khong-gia]
1) giá Pinnacle mới cho từng giải (tệp cũ → _truoc; trang Pinnacle công khai, không tốn lượt Odds API);
2) chạy chay.py --chot một lần cho mọi trận cùng khung của mỗi tab (A1_META bắt buộc);
3) gộp: chỉ thay các dòng của trận được chốt trong engine_/sheet_engine_<dd-mm>.json, giữ nguyên ke_hoach_ghi gốc;
4) qua cổng rồi ghi results/ke_hoach_ghi_chot_<dd-mm>_<hhmm>.json = mảng {cell, value} chỉ gồm các ô thay đổi + in thay đổi tier/TOP/Ưu tiên.
Đọc lại các ô theo cấu hình tab sau khi áp kế hoạch và chạy audit.py + kiem_lech_tt.py."""
import json,os,sys,shutil,argparse,subprocess,datetime as dt
from pathlib import Path
from tempfile import TemporaryDirectory
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from khuon.giai import GIAI
from khuon import chup_gia
from khuon.nap import norm
from khuon.fotmob import match_id
from khuon.dinh_danh import cung_tran
from rules import a1_sync, bien_dong as BD, co_odds as CO, cong_chan, diem_xi as DXI, do_tin as DTIN, doi_tier as DT, gia_chay as GC, gia_toi_thieu as GTT, loai_keo as LK, nhan_r as NR, pha_vo as PV, phong_do_thu as PDT, thu_36 as TH36, doi_chot as DC, quant_b as QB, quant_b2 as QB2, quant_b3 as QB3, r_de_xuat as RDX
from khuon.ke_hoach import dia_chi
def tran_cung_khung(base,requests):
    """Một yêu cầu chốt đưa vào toàn bộ trận cùng khung của tab đó."""
    selected={}
    for ma,team in requests:
        tab=[r for r in base if r['tab']==ma and r['mk']=='hc']
        slots={r['time'] for r in tab if norm(team) in norm(r['lab'])}
        if len(slots)!=1:
            raise ValueError(f'{ma}:{team}: cần khớp đúng một khung trong hồ sơ ngày')
        group=selected.setdefault(ma,set())
        for r in tab:
            if r['time'] not in slots:
                continue
            trace=(r.get('fotmob') or {}).get('url','')
            fid=match_id(trace)
            group.add(fid or r['lab'].split(' (Nhà)',1)[0])
    return selected


def giu_gia_khung_sau(tep,truoc,trong):
    """Mục 14(1): pinnacle_web ghi đè giá CẢ GIẢI; trận ngoài khung này phải giữ giá đang có (giá lúc phân tích),
    nếu không khung sau cùng ngày sẽ so với giá của khung trước (31/12: Villa 03:15 bị so với giá 02:04).
    trong = [(đội nhà, đội khách, giờ đá)] các trận của khung."""
    try:
        moi,cu=(json.loads(Path(f).read_text(encoding='utf-8')) for f in (tep,truoc))
    except (OSError,ValueError):
        return 0
    if not isinstance(moi,list) or not isinstance(cu,list):
        return 0
    k=lambda e:(e.get('home_team',''),e.get('away_team',''),e.get('commence_time'))
    giu=[e for e in cu if not any(cung_tran(*t,*k(e)) for t in trong)]
    ra=[next((c for c in giu if cung_tran(*k(c),*k(e))),e) for e in moi]
    n=sum(a is not b for a,b in zip(ra,moi))
    if n:
        cong_chan.ghi(str(tep),ra)
    return n


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--ngay',required=True); ap.add_argument('--tran',required=True); ap.add_argument('--so-do',required=True)
    ap.add_argument('--doc-lai',required=True)
    ap.add_argument('--nguon',required=True); ap.add_argument('--khong-gia',action='store_true')
    ap.add_argument('--ma-tep'); ap.add_argument('--bien-ban',type=Path); a=ap.parse_args(); D=dt.date.fromisoformat(a.ngay); DK=a.ma_tep or D.strftime('%d-%m'); G=f'khuon/gia/{a.ngay}'
    try:
        a1_sync.require(os.environ.get('A1_META'),os.environ.get('A1_NOTES'))
    except a1_sync.Lech as exc:
        cong_chan.bao_loi([str(exc)],a.bien_ban)
    before=cong_chan.doc_bat_buoc(a.doc_lai,a.bien_ban)
    TR=[x.split(':',1) for x in a.tran.split(',')]; F=['engine','sheet_engine','ke_hoach_ghi']
    from tools.doc_ban_doc import bo_sung as _bo_sung_doc
    before=_bo_sung_doc(before,sorted({m for m,_ in TR}))   # mục 17: thiếu khung/dải → đọc bổ sung chuẩn (chỉ GET)
    BK={f:cong_chan.doc_bat_buoc(f'results/{f}_{DK}.json',a.bien_ban) for f in F[:2]}
    try:
        grouped=tran_cung_khung(BK['engine'],TR)
    except ValueError as exc:
        raise SystemExit(f'DỪNG – {exc}')
    if not a.khong_gia:
        for ma in sorted({m for m,_ in TR}):
            o=f"{G}/pinnacle_{GIAI[ma]['odds']}.json"
            if os.path.exists(o):
                shutil.copy(o,o.replace('.json','_truoc.json'))
            r=subprocess.run([sys.executable,'khuon/pinnacle_web.py',ma,o,o.replace('.json','_truoc.json')],capture_output=True,text=True)
            if r.returncode:
                print(f'[giá] {ma}: lấy giá mới lỗi, chay sẽ thử chuỗi giá • {r.stderr.strip()}',file=sys.stderr)
            else:
                print('[giá]',ma,(r.stdout.strip().splitlines() or [r.stderr[-200:]])[-1])
                trong=[(*x['lab'].removesuffix(' (Khách)').split(' (Nhà) – ',1),x['kick']) for x in BK['engine'] if x['tab']==ma and x['mk']=='hc'
                       and (match_id((x.get('fotmob') or {}).get('url','')) or x['lab'].split(' (Nhà)',1)[0]) in grouped[ma]]
                giu_gia_khung_sau(o,o.replace('.json','_truoc.json'),trong)
    NEW={}
    env=dict(os.environ,KHUON_GIA_NGUON=a.nguon)
    with TemporaryDirectory(prefix='chot-') as scratch:
        doc_lai=str(Path(scratch)/'doc_lai_chot.json')
        cong_chan.ghi(doc_lai,before)
        for ma,teams in grouped.items():
            tag=f'{DK}-chot-{ma}'
            filters=[word for team in sorted(teams) for word in ('--tran',team)]
            cmd=[sys.executable,'-B','khuon/chay.py','--ngay',a.ngay,'--giai',ma,
                 '--so-do',a.so_do,'--ma-tep',tag,'--chot','--ban-truoc',f'results/engine_{DK}.json',
                 '--doc-lai',doc_lai,'--thu-muc-ket-qua',scratch,
                 '--ho-so-chot',f'results/engine_{DK}.json',*filters]
            r=subprocess.run(cmd,capture_output=True,text=True,env=env)
            if r.returncode:
                cong_chan.bao_loi([f'chay.py {ma}: {r.stderr or r.stdout}'],a.bien_ban)
            for dong in r.stdout.splitlines():   # cảnh báo của lượt chạy (vd mục 44 thiếu số liệu đội) phải tới người chốt
                if dong.startswith('⚠'): print(dong)
            NEW[(ma,tag)]={f:cong_chan.doc(Path(scratch)/f'{f}_{tag}.json') for f in F}
    EN=[o for N in NEW.values() for o in N['engine']]
    thieu34=[f"{o['tab']}{o['row']} {o['lab']}: C34.1 lượt chốt thiếu bước giả định nổ bàn sớm (mục 34)"
             for o in EN if o['mk']=='chc' and not any(z[0]=='34' for z in o.get('steps') or ())]
    if thieu34:
        cong_chan.bao_loi(thieu34,a.bien_ban)
    # mục 35: ảnh tier phân tích trước (chốt lại thì giữ ảnh cũ) + ô cột đổi tier (BM, CL BJ) cho khung A5 khối 7
    cu={DT.khoa(x):x for x in BK['engine']}
    for o in EN:
        p=cu.get(DT.khoa(o)) or next((x for x in BK['engine'] if x['tab']==o['tab'] and x['row']==o['row']),{})
        o['truoc_chot']=DT.tu_chot(p,o)
    TH36.gan(EN)   # mục 36 (ĐANG THỬ 15/12–30/01): SHADOW, nhãn giá có lô-gíc/nhiễu, lý do đổi tier → hồ sơ dòng + ghi chú C1
    CO.gan(EN)   # CỜ ODDS LẠ (ĐANG THỬ, trận từ 26/12): chỉ cảnh báo – không đổi tier/R/Ưu tiên/Sheet
    PDT.gan(EN)   # CỜ ĂN MAY (ĐANG THỬ, trận từ 26/12): chỉ cảnh báo – không đổi tier/R/Ưu tiên/Sheet
    GC.gan(EN)   # GIÁ CHẠY • CHẠY THỬ (trận từ 29/12): giá 1X2 mở → lúc chốt, chỉ theo dõi – không đổi tier/R/Ưu tiên/Sheet
    LK.gan(EN)   # NGHI BỊP / NGHI ĂN MAY (ĐANG THỬ, trận từ 30/12): chỉ cảnh báo – không đổi tier/R/Ưu tiên/Sheet
    QB2.gan(EN)   # QUANT B đủ loại kèo (Nam 28/12, chỉ trên giấy): soi giá các nhà lúc T−20, giữ trong hồ sơ dòng chấp bàn; kèm giá tối thiểu (Nam 29/12, ĐANG THỬ) ở dòng chấp bàn, Tài/Xỉu
    PV.gan(EN)   # ĐƯỜNG GIÁ, phá vỡ giá (Nam 01/01/2027, ĐANG THỬ): lịch sử giá từng phút trước giờ đá – chỉ hiện thông tin, không đổi tier/R/Ưu tiên/Sheet
    DTIN.gan(EN)   # ĐỘ TIN từng loại kèo (ĐANG THỬ, trận từ 26/12): chỉ hiện thông tin – không đổi tier/R/Ưu tiên/Sheet
    NR.gan(EN)   # R THỬ, giảm hay giữ (ĐANG THỬ, trận từ 30/12): khóa vào hồ sơ – không đổi tier/R/Ưu tiên/Sheet
    keys={tuple(o['identity']) for o in EN if o.get('identity')}
    rows={(o['tab'],o['row']) for o in EN}
    def replaced(o):
        return (tuple(o.get('identity') or ()) in keys
                or (o['tab'],o['row']) in rows)
    merged=[o for o in BK['engine'] if not replaced(o)]+EN
    SO={ma:{r:d for r,d in data.items() if not replaced(dict(d,tab=ma,row=int(r)))}
        for ma,data in BK['sheet_engine'].items()}
    for (ma,_),N in NEW.items():
        SO.setdefault(ma,{}).update(N['sheet_engine'][ma])
    blocks=[block for N in NEW.values() for block in N['ke_hoach_ghi']]
    da_doc,_=cong_chan.ban_doc(before)
    for o in EN:
        cf=GIAI[o['tab']]; o_bm=f"{cf['cot']['doi_tier']}{o['row']}"; v=DT.o_bm(o)
        if o_bm not in da_doc.get(cf['tab'],{}):
            if v:
                print(f"[mục 35] bản đọc thiếu cột {cf['cot']['doi_tier']} ({cf['tab']}) – ô {o_bm} '{v}' sẽ bù ở lượt chấm",file=sys.stderr)
            continue
        blocks.append(dict(cell=dia_chi(cf['tab'],o_bm),value=v))
    # mục 38 (Nam 18/12): ảnh trước chốt (tier|cửa|odds|TOP|Ưu tiên) → ô BN (CL BK) cho khung A5 hiển thị 'trước → sau'
    bn,thieu_bn=DC.ke_hoach_bn(da_doc,blocks,sorted({(o['tab'],o['row']) for o in EN}),GIAI)
    for o in thieu_bn:
        print(f"[mục 38] bản đọc thiếu ô {o} – không ghi được ảnh trước chốt",file=sys.stderr)
    blocks+=bn
    P=cong_chan.chi_o_doi(before,blocks)
    loi=cong_chan.loi_ngoai_pham_vi(before,P,EN)   # C09.5: chốt chỉ đổi tier/Ưu tiên/TOP các trận đang chốt
    if loi:
        cong_chan.bao_loi(loi,a.bien_ban)
    stamp=dt.datetime.now(dt.timezone(dt.timedelta(hours=7))).strftime('%H%M')
    out=f'results/ke_hoach_ghi_chot_{DK}_{stamp}.json'
    scope=set(grouped)
    records=[(f'results/engine_{DK}.json',merged),(f'results/sheet_engine_{DK}.json',SO)]
    cong_chan.xuat(out,D,[o for o in merged if o['tab'] in scope],
                   {ma:SO[ma] for ma in scope},before,P,giai=sorted(scope),ho_so=records,bien_ban=a.bien_ban,theo_doi=EN)
    print(f'{len(P)} ô thay đổi → {out}')
    for o in EN:
        p=next((x for x in BK['engine'] if x['tab']==o['tab'] and x['row']==o['row']),{})
        f=lambda b:f"{b.get('mk')} {b.get('line')}/{b.get('side')} @{b.get('odds')} {b.get('t')} {b.get('pri') or ''} {b.get('top') or ''}".strip()
        print(('ĐỔI ' if f(p)!=f(o) else '    ')+f"{o['tab']}{o['row']} {o['time']} {o['lab'][:38]}: {f(p)} → {f(o)}")
    for b in bn:   # mục 38: dòng có thay đổi lúc chốt (khung A5 hiện 'trước → sau')
        print(f"ĐỔI LÚC CHỐT 38 {b['cell']}: trước chốt {b['value']}")
    for o in EN:   # mục 35: kèo đổi tier A/B so với phân tích trước – tin báo Nam liệt kê từng dòng
        if DT.o_bm(o):
            # ĐX1 chạy song song 14/12–30/01 (Nam 14/12): ghi rõ tier nếu áp trần hạ 1 bậc – CHƯA ÁP, không đổi tier/Sheet
            t1=DT.tier_dx1((o.get('truoc_chot') or {}).get('t'),o.get('t'),o.get('notes'),o.get('ev'))
            dx1=f"THỬ ĐX1 (chạy thử đến 30/01, CHƯA ÁP): nếu áp trần hạ 1 bậc → {t1}" if t1!=o.get('t') else "THỬ ĐX1 (chạy thử đến 30/01, CHƯA ÁP): không khác"
            print(f"ĐỔI TIER A/B (mục 35) {o['tab']}{o['row']} {o['time']} {o['lab'][:38]} {DT.cua(o)}: {DT.o_bm(o)} • {dx1}")
    # mục 34: giả định nổ bàn sớm – tin báo Nam phải nêu giả định + kèo gỡ live
    for o in EN:
        g=o.get('ns34') or {}
        if g.get('ap'):
            print(f"GIẢ ĐỊNH 34 {o['tab']}{o['row']} {o['lab'][:38]}: {g['txt']}")
    # mục 34(h): kèo chết sớm (chỉ trận trước 23/12; từ đó kèo rung mục 45, khuon/rung.py)
    for o in EN:
        g=o.get('ns34h') or {}
        if g.get('ap'):
            print(f"KÈO CHẾT SỚM 34h {o['tab']}{o['row']} {o['lab'][:38]}: {g['txt']}")

    # mục 37 (Nam 15/12): KIỂM T−20 – kèo góc về C do XI (37a) + R GỢI Ý từng kèo A/B/C+ (37b; Nam tự quyết số R vào)
    for o in EN:
        st=next((k for m,k,_ in (o.get('steps') or []) if m=='37(a)'),None)
        if st and ('→ C' in str(st) or 'ĐÁNH GIÁ SÂU' in str(st)):
            print(f"KIỂM T−20 37(a) {o['tab']}{o['row']} {o['time']} {o['lab'][:38]} {DT.cua(o)}: {st}")
    for o in sorted((o for o in EN if o.get('r37')),key=lambda o:(-o['r37']['r'],o['time'])):
        print(f"R GỢI Ý 37 {o['tab']}{o['row']} {o['time']} {o['lab'][:38]} {DT.cua(o)} • tier {o.get('t')}: {o['r37']['txt']}")
    for o in sorted((o for o in EN if o.get('t') in ('A','B') and o.get('rdx')),key=lambda o:(-o['rdx']['r'],o['time'])):   # mục 46: phần kèo chính nêu R của tier B trở lên
        print(RDX.tin(o,DT.cua(o)))
    print(*RDX.bang_nho(EN,DT.cua),sep='\n')   # bảng nhỏ kèo C+/C có R (Nam 25/12)
    print(*NR.tin_c(EN,DT.cua),sep='\n')   # R thử của kèo C+/C bị giảm (ĐANG THỬ, Nam 29/12)
    for o in EN:   # cờ odds lạ, cờ ăn may, cờ giá chạy ngược, giá tối thiểu (ĐANG THỬ): chỉ báo kèo tier B trở lên
        for d in (CO.tin(o,DT.cua(o)),PDT.tin(o,DT.cua(o)),GC.tin(o,DT.cua(o)),LK.tin(o,DT.cua(o)),GTT.tin(o,DT.cua(o)),NR.tin(o,DT.cua(o))):
            if d:
                print(d)
    print(*PV.tin(EN),sep='\n')   # ĐƯỜNG GIÁ (Nam 01/01/2027): một dòng cho mỗi kèo tier B trở lên, chép ngay dưới kèo
    for o in EN:   # độ tin từng loại kèo (ĐANG THỬ): kèo tier B trở lên
        if d:=DTIN.tin(o,DT.cua(o)):
            print(d)
    for o in EN:   # điểm sức mạnh đội hình (ĐANG THỬ): một dòng mỗi trận
        if d:=DXI.tin(o):
            print(d)
    # mục 36 (ĐANG THỬ 15/12–30/01, chỉ ghi nhận): tin báo tách 'Kèo chính (A/B)' và dòng 'Shadow theo dõi'; lý do đổi tier; nhãn giá
    for o in EN:
        if (o.get('shadow') or {}).get('ap'):
            print(f"SHADOW 36 (ĐANG THỬ) {o['tab']}{o['row']} {o['time']} {o['lab'][:38]}: {o['shadow']['txt']}")
    for o in EN:
        if o.get('ly_do_doi_tier'):
            print(f"LÝ DO ĐỔI TIER 36 (ĐANG THỬ) {o['tab']}{o['row']} {o['lab'][:38]} {DT.cua(o)}: {o['ly_do_doi_tier']}")
    for o in EN:
        g=o.get('nhan_gia') or {}
        if g.get('nhan') in ('có lô-gíc','nhiễu'):
            print(f"NHÃN GIÁ 36 (ĐANG THỬ) {o['tab']}{o['row']} {o['lab'][:38]} {DT.cua(o)}: {g['txt']}")
    if d:=GC.muc_tin(EN,DT.cua):   # GIÁ CHẠY • CHẠY THỬ (Nam 28/12 21:01): mục riêng, đủ ba dấu hiệu, đếm tới 50 kèo
        print(*d,sep='\n')
    print(*QB.muc_tin(EN,chot=True),*(QB3.muc_tin(EN) or QB2.muc_tin(EN,chot=True)),sep='\n')   # QUANT B • CHẠY THỬ (Nam 28/12): mục riêng cuối tin chốt, chỉ trên giấy; trận từ 31/12 so giá 18 nhà (Nam 30/12), kết quả do quant_b2.py cho-gia in
    if d:=BD.muc_tin(EN):   # BIẾN ĐỘNG GIÁ • CHẠY THỬ (Nam 30/12): mục riêng sau Quant B, chỉ theo dõi
        print(*d,sep='\n')
    if d:=PV.muc_tin(EN):   # PHÁ VỠ GIÁ • CHẠY THỬ (Nam 01/01/2027 01:09): mục riêng sau Biến động giá, đủ mọi trận trong lượt
        print(*d,sep='\n')
    # Nam 22/12: ảnh giá sát giờ chỉ để đo (rules/do_luong.py); tự bắt lỗi, không ảnh hưởng kế hoạch đã xuất
    chup_gia.main(['--ngay',a.ngay,'--giai',','.join(sorted(grouped))])

if __name__=='__main__':
    main()
