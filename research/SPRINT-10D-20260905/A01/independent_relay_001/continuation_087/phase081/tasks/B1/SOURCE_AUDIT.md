# B1 primary-source and search audit

All carrying results in PHASE_SENSITIVE_RETURN.md are derived explicitly. Search output did not supply a terminal inverse theorem, and no off-target theorem is used as a premise.

## Primary material actually obtained and read

1. **Spence, Chandler-Wilde, Graham, Smyshlyaev (2011).** *A new frequency-uniform coercive boundary integral equation for acoustic scattering*. Communications on Pure and Applied Mathematics 64, 1384–1415. paper_id=SCWGS2011; DOI=10.1002/cpa.20378; arXiv id not used. URL: https://www.personal.reading.ac.uk/~sms03snc/SCWGS11Published.pdf . Local PDF and extracted text: sources/SCWGS11.pdf, sources/SCWGS11.txt. Read section 1.1, the Green-identity derivation in section 1.3, complete Lemmas 2.1–2.4 including their proofs, and the carrying multiplier proof segment in section 4.

   Exact background facts consulted: an outgoing Helmholtz solution outside a ball has a differentiable expansion exp(ikr)r^(-1)(f1(θ)+r^(-1)f2(θ)+O(r^-2)) in three dimensions; Green's identity equates imaginary boundary fluxes with the far-field L² flux. PROOF.md rederives the flux identity with its own explicit normalization and the correct material-to-fluid normal. The paper's total field is incident plus outgoing scattered field, matching this distinction.

   Not imported: its uniform coercivity theorem assumes a Lipschitz star-shaped obstacle and relies on x·ν with the corresponding favorable sign. That hypothesis is absent for the original arbitrary smooth class, and applying its single-obstacle bound to a signed two-wall difference would require an additional comparison argument. The relevant obstruction is geometric sign and source support, not a missing direct-problem invertibility theorem.

2. **NIST Digital Library of Mathematical Functions, §10.49.** paper_id=NIST-DLMF; theorem/formula ids=10.49.6 and 10.49.17–18; arXiv not applicable. URL: https://dlmf.nist.gov/10.49 . Saved primary HTML: sources/DLMF_10_49.html. Read definitions of integer-order spherical j_l,y_l,h_l^(1), finite Hankel expansion, sums-of-squares coefficients, and derivation notes. The complete modulus formula used in the nonselected diagnostic is stated and proved directly in ACTUAL_PLANE_SIGN_TEST.md. It is not applied to cylindrical or modified Bessel functions.

No abstract from a different PDE is used as an external theorem. Public acoustic torque search results were background terminology only and were not downloaded or imported because the new rotation-after-annihilation calculation is fully explicit.

## Actual native theorem searches

Native search_arxiv_theorems was called for: single-column scattering/time reversal; angular support versus entire Dirichlet waves; radiation-pressure/derivative flux; all-order spherical Hankel tail bounds; postrotation phase-current flux; and fixed-geometry component-level phase reconstruction. Exact native outputs retained here include search_initial_raw.json, search_flux_raw.json, search_hankel_raw.json, search_postrotation_raw.json and search_fixed_geometry_raw.json. The searches returned partial/nonmatching results and supplied no imported theorem. No theorem-search absence is evidence of falsity.

The queries mostly returned other-PDE, multiple-data, corner, or different-dimensional results. Consequently the lane stopped leaning on retrieval and completed the direct Green, surface-jet, source-layer, angular-moment, and exact auxiliary calculations.

## Current-author exposure change

B1/PROOF.md and its initial RESULT were frozen before reading the released STRATEGY/A2_TERMINAL_REVIEW.md. The latter was read only on the lead's explicit instruction. It supplied the precisely restricted axial-generator hierarchy to test. No A2 unfinished proof was read. At that stage no other current discovery draft had been read. The postrotation extension was identified as outside that restricted hierarchy, not as a refutation of the strategy review's correctly scoped statement.

The initial result is preserved in RESULT_initial.md. The small-ball all-tail computation had already run before the lead asked not to spend more on local sign tests; it is saved as nonselected and is not recommended as a main follow-through.

After the postrotation result was frozen, the lead explicitly released STRATEGY/CONCENTRATION_COMPARISON.md and requested a reduction on B2's complete return kernel. Read in full: B2/STATEMENT.md, PROOF.md and HOSTILE_TESTS_AND_RETURN.md. Before freezing the carrying addendum, read B2/STATEMENT_V2.md, PROOF_V2.md and REPAIR_NOTE_V2.md completely; only B2 V2 is a current dependency. Its corrected pair claim requires exact matching on the unbounded common exterior, rather than merely a common asymptotic. Its section 1 contains the complete scoped combined-potential/exterior uniqueness proof segment consulted here. B1 FIXED_GEOMETRY_RETURN_V2 section 9 independently expands Green signs, analytic far-field representation, outgoing uniqueness and phase reconstruction.

The lead and PHYSICS independently found that finite quadratic-form relations on the candidate span cannot be imposed automatically on an arbitrary external analytic target. B1 V2 restricts the finite reduction to two responses in the same fixed span, and records both the exact physical translated-ball hostile test supplied by PHYSICS and an exact analytic weighted-reflection test developed from the lead's suggestion. All earlier files remain available and are labeled superseded in RESULT.md. The infinite-hierarchy fixed-geometry theorem is unaffected. No reviewer message is treated as a verifier pass.
