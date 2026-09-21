# Further exact transport calculation while req1 is pending

AUTHOR_RESEARCH outside req1. The exact submitted request and all its statements remain unchanged. This is a genuinely dependent physical test of the previously undecided balanced finite geometry, not a second master or a new mechanism.

## General orthogonal closed contact

Let gamma(s) be any smooth closed curve parametrized by arclength, with orthonormal smooth normal vectors n1,n2 equal to the two wall normals. Put t=gamma', t'=kappa1 n1+kappa2 n2, n1'=-kappa1 t+tau n2, n2'=-kappa2 t-tau n1. Neither choice of ambient orientation is required. In the normal tube gamma(s)+Xn1(s)+Yn2(s), let a=1-kappa1 X-kappa2 Y and D=partial_s-tau J. Then

Delta=Delta_perp-(kappa1 partial_X+kappa2 partial_Y)/a+a^-1 D(a^-1 D).

Suppose wall graphs are X=a2(s)Y^2+a3(s)Y^3+O(Y^4) and Y=b2(s)X^2+b3(s)X^3+O(X^4). The same finite-order argument gives P_n=A H_n, n even, and
P_(n+1)=A[Q_c+(kappa1 X+kappa2 Y)H_n/2],
Q_c=-n b2 Re zeta^(n+1)+n a2 Im zeta^(n+1).

At the next degree the RHS is
A F_n-A''H_n+n(2tau A'+tau' A)Re zeta^n+(tau^2n^2-k^2)A H_n,
F_n=(kappa dot grad)Q_c+|kappa|^2 H_n/2+3(kappa dot x)(kappa dot grad)H_n/2.

The resonant sine projection removes all H_n and H_(n-2) terms. Its projection of (kappa dot x)(kappa dot grad)H_n is zero: the remaining cosine(n-2) product integrates to zero as well. The projected (kappa dot grad)Q_c is n(n+2)(a2 kappa2-b2 kappa1)/2, which cancels EXACTLY the corresponding endpoint contribution. Thus the full transport simplifies to

tau A'+(tau'/2)A=(n+1)(a3-b3)A.                         (G)

For tau nowhere zero, a nonzero A is nowhere zero and periodicity gives the necessary condition
integral_gamma (a3-b3)/tau ds=0.

This is substantially broader than the special circle result and does not depend on second wall curvatures or the leading order n. It remains restricted to whole exposed orthogonal closed contact with nonvanishing tau; zeros of tau and nonorthogonal rational contact are not covered. No arbitrary original pair is reduced to these hypotheses.

## Executed balanced-family calculation

For the analytic repaired family at mu=0, scale b=1 for geometric calculation and set delta=1/R. At the second curve p=(-1,-1), put xi=-cos theta+sin theta and a=1+delta xi. The exact correction is beta=-delta^2/(a^2+delta^2), w=(X^2+Y^2)^2/4, H=f1-beta w f2.

In the old orthonormal frame (n1,n2,e_s), the two unit outward normals have expansions
N1=(-delta^2,-1+delta^2/2,-delta+xi delta^2)+O(delta^3),
N2=(-1+delta^2/2,0,delta-xi delta^2)+O(delta^3).
All remainders are smooth uniform functions of theta with the finite derivatives needed below. The new normal twisting rate along the actual second curve is tau2=-delta+O(delta^2), hence nowhere zero for sufficiently small positive delta.

To compute actual Cartesian third jets, take a straight line from the contact point with velocity alpha N1+beta_v N2 (beta_v is a scalar direction coefficient, not the geometric beta). Its normal coordinates through order delta^2 are
X(t)=-1-beta_v t+delta^2[-beta_v t/2+alpha(alpha-beta_v)t^2]+O(delta^3),
Y(t)=-1-alpha t+delta^2[(beta_v-alpha/2)t+beta_v(beta_v-alpha)t^2]+O(delta^3).
These follow from the actual cylindrical straight-line formulas: rho(t)=sqrt((rho0+v_r t)^2+v_s^2t^2), theta(t)=theta+arctan(v_s t/(rho0+v_r t)), z(t)=z0+v_z t. In this regime v_s=O(delta), so theta(t)-theta=delta^2(beta_v-alpha)t+O(delta^3); the extra radial curvature term starts at order delta^3.

Substitution gives
f2=2 beta_v t+(alpha^2+beta_v^2)t^2+delta^2[beta_v t+(beta_v^2-alpha^2)t^2]+O(delta^3),
H=2 alpha t+(alpha^2+beta_v^2)t^2+delta^2[alpha t+(2alpha^2+4alpha beta_v+4beta_v^2)t^2+(2alpha^3+6alpha^2 beta_v+6alpha beta_v^2+6beta_v^3)t^3]+O(t^4 delta^2)+O(delta^3).

The error notation is in a fixed small t-neighborhood with enough derivatives to read third jets. For a defining function F with gradient g N1 and zero tangential first derivative, its implicit graph coefficient is a3=-F_222/(6g)+F_12 F_22/(2g^2). The corresponding formula for the second wall interchanges indices. The above full Cartesian jets yield
a3=-2delta^2+O(delta^3), b3=O(delta^3),
where the normal-coordinate graphs are now based on N1,N2 at the second curve. Its arclength element is delta^-1(1+O(delta))dtheta. Therefore

integral_second_curve (a3-b3)/tau2 ds=4pi+O(delta),

which is NONZERO for all sufficiently small positive delta. The dimensional version with arbitrary b is the same dimensionless integral. If (G) is fully checked, this excludes actual same-plane equality at the formerly undecided mu=0 as well, without an auxiliary incidence or a field in a solid.

## Pending obligations

The general operator/endpoint cancellation and the uniform differentiable straight-line expansions must receive a full author check and an independent complete fresh proof before this extension is accepted. Req1 does not contain them. Its submitted claim that it makes no assertion at mu=0 remains true historical scope, not an error. This extension, if correct, eliminates the balanced point of THIS finite analytic construction, not all possible finite geometries or the original universal alternative.
