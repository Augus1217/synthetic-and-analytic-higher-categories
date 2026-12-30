import unittest
from datetime import datetime
from unittest.mock import patch
from xml.etree import ElementTree

import shared_books as books
from htt_chart import JST, ResolutionPoint


class SharedHistoryTests(unittest.TestCase):
    def test_initial_pin(self):
        later = datetime(2026, 12, 22, 14, tzinfo=JST)
        lines, charts, table, window = books.dashboard(books.BASE, [(later, 1, 1, 1)])
        self.assertEqual(window, (datetime(2026, 12, 10, tzinfo=JST), 13))
        self.assertIn("11.30%", " ".join(lines))
        self.assertIn("5.19%", " ".join(lines))
        self.assertNotIn("Ledger resolution", " ".join(lines))
        self.assertIn("| **11.3%** · 124 / 1,097 covered<br>72 proved in Lean · 52 reused |", table[0])
        self.assertIn("| **5.2%** · 44 / 848 covered<br>2 proved in Lean · 42 reused |", table[1])
        self.assertEqual(set(charts), {"rv.svg", "cisinski.svg"})
        for name, svg in charts.items():
            root = ElementTree.fromstring(svg)
            self.assertEqual(root.get("viewBox"), "0 0 900 410")
            self.assertEqual(len(root.findall(".//{*}polyline")), 2)
            self.assertIn("2026-12-10 – 2026-12-22", svg)
            self.assertIn('cx="98.5"', svg)
            self.assertIn(f"({name})", " ".join(lines))
            self.assertIn(books.BASELINE[name[:-4]][0], svg)

    def test_first_actual_day_overrides_estimate(self):
        stamp = int(datetime(2026, 12, 18, 12, tzinfo=JST).timestamp())

        def git(cmd, *args):
            if cmd == "ls-tree":
                return "ledger"
            if cmd == "rev-parse":
                return "false"
            if cmd == "log":
                self.assertEqual(args[-3], "new")
                return f"{stamp} newest\n{stamp-1} older"
            self.assertIn(args[0], ("newest:docs/ledgers/rv.csv", "older:docs/ledgers/rv.csv"))
            return "status\nproved\nreused\nblocked\nplanned\n"

        with patch.object(books, "git", git):
            _, rows, _ = books.history("rv", "new")
        self.assertEqual(len(rows), 10)
        self.assertEqual(rows[-1], (datetime(2026, 12, 18, 12, tzinfo=JST), 1, 2, 4, 0, 0))

    def test_shared_ledger_with_refuted_and_excluded_items_uses_resolution_chart(self):
        day = datetime(2026, 12, 22, tzinfo=JST)
        rv = [ResolutionPoint(day, 1, 1, 4, 1, 1)]
        cisinski = [ResolutionPoint(day, 1, 1, 4, 0, 0)]
        with patch.object(books, "history", side_effect=[
            ("Riehl–Verity", rv, "docs/ledgers/rv.csv"),
            ("Cisinski", cisinski, "docs/ledgers/cisinski.csv"),
        ]):
            lines, charts, table, _ = books.dashboard("pin", [(day, 1, 1, 4)])
        self.assertIn("**75.0%** · 3 / 4 items resolved", "\n".join(lines))
        self.assertIn("**Lean proof coverage** — **25.0%** (1 / 4)", lines)
        self.assertIn("Out of scope 25.0%", charts["rv.svg"])
        self.assertIn("Riehl–Verity ledger resolution", charts["rv.svg"])
        self.assertNotIn("ledger resolution", charts["cisinski.svg"])
        self.assertIn("**25.0%** · 1 / 4 covered", table[0])

    def test_deleted_ledger_is_not_silently_replaced(self):
        with patch.object(books, "git", side_effect=["", "old commit"]):
            with self.assertRaises(SystemExit):
                books.history("rv", "deleted")
