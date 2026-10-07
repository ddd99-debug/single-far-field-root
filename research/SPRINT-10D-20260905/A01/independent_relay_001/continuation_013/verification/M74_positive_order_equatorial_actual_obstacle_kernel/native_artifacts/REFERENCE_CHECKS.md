# Primary-source checks and exact applicability

Run: 20260909T072120Z_1d2715097039

## 1. 0, 5; PUBLIC_SOURCES.md: Colton (2003), Theorems 3.1 and 3.2

Recorded: 2026-09-09T07:30:19.030355+00:00

**status:** checked

**source:** https://library.slmath.org/books/Book47/files/colton.pdf

**local_source:** sources/colton_2003.pdf

**pages_read:** printed pp. 79-81, including all of Theorems 3.1 and 3.2 proofs; p.81 visually checked

**arxiv_match_found:** False

**web_match_found:** True

**context_expansion:** The sphere Omega is S^2; F integrates the physical scattered far-field kernel against L^2 angular densities. D is a sound-soft obstacle, k is positive and fixed, and the exterior is connected.

**proof_check:** Spherical-harmonic radial coefficients obey the outgoing Hankel equation; zero far field forces every coefficient to vanish. Analyticity continues this through the exterior. The single-obstacle theorem then follows from zero scattered field and the full Dirichlet trace, with Fourier uniqueness for the incident density; the converse uses zero scattered solution. Reciprocity supplies injectivity of the adjoint and dense range.

**application_boundary:** Only these standard single-obstacle implications are sourced here. This theorem is not itself a distributional nested-pair theorem and supplies no hemisphere restriction. The submitted proof independently establishes that extension. Visual inspection confirms the conjugations in formula (3-4), which text extraction obscures.

**critical_errors**

None.

**gaps**

None.

## 2. 0, 5, 8; PUBLIC_SOURCES.md: Colton-Kress (2009), Theorem 2.1, Lemma 2.2, Corollary 2.3

Recorded: 2026-09-09T07:30:19.066575+00:00

**status:** checked

**source:** https://num.math.uni-goettingen.de/bibi/preprintserie/preprints/kress/colton-kress-2009.pdf

**local_source:** sources/colton_kress_2009.pdf

**pages_read:** printed pp.2-3 and 6-8; complete representation discussion and relevant proofs, pp.7-8 visually checked

**arxiv_match_found:** False

**web_match_found:** True

**context_expansion:** Radiating means the three-dimensional uniform Sommerfeld condition r(partial_r u-i k u)->0 for real k>0. The obstacle has C^2 connected boundary and connected exterior. The normal points out of the obstacle.

**proof_check:** The far-field formula follows by uniformly expanding the exterior Green kernel. The 2009 Rellich proof invokes the stated Atkinson-Wilcox expansion and recursion; that expansion is not proved there. The independently read 2003 spherical-harmonic proof supplies the same needed Rellich implication without importing that unproved-in-this-source expansion. Corollary 2.3 uses Im integral u partial_nu conjugate(u)>=0 and Green's radiation identity.

**application_boundary:** The constructed obstacle boundaries are analytic connected spheres. Differences of outgoing scattered fields satisfy these hypotheses. For an entire outgoing field, Green's identity inside every sphere gives zero imaginary flux; the far-field flux limit and Rellich give zero. No outgoing condition is imposed on arbitrary incident W_h except where the proof deduces it.

**critical_errors**

None.

**gaps**

None.

## 3. 0 and 5: outgoing exterior Dirichlet solvability and continuity

Recorded: 2026-09-09T07:30:19.082761+00:00

**status:** checked

**source:** https://num.math.uni-goettingen.de/bibi/preprintserie/preprints/kress/colton-kress-2009.pdf

**local_source:** sources/colton_kress_2009.pdf

**pages_read:** printed pp.9-10, complete Theorems 2.4-2.5 discussions and proof, visually checked

**arxiv_match_found:** False

**web_match_found:** True

**context_expansion:** For f in C(boundary D), seek a radiating solution in C^2(exterior) intersect C(closed exterior) with trace f. The source fixes combined-field coupling at 1; its conclusion needs no non-eigenvalue assumption.

**proof_check:** The combined-layer trace equation is identity plus compact operators. A homogeneous solution gives zero exterior field, and the jump relations and interior imaginary Green identity force the layer density to vanish. Fredholm yields existence and continuous dependence.

**application_boundary:** The source flags a C-to-C^1 regularity issue in its most general uniqueness formulation. Here data and boundaries are smooth; boundary regularity gives C^1 and Corollary 2.3 applies directly. Standard layer jump relations and Fredholm theory are explicit foundational dependencies, not fresh mathematical claims. Smooth dependence on direction follows from applying the fixed bounded inverse to the smooth plane-wave trace. The distributional extension is reconstructed in the submitted proof and the audit.

**critical_errors**

None.

**gaps**

None.

## 4. PUBLIC_SOURCES.md: other literature and search limitations

Recorded: 2026-09-09T07:30:19.111270+00:00

**status:** not_used_as_premise

**source:** https://citeseerx.ist.psu.edu/document?doi=3145708e740eca8818b62ac84b5230199dbc6268&repid=rep1&type=pdf

**arxiv_match_found:** False

**web_match_found:** True

**complete_proof_read:** False

**context_expansion:** Luke-Potthast and the other discarded leads are explicitly excluded from the proof's dependencies. The Luke-Potthast PDF could not be fetched in this audit; search snippets do not substitute for a full proof.

**application_boundary:** No conclusion relies on this inaccessible source, an absent search result, a non-eigenvalue theorem used at an eigenvalue, or a theorem about a penetrable medium. Missing access is preserved as a retrieval limitation, not classified as mathematical falsity. Historical claims about what the author read or executed are provenance, not proof evidence.

**critical_errors**

None.

**gaps**

None.

## 5. PROOF.md sections 5 and 7; smooth Dirichlet eigenfunction boundary regularity

Recorded: 2026-09-09T07:37:00.427229+00:00

**referenced_statement:** Let Omega be a bounded open subset of R^n with C-infinity boundary. If u belongs to H_0^1(Omega) and is a weak solution of -Delta u = lambda u on Omega, then u belongs to H^m(Omega) for every integer m and extends smoothly up to the boundary. More generally, if -Delta u=f, u in H_0^1(Omega), and f in H^m(Omega), then u in H^{m+2}(Omega).

**arxiv_query_first:** True

**arxiv_match_found:** False

**arxiv_related_results_found:** True

**arxiv_assessment**

- {"arxiv_id": "1711.00892", "result": "Related higher-order Schauder boundary statement, not the required Sobolev eigenfunction statement; no full-proof acceptance based on this retrieval."}
- {"arxiv_id": "1803.08291", "result": "Related general Sobolev boundary statement whose elliptic operator assumptions are deferred to (A.1); no exact contextual/full-proof acceptance based on this search extract."}
- {"arxiv_id": "2101.09380", "result": "Interior regularity only; compact containment cannot establish boundary regularity."}
- {"arxiv_id": "2301.01564", "result": "Related Schauder boundary theorem with already Holder-regular forcing; search extract alone does not supply the needed eigenfunction bootstrap or a complete proof."}
- {"arxiv_id": "1810.08435", "result": "Fractional higher-order setting and different spaces; not the classical smooth Dirichlet eigenfunction result."}

**web_match_found:** True

**primary_source:** {'author': 'Leon Simon', 'title': 'Lectures on PDE', 'url': 'https://math.stanford.edu/~lms/lecs-on-pde.pdf', 'local_pdf': 'simon_lectures_pde.pdf', 'local_raw_text': 'simon_lectures_pde_raw.txt', 'theorem': 'Lecture 9, Theorem 1', 'printed_pages': '88-90', 'pdf_zero_based_pages': [46, 47], 'boundary_definition_printed_page': 87}

**complete_relevant_proof_read:** True

**proof_reading_scope**

- Lecture 9 Definition 1, Theorem 1, and entire Dirichlet proof: printed pages 87-90, PDF zero-based pages 45-47.
- Lecture 6 equation and weak convention, principal ellipticity, Lemma 1 complete energy proof, and Theorem 1 difference quotient proof through its conclusion: printed pages 57-62, PDF zero-based pages 30-33. Later interpolation refinement is unnecessary when m=1.
- Lecture 8 constant-coefficient assumptions and Theorem 1 complete Fourier/mollification proof: printed pages 79-81, PDF zero-based pages 41-42.
- Lecture 8 half-space notation, lemma statement, extension operators, and complete proof including its odd-k0 case: printed pages 81-85, PDF zero-based pages 42-44.

**context_expansion:** H^r denotes integer weak-derivative Sobolev regularity; H_0^1 imposes zero trace. Smooth up to boundary means C^ell on the closure for every ell, not merely interior smoothness and not analytic extension through the boundary.

**specialization:** In Lecture 9 take m=1, a_(e_i,e_j)=delta_ij, a_(0,0)=k^2, all other a=0, and all f_beta=0. Its (-1)^m convention gives -Delta u-k^2u=0. Principal coercivity holds with constant 1 and zero defect. Arbitrarily smooth coefficients and boundary satisfy the theorem for every integer regularity index. A finite boundary/interior cover gives all global integer Sobolev orders. Sobolev embedding yields C^infinity up to the boundary. Apply to real and imaginary parts for complex eigenfunctions.

**downstream_checks**

- In section 5 the connected annulus has analytic (hence C^infinity) compact boundary, and phi is a weak Dirichlet eigenfunction. Division by w is consequently justified by smooth boundary coordinates and the displayed elementary integral identity.
- In section 7 each eigenfunction has H^2 and zero trace; multiplication by smooth bounded x_v preserves H^2 and zero trace, permitting the Dirichlet Laplacian self-adjointness calculation.
- The theorem is a regularity result; it has no requirement that k^2 avoid Dirichlet eigenvalues and does not assert smoothness across the boundary as a Helmholtz solution.

**retrieval_limitations**

- {"url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "issue": "Direct urllib download failed with SSLEOFError, preserved in download_log.json. Built-in web access succeeded. Hunter higher-order theorem was not accepted as the complete-proof source because its displayed higher-order conclusion does not contain the full induction."}

**critical_error:** None

**gap:** None

**status:** matched_and_applicable

**source_display_caveat:** The theorem and final proof page were visually checked. Printed p. 90 has typographical omissions in the difference-quotient identity and suppresses coefficient-commutator terms in the displayed estimate. APPLICABILITY_AUDIT.md explicitly reconstructs the exact second-order identity and bounds those terms by the existing H^1 energy estimate. No literal acceptance of the incomplete display is required.

**visual_reading_artifacts**

- simon_boundary-047.png
- simon_boundary-048.png

**critical_errors**

None.

**gaps**

None.

**root_check:** Root independently read the full Lecture 9 theorem proof pp.88-90, the supplied source definitions and the supporting reconstruction; verified the m=1 signs, coercivity, commutator bounds, local trace lifting and all downstream hypotheses.

