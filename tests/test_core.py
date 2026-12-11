import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import compare
class DriftWatchTests(unittest.TestCase):
 def test_regression(self): self.assertFalse(compare({"accuracy":.9},{"accuracy":.8},.02)["passed"])
 def test_improvement(self): self.assertTrue(compare({"accuracy":.8},{"accuracy":.9},.02)["passed"])
 def test_missing_metric_ignored(self): self.assertTrue(compare({"accuracy":.8},{"loss":.2})["passed"])
