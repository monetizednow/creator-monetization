import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

import monetizednow as m


def snake(name):
    return re.sub(r"(?<=[a-z0-9])([A-Z])|(?<=[a-z])(\d)", lambda x: "_" + x.group(0).lower(), name)


def convert(value):
    return {snake(k): convert(v) for k, v in value.items()} if isinstance(value, dict) else value


class SharedCases(unittest.TestCase):
    def test_cases(self):
        for i, case in enumerate(json.loads((Path(__file__).parents[2] / "test-cases.json").read_text()), 1):
            with self.subTest(case["fn"], number=i):
                result = getattr(m, snake(case["fn"]))(**convert(case["in"]))
                for key in case.get("pick", []):
                    result = result[snake(key)]
                self.assertEqual(result, convert(case["out"]))

    def test_bad_input(self):
        for call in (lambda: m.youtube_earnings(-1), lambda: m.youtube_earnings(1, niche="nope"), lambda: m.youtube_eligibility("abc")):
            self.assertRaises(ValueError, call)

    def test_command_line(self):
        run = lambda *a: subprocess.run([sys.executable, "-m", "monetizednow", *a], capture_output=True, text=True)
        self.assertEqual(json.loads(run("youtube-earnings", "--views", "250000").stdout)["high"], 1000)
        self.assertEqual(json.loads(run("youtube-earnings", "--views", "100000", "--niche", "finance", "--mixed-audience").stdout)["low"], 210)
        self.assertTrue(json.loads(run("tiktok-check", "--followers", "10000", "--views-30-days", "100000").stdout)["can_apply"])
        self.assertEqual(run("youtube-earnings", "--views", "-1").returncode, 1)


if __name__ == "__main__":
    unittest.main()
