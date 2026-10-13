# B1.006 — refinement and stress boundary of the finite compartment consequence

This is a continuation of B1.003, not a new source model. Use its exact Ωj and actual cut fields. No physical construction or root search is performed.

## Every cut compartment contains own-fluid discrepancy

For j=1, every connected component C of Ω1 intersects A1=G1∩D2 in a nonempty open set. The same holds with labels exchanged.

Proof. Suppose C∩D2 is empty. Since C is open in G1, it cannot contain a point of Γ2: a ball in G1 around such a smooth boundary point includes points of D2. Hence C⊂G1∩G2 and is contained in a bounded hidden common-fluid component Kα.

Conversely, all of Kα lies in Ω1 and is connected, so Kα⊂C. Thus C=Kα. Because G1 is connected and open, a point of Kα can be joined to a point sufficiently far away by a path in G1. At a first boundary contact of this path with Kα, the point lies in G1 and on Γ2. A sufficiently small ball about it lies in G1 and has a connected fluid side of Γ2, entirely in Kα. The material side D2 of that same ball has no point of closure(E), because the ball's exterior side is Kα, not E. A smaller ball is therefore in Ω1 and joins C to an open set of D2. This contradicts C∩D2 empty.

This argument perturbs neither material nor data, and uses no generic transversality. It shows that none of the finite Ωj compartments is a hidden-fluid-only artifact.

## Independence of the two families of actual component eigenfields

Let m_j be the number of components of Ωj, finite by B1.003. For each component C_j,r let v_j,r=Uj on that component and zero elsewhere. The m1+m2 fields are linearly independent in H0¹(Q).

Indeed, on the nonempty open set C_1,r∩D2, every v_2,s is zero, because its own zero extension vanishes in D2. All v_1,t with t≠r vanish there as well. A linear dependence therefore forces the coefficient of v_1,r times U1 to vanish on an open own-fluid set. U1 cannot vanish identically there by connected-own-exterior continuation. Thus that coefficient is zero. Apply the same argument to every r and then exchange the labels.

## Extra count in the no-hidden-fluid subclass

If K is empty, all the above component fields have pairwise disjoint supports across BOTH families. Every vector in their combined span has Rayleigh quotient k². The full cube sine argument in B1.003 now yields

    m1+m2 <= N_Q(k²),                                     (6.1)

rather than just the two separate bounds. This is a necessary condition only. It adds no small-size hypothesis to general J-U001 and proves no contradiction when N_Q(k²) is large.

With hidden fluid present the exact cross terms are

    M_rs=∫(C_1,r∩C_2,s)
          [∇U1·∇conjugate(U2)-k²U1conjugate(U2)].

Their domain may itself have infinitely many components. For arbitrary coefficients the exact quadratic form is

    a(Σ_r α_r v_1,r + Σ_s β_s v_2,s,
      Σ_r α_r v_1,r + Σ_s β_s v_2,s)
      = 2 Re Σ_(r,s) α_r conjugate(β_s) M_rs.               (6.2)

The diagonal blocks vanish because each complete actual component is a Dirichlet eigenfield. The off-diagonal numbers are FIXED by the original correlated U1,U2 on their true overlaps; they are not free shell matrices. Equation (6.1) cannot simply be reused when (6.2) has nonzero cross terms.

## Why this is a boundary, not a finite-cell reduction of X

Finitely many connected open Ωj can have an intersection with infinitely many connected components and a smooth-wall intersection with infinitely many contacts. The proof bounds physical cut compartments, not all cells, not source degrees of freedom and not the number of angular modes. Replacing their true Cauchy relations by one scalar amplitude per component would discard the full eigenspaces and the hidden M_rs correlations.

The actual original-p selection still resides in the full interior layer reproduction conditions and the correlated Cauchy data of B1.003. There is no proved restriction on those data that contradicts (6.2). This is the same first open arrow as in B1.005, with a narrower, precisely finite set of outer compartments but all internal topology retained.

Author scope: limited exact structural consequence; no general X or CB theorem. FRESH_NOT_SUBMITTED; NOT_FORMALIZED; N/X/CB/SC OPEN.
