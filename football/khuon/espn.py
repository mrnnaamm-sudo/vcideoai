"""Công cụ đọc API công khai của ESPN. Bộ máy chuẩn chỉ dùng để bổ sung góc/thẻ trận cũ theo từng trường còn thiếu sau FotMob.
Kiểm từ cloud Phan-tich-A1-Cloud 04/12/2026: site.api.espn.com trả 200; FotMob API trả 401 từ cloud.
Có: tỉ số H1/FT, góc FT, góc H1 (đếm dòng 'Corner, …' trong bình luận – J1 thường KHÔNG có bình luận → None), thẻ vàng/đỏ (+ phút),
     phạm lỗi, cầm bóng, sút, đội hình ra sân + sơ đồ, lịch/kết quả đội (mọi giải) để dựng mẫu 10 trận, đối đầu nhiều mùa (doi_dau).
Không có: tên trọng tài (ESPN không trả) → ghi 'Chưa công bố' theo QUY_TRINH, hoặc người dùng/nguồn khác bổ sung.
Ngày của scoreboard theo giờ Mỹ (ET): trận 00:45 giờ VN ngày D nằm ở dates=D−1.
CLI: python3 -B khuon/espn.py <PL|LL|BL|SA|PT|NL|J1|CL|EL> <YYYYMMDD>   → in thống kê mọi trận ngày đó."""
import json,os,re,subprocess,sys,time
from tempfile import NamedTemporaryFile
D=os.environ.get('KHUON_ESPN_CACHE') or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'data','espn'); os.makedirs(D,exist_ok=True)
SLUG={'PL':'eng.1','LL':'esp.1','BL':'ger.1','J1':'jpn.1','CL':'uefa.champions','EL':'uefa.europa','SA':'ita.1','PT':'por.1','NL':'ned.1'}
B='https://site.api.espn.com/apis/site/v2/sports/soccer'
def _get(url,path,max_age):
    if os.path.exists(path) and (max_age is None or time.time()-os.path.getmtime(path)<max_age):
        try: return json.load(open(path))
        except Exception: pass
    with NamedTemporaryFile(dir=D) as tmp:
        r=subprocess.run(['curl','-sS','-m','15',url,'-o',tmp.name,'-w','%{http_code}'],
                         capture_output=True,text=True)
        if r.stdout.strip()=='200':
            data=json.load(tmp)
            with NamedTemporaryFile(dir=D,mode='w',delete=False) as cache:
                json.dump(data,cache)
            os.replace(cache.name,path)
            return data
    raise RuntimeError(f'ESPN lỗi {url} (mã {r.stdout})')
def lich_ngay(giai,ymd,max_age=1800):
    s=SLUG.get(giai,giai); return _get(f'{B}/{s}/scoreboard?dates={ymd}',f'{D}/sb_{s}_{ymd}.json',max_age).get('events',[])
def tran(giai,eid,da_xong=True,max_age=1800):
    s=SLUG.get(giai,giai); return _get(f'{B}/{s}/summary?event={eid}',f'{D}/m_{s}_{eid}.json',None if da_xong else max_age)
def lich_doi(team_id,max_age=6*3600):
    """Lịch + kết quả đội ở mọi giải mùa hiện tại (ESPN 'all'); dùng để lấy 10 trận gần nhất VĐQG + C1/EL theo mục 1."""
    return _get(f'{B}/all/teams/{team_id}/schedule',f'{D}/t_{team_id}.json',max_age).get('events',[])
def lich_doi_mua(team_id,mua,max_age=None):
    """Lịch + kết quả đội mùa <mua> (năm bắt đầu mùa, ví dụ 2024 = 2024/25), mọi giải – dùng cho đối đầu (mục 12)."""
    return _get(f'{B}/all/teams/{team_id}/schedule?season={mua}',f'{D}/t_{team_id}_{mua}.json',max_age).get('events',[])
def doi_dau(team_id,doi_thu_id,mua_tu=2021,mua_den=None,toi_da=10):
    """Các trận đối đầu đã đá (mới nhất trước) giữa 2 đội, quét lịch từng mùa; trả [(ngày, event_id, slug giải)]."""
    mua_den=mua_den or int(time.strftime('%Y')); out=[]
    for m in range(mua_den,mua_tu-1,-1):
        try: ev=lich_doi_mua(team_id,m,None if m<mua_den else 6*3600)
        except RuntimeError: continue
        for e in ev:
            ids={c['team']['id'] for c in e['competitions'][0]['competitors']}
            if str(doi_thu_id) in ids and e['competitions'][0].get('status',{}).get('type',{}).get('completed'):
                out.append((e['date'][:10],e['id'],(e.get('league') or {}).get('slug')))
    out=sorted(set(out),reverse=True); return out[:toi_da]
def _phut(s):
    m=re.match(r"(\d+)'(?:\+(\d+)')?",s or ''); return (int(m.group(1)),int(m.group(2) or 0)) if m else None
def thong_ke(d):
    """Tóm tắt 1 trận từ summary ESPN theo các trường bộ máy cần khi chấm (AZ)."""
    h=d['header']['competitions'][0]; cs=h['competitors']
    nha=next(c for c in cs if c.get('homeAway')=='home'); khach=next(c for c in cs if c.get('homeAway')=='away')
    def ls(c,i):
        l=c.get('linescores') or []; return int(l[i]['displayValue']) if len(l)>i else None
    st={t['team']['displayName']:{x['name']:x['displayValue'] for x in t.get('statistics',[])} for t in (d.get('boxscore') or {}).get('teams',[])}
    def so(ten,k):
        v=st.get(ten,{}).get(k); return float(v) if v not in (None,'') else None
    tn,tk=nha['team']['displayName'],khach['team']['displayName']
    cm=d.get('commentary') or []
    goc=[x for x in cm if x.get('text','').startswith('Corner,')]
    goc_h1=None
    if goc:
        goc_h1=0
        for x in goc:
            p=_phut((x.get('time') or {}).get('displayValue'))
            if p and p[0]<=45: goc_h1+=1
    tong_goc=(so(tn,'wonCorners') or 0)+(so(tk,'wonCorners') or 0)
    if goc and len(goc)!=tong_goc: goc_h1=None   # bình luận thiếu dòng → không dùng số H1
    the=[(k['type']['text'],(k.get('clock') or {}).get('displayValue'),(k.get('team') or {}).get('displayName')) for k in d.get('keyEvents',[]) if 'Card' in k['type']['text']]
    doi_hinh={r['team']['displayName']:{'so_do':r.get('formation'),'ra_san':[p['athlete']['displayName'] for p in r.get('roster',[]) if p.get('starter')]} for r in d.get('rosters',[])}
    return {'nha':tn,'khach':tk,'xong':h.get('status',{}).get('type',{}).get('completed'),
            'h1':[ls(nha,0),ls(khach,0)],'ft':[int(nha.get('score') or 0),int(khach.get('score') or 0)],
            'goc_ft':[so(tn,'wonCorners'),so(tk,'wonCorners')],'goc_h1':goc_h1,
            'vang':[so(tn,'yellowCards'),so(tk,'yellowCards')],'do':[so(tn,'redCards'),so(tk,'redCards')],
            'pham_loi':[so(tn,'foulsCommitted'),so(tk,'foulsCommitted')],'cam_bong':[so(tn,'possessionPct'),so(tk,'possessionPct')],
            'sut':[so(tn,'totalShots'),so(tk,'totalShots')],'sut_trung':[so(tn,'shotsOnTarget'),so(tk,'shotsOnTarget')],
            'the':the,'doi_hinh':doi_hinh,'trong_tai':None,'nguon':'ESPN (site.api.espn.com)'}
if __name__=='__main__':
    g,ymd=sys.argv[1],sys.argv[2]
    for e in lich_ngay(g,ymd):
        t=thong_ke(tran(g,e['id'],da_xong=e['status']['type'].get('completed',False)))
        print(json.dumps({k:t[k] for k in ('nha','khach','xong','h1','ft','goc_ft','goc_h1','vang','do')},ensure_ascii=False))
