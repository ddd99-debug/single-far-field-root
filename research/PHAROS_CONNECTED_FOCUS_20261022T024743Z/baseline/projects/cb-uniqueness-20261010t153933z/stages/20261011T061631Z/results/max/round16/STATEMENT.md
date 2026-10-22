# Actual interior nodal-flux classification

Fix k>0 and d in S^2 before choosing two nonempty bounded open sets
D_-,D_+ in R^3 with closure(D_-) compactly contained in D_+.
Their complete boundaries Gamma_± are smooth, embedded and one-sided;
each material, each complete boundary, and each own exterior
G_±=R^3 minus closure(D_±) is connected, with the materials path connected.
These are the original CB obstacles. Use only the incident plane
p(X)=exp(ik d.X), with coefficient one. Let U_±=p+s_± solve
(Delta+k^2)U_±=0 in G_±, vanish on the respective complete wall, and
have outgoing scattered fields. Assume equality of the full complex
far fields in the convention
s_±(R theta)=exp(ikR)F(theta)/(4pi R)+O(R^-2).
Let Omega=D_+ minus closure(D_-), U=U_-[p], L=Delta+k^2, and
q=partial_nu- U on the complete inner wall Gamma_-.
The normals nu_± point out of the respective materials.
Accepted facts ccec61f8b1a236b2 and 9777c4cd61c4e2fd give the actual
outgoing Green kernel G_out, L_X G_out(X,y)=-delta_y, and
P(X,y)=partial_nu_y G_out(X,y) for y in Gamma_-.
For every real h in L^2(Gamma_-) put, strictly away from that wall,

 v_h(X)=-integral_Gamma- h(y)q(y)P(X,y)dS_y.                 (1.1)

This is the accepted extension of the actual shape response; for smooth
h its complete inner trace is -hq. On each fixed compact interior set
and a neighborhood of it, Lv_h=0 and

 ||v_h||_C^j <= C_j ||h||_L2,  j=0,1,2,... .              (1.2)

Indeed the separated complete kernel and all its indicated derivatives
are smooth on that compact set times Gamma_-; differentiation of (1.1)
and Cauchy--Schwarz give (1.2). Neither these bounds nor the arguments
below are asserted uniformly when the compact set approaches Gamma_-.
The actual field U is real analytic on Omega (in fact on G_-), solves
LU=0, and is not identically zero on any nonempty open subset. The latter
follows from analytic continuation in connected G_- and
U(X)=exp(ik d.X)+O(|X|^-1) at infinity.

Let Z={X in Omega:U(X)=0}. Off Z write

 S=|U|^2, omega=U/|U|, J=Im(bar U grad U),
 W_h=Im(bar U grad v_h-v_h grad bar U),
 A_h=Re(v_h/U), B_h=Im(v_h/U), e=|J|^2/S.

Take an arbitrary real smooth 2pi-periodic function f. Expressions
f(theta), f'(theta), f''(theta) mean the well-defined functions of omega
obtained from any local argument theta. Define off Z

 V_(h,f)=f(theta)W_h+f'(theta)B_h J,
 ell_(h,f)=f''(theta)B_h e
              +f'(theta)(2A_h e+2J.grad B_h).             (1.3)

Values on Z may be set to zero. That convention does not affect volume
integrals or distributions, because Z has Lebesgue measure zero as
proved below.

Define R intrinsically as the set of points X of Z having a neighborhood
in which Z is an embedded real analytic hypersurface and grad U(X)!=0.
It is a relatively open subset of Z. No existence, connectedness, or
global orientability of R is asserted. On any of its oriented local
patches choose a unit normal n, let a=partial_n U, choose a local
argument theta_a of the nonzero complex function a, and put

 c_h=-Im(v_h bar a)
     =integral_Gamma- h(y)Im[q(y)P(X,y)bar a(X)]dS_y.       (1.4)

All surface integrals below use Euclidean area H^2.

The proposed actual-interior conclusion is the following.

**Interior distribution and cutoff limit.** The set E=Z minus R is
relatively closed in Omega, H^2(E)=0 locally, and H^2(Z cap K)<infinity
for every compact K contained in Omega. Moreover

 V_(h,f) belongs to L^infinity_loc(Omega),
 ell_(h,f) belongs to L^1_loc(Omega),
 div V_(h,f)=ell_(h,f) dX + mu_(h,f)                     (1.5)

as distributions on Omega, where the locally finite signed measure is

 dmu_(h,f)|R=[f(theta_a)-f(theta_a+pi)]c_h dH^2,
 mu_(h,f)(E)=0.                                          (1.6)

The displayed density is independent of the local orientation. The
measure is carried by R; its topological support can include points of
E that are limit points of R. In particular (1.6) asserts no mass on
any rank-deficient exceptional stratum, not that its closed support
must avoid every such point.

For each fixed compact K strictly inside Omega, there is an integrable
function G_K depending only on U, K and the chosen larger interior
neighborhood, such that, off Z in K,

 |V_(h,f)|<=C_(K,f)||h||,
 |ell_(h,f)|<=C_(K,f)||h|| G_K,
 ||mu_(h,f)||_(TV,K)<=C_(K,f)||h||.                       (1.7)

Here and throughout, ||h|| denotes its real L^2(Gamma_-) norm. No
phase-compatibility equation Ah=0 is used in (1.5)--(1.7).

Let chi be smooth on [0,infinity), zero on [0,1], one on [4,infinity),
with 0<=chi<=1; monotonicity is unnecessary. Set
chi_epsilon=chi(S/epsilon^2). Then the signed measures

 nu_(epsilon,h,f)=V_(h,f).grad chi_epsilon dX             (1.8)

have uniformly bounded total variation on every compact interior set
for ||h||<=1, and converge locally weakly as measures to mu_(h,f).
For each fixed smooth compactly supported psi, the convergence

 integral psi V_(h,f).grad chi_epsilon
       -> integral_R psi[f(theta_a)-f(theta_a+pi)]c_h dH^2 (1.9)

is uniform on the entire actual L^2 source unit ball. It holds along
the full epsilon limit, not merely a selected sequence of regular
levels. The same uniform weak convergence holds for each fixed
continuous compactly supported test.

**Individual components.** For any connected component C of Omega minus
Z, the same assertions hold with V and ell replaced by 1_C V and
1_C ell. At a local oriented sheet, let iota_C^+ and iota_C^- indicate
whether its respective positive and negative local sides belong to C.
Each indicator is locally constant along a sufficiently small connected
sheet patch. The corresponding measure is

 dmu_(C,h,f)|R=
    [iota_C^+ f(theta_a)-iota_C^- f(theta_a+pi)]c_h dH^2.   (1.10)

It charges no point of E. Thus

 div(1_C V)=1_C ell dX+mu_(C,h,f),
 integral_C psi V.grad chi_epsilon -> integral psi dmu_(C,h,f).
                                                               (1.11)

The bounds and convergence estimates below are independent of C. No
global finiteness of components, smooth component boundary or global
phase is assumed. If both local sides belong to the same C, both terms
in (1.10) remain; if only one belongs to C, its one-sided flux remains.


**Complete source kernels, retained rigid controls, and strict scope.**

For a fixed compactly supported smooth or continuous psi, the surviving
source functional is entirely explicit. Set

 K_(psi,f)(y)=integral_R psi(X)[f(theta_a(X))-f(theta_a(X)+pi)]
                         Im[q(y)P(X,y)bar a(X)]dH^2_X.    (8.3)

Only R in the support of psi contributes. It has finite area; the
integrand is bounded and orientation independent. Consequently Fubini
and Cauchy--Schwarz justify

 integral psi dmu_(h,f)=integral_Gamma- h(y)K_(psi,f)(y)dS_y,
 |integral psi dmu_(h,f)|<=C_(psi,f)||h||.                 (8.4)

The kernel is real and C^infinity in y on the complete Gamma_-: each
y derivative of qP is uniformly bounded on the separated compact
set times Gamma_-, and differentiation under the finite-area integral
is valid. No factor q is moved outside an imaginary part. For a
component replace the phase bracket in(8.3) by the bracket in(1.10).
It remains bounded and orientation independent; the same smooth-kernel
and source-ball statements follow. This also defines the functional
for every real L^2 source, not just smooth controls.

## 9. Parity, retained rigid controls, and exact non-conclusions

For the two-sided full-interior formula, a pi-periodic f makes(1.6)
zero for every actual source, before imposing any wall phase equation.
An antiperiodic f, f(theta+pi)=-f(theta), gives density2f(theta_a)c_h.
An arbitrary periodic f gives exactly its displayed difference; no
test class has been replaced. For a single component the pi-periodic
cancellation is available only when both adjacent sides belong to
that component. Its general formula remains(1.10).

The accepted actual rigid controls from ccec61f8b1a236b2 are

 v_b=ik(d.b)U-b.grad U, h_b=b.nu_-,
 v_K=-(KX).grad U, h_K=(KX).nu_-, K^T=-K, Kd=0.

At every regular interior sheet they have respectively
v_b=-(b.n)a and v_K=-((KX).n)a. Thus c_h=0 there; by the complete
classification above their entire interior singular measure vanishes.
This uses real physical displacements, not freely chosen traces.
It does not assert that these controls span a phase-compatible domain.

For comparison with the existing control problem, let
r=partial_nu+ U, A h=Im(bar r v_h|Gamma_+),
Hcal=ker A in real L^2, and
Hcal_0=closure_L2(Hcal cap C^infinity(Gamma_-;R)).
The present theorem is valid on all actual real L^2 sources and hence
on either of these spaces, but it proves neither that(8.3) annihilates
Hcal_0 nor that its value is nonzero for some admissible source.
It does not identify Hcal_0 with Hcal. The original outer primitive
divisor conditions of accepted9777c4cd61c4e2fd remain separate.

There is a precise simplification of the remaining INTERIOR condition.
For any one actual source h, the following are equivalent:

 (i) mu_(h,f)=0 on Omega for every smooth periodic f;
 (ii) mu_(h,cos)=mu_(h,sin)=0 on Omega;
 (iii) c_h(X)=-Im[v_h(X)bar(partial_n U(X))]=0 for every X in R.

The implication(i)->(ii) is immediate. For(ii)->(iii), the two
densities in(1.6) are2cos(theta_a)c_h and2sin(theta_a)c_h.
Their vanishing as measures forces c_h=0 almost everywhere on
each sheet patch, since cos^2(theta_a)+sin^2(theta_a)=1.
Continuity of the actual traces on that patch makes it zero at
every point: any nonzero value would persist on a patch of positive
surface area. Formula(1.6) proves(iii)->(i). No sign or positivity
argument is used. If R is empty, all three conditions are vacuous.

Accordingly, simultaneous vanishing of all these interior defects
for all h in Hcal_0 is equivalent to the still-unproved exact
source condition

 Im[q(.)P(X,.)bar(partial_n U(X))] belongs to Hcal_0^perp
                         for every X in R.               (9.1)

The normal orientation changes the kernel's sign and not the
condition. Each point kernel is a smooth real L^2 source function
by compact interior separation. By the definition of Hcal_0 and
continuity of these point functionals, testing every smooth h in
ker A is equivalent to testing Hcal_0. This does not replace Hcal_0
by the full L^2 kernel Hcal. Equation(9.1) is an INTERIOR phase
condition; it is not the original outer real-divisor M_j condition.
The distribution identity proves neither(9.1) nor its failure.

All statements are local on arbitrary compact subsets of the ACTUAL
shell interior. They are not uniform at the physical walls and do not
justify taking psi=1 on the whole shell or reversing the wall-distance
and zero-cutoff limits. Critical inner-wall strata, higher outer
multiplicities and other wall degeneracies retain their existing
unpaid estimates. The regular and conditional simple-outer-wall
calculations of round14 are not enlarged by this interior theorem.

MAIN29's parameter-dependent measure cusp is not a premise, and no
exchange between differentiation in a field parameter and an
unregularized phase measure is asserted. The result is the complete
interior distribution identity and its source-functional defect. It
does not preserve an equal-data deformation, force any real outer
divisor moment, or exclude an isolated original equal-data pair.
General N, X, CB and SC uniqueness remain OPEN.

