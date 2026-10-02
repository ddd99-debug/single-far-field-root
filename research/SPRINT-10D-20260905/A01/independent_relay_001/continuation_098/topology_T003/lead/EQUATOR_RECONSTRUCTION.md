# Lead reconstruction of the actual equatorial mechanism

Working reconstruction, not a reviewed or submitted claim. Dimensionless variables t=kr, K=40, mu=x.d/|x|. All j_l,y_l below are real spherical Bessel functions on positive real arguments, h_l=j_l+i y_l. Define

    w_l(t)=j_l(t)y_l(K)-j_l(K)y_l(t),
    c_(2m)=binom(2m,m)/4^m,
    a_(2m)=(4m+1)c_(2m)y_(2m)(K)/(j_(2m)(K)^2+y_(2m)(K)^2).

The exact radial bracket of the actual coefficient-one plane response is

    j_l(t)-j_l(K)h_l(t)/h_l(K)=i w_l(t)/h_l(K).

At the equator odd Legendre terms vanish and i^(2m)P_(2m)(0)=c_(2m)>0. Taking the real part therefore yields the complete identity

    Re U(t,0)=sum_(m>=0) a_(2m) w_(2m)(t).

This uses the full source coefficients. The series is absolutely convergent at every fixed t>0 by the factorial bounds on the actual source; no uniform convergence at t=0 is asserted.

## Exact sign of the entire high tail

Only the two real finite inequalities y_41(40)<y_40(40)<0 are needed to prove y_l(40)<0 for every l>=40. Indeed the exact recurrence y_(l+1)=(2l+1)y_l/40-y_(l-1), and y_l<y_(l-1)<0, give

    y_(l+1)<((2l+1)/40-1)y_l<y_l   (l>=41).

Put g_l=t w_l. The radial ODE and Wronskian give

    g_l''=[l(l+1)/t^2-1]g_l,
    g_l(40)=0,  g_l'(40)=-1/40.

For l>=40 the coefficient in brackets is strictly positive throughout (0,40]. Thus g_l is positive just to the left of40. If it had another zero t0>0, integration of g_l''=q_l g_l between t0 and40 would imply

    integral_(t0)^40 (g_l'^2+q_l g_l^2) dt=0,

contradicting g_l'(40)=-1/40. Hence w_l(t)>0 for all 0<t<40 and l>=40. Consequently every omitted even term l>=42 in the finite upper sum has strictly negative real sign. In particular, defining

    V(t)=sum_(l=0,2,...,40) a_l g_l(t),

one has the exact one-sided inequality

    t Re U(t,0) <= V(t),  0<t<40.

The infinite tail has not been set to zero or approximated by its largest member. Its sign gives the inequality at each positive radius, including arbitrarily close to the center.

## Independent reconstruction of the proposed finite-cell enclosure

On a closed cell [a,b] with center c, exact halfwidth h>=max(c-a,b-c), let v=1+41/a. For every l<=40, |q_l(t)|<=v^2 on the cell. Set M_l=|g_l'(c)|+v|g_l(c)|. For any segment from c of length<=h, the integral equations imply

    |g_l'(t)|+v|g_l(t)| <= M_l+v integral_c^t (|g_l'|+v|g_l|) |ds|.

Taking the supremum, if vh<1, bounds this weighted norm by M_l/(1-vh). Therefore

    |V(t)-V(c)| <= h/(1-vh) sum_l |a_l| M_l.

Every quantity on the right must be enclosed outward, including center and halfwidth. A strict negative upper endpoint for V(c) plus this variation bound certifies the entire closed cell. The root identified that floor halfwidths can omit one fixed-point unit; that initial implementation is preserved and requires exact coverage guards or enlarged halfwidth before carrying use.

For the outer endpoint [40-delta,40], put v=1+41/(40-delta). Since g_l(40)=0 and g_l'(40)=-1/40, the same integral bound gives

    |g_l(t)| <= delta/[40(1-v delta)]
    |g_l'(t)+1/40| <= v^2 delta^2/[40(1-v delta)].

Thus V'(t)>0 follows from the explicit strict inequality

    -sum_l a_l/40 > (sum_l |a_l|) v^2 delta^2/[40(1-v delta)].

Because V(40)=0 exactly, this proves V(t)<0 to the left. This is a derivative enclosure at the original wall, not evaluation of nearly cancelling outer-boundary values.

The center interval and all numerical endpoint values still require the author's exact certificate and proof. These formulas alone do not yet establish V<0 on the whole interval.

## Physical wall consequence if V<0 is certified

Let E be any bounded open material containing0 with closure E contained in B_(40/k)(0), and choose a unit vector e perpendicular to d. The connected component of {s>=0:se belongs to E} containing0 starts at0 and has a finite positive right endpoint rho<40/k. The point rho e lies on the material boundary. The complete continued field is analytic there because rho>0. If its full Dirichlet trace vanishes on that wall, then U(rho e)=0, contradicting Re U(k rho,0)<0. No star-shapedness, spherical symmetry, or genus hypothesis is needed for this ray argument.

For a smooth embedded ball material E, the exterior is connected and avoids0. A full zero wall would make the mathematical continuation a solution of the actual sound-soft exterior problem for E: it has the same coefficient-one p, the unchanged outgoing scattered remainder, and zero trace on the entire boundary. Exterior uniqueness then identifies it with U_E. Conversely, equal far fields give equality outside the original sphere by Rellich; analytic unique continuation in the connected exterior of E identifies U_E with the separately constructed continuation. This never evaluates the physical sphere field inside its material; continuation is explicitly a distinct mathematical operation.

Thus a complete equatorial sign theorem would exclude this fixed sphere seed for SC and CB inner materials. It would not prove general CB/SC uniqueness and would not claim a new theorem merely from the classical ray-exit implication.
