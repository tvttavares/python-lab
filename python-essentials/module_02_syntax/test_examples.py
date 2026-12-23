import subprocess
import sys
import unittest

from module_02_syntax.examples import describe_scores


class SyntaxTests(unittest.TestCase):
    def test_threshold_and_iteration(self):
        # Include the boundary, not just values strictly above and below it.
        self.assertEqual(describe_scores([59, 60, 61]), [
            "59: retry", "60: pass", "61: pass"
        ])

    def test_empty_input(self):
        self.assertEqual(describe_scores([]), [])

    def test_language_basics_example_runs_and_reports_its_results(self):
        # Exercise the entry point, including formatting and negative division.
        result = subprocess.run(
            [sys.executable, "-m", "module_02_syntax.language_basics"],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.stdout.splitlines(), [
            "Hello, Ada",
            "Hash inside text: #",
            "Values: 30, 7.5, True, None",
            "Types: int, float, bool, NoneType",
            "Arithmetic: 10, 4, 21, 2.33",
            "Floor division and remainder: -3, 2",
            "Power: 8",
            "Logic: False, True, True",
            "Comparison: True",
            'Quote: "Hello"',
            "Two lines:",
            "first",
            "second",
            "Ada is learning Python.",
            "Formatted score: 7.5",
        ])
