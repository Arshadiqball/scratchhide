import tempfile, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import reviewersplit

class ReviewerSplitTests(unittest.TestCase):
    def test_reviewer_sees_only_diff_and_spec(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            reviewersplit.write_author(root, "private reasoning", "diff text", "spec text")
            view = reviewersplit.reviewer_view(root)
            self.assertEqual(set(view), {"diff", "spec"})
            self.assertNotIn("private", view["diff"])
            self.assertEqual(view["spec"], "spec text")

    def test_scratch_stays_on_disk_for_the_author(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            reviewersplit.write_author(root, "private reasoning", "diff", "spec")
            self.assertIn("private", (root / "author" / "scratch.md").read_text(encoding="utf-8"))

    def test_blank_diff_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                reviewersplit.write_author(Path(tmp), "scratch", " ", "spec")

    def test_missing_files_raise(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                reviewersplit.reviewer_view(Path(tmp))

if __name__ == "__main__":
    unittest.main()
