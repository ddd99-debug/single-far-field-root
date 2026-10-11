# Main derivation06 — the nonradiating adjoint as a boundary quadratic relation

2026-10-11T07:51UTC. UNVERIFIED main synthesis of max round6's candidate. No new fact is asserted. Native fact_search for nonradiating adjoint / shell multiplicity two / boundary quadratic phase returned only the existing scoped baseline facts, not this result. This is a finite-dimensional comparison inside the COMPLETE shell space, not permission to replace that space by two modes.

Write the actual matching field U=u+iv in the shell, with u,v real Dirichlet eigenfunctions. They are real linearly independent: otherwise the unit-plane total field would have constant complex phase in an open shell and then in its connected exterior, contradicting p+s along rays at infinity. Let E_R have its actual full dimension m, and use a real basis e_1,...,e_m. Write u=sum a_j e_j, v=sum b_j e_j. The complete normal trace vector on either original wall is Q=(partial_nu e_j)_j. No spectral truncation is used.

For a possible nonradiating adjoint shell field e=A+iB, write A=sum c_j e_j, B=sum d_j e_j. The inner-wall phase condition in max's candidate is Im(q partial_nu e)=0, where q=partial_nu U. It is exactly

    (a dot Q)(d dot Q)+(b dot Q)(c dot Q)=0

on the COMPLETE inner wall. Equivalently the quadratic form with symmetric matrix sym(a d^T+b c^T) vanishes on the entire normal-trace image Q(Gamma_-). The outer-wall real divisibility condition is additional and must still be checked. This formulation does not assert that Q has a Zariski-dense image or that all quadratic forms vanishing there are zero.

It exposes a precise finite-dimensional question: determine the kernel of the map sending (c,d) to this boundary quadratic function, then impose the complete outer-wall divisibility. The forced choice c=a,d=-b gives e=conjugate(U), hence a zero matrix. An independently proved absence of other such restricted quadratic relations would reduce the nonradiating adjoint to the forced constant-density line. Such absence is NOT supplied by CB geometry, and would not settle the radiating adjoint sector or fixed-pair exclusion.

## Conditional multiplicity-two check

If the ACTUAL full shell multiplicity is m=2, then u,v form a real basis. Write e=(a_R+i a_I)u+(b_R+i b_I)v. With q_u=partial_nu u, q_v=partial_nu v, the phase condition reads

    a_I q_u^2+(a_R+b_I)q_u q_v+b_R q_v^2=0.

The three real functions q_u^2,q_u q_v,q_v^2 are linearly independent on any nonempty open inner-wall patch. Indeed q_v cannot vanish identically on that patch, since v has zero Dirichlet data and boundary uniqueness would imply v=0 globally, contradicting the actual plane source. On a smaller connected patch where q_v is nonzero, a nonzero quadratic polynomial vanishing at q_u/q_v would force that continuous ratio to be constant. The corresponding real combination of u,v would have zero Cauchy data there, yielding the same contradiction. This uses the exact boundary-uniqueness argument that any submitted proof must reconstruct or precisely source.

Consequently a_I=b_R=0 and b_I=-a_R, so e=a_R conjugate(U). It satisfies the outer condition with constant real density f=a_R. Under the round6 nonradiating identification, K_0/Z_r is then exactly one real dimensional, where Z_r consists of real L2 densities f with f conjugate(r)=0 almost everywhere. The full critical-zero quotient is retained. If the zero set of r has positive measure, its invisible-density space is not silently discarded.

This is only a consistency/refinement check in the special hypothesis m=2. General CB does not bound m by two. Even this conclusion leaves all radiating annihilators unpaid, and no conclusion about existence or exclusion of the original hypothetical pair follows. It should be compared with the final author report before deciding whether it belongs inside a later coherent intermediate proposition; no separate ceremonial submission is proposed.
