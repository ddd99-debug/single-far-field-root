# MATH-001-UA-GLOBAL result

## Decision

FINAL_OUTCOME = NEW_SCOPED_THEOREM_WITH_EXACT_GLOBAL_BLOCKER

UA_GLOBAL_001 = UNPROVED

EXACT_PHYSICAL_POCKET = NOT_CONSTRUCTED

TERMINAL_UNIQUENESS_PROVED = FALSE

TERMINAL_COUNTEREXAMPLE_CONSTRUCTED = FALSE

RETHLAS_REQUIRED_NEXT = FALSE

RETHLAS_REQUIRED = FALSE

CANONICAL_CONTROL_WRITE = FORBIDDEN

## New theorem

### D1 — local normal-phase variation

D1_CORRECTNESS = PASS

D1_NOVELTY = GENUINELY_NEW_SCOPE_EXTENSION

On every relatively open \(C^2\) pocket-wall patch compactly contained in
\(X_D\), the Neumann trace cannot lie in one fixed real line
\(e^{i\theta}\mathbb R\). Otherwise a constant phase rotation of the
physical field would be real throughout the connected exterior, contradicting
the coefficient-one plane-wave asymptotic.

ROUND009, Theorem 7.1 already proves the corresponding real-linear
independence on every nonempty open subpatch of an exposed discrepancy wall
produced by a two-obstacle collision. D1 reuses the same
Cauchy/UCP/asymptotic mechanism but extends its hypothesis to any regular
interior nodal-wall patch of one physical field, not necessarily one arising
from a collision. That strictly larger hypothesis is why D1 is the sole new
theorem and a genuine scope extension. It does not cover wholly singular or
merely capacitary walls.

## New explicit corollary

### B1 — hyperplane-resolved current cancellation and confinement

B1_CORRECTNESS = CORRECT_AFTER_SCOPE_COMPLETION_AND_NOTATION_REPAIR

B1_NOVELTY = NEW_EXPLICIT_COROLLARY_OF_FROZEN_CURRENT_THEOREM

For every bounded connected open \(G\subset\mathbb R^3\), every weak
Helmholtz solution \(u\in H_0^1(G)\), and every \(e\in S^2\), set

\[
J=\operatorname{Im}(\overline u\nabla u),
\qquad
I_e=\left\{t\in\mathbb R:
\mathcal H^2\bigl(G\cap\{e\cdot x=t\}\bigr)>0\right\}.
\]

Then the frozen distributional current theorem ROUND009 (7.52) and coarea give

\[
\int_{G\cap\{e\cdot x=t\}}e\cdot J\,d\mathcal H^2=0
\quad\text{for almost every }t.
\]

Consequently every longitudinal current moment vanishes. No physical incidence
is needed for these general statements. After specializing to the exact
coefficient-one physical \(u_D\), its outgoing remainder, connected exterior,
and frozen uniform far-field asymptotic, \(d\cdot J\) has both signs for
Lebesgue-almost every \(t\in I_d\). No sign assertion is made on exceptional
or zero-area slices. If \(R_0\) is large enough that \(d\cdot J>k/2\)
outside \(B_{R_0}\), then

\[
G\subset\{|d\cdot x|\le R_0\}.
\]

This is a new explicit corollary and necessary-condition strengthening, not a
new theorem or independent mechanism. The final outcome remains
`NEW_SCOPED_THEOREM_WITH_EXACT_GLOBAL_BLOCKER` solely because D1 is a new
scope-extension theorem.

## First unproved implication

\[
\left.
\begin{gathered}
u_D=e^{ikd\cdot x}+u_D^s,\quad u_D^s\text{ outgoing},\\
0\ne u_D|_G\in H_0^1(G),\\
\text{all affine sliced current fluxes vanish},\\
\text{incident-slice current has both signs for a.e. }t\in I_d,\\
G\text{ is confined to a field-dependent slab},\\
\partial_\nu u_D\text{ has nonconstant phase on every regular wall patch}
\end{gathered}
\right\}
\Longrightarrow G=\varnothing
\]

is not proved. The missing step is a radiation-aware consequence of the exact affine physical cross-wall system that forbids a compact slice-balanced, phase-twisting pocket for the singleton incoming atom.

## Lane ledger

- Lane A: exact pocket-source Fourier factorization, complex-shell annihilation, atom-preserving scattering audit, and cross-trace blocker; no global theorem.
- Lane B: B1 survives as an explicit corollary of ROUND009 (7.52);
  frequency transversality, streamline winding, and weighted energy do not
  close the fixed-frequency problem.
- Lane C: ball, separable, symmetry, deformation, and explicit-source constructions fail exact physical gates; no pocket found.
- Lane D: D1 survives as the sole new theorem, a genuine scope extension of
  ROUND009, Theorem 7.1; local analytic jets and Fredholm/free-boundary methods
  leave the global affine gate open.
- Lane E: source-specific primary audit finds only conditional, polyhedral, local, or almost-sure valid results; two claimed global proofs fail at exact identified lines.

## Output and reproducibility contract

All ten required files are present under research/MATH-001-UA-GLOBAL/. No code, computation, raw numerical output, archive, or binary was created, so REPRODUCE.md and CHECKSUMS.sha256 are not triggered. STATE_DELTA.json is the machine-readable candidate delta. This work is noncanonical and makes no change to control, evidence, inbox, R000, workflows, scripts, or tests.
