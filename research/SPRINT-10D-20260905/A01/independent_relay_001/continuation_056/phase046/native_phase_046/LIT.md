# Primary retrieval and applicability

Native search_arxiv_theorems was actually called for nonlinear Helmholtz two-wall continuation and validated multipole boundary approximation. Its full raw return is search_native.json. The four results did not supply the needed physical continuation theorem and none was imported. The web fallback is search_web.json.

Downloaded and read the COMPLETE eight-page primary paper A. G. Ramm, Modified Rayleigh Conjecture and Applications, J. Phys. A 35 (2002), L357-L361, arXiv math-ph/0301044, https://math.k-state.edu/~ramm/papers/430.pdf. Exact downloaded PDF and extracted text are MRC.pdf/MRC.txt. Installed Poppler was used; nothing was installed.

The paper fixes one bounded Lipschitz obstacle containing the multipole center. Lemma 1.1 asserts finite outgoing sums can make the WHOLE boundary L2 error arbitrarily small. Its proof refers to a 1986 book density result; that missing parent is not silently imported. Lemma 1.2 transfers the whole boundary error to an outgoing-field estimate on compact exterior sets and in a weighted exterior L2 norm. The proof uses the actual Dirichlet Green kernel and local elliptic estimates on the FIXED domain; it supplies no moving-geometry uniform constant. Lemma 1.3 recovers each true far-field coefficient from such approximations using spherical orthogonality.

The paper expressly distinguishes optimized finite sums from convergence of the fixed physical Rayleigh series down to an arbitrary wall. Its inverse algorithm's additional checks across incidences/frequencies cannot be used as original single-plane data. The current solver is merely finite collocation; neither a sampled error nor a projected transverse trace meets the paper's whole-boundary hypothesis. The paper is diagnostic context, not a black-box carrying premise for any accepted theorem in phase046.

The attempted next step therefore remains a direct full-trace nonlinear test with independent samples, followed by actual tail/inverse estimates if a candidate merits them. The literature does not validate a numerical root or construct a global path.

A second actual search_arxiv_theorems query grounded the later reciprocal-polynomial/annulus test. Its full return is search_geometry.json. The three results concern other interpolation/dynamical settings and were not imported. The submitted proof instead proves the needed elementary logarithmic circle mean directly from a convergent power series and polynomial factorization; it invokes no unseen Jensen/univalence theorem.
