# Joint regularization on the actual middle curve, and its two-wall limit

AUTHOR_RESEARCH. Not covered by reviews001-003. This supplies a specified
regularization for the principal REFERENCE on017, including its critical
source configurations. It does not construct the missing holomorphic
field continuation. In particular the limits below are not an assertion
that an arbitrary singular-distribution pullback exists.

## Statement and hypotheses

Use the actual selected algebraic curve Y(B) of017, its original real
smooth source walls, and their original smooth densities q_D^sigma and
q_K^sigma. Work on any compact regular B chart on which Im Y is bounded
away from0. No condition on q'_v, source transversality, curvature or
interior spectrum is imposed. The conclusions are:

1. The principal reference layer is locally bounded and has a canonical
   joint (B,v) mollification converging in L1_loc(B). Its complete weak
   derivative exists, including at critical configurations. An explicit
   cutoff formula below retains the annular endpoint term. It does not
   replace that limit by an unproved delta pullback or coarea formula.
2. In full complex target neighborhoods off the real target space the
   target and REAL SOURCE operator defects have different exact formulas.
   Their endpoint interpretation is fixed by a locally integrable
   one-variable distribution and its derivatives, rather than by omitting
   q=0. The full-target pullback is a submersion pullback.
3. The same actual shell e gives an exact regularized two-wall identity.
   This identity includes a nonzero interior cut operator. It supplies
   no new incoming constraint and does not determine the common
   holomorphic field correction.

These are corrections/preparation for the concrete middle bridge, not
a new original-pair exclusion. The still missing arrow is stated last.

## 1. Source null geometry pays joint integrability

Write z=Y-v=R+iI, with v real. If q=z.z=0 and I!=0, then

    R.I=0,  |R|=|I|>0.

Let nu be the real unit normal of either actual source wall. The squared
Hermitian length of the tangential projection of z is

    |Proj_T z|^2=2|I|^2-[(R.nu)^2+(I.nu)^2] >= |I|^2.       (J1)

The inequality follows by applying Bessel's inequality to the real
orthonormal pair R/|I|, I/|I|. Thus the complex differential of q in
the TWO real source variables cannot vanish at a nonreal null
incidence. This is weaker than rank two as a real map, and weaker than
a nonzero source derivative of Im q. Neither stronger property is used.

In a source chart choose a real direction eta and a CONSTANT phase theta
so that partial_eta Re(exp(-i theta)q) is bounded away from0 on a small
joint target/source patch. Such patches cover the compact incidence set
by(J1). Put u=Re(exp(-i theta)q); the other source coordinate is xi.
Changing eta to u has uniformly bounded Jacobian. Since |q|>=|u|,

    int_(|u|<h) |q|^(-1/2) dxi deta <= C sqrt(h).           (J2)

All constants are uniform on a compact B chart, after a finite cover.
The part outside these patches has a positive q gap. For arbitrary
measurable subsets of the joint (B,v) domain, split |u|<h from its
complement; the latter integral is bounded by C h^(-1/2) times the
measure of the subset. This proves uniform integrability, not a fixed
pointwise dominator at a moving zero. In particular

    int_Gamma 1_(|q|<h) |Phi_sigma,pr(q)| |a(v)| dS
        <= C sqrt(h)                                      (J3)

uniformly in B, for every fixed bounded smooth amplitude a. The same
argument works on full compact target neighborhoods with Im Y!=0.

This argument addresses q=0. A principal-root jump at q<0 can still
make the reference discontinuous; no holomorphy or continuity of the
reference across such a jump is concluded.

## 2. A specified joint current, including its endpoint cutoff

Let f_sigma(q)=Phi_sigma,pr(q), as a locally integrable function of the
two real q variables. Choose a smooth compactly supported nonnegative
unit-mass mollifier rho on that plane and set f_epsilon=f_sigma*rho_epsilon.
On compact q sets

    |f_epsilon(q)| <= C (|q|+epsilon)^(-1/2)
                    <= C |q|^(-1/2),  q!=0.                (J4)

For |q|>=2epsilon this is the direct kernel bound; for smaller |q| it
follows by rescaling the integrable two-dimensional power |q|^(-1/2).
The harmless bounded exponential factor is absorbed into C.

For every fixed real v, q_v(B) on017 is nonconstant on each regular
chart. Otherwise analytic continuation on its algebraic component
would make it constant on the far tail, contradicting
q_v(B)=(c^2-1)B^2+O(B), c^2-1!=0. Therefore the preimage of the negative
real axis has two-dimensional B measure zero. Fubini gives the same
zero-measure assertion in the joint (B,v) space. Equations(J2)-(J4)
and truncation then prove

    f_epsilon(q_v(B)) -> f_sigma(q_v(B)) in L1_loc(B,v).

For completeness: off the cut and |q|<h excluded there is pointwise
convergence and a uniform bound; its complement has uniformly small
integral by(J2), followed by h down to0. This also proves independence
of the choice of approximate identity. Thus, for a=q_Gamma^sigma,

    S_epsilon(B)=int_Gamma a(v) f_epsilon(q_v(B)) dS
       -> S_pr(B) in L1_loc(B),

    partial_bar_B S_pr
       =lim_(epsilon down to0) int_Gamma a(v) overline(q'_v(B))
                    (partial_bar_q f_epsilon)(q_v(B)) dS.   (J5)

The limit in(J5) is in distributions and exists because it is the weak
derivative of the established L1 limit. This is a joint regularization,
NOT the previously unjustified symbolic pullback W(q)delta(Im q).
It also fixes the derivative's normalization; no value is assigned to
a singular delta expression at a critical source point.

Here is an explicit endpoint accounting. Choose chi in C-infinity on
[0,infinity), equal1 near0 and supported in[0,4], and put
chi_h=chi(|q|^2/h^2). For fixed h>0 define

    J_h = lim_(epsilon down to0) int_Gamma a overline(q'_v)
          [(1-chi_h)(partial_bar_q f_epsilon)(q_v)
            - (q_v/h^2) chi'(|q_v|^2/h^2) f_epsilon(q_v)] dS. (J6)

The SECOND term is the annular endpoint term. Its sign and factor q_v
come from partial_bar_B chi_h=chi' q_v overline(q'_v)/h^2.
It is not discarded or silently absorbed into a coarea expression.
For fixed h, the limit of the COMPLETE bracket exists: it is precisely
partial_bar_B int a(1-chi_h)f_sigma(q_v)dS. This follows from the same
L1 convergence, even if the cut has a critical configuration away
from q=0. No separate convergence of the two terms is asserted.

The omitted part D_h=int a chi_h f_sigma(q_v)dS obeys
|D_h(B)|<=C sqrt(h) by(J3). Consequently for every compactly supported
smooth B test phi,

    |<partial_bar_B S_pr-J_h,phi>|
       <= C sqrt(h) ||partial_bar_B phi||_L1.               (J7)

Thus(J6)-(J7) retain and control the FULL endpoint contribution. They
do not prove that the annular term alone tends to0; replacing(J6) by
its first term remains unjustified. On019's already transverse chart
the construction agrees with(M4)-(M5). At later critical points use
(J5) or the paired formula(J6), not an unproved ordinary pullback.

Coordinator009's critical-incidence screen is compatible with this
argument. In particular it does not supply, and this proof does not
need, global source transversality. Real target points or singular
algebraic B charts are outside the stated compact-chart assertion.

## 3. The full-target and real-source defects, with endpoint meaning

Use q=x+i y, and extend the following locally integrable functions by0
to x>0:

    W(x)=cosh(kappa sqrt(-x))/(4pi sqrt(-x)),
    J(x)=-2i W(x).

J' and W' below mean their distributional x derivatives on the ENTIRE
real line. In particular J' is a specified finite-part derivative at0,
not an unintegrable ordinary function to be integrated without a rule.
The one-variable identity is

    partial_bar_q f_sigma = W(x) delta(y).                  (J8)

It is independent of sigma as a scalar jump. There is no additional
point mass at q=0 in(J8): the small-circle boundary integral is
O(sqrt(radius)). For target-holomorphic differentiation the exact result is

    (4q partial_q^2+6 partial_q+kappa^2) f_sigma
       = -x J delta'(y)-i(3xJ'+2J)delta(y).                (J9)

One way to check the endpoint in this formula is to put g equal to the
ordinary piecewise holomorphic derivative f'_sigma. It is locally
integrable, of size O(|q|^(-3/2)). Then partial_q f=g-W delta and
qg is of size O(|q|^(-1/2)). Differentiate qg distributionally and use
the ordinary ODE away from the cut. Boundary integrals at q=0 again
are O(sqrt(radius)); xJ' and J are locally integrable coefficients,
while xJ in the delta' term tends to0 at the endpoint. This yields(J9)
with its displayed distributional meaning and no arbitrary endpoint
mass. In W notation it is

    2i x W delta'(y)-(6xW'+4W)delta(y).

For a FULL complex target Y and real v, q_Y=2(Y-v) never vanishes when
Im Y!=0. The map to the complex q plane is therefore a submersion in
the target variables, uniformly on compact target/source sets. All
these one-variable distributions have genuine full-target pullbacks.
This fact does NOT imply that their pullback to the B curve is ordinary;
the joint construction of section2 is used for that curve.

The real source operator is different. With R=Re Y-v and I=Im Y,
real v differentiation differentiates BOTH q and bar(q). It gives

    (Delta_v+kappa^2) f_sigma(q_v(Y))
       =4|I|^2 [J(x)delta'(y)+i J'(x)delta(y)]
       =8|I|^2 [W'(x)delta(y)-i W(x)delta'(y)].             (J10)

Here and below these expressions are first full-target distributions.
To verify(J10) globally with the endpoint convention fixed, write

    Delta_v f = 4q f_qq+4bar(q)f_barqbarq
                       +8|Y-v|^2 f_qbarq+6(f_q+f_barq).

Insert(J8)-(J9), use y delta'(y)=-delta(y), and note
|Y-v|^2-x=2|I|^2. The surviving terms are exactly(J10). This also
agrees with coordinator010's independently supplied interior-cut
calculation. Neither source nor target operator is zero on the cut.

For a two-layer representation one must also distinguish the ordinary
off-cut normal derivative from the full real-source distributional
derivative. If q_nu=-2(Y-v).nu, then

    partial_nu_v f = q_nu g+(bar(q_nu)-q_nu) W delta(y),
    bar(q_nu)-q_nu=4i I.nu.                               (J11)

Thus resetting a double-layer kernel pointwise and then calling it its
full source derivative loses the displayed contact term. The actual
D and K walls below have zero total Dirichlet trace, so their original
representations reduce to the indicated single layers. Equation(J11)
is retained for other Green faces; it is not used to delete a layer
from a nonzero-trace representation surface.

## 4. The same shell pays a nonzero real-source cut term

Let Omega=K minus closure(D), e_sigma its ACTUAL shell field, and
E_sigma=e_sigma 1_Omega extended by0. With the material-to-fluid normals
of the task, the exact real distribution identity is

    (Delta_v+kappa^2)E_sigma
         =-q_K^sigma delta_GammaK+q_D^sigma delta_GammaD.   (J12)

This uses the zero trace on BOTH complete walls and retains all interior
resonance kernels. It is proved by two integrations by parts against a
smooth real test; the Dirichlet terms vanish and the two normal signs
are opposite. It is the familiar hidden-fluid identity, not a new
constraint.

Apply real Green to the SMOOTH regularized kernel f_epsilon(q_v(Y)).
For every epsilon>0 there is the complete identity

    S_K,epsilon(Y)-S_D,epsilon(Y)
       =-int_Omega e_sigma(v)
                (Delta_v+kappa^2) f_epsilon(q_v(Y)) dv.    (J13)

There are no discarded sides or replacement densities in(J13). In full
target neighborhoods its limit is(J10) against this same e, interpreted
by the specified joint regularization. Equivalently, first pair with a
smooth target test. The full-target submersion makes the resulting
kernel a smooth function of v, so(J12) applies directly. This justifies
the integrations without multiplying an undefined source endpoint
distribution by a wall cutoff.

On a compact regular B chart of017, section2 applies separately to BOTH
complete walls. The left side of(J13) converges in L1_loc(B). Therefore
the COMPLETE right side has the same unique weak limit. This is an
explicit well-defined middle two-wall current. It is not permission to
pull back the individual J' delta and J delta' terms at a critical
configuration and integrate them separately. The regularized whole
source operator and its endpoint terms must be retained.

On a regular incidence disk the support is

    (Re Y-v).Im Y=0,  |Re Y-v|<|Im Y|,

with its full rim finite-part contribution from J'. Thus the branch-
reset kernel in(J13) is not a homogeneous Helmholtz test in the real
shell. Setting its interior term to0 would be an erroneous new
two-wall constraint. This is the concrete correction to that route.

## 5. Consequence and first open arrow

The original planes have coefficient one in
U_pr,D^sigma=p_sigma-S_D,pr^sigma and in the K reference. Where an
actual full branch has been supplied, its correction R_D satisfies
both the target-holomorphic defect equation and the dbar current above.
These equations do not identify that branch at an unproved target.
In particular their homogeneous freedom includes entire Helmholtz
fields such as the original plane. No J-class or bounded-entire
membership is inferred.

On017's far real-B tail the imaginary part of q_v has a strict uniform
sign for ALL v in closure(K), since its leading coefficient is
Im(c^2-1)B^2!=0. Consequently the real-source cut term is absent there
and the two complete fixed-reference layers agree, S_K,pr=S_D,pr.
If an actual common branch has reached that tail, its two reference
corrections consequently agree as well. The equality leaves a COMMON
homogeneous correction; it does not force that correction to0 or make
it eventually fixed compact. Both phases retain their own densities;
the identical scalar jump does not conjugate or cancel their currents.

Thus the critical-reference regularization is now paid in the limited
joint sense(J5)-(J7), but the first physical arrow is unchanged:
construct the full two-phase ambient continuation through017's middle
region, with its actual field normalization and both traces, and
identify its far arrival or independently constrain that common
correction. Equations(J12)-(J13) are an automatic same-shell identity
and will not be expanded further as a purported obstruction. No new
review is requested for this preparation, and T_QN is unresolved.

## Dependencies and reproduction

Actual objects:017's selected curve and exact far leading coefficient;
019's already calibrated principal jump and first transverse chart;
the complete physical/shell foundations listed in DEPENDENCIES.md;
the actual zero-wall e,q_D,q_K, with no substituted source surface.
Coordinator009 was read as a diagnostic only. Coordinator010 supplies
an independent local algebra comparison; the endpoint and joint-limit
claims here are author proofs and inherit no review status.

Reproduction is symbolic: verify(J1), the moving real-coordinate bounds
(J2)-(J4), differentiate the displayed mollified integrals, retain BOTH
terms of(J6), and substitute(J8)-(J9) into the displayed real-source
chain rule. No floating-point computation or external theorem is used.

First unproved line in the proposed terminal route: that the normalized
ambient holomorphic solution extends across the whole finite middle
source cloud. This file proves currents of a reference, not that line.
