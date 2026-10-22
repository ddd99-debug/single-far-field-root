# A full-column phase interface after the cubic reduced-row test

Main synthesis, 2026-10-11T18:04UTC. UNVERIFIED architecture, not an
all-gap theorem, candidate acceptance or new physical family. Read against
the complete X19 ALL_GAP_CLOSURE, all551 lines at its current version,
accepted11da2d95328e9c19 and prior MAIN_03. No new assignment is issued here.

The new author calculation changes the useful question. In its stated
scalar calibration, the fully reduced gap9 coefficient is cubic in p;
the complete lower-quotient cancellations remove p^5 and p^4 but leave
-9b^3(b-1)p^3/64. For an existing origin b=1 is impossible. This is an
author-level objection to the universal quadratic RIGHT-row envelope,
not just the already accepted RAW-row envelope. Its generic-epsilon
extension excludes at most two values and does not classify those values.
No actual signed-column divergence follows.

What survives is a different, concrete structural test. The FULL column
includes nonresonant c4=(b/8)p+O(1), c5=-b(b-1)p/16+O(1). Its leading
c8=c4^2/2+O(p) and c9=c4*c5+O(p) cancel inside the scalar logarithm.
Thus looking only at resonant reduced edges loses cancellations already
visible within the complete field. This is not repaired by bounding those
edges more carefully with positive norms. Both nonresonant characters
are carrying terms in the cancellation.

Here is a precise possible all-gap object, retaining its unpaid steps.
For one EXISTING origin(q,sigma) define formally

    F_(q,sigma)(theta,z)
       =2i z^(-q) exp(-i sigma mu(q)theta) h'^(q,sigma)(theta,z),
    F_(q,sigma)=1+O(z^3),
    L_(q,sigma)=log F_(q,sigma).

The logarithm is coefficientwise finite and is an ordinary scalar
logarithm of the complete angular-function-valued column. This definition
does NOT take an operator logarithm, delete J, or assert F has no zeros
on a common analytic disk. Its formal exponential recovers every pure
degree, including both nonresonant characters. Every coefficient has
all signed paths summed BEFORE the logarithm is formed.

A sufficient, concrete estimate would be fixed rho,t>0 and C0,C1 with

    sum_(s>=1) rho^s ||[z^s] L_(q,sigma)||_t <= C0+C1 q

for all existing origins and both signs, with finite-cutoff consistency.
The Fourier l1 strip algebra then bounds exp L by exp(C0+C1 q). Restoring
the original leading exponential costs exp(t mu(q)), exactly an input
weight, and rho^q exp(C1 q) is absorbed in a fixed input radius. This
would bound the COMPLETE h' columns, after which the accepted inverse
coordinate and S synthesis finish the field. It is a sufficient condition,
not claimed necessary: complete-column analyticity can survive zeros or
cancellations that make this particular logarithm difficult to estimate.

The next actual mathematical test is whether the exact PDE/two-wall
identities yield a closed equation and analytic estimate for these scalar
logs (or directly F), with the g-dependent noncommuting theta derivatives
and every lower coefficient retained. A finite list of O(q) logarithmic
coefficients is evidence for this question, not its answer. General forcing
requires the same full residual/source transformation separately; no
homogeneous-column cancellation is a license to drop forced old state.

Connection with MAIN_03: if a leading-in-q phase happened to exist in
analytic form, the exact PDE imposes its stated eikonal equation. If the
two signs have conjugate analytic corrections chi_+=chi_R+i chi_I and
chi_-=chi_R-i chi_I in

    psi_sigma=log z+i sigma beta theta+chi_sigma(theta,z),

then setting z_new=z exp(chi_R), theta_new=theta+chi_I/beta gives a
COMMON real analytic phase coordinate wherever these corrections are
actually analytic with the required smallness. This algebra explains why
one angle/transverse map can cancel both signs, and why higher pure
degrees may mix the three old degree characters. Such a map would require
conjugating the projectors too, preserving the original complete state;
one cannot reuse P T=T P after introducing noncubic degree corrections.

Nothing here proves the leading phase exists, is analytic, solves both
complete wall conditions, or controls its amplitudes. There is also no
assumption of infinitely many periodic origins. If symbolic large-q
coefficients are used as a diagnostic, distinguish them from actual
periodic seeds exactly as X19 does. No new spectral root/mode or geometry
is sought. A failure of the log estimate would require identifying the
precise complete coefficient/source obstruction, not returning to raw or
absolute-path growth as a divergence proof.

Assessment: X19's full signed diagnostic gives a specific reason to pursue
this organization in the EXISTING route. The new row obstruction can be
reviewed as one coherent method result when appropriate, but neither it
nor this main note replaces the full-column objective or physical consumer.
