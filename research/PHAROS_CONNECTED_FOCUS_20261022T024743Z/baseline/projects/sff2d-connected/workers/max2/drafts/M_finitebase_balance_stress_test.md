# Finite-base boundedness and balanced losses do not pay an endpoint moment

Author stress test, 2026-10-21. **Unverified; no fact submission.** This
tests only an analytic weakening. It supplies no density q, no selected
source determinant component, and no closed physical outer oval. The last
section proves that it violates the existing complete-source growth bound,
so it is explicitly NOT a counterexample to the actual source system.

## Construction on the unchanged parameter disk

Fix c>0 and a real angle alpha. Let Delta be the unit disk, take its
identity map as the based cover with basepoint zero, and put

    h(zeta)=(1+zeta)/(1-zeta).

At xi=e^(i theta) other than 1, write h_b(xi)=iy with
y=cot(theta/2). Under normalized angular measure m=dtheta/(2pi), y has
density dy/[pi(1+y^2)]. Define nonnegative integrable functions on the
same circle by

    f_+(xi)=c log(1+y^2) 1_(y>0),
    f_-(xi)=c log(1+y^2) 1_(y<0),

and their holomorphic Herglotz transforms

    G_+(zeta)=integral_T (xi+zeta)/(xi-zeta) f_+(xi) dm(xi),
    G_-(zeta)=integral_T (xi+zeta)/(xi-zeta) f_-(xi) dm(xi).

Put

    L_z=h+G_+,    L_w=h+G_-,
    Z=e^(i alpha) exp(L_z),
    W=e^(-i alpha) exp(L_w),
    R=L_z+L_w.

The marked source boundary is the unit circle, with marked exterior
G={|z|>1} and a0=0. Since Re h>0 and Re G_+,Re G_- >=0, both coordinates
lie in G. For any rho in (0,1), the positive-real-part coordinate logs
are L_z-log rho+i alpha and L_w-log rho-i alpha.

The densities are exchanged by xi -> bar xi. Their sum is
2c log|1+h_b|. The identity

    1+h(zeta)=2/(1-zeta)

and the Fourier series for -Log(1-zeta) show that its real logarithm is
the Poisson integral of log|1+h_b|, with no singular boundary part.
Both Herglotz transforms have imaginary part zero at the origin. Hence

    G_++G_-=2c Log(1+h),
    G_-(zeta)=overline(G_+(bar zeta)),
    R=2h+2c Log(1+h).                                         (1)

The branches in (1) exist since Re(1+h)>1. Symmetry at the origin gives
G_+(0)=G_-(0)=c log2. Thus

    Z(0)=e^(i alpha)e 2^c,
    W(0)=overline(Z(0)),
    R(0)=log|Z(0)|^2,
    exp R=ZW.                                                 (2)

The full reflection identity W(zeta)=overline(Z(bar zeta)) holds. In
particular this test retains the conjugate physical basepoint and the
reflection symmetry, not just a formal exponential product.

The two positive coordinate-log Herglotz measures are

    sigma_z=delta_1+(f_+-log rho)m,
    sigma_w=delta_1+(f_--log rho)m.

Their singular parts are exactly the SAME nonzero unit atom at 1. Their
total masses also agree, as required by the conjugate basepoint.

## Finite-base canonical logarithm control

If |Z(zeta)|,|W(zeta)| <= B with B>=1, then, writing h=x+iy,

    Re R=2x+2c log|1+h| <= 2log B.

Since x>0 and |1+h|>1, this implies |1+h|<=B^(1/c). Consequently

    |R(zeta)| <= 2(1+B^(1/c))+2log B+c pi.                      (3)

Thus R is uniformly bounded above every finite double-coordinate base.
This is the exact qualitative finite-base property whose reviewed R008
version must be retained in the actual problem. It does not remove the
common singular atom in this analytic model.

## Original endpoints and the sharp moment threshold

The two boundary densities are C^1 on every closed arc away from 1.
Their Cauchy transforms therefore have finite angular limits there: in a
local Cauchy integral subtract the density at the given point; its
Lipschitz difference cancels the singular denominator, while the remote
part is holomorphic near the point. At xi=-1 the one-sided quadratic
vanishing of log(1+y^2) gives the same local Lipschitz property. Thus all
of Z,W,R have finite angular limits away from 1.

At those limits,

    y>0: |Z_b|=(1+y^2)^c, |W_b|=1,
    y<0: |Z_b|=1, |W_b|=(1+y^2)^c.

Apart from xi=-1, every endpoint is on exactly one marked source face.
Let mu be the pushforward of the ORIGINAL angular m by the complete
triple (Z_b,W_b,R_b). No restricted or reweighted angular measure is
introduced. For T>1,

    mu{|W_b|>T}
       =(1/pi) integral_(sqrt(T^(1/c)-1))^infinity dy/(1+y^2)
       ~ (1/pi) T^(-1/(2c)).                                 (4)

The same formula holds for Z. On either Mixed face the opposite-coordinate
half-moment is finite exactly when c<1, because its tail integral is
comparable to

    integral_1^infinity y^(c-2) dy.

For c=1 the divergence is logarithmic. This one family therefore retains
finite endpoints, positive mass on both Mixed faces, original basepoint,
reflection symmetry, equal singular losses, and finite-base R control,
but can fail the desired half-moment.

## The complete source growth excludes this model

This exclusion is useful: the preceding properties alone cannot be used
to discard the still-unpaid source information.

View G_- as a holomorphic function of h on Re h>0. For h=1+iy and y>1,
the half-plane Poisson formula for its supported boundary density gives

    Re G_-(1+iy)
       =(c/pi) integral_0^infinity log(1+t^2)/[1+(y+t)^2] dt
       =O_c(log y/y).                                        (5)

To bound the integral, split at t=y. On [0,y] use log(1+t^2)<=C log y
and denominator at least y^2; on [y,infinity) use the integrable majorant
C log t/t^2. Differentiating the convergent, subtracted Cauchy
representation gives the same bound for

    |(d/dy)G_-(1+iy)|=O_c(log y/y).                            (6)

Indeed the derivative kernel has absolute value [1+(y+t)^2]^(-1),
and its subtracting constant disappears. These formulas need no boundary
principal value since the source support is on the negative y-axis.

It follows that |W|=exp(1+Re G_-) stays bounded on this path, while (1)
gives

    |Z|=exp(1-Re G_-) |2+iy|^(2c) ~ e y^(2c).

For the rotated coordinate exp(-i alpha)Z=exp L_z, its phase is

    phi(y)=y+2c arg(2+iy)-Im G_-(1+iy).

By (6), phi'(y)=1+O_c(log y/y). It is strictly increasing and unbounded
for large y. There is therefore a sequence y_j -> infinity on which
sin phi(y_j)=1. With the ORIGINAL plane exponents
lambda=(ik/2)e^(-i alpha), eta=(ik/2)e^(i alpha), this gives

    |Re(lambda Z+eta W)| >= c_1 y_j^(2c),                     (7)

for a positive constant c_1 and all sufficiently large j. On the same
sequence |R|=O_c(y_j+log y_j), by (1). The complete source growth
weakening recorded in the accepted source estimate has the form

    |Re(lambda Z+eta W)|
      <= C sqrt((|Z|+A0)(|W|+A0))
          +C log(2+(|Z|+A0)(|W|+A0))+C log(2+|R|)+C.

For any fixed constants its right side is O(y_j^c+log y_j), contradicting
(7). Thus this construction fails EVEN the existing whole-product source
growth inequality, before one tests the exact source equations.

This is a countertest to finite-base/balanced-loss/endpoint reasoning
alone. It is not a replacement original surface and is not evidence that
the actual source equations permit a divergent endpoint moment. The
actual paired-radiation calculation is in the separate full-source draft.
