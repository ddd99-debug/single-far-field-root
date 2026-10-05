# A006 — composed physical center cost; exact correction of the cost interpretation

Same bounded AUTHOR A, same actual S(t0), same fixed slice and sources. This is an append-only addendum to A004, whose original text remains intact. Root steering003 is AUTHOR input independently checked here, not a review verdict. The preliminary S_ell norm in A004 is true in IDENTIFIED coordinates; it must not be charged alone as an intrinsic physical 1/t0 loss.

## Exact statement

Let 0<t0<1, t in [t0/2,(1+t0)/2], beta=(1-t)/(1-t0), ell=(t-t0)/(1-t). Use the compatible product Hilbert norm on the two real normal spaces and four real finite coordinates. Let L=ell_c be the actual bounded barycenter functional on the inner normal space. Define

    D_t^-1=diag(beta^-1 I_A,beta^-1 I_B,I_c,beta^-1 I_u,(t0/t) I_chi),
    S_ell^epsilon(h_A,h_B,c,u,eta_chi)
       =(h_A,h_B,c,u,eta_chi+epsilon (ell/t0)L(h_A)), epsilon=+1,-1.

Then both real compositions are bounded by

    ||D_t^-1 S_ell^epsilon|| <= 2+m(t0)||L|| < 2+2||L||,
    m(t0)=max(2/(2-t0),2/(1+t0))<2.                    (P1)

The non-strict 2+2||L|| version also holds if L=0 or one does not need strictness. No unchanged-width inverse into the twelve-derivative meridian geometry space is claimed.

## Proof

Composition, in its ACTUAL order, gives

    D_t^-1 S_ell^epsilon x=D_t^-1 x
                         +epsilon (ell/t)L(h_A)e_chi.     (P2)

The first term has norm at most2: beta>=1/2 and t/t0>=1/2. For q(t)=(t-t0)/(t(1-t)), direct differentiation gives

    q'(t)=[(t-t0)^2+t0(1-t0)]/[t^2(1-t)^2]>0.           (P3)

Hence |q| decreases on [t0/2,t0] and increases on [t0,(1+t0)/2]. Its endpoint values are -2/(2-t0) and 2/(1+t0). This proves the exact maximum and (P1) by the norm triangle inequality. No floating scan, limit t0=0, or reselected anchor occurs.

The order is essential: S_ell D_t^-1 is not the physical recovery appearing in the inverse factorization and its off-diagonal coefficient is different. The center rate itself is s=L(h_A)/beta, while (P2)'s phase rate is the one already present in the original REAL source coordinates. It does not add a fifth control.

## Actual geometry and source costs retained

On the actual centered inner wall, with pulled area density j_A and volume V_A,

    L(h)=V_A^-1 integral_(partial A) x3 h dS,
    ||L|| <= V_A^-1 ||x3||_(L2(dS)) ||j_A||_infty^(1/2)

when A_sigma^(1/4) is compared to its reference L2(dOmega) norm. The latter inclusion has norm at most1 in the stipulated normalized coefficients. Use x3 on the CENTERED wall, or y3-z on the uncentered wall. This is a paid expression in the actual volume, area and embedding; no numerical value is supplied by the seed.

After (P2), the actual centered normal speeds are

    X_A=beta^-1(h_A-L(h_A)tau_A),
    X_B=beta^-1(h_B-L(h_A)tau_B), s=beta^-1 L(h_A).

Their bounds use beta^-1<=2, the same L and actual tau_i multipliers. The source derivative includes s(partial3-i)I once and its true entire-input norm. Common-meridian recovery still costs its actual delta^-15 width loss. All original nonlinear delta^-40 hypotheses, gap, reach, source-clearance and fixed retained width constraints remain. None is replaced by (P1).

## Exact whole-system consequence and its boundary

At one FIXED common output phase/projection, A004 established J_center=J_unc,sameframe S_ell. Consequently, IF a full uncentered inverse exists with its legitimate domain/range,

    (J_original,center)^-1=D_t^-1 S_ell^-1 J_unc,sameframe^-1 R_t,  (P4)
    ||(J_original,center)^-1||
       <=(2+2||L||)||J_unc,sameframe^-1|| ||R_t||,
    ||R_t||=max(1,t/t0)
       <=max(1,(1+t0)/(2t0)).                            (P5)

The phase/output scalar conventions and any bounded upper normalizer must also be restored exactly. The center shear no longer imposes a separate physical 1/t0 factor; the ORIGINAL residual identification R_t can still have such a cost. In particular one must not cancel its t/t0 against an unrelated input factor after J_unc^-1 has coupled the coordinates.

Equations (P1)–(P5) remove a spurious coordinate-cost obstruction for any future complete correction. They pay a real, uniform finite-plane input recovery component. They do NOT pay any lower bound or signed cancellation for J_unc,sameframe, its high principal, its finite core, or the actual K0/Hessian correction. Algebraically the shear leaves its range and cokernel unchanged and transforms its kernel invertibly; bounded physical recovery does not determine whether that kernel is zero.

If the output is changed from uncentered P0 to centered P0, A004 section3 remains mandatory: use the SAME fixed output phase or separately prove the appropriate nonzero weighted constant coefficient. Unit-modulus multiplication alone does not commute with dropping a real constant. No output-frame reserve is obtained from (P1).

## Directional prior and scope

Nearest precise read antecedents: C113 packet002 (83) for the existing D_t input identification; corrected center007 for actual center recovery; A004 for the actual-phase-column shear. Combining these yields (P2) and the explicit uniform rational bound. This is a scoped algebraic/physical-cost improvement, not a claim of full-corpus or worldwide novelty. The useful OLD-local identity K(i fP)=D_chi d and the nonconstant trace consequence retain their old scope; VP!=0 is not promoted.

First open arrow unchanged: favorable complete actual signed correction at a demonstrably new finite-plane region, with actual range and nonlinear/geometry/width budgets. New attained states=0; protected enlargement=0; no service or reviewer submission.
