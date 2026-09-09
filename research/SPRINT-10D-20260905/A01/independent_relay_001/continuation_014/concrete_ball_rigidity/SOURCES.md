# Sources and dependency provenance

Date consulted: 2026-09-09. This follow-up leaves the previous frozen `c014_halfspace_test/` package unchanged.

## Exact identities inherited from the already-read primary sources

* [NIST DLMF 10.53.1](https://dlmf.nist.gov/10.53.E1): spherical j_l power series. At argument 1 its alternating terms decrease, giving the sharper coefficient estimate used here.
* [NIST DLMF 10.49.17-18](https://dlmf.nist.gov/10.49.E18): finite positive sum for j_l(x)^2+y_l(x)^2. This proves radial monotonicity and all-degree lower bounds, as well as the exact low-degree numbers at x=1 and x=2.
* [NIST DLMF 10.49.1 and 10.49.6](https://dlmf.nist.gov/10.49.E6): finite outgoing spherical Hankel formula and coefficients. These control the full infinite remainder.
* [NIST DLMF 10.60.7](https://dlmf.nist.gov/10.60.E7): Rayleigh plane-wave expansion. The translation factor exp(ik c dot d) is retained exactly.

Their statements and derivation notes were actually read in the immediately preceding bounded helper execution; see the frozen package's SOURCES.md. They have not been replaced by search-result summaries.

## Newly read primary mathematical comparison

Masaru Ikehata, [On uniqueness in the inverse obstacle problem via the positive supersolutions of the Helmholtz equation](https://arxiv.org/html/1912.05139), arXiv:1912.05139v1; the manuscript is dated February 10, 2012 and arXiv submission December 11, 2019. The [PDF](https://arxiv.org/pdf/1912.05139) and HTML were opened.

Read: Theorem 1.1 and its discussion of the containing-ball hypothesis; the warning concerning rough discrepancy boundaries in the recalled proof; Theorem 1.2; Proposition 2.1, Lemma 2.1, its proof, and Remark 2.1. They describe the established positive-supersolution approach to uniqueness within a common containing domain. Our explicit full-series calculation forces such a containing ball a posteriori for every competitor. PROOF.md derives its own ground-state identity and supplies zero-extension and test-function arguments directly, without assuming that mismatch boundaries are regular or invoking the paper's geometric discrepancy construction.

No novelty claim is made for that established energy method or for ball-data uniqueness in the literature. The retained contribution of this local packet is a complete explicit obstruction to the particular source-to-obstacle bridge under investigation.

## Other searches and nondependencies

An initial targeted search returned papers about identifying a ball among restricted ball families, a general one-wave uniqueness claim, and positive-supersolution uniqueness. No restricted-ball abstract was used to infer uniqueness against arbitrary obstacles. Two publisher/author PDF retrievals failed; no mathematical conclusion was drawn from those failures. The general claimed theorem was not used.

Rellich's lemma, analytic unique continuation, and smooth exterior Dirichlet regularity are standard PDE dependencies, explicitly instantiated in PROOF.md. The proof itself handles the single-point topology, source-center boundary case, radial containment, zero-extension regularity, and approximation of the physical exterior test function.

## Execution provenance

No B output, prior route evaluation, native verifier, Lean process, Git mutation, installation, upgrade, paid external API, or additional agent was used. The root independently suggested the same physical treatment of the center-on-boundary case while this helper was deriving it; the final proof incorporates that controller guidance. No independent verification status is asserted.
