# Same-author final audit

This is a scope and algebra read-through, not an independent/native verification.

- Rechecked H'= -2 integral J dot v and H''=4||partial_v W_t||^2 minus twice the real boundary term. Full zero trace is used only at t=0, and no boundary term at later time was dropped.
- The distribution estimate uses a cutoff which equals one on an open neighborhood of the support and whose shrinking transition has polynomial derivative cost. It retains exp(-ka t) rather than silently weakening a or assuming order zero.
- The three-wave field is complex-valued. The packet calls it an actual spherical-spectrum Helmholtz field, not a real-valued field.
- The exact Gram radius z_0 is uniquely defined and has rational brackets. No numerical root is used as proof.
- The moment equations and all H coefficients were recomputed by the script. It also verifies the full identity H''(0)=4 derivative energy, the derivative factorization, and the all-t boundary discrepancy, not merely a qualitative hump.
- The cubic derivative discriminant is negative and the root brackets have opposite signs. The maximum is unique and its curvature is strictly negative, proving failure of log-convexity at that point.
- The initial simple example has an explicit nonzero boundary value and cannot have a complete bounded zero boundary. Its purpose is an intermediate-implication countertest.
- For the resonant strengthening, r_1 is the unique zero of sin r-r cos r on (pi,3pi/2). Three independent derivatives of the entire radial field vanish on that sphere, proving multiplicity at least three without relying on a tabulated Bessel spectrum.
- The strengthening has 0<delta=z_0/r_1<1/12, b>0 and h>0. The three displayed omega_j are unit with pairwise distance delta. The displayed v has norm exactly one and projections jh. Equations (17)-(19) explicitly verify these facts.
- Its beta is k h, not k/sqrt(14). Its Gram phase is kRdelta=z_0, so all earlier H formulas really do apply. At R e_3, W is exp(i k b R), explicitly nonzero. Eigenspace multiplicity is a property of the ball; membership of this test field in that eigenspace is not claimed.
- All new files are in the two authorized follow-up directories. The older M74 packet is unmodified. No third-party PDF, HTML, extracted full text, native verification, or unrelated project material is included in the finalized public-directory payload.
- The final 23-check log is copied byte-for-byte into the mirror with a .log.txt extension. The earlier 19-check development log is retained only in the private working directory and excluded from the finalized payload.

The strict-hemisphere whole-boundary theorem remains unresolved. The bounded follow-up ends with the exact countertest and the all-t identities recorded here.
