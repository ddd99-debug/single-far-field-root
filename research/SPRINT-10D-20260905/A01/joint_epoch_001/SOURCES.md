# Public primary sources and their exact use

1. NIST DLMF, section 10.49, explicit spherical Bessel/Hankel formulas:
   https://dlmf.nist.gov/10.49 . Used as a public normalization comparison.
   The new proof derives its finite formula, flux, asymptotic and positive
   magnitude identity explicitly; no external analytic-continuation theorem
   is imported from DLMF.

2. Angkana Ruland and Mikko Salo, *Quantitative Runge Approximation and Inverse
   Problems*, arXiv:1708.06307, Theorems 2 and 3, proof section 4:
   https://arxiv.org/abs/1708.06307 . PDF and pdftotext extraction are in
   downloads/1708.06307.pdf and .txt. This is a method comparison only.
   Its setting has a real uniformly elliptic divergence-form operator with
   controlled coefficients, bounded Lipschitz D1 compactly inside D2,
   connected complement, an open outer boundary subset, and a nonresonant
   outer Dirichlet problem. Theorem 2 gives controlled approximation with
   exponential cost. Theorem 3 assumes that the target extends as a solution
   to an intermediate domain and obtains polynomial cost. In its proof,
   moving the integration surface to that intermediate domain permits an
   interior quantitative-continuation estimate for the dual solution. The
   truncated singular-value inverse is matched to the same fixed operator,
   giving an exact residual projection. None of that proves the defect
   identity for a different moving derivative or preserves pure incidence.
   No result from this paper is a load-bearing theorem in SCOPED_PROOF.md.

3. P. V. Dovbush, *Schottky's theorem in C^n*, arXiv:2212.14579,
   Theorem 0.6: https://arxiv.org/abs/2212.14579 . Complete statement used
   in frozen B10: every nonconstant entire function of one complex variable
   omits at most one complex value. Local PDFs and extracted text are in
   downloads/2212.14579.pdf and .txt. The statement and its proof by rescaling
   and uniform spherical derivative bounds were read here. B's function is
   holomorphic on all of C and omits the distinct values 0 and 1, so the
   local definitions and hypotheses match. The separate tangent bound in
   Theorem 0.4 is not used. Fresh audit run 001 independently checked this
   reference too. Retrieval is supporting provenance, not a new result.

The first native theorem-search query returned five results that did not
provide the required moving-range estimate; their exact identifiers and
non-use are recorded in the memory events channel. The selected spherical
counterexample and critical coupled-space proof are direct A derivations.
No literature novelty claim is made.
