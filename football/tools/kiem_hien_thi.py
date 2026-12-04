#!/usr/bin/env python3
"""NGHIỆM THU HIỂN THỊ THẬT (A1 mục 17, cổng chặn C17.7) – luồng 03 chạy sau mỗi lần ghi.

Với từng tab và từng ngày cần kiểm: nhân bản tab (ẩn, tạm), đặt B1 = ngày, đọc giá trị ĐÃ TÍNH của khung,
kiểm bằng khuon/hien_thi.loi_hien_thi_that (khối có tiêu đề phải có nội dung, đủ số kèo, không #REF!...)
và định dạng khung đủ như tab chuẩn PL (hien_thi.format_thieu),
rồi xóa tab tạm. Tab thật và B1 thật không bị đổi.

  python3 tools/kiem_hien_thi.py --giai PL,LL,BL --ngay 05/12/2026 [--ngay ...] [--moi-ngay-tu-moc] --ra bien_ban.json
Khóa: GOOGLE_SHEETS_SA_B64 như tools/ghi_sheet_sa.py. Thoát mã 1 khi có lỗi.
"""
import argparse, datetime as dt, json, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / 'tools'))
import ghi_sheet_sa as G
from khuon.giai import GIAI
from khuon.hien_thi import loi_hien_thi_that, format_thieu
from khuon.dinh_danh import HET_KEO
from khuon.ke_hoach import addr, coord


def serial(d):
    return (d - dt.date(1899, 12, 30)).days


def doc(tok, ranges, kieu='FORMATTED_VALUE'):
    return G.goi(tok, 'GET', '/values:batchGet', params={'ranges': ranges, 'valueRenderOption': kieu})['valueRanges']


def luoi(vr):
    first = vr['range'].split('!')[1].split(':')[0]
    c0, r0 = coord(first)
    return {addr(c0 + j, r0 + i): v for i, row in enumerate(vr.get('values', [])) for j, v in enumerate(row) if v != ''}


def dem(tok, cf, s, tab=None):
    col = cf['cot']
    vr = doc(tok, [f"'{tab or cf['tab']}'!{col['ngay']}150:{col['het_danh_sach']}{HET_KEO}"], 'UNFORMATTED_VALUE')[0]
    g = luoi(vr)
    c_ngay, c_tran, c_ds = (coord(col[k] + '1')[0] for k in ('ngay', 'tran', 'danh_sach'))
    so_keo = sum(1 for r in range(150, HET_KEO + 1) if g.get(addr(c_ds, r)) == s)
    tran = {g.get(addr(c_tran, r)) for r in range(150, HET_KEO + 1) if g.get(addr(c_ngay, r)) == s}
    return so_keo, len(tran - {None})


def gia_lap(tok, ma, tam, sid, s0, s1):
    """Chỉ trên TAB TẠM: chuyển dữ liệu ngày cũ s0 thành ngày s1 ≥ mốc (kèo 150–399 + phong độ/trọng tài chép vào
    dải khung đọc) để nghiệm thu khung chuẩn của tab chưa có ngày nào từ mốc (vd CL)."""
    import re
    cf = GIAI[ma]; col = cf['cot']
    vr = doc(tok, [f"'{tam}'!{col['ngay']}150:{col['het_danh_sach']}{HET_KEO}"], 'UNFORMATTED_VALUE')[0]
    g = luoi(vr); data = []
    for k in ('ngay', 'danh_sach'):
        c = coord(col[k] + '1')[0]
        data += [{'range': f"'{tam}'!{addr(c, r)}", 'values': [[s1]]} for r in range(150, HET_KEO + 1) if g.get(addr(c, r)) == s0]
    c0, c1 = coord(col['khoi'] + '1')[0], coord(col['het_phong_do'] + '1')[0]
    vr = doc(tok, [f"'{tam}'!{col['khoi']}2000:{col['het_phong_do']}5000"], 'UNFORMATTED_VALUE')[0]
    pd, tt = [], []
    for row in vr.get('values', []):
        if row and row[0] == s0:
            nhan = str(row[1] if len(row) > 1 else '')
            # dòng trọng tài: nhãn 'hh:mm • trận' (mẫu mới) hoặc chỉ 'Nhà – Khách' không có '•' (mẫu cũ CL)
            la_tt = re.match(r'^\d{1,2}:\d{2} • ', nhan) or (' • ' not in nhan and ' – ' in nhan)
            (tt if la_tt else pd).append([s1] + row[1:])
    for rows, dai in ((pd, cf['vung_phong_do'][0]), (tt, cf['vung_trong_tai'][0])):
        if rows:
            data.append({'range': f"'{tam}'!{col['khoi']}{dai[0]}", 'values': rows})
    G.goi(tok, 'POST', '/values:batchUpdate', {'valueInputOption': 'RAW', 'data': data})
    G.goi(tok, 'POST', ':batchUpdate', {'requests': [{'setDataValidation': {'range': {   # B1 tab tạm nhận ngày giả lập
        'sheetId': sid, 'startRowIndex': 0, 'endRowIndex': 1, 'startColumnIndex': 1, 'endColumnIndex': 2}}}]})
    return len(pd), len(tt)


def kiem_tab(tok, ma, ngays, gia_lap_tu=None):
    cf = GIAI[ma]
    loi, bao = [], []
    dup = G.goi(tok, 'POST', ':batchUpdate', {'requests': [{'duplicateSheet': {
        'sourceSheetId': cf['sheet'], 'insertSheetIndex': 99, 'newSheetName': f'_kiem_hien_thi_{ma}_{int(time.time())}'}}]})
    props = dup['replies'][0]['duplicateSheet']['properties']
    tam, sid = props['title'], props['sheetId']
    try:
        G.goi(tok, 'POST', ':batchUpdate', {'requests': [{'updateSheetProperties': {
            'properties': {'sheetId': sid, 'hidden': True}, 'fields': 'hidden'}}]})
        if gia_lap_tu:
            s1 = (cf['hien_thi_moc'] or serial(dt.date(2026, 12, 4))) + 60
            npd, ntt = gia_lap(tok, ma, tam, sid, serial(gia_lap_tu), s1)
            bao.append(dict(tab=cf['tab'], gia_lap=f"{gia_lap_tu:%d/%m/%Y} → serial {s1} (tab tạm)", phong_do=npd, trong_tai=ntt))
            ngays = [dt.date(1899, 12, 30) + dt.timedelta(days=s1)]
        for d in ngays:
            s = serial(d)
            so_keo, so_tran = dem(tok, cf, s, tam)
            if so_keo == 0:
                bao.append(dict(tab=cf['tab'], ngay=d.strftime('%d/%m/%Y'), bo_qua='không có kèo'))
                continue
            G.goi(tok, 'POST', '/values:batchUpdate', {'valueInputOption': 'RAW',
                                                         'data': [{'range': f"'{tam}'!B1", 'values': [[s]]}]})
            time.sleep(2)
            g = luoi(doc(tok, [f"'{tam}'!A5:AN3000"])[0])
            e = [f"{cf['tab']} {d:%d/%m/%Y}: {x}" for x in loi_hien_thi_that(ma, g, so_keo, so_tran)]
            loi += e
            bao.append(dict(tab=cf['tab'], ngay=d.strftime('%d/%m/%Y'), keo=so_keo, tran=so_tran, loi=e))
    finally:
        G.goi(tok, 'POST', ':batchUpdate', {'requests': [{'deleteSheet': {'sheetId': sid}}]})
    return loi, bao


def ngay_b1(tok, cf):
    r = G.goi(tok, 'GET', '', params={'ranges': f"'{cf['tab']}'!B1", 'fields': 'sheets.data.rowData.values.dataValidation'})
    rule = r['sheets'][0]['data'][0]['rowData'][0]['values'][0].get('dataValidation') or {}
    cond = rule.get('condition', {})
    if cond.get('type') == 'ONE_OF_RANGE':   # CL: danh sách ngày là một vùng công thức trên Sheet
        rng = cond['values'][0]['userEnteredValue'].lstrip('=')
        vr = doc(tok, [rng], 'UNFORMATTED_VALUE')[0]
        return [dt.date(1899, 12, 30) + dt.timedelta(days=int(row[0])) for row in vr.get('values', [])
                if row and isinstance(row[0], (int, float))]
    return [dt.datetime.strptime(v['userEnteredValue'], '%d/%m/%Y').date() for v in cond.get('values', [])]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--giai', required=True)
    ap.add_argument('--ngay', action='append', default=[], help='dd/mm/yyyy (lặp được)')
    ap.add_argument('--moi-ngay-tu-moc', action='store_true', help='kiểm mọi ngày trong B1 từ mốc khung chuẩn')
    ap.add_argument('--gia-lap', action='append', default=[], metavar='MÃ:dd/mm/yyyy',
                    help='tab chưa có ngày từ mốc: trên tab tạm chuyển dữ liệu ngày cũ sang ngày ≥ mốc rồi kiểm khung chuẩn')
    ap.add_argument('--ra', type=Path)
    a = ap.parse_args()
    tok, _ = G.lay_token()
    loi, bao = [], []
    sheets = G.goi(tok, 'GET', '', params={'fields': 'sheets(properties(sheetId,title),conditionalFormats)'})['sheets']
    for ma in a.giai.split(','):
        thieu = format_thieu(ma, sheets)
        if thieu:   # C17.7: định dạng khung phải như tab chuẩn PL
            loi.append(f"{GIAI[ma]['tab']}: thiếu {len(thieu)} quy tắc định dạng khung (hien_thi.format_thieu)")
        cf = GIAI[ma]
        ngays = [dt.datetime.strptime(x, '%d/%m/%Y').date() for x in a.ngay]
        if a.moi_ngay_tu_moc:
            moc = cf['hien_thi_moc'] or serial(dt.date(2026, 12, 4))
            ngays += [d for d in ngay_b1(tok, cf) if serial(d) >= moc and d not in ngays]
        gl = next((dt.datetime.strptime(x.split(':', 1)[1], '%d/%m/%Y').date() for x in a.gia_lap if x.split(':')[0] == ma), None)
        if not ngays and not gl:
            bao.append(dict(tab=cf['tab'], bo_qua='không có ngày nào từ mốc – dùng --gia-lap'))
            continue
        e, b = kiem_tab(tok, ma, ngays, gl)
        loi += e; bao += b
    kq = dict(ket_qua='ĐẠT' if not loi else 'LỖI', loi=loi, chi_tiet=bao)
    if a.ra:
        a.ra.write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f"NGHIỆM THU HIỂN THỊ: {kq['ket_qua']} – {len(loi)} lỗi • {len(bao)} lượt tab/ngày")
    for x in loi:
        print(' -', x)
    sys.exit(1 if loi else 0)


if __name__ == '__main__':
    main()
