# Exact Vekua family: complete local real solution space

Worker xhigh2, project sff2d-connected, 2026-10-22 UTC.
AUTHOR THEOREM AND COMPLETE PROOF CANDIDATE — UNVERIFIED.
No fact_submit is authorized by the current assignment.
The sole native predecessor is fact_id 483bc1bc498ca747, used only
for the exact family and complete wall geometry in its accepted scope.

## 1. Definitions, quantifiers, and theorem

Fix k>0. Put a=k/sqrt(2), K=k^2/4, lambda=exp(i*pi/8),
c=cos(pi/8), b=sin(pi/8). With z=x+iy, use exactly the continuous
argument -9*pi/16<arg z<17*pi/16 to define the sector S and sqrt(z).
Define radial improper primitives with endpoint value zero by

    h(z)=exp(-lambda/sqrt(z)), H_0=h,
    H_m(z)=1/(m-1)! integral_0^z (z-t)^(m-1)h(t)dt, m>=1,
    W(Z,Xi)=sum_(m>=0) (-K)^m Xi^m H_m(Z)/m!,
    q(x,y)=Re W(x+iy,x-iy),
    u_epsilon(x,y)=sin(ax)sin(ay)+epsilon q(x,y).          (1)

Here Z and Xi are independent complex characteristic variables unless
the physical slice Xi=conjugate(Z) is explicitly specified. Every
series below is complete, not a finite-mode replacement. All physical
fields extend to zero by their smooth limits.

Fact_id 483bc1bc498ca747 supplies R_0>0 and epsilon_*>0 and the two
complete smooth zero walls of (1), flat at zero relative to the axes:

    Gamma_h: y=g_h,epsilon(x),   Gamma_v: x=g_v,epsilon(y).

Each parameter ranges over both its positive and negative parts and
zero. Below g_h,g_v suppress this fixed epsilon. Shrink R_0 and
epsilon_* uniformly so these graphs and their fluid sides are defined
on a neighborhood of every B_R with 0<R<R_0. Write

    B_R={(x,y):x^2+y^2<R^2},
    H_h=B_R intersect {y>g_h(x)},
    H_v=B_R intersect {x>g_v(y)}, Omega=H_h union H_v.     (2)

The two half-domains and their entire actual open overlap are connected.
Here is one explicit uniform geometric justification. The native chart
X(s,t)=(s+g_v(t),t+g_h(s)) is a diffeomorphism with derivative uniformly
close to I. Flatness gives |g_j(t)|<=eta|t| and |g_j'(t)|<=eta, with
eta as small as needed. Then y-g_h(x) at X(s,t) differs from t by
at most eta^2|t|, and x-g_v(y) differs from s by at most eta^2|s|.
Consequently the two sides pull back to t>0 and s>0. Moreover
d/dr |X(r theta)|^2=2r(1+O(eta))>0 for each real unit theta.
The inverse image of B_R is therefore a radial domain with a positive
continuous outer radius in every direction, after taking X on a
slightly larger neighborhood. Its upper, right, and first-quadrant
parts are connected. Their images prove the assertion. The overlap
also contains a fixed strictly interior angular subsector of the
positive quadrant.

Smoothness up to a half-domain's wall and vertex means local C-infinity
smoothness on its closure on every smaller disk; smooth extensions
used to name derivatives need not solve the PDE outside the fluid.
There is no boundary condition or regularity assumption at the
artificial outer circle. A compatible pair agrees at every point of
H_h intersect H_v, and hence defines one field on Omega with common
one-sided vertex jets. J_N denotes all vertex derivatives of total
order at most the nonnegative integer N.

Theorem. There exist R_0>0 and epsilon_*>0, depending on k and the
fixed family (1), such that for every fixed real
0<|epsilon|<epsilon_* and every 0<R<R_0 the following holds.
If v_h,v_v are real fields smooth up to their entire physical walls
and their vertex, satisfying

    (Delta+k^2)v_h=0 on H_h, (Delta+k^2)v_v=0 on H_v,
    v_h(x,g_h(x))=0, v_v(g_v(y),y)=0

on all portions of their complete physical walls in B_R, and

    v_h=v_v on the entire actual open overlap H_h intersect H_v,

then a single alpha in R satisfies

    v_h=alpha u_epsilon on H_h,
    v_v=alpha u_epsilon on H_v.

Conversely every such real multiple is a compatible pair. Thus the
real solution space in this exact local problem is one-dimensional.
The multiplier is necessarily alpha=partial_xy v_h(0)/a^2.

No finite-order, analyticity, epsilon-differentiability, or
uniform-as-epsilon-tends-to-zero assumption is placed on v_h,v_v.
Subsequent smaller radii and estimates in the proof may depend on
this one pair, its finite matching order when used, and its fixed
epsilon. The universal R_0 and epsilon_* are only geometric. Local
equality will be propagated within the actual connected half-domains.

The proof has three parts inside this one unit. Sections 2–9 exclude
every possible finite leading order n=2m>=4. Section 10 internally
adopts the historical one-sided smooth Dirichlet finite-order proof.
Section 11 removes the known order-two direction and treats every
remaining case. No intermediate author claim is a separate accepted
predecessor.

For reference, the internal collar assertion proved in Sections 3–5
is the following. Given the exact analytic axis-zero field A of
Section 2 with J_N A=J_N v, the actual common field extends to

    S_delta={0<|z|<R':-pi/2-delta<arg z<pi+delta},
    0<delta<pi/16,                                     (3)

with |D^alpha(vtilde-A)|<=C|z|^(N+1-|alpha|), |alpha|<=2.
There is one holomorphic harmonic potential F on S_delta and one
holomorphic Helmholtz complexification V on the genuine product
S_delta times S_delta^*, with S_delta^* the conjugate sector.
If mathcal A is A's complexification, then on balanced product
sets |Z|,|Xi| comparable to r with fixed angular margins,

    |partial_Z^p partial_Xi^q(V-mathcal A)|
                       <=C r^(N+1-p-q), p+q<=2.        (4)

This assertion includes the entire complex short segments used below;
it is proved internally rather than assumed as an unverified input.

## 2. Arbitrary finite order and an exact finite-jet reference

For now suppose a compatible nonzero v has a finite leading vertex
order n>=4. Actual overlap equality identifies derivatives and their
limits at zero. The flat wall identities give v_(i,0)=v_(0,j)=0 for
every i,j>=0. The physical equation differentiated in either fluid
interior and then limited to zero gives

    v_(i,j+2)=-v_(i+2,j)-k^2 v_(i,j),                    (5)

where v_(i,j)=partial_x^i partial_y^j v(0).
Induction on j starting at j=0 kills every even-j coefficient;
the exchanged recursion kills every even-i coefficient. This is a
statement about jets, not odd reflection of v across a nonanalytic wall.

Let P_j be the homogeneous degree-j Taylor polynomial. Then

    Delta P_(j+2)=-k^2 P_j.                             (6)

Every P_j is odd in x and odd in y. Thus n=2m is even; its first
nonzero P_n is harmonic. A real homogeneous harmonic polynomial is a
linear combination of Re z^n and Im z^n. Oddness in y removes Re z^n,
and for even n the remaining Im z^n is odd in x. Define

    P_n=(a^2 L/n) Im z^n,  L!=0,
    L=partial_x^(n-1) partial_y v(0)/(a^2(n-1)!),
    sigma_n=(-1)^(m-1).

Here Im z^n denotes its real polynomial in x,y, whose complexification
is polynomial in independent complex x,y.

Choose the finite matching order N=n+2. For a homogeneous harmonic
polynomial B_j of degree j define

    L_k B_j=B_j sum_(ell>=0)
          (-K)^ell j! (x^2+y^2)^ell/[ell!(j+ell)!].     (7)

This entire series solves Helmholtz, since
Delta[(x^2+y^2)^ell B_j]=4ell(j+ell)(x^2+y^2)^(ell-1)B_j,
which cancels the potential term from the preceding coefficient.
Reality and both odd parities are preserved. The beta integral also
identifies (7) with T_K B_j, for the complete operator in (24).

Inductively subtract earlier lifts from P_j, for j=0,...,N. The
remaining degree-j term is harmonic by (6) because its degree-(j-2)
residual has already vanished. Adding its exact lift yields

    A=sum_(j=0)^N L_k B_j, (Delta+k^2)A=0,
    A(x,0)=A(0,y)=0, J_N A=J_N v.                      (8)

No infinite jet convergence of v is asserted. In the present minimal
choice of N only B_n and B_(n+2) can be nonzero. Writing the free
coefficient B in R, the beginning of this exact A is

    A=P_n-[k^2/(4(n+1))](x^2+y^2)P_n
              +(a^2 B/(n+2)) Im z^(n+2)+O(|z|^(n+4)). (9)

The O notation here is a bound for the analytic remainder (and its
fixed derivatives), also in a complex neighborhood. It follows from
Delta[(x^2+y^2)P_n]=4(n+1)P_n and the full lifting series.
Smooth extensions of v only for finite Taylor estimates give

    |D^alpha(v-A)|<=C r^(N+1-|alpha|), |alpha|<=2,       (10)

on the original closed halves. No such extension is treated as a PDE
solution or as an input for radial integration.

Let

    D(t)=a sin(at), R_h(t)=A_y(t,0)/D(t),
    R_v(t)=A_x(0,t)/D(t).                               (11)

These have real analytic removable even extensions near zero.
The leading derivatives of Im z^n on the horizontal and vertical
axes are n t^(n-1) and n sigma_n t^(n-1); for degree n+2 the latter
sign changes to -sigma_n. Also
D(t)=a^2t[1-k^2 t^2/12+O(t^4)]. Hence, with

    delta_n=k^2/12-k^2/[4(n+1)]
           =k^2(n-2)/[12(n+1)],
    gamma_n=2delta_n=k^2(n-2)/[6(n+1)],

the two entire reference quotients satisfy

    R_h(t)=L t^(n-2)+(B+delta_n L)t^n+O(t^(n+2)),
    R_v(t)=sigma_n L t^(n-2)
                  +sigma_n(delta_n L-B)t^n+O(t^(n+2)). (12a)

Since i^(n-2)=sigma_n and i^n=-sigma_n, this gives

    R_h(r)-R_v(ir)=gamma_n L r^n+O(r^(n+2)),
    R_v(r)-R_h(ir)=sigma_n gamma_n L r^n+O(r^(n+2)).     (12b)

The leading harmonic terms and the free B cancel for every m;
this is a formula for all orders, not induction from a table.
For n=4 it agrees with native483's k^2L/15 check. The general
coefficient is established here and is not attributed to that fact.

## 3. Internal collar lemma: geometry, boundary estimates, and gluing

Sections 3–8 incorporate the complete argument supplied in AUTHOR
GM01a2d0e283e483a4, now with an arbitrary finite matching order N.
That source is not a native predecessor. Every carrying step is written
here. Section 2 supplies N=n+2 and the exact reference A. The constants
may depend on this fixed finite N and this fixed pair (v,epsilon).

Let S be the original sector in (1), S^* its conjugate, and
h^*(Xi)=overline(h(overline(Xi))). With the same convention for H_m^*,
the full holomorphic complexification of q is

    Q(Z,Xi)=1/2 sum_(m>=0) (-K)^m/m!
                     [Xi^m H_m(Z)+Z^m H_m^*(Xi)].        (13)

On S, arg(lambda z^(-1/2)) lies in (-13*pi/32,13*pi/32).
For fixed compact angular regions there is beta>0 such that

    |h(z)|<=exp(-beta/sqrt(|z|)),
    |H_m(z)|<=|z|^m |h(z)|/m!.                           (14)

The second estimate follows directly on the radial segment since the
real part of the exponent grows as t^(-1/2). The double-factorial
majorant proves local normal convergence of (13). The identities
H_m'=H_(m-1) prove Q_(Z Xi)=-K Q by differentiating the complete series.

For any of the four nonzero real wall parameters t_0, r=|t_0|, choose
one fixed eta>0 so that boxes |tau-t_0|,|n|<16 eta r in either
(Z,Xi)=(tau+i n,tau-i n) or (n+i tau,n-i tau) stay in S times S^*
with a fixed angular margin and both moduli between r/2 and 2r.
At negative horizontal parameters the arguments are near pi,-pi;
at negative vertical parameters they are near -pi/2,pi/2, respectively.
From (14) and Cauchy's formula, on smaller boxes,

    |Q_j(tau,n)|<=C exp(-b_0/sqrt(r)),
    |partial_n Q_j(tau,n)|<=C r^(-1)exp(-b_0/sqrt(r))      (15)

for some b_0>0. Here Q_h(tau,n)=Q(tau+i n,tau-i n) and
Q_v(tau,n)=Q(n+i tau,n-i tau). This weaker b_0 is used only for
analytic chart moduli and polynomial remainder propagation.

The exact wall equation in either orientation is

    D(tau)n+sin(a tau)[sin(a n)-a n]+epsilon Q_j(tau,n)=0. (16)

The modulus of D(tau) is at least c_k r. The sine remainder and its
n derivative have bounds C r|n|^3 and C r|n|^2. Thus the fixed-point
map obtained by dividing the other terms by -D(tau) is a contraction
on |n|<=C_1|epsilon|r^(-1)exp(-b_0/sqrt(r)), uniformly in the smaller
parameter disk. Its iterates are holomorphic, and its unique small root
is the actual real graph for real tau. Consequently

    sup_(|zeta|<8eta)|r^(-1)g_j(t_0+r zeta)|
                <=C|epsilon|r^(-2)exp(-b_0/sqrt(r)).      (17)

Cauchy estimates on nested disks give a common factorial modulus for
all rescaled graph derivatives. The accepted geometry supplies the
complete real walls and sides; (16) identifies these local branches.

Set w=v-A. At a negative horizontal parameter t_0=-r use

    G(xi)=r^(-1)g_h(t_0+r xi),
    Phi(xi,nu)=(t_0+r xi,r[nu+G(xi)]).

The fluid is nu>0. Multiplying the pulled-back equation by r^2 gives
the exact operator

    L_r=partial_xi^2-2G' partial_xi partial_nu
       +(1+(G')^2)partial_nu^2-G''partial_nu+(kr)^2.      (18)

Its principal matrix has determinant one and is uniformly close to
the identity on fixed nested boxes. All analytic coefficient moduli
are uniform by (17); the inverse normal coefficient is uniformly
bounded. No mixed, first-order, or potential term is removed.

The trace of W_r=w composed with Phi is the nonzero analytic function
b_r(xi)=-A(t_0+r xi,g_h(t_0+r xi)). Since A=xy A_1 with A_1
holomorphic near zero, (17) gives |b_r|<=C_A|epsilon|exp(-b_0/sqrt(r))
on a fixed complex xi disk, and Cauchy gives its factorial derivative
bounds. Subtract the explicit lift B_r(xi,nu)=b_r(xi). Then

    Y_r=W_r-B_r, Y_r|_(nu=0)=0,
    L_r Y_r=-b_r''-(kr)^2 b_r=:f_r.                      (19)

The chain rule and (10) yield ||Y_r||_(H^1)<=M r^(N+1) on a fixed
half-box. The forcing satisfies

    ||D^alpha f_r||_2<=M r^(N+1) B^(|alpha|+1)|alpha|!        (20)

there, with B independent of r. The exponential in (17) absorbs
r^(N+1) once; its factorial modulus absorbs the two extra derivatives.

The external analytic estimate used here is the following precise
scalar Dirichlet specialization of Costabel–Dauge–Nicaise (CDN): for
an analytic second-order elliptic operator L, an analytic boundary
piece Gamma with covering Dirichlet trace, and fixed nested local
domains Omega_1 compactly inside the chart of Omega_2 except for their
common physical boundary, a function y in H^2 with zero trace obeys

    |y|_(H^p(Omega_1))/p!
      <=B_0^(p+1)[||y||_(H^1(Omega_2))
                +sum_(ell=0)^(p-2)|Ly|_(H^ell(Omega_2))/ell!],
    p>=2.                                                (21)

For nonzero trace the general theorem includes its H^(ell+3/2)
norms; (19) removes them here. Source: CDN, hal-00453934v2,
Theorem 2.7.1(i), formula (2.68), and Remark 2.6.8; published
statement in arXiv:1002.1772v3, Proposition 2.1. The constants are
controlled by the fixed local radii, the base H^2 estimate, the inverse
normal principal coefficient, and analytic coefficient moduli. Their
carrying argument is tangential nested-domain differentiation followed
by recovery of normal derivatives; Sections 2.4–2.7 were read in full.

For clarity, uniformity in the present r-family is paid as follows.
For compactly localized zero-trace tests in the fixed half-box, odd
extension across nu=0 is H^2. The full-plane Fourier estimate controls
the Hessian by the Laplacian. The principal difference in (18) is
absorbed because G' tends to zero. The G'' and (kr)^2 terms and cutoff
commutators are bounded by the H^1 norm with uniform constants. This
is the uniform low-order estimate entering CDN (2.47). Tangential
derivatives preserve zero Dirichlet trace, so no unproved nonzero-trace
base estimate is needed in the induction. The interior commutators
have the common analytic modulus from (17), and normal recovery uses
1/(1+(G')^2). The same fixed rectangular nested domains are permitted
by CDN Remark 2.5.4. Their artificial sides do not meet the smaller
domain's physical boundary. The vertex is outside every such chart.
Thus (21) applies with one factorial base independent of r.

Equations (19)–(21), followed by H^2 to C^0 embedding for every
derivative on a smaller half-box, give

    sup |D^alpha W_r|<=M_1 r^(N+1) B_1^(|alpha|+1)|alpha|!.  (22)

The polynomial factors from adding two derivatives are absorbed in
B_1. Taylor's series at (0,0) converges in a fixed complex bidisk of
radius 4rho. Taylor's remainder formula on the upper real half-box
identifies the series with W_r. It satisfies L_r W_r=0 throughout its
extension by the identity theorem. Returning to physical coordinates
gives one genuine Euclidean Helmholtz extension on

    |x-t_0|<rho r, |y-g_h(x)|<rho r,
    |D^alpha w_ext|<=C r^(N+1-|alpha|), |alpha|<=2.         (23)

The vertical argument exchanges x and y and uses the actual right
fluid side; its operator is again (18). It uses only the external
negative-wall zero conditions.

Here is the complete gluing argument. Horizontal graph rectangles
U_h(t) from (23) have intersections which, in coordinates
(x,y-g_h(x)), are a common x interval times
|y-g_h(x)|<rho min(|t|,|t'|). A nonempty intersection is connected
and contains an original upper-fluid strip. The two analytic
extensions equal w there, hence on the whole intersection. This
holds for every pair of scales. The same holds for vertical rectangles.
For rho<1/20 and small radius the two negative families are disjoint
narrow cones. In a horizontal rectangle x<0, |y|<=3rho|x|; flatness
of g_v rules out x>g_v(y). Thus its overlap with Omega is exactly
its upper-fluid part. The corresponding fact holds vertically.
Together with the original open-overlap compatibility, these facts
glue all extensions and v into one field.

For delta<min(pi/32,rho/100), the resulting domain contains S_(2delta)
after one radius reduction: near angle pi choose t=x, near -pi/2
choose t=y in (23), while directions separated from these two endpoints
have positive x or positive y by a fixed fraction of their radius and
lie in the corresponding original fluid half. Bounds (10),(23) give
(3) and its two-derivative remainder estimate on S_delta, with a
surplus angular margin. This proves the physical part of the lemma.

## 4. Internal collar lemma: complete inverse and the common potential

For any complex eta and a continuous ray function f define

    T_eta f(r)=f(r)+sum_(m>=1) (-eta)^m r^(2m)/[m!(m-1)!]
                         integral_0^1(1-t)^(m-1)f(tr)dt,
    S_eta f(r)=f(r)+sum_(m>=1) eta^m r^(2m)/[m!(m-1)!]
                   integral_0^1 t^(m-1)(1-t)^(m-1)f(tr)dt. (24)

On a physical field replace r^2 by x^2+y^2 and f(tr) by f(tx,ty).
On a holomorphic parameter use r=tau and its complete radial integral.
Both operators are bounded on C([0,R']) with norm at most
sum_(m>=0)(|eta|R'^2)^m/(m!)^2. The following complete inverse does
not rely on equality of Taylor jets.

Define the entire kernel

    J_eta(r,s)=eta*r*s sum_(j>=0)
                    (-eta)^j r^j(r-s)^j/[j!(j+1)!].      (25)

Changing variables in (24) gives

    T_eta f=f-integral_0^r J_eta(r,s)f(s)/s ds,
    S_eta f=f+integral_0^r J_eta(s,r)f(s)/s ds.            (26)

The apparent quotients are removable and uniformly convergent on the
closed integration triangle. For integers j,l>=0, direct beta
integration with s=t+(r-t)u gives

    integral_t^r s(r-s)^j(t-s)^l ds
      =(-1)^l(r-t)^(j+l+1)j!l![r(l+1)+t(j+1)]/(j+l+2)!.
                                                               (27)

Inserting this into the full convolution in (26), set n=j+l+1.
The finite coefficient sum becomes

    sum_(j=0)^(n-1)[-binom(n,j+1)(-r)^(j+1)t^(n-j-1)
                           +binom(n,j)(-r)^j t^(n-j)]
       =t^n-(-r)^n.

Consequently the full kernel identity is

    J_eta(t,r)-J_eta(r,t)
              =integral_t^r J_eta(t,s)J_eta(r,s)/s ds.   (28)

The term n=0 on the left is zero; both endpoint cases follow by
continuity. Fubini is justified by the uniform kernel series. Formula
(28) makes T_eta S_eta-I vanish as an integral operator. A Volterra
kernel bounded by M has nth iterate bounded by M^n R'^n/n!, so
T_eta is invertible and also S_eta T_eta=I. These statements hold
for complex eta and hence on every complex ray after replacing eta
by eta exp(2i arg tau). Flat continuous ray functions are included.

For harmonic reduction let E=x partial_x+y partial_y. Write
S_K=sum_(m>=0)K^m r^(2m) B_m(E), B_0=I, where for m>=1

    B_m(E)f=1/[m!(m-1)!]
          integral_0^1 t^(m-1)(1-t)^(m-1) f(tx,ty)dt.

Differentiation and integration of
partial_t[t^(m+1)(1-t)^m f(tx,ty)] give

    Delta B_m(E)=B_m(E+2)Delta,
    (m+1)(E+m+1)B_(m+1)(E)=B_m(E+2).                    (29)

For m=0 the upper endpoint is f and yields (E+1)B_1=I;
for m>=1 both endpoints vanish. The bounded two-derivative endpoint
values available from (3) justify these operations and the derivative
series. With the exact two-dimensional product identity

    Delta[r^(2m)f]=r^(2m)Delta f+4m r^(2m-2)(E+m)f,

adjacent terms cancel by (29), proving H=S_K vtilde is harmonic.
All actual radial segments now lie in S_delta. The complete inverse
already proved gives T_K H=vtilde. Similarly H_A=S_K A is harmonic.

Set d=H-H_A. Differentiating (24) at most twice shows
|D^alpha d|<=C r^(N+1-|alpha|): if beta derivatives fall on r^(2m),
the others bring t^(|alpha|-|beta|), which multiplies the corresponding
remainder bound to give exactly t^(N+1). The remaining powers are
r^(N+1+2m-|alpha|), and the coefficients grow at most quadratically in
m and are absorbed by the factorial series.

The sector is simply connected. The holomorphic function d_x-i d_y
has a primitive. Its radial limits at zero exist and agree between
angles because its integral on a radius-r angular arc is O(r^(N+1)).
Normalize that primitive G_0 to have limit zero and real part d. Then

    G_0(z)=integral_0^1 [d_x(tz)-i d_y(tz)]z dt,
    |G_0^(j)(z)|<=C r^(N+1-j), j=0,1,2.                  (30)

Choose F_A with Re F_A=H_A and F_A(0)=0, and set F=F_A+G_0.
This gives one common potential; an unknown flat part is retained in
G_0. In fact (7),(8),(28) make H_A a finite harmonic polynomial, but
no assertion about the full Taylor series of v follows or is needed.

## 5. Internal collar lemma: product domains and continued walls

Put B_F(Z,Xi)=[F(Z)+F^*(Xi)]/2, with
F^*(Xi)=overline(F(overline(Xi))). Define

    V(Z,Xi)=B_F(Z,Xi)+sum_(m>=1) (-K)^m(Z Xi)^m/[m!(m-1)!]
                  integral_0^1(1-t)^(m-1)B_F(tZ,tXi)dt. (31)

The series is locally normally convergent on S_delta times S_delta^*.
Equivalently it is the sum of Xi^m F_m(Z) and Z^m F_m^*(Xi), with
the radial primitives and factorials of (13). This proves
V_(Z Xi)=-K V by termwise differentiation. On the physical slice
(31) is T_K H, hence vtilde exactly by (28). The analogous expression
for F_A is mathcal A: equality on the physical real open set identifies
the holomorphic complexifications by the one-variable identity theorem
successively in complex x and y.

For fixed 0<gamma<delta consider |Z|,|Xi| in [r/2,2r], with

    -pi/2-delta+gamma <= arg Z <= pi+delta-gamma,
    -pi-delta+gamma <= arg Xi <= pi/2+delta-gamma.         (32)

From (30), the zero-order difference in (31) is at most
C r^(N+1)[1+sum_(m>=1)(4|K|r^2)^m/(m!(m-1)!)]. Slightly larger
angular sets and moduli in [r/4,3r] contain product Cauchy disks of
radii c_gamma r about every point of (32). Cauchy's formula therefore
gives (4), including mixed derivatives, and also its complex x,y
coordinate version. This is a bound on a domain, not an inference
from small values on physical rays.

The wall equation (16) has one holomorphic positive branch g_j^+(tau)
on |arg tau|<pi/2+sigma, for a fixed sufficiently small sigma>0.
The same contractions glue by uniqueness of the small root. Shrink
sigma further to be less than delta/4. For |arg tau|<=pi/2 put

    E(tau)=|exp(-lambda/sqrt(tau))|
                    +|exp(-conjugate(lambda)/sqrt(tau))|. (33)

The square root is continued from tau>0. Both exponent real
coefficients are at least b/ sqrt(|tau|). At the horizontal axis the
two base exponentials in Q are those in (33). At the vertical axis
they exchange, by the exact branch identities

    lambda(i tau)^(-1/2)=conjugate(lambda)tau^(-1/2),
    conjugate(lambda)(-i tau)^(-1/2)=lambda tau^(-1/2).

Writing r=|tau|, on |n|<=M|epsilon|r^(-1)E(tau) the change in each
exponent has modulus at most C r^(-3/2)|n|=o(1), uniformly.
The full primitive bound (14) at the shifted endpoint, and direct
differentiation of (13), give

    |Q_j(tau,n)|<=C E(tau),
    |partial_n Q_j(tau,n)|<=C r^(-3/2)E(tau).             (34)

The m=0 derivative uses h'=lambda z^(-3/2)h/2; m>=1 derivatives
use H_m'=H_(m-1) or differentiate the displayed powers. Their entire
factorial sums satisfy (34). Applying the contraction again, now with
this sharp envelope, gives

    |g_j^+(tau)|<=C|epsilon|r^(-1)E(tau).                (35)

Its root is the previously specified branch, by uniqueness.

The unshifted vertical pairs (i tau,-i tau) have arguments in [0,pi]
and [-pi,0]; horizontal pairs (tau,tau) have both arguments in
[-pi/2,pi/2]. They are strictly inside their respective sectors.
Equations (35) and r^(-1)|g_j^+|=o(1) show that all points

    (s g_v^+(tau)+i tau,s g_v^+(tau)-i tau),
    (tau+i s g_h^+(tau),tau-i s g_h^+(tau)), |s|<=2,      (36)

are in (32) with gamma=delta/2 after one radius reduction. The same
holds for the negative physical segments

    (-r+i s g_h(-r),-r-i s g_h(-r)),
    (s g_v(-r)-ir,s g_v(-r)+ir), 0<=s<=1.                (37)

For (37) even (17) suffices for domain inclusion. A sharper estimate,
needed next, is obtained by repeating (34)–(35) there. Set

    E_+(r)=exp(-c/sqrt(r)), E_-(r)=exp(-b/sqrt(r)).

At either negative physical axis the two base exponential moduli are
E_-(r). On the disk |n|<=M|epsilon|r^(-1)E_-(r), the same exponent
shift bound is o(1), hence the same contraction proves

    |g_j(-r)|<=C|epsilon|r^(-1)E_-(r),
    |Q_j(-r,n)|<=C E_-(r),
    |partial_n Q_j(-r,n)|<=C r^(-3/2)E_-(r).             (38)

It selects the physical negative root, with its own branch conventions.
At positive real parameters E(r)=2E_+(r). In particular the final
negative estimate retains b; b_0 from (15) is not substituted for it.

At tau=ir the continued vertical axis point is (Z,Xi)=(-r,r).
The physical negative horizontal point is (-r,-r), with arguments
pi,-pi. Their values and their wall graphs are never identified.
Equations (3),(4),(24),(28),(30)–(38) finish the internal lemma and
the sharp known-field extension needed by the consumer.

## 6. Exact normal-coordinate identities and their complex quotients

Write mathcal V(x,y)=V(x+iy,x-iy) and use the corresponding notation
for Q and A when convenient. The real restriction is vtilde. Define
the positive complex traces, for |arg tau|<=pi/2,

    f_h^+(tau)=V(tau,tau),
    f_v^+(tau)=V(i tau,-i tau),
    Q_h^+(tau)=Q(tau,tau), Q_v^+(tau)=Q(i tau,-i tau).    (39)

Define separately f_h^-(r)=vtilde(-r,0), f_v^-(r)=vtilde(0,-r),
Q_h^-(r)=q(-r,0), Q_v^-(r)=q(0,-r), for real r>0. Superscripts
here label positive continuations and negative physical traces; they
are not algebraic signs in the characteristic coordinates.

For a physical horizontal parameter t!=0 and any of the fields f,
let

    N_h[f](t)=integral_0^1 partial_y f(t,s g_h(t))ds,
    N_v[f](t)=integral_0^1 partial_x f(s g_v(t),t)ds.     (40)

The extensions already proved make these entire physical segments
legitimate even when an axis point is outside the original half.
Since both u_epsilon and v vanish at the same wall endpoints,

    u_epsilon(t,0)=-g_h(t)N_h[u_epsilon](t),
    vtilde(t,0)=-g_h(t)N_h[vtilde](t),
    u_epsilon(0,t)=-g_v(t)N_v[u_epsilon](t),
    vtilde(0,t)=-g_v(t)N_v[vtilde](t).                   (41)

The axis values of u_epsilon are epsilon q. Eliminating g_j gives
the exact identities

    vtilde(t,0)=epsilon q(t,0)N_h[vtilde](t)/N_h[u_epsilon](t),
    vtilde(0,t)=epsilon q(0,t)N_v[vtilde](t)/N_v[u_epsilon](t).
                                                               (42)

No division by q or by g_j is made. The minus signs in both lines
of (41) cancel, including when t<0 and D(t) changes sign.
These are averages of physical coordinate-normal derivatives on the
short vertical or horizontal segments. At a real wall endpoint the
ratio of these coordinate derivatives equals the ratio of inward unit
normal derivatives: tangential differentiation gives f_x=-g_h' f_y
or f_y=-g_v' f_x, and the common factor sqrt(1+(g_j')^2) cancels.
The averages in (40) retain the full displacement, rather than
replacing them by either endpoint derivative.

For the positive branches replace t by tau and g_j by g_j^+ in (40),
using mathcal V and the full holomorphic u_epsilon. The products (36)
contain a complex neighborhood of every integration segment. The
averages are therefore holomorphic in tau on an open sector containing
the closed right half-disk, after decreasing sigma and the radius.
On positive real tau the actual zero wall belongs to the other fluid
half's interior, for small tau, and compatibility identifies its value
with the common field. Thus the endpoint zero identity is a true
identity for mathcal V there. The one-variable identity theorem
continues (41) throughout this parameter sector. The denominator
estimate below permits division and gives (42). On a slightly larger
sector than the closed right half-disk, the same estimate uses a
possibly smaller positive exponent coefficient b'; it still makes the
denominator nonzero. Thus the quotients are holomorphic on an open
neighborhood of the closed half-disk. This continues the full
identities, not a real-axis remainder bound; the sharp estimates below
on the closed half-disk keep the original b.

Here are quantitative bounds for the quotients on all these domains.
Use E_* equal to E(tau) on the positive complex branches and to
E_-(r) on the negative physical segments, with r=|tau| or |t|.
Constants can absorb the factor two on positive real axes. Set

    B_j=N_j[u_epsilon], C_j=N_j[vtilde],
    C_j^0=partial_n A at the corresponding axis point.

For the complex branches C_h^0=D(tau)R_h(tau) and
C_v^0=D(tau)R_v(tau); for negative physical t use these same exact
formulas with t=-r. Since the derivative of the sine product is
D(tau) cos(a n), (34),(35),(38) imply

    |B_j-D|<=C r|g_j|^2+C|epsilon|r^(-3/2)E_*
              <=C|epsilon|r^(-3/2)E_*,
    |B_j|>=c_k r/2.                                     (43)

The second inequality follows after shrinking the radius because
|epsilon|r^(-5/2)E_* tends uniformly to zero. In bounding the first
term in (43), r|g_j|^2<=C epsilon^2 r^(-1)E_*^2 is absorbed by
the displayed term, with ratio O(|epsilon|r^(1/2)E_*). No oscillatory
zero is excluded, and no real sign of a complex denominator is assumed.

The derivative bound (4) and the exact order-n analytic A give
on the same full segments

    |C_j-C_j^0|<=C r^N+C r^(n-2)|g_j|,
    |C_j^0|<=C r^(n-1), |R_j|<=C r^(n-2).                       (44)

For the first term integrate the first normal derivative of V-mathcal A;
for the displacement of A's normal derivative integrate its second
derivative, bounded by C r^(n-2) on the product domain. Thus (44) keeps
the unknown analytic and flat remainder without specifying its decay.

The exact algebraic subtraction, before any bound is applied, is

    C_j/B_j-R_j=[C_j-C_j^0-R_j(B_j-D)]/B_j.

Using (35),(38),(43),(44) gives

    |C_j/B_j-R_j|
       <=C r^(N-1)+C r^(n-3)|g_j|+C|epsilon|r^(n-9/2)E_*
       <=C r^(N-1)+C|epsilon|r^(n-9/2)E_*.                   (45)

Multiplying (45) by the known epsilon Q axis value in (42), which
is bounded by C|epsilon|E_*, now yields exact trace decompositions

    f_h^+(tau)=epsilon R_h(tau)Q_h^+(tau)+e_h^+(tau),
    f_v^+(tau)=epsilon R_v(tau)Q_v^+(tau)+e_v^+(tau),
    f_h^-(r)=epsilon R_h(-r)Q_h^-(r)+e_h^-(r),
    f_v^-(r)=epsilon R_v(-r)Q_v^-(r)+e_v^-(r),            (46)

where the positive errors are holomorphic on that parameter sector and

    |e_j^+(tau)|<=C[|epsilon|r^(N-1) E(tau)
                         +epsilon^2 r^(n-9/2)E(tau)^2],
    |e_j^-(r)|<=C[|epsilon|r^(N-1) E_-(r)
                         +epsilon^2 r^(n-9/2)E_-(r)^2]. (47)

All constants are independent of r. The powers are r^(N-1) for
the unknown remainder and r^(n-9/2) for the nonlinear second-exponential
term. The latter power comes from the known q normal derivative in
the denominator. The numerator displacement alone is only
O(epsilon^2 r^(n-4)E_*^2) in the trace and is included in (47).

Equations (46),(47) were proved throughout the complex domain before
any rotation. In particular they have not been inferred by continuing
an inequality known only on positive real tau.

## 7. Weighted bounds for the complete transforms and rotations

We prove an elementary bound strong enough for every transform in the
remaining argument. Let tau=r exp(i theta) lie in the closed right
half-disk, and let mathcal E(tau) be E(tau) from (33), or one of the
single positive envelopes E_+,E_- on its corresponding radial parameter.
Every exponent has real coefficient at least b. Hence for 0<t<=1,

    mathcal E(t tau)<=mathcal E(tau)
         exp[-b(t^(-1/2)-1)/sqrt(r)].                    (48)

Fix p real and q_0=1 or 2. For sufficiently small r depending on
p,q_0,b,

    t^p exp[-q_0 b(t^(-1/2)-1)/sqrt(r)]
       <=exp[-q_0 b(t^(-1/2)-1)/(2sqrt(r))].             (49)

If p>=0 this follows directly. If p<0 put u=t^(-1/2)>=1;
t^p=u^(-2p), log u<=u-1, and require
q_0 b/(2sqrt(r))>=-2p. Also t^(-1/2)-1>=(1-t)/2. Therefore

    integral_0^1(1-t)^(m-1)t^p mathcal E(t tau)^(q_0)dt
       <=(m-1)![4sqrt(r)/(q_0 b)]^m mathcal E(tau)^(q_0).
                                                               (50)

The bound also holds with the extra t^(m-1) factor of S_eta.
Consequently, if |e(tau)|<=C r^p mathcal E(tau)^(q_0), summing
the ENTIRE series gives, for eta=K or -K,

    |(T_eta-I)e|+|(S_eta-I)e|
       <=2C r^p mathcal E(tau)^(q_0)
                     [exp(4|eta|r^(5/2)/(q_0 b))-1]
       <=C' r^(p+5/2) mathcal E(tau)^(q_0).             (51)

The same argument applies directly to complex tau: each tau^(2m)
has modulus r^(2m). In particular T_eta and S_eta preserve the
original weighted power, without reducing b. A fixed number of
such compositions preserves the bound, and multiplication by any of
R_h,R_v or their i-rotates increases the power by n-2. This includes
p=0 for the known exponentials and (p,q_0)=(N-1,1),(n-9/2,2) for (47).

For a sum of the two bounds in (47), apply (50) to each envelope
bound and add. This does not require an analytic decomposition of the
error into two summands. Thus both S_K e_j^+ and S_K e_j^- retain
the entire bound (47); the corrections S_K-I gain r^(5/2).
This explicitly controls the transform applied to the unknown errors.

For any of these holomorphic traces, the complete integral formulas
also give exact rotations

    (T_K f)(ir)=T_(-K)[f(i .)](r),
    (S_K f)(ir)=S_(-K)[f(i .)](r).                       (52)

They follow by substituting ir in every power and keeping the same
radial t integral. Local normal convergence on the parameter sector
and the endpoint bounds (48)–(50) justify all operations. At tau=ir,

    E(ir)=E_+(r)+E_-(r)<=2E_-(r).                       (53)

Combining (47),(51)–(53), with the already proved bounds along the
entire imaginary ray, gives

    |S_(-K)[e_j^+(i .)](r)|+|S_K e_j^-(r)|
       <=C[|epsilon|r^(N-1) E_-(r)
                     +epsilon^2 r^(n-9/2)E_-(r)^2].      (54)

The same holds for S_K e_j^+(r). Thus no real-ray exponential
estimate has been rotated without a holomorphic-domain bound.

## 8. Exact compatibility from the actual common potential

Let p_h(tau)=S_K f_h^+(tau), p_v(tau)=S_K f_v^+(tau), using the
holomorphic radial formula. Since the characteristic products in (39)
are tau^2, (31) and the COMPLETE complex-ray inverse (28) give

    p_h(tau)=[F(tau)+F^*(tau)]/2,
    p_v(tau)=[F(i tau)+F^*(-i tau)]/2.                   (55)

These identities retain every homogeneous harmonic contribution. They
are not consequences of finite jets. For real r>0, the physical
traces of H=S_K vtilde are S_K f_h^+(r), S_K f_h^-(r),
S_K f_v^+(r), S_K f_v^-(r) on the four rays. Taking the real parts
of (55) at tau=ir proves EXACTLY

    S_K f_h^+(r)+S_K f_h^-(r)=2 Re p_v(ir),
    S_K f_v^+(r)+S_K f_v^-(r)=2 Re p_h(ir).              (56)

Indeed, 2Re p_v(ir)=Re F(-r)+Re F(r); the first term has
argument pi. For the second identity,
2Re p_h(ir)=Re F(ir)+Re F(-ir). The starred terms supply the
conjugate evaluations in their own sectors. This also explains why
(-r,r) in (55) has not been equated to (-r,-r): the former produces
a sum of two physical values after taking a real part.

There is just one F, constructed from the field on the full original
overlap and the glued collars. The negative physical traces in (56)
come from (37), and both positive traces from the actual other fluid
half. Thus (56) deduces the four-ray compatibility of this actual v;
it does not assume the desired compatibility for independently chosen
sector fields. The analytic component F_A is present in (55). Its
axis values contribute zero because A and S_K A vanish on the full
axes; the equality (56) itself already includes that cancellation.
An additional flat homogeneous component is likewise present and is
controlled through (45)–(54), rather than discarded.

## 9. Complete general-order defects and the fixed-epsilon contradiction

For r>0 set

    nu=exp(-3i*pi/8)=b-ic, F_d(r)=exp(-d/sqrt(r)),
    G(r)=Re F_lambda(r)+Re F_nu(r),
    C_eta[R]=S_eta composed with multiplication by R composed with T_eta,
    (R_j)_i(r)=R_j(ir).                                  (57)

The full series (13), with its prescribed continuous branches, gives

    Q_h^+(tau)=Q_v^+(tau)
             =T_K[(F_lambda+F_conjugate(lambda))/2](tau),
    Q_h^-(r)=Q_v^-(r)=T_K Re F_nu(r).                    (58)

On each physical axis Z Xi=r^2. At the negative horizontal axis
the arguments of (Z,Xi) are (pi,-pi), and at the negative vertical
axis they are (-pi/2,pi/2); these produce nu and its conjugate.
The positive characteristic pairs are (tau,tau) and (i tau,-i tau).
Their continuation to tau=ir remains distinct from the negative
physical pairs. Formula (58) is also consistent with native483's
exact physical-axis identities.

Since each R_j is real and even, R_j(ir) is real for real r. The
branch identities

    F_lambda(ir)=F_conjugate(lambda)(r),
    F_conjugate(lambda)(ir)=F_nu(r)

together with the entire rotations (52) give

    2Re S_K[R_j Q_j^+](ir)
                       =C_(-K)[(R_j)_i]G(r).           (59)

The sum of the positive and negative same-axis reference terms,
after S_K, is C_K[R_j]G, since R_j(-r)=R_j(r).
Substitute the four actual trace decompositions (46) into the
two actual common-potential identities (56). We obtain exactly

    0=epsilon D_h^A(r)+mathfrak e_h(r),
    0=epsilon D_v^A(r)+mathfrak e_v(r),                  (60)

where

    D_h^A={C_K[R_h]-C_(-K)[(R_v)_i]}G,
    D_v^A={C_K[R_v]-C_(-K)[(R_h)_i]}G,                  (61)
    mathfrak e_h=S_K e_h^+ + S_K e_h^-
                             -2Re S_(-K)[e_v^+(i .)],
    mathfrak e_v=S_K e_v^+ + S_K e_v^-
                             -2Re S_(-K)[e_h^+(i .)]. (62)

All quantities in (62) are evaluated at real r>0. From (47),(51)–(54),

    |mathfrak e_j(r)|<=C[|epsilon|r^(N-1)E_-(r)
                    +epsilon^2 r^(n-9/2)E_-(r)^2].    (63)

We now estimate the full defects for arbitrary n; no order-four
defect is used as a premise. Let d be any of lambda, conjugate(lambda),
nu, conjugate(nu), and put E_d=exp(-Re(d)/sqrt(r)). Estimate (51)
with p=0 gives |T_eta F_d-F_d|<=C r^(5/2)E_d, eta=+K or -K.
For any of the four reference multipliers R, |R(tr)|<=C(tr)^(n-2)
on the full radial interval, including the i-rotated multipliers.
Thus |R T_eta F_d|<=C r^(n-2)E_d. Applying (51) with p=n-2
to the outer S_eta-I and bounding R(T_eta-I)F_d gives

    C_eta[R]F_d=R F_d+O(r^(n+1/2)E_d).                 (64a)

This accounts for both full infinite series and their composition.
Equivalently C_eta[R]-M_R=S_eta(M_R T_eta-T_eta M_R);
the same bound controls this complete conjugation commutator.
No oscillating real part is divided out.

Combining (64a) with (12b) and taking real parts yields

    D_h^A=gamma_n L r^n G+O(r^(n+1/2)E_-),
    D_v^A=sigma_n gamma_n L r^n G
                              +O(r^(n+1/2)E_-).       (64b)

The O(r^(n+2)) multiplier remainders are smaller than the displayed
error. Set r_ell=(c/(2*pi*ell))^2 for positive integers ell.
Then cos(c/sqrt(r_ell))=1, c>b, and

    G(r_ell)/E_-(r_ell)
             =1+O(exp(-(c-b)/sqrt(r_ell))) -> 1.

Consequently

    D_h^A(r_ell)/[r_ell^n E_-(r_ell)] -> gamma_n L,
    D_v^A(r_ell)/[r_ell^n E_-(r_ell)]
                                   -> sigma_n gamma_n L. (65)

For every n=2m>=4, both limits are nonzero since k>0 and L!=0.
At the fixed nonzero epsilon under consideration, N=n+2 gives

    |mathfrak e_j(r_ell)|/[|epsilon|r_ell^n E_-(r_ell)]
       <=C[r_ell+|epsilon|r_ell^(-9/2)E_-(r_ell)] ->0.  (66)

Divide (60) by the signed epsilon r_ell^n E_-(r_ell).
Equations (65),(66) contradict both identities. This excludes every
finite leading order n>=4 for a pair satisfying the actual complete
two-wall problem. Constants and smaller radii may depend on n and
on the given field; no uniform bound over all orders has been used.
Both entire defects were derived for the same field, although either
nonzero limit suffices for the contradiction.

## 10. Internal historical proof: one-sided smooth Dirichlet finite order

Here is the precise statement needed to exclude an all-jets-flat
remainder. Let w be a nonzero real solution of (Delta+k^2)w=0 in a
connected planar open domain. Near a boundary point the domain is one
side of a C-infinity graph, w is smooth to that entire local graph,
and w=0 there. Then at that point w has at least one finite-order
nonzero derivative. No analytic wall, sign, global scattering input,
uniform order bound, or simple spectral assumption is required.

The source is the complete R001 C proof
research/CB2D_UNIQUENESS/rounds/R001/results/math/C/BOUNDARY_ORDER_AND_TRANSFER.md
at fixed commit ce7d35d53c1c7ead4963a728ad03423a3107dbb8 of this
project's supplied materials/rethlas-history-20261021/repository.git.
Its entire 91-line supplied R017 copy has SHA256
d64cb362dcdfa74ddf74120229916edd58dd3ffbe8c8a6746b6e1f5ee218926e.
Both original FIRST_REPORT reviews explicitly reconstruct this
shifted-center proof in S1, independently of their alternative
conformal/Carleman route. Their exact bindings are in Section 12.
We adopt the proof below inside this unit. Its historical confidence
is retained, but it is not mislabelled as a native predecessor.

First prove the harmonic version in dimension d>=2. Put the graph
point at zero, rotate its tangent plane to x_d=0, and write the local
side as O={x_d>f(x')}, with f(0)=Df(0)=0 and ||D^2 f||<=M.
Let v be harmonic, smooth to this graph, zero on it, and nonzero on
every nonempty interior open set. For centers y and balls inside the
graph chart put X=x-y, omega=s^2-|X|^2, and define

    H_y(s)=integral_(O intersect B_s(y)) v^2 omega,
    I_y(s)=integral_(O intersect B_s(y)) |grad v|^2 omega^2,
    J_y(s)=integral_(O intersect B_s(y)) (X dot grad v)^2 omega.

H_y>0 whenever the ball meets the fluid in an open set.
Integration of div(v grad v omega^2) gives
I_y=4 integral v(X dot grad v)omega. Integration of
div(X v^2 omega), followed by differentiation in s, gives

    s H_y'=(d+2)H_y+I_y/2.                              (67)

Both boundary terms vanish: v=0 on the graph and omega=0 on the
sphere. The Rellich vector
R=|grad v|^2 X-2(X dot grad v)grad v satisfies
div R=(d-2)|grad v|^2.
On the graph grad v=(partial_nu v)nu for the outward fluid normal nu,
so R dot nu=-(X dot nu)|grad v|^2.
Integrating div(omega^2 R) and using
grad(omega^2)=-4omega X gives

    s I_y'=(d+2)I_y+8J_y+B_y,
    B_y=integral_(partial O intersect B_s(y))
                  (X dot nu)|grad v|^2 omega^2.         (68)

This shows the positive sign of B_y explicitly. The formulas hold
at regular transverse radii and extend in the absolutely continuous
sense; all weights vanish on the sphere. If X dot nu>=0 on the
graph portion, then Cauchy–Schwarz gives I_y^2<=16 H_y J_y.
For N_y=I_y/H_y, (67),(68) yield

    N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0.

Thus log H_y is convex as a function of log s. In particular,
for 0<s_1<s_2<s_3 in this range,

    log(H_y(s_2)/H_y(s_1))
       <=[log(s_2/s_1)/log(s_3/s_2)]
                           log(H_y(s_3)/H_y(s_2)).      (69)

To achieve the boundary sign without assuming the original domain
star-shaped, choose A_0>M+1, a_r=A_0 r^2, and y=a_r e_d.
On a graph point |x|<=r,

    (x-y) dot nu
       =[x' dot Df(x')-f(x')+a_r]/sqrt(1+|Df(x')|^2)>=0,

because |x' dot Df(x')-f(x')|<=M|x'|^2/2.
For small r, y is inside O and B_(r-a_r)(y) is contained in B_r(0).
Hence the sign holds for every s<=r-a_r.

Define the fixed-center weighted mass

    G_0(r)=integral_(O intersect B_r(0)) v^2(r^2-|x|^2).

For centers distance a_r apart, the pointwise positive-part comparison

    (s^2-|x-y|^2)_+ <= ((s+a_r)^2-|x|^2)_+

follows by writing x=y+u when |u|<=s; the reverse comparison with
centers interchanged also holds. Choose

    s_1=r/4-a_r, s_2=r/2+a_r, s_3=r-a_r.

For small r these are positive and increasing. The comparisons give
H_y(s_1)<=G_0(r/4), H_y(s_2)>=G_0(r/2), H_y(s_3)<=G_0(r).
Using (69) gives

    log(G_0(r/2)/G_0(r/4))
       <=Lambda(A_0 r) log(G_0(r)/G_0(r/2)),             (70)
    Lambda(e)=log[(1/2+e)/(1/4-e)]/
                                  log[(1-e)/(1/2+e)].

Lambda is smooth near zero with Lambda(0)=1, so
0<Lambda(e)<=1+C e for small e>=0.
Let r_j=2^(-j)r_0 and F_j=log(G_0(r_j)/G_0(r_(j+1)))>=0.
Then (70) implies

    F_(j+1)<= (1+C A_0 r_j)F_j,
    F_j<=F_0 exp(C A_0 sum_(h>=0)r_h)
         <=F_0 exp(2C A_0 r_0)=C_0.

Thus G_0(r_j)>=G_0(r_0)exp(-j C_0). Monotonicity of G_0 and
dyadic interpolation give G_0(r)>=c_0 r^beta for some c_0>0 and
finite beta. If all jets of v at zero vanish, finite Taylor estimates
from its smooth one-sided extension give |v(x)|<=C_N|x|^N for
each integer N. Then G_0(r)<=C_N' r^(2N+d+2), contradicting this
lower bound for large N. This proves the harmonic boundary assertion.

For the planar Helmholtz w use the auxiliary lift

    v(x_1,x_2,t)=exp(kt)w(x_1,x_2).

It is harmonic in three dimensions, since the t second derivative
cancels Delta_x w=-k^2 w. The graph for w, after the indicated
rotation, becomes a three-dimensional graph independent of t, with
the same local Hessian bound and zero Dirichlet trace. Infinite
flatness of w implies infinite flatness of v at t=0.
Interior harmonic analyticity makes a nonzero v nonzero on every
open subset of a connected local fluid chart. In the original
connected domain w cannot vanish on a nonempty interior open set:
the same harmonic lift gives interior analyticity of w, and ordinary
analytic continuation along a path proves this unique continuation.
The harmonic boundary conclusion in dimension d=3 applies and proves
the stated one-sided Helmholtz finite-order theorem.

The lift is an auxiliary analytic argument, not three-dimensional
physical scattering or a dimension-transferred fact. An arbitrary
smooth extension across the graph is used solely for jets and Taylor
remainders, never as a Helmholtz solution in the opposite side.

## 11. The order-two resonance and proof of the theorem

The zero pair is alpha=0. Suppose the common pair is nonzero on
Omega. It is nonzero on each of H_h and H_v: if one restriction
were identically zero, the entire actual open overlap and unique
continuation in the other connected half would force both zero.

Apply Section 10 to v_h at zero, an ordinary smooth point of the
complete graph y=g_h(x). This is not an application at the reentrant
vertex of Omega. It supplies a finite nonzero jet for v_h and hence
for the common field. Section 2's recurrence forces the leading
degree to be even and at least two. Sections 2–9 exclude every even
degree at least four, leaving only n=2.

At n=2 the unique double-odd harmonic leading polynomial is a^2 L xy.
The zero defect at this order has an exact existing realization:
for u_0=sin(ax)sin(ay), both reference quotients are exactly 1, so

    C_K[1]=S_K T_K=I=C_(-K)[1].

Both complete reference defects vanish identically. The actual
u_epsilon itself satisfies all wall, PDE, smoothness and overlap
requirements, and has J_2 u_epsilon=a^2 xy because q is flat.
Thus define the single real constant

    alpha=partial_xy v(0)/a^2

and subtract it on both original half-domains:

    w_h=v_h-alpha u_epsilon, w_v=v_v-alpha u_epsilon.    (71)

The same constant is forced by overlap equality of the jets. Each
difference solves the same linear PDE, is smooth to its entire same
wall and zero there, and the differences agree on the entire actual
open overlap. Their common order-two jet is zero, and the recurrence
from Section 2 still applies.

We distinguish all three possibilities explicitly.

1. If the difference is identically zero in a neighborhood of zero
in the two half-domains, unique continuation separately in the actual
connected H_h,H_v gives w_h=w_v=0 on their full truncations.

2. If the difference has a finite nonzero vertex jet, its first
degree is an even n>=4, since (71) cancels degree two. The complete
fixed-epsilon contradiction of Sections 2–9 applies to that actual
difference and excludes it.

3. If the difference is nonzero but all its vertex jets vanish, then
open-overlap unique continuation ensures it is nonzero in each
half-domain. Section 10 applies to w_h at the same ordinary smooth
wall point and contradicts its infinite flatness.

These cases also cover a difference vanishing on one half, which by
the actual overlap belongs to case 1. In particular equality of jets
has never been used as a substitute for equality of fields. We
conclude v_h=alpha u_epsilon and v_v=alpha u_epsilon throughout their
original connected domains, as claimed. Since a^2xy is a nonzero
leading term of u_epsilon, these multiples form exactly one real
dimension and alpha is unique.

## 12. Dependency, external sources, review bindings, and scope

The only native predecessor is fact_id 483bc1bc498ca747. Its exact
family, smooth complete flat walls, and simultaneous chart are used.
Its accepted order-four reference calculation is only a consistency
check. Neither isolated nonzero epsilon exclusion, arbitrary order,
nor one-dimensionality is attributed to that fact.

The complete fixed-epsilon source GM01a2d0e283e483a4 is an AUTHOR
proof_attempt, not a fact. Its 915-line evidence was recovered directly
through gm_get, saved locally, and read in full. Its exact SHA256 is
5b8d11d318ecd446b3b509ce1feb13d5b2bd247e906fab28fe9901057fb6b2d0.
Sections 3–8 here adopt its full argument internally with finite N.
Its 210-line self-audit was read via the shared report's exact
embedding, rather than accessing a worker's private directory.
The 258-line fixed-epsilon whole audit and the 395-line finite-order
scope note are ADVICE only. The original 752-line collar manuscript
is not separately cited as a fact or claimed newly reread: its full
carrying mechanism is present in the adopted 915-line proof.

The external analytic estimate is (21), from:
Martin Costabel, Monique Dauge, Serge Nicaise,
Corner Singularities and Analytic Regularity for Linear Elliptic
Systems. Part I: Smooth domains, hal-00453934v2, 8 February 2010,
Theorem 2.7.1(i), equation (2.68), with the carrying proof in
Sections 2.4–2.7 and the constant dependence in Remark 2.6.8.
Primary source:
https://dauge.pages.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf .
The exact public PDF was downloaded in this round; SHA256:
56b1b579f7f0ae055ba8366da69307f461e37a0e20faf5c30d336df6ebbc9a38.
Its single text extraction has SHA256
373f20ad9212dc622f850467e1b0957f79dd5a66e4a476ebcb820e5aa3f746e9.
The boundary system here is scalar: L=L_r, no order-one boundary
operator T, and D is the identity trace at nu=0. It is elliptic with
covering Dirichlet condition. Section 3 checks its complete scaled
coefficients, nonzero trace lift, uniform low-order estimate,
analytic moduli, inverse normal coefficient, and fixed nested boxes.
The theorem is applied at nonzero wall parameters, not at the vertex.
The whole proof Sections 2.4–2.7 was read to check this uniformity.

The same authors' published finite estimate is Proposition 2.1 of
Analytic Regularity for Linear Elliptic Systems in Polygons and
Polyhedra, arXiv:1002.1772v3, M3AS 22 (2012), 1250015,
DOI 10.1142/S0218202512500157. Its complete local statement and
definitions were read from the shared exact PDF text; its proof
expressly refers to Part I. The public arXiv record identifies v3
as 28 October 2011, the latest listed revision. The shared PDF's
typeset 2018 date does not establish a separate arXiv revision.
No polygon/polyhedron conclusion is imported. A targeted Matlas
query returned unrelated statements, none used; the assigned exact
primary sources were then checked. The project's do-not-cite list
contains no restriction on this estimate.

Historical one-sided finite order is adopted by the complete internal
proof in Section 10, with the exact source identified there. In the
same fixed R001 commit, the two actual review objects are:

* research/CB2D_UNIQUENESS/rounds/R001/results/reviews/pde_review/FIRST_REPORT.md,
  SHA256 431b211dac8f00626bc6138f39893b96f995bbd1d3bcea0274f9878b3eacc6b8;
  Section 3 S1, including its explicit C033 frequency reconstruction.
* research/CB2D_UNIQUENESS/rounds/R001/results/reviews/physics_review/FIRST_REPORT.md,
  SHA256 e2a81cd53aeecf9804283681c7aa6e0548f6642600d371c4e91efb6502875eb0;
  Section 3 S1, explicitly checking the same sign, shifted center,
  dyadic product, and planar-to-harmonic dimension-three lift.

Both bind the reviewed packet manifest
57a232bce0522c6910bd846c6271537bf2cf5fb16200439c013b685927bd2ee7
and report no substantive mathematical error within S1's stated
scope. Their status is scoped independent historical audit, not a
new native verdict or a whole original-problem proof. This round read
their framing, relevant source bindings and entire S1 reconstructions;
it does not claim to have newly audited all S2–S7. The R001 proof is
self-contained for the step actually used. No broad boundary-order
literature search or unexamined spectral theorem replaces it.

The historical Vekua technique is attributable to Andrea Moiola,
Ralf Hiptmair, Ilaria Perugia, Vekua theory for the Helmholtz operator,
ZAMP 62 (2011), 779–807, DOI 10.1007/s00033-011-0142-3.
No theorem from that paper is an additional black-box premise here:
(24)–(31) prove the complete inverse, harmonic reduction, endpoint
normalization, and independent-characteristic representation.
Its interior-basepoint hypothesis is not transferred to our vertex.

This local theorem, if accepted, covers this exact sine-product plus
specified nonanalytic Vekua perturbation family only. It does not
classify arbitrary real phases, crossing angles, nonflat wall jets,
or other flat exponent branches. No original pair of connected smooth
obstacles is proved to induce these local hypotheses. Strictly nested
pairs need not have such a crossing, and equality of full far fields
does not identify every hidden common-fluid component. The original
fixed k,d, coefficient-one plane wave and complete complex far-field
problem remains open here.

R001–R017 retain their precise positive conclusions. R010's finite
lifting mechanism is consistent with our direct lifting calculation;
its fifth-order wall-geometry restrictions are not invoked.
R013 requires genuine open-germ equality and is not used to infer
equality from jets. C093–C095's general local analytic-input inverse,
same-plane finite actual far-material illumination, and joint
self-consistency/degree closure are not refuted by a special
nonanalytic vertex obstruction. No three-dimensional physical fact
has been imported. The C-side constructions and global U routes
remain separate.

The candidate is one complete author unit awaiting independent whole
review and a later separately authorized native gate. No fact was
submitted or written in this assignment.
