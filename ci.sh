#!/usr/bin/env bash
set -euo pipefail

PYTHON="${PYTHON:-python3}"
VENV_PYTHON=".venv/bin/python"
EXE="build/dist/hello"

echo "Python: $("$PYTHON" --version 2>&1)"
echo "OS: $(uname -s)"

if [[ ! -x "$VENV_PYTHON" ]]; then
    "$PYTHON" -m venv .venv
fi

source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt

if [[ -d build ]]; then
    find build -mindepth 1 -maxdepth 1 -exec rm -rf -- {} +
fi
mkdir -p build

python -m pytest --junitxml=build/test-results.xml
python -m PyInstaller --onefile --name hello --distpath build/dist --workpath build/work --specpath build src/hello.py

output="$("$EXE")"
printf '%s\n' "$output"
if ! grep -Fq "Hello, World!" <<< "$output"; then
    echo "Smoke test failed: expected Hello, World!" >&2
    exit 1
fi

echo "CI PASSED"
echo "Executable: $EXE"
