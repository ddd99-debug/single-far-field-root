# When the right bytes carry the wrong label

Run `python -B -m replay case c093` at the repository root. Compare the result with [the expected transcript](../examples/c093.txt). Then run `python -B -m unittest discover -s tests -v`. Everything uses Python's standard library.

[Inspect the real patch](revision.md) and run `python -B -m replay.audit` to see which reports apply to each version.

### A historical failure

The intake record asked for G001–G004. The supplied C080 request 4 covered E1–E3/F, a finite-response and path result. Its bytes were exactly the ones staged. A comparison of the statement with the requested scope exposed the error. The source search did not locate a separately labelled G package. This is a reason to refuse that attribution, not evidence that the mathematics is false.

The notice at 12:38:47 UTC on 1 October records the correction. The first search result followed at 12:40:35. The surviving request list is a later snapshot at 13:01:01. It asks separately for the earlier analytic construction. The 13:08:36 delivery supplied 36 C035 files. Item D02 is an entire 181,220-byte dependency embedded in the submission. The proof made no appeal to the missing G labels.

**What was measured privately.** For each of 36 rows in that delivery, the source Git blob, recorded length and SHA-256, and staged file were compared. All 36 matched. The full embedded text was checked by byte inclusion. This denominator concerns one delivery only.

**What anyone can replay.** [The reduced record](../examples/c093.json) keeps digests, sizes, labels, review targets and event times. It omits personal conversations and full service bodies. [The checker](../replay/core.py) pairs ten records to their subjects and enforces twelve event positions. It can reproduce the exclusion decision from the recorded labels. It cannot read a proof and discover those labels independently.

### Input contract

| Field | Meaning |
| --- | --- |
| `staged` and `manifest` | Two observations of the statement digest |
| `scope_requested` and `scope_observed` | The editorial comparison that the checker must respect |
| `antecedents` | Ordered triples of delivery alias, byte count and digest |
| `reviews` | Stage, function, reviewed version digest and report digest |
| `events` | Name, UTC instant and commit or content reference |
| `v003` | SHA-256 of the twelve original source hashes, each followed by LF, in sorted source-path order |

The line 1364 finding is a historical annotation. Two first reports mention the line and the Leibniz estimate. The recorded line hash includes its final LF. The replay checks both report references, the patch base and the hunk range. It cannot independently diagnose the mathematical error.

The fixture fingerprint in the loader binds the whole serialization. The structural functions `check_events` and `check_reviews` accept explicit policies for other workflows. A self-consistent false semantic label could pass a generic structural policy. The recorded comparison is therefore an input to this experiment.

### Synthetic failures

[Tests](../tests/test_replay.py) change one field or relationship at a time. The unmodified case is the control.

| Mutation | Expected diagnostic |
| --- | --- |
| Replace one input digest | input bytes |
| Retain the digest and accept the wrong label | wrong scope |
| Attach a submission review to v003 | stale review |
| Append an existing event | duplicate event |
| Drop a first report | review coverage |
| Move dispatch after the response | chronology |
| Remove a delivery row | delivery coverage |
| Apply the patch to the wrong version | revision base |
| Move the cited line outside the patch | finding outside patch |
| Substitute a different first report | finding reports |
| Substitute a syntactically valid opaque line digest | fixture fingerprint at the CLI |

To try a mutation, edit a copy of the fixture and supply `--input changed.json`. The command exits nonzero and leaves the reference untouched. No dispatcher, model, server or old session is started. The separate [certificate command](../verification/README.md) actually runs numerical code.
