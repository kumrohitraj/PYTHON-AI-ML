import subprocess
import sys
import unittest
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


def run_script(filename, user_input):
    return subprocess.run(
        [sys.executable, str(REPOSITORY_ROOT / filename)],
        cwd=REPOSITORY_ROOT,
        input=user_input,
        text=True,
        capture_output=True,
        check=True,
        timeout=5,
    ).stdout


class CliExampleTests(unittest.TestCase):
    def test_average_script(self):
        output = run_script("Average.py", "9\n3\n")
        self.assertIn("6.0", output)

    def test_decimal_parts_script(self):
        output = run_script("Assignment_1.py", "45.5\n")
        self.assertIn("Integer part:  45", output)
        self.assertIn("Fractional part:  0.5", output)

    def test_match_case_script(self):
        output = run_script("Match_Case.py", "Green\n")
        self.assertIn("Go", output)

    def test_odd_or_even_script(self):
        output = run_script("Odd_Or_Even.py", "4\n")
        self.assertIn("Even", output)


if __name__ == "__main__":
    unittest.main()
