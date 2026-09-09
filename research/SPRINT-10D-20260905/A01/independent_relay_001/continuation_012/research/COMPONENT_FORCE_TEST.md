# C012 ongoing physical force test

Author-side exploratory calculation, after the three completed scoped fresh
checks. Not a theorem acceptance or original same-data counterpair.

The same native lead has independently chosen to test a proposed force
obstruction. Whole-obstacle forward force under a unit plane wave does not
give the same sign for the force on each component in a scattered background.
The possible new opposing object is an exact two-sphere physical solution
in which one component has zero total force, while adding it changes the
full far field.

I independently checked the prospective small-sphere coefficient. Use

    T=Re(grad U tensor grad conjugate(U))
      -( |grad U|^2-k^2|U|^2 )I/2,
    F=-integral_(sphere) T nu.

Write x=c+epsilon r omega, U0=U_D(c), g=grad U_D(c), and

    U=U0(1-1/r)+epsilon h(r)(g dot omega)
      +epsilon C U0(1-1/r)+O_(C^1_scaled)(epsilon^2),
    h(r)=r-r^-2,

on a fixed scaled sphere r=2. This uses the full physical expansion, not
only the field at its actual small boundary. Conservation of T transfers
the force to that fixed scaled enclosing sphere as long as the intervening
annulus contains no other source or obstacle.

The leading physical gradient is A omega, A=U0/(epsilon r^2). The
nonradial next gradient is

    b=h'(r)(g dot omega)omega+(h(r)/r)(I-omega omega^T)g.

The cross part of T nu is Re(conjugate(A)b): the two radial scalar
terms cancel. Spherical integration therefore gives

    integral T_cross nu
      =(4pi/3)epsilon [h'(r)+2h(r)/r] Re(conjugate(U0)g)
      =4pi epsilon Re(conjugate(U0)g).

The purely radial terms integrate to zero. The C^1_scaled remainder has
physical gradient O(epsilon), whose cross term with the O(1/epsilon)
gradient contributes O(epsilon^2) after integration. Thus the proposed
force expansion is

    F_epsilon=-4pi epsilon Re(conjugate(U_D(c))grad U_D(c))
                 +O(epsilon^2).

Uniformity on a fixed compact set of separated centers must follow from
the complete background layer construction; it cannot be assumed from a
pointwise asymptotic alone. An independent bounded reviewer is checking
the coefficient, the whole physical solution and this uniformity.

One prospective exact-zero construction uses a spherical background and
centers on its backward incident axis. Nonzero backscatter produces
oscillating intensity derivative at distant but fixed axis points. Axial
symmetry makes each actual added-sphere force parallel to d. If two fixed
centers have strictly opposite force coefficients and the exact force is
continuous in the center, uniform remainders and the intermediate value
theorem give a center with exactly zero full vector force for each
sufficiently small fixed positive epsilon. Nonvanishing U_D there and
the complete M66 far-field first term would make the data change nonzero.

The required exact nonzero backscatter, two fixed centers, all-center
remainder, center continuity and nonzero full far-field change remain
checks to be completed. The leading asymptotic itself does not establish
an exact zero or a physical equal-data pair. This packet records a real
test in progress, not an accepted new condition on the original problem.

## Subsequent complete-proof comparison, 2026-09-09 05:53 UTC

The preceding status is historical. The native author now supplies a
23,525-byte complete proof, read in full by root. It reconstructs the
background combined-layer inverse, the uniformly invertible exact sphere
operator, the scaled C1 remainder, the force calculation, nonzero small-ball
backscatter, two fixed upstream endpoints, axial symmetry, exact-force
continuity, the intermediate value theorem, and the uniform nonzero full
far-field change. No native fresh verdict has yet been requested for it.

The bounded independent reviewer has also confirmed the coefficient and
the compact-center operator uniformity from the complete retained M66;
the review of the new complete native proof is now requested.

Root additionally read, in full, the retained C007 stress-helper proofs:
`PHYSICAL_STRESS_IDENTITIES_v1.md` and
`CURVED_CIRCULATING_FORCE_COUNTERTEST_v1.md`. The complete-obstacle momentum
identity is already present there and is not a new C012 result. The second
packet's explicit circulating field is an auxiliary Herglotz field and
does not provide the present exact original-plane-wave force-free physical
satellite. The new proof adapts M66's exact operator construction and must
be assessed as that specific component-force countertest, without a
priority claim against public literature or a duplicate fresh check of
the already retained total-force identity alone.

An optional wider diagnostic is also available at author level. For a
nonempty arbitrary background, choose theta != d with f_D(theta) != 0
(analyticity and nonzero scattering guarantee such a direction). Put
eta=1-theta dot d>0. Differentiating the outgoing expansion gives

    partial_d |U_D(r theta)|^2
      = (2 k eta/r) Im[f_D(theta) exp(i k eta r)] + O(r^-2).

Two large fixed ray points have opposite signs. Compact-uniform small-ball
force asymptotics and exact continuity then give positive, negative and
zero longitudinal component forces. This alone does not set the other
two components to zero. The actual complete candidate uses a spherical
background and the upstream axis so rotational invariance sets those
components exactly to zero. The wider diagnostic is not substituted into
the fresh candidate, and neither construction has equal far fields.
