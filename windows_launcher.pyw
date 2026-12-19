"""Start the Indoor Trainer browser app on Windows without a console window."""

from __future__ import annotations

import ctypes
import os
import sys
import traceback
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parent
LOG_PATH = ROOT / "indoor_trainer_launcher.log"


def show_error(message: str) -> None:
    ctypes.windll.user32.MessageBoxW(0, message, "Indoor Trainer could not start", 0x10)


def main() -> int:
    os.chdir(ROOT)
    with LOG_PATH.open("a", encoding="utf-8", buffering=1) as log:
        sys.stdout = log
        sys.stderr = log
        print(f"\n[{datetime.now().isoformat(timespec='seconds')}] Starting Indoor Trainer")
        try:
            from trainer_app import main as run_app

            return int(run_app())
        except BaseException as exc:
            traceback.print_exc()
            show_error(
                "Indoor Trainer could not start.\n\n"
                f"{exc}\n\n"
                f"Details were written to:\n{LOG_PATH}"
            )
            return 1


if __name__ == "__main__":
    raise SystemExit(main())
