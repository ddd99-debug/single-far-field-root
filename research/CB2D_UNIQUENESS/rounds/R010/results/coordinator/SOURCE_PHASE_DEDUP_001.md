# R010 source-phase deduplication

2026-10-19, outer coordinator. This is a provenance/route diagnostic, not a new independent mathematical review.

The R010 first-stage source-phase flux formula is already a direct combination of two fixed results:

1. R009 `results/frozen/B_001/PERSONAL_DERIVATION_001.md`, section 3, (3.1)-(3.5), at baseline `921098754f8c262631d4b9f9b69273fa2c3ca8cd`: for the original outgoing derivative V=(d.grad-ik)U,
   integral [(d.nu)(d.tau) Im(bar q q')-k(d.nu)|q|^2]
   = k^2/(8pi) integral (1-d.theta)^2 |F|^2.
2. R001 `results/math/ROOT_FULL_SOURCE_RADIATION_001.md`, full-source normalization and forward-force section, at `ce7d35d53c1c7ead4963a728ad03423a3107dbb8`:
   integral (d.nu)|q|^2 = -k/(4pi) integral (1-d.theta)|F|^2.

Adding k times the second identity to the first gives

    integral (d.nu)(d.tau) Im(bar q q')
      = -k^2/(8pi) integral [1-(d.theta)^2]|F|^2 < 0.

The strict inequality uses the old nonzero continuous far field. No new source estimate is proved by this algebra. In particular the R010 first-stage local graph use must not be promoted to I merely because it displays the strict sign in a different form. Any genuine increment must be stated separately and demonstrated on the complete actual comparison graph.

The coordinator personally read R009 section 3 through (3.9), including the full first-order proof and start of the second-order extension, and its `WORKING_CALCULATIONS_001.md` opening. The whole R001 radiation proof was read. This note does not claim fresh full reading of the rest of R009 B001 here, nor does it extend any old review scope. The fixed full B001 source will be provided in the next focused packet so authors can check the carrying section themselves without reading nine rounds.

The initial search also attempted the nonexistent directory R006/results/frozen and returned an error. No no-hit conclusion is drawn from that path. R006 uses results/lanes; the search limitation is retained. None of these searches replayed the denied native theorem-search or memory operations.
