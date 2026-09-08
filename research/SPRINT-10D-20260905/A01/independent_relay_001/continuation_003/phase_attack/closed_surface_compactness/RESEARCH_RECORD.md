# Compactness strengthening: derivation and hostile checks

The root controller proposed the specific fixed-frequency volume / zero-extension / compactness architecture, including the risk that an analytic common zero set might separate the ball. This helper completed the standalone proof. Its new explicit analytic step is a derivative-hypersurface cover proving H^2-nullness without invoking a stratification theorem; radial projection then gives two-segment path connectivity. The arbitrary-domain H1_0 step was proved with distance cutoffs and the pointwise bound |G|<=L dist(Omega^c), avoiding rough-boundary trace assumptions.

No priority or literature-novelty claim is made. The aim is to test the actual proposed second-obstacle construction and preserve the exact proof boundary.

The following checks were made before freeze:

- A domain need not be a connected component of {G!=0}, need not be connected, and may have an irregular positive-measure boundary. Only openness, nonemptiness, compact containment, and pointwise zero values on its whole topological boundary are used. Inner distance strips tend to empty inside any open set, which is the density argument's relevant measure fact.
- The zero extensions need no extension theorem for Omega. For points on opposite sides of its boundary, the first exit along a segment controls the Lipschitz difference. Their H1 gradients are justified separately using H1_0 approximation.
- The Sobolev volume lower bound is obtained from a nonzero exact Dirichlet eigenfunction. Nonzero total-field norm on every nonempty open Omega follows from analytic continuation, so division by that norm is legitimate.
- Positive volume alone does not prove a nonzero limiting zero extension. The additional sublevel-set estimate for the analytic limit supplies a uniform L2 lower bound; this step is stated explicitly.
- No claim that the common zero set has a complete countable smooth stratification is needed. The countable cover by regular zero surfaces of derivatives is sufficient for H^2-nullness. On each chart at least one original real component is a nontrivial analytic function. A chart on which both vanished would violate the precise no-surface hypothesis.
- H^2-nullness, not a stronger unproved Hausdorff-dimension bound, drives path avoidance. Radial projections preserve H^2-null sets away from the projection center; their finite-radius cones are volume-null.
- The stability theorem is not true without some exclusion of hypersurface zeros in the limit: the real radial solution j_0(k|x|) already vanishes on the whole sphere |x|=pi/k and has that bounded zero-boundary domain when the ambient ball and K contain it. This exact model checks that the theorem has not discarded its central hypothesis.
- Fixed nonresonant R and fixed compact K remain explicit in the physical application. No uniformity as the resonance is approached or as K meets the shell/windows is claimed. The physical thickening parameter is chosen after epsilon, with a threshold allowed to depend on epsilon.

Sections 1--7 of STATEMENT_PROOF.md are standalone. Section 8 depends on the separate frozen physical-vortex proof's exact small-window and thickening limits; its native status must be inherited honestly. This helper has not submitted a native verification request, formalized the theorem in Lean, published, or changed earlier frozen bytes.

Meaningful next issue after this exclusion: any attempted added-obstacle domain for the two-window family must escape every fixed compact interior set along small-window limits, or exploit simultaneous detuning/aperture effects beyond the fixed-R limit. That is a mathematically explicit change of regime, not a completed original uniqueness proof.
