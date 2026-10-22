# Same-source, same-S0 physical countertest and width test

AUTHOR diagnostic only. This tests an invalid transfer of old M2, not the existence of a new full real chart or the original CB/SC target. No numerical field, arbitrary matrix, spectral truncation, or search is used.

## Physical countertest to the two-column residual-class claim

Fix the exact actual A0, source g0, parameters t0,u0,chi0 and recovered z0. Let U0=U_A0[g0]; it vanishes on both whole walls. Let b0=partial_nB U0. Let V_j=U_A0[Q_j,z0] and Gamma0_j=V_j|B0. These are the complete actual fields. Gamma0 has independent REAL columns by C111; its real span is two-dimensional in any fixed common sufficiently small analytic Hilbert norm Y. It suffices that b0 is nonzero on some open patch. If b0 vanished everywhere, both Cauchy data of U0 on B0 would vanish, and Helmholtz continuation would make U0 zero on the connected exterior. This is impossible: along transverse rays with x3 fixed, the entire finite-mode q_z0 and scattered field decay like 1/r, whereas t0 exp(ix3) does not and t0>0. Continuity then supplies such a patch. No complex nonzero-normal hypothesis is needed for this countertest.

Choose the common real analytic outer meridian coordinate mu. The three real analytic normal speeds

    h_0=1, h_1=mu, h_2=mu^2

have linearly independent complex-valued products b0 h_m over the REAL scalars. Indeed, a linear relation gives b0 times a real polynomial zero; on a patch where b0 is nonzero the polynomial vanishes on an interval and hence all its coefficients vanish. Therefore at least one product is outside span_R{Gamma0_1,Gamma0_2}.

For an exact definition with no guessed index, let Pi0 be the real orthogonal projection in Y onto that span, and choose the least m in {0,1,2} for which

    delta_m=||(I-Pi0)(b0 h_m)||_Y>0.                    (1)

At least one exists by the preceding actual-field argument. This is an analytic definition of a physical direction, not a computed value or an independently selectable loading matrix.

For this h_m take the actual normal graph

    B_epsilon boundary={x+epsilon h_m(x)nu_B0(x):x in boundary B0},
    A_epsilon=A0, g_epsilon=g0.

For sufficiently small real epsilon, B_epsilon is a complete real analytic axial ball-like wall, is embedded and stays strictly outside A0. This follows by extending its small normal displacement to a compactly supported ambient map Id+V with ||DV||_infinity<1, equal to the identity near A0; the lower Lipschitz estimate |(Id+V)x-(Id+V)y|>=(1-||DV||)|x-y| proves injectivity, and the map preserves ball-like topology and connected exteriors. Choose displacement below half the actual A0--B0 gap. A0 and its source center are unchanged. The pair has no shared exposed walls.

On a fixed reference B0, let

    R_epsilon=U0(X_epsilon), Gamma_epsilon,j=V_j(X_epsilon).

These are actual physical traces in A0's fluid. The separated analytic collar of C111, applied to the SAME fixed fields and nearby analytic evaluation maps, gives differentiability in a fixed smaller positive-width Y. In particular

    R_0=0, R'_0=b0 h_m, Gamma_epsilon=Gamma0+O(epsilon).

The real Gram matrix of Gamma_epsilon remains invertible, so its orthogonal projection Pi_epsilon is differentiable. Differentiating (I-Pi_epsilon)R_epsilon at zero gives exactly (I-Pi0)(b0 h_m); the derivative of Pi multiplies R0=0. Hence

    dist_Y(R_epsilon,range_R Gamma_epsilon)
       >= |epsilon|delta_m/2>0                           (2)

for sufficiently small nonzero epsilon. No new phase or source center is chosen. Thus these perfectly lawful nearby physical residuals are NOT two-column residuals, even though their source is exactly the original auxiliary source at S0 and all modes are present.

Scope: (2) disproves an assertion that ALL small physical wall residuals inherit the SECTION identity R=-Gamma c. It does not say that a projected real solver cannot correct them. In particular it does not refute a new section whose residuals are special by construction.

The same examples satisfy the actual nonlinear Green flux from OFF_ZERO_FULL_PDE_DERIVATION_002. With A0 and g0 fixed, U0 does not change. Their weighted coefficient beta therefore satisfies

    beta'(epsilon)=-integral_Bepsilon h_epsilon
                    Im(conjugate(zeta0)e^-i chi0 R_epsilon)dS,
    beta'(0)=0.

Here h_epsilon is the actual normal speed of the graph family at epsilon. Thus beta stays nonzero for small epsilon and even changes only to second order at zero. Escape from the two-column class is not failure of the physical nonlinear flux class.

## Critical-width input test on actual wall motions

The complete real solver uses an OUTER width H and an INNER width

    sigma=H-D, D=log(1/Q0)>0.

Its exact normalizer divides physical row n+3 by a factor comparable to Q0^(n+1). C111's residual Y_rho has only a stated fixed positive rho. There is no assertion rho>D. Consequently a small Y_rho residual alone is not the input required for that full solver at positive sigma.

This issue is visible on actual same-source wall motions, not arbitrary coefficient sequences. For this width comparison work in the UNcentered meridian frame of the same S0, by undoing its single fixed translation and phase. This is a fixed coordinate identification, not a new state. Freeze a positive width H available in that old S0 meridian/normal proof, and any 0<rho<H on a common coordinate. Write btilde=e^-i chi0 partial_n Uhat0, b_R=R btilde, where R f=(zeta0 f^#-conjugate(zeta0)f)/(2iv). The old proof gives bounded multiplication by btilde and by b_R^-1 at the required widths, with b_R bounded away from zero on the full complex ellipse. For real h,

    R(btilde h)=b_R h,
    ||btilde h||_(H,1/4)>=C_H^-1 ||h||_(H,1/4),
    ||btilde h||_(rho,1/4)<=C_rho ||h||_(rho,1/4).          (3)

Take h_n a real zonal harmonic of degree n, scaled to have H-norm one. Then its rho-norm is exp(-(H-rho)n). It is a real analytic normal velocity of B0. The exact first residual for this physical perturbation is b0 h_n. Equation (3) implies

    ||R'_0[h_n]||_H / ||R'_0[h_n]||_rho
            >= (C_H C_rho)^-1 exp((H-rho)n).              (4)

Each direction can be scaled further so that the entire finite wall path remains inside every geometry and source margin; the ratio is unchanged. If an alleged uniform estimate ||R_epsilon||_H<=C||R_epsilon||_rho held on all those physical paths, differentiation at zero would contradict (4). Thus no such norm-upgrade estimate follows merely from physical realizability and small Y_rho residual.

This is a family proof for all degrees, not an executed sweep. It preserves the actual b0, source, A0 and complete response. It does not assert an unbounded inverse on a properly chosen residual space. It explains the exact missing width payment when a proposed chart feeds the C111 norm directly into a critical-width real solver.

## Precise classification

Two unsafe implications are ruled out: arbitrary small physical residual -> two-column SECTION residual; and small positive-width physical residual -> the larger critical-width forcing norm with a uniform constant. Neither was asserted in the correct C095/C105/C111 theorems. The positive route must use a new complete current-state real inverse on its genuine analytic input scale, together with actual re-solves and paid width loss. The following ACTUAL_CLOSURE_BUDGET_004 records that test; it does not claim its missing new inverse.
