# Concrete alternative-path failure under recentering

Lead's affine source-center addendum is correct in the following precise respects: at the endpoint every control decomposes as a centered control plus a translation, and J(translation)=0, so the two **exact ranges are equal**, with no Fredholm premise. Also `(1-t)e^{-iz}q0(x+z e3)` tends to zero uniformly in X_L for arbitrary real z(t): finite fixed regular modes are uniformly bounded on each complex ball under real translations and decay as 1/|z|. Drift alone is not an affine-input exit.

This exposes a real disadvantage of C's smoothed-plane alternative. For the all-order Poisson filter `p_tau=H[a_tau]`, `rho=e^{-tau}`, its smooth positive density is

`a_tau(mu)=(1-rho²)/(4pi(1-2rho mu+rho²)^(3/2))`.

Azimuthal averaging and one exact integration by parts in mu give

`sup_(x in fixed complex ball) |p_tau(x+z e3)| <= C/(|z|tau²)`.

The density is monotone, its endpoint value is O(tau^-2), and its total variation has the same bound; the azimuthally averaged plane factor and its mu derivative are uniformly bounded on the fixed complex ball. The C095 larger-ball coefficient argument gives the same estimate in every fixed X_L.

Choose **explicitly** `tau=epsilon t(1-t)` and `z=tau^-3`. Then `e^{-iz}p_tau(x+z e3)` tends to zero in X_L, whereas p is exactly fixed by the same recentering. Consequently the centered version of C's filtered incident `(1-t)q0+t p_tau` tends to **zero**, not p, along this drift. Its original uncentered input still tends to p.

This is an exact source/coordinate counterexample, not a realized wall-solution path. It proves bounded uncentered forcing does not give a gauge-uniform plane endpoint for the smoothing alternative. The straight affine path avoids this particular loss because it retains an exact plane component. No floating computation is involved. Full proof is being included in INCOMING_AND_ALTERNATIVE.md.

The remaining source-specific adjoint test is now explicit: for an actual incoming adjoint Green source with far field F^-, its complex pairing with the affine slope is `overline(F^-(-d))-int a0(omega)overline(F^-(-omega))domega`. Actual exactness imposes one weighted relation but does not presently eliminate all radiating adjoints. See RADIATING_ADJOINT_PAIRING.md; no complete range characterization is claimed.
