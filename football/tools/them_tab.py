#!/usr/bin/env python3
"""TAB KÈO MỚI (A1 mục 0(g)): lập kế hoạch dựng tab cho giải vừa khai báo ở khuon/giai.py – chỉ ĐỌC Sheet, không ghi.

Nhân bản tab Bundesliga (giữ định dạng, độ rộng cột, bộ lọc), xóa sạch dữ liệu và ghi chú của
Bundesliga trong bản sao, dựng khung hiển thị chuẩn (hien_thi.ke_hoach_khung trên khung trống), gắn A1 + mã quy_chuan_a1.

  python3 tools/them_tab.py --giai NL --ngay-dau 09/01/2027 --ra <thư mục>
     → 1_dung_tab.json (nhân bản + làm sạch), 2_khung.json (khung + tiêu đề), 3_a1.json (A1 + mã)
Luồng 03 ghi lần lượt 1 → 2 → 3 bằng ghi_sheet_sa.py; bước 3 là bước cuối của cả lượt thêm tab.
Tab mới đứng sau các tab giải châu Âu đang có. Tab đã có trên Sheet → dừng, không ghi đè.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / 'tools')]
import ghi_sheet_sa as G                              # noqa: E402
from khuon import hien_thi as H                       # noqa: E402
from khuon.giai import GIAI, NGUON_TEXT, TRONG_TAI_TEXT   # noqa: E402
from khuon.ke_hoach import dia_chi                    # noqa: E402
from rules import a1_sync                             # noqa: E402

MAU = 'BL'
KHOA = 'quy_chuan_a1'


def dung_tab(ma, sheets, ngay_dau, thu_tu=0):
    """Requests nhân bản tab mẫu và xóa sạch phần của giải cũ trong bản sao."""
    cf, goc = GIAI[ma], GIAI[MAU]
    theo_id = {s['properties']['sheetId']: s for s in sheets}
    if cf['sheet'] in theo_id or any(s['properties']['title'] == cf['tab'] for s in sheets):
        raise SystemExit(f"DỪNG – tab {cf['tab']} đã có trên Sheet")
    mau = theo_id[goc['sheet']]
    sid, grid = cf['sheet'], mau['properties']['gridProperties']
    vi_tri = max(theo_id[g['sheet']]['properties']['index'] for m, g in GIAI.items() if m != 'J1' and g['sheet'] in theo_id) + 1
    vung = lambda r0, r1, c0=0, c1=grid['columnCount']: dict(
        sheetId=sid, startRowIndex=r0, endRowIndex=r1, startColumnIndex=c0, endColumnIndex=c1)
    out = [{'duplicateSheet': dict(sourceSheetId=goc['sheet'], newSheetId=sid, newSheetName=cf['tab'],
                                   insertSheetIndex=vi_tri + thu_tu)},
           # Dữ liệu và ghi chú cũ: từ hàng 5 trở xuống, cùng ghi chú/công thức khung 4 hàng đầu (tiêu đề cột AO trở đi giữ)
           {'updateCells': {'range': vung(4, grid['rowCount']), 'fields': 'userEnteredValue,note'}},
           {'updateCells': {'range': vung(0, 4, 0, 40), 'fields': 'userEnteredValue,note'}},
           {'updateCells': {'range': vung(0, 4), 'fields': 'note'}}]
    out += [{'unmergeCells': {'range': dict(m, sheetId=sid)}} for m in mau.get('merges', []) if m['startRowIndex'] >= 4]
    luat = {'condition': {'type': 'ONE_OF_LIST', 'values': [{'userEnteredValue': ngay_dau}]},
            'strict': True, 'showCustomUi': True}
    # Nhân bản tab cũng không chép khóa cảnh báo ô A1
    out += [{'addProtectedRange': {'protectedRange': dict(range=vung(0, 1, 0, 1), description=p['description'], warningOnly=True)}}
            for p in mau.get('protectedRanges', []) if p['range'].get('endRowIndex') == 1 and p['range'].get('endColumnIndex') == 1]
    out.append({'setDataValidation': {'range': vung(0, 1, 1, 2), 'rule': luat}})
    return out


def khung(ma):
    """Khung hiển thị + tiêu đề. B1 để trống tới lượt phân tích đầu: chưa có dữ liệu thì khung hiện trống, không báo lỗi."""
    cf = GIAI[ma]
    o = H.ke_hoach_khung(ma, {}, H.MAU_A5)
    loi = H.loi_khung(ma, o, [cf['hien_thi_moc'], cf['hien_thi_moc'] + 30])
    if loi:
        raise SystemExit('KIỂM TĨNH LỖI: ' + '; '.join(loi))
    o.update({'A1': 'Chọn ngày', 'C1': cf['tab'], 'L3': NGUON_TEXT + TRONG_TAI_TEXT,
              'L1': 'PHONG ĐỘ 15 TRẬN GẦN NHẤT • VĐQG + CÚP CHÂU ÂU THEO NGÀY ĐÁ • DÒNG TB CUỐI MỖI ĐỘI',
              'L2': "Trận thiếu số liệu góc/thẻ → bù bằng trận cúp châu Âu gần nhất (ghi 'BÙ SỐ LIỆU') • "
                    'Kéo xuống cuối bảng để xem khối TRỌNG TÀI'})
    for c, v in zip('ABCDEFGH', ('Trận (Nhà – Khách)', 'Thị trường', 'Mốc', 'Cửa 1', 'Odds', 'Cửa 2', 'Odds', 'Kết quả FT')):
        o[f'{c}4'] = v
    return [dict(cell=dia_chi(cf['tab'], c), value=v) for c, v in o.items()]


def gan_a1(ma):
    """A1 (ghi chú) + tạo siêu dữ liệu mã. Nhân bản tab không chép siêu dữ liệu nên phải tạo mới (kiểm TEST 22/12)."""
    e = next(x for x in a1_sync.ke_hoach_ghi() if x['sheetId'] == GIAI[ma]['sheet'])
    moi = {'createDeveloperMetadata': {'developerMetadata': {
        'metadataKey': KHOA, 'metadataValue': e['metadata'][KHOA], 'visibility': 'DOCUMENT',
        'location': {'sheetId': GIAI[ma]['sheet']}}}}
    return dict(e, requests=[e['requests'][0], moi])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--giai', required=True)
    ap.add_argument('--ngay-dau', required=True, help='dd/mm/yyyy có trận đầu tiên của từng giải, cùng thứ tự --giai')
    ap.add_argument('--ra', type=Path, required=True)
    ap.add_argument('--sheet', help='ID Sheet khác (bản TEST)')
    a = ap.parse_args()
    if a.sheet:
        G.SHEET_ID = a.sheet
    a1_sync.check()
    tok, _ = G.lay_token()
    sheets = G.goi(tok, 'GET', '', params={'fields': 'sheets(properties,merges,protectedRanges)'})['sheets']
    ds, dau = a.giai.split(','), a.ngay_dau.split(',')
    if len(ds) != len(dau):
        ap.error('--ngay-dau cần đúng một ngày cho mỗi giải')
    a.ra.mkdir(parents=True, exist_ok=True)
    ghi = lambda ten, d: (a.ra / ten).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
    ghi('1_dung_tab.json', [dict(tab=GIAI[m]['tab'], requests=dung_tab(m, sheets, dau[i], i)) for i, m in enumerate(ds)])
    ghi('2_khung.json', [x for m in ds for x in khung(m)])
    ghi('3_a1.json', [gan_a1(m) for m in ds])
    print('Đã xuất kế hoạch dựng tab', ', '.join(GIAI[m]['tab'] for m in ds), '→', a.ra)


if __name__ == '__main__':
    main()
