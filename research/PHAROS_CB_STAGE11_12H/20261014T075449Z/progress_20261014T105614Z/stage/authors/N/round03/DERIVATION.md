# Original-source Green trace: full adjoint and spatial energy comparison

Stage 20261014T075449Z; worker stage11r2n; controlled round03.
Execution backend PHAROS. AUTHOR_UNVERIFIED throughout. This is one
whole author argument. No new fact, native review, pair exclusion or
uniqueness conclusion is claimed. Native submissions are not authorized.

The original source f_a is retained. The direct adjoint test factors
exactly through its outgoing Green trace. A different spatial collar
test makes its apparently small source term O(delta^3), but its complete
commutator retains the entire outer surface source. A second spatial
test gives an exact finite amplitude-weighted trace identity and its
complete conditional-phase expansion. None of these identities yet
supplies the required reverse bound. The calculations and first unpaid
inequalities are stated below, rather than inferred from positivity.

## 1. Fixed original objects, accepted scopes, and source definition

Fix k>0 and d in S2 before choosing the original obstacles, and set
p(x)=exp(ik d.x), with coefficient exactly one. The nonempty bounded
materials D_-,D_+ have smooth complete one-sided embedded boundaries
Gamma_-,Gamma_+, connected materials, complete boundaries, and own
exteriors G_-,G_+. Assume closure(D_-) is compactly contained in D_+ and
their COMPLETE complex FF4 far fields agree for this p. Put

 Omega=D_+ minus closure(D_-), L=Delta+k^2, U=p+s_-,
 q=partial_nu- U, r=partial_nu+ U,
 rho=|U|, Z={U=0} in Omega,
 beta=Im(dU/U), J_U=Im(conjugate(U)grad U)=rho^2 beta,
 a=rho|beta|^2 off Z and a=0 on Z, mu=rho a.

Both nu_j point out of the respective material. The shell outward
normals are -nu_- and nu_+. Phase theta=arg U takes values in the circle;
no global real argument is used. The beta symbol also denotes the
Euclidean vector associated with that one-form.

Accepted ccec61f8b1a236b2 supplies the common smooth U, U=0 on both
complete walls, the actual outgoing Green function G_-, its symmetry,
the real control adjoint, the joint q/r layer identity, and the absence
of a constant conormal phase on any nonzero open wall patch. Its rank
statement is not converted into information about this source's trace.
Accepted a47c11bc04d476f2 supplies the complete positive amplitude law
and its actual-field ball estimate. In detail, for the zero extension
rho_ext to R3,

 L rho_ext=nu=a dx+sigma,
 sigma=2|a_R|H2|R+|q|dS_Gamma-+|r|dS_Gamma+,
 nu(R3)=k^2 int_Omega rho, int_Omega a>0.                 (1.1)

Here R is the entire regular interior nodal-sheet locus, possibly
empty; a_R is either oriented normal derivative of U there. There is
no additional nu mass on the other nodal strata or wall-critical sets.
This does not delete their volume energy or assert quotient regularity.
At R, choose alpha_R=arg a_R; the two phase limits are alpha_R and
alpha_R+pi. The inward shell phases on the walls are
alpha_-=arg q and alpha_+=arg(-r). Zero conormal densities contribute
zero to these weighted phase measures. The actual sources satisfy
U=p-S_-q and S_+r=p on the whole D_+; no density is independently chosen.

The spectral and analytic portions of a47 and the analytic addendum
of accepted 2abf707933a28273 give the complete Dirichlet eigenbasis,
trace/lift framework, and bounded actual outgoing Dirichlet solution
operators at every fixed real k. No real-frequency interior layer
inverse, simple eigenvalue, or uniform geometric spectral gap is used.

Let E={e in H1_0(Omega;C):Le=0} be the ENTIRE shell eigenspace. In
H_a=L2(a dx) let P_a be conditional expectation onto circle functions
of theta. Choose e_a in E minimizing

 ||(I-P_a)(p-e)||_Ha,
 g=p-e_a, phi=P_a g, psi=psi_a=g-phi(theta),
 f=f_a=a psi, delta_a^2=int a|psi|^2.                     (1.2)

These are precisely the old source and coefficients, not replacements.
For completeness their construction is reproduced here. The image
(I-P_a)E is finite dimensional and closed, so a minimizer exists. On
a nonzero inner-wall patch, the actual conormal phase cannot be locally
constant by ccec. A smaller phase-submersion box therefore has coordinates
(theta,y,n), with a>0 for n>0. If a smooth shell Helmholtz field equals a
measurable phase function there, Fubini and averaging over a smaller
(y,n) rectangle give a smooth representative of that circle function.
For e in E the zero wall value makes that representative zero on an
interval. Analytic continuation gives e=0 on the connected shell.
The shell is connected by the first-exit path in G_- to its connected
outer collar. Thus E intersects the phase subspace only at zero and
the minimizer in (1.2) is unique.

If delta_a=0, the same box shows that g=p-e_a has modulus one on an
open set, hence everywhere by real analyticity. Write g=exp(i zeta)
locally. Lg=0 gives Delta zeta=0 and |grad zeta|^2=k^2; differentiating
the latter gives |Hess zeta|^2=0. Thus g=c exp(i xi.x), |c|=1, |xi|=k,
on the connected shell. Its trace p on the whole connected compact
outer wall forces xi=kd and c=1: otherwise that entire wall lies in
one affine plane, impossible for a compact embedded surface. Hence
e_a=0 and p is a phase function of U in the box. Differentiation makes
J_U parallel to d there and then throughout the connected own exterior.
For points td+y with y perpendicular to d and |y| large, the outgoing
condition makes U/p uniformly close to 1. Its principal phase is
constant in y and tends to zero as |y| tends to infinity. Analyticity
then makes U/p real on the whole exterior. Its demodulated equation
gives Delta(U/p)=0 and partial_d(U/p)=0. Forward rays in a high half-space
force U/p=1, contradicting the nonempty zero inner wall. Therefore

 delta_a^2>0, F_a(E)=0, P_a psi=0, F_a(p)=delta_a^2,
 F_a(w)=int_Omega a psi conjugate(w).                     (1.3)

All E coefficients remain. For a complete real basis e_1,...,e_m,
write z_j=(I-P_a)e_j, G_ij=int a z_i z_j and
b_i=int a (I-P_a)p z_i. Then G is positive definite and
e_a=sum_j (G^-1 b)_j e_j. Since g is bounded, conditional expectation
makes phi and psi bounded. These statements are internal to this
whole author proof; no prior unverified draft is a predecessor.

## 2. Weak source space and the literal particular Green moment

The following elementary use of accepted (1.1) is also the weak-trace
interface exposed in MAIN09; it is reconstructed, not adopted as a fact.
For a smooth compactly supported w,

 int |w|^2 dnu=-2 Re int conjugate(w)grad rho_ext.grad w
                                      +k^2 int rho_ext|w|^2
 <=C ||w||_H1(R3)^2.                                    (2.1)

Positivity gives the same bound for a dx and sigma. Completion from
smooth functions defines their H1 traces. The a trace agrees with the
Lebesgue value by an a.e.-convergent subsequence; on each smooth wall
or regular sheet it agrees with the usual surface trace. The remaining
nodal and critical sets have zero sigma mass by the accepted theorem.
Use a finite-chart H1 extension from the closed smooth shell, followed
by a compact cutoff. No PDE is extended through either material.
Cauchy--Schwarz now proves

 |F_a(w)|<=delta_a (int a|w|^2)^(1/2)<=C delta_a ||w||_H1.

The zero-extended f is a compact H^-1 source. Define the ACTUAL response

 v=R_-f=Phi_k*f-K_-(Tr_-(Phi_k*f)),
 Phi_k(x)=exp(ik|x|)/(4pi|x|), LPhi_k=-delta_0.            (2.2)

It is locally H1, outgoing, solves Lv=-f and has zero complete inner
trace. The local H1 estimate for the free potential follows by cutting
off its fundamental kernel: its Fourier multiplier has order -2 at high
frequency, and the compact-frequency part is bounded. The accepted
exterior trace inverse supplies the second term. In particular this
is not the resonant zero-wall shell inverse.

There is also a useful literal pointwise interface for the OLD source.
The actual amplitude ball bound from a47 proof (9.5) is

 nu(B_h(x))<=C h^2, 0<h<=1.                              (2.3)

It follows directly by testing Lrho_ext against a nonnegative ball
cutoff and using its bounded weak gradient. Since |f|dx<=||psi||_infty nu,
dyadic summation gives

 int_(|x-y|<h) |x-y|^-1 |f(y)|dy<=C||psi||_infty h.       (2.4)

For two points distance h apart, split their potential difference into
the union of their 3h-balls and dyadic annuli outside. The near part
uses (2.4). On each far annulus the derivative bound
|grad Phi_k|<=C(r^-2+r^-1) and (2.3) give O(h); there are O(1+|log h|)
such annuli in the fixed compact source region. Thus the free potential
has modulus C||psi||_infty h(1+|log h|).

On any compact set K in G_- the Green correction is smooth in the
target variable. Its bound remains uniform for source y near Gamma_-:
use Green symmetry and solve with smooth pole data whose pole is in K,
which has positive distance from Gamma_-. The accepted smooth-boundary
estimates then bound that correction and its target derivatives.
Consequently v has a continuous representative throughout G_-, with
this logarithmic Lipschitz modulus on compact sets. In particular on
the COMPLETE outer wall, including r=0,

 t(z)=T_a(z)=int_Omega G_-(z,y)a(y)psi(y)dy
            =F_a(conjugate(G_-(z,.)))                    (2.5)

is a literal absolutely convergent kernel integral. The last notation
means that literal integral, not H^-1 testing by a pole kernel in H1.
The distributional potential in (2.2) and this continuous function
coincide by the same cutoff construction and outgoing uniqueness.
No C1 regularity of v at every nodal stratum is claimed.

This regularity does not make the moment small. It does allow the exact
implication

 C_out:=int_Gamma+ |r||t|^2=0  ==> t=0 on Gamma_+
                                    ==> v=0 in G_+.     (2.6)

Indeed t vanishes on each noncritical patch by continuity and the
positive weight there; ccec makes {r!=0} dense. Exterior uniqueness
then gives the second implication. No almost-everywhere nonvanishing
theorem for r is additionally assumed.

## 3. Full resonant and physical source compatibility

Use the linear-first form

 Q(v,w)=int_Omega(grad v.grad conjugate(w)-k^2 v conjugate(w)).

Write q_v=partial_nu- v, r_v=partial_nu+ v in the weak normal sense.
The actual equation and complete wall traces give, for all w in H1,

 Q(v,w)-F_a(w)=<r_v,Tr_+w>-<q_v,Tr_-w>,
 r_v=Lambda_+^out t,
 int_Gamma+ t conjugate(r_e)=0 for EVERY e in E.          (3.1)

The last equality follows by testing with e, retaining its full
outer conormal r_e. It includes both int t r=0 and int t conjugate(r)=0.
It is not a zero-trace assertion.

Let (e_j,lambda_j) be the COMPLETE real Dirichlet Laplace eigenbasis,
including every eigenvalue below k^2 and every multiplicity at k^2.
With f_j=F_a(e_j),

 w_0=sum_(lambda_j!=k^2) f_j/(lambda_j-k^2)e_j             (3.2)

converges in H1_0. For an H1 lift ell of traces (0,t), (3.1) is its
full resonant compatibility. If R_D denotes inversion of Q only on
the entire E-orthogonal complement, set

 z_t=ell-R_D[Q(ell,.)]-Pi_E ell,
 v=w_0+z_t+e_v, e_v in E,
 r_w0+r_zt+r_ev=Lambda_+^out t,
 q_v=q_w0+q_zt+q_ev.                                    (3.3)

Every e_v coefficient is retained; it is selected by the actual
outgoing matching. No term in this decomposition is silently set to
zero at an interior nodal set of U.

Let A denote v's FF4 far field and gamma=k/(16pi^2). The complete
original-plane and radiation rows are

 <q_v,p>_-=delta_a^2-A(d),
 A(d)=int_Gamma+ conjugate(p)[-ik(d.nu_+)t-r_v],
 -Im F_a(v)=gamma||A||_L2(S2)^2.                        (3.4)

For the first formula extend v by zero in D_-. Its distributional
source is -f+q_v delta_Gamma-, so
v=Phi_k*f-S_-q_v. The far coefficient at d is F_a(p)-<q_v,p>_-.
The exterior Green representation on Gamma_+ proves the second
formula, and the outgoing energy flux proves the third. Thus both
complete original walls and all radiation are explicit. Even if a
new estimate proved C_out=0, an opposite bound for this same positive
inner return delta_a^2 would still be required to exclude N by this route.

## 4. Insert the actual trace in the full real-control adjoint

For lambda in L2(Gamma_+;C), let

 Z_lambda(x)=int_Gamma+ G_-(x,y)conjugate(lambda(y))dS_y,
 z_lambda=Tr_+Z_lambda,
 s_in=partial_nu+ Z_lambda|Omega,
 s_out=partial_nu+ Z_lambda|G_+.

Accepted ccec gives the COMPLETE real adjoint

 B*lambda=(-Re(q partial_nu- Z_lambda),
                                      Re(r conjugate(lambda))),
 s_out-s_in=-conjugate(lambda).                         (4.1)

Both v and Z_lambda have zero inner trace. Bilinear Green in the
shell, then in the outer exterior, gives

 int f Z_lambda=int_Gamma+ [t s_in-z_lambda r_v],
 int_Gamma+ [t s_out-z_lambda r_v]=0,
 int f Z_lambda=int_Gamma+ t conjugate(lambda).          (4.2)

The first line retains the complete inner row
int_Gamma-[-Z_lambda q_v+v partial_nu- Z_lambda]=0;
its derivatives need not vanish. The second line includes the full
outgoing/outgoing far-sphere limit, which is zero in this BILINEAR
pairing. Formula (2.5), Green symmetry and absolute-integral approximation
give the same last line by direct reciprocity.

For lambda=|r|t this reads

 C_out=Re int f Z_(|r|t).                               (4.3)

It is exactly the trace operator followed by its real adjoint; (4.2)
is its factorization, not a smaller estimate. The second adjoint
component is |r|Re(r conjugate(t)), generally present. The canonical
normal equations (1.3) do not assert either component of (4.1) is zero.

For the whole phase decomposition define s,c on {r!=0} by
s=Im(conjugate(r)t)/|r| and c=Re(conjugate(r)t)/|r|, assigning zero on
{r=0}. The multipliers lambda_perp=i r s and lambda_parallel=r c are
in L2, sum to |r|t, and give respectively the nonnegative costs

 C_perp=int |r|s^2, C_parallel=int |r|c^2,
 C_out=C_perp+C_parallel.                              (4.4)

Only lambda_perp automatically has zero SECOND adjoint component.
The first one is -Im(q partial_nu- W_s), where
W_s=int G_- s conjugate(r). Its value has not been shown to vanish.
The full lambda formulation (4.1) remains the criterion at critical
zeros. Regularized s_e=Im(conjugate(r)t)/sqrt(|r|^2+e^2) and c_e give
the same limits without an unpaid quotient domain. Normal equations
supply only int |r|s=int |r|c=0, through the constant h mode.

The accepted adjoint radiation identity is
gamma||FF4(Z_lambda)||^2=Im int lambda z_lambda. This is not the
pairing in (4.3); no sign for C_out follows by identifying them.

The following complete spatial implementation deliberately goes beyond
(4.2). It uses W_1=conjugate(U)_ext and tests whether the actual source
pairing can become smaller by concentrating an extension at the outer
wall. Its full calculation follows; no result is imported from a
separate unverified proof.

# The thin-collar adjoint test retains its whole surface source

AUTHOR_UNVERIFIED, N round03. This is an internal part of the whole
original-source comparison, not a fact-graph result. Inputs: accepted
ccec61f8b1a236b2, a47c11bc04d476f2, 2abf707933a28273, at the scopes
declared in the developing derivation. No new geometry is introduced:
the collar below is a test-support region inside the original shell.

## Objects and conventions

Keep the fixed original nested matching pair and notation in
FIRST_FORMULA.md. The source is f=a psi_a and v=R_-f, with Lv=-f,
Tr_-v=0, t=Tr_+v. The canonical residual psi_a is bounded. The Green
operator has normalization LR_-s=-s. For real h on the complete outer
wall put W_h=R_-(h conjugate(r) delta_Gamma+). Thus accepted ccec says
W_1=conjugate(U) in the shell and zero outside the outer wall.

Choose the fixed inward Fermi coordinate x=y-n nu_+(y), with y on the
ENTIRE Gamma_+ and 0<=n<n0. This collar is disjoint from Gamma_-.
Write J(y,n) for its positive volume Jacobian and grad_n,Delta_n for
the induced surface gradient and Laplacian at distance n. Here
J(y,0)=1. Since U vanishes on the original outer wall,

 U(y,n)=n Q(y,n),  Q(y,0)=-r(y),
 Q(y,n)=int_0^1 partial_n U(y,sn) ds.                     (1)

Q is smooth on the complete closed collar, INCLUDING r=0. In ordinary
Euclidean derivatives,

 J_U=Im(conjugate(U)grad U)=n^2 Im(conjugate(Q)grad Q),
 mu=rho a=|J_U|^2/rho^2
     =n^2 |Im(conjugate(Q)grad Q)|^2/|Q|^2
     <=n^2|grad Q|^2.                                   (2)

At Q=0 the quotient is assigned zero. Thus mu<=C n^2 globally in the
collar. This uses no lower bound on |r|, phase chart or regular-zero
hypothesis. In particular |f conjugate(U)|=mu|psi_a|<=C n^2.

Fix a smooth real h on Gamma_+ and a real smooth cutoff chi on [0,infinity),
chi(0)=1, chi=0 on [1,infinity), with all derivatives zero at 1.
For 0<delta<n0 set H_delta(y,n)=h(y)chi(n/delta) in the collar and zero
deeper in the shell. Set M_delta=H_delta conjugate(U) in Omega, extended
by zero into G_+. It has zero inner trace and belongs to H1 locally in G_-.

## The entire commutator and both-wall conditions

Define the VOLUME distribution, extended by zero from Omega,

 c_delta=2 grad H_delta.grad conjugate(U)
                              +(Delta H_delta)conjugate(U). (3)

For fixed smooth h,delta it is an ordinary smooth collar function.
Its exact Fermi-coordinate formula, without suppressing curvature or
tangential derivatives, is

 c_delta=2 h chi'/delta partial_n conjugate(U)
       +2 chi grad_n h.grad_n conjugate(U)
       +conjugate(U)[h chi''/delta^2
                 +h chi'/delta partial_n log J+chi Delta_n h]. (4)

Every chi and its derivative is evaluated at n/delta. The distance
surfaces and J are the actual original-wall geometry. The normal jump
of M_delta across Gamma_+ is -h conjugate(r), because its inside
nu_+ derivative is h conjugate(r) and its outside derivative is zero.
Consequently, on G_- as a distribution,

 L M_delta=c_delta-h conjugate(r)delta_Gamma+,
 W_h=M_delta+R_-c_delta.                               (5)

This proves the outgoing identity by uniqueness, with both volume and
surface terms. At Gamma_- the product is identically zero in a full
neighborhood. At Gamma_+ it has zero trace. Therefore, for EVERY delta,

 Tr_+ R_-c_delta=Tr_+W_h,
 FF4(R_-c_delta)=FF4(W_h),
 partial_nu- R_-c_delta=partial_nu- W_h.                 (6)

The inner real-control adjoint for i r h is consequently

 B*(i r h)=(-Im(q partial_nu- R_-c_delta),0),            (7)

independent of delta. No equation in (7) is set equal to zero. The
parallel multiplier r h instead has the full second component |r|^2h.

## A small direct source pairing and its unsmall correction

Green reciprocity, or (5) paired with f and the actual equation Lv=-f,
gives the exact bilinear identity

 int_Omega f W_h
 =int_Omega H_delta f conjugate(U)+int_Omega c_delta v
 =int_Gamma+ h conjugate(r)t.                           (8)

The complete inner Green term is zero since v and W_h have zero inner
trace; their nonzero derivatives stay in (7). The outer term in (8)
is retained. The integration-by-parts version of its volume correction is

 int c_delta v
 =int grad H_delta.[v grad conjugate(U)-conjugate(U)grad v]. (9)

For smooth h all integrals are well defined for the actual H1 v.
The boundary term when integrating Delta H_delta is zero because U=0
on both walls. The vector in (9), call it K, obeys div K=f conjugate(U).
Thus (8) is exactly the full divergence identity for H_delta K.

Equation (2) gives the source-specific gain

 |int H_delta f conjugate(U)|
            <=C ||h||_infinity ||psi_a||_infinity delta^3. (10)

Nevertheless, the OTHER term is exactly

 int c_delta v=int_Gamma+ h conjugate(r)t
                                  -int H_delta f conjugate(U). (11)

It tends to the whole boundary return, with the O(delta^3) error in
(10). Consequently no estimate obtained by retaining only the small
direct term in (8) controls the actual Green trace. This does not
assert that the actual boundary return is nonzero: if it vanishes,
the formula retains that value too.

## Why small weighted extension energy does not pay the correction

The full weighted extension energy is

 int_Omega rho^2|grad H_delta|^2
 =int_Gamma+ int_0^delta n^2|Q|^2
       [h^2 chi'^2/delta^2+chi^2|grad_n h|^2]J dn dS.    (12)

It is O(delta); specifically its leading term is

 delta (int_0^1 s^2 chi'(s)^2 ds) int_Gamma+ |r|^2 h^2,

with O(delta^2)||h||_2^2+O(delta^3)||h||_H1^2 remainders for fixed h.
The same product differentiation gives ||M_delta||_H1=O(sqrt(delta)).
From the FIRST equation in (5), not from a discarded boundary term,

 c_delta -> h conjugate(r)delta_Gamma+
                  strongly in compactly supported H^-1(G_-). (13)

The norm of the difference is O(sqrt(delta)), with constants depending
on fixed h and the original geometry. In particular c_delta does NOT
tend to zero merely because (12) does. Its outgoing response converges
to W_h and has the exact unchanging traces in (6). All radiation remains.

## Insert the actual phase-compatible trace, with critical zeros retained

On {r!=0} define

 s=Im(conjugate(r)t)/|r|,  c=Re(conjugate(r)t)/|r|,

and assign s=c=0 on {r=0}. They are L2 and bounded whenever t is bounded;
no unweighted quotient by r is asserted. The FULL L2 multipliers are

 lambda_perp=i r s, lambda_parallel=r c,
 lambda_perp+lambda_parallel=|r|t.

Their real pairings with t are respectively

 C_perp=int |r|s^2, C_parallel=int |r|c^2,
 C_perp+C_parallel=int |r||t|^2.                         (14)

One can avoid a quotient at every intermediate stage by using
s_e=Im(conjugate(r)t)/sqrt(|r|^2+e^2), and the analogous c_e. For fixed
e, smooth approximation on the entire wall is allowed in L2. Formula
(8) passes to the actual h=s or c by boundedness of the separated
Green trace and of its source pairing. Equivalently, choose a diagonal
sequence of smooth bounded h_j and delta_j small enough for M_delta_j
to tend to zero in H1. Then (10)--(13) retain the full corresponding
surface density. No distribution at a critical zero has been discarded:
all B* statements use the full lambda, and this particular lambda is
zero where r=0 by its definition.

For h=s the imaginary part of (11) converges to C_perp; for h=c its
real part converges to C_parallel. The same current identity accounts
for both parts of the whole requested weighted outer norm. This is a
complete failure calculation for this localization test, followed in
the whole manuscript by the different finite spatial amplitude test.
## The original rho-weighted control form has the same unpaid boundary return

The preceding single-scale cutoff made the rho^2-weighted extension
energy small. The conditional-fiber calculation instead uses the
rho-weighted gradient energy. A logarithmic test pays that distinction
on the SAME actual collar; it is not a change of physical geometry.

Fix the collar width delta>0 and smooth real h on the complete outer
wall. Choose smooth Phi:R->[0,1], zero on (-infinity,0], one on
[1,infinity), with bounded derivative. For 0<epsilon<delta/8 put

 L_e=log(delta/epsilon),
 zeta_e(n)=Phi(log(delta/n)/L_e),
 H_e(y,n)=h(y)zeta_e(n),

with zeta_e=1 at n=0 and for n<=epsilon, and zero for n>=delta.
All transition derivatives are included; zeta_e is smooth at both
ends because Phi is constant on the neighboring intervals. One has

 |zeta_e'|<=C/(n L_e) on epsilon<n<delta,
 |zeta_e|<=min(1,C log(delta/n)/L_e).

Since rho=n|Q|<=C n on this WHOLE collar, including critical r zeros,
the exact normal/tangential decomposition gives

 int rho|grad H_e|^2
 <=C||h||_2^2/L_e
      +C||h||_H1^2(epsilon^2+delta^2/L_e^2) ->0,          (15)
 int a|H_e|^2 ->0.                                      (16)

The second limit is dominated convergence using the accepted finite
measure a dx; no pointwise bound on a at critical wall points is used.
The elementary integrals behind (15) are
int_e^delta n^-1 dn=L_e and
int_0^delta n log(delta/n)^2 dn=delta^2/4.

Set M_e=H_e conjugate(U)_ext and
c_e=[L,H_e]conjugate(U), extended by zero as before. Product
differentiation gives

 ||M_e||_H1^2<=C_h(epsilon+delta/L_e^2) ->0,
 c_e=L M_e+h conjugate(r)delta_Gamma+
             ->h conjugate(r)delta_Gamma+ in H^-1.       (17)

Here int_0^delta log(delta/n)^2dn=2delta and
int_e^delta n^2|zeta_e'|^2dn<=Cdelta/L_e^2; tangential
product terms have still higher powers of n. The complete Fermi
formula (4) applies with h chi'/delta replaced by h zeta_e' and
h chi''/delta^2 by h zeta_e''. Thus no curvature term, transition
layer, or cross derivative has been suppressed in (17).

The ACTUAL source also obeys the stronger small direct-pairing estimate

 |int H_e f conjugate(U)|
       <=C_h||psi_a||_infinity(epsilon^3+delta^3/L_e) ->0, (18)

using mu<=C n^2 from (2) and
int_0^delta n^2 log(delta/n)dn=delta^3/9. Nevertheless,

 int c_e v=int_Gamma+ h conjugate(r)t-int H_e f conjugate(U),
 Tr_+R_-c_e=Tr_+W_h,
 FF4(R_-c_e)=FF4(W_h),
 partial_nu- R_-c_e=partial_nu- W_h.                    (19)

These are exact before the limit. Smallness in BOTH weighted control
forms therefore leaves the same full surface correction.

This identifies a precise source-specific continuity criterion, not
a new estimate. For smooth real H on the closed shell, vanishing near
the inner wall, define

 N_rho(H)^2=int a|H|^2+int rho|grad H|^2,
 K=v grad conjugate(U)-conjugate(U)grad v,
 L_f(H)=int H f conjugate(U)+int grad H.K.

The full divergence identity is

 L_f(H)=int_Gamma+ (Tr_+H) conjugate(r)t.                 (20)

It follows that the following statements are equivalent for this
PARTICULAR canonical response:

 (i) There exists a finite C_f such that
     |L_f(H)|<=C_f N_rho(H) for every such smooth real H.
 (ii) conjugate(r)t=0 as a distribution on the whole outer wall.
 (iii) t=0 on Gamma_+ and v=0 in G_+.

To prove (i)->(ii), insert H_e for every smooth real h; (15)--(16)
make its norm tend to zero, whereas (20) has the same fixed boundary
pairing for all e. Real tests annihilate both real and imaginary parts
of the complex density. The implication (ii)->(iii) uses the proved
continuity of the original moment and the dense nonzero set of r.
The reverse implication makes L_f identically zero. Thus a proposed
weighted-control continuity bound is already equivalent to the
nonradiation assertion it was meant to prove. No such bound is being
assumed here. The direct source term alone DOES obey

 |int H f conjugate(U)|
 <=(int a rho^2|psi_a|^2)^(1/2)(int a|H|^2)^(1/2),

so the entire unpaid continuity resides in its explicitly computed
commutator/current term. This pinpoints the source-specific missing
estimate, rather than requesting a universal Green invariant space.

For the ACTUAL real functions h=s,c in (14), use smooth bounded L2
approximants and a diagonal epsilon sequence in (15)--(18). The
imaginary return for s tends to C_perp and the real return for c to
C_parallel. Hence a continuity estimate only for these two actual
test sequences would already force the whole C_out to vanish.
No smooth divisibility at critical r zeros is inserted.

There is an exact local cost check on a compact noncritical outer
patch Sigma. Here a=O(n), so the original f=a psi_a is bounded in a
full neighborhood of that wall patch, after extension by zero into
G_+. The potential of a bounded source has continuous first derivatives:
the derivative kernel O(|x-y|^-2) is locally integrable, and its
near/far difference estimate gives continuity. Subtracting that local
potential leaves a homogeneous smooth field. Thus v is C1 there.
At the actual wall,

 K=t conjugate(r)nu_++O(n), rho=n|r|+O(n^2).

Consequently on the fixed normal patch epsilon<n<delta,

 int |K|^2/rho
       =log(delta/epsilon) int_Sigma |r||t|^2+O(1),
 int |Im K|^2/rho
       =log(delta/epsilon) int_Sigma |r|s^2+O(1),
 int |Re K|^2/rho
       =log(delta/epsilon) int_Sigma |r|c^2+O(1).         (21)

The complete surface Jacobian is included in the O(1) remainder.
These are conditional coefficient identities for the actual trace,
not assertions that any coefficient is nonzero. The inner wall has
zero current boundary trace because both v and U have zero trace.
All other interior and critical strata remain in the exact whole-shell
identities; (21) makes no claim of a global regular-stratum exhaustion.
It explains why Cauchy--Schwarz against a presumed finite
int|K|^2/rho would silently spend the desired outer nonradiation.

## 6. A different finite spatial test: the full amplitude-weighted cost

Return to the same f=a psi and v=R_-f. Define the continuous H1 form

 S_rho(v,w)=int[2rho grad v.grad conjugate(w)
                                      -(k^2rho+a)v conjugate(w)].

All its terms are finite by (2.1), bounded rho, and H1 regularity.
For two actual H1 fields Lv=-f and Lw=-g, with f,g of the source class
used here, the polarized amplitude identity is

 S_rho(v,w)=int conjugate(w)v d sigma
          +int rho[f conjugate(w)+v conjugate(g)].       (6.1)

For smooth fields this is L(v conjugate(w)) paired with rho_ext.
For H1 fields it follows without a product regularity assumption:
polarize (2.1), and test each weak equation by rho times the other
field, which has zero trace on BOTH physical walls. Multiplication
by the Lipschitz rho is bounded on H1; (2.1) pays the literal source
products. Approximation then gives (6.1). In the self-pairing, g=f,
the complete inner sigma term is |q||Tr_-v|^2=0, hence

 C_out+B_R(v)=S_rho(v,v)-2 Re F_a(rho v),
 B_R(v)=2 int_R |a_R||Tr_R v|^2.                         (6.2)

This is finite and includes the entire regular-sheet cost, even when
R is empty. Every other stratum remains in the volume terms. It assumes
no form-domain entrance of v/rho and no vanishing of t. Its exact first
unpaid reverse estimate is

 S_rho(v,v)-2 Re F_a(rho v)<=B_R(v),                     (6.3)

or a genuinely independent upper bound tending to that right side.
By (6.2), (6.3) is equivalent to C_out=0 for this particular source.
Merely calling S_rho or a complement positive gives the wrong direction.

There is a concrete elementary check on any universal sign inference:
inside a fixed ball in the ORIGINAL nonzero set {rho>0}, take a smooth
compactly supported real chi and w_N=chi exp(iN xi.x), |xi|=1. Then

 S_rho(w_N,w_N)=2N^2 int rho chi^2+O(1)>0

for large N. This tests only the quadratic-form claim S_rho<=0; these
functions are not asserted to be canonical responses or new physical
fields. It does not refute (6.3) for the actual source.

The full spectral decomposition does not remove the unsigned terms.
For finite Dirichlet spectral sums w=sum c_i e_i, put
M_ij=int rho e_i e_j and H_ij=2 int_R |a_R|e_i e_j. Direct integration
using (1.1), with both zero wall traces, gives

 S_rho(e_i,e_j)=(lambda_i+lambda_j-2k^2)M_ij+H_ij.       (6.4)

For w=w_0 from (3.2), interpreted by convergence of the entire partial
sums in H1,

 S_rho(w_0,w_0)
 =sum_ij (lambda_i+lambda_j-2k^2)M_ij c_i conjugate(c_j)
                                      +B_R(w_0),
 2 Re F_a(rho w_0)
 =sum_ij (lambda_i+lambda_j-2k^2)M_ij c_i conjugate(c_j). (6.5)

No absolute double-series assertion is needed; these are the limits
of the stated finite spectral sums. All lambda_i<k^2 remain and the
matrix M is generally not diagonal. Write z=z_t+e_v, with EVERY
resonant coefficient from (3.3). Since Lz=0, (6.1) gives

 S_rho(w_0,z)=int w_0 conjugate(z)d sigma+F_a(rho z),
 S_rho(z,z)=int |z|^2 d sigma.                          (6.6)

Equations (6.5)--(6.6) recover exactly (6.2). In particular F_a(E)=0
does not imply F_a(rho E)=0. The surviving resonant and lift terms
cannot be discarded to assign a favorable sign to the complementary
sum. This checks the whole spatial test, rather than only its top
positive term.

## 7. Conditional phase analysis of the ACTUAL response

This section works with v itself, not v/rho. It computes its radial
and phase cross terms and its actual two-wall conditions. It does not
reuse the old homogeneous-g energy identity as a new independent row.

Define the phase-lifted finite measure sigma_hat as follows. Over a
regular sheet point put mass |a_R| at each of alpha_R and alpha_R+pi;
over an inner wall point put mass |q| at alpha_-; over an outer wall
point put mass |r| at alpha_+. The physical point is retained as well
as the circle coordinate. Thus its projection to physical space is
exactly sigma. For an H1 physical field w let

 W_w=phase pushforward of (Tr w) sigma_hat,
 B(w)=int |Tr w|^2 d sigma_hat,
 M=theta_*(rho dx), W=phase pushforward of sigma_hat.

The trace bound (2.1) makes W_w a finite complex measure. For a
circle function h and physical w, the notation w-h means its actual
value off Z and its TWO separate sheet traces in this lifted measure.
No phase at a critical zero of zero weight is prescribed.

The full phase-composition law, reconstructed from (1.1), is

 L(rho h(theta))_ext=a(h+h'')(theta)dx+sigma_hat[h],       (7.1)

for smooth periodic h, where the last term means the physical measure
with the specified sheet and two-wall values of h. The map
z -> |z|h(arg z) is Lipschitz, with gradient bounded by C_h|grad U|.
Its regular-sheet jumps give the two terms stated above. The same
small-ball and small-gradient-wall cutoff proof used in a47 removes
the other strata: no additional distribution is asserted there. Thus
(7.1) holds globally and in H^-1. Its pairings with H1 fields extend
by (2.1), so no C1 hypothesis on this v is needed.

Let theta_*(a dx)=m(t)dt. To prove this density and its regularity,
first regard it as a measure and test (7.1) by 1. It obeys

 m''+m=k^2 M-W.                                         (7.2)

The Fourier coefficients away from +/-1 are O(n^-2), since the right
side is a finite measure. The entire measure therefore has a
continuous density. Its second derivative is a finite measure, so
m is Lipschitz and m' is BV. The two first coefficients are retained,
not inverted or set to zero.

Current conservation div J_U=0, tested by a phase function with a
cutoff zero at rho<epsilon, gives

 theta_*(mu dx)=kappa dt,
 kappa=(2pi)^-1 int mu>0,
 m>=kappa/||rho||_infinity>0.                            (7.3)

The cutoff error is bounded by C int_(0<rho<2epsilon)|grad U|^2 and
tends to zero. The full walls have J_U=0. Thus no boundary current
is omitted. Equation (7.3) uses the strictly positive phase energy
in (1.1), not a presumed nonzero period at a newly chosen locus.

Now define the response moment n initially as theta_*(a v dx), and
C=theta_*(rho f dx). Its complete weak Green row is

 n''+n=-C-W_v,
 C=c(t)dt, c=kappa P_mu psi in L_infinity(S1).           (7.4)

Indeed test Lv=-f by rho h(theta), which vanishes on both walls,
and use (7.1) for the other Green row. The inner term of W_v is zero
because Tr_-v=0, while its outer term is |r|t at phase alpha_+;
both regular-sheet phases remain. Fourier inversion as for (7.2)
gives n Lipschitz with BV derivative. Therefore

 h=P_a v=n/m is Lipschitz, h' is BV,
 eta=v-h(theta), P_a eta=0.                             (7.5)

This regularity of P_a v is a statement about the admitted response
projection. It says nothing about the domain of v/rho. The exact
coefficient equation is

 (m^2 h')'=-m[C+W_v-h W+k^2 h M].                       (7.6)

All products with measures use continuous circle representatives.
The unknown actual outer trace occurs in W_v; (7.6) cannot be used
as an estimate independent of that trace.

## 8. Every radial/phase cross term, including the source and walls

All the following finite quantities refer to v and h from (7.5):

 E_eta=int rho|grad eta|^2 off Z,
 T_h=int m|h'|^2,
 A_eta=int a|eta|^2,
 M_eta=int rho|eta|^2,
 G_eta,h=int rho eta conjugate(h(theta)),
 C_eta,h=int rho grad eta.beta conjugate(h'(theta)),
 F_eta=int rho f conjugate(eta),
 B_eta=int |Tr v-h|^2 d sigma_hat.                      (8.1)

The off-Z gradients include the ordinary derivative of h(theta).
Their weighted energies are finite because h' is bounded and
int a<infinity. Ordinary spatial H1 regularity of h(theta) is neither
needed nor asserted. In particular the distinct sheet values stay in
B_eta. Its physical-wall pieces are exactly

 int_Gamma- |q||h(alpha_-)|^2
       +int_Gamma+ |r||t-h(alpha_+)|^2.                  (8.2)

These are the actual inner condition eta=-h(alpha_-), and actual
outer condition eta=t-h(alpha_+). Setting eta=0 at either wall would
change the test. On a sheet the two residual values are
Tr_R v-h(alpha_R) and Tr_R v-h(alpha_R+pi).

For smooth h_j converging to h by circle mollification, define
eta_j=v-h_j(theta). Then

 R_j=int a eta_j conjugate(h_j''(theta))
     =int m(h-h_j)conjugate(h_j'')dt ->0.                (8.3)

The bound is ||m||_infinity ||h-h_j||_infinity TV(h'). This pays
the entire BV angular second derivative, including its singular part.
All volume energies converge since m is bounded and h_j' converges
in L2; all lifted sheet/wall terms converge by uniform convergence.

Expanding B_eta and inserting (7.2), (7.4), then using (8.3), gives

 2T_h=B(v)-B_eta+int m|h|^2+k^2 int rho|h(theta)|^2
                                      +2 Re F_a(rho h(theta)). (8.4)

For clarity, the algebra before the limit is
B(eta_j)=B(v)-2 Re int conjugate(h_j)dW_v+int|h_j|^2dW.
Replace W_v by -n-n''-C and W by k^2M-m-m'', and integrate twice on
the circle. The derivative terms are -2 int m|h_j'|^2+2 Re R_j.
This establishes the displayed signs and retains every wall measure.

Expand the finite spatial identity (6.2):
E(v)=E_eta+T_h+2 Re C_eta,h,
int a|v|^2=A_eta+int m|h|^2,
int rho|v|^2=M_eta+int rho|h|^2+2 Re G_eta,h.
Subtract (8.4). The COMPLETE response-residual identity is

 2E_eta+4 Re C_eta,h
 =A_eta+B_eta+k^2 M_eta+2k^2 Re G_eta,h+2 Re F_eta.       (8.5)

This is the actual forced analogue of a phase-fiber Dirichlet identity.
In particular its forcing has NOT been set to zero by P_a psi=0:

 F_eta=int mu psi conjugate(eta),
 |F_eta|<=(int mu|psi|^2)^(1/2)(int mu|eta|^2)^(1/2).    (8.6)

The first factor is strictly positive for this source and is at most
||rho||_infinity^(1/2) delta_a. It has no small parameter. Similarly
G_eta,h need not vanish, because P_a eta=0 concerns a dx, not rho dx.

The gradient cross term is equally explicit. On complete regular
phase fibers Sigma_t, with dmu_t=rho|beta|dH2, put

 H_v(t)=int_Sigma_t rho (beta/|beta|).grad v dH2,
 D_v(t)=H_v(t)-m(t)h'(t).

Local coarea charts and exhaustion, followed by Cauchy--Schwarz, give

 int |H_v|^2/m <=int rho|grad v|^2,
 C_eta,h=int D_v conjugate(h')dt.                       (8.7)

At beta=0 use D_theta w=0 and define grad_perp w=grad w; otherwise
D_theta w=beta.grad w/|beta|^2 and
grad_perp w=grad w-beta D_theta w. There is an exact conditional
variance decomposition, with no assumed gap:

 E_eta=int |D_v|^2/m
       +int a|D_theta eta-D_v(theta)/m(theta)|^2
       +int rho|grad_perp v|^2.                         (8.8)

Indeed P_a(D_theta eta)=D_v/m by the definition of H_v. Orthogonal
variance decomposition in each complete fiber gives the first two
terms; pointwise normal/tangential orthogonality gives the third.
Thus all gradient cross terms in (8.5) are accounted for. Completing
the square in D_v and h' returns (8.4) and (6.2), not a new upper bound.

There is also an exact weak radial interpretation without an unpaid
singular integral. Define the circle distribution b_v by

 <b_v,chi>=int rho beta.grad v chi(theta)+int a v chi'(theta).

Both integrals are finite: rho beta is bounded and a v is integrable.
Then b_v=H_v-n', b_1=-m', and

 D_v=b_v-h b_1.                                         (8.9)

On any off-nodal submersion chart, integration by parts identifies b_v
with the pushforward of v beta.grad rho. Equation (8.9) is its complete
weak radial covariance, defined on the WHOLE shell by the two finite
integrals. No unproved absolute integrability of that singular density,
no deleted critical distribution and no zero cross term is presumed.
The coefficient is tied to the original source through

 C_eta,h=int rho beta.[grad R_-(a psi)-h'(theta)beta]
                                                conjugate(h'(theta)). (8.10)

Every object in this formula comes from U=p-S_-q and the actual
outgoing response. It is not an independent free density or an
unspecified correction. Its elementary bound
|C_eta,h|<=sqrt(E_eta T_h) is finite, but has no strict absorption
coefficient and no favorable sign for (6.3).

## 9. Conditional-fiber estimate attempt and the exact unpaid input

One possible next estimate would bound the complete weak covariance
D_v and the two radial terms in (8.5) by a strictly smaller part of
the full transverse/conditional energy in (8.8), while preserving
(8.2) and the actual source factor in (8.6). Neither P_a eta=0 nor
F_a(E)=0 provides such a bound. Fiber averaging alone controls variance
only after a genuine fiber Poincare/coercivity premise; no such premise
has been proved for these actual phase fibers, which need not form a
regular fibration and may have disconnected components and critical loci.
In particular zero average on the WHOLE fiber is not automatically
zero average on each component. No spectral gap is assumed here.

The exact external comparison inspected was Legoll--Lelievre,
*Effective dynamics using conditional expectations*, arXiv:0906.4865v1
(the current listed arXiv version), Proposition 3.1 and its proof,
with Lemmas 2.2 and 3.2 and definitions (9)--(13). Its conditional
measures live on levels of a smooth real reaction coordinate with a
gradient bounded above and away from zero. Its error bound additionally
assumes a uniform logarithmic Sobolev constant on those measures and
bounded tangential coupling. The proof explicitly spends these premises
to control the conditional covariance. Our circle-valued singular
phase, a-weight, nodal strata and unknown fiber coercivity have not
been shown to satisfy them. No theorem from that paper is imported
into this proof. The direct calculations (7)--(8) above replace, rather
than assume, the derivative-commutation step for the actual field.

Two precise attempted implications have therefore failed to close:

* The actual trace inserted into B* does not become an annihilator by
  the canonical normal equations. Its full factorization is (4.2),
  and the two tested real components are both retained in (4.4).
* Small extension energy and the O(delta^3) source pairing in the
  collar do not make the commutator small. Equations (5)--(13) of the
  included collar calculation identify its exact surviving surface
  source and outgoing correction, for this particular trace test.

The second spatial amplitude/conditional-fiber test remains an honest
candidate mechanism, but its first missing inequality is (6.3), with
all terms explicitly given by (6.2), (8.1)--(8.10). The source-specific
claim (6.3) has not been refuted; no actual violating trace was built.
The elementary high-frequency test only refutes the generic sign
shortcut specified after (6.3). No physical counterpair, extra measured
incident column, material continuation or geometry modification occurs.

## 10. Exact comparison with the bounded source, if one uses it

The preceding tests use only the original a-source. To prevent an
implicit substitution in any downstream estimate, define P_mu and
e_mu by the corresponding full-E least-square problem in L2(mu dx),
and put phi_mu=P_mu(p-e_mu), psi_mu=p-e_mu-phi_mu(theta),
f_mu=mu psi_mu. Direct subtraction, with the original (1.2) unchanged,
gives

 xi=(e_a-e_mu)+(phi-phi_mu)(theta),
 f_mu=rho f_a+mu xi,
 R_-f_mu=R_-(rho f_a)+R_-(mu xi).                        (10.1)

This is the only conversion used if bounded-source regularity is
desired. It does not identify v_a with v_mu, or their outer traces.
Alternatively let M_a=rho_ext v_a on G_-. Product differentiation
using (1.1), interpreted by (2.1), gives the combined H^-1 distribution

 C_a=L M_a+rho f_a
  =[2grad rho.grad v_a+(a-k^2rho)v_a]dx
     +2|a_R|Tr_R v_a H2|R+|r|t_a dS_Gamma+,
 v_mu=M_a+R_-(C_a+mu xi).                               (10.2)

The inner term is |q|Tr_-v_a=0, explicitly evaluated. The whole outer
term |r|t_a is precisely one of the costs under study; it cannot be
removed in a supposed small correction. In this distributional form,
C_a=div(v_a grad rho_ext)+grad rho_ext.grad v_a, which is H^-1.
Individual summands need not be assigned stronger separate regularity.
Thus any estimate transferred from the bounded source must pay (10.1)
or (10.2) in full. No new source is introduced into (4)--(9).

## 11. Physical consumer and scope

The original joint q/r source relation yields the exact compact W_1
and the full source compatibility in (3). Inserting the PARTICULAR
trace in the real adjoint yields (4.2)--(4.4), then the complete collar
commutator calculation. The different amplitude test yields (6.2),
with the source-specific fiber expansion (8.5)--(8.10). The small
collar source term and the improved literal regularity in (2.5) are
valid author-level information; neither bounds C_out by zero or a
smaller independently controlled quantity.

The physical next arrow is still a proof of (6.3), or another actual
q/r estimate implying C_out=0. If paid, (2.6) gives nonradiation on
the complete outer exterior, including critical r zeros. Formula (3.4)
then retains the positive inner-plane return delta_a^2; an opposite
return estimate would still be needed for N exclusion by this source.
General N, general X, general CB and SC remain separately OPEN.

This whole argument is an author derivation, not a collection of new
fact-graph building blocks. The only accepted inputs are the three
specified existing facts. Every new internal transition remains inside
this one unverified object until main authorizes a complete review.
