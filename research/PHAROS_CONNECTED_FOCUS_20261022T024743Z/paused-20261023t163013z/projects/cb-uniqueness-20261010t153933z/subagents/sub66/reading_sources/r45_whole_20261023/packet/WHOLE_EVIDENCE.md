# Complete R45 normalized phase/domain screen

AUTHOR_UNVERIFIED. One bounded current-task packet. No native submission.

<!-- BEGIN S.md -->
# R45: actual complex-range normalization fails the full smooth-wall domain

execution_backend: PHAROS. Worker stage11r2b, continuation round45.
Status: **AUTHOR_UNVERIFIED / SCOPED_NORMALIZATION_SCREEN**.
No fact_submit is authorized or performed. The assertions below are one
self-contained author candidate, not a new fact or an accepted obstruction.
They answer alternative 2 of TASK.md for the precise normalization defined
below. They do not exclude other normalizations or estimates with loss.

## 1. Fixed actual geometry and physical fields

Fix the original k>0 and d in S² before choosing any obstacle, and keep
p(x)=exp(ik d·x), with coefficient one. A legal CB material is nonempty,
bounded and path connected, with compact connected embedded one-sided
C∞ complete boundary and connected own exterior. For each such A write
U_A=p+s_A for its actual sound-soft total field on
G_A=R³\closure(A). Its scattered part is outgoing, and FF4 means

    s_A(R omega)=exp(ikR) F_A(omega)/(4 pi R)+O(R^-2).

Use coordinates with e3=d. Fix the accepted outer torus and housing from
fact_id be009316fe50f7a8:

    B={ (sqrt(x1²+x2²)-32/k)²+x3²<(8/k)² },
    C={ (sqrt(x1²+x2²)-32/k)²+x3²<(8/k-delta)² }.

Here delta>0 and the complete complex collar O_eta of boundary B are
exactly the fixed objects in that fact. Its actual continuation W_B of
U_B is known on G_C, not on the deeper drilled fluid in general.

Choose ONE sufficiently accurate finite design and then ONE strictly
positive h from that same fact, as specified in P §1, and freeze its
entire drilled material D=D_h, including the cavity, every channel,
rounding, and the already selected six-control root. This choice ensures
both an actual transverse conormal zero on boundary D and a nonzero
normal of U_D on some outer-wall patch. It changes neither k,d nor p.
No later sequence changes h or the finite design.

Put

    Gamma=boundary D, Sigma=boundary B,
    Omega=B\closure(D), q=partial_nu U_D|Gamma,
    T=U_D|Sigma, r=partial_N U_D|Sigma,
    q_B=partial_N U_B|Sigma.

The normals nu,N point from the corresponding material into its own
exterior. The complete shell Omega is connected and the wall gap is
positive. The inner wall Gamma is only assumed smooth. Sigma is the
actual analytic connected torus specified above. The actual q has a
transverse zero y0; r is analytic on Sigma and is nonzero on a proper
open patch O with closure(O) not equal to Sigma. Neither q nor r is
assumed globally nonvanishing.

Let E_D^+g denote the complete outgoing exterior Dirichlet solution with
trace g on Gamma. Define the complete complex propagation

    A g=gamma_Sigma E_D^+g.

The trial zero-wall derivative, for real whole-wall velocities, is

    V f=-A(q f),        L(f,sigma)=V f+r sigma.             (1)

Here r is NOT q_B. The derivative of the ordinary physical residual
U_B-U_D is instead E_D^+(q f)-E_B^+(q_B sigma).

## 2. A propagation normalization specified before testing the real map

For each integer s>=4 use the ordinary complex Hilbert Sobolev spaces
H^s(Gamma;C) and H^s(Sigma;C), with the complete induced metrics and
areas. For example the norm on Gamma is the square root of
sum_(j=0)^s integral_Gamma |nabla_Gamma^j g|². All real subspaces use
the real part of the same Hilbert pairing.

Define

    Y_s=A H^s(Gamma;C),
    ||A g||Y_s=||g||H^s(Gamma).                            (2)

A is injective, so (2) is well-defined. Y_s is a Hilbert range space
continuously embedded in every finite Sobolev space on Sigma. It is
defined by the ACTUAL COMPLEX outgoing map, before restricting any
source to real normal motion. In this norm A is an exact isometry;
the separated propagation loss has been canceled completely.

This probe's Y_s does not redefine the activation's common physical
observer norm. A complete outgoing trace on Sigma determines the whole
outgoing field on G_B and its complete FF4; no angular data are removed.

For comparison, also define the complex shape-map normalization

    Ahat f=-A(q f),  f in H^s(Gamma;C),
    Yhat_s=Ahat H^s(Gamma;C),
    ||Ahat f||Yhat_s=||f||H^s(Gamma).                      (3)

Ahat is injective at this regularity. This normalization absorbs q as
well as propagation, and still uses a complex map, not the inverse of
the real two-wall equation. One has Yhat_s subset Y_s as sets.

The maximal Sobolev domain on which (1) has values in Y_s is

    S_s={sigma in H^s(Sigma;R): r sigma belongs to Y_s},
    X_s=H^s(Gamma;R) x S_s,

    ||(f,sigma)||X_s²
       =||f||H^s²+||sigma||H^s²+||r sigma||Y_s².           (4)

This is a real Hilbert graph domain, and L:X_s -> (Y_s)_R is bounded.
Taking this maximal domain does not assert that it contains every
smooth outer velocity; its failure to do so is part of the conclusion.

## 3. Integrated normalized-domain obstruction

**Outer domain failure, including finite compatibility corrections.**
Every member of Y_s is real analytic on the entire actual torus Sigma.
For the patch O above,

    r C_c^infinity(O;R) intersection Y_s={0}.             (5)

In particular M_r:sigma -> r sigma is not a map from the full ordinary
smooth outer-wall space into Y_s. Every nonzero smooth bump supported
in O is an explicit failure. The same failure holds for Yhat_s.

More strongly, impose ANY finite list of real linear compatibility
functionals on C_c^infinity(O;R), and take their common homogeneous
kernel. Its image under sigma -> r sigma has infinite real dimension
modulo Y_s. It is not contained in Y_s+F for ANY finite-dimensional
real subspace F of C∞(Sigma;C). This includes the exact off-root flux
moment displayed in §4. All these velocities already satisfy the exact
zero/divisibility condition r sigma in r C∞(Sigma;R), including every
zero of r. Finite compatibility coordinates cannot repair this domain
failure. It persists under any change of source regularity whose
outputs are traces of homogeneous fields in a neighborhood of Sigma.

**Infinite near-kernel after exact propagation normalization.**
For every s>=4 there are real smooth full-wall f_epsilon, supported in
shrinking annuli around the SAME accepted transverse zero y0, such that

    ||f_epsilon||H^s=1,
    f_epsilon weakly tends to 0 in H^s as epsilon ->0,
    ||L(f_epsilon,0)||Y_s
       =||q f_epsilon||H^s <= C_s epsilon ->0.           (6)

No propagation singular value is left in (6). In an exact q-coordinate
z=q(y)=z1+i z2 near y0, one can take a fixed nonzero real smooth bump
psi supported in 1<|z|<2 and set

    f_epsilon(y)
      = epsilon^(s-1) psi(q(y)/epsilon)/a_epsilon,
    a_epsilon
      =||epsilon^(s-1) psi(q(.)/epsilon)||H^s,
    a_epsilon -> a_0>0.                                 (7)

The function is extended by zero on the rest of the COMPLETE Gamma.
The parameter epsilon localizes a velocity at fixed h; it is not a
new channel radius or a changing construction parameter.

For every fixed finite-dimensional subspace E of X_s,

    dist_X_s((f_epsilon,0),E) ->1.                        (8)

Thus no same-order estimate
dist_X_s(x,E)<=C||Lx||Y_s can hold. The conclusion remains true after
any bounded finite-codimensional target projection, or addition of
finitely many bounded control columns. The analogous estimate with
a compact remainder also fails. Arbitrary finitely many continuous
linear constraints on the inner H^s velocities can be imposed by
corrections tending to zero in H^s.

The sequence (6) is an obstruction for (2),(4), not for (3): the norm
in (3) deliberately normalizes it back to one. Nevertheless (5) remains
an outer-domain obstruction for (3). Replacing the geometric source
norm by ||q f||H^s also removes (6) only by abandoning control of
||f||H^s. No estimate with a stronger target norm or derivative loss
is refuted here.

**Exact actual-target membership question.**
The particular target -T belongs to Y_s if and only if U_B has a
single-valued continuation W to ALL G_D, solving Helmholtz there,
equal to U_B on G_B, locally H^1 up to Gamma and having trace
W|Gamma in H^s(Gamma). In that event the continuation is unique and

    A^-1 T=-W|Gamma,       ||T||Y_s=||W|Gamma||H^s.         (9)

For -T to belong to Yhat_s requires, in addition, the genuine
divisibility W|Gamma in q H^s(Gamma;C). This has not been established.
The accepted shallow W_B on G_C does not supply the continuation
in (9) through the cavity and channels in G_D. No nonmembership of
the particular -T is asserted.

## 4. Full real equation, zeros, adjoint and off-root flux

For smooth f and b the full equation (1) equals b precisely when

    Im(conjugate(r) V f)=Im(conjugate(r) b),
    b-V f belongs to r C∞(Sigma;R).                       (10)

At zeros of r the second condition is essential; there is no division
there. No conclusion here replaces (10) by only its first row.

Let Lambda^+ be the entire outgoing DtN of B and
Lambda^-v=conjugate(Lambda^+ conjugate(v)). Put

    lambda_*=i(r-Lambda^-T),
    ell(v)=Re integral_Sigma v conjugate(lambda_*),
    delta_*=Im(conjugate(r) Lambda^-T),
    Pi(T)=k/(16 pi²) ||F_(E_B^+T)||L²(S²)².

Native fact_id 3079f11ab880c409, restricted to its ordinary inner
velocities, or the full Green calculation in P §6, gives

    ell(V f)=0,  ell(L(f,sigma))=integral_Sigma sigma delta_*,
    ell(T)=-Pi(T),   r=q_B+Lambda^+T.                    (11)

Consequently an exact solution of L(f,sigma)=-T must satisfy

    integral_Sigma sigma delta_*=Pi(T).                  (12)

The countertest in (5) may impose integral sigma delta_*=0 on its
homogeneous variations. The inner near-kernel (6) satisfies ell(Vf)=0
exactly. Neither radiation nor original-plane work is discarded.

For an ordinary target dual density lambda, let v_lambda be the
incoming solution with zero trace on Gamma and source
-lambda delta_Sigma, and a_lambda=partial_nu v_lambda|Gamma. The full
real transpose is

    [L(f,sigma),lambda]_R
      =-integral_Gamma f Re(q conjugate(a_lambda))
          +Re <r sigma,conjugate(lambda)>_Sigma.          (13)

This does not determine a finite ordinary-control cokernel. In
particular the extra balanced phase-profile controls used to obtain
the annihilator count in native3079 are not present in (1). Its
weak-range result does not count the dual of the stronger Y_s norm.

## 5. Cost and scope

The fixed positive h, finite design, actual conormal derivatives,
gap, reach, complex collar and outgoing inverse enter C_s. No bound
uniform in h, design, or moving geometry is claimed. In (7),

    ||f_epsilon||C^j <= C_(s,j) epsilon^(s-1-j).

For s>=4 the C² norm tends to zero, so these are legitimate arbitrarily
small ordinary shape directions at the frozen complete body. Higher
fixed-order costs are not uniformly controlled for all j at once.
No nonlinear step, repeated trajectory, or original residual decrease
is inferred from the linear sequence.

This screen uses the entire outgoing map on the entire drilled
exterior, both entire walls, every mode, and actual accepted zeros.
It is distinct from N36's unweighted high-frequency smoothing test.
It does not import R019's near-radial analytic geometry, nonvanishing
real normal combination, axisymmetric reduction, or two-control count.

The unresolved questions for any replacement normalization are its
actual multiplier/reflection/divisor domains, its estimate with the
needed geometric norms and losses, and membership and price of the
actual residual. In particular no invariance of Y_s under conjugation
or multiplication by r has been proved or disproved here; the proved
domain failure is the explicitly stated map from the full outer
Sobolev/smooth source space into Y_s.

No full H, SECTION, original CB counterpair, universal impossibility,
or new verified fact is claimed. The bounded R45 screen returns without
an automatic successor.

<!-- END S.md -->

<!-- BEGIN P.md -->
# R45 proof: exact complex-range normalization and its actual domain

AUTHOR_UNVERIFIED. This is the full proof attempt for S.md. There is no
native gate in this round. Internal steps below are not separate facts.

The native inputs are:
* be009316fe50f7a8: one actual finite positive-h drilled CB body with the
  fixed torus observer, positive gap, full original-plane approximation
  in its fixed complex collar and FF4, and actual transverse q zeros.
* 9c6765dbbdd8695f, proof I.0–I.1: the full fixed exterior variational
  inverse, regularity and the ordinary actual shape derivative. Only
  that scope is used, not the generic-transversality conclusion.
* edce6d1507222d53, part 1: complete outgoing uniqueness, source and
  Green/FF4 conventions.
* 3079f11ab880c409: the complete incoming source construction and exact
  off-root flux identities. Its enlarged-control cokernel count is
  deliberately not imported into the ordinary-control equation.

R019/C095 and N36 were read as historical mechanisms and author
diagnostics. No unaccepted statement from them is a proof premise.

## 1. One actual body supplies both required tests

Keep the B,C,delta,eta of the be009 statement fixed. Let
q_B=partial_N U_B on Sigma. It cannot vanish identically. If U_B and
its normal derivative both vanished on all Sigma, extend U_B by zero
through any small boundary patch. The two zero Cauchy traces make its
distributional Helmholtz equation homogeneous through that patch.
Interior analyticity and continuation in the connected exterior give
U_B=0 everywhere in G_B, contradicting U_B=p+O(|x|^-1) at infinity.
This argument does not assume a new incident field.

Choose y_* in Sigma with c_*=|q_B(y_*)|>0. Choose a proper connected
outer patch O with compact closure and |q_B|>=c_*/2 there. The compact
real collar K in be009 contains Sigma, and O_eta is its complete
complex eta-neighborhood. Choose the accepted approximation accuracy
strictly below

    epsilon_*=min(1,c_* eta/(16 sqrt(3))).

For a holomorphic error H=U_D-W_B bounded by epsilon_* on O_eta,
the one-variable Cauchy formula on each coordinate circle of radius
eta/2 at a real point of Sigma gives |partial_j H|<=2 epsilon_*/eta.
Since N is a real unit vector,

    |partial_N H| <= 2 sqrt(3) epsilon_*/eta < c_*/8.

If the minimum in epsilon_* is attained at 1, the same strict
inequality follows from 1<=c_* eta/(16 sqrt(3)); choosing the
approximation strictly below the displayed minimum makes it strict.

Choose the finite design first as required by be009, and then one h>0
in the common interval satisfying its approximation, zero, and geometry
conditions. Freeze that h and design. Its actual r obeys
|r|>=3c_*/8 on O; reducing the lower constant to c_*/4 is harmless.
The same accepted body has the transverse zero y0 in a protected
spherical chart. There is no change of body between the two tests.

The real inverse function theorem at y0 makes

    z=q(y)=(Re q(y),Im q(y))

a smooth coordinate from a small disk in Gamma onto a disk about zero
in R². Thus q becomes exactly z1+i z2 in that chart. This does not
assume that the rest of Gamma is analytic. We can shrink the chart so
its closure stays inside the accepted protected patch and its inverse
has bounded derivatives of every fixed order.

All choices here are existential fixed-body choices already permitted
by the accepted finite construction. They are not a uniform estimate
over designs, and epsilon_* is not the localization parameter
epsilon used later.

## 2. The normalization is the full complex outgoing propagation

For g in H^s(Gamma;C), s>=4, let w=E_D^+g. The fixed inverse in
native9c is obtained on a truncated COMPLETE exterior using the full
outgoing DtN at an enclosing sphere; its inverse includes the cavity,
the channels, the background and every resonance. Lifting g and solving
that variational problem gives a bounded local H¹ solution. Fixed
boundary regularity and interior regularity give all the needed trace
bounds. In particular, since Sigma is a positive distance from Gamma,
for every nonnegative integer m,

    ||A g||H^m(Sigma) <= C_(s,m,D,B) ||g||H^s(Gamma).     (P1)

No sphere DtN at an artificial interior boundary or shell Dirichlet
inverse is substituted for E_D^+.

The same fixed exterior solution followed by its complete far-field
map gives ||F_(E_B^+ A g)||H^m(S²)<=C_(s,m)||g||H^s. One can take
the Cauchy traces on a fixed sphere outside B and use the full Green
representation there. Thus the trace normalization retains the entire
outgoing response and FF4; it is not a finite observation norm or a
replacement for the activation's fixed physical residual observer.

A is injective. If Ag=0, then w restricted to G_B is the outgoing
solution with zero complete Dirichlet data on Sigma, so w=0 there by
exterior uniqueness. Continuation through the connected G_D gives
w=0 on G_D. Its trace on Gamma is g, hence g=0. Therefore (2) in S
transports the complete Hilbert norm of H^s to Y_s. Cauchy sequences
in Y_s are precisely images of Cauchy sequences in H^s; completeness
and the continuous embeddings (P1) follow. The exact identity is

    ||A g||Y_s=||g||H^s,                                  (P2)

not an upper estimate retaining small singular values. Only the
complex A is inverted in this definition.

Every field w is analytic in a whole real neighborhood of Sigma:
it solves the constant-coefficient Helmholtz equation there. One
elementary verification, also used in native9c, is that
exp(kt)w(x) is harmonic in four variables (x,t). The local harmonic
Poisson formula on a ball gives convergent power series on smaller
balls. Restricting to t=0 proves the assertion. The actual analytic
torus embedding then makes Ag real analytic in both angular
variables, with the consistent analytic charts of the complete torus.
This is an observation-wall argument, not a claim of analyticity on
the smooth drilled Gamma. It applies to any outgoing source
regularity for which the solution is homogeneous near Sigma.

Multiplication by the fixed smooth q is bounded on H^s: expand each
covariant derivative by the product rule and bound the coefficient
derivatives of q on the compact Gamma. It is injective on H^s for
s>=4. Indeed, q has no open zero patch, by the zero-extension/Cauchy
argument just used for q_B, applied on Gamma to U_D. Hence {q!=0}
is dense. An H^s function is continuous on the two-dimensional Gamma,
so qf=0 implies f=0 on that dense set and then on all Gamma.
This proves that the comparison norm Yhat_s is also well-defined.
Its inclusion into Y_s satisfies

    ||Ahat f||Y_s=||q f||H^s <= C_s ||f||H^s.             (P3)

We do not infer an inverse bound from (P3).

For the graph domain in S, suppose sigma_n is Cauchy in the sum of
the H^s norm and ||r sigma||Y_s. It has an H^s limit sigma and a
Y_s image limit v. By (P1), the latter convergence also holds in
H^s(Sigma); multiplication by r is H^s-continuous. Thus v=r sigma,
so sigma belongs to S_s. Reality is closed. This proves completeness
of S_s and X_s. Finally,

    ||L(f,sigma)||Y_s
       <= C_s ||f||H^s+||r sigma||Y_s,

so L is bounded. Because V f always belongs to Y_s, the condition
r sigma in Y_s is exactly necessary and sufficient for L(f,sigma)
to belong to Y_s; (4) is the maximal such Sobolev domain.

## 3. Explicit outer-domain failure and its infinite extent

Take a real smooth nonzero bump sigma supported compactly in O.
It is a completely legitimate smooth normal velocity of the entire
outer wall, extended by zero on its remainder. Since |r|>=c_*/4
on O, r sigma is nonzero. It vanishes on a nonempty open subset of
the connected torus outside closure(O).

If r sigma belonged to Y_s, §2 would make it real analytic on all
Sigma. The identity theorem on a connected real analytic manifold
would then force r sigma=0, contradiction. For completeness that
identity theorem follows by propagating a zero convergent Taylor
series across overlapping connected chart balls along paths; the
set of points having a zero germ is open, and limits of such points
have all derivatives zero and thus also a zero analytic germ.
The torus is connected and locally path connected.

The same reasoning applies to every nonzero element of
r C_c∞(O;R), proving (5), and to Yhat_s because it is a subset of
Y_s. This is an actual failure of M_r from the declared outer source
space into the declared normalized target. It is not merely absence
of a bound for that map.

Here is a concrete finite-compatibility-resistant construction.
Let ell_1,...,ell_N be any specified real linear functionals on
C_c∞(O;R). Choose countably many mutually disjoint small open disks
O_n with compact closures in O. In each O_n choose N+1 nonzero real
bumps with disjoint supports. The N homogeneous equations for their
N+1 real coefficients have a nonzero solution. Let sigma_n be the
resulting nonzero linear combination. Then every ell_j(sigma_n)=0,
and the sigma_n have disjoint supports. In particular they are
linearly independent. For the exact flux restriction include
ell_1(sigma)=integral_Sigma sigma delta_*.

Any nonzero finite real linear combination of r sigma_n is still a
nonzero smooth function supported compactly in O; its membership in
Y_s is impossible by the preceding paragraph. Thus their classes in
the real vector-space quotient C∞(Sigma;C)/Y_s are linearly
independent. Here Y_s consists of smooth functions by (P1).
If F is any finite-dimensional real subspace of C∞(Sigma;C), its
image in that quotient has finite dimension. Consequently the entire
image of the common compatibility kernel cannot lie in Y_s+F.
In fact its intersection with Y_s+F has dimension at most dim_R F.

This proves an infinite domain defect, not a presumed numerical
cokernel count. It also shows why finite affine compatibility cannot
repair an open source class: if a particular affine-compatible
velocity exists, all its variations in the displayed homogeneous
kernel cannot fit into one translate of Y_s+F.

All these test outputs have the form r sigma with a globally smooth
real sigma. Therefore they satisfy the FULL r-divisor condition,
including every derivative requirement at every zero of r; on the
real wall their phase projection is identically zero. The obstruction
is propagation-domain membership, not failure to divide at a zero.
There is no inference that an actual residual produced by the
scattering pair must equal one of these bump outputs.

Taking weaker source Sobolev orders cannot turn a nonzero supported
bump into a trace of a homogeneous field in a neighborhood of Sigma.
This argument does not rely on how rapidly propagation smooths, on a
singular-value asymptotic, or on any finite Fourier approximation.

## 4. A normalized near-kernel at an actual conormal zero

Use the exact coordinate z=q(y) from §1. Fix a real nonzero
psi in C_c∞({1<|z|<2}). Such a function may be specified as

    psi(z)=exp(-1/((|z|²-1)(4-|z|²)))  for 1<|z|<2,
    psi(z)=0 otherwise.

For small epsilon>0 define F_epsilon by
F_epsilon(y)=epsilon^(s-1) psi(z/epsilon) in the chart and zero
outside it. It is globally smooth and real. For every multi-index
alpha in the two chart variables,

    partial_z^alpha F_epsilon
       =epsilon^(s-1-|alpha|)(partial^alpha psi)(z/epsilon).
                                                               (P4)

The physical surface density is a smooth positive function J(z).
The coefficients in each covariant derivative are smooth. Its top
order part is the corresponding ordinary derivative tensor, with
the positive metric contractions. Changing variables z=epsilon w
in the squared H^s norm therefore shows the following.

For derivative order j<s, the squared integral is O(epsilon^(2s-2j)).
For derivative order s, the top derivative tensor has a finite
strictly positive squared limit obtained by replacing the metric
and J(epsilon w) by their values at zero. Its lower-order derivative
terms tend to zero in L². Positivity holds because a nonzero
compactly supported smooth psi cannot have every derivative of order
s zero: that would make it a polynomial of degree at most s-1, and
a compactly supported polynomial is zero. Hence

    a_epsilon=||F_epsilon||H^s -> a_0>0.                 (P5)

Set f_epsilon=F_epsilon/a_epsilon.

Since q(y)=z1+i z2 exactly in this chart,

    q F_epsilon
       =epsilon^s [(w1+i w2)psi(w)]_(w=z/epsilon).

The product in brackets is one fixed smooth compactly supported
function. The same derivative computation bounds its H^s norm by
C_s epsilon. Equation (P5) then gives

    ||q f_epsilon||H^s <= C_s epsilon.                  (P6)

This is a local real control calculation at an actual physical zero.
No auxiliary boundary datum replaces q, and the support annulus
does not remove y0 from Gamma or its physical boundary condition.

To verify weak convergence, use the intrinsic derivative Hilbert
pairing. All derivatives of f_epsilon are supported in the shrinking
chart disk |z|<2epsilon. For any fixed g in H^s, the absolute value
of each pairing integral is bounded by the L² norm of the corresponding
derivative of f_epsilon times the L² norm of that derivative of g
over this shrinking disk. The former are uniformly bounded by
normalization; the latter tend to zero by absolute continuity of
the integral. There are finitely many derivative orders. Thus

    f_epsilon weakly tends to zero in H^s.              (P7)

Now use the exact normalization (P2), not a smoothing upper bound:

    ||L(f_epsilon,0)||Y_s
      =||-A(q f_epsilon)||Y_s
      =||q f_epsilon||H^s ->0.                          (P8)

The two-wall vectors x_epsilon=(f_epsilon,0) have X_s norm exactly
one and tend weakly to zero. If E is finite-dimensional, choose an
orthonormal real basis of E. Every coefficient of the projection of
x_epsilon onto that basis tends to zero. The Hilbert identity gives

    dist(x_epsilon,E)²
       =1-||projection_E x_epsilon||² ->1.

This proves the claimed failure of any finite-kernel lower estimate.
It does not assume that the actual kernel is finite.

## 5. Finite changes do not fix the same-order estimate

A bounded projection P on the target has
||P Lx_epsilon||<=||P|| ||Lx_epsilon|| ->0, so it cannot fix the
lower bound. If finitely many additional control columns c_j in Y_s
are adjoined, test the enlarged map on (x_epsilon,0,...,0).
The enlarged vectors still have unit norm and tend weakly to zero.
Thus finite control columns cannot repair such a lower estimate
modulo a finite-dimensional subspace either. If a proposed column
is not in Y_s, the proposed map into Y_s is undefined instead.

More generally, a compact operator K on the source sends this weakly
null bounded sequence to a norm-null sequence. Indeed any subsequence
with norms bounded below would have a norm-convergent subsubsequence
by compactness; continuity and weak convergence force its limit to
be zero. Therefore an estimate

    ||x||X_s <= C (||Lx||Y_s+||Kx||)

is impossible. This compactness argument is only the consequence
of the explicit physical sequence; abstract compactness was not
used to construct or infer that sequence.

There is also a smooth correction for any finite list of continuous
inner constraints. Let M:H^s(Gamma;R)->R^N be their joint map.
Its image is finite-dimensional. Smooth functions are dense in
H^s, so the image of the smooth functions is that same image:
a dense linear subspace of a finite-dimensional space equals it.
Choose finitely many real smooth functions whose M-images form a
basis, giving a bounded linear right inverse J on im(M).
Weak convergence gives M f_epsilon ->0. Therefore

    ftilde_epsilon=f_epsilon-J M f_epsilon

is real smooth, lies in ker M, differs from f_epsilon by a
quantity tending to zero in H^s, and satisfies
||q ftilde_epsilon||H^s ->0 by bounded multiplication.
Normalizing it to norm one preserves these properties. Thus no
specified finite continuous moment or finite tangent constraint
removes the test. This is not a theorem about an unspecified
nonlinear retuning map or its price.

The stronger comparison norm (3) has
||V f_epsilon||Yhat_s=1, so (P8) does not disprove an estimate in
that norm. Conversely the source norm ||q f||H^s tends to zero
for unit geometric H^s norm, proving that it cannot be used as
an equivalent geometric norm. These are exact scope distinctions.

For a real phase target norm Z, there is the following conditional
observation, not an unproved domain assertion. If Pi_r(v)=
Im(conjugate(r)v) is proved to be a bounded map Y_s->Z, then
||Pi_r V f_epsilon||Z ->0 by (P8). Thus a same-order finite-defect
phase lower estimate also fails under that proved boundedness.
If Pi_r is not defined/bounded on the proposed normalized domains,
that is an earlier domain failure. We do not assume its invariance
on Y_s to make (P8).

## 6. The whole real equation and its actual off-root source

For any smooth complex b and real smooth f,sigma, L(f,sigma)=b
implies b-Vf=r sigma and thus its phase row in (10). Conversely
membership b-Vf in r C∞(Sigma;R) means, by definition, that ONE
smooth real sigma on the entire Sigma exists with this equality.
It gives the full equation. The phase row alone only implies
pointwise reality of (b-Vf)/r where r!=0; it supplies no quotient
extension at zeros. No argument here replaces the module by
pointwise vanishing or divides by r at its zeros.

For completeness, the real transpose in native3079 is applicable
without its extra phase profiles. For lambda in H^(-1/2)(Sigma),
let v_lambda be the full incoming Dirichlet solution in G_D with
source -lambda delta_Sigma and zero trace on Gamma. It is locally
H¹, its traces across Sigma coincide, and its out-minus-in
same-normal derivative jump is -lambda. On Gamma let
a_lambda=partial_nu v_lambda, smooth because the source is separated.

If w=E_D^+g, bilinear Green pairing with conjugate(v_lambda) over
the whole shell and outer fluid gives

    <gamma_Sigma w,conjugate(lambda)>
        =integral_Gamma g conjugate(a_lambda).           (P9)

The outer bilinear Wronskian vanishes because both w and
conjugate(v_lambda) are outgoing. The source jump is kept, and the
inner fluid normal is -nu. Taking g=-q f and adding the direct
outer multiplication gives (13) in S. The ordinary real adjoint
conditions are Re(q conjugate(a_lambda))=0 on all Gamma and
Re(r conjugate(lambda))=0 on all Sigma. They do not force
a_lambda/q to be a constant on a patch: that extra conclusion in
native3079 used its additional balanced imaginary controls.
We assert no finite dimension for this ordinary adjoint, or for
the still stronger normalized dual.

Here is an independent sign check of the exact flux relation.
For the actual total field U_D, the energy identity on the entire
bounded shell gives

    Im integral_Sigma conjugate(T) r=0.                 (P10)

On the inner wall its Dirichlet trace is zero. No outgoing hypothesis
is used for U_D in this calculation. If w=-E_D^+(q f) and K=w|Sigma,
the Green identity between conjugate(U_D) and w gives

    integral_Sigma [conjugate(T) partial_N w
                                  -K conjugate(r)]
        =integral_Gamma f |q|²,                         (P11)

whose right side is real. In G_B the field w is outgoing, so
partial_N w=Lambda^+K.

Bilinear reciprocity for two full outgoing solutions gives
integral u Lambda^+v=integral v Lambda^+u. Incoming conjugation
gives conjugate(Lambda^-T)=Lambda^+conjugate(T). Therefore, for
lambda_*=i(r-Lambda^-T),

    ell(K)
      =Im integral K conjugate(r)
          -Im integral K Lambda^+conjugate(T)=0          (P12)

by (P11) and reciprocity. For an outer real velocity,

    Re(r conjugate(lambda_*))
       =-Im(r Lambda^+conjugate(T))
       =Im(conjugate(r) Lambda^-T)=delta_*.

This proves ell(L)=integral sigma delta_* with no restriction on
the zero sets of either normal.

The full outgoing energy identity for E_B^+T, using the FF4
normalization at infinity, is

    Im integral conjugate(T) Lambda^+T
       =k/(16 pi²) ||F_(E_B^+T)||L²(S²)²=Pi(T).           (P13)

Combining (P10),(P13) with bilinear reciprocity gives
ell(T)=-Pi(T), hence the necessary equation (12).
For T!=0 the radiation number is strictly positive by outgoing
zero-far-field uniqueness; for T=0 it is zero. We do not assume
an exact root or replace lambda_* by its root value ir.

Finally, outside B one has the exact original-field identity

    U_D=U_B+E_B^+T,       r=q_B+Lambda^+T.                (P14)

It follows by outgoing uniqueness of the difference. Equivalently
q_B=partial_N p-Lambda^+(p|Sigma); this is the original incident
work, not a free coefficient. It is why r and q_B cannot be
exchanged off root.

The supported outer variations in §3 can satisfy the homogeneous
moment integral sigma delta_*=0, while already satisfying their
entire r-module condition. The inner sequence in §4 has
ell(Vf_epsilon)=0 exactly. Neither countertest was obtained by
silently dropping the radiation scalar.

The ordinary physical residual derivative is a different map:

    D(U_B-U_D)[f,sigma]
        =E_D^+(q f)-E_B^+(q_B sigma).

No theorem in this packet replaces that map by (1). Our target is
exactly the requested trial zero-wall trace equation.

## 7. Actual residual membership is an actual continuation problem

Suppose T=A g for g in H^s(Gamma). Define on G_D

    W=U_D-E_D^+g.

It solves the homogeneous Helmholtz equation on every actual fluid
component joined by the channels and has H^s trace -g on Gamma.
On Sigma its trace is T-Ag=0. At infinity it has incident p and
outgoing scattered part. Consequently its restriction to G_B is
the actual U_B, by the complete exterior Dirichlet uniqueness.
Thus W is precisely the required single-valued continuation.

Conversely, suppose the continuation W stated in S exists. The
difference U_D-W solves homogeneous Helmholtz on G_D, has trace
-W|Gamma in H^s, and is outgoing since on G_B it equals s_D-s_B.
Its full exterior uniqueness identifies it with
E_D^+[-W|Gamma]. The continuation has zero trace on Sigma, since
it equals U_B on the exterior side and is smooth through Sigma.
Therefore

    T=A[-W|Gamma].

This proves the equivalence and the norm formula (9). Uniqueness
of W follows by continuation from the open set G_B in connected
G_D. No field was evaluated through material without this premise.

Membership in Yhat_s is now exactly the extra condition that
-W|Gamma be in q H^s(Gamma;C); changing the overall sign does not
change that module. Any quotient must be a single H^s function on
the complete Gamma, including every zero of q. Even complex
divisibility is not implied by smallness of T in an exterior norm.
Reality of the recovered inner velocity is an additional condition.

The accepted W_B is only supplied on G_C. The actual G_D strictly
contains the deeper drilled channels and cavity, and its boundary
includes protected cavity walls. An estimate for W_B on the collar
or on G_C is not a statement that W_B exists on this larger domain.
This is exactly the unpaid membership input, not a certificate
of its failure for the particular actual target.

The complete two-wall equation may seek a different combination
-T-r sigma before using A^-1. Nothing in this bare-target
equivalence rules that possibility out. Nor does it assert that
the fixed outer torus should be retained along a nonlinear
physical residual path.

## 8. Geometry costs, possible repairs, and stopping boundary

All source norms above are on one frozen complete smooth Gamma.
The inverse q-coordinate has finite derivatives at this fixed
positive h. Applying the chain rule to (P4),(P5) gives, for every
fixed nonnegative integer j,

    ||f_epsilon||C^j <= C_(s,j,D) epsilon^(s-1-j).        (P15)

For s>=4 this tends to zero in C². The support stays in one
protected cavity chart, away from mouths and tuning supports.
For sufficiently small epsilon, the normal graphs and their compactly
supported ambient extensions are within the original positive
tubular radius and embedding reserve. They preserve the complete
CB topology. Alternatively each fixed smooth f_epsilon can be
used as the derivative of a sufficiently short legal path. The
outer bump velocities have the same ordinary local-path property
after multiplication by a sufficiently small real amplitude.
This is the actual legitimacy needed for a linear screen.

The constants in (P1),(P6),(P15) can depend on the finite design,
h, the full exterior inverse, every q derivative, the q-chart,
gap and reach. The argument takes epsilon to zero only after
these are fixed. It provides no joint design/h cost, no finite
macroscopic motion, and no summable full C∞ trajectory. The
growth at large j in (P15) is not suppressed by the H^s
normalization.

There are several precise boundaries to the negative result.

1. A different norm normalizing the complex Ahat as in (3) absorbs
   the zero degeneracy in (P8). The outer multiplier from ordinary
   smooth sigma still fails its range domain. This does not
   decide a right inverse on a specially justified analytic outer
   class.

2. Requiring more derivatives or additional width in the target
   may defeat the particular near-kernel estimate. In particular
   (P6) is a same-order statement, not an exclusion of all tame
   estimates. No sufficiency of a proposed derivative loss is
   asserted.

3. Restricting the outer domain to S_s produces a well-defined
   complete operator, but it is an additional source-domain
   restriction, not the full smooth source space. Even that
   operator has (P8). A quotient by an infinite kernel, or an
   estimate selecting only one complement, would require a
   different result and an actual geometric cost.

4. No invariance of Y_s under coefficient conjugation or under
   multiplication by r or conjugate(r) is inferred just from
   smoothness/analyticity. The solved domain test is the necessary
   full-source map M_r:H^s(Sigma;R)->Y_s, which fails explicitly.
   If another domain is declared, those reflection and multiplier
   estimates must be proved for it, followed by the divisor
   lifting in (10). The conditional phase observation of §5
   avoids assuming any of them.

5. R019 has special analytic widths, a nonzero fixed real normal
   combination, its actual all-mode inverse and an independently
   specified analytic input ball. The current Gamma and q-zero
   chart do not satisfy those hypotheses. The argument here
   neither refutes that historical mechanism nor imports its
   finite obstruction count. Native3079's additional phase
   controls and ordinary weak closure are likewise not a
   finite-defect inverse on Y_s.

6. A space consisting only of traces of homogeneous outgoing
   fields cannot contain the compactly supported outer responses
   of §3. An enlarged space can be proposed, but its norm,
   reality/reflection/divisor domains, actual target membership,
   and full geometry price are new obligations. Defining a norm
   by the inverse of the real map would not discharge them.

The screen therefore returns a concrete negative result for the
normalization (2), and the source-domain part for (3), with exact
countertests. It does not announce any universal obstruction,
any original CB pair, a full H, or a SECTION. No new verifier
acceptance is asserted and no successor is started.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->
# R45 result — scoped normalization failure

Status: AUTHOR_UNVERIFIED / SCOPED_NORMALIZATION_SCREEN.
Decision-bearing output: alternative 2 for the exact complex-range
normalization specified in S.md. No native gate, accepted fact, H,
SECTION, exact original CB pair, or automatic successor.

At one frozen accepted be009 positive-h drilled body, put
A g=gamma_(boundary B) E_D^+g and
Y_s=A H^s(boundary D;C), ||Ag||Y_s=||g||H^s, s>=4.
This is the full complex outgoing propagation, not an inverse of the
real equation. Propagation loss is removed exactly.

The complete author argument gives two failures at that same body.

* An actual transverse q_D zero yields real smooth shrinking-annulus
  velocities with ||f_epsilon||H^s=1, f_epsilon weakly tending to zero,
  and ||-A(q_D f_epsilon)||Y_s=||q_D f_epsilon||H^s=O(epsilon).
  They escape every fixed finite-dimensional subspace. Thus the full
  two-wall operator on its maximal Y_s-valued Sobolev graph domain
  has no same-order lower estimate modulo a finite-dimensional
  subspace, even with finite control columns or a compact remainder.
  No small propagation singular value is used in this test.

* Every element of Y_s is analytic on the ACTUAL outer torus. Choose
  a proper open patch where the actual r=partial_N U_D is nonzero.
  For every nonzero real smooth bump sigma supported there, r sigma
  is nonzero and vanishes on an open set, so it is outside Y_s.
  Infinitely many such directions survive any finite list of linear
  constraints, including the exact homogeneous off-root flux moment.
  No finite target augmentation accommodates them all. Their complete
  r-divisibility conditions hold automatically, including all zeros.

The latter failure also applies to the stronger range norm obtained
from the full complex shape map -A M_q. That stronger norm absorbs
the inner near-kernel, so the near-kernel conclusion is NOT claimed
for it. Both normalizations remain distinct from any proposed real
inverse norm.

The exact off-root source is retained:
lambda_*=i(r-Lambda^-T), ell(T)=-Pi(T),
ell(L(f,sigma))=integral sigma delta_*,
delta_*=Im(conjugate(r)Lambda^-T),
Pi(T)=k||F_(E_B^+T)||²/(16pi²), and r=q_B+Lambda^+T.
The ordinary physical residual derivative uses q_B, not r.
No ordinary-control or normalized cokernel dimension is asserted.

The particular target -T belongs to Y_s EXACTLY when the actual U_B
has a single-valued homogeneous continuation to all of G_D with H^s
trace on the complete Gamma_D. Then its normalized norm is the H^s
norm of that continuation's inner trace. The accepted shallow
continuation on G_C does not prove this new membership. Membership
of -T in the full complex shape range requires additionally division
of that inner trace by the actual q_D. Neither actual membership nor
its failure is claimed.

Limits of the result are material. The proved outer failure is
M_r from the full ordinary smooth/Sobolev outer source into Y_s.
It is NOT a proved failure of r:Y_s->Y_s or conjugation:Y_s->Y_s;
those remain unexamined for this range. A deliberately restricted
analytic outer class, stronger target regularity, derivative loss,
an infinite-kernel quotient, or a different normalization is not
excluded. Our source tests remain legal ordinary small shape
directions, but no finite nonlinear update or original-residual
improvement is deduced.

Route worth continuing: **no for this exact full-smooth, same-order,
finite-defect normalization**. A materially different domain/loss
proposal would need actual reflection/multiplier/divisor estimates,
actual target membership and a norm controlling safe geometry.
This bounded reserve result is not a new prerequisite or a negative
verdict on R29/N56 or on first H generally.

The complete proof, precise hypotheses, fixed-body costs and source
reading ledger are in S.md, P.md, PARAMETER_LEDGER.json and
SOURCE_READ_LEDGER.md. All conclusions remain author status.


<!-- END RESULT.md -->

<!-- BEGIN SOURCE_READ_LEDGER.md -->
# R45 source and read ledger

This ledger records actual reading, not merely retrieval or a predecessor's
reader credit. No external theorem is used as an uninspected black box.
Fresh native graph retrieval is distinguished from unchanged archival
AUTHOR headings inside fact statements.

## Assignment and guidance

* TASK.md: complete at entry and complete again during final audit.
  It remains R45, one bounded screen, no fact_submit and no successor.
* ../../PROBLEM.md: complete 74 lines, including the original full
  fixed k,d, coefficient-one plane, complete complex FF4 and CB class.
* ../../expert_guidance/GUIDANCE.md: controlling opening 1–90 initially,
  then the remainder by bounded reads 91–240, 241–410 and 411–end.
  The fresh opening 1–22 was reread after the resource amendment
  DOUBLE_RESEARCH_CAPACITY_20261023T084318Z appeared. That amendment
  changes main's capacity allocation, not this mathematical assignment;
  this worker created no actor.
* The pinned PHAROS_LONG_TERM_TASK.md under
  materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/
  dc4f365a51aa19b283172bfefb050ddf2ba50858/: complete. The fixed
  original physical observer and first-H criterion are not changed
  by the auxiliary normalized trace norm of this screen.
* ../../subagents/sub65/COUPLED_SECTION_CURRENT_INTERFACE_ADVICE.md:
  complete 82 lines, including its exact-read ledger. Its advice
  is not an accepted mathematical predecessor.

## Continuation memory

* Own required R44 report ../../worker_report/stage11r2b/
  20261023T081118Z.md: complete.
* Own R44 S.md and RESULT.md: complete.
* Own local_memory/events.jsonl: final two entries read completely.
  The initially broad notes/events display truncated; no complete
  notes-file reread is claimed.
* Fresh gm_search queried the actual normalized phase/domain question,
  nearby conormal-zero range tests and obstacle/dead-end/verification
  findings. Summaries were used for deduplication, not as proof.
* GM8e924074114250d0 (N36): fetched in full through gm_get and saved
  verbatim as sources/N36.md. Its relevant complete embedded proof
  lines 251–715 were actually read: actual derivative/retuning,
  phase and divisor, adjoints, off-root flux, the prior UNWEIGHTED
  high-frequency argument, nonanalytic drilled wall, transfer
  and same-body cost boundary. Other fetched parts are not credited
  as a new complete reread. N36 is AUTHOR awareness only.
* GMca59be7f2570cb12 and GM9c877c331b603ab4: complete fresh gm_get
  evidence read. They distinguish geometric envelope, eligible
  class and executed path. This round does not use a local test
  to exclude a broader unexamined physical class.
* Plan GM3faed67e6af9aef3 records this round's independent normalization
  and proposed actual tests before the final packet.

## Native facts used

| fact_id | Actual fresh scope read | Use in this packet |
|---|---|---|
| be009316fe50f7a8 | Complete statement (168 lines); proof opening through its first 115 lines, including fixed torus, actual shallow continuation and actual complex observation domain. Remaining proof fetched and preserved but not claimed newly read. | Freeze one complete finite positive-h body with the accepted actual transverse q zero, outer torus, positive gap and arbitrarily accurate full complex-collar approximation. |
| 9c6765dbbdd8695f | Complete statement; proof I.0–I.1, local saved carrier lines 295–460, read continuously. Full proof fetched but not all newly read. | Complete fixed outgoing inverse, regularity, interior analyticity, actual ordinary shape derivative. No generic competitor theorem is consumed. |
| edce6d1507222d53 | Complete statement, especially part 1, freshly read. Full proof fetched but not claimed newly read. Its complete inverse/Green uses are also read in native9c and native3079 proofs. | Exterior uniqueness, all outgoing source and FF4 Green conventions; no rotation-rigidity conclusion used. |
| 3079f11ab880c409 | Complete statement (227 lines), reread without truncation; complete proof (360 lines) read. | Incoming source/jump construction, ordinary-control specialization of transpose, exact off-root flux/incident work. Its extra balanced phase profiles and finite weak annihilator count are not transplanted. |

The archival AUTHOR headers inside these graph facts are preserved as
retrieved. They are not evidence that their present native graph status
is unaccepted. Conversely this round's new packet has no native fact_id.
The only carrying results cited are the listed native facts at these scopes.
Native428 and affc6 are background mentioned by TASK, not consumed
mathematical premises here, so no fresh full-proof reading credit for
them is claimed.

## Historical original proof and correction

All historical reads used the explicitly supplied project-owned files,
not private worker directories or inaccessible legacy aliases.

* ../../materials/history-preservation-20261021/by-id/R019.md:
  actual substantive reads cover 1011–1345 continuously, with bounded
  recovery reads 1135–1170 and 1170–1345 after one broad display
  truncated. These include exact complex propagation, actual residual
  domain, normal/reflection bounds, Hilbert completion of the all-mode
  real inverse, both normal velocities and the off-root flux.
* R019 1474–1659: actual coefficient-map/winding and complete local
  analytic input SECTION. The short truncated passage at the
  Section-II coefficient/use transition was restored by the exact
  read 1614–1635.
* R019 1914–2026: complete required SECTION hypotheses and joint
  degree/feedback argument and physical endpoint at its historical
  disconnected-material scope.
* R019 1346–1447 was only partly visible in an earlier truncated
  display; no complete new reading of that interval is claimed.
  No certificate programs at 220–626 or 790–926 were newly read,
  rerun, or adopted as a premise.
* ../../materials/history-preservation-20261021/counterexample-evidence/
  C095_revision__MINIMAL_CORRECTION.diff: entire correction read,
  including the full Leibniz input derivatives and corrected
  A_tau^(r+1/4)->A_tau^(r-3/4) signature.

R019 supplies a positive historical comparison with different hypotheses,
not an imported theorem in S/P. No general analytic wall or symmetry is
ascribed to the actual drilled Gamma. No new public web/arXiv result is
needed by the direct countertests; no external search, private draft
upload, or external theorem citation is claimed.

## Skills and execution boundary

The supplied query-memory, verify-proof, obtain-immediate-conclusions,
construct-counterexamples and direct-proving SKILL.md files were read.
The first was used for retrieval and the latter three for the direct
screen. The verify-proof procedure was not executed because current
TASK explicitly forbids fact_submit in this bounded round.

All new files are in this worker's new R45 packet, its own local memory,
or its explicitly required own project-level round-report location.
No old frozen packet, truth store, protected work, other worker's private
memory or another project was edited. No mathematical computation,
actor, Goal/account/model operation or outward publication was performed.


<!-- END SOURCE_READ_LEDGER.md -->

<!-- BEGIN SELF_AUDIT.md -->
# R45 self-audit — author checks, not independent verification

* The normalization uses only the complete COMPLEX outgoing A, and
  separately its complex composition -A M_q. It never uses the
  inverse of the real phase equation.
* The fixed actual D is chosen once from be009 and held at the same
  strictly positive h. The shrinking variable is a support radius in
  an actual q-coordinate, not h or a new design.
* The near-kernel is proved by an exact norm equality after propagation
  normalization. Abstract compactness and the old unweighted Fourier
  obstruction do not establish it.
* The entire real trace equation and both walls are present. Setting
  sigma=0 produces legal test directions inside the complete operator;
  it does not restrict the theorem's permitted source class.
* The graph domain is identified as the MAXIMAL domain imposed by the
  normalized target. It is not called the full smooth outer space.
* The outer bump argument is an exact domain nonmembership, including
  arbitrary finite moments and finite-dimensional target enlargements.
  The analytic wall used is the actual outer torus; the drilled inner
  wall is never assumed analytic.
* All zeros and divisors remain. Outer bump outputs are already in
  r C∞(Sigma;R). The inner annuli contract around an accepted actual
  transverse q zero; no normal is divided out globally.
* r=partial_N U_D is distinguished from q_B throughout. The full
  incident work, outgoing DtN and FF4 scalar are retained, with signs
  checked directly against native3079's complete proof.
* Ordinary-control adjoint conditions are stated. Native3079's
  additional imaginary profile is absent, so its finite annihilator
  count is not used in this stronger normalized setting.
* The pure propagation near-kernel is NOT claimed for the stronger
  complex shape-range norm. No lower-bound failure with arbitrary
  derivative loss is claimed.
* Failure of M_r from ordinary outer sources is NOT mislabeled as
  failure of M_r or conjugation acting on Y_s itself. The latter
  specific invariance problems remain open here.
* Bare target membership is exactly linked to continuation of actual
  U_B into all G_D. Only the accepted shallow G_C continuation is
  known. Neither membership nor nonmembership of the actual target
  is inferred from that gap.
* A solving outer motion might change the membership question to
  -T-r sigma. This is explicitly retained. The bump test is not
  asserted to be an actual residual family.
* No master observation norm is weakened. Complete trace determines
  all outgoing data and full FF4; no angular truncation appears.
* H^s normalization gives small C² directions for s>=4, with full
  higher-order costs printed. It supplies no nonlinear update,
  first reuse, full H or exact endpoint.
* All new assertions are AUTHOR_UNVERIFIED. No fact_submit, retry,
  new actor, computation or automatic successor occurred.


<!-- END SELF_AUDIT.md -->

<!-- BEGIN PARAMETER_LEDGER.json -->
{
  "execution_backend": "PHAROS",
  "worker": "stage11r2b",
  "round": 45,
  "status": "AUTHOR_UNVERIFIED",
  "fixed_before_tests": [
    "k>0",
    "d in S2",
    "coefficient-one p",
    "accepted B,C,delta,eta",
    "finite design chosen for epsilon_body",
    "one positive h in accepted common interval",
    "entire D_h and existing six-control root"
  ],
  "selection_order": [
    {
      "quantity": "c_*",
      "definition": "|q_B(y_*)|>0 at one actual outer point",
      "justification": "zero Cauchy data would contradict original-plane asymptotics"
    },
    {
      "quantity": "epsilon_body",
      "condition": "0<epsilon_body<min(1,c_* eta/(16 sqrt(3)))",
      "role": "accepted complex-collar approximation makes actual r nonzero on a proper patch"
    },
    {
      "quantity": "finite design then h",
      "condition": "same accepted approximation, q-zero and geometry conditions",
      "uniform_in_h": false
    },
    {
      "quantity": "integer s",
      "condition": "s>=4",
      "role": "one geometric Sobolev level; family quantified over all such integers"
    },
    {
      "quantity": "q-coordinate chart",
      "definition": "z=q(y) at one actual transverse zero",
      "cost": "fixed finite inverse-chart derivatives depending on h and design"
    },
    {
      "quantity": "epsilon",
      "condition": "positive and tends to zero after all preceding choices",
      "role": "localizes a smooth velocity; does not change h or geometry parameters"
    }
  ],
  "exact_normalization": "||A g||Y_s=||g||H^s(Gamma); A=gamma_Sigma E_D^+",
  "costs": {
    "complete_inverse": "fixed-body finite operator constants; no design/h uniformity",
    "inner_Hs": "||f_epsilon||=1",
    "inner_normalized_output": "||L(f_epsilon,0)||Y_s=||q f_epsilon||H^s<=C_s epsilon",
    "inner_Cj": "<=C_(s,j,D) epsilon^(s-1-j)",
    "actual_geometry": "positive accepted gap/reach; C2 directions tend to zero and admit complete ambient diffeomorphisms",
    "outer_velocity": "each real smooth compact bump is legal after a small amplitude, but its nonzero r-output is outside Y_s",
    "actual_target": "membership iff actual U_B continues to all G_D with Hs trace; norm equals that trace norm",
    "unpaid": [
      "target membership and size",
      "safe-geometry price for any replacement inverse",
      "reflection/r:Y_s domain stability",
      "divisor recovery in a new domain",
      "any nonlinear update or first reuse"
    ]
  },
  "artifacts_are_proof_tests_not_executed_trajectory": true,
  "normalized_target_replaces_master_physical_observer": false,
  "native_gate_calls": 0,
  "mathematical_computations": 0,
  "new_actors": 0,
  "automatic_successor": false
}


<!-- END PARAMETER_LEDGER.json -->

<!-- BEGIN STATE_DELTA.json -->
{
  "execution_backend": "PHAROS",
  "worker": "stage11r2b",
  "round": 45,
  "state": "AUTHOR_SCOPED_NORMALIZATION_FAILURE",
  "task_output_alternative": 2,
  "native_fact_ids_added": [],
  "gate_authorized": false,
  "gate_calls": 0,
  "mathematical_claims": [
    "Explicit full-smooth outer-source domain nonmembership for two stated complex range normalizations",
    "Explicit infinite normalized same-order near-kernel for the pure propagation norm, escaping every fixed finite-dimensional subspace",
    "Exact equivalence between bare actual-target membership and single-valued U_B continuation to the entire drilled exterior"
  ],
  "actual_data_preserved": [
    "fixed k,d,p",
    "one finite design and positive h",
    "both whole walls",
    "full outgoing operator and FF4",
    "all conormal zeros/divisors",
    "off-root flux"
  ],
  "not_established": [
    "invariance of Y_s under conjugation or r multiplication",
    "an inverse with derivative loss",
    "actual residual membership",
    "full H",
    "SECTION",
    "exact original CB pair"
  ],
  "route_worth_continuing": "no for this precise full-smooth same-order finite-defect normalization",
  "broader_route_status": "not decided",
  "plan_id": "3faed67e6af9aef3",
  "automatic_successor": false,
  "resources_modified": false,
  "frozen_prior_packets_modified": false
}


<!-- END STATE_DELTA.json -->

<!-- BEGIN DEPENDENCY_GRAPH.mmd -->
flowchart TD
  B["Native be009: fixed actual positive-h body, gap, q zero, collar approximation"]
  E["Native 9c6765 + edce6d: complete inverse, regularity, shape and Green"]
  F["Native 3079: incoming source and off-root flux at exact scope"]
  A["AUTHOR R45: independent complex-range normalization"]
  N["AUTHOR: explicit normalized near-kernel at actual q zero"]
  O["AUTHOR: infinite full outer-source domain failure"]
  T["AUTHOR: actual target membership iff full U_B continuation"]
  R["Scoped normalization screen; no native acceptance or H"]
  B --> A
  E --> A
  A --> N
  B --> N
  A --> O
  B --> O
  A --> T
  E --> T
  F --> R
  N --> R
  O --> R
  T --> R


<!-- END DEPENDENCY_GRAPH.mmd -->