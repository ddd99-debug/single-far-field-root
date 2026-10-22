# Verified actual fixed-frequency counterexample family to C_W

Status: ACCEPTED as native fact `20f9e688b3a33c06` on 2026-10-21.
The only native predecessor is `f6548348a72fbee7`.
This tests the auxiliary pressure implication only; the original uniqueness goal remains open.

## Statement

Fix a real number k>0 and a unit vector d in R^2. Call an obstacle j admissible if it is a nonempty bounded connected open subset of R^2, its complete boundary is a connected C-infinity one-sided embedded curve, and its complete exterior G_j=R^2\closure(j) is connected. For each admissible j let U_j(x)=exp(ik d.x)+s_j(x) be the independently solved sound-soft total field, where (Delta+k^2)U_j=0 in G_j, U_j=0 on boundary(j), and s_j satisfies the two-dimensional outgoing Sommerfeld radiation condition. Thus every obstacle uses the same fixed k,d and the same incident coefficient one. Let nu_j be the unit normal pointing out of j, put q_j=partial_nu_j U_j and Q_j=(Re q_j,Im q_j)^T, and define, for tau>=0 and v in S^1,
 
P_j(tau,v)=integral_boundary(j) exp(2tau v.x)(v.nu_j)Q_jQ_j^T ds.

A real symmetric matrix B is positive definite if b^T B b>0 for every nonzero b in R^2, and negative definite if b^T B b<0 for every such b. Define C_W to be the following assertion for these fixed k,d: for every pair of admissible obstacles D,Omega with closure(D) contained in Omega, if P_Omega(0,v)=P_D(0,v) for every v in S^1, then P_Omega(tau,v)-P_D(tau,v) is positive definite for every real tau>0 and every v in S^1.

Let a be the rotation of d through +pi/2 and let b=(1,0)^T. Then there exists a real L_0>0 such that for every real L>=L_0 there are admissible C-infinity strictly convex obstacles D_L and Omega_L with everywhere positive curvature and closure(D_L) contained in Omega_L for which

P_Omega_L(0,v)=P_D_L(0,v) for every v in S^1,

while

P_Omega_L(1/(10L),a)-P_D_L(1/(10L),a)

is negative definite. In particular its quadratic form at the fixed real phase vector b is strictly negative at the finite weight tau=1/(10L). Consequently the assertion C_W just defined is false. The proof constructs this family using two fixed reference bodies, rotations, scaling and a bounded translation parallel to d. No equality of the full far fields is assumed.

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
and matrix-sign margin are internal steps of the accepted counterexample
theorem. The analytic input
has been reduced to the parameter-explicit full-source expansion (1.1)-(1.2),
with its planar meaning and published global proof stated in Section 1. All
exact observables are evaluated at the original fixed k,d and coefficient-one
wave. Large K occurs only after rescaling the constructed obstacles. No
numerical computation, source projection, or additional measurement is used.

The initial submission was rejected solely under P6 because C_W had not been
defined in its statement. The statement now contains that full definition.
The repaired submission was accepted in run 20261021T113144Z_94a4d8806bf7,
fact_id `20f9e688b3a33c06`. No numerical threshold for the sufficiently large
geometric scale L is asserted.
