# Final publication-content audit — FROZEN

Initial inspection: 2026-09-09 02:01:16 +08:00 (local clock).
Final content inspection and evidence run: **2026-09-09 02:14:04 +08:00**,
from the actual local clock (2026-09-08 18:14:04 UTC).
The author-generated public text records finalization at
2026-09-08T18:11:54.476741+00:00.
M31 was pending at the initial inspection and has now completed.
No finalizer, native verifier, source certificate or Git command was run by this auditor.

**Disposition: no remaining substantive publication-content defect found.**
This is a bounded author-side content/provenance audit. Final Git preservation,
staged-byte checks, HEAD substitution and CI remain outside its completed scope.
The original mathematical Goal remains UNRESOLVED.

## Bounded read scope

Read the complete private generation scripts .runtime/prepare_final_texts_c005.py and .runtime/finalize_c005.py, and the frozen continuation_005/finite_complex_sources/STATEMENT.md. This is a scope/content review, not an independent re-verification of M31's complete mathematics. The prior draft content audit remains separately frozen in AUDIT_DRAFT.md.

## Exact M31 limits to retain

The finite exact source sum is added to the **same coefficient-one incident plane wave**, with fixed k>0 and real unit direction d. There are finitely many distinct centers in C³, finitely many derivatives per center, and complex constant coefficients.

The domain Ω is a **connected real open subset of R³ containing the exterior of a ball**. Each complex-valued root is single-valued, nonzero and real analytic throughout Ω, satisfies the complex-bilinear identity r_j²=(x−a_j)·(x−a_j), and has the uniform outgoing asymptotic r_j(Rθ)=R−θ·a_j+O(R⁻¹). Complex squared distance is not the Hermitian norm.

The conclusion excludes a nonempty embedded C¹ two-dimensional zero patch **in that domain**. The obstacle consequence assumes the entire boundary and exterior are contained in the stipulated domain. Branch cuts hidden in material alone do not excuse a failed root hypothesis elsewhere on the domain.

The wider explicit amplitude class is the decaying own-center Laurent class stated in the proof, not arbitrary analytic amplitudes. No continuous density, infinite series, approximation limit, arbitrary branch domain, or unrestricted physical uniqueness conclusion is licensed.

## Initial findings reported promptly to the parent

1. The PR_DESCRIPTION generation clause initially omitted the incident plane wave and said finite point multipoles themselves cannot form a zero surface. This is false if taken literally: an outgoing dipole at a real center vanishes on its symmetry plane. Explicitly add the prescribed coefficient-one plane wave in the clause.
2. The M30/M31 scope strings in finalize_c005.py had the same omission. These strings populate VERIFICATION_INDEX, RUN_MANIFEST and STATE_DELTA, so they too must explicitly describe the total field with the plane wave.
3. The phrase “positive outgoing branch” for complex roots is imprecise. State Ω⊂R³ connected and open, containing a ball exterior, and the uniform outgoing root asymptotic instead.
4. RESULT's retained real-center cusp proof paragraph should be identified as the real-monopole stage. Its current placement after the general complex-source theorem can make it look like the argument for nonreal centers. The following separate complex-source paragraph can then describe the M31 extension.

At **2026-09-09 02:02:53 +08:00**, the corrected generator lines were inspected directly. All four findings were resolved in the scripts: PR explicitly adds the coefficient-one plane; M28/M30/M31 scope strings also retain it; branchscope states the real connected open domain and uniform root asymptotic; the mechanism paragraph is marked as the real-center version. Both scripts passed an AST syntax parse without execution. These corrections were then confirmed in the actual final generated text.

A final RESUME wording omission was also reported and corrected by the author.
The stable RESUME now explicitly says that every subsequent finite-source
exclusion concerns the total field with the same coefficient-one incident plane.
The stable ISSUE_REPORT additionally defines M, L>R and B_R and identifies
the shell example as a specified two-dimensional complex trace subspace.
No generated author text was edited by this auditor.

## Static generator safeguards observed

The preparer includes complex-source content only if the exact M31 ledger candidate is correct with zero errors and zero gaps. The finalizer requires the completed ledger to cover every request directory, all transport states FINISHED, and every rejection to be one of the two preserved historical rejected versions with an accepted repair. With M31's current request present, a pending or rejected M31 therefore prevents finalization. The finalizer was inspected only, not executed.

The rolling RESULT link rewrite prefixes its relative result links with continuation_005/ while preserving http(s) links. All 25 local relative targets found across the seven checked final markdown entry points exist, including the rolling RESULT links.

## Actual final text and request consistency

Read the actual generated continuation005 RESULT, RESUME, VERIFICATION_INDEX,
RUN_MANIFEST, STATE_DELTA and ISSUE_REPORT, and rolling PR_BODY. Read the
exact M31 submitted statement and actual response, its complete native_RESULT,
ROOT_ACCEPTANCE, the M30 response, and the saved computation reproduction and
comparison records. Earlier ten responses were read in the preceding audit.
The final byte inventory also binds the rolling RESULT and RESUME.

The completed ledger and generated manifest agree on **12 complete requests:
10 correct/zero errors/zero gaps and 2 wrong**. All 12 request files have their
recorded hashes; their saved statements and proofs match the actual request
fields after newline/outer-whitespace normalization. All 12 saved native
prompt and verdict file hashes match the recorded native bindings. The
saved response verdicts and error/gap lists agree with the ledger.
The ten HTTP transport records are FINISHED; the two N-prefixed runs instead
retain complete MCP response artifacts and are not assumed to have HTTP
TRANSPORT files. The audit checker's preliminary runs were adapted to these
actual two transport formats; this was a checker-assumption correction,
not a failure or alteration of a native run.

M31 is run **20260908T175938Z_014e66aaa827**, actual verdict correct/0/0.
Its exact request SHA-256 is
**4bff18203ae1869994c92ba1ee5c548bc775b1866ab5bc618caf565897759048**.
The author proof remains bound to
**3d0688af7eaa8325123291bc7261130068e2d2f287fca81dbb097cb836b092d7**.
The public summaries retain every defining M31 branch-domain restriction
listed above and do not assert existence of roots on arbitrary domains.
The explicit amplitude extension remains an own-center finite Laurent class
with uniform decay, not arbitrary algebraic or analytic amplitudes.
The wider M30 global Nash-amplitude lemma is still identified as a
Nash-patch statement only.

The exact two wrong verdict files are preserved with native-bound SHA-256:

- M25 V2: c558eca7e3046198330417458f0b93907fa3f8608be88b4165da36175a1c6746.
- M26 V1: c6796a0e5eca2f7a2f8d646ec8efeb54fa26e882bda5c5d0444f001f70d2fb85.

Both remain marked wrong, neither appears among accepted scoped claims,
and their actual citation-scope/injectivity causes and accepted complete
repairs are accurately summarized.

The original-class envelope and fixed-component-stratum bounds retain the
previously checked J=floor(M/2) and separate N₀=2^M recurrence; no uniform
component bound, smooth/admissible envelope, singleton, or original
equal-data pair is inferred. The plane/Herglotz, shell/physical-pair,
cap-shell/Dirichlet and point-check/region-theorem distinctions are intact.

## Actual M31 computation distinction

The saved reproduction records show both certificate programs exited 0
with empty stderr. The strict comparison driver exited 1; that separate
exit code is expressly disclosed in RESULT and the complete native report.
This auditor did not rerun any certificate or driver.

Direct comparison of the retained bytes independently confirms:

| Certificate output | Actual bytes | Quoted expected bytes | Exact difference |
|---|---:|---:|---|
| Complex algebra | 700 | 702 | Expected = actual + one terminal CRLF |
| Complex Green amplitudes | 635 | 637 | Expected = actual + one terminal CRLF |

Actual and expected outputs both use CRLF. The original comparison note's
inaccurate line-ending explanation and its explicit v2 correction remain
present. Source and stdout/stderr hashes match reproduction.json.
The independent hostile-audit comparison against author output files is
a different comparison and is not used here to conceal the failed strict
comparison against quoted expected blocks. Finite computations are not
reported as proving all orders, all center counts or analytic steps.

## Source, account and remaining publication gates

Ax is still the original ICM one-variable SF; the unread multiderivation
Annals version is not invoked. No Lean theorem compilation or axiom audit
is claimed. Effective model backend remains UNVERIFIED despite the recorded
Astra/ultra banners. ROOT_ACCEPTANCE accurately limits its conclusion to
author-side evidence and the finite-representation theorem.

The usage record observed during 2026-09-08T18:10:07Z–18:10:08Z reports
**22% weekly usage and one available reset card**. The generated manifest
embeds exactly that record. It states no reset-tool call by this task,
does not infer the refresh cause, and does not equate shared usage with
task billing. This audit compares saved records; it does not independently
query the account.

The parent reported an initial full public inventory check passing with
1357 files, 573 JSON files, 60 Python files, all 931 previous byte contents
preserved or backed up, and all 12 request/source/response bindings.
That is **a reported preliminary mechanical result**, not this audit's
independent all-file check or a final staged-byte/CI result. The audit was
still being written, so the author will refresh the inventory and rerun
the final mechanical checks. Publication's preservation wording is
conditional on those checks actually completing; it does not mean all
931 original paths are unchanged.

ISSUE_REPORT still has the intentionally pending CURRENT_COMMIT_SHA
placeholder and explicitly pending final CI status. Those must be filled
from actual later observations. No final Git/remote/CI PASS is asserted
by this frozen audit.

## Frozen evidence

AUDIT_EVIDENCE.py is a local read-only checker except for writing its own
audit JSON. Its completed run produced FINAL_AUDIT_EVIDENCE.json with
**129 hash-bound input files**, all 12 request/report consistency checks,
the two direct output-byte comparisons and 25 local link checks.
The input inventory includes the actual generated final text,
source statements, request/proof/response files, native prompt/verdict
artifacts, selected source/runtime records and the checker itself.
It does not read or hash all private native transcripts.

FINAL_AUDIT_SHA256.txt binds this frozen report, its evidence JSON and the
checker. The final content disposition applies to those exact input bytes;
later mathematical/scope edits require a new check. Hash replacement and
CI status reporting alone remain the author's pending publication work.

No unrestricted inverse-obstacle uniqueness theorem, exact distinct
admissible equal-data pair or final nonauthor Goal certification is
established by this audit.
