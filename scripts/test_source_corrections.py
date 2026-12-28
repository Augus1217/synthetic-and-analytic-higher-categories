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


if __name__ == "__main__":
    unittest.main()
