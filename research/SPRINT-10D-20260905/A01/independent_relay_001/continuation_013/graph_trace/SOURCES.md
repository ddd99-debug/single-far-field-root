# Sources, complete-read boundaries and exact applicability

Only current staged input, allowed local skills, public primary papers and fresh derivations inform this pass. The four older namespaces are read for preservation hashes only. No private source paths from the staged provenance were followed. No exhaustive novelty assertion is made.

## Rigat and Wielonsky

Stephane Rigat and Franck Wielonsky, Boundary value problems and Heisenberg uniqueness pairs.
paper_id=RigatWielonsky2023; arXiv_id=2304.02318v1.
Public PDF: https://arxiv.org/pdf/2304.02318
New retained files: data/relay001/continuation_013_graph_trace.refs/public/2304.02318.pdf and .txt.

Actual read: complete introduction and Theorems 1.1, 1.2, 1.3; relevant preliminaries including the complete Theorem 2.1 statement; COMPLETE proof of Theorem 1.1; COMPLETE Schrodinger subsection 4.2, including Proposition 4.4 and Theorem 4.5. No claim of reading every unrelated subsection is made. The PDF was freshly retrieved here and text-extracted with the existing pdftotext.

Imported foundational statement, theorem_id=Theorem 2.1: if K is compact convex in R^n and F is entire with |F(Z)|<=C(1+|Z|)^N exp(H_K(-Im Z)), then F is the positive-sign Fourier transform of a distribution supported in K. Here H_K(v)=sup_(xi in K)xi dot v. The source uses the opposite Fourier sign; the displayed sign is the exact conversion. Fourier injectivity is a standard accompanying distributional Fourier fact.

Instantiation: the proved vertical Cauchy division bound preserves precisely this estimate for K={|eta|^2+s^2<=k^2,s>=b'>-k}. Thus the quotient has compact support in K. No analytic-continuation-of-varieties theorem is needed: the graph is globally monic and its composition entire.

Diagnostic non-import: Theorem 1.1 uses specified convex boundary geometry, continuity and solution-class regularity for a layer potential and uniqueness of an interior Dirichlet problem. Its Schrodinger example treats a rectangle with prescribed C2 densities. These assumptions are not available for an arbitrary finite-order sphere distribution. Its proof suggested the division interface but cannot supply the missing regularity. CORE Sections 3-5 replace that gap with a new smooth dual proof. No general HUP theorem is invoked.

## Srivastava

R. K. Srivastava, Non-harmonic cones are Heisenberg uniqueness pairs for the Fourier transform on R^n.
paper_id=Srivastava2015; arXiv_id=1507.02624.
Public PDF: https://arxiv.org/pdf/1507.02624
New retained files: data/relay001/continuation_013_graph_trace.refs/public/1507.02624.pdf and .txt.

Actual read: Section 4 through the COMPLETE proof of Theorem 4.2, including Lemma 4.1 and the definitions and spherical harmonic expansion (4.2)-(4.3). The source's Fourier sign is negative and its surface area normalized; neither convention is silently transferred to the new ordinary-area positive-sign construction.

No theorem is imported. Theorem 4.2 concerns a special L1_sym class, defined by equality C_k^l=C_(k')^l across harmonic degrees whenever |l|<=min(k,k'). It is not the class of all axisymmetric densities. Our nonzero axisymmetric density has mean zero because its trace vanishes at the origin. If it satisfied the displayed cross-degree condition then all its m=0 coefficients would equal its zero constant coefficient, and all other coefficients already vanish by axisymmetry; harmonic completeness would force g=0. It therefore lies outside that class. An unrestricted paraboloid theorem cannot be inferred from this source.

## Other retrieval

The actual native search_arxiv_theorems response is retained verbatim as THEOREM_SEARCH_RAW.json. Its returned statements from arXiv:1704.05598, 1902.01744 and math/9811118 concern different operators and geometries. None is imported or used as evidence of impossibility.

Early public web searches identified the HUP leads above. Abstracts alone supplied no theorem. The helper consulted the abstract of arXiv:2209.03134 for Fischer-decomposition terminology only; it imported no result. The current input's Grochenig-Jaming arXiv:1608.06738 reference remains a lead, not a read proof or dependency.

A further native search targeting the actual new paraboloid/Schrodinger mechanism is saved verbatim in QUADRATIC_SEARCH_RAW.json. It returned arXiv:2211.05687 (phaseless STFT sampling), 2004.04392 (electromagnetic polyhedra) and 1001.2998 (impedance concentric electromagnetic spheres). Their different data, equations and hypotheses supply no applicable result. No missing search hit is treated as proof of novelty or impossibility.

## Standard foundations and actual new reasoning

The proof explicitly states the self-adjoint uniformly elliptic Dirichlet operator on the smooth fixed disk, its domain H2 intersect H0^1, the sign reduction for negative C, the real smooth potential, and the unitary Duhamel construction in every operator domain. This is standard elliptic spectral theory, not an unexamined moving-boundary result. Its instantiated hypotheses and smoothness argument are spelled out in CORE Section 3.

The identity theorem, Fourier injectivity, finite-order point-supported distributions, smooth extension, distributional flatness, Green's identity, harmonic completeness and the regular/outgoing radial Helmholtz decomposition are used with explicit roles in the proofs. The specialized lens, normal-layer, polynomial, transport, sphere-energy and physical-bridge arguments are derived here. No Archon/Lean formalization or hidden replacement theorem is claimed.

SOURCE_MANIFEST.json records actual public file hashes and extraction artifacts. READ_MANIFEST.json records staged/read scopes. The preserved larger staged manifest is not a declaration that its private files were available or read.
