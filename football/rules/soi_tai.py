"""SỔ KÈO TÀI BỊ CÂM (Nam 27–28/12/2026: "test trên 50 kèo", "50 kèo của vấn đề gặp phải, kiểu phân tích Tài xong vào trận câm rồi Xỉu") – ĐANG THỬ.

CHỈ ghi sổ sau trận: KHÔNG in gì ở tin phân tích hay tin chốt, KHÔNG đổi tier, R đề xuất, Ưu tiên, Sheet hay A1.
  • Kèo câm: bộ máy chọn Tài bàn cả trận, chấm ra thua hoặc thua nửa. Mọi tab, mọi tier, có giá, trận từ 28/12/2026 giờ VN.
    ket_qua.py in số đếm sau mỗi lượt chấm. Đủ 50 kèo câm thì báo Nam NGAY, không chờ mốc chung 31/01/2027.
  • Lúc báo phải tính lãi lỗ trên MỌI kèo Tài cùng thời gian, cả kèo Tài thắng: chỉ nhìn kèo đã câm thì cửa Xỉu lúc nào cũng thắng.
  • Cách đang thử (soi): mô hình thứ hai đọc cùng trận trước giờ đá, nghi kèo Tài khi p ≤ f.
    f = xác suất nổ từ 3 bàn đọc từ mốc và giá hai cửa lúc chốt. p = cùng xác suất đó theo hồi quy logistic trên f và 13 số đo
    sút, trúng đích, góc, bàn, bàn hiệp 1 (điểm công thủ cộng dồn từng trận; trung bình 15 và 5 trận gần nhất), chỉ dùng trận trước ngày đá.
    Trên trận cũ cách này nghi 68% kèo câm nhưng cũng nghi 64% kèo thắng (BAI_HOC_THEO_DOI mục 20), nên chưa đưa vào tin.
  • Soi được PL, LL, BL, SA, PT, NL (football-data.co.uk). CL, EL, J1 không có số liệu, chỉ đếm.
  • Hệ số khóa ở results/soi_tai_he_so.json, không chỉnh trong thời gian thử.
CLI: python3 -B rules/soi_tai.py [--den YYYY-MM-DD] [--lich-su <thư mục csv>]   (bảng đầy đủ, cần mạng nếu không có --lich-su)
"""
import collections
import csv
import datetime as dt
import json
import math
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import model                                                            # noqa: E402
from rules import phong_do_thu as PDT                                   # noqa: E402

NGAY = dt.date(2026, 12, 28)
EV_MANH, DU_KEO = 0.05, 50
N_MIN, N_MAU, N_GAN = 8, 15, 5
HE_SO = ROOT / 'results' / 'soi_tai_he_so.json'
COT = {'shot': ('HS', 'AS'), 'sot': ('HST', 'AST'), 'cor': ('HC', 'AC'), 'goal': ('FTHG', 'FTAG'), 'h1': ('HTHG', 'HTAG')}
BIEN = ('lf', 'g_shot', 'g_sot', 'g_cor', 'g_goal', 'g_h1', 'd_shot', 'd_sot', 'ov', 'r5', 'rg', 'rsot', 'rco', 'h00')
# id đội FotMob → tên ở football-data.co.uk (mùa 2026/27)
DOI = {
    'PL': {8456: 'Man City', 8455: 'Chelsea', 9825: 'Arsenal', 8678: 'Bournemouth', 10204: 'Brighton', 8668: 'Everton', 8472: 'Sunderland',
           10203: "Nott'm Forest", 8669: 'Coventry', 10252: 'Aston Villa', 9826: 'Crystal Palace', 9879: 'Fulham', 9937: 'Brentford',
           9902: 'Ipswich', 10261: 'Newcastle', 8650: 'Liverpool', 8463: 'Leeds', 8586: 'Tottenham', 10260: 'Man United', 8667: 'Hull'},
    'BL': {9788: "M'gladbach", 9810: 'Ein Frankfurt', 9905: 'Mainz', 8358: 'Freiburg', 8226: 'Hoffenheim', 9823: 'Bayern Munich',
           9790: 'Hamburg', 10189: 'Schalke 04', 9789: 'Dortmund', 8406: 'Augsburg', 8722: 'FC Koln', 178475: 'RB Leipzig',
           8460: 'Paderborn', 8232: 'Elversberg', 10269: 'Stuttgart', 8149: 'Union Berlin', 8178: 'Leverkusen', 8697: 'Werder Bremen'},
    'LL': {8634: 'Barcelona', 8633: 'Real Madrid', 9906: 'Ath Madrid', 8603: 'Betis', 8302: 'Sevilla', 8315: 'Ath Bilbao', 10205: 'Villarreal',
           8560: 'Sociedad', 9866: 'Alaves', 8558: 'Espanol', 8370: 'Vallecano', 8696: 'Santander', 9783: 'La Coruna', 8371: 'Osasuna',
           10267: 'Valencia', 8305: 'Getafe', 9910: 'Celta', 8581: 'Levante', 10268: 'Elche', 9864: 'Malaga'},
    'SA': {8543: 'Lazio', 8636: 'Inter', 8564: 'Milan', 8686: 'Roma', 10171: 'Como', 9885: 'Juventus', 9891: 'Frosinone', 9857: 'Bologna',
           8524: 'Atalanta', 9875: 'Napoli', 9804: 'Torino', 6504: 'Monza', 8529: 'Cagliari', 10233: 'Genoa', 7943: 'Sassuolo',
           9888: 'Lecce', 8535: 'Fiorentina', 8600: 'Udinese', 7881: 'Venezia', 10167: 'Parma'},
    'PT': {9773: 'Porto', 9772: 'Benfica', 9768: 'Sp Lisbon', 1567: 'Santa Clara', 9764: 'Gil Vicente', 10264: 'Sp Braga', 158085: 'Arouca',
           1786: 'Academico Viseu', 9780: 'Alverca', 1634: 'Famalicao', 10214: 'Nacional', 8348: 'Moreirense', 7844: 'Guimaraes',
           1074320: 'Estrela', 7841: 'Rio Ave', 212821: 'Casa Pia', 10212: 'Maritimo', 7842: 'Estoril'},
    'NL': {8640: 'PSV Eindhoven', 8593: 'Ajax', 10228: 'Heerenveen', 8611: 'Twente', 10229: 'AZ Alkmaar', 10235: 'Feyenoord',
           6422: 'For Sittard', 8464: 'Nijmegen', 8674: 'Groningen', 6433: 'Go Ahead Eagles', 10218: 'Excelsior', 7788: 'Cambuur',
           9908: 'Utrecht', 6413: 'Zwolle', 8614: 'Sparta Rotterdam', 6414: 'Telstar', 10217: 'Den Haag', 8525: 'Willem II'}}


# ---------- số đo từ các trận trước ----------
class So:
    """Sổ cộng dồn của một giải: thêm trận theo thứ tự ngày, đọc 13 số đo cho cặp đấu kế tiếp."""

    def __init__(self, nen, lam=0.05):
        self.nen, self.lam = nen, lam
        self.dem = collections.Counter()                                # (chỉ số, đội) → số trận có số liệu
        self.diem = {}                                                  # (chỉ số, đội) → [công nhà, thủ nhà, công khách, thủ khách]
        self.gan = collections.defaultdict(lambda: collections.deque(maxlen=N_MAU))

    def _cap(self, c, nha, khach):
        a, b = self.nen[c]
        u, v = (self.diem.setdefault((c, d), [a, b, b, a]) for d in (nha, khach))
        return u, v, (u[0] + v[3]) / 2, (v[2] + u[1]) / 2

    def them(self, r):
        """r: dict cột football-data của một trận đã xong; số thiếu là None."""
        nha, khach, k = r['HomeTeam'], r['AwayTeam'], self.lam / 2
        for c, (h, a) in COT.items():
            if None in (r[h], r[a]):
                continue
            u, v, eh, ea = self._cap(c, nha, khach)
            dh, da = k * (r[h] - eh), k * (r[a] - ea)
            for d, so in ((u, (dh, da, dh, da)), (v, (da, dh, da, dh))):
                d[:] = [max(x + y, 0) for x, y in zip(d, so)]
            self.dem[c, nha] += 1
            self.dem[c, khach] += 1
        cong = lambda h, a: None if None in (r[h], r[a]) else r[h] + r[a]
        ban, hiep = cong('FTHG', 'FTAG'), cong('HTHG', 'HTAG')
        dong = (ban, cong('HST', 'AST'), cong('HC', 'AC'), float(ban > 2.5), None if hiep is None else float(hiep == 0))
        self.gan[nha].append(dong)
        self.gan[khach].append(dong)

    def doc(self, nha, khach):
        """13 số đo trước trận; thiếu → None."""
        g = [list(self.gan.get(d) or ()) for d in (nha, khach)]
        if min(map(len, g)) < N_MIN or any(self.dem[c, d] < N_MIN for c in COT for d in (nha, khach)):
            return None
        ra = {}
        for c in COT:
            _, _, eh, ea = self._cap(c, nha, khach)
            ra['g_' + c] = eh + ea
            if c in ('shot', 'sot'):
                ra['d_' + c] = abs(eh - ea)
        for i, ten in enumerate(('rg', 'rsot', 'rco', 'ov', 'h00')):
            hai = [[x[i] for x in ds if x[i] is not None] for ds in g]
            if not all(hai):
                return None
            ra[ten] = sum(sum(x) / len(x) for x in hai) / 2
        ra['r5'] = sum(sum(x[0] for x in ds[-N_GAN:]) / N_GAN for ds in g) / 2
        return ra


def _so(x):
    try:
        x = float(x)
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) else None


def doc_csv(giai, thu_muc):
    """Mọi trận đã xong trong các tệp csv của giải, theo thứ tự ngày: [(ngày, dict)]."""
    ds = []
    for f in sorted(Path(thu_muc).glob(f'*_{PDT.CSV[giai]}.csv')):
        for r in csv.DictReader(f.read_text(encoding='latin-1').splitlines()):
            r = {str(k).replace('ï»¿', ''): v for k, v in r.items()}
            try:
                ng = dt.datetime.strptime(r['Date'], '%d/%m/%Y' if len(r['Date']) > 8 else '%d/%m/%y').date()
            except (KeyError, TypeError, ValueError):
                continue
            t = dict(HomeTeam=r.get('HomeTeam'), AwayTeam=r.get('AwayTeam'), **{c: _so(r.get(c)) for cap in COT.values() for c in cap})
            if t['HomeTeam'] and t['AwayTeam'] and None not in (t['FTHG'], t['FTAG']):
                ds.append((ng, t))
    return sorted(ds, key=lambda x: x[0])


# ---------- giá và mô hình ----------
def _pmf(tb):
    return [model.pois(tb, k) for k in range(16)]


def _nghiem(ham, dich):
    """Trung bình bàn sao cho ham(tb) = dich; ham tăng theo tb."""
    a, b = 0.2, 9.0
    for _ in range(50):
        m = (a + b) / 2
        a, b = (m, b) if ham(m) < dich else (a, m)
    return (a + b) / 2


def _tu_ba(tb):
    return 1 - sum(model.pois(tb, k) for k in range(3))


def f_tu_gia(line, tai, xiu):
    """Xác suất từ 3 bàn theo thị trường, từ mốc bất kỳ và giá hai cửa (đã bỏ phần nhà cái ăn)."""
    cong_bang = 1 + tai / xiu
    return _tu_ba(_nghiem(lambda tb: model.tot_ev(_pmf(tb), line, cong_bang, True), 0.0))


def he_so():
    return json.loads(HE_SO.read_text(encoding='utf-8'))


def p_mo_hinh(f, so_do, hs):
    x = dict(so_do, lf=math.log(f / (1 - f)))
    return 1 / (1 + math.exp(-(hs['chan'] + sum(hs['he_so'][b] * (x[b] - hs['tb'][b]) / hs['do_lech'][b] for b in BIEN))))


# ---------- soi và sổ đếm ----------
def soi(o, ls, hs):
    """dict(f, p, nghi) của một kèo Tài trước giờ đá; ls = doc_csv của giải. Thiếu số liệu → None."""
    ngay, ten, gia = PDT._ngay(o), DOI.get(o['tab'], {}), (PDT._gia(o, 0), PDT._gia(o, 1))
    nha, khach = (ten.get(int(x)) for x in o['identity'][3:5])
    if not nha or not khach or None in gia:
        return None
    so = So(hs['nen'])
    for ng, r in ls:
        if (ngay - ng).days > 1:                                        # giờ VN có thể sang ngày sau so với ngày ở csv
            so.them(r)
    d = so.doc(nha, khach)
    if d is None:
        return None
    f = f_tu_gia(o['line'], *gia)
    p = p_mo_hinh(f, d, hs)
    return dict(f=round(f, 4), p=round(p, 4), nghi=p <= f)


def _rr(o, side):
    hieu = sum(PDT.that(o['az'])['ban']) - o['line']
    return PDT._rr_cua(hieu if side == 0 else -hieu, PDT._gia(o, side) or o['odds'])


def doc(thu_muc=None, den=None):
    """Mọi kèo Tài bàn cả trận đã chấm từ 28/12, mỗi trận một dòng, theo giờ đá."""
    ra = {(o['tab'], str(o['mid'])): o for o in PDT._doc_ket_qua(NGAY.isoformat(), str(den or '9999'), thu_muc)
          if o['mk'] == 'tot' and o['side'] == 0 and PDT.that(o.get('az')).get('ban')}
    return sorted(ra.values(), key=lambda o: o['kick'])


def dem(thu_muc=None, den=None):
    """Dòng đếm cho lượt chấm, không cần mạng."""
    ds = doc(thu_muc, den)
    cam = sum(_rr(o, 0) < 0 for o in ds)
    dong = f'SỔ KÈO TÀI BỊ CÂM (ĐANG THỬ, từ 28/12/2026): {cam}/{DU_KEO} kèo câm trong {len(ds)} kèo Tài đã chấm'
    if cam >= DU_KEO:
        dong += (f'\nĐỦ {DU_KEO} KÈO TÀI BỊ CÂM: chạy `python3 -B rules/soi_tai.py` rồi BÁO NAM NGAY ở chat chính '
                 '(Nam 28/12, không chờ 31/01/2027), để Nam quyết.')
    return dong


def bao_cao(thu_muc=None, den=None, lich_su=None):
    """Bảng đầy đủ: cách soi nghi bao nhiêu kèo câm, nghi nhầm bao nhiêu kèo thắng, và lãi lỗ vốn 1R ở giá chốt."""
    ds, dong, hs = doc(thu_muc, den), [dem(thu_muc, den)], he_so()
    soi_, p = {}, Path(lich_su or Path(tempfile.gettempdir()) / 'soi_tai_lich_su')
    for giai in sorted({o['tab'] for o in ds} & set(DOI)):
        q = [o for o in ds if o['tab'] == giai]
        try:
            if not lich_su:
                PDT.tai_lich_su(giai, max(PDT._ngay(o) for o in q), p)
            ls = doc_csv(giai, p)
        except OSError as exc:
            dong.append(f'Chưa tải được lịch sử {giai}: {exc}')
            continue
        soi_.update({id(o): x for o in q if (x := soi(o, ls, hs))})
    nhom = (('Bị nghi trước trận', lambda o: soi_.get(id(o), {}).get('nghi') is True),
            ('Không bị nghi', lambda o: soi_.get(id(o), {}).get('nghi') is False),
            ('Không có số liệu để soi', lambda o: id(o) not in soi_),
            ('Riêng máy báo mạnh (EV từ 5%)', lambda o: (o.get('ev') or 0) >= EV_MANH - 1e-9))
    dong += ['| Kèo Tài | Số kèo | Câm | Tài thắng | Vào Tài | Đổi hết sang Xỉu |', '|---|---|---|---|---|---|']
    for ten, loc in nhom:
        q = [o for o in ds if loc(o)]
        r = [_rr(o, 0) for o in q]
        dong.append(f'| {ten} | {len(q)} | {sum(x < 0 for x in r)} | {sum(x > 0 for x in r)} | {PDT._tong(r)} | '
                    f'{PDT._tong([_rr(o, 1) for o in q])} |')
    dong.append('Chỉ đáng dùng khi tỉ lệ câm của nhóm bị nghi cao hơn hẳn nhóm không bị nghi, và đổi sang Xỉu có lời trên cả nhóm bị nghi.')
    return '\n'.join(dong)


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--den')
    ap.add_argument('--lich-su')
    a = ap.parse_args()
    print(bao_cao(den=a.den, lich_su=a.lich_su))
