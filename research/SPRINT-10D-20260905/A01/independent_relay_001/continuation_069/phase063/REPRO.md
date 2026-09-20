# Reproducibility and evidence boundaries

No numerical mathematical certificate or solver was used. Proofs are complete analytic arguments.

1. Read S.md/P_CORE.md and the exact SUBMITTED_STATEMENT.md/SUBMITTED_PROOF.md for req1. `assemble.py` assembled exact contiguous predecessor dependencies, preserved newline bytes, and froze the submitted files. It deliberately refuses to replace an existing submission; do not rerun it as an overwrite operation.
2. Read S2.md/P2_CORE.md and the exact _REQ2 submitted objects for the independent cost test. `assemble2.py` similarly preserves source bytes and refuses replacement. PRECOMPAT_UNSUBMITTED files preserve the earlier author formulation; adding the full N(E)⊥ condition was an author strengthening before the sole req2 submission, not a fresh rejection/repair.
3. req1.json/req2.json are exact native tool arguments. CALL_RECORD files record actual dispatch. Returned wrapper objects and each exposed text/structured representation are retained. `bind_return.py 1` or `2` checks request strings, returned statement and object equality and extracts the exact exposed UTF8 text. The initial apply_patch-rendered text adds one LF; it remains separately preserved rather than called byte-identical. No raw HTTP or unexposed verifier prompt is invented.
4. `retrieve_primary.py` actually fetched the permitted arXiv PDF and ran the already-installed pdftotext. See primary/FETCH.json. The filename's v3 suffix is not the actual PDF version: its header is v1; ERRATA records that fact. No external theorem was imported without proof/context.
5. Exact dependency bindings and final CHECKSUMS identify all new files. Frozen older files are only read; no old control/canonical/Git/Goal record was modified.

Native role configuration gpt-6-astra/ultra is observed in HEALTH.exact.json; hidden effective backend remains UNVERIFIED. Native verifier timeout remains3600 seconds; the exposed schema takes statement and proof only. There was no runtime/account/service change, new helper, model fallback or installation. Original formalization NOT_RUN.


## Final integrity reproduction

`final_integrity.py` checks immutable request hashes, exact request strings and returned statement, wrapper/text/structured equality, exact exposed UTF8 and the preserved extra-LF rendition, complete dependency source hashes and contiguous excerpt bytes, and no-pending state. It saves FINAL_CHECK.json then CHECKSUMS.sha256. No mathematical computation or external service is invoked. `--check` performs read-only manifest and evidence verification; no frozen proof or response is rewritten. Do not rerun assemble/finalize_prepare as an overwrite.
