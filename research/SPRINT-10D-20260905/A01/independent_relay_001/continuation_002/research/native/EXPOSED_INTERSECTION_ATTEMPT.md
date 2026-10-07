# Exposed transverse intersections: a finite-jet test

RH_MODE=RETHLAS_ONLY. This is an additional direct attempt on a possible
pair, independent of the finite-span count. It is a conditional local
lemma and an exact auxiliary test, not a native-verified global theorem.

## Hypotheses and proposed route

Let two original physical fields agree in the unbounded common exterior.
Suppose an intersection point x_0 of their smooth boundaries is exposed
to that component, with two transverse tangent planes. More precisely,
assume a local common-exterior wedge with vertex x_0 lies in that
component, so equality holds on that open wedge. Assume also that the
common smooth one-sided Taylor jet has a first nonzero homogeneous term
P_N of finite order N. These are explicit local hypotheses; the original
problem does not state this finite-order or exposed-wedge condition.

The attempted route was to force a geometrically impossible intersection
from the two simultaneous zero traces. The exact deduction below only
forces a rational angle and does not give that contradiction.

# lemma lem:finite-jet-rational-angle

## statement
Under the preceding local hypotheses, the angle theta in (0,pi) between
the two tangent planes is a rational multiple of pi. More precisely,
theta/pi=p/m for some integers p,m with 1<=m<=N.

## proof
Translate x_0 to the origin. The fields and all their derivatives agree
on the common wedge; smoothness up to their respective boundaries makes
their limiting jets at the origin equal. The leading homogeneous term
P_N is nonzero. The equation Delta U=-k^2 U implies Delta P_N=0: its
degree N-2 term has no possible contribution from k^2 U, since every
Taylor term of degree below N vanishes.

On the half of each boundary sheet bounding the common wedge, the common
field has zero trace. Insert smooth curves in that half-sheet tangent
to any vector in the corresponding tangent half-plane and compare the
order N term. Thus P_N vanishes on an open half-plane in each tangent
plane. Polynomial identity on that plane makes it vanish on the whole
plane.

A harmonic polynomial vanishing on a plane is odd under reflection
through it. To verify rather than assume this, use coordinates with the
plane z=0 and expand P=sum_j z^j P_j(x,y). The coefficient P_0 is zero.
Harmonicity gives (j+2)(j+1)P_(j+2)=-Delta_(x,y)P_j, so every even
coefficient vanishes. This is exactly odd reflection.

The composition of reflections through two planes meeting in an axis
is rotation through angle 2theta around that axis. Since P_N is odd
under both, it is invariant under this rotation. In cylindrical angular
coordinates about the axis a degree N polynomial has a finite Fourier
expansion with angular indices |m|<=N. Oddness in the first plane
eliminates the m=0 term. At least one nonzero mode with 1<=|m|<=N
must remain. Rotation invariance makes exp(2im theta)=1 for that mode,
so theta/pi is an integer divided by |m|. QED.

## Consequence on a connected transverse arc

If these hypotheses hold at every point of a connected smooth
intersection arc, the angle is a continuous function taking only rational
multiples of pi. A continuous image of a connected set is an interval;
the only intervals contained in the rationals are singletons. Therefore
the angle is constant along that arc. This argument requires no uniform
bound on N, but still requires finite nonzero jets point by point.

## Exact hostile test: complex phase does not exclude such intersections

Choose alpha=k/2 and beta=k/sqrt(2), and set on all R^3

    H(x,y,z)=exp(i beta z) sin(alpha x) sin(alpha y).

Since 2alpha^2+beta^2=k^2, direct differentiation gives
(Delta+k^2)H=0. Its real and imaginary parts are linearly independent
on every open set on which sin(alpha x)sin(alpha y) is not identically
zero: a constant real relation would force a nontrivial sine-cosine
combination in z to vanish on an interval. The planes x=0 and y=0
are exact transverse zero sheets meeting at the rational angle pi/2.
At an axis point its first nonzero Taylor term is
alpha^2 exp(i beta z_0)xy, a harmonic polynomial of degree two.

The current is J(H)=beta sin(alpha x)^2 sin(alpha y)^2 e_z; it is
nonzero on open subsets and tangent to both zero planes. Thus even
nonconstant complex phase and local current conservation permit this
crossing. This is not the original incident wave: expanding the two
sines produces four plane waves, and there are no bounded complete
sound-soft obstacles or prescribed outgoing scattered field. Its role
is only to test the inference from local Helmholtz/phase/zero sheets.

## First unsupported line, limitations and reproduction

One would need additional whole-obstacle information to turn rational
constant-angle intersections into an impossibility. Smooth bounded
surfaces can meet at constant rational angle, so the geometric condition
alone has no contradiction. The finite-order boundary-jet assertion
also has not been proved here for every possible smooth exposed point;
it is retained as an explicit hypothesis instead of silently importing
a boundary unique-continuation theorem. Hidden intersections need not
lie in the common field's unbounded component at all.

The first open arrow for this route is **the original global physical
condition rules out the allowed rational-angle configuration**. The
conditional lemma and hostile example are reproduced by Taylor
coefficient comparison, the displayed polynomial recursion, and direct
differentiation of H. There is no numerical experiment or novelty claim.
