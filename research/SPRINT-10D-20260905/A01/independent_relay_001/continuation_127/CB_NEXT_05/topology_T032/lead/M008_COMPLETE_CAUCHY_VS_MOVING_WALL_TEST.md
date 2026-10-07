# M008 — complete Cauchy output and the moving-wall cost test

AUTHOR_RESEARCH. Same actual nested pair, positive base gap, original unit p. This is a downstream test of A005/A006, not a general obstruction and not a different source model.

## 1. Inner-only corrugation can be tested on the complete fixed B wall

If B is held fixed and A undergoes the compensated graph, its Eulerian first/second outgoing fields can be observed through

    z -> (Tr_B P_A z, partial_nuB P_A z).

This operator has a smooth kernel from the complete A wall to the complete separated B wall. Every fixed B derivative is bounded on that compact product. The same test-family proof as A005, with this kernel instead of the far-field kernel, gives the analogous limit in C^r(B) for both Cauchy components. The nonlinear forward remainder can likewise be evaluated on a fixed B collar disjoint from the A deformation. It requires the actual interior elliptic regularity on that collar, as well as the same pulled forward inverse; neither a shell eigenvalue deletion nor another physical source is involved.

Thus an inner-only version need not rely on unstable continuation from a far-field norm. Its generated complete fixed-wall Cauchy pair is the true outgoing response to i rho/(4 bar(q_A)). It is still not the prescribed negative Cauchy mismatch of U_A and U_B, and it has not been proved to yield a useful direction for that mismatch. No kernel/range or strong inverse is inferred from the smooth observation kernel.

## 2. The joint moving-wall residual is a different norm question

For joint deformations, let X_B,N=x+t_N h_B,N nu_B+t_N^2 g_B,N nu_B/2. The actual total field U_B,N is zero there, so the complete value mismatch pulled back to B is

    r_N(x)=U_A,N(X_B,N(x)).

At the unperturbed, possibly nonmatched pair its full first derivative is

    -Tr_B P_A(q_A h_A,N)+h_B,N partial_nuB U_A,
    partial_nuB U_A=q_B+Lambda_B f,
    f=U_A|B.

The off-zero transport term is not removed by the own-wall condition of U_B,N. It is absent from the FIXED enclosing-sphere far-field difference derivative for a different reason and cannot be transferred away from the moving wall.

Conditional test: if partial_nuB U_A is nonzero on part of the chosen B-profile support, then ||h_B,N partial_nuB U_A||_L2(B) has a positive limiting lower bound after fixing its envelope. This follows by the exact cosine-square average on that real patch. The source-smoothing first term tends faster than any power, and t_N^2 times the polynomial second-jet bounds is o(t_N). Hence the actual pulled value mismatch changes by order t_N in that strong norm, although A006's fixed-sphere far-field change is order epsilon_N=t_N^2/N. The ratio t_N/epsilon_N=N/t_N diverges. No assumption of such a nonzero patch is made at every pair; this is the precise case in which the proposed norm transfer fails.

This does not refute A006's complete far-field limit, exclude a real correction, or show that an inner-only profile fails. It does refute an unqualified upgrade of that particular joint far-field limit to a same-scale moving-wall Cauchy limit. Any joint full matching scheme must keep the actual q_B+Lambda_B f transport and the corresponding normal/area/chart terms. At a full zero f=0 this term becomes q_B h_B; it remains a real physical shape term rather than a free gauge.

## 3. Decision boundary

The potentially useful module is a complete actual fixed-observation nonlinear response ray with paid strong geometry, not an already solved current moving-wall residual. This supports the requested separation between physical response evidence and a source-specific two-wall correction. The first unproved bridge is still alignment/realization of the actual full mismatch, with the chosen complete norm and the corresponding nonlinear transport budget.
