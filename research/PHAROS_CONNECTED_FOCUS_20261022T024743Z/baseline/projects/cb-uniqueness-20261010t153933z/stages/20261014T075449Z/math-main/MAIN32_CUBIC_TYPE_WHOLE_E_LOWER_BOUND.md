# MAIN32 — a conditional cubic-log lower bound after the ENTIRE resonance minimum

PHAROS. Personal AUTHOR_UNVERIFIED carrying derivation, 2026-10-14. This follows the existing N10 question and does not create an assignment or a submission. I have now read N10's developing complete statement and proof through section12; the conditional entrance below is stated explicitly rather than treating that manuscript as a fact. MAIN30/31 are also unverified. Accepted ddd197 supplies the unchanged canonical response, its local H1 meaning and the entire finite-dimensional resonance space; accepted84ae is rank TWO and supplies no rank-one conclusion here. Native fact_search and gm_search before this derivation found the old rank-two/global-cost results and the current N10/main attempts; no novelty claim follows.

## 1. Conditional actual entrance and proposed conclusion

Keep the original nested pair, fixed unit plane, canonical source f_a and actual outgoing response v=v_a. Let E be its ENTIRE complex Dirichlet Helmholtz eigenspace in the original shell. On an ACTUAL compact interior rank-one arc suppose the finite-type coordinates have cubic sheet order, with

    exp(-i alpha(s))U(Xi(s,x,y))=A(s)x+i[b(s)y^3+x c(s,x,y)],
    A>0, b!=0, c(s,0,0)=0,
    Xi(s,x,y)=gamma(s)+x N_1(s)+y N_2(s)+O(x²+y²).

All coefficients and coordinate metrics are smooth, s is arclength, and the metric is the identity on the arc. This is a conditional actual-field entrance, not a prescribed model solution. Set rho=|U| and rho_e=(rho²+e²)^(1/2). On a fixed slightly larger compact chart assume the actual response has the UNVERIFIED N10 value estimate

    v(Xi(s,x,y))=v_C(s)+c_*(s)y log sqrt(x²+y²)+O(sqrt(x²+y²)), (32.1)

uniformly, with bounded c_* and v_C, and v in H1 on the tube. N10 proposes c_*=A sign(b)/(2pi) times integral phi_a(alpha+theta)sin(theta)dtheta, with all canonical source terms retained. That proposed source derivation must be checked separately. The present estimate does not differentiate the O(r) remainder in (32.1).

Let chi(Xi)=eta(s)zeta(x,y), where eta>=0 is smooth, compactly supported in this arc interval, and zeta is smooth nonnegative, supported in the actual chart and equal to one in a fixed normal neighborhood. Assume chi is not identically zero. Define

    M_e=min_(z in E) integral chi rho_e² |grad((v+z)/rho_e)|²,
    L_e=log(1/e).

The proposed whole-space lower bound is

    liminf_(e->0) M_e/L_e³
       >= (pi/324) integral eta(s) A(s)/|b(s)| |c_*(s)|² ds. (32.2)

This lower bound does NOT require an E vector matching v_C, and allows all minimizing coefficients to depend on e and grow. If a fixed z0 in E matches v_C on the active arc, the same assumptions imply the upper order M_e=O(L_e³). Neither existence of z0 nor any bounded-energy physical comparison is asserted.

## 2. Uniform coercivity away from the zero curve

There is an open ball W in the active tube, separated from the arc, on which chi>=c_W>0 and a=Lrho>0. Indeed the actual current formula contains -A b y³ grad x; at x=0 and small nonzero y this dominates the longitudinal O(y6) contribution. Continuity gives such W. This uses the actual field and not an auxiliary current.

For z in E the form B_W(z)=integral_W rho²|grad(z/rho)|² is positive definite. Zero would give z=C rho on the connected W. Since Lz=0 and Lrho=a>0 there, C=0; interior unique continuation in the connected original shell then gives z=0. Finite dimensionality gives B_W(z)>=c||z||_E². Smooth convergence rho_e->rho on W makes this uniform for small e. The same argument with Lrho_e>0 proves strict positivity of the full regularized quadratic on E and existence/uniqueness of its finite-dimensional minimizer z_e.

For any sequence along which M_e/L_e³ stays bounded, the triangle inequality on W gives

    ||z_e||_E² <= C[M_e+integral_W rho_e²|grad(v/rho_e)|²]
               <= C(1+L_e³).                           (32.3)

The last integral is bounded because v is H1 and rho stays away from zero. Thus every smooth compact-tube norm of z_e is O(L_e^(3/2)). There is no O(1) coefficient claim. If no sequence with bounded normalized minimum exists, (32.2) is automatic. We henceforth work along an arbitrary such sequence.

## 3. A logarithmically long strip in the actual anisotropic layer

Fix K>3, and fixed 0<d<M<infinity. Write L=L_e and take

    e^(1/3) L^K <= |y| <= L^(-K),
    x=|b(s)| |y|³ u/A(s),       d<=|u|<=M.             (32.4)

For small e this entire set lies where zeta=1. Its Euclidean volume is O(L^(-4K)). All metric/Jacobian errors tend uniformly to zero. On (32.4), rho_e²/rho²=1+O(L^(-6K)). Direct differentiation of the EXACT rho²=A²x²+(b y³+xc)² gives

    partial_x log rho_e
       = [A(s)/(|b(s)||y|³)] [u/(1+u²)] [1+o(1)],      (32.5)

uniformly in s,y and d<=|u|<=M. The relative error is valid because d>0 is fixed; it is bounded by C_(d,M)(|y|+L^(-6K)). In particular no estimate divides by u=0. After the x change of variable,

    |partial_x log rho_e|² dx
       = [A(s)/(|b(s)||y|³)] [u²/(1+u²)²] [1+o(1)]du. (32.6)

The y-positive and y-negative copies have the SAME leading positive weight. Their small different actual metrics are absorbed by a common uniform 1-o(1) lower bound, even if the curve-constant term below is large.

Taylor expansion of the smooth z_e, with (32.3), and (32.1) give on both strips

    v+z_e=a0_e(s)+y[c_*(s)log|y|+a1_e(s)]+R_e(s,u,y),
    |R_e|<=C |y|+C L^(3/2)|y|²,                       (32.7)

where a0_e=v_C+z_e|_C and a1_e is the actual first y derivative of z_e on C. The replacement log sqrt(x²+y²) by log|y| costs O(y4) inside the brackets. In particular |R_e|<=C'|y| uniformly for K>3. No bound on a0_e or a1_e is needed in the cancellation below; the polynomial coefficient bound only controls the Taylor remainder.

## 4. The ordinary gradient cannot erase the concentrated quotient cost

In coordinates the full positive quadratic is bounded below, up to 1-o(1), by the square of its x covector component. For 0<t<1,

    |partial_x(v+z_e)-(v+z_e)partial_x log rho_e|²
      >=(1-t)|(v+z_e)partial_x log rho_e|²
                      -t^(-1)|partial_x(v+z_e)|².     (32.8)

Take t=L^(-1/2). The integrated gradient error over (32.4) is o(L³): the fixed v term is at most its finite H1 norm times L^(1/2), and the z_e term is at most C L^(7/2) times the strip volume O(L^(-4K)). These are both o(L³). This proof never differentiates (32.1).

Likewise apply |P+R|²>=(1-t)|P|²-t^(-1)|R|² to (32.7). By (32.6), its remainder cost is at most

    C L^(1/2) integral_(e^(1/3)L^K)^(L^-K) dy/y
       =O(L^(3/2))=o(L³).                             (32.9)

All bounded weights and compact s integration are retained. Hence we may use the exact polynomial part P in (32.7) at a relative loss tending to zero and an additive o(L³) error.

## 5. Paired halves and minimization over every possible linear jet

At the same positive y and u, the positive and negative copies of P are a0_e plus or minus yF_e, where F_e=c_* log y+a1_e. The algebraic identity

    |a0+yF|²+|a0-yF|²=2|a0|²+2y²|F|²

holds for arbitrary complex values. Thus the curve-constant term is nonnegative and can be discarded WITHOUT assuming curve matching or bounding that term. Set

    J_(d,M)=integral_(d<=|u|<=M) u²/(1+u²)²du.

Equations (32.6)--(32.9) imply

    M_e >=(1-o(1)) 2 J_(d,M) integral eta A/|b|
              integral_(e^(1/3)L^K)^(L^-K)
                    |c_* log y+a1_e|² dy/y ds -o(L³). (32.10)

The actual finite-dimensional relation between a1_e(s) values can only increase this infimum. We therefore minimize independently over ALL complex constants a at every s, a legitimate enlargement for a lower bound. With t=-log y, its interval length is

    ell_L=L/3-2K log L.

Completing the square around the interval midpoint proves exactly

    min_(a in C) integral_interval |-c_* t+a|²dt
                              =|c_*|² ell_L³/12.     (32.11)

This is the elementary variance of a linear function, including c_*=0. Divide (32.10) by L³, use ell_L/L->1/3, then let d decrease to zero and M increase to infinity. Since J_(d,M)->pi/2 by u=tan theta, the coefficient is

    2(pi/2)/(12*27)=pi/324.

This proves the proposed conditional (32.2) for the ENTIRE E, with all growing resonances retained. The loss from the fixed-adjustment coefficient pi/81 is real in the lower estimate: an e-dependent linear jet may subtract the mean of log y. We have not proved that the allowed actual E realizes the optimal linear jet, so pi/324 is not claimed as the exact minimum coefficient.

## 6. Upper order if the actual curve value is matchable

Suppose additionally some FIXED z0 in E satisfies v_C+z0|_C=0 on the active arc. Then (32.1) gives |v+z0|<=C r(1+|log r|). The actual-field identity and estimates in MAIN31/N10 give

    V_e <= C[(y6+e²)/(x²+y6+e²)²
                   +x²y4/(x²+y6+e²)²+1].             (32.12)

This bound can also be derived directly from J=-Ab y³ grad x+Ax grad(by³)+Ax² grad c-x(by³+xc)grad A+rho²grad alpha, retaining the actual metric. The second summand has uniformly bounded transverse integral; multiplied by bounded |v+z0|² it remains bounded. For the first summand, split |x|<=|y| and its complement. On the first set use r²(1+log²r)<=C y²(1+log²|y|), integrate x to obtain C/sqrt(y6+e²), and then integrate y. The range |y|>=e^(1/3) is bounded by C integral (1+log²y)dy/y=O(L³); the inner range is O(L²). On |x|>|y|, use r~|x| and (y6+e²)/(x²+y6+e²)²<=C/(x²+y6+e²); the product r²(1+log²r) has uniformly bounded total integral. Hence P_e^chi(v+z0)=O(L³).

For the fixed H1 vector w=v+z0, expansion and integration by parts give

    E_e^chi(w)-P_e^chi(w)
       =integral chi(|grad w|²-k²|w|²)
                +integral |w|² grad chi·grad log rho_e.

The first term is fixed finite; the second is bounded because w is bounded and integral_tube |grad log rho_e|<=C, obtained by x integration and the integrability of |log|y||. Thus E_e^chi(v+z0)=O(L³). This pays only the upper ORDER and does not claim a sharp upper coefficient without further error tracking.

## 7. Actual physical use and what is still missing

If the whole N10 source asymptotic is correct, the coefficient in (32.2) is the square of a specified first circular moment of the ORIGINAL phi_a, with its p-e_a and both q/r formulas unchanged. A nonzero coefficient forces a cubic-log minimum even after every e-dependent resonance adjustment. This is stronger than simply observing fixed-shift divergence or defining a finite-energy condition. It remains conditional on an actual cubic-type arc and its source-response estimate, and supplies no physical upper bound on M_e.

The global ddd197 cost is of order1/e and retains outer radiation and nodal traces; its mere finiteness does not conflict with L³. Neither the canonical normal equations nor positivity of delta_a² has been shown to force c_* nonzero, an arc to exist, or a bounded local comparison. No N/X/CB/SC exclusion follows. Existing N10 remains the sole author of the rank-one whole object; this note is exposed advice for possible later comparison, not a new native review or a claim of author receipt.
