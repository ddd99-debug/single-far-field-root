# Independent review of the lead's per-component forced attachment follow-through

Terminal verdict: CHECKPOINT.

**Finding:** the geometric lemma and forced maximal-face attachment theorem are sound under the stated actual-split and physical-candidate hypotheses. No repair to their proof is required. They may support a scoped part E with these hypotheses carried explicitly. This is a nonauthor review finding, not service acceptance or original completion.

Frozen reviewed source: phase_077/LEAD_FORCED_ATTACHMENT_FOLLOWTHROUGH.md, SHA256 **3769a219595673ed3622dc08360cde1edfa71fbc8fe09e3152f7639b1f6d5eac**. It was read completely. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE; requested gpt-6-astra/ultra, hidden backend UNVERIFIED. The theorem is lead-authored, not reviewer-authored. No verifier or helper was called.

## Exact dependent statement

Let H be connected open, let A be admissible with connected exterior G, and let K be a component of H intersect G. A complete candidate boundary component is incident to K in H if one of its points in H has the exterior half-neighborhood in K. The new geometric lemma states that if every component incident to K is contained in H, then K=H intersect G.

Under the physical static-selection setting, let H be a disagreement component and suppose H intersect G has at least two components. For each retained K, R1 gives one selected label j. The conclusion is existence of a complete boundary component Sigma not contained in H and a **maximal connected component S of Sigma intersect H** incident to K, whose closure reaches partial H. Every such exit lies on the exclusive foreign original wall Gamma_(3-j) intersect Gj.

The candidate A, actual physical selected F, true-domain cover and genuine split are assumptions. For a fresh statement, “physical static-selection hypotheses” must include actual zero-wall/physical F; MATCH alone supplies only a homogeneous field and does not allow the use of R4's sound-soft own-wall exclusion. The lead wording already specifies the physical candidate; this note makes its dependency explicit.

## Dependency reconstruction

R1's frozen classification at SHA256 04c734d72a6a55802487848562382a62de4c3107bcce483e81c879783875391d was independently reviewed previously. It supplies fixed actual labels on the retained disagreement components. R2 PROOF.md, SHA256 5ae8ef0f4b677cca152fa3417b8d38e0c0a06936368f991d04cdd53d2a5d2a42, was read in full; only its Section 2 collar/topology argument and Section 3 local incidence observation are used here. Its auxiliary ellipsoid and analytic zero-face purity are not needed for this theorem and are not promoted by this review.

The complete C033 finite-order, no-tangent and admissible-component topology dependencies were independently checked, and the full frozen R4 proof was read. R4_PHYSICS_REVIEW.md records this reconstruction, including the correct weaker-cover joint-contact argument and the conditional exit qualification. The lead theorem does not need the separate analytic-hypersurface theorem in R2.

## 1. The geometric lemma's path induction

Choose a in K and b in H intersect G. Connected open H is polygonally path connected. Because the image of a chosen path is compact in H, sufficiently small perturbations stay inside H. The finitely many smooth compact boundary components of A permit a piecewise smooth path transverse to all walls, with its vertices/endpoints off them. Transverse wall preimages are discrete and compact, hence finite. There is no assumption about finitely many components of H intersect G.

Its initial fluid interval lies in K. On entering material at x in H, a smooth exterior half-chart at x is connected and meets this initial interval, so that entire exterior half-chart lies in K. Thus the crossed complete boundary Sigma is incident in the exact sense used by the lemma. By hypothesis, Sigma is contained in H. Its compactness gives a full exterior tubular collar inside H; the positive separation of different A components allows the collar to avoid every other material component. Since Sigma is connected, this collar is connected and lies in H intersect G. It meets K and is therefore wholly in K.

The material excursion exits through the same complete Sigma. This is the essential topology input, and it holds because connected exterior plus one-sided smoothness makes every connected material component have one connected complete boundary. It does not require that component to be a ball. C033 derives it by separating each compact connected boundary surface: its bounded side has no point of G and no other obstacle boundary point, hence is exactly one whole material component. Different component closures are separated.

Consequently the path's exit fluid interval lies in the same connected collar and hence in K. Induction over the finitely many material excursions preserves membership in K and reaches b. Equivalently, one could replace each excursion by a collar path; the induction is sufficient to identify the endpoint. Paths cannot jump from one material component to another without an intervening fluid interval because the closures are separated.

This proves K=H intersect G. The argument only assumes that boundaries **incident to this K** lie inside H; it does not accidentally revert to R2's stronger assumption on all boundaries meeting H. Thus it really yields the new per-retained-component conclusion.

## 2. An actual split produces an incident boundary leaving H

If H intersect G has at least two components, the equality in the lemma is false for every K. Its contrapositive therefore gives, for each K, a complete boundary component Sigma incident to K and not contained in H. This also proves that the required incidence is nonempty; it is not assumed from a diagram. Floating boundary components may still be incident to K, but they cannot be the only incident ones.

The logical use of an actual split is indispensable. Without it, one may have K=H intersect G and no exiting wall. The proof neither excludes that case nor infers a split from the original same-data pair.

## 3. Incidence along a maximal surface component

At each point of Sigma intersect H, choose a sufficiently small exterior half-chart contained in H. Its fluid portion is connected and thus belongs to one retained component of H intersect G. Overlapping half-charts have a nonempty common exterior subchart, so they assign the same retained component. This makes incidence a locally constant map on the open surface Sigma intersect H.

Let S be the connected component through an incident point. Since an open subset of a smooth surface is locally connected, S is open in Sigma and connected. Local constancy then makes every point of S incident to the same K. The actual fixed label on K supplies F=Uj on a sufficiently small exterior half-neighborhood at every S point. Hence S is a j-face in precisely R4's sense; it is not merely a surface where Uj happens to vanish.

## 4. Maximality forces the face to reach partial H

Since S is contained in H, closure(S) is contained in closure(H). If its closure avoided partial H, it would be contained in H. Closure is taken in compact Sigma (equivalently in R3 because Sigma is closed). A connected component of Sigma intersect H is closed relative to that open subset. Thus closure(S) contained in H implies closure(S)=S, making S closed in Sigma. It is already open in Sigma and nonempty. Connectedness of the complete Sigma would force S=Sigma, contrary to Sigma not being contained in H.

Therefore closure(S) meets partial H. This is exactly where maximality is used. The argument would be false for an arbitrarily chosen small relatively open subface with compact closure inside H; the theorem expressly chooses a whole connected component of Sigma intersect H.

## 5. Every exit is an exclusive foreign attachment

R4's own-wall theorem applies to the entire relatively open j-face S, regardless of its shape or how its boundary accumulates. It gives closure(S) intersect Gamma_j empty, including joint original-wall points. The physical static-selector cover implies R4's weaker open-material hypotheses and prescribed private-material equalities, so no dependency premise is missing.

Every point of partial H lies on Gamma1 union Gamma2: a point away from both old walls has a neighborhood either in original material or in one open component of the common fluid, and hence cannot be a boundary point of H. Thus any point of closure(S) intersect partial H lies on Gamma_(3-j), not on Gamma_j. It also lies in closure(Gj) because S lies in H subset Gj, so absence from Gamma_j puts it in Gj itself. This gives the claimed **exclusive** foreign wall and a full true-domain neighborhood for Uj at the exit.

No equality or vanishing normal derivative on material has been introduced. The argument uses R4 continuation only on actual candidate fluid and preserves the selected branch's normal wall source.

## Hostile tests and scope

- A tiny subface compactly inside H defeats an unconditional exit assertion for arbitrary faces, but does not defeat the selected maximal S.
- A floating compact boundary can meet K; the lemma says that a separated K must also have an incident component leaving H. It does not forbid all floating components.
- H may have holes, and a solid bounded by Sigma may include points outside H even when Sigma lies inside H. The proof uses only the full collar, not containment of the solid in H.
- A material component with two unrelated boundary surfaces could break the same-boundary excursion argument, but connected exterior excludes exactly that case; no hidden connected-boundary hypothesis is added.
- A genuine split with equal original fields does not satisfy the disagreement premise of the label-specific foreign attachment conclusion. The geometric lemma itself still holds.
- The R1 angular model lacks complete compact global material walls and therefore cannot refute this admissible-candidate theorem.
- The original endpoints retain whole H as one component and do not produce the assumed split; they are not contradicted.

The proof establishes a genuine conditional existence arrow, not just a conditional statement about where an already exiting arbitrary patch may go. It provides no uniform attachment distance and no smooth completion outside H. It does not construct a new physical candidate, prove that every hypothetical pair has a splitting candidate, or rule out every original pair.

## First original open arrow and disposition

No gap was identified in the lead's dependent theorem. It is suitable as a precisely scoped additional part E, carrying actual physical F, admissible A, disagreement H and the real split. The old R4 ancillary exit sentence must retain the conditional qualification separately; E proves the new existence claim only with its additional split and maximal-face choice.

First original open arrow remains:

    hypothetical original same-data pair
      -> a nonendpoint admissible physical static selector with the required
         complete zero wall and splitting/attachment configuration,
         or a necessary contradiction excluding the original pair.

The new result constrains any such actual split but supplies neither terminal alternative. No verifier was called. No new reviewer-authored carrying theorem is promoted.

## Reproducibility

Verify LEAD_FOLLOWTHROUGH_INPUT_BINDING.json, read the bound lead proof and the precise R1/R2/R4/C033 dependencies indicated above, and repeat the path induction, maximality and own-wall implication in that order. There are no computational claims in this proof. LEAD_FOLLOWTHROUGH_STATUS.json and LEAD_FOLLOWTHROUGH_CHECKSUMS.sha256 bind this review packet. Original remains UNRESOLVED.
