from collections import Counter
import json
import unittest

import source_corrections as sc

HTT, CISINSKI, RV = (s["ref"] for s in sc.SOURCES)


class Passages(unittest.TestCase):
    def test_ranges_and_suffix_lists(self):
        known = {f"A.2.9.{i}" for i in range(10, 27)}
        found, unknown = sc.passages("A.2.9.14–17, .19–20, .22(ii), .23, .26<br>IAS pp. 837–842", HTT, known)
        self.assertEqual(found, [f"A.2.9.{i}" for i in (14, 15, 16, 17, 19, 20, 22, 23, 26)])
        self.assertEqual(unknown, [])

    def test_boundaries_and_equation_labels_are_not_items(self):
        known = {"7.3.6.10", "4.1.12", "B.3.2"}
        self.assertEqual(sc.passages("(ZR3) before Prop. 7.3.6.10", HTT, known), ([], []))
        self.assertEqual(sc.passages("§4.1.12 and square (4.1.13.1)", CISINSKI, known), (["4.1.12"], []))
        self.assertEqual(sc.passages("Equation (B.3.2)", RV, known), ([], []))

    def test_other_sources_and_unknown_items(self):
        self.assertEqual(sc.passages("Lemmas 2.4.37–38", CISINSKI, {"2.4.37"}), (["2.4.37"], ["2.4.38"]))
        self.assertEqual(sc.passages("Exercise 3.1.i; Lemma 3.1.1", RV, {"3.1.i", "3.1.1"}),
                         (["3.1.i", "3.1.1"], []))

    def test_note_links_keep_repository_guesses_apart(self):
        links, bare = sc.note_links("Hub #781 and hub issue #1869. Book PR #1258; follow-up #2761.")
        self.assertEqual([u.rsplit("/", 3)[1:] for u in links],
                         [["higher-topos-theory", "pull", "1258"],
                          ["synthetic-and-analytic-higher-categories", "issues", "781"],
                          ["synthetic-and-analytic-higher-categories", "issues", "1869"]])
        self.assertEqual(bare, [2761])


class Markdown(unittest.TestCase):
    def test_higher_algebra_follows_the_profile_revision(self):
        old = list(sc.report_only_guides({"profile/finding/papers.md"}))
        self.assertEqual([row[0] for row in old], ["papers", "synthetic-category-theory"])
        self.assertIn("Higher Algebra", old[0][1])
        current = list(sc.report_only_guides({"profile/finding/ha.md", "profile/finding/papers.md"}))
        self.assertEqual([row[0] for row in current], ["ha", "papers", "synthetic-category-theory"])
        self.assertNotIn("Higher Algebra", current[1][1])

    def test_htt_history_separates_row_dispositions(self):
        statuses = ("proved", "reused", "refuted", "blocked", "blocked", "excluded", "deferred", "external")
        header = ",".join(sc.FIELDS) + "\n"
        ledger = header + "".join(f"1.1.1.{i},Lemma,1.1.1,1,1,{status},,Note\n"
                                  for i, status in enumerate(statuses, 1))
        data = json.loads(sc.OUT_JSON.read_text(encoding="utf-8"))
        for planned in (0, 1):
            rows = sc.read_ledger(ledger + "1.1.1.9,Lemma,1.1.1,1,1,planned,,Note\n" * planned)
            counts = Counter(row["status"] for row in rows.values())
            data["htt_ledger_history"][-1].update(rows=len(rows), counts=dict(counts))
            self.assertIn("- 1 proved · 1 reused · 1 refuted · 1 excluded · 1 deferred · 1 external"
                          f" · 2 blocked · {planned} planned\n", sc.markdown(data))
        with self.assertRaises(ValueError):
            sc.read_ledger(ledger.replace("external", "unknown"))
        with self.assertRaises(ValueError):
            sc.read_ledger(ledger, statuses=sc.SHARED_STATUSES)

    def test_chapters_keep_ledger_order_and_separate_appendices(self):
        rows = [{"ref": ref} for ref in ("3.1.1", "3.1.2", "10.1.1", "A.1.1")]
        self.assertEqual(list(sc.chapters("riehl-verity", rows)), [
            ("Riehl–Verity · Chapter 3", rows[:2]),
            ("Riehl–Verity · Chapter 10", rows[2:3]),
            ("Riehl–Verity · Appendix A", rows[3:]),
        ])

    def test_checked_in_snapshot_preserves_all_ledger_links(self):
        data = json.loads(sc.OUT_JSON.read_text(encoding="utf-8"))
        page = sc.markdown(data)
        self.assertEqual(page, sc.OUT_MD.read_text(encoding="utf-8"))
        self.assertEqual(page.count("<details>"), page.count("</details>"))
        for items in data["items"].values():
            for item in items:
                self.assertEqual(page.count(f"]({item['ledger']})"),
                                 1 + len(item.get("recorded_evidence", [])), item["ref"])


class Evidence(unittest.TestCase):
    RECORD = {
        "source": "htt", "ref": "5.4.7.12",
        "work_unit": sc.HUB + "/issues/4630", "erratum": sc.HUB + "/issues/3700",
        "repair_pr": sc.BASE + "higher-topos-theory/pull/2248", "repair_pr_head": "a" * 40,
        "integration_pr": sc.BASE + "higher-topos-theory/pull/2358", "integration_commit": "b" * 40,
        "files": ["HigherToposTheory/M.lean"],
        "printed_statement": "HigherToposTheory.Printed", "refutation": "HigherToposTheory.not_printed",
        "corrected_statement": "HigherToposTheory.N.corrected",
    }
    ROWS = {"5.4.7.12": {"status": "refuted", "lean_declarations":
                         "HigherToposTheory.Printed | HigherToposTheory.not_printed | HigherToposTheory.N.corrected"}}
    TREE = {"HigherToposTheory/M.lean": "0" * 40}
    DECLS = {"HigherToposTheory/M.lean": ["Printed", "not_printed", "N.corrected"]}

    def read(self, rows=None, tree=None, decls=None, **changes):
        text = json.dumps({"records": [dict(self.RECORD, **changes)]})
        return sc.read_evidence(text, rows or self.ROWS, self.TREE if tree is None else tree, decls or self.DECLS)

    def test_record_is_attached_with_declaration_files(self):
        (entry,) = self.read()["5.4.7.12"]
        self.assertEqual(set(entry["declaration_files"].values()), {"HigherToposTheory/M.lean"})
        self.assertEqual(len(entry["declaration_files"]), 3)

    def test_record_must_match_the_pin(self):
        with self.assertRaises(ValueError):   # row is not refuted
            self.read(rows={"5.4.7.12": dict(self.ROWS["5.4.7.12"], status="proved")})
        with self.assertRaises(ValueError):   # file absent at the pin
            self.read(tree={})
        with self.assertRaises(ValueError):   # declaration absent from the file
            self.read(decls={"HigherToposTheory/M.lean": ["Printed", "not_printed"]})
        with self.assertRaises(ValueError):   # declaration absent from the row
            self.read(refutation="HigherToposTheory.other")
        with self.assertRaises(ValueError):   # abbreviated revision
            self.read(integration_commit="216d3e0c")


if __name__ == "__main__":
    unittest.main()
