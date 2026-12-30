import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import check_okf


class DeclarationReferencesTest(unittest.TestCase):
    refs = (
        "rzk_refs:\n  - external/source.rzk.md::zero-object\n"
        "lean_refs:\n  - external/Source.lean::IsZero\n"
    )

    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.page = Path(directory.name) / "topic.md"
        self.companion = self.page.with_suffix(".refs.yml")
        self.page.write_text("---\nrefs_file: topic.refs.yml\n---\n# Topic\n", encoding="utf-8")

    def test_same_declarations_as_inline_lists(self):
        inline, body, errors = check_okf.parse_frontmatter(f"---\n{self.refs}---\n# Topic\n")
        self.assertEqual(errors, [])
        self.companion.write_text(self.refs, encoding="utf-8")
        data, actual_body, errors = check_okf.load_document(self.page)
        self.assertEqual(errors, [])
        self.assertEqual(actual_body, body)
        self.assertEqual(data, {**inline, "refs_file": self.companion.name})

    def test_missing_companion_is_an_error(self):
        _, _, errors = check_okf.load_document(self.page)
        self.assertIn("topic.refs.yml", " ".join(errors))

    def test_rejects_missing_or_scalar_lists(self):
        self.companion.write_text("lean_refs: invalid\n", encoding="utf-8")
        _, _, errors = check_okf.load_document(self.page)
        self.assertIn("rzk_refs", " ".join(errors))
        self.assertIn("lean_refs", " ".join(errors))

    def test_does_not_shadow_inline_references(self):
        self.page.write_text("---\nrefs_file: topic.refs.yml\nlean_refs: []\n---\n", encoding="utf-8")
        self.companion.write_text(self.refs, encoding="utf-8")
        _, _, errors = check_okf.load_document(self.page)
        self.assertIn("duplicate lean_refs", " ".join(errors))

    def test_repeated_key_cannot_clear_the_list(self):
        self.companion.write_text(self.refs + "lean_refs: []\n", encoding="utf-8")
        _, _, errors = check_okf.load_document(self.page)
        self.assertIn("duplicate key 'lean_refs'", " ".join(errors))
