# Finiteness at bounded boundary-component count

RH_MODE = RETHLAS_ONLY. Model: gpt-6-astra / ultra.
Role: bounded helper deriving and independently checking the root's new
combinatorial consequence. No verifier was called and no parent file was edited.

# Hypotheses and exact dependency boundary

Fix the original k>0 and d∈S² and coefficient-one incident wave exp(ikx·d).
Fix an admissible reference obstacle D0, and let F be the family of all
admissible obstacles with its full complex physical far field at this same
k,d. Every member is bounded, one-sided C-infinity, sound-soft on its entire
boundary, with connected exterior and outgoing scattered field. Neither the
obstacle nor its boundary is assumed connected.

For D,H∈F, write G_D=R³\\closure(D), and E(D,H) for the unbounded component
of G_D∩G_H. The following two complete local proof artifacts are dependencies:

**Dependency FE.** The reviewed complete candidate
results/relay001/main/continuation_005/finite_envelopes_v1/blueprint.md,
SHA-256 36aceebf04bad536fcfb4547a0f67b726a512ca1352f9dedb0ba02e7cf35b588,
proves that there are finite integers

    N=2^M,  h=M+1,

uniform over the reference choice D∈F, such that:

- at most N distinct sets E(D,H) occur as H varies over F;
- every strictly ordered inclusion chain in F has at most h members.

Here M is the finite cube eigenvalue count stated in that artifact. Only those
two consequences, not its finite generating envelope, are needed below.
The companion statement hash is
957a2d0c7a61a029bf7c0cf8542e92ae5403085e2524f64ed67495192559b624.

**Dependency CP.** The complete staged proof at
data/relay001/main.refs/continuation005/global_reduction_full_proof.md,
lem:component_propagation together with lem:physical_tangency, proves:
if two members of F share an exposed open same-side boundary germ, then the
connected boundary component through that germ is an entire common connected
boundary component of both. Exposure means closure incidence with their
unbounded common exterior. The source contains the finite-order/SUCP proof
and exact imported theorem assumptions; no further CP hypothesis is added here.

Dependency FE was independently reconstructed in FINITE_ENVELOPES_REVIEW.md.
That bounded review is not a native proof-verifier response. This derivation
must be combined with the complete dependencies for any fresh service
verification. No external paper theorem from a new search is used.

For m≥0 let F_m be the members of F having at most m connected components
of their entire boundary.

# lemma lem:boundary_determines_connected_exterior_obstacle

## statement

Two bounded one-sided regular-open obstacles with connected exteriors and the
same complete boundary are equal.

## proof

Let Σ be their common boundary. A connected exterior G is contained in the
complement R³\\Σ and contains the outside of a sufficiently large ball.
Therefore it lies in the unbounded connected component X of R³\\Σ.

Conversely, G is relatively open and relatively closed in X: openness is
immediate; every boundary point of G is in Σ and hence outside X, proving
relative closedness. The nonempty subset G of connected X therefore equals X.
Thus both exteriors agree. For a bounded one-sided smooth obstacle A,
regular openness and the absence of a boundary slit give
A=R³\\closure(G_A). Hence the obstacles agree. ∎

## observation

If a subfamily of F_m has m prescribed distinct entire common boundary
components, its members all have exactly the same full boundary, namely the
union of those m components. It therefore has at most one member. For m=0,
the only possible bounded open set with no boundary is the empty set, if
the original convention allows it; there is still at most one member.

# lemma lem:one_envelope_adds_a_new_common_component

## statement

Let A⊂F_m be a nonempty subfamily for which j distinct connected boundary
components Γ1,...,Γj are common to every member, where 0≤j<m.
Choose D∈A and let B⊂A be a nonempty cell on which E(D,H) has one fixed
value E≠G_D.

Then there is a connected boundary component Γ_{j+1}, distinct from all the
previous Γ_i, that is an entire common component of every member of B.

## proof

The set G_D is connected and E is a nonempty proper open subset of it.
Thus the relative boundary ∂_{G_D}E is nonempty: otherwise E would be a
nonempty proper relatively open-and-closed subset of G_D. Choose q in that
relative boundary. In particular q∈G_D.

For each H∈B, we have q∈∂H. Indeed, if q∈G_H, a small connected ball in
G_D∩G_H meeting E would put q inside E. If q∈H, its open neighborhood in H
would prevent q from being a limit of E. These are the only alternatives
to q∈∂H.

Take a one-sided boundary coordinate box for H at q, contained in G_D.
Its G_H half-neighborhood is connected and meets E; hence it belongs wholly
to E. Since E⊂G_H, within that box E is exactly that exterior half.
Consequently ∂H has the same germ as ∂E there, with its exterior side fixed
by E. Different H may require different boxes; intersecting two sufficiently
small boxes still gives equality of their boundary germs at q.

Fix H*∈B. For any H∈B, the common set E is connected, unbounded, and contained
in G_H∩G_H*. It therefore lies in E(H,H*). Since points of E approach q,
and q lies on both obstacle boundaries, q is exposed for this pair. Their
germs and exterior sides agree at q, so Dependency CP makes the entire
component Γ_{j+1} of ∂H* through q a common component of ∂H. This holds for
every H∈B.

Finally all previous Γ_i lie in ∂D, whereas q∈G_D. Since q belongs to
Γ_{j+1}, the new component cannot equal any Γ_i. ∎

## critical scope check

The point q is selected in the reference exterior G_D, not on ∂D and not on a
hidden pocket boundary. Exposure for H,H* is proved using E⊂E(H,H*).
The argument does not assume equality in bounded components of any common
exterior. Whole-component propagation is essential: equality of local germs
alone would not justify counting complete components.

# lemma lem:the_trivial_cell_is_a_strict_containment_cell

## statement

If E(D,H)=G_D, then H⊂D. If H≠D, the inclusion is strict.

## proof

The equality implies G_D⊂G_H. Taking complements gives
closure(H)⊂closure(D). Because H is open and D is regular open,

    H⊂int(closure(D))=D.

When H≠D, this is strict. ∎

# lemma lem:finite_stratum_induction

## statement

Let N and h be the uniform constants in Dependency FE. For a fixed m define

    b_m=1,
    b_j=h [1+(N−1)b_{j+1}],   j=m−1,...,0.

Every subfamily A⊂F_m sharing j prescribed distinct entire boundary
components has at most b_j members. In particular |F_m|≤b_0<∞.

## proof

Proceed by descending induction on j. The case j=m follows from
lem:boundary_determines_connected_exterior_obstacle and its observation.

Assume the assertion for j+1, and let A share j components. If A is empty
there is nothing to prove. Choose a reference D_0∈A, delete it, and partition
A\\{D_0} by the finitely many values E(D_0,H).

The value G_D0 occurs in the full reference family because
E(D_0,D_0)=G_D0. Therefore at most N−1 of the partition cells have
E(D_0,H)≠G_D0. By lem:one_envelope_adds_a_new_common_component each such
cell shares j+1 entire components, and the induction hypothesis bounds its
size by b_{j+1}. These cells together, plus the deleted reference, account
for at most

    1+(N−1)b_{j+1}

members.

The only unaccounted cell consists of H with E(D_0,H)=G_D0.
By lem:the_trivial_cell_is_a_strict_containment_cell and deletion of D_0,
all of its members are strict subsets of D_0. If this cell is empty the
count is complete. Otherwise choose a new reference D_1 from it, delete that
reference, and repeat the same partition/counting procedure within the
remaining cell. All previously common Γ_i are still common, and the uniform
constants N,h remain applicable.

Each continuation in this unique residual cell yields another reference
strictly contained in its predecessor:

    D_0 ⊋ D_1 ⊋ ... .

There can be at most h reference members in this chain. If after h references
the residual cell were nonempty, selecting any member would give h+1 distinct
strictly ordered members, contradicting Dependency FE. Hence the residual
process terminates in at most h stages.

Each stage accounts for at most 1+(N−1)b_{j+1} members. Its counted cells are
removed before proceeding, so none is counted twice and no original member
is omitted when the final residual cell is empty. Thus

    |A|≤h [1+(N−1)b_{j+1}]=b_j.

This proves the induction and the finiteness claim, without any assumption
that A was finite at the start. ∎

# Qualitative reconstruction of the root's infinite-subfamily argument

The same proof can be phrased by contradiction. Starting from an infinite
subfamily sharing j components, at least one reference-envelope cell is
infinite. A nontrivial envelope adds a new entire common component. An infinite
trivial-envelope cell, after deleting the reference, supplies only strict
subsets and thus another smaller reference. Bounded chain height prevents
indefinitely choosing the latter option. Therefore an infinite subfamily
with j common components produces an infinite one with j+1.

After m increases, an infinite subfamily would share all m possible boundary
components, contradicting uniqueness from its entire boundary. The quantitative
proof above keeps the same logic and avoids relying only on infinite pigeonhole.

# Counterexample tests and first unsupported line

The potentially fragile steps were tested as follows.

1. Could the common germ in a nontrivial cell be a previously counted
   component? No: the chosen point is in G_D, while every previously counted
   component is in ∂D.

2. Could q fail to be exposed for the two members to which CP is applied?
   No: the fixed connected unbounded E lies in their common unbounded
   exterior and approaches q.

3. Could infinitely many trivial-envelope choices evade the chain bound
   by changing reference fields? No: the geometric references themselves
   form a strict descending inclusion chain in the original family; h is
   uniform over all such chains.

4. Could all members share the full boundary but choose different obstacle
   sides? No: boundedness and connected exterior fix the unbounded component
   of the boundary complement, and regular openness fixes the obstacle.

No counterexample or unsupported line was found in this derived implication.
Its mathematical premises are the explicitly listed FE and CP dependencies.
This is not a claim that a bounded helper review supplies final certification.

The first open arrow for the original inverse problem remains: exclude or
construct two distinct members of F. Even F_1 may contain more than one member
under the present estimates. The component-stratum theorem also supplies no
uniform bound on boundary-component counts across the unrestricted F.

# Reproducibility

Combine the complete FE proof with the complete staged CP proof, and then
check the four lemmas above in order. The recurrence uses only finite integer
arithmetic; no numerical evaluation of M is needed. For example, when m=1,

    |F_1|≤hN=(M+1)2^M.

A fresh native theorem search returned definable/o-minimal decomposition and
uniform Poincare results, none applicable to this physical same-data argument.
No theorem from those results is imported. No calculation program, service
verification, Git action or parent-file mutation was performed.

# theorem thm:finite_boundary_component_strata

## statement

In the unchanged original fixed-k, fixed-d, coefficient-one plane-wave
sound-soft inverse-obstacle setting, let F be the family of all admissible
smooth bounded obstacles with the same full complex far field as one fixed
admissible obstacle. For every finite integer m≥0, the subfamily F_m of
members with at most m connected boundary components is finite.

More precisely, let N=2^M and h=M+1 be the uniform reference-envelope and
inclusion-chain constants of Dependency FE. Define b_m=1 and
b_j=h[1+(N−1)b_{j+1}] for j=m−1,...,0. Then |F_m|≤b_0.

Consequently any infinite unrestricted family F must have unbounded
boundary-component counts. This does not assert finiteness of F, uniqueness
of its member, or construction of a distinct physical same-data pair.

## proof

Dependencies FE and CP apply to all members with the original hypotheses.
Lemmas lem:one_envelope_adds_a_new_common_component and
lem:the_trivial_cell_is_a_strict_containment_cell establish the two possible
reference-envelope cell types. Lemma lem:finite_stratum_induction then gives
the cardinal bound with j=0, for which the prescribed shared-component list
is empty. If the full family had bounded component counts, it would be contained
in one finite F_m; hence an infinite full family must have unbounded counts. ∎

Terminal verdict: CHECKPOINT

