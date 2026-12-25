"""Deliberate failures in the projected records, independent of the digest guard."""
import unittest
from replay.timeline import check, read_summary


class TimelineTests(unittest.TestCase):
    def setUp(self):
        self.data = read_summary()
        self.rows = self.data["stages"]

    def test_current(self):
        self.assertEqual(len(check(self.data)), 3)

    def test_late_comment(self):
        self.rows[2]["comment_created"] = self.data["comparison"]["submitted"]
        with self.assertRaisesRegex(ValueError, "time order"):
            check(self.data)

    def test_wrong_head(self):
        self.rows[1]["workflow"][0]["head"] = self.rows[2]["commit"]
        with self.assertRaisesRegex(ValueError, "workflow head"):
            check(self.data)

    def test_wrong_subject(self):
        self.rows[1]["artifacts"]["frozen_input"]["sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "frozen input"):
            check(self.data)

    def test_duplicate_child(self):
        kids = self.rows[0]["children"]
        kids[0] = kids[1]
        with self.assertRaisesRegex(ValueError, "child identity"):
            check(self.data)

    def test_backdated_comment(self):
        self.rows[0]["comment_created"] = self.rows[0]["lead_event"]
        with self.assertRaisesRegex(ValueError, "time order"):
            check(self.data)

    def test_relabelled_edition(self):
        self.data["edition"]["pdf_sha256"] = self.rows[2]["artifacts"]["original_pdf"]["sha256"]
        with self.assertRaisesRegex(ValueError, "reader PDF"):
            check(self.data)

    def test_changed_cutoff(self):
        self.data["comparison"]["submitted"] = "2027-01-01T00:00:00Z"
        with self.assertRaisesRegex(ValueError, "comparison version"):
            check(self.data)
