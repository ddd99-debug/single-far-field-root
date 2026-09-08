# c006 actual Git publication validator

`validate_continuation.py` validates publication inventory and preserved bytes. It does not assess mathematical correctness, infer a native verdict, inspect source code for reassuring words, or mark the original Goal complete.

## Target and intended inventory

The required `--tree index` mode reads stage-zero entries from `git ls-files --stage -z`, rejects unmerged and intent-to-add entries, and reads their exact blobs using `git cat-file --batch`. The required `--tree HEAD` alternative resolves HEAD to a fixed commit and reads `git ls-tree -r -z` plus its blobs. Neither mode uses `git ls-files --others`, a filesystem walk, or local source-file existence to count publication. Ignored or untracked numerical files cannot pass merely because they exist on disk.

The actual selected tree must contain both the relay-root and c006 `CHECKSUMS.sha256`. Each manifest's path set must equal the actual selected-tree path set for that scope, excluding only that scope's own `CHECKSUMS.sha256`. Every claimed hash is compared against its Git blob. Both selected manifests must also equal the local intended manifest bytes, checked again at the end, so an outdated staged manifest cannot substitute for the newly prepared intended inventory.

Counts are precise:

* Total published relay files = root checksum row count + 1.
* Published c006 files = c006 checksum row count + 1.
* The root checksum list includes c006/CHECKSUMS.sha256 as an ordinary file.
* Nested historical checksum files and all validator code/notes are ordinary inventoried files. There is no blanket checksum-file exemption.
* New relay files = selected relay paths minus the 1357 baseline paths; the three recovered c005 logs are included in this difference.

The validator writes only stdout. It creates no report file, checksum file, cache or self-hash cycle. Prefer `python -B`. If the controller chooses to publish a captured output file, that file must be deliberately added to the intended inventory and staged like every other new public file; an untracked captured output is never counted by this script.

## Immutable baseline and correction

The baseline is pinned to commit `3b420c22594b469f8ada25526c367f50263ac9ad`. Its actual Git tree must contain exactly 1357 relay files. The selected c006 `PUBLISHED_BASELINE.json` must enumerate exactly that set and match every baseline blob hash, preventing a locally cached manifest from redefining what had been published.

The only allowed existing-path content changes are exactly `.gitattributes`, `CHECKSUMS.sha256`, `PR_BODY.md`, `RESULT.md`, `RESUME.md`, and `VERIFICATION_INDEX.md`. All 1351 other baseline relay files retain their original blobs and modes. The six original rolling files must also be published byte-for-byte under c006/baseline_controller, with exactly those six snapshot names. The script permits a rolling file to remain unchanged; it does not require unnecessary changes just to reach six.

The three previously ignored c005 numeric logs are pinned individually by path, SHA256 and byte count, and each must now exist as an actual selected-tree blob. They must be absent from the old baseline. The selected inventory-correction JSON must match the same exact three frozen values and the 1357/1360 count correction.

The full repository target is compared to the full baseline tree, not just to the relay subset: every changed or added path must be inside the prescribed relay, no previously published path may be deleted, and no `.runtime` component may occur anywhere in the selected repository tree. Relay symlinks and gitlinks are rejected. Public export-inventory destinations are hashed from selected Git blobs; private provenance source paths are never counted as published.

The index listing and HEAD are checked again at completion. A detected concurrent change produces failure and requires a fresh run on a stable target. `--expected-head` pins the full observed HEAD OID in either mode. Optional expected-file-count arguments can bind the publication report's stated counts as well.

## Commands for the controller

After all intended files and both finalized manifests have been staged:

```powershell
python -B .\continuation_006\runtime\validate_continuation.py --tree index --expected-head 3b420c22594b469f8ada25526c367f50263ac9ad
```

After the separately authorized commit, pass its actual full OID:

```powershell
python -B .\continuation_006\runtime\validate_continuation.py --tree HEAD --expected-head FULL_NEW_COMMIT_OID
```

These commands assume the current directory is the relay root. `--expected-public-files N` and `--expected-continuation-files M` are optional strict count checks. The program itself never stages, force-adds, commits, updates refs, writes a Git tree, publishes, or changes files.

Exit 0 means `PASS_PUBLICATION_INTEGRITY` for the selected snapshot only. Exit 1 means the reported concrete check failed. The mathematical goal field always says `NOT_ASSESSED`.

## Actual development checks and their limits

The new source was compiled in memory and imported with `-B`. Fifteen pure checks actually ran: valid checksum inventory, missing claimed file, extra indexed file, wrong indexed bytes, self-checksum rejection, duplicate row rejection, path traversal/absolute-path rejection, duplicate JSON key rejection, stage-zero parsing, unmerged-stage rejection, case collision rejection, HEAD-tree parsing, exact binary batch-blob parsing, and truncated-blob rejection. All behaved as required. No files were created by these tests.

A read-only Git smoke check also actually read the pinned 1357-file relay baseline, the then-current index, and an exact sample blob through the new batch parser. It succeeded. This tested command compatibility, not final publication completeness. The old validator was not executed. The controller still must run the complete new validator after preparing the actual stage/commit target; this note does not claim that final validation has already passed.
