"""Compare the installed product entry points to the frozen pre-migration CLI."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

BASELINE = Path(__file__).resolve().parents[2] / 'docs/evaluations/migration_baseline'


class CliTranscriptBaselineTests(unittest.TestCase):
    def test_entrypoints_match_baseline(self):
        cases = (
            ('cli-seed42', ['--seed', '42'], 'HELP\nLOOK\nSTATUS\nINVALID\nMOVE N\nQ\n', 0),
            ('cli-eof', ['--seed', '42'], '', 0),
            ('cli-no-args', [], '', 0),
            ('cli-invalid', ['--seed', 'invalid'], '', 2),
        )
        console = Path(sys.executable).parent / 'galactic-exodus'
        for name, args, stdin, exit_code in cases:
            for entry in ([sys.executable, '-m', 'galactic_exodus'], [str(console)]):
                with self.subTest(case=name, entry=entry):
                    result = subprocess.run(entry + args, input=stdin, text=True, capture_output=True)
                    expected_stdout = (json.loads((BASELINE / f'{name}.stdout.json').read_text())
                                       if name in ('cli-seed42', 'cli-eof')
                                       else (BASELINE / f'{name}.stdout.txt').read_text())
                    expected_stderr = (BASELINE / f'{name}.stderr.txt').read_text()
                    if name in ('cli-no-args', 'cli-invalid'):
                        # argparse's program name follows the invoked entry point.
                        prog = '__main__.py' if len(entry) > 1 else 'galactic-exodus'
                        expected_stderr = expected_stderr.replace('integrated_play.py', prog)
                    self.assertEqual(result.returncode, exit_code)
                    self.assertEqual(result.stdout, expected_stdout)
                    self.assertEqual(result.stderr, expected_stderr)
