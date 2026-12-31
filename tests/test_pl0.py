import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARSER_DIR = ROOT / "Parser"


class TestPL0CompilerFrontend(unittest.TestCase):
    def test_parser_runs_cleanly_on_sample_pl0(self) -> None:
        proc = subprocess.run(
            [sys.executable, "parser.py"],
            cwd=PARSER_DIR,
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)
        self.assertIn("token  const  number  0  parsed successfully in func block", proc.stdout)
        self.assertIn("token  var  number  10  parsed successfully in func block", proc.stdout)
        self.assertIn("token  procedure  number  22  parsed successfully in func block", proc.stdout)
        self.assertIn("token  :=  number  34  parsed successfully in ident procedure (statement)", proc.stdout)
        self.assertIn("9 * 35", proc.stdout)


if __name__ == "__main__":
    unittest.main()
