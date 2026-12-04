"""Tải API FotMob, dự phòng bằng dữ liệu nhúng trên trang công khai cùng ID."""
import json
import os
import re
import time
from tempfile import NamedTemporaryFile
from urllib.request import Request, urlopen
from urllib.parse import parse_qs, urlsplit
from khuon.dinh_danh import utc

D = os.environ.get('KHUON_FOTMOB_CACHE') or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'fm')
os.makedirs(D, exist_ok=True)
BASE = 'https://www.fotmob.com'
LEAGUE_PATHS = {223: 'j-league', 47: 'premier-league', 87: 'laliga', 54: 'bundesliga',
                42: 'champions-league', 73: 'europa-league'}


def _download(path):
    request = Request(BASE + path, headers={'User-Agent': 'Mozilla/5.0'})
    with urlopen(request, timeout=15) as page:
        return page.read().decode()


def trang_cong_khai(path):
    try:
        html = _download(path)
        data = re.search(r'<script\b[^>]*\bid="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
        if data:
            return json.loads(data[1])['props']['pageProps']
    except (OSError, ValueError, KeyError, TypeError) as ex:
        raise RuntimeError(f'FotMob trang công khai lỗi {path}: {ex}') from ex
    raise RuntimeError(f'FotMob trang công khai thiếu dữ liệu {path}')


def _save(path, data):
    with NamedTemporaryFile(mode='w', encoding='utf-8', dir=D, delete=False) as tmp:
        json.dump(data, tmp, ensure_ascii=False)
    os.replace(tmp.name, path)


def _get(api, public, path, max_age, valid, unpack=lambda d: d):
    try:
        with open(path, encoding='utf-8') as f:
            data = json.load(f)
            stat = os.fstat(f.fileno())
        if data.get('_fotmob'):
            if valid(data):
                if max_age is None or time.time()-stat.st_mtime<max_age:
                    return data
            elif os.stat(path).st_ino==stat.st_ino:
                os.unlink(path)
    except (OSError, ValueError, AttributeError, TypeError, KeyError):
        pass

    try:
        data = json.loads(_download(api))
        if not valid(data):
            raise ValueError('sai ID hoặc thiếu nội dung yêu cầu')
        trace = {'source': 'FotMob API', 'url': BASE + api, 'api': '200'}
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        try:
            data = unpack(trang_cong_khai(public))
            if not valid(data):
                raise ValueError('sai ID hoặc thiếu nội dung yêu cầu')
        except (RuntimeError, ValueError, KeyError, TypeError, AttributeError) as web_error:
            raise RuntimeError(f'FotMob API {api}: {error}; trang {public}: {web_error}') from web_error
        trace = {'source': 'FotMob trang công khai', 'url': BASE + public,
                 'api': str(getattr(error, 'code', error))}
    data['_fotmob'] = dict(trace, checked_utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
    _save(path, data)
    return data


def giai(lid, max_age=3*3600):
    return _get(f'/api/data/leagues?id={lid}',
                f'/leagues/{lid}/overview/{LEAGUE_PATHS.get(lid, "x")}', f'{D}/l_{lid}.json', max_age,
                lambda d: str(d['details']['id']) == str(lid) and 'allMatches' in d['fixtures'])


def doi(tid, max_age=6*3600):
    return _get(f'/api/data/teams?id={tid}', f'/teams/{tid}/overview/x', f'{D}/t_{tid}.json', max_age,
                lambda d: str(d['details']['id']) == str(tid) and 'fixtures' in d['fixtures']['allFixtures'],
                lambda d: d['fallback'][f'team-{tid}'])


def match_id(url):
    parsed = urlsplit(url or '')
    for value in (*parse_qs(parsed.query).get('matchId',[]), parsed.fragment,
                  parsed.path.rstrip('/').rsplit('/',1)[-1]):
        if value.isascii() and value.isdigit():
            return value
    return None


def _valid_match(d, mid, da_xong, expected=None):
    general, status = d['general'], (d.get('header') or {}).get('status',{})
    if (str(general['matchId'])!=str(mid) or not isinstance(d.get('content'),dict)
            or (da_xong and not status.get('finished'))):
        return False
    if expected is None:
        return True
    home,away,kick = expected
    return ((str(general['homeTeam']['id']),str(general['awayTeam']['id']))==(str(home),str(away))
            and utc(status['utcTime'])==utc(kick))


def tran(mid, da_xong=True, max_age=1800, *, expected=None):
    return _get(f'/api/data/matchDetails?matchId={mid}', f'/match/{mid}', duong_dan_tran(mid),
                None if da_xong else max_age, lambda d: _valid_match(d, mid, da_xong, expected))


def duong_dan_tran(mid):
    return f'{D}/m_{mid}.json'


def tran_cong_khai(mid, da_xong=True):
    data = trang_cong_khai(f'/match/{mid}')
    try:
        if _valid_match(data, mid, da_xong):
            return data
    except (KeyError, TypeError):
        pass
    raise RuntimeError(f'FotMob trang công khai sai ID hoặc trạng thái trận {mid}')


def luu_trang_web(mid, data, suffix=''):
    path = f'{D}/web_{mid}{suffix}.json'
    _save(path, data)
    return path


def tran_web_da_xong(mid, da_xong=True):
    return tran(mid, da_xong)


def ho_so_tran_web(mid):
    try:
        tran(mid)
    except RuntimeError:
        return None
    return duong_dan_tran(mid)
