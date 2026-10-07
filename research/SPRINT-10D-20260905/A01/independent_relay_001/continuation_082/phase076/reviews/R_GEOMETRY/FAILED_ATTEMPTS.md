# Preserved failed or noncarrying attempts

## Attempt 1: smooth a bounded component while retaining an exact whole zero wall

Starting from an entire Helmholtz field with bounded nonzero component, fill its closure and round the boundary. Failure: rounding generally leaves the zero set. FIRST_ROUND_ARGUMENT.md proves something stronger for the explicit sine-cube field: no compact C1 whole zero hypersurface exists anywhere, so no alternative choice of smooth zero sheets repairs it. This refutes the geometry-only implication. It does not refute physical-only extraction.

## Attempt 2: derive a new transverse-angle restriction for actual same-data pairs

Independent jet reasoning: exposed equality gives equal boundary jets; the first nonzero harmonic homogeneous jet vanishes on the two tangent planes. Reflection suggests their angle is rational, and continuity along an intersection curve then makes it constant. First unsupported line before reading dependencies: finite vanishing order at an arbitrary smooth physical wall had not yet been supplied. Native theorem search returned arXiv:1902.05798 Theorem8.3, but its planar/two-incidence/corner setting does not apply directly.

After root assigned the phase033 contact dependency, the exact phase_033/P.md proof was read, including its weighted-frequency finite-order argument, tangent-sheet lemma, clopen propagation, and transverse-circle conclusion. The entire angle route is already present there. Therefore it is retained as a checked historical dependency, not presented as a new result and not offered as progress on the original target.

## Attempt 3: infer connected common exterior from individually connected exteriors

Failure is exact even for two smooth connected solid tori with connected boundaries. HIDDEN_FLUID_TEST.md proves a trapped origin pocket for two perpendicular tori by a strict exact sphere-cover inequality. No PDE or same-data assumption is used. A same-data-specific argument might still restrict such geometry; this test does not remove the same-data requirement.

## Attempt 4: unconditional actual V-to-obstacle conversion

Taking K=closure(D) union closure(V) and its unbounded complement H supplies exact zero trace on boundary(H). The missing implication is that the filled obstacle is one-sided C-infinity and has precisely H as exterior. These conditions were retained explicitly rather than inferred from rough V. The sine-cube witness shows why a Helmholtz/phase-only repair is unavailable; no exact actual-field counterexample or general physical regularity argument was obtained.

## Subsequent repair of Attempt 4

HULL_TOPOLOGY_REPAIR.md removes the exterior-equality side condition by regular-open set identities and a connected-component argument. D_star automatically has precisely H as its connected exterior. If its boundary is smooth, one-sidedness follows as well. The unresolved geometric condition is therefore smoothness of the whole outer boundary, not exterior connectedness. The earlier failed attempt remains preserved above.
