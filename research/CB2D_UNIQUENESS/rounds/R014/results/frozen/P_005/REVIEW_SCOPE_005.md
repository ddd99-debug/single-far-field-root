# P005 review scope and numerical margins

Same P identity; participating nonauthor of C003/C004.
RH_MODE=RETHLAS_ONLY. Overall verdict: CHECKPOINT.
This is a fixed-seed linear review, not the terminal two-fresh gate.

## Objects and source versions

The target is the complete real Newton equation

\[
E(hq_2)-gq_6=T
\]

for the actual original unit-plane disk fields of physical radii
2/k and 6/k, fixed k,d. Real controls may be arbitrary L2 functions;
smooth controls form a subclass. Angular measure is dtheta/(2pi).
No control-size restriction or finite Fourier ansatz is used.
All original field modes remain present.

The complete carrying proofs are:

- C003 `PERSONAL_CONSTRUCTION_003.md`,
  SHA256 `3d436ba910c1114545bb7ac20cc9999f77252df887ae67449bb33b73fcffc5a4`.
- C004 `PERSONAL_RANGE_ATTACK_004.md`,
  SHA256 `e5267c87585907aa04d14b435c9843525537be979c9e0876f677801264899cec`.

The exact matrix, Laurent vector, dual vector and complete interval
program versions are bound in REPLAY_BINDING_005.json and the full
reconstruction. Discovery QR/FFT results are fixed rational input
choices; their numerical conditioning is not a proof premise.

FIRST_REPORT_005 was frozen before any repair contribution, at
2026-10-20T17:37:31.2404517Z, SHA256
`0cf36248a482cc0c2a4f1588e025d38e4538074be28922a29213db14ff99b08d`.
No repair or new P theorem is contributed here.

## Full-chain coverage

1. Actual q2, actual q6, actual T, normalized outgoing convention,
   physical scaling and necessity of the phase equation. No division
   at normal zeros, replacement of q6 by incident normal data, or
   inversion across an annular spectrum.
2. Function-level imaginary part on real controls, negative Fourier
   indices, even/odd invariance and cosine normalization. Bounded
   extension of the desmoothed phase operator to real L2.
3. The 92-entry rational dual, both omitted adjoint tails, actual
   right-side pairing and complete right-side norm bound.
4. Fixed-point arithmetic, elementary constants, complete J/Y
   initializers, exact normalized Hankel recurrence and all-order
   source/transfer bounds beyond the evaluated finite indices.
5. The 400-by-581 rational low reconstruction, all operator columns
   through 680, and the exact zero of its source-truncated product
   beyond 680. The QR discovery cutoff 480 is not the checked cutoff.
6. Every finite-product cross column, every interval-matrix error,
   and the Frobenius bounds including the count of 111731 band entries.
7. High output rows from 400, the Laurent half-width 160, intermediate
   indices at least 180 and input indices at least 140, and complete
   treatment of sign crossing. Both exceed the derivative-bound
   threshold 128. No negative-index source tail is dropped.
8. The full reciprocal-symbol defect, real transfer lower bound,
   imaginary transfer error, discrete commutator and source tails.
9. Orthogonality of low/high output ranges, despite overlapping
   data inputs, and the final Neumann/coercivity constant.
10. The actual-right-side contradiction and the optional convergent
    exact adjoint correction. Their norm is the desmoothed phase norm,
    not an unweighted full far-field norm.

## Carrying constants

The following are conservative upper bounds on the enclosing
expressions in the supplied exact output. Their independent execution
status is kept separate in RESULT_005 and the execution records.

| Quantity | Bound |
|---|---:|
| norm w squared | 0.99999999997924678049 |
| actual pairing | less than -71.8186828951 |
| full adjoint norm | less than 0.030407215881, hence less than 1/32 |
| full f norm | less than 771.735767534, hence less than 800 |
| low product/interval error | less than 0.001343912 |
| high parametrix error | less than 0.277875 |
| whole source truncation error | less than 1.523e-22 |
| combined sigma | less than 1.343039 |
| combined eta | less than 0.277878 |
| sigma/(1-eta) | less than 1.859850, hence less than 1.86 |

These imply, for nonzero real even h,

\[
\|h\|\le\frac{\sigma}{1-\eta}\|Lh\|<1.86\|Lh\|.
\]

Any solution of the actual equation would have an even part satisfying
both \(\|h_e\|>2272\) and \(\|h_e\|<1600\).
The optional exact adjoint gives
\(\inf_{h\ {\rm real}}\|f-Lh\|\ge39200/1693\).
Physical shape-length bounds divide by k.

## Acceptance boundary

No carrying analytic implication or code defect was identified.
This is a mathematical/code reconstruction; it is not an assertion
that a failed process launch reproduced a certificate. The two
initial wrapper failures and any later authorized direct execution
must remain distinct evidence.

No general U, B, N, N2, X2, X0 or M claim is reviewed or established.
The seed is not a nonlinear root. Linear nonrange there neither
excludes nonlinear roots nor provides a neighborhood exclusion.
No stability radius for this lower bound under moving geometry has
been proved. No unweighted far-field separation follows from the
displayed desmoothed phase separation alone.

P001–004 remain unchanged. P004's separate NEW_AUTHOR_WORK remains
unchecked by an independent reviewer and is not imported into this
linear certificate. No whole-problem verifier or Lean result is
claimed. P005 completion does not close R014.

## One consequence for main

Subject to actual certificate reproduction, the exact 2/6 disk seed
cannot support an exact full Newton solve for its own actual residual,
even if the size of both real controls is unrestricted. A construction
using an exact Newton correction must change its current seed or
justify a different nonlinear step; increasing the finite solver
dimension cannot repair this specific complete range obstruction.
