# R004/M003 — Exact obstruction to extending the affine reflection argument

Status: AUTHOR_RESEARCH / failed general extension, not a source exclusion.

## Statement and hypotheses

Let k>0 and let H be a nonzero holomorphic solution of
L H=(4 partial_z partial_w+k^2)H=0 on a connected neighborhood.
Suppose a smooth noncharacteristic complex zero curve is locally w=f(z),
where f is holomorphic and f' never vanishes on a sufficiently small disk.
Let g be the local inverse of f and define the local involution

    sigma_f(z,w)=(g(w),f(z)),
    M(z,w)=f'(z)g'(w)=f'(z)/f'(g(w)).

Then for every H defined on the two reflected local neighborhoods,

    L(H composed with sigma_f)
       =k^2(1-M)(H composed with sigma_f).                 (1)

If H vanishes on the curve, the odd point-reflection identity
H composed with sigma_f=-H can hold on an open neighborhood only if
f is affine there. Thus the affine source-component proof cannot be
extended to a general curved component by the same point-composition
reflection. This does not deny the existence of more general nonlocal
Helmholtz reflection operators, and does not classify common components.

## Proof

The involution follows from f(g(w))=w and g(f(z))=z. Write V=H(g(w),f(z)).
Direct differentiation gives V_z=H_w(g(w),f(z))f'(z) and
V_zw=H_wz(g(w),f(z))f'(z)g'(w). Substitution of the original PDE proves (1).
If V=-H, both solve the homogeneous equation, so (1) gives
(1-M)V=0. A nonzero holomorphic function cannot vanish on a nonempty
open subset without vanishing identically. Hence M=1 on the open set
where V is nonzero and then throughout the connected neighborhood.
Fix w=w0. The identity f'(z)g'(w0)=1 makes f' constant. Conversely an
affine f gives M=1 and the usual zero Cauchy-data recurrence proves
odd reflection, as in M002. No original-wall analyticity is assumed:
the graph here is a local smooth part of an entire source zero curve.

## The exact inhomogeneous correction

Let W=H+V. It has zero value on w=f(z). At a curve point the differential
of sigma_f is identity on the tangent vector (1,f') and minus identity
on the transverse vector (1,-f'). Therefore the transverse derivative
of W also vanishes. Nevertheless

    L W=k^2(1-M)V.                                      (2)

Unless the graph is affine, the right side is not identically zero.
The product does vanish to at least second order in a transverse local
coordinate u=w-f(z): M=1 on the curve and V=0 there. Zero Cauchy data
therefore do not imply W=0 for this inhomogeneous problem. Solving (2)
requires retaining its forced correction. The entire angular covariance
and outgoing composition argument used for affine isometries is not
available for sigma_f: it does not even preserve the Helmholtz operator.

## Relation to the actual source problem

M002 rules out affine common components of the ORIGINAL H,H#.
At a smooth curved common component it is legitimate to use the graph
above locally whenever its two coordinate derivatives are nonzero.
It is not legitimate to discard (2), transfer H oddness to the actual
outgoing s, or glue s through the original material by sigma_f. In
particular this calculation supplies no continuation across an arbitrary
smooth material wall and does not turn that wall into an analytic graph.

This is a concrete failure of a materially different global reflection
extension, not another representation of the action balance. It leaves
reachable curved zero-K components and positive-mass mixed ends open.
The original fixed-source exclusion would need a new bound or identity
for the full forced correction, together with its true domain and source
jumps; no such estimate has been obtained here.

## Dependencies and reproduction

Only the chain rule, the local holomorphic inverse, and the identity
principle enter the displayed calculation; the proof of (1)-(2) is given
in full. Reproduce the two partial derivatives before applying Cauchy
uniqueness. The original M002 proof and its source hypotheses are not
weakened. No physical auxiliary experiment, free density, numeric result,
new theorem import or whole-problem verifier call is used.
