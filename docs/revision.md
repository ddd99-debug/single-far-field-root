# How much of a review survives a change?

[Read the erratum](../paper/erratum.md) · [Inspect the historical hunk](../examples/line-1364.diff.txt) · [See the implementation](../replay/revision.py)

The original estimate at line 1364 placed a derivative on a product while retaining a bound in the original input norm. Two audit reports identified the same passage. The repair distinguishes differentiating the operator from differentiating its input. A check on the old paragraph gives no automatic credit to the replacement.

## Reproduce the measurement

~~~sh
python -B -m replay.audit
python -B -m replay.audit --json
python -B -m unittest discover -s tests -v
~~~

The [audit](../replay/audit.py) reads the [ten chosen reports](../examples/c093.json) through their digest records. It counts a report once, only against its exact subject, and rejects duplicate identities. The denominator consists of the ten selected records. It excludes drafts, retries and reviews outside this case.

| Version | Reports attached | What they cover |
| --- | ---: | --- |
| C093 submission | 8 | Two full readings, one service return, five first reports from C094 |
| C095 minimal correction | 0 | A reproducible change of text. None of these reports has this file as its subject. |
| C095 v003 | 2 | Editorial equivalence and package checks |

There are two different checks on the correction.

1. **Anyone with this tree** can parse the single hunk beginning at 1361, recover its 12 original and 22 replacement lines and hash line 1364 with its final LF. Compare the two spans with [their recorded identities](../examples/revision.json). The [edition table](../history/editions.tsv) and [line ranges](../history/edits.tsv) then locate the differences between the historical TeX and the current reader edition. The audit recomputes the new side of each range.
2. **An authorized examiner** can add `--source` followed by the original frozen proof file. The command verifies the full source hash, applies the change at its declared location in memory and checks the entire resulting proof. Ordinary runs explicitly say that the full preimage was not supplied. The edited TeX is a separate representation. Comparing the two arguments requires mathematical reading.

## A negative control

Change one character in a copy of the [patch](../examples/line-1364.diff.txt). Run `python -B -m replay.audit --patch changed.txt`. Expect a nonzero exit and `patch identity`. The tests also exercise an intact hunk at the wrong location, a changed newline, a second hunk, stale subjects and duplicated receipts. These are injected faults. The scope mismatch and the derivative correction were historical observations.

## Use the component elsewhere

~~~python
from replay.revision import apply_checked

updated = apply_checked(source_bytes, patch_bytes,
                        original=source_sha256,
                        change=diff_sha256,
                        revised=expected_sha256)
~~~

Supply the three SHA-256 digests from an independently held record. The reader accepts a single unified hunk with explicit positive counts, unchanged start position and LF endings. It treats filenames as labels, opens no paths and never searches for a nearby match. See the [complete small example](../tests/test_revision.py). A party able to replace both a record and its pins can forge apparent agreement. Neither an identity check nor a count of reviews establishes that an estimate is true.

The audit pins both edition tables, checks each changed reader passage and recomputes the historical v003 aggregate from the ordered digests. Sort the source paths, then concatenate the lowercase hexadecimal SHA-256 strings, each followed by LF. The resulting hash must agree with the [case](../examples/c093.json). Original files remain necessary to substantiate the historical column independently.

The [control record](../examples/limits.json) separates permission, configuration and outcomes. The audit compares its proof hash to the submitted target, checks that dispatch changed from zero to one and verifies that one completion left none pending. Each field is a projection of a private record, not a digitally signed attestation.
