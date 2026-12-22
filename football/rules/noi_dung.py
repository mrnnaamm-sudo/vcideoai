"""Kiểm khối trước trận trên bản đọc lại hoặc bản mô phỏng Sheet."""
import re
from collections import Counter
from urllib.parse import urlsplit
from khuon import nguon as NG
from khuon.giai import COT, GIAI, NHAN_TRONG_TAI
from khuon import gon as GON
from khuon.dinh_danh import HET_KEO
from rules import keo_mo_rong as MR


def GON_loi(d):
    """C32.1 không tên nguồn/link trên Sheet; C32.2 ô không vượt giới hạn độ dài (mục 32)."""
    asy=list(d.get('asy') or [])+['']*7
    cells={'AU':asy[2],'AV':asy[3],'AX':asy[5],'AY':asy[6],'BK':d.get('bk'),'BL':d.get('bl')}
    err=[]
    for col,text in cells.items():
        text=str(text or '')
        hit=GON.loi_nguon(text)
        if hit:
            err.append(f'C32.1 {col} còn tên nguồn/link "{hit}" (chỉ ghi dữ liệu chính)')
        cap=GON.GIOI_HAN['AV_hc' if col=='AV' and d.get('mk')=='hc' else col]
        if len(text)>cap:
            err.append(f'C32.2 {col} dài {len(text)} ký tự > {cap} (tinh gọn)')
    return err

_H2H = re.compile(r'Mục 31: H2H (?:[\d,]+/\d+ \(\d+%\) • cùng sân (?:[\d,]+/\d+ \(\d+%\)|–)|'
                  r'chưa có (?:số liệu (?:góc/thẻ|thị trường) từng trận|tỷ số H1 từng trận|dữ liệu nguồn đối đầu)|'
                  r'không có trận đủ điều kiện trong 5 năm|thiếu dữ liệu để xác định cửa/mốc tham chiếu)')
_DEC = r'\d+(?:[,.]\d+)?'
_XG_PAIR = re.compile(rf'xG ghi–lọt ({_DEC})–({_DEC})(?= • |$)')
_XG_AV = re.compile(rf' (\d+)/(?:10|15), xG ghi/lọt ({_DEC})/({_DEC}) – (trộn 50%|dưới 6 trận, chưa trộn)')
_REASON = re.compile(r'(?:chưa đủ|thiếu) dữ liệu\s*[–-]\s*[^|\n•\s]')

def _fotmob(trace, ax):
    url=trace.get('url') or ''
    parsed=urlsplit(url)
    if not all(trace.get(k) for k in ('api','checked_utc')) or not url or url not in ax:
        return False
    if trace.get('source')=='ESPN':
        from khuon.fotmob import match_id
        public=urlsplit(trace.get('public_url') or '')
        return (parsed.scheme=='https' and parsed.hostname=='site.api.espn.com'
                and parsed.path.endswith('/summary') and 'event=' in parsed.query
                and public.scheme=='https' and public.hostname=='www.fotmob.com'
                and match_id(public.geturl()) and len(trace.get('identity') or ())==3
                and public.geturl() in ax and trace['api']=='lỗi FotMob API và trang công khai')
    if parsed.scheme!='https' or parsed.hostname not in ('www.fotmob.com','fotmob.com'):
        return False
    if str(trace['api'])=='200':
        return trace.get('source')=='FotMob API' and parsed.path.startswith('/api/')
    return trace.get('source')=='FotMob trang công khai' and parsed.path.startswith(('/match/','/matches/'))


NS34_TU=46370   # mục 34 bắt buộc ở dòng chấp góc lượt chốt từ ngày 14/12/2026 (số ngày Sheet); trước đó chỉ kiểm khi dòng có hồ sơ ns34


def loi_34(d,anchor):
    """Cổng C34 (mục 34, Nam 13/12): lượt chốt, dòng chấp góc FT – có bước 34 + hồ sơ ns34; điều kiện áp đúng
    (tier A/B có giá, cửa chọn đi chấp góc hoặc được chấp ≤ +1,5 góc, |mốc chấp bàn| ≤ 0,5 khớp dòng chấp bàn); áp thì AY có kịch bản, kèo gỡ, cách đi live."""
    from rules.engine import NS34_MOC, NS34_DUOC
    g=d.get('ns34'); keys=[k for k,_,_ in d.get('steps') or []]; ay=d['asy'][6] or ''
    if g is None and '34' not in keys:
        return ['C34.1 lượt chốt thiếu bước giả định nổ bàn sớm (mục 34)'] if (d.get('odl') or [0])[0]>=NS34_TU else []
    if g is None or '34' not in keys:
        return ['C34.1 lượt chốt thiếu bước 34 hoặc hồ sơ giả định nổ sớm (mục 34)']
    err=[]; hc=g.get('hc_line')
    moc=(anchor or {}).get('odl') or []
    if hc is not None and len(moc)>4 and moc[4] not in ('',None):
        try: v=float(str(moc[4]).replace(',','.'))
        except ValueError: v=None
        if v is not None and abs(v-hc)>1e-9:
            err.append(f'C34.2 mốc chấp bàn trong giả định ({hc:g}) lệch dòng chấp bàn ({moc[4]})')
    ngang=abs(hc)<=NS34_MOC+1e-9 if hc is not None else (g.get('sup') is not None and abs(g['sup'])<=NS34_MOC+1e-9)
    phai=d['t'] in ('A','B') and bool(d['asy'][1]) and (g.get('lc') if g.get('lc') is not None else 99)<=NS34_DUOC+1e-9 and ngang
    if phai!=bool(g.get('ap')):
        err.append(f"C34.2 điều kiện giả định nổ sớm sai: {'phải áp' if phai else 'không được áp'} (tier {d['t']}, mốc góc cửa chọn {g.get('lc')}, chấp bàn {hc})")
    co=all(k in ay for k in ('⚡ GIẢ ĐỊNH NỔ SỚM (mục 34)','gỡ:','live:'))
    if g.get('ap') and not co:
        err.append('C34.3 kết luận thiếu kịch bản nổ sớm, kèo gỡ hoặc cách đi live')
    if not g.get('ap') and 'GIẢ ĐỊNH NỔ SỚM' in ay:
        err.append('C34.3 ghi giả định nổ sớm ở kèo không đủ điều kiện')
    return err


NS34H_DEN=46379  # từ 23/12/2026 mục 34(h) ngừng, thay bằng kèo rung giờ nghỉ (mục 45)
NS34H_TU=46371   # mục 34(h) bắt buộc ở mọi dòng kèo lượt chốt từ ngày 15/12/2026 (số ngày Sheet)


def loi_34h(d):
    """Cổng C34.4–C34.6 (mục 34(h), Nam 14/12): lượt chốt, mọi dòng kèo hc/tot/cor/h1/card/chc – có bước 34h + hồ sơ ns34h;
    điều kiện áp đúng (tier A/B có giá; chấp góc đã áp 34(a)–(g) thì không áp); áp thì AY có kịch bản, kèo gỡ, cách đi live."""
    from rules.engine import NS34H_TT
    if d.get('mk') not in NS34H_TT:
        return []
    g=d.get('ns34h'); keys=[k for k,_,_ in d.get('steps') or []]; ay=d['asy'][6] or ''
    if (d.get('odl') or [0])[0]>=NS34H_DEN:
        return ['C34.6 mục 34(h) đã ngừng từ 23/12/2026 (mục 45), không ghi kèo chết sớm'] if g is not None or '34h' in keys or 'KÈO CHẾT SỚM' in ay else []
    if g is None and '34h' not in keys:
        return ['C34.4 lượt chốt thiếu bước kèo chết sớm (mục 34h)'] if (d.get('odl') or [0])[0]>=NS34H_TU else []
    if '34h' not in keys:
        return ['C34.4 lượt chốt thiếu bước 34h hoặc hồ sơ kèo chết sớm (mục 34h)']
    if g is None:   # chưa có mốc/cửa: bước 34h ghi 'không áp', không có hồ sơ
        return ['C34.6 ghi kèo chết sớm ở kèo không đủ điều kiện'] if 'KÈO CHẾT SỚM' in ay else []
    err=[]
    phai=d['t'] in ('A','B') and bool(d['asy'][1]) and not (d['mk']=='chc' and (d.get('ns34') or {}).get('ap'))
    if phai!=bool(g.get('ap')):
        err.append(f"C34.5 điều kiện kèo chết sớm sai: {'phải áp' if phai else 'không được áp'} (tier {d['t']}, {d['mk']})")
    co=all(k in ay for k in ('⚡ KÈO CHẾT SỚM (mục 34h)','gỡ:','live:'))
    if g.get('ap') and not co:
        err.append('C34.6 kết luận thiếu kịch bản chết sớm, kèo gỡ hoặc cách đi live')
    if not g.get('ap') and 'KÈO CHẾT SỚM' in ay:
        err.append('C34.6 ghi kèo chết sớm ở kèo không đủ điều kiện')
    return err


def loi_keo(rows,*,tab='J1'):
    err=[]
    by_match={}
    for r,d in rows.items():
        by_match.setdefault(d['mid'],[]).append((r,d))
        moi='nguon_chi_tiet' in d   # mục 32 (từ 05/12): hồ sơ nguồn nằm ngoài Sheet; bản cũ còn nguồn ở AX
        ax=(d.get('nguon_chi_tiet') if moi else d['asy'][5]) or ''
        trace=d.get('fotmob') or {}
        if moi:
            err.extend(f'{r}: {e}' for e in GON_loi(d))
        if not _fotmob(trace,ax):
            err.append(f'{d.get("lab",d["mid"])} dòng {r} (hồ sơ nguồn): mục 2/7, thiếu bằng chứng đã thử FotMob chính'
                       f' và trang công khai khi API lỗi (API {trace.get("api","–")})')
        if (not d['asy'][1]) and (d['asy'][0] or d['t']!='C' or any(d.get('odl',[])[4:])):
            err.append(f'{r}: C06.2 chờ giá nhưng còn mốc, cửa hoặc giá trên Sheet')
        av,ay=d['asy'][3] or '',d['asy'][6] or ''
        err.extend(f'{r}: {e}' for e in NG.loi_keo(d,ay))
        h=[_H2H.search(t) for t in (av,ay)]
        if not all(h) or h[0][0]!=h[1][0]:
            err.append(f'{d.get("lab",d["mid"])} AV{r}/AY{r}: mục 31 thiếu nội dung hoặc AV/AY lệch')
        elif d['asy'][1] in ('',None) and not ('thiếu dữ liệu để xác định' in h[0][0]) and not all(
            'theo mốc tham chiếu' in t[m.start():].split('\n',1)[0].split(' • Đã kiểm quy chuẩn',1)[0] for m,t in zip(h,(av,ay))
        ):
            err.append(f'{d.get("lab",d["mid"])} AV{r}/AY{r}: mục 31 chờ giá thiếu mốc tham chiếu')
        check=ay.partition('Đã kiểm quy chuẩn: ')[2].split(' • [',1)[0]
        if not re.search(r'(?:^|; )31 (?:✓|thiếu dữ liệu)',check):
            err.append(f'{r}: thiếu trạng thái kiểm mục 31')
        if h[0] and any(t in h[0][0] for t in ('chưa có','thiếu dữ liệu','không có trận đủ điều kiện')) and '31 thiếu dữ liệu' not in check:
            err.append(f'{d.get("lab",d["mid"])} AV{r}/AY{r}: mục 31 chưa đủ dữ liệu nhưng trạng thái kiểm sai')
        if 'Mục 31 (H2H' in av or 'Mục 31 (H2H' in ay:
            err.append(f'{r}: còn H2H định dạng cũ')
        steps=d.get('steps',[])
        keys=[k for k,_,_ in steps]
        if '31' not in keys or not keys or keys[-1]!='9':
            err.append(f'{r}: C00.2/C09.1 thiếu xếp hạng sau H2H')
        for m,cell in (('7','AV'),('23','AV'),('27','BK')):
            if m not in keys or not re.search(rf'(?:^|; ){m} (?:✓|thiếu dữ liệu|chưa đánh giá|→ )',check):
                err.append(f'{d.get("lab",d["mid"])} {cell}{r}/AY{r}: mục {m} thiếu trạng thái kiểm')
        if (d['asy'][1] and d['mk'] in ('hc','tot') and not str(d.get('price_src') or '').startswith('người dùng')
                and not re.search(r'(?:Pinnacle|Anti) (?:\d{4}-\d\d-\d\dT\d\d:\d\d|thiếu giờ chụp)',ax)):
            err.append(f'{r}: C06.3 thiếu dấu thời điểm giá Pinnacle')
        if 'thiếu dữ liệu – mục 16(c1)(d)' in str(steps) and '16 thiếu dữ liệu' not in check:
            err.append(f'{r}: C16.2 ✓ nhưng thiếu đối chứng giá')
        market=d['mk']
        if market in ('cor','h1','chc'):
            bl=d.get('bl') or ''
            m='30(c)' if market=='chc' else '28'
            if not _REASON.search(bl) and 'theo lối đá' not in bl:
                err.append(f'{r}: C28.1/C30.2 BL thiếu hồ sơ lối đá hoặc lý do')
            if _REASON.search(bl) and (f'{m} ✓' in check or '→ lối đá trung tính' in bl):
                err.append(f'{r}: C28.2 BL thiếu số nhưng kết luận đã đánh giá')
        if market in ('hc','tot'):
            xg=av.partition('Mục 22: ')[2].split('\n',1)[0].split(' | ')
            valid=[]
            for part in xg:
                num=_XG_AV.search(part)
                valid.append(bool(_REASON.search(part)) if num is None else
                             1<=int(num[1])<=15 and ((int(num[1])>=6)==(num[4]=='trộn 50%')))
            if len(valid)!=2 or not all(valid):
                err.append(f'{d.get("lab",d["mid"])} AV{r}: mục 22 thiếu số liệu xG hai đội hoặc lý do')
        if d['mk']!='hc': continue
        if not re.search(r'Elo \d+–\d+',av) or not re.search(r'Mục 25: Elo(?: gốc)? \d+–\d+',ay):
            err.append(f'{r}: C25.1 AV/AY thiếu Elo hai đội')
        title=re.search(r'(?m)^H2H 5 năm: (\d+) trận • (.+)',av)
        if title and int(title[1])<3 and 'H2H MỎNG' not in title[2]:
            err.append(f'{r}: C31.1 thiếu nhãn H2H MỎNG')
        if not title:
            err.append(f'{r}: thiếu dòng tóm tắt H2H')
        for m,fields in ((7,('chấn thương','treo giò','nghi ngờ','đội hình')),
                         (23,('nghỉ','kế tiếp','BXH','mục tiêu','(a)','(b)','(c)'))):
            block=next((x for x in av.splitlines() if x.startswith(f'Mục {m}: ')),'')
            sections=block.split(' | ')
            if len(sections)!=2 or not all(_REASON.search(x) or all(f in x for f in fields) for x in sections):
                err.append(f'{d.get("lab",d["mid"])} AV{r}/AY{r}: mục {m} thiếu nội dung hai đội hoặc lý do')
            if _REASON.search(block) and f'{m} thiếu dữ liệu' not in check:
                err.append(f'{d.get("lab",d["mid"])} AV{r}/AY{r}: mục {m} thiếu dữ liệu nhưng trạng thái kiểm sai')
        bk=d.get('bk') or ''
        sections=bk.split(' | ')
        if len(sections)!=2 or not all(_REASON.search(x) or all(f in x for f in ('tấn công','phòng ngự','tổng')) for x in sections):
            err.append(f'{d.get("lab",d["mid"])} BK{r}/AY{r}: mục 27 BK thiếu chỉ số hoặc lý do')
        if any('chưa đủ dữ liệu –' in t or 'chỉ số sơ bộ' in t for t in sections) and '27 thiếu dữ liệu' not in check:
            err.append(f'{d.get("lab",d["mid"])} BK{r}/AY{r}: mục 27 thiếu dữ liệu nhưng trạng thái kiểm sai')
    tops=Counter()
    for mid,group in by_match.items():
        markets=[d['mk'] for _,d in sorted(group,key=lambda x:int(x[0]))]
        if mid.startswith('J1') and [m for m in markets if m not in MR.MA]!=['hc','tot','cor','h1','chc']:
            err.append(f'{mid}: C29.3/C30.3 sai 5 dòng thị trường J1')
        picks=[d for _,d in group if d.get('pri')]
        if len(picks)>2:
            err.append(f'{mid}: C09.1 hơn hai ưu tiên')
        anchor=next((d for _,d in group if d['mk']=='hc'),None)
        for r,d in group:
            if d['mk']=='chc' and d.get('chot'):
                err.extend(f'{d.get("lab",mid)} AY{r}: {e}' for e in loi_34(d,anchor))
            if d.get('chot'):
                err.extend(f'{d.get("lab",mid)} AY{r}: {e}' for e in loi_34h(d))
            if anchor is not None:
                av=anchor['asy'][3] or ''
                fields={m:next((x for x in av.splitlines() if x.startswith(f'Mục {m}: ')),'')
                        for m in (7,23)}
                bk=anchor.get('bk') or ''
                fields[27]=bk if 'chỉ số sơ bộ' in bk or 'chưa đủ dữ liệu –' in bk else ''
                status=(d['asy'][6] or '').partition('Đã kiểm quy chuẩn: ')[2]
                for m,content in fields.items():
                    if _REASON.search(content) and re.search(rf'(?:^|; ){m} ✓',status):
                        err.append(f'{d.get("lab",mid)} AY{r}: mục {m} có dấu ✓ khi thiếu dữ liệu')
            av,ay=d['asy'][3] or '',d['asy'][6] or ''
            displayed=any(re.search(r'(?:^| • )(?:Ưu tiên(?: [12])?|(?:★ )?TOP [12])(?= • |:|$)',
                                    text.split('Đã kiểm quy chuẩn:',1)[0],re.I|re.M) for text in (av,ay))
            if displayed or d.get('pri') or d.get('top'):
                if d['t'] not in ('A','B') or not d['asy'][1] or d['mk']=='card':
                    err.append(f'{r}: C09.1/C29.1 nhãn ưu tiên/TOP sai điều kiện')
                if d.get('chot') and 'đã qua mục 26(e)' not in d['asy'][6]:
                    err.append(f'{r}: C26.3 thiếu kiểm tra kép tại chốt')
            if d.get('top'):
                tops[d['odl'][1]]+=1
    for slot,n in tops.items():
        if n>2:
            err.append(f'{slot}: C09.2 quá hai TOP')
    if tab in GIAI:
        cols={old:GIAI[tab]['cot'][k] for k,old in COT.items()}
        pattern=re.compile(r'(?<![A-Z])(?:'+'|'.join(sorted(cols))+r')(?=\d|\b)')
        err=[pattern.sub(lambda match:cols[match[0]],e) for e in err]
    return err

def loi_trong_tai(matches, refs, gon=True):
    """Mỗi trận có đúng một dòng và nguồn hoặc lý do có thể đối chiếu."""
    counts=Counter()
    for r in refs:
        if len(r)<11 or not all(r[i] for i in (1,2,3,9,10)):
            continue
        label=r[1].split(' • ',1)[-1]
        if not str(r[3]).strip() or (gon and GON.loi_nguon(r[3])) or r[9] not in NHAN_TRONG_TAI:   # mục 32: phạm vi mẫu, không tên nguồn
            continue
        unknown=r[2].lower() in ('chưa công bố','chưa có','–')
        if (unknown and r[9]!='CHỜ CÔNG BỐ') or (
                (unknown or any(v in ('',None) for v in r[4:9])) and not _REASON.search(r[10])):
            continue
        counts[label]+=1
    return [f'{m}: thiếu dòng trọng tài hoặc lý do (mục 4)' for m in matches if counts[m]!=1]


def loi_phong_do(rows,form):
    """Mục 1–3, 12, 20, 22 từ BP:CO, dùng chính dữ liệu đọc lại."""
    from collections import defaultdict
    from datetime import datetime

    moi=any('nguon_chi_tiet' in d for d in rows.values())   # mục 32: lượt theo khuôn mới
    groups=defaultdict(list)
    for r in form:
        if len(r)==26:
            groups[r[1]].append(r)
    errors=[]
    for d in rows.values():
        if d['mk']!='hc':
            continue
        teams=d['lab'].replace(' (Nhà)','').replace(' (Khách)','').split(' – ')
        comps=set()
        for team in teams:
            lab=f"{team} • {d['lab']}"
            group=groups.get(lab,[])
            end=[r for r in group if isinstance(r[2],str) and r[2].startswith('TB ')]
            data=[r for r in group if r not in end]
            def err(message):
                errors.append(f'{team}, {d["lab"]}: {message}')
            from khuon.giai import mau_tran
            muc_tieu=mau_tran(d.get('ser') or (group[0][0] if group else None))   # mục 1: 15 trận từ 17/12, trước đó 10 – theo ngày đá của dòng kèo (ser)
            if len(end)!=1 or end[0][2]!=f'TB {len(data)} trận' or not 0<len(data)<=muc_tieu or group[-1]!=end[0]:
                err('C01.1/C03.1 thiếu mẫu hoặc dòng TB cuối')
                continue
            if len(data)<muc_tieu and 'thiếu' not in end[0][25]:
                err(f'C01.1 mẫu dưới {muc_tieu} trận thiếu lý do')
            try:
                dates=[datetime.strptime(r[2],'%d/%m/%Y') for r in data]
            except (ValueError,TypeError):
                err('C01.1 ngày mẫu không hợp lệ')
                continue
            keys=[(r[2],r[3],r[4]) for r in data]
            if dates!=sorted(dates,reverse=True) or len(set(keys))!=len(keys):
                err('C01.1 mẫu sai thứ tự hoặc trùng')
            from khuon.giai import mau_hop_le
            observed_xg=[]
            for r in data:
                source=r[25] or ''
                comps.add(r[5].split(' • ',1)[0])
                if not mau_hop_le(r[5].split(' • ',1)[0]) or not all(r[i] for i in (2,3,4,5,6,8)):
                    err('C01.1/C03.1 thiếu cột nền hoặc sai giải mẫu')
                if moi and GON.loi_nguon(source):
                    err(f'C32.1 phong độ {r[2]} còn tên nguồn/link (mục 32)')
                for col,term in ((7,'bàn H1'),(9,'góc H1'),(11,'góc FT'),(14,'vàng'),(17,'đỏ'),
                                 (20,'cầm bóng'),(21,'sút'),(22,'sút trúng'),(23,'lỗi'),(24,'cứu thua')):
                    if r[col] in ('',None) and f'{term} thiếu – ' not in source:
                        err(f'C03.1 {r[2]} thiếu {term} và lý do')
                if all(r[i] not in ('',None) for i in (9,10,11)) and _num(r[9])+_num(r[10])!=_num(r[11]):
                    err('C03.1 góc H1 + H2 ≠ FT')
                if all(r[i] not in ('',None) for i in (14,15,17,18,19)) and (
                        _num(r[14])+_num(r[15])+2*(_num(r[17])+_num(r[18]))!=_num(r[19])):
                    err('C12.1 quy đổi thẻ sai')
                xg=_XG_PAIR.search(source)
                if xg:
                    observed_xg.append(tuple(_num(xg[i]) for i in (1,2)))
                elif not re.search(r'xG thiếu – [^\s•]',source):
                    err(f'mục 22 CO ngày {r[2]}: xG thiếu số hoặc lý do')
            tb=end[0]
            if moi and GON.loi_nguon(tb[25]):
                err('C32.1 dòng TB phong độ còn tên nguồn/link (mục 32)')
            if not all(str(tb[c]) for c in (5,6,8,25)) or not all(s in tb[25] for s in ('Góc H1','H2','xG')):
                err('C03.1/C20.1/C22.1 TB thiếu thành tích đúng sân, cỡ mẫu hoặc xG')
            summary=re.search(rf'xG ({_DEC})–({_DEC}) \((\d+)/{len(data)} trận\)',tb[25] or '')
            if observed_xg:
                if not summary or int(summary[3])!=len(observed_xg) or any(
                        abs(_num(summary[i])-sum(values)/len(values))>0.11
                        for i,values in enumerate(zip(*observed_xg),1)):
                    err('mục 22 CO: TB xG không khớp số trận có dữ liệu hoặc giá trị')
            elif not re.search(rf'xG thiếu – .+ \(0/{len(data)} trận\)',tb[25] or ''):
                err('mục 22 CO: TB xG thiếu lý do')
            for col in range(10,21):
                observed=[_num(r[col]) for r in data if r[col] not in ('',None)]
                if observed and (tb[col] in ('',None) or abs(_num(tb[col])-sum(observed)/len(observed))>0.05000001):
                    err(f'C03.1 TB sai chỉ tiêu cột {col+1}')
        if d.get('mau') is not None and comps!=set(d['mau']):
            errors.append(f'{d["lab"]}: mục 1 BU/CO danh sách giải mẫu VĐQG/cúp châu lục lệch hồ sơ')
    return errors


def _num(value):
    return float(str(value).replace(',','.'))


def loi_hien_thi(readback,*,ma='J1',partial=False):
    """Đối chiếu các ô cấu hình hiển thị trên bản mô phỏng hoặc lần đọc Sheet."""
    cf=GIAI[ma]
    cot=cf['cot']
    slots=cf['hien_thi']
    date_range=f'${cot["ngay"]}$150:${cot["ngay"]}${HET_KEO}'
    o_pd=slots['phong_do']   # ô khối phong độ/trọng tài: CL J5 (khung lệch 3 cột), tab khác L5
    rules={
        'A2':('VĐQG + cúp châu lục',),
        'A3':('mục 8','C+'),
        slots['chot']:('20 phút',),
        slots['ten_mau']:('VĐQG', 'cúp châu lục'),
        slots['nguon']:('20 phút',),
        'A5':('DANH SÁCH KÈO','NHẬN ĐỊNH & TIER','TOP 1','ƯU TIÊN MỖI TRẬN',
              'KẾT QUẢ CÁC TRẬN','BẢNG RR THEO NHÓM','Tier C+',date_range),
        o_pd:(f'${cot["khoi"]}$','TRỌNG TÀI CÁC TRẬN'),
    }
    if ma!='J1':
        for k in ('A2','A3'):
            rules.pop(k)
    elif cf['dong_phong_do']:
        start,end=cf['dong_phong_do']
        rules['L5']=(f'${cot["khoi"]}${start}:${cot["khoi"]}${end}','TRỌNG TÀI CÁC TRẬN')
    def text(cell):
        value=readback.get(cell,'')
        return value.get('formula') or value.get('value','') if isinstance(value,dict) else str(value or '')
    def in_scope(cell):
        return (cell in readback or not partial) and (cell not in ('A5',o_pd) or not partial or text(cell).startswith('='))
    errors=[f'C01.1/C06.1/C10.1/C17.7 {cell} thiếu nội dung: '+', '.join(
        marker for marker in markers if marker not in text(cell))
        for cell,markers in rules.items() if in_scope(cell) and not all(m in text(cell) for m in markers)]
    markers=('DANH SÁCH KÈO','NHẬN ĐỊNH & TIER','TOP 1','ƯU TIÊN MỖI TRẬN',
             'KẾT QUẢ CÁC TRẬN','BẢNG RR THEO NHÓM')
    positions=[text('A5').find(m) for m in markers]
    if in_scope('A5') and positions!=sorted(positions):
        errors.append('C17.7 khối A5 sai thứ tự')
    for cell in (slots['keo'],slots['phong_do']):
        value=readback.get(cell)
        shown=value.get('value') if isinstance(value,dict) else value
        if shown in ('#REF!','#ERROR!','#N/A','#VALUE!'):
            errors.append(f'C17.7 {cell} lỗi khối hiển thị {shown}')
    if isinstance(readback.get('B1'),dict) and 'dataValidation' in readback['B1']:
        rule=(readback['B1'].get('dataValidation') or {})
        days={v['userEnteredValue'] for v in (rule.get('condition') or {}).get('values',[])}
        wanted=set(readback.get('ngay',[]))
        tu_vung=(rule.get('condition') or {}).get('type')=='ONE_OF_RANGE'   # CL: B1 lấy danh sách ngày từ cột UNIQUE(danh sách kèo) → ngày mới tự có
        if not rule.get('strict') or not (tu_vung and any(str(v).startswith("='") for v in days) or wanted<=days):
            errors.append('C17.7 B1 thiếu ngày hoặc validation không chặt')
    return errors
