# Flat sectorial crossing: matching smooth one-sided fields need not extend analytically

RH_MODE = RETHLAS_ONLY. Bounded helper, configured Astra/ultra. This new file is the only new filesystem artifact for this final test. No verifier or additional agent was used. All preceding reports remain unchanged.

## Tested implication and result

The implication being tested is local:

    smooth one-sided Helmholtz fields, equal on their common exterior wedge,
    with matching jets and smooth orthogonally crossing zero-boundary sheets
        -> a Helmholtz/analytic extension across the crossing edge.

The proposed construction is valid and disproves this implication. It gives smooth but nonanalytic zero sheets and two matching one-sided fields with no analytic continuation through the edge. It is not a physical counterexample to the original fixed-plane-wave obstacle problem: the construction is local, the sides are not complete bounded-obstacle exteriors, and no coefficient-one incident plane-wave plus outgoing decomposition is supplied.

## Exact branch and uniform flatness

Let zeta=x+i y and fix the sector

    S = {0<|zeta|<r_0, -5pi/8 < arg(zeta) < 9pi/8},

where 0<r_0<1 will be shrunk below. Its angular width is 7pi/4, strictly less than 2pi, so the stated continuous argument defines a holomorphic logarithm and square root. Set

    a = exp(i pi/8),
    E(zeta) = exp(-a/sqrt(zeta)),
    F(zeta) = zeta^2 + E(zeta),
    w(x,y) = Im F(zeta) = 2xy + q(x,y),   q=Im E.

For zeta=r exp(i theta),

    arg(a/sqrt(zeta)) = pi/8 - theta/2
        belongs to (-7pi/16,7pi/16).

Consequently, with c=cos(7pi/16)>0,

    |E(zeta)| <= exp(-c/sqrt(r))

uniformly throughout S, including its angular boundary limits. Differentiation shows that the m-th holomorphic derivative is E times a finite sum of negative powers of zeta, with maximal magnitude bounded by C_m r^(-3m/2) for 0<r<r_0. For example,

    E'(zeta) = (a/2) zeta^(-3/2) E(zeta).

Thus every Cartesian derivative obeys a bound of the form

    |D^alpha E(zeta)| <= C_alpha r^(-M_alpha) exp(-c/sqrt(r)),

and is O(r^N) for every N. The same holds after finitely many polar derivatives and after division by any fixed power of r. All these statements are uniform in theta on the closed angular interval. This supplies the needed flatness; merely asserting that E itself is small would not suffice.

The function w is harmonic on S, because F is holomorphic there. It is not asserted harmonic at points outside S.

## Four zero branches and their smooth gluing

Define for r>0

    B(r,theta) = r^(-2) w(r cos(theta),r sin(theta))
                 = sin(2theta) + epsilon(r,theta),
    epsilon = r^(-2) Im E(r exp(i theta)).

By the preceding estimates, epsilon extends by zero for r<=0 to a C-infinity function of (r,theta), flat in r at zero, on an angular neighborhood of each of

    theta_j in {-pi/2, 0, pi/2, pi}.

At r=0 these are simple zeros: partial_theta B(0,theta_j)=2 cos(2theta_j), which is either 2 or -2. The ordinary smooth implicit function theorem therefore gives unique branches

    theta = theta_j + delta_j(r),

for all sufficiently small nonnegative r. Each delta_j is C-infinity and all of its derivatives at r=0 are zero. This follows either by differentiating the implicit equation or by its Taylor series: epsilon has every r-jet zero and sin(2theta) has a simple zero.

These are exactly the four zero branches for small positive r. To verify that assertion, select four disjoint fixed angular neighborhoods of the listed rays. Away from those neighborhoods |sin(2theta)| has a positive minimum on the remaining closed angular interval, while epsilon tends uniformly to zero. Within each neighborhood partial_theta B has a fixed nonzero sign for small r, so the implicit-function zero is unique.

Pair the branches at theta=0 and pi to obtain a two-sided curve through the origin. Its signed parametrization is (t,0) plus a flat C-infinity correction: on each side use r=|t| and the corresponding delta_j. The corrections on both sides have every derivative zero at t=0, so the two halves glue smoothly. Its x derivative at zero is 1. It is therefore an embedded graph

    Sigma_h = {y=h(x)},  h(0)=0,

where h is C-infinity and every derivative of h at zero is zero. Pairing theta=pi/2 and -pi/2 gives an embedded graph

    Sigma_v = {x=v(y)},  v(0)=0,

with v C-infinity and flat at zero. The two curves have horizontal and vertical tangents respectively. Shrink the neighborhood so that

    |h(x)| <= (1/10)|x|,    |v(y)| <= (1/10)|y|.

Their only intersection in this neighborhood is the origin: x=v(y) and y=h(x) would imply |x| <= |y|/10 <= |x|/100.

Both complete local curves are zero curves of w, including the origin by continuity. Their higher-order geometric jets agree with the straight coordinate axes to every order.

## Both zero curves are nonanalytic

Write c_0=cos(pi/8)>0 and s_0=sin(pi/8)>0. On the positive real axis,

    w(r,0) = -exp(-c_0/sqrt(r)) sin(s_0/sqrt(r)).

For the sequence r_n=[s_0/(pi/2+2pi n)]^2 this is nonzero. Therefore the horizontal zero graph h is not identically zero in any neighborhood of zero. Since every Taylor coefficient of h is zero, h cannot be real analytic there.

On the positive imaginary axis the square-root angle is pi/4, so

    w(0,r) = +exp(-c_0/sqrt(r)) sin(s_0/sqrt(r)).

It too is nonzero on the same sequence. Thus v is also a nonzero flat germ and is not real analytic. These are failures of analyticity exactly at the crossing point; away from it the implicit zero curves are analytic because w is analytic there and its appropriate transverse derivative does not vanish.

## The one-sided domains really fit inside the sector

Inside a sufficiently small open disk B_delta centered at zero, define

    Omega_1 = {x>v(y)} intersect B_delta,
    Omega_2 = {y>h(x)} intersect B_delta.

These are the right side of the vertical zero curve and the upper side of the horizontal zero curve. Their sheet boundaries are C-infinity. Artificial portions of partial B_delta are merely localization boundaries, and no Dirichlet condition is claimed on those portions.

The graph bounds imply that a point in their union satisfies x>-(1/10)|y| or y>-(1/10)|x|. Its continuous argument therefore lies between

    -pi/2-arctan(1/10) and pi+arctan(1/10).

This angular interval is strictly contained in (-5pi/8,9pi/8). In fact it is contained in (-9pi/16,17pi/16), whose closed interval lies strictly inside the original sector. Hence, after shrinking the disk if necessary, the entire punctured union of the local sides and their sheet boundaries lies in a smaller angular sector compactly inside S. There is no accidental crossing of the square-root branch cut.

For an explicit check of smooth boundary regularity, choose a smooth angular cutoff chi which is one on that smaller angular interval and supported inside the original sector. Extend chi(theta)q(r,theta) by zero outside the sector and at the origin. Every Cartesian derivative of this extension is a finite sum of powers of r^(-1) times derivatives of q; all such expressions are flat. It is therefore a C-infinity function q_tilde on the full small disk. The function

    w_tilde(x,y) = 2xy + q_tilde(x,y)

is C-infinity, agrees with w on the two sides and both sheet boundaries, and has exactly the Taylor series 2xy at zero. This extension is used only for smoothness and jets. It generally fails the harmonic equation in the angular cutoff region, which is essential to avoiding a false application of interior analyticity.

## Three-dimensional Helmholtz lift and matching fields

Fix the original positive k and any open z interval. On Omega_j times that interval define

    U_j(x,y,z) = exp(i k z) w(x,y).

Because Delta_(x,y)w=0 and partial_z^2 exp(ikz)=-k^2 exp(ikz), each field satisfies

    (Delta_(x,y,z)+k^2)U_j=0.

It is C-infinity up to its whole local sheet boundary by the extension just constructed. It has zero Dirichlet trace on Sigma_v times the z interval for j=1, and on Sigma_h times the interval for j=2. The two fields agree identically on their overlap; they are restrictions of the same sectorial function. They also have matching C-infinity jets all along the z axis.

The product sheets meet precisely along the z axis. Their normals there are e_x and e_y, so their angle is the constant rational angle pi/2. Their common side has an exterior wedge approaching every point of this axis. This is the local analogue of exposed crossing, not a claim about the unbounded common exterior of a completed bounded-obstacle pair.

The complex phase is nonconstant: on any sufficiently small open region where w is nonzero, the phase varies with z through exp(ikz). In particular the real and imaginary parts cannot be proportional by real constants on an open three-dimensional set.

At p=(0,0,z_0), the common complete Taylor series is that of

    2xy exp(i k z).

The first nonzero homogeneous term is 2 exp(i k z_0)xy, harmonic and of order two. Thus this example has finite nonzero matching jets, rather than evading the finite-order boundary condition through a flat total field.

## No Helmholtz extension through the axis

Suppose a full-neighborhood Helmholtz solution A near p extended either U_1 or U_2 across the axis. Interior elliptic analyticity makes A real analytic. The matching smooth one-sided jets force its Taylor series to be exactly the Taylor series of 2xy exp(ikz). Consequently A must equal that function near p. This contradicts the displayed nonzero flat perturbation along the positive x axis for an extension of U_1, or along the positive y axis for an extension of U_2.

The same contradiction holds even if A is assumed to agree only on the common exterior wedge. Choose the fixed first-quadrant ray theta=pi/8, which lies in both Omega_1 and Omega_2 for small r. Along it, the coefficient a/sqrt(zeta) has angle pi/16, and the imaginary exponential perturbation is nonzero on infinitely many radii tending to zero. All jets from that wedge still force A=2xy exp(ikz). Thus even the common wedge germ does not extend through the edge as a full-neighborhood Helmholtz solution.

## First failed line and original-goal limitation

The first false shortcut is

    matching C-infinity jets at a rational crossing
        -> an analytic Helmholtz extension agreeing with the one-sided fields.

The common formal Taylor series actually converges in this example. The false assertion is that the one-sided fields must equal its sum. The fields have precisely matching finite-order harmonic leading terms and matching higher jets, while a nonzero sectorial perturbation is invisible to every Taylor coefficient. Smooth extension exists, but PDE-preserving extension does not.

There is no unsupported line remaining in this auxiliary construction after specifying the branch, uniform derivative estimates, four-branch IFT, side-domain inclusion, and the non-PDE cutoff extension. It does not show that such a configuration occurs for two bounded admissible obstacles under the original coefficient-one plane wave and radiation condition. Establishing or excluding that physical realization remains outside this local countertest.

## Reproducibility and evidence status

All computations are elementary symbolic estimates and differentiations displayed above. No numerical test or source-code execution is needed. Native memory was initialized/searched and this construction was appended through the memory tools. A native theorem search for sectorial flat functions returned differently scoped polyharmonic/geometry results; web fallback was used for background only. No external theorem from those searches is imported into this self-contained proof. No new runtime, library, paper download, verifier call, or formalization was used.

Terminal verdict: CHECKPOINT
