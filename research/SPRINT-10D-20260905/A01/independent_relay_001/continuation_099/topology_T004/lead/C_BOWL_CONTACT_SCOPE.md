# Exact old-contact scope check for the concrete C competitor

Status: historical theorem application / contribution correction, not a new C099 matching mechanism. The lead read the complete pinned inputs/c099/continuation_076/phase070/dependencies/C033.md, including the full finite-boundary-order argument and exposed-contact angle proof. No old verdict is a premise. This note concerns C's stated bowls and does not cover arbitrary nonsymmetric materials.

## Corrugated bowls and their proposed first-harmonic deformation

Use polar coordinates about the bowl axis e, t=e·omega and azimuth phi. Both materials are the images of

    (r-R)^2<a^2(c-sigma t), sigma=+1,-1,

by a positive radial factor s(t,phi). In the actual oblique C12 family,

    s(t,phi)=1+epsilon(1-t²)^6 cos(12phi), epsilon=1/10.

The subsequent same-context real symmetry-breaking deformation multiplies this by 1+delta sqrt(1-t²)cos(phi), |delta|<1. On t=0, s_t=0 in both cases. The exposed outer boundary-intersection circle has parameter r=s(0,phi)r0, r0=R+a sqrt(c). It is a single smooth closed curve because the positive radial map is a diffeomorphism near both materials. Every point is approached through the true unbounded common fluid by increasing r on the same ray.

Smooth defining functions are

    f_sigma=(r/s-R)^2-a²(c-sigma t).

On this outer curve, the unnormalized material outward normals have the form

    grad f_sigma = A[ e_r-(s_phi/s)e_phi ]+sigma B e_t,
    A=2a sqrt(c)/s, B=a²/(s r0),

where e_t is the unit meridional direction at the equator. The common bracketed vector is perpendicular to e_t. Thus for theta=arccos(n_+·n_-) in (0,pi),

    tan(theta/2)=a/[2r0 sqrt(c) sqrt(1+(s_phi/s)²)].       (1)

This is a full normal calculation; deleting s_phi would incorrectly preserve the original angle after corrugation. The positive periodic equatorial factor s is nonconstant. In the deformed case its cos(12phi) coefficient remains epsilon, since multiplying by 1+delta cos(phi) adds only frequencies1,11,13 to that term. Hence s_phi is zero at an extremum and nonzero somewhere else. Formula(1) makes theta nonconstant along the exposed connected curve.

C033 assertion3 requires a CONSTANT rational-multiple-of-pi angle on every exposed transverse component under hypothetical equal complete original-plane data. Its hypotheses hold for these actual smooth materials with connected own exteriors, as C's ball certificate proves. The nonconstant angle therefore already excludes the full concrete corrugated family, including the displayed first-harmonic deformation, for any original incidence. This is an application of old C033, not a new result from the finite-character calculation.

## Axial un-corrugated calibration

For the separate axial trial e=d, a=1/k,R=4/k,c=1/2 and s=1, the outer angle is constant but

    tan(theta/2)=1/(4 sqrt(2)+1), 0<theta<pi/4.           (2)

It is not a rational multiple of pi. Here is an elementary check, independent of a floating angle value. If theta/pi were rational, z=exp(i theta) would be a root of unity in Q(i,sqrt(2)), because z=(1+i t)^2/(1+t²) with t given in(2). A root of unity of order m in this degree-four field has phi(m)<=4, so m is one of1,2,3,4,5,6,8,10,12. Orders3 or6 require the quadratic field Q(sqrt(-3)); orders5 or10 require Q(sqrt(5)); order12 requires Q(sqrt(3)). The only quadratic subfields of the biquadratic field Q(i,sqrt(2)) are Q(i), Q(sqrt(2)), Q(sqrt(-2)), as follows from its four sign automorphisms. These orders are impossible. The remaining orders divide8, so theta is a multiple of pi/4 modulo2pi, contrary to(2). The list of m follows directly from the Euler totient formula: a prime divisor must be at most5, and the allowed prime powers/products with totient at most4 give exactly the displayed list.

C033 therefore also excludes this actual axial bowl pair through its exposed outer circle. No assertion about the hidden-facing inner intersection is needed. Its numerical axial forward calculation can still be retained as a source diagnostic; it is not a surviving prospective same-data seed after this exact scope check.

This removes another proposed route from consideration without changing general CB/SC status. It does not add a new theorem to the project's accepted inventory, and it does not justify a fresh verifier request for C099.
