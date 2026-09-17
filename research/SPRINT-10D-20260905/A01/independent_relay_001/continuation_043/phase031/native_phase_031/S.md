# Actual whole-wall H1 gap and small-capacity reference uniqueness

Fix k>0 and d in S2, and p(x)=exp(ik x dot d). An admissible obstacle is a bounded open one-sided C-infinity subset of R3 whose exterior G_D=R3 minus closure(D) is connected. Arbitrary allowed components and the empty obstacle are permitted. U_D=q+s_D is its actual total field for a specified entire Helmholtz incidence q, with outgoing s_D and zero trace on the WHOLE boundary. Its data are the full complex far field of s_D. Write u_D for U_D extended by zero into D. Capacity means the Newtonian energy capacity cap(K)=inf integral_R3 |grad eta|^2 over real eta in C_c^infinity(R3) with eta>=1 near K.

(A) Let A,B be two such obstacles with closures contained in B_L(0), with the same full far field for the same nonzero entire Helmholtz incidence q. Suppose B is not a subset of A. Then there is a bounded open M contained in B_L minus closure(A), a union of actual nonzero components of U_A, such that w=1_M u_A is nonzero, belongs to H_0^1(B_L), has grad w=1_M grad u_A almost everywhere, and

 integral |grad w|^2=k^2 integral |w|^2,
 |M| >= v_k:=3 pi^2/(16 k^3).

In particular, writing E_k(u_A-p)=||grad(u_A-p)||_L2(B_L)+k||u_A-p||_L2(B_L), one has the ACTUAL unnormalized gap

 E_k(u_A-p) >= sqrt(v_k)/(2L/pi+1/k).

No equality of fields in disconnected bounded common-exterior components, regularity of nodal boundaries, or nonvanishing normal derivative is assumed.

(B) For every k>0 and R>0 there is epsilon(k,R)>0 such that, for every c in R3 and every d in S2, an admissible reference D with closure(D) contained in B_R(c) and cap(closure(D))<epsilon(k,R) is uniquely determined among ALL admissible competitors by its full complex far field for the SAME coefficient-one plane exp(ik x dot d). No size bound on the competitor, curvature bound, component-count bound, connected-boundary condition or nesting assumption is imposed. The assertion includes the empty reference. The threshold is existential, not an explicitly evaluated numerical constant.

(C) There cannot be a sequence of distinct admissible pairs (A_n,B_n), having equal full far fields for the same entire Helmholtz incidence q_n at each n, such that both closures are contained in one fixed ball, cap(closure(A_n))->0, and q_n->p in C1 on every real compact set. The same exclusion holds with only A_n in a fixed ball if additionally sup_R3 |q_n-p|->0. Compact convergence alone is NOT asserted to control an unbounded competitor. In particular these clauses apply to their stated ACTUAL plane-approaching pair sequences, not to separately constructed one-wall fields.

This is a scoped theorem. It does not prove full-class original uniqueness, construct a counterpair, exclude positive-capacity degenerations, give an endpoint sequence, or supply the collar/chord bounds of a conditional continuation theorem.
