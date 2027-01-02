import unittest
from reports import documents
from reports.commands import preview

HEAD = """---
id: TEST
title: "Document"
version: "1.0.0"
status: Active
owner: Tester
language: vi
updated_at: "2027-01-01T00:00:00Z"
updated_by: test
device: test
"""


class Documents(unittest.TestCase):
    def test_authored(self):
        text = HEAD + "---\nGhi chú\r\n"
        meta, result = preview(text, dict(required=set()))
        self.assertEqual(meta["document_mode"], "AUTHORED")
        self.assertEqual(text, result)

    def test_metadata(self):
        for line in ("id: OTHER", "report: QA", "document_mode: INVALID", "document_mode: HYBRID"):
            with self.assertRaises(ValueError):
                documents.parse(HEAD + line + "\n---\n")

    def test_required_extension(self):
        with self.assertRaises(ValueError):
            documents.parse(HEAD + "---\n", {"custom"})

    def test_lost_mode(self):
        with self.assertRaises(ValueError):
            preview(HEAD + "---\n<!-- CORE:BEGIN QA -->", dict(required=set()))
