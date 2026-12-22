"""CHỤP GIÁ PINNACLE SÁT GIỜ ĐÁ (Nam 22/12/2026, đợt khóa quy chuẩn) – chỉ để ĐO, không dùng để chấm kèo.

Mỗi lần chụp ghi một tệp mới, không đè ảnh cũ: khuon/gia/<ngày VN>/anh/<giải>_<giờ UTC>.json
gồm mọi trận chưa đá của ngày, đủ hai cửa, mốc chính và mốc phụ của 11 loại kèo. rules/do_luong.py đọc ảnh cuối
cùng trước giờ đá để biết giá lúc phân tích và giá T−20 có tốt hơn giá sát giờ không.
chot.py tự chụp cuối lượt chốt; chạy thêm lần nữa ngay trước khi báo Nam:
  python3 -B khuon/chup_gia.py --ngay 2026-12-26 --giai PL,BL
"""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from khuon import anti_may
from khuon.dinh_danh import utc

VN = dt.timezone(dt.timedelta(hours=7))
TU_MAY = {'hc': 'hc', 'tot': 'tot', 'cor': 'cor', 'h1': 'h1', 'chc': 'chc', 'card': 'card', 'btts': 'btts',
          'tt_goc_nha': 'tgn', 'tt_goc_khach': 'tgk', 'hc_h1': 'hc_h1', 'tot_h1': 'tot_h1'}


def anh(giai, ngay, luc, tran=None):
    """Các trận của ngày VN còn chưa đá tại thời điểm luc (UTC): {nha, khach, start, gia: {mã: [[mốc, giá 1, giá 2, chính?]]}}."""
    ra = []
    for t in (anti_may.pinnacle_giai(giai) if tran is None else tran).values():
        bat_dau = utc(t['start'])
        if not t['nha'] or bat_dau <= luc or bat_dau.astimezone(VN).date().isoformat() != ngay:
            continue
        gia = {}
        for g in t['gia'] + t['keo_them']:
            if g['tt'] in TU_MAY:
                gia.setdefault(TU_MAY[g['tt']], []).append([g['moc'], g['gia1'], g['gia2'], g['loai_moc'] == 'chinh'])
        if gia:
            ra.append(dict(nha=t['nha'], khach=t['khach'], start=t['start'], gia=gia))
    return ra


def chup(giai, ngay, goc=None):
    """Chụp một giải, trả về đường dẫn tệp hoặc None khi không còn trận chưa đá."""
    luc = dt.datetime.now(dt.timezone.utc)
    tran = anh(giai, ngay, luc)
    if not tran:
        return None
    tep = Path(goc or ROOT / 'khuon/gia') / ngay / 'anh' / f'{giai}_{luc:%Y%m%dT%H%M%SZ}.json'
    tep.parent.mkdir(parents=True, exist_ok=True)
    tep.write_text(json.dumps(dict(giai=giai, luc_utc=f'{luc:%Y-%m-%dT%H:%M:%SZ}', nha_cai='Pinnacle', tran=tran),
                              ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    return tep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--ngay', required=True)
    ap.add_argument('--giai', required=True)
    a = ap.parse_args(argv)
    loi = 0
    for ma in a.giai.split(','):
        try:
            tep = chup(ma, a.ngay)
            print(f'CHỤP GIÁ {ma}: {tep.relative_to(ROOT) if tep else "không còn trận chưa đá"}')
        except Exception as exc:   # chụp giá chỉ để đo, lỗi không được làm hỏng lượt chốt
            loi = 1
            print(f'CHỤP GIÁ {ma}: lỗi {exc} – bỏ qua, không ảnh hưởng kèo')
    return loi


if __name__ == '__main__':
    sys.exit(main())
