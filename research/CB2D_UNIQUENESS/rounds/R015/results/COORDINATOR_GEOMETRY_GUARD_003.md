# Explicit geometry costs for C's reflection chart

R015 coordinator author calculation; a standard geometric certificate tool,
not an original uniqueness or existence result. It is not independently
reviewed. It applies only to the deliberately chosen radial candidate family.

Let rho be a real C-infinity 2pi-periodic function, with certified uniform
bounds 0<a<=rho<=b, |rho'|<=M1, |rho''|<=M2. The boundary
X(theta)=rho(theta)(cos theta,sin theta) is an embedded smooth Jordan curve,
its interior contains B_a and lies in B_b, and its exterior is connected.
Its reflected partner has radial function rho(-theta) and the same bounds.

Assume the sin(3 theta) Fourier coefficient of rho is a prescribed c!=0,
with all other variable modes preserving that coefficient exactly. Put
delta(theta)=rho(theta)-rho(-theta). This is odd, and

    integral delta(theta) sin(3 theta) dtheta = 2 pi c.

Consequently max|delta|>=|c|. Because delta is odd, there is a direction
theta0 with delta(theta0)>=|c| (swap the two labels if necessary).
This alone gives distinctness. For a uniform Hausdorff gap, define the gauge
of the second closed material by m(r,theta)=r/rho(-theta), m(0)=0. Away from
zero its Euclidean gradient is bounded by

    L=sqrt(a^2+M1^2)/a^2.

Integrating along line segments, splitting at zero if needed, proves that m
is globally L-Lipschitz. For x=X(theta0),

    m(x)-1=delta(theta0)/rho(-theta0)>=|c|/b.

Every y in the second closed material satisfies m(y)<=1. Therefore

    d_H(cl D,cl SD) >= dist(x,cl SD)
                   >= |c| a^2/[b sqrt(a^2+M1^2)] >0.       (1)

Thus the prescribed odd coefficient, together with the UNIFORM geometric
bounds, supplies a quantitative non-diagonal margin for a sequence. A fixed
coefficient without uniform regularity is not used as a universal claim.

There is also an elementary global reach bound. For two parameters whose
shortest angular separation is t in [0,pi],

    |X(theta+t)-X(theta)|^2 >=4a^2 sin^2(t/2)
                           >=4a^2 t^2/pi^2.

Since X'(theta) is tangent and
norm(X'',infinity)<=K0=b+2M1+M2, Taylor's integral formula gives

    2|nu(theta) dot (X(theta+t)-X(theta))|<=K0 t^2.

If a point z has two distinct closest boundary points x,y, then z-x is
normal at x and equidistance implies
2(z-x) dot (y-x)=|y-x|^2. Combining the preceding inequalities shows

    dist(z,Gamma)>=4a^2/(pi^2 K0).

The boundary is compact, so a closest point always exists. Hence every
point at smaller distance has a unique closest point and

    reach(Gamma)>=4a^2/[pi^2(b+2M1+M2)].                  (2)

This is a uniform certificate for the complete curve, not a sampled
curvature test. The reflected curve has the same reach bound. C-infinity of
any fixed finite trigonometric state is immediate; a limiting infinite-mode
construction still needs its own C-infinity control.

All lengths here are in normalized coordinates. Under x=k^(-1)O y, the
Hausdorff and reach lower bounds divide by the original k; incident amplitude
and direction remain those of the original fixed problem after the explicit
coordinate transformation. Equations (1)--(2) do not bound the actual
far-field residual and do not turn C's discovery output into a near-root.
