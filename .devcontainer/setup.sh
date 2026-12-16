#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

uv pip install --python /opt/venv/bin/python -r requirements.txt
python -m pip check
python -m ipykernel install --user --name python3 --display-name "AI Programming Foundations (Python 3.12)"
