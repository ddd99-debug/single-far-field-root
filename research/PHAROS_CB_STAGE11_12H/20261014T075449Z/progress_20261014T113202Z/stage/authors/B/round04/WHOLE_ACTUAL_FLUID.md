# Actual-fluid continuation, current and complete endpoint source comparison

Author stage11r2b, controlled round04, stage 20261014T075449Z.
AUTHOR_UNVERIFIED / NEW_IDENTITY / NECESSARY_CONSTRAINT / METHOD_LIMIT.
No native submission. No scoped pair exclusion or general uniqueness claim.
The carrying proof is ACTUAL_FLUID_PROOF.md, version v02.

Fix k>0 and d in S2 before choosing two nonempty bounded open obstacles
D1,D2 in R3. Each material is path connected, each complete boundary
Gamma_i is compact, connected, embedded, one-sided and C-infinity, and
each own exterior G_i=R3 minus closure(D_i) is connected. Keep only the
coefficient-one incident p(x)=exp(ik d.x). Let U_i=p+s_i be the actual
sound-soft fields, smooth from their own fluids to the complete walls,
with (Delta+k^2)U_i=0 in G_i, U_i=0 on Gamma_i, and outgoing s_i.
Their FF4 far fields satisfy

    s_i(R omega)=exp(ikR)F_i(omega)/(4pi R)+O(R^-2).

Assume F1=F2. Let E be the unbounded component of G1 intersect G2.
Suppose a smooth closed exposed intersection curve gamma is contained
in Gamma1 intersect Gamma2 intersect boundary E, with orthogonal
material-to-own-fluid normals nu1,nu2. Orient arclength t by
T=nu1 cross nu2 and put e1=nu2,e2=nu1. Define real smooth x,y,tau by

 T'=x e1+y e2, e1'=-xT+tau e2, e2'=-yT-tau e1.

In the actual tube Phi(t,X,Y)=gamma(t)+X e1(t)+Y e2(t), let the two
original walls be (X,Y)=(r,f1(t,r)) and (-f2(t,r),r), with f_i and
their first r derivatives zero at r=0. All wall coefficients are the
actual ones, with Taylor factorials included. Set

 a=[r^2]f1, e=[r^2]f2, delta=[r^3]f1+[r^3]f2,
 h=1-xX-yY>0, W=sqrt(h)U,
 H_j=Im[(X+iY)^j], C_j=Re[(X+iY)^j].

The common W here is defined only in the lawful local three-sector
union. It is obtained from U1 in its own fluid and U2 in its own fluid,
using equality on the connected exposed common quadrant. The missing
fourth sector remains common material. No global hidden-fluid equality
is assumed. Put q_i=partial_nu_i U_i on each complete original wall.

The following is one complete current/source comparison proposition.

1. The physical domain and Cauchy traces are precisely (1.1)--(1.3) in
the proof. In the normal plane write X=r cos(theta), Y=r sin(theta),
with radial r>=0. The full current density in tube coordinates is

 Kt=h^-2 Im(conj(W)(partial_t-tau partial_theta)W),
 Kr=Im(conj(W)W_r),
 Ktheta=r^-1 Im(conj(W)W_theta)-tau r Kt.

Its divergence is zero. For any one of the three actual sectors let
S_t(R) be its cross-section inside X^2+Y^2<R^2, and set
F_S=integral_(S_t(R))Kt dX dY and
G_S=R integral_(outer circular arc)Kr dtheta. These exact cap and radial
fluxes on EACH actual sector satisfy partial_t F_S+G_S=0. For any smooth
real weight b, a weighted version has the complete volume term
(partial_t b)Kt+grad_perp b.Kperp, where Kperp=Kr e_r+Ktheta e_theta in
the normal coordinate plane. All real
nodal sheets and critical sets are included by the smooth, unsplit current.

There is also a uniform whole-field doubling estimate on this union,
despite its reentrant edge. For p on a sufficiently small compact edge
subarc, a unit real phase vector v, and the harmonic lift
V_v(x,zeta)=exp(k zeta)[v_R Re U(x)+v_I Im U(x)], set

 G_(p,v)(r)=integral_((O times R) intersect B_r(p,0))
                   V_v^2(r^2-|X-(p,0)|^2)dX,

where the balls stay inside the local product chart. There exist r0,D_*>0,
independent of p and v, such that for 0<r<=r0 and 0<lambda<=1,

 G_(p,v)(r/2)>=exp(-D_*)G_(p,v)(r),
 G_(p,v)(lambda r)>=exp(-D_*)lambda^(D_*/log 2)G_(p,v)(r).

Proof (1.5)--(1.9) specifies D_* using the two fixed wall curvature bounds
and the maximum of the actual whole-field doubling ratios on
r0/2<=r<=r0. A center shifted into the common fluid makes both wall terms
nonnegative. No division by tau or a field amplitude occurs. This controls
the whole field uniformly across accumulating twist zeros; it does not
by itself observe the selected lower conormal state.

2. On any component J of {tau!=0}, suppose multiplication by a constant
complex number of modulus one gives W two first origins m<l, both positive
even, with real and imaginary
leading sections A(t)H_m and B(t)H_l, respectively, where A,B are real
and nonzero. Put S=m+l, d0=l-m, Dml=AB, sigma=(-1)^(S/2). Then

 (tau Dml)'=-(S+2)delta Dml,
 c_ml=2ml(1-sigma)/[S d0(S+2)],
 F_++=c_ml tau Dml R^(S+2)+O(R^(S+3)),
 G_++=c_ml(S+2)delta Dml R^(S+2)+O(R^(S+3)).

Here ++ denotes the exposed common quadrant and R is transverse tube
radius. On the neighboring quadrants these coefficients are multiplied
by sigma. The leading coefficients cancel on each complete local own-fluid
half-disk. The formulas hold for every pair m<l; they are not an instance
table. Remainders are uniform with fixed t derivatives on compact subsets
of J only. No endpoint-uniform constant is claimed from this expansion.

There are at least (l-gcd(m,l))/2 actual unshared real nodal sheets in
the common quadrant, with leading angles theta_j=j pi/l satisfying
sin(m j pi/l)!=0. On such a sheet the increasing-theta current flux is

 l Dml (-1)^j sin(m j pi/l) r^(S-1)+O(r^S).

Thus these two real phases provably do not have identical zero sets.
Other nodal sheets and all critical points are retained in the exact
current, without claiming a complete classification near twist zeros.

For m=2,l=4, define the actual conormal coefficients
a_(i,j)=partial_r^j q_i(t,0)/j! and
Delta_i=Im(conj(a_(i,1))a_(i,3)). Then

 Delta2=-Delta1, (tau Delta_i)'=-8delta Delta_i,
 F_++=tau Delta1 R^8/24+O(R^9),
 G_++=delta Delta1 R^8/3+O(R^9).

The extra real nodal sheet has integrated leading flux
-Delta1 R^6/12 per unit edge length. Full sector-current transport thus
retains that flux and reproduces the determinant equation; it does not
give an additional independent upper bound on Delta_i.

3. Now assume tau=0 on an arc (-eta,0), with nonzero-twist points
arbitrarily close on its positive side. Let n be the least complex
normal section nonzero on that zero arc; n is positive even. Suppose its section is
W_n=A(t)H_n, all lower sections vanish there, and

    w0=Im(conj(A(0))A'(0))!=0.

This is the surviving rank-two leading-phase branch at a regular-C
endpoint: the accepted zero-arc theorem 13151e527ea18cb0 supplies w0!=0
from two independent leading phases when C=-2ae-[r^3]f1-ax+ey+xy/2 is
nonzero through the endpoint. Lower sections on the positive side are
only flat at 0, not assumed zero. Accumulating components are allowed.

Let U_i^0 be the zero extension into its OWN material and let
w=U_1^0-U_2^0, retaining its actual values in hidden common fluid. Then
w is compactly supported and Lw=q1 dS|Gamma1-q2 dS|Gamma2, L=Delta+k^2.
Choose a fixed smooth nonnegative radial chi equal to one on [0,1]
and zero on [2,infinity), and chi_R(x)=chi(|x-gamma(0)|/R). In fixed
Cartesian coordinates (xi1,xi2,z) along (e1(0),e2(0),T(0)), define the
two ENTIRE Helmholtz tests

 phi0=cos(kz) Re[(xi1+i xi2)^(n-1)],
 phi1=sin(kz)/k Re[(xi1+i xi2)^(n-1)],
 Q_b(R)=integral_Gamma1 chi_R q1 phi_b
                      -integral_Gamma2 chi_R q2 phi_b,
 f_R=2 grad chi_R.grad w+(Delta chi_R)w.

These are mathematical tests, not additional illuminations. Exactly
Q_b=-integral f_R phi_b. Define the positive constants

 I_n=integral_R2 chi(sqrt(t^2+r^2)) r^(2n-2) dt dr,
 J_n=integral_R2 chi(sqrt(t^2+r^2)) t^2 r^(2n-2) dt dr.

Then, for the SAME original complete sources,

 Q0=n I_n A(0) R^(2n)+O(R^(2n+1)),
 Q1=n J_n A'(0) R^(2n+2)+O(R^(2n+3)),
 Im(conj(Q0)Q1)=n^2 I_n J_n w0 R^(4n+2)+O(R^(4n+3)).

All geometric terms contributing at these orders are accounted for in
the proof. In particular the second equality retains and cancels the
entire A(0) contribution by parity, using tau(0)=0; it is not an assumed
flat-wall replacement. The normalized two moments tend to an invertible
multiple of the actual endpoint matrix with columns
(Re A(0),Re A'(0)) and (Im A(0),Im A'(0)).

For the real linear map v in R2 -> f_R[v] in physical-annulus L2,
formed from the two actual constant real phase projections, there are
fixed positive c,C such that its singular values satisfy

 c R^(n-1/2)<=s_max<=C R^(n-1/2),
 c R^(n+1/2)<=s_min<=C R^(n+1/2).

Constants may depend on this fixed field and geometry, k and chi, but
not on R. Hence the full annular source response carries both endpoint
data with a polynomial inverse cost. Every fixed finite-derivative norm
of every lower conormal coefficient on |t|<=2R is nevertheless flat in R.
The complete forcing f_R cannot be treated as a flat lower-source error.

4. Scope. The conclusion is an exact physical current/source interface
and a failure analysis of the tested transfers. It does NOT bound the
transfer from the finite lower-source matrix to the endpoint state,
exclude the n>=6 endpoint branch, or prove general N/X/CB/SC. It neither
constructs a physical counterpair nor continues a Helmholtz field through
material, prescribes a source, changes geometry, deletes a nodal flux,
assumes an analytic wall, or removes a resonant mode. The previously
unverified endpoint rank necessity is not made into a predecessor here.

# Complete actual-fluid continuation, current and endpoint source comparison — proof v02

Author stage11r2b, controlled round04. AUTHOR_UNVERIFIED.
No fact_submit is authorized. This is new working mathematics, not a fact.
The original round02 endpoint result is not used as an accepted predecessor.

## 1. Original setting and scope

Keep the original fixed k>0, unit d, coefficient-one p=exp(ik d.x), and
the two bounded CB obstacles and actual sound-soft fields of accepted
e134fee5ad2d6fa8 and 2c98210dc59fde04. All complete walls, connected own
exteriors, outgoing fields and equal complete FF4 far fields are retained.
Equality U1=U2 is used only on E. Near an exposed orthogonal curve use
the original tube Phi(t,X,Y), e1=nu2,e2=nu1,T=nu1 cross nu2,

    T'=x e1+y e2, e1'=-xT+tau e2, e2'=-yT-tau e1,
    Gamma1: (X,Y)=(r,f1(t,r)), Gamma2: (-f2(t,r),r),
    f1=a r^2+O(r^3), f2=e r^2+O(r^3),
    delta=[r^3]f1+[r^3]f2, h=1-xX-yY, W=sqrt(h) U.

### 1.1 The complete physical gluing map and paid Cauchy traces

Put y1=Y-f1(t,X), y2=X+f2(t,Y). After shrinking the original tube,
(t,y1,y2) is a smooth coordinate chart; write its inverse into physical
space as Psi. The local own fluids are y1>0 and y2>0. Their intersection
is the connected positive quadrant. Exposure makes it meet E, so it lies
in E. Therefore the actual fields glue to a single field on

    O=Psi({y1>0 or y2>0}),
    U=U1 on y1>0, U=U2 on y2>0.                     (1.1)

This uses no equality on any hidden component of the global intersection.
It is only a local union. The sector y1<0,y2<0 is material for both
obstacles. It is NOT assigned a physical field solving Helmholtz.

The positive half of wall 1, y1=0,y2>0, is an interior zero sheet of U2.
Its entire Cauchy trace equals U1's actual boundary limit, because the
fields agree on its adjacent positive quadrant. The corresponding positive
half of wall 2 is an interior zero sheet of U1 with its actual Cauchy trace.
On the negative half of each wall only its own-fluid one-sided trace is
supplied. These two half walls bound O. The full edge jets agree by
accepted e134fee5ad2d6fa8. The field is smooth in O and to each face; it
is analytic at each interior physical point, by the interior argument in
accepted 2c98210dc59fde04. This does not say that a smooth wall or its
edge trace is analytic.

If V=U composed with Psi, J=abs(det D Psi) and
M=J(D Psi)^(-1)(D Psi)^(-T), the COMPLETE flattened equation is

    div(M grad V)+k^2 J V=0.                         (1.2)

M is smooth real symmetric uniformly elliptic, and J is smooth positive.
These coefficients and the reentrant three-quadrant domain are not
replaced by analytic wall coordinates or a full ball.

As a distribution only, extend U by zero across the common material,
calling this U0. For tests compactly supported in the chart, Green's
formula gives

    (Delta+k^2)U0=q1 dS|Sigma1_minus+q2 dS|Sigma2_minus, (1.3)

where Sigma1_minus is y1=0,y2<0, and Sigma2_minus is y2=0,y1<0.
The signs are plus because the fluid outward normals are -nu_i. There
is no source on the positive half walls: there the Cauchy traces match
inside the other actual fluid. There is no edge line source: zero trace
gives a locally H1 extension, and the flux of its bounded gradient through
an excised edge tube tends to zero with the tube area. Thus an interior
estimate on U0 owes BOTH displayed surface sources. All subsequent
identities are in actual fluid or for explicitly sourced zero extensions.

### 1.2 A uniform whole-field doubling estimate on the actual three-sector union

The fact that O has a reentrant edge prevents a direct application of a
C1-domain theorem to O. It does NOT prevent a frequency argument. Here
is a direct two-face adaptation of the weighted argument proved in
accepted 2c98210dc59fde04, proof Section 2. It gives a genuine quantitative
bound in the lawful union, with no surface forcing or analytic filling.

Let p range over a fixed small compact subarc of the edge. For a unit real
coefficient vector v=(v_R,v_I), put u_v=v_R Re U+v_I Im U on O, and form
the auxiliary harmonic lift

    V_v(x,zeta)=exp(k zeta)u_v(x)

in Omega=O times a small zeta interval in R4. Balls below stay inside the
chosen chart, so no artificial chart boundary enters. The lift is a
mathematical device, not a new physical field or illumination. Define

 G_(p,v)(r)=integral_(Omega intersect B_r(p,0))
                     V_v^2 (r^2-|X-(p,0)|^2) dX.     (1.4)

All these quantities are strictly positive. A zero integral would make
the corresponding actual phase zero on an interior open set and hence
on its connected own exterior, contradicting accepted 2c98210dc59fde04.

There are fixed M and r0>0 such that on either negative boundary face,
for |X-(p,0)|<=r0,

 |(X-(p,0)).nu_i(X)|<=M|X-(p,0)|^2,
 (nu1(p)+nu2(p)).nu_i(X)>=1/2.                       (1.5)

The normals in (1.5) have zero zeta component. The first bound follows
from the C2 graph Taylor formula at p; the second follows from the
orthogonality at p and continuity of the normals. Compactness of the
edge subarc makes M and r0 uniform. Choose A_geo>2M+2. At scale r set

 y=(p,0)+A_geo r^2(nu1(p)+nu2(p),0),
 d_r=|y-(p,0)|=ell_geo r^2, ell_geo=sqrt(2)A_geo.

The point y lies in both actual fluids for r small: either signed wall
defining function, with gradient nu_i at p, has value
A_geo r^2+O(A_geo^2 r^4) there. The outward normal
of Omega on face i is -nu_i; hence for every boundary point in B_r(p,0),

    (X-y).n_Omega >= (A_geo/2-M)r^2 >=0.            (1.6)

For this fixed center y and a radius s<=r-d_r, use the weights
w_s=s^2-|X-y|^2 and the integrals over Omega intersect B_s(y):

 H_y(s)=integral V_v^2 w_s,
 I_y(s)=integral |grad V_v|^2 w_s^2,
 J_y(s)=integral ((X-y).grad V_v)^2 w_s.

In dimension b=4, integration by parts gives exactly

 I_y=4 integral V_v ((X-y).grad V_v)w_s,
 s H_y'=(b+2)H_y+I_y/2,
 s I_y'=(b+2)I_y+8J_y+B_y,
 B_y=integral_(boundary Omega intersect B_s(y))
               ((X-y).n_Omega)|grad V_v|^2 w_s^2 >=0. (1.7)

For completeness, writing Z=X-y, the first formula follows by integrating
div(V_v w_s^2 grad V_v). Integrating div(V_v^2 w_s Z) gives
`2 integral |Z|^2 V_v^2=bH_y+I_y/2`; differentiating the weight in H_y
then gives the middle formula. For the last one use the exact identity

 div[(|grad V_v|^2 Z-2(Z.grad V_v)grad V_v)w_s^2]
  =(b-2)|grad V_v|^2 w_s^2
       -4|Z|^2|grad V_v|^2 w_s+8(Z.grad V_v)^2 w_s.

Its boundary integral is -B_y. Combining the resulting expression for
`4 integral |Z|^2|grad V_v|^2 w_s` with
`s I_y'=4s^2 integral |grad V_v|^2 w_s` gives the last line of (1.7).
The boundary integral includes BOTH negative faces. On each face the
Dirichlet trace is zero, so the gradient is normal. The edge itself gives
no additional term: excise a thin tube, use boundedness of V_v and its
first derivatives, and let its radius decrease to zero. The spherical
weight kills the other boundary terms. Thus the same identities hold on
this Lipschitz three-sector domain, not merely on a one-face graph.

Cauchy--Schwarz gives I_y^2<=16H_y J_y, so N_y=I_y/H_y is nondecreasing:

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0.

It follows from the middle identity in (1.7) that log H_y is convex in
log s. Compare the centers using the pointwise weighted-ball inequality
(s^2-|X-y|^2)_+<=((s+d_r)^2-|X-(p,0)|^2)_+, and its reverse-center
version. At s1=r/4-d_r, s2=r/2+d_r, s3=r-d_r this yields
`H_y(s1)<=G(r/4)`, `G(r/2)<=H_y(s2)`, `H_y(s3)<=G(r)`.
For alpha=log(s3/s2)/log(s3/s1), logarithmic convexity gives
`log G(r/2)<=alpha log G(r/4)+(1-alpha)log G(r)`, or equivalently

 F_(p,v)(r/2)<=Lambda(ell_geo r)F_(p,v)(r),
 F_(p,v)(r)=log[G_(p,v)(r)/G_(p,v)(r/2)],
 Lambda(e)=log[(1/2+e)/(1/4-e)]/
                              log[(1-e)/(1/2+e)].    (1.8)

Take r0 so ell_geo r0<=1/32. Let K_Lambda be the maximum of
(Lambda(e)-1)/e on [0,1/32], with its derivative value at zero; this is
finite. Let

 F_*=max_(p, |v|=1, r0/2<=s<=r0) F_(p,v)(s),
 D_*=F_* exp(2K_Lambda ell_geo r0).                  (1.9)

F_* is finite: the integrals vary continuously in the center, phase and
radius, and the positive denominator has a positive minimum on that
compact set. Iterating (1.8) on dyadic scales uses sum_j 2^-j s<=2r0
and yields the full uniform bound

 G_(p,v)(r/2)>=exp(-D_*)G_(p,v)(r), 0<r<=r0,
 G_(p,v)(lambda r)>=exp(-D_*)lambda^(D_*/log 2)G_(p,v)(r),
                                      0<lambda<=1. (1.10)

The constants are specified by the two fixed wall curvature/normal bounds,
k through the actual harmonic lifts, and the explicit fixed-scale
whole-field ratios (1.9). They do not divide by tau, a conormal amplitude,
or a lower-state determinant, and remain uniform across all nearby twist
zeros and accumulating components. This is an actual physical-domain
doubling estimate, not an assumed one.

Its observation is nevertheless the WHOLE V_v in four-dimensional balls.
It gives no lower estimate for a prescribed subset of the normal jet.
Sections 5--7 compute the full-source information that persists in those
balls while every lower conormal coefficient is flat. That is the first
unpaid comparison for using (1.10) to control the requested lower-state
transfer; the doubling theorem itself is not the missing step.

## 2. Exact full current in the actual tube

Let j=Im(conj(U) grad U), D=partial_t-tau partial_theta in polar normal
coordinates X=r cos(theta),Y=r sin(theta). The complete coordinate flux
density, including the volume Jacobian h, is

    Kt=h^-2 Im(conj(W) D W),
    KX=Im(conj(W) W_X)+tau Y Kt,
    KY=Im(conj(W) W_Y)-tau X Kt,
    Kr=Im(conj(W) W_r),
    Ktheta=r^-1 Im(conj(W) W_theta)-tau r Kt.         (2.1)

Indeed grad U=e1 U_X+e2 U_Y+T h^-1 D U and
T=h^-1(partial_t+tau Y partial_X-tau X partial_Y) in coordinate vectors.
The positive real gauge deletes only real derivative products. Thus

    partial_t Kt + partial_X KX + partial_Y KY=0.      (2.2)

Every component is zero on each original wall, since W=0 there. For any
one of the three actual fluid sectors S_t(R) cut by X^2+Y^2<R^2, define

    F_S(t,R)=integral_(S_t(R)) Kt dX dY,
    G_S(t,R)=R integral_(outer circular arc of S_t(R)) Kr dtheta.

Moving-wall terms in differentiating F vanish because Kt=0 on the wall;
the wall flux in (2.2) vanishes for the same reason. Therefore exactly

    partial_t F_S(t,R)+G_S(t,R)=0.                    (2.3)

This holds separately in every actual sector and in their union. For any
smooth weight b(t,X,Y), the entire weighted form is

 partial_t integral_S b Kt + integral_(circular arc) b Kperp.n
    = integral_S [(partial_t b)Kt+grad_perp b.Kperp].   (2.4)

The right side is present even when b is chosen to detect a particular
angular minor. No real nodal sheet was made into an impermeable boundary.

## 3. A general pair of actual origins and the n=6 determinant

On a component J of {tau!=0}, suppose a constant unit complex rotation has
first origins m<l, both positive even, with real nonzero leading sections
u_m=A H_m, v_l=B H_l, H_j=Im[(X+iY)^j]. Here W=u+i v in that phase choice.
The accepted leading transport gives T_m A=T_l B=0, where

    T_j=tau partial_t+tau'/2+(j+1)delta.

Set S=m+l, d0=l-m, Dml=A B and sigma=(-1)^(S/2). Then

    (tau Dml)'=-(S+2)delta Dml.                       (3.1)

The first transverse current, with all lower particular sections accounted
for by their common real phase, is exactly

 Kr=Dml r^(S-1) d0/2 [cos(d0 theta)-cos(S theta)]+O(r^S),
 Ktheta=Dml r^(S-1)/2 [d0 sin(S theta)-S sin(d0 theta)]+O(r^S).
                                                               (3.2)

Its transverse divergence is zero. A stream function for the displayed
term is

    Psi=Dml r^S/2 [sin(d0 theta)-d0/S sin(S theta)].   (3.3)

Thus its net radial flux across EVERY full original quadrant is zero.
The entire longitudinal term of degree S is

 Kt=r^S{(A B'-B A') sin(m theta)sin(l theta)
        -tau Dml[l sin(m theta)cos(l theta)
                              -m sin(l theta)cos(m theta)]}+O(r^(S+1)).
                                                               (3.4)

On the common quadrant approaching 0<theta<pi/2, orthogonality removes
the first summand from the angular integral. Direct integration gives

 c_ml=2ml(1-sigma)/[S d0(S+2)],
 F_++(t,R)=c_ml tau Dml R^(S+2)+O(R^(S+3)),
 G_++(t,R)=c_ml(S+2)delta Dml R^(S+2)+O(R^(S+3)).      (3.5)

The last line follows from the EXACT full law (2.3), its differentiable
remainder, and (3.1); it does not truncate the radial forcing. Actual
wall-angle shifts do not alter the displayed coefficient because the
integrand in (3.4) vanishes on the leading rays. The remainders and fixed
t derivatives are uniform on compact subintervals of J. No uniformity
as tau tends to zero is asserted. If sigma=1 the displayed coefficient
is zero; later currents are not declared zero. On the quadrant starting
at theta=q pi/2, the displayed coefficient is multiplied by sigma^q.

For the conditional specialization m=2,l=4 (the first lower pair relevant
to the n=6 endpoint branch),
Writing Delta1=Im(conj(a_(1,1))a_(1,3)) for the actual first-wall source,
the full triangular source conversion gives D24=Delta1/8 and Delta2=-Delta1.
Equivalently this follows directly from q1=2z2 r+4z4 r^3 plus real lower
terms after the leading phase has been fixed. Therefore

    F_++=tau Delta1 R^8/24+O(R^9),
    G_++=delta Delta1 R^8/3+O(R^9),
    (tau Delta1)'=-8delta Delta1.                    (3.6)

For the full three-sector union the two displayed flux coefficients have
the opposite sign. This full-current projection reproduces exactly the
already required determinant transport. It supplies no separate upper
bound for Delta1 or its transfer to the higher endpoint state.

The extra real nodal sheet is visible, not discarded. For m=2,l=4,
Psi=(2/3)D24 H2^3. The real phase v has an interior nodal sheet
theta=pi/4+O(r), while u is nonzero there for r>0 small. Its current flux
in the increasing-theta direction is

    j.n=-4D24 r^5+O(r^6).

Integrated radially to R per unit edge length, the leading flux is
-Delta1 R^6/12. Cutting into real nodal cells retains this term; summing
the cells cancels the two oppositely oriented copies. In general at a
regular real nodal sheet of u, j.n=-v partial_n u, which need not vanish.
At critical points j remains a smooth vector field. The unsplit identity
(2.2) includes them without division or a missing distributional source.

This nodal mismatch holds for the entire family, not only m=2,l=4. For
every integer j with 1<=j<l/2 and sin(m j pi/l)!=0, the implicit-function
theorem applied after division by r^l for r>0 gives an actual interior
v-nodal sheet

    theta=j pi/l+O(r),
    u=A sin(m j pi/l) r^m+O(r^(m+1)) != 0,
    j_current.n=l Dml (-1)^j sin(m j pi/l) r^(S-1)+O(r^S). (3.7)

The normal in (3.7) points toward increasing theta. Its physical t and
radial components change only the error order. There are exactly
(l-gcd(m,l))/2 such guaranteed unshared sheets in the common quadrant,
since the shared leading angles number gcd(m,l)/2-1. Other sheets,
including split shared angles and critical sets, remain in the full
current; this is a lower count, not a classification of the entire zero
set. The actual zero sets of these two real phases are therefore unequal.
Consequently a same-zero-set ratio theorem cannot be invoked for this
phase pair. No assumption of an extra nodal sheet is needed to reach
that conclusion once the two distinct actual origins have been identified.

For sigma=-1, the leading cap coefficients in the common quadrant and
either neighboring quadrant have opposite signs. Thus in EACH complete
local own-fluid half-disk their displayed R^(S+2) terms cancel. If sigma=1,
the displayed coefficient is already zero. In all cases this particular
full-own-fluid flux projection does not add a constraint on Dml at that
order. This is a cancellation statement for the computed coefficient;
it is not a claim that the entire current or later rows vanish.

## 4. The complete original two-wall source and its localization

Let U_i^0 be U_i extended by zero into its OWN material, and set
w=U_1^0-U_2^0 on R^3. The zero Dirichlet trace makes these locally H1;
Green's formula, with normals directed out of material, gives

    (Delta+k^2)w=q1 dS|Gamma1-q2 dS|Gamma2.           (4.1)

w is compactly supported because the original fields agree outside a
ball. Its values in all hidden common fluid remain their actual difference;
they are not set to zero. At a local crossing w is U1 in the first-only
fluid sector, -U2 in the second-only sector, and zero in the exposed
common sector and in common material. This is a zero extension, not a
physical continuation.

For a smooth compact cutoff chi_R and ANY entire Helmholtz test phi,

 integral_Gamma1 chi_R q1 phi - integral_Gamma2 chi_R q2 phi
   = -integral_R3 f_R phi,
 f_R=2 grad chi_R.grad w+(Delta chi_R)w.              (4.2)

There is no exterior radiation term since chi_R w is compactly supported.
The two wall sources and the entire annular commutator f_R are explicit.

## 5. First nonflat endpoint source moment: an actual polynomial cost

Let t=0 be the endpoint of a zero-twist arc with least complex origin n,
all lower normal sections flat at 0, and A0=z_n(0)!=0. Take physical
Cartesian coordinates (xi1,xi2,z) at gamma(0) in the frame (e1,e2,T).
Let chi be a fixed smooth nonnegative radial cutoff, equal one on [0,1]
and zero on [2,infinity); set chi_R(x)=chi(|x-gamma(0)|/R). For l=n-1 put

    phi0(x)=cos(kz) Re[(xi1+i xi2)^l],
    phi1(x)=sin(kz)/k Re[(xi1+i xi2)^l].             (5.1)

Both are exact entire Helmholtz tests. They are mathematical tests of the
original sources, not additional incident measurements. Let Qb(R) denote
the left side of (4.2) with phib, b=0,1. Put

 I_n=integral_R2 chi(sqrt(t^2+r^2)) r^(2n-2) dt dr>0,
 J_n=integral_R2 chi(sqrt(t^2+r^2)) t^2 r^(2n-2) dt dr>0.

The endpoint expansion gives

    Q0(R)=n I_n A0 R^(2n)+O(R^(2n+1)).              (5.2)

Indeed q1=n A0 r^(n-1)+O((|t|+|r|)^n), and phi0 on the leading wall 1
is r^(n-1). On the leading wall 2, phi0 is zero since l is odd. The
rescaled surface Jacobians tend to one. Thus the coefficient is the
strictly positive explicit integral I_n times n A0, with both wall terms
retained before the expansion.

On the annulus supporting derivatives of chi_R, the actual Taylor bounds
give |w|<=C R^n, |grad w|<=C R^(n-1), almost everywhere, including the
piecewise sectors. Therefore ||f_R||_L2<=C R^(n-1/2). Conversely (4.2),
(5.2) and ||phi0||_L2(annulus)<=C_phi R^(n+1/2) give

    c R^(n-1/2) <= ||f_R||_L2 <= C R^(n-1/2).        (5.3)

For example one may take c=n|A0|I_n/(2 C_phi) after reducing R. The
upper constant depends only on the fixed Taylor bounds, chi and the
fixed local chart. The forcing is thus demonstrably nonflat at spatial
scale R, despite flatness of every lower endpoint source column in t.
It cannot be discarded as a lower-source error in a localized estimate.

## 6. The second physical moment and the complete endpoint two-vector

At a genuine zero-arc endpoint tau(0)=0. Write x0=x(0), y0=y(0),
a0=a(0), e0=e(0), A1=A'(0), and sigma_n=(-1)^(n/2). The first odd
section is W_(n+1)=-n A[a C_(n+1)+e H_(n+1)], with all lower sections
flat at 0. The exact conormal conversion, including its positive real
multiplier, therefore gives the full Taylor terms needed here:

 q1(t,r)=n A0 r^l+n A1 t r^l
                +n[x0/2-(n+1)e0]A0 r^(l+1)+O((|t|+|r|)^(l+2)),
 q2(t,r)=-n sigma_n A0 r^l-n sigma_n A1 t r^l
       -n sigma_n[y0/2+(n+1)a0]A0 r^(l+1)+O((|t|+|r|)^(l+2)). (6.1)

These are Taylor expansions at the point, not an assumption that lower
sections vanish on the nonzero-twist side. Their flatness there gives
exactly the same finite Taylor polynomial at 0.

For transparency, the two actual wall maps into the fixed Cartesian
coordinates of (5.1), through total degree two, are

 Gamma1: (xi1,xi2,z)=(r+x0 t^2/2,
                      a0 r^2+y0 t^2/2, t-x0 tr)+O((|t|+|r|)^3),
 Gamma2: (xi1,xi2,z)=(-e0 r^2+x0 t^2/2,
                      r+y0 t^2/2, t-y0 tr)+O((|t|+|r|)^3). (6.2)

They follow by differentiating the actual frame equations; the missing
mixed normal rotation terms are zero specifically because tau(0)=0.
The area factors are 1-x0 r+O((|t|+|r|)^2) and
1-y0 r+O((|t|+|r|)^2). With rho0=sqrt(t^2+r^2), the first cutoff correction
on wall 1 is -x0 r t^2 chi'(rho0/R)/(2 R rho0), and on wall 2 replace
x0 by y0. These corrections are even in t. The expressions are harmless
at rho0=0 since chi is constant there.

On wall 1 the test phi1 has expansion

 phi1=t r^l-x0 t r^(l+1)+(l x0/2)t^3 r^(l-1)
                                      +O((|t|+|r|)^(l+3)).

On wall 2 its first possible term is

 phi1=-l sigma_n t r^(l-1)(-e0 r^2+x0 t^2/2)
                                      +O((|t|+|r|)^(l+3)). (6.3)

All displayed terms in (6.3) are odd in t. In Q1 the leading order
R^(2n+1) integrates to zero. At order R^(2n+2), every A0 term is still
odd in t, including both wall terms, the area factors and the first
cutoff corrections. The sole even term is n A1 t^2 r^(2l) on wall 1.
Consequently the COMPLETE second moment is

    Q1(R)=n J_n A1 R^(2n+2)+O(R^(2n+3)).            (6.4)

No unknown successor harmonic occurs at this order. A direct finite
Taylor estimate on the rescaled compact parameter disk gives the stated
remainder uniformly for both real phase columns.

If w0=Im(conj(A0)A1)!=0, the two exact source moments retain rank two:

 Im(conj(Q0(R)) Q1(R))
       =n^2 I_n J_n w0 R^(4n+2)+O(R^(4n+3)).        (6.5)

In particular the real matrix with rows Q0/R^(2n) and Q1/R^(2n+2),
interpreted as real/imaginary columns, tends to
diag(n I_n,n J_n) times the actual endpoint matrix E0. It is invertible
for all sufficiently small R. This tests the ENTIRE endpoint two-vector
using the original two-wall source, with its exact annular load (4.2).

There is also a sharp operator statement. For v in R2 let f_R[v] be the
commutator in (4.2) for the corresponding constant real phase combination.
With Euclidean norm on R2 and L2 norm on the physical annulus, its two
singular values obey

    s_max(f_R) is between c R^(n-1/2) and C R^(n-1/2),
    s_min(f_R) is between c R^(n+1/2) and C R^(n+1/2). (6.6)

For the first lower bound use (5.2) in any phase with A0[v]!=0; its upper
bound is the Taylor estimate in Section 5. For the second lower bound,
the normalized two-moment matrix is bounded below, whereas Cauchy--Schwarz
and the explicit tests give

 |Q0[v]|<=C0 R^(n+1/2)||f_R[v]||,
 |Q1[v]|<=C1 R^(n+3/2)||f_R[v]||.

Combining these inequalities with (6.5) gives
||f_R[v]||>=c R^(n+1/2)|v| for R<=1. For the matching upper bound choose
a unit constant phase v0 with A0[v0]=0. Its entire field jet through
degree n is zero, while A1[v0]!=0. Hence |w[v0]|<=C R^(n+1),
|grad w[v0]|<=C R^n, and ||f_R[v0]||<=C R^(n+1/2). This also retains
the actual second real phase rather than treating A0 alone as the state.

## 7. Entire lower observations and the first unpaid comparison

Define a_(i,j)(t)=partial_r^j q_i(t,0)/j!, for either original wall.
Every coefficient with j<n-1 is zero on the zero arc and flat at 0.
For every fixed pair of integers p,M>=0, Taylor's theorem therefore gives

 max_(|t|<=2R, j<n-1, 0<=b<=p) |partial_t^b a_(i,j)(t)|<=C_(p,M) R^M.
                                                               (7.1)

This includes all lower conormal coefficients, not just the odd harmonic
coordinates. Consequently replacing q_i in either moment by its ENTIRE
Taylor polynomial in r of degree n-2 contributes a quantity flat in R.
The nonzero terms (5.2) and (6.4) come from the retained higher source.
The corresponding normalized full source matrix has a nonzero rank-two
limit, even though every fixed-order lower-source observation on the
whole shrinking t interval is flat. Equations (4.2) and (6.6) identify
precisely where a localized physical estimate must carry that information.

On the actual two-dimensional field space, the full forcing observation
does give a polynomial inverse estimate

    |E0 v| <= C R^(-n-1/2) ||f_R[v]||_L2.           (7.2)

Indeed E0 is a fixed matrix, and the lower singular bound in (6.6) gives
|v|<=C R^(-n-1/2)||f_R[v]||. This is an estimate for the ENTIRE explicit
annular forcing. It is not an estimate from the lower source matrix Ji.
The new comparison needed for that application must control f_R using
the lower state, or produce a different incompatibility of the original
complete sources. Neither follows by replacing the source in (7.2).

One precise sufficient, but UNPROVED, comparison can now be written down.
For a fixed integer p>=0 let

 L_(p,n)(R;v)=max_(i=1,2; 0<=j<n-1; 0<=b<=p)
                  sup_(|t|<=2R)|partial_t^b a_(i,j)[v](t)|.

If some fixed p,N,C gave, for all small R and all real phases v,

       ||f_R[v]||_L2 <= C R^(-N) L_(p,n)(R;v),       (7.3 UNPROVED)

then (7.1) and the lower singular bound (6.6) would contradict each other:
take |v|=1 and any M>N+n+1/2. The right side would be O(R^(M-N)),
while the left side is at least c R^(n+1/2). This identifies an exact
observation inequality whose proof would close this endpoint branch.
It is not asserted to hold, and it is not obtained from the whole-field
doubling estimate. It observes more than a pointwise lower matrix and
therefore is only one sufficient whole-source route to the requested
restriction, not a claim of equivalence with every possible transfer bound.

## 8. Exact status of the attempted consumers

The complete leading sector-current test gives (3.5) for EVERY pair of
distinct even origins; (3.6) is its first remaining endpoint instance.
It exposes the real nodal flux and, after summing all sectors, yields
the same determinant ODE. It does not supply a new contradictory sign.
The full weighted identity (2.4) retains the angular source term required
to detect a determinant; that term cannot be deleted by unweighted current
conservation.

The independent complete-source localization gives (4.2), (5.2), (6.4)
and the sharp two-phase forcing cost (6.6). Thus a cutoff continuation
estimate has a nonflat ACTUAL forcing term carrying both endpoint data.
The forcing cannot be classified as flat merely because the lower edge
source columns are flat. Setting it to zero would change the source.

The requested independent polynomial upper bound on the lower-source
transfer, or another exclusion of the surviving n>=6 branch, has NOT been
proved. No physical counterpair is asserted. The precise remaining arrow
is a new relation between the original complete sources and the lower
edge observation which controls this full annular response, or a different
global incompatibility. Whole-field frequency, a finite nodal-size bound,
the unweighted conserved current, and deletion of the cutoff commutator
do not furnish that relation in the tests calculated here.

The paper-reading test is documented separately in SOURCE_READINGS.md.
No external quantitative estimate is used as a mathematical premise of
Sections 1--7. The accepted graph premises used here are e134fee5ad2d6fa8
(actual common jets), 2c98210dc59fde04 (actual smooth sources, phase
space and interior continuation), 352e15c5acb74e86 (the normalized
undivided leading transport and first odd section), and 13151e527ea18cb0
(the optional regular-C entrance giving w0!=0 from independent zero-arc
leading phases). The existing unaccepted endpoint rank argument is not
promoted by this manuscript. Its conclusions are only the motivating
branch; all new assertions have the explicit assumptions stated here.
