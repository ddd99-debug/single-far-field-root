# Proposed one-place geometry clarification for M55 C--D

This is a proposed correction to a future complete version. The submitted
M55 statement and proof remain unchanged. It was identified by independent
scope review, not reported as a native verifier verdict.

Insert immediately before C, and make the same convention explicit at
the corresponding general kernel and Cauchy lemmas in the complete proof:

> In C and D, D_b is nonempty, its boundary is smooth, and the shell
> A=D_b\overline{D_a} is a nonempty connected open set. Both obstacles
> retain the specified connected individual exteriors, and
> overline{D_a} is contained in D_b. The inner obstacle may be empty if
> that case belongs to the original admissible class; its boundary
> condition is then vacuous and its scattering solution is the incident
> field. No nonemptiness convention is imposed on the original Goal.
> These conditions are automatic for every radial family in A and B.

Then replace D's opening with:

> For the nonempty outer obstacle and nonempty connected shell geometry
> just specified in C, let W ...

The rest of C and D, including the singleton condition q=C_b p_d, need
no modification found by this audit. It is enough to make the convention
binding for all included general lemmas; it must not be presented as an
already explicit hypothesis of the preserved old bytes.

## Why the restriction matters

If D_a=D_b=empty is permitted, every entire Helmholtz incident produces
zero scattered far field for both obstacles. The putative restriction
map into the empty-shell Dirichlet eigenspace is the zero map on an
infinite-dimensional incident space, hence not injective. Likewise
Gamma=empty makes C_b identically zero. One cannot repair this by merely
observing that the actual radial application is nonempty while leaving
the general assertions unqualified.

The proposed conditions supply the nonempty open set needed by the
restriction/unique-continuation argument and the nonempty boundary patch
needed by C_b injectivity. They do not change any A/B construction or
the flat-dilation families.

## The empty-obstacle branch of the original fixed-plane problem

Fix k>0 and a real unit direction d, with coefficient-one incident
p_d(x)=exp(i k d dot x). Suppose one admissible obstacle is empty and
another admissible bounded smooth obstacle D has the same full far field.
The empty obstacle has zero scattered field and hence zero far field.
The outgoing scattered field for D therefore has zero far field. By
Rellich's lemma it vanishes outside a sufficiently large ball, and by
unique continuation in the connected exterior of D it vanishes
throughout that exterior.

If D is nonempty, boundedness and openness imply that its boundary is
nonempty. Smooth exterior boundary regularity gives the trace of the
total field as p_d on that boundary, whereas the sound-soft condition
requires that trace to be zero. This is impossible because
|p_d(x)|=1 for every real x. Thus D must also be empty. If both are
empty they are already equal.

Consequently the empty-obstacle branch creates no counterexample to the
original fixed-plane uniqueness problem. This elementary branch argument
does not justify imposing nonemptiness silently in any separate general
entire-incidence or Cauchy-map statement. In particular, general entire
incidences can have zeros on a nonempty boundary, unlike the specified
plane, so its last step is deliberately confined to the original plane.
