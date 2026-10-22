# Original-source and hypothesis audit

Same max controlled round15. AUTHOR audit, not native verification.

The complete current TASK, PROBLEM, expert_guidance/GUIDANCE.md,
LIVE_STAGE.json, relevant current OPERATOR directions, natural round14
report133516, and all589 lines of PHASE_ENERGY_FIRST_VARIATION.md were
read. MAIN29, MAIN30 and operator1322 were read in full. MAIN29's
parameter cusp is not used. The current TASK was re-read at14:03UTC;
the zero-submission authorization and hard cutoff were unchanged.

Before proof work, fact_search and gm_search were used for overlap and
verification traces. ccec61f8b1a236b2 and9777c4cd61c4e2fd were retrieved
natively; their actual source setting and carrying analytic/kernel
scope were read. This round does not claim a fresh complete reading of
every unrelated adjoint/division/energy proof. Accepted e1a550 and0432
are not enlarged or re-submitted.

## Original external proof actually used

Edward Bierstone and Pierre D. Milman, Semianalytic and subanalytic sets,
Publications mathematiques de l'IHES67 (1988),5--42.
DOI10.1007/BF02699126; no arXiv version.
Publisher/archive original: https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf .
The downloaded original PDF and its one pdftotext extraction are copied
in source/. Printed pp14 and21 were also rendered and visually read,
confirming the frontier condition and the complete fiber theorem with
its proof. This is a published mathematical proof source, not reliance
on a secondary theorem-name attribution.

Fresh original reading: Definition2.1 and Proposition2.4; definitions
and proof of Theorem2.6; Corollaries2.7--2.9; Proposition2.10 and
Corollary2.11 with proofs; Remark2.12 and Theorem2.13/proof; Definitions
3.1--3.3; Lemmas3.4,3.6,3.7 and their proofs; Theorem3.10/proof;
Proposition3.12; Theorem3.14 and its entire proof. The uniformization
statement0.1 and proof5.1 were inspected as an alternative but are not
a dependency. A targeted correction search identified no explicit
corrigendum in its results; no exhaustive no-corrigendum claim is made.

The complete used results are restated in INTERIOR_NODAL_FLUX.md §2:
BM-S, Proposition2.10/Corollary2.11, printedp14; BM-F, Theorem3.14,
printedp21. BM-F bounds connected components, not just regular fibers.
For the area application the fibers are proved discrete, so component
count equals point count. For the phase application they are open
intervals, whose count bounds monotone variation. Compact target
projection closures convert local target bounds to uniform constants.

The initial Matlas queries for bounded subanalytic BV functions were
weak and are not used. A precise later query found the exact BM-F
statement in arXiv2110.02397 Proposition3.9. The stratification query
found math/0608300 Theorem3.1. These are grounding matches only: no
download, proof reading or current-version validation of those
secondary papers is claimed, and neither is a carrying citation.

## Every imported hypothesis in the actual problem

1. Ambient manifolds: open Euclidean neighborhoods of closed cubes
   compactly contained in the actual fluid; target coordinate planes.
2. Defining functions: Re U, Im U and their first derivatives, analytic
   on an open neighborhood of each closed cube. Cubes are semianalytic.
3. Relative compactness: each sign set or scalar nodal projection set
   lies inside the cube, whose closure remains in the analytic ambient
   neighborhood. The mapping graphs are also bounded.
4. Subanalytic mappings: the restricted coordinate projections have
   explicitly semianalytic graphs. No regularity of f or h is fed into
   BM-F: f needs only bounded smooth derivatives on the phase circle,
   and h enters solely through accepted compact kernel estimates.
5. Critical-zero dimension is not imported or assumed. The compatible
   stratification plus the actual Helmholtz Cauchy-jet recursion excludes
   a two-dimensional critical stratum inside the proof.
6. Local sheet area is proved with six scalar-gradient projection
   sets, BM-F, and change of variables on graph charts. Dimension alone
   is not misread as finite area.
7. Exceptional-set flux is controlled by finite ball covers with
   sum r_j^2 tending to0 and integral|grad eta| tending to0. Pointwise
   vanishing of V at a singular zero is not substituted for this step.
8. All estimates stay on fixed compact interior sets; no original
   wall-distance exhaustion or L2-to-C2 estimate at the inner wall
   is claimed in the candidate.

## Algebra, orientation and source audit

The denominator-free identity BJ=Im(v bar omega)Im(bar omega grad U)
was checked directly, retaining both terms of W. It gives a pointwise
dominator for the full first derivative of V with only C2 source norms
and first derivatives of omega. The classical normalized-phase gradient
is L1 off Z; it is not declared to be the full weak derivative through
a sheet. That is exactly where the source jump is added.

At a sheet a normal reversal sends(a,theta_a,c_h) to
(-a,theta_a+pi,-c_h), and swaps iota_C^+ with iota_C^-.
Both full and componentwise measure densities are invariant. Direct
integration on n>delta and n<-delta gives the positive-side minus
negative-side trace; the epsilon flux has that same sign by(8.1).
Pi-periodicity cancels the two-sided measure but not a one-sided
component flux. Cos and sin together detect c_h; no actual c_h value
on Hcal_0 is inferred.

All y integrals use the complete Gamma_- and retain q(y) inside Im.
Sheet area and compact separation justify Fubini and every fixed source
y derivative, yielding smooth real source kernels. The actual matched
translation and axial-rotation fields give c_h=0 at every regular sheet
and therefore pass the entire interior check. They are not assumed to
span Hcal_0 or Hcal.

The weak measure convergence is for the full epsilon limit. Its uniform
total variation bound follows from the same monotone-fiber argument
applied to S, including nonmonotone chi via integral|chi'|. The source
ball convergence error is controlled by one fixed integrable g_U on
the shrinking amplitude sublevel set; no source-dependent exceptional
subsequence is selected. Source norm constants are independent of the
chosen nodal-complement component.

## Version and operation record

v1 is preserved. v2 only repaired one joined-line typo, made the original
obstacle/FF4 hypotheses explicit, and clarified the global definition of
the locally integrable g_U. v3 adds the exact equivalence between all
interior test defects, the cos/sin tests, and the pointwise actual source
phase condition(9.1); it changes none of the classification estimates.
The first v2 apply_patch attempt failed an unnecessary context hunk and
wrote nothing; the corrected patch then passed. No frozen old-round file
was modified.

No verification call, helper, mathematical computation, new physical
configuration, incident datum, project, Goal, stage, model/account change,
Git or outward action. Download, PDF text/raster reads, document I/O,
diffs and hashes only. This audit is author reasoning, never a verifier
verdict. General N/X/CB/SC remain OPEN.
