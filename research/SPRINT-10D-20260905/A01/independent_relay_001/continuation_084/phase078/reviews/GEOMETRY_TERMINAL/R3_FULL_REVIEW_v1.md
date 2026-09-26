# Independent bound review: R3 filled-component recombination v1

Role: C084 nonauthor GEOMETRY_TERMINAL; RH_MODE=RETHLAS_ONLY. Read the entire bound statement and proof, and reconstructed the carrying smooth-solid separation, original-wall regularity, Rellich/continuation and signed-source dependencies from the staged C033 and B4 texts. Initial hostile geometry tests were recorded before reading this author draft. No verifier call, prior verdict, or author consensus was used.

## Exact binding

- STATEMENT_v1.md: `5d6a5681018b941c4eedf419de1075e29c8a35b12873e91e38e7a6c0cedd4f5f`.
- PROOF_v1.md: `1d93e0565e4fa690b08380010877774141b861f31dd22489238fe1e8c2c90afa`.
- C033_P.md: `b5f7f3af282308ede31607404922070735ca859e668b5ad234b4d708ad4f433e`.
- B4_CARRYING_FOUNDATIONS.md: `a628f01cab6efeddb9d38bc2a651ab164d36bc1b0f923dc4f3ab0a423a2b04fa`.

Exact author bytes are copied as BOUND_R3_STATEMENT_v1.md and BOUND_R3_PROOF_v1.md. Full relative input paths are in R3_BOUND_INPUT_HASHES.sha256.

## Review decision and first unsupported implication

No unsupported implication or needed mathematical repair was found in assertions 1--5 of the exact selected statement. This supports the scoped recombination/reduction theorem as written; it is an independent informal proof review, not a service acceptance or resolution of the original problem.

The first unsupported implication beyond the proved scope is exclusion or construction of an equal-data pair with ONE differing filled component while retaining arbitrary unchanged physical background. Neither the existence of a third nonendpoint wall nor a C083 disagreement-pocket split follows. The author explicitly says this, so it is a terminal limitation, not a gap in the selected theorem.

## Reconstructed geometry dependencies

1. **Complete solids.** Compact smooth boundary components are finite. Smooth Jordan separation and the connected original exterior force each boundary component's bounded side to be a complete material component. The original one-sided chart excludes touching closures of distinct components of one obstacle. The finite exterior-collar detour proves exterior connectedness of any selected union of mutually separated complete solids. This is the exact elementary separation content already present in C033 section 2, not new contact rigidity.

2. **Rough filled clusters.** For F=closure(D1) union closure(D2), every bounded component H of its complement has boundary contained in F, so closure(H) is a connected subset of K=R3 minus E meeting F. Every K-component therefore contains at least one of finitely many complete original material closures. This proves finiteness without counting H, intersection curves, or pieces of boundary(K). Positive separation follows only AFTER finiteness is proved. No smoothness of K is used.

3. **Individual filling.** A bounded component V of the complement of K_alpha would be disjoint from the connected unbounded E. Its connected closure would then lie in K, meet K_alpha, and extend beyond that maximal connected component: contradiction. Each original H assigned to K_alpha is clopen in R3 minus F_alpha because its whole boundary is in F_alpha; hence it remains a bounded complementary component when other clusters are removed. These arguments justify the exact individual filled hull, including all accumulating pockets.

4. **Artificial enclosures.** Positively separated compact K_alpha admit disjoint neighborhoods and smooth cutoffs. Regular superlevels provide smooth enclosures without rounding K or changing a physical wall. The entire boundary is outside every K_beta, hence in E, and compactness gives a collar in E. Selecting the superlevel component containing connected K_alpha is legitimate. Holes in the artificial enclosure are allowed and harmless.

## Physical construction and source audit

5. **Every exterior point is covered.** E and B_alpha intersect G_selected cover the constructed exterior. Outside E a point belongs to one K_alpha; avoiding the selected material makes it a true point of the selected original exterior. This includes unselected original-wall points. Across different alpha the enclosures are disjoint. All remaining overlaps are open subsets of E, where actual fields agree by Rellich and continuation. Values and all derivatives therefore glue. No hidden H equality is assumed.

6. **Whole material wall and incidence.** The selected walls are complete original walls inside their enclosures. Their exterior collars carry the corresponding original field, hence the full zero trace and its actual normal trace. The field equals the original total field near infinity, retaining the coefficient-one exp(ik x dot d); only its scattered part is outgoing. Direct outgoing Dirichlet uniqueness identifies this as the actual physical solution without an interior spectral assumption.

7. **One active cluster, background retained.** Replacing only one active K_alpha configuration preserves all other original D1 components. Their closures are separated from K_alpha. Finite collar detours inside the connected complement of K_alpha show the new common exterior is exactly the complement of K_alpha union closure(C). Every old cavity inside K_alpha stays bounded because its complete boundary remains in F_alpha. Thus the new filled union has one differing component and unchanged individual background components. Nothing deletes their fields or changes the active cluster's illumination. The forward implication from an arbitrary distinct original pair and the trivial subclass converse establish the exact uniqueness equivalence.

8. **No C083 split.** Every original H avoids both original closures, hence all selected closures. Its whole set remains fluid, with one selected original field on ALL of it. No newly selected boundary intersects H. Therefore even a nonendpoint hybrid supplies no new face or actual split inside H.

9. **Sources.** The zero-extension sign is positive for the normal pointing material-to-fluid. Original whole zero trace eliminates the value-jump term; this is not a pre-WALL candidate extension. The cutoff derivatives lie in E, where W2-W1 and all derivatives vanish. The localized source is exactly q2 on complete selected Gamma2 components minus q1 on complete Gamma1 components. Common-wall densities are combined, never individually declared zero. All unchanged sources remain in W_sigma. The compact difference uses only zero extensions inside solids, never an illicit physical-field evaluation there. Both traces on any artificial cap inside H are retained; enclosing caps are in E where both difference traces vanish. The full outer nonhomogeneous incidence persists.

10. **Nonzero source and zero moments.** Unequal regular-open local materials give a nonempty strict open difference. The appropriate actual field cannot vanish there by connected-domain continuation and the original plane-wave asymptotics. Thus w_alpha is nonzero. A compactly supported homogeneous global Helmholtz field must vanish, so Lw_alpha is nonzero too. Its zero pairing with entire Helmholtz tests is the compact integration-by-parts identity, and the proof correctly draws no source-erasure conclusion from it.

## Hostile tests and deduplication

The independent infinite-latitude test G1 defeats finite-crossing and smooth-envelope assumptions, but R3 makes neither. Its rough filled K has one component and can be enclosed by a smooth surface in E. The independent polar-shell test G2 has a hidden ball in the common exterior; R3 fills it into one K and retains it whole whenever the corresponding material selection is made. These tests validate the GEOMETRY obligations only: they are not known equal-data pairs and cannot test actual field equality on E.

C033 already supplies complete smooth-solid topology, actual whole-component hybrid gluing, and signed compact source accounting under its no-exposed-transverse-contact hypothesis T=empty. R3 reuses these techniques but does not assume that hypothesis or C033's finite exposed-contact conclusions. Its additional content is the finite ROUGH filled-cluster construction for arbitrary original pairs and the precise one-active-filled-component reduction with background retained. C033 exposed transversality and finite-order contact arguments are unnecessary dependencies here. C083 is not a carrying dependency of this proof, and its stronger split mechanism is not obtained.

## Original terminal effect

This is a valid reduction of any hypothetical ambiguity to one spatially connected filled ambiguity, with arbitrary actual background retained. It constructs actual hybrids only FROM an already hypothesized equal-data pair. When the original filled union is connected, the reduction does not simplify the hard internal geometry. It yields neither a first admissible counterpair nor original full-class uniqueness, and it imposes no proved new restriction inside the remaining active cluster.

Reproducibility: compare the exact hashes, read the bound statement/proof and staged carrying sections, then check the ten reconstructed steps above. No computation or external unpublished theorem is required. Reviewer-generated G1/G2 remain diagnostic until separately reviewed and are not carrying premises of the acceptance.

Terminal verdict: CHECKPOINT.
