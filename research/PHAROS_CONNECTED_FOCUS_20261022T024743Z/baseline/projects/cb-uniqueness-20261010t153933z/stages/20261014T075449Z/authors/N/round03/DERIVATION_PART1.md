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

