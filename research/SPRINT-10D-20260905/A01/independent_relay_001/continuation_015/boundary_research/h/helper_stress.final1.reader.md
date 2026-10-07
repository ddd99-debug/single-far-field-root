CHECKPOINT

The complete calculation is in [PROOF.md](results/relay001/continuation_015_boundary/helper_stress/PROOF.md).

For outward obstacle normal ν and \(u^s=e^{ikr}F(\theta)/r+O(r^{-2})\),
\[
\int_{\partial D}\nu|\partial_\nu U|^2
=2k^2\int_{S^2}(\theta-d)|F(\theta)|^2.
\]
Its incident-direction projection is strictly negative for every nonempty obstacle. Equal far fields therefore give equal stress vectors, without a coercive mismatch integral.

The exponential repair yields
\[
\int_{\partial\Omega}e^{\tau\omega\cdot x}(\omega\cdot\nu)|\partial_\nu v|^2
=2\tau\int_\Omega|\partial_\omega(e^{\tau\omega\cdot x/2}v)|^2>0.
\]
For the exact nonzero ball eigenfunction \(v=\sin(kr)/(kr)\), \(a=\pi/k\), its boundary value is
\[
4\pi\frac{s\cosh s-\sinh s}{s^2},\qquad s=\tau a.
\]
Thus arbitrarily large exponential weighting remains consistent with a nonzero Dirichlet field.

For hypothetical equal-data physical obstacles, subtraction leaves a signed difference of bulk energies. This was derived using their original smooth boundaries, without assuming mismatch regularity or nesting.

**First open arrow:** equal full physical far fields plus both sound-soft boundary conditions ⇒ no nonempty mismatch.

Sources, exact arithmetic checks, provenance, state delta and checksums are saved. No verifier was invoked; neither original alternative was established.