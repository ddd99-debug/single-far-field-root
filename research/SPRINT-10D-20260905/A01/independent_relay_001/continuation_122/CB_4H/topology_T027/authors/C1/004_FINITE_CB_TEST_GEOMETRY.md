# C1 finite complementary toroidal cups — object C122-C1-GEOM-001

AUTHOR derivation; no asserted far-field collision. This file freezes a lawful finite CB configuration for C2. The original k,d,p remain fixed. No artificial source, arbitrary incident load, finite angular truncation or numerical root is used.

## Exact base geometry

Use an orthonormal frame with third axis the already fixed d and scale ell=1/k. This is coordinates, not a change of incidence. In the meridian plane put u=r cos(theta), v=r sin(theta), R=3, and revolve by

    x = ell ((R+u) cos(phi), (R+u) sin(phi), v).

All displayed coordinates are in that frame. Define

    L=2 pi/3, h=sqrt(7)/4, c=9/(2 pi sqrt(7)),
    t=tan(pi/12)=2-sqrt(3), a=t/(c-h t).

These are exact constants. In particular 0<a<1: t<2/7, h<2/3, c>189/352, so c-(1+h)t>189/352-10/21>0. The simple bounds use pi<22/7, sqrt(7)<8/3, sqrt(3)>12/7. Thus R>1+a and every material stays away from the revolution axis.

Let theta_1 be the continuous polar angle in (-L,L) centered at 0. Let theta_2 be the continuous polar angle in (-L,L) centered at pi. Define the two planar open disks

    A_i = { (r,theta): (theta_i/L)^2 + ((r-1)/a)^2 < 1 }.

Let D_i^0 be their complete revolutions. In each polar chart the change of variables (theta_i/L,(r-1)/a) maps A_i diffeomorphically to the unit disk. Its closed disk stays in r>=1-a>0 and within an angular interval of length 2L<2pi, so the polar embedding is injective and smooth on a neighborhood. The defining ellipse has nonzero gradient on its boundary. The revolution is an embedded S^1 times a smooth closed disk, because R+u>R-(1+a)>1. Hence each D_i^0 is a bounded connected smooth solid torus; its entire boundary is one torus. Each has connected complete exterior: in the meridian half-plane any interior-side fluid point can move to r<1-a, turn to the missing angular interval, and then move radially outward without crossing A_i; an outer-side point can move outward directly. Rotating this path at fixed phi and joining the distant exterior proves exterior path connectedness. The axis and points outside the tubular coordinate neighborhood lie in this same exterior. This is CB, not SC.

## Complete common-fluid and material-cell accounting

For each theta let w_i(theta)=a sqrt(1-(theta_i/L)^2) where |theta_i|<L, and regard that radial band as absent outside the interval. The angular intervals cover the full circle. On their overlap, both radial bands have center r=1, hence overlap rather than leave a radial gap. Their overlap has exactly two angular components. Put M(theta)=max of the present widths. It is positive everywhere, with minimum a h at theta=+pi/2 and -pi/2.

The union of the closed materials is the full meridian annular band

    1-M(theta) <= r <= 1+M(theta),

revolved. The common fluid has exactly TWO components: the unbounded exterior O outside this band, and the bounded solid-torus-shaped hidden fluid

    H^0 = {r < 1-M(theta)}, revolved,

including the meridian center r=0. The filled union K^0=R^3\O is the revolution of the filled planar disk r<=1+M(theta); it has one connected compact component and is a solid torus with corner circles on its outer boundary. No hidden fluid has been filled into either physical material.

The material overlap D_1^0 intersect D_2^0 has exactly two connected components, corresponding to the two overlap angular intervals. The strict material differences, these two overlap components, O, H^0 and all their interface surfaces account for the full configuration. There is no shared open physical wall. The complete wall intersections are four circles:

    theta=+pi/2 or -pi/2, r=r_+=1+a h or r=r_-=1-a h.

The two r_+ circles are exposed to O; the two r_- circles are exposed only to H^0. Each wall has an outer exposed part, an inner hidden part, and parts inside the opponent material. Connectedness of that whole wall does not connect the outer and inner fluid components.

At a crossing, |dw_i/dtheta|=a c. For the two oppositely sloped radial graphs, the angle between the material-outward normals is

    beta_+ = 2 arctan(a c/r_+) = pi/6,
    beta_- = 2 arctan(a c/r_-).

The first equality follows from a(c-h t)=t. Thus the old C033 exposed rational-angle requirement is satisfied exactly, without claiming sufficiency.

## Make a hidden crossing angle irrational while preserving all exposure

Set alpha=pi/sqrt(2), lambda=r_- tan(alpha/2)/(a c)>0. Choose

    delta_r = min(r_-/4,(r_+-r_-)/8),

and any fixed smooth even cutoff chi supported on (-delta_r,delta_r) and equal to 1 on (-delta_r/2,delta_r/2). Freeze chi by the standard exp(-1/s) smooth step construction if an explicit formula is needed. Let g be the time-one flow of

    dr/ds = log(lambda) (r-r_-) chi(r-r_-).

It is a global increasing smooth diffeomorphism, identity off that interval, with g(r_-)=r_- and g'(r_-)=lambda. Apply the resulting ambient radial diffeomorphism simultaneously to both materials in the meridian tube; it is identity near r=0 and outside a compact annular tube, so is a genuine smooth ambient diffeomorphism, not a singular polar map.

The outer walls and exposed circles do not move. The inner crossing angles become

    2 arctan(lambda a c/r_-)=alpha,

so alpha/pi=1/sqrt(2) is irrational. All regions and incidence relations are carried by this same diffeomorphism. The hidden component is now H^1, the image of H^0. All own exteriors remain connected.

## Remove the automatic rotational reduction

Keeping an axisymmetric filled outer boundary would force an axisymmetric common exterior field under a collision; the old C084 finite-spectrum argument would then be relevant. Therefore the frozen test includes actual outer deformations on BOTH members, not only hidden-wall motion.

Choose x_1 on the first outermost wall at theta=0, phi=0 and x_2 on the second outermost wall at theta=pi, phi=pi/3. Their meridian radii are 1+a. Small Euclidean balls about these points avoid the other material, all four intersection circles and H^1. Fix their common radius delta_x=ell/100. The meridian angular gap to the other material is at least pi/3 and R+u>1, so these balls are disjoint from those sets and each other. Let n_i be the material-outward unit normal at x_i. Put

    b(s)=exp(1-1/(1-s)) for 0<=s<1, and b(s)=0 for s>=1,
    V(x)=sum_i (delta_x/10) b(|x-x_i|^2/delta_x^2) n_i.

Let Psi be the time-one flow of V. The final materials D_i=Psi(g(D_i^0)) are the frozen pair. Compact support and smoothness give an ambient diffeomorphism with positive Jacobian. Each outer wall is changed in a small azimuthal patch while the corresponding rotated patches away from that ball remain unchanged, so neither member nor the filled outer boundary retains rotation invariance about the original axis. Each discrepancy pocket is also changed by the opponent's outer bump. No application of C084's rotational-chamber hypothesis is available from the base rotational parametrization alone. No claim about a different accidental symmetry is needed.

H=Psi(H^1)=H^1 and all four intersection circles are unchanged by this last flow. Its angles remain pi/6 on the exposed circles and pi/sqrt(2) on the hidden circles. The two materials remain nonnested and CB, with no shared open walls. The entire configuration lies inside B_(6 ell), so fix Sigma=boundary B_(6/k) for the full response. All flow definitions specify exact finite geometry; no zero-width limit occurs.

## Actual response and what is NOT proved

For THIS pair, U_i=p+P_(D_i)[-p|boundary D_i] on the whole own exterior, with only the scattered term outgoing. R=Tr_Sigma(U_1-U_2) is the complete all-angular-mode response. No value, smallness or vanishing of R is asserted. No auxiliary field has been identified with either actual U_i. Any geometric change changes these fields and every relevant spectral trace map.

The next file gives an exact source-specific conclusion about U_1-U_2 on H using the read finite-boundary-order proof. It will not identify this hidden trace with R.

Reproducibility: check the ellipse diffeomorphism, the max/min radial-band identities, the two normal-angle ratios, and the flow derivative at its fixed radius. All checks are analytic; no floating-point computation was run. Mathematical status is author derivation, not independent verification. Novelty relative to all prior corpus items is not claimed.
