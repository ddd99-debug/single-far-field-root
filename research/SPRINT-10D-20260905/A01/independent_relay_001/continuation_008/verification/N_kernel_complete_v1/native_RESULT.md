# Independent proof verification

Run: 20260908T215809Z_7b06b681cccf

Terminal verdict: **PROVED**, solely for the supplied auxiliary theorem.

Native JSON verdict: **correct**. Critical errors: **0**. Gaps: **0**.

RH_MODE = RETHLAS_ONLY. Allowed history: the user-supplied statement/proof and verifier instructions, installed verification skills, and explicitly logged classical-source corroboration. Root and both bounded mathematical auditors used the required gpt-6-astra / ultra routing.

## Statement and hypotheses

For arbitrary real k>0, retain the exact N=128 angular grid, weights, c in {0,1/100}, two root intervals and radial obstacles in [the preserved input](prompt.md). The verified assertion is the complete relative far-field kernel on all globally smooth complex Helmholtz solutions:

- ker(F_(1,c)-F_(2,c)) = C v_c on E_k.
- The finite-measure kernel is C lambda_c.
- The stated L1/L2/smooth-density injectivity, single-plane separation, and singular/absolutely-continuous measure consequences hold for those exact pairs.

The incident-space quantifier is unrestricted by growth, boundedness or a Herglotz representation. Geometry and source normalization are unchanged.

## Verification evidence

The root checked the proof in its written order, preserving 21 structured items with every small deduction recorded in [SEQUENTIAL_AUDIT.md](SEQUENTIAL_AUDIT.md). The initial definitions and all construction lemmas were reconstructed without trusting an earlier verdict or arithmetic log.

The exact midpoint normalization and derivative bounds are correct. The rational margins ensure opposite signs and nonzero slopes on both root intervals, yielding unique analytic root functions. The radial geometry supplies complete one-sided analytic boundaries, strict nesting and connected exteriors. Direct substitution and exterior uniqueness identify the scattered fields and their far-field constants exactly.

The complete shell is sign-definite, including its middle interval: the error bound 3/220 is smaller than 95/2688. Thus psi_c=-W_c(kx) is positive, with simple zero boundary traces. Smooth division u=psi_c w is justified in coordinates t=psi_c. Integration against conjugate(w) yields the nonnegative energy integral integral psi_c^2 |grad w|^2=0, so every shell Dirichlet solution is a single complex multiple of psi_c.

Equal full far fields give equal scattered fields outside the larger obstacle. Nesting supplies the second zero trace for the smaller obstacle's total field. Shell rigidity and analytic continuation give U_1=A W_c(kx); the entire difference h-A v_c is outgoing by its exterior identity A s_c-s_1 and hence vanishes. This establishes the full E_k conclusion. Finite-measure Fourier injectivity and unique Lebesgue decomposition then prove every measure-class consequence.

The two bounded independent audits reconstructed the shell/kernel steps and the classical exterior PDE steps separately. Their reasoning was checked against the root's own deductions; agreement alone is not evidence. See [INDEPENDENT_AUDITS.json](INDEPENDENT_AUDITS.json).

## Classical dependencies and source checking

No research-paper theorem is cited as a premise in the input. The classical facts are explicitly identified in [REFERENCE_AUDIT.json](REFERENCE_AUDIT.json), with their actual hypotheses and applications.

For supplementary corroboration, the exact theorem texts were submitted to arXiv theorem search first. None of its returned statements was an exact match; different PDEs, dimensions and spectral hypotheses were not substituted. Built-in web lookup then corroborated the combined-field convention in [Chandler-Wilde et al., Section 6.1](https://arxiv.org/pdf/1708.08415) and entire-outgoing rigidity in [Albicker, Lemma 2.4](https://publikationen.bibliothek.kit.edu/1000160690/151035122).

The root inspected the arXiv PDF text. The KIT lemma and its radiation-condition context were available through the primary-PDF search excerpt; full opening failed in the root session. The helper's Caltech excerpt is not a root source. Access failures and nonmatching search hits are recorded separately from mathematical correctness.

A presentation clarification was examined and resolved: for an initially Holder nullspace density, use phi=-2(K-i eta V)phi and the stated regularizing property before classical normal traces and Green identity. The proof already supplies that smoothing mechanism. This needs no additional hypothesis or repair.

## First unsupported implication and limits

No first unsupported or false implication was found within the supplied auxiliary theorem.

The single first open arrow for the unchanged original problem is:

> Exclude, or exactly realize, an isolated distinct admissible obstacle pair with identical full far field for the prescribed coefficient-one single plane wave.

No arbitrary-obstacle single-plane uniqueness theorem or original-target counterexample follows. This audit is an informal mathematical proof verification, not a Lean formalization or numerical certificate. No canonical control state, source proof, branch, other workspace, runtime or Goal status was changed.

## Reproducibility

1. Read [prompt.md](prompt.md), which preserves the supplied statement and proof.
2. Follow [SEQUENTIAL_AUDIT.md](SEQUENTIAL_AUDIT.md) and [DEPENDENCY_GRAPH.mmd](DEPENDENCY_GRAPH.mmd), checking the displayed analytic inequalities and exact identities.
3. Inspect [REFERENCE_AUDIT.json](REFERENCE_AUDIT.json), [ARXIV_SEARCH_RAW.json](ARXIV_SEARCH_RAW.json), [WEB_SEARCH_RAW.json](WEB_SEARCH_RAW.json), and the run's memory channels for the retrieval and adjudication record.
4. Inspect [verification.json](verification.json) and [OUTPUT_VALIDATION.json](OUTPUT_VALIDATION.json). The native validator accepted the required schema and strict verdict rule.
5. Verify SHA-256 values in [CHECKSUMS.sha256](CHECKSUMS.sha256), resolving paths relative to this directory.

No numerical root finding, scattering computation, package installation or formal build was performed. The proof is carried by exact analysis. There are therefore no new computational claims requiring executable source code or numerical raw logs.
