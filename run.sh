#!/usr/bin/env bash
set -euo pipefail

if [[ -x build/dist/hello ]]; then
    exec build/dist/hello "$@"
fi

if [[ -x .venv/bin/python ]]; then
    exec .venv/bin/python src/hello.py "$@"
fi

exec python3 src/hello.py "$@"
