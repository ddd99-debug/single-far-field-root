started_at_utc: 2026-10-21T12:06:01.484472+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a15e5a-aa2f-7d40-a400-5f91104ac958
--------
user
Run_id: 20261021T120601Z_774e2f42aa04. Statement: Fix k>0, a unit vector d in R^2, and a real number S>0. For a nonempty bounded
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
on S. The conclusion does not cover tau>S/L, or a parameter S that grows with L.. Proof:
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

Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T120601Z_774e2f42aa04/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, validate the cited fact and external results, and write the verdict JSON to the requested path. All mathematical checks will use text-only reasoning.
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的2维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

2026-10-21 main-session 明确指令已登记：读取 AGENTS.md 并开始执行；当前持续研究授权生效。

## 当前并行预算：用户明确扩容（2026-10-21 12:02UTC）

用户原话与完整执行指令已追加INSTRUCTIONS.md；本项目入口materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md已读。此条**显式取代**此前先两名研究角色、最多四个模型角色以及历史补充中的不扩并行限制。

- 本项目目标且最多同时6名研究角色，证明工人和原生pharos sub助手合计；参考3工人＋3助手，main按独立问题调整。加main1名、在途verifier至多1名，总模型角色上限8。数字为运维实施预算，不冒充用户逐字指定。
- 在当前自然控制点立即实际启动多条非重复任务，不等下一心跳；保留有价值在途工作。工人逐个完整TASK后assign/start，助手只用原生pharos sub，不能批量恢复旧任务。已在途角色计入6名。
- 每个新增任务标出具体历史来源、已付结论、正面机制、已失败路径、新缺口和兄弟任务边界；历史完整原审查仍为高可信基线，无默认整库重证。只对实际新证明依赖作必要gate。
- 同一Goal/PROBLEM/模型/账号、单在途验证、human-closed物理构造限制与共享计算限额不变。main实际安排并写PARALLEL_EXPANSION_ACK_20261021.md。只有真实限流/资源/后端故障才据证据调整，不能沿用旧上限永久退回2名。

## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）

用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。

- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。此项已完成完整原件阅读与机制接续。不打断在途验证、不新建Goal、不重开物理反例构造仍有效；原不增加角色限制已由12:02UTC新指令取代。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。这是独立二维项目与空的原生事实图，但已有Rethlas二维R001—R017数学历史。先从R017精确断点接续，不把三维名称当二维分类。核对Jordan拓扑、全比较域隐藏流体和远场常数。legacy-3d-facts-source仅是可审的三维来源，不是二维接受。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 材料是来源，不是原生接受。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明和真实审查范围、证据等级、第一未证箭头。已固定174个分支；默认main不是全部历史。
5. 新的可用前提须走合法本项目fact_submit。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。ops未手改任何事实图或全局/工人私有记忆。
6. R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 当前并行采用上述12:02扩容：目标/上限6研究角色、总模型上限8、每项目最多1在途验证。原2研究/4模型配置已被明确取代。工人与原生pharos sub的组合由main依据承重问题决定；逐个更新任务后启动，禁止整批恢复旧任务、过期deadline或旧roundcap。未用容量须写具体原因，不能因为旧限制而空置。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动回执LAUNCH_ACK_20261021.md保留为历史；当前扩容另写PARALLEL_EXPANSION_ACK_20261021.md，列实际角色/问题、历史入口与未用容量的具体原因。回执不是数学结果；随后持续研究，不因完成回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

### 文献版本审计补记（main检索记录，非新增用户原话）

- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。

exec
/bin/bash -lc 'cat ../fact_graph/facts/f6548348a72fbee7.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: f6548348a72fbee7
problem_id: sff2d-connected
author: max
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "local-R017-P002", "authors": ["Rethlas R017 P002 author"], "title": "P002 — spatial exponential conjugation on the actual two-wall field", "year": 2026, "cited_for": "Historical provenance of matched finite-weight pressure and outer nonzero-trace terms, reconstructed in full here; no arXiv identifier or native predecessor.", "paper_id": "local-R017-P002", "sha256": "3ea27cdb59c6107c66af1f783d04c115a148f521a9918a823c9d89416e5e2e9c", "source_path": "materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/results/frozen/P_002/P002/PERSONAL_DERIVATION.md", "theorem_id": "Sections 3-4"}, {"key": "local-R017-MAIN003", "authors": ["Rethlas R017 MAIN003 author"], "title": "R017 MAIN003 — actual-source adjudication after the nonleading challenge", "year": 2026, "cited_for": "Historical full actual-source mismatch correction; present proof derives its stress formulation rather than relying on author status.", "paper_id": "local-R017-MAIN003", "source_path": "materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/results/frozen/MAIN_003/MAIN003/PERSONAL_ADJUDICATION.md", "theorem_id": "Section 3, equations (3.6)-(3.8)"}, {"key": "local-R001-FULL-SOURCE", "authors": ["Rethlas CB2D R001 main author"], "title": "二维完整原源的平移—旋转辐射矩阵严格性", "year": 2026, "cited_for": "Historical source/force normalization, independently recomputed in the submitted proof for F_new=c_k F_old.", "paper_id": "local-R001-FULL-SOURCE", "source_path": "materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/input/references/R001_FULL_SOURCE.md", "theorem_id": "二维完整源常数、光学定理与前向费用"}]
---

## statement
Fix a real number k>0 and a unit vector d in R^2. Let D and Omega be nonempty bounded connected open subsets of R^2 with C-infinity one-sided embedded boundaries, connected complete boundaries and connected complete exteriors. Assume closure(D) is contained in Omega. Set Gamma=boundary(D), Sigma=boundary(Omega), and A=Omega\closure(D). For j in {D,Omega}, let U_j(x)=exp(ik d.x)+s_j(x) be its actual sound-soft total field: (Delta+k^2)U_j=0 in G_j=R^2\closure(j), U_j=0 on boundary(j), and s_j satisfies the two-dimensional outgoing Sommerfeld condition. The two problems use the same coefficient-one incident plane wave. Let nu_j point from j into G_j, let q_j=partial_nu_j U_j, and let Q_j=(Re q_j,Im q_j)^T. Let

    F_j(theta)=lim_(r->infinity) sqrt(r) exp(-ikr) s_j(r theta),
    c_k=exp(i*pi/4)/sqrt(8*pi*k),
    M_j=int_(S^1) (d-theta)|F_j(theta)|^2 dtheta.

The measure dtheta is ordinary angular arclength. For each real tau and a in S^1 define the real symmetric matrix

    P_j(tau,a)=int_(boundary j) exp(2tau a.x)(a.nu_j)Q_j Q_j^T ds,
    DeltaP(tau,a)=P_Omega(tau,a)-P_D(tau,a).

Allowing negative tau here only extends the mathematical weight; it changes no physical field. For a real symmetric 2 by 2 matrix B define

    tr(B)=B_11+B_22,
    chi(B)=B_11-B_22+2i B_12.

Let H=(Re U_D,Im U_D)^T on closure(A). On Sigma choose either smooth unit tangent ell and the corresponding arclength derivative partial_s, and put

    T=H|Sigma, N=partial_nu_Omega H|Sigma,
    Q=Q_Omega, S=partial_s T,
    xi=a.x, alpha=a.nu_Omega, beta=a.ell.

For this a set

    S_a=2(partial_a H)(partial_a H)^T
          -sum_(m=1)^2 (partial_(x_m)H)(partial_(x_m)H)^T+k^2 HH^T  on A,
    E_a=alpha(NN^T-QQ^T-SS^T+k^2 TT^T)+beta(NS^T+SN^T)  on Sigma.

Reversing ell changes both beta and S, so E_a does not depend on that choice. Matrix integrals below are entrywise. Write B positive definite (respectively semidefinite) if b^T B b>0 (respectively >=0) for every nonzero real b.

Then the following exact reduction holds.

1. The complete zero-weight matrix has the two encodings

       tr P_j(0,a)=-2k^2 a.M_j,
       chi P_j(0,a)=-2ik(a.d) F_j(-d)/c_k.                 (1)

   Consequently the condition

       DeltaP(0,a)=0 for every a in S^1                 (Z)

   is equivalent to the following four real scalar equalities:

       F_Omega(-d)=F_D(-d),    M_Omega=M_D.              (2)

   It is also equivalent to DeltaP(0,e_1)=DeltaP(0,e_2)=0 for the two standard coordinate unit vectors. No assertion of compatibility or incompatibility of (2) with strict nesting is included.

2. For every real tau, with no condition (Z),

       DeltaP(tau,a)=2tau int_A exp(2tau xi) S_a dx
                       -int_Sigma exp(2tau xi) E_a ds. (3)

   In particular, DeltaP(0,a)=-int_Sigma E_a ds. Under (Z), for every nonzero real tau,

       DeltaP(tau,a)/(2tau)
          =int_A exp(2tau xi) S_a dx
             -int_Sigma rho_tau(xi) E_a ds,             (4)
       rho_tau(t)=(exp(2tau t)-1)/(2tau).

   Thus under (Z), positive definiteness at a specified tau>0 is exactly positive definiteness of the right-hand side of (4), with the actual traces T,N,Q,S retained.

3. Define the first pressure-moment matrix

       K(a)=int_Sigma (a.x)(a.nu_Omega)Q_Omega Q_Omega^T ds
                 -int_Gamma (a.x)(a.nu_D)Q_D Q_D^T ds. (5)

   Its exact bulk and boundary expression, even without (Z), is

       K(a)=int_A S_a dx-int_Sigma xi E_a ds.           (6)

   Under (Z),

       DeltaP(tau,a)=2tau K(a)+O(tau^2)                 (7)

   in matrix operator norm as tau tends to zero. For each fixed a put m(a)=tr K(a) and z(a)=chi K(a). The eigenvalues of K(a) are (m(a)+|z(a)|)/2 and (m(a)-|z(a)|)/2. Therefore:

   - if DeltaP(tau,a) is positive definite for every tau>0, then m(a)>=|z(a)|;
   - if m(a)>|z(a)|, then DeltaP(tau,a) is positive definite for all sufficiently small tau>0;
   - if m(a)<|z(a)|, there is one nonzero real phase vector b for which b^T DeltaP(tau,a)b<0 for all sufficiently small tau>0.

   The first case gives only a necessary condition. Under (Z) adding any real constant to xi in (5) does not change K(a).

4. The stronger condition T=0 on the entire Sigma gives

       DeltaP(tau,a)=4tau int_A
          partial_a(exp(tau a.x)H)
          partial_a(exp(tau a.x)H)^T dx,
          tau>0, a in S^1,                              (8)

   and this matrix is positive definite. Condition (Z) alone is used only to cancel int_Sigma E_a in (4); no conclusion T=0 or sign for the remaining spatial moment is asserted.

These statements retain all physical source modes and require no spectral multiplicity, nonresonance, convexity, source nonvanishing at points, or equality of the full far fields.

## proof
### A. Complete outgoing Green pairings and the four zero-weight observables

We first compute in the stated far-field convention, for one of the two actual obstacles, denoted j. Its material normal is nu and its source is q. The outgoing fundamental solution is

    Phi_k(x,y)=(i/4) H_0^(1)(k|x-y|),
    (Delta_x+k^2)Phi_k(x,y)=-delta_y(x).

Its large-distance expansion for y in a fixed compact set is

    Phi_k(r theta,y)=c_k r^(-1/2)exp(ikr)exp(-ik theta.y)+O(r^(-3/2)),

with differentiated expansions uniform in theta and y on the compact source wall. The exterior Green representation for a smooth outgoing solution z with boundary value f=z|boundary(j) and material-normal derivative g=partial_nu z is

    z(x)=int_(boundary j)[f(y)partial_(nu_y)Phi_k(x,y)-Phi_k(x,y)g(y)]ds_y.

This follows by Green's second identity between the material wall and a large circle, with the small circle around x retained to use the sign (Delta+k^2)Phi=-delta. The outer-circle terms cancel for two outgoing functions as its radius tends to infinity. Hence if H_z is the far field of z,

    H_z(theta)/c_k=int_(boundary j)
            [-ik(theta.nu)f-g]exp(-ik theta.y)ds_y.      (9)

For the actual field, the same representation and the interior Green identity for the entire plane p give U_j=p-int Phi_k q, and consequently

    F_j(theta)/c_k=-int_(boundary j)exp(-ik theta.y)q(y)ds_y.

The compact-wall representations justify the outgoing field expansions and their first derivatives used below. They involve the complete density, without an angular truncation.

At the material wall the scattered field s_j has value -p. Apply Green's identity to z and s_j, both outgoing. The boundary pairing equals the pairing on a large circle with outward radial normal. On that circle the leading terms in z partial_r s_j-s_j partial_r z cancel. The remainders are O(r^(-2)) before arclength integration, and their integrals tend to zero. Thus

    int_(boundary j)(f partial_nu s_j-s_j g)ds=0.

Using s_j=-p and q=partial_nu p+partial_nu s_j, we obtain

    int f q=int(f partial_nu p-p g)=H_z(-d)/c_k.        (10)

The last equality is (9) at theta=-d.

For the pairing with conjugate(s_j), the large-circle integral instead has limit

    lim_(R->infinity) int_(|x|=R)
           [z partial_r conjugate(s_j)-conjugate(s_j)partial_r z]ds
        =-2ik int_(S^1) H_z(theta)conjugate(F_j(theta))dtheta.

Indeed the two differentiated leading factors are -ik and +ik, the product of the two r^(-1/2) amplitudes cancels the arclength factor R, and the integrated remainders tend to zero. Green's identity on the exterior truncation has inner normal -nu, so the material-normal pairing equals this circle limit. Since conjugate(s_j)=-conjugate(p) at the material wall, (9) at theta=d then gives

    int f conjugate(q)=H_z(d)/c_k
                 -2ik int_(S^1)H_z conjugate(F_j).      (11)

Every integral without an indicated boundary in (10)-(11) is over boundary(j). This calculation fixes the normalization and both signs directly.

For a real unit a, use the outgoing field

    z=(partial_a-ik(a.d))s_j
      =(partial_a-ik(a.d))U_j.

The second equality holds because this differential operator annihilates the original p. On the material wall U_j=0 and its tangential derivative is zero, so f=(a.nu)q. Differentiating the complete compact-source representation at infinity shows

    H_z(theta)=ik(a.(theta-d))F_j(theta).

Substituting this expression in (11) gives

    int_(boundary j)(a.nu)|q|^2 ds
        =2k^2 int_(S^1)(a.(theta-d))|F_j(theta)|^2dtheta
        =-2k^2 a.M_j.

Substituting it in (10) gives

    int_(boundary j)(a.nu)q^2 ds=-2ik(a.d)F_j(-d)/c_k.

The trace of Q_j Q_j^T is |q|^2, and its chi-encoding is q^2. This proves (1).

For any real symmetric B, direct solution for its three entries gives

    B=(1/2)[[tr(B)+Re chi(B), Im chi(B)],
             [Im chi(B), tr(B)-Re chi(B)]].             (12)

Consequently B=0 if and only if both encodings vanish. From equality of the traces for all a we get M_Omega=M_D. Taking a=d in equality of chi gives F_Omega(-d)=F_D(-d), because k and c_k are nonzero. Conversely (2) makes both encodings of DeltaP(0,a) zero for every a. Finally P_j(0,a) is linear in the two components of a, so the two coordinate directions are equivalent to all directions. This proves part 1.

### B. The actual mismatch stress and its centered exponential moment

Fix a real column vector b=(b_1,b_2)^T and put h=b^T H on A. It solves (Delta+k^2)h=0. Write t=b^T T, n=b^T N, q=b^T Q, and s=b^T S on Sigma. These are real scalar functions. This use of real phases makes no outgoing assertion about h by itself.

Define a two by two tensor in the spatial coordinate indices i,j by

    sigma_ij(h)=2(partial_i h)(partial_j h)
                   -delta_ij(|grad h|^2-k^2 h^2).

Here delta_ij is the Kronecker symbol. Differentiating and summing over i yields

    sum_i partial_i sigma_ij(h)
       =2(Delta h)(partial_j h)
           +2 sum_i(partial_i h)(partial_i partial_j h)
           -2 sum_i(partial_i h)(partial_j partial_i h)
           +2k^2 h(partial_j h)=0.                     (13)

For a constant unit a and an outward domain normal n_A, its traction contracted with a is

    a.sigma(h)n_A
       =2(partial_a h)(partial_(n_A)h)
              -(a.n_A)(|grad h|^2-k^2 h^2).             (14)

The boundary of A has n_A=-nu_D on Gamma and n_A=nu_Omega on Sigma. At Gamma the Dirichlet value h is zero and its tangential derivative is zero, so (14) is

    -(a.nu_D)(b^T Q_D)^2.

At Sigma, grad h=nu_Omega n+ell s and partial_a h=alpha n+beta s. Substitution in (14) gives

    alpha(n^2-s^2+k^2t^2)+2beta n s
       =alpha q^2+b^T E_a b.                           (15)

This explains all terms in E_a, including the actual normal difference, the tangential derivative, and their cross products. In particular n-q is the real phase of the actual normal difference, rather than a freely prescribed density.

Apply the divergence theorem to the vector with components

    exp(2tau a.x) sum_j sigma_ij(h)a_j.

Using (13), its divergence is

    2tau exp(2tau a.x) sum_(i,j) a_i sigma_ij(h)a_j
       =2tau exp(2tau a.x)[2(partial_a h)^2-|grad h|^2+k^2h^2]
       =2tau exp(2tau a.x)b^T S_a b.

The two boundary expressions were computed in (15) and at Gamma. The resulting equality is

    b^T DeltaP(tau,a)b+int_Sigma exp(2tau xi)b^T E_a b ds
       =2tau int_A exp(2tau xi)b^T S_a b dx.

It holds for every real b. Every matrix in this identity is symmetric, and a symmetric matrix with zero quadratic form for every b has zero entries (test the two coordinate vectors and their sum). Therefore (3) holds as a matrix identity for every real tau, including zero. Under (Z), its zero value says int_Sigma E_a=0. Subtract that integral in (3), divide by 2tau, and obtain (4). No exterior limit or weighted outgoing cap occurs in this bounded-domain argument.

For specificity about the physical mismatch, let T_c=U_D|Sigma and let z=U_D-U_Omega on G_Omega. Its incident parts cancel, so z is outgoing; z|Sigma=T_c and partial_nu_Omega z=partial_nu_Omega U_D-q_Omega. If Lambda_out denotes the exterior Dirichlet-to-Neumann map for this actual outer obstacle and the same k, then the latter complex normal difference is Lambda_out T_c. Thus the vectors N-Q in E_a retain precisely the physical response to T_c. No interior inverse or nonresonance is used.

### C. The first moment and the small-weight criterion

Use the same divergence-free stress (13) with the weight xi=a.x, whose gradient is a, instead of the exponential weight. Its volume integral is int_A b^T S_a b. Its two boundary terms are b^T K(a)b+int_Sigma xi b^T E_a b. Polarization gives (6).

All walls and closure(A) are compact and all integrands are smooth. The exponential series therefore converges absolutely and uniformly for tau in any bounded complex disk, after multiplication by each matrix entry. Termwise integration in the defining wall formula is justified. In particular

    DeltaP(tau,a)=DeltaP(0,a)+2tau K(a)+O(tau^2).

For example, let L bound |a.x| on the two walls. The scalar remainder bound

    |exp(2tau a.x)-1-2tau(a.x)|
        <=2tau^2 L^2 exp(2|tau|L)

and the finite integrals of |q_D|^2 and |q_Omega|^2 bound the matrix operator norm of the integrated remainder. This proves (7) under (Z). Formula (6) also follows as the limit of (4), since rho_tau(xi) tends uniformly to xi.

Equation (12) shows that the characteristic roots of K(a) are (m(a)+|z(a)|)/2 and (m(a)-|z(a)|)/2. If DeltaP(tau,a) is positive definite for every positive tau, the norm limit DeltaP(tau,a)/(2tau)->K(a) has nonnegative quadratic form on every real b. Thus the smaller eigenvalue is nonnegative, which is m(a)>=|z(a)|. If the smaller eigenvalue is strictly positive, the norm estimate in (7) shows that DeltaP(tau,a)/(2tau) retains a strictly positive smaller eigenvalue for sufficiently small positive tau. If the smaller eigenvalue is negative, choose a real unit eigenvector b of K(a) for that eigenvalue. Equation (7), divided by 2tau, makes b^T DeltaP(tau,a)b negative for all sufficiently small positive tau. These prove the three alternatives. Replacing xi by xi+c in (5) adds c DeltaP(0,a), proving the final assertion of part 3.

### D. Exactly where the stronger matched-trace identity enters

Suppose T=0 on all of Sigma. The outgoing difference z=U_D-U_Omega in G_Omega has zero Dirichlet data. It is zero there: Green's identity on the exterior truncation gives zero imaginary flux at its outer circle; the outgoing expansion makes its limiting imaginary flux k times the squared L2 norm of its far field. Its far field therefore vanishes. Expanding z outside an enclosing circle in the complete outgoing Fourier-Hankel series, each far-field Fourier coefficient is a nonzero scalar times its corresponding outgoing expansion coefficient, so all coefficients vanish. Continuation of the homogeneous Helmholtz solution in the connected exterior gives z=0. In particular N=Q. Also S=0, and hence E_a=0.

For any real b, h=b^T H now has zero trace on both complete walls. Put xi=a.x and v=exp(tau xi)h. Multiplication of its Helmholtz equation by exp(2tau xi)h followed by integration by parts gives

    int_A exp(2tau xi)(|grad h|^2-k^2h^2)
        =-2tau int_A exp(2tau xi)h partial_a h.          (16)

The divergence theorem applied to a exp(2tau xi)h^2 has zero boundary term, and gives

    int_A exp(2tau xi)h partial_a h
        =-tau int_A exp(2tau xi)h^2.                   (17)

Inserting (16)-(17) in the scalar contraction of int_A exp(2tau xi)S_a shows

    int_A exp(2tau xi)[2(partial_a h)^2-|grad h|^2+k^2h^2]
        =2 int_A |partial_a(exp(tau xi)h)|^2.

Combine this equality with (3) and E_a=0. It proves (8) after polarization.

For strictness, first h is nonzero for each nonzero b. If it vanished on A, real analyticity and connectedness of G_D would make it zero throughout G_D. Real analyticity here follows, for example, by the harmonic lift exp(kt)h(x) in one extra real variable. Choose e perpendicular to d and a real number zeta such that b_1 cos(k zeta)+b_2 sin(k zeta) is nonzero. Along x=zeta d+R e as R tends to infinity, the incident real phase equals that nonzero constant, whereas the scattered real phase tends to zero. This contradicts h=0 in G_D.

If the quadratic form on the right of (8) vanished for a nonzero b, the directional derivative partial_a v would be zero in A. The zero extension of v from A belongs to H1(R^2), has compact support and has no boundary contribution in its first weak derivative, since v has zero value trace on both walls. Its derivative in direction a would therefore be zero on all R^2. On almost every line parallel to a, this H1 function is a one-dimensional Sobolev function with derivative zero, hence constant; compact support makes that constant zero. Thus v=0 and h=0, a contradiction. This proves strict positivity and completes the theorem.


Provenance only, with all relevant identities reconstructed in this proof: local-R017-P002, sections 3-4, originally proves the zero-trace exponential pressure identity; local-R017-MAIN003, section 3, records the full unmatched T,J,T_s correction; local-R001-FULL-SOURCE records the old normalization F_old=F_j/c_k and the corresponding source and force pairings. These unpublished historical sources are not invoked as verified predecessors.

## intuition
The exact zero-weight phase rows are four real far-field conditions. Substituting them into the complete actual-field stress identity cancels only the zeroth mismatch moment, exposing the first pressure moment and its precise positivity test. No physical independence or existence claim is made.

exec
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

exec
/bin/bash -lc 'cat ../fact_graph/facts/20f9e688b3a33c06.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 20f9e688b3a33c06
problem_id: sff2d-connected
author: max
predecessors: [f6548348a72fbee7]
glossary_introduces: {}
external_refs: [{"key": "ER06", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case", "year": 2006, "cited_for": "Full boundary-current expansion with alpha explicitly retained in b_pq(alpha,x), Z(alpha,x), R_PQ(K,alpha,x), with constants C_PQ_gamma. This supplies direction-uniform bounds on each of two fixed positive-curvature planar obstacles; no shape-family uniformity is used.", "local_path": "workers/max/downloads/ecevit-reitich-2006.pdf", "paper_id": "MPI-MiS-preprint-137-2006", "sha256": "7329a1f62c77771c168eda2b138fc0728f64daba7b0f1655f4f70edbecc0f1ad", "theorem_id": "Theorem 2.1; equation (2.12)", "url": "https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf"}, {"key": "ER09", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case", "year": 2009, "cited_for": "Published physical-source definition, all-positive-wavenumber interpretation independent of invertibility of simple integral equation, global corrected Kirchhoff expansion, and leading illuminated coefficient 2i alpha dot nu. Only the single-obstacle m=0 case is used.", "local_path": "workers/max/downloads/ecevit-reitich-2009.pdf", "paper_id": "doi:10.1007/s00211-009-0249-z", "sha256": "a7e8d2b82147906dd6875fe4885d52ad7327aa957d79a9a83952891bbff35c85", "theorem_id": "Theorem 2.1, Corollary 2.1, Theorem 3.3 equation (3.43); sections 2.1-2.2", "url": "https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf"}, {"key": "DGS07", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "cited_for": "Read planar global extension proof and symbol definitions; verifies total-field normal derivative, positive-curvature hypotheses, piecewise illuminated/shadow coefficient, and first arclength-derivative bound. Backscatter magnitude is derived in the present proof from the full source rather than cited separately.", "local_path": "workers/max/downloads/dominguez-graham-smyshlyaev-2007.pdf", "paper_id": "doi:10.1007/s00211-007-0071-4", "sha256": "f274486a07d03f6374124ac4474439db18768ea73fb64d10de163fc71ea36599", "theorem_id": "Section 5, Theorem 5.1, Corollary 5.3 and proof, Theorem 5.4; equations (5.1)-(5.16)", "url": "https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf"}]
---

## statement
Fix a real number k>0 and a unit vector d in R^2. Call an obstacle j admissible if it is a nonempty bounded connected open subset of R^2, its complete boundary is a connected C-infinity one-sided embedded curve, and its complete exterior G_j=R^2\closure(j) is connected. For each admissible j let U_j(x)=exp(ik d.x)+s_j(x) be the independently solved sound-soft total field, where (Delta+k^2)U_j=0 in G_j, U_j=0 on boundary(j), and s_j satisfies the two-dimensional outgoing Sommerfeld radiation condition. Thus every obstacle uses the same fixed k,d and the same incident coefficient one. Let nu_j be the unit normal pointing out of j, put q_j=partial_nu_j U_j and Q_j=(Re q_j,Im q_j)^T, and define, for tau>=0 and v in S^1,
 
P_j(tau,v)=integral_boundary(j) exp(2tau v.x)(v.nu_j)Q_jQ_j^T ds.

A real symmetric matrix B is positive definite if b^T B b>0 for every nonzero b in R^2, and negative definite if b^T B b<0 for every such b. Define C_W to be the following assertion for these fixed k,d: for every pair of admissible obstacles D,Omega with closure(D) contained in Omega, if P_Omega(0,v)=P_D(0,v) for every v in S^1, then P_Omega(tau,v)-P_D(tau,v) is positive definite for every real tau>0 and every v in S^1.

Let a be the rotation of d through +pi/2 and let b=(1,0)^T. Then there exists a real L_0>0 such that for every real L>=L_0 there are admissible C-infinity strictly convex obstacles D_L and Omega_L with everywhere positive curvature and closure(D_L) contained in Omega_L for which

P_Omega_L(0,v)=P_D_L(0,v) for every v in S^1,

while

P_Omega_L(1/(10L),a)-P_D_L(1/(10L),a)

is negative definite. In particular its quadratic form at the fixed real phase vector b is strictly negative at the finite weight tau=1/(10L). Consequently the assertion C_W just defined is false. The proof constructs this family using two fixed reference bodies, rotations, scaling and a bounded translation parallel to d. No equality of the full far fields is assumed.

## proof
The only native predecessor is fact_id f6548348a72fbee7. The following sections form one self-contained construction.

## 1. Analytic input and its required uniformity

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

## 2. Two consequences of the high-frequency input

Here and below I_2 is the 2 by 2 identity. For a compact set of positive scales
s and rotations R, and any fixed real sigma and unit v, (H1) implies uniformly

P_(LsRB)(sigma/L,v)/(k^2 L)
 -> 2 I_2 integral_boundary(sRB),d.nu<0
             exp(2sigma v.x)(v.nu)(d.nu)^2 ds.                 (2.1)

Indeed q_(LsRB)(LsRx)=k V_B(kLs,R^(-1)d,x)
exp(ikLs (R^(-1)d).x). The error in its quadratic products divided by k^2
tends uniformly to zero by (H1). The nonconstant phase part of the quadratic
product has an exp(2ikLs (R^(-1)d).x) factor. Its integral tends to zero uniformly:
remove small normal-angle neighborhoods of the two stationary points, whose
arclengths tend uniformly to zero; on the complement integrate once by parts,
where the phase derivative has a positive uniform lower bound. The illuminated
indicator is harmless since its multiplier (d.nu)^2 vanishes quadratically at
the two illumination endpoints. The surviving phase average is 2(d.nu)^2 I_2.

Use the far-field convention F_B(theta;alpha,K)=lim_(r->infinity)
sqrt(r)exp(-iKr)s_B(r theta). The outgoing single-layer representation gives

F_B(-alpha;alpha,K)=-c_K K integral_boundary(B)
                              exp(2iK alpha.x)V_B(K,alpha,x) ds,
c_K=exp(i pi/4)/sqrt(8pi K).                                 (2.2)

Let x_f(alpha) be the unique front point with nu=-alpha, and let rho_f(alpha)
be the radius of curvature there. At x_f, arclength second derivative of
alpha.x is 1/rho_f. With a smooth cutoff about this point, (H3) and
one-dimensional stationary phase give

integral exp(2iK alpha.x)V_B ds
 = -2i exp(2iK alpha.x_f+i pi/4)sqrt(pi rho_f/K)+o(K^(-1/2)).

The shadow stationary point contributes O(K^(-N)) by (H3). On the rest,
one integration by parts and (H2) give O(K^(-1)); all cutoffs and constants can
be chosen uniformly in alpha. Consequently

|F_B(-alpha;alpha,K)|^2 -> rho_f(alpha)/2                     (2.3)

uniformly in alpha. This derives the normalization directly and does not import
a phase convention from a backscatter theorem. Scaling and rotation give

F_(LsRB)(theta;d,k)=sqrt(Ls) F_B(R^(-1)theta;R^(-1)d,kLs).

## 3. Normal-angle construction of the two fixed bodies

It suffices first to take d=e_1=(1,0) and a=e_2=(0,1). Write
nu(theta)=(-cos(theta),sin(theta)), t(theta)=(sin(theta),cos(theta)).
For a positive smooth pi-periodic function rho on R, define

X_rho(0)=-(1/2) integral_0^pi rho(theta)t(theta)dtheta,
X_rho(theta)=X_rho(0)+integral_0^theta rho(u)t(u)du.

This is a closed centrally symmetric curve with X(theta+pi)=-X(theta), speed
rho(theta), and radius of curvature rho(theta). To check that it bounds a
strictly convex embedded body, fix theta_0. Then

d/dtheta [nu(theta_0).(X(theta)-X(theta_0))]
 =-rho(theta) sin(theta-theta_0).

The support difference decreases strictly on (theta_0,theta_0+pi), then
increases strictly to zero on (theta_0+pi,theta_0+2pi). It is negative at every
intermediate point. Thus every tangent is a strict supporting line and the
curve is the boundary of a smooth strictly convex body. The orientation of
the parametrization is clockwise; nu is the outward normal. Let B_rho denote
the interior.

Define the following integrals on I=[-pi/2,pi/2]:

g(rho)=integral_I rho cos^3(theta)dtheta,
h(rho)=integral_I rho sin(theta)cos^2(theta)dtheta,
W(rho)=integral_I rho cos(theta)dtheta.

The illuminated normal-force integral is (-g,h). If R_phi is the
counterclockwise rotation through phi, the radius in lab normal angle is
rho_phi(theta)=rho(theta+phi). Integration by parts, with vanishing endpoint
terms, proves

d g(rho_phi)/dphi=3h(rho_phi),
d h(rho_phi)/dphi=2W(rho_phi)-3g(rho_phi).                    (3.1)

### Outer reference body

Set epsilon=1/1000 and beta=epsilon^2. On [0,pi/2], choose a smooth function
chi with 0<=chi<=1, chi=1 near 0 and chi=0 for theta>=epsilon, with a smooth
even extension about 0. Choose nonnegative C-infinity bumps f_1 and f_2
supported respectively in (2epsilon,3epsilon) and
(pi/2-3epsilon,pi/2-2epsilon), normalized by integral f_i cos(theta)dtheta=1.
These functions can, for example, be formed from exp(-1/t) for t>0, extended
by zero for t<=0, by translation, multiplication and normalization.

Put r_0=beta+(1-beta)chi,
B_0=integral_0^(pi/2) r_0 cos(theta)dtheta,
I_0=2 integral_0^(pi/2) r_0 cos^3(theta)dtheta,
c_i=integral_0^(pi/2) f_i cos^3(theta)dtheta.
There are unique u,v solving

u+v=2-B_0,
2c_1 u+2c_2 v=4/3-I_0.                                    (3.2)

Here 0<B_0<1/100, 0<I_0<1/50, 99/100<c_1<1,
0<c_2<1/100. The formula
u=[2/3-I_0/2-c_2(2-B_0)]/(c_1-c_2) shows
1/2<u<4/5, and then 1<v<3/2. Define

rho_Omega=r_0+u f_1+v f_2

on the quadrant, reflect evenly about its endpoints, and extend pi-periodically.
It is positive and smooth, equals 1 near theta=0, and defines Omega_0=B_rho_Omega.
It has

rho_Omega(0)=1, rho'_Omega(0)=0,
g_Omega=4/3, h_Omega=0, W_Omega=4.                          (3.3)

Write A=integral_0^(pi/2)rho_Omega sin(theta)dtheta. Its upper halfheight is
integral_0^(pi/2)rho_Omega cos(theta)dtheta=2. Moreover
A>=v cot(3epsilon)>1/(6epsilon)>2. Thus Omega_0 contains the diamond with
vertices (+/-A,0),(0,+/-2), whose inradius 2A/sqrt(A^2+4) is at least sqrt(2).
In particular it contains the open disk of radius sqrt(2).

For theta in [0,pi/2], put Y(theta)=integral_0^theta rho_Omega cos(u)du, so
0<=Y<=2. The nonconstant bumps of rho_Omega all have sin(theta)cos(theta)
<=3epsilon on their supports. Therefore the transverse first moment satisfies

M_Omega=2 integral_0^(pi/2)Y sin(theta)cos^2(theta)rho_Omega dtheta
 <= 24epsilon+4beta/3 < 1/40.                              (3.4)

For the constant beta term use Y<=2 and integral sin(theta)cos^2(theta)=1/3;
for the rest use 2Y<=4 and its cos-weighted total integral <=2.

For any such body B with centered boundary coordinate y, define

J(B)=integral_boundary(B),nu_x<0 exp(y/5) nu_y nu_x^2 ds.

Symmetry of Omega_0 about the x axis gives

J(Omega_0)=2 integral_0^(pi/2)sinh(Y/5) sin(theta)cos^2(theta)rho_Omega dtheta
 <=(1/5)cosh(2/5) M_Omega <1/100,                         (3.5)

using cosh(2/5)<2.

### Inner reference body

Set delta=1/1000 and

rho_D(theta)=1+delta[sin(2theta)-(7/2)sin(4theta)].

This is positive, smooth and pi-periodic. Define D_0=B_rho_D using the centered
construction above. Oddness and direct integrations give

g_D=4/3, W_D=2, h_D=0, rho_D(0)=1, rho'_D(0)=-12delta.     (3.6)

For h_D use integral_I sin(theta)cos^2(theta)sin(2theta)dtheta=8/15 and
integral_I sin(theta)cos^2(theta)sin(4theta)dtheta=16/105; their combination
with coefficient -7/2 is zero. In the normal-angle parametrization the
distance between X_rho_D and the centered unit-circle parametrization is at
most 27delta: the initial-point discrepancy is at most (9/4)pi delta<9delta,
and integration over [0,pi] adds at most (9/2)pi delta<18delta; central symmetry
covers the remaining angles. In particular closure(D_0) is inside the disk
of radius 11/10, strictly inside Omega_0.

For the unit disk C, its transverse moment is pi/8, and sinh(z)>=z gives
J(C)>=pi/40>3/40. On the illuminated interval, |y_D-y_C|<=27delta,
|rho_D-1|<=(9/2)delta and |y_D|<11/10. Since exp(11/50)<2, the mean-value
inequality gives

|exp(y_D/5)rho_D-exp(y_C/5)|
 <=9delta+(54/5)delta<21delta.

As integral_I |sin(theta)|cos^2(theta)dtheta=2/3, it follows that

|J(D_0)-J(C)|<14delta,
J(Omega_0)-J(D_0)<-1/20.                                  (3.7)

## 4. Exact balancing of three real observables

For parameters z=(s,phi,psi) close to z_0=(1,0,0), with s>0, use the actual
obstacles Ls R_phi Omega_0 and L R_psi D_0 at the original k,d=e_1. Define
the continuous map G_L(z) in R^3 by

G_L,1= -tr[P_(LsR_phiOmega_0)(0,e_1)-P_(LR_psiD_0)(0,e_1)]/(4k^2 L),
G_L,2=  tr[P_(LsR_phiOmega_0)(0,e_2)-P_(LR_psiD_0)(0,e_2)]/(4k^2 L),
G_L,3= 2[|F_(LsR_phiOmega_0)(-e_1)|^2-|F_(LR_psiD_0)(-e_1)|^2]/L.

By (2.1),(2.3) these maps converge uniformly on a fixed parameter neighborhood to

G(s,phi,psi)=(s g_Omega(phi)-g_D(psi),
              s h_Omega(phi)-h_D(psi),
              s rho_Omega(phi)-rho_D(psi)).                 (4.1)

All scattering data in G_L are those of the full physical sources. Continuity
in the finite parameters follows, after the exact scaling and rotation
relations, from continuity of the fixed-obstacle forward problem in positive
wavenumber and incident direction. One justification is the indirect
combined-layer representation s=(D_K-iK S_K)mu on the fixed smooth boundary,
with boundary operator A_K=(1/2)I+K_K-iK S_K. Here S_K,D_K are the single- and
double-layer potentials for (i/4)H_0^(1)(K|x-y|), and K_K is the boundary
double-layer operator. A_K is Fredholm of index zero on smooth-boundary trace
spaces. If A_K mu=0, the resulting exterior radiating field is zero by exterior
Dirichlet uniqueness. Its interior trace obeys an impedance condition with
coefficient iK (up to the choice of jump sign). The imaginary part of Green's
identity makes its boundary trace zero; its normal trace is then zero, and
interior Cauchy uniqueness gives the zero interior field. The jump in the
potential is mu, hence mu=0. Therefore A_K is invertible for every real K>0.
Its kernels and the incident boundary data depend continuously on (K,alpha),
as bounded maps on the fixed trace spaces, so local continuity of inversion
and of the layer trace maps gives continuity of q and F, hence of G_L. This
argument uses no interior nonresonance condition.

Equations (3.1),(3.3),(3.6) show G(z_0)=0 and

DG(z_0) = [[4/3,0,0],[0,4,0],[1,0,12delta]],
det DG(z_0)=64delta>0.                                    (4.2)

For completeness, uniform convergence suffices; no convergence of derivatives
of G_L is needed. By the finite-dimensional inverse function theorem take a
smooth local inverse Phi of G, mapping a closed ball |w|<=r about zero into
the parameter neighborhood and satisfying Phi(0)=z_0. Define

H_L(w)=w-G_L(Phi(w)).

Uniform convergence implies sup_(|w|<=r)|H_L(w)|=epsilon_L->0. For large L,
H_L maps this closed ball to itself. The Brouwer fixed-point theorem supplies
w_L=H_L(w_L), so G_L(Phi(w_L))=0. Moreover |w_L|<=epsilon_L implies
z_L=Phi(w_L)->z_0. Denote its coordinates s_L,phi_L,psi_L. For these parameters
both exact force traces coincide and the exact backscatter magnitudes coincide.
The common magnitude is nonzero for large L by (2.3).

## 5. Exact phase alignment, nesting, and finite negative weight

If an obstacle B is translated by t d, direct substitution into the forward
problem and exterior uniqueness give

U_(B+td)(x)=exp(ikt)U_B(x-td),
q_(B+td)(x+td)=exp(ikt)q_B(x),
F_(B+td)(theta;d,k)=exp(ik t(1-theta.d))F_B(theta;d,k).      (5.1)

The far-field modulus and the two force traces are unchanged. Equal nonzero
backscatter magnitudes permit a t_L in [-pi/(2k),pi/(2k)] such that

exp(2ik t_L) F_(Ls_LR_phi_LOmega_0)(-d)
               =F_(LR_psi_LD_0)(-d).

Set D_L=LR_psi_L D_0 and Omega_L=Ls_LR_phi_L Omega_0+t_L d.
The outer body contains the disk centered at t_Ld of radius sqrt(2)Ls_L;
the inner body is contained in the centered disk of radius (11/10)L. Since
s_L->1 and t_L is bounded independently of L, closure(D_L) is contained in
Omega_L for all sufficiently large L. Both boundaries and full exteriors
are connected, and the obstacles have all required smoothness and curvature.

Fact f6548348a72fbee7 proves that exact equality of the two force traces and
of the complex backscatter is equivalent to equality of the full zero-weight
phase matrices for every direction. Thus the antecedent of C_W holds exactly.

For tau=1/(10L), (2.1),(3.7) and z_L->z_0 give, before the translation,

Delta P(tau,e_2)/(k^2L)
 ->2[J(Omega_0)-J(D_0)]I_2,

with limiting scalar less than -1/10. For the translation in (5.1), e_2.d=0
means the exponential weight is unchanged. Multiplication of q by exp(ikt_L)
conjugates its real phase matrix by an orthogonal rotation. Each individual
matrix in (2.1) has a scalar limit, so this conjugation, even without convergence
of t_L, preserves the same limit and the error in operator norm. Consequently
the displayed pressure difference is negative definite for every sufficiently
large L. This also proves the strict inequality for the fixed real phase
vector b=(1,0)^T.

Finally, for general d rotate both constructed bodies by the fixed rotation
taking e_1 to d. The coefficient-one incident field and the pressure identities
transform exactly by this spatial rotation, while the real phase coordinates
remain unchanged. The witness direction is a=R_(pi/2)d and tau=1/(10L).

## Scope and audit status

The geometric construction, nonsingular balancing map, bounded phase alignment,
and matrix-sign margin are internal steps of this one candidate counterexample
theorem; none is being used as a separate unverified fact. The analytic input
has been reduced to the parameter-explicit full-source expansion (1.1)-(1.2),
with its planar meaning and published global proof stated in Section 1. All
exact observables are evaluated at the original fixed k,d and coefficient-one
wave. Large K occurs only after rescaling the constructed obstacles. No
numerical computation, source projection, or additional measurement is used.

## intuition
Construct two nested fixed convex bodies with identical leading drag and front curvature but a negative transverse weighted pressure. Three small rotation/scale parameters make the three real observables exactly equal by a uniform-asymptotic fixed-point argument; a bounded longitudinal translation aligns the remaining complex phase exactly. The complete phase matrices then match at zero weight by the accepted predecessor while their finite-weight difference is negative definite.

exec
/bin/bash -lc 'cat ../fact_graph/facts/f6548348a72fbee7.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: f6548348a72fbee7
problem_id: sff2d-connected
author: max
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "local-R017-P002", "authors": ["Rethlas R017 P002 author"], "title": "P002 — spatial exponential conjugation on the actual two-wall field", "year": 2026, "cited_for": "Historical provenance of matched finite-weight pressure and outer nonzero-trace terms, reconstructed in full here; no arXiv identifier or native predecessor.", "paper_id": "local-R017-P002", "sha256": "3ea27cdb59c6107c66af1f783d04c115a148f521a9918a823c9d89416e5e2e9c", "source_path": "materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/results/frozen/P_002/P002/PERSONAL_DERIVATION.md", "theorem_id": "Sections 3-4"}, {"key": "local-R017-MAIN003", "authors": ["Rethlas R017 MAIN003 author"], "title": "R017 MAIN003 — actual-source adjudication after the nonleading challenge", "year": 2026, "cited_for": "Historical full actual-source mismatch correction; present proof derives its stress formulation rather than relying on author status.", "paper_id": "local-R017-MAIN003", "source_path": "materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/results/frozen/MAIN_003/MAIN003/PERSONAL_ADJUDICATION.md", "theorem_id": "Section 3, equations (3.6)-(3.8)"}, {"key": "local-R001-FULL-SOURCE", "authors": ["Rethlas CB2D R001 main author"], "title": "二维完整原源的平移—旋转辐射矩阵严格性", "year": 2026, "cited_for": "Historical source/force normalization, independently recomputed in the submitted proof for F_new=c_k F_old.", "paper_id": "local-R001-FULL-SOURCE", "source_path": "materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/input/references/R001_FULL_SOURCE.md", "theorem_id": "二维完整源常数、光学定理与前向费用"}]
---

## statement
Fix a real number k>0 and a unit vector d in R^2. Let D and Omega be nonempty bounded connected open subsets of R^2 with C-infinity one-sided embedded boundaries, connected complete boundaries and connected complete exteriors. Assume closure(D) is contained in Omega. Set Gamma=boundary(D), Sigma=boundary(Omega), and A=Omega\closure(D). For j in {D,Omega}, let U_j(x)=exp(ik d.x)+s_j(x) be its actual sound-soft total field: (Delta+k^2)U_j=0 in G_j=R^2\closure(j), U_j=0 on boundary(j), and s_j satisfies the two-dimensional outgoing Sommerfeld condition. The two problems use the same coefficient-one incident plane wave. Let nu_j point from j into G_j, let q_j=partial_nu_j U_j, and let Q_j=(Re q_j,Im q_j)^T. Let

    F_j(theta)=lim_(r->infinity) sqrt(r) exp(-ikr) s_j(r theta),
    c_k=exp(i*pi/4)/sqrt(8*pi*k),
    M_j=int_(S^1) (d-theta)|F_j(theta)|^2 dtheta.

The measure dtheta is ordinary angular arclength. For each real tau and a in S^1 define the real symmetric matrix

    P_j(tau,a)=int_(boundary j) exp(2tau a.x)(a.nu_j)Q_j Q_j^T ds,
    DeltaP(tau,a)=P_Omega(tau,a)-P_D(tau,a).

Allowing negative tau here only extends the mathematical weight; it changes no physical field. For a real symmetric 2 by 2 matrix B define

    tr(B)=B_11+B_22,
    chi(B)=B_11-B_22+2i B_12.

Let H=(Re U_D,Im U_D)^T on closure(A). On Sigma choose either smooth unit tangent ell and the corresponding arclength derivative partial_s, and put

    T=H|Sigma, N=partial_nu_Omega H|Sigma,
    Q=Q_Omega, S=partial_s T,
    xi=a.x, alpha=a.nu_Omega, beta=a.ell.

For this a set

    S_a=2(partial_a H)(partial_a H)^T
          -sum_(m=1)^2 (partial_(x_m)H)(partial_(x_m)H)^T+k^2 HH^T  on A,
    E_a=alpha(NN^T-QQ^T-SS^T+k^2 TT^T)+beta(NS^T+SN^T)  on Sigma.

Reversing ell changes both beta and S, so E_a does not depend on that choice. Matrix integrals below are entrywise. Write B positive definite (respectively semidefinite) if b^T B b>0 (respectively >=0) for every nonzero real b.

Then the following exact reduction holds.

1. The complete zero-weight matrix has the two encodings

       tr P_j(0,a)=-2k^2 a.M_j,
       chi P_j(0,a)=-2ik(a.d) F_j(-d)/c_k.                 (1)

   Consequently the condition

       DeltaP(0,a)=0 for every a in S^1                 (Z)

   is equivalent to the following four real scalar equalities:

       F_Omega(-d)=F_D(-d),    M_Omega=M_D.              (2)

   It is also equivalent to DeltaP(0,e_1)=DeltaP(0,e_2)=0 for the two standard coordinate unit vectors. No assertion of compatibility or incompatibility of (2) with strict nesting is included.

2. For every real tau, with no condition (Z),

       DeltaP(tau,a)=2tau int_A exp(2tau xi) S_a dx
                       -int_Sigma exp(2tau xi) E_a ds. (3)

   In particular, DeltaP(0,a)=-int_Sigma E_a ds. Under (Z), for every nonzero real tau,

       DeltaP(tau,a)/(2tau)
          =int_A exp(2tau xi) S_a dx
             -int_Sigma rho_tau(xi) E_a ds,             (4)
       rho_tau(t)=(exp(2tau t)-1)/(2tau).

   Thus under (Z), positive definiteness at a specified tau>0 is exactly positive definiteness of the right-hand side of (4), with the actual traces T,N,Q,S retained.

3. Define the first pressure-moment matrix

       K(a)=int_Sigma (a.x)(a.nu_Omega)Q_Omega Q_Omega^T ds
                 -int_Gamma (a.x)(a.nu_D)Q_D Q_D^T ds. (5)

   Its exact bulk and boundary expression, even without (Z), is

       K(a)=int_A S_a dx-int_Sigma xi E_a ds.           (6)

   Under (Z),

       DeltaP(tau,a)=2tau K(a)+O(tau^2)                 (7)

   in matrix operator norm as tau tends to zero. For each fixed a put m(a)=tr K(a) and z(a)=chi K(a). The eigenvalues of K(a) are (m(a)+|z(a)|)/2 and (m(a)-|z(a)|)/2. Therefore:

   - if DeltaP(tau,a) is positive definite for every tau>0, then m(a)>=|z(a)|;
   - if m(a)>|z(a)|, then DeltaP(tau,a) is positive definite for all sufficiently small tau>0;
   - if m(a)<|z(a)|, there is one nonzero real phase vector b for which b^T DeltaP(tau,a)b<0 for all sufficiently small tau>0.

   The first case gives only a necessary condition. Under (Z) adding any real constant to xi in (5) does not change K(a).

4. The stronger condition T=0 on the entire Sigma gives

       DeltaP(tau,a)=4tau int_A
          partial_a(exp(tau a.x)H)
          partial_a(exp(tau a.x)H)^T dx,
          tau>0, a in S^1,                              (8)

   and this matrix is positive definite. Condition (Z) alone is used only to cancel int_Sigma E_a in (4); no conclusion T=0 or sign for the remaining spatial moment is asserted.

These statements retain all physical source modes and require no spectral multiplicity, nonresonance, convexity, source nonvanishing at points, or equality of the full far fields.

## proof
### A. Complete outgoing Green pairings and the four zero-weight observables

We first compute in the stated far-field convention, for one of the two actual obstacles, denoted j. Its material normal is nu and its source is q. The outgoing fundamental solution is

    Phi_k(x,y)=(i/4) H_0^(1)(k|x-y|),
    (Delta_x+k^2)Phi_k(x,y)=-delta_y(x).

Its large-distance expansion for y in a fixed compact set is

    Phi_k(r theta,y)=c_k r^(-1/2)exp(ikr)exp(-ik theta.y)+O(r^(-3/2)),

with differentiated expansions uniform in theta and y on the compact source wall. The exterior Green representation for a smooth outgoing solution z with boundary value f=z|boundary(j) and material-normal derivative g=partial_nu z is

    z(x)=int_(boundary j)[f(y)partial_(nu_y)Phi_k(x,y)-Phi_k(x,y)g(y)]ds_y.

This follows by Green's second identity between the material wall and a large circle, with the small circle around x retained to use the sign (Delta+k^2)Phi=-delta. The outer-circle terms cancel for two outgoing functions as its radius tends to infinity. Hence if H_z is the far field of z,

    H_z(theta)/c_k=int_(boundary j)
            [-ik(theta.nu)f-g]exp(-ik theta.y)ds_y.      (9)

For the actual field, the same representation and the interior Green identity for the entire plane p give U_j=p-int Phi_k q, and consequently

    F_j(theta)/c_k=-int_(boundary j)exp(-ik theta.y)q(y)ds_y.

The compact-wall representations justify the outgoing field expansions and their first derivatives used below. They involve the complete density, without an angular truncation.

At the material wall the scattered field s_j has value -p. Apply Green's identity to z and s_j, both outgoing. The boundary pairing equals the pairing on a large circle with outward radial normal. On that circle the leading terms in z partial_r s_j-s_j partial_r z cancel. The remainders are O(r^(-2)) before arclength integration, and their integrals tend to zero. Thus

    int_(boundary j)(f partial_nu s_j-s_j g)ds=0.

Using s_j=-p and q=partial_nu p+partial_nu s_j, we obtain

    int f q=int(f partial_nu p-p g)=H_z(-d)/c_k.        (10)

The last equality is (9) at theta=-d.

For the pairing with conjugate(s_j), the large-circle integral instead has limit

    lim_(R->infinity) int_(|x|=R)
           [z partial_r conjugate(s_j)-conjugate(s_j)partial_r z]ds
        =-2ik int_(S^1) H_z(theta)conjugate(F_j(theta))dtheta.

Indeed the two differentiated leading factors are -ik and +ik, the product of the two r^(-1/2) amplitudes cancels the arclength factor R, and the integrated remainders tend to zero. Green's identity on the exterior truncation has inner normal -nu, so the material-normal pairing equals this circle limit. Since conjugate(s_j)=-conjugate(p) at the material wall, (9) at theta=d then gives

    int f conjugate(q)=H_z(d)/c_k
                 -2ik int_(S^1)H_z conjugate(F_j).      (11)

Every integral without an indicated boundary in (10)-(11) is over boundary(j). This calculation fixes the normalization and both signs directly.

For a real unit a, use the outgoing field

    z=(partial_a-ik(a.d))s_j
      =(partial_a-ik(a.d))U_j.

The second equality holds because this differential operator annihilates the original p. On the material wall U_j=0 and its tangential derivative is zero, so f=(a.nu)q. Differentiating the complete compact-source representation at infinity shows

    H_z(theta)=ik(a.(theta-d))F_j(theta).

Substituting this expression in (11) gives

    int_(boundary j)(a.nu)|q|^2 ds
        =2k^2 int_(S^1)(a.(theta-d))|F_j(theta)|^2dtheta
        =-2k^2 a.M_j.

Substituting it in (10) gives

    int_(boundary j)(a.nu)q^2 ds=-2ik(a.d)F_j(-d)/c_k.

The trace of Q_j Q_j^T is |q|^2, and its chi-encoding is q^2. This proves (1).

For any real symmetric B, direct solution for its three entries gives

    B=(1/2)[[tr(B)+Re chi(B), Im chi(B)],
             [Im chi(B), tr(B)-Re chi(B)]].             (12)

Consequently B=0 if and only if both encodings vanish. From equality of the traces for all a we get M_Omega=M_D. Taking a=d in equality of chi gives F_Omega(-d)=F_D(-d), because k and c_k are nonzero. Conversely (2) makes both encodings of DeltaP(0,a) zero for every a. Finally P_j(0,a) is linear in the two components of a, so the two coordinate directions are equivalent to all directions. This proves part 1.

### B. The actual mismatch stress and its centered exponential moment

Fix a real column vector b=(b_1,b_2)^T and put h=b^T H on A. It solves (Delta+k^2)h=0. Write t=b^T T, n=b^T N, q=b^T Q, and s=b^T S on Sigma. These are real scalar functions. This use of real phases makes no outgoing assertion about h by itself.

Define a two by two tensor in the spatial coordinate indices i,j by

    sigma_ij(h)=2(partial_i h)(partial_j h)
                   -delta_ij(|grad h|^2-k^2 h^2).

Here delta_ij is the Kronecker symbol. Differentiating and summing over i yields

    sum_i partial_i sigma_ij(h)
       =2(Delta h)(partial_j h)
           +2 sum_i(partial_i h)(partial_i partial_j h)
           -2 sum_i(partial_i h)(partial_j partial_i h)
           +2k^2 h(partial_j h)=0.                     (13)

For a constant unit a and an outward domain normal n_A, its traction contracted with a is

    a.sigma(h)n_A
       =2(partial_a h)(partial_(n_A)h)
              -(a.n_A)(|grad h|^2-k^2 h^2).             (14)

The boundary of A has n_A=-nu_D on Gamma and n_A=nu_Omega on Sigma. At Gamma the Dirichlet value h is zero and its tangential derivative is zero, so (14) is

    -(a.nu_D)(b^T Q_D)^2.

At Sigma, grad h=nu_Omega n+ell s and partial_a h=alpha n+beta s. Substitution in (14) gives

    alpha(n^2-s^2+k^2t^2)+2beta n s
       =alpha q^2+b^T E_a b.                           (15)

This explains all terms in E_a, including the actual normal difference, the tangential derivative, and their cross products. In particular n-q is the real phase of the actual normal difference, rather than a freely prescribed density.

Apply the divergence theorem to the vector with components

    exp(2tau a.x) sum_j sigma_ij(h)a_j.

Using (13), its divergence is

    2tau exp(2tau a.x) sum_(i,j) a_i sigma_ij(h)a_j
       =2tau exp(2tau a.x)[2(partial_a h)^2-|grad h|^2+k^2h^2]
       =2tau exp(2tau a.x)b^T S_a b.

The two boundary expressions were computed in (15) and at Gamma. The resulting equality is

    b^T DeltaP(tau,a)b+int_Sigma exp(2tau xi)b^T E_a b ds
       =2tau int_A exp(2tau xi)b^T S_a b dx.

It holds for every real b. Every matrix in this identity is symmetric, and a symmetric matrix with zero quadratic form for every b has zero entries (test the two coordinate vectors and their sum). Therefore (3) holds as a matrix identity for every real tau, including zero. Under (Z), its zero value says int_Sigma E_a=0. Subtract that integral in (3), divide by 2tau, and obtain (4). No exterior limit or weighted outgoing cap occurs in this bounded-domain argument.

For specificity about the physical mismatch, let T_c=U_D|Sigma and let z=U_D-U_Omega on G_Omega. Its incident parts cancel, so z is outgoing; z|Sigma=T_c and partial_nu_Omega z=partial_nu_Omega U_D-q_Omega. If Lambda_out denotes the exterior Dirichlet-to-Neumann map for this actual outer obstacle and the same k, then the latter complex normal difference is Lambda_out T_c. Thus the vectors N-Q in E_a retain precisely the physical response to T_c. No interior inverse or nonresonance is used.

### C. The first moment and the small-weight criterion

Use the same divergence-free stress (13) with the weight xi=a.x, whose gradient is a, instead of the exponential weight. Its volume integral is int_A b^T S_a b. Its two boundary terms are b^T K(a)b+int_Sigma xi b^T E_a b. Polarization gives (6).

All walls and closure(A) are compact and all integrands are smooth. The exponential series therefore converges absolutely and uniformly for tau in any bounded complex disk, after multiplication by each matrix entry. Termwise integration in the defining wall formula is justified. In particular

    DeltaP(tau,a)=DeltaP(0,a)+2tau K(a)+O(tau^2).

For example, let L bound |a.x| on the two walls. The scalar remainder bound

    |exp(2tau a.x)-1-2tau(a.x)|
        <=2tau^2 L^2 exp(2|tau|L)

and the finite integrals of |q_D|^2 and |q_Omega|^2 bound the matrix operator norm of the integrated remainder. This proves (7) under (Z). Formula (6) also follows as the limit of (4), since rho_tau(xi) tends uniformly to xi.

Equation (12) shows that the characteristic roots of K(a) are (m(a)+|z(a)|)/2 and (m(a)-|z(a)|)/2. If DeltaP(tau,a) is positive definite for every positive tau, the norm limit DeltaP(tau,a)/(2tau)->K(a) has nonnegative quadratic form on every real b. Thus the smaller eigenvalue is nonnegative, which is m(a)>=|z(a)|. If the smaller eigenvalue is strictly positive, the norm estimate in (7) shows that DeltaP(tau,a)/(2tau) retains a strictly positive smaller eigenvalue for sufficiently small positive tau. If the smaller eigenvalue is negative, choose a real unit eigenvector b of K(a) for that eigenvalue. Equation (7), divided by 2tau, makes b^T DeltaP(tau,a)b negative for all sufficiently small positive tau. These prove the three alternatives. Replacing xi by xi+c in (5) adds c DeltaP(0,a), proving the final assertion of part 3.

### D. Exactly where the stronger matched-trace identity enters

Suppose T=0 on all of Sigma. The outgoing difference z=U_D-U_Omega in G_Omega has zero Dirichlet data. It is zero there: Green's identity on the exterior truncation gives zero imaginary flux at its outer circle; the outgoing expansion makes its limiting imaginary flux k times the squared L2 norm of its far field. Its far field therefore vanishes. Expanding z outside an enclosing circle in the complete outgoing Fourier-Hankel series, each far-field Fourier coefficient is a nonzero scalar times its corresponding outgoing expansion coefficient, so all coefficients vanish. Continuation of the homogeneous Helmholtz solution in the connected exterior gives z=0. In particular N=Q. Also S=0, and hence E_a=0.

For any real b, h=b^T H now has zero trace on both complete walls. Put xi=a.x and v=exp(tau xi)h. Multiplication of its Helmholtz equation by exp(2tau xi)h followed by integration by parts gives

    int_A exp(2tau xi)(|grad h|^2-k^2h^2)
        =-2tau int_A exp(2tau xi)h partial_a h.          (16)

The divergence theorem applied to a exp(2tau xi)h^2 has zero boundary term, and gives

    int_A exp(2tau xi)h partial_a h
        =-tau int_A exp(2tau xi)h^2.                   (17)

Inserting (16)-(17) in the scalar contraction of int_A exp(2tau xi)S_a shows

    int_A exp(2tau xi)[2(partial_a h)^2-|grad h|^2+k^2h^2]
        =2 int_A |partial_a(exp(tau xi)h)|^2.

Combine this equality with (3) and E_a=0. It proves (8) after polarization.

For strictness, first h is nonzero for each nonzero b. If it vanished on A, real analyticity and connectedness of G_D would make it zero throughout G_D. Real analyticity here follows, for example, by the harmonic lift exp(kt)h(x) in one extra real variable. Choose e perpendicular to d and a real number zeta such that b_1 cos(k zeta)+b_2 sin(k zeta) is nonzero. Along x=zeta d+R e as R tends to infinity, the incident real phase equals that nonzero constant, whereas the scattered real phase tends to zero. This contradicts h=0 in G_D.

If the quadratic form on the right of (8) vanished for a nonzero b, the directional derivative partial_a v would be zero in A. The zero extension of v from A belongs to H1(R^2), has compact support and has no boundary contribution in its first weak derivative, since v has zero value trace on both walls. Its derivative in direction a would therefore be zero on all R^2. On almost every line parallel to a, this H1 function is a one-dimensional Sobolev function with derivative zero, hence constant; compact support makes that constant zero. Thus v=0 and h=0, a contradiction. This proves strict positivity and completes the theorem.


Provenance only, with all relevant identities reconstructed in this proof: local-R017-P002, sections 3-4, originally proves the zero-trace exponential pressure identity; local-R017-MAIN003, section 3, records the full unmatched T,J,T_s correction; local-R001-FULL-SOURCE records the old normalization F_old=F_j/c_k and the corresponding source and force pairings. These unpublished historical sources are not invoked as verified predecessors.

## intuition
The exact zero-weight phase rows are four real far-field conditions. Substituting them into the complete actual-field stress identity cancels only the zeroth mismatch moment, exposing the first pressure moment and its precise positivity test. No physical independence or existence claim is made.

exec
/bin/bash -lc "sed -n '1,75p' ../fact_graph/facts/20f9e688b3a33c06.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 20f9e688b3a33c06
problem_id: sff2d-connected
author: max
predecessors: [f6548348a72fbee7]
glossary_introduces: {}
external_refs: [{"key": "ER06", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case", "year": 2006, "cited_for": "Full boundary-current expansion with alpha explicitly retained in b_pq(alpha,x), Z(alpha,x), R_PQ(K,alpha,x), with constants C_PQ_gamma. This supplies direction-uniform bounds on each of two fixed positive-curvature planar obstacles; no shape-family uniformity is used.", "local_path": "workers/max/downloads/ecevit-reitich-2006.pdf", "paper_id": "MPI-MiS-preprint-137-2006", "sha256": "7329a1f62c77771c168eda2b138fc0728f64daba7b0f1655f4f70edbecc0f1ad", "theorem_id": "Theorem 2.1; equation (2.12)", "url": "https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf"}, {"key": "ER09", "authors": ["Fatih Ecevit", "Fernando Reitich"], "title": "Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case", "year": 2009, "cited_for": "Published physical-source definition, all-positive-wavenumber interpretation independent of invertibility of simple integral equation, global corrected Kirchhoff expansion, and leading illuminated coefficient 2i alpha dot nu. Only the single-obstacle m=0 case is used.", "local_path": "workers/max/downloads/ecevit-reitich-2009.pdf", "paper_id": "doi:10.1007/s00211-009-0249-z", "sha256": "a7e8d2b82147906dd6875fe4885d52ad7327aa957d79a9a83952891bbff35c85", "theorem_id": "Theorem 2.1, Corollary 2.1, Theorem 3.3 equation (3.43); sections 2.1-2.2", "url": "https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf"}, {"key": "DGS07", "authors": ["Victor Dominguez", "Ivan G. Graham", "Valery P. Smyshlyaev"], "title": "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering", "year": 2007, "cited_for": "Read planar global extension proof and symbol definitions; verifies total-field normal derivative, positive-curvature hypotheses, piecewise illuminated/shadow coefficient, and first arclength-derivative bound. Backscatter magnitude is derived in the present proof from the full source rather than cited separately.", "local_path": "workers/max/downloads/dominguez-graham-smyshlyaev-2007.pdf", "paper_id": "doi:10.1007/s00211-007-0071-4", "sha256": "f274486a07d03f6374124ac4474439db18768ea73fb64d10de163fc71ea36599", "theorem_id": "Section 5, Theorem 5.1, Corollary 5.3 and proof, Theorem 5.4; equations (5.1)-(5.16)", "url": "https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf"}]
---

## statement
Fix a real number k>0 and a unit vector d in R^2. Call an obstacle j admissible if it is a nonempty bounded connected open subset of R^2, its complete boundary is a connected C-infinity one-sided embedded curve, and its complete exterior G_j=R^2\closure(j) is connected. For each admissible j let U_j(x)=exp(ik d.x)+s_j(x) be the independently solved sound-soft total field, where (Delta+k^2)U_j=0 in G_j, U_j=0 on boundary(j), and s_j satisfies the two-dimensional outgoing Sommerfeld radiation condition. Thus every obstacle uses the same fixed k,d and the same incident coefficient one. Let nu_j be the unit normal pointing out of j, put q_j=partial_nu_j U_j and Q_j=(Re q_j,Im q_j)^T, and define, for tau>=0 and v in S^1,
 
P_j(tau,v)=integral_boundary(j) exp(2tau v.x)(v.nu_j)Q_jQ_j^T ds.

A real symmetric matrix B is positive definite if b^T B b>0 for every nonzero b in R^2, and negative definite if b^T B b<0 for every such b. Define C_W to be the following assertion for these fixed k,d: for every pair of admissible obstacles D,Omega with closure(D) contained in Omega, if P_Omega(0,v)=P_D(0,v) for every v in S^1, then P_Omega(tau,v)-P_D(tau,v) is positive definite for every real tau>0 and every v in S^1.

Let a be the rotation of d through +pi/2 and let b=(1,0)^T. Then there exists a real L_0>0 such that for every real L>=L_0 there are admissible C-infinity strictly convex obstacles D_L and Omega_L with everywhere positive curvature and closure(D_L) contained in Omega_L for which

P_Omega_L(0,v)=P_D_L(0,v) for every v in S^1,

while

P_Omega_L(1/(10L),a)-P_D_L(1/(10L),a)

is negative definite. In particular its quadratic form at the fixed real phase vector b is strictly negative at the finite weight tau=1/(10L). Consequently the assertion C_W just defined is false. The proof constructs this family using two fixed reference bodies, rotations, scaling and a bounded translation parallel to d. No equality of the full far fields is assumed.

## proof
The only native predecessor is fact_id f6548348a72fbee7. The following sections form one self-contained construction.

## 1. Analytic input and its required uniformity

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

codex
The cited fact supplies exactly the zero-weight equivalence used here, and its statement has no unproven residual-narrowing premise. I’m checking the explicit geometric identities next, including the positivity certificate that supports the uniform pressure bound.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: Ecevit Reitich Theorem 2.1 smooth convex obstacle eta slow b pq Psi Z remainder C PQ gamma 2006 137 ...
codex
The geometric calculations check out, including the determinant and Bernstein certificate. I’m now verifying the high-frequency input against the cited papers, with particular attention to uniformity in the incident direction and the definition of the physical boundary source.
web search: 
exec
/bin/bash -lc "curl --fail --location --max-time 35 --silent --show-error https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf | pdftotext -layout - - | sed -n '1,320p'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
exec
/bin/bash -lc "curl --fail --location --max-time 35 --silent --show-error https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf | pdftotext -layout - - | sed -n '150,650p'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
web search: "Ecevit" "Reitich" "2009" pdf ...
 succeeded in 2635ms:
Syntax Warning: Invalid shared object hint table offset
waves that have, in the infinite-frequency limit, reflected precisely m times. As dem-
onstrated in [7], the relevance of this interpretation lies in the fact that it allows for the
reduction of the full problem to the iterated solution of single-scattering problems, to
which the methods described above can be readily applied. These guarantee that each
successive reflection can be accounted for to any desired accuracy in times that do

                                                                                  123
274                                                                         F. Ecevit, F. Reitich


not increase with increasing wavenumber, but they do not elucidate the relative size
of these contributions or their dependence on the geometrical configuration. Here we
shed some light on precisely these issues. To this end, we begin by showing that the
aforementioned series can be rearranged into a sum of periodic orbits of increasing
period. More precisely, we show that (cf. Sect. 2.4), for a scatterer

                             K = {K σ : σ ∈ I, |I| < ∞}

consisting of disjoint strictly convex compact obstacles K σ with smooth boundaries
∂ K σ , we have

                                       ∞
                                                   ∞
                                                     
                             η=g+                           ησmn                          (1.1)
                                       n=2 σ n ∈P n m=n−1


where η denotes the solution of a (suitably chosen) integral equation formulation
of the scattering problem (which coincides with the normal derivative of the total
field on the boundary ∂ K of the scatterers), g is the boundary data (i.e. the incident
radiation evaluated on ∂ K ), P n is the set of primitive periodic orbits (that is, those
whose period is truly n and not smaller), and σ n = {σmn } ∈ P n identifies the specific
sequence (σ0n , σ1n , . . . , σn−1
                               n ) of subscatterers (K n , K n , . . . , K n ) that are trans-
                                                      σ0    σ1            σn−1
versed with period n; see Fig. 1. Thus, these orbits constitute a fundamental building
block for the multiple-scattering effects, and we proceed to analyze their properties in
the high-frequency regime.
   Our approach is based on a characterization of Hörmander classes and uniform
asymptotic expansions of the functions ησmn in (1.1) (see Theorem 3.1). We then use
these characteristics to derive precise asymptotic expressions for ησmn . In more detail,
we show that

                      ησmn (x) = (1 + O(k −1 )) 2ik Am (x)eikϕm (x)                       (1.2)

where the amplitude Am (x) and phase ϕm (x) can be explicitly determined from purely
geometrical constructions, with the latter corresponding, of course, to the phase as
derived from the “geometrical optics” approximation (see Theorems 3.3 and 3.4).
As we demonstrate then, the explicit nature of these expansions can be used to pro-
vide accurate estimates of the rate at which their magnitude decreases with increasing
number of reflections, which impacts the overall rate of convergence of the multiple-
scattering series. More precisely, we show that there exist uniquely determined con-
stants n ∈ R+ and A ∈ R such that
                                                           
                                                           
                Am+n (x)eikϕm+n (x) − Rn,k Am (x)eikϕm (x)  ≤ δ m/2 F                   (1.3)


for some constant F, where Rn,k = Aeikn and 0 < δ < 1 (see Theorem 4.1). From
(1.3) then, we readily deduce that this rate Rn,k provides an accurate estimate of the

123
Multiple scattering iterations for high-frequency scattering problems                                                            275


   (a)                                        (b)                                          (c)
   1                                                                            k = 10
                          K                                                     k = 20
                              0
                                                       0                        k = 40
                                                                                k = 80              −2




                                               error




                                                                                           error
   0                                                                            k = 160                                 1

                                                                                                   −2.4                     1
                                                   −2
                          K
  −1                          1
                                                                                                   −2.8
          −1        0             1                        5            15            25                  1             2
                                                               periodic reflections                           log10 k


   1                                                                            k = 10
                 K                                                              k = 20
                     0
                                                       0                        k = 40
                                                                                                    −2
                                                                                k = 80
                                               error




                                                                                           error
                                      K                                                                                 1
   0                                      2                                     k = 160
                                                                                                   −2.4                      1
                                                   −2
                 K
  −1                 1
                                                                                                   −2.8
         −1     0          1                               5            15            25                  1             2
                                                               periodic reflections                           log10 k

Fig. 1 Multiple-scattering configurations under a planewave illumination coming in from the left. Top a
two periodic configuration (n = 2), R2,k ≈ 0.212eik 0.732 . Bottom a three periodic configuration (n = 3),
R3,k ≈ −0.071eik 2.598 . a Configuration, b error (1.5) vs. number of periodic reflections, c error (1.5) vs.
log10 k at reflection m = 25n



relative decrease in size of the terms in the series, as it can be shown to imply that, as
k → ∞ and independently of m, we have
                                                                              
   n                       
  ησm+n (x) − Rn,k ησmn (x) = O(k −1 δ n ) + O(kδ m+n ) + O(k 0 δ m−n ) ησmn (x)
                                                                                                                            (1.4)

provided m > 2n (see Corollary 4.1). As a preliminary illustration of these results, in
Fig. 1 we consider two simple geometrical configurations consisting of two (top row)
and three (bottom row) circles K j illuminated by a plane wave incidence coming in
from the left. Focusing on obstacle paths that periodically transverse the circles K 0 , K 1
(top row) and K 0 , K 1 , K 2 (bottom row), the middle pane in this figure displays the
error
                                                                      
                         log10 max ηm+n (x)/ηm (x) − Rn,k  : x ∈ ∂ K m                                                    (1.5)

for different wavenumbers k as a function of reflection number m, for m = 0, n, . . . ,
25n; and the right pane depicts (1.5) at a fixed reflection m = 25n as a function of
log10 k.
   Beyond their intrinsic theoretical interest, these results are clearly of direct
relevance in the actual numerical evaluation of solutions to the scattering problem.
In the last section of the present paper (Sect. 5), we include a variety of examples
of such evaluations which confirm the accuracy of the high-frequency expansions
and investigate their dependence on the geometry of the scatterers (e.g. inter-obstacle

                                                                                                                   123
276                                                                      F. Ecevit, F. Reitich


distance, curvature). Moreover, and perhaps more importantly, we further show there
that a detailed asymptotic knowledge of the functions ησmn (x) such as that derived
herein, can be used to accelerate the convergence of the series in (1.1) and, thus, to
reduce the number of iterations necessary to attain a prescribed accuracy.
   To summarize, the rest of the paper is organized as follows. In Sect. 2 we introduce
the scattering problem and its integral equation formulations (Sect. 2.1), and we
review the basic ideas behind the methods of [6,7] to resolve these in the high-
frequency regime (Sects. 2.2 and 2.3, respectively). Further, in Sect. 2.4, we provide
a formal definition of primitive periodic orbits and we derive the representation (1.1).
Hörmander classes and uniform asymptotic expansions of multiple scattering itera-
tions are characterized in Sect. 3, where we also derive the asymptotic expressions
(1.2) and, as a byproduct, we develop a generalized geometrical optics approxima-
tion. Periodic orbits are analyzed in Sect. 4 where we establish the estimates (1.3)
and (1.4), respectively. The results of these analyses are exemplified in Sect. 5. In
detail, the accuracy of generalized geometrical optics approximations are illustrated
in Sect. 5.1. On the other hand, while sample evaluations of convergence rates and
comparisons with the derived asymptotic formulas are presented in Sect. 5.2, their
dependence on geometrical parameters (inter-obstacle distance, curvature) are exem-
plified in Sect. 5.3. Finally, as we mentioned, in Sect. 5.4 we introduce and illus-
trate a strategy to accelerate the evaluation of the contribution of periodic orbits
by incorporating the knowledge garnered from the considerations in Sects. 3 and 4.
These numerical results demonstrate the sharp characteristics of the analytical deriva-
tions, and the practical consequences that they may have in evaluating high-frequency
scattering returns.


2 Preliminaries

In this section, we collect some preliminary results that will provide the framework
for the developments that follow. We begin with a statement of the scattering problem
and recall its integral equation formulation. We then review some recently introduced
methods for its solution at high frequencies that incorporate multiple scattering effects;
finally, we show that these effects can be fully accounted for through consideration of
periodic orbits.


2.1 The scattering problem and integral equations

We consider the problem of evaluating the scattering of an incident (acoustic/
electromagnetic) plane wave u inc (x) = eikα·x , |α| = 1, from a compact impenetrable
obstacle K with a smooth (C ∞ ) boundary ∂ K . Throughout this paper we concen-
trate on two-dimensional configurations for which the relevant (frequency-domain)
problem is modeled by the scalar Helmholtz equation

                         u(x) + k 2 u(x) = 0, x ∈ R2 \K ,                             (2.1)

where the scattered field u is required to satisfy the Sommerfeld radiation condition

123
Multiple scattering iterations for high-frequency scattering problems                277

                                              x
                         lim |x|1/2              , ∇u(x) − iku(x) = 0.             (2.2)
                        |x|→∞                |x|

For definiteness, we assume Dirichlet conditions on the boundary of the scatterer K
(TE polarization in electromagnetics)

                           u(x) = −u inc (x) = −eikα·x , x ∈ ∂ K .                 (2.3)

As will be clear from the derivations that follow, extensions to other boundary
conditions are rather straightforward. The treatment of fully three-dimensional geom-
etries and vector scattering models (e.g. Maxwell’s equations) can be carried over
with a similar strategy. For these latter cases, however, the actual derivations are sig-
nificantly more involved and the results display some distinct characteristics; their
detailed discussion is therefore left for future work.
   The problem (2.1–2.3) can be recast in the form of an integral equation in a variety
of ways (see e.g. [12]). For our purposes, a most convenient form is that derived from
the Green identities, resulting in the equation

                              ∂G(x, y)                ∂u inc (x)
                η(x) −                 η(y) ds(y) = 2            , x ∈ ∂K          (2.4)
                               ∂ν(x)                   ∂ν(x)
                         ∂K


for the unknown density
                                                            
                                          ∂ u(y) + u inc (y)
                                   η(y) =                                          (2.5)
                                               ∂ν(y)

where ν(y) denotes the vector normal to ∂ K and exterior to K ,

                                                i (1)
                                  (x, y) =      H (k|x − y|)
                                                4 0

is the outgoing Green function and

                                              G = −2.

The solution of the integral equation (2.4) is not unique when the wavenumber k is an
internal resonance and thus, in practical implementations, a “combined field” integral
equation (CFIE) formulation
                                                            
                                         ∂G(x, y)
                       η(x) −                     + ikG(x, y) η(y) ds(y)
                                          ∂ν(x)
                                ∂K
                                                                
                                         ∂u inc (x)
                               =2                   + iku inc (x) , x ∈ ∂ K        (2.6)
                                          ∂ν(x)

                                                                              123
278                                                                                                             F. Ecevit, F. Reitich


                                      1000                                                      1000
 0
                                             500                                                 500




                           Re(η(x))




                                                                                  Im(η(x))
                                              0                                                    0
 −2
                                      −500                                                      −500

 −4                               −1000                                                         −1000
      −2     −1       0                            0       2        4     6                             0   2           4        6
                                                                θ                                                  θ

                                              30                                                 1000




                                                                                 Im(ηslow(x))
                              Re(ηslow(x))


                                                                                                  500
                                              15                                                   0

                                                                                                 −500
                                               0                                                −1000
                                                   0       2        4      6                            0   2           4        6
                                                                θ                                                   θ

Fig. 2 A single-scattering configuration: the incidence is a plane wave coming in from left and with wave-
number k = 400. Top row real and imaginary parts of the solution η(x) to (2.4) at x = (cos θ, sin θ ) plotted
against θ . Bottom row real and imaginary parts of ηslow as defined in (2.7)


is traditionally used [12]. For the sake of simplicity, the derivations that follow for
the asymptotic expansions of multiple scattering iterates (cf. Sect. 3) are based upon
(2.4), as these do not depend on its invertibility. Our numerical results, on the other
hand, rely upon an implementation of (2.6) to ensure the uniqueness of solutions.

2.2 High-frequency integral-equation method: single scattering [6]

As recognized in [6,7], the advantages of (2.4) over alternative formulations (e.g. such
as those based on the “indirect approach” [12]) in the numerical simulation of high-fre-
quency applications stem from the physical nature of the unknown density η (cf. 2.5).
Indeed, in the absence of multiple scattering, physical considerations suggest that the
actual current should oscillate in-sync with the incident radiation, which allows for
the pre-determination of its phase. More precisely, in this case, the current admits a
factorization

                                                       η(x) = ηslow (x) eikα·x                                                (2.7)

where ηslow is “slowly oscillatory” in the region of direct illumination (that is, its varia-
tions do not accentuate with increasing frequency therein) and, therefore, its numerical
approximation demands a significantly reduced number of degrees of freedom (see
Fig. 2). In fact, in case K is strictly convex, a very precise form of (2.7) has been
shown to hold [32], which provides accurate descriptions for the behavior of the slow
envelope in the illuminated and shadow regions

                                             ∂ K I L = {x ∈ ∂ K : α · ν(x) < 0}
                                             ∂ K S R = {x ∈ ∂ K : α · ν(x) > 0}

123
Multiple scattering iterations for high-frequency scattering problems                             279


Fig. 3 The regions outside a
convex object determined by an
incident field                                           Reflected                     Penumbra
                                                            Rays


                                           Incident                                 Deep
                                             Rays                                  Shadow



                                                         Reflected
                                                            Rays                       Penumbra




(see Fig. 3), and for the transition between these through the shadow boundaries

                              ∂ K S B = {x ∈ ∂ K : α · ν(x) = 0}.

To present this result, we need to introduce some relevant terminology from microlocal
analysis [24].

Definition 2.1 [Symbol classes of Hörmander] Let M be an open subset of R p , and
let be an open conic subset of M × Rq (i.e. (x, ξ ) ∈ implies (x, tξ ) ∈ when
t > 0). The symbol class of order µ ∈ R and type , δ ∈ [0, 1] of Hörmander, denoted
    µ
as S ,δ ( ), is defined to be the collection of all complex-valued functions a ∈ C ∞ ( )
such that, for any compact set W ⊂ and all multi-indices β, γ , the estimate
                             
                β γ          
               Dx Dξ a(x, ξ ) ≤ Cβ,γ ,W (1 + |ξ |)µ− |γ |+δ|β| , (x, ξ ) ∈ W c             (2.8)

holds for some constant Cβ,γ ,W where W c = {(x, tξ ) : (x, ξ ) ∈ W, t ≥ 1}. Note that,
        µ
if a ∈ S ,δ ( ), then

                                     γ                µ− |γ |+δ|β|
                               Dxβ Dξ a(x, ξ ) ∈ S ,δ                ( ).

  The condition (2.8) is clearly invariant for diffeomorphisms in the x variable,
                                                     µ
which allows for the extension of the definition of S ,δ ( ) to the case where M is a
p-dimensional C ∞ manifold [24]. In this case, fixing a C ∞ atlas of charts

                               {(Uα , χα )|χα : Uα ⊂ M → R p }

           β     γ
on M, Dx Dξ a(x, ξ ) stands for
                                 
                     γ                  γ
                Dxβ Dξ a(x, ξ ) = D βy Dξ a(χα−1 (y), ξ ) : (Uα , χα )
                                                                                   
                                         is any coordinate chart with χα (x) = y


                                                                                        123
280                                                                                  F. Ecevit, F. Reitich


and
                                                   
         β γ                       γ                         γ
        Dx Dξ a(x, ξ ) = max D βy Dξ a(χα−1 (y), ξ ) : D βy Dξ a(χα−1 (y), ξ )
                                             
                                    γ
                            ∈ Dxβ Dξ a(x, ξ ) .

Definition 2.2 [Asymptotic expansions in the sense of Hörmander] Let M be a
                                                                         ν
p-dimensional C ∞ manifold, an open conic subset of M × Rq , and a j ∈ S ,δj ( )
                                             µ
where ν j → −∞ as j → ∞. We say that a ∈ S ,δ ( ) admits the asymptotic expan-
sion
                                               ∞
                                               
                                       a∼            aj
                                               j=0

if
                                                      µ
                                  a−          ai ∈ S ,δj ( )
                                       i< j

for every j = 0, 1, 2, . . . where µ j = maxi≥ j 
                                                 νi and µ = µ0 . Moreover, the function
                                                       µ
a is uniquely determined modulo S −∞   ,δ ( ) = µ S ,δ ( ) and has the same property
relative to every rearrangement of the series a j .
     With these definitions we can now state the main results from [32].
Theorem 2.1 [32] Let K ⊂ R p be a compact, convex set with smooth boundary ∂ K
having all principal curvatures everywhere positive. Then the asymptotic behavior of
ηslow (x) = ηslow (x, k) is as follows:
 (i) On the illuminated region ∂ K I L , ηslow (x, k) belongs to S1,0
                                                                  1 (∂ K I L × (0, ∞))

     and admits the asymptotic expansion [32, equation (1.15)]
                                                     
                                  ηslow (x, k) ∼            k 1− j a j (x)                         (2.9)
                                                      j≥0

       where a j (x) are complex-valued C ∞ functions. More precisely (cf. Defini-
       tion 2.2), for any N ∈ N ∪ {0} the difference

                                                              
                                                              N
                           r N (x, k) = η   slow
                                                   (x, k) −         k 1− j a j (x)
                                                              j=0

                   −N
       belongs to S1,0 (∂ K I L × (0, ∞)), and thus it satisfies the estimates
                            β n           
                            D D r N (x, k) ≤ Cβ,n,S (1 + k)−N −n                               (2.10)
                              x   k

       on any compact subset S of ∂ K I L for any multi-index β and n ∈ N ∪ {0}.

123
Multiple scattering iterations for high-frequency scattering problems                                     281


(ii) Moreover, in a vicinity of the shadow boundary ∂ K S B , ηslow (x, k) admits the
     asymptotic expansion [32, Theorem 9.27]
                                          
                     ηslow (x, k) ∼                k 2/3−2 p/3−q b p,q (x)  ( p) (k 1/3 Z (x))        (2.11)
                                          p,q≥0


      where b p,q and  are complex-valued C ∞ functions and Z is a real-valued
      C ∞ function that is positive on ∂ K I L , negative on ∂ K S R , and vanishes pre-
      cisely to first order on ∂ K S B . Moreover, the function  admits the asymptotic
      expansion [32, Lemma 9.9]

                                                  ∞
                                                  
                                     (τ ) ∼             c j τ 1−3 j as τ → ∞,
                                                   j=0


      and  is rapidly decreasing in the sense of Schwartz as τ → −∞; that is, for
      all N , n ∈ N ∪ {0},
                           ⎧                                  ⎫
                           ⎨             
                                         N −1                 ⎬
                     Dτn       (τ ) −          c j τ 1−3 j       = O(τ 1−3N −n ) as τ → ∞             (2.12)
                           ⎩                                  ⎭
                                         j=0


      and

                                    Dτn (τ ) = O(τ −N )              as τ → −∞.                       (2.13)

   Note that, on account of Definition 2.2, the asymptotic expansion (2.11) means
that, for any P, Q ∈ N ∪ {0}, the difference

                                                  
                                                  P,Q
        R P,Q (x, k) = ηslow (x, k) −                    k 2/3−2 p/3−q b p,q (x) ( p) (k 1/3 Z (x))
                                                 p,q=0

                −µ
belongs to S2/3,1/3 , µ = min {2P/3, Q}, in a vicinity of the shadow boundary and
thus
                       β n             

 succeeded in 2967ms:
        Max-Plan k-Institut
         für Mathematik
   in den Naturwissenschaften
              Leipzig




  Analysis of Multiple Scattering Iterations for
     High-frequency Scattering Problems.
         I: The Two-dimensional Case


                               by

                Fatih Ecevit, and Fernando Reitich

Preprint no.: 137                                    2006
  ANALYSIS OF MULTIPLE SCATTERING ITERATIONS FOR HIGH-FREQUENCY
        SCATTERING PROBLEMS. I: THE TWO-DIMENSIONAL CASE

                                      FATIH ECEVIT AND FERNANDO REITICH


        Abstract. We present an analysis of a recently proposed integral-equation method for the solution of
        high-frequency electromagnetic and acoustic scattering problems that delivers error-controllable solutions in
        frequency-independent computational times. Within single scattering configurations the method is based on
        the use of an appropriate ansatz for the unknown surface densities and on suitable extensions of the method
        of stationary phase. The extension to multiple-scattering configurations, in turn, is attained through consid-
        eration of an iterative (Neumann) series that successively accounts for further geometrical wave reflections.
        As we show, for a collection of two-dimensional (cylindrical) convex obstacles, this series can be rearranged
        into a sum of periodic orbits (of increasing period), each corresponding to contributions arising from waves
        that reflect off a fixed subset of scatterers when these are transversed sequentially in a periodic manner.
        Here, we analyze the properties of these periodic orbits in the high-frequency regime, by deriving precise
        asymptotic expansions for the “currents” (i.e. the normal derivative of the fields) that they induce on the
        surface of the obstacles. As we demonstrate these expansions can be used to provide accurate estimates of
        the rate at which their magnitude decreases with increasing number of reflections, which defines the over-
        all rate of convergence of the multiple-scattering series. Moreover, we show that the detailed asymptotic
        knowledge of these currents can be used to accelerate this convergence and, thus, to reduce the number of
        iterations necessary to attain a prescribed accuracy.




                                                   1. Introduction
   The problem of simulating the behavior of wave-like processes has provided a particularly sustained,
demanding and motivating challenge for the development of efficient and accurate numerical methods since
the advent of computers. The classical issues present in most other applications, such as those related to
the environmental and/or geometrical intricacies of the media in which quantities of interest are defined, are
augmented in the context of wave propagation by the intrinsic complexities (i.e. oscillations) of the quantities
themselves. In the realm of acoustic or electromagnetic waves, which concerns the present paper, very efficient
methodologies have been devised, particularly in the last twenty years, to simulate their propagation in rather
complicated settings. These techniques can be based, for instance, on finite elements (see e.g. [17, 16, 28]
and the references therein), finite differences [25, 29] or boundary integral equations [8, 3, 10, 4], and they
can, today, effectively address these problems, with a high degree of accuracy, in domains that can span
tens or perhaps even a few hundred wavelengths. The very nature of these classical approaches, however,
limits their applicability at higher frequencies since the numerical resolution of field oscillations translates
in a commensurately higher number of degrees of freedom and this, in turn, can easily lead to impractical
computational times. Recently, a new approach that bypasses these limitations was proposed in [6] to deal
with single-scattering configurations, which was shown to deliver error-controllable solutions with a number
of operations that is frequency independent. The method was extended in [7] to iteratively include multiple
scattering effects and, again, each iteration (corresponding to a geometrical reflection in the limit of infinite
frequency) was shown to be attainable to within any prescribed accuracy with a computational cost that
does not increase with increasing frequency. Although every numerical experiment in [7] suggests that the
iterative procedure does converge spectrally (with varying rates), this issue was not explicitly addressed
and, perhaps more importantly, the dependence of the rate of convergence on the specific configuration
remains unknown. Here, we take on this very question as we develop a framework for the analysis of the
multiple-scattering iterations in the context of a set of smooth (convex) interacting scatterers.

  1991 Mathematics Subject Classification. Primary 65N38; Secondary 45M05, 65B99.
  Key words and phrases. Multiple scattering, high-frequency, integral equations, asymptotic expansions.
                                                              1
2                                          F. ECEVIT AND F. REITICH


    As we mentioned, our work is based on the recent developments of [6] which rely on a combination of a few
ideas to efficiently resolve the integral equation formulation of the scattering problem. First, as in previous
attempts (see e.g. [21, 20, 2, 13, 26]), the method resorts to high-frequency asymptotics (geometrical optics)
to pre-determine the phase of the unknown field variables, which reduces the problem to one of evaluating
slowly varying modulations. In contrast with prior work, however, the scheme rigorously accounts for the
sharp transitions that may be present in these slow envelopes (e.g. across shadow boundaries) and it further
uses novel quadrature formulas that result in frequency independent evaluations. More precisely, a second
element in the procedure consists of the use of appropriately refined grids to capture boundary layers, with
increasing densities in their vicinity but with a fixed, frequncy-independent overall number of nodes. The
integration scheme, finally, is based on the realization that the extraction of the phase from the unknown
fields has the additional implication of allowing for a complete determination of the phase of the integrands.
Indeed, as shown in [6], this characteristic enables the design of a method of “localized integration” around
critical points (i.e. singular and stationary points) which provides a mechanism for the evauation of the
integrals to any desired accuracy using a number of quadrature points that remians constant for arbitrarily
high wavenumbers k. Within single-scattering configurations (i.e. those wherein reflected rays do not return
to the scatterer) the results in [6] show that these prescriptions lead to a most efficient scattering     solver.
An actual proof that provides a rigorous upper bound for the operation count (of O k 1/9 ) to maintain
                                                                                                  
a prescribed accuracy with increasing frequency in the case of circular/spherical boundaries was recently
established in [14] for a p-version of a boundary element implementation of this approach. Also, the design
and implementation of a related methodology (also based on an appropriate “ansatz” and on suitably refined
discretizations) that is applicable to the treatment of convex polygons has been presented in [9]; in this
case, the main theoretical result guarantees that, within the framework proposed therein, the error in best
approximation of the surface current grows at most logarithmically in k.
    Work on the rigorous incorporation of multiple-scattering effects, on the other hand, reduces to that in [7].
A basic observation that is exploited in this work concerns a relation between an iterative solution procedure
for the integral equation and successive geometrical wave reflections in the limit of infinite frequency. More
precisely, the m-th term in the Neumann series solution of a suitable re-formulation of the integral equation
(cf. Sect. 2.3 below) can be shown to correspond to the contributions to the overall solution that arise from
waves that have, in the infinite-frequency limit, reflected precisely m times. As demonstrated in [7], the
relevance of this interpretation lies in the fact that it allows for the reduction of the full problem to the
iterated solution of single-scattering problems, to which the methods described above can be readily applied.
These guarantee that each successive reflection can be accounted for to any desired accuracy in times that do
not increase with increasing wavenumber, but they do not elucidate the relative size of these contributions
or their dependence on the geometrical configuration. Here we shed some light on precisely these issues. To
this end, we begin by showing that the aforementioned series can be rearranged into a sum of periodic orbits
(of increasing period), each corresponding to contributions arising from waves that reflect off a fixed subset
of scatterers when these are transversed sequentially in a periodic manner. Thus, these orbits constitute a
fundamental building block for the multiple-scattering effects, and we proceed to analyze their properties in
the high-frequency regime. Our approach is based on a derivation of precise asymptotic expansions for the
“currents” (i.e. the normal derivative of the total fields) that they induce on the surface of the obstacles.
As we demonstrate these expansions can be used to provide accurate estimates of the rate at which their
magnitude decreases with increasing number of reflections, which impacts the overall rate of convergence of
the multiple-scattering series. Moreover, we show that the detailed asymptotic knowledge of these currents
can be used to accelerate this convergence and, thus, to reduce the number of iterations necessary to attain
a prescribed accuracy. Finally, our theoretical developments are complemented by a variety of numerical
results that confirm the accuracy of the high-frequency expansions as well as the benefits of the proposed
acceleration strategies.
    The rest of the paper is organized as follows. In Sect. 2 we introduce the scattering problem and its integral
equation formulations (Sect. 2.1), and we review the basic ideas behind the methods of [6, 7] to resolve these in
the high-frequency regime (Sects. 2.2 and 2.3, respectively). Further, in Sect. 2.4, we derive a reformulation
of the multiple scattering series in the form of a sum of contributions arising from periodic orbits which
highlights the relevance of these paths. Periodic orbits are analyzed in Sects. 3 and 4, where we derive
asymptotic expansions for the currents induced on the surface of the obstacles and for the rate of decrease
                          MULTIPLE SCATTERING ITERATIONS FOR HIGH-FREQUENCY                                      3


of their amplitude as the number of reflections increases. The results of these analyses are exemplified in
Sect. 5. Sample evaluations of convergence rates and comparisons with the derived asymptotic formulas are
presented in Sect. 5.1. Finally, in Sect. 5.2 we introduce and illustrate a strategy to accelerate the evaluation
of the contribution of periodic orbits by incorporating the knowledge garnered from the considerations in
Sects. 3 and 4. These numerical results demonstrate the sharp characteristics of the analytical derivations,
and the practical consequences that they may have in evaluating high-frequency scattering returns.

                                                  2. Preliminaries
   In this section we collect some preliminary results that will provide the framework for the developments
that follow. We begin with a statement of the scattering problem and recall its integral equation formulation.
We then review some recently introduced methods for its solution at high frequencies that incorporate
multiple scattering effects; finally, we show that these effects can be fully accounted for through consideration
of periodic orbits.

2.1. The scattering problem and integral equations. We consider the problem of evaluating the scat-
tering of an incident (acoustic / electromagnetic) plane wave uinc (x) = eikα·x , |α| = 1, from a smooth
impenetrable obstacle K. Throughout this paper we concentrate on two-dimensional configurations for
which the relevant (frequency-domain) problem is modeled by the scalar Helmholtz equation
(2.1)                                 ∆u(x) + k 2 u(x) = 0,      x ∈ Ω = R2 \K,
where the scattered field u is required to satisfy the Sommerfeld radiation condition
                                                                   
                                                   x
(2.2)                               lim |x|1/2        , ∇u(x) − iku(x) = 0.
                                  |x|→∞           |x|
For definiteness, we assume Dirichlet conditions on the boundary of the scatterer K (TE polarization in
electromagnetics)
(2.3)                                 u(x) = −uinc (x) = −eikα·x ,       x ∈ ∂K.
As will be clear from the derivations that follow, extensions to other boundary conditions are rather straight-
forward. The treatment of fully three-dimensional geometries and vector scattering models (e.g. Maxwell’s
equations) can be carried over with a similar strategy. For these latter cases, however, the actual derivations
are significantly more involved and the results display some distinct characteristics; their detailed discussion
is therefore left for future work.
    The problem (2.1)–(2.3) can be recast in the form of an integral equation in a variety of ways (see e.g. [11]).
For our purposes, a most convenient form is that derived from the Green identities
                                       Z                                   
                                              ∂u(y)                ∂Φ(x, y)
(2.4)                         −u(x) =               Φ(x, y) − u(y)            ds(y)
                                        ∂K    ∂ν(y)                 ∂ν(y)
and
                                            ∂uinc (y)
                                                                                   
                                                                         ∂Φ(x, y)
                                  Z
(2.5)                        0=                       Φ(x, y) − uinc (y)                ds(y)
                                   ∂K        ∂ν(y)                        ∂ν(y)
valid for all x ∈ Ω, where ν(y) denotes the vector normal to ∂K and exterior to K, and
                                                  i (1)
                                              Φ(x, y) =
                                                    H (k|x − y|)
                                                  4 0
is the outgoing Green function. Adding (2.4) and (2.5), and using (2.3), it follows that
                                          Z
(2.6)                            u(x) = −     Φ(x, y)η(y) ds(y), x ∈ Ω,
                                                  ∂K
where
                                                     ∂ u(y) + uinc (y)
                                                                      
(2.7)                                         η(y) =
                                                          ∂ν(y)
4                                            F. ECEVIT AND F. REITICH



          1
                                      1000                                      1000

          0
                                       500                                       500

         −1

                                         0                                         0
         −2

                                      −500                                     −500
         −3


                                     −1000                                     −1000
         −4
              −2   −1   0   1   2        0      1    2     3    4     5    6       0   1   2   3   4   5   6



                                        30
                                                                                1000
                                        25

                                        20                                       500

                                        15
                                                                                   0
                                        10

                                         5                                     −500


                                         0
                                                                               −1000
                                       −5
                                         0      1    2     3    4     5    6       0   1   2   3   4   5   6




         Figure 1. A single-scattering configuration: the incidence is a plane wave aligned with the
         x axis and with wavenumber k = 400. Top row: real and imaginary parts of the solution η
         to (2.8); bottom row: real and imaginary parts of η slow as defined in (2.9).

represents the total induced current in the electromagnetic case. Using (2.6), (2.7) and the jump relations
for the derivatives of single-layer potentials [11] we obtain the second-kind integral equation
                                        ∂G(x, y)                 ∂uinc (x)
                                    Z
(2.8)                       η(x) −                η(y) ds(y) = 2           , x ∈ ∂K
                                     ∂K ∂ν(x)                      ∂ν(x)
for the unknown current η, where we have set G = −2Φ. The solution of the integral equation (2.8) is not
unique when the wavenumber k is an internal resonance and thus, in practical implementations, a “combined
field” integral equation (CFIE) formulation is traditionally used [11]. However, the ideas that follow clearly
extend to the CFIE formulation and thus, for the sake of simplicity in presentation, we shall assume that
the wave number k is not an internal resonance and work with the integral equation (2.8).
2.2. High-frequency integral-equation method: single scattering [6]. As recognized in [6, 7], the
advantages of (2.8) over alternative formulations (e.g. such as those based on the “indirect approach” [11])
in the numerical simulation of high-frequency applications stem from the physical nature of the unknown
density η. Indeed, in the absence of multiple scattering, physical considerations suggest that the actual
current should oscillate in-sync with the incident radiation, which allows for the pre-determination of its
phase. More precisely, in this case, the current admits a factorization
(2.9)                                         η(x) = η slow (x) eikα·x ,
where η slow is “slowly oscillatory”, that is, its variations do not accentuate with increasing frequency and,
therefore, its numerical approximation demands a significantly reduced number of degrees of freedom (see
Figure 1). In fact, in case K is convex, a very precise form of (2.9) has been shown to hold [23], which
provides accurate descriptions for the behavior of the slow envelope in the illuminated and shadow regions
(2.10)                                ∂K IL = {x ∈ ∂K : α · ν(x) < 0}
(2.11)                                ∂K SR = {x ∈ ∂K : α · ν(x) > 0}
(see Figure 2), and for the transition between these through the shadow boundaries
                                     ∂K SB = {x ∈ ∂K : α · ν(x) = 0}.
                                  MULTIPLE SCATTERING ITERATIONS FOR HIGH-FREQUENCY                                              5




                                                 Reflected                            Penumbra
                                                   Rays


                              Incident                                                Deep
                                Rays                                                 Shadow



                                                 Reflected
                                                   Rays                               Penumbra




              Figure 2. The regions outside a convex object determined by an incident field.




Theorem 2.1 ([23]). If K is convex then, for all P, Q ≥ 0, the current η slow admits the representation
                                                         Q
                                                       P X
                                                       X
                 slow             slow
(2.12)       η          (x) = η          (x, k, α) =             k 2/3−2p/3−q bp,q (α, x)Ψ(p) (k 1/3 Z(α, x)) + RP,Q (k, α, x)
                                                       p=0 q=0

where the complex-valued functions bp,q and the real-valued function Z are smooth, and Ψ is entire in the
complex plane. Moreover, Z is positive in the illuminated region, negative in the shadow region, and vanishes
precisely to first order at the shadow boundary (see Figure 2). The function Ψ behaves asymptotically as
                                    ( P
                                         n        1−3p
                                         p=0 ap τ      + O(τ 1−3(n+1) ) as τ → ∞,
(2.13)                      Ψ(τ ) =          3
                                      c0 e−iτ /3−iτ β (1 + O(eτ c1 ))   as τ → −∞,

for some constants c0 and c1 > 0, where β = e−2πi/3 β1 and β1 is the right-most root of Ai. And the
remainder RP,Q satisfies
                              |Dxγ RP,Q (k, α, x)| ≤ CP,Q,γ (1 + k)− min{2P/3,Q+1/3}+1/3|γ|
for some constants CP,Q,γ .
   As was shown in [6], the representations (2.9), (2.12) can be used as the basis for an efficient (spectral)
numerical scheme for the solution of the scattering problem, which can deliver answers within any prescribed
accuracy in frequency-independent computational times. The procedure is based on the determination of
the slow envelope η slow which, from (2.8) and (2.9) clearly solves
                                  ∂G(x, y) ikα·(y−x) slow
                              Z
(2.14)           η slow (x) −              e         η    (y) ds(y) = 2ik α · ν(x), x ∈ ∂K.

web search: 
web search: https://people.bath.ac.uk/masigg/publications/preprints/DoGrSm06.pdf
web search: 
web search: 'Theorem 2.1'
exec
/bin/bash -lc 'curl --fail --location --max-time 35 --silent --show-error https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf | pdftotext -f 10 -l 12 -layout - -' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
exec
/bin/bash -lc 'curl --fail --location --max-time 35 --silent --show-error https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf | pdftotext -f 23 -l 28 -layout - -' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 2702ms:
Syntax Warning: Invalid shared object hint table offset
280                                                                                  F. Ecevit, F. Reitich


and
                                                   
         β γ                       γ                         γ
        Dx Dξ a(x, ξ ) = max D βy Dξ a(χα−1 (y), ξ ) : D βy Dξ a(χα−1 (y), ξ )
                                             
                                    γ
                            ∈ Dxβ Dξ a(x, ξ ) .

Definition 2.2 [Asymptotic expansions in the sense of Hörmander] Let M be a
                                                                         ν
p-dimensional C ∞ manifold, an open conic subset of M × Rq , and a j ∈ S ,δj ( )
                                             µ
where ν j → −∞ as j → ∞. We say that a ∈ S ,δ ( ) admits the asymptotic expan-
sion
                                               ∞
                                               
                                       a∼            aj
                                               j=0

if
                                                      µ
                                  a−          ai ∈ S ,δj ( )
                                       i< j

for every j = 0, 1, 2, . . . where µ j = maxi≥ j 
                                                 νi and µ = µ0 . Moreover, the function
                                                       µ
a is uniquely determined modulo S −∞   ,δ ( ) = µ S ,δ ( ) and has the same property
relative to every rearrangement of the series a j .
     With these definitions we can now state the main results from [32].
Theorem 2.1 [32] Let K ⊂ R p be a compact, convex set with smooth boundary ∂ K
having all principal curvatures everywhere positive. Then the asymptotic behavior of
ηslow (x) = ηslow (x, k) is as follows:
 (i) On the illuminated region ∂ K I L , ηslow (x, k) belongs to S1,0
                                                                  1 (∂ K I L × (0, ∞))

     and admits the asymptotic expansion [32, equation (1.15)]
                                                     
                                  ηslow (x, k) ∼            k 1− j a j (x)                         (2.9)
                                                      j≥0

       where a j (x) are complex-valued C ∞ functions. More precisely (cf. Defini-
       tion 2.2), for any N ∈ N ∪ {0} the difference

                                                              
                                                              N
                           r N (x, k) = η   slow
                                                   (x, k) −         k 1− j a j (x)
                                                              j=0

                   −N
       belongs to S1,0 (∂ K I L × (0, ∞)), and thus it satisfies the estimates
                            β n           
                            D D r N (x, k) ≤ Cβ,n,S (1 + k)−N −n                               (2.10)
                              x   k

       on any compact subset S of ∂ K I L for any multi-index β and n ∈ N ∪ {0}.

123
Multiple scattering iterations for high-frequency scattering problems                                     281


(ii) Moreover, in a vicinity of the shadow boundary ∂ K S B , ηslow (x, k) admits the
     asymptotic expansion [32, Theorem 9.27]
                                          
                     ηslow (x, k) ∼                k 2/3−2 p/3−q b p,q (x)  ( p) (k 1/3 Z (x))        (2.11)
                                          p,q≥0


      where b p,q and  are complex-valued C ∞ functions and Z is a real-valued
      C ∞ function that is positive on ∂ K I L , negative on ∂ K S R , and vanishes pre-
      cisely to first order on ∂ K S B . Moreover, the function  admits the asymptotic
      expansion [32, Lemma 9.9]

                                                  ∞
                                                  
                                     (τ ) ∼             c j τ 1−3 j as τ → ∞,
                                                   j=0


      and  is rapidly decreasing in the sense of Schwartz as τ → −∞; that is, for
      all N , n ∈ N ∪ {0},
                           ⎧                                  ⎫
                           ⎨             
                                         N −1                 ⎬
                     Dτn       (τ ) −          c j τ 1−3 j       = O(τ 1−3N −n ) as τ → ∞             (2.12)
                           ⎩                                  ⎭
                                         j=0


      and

                                    Dτn (τ ) = O(τ −N )              as τ → −∞.                       (2.13)

   Note that, on account of Definition 2.2, the asymptotic expansion (2.11) means
that, for any P, Q ∈ N ∪ {0}, the difference

                                                  
                                                  P,Q
        R P,Q (x, k) = ηslow (x, k) −                    k 2/3−2 p/3−q b p,q (x) ( p) (k 1/3 Z (x))
                                                 p,q=0

                −µ
belongs to S2/3,1/3 , µ = min {2P/3, Q}, in a vicinity of the shadow boundary and
thus
                       β n             
                       D D R P,Q (x, k) ≤ Cβ,n (1 + k)−µ−2n/3+|β|/3
                           x    k

for any multi-index β and n ∈ N ∪ {0}. As it turns out [16], this result can be combined
with that in (2.9) and with the exponential decay of ηslow in the deep shadow to deliver
the following corollary [16, Corollary 5.3].

Corollary 2.1 [16] Let K ⊂ R2 be a compact, strictly convex set with smooth
boundary ∂ K . Then the functions b p,q (x) can be suitably extended so that ηslow (x) =
ηslow (x, k) admits the asymptotic expansion (2.11) over the entire boundary ∂ K .


                                                                                                  123
282                                                                    F. Ecevit, F. Reitich


Remark 2.1 We note in connection with Corollary 2.1 that [16, Corollary 5.3] actually
states that
                        r             
                        D R P,Q (x, k) ≤ Cβ (1 + k)−µ+r/3 .
                          x


However, Corollary 2.1 as stated above follows exactly as in the proof of [16, Corollary
5.3] by noting that [16, inequality (5.14)] therein has the more general form (2.10)
above.

   As was shown in [6], the representations (2.7), (2.9) and (2.11) can be used as the
basis for an efficient (spectral) numerical scheme for the solution of the scattering
problem, which can deliver answers within any prescribed accuracy in frequency-
independent computational times. The procedure is based on the determination of the
slow envelope ηslow which, from (2.4) and (2.7), clearly solves

                 ∂G(x, y) ikα·(y−x) slow
ηslow (x) −              e         η (y) ds(y) = 2ik α · ν(x), x ∈ ∂ K . (2.14)
                  ∂ν(x)
            ∂K

The method of [6] relies on the iterative solution of a discretized version of (2.14),
which reduces the problem to (1) the determination of an appropriate finite-
dimensional representation of the unknown ηslow and (2) the design of an effective
quadrature formula for the integral in the left-hand side. The expansions (2.9) and
(2.11) provide the theoretical grounds to resolve the first problem: the discretization
is chosen to be equispaced, and frequency-independent, in the illuminated region and
it is refined in a neighborhood of the shadow boundaries to capture the corresponding
boundary layers. In accordance with (2.11), this neighborhood covers a region of size
proportional to k −1/3 , where the constant of proportionality is chosen so as to allow
for the neglect, to within a desired accuracy, of the (rapidly decaying) contributions
arising from the remaining, deep shadow region (cf. 2.13). Moreover, equations (2.12–
2.13) guarantee that a fixed, frequency-independent number of points can be placed
in these transition regions to obtain uniformly accurate solutions.
    The integration scheme, on the other hand, is based on an error controllable
extension of the Method of Stationary Phase [5]. More precisely, the non-oscillatory
nature of ηslow and the asymptotic behavior [20]

           G(x, y) = −2(x, y)
                      i
                   = − H0(1) (k|x − y|)
                      2
                         i         2
                    ∼−                   eik|x−y|−iπ/4 as k → ∞, x = y,
                         2    π k|x − y|

allows for the complete determination of the phase of the integrand in (2.14) for each
fixed value of the “target point” x. And, as shown in [6], this can be used to suitably
localize the integral around critical points (i.e. singular points of the integrand, and

123

 succeeded in 5841ms:
Syntax Warning: Invalid shared object hint table offset
A hybrid numerical-asymptotic boundary integral method                                  493


with
                                               Sk (s, t)
                      Wk (s, t) :=         (1)
                                                                   .
                                     (i/4)H0 (2k| sin((s − t)/2)|)

Here we have used a “singularity division” trick: the denominator in Wk (s, t) is the
(convolution kernel) which results from evaluating the numerator on the unit circle
γ (s) = (cos s, sin s). The singularity as s → t on the top and bottom of Wk are
the same, and the asymptotic behaviour as k → ∞, for s = t are also the same.
A little analysis shows that |Wk (s, t)| can be bounded independent of k ≥ 1, and
s, t ∈ [0, 2π ]2 . Hence
                             2      ⎡                                  ⎤2
       2π 2π                   2π 2π
                             
            Sk (s, t)v(t) dt  ≤ C ⎣ M0 (2k| sin((s − t)/2)|) |v(t)| dt ⎦ ds
                             
                             
       0   0                           0       0
                                       2π                            2
                                 ≤C            M0 (2k| sin(t/2)|) dt        v2 ,
                                           0

with C independent of k, where we have used the standard convolution estimate:
 f ∗ g ≤  f  L 1 (0,2π ) g. The required estimate for the second integral in (4.27) is
now a consequence of Lemma 4.13 with m = 0.
   The first integral on the right-hand side of (4.27) is estimated in an analogous
way, but instead we perform singularity subtraction using the function (−i/4)H1(1)
(2k| sin(s − t)/2|)|2 sin(s − t)/2|, and apply Lemma 4.13 with m = 1.                     

5 Asymptotics of the normal derivative of the total field

In this section we discuss the high frequency asymptotic behaviour of the function V
appearing in the decomposition (1.1), i.e.,

           v(s, k) := v(γ (s), k) = kV (s, k) exp(ikγ (s) · 
                                                            a), s ∈ [0, 2π ],         (5.1)

where v is the solution of (2.8). Throughout we shall require that Γ is a simple convex
C ∞ contour with non-vanishing curvature.
   The first (nonrigorous) results on this topic were by Fock (e.g., [22]). This was
followed by Ludwig [35] (applying the notion of “uniform” asymptotics) and subse-
quently by the rigorous analysis of Buslyaev [15,17]—see also [5,7].
   We begin by quoting, in Theorem 5.1 below, a well-known result from Melrose and
Taylor [37]. This is then used in Corollary 5.3 to obtain a decomposition of V into a
finite sum of explicit k−dependent terms, plus a controllable remainder. In turn this
is used to prove Theorem 5.4, which gives bounds on the derivatives of V (valid as
k → ∞), suitable for use in the subsequent numerical analysis.
   The following result is [37, Theorem 9.27] restricted to the two-dimensional case.
(The analysis in [37] is valid for all dimensions.) Note that here the formula in

                                                                                     123
494                                                                              V. Domínguez et al.


[37, Theorem 9.27] has been scaled by k −1 , because k is an explicit factor in (5.1).
Theorem 5.1 can essentially be found elsewhere in the literature. For example
“Fundamental Theorem” in [17, Sect. 1.9] is stated for the case of Neumann boundary
conditions and a point source incident wave, although the general method used there
can also be directly extended to the Dirichlet boundary conditions and plane wave
incidence which are relevant here [16].
Theorem 5.1 There exists ∆ > 0 such that V (s, k) has the asymptotic expansion:

                V (s, k) ∼          k −1/3−2 /3−m b ,m (s)Ψ ( ) (k 1/3 Z (s)),                (5.2)
                             ,m≥0

valid for s ∈ I∆ := (t1 − ∆, t1 + ∆) ∪ (t2 − ∆, t2 + ∆), where γ (t1 ) and γ (t2 ) are
the tangency points as described in Sect. 3. The functions b ,m , Ψ and Z have the
following properties.
  (i) b ,m are C ∞ complex-valued functions on I∆ .
 (ii) Z is a C ∞ real-valued function on I∆ , with simple zeros at t1 and t2 , which is
      positive-valued on (t1 , t2 ) ∩ I∆ and negative-valued on (t2 − 2π, t1 ) ∩ I∆ .
(iii) Ψ : C → C is an entire function specified by
                                                   
                                                    exp(−i zτ )
                       Ψ (τ ) := exp − iτ /3  3                   dz,               (5.3)
                                                      Ai e2πi/3 z
                                                     c

      where Ai is the Airy function ([2] Sect. 10.4) and c the is contour depicted in Fig. 2
      (cf. [37, (9.8)], where θ is any sufficiently small positive angle, thus ensuring the
      absolute convergence of (5.3), cf. [5, p.362]). Note that A+ (s) in [37, (9.8)] is
      exactly Ai(e2πi/3 s). Although this is not explicitly stated in [37], it is implicit
      there - for example compare [37, (3.19)] with [2, (9.3.37)]. Note also that [37]
      works in the context of the distributional theory of Fourier analysis, thus treating
      Fourier integrals in the weakest possible sense. Thus, although the domain of
      integration is not specified in [37, (9.8)], it is implicitly the real line. Deforming
      the integration path into the complex plane in the way we have described is a
      standard procedure which allows us to obtain an absolutely convergent integral
      with the same value. As a consequence the asymptotics of Ψ (τ ) for large |τ | are
      known. In particular, (see [37, Lemma 9.9]):

                  Ψ (τ ) = a0 τ + a1 τ −2 + a2 τ −5 + · · · + an τ 1−3n
                                          
                           + O τ 1−3(n+1) , as τ → ∞, where a0 = 0,                           (5.4)

      and this expansion remains valid for all derivatives of Ψ by formally differenti-
      ating each term on the right hand side, including the error term. Moreover, there
      exists β > 0 and c0 = 0 such that for any n ∈ N ∪ {0}
                                         
  Dτn Ψ (τ ) = c0 Dτn exp − iτ 3 /3 − iτ α1 (1 + O(exp(−|τ |β))), as τ → −∞,
                                                                                              (5.5)

123
A hybrid numerical-asymptotic boundary integral method                                    495


Fig. 2 The contour c in the
complex plane




     where α1 = exp(−2πi/3)ν1 and ν1 < 0 is the right-most root of Ai. (Recall
     that the roots of Ai(z) are all real and negative cf. [2] Sect. 10.4). Hence, when
     τ → −∞ the function Ψ , as well as its derivatives decrease exponentially but
     in a very oscillating way.

Remark 5.2 We would like to make several clarifying remarks about Theorem 5.1.
   The function Ψ defined in (5.3) is often called “Fock’s integral” and can be found
in the works of Fock e.g., [22, Sect. 7, 12]. Its properties were studied in detail in
e.g., [15, Sect. 3]. [Note that Fock’s 1965 book [22] is in fact a collection of English
translations of his earlier papers written in Russian, in particular Chap. 7 (1948) and
Chap. 12 (1949).]
   The asymptotics in (5.5) are not given explicitly in [37] but may be deduced easily
by applying the theory of residues to the contour integral in (5.3)—see, e.g., [5, p.393],
[15, Lemma 8]. The function Z (s) can be found explicitly in the two-dimensional case,
see e.g., [15, (45.1)].
   The precise meaning of the asymptotic expansion in (5.2) can be made clear
using the symbol classes of Hörmander (see, e.g., [27, p. 236, Definition 7.8.1], [37,
p. 249]). In the context of our problem, a function p = p(s, k) (where s ∈ [0, 2π ] and
                                              µ
k ∈ (0, ∞)), is said to lie in the class Sρ,δ (for all (s, k) in some subdomain of
[0, 2π ] × (0, ∞)), if
              α n           
              D D p(s, k) ≤ Cα,n (1 + k)µ−ρα+δn , α, n ∈ N ∪ {0}.
                k s

Using this formalism, (5.2) can be written more explicitly as follows: Choose any
µ < 0. Then, for all L , M ∈ N∪{0} sufficiently large (depending on µ), the remainder

                                    L ,M
            R L ,M := V (s, k) −           k −1/3−2 /3−m b ,m (s)Ψ ( ) (k 1/3 Z (s)),
                                    ,m=0

satisfies
                                   µ
                       R L ,M ∈ S2/3,1/3 for (s, k) ∈ I∆ × (0, ∞)                        (5.6)

                                                                                        123
496                                                                                    V. Domínguez et al.

                                                                                                   µ
(i.e., ρ = 2/3, δ = 1/3 in this case). Note that although the symbol class S2/3,1/3
is explicit in [37, (1.17)], it remains implicit in much of the rest of [37]. The above
interpretation of (5.2) is equivalent to saying that (5.2) is a conventional asymptotic
expansion and remains so under term-by-term differentiation on both sides with respect
to both s and k. This standard use of the ∼ symbol is prevalent throughout the rigorous
asymptotics and microlocal analysis literature and it always has the same meaning.
    In view of our explicit definition, the functions b ,m , Ψ and Z are all necessarily
smooth (C ∞ ) functions of their arguments.
    It is also clear that the function Z can be extended (nonuniquely) to a C ∞ 2π -
periodic function which is positive-valued on (t1 , t2 ) and negative-valued on
(t2 − 2π, t1 ) and from now on we assume this extension has been made.
Corollary 5.3 With the same notation as Theorem 5.1, the functions b ,m can be
extended to 2π -periodic C ∞ functions such that, for all L , M ∈ N ∪ {0}, the decom-
position
                   ⎡                                                         ⎤
                        L ,M
       V (s, k) = ⎣             k −1/3−2 /3−m b ,m (s)Ψ ( ) (k 1/3 Z (s))⎦ + R L ,M (s, k).            (5.7)
                        ,m=0

holds for all s ∈ [0, 2π ], with remainder term satisfying, for all n ∈ N ∪ {0},
                     n              
                     D R L ,M (s, k) ≤ C L ,M,n (1 + k)µ+n/3 , where
                       s
                                                 (                   )
                                                   2
                                    µ := − min       (L + 1), (M + 1) .                                (5.8)
                                                   3

and C L .M,n is independent of k.
Proof Our first step is to derive the result for s ∈ I∆ from Theorem 5.1. To do this,
simply choose any L , M ∈ N ∪ {0} and µ as in (5.8) and, for convenience, set

                   a ,m (s, k) = k −1/3−2 /3−m b ,m (s)Ψ ( ) (k 1/3 Z (s)).

Then, by Remark 5.2, there exist integers L  ≥ L and M  ≥ M such that R L  ,M  ∈
 µ
S2/3,1/3 and (by (5.7) written in two different ways),
                        ⎧                                   ⎫
                        ⎨      L       M       L   M     ⎬
      R L ,M (s, k) =                        +                  a ,m (s, k) + R L  ,M  (s, k).       (5.9)
                        ⎩                                   ⎭
                            =L+1 m=0             =0 m=M+1


    Now, using the expansions (5.4), (5.5) and the fact that Ψ ∈ C ∞ (R), we obtain, for
all τ ∈ R, the estimates

                               |Ψ (τ )| ≤ C0 (1 + |τ |),                                           (5.10)
                                    
                             |Ψ (τ )| ≤ C1 ,                                                       (5.11)
                            |Ψ ( ) (τ )| ≤ C (1 + |τ |)−2− , for            ≥ 2,                   (5.12)

123
A hybrid numerical-asymptotic boundary integral method                                  497


with C independent of k. Using (5.10)–(5.12), a direct calculation shows that
                  −m                          −1/3−2 /3−m
a0,m (s, k) ∈ S2/3,1/3    and a ,m (s, k) ∈ S2/3,1/3        , when ≥ 1. Hence for the
                                                                              µ
range of and m in the double summations in (5.9), we have a ,m ∈ S2/3,1/3 , with µ
                                                                         
as chosen above. Combining this and the stated property of L , M with (5.9) shows
                                                           µ
that the first term on the right-hand side of (5.9) is in S2/3,1/3 for (s, k) ∈ I∆ × (0, ∞).
Since R L  ,M  has the same property, the required result follows.
   To complete the proof we shall extend the result to all s ∈ [0, 2π ], with appropriate
2π -periodic C ∞ complex-valued functions b ,m . A way to establish this is, for example,
by employing known asymptotic results in the illuminated zone (t1 + ∆/2, t2 − ∆/2)
(“geometrical optics”) and in the shadow zone (t2 − 2π + ∆/2, t1 − ∆/2) (“extra-
polynomial decay”—i.e., decay faster that any inverse power of k).
   Consider first the illuminated zone. The required asymptotics can be found (for
example) in [37, (1.15)], stated there without
                                           *      proof or a precise reference as a com-
monly well-known fact as V (s, k) ∼ j≥0 k − j d j (s), with d j ∈ C ∞ (t1 + ∆/2,
t2 − ∆/2). Interpreting this as in Corollary 5.3, this may be written:


                                         N
                          V (s, k) =          k − j d j (s) + r N (s, k),            (5.13)
                                        j=0



where, for all n ≥ 0,

           n           
           D r N (s, k) ≤ c N ,n (1 + k)−N −1 , s ∈ (t1 + ∆/2, t2 − ∆/2),          (5.14)
             s



with c N ,n independent of k (but dependent on ∆). (The first term in (5.13) is the
well-known geometric optics approximation d0 (s) = 2iν(s).â, where ν is the out-
ward unit normal to the scatterer Γ .) For additional statements and proofs, see e.g.,
[36, Theorem II], [18], [17, Theorem 8] and [45]. (The reference [17] discusses the
Neumann boundary condition and point source incidence; the extension to Dirichlet
conditions is straightforward while plane wave incidence can be handled by viewing
it as a limit of a sequence of increasingly remote and appropriately magnified point
sources, as in e.g., [6, Sect. A.2].)
    We argue next that (5.13) implies the validity of (5.7) on all of (t1 , t2 ), with b ,m
replaced by a suitable C ∞ extension. To see this, first suppose that such an exten-
sion does exist and denote it b̃ ,m . Then, for s ∈ (t1 + ∆/2, t2 − ∆/2), replacing
Ψ ( ) (k 1/3 Z (s)) in (5.7) by its asymptotics as k → ∞ (using 5.4), and performing
a straightforward re-arrangement, we see that (5.7) adopts the form (5.13) for suffi-
ciently large L and M, provided the b̃ ,m satisfy the equations (with an as in 5.4):


     d0 (s) = a0 b̃0,0 (s)Z (s),
                                      
     d1 (s) = a0 b̃0,1 (s)Z (s) + b̃1,0 + a1 b̃0,0 (s)(Z (s))−2 ,


                                                                                 123
498                                                                           V. Domínguez et al.

                                             
      d j (s) = a0 b̃0, j (s)Z (s) + b̃1, j−1
                             ⎡                  ⎤
                               +−1
                +            ⎣ (1 − 3n − p)⎦ an b̃ ,m (s)(Z (s))1−3n− ,           j ≥ 2,
                    +m+n= j   p=0
                     n≥1
                                                                                         (5.15)
                              ,
(with the convention that −1     p=0 x p := 1). Since a0 = 0 and Z (s) = 0 for s ∈
(t1 + ∆/2, t2 − ∆/2), it is easy to see that one can always (non-uniquely) select b̃ ,m
so that the Eq. (5.15) hold for this range of s. Inserting the chosen b̃ ,m into (5.7) and
using this to define R L ,M (s, k) for s ∈ (t1 + ∆, t2 − ∆), we then see that (5.8) holds
there.
   Finally we join the illuminated and transition zones by “matching” b̃ ,m and b ,m
in the overlapped regions (t1 + ∆/2, t1 + ∆) and (t2 − ∆, t2 − ∆/2) in a standard
way, i.e., re-defining b ,m (s) on [t1 − ∆, t2 + ∆] as χ (s)b̃ ,m (s) + (1 − χ (s))b ,m (s),
where χ ∈ C ∞ is a cut-off function: χ (s) ≡ 1 for s ∈ [t1 + ∆, t2 − ∆], χ (s) ≡ 0 for
s ≤ t1 + ∆/2 and s ≥ t2 − ∆/2.
   The extension into the (deep) shadow zone (t2 − 2π + ∆, t1 − ∆) is performed in
a similar way by employing results on extra-polynomial decay of the total wave field,
see e.g., [36, Sect. 2], [17, Sect. 1.9]. These results imply an asymptotic expansion of
the form (5.13) and (5.14) with all the coefficients d j (s) being identically zero, for
s ∈ (t2 − 2π + ∆/2, t1 − ∆/2). Combining this with (5.5) implies in fact that any
C ∞ continuation of b ,m into the shadow zone would suffice. Notice in passing that
although this argument is sufficient for the present proof, it can be further sharpened
to prove exponential, rather than extra-polynomial, decay in the deep shadow. This is
important later in the paper (see Theorem 6.5).                                           
   We make use of this theorem by deriving the following estimates for the derivatives
of V (s, k) with respect to s, which will be directly useful in our numerical analysis.
Theorem 5.4 For all n ∈ N ∪ {0} there exist constants Cn > 0 independent of k and
s such that for all k sufficiently large,
                    ⎧
                    ⎪ C ,                                                   n = 0, 1,
                    ⎨ n       n                                       
 |Dsn V (s, k)| ≤                                                                        (5.16)
                    ⎩ Cn 1 +
                    ⎪                k ( j−1)/3 (1 + k 1/3 |ω(s)|)− j−2 ,   n ≥ 2,
                               j=2

where ω(s) := (s − t1 )(t2 − s).
Proof Throughout this proof Cn denotes a generic constant independent of s and k
but possibly depending on n, whose value may change from line to line. Note first
that, by the properties of Z (see Theorems 5.1 and 5.2), we have

                                      Z (s) = h(s)ω(s),                                  (5.17)

where h is a smooth positive real function bounded away from zero on s ∈ [0, 2π ].

123

web search: 
exec
/bin/bash -lc "curl --fail --location --max-time 35 --silent --show-error https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf | pdftotext -layout - - | rg -n -A 65 -B 10 'Theorem 3\\.3|\\(3\\.43\\)'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
exec
/bin/bash -lc 'curl --fail --location --max-time 35 --silent --show-error https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf | pdftotext -f 2 -l 5 -layout - -' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 2205ms:
Syntax Warning: Invalid shared object hint table offset
472                                                                      V. Domínguez et al.


of freedom. Numerical solutions with a relative error of about 10−5 are obtained on
domains of size O(1) for k up to 800 using about 60 degrees of freedom.
Mathematics Subject Classification (2000) High frequency · Acoustic scattering ·
Boundary integral method · Hybrid numerical-asymptotic · Wave-number robust

1 Introduction

In this paper we devise, analyse and implement an algorithm for computing the scat-
tering of plane waves in two space dimensions by an arbitrary smooth convex scatterer.
Our method is based on the direct boundary integral method and the Galerkin approx-
imation, but instead of using ansatz functions constructed directly from (piecewise)
polynomials, we use an ansatz which incorporates the rigorously known asymptotic
properties of the normal derivative of the total field, obtainable from e.g., [37]—see
also [15,17].
   If the incident field is a plane wave exp(ikx · a), for some unit vector a, and if the
scatterer is supposed to be of “sound soft” type, then the scattered field everywhere
exterior to the object can be determined by computing the “surface current” v := ∂ν u,
on the boundary Γ of the scatterer, where ∂ν denotes the normal derivative on Γ ,
directed outward from the scatterer, and u is the total field (incident plus scattered
fields). It is also known that, in the case of a convex scatterer, v can be expressed as

                       v(γ (s), k) = kV (s, k) exp(ikγ (s) · 
                                                             a ),                     (1.1)

with γ denoting arc-length parametrisation on Γ , where V (·, k) oscillates less rapidly
than v(·, k), for large k. The asymptotic analysis for k → ∞ also implies that Γ
can be decomposed into four zones: the illuminated zone, the shadow zone and the
transition or “Fock” domains which lie between these [22]. In each of these regions,
explicit estimates can be given for the rate of growth of V (s, k). The choice of precise
boundaries between the transition zones and the other zones turns out to be of particular
importance in practice.
   Our Galerkin method only approximates the slowly varying amplitudes V (s, k) in
each zone, and in computational experiments suffers negligible loss of accuracy for
a fixed number of degrees of freedom as k → ∞. This should be compared to the
usual boundary element methods, which approximate the complete oscillatory solution
v by (piecewise) polynomials. Although these can be very effective for moderate
frequencies (e.g., [23]), to preserve accuracy as k grows, it is normally necessary to
increase the number of degrees of freedom with at least O(k), leading to a growth in
complexity as k increases. The method in the present paper avoids such a growth of
complexity.
   The model problem considered here is chosen because it contains enough features
of more general scattering problems to be of general interest, but is also simple enough
to allow a substantial amount of rigorous analysis. Extensions to more general scat-
tering geometries may have to take account of more complicated asymptotics, such
as diffraction from edges or corner points (see [6,8,9] and the references therein)
or multiple scattering [11,12,20]. The idea of this paper is to show that k-robust

123
A hybrid numerical-asymptotic boundary integral method                                 473


numerical methods with a complete error analysis are possible, and to prepare the
ground for further developments.
    We remark that several other authors have considered the introduction of oscilla-
tory ansatz functions into numerical boundary element schemes. Our method is most
closely related to those of Abboud et al. [1], Bruno et al. [11] and Giladi and Keller
[26]. In [1] (which considered a different boundary integral equation with spurious
frequencies), an ansatz similar to (1.1) was used globally on Γ , the analogue of V
was approximated by a boundary element Galerkin method and an estimate for the
consistency error was then stated. This suggested that h must be chosen proportional
to k −1/3 to preserve accuracy as k → ∞. In [11] the ansatz (1.1) was used directly,
the resulting integral equation for V (·, k) was solved by a Nyström scheme, and
k-independent convergence was observed experimentally. In the Nyström method, a
cube root change of variable was employed in the transition zones [where V (·, k)
still oscillates, but more moderately than v(γ (·), k)] in order to achieve robustness as
k → ∞. In the Galerkin scheme of the present paper the oscillation in the transition
zones is handled by allowing these zones to shrink with k (according to a delicate
formula described below) and using polynomial approximations there which are inde-
pendent of the polynomials employed in the illuminated part. Neither Abboud et al.
[1] nor Bruno et al. [11] attempt a rigorous error analysis. The paper [26] considers a
collocation method also based on an ansatz similar to (1.1) but with a more particular
treatment of “creeping waves” just behind the shadow boundary. Numerical results are
given showing good robustness properties, but again no error analysis is given. Since
Giladi and Keller [26] considers only single layer potential formulations it also suffers
from spurious frequencies and so a full error analysis will not be possible without
modifications.
    In related work, Langdon and Chandler-Wilde [31] consider the case of scatter-
ing from an infinite impedance line, where the asymptotics of the scattered wave
can be derived directly from the mathematical model. They were able to then pro-
pose an algorithm based on approximation only of slow variables and moreover to
prove rigorously its robustness with respect to k, i.e., the constants in the stability and
consistency estimates were shown not to blow up if k → ∞. More recent work of
Arden, Chandler-Wilde and Langdon [4,32] has extended the results of Langdon and
Chandler-Wilde [31] to convex polygons. An extensive survey of other approaches to
the use of oscillatory ansatz functions in high-frequency scattering is given in [31].
    In this paper we devise approximations of v(·, k) in (1.1) by using algebraic poly-
nomial approximations of V (·, k) in certain carefully chosen illuminated, shadow and
shadow boundary-zones of Γ . That is, we use a non-standard variant of the p-version
of the boundary element method to approximate V (·, k). The resulting finite dimen-
sional subspaces are then used inside a Galerkin scheme to obtain approximations
of v. We undertake a complete error analysis of this type of approximation and prove
its stability and superalgebraic convergence for fixed k. Most importantly, by a careful
analysis of the k dependence of the constants appearing in the error analysis, we also
prove that, to obtain bounded discretisation error as k → ∞, the polynomial degrees
need to grow only very mildly with k, with k 1/9 being typical theoretical growth rate.
Under an assumption on the coercivity of the integral operator (which is satisfied by
circular scatterers), we prove that the actual Galerkin error enjoys the same property.

                                                                                123
474                                                                   V. Domínguez et al.


In practice the error appears to be essentially independent of k, for the range of k
which we have tested.
   The plan of this paper is as follows. In Sect. 2 we review the scattering problem
and its reformulation as a boundary integral equation (using the combined potential
approach). In Sect. 3 we briefly explain the Galerkin scheme for the boundary integral
equation and present the necessary ingredients for its error analysis. In Sect. 4 we
show that the bilinear form underlying the Galerkin method is continuous in L 2 , for
any suitably smooth 2D boundary, and that the continuity constant grows at worst
with O(k 1/2 ), as k → ∞. We also show using a more delicate Fourier analysis that,
for the case of spherical geometries (in 2D or 3D), the bilinear form is L 2 -coercive,
with coercivity constant independent of k, as k → ∞ and the O(k 1/2 ) bound on
the continuity constant can be improved to O(k 1/3 ). These results apply to both the
Brakhage-Werner combined potential operator and the closely related formal adjoint
of it (sometimes called the Burton-Miller operator [14]).
   The latter operator is the one of chief interest in this paper, since it appears in
the integral equation with the physically relevant solution v in (1.1). In Sect. 5 we
summarise the rigorous asymptotics of v and in particular we obtain estimates for the
derivatives of the slowly varying amplitude V which is approximated in the Galerkin
scheme. In Sect. 6 we use the results from Sect. 5 to derive error estimates for our
Galerkin scheme, in which the dependence on the wave number k is made explicit.
   In Sect. 7 we describe numerical experiments which illustrate the convergence
of our algorithm. In our experiments the method converges superalgebraically with
respect to the polynomial degrees used and does not degrade at all as k → ∞.



2 The scattering problem

Suppose that Ω ⊂ R2 is a closed bounded convex domain with a C ∞ boundary Γ and
that Ω  := R2 \Ω is the corresponding exterior domain. We shall consider an acoustic
incident plane wave:


                          u I (x) := exp(ikx · â), x ∈ R2 ,


with direction given by the unit vector â ∈ R2 . This is scattered by Ω to produce
a scattered wave u S . The total wave u := u I + u S is a solution of the Helmholtz
equation:


                               ∆u + k 2 u = 0 in Ω  ,                             (2.1)


and u S satisfies the usual radiation condition:

                                                  
                 ∂r u S (x) − iku S (x) = o |x|−1/2 , as |x| → ∞,


123
A hybrid numerical-asymptotic boundary integral method                                   475


where ∂r denotes the radial derivative. We shall consider the sound-soft scattering
problem, in which case
                                                                
                    u = 0 on Γ       equivalently u S = −u I on Γ .                 (2.2)

This problem can be formulated as a boundary integral equation in various ways.
Because we wish to exploit known asymptotic formulae involving u (or u S ) for large
k, we favour here the direct approach, in which the unknown v(x) := (∂ν u)(x), x ∈ Γ
satisfies the combined potential integral equation (see, e.g., [19]):

     1
       v + Dk v − ikSk v = ∂ν u I − iku I , or, more abstractly, Rk v = f k         (2.3)
     2

where Sk and Dk are the single layer operator and its normal derivative given, for
x ∈ Γ , by:
                                                         
                                                                             
  Sk v(x) =       Φk (x − y)v(y)dy        and Dk v(x) =       ∂ν(x) Φk (x − y) v(y) dy
              Γ                                           Γ
                                                                                    (2.4)

and Φk (x) = (i/4)H0(1) (k|x|) (with H0(1) denoting the Hankel function of the first
kind of order zero) is the usual fundamental solution of the Helmholtz equation in 2D.
   The operator Rk in (2.3) is closely related to the classical Brakhage–Werner oper-
ator [10]:

                                           1
                                  Pk :=      I + Lk − ikSk                          (2.5)
                                           2

where
                                      
                                                         
                          Lk v(x) =       ∂ν(y) Φk (x − y) v(y) dy                  (2.6)
                                      Γ


is the double layer potential, and which arises in the indirect approach to scattering
problems. We are only interested in this paper in approximating (2.3) (since its solution
v has physical meaning and the asymptotic analysis below exploits this), but the
estimates in Sect. 4 will be valid for both Rk and Pk .
    Suppose
                                                         
                                 Γ = γ (s) : s ∈ [0, 2π ]                           (2.7)

is a 2π -periodic parametrisation of Γ chosen, for convenience, to be proportional
to arc-length parametrisation on Γ . Then (2.3) can be rewritten as an equation on

                                                                               123

web search: 
 succeeded in 2771ms:
Syntax Warning: Invalid shared object hint table offset
2322-   The second main result of this section, summarized in the next theorem, provides
2323-an explicit relation between successive multiple scattering iterations in terms of the
2324-local geometry of the scatterers at the contact points of broken rays. Moreover, as
2325-we detail in Theorem 3.4, it further allows for a rigorous justification of generalized
2326-geometrical optics approximations for multiple scattering iterations.
2327-
2328-                                                                                            123
2329-306                                                                             F. Ecevit, F. Reitich
2330-
2331-
2332:Theorem 3.3 For m ≥ 0, given a compact subset S of the illuminated region ∂ K mI L
2333-(cf. 3.6) and a wavenumber k0 > 0, there exists a constant C S,k0 > 0 such that, for
2334-all (x, k) ∈ S × (k0 , ∞), there holds
2335-                                               
2336-                          slow                 
2337:                          η0 (x) − 2ik α · ν(x) ≤ C S,k0 ,                 (3.43)
2338-
2339-and, when m ≥ 1,
2340-                               ! m "−1/2 slow m        
2341-                slow                                   
2342-               ηm (x) − Q m (x) Rm (x)  ηm−1 (Xm−1 (x))
2343-                    ≤ C S,k0 .
2344-                                                                                            (3.44)
2345-
2346-Here
2347-                                             $                                       %−1
2348-                    x − Xm−1
2349-                         m (x)                    x − Xm−1
2350-                                                       m (x)
2351-        Q m (x) =                   · ν(x)                           · ν(Xm−1
2352-                                                                          m
2353-                                                                              (x))
2354-                    |x − Xm−1
2355-                          m (x)|                 |x − Xm−1
2356-                                                       m (x)|
2357-
2358-
2359-and R mj (x) is defined recursively as
2360-                       ⎧ m
2361-                       ⎨ b1 (x)
2362-                       ⎪                     $                     % if j = 1
2363-            R mj (x) =                                     1                                (3.45)
2364-                       ⎪ bmj (x) + cmj (x)
2365-                       ⎩                         1−                   if 2 ≤ j ≤ m
2366-                                                      R mj−1 (x)
2367-
2368-where
2369-                                m (x)) |X m (x) − X m (x)|
2370-                           2κ(X j−1       j         j−1
2371-           bmj (x) = 1 +                                                  1≤ j ≤m
2372-                           X jm (x) − X j−1
2373-                                        m (x)
2374-                                                      · ν(X j−1
2375-                                                            m (x))
2376-                           |X jm (x) − X j−1
2377-                                         m (x)|
2378-
2379-                       |X jm (x) − X j−1
2380-                                     m (x)|
2381-           cmj (x) =                                  2≤ j ≤m                               (3.46)
2382-                       |X j−1
2383-                          m (x) − X m (x)|
2384-                                    j−2
2385-
2386-and κ(z) denotes the curvature at the point z.
2387-
2388-Remark 3.1 Note that the definition of the sequence {R mj (x)}1≤ j≤m coincides pre-
2389-                         
2390-cisely with that of S j−1 1≤ j≤m in equations (A.10–A.11) of Appendix A and it is
2391-therefore related to the second derivatives of the phase through the corresponding
2392-version of (A.9).
2393-
2394:   The proof of Theorem 3.3 is based on an asymptotic analysis of the integrals in
2395-(3.10–3.11). The first result below determines the asymptotic value of the right-hand
2396-side of (3.11), which correspond to the normal derivative of the field u m−1 (cf. Eq. 3.17)
2397-scattered by a current generated on the m − 1st obstacle in the path and evaluated on
2398-the mth obstacle.
2399-
2400-123
2401-Multiple scattering iterations for high-frequency scattering problems                          307
2402-
2403-
2404-Lemma 3.4 [Asymptotic behavior of right-hand sides] For m ≥ 1, concerning the
2405-right-hand side in (3.11) we have that, given a wavenumber k0 > 0, there exists a
2406-constant Ck0 > 0 such that
2407-                      
2408-                      
2409-                            ∂G(x, y) slow
2410-                      
2411-                                     η    (y) eik{ϕm−1 (y)−ϕm (x)} ds(y)
2412-                              ∂ν(x) m−1
2413-                      ∂ K m−1
2414-                                                                   
2415-                                                                   
2416-                                   ! m "−1/2 slow m                
2417-                                                                   
2418-                         −Q m (x) Rm (x)        ηm−1 (Xm−1 (x)) ≤ Ck0
2419-                                                                   
2420-                                                                   
2421-
2422-holds for all (x, k) ∈ ∂ K m × (k0 , ∞). Here Q m (x) and Rm
2423-                                                           m (x) are as defined in
2424-
2425:Theorem 3.3.
2426-
2427-Proof Let m ≥ 1. As in the proof of Lemma 3.1, first we use visibility and no-occlu-
2428-sion conditions to choose an ε > 0 such that K m ⊂ Om−1,3ε
2429-                                                     IL    (cf. 3.26); next we write
2430-the right-hand side of (3.11) as
2431-
2432-                  ∂G(x, y) slow                                               3
2433-                          ηm−1 (y) eik{ϕm−1 (y)−ϕm (x)} ds(y) =   I J (x, k)
2434-                   ∂ν(x)
2435-           ∂ K m−1                                                            J =1
2436-
2437-
2438-where
2439-
2440-                                          ∂G(x, y) slow
2441-I J (x, k) = e−ikϕm (x)          J (y)           η     (y) eik ϕm−1 (y) ds(y),      J = 1, 2, 3,
2442-                                           ∂ν(x) m−1
2443-                         ∂ K m−1
2444-
2445-
2446-and  J (J = 1, 2, 3) is a smooth partition of unity on ∂ K m−1 specified by
2447-  (i)   1 ≡ 1 on ∂ K m−1
2448-                      I L \∂ K S B
2449-                              m−1,2ε , and 1 ≡ 0 on ∂ K m−1 ∪ ∂ K m−1,ε ,
2450-                                                         SR        SB
2451-
2452- (ii)   3 ≡ 1 on ∂ K m−1
2453-                      S R \∂ K S B
2454-                              m−1,2ε , and 3 ≡ 0 on ∂ K m−1 ∪ ∂ K m−1,ε ,
2455-                                                         IL        SB
2456-
2457-(iii)   1 + 2 + 3 ≡ 1 on ∂ K m−1
2458-                                                                        (1)           (1)
2459-(note that 2 = 12 + 22 ; see Fig. 11); we then use d H0 (z)/dz = −H1 (z) to get
2460-the identity
2461-
2462-                         (1)
2463-        ∂G(x, y)    i ∂ H0 (k|x − y|)   ik x − y           (1)
2464-                 =−                   =            · ν(x) H1 (k|x − y|)
2465-         ∂ν(x)      2      ∂ν(x)         2 |x − y|
2466-
2467-and we introduce the decomposition
2468-
2469-                              ∂G(x, y)
2470-                                       = G N1 (x, y) + G N2 (x, y)                          (3.47)
2471-                               ∂ν(x)
2472-
2473-                                                                                        123
2474-308                                                                                        F. Ecevit, F. Reitich
2475-
2476-
2477-valid for k|x − y|  1 where
2478-
2479-                 j                ik x − y            j
2480-               G N (x, y) =                  · ν(x) H1,N (k|x − y|),                 j = 1, 2,         (3.48)
2481-                                   2 |x − y|
2482-
2483-        j
2484-and H1,N (k|x − y|) ( j = 1, 2) are as given by (3.30)-(3.31). We leave it to the inter-
2485-                                                                                 j            j
2486-ested reader to repeat Steps 1 and 3 of Lemma 3.1, replacing G N with H1,N , to deduce
2487-                   −∞
2488-that I J (x, k) ∈ S1,0 (∂ K m × (0, ∞)) for J = 2, 3. We estimate I1 by showing that,
2489-for all k0 > 0, there holds
2490-
--
2656-                    ϕ (t∗ ) |x − Xm−1               m−1
2657-
2658-
2659-which delivers (3.50) by Remark 3.1, Definition (A.9), and the fact ηm−1
2660-                                                                     slow ∈ S 1
2661-                                                                             1,0
2662-(∂ K m−1
2663-     I L × (0, ∞)).                                                             
2664-                                                                                
2665-
2666:   To complete the proof of Theorem 3.3 we need only show that, for a target point
2667-in the mth illuminated region, the integrals on the left-hand sides of (3.10–3.11) are
2668-bounded independently of k. To this end, we will make use of the following identities.
2669-                                                                                   
2670-Lemma 3.5 Denote the parametrization of ∂ K m (m ≥ 0) as y(τ ) = y 1 (τ ), y 2 (τ ) ,
2671-and let
2672-
2673-          f (t, τ ) = ϕm (y(τ )) − ϕm (y(t)) and g(t, τ ) = |y(τ ) − y(t)|
2674-
2675-Then
2676-                           ⎧     ·
2677-                           ⎪
2678-               ∂ f (t, τ ) ⎨ α · y(τ )
2679-                           ⎪                                 if m = 0
2680-                           =                                                           (3.56)
2681-                   ∂τ        ⎪
2682-                             ⎪  y (τ ) − ym−1 (τ ) ·
2683-                             ⎩ m                     · y(τ ) if m ≥ 1
2684-                               |ym (τ ) − ym−1 (τ )|
2685-
2686-123
2687-Multiple scattering iterations for high-frequency scattering problems                        311
2688-
2689-
2690-and
2691-
2692-                        ∂g(t, τ )    y(τ ) − y(t) ·
2693-                                  =                · y(τ )              if τ = t,         (3.57)
2694-                          ∂τ        |y(τ ) − y(t)|
2695-
2696-where, for m ≥ 1 and y(τ ) ∈ ∂ K m , we denote by (y0 (τ ), . . . , ym (τ )) ∈ ∂ K 0 × · · · ×
2697-∂ K m the broken (m + 1)-ray terminating at y(τ ).
2698-
2699-Proof Taking the parametrizations of ∂ K i as yi = yi (τi ) (0 ≤ τi ≤ 2π ) for 0 ≤ i ≤
2700-m, a direct calculation yields
2701-
2702-   ∂ f (t, τm )       y1 − y0                ·   dτ0
2703-                = α−                      · y0
2704-       ∂τm           |y1 − y0 |                  dτm
2705-                       
2706-                       m−1
2707-                               yi − yi−1    yi+1 − yi               ·    dτi    ym − ym−1 ·
2708-                   +                      −                       · yi       +             ·y
2709-                              |yi − yi−1 | |yi+1 − yi |                  dτm   |ym − ym−1 | m
2710-                       i=1
2711-
2712-which reduces to (3.56) since the tuple (y0 , . . . , ym ) is the broken (m + 1)-ray termi-
2713-nating at ym (τm ). The proof of (3.57) is straightforward.                              
2714-                                                                                         
2715-
2716-   With the identities (3.56) and (3.57), we are now in a position to prove the following
2717-lemma.
2718-Lemma 3.6 [Asymptotic behavior of left-hand sides] For m ≥ 0, concerning the
2719-left-hand side integral in (3.10–3.11) we have that, given a compact subset S of the
2720-illuminated region ∂ K mI L and a wavenumber k0 > 0, there exists a constant C S,k0 > 0
2721-such that
2722-                                                   
2723-                                                   
2724-      ∂G(x, y) slow                                
2725-                            ik{ϕm (y)−ϕm (x)}      
2726-                ηm (y) e                      ds(y) ≤ C S,k0 , (x, k) ∈ (S × (k0 , ∞)).
2727-       ∂ν(x)                                       
2728-∂ K m                                              
2729-
2730-Proof As with the right-hand side integrals, given a compact set S ⊂ ∂ K mI L , first we
2731-choose an ε > 0 that we then use to divide the left-hand integral into three parts.
--
2880-
2881-
2882-                                                                                             123
2883-314                                                                                F. Ecevit, F. Reitich
2884-
2885-
2886-These equalities, on the other hand, follow from the first order vanishing of F1 (u, k)
2887-at u = 0.                                                                             
2888-                                                                                      
2889-
2890:   As a consequence of Theorem 3.3, we have the following result which will
2891-constitute the starting point of our derivation of a rate of convergence formula on
2892-periodic orbits in Sect. 4.
2893-
2894-Theorem 3.4 [Generalized geometrical optics approximations] For m ≥ 0, given a
2895-compact set S ⊂ ∂ K mI L and a wavenumber k0 > 0, there exists a constant C S,k0 > 0
2896-such that
2897-                                  
2898-                                  
2899-              ηm (x) − 2ik ηmA (x) ≤ C S,k0 , (x, k) ∈ S × (k0 , ∞).         (3.61)
2900-
2901-
2902-Here, ηmA is defined over the entire boundary ∂ K m by
2903-                                                  
2904-                                                      α · ν(x),      m = 0,
2905-                ηmA (x) = (−1)m eikϕm (x) ×                                                    (3.62)
2906-                                                      βm (x) γm (x), m ≥ 1
2907-
2908-where
2909-
2910-                       #
2911-                       m
2912-                                  1                         x − Xm−1
2913-                                                                 m (x)
2914-           βm (x) =          ,              and γm (x) =                      · ν(x)           (3.63)
2915-                                 R mj (x)                  |x − Xm−1
2916-                                                                 m (x)|
2917-                       j=1
2918-
2919-
2920:and where R mj (x) are as given in Theorem 3.3.
2921-
2922:Proof For m = 0, the result follows upon using Theorem 3.3 in (3.9). For m ≥ 1,
2923-given x ∈ ∂ K m , suppressing the dependency on x, let (X0m , . . . , Xmm ) be the broken
2924-(m + 1)-ray terminating at x. As
2925-
2926-                                   X1m − X0m
2927-                 α · ν(X0m ) = −                · ν(X0m ) and
2928-                                  |X1m − X0m |
2929-                      m − Xm
2930-                    X j+1     j                    X jm − X j−1
2931-                                                            m
2932-                                   · ν(X jm ) = − m         m | · ν(X j )
2933-                                                                      m
2934-                   |X j+1 − X j |
2935-                      m       m                   |X j − X j−1
2936-
2937-                                                                                               j
2938:(1 ≤ j ≤ m −1), repeated use of Theorem 3.3 in (3.9) yields upon noting that R j (X jm )
2939-and γ j (X jm ) never vanish on ∂ K jI L ,
2940-
2941-                                                                  #
2942-                                                                  m
2943-                                                                               1
2944-         ηm (x) = (1 + O(k −1 )) 2ik(−1)m eikϕm (x) γm (x)              ,                 .
2945-                                                                              j
2946-                                                                  j=1       R j (X jm )
2947-
2948-                   j
2949-Since R mj (x) = R j (X jm ) for 1 ≤ j ≤ m, the result follows.                                      
2950-                                                                                                     
2951-
2952-123
2953-Multiple scattering iterations for high-frequency scattering problems                    315
2954-
2955-
2956-  As is apparent then, at each reflection, the generalized geometrical optics approx-
2957-imation (GO) for multiple scattering iterations defined on ∂ K m by
2958-                                          
2959-                                              2ik ηmA (x),   if x ∈ ∂ K mI L
2960-                           ηm
2961-                            GO
2962-                               (x) =                                                  (3.64)
2963-                                              0,             otherwise,
2964-
2965-provides an O(1) accurate approximation to ηm on compact subsets of the illuminated
2966-region ∂ K mI L , and the second part of Theorem 3.1 further suggests (as shown in [32] for
2967-a single convex obstacle illuminated by a plane-wave incidence) that ηm      G O furnishes
2968-
2969-an O(k ) approximation to ηm over the entire boundary ∂ K m . We exemplify these
2970-        2/3
2971-
2972-predictions in Sect. 5.1.
2973-
2974-
2975-4 Rate of convergence on periodic orbits
2976-
2977-In this section, we analyze the asymptotic expansions in Theorem 3.4 to derive high-
2978-frequency rate-of-convergence formulas for periodic orbits. Throughout this section,
2979-we shall assume that {σm }m≥0 ∈ I ∞ is a fixed n-periodic multiple-scattering sequence
2980-(i.e. σm+1 = σm for all m ≥ 0, and σr +qn = σr for 0 ≤ r ≤ n − 1 and q ≥ 0).
2981-    As is apparent from Theorem 3.4, the analysis of the currents ηm on an n-periodic
2982-                                           A /η A . Our main result in this direction,
2983-orbit requires the analysis of the ratios ηm+n    m
2984-summarized in the next theorem, identifies a rate-of-convergence Rn,k for the “approx-
2985-imate currents” ηmA defined in (3.62).
2986-Theorem 4.1 There exist uniquely determined constants
2987-
2988-                 n ∈ R+          and         {Lr : r = 0, . . . , n − 1} ⊂ (1, ∞)
2989-
2990-with the property that, for any m > 2n and x ∈ ∂ K m ,
2991-                                             η A (x) 
2992-                      A                    
2993-                     ηm+n (x) − Rn,k ηm (x) ≤  m
2994-                                       A                   F ≤ δ m/2 F
2995-                                                  γm (x) 
2996-
2997-where
2998-
2999-                                    #
3000-                                    n−1
3001-                                          1
3002-           Rn,k = (−1)n eikn            √ ,
3003-                                    r =0

codex
The retrieved sources support the global boundary-source expansion and its stated normalization. I’m checking the final passage to actual obstacles: exact balancing, phase alignment by translation, and uniform positivity as the weight tends to zero.
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: "Near peak scattering and the corrected Kirchhoff approximation" "9.27" ...
web search: 
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

web search: https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/diffscat.pdf
codex
The small-weight step checks out: exact equality at zero and uniform convergence of the weight derivatives justify the bound for arbitrarily small positive weights. The sequential and reference checks are complete, with no errors or gaps found. I’m writing the verification JSON now.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T120601Z_774e2f42aa04/verification.json
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T120601Z_774e2f42aa04/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T120601Z_774e2f42aa04/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..078b0aa6916496b90a2bd85e3cc904e1d026429e
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T120601Z_774e2f42aa04/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof was verified in textual order using text-only mathematical reasoning. No critical errors or gaps were found. The statement is self-contained, and the constructed strictly convex bodies satisfy the required boundary, exterior, curvature and nesting hypotheses.\n\nSections 1–2: The support-function construction, force identities, polynomial antiderivatives, matrix entries, determinant and Bernstein certificate check out. Integration by parts gives (G6)–(G7), whose continuous extension has a strictly positive minimum on the fixed compact parameter set. The small inner-body perturbation preserves the force components and front radius, supplies the required nonzero radius derivative, and preserves both the nesting margin and (G10).\n\nSection 3: After arXiv theorem searches returned no matching statements, the cited sources were retrieved and checked: [ER06, Theorem 2.1 and (2.12)](https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf), [ER09, Theorem 2.1, Corollary 2.1 and (3.43)](https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf), and [DGS07, Section 5](https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf). Their physical-source definitions, outward normals, incident normalization and positive-curvature hypotheses agree with the proof. The parameter-explicit expansion and the published global extension support the derivations of (H1)–(H3), without an interior nonresonance restriction.\n\nSections 4–5: Scaling, oscillatory averaging and stationary phase give the stated uniform pressure limits, their weight derivatives, and the backscatter normalization. The balance-map Jacobian is nonsingular. Continuity and the inverse-map/Brouwer argument yield exact balancing for every sufficiently large real L. Bounded translation aligns complex backscatter while preserving force traces and eventual strict nesting. Fact f6548348a72fbee7 supplies precisely the zero-weight matrix equivalence used, and its statement passes the conditional-premise chain check.\n\nSection 6: Translation preserves the scalar matrix limits and their weight derivatives. Exact cancellation at zero makes the uniform quotient convergence (H7) valid down to zero, yielding (T) with c=m_S/2 and the claimed positive-definite first moments. Rotation covers general incident direction. The restriction to fixed S is respected. No hard-prohibition violations were found; the background construction and exploratory computation are not used as unproved premises.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T120601Z_774e2f42aa04/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T120601Z_774e2f42aa04/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..078b0aa6916496b90a2bd85e3cc904e1d026429e
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T120601Z_774e2f42aa04/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof was verified in textual order using text-only mathematical reasoning. No critical errors or gaps were found. The statement is self-contained, and the constructed strictly convex bodies satisfy the required boundary, exterior, curvature and nesting hypotheses.\n\nSections 1–2: The support-function construction, force identities, polynomial antiderivatives, matrix entries, determinant and Bernstein certificate check out. Integration by parts gives (G6)–(G7), whose continuous extension has a strictly positive minimum on the fixed compact parameter set. The small inner-body perturbation preserves the force components and front radius, supplies the required nonzero radius derivative, and preserves both the nesting margin and (G10).\n\nSection 3: After arXiv theorem searches returned no matching statements, the cited sources were retrieved and checked: [ER06, Theorem 2.1 and (2.12)](https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf), [ER09, Theorem 2.1, Corollary 2.1 and (3.43)](https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf), and [DGS07, Section 5](https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf). Their physical-source definitions, outward normals, incident normalization and positive-curvature hypotheses agree with the proof. The parameter-explicit expansion and the published global extension support the derivations of (H1)–(H3), without an interior nonresonance restriction.\n\nSections 4–5: Scaling, oscillatory averaging and stationary phase give the stated uniform pressure limits, their weight derivatives, and the backscatter normalization. The balance-map Jacobian is nonsingular. Continuity and the inverse-map/Brouwer argument yield exact balancing for every sufficiently large real L. Bounded translation aligns complex backscatter while preserving force traces and eventual strict nesting. Fact f6548348a72fbee7 supplies precisely the zero-weight matrix equivalence used, and its statement passes the conditional-premise chain check.\n\nSection 6: Translation preserves the scalar matrix limits and their weight derivatives. Exact cancellation at zero makes the uniform quotient convergence (H7) valid down to zero, yielding (T) with c=m_S/2 and the claimed positive-definite first moments. Rotation covers general incident direction. The restriction to fixed S is respected. No hard-prohibition violations were found; the background construction and exploratory computation are not used as unproved premises.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T120601Z_774e2f42aa04/verification.json' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof was verified in textual order using text-only mathematical reasoning. No critical errors or gaps were found. The statement is self-contained, and the constructed strictly convex bodies satisfy the required boundary, exterior, curvature and nesting hypotheses.\n\nSections 1–2: The support-function construction, force identities, polynomial antiderivatives, matrix entries, determinant and Bernstein certificate check out. Integration by parts gives (G6)–(G7), whose continuous extension has a strictly positive minimum on the fixed compact parameter set. The small inner-body perturbation preserves the force components and front radius, supplies the required nonzero radius derivative, and preserves both the nesting margin and (G10).\n\nSection 3: After arXiv theorem searches returned no matching statements, the cited sources were retrieved and checked: [ER06, Theorem 2.1 and (2.12)](https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf), [ER09, Theorem 2.1, Corollary 2.1 and (3.43)](https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf), and [DGS07, Section 5](https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf). Their physical-source definitions, outward normals, incident normalization and positive-curvature hypotheses agree with the proof. The parameter-explicit expansion and the published global extension support the derivations of (H1)–(H3), without an interior nonresonance restriction.\n\nSections 4–5: Scaling, oscillatory averaging and stationary phase give the stated uniform pressure limits, their weight derivatives, and the backscatter normalization. The balance-map Jacobian is nonsingular. Continuity and the inverse-map/Brouwer argument yield exact balancing for every sufficiently large real L. Bounded translation aligns complex backscatter while preserving force traces and eventual strict nesting. Fact f6548348a72fbee7 supplies precisely the zero-weight matrix equivalence used, and its statement passes the conditional-premise chain check.\n\nSection 6: Translation preserves the scalar matrix limits and their weight derivatives. Exact cancellation at zero makes the uniform quotient convergence (H7) valid down to zero, yielding (T) with c=m_S/2 and the claimed positive-definite first moments. Rotation covers general incident direction. The restriction to fixed S is respected. No hard-prohibition violations were found; the background construction and exploratory computation are not used as unproved premises.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T120601Z_774e2f42aa04/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T120601Z_774e2f42aa04/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..078b0aa6916496b90a2bd85e3cc904e1d026429e
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T120601Z_774e2f42aa04/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof was verified in textual order using text-only mathematical reasoning. No critical errors or gaps were found. The statement is self-contained, and the constructed strictly convex bodies satisfy the required boundary, exterior, curvature and nesting hypotheses.\n\nSections 1–2: The support-function construction, force identities, polynomial antiderivatives, matrix entries, determinant and Bernstein certificate check out. Integration by parts gives (G6)–(G7), whose continuous extension has a strictly positive minimum on the fixed compact parameter set. The small inner-body perturbation preserves the force components and front radius, supplies the required nonzero radius derivative, and preserves both the nesting margin and (G10).\n\nSection 3: After arXiv theorem searches returned no matching statements, the cited sources were retrieved and checked: [ER06, Theorem 2.1 and (2.12)](https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf), [ER09, Theorem 2.1, Corollary 2.1 and (3.43)](https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf), and [DGS07, Section 5](https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf). Their physical-source definitions, outward normals, incident normalization and positive-curvature hypotheses agree with the proof. The parameter-explicit expansion and the published global extension support the derivations of (H1)–(H3), without an interior nonresonance restriction.\n\nSections 4–5: Scaling, oscillatory averaging and stationary phase give the stated uniform pressure limits, their weight derivatives, and the backscatter normalization. The balance-map Jacobian is nonsingular. Continuity and the inverse-map/Brouwer argument yield exact balancing for every sufficiently large real L. Bounded translation aligns complex backscatter while preserving force traces and eventual strict nesting. Fact f6548348a72fbee7 supplies precisely the zero-weight matrix equivalence used, and its statement passes the conditional-premise chain check.\n\nSection 6: Translation preserves the scalar matrix limits and their weight derivatives. Exact cancellation at zero makes the uniform quotient convergence (H7) valid down to zero, yielding (T) with c=m_S/2 and the claimed positive-definite first moments. Rotation covers general incident direction. The restriction to fixed S is respected. No hard-prohibition violations were found; the background construction and exploratory computation are not used as unproved premises.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof was verified in textual order using text-only mathematical reasoning. No critical errors or gaps were found. The statement is self-contained, and the constructed strictly convex bodies satisfy the required boundary, exterior, curvature and nesting hypotheses.\n\nSections 1–2: The support-function construction, force identities, polynomial antiderivatives, matrix entries, determinant and Bernstein certificate check out. Integration by parts gives (G6)–(G7), whose continuous extension has a strictly positive minimum on the fixed compact parameter set. The small inner-body perturbation preserves the force components and front radius, supplies the required nonzero radius derivative, and preserves both the nesting margin and (G10).\n\nSection 3: After arXiv theorem searches returned no matching statements, the cited sources were retrieved and checked: [ER06, Theorem 2.1 and (2.12)](https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf), [ER09, Theorem 2.1, Corollary 2.1 and (3.43)](https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf), and [DGS07, Section 5](https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf). Their physical-source definitions, outward normals, incident normalization and positive-curvature hypotheses agree with the proof. The parameter-explicit expansion and the published global extension support the derivations of (H1)–(H3), without an interior nonresonance restriction.\n\nSections 4–5: Scaling, oscillatory averaging and stationary phase give the stated uniform pressure limits, their weight derivatives, and the backscatter normalization. The balance-map Jacobian is nonsingular. Continuity and the inverse-map/Brouwer argument yield exact balancing for every sufficiently large real L. Bounded translation aligns complex backscatter while preserving force traces and eventual strict nesting. Fact f6548348a72fbee7 supplies precisely the zero-weight matrix equivalence used, and its statement passes the conditional-premise chain check.\n\nSection 6: Translation preserves the scalar matrix limits and their weight derivatives. Exact cancellation at zero makes the uniform quotient convergence (H7) valid down to zero, yielding (T) with c=m_S/2 and the claimed positive-definite first moments. Rotation covers general incident direction. The restriction to fixed S is respected. No hard-prohibition violations were found; the background construction and exploratory computation are not used as unproved premises.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T120601Z_774e2f42aa04/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T120601Z_774e2f42aa04/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..078b0aa6916496b90a2bd85e3cc904e1d026429e
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T120601Z_774e2f42aa04/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof was verified in textual order using text-only mathematical reasoning. No critical errors or gaps were found. The statement is self-contained, and the constructed strictly convex bodies satisfy the required boundary, exterior, curvature and nesting hypotheses.\n\nSections 1–2: The support-function construction, force identities, polynomial antiderivatives, matrix entries, determinant and Bernstein certificate check out. Integration by parts gives (G6)–(G7), whose continuous extension has a strictly positive minimum on the fixed compact parameter set. The small inner-body perturbation preserves the force components and front radius, supplies the required nonzero radius derivative, and preserves both the nesting margin and (G10).\n\nSection 3: After arXiv theorem searches returned no matching statements, the cited sources were retrieved and checked: [ER06, Theorem 2.1 and (2.12)](https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf), [ER09, Theorem 2.1, Corollary 2.1 and (3.43)](https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf), and [DGS07, Section 5](https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf). Their physical-source definitions, outward normals, incident normalization and positive-curvature hypotheses agree with the proof. The parameter-explicit expansion and the published global extension support the derivations of (H1)–(H3), without an interior nonresonance restriction.\n\nSections 4–5: Scaling, oscillatory averaging and stationary phase give the stated uniform pressure limits, their weight derivatives, and the backscatter normalization. The balance-map Jacobian is nonsingular. Continuity and the inverse-map/Brouwer argument yield exact balancing for every sufficiently large real L. Bounded translation aligns complex backscatter while preserving force traces and eventual strict nesting. Fact f6548348a72fbee7 supplies precisely the zero-weight matrix equivalence used, and its statement passes the conditional-premise chain check.\n\nSection 6: Translation preserves the scalar matrix limits and their weight derivatives. Exact cancellation at zero makes the uniform quotient convergence (H7) valid down to zero, yielding (T) with c=m_S/2 and the claimed positive-definite first moments. Rotation covers general incident direction. The restriction to fixed S is respected. No hard-prohibition violations were found; the background construction and exploratory computation are not used as unproved premises.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
159,437
{
  "verification_report": {
    "summary": "The proof was verified in textual order using text-only mathematical reasoning. No critical errors or gaps were found. The statement is self-contained, and the constructed strictly convex bodies satisfy the required boundary, exterior, curvature and nesting hypotheses.\n\nSections 1–2: The support-function construction, force identities, polynomial antiderivatives, matrix entries, determinant and Bernstein certificate check out. Integration by parts gives (G6)–(G7), whose continuous extension has a strictly positive minimum on the fixed compact parameter set. The small inner-body perturbation preserves the force components and front radius, supplies the required nonzero radius derivative, and preserves both the nesting margin and (G10).\n\nSection 3: After arXiv theorem searches returned no matching statements, the cited sources were retrieved and checked: [ER06, Theorem 2.1 and (2.12)](https://webdoc.sub.gwdg.de/ebook/serien/e/MPI_Math_Nat/preprint2006_137.pdf), [ER09, Theorem 2.1, Corollary 2.1 and (3.43)](https://link.springer.com/content/pdf/10.1007/s00211-009-0249-z.pdf), and [DGS07, Section 5](https://link.springer.com/content/pdf/10.1007/s00211-007-0071-4.pdf). Their physical-source definitions, outward normals, incident normalization and positive-curvature hypotheses agree with the proof. The parameter-explicit expansion and the published global extension support the derivations of (H1)–(H3), without an interior nonresonance restriction.\n\nSections 4–5: Scaling, oscillatory averaging and stationary phase give the stated uniform pressure limits, their weight derivatives, and the backscatter normalization. The balance-map Jacobian is nonsingular. Continuity and the inverse-map/Brouwer argument yield exact balancing for every sufficiently large real L. Bounded translation aligns complex backscatter while preserving force traces and eventual strict nesting. Fact f6548348a72fbee7 supplies precisely the zero-weight matrix equivalence used, and its statement passes the conditional-premise chain check.\n\nSection 6: Translation preserves the scalar matrix limits and their weight derivatives. Exact cancellation at zero makes the uniform quotient convergence (H7) valid down to zero, yielding (T) with c=m_S/2 and the claimed positive-definite first moments. Rotation covers general incident direction. The restriction to fixed S is respected. No hard-prohibition violations were found; the background construction and exploratory computation are not used as unproved premises.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
