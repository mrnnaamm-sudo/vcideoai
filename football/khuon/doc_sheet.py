"""Chuyển bản đọc Sheets thành sơ đồ dòng hoặc bản đối chiếu tier."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from khuon.giai import GIAI
from khuon.dinh_danh import HET_KEO
from rules.cong_chan import ban_doc, doc_bat_buoc, ghi


def so_do(ma,cells):
    col=GIAI[ma]['cot']
    rows=[]
    for r in range(150,HET_KEO+1):
        day,match=(cells.get(f'{col[k]}{r}','') for k in ('ngay','tran'))
        if day or match:
            rows.append([r,day,match])
    return rows


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('kieu',choices=('so-do','aw'))
    ap.add_argument('vao')
    ap.add_argument('ra')
    a=ap.parse_args()
    data=doc_bat_buoc(a.vao)
    if isinstance(data,list):
        cells,_=ban_doc(data)
        out={}
        for ma,cf in GIAI.items():
            if cf['tab'] not in cells:
                continue
            tab=cells[cf['tab']]
            if a.kieu=='so-do':
                out[ma]=so_do(ma,tab)
            else:
                col=cf['cot']['tier']
                out[ma]={str(r):tab[f'{col}{r}'] for r in range(150,HET_KEO+1) if f'{col}{r}' in tab}
    else:
        out={}
        for ma,vals in data.items():
            if isinstance(vals,dict):
                vals=vals.get('values',[])
            out[ma]=([[150+i,(v[0] if len(v)>0 else ''),(v[1] if len(v)>1 else '')]
                      for i,v in enumerate(vals) if v and any(v)] if a.kieu=='so-do'
                     else {str(150+i):(v[0] if v else None) for i,v in enumerate(vals)})
    ghi(a.ra,out)
    print('đã ghi',a.ra,{k:len(v) for k,v in out.items()})


if __name__=='__main__':
    main()
