import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from audit import audit


class SplitAuditTests(unittest.TestCase):
    def test_reports_all_source_lines_for_normalized_match(self):
        with TemporaryDirectory() as directory:
            train = Path(directory) / "train"
            evaluation = Path(directory) / "eval"
            train.write_text('{"text":"ＡBC"}\n\n{"text":"abc"}\n')
            evaluation.write_text('{"text":" ABC "}\n{"text":"abcd"}\n')
            self.assertEqual(audit(train, evaluation), {
                "evaluation_rows": 2, "overlapping_rows": 1,
                "matches": [{"evaluation_line": 1, "training_lines": [1, 3]}],
            })

    def test_rejects_missing_text(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "data"
            path.write_text('{}\n')
            with self.assertRaisesRegex(ValueError, "data:1"):
                audit(path, path)
