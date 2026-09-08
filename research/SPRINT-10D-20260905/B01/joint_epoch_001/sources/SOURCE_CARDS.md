# Primary-source comparison and dependency boundary

The new J14 proof has no external research-paper theorem dependency. The following papers were retrieved for comparison, saved locally as PDF and extracted text, and their relevant definitions, statements and proof sections read. They do not supply the nonlinear inverse or the pure-incidence endpoint.

## Ruland--Salo

paper_id: Ruland-Salo-Quantitative-Runge; arXiv id: 1708.06307; theorem_id: Theorems 2 and 3. Public source: https://arxiv.org/abs/1708.06307. Local files: 1708.06307.pdf and 1708.06307.txt.

Complete mathematical statement in notation expanded here: L=partial_i(a^ij partial_j)+c on a bounded Lipschitz D2 in R^n, n>=2; a is real symmetric, uniformly elliptic with bounds K^(-1),K, c is bounded by K, and for n>=3 the first derivatives of a are bounded by K. Zero is not an outer Dirichlet eigenvalue. Let D1 be bounded Lipschitz, compactly contained in D2, with D2\closure(D1) connected, and let Gamma be a nonempty open part of partial D2. Let S2 consist of H1 solutions on D2 whose boundary trace belongs to the H^(1/2) closure of smooth traces supported in Gamma. For every H1 solution h on D1 and 0<epsilon<1, Theorem 2 gives u in S2 with

    ||h-u||_(L2(D1)) <=epsilon ||h||_(H1(D1)),
    ||u||_(H^(1/2)(partial D2)) <=C exp(C epsilon^(-mu)) ||h||_(L2(D1)).

The constants depend only on the listed domains, Gamma,n,K. If h extends to an H1 solution htilde on a bounded Lipschitz Dtilde with D1 compactly inside Dtilde compactly inside D2, Theorem 3 instead gives

    ||htilde-u||_(L2(D1)) <=epsilon ||htilde||_(H1(Dtilde)),
    ||u||_(H^(1/2)(partial D2)) <=C epsilon^(-mu) ||htilde||_(L2(D1)),

with constants also depending on Dtilde.

Applicability/technique audit: the proof truncates the singular system of the boundary-control restriction map. The larger-domain hypothesis moves the Green-identity surface outward into a region with stronger unique-continuation control, improving the cost. Our physical controls have fixed incoming plane coefficient, and a full annular target disconnects the complement. Neither adjustable outer boundary controls nor the connected-complement hypothesis is available in that proposed migration. The exact incoming functional in pure_trace_attempt.md demonstrates the mismatch directly. No Runge theorem is applied to claim a physical correction.

## Dolz--Henriquez

paper_id: Dolz-Henriquez-Parametric-Shape-Holomorphy; arXiv id: 2305.19853; theorem_id: Corollary 4.9 (with Assumptions 2.8,4.4 and Definition 2.6). Public source: https://arxiv.org/abs/2305.19853. Local files: 2305.19853.pdf and 2305.19853.txt.

Expanded statement: parameterize Lipschitz boundaries by r_y=phi_0+sum_(j>=1)y_j phi_j, y in [-1,1]^N. Each map is bijective and bi-Lipschitz onto a bounded-domain boundary; b_j=||phi_j||_(C^(0,1)) belongs to ell^p for some 0<p<1. The parametrizations on each fixed reference chart are C^(1,1). For fixed positive Helmholtz wavenumber and nonzero real combined-potential coupling, the pulled-back solutions of the paper's direct and indirect sound-soft combined integral equations, with plane-wave forcing, are continuous and (b,p,epsilon)-holomorphic for some epsilon>0 as L2-valued maps. This means uniform boundedness on the real cube and separate holomorphic extensions on every complex product neighborhood with sum_j(rho_j-1)b_j<=epsilon, uniformly bounded on the associated polyellipses.

Applicability/technique audit: the proof combines holomorphy of the pulled-back boundary operators, invertibility of the combined formulation, and holomorphy of the pulled-back incident traces. These are forward parameter-to-solution assertions. They do not invert the map from shapes to a second boundary's residual and do not guarantee any angular propagation gain for that inverse. The current pure-trace derivative is recorded conditionally on smooth-family differentiability; no stronger mapping theorem is imported from this source.

## Retrieval limits

The arXiv theorem-search queries for exact moving analytic inverse estimates, physical shape derivatives and the closed-collar incoming obstruction produced no directly usable terminal or correction theorem. Their absence is missing evidence, not evidence that an asserted theorem is false. The actual primary-paper text was used only in the comparisons just recorded. The new mathematical obstruction and all its finite-band coefficients are derived in the frozen J14 proof itself.
