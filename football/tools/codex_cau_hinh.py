"""A1 mục 32(f) (Nam 18/12/2026): ghi mô hình + mức suy luận Codex vào ~/.codex/config.toml cho MỌI lượt, mọi tab.
Giá trị lấy từ rules/registry.py (CODEX_MO_HINH, CODEX_SUY_LUAN); giữ nguyên các khóa/bảng khác của config.toml.
Dùng: python3 -B tools/codex_cau_hinh.py [đường dẫn config.toml]   (mặc định ~/.codex/config.toml)"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from rules.registry import CODEX_MO_HINH, CODEX_SUY_LUAN


def ap(t):
    """Trả nội dung config.toml đã khóa model + model_reasoning_effort ở phần khóa gốc (trước bảng [..] đầu tiên)."""
    m = re.search(r'(?m)^\s*\[', t)
    dau, sau = (t[:m.start()], t[m.start():]) if m else (t, '')
    dau = re.sub(r'(?m)^\s*(model|model_reasoning_effort)\s*=.*(\n|$)', '', dau).strip('\n')
    goc = f'model = "{CODEX_MO_HINH}"\nmodel_reasoning_effort = "{CODEX_SUY_LUAN}"\n'
    return goc + (dau + '\n' if dau else '') + ('\n' + sau.lstrip('\n') if sau else '')


if __name__ == '__main__':
    p = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/.codex/config.toml')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    t = open(p).read() if os.path.exists(p) else ''
    open(p, 'w').write(ap(t))
    print(f'Codex config: model {CODEX_MO_HINH}, suy luận {CODEX_SUY_LUAN} → {p}')
