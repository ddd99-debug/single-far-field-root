# Project Charter

## Project

`3D Smooth Sound-Soft Obstacle Single-Far-Field Uniqueness`

## Terminal target

Fix

\[
k>0,\qquad d\in \mathbb S^2.
\]

For \(j\in\{1,2\}\), let \(D_j\subset\mathbb R^3\) be a bounded open sound-soft obstacle with \(C^\infty\) boundary and connected exterior

\[
\mathbb R^3\setminus \overline{D_j}.
\]

For the exact coefficient-one incident plane wave

\[
u^i(x)=e^{ikx\cdot d},
\]

let

\[
u_j=u^i+u_j^s
\]

be the unique radiating total field satisfying

\[
(\Delta+k^2)u_j=0
\quad\text{in }\mathbb R^3\setminus\overline{D_j},
\]

\[
u_j=0
\quad\text{on }\partial D_j,
\]

and the Sommerfeld radiation condition for \(u_j^s\). Denote its complete complex far-field pattern by

\[
u_{D_j}^{\infty}(\widehat x;d,k),
\qquad \widehat x\in\mathbb S^2.
\]

Resolve exactly one of the following alternatives.

### A — Uniqueness theorem

Prove that

\[
\left[
 u_{D_1}^{\infty}(\widehat x;d,k)
 =u_{D_2}^{\infty}(\widehat x;d,k)
 \quad\forall \widehat x\in\mathbb S^2
\right]
\Longrightarrow
D_1=D_2
\]

for every admissible pair \((D_1,D_2)\).

### B — Exact counterexample

Construct two distinct admissible obstacles

\[
D_1\neq D_2
\]

for the same fixed \((k,d)\) and the same exact coefficient-one incident plane wave, such that

\[
u_{D_1}^{\infty}(\widehat x;d,k)
=
u_{D_2}^{\infty}(\widehat x;d,k)
\quad\forall \widehat x\in\mathbb S^2.
\]

A scoped theorem, obstruction, numerical candidate, or route checkpoint is admissible internally but is not a terminal solution.

## Allowed terminal outcomes

- **A — Proof:** a complete proof of the uniqueness implication under exactly the frozen hypotheses above.
- **B — Counterexample/refutation:** a rigorous construction of two distinct admissible obstacles satisfying the exact same-data identity above.
- **C — Scoped checkpoint only:** permitted as an internal project state; never report it as resolving the terminal target.

## Frozen notation and hypotheses

| Symbol/object | Exact definition | May change? |
|---|---|---|
| \(k\) | One fixed positive wavenumber | No |
| \(d\) | One fixed incident direction in \(\mathbb S^2\) | No |
| \(u^i\) | The exact coefficient-one plane wave \(e^{ikx\cdot d}\) | No |
| \(D\) | A bounded open subset of \(\mathbb R^3\) with \(C^\infty\) boundary and connected exterior | No |
| Boundary condition | Sound-soft: \(u=0\) on \(\partial D\) | No |
| Data | Complete complex far field for every \(\widehat x\in\mathbb S^2\), at the same fixed \((k,d)\) | No |
| Equality | Exact equality, not approximate or asymptotic equality | No |
| Radiation condition | Sommerfeld radiation condition for the scattered field | No |

## Forbidden substitutions

The following do not resolve the terminal target unless an additional rigorous argument returns to the exact frozen setting:

1. Replacing the prescribed plane wave by a Herglotz wave, standing wave, point source, complex geometrical optics field, or any linear combination of incident fields.
2. Changing the coefficient-one plane wave by an arbitrary nonzero scalar or phase without proving that the transformation preserves the exact problem.
3. Using more than one incident direction, more than one wavenumber, near-field data, Cauchy data, or active boundary measurements.
4. Replacing the complete complex far field by phaseless, partial-aperture, averaged, noisy, approximate, or asymptotic data.
5. Proving uniqueness only for analytic, convex, star-shaped, polyhedral, small, nested, symmetric, or generic obstacles and presenting it as the full theorem.
6. Constructing a counterexample with a non-smooth boundary, disconnected exterior, penetrable medium, impedance boundary, sound-hard boundary, or source term.
7. Treating numerical residuals, finite grids, unvalidated continuation, or floating-point root searches as exact existence or exact nonexistence.
8. Treating a local nodal germ, finite jet, axis pair, partial meridian, or approximate closed surface as an admissible obstacle boundary without proving all global geometric and PDE requirements.
9. Treating equality of an auxiliary field or analytically continued surrogate as equality of the physical exterior scattering far fields without a complete equivalence proof.
10. Enlarging or suppressing hypotheses inherited from a cited theorem.

## Evidence policy

| Claim type | Minimum evidence |
|---|---|
| Literature theorem | Primary source, exact theorem statement, exact hypotheses, and explicit instantiation in the present notation |
| Symbolic identity | Human-readable derivation and an independent symbolic or exact-algebra check when feasible |
| Numerical root or exclusion | Source code, environment, raw output, reproducible command, and a rigorous enclosure whenever exactness is claimed |
| Infinite series or mode argument | Explicit uniform convergence and tail control on the full claimed parameter domain |
| Analytic continuation or nodal-set claim | Precise domain, regularity, uniqueness theorem, and all topology/globalization steps |
| Formal lemma | Build log, no `sorry`/`admit` or equivalent placeholders, and an axiom/dependency audit |
| Final theorem or counterexample | Closed dependency chain, reproducible artifacts, independent hostile audit, and expert review before any public claim |

## Novelty policy

No novelty claim may be made until a dedicated primary-literature subsumption audit has checked the exact statement, hypotheses, and date priority against primary sources.

## Canonical-authority rule

Chat history, model memory, model confidence, agreement among agents, and prose summaries are not proof authority. A claim becomes canonical only through the project claim ledger, cited evidence artifacts, and a recorded root adjudication.
