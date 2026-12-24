"""Dự phòng riêng góc và thẻ của trận cũ khi FotMob thiếu trường."""
from functools import lru_cache

from khuon import espn

GIAI_ESPN = {
    'J1 League': 'jpn.1', 'English Premier League': 'eng.1',
    'Spanish LALIGA': 'esp.1', 'German Bundesliga': 'ger.1',
    'Italian Serie A': 'ita.1', 'Portuguese Primeira Liga': 'por.1',
    'Dutch Eredivisie': 'ned.1',
    'UEFA Champions League': 'uefa.champions', 'UEFA Europa League': 'uefa.europa',
    'ACL Elite': 'afc.champions', 'ACL Two': 'afc.championstwo',
}


@lru_cache(maxsize=256)
def theo_ngay(slug, ngay):
    return espn.lich_ngay(slug, ngay, max_age=None)


def goc_the(fm, giai, thieu):
    if not thieu or giai not in GIAI_ESPN:
        return {}, None
    g=fm['general']
    try:
        data=tran_mau(giai,g['homeTeam']['name'],g['awayTeam']['name'],fm['header']['status']['utcTime'])
    except (RuntimeError,KeyError,ValueError,TypeError) as exc:
        return {},f'ESPN không có số đã kiểm ({exc})'
    if not data:
        return {}, 'ESPN chưa có trận trùng giờ và hai đội hoặc tỷ số 90 phút'
    fields={'cf_ca':'goc_ft','h1':'goc_h1','yellow_cards':'vang','red_cards':'do'}
    return {k:data[fields[k]] for k in thieu},data['url']


def names(comp):
    by_side={t['homeAway']:t['team']['displayName'] for t in comp['competitors']}
    return by_side['home'],by_side['away']


@lru_cache(maxsize=512)
def tim_tran(giai, home, away, kick, finished=False):
    """Dùng cả ngày ET lẫn VN, đối chiếu cả hai đội, UTC và trạng thái."""
    from zoneinfo import ZoneInfo
    from khuon.dinh_danh import cung_tran, utc

    slug=GIAI_ESPN.get(giai,giai)
    time=utc(kick)
    dates=dict.fromkeys(time.astimezone(ZoneInfo(z)).strftime('%Y%m%d')
                        for z in ('America/New_York','Asia/Ho_Chi_Minh'))
    for day in dates:
        try:
            events=theo_ngay(slug,day) if finished else espn.lich_ngay(slug,day)
        except RuntimeError:
            continue
        for event in events:
            comp=event['competitions'][0]
            if not cung_tran(home,away,kick,*names(comp),event['date']):
                continue
            if finished and not comp['status']['type'].get('completed'):
                continue
            doc=espn.tran(slug,event['id'],da_xong=finished)
            header=doc['header']['competitions'][0]
            if cung_tran(home,away,kick,*names(header),header['date']):
                return doc, f'{espn.B}/{slug}/summary?event={event["id"]}'
    return None,None


def tran_mau(giai,home,away,kick):
    doc,url=tim_tran(giai,home,away,kick,True)
    if not doc:
        return None
    comp=doc['header']['competitions'][0]
    if (comp['status']['type'].get('name')!='STATUS_FULL_TIME'
            or not all(str(t.get('score')).isdigit() for t in comp['competitors'])):
        return None
    data=espn.thong_ke(doc)
    return dict(data,url=url)


def xi(doc, home, away):
    from khuon.dinh_danh import doi_key

    if not doc:
        return None
    # ESPN cung cấp cờ starter rõ ràng. Roster đăng ký thiếu 11 starter bị bỏ.
    values={}
    for roster in doc.get('rosters',[]):
        team=doi_key(roster['team']['displayName'])
        players=[p['athlete']['displayName'] for p in roster.get('roster',[]) if p.get('starter') is True]
        if len(set(players))==11:
            values[team]=players
    pair=tuple(values.get(doi_key(t)) for t in (home,away))
    return pair if all(pair) else None


def h2h(doc,kick,team_ids):
    from khuon.dinh_danh import doi_key, utc

    rows=[]
    for series in (doc or {}).get('seasonseries',[]):
        if series.get('type')!='head-to-head':
            continue
        for event in series['events']:
            if event['statusType']['name']!='STATUS_FULL_TIME' or utc(event['date'])>=utc(kick):
                continue
            home,away=names(event)
            pair=tuple(team_ids.get(doi_key(t)) for t in (home,away))
            scores={t['homeAway']:t.get('score') for t in event['competitors']}
            if not all(pair) or not all(str(scores.get(t)).isdigit() for t in ('home','away')):
                continue
            rows.append(dict(date=event['date'][:10],kick=event['date'],comp=event.get('competitionName'),
                home_id=pair[0],away_id=pair[1],home=home,away=away,
                hg=int(scores['home']),ag=int(scores['away']),ket_thuc='FT',
                fid='ESPN:'+event['id'],nguon='ESPN',cu=(utc(kick)-utc(event['date'])).days>1826))
    return rows


def lich_doi(doc, name, team_id, domestic=None):
    from khuon.dinh_danh import doi_key

    if not doc:
        return None
    competitors=doc['header']['competitions'][0]['competitors']
    team=next((c['team'] for c in competitors if doi_key(c['team']['displayName'])==doi_key(name)),None)
    if not team:
        return None
    reverse={v:k for k,v in GIAI_ESPN.items()}
    if domestic:
        reverse.update(domestic)
    fx=[]
    for e in espn.lich_doi(team['id']):
        slug=(e.get('league') or {}).get('slug')
        if slug not in reverse:
            continue
        comp=e['competitions'][0]
        teams={c['homeAway']:c['team'] for c in comp['competitors']}
        if not any(t['id']==team['id'] for t in teams.values()):
            continue
        opp=next(t for t in teams.values() if t['id']!=team['id'])
        status=comp['status']['type']
        fx.append(dict(id='espn:'+e['id'],
            **{k:dict(id=team_id if t['id']==team['id'] else 'espn:'+str(t['id']),name=t['displayName'])
               for k,t in teams.items()},
            opponent={'name':opp['displayName']},
            tournament={'name':reverse[slug]},
            status=dict(utcTime=e['date'],finished=status.get('completed'),
                        cancelled=status.get('name')=='STATUS_CANCELED',
                        postponed=status.get('name')=='STATUS_POSTPONED'),
            espn=e,ma_ten_mau=reverse[slug],team_id=team_id))
    return fx or None


def bxh(giai):
    slug=GIAI_ESPN.get(giai,giai)
    url=f'https://site.api.espn.com/apis/v2/sports/soccer/{slug}/standings'
    return espn._get(url,f'{espn.D}/bxh_{slug}.json',1800),url
