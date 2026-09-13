# Detailed pole and finite-derivative budget audit
Author reconstruction while actual req2b is running. This is not a separate submitted theorem and is not yet in a verifier request. It expands the finite-gauge estimate used in C2 section3.

A possible concern is that differentiating a divided difference in mu at mu=+/-1 appears to require twice as many derivatives of Phi. The ACTUAL positive inner angular width supplies a fixed interior Cauchy margin at these points; it is not the disappearing iteration margin.

Let h be a retained width, Q in its fixed compact interval and sigma=h-log(1/Q)>=sigma_*>0. For r in [Q,1], both +/-r lie a fixed relative distance from the annulus boundary e^-h,e^h. Choose epsilon_*>0 depending only on sigma_* and the compact Q bounds so the disks |zeta-(+/-r)|<epsilon_* r lie strictly in that annulus. If |mu-(+/-1)|<eta_* with eta_* sufficiently small, both
w_+/-=r(mu+/-sqrt(mu^2-1))
lie in the concentric disks of half that radius. Use a circle enclosing both roots, still inside the fixed interior disk.

The exact divided difference has the contour formula
M(r,mu)=(1/(2pi i)) integral Phi(zeta)/(zeta^2-2r mu zeta+r^2) dzeta.
The residues give [Phi(w+)-Phi(w-)]/(w+-w-), including the diagonal limit. Similarly
Z(r,mu)=(1/(2pi i)) integral (zeta-r mu)Phi(zeta)/(zeta^2-2r mu zeta+r^2) dzeta.
Its residues give half the sum of the two Phi values. On the chosen contour all denominators have a uniform lower bound in powers of r and epsilon_*. After writing zeta=r xi the contour can be fixed relative to r. Arbitrarily many prescribed FINITE mu derivatives are bounded by differentiating the rational denominator, or by Cauchy estimates on a slightly larger mu disk. Radial derivatives are bounded by interior Cauchy estimates for Phi(r xi). Thus the near-pole constants depend on sigma_* and the finite derivative order, rather than on a new terminal width h+epsilon or on delta_n^-1.

The product J=Phi'(w+)Phi'(w-) is symmetric in the roots and is holomorphic in mu near either pole. Interior Cauchy estimates for Phi' and then Cauchy estimates in that fixed mu disk bound its prescribed finite derivatives. The geometric inverse and square-root factors are controlled by their stated nonzero lower bounds and fixed branches. The same contour estimates hold for differences and first/second variations of Phi; ratios use their ordinary rational derivative identities.

Away from those two mu disks, sqrt(mu^2-1) has regular local branches with bounded derivatives. Derivatives of a fixed order of the actual composed coefficients then use only finitely many ordinary derivatives of Phi at the retained annulus. For the 20 coefficient derivatives and at most the finitely many radial/gauge differentiations used in C2, C32 suffices. The near-pole contour argument handles the apparent doubled derivative count. The C12 exterior-pullback estimates require still fewer of these derivatives. This provides a concrete local proof of the finite-gauge continuity statement, not an inference from an unproved extension beyond the annulus.

In the iteration, h_n and Q_n retain sigma>=sigma_*/2 after shrinking the neighborhood once. These pole constants are therefore uniform in n. The loss used to make a Laurent correction C32 on the NEXT annulus remains the explicit delta_n^-34 from its coefficient sum; no hidden twice-order pole loss accumulates.

This audit concerns actual meridian/gauge coefficients. It does not establish a global physical certificate along t->1, turn an auxiliary mismatch into incidence, or alter any submitted req2b bytes. Original Goal remains UNRESOLVED.
