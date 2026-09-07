# Evidence and reproduction boundaries

Read OVERVIEW_ZH.md, the immutable STATEMENT.md, and then RESULT.md. The complete
statement actually sent to the final native verifier is SCOPED_STATEMENT.md;
SCOPED_PROOF.md is its full proof. The top-level verification.json preserves the
author's exact native MCP return wrapper; its hash matches author PROVENANCE.
The raw native server report is candidate_002/native_verification.json under
verification/. Its bytes differ because the MCP adds statement/endpoint fields
and serializes JSON; all verdict/report/repair fields were checked for equality.
This author-side scoped pass is not a proof of
original A/B or a final nonauthor audit.

Every rejected candidate and its real response remains under verification/.
candidate_001/TRANSPORT_NOTE.json distinguishes its HTTP text hash (LF) from
the archived statement file hash (CRLF). SHA256 manifests here always cover
actual file bytes. Exact semantic HTTP bodies are request.json; statement/proof
text can be resubmitted to the installed native /verify API. Model verification
is not deterministic replay and is not a Lean certificate.

Author files are copied without changing their mathematical text. Paths in
PROVENANCE.json and the author RESUME.md describe the isolated local worker:
results/fixed_incidence/A01_fresh_20260908/ maps to this directory;
feedback/candidate_001/ maps to verification/candidate_001/. Native memory,
downloads, private generation transcripts and pre-repair working archives
remain local and are not published. The exact submitted rejected proofs are
published. Public paper links are in SOURCES.md. Runtime and isolation evidence
is in runtime/RUNTIME.md; runtime/doctor.log is only an installation check.

The exploratory floating-point sphere script is omitted: no computational
existence, exclusion, residual or sampled observation is used as proof evidence.
All stated auxiliary tests in SCOPED_PROOF.md are analytic derivations.

There is no Horizon mathematical run, Lean source, build log or axiom audit
for this packet. FORMALIZATION_BOUNDARY.md states the deferred interfaces and
distinguishes them from the still-unproved physical bridge B1.

For byte verification, run sha256sum -c CHECKSUMS.sha256 in this directory.
RUN_MANIFEST.json hashes all artifacts other than itself and CHECKSUMS.sha256;
CHECKSUMS.sha256 includes the manifest and every other delivered file.
Validate JSON, enforce the Issue 89 write root, run git diff --check, and run
the repository's existing scripts/validate_pr_policy.py with actual PR metadata.
Post-publication check receipts and the immutable PR head are recorded in the
Issue 89 report; they are external to this package to avoid self-referential
commit/checksum assertions.

The task-local .gitattributes treats CRLF as an intentional line ending and
allows the original trailing blank line only in the rejected candidate_001
statement. This preserves its frozen bytes while keeping other whitespace
checks enabled. The sanitized doctor log uses LF and trimmed trailing spaces;
it is an explicitly formatted environment transcript, not a raw proof record.
