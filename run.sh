#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

if ! command -v python3 >/dev/null 2>&1; then
    echo "[ERROR] Python 3 was not found in PATH. Install Python 3.10 or newer." >&2
    exit 1
fi

if [ ! -x .venv/bin/python ]; then
    echo "Creating the virtual environment..."
    python3 -m venv .venv
fi

if ! .venv/bin/python -c "import aiohttp, rich" >/dev/null 2>&1; then
    echo "Installing dependencies..."
    .venv/bin/python -m pip install -r requirements.txt
fi

exec .venv/bin/python checker.py "$@"
