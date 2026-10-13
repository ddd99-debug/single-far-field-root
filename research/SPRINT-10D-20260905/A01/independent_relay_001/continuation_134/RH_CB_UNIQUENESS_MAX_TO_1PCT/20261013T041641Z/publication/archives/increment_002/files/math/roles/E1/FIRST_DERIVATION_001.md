# E1 first actual derivation: accessible discrepancy wall and finite own-fluid itineraries

AUTHOR_RESEARCH, not a cold review. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE;
run 20261013T041641Z; requested gpt-6-astra / ultra, priority; effective
backend/tier UNKNOWN. No descendants. FRESH_NOT_SUBMITTED / NOT_FORMALIZED.

## Exact object and domains

Fix k>0, d in S², p(x)=exp(ik d·x) with coefficient one. Each D_j is a
nonempty bounded open pathconnected material with smooth embedded one-sided
entire boundary Γ_j, connected Γ_j, and connected G_j=R³\cl(D_j).
U_j=p+s_j solves (Δ+k²)U_j=0 in G_j, vanishes on all Γ_j, and s_j is outgoing
with s_j(rω)=exp(ikr)F_j(ω)/(4πr)+O(r^-2). Assume F_1=F_2. E is the unbounded
component of G_1∩G_2. The supplied actual-object contract gives U_1=U_2 on E
only. Let H range over all other components of G_1∩G_2, without any finite
component assumption. ν_j points from D_j into G_j; q_j=∂_{ν_j}U_j.
No angular modes or resonance kernels are deleted. Nothing below changes p,
either material, either field, or the outgoing remainder. All paths lie in
one specified G_j; U_j is never evaluated in D_j.

## Lemma 1: every nonempty discrepancy has an exposed original wall patch

If D_2\cl(D_1) is nonempty, there is a nonempty relatively open patch
P⊂Γ_2∩G_1 whose G_2-side collar lies in E. In particular U_1=0 and
∂_{ν_2}U_1=q_2 on P, with U_1 solving Helmholtz on both sides of P locally.
The symmetric conclusion holds on exchanging indices.

Proof. Choose x in D_2∩G_1 and y outside a ball containing both materials.
The connected open set G_1 is pathconnected. Choose a smooth path from x
to y with compact image in G_1, made transverse to the fixed smooth surface
Γ_2 while preserving the endpoints and staying in G_1. This is a path
perturbation, not a perturbation of a same-data material pair. The preimage
of Γ_2 is a compact discrete subset of the path parameter interval, hence
finite. There is a last crossing z because the initial endpoint lies in
D_2 and the terminal endpoint lies in G_2. After this crossing the path
stays in G_1∩G_2 and reaches y, hence stays in E. A small ball at z lies
in G_1 and is separated by Γ_2 into two smooth half-neighborhoods. Its
G_2 half meets that final path segment, is connected, and therefore lies
in E. Shrinking gives P. Equality in this half-neighborhood and smooth
Dirichlet regularity of U_2 give the value and normal identities. U_1 is
defined across P because its entire ball lies in G_1. ∎

This is an actual-field accessibility deduction, not merely a case name.
It does not establish equality on any H. It uses connected own fluid,
not compact connected support of a zero extension. It does not require
connected Γ_2 for this particular conclusion.

## Lemma 2: all cells have finite own-fluid access chains

Fix j=1. Form a bipartite incidence graph with fluid vertices the components
of G_1∩G_2 (E and every H), material vertices the components of G_1∩D_2,
and an edge whenever a relatively open patch of Γ_2∩G_1 has the two
vertices as its local sides. Multiple edges are allowed. This graph is
connected in the finite-path sense. No bound on its number of vertices,
edges, or required path length is asserted.

Proof. Select interior points in two vertices and join them in G_1 by the
same compact transverse-path procedure. Between successive crossings the
path is in exactly one component of G_1∩G_2 or G_1∩D_2. Each crossing is an
edge by a small-ball argument. The finitely many crossings give a graph
walk. Every vertex is thus joined to E. The same proof holds for j=2. ∎

The fields on these graphs differ: the first graph carries U_1 everywhere,
whereas the second carries U_2. In particular an edge of the first graph
crosses Γ_2 through fluid for U_1 but through the material boundary for U_2.
One may continue U_1 across that edge; one may not thereby continue U_2 as
its actual physical field.

## First unsupported arrow

Finite own-fluid access of every hidden component does NOT yet imply that
U_1=U_2 there. It supplies two different continuation itineraries, one for
each actual field. A proof needs a compatibility argument identifying the
two continuations on H, with all original sources retained. Declaring
either graph to be a single common-fluid continuation domain is the first
unsupported implication in that proposed shortcut.

## Minimal logical test, reuse, and next deduction

Nested balls test Lemma 1: the outer wall is an interior nodal wall for U_1
under hypothetical same data; the smaller wall need not face E. This tests
the direction of the geometric implication only and asserts no same-data
ball pair. Disjoint balls test Lemma 2: the graph has a material vertex and
E, with a valid one-edge itinerary. Neither test constructs a physical
counterexample or matches fields.

Reuse: supplied actual-field/Rellich interface and standard smooth
regularity. New derivation in this role: finite incidence walks and a last-
crossing exposed patch without transverse obstacle intersections, finite
cell decomposition, analyticity, or CB-preserving regrouping. No global
novelty claim. Targeted historical comparison is pending.

Next deduction: use connected original walls to classify pairs with
disjoint boundaries, and determine exactly what survives at contact and
coincidence. In particular test whether connectedness of each Γ_j upgrades
finite itineraries to direct adjacency or hidden-field equality. It must
not be inferred from connected compact discrepancy support.

## Evidence and reproducibility

Read in full: input/TASK.md, run-root RUN_CONTRACT.json,
COMMON_ACTUAL_OBJECT_001.md, M001_COMPLETE_RELATIVE_STRESS.md, and local
obtain-immediate-conclusions / query-memory / construct-counterexamples
SKILL.md. The last two skills have not generated MCP requests. The current
task explicitly reports memory/search/fresh denial and forbids retries;
no such calls were made. Local append-only records are used within E1.
No numerical computation, external theorem application, verifier request,
or formal proof is claimed. Reconstruct by checking each path stays a
positive distance from the closed forbidden own material and checking
each local side against the indicated field domain.

N/X/CB/SC remain OPEN. Terminal lane verdict: CHECKPOINT.
