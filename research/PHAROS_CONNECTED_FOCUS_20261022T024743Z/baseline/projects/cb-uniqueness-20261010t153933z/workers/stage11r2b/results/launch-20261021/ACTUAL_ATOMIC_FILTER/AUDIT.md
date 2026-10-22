# Pre-submission audit

Author audit only. Correctness and fact status depend on the native
fact_submit terminal receipt. One whole native submission is authorized
by the current TASK.md; none had been made when this audit was written.

## Mathematical checks

1. Geometry is one fixed legal complete strictly nested CB pair.
   No kernel or resonance is removed. J is the positive Yukawa map;
   the actual corrected B_c, not bare B, defines Q.
2. P is fixed at k0 and contains every eigenvalue below eta.
   W raises exactly that finite block to eta. Continuity gives a
   common interval and D_k >= eta/2, even if eta itself is an eigenvalue.
3. G^dagger beta was derived from the exterior representation with
   ordinary sphere area and FF4. The adjoint of the outgoing DtN
   is the incoming DtN. The resulting total conormal is incoming;
   no outgoing source is substituted.
4. The interior reproduction is obtained by a full-wall distributional
   gluing argument with source -q delta_Gamma. Equality of boundary
   traces alone is not used to infer interior equality at resonance.
5. Local uniformity in k is proved via the full combined-field inverse,
   kernel difference estimates and a Neumann series. The single-layer
   inverse at real frequency never appears. Both original obstacles
   remain in Q_k's norm-continuity proof.
6. The complete outgoing cutoff source retains both -2 grad chi dot
   grad w and -(Delta chi)w. Its FF4 identity gives the upper ball.
   The incoming layer on a separated interior ball gives the lower ball.
   The two radii and their different radial weights remain distinct.
7. The analysis-center phase m_k is kept in the comparison density and
   in the final error. Its L2 unitarity and boundedness on every real
   H^t are proved directly through degree shifts and an operator
   exponential. The original d and physical plane are unchanged.
8. Spherical harmonics are orthonormal for area 4pi. The Herglotz
   expansion coefficient is 4pi, so the radial squared weight is
   16pi^2 integral j_l^2 rho^2 d rho. Incoming/outgoing normalization
   is consistent with the predecessor's c_k=k/(8pi^2).
9. Bessel high-degree estimates come from an absolutely bounded series.
   Low degrees use strict positivity of the radial integral and compact
   positive k, allowing pointwise Bessel zeros.
10. Atomic degree energies are only bounded above by C(l+1).
    Antipodal cancellation and a nonzero smooth remainder cannot
    invalidate that upper bound. No unsupported lower rate is asserted.
11. The comparison source has norm O(N); its entire upper-ball tail has
    squared cost exp(-2N log(N+1)+O(N)). With N=ceil(tau/log tau),
    this is <=epsilon. The full minimizer gives the first two rates.
12. The low-degree inverse cost at n=floor(N/4) has exponent
    2n log(n+1)+O(n) asymptotic to tau/2. It leaves an exponentially
    small error. Both high-degree terms are retained and give N^(1-s).
    The atomic sum requires s>1; no H^-1 endpoint claim is made.
13. The minimizer is the exact infinite-dimensional resolvent in the
    task. Finite projections occur solely in a comparison source and
    in estimates. No finite-channel or eigenvector identification occurs.

## Dependency and scope checks

Only accepted 2abf707933a28273 is declared as a predecessor. The additional
external combined-field theorem was read with definitions, proof and
applicability checked, and will be included in structured external_refs.
The advice file and stage11n manuscript are not premises. There is no
import of a historical existence witness, and no old object is resubmitted.

The original downstream gap remains: actual spectral sources and their
frequency errors must still be controlled after resolvent amplification.
Ordinary convergence of their boundary sources is not claimed sufficient.
No endpoint Q, rank assertion, pure-plane exclusion, or general uniqueness
is inferred from these estimates.

## Evidence workflow

STATEMENT.md and PROOF.md together form one self-contained candidate.
The complete text will be published as one native GM proof_attempt and
passed unchanged to the sole authorized native fact_submit. Exact
request, source readback, receipt, actual verification log, verification
outcome and any written fact will be retained with binding checks.
The final timestamped report will distinguish author work from the
terminal verifier result. No mathematical script or numerical sampling
is part of the proof.
