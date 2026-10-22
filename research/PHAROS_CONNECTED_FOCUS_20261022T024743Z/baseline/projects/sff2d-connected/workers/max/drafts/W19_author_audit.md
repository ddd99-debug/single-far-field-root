# W19 author audit: source, negative wall, quantifiers, and scope

This is an author audit of the complete W19 proof attempt, not native
verification or an independent review. No fact_submit is authorized.

The assigned assertion is the SAME once-selected 459d sequence with
0<delta<=epsilon/40000, all directions, and a fixed interval whose lower
endpoint is below t_p and whose upper endpoint is
T_hi=(T_g+T_delta)/2. The manuscript proves this as an author candidate.
The new work is the whole negative-wall estimate and its combination
with a whole inner bound, not another fixed-Z conclusion alone.

## Source and dependency checks

- The original fixed PROBLEM and current expert guidance were read.
  The assignment excludes a new gate and an autonomous successor;
  both restrictions remain in force.
- The accepted sources used are 459d8bd60c5aab79, 4a6b18fc73ef4082,
  209e370a8eed8fc1 and 51d952a7eaff5c6e. The native statement of 209
  was read in full; only actual-current clause (A) is consumed.
- The exact family for 209 is the two fixed reference bodies, scales
  [1/2,2], all rotations and translation zero. The selected sequence
  belongs to it after a finite prefix. Its Gamma is the same actual
  minimum of the two curvature actions as used in W19.
- Physical normalization was checked explicitly: u(y)=U(Ly), K=kL,
  K^-1 partial_nu u=q/k=w, ds_x=L ds_Y. Thus the final conversion is
  exactly k^2 L; no incident coefficient or complex phase is changed.
- Native 4a proof Sections 2.1--2.4, the glancing trace/complex-square
  discussion, and Sections 4--5 including the exact pole constant were
  read. The local source normalization and the complete
  high-order logarithmic-strip assertion are paid there. We do not
  extrapolate its bounded-Z subcritical full-profile statement.
- The source's two propagation paths occur in its actual complete
  current. The inner shadow tail uses a norm of this full current.
  No formal single-ray field is substituted on the left of an estimate.
- The original W16 proof mechanism and complete assigned advisory audit
  were recalled/read. Its finite-strip comparison is rebuilt, with the
  NEW upper endpoint T_hi and a new complete inner bound. W16 remains
  attribution, not a predecessor. W17's relevant geometry/source and
  transverse/backward sectors were read for comparison; it too is not
  a premise. No dependence on the separate max2 gate is introduced.
- No new external theorem, fresh source citation, or numerical lemma
  is introduced. The exact source theorems already in 4a/51d are used
  at their accepted scope; their original external proofs are not
  claimed to have been reread this round.

## Load-bearing estimates checked internally

1. Threshold order: 96delta<=96epsilon/40000<2epsilon/3<epsilon
   gives 1<m_delta<r_b<R. Strict decrease of the radius power gives
   t_p<T_g<T_hi<T_delta<lambda. The final t_lo is at least 3t_p/4
   and strictly below t_p. Hence the requested overlap is literal.

2. Exact inner radius: p+p''=5sin2theta-28sin4theta-63sin6theta.
   Its absolute bound is 96, and the inner wall has no scale change.
   The bound Gamma_->=T_delta ell_- is proved separately on each
   path before taking the minimum. It does not confuse the minimizing
   action path with the shortest arclength path.

3. Actual endpoint normalization: M_- is the larger ACTUAL tangency
   projection. The global estimate a.Y_-<=M_-+ell_- is just the
   unit-vector Lipschitz inequality along the shorter arclength path.
   It therefore has no exp(C|z|) penalty and no root-shift remainder.

4. Inner full shadow tail: with Delta=T_delta-T_hi>0, the exact 209
   norm gives K^(P+4/3-2Delta D) after pressure normalization. D is
   fixed to make this at most K^-2 BEFORE choosing the finite source
   order for the remaining two logarithmic charts. This order is
   independent of a and K. The log^-2 improvement is not needed.

5. Inner illuminated maximum: for c>=kappa the support maximum n=a
   lies in shadow; illumination can only contain the projection minimum
   n=-a. Each fixed endpoint neighborhood has projection derivative
   at most -rho_* kappa/2 into illumination. Its complement is therefore
   uniformly below the larger endpoint. This covers the whole arc,
   including directions as close to transverse as c=kappa.

6. Inner logarithmic source: the exponent relative to its own endpoint
   is t c u+O(Eu+u^2/N), uniformly for every allowed a. Since s<=1,
   transverse quadratic errors still tend to zero at u=O(log K).
   Source decay is exp(-lambda u), while t<=T_hi<lambda. No small-z
   substitution or moving logarithmic width is used.

7. Negative outer geometry: parameterizing its WHOLE negative-normal
   half-circle by v gives a.n=-sin v and projection derivative
   -rho cos v. The maximum is at one of the two zero-normal endpoints;
   there is only a minimum in the interior. Both endpoint neighborhoods
   and the entire middle interval are included.

8. Negative outer source near those endpoints: |d.n|=s at each endpoint,
   so (4) gives |w|<=C(s+v+N^-1) even when the endpoint or nearby
   segment lies in shadow. The weighted trace integral is
   integral exp(-cNv)v(s+v+N^-1)^2dv. Its scale is
   N^-4(1+Ns)^2. The extra factor (1+Ns), relative to the positive
   patch scale, is retained all the way to (31).

9. Outer height formula: a.n=0 implies cos^2(theta)=s^2 and
   |sin(theta)|=|c|. Direct differentiation gives
   |epsilon h'|=epsilon s^3|c|[89/6-(243/20)s^2].
   The bracket is positive, giving the stated bound. Actual support
   derivative errors are O(E) uniformly, and NE tends to zero.

10. Favored inner endpoint issue: the favored vertical sign need not
    maximize the actual a-height when s is exceptionally tiny.
    The other inner endpoint can exceed it by only CE^2. This term
    is included in (28), not discarded. For |z|>=1, s>=1/(T_hi N),
    so CE^2/s tends uniformly to zero. Similarly CE/s tends to zero
    in the negative-wall comparison because NE tends to zero.

11. Growing-angle inequality: after dividing by the actual favored
    outer exponential times d_N, the adverse terms are bounded by
    C_I exp(-epsilon |z|) and
    C_bad(1+|z|/a_*)exp(-|z|). These are uniform for all growing z,
    not just z<=A log K. Their fixed large-Z choice is made before
    choosing the bounded core's U and t_lo.

12. The favored patch has a positive signed factor before applying 459d:
    c sin(u/N)+s cos(u/N)>=(kappa/2)(s+N^-1) for u in [1,2].
    The unsigned Gram cannot be used without this step. Its N^-3
    size times the normal yields exactly d_N.

13. Fixed-Z core: the whole inner and negative-wall bounds are fixed
    on J=[t_p/2,T_hi] BEFORE choosing U or moving t_lo toward t_p.
    Their constants may be very large but are finite. The finite outer
    strip's scalar coefficient grows quadratically in U at t_p.
    Choosing U first and t_lo afterward is noncircular.

14. Core phase check: the ORIGINAL phase 2K d.Y has u derivative
    at least cN^2 separately on each fixed shadow patch. The full
    scaled amplitudes have bounded derivatives. Thus each complex square
    tends to zero by integration by parts. Halving the summed trace
    gives precisely the coefficient R in (35), including the signed
    z/t sinh term. There is no phase adjustment between walls or patches.

15. Transverse sector: kappa^2<=epsilon/256 and
    (16/3)delta<=epsilon/7500 leave a fixed half-epsilon height gap
    between the favored outer endpoint and the ENTIRE inner support.
    The complete negative outer support lies much lower as well.
    The signed patch factor remains positive across c=0.

16. Backward sector: using an offset patch avoids asserting that the
    phase derivative at the support point is nonzero. The two offset
    tangent components differ by 2(d.a)sin(beta_0), so one has modulus
    at least kappa sin(beta_0). Both offsets remain uniformly illuminated
    and within the allowed small support-height loss. The leading GO
    complex square is O(K^-1) by a direct integration by parts; its
    actual-current error is integrated in modulus, not differentiated.

17. Signed subtraction: in every sector the proof has the form
    retained positive outer matrix minus ENTIRE negative outer matrix
    minus ENTIRE inner absolute matrix. The inner signed matrix is
    bounded above by its absolute matrix. All discarded outer pieces
    are positive semidefinite. This is the valid direction of every
    matrix inequality, including where the full outer profile diverges.

18. Uniform quantifiers: every finite geometry, source, cutoff and
    tolerance choice is made before the final K_0. Angular charts may
    translate with a, but their widths and derivative lower bounds are
    uniform. The finite sector estimates are already uniform before
    taking a maximum of thresholds. No roots are reselected.

## Adversarial regime checks

These are checks of the written bounds, not experiments or certification.
No refuting example was found in these regimes; that alone is not a proof.

- a=d: the inner norm and negative outer norm both have scale N^-4.
  The finite positive outer pole strip supplies the extra fixed margin;
  the large-angle argument is not used at z=0.
- s=O(N^-1): possible actual endpoint reversal is covered by the CE^2
  term. The bounded-z core is chosen only after the adverse constants.
- |z| tending to infinity slower than log K: (31) still decays in |z|;
  there is no K^P left in this normalization. This was the critical
  possible gap in a direct polynomial-cost envelope argument.
- |z| comparable to log K or larger, up to s fixed: the same inequality
  applies. The extra normal/source factor is polynomial in |z| and is
  absorbed by exp(-|z|), rather than silently dropped.
- c=kappa and c=-kappa: the estimates are uniform on closed sectors,
  and both adjoining sector arguments are valid at each boundary.
- c=0: the transverse height argument applies directly, without a
  singular forward profile limit.
- a=-d: the explicit offset patch, rather than the stationary support
  point, carries the two-real-phase Gram.
- t=t_p and t=T_hi: no infinite outer scalar integral is used. All
  inner tail constants retain the positive margin T_delta-T_hi.
- The fixed long core strip U can be extremely large, and t_lo can
  lie extremely close to t_p. This does not alter the order of limits:
  both are finite and fixed before K, and no numerical representation
  of these constants is required by the existential statement.

## Scope and recommendation

Route worth continuing: yes. The bounded task has a complete coherent
author proof candidate. The recommended next action for main is a whole
independent audit, with attention to (17), (23), (30)--(31), and the
original-phase fixed-strip and backward Gram arguments, followed only
by a separately allocated complete native gate if main decides.

The first unaccepted statement here is the complete W19 comparison
itself. The global action-tail lower interface (L) remains a separate
unpaid problem, as does the original uniqueness target. This proof
does not claim that interface or an all-weight result for a finite pair.

No mathematical computation, actor, external message, gate, root
reselection, or physical equal-full-far-field construction was performed.
The only manuscript edits during this audit defined Gamma_* explicitly,
made the weight domains explicit, renamed the negative constant C_N to
C_bad to avoid implying N dependence, and removed a duplicated word.
