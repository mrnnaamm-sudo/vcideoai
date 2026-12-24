"""Định danh có thể so sánh giữa lịch, nguồn giá và các ô Sheet."""
import datetime as dt
import re
import unicodedata

# Hàng cuối vùng kèo (mục 17/32, nới 04/12: 150–2199; phong độ/trọng tài bắt đầu từ 2300 (J1) / 2800+).
HET_KEO = 2199

ALIASES = {
    'brighton hove albion':'brighton', 'brighton and hove albion':'brighton',
    'nottingham forest':'nottingham forest', 'nottm forest':'nottingham forest',
    'man city':'manchester city', 'man utd':'manchester united', 'man united':'manchester united',
    'jef united ichihara chiba':'jef united chiba', 'jef united':'jef united chiba',
    'tokyo verdy 1969':'tokyo verdy', 'kyoto sanga fc':'kyoto sanga', 'kyoto sanga':'kyoto sanga',
    'newcastle':'newcastle united', 'tottenham hotspur':'tottenham', 'spurs':'tottenham',
    # Pinnacle (Arcadia) ↔ FotMob – rà 6 giải 04/12/2026 khi Odds API 401
    'deportivo alaves':'alaves', 'deportivo la coruna':'deportivo a coruna', 'athletic bilbao':'athletic club',
    'bayern munich':'bayern munchen', 'fc bayern munchen':'bayern munchen', '1 koln':'koln', 'cologne':'koln', 'sc paderborn 07':'paderborn', 'sc paderborn':'paderborn', '1 union berlin':'union berlin', 'hamburg sv':'hamburger sv', 'mainz':'mainz 05', '1 fsv mainz 05':'mainz 05', 'sc freiburg':'freiburg', 'tsg hoffenheim':'hoffenheim', 'tsg 1899 hoffenheim':'hoffenheim', 'sv elversberg':'elversberg', 'deportivo':'deportivo a coruna', 'vfb stuttgart':'stuttgart',
    'lask linz':'lask', 'psv eindhoven':'psv', 'internazionale':'inter', 'inter milan':'inter', 'ac milan':'milan',
    # Serie A, Liga Portugal (Nam 22/12): Pinnacle, ESPN, Sports Mole ↔ FotMob
    'as roma':'roma', 'atalanta bc':'atalanta', 'ssc napoli':'napoli',
    'casa pia ac':'casa pia', 'academico de viseu':'academico viseu', 'viseu':'academico viseu',
    'nacional da madeira':'nacional', 'c d nacional':'nacional', 'cd nacional':'nacional', 'sporting lisbon':'sporting cp',
    'estrela':'estrela da amadora', 'estrela amadora':'estrela da amadora', 'estoril praia':'estoril',
    'guimaraes':'vitoria de guimaraes', 'vitoria guimaraes':'vitoria de guimaraes',
    # Eredivisie (Nam 24/12): Pinnacle, ESPN, Sports Mole ↔ FotMob
    'sc heerenveen':'heerenveen', 'cambuur leeuwarden':'cambuur', 'sc cambuur':'cambuur', 'ajax amsterdam':'ajax',
    'feyenoord rotterdam':'feyenoord', 'az':'az alkmaar', 'nec':'nec nijmegen', 'zwolle':'pec zwolle', 'den haag':'ado den haag',
    'sbv excelsior':'excelsior', 'excelsior rotterdam':'excelsior',
    'union st gilloise':'union saint gilloise', 'royale union saint gilloise':'union saint gilloise',
    'nk celje':'celje', 'olympiakos':'olympiacos', 'olympiacos piraeus':'olympiacos',
}
# Chữ không tách dấu bằng NFD (ø, ł, ß…) → chữ Latin cơ bản
CHU_DAC_BIET = str.maketrans({'ø':'o','ł':'l','đ':'d','ð':'d','ß':'ss','æ':'ae','œ':'oe','ı':'i','þ':'th'})
MARKETS = {
    'hc':('chấp bàn','chấp ft','chấp bàn ft'), 'tot':('tài/xỉu bàn','tài xỉu bàn','tài/xỉu ft','tài/xỉu bàn ft'),
    'cor':('góc ft','tài/xỉu góc ft','tài xỉu góc ft','tài/xỉu góc'),
    'h1':('góc h1','tài/xỉu góc h1','tài xỉu góc h1'), 'card':('thẻ','thẻ ft','tài/xỉu thẻ'),
    'chc':('chấp góc','chấp góc ft'),
    # mục 39 (Nam 21/12): kèo mở rộng
    'btts':('btts','btts ft','hai đội ghi bàn'), 'tgn':('góc đội nhà ft','góc đội nhà'), 'tgk':('góc đội khách ft','góc đội khách'),
    'hc_h1':('chấp bàn h1','chấp h1'), 'tot_h1':('tài/xỉu bàn h1','tài xỉu bàn h1','tài/xỉu h1'),
}


def doi_key(name):
    normalized = ''.join(c for c in unicodedata.normalize('NFD',str(name).casefold())
                         if unicodedata.category(c)!='Mn').translate(CHU_DAC_BIET)
    label = ' '.join(w for w in re.findall(r'[^\W_]+',normalized) if w not in ('fc','afc','cf','cfp'))
    return ALIASES.get(label,label)


def nhan_tran(label):
    if not isinstance(label,str):
        return ()
    pair = re.sub(r' \((?:Nhà|Khách)\)','',label).split(' – ')
    return tuple(map(doi_key,pair)) if len(pair)==2 else ()


def thi_truong(label):
    text = str(label).lower().split(' (',1)[0].strip()
    return next((mk for mk,names in MARKETS.items() if text in names or text==mk),None)


def utc(stamp):
    t = dt.datetime.fromisoformat(stamp.replace('Z','+00:00'))
    if t.tzinfo is None:
        raise ValueError(f'Giờ trận thiếu múi giờ: {stamp}')
    return t.astimezone(dt.timezone.utc)


def cung_tran(home,away,kick,other_home,other_away,other_kick):
    # Cùng cặp đội, giờ đá lệch ≤ 3 giờ (nhà cái đôi khi ghi giờ khác FotMob 30–60 phút; một cặp đội không đá hai trận trong 3 giờ)
    if (doi_key(home),doi_key(away))!=(doi_key(other_home),doi_key(other_away)):
        return False
    a,b=utc(kick),utc(other_kick)
    try:
        return abs((a-b).total_seconds())<=3*3600
    except TypeError:
        return a==b


def khoa_keo(ngay,match_id,market,home_id,away_id):
    return str(ngay),str(match_id),market,str(home_id),str(away_id)


def dong_keo(cells,col,serial,label,markets,bounds,used,*,known=None):
    """Dùng thị trường trên Sheet để giữ đúng dòng, chỉ cấp mới sau khi so cả tab."""
    pair=nhan_tran(label)
    occupied={}
    unresolved=[]
    for r in range(150,HET_KEO+1):
        day,name,market=(cells.get(f'{col[k]}{r}') for k in ('ngay','tran','thi_truong'))
        if str(day)!=str(serial) or nhan_tran(name)!=pair:
            continue
        mk=thi_truong(market)
        if mk is None:
            if market or any(a<=r<=b for a,b in bounds):
                unresolved.append(r)
            continue
        if mk in occupied:
            raise ValueError(f'{label}: trùng thị trường {mk} tại dòng {occupied[mk]} và {r}')
        occupied[mk]=r
    if unresolved:
        raise ValueError(f'{label}: chưa xác định thị trường tại dòng {unresolved}')
    present={k:occupied[k] for k in markets if k in occupied}
    if present:
        if set(present)!=set(markets) or len(markets)>1 and sorted(present.values())!=list(
                range(min(present.values()),min(present.values())+len(markets))):
            raise ValueError(f'{label}: khối cũ thiếu hoặc lệch dòng {present}')
        if known and any(r!=known.get(k,r) for k,r in present.items()):
            raise ValueError(f'{label}: hồ sơ và Sheet lệch dòng {present}')
        return present
    if known and set(known)&set(markets):
        raise ValueError(f'{label}: hồ sơ có dòng nhưng Sheet không có dòng khớp')
    from khuon.ke_hoach import addr, coord
    first=coord(col['ngay']+'1')[0]
    last=coord(col['loi_da']+'1')[0]
    for a,b in bounds:
        for start in range(a,b-len(markets)+2):
            rows=range(start,start+len(markets))
            if all(r not in used and all(cells.get(addr(c,r)) in ('',) for c in range(first,last+1))
                   for r in rows):
                used.update(rows)
                return dict(zip(markets,rows))
    raise ValueError(f'{label}: hết dòng trống đã đọc trong vùng {bounds}')
