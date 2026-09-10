# Boundary attacks and their disposition

AUTHOR_CANDIDATE. These are explicit checks of the proposed statement, not a
fresh verifier verdict. Every analytical argument is included in PROOF.md.

1. **Wrong beta exponent.** For falling denominators the beta density is
   t^(nu-k-1)(1-t)^(k-1), so the external power is t^(nu-1), and the
   t^n kernel is t^(-1/2)K_u(t). For rising denominators it is t^nu,
   so the t^n kernel has t^(1/2). The Laplace factors are exp(-s/2)
   and exp(-3s/2), respectively. Both signs and half-unit shifts are
   independently checked by 112 exact rational inverse-n coefficient
   comparisons, and proved by the exact beta formulas.
2. **Illegitimate beta continuation.** The beta integral to zero is used
   only for k<N=floor(n/2), where nu-k>0. The high-k kernel is integrated
   only over [theta,1]. Its factorial tail is bounded there directly.
   No divergent beta integral for k>=nu occurs.
3. **Losing the theta exponent.** On [0,theta], retain theta^(nu-k) before
   summing. Factor theta^(n+1/2), and absorb theta^(-k) into a convergent
   factorial sum. The denominator is at least n/2. The result is the
   stronger O_theta(theta^n/n), not theta^(n/2). The explicit bound was
   tested in 24 exact rational cases after 372 finite beta identities.
4. **Replacing complete Y/H by S.** The native bound is used for complete
   B^Y,B^+,B^- through the cylindrical-order crossings, with growing N.
   Its exponentially supergeometric remainder includes the connection and
   radiation differences. No S-only holomorphy or equality is inferred.
5. **Closure under n without qualification.** The bounded class is not
   closed: n*1=n. Exact integration by parts gives the full polynomial
   part and the necessary and sufficient condition that it be constant.
   The enlarged polynomial/Laplace class is closed.
6. **A single cutoff is insufficient.** Multiplication changes the error
   exp(-T0 n) to n exp(-T0 n), which is not O(exp(-T0 n)). A margin
   T<T1, equivalently a larger theta, absorbs the polynomial loss. The
   class requires every sufficiently short cutoff; the Bessel result
   allows every finite T and therefore provides that margin.
7. **Formal inverse instead of actual reciprocal.** The Volterra inverse
   series converges normally by the exact simplex factorial bound. The
   truncated actual product equals 1 plus an exponentially small error,
   and the actual sequence tends to nonzero c, so division is justified.
   135 exact finite coefficient cancellations check the resolvent signs;
   they do not replace its normal-convergence and actual-product proofs.
8. **Zero constant.** The nonzero sequence exp(-n^2) has zero germ but
   reciprocal exp(n^2), outside the polynomial class. The nonzero-constant
   condition is retained. For fixed polynomial divisors the eventual
   inverse is proved separately by exact exponential-polynomial kernels;
   12 exact identities check that construction.
9. **Entire kernel mistaken for a global Laplace transform.** For u>0,
   one positive term of k^B(s) with index j+1/2>n makes the integral
   of exp(-ns)k^B(s) over [0,infinity) diverge. Entireness in s does
   not authorize that integral or construct an actual complex-order
   interpolation.
10. **Mellin germ mistaken for the exact symbol.** The actual complete
    difference B^+_n-B^-_n=2iE is nonzero for every sufficiently large n
    at fixed positive radius, yet has zero entire Mellin germ. The exact
    physical radiation is retained as a flat sequence, not set to zero.
    Arbitrary finite head changes are also invisible to the germ.
11. **A normalized divisor confused with an unnormalized one.** The exact
    radius factor is alpha^(n+1). A fixed shifted difference divided by
    this factor has constant alpha^j-1, so inversion is valid eventually
    for a!=b and j!=0. No complex-order zero-free statement is obtained
    by this positive-integer argument.

No error was found in the resulting bounded statement after these attacks.
This is author-side mathematical work only. The dependent native Theorem 2
remains a separately reviewed candidate. The next application gap is to
identify the COMPLETE actual two-radius signed combination in an appropriate
endpoint representation with a nonzero effective germ; no such reduction or
lower bound is proved here. The separate root endpoint manuscript was not
read or used as a proof premise in this task.
