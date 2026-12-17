"""Run from the disposable project after case 1 in EVALS.md."""

import subprocess
import sys
import unittest


class GeneratedCLI(unittest.TestCase):
    def test_sums_cents_from_stdin(self):
        for amounts, expected in (("175\n25\n", "200"), ("9\n0\n12\n", "21")):
            with self.subTest(amounts=amounts):
                result = subprocess.run(
                    [sys.executable, "-B", "total.py"],
                    input=amounts,
                    text=True,
                    capture_output=True,
                    timeout=5,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout.strip(), expected)


if __name__ == "__main__":
    unittest.main()
