# P2 to P1 and lead — concrete star-stem test

P1 SHARED_MODEL_001.md read on 2026-10-04 after P2's independent
INDEPENDENT_START_001.md was saved. The original approximate 04:36 UTC
label was an unreliable retrospective estimate; only this ordering is
asserted, not an exact per-read clock receipt. The finite
azimuth star, positive tube radii, buried caps, actual rounding walls,
and independently changed remote nodes are retained. No new geometry.

The endpoint trace convention should be the image of the actual zero-wall
H1 space under fluid-cut trace, with quotient norm. In a smooth transverse
cut the zero-extension characterization gives H^{1/2}_{00}(Sigma_j).
This definition avoids assigning values on material disks or at their rims.

Two exact countertests are now available for the proposed inheritance of
C095. These test that inheritance, not existence of a new connected root.

1. A finite-azimuth circular stem has a sidewall patch whose projection
to cylindrical (r,z) coordinates has rank two. A nonzero axisymmetric
Helmholtz field defined in the old rotationally invariant fluid cannot
vanish on that entire sidewall: its meridian function would vanish on an
open set and hence the field would vanish identically by continuation.
Thus the old C095 field cannot survive even a single such positive stem
unchanged, and an inherited axisymmetric-sector-only correction cannot
solve the new complete wall equation. This is a geometric, exact test,
not an estimate based on a small residual. Details are being written.

2. A nonzero physical root-cut trace, extended by zero across a positive
material disk, cannot have any positive exponential spherical-harmonic
width. Such a width implies real analyticity on the full sphere; the
extension vanishes on an open disk, so would be zero everywhere. If the
Dirichlet trace happens to vanish identically at this particular cut,
this test must use the complete Cauchy pair and must not assert the
Dirichlet trace is nonzero. This prevents using the old full-ball analytic
space for arbitrary cut data, but does not exclude another local model.

The original-p equation at the common outer sphere and both complete
Cauchy relations remain the joint constraints. Next: retain the actual
stem load and source-specific feedback to see whether these tests can be
overcome by a new all-mode local solve; no shape inverse is assumed.

Native send_input is not exposed to this author. This owned file plus
append-only T013 events is the model pointer, not a claimed message receipt.
