# The actual current-weighted source: outgoing return and quotient-domain cost

Stage 20261014T075449Z, worker stage11r2n, controlled round02.
AUTHOR_UNVERIFIED. This is one whole author derivation. No fact_submit
is authorized or made. General N/X/CB/SC remain independently OPEN.

The conclusion is a complete source comparison and a limitation of this
specific proposed reduction. In particular, finite weighted gradient
energy of the ACTUAL quotient already forces its complete outer trace
to vanish. It cannot be inserted as a free domain hypothesis on the way
to proving nonradiation. The interior trace conditions are additional.
Neither nonradiation nor an opposite original-plane return is proved.

## 1. Fixed original pair and the exact accepted inputs

Fix k>0 and d in S^2, and p(x)=exp(ik d.x) with coefficient one. Let the
original nonempty bounded materials D_-,D_+ satisfy closure(D_-) compactly
contained in D_+. Their materials are path connected, their complete
boundaries Gamma_-,Gamma_+ are connected smooth one-sided embedded
surfaces, and their own exteriors G_-,G_+ are connected. Suppose their
complete complex FF4 far fields agree, with

 s_j(R omega)=exp(ikR) P_far(omega)/(4pi R)+O(R^-2).

Put Omega=D_+ minus closure(D_-), L=Delta+k^2, and U=U_-=p+s_-.
Fact ccec61f8b1a236b2 gives U=U_+ on G_+, U=0 on BOTH complete walls,
and smoothness on the closed shell. Set q=partial_nu- U and
r=partial_nu+ U, where nu_j points out of material D_j. The shell
outward normals are -nu_- and nu_+. Let

 rho=|U|, Z={U=0} in Omega, beta=Im(dU/U), J=rho^2 beta,
 a=rho|beta|^2 off Z, a=0 on Z, mu=rho a,
 Phi_k(x)=exp(ik|x|)/(4pi|x|), L Phi_k=-delta_0.

Here beta denotes its Euclidean vector as well as its phase one-form.
The phase theta=arg U is circle valued; no global real argument is used.
Fact a47c11bc04d476f2 supplies U=p-S_-q and the complete amplitude law

 L rho_tilde=a dx+sigma,
 sigma=2|a_R| H^2|R+|q|dS_Gamma-+|r|dS_Gamma+,
 integral a+sigma(R^3)=k^2 integral_Omega rho, integral a>0.       (1.1)

The tilde is zero extension from the shell. R is the entire regular
interior nodal-sheet locus; a_R is either oriented normal derivative of
U there. R may be empty. The other interior nodal strata and both wall
critical sets carry no extra amplitude measure. This is a statement
about (1.1), not about their quotient-energy cost. On a regular sheet
write alpha_R=arg a_R. The two phase limits are alpha_R,alpha_R+pi.
The inward shell wall phases are alpha_-=arg q and alpha_+=arg(-r).
Terms multiplied by zero conormal density are assigned zero.

The same accepted facts and the analytic addendum to 2abf707933a28273
give the complete Dirichlet spectral basis, trace/lift framework,
outgoing Dirichlet maps K_j, material-normal maps Lambda_j, and the
local boundary regularity and continuation used below. They apply at
every fixed real k, with no exclusion of any interior resonance. No
extra external theorem is imported in this manuscript. The wall-divisor
hypotheses of e1a550f65eb9c368 are NOT applied to an interior vortex.

Use the linear-first convention

 Q(v,w)=int_Omega(grad v.grad conjugate(w)-k^2 v conjugate(w)),
 F_s(w)=int_Omega s conjugate(w),
 <h,w>_j=int_Gamma_j h conjugate(w).

For distributional sources the last volume pairing means their natural
extension to H^1, explicitly specified when needed. Unconjugated
integrals below are bilinear pairings.

## 2. The current projection and both canonical sources

Pointwise 0<=mu<=|grad U|^2, so mu is bounded. div J=0. For a smooth
circle function h, apply current integration by parts to
chi_epsilon(rho)h(theta), where chi is zero below epsilon and one above
2epsilon. The error is bounded by

 C int_{0<rho<2epsilon}|grad U|^2 ->0,

since |J|<=rho|grad U|, |grad rho|<=|grad U|, and the cutoff derivative
is O(1/epsilon). The zero set has zero volume by the interior geometry
already included in fact a47; the complete wall has zero volume too.
There is no wall flux because J=0 there. It follows that

 theta_*(mu dx)=kappa dt,
 kappa=(2pi)^(-1)int_Omega mu>0.                              (2.1)

Strictness follows from int a>0 and rho>0 on a's support. Define P=P_mu
to be conditional expectation onto circle functions in L^2(mu dx).
For smooth bounded v, put D_theta v=beta.grad v/|beta|^2 where beta!=0,
and zero on the mu-null remainder. The pointwise Cauchy inequality gives

 int mu|D_theta v|^2<=int rho^2|grad v|^2.

Current integration by parts with v times a smooth phase test gives

 (Pv)'=P(D_theta v),
 kappa int_S1|(Pv)'|^2<=int rho^2|grad v|^2.                  (2.2)

Conditional expectation preserves boundedness. Hence Pv is a bounded
H^1 circle function. Approximation in H^1, which also converges uniformly
on the circle, pays the compositions used in the following identities.
For psi_v=v-(Pv)(theta),

 int rho^2 grad psi_v.grad conjugate((Pv)(theta))=0,
 int mu psi_v conjugate((Pv)(theta))=0.                     (2.3)

For the first equality, the cross integral is int J.grad v conjugate
((Pv)')-int mu|(Pv)'|^2, and (2.2) makes the two quantities equal.
In fact the same calculation with ANY H^1 circle function h gives
int rho^2 grad psi_v.grad conjugate(h(theta))=0 and
int mu psi_v conjugate(h(theta))=0. This full phase orthogonality is
used later with eta as well as with Pv. No differentiability of a
chosen global phase is required.

For smooth bounded v,w, the ground-state calculation and (1.1) give

 Q(rho v,rho w)=int rho^2 grad v.grad conjugate(w)
                         -int mu v conjugate(w).          (2.4)

The extra measure in (1.1) is multiplied by rho v conjugate(w)=0.
The same formula holds for the bounded phase compositions just obtained:
approximate their circle factors in H^1, use (2.1) for the phase-gradient
norm, and bounded grad rho for the remaining terms. All products rho v,
rho Pv, and rho psi_v belong to H^1_0 of the COMPLETE shell. In particular
Q(rho psi_v,rho h(theta))=0 for every H^1 circle h. This pays MAIN06's form cross term, on exactly this
class, without assuming a domain for a different quotient.

Let E={e in H^1_0(Omega;C):Le=0} be the ENTIRE shell eigenspace. Define
P_a by conditional expectation in L^2(a dx). For w=a or mu, minimize

 ||(I-P_w)(p-e)||_{L^2(w dx)} over e in E,

and denote the minimizer by e_w. Put

 g_w=p-e_w, phi_w=P_w g_w, psi_w=g_w-phi_w(theta),
 f_w=w psi_w, delta_w^2=int w|psi_w|^2.                    (2.5)

These definitions leave the original a,e_a,phi_a,psi_a,f_a intact.
Here is the needed source proof for both weights, rather than an adoption
of the unverified prior author draft. The finite-dimensional image
(I-P_w)E is closed. On a nonzero inner-wall patch, ccec61f8b1a236b2
rules out constant conormal phase on every open subpatch. A smaller
patch therefore has a nonzero tangential phase derivative. On an inward
box, (theta,y_2,n) are coordinates and both a,mu are positive inside.
If e=h(theta) in this weighted space, Fubini and averaging the smooth e
over a smaller coordinate rectangle give a smooth representative h on
a phase interval. Equality holds throughout the box and on its wall.
The zero wall trace forces h=0 on that interval. Analytic continuation
in the connected shell gives e=0. The shell is connected: any point
joins its connected outer collar by following a path to infinity in
G_- up to its first encounter with Gamma_+.

If instead p-e=h(theta), the same box gives |p-e|=1, propagated by real
analyticity to the shell. For a local argument zeta of p-e, Helmholtz
gives Delta zeta=0 and |grad zeta|^2=k^2. Differentiating the latter and
using the former yields |Hess zeta|^2=0. Thus p-e=c exp(i xi.x), with
|xi|=k and |c|=1. Its complete outer trace is p. Connectedness makes
(xi-kd).x constant on Gamma_+ if xi!=kd; a compact embedded surface
cannot lie in one affine plane, since its surface charts would be open
and closed in that plane. Consequently e=0 and p=h(theta) on the box.
Differentiating there makes beta parallel to d. The analytic current
satisfies J cross d=0 on the connected own exterior. On a remote region
|x-(d.x)d|>R, U/p is close to 1. Its principal phase is constant in the
transverse variable and tends to zero as that variable tends to infinity.
Thus U/p is real on this open region, and hence on G_- by analyticity.
The real and imaginary parts of its demodulated equation give
Delta(U/p)=0 and partial_d(U/p)=0. On a high half-space outgoing decay
then gives U/p=1. Continuation contradicts the nonempty zero inner wall.
This proves uniqueness of both minimizers and delta_w^2>0.

The normal equations are

 F_w(E)=0, theta_*(f_w dx)=0, F_w(p)=delta_w^2.           (2.6)

All coefficients are fixed, not removed: for a complete real L^2 basis
e_1,...,e_m of E, let z_j^w=(I-P_w)e_j, G_ij^w=int w z_i^w z_j^w,
b_i^w=int w[(I-P_w)p]z_i^w. Then G^w is positive definite and
e_w=sum_j[(G^w)^(-1)b^w]_j e_j. In particular its q_e and r_e contain
every one of these coefficients. Boundedness of conditional expectations
makes both psi_w bounded. The a-source is a literal H^-1 functional on
all H^1: positivity of nu=L rho_tilde and testing against smoothed |z|
give int|z|dnu<=C||z||_H1, using a bounded shell extension. Its volume
part and Fatou identify the literal integral. The mu-source is bounded.

For g=g_mu, testing Lg=0 against rho^2 conjugate(g) gives
Q(rho g,rho g)=R_g, where R_g=int|g|^2|grad rho|^2. Together with
(2.3)--(2.4), this gives the COMPLETE radial comparison

 delta_mu^2=int rho^2|grad psi_mu|^2
       +kappa int_S1(|phi_mu'|^2-|phi_mu|^2)-R_g.         (2.7)

The constant phase mode is negative, the two first modes are zero, and
all higher modes are positive. Equation (2.7) is exactly the homogeneous
g Green test with weight rho^2 after the paid cross term. Moving R_g
to another side does not prove an independent bound for it.

## 3. Actual resolvent, both walls, and every resonance

For a compact H^-1 source s in the closed shell, use the ACTUAL operator

 R_-s=Phi_k*s-K_-(trace_-(Phi_k*s)) on G_-.               (3.1)

This solves L R_-s=-s, is outgoing, and has zero complete inner trace.
Cutting off the fundamental kernel gives a Fourier multiplier of order
-2 at high frequency and a bounded multiplier on a fixed finite ball;
it maps compact H^-1 to local H^1. The accepted exterior trace inverse
then completes (3.1). No zero-wall shell inverse substitutes for it.
Write v=v_mu=R_-f_mu, A its FF4 far field, t=trace_+v, q_v=partial_nu-v,
and r_v=partial_nu+v. For all z in H^1(Omega),

 <r_v,z>_+-<q_v,z>_-=Q(v,z)-F_mu(z), r_v=Lambda_+t.     (3.2)

In particular int_Gamma+ t conjugate(r_e)=0 for EVERY e in E.
This is not t=0. For a complete Dirichlet basis (e_j,lambda_j), set

 w_0=sum_{lambda_j!=k^2} F_mu(e_j)/(lambda_j-k^2)e_j.

It converges in H^1_0. For a lift ell of (0,t), its resonant compatibility
is Q(ell,e)=0 for all e in E. With the reduced inverse R_D, the
homogeneous zero-E lift is z_t=ell-R_D[Q(ell,.)]-Pi_E ell. Therefore

 v|Omega=w_0+z_t+e_v, e_v in E,
 r_w0+r_zt+r_ev=Lambda_+t,
 q_v=q_w0+q_zt+q_ev.                                   (3.3)

The full E vector is selected by the outgoing response. No coefficient
of e_v is set to zero; (3.3) is an H^1 statement, not an assertion of
pointwise convergence of its spectral series at a nodal curve.

The Green kernel G_- of (3.1) is bilinearly symmetric, has singularity
Phi_k, and FF4 coefficient u_-omega(y), where
u_eta=exp(ik eta.x)-K_-(exp(ik eta.x)|Gamma_-). Green's identity outside
small pole balls proves symmetry; the outgoing/outgoing large-sphere
flux is zero. Expanding the free pole and its bounded correction proves
the far-source assertion. Hence, for every mathematical test eta,

 A(-eta)=int f_mu u_eta=int_Gamma+ t r_eta^+,
 A(-d)=0,
 A(d)=i alpha int_S2 A conjugate(P_far), alpha=k/(8pi^2),
 <q_v,p>_-=delta_mu^2-A(d),
 -Im F_mu(v)=gamma||A||_2^2, gamma=k/(16pi^2).           (3.4)

Here r_eta^+ is the outer total-field conormal for that test direction.
Only eta=d is an observed original column. The complete source/plane
row before cancellation, for p_omega=exp(-ik omega.x), is

 int f_mu p_omega=int_Gamma- q_v p_omega
       +int_Gamma+ p_omega[-ik(omega.nu_+)t-r_v].       (3.5)

These signs follow from v=Phi_k*f_mu-S_-q_v and the outgoing exterior
representation at Gamma_+. The conjugated original U test supplies the
cross term with coefficient 2ik/(16pi^2)=i alpha. The ordinary outgoing
energy test supplies gamma. Thus both original conormals and the full
outer normal map remain; one angular zero is not nonradiation.

For regularity, the potential of bounded f_mu is C^1 on compact sets:
its derivative kernel is O(|x-y|^-2), locally integrable in dimension 3.
For two points distance h apart, the derivative difference is O(h) in
the near ball and O(h log(R/h)) in its complement. The inner correction
is smooth away from Gamma_-. Thus v is C^1 near every interior node and
on a full neighborhood of Gamma_+. Near Gamma_-, zero-trace boundary
H^2 regularity applies to the L^2 forcing after localization, as in the
accepted analytic input. Sobolev Fourier estimates give a bounded
continuous representative up to that wall. In particular all sheet
pairings and outer values below are literal; inner conormals may still
be understood weakly.

## 4. Exact transfer from the unchanged original a-source

Set xi=(e_a-e_mu)+(phi_a-phi_mu)(theta). Direct subtraction gives

 f_mu=rho f_a+mu xi,
 v_mu=R_-(rho f_a)+R_-(mu xi).                         (4.1)

Both sources on the right of the second line are bounded. Multiplication
of the old response v_a=R_-f_a by rho is a DIFFERENT operation. Its exact
price can be given without assuming v_a is C^1 at all nodal strata.
Let M_a=rho_tilde v_a on G_- and put

 C_a=L M_a+rho f_a
     =div(v_a grad rho_tilde)+grad rho_tilde.grad v_a.  (4.2)

This is a compact H^-1 source, since v_a is H^1 and rho_tilde Lipschitz.
Its complete measure/volume description is

 C_a=[2 grad rho.grad v_a+(a-k^2 rho)v_a]dx
       +2|a_R|v_a H^2|R+|r|t_a dS_Gamma+,             (4.3)

with the entire inner term |q|trace_-v_a=0 included and then evaluated.
Products with the positive amplitude measure are defined by its H^1
extension and the usual sheet/wall traces. The bound int|v_a|dnu<infinity
follows from the positive-measure estimate in section 2. To check (4.3),
test (1.1) against v_a times a smooth test and expand its H^1 derivative.
This proves the product rule as a distribution. The combined C_a is
H^-1; no claim that every individual interior measure in (4.3) separately
has a uniformly bounded H^-1 norm is needed or used.

Outgoing uniqueness now gives the full transfer

 v_mu=M_a+R_-(C_a+mu xi).                              (4.4)

The product M_a has zero trace on both walls, zero inner conormal, and
inner-side outer conormal -|r|t_a. These weak conormal statements follow
from the same product rule; both factors vanish on the inner wall.
Outside D_+, M_a=0. Thus the actual outer trace and far field of v_mu
are those of R_-(C_a+mu xi). Its exterior outer conormal is retained as
Lambda_+t_mu. The jump generated by |r|t_a in (4.3) exactly pays the
inner-side derivative of M_a. The original q enters a,rho,theta and
both canonical constructions through U=p-S_-q; no independent density
has been selected. The whole r occurs in the surface source above.

For point evaluation at any interior point or on Gamma_+, the safest
literal version, requiring no pointwise representative of old v_a at
a singular stratum, is the bounded-source identity

 v_mu(z)=int_Omega G_-(z,y)rho(y)f_a(y)dy
                    +int_Omega G_-(z,y)mu(y)xi(y)dy.    (4.5)

In particular neither an old nodal value nor old outer nonradiation
transfers without these complete corrections. The only immediate
distance comparison is delta_mu^2<=||rho||_infinity delta_a^2, by testing
the new minimization with the old pair. This is not a reverse estimate,
does not identify the two source returns, and does not remove xi.

## 5. The direct phase test is a dependent Green row

For a smooth periodic h, V_h=rho h(theta) belongs to H^1_0. The complete
distributional extension, reconstructed from (1.1), is

 L V_h_tilde=a(h+h'')(theta)dx+sigma_h
       +|q|h(alpha_-)dS_Gamma-+|r|h(alpha_+)dS_Gamma+,
 sigma_h=|a_R|[h(alpha_R)+h(alpha_R+pi)]H^2|R.           (5.1)

At a regular sheet this is the sum of the two one-sided normal limits.
At either wall it is the one-sided limit. The map z->|z|h(arg z) is
Lipschitz and its gradient is bounded by C_h|grad U|. Thus the small-ball
H^2-null and small-gradient wall cutoffs used in a47's proof remove
exactly the same exceptional terms, with the factor C_h. No other
stratum has been silently discarded. Density extends (5.1) as needed
to the W^(2,infinity) circle functions below.

Define the bounded actual amplitude covariance

 c(t)dt=theta_*(rho f_mu dx),
 c=kappa P(rho psi_mu)
   =kappa[P(rho g_mu)-(P rho)(P g_mu)].                 (5.2)

The zero equation P psi_mu=0 does NOT set c=0. This is the exact extra
rho in L(rho h)=-a(A_mu-1)h, where off rho|beta|=0 only the differential
expression A_mu=-mu^(-1)div(rho^2 grad) is meant. No selfadjoint domain
is being asserted. Substituting v=rho h into Lv=-mu psi_mu would give
(A_mu-1)h=rho psi_mu, with this same covariance after projection.

Let N_v=theta_*(a v dx). Combining Q(v,V_h)=F_mu(V_h) with (5.1) gives,
as a complete circle distribution,

 N_v''+N_v=-c dt-theta_*sigma_v-W_v,
 <theta_*sigma_v,h>=int_R |a_R|v[h(alpha_R)+h(alpha_R+pi)],
 <W_v,h>=int_Gamma+ |r|t h(alpha_+).                   (5.3)

The inner term int_Gamma- |q|trace_-v h(alpha_-) is zero because this
ACTUAL response has zero inner trace. The q_v term is zero because V_h
itself has zero trace. Neither term was dropped by a phase assumption.
All interior sheets and the entire outer trace remain in (5.3).

For a direct finite-domain sign check, on every smooth V compactly
contained in {rho>0}, with its full outward normal n,

 int_V rho f_mu conjugate(h(theta))
 +int_V a v conjugate((h+h'')(theta))
 =int_boundaryV[v partial_n(rho conjugate(h(theta)))
                       -rho conjugate(h(theta))partial_n v].  (5.4)

Thus (5.3) is exactly the original scalar Green row with test V_h,
including its full limiting sheet and wall terms. It is not a second
equation that forces N_v, c, sigma_v, or t to vanish. Its first Fourier
resonances are the existing compatibility F_mu(U)=F_mu(conjugate U)=0.
This proves the dependence of the selected direct pairing explicitly.

There is a concrete regularity trap in using this row as a domain test.
Because v is bounded and a integrable, v/rho is always in L^1(mu dx),
and its L^1 conditional expectation is N_v/kappa. Equation (5.3) makes
this density H^1 (indeed Lipschitz with BV first derivative). This is
true before proving any L^2(mu) or weighted-gradient bound for v/rho.
Rank-two nodal arcs contribute no amplitude-sheet measure to (5.3),
even though section 8 shows their possible logarithmic form cost. A
regular projected density therefore does not pay the unprojected
quotient norm. This is an exact distinction for this actual response,
not an example produced by changing its source.

The full radial mixed row can also be written with its actual source,
so the radial issue is not left only as the name of an operator. Put
B_g=2 grad rho.grad g_mu-k^2 rho g_mu and
K_psi=int rho mu|psi_mu|^2>0. Then

 K_psi=-int_Omega v B_g_bar-int_Omega a v conjugate(psi_mu)
       +<conjugate(phi_mu)'',N_v>
       -int_R |a_R|v[2 conjugate(g_mu)
                    -conjugate(phi_mu(alpha_R))
                    -conjugate(phi_mu(alpha_R+pi))]
       -int_Gamma+ |r|t[conjugate(p)-conjugate(phi_mu(alpha_+))]. (5.5)

Here B_g_bar means conjugate(B_g). The circle pairing is the bilinear
H^-1,H^1 duality, not a pointwise pullback of phi_mu''. It is defined:
(5.3) has a finite-measure right side, hence N_v has Fourier coefficients
O(n^-2) except for its retained two first modes and belongs to H^1.
The full first derivative has a BV representative. To prove (5.5),
apply Green to rho g_mu and subtract the phase row for smooth circle
approximants of phi_mu. The product formula is
L(rho g_mu)=a g_mu+B_g+2|a_R|g_mu H^2|R in the shell; its outer
conormal is -|r|p. Approximation in H^1 and the displayed circle duality
pay the limit. The left side is Q(v,rho psi_mu)=F_mu(rho psi_mu).
Thus (5.5) is again the complete Green row, now with every radial,
sheet and outer correlation explicit. It is not a second bound on R_g
from (2.7), and K_psi is not renamed delta_mu^2.

## 6. A distinct complete pairing: the actual outgoing phase split

Retain EVERY circle mode, including the constant and the even modes.
Use h_hat_n=(2pi)^(-1)int_0^(2pi)h(t)exp(-int)dt for Fourier coefficients.
By (2.6), c_hat_(+1)=c_hat_(-1)=0. Choose the circle solution

 eta_hat_n=c_hat_n/[kappa(n^2-1)] for n!=+1,-1,
 eta_hat_(+1)=eta_hat_(-1)=0.

Then -kappa(eta''+eta)=c and eta is W^(2,infinity): the Fourier inverse
first gives H^2, hence bounded eta, and the equation gives bounded eta''.
Set w_H=rho eta(theta), and define the full INTERIOR source

 s_H=(a/kappa)c(theta)dx-sigma_eta,
 sigma_eta=|a_R|[eta(alpha_R)+eta(alpha_R+pi)]H^2|R,
 F_H=F_(s_H), F_T=F_mu-F_H.                            (6.1)

In particular the even-mode sheet source has NOT been removed. Its sign
is minus. Formula (5.1) says Lw_H=-s_H in Omega. The whole conormals are

 q_H=|q|eta(alpha_-), r_H=-|r|eta(alpha_+).              (6.2)

Both sources s_H and f_mu-s_H annihilate the entire E: for e in E,
F_H(e)=Q(w_H,e)=0, by integration using Le=0 and the zero trace of w_H.
Keeping only the volume part in (6.1) would generally lose this check.
Both are compact H^-1 sources: their measure densities are bounded
multipliers of the positive amplitude measure. Formula (3.1) applies.

For every H^1 circle test h,

 Q(v-w_H,rho h(theta))=0,
 C=Q(w_H,w_H)=kappa int(|eta'|^2-|eta|^2)
              =2pi kappa sum_n(n^2-1)|eta_hat_n|^2.     (6.3)

Indeed Q(v,rho h)=int c conjugate(h), which equals the circle form of
eta and h. This also proves (6.3) without requiring v/rho in any form
domain. C includes its negative constant-mode term; positivity of C is
not claimed. One may project to odd modes for a positive sector, but
then the remaining even modes and their sheet source stay in the other
component and cannot be deleted.

The actual outgoing correction is

 Z_H(x)=int_Gamma+ G_-(x,y)r_H(y)dS_y,
 z=trace_+ Z_H, B=its FF4 far field,
 v_H=R_-s_H=(w_H)_ext-Z_H,
 v_T=R_-(f_mu-s_H)=v-(w_H)_ext+Z_H.                    (6.4)

Here ext means zero extension from Omega into G_+. Since r_H is bounded
on the whole smooth wall, its surface source is H^-1. In G_-,
L(w_H)_ext=-s_H-r_H delta_Gamma+ and LZ_H=-r_H delta_Gamma+.
Their difference proves (6.4) by outgoing uniqueness. The complete jump
is r_Z^out-r_Z^in=-r_H. Hence the actual outer traces are -z,t+z,
outer conormals -r_Z^out,r_v+r_Z^out, inner conormals q_H-q_Z and
q_v-q_H+q_Z, and far fields -B,A+B. No zero-extension normal jump has
been mistaken for a homogeneous outgoing field.

The same calculation allocates the positive mixed return in (5.5)
exactly: Q(w_H,rho psi_mu)=0 by (2.3), while
Q(Z_H,rho psi_mu)=0 because Z_H is homogeneous in the open shell and
rho psi_mu has zero full trace. Consequently

 F_H(rho psi_mu)=Q(v_H,rho psi_mu)=0,
 F_T(rho psi_mu)=Q(v_T,rho psi_mu)=K_psi.                (6.4a)

The entire positive canonical mixed work is carried by the complement.
No assertion of a favorable sign for that complement's self-form follows.

The full response matrix has a useful exact form, including radiation
before imposing nonradiation. Define

 J_H=F_H(Z_H)=-int_Gamma+ r_H conjugate(z),
 T_H=int_Gamma+ r_H conjugate(t),
 K_H=F_mu(Z_H)=conjugate(T_H)-i alpha int_S2 A conjugate(B),
 M=F_mu(v), E_Z=gamma||B||_2^2.

Then Im J_H=E_Z and

 [F_i(v_j)]_(i,j=H,T)
   =[[C-J_H,       J_H-T_H],
     [J_H-K_H, M-C+T_H+K_H-J_H]].                       (6.5)

To verify every entry: Q(w_H,v-w_H)=0 by (6.3), but the nonzero outer
trace gives F_H(v-w_H)=-T_H. Also F_T(w_H)=0. Green for Z_H on Omega
gives Q(w_H,Z_H)=0 and therefore the formula for J_H. Green in G_+
between the two outgoing fields v,Z_H gives
int[t conjugate(r_Z^out)-r_v conjugate(z)]=-i alpha int A conjugate(B).
Using r_Z^in=r_Z^out+r_H proves the formula for K_H. Substitution in
(6.4) proves all four entries. The surface-source energy identity gives
Im J_H=gamma||B||^2. The Hermitian imaginary part of (6.5) is exactly
-gamma[int A_i conjugate(A_j)] for A_H=-B,A_T=A+B. Thus radiation
positivity supplies no sign for its real entries.

If, ONLY conditionally, A=0, then t=r_v=0, T_H=K_H=0, and w_T=v-w_H
has zero full trace. Formula (6.5) becomes

 [[C-J_H,J_H],[J_H,D-J_H]], D=Q(w_T,w_T) real.          (6.6)

There is no assertion D>=0. All negative and positive nonresonant shell
modes and every resonant coefficient are retained as in (3.3).
More concretely, in this nonradiating branch,

 D=sum_{lambda_j!=k^2}|F_T(e_j)|^2/(lambda_j-k^2),
 F_T(e_j)=int[ rho f_a+mu xi-(a/kappa)c(theta)]conjugate(e_j)
                                      +int conjugate(e_j)d sigma_eta. (6.6a)

The series is absolutely convergent by the H^-1 spectral bound; the
finitely many eigenvalues below k^2 retain their negative denominators.
The full resonant component of w_T is still present in its conormals
and in (6.7), although Q annihilates it. Formula (6.6a) is therefore
an explicit actual-source spectral remainder, not a sign assumption
on an unspecified complement.
Moreover B=0 iff r_H belongs to R_E={r_e:e in E}. If B=0, exterior
uniqueness gives Z_H=0 on G_+, and its shell restriction is in E; the
jump gives its conormal r_H. Conversely the compact extension of such
an e is exactly R_-(r_H delta_Gamma+). Thus J_H=0 iff B=0 iff r_H in R_E.
No inclusion or exclusion is proved for this particular r_H.

The first-mode convention has not discarded resonant freedom. Adding
either phase first mode changes w_H by a multiple of U or conjugate U,
changes r_H by that full eigenfunction's conormal, and changes Z_H by
its compact extension. The actual v_H in (6.4) is unchanged. The same
cancellation holds if one changes a shell representative by ANY e in E.

Finally set

 R_H^-=int_Gamma- |q|eta(alpha_-)conjugate(p),
 R_H^+=int_Gamma+ |r|eta(alpha_+)conjugate(p),
 C_H=F_H(p)=R_H^-+R_H^+.

This equality uses the ENTIRE distributional source (6.1). The complete
original-plane returns are

 <q_Z,p>_-=-R_H^+-B(d),
 <q_(v_H),p>_-=C_H+B(d),
 <q_(v_T),p>_-=delta_mu^2-A(d)-C_H-B(d).               (6.7)

Their sum is the actual return delta_mu^2-A(d). In the nonradiating
branch it is delta_mu^2>0. Both wall terms, the sheet source hidden in
C_H's volume/measure representation, and B(d) remain. The known
U=0 on Gamma_+ gives B(-d)=0, not B(d)=0.

This is a full SAME-source outgoing/phase-form comparison, not the
declaration of a second positive separator. It reveals the precise
corrections required even after the weighted form cross term is paid.

## 7. A global regulated quotient identity with every stratum retained

There is a second distinct test which makes the missing domain concrete.
For epsilon>0 set

 b_epsilon=sqrt(rho^2+epsilon^2),
 m_epsilon=b_epsilon L b_epsilon
  =(|J|^2+epsilon^2|grad U|^2)/(rho^2+epsilon^2)+k^2 epsilon^2.

Both weights are positive and smooth on the closed shell. Direct product
expansion, for v equal to the ACTUAL response, gives

 E_epsilon-M_epsilon=Q(v,v)
   =F_mu(v)+int_Gamma+ (Lambda_+t)conjugate(t),
 E_epsilon=int b_epsilon^2|grad(v/b_epsilon)|^2,
 M_epsilon=int m_epsilon|v/b_epsilon|^2.                (7.1)

To check the absence of an omitted boundary term, the pointwise identity
is |grad v|^2-k^2|v|^2-div(|v|^2 grad log b_epsilon). Its complete wall
flux is zero because grad|U|^2=0 at both zero walls. The outer conormal
of v has NOT vanished: it is the explicit Lambda_+t term on the right
of (7.1). The inner conormal is paired with v=0. Equation (3.5) retains
its separate original-plane work. Every nodal and wall-critical region
is inside these finite-epsilon integrals, without an exhaustion assumption.

The imaginary parts of the two right-hand terms cancel by (3.4) and
the exterior energy identity; the real part has no established sign.
By (4.1) the volume term is exactly

 F_mu(v)=int rho f_a conjugate(v)+int mu xi conjugate(v). (7.2)

Thus (7.1) is also a complete original-source comparison. Positivity of
E_epsilon and M_epsilon separately does not control their difference.
As epsilon tends to zero the added m_epsilon mass can concentrate on
walls or nodes. It is not legitimate to replace it by mu in an integral
of the singular quotient using only pointwise convergence.

## 8. Exact regular-vortex normalization and the remaining source trace

Choose a compact ACTUAL smooth interior arc Z_0 of zeros with
rank d(Re U,Im U)=2, away from the physical walls and all other nodal
strata. No such arc is asserted to exist in every original pair. In
arclength s and orthonormal normal coordinates (X,Y), write r_0=sqrt(X^2+Y^2)
and, on suitable patches,

 U=e^(i alpha(s))[a_1(s)X+i b_1(s)Y]+O(r_0^2), a_1,b_1>0.

The positive singular values stay away from zero. Repeated singular
values can be handled by the positive normal quadratic form instead of
a chosen SVD frame. With polar angle vartheta and
c_0^2=a_1^2 cos^2(vartheta)+b_1^2 sin^2(vartheta), Taylor expansion gives

 rho=r_0 c_0+O(r_0^2),
 |grad log rho|^2=r_0^-2[1+(partial_vartheta log c_0)^2]+O(r_0^-1),
 |beta|^2=r_0^-2 a_1^2 b_1^2/c_0^4+O(r_0^-1).

Tangential and frame terms are bounded at leading order. The Jacobian
is r_0(1+O(r_0)). For the actual C^1 response v, let v_0(s)=v(gamma(s)).
On the fixed punctured Euclidean tube epsilon<r_0<r_*, with r_*>0,

 int rho^2|grad(v/rho)|^2
    =log(r_*/epsilon) int_Z0 K(s)|v_0(s)|^2 ds+O(1),
 int mu|v/rho|^2
    =log(r_*/epsilon) int_Z0 K(s)|v_0(s)|^2 ds+O(1),
 K(s)=pi[a_1/b_1+b_1/a_1].                            (8.1)

For the normalization, c_0''+c_0=a_1^2b_1^2/c_0^3. Dividing by c_0
and integrating shows equality of the two angular coefficients. Splitting
into four quadrants and substituting t=tan vartheta reduces the second
to 4a_1^2b_1^2 int_0^infinity(1+t^2)/(a_1^2+b_1^2t^2)^2 dt.
The change t=(a_1/b_1)u and the integrals of (1+u^2)^-2 and
u^2(1+u^2)^-2, both pi/4, give precisely K. All terms involving grad v
or one Taylor remainder have at most an integrable 1/r_0 singularity
before multiplying by the transverse Jacobian.

Both original positive terms are locally finite iff v_0=0 on the arc.
For necessity continuity and K>0 make a nonzero trace produce a strictly
positive logarithmic coefficient. For sufficiency v=O(r_0) and
grad v-v grad log rho is bounded. This concerns two finite integrals,
not a formal difference of infinities.

The exact signed identity on ANY off-zero smooth domain V is

 int_V[rho^2|grad(v/rho)|^2-mu|v/rho|^2]
   =Q_V(v,v)-int_boundaryV |v|^2 partial_n log rho.     (8.2)

On the inner radius of the specified Euclidean tube the normal points
towards the removed curve, and its flux tends to -2pi int_Z0|v_0|^2.
Therefore the finite signed limit is

 Q_T0(v,v)-int_(outer tube AND endcaps)|v|^2 partial_n log rho
                                      +2pi int_Z0|v_0|^2.      (8.3)

The coefficient is 2pi, independent of a_1/b_1. Every outer and endcap
term remains. The difference is not claimed absolutely integrable at
the curve; (8.3) is the stated circular-tube limiting procedure.

The positive finite defect cannot be moved into a global coercive form
without paying the regulator. On the same FULL tube, apply the smooth
identity of section 7 locally and let epsilon tend to zero. The boundary
is now only the outer tube and endcaps. Its limit is Q_T0 minus that
outer/endcap flux, with NO +2pi trace term. The filled regularized core
therefore accounts for exactly the difference from (8.3). This uses the
same actual field and tube, not a different physical geometry. As a
separate check, removing a level rho=epsilon instead has inner flux
-K(s)|v_0|^2: for the linear normal form its ellipse is
X=epsilon cos(t)/a_1, Y=epsilon sin(t)/b_1, and
int |grad rho|/rho dS=pi(a_1/b_1+b_1/a_1). The finite subtraction
depends on the specified cutoff; the two positive-energy divergence
and trace-zero criterion do not.

The literal same-source trace is

 v_0(s)=int_Omega G_-(gamma(s),y)mu(y)psi_mu(y)dy.        (8.4)

Let H_mu=L^2(mu dx), T_mu={h(theta)}, V_mu=E+T_mu, and Pi_V its
orthogonal projection. V_mu is closed because E is finite dimensional.
For k_z(y)=conjugate(G_-(z,y)), k_z is in H_mu: mu is bounded and
|z-y|^-2 is locally volume integrable in dimension 3. With the
linear-first pairing,

 v_mu(z)=<psi_mu,(I-Pi_V)k_z>_mu.                      (8.5)

This retains ALL E modes. Explicitly, first remove Pk_z and then project
onto span{(I-P)e_j} with the full Gram matrix G^mu of section 2.
Formula (8.5) requires only its pairing with this one canonical psi_mu;
universal inclusion of every Green kernel in E+T_mu is not requested.
Equivalently (4.5) expresses exactly the same moment in the ORIGINAL
a-source plus xi. Each moment (8.4) must vanish to enter the weighted
form along Z_0. U(gamma(s))=0 and F_mu(E)=0 do not evaluate this moment.
No nonzero value of this actual moment has been asserted.

The identical criterion applies to an e/rho at this arc with v_0 replaced
by e|Z_0. E contains U and conjugate U, but no premise says that every
other shell eigenfunction vanishes on the whole nodal set of U.

## 9. The actual outer-domain implication and complete-wall scope

On any compact noncritical outer patch Sigma where r!=0, take inward
distance n. Then rho=n|r|+O(n^2), grad log rho=n^-1 grad n+O(1),
beta is bounded, and v=t+O(n). Uniformly on a fixed smaller patch,

 int_{Sigma,epsilon<n<n0} rho^2|grad(v/rho)|^2
       =epsilon^-1 int_Sigma |t|^2 dS+O(log(1/epsilon)),
 int_{Sigma,0<n<n0} mu|v/rho|^2<infinity.               (9.1)

The leading coefficient is independent of |r|: it cancels in the
quotient. Lower-order metric and Taylor terms account for the displayed
possible logarithm. It follows that

 int_Omega rho^2|grad(v_mu/rho)|^2<infinity
       ==> t_mu=0 on all Gamma_+
       ==> A_mu=0 and r_v=0.                          (9.2)

For the first implication use (9.1) on every noncritical patch; ccec
gives density of {r!=0}, and continuity of t gives zero also at every
critical point. The second is exterior Dirichlet uniqueness. This does
not assume that a rank-two arc exists. In kernel terms the prerequisite
is (8.5)=0 for EVERY z on the complete Gamma_+, with (4.5) retaining the
old source and its full correction. Thus entering this global quotient
domain is already at least the actual-source nonradiation problem.

For comparison with (7.1), on the same noncritical patch its two smooth
regulated positive terms both have leading coefficient

 (pi/(4epsilon)) int_Sigma |r| |t|^2 dS.

Indeed integrate n^2/(n^2+(epsilon/|r|)^2)^2 for the gradient term and
(epsilon/|r|)^2/(n^2+(epsilon/|r|)^2)^2 for the added mass term; each
integral is pi|r|/(4epsilon)+O(1). This is precisely the wall
concentration that would be lost by replacing m_epsilon by mu.

On a noncritical inner patch, the actual response has zero trace, so the
leading obstruction in (9.1) is absent. On a regular interior nodal sheet,
the same computation on BOTH sides gives a leading 2/epsilon times the
trace-square integral if v does not vanish there. No classification of
the quotient energy at higher-order/critical interior strata or wall
critical points is asserted. The exact all-shell regulator (7.1) still
contains every one of them. Even nonradiation alone does not prove the
other nodal trace conditions or finite global weighted energy.

## 10. Outcome of the two complete tests and first unpaid physical input

The direct phase row is exactly (5.3), derived from the scalar Green
identity. Its nonzero amplitude covariance (5.2), full sheet trace and
whole outer trace cannot be deleted by P psi_mu=0. The separate actual
outgoing split (6.1)--(6.7) pays its even-mode nodal source and surface
correction. Its response matrix, including every phase and shell
resonance, is consistent with positive original-plane return. It does
not bound the radial term in (2.7) or force an actual trace to vanish.

The quotient test gives a source-specific necessary condition, (9.2),
and the exact nodal logarithmic/finite defects (8.1)--(8.5). The complete
regulator (7.1) shows why a finite part cannot replace the two admitted
positive forms. All these quantities are tied to the original a-source
by (4.1)--(4.5), rather than by a renaming of its source or response.

The first genuinely unpaid input for a domain-based proof is vanishing
of the PARTICULAR residual Green moment (8.5) on the COMPLETE outer
wall, and on every relevant interior nodal stratum, or a legitimate
source-specific bound that implies that vanishing. F_mu(E)=0 supplies
only the already retained full conormal compatibility; it is not this
trace assertion. A finite-part estimate must instead control all terms
of (7.1)/(8.3), including the outer/endcap and core contributions. Neither
has been established here. Even after nonradiation, an opposite bound
for the same inner-plane return delta_mu^2 would still be required.

No physical counterpair, altered geometry, new incident measurement,
root/radius/donor search, PDE continuation through material, or free source
prescription occurs. This manuscript does not refute a stronger physical
trace theorem that might eventually be proved. It identifies the exact
source condition that the fully specified weighted-form test still owes.
