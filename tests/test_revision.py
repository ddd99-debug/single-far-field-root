from unittest import TestCase
from replay.revision import digest, apply_checked, coverage, spans
from replay.audit import audit, PATCH

BASE = b"start\nold\nend\n"
NEXT = b"start\nnew\nmore\nend\n"
DIFF = b"--- a\n+++ b\n@@ -2,1 +2,2 @@\n-old\n+new\n+more\n"


class Revision(TestCase):
    def run_patch(self, source=BASE, diff=DIFF, result=NEXT):
        return apply_checked(source, diff, original=digest(BASE),
                             change=digest(diff), revised=digest(result))

    def test_full(self):
        self.assertEqual(self.run_patch(), NEXT)

    def test_source_change(self):
        with self.assertRaisesRegex(ValueError, "source identity"):
            self.run_patch(BASE + b"\n")

    def test_wrong_location(self):
        with self.assertRaisesRegex(ValueError, "context"):
            self.run_patch(diff=DIFF.replace(b"-2,1 +2", b"-1,1 +1"))

    def test_result_change(self):
        with self.assertRaisesRegex(ValueError, "result identity"):
            self.run_patch(result=NEXT.rstrip())

    def test_truncated(self):
        with self.assertRaisesRegex(ValueError, "counts"):
            spans(DIFF[:-6])

    def test_extra_hunk(self):
        with self.assertRaisesRegex(ValueError, "format"):
            spans(DIFF + DIFF)

    def test_crlf(self):
        with self.assertRaisesRegex(ValueError, "source identity"):
            self.run_patch(BASE.replace(b"\n", b"\r\n"))

    def test_patch_change(self):
        with self.assertRaisesRegex(ValueError, "patch identity"):
            apply_checked(BASE, DIFF + b" ", original=digest(BASE),
                          change=digest(DIFF), revised=digest(NEXT))

    def test_historical_line(self):
        start, old, _ = spans(PATCH.read_bytes())
        self.assertEqual((start, len(old.splitlines())), (1361, 12))
        res = audit()
        self.assertFalse(res["full_input_checked"])
        self.assertEqual(res["reports_by_exact_target"], {"submitted": 8, "fixed": 0, "v003": 2})

    def test_no_inheritance(self):
        self.assertFalse(coverage([("v1", "reader", "one", "report")],
                                  "two", {("v1", "reader")}))

    def test_duplicate_cross_version(self):
        with self.assertRaisesRegex(ValueError, "duplicate receipt"):
            coverage([("v1", "reader", "one", "report"), ("v2", "reader", "two", "report")],
                     "one", {("v1", "reader")})

    def test_wrong_scope(self):
        with self.assertRaisesRegex(ValueError, "unexpected scope"):
            coverage([("v1", "reader", "one", "report")], "one", {("v2", "reader")})

    def test_mixed_endings(self):
        with self.assertRaisesRegex(ValueError, "LF required"):
            spans(DIFF.replace(b"+new\n", b"+new\r\n"))

    def test_missing_edit(self):
        from replay.audit import ROOT, read_table
        rows = (ROOT / "history" / "edits.tsv").read_bytes().splitlines(keepends=True)
        changed = b"".join(x for x in rows if b"certificate.tex\t61\t" not in x)
        self.assertNotEqual(len(changed), sum(map(len, rows)))
        with self.assertRaisesRegex(ValueError, "table identity"):
            read_table("edits.tsv", changed)

    def test_historical_digest(self):
        from replay.audit import ROOT, read_table
        original = (ROOT / "history" / "editions.tsv").read_bytes()
        i = original.index(b"main.tex\t") + len(b"main.tex\t")
        altered = original[:i] + (b"1" if original[i:i+1] == b"0" else b"0") + original[i+1:]
        with self.assertRaisesRegex(ValueError, "table identity"):
            read_table("editions.tsv", altered)

    def test_aggregate(self):
        from replay.audit import edition
        with self.assertRaisesRegex(ValueError, "v003 aggregate"):
            edition("0" * 64)
