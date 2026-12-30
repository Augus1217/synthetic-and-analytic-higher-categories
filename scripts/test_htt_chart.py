import unittest
from datetime import datetime, timedelta
from xml.etree import ElementTree

import htt_chart


class ChartTests(unittest.TestCase):
    def test_jst_boundary_and_last_revision(self):
        def git(command, *args):
            if command == "rev-parse":
                return "false"
            if command == "log":
                return "97200 new\n54000 midnight\n53999 old"
            return {"old:ledger": "status\nproved\n",
                    "midnight:ledger": "status\nopen\n",
                    "new:ledger": "status\nproved\nreused\nopen\n"}[args[0]]

        rows = htt_chart.revision_counts(git, "new", "ledger")
        midnight = datetime(1970, 1, 2, tzinfo=htt_chart.JST)
        self.assertEqual(rows, [(midnight - timedelta(seconds=1), 1, 1, 1, 0, 0),
                                (midnight, 0, 0, 1, 0, 0),
                                (midnight + timedelta(hours=12), 1, 2, 3, 0, 0)])
        svg = htt_chart.render(rows)
        self.assertIn("440.0,116.0 440.0,336.0 625.0,189.3", svg)
        for label in ("0%", "100%", "66.7%", "33.3%"):
            self.assertIn(f">{label}</text>", svg)

    def test_long_history_keeps_points_and_evenly_spaced_labels(self):
        start = datetime(2026, 12, 10, tzinfo=htt_chart.JST)
        rows = [(start + timedelta(hours=6*i), 1, 2, 3) for i in range(121)]
        root = ElementTree.fromstring(htt_chart.render(rows))
        self.assertEqual(len(root.findall(".//{*}circle")), 2 * len(rows))
        ticks = [float(t.get("x")) for t in root.findall(".//{*}text") if t.get("y") == "363"]
        self.assertEqual(len(ticks), 11)
        for a, b in zip(ticks, ticks[1:]):
            self.assertAlmostEqual(b - a, 740 * 3 / 31, delta=0.11)

    def test_refutations_are_below_proofs_and_empty_bands_have_no_label(self):
        day = datetime(2026, 12, 10, tzinfo=htt_chart.JST)
        rows = [htt_chart.ResolutionPoint(day, 1, 1, 2, 0, 0),
                htt_chart.ResolutionPoint(day + timedelta(days=1), 1, 1, 2, 1, 0)]
        svg = htt_chart.render_resolution(rows)
        root = ElementTree.fromstring(svg)
        bands = [p.get("fill") for p in root.findall(".//{*}polygon")]
        self.assertEqual(bands, ["#ffdab7", "#e8f1fd"])
        self.assertIn("Refuted 50.0%", svg)
        self.assertIn("Lean proof coverage 50.0%", svg)
        self.assertNotIn("Out of scope 0.0%", svg)

    def test_incomplete_history(self):
        for result in ("true", ""):
            with self.assertRaises(SystemExit):
                htt_chart.revision_counts(lambda *args: result, "pin", "ledger")

    def test_resolution_uses_row_outcomes_and_reaches_one_hundred(self):
        def git(command, *args):
            if command == "rev-parse":
                return "false"
            if command == "log":
                self.assertEqual(args[-2:], ("--", "ledger"))
                return "90000 complete\n60000 partial\n32400 start"
            return {
                "start:ledger": "status\n" + "planned\n" * 8,
                "partial:ledger": "status\nproved\nreused\nrefuted\nexcluded\nplanned\nblocked\ndeferred\nexternal\n",
                "complete:ledger": "status\n" + "proved\n" * 5 + "reused\nrefuted\nexcluded\n",
            }[args[0]]

        rows = htt_chart.revision_counts(git, "complete", "ledger")
        self.assertEqual([row.resolved for row in rows], [0, 4, 8])
        self.assertEqual([row.covered for row in rows], [0, 2, 6])
        svg = htt_chart.render_resolution(rows)
        root = ElementTree.fromstring(svg)
        self.assertEqual([circle.get("cy") for circle in root.findall(".//{*}circle")], ["226.0", "116.0"])
        self.assertEqual([band.get("fill") for band in root.findall(".//{*}polygon")],
                         ["#ffdab7", "#e4e4e7", "#e8f1fd"])
        self.assertEqual(root.findall(".//{*}text")[-1].text, "100%")
        self.assertIn("Lean proof coverage 75.0%", svg)
        self.assertIn("Out of scope 12.5%", svg)

    def test_near_completion_cannot_round_to_one_hundred(self):
        self.assertEqual(htt_chart.resolution_percent(9999, 10000), "99.9%")
        self.assertEqual(htt_chart.resolution_percent(10000, 10000), "100%")

    def test_single_zero_coverage_day(self):
        rows = [(datetime(2026, 12, 10, tzinfo=htt_chart.JST), 0, 0, 1)]
        root = ElementTree.fromstring(htt_chart.render(rows))
        self.assertEqual(len(root.findall(".//{*}polyline")), 2)
