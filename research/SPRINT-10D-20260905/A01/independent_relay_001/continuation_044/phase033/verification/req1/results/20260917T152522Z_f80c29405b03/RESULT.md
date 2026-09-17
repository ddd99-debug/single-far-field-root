# Independent verification result

Run: `20260917T152522Z_f80c29405b03`

Terminal verdict: `PROVED`

This verdict is scoped to the submitted **Actual component recombination and nested-pair reduction** theorem. The machine verification verdict is `correct`. It does not certify the original full uniqueness problem or promote canonical project state.

## Statement and hypotheses

The exact submitted statement is preserved in `../../memory/20260917T152522Z_f80c29405b03/meta.json`. The run's existing `prompt.md` is left unchanged. The theorem fixes k > 0, one direction d, and the coefficient-one plane exp(ik x dot d). Both obstacles are bounded open one-sided smooth subsets of R^3 with connected exteriors. Their actual outgoing sound-soft fields vanish on their whole boundaries and have equal full complex far fields. Assertions A-C require T to be empty. Part D's nonempty-core conclusion retains its stated nonempty-original-pair context.

## Verification method and dependencies

`RH_MODE = AUDIT_RH`. History visibility was restricted to the supplied proof and statement, local verification instructions and skills, and the cited primary literature. Two independent helpers were explicitly configured with `gpt-6-astra` and `ultra`; their checks were independently reconstructed by the verifier. No historical acceptance, agent consensus, numerical residual, or formal build is a premise.

The required skills were applied in order: sequential statement checking, external reference checking, and report synthesis. The audit persisted 21 statement-check records and one reference-check record, with zero failed checks. See the JSONL memory channels in `../../memory/20260917T152522Z_f80c29405b03/`.

The proof's finite-boundary-order lemma and exposed-contact assertions are reproduced in full and were checked directly. Standard local elliptic regularity, harmonic analyticity, smooth extension, transverse smooth separation, and exterior scattering uniqueness are used in their stated scopes. The only external-paper citation is classical background, independently checked through arXiv theorem search first and then the primary PDF.

## Principal mathematical checks

1. Weighted integration by parts gives s H' = (n+2)H + I/2 and s I' = (n+2)I + 8J + B with the stated positive sign of B. Shifting the center by Ar^2 makes the graph flux nonnegative. The weight comparisons yield the correct dyadic recurrence and a fixed power lower bound, excluding infinite boundary order.
2. The smooth divided-gap function in Lemma A is flat at an accumulating tangent contact. Its leading term is the normal derivative of the leading harmonic polynomial. Zero Cauchy polynomial data force that polynomial to vanish, giving the contradiction without a cone assumption.
3. Accessible parallel contacts are treated on the actual component E. Common patches propagate to complete boundary components. Transverse contacts form compact circles, and their leading harmonic polynomials force rational angles; continuity makes each circle's angle constant.
4. Connected original exteriors identify every boundary component's bounded side with a complete original obstacle component. The exposed boundary is clopen componentwise when T is empty. Its solids have separated closures and exhaust the union. The proof derives E as the whole exterior of that union before gluing fields.
5. The actual inner member supplies a genuine two-sided solution collar across each chosen outer interface. Open-overlap gluing gives the whole physical field for every hybrid with the unchanged incidence. Whole Dirichlet traces, outgoing behavior and exterior uniqueness justify its status as the actual field.
6. The shell functions have zero trace on every wall, satisfy the exact energy identity and are nonzero. Real/imaginary dependence would continue to infinity and contradict the fixed incident sinusoid and outgoing decay.
7. The exterior extension source has sign +partial_nu U. A shell's compact extension has +inner and -outer normal sources. Its nonzero source annihilates every entire Helmholtz test by distributional integration by parts. These identities replace inner-wall sources by outer-wall sources and preserve unchanged components.
8. The disjoint and common-component cases follow by excluding transverse local interior cones. The final alternative is exactly a rational-angle transverse circle or an actual distinct nested pair.

## Reference result

The required arXiv theorem search returned no exact match to the Kress citation; its nearest relevant result only established equality on the exterior component connected to infinity. It was not substituted for the cited argument. Web search and direct primary-PDF inspection verified the unnumbered opening disjoint-obstacle argument in section 2 of [Rainer Kress, Uniqueness and numerical methods in inverse obstacle scattering](https://num.math.uni-goettingen.de/bibi/preprintserie/preprints/kress/kress-sapporo1.pdf). The setup uses positive k, plane incidence, outgoing scattering and sound-soft Dirichlet data. The neighboring theorem requires infinitely many incident directions and is not used. The submitted proof supplies its own component, contact and cavity arguments.

## Scope and first unsupported implication

No first unproved or false line was found within the scoped theorem. In part D, the doubly empty pair has an empty core; the nonempty-core statement belongs to the preceding nonempty-pair context. In section 5, the phrase about moments refers to Helmholtz tests, not arbitrary polynomial moments. The nonradiating-source prose is governed by the displayed source identities and does not prohibit cancellation of a wall term that is physically replaced.

The first open arrow for the broader original uniqueness project is: **the established structural dichotomy -> exclusion of every distinct same-plane pair**. This audit does not close that arrow, construct extra whole zero walls, remove a common core, or assert novelty.

## Reproducibility and output

Read the statement in the memory metadata and the submitted proof in `prompt.md`; follow `statement_checks.jsonl` in order, reproduce the weighted identities and geometry arguments, then replay `reference_checks.jsonl` against the cited PDF. The audit is analytic, with no numerical computation, executable mathematical certificate, or Lean proof claimed. No runtime, package, branch, remote, other workspace, or canonical control file was changed.

`verification.json` was schema-validated and written using the required verification tool. `STATE_DELTA.json` records only this local audit result. `DEPENDENCY_GRAPH.mmd` records the proof dependencies. `CHECKSUMS.sha256` covers the final artifacts and memory channels, with paths relative to this result directory; it excludes itself.
