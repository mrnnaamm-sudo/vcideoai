#!/usr/bin/env bash
# Khôi phục phiên đăng nhập Codex và Antigravity (Anti) trên máy cloud mới (Nam 11/12).
# Đọc biến môi trường bí mật do Nam tự nhập trong cài đặt môi trường Phan-tich-A1-Cloud:
#   CODEX_AUTH_B64  = base64 của ~/.codex/auth.json
#   AGY_AUTH_B64    = base64 của ~/.gemini/antigravity-cli/antigravity-oauth-token
# Không in khóa. Máy đã có phiên thì giữ nguyên (không ghi đè phiên mới hơn).
# Dùng:  bash football/tools/khoi_phuc_dang_nhap.sh          # khôi phục + báo trạng thái
#        bash football/tools/khoi_phuc_dang_nhap.sh --xuat <tệp>   # (máy đã đăng nhập) xuất 2 giá trị base64 ra tệp quyền 600
set -u
umask 077
if [ "${1:-}" = "--xuat" ]; then
  ra="${2:?thiếu tệp ra}"
  { [ -s "$HOME/.codex/auth.json" ] && echo "CODEX_AUTH_B64=$(base64 -w0 "$HOME/.codex/auth.json")"
    [ -s "$HOME/.gemini/antigravity-cli/antigravity-oauth-token" ] && \
      echo "AGY_AUTH_B64=$(base64 -w0 "$HOME/.gemini/antigravity-cli/antigravity-oauth-token")"; } > "$ra"
  chmod 600 "$ra"; echo "Đã xuất $(wc -l < "$ra") biến vào $ra (không in giá trị)"; exit 0
fi
if [ -n "${CODEX_AUTH_B64:-}" ] && [ ! -s "$HOME/.codex/auth.json" ]; then
  mkdir -p "$HOME/.codex" && printf '%s' "$CODEX_AUTH_B64" | base64 -d > "$HOME/.codex/auth.json" \
    && chmod 600 "$HOME/.codex/auth.json"
fi
if [ -n "${AGY_AUTH_B64:-}" ] && [ ! -s "$HOME/.gemini/antigravity-cli/antigravity-oauth-token" ]; then
  mkdir -p "$HOME/.gemini/antigravity-cli" && printf '%s' "$AGY_AUTH_B64" | base64 -d \
    > "$HOME/.gemini/antigravity-cli/antigravity-oauth-token" && chmod 600 "$HOME/.gemini/antigravity-cli/antigravity-oauth-token"
fi
# Cấu hình Anti (Nam 11/12): khóa model Gemini 4 Hydrogen (High); cho ghi /mnt/project-files ngoài workspace.
# Quyền công cụ giữ chế độ accept-edits + sandbox do anti.py truyền (không bật always-proceed / bỏ qua quyền).
mkdir -p "$HOME/.gemini/antigravity-cli"
python3 - "$HOME/.gemini/antigravity-cli/settings.json" <<'PY'
import json, sys, os
p = sys.argv[1]
d = json.load(open(p)) if os.path.exists(p) else {}
d.update({"$schema": "https://antigravity.google/schemas/v1/settings.json", "model": "Gemini 4 Hydrogen (High)",
          "allowNonWorkspaceAccess": True})
json.dump(d, open(p, "w"), ensure_ascii=False, indent=2)
PY
# Codex (A1 mục 32(f), Nam 18/12): khóa mô hình + mức suy luận cho MỌI lượt (giá trị ở rules/registry.py).
python3 -B "$(dirname "${BASH_SOURCE[0]}")/codex_cau_hinh.py"
command -v codex >/dev/null && echo "Codex: $(codex login status 2>&1 | tail -1)"
command -v agy >/dev/null && echo "Anti: $(agy login --status 2>&1 | head -1) • model $(python3 -c 'import json,os;print(json.load(open(os.path.expanduser("~/.gemini/antigravity-cli/settings.json"))).get("model"))')"
exit 0
