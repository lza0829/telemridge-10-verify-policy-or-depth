#!/usr/bin/env bash
# 遥测脊「入缓真源听法」六袋对拍一键复跑。
# 脚本本体仅用标准库；它会自动发现带 fastapi/uvicorn 的解释器来 spawn 后端实例。
# 本工作区的后端依赖装在 /tmp/venv 时，包装器默认直接用它跑脚本（spawn 也随之用同一解释器）。
# 可选覆盖：
#   DUIPAI_HARNESS_PYTHON=python3 bash scripts/run_and_record.sh
#   DUIPAI_SERVER_PYTHON=/path/to/python bash scripts/run_and_record.sh
# 对已运行的栈做只读契约探测：
#   bash scripts/run_and_record.sh --base-url http://127.0.0.1:13100 \
#       --records-dir /tmp/live-probe-records
set -euo pipefail
cd "$(dirname "$0")/.."

HARNESS_PY="${DUIPAI_HARNESS_PYTHON:-}"
if [ -z "$HARNESS_PY" ]; then
  if [ -x /tmp/venv/bin/python ]; then
    HARNESS_PY=/tmp/venv/bin/python
  elif command -v python3 >/dev/null 2>&1; then
    HARNESS_PY=python3
  else
    HARNESS_PY=python
  fi
fi

echo "[run_and_record] harness=$HARNESS_PY  cwd=$(pwd)"
exec "$HARNESS_PY" scripts/duipai_truth_source.py "$@"
