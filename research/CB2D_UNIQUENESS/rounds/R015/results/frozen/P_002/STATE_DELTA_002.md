# Author P state delta, stage P_002

Terminal verdict: **CHECKPOINT**. RH_MODE=RETHLAS_ONLY. This is a proposed
author-local mathematical state update, not a canonical control edit.

Original binding: cb2d/CB2D-R001-20261016. Activation:
CB2D-R015-20261020T191423Z-96ce6c64. Original T0 and hard end unchanged.
Requested gpt-6-astra/ultra; backend weights UNKNOWN.

## Added author results

1. Exact simultaneous incoming Gram, including finite cutoff remainder:
   Gamma_N=diag(e_N,o_N)/4+Q(F_N(-d))/16+eta_N[[1,i],[-i,1]],
   eta_N=(||F_N||^2/(8pi)-Im F_N(d))/16. Optical cancellation occurs
   only in the full limit. The remaining matrix has eigenvalues
   +/-|F(-d)|/16 and cannot give strict positivity.
2. Complete comparison-source assembly T. In strict nesting it is the
   full outer normal of the shell kernel. In the nonnested case it uses
   every eigenfunction in every complete Q_j cell, taking the other
   field's normal on each exposed hull arc. Hidden common fluid is kept
   separately in both fields. A Rellich approximation proof supplies
   L2 normals for the whole convex-corner kernel.
3. The interior layer H=S_Sigma T is injective, including all modes with
   zero outgoing far field. Its full unit-plane defect is
   delta=pi rho^2-b^*G^(-1)b. Exact zero is necessary and sufficient for
   the original physical endpoint on each legal comparison geometry.
   This is not a proof that zero is impossible.
4. Explicit all-mode boundary integral rows, real phase cross blocks,
   monotone finite-row defects, and a mathematical dual volume field.
   Its source is -1_B r_N and is retained. Positive delta_N is an exact
   complete-source certificate for a fixed geometry; none is numerically
   certified in this stage. A separated-core Bessel estimate pays the
   complete tail in the interior output norm.
5. Exact cross-connection to R's Schur reconstruction through the
   conormal-layer integral, with the surface Jacobian cancellation
   checked and all volume/complementary terms retained.

## Failed implications and limitations

- Strict positive finite part of the incoming Gram: disproved by its
  zero trace. The ordinary Gram is positive, but its atomic subtraction
  has no such sign. This is a failed route, not uniqueness evidence.
- Radiation coercivity on every shell mode: false. Regular Bessel modes
  with two nodal circles can be invisible outside the outer disk while
  their interior layer remains nonzero. No such mode is removed.
- G>0 plus finite kernel implies delta>0: invalid linear algebra.
  Whether the original geometry forces delta>0 remains unproved.
- Small interior defect implies a far-field near-root: not asserted.
  No unstable inverse continuation estimate is used.

## Carrying inputs and retained history

The complete supplied R_001 draft was read, principally sections 5--8
for the optional Schur connection. Its new mathematics remains author
work. The complete R001 boundary-order, geometry, active-cell, source,
and errata files were read for the nonnested extension. P_001's incoming
formulas were checked, and its smoothing caveat retained. No current C
draft was supplied. Previous phase-period conditional exclusions,
finite-fiber results, and R014 seed scopes are unchanged; no archive-wide
rebuild or seed certification was performed.

## First open arrow and route decision

Exactly one first open arrow for the selected full-source attack:
exclude delta=0 for every distinct original comparison geometry, or
produce an exact legal zero. The current source criterion and its finite
dual witnesses do neither universally. Continue with the explicit dual
test/complete-kernel equations if new mathematical input supports a
nonzero prescribed-plane pairing; do not repeat the failed positivity
of the incoming finite part or the prior dilation matrix.

## Separate status

U: not proved. B: none constructed. N: none certified. P: no complete
general branch. General N2: open. General X2: open. X0: no new general
completion, prior scope unchanged. M: no new general completion, prior
scope unchanged. D: the five author results above. No terminal candidate
was submitted to a whole verifier, and no nonauthor acceptance is claimed.

## Operations and preservation

Only new files in results/R015_P were written. P_001 artifacts are
preserved and checked against CHECKSUMS_001.json. The exact-polynomial
replay ran locally and passed; it is not a PDE or numerical certificate.
No nested models, memory/search-service retry, new external download,
Git, Goal, control, service, permissions, or global configuration operation
occurred. The earlier download failure was not retried. No current C
construction was received, and no role reassignment occurred. This stage
ends only its own delivery; the coordinator owns the continuing round.
