# c007 actual Git inventory validator

`validate_continuation.py` is a read-only publication-integrity check,
not mathematical verification. It writes only JSON to stdout. Use `-B`
to avoid bytecode caches. It never stages, commits, writes Git objects,
changes refs/configuration, contacts GitHub, or counts a filesystem walk.

The baseline is the actual Git commit
`c5dfc72faf0fb44435bcc477a8784c32b09254fd`, with exactly **1812** relay
files. Its selected `PUBLISHED_BASELINE.json` must enumerate exactly
those paths and their actual blob SHA256 values. The only rolling
existing paths are `.gitattributes`, `CHECKSUMS.sha256`, `PR_BODY.md`,
`RESULT.md`, `RESUME.md`, and `VERIFICATION_INDEX.md`; even their modes
cannot change. All other baseline blobs/modes remain identical. The
six files under c007/baseline_controller must equal the original six
baseline blobs. Those are backups, not newly invented hash claims.

Every newly added repository path must be under the prescribed
relay's `continuation_007/`. There are **no recovered-log exceptions**;
the three formerly recovered c005 logs are already immutable baseline
files. Any deletion, other repository change, `.runtime` path component,
relay symlink/gitlink, case collision, noncanonical path, unmerged stage,
or intent-to-add entry is rejected.

`--tree index` reads the repository's real stage-zero index with
`ls-files --stage -z`. `--tree HEAD` resolves HEAD once and uses
`ls-tree -r -z`. Both read exact bytes through `cat-file --batch` and
recompute both the Git blob object ID and the SHA256 inventory hash.
Inherited alternate Git directory/index/object-database overrides are
removed; optional locks, replacement objects, lazy fetch and terminal
prompts are disabled. Long-path and fsmonitor settings are child-process
options only. HEAD and, in index mode, the listing are checked again at
completion; detected races fail. `--expected-head` pins a full OID.

Both selected manifests are mandatory: relay-root CHECKSUMS.sha256
and c007/CHECKSUMS.sha256. Each row set must equal the actual selected
Git path set within that scope, excluding **only that manifest itself**.
Every row hashes its actual selected blob. The root includes the c007
manifest; all historical/nested checksum files are ordinary hashed
payloads, including the backup root manifest. There is no blanket
checksum-file exclusion. Both selected manifest bytes must also equal
the local intended manifests, checked again at the end. The executed
validator bytes must equal its selected Git blob. A local untracked
file or new intended manifest cannot be mistaken for published content.

Every file named EXPORT_INVENTORY.json, current or historical, is
checked against selected destination blobs; the current c007 inventory
is mandatory. Every public source reference must also be an actual
selected blob with the declared hash. Private `.runtime` references
are provenance only and are never opened or counted as publication.
Optional byte counts are checked. Canonical EXPORT_BINDING.json files
also bind every selected complete file and exact excerpt hash/length.
Historical binding snapshots remain ordinary immutable evidence, not
declarations that their superseded destination paths are current.

A UTF-8 derivative is distinct from original source bytes. The currently
needed `cp936_to_utf8_lossless` transform must have a separate canonical
binding with `byte_exact:false`, source/export hashes and byte counts.
The validator reconstructs CP936 bytes from the actual UTF-8 blob,
checks the source digest/length, and checks the exact round trip without
opening the private source. Unsupported transformations fail rather
than being silently accepted. Files explicitly named `*.utf8.*` and
inventory rows declaring a transform require such a separate binding.
A derivative cannot also claim to be a byte-exact original or rename.

## Controller commands

After finalizing and staging every intended artifact and both manifests,
from the relay root:

```powershell
python -B .\continuation_007\runtime\validate_continuation.py --tree index --expected-head c5dfc72faf0fb44435bcc477a8784c32b09254fd
```

After the separately authorized commit, use `--tree HEAD` and that
actual new full commit OID. Optional `--expected-public-files N` and
`--expected-continuation-files M` strictly bind the reported counts.
Exit 0 is `PASS_PUBLICATION_INTEGRITY` for only that selected snapshot;
exit 1 reports the failed condition. Mathematics always remains
`NOT_ASSESSED`. A captured report becomes an inventoried file only
through an explicit controller action; it has no checksum exemption.

## Actual development checks and limits

Forty-two pure checks ran against the final logic: exact/missing/extra
checksum paths and bytes, self-hash exclusion, malformed paths and
duplicate JSON/checksum rows, tree/index parsing, unmerged and intent-
to-add stages, case collisions, binary batch parsing/object corruption,
UTF-8 inversion and false original-byte labels, missing public sources,
and the baseline/rolling/new-path/mode/private-path contracts. All
behaved as expected. Tests use in-memory entries, not temporary Git
indices or object writes.

Read-only actual-baseline checks also verified all 1812 relay blob
objects and the 1811-row baseline root manifest, all six historical
export inventories (**788 rows**), three canonical selected bindings
(**112 complete files and 3 excerpts**), and the one separately bound
CP936-to-UTF8 derivative. The six local c007 baseline-controller backups
were compared byte-for-byte with the actual baseline blobs; that local
check did not count those backups as published. The actual index was
read only as a smoke check.

Both real `--tree HEAD` and `--tree index` development invocations
returned **FAIL**, correctly reporting that
`continuation_007/runtime/PUBLISHED_BASELINE.json` was absent from
the selected Git tree despite its local existence. They did not claim
that the current unstaged c007 tree passed. The controller must run
the complete validator again against the final stage and commit.

The private test harness, full development results, and real-mode
stdout/stderr are confined to
`relay/.runtime/continuation_007_validator_tests/`; no development
reports or fixtures were added to the public inventory. This task
changed only this new validator and this design note in public paths.
