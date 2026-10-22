# A regular-point interface for a genuine multifield wall relation

2026-10-11 18:15 UTC. Main architectural derivation, UNVERIFIED.
This is a conditional supporting consumer, not a new X producer, accepted
fact or reassignment. Native fact/GM searches preceded the derivation.
Old MAIN16 and the fixed623 propagation audit remain the source of the
TWO-field finite-boundary-order propagation argument. The elementary
regular-point argument below does not replace their critical-point proof.

## The exact local question

The missing-character relation may involve m actual rotated fields with
m different complete own zero walls. It is not automatically a scalar
two-field relation. Can a quantitative real rank of their conormal data
at a common wall point stop those walls from beginning to separate?

Use a common graph chart with material below z=f_j(s), f_j(0)=0 and
Df_j(0)=0. Let u_j be complex C1 functions up to their own closed upper
half-chart, zero on their own graph. Assume the ACTUAL field relation

    C (u_1,...,u_m)^T = 0

on the common upper epigraph z>max_j f_j(s), with C a fixed complex
matrix. A common-fluid component must really contain this epigraph;
no passage through material or to a different component is inferred.
At the common point put a_j=partial_z u_j(0). The relation gives C a=0.

A sufficient local condition is the real-linear kernel equality

    ker_R [v -> C diag(a_1,...,a_m) v] = R (1,...,1).        (R)

This is a NEW HYPOTHESIS to be obtained from actual fields, not something
implied by omitted characters, generic rank in open fluid, or CB topology.

## Why this rank would close a regular contact point

Let F(s)=max_j f_j(s), g_j(s)=F(s)-f_j(s). Then g_j>=0 and min_j g_j=0.
By vertical integration entirely in each field's own closed exterior,

    u_j(s,F(s))=g_j(s) D_j(s),
    D_j(s)=integral_0^1 partial_z u_j(s,f_j(s)+t g_j(s))dt.

At g_j=0 the same integral is simply its own boundary derivative. The
one-sided C1 regularity gives D_j(s)->a_j as s->0. Continuity of the
actual relation to the upper graph therefore yields

    C diag(D_j(s)) g(s)=0.                                  (1)

The compact set {v in R^m: v_j>=0, min v_j=0, |v|=1} does not meet
R(1,...,1). Under(R), |C diag(a)v| has a positive minimum on this set.
The same strictly positive bound, reduced by a fixed factor, holds with
D(s) replacing a for all sufficiently small s. Equation(1) then forces
g(s)=0. Thus every f_j agrees in a neighborhood of the common point.

This proof takes norms only after the full complex field relation. It
does not infer positivity for individual fields or discard signed terms.
It also does not need Helmholtz analyticity for this strictly regular
local step. Condition(R) itself excludes any a_j=0 when m>=2.

## Three fields and the two signed character components

For C=(1,1,1) and a_0+a_1+a_2=0, condition(R) is exactly real rank two
of the three complex vectors a_j: their conormal triangle is not collinear.
For omega=exp(2pi i/3), writing

    a_j=A omega^j+B omega^(-j), j=0,1,2,

gives by direct multiplication

    Im(conj(a_0) a_1)=(sqrt(3)/2)(|A|^2-|B|^2).

Hence |A|!=|B| is sufficient in this PARTICULAR trace configuration.
Both signs must remain. Dropping B would manufacture the desired rank.
This is finite-dimensional algebra on actual traces if such traces have
been produced; it does not assume any new periodic origin or physical mode.
It is not inferred from leading jet rank at just one transverse order.

## Global consumer and unpaid transfer

For a genuine multifield relation on one common-fluid component, a common
own-wall patch can be continued across a limiting point satisfying(R).
If(R) were known at EVERY point in the closure of that patch, the standard
open-and-closed connected-boundary argument could continue the common wall.
No such global rank hypothesis is available here. At a rank-degenerate or
zero-conormal point this argument stops; MAIN16's scalar finite-order proof
does not automatically generalize to a sum of m fields. A dense set of good
points alone is insufficient to cross the remaining closed set.

The actual outer-trace rank issue of C054/ccec is separate: generic rank
of a source map at open fluid points does not establish(R) for a fixed
family of rotated physical conormal traces on the entire wall. Likewise,
the full-column estimate sought by X does not by itself produce this rank.

This note identifies a possible additional consumer and its exact unpaid
rank transfer, while preserving the old scalar-character/common-axis
consumer and its axial +1 residual. It proves no general propagation of a
missing character, no original-pair exclusion, and no N/X/CB/SC uniqueness.
