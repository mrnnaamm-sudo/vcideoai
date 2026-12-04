"""Tải API FotMob, dự phòng bằng dữ liệu nhúng trên trang công khai cùng ID."""
import json
import os
import re
import time
from tempfile import NamedTemporaryFile
from urllib.request import Request, urlopen

D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'fm')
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
        if max_age is None or time.time() - os.path.getmtime(path) < max_age:
            with open(path, encoding='utf-8') as f:
                data = json.load(f)
            if data.get('_fotmob') and valid(data):
                return data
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


def _valid_match(d, mid, da_xong):
    return (str(d['general']['matchId']) == str(mid) and isinstance(d.get('content'), dict)
            and (not da_xong or d['header']['status'].get('finished')))


def tran(mid, da_xong=True, max_age=1800):
    return _get(f'/api/data/matchDetails?matchId={mid}', f'/match/{mid}', duong_dan_tran(mid),
                None if da_xong else max_age, lambda d: _valid_match(d, mid, da_xong))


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
