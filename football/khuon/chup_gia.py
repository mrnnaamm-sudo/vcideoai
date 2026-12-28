"""CHỤP GIÁ PINNACLE SÁT GIỜ ĐÁ (Nam 22/12/2026, đợt khóa quy chuẩn) – chỉ để ĐO, không dùng để chấm kèo.

Mỗi lần chụp ghi một tệp mới, không đè ảnh cũ: khuon/gia/<ngày VN>/anh/<giải>_<giờ UTC>.json
gồm mọi trận chưa đá của ngày, đủ hai cửa, mốc chính và mốc phụ của 11 loại kèo. rules/do_luong.py đọc ảnh cuối
cùng trước giờ đá để biết giá lúc phân tích và giá T−20 có tốt hơn giá sát giờ không.
chot.py tự chụp cuối lượt chốt; chạy thêm lần nữa ngay trước khi báo Nam:
  python3 -B khuon/chup_gia.py --ngay 2026-12-26 --giai PL,BL
GIÁ ĐÓNG (28/12/2026, tới khi sổ Quant B đủ loại kèo có 150 kèo, chậm nhất 30/06/2027, chỉ để đo): --gio-da chờ tới 2 phút rồi 1 phút trước giờ đá mới chụp, --goc ghi vào
thư mục chung để không phải commit từng lượt. Lịch: khuon/DIEU_PHOI_CODEX.md mục 2, dòng CHỤP GIÁ ĐÓNG.
  python3 -B khuon/chup_gia.py --ngay 2026-12-29 --giai PT --gio-da 01:00 --goc /mnt/project-files/gia_dong_anh
TUỔI GIÁ (Nam 29/12/2026 02:04): mỗi trận trong ảnh có moc = lúc Pinnacle ra bản giá đó. Với --gio-da còn so thêm trang riêng của trận để lấy
bản mới hơn, chụp thêm lần ba nếu bản cũ hết hạn trước giờ đá, và ghi giá 1xBet, Stake cùng lúc vào trường khac.
"""
import argparse
import datetime as dt
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from khuon import anti_may, gia_tuoi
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
            if t.get('moc'):
                ra[-1]['moc'] = f"{dt.datetime.fromtimestamp(t['moc'], dt.timezone.utc):%Y-%m-%dT%H:%M:%SZ}"
    return ra


def chup(giai, ngay, goc=None, da=None):
    """Chụp một giải, trả về đường dẫn tệp hoặc None khi không còn trận chưa đá. da = giờ đá (UTC) của khung đang chụp giá đóng."""
    T = gia_tuoi.doc(giai)
    khung = [t for t in T.values() if da and t['nha'] and utc(t['start']) == da]
    if khung:
        T = gia_tuoi.doc(giai, [(t['nha'], t['khach'], t['start']) for t in khung])
    luc = dt.datetime.now(dt.timezone.utc)
    tran = anh(giai, ngay, luc, T)
    if not tran:
        return None
    tep = Path(goc or ROOT / 'khuon/gia') / ngay / 'anh' / f'{giai}_{luc:%Y%m%dT%H%M%SZ}.json'
    tep.parent.mkdir(parents=True, exist_ok=True)
    ghi = lambda: tep.write_text(json.dumps(dict(giai=giai, luc_utc=f'{luc:%Y-%m-%dT%H:%M:%SZ}', nha_cai='Pinnacle', tran=tran),
                                            ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    ghi()
    if khung:                                                           # ghi Pinnacle xong mới lấy hai nhà gần như không trễ
        them_khac(giai, [t for t in tran if utc(t['start']) == da])
        ghi()
    return tep


def them_khac(giai, tran):
    """Thêm giá 1xBet, Stake cùng lúc vào từng trận: t['khac'] = {nhà cái: {mã: {mốc: [giá 1, giá 2]}}}. Lỗi thì bỏ qua nhà đó."""
    from rules import quant_b2 as QB2                                    # quant_b2 đã nạp chup_gia nên chỉ nạp ngược lúc cần
    ds = [(t['nha'], t['khach'], t['start']) for t in tran]
    for nha, co, lay in (('1xBet', QB2.XBET, QB2.gia_xbet), ('Stake', QB2.STAKE, QB2.gia_stake)):
        if giai in co:
            try:
                for i, b in lay(giai, ds).items():
                    tran[i].setdefault('khac', {})[nha] = b
            except Exception as exc:
                print(f'CHỤP GIÁ {giai}: {nha} lỗi {exc} – bỏ qua nhà này', flush=True)


def lan_ba(giai, da):
    """Lúc (giây UTC) nên chụp thêm vì có bản giá của khung hết hạn trước giờ đá 15 giây; None khi bản đang có đã mới hoặc không kịp."""
    T = gia_tuoi.doc(giai)
    T = gia_tuoi.doc(giai, [(t['nha'], t['khach'], t['start']) for t in T.values() if t['nha'] and utc(t['start']) == da])
    luc = time.time()
    return gia_tuoi.lan_moi([t for t in T.values() if t['nha'] and utc(t['start']) == da and luc - t['moc'] > 60], luc, da.timestamp() - 15)


def luc_chup(ngay, gio_da):
    """Hai mốc chụp giá đóng (UTC): 2 phút và 1 phút trước giờ đá VN; ngày trong hồ sơ là ngày VN của giờ đá."""
    da = dt.datetime.fromisoformat(f'{ngay}T{gio_da}').replace(tzinfo=VN).astimezone(dt.timezone.utc)
    return [da - dt.timedelta(minutes=p) for p in (2, 1)]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--ngay', required=True)
    ap.add_argument('--giai', required=True)
    ap.add_argument('--gio-da', help='HH:MM giờ VN: chờ rồi chụp 2 lần, 2 phút và 1 phút trước giờ đá')
    ap.add_argument('--goc', help='thư mục gốc thay khuon/gia')
    a = ap.parse_args(argv)
    loi, cac = 0, luc_chup(a.ngay, a.gio_da) if a.gio_da else [None]
    da = cac[-1] + dt.timedelta(minutes=1) if a.gio_da else None
    for luc in cac:
        if luc:
            cho = (luc - dt.datetime.now(dt.timezone.utc)).total_seconds()
            if cho > 1800:
                print(f'CHỤP GIÁ: còn {cho / 60:.0f} phút mới tới lúc chụp – sai ngày hoặc giờ, dừng')
                return 1
            time.sleep(max(cho, 0))
        for ma in a.giai.split(','):
            try:
                tep = chup(ma, a.ngay, a.goc, da)
                print(f'CHỤP GIÁ {ma}: {tep or "không còn trận chưa đá"}', flush=True)
            except Exception as exc:   # chụp giá chỉ để đo, lỗi không được làm hỏng lượt chốt
                loi = 1
                print(f'CHỤP GIÁ {ma}: lỗi {exc} – bỏ qua, không ảnh hưởng kèo', flush=True)
    for ma in a.giai.split(',') if da else ():
        try:
            if luc := lan_ba(ma, da):
                time.sleep(max(luc - time.time(), 0))
                print(f'CHỤP GIÁ {ma}: bản cũ vừa hết hạn, chụp lại {chup(ma, a.ngay, a.goc, da)}', flush=True)
        except Exception as exc:
            print(f'CHỤP GIÁ {ma}: không chụp thêm được, {exc}', flush=True)
    return loi


if __name__ == '__main__':
    sys.exit(main())
