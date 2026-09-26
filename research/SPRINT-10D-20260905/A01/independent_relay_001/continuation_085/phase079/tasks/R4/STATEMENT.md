# C085 R4: resonance-gauge hostile test and exact repair

RH_MODE=RETHLAS_ONLY. HISTORY_AWARE. Author packet; no independent verification is claimed. Original problem remains UNRESOLVED. This packet owns only phase_079/tasks/R4.

## Fixed physical hypotheses

Fix the original k>0, d in S^2 and exactly p(x)=exp(ik d dot x), coefficient one. Let C and A be disjoint unions of complete smooth material components with positively separated closures, such that C (if nonempty) and D=A union C have connected exteriors. Every wall is the complete original one-sided C-infinity wall. Write Gamma=boundary(A), with nu pointing out of A. Let U_C(k) be the actual background total field and Phi_C(k;x,y) its outgoing Dirichlet Green function with (Delta+k^2)Phi_C=-delta. Define S_C(k)g=integral_Gamma Phi_C(k;x,y)g(y)dS_y and V_C(k)=gamma_Gamma S_C(k). Parameter derivatives hold the geometry, direction and incident coefficient fixed. The symbol g denotes a trial smooth complex density, whereas q denotes the actual exterior normal derivative of the total field for D.

## A. Complete equations realize the shape; they do not identify the trial density

If V_C(k)g=gamma U_C(k) on the WHOLE Gamma, then F=U_C-S_Cg restricted to G_D is the actual original-unit-plane total field U_D. On A, h=F|A is a (possibly zero) interior Dirichlet eigenfunction at k^2, and

    q = g + partial_nu h,
    S_C(partial_nu h) = h extended by zero outside A.

Thus the displayed correction restores the physical density without changing any exterior field, any background wall, or any far field. In particular two distinct admissible shapes satisfying complete first-kind equations and equal full exterior layer fields already form an actual same-data pair. It is incorrect to reject that COMPLETE construction merely because its trial densities were not initially the physical normal traces.

## B. Exact finite normalization at an interior resonance

Let psi_1,...,psi_m be a real L2(A)-orthonormal basis of the Dirichlet eigenspace ker(-Delta_A-k^2), allowing m=0, and let rho_a=partial_nu psi_a. For any g satisfying the complete first-kind equation put

    r_a(g) = integral_Gamma rho_a [partial_k V_C(k) g - gamma partial_k U_C(k)] dS.

Then, with h from A,

    r_a(g) = -2k integral_A psi_a h,
    integral_Gamma rho_a (partial_k V_C(k)) rho_b dS = 2k delta_ab,
    q = g - (1/(2k)) sum_a r_a(g) rho_a.

Consequently g=q if and only if every r_a(g)=0. No interior-nonresonance assumption, simple-eigenvalue assumption, numerical pseudoinverse, changed physical incidence, or additional measured frequency is required. The derivative is an auxiliary calculation of fixed-geometry kernels and of the fixed-geometry unit-plane response, not an additional data hypothesis. C remains arbitrary and physical throughout; only the finite gauge matrix is independent of C.

## C. Exact unit-plane ball attack on uncorrected pressure and minimum norm

Take C empty, A={|x|<a}, a=pi/k, and t=d dot x/|x|. Let h(x)=j_0(k|x|)=sin(k|x|)/(k|x|), extended smoothly at the origin. Then rho=partial_nu h=-k/pi on Gamma and S rho=h inside, 0 outside. If q is the actual original-unit-plane normal trace, every g_lambda=q+lambda rho satisfies the same COMPLETE first-kind equation and gives the same entire exterior field, but

    integral_Gamma (|g_lambda|^2-|q|^2)(nu dot d)dS
       = -8 pi^2 Re(conjugate(lambda)/(pi+i)).

This quantity ranges over the whole real line already for real lambda. Its exact calculation uses the actual l=1 coefficient q_1=3k/(pi+i), not a finite-mode approximation to the whole field. The minimum-L2-norm density in this one-dimensional gauge family is q-rho, whereas q is the physical density. B corrects every g_lambda exactly back to q.

This is an actual field with auxiliary representations of ONE ball, not two distinct same-data obstacles and not an original counterexample. The failed statement is identification of uncorrected density pressure with physical wall pressure.

## D. Targeted physical alternative: every common open patch detects distinct Green responses

For any two distinct original-admissible obstacles D1,D2, let E be the unbounded common exterior and O any nonempty open subset of E. Their outgoing Dirichlet Green far fields cannot agree for every observation direction and every source z in O. Moreover for a hypothetical original-unit-plane same-data pair, there is z in O with U(z) nonzero and Phi_1^infinity(.,z)-Phi_2^infinity(.,z) nonzero.

No assumption on regularity of the filled union, the number or geometry of hidden pockets, or wall intersection transversality is used. This lemma supports R2's actual common-small-ball perturbation route. By itself it is an auxiliary source-detection theorem; it does not replace fixed-plane measurements by point-source data in the original target.

## First open original arrow

Exclude or construct a non-diagonal pair satisfying the complete physical fixed-plane equations at its ORIGINAL fixed common background. Density normalization and sensitivity to a changed common background do not close that arrow.
