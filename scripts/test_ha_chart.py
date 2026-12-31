import unittest
from datetime import datetime
from unittest.mock import patch
from xml.etree import ElementTree

import ha_chart


class HigherAlgebraTests(unittest.TestCase):
    def test_review_includes_linked_and_verified(self):
        states = ["draft", "reviewed", "linked", "verified"]
        records = [{"ref": str(i), "state": state} for i, state in enumerate(states)]
        catalog = "ref 0 1 2 3 A.1".split()
        counts = ha_chart.chapter_counts(catalog, records)
        self.assertEqual(list(counts), ["0", "1", "2", "3", "A"])
        self.assertEqual(counts["A"], (0, 0, 1))
        self.assertIn("Introduction", ha_chart.chapter_row("0", counts["0"]))
        self.assertEqual(ha_chart.Revision(datetime(2026, 12, 30), "pin", counts).totals, (1, 3, 5))

    def test_chapter_denominators_and_changes(self):
        now = datetime(2026, 12, 30, tzinfo=ha_chart.JST)
        old = ha_chart.Revision(now, "before", {"1": ha_chart.Counts(2, 2, 2)})
        new = ha_chart.Revision(now, "after", {
            "1": ha_chart.Counts(1, 2, 2), "B": ha_chart.Counts(0, 1, 2)})
        with patch.object(ha_chart, "history", return_value=[old, new]):
            lines, _, headline, row = ha_chart.dashboard("pin")
        report = "\n".join(lines)
        self.assertIn("75.0%** · 3 / 4 items reviewed", headline)
        self.assertIn("higher-algebra/blob/pin/catalog/items.csv", row)
        self.assertIn("25.0%** · 1 / 4 verified", row)
        self.assertIn("Chapter 1 | **100% reviewed** · 2 / 2", report)
        self.assertIn("Appendix B | **50.0% reviewed** · 1 / 2<br>**0.0% verified**", report)
        self.assertIn("/compare/before...pin", report)
        self.assertIn("+1 reviewed · -1 verified · +2 catalog items", report)
        with patch.object(ha_chart, "history", return_value=[old]):
            lines, chart, headline, _ = ha_chart.dashboard("pin")
            self.assertNotIn("/compare/", "\n".join(lines))
            self.assertIn("**100%**", headline)
            self.assertIn(">100%</text>", chart)
        with patch.object(ha_chart, "history", return_value=[old, old]):
            self.assertIn("counts unchanged", "\n".join(ha_chart.dashboard("pin")[0]))

    def test_reject_invalid_metadata(self):
        record = {"ref": "1", "state": "verified"}
        for records in ([record, record], [dict(record, ref="2")], [dict(record, state="proved")]):
            with self.assertRaises(ValueError):
                ha_chart.chapter_counts(["ref", "1"], records)
        for catalog in (["ref"], ["ref", "1", "1"]):
            with self.assertRaises(ValueError):
                ha_chart.chapter_counts(catalog, [])

    def test_pinned_chart(self):
        if not (ha_chart.BOOK / ".git").exists():
            self.skipTest("Higher Algebra is not mounted")
        lines, chart, _, _ = ha_chart.dashboard("HEAD")
        root = ElementTree.fromstring(chart)
        reviewed, verified = root.findall(".//{*}g[@stroke]")
        self.assertEqual((reviewed.get("stroke"), reviewed.get("stroke-dasharray")), ("#737373", "2 5"))
        self.assertEqual((verified.get("stroke"), verified.get("stroke-dasharray")), ("#155bc4", "none"))
        area = root.find(".//{*}polygon")
        self.assertEqual(area.get("fill"), "#cce2ff")
        points = area.get("points").split()
        self.assertEqual(points[1:-1], verified.find("{*}polyline").get("points").split())
        self.assertTrue(points[0].endswith(",336") and points[-1].endswith(",336"))
        self.assertIn("Reviewed", chart)
        self.assertIn("Verified", chart)
        self.assertNotIn("reused", chart)
        self.assertIn("(ha.svg)", "\n".join(lines))
