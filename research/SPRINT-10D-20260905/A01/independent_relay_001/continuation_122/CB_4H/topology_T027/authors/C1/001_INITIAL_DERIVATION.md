# C122 C1 — independent initial derivation, version 001

Recorded 2026-10-07T02:40Z (minute precision). AUTHOR only; requested gpt-6-astra/max, backend UNKNOWN; no descendants. RH_MODE=RETHLAS_ONLY. Scope: the exact C122 original coefficient-one plane wave and arbitrary legal CB pair. No peer output read before this note.

## Actual physical objects

Fix k>0, d in S^2, p=exp(ik d.x). For j=1,2, D_j is bounded smooth connected material, with connected entire boundary and connected G_j=R^3\cl(D_j). U_j=p+s_j solves (Delta+k^2)U_j=0 in its own G_j, zero on its entire wall; s_j alone is outgoing. Assume identical full complex far fields. Let O be the unbounded component of G_1 intersect G_2. Rellich and unique continuation give U_1=U_2=:U on O, not on the bounded common-fluid components H_a.

## First nonautomatic test: retain hidden components in the comparison pockets

Define the open interior of the complement of cl(O) as K. It contains both solids and any hidden fluid. For j=1,2 define Omega_j=G_j intersect K. It may have many connected components; it consists of opponent-material cells together with hidden common-fluid cells and their fluid interfaces. No U_j is evaluated in D_j.

At a regular exposed boundary point of K which belongs to the other material wall and lies in G_j, U_j has zero trace: its O-side value agrees with the other total field and that field has zero wall trace. At points belonging to its own material wall, the zero trace is physical. Thus on a sufficiently regular comparison component Q of Omega_j, U_j|Q is a Dirichlet k^2-eigenfunction. It is not assumed real or a simple eigenfunction. This conclusion requires an honest trace/exhaustion argument for pathological contacts; no global regularity of K is assumed yet.

The hidden cell H_a occurs in BOTH Omega_1 and Omega_2 with generally DIFFERENT fields U_1 and U_2. It cannot be discarded or replaced by a common field. This is the first geometry bookkeeping invariant.

## Whole-space distribution identity

Let E_j be U_j on G_j and zero in D_j. Smooth own walls and zero traces give E_j locally H^1. With nu_j the material-outward normal and phi_j=partial_nu_j U_j on the fluid side,

    (Delta+k^2)E_j = phi_j delta_(partial D_j).

Therefore W=E_1-E_2 is compactly supported, locally H^1, and

    (Delta+k^2)W = phi_1 delta_(partial D_1) - phi_2 delta_(partial D_2).

The densities are the actual original-p densities, not a freely selected annihilator. This identity is exact but alone supplies no new rigidity: its far-field cancellation is already implied by the hypothesis.

## Active possible arrow and immediate gap

Investigate whether connected whole walls force propagation of a single real phase through the spectral pockets, including their shared hidden cells, strongly enough to conflict with the incident plane wave. Two obstacles must be tested rather than assumed: eigenspace multiplicity permits independent real and imaginary eigenfunctions; and a connected physical wall need not give a connected exposed-wall set. No phase propagation or uniqueness conclusion is claimed.

## Dependencies, evidence, reproducibility

FULL: data/c018_topology/T027/refs/USER_TASK.md; USER_AUTHORIZATION.md; BOUNDARY_C122.json; results/c018_topology/T027/OBJECT_AND_SCOPE.md. Local skills read FULL: obtain-immediate-conclusions, construct-counterexamples, search-math-results. Known denied memory/theorem-search/fresh endpoints are not retried. This file is an authorized ordinary local record, not MCP memory.

Reproduce the distribution sign in a local flattened half-space: Delta(x_+)=delta_0. Reproduce exposed-wall zero traces by continuity from O, using only the field defined on that side. The pocket eigenfunction claim is currently scoped to regular components; arbitrary-contact extension is an open obligation. Public queries so far: zero. No numerical or symbolic execution performed. No verification submitted.
