#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"
if [ ! -x .venv/bin/python ]; then
  printf '%s\n' 'Run ./setup_unix.sh first.' >&2
  exit 1
fi
exec .venv/bin/python trainer_app.py "$@"
