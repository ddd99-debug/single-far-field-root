# Tests of the two proposed further implications

These tests accompany the audit of the copied finite-envelope theorem.
They are not original sound-soft equal-data counterexamples.

## 1. Smooth pieces plus a common local Helmholtz zero field do not force a smooth envelope

Fix k>0, set a=k/sqrt(2), and in Cartesian coordinates define

    u(x,y,z) = sin(a x) sin(a y).

Then

    (Delta+k^2)u = (-a^2-a^2+k^2)u = 0.

The two smooth faces x=0 and y=0 lie entirely in its zero set. Take the
local obstacle sides D1={x<0} and D2={y<0}. Their common exterior is
the positive quadrant in the (x,y) plane, times the z direction. Its
filled regular-open complement is

    K = {x<0 or y<0}.

Along the z-axis its boundary consists of two half-planes with distinct
tangent planes. Thus K has no C1 boundary there, despite an exact common
Helmholtz field with zero trace on both generating faces. The first
nonzero Taylor term is `a^2 x y`, so the rank of `(Re u,Im u)` can
degenerate at the junction; a regular-value argument is unavailable.

The example is unbounded and does not have the prescribed single plane
wave plus outgoing scattering structure. It is therefore only a test of
the local PDE/finite-union regularity inference. It is not evidence that
a nonsmooth envelope actually occurs for a physical fiber.

For a separate bounded geometry-only test, take two overlapping unit
balls whose distinct centers are less than two units apart. Their
common exterior is connected, and their filled union is their ordinary
open union. The two sphere patches meet transversely along the sphere
intersection circle, producing a corner. Each generating ball has a
smooth compact boundary and connected exterior. No equality of their
physical far fields is asserted.

Consequently a proof that the actual K is smooth must use additional
global restrictions from its fixed coefficient-one incident wave,
outgoing field and common-data structure. The finite-union topology,
zero trace, and local Helmholtz equation in the audited proof do not
by themselves supply that missing implication.

## 2. A greatest member plus finite upper cones and finite height need not give a finite family

Consider the abstract partially ordered set

    P = {T} union {a_n : n is a positive integer},

with `a_n<T` for every n and no relations between distinct a_n.
Every upper cone has at most two elements. Every chain has at most
two elements. A greatest element T exists. Nevertheless P is infinite.

Even a formal version of the finite common-envelope data fits this
example: assign the pair (a_n,a_n) its own exterior label E_n, and all
distinct pairs, as well as pairs containing T, the common label E_T.
Each vertex sees at most two labels; any two distinct atoms have the
same envelope T, which contains the entire family. This is a purely
order-theoretic construction, not a realization by obstacles or fields.

Thus deriving that the actual K belongs to the physical fiber, by itself,
would still not make the currently proved upper-cone bound count all
members below it. A further physical bound on distinct smaller fillings,
or another injective finite encoding of the obstacles themselves, is
needed. No such bound is asserted or proved here.

## 3. Two exact limited consequences requiring no new physical hypothesis

The additional-generator count can be sharpened to `s<=2^M-1` by using
D0 as the representative of `E(D0,D0)=G_D0`. The original weaker count
is valid and need not be changed.

Under the explicit additional condition M=0, the fiber is a singleton:
every H has `E(D0,H)=G_D0` and hence `H subset D0`, while the chain
bound prohibits a strict inclusion. This does not establish M=0 for an
arbitrary physical field or arbitrary k. It is not an unrestricted
uniqueness proof.
