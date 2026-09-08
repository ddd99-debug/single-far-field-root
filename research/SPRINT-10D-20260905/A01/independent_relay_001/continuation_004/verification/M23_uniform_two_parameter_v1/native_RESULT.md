# Independent proof verification

Terminal verdict: **PROVED**

Run: `20260908T161237Z_7ea38c097988`  
RH_MODE: `AUDIT_RH`  
Verification JSON verdict: `correct`

This verdict is an independent mathematical audit of the exact supplied scoped theorem and its complete appended proofs. It is not a Lean certificate, a numerical certificate, or a promotion of the original unrestricted obstacle problem.

## Statement and hypotheses

The incident field remains the coefficient-one plane wave with the fixed positive wavenumber and direction. The radii are the first and second positive spherical j1 zeros divided by the wavenumber. The two fixed center directions are nonparallel, the apertures are equal geodesic disks of physical radius epsilon, and the closed-sphere normal loads have nonzero imaginary cross product.

The audited conclusion supplies one positive width h and one two-parameter neighborhood in R and epsilon in which every exact screen field has some nonzero closed radial segment about the first radius. It excludes every open whole-zero-boundary domain satisfying the specified concentric sandwich, without a boundary regularity premise. For every fixed parameter pair, sufficiently thin members of the explicit smooth physical thickening family preserve that segment and exclusion; thickness is selected last.

## Evidence and dependency reconstruction

The sequential log contains 37 ordered records covering the main argument and every appended dependency. It is located at `../../memory/20260908T161237Z_7ea38c097988/statement_checks.jsonl`.

1. The pole-removal equations retain the degree-one interior mode at the exact pole and impose its correct compatibility condition. Positivity of the outgoing imaginary Dirichlet-to-Neumann form makes the finite matrix invertible for every real detuning in the stated interval. The isolated-denominator argument uses explicit low-degree recurrences and strict radial eigenvalue monotonicity.
2. Uniform small-support coercivity follows from the exact fractional Laplace form and a bounded regular remainder. Physical disk rescaling gives the real principal inverse of 2|D|. The supplied weak-limit argument controls metric errors, far tails, cross-window terms and polynomial loads. Positive disk energy certifies a nonzero finite moment when the forcing polynomial is nonzero.
3. The finite-jet phase classification was reconstructed through adjacent-degree harmonic products, diagonal jet asymptotics, the smaller off-diagonal terms, and separate antipodal parities. At the two polar zeros the polynomial equations give exactly real polynomial Laplacians of the phase-matched dipoles. No nonzero atomic source lies in this kernel.
4. In the bounded-dark case, the nonzero degree-zero component of the incident normal load prevents every analytic load limit from being degree one. Compactness then gives a uniform finite nonvanishing jet order. The second normalization produces a nonzero finite distribution, with the required test-function dual bound rather than an unjustified total-variation estimate.
5. In the unbounded-dark case, oddness on each individual disk gives the dipole limit and a strictly positive epsilon^10 imaginary normal-matrix coefficient. This bounds the amplitude by a constant times epsilon^-5 and controls the radiation term. The real component transformation is applied through the real coercive operator. Its normalized source is either nonzero atomic or has a nonzero real dipole at both centers; each alternative excludes the polar kernel.
6. In the critical-bright case, the exact reflection symmetries diagonalize the matrix, including the coincident leading shifts at q=0. Positive epsilon^6 imaginary coefficients bound bright amplitudes by a constant times epsilon^-3. The parity argument prevents the imaginary incident forcing from being canceled by a radiation correction and a degree-one term. The imaginary moment normalization and exact aperture compatibility handle both rank-two and phase-aligned limits.
7. The noncritical finite-detuning argument has a nonzero explicit phase residual. Large relative detuning is controlled by inversion of the entire three-vector equation. These cases and the two dark-amplitude alternatives exhaust arbitrary simultaneous sequences. The shrinking-neighborhood contradiction converts the subsequence property into the single uniform triple; it does not assume that a whole oscillatory amplitude sequence converges.
8. The radial resonant contribution cancels exactly under each phase projection. A nonzero limiting residual and uniform radial derivative bounds give fixed-width segments. First exit of the initially interior ray gives the topological contradiction for arbitrary open Omega.
9. The explicit solid thickening has smooth boundary and connected exterior. Logarithmic edge cutoffs and localized normal Hardy cutoffs establish the energy-space recovery property. The exact outer DtN polynomial gives a common Garding estimate; uniqueness and compactness give uniformly bounded solutions and strong H1 convergence, followed by inner C^m convergence. This reasoning also applies at R=R_* using the supplied pole-removed screen solution.

Supplemental independent reviews checked the classification, both difficult amplitude bridges, and physical thickening. Their findings were compared with the sequential reconstruction; agreement was not used as a mathematical premise.

## Reference verification

Five full-statement queries were sent to the configured arXiv theorem search before the web fallback. The raw results and six completed contextual comparisons are in `../../memory/20260908T161237Z_7ea38c097988/reference_checks.jsonl`. Nonmatching retrieval results were not classified as false theorems; the actual primary sources were checked.

The spherical definitions, outgoing convention, recurrences and fixed-argument asymptotics match [NIST DLMF 10.47](https://dlmf.nist.gov/10.47), [10.51](https://dlmf.nist.gov/10.51), [10.19](https://dlmf.nist.gov/10.19), and [10.50](https://dlmf.nist.gov/10.50). The proof's compact-parameter series arguments supply the uniformity used here.

The cited analyticity, continuation, smooth-domain Sobolev facts and elliptic estimates were checked in [Hunter's notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf). Theorems 4.30–4.31 apply to localized zero-boundary cutoffs when used for interior estimates, not directly to the screen edge. The outgoing Rellich/continuation implication appears in the proof of Proposition 1, p.3, of [Stefanov–Uhlmann](https://www.math.purdue.edu/~stefanov/publications/obst.pdf).

[Chandler-Wilde–Hewett](https://arxiv.org/pdf/1407.6863) concerns planar screen scattering. The candidate correctly uses it only as background. The two resonator literature links likewise supply no imported bridge for the curved aperture or thickening limits.

## Findings, scope and reproducibility

Critical errors: 0. Gaps: 0. First unproved or false line within the declared theorem and dependencies: none found. Repair hints are therefore empty under the strict output contract.

No unrestricted obstacle uniqueness, general closed-zero-component exclusion, second equal-data obstacle, uniform thickness rate, or explicit numerical threshold follows from this audit. No original Goal or canonical claim state was changed.

To reproduce the audit, read the supplied proof in its written order alongside the statement-check log, inspect the five raw theorem-search responses and primary-source comparisons, and reconstruct the dependency arrows in `DEPENDENCY_GRAPH.mmd`. The final report was validated by `validate_verification_output` and persisted by `write_verification_output`. `CHECKSUMS.sha256` covers the delivered files, the runtime's input snapshot `prompt.md`, and run-memory logs. It excludes itself and the runtime-managed, actively locked `log.md`; that file is not an audit evidence artifact. No numerical experiment or mathematical executable was used; computational source-code evidence is therefore not applicable.

All new artifacts are confined to this isolated verification workspace. No installation, B-side action, branch manipulation, publication, merge, control-state mutation, or Goal operation was performed.
