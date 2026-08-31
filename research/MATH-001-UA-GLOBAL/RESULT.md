# MATH-001-UA-GLOBAL result

## Decision

FINAL_OUTCOME = NEW_SCOPED_THEOREM_WITH_EXACT_GLOBAL_BLOCKER

UA_GLOBAL_001 = UNPROVED

EXACT_PHYSICAL_POCKET = NOT_CONSTRUCTED

TERMINAL_UNIQUENESS_PROVED = FALSE

TERMINAL_COUNTEREXAMPLE_CONSTRUCTED = FALSE

RETHLAS_REQUIRED_NEXT = FALSE

## New candidate theorems

### B1 — hyperplane-resolved current cancellation and confinement

For every hypothetical pocket and every \(e\in S^2\), with

\[
J=\operatorname{Im}(\overline u_D\nabla u_D),
\]

\[
\int_{G\cap\{e\cdot x=t\}}e\cdot J\,d\mathcal H^2=0
\quad\text{for almost every }t.
\]

Consequently every longitudinal current moment vanishes. On almost every nonempty incident-direction slice, \(d\cdot J\) has both signs. If \(R_0\) is large enough that \(d\cdot J>k/2\) outside \(B_{R_0}\), then

\[
G\subset\{|d\cdot x|\le R_0\}.
\]

This holds for arbitrary \(H_0^1\) pockets without boundary regularity and strictly strengthens ROUND009 (7.53)--(7.55).

### D1 — local normal-phase variation

On every relatively open \(C^2\) pocket-wall patch compactly contained in \(X_D\), the Neumann trace cannot lie in one fixed real line \(e^{i\theta}\mathbb R\). Otherwise a constant phase rotation of the physical field would be real throughout the connected exterior, contradicting the coefficient-one plane-wave asymptotic.

## First unproved implication

\[
\left.
\begin{gathered}
u_D=e^{ikd\cdot x}+u_D^s,\quad u_D^s\text{ outgoing},\\
0\ne u_D|_G\in H_0^1(G),\\
\text{all affine sliced current fluxes vanish},\\
\text{incident-slice current has both signs a.e.},\\
G\text{ is confined to a field-dependent slab},\\
\partial_\nu u_D\text{ has nonconstant phase on every regular wall patch}
\end{gathered}
\right\}
\Longrightarrow G=\varnothing
\]

is not proved. The missing step is a radiation-aware consequence of the exact affine physical cross-wall system that forbids a compact slice-balanced, phase-twisting pocket for the singleton incoming atom.

## Lane ledger

- Lane A: exact pocket-source Fourier factorization, complex-shell annihilation, atom-preserving scattering audit, and cross-trace blocker; no global theorem.
- Lane B: B1 survives; frequency transversality, streamline winding, and weighted energy do not close the fixed-frequency problem.
- Lane C: ball, separable, symmetry, deformation, and explicit-source constructions fail exact physical gates; no pocket found.
- Lane D: D1 survives; local analytic jets and Fredholm/free-boundary methods leave the global affine gate open.
- Lane E: source-specific primary audit finds only conditional, polyhedral, local, or almost-sure valid results; two claimed global proofs fail at exact identified lines.

## Output and reproducibility contract

All ten required files are present under research/MATH-001-UA-GLOBAL/. No code, computation, raw numerical output, archive, or binary was created, so REPRODUCE.md and CHECKSUMS.sha256 are not triggered. STATE_DELTA.json is the machine-readable candidate delta. This work is noncanonical and makes no change to control, evidence, inbox, R000, workflows, scripts, or tests.
