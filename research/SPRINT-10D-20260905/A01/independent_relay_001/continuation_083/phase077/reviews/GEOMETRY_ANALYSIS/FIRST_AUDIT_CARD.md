# C083 independent geometry audit: first card

Terminal verdict: CHECKPOINT.

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE. Nonauthor first-round audit. Original c018_original/C018_NATIVE_LEAD_001 remains UNRESOLVED. No C083 author proof has been read. The current original/common/user attachment and C082_SCOPE were read completely. Subsequent historical exposure: exact C033_P carrying proof, exact A4 repaired preservation argument and repaired follow-through, plus its old nonauthor review. Their conclusions are old dependencies, not new C083 results. This card contains elementary hostile tests and audit requirements, not a verifier-service verdict.

## Exact object and hypotheses

Assume only the original hypothetical distinct admissible same-data pair D1,D2 at the same fixed k,d and coefficient-one incident plane. Let E be the unbounded component of G1 intersect G2, and H a bounded connected component. U1=U2 is available on E. No equality on H is available without additional proof. A proposed A must be a bounded open obstacle with complete embedded C-infinity one-sided boundary, connected G_A, and an actual field satisfying all new/old Dirichlet conditions, every fluid-seam Cauchy condition, and the original incidence.

## Audit decisions and first unsupported implications

| Proposed inference | Audit finding | Exact repair required |
| --- | --- | --- |
| H minus the added material is disconnected, so G_A is disconnected | False as a topology-only inference | Analyze paths in the entire G_A, including paths outside H |
| Every retained piece of H reaches a local mouth, so G_A is connected | Unsupported | Prove those mouth paths reach one common unbounded fluid component and treat all other fluid components |
| A separating sheet supplies an admissible material obstacle | False without additional geometry | Supply a bounded open body, its entire boundary, attachment charts, and connected exterior; a screen is not enough |
| Positive volume plus connected exterior implies smooth admissibility | False | Exclude touching, transverse corners, and self-contact of the whole boundary |
| Critical zeros permit a smooth detour from an old zero wall | Not supplied by criticality | C033 Lemma A already excludes smooth tangent departure in its exact same-field, accumulating-open-set setting, including critical points |
| A rounded material separator inherits the previous zero trace | False in general | Recheck the complete changed boundary against the actual field, or solve the changed physical problem and prove the data unchanged |
| A candidate retains one exposed open old-wall patch but replaces another portion of that component | Excluded in the exact C033 same-data contact scope | Supply a different complete component or justify why the exposed-contact antecedent does not hold; do not silently narrow it |
| Failure of all attempted separators contradicts the original pair | Unsupported reduction | Prove that every original pair necessarily admits a member of the excluded construction class |

These findings distinguish an invalid implication from missing evidence. None supplies a counterexample to original uniqueness.

## Exact auxiliary hostile tests

### 1. Local separation with globally connected exterior

Let H be the unit ball and D={x^2+y^2+16z^2<4}. D is a bounded smooth ellipsoid with positive volume. Its exterior is connected: radial enlargement of any exterior point remains exterior, reaches a large sphere, and that sphere is connected. Inside H, the plane z=0 is entirely in D, whereas (0,0,3/4) and (0,0,-3/4) lie in H outside closure(D). Thus H minus closure(D) is disconnected. In fact it has exactly two components: in spherical coordinates the allowed directions satisfy |cos(theta)|>1/sqrt(5), and on each of the two connected spherical caps the radial interval is (2/sqrt(1+15cos(theta)^2),1). This parameterization gives two connected pieces. Global exterior paths pass around the ellipsoid outside H.

This is an auxiliary geometry test. H is not asserted to be an actual hidden component of a same-data pair. It refutes only the unconditional local-to-global topology inference.

### 2. Smooth material with a trapped fluid component

The shell D={1<|x|<2} is a bounded open positive-volume material set with smooth one-sided boundary, but its exterior is B1 union {|x|>2}, which is disconnected. Any local fluid ball in {|x|>2} is connected and says nothing about the trapped B1. Thus checking a chosen local region cannot replace a global exterior proof. The shell is deliberately nonadmissible and is not presented as an original obstacle.

### 3. Positive volume and exterior connectivity without a smooth wall

The union of the two open unit balls centered at (-1,0,0) and (1,0,0) has positive volume and connected exterior, but the boundary has tangent self-contact at the origin and is not an embedded smooth two-manifold there. Two intersecting balls instead produce a transverse circular crease in their union boundary. Neither set becomes an admissible smooth obstacle merely because each original sphere was smooth. This test concerns proposed Boolean material unions only.

### 4. Rounding a zero-wall corner loses the zero trace

For the given k>0 let u(x,y,z)=sin(kx/sqrt(2))sin(ky/sqrt(2)). Direct differentiation gives (Delta+k^2)u=0. In a sufficiently small neighborhood of the origin its zero set is exactly the union of x=0 and y=0, with critical line x=y=0. Any rounding through x>0,y>0 in that neighborhood has nonzero u. Consequently the two planar zero patches cannot simply be rounded into a different zero patch of this same field. Criticality at their common line does not supply a zero-preserving smoothing.

This is a local real Helmholtz auxiliary model, not an actual coefficient-one plane total field. It tests the proposed smoothing inference only. It is not a replacement of the original problem and cannot exclude other actual separator geometries.

## Whole attachments and exact old dependencies

C033_P supplies finite boundary order, no tangent secondary sheet on an arbitrary accumulating open set, exposed common-patch propagation to a complete component, and the geometry of exposed transverse contacts. In the no-tangent proof, the divided normal difference is smooth; its vanishing on an accumulating open set forces all jets at the contact to vanish, contrary to the first nonzero harmonic boundary jet. This argument does not divide by a nonzero normal derivative and therefore does not disappear at a critical contact.

The theorem concerns a true same-field zero sheet on the correct side of a true old wall. It does not assert equality of hidden U1 and U2, does not exclude transverse critical sheets, and does not grant a globally closed separator. Exposed component propagation requires contact with the appropriate unbounded common exterior of the pair being compared. A hidden attachment must not be relabeled exposed.

A4_PROOF_REPAIRED Sections 3-5 supply a more specific old consequence: a same-data smooth enlargement A containing D2 and preserving E in G_A preserves every entire exposed boundary component of D2; an enlargement swallowing an exterior collar of such a component is impossible. Both inclusion and E-preservation are hypotheses. A nonnested spatial replacement need not satisfy them.

Material thickness must mean an actual open solid with one-sided boundary charts; it cannot be represented solely by a zero surface. A proposed uniform thickness bound across a family of candidates would be an additional hypothesis. No such bound follows from the original full-class problem.

## First open arrow and next review action

The first open arrow is: from the original hypothetical pair and its actual fields, produce a specified complete positive-volume material separator with all zero faces, smooth attachments, and connected global exterior, or derive a necessary intrinsic incompatibility that rules out the pair without presupposing such a separator.

The next executable review is to bind and read the authors' exact proposed material set and field proof, then test each whole boundary component and each global fluid route against the above requirements. No author-side proposal has yet been reviewed in this card.

## Reproducibility and evidence limits

The four tests are exact elementary calculations written in full; no floating-point PDE data are used. Native search_arxiv_theorems and web fallback were executed. Their results had different PDE/geometry hypotheses or unexamined uniqueness claims, so no external theorem was imported. The event and source summaries are in native append-only memory. Historical proof bytes are hash-bound separately. Any new mathematical generalization of these tests would require another independent reviewer.
