# max3 continuation audit — sharp curvature action

Date: 2026-10-21 16:34:40 UTC (2026-10-22 Asia/Shanghai).
Status: complete revised author candidate, **UNVERIFIED**.
Current route worth continuing: **yes**.

## Work completed this round

The current TASK was read at the start and re-read after the proof pass;
it is still the sharp-action assignment and still explicitly forbids
fact_submit without a later serialized assignment. The previous round
had already completed GM9f2d3edc60687df3 and its 1027-line report.
That work was recovered rather than silently restarted.

Fresh fact retrieval found that W12 has now been accepted as
**4a6b18fc73ef4082**, with predecessors 459d8bd60c5aab79 and
0cd40f0fda527b7d. Automatic verification GM71980477b88ac801 records
a correct verdict. Max2's release finding GM7058d1c9fe35d395 confirms
its completed task. This acceptance updates the mathematical consumer,
but it does not allocate max3 a verification turn.

The revised source candidate is **GM7d16dcb69786a56e**. It retains
the original bound

    integral exp(2(1-eta)K^(1/3)Gamma)|w|^2 ds
                                     <=C_eta K^(7/3)

for every fixed 0<eta<1, uniformly in incidence on the exact finite
analytic positive-curvature compact-similarity family. The proof is
for the complete actual coefficient-one plane current and the minimum
of both curvature actions. Its full statement, proof, native
predecessors and external_refs are in the GM record and in the v2
payload. The original candidate, metadata and report remain unchanged.

## The mathematical revision

The two real multiplier tests remain psi=kappa^(2/3) and psi=kappa t
for the exact complex-density equation. The new ordering makes the
full-frequency control explicit before invoking the sharp Airy gap.
With H,D,T,S,V,R and E defined in the proof, the coarse estimates are

    E=T+S+K^2V<=C(K^(4/3)H+R),  D<=C(K^2H+R).

They use only the exact real and imaginary equations and fixed Young
inequalities; they do not assume the desired inverse. Inserting them
back into the real tests gives

    D<=(1+Cb)K^2H+C K^(4/3)H+CR,
    S>=K^2V-C K^(2/3)H-CR.

The second estimate supplies the additional curvature potential that
the raw imaginary form lacks at unrelated tangential frequencies.
Their combination gives the explicit final inequality

    c(1-C_*b)[T+2K^2V]
       <=2(1-eta)lambda(1+C_*b)K^(4/3)H+CKH+CR.

All constants here are independent of the collar width b<=b_0, eta
and K; no thin-cylinder elliptic constant is used at this stage.
The exact Dirichlet Airy form bound gives
c[T+2K^2V]>=2lambda K^(4/3)H.
Choose a fixed b_eta with C_*b_eta<=eta/4, then K sufficiently large.
The remaining CKH error is strictly below the K^(4/3) scale. This
yields the proposed full-domain inverse estimate
||Q^(-1)||<=C_eta K^(-4/3). Its H^2 estimate and the actual source
transfer retain the polynomial exponent 7/3.

This replaces the older nested small-parameter absorption with an
explicit derivative bootstrap. It is a strengthened proof presentation
of the same substantial result, not a separate elementary fact or a
claim that an accepted theorem has been improved.

## Exact accepted consumer and dependency audit

The consumer now invokes accepted **4a6b18fc73ef4082**, part D.
Its premise is exactly the weighted action bound for both rescaled
actual currents, with any finite polynomial exponent. Its conclusion
is exactly full actual-shadow tightness on every compact
[t_0,T_0] contained in (0,t_c(r_+)). Its part A then gives the complete
canonical matrix limit with the accepted normalization.

The new proof checks the physical scaling directly:
u_j(y)=U_j(Ly), K=kL,
K^(-1)partial_nu u_j=partial_nu U_j/k=w_j.
The rescaled bodies stay in the fixed list B_+,B_- with scales [1/2,2],
their arclength is ds_Y, and their curvature is rho_(K,j)^(-1).
Thus the actions, both tangencies, complete currents and sequence are
exactly those in accepted4a6b. No plane phase or amplitude changes.

The accepted W12 geometry supplies
(1-eta)Gamma-t d.Y>=c ell-O(E_K^2) for a fixed subcritical compact
interval after eta is fixed. The remote tail then has exponent
7/3+4/3-2cD=11/3-2cD at ell>D log K/N. The logarithmic-strip
matching is already part of the accepted consumer; it is needed
because a polynomial bound at ell>R/N alone does not give tightness.

The independent beta*(-Zeta'_shadow) lower-rate argument, direct
reference-body geometry proof, and external ER/DGS matching are
preserved in v1. They are no longer load-bearing unverified steps in
v2: the exact corresponding consumer is now a verified predecessor.
No claim is made that these old arguments were rejected or false.

Native predecessor uses:

| Accepted fact | Exact use |
| --- | --- |
| 0cd40f0fda527b7d | Exact complex-normal operator/domain, unweighted inverse and H^2 estimate, actual outgoing-layer attachment, sectorial traces, complete cutoff construction |
| 51d952a7eaff5c6e | Actual unweighted normalized current bound, hence ||q||_2<=CK |
| 459d8bd60c5aab79 | Same fixed physical balanced sequence and its exact geometric scope |
| 4a6b18fc73ef4082 | Sharp-action-to-tightness implication and the accepted complete profile consumer |

No author finding is cited as an accepted predecessor. The present
coercivity argument and actual-source theorem remain one unverified
whole. Their internal scalar estimates have not been split into facts.

## Stress and scope checks

The raw imaginary-form shortcut was re-derived: frozen tangential
frequency |xi|=sqrt(3)K lowers its critical ratio by
2^(2/3)/sqrt(3)<1. The revised real forcing terms explain why this
test does not defeat the full estimate. It is not an actual-source
counterexample.

The frozen first Airy mode also shows why eta=0 is not covered by this
inverse mechanism: its real and imaginary parts cancel at the stated
glancing shift. No physical endpoint obstruction is inferred from
that model.

The smoothing uses the action coordinate, preserving the exact slope
|Phi'|<=(1-eta)lambda N kappa^(2/3), with |Phi''|<=CN^2 and a bounded
weight error. Both glancing endpoints and the minimum-action switch
are included. The source proof retains every scalar-cutoff product,
the complex density A, the actual single-layer density, both paths,
and all actual phases. Positive curvature, convexity and analyticity
remain auxiliary hypotheses, not additions to the original problem.

No new shadow lower bound, cap eigenvalue estimate, phase separation,
supercritical signed comparison, all-angle/all-weight pressure result,
or original uniqueness theorem is asserted. The scalar sign work
belongs to max and is not duplicated.

## Reading ledger for this continuation

- Current TASK.md, fixed PROBLEM.md, expert_guidance/GUIDANCE.md including
  do-not-cite/version directions; TASK re-read after drafting.
- Own local notes/events and the complete previous v1 manuscript,
  payload and four-reference metadata; previous audit/history retained.
- Fresh native fact_get for 0cd; exact proof sections 1 and 3 then read
  separately from the one known fact file to inspect all domain/source
  terms without truncated output.
- Fresh full statements of 51d and 459d.
- Fresh full statement of 4a6b; exact proof sections 4, 8 and 9 read
  from that known fact file. The accepted canonical normalization is
  used through its statement, without repeating its independent proof.
- Indexed GM retrieval for the previous plans, complete candidate,
  raw-form stress test, main's sharp-action guidance, W12 verification
  and max2 release. Relevant full entries were fetched individually.
- The opening 180 lines of the shared sub3 sharp-action audit were
  re-read, including its precise HL spectral/weight mismatch. Its
  complete primary-paper reading was already recorded in the prior
  round; this round does not claim to have re-read that whole PDF.
- NIST DLMF9.2,9.9,9.7 reopened; exact equation9.7.5 and its sector
  checked directly. The only new candidate's direct external
  mathematical input is the Airy ODE, real zero ordering and positive
  real-axis asymptotic. The Dirichlet form inequality is proved inside
  the manuscript.
- Skills used: query-memory, obtain-immediate-conclusions,
  search-math-results, direct-proving. The existing plan and stress
  tests were reused. No new broad literature search or repeated
  inaccessible DGS Appendix A.2 search was undertaken.

## First unpaid arrow and recommendation

The first unpaid arrow in the fact graph is acceptance of this whole
new sharp-action actual-source theorem, with its novel coercivity
proof and the accepted source/consumer interfaces at the stated scope.
No additional author-level analytic gap was identified in this audit,
but that judgment is not a verifier verdict.

Recommendation: **continue, yes**, by giving this whole v2 candidate
one serialized verification turn when main schedules it. TASK
preserves the prior general physical-application package
GMde9b90e91fe73c7c as next priority after W12; this continuation does
not reorder that priority. Max2's release alone is not authorization
to submit. Do not re-prove accepted W12, split the energy identities
into gates, or infer a global shadow lower/phase conclusion.

If accepted, this candidate closes the assigned source interface for
the full compact-subcritical W12 range. The global shadow lower/phase
and supercritical comparison still require separate mathematical work,
and the original uniqueness problem remains open.

## Operations and deliverables

No fact_submit was called; no turn was held; no new agent, Goal,
mathematical computation, account/model change or outward publication
was used. File parsing and document synchronization were text handling,
not mathematical computation. The no-new-route boundary was respected.

Published full candidate: GM7d16dcb69786a56e.
Preferred revision: drafts/W_action_sharp_actual_current_v2.md.
Matching payload: drafts/W_action_submission_candidate_v2.json.
Direct-reference metadata: drafts/W_action_external_refs_v2.json.
Earlier complete candidate: GM9f2d3edc60687df3, preserved.
Earlier priority M package: GMde9b90e91fe73c7c, preserved.

