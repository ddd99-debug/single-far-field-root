# Actual transverse-strip Green norms and the matching corridor

AUTHOR_RESEARCH; no independent acceptance. This tests local coordinator009 against017 and supplies two missing quantitative details. It is conditional on the same explicit transverse-contact hypothesis; it is not a claim for every C144 contact and is not a forward target successor by itself. No frozen file is changed.

## Hypotheses and exact coordinate comparison

Keep the same actual hypothetical equal-data pair, original q_D, full sharp, first-contact point Y_*, original contact a, and supplied005 full mixed germ. In017 use

    v=a+(zeta/2)(n+i e3)+(eta/2)(n-i e3)+w t,
    L=4 partial_zeta partial_eta+partial_w^2+kappa^2.

Coordinator009 uses zeta_c=zeta/2 and eta_c=eta, so its operator is 2 partial_zeta_c partial_eta_c+partial_w^2+kappa^2. Its displayed q expansion and factor 1/2 in the integral equation are exactly the corresponding rescalings of017. There is no discrepancy of a factor two.

Assume nu_D(a).n>0. At a first disk contact, the projection of nu_D to the real source plane is a nonnegative multiple of n: a nonzero projection is normal to the tangent of the height-zero wall section, and the disk lies on the fluid side. Thus the nonzero source-height-submersion condition in009 is equivalent here to the positive condition in017. This implication is local to the FIRST disk. It is not used for a later contact.

The local graph, the exact imaginary part, the first-disk quadratic inequality and the perturbation estimate in017 give the stronger retained comparison

    |q_v(x)| >= c(epsilon+tau^2+|u|)                    (N1)

throughout a fixed small complex zeta strip, |eta-epsilon|<c_eta epsilon, and |w|<c_w sqrt(epsilon), where x=a+f(tau,u)n+tau t+u e3 is an ORIGINAL wall point. The constants are fixed on any compact ray interval 0<h0<=h<=h1<1. They may depend on this actual geometry and on nu_D(a).n. The surface Jacobian is bounded on the fixed real graph patch. The complementary original wall has a fixed nonzero kernel gap, as proved in017. In particular (N1), not only its weaker consequence |q|>=c epsilon, is available for integration.

## Complete two-term estimate and the actual single-layer improvement

On this bounded target/source set each complete phase kernel satisfies

    |Phi_sigma| <= C |q|^(-1/2),
    |grad_source Phi_sigma| <= C(|q|^(-3/2)+|q|^(-1)). (N2)

The constants include exp(kappa R), both phases, and the bounded vector v-x. They are not estimates of the J part alone. For 0<epsilon<epsilon0<1 and a fixed patch size d,

    J_1(epsilon)=integral_(-d)^d integral_(-d)^d
                   (epsilon+tau^2+|u|)^(-1/2) du dtau <= C_d,

    J_3(epsilon)=integral_(-d)^d integral_(-d)^d
                   (epsilon+tau^2+|u|)^(-3/2) du dtau
                <=8 asinh(d/sqrt(epsilon))
                <=C_d(1+|log epsilon|).              (N3)

For the first inequality one may bound by |u|^(-1/2). For the second, integrate u first: on each half-line its primitive is -2(epsilon+tau^2+u)^(-1/2), then integrate tau. The |q|^(-1) term in(N2) is controlled by the same bound after increasing the fixed constant.

Consequently the ORIGINAL complete scattered representation

    s_sigma=-D_sigma p_sigma-S_sigma q_D^sigma
                                      +S_sigma partial_nu p_sigma          (N4)

has absolute bound C_actual(1+|log epsilon|). This keeps both Green terms, the whole wall, every angular mode and the original plane. The wall densities in(N4) are the actual p_sigma, q_D^sigma and partial_nu p_sigma; none is selected for this estimate. This verifies the proposed complete-data value bound in009, with its stated conditional scope.

There is an additional useful bound because the representation has already been matched on the exterior entry germ. There the exact sound-soft reduction is

    U_sigma=p_sigma-S_sigma q_D^sigma.                (N5)

It continues to the side product domain along the nonincident lift supplied in017. Smoothness of the actual fixed real q_D and(N3) imply

    ||A_sigma|| <= C_A,                               (N6)

uniformly in epsilon on these product domains. Here C_A depends on the actual L-infinity density on the fixed local patch, its full-wall norm on the complementary patch, kappa, the geometry and the incident wave. No uniformity over all admissible D or kappa is claimed. Direct differentiation of(N5) gives |grad U_sigma|<=C_actual(1+|log epsilon|) on the same smaller side domain. A second source derivative is not covered by this logarithmic bound. In particular (N6) is not a license to suppress the normal-derivative layer when using the field as MOVED source data.

## Radius balance and propagated norms

The exact double-Volterra estimate in017 is

    Q=L_zeta L_eta(1+kappa^2 d_w^2)/d_w^2,
    d_w=rho-r,

including the transverse factor (2n)!/(n!)^2. With rho=c_w sqrt(epsilon), r=rho/2, and L_eta=2epsilon, a fixed positive longitudinal step Delta gives Q<=1/2 when

    8 Delta(1+kappa^2 c_w^2 epsilon0/4)/c_w^2<=1/2.

The strip width is a separate upper bound on Delta. Thus009's radius balance is valid on the tested submersion hypothesis. The numerator epsilon is cancelled by the SQUARED available transverse radius, not by compactness or characteristic solvability alone.

Using(N6), the finite norm recursion can be improved from017's deliberately crude estimate to

    M_(j+1)<=2(M_j+2C_A),
    M_N<=2^N M_0+4 C_A(2^N-1).                        (N7)

The number N is the finite interval/Delta count from017. To obtain both moved Green traces, take a smaller polydisc with explicit remaining margins. Cauchy's inequality gives |grad U|<=C M_N/min(m_zeta,m_eta,m_w). These are finite paid bounds; m_eta can be of order epsilon_N and no endpoint-uniform derivative claim follows. If one chooses to use only(N4), the weaker logarithmic norm recursion also converges for every fixed finite list of positive epsilons.

## Open matching, including changing epsilon between steps

One extra detail is needed when epsilon_(j+1)<<epsilon_j. Agreement merely on the characteristic slice eta=epsilon_j does not by itself identify the full solution. The correct match is as follows.

At the first corner,005 supplies an OPEN full overlap of the mixed germ and the actual original-source side formula. On a thin eta neighborhood of epsilon_j the original formula satisfies the same PDE and both characteristic data as the Volterra solution: A on eta=epsilon_j and the preceding paid B on zeta=zeta_j. The convergent zero-data Volterra estimate gives uniqueness there. The new full germ and the original side formula therefore agree on an open collar of eta=epsilon_j along the new zeta step.

At a real new zeta center, the whole real positive eta segment between epsilon_(j+1) and epsilon_j lies in the preceding output eta disc, after the stated epsilon shrink. At every point of this segment the ORIGINAL formula has a nonincident neighborhood by(N1), using that point's positive eta as its epsilon. The roots agree along the segment with the physical side roots; none is reset. The intersection with the preceding full-germ domain contains a connected open corridor about this compact positive segment, with a sufficiently small positive w and zeta radius. Identity continuation along this corridor transfers the open match to eta=epsilon_(j+1). This finite corridor concerns a strictly positive endpoint; it does not reach eta=0 by a compactness argument.

The next B slice and A therefore have the same full label at their corner, and the next uniqueness argument is legitimate. The separate full-sharp construction repeats this proof with p^- and the incoming kernel. This establishes same-label propagation rather than equality of isolated point values on the ray.

## Domain comparison, limitations and first open arrow

The result pays every fixed positive-h source point on a transverse reverse null ray, together with an explicit full neighborhood and both traces. To call a chosen point new, one must choose it outside the ORIGINAL005 exit ball (or outside any other claimed paid source region) and check that geometric membership. If the chosen compact interval stays inside the old ball, this computation gives an estimate there and no enlargement. It never enlarges the ball merely by renaming it.

This result does not cover source-height-critical contacts; it does not prove an off-slice power gap from a slice inequality alone. It does not reach h=0, give a global bounded core, identify different contact labels without open overlap, or bound a far common C correction. The next open arrow is to insert the new source charts into a complete, correctly charged Green transition with every rim/cap/side term paid and a target genuinely beyond the previously supplied target domain.

Dependencies:017's displayed source-gap proof and Volterra expansion; complete005 actual mixed germ/first-disk input;002/C048 actual two-term Green and full-sharp conventions. Coordinator009 is tested input, not an accepted theorem. No external theorem is imported. Reproduce(N3) by the two elementary integrations, and the matching by the explicit open corridor and the zero-data Volterra estimate.
