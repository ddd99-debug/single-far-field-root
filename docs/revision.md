# Which proof did each reader see?

The draft, the minimal correction and the edited manuscript contain different text. When the sentence about derivatives changed, we had to go back to the subject of each report.

~~~sh
python -B -m replay.audit
~~~

| Manuscript | Reports in the example | Question addressed |
| --- | ---: | --- |
| C093 draft | 8 | Two readers examined the whole argument, Rethlas returned one result, and five readers later revisited the same draft in C094. |
| C095 minimal correction | 0 | The [diff](../examples/line-1364.diff.txt) identifies the change. No selected report reviews this intermediate file separately. |
| C095 edited manuscript (v003) | 2 | One reader compared the arguments. Another checked the contents of the package. |

The [ten reports](../examples/c093.json) enter the calculation through their digests and the digests of the manuscripts they concern. The [program](../replay/audit.py) groups them by subject and rejects duplicate reports. [The mathematical explanation](../paper/erratum.md) shows why the correction works.

## Follow one change

The patch starts at line 1361. Its old passage has 12 lines and its replacement has 22, including context. The program extracts line 1364 with its final newline and compares both passages with [the saved record](../examples/revision.json).

The draft itself stays in the private archive. If you have that file, append `--source path/to/SUBMITTED_PROOF_REQ1.md` to the command. The program verifies it, applies the change in memory and checks the result against the corrected proof. Without the file, expect `Full preimage: not supplied`.

To see what a mismatch looks like, change a character in a copy of the diff and run

~~~sh
python -B -m replay.audit --patch changed.txt
~~~

The command should stop with `patch identity`. The [tests](../tests/test_revision.py) also try moving an intact change to a different line, attaching a stale report and applying the correction to the wrong draft.

## From October to December

The [edition table](../history/editions.tsv) and [changed passages](../history/edits.tsv) compare v003 with the **25 December** [reading copy](../paper/main.pdf). The audit checks the latter against the stored hashes. It computes the v003 identifier by sorting the original source paths and hashing the sequence of lowercase SHA-256 strings, each followed by a line feed.

The [26 December edition](../edition/main.pdf) has a new introduction, citation and prose edits. Its [source](../edition/) is separate so the December 25 checks still refer to the same files.

## Reuse the patch reader

~~~python
from replay.revision import apply_checked

updated = apply_checked(source_bytes, patch_bytes,
                        original=source_sha256,
                        change=diff_sha256,
                        revised=expected_sha256)
~~~

Supply hashes from an independently held copy. [`apply_checked`](../replay/revision.py) accepts one unified diff hunk with explicit positive counts, the same starting line and LF endings. It treats filenames as labels and never searches for a nearby match.
