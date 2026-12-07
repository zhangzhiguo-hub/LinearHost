import csv
import io
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]

class RankingTests(unittest.TestCase):
    def run_cli(self, text):
        return subprocess.run([sys.executable, str(ROOT / 'rank_scores.py')], input=text, text=True, capture_output=True)

    def test_example(self):
        p = self.run_cli((ROOT / 'examples' / 'demo.csv').read_text())
        self.assertEqual(p.returncode, 0, p.stderr)
        rows = list(csv.DictReader(io.StringIO(p.stdout)))
        self.assertEqual([r['lambda'] for r in rows], ['1', '2', '0'])
        # Medians are (2, 2, 2): 4/2 + 3/2 - 1/2 = 3.
        self.assertAlmostEqual(float(rows[0]['score']), 3.0)

    def test_zero_median(self):
        p = self.run_cli('lambda,Fx,S,A\n0,1,1,0\n1,2,2,0\n')
        self.assertNotEqual(p.returncode, 0)
        self.assertIn('zero median', p.stderr)
        self.assertEqual(p.stdout, '')

    def test_duplicate_numeric_lambda(self):
        p = self.run_cli('lambda,Fx,S,A\n1,1,1,1\n1.0,2,2,2\n')
        self.assertNotEqual(p.returncode, 0)
        self.assertIn('duplicate', p.stderr)

    def test_nonfinite(self):
        p = self.run_cli('lambda,Fx,S,A\n0,NaN,1,1\n')
        self.assertNotEqual(p.returncode, 0)
        self.assertIn('finite', p.stderr)
