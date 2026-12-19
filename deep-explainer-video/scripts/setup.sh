#!/bin/sh
# Create (or reuse) the shared Python env for this skill and print its python path.
# usage: setup.sh            env var DEV_VENV overrides the location
set -e
VENV="${DEV_VENV:-$HOME/.cache/deep-explainer-video/venv}"
if [ ! -x "$VENV/bin/python" ]; then
  mkdir -p "$(dirname "$VENV")"; python3 -m venv "$VENV"
fi
"$VENV/bin/python" -m pip install -q --upgrade pip >/dev/null 2>&1 || true
"$VENV/bin/python" -m pip install -q edge-tts imageio-ffmpeg playwright pillow numpy
"$VENV/bin/python" -m playwright install chromium >/dev/null
command -v codex >/dev/null || echo "WARN: codex CLI not found; portraits cannot be generated" >&2
echo "$VENV/bin/python"
