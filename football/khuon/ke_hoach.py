"""So từng ô với bản đọc Sheet và áp kế hoạch trên bản sao để audit."""
import re
from khuon.dinh_danh import HET_KEO
from decimal import Decimal, InvalidOperation


def coord(cell):
    m=re.fullmatch(r'([A-Z]+)([1-9]\d*)',cell)
    if not m:
        raise ValueError(f'Địa chỉ A1 không hợp lệ: {cell}')
    col=0
    for char in m[1]:
        col=26*col+ord(char)-64
    return col,int(m[2])


def addr(col,row):
    label=''
    while col:
        col,offset=divmod(col-1,26)
        label=chr(65+offset)+label
    return f'{label}{row}'


def grid(block):
    first,_,last=block['range'].rsplit('!',1)[-1].partition(':')
    last=last or first
    c0,r0=coord(first); c1,r1=coord(last)
    rows=block.get('values') or []
    out={}
    for row in range(r0,r1+1):
        line=rows[row-r0] if row-r0<len(rows) else []
        for col in range(c0,c1+1):
            v=line[col-c0] if col-c0<len(line) else ''
            out[addr(col,row)]='' if v is None else v
    return out


def equal_cell(old,new):
    if old==new:
        return True
    if any(isinstance(v,(int,float)) and not isinstance(v,bool) for v in (old,new)):
        try:
            return Decimal(str(old).replace(',','.'))==Decimal(str(new).replace(',','.'))
        except InvalidOperation:
            return False
    return False


def changes(before,after):
    outside=after.keys()-before.keys()
    if outside:
        raise ValueError(f'Ô ngoài phạm vi bản đọc: {sorted(outside)}')
    return [{'cell':cell,'value':v} for cell,v in after.items() if not equal_cell(before[cell],v)]


def simulate(before,plan):
    merged=dict(before)
    seen=set()
    for change in plan:
        cell,value=change['cell'],change['value']
        if cell not in before or cell in seen or value is None:
            raise ValueError(f'Kế hoạch không hợp lệ ở {cell}')
        merged[cell]=value
        seen.add(cell)
    return merged


def _doi_so(bieu_thuc, ham):
    """Tách đối số cấp ngoài cùng, giữ nguyên công thức và chuỗi bên trong."""
    if not bieu_thuc.startswith(ham+'(') or not bieu_thuc.endswith(')'):
        raise ValueError(f'Cần công thức {ham} để tạo nhánh hiển thị')
    body = bieu_thuc[len(ham)+1:-1]
    parts = []
    start = depth = 0
    for token in re.finditer(r'"(?:[^"]|"")*"|[();{}]', body):
        char = token[0]
        if char in ('(', '{'):
            depth += 1
        elif char in (')', '}'):
            depth -= 1
        elif char == ';' and depth == 0:
            parts.append(body[start:token.start()])
            start = token.end()
    return [*parts, body[start:]]


def _a5_hien_thi(nhanh, cot, *, nhan_tier):
    ngay = cot['ngay']
    end, = set(re.findall(rf'\${ngay}\$150:\${ngay}\$(\d+)', nhanh))
    nhanh = re.sub(rf'(\$[A-Z]+\$150:\$[A-Z]+\$){end}\b', r'\g<1>'+str(HET_KEO), nhanh)
    nhan_cu = ('A: lợi thế lớn • B: lợi thế vừa • C: tham khảo (không vào) • '
               'Kèo thẻ chỉ lên B khi mẫu đội và trọng tài cùng chiều')
    nhanh = nhanh.replace(nhan_cu, nhan_tier)
    khoang_trong = 'MAKEARRAY(1;8;LAMBDA(r;c;""))'
    rr = khoang_trong+';HSTACK("Nhóm (1R/kèo)"'
    if '"BẢNG RR THEO NHÓM"' not in nhanh:
        if rr not in nhanh:
            raise ValueError('Không tìm thấy tiêu đề nhóm RR ở A5')
        nhanh = nhanh.replace(rr, khoang_trong+';HSTACK("BẢNG RR THEO NHÓM";'
                              'MAKEARRAY(1;7;LAMBDA(r;c;"")));HSTACK("Nhóm (1R/kèo)"', 1)
    tier = cot['tier']
    c = f'ff("Tier C (trừ thẻ)";(${tier}$150:${tier}${HET_KEO}="C")*NOT(REGEXMATCH(keo;"(?i)thẻ")))'
    if c not in nhanh:
        raise ValueError('Không tìm thấy nhóm Tier C ở A5')
    c_plus = c.replace('Tier C', 'Tier C+').replace('="C"', '="C+"')
    nhanh = nhanh.replace(c_plus+';'+c, c).replace(c, c_plus+';'+c, 1)

    ten, selector, stack = _doi_so(nhanh, 'LET')
    rows = _doi_so(stack, 'VSTACK')
    i = next(i+2 for i,row in enumerate(rows) if row.startswith('HSTACK("2 KÈO / HƯỚNG ƯU TIÊN MỖI TRẬN'))
    loc = _doi_so(rows[i], 'IFNA')[0] if rows[i].startswith('IFNA(') else rows[i]
    rows[i] = f'IFNA({loc};HSTACK("Không có kèo Ưu tiên";MAKEARRAY(1;7;LAMBDA(r;c;""))))'
    return f'LET({ten};{selector};VSTACK('+';'.join(rows)+'))'


def _chuoi(value):
    return '"'+value.replace('"', '""')+'"'


def _nhanh_ngay(cu, moi, serial):
    expr = cu[1:] if cu.startswith('=') else _chuoi(cu)
    chon = f'IF(ISNUMBER($B$1);$B$1;IFERROR(DATEVALUE($B$1);0))={serial}'
    if expr.startswith(f'IF({chon};'):
        _, _, expr = _doi_so(expr, 'IF')
    return f'=IF({chon};{moi};{expr})'


def _l5_hien_thi(source, cot, vung_phong_do, vung_trong_tai, serial):
    first = cot['khoi']
    form_end = cot['het_phong_do']
    ref_end = cot['het_trong_tai']
    next_col = addr(coord(first+'1')[0]+1, 1)[:-1]
    form_width = coord(form_end+'1')[0]-coord(first+'1')[0]
    ref_width = coord(ref_end+'1')[0]-coord(first+'1')[0]
    def blank(width):
        return f'MAKEARRAY(1;{width};LAMBDA(r;c;""))'
    def loc(end, vung, width):
        start, stop = vung
        data = f'${next_col}${start}:${end}${stop}'
        dates = f'${first}${start}:${first}${stop}'
        return (f'IFNA(FILTER(ARRAYFORMULA(IF({data}="";"";{data}));'
                f'{dates}={serial});{blank(width)})')

    headers = [source[addr(col,4)] for col in range(12,12+form_width)]
    headers = [_doi_so(value[1:], 'IF')[1] if value.startswith('=IF(') else _chuoi(value)
               for value in headers]
    ref_title = re.search(r'"TRỌNG TÀI CÁC TRẬN[^"]*"', source['L5'])[0]
    ref_headers = re.search(r'HSTACK\("Trận";"Trọng tài"(?:;"[^"]*")*', source['L5'])[0]
    form = loc(form_end, vung_phong_do, form_width)
    refs = loc(ref_end, vung_trong_tai, ref_width)
    return (f'LET(trongtai;{refs};VSTACK(HSTACK('+';'.join(headers)+f');{form};{blank(form_width)};'
            f'HSTACK({ref_title};{blank(form_width-1)});{ref_headers};{blank(form_width-ref_width)});'
            f'HSTACK(trongtai;MAKEARRAY(ROWS(trongtai);{form_width-ref_width};LAMBDA(r;c;"")))))')


def hien_thi_labels(ma, source, *, ngay, vung_phong_do, vung_trong_tai):
    """Thêm nhánh hiển thị đúng ngày, dùng nguyên công thức đã đọc cho ngày khác."""
    from datetime import date
    from khuon.giai import CHOT_TEXT, GIAI, NGUON_TEXT

    cf = GIAI[ma]
    slots = cf['hien_thi']
    serial = (ngay-date(1899,12,30)).days
    _, nhanh, _ = _doi_so(source['A5'][1:], 'IF')
    var, _, stack = _doi_so(nhanh, 'LET')
    nhan_tier = 'Tier theo mục 8 • A/B: xét Ưu tiên/TOP • C+: ½R mô phỏng • C: không vào'
    a5 = _a5_hien_thi(f'LET({var};{serial};{stack})', cf['cot'], nhan_tier=nhan_tier)
    title_cu = source[slots['ten_mau']]
    title = _doi_so(title_cu[1:], 'IF')[1] if title_cu.startswith('=IF(') else _chuoi(title_cu)
    if 'VĐQG + cúp châu lục' not in title:
        title += '&" • VĐQG + cúp châu lục"'
    if ma=='J1':
        title = _chuoi('PHONG ĐỘ 10 TRẬN GẦN NHẤT (VĐQG + cúp châu lục) • '
                       'TB VÀ THÀNH TÍCH ĐÚNG SÂN CUỐI MỖI ĐỘI')
    chot = _chuoi(NGUON_TEXT+' • '+CHOT_TEXT if slots['chot']==slots['nguon'] else CHOT_TEXT)
    branches = {slots['chot']:chot, slots['ten_mau']:title, 'A5':a5,
                'L5':_l5_hien_thi(source, cf['cot'], vung_phong_do, vung_trong_tai, serial)}
    if ma=='J1':
        branches.update(A2=_chuoi('Mẫu 10 trận gần nhất (VĐQG + cúp châu lục)'),
                        A3=_chuoi(nhan_tier), L3=_chuoi(NGUON_TEXT))
        branches['L5'] = branches['L5'].replace('"Ảnh hưởng kèo thẻ"', '"Ghi chú thị trường"')
    return {cell:_nhanh_ngay(source[cell], value, serial) for cell,value in branches.items()}


def hien_thi_format_requests(ma):
    """Định dạng tiêu đề các khối và TOP theo sheetId của giải."""
    from khuon.giai import GIAI

    sheet_id = GIAI[ma]['sheet']
    navy={'red':0.0784,'green':0.1569,'blue':0.2471}
    white={'red':1,'green':1,'blue':1}
    expr='=REGEXMATCH(TO_TEXT($A5);"^(★ KÈO ƯU TIÊN MỖI KHUNG GIỜ|KẾT QUẢ CÁC TRẬN|BẢNG RR THEO NHÓM)")'
    def cf(formula,col0,col1,bg,fg):
        return {'addConditionalFormatRule':{'index':0,'rule':{
            'ranges':[{'sheetId':sheet_id,'startRowIndex':4,'endRowIndex':399,
                       'startColumnIndex':col0,'endColumnIndex':col1}],
            'booleanRule':{'condition':{'type':'CUSTOM_FORMULA','values':[{'userEnteredValue':formula}]},
                           'format':{'backgroundColor':bg,'textFormat':{'foregroundColor':fg,'bold':True}}}}}}
    return [cf(expr,0,8,navy,white),
            cf('=REGEXMATCH(TO_TEXT(B5);"^TOP 1($| )")',1,2,{'red':0.70,'green':0.14,'blue':0.10},white),
            cf('=REGEXMATCH(TO_TEXT(B5);"^TOP 2($| )")',1,2,{'red':0.99,'green':0.66,'blue':0.27},navy),
            cf('=REGEXMATCH(TO_TEXT(G5);"^(★ )?TOP 1($| )")',6,7,{'red':0.70,'green':0.14,'blue':0.10},white),
            cf('=REGEXMATCH(TO_TEXT(G5);"^(★ )?TOP 2($| )")',6,7,{'red':0.99,'green':0.66,'blue':0.27},navy)]


def b1_validation_request(ma, rule, ngay):
    """Giữ các mục dropdown hiện có theo thứ tự và thêm ngày nếu còn thiếu."""
    from khuon.giai import GIAI

    day = {'userEnteredValue':ngay.strftime('%d/%m/%Y')}
    condition = rule['condition']
    if condition['type']!='ONE_OF_LIST':
        raise ValueError(f'{ma}!B1 cần danh sách ngày từ Sheet')
    values = condition['values']
    condition = dict(condition, values=values if day in values else [*values, day])
    return {'setDataValidation':{
        'range':{'sheetId':GIAI[ma]['sheet'],'startRowIndex':0,'endRowIndex':1,
                 'startColumnIndex':1,'endColumnIndex':2},
        'rule':dict(rule, condition=condition, strict=True)}}


def tach_o(cell, tab=None):
    if not isinstance(cell, str):
        raise ValueError('Địa chỉ ô phải là chuỗi')
    if '!' in cell:
        tab, cell = cell.rsplit('!',1)
        if tab.startswith("'") and tab.endswith("'"):
            tab = tab[1:-1].replace("''","'")
    if not isinstance(tab,str) or not tab.strip():
        raise ValueError(f'Ô {cell} thiếu tên tab')
    coord(cell)
    return tab, cell


def dia_chi(tab, cell):
    return "'" + tab.replace("'","''") + "'!" + cell


def o_gia_tri(plan):
    """Chuẩn hóa kế hoạch giá trị, giữ ô xóa ('') và bỏ ô null."""
    tab = None
    if isinstance(plan,dict) and {'tab','changes'} <= plan.keys():
        tab, plan = plan['tab'], plan['changes']
        if not isinstance(tab,str) or not tab.strip():
            raise ValueError('Tên tab của kế hoạch không hợp lệ')
    if not isinstance(plan,list):
        raise ValueError('Kế hoạch cần là danh sách ô/vùng hoặc {tab, changes}')
    seen = set()
    for entry in plan:
        if not isinstance(entry,dict):
            raise ValueError('Phần tử kế hoạch phải là đối tượng')
        if 'requests' in entry and set(entry)=={'requests'}:
            continue
        if entry.get('field')=='note':
            continue   # ghi chú ô (mục 9(g)) không phải giá trị ô; trình ghi xử lý riêng
        if 'range' in entry and 'values' in entry and 'cell' not in entry:
            area = entry['range']
            if not isinstance(area,str):
                raise ValueError('range phải là chuỗi A1')
            start, sep, end = area.rpartition(':')
            t, first = tach_o(start if sep else end, tab)
            c0,r0 = coord(first)
            c1,r1 = coord(end) if sep else (c0,r0)
            values = entry['values']
            if (c1<c0 or r1<r0 or not isinstance(values,list) or len(values)!=r1-r0+1
                    or any(not isinstance(row,list) or len(row)!=c1-c0+1 for row in values)):
                raise ValueError(f'{area}: kích thước values khác phạm vi ghi')
            entries = ((t,addr(c,r),v) for r,row in enumerate(values,r0) for c,v in enumerate(row,c0))
        elif 'cell' in entry and 'value' in entry and 'range' not in entry:
            t, cell = tach_o(entry['cell'],entry.get('tab',tab))
            entries = [(t,cell,entry['value'])]
        else:
            raise ValueError('Phần tử kế hoạch cần {cell, value} hoặc {range, values}')
        for t,cell,value in entries:
            if value is None:
                continue
            if not isinstance(value,(str,int,float,bool)):
                raise ValueError(f'{dia_chi(t,cell)}: giá trị ô không hợp lệ')
            if (t,cell) in seen:
                raise ValueError(f'{dia_chi(t,cell)}: địa chỉ ghi trùng')
            seen.add((t,cell))
            yield t,cell,value


def ke_hoach_o(plan):
    return [dict(cell=dia_chi(t,c),value=v) for t,c,v in o_gia_tri(plan)]


def requests_ke_hoach(plan):
    """Lấy các yêu cầu batchUpdate kèm danh sách ô."""
    requests = []
    if isinstance(plan, list):
        for entry in plan:
            if isinstance(entry, dict) and set(entry)=={'requests'}:
                batch = entry['requests']
                if not isinstance(batch, list) or not batch or not all(isinstance(r, dict) and r for r in batch):
                    raise ValueError('requests phải là danh sách đối tượng')
                requests.extend(batch)
    return requests
