# Exact real-source test on the current predictor walls

Lead AUTHOR_RESEARCH. This tests the actual finite compatibility equation, not arbitrary complex loading. It uses the same fixed OLD K and G at X*=S(t0). It does not assert that satisfying two extracted coordinates solves the full wall equation. It is elementary finite algebra applied to complete physical responses, not a new theorem or new inverse.

Fix a particular lawful predictor geometry xi=xi_pred(s), t=t0+s in (0,1), and its nominal real u_p,chi_p. All full fields and pullbacks are computed on that CURRENT geometry. Let k=G^-1 K (real-linear), and define real vectors in R^2

    r=k R(xi,u_p,chi_p,t),
    B=k(M_xi h/zeta*),
    C=k(exp(-i chi_p)M_xi p/zeta*),
    D=k(i exp(-i chi_p)M_xi p/zeta*).

The true physical finite source change u=u_p+d, chi=chi_p+theta, c=0 gives exactly

    k R_new=r+(1-t)B d+t[(cos theta-1)C-sin theta D].    (1)

This keeps the same original plane and the actual two real auxiliary parameters. The fixed output normalization accounts for the displayed phase dependence; the physical auxiliary source itself also changes. All angular modes enter B,C,D,r through M_xi and K. There is no complex linearity assumption on k.

Suppose B is nonzero and write det for the real oriented two-dimensional determinant. Put

    c=det(B,C), d0=det(B,D), e=det(B,r)/t.

Then (1)=0 is equivalent to

    c cos theta-d0 sin theta=c-e,                    (2)
    d=- B dot {r+t[(cos theta-1)C-sin theta D]}
                                                  /[(1-t)|B|^2]. (3)

Proof: take determinant with B to obtain (2). Once it holds, the bracket in (3) is parallel to B; (3) cancels it. Therefore, when c^2+d0^2>0, some real phase solves the EXTRACTED equation exactly iff

    |c-e| <= sqrt(c^2+d0^2).                         (4)

If c=d0=0 the phase equation instead requires e=0; the generic criterion cannot be divided by its vanishing amplitude. If B=0 use the original vector equation (1), not (2)-(3). Equality in (4) is a phase fold; a local correction near theta=0 needs its own branch/margin, not merely global existence of a phase.

At the actual anchor, with eps*=1-t0 and lambda'=(U,Cphase), the previously reconstructed complete source identities give

    B0=-(t0/eps*)e_u,
    C0=eps* t0 lambda',
    D0=e_chi,
    det(B0,D0)=-t0/eps* !=0.

Thus the old root has the expected local real source rank. This does NOT establish the corresponding determinant at the moved geometry. In particular the true finite quantities to control are the changes in B, C, D and r from the current two-wall solve, not a seed two-by-two matrix.

The nonlinear source correction has the exact vector remainder

    N(theta)=t[(cos theta-1)C+(theta-sin theta)D],
    |N(theta)| <= t(|C| theta^2/2+|D| |theta|^3/6).

This is a complete source remainder at fixed CURRENT walls; it is not the complete joint wall/source remainder. At the anchor C0 has a t0 factor, while D0 has not; this distinction is lost by treating k as complex-linear. Changed geometry need not preserve the factor without a quantitative estimate. The actual source norms, allowed u interval, physical center, flux coefficient and subsequent shape correction all remain to be paid.

## Exact gap exposed by this test

For the proposed affine geometry, no complete estimate has yet located the four actual vectors r,B,C,D in a region satisfying (4), a lawful local phase branch, the u compact budget (3), and full high/constant-row correction simultaneously beyond tau_old. Even if (4) held, k R_new=0 would leave an infinite-dimensional residual. C112's failure of the two-Gamma residual inference still applies. The actual high solver and its nonlinear feedback can change these vectors and must be incorporated, not applied afterward as an independent fixed point.

This test does not exclude a joint correction and does not require an inverse on an entire unrelated parameter cylinder. It gives a concrete finite-source criterion to combine with B's whole signed return and A's complete analytic response bound. Classification: STANDARD algebra / AUTHOR mechanism test; no new attained state, protected range or original-plane endpoint.
