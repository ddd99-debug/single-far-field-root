# Hostile tests and exact continuation state

The complete current proof is CAUCHY_RANGE_AND_PARAMETER_DICHOTOMY.md.
Its exact statement is STATEMENT.md. Both were written before this
continuation note. No native request, Git operation, certificate run,
installation, B action or publication was performed.

## Test 1: all finite jets can be entire while every nonzero parameter is bad

Choose normalized zonal harmonics Y_l0 and let

    alpha_l0(t)=E_l t^l, beta_l0(t)=0.

For |t|<delta and r<1/delta, the regular Helmholtz series

    U_t(r,theta)=sum_l E_l t^l j_l(r)Y_l0(theta)

converges normally with all derivatives on strictly smaller real
annuli. It is holomorphic in t there. Each coefficient of t^n is the
single globally entire wave E_n j_nY_n0. Nevertheless alpha_l0/E_l=t^l
is not supergeometric at any t!=0. The entire-extension good set is
exactly {0}. Its C_n(T)=T^n, so R(T)=1/T and inf_T R(T)=0.
The outgoing part is identically zero and has no convergence problem.

This is an exact Helmholtz model checking the mixed-jet and outgoing
separation claims. It has no imposed pair of zero boundaries and is
NOT the actual canonical q. It cannot prove that the canonical test
fails. Its role is to rule out inferring a common entire parameter
radius from the separate entire nature of every Taylor coefficient.

## Test 2: a superficially hostile positive-measure example violates the local hypothesis

Take scalar f_l(t)=exp(-l^2 t^2). For each nonzero real t the sequence
is supergeometric, but at t=0 it equals one. If these were admissible
normalized Cauchy coefficients, they would contradict the parameter
dichotomy. They are not: at t=i eta, eta!=0,
|f_l(i eta)|=exp(l^2 eta^2), which violates every C_K B_K^l bound on
a complex neighborhood of zero. Thus they cannot arise from the
holomorphic fixed-local-annulus Cauchy hypotheses, by the proven
irregular-test estimate (4.2). The complex-parameter bound is an
essential, checked part of the theorem.

In particular, proving only smooth dependence for real parameters
would not permit the positive-measure conclusion. It is the genuine
local analytic family, not merely a smooth Borel realization, that
supplies the needed complex disk bound.

## Test 3: measure zero does not mean isolated, or no possible good parameter

Let q_j be any sequence of distinct real rationals dense in
(-1/2,1/2), and set f_l(t)=product_(j=1)^l(t-q_j) on the unit disk.
Then |f_l(t)|<= (3/2)^l there. Every q_j is eventually a common zero
of the sequence, hence is good. At t=3i/4, all factors have modulus
at least 3/4, so liminf |f_l(t)|^(1/l)>=3/4: it is bad. The positive
measure lemma therefore implies the real good set has measure zero,
although it contains a dense countable set. This example can be
embedded as normalized regular coefficients in a sufficiently small
common spatial ball, exactly as in Test 1.

Thus even finding one bad complex parameter in the canonical family
would not exclude every good real parameter. In particular it would
not itself prove the original fixed-plane goal.

## Actual candidate and first unclosed input

Before freezing, independent reviewer final_scope_audit found a real
scope error in the first mixed-jet-radius formulation: it lacked the
gate C_n(T)<infinity for every n,T. The original proof and statement
are retained as the V1_MISSING_FINITE_JET_GATE files. The correction
adds the gate in Section 6 and Statement5; the all-or-null theorem in
Section5 is unchanged. This is an author-candidate repair, not a
native-verifier verdict or an unreported change to frozen material.

The exact counterexample is a constant parameter family
U_t(x)=exp(i|x-a|)/(4pi|x-a|), where the real center a lies outside
the closed reference annulus and farther from the origin. The identity
radial map satisfies the local analytic hypotheses. Every positive
parameter jet is zero, so the unguarded limsup would give R(T)=infinity.
But the constant field has a genuine source pole at a. Its regular
expansion near the origin cannot extend entire, since such an extension
would agree by unique continuation on R3 minus {a}, contradicting that
pole. Hence C_0(T)=infinity for some T. Omitting a finite number of
infinite seminorms from a root limsup cannot cure their obstruction.
The actual canonical jets are all entire individually, so this repair
does not change the intended canonical application.

The proposed gauge's existence/all-jet matching is being checked by
other work. This manuscript assumes those facts only in Section 7.
No local spectral argument has been used to assert a global field.
The actual finite-N formulas, including alpha_(n,1m)=0, were fully
read in the frozen FINITE_ORDER_REALIZATION.md. The degree-l normal
loads must enter exactly through its Cramer formulas; they cannot be
replaced by Test 1 or another hostile load.

Once that gauge exists, a new conclusion is automatic: its actual
outgoing jets converge in all sufficiently exterior physical norms
and in far-field C^m, with the common local analytic parameter disk.
The outgoing regular completion is jointly entire/Herglotz as well.

The unresolved quantity is the actual C_n(T) in (6.1), or the actual
adjoint functional (2.6) at a specified complex parameter. A rigorous
upper bound uniform in n at every T proves a common global incidence.
A rigorous rate above the local-disk Cauchy threshold, or a bad
complex-parameter degree subsequence with full remainder control,
establishes the measure-zero alternative. Neither has been found in
this bounded task. The known non-Herglotz v2 remains globally entire
and is therefore insufficient to settle this stronger range question.

No numerical coefficient probe was run: finite numerical values could
not establish the required double asymptotic or whole-series remainder.
The next meaningful calculation must address actual canonical loads
uniformly in n or a certified complex-parameter Cauchy density.
