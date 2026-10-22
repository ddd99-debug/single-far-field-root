# max2 round15 result

The entire frozen Goursat v2 is now accepted as fact
**acf7acdfa8c9fb8b**, with predecessors9186596065d1c965 and
c3b12ad171482057. It proves the scoped full-PDE analytic synthesis,
exact two-wall kernel description, reachable bandwidth estimate,
positive-measure analytic lifting and convergence dichotomy. It does
not establish convergence of normalized canonical seeds or general
N/X/CB/SC uniqueness.

Exactly one native fact_submit was made, after reading the explicit
main handoff from max12. The payload was unchanged from frozen X12v2.
The earlier factor-two correction is preserved. Verdict correct, zero
critical errors/gaps, no repair or write/service error. Exact receipt,
fact_get proof, graph metadata, complete verifier log and terminal report
are bound in ACCEPTANCE_BINDING.json. The submission slot is released
to MAIN; no call remains in flight and no second call was attempted.

The new signed-operator work is a substantial but UNVERIFIED continuation:

- It groups the complete raw two-residual block before norms and retains
  all source transformations Eraw=(I-Q)Ered.
- The exact coordinate change Phi_±(z)=z±i a1z^4 straightens the existing
  first wall. Its inverse and both pure outputs have explicit fixed-radius
  coefficient bounds, independently of cutoff and origin. The complete
  transformed PDE and second wall retain general a1 and full cosine g.
- The all-order state/residual identity
  Bstar=([diag(T),M]+M Bred)M^-1 gives M_(p+6,p)=a1²p(p+7)/2.
  Its commutator cancels precisely the prior -6a1²b kappa²p³ scalar.
  Every nonzero cosine shift remains. The first TWO transformed strips
  therefore have an exponential-in-origin majorant for general a1.
- A signed triangular integral solves the full first-wall/PDE problem
  from one pure axis with a uniform two-factorial estimate. It controls
  the other pure axis and all mixed terms. The proof uses positivity in
  xi-upsilon,upsilon coordinates, rather than losing the square-integral
  cancellation before norms.
- Both original walls/PDE are exactly equivalent to Bwall h=0 with the
  entire transformed second wall. The unproved target is the explicit
  uniform canonical-axis column norm in equation(31). Its validity would
  imply the requested bound for BOTH original pure outputs and the full
  reconstruction after fixed radius/strip losses.
- The complete wall return is nonidentity:
  beta_wall³(z)=z-6i eta D z^4+O(z^7). This rules out simultaneous
  conformal straightening when D<0. The threefold return equation is
  kept only as a necessary equation; none of the other characters is
  discarded. It does not prove actual seed divergence.

The full derivation is SIGNED_CONJUGACY_WORKING.md; the handwritten
coefficient cross-check and scope tests are in AUTHOR_AUDIT.md.
No new mathematical computation, helper or physical construction was
used. Prior files/hashes and all historical mistaken computations remain
unchanged. The new argument has no imported external theorem; one
original reflection-geometry source was read for context only.

Route worth continuing: **yes**. The exact known cubic obstruction is
removed by a controlled coordinate operation, and the entire first-wall
reconstruction is now controlled. The next step is the all-order signed
kernel estimate(31) for the exact operator(26)/(33), retaining its full
integral source and all characters. Higher inherited gaps h>=3 still
need control. The old unsigned path majorant and arbitrary projected
complement inverse should not be revived. The new theorem-sized operator
argument requires a later expressly allocated verification turn before
use as a fact; this round's only call was reserved for Goursat v2.

General N/X/CB/SC remain OPEN. This controlled round ends naturally
within cap15 and the original deadline. No automatic next round/stage.
