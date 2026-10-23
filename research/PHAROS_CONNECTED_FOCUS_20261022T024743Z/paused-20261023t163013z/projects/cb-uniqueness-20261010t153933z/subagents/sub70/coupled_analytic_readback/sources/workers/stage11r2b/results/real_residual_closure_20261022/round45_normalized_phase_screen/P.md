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
