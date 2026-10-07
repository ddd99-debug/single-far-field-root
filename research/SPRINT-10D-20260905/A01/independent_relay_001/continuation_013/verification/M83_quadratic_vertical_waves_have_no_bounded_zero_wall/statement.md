# M83 candidate: quadratic directional waves have no bounded zero wall

Candidate identifier: `M83_quadratic_vertical_waves_have_no_bounded_zero_wall`.
Status: author candidate, independently checked in this child task but not yet
submitted to or accepted by a fresh verifier.

Fix a real number k > 0 and a unit vector e in S². Directional derivatives use
physical orthonormal coordinates: write x = s + Y e with s in e-perpendicular,
so partial_e = partial_Y. By an entire Helmholtz field here we mean a
real-analytic complex-valued field on all of R³ satisfying

    (Delta + k²) W = 0.

In particular, the statements apply to fields holomorphic on all of C³ with
this equation, including the distributional spherical waves below.

## T1. Whole-boundary exclusion

If W is nonzero and partial_e³ W = 0, there is no nonempty bounded open set
Omega in R³ such that W(x) = 0 for every x in boundary(Omega).

No connectedness or boundary regularity of Omega is assumed. W need not be
real-valued. No saddle trace, hemisphere support, spectral multiplicity,
nondegeneracy of the zero set, or regularity of nodal-domain boundaries is
assumed.

## T2. Exact distributional formulation

Use the complex-linear distribution convention and define, for any
g in D'(S²),

    W_g(x) = <g(omega), exp(i k x dot omega)>.

The map g -> W_g is injective, gives an entire holomorphic Helmholtz field,
and satisfies the exact equivalence

    partial_e³ W_g = 0   iff   (omega dot e)³ g = 0 in D'(S²).

Consequently, every nonzero g satisfying this multiplication identity has
the whole-boundary exclusion in T1. The distribution g may have arbitrary
finite distributional order in directions tangent to the equatorial circle.
The hypothesis is the displayed multiplication identity, not merely set
support on {omega dot e = 0}; distributions of higher transverse order are
not included on the strength of their support alone.

The proof is analytic. No finite numerical experiment is offered as evidence
for its infinite-dimensional claims. The original fixed-k, fixed-incidence,
full-class sound-soft inverse-scattering question and the extension from a
physical exterior field to an entire field remain unresolved here.
