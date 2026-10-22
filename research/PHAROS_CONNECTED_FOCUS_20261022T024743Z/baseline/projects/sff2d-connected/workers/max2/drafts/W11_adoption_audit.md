# W11 independent adoption audit — max2 — 2026-10-21

Completion: accepted first submission as fact_id 0cd40f0fda527b7d;
verdict correct, no critical errors, gaps or repair hints. The audit below
is preserved as the pre-submission assessment. Complete round report:
../../../worker_report/max2/20261021T154715Z.md. Serialized turn RELEASED.

Status at preparation: independently adopted complete candidate, not yet a fact.
Original author: max; complete GM d622fb3d2db8610e. Proposed and retained
predecessors: 459d8bd60c5aab79 and 51d952a7eaff5c6e only.
The current TASK assigns max2 the sole serialized native gate and necessary
same-candidate repairs. No additional actor or computation has been used.

## Scope and native inputs

The adopted statement first states (S), with the precise finite list of bounded
strictly convex analytic Jordan bodies and compact similarities, then (T), the
complete signed-pressure consequence for the SAME sequence of 459d.
The original coefficient-one incident plane, material-to-fluid normal,
independently solved physical fields, physical k,d, exact zero-weight rows,
and the full real phase matrix remain. No family is reselected for the pressure
weight. The fixed small t_* is positive independently of K, with fixed lower S_*.

Read exact current statements of both predecessors through fact_get.
459d supplies the quantitative sequence and glancing jets, not a signed
pressure result. 51d supplies its whole-wall normalized L2 estimate, not the
new weighted shadow estimate. fact_search found no duplicate of (S)+(T).
Existing W10 a857 has fixed positive exponent loss and is not a predecessor.
The prior accepted common-loss theorem45afb is outside this candidate.

## Independent checks and adopted clarifications

1. Multiplying P_K by A yields the exact divergence-form pairing with real
ds dt norms. The three terms in -Im B_K are nonnegative, including the
positive K^2 kappa t mass. Periodic and Dirichlet boundary terms vanish.
The split at (K^2 kappa_min)^(-1/3) gives the stated Airy inequality.
L2, normal derivative, tangential derivative and H2 inverse powers are,
respectively, K^(-4/3), K^(-2/3), K^(-1/3), K^(2/3).

2. Existence is supplied by the coercive form (i+cK^(-2/3))B_K, not by
injectivity alone. I explicitly identified the RHS and Lax--Milgram use.
For differential regularity, exp(i*pi/3) rotates the two divergence
coefficients omega^(-2)A and A^(-1) into a uniformly accretive sector;
the differential H2 constant is independent of K after moving the mass
term to the right. The coercivity constant for the full Helmholtz form
may depend on K, which causes no error.

3. The Lipschitz distance is mollified at N^(-1), N=K^(1/3).
Phi'=O(gamma N), Phi''=O(gamma N^2), hence conjugation costs
O(gamma)+O((gamma+gamma^2)K^(-2/3)). The factor order
P_K^(-1)(I+B_Phi P_K^(-1))^(-1) is correct.
Gamma is fixed before any logarithmic cutoff choices.

4. The complete outgoing single-layer source uses the unchanged actual q
and the minus sign. Convexity gives the radicand a strictly positive
imaginary part. Rotating real positive normal r to omega t crosses
neither zero nor branch cut. At fixed depth, the kernel is a polynomial
times exp(-cK), and only ||q||2<=CK is needed.

5. I expanded the compressed sectorial trace/domain step. Locally the
squared distance factors into two analytic simple roots
v_+=ir+O(r^2), v_-=-ir+O(r^2), lying in opposite half-planes for
r=omega t. The local Hankel kernel is a_K(D)log D+b_K(D).
After factoring the logarithm, derivatives are Cauchy integrals with
smooth amplitudes. Integration by parts and subtraction of the value
at Re z show smooth one-sided limits, with the same half-plane
labels as real exterior approach. This proves qualitative H2
membership and the physical exterior trace at every fixed K.
No analytic extension of the density, frequency-uniform derivative
bound for q, or uniform analytic radius of the physical field is used.
The derivative factor omega is retained. The subsequent inverse
estimate, not this qualitative regularity argument, supplies uniform
frequency control.

6. I wrote the entire scalar cutoff commutator. The operator has no
mixed normal/tangential second derivative. The four residual classes
are complete: thin normal plane strip O(K^(3/2)); tangential transition
O(K^(7/6)); fixed-depth shadow plane polynomial times exp(-cK^(2/3));
complete outgoing layer polynomial times exp(-cK). Normal first-order
coefficient terms and eta_1-eta_0 are included. The weighted H2 trace
is K^(13/6), so dividing by K and squaring yields K^(7/3).
Uniformity is only over the explicitly stated finite reference list,
compact similarities and incidence directions.

7. The preprint and published Airy statements are distinguished.
ER06 keeps alpha explicit, with normalized exponent
-1-min(2P/3,Q+1/3). ER09 suppresses alpha in its display and gives
-1-min(2P/3,Q). I use the weaker published rate for fixed arbitrary
accuracy, with direction-uniform provenance from ER06.
The conservative DGS07 P=1,Q=0 remainder O(K^(-1)) suffices for
the illuminated estimate; the p=1 term is retained.
DGS's Fock exponential is not substituted for an actual-current
remainder. Its actual shadow theorem and source-location interpretation
are not premises of W11.

8. The choice order is gamma,lambda; then
T<=min(1,gamma/4,lambda/4); then D,M with
2(gamma-T)D>=8 and M>TD+3; then fixed P,Q.
No order grows with K. The fixed physical charts include the logarithmic
strip. Tail exponent7/3-2(gamma-T)D<=-17/3 and strip squared
remainder exponent -2M+2TD<-6 give the stated O(K^(-5)) norm.

9. The pressure argument uses the absolute complete shadow bound
C_Z[N^(-4)+N^(-3)/sigma]+O(K^(-5)), for both |w|^2 and w^2.
I included the Cauchy--Schwarz factors necessary for any square-difference
transfer; a squared error is not itself a linear pressure error.
Two-path cross terms remain in the full current. Only the explicit
illuminated GO complex square is averaged by integration by parts.

10. The two endpoint signed factors yield
F_r(z)=z sinh(2rz)/(2r^2)-3 cosh(2rz)/(4r^3).
I made the two-parameter geometric error explicit as
C_Z[sigma^(-1)+E_K+sigma E_K^2]+C_Z sigma^4 exp(-c sigma).
The GO chi bound is O(sigma/K) at endpoints, with the middle arc
bounded absolutely. The derivative margin is
partial_r F_r>=11/(16r^4), hence 2(F_(1+epsilon)-F_1)>=2c_epsilon.
The complete error is C_Z[t^3log(2+1/t)+t^4]+omega_Z(S)+o_K(1).
Choose t_*, then S_*, then K_*; all are fixed in the required order.

## Reading ledger and literature grounding

Read fixed PROBLEM and current expert_guidance/GUIDANCE, including source
restrictions. Read the complete author candidate from GM, full244-line
author report20261021T145127Z, full355-line logarithmic_glancing_primary_source_audit,
and full364-line w11_actual_source_bridge_audit. Both audits are advisory,
not correctness premises.

Primary reads this round:
- ER06 institutional text pp.3-5: actual source representation, unit-plane
current, full parameterized Theorem2.1(2.12)-(2.13).
- ER09 published text pp.277-282: physical normal-current setup,
interior-resonance discussion, symbol definitions and Theorem2.1,
Corollary2.1/Remark2.1 with the published remainder exponent.
- DGS07 published §2 and §5, including Theorem5.1, Remark5.2,
Corollary5.3 and full matching proof through (5.15).
- NIST DLMF10.17: outgoing Hankel sector and derivative expansions;
10.2.2/10.8.2: convergent series yielding analytic-plus-log kernel.

A targeted native arXiv-theorem search returned unrelated statements.
No arXiv identifier is manufactured. Institutional/publisher pages and
NIST primary pages were checked narrowly; saved primary texts supplied
the theorem bodies. No remote AppendixA.2 search was repeated.
Harge--Lebeau, Popov and Laubin were read only through the two designated
source audits this round; their printed theorems are not premises of
this proof. The direct energy construction is proved in the adopted text.

## Remaining arrow and disposition

No concrete failed-adoption point remains after these clarifications.
This is my assessment, not verifier acceptance. The whole adopted
statement/proof/external_refs and this audit will be published in one
GM proof_attempt before the sole native call.

If accepted, the first remaining forward-cone arrow is a complete signed
comparison beyond t_*; even below T the present error need not preserve
the geometric gap. Max owns the distinct Fock-profile consumer.
Other directions and the intermediate range before the all-direction
tail are not covered. Global S_W and the original fixed-single-wave
uniqueness target remain unsettled. No new physical counterexample is
constructed and no historical theorem is re-audited wholesale.
The complete timestamped report and explicit RELEASE follow the verdict
or a decisive adoption failure, then this round stops per TASK.
