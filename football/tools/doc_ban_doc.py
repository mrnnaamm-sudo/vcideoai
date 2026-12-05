#!/usr/bin/env python3
"""ĐỌC BẢN ĐỌC CHUẨN trước mỗi lượt phân tích / chốt / chấm (QUY_TRINH bước 1) – chỉ ĐỌC Sheet.

Đọc đúng các vùng bộ máy cần (khuon/hien_thi.vung_doc): khung A1:AN5 (CL A1:AM5) kèm công thức + quy tắc B1,
vùng kèo 150–399, và đủ mọi dải phong độ / trọng tài mà khung hiển thị đọc. Thiếu vùng nào thì cổng chặn
không cấp được dòng hoặc báo C17.8, nên KHÔNG tự chọn vùng đọc bằng tay.

  python3 tools/doc_ban_doc.py --giai PL,LL,BL --ra doc_lai.json
Khóa: GOOGLE_SHEETS_SA_B64 như tools/ghi_sheet_sa.py (chỉ đọc).
"""
import argparse, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / 'tools'))
import ghi_sheet_sa as G
from khuon import hien_thi as H
from khuon.giai import GIAI
from khuon.ke_hoach import addr, coord

GHI_CHU_DEN = 600   # cột A: khung hiển thị (6 khối A5) dài tối đa ~2×số kèo/ngày + 30 dòng


def doc(tok, giai):
    """Các khối bản đọc chuẩn cho danh sách mã giải."""
    out = []
    for ma in giai:
        cf = GIAI[ma]
        ranges = H.vung_doc(ma)
        vals = G.goi(tok, 'GET', '/values:batchGet', params={'ranges': ranges, 'valueRenderOption': 'FORMATTED_VALUE'})
        khung = G.goi(tok, 'GET', '/values:batchGet', params={'ranges': ranges[:1], 'valueRenderOption': 'FORMULA'})
        b1 = G.goi(tok, 'GET', '', params={'ranges': f"'{cf['tab']}'!B1",
                                           'fields': 'sheets.data.rowData.values.dataValidation'})
        for i, (rng, vr) in enumerate(zip(ranges, vals['valueRanges'])):
            block = dict(range=rng, majorDimension='ROWS', values=vr.get('values', []))
            if i == 0:
                c0, r0 = coord(rng.split('!')[1].split(':')[0])
                block['formulas'] = {addr(c0 + j, r0 + k): v
                                     for k, row in enumerate(khung['valueRanges'][0].get('values', []))
                                     for j, v in enumerate(row) if isinstance(v, str) and v.startswith('=')}
                # mục 9(g): ghi chú đổi tier ở cột A (ghim theo khối, nối lịch sử) – đọc kèm để không ghi đè
                gc = G.goi(tok, 'GET', '', params={'ranges': [f"'{cf['tab']}'!A2:A{GHI_CHU_DEN}", f"'{cf['tab']}'!C1"],
                                                   'fields': 'sheets.data(startRow,startColumn,rowData.values.note)'})
                block['ghi_chu_cot_a'] = {f'{"ABC"[d.get("startColumn", 0)]}{d.get("startRow", 0) + 1 + k}': v['note']
                                          for d in gc['sheets'][0].get('data', [])
                                          for k, row in enumerate(d.get('rowData', []))
                                          for v in row.get('values', [])[:1] if v.get('note')}
                rule = b1['sheets'][0]['data'][0]['rowData'][0]['values'][0].get('dataValidation')
                if rule:
                    block['dataValidation'] = rule
            out.append(block)
    return out


def thieu(before, giai):
    """Mã giải mà bản đọc chưa có khung kèm công thức (A5) – cần đọc bổ sung."""
    from rules.cong_chan import _range
    out = []
    for ma in giai:
        tab = GIAI[ma]['tab']
        if not any(_range(b)[0] == tab and 'A5' in (b.get('formulas') or {}) for b in before):
            out.append(ma)
    return out


def bo_sung(before, giai):
    """chay.py / chot.py: bản đọc thiếu khung hoặc dải → tự đọc bổ sung bằng khóa service account (chỉ GET).
    Không có khóa → giữ nguyên (cổng chặn sẽ báo C17.8 rõ vùng thiếu)."""
    import os
    can = thieu(before, giai)
    if not can or not (os.environ.get('GOOGLE_SHEETS_SA_B64') or os.environ.get('GOOGLE_SA_JSON')):
        return before
    tok, _ = G.lay_token()
    print(f'Bản đọc thiếu khung/dải {",".join(can)} → đọc bổ sung theo hien_thi.vung_doc', file=sys.stderr)
    return before + doc(tok, can)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--giai', required=True)
    ap.add_argument('--ra', type=Path, required=True)
    a = ap.parse_args()
    tok, _ = G.lay_token()
    out = doc(tok, a.giai.split(','))
    a.ra.write_text(json.dumps(out, ensure_ascii=False), encoding='utf-8')
    print(f'{len(out)} vùng → {a.ra}')


if __name__ == '__main__':
    main()
