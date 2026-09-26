# Independent full review of frozen R4 V2

Terminal verdict: CHECKPOINT.

The main conditional attachment theorem, its all-face closure/distance consequences, and the local foreign-attachment fixture have complete arguments in the reviewed scope. One ancillary design sentence needs a conditional qualification before it is reused as a theorem. No service verdict or original uniqueness/counterpair conclusion is asserted.

## Exact object and exposure

Reviewed file: results/c018_original/C018_NATIVE_LEAD_001/phase_077/tasks/R4/PROOF_FROZEN_V2.md.

SHA256: 8e1f615c348662a32d454bd518190acb30b24cc9f6bffd624b516cca2b35a772.

The complete frozen proof was read. Before reading it I independently reconstructed and attacked the proposed theorem in R4_PREPROOF_ATTACK.md, SHA256 79518a140f38e393f6da1741f8d35a726c5cb77f7e0825eb042912e7115281aa. That independent record is retained unchanged. The exact C033 finite-order Lemma 1 and no-tangent Lemma A, including their complete proofs, had already been read from the staged C033_P.md bound in INPUT_BINDINGS.json. No current author proof informed the earlier reconstruction.

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE; nonauthor mathematical reviewer; Astra/ultra requested, hidden backend unverified. No descendant, verifier, external model session, Git, Goal, service/configuration modification, or installation was used. R4 owns the theorem; this document supplies audit evidence.

## 1. Exact hypotheses and the weaker cover condition

The proof keeps the original fixed k,d, coefficient-one plane, actual U1,U2, smooth one-sided bounded original obstacles, connected individual exteriors, and same full complex far field. H is a bounded connected component of the common true fluid on which delta=U1-U2 is not identically zero. It adds a genuine admissible candidate A with actual field F, then explicitly imposes

    G_A intersect D1 intersect D2 = empty,
    F=U2 on G_A intersect D1,
    F=U1 on G_A intersect D2.

These are construction-class hypotheses, not deductions about arbitrary same-data candidates. A j-face is a nonempty relatively open part of boundary(A) intersect H having actual F=Uj in an exterior open half-neighborhood at each of its points. The face has Dirichlet trace zero; no Neumann condition is imposed against material.

This resolves both precision requirements in my independent pre-proof audit: actual branch equality is explicit, and adjacency means open fluid equality, not merely equality of zero traces.

The weaker interior cover is enough. The set O=G_A intersect D1 is open and avoids D2. If it met Gamma2, any sufficiently small one-sided chart about that point would put interior D2 points in O, contrary to the cover. Thus O is contained in G2, even though the cover does not forbid candidate fluid at every isolated point of Gamma1 intersect Gamma2. All applications of U2 in O are therefore on its true domain. The symmetric inclusion is identical.

The ancillary derivation for an a.e. selector of whole zero extensions is also valid. Retained open common material would force F=0 there, contradicting the nonzero physical field on connected G_A. On O, continuity upgrades the a.e. identity F(F-U2)=0 to a pointwise identity. Near U2 nonzero, F/U2 takes values in {0,1} and is locally constant. The zero value would again force an open zero field. Hence F=U2 wherever U2 is nonzero, and density of that set plus continuity gives the equality throughout O. This argument does not extend to arbitrary mixtures or arbitrary physical fields.

## 2. Independent check of the local geometry

Fact I is exact. If n_A differs from n1, the vector v=n_A-n1 obeys n_A dot v>0 and n1 dot v<0. Smooth defining-function expansions yield a nonempty open cone of candidate fluid inside D1 arbitrarily close to the joint candidate/original wall point. The weak cover puts that open cone inside G2. If the same point lies on Gamma2 and n2=-n_A, then n2 dot v<0 as well, so the cone enters both original interiors, a contradiction. The proof needs no assumption about the relationship of n1 and n2, and does not relabel hidden contacts as exposed contacts.

Fact II is likewise complete. If two outward unit normals are not opposite, their sum has strictly positive inner product with both. The implicit-function theorem therefore makes both walls graphs along that direction, both exterior sides lying above their respective graphs. A sufficiently small base disk and a top level above both graphs give a connected common exterior epigraph. This covers both equal and transverse normals. It is a specific local chart; no global connectivity of the common exterior is inferred.

The word "cone" can be interpreted as a sufficiently short truncated cone contained in the chosen neighborhood. In the final joint-contact paragraph, one first chooses the common graph chart and then a sufficiently short open portion of the cone and one sufficiently small selected collar inside it. No uniform collar width, common radius for all face points, or global connectedness of H intersect G_A is needed.

## 3. Main attachment theorem: all contact cases

Suppose q lies in closure(M) intersect Gamma1. Closedness of boundary(A) puts q there too. Since M lies in H and H is contained in G2, q lies either in G2 or on Gamma2; it cannot lie in interior D2.

For n_A=n1 the author uses the exact C033 no-tangent lemma. Both walls are tangent graphs; the projection of the relatively open M is open and accumulates at q, lies strictly on the true G1 side, and has zero U1 trace. Re U1 is nonzero as a physical Helmholtz field, with finite boundary order by the carrying lemma. The divided-difference argument yields the contradiction without division by a normal derivative. Critical zeros and arbitrarily flat accumulating parameter sets are covered. The author does not need to assume A's entire exterior lies in G1.

For n_A different from n1, including the opposite orientation, Fact I gives candidate fluid in D1 carrying U2. If q is in G2, a small candidate exterior half-chart lies in G2 and is connected. Analytic continuation gives F=U2 throughout it. One nearby selected M collar lies there and in H, so U1=F=U2 on an open subset of H, contradicting the unequal-pocket hypothesis by continuation on connected H.

If q lies on Gamma2, Fact I rules out opposite candidate/Gamma2 normals and Fact II supplies the connected local G_A intersect G2 epigraph. Both the U2-only cone and a selected M collar lie in that same chart after taking small portions. The same continuation contradiction follows. The common domain used here is G_A intersect G2, not an assumed connected local H, and equality on H is the derived contradiction rather than an input.

These cases exhaust every outward normal and every allowed location of q. No unsupported implication was found in conclusion closure(M) intersect Gamma1=empty or its symmetric counterpart. Since boundary(H) is contained in Gamma1 union Gamma2, any attachment to boundary(H), **if present**, lies on the exclusive foreign wall Gamma_(3-j) intersect Gj.

## 4. All-face union and closure separation

The union of all j-faces is relatively open and retains the pointwise open-collar property: each of its points belongs to at least one of the faces defining the union. The main theorem therefore applies to the union itself, not merely to finitely many face pieces. Its closure is a compact subset of compact boundary(A), and is disjoint from compact Gamma_j. For a nonempty face locus this gives strictly positive distance for the fixed candidate and pocket. No uniform bound across candidates is supplied or claimed.

The disjointness of opposite-label closures is also correct. A common limit q inside H has a sufficiently small connected candidate exterior chart contained in H. Approaching collars of the two labels both lie in that chart after shrinking, so continuation forces equality of U1,U2 on an open subset of H. A common limit on boundary(H) lies on at least one original wall; the corresponding own-wall exclusion for one of the labels gives the contradiction. The proof retains the equal-pocket exception and never treats physical material as a fluid seam.

## 5. One ancillary wording gap

Section 5 says, after excluding a joint rim:

> Its U1 side must exit H through the exclusive Γ2 wall, while its U2 side must exit through exclusive Γ1.

Taken as an unconditional assertion about the faces defined in Sections 1–4, this is stronger than the proved result. Those sections restrict the location of an exit if its closure reaches boundary(H); they do not establish that an arbitrary face must exit. A face may be an arbitrarily small relatively open subpatch whose closure stays inside H. Even for maximal all-face loci, existence of an exit requires a stated complete-separator topology or incidence argument, not merely positive distance from an old wall.

Safe exact repair: "If a labeled face closure reaches boundary(H), its attachment can only be on the exclusive foreign wall: Gamma2 intersect G1 for label 1, and Gamma1 intersect G2 for label 2." A stronger exit-existence conclusion can be reviewed separately with its additional hypotheses and proof. This issue does not affect equation (5), equation (6), or the proved disjointness of the two label closures. It must not be silently included in a fresh theorem.

This is missing supporting inference for the unconditional wording, not a physical counterexample to the main theorem.

## 6. Independent check of the foreign-attachment fixture

Section 6 is explicitly auxiliary. The old foreign wall is z=-epsilon psi(x), with psi flat and zero on x<=0 and positive on x>0. The new wall is z=0 carrying U1=sin(kz). U1 is an exact Helmholtz solution, vanishes on the new wall, and has nonzero inward derivative k. The new wall is strictly on the true foreign-fluid side for x>0, so C033's same-field tangent-sheet prohibition is not applicable to this attachment: the field vanishing on the old foreign wall is U2, not U1.

The proof supplies U2 by a genuine small-domain Dirichlet construction. The lower graph modification agrees with a sphere away from the patch and is smooth at the unmodified equatorial rim. Taking the sphere radius and graph perturbation small gives a connected smooth bounded domain inside a cube with k^2 L^2<1. Zero extension into that cube gives the stated Poincare estimate; the bilinear form is coercive. One may extend the smooth boundary datum into the domain and use Hilbert-space representation on H01 to obtain the unique weak solution, with local smoothness at the zero lower patch from the same standard boundary regularity used in C033.

The negative-part test proves nonnegativity. Nonzero boundary data rule out the zero solution. Since Delta v=-k^2 v<=0, an interior zero would force vanishing on small balls by the spherical-average minimum argument and then everywhere; thus v is positive inside. The displayed annular barrier has Delta b>=0 for large alpha. Comparison for v-tb, followed along the inward tangent-ball radius, gives strictly positive inward derivative at the origin. Scaling it to 2k is allowed in this auxiliary local example and is not a rescaling of any original coefficient-one incident field.

Consequently both attachment derivatives are nonzero and unequal. On x>0,z=0 the old foreign field U2 is positive while U1 is zero; on the retained old wall x<0,z=0 both zero traces hold. The material boundary retains the U1 normal source and is not an internal fluid seam. This exactly refutes the stronger local assertion that every foreign attachment must occur at a critical zero or must match the two original Cauchy data. It supplies no global obstacle, outgoing field, same-data pair, or original construction.

The whole-closure countertest is exact as well. The zero set of sin(kz) is a union of discrete parallel planes. A connected surface contained in it has constant height. A nonempty compact boundaryless smooth embedded surface cannot lie in one plane, because its planar inclusion is locally open while its image is compact. Thus these local zero faces cannot be capped into a complete compact zero wall of this auxiliary field.

No author code or numerical output was needed for these analytic checks. The author's finite normal/flat-function computations are not treated here as an independently replayed certificate.

## 7. Scope, dependencies, and remaining arrow

Accepted as nonauthor audit findings: the exact selected-candidate attachment theorem (5), its fixed-candidate distance consequence (6), disjoint opposite-label closures, endpoint/equal-pocket scope tests, and the explicitly local foreign-attachment/whole-closure fixture. The ancillary unconditional exit sentence requires the qualification in Section 5 above. None of these findings is a service verdict.

The non-elementary carrying dependency is the exact C033 finite-boundary-order/no-tangent proof, not its historical status. Interior analyticity and unique continuation are used only on actual connected Helmholtz domains; the old C033 proof gives their harmonic-lift justification. No additional search result or analytic-boundary theorem is imported.

First open arrow toward the original problem: show that an arbitrary hypothetical original pair yields a nonendpoint complete smooth selected candidate satisfying the theorem's class hypotheses, or derive an intrinsic contradiction without assuming such a candidate. This proof does neither. Failure of a prescribed attachment mechanism does not alone refute the original pair.

## Reproduction

Check the frozen author SHA256 above; read its complete Sections 1–8 and the exact C033 Lemmas 1/A; compare the local normal cases against R4_PREPROOF_ATTACK.md; verify the Section 5 wording is either qualified or omitted from the selected statement. No computational certificate or formal build is claimed.
