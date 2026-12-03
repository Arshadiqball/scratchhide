import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scratchhide as gate


class GateTests(unittest.TestCase):
    def test_keeps(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertTrue(gate.ship(folder, "private note", "diff line")["saved"])
    def test_refuses(self):
        with tempfile.TemporaryDirectory() as folder:
            result = gate.ship(folder, "diff line", "diff line")
            self.assertFalse(result["saved"])
            self.assertFalse((Path(folder) / "kept.txt").exists())


if __name__ == "__main__":
    unittest.main()
