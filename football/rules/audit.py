"""BƯỚC KIỂM BẮT BUỘC sau khi ghi sheet: so từng dòng trên sheet với kết quả bộ máy quy chuẩn chung.
python3 rules/audit.py results/sheet_engine_<ngày>.json <file json chứa cột AW đọc ngược từ sheet {tab:{row:tier}}>
Đối số thứ hai cũng nhận bản đọc đủ cấu trúc {tab:{row:{asy,bk,bl}}}; --trong-tai nhận {tab:[dòng BP:BZ]}.
Có bất kỳ dòng lệch → KHÔNG được báo kèo cho người dùng."""
import json,sys,re,os,datetime as dt
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rules import registry, a1_sync
from khuon.giai import BO_THE, GIAI, mau_hop_le
from rules.noi_dung import loi_keo,loi_trong_tai,loi_phong_do,loi_hien_thi
# A1 ↔ bảng đối chiếu: mọi mục trong A1 phải có trong REG và ngược lại
A1=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'quy_chuan.md')).read()
mucA1={int(x) for x in re.findall(r'(?m)^(\d+)\. ',A1)}
mucREG=set(registry.REG)
def _so(v):
    """So sánh ô theo giá trị: '0,0' = '0' = 0; '1,909' = 1.909 (Sheet tự đổi số khi ghi USER_ENTERED)."""
    if isinstance(v,(list,tuple)): return [_so(x) for x in v]
    if v is None: return ''
    t=str(v).strip()
    if re.fullmatch(r'[-+]?\d+(?:[.,]\d+)?',t): return round(float(t.replace(',','.')),6)
    return t
def _kiem(P, S, *, trong_tai=None, phong_do=None, hien_thi=None, ban_truoc=None, ngay=None):
    err=[f'A1 có mục {m} nhưng bộ máy không có' for m in sorted(mucA1-mucREG)]+[f'bộ máy có mục {m} nhưng A1 không có' for m in sorted(mucREG-mucA1)]
    for tab,rows in P.items():
        col=GIAI.get(tab,GIAI['PL'])['cot']
        addr=dict(asy=f"{col['phan_tich']}:{col['ket_luan']}",odl=f"{col['danh_sach']}:{col['het_danh_sach']}",
                  bk=col['xi'],bl=col['loi_da'])
        current=lambda d: ngay>=dt.date(2026,12,4) if ngay else int(d.get('ser',46360))>=46360
        pri={}
        for r,d in rows.items():
            t=d['t']; actual=S.get(tab,{}).get(r)
            s=actual['asy'][4] if isinstance(actual,dict) else actual
            if isinstance(actual,dict):
                for key in ('asy','odl','bk','bl'):
                    want=d.get(key)
                    seen=actual.get(key)
                    if key in ('bk','bl'):
                        want=want or ''
                        seen=seen or ''
                    if _so(seen)!=_so(want): err.append(f"{tab} {d['lab']} {addr[key]} dòng {r}: lệch bộ máy")
            if s!=t: err.append(f"{tab}{r}: sheet {s} ≠ bộ máy {t}")
            if not current(d): continue
            ay=d['asy'][6]
            # mục 1: mẫu chỉ gồm VĐQG + C1/EL (+ACL với giải châu Á)
            bad=[l for l in d.get('mau',[]) if not mau_hop_le(l)]
            if bad: err.append(f"{tab}{r}: mẫu có giải ngoài mục 1: {bad}")
            # mục 6: chấp/tài xỉu bàn là giá người dùng gửi (Nam 08/12) hoặc Pinnacle; không giá quy đổi
            if d['mk'] in('hc','tot') and d['asy'][1] not in('',None) and not str(d.get('price_src','')).startswith(('Pinnacle','người dùng','Anti')): err.append(f"{tab}{r}: giá {d['mk']} không phải giá người dùng/Pinnacle/Anti (mục 6)")
            if 'Đã kiểm quy chuẩn' not in ay: err.append(f"{tab}{r}: thiếu dòng kiểm quy chuẩn")
            if re.match(r'^(?:Ưu tiên [12]|★ TOP [12])(?: |$)',ay) and t not in('A','B'): err.append(f"{tab}{r}: Ưu tiên/TOP trên tier {t}")
            if d.get('pri'): pri.setdefault(d['mid'],[]).append(r)
            need=registry.need(d['mk']) if d['mk']!='card' or tab not in BO_THE else ['6','29(g)']
            if not registry.official(d['mk']): continue   # mục 0(h): kèo chờ tích hợp không chấm nên không đòi bước kiểm
            got={m for m,k,dd in d['steps']}
            if not ('15' in got and any(m=='15' and dd for m,k,dd in d['steps'])):
                miss=[m for m in need if m not in got]
                if miss: err.append(f"{tab}{r}: thiếu mục {miss}")
        observed={r:(dict(d,**S[tab][r]) if isinstance(S.get(tab,{}).get(r),dict) else d) for r,d in rows.items()}
        err.extend(f'{tab} {e}' for e in loi_keo({r:d for r,d in observed.items() if registry.official(d['mk']) and current(d)},tab=tab))
        for m,rs in pri.items():
            if len(rs)>2: err.append(f"{m}: {len(rs)} Ưu tiên (> 2)")
    # mục 0(h): khóa quy chuẩn thị trường đang có – thêm kèo mới không được đổi mục bắt buộc của kèo cũ
    KHOA=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'khoa_thi_truong.json')))
    for mk,lst in KHOA.items():
        if registry.need(mk)!=lst: err.append(f"mục 0(h): mục bắt buộc của thị trường cũ '{mk}' bị đổi {lst} → {registry.need(mk)} (chỉ được đổi khi sửa quy chuẩn theo mục 0f, cập nhật cả khoa_thi_truong.json)")
    for mk in registry.MARKETS:
        if mk not in KHOA and not set(registry.COMMON)<=set(registry.need(mk)): err.append(f"mục 0(h): kèo mới '{mk}' không dùng đủ phần chung {registry.COMMON}")
    # mục 0(h): danh sách thị trường trong A1 ↔ bảng đối chiếu
    mA1=re.search(r'MÃ THỊ TRƯỜNG: ([^.]*)\.',A1)
    codesA1={c.split('=')[0].strip() for c in mA1.group(1).split(';')} if mA1 else set()
    codesREG={k for k,v in registry.MARKETS.items() if v[1]=='chinh_thuc'}
    if codesA1!=codesREG: err.append(f"mục 0(h): thị trường chính thức trong A1 {sorted(codesA1)} ≠ bộ máy {sorted(codesREG)}")
    for tab,rows in P.items():
        for r,d in rows.items():
            if not registry.official(d['mk']) and (d.get('pri') or d.get('top') or d['t'] not in('—',)): err.append(f"{tab}{r}: kèo chờ tích hợp bị chấm/xếp (mục 0h)")
    # mục 0(h): kiểm hồi quy – thêm kèo mới không được đổi tier của kèo cũ (so với bản chạy trước, nếu có)
    for flag,data,check in (('--trong-tai',trong_tai,loi_trong_tai),('--phong-do',phong_do,loi_phong_do),('--hien-thi',hien_thi,loi_hien_thi)):
        if data is None:
            continue
        for tab,rows in P.items():
            if flag=='--trong-tai':
                errors=check({d['lab'] for d in rows.values()},data.get(tab,[]))
            elif flag=='--phong-do':
                errors=check(rows,data.get(tab,[]))
            else:
                errors=check(data.get(tab,{}),ma=tab)
            err.extend(f'{tab} {e}' for e in errors)
    if ban_truoc:
        for tab,rows in ban_truoc.items():
            for r,d in rows.items():
                n=P.get(tab,{}).get(r)
                if n and n['mk']==d['mk'] and registry.official(n['mk']) and n['t']!=d['t'] and n['asy'][1]==d['asy'][1]:
                    err.append(f"{tab}{r}: tier kèo cũ đổi {d['t']}→{n['t']} khi giá không đổi (mục 0h – kèo mới làm lệch quy chuẩn)")
    return err


def kiem(P,S,*,meta=None,notes=None,**options):
    a1_sync.require(meta or os.environ.get('A1_META'),notes or os.environ.get('A1_NOTES'))
    return _kiem(P,S,**options)


if __name__ == '__main__':
    import argparse

    ap=argparse.ArgumentParser()
    ap.add_argument('engine')
    ap.add_argument('doc_lai')
    ap.add_argument('ban_truoc',nargs='?')
    for name in ('trong-tai','phong-do','hien-thi'):
        ap.add_argument('--'+name)
    a=ap.parse_args()
    def read(path):
        if path:
            from rules.cong_chan import doc_bat_buoc
            return doc_bat_buoc(path)

    P=read(a.engine)
    err=kiem(P,read(a.doc_lai),trong_tai=read(a.trong_tai),phong_do=read(a.phong_do),
             hien_thi=read(a.hien_thi),ban_truoc=read(a.ban_truoc))
    print('LỖI:' if err else 'ĐẠT – 0 lỗi',sum(map(len,P.values())),'kèo')
    for e in err:
        print(' -',e)
    sys.exit(bool(err))
