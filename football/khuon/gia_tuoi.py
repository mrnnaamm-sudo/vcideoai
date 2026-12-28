"""GIÁ PINNACLE KÈM TUỔI (Nam 29/12/2026 02:04 "ok làm thử đi đã") – cho Quant B và ảnh giá sát giờ đá, không dùng để chấm kèo chính.

Trang giá công khai của Pinnacle giữ bản cũ khoảng 15 phút (header Age, Cache-Control). Trang cả giải và trang riêng từng trận làm mới lệch giờ
nhau, nên với mỗi trận lấy bản mới hơn trong hai bản. Mỗi trận trả về có:
  moc = lúc Pinnacle ra bản giá này (giây UTC); het = các lúc bản cũ hết hạn, hỏi lại sau đó thì được bản mới.
"""
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from khuon import anti_may                                              # noqa: E402
from khuon.dinh_danh import cung_tran                                   # noqa: E402

GIU_BAN = 905                          # giây Pinnacle giữ một bản khi header không ghi


def lay(duong):
    """→ (dữ liệu, lúc ra bản, lúc hết hạn), giây UTC. Pinnacle thỉnh thoảng trả lỗi một lần nên thử lại."""
    for con in (2, 1, 0):
        try:
            with urlopen(Request(f'{anti_may.B}/{duong}', headers={'User-Agent': 'Mozilla/5.0'}), timeout=12) as r:
                nhan, tuoi = time.time(), int(r.headers.get('Age') or 0)
                giu = re.search(r'max-age=(\d+)', r.headers.get('Cache-Control') or '')
                return json.loads(r.read()), nhan - tuoi, nhan - tuoi + (int(giu[1]) if giu else GIU_BAN)
        except (OSError, ValueError):
            if not con:
                raise
            time.sleep(1)


def doc(giai, tran=(), lay=lay):
    """Mọi trận của giải như anti_may.pinnacle_giai, thêm moc và het. tran = [(nhà, khách, giờ UTC)] cần so thêm trang riêng của trận."""
    M = lay(f'leagues/{anti_may.LID[giai]}/matchups')[0]
    K, moc, het = lay(f'leagues/{anti_may.LID[giai]}/markets/straight')
    T = anti_may.pinnacle_giai(giai, matchups=M, markets=K)
    for t in T.values():
        t.update(moc=moc, het=[het])

    def rieng(i):
        try:
            return i, lay(f'matchups/{i}/markets/related/straight')
        except (OSError, ValueError):                                   # hỏng trang riêng thì vẫn còn trang cả giải
            return i, None
    can = [i for i, t in T.items() if t['nha'] and any(cung_tran(*x, t['nha'], t['khach'], t['start']) for x in tran)]
    with ThreadPoolExecutor(4) as ex:
        for i, r in ex.map(rieng, can):
            if r and r[0]:
                if r[1] > moc:
                    T[i] = dict(anti_may.pinnacle_giai(giai, matchups=M, markets=r[0])[i], moc=r[1])
                T[i]['het'] = [het, r[2]]
    return T


def lan_moi(ds, luc, han):
    """Lúc sớm nhất nên hỏi lại để các trận ds có bản mới, None khi phải sau han."""
    x = [h + 1 for t in ds for h in t['het'] if h + 1 > luc]
    return min(x) if x and min(x) <= han else None
