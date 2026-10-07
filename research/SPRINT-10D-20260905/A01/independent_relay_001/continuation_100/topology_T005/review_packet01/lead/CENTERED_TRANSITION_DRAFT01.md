# Actual centering and a third source control: complete algebra and open range

Status: lead research draft. This extends the source-specific test in TRANSLATION_EXIT_DRAFT01.md; it does not prove global continuation. It uses the full actual wall response throughout. The endpoint translation symmetry itself is old C099 B §4. No verifier call.

## 1. A genuine geometric centering condition

For the bounded inner material A let z(A)=|A|^(-1) integral_A x3 dx. Under an actual smooth normal motion h of the whole boundary,

    ell_A(h)=d z(A)[h]=|A|^(-1) integral_boundaryA (x3-z(A))h dS.

This follows by differentiating numerator and volume. For a=e3 dot nu_A, the divergence theorem gives ell_A(a)=1. Thus X0=ker ell_A is a real closed codimension-one subspace of any of the analytic velocity spaces used in the old section, and P0 h=h-a ell_A(h) is a bounded projection when the geometry and width bounds actually hold. This condition uses the real surface measure and does not divide by the actual field normal.

Translation to center A changes neither topology, positive separation nor complete connected exteriors. At p it changes the physical total field by its exact phase-adjusted translation. For an auxiliary incidence it changes the incidence too; it cannot be silently applied at fixed q_t.

## 2. Explicit extra incident mode

Let J_l=j_l(r)P_l(mu), a0=-iH0(a), a3=-i zeta H3(a), and q0=e^(i chi)(a0 J0+a3 J3). The complete regular recurrence is

    partial_3 J_l = l/(2l+1) J_(l-1) -(l+1)/(2l+1) J_(l+1).

It follows either by differentiating the solid-harmonic Bessel series or by differentiating the Herglotz identity and the Legendre three-term recurrence. In particular J0 differentiates to -J1. Define the ENTIRE real-parameter control field

    R_lambda=(partial_3-i)q0
      =e^(i chi)[-i a0 J0-a0 J1+(3/7)a3 J2-i a3 J3-(4/7)a3 J4].

It belongs to every fixed X_L and occupies exactly the indicated finite regular degrees (some coefficients may depend on parameters). Its J4 coefficient is (4i/7)e^(i chi) zeta H3(a), nonzero for the prescribed real parameters. Hence it is not in the span of the old lambda derivatives (degrees 0,3) and old controls Q1,Q2 (degrees 1,2). This is a coefficient identity of the whole field, not a finite-mode approximation to it. The response to R_lambda is still the complete actual outgoing response and may have all angular modes on a deformed wall.

## 3. An exact bordered operator where the old inverse exists

At an actual exact zero-control state, set epsilon=1-t. In the precise old projected spaces and notation from TRANSLATION_EXIT_DRAFT01, put

    G_R=(v alpha/gamma)P_ge1 J_b M(e^(-i chi)R_lambda),
    L=L_*, a=e3 dot nu_A.

The complete covariance identity gives L(a,0)=-epsilon G_R. Suppose epsilon>0 and the old L:X×R² -> Y is an actual bounded isomorphism at this state. This hypothesis is available only in the proved local neighborhood, not at an unconstructed distant state.

Consider the centered three-control equation

    L(h,d)-eta G_R=e,       ell_A(h)=0.                 (C1)

Here eta is a REAL coefficient of the actual incidence R_lambda. Let x=L^(-1)e=(x_h,x_d). Since L^(-1)G_R=-(a,0)/epsilon, the unique solution is

    h=x_h-a ell_A(x_h),
    d=x_d,
    eta=epsilon ell_A(x_h).                            (C2)

Substitution proves both equations with their displayed signs. Conversely applying L^(-1) to C1 and then ell_A proves uniqueness. The exact operator norm obligations for a uniform centered inverse are therefore the boundedness of

    P0 pr_X L^(-1),     pr_R² L^(-1),
    epsilon ell_A pr_X L^(-1),                         (C3)

in the actual identified analytic spaces. The known translation lower bound does not establish ANY of these bounds. It only identifies one possible singular direction. In finite-dimensional tests L_epsilon=diag(epsilon,1) and diag(epsilon,epsilon), with a=e1 and G_R=-e1, satisfy the same covariance relation, but the centered inverse stays bounded only in the first example. This is a countertest to an inference, not a scattering construction.

No Fredholm property at t=1, one-dimensional kernel, or old two-dimensional cokernel has been inherited. If a norm-continuous Fredholm extension of the augmented index-zero L exists, a translation kernel forces an additional cokernel; centering alone cannot enlarge the range. That conditional index fact supplies neither the extension nor a nonzero pairing of R_lambda with its missing range.

## 4. The actual nonlinear alternative and the extra compatibility

An explicit full-equation alternative is

    Z(Phi, (1-t)q0(lambda)+t p+c·Q(lambda)+eta R_lambda)=0,
    z(A)=0.                                           (C4)

All coefficients c,eta are real. R_lambda is an incident field, not a free Green load. Every evaluation in Z uses the real inner exterior and all physical walls. The original-plane endpoint requires c1=c2=eta=0 at t=1. Formula C2 does not impose that third equality. A nonzero eta is an auxiliary incident even if the entire boundary residual is zero.

One may instead write eta=(1-t)s. This guarantees disappearance at t=1 only when (1-t)s ->0. The control column is now epsilon G_R, and C2 becomes s=ell_A(x_h). Thus the apparent rank-one cancellation has moved the divergent quantity into the new source parameter. A bound on the centered geometry alone does not bound s or prove epsilon s ->0. All nonlinear terms from changing lambda and eta must remain in the complete source derivative.

For a differentiable path of exact states of C4, the source derivative is

    dot g=p-q0+epsilon partial_lambda q0 dot lambda
       +Q dot c+c partial_lambda Q dot lambda
       +R dot eta+eta partial_lambda R dot lambda.

The full normal equation is -E(q_A h_A)+q_B h_B+M dot g=0, plus the actual centering derivative. At q zeros this complete equation and smooth real divisibility remain obligatory. Scalar phase orthogonality alone is insufficient.

At a hypothetical original-plane endpoint M p=0, so the forcing from the unaugmented affine slope becomes -M q0 (with the appropriate phase/projection). A true centered continuation must show that this actual source-specific forcing belongs to the full centered real range, or that the available lambda/control derivatives enforce every compatibility while all incident controls end at zero. No such range estimate or endpoint cancellation follows from C2.

## 5. Exact nonlinear recentering is another coordinate change, not a free control

Given an exact pair at a source g, centering by z translates it by -z e3 and produces

    g_center(x)=e^(-iz)g(x+z e3).

For the affine family this is

    epsilon e^(-iz)q0(x+z e3)+t p,

and the old controls become e^(-iz)Q_j(x+z e3). These are complete translated regular fields with infinitely many regular spherical modes in general. Differentiation in z gives epsilon e^(-iz)R_lambda(x+z e3) for the background. It is therefore the exact nonlinear source-center version of the collapsing column, not a way to retain the unchanged affine incidence and old finite controls simultaneously.

This recentering can remove an irrelevant common spatial drift at a plane endpoint. It does not bound the remaining shape, separation, width, shifted source norms, or centered inverse. Conversely, source-center escape alone is not declared fatal without estimating the actual shifted field; it may have cancellations. No unsupported compactness conclusion is drawn from a coordinate choice.

## 6. Researched boundary

The third control provides a legal, explicit local transition wherever the old full inverse already exists. It isolates exactly which projected inverse pieces would need new bounds. It does not provide those bounds beyond the old neighborhood and leaves an additional original-plane source coefficient to cancel. The first open arrow is (C3) plus actual compatibility/control disappearance in (C4), with legal geometry and full analytic tails. This is more precise than merely saying that a translation quotient should work, but is not a new terminal bridge.
