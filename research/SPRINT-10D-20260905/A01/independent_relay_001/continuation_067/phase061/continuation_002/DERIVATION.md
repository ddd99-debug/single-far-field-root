# Working derivation: proportionality on a selected bounded fluid component

AUTHOR_RESEARCH, not yet submitted. Same k,d and coefficient-one fields Uj; only cj multiplying a local comparison is used. For any nonzero a, Re(a Uj) cannot vanish on an open part of connected Gj: unique continuation would make it zero everywhere, contradicted by choosing large x=td with Re(a exp(ikt))=|a| while the outgoing part is O(1/t).

Set V1=U1, V2=c U2. They agree on the expressly given component O. The full finite-boundary-order lemma and no-tangent-secondary-sheet proof carried in phase033/P use only a nonzero real component on its own connected exterior, true-side smoothness and zero whole trace. They therefore apply to Re V1, Re V2 with no incidence replacement.

At same-normal contact q in ∂O, the common local epigraph z>max(f1,f2) is connected and meets O, hence belongs to O. Each positive graph difference supplies an actual secondary zero sheet for the lower field on an accumulating open set. The old finite-order argument excludes both signs unless the graphs agree locally. At opposite-normal contact, project only O's local strips f<z<g; their open projection accumulates at q and each full vertical fiber belongs to O. The same argument excludes this case. This step does not assume all strip components belong to O.

At a transverse contact, defining-function coordinates identify the selected local common fluid with a positive quadrant. Both boundary faces are in ∂O. Their distinct tangent planes contradict C1 regularity of ∂O. Thus all contacts visible from O are same-side local coincidences under the C1 hypothesis.

For each connected original boundary component Sigma, Sigma intersect ∂O is closed, and is relatively open: away from the other boundary the local common exterior half-chart is connected and meets O; at contact use the just-proved local coincidence. It is therefore empty or all Sigma. Coincident selected surfaces propagate by the same clopen argument and are counted once. Distinct selected surfaces cannot intersect, since any intersection lies in ∂O and would force coincidence. Hence ∂O is a finite disjoint union of complete smooth original surfaces.

New simplification of the proposed topological closure: use the signed volume flux rather than assume an exterior connection through maximal nested solids. Connected original exterior implies that each original connected boundary component Sigma bounds a full component I_Sigma of its obstacle, with outward normal nu_Sigma pointing toward the unbounded side; the complete separation argument is in phase033/P section2. O lies on that exterior side, so its boundary normal is -nu_Sigma. The divergence theorem would give

3 |O| = integral_(∂O) x·nu_O dS = -sum_Sigma integral_Sigma x·nu_Sigma dS = -3 sum_Sigma |I_Sigma| < 0,

contradicting |O|>0. This also exposes exactly why a bounded cavity boundary assembled from merely partial faces is different: the complete-surface flux identity is then unavailable. All normals refer to actual domains; no source layer is deleted and no field is extended through a solid.

Hostile checks underway: nested selected solids cannot both be incident to O (inner surface would be inside an obstacle); a local wedge Helmholtz field can satisfy proportionality at transverse contact, so the smooth-boundary step cannot be omitted by local PDE reasoning alone. Actual corner-pocket transplantation will be tested separately.
