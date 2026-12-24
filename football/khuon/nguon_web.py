"""Nguồn dự phòng đã đối chiếu với lịch FotMob/ESPN."""
from datetime import datetime, timedelta
from email.utils import parsedate_to_datetime
from functools import lru_cache
import re
from urllib.parse import urlencode, urljoin, urlsplit
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

from khuon.dinh_danh import doi_key, utc

JL = 'https://www.jleague.jp'
SM = 'https://www.sportsmole.co.uk'
TM = 'https://www.transfermarkt.com'
PITCH = 'https://pitchlabstats.com'
TRANSFER_J1 = f'{TM}/j1-league/sperrenausfaelle/wettbewerb/JAP1'
JST = ZoneInfo('Asia/Tokyo')
LONDON = ZoneInfo('Europe/London')
SM_LEAGUES = {'PL': ('premier-league', 'Premier League'),
              'LL': ('la-liga', 'La Liga'), 'BL': ('bundesliga', 'Bundesliga'),
              'J1': ('j1-league', 'J1 League'),
              'SA': ('serie-a', 'Serie A'), 'PT': ('primeira-liga', 'Primeira Liga'),
              'NL': ('eredivisie', 'Eredivisie')}
# Tên rút gọn Sports Mole dùng ở trang lịch (A1 mục 0(l) dòng 23, 27 áp mọi giải; J1 thêm 05/12).
SM_CLUBS = {'sv elversberg': 'elversberg', 'vfb stuttgart': 'stuttgart',
            'schalke 04': 'schalke', 'borussia dortmund': 'dortmund',
            'urawa red diamonds': 'urawa', 'cerezo osaka': 'cerezo',
            'sanfrecce hiroshima': 'hiroshima', 'yokohama f marinos': 'yokohama',
            'fagiano okayama': 'okayama', 'kashiwa reysol': 'reysol',
            'nec nijmegen': 'nijmegen', 'fortuna sittard': 'sittard', 'sparta rotterdam': 'sparta'}


@lru_cache(maxsize=128)
def page(url):
    from bs4 import BeautifulSoup

    target=urlsplit(url)
    if target.scheme!='https' or target.netloc not in {urlsplit(base).netloc for base in (JL,SM,TM,PITCH)}:
        raise ValueError('URL ngoài miền nguồn đã đối chiếu')
    with urlopen(Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=10) as response:
        if response.status != 200 or urlsplit(response.url).hostname != urlsplit(url).hostname:
            raise ValueError('Trang nguồn chuyển miền hoặc không trả HTTP 200')
        stamp = response.headers.get('Last-Modified') or response.headers.get('Date')
        return BeautifulSoup(response.read(), 'html.parser'), parsedate_to_datetime(stamp) if stamp else None


def read(reader):
    """Nguồn bổ sung hỏng vẫn cho phép thử nguồn tiếp theo."""
    try:
        return reader()
    except (OSError, ValueError, TypeError, KeyError, AttributeError, ImportError):
        return None


def same_teams(names, home, away):
    return tuple(map(doi_key, names)) == tuple(map(doi_key, (home, away)))


def jleague_url(home, away, kick):
    when = utc(kick).astimezone(JST)
    day = when.date().isoformat()
    query = urlencode(dict(enddate=day, period='custom', startdate=day))
    soup, _ = page(f'{JL}/en/j1/match/search-list/?{query}')
    for match in soup.select('a.m-schedule__link'):
        names = [x.get_text(' ', strip=True) for x in match.select('.m-schedule__team-name[data-media="pc"]')]
        time = match.select_one('.m-schedule__time-text')
        href = match.get('href', '')
        dated_path = rf'/en/match/j1/{when:%Y/%m%d}\d+/'

        if time and time.get_text(strip=True) == when.strftime('%H:%M') and re.fullmatch(dated_path, href):
            if same_teams(names, home, away):
                return urljoin(JL, href)
    return None


def jleague_match(soup, home, away, kick):
    title = soup.select_one('h1.visually-hidden')
    date = next((tag for tag in soup.select('.o-page-header__date') if tag.get_text(strip=True)), None)
    time = soup.select_one('.o-page-header__match-time')
    if not all((title, date, time)) or not same_teams(title.get_text(' ', strip=True).split(' vs '), home, away):
        return False
    when = datetime.strptime(f'{date.get_text(strip=True)} {time.get_text(strip=True)}',
                             '%a, %d %b %Y (JST) %H:%M').replace(tzinfo=JST)
    return when == utc(kick)


def jleague_xi(soup, home, away, kick):
    panel = soup.select_one('.o-lineup-widget__content')
    if not panel or not jleague_match(soup, home, away, kick):
        return None
    def display_name(node):
        name=node.get_text(' ',strip=True)
        surname,_,given=name.partition(' ')
        return f'{given} {surname.title()}' if given and surname.isupper() and not given.isupper() else name
    teams = tuple([display_name(p) for p in panel.select(
        f'.o-lineup-widget__content__players__{side}-player__details__name')]
        for side in ('home', 'away'))
    return teams if all(len(team) == len(set(map(doi_key, team))) == 11 for team in teams) else None


def jleague_ref(soup, home, away, kick):
    if not jleague_match(soup, home, away, kick):
        return None
    for label in soup.select('.m-additional-info__item-label'):
        if label.get_text(strip=True) == 'Referee':
            value = label.find_next_sibling(class_='m-additional-info__item-value')
            if value and value.get_text(strip=True):
                return dict(name=value.get_text(' ', strip=True), rm=0, ryc=None, ravg=None)
    return None


def jleague_bans(soup, names, kick, checked):
    heading = soup.select_one('h1.m-article-module__title')
    date = soup.select_one('.m-article-module__date')
    body = soup.select_one('p.m-article-module')
    if not all((heading, date, body)) or not heading.get_text(strip=True).startswith('Suspended Players ('):
        return None
    updated = datetime.strptime(date.get_text(strip=True), '%a, %d %b %Y, %H:%M (JST)').replace(tzinfo=JST)
    match = utc(kick).astimezone(JST)
    if updated > min(checked, match) or match - updated > timedelta(days=7):
        return None
    team_names = tuple(map(doi_key, names))
    players = [[], []]
    covers_day=False
    for line in body.stripped_strings:
        if line.startswith('Official /'):
            break
        fields = line.split(' / ', 4)
        if len(fields) != 5:
            continue
        player, team, _, sanction, games = fields
        team = doi_key(team)
        if team == 'kyoto':
            team = 'kyoto sanga'
        day = f'({match:%m/%d})'
        if re.search(rf'J1 LEAGUE [^()/]+{re.escape(day)}', games):
            covers_day=True
            if team in team_names:
                players[team_names.index(team)].append(dict(
                    name=player, reason='suspension', status='out', detail=f'Án {sanction}',
                    updated_utc=updated.isoformat()))
    return players, updated.isoformat(), covers_day


def jleague_discipline(names, kick, checked):
    soup, _ = page(f'{JL}/en/j1/news/')
    for anchor in soup.select('a[href^="/en/news/article/"]'):
        if not anchor.get_text(' ', strip=True).startswith('Suspended Players ('):
            continue
        url = urljoin(JL, anchor['href'])
        info = jleague_bans(page(url)[0], names, kick, checked)
        if info is not None:
            players, updated, covers_day = info
            if not covers_day:
                return None
            for side in players:
                for player in side:
                    player.update(source=url, checked_utc=checked.isoformat())
            return players, url, updated
    return None


def transfermarkt(soup, names, kick, observed):
    """Danh sách hiện hành. Nguy cơ vòng sau chỉ là ghi chú."""
    if observed is None or not timedelta(0) <= utc(kick) - observed <= timedelta(days=7):
        return None
    clubs = tuple(map(doi_key, names))
    results = [[], []]
    for heading in soup.select('.content-box-headline'):
        section = heading.get_text(' ', strip=True)
        if section not in ('Suspensions', 'Injuries', 'Risk of suspension'):
            continue
        table = heading.find_parent('div', class_='box')
        table = table.select_one('table.items') if table else None
        if not table:
            continue
        for row in table.select(':scope > tbody > tr'):
            cells = row.find_all('td', recursive=False)
            if len(cells) < 3:
                continue
            player = cells[0].select_one('a[href*="/profil/spieler/"]')
            club = cells[1].select_one('a[title]')
            team = doi_key(club['title']) if club else None
            if not player or team not in clubs:
                continue
            value = cells[2].get_text(' ', strip=True)
            if section == 'Risk of suspension':
                reason, status, detail = 'risk', 'unknown', f'{value} thẻ vàng, nguy cơ vòng sau'
                until = None
            else:
                reason = 'suspension' if section == 'Suspensions' else 'injury'
                if len(cells) < 4 or (reason == 'suspension' and 'suspension' not in value.casefold()):
                    continue
                end = cells[3].get_text(strip=True)
                if not re.fullmatch(r'\d{2}/\d{2}/\d{4}', end):
                    continue
                until = datetime.strptime(end, '%d/%m/%Y').date()
                if until <= utc(kick).date():
                    continue
                status, detail = 'out', value
            results[clubs.index(team)].append(dict(name=player.get_text(' ', strip=True),
                reason=reason, status=status, detail=detail,
                expected_return=until.isoformat() if until else None, checked_utc=observed.isoformat()))
    return results if any(results) else None


def transfer_j1(names, kick):
    when = utc(kick)
    if not timedelta(0) <= when - datetime.now(when.tzinfo) <= timedelta(days=7):
        return None
    soup, observed = page(TRANSFER_J1)
    sides = transfermarkt(soup, names, kick, observed)
    if sides:
        for side in sides:
            for player in side:
                player['source'] = TRANSFER_J1
    return sides


def sports_event(block, home, away, kick):
    if block is None:
        return False
    names = [x.get_text(' ', strip=True) for x in block.select('.team-title')]
    date = block.select_one('.date')
    def sports_key(name):
        key=doi_key(name)
        return SM_CLUBS.get(key,key)
    if not date or tuple(map(sports_key,names))!=tuple(map(sports_key,(home,away))):
        return False
    value = ' '.join(date.get_text(' ', strip=True).replace('·', ' ').split())
    match = re.fullmatch(r'(.+?)\s+(\d{1,2})(?:\.(\d{2}))?([ap]m)', value, re.I)
    if not match:
        return False
    day, hour, minute, period = match.groups()
    when = datetime.strptime(f'{day} {hour}:{minute or "00"}{period}', '%b %d, %Y %I:%M%p')
    return when.replace(tzinfo=LONDON) == utc(kick)


def sports_preview(soup, home, away, kick, checked):
    when = utc(kick)
    time = soup.select_one('time[itemprop="dateModified"][datetime], time[itemprop="datePublished"][datetime]')
    heading = soup.find('h2', string=lambda t: t and t.strip().casefold() == 'team news')
    times = soup.select('time[itemprop="dateModified"][datetime]') or ([time] if time else [])
    if not times or not heading or not sports_event(soup.select_one('.eventBlock'), home, away, kick):
        return None
    updated = utc(times[0]['datetime'])
    if updated > min(when, checked) or when - updated > timedelta(days=7):
        return None
    lineups = {}
    for tag in heading.find_all_next(['h2','p']):
        if tag.name == 'h2':
            break
        strong = tag.find('strong')
        if not strong:
            continue
        label = re.fullmatch(r'(.+) (?:possible|predicted) starting lineup:', strong.get_text(' ', strip=True), re.I)
        if not label:
            continue
        # Sports Mole có cả dạng nhãn đứng riêng và nhãn chung đoạn với XI.
        raw = tag.get_text(' ', strip=True)[len(strong.get_text(' ', strip=True)):].strip()
        if not raw:
            following = tag.find_next_sibling('p')
            raw = following.get_text(' ', strip=True) if following else ''
        names = [p.strip() for p in re.split(r'[,;]', raw) if p.strip()]
        if len(names) == len(set(map(doi_key, names))) == 11:
            lineups[doi_key(label.group(1))] = names
    pair = tuple(lineups.get(doi_key(name)) for name in (home, away))
    return dict(xi=pair if all(pair) else None, updated=updated.isoformat())


def sports_fixture(ma, home, away, kick):
    league = SM_LEAGUES.get(ma)
    if not league:
        return None
    slug, label = league
    soup, _ = page(f'{SM}/football/{slug}/fixtures.html')
    for block in soup.select('.eventBlock'):
        link = block if block.get('href') else block.select_one('a.stretched-link[href]')
        if link and sports_event(block, home, away, kick):
            return urljoin(SM, link['href']), slug, label
    return None


def sports_news(fixture, home, away, kick, checked):
    if not fixture:
        return None
    game, _, _ = fixture
    soup, _ = page(game)
    for link in soup.select('a.card[href*="/preview/"]'):
        url = urljoin(SM, link['href'])
        data = sports_preview(page(url)[0], home, away, kick, checked)
        if data:
            return dict(data, url=url)
    return None


def sports_table(soup, name, league, preview, url):
    table = soup.select_one('table')
    if not table or len(soup.select('h1')) != 1 or league not in soup.h1.get_text(' ', strip=True):
        return None
    rows = []
    for tr in table.select('tbody tr'):
        cols = [td.get_text(' ', strip=True) for td in tr.find_all('td', recursive=False)]
        if len(cols) >= 10 and all(cols[i].isdigit() for i in (0, 2, 9)):
            rows.append((int(cols[0]), doi_key(cols[1]), int(cols[2]), int(cols[9])))
    if len(rows) not in (18, 20) or [row[0] for row in rows] != list(range(1, len(rows)+1)):
        return None
    key=doi_key(name)
    club = next((r for r in rows if SM_CLUBS.get(r[1],r[1]) == SM_CLUBS.get(key,key)), None)
    if not club:
        return None
    rank, _, played, points = club
    if not 0 <= played <= 2*(len(rows)-1):
        return None
    # Mốc vị trí thay đổi theo giải. Bundesliga có suất play-off ở hạng 16.
    cutoff = len(rows)-2
    target = (rows[cutoff-2] if rank >= cutoff else rows[cutoff-1]) if rank >= cutoff-4 else rows[0]
    pos, _, _, target_points = target
    gap = points - target_points
    difference = f'hơn hạng {pos} {gap} điểm' if gap > 0 else (
        f'kém hạng {pos} {-gap} điểm' if gap < 0 else f'bằng điểm hạng {pos}')
    goal = ('bám nhóm an toàn' if rank >= cutoff else 'giữ khoảng cách với vùng cuối bảng'
            if rank >= cutoff-4 else 'bám nhóm đầu bảng' if rank > 1 else 'giữ ngôi đầu')
    return dict(rank=f'#{rank} ({points} điểm)', rank_source=url, goal_source=preview['url'],
                goal=f'{goal} (suy từ BXH: {difference}, còn {2*(len(rows)-1)-played} trận)',
                goal_basis='BXH', goal_confirmed=False, goal_reason=None)


def pitch_profile(soup, name, league, kick, observed):
    when = utc(kick)
    identity = soup.select_one('h1')
    if not identity or sorted(doi_key(identity.get_text(' ', strip=True).partition(':')[0]).split()) != sorted(doi_key(name).split()):
        return None
    year = when.year - (when.month < 7)
    season = f'{year}/{(year+1)%100:02d}'
    table = next((t for t in soup.select('table') if t.caption and t.caption.get_text(strip=True) == 'By season'), None)
    season_box = next((p for p in soup.select('.pph-v') if
                       (label := p.select_one('.pph-l')) and label.get_text(strip=True) == f'This season ({season})'), None)
    dates = [datetime.fromisoformat(t['datetime']).date() for t in soup.select('.lgr-gr time[datetime]')]
    if not table or not season_box or not dates or observed is None:
        return None
    latest = max(dates)
    if latest >= when.date() or latest > observed.date():
        return None
    for tr in table.select('tbody tr'):
        cells = [c.get_text(' ', strip=True) for c in tr.find_all(['td','th'], recursive=False)]
        if len(cells) < 5 or cells[:2] != [season, league]:
            continue
        averages = season_box.select('b')
        games, yellow, red = int(cells[2]), float(cells[3]), float(cells[4])
        if len(averages) == 2 and games >= 10 and abs(float(averages[0].get_text(strip=True)) - yellow) <= .051:
            return dict(name=name, rm=games, ryc=yellow, ravg=float(averages[1].get_text(strip=True)),
                        red=red, fouls=None, season=season, as_of=latest.isoformat())
    return None


def pitch_ref(name, league, kick):
    index, _ = page(f'{PITCH}/referees')
    key = sorted(doi_key(name).split())
    matches = {urljoin(PITCH, a['href']) for a in index.select('a[href^="/referee/"]')
               if sorted(doi_key(a.get_text(' ', strip=True)).split()) == key}
    if len(matches) != 1:
        return None
    url = matches.pop()
    soup, observed = page(url)
    found = pitch_profile(soup, name, league, kick, observed)
    return dict(found, source=url) if found else None
