# Quantitative real-phase cap mass and a uniform physical-weight tail

Status: ACCEPTED as native fact 51d952a7eaff5c6e on 2026-10-21.
One native call returned correct, with no critical errors or gaps.
This is max3's adoption and elaboration of max's W7 author proof under the
exclusive turn in TASK.md. It is an auxiliary analytic convex subclass
result; it does not settle all-weight positivity or the original uniqueness
problem. All mathematical steps used below are included in this proof or
in its explicitly stated external inputs; no unverified finding is a premise.

## Statement

Let m>=1 be an integer, and let B_1,...,B_m be a finite collection of
nonempty bounded strictly convex open subsets of R^2 whose complete
boundaries are real-analytic embedded
Jordan curves with everywhere positive curvature. Fix 0<s_0<=s_1<infinity
and 0<=Z<infinity. Let calC be the collection of all bodies

    B=s R B_j+z,
    1<=j<=m, s_0<=s<=s_1, R in SO(2), |z|<=Z.

For B in calC, K>0, and alpha in S^1, let u_(B,K,alpha) be the actual total
sound-soft field for the coefficient-one incident wave exp(iK alpha.x):
it solves (Delta+K^2)u=0 in R^2\closure(B), has zero trace on the entire
boundary, and u-exp(iK alpha.x) satisfies the outgoing Sommerfeld condition.
Let nu_B be the material-to-fluid normal and put

    w_(B,K,alpha)=K^(-1) partial_nu_B u_(B,K,alpha),
    W_(B,K,alpha)=(Re w_(B,K,alpha), Im w_(B,K,alpha))^T,
    h_B(a)=max_(x in closure(B)) a.x,
    Gamma_B(a,r)={x in boundary(B): h_B(a)-a.x<=r}.

All matrix inequalities below are inequalities of real symmetric quadratic
forms. The identity matrix of order two is I_2.

For every fixed r>0 there are constants c,C,M,K_0>0, depending only on the
finite reference list, s_0,s_1,Z and r, such that, for every B in calC,
K>=K_0 and alpha,a in S^1,

    integral_Gamma_B(a,r) W_(B,K,alpha) W_(B,K,alpha)^T ds
        >= c exp(-C K) I_2,                                      (1)
    integral_boundary(B) |w_(B,K,alpha)|^2 ds <= M.                 (2)

Moreover, fix a separation delta>0. For each reference boundary let
kappa_j(x)>0 denote its curvature, and define

    rho_* = s_0 min_(1<=j<=m) min_(x in boundary(B_j)) 1/kappa_j(x),
    r_delta=min(delta/4,rho_*/16).

Use the constants c,C,M,K_0 from (1)--(2) with r=r_delta, and set

    K_1=max(K_0,1),
    A=[C+1+max(0,log(8M/c))]/(6r_delta).

These constants depend only on the reference list, s_0,s_1,Z and delta.
Fix any original k>0 and d in S^1, any L>0 with kL>=K_1, and any
B_-,B_+ in calC satisfying

    h_(B_+)(a)-h_(B_-)(a)>=delta for every a in S^1.               (3)

Set D_L=L B_- and Omega_L=L B_+. For j in {D_L,Omega_L}, let
U_j(x)=exp(ik d.x)+s_j(x) be its independently solved total field:
(Delta+k^2)U_j=0 in R^2\closure(j), U_j=0 on boundary(j), and s_j
satisfies the outgoing two-dimensional Sommerfeld condition. Let nu_j
point from j into its exterior, and define

    q_j=partial_nu_j U_j, Q_j=(Re q_j,Im q_j)^T,
    P_j(tau,a)=integral_boundary(j)
                    exp(2tau a.x)(a.nu_j) Q_j Q_j^T ds.

Then

    P_Omega_L(tau,a)-P_D_L(tau,a)
      >=(c/4) k^2 L
           exp(2L tau(h_(B_+)(a)-r_delta)-CkL) I_2>0
       for every tau>=A k and every a in S^1.                    (4)

In (4), >0 means positive definite, simultaneously for every nonzero real
phase vector. The constants are independent of k,L, of the chosen members
of calC, of d, and of tau in this entire tail. No zero-weight equality is
assumed. No equality of full far fields is asserted. The additional
analyticity and convexity here restrict this auxiliary result only; they
are not added to the project's original target.

## Proof

### 1. Exact scope of the external input

We use the following two local/physical estimates, with their meanings
expanded here. Neither is a theorem about an arbitrary assigned density.

**Physical convex-current estimate.** On one fixed C-infinity strictly
convex planar body B with positive curvature, write its actual normal
derivative as

    partial_nu u_(B,K,alpha)(x)
      =K exp(iK alpha.x) V_B(K,alpha,x).

For K sufficiently large, uniformly in alpha and x,

    |V_B(K,alpha,x)|<=C_B.                                      (5)

For every eta>0, on alpha.nu_B(x)<=-eta one has

    V_B(K,alpha,x)=2i alpha.nu_B(x)+O_eta(K^(-1)),                 (6)

uniformly in alpha and x. The normal is outward from the obstacle. V is
the demodulated total-field normal derivative, not an arbitrary potential
density. Here and below an illuminated margin eta can be restricted to
0<eta<1; larger margins either reduce to this case or give an empty set.

Sources: Ecevit--Reitich, *Analysis of multiple scattering iterations for
high-frequency scattering problems. I: The two-dimensional case*, MPI-MiS
preprint 137/2006, Theorem 2.1 and (2.12), with incidence alpha explicit;
published Numer. Math. 114 (2009), 271--354, DOI
10.1007/s00211-009-0249-z, Theorem 2.1, Corollary 2.1, and Theorem 3.3
(3.43). Dominguez--Graham--Smyshlyaev, *A hybrid numerical-asymptotic
boundary integral method for high-frequency acoustic scattering*, Numer.
Math. 106 (2007), 471--510, DOI 10.1007/s00211-007-0071-4, Section 5:
Theorem 5.4 with n=0 gives (5); (5.13)--(5.15), with their proof, identify
the leading illuminated coefficient in (6). All these source sections have
been read. In DGS07 (1.1) and (5.1), their v is partial_nu of the TOTAL
field and their V is exactly the V defined here. In ER09 (2.5)--(2.7),
their eta is the same normal derivative and eta^slow=K V. Thus (3.43)
is precisely an O(K^(-1)) remainder after our normalization. The
nonuniqueness at interior resonances of ER09's integral equation (2.4)
does not change the actual exterior current. ER09 pp.277--278 gives the
combined-field equation (2.6) and states that the expansions do not depend
on invertibility of (2.4). No nonresonance hypothesis is imported.

The incident-direction uniformity is contained in the parameter-explicit
ER06 Theorem 2.1 (2.12). In its notation the coefficient functions
b_(p,q)(alpha,x) and Z(alpha,x) are smooth, Z is positive on the
illuminated side and has a simple zero at each tangency, and its remainder
bounds have constants independent of alpha. In particular the P=Q=0
case is

    K V=K^(2/3)b_(0,0)(alpha,x) Psi(K^(1/3)Z(alpha,x))+R_(0,0),
    |R_(0,0)|<=C_B.

On the real line Psi(t)=O(1+|t|); this follows from its positive-side
expansion and its negative-side decay in ER06 (2.13), with boundedness on
a compact t-interval. Compactness of S^1 times boundary(B) then gives (5).
On {alpha.nu<=-eta}, the continuous positive function Z has a positive
minimum. There Psi(t)=a_0 t+O(t^(-2)), so the preceding formula gives
V=a_0 b_(0,0)Z+O_eta(K^(-1)) uniformly in alpha. The illuminated
coefficient identification in DGS07 (5.13)--(5.15), or equivalently
ER09 (3.43), is a_0 b_(0,0)Z=2i alpha.nu. This proves the stated uniform
form of (6). Only these two consequences of the full current expansion
are used; no relative shadow asymptotics or lower creeping estimate is used.

**Local analytic homogeneous-boundary estimate.** The local analytic
elliptic boundary estimate used here has the following precise form.
Fix the dimension and an analytic uniformly elliptic second-order operator
L on a coordinate half-box. Impose homogeneous Dirichlet trace on its flat
face; this is a complementing elliptic boundary condition. On a smaller
box around an interior point of that face, every smooth solution of
Lv=0 with that trace extends real-analytically through the face. The
extension radius and its supremum bound depend only
on the fixed coordinate boxes, ellipticity constants, and analytic
coefficient bounds, not on the solution. Specializing to the Laplacian
and zero Dirichlet trace on a fixed analytic hypersurface patch gives:
a harmonic function v on a one-sided real collar, smooth to the patch and
zero there, extends harmonically through a smaller fixed patch/collar, and

    ||v_extended||_(L-infinity, smaller collar)
       <= C ||v||_(L-infinity, original one-sided collar).        (7)

Here the norm on the right is taken over a larger fixed one-sided
neighborhood of the patch on the left. The estimate is local: no boundary
condition is required on the artificial remaining collar boundary. The
extended analytic function is harmonic because its Laplacian is analytic
and zero on the original open side. Subsequent interior harmonic
derivative estimates give a holomorphic extension to a still smaller
fixed complex neighborhood, also controlling any one fixed derivative.

We use the parameter-free analytic boundary regularity step as explicitly
implemented in Lin--Zhu, *Upper bounds of nodal sets for eigenfunctions of
eigenvalue problems*, arXiv:2005.04079v3, proof of Proposition 1,
(2.3)--(2.7), pp.5--6, particularly the local estimate (2.6), and Remark 1
on p.7. That proof
flattens the analytic boundary, applies analytic elliptic boundary
regularity to the parameter-free equation, and obtains a fixed extension
radius and a norm bound. Here the operator is the Laplacian and the
boundary operator is its homogeneous Dirichlet trace, rather than the
fourth-order operator used in their application. Remark 1 expressly
includes Laplace Dirichlet problems in this continuation mechanism. The
adaptation needed here is local and can be checked in coordinates, as
follows; it does not identify an exterior scattering solution with a
bounded-domain eigenfunction.

Let s be arclength on an analytic planar curve X(s), with outward normal
nu(s), positive curvature kappa(s), and nu'(s)=kappa(s)X'(s). In the
three-dimensional cylindrical chart

    (s,r,t) -> (X(s)+r nu(s),t),

put J(s,r)=1+r kappa(s). Choose the chart so that 1/2<J<3/2. The
three-dimensional Euclidean Laplacian becomes exactly

    L=partial_r^2 + (kappa/J) partial_r + J^(-2) partial_s^2
         -(r kappa'/J^3) partial_s + partial_t^2.

Its coefficients are analytic on a fixed neighborhood of r=0 and its
principal matrix is diag(1,J^(-2),1). It is uniformly elliptic. These
coefficients and their analytic radii are independent of the frequency
and of the function. The boundary operator is trace at r=0. Freezing
at r=0 and Fourier transforming the two tangential variables (s,t), a
decaying solution at a nonzero tangential covector xi has the form
c exp(-|xi|r). Its trace is c, so zero trace forces c=0. This is the
Dirichlet complementing condition. Thus the local analytic estimate
underlying Lin--Zhu (2.6) applies in real dimension THREE to this
second-order operator with precisely one boundary condition. Artificial
chart edges lie outside the smaller box. A fixed finite collection of
these charts gives constants depending only on the fixed analytic curve.

This uses the local analytic estimate as stated and implemented in the
inspected Lin--Zhu proof. Its global eigenfunction Proposition 1 is not
applied as a theorem about scattering. No independent assertion is
inferred from the unread Morrey--Nirenberg article cited by Lin--Zhu.

For comparison, Toth--Zelditch, arXiv:0710.0101v4, Section 6, Lemma 14
and Section 7, gives an exponential complex-growth estimate for analytic
boundary Cauchy data of interior eigenfunctions. Its closed-domain
eigenfunction statement is NOT applied to exterior scattering here.
The local lifting argument below supplies the appropriate exterior
version. This comparison source is not an extra premise.

### 2. Polynomial physical bounds and a global lower bound for every phase

First work with one fixed B_j, denoted B, and K large. Bounds are uniform
in alpha. Equations (5)--(6) imply

    |w|<=C,
    w(x)=2i(alpha.nu_B(x)) exp(iK alpha.x)+O_eta(K^(-1))
           on alpha.nu_B(x)<=-eta.                              (8)

For a real unit vector b=(b_1,b_2), let

    f_(K,alpha,b)(x)=b_1 Re w(x)+b_2 Im w(x).

We claim, with constants independent of K,alpha,b,

    integral_boundary(B) f_(K,alpha,b)^2 ds >= c_0>0.             (9)

Parametrize the boundary by its normal angle theta. Its radius of
curvature rho(theta)>0 is smooth; ds=rho(theta)dtheta. If alpha has angle
phi, choose a fixed small interval about theta=phi+2pi/3 and a smooth
cutoff 0<=chi_phi<=1 supported there. Its translated profile does not
depend on phi. Choose its width so that alpha.nu<=-1/4 and
|alpha.t|>=1/2 throughout the interval, where t is the unit tangent.
Also choose chi_phi equal to one on a smaller interval of fixed positive
width. There is psi with b_1=cos(psi), b_2=sin(psi). The leading term of
f from (8) is

    -2(alpha.nu) sin(K alpha.x-psi).

Its square equals

    2(alpha.nu)^2 [1-cos(2K alpha.x-2psi)].

The integral of the first term against chi_phi ds is uniformly bounded
below, because rho has a positive minimum. For the cosine term, integrate
by parts in arclength using |partial_s(alpha.x)|=|alpha.t|>=1/2.
The cutoff kills both endpoint terms. The amplitude, its first derivative,
the reciprocal phase derivative, and its derivative are uniformly bounded
in phi. The oscillatory integral is therefore O(K^(-1)), uniformly also
in psi. The O(K^(-1)) error in (8) changes the squared integral by
O(K^(-1)). This proves (9) after increasing K_0. In particular,

    sup_boundary(B) |f_(K,alpha,b)| >= c_1>0.                    (10)

To control the field in a real collar, use the actual exterior Green
representation, with Phi_K(x)=(i/4)H_0^(1)(K|x|):

    u(x)=exp(iK alpha.x)-integral_boundary(B) Phi_K(x-y) q(y)ds_y,
    q=partial_nu u.                                            (11)

The sign in (11) corresponds to the material-to-fluid normal. It is also
obtained by applying Green's identity to the outgoing scattered field and
using the entire incident wave to combine its two boundary terms.
For K>=1, in a fixed bounded real region,

    |Phi_K(x-y)|<=C(1+|log|x-y||) when |x-y|<=1,
    |Phi_K(x-y)|<=C when |x-y|>=1.

Indeed the small-argument Hankel bound is logarithmic and the
large-argument bound is O((K|x-y|)^(-1/2)). The logarithmic majorant is
uniformly integrable over the fixed smooth curve as x approaches it:
in a tubular chart distance dominates a constant times tangential
distance, and integral_0^epsilon |log s|ds is finite. Away from this
chart the kernel is uniformly bounded. Since |q|<=CK by (5), (11) gives

    ||u/K||_(L-infinity, fixed exterior collar)<=C.              (12)

Every real phase of u/K obeys the same estimate. This is an estimate for
the complete independently solved exterior field, not for frozen wall
data.

### 3. A fixed analytic strip for the normalized actual source

Let

    v(x)=b_1 Re(u(x)/K)+b_2 Im(u(x)/K),
    H(x,t)=exp(K t) v(x).

In the three real variables (x_1,x_2,t),

    (Delta_x+partial_t^2)H=0,
    H=0 on boundary(B) times a fixed t-interval.                 (13)

On the fixed exterior collar times |t|<t_0, (12) gives

    |H|<=C exp(K t_0).                                         (14)

The surface boundary(B) times the t-interval is analytic. Apply (7) on
a finite cover near t=0. Its local coefficients and Dirichlet condition
are independent of K,alpha,b. This extends H harmonically to fixed real
balls through the wall, bounded there by C exp(CK).

For completeness, the next complexification step needs no boundary
theorem. On any smaller ball, the Poisson formula for a harmonic function
gives derivative bounds of the form

    |D^beta H|<=C_2^(|beta|+1) |beta|! exp(C_3 K).

Taylor series therefore extend H holomorphically to fixed smaller complex
balls, with norm at most C_4 exp(C_3 K). The same conclusion holds for its
first derivatives after reducing the ball radius once more.

Let X(theta) be the real-analytic 2pi-periodic parametrization of
boundary(B) by normal angle, and nu(theta)=(cos theta,sin theta).
Positive curvature makes the normal-angle inverse analytic, so X and nu
extend holomorphically to a strip of fixed positive width. Compose the
complex extensions just obtained at t=0 with X(theta), and form
nu(theta).grad_x H(X(theta),0). On the real axis this is precisely f.
The local holomorphic expressions agree on overlaps by their equality
on real intervals. A finite cover, followed by a fixed shrinking of the
strip, gives constants eta,C_5,C_6>0 such that f extends to a
2pi-periodic holomorphic function on |Im theta|<eta and

    sup_(|Im theta|<eta) |f(theta)| <= M_K:=C_5 exp(C_6 K).        (15)

Enlarge C_5 so that M_K>=1. This bound is uniform in the REAL phase b,
including phases that vary with K. This is the step missing from an
argument based only on a shadow amplitude upper bound.

### 4. Quantitative propagation from the complete wall to any fixed arc

We give the scalar holomorphic argument explicitly. Let f be any
2pi-periodic holomorphic function satisfying (15) and (10). Fix a short
real interval I of length 2ell, where 0<ell<pi/8, on the periodic real
axis. Its center is
arbitrary. Take a wider interval J with the same center and length 4ell.
We will later put J inside a support cap.

On the finite cylinder |Im theta|<eta/2 with the closed slit I removed,
let omega be harmonic measure of the slit: omega=1 on its two sides and
omega=0 on the two horizontal boundary circles. The slit endpoints are
regular boundary points, as may be checked using a square-root local
barrier. The strong maximum principle gives omega>0 in the domain, and
omega tends to one at the slit endpoints. Consequently

    omega(theta)>=omega_0>0

on the entire real axis outside I. The constant depends only on eta and
ell, and is independent of the center of I, since translations of the
cylinder preserve this boundary problem.

Put m_I=max_I |f|. It cannot be zero: the identity theorem and (10)
would otherwise contradict one another. Apply the maximum principle to
the subharmonic function log|f|, using its boundary bounds log m_I on
the slit and log M_K on the horizontal circles. Zeros of f are harmless,
or one can first truncate the logarithm from below. At a real point
outside I,

    |f(theta)| <= m_I^(omega(theta)) M_K^(1-omega(theta))
               <= m_I^omega_0 M_K^(1-omega_0).                  (16)

If a point realizing (10) belongs to I, m_I>=c_1 already. Otherwise (16)
gives, after reducing c_1 to at most one,

    m_I>=c_2 M_K^(-(1-omega_0)/omega_0).                         (17)

Cauchy's estimate from the original strip gives |f'|<=C_eta M_K on the
real axis. Let theta_* be a point of I where |f|=m_I. Inside J there is
an interval of length at least c_3 m_I/M_K adjacent to theta_* on which
|f|>=m_I/2. To see this, take its radius to be the smaller of ell and
m_I/(2C_eta M_K); since m_I/M_K<=1 this radius is at least a fixed
positive multiple of m_I/M_K. Thus

    integral_J |f(theta)|^2 dtheta
      >= c_4 m_I^3/M_K
      >= c_5 M_K^(-(3/omega_0-2))
      >= c_6 exp(-C_7 K).                                     (18)

On the real axis f is real, so |f|^2 is its real-phase square.

For a fixed r>0, every cap Gamma_B(a,r) contains such a J of uniform
normal-angle length. In fact X'(theta)=rho(theta)t(theta), with
t(theta)=(-sin(theta),cos(theta)). If a=nu(theta_a), integration gives,
for 0<=phi<=pi,

    h_B(a)-a.X(theta_a+phi)
       =integral_0^phi rho(theta_a+t) sin(t)dt
       <=rho_max(1-cos(phi))<=rho_max phi^2/2,

where rho_max=max_theta rho(theta). For -pi<=phi<=0, changing variable
to -t gives the same upper bound. Choose

    0<ell<=min(pi/16,sqrt(r/(2rho_max))).

Then J={theta:|theta-theta_a|<=2ell} lies in the cap. The positive
minimum of rho converts (18) into

    integral_Gamma_B(a,r) (b.W)^2 ds >= c exp(-CK)

for every unit b, uniformly in a and alpha. This proves (1) for each
fixed reference body. Estimate (2) follows immediately from (5).

### 5. Exact transformations and uniformity over calC

If B=s R B_j+z, put alpha'=R^(-1)alpha and K'=Ks. Direct substitution
in the outgoing boundary problem gives

    u_(B,K,alpha)(sR y+z)
       =exp(iK alpha.z) u_(B_j,K',alpha')(y),
    w_(B,K,alpha)(sR y+z)
       =exp(iK alpha.z) w_(B_j,K',alpha')(y).                    (19)

The material-to-fluid normal transforms by R and arclength by s.
Multiplication by exp(iK alpha.z) is an orthogonal rotation of the
two real phase coordinates, preserving all eigenvalue bounds. A cap of
depth r on B corresponds to a cap of depth r/s on B_j, which contains
one of depth r/s_1. Also K'=Ks is between s_0K and s_1K. Applying the
fixed-body result with depth r/s_1 and using finiteness of the list
proves (1)--(2) uniformly throughout calC. More explicitly, if its
constants for B_j are c_j,C_j,M_j,K_(0,j), take

    c=s_0 min_j c_j,  C=s_1 max_j C_j,
    M=s_1 max_j M_j,  K_0=max(1,(max_j K_(0,j))/s_0).

No arbitrary variation of analytic
norms or unproved uniformity over an infinite-dimensional shape class is
being used.

### 6. Complete comparison estimate in the physical variables

Let rho_min=rho_*>0 be the lower bound in the statement for curvature
radii of members of calC. For a support normal a, use the principal normal-angle difference
phi in [-pi,pi]. The supporting height deficit satisfies

    h_B(a)-a.X(theta_a+phi)
       >=rho_min(1-cos phi).                                  (20)

For phi>=0 this follows by integrating rho(theta_a+t) sin t from 0 to
phi; for phi<=0 use the integral in the opposite direction. In
particular a.nu<=1/2 implies a height deficit of at least rho_min/2.

Choose r=r_delta=min(delta/4,rho_min/16), as in the statement.

Then every outer point in Gamma_(B_+)(a,r) has a.nu>1/2, every outer
point with a.nu<=0 has height at most h_(B_+)(a)-4r, and every inner
point has height at most h_(B_+)(a)-4r by (3). We do not compare the
two sources pointwise.

Set K=kL, sigma=L tau, h=h_(B_+)(a), and use W_+,W_- for the two
normalized sources at frequency K and incidence d. Exact physical
scaling yields

    [P_Omega_L(tau,a)-P_D_L(tau,a)]/(k^2 L)
      = integral_boundary(B_+) exp(2sigma a.x)(a.nu_+)W_+W_+^T ds
        -integral_boundary(B_-) exp(2sigma a.x)(a.nu_-)W_-W_-^T ds.

Keep the outer cap, discard the other nonnegative outer terms, bound
the negative outer terms using (20), and bound the subtracted inner
integral in absolute quadratic-form value. By (1)--(2), for each unit b,

    b^T [P_Omega_L-P_D_L] b/(k^2 L)
       >=(c/2) exp(2sigma(h-r)-CK)
                    -2M exp(2sigma(h-4r)).                    (21)

Every actual phase and every negative boundary contribution has been
retained in this estimate. In particular no outer trace mismatch has
been set to zero, and no incident or scattered part of q has been deleted.

For the fixed r just chosen, set K_1=max(K_0,1) and choose

    A=[C+1+max(0,log(8M/c))]/(6r).

For sigma>=AK, one has 6r sigma-CK>=log(8M/c), so (21) gives the
strict bound

    P_Omega_L(tau,a)-P_D_L(tau,a)
      >=(c/4) k^2 L exp(2L tau(h-r)-CkL) I_2>0.                 (22)

The condition sigma>=AK is exactly tau>=Ak. This proves (4).

## Scope and the remaining arrow

The new quantitative content is (1): simultaneous control of the smallest
REAL PHASE cap eigenvalue for actual sources, rather than only a trace
norm or a qualitative nonzero cap. It gives a tail independent of L in
the physical weight. The exponent CK is coarser than the K^(1/3)
creeping-wave scale. It does not give relative shadow asymptotics or
pressure signs for sigma between a fixed constant and AK.

The accepted fact 0535d8ff0f63926f covers each preassigned interval
0<sigma<=S in an exactly balanced family. Its proof uses two fixed
analytic reference ovals followed by scales, rotations, and a bounded
physical translation. These are of the form covered here, with a
uniform rescaled support gap for L large. Combining that fact with this
accepted theorem still leaves S<sigma<AK unpaid. No exchange
of S and L quantifiers has been made. S_W remains unresolved.

The use of a complete analytic wall enters at propagation around its
periodic normal-angle curve; the source estimate on an illuminated arc
uses the actual globally normalized plane wave. This is not a local
arbitrary-input theorem and gives no way to discard the complete source
compensation emphasized by the historical C093--C095 and R017 analyses.
