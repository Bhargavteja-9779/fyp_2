#!/usr/bin/env bash
# C.6: rebuild the Python environment from pinned requirements (Python 3.13).
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -m pip install -q -r requirements.txt
python3 -m pip install -q -e . --no-deps
echo "environment ready"
