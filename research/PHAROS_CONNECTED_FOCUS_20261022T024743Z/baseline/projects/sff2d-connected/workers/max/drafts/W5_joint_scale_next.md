# Possible next W5 step — not proved, not submitted

The compact-band theorem is now accepted as fact 0535d8ff0f63926f, with
predecessor f6548348a72fbee7. The proposals below go beyond its statement and
remain unproved. The earlier negative-pressure example is fact
20f9e688b3a33c06.

The compact-band proof picks the asymmetric inner perturbation delta depending
on S. Therefore it supplies no single family for all S. A possible improvement
is to replace the trigonometric perturbation by a support perturbation w that
is odd near theta=0, pi-periodic, and supported away from both shadow points
theta=+/-pi/2. Impose

int_I (w+w'') sin(theta)cos(theta)^2 dtheta=0,
(w+w'')'(0)!=0.

Oddness makes the drag change and W change zero and gives front radius change
zero. Integration by parts turns the remaining force condition into
int_I 2w sin(theta)(1-4cos(theta)^2)dtheta=0. One odd bump sets the desired
front jet; a disjoint odd bump can correct this one integral. Because w and
its derivatives vanish near the shadow points, their positions, curvature and
jets remain those of the inner circle. The front perturbation is strictly
inside the convex hull of the outer illuminated arc when its amplitude is
small. This may permit an all-sigma geometric-model stability proof by
combining compactness with exponential separation of that compact perturbation
from the outer illuminated convex hull. It has not been written or verified.

Even that improvement would not itself give all-weight actual positivity.
For the physical source, the forward-direction geometric contribution is of
order sigma^(-4). A boundary-layer estimate near a shadow point has
illuminated normal projection of order 1/sigma, whereas the absolute current
error supplied by the global leading expansion is of order K^(-1/3), where
K=kL. Relative errors therefore cease to be small around sigma=K^(1/3).
At the same scale a parameter correction of order K^(-1/3) can shift a
shadow point by an order-one amount in the exponential argument. These
estimates are heuristic scale bookkeeping, not a certified error bound.

The original model result cannot decide the glancing interval. One would need
the full Fock/Airy current there, both actual source updates, and a bound for
the smallest eigenvalue of the two-phase pressure. Farther into shadow,
creeping attenuation and the positive exponential weight compete at the same
scale; a merely superalgebraic upper estimate gives no useful lower source
bound. The fixed-pair eventual support argument gives no threshold uniform
in L, so it does not pay this gap.

Do not spend the next round proving the compact-band theorem repeatedly for
larger fixed S. Either develop a genuine joint-scale estimate, or change to
another source-specific mechanism for the universal separator. No physical
equal-data pair, far-field optimization, or all-weight counterexample was
constructed here.
