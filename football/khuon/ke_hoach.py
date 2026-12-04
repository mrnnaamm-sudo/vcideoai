"""So từng ô với bản đọc Sheet và áp kế hoạch trên bản sao để audit."""
import re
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


def j1_labels(source):
    """Đổi các nhãn ở nhánh số, giữ nguyên nhánh xem dữ liệu lịch sử."""
    out={}
    out['A2']=source['A2'].replace('Mẫu 10 trận J1 gần nhất','Mẫu 10 trận gần nhất (VĐQG + cúp châu lục)',1)
    out['A3']=re.sub(r'(?<=;")[^"]+(?=";IF)', 'Tier theo mục 8 • A/B: đủ điều kiện xét Ưu tiên/TOP • C+: mô phỏng ½R • C: không vào',source['A3'],count=1)
    out['I3']=source['I3'].replace('Mẫu chốt 27/11/2026','Chốt giá và đội hình 20 phút trước giờ đá',1)
    out['L1']='PHONG ĐỘ 10 TRẬN GẦN NHẤT (VĐQG + cúp châu lục) • TB VÀ THÀNH TÍCH ĐÚNG SÂN CUỐI MỖI ĐỘI'
    out['L3']='FotMob nguồn chính, dùng trang công khai khi API trả 401/lỗi • Tin lực lượng bổ sung có ghi nguồn • Odds bàn: Pinnacle • Chốt 20 phút trước giờ đá'
    front,sep,archive=source['A5'].partition(';IF(IF(ISNUMBER($B$1);$B$1;DATEVALUE($B$1))=46348;')
    if not sep:
        raise ValueError('Công thức A5 đã đổi, cần đối chiếu lại với bản đang dùng')
    front=front.replace('A: lợi thế lớn • B: lợi thế vừa • C: tham khảo (không vào) • Kèo thẻ chỉ lên B khi mẫu đội và trọng tài cùng chiều',
                        'Tier theo mục 8 • C+: ½R mô phỏng • J1 dùng chấp góc FT ở dòng thứ 5')
    front=front.replace('MAKEARRAY(1;8;LAMBDA(r;c;""));HSTACK("Nhóm (1R/kèo)"',
                        'HSTACK("BẢNG RR THEO NHÓM";MAKEARRAY(1;7;LAMBDA(r;c;"")));HSTACK("Nhóm (1R/kèo)"')
    rule='ff("Tier C (trừ thẻ)";($AW$150:$AW$399="C")*NOT(REGEXMATCH(keo;"(?i)thẻ")))'
    if rule not in front:
        raise ValueError('Không tìm thấy nhóm Tier C ở A5')
    front=front.replace(rule.replace('Tier C','Tier C+').replace('="C"','="C+"')+';'+rule,rule)
    front=front.replace(rule,rule.replace('Tier C','Tier C+').replace('="C"','="C+"')+';'+rule,1)
    start=front.index('FILTER(HSTACK(',front.index('2 KÈO / HƯỚNG ƯU TIÊN MỖI TRẬN'))
    end=front.index(';MAKEARRAY(',start)
    front=front[:start]+'IFNA('+front[start:end]+';HSTACK("Không có kèo Ưu tiên";MAKEARRAY(1;7;LAMBDA(r;c;""))))'+front[end:]
    out['A5']=front+sep+archive
    out['L5']=source['L5'].replace('"Ảnh hưởng kèo thẻ"','"Ghi chú thị trường"')
    return out


def j1_format_requests():
    """Định dạng ô tràn A5:H và giữ độ chính xác giá nguồn."""
    navy={'red':0.0784,'green':0.1569,'blue':0.2471}
    white={'red':1,'green':1,'blue':1}
    expr='=REGEXMATCH(TO_TEXT($A5);"^(★ KÈO ƯU TIÊN MỖI KHUNG GIỜ|KẾT QUẢ CÁC TRẬN|BẢNG RR THEO NHÓM)")'
    def cf(formula,col0,col1,bg,fg):
        return {'addConditionalFormatRule':{'index':0,'rule':{
            'ranges':[{'sheetId':207,'startRowIndex':4,'endRowIndex':399,
                       'startColumnIndex':col0,'endColumnIndex':col1}],
            'booleanRule':{'condition':{'type':'CUSTOM_FORMULA','values':[{'userEnteredValue':formula}]},
                           'format':{'backgroundColor':bg,'textFormat':{'foregroundColor':fg,'bold':True}}}}}}
    return [cf(expr,0,8,navy,white),
            cf('=REGEXMATCH(TO_TEXT(B5);"^TOP 1($| )")',1,2,{'red':0.70,'green':0.14,'blue':0.10},white),
            cf('=REGEXMATCH(TO_TEXT(B5);"^TOP 2($| )")',1,2,{'red':0.99,'green':0.66,'blue':0.27},navy),
            cf('=REGEXMATCH(TO_TEXT(G5);"^(★ )?TOP 1($| )")',6,7,{'red':0.70,'green':0.14,'blue':0.10},white),
            cf('=REGEXMATCH(TO_TEXT(G5);"^(★ )?TOP 2($| )")',6,7,{'red':0.99,'green':0.66,'blue':0.27},navy)]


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
