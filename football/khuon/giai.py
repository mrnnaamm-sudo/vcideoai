"""CẤU HÌNH GIẢI – nơi DUY NHẤT phải sửa khi thêm giải mới (mục 0g: tab mới chỉ thêm phần nạp dữ liệu).
Mỗi giải: id FotMob, tab sheet (sheetId), mã Odds API (giá Pinnacle chấp/tài xỉu), tên giải dùng cho mục 1 (registry.MAU_GIAI),
Elo: 'clubelo' (bảng elo/elo_all.json) hoặc 'bxh' (1500 + 110 × hiệu số/trận, mục 25), thị trường (J1, Eredivisie bỏ thẻ – mục 29g; xem BO_THE)."""
from khuon.ke_hoach import addr, coord
from khuon.dinh_danh import HET_KEO

GIAI={
 'PL':dict(ten='Ngoại hạng Anh',fotmob=47,sheet=200,tab='Ngoại hạng Anh',odds='soccer_epl',mau='English Premier League',elo='clubelo',
           tt=('hc','tot','cor','h1','card','chc','btts','tgn','tgk','hc_h1','tot_h1'),tra_ve=5),
 'LL':dict(ten='La Liga',fotmob=87,sheet=201,tab='La Liga',odds='soccer_spain_la_liga',mau='Spanish LALIGA',elo='clubelo',
           tt=('hc','tot','cor','h1','card','chc','btts','tgn','tgk','hc_h1','tot_h1'),tra_ve=5),
 'BL':dict(ten='Bundesliga',fotmob=54,sheet=202,tab='Bundesliga',odds='soccer_germany_bundesliga',mau='German Bundesliga',elo='clubelo',
           tt=('hc','tot','cor','h1','card','chc','btts','tgn','tgk','hc_h1','tot_h1'),tra_ve=5),
 'SA':dict(ten='Serie A',fotmob=55,sheet=208,tab='Serie A',odds='soccer_italy_serie_a',mau='Italian Serie A',elo='clubelo',
           tt=('hc','tot','cor','h1','card','chc','btts','tgn','tgk','hc_h1','tot_h1'),tra_ve=5),
 'PT':dict(ten='Liga Portugal',fotmob=61,sheet=209,tab='Liga Portugal',odds='soccer_portugal_primeira_liga',mau='Portuguese Primeira Liga',elo='clubelo',
           tt=('hc','tot','cor','h1','card','chc','btts','tgn','tgk','hc_h1','tot_h1'),tra_ve=5),
 'NL':dict(ten='Eredivisie',fotmob=57,sheet=210,tab='Eredivisie',odds='soccer_netherlands_eredivisie',mau='Dutch Eredivisie',elo='clubelo',
           tt=('hc','tot','cor','h1','chc','btts','tgn','tgk','hc_h1','tot_h1'),tra_ve=5),
 'J1':dict(ten='J1 League',fotmob=223,sheet=207,tab='J1 League',odds='soccer_japan_j_league',mau='J1 League',elo='bxh',
           tt=('hc','tot','cor','h1','chc','btts','tgn','tgk','hc_h1','tot_h1'),tra_ve=5),
 'CL':dict(ten='Champions League',fotmob=42,sheet=100,tab='Champions League',odds='soccer_uefa_champs_league',mau='UEFA Champions League',elo='clubelo',
           tt=('hc','tot','cor','h1','card','chc','btts','tgn','tgk','hc_h1','tot_h1'),tra_ve=5),
 'EL':dict(ten='Europa League',fotmob=73,sheet=203,tab='Europa League',odds='soccer_uefa_europa_league',mau='UEFA Europa League',elo='clubelo',
           tt=('hc','tot','cor','h1','card','chc','btts','tgn','tgk','hc_h1','tot_h1'),tra_ve=5),
}
BO_THE = tuple(ma for ma, cf in GIAI.items() if 'card' not in cf['tt'])   # mục 29(g): giải không có kèo thẻ
# Vị trí các trường logic trong nguồn dữ liệu và công thức dùng chung.
COT = dict(ngay='AQ', tran='AR', gio='BC', phan_tich='AS', gia='AT', mau_keo='AU', can_cu='AV', nguon='AX', tier='AW',
           ket_luan='AY', thuc_te='AZ', ket_qua='BA', danh_sach='BB', thi_truong='BE',
           het_danh_sach='BJ', xi='BK', loi_da='BL', doi_tier='BM', truoc_chot='BN', kq_truoc='BO', khoi='BP', nhom='BQ',
           het_trong_tai='BZ', het_phong_do='CO')
CL_COT = {k:addr(coord(c+'1')[0]-3,1)[:-1] for k,c in COT.items()}
CHOT_TEXT = 'Chốt giá và đội hình 20 phút trước giờ đá'
# Mục 1 (Nam 15/12): mẫu phong độ 15 trận VĐQG + cúp châu lục cho trận từ 17/12/2026 (giờ VN); trận trước đó giữ 10.
import datetime as _dt
MAU_TRAN = 15
MAU_TRAN_CU = 10
MAU_TU_NGAY = _dt.date(2026, 12, 17)
MAU_TOI_THIEU = 8   # mục 8/15: dưới 8 trận đủ số liệu → C (không đổi)


def mau_tran(ngay=None):
    """Số trận mẫu mục 1 theo ngày đá (giờ VN): date/datetime, 'dd/mm/YYYY', 'YYYY-MM-DD…' hoặc số ngày Sheet."""
    if ngay is None or ngay == '':
        return MAU_TRAN
    d = ngay
    if isinstance(d, _dt.datetime):
        d = d.date()
    elif isinstance(d, (int, float)):
        d = _dt.date(1899, 12, 30) + _dt.timedelta(days=int(d))
    elif isinstance(d, str):
        t = d.strip()
        try:
            d = (_dt.datetime.strptime(t[:10], '%d/%m/%Y') if '/' in t[:10] else _dt.datetime.fromisoformat(t[:10])).date()
        except ValueError:
            return MAU_TRAN
    return MAU_TRAN if d >= MAU_TU_NGAY else MAU_TRAN_CU


def mau_tran_kick(kick):
    """Như mau_tran, từ giờ đá ISO UTC ('...Z') đổi sang ngày giờ VN."""
    if not kick:
        return MAU_TRAN
    if isinstance(kick, _dt.datetime):
        t = kick
    else:
        try:
            t = _dt.datetime.fromisoformat(str(kick).replace('Z', '+00:00'))
        except ValueError:
            return mau_tran(str(kick))
    if t.tzinfo is not None:
        t = t.astimezone(_dt.timezone(_dt.timedelta(hours=7)))
    return mau_tran(t)


NGUON_TEXT = ('Mẫu 15 trận VĐQG + cúp châu lục • Giá bàn lấy sát giờ, giá góc/thẻ người dùng gửi • '
              'Chốt 20 phút trước giờ đá')   # mục 32: không ghi tên nguồn
NHAN_TRONG_TAI=('CHỜ CÔNG BỐ','MẪU MỎNG','TRUNG BÌNH','CHẶT TAY','NHẸ TAY')
TRONG_TAI_TEXT = ' • Trọng tài: mẫu 12 tháng'
for ma, cf in GIAI.items():
    cf['cot'] = CL_COT if ma=='CL' else COT
    # Nới 04/12 (Nam): thêm 600–2199 cho kèo chính, 400–599 cho chấp góc – mọi tab (tab đầy dòng thì cổng chặn)
    cf['vung_chinh'] = ((150,399),(600,HET_KEO)) if ma=='J1' else ((150,199),(250,399),(600,HET_KEO))
    cf['vung_chc'] = ((200,249),(400,599))
    cf['vung_rung'] = (2200,2299) if ma=='J1' else (2200,2699)   # mục 45(j): kèo rung giờ nghỉ, dòng riêng ngoài vùng kèo
    cf['hien_thi'] = dict(chon_ngay='B1', keo='A5', phong_do='J5' if ma=='CL' else 'L5', nguon='L3',
                         chot='I3' if ma!='CL' else 'L3', ten_mau='L1' if ma=='J1' else 'J2')
    cf['dong_phong_do'] = (2600,3099) if ma=='J1' else None
    # Khung hiển thị chung (khuon/hien_thi.py, A1 mục 17/3/4): ngày ≥ mốc dùng một khung chuẩn đọc theo B1;
    # phong độ và trọng tài chỉ ghi trong các dải cố định dưới đây (cổng chặn kiểm C3.2/C4.2; khoi_bo_sung chỉ cấp dòng trong dải).
    cf['hien_thi_moc'], cf['vung_phong_do'], cf['vung_trong_tai'] = {
        'PL':(46361,((2800,3199),(3500,4999)),((3200,3400),)),
        'LL':(46361,((2800,3199),(3500,4999)),((3200,3400),)),
        'BL':(46361,((2800,3199),(3500,4999)),((3200,3400),)),
        # Tab mở 23/12/2026 (Nam 22/12): dựng từ khuôn Bundesliga, không có ngày cũ
        'SA':(46379,((2800,3199),(3500,4999)),((3200,3400),)),
        'PT':(46379,((2800,3199),(3500,4999)),((3200,3400),)),
        # Tab mở 24/12/2026 (Nam 24/12): dựng từ khuôn Bundesliga, bỏ thẻ theo mục 29(g)
        'NL':(46380,((2800,3199),(3500,4999)),((3200,3400),)),
        'EL':(46354,((3700,4099),(4400,4999)),((4100,4300),)),
        'CL':(46353,((3000,3399),(3700,4999)),((3400,3600),)),
        # J1 giữ khung J1 riêng (ISNUMBER($B$1)); L5 đọc các dải dưới đây (mở rộng 04/12 vì dải cũ sắp đầy).
        'J1':(None,((2300,2519),(2600,3099),(3400,4999)),((2520,2560),(3100,3300)))}[ma]

# FotMob top flights. Các ID ngoài danh mục chỉ được lấy qua primaryLeague đã xác minh.
VDQG = {
    47:'English Premier League',87:'Spanish LALIGA',54:'German Bundesliga',
    55:'Italian Serie A',61:'Portuguese Primeira Liga',53:'French Ligue 1',57:'Dutch Eredivisie',223:'J1 League',
    262:'Azerbaijan Premier League',71:'Turkish Süper Lig',118:'Armenian Premier League',
}
CUP_CHAU_LUC=('UEFA Champions League','UEFA Europa League','ACL','ACL Elite','ACL Two')


def ten_mau(tour, vdqg=None, *, chau_a=None):
    """Tên mẫu mục 1, theo định danh giải quốc nội và loại cúp châu lục."""
    lid=tour.get('leagueId')
    nm=tour.get('name') or ''
    if str(lid).isdigit():
        lid=int(lid)
    if lid in (VDQG if vdqg is None else vdqg):
        return (VDQG if vdqg is None else vdqg)[lid]
    if any(word in nm.lower() for word in ('conference','youth','women','friendly')):
        return None
    if chau_a is not True and (lid==42 or nm.startswith(('Champions League','UEFA Champions League'))):
        return CUP_CHAU_LUC[0]
    if chau_a is not True and (lid==73 or nm.startswith(('Europa League','UEFA Europa League'))):
        return CUP_CHAU_LUC[1]
    if chau_a is not False and nm.startswith('AFC Champions League Two'):
        return 'ACL Two'
    if chau_a is not False and nm.startswith('AFC Champions League'):
        return 'ACL Elite'
    return None


def mau_hop_le(name):
    return name in (*VDQG.values(),*CUP_CHAU_LUC) or name.startswith('VĐQG FotMob: ')
