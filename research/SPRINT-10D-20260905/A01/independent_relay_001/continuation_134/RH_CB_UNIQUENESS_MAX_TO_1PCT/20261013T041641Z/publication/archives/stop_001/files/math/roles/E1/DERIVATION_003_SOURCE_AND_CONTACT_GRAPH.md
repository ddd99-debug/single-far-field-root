# E1: finite actual component sources and the contact graph that still survives

AUTHOR_RESEARCH. Same J-U001 and hypotheses as the full statement below.
Dependencies precede uses; no independent acceptance is claimed.

## 1. Paid local input and comparison boundary

M003_COMPONENT_ATTACK_002.md independently establishes the H01 restriction
and energy for every component C of O_j=G_j\cl(E), a direct E entrance,
and disjoint closures for distinct components with the SAME j. Its only
nontrivial geometric input is the exact C044 exposed-contact theorem.

The complete imported local statement is this: for two smooth one-sided
bounded obstacles with connected individual exteriors, actual zero-Dirichlet
fields with the same fixed coefficient-one plane and identical complete
complex far fields, every point of Γ_1∩Γ_2∩∂E is either locally same-side
coincidence with its fluid half-chart in E, or transverse; opposite-normal
exposed contact is impossible. The coincident subset is a union of entire
connected original boundary components. The transverse subset T is a
compact smooth one-manifold without boundary, a finite union of circles,
and the angle on each circle is constant and a rational multiple of π.
No assertion concerns hidden intersections.

Its complete proof, read in C044 P, includes the shifted-center harmonic
frequency argument giving finite boundary vanishing, the smooth integral
of the vertical derivative between two tangent graphs, flatness on an
accumulating OPEN set, both accessible common-fluid signs, and the clopen
boundary-component argument. This proves the input without any historical
verdict. Provenance: corpus blob 831bee1f680f6df2bf2d386431c005463ff28244,
C044 phase033/native_phase_033/P.md, first carrying portion. For distinct
CB materials the coincident exposed alternative is empty: its clopen set
fills each connected Γ_j, and the common inward side gives D_1=D_2.

Complete source-scope comparison now read: C016 M94, corpus blob
98578d8977a6a1b748f790bab781531d7ad2a4ce, definitions and FULL Lemmas 1–2
(lines 1–120). Lemma 2 already gives every connected component of
G_j\cl(E) two independent H01 eigenfunctions. The complete old proof uses
compact amplitude truncations, not smoothness of the filled region. The
old normalization is FF1; here F_FF4=4πF_FF1. Equality and H01 assertions
are unaffected; no FF1 numerical source constant is imported.

C009 spectral packet statement was read in full; proof sections 1–2 and
the exact physical mismatch restriction in section 5 were read. Its full
volume/count packet and Faber–Krahn dependency were NOT imported. M003
finite-component compactness is therefore old-mechanism reuse, not a new
uniqueness range. C044's T=empty shell calculation alone has smaller scope
than these general filled regions. C084's connected-material recombination
has only the two original choices; it supplies no third CB material.

## 2. Filled components are Lipschitz and finitely separated

The local proof in M003_COMPONENT_ATTACK_002 gives more than connectedness.
At every boundary point of O_j its local form, under a smooth coordinate
map, is either a half-space or the quadrant {a>0,b<0}. The only quadrant
edges lie on the finite exposed transverse set T. Interior/buried contacts
with the other wall disappear from this domain boundary: away from ∂E,
O_j is the entire own-fluid side. Exposed own-wall points away from the
other wall have no O_j nearby and are not boundary points of O_j.

A planar quadrant times a line is a Lipschitz domain (rotate the two
coordinates to write its boundary as the graph of an absolute-value
function). Smooth coordinate maps preserve this local Lipschitz property.
Thus every component C_{j,a} is a bounded Lipschitz domain, possibly with
nontrivial topology, with smooth faces meeting only at transverse edges.
This regularity is DEDUCED from the actual contact theorem, not assumed
for arbitrary smooth intersecting obstacles.

Each of these local neighborhoods meets just one component of O_j. A
finite subcover of compact cl(O_j) gives finitely many components without
assuming the number of hidden or discrepancy cells. Same-j closures are
disjoint by the local connectedness argument; finitely many disjoint
compact closures have strictly positive mutual distances. These are
pair-dependent qualitative distances, not any uniform stability bound.

This is the substantive contact-geometric addition to M003's general
spectral finiteness. The latter does not on its own exclude touching
closures; the former does, but ONLY within one own-fluid domain.

## 3. Exact complete source of each filled component

Write C=C_{j,a} and w_{j,a}=U_j on C, zero off C. By the paid H01 entrance,
w_{j,a} is a compact H1 function. Up to the transverse edge curves, its
boundary consists of two sorts of full faces:

    A_{j,a}=∂C∩Γ_j away from T,
    B_{j,a}=∂C∩Γ_{3-j}∩G_j.

B_{j,a} is exposed: it lies in ∂E and is the other material's E-facing
wall. It is nonempty by the direct-entrance proof. A_{j,a} may include
buried contacts or common patches; the density there is the individual
actual q_j. It is not replaced by a relative density from another field.
On A_{j,a}, the outward normal of C is -ν_j. On B_{j,a}, it is ν_{3-j}.
The actual two-sided U_j collar on B_{j,a} gives
∂_{ν_{3-j}}U_j=q_{3-j}, using equality ONLY on E.

Green's identity on the bounded Lipschitz C, with its zero whole trace,
therefore gives the complete distributional identity

    (Δ+k²)w_{j,a}
       = q_j dS|A_{j,a} - q_{3-j} dS|B_{j,a}.              (3.1)

The minus sign for a compact interior zero extension is
-∂_{n_C}U_j. Edge curves have surface measure zero and contribute no
additional line source: w has no value jump, is H1, and each face gradient
has the actual bounded own-boundary limit. Equivalently remove thin edge
neighborhoods before Green's identity; their extra surface integrals tend
to zero. At T both tangent-plane zero traces in fact give ∇U_j=0 by
linear independence of the wall normals. No division by q_j is used.

For every ENTIRE Helmholtz test h,

    ∫A_{j,a} h q_j dS = ∫B_{j,a} h q_{3-j} dS.           (3.2)

Proof: pair (3.1) against a smooth cutoff times h equal to h near supp(w);
move Δ+k² to h there. Each side retains its entire actual wall-face density.
For h=exp(-ikθ·x), this is an all-angle identity, not new incident data.
It is necessary source matching on a finite collection of actual regions,
not a contradiction. The source is nonzero, for otherwise the compact
nonzero w would be globally homogeneous and zero by unique continuation.

Summing all components leaves the original relative source intact:

    V = Σ_a w_{1,a} - Σ_b w_{2,b},
    (Δ+k²)V = q_1 δΓ_1 - q_2 δΓ_2.

The first identity holds a.e. by decomposing each own fluid into E and O_j;
the omitted boundary lies in the original smooth walls and is null. In
hidden common fluid it reads U_1-U_2, with both fields retained. The
outgoing tail cancels only in this relative expression; each original
field still satisfies the full inhomogeneous plane-wave outer condition.

## 4. A connected finite contact graph, with an honest meaning of its edges

In the crossing case T≠empty, make vertices the finitely many C_{1,a} and
C_{2,b}. Join a first-color and second-color vertex exactly when their
closures intersect. There are no same-color edges, by section 2. This
finite bipartite graph is connected.

Here is a proof using ORIGINAL boundary connectedness, rather than
connected support ⇒ connected interior. Let

    L = union_{j,a} cl(C_{j,a}).

Every point of Γ_1∪Γ_2 lies in L. At an exposed free point of Γ_j,
the D_j side belongs to O_{3-j}, giving membership in its closure. At
an exposed intersection T both own-fluid quadrants give membership. At
a nonexposed own-wall point, a small own-fluid half-chart is in O_j,
again giving membership. Exposed coincident points do not occur for a
distinct CB pair. These cases exhaust both whole walls.

Γ_1∪Γ_2 is connected because both Γ_j are connected and T is nonempty.
Every cl(C_{j,a}) is connected and meets that connected base, for example
at its direct entrance. Consequently L is connected. If the finite graph
were disconnected, its two groups would have compact, disjoint, positively
separated unions, disconnecting L. Contradiction. No property of int(supp V)
was asserted or needed.

Crucially, an edge is NOT an open common-fluid overlap. Every point of T
already creates an edge: locally

    O_1={a>0,b<0},   O_2={a<0,b>0},

whose closures meet on the intersection axis even though there is NO
hidden common fluid in that chart. Additional edges can meet in hidden
fluid or at buried tangencies / opposite-side common walls. These are
different source interfaces and cannot all be assigned U_1=U_2.

Minimal local PDE test of the false implication: put
u(x,y,z)=sin(kx/√2)sin(ky/√2), so (Δ+k²)u=0, with zero walls x=0 and y=0.
Use the local half-spaces G_1={x>0}, G_2={y>0} and equal fields u on their
common quadrant. The local relative zero extension is u on {x>0,y<0},
-u on {x<0,y>0}, and zero on the other two quadrants. Its two support
pieces touch along the z-axis while their interiors are disconnected.
The normal angle π/2 satisfies the local contact restriction. This is
only a local logical test of contact ⇒ overlap; these unbounded walls
and standing field are NOT the original fixed-plane scattering pair.
It neither disproves uniqueness nor opens a construction route.

## 5. Hidden fluid: actual adjacency and separation from E

Let H be any bounded component of G_1∩G_2. It lies inside one component
of O_1 and one of O_2, since it is connected and disjoint from cl(E).
It has a free boundary patch on EACH original wall. To see this for Γ_2,
join a point of H to E inside G_1. Its first exit from H is in G_1∩Γ_2;
a small wall chart has its G_2 side in H and its other side in D_2.
Exchanging the indices gives a Γ_1 patch. The path may be chosen
transverse to the fixed other wall to ensure a finite crossing itinerary;
this perturbs no obstacle or physical field.

Connected Γ_j also forces any connected free-wall patch component facing
H to accumulate on Γ_{3-j}. The common-fluid side label is locally
constant on Γ_j\Γ_{3-j}. If such a component had no boundary in Γ_j,
it would be all of connected Γ_j. This is impossible because the hidden
cell forces a discrepancy on the other side, and the last-exit lemma in
FIRST_DERIVATION_001 supplies a nonempty E-facing patch of Γ_j. Thus its
relative boundary is nonempty and lies on the other wall. These are
actual whole-wall adjacency constraints stronger than saying a compact
support happens to be connected.

Moreover let H_all be the union of all bounded common-fluid components.
For a fixed actual pair, cl(H_all) has positive distance from ∂E whenever
H_all is nonempty. At an exposed free wall point the local common-fluid
half-chart is wholly E; at T the local common quadrant is wholly E;
at an exposed coincident patch the common half-chart is wholly E (the
last case only matters if distinct CB is dropped). The exact contact
theorem excludes all other exposed cases. These neighborhoods contain
no H_all. Compactness of ∂E and boundedness of H_all give disjoint compact
sets ∂E and cl(H_all), hence positive distance. This is no uniform lower
bound, no estimate for propagation, and no proof that H_all is empty.

## 6. Complete case coverage without changing the original pair

For completeness, C044's full T=empty result specializes to CB as follows.
Its outer solids are complete connected components of one original
material. Since each material is connected, there can be at most two.
The old physical empty-intersection exclusion, proved there by entire
outgoing gluing and the nowhere-zero original p, gives D_1∩D_2≠empty.
Thus both originals belong to the SAME outer solid. If distinct, the
other original is compactly contained in that one. No hybrid or CB
regrouping is needed: after relabeling cl(D_1)⊂D_2.

Therefore every actual CB pair has exactly these possibilities: equality;
strict original nesting N; or X with nonempty exposed transverse T.
Contact-only nonnested cases and proper touching inclusions are excluded
by the complete carried proof. In X, however, all hidden contacts,
coincidences, arbitrary internal cells and hidden unequal fields REMAIN.
The label X must include them. Proving only a finite collection of exposed
circle formulas does not discharge that full X case.

## 7. Main scoped statement and first open arrow

Under the complete fixed original-p CB same-data hypotheses of
FIRST_DERIVATION_001, assume D_1≠D_2 and retain the exact C044 proof input.
Then the ORIGINAL pair is either strictly nested or has exposed transverse
circles. Its filled own-fluid regions O_j have finitely many bounded
Lipschitz components with disjoint same-j closures, each with a nonempty
direct exposed Cauchy entrance and the complete source identity (3.1).
In X their closure-contact graph is finite, connected and bipartite;
its edges need not be common-fluid overlaps. Every hidden common-fluid
component has free faces on both original walls, and the union of hidden
fluid is separated from ∂E by a positive pair-dependent distance.

This is an author-derived structural refinement and exact scope audit,
not a fresh verified theorem or an incompatibility with a distinct pair.
The qualitative N/X reduction and filled spectral entrance are reuse;
the same-j local separation, finite source partition, direct entrances,
and precise contact-graph limitation were worked through here. Novelty
beyond the exact read scope is UNKNOWN.

First open arrow: derive a NONAUTOMATIC compatibility obstruction for
the two actual component-source systems at hidden overlaps and closure
contacts. Connectedness of the finite contact graph cannot supply equality
on its edges; the local transverse model explicitly defeats that shortcut.
No theorem on arbitrary freely selected eigenfields answers this arrow.

Reproduction: inspect the exact C044 local proof, then the five boundary
chart cases in M003_COMPONENT_ATTACK_002, Green's identity with both printed
normal signs, and the graph proof above. No numerical or computational
claim, physical construction, formalization, or verifier call is made.

Verdict: CHECKPOINT.
