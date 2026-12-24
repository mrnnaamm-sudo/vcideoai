"""Chuỗi nguồn và điều kiện dữ liệu theo thị trường/giai đoạn, dùng cho mọi tab kèo."""
from datetime import datetime, timezone

from khuon.dinh_danh import utc

FM = 'FotMob trang công khai'
ESPN = 'ESPN'
ARC = 'Pinnacle Arcadia guest'
SNAP = 'Bản tin đã đối chiếu'
USER = 'Giá người dùng'
PIN = 'Bản giá Pinnacle đã đối chiếu'
ANTI = 'Gói Antigravity (nhiều nguồn)'
JLEAGUE = 'J.League chính thức (J1)'
TRANSFER = 'Transfermarkt (J1 JAP1)'
SPORTSMOLE = 'Sports Mole'
PITCHLAB = 'PitchLabStats'
OK, MISSING, PENDING = 'Đủ nguồn', 'Thiếu nguồn', 'Chưa công bố'
LABEL = {
    'form':'1–3 phong độ/kết quả', 'ref':'4 trọng tài', 'ref_cards':'4 hồ sơ thẻ trọng tài',
    'price':'6 giá', 'squad':'7 lực lượng/chấn thương/treo giò', 'corners':'15 góc FT',
    'corners_h1':'15 góc H1', 'xg':'22 xG', 'table':'23 BXH/mục tiêu',
    'rest':'23 lịch/nghỉ/xoay tua', 'pred':'27 XI dự kiến',
    'xi':'27 XI chính thức', 'cards':'29 thẻ', 'h2h':'31 H2H',
    'score':'kết quả FT', 'score_corners':'kết quả góc FT',
    'score_h1':'kết quả góc H1', 'score_cards':'kết quả thẻ',
}
# Bản tin và giá người dùng là dữ liệu đầu vào có thời điểm. Các nguồn web ở đây
# phải có đối chiếu trong results/nguon_kiem_cloud.json.
SOURCES = {
    'form':(FM, ESPN), 'ref':(FM, JLEAGUE), 'ref_cards':(FM, PITCHLAB),
    'price':(PIN, ARC), 'squad':(FM, SNAP, JLEAGUE, TRANSFER), 'corners':(FM, ESPN),
    'corners_h1':(FM, ESPN), 'xg':(FM,), 'table':(FM, ESPN, SPORTSMOLE), 'rest':(FM, ESPN),
    'pred':(FM, SNAP, JLEAGUE, SPORTSMOLE), 'xi':(FM, ESPN, JLEAGUE, ANTI), 'cards':(FM, ESPN), 'h2h':(FM, ESPN),
    'score':(FM, ESPN), 'score_corners':(FM, ESPN), 'score_h1':(FM, ESPN),
    'score_cards':(FM, ESPN),
}
SOURCE_LEAGUES = {
    JLEAGUE: {'J1'}, TRANSFER: {'J1'}, SPORTSMOLE: {'PL','LL','BL','J1','SA','PT','NL'},
    PITCHLAB: {'J1'},
}

# H2H (mục 31) chỉ là tiêu chí phụ đang quan sát (Nam 04/12, nhấn lại 08/12): vẫn lưu dấu vết nguồn
# nhưng KHÔNG thuộc mục bắt buộc của 0(l) → thiếu H2H không hạ tier, không bỏ Ưu tiên/TOP.
_COMMON = ('form','price','squad','table','rest','pred')
_MARKET_DATA = {
    'hc':('xg',), 'tot':('xg',), 'cor':('corners',),
    'h1':('corners_h1',), 'chc':('corners',), 'card':('ref','ref_cards','cards'),
    # mục 39 (Nam 21/12): kèo mở rộng
    'btts':('xg',), 'hc_h1':('xg',), 'tot_h1':('xg',), 'tgn':('corners',), 'tgk':('corners',),
}
_SETTLE = {
    'hc':'score','tot':'score','cor':'score_corners','h1':'score_h1',
    'chc':'score_corners','card':'score_cards',
    'btts':'score','hc_h1':'score','tot_h1':'score','tgn':'score_corners','tgk':'score_corners',
}
REQUIRED = {
    mk:{
        'phan_tich':dict.fromkeys((*_COMMON,*fields,'xi'),False) | {'xi':True}
            | ({'ref':True,'ref_cards':True} if mk=='card' else {}),
        'chot':dict.fromkeys((*(k for k in _COMMON if k!='pred'),*fields,'xi'),False)
            | ({'ref':True,'ref_cards':True} if mk=='card' else {}),
        'cham':{_SETTLE[mk]:True},
    } for mk,fields in _MARKET_DATA.items()
}


def now():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')


def truoc_gio(kick):
    return utc(kick)>datetime.now(timezone.utc)


# Nguồn thêm vào chuỗi của một giải từ một thời điểm (UTC): dấu vết kiểm TRƯỚC mốc này được chấm theo chuỗi
# đang hiệu lực lúc kiểm, để hồ sơ đã ghi không bị coi là thiếu bước (PR 35: Sports Mole cho J1).
SOURCE_SINCE = {(SPORTSMOLE,'J1'): '2026-12-05T04:16:00+00:00'}


# Nam 08/12 (mục 6): người dùng đã gửi giá kèo nào thì CHỈ dùng giá đó, kể cả chấp/tài xỉu bàn.
# Dấu vết kiểm trước mốc này giữ chuỗi cũ (Pinnacle → Arcadia) để hồ sơ đã ghi không bị coi là sai bước.
MOC_GIA_NGUOI_DUNG = '2026-12-08T00:00:00+00:00'
# Nam 11/12 (mục 6, 33): Anti tìm giá nhiều nguồn cho cả 6 kèo; Nam chỉ gửi giá khi Anti không tìm được.
MOC_GIA_ANTI = '2026-12-11T00:00:00+00:00'
MOC_XI_ANTI = '2026-12-19T03:40:00+00:00'   # 19/12: XI chính thức gói Anti vào chuỗi 'xi' (hồ sơ trước mốc giữ chuỗi cũ)


def _tu(luc, moc):
    try:
        return not luc or utc(luc)>=utc(moc)
    except (TypeError, ValueError, AttributeError):
        return True


MO_RONG = ('btts','tgn','tgk','hc_h1','tot_h1')   # mục 39: giá người dùng → Pinnacle Arcadia (máy) → Anti


def chain(field,market=None,*,league=None,luc=None):
    anti=(ANTI,) if _tu(luc,MOC_GIA_ANTI) else ()
    if field=='price' and market in MO_RONG:
        return (USER,ARC,ANTI)
    if field=='price' and market not in ('hc','tot'):
        return (USER,*anti)
    if field=='price':
        try:
            cu=bool(luc) and utc(luc)<utc(MOC_GIA_NGUOI_DUNG)
        except (TypeError, ValueError, AttributeError):
            cu=False
        return SOURCES['price'] if cu else (USER,*SOURCES['price'],*anti)
    sources=SOURCES[field]
    if field=='xi' and not _tu(luc,MOC_XI_ANTI):
        sources=tuple(x for x in sources if x!=ANTI)
    if not league:
        return sources
    def co(name):
        if name in SOURCE_LEAGUES and league not in SOURCE_LEAGUES[name]:
            return False
        since=SOURCE_SINCE.get((name,league))
        if since and luc:
            try:
                return utc(luc)>=utc(since)
            except (TypeError, ValueError, AttributeError):
                return True
        return True
    return tuple(name for name in sources if co(name))


def report(tried, *, source=None, pending=False, league=None):
    trace=dict(trang_thai=OK if source else PENDING if pending else MISSING,
               nguon=source, kiem_luc_utc=now(), da_thu=list(tried))
    if league:
        trace['giai']=league
    return trace


def resolve(field, readers, *, market=None, pending=False, league=None):
    """Mỗi adapter trả dữ liệu đã kiểm hoặc None. Chỉ báo thiếu khi hết chuỗi."""
    tried=[]
    for name in chain(field,market,league=league):
        tried.append(name)
        reader=readers.get(name)
        if reader is None:
            continue
        try:
            value=reader()
        except (OSError, RuntimeError, KeyError, ValueError, TypeError, IndexError, StopIteration, ImportError):
            continue
        if value is not None:
            return value,report(tried,source=name,league=league)
    return None,report(tried,pending=pending,league=league)


def text(trace):
    """Chữ ghi Sheet (mục 32): chỉ trạng thái; danh sách nguồn đã thử nằm trong hồ sơ nguon_muc."""
    return trace['trang_thai']


def text_day_du(trace):
    return f"{trace['trang_thai']} (đã thử: {', '.join(trace['da_thu'])})"


def blockers(market, phase, data):
    return {k:v for k,allow in REQUIRED[market][phase].items()
            if (v:=data.get(k,{})).get('trang_thai')!=OK
            and not (allow and v.get('trang_thai')==PENDING)}


def reason(market,phase,data):
    absent=blockers(market,phase,data)
    if not absent:
        return None
    return 'Mục 0(l) • '+ '; '.join(f'{LABEL[k]} {text(v or report(chain(k,market)))}'
                                    for k,v in absent.items())


def apply(bet):
    data=bet.get('nguon_muc')
    if data is None:
        return
    phase='chot' if bet.get('chot') else 'phan_tich'
    bet['tier_truoc_nguon']=bet['t']
    why=reason(bet['mk'],phase,data)
    if why:
        bet.update(t='C',no_pri=why,card_pri=False)
    if bet['mk']=='card' and data['ref']['trang_thai']==PENDING:
        bet.update(t='C',card_pri=False)
        bet['notes'].append('Mục 4 • '+text(data['ref']))
    if data['xi']['trang_thai']==PENDING:
        bet['notes'].append('Mục 27 XI chính thức • '+text(data['xi']))


def validate(market, phase, data):
    required=REQUIRED[market][phase]
    if not isinstance(data,dict) or not set(required)<=data.keys():
        return ['mục 0(l) thiếu hồ sơ chuỗi nguồn bắt buộc']
    errors=[]
    for field,v in data.items():
        allowed=chain(field,market,league=v.get('giai'),luc=v.get('kiem_luc_utc'))
        tried=v.get('da_thu')
        state=v.get('trang_thai')
        selected=v.get('nguon')
        if (not tried or tried!=list(allowed[:len(tried)]) or not v.get('kiem_luc_utc')
                or state not in (OK,MISSING,PENDING)
                or (state==OK and selected!=tried[-1])
                or (state!=OK and (selected or tried!=list(allowed)))
                or (state==PENDING and field not in ('xi','ref','ref_cards',*_SETTLE.values()))):
            errors.append(f'mục 0(l) dấu vết không hợp lệ cho {LABEL[field]}')
            continue
        try:
            utc(v['kiem_luc_utc'])
        except (TypeError, ValueError, AttributeError):
            errors.append(f'mục 0(l) thiếu giờ UTC cho {LABEL[field]}')
    return errors


def loi_keo(row, displayed):
    data=row.get('nguon_muc')
    if data is None:
        return []
    market=row['mk']
    phase='chot' if row.get('chot') else 'phan_tich'
    errors=validate(market,phase,data)
    if errors:
        return errors
    why=reason(market,phase,data)
    # Ghi đủ lý do: mọi mục thiếu nguồn hiện hành phải có trong ô; ô ghi THÊM mục thiếu nguồn theo A1 cũ lúc chốt
    # (vd mục 31 H2H trước 08/12) không làm thiếu lý do (11/12, lượt chấm hồ sơ chốt trước khi A1 đổi).
    thieu=[] if not why else [m for m in why.removeprefix('Mục 0(l) • ').split('; ')
                               if m not in displayed or 'Mục 0(l)' not in displayed]
    if why and (row['t']!='C' or row.get('pri') or row.get('top') or thieu):
        errors.append('mục 0(l) thiếu nguồn bắt buộc: phải tier C, bỏ Ưu tiên/TOP và ghi đủ lý do')
    if market=='card' and data['ref']['trang_thai']==PENDING and row['t']!='C':
        errors.append('mục 4 trọng tài chưa công bố: kèo thẻ tối đa C')
    if phase=='chot' and data['xi']['trang_thai']!=OK:
        errors.append('mục 27(f) chốt cần XI chính thức của hai đội')
    return errors
