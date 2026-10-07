# Full physical response and the actual range boundary — checkpoint 001

This is a researched derivation/failure record on the one finite object in ACTUAL_GEOMETRY_AND_SOURCE.md. It is not a new correction theorem or an equal-data pair. The old general identities below are separately classified by N in TARGETED_PHYSICAL_SCREEN_002.md. All operators are complete outgoing operators on the actual whole exteriors.

## Exact residual and its correct linear lift

Let Gamma_j=partial D_j, U_j=p+s_j, T=U_1|Gamma_2, a=partial_nu1 U_1|Gamma_1, q=partial_nu2 U_1|Gamma_2 and b=partial_nu2 U_2|Gamma_2. Normals point out of material. Let E=Tr_Gamma2 P_1, Lambda the outgoing exterior DtN of D_2, G its full Dirichlet-to-far-field map. Then

 U_1-U_2=P_2[T] on G_2,  q-b=Lambda T,  R=f_1-f_2=G T.       (1)

Strict nesting makes each evaluation legal. These formulas retain the outer material's own response b; they never evaluate U_2 inside D_2. G is injective by outgoing uniqueness. Thus T=0 is equivalent to R=0, but no small-norm inverse is asserted.

For real actual normal velocities rho on Gamma_1 and r on Gamma_2, the Eulerian outgoing variations are w_1=P_1[-a rho], w_2=P_2[-b r]. Restrict w_1 to the larger exterior and use its actual boundary trace. This gives

 K rho=-E(a rho),
 DR[rho,r]=G[K rho+b r],
 DR=-R  iff  K rho+b r=-T.                                (2)

The moving trace instead has derivative DT=K rho+q r. Differentiating the geometry-dependent G in R=G T gives DG[r]T=-G[(Lambda T)r], cancelling the extra term. Using q in (2) would solve a different linearization. This distinction is OLD_COROLLARY, with complete C099/C104/ROUND027/MATH source anchors in N's targeted record; the lead independently derived it from the two outgoing shape solves.

## A concrete full-source construction attempt

For H_rho=T+K rho, solving H_rho+b r=0 with real r requires, on b!=0,

 Im(conj(b)H_rho)=0,
 r=-Re(conj(b)H_rho)/|b|^2.                               (3)

At every zero of b one still needs the full complex H_rho=0 and smooth real divisibility. The complete inner phase equation is

 Im(conj(b)E(a rho))=Im(conj(b)T).                         (4)

This keeps the actual source, normal factors, both phases, complete cross-wall response and all modes. It is not a chosen complex load. P tested pointwise outer elimination and regularized elimination; the latter leaves the perpendicular component in (4) and does not produce an exact correction. No real smooth preimage of this actual right-hand side, no control of division at b-zeros and no legal nonlinear cost have been established.

An equivalent direct attempt explains why old solutions cannot simply be added as free controls. A solution of (2) gives one outgoing V=w_1+s_1 on G_1, equal to w_2+s_2 on G_2, with

 (p+V)|Gamma_1=-a rho,  (p+V)|Gamma_2=-b r.                (5)

Conversely such a V gives the two actual outgoing variations. The boundary traces in (5) must lie in their real one-dimensional complex lines pointwise; arbitrary complex Dirichlet controls would change the problem. V is a derivative witness, not a physical new zero-wall pair. In particular one cannot freely combine s_1 and s_2 throughout G_1 because s_2 is not defined inside its material.

## Actual source tests, with their old scope

Use M=Im integral_Gamma2 conj(T)Lambda T. With the normalized far-field convention s=e^(ir)f/r+O(r^-2), M=||R||^2; with another fixed convention the positive known factor is retained. The whole-shell Green identity gives Im integral conj(T)q=0. Therefore

 integral Im(conj(b)T)=M.                                (6)

The forcing in (4) has this actual source-dependent moment, not the zero moment associated with the moving-trace coefficient q. No nonzero value of M for this chosen pair has been proved.

The complete C099 source annihilator, independently reconstructed by A and the lead, is

 z_T=i(q-Lambda* T),   K*_R z_T=0,   (z_T,T)_R=-M.        (7)

Green pairing on the shell yields E*(q-Lambda* T)=a; this proves (7) without dividing by a or b. Lambda* is the incoming mathematical dual, not a second physical incident. For joint controls set beta=Re(conj(z_T)b). The necessary moment is

 integral r beta=M.                                    (8)

Equivalently beta=-2Re(conj(H T)b), H=(Lambda-Lambda*)/(2i). If beta=0 and M>0, this particular adjoint would obstruct the full step. Neither condition has been established for the chosen actual pair. If beta is nonzero, satisfying (8) alone leaves all other range equations and smooth/legal costs. The exact source-radiation polarization also implies that any full step with R!=0 must change each individual far field by at least ||R||/2 in norm. These are old source/optical constraints, not a new upper correction estimate.

## Two tested reductions fail, without excluding full controls

1. The lead's exact polynomial calculation in TRUE_PLANE_QUOTIENT_COUNTERTEST_001.md rules out an actual field of the form U=p T_0(w,Z-psi), even though it keeps the exact plane phase. Four sign-related actual fluid points force T_0 to be constant, contradicting the full physical wall and incident wave. It is an AUTHOR_RESEARCH diagnostic of that restrictive model, not an exclusion of the actual all-mode fields or a new P1/D claim. P independently checked the algebra; that is author checking, not nonauthor review.
2. Exact loop-local outer velocities that vanish on an open waist patch cannot realize (2) at an unmatched pair. Indeed H_rho is analytic on the connected analytic Gamma_2 because Gamma_2 lies a positive distance inside G_1. If r=0 on a patch, (2) makes H_rho zero there and hence on all Gamma_2. Then b r=0. The nonzero set of b is dense: if b vanished on an open wall patch, extension of U_2 by zero through that patch would solve Helmholtz distributionally and unique continuation would contradict its plane incidence. Thus r=0. Equation (7) then rules out K rho=-T when M>0. This is an OLD_COROLLARY of the old actual-source obstruction and analytic identity, not a new whole-wall obstruction. R!=0 remains a condition, not a fact established for this pair.

Both tests leave the authorized global real wall functions available. They do not justify replacing them by a finite loop matrix, nor prove them effective.

## Full spectrum and nonlinear geometry stay separate

A constructed two genuine disjoint H_0^1 trial functions inside the actual shell, including the shear metric and Jacobian. Their exact Rayleigh quotient proves

 lambda_2(D_2\closure D_1)<1914931/1944810<1.

The complete analytic calculation and BigInt arithmetic are in authors/A/DERIVATION_001.md and its exact source/output records. This is a calibration: it prevents invocation of the simple low-spectrum/thin-shell exclusion for this object. It does not put any eigenvalue at 1, produce two physical amplitudes, determine a whole kernel or bound the plane response. No further spectral optimization is a construction mechanism.

For fixed sufficiently small C^(2,alpha) real graph controls, complete forward differentiability gives a local quadratic remainder with a constant depending on the actual exterior inverses and pullbacks. It supplies neither a bound on the solution of (2) nor the size needed for that neighborhood. The geometric gap 1/41, positive reach and bounded support are real margins; they cannot be exchanged for a range estimate. Finite cost alone would not guarantee a positive-gap endpoint or C-infinity convergence.

## First open arrow

For the exact actual T,a,b,E of this one original-plane pair, obtain a real smooth solution of (2) with all zero-normal compatibility and a useful nonlinear positive-gap cost, or prove a genuinely new obstruction to that specific generated forcing. The current derivations establish neither. In particular they do not establish R=0, R!=0, a non-diagonal near-root, P1, P2, or the stage's new-obstruction category D. No generic conditional inverse or standard adjoint criterion is being submitted in place of this missing arrow.

## Final whole-wall test and disposition, appended after author returns

P completed the additional global regularized test, now independently checked by the lead from (7). For any smooth real rho put H_rho=T+K rho and choose

 r_lambda=-Re(conj(b)H_rho)/(|b|^2+lambda), lambda>0,
 e_lambda=H_rho+b r_lambda=P_lambda H_rho.

On the two real directions parallel and perpendicular to b, P_lambda has multipliers lambda/(|b|^2+lambda) and 1. At b=0 it is identity. It is therefore invertible on real L2 with norm at most 1+||b||_infinity^2/lambda. Equation (7) gives (z_T,H_rho)_R=-M. If R!=0 then M>0 and z_T!=0, so

 ||e_lambda||_2 >= lambda/(lambda+||b||_infinity^2) * M/||z_T||_2 > 0.   (9)

This is valid for every real rho and all modes, including b zeros. G injective implies no exact DR=-R under this fixed-positive-lambda rule. There is no far-field lower-norm transfer from (9) through compact G. Its bound vanishes as lambda tends to zero, so no impossibility of zero-regularization convergence, unrestricted joint controls or a nonlinear root follows. Derivatives of the regularized quotient involve inverse powers of lambda; that observation alone does not prove a necessary divergence of the true geometric cost.

The physical adjoint in (7) is the old complete C099 source annihilator, and P_lambda is elementary real pointwise elimination. Thus (9) is an OLD_COROLLARY diagnosis of the attempted rule, not a new D result. The exact original-field R remains undecided. The lead's independent check is author-side adjudication, not nonauthor review.

P and A have now returned and were actually closed, as was N. No mature new carrying theorem or original-plane pair resulted. Current status is CHECKPOINT / NO_NEW_TERMINAL_BRIDGE, with the same first open arrow above. No cosmetic reviewer or verifier request is issued for (9), the adjoint, the topology, or either calibration.
