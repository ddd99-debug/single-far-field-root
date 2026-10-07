# Same-author final audit

This is the v2 same-author repair audit, not an independent/native verification. The v1 native report returned wrong for two normalization errors; this v2 proof corrects them without restricting v. Every occurrence of a support threshold, directional derivative, cutoff constant, boundary normal, normalized example and rotation was checked. The exact-v scaling audit and actual report hashes are in REPAIR_RECORD.md. The prior report is not represented as approval of v2.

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
- All v2 writes are in the two newly authorized followup_v2 directories. M74 and all v1 files are unmodified. The four requested actual v1 native-report files are preserved with their wrong verdict. No third-party PDF, HTML or extracted literature full text is included.
- The unchanged 23-check source and original final v1 log are preserved byte-for-byte. A v2 rerun captures raw stdout and stderr directly and records exact equality with the earlier log without discarding any difference. All public computation logs use .log.txt.

The strict-hemisphere whole-boundary theorem remains unresolved. The bounded follow-up ends with the exact countertest and the all-t identities recorded here.
