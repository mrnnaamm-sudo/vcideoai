#!/usr/bin/env python3
"""Ghi kế hoạch {cell, value} lên Google Sheet bằng service account (cho luồng 03).

Khóa: biến môi trường GOOGLE_SHEETS_SA_B64 (base64 của JSON khóa service account, cách chuẩn của dự án)
hoặc GOOGLE_SA_JSON = đường dẫn tệp JSON khóa / chính nội dung JSON. Không lưu khóa vào kho mã, không in khóa ra màn hình.
Service account phải được chia sẻ quyền Editor trên Sheet.

Kế hoạch nhận được (một hoặc nhiều tệp):
  1) {"tab": "...", "changes": [{"cell": "AV200", "value": ...}, ...],
      "batch_update_requests": [...]}            (tùy chọn requests)
  2) [{"tab": "...", "cell": "A1", "value": ..., "field": "note", "requests": [...]}, ...]
     - phần tử có "requests" → gửi nguyên requests qua spreadsheets.batchUpdate
       (ghi chú A1 + siêu dữ liệu quy_chuan_a1);
     - phần tử field == "note" mà không có requests → ghi ghi chú ô.
  3) [{"range": "'Tab'!A1:B1", "values": [[1, 2]]}] được tách thành từng ô.
  Ô có tab riêng dạng "'Tab'!AV200" được tôn trọng. value "" = xóa ô; null = bỏ qua.

Mặc định CHẠY THỬ (chỉ in tóm tắt). Thêm --thuc-hien để ghi thật.
--doc-lai <tệp>: sau khi ghi, đọc lại đúng các ô đã ghi (giá trị hiển thị và công thức)
và lưu JSON {cell: {"value": ..., "formula": ...}} để đối chiếu.
Ví dụ:
  python3 football/tools/ghi_sheet_sa.py   # GOOGLE_SHEETS_SA_B64 đã có trong môi trường \
     /mnt/project-files/j1_04-06-12/sua_gop/ke_hoach_ghi_gop_J1_04-06.json --thuc-hien \
     --doc-lai /tmp/doc_lai.json
"""
import argparse, base64, json, os, re, sys, time, urllib.parse, urllib.request

from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from khuon.ke_hoach import dia_chi, o_gia_tri, tach_o

SHEET_ID = '1tsZy2D0UZ3xv0nt0xKVtpeFOLX1sNcVbAUgBjNY6ibE'   # "Make money online"
SCOPE = 'https://www.googleapis.com/auth/spreadsheets'
API = 'https://sheets.googleapis.com/v4/spreadsheets/'
LO = 500   # số ô mỗi lô values:batchUpdate
GIOI_HAN_URL_DOC = 7800
DUONG_DAN_DOC = '/values:batchGet'
KIEU_DOC = {'value': 'FORMATTED_VALUE', 'formula': 'FORMULA'}


def _b64(b):
    return base64.urlsafe_b64encode(b).rstrip(b'=').decode()


def lay_token():
    raw = os.environ.get('GOOGLE_SA_JSON', '').strip()
    b64 = os.environ.get('GOOGLE_SHEETS_SA_B64', '').strip()
    if not raw and b64:   # khóa dạng base64 → giải mã trong bộ nhớ, không ghi ra đĩa
        raw = base64.b64decode(b64).decode()
    if not raw:
        sys.exit('Thiếu khóa: đặt GOOGLE_SHEETS_SA_B64 (base64 của JSON khóa) hoặc GOOGLE_SA_JSON (đường dẫn/nội dung JSON).')
    if not raw.startswith('{'):
        raw = open(os.path.expanduser(raw)).read()
    sa = json.loads(raw)
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import padding
    now = int(time.time())
    head = _b64(json.dumps({'alg': 'RS256', 'typ': 'JWT'}).encode())
    body = _b64(json.dumps({'iss': sa['client_email'], 'scope': SCOPE, 'aud': sa['token_uri'],
                            'iat': now, 'exp': now + 3600}).encode())
    key = serialization.load_pem_private_key(sa['private_key'].encode(), password=None)
    sig = _b64(key.sign(f'{head}.{body}'.encode(), padding.PKCS1v15(), hashes.SHA256()))
    data = urllib.parse.urlencode({'grant_type': 'urn:ietf:params:oauth:grant-type:jwt-bearer',
                                   'assertion': f'{head}.{body}.{sig}'}).encode()
    with urllib.request.urlopen(urllib.request.Request(sa['token_uri'], data=data), timeout=30) as r:
        return json.load(r)['access_token'], sa['client_email']


def goi(token, method, path, body=None, params=None):
    url = API + SHEET_ID + path + ('?' + urllib.parse.urlencode(params, doseq=True) if params else '')
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method,
                                 headers={'Authorization': 'Bearer ' + token, 'Content-Type': 'application/json'})
    for lan in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            msg = e.read().decode(errors='ignore')[:500]
            if e.code in (429, 500, 503) and lan < 3:
                time.sleep(5 * (lan + 1)); continue
            sys.exit(f'Lỗi Sheets API {e.code} {path}: {msg}')


def doc_ke_hoach(paths,*,cho_phep_rong=False):
    values, requests, notes = {}, [], {}
    for p in paths:
        try:
            before=len(values)+len(requests)+len(notes)
            with open(p,encoding='utf-8') as f:
                data = json.load(f)
            if isinstance(data,dict):
                if set(data)-{'tab','changes','batch_update_requests','ghi_chu','ranges'}:
                    raise ValueError('Trường kế hoạch không hợp lệ')
                batch = data.get('batch_update_requests',[])
                if not isinstance(batch,list) or not all(isinstance(r,dict) and r for r in batch):
                    raise ValueError('batch_update_requests phải là danh sách đối tượng')
                requests.extend(batch)
                entries = o_gia_tri(data)
            elif isinstance(data,list):
                normal = []
                for entry in data:
                    if isinstance(entry,dict) and 'requests' in entry:
                        batch = entry['requests']
                        if not isinstance(batch,list) or not batch or not all(isinstance(r,dict) and r for r in batch):
                            raise ValueError('requests phải là danh sách đối tượng')
                        requests.extend(batch)
                    elif isinstance(entry,dict) and entry.get('field')=='note':
                        t,c = tach_o(entry['cell'],entry.get('tab'))
                        if (t,c) in notes or (t,c) in values or not isinstance(entry.get('value'),str):
                            raise ValueError(f'{dia_chi(t,c)}: ghi chú trùng hoặc không hợp lệ')
                        notes[t,c] = entry['value']
                    else:
                        normal.append(entry)
                entries = o_gia_tri(normal)
            else:
                raise ValueError('Cấu trúc kế hoạch không hợp lệ')
            for t,c,v in entries:
                if (t,c) in values or (t,c) in notes:
                    raise ValueError(f'{dia_chi(t,c)}: địa chỉ ghi trùng')
                values[t,c] = v
            if not cho_phep_rong and len(values)+len(requests)+len(notes)==before:
                raise ValueError('Kế hoạch rỗng. Dùng --cho-phep-rong nếu chủ ý.')
        except (ValueError, OSError, KeyError, TypeError) as exc:
            raise ValueError(f'{p}: {exc}') from exc
    return values, requests, [(t,c,v) for (t,c),v in notes.items()]


def a1_ve_chiso(o):
    m = re.match(r'([A-Z]+)([0-9]+)', o)
    col = 0
    for ch in m[1]:
        col = col * 26 + ord(ch) - 64
    return int(m[2]) - 1, col - 1


def chia_lo_doc(ranges):
    # Mỗi ranges lặp lại thành một tham số, tính cả phần trăm mã hóa UTF-8.
    base = len(API + SHEET_ID + DUONG_DAN_DOC + '?')
    base += max(len(urllib.parse.urlencode({'valueRenderOption': kieu})) for kieu in KIEU_DOC.values())
    part, size = [], base
    for cell in ranges:
        added = 1 + len(urllib.parse.urlencode({'ranges': cell}))
        if base + added > GIOI_HAN_URL_DOC:
            raise ValueError(f'Địa chỉ ô vượt giới hạn URL đọc lại: {cell}')
        if len(part) == LO or size + added > GIOI_HAN_URL_DOC:
            yield part
            part, size = [], base
        part.append(cell)
        size += added
    if part:
        yield part


def doc_lai(token, ranges):
    out = {}
    for part in chia_lo_doc(ranges):
        readings = {}
        for key, kieu in KIEU_DOC.items():
            result = goi(token, 'GET', DUONG_DAN_DOC, params={'ranges': part, 'valueRenderOption': kieu})
            blocks = result.get('valueRanges', [])
            if len(blocks) != len(part):
                raise ValueError(f'Đọc lại {kieu}: nhận {len(blocks)} vùng, cần {len(part)}')
            readings[key] = blocks
        for rv, rf in zip(readings['value'], readings['formula']):
            values = rv.get('values') or [[]]
            formulas = rf.get('values') or [[]]
            out[rv['range']] = {'value': (values[0] or [''])[0],
                                'formula': (formulas[0] or [''])[0]}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ke_hoach', nargs='+')
    ap.add_argument('--thuc-hien', action='store_true', help='ghi thật (mặc định chỉ chạy thử)')
    ap.add_argument('--raw', action='store_true', help='valueInputOption RAW thay vì USER_ENTERED')
    ap.add_argument('--doc-lai', help='lưu JSON đọc lại các ô đã ghi')
    ap.add_argument('--cho-phep-rong',action='store_true',help='chấp nhận kế hoạch 0 ô')
    a = ap.parse_args()

    try:
        values, requests, notes = doc_ke_hoach(a.ke_hoach,cho_phep_rong=a.cho_phep_rong)
    except ValueError as exc:
        ap.exit(1,f'LỖI: {exc}\n')
    tabs = sorted({t for t, _ in values} | {t for t, _, _ in notes})
    print(f'Ô giá trị: {len(values)} | requests batchUpdate: {len(requests)} | ghi chú: {len(notes)} | tab: {tabs}')
    if not a.thuc_hien:
        print('CHẠY THỬ – chưa ghi. Thêm --thuc-hien để ghi thật.')
        return
    if not (values or requests or notes):
        return

    token, email = lay_token()
    print('Service account:', email)
    if notes:
        meta = goi(token, 'GET', '', params={'fields': 'sheets.properties(sheetId,title)'})
        ids = {s['properties']['title']: s['properties']['sheetId'] for s in meta['sheets']}
        for t, o, v in notes:
            r, c = a1_ve_chiso(o)
            requests.append({'updateCells': {'start': {'sheetId': ids[t], 'rowIndex': r, 'columnIndex': c},
                                             'rows': [{'values': [{'note': v}]}], 'fields': 'note'}})

    items = [{'range': dia_chi(t,o), 'values': [[v]]} for (t, o), v in values.items()]
    for i in range(0, len(items), LO):
        goi(token, 'POST', '/values:batchUpdate',
            {'valueInputOption': 'RAW' if a.raw else 'USER_ENTERED', 'data': items[i:i + LO]})
        print(f'  đã ghi ô {i + 1}–{min(i + LO, len(items))}')
    for i in range(0, len(requests), 50):
        goi(token, 'POST', ':batchUpdate', {'requests': requests[i:i + 50]})
        print(f'  đã gửi requests {i + 1}–{min(i + 50, len(requests))}')

    if a.doc_lai and items:
        try:
            out = doc_lai(token, (it['range'] for it in items))
        except ValueError as exc:
            ap.exit(1, f'LỖI: {exc}\n')
        with open(a.doc_lai, 'w', encoding='utf-8') as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
        print('Đã đọc lại', len(out), 'ô →', a.doc_lai)
    print('XONG.')


if __name__ == '__main__':
    main()
