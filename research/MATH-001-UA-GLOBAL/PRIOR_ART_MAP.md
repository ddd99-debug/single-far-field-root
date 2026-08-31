# Lane E — primary-literature hostile audit

## Search protocol and limitation

External primary-source access was available for arXiv HTML/PDF, author-hosted PDFs, and several official publisher pages. The audit compared theorem hypotheses line by line with the frozen coefficient-one, fixed-(k,d), arbitrary-smooth-obstacle quantifiers. The paywalled full text of Colton--Sleeman (1983) and Gintides (2005) was unavailable; neither is used decisively. Their size-scoped results are subsumed by accessible sources below. No exhaustive claim about all publications after the search date is made.

## Source card E1 — Stefanov--Uhlmann local uniqueness

PRIMARY_SOURCE = Plamen Stefanov and Gunther Uhlmann, “Local Uniqueness for the Fixed Energy Fixed Angle Inverse Problem,” author PDF: https://www.math.purdue.edu/~stefanop/publications/obst.pdf

EXACT_THEOREM = Theorem 1: fix k0>0 and theta0. If O_- is contained in O_j, O_j is contained in O_+ (j=1,2), Vol(O_+ minus O_-) < omega_n k0^(-n), and the two full observation-angle amplitudes at (k0,theta0) agree, then O_1=O_2. It also yields uniqueness for sufficiently small boundary-normal perturbations of any fixed obstacle.

EXACT_HYPOTHESES = Compact C2 obstacles with connected complements; a common inner/outer sandwich; explicit volume smallness; one fixed frequency and incidence; all observation directions.

EXPLICIT_INSTANTIATION = A hypothetical collision component G is a k0-squared Dirichlet eigen-domain. Lemma 1 gives omega_n <= k0^n Vol(G), excluding a collision whenever every possible discrepancy component lies in a smaller-volume sandwich.

DOES_IT_DECIDE_UA_GLOBAL_001 = NO

FIRST_FAILED_HYPOTHESIS = UA-GLOBAL-001 supplies no common sandwich or volume upper bound.

NOVEL_REMAINDER = Eliminate a pocket using coefficient-one provenance rather than a priori smallness.

## Source card E2 — Ikehata positive supersolutions

PRIMARY_SOURCE = Masaru Ikehata, “On uniqueness in the inverse obstacle problem via the positive supersolutions of the Helmholtz equation,” arXiv:1912.05139v1, https://arxiv.org/html/1912.05139v1

EXACT_THEOREM = Theorem 1.2: if admissible obstacles lie in a connected open Omega carrying a positive real C2 function v with Delta v+k0^2 v <= 0, then for k<=k0 one fixed incident plane-wave far field uniquely determines the sound-soft obstacle. Corollary 1.1 uses k^2<=lambda_1(Omega); later corollaries give cylindrical and slab instances.

EXACT_HYPOTHESES = Bounded C2 sound-soft obstacles with connected exterior, known containment in Omega, a positive supersolution on all of Omega, and the frequency bound.

EXPLICIT_INSTANTIATION = In a half-wavelength slab, a positive cosine excludes the discrepancy eigen-domain by a ground-state transform.

DOES_IT_DECIDE_UA_GLOBAL_001 = NO

FIRST_FAILED_HYPOTHESIS = No positive supersolution or global size/slab enclosure is furnished for an arbitrary physical pocket.

NOVEL_REMAINDER = Prove a physical no-pocket principle without a positive supersolution.

## Source card E3 — polyhedral uniqueness and corrigendum

PRIMARY_SOURCE = Giovanni Alessandrini and Luca Rondi, “Determining a sound-soft polyhedral scatterer by a single far-field measurement,” arXiv:math/0307004v2, https://arxiv.org/html/math/0307004 ; corrigendum arXiv:math/0601406, https://arxiv.org/abs/math/0601406

EXACT_THEOREM = Definition 2.1 and Theorems 2.2/2.4: a compact scatterer with connected exterior and boundary equal to a finite union of flat cells is uniquely determined at one k and one incidence; the physical nodal set has no flat point. The corrigendum repairs the nodal-domain ordering argument in Proposition 3.2 using the smallness of the critical set.

EXACT_HYPOTHESES = Polyhedral cells, including permitted cracks; connected exterior; flat reflection geometry; fixed k and incident direction.

EXPLICIT_INSTANTIATION = If two polyhedral scatterers differed, an exposed cell of one would be a flat open nodal patch of the other's field, contradicting Theorem 2.4.

DOES_IT_DECIDE_UA_GLOBAL_001 = NO

FIRST_FAILED_HYPOTHESIS = A smooth curved obstacle or pocket wall supplies no flat cell for the reflection/hidden-path mechanism.

NOVEL_REMAINDER = A curved-wall provenance principle or global current obstruction.

## Source card E4 — almost-sure fixed-column uniqueness

PRIMARY_SOURCE = Hongyu Liu, “Solving Schiffer's Problem in Inverse Scattering Theory Almost Surely,” arXiv:2408.10132v2, https://arxiv.org/html/2408.10132v2

EXACT_THEOREM = Theorem 2.1: for two distinct sound-soft obstacles, their far fields differ almost surely when k is randomly chosen in a fixed finite interval or d is randomly chosen on the sphere. Theorem 2.3 treats random incidence for a finite-dimensional a priori generating family.

EXACT_HYPOTHESES = A fixed obstacle pair, or finite-dimensional/countable a priori family; random k or d with the stated measure; analytic dependence.

EXPLICIT_INSTANTIATION = For a fixed pair, exceptional frequencies are discrete and exceptional incident directions have measure zero.

DOES_IT_DECIDE_UA_GLOBAL_001 = NO

FIRST_FAILED_HYPOTHESIS = The charter fixes one preassigned deterministic (k,d) and quantifies over all smooth obstacles.

NOVEL_REMAINDER = Rule out the exceptional deterministic column itself.

## Source card E5 — Genqian Liu claimed global solution

PRIMARY_SOURCE = Genqian Liu, “Uniqueness of scatterer in inverse acoustic obstacle scattering with a single incident plane wave,” arXiv:1610.03237v7, https://arxiv.org/html/1610.03237v7

EXACT_THEOREM = Theorem 1.1 claims that one full observation-angle amplitude at fixed alpha0 and k0 uniquely determines a C2 obstacle and its Dirichlet, Neumann, or impedance condition.

EXACT_HYPOTHESES = Bounded C2 obstacles in R3 with connected complements; one fixed incidence and frequency; all observation directions.

EXPLICIT_INSTANTIATION = In Case 2, the common exterior field restricted to a bounded discrepancy component is a complex Dirichlet eigenfunction at k0^2.

DOES_IT_DECIDE_UA_GLOBAL_001 = NO

FIRST_FAILED_HYPOTHESIS = Proof line (3.6) says the particular Dirichlet eigenfunction “must be real-valued.” Spectral theory supplies a real basis, but an element of a multiple eigenspace can be v+iw with independent real v,w. The frozen collision mechanism requires exactly such complex multiplicity, so the asserted reality and subsequent continuation of Im u_1^s are unjustified.

NOVEL_REMAINDER = Exclude the complex-multiplicity-two physical eigenrestriction without choosing a real phase.

## Source card E6 — Ramm claimed global solution

PRIMARY_SOURCE = Alexander G. Ramm, “Inverse Obstacle Scattering With Non-overdetermined Data,” Annals of Communications in Mathematics 7 (2024), 264–266, DOI 10.62072/acm.2024.070305, official page https://www.technoskypub.com/journals/acm-2024-070305/ ; author copy https://www.math.ksu.edu/~ramm/papers/697.pdf

EXACT_THEOREM = Theorem 1 claims that equality of A_1(beta)=A_2(beta) for all beta at one fixed incidence and frequency implies equality of sound-soft boundaries.

EXACT_HYPOTHESES = The displayed setup starts with nested bounded domains D_1 inside D_2 in R3 and smooth Dirichlet boundaries, while the theorem and remarks claim general obstacles.

EXPLICIT_INSTANTIATION = Equations (1)--(4) compare layer representations outside the two boundaries and then assert that equality (4), initially valid outside D_2, analytically continues throughout the exterior of D_1.

DOES_IT_DECIDE_UA_GLOBAL_001 = NO

FIRST_FAILED_HYPOTHESIS = The S_2 layer potential has its source on S_2, which lies inside the exterior of D_1 when strictly nested. Equality cannot be analytically continued through that source surface. Equation (3) therefore does not imply u=0 in D_2 minus D_1, and the proof does not supply the promised nonnested geometry.

NOVEL_REMAINDER = The source-jump failure is the unresolved cross-wall affine self-consistency gate.

## Source card E7 — flexible compact nodal topology

PRIMARY_SOURCE = Yaiza Canzani and Peter Sarnak, “Topology and Nesting of the Zero Set Components of Monochromatic Random Waves,” Communications on Pure and Applied Mathematics 72 (2019), 343–374, https://doi.org/10.1002/cpa.21795

EXACT_THEOREM = Theorem 2 constructs, for every finite connected rooted tree, a real entire unit-frequency Helmholtz solution with a compact nodal component having that nesting end, including desingularization and gradient control for topological stability.

EXACT_HYPOTHESES = Euclidean dimension n>=2, a prescribed finite rooted tree, and a freely constructed real entire monochromatic wave; positive k follows by scaling.

EXPLICIT_INSTANTIATION = Choose a tree with a bounded nested nodal component and scale it to the charter's k.

DOES_IT_DECIDE_UA_GLOBAL_001 = NO

FIRST_FAILED_HYPOTHESIS = The spherical spectral density is free; it is not the singleton atom delta_d plus a sound-soft obstacle far field.

NOVEL_REMAINDER = Exact coefficient-one physical realization, not nodal-set flexibility.

## Source card E8 — supplied half-wavelength manuscript

PRIMARY_SOURCE = Supplied repository manuscript “one-plane-wave-half-wavelength-slab(1).pdf” (13 pages), visually rendered and text-audited; treated only as a scoped working source.

EXACT_THEOREM = For two admissible sound-soft obstacles with the same fixed-column far field, k W_d(D_1 union D_2) <= pi implies equality, including the equality case. The proof combines discrepancy-component multiplicity at least two with a positive phase/ground-state transform.

EXACT_HYPOTHESES = A terminal collision, smooth admissible obstacles, the directional-width bound on their union, one fixed k,d, and the manuscript's discrepancy trace steps.

EXPLICIT_INSTANTIATION = A positive cosine on the half-wavelength slab excludes the multiplicity-two discrepancy domain.

DOES_IT_DECIDE_UA_GLOBAL_001 = NO

FIRST_FAILED_HYPOTHESIS = An arbitrary pocket need not occur inside an obstacle union with k W_d <= pi.

NOVEL_REMAINDER = Remove the half-wavelength/positive-supersolution restriction using coefficient-one radiation structure.

## Literature synthesis

Accessible primary sources support conditional smallness, flat/polyhedral, local, and almost-sure results, plus flexible generalized-incidence nodal geometry. They do not contain a valid deterministic theorem in the frozen all-smooth, one-preassigned-column scope. Two papers claiming that scope fail at explicit complex-phase or layer-source-continuation lines. No primary source located an exact coefficient-one physical pocket.
