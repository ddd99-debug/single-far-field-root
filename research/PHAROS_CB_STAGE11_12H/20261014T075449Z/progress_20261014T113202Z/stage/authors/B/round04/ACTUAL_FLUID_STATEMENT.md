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
