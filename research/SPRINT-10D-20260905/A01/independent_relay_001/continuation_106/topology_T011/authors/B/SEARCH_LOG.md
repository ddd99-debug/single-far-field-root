# Exact public retrieval requests and decisions

All four native theorem calls returned isError=false. No retrieved theorem was used as a carrying premise. Public query wording was generic; no private proof or unique candidate was uploaded.

1. Native search_arxiv_theorems, num_results4:

   `For acoustic sound-soft obstacle scattering by a fixed incident plane wave, partial wave scattering matrices for confocal spheroids are unitary and determine a confocal spheroidal boundary uniquely at one frequency.`

   Returned arXiv1001.2998 Corollary12 (electromagnetic concentric spheres with absorption and all polarizations), 1602.02883 Theorem13 (medium/far-field operator), 2004.04392 Corollary4.5 (electromagnetic polyhedra), 0912.1443 Theorem8 (all incident directions in a piecewise medium). None matches the single-plane smooth sound-soft subclass proof. Their full statements were read in the actual tool output and not imported. Full raw response remains in native transcript; no recapture was made merely to create another request.

2. Web search, two exact queries in one call:

   `sound soft obstacle spheroid plane wave scattering spheroidal wave functions Dirichlet exact solution`

   `Helmholtz resonator sound soft cavity narrow aperture Dirichlet waveguide cutoff`

   Relevant primary result: [Gonzalez, Lavia, Blanc, arXiv1603.00499](https://arxiv.org/abs/1603.00499). Download URL https://arxiv.org/pdf/1603.00499. PDF bytes identify v3, 29June2018. It supplies separated-scattering background only; Section4's numerical Dirichlet limit is not a theorem. Other returned leads included arXiv1912.01565, arXivmath-ph/0212051, arXiv2603.27825, DLMF chapter30, and a soft-spheroid thesis; none was used or downloaded. Nonprimary aggregators and repository/software links were not relied on. Full source text used for calibration stays in LOCAL_ONLY. The exact web response is in the native transcript.

3. Native search_arxiv_theorems, num_results4 (file SEARCH02_ACTUAL_RETURN.json):

   `A Dirichlet obstacle of small volume may have nonvanishing acoustic scattering as it approaches a screen of positive Newtonian capacity; scattering convergence for thin sound-soft screens.`

   Returned 2111.12288 Theorem5.2 (elastic corner bound), 1705.09595 Theorem4 (hypersurface eigenfunction averages), 2206.01933 Theorems4.1 and5.1 (conductive transmission/corners). Off-topic for the actual screen/connector proof. No result used; no source download from this query.

4. Native search_arxiv_theorems, num_results3 (file SEARCH03_ACTUAL_RETURN.json):

   `The acoustic Helmholtz equation separates in prolate spheroidal coordinates. For an axial plane wave each regular angular spheroidal eigenfunction has nonzero endpoint values and a nonzero incoming radial coefficient.`

   Returned 1004.0016 Proposition8 (free plates), 1605.06626 Proposition2.3 (Helmholtz single layer), 1906.04769 Theorem1.1 (radiation on cones). No relevant carrying result. Confocal computation was supplied directly, then retired as prior calibration on lead's instruction.

5. Native search_arxiv_theorems, num_results3 (file SEARCH04_ACTUAL_RETURN.json):

   `For sound-soft acoustic scattering by a torus of fixed positive circular cross section and large major radius, the axisymmetric combined-field boundary operator converges to the two-dimensional disk operator, including the source surface measure.`

   Returned 2302.04512 Theorem2.4 (flat-torus length spectrum), math/0701383 spectral-convergence theorem twice (asymptotically conic spaces). No relevant carrying result. Staged C095 complete torus operator and a direct separated-target derivation supplied the actual proof. Search stopped; no further source collection followed.

Retrieval absence was never treated as a refutation. No worldwide novelty is asserted for the resulting scoped application.
