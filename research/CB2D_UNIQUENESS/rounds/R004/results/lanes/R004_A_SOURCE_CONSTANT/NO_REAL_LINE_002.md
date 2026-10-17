# R004 A: an actual source transform has no physical straight nodal line

RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH, not a nonauthor verification.
This is a source-specific exclusion of a class of common components;
it does not exclude general curved components or close the corner tail.

## Exact statement and hypotheses

Use one original legal connected sound-soft material D, its own connected
exterior G, its actual total field U=p+s for the original preselected k,d
and coefficient-one p=exp(ik d dot x), and its full far field F. Let

    H(x)=(1/(2pi)) integral F(theta)exp(ik theta dot x)dtheta.

Then H cannot vanish on a nonempty relatively open segment of any affine
physical straight line. In particular the complexification of a physical
straight line cannot be a common component of H=H#=0.

No obstacle reflection experiment or extra incidence is solved. Spatial
reflection below is only applied to the existing outgoing field s.

## 1. A line zero makes H odd and imposes exact far-field parity

Let sigma(x)=R x+t be reflection across the line, so R is an orthogonal
reflection, R t=-t, and sigma squared is the identity. Analyticity of the
restriction of the entire H to the line extends the segment zero to the
whole line. The entire Helmholtz solution H+H composed with sigma has
both zero value and zero normal derivative on that line: reflection
reverses the normal and fixes the tangent.

To pay Cauchy uniqueness directly, choose real orthonormal coordinates
(a,b) in which the line is b=0. The zero value annihilates every a
derivative, and the zero b derivative annihilates their first b derivatives.
The equation partial_b^2 f=-partial_a^2 f-k^2 f inductively annihilates
all higher b derivatives. The convergent analytic Taylor series is zero,
and the identity principle makes the entire field zero. Therefore

    H(sigma x)=-H(x).                                  (L1)

Changing variables in the defining Herglotz integral shows that its
reflected density is exp(-ik theta dot t) F(R theta), since R t=-t.
The Herglotz map on smooth angular densities is injective. One direct
proof expands exp[(ik/2)(z e^(-i theta)+w e^(i theta))] in absolutely
convergent powers: the pure z and pure w coefficients recover every
Fourier coefficient of the density. Thus (L1) implies

    F(theta)+exp(-ik theta dot t)F(R theta)=0.           (L2)

## 2. The same original outgoing field vanishes on the exterior line

For sufficiently large |x|, both s(x) and s(sigma x) are defined and
outgoing. The radiation normalization in the task gives the far field
of s composed with sigma as exp(-ik theta dot t)F(R theta): expand
|r R theta+t|=r+(R theta) dot t+O(1/r). Therefore (L2) and outgoing
Rellich uniqueness imply

    s(x)+s(sigma x)=0                                  (L3)

outside a circle enclosing D and sigma D. No equality in hidden fluid
is inferred at this stage. On the fixed line, (L3) gives s=0 outside
that circle.

Suppose the compact set closure(D) met the line. Parameterize the line
by a real coordinate a, and take its largest intersection coordinate a0.
The open ray a>a0 belongs to G. The real-analytic restriction of s to
this ray vanishes for large a, hence everywhere on the ray. Continuity
of the original physical exterior trace gives s at its endpoint equal
to zero, so U=p there. This contradicts the original sound-soft trace,
because |p|=1. Consequently closure(D) is disjoint from the line.

Since D is connected it is wholly in one of the two open half-planes.
Its compact closure has positive distance from the line. Thus closure(D)
and sigma closure(D) are disjoint compact Jordan materials.

## 3. Reflection now removes every source singularity

The complement of two disjoint closed Jordan materials is connected.
For completeness, any polygonal path can have the finitely many portions
meeting small disjoint smooth collars of the two materials replaced by
arcs in their exterior collars. This connects any two exterior points
without crossing either material; the collars can be chosen disjoint.

Hence G intersect sigma(G) is connected. The two Helmholtz functions
s on G and -s composed with sigma on sigma(G) agree near infinity by
(L3), and unique continuation makes them agree on their whole overlap.
Their domains cover the plane, because the two material closures are
disjoint. They therefore glue to a smooth entire-plane Helmholtz
solution v. Near infinity v=s, so v is outgoing.

An entire-plane outgoing Helmholtz solution is zero. One elementary
verification uses angular Fourier modes: smoothness at the origin
selects only J_m(kr), whereas outgoingness selects only H_m^(1)(kr);
their nonzero Wronskian prevents any nonzero coefficient from satisfying
both conditions. Equivalently the imaginary part of Green's identity
on a disk gives zero outgoing flux and then Rellich uniqueness applies.
Thus s=0 on G. The original trace would again give p=0 on Gamma,
contrary to |p|=1. This contradiction proves the statement.

## Dependencies, limitations, and reproducibility

Only the original source identity for H/F, its radiation normalization,
the usual exterior Rellich uniqueness already used in M004, analytic
Helmholtz regularity, original C0 boundary trace, and connected Jordan
geometry are used. The actual q is never varied and no eigenvalue is
excluded. Search 002 returned unrelated corner/Maxwell results; none is
used. All special line-reflection steps are proved above.

The first unpaid step toward the requested general source exclusion is
to treat reachable curved complex common components with K=0. There is
no assertion that such a component contains a physical straight line,
and no general reflection principle across an arbitrary curved zero
set is used. This result alone gives no quantitative actual-sheet tail
bound and does not treat positive-mass mixed arrivals, N2, X2, or CB2D.

Reproduce (L1) by the transverse Taylor recurrence, (L2) by the exact
translation phase, the first-boundary-point contradiction using p,
and the gluing only after proving the two material closures disjoint.
