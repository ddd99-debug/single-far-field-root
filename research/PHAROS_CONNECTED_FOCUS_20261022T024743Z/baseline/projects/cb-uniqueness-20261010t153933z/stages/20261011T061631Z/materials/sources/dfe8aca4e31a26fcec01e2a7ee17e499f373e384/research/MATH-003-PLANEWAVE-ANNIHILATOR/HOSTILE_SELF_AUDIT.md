# Hostile self-audit

## Audit verdict

```text
VERDICT = CHECKPOINT
FINAL_OUTCOME = PLANEWAVE_ANNIHILATOR_ROUTE_REDUCES_TO_FROZEN_WARD_GRAMIAN
GLOBAL_THEOREM_PROVED = FALSE
EXACT_PHYSICAL_COUNTEREXAMPLE_CONSTRUCTED = FALSE
ADVERSARIAL_VERIFIER = ACCEPT
```

The campaign conclusion is accepted only as a scoped checkpoint.  Any claim
of `UA_GLOBAL_001_PROVED`, any exact physical pocket, or any new annihilator
theorem is rejected.

## Independent proof plans and their first failures

### Plan 1 — positive radiation coercivity

**Plan.**  Kill the incident plane wave, apply Rellich to \(D_bu\), and use
the positive weighted far-field norm to force a contradiction on a pocket
wall.

**Verified part.**
\[
\|(D_bu)^\infty\|_2^2
=k^2\int_{\mathbb S^2}|b\cdot(\widehat x-d)|^2|f|^2.
\]
For the vector \(P_du\), this is exactly \(-2d\cdot P_D>0\).

**First failure.**  An isolated source-free pocket has zero full-boundary
flux.  A strictly nested outer wall instead has exactly the positive
obstacle flux by shell conservation.  Neither integrated alternative
controls the local Neumann trace or the affine range residual.  The scalar
wall flux also contains
\((b\cdot\nu)\operatorname{Im}(\overline q\,b_T\cdot\nabla_\Sigma q)\),
which has no sign.

**Verdict.**  ACCEPT the topology-correct balance; REJECT as a no-pocket
proof.

### Plan 2 — convexity or star-shaped wall sign

**Plan.**  Use the full boundary jet to sign the flux on a convex,
star-shaped, nested, or graph-like wall.

**Verified part.**  For
\(\mathrm{II}(\tau,\eta)=\langle\nabla_\tau\nu,\eta\rangle\),
\[
\operatorname{Re}\int_\Sigma
\overline{D_bu}\,\partial_\nu D_bu
=-\frac12\int_\Sigma
\big[\mathrm{II}(b_T,b_T)+H(b\cdot\nu)^2\big]|q|^2.
\]

**First failure.**  Convexity can sign this *real boundary term*, but Green's
interior volume term is
\(\int_G(|\nabla D_bu|^2-k^2|D_bu|^2)\), which is indefinite at an
eigenfrequency.  The radiating quantity is the *imaginary* flux, where
curvature cancels and the complex phase current remains.  Star-shapedness
controls \((x-x_0)\cdot\nu\), not \(d\cdot\nu\); on every closed wall the
latter changes sign.

**Verdict.**  ACCEPT the identity; REJECT the sign closure.

### Plan 3 — Hahn–Banach separator from an annihilated field

**Plan.**  Insert the outgoing field \(D_bu\) into the adjoint of
\[
Bq=(V_{DD}^+q,V_{\Sigma D}^+q)
\]
and obtain a nonzero functional separating the coefficient-one target.

**Verified part.**  The range of \(B\) is closed, and target nonmembership is
equivalent to a pair \((\lambda,\mu)\) satisfying
\[
V_{DD}^-\lambda+V_{D\Sigma}^-\mu=0
\quad\text{on }\partial D
\]
and having nonzero target pairing.

**First failure.**  \(D_bu\) is outgoing, while the adjoint kernel is an
incoming combined-potential condition.  Its trace
\((b\cdot\nu)q\) depends on the unknown physical density, and no jump-safe
construction supplies \((\lambda,\mu)\).  The Gramian is quadratic; the
separator must be linear, must annihilate the full range, and must have a
nonzero anti-incident sample at \(-d\).  The optical theorem controls the
different sample \(f(d)\), and \(T\ker V=0\) shows that resonance supplies no
cross-trace tuning.

**Verdict.**  REJECT at `CO1-ANN-AFFINE-SEPARATOR`.

### Plan 4 — exact matched construction

**Plan.**  Use a ball, cylinder, torus, or finite-rank model to construct or
refute the target configuration.

**First failures.**

- the complex ball–annulus model uses an \(L^2\) Herglotz density, so
  \(P_dh\) is not outgoing;
- the physical sphere has the required singleton and outgoing fields but no
  second concentric wall;
- cylinder and torus eigenfields have no physical exterior provenance;
- a finite-rank model tests logic but is not Euclidean scattering.

**Verdict.**  No matched countermodel.  `REFUTED_BY_EXACT_MATCHED_COUNTERMODEL`
is forbidden.

## Line-by-line attack ledger

| Attack | Recalculation | Result |
|---|---|---|
| \(P_dp_d=0\) | \(\nabla e^{ikd\cdot x}=ikd\,e^{ikd\cdot x}\) | PASS |
| scalar incident cancellation | \(D_bp_d=(ikb\cdot d-ikb\cdot d)p_d=0\) | PASS |
| far-field sign | \(\nabla u^s=(ik\widehat x)e^{ikr}f/r+O(r^{-2})\) | \(+ik\,b\cdot(\widehat x-d)f\), PASS |
| exterior normal orientation | outward normal of the truncated exterior is \(-\nu_D\) on \(\partial D\) | obstacle flux \(=+k\|g\|^2\), PASS |
| vector force constant | \(|\widehat x-d|^2=2(1-\widehat x\cdot d)\) | \(\|P^\infty\|^2=-2d\cdot P_D\), PASS |
| forward-direction trap | the weight vanishes at \(\widehat x=d\) | pointwise zero gives no conclusion; zero full norm gives \(f=0\) a.e., PASS |
| wall trace | \(u=0,\ \nabla u=q\nu\) | \(D_bu=(b\cdot\nu)q\), PASS |
| normal jet | \(\partial_\nu^2u=-Hq\) and Hessian symmetry | Lane B formula, PASS |
| curvature sign convention | sphere with outward \(\nu\) has \(\mathrm{II}>0,H>0\) | signs consistent, PASS |
| scalar phase deletion | write \(q=\rho e^{i\phi}\) off its zeros | phase term is \(\rho^2\nabla_\Sigma\phi\), deletion REJECTED |
| vector phase cancellation | sum \(b=e_j\) and use \(\sum\nu_j(e_j-\nu_j\nu)=0\) | PASS |
| D1 use | D1 forbids a fixed real line; it does not impose monotone phase | overreach REJECTED |
| resonant inverse | replace inverse by one solution plus \(\ker V_{DD}\) | PASS |
| closed range | quotient estimate controls \(q\) modulo \(\ker B\) | PASS for separated closed \(C^2\) walls |
| adjoint kernel | conjugating \(\Phi_k^+\) produces \(\Phi_k^-\) | incoming sign PASS |
| target direction | \(\int e^{ikd\cdot y}\rho(y)dS=4\pi Z^\infty(-d)\) | anti-incident sign and \(4\pi\) factor PASS |
| resonance tuning | an outgoing single layer with zero trace on \(\partial D\) vanishes throughout the exterior | \(T\ker V=0\), PASS |
| source-wall continuation | no continuation through \(\Sigma\) is used | PASS |
| Herglotz route refutation | test \(P_dh\) | not outgoing; matched claim REJECTED |
| finite jet/residual | none used | PASS |
| frequency derivative | no \(\partial_k f\) is inferred from one column | PASS |
| predecessor novelty | translation derivative, Ward, force, Gramian, D1, C1–C5 compared explicitly | PASS |
| singular pocket scope | no classical wall formula applied to a merely capacitary boundary | PASS |

## Geometry firewall

- **Separated regular closed \(C^2\) surface:** Lane A far-field formulas,
  Lane B local/surface formulas, and Lane C layer criteria apply.  An
  isolated pocket Green identity additionally requires
  \(\Sigma=\partial G,\overline G\Subset X_D\).
- **Surface strictly enclosing \(D\):** local and affine formulas remain
  available, while the shell Green identity includes \(\partial D\) and
  transfers the integrated obstacle Gramian to the outer wall.
- **Analytic or strictly convex wall:** analyticity or convexity improves
  regularity/signs only where explicitly stated; it does not create the
  affine separator.
- **Exposed collision patch:** local traces and D1 apply, but a patch alone
  has neither a closed-wall Green balance nor the closed two-surface Fredholm
  formulation.
- **Strictly nested separated surfaces:** the cross trace is smoothing, but
  nesting gives no sign for the phase-current term.
- **Nonnested separated topology:** the same operator criterion holds
  componentwise; topology does not supply an adjoint separator.
- **Collision/touching surfaces:** positive separation fails and the smoothing
  argument for \(V_{\Sigma D}\) cannot be invoked.
- **Singular/capacitary pocket:** \(q,\mathrm{II},H\), and the classical
  boundary flux may not exist; only the original weak \(H_0^1\) statement is
  retained.

## Equality-case audit

For \(b\ne0\), the zero set of
\(\widehat x\mapsto b\cdot(\widehat x-d)\) has surface measure zero.
Therefore
\(\|(D_bu)^\infty\|_2=0\) implies \(f=0\) a.e. and then \(u^s=0\) by
Rellich.  This cannot satisfy the sound-soft boundary with a nonzero plane
wave.  This is a statement about the *entire weighted norm*, not about the
automatic pointwise zero at the forward direction.

For an isolated source-free pocket
\(\Sigma=\partial G,\overline G\Subset X_D\), zero integrated flux is
compulsory and is realized by cancellations of \(d\cdot\nu\) and the phase
current.  For a nested outer wall, the corresponding compulsory value is
the positive obstacle flux.  Neither condition forces \(q=0\).

## Output and reproducibility audit

- exactly the ten files requested by Issue #13 are created;
- no code or numerical computation is used, so no computational certificate
  or raw log is claimed;
- `STATE_DELTA.json` is parseable and contains all required fields;
- no canonical or forbidden path is modified;
- no Rethlas result is invoked;
- `terminal_uniqueness_proved` and
  `terminal_counterexample_constructed` remain false.

## First unsupported line

```text
FIRST_UNPROVED_IMPLICATION = CO1-ANN-AFFINE-SEPARATOR
```

It is the implication from the exact positive translation-derivative
Gramian and physical obstacle trace to exclusion of the coefficient-one
target on every admissible distinct candidate surface, equivalently a
nonzero element of the adjoint kernel with nonzero target pairing.
Everything before that line is proved or frozen; everything after it would
require a new coefficient-one affine observability theorem.
