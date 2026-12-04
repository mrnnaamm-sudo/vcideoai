"""Kiểm khối trước trận trên bản đọc lại hoặc bản mô phỏng Sheet."""
import re
from collections import Counter

_H2H = re.compile(r'Mục 31: H2H (?:[\d,]+/\d+ \(\d+%\) • cùng sân (?:[\d,]+/\d+ \(\d+%\)|–)|'
                  r'chưa có (?:số liệu (?:góc/thẻ|thị trường) từng trận|dữ liệu nguồn đối đầu)|'
                  r'không có trận đủ điều kiện trong 5 năm|thiếu dữ liệu để xác định cửa/mốc tham chiếu)')
_REASON = re.compile(r'(?:chưa đủ|thiếu) dữ liệu\s*[–-]\s*[^|\n•\s]')

def loi_keo(rows):
    err=[]
    for r,d in rows.items():
        av,ay=d['asy'][3] or '',d['asy'][6] or ''
        h=[_H2H.search(t) for t in (av,ay)]
        if not all(h) or h[0][0]!=h[1][0]:
            err.append(f'{r}: mục 31 thiếu nội dung hoặc AV/AY lệch')
        elif d['asy'][1] in ('',None) and not ('thiếu dữ liệu để xác định' in h[0][0]) and not all(
            'theo mốc tham chiếu' in t[m.start():].split('\n',1)[0].split(' • Đã kiểm quy chuẩn',1)[0] for m,t in zip(h,(av,ay))
        ):
            err.append(f'{r}: mục 31 chờ giá thiếu mốc tham chiếu')
        check=ay.partition('Đã kiểm quy chuẩn: ')[2].split(' • [',1)[0]
        if not re.search(r'(?:^|; )31 (?:✓|thiếu dữ liệu)',check):
            err.append(f'{r}: thiếu trạng thái kiểm mục 31')
        if h[0] and any(t in h[0][0] for t in ('chưa có','thiếu dữ liệu')) and '31 thiếu dữ liệu' not in check:
            err.append(f'{r}: mục 31 chưa đủ dữ liệu nhưng trạng thái kiểm sai')
        if 'Mục 31 (H2H' in av or 'Mục 31 (H2H' in ay:
            err.append(f'{r}: còn H2H định dạng cũ')
        if d['mk']!='hc': continue
        if not re.search(r'(?m)^H2H 5 năm: \d+ trận • ',av):
            err.append(f'{r}: thiếu dòng tóm tắt H2H')
        for m,fields in ((7,('chấn thương','treo giò','nghi ngờ','đội hình')),
                         (23,('nghỉ','kế tiếp','BXH','(a)','(b)','(c)'))):
            block=next((x for x in av.splitlines() if x.startswith(f'Mục {m}: ')),'')
            sections=block.split(' | ')
            if len(sections)!=2 or not all(_REASON.search(x) or all(f in x for f in fields) for x in sections):
                err.append(f'{r}: mục {m} thiếu nội dung hai đội hoặc lý do')
            if _REASON.search(block) and f'{m} thiếu dữ liệu' not in check:
                err.append(f'{r}: mục {m} thiếu dữ liệu nhưng trạng thái kiểm sai')
        bk=d.get('bk') or ''
        sections=bk.split(' | ')
        if len(sections)!=2 or not all(_REASON.search(x) or all(f in x for f in ('tấn công','phòng ngự','tổng')) for x in sections):
            err.append(f'{r}: mục 27 BK thiếu chỉ số hoặc lý do')
        if _REASON.search(bk) and '27 thiếu dữ liệu' not in check:
            err.append(f'{r}: mục 27 thiếu dữ liệu nhưng trạng thái kiểm sai')
    return err

def loi_trong_tai(matches, refs):
    """Mỗi trận có đúng một dòng và nguồn hoặc lý do có thể đối chiếu."""
    counts=Counter()
    for r in refs:
        if len(r)<11 or not all(r[i] for i in (1,2,3,9,10)):
            continue
        label=r[1].split(' • ',1)[-1]
        if r[2].lower() in ('chưa công bố','chưa có','–') and not _REASON.search(r[10]):
            continue
        counts[label]+=1
    return [f'{m}: thiếu dòng trọng tài hoặc lý do (mục 4)' for m in matches if counts[m]!=1]
