"""Portable filesystem locations for the standalone indoor-trainer app."""

from pathlib import Path


APP_ROOT = Path(__file__).resolve().parent
TRAINER_ROOT = APP_ROOT
AI_COACH_ROOT = APP_ROOT  # Backwards-compatible name used by older modules.

DEVICE_CONFIG_PATH = APP_ROOT / "devices.json"
CONTROLLER_CONFIG_PATH = APP_ROOT / "controller_mapping.json"
RECORDINGS_DIR = APP_ROOT / "recordings"
PLANS_DIR = APP_ROOT
WORKOUT_CATALOG_DIR = APP_ROOT
INTERVALS_TOOL_DIR = APP_ROOT
STANDARD_WORKOUTS_PATH = APP_ROOT / "standard_workouts.json"
GAME_LAUNCHER_CONFIG_PATH = APP_ROOT / "game_launcher_config.json"
