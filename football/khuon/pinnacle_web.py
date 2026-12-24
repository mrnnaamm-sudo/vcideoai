"""NGUỒN GIÁ PINNACLE THAY THẾ khi Odds API hết lượt (mục 6: chấp/tài xỉu bàn = giá Pinnacle mới nhất).
Đọc dữ liệu công khai mà chính trang pinnacle.com dùng (guest.api.arcadia.pinnacle.com, không cần khóa),
đổi sang ĐÚNG định dạng Odds API (spreads/totals, giá thập phân) để bộ máy dùng y như cũ.

python3 khuon/pinnacle_web.py <mã giải> <tệp ra> [<tệp Odds API tham chiếu để khớp tên đội>]
mã giải: J1=2157, PL=1980, LL=2196, BL=1842, SA=2436, PT=2386, NL=1928 (tra thêm: /0.1/sports/29/leagues)."""
import json
import sys
import time
import datetime as dt
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from khuon.dinh_danh import cung_tran,doi_key,utc
from rules.cong_chan import ghi

LID={'J1':2157,'PL':1980,'LL':2196,'BL':1842,'CL':2627,'EL':2630,'SA':2436,'PT':2386,'NL':1928}
B='https://guest.api.arcadia.pinnacle.com/0.1'


def _mot_lan(url):
    try:
        req=Request(url,headers={'User-Agent':'Mozilla/5.0'})
        with urlopen(req,timeout=15) as response:
            return response.status,response.read()
    except HTTPError as exc:
        return exc.code,None
    except (OSError,URLError) as exc:
        error=str(exc)
        return 403 if 'Tunnel connection failed: 403' in error else error,None


def get(url):
    """Arcadia thỉnh thoảng trả 401/429/5xx hoặc rớt mạng một lần (22/12: một lần 401 làm mất giá kèo mở rộng cả giải) → thử tối đa 3 lần."""
    for cho in (1,3,None):
        code,body=_mot_lan(url)
        thu_lai=isinstance(code,str) or code in (401,429) or code>=500
        if cho is None or not url.startswith(B) or not thu_lai:
            return code,body
        time.sleep(cho)


def dec(a):
    return round(1+a/100,3) if a>0 else round(1+100/abs(a),3)


def lay_gia(ma,out,ref=None):
    out=Path(out)
    out.parent.mkdir(parents=True,exist_ok=True)
    lid=LID[ma]
    status_path=out.with_name(out.stem+'_http.json')
    sources={'Odds API':get('https://api.the-odds-api.com/v4/sports/')[0],
             'www.pinnacle.com':get('https://www.pinnacle.com/')[0]}
    for kind in ('matchups','markets/straight'):
        code,body=get(f'{B}/leagues/{lid}/{kind}')
        sources[f'Arcadia {kind}']=code
        if kind=='matchups':
            matchups=body
        else:
            markets=body
    ghi(status_path,sources)
    if matchups is None or markets is None:
        raise RuntimeError(f'Pinnacle Arcadia thiếu dữ liệu: {sources}')
    M,K=json.loads(matchups),json.loads(markets)
    if not isinstance(M,list) or not isinstance(K,list):
        raise ValueError(f'Arcadia trả cấu trúc lạ: {sources}')
    R=json.loads(Path(ref).read_text()) if ref and Path(ref).exists() else []
    now=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'); ev=[]
    for m in M:
        if m.get('type')!='matchup' or m.get('parentId') or m.get('isLive'): continue
        p={x['alignment']:x['name'] for x in m['participants']}
        hn,an=p.get('home'),p.get('away')
        if not hn or not an: continue
        r=next((e for e in R if cung_tran(hn,an,m['startTime'],e['home_team'],e['away_team'],e['commence_time'])),None)
        H,A=(r['home_team'],r['away_team']) if r else (hn,an)
        mk=[]
        for k in K:
            if k['matchupId']!=m['id'] or k['period']!=0 or k.get('isAlternate') or k['type'] not in('spread','total'): continue
            pr={x['designation']:x for x in k['prices']}
            if k['type']=='spread' and {'home','away'}<=pr.keys():
                mk.append(dict(key='spreads',last_update=now,outcomes=[dict(name=H,price=dec(pr['home']['price']),point=pr['home']['points']),dict(name=A,price=dec(pr['away']['price']),point=pr['away']['points'])]))
            elif k['type']=='total' and {'over','under'}<=pr.keys():
                mk.append(dict(key='totals',last_update=now,outcomes=[dict(name='Over',price=dec(pr['over']['price']),point=pr['over']['points']),dict(name='Under',price=dec(pr['under']['price']),point=pr['under']['points'])]))
        if not mk:
            continue
        ev.append(dict(id=str(m['id']),commence_time=m['startTime'],home_team=H,away_team=A,nguon='Pinnacle guest Arcadia',http=sources,
                       bookmakers=[dict(key='pinnacle',title='Pinnacle',last_update=now,markets=mk)]))
    # trận đã bắt đầu không còn trên Pinnacle → giữ giá chốt cuối từ lần lấy trước (cùng tệp), không để mất giá
    key=lambda e:(doi_key(e['home_team']),doi_key(e['away_team']),utc(e['commence_time']))
    if out.exists():
        co={key(e) for e in ev}
        now_utc=utc(now)
        for e in json.loads(out.read_text()):
            if key(e) not in co and utc(e['commence_time'])<=now_utc:
                ev.append(dict(e,giu_gia_truoc=True))
    ghi(out,ev)
    print(f'{len(ev)} trận → {out} lúc {now} • {sources}')
    return sources


def main(*args):
    try:
        lay_gia(*args)
    except (OSError,ValueError,RuntimeError,KeyError) as exc:
        raise SystemExit(f'LỖI Pinnacle: {exc}')


if __name__=='__main__': main(*sys.argv[1:])
