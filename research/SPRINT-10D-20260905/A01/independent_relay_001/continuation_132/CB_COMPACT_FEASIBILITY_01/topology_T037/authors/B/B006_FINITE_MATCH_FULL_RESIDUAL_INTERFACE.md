# B006 — what an actual antipodal finite match would certify about its full residual

AUTHOR_RESEARCH, same object and constants as B005. Conditional on ACTUAL exact finite matching from the complete physical PDE, not a finite solver or chosen density. This file does not assert such a pair has been returned.

## Exact norm transfer from the paid touching-sphere trace

In dimensionless coordinates let v have angular trace norm M<=M_* on R, and suppose every farfield coefficient through degree N vanishes. Its outgoing expansion is

v(r,omega)=sum_{l>N,m} v_lm(R) h_l(r)/h_l(R) Y_lm(omega),
(F_+-F_-)_lm=4pi(-i)^(l+1) v_lm(R)/h_l(R).

The positive squared-Hankel formula in B004/B005 makes |h_l(R)| nondecreasing in l: each positive coefficient c_j(l) is a product of factors l(l+1)-s(s-1) times a positive factor and increases with l; higher l adds positive terms. Therefore

||F_+-F_-||_L2(S2) <=4pi M_*/|h_{N+1}(R)|
 <=4pi M_* R^(N+2)/(2N+1)!!.                                   (1)

In physical coordinates this is

||F_+-F_-||_L2(S2) <=(4pi/k) M_* (kR_physical)^(N+2)/(2N+1)!!.    (2)

M_* is the explicit original-plane/geometry/Schur bound from B005, with all its radius and slope inputs put in dimensionless coordinates. No finite PDE approximation appears. The bound tends to zero for fixed bounded R and uniform M_*. It is sharper than separately estimating two tails by the source L1 norm because it uses the actual trace of the outgoing difference.

An actually obtained finite matching pair with paid geometry and M_* would therefore have a rigorous COMPLETE residual upper bound (1), not only a finite projected equality. Whether that upper bound is small enough for a desired quantitative target is a separate comparison. Here no computed or exhibited finite pair is declared certified merely from the conditional formula.

## Exact finite modes versus approximate coefficient recovery

If instead only ||Pi_N(F_+-F_-)||_2<=epsilon_F is certified, then norm orthogonality and the same high-part trace estimate give the conservative bound

||F_+-F_-||_2 <=epsilon_F+4pi M_*/|h_{N+1}(R)|.

For the NEAR-field comparison in B005 the retained error must also be paid. At r=R+tau, its pointwise contribution is at most

epsilon_F/(4pi) * sqrt{sum_{l=0}^N [(2l+1)/(4pi)]|h_l(r)|^2}.      (3)

The large high-degree Hankel factors in (3) cannot be discarded. Thus replacing exact projected matching by a small numerical projected residual does not automatically preserve B005's finite-order contradiction. Formula (3) is analysis only; no approximate solve was performed.

## Geometry/terminal limitation

For a sequence with a=||h||_infinity tending to zero, the explicit farfield upper bound may improve while the non-diagonal witness disappears. The trace/tail estimate does not prevent that and does not restore a fixed positive witness. Conversely, if the lead pays the actual lower derivative and gradient budgets and a stays bounded below, B005 provides a quantitative upper limit on admissible matching degree N. Neither statement resolves the unrestricted CB or SC target.

## First open arrow

Combine an actual source-specific finite feasibility construction and its SAME fixed non-diagonal protection with the full nonlinear/source budget; for the proposed antipodal exclusion, the currently missing input is the uniform lower derivative/gradient tube identified in B005. No old acceptance or compactness theorem supplies it.
