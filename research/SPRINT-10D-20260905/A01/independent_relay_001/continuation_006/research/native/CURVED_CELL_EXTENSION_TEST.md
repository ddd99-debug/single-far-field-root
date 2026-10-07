# Exact diagnostic for the attempted curved-cell extension

Status: supplementary author-side exact derivation, not a separate native verification and not a carrying premise in product_cell_v1. The original physical target is unchanged.

Claim tested: every bounded Dirichlet zero cell of a Helmholtz solution supplies a nonzero constant-coefficient directional ODE on the cell, just as a straight product cell does.

This claim is false without additional physical input. For the fixed k>0 define

    W(x)=sin(k|x|)/(k|x|), W(0)=1,
    B={|x|<pi/k}.

The convergent series sum_{n>=0} (-k^2)^n |x|^(2n)/(2n+1)! makes W real analytic everywhere, and the identity Delta |x|^(2n)=2n(2n+1)|x|^(2n-2) verifies (Delta+k^2)W=0 by termwise cancellation. W is zero on the whole smooth spherical boundary of B and nonzero inside it.

If a nonzero P(partial_e) annihilated W on any nonempty open subset, real analyticity would make it zero everywhere. On the full line x=t e, W(t e)=sin(kt)/(kt) is a smooth function tending to zero at both infinities and has value one at zero. It cannot solve a nonzero constant-coefficient ODE, by the elementary two-sided exponential-polynomial argument proved in the complete product_cell_v1 input. This is a contradiction.

Thus even an analytic spherical Dirichlet cell need not have finite constant-coefficient longitudinal spectrum. Straightening a curved boundary cannot be treated as preserving the global constant-coefficient physical operator. The exact missing ingredient would have to use the additional plane-plus-outgoing condition to control a general curved separator; bounded-cell geometry and Dirichlet eigenfunction status alone do not do so.

W is an auxiliary real standing-wave field, not the coefficient-one prescribed plane plus an outgoing scattered field of a nonempty obstacle. It is not an original counterexample and is not used to infer any impossibility of a physical pair. Its purpose is to keep the failed broad extension explicit and reproducible.
