import json
import unittest
from pathlib import Path

from intervals_workout import workout_from_event
from app_backend import TrainerPortal


ROOT = Path(__file__).resolve().parents[1]


class StandardWorkoutTests(unittest.TestCase):
    def test_library_has_ten_one_hour_workouts(self):
        payload = json.loads((ROOT / "workouts" / "standard_workouts.json").read_text(encoding="utf-8"))
        self.assertEqual(len(payload["events"]), 10)
        for event in payload["events"]:
            normalized = dict(event)
            normalized["start_date_local"] = f"{event['date']}T00:00:00"
            self.assertEqual(workout_from_event(normalized).duration_seconds, 3600)

    def test_portal_uses_only_standard_library(self):
        portal = TrainerPortal(ROOT)
        programs = portal.programs()
        self.assertEqual(len(programs), 10)
        self.assertTrue(all(item["source"] == "standard_workouts.json" for item in programs))
        preview = portal.workout_preview("standard-threshold-60", 280)
        self.assertEqual(preview["duration_seconds"], 3600)
        self.assertEqual(preview["maximum_target_power"], 280)


if __name__ == "__main__":
    unittest.main()
