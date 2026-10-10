# Dependency, scope, and minimal logical tests

Status: AUTHOR AUDIT, not independent review and not verifier acceptance.
Candidate: planar_third_angle_statement_v3.md with its complete proof.
It supersedes the circular v1 and planar v2 special-case candidates.
The orthogonal-loop v2 is a separate candidate. Here c=f_1,rhorho,
f_2,rhorho=eta c, beta_j=f_j,rhorhorho, lambda_j=f_j,rhorhorhorho,
eta=cos(3alpha), and
Lambda=lambda_2-eta lambda_1-2sqrt(3)c(beta_1+beta_2).

## Carrying obligations

| Obligation | Exact role | Treatment |
|---|---|---|
| Equal FF4 fields agree in E | Supplies lawful common jets | Outgoing spherical-harmonic expansion and interior harmonic-lift continuation, written in proof section 1 |
| Own-wall smoothness | Gives every one-sided boundary derivative | Precise local elliptic regularity statement and flatten/difference-quotient bootstrap in section 1; no crossed H3/2 trace assumption |
| Finite boundary order | Ensures a least normal degree for each nonzero phase projection | Full weighted-frequency proof in section 5, internally reproduced rather than cited from an unverified archive |
| Planar tube and conjugation | Exposes the first q=3 resonance | Exact metric operator, including variable-curvature longitudinal coefficients, differentiated in section 2 |
| All possible leading m | Avoids a finite-order cutoff | Quantified derivation for every positive multiple of three, sections 2--3 |
| Periodic real dimension bound | Prevents two independent physical phases | Elementary interval inequality and integrated Wronskian, proved in section 4 |
| Original plane source | Makes every nonzero real projection nontrivial | Sin(kr-theta)+O(1/r) on the actual own exterior, section 1 |

No accepted graph fact is used as a predecessor. A fact_search at the
start of this work found only the two accepted N/algebra facts, neither
of which supplies this result. R007/R033 is a source for the reproduced
finite-boundary-order argument, not a fact citation. The queued payload
therefore has an empty predecessor list. Verification is required before
using any conclusion downstream.

The standard boundary regularity, harmonic analyticity and outgoing
uniqueness inputs are documented in PDE_SOURCE_ADDENDUM_20261010.md,
with actual primary-source reading and hypothesis checks. That addendum
is appended to the queued proof and its three source records are passed
in external_refs. The new finite-order, polynomial and periodic estimates
are written internally. This audit does not confer correctness.

Literature comparison only: Fernandez-Bertolin, Grochenig, Jaming,
arXiv:1711.05520v2, Theorem 4.1, was reread at the exact saved text,
literature/papers/1711.05520v2.txt, lines 754--878. It treats a genuine
full-neighborhood Helmholtz solution and an irrational normal angle.
Neither condition is asserted for our physical common jet. Its leading
harmonic idea motivates the rational resonance but its theorem is not
a predecessor. The theorem-search query for common rational nodal sheets
returned mainly unrelated hits and that paper's irrational-angle
Corollary 3.4; this is weak search relevance, not evidence of novelty.
A standard regularity search returned no primary result used here; the
exact Hunter chapters and CWGLS source were then read directly.
World novelty remains UNKNOWN.

## Minimal checks of the proposed mechanism

These are tests of proof steps only, not target counterexamples or a
new physical fixed-family construction.

1. **The sign is not optional in the periodic argument.** For a circle
   of radius R, choose an allowed degree M in 3,6,9,... and an integer
   N>=1. The constant positive fourth-jet combination

       Lambda=3 sin(alpha)(N^2-1/4)/[R^3(M+1)(M+2)]

   makes the necessary equation at M equal to a''+(N/R)^2 a=0.
   Its periodic real kernel has dimension two, with generators
   cos(Ns/R), sin(Ns/R). This refutes extending the scalar
   one-dimensional-kernel conclusion after removing Lambda<=0.
   No realization by complete obstacle scattering is claimed.

2. **One real mode can survive the negative sign.** For a circle and
   an allowed degree M, take

       Lambda=-3 sin(alpha)/[4R^3(M+1)(M+2)].

   At degree m the constant potential in the equation for a is

       [1-(m+1)(m+2)/((M+1)(M+2))]/(4R^2).

   For m=M it is zero and the periodic kernel consists of constants.
   For m<M it lies strictly between 0 and 1/(4R^2), so it is not an
   integer-square periodic frequency. For m>M it is negative, which
   permits no nonzero periodic solution. Thus there is exactly one
   allowed leading degree and one real amplitude at the scalar level.
   The theorem must use phase independence, not assert that all real
   local solutions have been excluded.

3. **A low-order independent algebra check.** At m=3 the particular
   polynomial in section 3, in the zero-second/third-jet special case, is

       P=B[(21/80)x^5 y+(1/8)x^3 y^3-(11/80)x y^5].

   Two differentiations give Delta_xy P=2B x(3x^2y-y^3). At the ray
   alpha=pi/3 it has value -3 sqrt(3)B/320, matching the general value
   B sigma sin(alpha)m/[8(m+1)(m+2)]. This checks the sign of the
   fourth-wall combination. The proof itself covers all m and does
   not rely on this single instance.

4. **Units and orientation.** K has units length^-1; Q and Lambda/K
   have units length^-2, as required by the s-equation. Reversing the
   binormal sends alpha to pi-alpha, eta to -eta, lambda_1 to
   -lambda_1 and lambda_2 to itself (after reversing the second
   fiber parameter); c and beta_1+beta_2 both reverse sign. Therefore
the matched second-jet condition and Lambda are unchanged. Reversing the
   arclength orientation leaves the second-derivative and periodic
   conditions unchanged. The stated coordinates fix every sign.

## Coverage and first missing arrow

New covered original objects, conditional on acceptance: original pairs
with an exposed planar positive-curvature loop satisfying the printed
pointwise curvature bound, constant pi/3 or 2pi/3 angle, matched
second fiber jets f_2,rhorho=eta f_1,rhorho, and Lambda<=0. The second,
third, and fourth coefficients may vary around the loop, and higher
jets are unrestricted. The
complete bodies need not possess any symmetry or analytic boundary.
Circle loops are included automatically by the curvature condition.

Neither CB nor the old constant-rational-angle conclusion implies
these extra hypotheses. No simple Dirichlet eigenvalue is assumed.
All hidden fluid and all actual source traces are preserved through
the original U_1,U_2; no new physical body, filled pocket, or incident
wave is introduced. The argument does not prove anything for loops
failing its stated conditions.

The first missing arrow is a comparable restriction controlling the
actual source for arbitrary rational-angle loops, including nonplanar
curves, unmatched second fiber wall jets, and geometry for which
the resulting periodic equation admits more than one real leading
mode. General X, CB, and SC remain UNRESOLVED.

## Verification schedule

The current local TASK still gives no fact_submit turn to max2. The
capacity file control_notes/X_VERIFIER_SLOT_RELEASED.md, read at
16:50Z, explicitly requires this round to end, main to read its report,
and the replacement TASK to be successfully installed before submission.
No verifier has been started by this worker. The complete payload is
queued for main's next explicit assignment. Acceptance must include a real
nonempty fact_id, no write_error, exact fact_get(with_proof=true)
readback, saved verify_log/trace, and predecessor audit.
