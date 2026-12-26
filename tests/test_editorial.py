import unittest
from pathlib import Path
from editorial.validate import normalize, validate

class EditorialTests(unittest.TestCase):
    def test_normalization(self):
        self.assertEqual(normalize("  BONJOUR   monde "), "bonjour monde")
    def test_catalogue(self):
        self.assertEqual(validate(sorted(Path("editorial").glob("blog-drafts*.md"))), [])
    def test_empty_catalogue(self):
        self.assertTrue(validate([]))
