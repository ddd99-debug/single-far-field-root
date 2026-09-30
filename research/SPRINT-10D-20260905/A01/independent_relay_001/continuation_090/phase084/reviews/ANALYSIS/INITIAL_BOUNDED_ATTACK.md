# C090 independent analysis: initial bounded attack

Status: INITIAL_BOUNDED_ATTACK_ONLY. No complete final statement/proof has been reviewed.
Role: independent nonauthor analysis reviewer; RH_MODE=RETHLAS_ONLY.
History visibility: HISTORY_AWARE_WITH_FROZEN_DEPENDENCIES. Model requested gpt-6-astra/ultra; effective backend UNKNOWN.
Exclusive authoring area: this reviews/ANALYSIS directory. No author file modified.

## Inputs actually read
COMMON_INPUT.md, USER_ATTACHMENT.md and BOUNDARY.json in full; input/ORIGINAL_PROBLEM.md in full; C089 RESULT.md and complete submitted A–E statement in full; AMPLITUDE_NORM_PROOF.md in full; actual resp1_structured.json in full; relevant fixed-domain outgoing foundation (Appendix F) and actual Euler derivative/reciprocity section A3 in SUBMITTED_PROOF_REQ1.md. The numerical arrays and numerical claims are outside this bounded analysis review.

## Preliminary mathematical assessment
The attachment's fixed-base bilinear H^{1/2} estimate is consistent with the complete actual Hessian and the outgoing reciprocal representation. For smooth real controls the pairing is a legitimate H^{-1/2}–H^{1/2} duality; the conjugation convention can be carried by conjugating the test multiplier and cannot change the absolute-value estimate. The curvature product is L^1-controlled. No division by q is required. This assessment is not yet a review of the moving-base theorem.

## Hostile checks required of the frozen proof
1. The safe neighborhood must consist of all real smooth graph controls in one finite C^{m,alpha} ball, without an unmentioned C-infinity bounded subset. Its radius must imply an ambient diffeomorphism preserving every component and connected exterior.
2. The complete outgoing inverse must be uniformly bounded in specified spaces. A fixed-reference variational operator perturbation is legitimate only after bounding the coefficient perturbation in the V-to-V* operator norm and giving a Neumann-series radius against the actual fixed inverse. Pointwise invertibility plus the word continuity does not establish the claimed uniformity.
3. Boundary regularity must be finite and quantitatively sufficient for q and reciprocal-kernel multipliers, and for derivatives of the transport coefficients. Smoothness of each individual boundary does not uniformly control these objects across a C^{m,alpha} ball.
4. H^{1/2} pullback needs both the Lipschitz distortion of distances and the surface Jacobian. Dual pullback must use the appropriate area weight. Multiplication by a uniformly Lipschitz coefficient on a two-dimensional compact surface is sufficient, but the proof must produce that bound.
5. The current-surface velocity of the original graph line generally has a tangential component. The second trace must retain all spatial-Hessian/transport terms and the appropriate acceleration convention. Taking the fixed-base normal formula at every moving point without deriving this is a gap.
6. Terms containing h grad h cannot be estimated pointwise by H^{1/2} squared. The author must show their paired cancellation or closed-surface integration by parts, with all coefficient derivatives and chart-cutoff contributions controlled uniformly.
7. Taylor integration is over an actual smooth one-parameter family of admissible obstacles. Extending the Hessian bilinear map to H^{1/2} does not define an obstacle or an actual far field for every rough graph.
8. Frequency independence refers to wall-control oscillation frequency at fixed physical k. Constants may depend on the fixed k and fixed obstacle. The old n-oscillation Hessian growth is exactly compatible with an H^{1/2}-squared bound and contradicts only the stated weaker norms.
9. A two-sided corollary keeps the actual two exteriors and real physical loads. It supplies a conditional remainder only, not residual-direction solvability, a right inverse, high-regularity safety, cumulative compactness, a distinct endpoint or either original alternative.

## Current first unproved implication
The uniform moving-base Hessian bound in original graph coordinates, including its PDE inverse and transport estimates, has not yet been supplied for review. This is missing evidence at this stage, not a demonstrated false claim.

## Search
Actual native search_arxiv_theorems was called for shape-Hessian/H^{1/2}/outgoing domain perturbation. Its five results were not directly applicable and no retrieved theorem was adopted. The exact return is SEARCH_INITIAL.json. Web search located Costabel–Le Louer arXiv:1105.2474, whose smooth-deformation scope is contextual only here; no theorem from the paper is being used before full text/proof inspection.

## Separation
This note specifies tests rather than repairs. Any subsequent reviewer-originated repair will be separately identified and requires the other independent review. Await the exact frozen combined statement/proof and their hashes.

