# M004 — direct full-field finite-component bound and why derivative closure fails
AUTHOR_RESEARCH, continuation of M003. No new numerical calculation or additional incidence.

## The H01 entrance, independently checked
Zero-extend each U_j through its OWN smooth material. On every fixed enclosing compact set this is Lipschitz: its trace vanishes, the one-sided gradient is bounded, and finitely many smooth boundary charts cover the compact wall. If x∈∂O_j lies in G_j, then x∈∂E on the other wall; approach from E, use equality there and the other zero trace to get U_j(x)=0. At its own wall it is already zero. Thus the Lipschitz extension vanishes on all∂O_j.

Consequently |u_j(x)|<=C dist(x,∂O_j). Distance cutoffs remove a boundary strip of width2epsilon: both the field and gradient errors tend to zero, with |u grad cutoff|<=2C and strip measure→0. Interior mollification gives H01 membership without regularity of intersection boundaries. The SAME proof works on each component C: its boundary lies in ∂O_j (components of an open subset of Euclidean space are relatively closed); it retains the zero trace and distance bound. This last topological fact follows because every point inside O_j has a connected ball inside O_j and belongs to exactly one component.

## Each filled component has TWO independent real eigenfields
Let a=Re U_j,b=Im U_j on C. If A a+B b=0 for real(A,B)≠0 in C, then a constant phase multiple of U_j is real on that open set. Its imaginary part is a real Helmholtz solution on connected G_j, hence zero everywhere by UCP. This contradicts the unit plane at infinity: on a sufficiently large sphere sin(k d.x-chi) takes value1, while the imaginary scattered field is uniformly O(1/R). No plane-as-L2 assumption appears.

Thus two real independent H01(C) functions solve the same real weak eigenproblem. Orthogonalize them in L2(C); their Dirichlet energy Gram matrix is exactly k² times the identity. Across distinct components their zero extensions have disjoint support. Any finite number m of filled components therefore supplies a 2m-dimensional real H01 space in a fixed enclosing cube Q=(-L,L)^3 on which every Rayleigh quotient is k².

The complete Dirichlet sine basis on Q has eigenvalues lambda_n=pi²(n1²+n2²+n3²)/(4L²), n_i>=1. Projection onto all lambda_n<=k² is injective on this space: otherwise a nonzero projected-zero vector has Rayleigh quotient strictly larger than k² by the exact next eigenvalue. This uses the FULL basis and Parseval, not a finite PDE approximation. Hence
  2m <= N_Q(k²) < infinity.
No enumeration was run; this is a symbolic bound. Finiteness remains true for all filled components. It does NOT bound every purely geometric hidden cell inside one filled component, and supplies no dimension-independent contradiction.

## Complete tested bridge: can fixed-p differentiation force infinitely many eigenfields?
Take T_e=e.grad-ik(e.d). It annihilates p, but on an own zero wall
  T_e U_j=(e.nu_j)q_j.
This generally does NOT vanish. On an opponent zero wall that is a genuine fluid wall for U_j, the same formula holds with that wall's actual normal and q. Therefore T_e U_j is not another H01(C) shell eigenfield. Iterating derivatives cannot be used to create infinitely many independent Dirichlet eigenfunctions. The missing boundary data are exactly B1's actual outgoing correlated fields. The infinite-dimensionality contradiction fails at this first derivative, not at compactness.

## Consequence and scope
The two-phase component count is a useful exact entrance/check on actual geometry, probably an ordinary consequence of existing filled-domain spectral results. It is not presented as new N/X coverage. Whole-boundary connectedness has still not converted it to contradiction. The next unpaid implication is a COMPLETE source-compatible constraint on how the finitely many active components meet the original connected walls; contacts and hidden Cauchy data remain.

Neither an arbitrary local eigenfield nor an operator countertest is being asserted physically realizable. This is a proof attack on necessary implications under the actual hypothetical pair. N/X/CB/SC OPEN. No cold review or fresh submission requested for this preparation.

