# R014 — scope clarification for coordinator012

2026-10-20 UTC. Original author clarification after full reading of R004.
The original file is preserved at SHA256
`308ddd1f1e1fcdad616cd0b22f71f4b0dafa4251ae8d66f72e2e099422da06bd`.

In the paragraph beginning “For n>=41, r<=6,” the displayed simple
logarithmic estimate is used only at **r=2 and r=6**, which are the two
radii of the actual certificate. Its stated justification does not prove
a uniform assertion for every arbitrarily small positive r. In particular
`|log(r/2)+gamma|<3` is false near zero. No all-small-radius extension is
claimed in R014's accepted scope.

The actual q2/q6 coefficient intervals, all source tails used in the
certificate, and the specific symbol/winding/index claim are unchanged.
R004 reconstructed these at the two stated radii without a repair of the
carrying formulas. Its additional exact endpoint audit is separate R
author evidence, not a newly independently accepted contribution.

R004's exact first report and complete challenge are frozen under
`results/frozen/R_004/`. This clarification does not assert anything about
the particular right side's range membership or the nonlinear original
problem.
