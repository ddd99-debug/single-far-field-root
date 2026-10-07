# Quantified two-sheet local lift and bounded physical t rates

This is an append-only author supplement to LOCAL_SECTION_TRANSVERSE_LIFT_002.md.
It uses the lead's additional exact ENTRY enclosures as CONDITIONAL new
input. It neither changes their acceptance status nor inherits a review.
The finite-dimensional vector and matrix norms in this supplement are
explicitly l-infinity norms. The physical trace and geometry spaces are
the fixed paid Banach spaces of file002.

## 1. New conditional input and exact inverse bound

Assume a correct byte-bound proof of the same complete seed gives on I

    |C_rj|<1000, |C'_rj|<60000, F'(u)<-4,800,000.           (QH)

The candidate inspected by this author is
lead/derivative002/DETERMINANT_DERIVATIVE_001.json, SHA256
1562013fedc701a8e212aa0338632767f0ef0b55cb03f2e92f50bce0acc9941d;
the corresponding script SHA256 is
db14e0d082cbca292030b7c1da9c2a9cef1f8e79b5fc54f3fc080337e9613618.
The script was read and the exact entries/F' enclosure were inspected;
there was no independent replay or complete code audit by this author.
Thus (QH), not an author verdict or output label, is the current premise.

The old complete endpoint signs and strict monotonicity give a unique
u* in the OPEN interval I. At that root C is nonzero, since det'(0)=0
for a matrix passing through the zero matrix; hence rank C=1. There are
exactly two compatible unit phase vectors e and -e on the phase circle.

For either phase the ACTUAL parameter Jacobian at the seed is

    B_*=[C'e,CJe], det B_*=F'(u*).

Each entry of its first column is <120000 in absolute value, and each
entry of its second column is <2000, because |cos chi|+|sin chi|<=2.
The adjugate row sums are respectively <4000 and <240000. Therefore

    ||B_*^-1||_infinity<240000/4800000=1/20.                 (1.1)

The inequality is strict. It concerns D_lambda d, not the raw t=0
derivative D_lambda c, which vanishes there. It also does not replace
the old complete infinite high inverse by a 2x2 matrix.

## 2. A transparent positive-t neighborhood

Choose two disjoint local phase boxes about the seed roots, strictly
within the old analytic parameter domain. For each box write the center
as lambda_* and choose an l-infinity radius r. On a slightly larger
compact box let L_d bound the relevant derivatives of D_lambda d, and
B_t bound |partial_t d|. Shrink r and tau so

    L_d(tau+2r)<=10, B_t tau/20<=r/4.                       (2.1)

If a chosen derivative bound is zero the corresponding restriction is
omitted. Use the minimum tau for both boxes and for all old physical
domain and trace-equivalence margins. These constants are finite
suprema of the ACTUAL analytic d, not asserted numerical radii.

For |lambda-lambda_*|_infinity<=2r and 0<=t<=tau,

    ||D_lambda d(t,lambda)-B_*||_infinity<=10,
    ||(D_lambda d(t,lambda))^-1||_infinity<1/10.             (2.2)

Indeed (1.1) makes the preconditioned difference <1/2. The contraction
lambda -> lambda-B_*^-1 d(t,lambda) maps the radius-r ball to itself
and places its unique root in the radius-r/2 ball, after (2.1). Denote
the two actual analytic roots by lambda_+(t),lambda_-(t).

For any section parameter lambda in the same radius-r ball, the segment
to its root stays in the controlled convex box. Its averaged derivative
also differs from B_* by at most10. The same inverse argument yields

    |lambda-lambda_pm(t)|_infinity <= (1/10)|d(t,lambda)|_infinity
                                  =|c(t,lambda)|_infinity/(10t). (2.3)

No inversion at t=0 of c is used. The l-infinity version of file002's
physical equivalence is a_Gamma |c|_infinity<=||R_phys||_Y<=
b_Gamma |c|_infinity: use the same lower seed factor and multiply the
upper Euclidean seed factor by sqrt2, then shrink by actual continuity.
Thus the bound in terms of the FULL trace is

    |Delta lambda|_infinity <= ||R_phys||_Y/(10 a_Gamma t).

Its geometry, source and outgoing-field consequences are exactly
file002 sections5–7, with these explicit finite-parameter constants.

## 3. These are ALL small-positive-t zero states in the section cylinder

Let K=I x S1. At t=0 the zero set of d is exactly the two seed points:
unique u* and its two unit kernel directions. Choose the smaller open
boxes inside the uniqueness boxes above. On their compact complement
K_out, continuity gives

    epsilon0=min_(lambda in K_out)|d(0,lambda)|_infinity>0.

C105 proves d analytic, hence uniformly continuous, on ONE neighborhood
of the full compact cylinder. In particular there is a finite B_out
such that sup_K |d(t,lambda)-d(0,lambda)|<=B_out t for small t. Reduce
tau so B_out tau<epsilon0/2. There is no zero on K_out. Within either
box the contraction already proves a unique zero. Therefore

    {lambda in K:c_sec(t,lambda)=0}
                  ={lambda_+(t),lambda_-(t)}, 0<t<=tau.    (3.1)

This also describes the zero set of the physical R_phys on the section,
by its exact norm equivalence, after taking the minimum tau for those
bounds. At t=0 c_sec vanishes on the ENTIRE seed cylinder; (3.1) is NOT
asserted for raw c_sec at t=0. The divided d has just the two seed zeros.
The compactness argument is qualitative about an actual positive old-local
radius; it is not an unperformed parameter scan or an enlarged t interval.

## 4. Binding the old arc germ without changing its parametrization

Take any C105 zero-control analytic arc (t(s),lambda(s)) with t(s)>0
for small positive s and t(s)->0. Its limiting seed phase is one of the
two points above. For all sufficiently small s it lies in that phase box,
so uniqueness gives the EXACT identity

    lambda(s)=lambda_pm(t(s)).                             (4.1)

The existing parameter may still obey t(s)=kappa s^m+O(s^(m+1)) with
m>1. Equation (4.1) does NOT change that m. Instead it proves that the
IMAGE of the old germ is an analytic graph over t. For s>0 where t_s>0,

    lambda_s/t_s=lambda_pm'(t(s)).                         (4.2)

The right-hand side extends continuously, indeed analytically, through
t=0. Differentiating the actual d-zero equation gives

    lambda_pm'(t)=-(D_lambda d)^-1 partial_t d,
    |lambda_pm'(t)|_infinity <= B_t/10.                    (4.3)

These are bounded actual t-rates, stronger than the old general ramified
upper estimate. They follow from the NEW simple-root input, not from
rewriting the old arc's order or treating its merely qualitative existence
as an inverse theorem.

There is no proof that the previously fixed finite S_base lies in these
smaller boxes. A transparent attained state can instead be chosen as the
actual section on either specified branch at t_a=tau/4, after tau has
been selected with all the positive margins. This is an earlier old-local
state; it is not a new protected range and not an original-plane near-root.

## 5. Consequent actual physical t-rates and exact residual repair

On either root branch, (2.1) of file002 gives

    G_t=W_G+t partial_t W_G+t D_lambda W_G lambda_pm'(t).

Every term is bounded in the same fixed strong physical width, including
the true center z. The source derivative is EXACTLY

    I_t=p-q_z+(1-t)[q_z,u u'(t)+i q_z chi'(t)+z'(t)Dq_z].

By (4.3), all these terms are bounded on the old entire-input compact.
The actual scattered field also has bounded derivative in its fixed
pulled-back exterior norm and complete enclosing-sphere radiation norms:
its analytic partial derivatives and lambda_pm'(t) are bounded. Its
lambda-dependent seed term is retained; boundedness comes from (4.3),
not from falsely multiplying that term by t. Thus the original arc germ
has bounded source and full-field t-rates in addition to bounded geometry
rates, while its old s-parametrization can remain ramified.

For an arbitrary nearby section-generated residual at fixed positive t,
the exact correction is section evaluation at lambda_pm(t). File002's
full identity R_phys=-Gamma c proves both complete walls are zero there,
with all high responses, weighted constant, actual normals and areas,
and complete outgoing field retained. The parameter, geometry and
source/field costs respectively have the scales

    |c|/t, |c|, |c|/t,

or ||R_phys||/t, ||R_phys||, ||R_phys||/t by the actual norm equivalence.
The true center is recovered once using repair007; no extra center or
Q-source control is introduced. The fixed direction and unit reference
plane p are unchanged; the auxiliary factor1-t still remains for t<1.

## Scope and first open arrow

The only new unsupported prerequisite of this conditional derivation is
the exact full-operator certificate (QH), pending its required proof/code
and independent review. No beta_* nonzero premise is required if (QH)
survives. The physical residual class is the section-generated class,
not arbitrary PDE residuals, and all neighborhoods stay inside OLD SECTION.

This AUTHOR supplies a complete conditional local lifting argument for
that class. It supplies no independent acceptance, no new global range,
and no original-p CB/SC result. Proof service NOT_SUBMITTED by this role;
formalization NOT_FORMALIZED. Terminal verdict: CHECKPOINT.
