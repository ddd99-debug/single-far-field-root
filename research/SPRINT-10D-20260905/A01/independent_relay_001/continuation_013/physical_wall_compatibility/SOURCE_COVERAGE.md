# Source coverage and exact use

The authoritative input is `data/relay001/continuation_013_postcomparison.md`.
The complete M8 and M11 sources are listed in COMPARISON.md. Native memory
stores preliminary judgment, comparison ordering, searches, attempts,
countertests and failures in the new problem namespace.

## Public primary sources actually obtained and read

1. Stefanov and Uhlmann, *Local Uniqueness for the Fixed Energy Fixed Angle
   Inverse Problem in Obstacle Scattering*, author PDF
   https://www.math.purdue.edu/~stefanov/publications/obst.pdf .
   `paper_id=Stefanov_Uhlmann_Local_Uniqueness_Fixed_Energy_Fixed_Angle`,
   `theorem_id=Theorem 1`, `arXiv_id=none recorded`.
   Complete extracted article read, including the proposition and all proofs.
   Its precise local result is: for fixed k>0, direction θ in dimension
   n≥2, compact C² obstacles O_-⊂O_+ with connected complements and
   Vol(O_+\O_-)<ω_n k^{-n} enclose O_1,O_2; equality of their complete
   angular scattering amplitudes at that fixed incidence and frequency
   implies O_1=O_2. This is diagnostic for the abandoned fiber argument,
   not a premise of the new scoped theorem. The thin-shell condition
   supplies a Poincaré contradiction on a bounded discrepancy. Arbitrary
   pairs need not have such an enclosing shell; local uniqueness does not
   make an entire far-field fiber connected.

2. Borges and Lai, *Inverse scattering reconstruction of a three dimensional
   sound-soft axis-symmetric impenetrable object*, arXiv:2005.01541v1,
   https://arxiv.org/abs/2005.01541 .
   `paper_id=Borges_Lai_2020_Axisymmetric`, `theorem_id=3.1`.
   Downloaded PDF and extracted text. The initial whole-text tool output
   was truncated; a subsequent nontruncated read covered the complete
   theorem and proof at text lines 279–363, and a separate read covered
   the derivative and Newton context. The theorem assumes two sound-soft
   scatterers sharing the fixed rotation axis, nonparallel plane-wave
   incidence, and equal scattered fields on an enclosing measurement
   sphere; it concludes equality of the scatterers. Its finite-eigenspace
   Fourier argument is closely related to the nonparallel chamber test.
   The new proof uses local generator polynomials so the actual D need
   not be rotation invariant, and treats the parallel orientation through
   the invariant sector. Neither theorem covers arbitrary nonsymmetric
   discrepancies. The paper's multifrequency reconstruction is not used.
   No global literature-priority claim is made.

3. Potthast, *Fréchet differentiability of boundary integral operators in
   inverse acoustic scattering*, Inverse Problems 10 (1994), 431–447,
   DOI https://doi.org/10.1088/0266-5611/10/2/016 .
   Primary PDF https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/POT94.pdf .
   `paper_id=Potthast1994_IP10_431_447`,
   `theorem_id=Theorem 7, Corollary 2, Theorems 4–6`, `arXiv_id=none`.
   The helper read the complete extracted article; root read its complete
   supplied proof, then the extracted Theorems 5–7/Corollary 2 and complete
   Section 5 including the last continuity lemma. Some PDF formulas are
   damaged in extraction, so the new proof explicitly derives the boundary
   chain rule and records the representation theorem's scope. The exact
   specialization and disconnected-component applicability appear in the
   complete appended proof, before use of the derivative. This is a
   differentiability theorem, not a surjectivity or inverse theorem.

The first two PDFs and extracted texts are in the new `refs/public` folder;
the Potthast files are in the new helper result folder. No runtime or
package was installed. Only existing Python and Poppler were used.

## Retrieval and skill record

Native `search_arxiv_theorems` was used on physical shape derivatives,
rotation/chamber compatibility, and invariant spectral multiplicity. The
queries returned mostly unrelated medium, fractional, layered, graph and
symmetry problems; none was silently imported. A result for arXiv:1505.02453
Theorem 3 concerns differentiable eigenvalue branches under a simple
splitting condition. It was not used to assume such a branch exists here;
the moment lemma explicitly assumes differentiability and proves only its
necessary condition. Web fallback found the primary sources above.
The helper's three separate native searches and rejection reasons are
preserved in its SOURCE_COVERAGE.md and native memory.

Native math skills used adaptively include obtain-immediate-conclusions,
search-math-results, construct-counterexamples, direct-proving,
propose-subgoal-decomposition-plans and identify-key-failures. Their outputs
are persisted. No proof-verification skill was invoked on these scoped
claims because the current input reserves full fresh requests to root.
