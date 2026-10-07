# Joint mathematical campaign after the first independent freezes

```text
TASK_ID = JOINT-001-PHYSICAL-RESIDUAL-AND-PURITY
DATE = 2026-09-08
CAMPAIGN = 87
A_PARENT_ISSUE = 89
B_PARENT_ISSUE = 88
A_FROZEN_PR = 91
A_FROZEN_HEAD = 7f5cc78f0e17cbf74f0ebca7e8949383b44be066
B_FROZEN_PR = 92
B_FROZEN_HEAD = c7699df4c96d5c1101f5832fe42ac9f493e4d1f7
REVEAL_STATUS = ROOT_AUTHORIZED_FOR_THE_TWO_FROZEN_PACKAGES
PRIMARY_RESEARCH_DEVICE = B
A_LOCAL_REASONING_PRESET = Astra / ultra
B_LOCAL_REASONING_PRESET = Astra / max
MODE = LONG_HORIZON_RESEARCH_WITH_FRESH_NONAUTHOR_ATTACK
NEW_MICROTASK_ISSUES = NOT_REQUIRED
NEW_AUTHOR_BRANCHES_OR_PRS = NOT_REQUIRED
MATHEMATICAL_PROMOTION_BY_THIS_ISSUE = NONE
MERGE = NOT_AUTHORIZED
```

## 0. Decision and source discipline

The first independent A/B discovery phase has served its purpose. Preserve both exact snapshots and enter a coordinated, explicitly post-reveal phase. Do not rerun two isolated full-conjecture surveys, and do not simply concatenate the two candidate reports and call the result a proof. No local process is started or stopped by this Issue. If A has already resumed, save its current work at a safe checkpoint before importing the new material; preserve its pre-reveal provenance. Do not kill a live job or discard uncommitted work.

The root has read the A scoped statements, B consolidated report/index, the C9 formal endgame, C10 smooth-realization argument, C13 phase chart/propagation obstruction, selected finite-fiber arguments, the informal purity/compactness note, and the actual selected Lean source. This is mathematical synthesis, not a completed 442-file byte replay, full nonauthor audit of 43 assertions, or a fresh Lean build. Actual candidate correctness and literature novelty remain separately auditable. The 25 accepted B requests are scoped author-side checks, not 25 independently promoted project theorems. B reports `git diff --check` exit 2 for preserved whitespace; do not rewrite evidence or label this a full test pass.

Primary pointers (paths are relative to each frozen package root):

A_ROOT = research/SPRINT-10D-20260905/A01/
- SCOPED_STATEMENT.md, SCOPED_PROOF.md, verification.json, RESUME.md.

B_ROOT = research/SPRINT-10D-20260905/B01/
- RESULT.md, PROOF_INDEX.md, RESUME.md, evidence/verification-map.json.
- proofs/primary/C7_seed_repair_v1/proof.md and C8_transversality_v1/proof.md.
- proofs/primary/C9_formal_jets_v1/proof.md, final formal-map/recursion sections.
- proofs/primary/C10_flat_family_v1/proof.md, smooth realization and full-composition countermodel.
- proofs/primary/C12_phase_geometry_v1/proof.md.
- proofs/primary/C13_phase_chart_obstruction_v1/proof.md.
- proofs/secondary/candidate_angular_v1/proof.md, candidate_phase_v1/proof.md, candidate_toroidal_seed_v1/proof.md, candidate_toroidal_bridge_audit_v1/proof.md.
- attempts/primary/consolidated/purity_compactness.md (AUTHOR_ONLY, not one of the 25 native accepted requests).
- formalization/lean/RHKernel.lean and its build/axiom/review evidence. The formalized theorem is exponential-polynomial nonvanishing, not nonlinear residual correction or the full scattering conjecture.

The uploaded historical R000 report is a time-bounded byte/scope audit. Its former G-001 evidence gap does not revoke subsequent merged G-001--G-004 repairs. Do not restart old evidence administration. After the A/B comparison is recorded, controllers may retrieve a specific historical source needed for an actual dependency, with exact provenance and status; do not indiscriminately feed all legacy narrative to new proof workers.

## 1. Joint mathematical assessment

Both independent packets recover phase independence/spectral multiplicity, nonzero phase winding in each nonzero-field component, and an auxiliary analytic reciprocal unitary operator admitting a point-mass difference kernel. Agreement is useful for prioritization, not proof by vote or a novelty certificate. A's angular no-go does not rule out physical obstacle realization; B's toroidal auxiliary field meets the winding restriction and therefore shows why that restriction alone does not force a contradiction.

B develops a materially different nonlinear-construction chain:

exact auxiliary degree-0/3 annular seed -> failed original first variation -> repaired amplitude/phase compatibility -> simple crossing and formal coefficients of all orders -> smooth actual obstacle families with far-field discrepancy flat at zero for a mixed incidence.

The exact target is still separated by TWO gates:

G_EXACT: obtain exact nonzero-parameter equality, not merely flat discrepancy;
G_PURE: eliminate the auxiliary incident component while retaining distinct admissible obstacles and exact equality (or an admissible noncollapsing compact limit).

A's all-mode incoming requirement and B's G_PURE describe the same unresolved physical-incidence requirement in different coordinates. They must be integrated, not counted as independent progress. Neither finite/countable fibers nor absence of certain finite-source ansatzes supplies uniqueness for the original class.

## 2. Root-derived analytic lemmas to check, not assume

The following deductions are supplied as explicit working mathematics. They are not axioms or preapproved project theorems. A should challenge them before they become load-bearing. They introduce no new mathematical hypotheses into the terminal problem; each has its own scope.

### R1. The critical propagation width is exact for the diagonal outgoing transfer

In B's dimensionless spherical coordinates let 0<a<b, rho=a/b, eta=log(b/a), and P f have coefficients p_l f_l with p_l=h_l(b)/h_l(a). C13 proves h_l(r)=-i(2l-1)!! r^(-l-1) z_l(r), z_l(r)->1 at fixed positive radii; h_l has no positive real zero. Therefore there are constants 0<c<=C<infinity, depending on a,b, such that

c rho^(l+1) <= |p_l| <= C rho^(l+1)  for every l>=0.

The lower bound follows from the same asymptotic and the finite nonzero initial factors; it is not an inferred lower bound for the full coupled operator.

For ||f||_(s,sigma)^2=sum (1+l)^(2s) exp(2sigma l)|f_l|^2, direct termwise comparison gives

c rho ||f||_(s,sigma) <= ||P f||_(s,sigma+eta) <= C rho ||f||_(s,sigma).

Thus the diagonal propagation is an isomorphism between these different weighted sequence spaces. For physical analytic traces choose positive input width. This is not a bounded coordinate change in the equal-width spaces ruled out by C13, and it does not prove invertibility of the coupled phase derivative with its multiplications, real/imaginary mixing, finite-dimensional compatibility and moving geometry. C7's particular weighted Fredholm realization cannot silently be identified with every positive-width analytic realization.

At the actual seed, a≈0.7048047053, b≈6.9879900124 and eta≈2.2940274914. These decimal evaluations are descriptive, not interval certificates.

A further abstract consequence of C13: if the entire reduced derivative in a specified infinite-dimensional output space is the compact L plus finitely many finite-rank control columns, then it has no bounded right inverse either. Otherwise L_aug R=I would make the identity on an infinite-dimensional Banach output compact. Apply this only when the stated reduction and spaces genuinely match. A left-inverse obstruction alone must not be misquoted as ruling out all right-inverse or nonlinear-existence mechanisms.

### R2. C10's explicit approximate boundary traces are flat in any prescribed finite angular analytic width

This is a deduction from C9/C10, not a claim that their smooth-in-parameter family is parameter-analytic. Let Omega be a fixed bounded complex angular neighborhood, with closure in a slightly larger one. C10's cutoff/Borel curve X(t) is C-infinity in the Frechet space of entire angular coefficients. Outgoing extension is continuous into bounded holomorphic fields on fixed compact complex radial collars away from r=0, times that angular neighborhood: the fixed-radial Hankel quotient and its derivatives grow at most exponentially in l, dominated by the faster-than-every-exponential coefficient seminorms.

Consequently, for an interval depending on Omega, the realized complex radial graphs remain in those collars. Composition of the actual approximate common field with those graphs is C-infinity as a curve in the bounded-holomorphic sup norm on Omega. Every parameter jet of each boundary residual is the corresponding zero formal jet from C9. Taylor's integral remainder therefore gives

||e_a(t)||_(A(Omega)) + ||e_b(t)||_(A(Omega)) <= C_(Omega,N)|t|^N

for every fixed N, on a sufficiently small interval depending on Omega and N. The same conclusion holds in a strictly smaller exponential Legendre norm after the usual coefficient estimate. A should supply/check that coefficient estimate if used quantitatively.

This strengthens the starting regularity of the EXPLICIT APPROXIMATE boundary residuals only. The constants and parameter interval are not uniform as the angular width tends to infinity. It does not make the composed traces entire for any fixed nonzero t, establish analyticity in t, prove a nonzero-parameter inverse estimate, or prove that the corrected physical residual stays in the inverse range at every iteration.

### R3. Flatness does not by itself pay an exponential range cost

On l2 let (D_eta x)_l=exp(-eta l)x_l. Fix 0<sigma<eta and define r_l(t)=exp(-1/t^2)exp(-sigma l) for t!=0, r(0)=0. The curve is smooth and flat at t=0 in l2 and in every weighted norm of width strictly below sigma. Nevertheless D_eta x=r(t) has no l2 solution for any t!=0, because its unique formal preimage grows as exp((eta-sigma)l). This is an abstract diagnostic, NOT a counterexample to C10 or to obstacle scattering. In particular R2 may provide stronger initial residual widths than this example has; the still-open issue is stable nonlinear range preservation and repeated corrections.

### R4. A usable correction criterion must include propagation, leakage and the actual residual

For a chosen differentiable physical residual map F, x_n an actual admissible approximate configuration, r_n=F(x_n), and an explicitly constructed finite/regularized corrector R_n, set h_n=-R_n r_n. Then Taylor's exact integral formula gives

r_(n+1)=(I-DF(x_n)R_n)r_n + integral_0^1 [DF(x_n+s h_n)-DF(x_n)]h_n ds.

This identity includes high-mode leakage and the difference between the actual moving derivative and the seed derivative. Do not replace the first term by a spectral tail without proving the relevant commutation/defect identity.

For a precise Banach-space sufficient criterion, assume the entire segment lies in the domain of a common Banach map F:X->Y, the derivative is Lipschitz with constant K on all such segments, ||R_n r_n||_X <= M_n ||r_n||_Y, and ||(I-DF(x_n)R_n)r_n||_Y <= q_n||r_n||_Y. Then

||r_(n+1)||_Y <= q_n||r_n||_Y + (K/2)M_n^2||r_n||_Y^2.

If q_n+(K/2)M_n^2||r_n||_Y <= q<1 and sum_n M_n||r_n||_Y<infinity, the iterates converge in X and their residuals go to zero. If their limit stays inside the admissible physical chart and F is continuous there, it is an exact root. The proof is geometric decay for residuals and the Cauchy estimate from summable corrections. Completeness/continuity and physical admissibility at the limit are essential.

For analytic-scale or geometry-dependent spaces, prove a correctly modified version with explicit embeddings and total domain loss rather than pretending there is one fixed X,Y. C13 means an M_n may grow exponentially with resolution; its growth must be compared with this ACTUAL residual, not with an unspecified all-orders remainder constant. Defining a range norm by ||f||=||L^(-1)f|| is not progress unless membership and nonlinear stability in that range are independently proved.

## 3. Pure-incidence gate: a directly checkable obstruction and an alternative endpoint

B's `purity_compactness.md` is author-only, not one of the 25 accepted requests. It contains the following important calculation, which the root has checked algebraically and A must recheck with the chosen far-field convention.

Let F_s(p) be plane-wave far field of the ball of physical radius s/k. In the normalized zonal basis, its l=1 coefficient gives

||F_(a/k)(p)-F_(b/k)(p)||_(L2(domega/(4pi)))
>= sqrt(3)(b-a)/(k sqrt((1+a^2)(1+b^2))) > 1/k.

Here b-a=2pi, a<1, b<7, and the exact h1/j1 formulas establish the coefficient. The approximate numeric dimensionless value is 1.2601194984. Assuming the precisely instantiated smooth-domain continuity estimate, a fixed graph neighborhood of this pair retains a gap >1/(2k). Thus an exact mixed-incidence collision near this seed cannot be silently relabeled a pure-plane collision.

More directly the actual auxiliary regular seed is q_(0,v)(y)=-i h0(a)j0(|y|)+v h3(a)j3(|y|)P3(yhat.d), so q_(0,v)(0)=-exp(ia)/a. Normalizing the plane coefficient of I_t=(1-t)exp(i theta(t))q_(0,v(t))(kx)+t p to one gives

p+q_t,  |q_t(0)|=|1-t|/(a|t|).

No choice of v or unit phase removes this floor near t=0. This is incident-field algebra, not a prohibition on large/nonlocal continuation. C11's very large first derivative likewise does not prove global degeneration or impossibility; reparameterization alone cannot alter a geometric purity floor.

There are TWO legitimate terminal-construction strategies, not a mandatory single path:

E1. Construct exact mixed collisions and continue/transform them until the auxiliary part genuinely vanishes, with every admissibility condition preserved.
E2. Produce approximate pairs under incidences p+q_n with q_n->0, full far-field discrepancy->0, and geometries converging to two distinct smooth admissible limits in a topology supporting uniform exterior solution continuity. For example require bounded containing ball, specified convergent exterior-domain diffeomorphisms, admissible smooth limits, and a positive lower bound on symmetric-difference volume. Linearity plus continuity then gives exact pure-plane equality at the two limits. C10 at t->0 supplies neither q_n->0 nor this terminal sequence.

For any fixed pair, a useful non-circular pure-source target is the literal physical trace residual R_p(D_-,Gamma_+)=U_(D_-,p)|_(Gamma_+) on a separately specified smooth enclosing boundary. Under strict nesting and the standard exterior uniqueness hypothesis, R_p=0 gives an exact pure-plane collision directly. This is a legitimate construction branch, not a reduction of ALL possible collisions to strict nesting. Merely renaming it as a range/membership condition does not solve it.

## 4. Literature comparison, not imported closure

Ruland--Salo, arXiv:1708.06307, Theorems 2 and 3, distinguish exponential quantitative Runge costs from improved bounds when the target solution extends to a larger domain. Their setting assumes elliptic coefficients, bounded Lipschitz nested domains, connected complement and nonresonant outer Dirichlet problem. It is approximation for a linear PDE, not an exact nonlinear free-boundary theorem, and it does not preserve prescribed pure incidence automatically. Use it as a method/estimate comparison only unless every hypothesis and the actual conclusion are instantiated. Do not call C13 a finite-derivative loss and invoke a generic Nash--Moser name to fill the gap.

## 5. A/B assignments within ONE integrated campaign

### B / Astra max — main constructive work

Read frozen A and B through the stated source gate, then use the strongest already established parts without reproving an entire library. Treat R1--R4 as proposals to prove/check, not authority. Own the actual moving-geometry residual equation, propagated inverse/range estimates, and either E1 or E2 pure-incidence exit. Give one coherent end-to-end approach; first-order compatibility, more formal jets and another flat family alone are not the requested new deliverable. If the annular mechanism cannot meet an exact tested estimate or has no credible purity exit, pursue a materially different physical construction inside this same assignment, preserving the no-go and not silently assuming it away.

Do not restrict all exact fields to centered entire-angular continuation at nonzero parameters, since the delivered translated-ball test refutes that as a general physical requirement. Do not replace distributed/infinite outgoing fields by a finite real-source truncation without full error and admissibility control. Concentrate paid reasoning on the actual barrier rather than more bookkeeping or routine kernel formalization.

### A / Astra ultra — independent challenge and terminal gate

Use a new non-contributing audit context to test B's load-bearing C7--C13 chain and the author-only purity calculation in the exact scopes needed by B's proposal; do not require a fresh full audit of all 399 files before any mathematical exploration. Prioritize the weighted-space realization, formal-to-actual distinction, actual-derivative range, right-versus-left inverse distinction, nonlinear leakage, fixed-width versus all-width quantifiers, and geometric/pure-incidence limit. Check R1--R4 independently. Reproduce any certificate that becomes load-bearing before promoting it; keep missing evidence distinct from a false assertion.

Then develop a mathematically independent obstruction to the proposed physical correction or endpoint, or a pure-plane alternative. Do not simply reprove A's phase/spectral necessary conditions, and do not assume the contradiction that is sought. A's contributions remain author contributions and require separate nonauthor review if used in a final proof; A is not final independent auditor of a joint proof it helped generate.

### Coordination and stop rules

Each device performs many internal research/verifier/repair iterations but returns one consolidated update on its existing parent Issue/author PR. No forced four/six-iteration ceiling, no minimum token or wall-time spending, no unlimited same-error loop. Preserve a final-audit reserve and real runtime limits. Save RESUME.md and use supported continuation; no new dispatcher/daemon, model downgrade, paid API or extra purchases. Horizon is permitted only for a frozen important kernel after actual scoped verification; do not confuse its status with terminal coverage.

Branch single-writer remains: A appends only under A_ROOT on PR91; B appends only under B_ROOT on PR92. Put post-reveal work under a clearly inventoried `joint_epoch_001/` area, preserve the original snapshots by exact Git IDs, and never relabel it BLIND. Read the other side's FROZEN or expressly published integration update only; do not edit their branch or private running memory. Later major integration must freeze a new head and rerun nonauthor whole-chain verification.

An appropriate external result is: an exact terminal candidate; a genuinely controlled nonlinear theorem with its remaining purity gate explicit; or a specific tested obstruction/failed estimate that changes the main strategy. A standard theorem restatement, an additional formal order, or a circular 'realizable iff realizable' condition alone is not campaign completion. Genuine resource/input/user interruption remains a valid checkpoint. It is never necessary to pretend success to satisfy the duration goal.

## 6. Publication and authority

Post one consolidated update per device to its existing parent Issue, citing this JOINT-001, exact new HEAD, source reveal inventory, strongest actual result, residual/purity/compactness statuses, verifier and formalization status, current first gap, and replay evidence. No need to duplicate the original 399/43-file payload or regenerate all PDFs. Do not mutate canonical control, root handoff, old evidence, other-device files, CI/workflows, accounts or repository visibility. No self-approval or merge.

The root may now synthesize these two freezes; this Issue is the explicit reveal authority, not a statement that all candidate mathematics is correct. Final theorem promotion remains a distinct fixed-evidence decision under the unchanged charter.
