"""Nhận trận derby/kình địch theo danh sách rules/derby.json (A1 mục 9, 23(b), 24, 29).

Mỗi đội phải chứa ĐỦ các từ của tên trong danh sách. Bản cũ chỉ cần trùng một từ dài và bỏ 'united', 'city', 'real', nên
'Manchester City – Liverpool' bị nhận là 'Manchester United – Liverpool', 'Atlético Madrid – Barcelona' là 'Real Madrid –
Barcelona' (24/12/2026: Manchester City – Leeds United 03/12 bị nhân hệ số thẻ 1,15), còn '1. FC Köln – Borussia
Mönchengladbach' lại không nhận ra."""
import json
import re
import unicodedata
from pathlib import Path

DS = json.loads(Path(__file__).with_name('derby.json').read_text(encoding='utf-8'))
_GOI = {'man': 'manchester', 'utd': 'united', 'internazionale': 'inter', 'cologne': 'koln', 'gladbach': 'monchengladbach', 'atl': 'atletico', 'lisbon': 'cp'}


def tu(ten):
    s = unicodedata.normalize('NFD', str(ten or '').casefold())
    ds = re.findall(r'[a-z0-9]+', ''.join(c for c in s if unicodedata.category(c) != 'Mn'))
    return {_GOI.get(w, w) for w in ds}


def is_derby(a, b):
    a, b = tu(a), tu(b)
    return any(x <= a and y <= b or y <= a and x <= b for x, y in ((tu(p), tu(q)) for p, q in DS))
