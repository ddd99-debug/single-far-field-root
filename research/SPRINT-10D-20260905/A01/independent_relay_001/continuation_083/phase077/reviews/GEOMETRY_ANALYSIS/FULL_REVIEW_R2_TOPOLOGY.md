# Independent review of R2 Sections 1–2 only

Terminal verdict: CHECKPOINT.

No unsupported implication was found in the floating-complete-boundary connectivity lemma and its attachment corollary. This is a nonauthor audit finding only, outside any service acceptance and outside the later R2 applications.

Reviewed source: results/c018_original/C018_NATIVE_LEAD_001/phase_077/tasks/R2/PROOF.md.

SHA256: 5ae8ef0f4b677cca152fa3417b8d38e0c0a06936368f991d04cdd53d2a5d2a42.

Exact reviewed scope: Section 1's admissible-candidate geometry and C033 separation dependencies, and all of Section 2. Later sections were displayed during the initial file read but are **not audited or accepted by this review**. In particular the phase045 analytic-root claim, zero-face purity, ellipsoid applications, boundary response, and higher-order contact fixture have no review endorsement here.

## Statement and hypotheses

H is any connected open subset of R3. A is a bounded open one-sided smooth obstacle with connected full exterior G_A. Every complete connected boundary component of A that meets H is assumed contained in H. If H intersect G_A is nonempty, the assertion is that it is path connected.

The global connected-exterior condition is essential through the carrying separation fact: each connected material component of A has one connected complete boundary, and the finitely many component closures are separated. No ball topology, simple connectivity of H, PDE ansatz, or data equality is assumed.

## Proof reconstruction

Join two points of H intersect G_A by a polygonal path in connected open H. The path image is compactly contained in H, allowing a small endpoint-fixed transverse perturbation without leaving H. There are finitely many complete smooth wall components. After arranging transverse intersections and choosing finitely many path corners away from the walls, their inverse images are compact discrete subsets of the parameter interval, hence finite.

Every wall crossed by the path meets H and is therefore a compact subset of H. Its full exterior collar can be chosen inside H, with positive distance to every other material component. These collars are connected because their complete boundary components are connected, and lie in G_A by the one-sided geometry and separation of material components.

Each material excursion of the path stays in one material component and exits through the same complete connected boundary through which it entered. Replace the excursion, including small exterior endpoint portions, by a path in that component's connected exterior collar. The replacement stays in H intersect G_A and avoids every other material component. There are finitely many crossing intervals, so finitely many replacements yield the required path.

The bounded solid enclosed by a crossed wall need not be contained in H. Only its complete exterior collar is used. This correctly handles holes of H and prevents an unjustified assumption that the component is a ball or is wholly contained in H.

## Corollary and limits

Contraposition gives: if H intersect G_A has at least two components, at least one complete connected boundary component Sigma meets H without being contained in H. Since Sigma is connected, it reaches boundary(H). For an actual hidden common-fluid component, boundary(H) lies on the original walls. Thus a candidate that actually separates retained H-fluid must have at least one complete boundary component that reaches the original-wall boundary or closes outside H.

This is an intrinsic requirement for such a candidate, not a proof that a candidate exists, not a requirement that every individual labeled face exits H, and not a contradiction to an arbitrary original same-data pair. It cannot be combined with R4 to manufacture an exit for an arbitrary small face subpatch without a separate incidence/maximality argument.

The exact old C033 Section 2 smooth-separation proof supplies the one-boundary-per-component and separated-collar facts. That proof was read, not replaced by its historical verdict. No later analytic-boundary or spectral result is needed.

First open arrow toward the original target: construction or intrinsic exclusion of a complete actual candidate satisfying the new material wall and physical field requirements. The topology lemma supplies a necessary attachment condition only.

## Reproduction

Bind the source SHA256 above and read Sections 1–2 together with staged C033_P.md's exact Section 2 separation argument. Check each path replacement occurs in a full exterior collar contained in H. No numerical computation, external theorem search, or verifier dispatch is required for this scoped audit.
