"""Chấm kết quả bằng hồ sơ giá chốt, xuất các ô kết quả theo cấu hình tab và rà RR mục 26."""
import argparse
import datetime as dt
import json
import math
import os
import sys
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from khuon import fotmob as FM, nap, nguon as NG, nap_espn as ES
from khuon.giai import GIAI
from khuon.dinh_danh import nhan_tran, utc
from khuon.ke_hoach import dia_chi
from rules import keo_mo_rong as MR
from model import settle as asian_settle
from rules import a1_sync, cau_dao as CD, la_liga_44 as L44, cong_chan, doi_tier as DT, rr_tier as RT, doi_chot as DC, khung_rung as KG

RESULT={1:'Thắng',.5:'Thắng nửa',0:'Hoàn',-.5:'Thua nửa',-1:'Thua'}


def settle(v):
    return RESULT[asian_settle(v)]


def match_id(b,ngay):
    trace=b.get('fotmob') or {}
    if b.get('identity') and b.get('kick'):
        _,fid,_,home,away=b['identity']
        return fid,(home,away,b['kick'])
    fid=FM.match_id(trace.get('url'))
    names=nhan_tran(b['lab'])
    fixtures=FM.giai(GIAI[b['tab']]['fotmob'])['fixtures']['allMatches']
    matches=[m for m in fixtures if nap.vn(m['status']['utcTime']).strftime('%Y-%m-%d %H:%M')==f"{ngay} {b['time']}"
             and (not fid or fid==str(m['id']))
             and names==nhan_tran(f"{m['home']['name']} – {m['away']['name']}")]
    if len(matches)!=1:
        raise ValueError(f"không khớp đúng một ID FotMob cho {b['lab']}")
    m=matches[0]
    return m['id'],(m['home']['id'],m['away']['id'],m['status']['utcTime'])


def so_lieu(fid,identity,ma,names):
    """Lấy chỉ tiêu 90 phút từ nguồn có đúng hai đội và giờ trận."""
    d=None
    stats={}
    source={}
    ft=ht=None
    g=GIAI[ma]['mau']
    kick=identity[2]
    try:
        d=FM.tran(fid,False,expected=identity)
        st=d['header']['status']
        if st.get('finished'):
            short=((st.get('reason') or {}).get('short') or 'FT').upper()
            ft=nap.ty_so_ky(d,90) if short in ('AET','ET') or 'PEN' in short else (
                tuple(int(x) for x in st['scoreStr'].split(' - ')))
            ht=nap.ty_so_ky(d,45)
            if short=='FT':
                stats,source=nap.thong_ke_mau(d,g)
            else:
                first,second=(nap.stats_of(d['content'],part) for part in ('FirstHalf','SecondHalf'))
                for field,k in (('cf_ca','corners'),('yellow_cards','yellow_cards'),('red_cards','red_cards')):
                    a,b=map(nap._pair,(first.get(k),second.get(k)))
                    stats[field]=tuple(x+y for x,y in zip(a,b)) if a and b else None
                c1=nap._pair(first.get('corners'))
                stats['h1']=sum(c1) if c1 else None
            if stats.get('yellow_cards') and stats.get('red_cards'):   # mục 12: đếm theo sự kiện như mẫu phong độ
                stats['yellow_cards'],stats['red_cards']=nap.the_chuan_hoa(d,stats['yellow_cards'],stats['red_cards'])
    except (RuntimeError,KeyError,ValueError,TypeError):
        pass
    pending=bool(d and not d['header']['status'].get('finished') and not d['header']['status'].get('cancelled')
                 and (dt.datetime.now(dt.timezone.utc)-utc(kick)).total_seconds()<4*3600)
    def espn():
        try:
            return ES.tran_mau(g,*names,kick)
        except (RuntimeError,KeyError,ValueError,TypeError):
            return None
    from functools import lru_cache
    fallback=lru_cache(maxsize=1)(espn)
    scores={}
    for field,key,alt in (('score','ft','ft'),('score_corners','cf_ca','goc_ft'),
                          ('score_h1','h1','goc_h1'),('score_cards','cards',None)):
        ys,rs=(stats.get(k) for k in ('yellow_cards','red_cards'))
        original={'ft':ft,'cards':(ys,rs) if ys is not None and rs is not None else None}.get(key,stats.get(key))
        extra_used=('site.api.espn.com' in source.get(key,'') or field=='score_cards' and
                    any('site.api.espn.com' in source.get(k,'') for k in ('yellow_cards','red_cards')))
        def es_value():
            if pending:
                ES.tim_tran(g,*names,kick)
                return None
            es=fallback()
            if not es:
                return None
            if alt:
                return es[alt] if key=='h1' else nap._pair(es[alt])
            y,r=nap._pair(es['vang']),nap._pair(es['do'])
            return (y,r) if y is not None and r is not None else None
        value,scores[field]=NG.resolve(field,{
            NG.FM:lambda:original if not extra_used else None,
            NG.ESPN:lambda:original if extra_used else es_value()},pending=pending)
        if key=='ft':
            ft=value
        elif key=='cards':
            stats['yellow_cards'],stats['red_cards']=value or (None,None)
        else:
            stats[key]=value
    if ht is None and not pending and (espn_doc:=fallback()):
        ht=nap._pair(espn_doc['h1'])
    return dict(ft=ft,ht=ht,stats=stats,source=source,nguon_cham=scores)

def so_do(mk,r,side):
    stats=r['stats']; cor=stats.get('cf_ca')
    h,a=r['ft'] or (None,None)
    if mk in ('hc','tot') and h is None:
        return None
    if mk=='hc':
        return h-a
    if mk=='tot':
        return h+a
    if mk=='h1':
        return stats.get('h1')
    if mk=='chc':
        return cor[0]-cor[1] if cor is not None else None
    if mk=='cor':
        return sum(cor) if cor is not None else None
    if mk=='card':
        y,red=stats.get('yellow_cards'),stats.get('red_cards')
        return sum(y)+2*sum(red) if y is not None and red is not None else None
    if MR.la_mo_rong(mk):   # mục 39: BTTS (0/1, mốc 0,5), chấp/Tài Xỉu bàn H1, góc từng đội
        return MR.so_do_ket_qua(mk,r['ft'],r.get('ht'),cor)
    return None


def chu_thuc_te(r):
    """Ô 'Thực tế' của một trận đã đá, dùng chung cho kèo trước trận và kèo rung (khung A5 đọc đúng mẫu chữ này)."""
    def pair(p):
        return '–'.join(str(int(n)) for n in p) if p is not None else 'chờ số liệu'
    s=r['stats']; cor=s.get('cf_ca')
    cor_text=f'{pair(cor)} = {int(sum(cor))}' if cor is not None else 'chờ số liệu'
    y,red=s.get('yellow_cards'),s.get('red_cards')
    quy_doi=tuple(a+2*c for a,c in zip(y,red)) if y is not None and red is not None else None
    return f"H1 {pair(r['ht'])} | FT {pair(r['ft'])} | Góc H1 {s['h1'] if s.get('h1') is not None else 'chờ số liệu'} | Góc FT {cor_text} | Vàng {pair(y)} | Đỏ {pair(red)} | Quy đổi {pair(quy_doi)}"


def ket_qua_keo(b,r,ngay=None):
    """Một giá chốt; thiếu chỉ tiêu của chính kèo được ghi rõ ở BA. RR theo tier (mục 17, từ 18/12: A 1,5R • B 1R • C+ 0,5R • C 0,25R)."""
    o=dict(b,b=b,res='Chờ số liệu',rr=None,rr_1r=None,von=None,az='',pe=None)
    if r and r.get('nguon_cham'):
        needed={k:r['nguon_cham'][k] for k in NG.REQUIRED[b['mk']]['cham']}
        o['nguon_cham']=needed
        why=NG.reason(b['mk'],'cham',needed)
        trace=next(iter(needed.values()))
        if trace['trang_thai']!=NG.OK:
            o['az']='Chờ số liệu – '+NG.text(trace)
            if why:
                o.update(t='C',pri=None,top=None)
                o['az']+=' • '+why
            return o
    if not r:
        o['az']='Chờ số liệu – nguồn chưa xác nhận kết quả'
        return o
    o['az']=chu_thuc_te(r)
    if not b.get('odds'):
        o['res']='Không có giá'
        return o
    if not b.get('chot'):
        o['res']='Chờ xác nhận giá chốt'
        return o
    v=so_do(b['mk'],r,b['side']); L=b.get('line')
    if v is None or L is None:
        o['az']+=' | Thiếu chỉ tiêu của kèo – '+'; '.join(r['source'].values())
        return o
    delta=v+L if b['mk'] in ('hc','chc','hc_h1') else v-L
    res=settle(delta if b['side']==0 else -delta)
    odds=b['odds']
    o['res']=res
    o['rr_1r']=RT.rr_1r(res,odds)
    o['von']=RT.von_dong(b,ngay)   # từ 24/12: R đề xuất đã khóa trong hồ sơ (mục 46); trước đó theo tier / R gợi ý 37
    o['rr']=o['rr_1r']*o['von']
    o['pe']=(b['ev']+1)/odds if b.get('ev') is not None else None
    return o


def grp(rows):
    rows=[o for o in rows if o['rr'] is not None]
    if not rows:
        return None
    vo=lambda o:1 if o.get('von') is None else o['von']   # R gợi ý 0R → vốn 0 (không phải 1)
    n=len(rows); rr=sum(o['rr'] for o in rows); von=sum(vo(o) for o in rows)
    out=dict(n=n,rr=rr,von=von,roi=100*rr/von if von else 0.0,
             thang=sum(o['res'].startswith('Thắng') for o in rows),
             thua=sum(o['res'].startswith('Thua') for o in rows),hoan=sum(o['res']=='Hoàn' for o in rows))
    if any(o.get('pe') is None or o.get('ev') is None for o in rows):
        return dict(out,ky_vong=None,chenh=None,sd=None,z=None,danh_gia='Thiếu EV hoặc p lúc chốt')
    # mục 26 theo vốn tier: kỳ vọng = Σ vốn × EV; phương sai = Σ vốn² × phương sai 1R
    ev=sum(vo(o)*o['ev'] for o in rows)
    variance=sum(vo(o)**2*(o['pe']*(o['odds']-1)**2+(1-o['pe'])-o['ev']**2) for o in rows)
    sd=math.sqrt(max(0,variance)); z=(rr-ev)/sd if sd else None
    review=('Chưa xác định z (sd=0)' if z is None else 'Phải truy nguyên (|z| ≥ 1,5)' if abs(z)>=1.5 else 'Dao động bình thường')
    return dict(out,ky_vong=ev,chenh=rr-ev,sd=sd,z=z,danh_gia=review)


def dong_rr(g):
    """Một dòng RR gọn của nhóm."""
    if not g:
        return 'chờ số liệu'
    return f"{g['n']} kèo, thắng {g['thang']} – thua {g['thua']}, {g['rr']:+.2f}R trên vốn {g['von']:g}R (ROI {g['roi']:+.1f}%)"


def nhom_rr(out):
    nc=[o for o in out if o['mk']!='card']
    groups={'Toàn bộ (trừ thẻ)':nc,'Ưu tiên':[o for o in nc if o.get('pri')],
            'Không ưu tiên':[o for o in nc if not o.get('pri')],'TOP':[o for o in nc if o.get('top')]}
    for t in ('A','B','C+','C'):
        groups['Tier '+t]=[o for o in nc if o['t']==t]
    for mk,nm in (('hc','Chấp bàn'),('tot','Tài/Xỉu bàn'),('cor','Góc FT'),('h1','Góc H1'),('chc','Chấp góc FT'),
                  *((m,MR.TEN[m]) for m in MR.MA),('card','Thẻ (RR riêng)')):
        groups[nm]=[o for o in out if o['mk']==mk]
    # mục 5(T1) Nam 11/12: RR thẻ chính thức = kèo thẻ đã VÀO (C+ trở lên); dòng 'Thẻ (RR riêng)' là toàn bộ để tham khảo
    groups['Thẻ vào (C+, mục 5 T1)']=[o for o in out if o['mk']=='card' and o['t'] in('A','B','C+')]
    return {label:grp(rows) for label,rows in groups.items() if rows}


def hieu_chuan(rows):
    """Sai số Brier trên kèo có kết quả và giá chốt, bỏ hoàn."""
    scale={'Thắng':1.,'Thắng nửa':0.75,'Thua nửa':0.25,'Thua':0.}
    val={key:[] for key in ('mẫu co','mô hình','thị trường')}
    for o in rows:
        if o['mk']=='card' or o['rr'] is None or o['res'] not in scale:
            continue
        predicted=(o.get('psa'),(o['evm']+1)/o['odds'] if o.get('evm') is not None else None,o.get('pf'))
        for key,p in zip(val,predicted):
            if p is not None:
                val[key].append((p-scale[o['res']])**2)
    return {k:dict(n=len(v),brier=sum(v)/len(v)) for k,v in val.items() if v}


def bang_rr(ngay,groups,calibration,issues):
    table=[['RÀ SOÁT RR SAU TRẬN '+ngay+' • '+RT.nhan_von(ngay),'','','','','','','',''],
           ['Nhóm','Số kèo','RR thực tế','Kỳ vọng','Chênh lệch','Độ lệch chuẩn','z','Đánh giá','Xử lý']]
    for label,g in groups.items():
        if g:
            table.append([label,*[g[k] if g[k] is not None else '' for k in ('n','rr','ky_vong','chenh','sd','z','danh_gia')],''])
    for label,g in calibration.items():
        table.append(['Brier '+label,g['n'],'','','','','',round(g['brier'],4),''])
    for issue in issues:
        table.append(['Rà soát','','','','','','',issue,'Chờ xác minh nguyên nhân'])
    return table


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--ngay',required=True)
    ap.add_argument('--giai')
    ap.add_argument('--doc-lai',required=True)
    ap.add_argument('--ma-tep')
    ap.add_argument('--rr-row',type=int)
    ap.add_argument('--bien-ban',type=Path)
    ap.add_argument('--thu-muc-ket-qua',type=Path,default=Path('results'))
    a=ap.parse_args()
    try:
        a1_sync.require(os.environ.get('A1_META'),os.environ.get('A1_NOTES'))
    except a1_sync.Lech as exc:
        cong_chan.bao_loi([str(exc)],a.bien_ban)
    ngay=dt.date.fromisoformat(a.ngay)
    d=a.ma_tep or ngay.strftime('%d-%m')
    folder=a.thu_muc_ket_qua
    rows=cong_chan.doc_bat_buoc(folder/f'engine_{d}.json',a.bien_ban)
    payload=cong_chan.doc_bat_buoc(folder/f'sheet_engine_{d}.json',a.bien_ban)
    before=cong_chan.doc_bat_buoc(a.doc_lai,a.bien_ban)
    leagues=a.giai.split(',') if a.giai else list(payload)
    rows=[b for b in rows if b['tab'] in leagues]
    cache={}; out=[]
    for b in rows:
        key=b['mid']
        if key not in cache:
            try:
                label=b['lab'].replace(' (Nhà)','').replace(' (Khách)','')
                cache[key]=so_lieu(*match_id(b,a.ngay),b['tab'],label.split(' – '))
            except (ValueError,RuntimeError,KeyError) as exc:
                cache[key]=dict(ft=None,ht=None,stats={},source={},nguon_cham={
                    k:NG.report(NG.chain(k)) for stages in NG.REQUIRED.values() for k in stages['cham']})
                print(f"Thiếu kết quả {b['lab']}: {exc}",file=sys.stderr)
        out.append(ket_qua_keo(b,cache[key],ngay))
    # mục 38 (Nam 18/12): kèo lúc phân tích trước trận (trước chốt T−20) chấm riêng → RR 2 dòng/nhóm + ô BO (CL BL)
    out_truoc=[ket_qua_keo(DC.keo_truoc_chot(b),cache[b['mid']],ngay) if b is not DC.keo_truoc_chot(b) else o
               for b,o in zip(rows,out)]
    groups=nhom_rr(out)
    groups_hien=DC.ghep_nhom(nhom_rr(out_truoc),groups)
    # mục 45(j) (Nam 22/12): kèo rung vào RR ngày – dòng riêng và hai dòng cộng, các nhóm trước trận giữ nguyên
    so_rung=folder/'rung'/f'{a.ngay}.json'
    rung=KG.keo_vao(json.loads(so_rung.read_text(encoding='utf-8')),leagues) if so_rung.exists() else []
    if any(o['rr'] is None for o in rung):
        print('Mục 45: còn kèo rung chưa chấm – chạy khuon/rung.py cham --ngay trước rồi chạy lại lượt chấm',file=sys.stderr)
    groups_rung={k:grp(v) for k,v in KG.nhom_rung(rung,out).items()}
    groups_hien.update(groups_rung)
    issues=[f'{label}: {g["danh_gia"]}, z {g["z"]:+.2f}' for label,g in groups.items()
            if g and g['z'] is not None and abs(g['z'])>=1.5]
    advice=groups.get('Ưu tiên') or {}
    overall=groups.get('Toàn bộ (trừ thẻ)') or {}
    if advice and (advice['roi']<0 or overall and advice['roi']<overall['roi']):
        issues.extend(f"{o['lab']} {o['mk']}: truy nguyên {o['res']} theo mục 26(e)" for o in out
                      if o.get('pri') and o['res'].startswith('Thua'))
    calibration=hieu_chuan(out)
    out_rr=bang_rr(a.ngay,groups_hien,calibration,issues)
    # mục 35: dưới bảng RR ngày – kèo đổi tier A/B giữa phân tích trước trận và lượt chốt T−20 (thắng/thua, vào/bỏ)
    doi_ab,thieu_ab=DT.dung_lai(a.ngay,folder,engine=rows,giai=leagues)
    DT.gan_ket_qua(doi_ab,out,DT.ket_qua_sheet(before))
    md_ab,rows_ab=DT.bang_ngay(a.ngay,doi_ab)
    out_rr=out_rr+[['']*9]+rows_ab
    plans=[]
    for o in out:
        cf=GIAI[o['tab']]
        r=o['row']
        az,ba=cf['cot']['thuc_te'],cf['cot']['ket_qua']
        plans.append(dict(range=dia_chi(cf['tab'],f'{az}{r}:{ba}{r}'),
                          values=[[o['az'],o['res'] if o['res']!='Không có giá' else '']]))
    for b,ot in zip(rows,out_truoc):   # mục 38: kết quả cửa lúc phân tích khi lượt chốt đổi cửa/mốc
        if DC.doi_cua(b):
            cf=GIAI[b['tab']]
            plans.append(dict(cell=dia_chi(cf['tab'],f"{cf['cot']['kq_truoc']}{b['row']}"),
                              value=ot['res'] if ot['res']!='Không có giá' else ''))
    plans.extend(DT.ke_hoach_bm(doi_ab,before))   # bù ô cột đổi tier còn thiếu (ngày trước khi chot.py tự ghi)
    if a.rr_row is not None:
        plans.append(dict(range=f"'Tổng kết RR tuần'!N{a.rr_row}:V{a.rr_row+len(out_rr)-1}",values=out_rr))
    rr=(a.rr_row,out_rr) if a.rr_row is not None else None
    path=folder/f'ke_hoach_ghi_ket_qua_{d}.json'
    report=dict(ngay=a.ngay,keo=out,nhom=groups,keo_truoc_chot=out_truoc,nhom_hien=groups_hien,keo_rung=rung,ung_vien_bai_hoc=issues,
                hieu_chuan=calibration,rr_sheet=out_rr,
                doi_tier_ab=dict(keo=doi_ab,tong=DT.tong(doi_ab),bang=md_ab,thieu=thieu_ab))
    count=cong_chan.xuat(path,ngay,rows,{ma:payload.get(ma,{}) for ma in leagues},before,plans,
                   giai=leagues,ket_qua=out,rr=rr,bien_ban=a.bien_ban,ho_so=[(folder/f'ket_qua_{d}.json',report)])
    print(f'{sum(o["rr"] is not None for o in out)}/{len(out)} kèo có RR, kế hoạch {count} ô')
    for label,g in groups_rung.items():
        print(f"RR {label}: {dong_rr(g)}")
    if (n:=L44.ghi_rr(out,folder)):   # mục 44: sổ RR bộ La Liga mới (commit cùng hồ sơ ngày)
        print(f'Mục 44: sổ RR La Liga thêm/đổi {n} kèo')
    if (n:=CD.cap_nhat(L44.dong_cu(out),folder)):   # mục 43: sổ cầu dao La Liga, nuôi bằng bản bộ cũ (commit cùng hồ sơ ngày)
        print(f'Mục 43: sổ cầu dao thêm/đổi {n} kèo')
    for note in issues:
        print(note)
    print(md_ab)
    try:   # mục 36 (ĐANG THỬ 15/12–30/01): Shadow / bị hạ nhưng vẫn về / nhãn giá – chỉ báo cáo, không ghi Sheet
        from rules import thu_36
        print(thu_36.bao_cao(ngay,ngay,folder))
    except (OSError,ValueError,KeyError) as exc:
        print(f'Mục 36 (ĐANG THỬ): chưa lập được báo cáo ngày – {exc}',file=sys.stderr)
    from rules import co_odds, diem_xi, do_tieu_chi, do_tin, gia_chay, gia_toi_thieu, nhan_r, phong_do_thu, soi_tai
    print(co_odds.bao_cao(thu_muc=folder))   # cờ odds lạ (ĐANG THỬ, trận từ 26/12): lũy kế có cờ / không cờ, chỉ báo cáo
    print(phong_do_thu.bao_cao(thu_muc=folder,dai=False))   # cờ ăn may, đối đầu PT/J1 (ĐANG THỬ, trận từ 26/12): lũy kế, chỉ báo cáo
    print(gia_chay.bao_cao(thu_muc=folder))   # giá chạy, ba dấu hiệu (ĐANG THỬ, trận từ 29/12): đếm tới 50 kèo thì báo Nam ngay, chỉ báo cáo
    print(gia_toi_thieu.tien_do(thu_muc=folder))   # giá tối thiểu (ĐANG THỬ, trận từ 30/12): đếm tới 150 trận thì báo Nam ngay, chỉ báo cáo
    try:   # R thử, kèo nên giảm hay giữ (ĐANG THỬ, trận từ 30/12): đếm tới 150 trận thì báo Nam ngay, chỉ báo cáo
        print(nhan_r.tien_do(thu_muc=folder))
    except Exception as exc:
        print(f'R thử: chưa đếm được – {exc}',file=sys.stderr)
    print(do_tin.bao_cao(thu_muc=folder))   # độ tin từng loại kèo (ĐANG THỬ, trận từ 26/12): lũy kế, chỉ báo cáo
    print(diem_xi.bao_cao(thu_muc=folder))   # điểm đội hình (ĐANG THỬ, trận từ 26/12): lũy kế, chỉ báo cáo
    print(do_tieu_chi.bao_cao(thu_muc=folder))   # chấp góc, góc H1, thẻ, mục 27 (ĐANG THỬ, trận từ 26/12): lũy kế, chỉ báo cáo
    print(soi_tai.dem(thu_muc=folder))   # kèo Tài bị câm (ĐANG THỬ, trận từ 28/12): đếm tới 50 thì báo Nam ngay, chỉ báo cáo
    try:   # Quant B chạy thử (trận từ 29/12): nối results/quant_b.json, chỉ đo
        from rules import quant_b
        print(quant_b.TEN_MUC,'•',quant_b.tien_do(quant_b.nap(thu_muc=folder)['keo']))
        from rules import quant_b2
        print(quant_b2.tien_do(quant_b2.nap(thu_muc=folder)['keo'],ten='Sổ cách cũ, ba nhà, ghi ngầm để so (không chép vào tin)'))
        print(quant_b2.tien_do_rung(folder))   # kèo rung có bộ 150 kèo riêng (Nam 30/12); rung.py cham đã chạy trước
    except Exception as exc:
        print(f'Quant B: chưa nối được sổ – {exc}',file=sys.stderr)
    try:   # Quant B 18 nhà (Nam 30/12, trận từ 31/12): nối results/quant_b3.json, đủ 150 kèo thì báo Nam ngay
        from rules import quant_b3
        print(quant_b3.tien_do(quant_b3.nap(thu_muc=folder)['keo']))
    except Exception as exc:
        print(f'Quant B 18 nhà: chưa nối được sổ – {type(exc).__name__}',file=sys.stderr)
    try:   # Biến động giá chạy thử (trận từ 31/12): nhật ký giá từng trận, nối results/bien_dong.json, đủ 150 trận thì báo Nam ngay
        from rules import bien_dong as BD
        so=BD.nap(thu_muc=folder)
        print(BD.TEN_MUC,*BD.cua_ngay(so,a.ngay),BD.tien_do(so),sep='\n')
    except Exception as exc:
        print(f'Biến động giá: chưa nối được sổ – {type(exc).__name__}',file=sys.stderr)
    try:   # Độ dày giá chạy thử (Nam 01/01, trận từ 01/01/2027): nối results/do_day.json, đủ 150 trận thì báo Nam ngay
        from rules import do_day
        print(do_day.tien_do(do_day.nap(thu_muc=folder)))
    except Exception as exc:
        print(f'Độ dày giá: chưa nối được sổ – {type(exc).__name__}',file=sys.stderr)
    try:   # Phá vỡ giá chạy thử (Nam 01/01/2027, trận từ 02/01): kèo giấy từ lịch sử giá, nối results/pha_vo.json, đủ 150 kèo thì báo Nam ngay
        from rules import pha_vo
        print(pha_vo.TEN,pha_vo.tien_do(pha_vo.nap(thu_muc=folder)),sep='\n')
    except Exception as exc:
        print(f'Phá vỡ giá: chưa nối được sổ – {type(exc).__name__}',file=sys.stderr)
    for note in thieu_ab:
        print('Mục 35 thiếu hồ sơ:',note)


if __name__=='__main__':
    main()
