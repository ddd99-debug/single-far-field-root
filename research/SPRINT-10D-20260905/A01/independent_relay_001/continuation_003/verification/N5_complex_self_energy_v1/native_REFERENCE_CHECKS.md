# Reference and standard-dependency audit

## Reference inventory

The supplied proof cites no external paper, theorem number, DOI, or bibliography entry. It names standard layer-potential facts, elliptic regularity, Rellich uniqueness, unique continuation and interval Poincaré.

The external-paper citation rule has no literal paper-specific input here. The verifier nevertheless queried arXiv theorem search first for the standard analytic dependencies, then used web search and primary-source PDFs to inspect assumptions and sign conventions.

Critical errors: none. Gaps: none.

## Definitions and elementary dependencies: entire outgoing uniqueness

Let k>0 be real. An entire distributional solution u of (Delta+k^2)u=0 in R^3 satisfying the outgoing Sommerfeld radiation condition is identically zero. An outgoing exterior Helmholtz solution with vanishing far-field pattern vanishes in the exterior (Rellich lemma), and unique continuation extends this vanishing through a connected homogeneous domain.

The source uses the positive exp(ikr)/(4πr) kernel and outgoing condition r(∂r u−iku)→0. Rellich assumes real k>0, distributional exterior Helmholtz and vanishing surface L² norm. Unique continuation assumes a connected domain, real symmetric C¹ uniformly elliptic principal coefficients, bounded lower-order coefficients and H²_loc solutions. Entire uniqueness also follows from Theorem 2.10 with its magnetic and scalar potentials both zero.

Application: The difference is globally homogeneous and smooth; its zero far field gives O(r^−2), hence the squared surface norm tends to zero. For unique continuation choose coefficients aij=δij, bi=0, c=k² and domain R³. All hypotheses hold.

Retrieved items not used: The 2D half-space Neumann result and Dirac-operator result returned by arXiv search were not substituted for the 3D scalar result.

[An Inverse Boundary Value Problem for the Magnetic Schrödinger Operator on a Half Space](https://arxiv.org/pdf/1209.0982): Proposition 2.1; Proposition 2.8; Theorem 2.10 with (2.12); Theorem 4.6 with Section 4.3 hypotheses; Proposition 4.8.

Critical errors: none. Gaps: none.

## Definitions and elementary dependencies: smooth single layers

For a smooth closed surface Sigma in R^3 and a smooth density rho, the outgoing Helmholtz single layer S rho(x)=integral_Sigma exp(ik|x-y|)/(4 pi |x-y|) rho(y) ds_y is continuous across Sigma, is smooth up to Sigma from each side, and satisfies (-Delta-k^2)S rho=rho delta_Sigma in distributions.

Section 3 uses exactly positive exp(ik|x−y|)/(4π|x−y|), scalar Helmholtz single layers and Sommerfeld radiation. Its plus trace is exterior and minus trace is interior for the outward normal; ∂νS|±=∓ρ/2+K'ρ. Thus interior minus exterior equals ρ, as in the candidate. Only these scalar layer facts are used; no electromagnetic transmission theorem or integral-operator invertibility assumption is imported.

Application: Smooth constants on disjoint spheres meet the regularity requirements. Independently, angular integration gives S∂BRσ(r)=σR exp(ikR)sin(kr)/(kr) for r≤R and σR exp(ikr)sin(kR)/(kr) for r≥R, with the removable origin value. This explicitly verifies continuity, one-sided smoothness, Helmholtz and the jump for every component actually used. The distributional source follows from the positive fundamental-solution identity and Fubini against compact test functions.

Retrieved items not used: The surface-divergence theorem and 2D volume-potential identity were irrelevant. arXiv:2109.15013 Definition 2.4 uses the opposite kernel sign, G=−Φ, and by itself does not establish the full regularity statement; it was not accepted as an identical convention.

[On Potential-Based Shape Derivatives of the Electromagnetic Transmission Problem](https://www.waves.kit.edu/downloads/CRC1173_Preprint_2022-75.pdf): Trace conventions, printed pages 2–3; Section 3, printed page 9: scalar single layers and jump relations.

Critical errors: none. Gaps: none.

## Definitions; C003-S4: interval Poincaré and interior nonresonance

For h∈H¹_0(−R,R), ‖h‖²≤(2R/π)²‖h'‖².

No external paper is cited for this elementary inequality. Expanding in the Dirichlet sine basis gives frequencies nπ/(2R), n≥1; Parseval proves the inequality first on the dense smooth class and then on H¹_0. Applying it to real and imaginary parts proves the complex-valued version.

Application: The zero extension of H¹_0(B_R) to the cube has H¹_0 interval slices almost everywhere. After integration and the Helmholtz energy equality, (2kR/π)²≤4/π²<1 forces zero. No absent spectral exclusion is supplied from a citation.

Critical errors: none. Gaps: none.

