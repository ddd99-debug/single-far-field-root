# Independent Sobolev and sine-expansion audit

Helper: independent_sobolev_audit
Model: gpt-6-astra
Reasoning effort: ultra
RH_MODE: RETHLAS_ONLY
Allowed history: sanitized packet with physical setup and the two assigned lemmas, plus verifier instructions/skills; no prior results, author verdict, other workspace, branch or control state.
The helper wrote no files and assigned no parent-level verdict. This file preserves the substance of its returned reasoning; the root separately reconstructed the submitted proof in textual order.

## Claim 1: cutoff into H_0^1(C)

1. Since C subset G, compactness of closure(C) and openness of D imply closure(C) intersect D is empty. U is defined continuously throughout closure(C).
2. Interior regularity and smoothness up to the exterior obstacle boundary give locally bounded first derivatives near every point of closure(C). A finite cover supplies uniform bounds on C, so U|C belongs to H^1(C).
3. Although rho=|U| need not be smooth at zeros, U_epsilon=chi(rho/epsilon)U vanishes in a neighborhood of every zero. Away from zeros, the modulus of a smooth complex-valued function is smooth. Thus U_epsilon is smooth on C.
4. Its support lies in K_epsilon={x in closure(C): |U(x)|>=epsilon}. This set is compact and disjoint from boundary C because U=0 there. Hence K_epsilon is compactly contained in C, including when closure(C) contacts boundary D, and U_epsilon belongs to C_c^infinity(C).
5. On rho>0, partial_j rho=Re(conjugate(U) partial_j U)/|U|, and |grad rho|<=|grad U|. On the transition region, |U|/epsilon<=2. Therefore |grad U_epsilon| <= (||chi||_infinity+2||chi'||_infinity)|grad U|.
6. At nonzero points, U_epsilon and its gradient eventually equal U and its gradient. At zeros, grad U=0 almost everywhere: apply the real level-set argument separately to Re U and Im U. On coordinate lines, zeros with nonzero derivative are isolated and countable; Fubini completes the argument.
7. The displayed bounds provide integrable squared dominators. Dominated convergence gives H^1 convergence, proving membership in the specified completion H_0^1(C).

The Helmholtz equation and connectedness of G are unnecessary for this particular cutoff lemma once its regularity and boundary-vanishing hypotheses are supplied. Their nonuse here is harmless.

## Claim 2: finite longitudinal sine expansion

1. Set s_n(t)=sin(gamma_n(t-a)). The coefficient operator satisfies ||u_n||_H1(A) <= sqrt(2/ell)||U||_H1(A times I). Distributional differentiation in y commutes with the integral by Fubini.
2. Applying the operator to C_c^infinity(A times I) approximants produces smooth functions supported in compact projections inside A. Thus u_n belongs to H_0^1(A), without assumptions on boundary A.
3. For phi in C_c^infinity(A), phi s_n belongs to H_0^1(A times I): approximate s_n in H_0^1(I) by compact smooth functions. Continuity extends the weak equation to this test.
4. Vertical integration by parts follows through compact smooth approximants of U: integral partial_t U conjugate(phi) s_n' = gamma_n^2 integral U conjugate(phi) s_n. No rough lateral-boundary trace theorem is needed.
5. The normalization 2/ell gives exactly integral_A grad u_n dot grad conjugate(phi)=(k^2-gamma_n^2) integral_A u_n conjugate(phi). Both sides are continuous in H_0^1(A), permitting phi=u_n, also for complex coefficients.
6. If gamma_n>=k, the energy identity forces grad u_n=0. Zero extension into a square containing closure(A) transfers its Poincare inequality to H_0^1(A), so u_n=0. Equality gamma_n=k and disconnected/rough A are covered.
7. Interval sine completeness and Fubini give the finite expansion in L^2(A times I). Countably many exceptional sets in y can be discarded simultaneously. The strict index condition n<k ell/pi is correct; with no such positive integer, U=0.
8. Each coefficient consequently satisfies (Delta_y+k^2-gamma_n^2)u_n=0 in distributions on A. The finite expansion is a distributional identity on A times I. These are interior conclusions and assert no extension across boundary A.

No external-paper references occur in this packet.
Critical errors: []
Gaps: []
First unproved or false line: none.
