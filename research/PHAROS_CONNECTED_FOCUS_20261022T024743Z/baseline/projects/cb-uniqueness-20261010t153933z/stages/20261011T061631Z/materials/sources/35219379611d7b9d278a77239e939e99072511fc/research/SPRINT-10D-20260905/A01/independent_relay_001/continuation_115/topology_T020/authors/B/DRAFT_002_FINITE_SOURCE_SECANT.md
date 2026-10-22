# B draft 002: exact compatibility of a finite real source secant

This supplements draft001 and preserves it unchanged. It independently tests the lead's proposed finite-source direction, using the actual old graph tangent and whole outgoing map. It is not a new zero-control state or a claim that changed geometry is harmless.

Write U=u'(t0), C=chi'(t0), v_xi=xi'(t0), and keep t0, zeta*, chi* fixed. Define two fixed entire normalized incident templates

    J0=[(1-t0)(m+zeta* h)+t0 exp(-i chi*)p]/zeta*,
    J1=[(1-t0)U h+(1/(1-t0)-i t0 C)exp(-i chi*)p]/zeta*.

They are exact linear combinations of the actual regular templates and the SAME coefficient-one plane. They are not independent free complex controls. The real scalar z below is a source-path parameter, NOT the material barycenter (denote the latter b_ctr).

For z>=0 set

    w(z)=t0+z/(1-t0)-i t0 C z,
    q(z)=|w(z)|,
    beta(z)=(1-t0)/(1-t0+q(z)),
    t(z)=q(z)/(1-t0+q(z)),
    u(z)=u*+U z,
    phi(z)=-arg w(z), chi(z)=chi*+phi(z).

Since Re w(z)>=t0>0 this is a single real smooth phase branch. It satisfies t(0)=t0, beta(0)=1, t'(0)=1, phi'(0)=C. Direct multiplication, without rescaling the residual, gives the EXACT raw identity

    R(xi,u(z),chi(z),t(z))=beta(z) M_xi[J0+z J1].       (S1)

Indeed (1-t)=beta(1-t0), and t exp(-i phi)=beta w. The plane in the PHYSICAL incident still has coefficient t, with original p unchanged; t<1 at every finite z. For z>=0, q'(z)>0, so this parametrizes an increasing actual t; it does not relabel an old state.

At the anchor, the whole graph derivative and M_* J0=0 give

    M_* J1=-D_xi R_* v_xi,
    K M_* J1=0.                                      (S2)

Proof: the derivative of the incident represented in (S1) at zero is -J0/(1-t0)+J1. M_* J0=0, so R_t+D_lambda R lambda'=M_* J1. The actual graph derivative supplies (S2). Equivalently insert the three independently derived returns of P_*, i P_*, H_* from draft001; their coefficients cancel exactly. This is a whole-trace identity with all modes, not only a two-by-two formal identity.

Thus on the FROZEN actual walls, for every allowed finite z,

    R_frozen(z)=-beta(z) z D_xi R_* v_xi,
    K R_frozen(z)=0.                                 (S3)

All finite compatibility cost of this particular frozen-wall source secant vanishes exactly. No claim that R_frozen itself vanishes follows. Applying the OLD geometry derivative to z v_xi cancels R_frozen after the factor beta is retained. The current-source geometry derivative and a finite re-solve are different objects and must still be tested.

For the actual affine geometry predictor xi_z=xi*+z v_xi (if geometrically legal), let

    Z(z)=M_xi_z J0, L(z)=M_xi_z J1.

The true raw predictor residual is beta(z)[Z(z)+z L(z)], with Z(0)=0 and Z'(0)+L(0)=0. On any already justified twice-differentiable common physical/analytic domain,

    R_pred(z)=beta(z) z^2 integral_0^1
       [(1-r) Z''(rz)+L'(rz)] dr.                   (S4)

This integral keeps the changed old-source solve and the complete geometry derivative of the second source. Its exact compatibility return is K applied to the WHOLE integrand, divided by t0 if normalized source cost is requested. No term is discarded and K is fixed at the anchor.

Writing f(z)=Z(z)+zL(z), the true second coefficient is f''(0)/2=Z''(0)/2+L'(0); it is not JP x0. A finite bound would need

    |K integral_0^1[(1-r)Z''(rz)+L'(rz)]dr|/t0

on the candidate geometry segment, together with the full strong trace norm, outer speed, constant flux and chart/source/center budgets. Fixed-wall cancellation (S3) is insufficient to bound this current-wall quantity.

Next attack: retain the full real high/low response in this integral and test whether its pairing has any additional exact identity or favorable finite estimate. Until then (S3) is a source-specific exact simplification; (S4) is a precisely identified unpaid geometry-return problem.
