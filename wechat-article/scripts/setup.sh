#!/bin/sh
# Create (or reuse) the Python env for this skill and print its python path.
# usage: setup.sh          env var WXA_VENV overrides the location
set -e
VENV="${WXA_VENV:-$HOME/.cache/wechat-article/venv}"
if [ ! -x "$VENV/bin/python" ]; then
  mkdir -p "$(dirname "$VENV")"; python3 -m venv "$VENV"
fi
"$VENV/bin/python" -m pip install -q --upgrade pip >/dev/null 2>&1 || true
"$VENV/bin/python" -m pip install -q pymupdf pillow playwright
"$VENV/bin/python" -m playwright install chromium >/dev/null
echo "$VENV/bin/python"
