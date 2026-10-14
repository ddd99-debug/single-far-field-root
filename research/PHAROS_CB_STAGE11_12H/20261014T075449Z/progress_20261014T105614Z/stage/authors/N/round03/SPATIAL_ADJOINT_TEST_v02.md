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

