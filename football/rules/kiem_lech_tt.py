"""KIỂM CHI TIẾT QUY TẮC LỆCH THỊ TRƯỜNG (mục 8, áp từ 28/11 10:40 – A1 7fd416a771fb).
Quy tắc A1: lệch = xác suất ước tính − xác suất công bằng nhà cái; kèo đạt A/B mà lệch > 8 điểm → tối đa C+,
không Ưu tiên/TOP; tier A cần lệch ≤ 8 điểm.

python3 -B rules/kiem_lech_tt.py [results/engine_*.json ...] [--kq kq.json]
  kq.json (tùy chọn) = {"<tab>:<dòng>": "Thắng|Thua|Hoàn|Thắng nửa|Thua nửa"} để tính RR từng nhóm.
Chỉ đọc, không sửa gì. Lỗi chấm → in 'SAI' kèm kèo; không lỗi → 'ĐÚNG'."""
import json,os,sys,glob,re,datetime as dt
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rules import la_liga_44 as L44
AP=dt.datetime(2026,11,28,10,40)          # thời điểm áp quy tắc (giờ VN)
NG=0.08
COR_10_30_60=dt.datetime(2026,12,11,15,57)   # mục 8 góc FT 10/30/60 áp từ PR 86 (aefaad1, 11/12 15:57 VN); trước đó 40/30/30
def rr(r,o):
    return {'Thắng':o-1,'Thắng nửa':(o-1)/2,'Hoàn':0,'Thua nửa':-0.5,'Thua':-1}.get(r)
def ngay_tep(d,mo):
    """Tên tệp engine_<dd-mm> không ghi năm: mùa 2026/27, tháng 7–12 là 2026, tháng 1–6 là 2027 (lỗi 30/12: ghi cứng 2026)."""
    return dt.date(2026 if mo>=7 else 2027,mo,d)

def kiem(engine,ngay):
    err=[];rows=[];truoc=0
    for o in engine:
            err.extend(f"{o['tab']}{o['row']} {o['lab']} • {o['mk']}: {z}" for z in L44.loi_ho_so(o))
            if o.get('b44'): o=dict(L44.nhu_cu(o),pri=None,top=None)   # mục 44: phần dưới kiểm bản bộ cũ lưu song song
            if o['mk']=='card' or not o.get('odds') or not o.get('pf'): continue
            hh,mm=map(int,o['time'].split(':')); ko=dt.datetime.combine(ngay,dt.time(hh,mm))
            tag=f"{o['tab']}{o['row']} {o['lab']} • {o['mk']} @{o['odds']}"
            # (1) xác suất công bằng tính lại từ giá hai cửa
            od=[s['odds'] for s in o['sides']]; oo=od[1-o['side']]
            if oo:
                pf2=(1/o['odds'])/(1/o['odds']+1/oo)
                if abs(pf2-o['pf'])>1e-6: err.append(f"{tag}: mục 8 AT/AU: xác suất công bằng lưu {o['pf']:.4f} ≠ tính lại {pf2:.4f}")
            pm_gia=(o['evm']+1)/o['odds']
            psa=(o['ps']+o['pf'])/2
            # trọng số theo phiên bản tại giờ đá (review tuần 07–14/12, Nam duyệt 14/12): góc FT 10/30/60 chỉ từ 11/12 15:57
            w=(0.1,0.3,0.6) if (o['mk']=='cor' and ko>=COR_10_30_60) or o['mk'] in ('tgn','tgk') else (0.4,0.3,0.3)   # mục 39(b): góc đội như góc FT
            ev_check=o['odds']*(w[0]*pm_gia+w[1]*psa+w[2]*o['pf'])-1
            if o['mk'] in ('btts','tgk'):   # mục 41 (Nam 21/12 15:09): BTTS, góc đội khách 60/20/20; hồ sơ trước đó giữ trọng số cũ
                ev41=o['odds']*(0.6*pm_gia+0.2*psa+0.2*o['pf'])-1
                if abs(ev41-o['ev'])<=1e-6: ev_check=ev41
            if abs(psa-o['psa'])>1e-6 or abs(ev_check-o['ev'])>1e-6:
                err.append(f"{tag}: mẫu co hoặc EV không khớp mục 8")
            pe=(o['ev']+1)/o['odds']; gap=pe-o['pf']
            pre=next((k.replace('tier ','') for mm_,k,dd in o['steps'] if mm_=='8' and k.startswith('tier ')),None)
            cap=any(mm_=='8' and dd=='C+' and 'lệch thị trường' in k for mm_,k,dd in o['steps'])
            rows.append(dict(tag=tag,key=f"{o['tab']}:{o['row']}",odds=o['odds'],gap=gap,pre=pre,t=o['t'],cap=cap,pri=o.get('pri'),top=o.get('top'),truoc=ko<AP))
            if ko<AP: truoc+=1; continue          # kèo đã chốt/đã đá trước khi áp: giữ nguyên, không tính lỗi
            if pre in('A','B') and gap>NG+1e-9 and not cap: err.append(f"{tag}: lệch {gap*100:.1f} > 8 nhưng KHÔNG bị chặn (tier {o['t']})")
            if cap and gap<=NG: err.append(f"{tag}: lệch {gap*100:.1f} ≤ 8 nhưng bị chặn")
            if cap and (o['t'] not in('C+','C') or o.get('pri') or o.get('top')): err.append(f"{tag}: bị chặn mà vẫn tier {o['t']} / Ưu tiên {o.get('pri')} / {o.get('top')}")
            if cap and not any(f"{gap*100:.1f} điểm" in n for n in o['notes']): err.append(f"{tag}: ghi chú mục 8 thiếu hoặc sai số điểm lệch ({gap*100:.1f})")
            if o['t']=='A' and gap>NG: err.append(f"{tag}: tier A mà lệch {gap*100:.1f} > 8")
    return err,rows,truoc


if __name__=='__main__':
    import argparse

    ap=argparse.ArgumentParser()
    ap.add_argument('files',nargs='*')
    ap.add_argument('--kq')
    a=ap.parse_args()
    kq=json.load(open(a.kq)) if a.kq else {}
    err=[]; rows=[]; truoc=0
    for f in a.files or sorted(glob.glob('results/engine_*.json')):
        m=re.search(r'engine_(\d\d)-(\d\d)',f)
        if not m:
            continue
        d,mo=map(int,m.groups())
        e,r,n=kiem(json.load(open(f)),ngay_tep(d,mo))
        err.extend(e); rows.extend(r); truoc+=n
    sau=[r for r in rows if not r['truoc']]
    print(f"Đã kiểm {len(rows)} kèo có giá hai cửa ({len(sau)} sau khi áp, {truoc} trước khi áp – giữ nguyên).")
    print('Nhóm: bị chặn', sum(r['cap'] for r in sau), '• A/B giữ (lệch ≤ 8)', sum(r['t'] in('A','B') for r in sau),
          '• sát ngưỡng 6–8 điểm', sum(r['t'] in('A','B') and 0.06<r['gap']<=NG for r in sau))
    for r in sau:
        if r['cap']: print('  chặn:',r['tag'],f"lệch {r['gap']*100:.1f} • {r['pre']} → {r['t']}")
    if kq:
        def g(nm,L):
            v=[rr(kq[r['key']],r['odds']) for r in L if kq.get(r['key']) in('Thắng','Thắng nửa','Hoàn','Thua nửa','Thua')]
            print(f"  RR {nm}: {len(v)} kèo đã chấm, {sum(v):+.2f}R" + (f", ROI {sum(v)/len(v)*100:+.1f}%" if v else ''))
        print('RR theo nhóm (1R/kèo, tính như chưa chặn):')
        g('bị chặn (lệch > 8)',[r for r in sau if r['cap']])
        g('A/B giữ lại',[r for r in sau if r['t'] in('A','B')])
        g('sát ngưỡng 6–8 điểm',[r for r in sau if r['t'] in('A','B') and 0.06<r['gap']<=NG])
        g('trước khi áp, lệch > 8 & A/B',[r for r in rows if r['truoc'] and r['gap']>NG and r['pre'] in('A','B')])
    print('SAI – '+str(len(err))+' lỗi:\n  '+'\n  '.join(err) if err else 'ĐÚNG – quy tắc lệch thị trường chấm đúng A1 ở mọi kèo sau khi áp.')
    sys.exit(1 if err else 0)
