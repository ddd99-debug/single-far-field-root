# Source and dependency audit

All fifteen supplied text/JSON files in `data/relay001/main.refs/continuation004/` were read in full before new reasoning. Their exact statements, proofs, and real scoped verifier reports were distinguished from the late abstract-only source triage. None solves the original goal. The new proof below does not use those staged results as unexplained black boxes.

## Imported primary result

Garofalo and Lin, *Monotonicity Properties of Variational Integrals, A_p Weights and Unique Continuation*, Indiana University Mathematics Journal 35 (1986), 245–268. paper_id=GarofaloLin1986; theorem_id=Theorem 1.2(i); arXiv id: none; DOI [10.1512/iumj.1986.35.35015](https://doi.org/10.1512/iumj.1986.35.35015). [Primary PDF mirror](https://sites.math.washington.edu/~blwilson/Nodal/garafalolin86.pdf). Stored PDF and extracted text: `sources/garofalo_lin_1986.*`.

The exact SUCP statement and all its hypotheses appear in the proof. This is interior divergence-form SUCP with real symmetric Lipschitz uniformly elliptic coefficients, not a theorem asserting analytic continuation across arbitrary smooth boundaries. The proof was read through the modified frequency, doubling, and SUCP arguments in §§2–3. The application uses a harmonic lift into R4 and smooth normal-coordinate odd reflection. The reflected equation has no lower-order term, no singular potential, and no surface source.

## Related primary proofs read for method comparison

Cao, Diao, Liu and Zou, *On nodal and generalized singular structures of Laplacian eigenfunctions and applications in R³*, [arXiv:1909.10174](https://arxiv.org/abs/1909.10174). Stored PDF/text: `sources/cao_diao_liu_zou_1909.10174.*`. Definitions of nodal planes and edge corners, Theorem 2.7 and its spherical-series proof, and Theorem 4.3/Remark 4.4 were read. The paper's interior planar assumptions do not cover the curved one-sided physical boundaries in this task. The new proof instead compares boundary jets and proves its harmonic-polynomial reflection argument directly. No theorem from this paper is imported.

## Read but not imported

Banerjee and Garofalo, *Quantitative uniqueness for elliptic equations at the boundary of C1,Dini domains*, [arXiv:1605.02363](https://arxiv.org/abs/1605.02363). Stored PDF/text: `sources/banerjee_garofalo_1605.02363.*`. Theorem 1.1 and its normalization/context were read. The more quantitative boundary theorem was unnecessary once the harmonic-lift proof was chosen. Its full proof was not used or cited as a premise.

The helper downloaded and read Lebl arXiv:0710.3801 §2 Theorem 2.1 and proof while exploring analytic nodal manifolds. The final contact argument uses elementary smooth division instead, so no Malgrange/Lebl result is imported. The helper preserves that source and the exposure record in `contact_helper/`.

## Retrieval limitations

Native `search_arxiv_theorems` was used for the nontrivial nodal, boundary-continuation and global-crossing claims. It returned predominantly different corner/impedance, spectral-geometry or regularity settings. Built-in web fallback found the above primary sources. No abstract, search snippet, source-audit assertion or model summary was promoted to a mathematical premise. The latest broad crossing search did not yield a theorem eliminating the surviving physical configurations; that is missing support, not proof of impossibility.

Raw parent searches are saved as `angle_search_raw.json` and `global_search_raw.json`; native memory contains the remaining search summaries. The exact Bessel test is derived from its power series, without an external special-function theorem.
