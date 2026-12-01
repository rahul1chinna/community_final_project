#!/usr/bin/env bash
set -euo pipefail

if [[ ! -x .venv/bin/python ]]; then
  python3 -m venv .venv
  .venv/bin/pip install --disable-pip-version-check -q -r backend/requirements.txt
fi

PORT="${PORT:-3000}" .venv/bin/python -m backend.app
