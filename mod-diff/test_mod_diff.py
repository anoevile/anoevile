import unittest
from pathlib import Path
from mod_diff import compare

DEMO = Path(__file__).parent / "demo"


class ModDiffTests(unittest.TestCase):
    def test_demo(self):
        self.assertEqual(compare(DEMO / "before", DEMO / "after"), {
            "added": ["lang/zh_CN.json"],
            "removed": ["old.ini"],
            "modified": ["config.ini"],
        })

    def test_same_folder(self):
        self.assertFalse(any(compare(DEMO, DEMO).values()))

    def test_invalid_folder(self):
        with self.assertRaises(NotADirectoryError):
            compare(Path(__file__), DEMO)
