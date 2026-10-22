# Fixed nonzero epsilon: complete two-wall order-four obstruction

Worker max3, sff2d-connected, 2026-10-22 UTC.
AUTHOR THEOREM AND COMPLETE PROOF CANDIDATE — UNVERIFIED.
No fact_submit is authorized in this round. The sole native predecessor is
fact_id 483bc1bc498ca747, used only in its accepted scope below.

## 1. Definitions, internal interface, and theorem

Fix k>0 and put a=k/sqrt(2), K=k^2/4, lambda=exp(i*pi/8),
c=cos(pi/8), and b=sin(pi/8). For z=x+iy use the continuous argument

    -9*pi/16 < arg z < 17*pi/16.

On this sector define, with radial improper integrals from zero,

    h(z)=exp(-lambda/sqrt(z)), H_0=h,
    H_m(z)=1/(m-1)! integral_0^z (z-t)^(m-1)h(t)dt, m>=1,
    W(Z,Xi)=sum_(m>=0) (-K)^m Xi^m H_m(Z)/m!,
    q(x,y)=Re W(x+iy,x-iy),
    u_epsilon(x,y)=sin(ax)sin(ay)+epsilon q(x,y).             (1)

Here Z and Xi denote independent complex characteristic coordinates when
they are not on the physical slice Xi=conjugate(Z). All series in this
proof are complete convergent series. Extend the physical fields at zero
by their smooth limits. Let B_R be the real disk of radius R about zero.

Use the sufficiently small constants R_0,epsilon_* and the two complete
zero walls supplied by fact_id 483bc1bc498ca747. For real
|epsilon|<epsilon_* write these walls as y=g_h(x), x=g_v(y), including
both signs of each parameter and their common vertex. For 0<R<R_0 put

    H_h=B_R intersect {y>g_h(x)},
    H_v=B_R intersect {x>g_v(y)}, Omega=H_h union H_v.          (2)

Smoothness on a closed fluid half means local C-infinity smoothness up
to its whole wall and vertex on each smaller truncation. No condition is
imposed at the artificial outer circle. A compatible pair v_h,v_v agrees
on the entire actual open overlap H_h intersect H_v. It defines one real
field v on Omega and common one-sided derivatives at zero. Exact vertex
order four means all these derivatives of total order less than four
vanish and at least one derivative of order four is nonzero.

The following internal extension lemma is proved in Sections 3–5, before
the main theorem is proved. If a real analytic axis-zero Helmholtz field
A has J_10 A=J_10 v, and v vanishes on the two external negative wall
halves, then v extends as one physical Helmholtz field vtilde to

    S_delta={0<|z|<R': -pi/2-delta<arg z<pi+delta},
    0<delta<pi/16,                                        (3)

with |D^alpha(vtilde-A)|<=C|z|^(11-|alpha|), |alpha|<=2.
The complete radial inverse yields one holomorphic harmonic potential F
on S_delta and one holomorphic Helmholtz complexification V on
S_delta times S_delta^*, where the star denotes complex conjugation of
the sector. If mathcal A is the complexification of A, then on balanced
product sets with |Z|,|Xi| comparable to r and fixed angular margins,

    |partial_Z^p partial_Xi^q(V-mathcal A)|<=C r^(11-p-q),
    p+q<=2.                                               (4)

This includes the complete short wall segments specified below. The
lemma is part of this proof, not an unaccepted predecessor.

Theorem. After decreasing epsilon_* if needed, for each fixed real
epsilon with 0<|epsilon|<epsilon_* there is no real compatible pair
v_h,v_v, smooth on the full closed halves (2), satisfying

    (Delta+k^2)v_j=0 on H_j,
    v_h(t,g_h(t))=0 and v_v(g_v(t),t)=0

on both complete walls, and having exact vertex order four.

All radii and estimates used for a hypothetical v may depend on that v
and on the fixed epsilon. No differentiability in epsilon, uniform
epsilon limit, convergent infinite vertex jet, or full-disk continuation
of v is assumed. The theorem concerns exactly (1) and exactly the two
complete fluid halves. It is neither general QCE nor a scattering or
original far-field uniqueness theorem.

## 2. Finite jets and an exact analytic reference

Assume a v as in the theorem exists. Compatibility and smoothness give
common derivatives by taking limits through the open overlap. Since the
wall displacements are flat, differentiating either wall identity at
zero gives v_(i,0)=v_(0,j)=0 for every i,j>=0, where
v_(i,j)=partial_x^i partial_y^j v(0). The physical equation, differentiated
in either fluid interior and continued to the vertex, gives

    v_(i,j+2)=-v_(i+2,j)-k^2 v_(i,j).                       (5)

Iterating from j=0 kills every coefficient with even j. Iterating the
same equation with x and y exchanged kills every coefficient with even
i. In particular each homogeneous Taylor polynomial P_n of v is odd in
both coordinates. For n<=8, (5) says

    Delta P_(n+2)=-k^2 P_n.                                (6)

Only derivatives of order at most ten are needed in (6).

Here is an exact finite-dimensional construction of A. For a homogeneous
harmonic polynomial B_n of degree n define

    L_k B_n = B_n sum_(m>=0)
                     (-K)^m n! (x^2+y^2)^m/[m!(n+m)!].     (7)

The series is entire in complex x,y and has leading term B_n. The
identity Delta[(x^2+y^2)^m B_n]=4m(n+m)(x^2+y^2)^(m-1)B_n
proves (Delta+k^2)L_k B_n=0 by cancellation of adjacent coefficients.
The lift preserves reality and oddness in each coordinate. It is also
the complete radial T_K applied to B_n, by the beta integral.

Starting at n=0 and ending at n=10, suppose the sum of earlier lifts
matches P_j for j<n. Let B_n be P_n minus the degree-n part of that sum.
Equation (6) and the exact PDE for the earlier sum imply Delta B_n=0;
for n=0,1 harmonicity is automatic. Oddness is preserved at each step.
Add L_k B_n. This finite induction produces

    A=sum_(n=0)^10 L_k B_n,
    (Delta+k^2)A=0, A(x,0)=A(0,y)=0, J_10 A=J_10 v.       (8)

The only possibly nonzero B_n are n=4,6,8,10. In particular A has exact
order four. Its fourth homogeneous term is a nonzero odd-odd harmonic
quartic, hence

    A_4=a^2 L xy(x^2-y^2),
    L=partial_x^3 partial_y v(0)/(6a^2) !=0.               (9)

For example, harmonicity of alpha*x^3*y+beta*x*y^3 forces beta=-alpha;
this explicitly establishes the one-dimensional quartic assertion.

Smooth extensions across each smooth wall are used only for Taylor's
formula, giving on the original closed halves

    |D^alpha(v-A)|<=C r^(11-|alpha|), |alpha|<=2.           (10)

They are not treated as PDE extensions. No infinite Taylor series is
used. Apply the analytic-reference part of fact_id 483bc1bc498ca747 to
this particular exact A. The removable analytic quotients

    D(t)=a sin(at),
    R_h(t)=A_y(t,0)/D(t), R_v(t)=A_x(0,t)/D(t)            (11)

are even, real analytic, and have the accepted expansions

    R_h(t)=L t^2+M_h t^4+O(t^6),
    R_v(t)=-L t^2+M_v t^4+O(t^6),
    M_h-M_v=k^2 L/15.                                    (12)

Only these accepted statements and the exact reference defects in
Section 9 below are taken from that fact. Its no-C1-branch conclusion
is not used to infer the present theorem.

## 3. Internal collar lemma: geometry, boundary estimates, and gluing

This section and Sections 4–5 independently adopt the entire mathematical
collar argument of AUTHOR GM895a4abaea6c561d. Its fixed 752-line source is
workers/max/drafts/U1_external_collars/author_theorem.md, SHA256
fe3166ecc2cc74fa8f5fa39be853695691b43f10681dec54162b8225032d0980.
It is not cited as a fact. All carrying steps are given here, including
the nonzero boundary trace, the full operator, the endpoint inverse, and
the common potential. The independent 183-line audit is advice only.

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

The chain rule and (10) yield ||Y_r||_(H^1)<=M r^11 on a fixed
half-box. The forcing satisfies

    ||D^alpha f_r||_2<=M r^11 B^(|alpha|+1)|alpha|!        (20)

there, with B independent of r. The exponential in (17) absorbs
r^11 once; its factorial modulus absorbs the two extra derivatives.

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

    sup |D^alpha W_r|<=M_1 r^11 B_1^(|alpha|+1)|alpha|!.  (22)

The polynomial factors from adding two derivatives are absorbed in
B_1. Taylor's series at (0,0) converges in a fixed complex bidisk of
radius 4rho. Taylor's remainder formula on the upper real half-box
identifies the series with W_r. It satisfies L_r W_r=0 throughout its
extension by the identity theorem. Returning to physical coordinates
gives one genuine Euclidean Helmholtz extension on

    |x-t_0|<rho r, |y-g_h(x)|<rho r,
    |D^alpha w_ext|<=C r^(11-|alpha|), |alpha|<=2.         (23)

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
|D^alpha d|<=C r^(11-|alpha|): if beta derivatives fall on r^(2m),
the others bring t^(|alpha|-|beta|), which multiplies the corresponding
remainder bound to give exactly t^11. The remaining powers are
r^(11+2m-|alpha|), and the coefficients grow at most quadratically in
m and are absorbed by the factorial series.

The sector is simply connected. The holomorphic function d_x-i d_y
has a primitive. Its radial limits at zero exist and agree between
angles because its integral on a radius-r angular arc is O(r^11).
Normalize that primitive G_0 to have limit zero and real part d. Then

    G_0(z)=integral_0^1 [d_x(tz)-i d_y(tz)]z dt,
    |G_0^(j)(z)|<=C r^(11-j), j=0,1,2.                  (30)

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
C r^11[1+sum_(m>=1)(4|K|r^2)^m/(m!(m-1)!)]. Slightly larger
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

The derivative bound (4) and the exact order-four analytic A give
on the same full segments

    |C_j-C_j^0|<=C r^10+C r^2|g_j|,
    |C_j^0|<=C r^3, |R_j|<=C r^2.                       (44)

For the first term integrate the first normal derivative of V-mathcal A;
for the displacement of A's normal derivative integrate its second
derivative, bounded by C r^2 on the product domain. Thus (44) keeps
the unknown analytic and flat remainder without specifying its decay.

The exact algebraic subtraction, before any bound is applied, is

    C_j/B_j-R_j=[C_j-C_j^0-R_j(B_j-D)]/B_j.

Using (35),(38),(43),(44) gives

    |C_j/B_j-R_j|
       <=C r^9+C r|g_j|+C|epsilon|r^(-1/2)E_*
       <=C r^9+C|epsilon|r^(-1/2)E_*.                   (45)

Multiplying (45) by the known epsilon Q axis value in (42), which
is bounded by C|epsilon|E_*, now yields exact trace decompositions

    f_h^+(tau)=epsilon R_h(tau)Q_h^+(tau)+e_h^+(tau),
    f_v^+(tau)=epsilon R_v(tau)Q_v^+(tau)+e_v^+(tau),
    f_h^-(r)=epsilon R_h(-r)Q_h^-(r)+e_h^-(r),
    f_v^-(r)=epsilon R_v(-r)Q_v^-(r)+e_v^-(r),            (46)

where the positive errors are holomorphic on that parameter sector and

    |e_j^+(tau)|<=C[|epsilon|r^9 E(tau)
                         +epsilon^2 r^(-1/2)E(tau)^2],
    |e_j^-(r)|<=C[|epsilon|r^9 E_-(r)
                         +epsilon^2 r^(-1/2)E_-(r)^2]. (47)

All constants are independent of r. The sharper powers are r^9 for
the unknown remainder and r^(-1/2) for the nonlinear second-exponential
term. The latter power comes from the known q normal derivative in
the denominator. The numerator displacement alone is only
O(epsilon^2 E_*^2) in the trace and is included in (47).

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
R_h,R_v or their i-rotates increases the power by two. This includes
p=0 for the known exponentials and (p,q_0)=(9,1),(-1/2,2) for (47).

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
       <=C[|epsilon|r^9 E_-(r)
                     +epsilon^2 r^(-1/2)E_-(r)^2].      (54)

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

## 9. The complete reference defects and the fixed-epsilon contradiction

For r>0 define

    nu=exp(-3i*pi/8)=b-ic, F_d(r)=exp(-d/sqrt(r)),
    G(r)=Re F_lambda(r)+Re F_nu(r),
    C_eta[R]=S_eta composed with multiplication by R composed with T_eta,
    (R_j)_i(r)=R_j(ir).                                  (57)

The exact identities following from the complete (13) are

    Q_h^+(tau)=Q_v^+(tau)
            =T_K[(F_lambda+F_conjugate(lambda))/2](tau),
    Q_h^-(r)=Q_v^-(r)=T_K Re F_nu(r).                    (58)

On positive real r, the first line is T_K Re F_lambda(r).
The branch computations for the negative axes give nu and its
conjugate; the primitive integral retains the same T_K factor because
Z Xi=r^2 on physical axes. These are also the accepted axial
identities of fact_id 483bc1bc498ca747.

Since R_h,R_v are real analytic and even, their i-rotates are real
for real r. The exact branch identities

    F_lambda(ir)=F_conjugate(lambda)(r),
    F_conjugate(lambda)(ir)=F_nu(r)

and (52) show, retaining both full operators,

    2Re S_K[R_j Q_j^+](ir)=C_(-K)[(R_j)_i]G(r).         (59)

The sum of the two physical same-axis leading terms in (46), after
S_K, is C_K[R_j]G(r), because R_j(-r)=R_j(r).
Substitute all four decompositions (46) into (56). The result is the
following exact pair of fixed-epsilon defects:

    0=epsilon D_h^A(r)+mathfrak e_h(r),
    0=epsilon D_v^A(r)+mathfrak e_v(r),                   (60)

where

    D_h^A={C_K[R_h]-C_(-K)[(R_v)_i]}G,
    D_v^A={C_K[R_v]-C_(-K)[(R_h)_i]}G,                   (61)
    mathfrak e_h=S_K e_h^+ +S_K e_h^-
                              -2Re S_(-K)[e_v^+(i .)],
    mathfrak e_v=S_K e_v^+ +S_K e_v^-
                              -2Re S_(-K)[e_h^+(i .)].  (62)

In (62) all terms on the right are evaluated at positive real r.
Each expression preserves all physical signs and distinct branches.
Equation (54) pays their complete weighted errors:

    |mathfrak e_j(r)|<=C[|epsilon|r^9 E_-(r)
                         +epsilon^2 r^(-1/2)E_-(r)^2]. (63)

The exact reference defects (61) are those in fact_id
483bc1bc498ca747 for the analytic reference A from (8). That accepted
fact gives

    D_h^A(r)=(k^2L/15)r^4 G(r)+O(r^(9/2)E_-(r)),
    D_v^A(r)=-(k^2L/15)r^4 G(r)+O(r^(9/2)E_-(r)).        (64)

It retains both complete Vekua series. The weighted lemma (51), applied
with p=0 and then with the order-two multipliers, also confirms the
size of the complete S/T correction, O(r^(9/2)E_-), rather than
requiring a truncation. The nonzero coefficient itself is the accepted
coefficient (12).

Take r_n=(c/(2*pi*n))^2. The accepted limits, or (64) and
G(r_n)/E_-(r_n)->1, give

    D_h^A(r_n)/(r_n^4 E_-(r_n))-> k^2L/15 !=0,
    D_v^A(r_n)/(r_n^4 E_-(r_n))->-k^2L/15 !=0.            (65)

For our ONE fixed nonzero epsilon, (63) implies

    |mathfrak e_j(r_n)|/(|epsilon|r_n^4 E_-(r_n))
       <=C[r_n^5+|epsilon|r_n^(-9/2)E_-(r_n)] ->0.       (66)

Divide either equation of (60) by epsilon r_n^4 E_-(r_n).
Equations (65),(66) contradict it. Both full-wall identities have
been established for the same v, although either nonzero limit alone
suffices for nonexistence. This completes the author proof of the
theorem without differentiating epsilon.

## 10. Dependency, source, and scope ledger

Native predecessor: 483bc1bc498ca747 only. Its complete statement and
522-line proof were read in this round. Its uses are (i) the exact
scalar family and full smooth wall geometry, (ii) the analytic
axis-zero reference coefficient and even quotients, and (iii) the
complete reference defects (64),(65). No isolated-epsilon assertion
was attributed to that fact.

Internal adopted argument: the whole collar mechanism, now proved in
Sections 3–5 with its complete kernels and all endpoint hypotheses.
GM895a4abaea6c561d is AUTHOR, not a fact. Its 752-line manuscript was
read completely and its SHA checked. The 183-line independent audit
was read completely and its SHA checked as
26eae227d85fcb8d71135c64f196eaa64fe48e52e390c716d7818e1f249c82a7.
Neither its advice nor the author's confidence replaces verification.
The 348-line fixed-epsilon probe was read completely. The current
consumer adds the finite-jet bridge, (42)–(47), the explicit nonlinear
power -1/2, the weighted complete series argument, and (55)–(66).

External mathematical input is exactly (21) and its quantitative
uniformity requirements, with definitions and specialization paid in
Section 3:

* Martin Costabel, Monique Dauge, Serge Nicaise, Corner Singularities
  and Analytic Regularity for Linear Elliptic Systems. Part I: Smooth
  domains, hal-00453934v2, 8 February 2010, Sections 2.4–2.7,
  especially Theorem 2.7.1(i), (2.68), and Remark 2.6.8.
  Source https://dauge.pages.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf.
  Fresh exact PDF SHA256:
  56b1b579f7f0ae055ba8366da69307f461e37a0e20faf5c30d336df6ebbc9a38.
  Downloaded to this worker's downloads/U1_fixed_epsilon/, extracted
  once, and carrying text lines 5142–6099 read in full.
* Same authors, Analytic Regularity for Linear Elliptic Systems in
  Polygons and Polyhedra, arXiv:1002.1772v3, 28 October 2011,
  Proposition 2.1; M3AS 22 (2012), 1250015,
  DOI 10.1142/S0218202512500157. The exact saved shared text was read
  around Section 2 and the public version page checked. The proof is
  explicitly delegated there to Part I, which was read separately.
  No polygon or polyhedron conclusion is used.
  This shared arXiv PDF has SHA256
  3cf557972809253c6d902fce3146741b1ce07de7c7786d16dc8674374a5a8182;
  it is not the byte-identical author-site PDF in the source collar
  ledger. Its margin identifies arXiv v3 (28 October 2011), while its
  typeset date line says 28 October 2018. The version statement here
  follows the arXiv identifier and public revision record.

The Matlas query for this finite analytic estimate returned unrelated
theorems, which were not imported. The exact primary sources were then
used. The project's do-not-cite list was checked. The arXiv page lists
v3 as the latest revision. The browser could not open the Part I PDF,
but the direct public download succeeded and matches the assigned hash;
the proof reading was from that exact downloaded text.

The radial-kernel technique is historically from Andrea Moiola, Ralf
Hiptmair, Ilaria Perugia, Vekua theory for the Helmholtz operator,
ZAMP 62 (2011), 779–807, DOI 10.1007/s00033-011-0142-3.
The retained version in the source collar is the Accepted Version.
No theorem from it is invoked as an external premise here: (24)–(31)
give the complete continuous-ray inverse, PDE cancellation, endpoint
normalization, and complexification directly. Its interior-basepoint
hypothesis has not been silently transplanted to a boundary vertex.
This round did not reread that paper; the actual read/adoption scope
is the full written kernel proof, plus the accepted native proof.

All results here remain AUTHOR / UNVERIFIED pending the separately
controlled whole-result review and native gate. No intermediate result
has been promoted by filing this manuscript. If this candidate is
accepted, the fixed-epsilon question for this precise family is closed;
extension to other flat families, other orders, general QCE, or the
fixed single-plane scattering problem remains separate and unpaid.
