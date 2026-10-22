started_at_utc: 2026-10-21T11:23:43.318358+00:00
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
session id: 01a15e33-ef60-7ed1-8b50-0d1545097539
--------
user
Run_id: 20261021T112343Z_6a4e42a3117d. Statement: Fix any real k>0 and any unit vector d in R^2, and let a be the rotation of d
through +pi/2. For every sufficiently large real L there are bounded open
C-infinity strictly convex obstacles D_L and Omega_L, with positive curvature
and closure(D_L) contained in Omega_L, with the following properties. For the
independently solved coefficient-one sound-soft total fields
U_j(x)=exp(ik d.x)+s_j(x), put q_j=partial_nu_j U_j, where nu_j points out of the
obstacle, Q_j=(Re q_j,Im q_j)^T, and

P_j(tau,v)=integral_boundary(j) exp(2tau v.x)(v.nu_j) Q_j Q_j^T ds

for real tau>=0 and unit v. Then

P_Omega_L(0,v)=P_D_L(0,v) for every unit v,

whereas the real symmetric matrix

P_Omega_L(1/(10L),a)-P_D_L(1/(10L),a)

is negative definite. In particular b=(1,0)^T has a strictly negative quadratic
form at the explicit finite weight tau=1/(10L). Thus C_W is false, even for
strictly convex smooth obstacles. No equality of full
far fields is asserted or sought.

The obstacles use two fixed reference shapes, a common large scale, one relative
scale, two rotations, and a bounded translation parallel to d. The construction
and the equations selecting its parameters are specified below.
. Proof:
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


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T112343Z_6a4e42a3117d/verification.json.
codex
I’ll use the three required verification skills to check the proof in order, inspect the cited fact and external theorems, and write the verdict to the specified JSON file.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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

 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier

exec
/bin/bash -lc 'rg --files -g AGENTS.md -g GUIDANCE.md -g f6548348a72fbee7.md -g glossary.json /home/ddd/src/Pharos/runtime/projects/sff2d-connected' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/expert_guidance/GUIDANCE.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/materials/history-preservation-20261021/archive/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/fact_graph/facts/f6548348a72fbee7.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/P/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/R/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/C/AGENTS.md
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/materials/rethlas-history-20261021/snapshots/2D_ROOT_R017/research/CB2D_UNIQUENESS/rounds/R017/native/generation/AGENTS.md

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/fact_graph/facts/f6548348a72fbee7.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的2维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

2026-10-21 main-session 明确指令已登记：读取 AGENTS.md 并开始执行；当前持续研究授权生效。

## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）

用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。

- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。使用现有资源自然接续，不打断在途验证，不增加角色，不新建Goal，不重开物理反例构造。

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
10. 项目先使用两名研究角色；工人或原生pharos sub如何分配由main依据承重问题决定。初始同时最多四个模型角色（main、研究工人/助手、正在运行的verifier合计），每项目最多一个在途验证。七名/八名登记worker不要求全部启动；禁止整批恢复旧任务、过期deadline或旧roundcap。上述并行限制是本次谨慎运行配置，不冒充用户逐字指令。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动后先写LAUNCH_ACK_20261021.md，列明实际本项目Goal、当前读取范围、两条首批具体调查、进程/服务、历史适用范围审计计划。此文档只作运行回执，不是数学结果；随后持续研究，不因完成该回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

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
/bin/bash -lc "rg -n 'C_W|C_\\{W\\}|weighted|pressure' /home/ddd/src/Pharos/runtime/projects/sff2d-connected/fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 exited 2 in 0ms:
rg: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/fact_graph/glossary.json: IO error for operation on /home/ddd/src/Pharos/runtime/projects/sff2d-connected/fact_graph/glossary.json: No such file or directory (os error 2)

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/contracts/verifier.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: Ecevit and Reitich, Analysis of multiple scattering iterations for high-frequency scattering problems. I: The two-dimensional case, MPI preprint 137/2006 Theorem 2.1 equation (2.12), published Numerische Mathematik 114 (2009) Theorem 2.1 and Corollary 2.1: For a fixed smooth strictly convex obstacle B with positive curvature, the plane-wave sound-soft total-field normal derivative q_B(K,alpha,x)=exp(iK alpha.x) K V_B(K,alpha,x), uniformly for K>=1, alpha in S^1 and x on boundary B, admits K V_B=sum_{p=0}^P sum_{q=0}^Q K^(2/3-2p/3-q)b_pq(alpha,x) Psi^(p)(K^(1/3)Z(alpha,x))+R_PQ, with |partial_s^m R_PQ|<=C_PQm(1+K)^(-min(2P/3,Q+1/3)+m/3). The coefficients and Z are smooth in alpha and x; Z is positive on illumination, negative in shadow and vanishes simply at tangency; Psi(t)~sum c_j t^(1-3j) at positive infinity and rapidly decreases with all derivatives at negative infinity. ...
codex
The cited fact gives the zero-weight matrix equivalence used in Section 5, and its statement has no unproved conditional premise. The main point still to verify is the direction-uniform high-frequency expansion; the arXiv theorem search found no match, so I’m checking the cited papers directly.

web search: 
web search: Ecevit Reitich 137 2006 Theorem 2.1 pdf ...
web search: 
web search: "A hybrid numerical-asymptotic boundary integral method" filetype:pdf ...
web search: 
web search: https://people.bath.ac.uk/masigg/publications/preprints/DoGrSm06.html
web search: 
exec
/bin/bash -lc "curl -fsSL https://www.mis.mpg.de/publications/preprint-repository/article/2006/issue-137 | rg -n 'pdf|Download full' " in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 1206ms:
2735:                                href="https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf"
2740:                                    Download full preprint

web search: 'Theorem 5.1'
web search: 
web search: https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf
exec
/bin/bash -lc "curl -fsSL https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf | pdftotext -layout - - | sed -n '1,360p'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 2912ms:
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
                               ∂K ∂ν(x)

The method of [6] relies on the iterative solution of a discretized version of (2.14), which reduces the problem
to 1) the determination of an appropriate finite-dimensional representation of the unknown η slow and 2)
the design of an effective quadrature formula for the integral in the left-hand side. The expansion (2.12)
provides the theoretical grounds to resolve the first problem: the discretization is chosen to be equispaced,
and frequency-independent, in the illuminated region and it is refined in a neighborhood of the shadow
boundaries to capture the corresponding boundary layers. In accordance with (2.12), this neighborhood
covers a region of size proportional to k −1/3 , where the constant of proportionality is chosen so as to allow
for the neglect, to within a desired accuracy, of the (exponentially small) contributions arising from the
remaining, deep shadow region (cf. τ → −∞ in (2.13)). Moreover, equation (2.13) guarantees that a
fixed , frequency-independent number of points can be placed in these transition regions to obtain uniformly
accurate solutions.
6                                             F. ECEVIT AND F. REITICH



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
              −2   −1   0   1   2         0      1    2    3     4    5     6       0   1   2   3   4   5   6




                                       1000                                      1000

codex
The MPI preprint does state the expansion with the incident direction retained, and the published discussion supports its use for the physical total-field normal derivative at real frequencies. I’m now checking the geometric bounds and exact balancing argument. I also found that `C_W` is undefined in the statement; the specified glossary is absent, and the cited predecessor does not define that label.

exec
/bin/bash -lc "sed -n '1,180p' /home/ddd/src/Pharos/runtime/projects/sff2d-connected/expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的2维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

2026-10-21 main-session 明确指令已登记：读取 AGENTS.md 并开始执行；当前持续研究授权生效。

## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）

用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。

- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。使用现有资源自然接续，不打断在途验证，不增加角色，不新建Goal，不重开物理反例构造。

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
10. 项目先使用两名研究角色；工人或原生pharos sub如何分配由main依据承重问题决定。初始同时最多四个模型角色（main、研究工人/助手、正在运行的verifier合计），每项目最多一个在途验证。七名/八名登记worker不要求全部启动；禁止整批恢复旧任务、过期deadline或旧roundcap。上述并行限制是本次谨慎运行配置，不冒充用户逐字指令。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动后先写LAUNCH_ACK_20261021.md，列明实际本项目Goal、当前读取范围、两条首批具体调查、进程/服务、历史适用范围审计计划。此文档只作运行回执，不是数学结果；随后持续研究，不因完成该回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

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

web search: 
exec
/bin/bash -lc "rg -n 'C_W|C_\\{W\\}|\\bCw\\b|conditional|Assume|Suppose' /home/ddd/src/Pharos/runtime/projects/sff2d-connected/fact_graph/facts/f6548348a72fbee7.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
11:Fix a real number k>0 and a unit vector d in R^2. Let D and Omega be nonempty bounded connected open subsets of R^2 with C-infinity one-sided embedded boundaries, connected complete boundaries and connected complete exteriors. Assume closure(D) is contained in Omega. Set Gamma=boundary(D), Sigma=boundary(Omega), and A=Omega\closure(D). For j in {D,Omega}, let U_j(x)=exp(ik d.x)+s_j(x) be its actual sound-soft total field: (Delta+k^2)U_j=0 in G_j=R^2\closure(j), U_j=0 on boundary(j), and s_j satisfies the two-dimensional outgoing Sommerfeld condition. The two problems use the same coefficient-one incident plane wave. Let nu_j point from j into G_j, let q_j=partial_nu_j U_j, and let Q_j=(Re q_j,Im q_j)^T. Let
254:Suppose T=0 on all of Sigma. The outgoing difference z=U_D-U_Omega in G_Omega has zero Dirichlet data. It is zero there: Green's identity on the exterior truncation gives zero imaginary flux at its outer circle; the outgoing expansion makes its limiting imaginary flux k times the squared L2 norm of its far field. Its far field therefore vanishes. Expanding z outside an enclosing circle in the complete outgoing Fourier-Hankel series, each far-field Fourier coefficient is a nonzero scalar times its corresponding outgoing expansion coefficient, so all coefficients vanish. Continuation of the homogeneous Helmholtz solution in the connected exterior gives z=0. In particular N=Q. Also S=0, and hence E_a=0.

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

codex
I’ve completed the sequential check and found no error in the explicit matrix counterexample. The remaining issue is the undefined `C_W` claim. P6 requires recording that as a gap, so I’m writing a `wrong` verdict with a repair hint to define the claim or remove that sentence.

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T112343Z_6a4e42a3117d/verification.json
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T112343Z_6a4e42a3117d/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T112343Z_6a4e42a3117d/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..9e79dbea5c518fdba3015a15d434ec6b77803bc1
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T112343Z_6a4e42a3117d/verification.json
@@ -0,0 +1,14 @@
+{
+  "verification_report": {
+    "summary": "Sections 1–5 were checked sequentially using text-only reasoning. After the required arXiv searches returned no matching statements, the cited sources were retrieved directly: [ER06, Theorem 2.1](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf) contains the parameter-explicit expansion and remainder used, while [DGS07, Section 5](https://api.newton.ac.uk/website/v0/events/preprints/NI07004) supplies the planar global extension and illuminated leading coefficient. The published ER discussion also supports the physical-source interpretation without a nonresonance restriction. The derivations of H1–H3, phase averaging, backscatter normalization rho_f/2, geometric bounds, determinant 64 delta, Brouwer balancing, phase alignment, nesting, and negative-definite finite-weight limit are consistent. Predecessor f6548348a72fbee7 supplies the required zero-weight equivalence and has no P3 chain defect. No mathematical error was identified in the explicitly stated counterexample construction. Nevertheless, the submission fails the mandatory P6 self-contained-statement check because its additional conclusion refers to an undefined assertion C_W; the strict verdict rule therefore requires rejection as submitted.",
+    "critical_errors": [],
+    "gaps": [
+      {
+        "location": "Statement: 'Thus C_W is false'; Section 5: 'the antecedent of C_W holds exactly'",
+        "issue": "Hard Prohibition P6: statement is not self-contained; C_W is neither defined in the candidate statement nor established as standing notation by the permitted sources. The specified ../fact_graph/glossary.json is absent, and the statement of the sole cited predecessor f6548348a72fbee7 does not define C_W. Thus its hypotheses and quantifiers cannot be determined, and the additional claim that this construction refutes C_W cannot be verified as written. This defect concerns the undefined named assertion, not the explicit zero-weight equality and negative-definite finite-weight conclusion."
+      }
+    ]
+  },
+  "verdict": "wrong",
+  "repair_hints": "Define C_W explicitly in the candidate statement, including its obstacle and field hypotheses, quantifiers, and claimed finite-weight positivity, and explain why the constructed pair satisfies that antecedent. Alternatively, remove the undefined C_W conclusion and the corresponding reference in Section 5, retaining the fully specified matrix counterexample. No other repair is indicated by this verification."
+}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T112343Z_6a4e42a3117d/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T112343Z_6a4e42a3117d/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..9e79dbea5c518fdba3015a15d434ec6b77803bc1
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T112343Z_6a4e42a3117d/verification.json
@@ -0,0 +1,14 @@
+{
+  "verification_report": {
+    "summary": "Sections 1–5 were checked sequentially using text-only reasoning. After the required arXiv searches returned no matching statements, the cited sources were retrieved directly: [ER06, Theorem 2.1](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf) contains the parameter-explicit expansion and remainder used, while [DGS07, Section 5](https://api.newton.ac.uk/website/v0/events/preprints/NI07004) supplies the planar global extension and illuminated leading coefficient. The published ER discussion also supports the physical-source interpretation without a nonresonance restriction. The derivations of H1–H3, phase averaging, backscatter normalization rho_f/2, geometric bounds, determinant 64 delta, Brouwer balancing, phase alignment, nesting, and negative-definite finite-weight limit are consistent. Predecessor f6548348a72fbee7 supplies the required zero-weight equivalence and has no P3 chain defect. No mathematical error was identified in the explicitly stated counterexample construction. Nevertheless, the submission fails the mandatory P6 self-contained-statement check because its additional conclusion refers to an undefined assertion C_W; the strict verdict rule therefore requires rejection as submitted.",
+    "critical_errors": [],
+    "gaps": [
+      {
+        "location": "Statement: 'Thus C_W is false'; Section 5: 'the antecedent of C_W holds exactly'",
+        "issue": "Hard Prohibition P6: statement is not self-contained; C_W is neither defined in the candidate statement nor established as standing notation by the permitted sources. The specified ../fact_graph/glossary.json is absent, and the statement of the sole cited predecessor f6548348a72fbee7 does not define C_W. Thus its hypotheses and quantifiers cannot be determined, and the additional claim that this construction refutes C_W cannot be verified as written. This defect concerns the undefined named assertion, not the explicit zero-weight equality and negative-definite finite-weight conclusion."
+      }
+    ]
+  },
+  "verdict": "wrong",
+  "repair_hints": "Define C_W explicitly in the candidate statement, including its obstacle and field hypotheses, quantifiers, and claimed finite-weight positivity, and explain why the constructed pair satisfies that antecedent. Alternatively, remove the undefined C_W conclusion and the corresponding reference in Section 5, retaining the fully specified matrix counterexample. No other repair is indicated by this verification."
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T112343Z_6a4e42a3117d/verification.json' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Sections 1–5 were checked sequentially using text-only reasoning. After the required arXiv searches returned no matching statements, the cited sources were retrieved directly: [ER06, Theorem 2.1](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf) contains the parameter-explicit expansion and remainder used, while [DGS07, Section 5](https://api.newton.ac.uk/website/v0/events/preprints/NI07004) supplies the planar global extension and illuminated leading coefficient. The published ER discussion also supports the physical-source interpretation without a nonresonance restriction. The derivations of H1–H3, phase averaging, backscatter normalization rho_f/2, geometric bounds, determinant 64 delta, Brouwer balancing, phase alignment, nesting, and negative-definite finite-weight limit are consistent. Predecessor f6548348a72fbee7 supplies the required zero-weight equivalence and has no P3 chain defect. No mathematical error was identified in the explicitly stated counterexample construction. Nevertheless, the submission fails the mandatory P6 self-contained-statement check because its additional conclusion refers to an undefined assertion C_W; the strict verdict rule therefore requires rejection as submitted.",
    "critical_errors": [],
    "gaps": [
      {
        "location": "Statement: 'Thus C_W is false'; Section 5: 'the antecedent of C_W holds exactly'",
        "issue": "Hard Prohibition P6: statement is not self-contained; C_W is neither defined in the candidate statement nor established as standing notation by the permitted sources. The specified ../fact_graph/glossary.json is absent, and the statement of the sole cited predecessor f6548348a72fbee7 does not define C_W. Thus its hypotheses and quantifiers cannot be determined, and the additional claim that this construction refutes C_W cannot be verified as written. This defect concerns the undefined named assertion, not the explicit zero-weight equality and negative-definite finite-weight conclusion."
      }
    ]
  },
  "verdict": "wrong",
  "repair_hints": "Define C_W explicitly in the candidate statement, including its obstacle and field hypotheses, quantifiers, and claimed finite-weight positivity, and explain why the constructed pair satisfies that antecedent. Alternatively, remove the undefined C_W conclusion and the corresponding reference in Section 5, retaining the fully specified matrix counterexample. No other repair is indicated by this verification."
}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T112343Z_6a4e42a3117d/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T112343Z_6a4e42a3117d/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..9e79dbea5c518fdba3015a15d434ec6b77803bc1
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T112343Z_6a4e42a3117d/verification.json
@@ -0,0 +1,14 @@
+{
+  "verification_report": {
+    "summary": "Sections 1–5 were checked sequentially using text-only reasoning. After the required arXiv searches returned no matching statements, the cited sources were retrieved directly: [ER06, Theorem 2.1](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf) contains the parameter-explicit expansion and remainder used, while [DGS07, Section 5](https://api.newton.ac.uk/website/v0/events/preprints/NI07004) supplies the planar global extension and illuminated leading coefficient. The published ER discussion also supports the physical-source interpretation without a nonresonance restriction. The derivations of H1–H3, phase averaging, backscatter normalization rho_f/2, geometric bounds, determinant 64 delta, Brouwer balancing, phase alignment, nesting, and negative-definite finite-weight limit are consistent. Predecessor f6548348a72fbee7 supplies the required zero-weight equivalence and has no P3 chain defect. No mathematical error was identified in the explicitly stated counterexample construction. Nevertheless, the submission fails the mandatory P6 self-contained-statement check because its additional conclusion refers to an undefined assertion C_W; the strict verdict rule therefore requires rejection as submitted.",
+    "critical_errors": [],
+    "gaps": [
+      {
+        "location": "Statement: 'Thus C_W is false'; Section 5: 'the antecedent of C_W holds exactly'",
+        "issue": "Hard Prohibition P6: statement is not self-contained; C_W is neither defined in the candidate statement nor established as standing notation by the permitted sources. The specified ../fact_graph/glossary.json is absent, and the statement of the sole cited predecessor f6548348a72fbee7 does not define C_W. Thus its hypotheses and quantifiers cannot be determined, and the additional claim that this construction refutes C_W cannot be verified as written. This defect concerns the undefined named assertion, not the explicit zero-weight equality and negative-definite finite-weight conclusion."
+      }
+    ]
+  },
+  "verdict": "wrong",
+  "repair_hints": "Define C_W explicitly in the candidate statement, including its obstacle and field hypotheses, quantifiers, and claimed finite-weight positivity, and explain why the constructed pair satisfies that antecedent. Alternatively, remove the undefined C_W conclusion and the corresponding reference in Section 5, retaining the fully specified matrix counterexample. No other repair is indicated by this verification."
+}

codex
{
  "verification_report": {
    "summary": "Sections 1–5 were checked sequentially using text-only reasoning. After the required arXiv searches returned no matching statements, the cited sources were retrieved directly: [ER06, Theorem 2.1](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf) contains the parameter-explicit expansion and remainder used, while [DGS07, Section 5](https://api.newton.ac.uk/website/v0/events/preprints/NI07004) supplies the planar global extension and illuminated leading coefficient. The published ER discussion also supports the physical-source interpretation without a nonresonance restriction. The derivations of H1–H3, phase averaging, backscatter normalization rho_f/2, geometric bounds, determinant 64 delta, Brouwer balancing, phase alignment, nesting, and negative-definite finite-weight limit are consistent. Predecessor f6548348a72fbee7 supplies the required zero-weight equivalence and has no P3 chain defect. No mathematical error was identified in the explicitly stated counterexample construction. Nevertheless, the submission fails the mandatory P6 self-contained-statement check because its additional conclusion refers to an undefined assertion C_W; the strict verdict rule therefore requires rejection as submitted.",
    "critical_errors": [],
    "gaps": [
      {
        "location": "Statement: 'Thus C_W is false'; Section 5: 'the antecedent of C_W holds exactly'",
        "issue": "Hard Prohibition P6: statement is not self-contained; C_W is neither defined in the candidate statement nor established as standing notation by the permitted sources. The specified ../fact_graph/glossary.json is absent, and the statement of the sole cited predecessor f6548348a72fbee7 does not define C_W. Thus its hypotheses and quantifiers cannot be determined, and the additional claim that this construction refutes C_W cannot be verified as written. This defect concerns the undefined named assertion, not the explicit zero-weight equality and negative-definite finite-weight conclusion."
      }
    ]
  },
  "verdict": "wrong",
  "repair_hints": "Define C_W explicitly in the candidate statement, including its obstacle and field hypotheses, quantifiers, and claimed finite-weight positivity, and explain why the constructed pair satisfies that antecedent. Alternatively, remove the undefined C_W conclusion and the corresponding reference in Section 5, retaining the fully specified matrix counterexample. No other repair is indicated by this verification."
}
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T112343Z_6a4e42a3117d/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T112343Z_6a4e42a3117d/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..9e79dbea5c518fdba3015a15d434ec6b77803bc1
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T112343Z_6a4e42a3117d/verification.json
@@ -0,0 +1,14 @@
+{
+  "verification_report": {
+    "summary": "Sections 1–5 were checked sequentially using text-only reasoning. After the required arXiv searches returned no matching statements, the cited sources were retrieved directly: [ER06, Theorem 2.1](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf) contains the parameter-explicit expansion and remainder used, while [DGS07, Section 5](https://api.newton.ac.uk/website/v0/events/preprints/NI07004) supplies the planar global extension and illuminated leading coefficient. The published ER discussion also supports the physical-source interpretation without a nonresonance restriction. The derivations of H1–H3, phase averaging, backscatter normalization rho_f/2, geometric bounds, determinant 64 delta, Brouwer balancing, phase alignment, nesting, and negative-definite finite-weight limit are consistent. Predecessor f6548348a72fbee7 supplies the required zero-weight equivalence and has no P3 chain defect. No mathematical error was identified in the explicitly stated counterexample construction. Nevertheless, the submission fails the mandatory P6 self-contained-statement check because its additional conclusion refers to an undefined assertion C_W; the strict verdict rule therefore requires rejection as submitted.",
+    "critical_errors": [],
+    "gaps": [
+      {
+        "location": "Statement: 'Thus C_W is false'; Section 5: 'the antecedent of C_W holds exactly'",
+        "issue": "Hard Prohibition P6: statement is not self-contained; C_W is neither defined in the candidate statement nor established as standing notation by the permitted sources. The specified ../fact_graph/glossary.json is absent, and the statement of the sole cited predecessor f6548348a72fbee7 does not define C_W. Thus its hypotheses and quantifiers cannot be determined, and the additional claim that this construction refutes C_W cannot be verified as written. This defect concerns the undefined named assertion, not the explicit zero-weight equality and negative-definite finite-weight conclusion."
+      }
+    ]
+  },
+  "verdict": "wrong",
+  "repair_hints": "Define C_W explicitly in the candidate statement, including its obstacle and field hypotheses, quantifiers, and claimed finite-weight positivity, and explain why the constructed pair satisfies that antecedent. Alternatively, remove the undefined C_W conclusion and the corresponding reference in Section 5, retaining the fully specified matrix counterexample. No other repair is indicated by this verification."
+}

tokens used
127,226
{
  "verification_report": {
    "summary": "Sections 1–5 were checked sequentially using text-only reasoning. After the required arXiv searches returned no matching statements, the cited sources were retrieved directly: [ER06, Theorem 2.1](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf) contains the parameter-explicit expansion and remainder used, while [DGS07, Section 5](https://api.newton.ac.uk/website/v0/events/preprints/NI07004) supplies the planar global extension and illuminated leading coefficient. The published ER discussion also supports the physical-source interpretation without a nonresonance restriction. The derivations of H1–H3, phase averaging, backscatter normalization rho_f/2, geometric bounds, determinant 64 delta, Brouwer balancing, phase alignment, nesting, and negative-definite finite-weight limit are consistent. Predecessor f6548348a72fbee7 supplies the required zero-weight equivalence and has no P3 chain defect. No mathematical error was identified in the explicitly stated counterexample construction. Nevertheless, the submission fails the mandatory P6 self-contained-statement check because its additional conclusion refers to an undefined assertion C_W; the strict verdict rule therefore requires rejection as submitted.",
    "critical_errors": [],
    "gaps": [
      {
        "location": "Statement: 'Thus C_W is false'; Section 5: 'the antecedent of C_W holds exactly'",
        "issue": "Hard Prohibition P6: statement is not self-contained; C_W is neither defined in the candidate statement nor established as standing notation by the permitted sources. The specified ../fact_graph/glossary.json is absent, and the statement of the sole cited predecessor f6548348a72fbee7 does not define C_W. Thus its hypotheses and quantifiers cannot be determined, and the additional claim that this construction refutes C_W cannot be verified as written. This defect concerns the undefined named assertion, not the explicit zero-weight equality and negative-definite finite-weight conclusion."
      }
    ]
  },
  "verdict": "wrong",
  "repair_hints": "Define C_W explicitly in the candidate statement, including its obstacle and field hypotheses, quantifiers, and claimed finite-weight positivity, and explain why the constructed pair satisfies that antecedent. Alternatively, remove the undefined C_W conclusion and the corresponding reference in Section 5, retaining the fully specified matrix counterexample. No other repair is indicated by this verification."
}
