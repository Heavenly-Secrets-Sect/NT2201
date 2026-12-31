#!/usr/bin/env bash
# One Kaggle session of the group's CI (message-talisman). Session N runs the N-th entry of PLAN ("config:seed ...").
set -euo pipefail
read -ra plan <<< "${PLAN:?PLAN trống}"
n=${1:?thiếu số session}
[ "$n" -ge 1 ] && [ "$n" -le "${#plan[@]}" ] || { echo "session $n không có trong PLAN (${#plan[@]} mục)"; exit 2; }
job=${plan[$((n - 1))]}
python3 -c "import yaml" 2>/dev/null || python3 -m pip install -q pyyaml
exec python3 "$(dirname "$0")/src/ci.py" session "${job%%:*}" --seed "${job##*:}"
