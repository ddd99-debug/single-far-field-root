# Author stress tests during req2 verification

Req2 is pending; these notes are not an independent verdict and are not part of its submitted bytes.

1. Variable Q: the frozen qbar^n normalization would be unbounded relative to Q^n for any fixed different Q. R6 uses the actual factor (Q/qbar)^(n+1), and the normalized spherical logarithmic derivative cancels the l/Q term. This repair is already in req2.

2. Uniform derivative bookkeeping at the axes: a raw mu derivative of a divided difference at mu=+/-1 can involve Phi derivatives of order 2j+1, so the informal 'at most three more derivatives' count in J section1 must be understood away from the diagonal. The actual uniform bound at the diagonal uses the FIXED interior disks already specified there. More explicitly, +/-r stay a fixed positive distance from both boundaries of A_H since H-log(1/Q)>=sigma_*>0. On a fixed small complex mu disk about each pole both roots r(mu+/-sqrt(mu^2-1)) lie in those interior map disks. Cauchy's formula in those disks bounds every required Phi derivative by its sup norm with constants depending on sigma_*, not the iteration margin delta. The symmetric expressions M,J and the pole-removed K are holomorphic on these fixed mu disks. Cauchy's formula in mu then bounds all required rotated derivatives. On the complement of smaller pole disks the root denominators are separated and ordinary finite derivative counting applies. Thus the twelve-derivative geometry neighborhood suffices, without incorrectly claiming that raw pole differentiation never uses higher Phi derivatives. Preserve this explicit clarification if a clean repaired proof is materialized; do not silently edit req2.

3. Xi regularity: multiplying w Phi' by f and differentiating twelve times naively asks for Phi order13. J section2 explicitly corrects the claimed domain: first bound Xi in sup norm on H-2delta, then use Cauchy on H-3delta, obtaining delta^-15 with no thirteenth derivative assumption. The later complex parameter and induction steps use H-3delta and H-8delta. A clean proof should display the corrected H-3delta directly; the submitted qualification must not be lost.

4. Complex-Q contour: after y is conjugated by Q^(-xN), the forward Green exponent cancels and the reverse one decays with twice the degree. The outgoing boundary lift includes Q^N on its normalized load. These signs agree with N's actual outgoing Robin condition; no standing shell condition is inserted.

5. Full nonlinear derivative: common conformal variation has an outer tangential term Im(f) partial_theta F. It was kept and estimated by the ACTUAL residual, producing a quadratic error. The inner tangential term vanishes because the whole inner trace is zero. It was not discarded at the nonzero outer trial trace.

6. Fresh exact rational algebra tests in test2/TEST2 check the Laurent formulas, translation/dilation/modulus conventions, signed flux polynomial, and the scalar induction normalization. They do not certify a finite cutoff as an infinite physical construction. Infinite estimates are in C,N,R,J.

7. Endpoint stress: END tests the proposed actual local pair, including its full restricted eigenspace. It does not rule out a continued branch beyond the neighborhood or another original pair. The pure-plane endpoint is not part of the local candidate.
