# Initial independent full-proof review

Terminal verdict: AUDIT_FAILED.

Exact scope: the complete initial A4 PROOF.md bytes in review_snapshot_0455/A4_PROOF.md, SHA256 ded546c678b8cb071c733349a68d2cdca62286da76322459c1f6781f54d5846d, contain a false ancillary topological assertion. This verdict does not reject the central component-preservation theorem, and does not concern the original problem. B2/C2 selected physical arguments have no gap identified in this pass.

## First false line

A4 Section4 states that equality O=G_Dplus is not required and that regularization can restore an interior nodal slit to the exterior. The claim is repeated more explicitly in Section8 item3: "The unneeded assertion O=G_Dplus can fail for nodal slits." Under the EXACT Section1 construction this is false.

Here K=closure(D2) union closure(V1) union ... union closure(Vm)=closure(D2 union V1 union ... union Vm), with a FINITE collection of open sets. Therefore K is regular closed and R3 minus K is regular open. A connected component O of any regular-open set R is regular open: int(closure(O)) subset int(closure(R))=R, and every point of int(closure(O)) has a connected ball in R meeting O, hence lies in O. Thus

    G_Dplus=int(closure(O))=O.

This argument was independently derived and saved in HULL_TOPOLOGY_REPAIR.md BEFORE reading A4. B2/C2 also prove the same equality through regular-closed hull arguments, but agreement is not used as a proof.

The weaker A4 current proof using connected int(closure(O)) remains valid. The component-preservation, collar obstruction and transverse-contact construction in Sections3–6 do not need the false claim. The repair should remove the false possibility and correct the claim that a correct earlier equality was invalid. Preserve earlier drafts and the erroneous rejection narrative as historical failed material.

## Other reviewed statements

B2 Section2 and C2 Section2 correctly fill every bounded complement pocket, prove exact connected exterior, retain all original sources, and restrict an already ACTUAL field without continuation through a solid. Their noncritical-boundary criteria are sufficient, not asserted as given by the original hypotheses.

A4 Section3 applies the old phase033 equal-normal and clopen statements to the NEW actual nested pair (D2,A), whose unbounded common exterior is exactly G_A. The hypotheses are present. Section5 uses an explicit exterior collar, not mere closure contact. Section6 obtains that collar from a hidden wall patch strictly inside D1 using true-wall Cauchy uniqueness and then B4 global-component status. No equality of U1 and U2 on a hidden common-fluid pocket is inserted.

The complete carrying phase033 finite-boundary-order, no-tangent and clopen proof was read and checked. Its weighted frequency sign, shifted-center estimates, divided difference and harmonic polynomial recursion support the exact imported scope. No historical verdict is used as a premise.

B2/C2/A4 supplementary code was copied into the reviewer-owned snapshot and rerun with the installed authorized interpreter. All three exited zero. Raw stdout, source snapshots and SHA256 bindings are present. These runs validate only their stated exact auxiliary algebra; they are not physical scattering calculations.

The B2 sine-cube diagnostic overlaps this reviewer's independently authored construction. This review must NOT be counted as independent acceptance of the reviewer's own diagnostic. That result still needs another reviewer.
