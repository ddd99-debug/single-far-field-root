# BATCH-02 discovery draft: phase periods in comparison chambers

**Status:** substantive mathematical draft; **no verifier-accepted result**. The original single-far-field uniqueness problem is unresolved. This package develops one mechanism, the conserved phase current, with exact adverse tests. It makes no novelty claim.

## Original target, with its quantifiers preserved

Fix k>0 and d in S^2 before any comparison. An admissible obstacle D is a bounded open subset of R^3 with one-sided C-infinity embedded boundary and connected exterior G_D=R^3\cl(D). Neither D nor its boundary need be connected. The incident field is exactly p_d(x)=exp(i k x.d), with coefficient one. The outgoing sound-soft total field U_D=p_d+U_D^s solves the Helmholtz equation in G_D, is zero on the whole boundary of D, and has a scattered part satisfying the Sommerfeld condition. The data are the complete complex far-field U_D^infinity(hat(x);k,d) for every observation direction.

The target is either to prove, for every admissible pair, that equality of these data for the same prescribed k,d forces D_1=D_2, or to construct one distinct admissible pair with exactly equal data. No additional geometry, topology, incidence, or phaseless interpretation is permitted. Neither resolution is claimed here.

## Carrying statement: phase-lift rigidity

Let n>=2, let Omega be a bounded open subset of R^n, and let u belong to C^2(Omega) intersect C(cl(Omega)) intersect H^1(Omega;C). Suppose (Delta+k^2)u=0 in Omega and u=0 on its entire boundary. No regularity of that boundary is assumed. For a connected component W of {u!=0}, a continuous real phase lift means a function theta:W->R with u/|u|=exp(i theta).

**Proved-in-draft:** every such phase lift is constant. If Omega is connected and u is real analytic and cannot be made real-valued by one constant phase rotation, then every W contains a piecewise C^1 closed loop gamma with

    integral_gamma Im(du/u)=2pi m,     m in Z\{0}.

The proof in the package also derives interior real analyticity for C^2 Helmholtz fields in R^3. No accepted fact_id exists for this statement: both allowed fact_submit calls returned a tool error without a verdict.

## Substantial derivation

Write a=|u| and J=Im(conj(u) grad u). On a lifted component, J=a^2 grad theta, div J=0, and

    integral_W a^2|grad theta|^2 <= integral_Omega |grad u|^2 < infinity.

Take chi_epsilon=h(a/epsilon), where h is smooth, zero below one, one above two, between zero and one, and |h'|<=2. Continuity and the zero values on the whole bounded chamber boundary make its support compact in W. Its weighted cutoff cost obeys

    integral_W a^2|grad chi_epsilon|^2
       <=16 integral_{epsilon<a<2epsilon}|grad a|^2 ->0.

Test div J=0 with chi_epsilon^2 arctan(theta). Cauchy-Schwarz bounds the cross term by pi times the square roots of the finite phase energy and the vanishing cutoff cost. Passing to the limit gives

    integral_W a^2|grad theta|^2/(1+theta^2)=0.

Thus grad theta=0. Local arguments show that Im(du/u) has periods in 2pi Z. If all periods vanished, path integration would construct a phase lift. Analytic continuation then rules out a constant-phase component when the field has no global constant phase. This proves the loop conclusion in draft.

The compact-support and limit arguments are given in full in COMPLETE_PROOFS.md. They do not integrate an unbounded or multivalued argument over the whole chamber without justification.

## Conditional connection to two obstacles

The comparison argument explicitly assumes that the exterior fields are continuous to the whole boundary with zero values there, have finite H^1 norm on bounded exterior truncations, and have the uniform far-field expansion

    U_j^s(r omega)=exp(i k r)U_j^infinity(omega;k,d)/r+O(r^(-2)).

These are the usual classical scattering setup properties; their derivation from a weak formulation is not supplied here. Given that expansion, a complete elementary spherical-moment proof in the package shows that equal far fields imply U_1=U_2 on H, the unbounded component of G_1 intersect G_2.

Set E_j=G_j\cl(H). For distinct one-sided obstacles, at least one E_j is a nonempty bounded open set. A connected component Omega of that E_j has boundary only on the original boundary of D_j or on accessible boundary points of the other obstacle. Equality on H and continuity therefore give U_j=0 on the whole boundary of Omega. This construction also accounts for bounded components enclosed by the union; it imposes no unproved regularity on boundary(Omega).

The exterior total field cannot have constant phase on any open set. Otherwise analytic continuation through connected G_j would make exp(-i c)U_j real everywhere. Along x_T=T e+((c+pi/2)/k)d, with e perpendicular to d, the rotated incident field has imaginary part one while the scattered correction tends to zero. This is a contradiction.

The phase-cutoff derivation therefore predicts, conditionally and still without verifier acceptance, a nonzero phase period in every nonzero component of every comparison chamber.

A concrete consequence is that each such loop must contain a point where |U_j^s|>1. If |U_j^s|<=1 on the loop, then exp(-ik x.d)U_j lies in the closed disk centered at one of radius one. Its nonzero points have positive real part, hence a single-valued principal argument and zero period.

The quantifiers of the resulting amplitude criterion matter: |U_1^s|<=1 everywhere in G_1 gives only D_2 subset D_1 for an equal-field competitor. The bound for both obstacles gives equality. No claim that arbitrary admissible obstacles obey this bound is made.

## Serious adverse tests

**Refuted-in-draft shortcut 1: simple connectedness of the chamber supplies the phase lift.** Let T be the first positive zero of sin(t)-t cos(t), which lies in (pi,3pi/2). On the smooth ball |x|<T/k,

    u(x)=(x_1+i x_2)[sin(k|x|)-k|x|cos(k|x|)]/(k|x|)^3,

with its analytic value at zero, is an exact whole-boundary Dirichlet Helmholtz field. Its interior zero set is an axis segment and a loop around that axis has phase period 2pi. The nonzero component, rather than the original ball, is the domain on which the phase lift is needed.

**Refuted-in-draft shortcut 2: plane incidence, radiation and flux conservation exclude phase winding.** For the original arbitrary k,d set

    A=(-sqrt(3)+i)/(4k),
    U(x)=exp(ik x.d)+A exp(ik|x|)/|x|,     x!=0.

Its outgoing correction has constant far-field A. Its complete zero set is the circle

    |x|=1/(2k),     x.d=(3-pi)/(6k),

and small meridional loops have phase period 2pi. Nevertheless, direct integration gives

    integral_{|x|=R} Im(conj(U) grad U).n dS
       =4pi(k|A|^2-Im(A))=0

for every R>0. The detailed rank, winding, Helmholtz, Sommerfeld and flux calculations are in COMPLETE_PROOFS.md. This is **not** an obstacle counterexample: the only zeros form a one-dimensional circle and cannot contain a smooth two-dimensional obstacle boundary; the origin is singular.

## FIRST unproved arrow and exact stop point

Read literally from only a weak interpretation of PROBLEM.md, the earliest unproved setup arrow in this package is

    the specified weak outgoing Dirichlet solution
        => pointwise boundary continuity, finite H^1 energy on truncations,
           and the displayed uniform far-field expansion.

These have been explicit hypotheses throughout, not facts imported from a search snippet. With the classical setup properties supplied, the first substantive unproved arrow toward full uniqueness is

    actual whole-boundary comparison chamber of an equal-data pair
        => at least one nonzero field component has a real phase lift
           (or another condition that excludes the proved-in-draft winding).

No argument for this arrow is known in the draft. The two tested weaker versions are refuted. A global scattered-amplitude bound would suffice, but has not been proved for the original admissible class. No exact pair satisfying the original counterexample criterion has been constructed.

The verification gap is separate: two fact_submit invocations failed at the tool level. There is no acceptance, rejection, verifier repair hint, or new fact_id to report. This handoff is a completed finite draft round, not a completed proof of the original theorem. Execution handoff status is WAITING_FOR_SAFE_BOUNDARY; only the engineering operator can later attest STOP_CONFIRMED.

## Files

COMPLETE_PROOFS.md contains the full written derivations, in dependency order, including all explicit gaps. The four numbered drafts preserve the incremental public work. PHASE_SUBMISSION_V1.json and PHASE_SUBMISSION_RETRY.json contain the full identical submitted candidate; PHASE_VERDICT_V1.json and PHASE_VERDICT_RETRY.json preserve the actual raw tool errors despite their historical filenames. SOURCES.md separates consulted search outputs from read proofs. RUN_RECEIPT.md records the actual review and execution status.
