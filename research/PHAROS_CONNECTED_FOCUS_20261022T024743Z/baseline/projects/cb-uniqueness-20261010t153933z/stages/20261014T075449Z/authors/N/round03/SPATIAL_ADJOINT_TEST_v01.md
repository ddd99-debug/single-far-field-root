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
