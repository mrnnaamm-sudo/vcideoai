"""A1 mục 43 (Nam duyệt 22/12/2026 09:39): CẦU DAO TIER A/B – LA LIGA.

Mỗi thị trường (chấp bàn, Tài/Xỉu bàn, góc FT, góc H1, chấp góc FT) xét 30 kèo gần nhất ĐÃ CHẤM của chính giải đó, đá trước
ngày của trận đang chấm (bỏ kèo hoàn). So sai số Brier của xác suất ước tính (pe = (EV + 1)/odds) với sai số của giá nhà cái bỏ
biên (pf). Máy kém giá (chênh > 0) hoặc chưa đủ 30 kèo → KHÓA: kèo tier A/B xuống tối đa C+. Không kém giá → tự mở lại.

Sổ: results/cau_dao_<GIAI>.json, lượt chấm (khuon/ket_qua.py) tự nối sau khi cổng ĐẠT; tệp phải commit cùng hồ sơ ngày.
CLI: python3 -B rules/cau_dao.py [YYYY-MM-DD]   – in trạng thái từng thị trường cho trận đá ngày đó.
"""
import datetime as dt
import json
import sys
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GIAI = ('LL',)
THI_TRUONG = ('hc', 'tot', 'cor', 'h1', 'chc')
TEN = dict(hc='Chấp bàn', tot='Tài/Xỉu bàn', cor='Góc FT', h1='Góc H1', chc='Chấp góc FT')
SO_KEO = 30
NGAY_AP = '2026-12-23'                  # trận đá từ ngày này (giờ VN)
DIEM = {'Thắng': 1.0, 'Thắng nửa': 0.75, 'Thua nửa': 0.25, 'Thua': 0.0}   # hoàn: bỏ


def tep(tab, thu_muc=None):
    return Path(thu_muc or ROOT / 'results') / f'cau_dao_{tab}.json'


@lru_cache(maxsize=None)
def _doc(path, _mtime):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def doc(tab, thu_muc=None):
    p = tep(tab, thu_muc)
    return _doc(str(p), p.stat().st_mtime_ns) if p.exists() else []


def trang_thai(tab, mk, ngay, so=None):
    """dict(khoa, n, chenh) theo SO_KEO kèo gần nhất đá trước `ngay` (YYYY-MM-DD, giờ VN)."""
    rows = sorted((r for r in (doc(tab) if so is None else so) if r['mk'] == mk and r['ngay'] < ngay),
                  key=lambda r: (r['ngay'], r['gio'] or '', r['mid']))[-SO_KEO:]
    if len(rows) < SO_KEO:
        return dict(khoa=True, n=len(rows), chenh=None)
    chenh = sum((r['pe'] - r['y']) ** 2 - (r['pf'] - r['y']) ** 2 for r in rows) / len(rows)
    return dict(khoa=chenh > 0, n=len(rows), chenh=chenh)


def ly_do(tab, mk, st):
    if st['chenh'] is None:
        return f"{TEN[mk]} {tab}: mới {st['n']}/{SO_KEO} kèo đã chấm"
    so = f"{st['chenh']:+.4f}".replace('.', ',')
    return f"{TEN[mk]} {tab}: {SO_KEO} kèo gần nhất máy {'kém' if st['khoa'] else 'không kém'} giá (Brier {so})"


def cap_nhat(rows, thu_muc=None):
    """Nối kèo vừa chấm (dòng của khuon/ket_qua.py) vào sổ; chấm lại thì thay dòng cũ. Trả số dòng mới/đổi."""
    doi = 0
    for tab in GIAI:
        so = {(r['mid'], r['mk']): r for r in doc(tab, thu_muc)}
        truoc = dict(so)
        for o in rows:
            if o.get('tab') != tab or o.get('mk') not in THI_TRUONG or o.get('res') not in DIEM \
                    or o.get('ev') is None or o.get('pf') is None:
                continue
            kick = dt.datetime.fromisoformat(o['kick'].replace('Z', '+00:00')).astimezone(dt.timezone(dt.timedelta(hours=7)))
            so[o['mid'], o['mk']] = dict(ngay=kick.date().isoformat(), gio=kick.strftime('%H:%M'), mid=o['mid'], mk=o['mk'],
                                         pe=round((o['ev'] + 1) / o['odds'], 6), pf=round(o['pf'], 6), y=DIEM[o['res']])
        n = sum(truoc.get(k) != v for k, v in so.items())
        if n:
            ds = sorted(so.values(), key=lambda r: (r['ngay'], r['gio'] or '', r['mid'], r['mk']))
            tep(tab, thu_muc).write_text('[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False) for r in ds) + '\n]\n',
                                         encoding='utf-8')
        doi += n
    return doi


def main():
    ngay = sys.argv[1] if len(sys.argv) > 1 else dt.datetime.now(dt.timezone(dt.timedelta(hours=7))).date().isoformat()
    for tab in GIAI:
        for mk in THI_TRUONG:
            st = trang_thai(tab, mk, ngay)
            print(('KHÓA ' if st['khoa'] else 'MỞ   ') + ly_do(tab, mk, st))


if __name__ == '__main__':
    main()
