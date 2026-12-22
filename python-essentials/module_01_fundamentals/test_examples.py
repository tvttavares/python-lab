import subprocess
import sys
import unittest

from module_01_fundamentals.examples import greeting


class FundamentalsTests(unittest.TestCase):
    def test_greeting(self):
        self.assertEqual(greeting("Ada"), "Hello, Ada!")

    def test_module_accepts_an_argument(self):
        # A separate process exercises the actual command-line entry point.
        result = subprocess.run(
            [sys.executable, "-m", "module_01_fundamentals.examples", "Ada"],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.stdout.strip(), "Hello, Ada!")

    def test_import_does_not_run_main(self):
        result = subprocess.run(
            [sys.executable, "-c", "import module_01_fundamentals.examples"],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.stdout, "")
