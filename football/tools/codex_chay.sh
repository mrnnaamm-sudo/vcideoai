#!/usr/bin/env bash
# Gọi Codex cho MỌI việc (A1 mục 32(f), Nam 18/12/2026): phân tích, chốt T−20, chấm, RR, backtest,
# kiểm A1, audit, kế hoạch ghi, lượt chạy theo lịch – mọi tab kèo.
# Mô hình và mức suy luận lấy từ rules/registry.py (CODEX_MO_HINH, CODEX_SUY_LUAN); luôn đóng stdin.
# Dùng:  bash football/tools/codex_chay.sh "<nhiệm vụ>"            (chạy trong thư mục repo)
#        bash football/tools/codex_chay.sh --in-lenh                (in lệnh sẽ chạy, không gọi Codex)
# Gói ChatGPT hiện có; KHÔNG dùng API trả phí. Gói không còn mô hình → chạy mặc định và báo Nam một dòng.
set -u
GOC="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
read -r MO_HINH SUY_LUAN < <(cd "$GOC" && python3 -B -c 'from rules.registry import CODEX_MO_HINH as m, CODEX_SUY_LUAN as s; print(m, s)')
LENH=(codex exec -m "$MO_HINH" -c "model_reasoning_effort=$SUY_LUAN" --sandbox workspace-write
      -c sandbox_workspace_write.network_access=true)
if [ "${1:-}" = "--in-lenh" ]; then printf '%q ' "${LENH[@]}"; echo '"<nhiệm vụ>" </dev/null'; exit 0; fi
[ $# -ge 1 ] || { echo "Thiếu nhiệm vụ cho Codex" >&2; exit 2; }
echo "Codex: mô hình $MO_HINH, suy luận $SUY_LUAN (A1 32(f))" >&2
exec "${LENH[@]}" "$@" </dev/null
