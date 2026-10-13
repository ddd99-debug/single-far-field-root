# Finite labelled incidence, complete walls, and the first missing implication

AUTHOR/hostile derivation; same J-U001 hypothetical distinct actual CB
pair as FIRST_DERIVATION_001. This is a structural conditional result,
not an original-p uniqueness proof. E2 has seen E1 and is not a cold reviewer.

## 1. Precise object; no surrogate domains

The incident field is p(x)=exp(ik d·x), k>0, d∈S², with coefficient one.
Actual fields U_j=p+s_j satisfy (Δ+k²)U_j=0 in the connected own
G_j=R³\cl(D_j), U_j=0 on the WHOLE connected Γ_j, and

    s_j(rω)=exp(ikr)F_j(ω)/(4πr)+O(r^-2),  F_1=F_2 on all S².

D_j are bounded nonempty pathconnected smooth one-sided materials. Handles
are allowed. The field equality initially holds only in the unbounded
common-fluid component E. Define O_j=G_j\cl(E), its nonempty connected
components C_(j,a), and K_(j,a)=cl(C_(j,a)). By the independent reconstruction
in CONTACT_AND_ORDER_RECONSTRUCTION_002, each colour j has finitely many
pairwise disjoint compact K's, at positive pairwise distances. Each C has
a direct open entrance from E through the opponent original wall.

There is no assumption that either colour is nonempty. In the strictly
nested branch the outer-obstacle colour is empty. No component is replaced
by a ball, independent resonator, smoothed domain or new obstacle.

## 2. Finite graph and exact set labels

Let V be the finite set of all (j,a). Make a bipartite undirected graph
with edge a--b exactly when

    I_ab=K_(1,a)∩K_(2,b) ≠ ∅.

Attach the actual entire I_ab as a label, with its three disjoint subsets

    H_ab=C_(1,a)∩C_(2,b),
    X_ab=I_ab∩∂E,
    B_ab=I_ab\(H_ab∪∂E).

H_ab is open hidden common fluid. X_ab is exposed closure contact.
B_ab includes ALL buried wall/closure contacts, including contacts on one
wall only, on both walls, transverse or tangent, and all coincidences.
The sets are labels, not assertions that every label has finitely many
connected components or a finite smooth stratification. Retain U_1 and
U_2 as two fields on H_ab; no edge identifies them.

For each vertex also retain K, its true field U_j|C, its own-wall portion
K∩Γ_j, and its complete entrance set

    A_(j,a)=∂C_(j,a)∩G_j.

Every point of A_(j,a) lies on Γ_(3-j)∩∂E and has a true U_j two-sided
collar, with U_j=0 and ∂_(ν_(3-j))U_j=q_(3-j) on the patch. Conversely
every point of G_j∩∂E has such an opponent-material half-chart and belongs
to exactly one A_(j,a). Consequently the exact own fluid is reconstructed
as the SET

    G_j=E ∪ (⋃_a C_(j,a)) ∪ (⋃_a A_(j,a)).

This union is G_j itself, so its openness is not inferred from the graph.
Optional base vertex E has an entrance edge to every (j,a), labelled
A_(j,a); its resulting star connections do not equate the two colours
away from E. The graph in section 3 below excludes this artificial base
vertex, to avoid making connectedness tautological.

Retain Γ_j as a whole connected oriented surface, ν_j as material-outward
normal, and its ENTIRE actual q_j. This is necessary data, not recoverable
from abstract adjacency. Nothing here says the K's are CB materials.

## 3. Exactly what graph connectedness means

For any finite family of compact connected K's, the connected components
of its intersection graph correspond precisely to connected components of
their union K*. A graph-connected collection has connected union by adding
sets through nonempty intersections along graph paths. Distinct graph
components give disjoint finite compact unions, so they are separated by
a positive distance. This proves both directions without using an interior.

For the present DISTINCT CB pair one can in fact prove that this graph
is connected, rather than assuming connected support:

**Whole-wall coverage.** Every point of Γ1∪Γ2 belongs to K*. At a buried
point of Γ_j, a small own-fluid half-chart misses cl(E) and lies in O_j,
so the point lies in some K_(j,a). At an exposed point on only Γ_j, the
other field has a true-fluid chart whose D_j half lies in O_(3-j), giving
membership in that colour. An exposed intersection has nonparallel
normals by the complete contact theorem and distinct CB whole-boundary
connectedness; the two strict off-diagonal quadrants give both memberships.
These cover all points, including arbitrary buried contacts.

If the exposed transverse set T is nonempty, Γ1∩Γ2 is nonempty. Since
both whole Γ_j are connected, Γ1∪Γ2 is a connected subset of K*. It is
therefore in one graph-component union. Every K_(j,a) meets Γ_(3-j)
at its nonempty direct entrance, so every vertex belongs to that SAME
graph component. This gives graph connectedness from actual walls and
entrances, not from supp(V) or a guessed connected interior.

If T is empty, the exact C044 union/recombination theorem (FULL S/P read)
specializes as follows. Its disjoint outer clusters are complete original
material components. Each present D_j has just one component. Two disjoint
clusters would force D1∩D2 empty; C044's actual gluing and the nonzero
plane-wall contradiction exclude this. A common cluster would make the
two obstacles identical. Thus for a distinct CB pair there is just one
outer cluster and the other original material lies strictly inside it:
cl(D_inner)⊂D_outer. This conclusion uses the original materials, not a
multi-component replacement asserted to remain CB.

Then E=G_outer, O_outer=∅ and O_inner=D_outer\cl(D_inner). This shell is
connected: join two of its points by a path in the connected D_outer,
make the path transverse to the inner smooth wall with finitely many
crossings, and replace its portions through D_inner by paths in the
connected exterior collar of Γ_inner. That collar is wholly inside
D_outer because the nesting is strict. Hence the incidence graph has
one vertex. No shell spectral simplicity or nonresonance is used.

At every exposed transverse point, the local coordinates give exactly

    C_1 locally: a>0,b<0;  C_2 locally: a<0,b>0.

Their closures meet along a=b=0, but their local interiors and actual
fluid domains do not overlap there. Each transverse circle is assigned to
one vertex pair: the pair is locally constant along the circle by the
quadrant charts, and a connected circle cannot change a finite locally
constant label. Thus X_ab retains whole exposed circles, not selected
sample points. Buried B_ab labels remain unrestricted by this argument.

## 4. Complete source bookkeeping on the finite vertices

For Φ_k(x,y)=exp(ik|x-y|)/(4π|x-y|), (Δ+k²)Φ_k=-δ, retain
q_j=∂_(ν_j)U_j on all Γ_j. Mathematical zero extension gives

    (Δ+k²)ũ_j=q_j δ_(Γ_j),
    (Δ+k²)(ũ_1-ũ_2)=q_1 δ_(Γ1)-q_2 δ_(Γ2).

There is an exact compatible component representation. Define
w_(j,a)=1_(C_(j,a))U_j, extended by zero elsewhere. To justify it without
assuming regular intersecting boundaries, first note that ũ_j is locally
Lipschitz across its own smooth zero wall. It vanishes on ∂O_j: there
one uses its own trace on Γ_j and its E-limit trace on the opponent wall
inside G_j. As ∂C⊂∂O_j, |U_j(x)|≤L dist(x,∂C) in each bounded C.
Distance cutoffs η_ε, zero for dist≤ε, one for dist≥2ε, with
|∇η_ε|≤2/ε give η_ε U_j→U_j in H¹(C). The cutoff derivative error is
bounded by 4L on the interior strip dist<2ε, whose volume tends to zero;
other errors follow from H¹ integrability. Interior mollification proves
U_j|C∈H¹_0(C). Thus each w is a legitimate compact H¹ zero extension.

The representation is exact almost everywhere, hence as H¹ functions:

    V=ũ_1-ũ_2=Σ_a w_(1,a)-Σ_b w_(2,b),
    q_1δ_(Γ1)-q_2δ_(Γ2)
       =Σ_a(Δ+k²)w_(1,a)-Σ_b(Δ+k²)w_(2,b).

In E the original fields cancel. Outside cl(E), each true fluid point
belongs to exactly its own colour's component. On interfaces traces are
zero; the smooth original walls have measure zero. Hence there is no
missing region or extra incident term in these identities.

Each component restriction solves its actual Helmholtz equation and gives
∫_C|∇U_j|²=k²∫_C|U_j|². All eigenspaces and multiplicities remain; no
mode is selected. Entire Helmholtz test functions ψ satisfy
⟨(Δ+k²)w_(j,a),ψ⟩=0 by a cutoff equal one near compact support. These
are necessary identities, not a new sign obstruction. The individual
q_j are never erased by that zero pairing.

The sum may cancel on some hidden regions, so K* is not asserted equal
to supp(V). The connectedness proof used full wall coverage and direct
entrances instead. It did not assume connected supp(V), and it did not
deduce connected interior from a closed connected set.

## 5. Minimal logical countertests; no physical counterexample search

**Rejected inference 1:** a contact edge supplies an open fluid passage.
The actual transverse normal form just displayed already contradicts
that interpretation locally: off-diagonal open quadrants are disjoint,
while their closures have the same longitudinal axis. It is not legal
to propagate U1 into U2 through that axis by open-set unique continuation.

**Rejected inference 2:** a finite graph of individually connected smooth
regions implies finitely many hidden-fluid components. This does not
follow as a general geometric lemma. A local test is the two connected
half-charts A={z>0} and B={z<h(t)}, with
h(t)=exp(-1/t²)sin(1/t) for t>0 and h(t)=0 for t≤0, independent of the
second tangential coordinate. Within a fixed small product chart each
half-chart is connected and smooth; their intersection 0<z<h(t) has
infinitely many components, separated by intervals where h≤0. There
is one vertex of each colour. Smoothness at 0 follows since every
derivative is bounded by a polynomial in 1/t times exp(-1/t²), tending
to zero. This is solely a test of the proposed topology implication;
no actual U_j, same-data pair, global CB object or physical example is
constructed or claimed. Extra physical restrictions on buried contacts
would have to be proved before ruling out such behaviour there.

**Rejected inference 3:** same original incoming plane makes a cross-field
edge compatible. The given equality is in E only. H_ab can be hidden
fluid, B_ab can be mere contact, and X_ab is a wedge edge. None provides
the missing equality of Cauchy data on a new open overlap. Each field is
still its own unique continuation from E through its own connected G_j.

Thus a finite faithful SET-LABELLED incidence record is available; a
finite cell decomposition, finite-dimensional physical response system,
CB-preserving hybrid rule, or common field over the union is not obtained.
This distinction persists even though the closed-union graph is connected.

## 6. First unproved global arrow and exact next input

The first unsupported step in turning this incidence result into a
global PDE mechanism is:

    connected full labelled incidence with actual E entrances
        ⇒ source-preserving compatibility of U1 and U2 on hidden overlap
           branches and across the requisite buried interfaces.

For an open H_ab branch, compatibility at minimum requires equality of
the two actual Cauchy datasets on a genuine hypersurface inside that
branch, or another rigorous continuation theorem with its full domain
and path hypotheses checked. Mere shared closure and original p do not
give it. For a closure-only edge, one must identify a legal true-fluid
neighborhood or explain why no crossing is needed; no field may be
evaluated inside its own solid. This is the one first open arrow of the
graph-based continuation route.

Even obtaining that arrow would not by itself exclude the one-vertex
strictly nested shell case: its full two-wall actual-field problem and
original source constraints remain. N/X/CB/SC uniqueness all remain OPEN.
No finite count or connected graph is being offered as uniqueness.

Next input for a continuation of this route: an explicit actual-source
or continuation claim supplying the displayed compatibility, with its
precise hidden branch, two datasets and domain hypotheses. No new
per-lemma user prompt is required. Without such a claim, revisiting
component counting is not mathematical progress.

Reproduce using the exact five local charts, all-wall coverage, first
exit entrances, the finite compact-set graph argument and the two signed
zero-extension identities. FRESH_NOT_SUBMITTED; NOT_FORMALIZED.
Terminal verdict: CHECKPOINT.
