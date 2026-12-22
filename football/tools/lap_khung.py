#!/usr/bin/env python3
"""LẬP KẾ HOẠCH KHUNG HIỂN THỊ (A1 mục 17/3/4) cho các tab – chỉ ĐỌC Sheet, không ghi.

Đọc công thức + giá trị A1:AN5 (CL A1:AM5) và quy tắc định dạng của các tab, dựng:
  • khung chung theo B1 (hien_thi.ke_hoach_khung; J1: hien_thi.ke_hoach_j1 mở rộng dải),
  • quy tắc định dạng khung còn thiếu so với tab chuẩn PL (hien_thi.format_thieu),
kiểm tĩnh trên bản đã gộp (loi_khung C17.8 + chạy lại không đổi) rồi xuất kế hoạch cho luồng 03.

  python3 tools/lap_khung.py --giai PL,LL,BL,EL,CL,J1 --ra ke_hoach_khung.json
Thoát mã 1 khi kiểm tĩnh lỗi (không xuất kế hoạch).
"""
import argparse, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / 'tools'))
import ghi_sheet_sa as G
from khuon import hien_thi as H
from khuon.giai import GIAI
from khuon.ke_hoach import addr, coord, dia_chi
from rules import doi_chot as DC, khung_rung as KG


def doc_khung(tok, ma):
    cf = GIAI[ma]
    rng = f"'{cf['tab']}'!{H.o_khung(ma)}"
    out = {}
    for kieu in ('FORMATTED_VALUE', 'FORMULA'):
        vr = G.goi(tok, 'GET', '/values:batchGet', params={'ranges': [rng], 'valueRenderOption': kieu})['valueRanges'][0]
        for i, row in enumerate(vr.get('values', [])):
            for j, v in enumerate(row):
                if v != '' and (kieu == 'FORMULA' or addr(j + 1, i + 1) not in out):
                    out[addr(j + 1, i + 1)] = v
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--giai', required=True)
    ap.add_argument('--ra', type=Path, required=True)
    a = ap.parse_args()
    tok, _ = G.lay_token()
    sheets = G.goi(tok, 'GET', '', params={'fields': 'sheets(properties(sheetId,title),conditionalFormats)'})['sheets']
    plan, loi, tom = [], [], {}
    for ma in a.giai.split(','):
        cf = GIAI[ma]
        src = doc_khung(tok, ma)
        khung = H.ke_hoach_j1(src) if ma == 'J1' else H.ke_hoach_khung(ma, src, H.MAU_A5)
        gop = dict(src, **khung)
        moc = cf['hien_thi_moc'] or 46361
        loi += [f'{ma}: {e}' for e in H.loi_khung(ma, gop, [moc, moc + 1, moc + 30])]
        lai = H.ke_hoach_j1(gop) if ma == 'J1' else H.ke_hoach_khung(ma, gop, H.MAU_A5)
        if lai:
            loi.append(f'{ma}: chạy lại vẫn đổi {sorted(lai)}')
        plan += [dict(cell=dia_chi(cf['tab'], c), value=v) for c, v in sorted(khung.items(), key=lambda x: coord(x[0])[::-1])]
        mau = DC.ke_hoach_mau_tier(sheets, {cf['sheet']})   # mục 38: màu tier theo tier sau mũi tên ('C → B')
        mau += DC.ke_hoach_mau_tier_top(sheets, {cf['sheet']})   # Nam 19/12: cột Tier khối ★ TOP tô màu tier mới
        mau += KG.ke_hoach_mau_tieu_de(sheets, {cf['sheet']})   # mục 45(j): nền tiêu đề khối KÈO RUNG
        if mau:
            plan.append(dict(tab=cf['tab'], requests=mau))
        fmt = H.format_thieu(ma, sheets)
        if fmt:
            plan.append(dict(tab=cf['tab'], requests=fmt))
        tom[ma] = dict(o_khung=len(khung), quy_tac_dinh_dang=len(fmt), mau_tier=len(mau))
    print(json.dumps(tom, ensure_ascii=False))
    if loi:
        print('KIỂM TĨNH LỖI – không xuất kế hoạch:'); [print(' -', e) for e in loi]
        sys.exit(1)
    a.ra.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'ĐẠT – {sum(1 for p in plan if "cell" in p)} ô + {sum(len(p.get("requests", [])) for p in plan)} requests → {a.ra}')


if __name__ == '__main__':
    main()
