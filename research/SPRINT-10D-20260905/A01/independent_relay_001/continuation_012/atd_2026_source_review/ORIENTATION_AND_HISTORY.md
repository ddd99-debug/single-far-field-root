# Orientation convention and authoring history

The cone and all localized identities in PROOF.md Sections 1--3 use outward cone normals, with nu1=-e3 on the anchored plane.

The graph-normal expansion at the end of Section 5 uses the upward graph normal

    n_up=(-grad h,1)/sqrt(1+|grad h|^2).

Thus its tangential variation at y=z/tau is -B*z/tau+O(tau^-2). If the outward normal of an ATD above that graph is used instead, it is n_down=-n_up and both the base normal and this variation change sign. Equations (9), (H) and (M) are coordinate identities and do not depend on choosing one of those orientations.

This companion makes the graph convention explicit without changing the main mathematical manuscript. The root independently read the complete manuscript and requested preserving its current bytes for a possible fresh check.

The main proof was authored incrementally before freeze. The root's suggested trace-based Dirichlet rearrangement was independently derived and included as Section 3.1 before the root's complete read and the freeze. No failed native verification or native repair is claimed. The source review also corrected its own preliminary reading of the prime in Appendix B (B.2) after examining page 58; the final statement and proof use the actual printed partial_nu(u').

No earlier source or frozen record was modified.
