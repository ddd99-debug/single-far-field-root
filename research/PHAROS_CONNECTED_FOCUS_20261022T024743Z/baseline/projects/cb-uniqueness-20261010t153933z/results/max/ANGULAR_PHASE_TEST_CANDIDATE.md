# General-geometry continuation candidate: angular Green tests that retain phase

Status: AUTHOR DERIVATION / UNVERIFIED. This is a concrete next probe, not a new exclusion theorem. It is independent of the extra common symmetries in the separately submitted symmetry result. No claim that rotations preserve the shell eigenspace is made.

Fix k>0, d in S^2 and p(x)=exp(ik d.x). Put X=-(i/k)grad, H=1-d.X, and, for a real vector a, let
 J_a=(a cross x).grad.
Both X_j and J_a commute with Delta+k^2. H p=0. Also
 J_a p=ik x.(d cross a)p,
and d.grad[x.(d cross a)]=0. The product rule gives
 H(J_a p)=0.                                            (A1)
Thus HJ_a annihilates the same fixed plane, for every axis a, although J_a alone does not in general annihilate it. This derives a differential test of the one physical field, not an incident-direction derivative or a new measured column.

For an actual exterior solution U=p+s with FF4 far field F, each of
 P(X)HU and Q(X)HJ_aU
is outgoing for arbitrary fixed polynomials P,Q. Since J_a is a rotational vector field, it differentiates only the angle of the leading outgoing term. Set h(omega)=1-d.omega and write J_a^S=(a cross omega).grad_S. The two FF4 far fields are
 P(omega)h(omega)F(omega),
 Q(omega)h(omega)J_a^S F(omega).
Differentiation of the enclosing-sphere representation justifies each fixed-order expansion. The outgoing Green pairing consequently is
 B_Gamma(P(X)HU,Q(X)HJ_aU)
 =c_k integral conjugate(P)Q h^2 conjugate(F)J_a^S F d omega, (A2)
where c_k=k/(16pi^2).
If v is a shell eigenfield with the full physical outer Cauchy data, weak gluing identifies every fixed jet, so the left side of (A2) can be evaluated from v on the outer wall. Applying Green across Omega also transfers it to the complete inner wall, in material-outward normals. This transfer alone has no sign consequence.

Unlike the constant-coefficient Green moments, the right side of (A2) retains the angular phase current
 Im(conjugate(F)grad_S F).
There is an exact completeness observation. Suppose two nonzero real-analytic sphere functions F_1,F_2 have, for every sphere polynomial f, the same integrals of
 f h^2 |F_i|^2
and of
 f h^2 conjugate(F_i)J_{e_j}^S F_i,  j=1,2,3.
Polynomial density makes the corresponding continuous densities identical. Away from d and the zeros of F_1, put z=F_2/F_1. The first equality says |z|=1; the other three imply J_{e_j}^S z=0. These rotational tangent vectors span the tangent plane at each point, so z is constant on any connected nonempty open patch where it is defined. Analytic continuation of F_2-c F_1 then gives F_2=c F_1 on the whole sphere, for one |c|=1. The unavoidable overall phase reflects the quadratic nature of the pairings. The whole-interior linear source condition is still needed to fix the physical normalization.

A positive test family on a proposed v is therefore available without making derivative operators act on E: for any finite coefficients and operators P(X)H and Q(X)HJ_a, their Green Gram matrix must be positive semidefinite when v has the physical source match. The entire eigenspace enters through the coefficients of v, not through an assumed invariant derivative action.

First OPEN arrow: show that for every legal shell and every nonzero v in its full eigenspace satisfying A v=p, these enlarged phase-sensitive Gram conditions contradict an independently derived two-wall restriction. At present only the exact identities and their phase-content statement have been obtained. The inner wall again gives equality of the same pairings; it does not supply the missing sign. The positivity of a few Gram matrices, or a finite-dimensional coefficient vector, does not close the all-orders or all-geometries argument.

Reason to preserve this candidate: it is an explicit enlargement of the test algebra that restores angular phase information discarded by |F|^2 moments, while respecting the single physical source. Reason not to call it progress toward a universal theorem: no source-separating inequality has yet been obtained from it.

