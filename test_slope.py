import json
from pathlib import Path
import unittest

import slope as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_example(self):
        self.assertEqual(model.analyze(self.sample), json.loads(Path(__file__).with_name("result.json").read_text()))

    def test_incomplete_row(self):
        self.sample["zones"][0].pop()
        with self.assertRaises(ValueError):
            model.analyze(self.sample)

    def test_plane_and_halo(self):
        r = model.analyze(self.sample)
        self.assertEqual(r["slope_pct"][1],[None,10,25,40,None])
        self.assertEqual(r["zones"]["B"]["steep_ha"],0.02)


if __name__ == "__main__":
    unittest.main()
