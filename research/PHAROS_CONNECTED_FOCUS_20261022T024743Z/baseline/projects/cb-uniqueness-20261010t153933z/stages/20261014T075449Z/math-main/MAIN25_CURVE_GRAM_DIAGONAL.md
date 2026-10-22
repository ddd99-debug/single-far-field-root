# MAIN25 — the projected spatial curve family retains a logarithmic Gram diagonal

Main personal derivation, 2026-10-14. AUTHOR_UNVERIFIED. This is a
new check of the averaged spatial tests in developing N08, not a fact,
not a second assignment and not a restriction on the particular plane
correlation merely from positive rank. The physical pair, p, e_a, a,
Q_a and entire E are exactly those of accepted ddd197d425ff2446.
Assume an actual compact regular interior vortex arc as in MAIN24.
All statements below concern a smaller open subarc with arclength ds;
one may subsequently insert the smooth positive curve weight of N08.

## 1. Actual local density and the unprojected kernel

Let x_s=gamma(s), D(s)=d_y(Re U,Im U)(s,0), G=D^T D. In a smooth
orthonormal normal frame write y=r v(alpha). The ACTUAL weight is

    a(X(s,r v))=A(s,alpha)/r+O(1),
    A(s,alpha)=det G(s)/(v^T G(s)v)^(3/2)>0.             (25.1)

This is smooth in s,alpha with uniform remainders on the compact chart.
It follows directly from J=u_1 grad u_2-u_2 grad u_1 and the Taylor
expansion of the actual smooth U; no conditional-phase regularity is
needed for a itself. All geometric Jacobians are 1+O(r).

Write k_s(y)=conjugate(G_-(x_s,y)). This POINT kernel is NOT in H_a.
For s!=t, however, the integral

    H(s,t)=integral_Omega a(y) k_s(y) conjugate(k_t(y))dy             (25.2)

is absolutely convergent. The only two possible poles are separated,
and a times one Newton pole has finite local integral. The complete
outgoing Dirichlet correction is smooth on this interior chart. Terms
with at least one smooth kernel factor are uniformly bounded even as
t approaches s, since integral a(y)/|x_s-y|dy is uniformly finite.
Remote sources, every physical wall, and other zero strata are separated
from the smaller arc and contribute bounded terms using a in L1.

Set h=t-s. In the remaining Newton product use coordinates centered
at x_s: y=X(s+u,r v(alpha)). For R=(u²+r²)^(1/2)>K|h|, with fixed
sufficiently large K, the two pole distances are R(1+O(R)) and
R(1+O(R)+O(|h|/R)), respectively. The smooth density satisfies
A(s+u,alpha)=A(s,alpha)+O(|u|). The error in replacing the product
by R^-2 is bounded, after integration, by

    C integral_(K|h|)^delta [1+|h|/R²]dR=O(1).         (25.3)

The first term pays the actual curvature, normal frame, a-density and
Jacobian errors; the second pays the displaced second pole. The small
region R<=K|h| has a uniformly bounded contribution: scale (u,r) by
|h|. The resulting two-dimensional half-plane integral has two distinct
1/distance singularities, each locally integrable, and a fixed compact
domain. The smooth bilipschitz geometry preserves this bound. No
pointwise square at s=t is taken.

On the annulus, du dr=R dR dbeta with 0<beta<pi. Thus

    H(s,t)=C(s)log(1/|s-t|)+O(1),
    C(s)=(1/(16pi)) integral_0^(2pi) A(s,alpha)dalpha>0. (25.4)

The factor is pi/(16pi²), from the half-plane angle and both Newton
kernels 1/(4pi distance). This is a full local estimate, uniform for
s,t in a smaller subarc. It is compatible with H being Hermitian:
C(s)-C(t)=O(|s-t|), which changes the logarithm only by a bounded term.

## 2. The infinite phase projection does not remove this diagonal

One cannot apply Q_a directly to k_s as an H_a vector. Instead define
its phase average by an absolutely integrable conditional kernel.
The exact coordinates (s,z)=(s,Re U,Im U) near the arc have polar
phase theta=arg z. After angular disintegration, a times volume is
a smooth bounded coefficient times dr ds dtheta near r=0. The local
conditional numerator for k_s is therefore bounded uniformly in
s and theta by

    C integral_0^delta integral_(-delta)^delta
                      (u²+r²)^(-1/2)du dr<infinity.    (25.5)

Changes between exact phase coordinates and the normal frame are
uniformly elliptic. The complementary source is separated from x_s,
so its conditional numerator is bounded by C lambda(theta). Here
theta_*(a dx)=lambda(theta)dtheta and lambda>=kappa/||rho||infty>0,
as proved directly in MAIN24/N08 from div J and rho a. It follows that
the extended conditional average P_a k_s is uniformly bounded in
L-infinity(theta), hence in H_a. This argument integrates the ACTUAL
complete phase fibers, not just the local tube, and does not require
lambda to be bounded above.

Likewise integral a k_s conjugate(h_j) is finite and uniformly bounded
for each h_j=(I-P_a)e_j: both e_j and P_a e_j are bounded. With the
positive definite fixed matrix ((h_i,h_j)_a), the finite projection
onto span(h_j) has uniformly bounded coefficients. Consequently the
extended full projection onto T_a+E,

    Pi k_s=P_a k_s+Pi_((I-P_a)E) k_s,                  (25.6)

is a well-defined uniformly bounded H_a vector. The two pieces are
orthogonal. Formula (25.6) is only an extended integrable-kernel
notation; it does not assert k_s in H_a or invoke an unbounded
orthogonal projection on a point pole.

For an actual smooth compactly supported curve density h, k_h=
integral k_s h(s)ds DOES belong to H_a, by the Schur bound in N08.
The bounded kernel estimates above justify
Pi k_h=integral(Pi k_s)h(s)ds, first against bounded tests and then
by H_a density. Therefore the exact quadratic kernel of Q_a k_h is

    H_Q(s,t)=H(s,t)-(Pi k_s,Pi k_t)_a,
    ||Q_a k_h||_a²=integral integral H_Q(s,t)h(s)bar h(t)ds dt,       (25.7)

using the linear-first inner product throughout. In particular

    H_Q(s,t)=C(s)log(1/|s-t|)+O(1).                    (25.8)

Every resonance coefficient and the infinite phase space have been
retained; their correction is bounded. One need not pretend that the
phase space is finite-dimensional to obtain (25.8).

## 3. A direct positive localized family and its limited consumer

Fix a real smooth compactly supported h with integral h=1. For an
interior s0 put h_e(s)=e^-1 h((s-s0)/e). Equations (25.7)--(25.8)
give, by the change of variables s=s0+e u,t=s0+e v,

    ||Q_a k_(h_e)||_a²=C(s0)log(1/e)+O(1).             (25.9)

The integral of |log|u-v|| against the fixed smooth product is finite;
C(s)-C(s0)=O(e), and e log(1/e) is bounded. The bounded projection
correction remains O(1) because ||h_e||_L1 is fixed. The estimate does
not claim bounded L2 norms for h_e, nor bounded line-response energy.
Thus there are actual spatial averaged representers of strictly
positive norm outside T_a+E, with explicitly computed growth. These
are auxiliary mathematical tests, not altered incidences or obstacles.

For the UNCHANGED canonical source, the response value satisfies

    (p,Q_a k_(h_e))_a=integral v_a(gamma(s))bar h_e(s)ds
                         ->v_a(gamma(s0)).             (25.10)

The right side is bounded (indeed N08 gives smoothness in s), while
the dual norm grows like sqrt(log(1/e)). After norm normalization the
specific physical correlation tends to ZERO. This is a computed
distinction between abundant independent spatial tests and a useful
lower bound on the prescribed source correlation. No inference that
the curve obstruction d_C is nonzero follows from (25.9).

The complete two-wall consumer remains, with zeta_e=Q_a k_(h_e) and
Y_e=Phi_k*(a bar zeta_e),

    (p,zeta_e)_a=integral_Gamma- q Y_e=integral_Gamma+ r Y_e.         (25.11)

Their difference is (U,zeta_e)_a=0. The incoming/outgoing replacement
adds the full radiation cross pairing; neither that pairing nor the
outer trace is discarded. There is no new physical sign or source
vanishing in (25.11). This local norm blowup therefore rules out only
the proposed implementation 'concentrate a spatial representer and
use its positive norm as the fixed-p lower bound'. It does not refute
a global spatial comparison with different information.

## 4. Independence of the whole smooth line family, without a physical lower bound

For every smooth compactly supported h, the actual incoming line
kernel has the transverse expansion

    k_h(X(s,r v))=h(s)/(2pi) log(1/r)+O(1).             (25.12)

Indeed the complete Dirichlet correction is smooth on the compact
tube. Replace the local Newton distance by sqrt(t²+r²); its curvature
error has a bounded integral, as follows by splitting |t|<=Cr and
|t|>Cr and using the quadratic Taylor error. Replacing h(s+t) by
h(s) costs a bounded integral of |t|/sqrt(t²+r²). The remaining
integral of (4pi sqrt(t²+r²))^-1 is (2pi)^-1 log(1/r)+O(1),
uniform on each compact subarc. The outgoing/incoming smooth kernel
difference does not affect this real singular coefficient.

Formula (25.6) and the L1 bound on h make Pi k_h bounded. Therefore
Q_a k_h has the SAME logarithmic coefficient h(s)/(2pi). If Q_a k_h
were zero in H_a, positivity of A in (25.1) would make it zero almost
everywhere on a punctured tube. A nonzero continuous h has a subarc
where |h| is bounded below, contradicting (25.12) and the bounded
projection correction. Hence h -> Q_a k_h is injective on smooth
compactly supported curve densities. The family has infinite rank,
also after restricting h to the finite-codimensional condition
h perpendicular to Tr_C E. All its vectors remain correlated with
the single fixed p exactly as in (25.10)--(25.11). Injectivity supplies
no lower bound or forced nonzero value for THAT correlation.

No pseudodifferential ellipticity, general H1 curve trace, canonical
nonzero-correlation theorem or full N/X/CB/SC conclusion is claimed.
The argument is a personal whole source-method test awaiting checking.
