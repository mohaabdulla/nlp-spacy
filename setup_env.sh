#!/usr/bin/env bash

set -euo pipefail

for candidate in python3.11 python3.10 python3.9; do
  if command -v "$candidate" >/dev/null 2>&1; then
    py_bin="$candidate"
    break
  fi
done

if [ -z "${py_bin:-}" ]; then
  echo "A compatible Python interpreter was not found." >&2
  echo "Install Python 3.9, 3.10, or 3.11, then rerun this script." >&2
  exit 1
fi

venv_name=".venv-$("$py_bin" -c 'import sys; print(f\"py{sys.version_info.major}{sys.version_info.minor}\")')"

"$py_bin" -m venv "$venv_name"
source "$venv_name/bin/activate"
pip install --upgrade pip
pip install -r requirements.txt
python -m spacy download en_core_web_sm==3.4.1
python -m spacy download en_core_web_md==3.4.1

echo "Environment created at $venv_name"
