# C140 append-only mathematical research log

## 2026-10-15, initial derivation

The immediate-conclusions and search-math-results local skills were read.
Native memory and theorem search were refused as recorded in TOOL_AND_RUN_RECORD.

The angular perturbation is bounded and banded by degree 2. The first route is
to estimate a high eigenvector's low-degree projection by successive spectral
gaps, then combine this with the entire plane's polynomial approximation.
This is a proposed estimate, not an imported fact.

For radial propagation, scale the first derivative by sqrt(1+Lambda_n), so
the first-order system has coefficients of size O(n) on fixed paths avoiding
the regular singularities. A fixed physical outgoing boundary operator can
potentially supply initial derivative bounds of polynomial size in n. Its
boundedness and the exact surface pairing must be proved, not assumed as an
unknown full-field norm.

First open arrow at intake: the actual single-spheroid outgoing full series
has normal convergence on a domain sufficient for arbitrary competitors.

## Direct screening: full tails, exterior amplitude, and compact-hole comparison

Skills applied: propose-subgoal-decomposition-plans, direct-proving, and
construct-counterexamples (local versions; MCP persistence remains unavailable).

Route A (selected for development): banded angular low/high projection bounds;
actual fixed-boundary variational estimate for each outgoing mode; scaled radial
ODE; convergent outgoing Bessel transform; cancellation of combined endpoint
monodromy; full-sum two-phase bound; compact-hole curve comparison with a floor.

Route B (screened, not selected): obtain only P1 from the ODE bounds and seek a
physical real-wall rigidity argument. P1 alone does not constrain a nonconfocal
wall to a constant coordinate, so this route has no closed P2 argument.

Route C (screened, not selected): bound a physical boundary integral at complex
points. Elementary distance estimates require |xi| larger than a multiple of
|eta| and give only a quadratic bound for xi(eta-1) in the complementary region.
That is insufficient for the C139 linear-growth comparison.

New algebraic observations, still to be assembled into a complete proof:

* For n sufficiently large and j>=1, low-degree projection iteration suggests
  ||P_{<=n-2j}S_n|| <= (kappa^2/n)^j/j!, while high-degree iteration suggests
  ||P_{>=n+2j}S_n|| <= (kappa^2/2)^j/[j!(n+1)_j].
  The first combines with plane Legendre coefficients to give C^n/n!, not merely
  geometric decay. The second gives angular growth M^n exp(C M), M=1+2|eta|.
* Replacing every spherical j_l in the Fourier-Legendre transform by h_l^(1)
  respects the SAME degree-2 coefficient recurrence. Its outgoing amplitude is
  a normally convergent inverse-power series for |xi|>sqrt(8) under a coarse
  bound. This is enough to obtain analyticity at radial infinity; maximal
  convergence radius is unnecessary.
* The entire angular eigenfunction is also a radial solution. In reduction of
  order, 1/[(xi^2-1)S_n(xi)^2] has residues 1/[2S_n(1)^2] and
  -1/[2S_n(-1)^2]. Parity makes their sum zero. Zeros away from the endpoints
  have zero residue by the ODE. Thus combined monodromy about both endpoints
  cancels, although individual endpoint logarithms need not vanish.
* A potential compact-hole extension of the curve argument must use
  max(0,log|xi|), with all segment ends charged at |xi|<=1. Assigning zero to
  xi or to the field at those ends would be false. This is being tested, not
  imported from the sphere argument.

Exact source-binding check: C048_req1.statement equals C048_S.md and
C048_req1.proof equals C048_P.md, character for character. Actual response 1
has verdict correct with no listed errors or gaps for (A)-(C). Only (A), with
empty common outside obstacle, is intended for the final constant classification.

## First substantive manuscript save

PROOF.md now contains the full derivation of the banded low/high leakage,
factorial actual I_n bound, entire angular growth of the form
(n+1)(1+2|eta|)^n exp(C(1+2|eta|)), convergent outgoing Hankel transform at
infinity, exact cancellation of combined endpoint monodromy, and a physical
fixed-boundary variational initial-derivative estimate. Scaled radial propagation
and the maximum principle at radial infinity then give a uniform normalized
amplitude bound C(n+1)H^n for every |xi|>=r. These are new author claims,
pending assembly, self-audit, and independent review.

Read COORDINATOR_P1_ESTIMATE_001.md and
COORDINATOR_COMPACT_END_LEMMA_001.md as unaccepted proposals. The manuscript's
stronger factorial estimate and outgoing-at-infinity construction were developed
independently in this log before those deliveries. The compact-end proposal
agrees with the independently tested floor mechanism; the proof will explicitly
use a strict squared-norm maximum argument to include vertical/ramified branches.

One initial large apply_patch failed because of a malformed patch line. No
mathematical tool rejected the proof. The corrected artifact save succeeded.

## Full author proof and self-audit

The complete manuscript now proves the full sum, its actual outgoing/sharp
growth, the compact-segment comparison, the positive-real common-germ law and
the arbitrary CB physical closure. The coordinator's denominator-Wronskian
proposal was read but is not needed: radial holomorphy at infinity was paid
independently, allowing the maximum principle to transfer the compact-circle
estimate to the whole exterior complex annulus.

The exact rational algebra check of the first thirteen outgoing derivative
recurrences returned zero coefficients. Its real source and raw output are
saved; it checks signs and indices only. All-degree convergence and recurrence
identities remain analytic proofs in the manuscript.

The author's attack found the incorrect auxiliary bound
2-cosh(1/2)>7/8 in the first tanh justification. It was replaced by the valid
4/5 bound, without changing the comparator or constants. The rejected line is
retained in FAILURE_AND_REPAIR_RECORDS.md. SELF_AUDIT.md lists the complete
dependency attack; no remaining mathematical gap was identified by the author.

This is a mature full-target candidate, not the first routine lemma.
The sole remaining validation arrow belongs to the coordinator's independent
native verifier. REVIEW_READY will bind the exact statement, proof, dependencies
and carrying sources. No author verifier dispatch or acceptance is implied.
Freeze is before the 90-minute checkpoint; no future observation is fabricated
and T0 is unchanged.
