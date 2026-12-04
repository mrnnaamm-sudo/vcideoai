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

SHEET_ID = '1tsZy2D0UZ3xv0nt0xKVtpeFOLX1sNcVbAUgBjNY6ibE'   # "Make money online"
SCOPE = 'https://www.googleapis.com/auth/spreadsheets'
API = 'https://sheets.googleapis.com/v4/spreadsheets/'
LO = 500   # số ô mỗi lô values:batchUpdate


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


def tach_o(tab, cell):
    m = re.match(r"^(?:'?(.+?)'?!)?([A-Z]+[0-9]+)$", cell.strip())
    if not m:
        sys.exit(f'Ô không hợp lệ: {cell}')
    return (m[1] or tab), m[2]


def doc_ke_hoach(paths):
    values, requests, notes = {}, [], []
    for p in paths:
        d = json.load(open(p))
        if isinstance(d, dict):
            tab = d.get('tab')
            for c in d.get('changes', []):
                if c.get('value') is None:
                    continue
                t, o = tach_o(c.get('tab', tab), c['cell'])
                values[(t, o)] = c['value']
            requests += d.get('batch_update_requests', []) or []
        else:
            for c in d:
                if c.get('requests'):
                    requests += c['requests']
                elif c.get('field') == 'note':
                    notes.append((c['tab'], c['cell'], c['value']))
                elif c.get('value') is not None:
                    values[tach_o(c.get('tab'), c['cell'])] = c['value']
    return values, requests, notes


def a1_ve_chiso(o):
    m = re.match(r'([A-Z]+)([0-9]+)', o)
    col = 0
    for ch in m[1]:
        col = col * 26 + ord(ch) - 64
    return int(m[2]) - 1, col - 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ke_hoach', nargs='+')
    ap.add_argument('--thuc-hien', action='store_true', help='ghi thật (mặc định chỉ chạy thử)')
    ap.add_argument('--raw', action='store_true', help='valueInputOption RAW thay vì USER_ENTERED')
    ap.add_argument('--doc-lai', help='lưu JSON đọc lại các ô đã ghi')
    a = ap.parse_args()

    values, requests, notes = doc_ke_hoach(a.ke_hoach)
    tabs = sorted({t for t, _ in values} | {t for t, _, _ in notes})
    print(f'Ô giá trị: {len(values)} | requests batchUpdate: {len(requests)} | ghi chú: {len(notes)} | tab: {tabs}')
    if None in tabs:
        sys.exit('Có ô thiếu tên tab.')
    if not a.thuc_hien:
        print('CHẠY THỬ – chưa ghi. Thêm --thuc-hien để ghi thật.')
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

    items = [{'range': f"'{t}'!{o}", 'values': [[v]]} for (t, o), v in values.items()]
    for i in range(0, len(items), LO):
        goi(token, 'POST', '/values:batchUpdate',
            {'valueInputOption': 'RAW' if a.raw else 'USER_ENTERED', 'data': items[i:i + LO]})
        print(f'  đã ghi ô {i + 1}–{min(i + LO, len(items))}')
    for i in range(0, len(requests), 50):
        goi(token, 'POST', ':batchUpdate', {'requests': requests[i:i + 50]})
        print(f'  đã gửi requests {i + 1}–{min(i + 50, len(requests))}')

    if a.doc_lai and items:
        out = {}
        rngs = [it['range'] for it in items]
        for i in range(0, len(rngs), LO):
            part = rngs[i:i + LO]
            v = goi(token, 'GET', '/values:batchGet', params={'ranges': part, 'valueRenderOption': 'FORMATTED_VALUE'})
            f = goi(token, 'GET', '/values:batchGet', params={'ranges': part, 'valueRenderOption': 'FORMULA'})
            for rv, rf in zip(v.get('valueRanges', []), f.get('valueRanges', [])):
                out[rv['range']] = {'value': (rv.get('values') or [['']])[0][0],
                                    'formula': (rf.get('values') or [['']])[0][0]}
        json.dump(out, open(a.doc_lai, 'w'), ensure_ascii=False, indent=1)
        print('Đã đọc lại', len(out), 'ô →', a.doc_lai)
    print('XONG.')


if __name__ == '__main__':
    main()
