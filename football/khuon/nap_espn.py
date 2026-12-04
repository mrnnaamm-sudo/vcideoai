"""Dự phòng riêng góc và thẻ của trận cũ khi FotMob thiếu trường."""
from functools import lru_cache

from khuon import espn

GIAI_ESPN = {
    'J1 League': 'jpn.1', 'English Premier League': 'eng.1',
    'Spanish LALIGA': 'esp.1', 'German Bundesliga': 'ger.1',
    'UEFA Champions League': 'uefa.champions', 'UEFA Europa League': 'uefa.europa',
    'ACL Elite': 'afc.champions', 'ACL Two': 'afc.championstwo',
}


@lru_cache(maxsize=256)
def theo_ngay(slug, ngay):
    return espn.lich_ngay(slug, ngay, max_age=None)


def goc_the(fm, giai, thieu):
    from khuon.nap import vn, norm

    if not thieu or giai not in GIAI_ESPN:
        return {}, None
    g = fm['general']
    kick = fm['header']['status']['utcTime']
    def key(name):
        name = ''.join(c for c in norm(name) if c.isalnum())
        return {'tokyoverdy1969': 'tokyoverdy', 'jefunitedichiharachiba': 'jefunitedchiba',
                'sanfreccehiroshimafc': 'sanfreccehiroshima'}.get(name, name)

    names = tuple(key(g[s]['name']) for s in ('homeTeam', 'awayTeam'))
    slug = GIAI_ESPN[giai]
    try:
        events = theo_ngay(slug, vn(kick).strftime('%Y%m%d'))
        for e in events:
            if e['date'][:16] != kick[:16]:
                continue
            comp = e['competitions'][0]
            if not comp.get('status', {}).get('type', {}).get('completed'):
                continue
            teams = {t['homeAway']: key(t['team']['displayName']) for t in comp['competitors']}
            if (teams.get('home'), teams.get('away')) != names:
                continue
            t = espn.thong_ke(espn.tran(slug, e['id']))
            fields = {'cf_ca': t['goc_ft'], 'h1': t['goc_h1'],
                      'yellow_cards': t['vang'], 'red_cards': t['do']}
            return {k: fields[k] for k in thieu}, f'ESPN trận {e["id"]}'
    except (RuntimeError, KeyError, TypeError, ValueError, StopIteration) as exc:
        return {}, f'ESPN lỗi: {exc}'
    return {}, 'ESPN chưa có trận trùng giờ và hai đội'
