# Stage11 A — natural controlled round01 report

Worker: stage11a. Execution backend: PHAROS.
Report time: 2026-10-13T17:55:35Z.
Stage root: stages/20261013T170103Z.
The fixed stage deadline remains 2026-10-14T05:01:03.796838Z.
This natural completion of the assigned bounded round is not stage closure.

## Work completed

The full mathematical body is
stages/20261013T170103Z/authors/A/round01/DERIVATION.md.
Its SHA-256 is
359706f29cac5ed8b3550e84a4c6b254cd0eca278687157df5f2591e6e5c761f.

It gives the complete degree n+8 periodic row for every positive even n,
with Q0--Q6, both original walls through degree nine, all descendants
through n+7, and the full forced z/y functions and their derivatives.

The complete constant chains establish the candidate exact responses
Delta_C O3_n=eta O2_(n+2) and
Delta_C4 O3_n=eta O1_(n+4), including the essential
Delta_C y_n=eta z_(n+2)(0). The normalization has no extra degree factor.

For two adjacent P-roots the old-constant responses vanish, leaving the
finite explicit K_n. Nonzero K_n deletes the lower actual origin;
with exactly those two roots it excludes an original equal-data pair.
If n+2 is a non-root, the same row instead fixes C. Nonvanishing of K_n
for the given original geometry remains an additional hypothesis.

The whole draft also derives an all-degree delayed triangular recurrence,
with diagonal O2_j, all forced inverses retained, and a finite Schur
path formula for nonadjacent roots. It proposes that for nonzero P the
entire periodic REAL FORMAL tower space is the kernel of the finite
root matrix obtained by this recurrence through the largest root plus six.
This is derived from complete rows, not asserted from finite dimension.
No rank lower bound, convergence or physical realization is proved.
P identically zero is explicitly outside the finite stopping conclusion.

## Published evidence and files

- GM 779817b6d6bc01d2: early complete third-row formula and response chain.
- GM 53c5b3ec94b7b7e0: whole author-unverified carrying derivation,
  including the finite elimination and Schur formula.
- The final file additionally clarifies the empty-root case, interval
  versus periodic columns, and the notation of the finite path product.
- FIRST_FORMULA.md preserves the early checkpoint.
- DEPENDENCIES.md, READ_LOG.md, SOURCE_BINDINGS.json, INPUT_HASHES.txt,
  SELF_AUDIT.md, STATUS.json and NEXT_GAP.md are complete in the same
  author round directory.
- Exact scripts/outputs, including the failed audit version, are copied
  under authors/A/round01/computation/ with their hashes.

Full native carrying statements/proofs were freshly read for
49bf9327e2f93d1d, 5c672a0e2a039ba2, e134fee5ad2d6fa8 and
2c98210dc59fde04, and matched to the complete staged accepted S/P.
Native fact_search preceded both the row and the elimination subgoal.
Tool calls worked with the worker's actual project binding; initial
calls with an explicit project argument returned errors.
No global memory files or other worker private memory were scanned.

Three default-tier pharos compute runs were made. The first exposed
an audit-code second-wall normalization omission at n=2; its input/output
are preserved. The correction passed, and the final extended run passed
all 58 exact checks at n=2,4, including lower PDE and wall equations,
both whole constant responses, the y response, angular projection,
and eighth/ninth coefficients of both walls.
These are finite local polynomial checks, not an all-n proof or
periodic/physical geometry. No root, radius, donor or physical
counterpair search was performed.

## Review and correctness status

All new mathematics is AUTHOR_UNVERIFIED.
Zero fact_submit calls, zero new fact_ids, zero new independent reviews.
No exact-object submission release was received from main.
No helper or sub-agent was launched. No computation or native verifier
call remains in flight. No Goal/model/account/Git/publication setting
was changed. No stage-control file was written.

## Route assessment and next step

Worth continuing: **yes**.

The immediate substantial review target is the whole constant propagation
and the sufficiency of the interval-column elimination after the last root.
The latter is stronger than the inherited finite filtration bound and
deserves an explicit whole check before downstream use.

If that statement survives review, exactly two roots with zero Schur
pairing admit a two-dimensional full formal space. In that case all
later formal rows solve their own non-root constants; appending another
necessary row cannot shrink that formal space. The next useful work must
use the actual physical image, convergence/global-source information, or
an independent geometric implication making the finite coupling nonzero.

The original-pair chain is:
accepted actual two-phase entrance -> complete formal constraints ->
contradiction only under the explicit finite rank/nonzero test.
The first unpaid arrow is the unconditional rank/nonvanishing or a
restriction on the actual physical image. General N/X/CB/SC remain OPEN.

This report completes the current bounded assignment. Main can read it
and assign the next controlled question within the same fixed Stage11.
