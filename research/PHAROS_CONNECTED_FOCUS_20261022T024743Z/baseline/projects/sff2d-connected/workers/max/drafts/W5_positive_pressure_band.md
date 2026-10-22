# Actual sources passing an arbitrary bounded rescaled pressure interval

Status: ACCEPTED as native fact `0535d8ff0f63926f`, run
`20261021T120601Z_774e2f42aa04`. This is an auxiliary pressure result;
the fixed-single-wave full-far-field uniqueness problem remains open.

## Statement

Fix k>0, a unit vector d in R^2, and a real number S>0. For a nonempty bounded
connected open obstacle j with C-infinity one-sided embedded connected complete
boundary and connected complete exterior G_j=R^2\closure(j), let
U_j(x)=exp(ik d.x)+s_j(x) be its actual sound-soft total field: it solves
(Delta+k^2)U_j=0 in G_j, has zero boundary value on the entire boundary, and
s_j satisfies the two-dimensional outgoing Sommerfeld radiation condition.
Every obstacle uses the same original k,d and incident coefficient one. Let
nu_j point from j into G_j, put q_j=partial_nu_j U_j and
Q_j=(Re q_j,Im q_j)^T, and define the real symmetric matrix

P_j(tau,a)=integral_boundary(j) exp(2tau a.x)(a.nu_j)Q_jQ_j^T ds

for tau>=0 and unit a in R^2. Write A>=B for symmetric matrices when
b^T(A-B)b>=0 for all real vectors b, and let I_2 be the 2 by 2 identity matrix.

There exist constants L_0>0 and c>0 such that for every real L>=L_0 there are
C-infinity strictly convex obstacles D_L,Omega_L with everywhere positive
curvature and closure(D_L) contained in Omega_L for which

P_Omega_L(0,a)=P_D_L(0,a) for every unit a,

and, simultaneously for every unit a and every 0<tau<=S/L,

P_Omega_L(tau,a)-P_D_L(tau,a) >= c k^2 L^2 tau I_2.       (T)

In particular all positive-weight pressure tests in this entire rescaled
interval are strictly positive in every real phase, and every first
pressure-moment matrix

K_L(a)=integral_boundary(Omega_L) (a.x)(a.nu_Omega_L)Q_Omega_L Q_Omega_L^T ds
       -integral_boundary(D_L) (a.x)(a.nu_D_L)Q_D_L Q_D_L^T ds

is positive definite. No equality or inequality of the complete far fields
is asserted. The constants, reference bodies and resulting families may depend
on S. The conclusion does not cover tau>S/L, or a parameter S that grows with L.

## Proof

The only native predecessor used is fact_id f6548348a72fbee7, specifically its
exact equivalence between zero-weight matrix equality and equality of complex
backscatter and of the two real radiation-momentum components. All new
geometric and high-frequency arguments are supplied here. The construction
method of fact 20f9e688b3a33c06 is background, not an extra assumed lemma.

First take d=e_1=(1,0). A fixed spatial rotation at the end covers every d.

### 1. A force-preserving convex deformation with strictly positive model pressure

For theta in R put

n(theta)=(-cos(theta),sin(theta)), t(theta)=(sin(theta),cos(theta)),
h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
f(theta)=h(theta)+h''(theta),
epsilon=1/1000.

Here primes mean theta derivatives; t is a unit tangent, not a weight. Write
C=cos(theta), Y=sin(theta) in the polynomial calculations in this section.
Direct differentiation gives

f=1+(89/2)C^2-(931/8)C^4+(567/8)C^6
 =(1-C^2)(1+(91/2)C^2-(567/8)C^4).                        (G1)

For 0<=r<=epsilon define a support function H_r=1+r h and a curve

X_r=H_r n+H_r' t=n+r(h n+h' t),
rho_r=H_r+H_r''=1+r f.

The parameter r describes the deformation. Since
h=1+C^4(89/24-(81/40)C^2)>=1,
and |f|<=1+89/2+931/8+567/8=931/4, one has
rho_r>=1-931/4000>0. Also X_r'=rho_r t. Both H_r and rho_r are smooth and
pi-periodic. For a fixed theta_0,

d/dtheta [n(theta_0).(X_r(theta)-X_r(theta_0))]
 =-rho_r(theta) sin(theta-theta_0).

The support difference strictly decreases for theta_0<theta<theta_0+pi and
then strictly increases to zero at theta_0+2pi. Thus every tangent is a strict
supporting line. The curve is a closed embedded strictly convex curve with
outward normal n and radius of curvature rho_r. Denote its bounded interior by
B_r. Its support function is H_r, so it contains the closed unit disk when
r>0, with support gap at least r. In particular B_epsilon contains the disk
of radius 1+epsilon. It is symmetric about both coordinate axes.

Use I=[-pi/2,pi/2], which parametrizes the illuminated boundary n.e_1<0.
The geometric force components and front radius are

g_r=integral_I rho_r C^3 dtheta=4/3,
ell_r=integral_I rho_r Y C^2 dtheta=0,
rho_r(0)=1,
W_r=integral_I rho_r C dtheta=2(1+r).                     (G2)

For the first equality, the integrals of C^3,C^5,C^7,C^9 over I are
4/3,16/15,32/35,256/315. Substitution in (G1) gives integral_I f C^3=0.
The second equality is oddness. The third follows from f(0)=0. For the last,
the same substitution uses integral_I C=2 and gives integral_I f C=2.

For real sigma and unit a define the scalar geometric pressure

J_r(sigma,a)=integral_I exp(2sigma a.X_r)(a.n)C^2 rho_r dtheta.

We prove the stronger model statement

J_epsilon(sigma,a)-J_0(sigma,a)>0 for every sigma>0 and unit a.  (G3)

This statement concerns the explicitly defined model integrals; it is not
being substituted for an actual scattering source.

Define a vector A(theta)=(A_x,A_y) on I by

A_x=Y C^4(1-C^2)(63C^2+2)/8,
A_y=-C^3(945C^6-1995C^4+1068C^2+40)/120.

Using C'=-Y, Y'=C and Y^2=1-C^2, differentiating these polynomials gives
A_x'=-C^3 f and A_y'=Y C^2 f. Hence A'=C^2 n f, and A vanishes at both
endpoints of I. Put v=h n+h' t and define the symmetric spatial matrix

T(theta)=C^2 sym(n v^T)-sym(A t^T), sym(M)=(M+M^T)/2.

In the orthonormal basis (n,t), its three independent entries are

T_nn=C^2 h,
T_nt=Y C^3(189C^4-341C^2+20)/120,
T_tt=C^4(10+183C^2-135C^4)/120.                           (G4)

For example A.n=Y(A_y-C A_x/Y), A.t=Y A_x+C A_y, and
T_nt=(C^2 h'-A.n)/2, which give the displayed formulas by substitution;
the formula for A_x contains Y as a factor so no division at Y=0 is needed.
Their determinant is

det T=C^6 Q(C^2)/14400,
Q(u)=800+36000u-149231u^2+331744u^3-269163u^4+68526u^5.

An exact positivity certificate on 0<=u<=1 is the Bernstein expansion

Q(u)=sum_(j=0)^5 binomial(5,j) b_j u^j(1-u)^(5-j),
(b_0,b_1,b_2,b_3,b_4,b_5)
 =(800,8000,2769/10,108051/10,94632/5,18676).              (G5)

Expanding the six terms produces the displayed coefficients of Q. Each b_j
is positive, the six Bernstein basis functions are nonnegative and sum to
one. Thus Q>0 on [0,1]. Since h>=1, (G4)-(G5) show that T is positive
definite for -pi/2<theta<pi/2 and vanishes at the two endpoints.

For a real vector lambda let
F_r(lambda)=integral_I exp(lambda.X_r) rho_r C^2 n dtheta.
Differentiate in r, contract with lambda, use A'=C^2 n f, and integrate the
A' term by parts. The endpoint terms vanish, and X_r'=rho_r t. The result is

partial_r [lambda.F_r(lambda)]
 =integral_I exp(lambda.X_r) rho_r
       [(lambda.n)C^2(lambda.v)-(lambda.A)(lambda.t)]dtheta
 =integral_I exp(lambda.X_r) rho_r lambda^T T lambda dtheta. (G6)

Every integrand in the last line is positive in the interior when lambda is
nonzero. Taking lambda=2sigma a, integrating r from 0 to epsilon, and using
lambda.F_r(lambda)=2sigma J_r(sigma,a) gives

[J_epsilon(sigma,a)-J_0(sigma,a)]/sigma
 =2 integral_0^epsilon integral_I
       exp(2sigma a.X_r) rho_r a^T T a dtheta dr.          (G7)

This holds for sigma!=0 and extends continuously to sigma=0 by its right
side. That right side is strictly positive for every real sigma and every
unit a. In particular, for the given S>0 its minimum over
0<=sigma<=S and |a|=1 is a number m_S>0. Compactness applies because the
integrands are continuous on the compact integration and parameter sets.

### 2. Two fixed reference bodies and a nondegenerate balance map

Set B_+=B_epsilon. For a small number delta>0 define a second radius function

rho_-(theta)=1+delta[sin(2theta)-(7/2)sin(4theta)].

It is positive when (9/2)delta<1. Define its centered curve by

X_-(0)=-(1/2) integral_0^pi rho_-(theta)t(theta)dtheta,
X_-(theta)=X_-(0)+integral_0^theta rho_-(u)t(u)du,

and call its bounded interior B_-. Pi-periodicity gives
X_-(theta+pi)=-X_-(theta). The supporting-line derivative used for B_r
shows that B_- is smooth and strictly convex with radius rho_- and outward
normal n. The initial-point difference from the unit circle is at most
(9pi/4)delta<9delta. The integrated difference over [0,pi] is at most
(9pi/2)delta<18delta. Central symmetry therefore gives

sup_theta |X_-(theta)-n(theta)|<27delta.                  (G8)

Its geometric observables satisfy

g_-=4/3, ell_-=0, W_-=2, rho_-(0)=1, rho_-'(0)=-12delta. (G9)

For g and W the perturbations are odd on I. For ell use the exact integrals
integral_I sin(theta)cos(theta)^2 sin(2theta)dtheta=8/15 and
integral_I sin(theta)cos(theta)^2 sin(4theta)dtheta=16/105;
their combination with coefficient -7/2 is zero.

Let J_-(sigma,a) be the same geometric pressure integral as J_r, using
X_-,rho_-. At sigma=0, J_-(0,a)=J_0(0,a) because their two force components
coincide. The quotient

[J_-(sigma,a)-J_0(sigma,a)]/sigma
 =integral_0^1 partial_sigma[J_-(u sigma,a)-J_0(u sigma,a)]du

extends to sigma=0. The positions and radii converge uniformly as delta->0,
so its right side tends to zero uniformly over 0<=sigma<=S and |a|=1.
Choose and fix delta>0 so small that (9/2)delta<1,
27delta<epsilon/4, and the absolute value of this quotient is at most m_S/2.
The two reference bodies are now fixed, and (G7) gives

[J_+(sigma,a)-J_-(sigma,a)]/sigma >= m_S/2                (G10)

on the whole compact parameter set, with its continuous value at sigma=0.
Also closure(B_-) lies in the disk of radius 1+epsilon/4, while B_+ contains
the disk of radius 1+epsilon.

For a counterclockwise rotation R_phi the radius in laboratory angle theta
is rho(theta+phi). If g(phi),ell(phi),W(phi) denote its three integrals,
integration by parts, with zero endpoint terms, gives

g'(phi)=3ell(phi), ell'(phi)=2W(phi)-3g(phi).              (G11)

Together (G2),(G9),(G11) will make the exact physical balance possible.

### 3. Analytic input and its required uniformity

Let B be a fixed bounded C-infinity strictly convex planar obstacle whose
curvature is everywhere positive. For wavenumber K>0 and incident direction
alpha in S^1, let q_B(K,alpha,x) be the actual total-field normal derivative for
incident wave exp(iK alpha.x), and put

V_B(K,alpha,x)=K^(-1)exp(-iK alpha.x)q_B(K,alpha,x).

The high-frequency input needed is the following parameter-uniform version of
the corrected Kirchhoff expansion, in arclength s on boundary(B):

(H1) V_B=2i min(alpha.nu,0)+O(K^(-1/3)) uniformly in (alpha,x).

(H2) V_B and partial_s V_B are uniformly bounded for K>=1.

(H3) On alpha.nu<=-eta, for each fixed eta>0, V_B=2i alpha.nu+O(K^(-1))
with all fixed numbers of s derivatives, uniformly in alpha. On
alpha.nu>=eta it is O(K^(-N)) with all fixed numbers of s derivatives for every
N>0, uniformly in alpha.

Here is the precise external input and the derivation of (H1)-(H3). Use the
parameter-explicit statement of Ecevit-Reitich, 'Analysis of multiple scattering
iterations for high-frequency scattering problems. I: The two-dimensional case',
MPI preprint 137/2006, Theorem 2.1, equation (2.12), pp.4-5 [ER06]. Its published
version is Numer. Math. 114 (2009), 271-354, DOI 10.1007/s00211-009-0249-z [ER09].
The corresponding published statements are Theorem 2.1 and Corollary 2.1,
pp.280-282; the physical source and incident wave are defined by (2.3),(2.5),
(2.7). The planar global extension is proved in full in
Dominguez-Graham-Smyshlyaev, 'A hybrid numerical-asymptotic boundary integral
method for high-frequency acoustic scattering', Numer. Math. 106 (2007),
471-510, DOI 10.1007/s00211-007-0071-4, Section 5, Theorem 5.1 and Corollary 5.3,
pp.493-498 [DGS07]. These source sections and the DGS proof have been read.

In our notation the complete portion of ER06 Theorem 2.1 used is: for each
fixed smooth convex obstacle B and integers P,Q>=0, there are smooth functions
b_pq(alpha,x), a smooth real function Z(alpha,x), and a universal smooth
function Psi such that, for K>=1, alpha in S^1 and x on boundary(B),

K V_B(K,alpha,x)
 =sum_(p=0)^P sum_(q=0)^Q
       K^(2/3-2p/3-q)b_pq(alpha,x)Psi^(p)(K^(1/3)Z(alpha,x))
       +R_PQ(K,alpha,x),                                  (1.1)

|partial_s^m R_PQ(K,alpha,x)|
 <=C_PQm (1+K)^(-min(2P/3,Q+1/3)+m/3), m=0,1,2,... .       (1.2)

The constants do not depend on K, alpha or x. Z is positive on the illuminated
set alpha.nu<0, negative on the shadow set alpha.nu>0, and vanishes precisely
to first order on alpha.nu=0. Psi is entire, has an expansion
Psi(t)~sum_(j>=0)c_j t^(1-3j) as t tends to +infinity with c_0 nonzero, and
is rapidly decreasing with all derivatives as t tends to -infinity. The
positive-end expansion may be differentiated term by term. The statement is
written in ER06 with all three arguments (K,alpha,x) and constants C_P,Q,gamma;
we use this explicit parameter form, not an inference of uniformity from
pointwise convergence. The required positive curvature is imposed on our
bodies. ER09 Theorem 2.1 and DGS07 Theorem 5.1 impose this condition explicitly.

For clarity on what is contained in the cited result: the asymptotic expansion
is an expansion in the symbol class S^mu_(2/3,1/3). This means that each
arclength derivative raises the allowed K power by 1/3, each K derivative
lowers it by 2/3, and truncating the expansion at arbitrarily high order gives
a remainder of arbitrarily low order. Near tangency its coefficients come from
the Airy/Fock integral and the diffractive exterior Dirichlet-to-Neumann
parametrix. DGS07 Corollary 5.3 extends this expansion over the entire planar
boundary: match the classical illuminated expansion with the Airy expansion on
their overlap by a smooth partition of unity, then use rapid decay in the deep
shadow. In that proof (5.13)-(5.15) the leading illuminated coefficient is
exactly 2i alpha.nu. Equivalently ER09 Theorem 3.3, (3.43), proves
V_B=2i alpha.nu+O(K^(-1)) on compact illuminated subsets. Both formulations
describe the total-field normal derivative, with outward obstacle normal and
incident coefficient one, so there is no conversion of a layer density or an
incident amplitude here.

From the expansion of Psi, the functions Psi(t)-c_0 max(t,0) and Psi'(t)
are bounded on the entire real line. Set P=Q=0 in (1.1). Its remainder divided
by K is O(K^(-1)), uniformly, and its first arclength derivative is
O(K^(-2/3)). The leading term after division by K is
K^(-1/3)b_00 Psi(K^(1/3)Z). Its limit on the illuminated set is c_0 b_00 Z.
The leading illuminated coefficient just identified therefore gives the exact
identity c_0 b_00 Z=2i alpha.nu there. This identity, the sign of Z, and the
bounded difference of Psi from its piecewise linear leading term prove (H1).
Differentiating the leading term once in s gives

K^(-1/3)(partial_s b_00)Psi(K^(1/3)Z)
       +b_00 Psi'(K^(1/3)Z)partial_s Z,

which is uniformly bounded because b_00,Z and their derivatives are smooth
on the compact parameter set S^1 times boundary(B). This proves (H2).
For (H3), on alpha.nu<=-eta the continuous positive Z has a positive minimum;
expand Psi and its derivatives there to arbitrary order in (1.1), and choose
P,Q sufficiently large in (1.2). The result is a classical expansion in
integer inverse powers of K starting with 2i alpha.nu, with uniform
arclength-derivative remainders. On alpha.nu>=eta, Z has a negative maximum,
and rapid decay of Psi and arbitrary remainder order give the shadow estimate.

ER06 used a nonresonant integral equation in its exposition. This does not
restrict the physical assertion being imported: ER09 pp.277-278 defines the
source by the exterior PDE, supplies the combined-field equation (2.6), and
explicitly states that the asymptotic derivations do not depend on invertibility
of the simple integral equation. The expansion comes from the exterior
Dirichlet-to-Neumann construction, as explained in the DGS proof, and is valid
for the physical source at all positive real K. There is consequently no
nonresonance restriction in (H1)-(H3).

The underlying Melrose-Taylor result is 'Near peak scattering and the corrected
Kirchhoff approximation for a convex obstacle', Advances in Math. 55 (1985),
242-315, DOI 10.1016/0001-8708(85)90093-3, Theorem 9.27. Its original PDF could
not be retrieved. We import the explicitly stated planar forms and the global
extension proof in ER06/ER09/DGS07 above, not an uninspected original statement.
Taylor's author notes 'Diffraction Effects in the Scattering of Waves', Section
5, give a supporting oscillatory Neumann-operator derivation with the direction
variable retained; their displayed ambient dimension is three and that display
is not used as a planar theorem.

### 4. Uniform pressure limits, including one weight derivative

For a fixed reference body B, scales s in a compact positive interval and
rotations R, exact scaling gives

q_(LsRB)(LsRx)=k V_B(kLs,R^(-1)e_1,x)
                         exp(ikLs(R^(-1)e_1).x).

Define J_(sRB)(sigma,a) by the integral over its illuminated boundary of
exp(2sigma a.y)(a.nu)(e_1.nu)^2. The high-frequency estimates in Section 3
give, uniformly in all these parameters, |a|=1 and 0<=sigma<=S,

P_(LsRB)(sigma/L,a)/(k^2 L) -> 2 J_(sRB)(sigma,a) I_2.     (H4)

The convergence also holds after one sigma derivative. To justify both
claims explicitly, the error in V_B from its leading illuminated value is
uniformly O((kLs)^(-1/3)), and V_B is uniformly bounded. Each quadratic
product of real and imaginary parts therefore differs uniformly by o(1)
from the product for 2i min(alpha.nu,0)exp(i kLs alpha.x). The latter
product is 2 min(alpha.nu,0)^2 I_2 plus a matrix whose entries are real or
imaginary parts of this squared coefficient times exp(2ikLs alpha.x).
For the oscillatory part, remove arclength neighborhoods of fixed small
normal-angle width about the front and back stationary points. Their
contribution is bounded by a constant times this width, uniformly in the
parameters. On the complement the phase derivative is bounded away from
zero, and integration by parts makes the remaining integral O(1/L).
The illuminated coefficient is C^1 and piecewise smooth, with both it and
its first derivative zero at each illumination endpoint, so that splitting
there introduces no boundary term. Compactness and positive curvature make
the bounds uniform in alpha. Taking L to infinity and then the removed
width to zero proves (H4). A sigma derivative inserts the bounded factor
2a.y in every integral. Its first arclength derivative is also uniformly
bounded on this compact parameter set, so the same argument proves the
asserted uniform derivative convergence.

In the far-field normalization
F_B(theta;alpha,K)=lim_(r->infinity) sqrt(r)exp(-iKr)s_B(r theta), the full
outgoing single-layer representation is

F_B(-alpha;alpha,K)=-c_K K integral_boundary(B)
                  exp(2iK alpha.x)V_B(K,alpha,x)ds,
c_K=exp(i pi/4)/sqrt(8pi K).

The front stationary point x_f is unique and its phase alpha.x has second
arclength derivative 1/rho_f, where rho_f is its radius of curvature. On a
cutoff about this point, (H3) and one-dimensional stationary phase give

integral exp(2iK alpha.x)V_B ds
 =-2i exp(2iK alpha.x_f+i pi/4)sqrt(pi rho_f/K)+o(K^(-1/2)).

The back stationary point contributes O(K^(-N)) for every N by (H3). On the
rest, one integration by parts and (H2) give O(K^(-1)). Smooth positive
curvature and the direction-uniform estimates permit all cutoffs and bounds
to be chosen uniformly in alpha. Thus

|F_B(-alpha;alpha,K)|^2 ->rho_f(alpha)/2.                 (H5)

Scaling and rotation give
F_(LsRB)(theta;e_1,k)=sqrt(Ls)F_B(R^(-1)theta;R^(-1)e_1,kLs).

### 5. Exact physical zero rows

For z=(s,phi,psi) near z_0=(1,0,0), use the two actual obstacles
Ls R_phi B_+ and L R_psi B_-. Define a real three-component map G_L by

G_L,1=-tr[P_(LsR_phiB_+)(0,e_1)-P_(LR_psiB_-)(0,e_1)]/(4k^2 L),
G_L,2= tr[P_(LsR_phiB_+)(0,e_2)-P_(LR_psiB_-)(0,e_2)]/(4k^2 L),
G_L,3=2[|F_(LsR_phiB_+)(-e_1)|^2-|F_(LR_psiB_-)(-e_1)|^2]/L.

By (H4)-(H5) these maps converge uniformly on a fixed compact parameter
neighborhood to

G(s,phi,psi)=(s g_+(phi)-g_-(psi),
             s ell_+(phi)-ell_-(psi),
             s rho_+(phi)-rho_-(psi)).

The maps G_L are continuous. One can see the required continuity entirely
on the two fixed boundaries after scaling and rotation. For fixed positive
frequency K the combined potential D_K-iK S_K gives the boundary operator
(1/2)I+K_K-iK S_K on a smooth-boundary trace space. Here S_K is the
single-layer operator, D_K the double-layer potential, and K_K its boundary
operator for (i/4)H_0^(1)(K|x-y|). This operator is Fredholm of index zero.
If its homogeneous Dirichlet equation holds, exterior outgoing uniqueness
makes the exterior field zero. The jump relations give a homogeneous
interior impedance condition; its imaginary Green identity makes its
boundary trace zero. Its normal trace then vanishes, and Cauchy uniqueness
gives zero interior field. The potential jump is the density, so the density
is zero. Consequently the boundary operator is invertible at every real
K>0, including interior Dirichlet resonances. Its kernels and the incident
trace depend continuously on K and incidence direction as operators on the
fixed trace spaces. Continuity of inversion and of the layer trace maps
therefore gives continuity of the actual q,F and G_L.

The geometric identities give G(z_0)=0 and

DG(z_0)=[[4/3,0,0],[0,4epsilon,0],[1,0,12delta]],
det DG(z_0)=64epsilon delta>0.                           (H6)

By the finite-dimensional inverse function theorem take a local inverse
Phi of G, defined on a closed ball |w|<=r_0 centered at zero, with Phi(0)=z_0.
The continuous map w -> w-G_L(Phi(w)) has supremum norm tending to zero
uniformly on that ball. For sufficiently large L it maps the ball to itself.
Brouwer's fixed-point theorem supplies a fixed point w_L. Then
G_L(Phi(w_L))=0 and |w_L| tends to zero. Write
(s_L,phi_L,psi_L)=Phi(w_L); these parameters tend to (1,0,0).

The exact two trace pressures and the exact squared backscatter moduli now
coincide. By (H5) the common backscatter modulus is nonzero for large L.
If B is translated by v e_1, substitution in the forward problem gives

U_(B+ve_1)(x)=exp(ikv)U_B(x-ve_1),
q_(B+ve_1)(x+ve_1)=exp(ikv)q_B(x),
F_(B+ve_1)(theta)=exp(ikv(1-theta.e_1))F_B(theta).

Choose v_L in [-pi/(2k),pi/(2k)] so that translation of the outer obstacle
aligns the two complex backscatter values. Moduli of far fields, and hence
the radiation-momentum vectors, are unchanged. Define

D_L=L R_psi_L B_-,
Omega_L=Ls_L R_phi_L B_++v_L e_1.

The disk containments after (G10), s_L->1 and boundedness of v_L prove
closure(D_L) is contained in Omega_L for all sufficiently large L.
They have positive curvature, connected boundaries and connected exteriors.
Fact f6548348a72fbee7 applies to the exact force traces and the exact complex
backscatter. It yields P_Omega_L(0,a)=P_D_L(0,a) for every unit a, in the
original common coefficient-one phase convention.

### 6. Positivity down to arbitrarily small positive weights

Let
A_L(sigma,a)=[P_Omega_L(sigma/L,a)-P_D_L(sigma/L,a)]/(k^2 L).
By (H4), the convergence of the three parameters, and the uniform weight
derivative convergence, before translation this expression and its sigma
derivative converge uniformly on [0,S] times S^1 to

2[J_+(sigma,a)-J_-(sigma,a)] I_2.

Translation of the outer obstacle multiplies its pressure by
exp(2sigma v_L(a.e_1)/L) and conjugates its real phase matrix by the
orthogonal rotation induced by exp(ikv_L). The exponential multiplier tends
uniformly to one and its sigma derivative tends uniformly to zero. The
leading matrix and its sigma derivative in (H4) are scalar multiples of I_2,
so conjugation preserves these limits even if v_L does not converge.
Thus the claimed C^1 convergence in sigma holds also for A_L.

Both A_L(0,a) and the limiting difference at sigma=0 are exactly zero. The
fundamental theorem of calculus consequently gives the stronger uniform
quotient convergence

A_L(sigma,a)/sigma
 =integral_0^1 partial_sigma A_L(u sigma,a)du
 -> 2[J_+(sigma,a)-J_-(sigma,a)]/sigma I_2,                (H7)

including the continuous values at sigma=0. By (G10) the smaller eigenvalue
of the limiting matrix is at least m_S. Increase L_0 so that the operator
norm error in (H7) is less than m_S/2 for every L>=L_0. Then
A_L(sigma,a)>= (m_S/2)sigma I_2 for 0<sigma<=S and every a.
Setting sigma=L tau gives (T) with c=m_S/2.

The defining boundary integrals are differentiable at tau=0 on compact smooth
walls, with derivative 2K_L(a). Taking the limit of (T)/(2tau) gives
K_L(a)>=(c/2)k^2 L^2 I_2, proving its strict positive definiteness.

Finally rotate both obstacles by a fixed orthogonal rotation taking e_1 to d.
The incident coefficient stays one, and all directions a are carried
bijectively to all directions. This proves the statement for general d.

### Scope

The all-weight model identity (G7) is an internal construction tool. Only
uniform convergence on each fixed compact sigma interval was proved for the
physical fields. Neither the pointwise positivity of T nor that compact
convergence justifies sending S to infinity with L. No equality of full far
fields has been imposed or sought. This theorem supplies exact actual-source
zero rows with positive first moments and a continuum of positive finite
weights, but does not settle the universal pressure-separation question.

Exploratory symbolic computation suggested the matrix factorization in (G4).
The proof relies on the displayed polynomial identities and the exact
Bernstein certificate (G5), not on a floating quadrature or a rerun of code.
