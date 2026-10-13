# Exact E1 author statement

Fix k>0, d∈S², p(x)=exp(ik d·x) of coefficient one. For j=1,2 let D_j be
a nonempty bounded open pathconnected material in R³ with smooth embedded
one-sided entire connected boundary Γ_j and connected G_j=R³\cl(D_j).
Let U_j=p+s_j solve (Δ+k²)U_j=0 in G_j, U_j=0 on all Γ_j, with s_j outgoing
and s_j(rω)=exp(ikr)F_j(ω)/(4πr)+O(r^-2). Suppose D_1≠D_2 and F_1=F_2
on the entire S². Let E be the unbounded component of G_1∩G_2,
O_j=G_j\cl(E), ν_j the material-to-fluid normal, and q_j=∂_{ν_j}U_j.

With the COMPLETE C044 exposed-contact proof as an explicitly read
dependency, the following author deductions hold.

* Either cl(D_1)⊂D_2, or cl(D_2)⊂D_1, or the exposed intersection set T
  has nonempty transverse circles. The originals themselves give this
  reduction. Proper touching nesting and contact-only nonnested pairs
  are excluded by that old complete proof. In the third case no hidden
  contact, coincidence, or common-fluid component is removed.
* Every nonempty component C_{j,a} of O_j is bounded Lipschitz;
  U_j|C_{j,a} is a nonzero H01 eigenfield at k². There are finitely many
  components. Distinct components with the SAME j have disjoint compact
  closures and hence positive pair-dependent separation.
* Every C_{j,a} has a nonempty relatively open entrance B_{j,a} on
  Γ_{3-j}∩G_j∩∂E. Its actual U_j field is defined across that patch and
  has Cauchy data (0,q_{3-j}) with orientation ν_{3-j}.
* Let A_{j,a} be the own-wall part of ∂C_{j,a}, with edge curves omitted,
  and B_{j,a} the full exposed other-wall part. For the compact interior
  zero extension w_{j,a},
  (Δ+k²)w_{j,a}=q_j dS|A_{j,a}-q_{3-j}dS|B_{j,a}.
  All actual densities and hidden fields are retained; there is no line
  source or extra free physical control.
* In the transverse case the finite bipartite graph with vertices
  C_{1,a}, C_{2,b} and edges cl(C_{1,a})∩cl(C_{2,b})≠empty is connected.
  Edges need not contain open common fluid and do not assert equality of
  fields there.
* Every bounded common-fluid component has a free wall patch on each Γ_j.
  Its free-wall patch components accumulate on the other wall. The closure
  of the union of all hidden common fluid is disjoint from ∂E and, when
  nonempty, has positive pair-dependent distance from it.

These are qualitative structural assertions for the given actual pair.
They supply neither a uniform geometric bound nor a finite count of all
hidden/intersection cells. They do not prove existence, exclude N or X,
promote source identities to a contradiction, or prove CB/SC uniqueness.
Worldwide and unread-corpus novelty are UNKNOWN.

Proof: the full derivations are in the three ordered files indexed by
PROOF.md; exact dependencies are bound in DEPENDENCY_SCOPE.md and the
source ledger. FRESH_NOT_SUBMITTED; NOT_FORMALIZED. Verdict: CHECKPOINT.
