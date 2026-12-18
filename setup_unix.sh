#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"

SYSTEM_ARCH="$(uname -m)"
PYTHON_BIN=""

for candidate in "${PYTHON:-}" /opt/homebrew/bin/python3 /usr/local/bin/python3 python3; do
  [ -n "$candidate" ] || continue
  command -v "$candidate" >/dev/null 2>&1 || continue
  if "$candidate" -c '
import platform, sys
major, minor = sys.version_info[:2]
native = platform.machine()
system = sys.argv[1]
raise SystemExit(0 if (3, 11) <= (major, minor) < (3, 14) and native == system else 1)
' "$SYSTEM_ARCH"; then
    PYTHON_BIN="$candidate"
    break
  fi
done

if [ -z "$PYTHON_BIN" ]; then
  printf '%s\n' "No native Python 3.11-3.13 for $SYSTEM_ARCH was found." >&2
  printf '%s\n' "Install Python 3.11 first, or run: PYTHON=/path/to/python3 ./setup_unix.sh" >&2
  exit 1
fi

if [ -x .venv/bin/python ]; then
  VENV_ARCH="$(.venv/bin/python -c 'import platform; print(platform.machine())' 2>/dev/null || true)"
  VENV_VERSION="$(.venv/bin/python -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")' 2>/dev/null || true)"
  if [ "$VENV_ARCH" != "$SYSTEM_ARCH" ] || [ "$VENV_VERSION" = "3.9" ] || [ "$VENV_VERSION" = "3.10" ]; then
    BACKUP=".venv.incompatible-$(date +%Y%m%d-%H%M%S)"
    mv .venv "$BACKUP"
    printf '%s\n' "Moved incompatible environment to $BACKUP"
  fi
fi

printf '%s\n' "Using $PYTHON_BIN ($($PYTHON_BIN -c 'import platform,sys; print(sys.version.split()[0], platform.machine())'))"
"$PYTHON_BIN" -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt
printf '%s\n' 'Setup complete. Run ./start_indoor_trainer.sh'
