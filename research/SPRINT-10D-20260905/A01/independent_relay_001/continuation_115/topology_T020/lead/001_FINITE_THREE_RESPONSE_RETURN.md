# Finite three-response decomposition and complete cubic test

Author-side lead derivation, C115. This uses the shared ACTUAL_RESIDUAL_AND_FRAME.md and the exact incident-linearity identity C114 author C006. It is not a new state, inverse, or accepted theorem. All derivatives below require a common paid positive-width domain for the complete physical maps; their boundedness is not proved by this algebra.

Let t*=t0, eps*=1-t*, v=(v_xi,u1,kappa) be the complete old graph tangent, and xi(s)=xi*+s v_xi, u(s)=u*+s u1, chi(s)=chi*+s kappa. Let a=1/eps*. For EACH current geometry xi(s), solve its own whole exterior and pull back its own outer wall. Define

    F(s)=exp(-i chi*) M_xi(s) I*/zeta*,
    P(s)=exp(-i chi*) M_xi(s) p/zeta*,
    H(s)=M_xi(s) h/zeta*.

Here I*=eps* exp(i chi*)(m+zeta* h)+t* p. All three are complete physical responses, not adjustable loads. In particular F(0)=0 but F(s) is not zero on a moved geometry. Direct linearity, with NO t-dependent output rescaling, gives exactly

    Rpred(s)=(1-a s)F(s)+alpha(s)P(s)
                         +u1 s(eps*-s)H(s),                 (1)
    alpha(s)=(t*+s)exp(-i kappa s)-(1-a s)t*.

This follows by expanding the actual source before applying the current M_xi(s); it does not compare an unknown field across solid regions. Centering is a subsequent physical translation with the exact C110 source/field phase and barycenter, not an independent column.

For Fj=F^(j)(0)/j! and likewise Pj,Hj, the first alpha coefficients are

    alpha1=a-i t* kappa,
    alpha2=-i kappa-t* kappa^2/2,
    alpha3=-kappa^2/2+i t* kappa^3/6.

If the complete physical maps are C3 in the fixed output space, (1) yields

    Q2=F2-a F1+alpha1 P1+alpha2 P0
                         +u1 eps* H1-u1 H0,                (2)
    Q30=F3-a F2+alpha1 P2+alpha2 P1+alpha3 P0
                         +u1 eps* H2-u1 H1.                (3)

Equation (2) contains moving inner scattering, outer evaluation and chart acceleration through F2/P1/H1. Equation (3) similarly contains all geometry-source cross terms. Terms with i must stay INSIDE every real compatibility map.

## Signed calibration at the actual anchor

On the full OLD reduction domains in C114 packet002/DEFINITIONS, K=pi_c T^-1 F_reduction is REAL-linear. At a full zero the complete geometry differential is -E(a0 hA)+b0 hB. The projection kills b0 hB; T^-1 of the remaining full image is (hA,0). Thus K D_xi R=0 for actual admissible geometry tangents. Differentiating the actual augmented section gives K D_lambda R=-t* G, G=D_lambda(c_sec/t)|*. These statements still require every old inverse/gauge/constant recovery premise; they are not new-domain solvability.

The fixed-X affine source and R*=0 give R_t=P0/eps*. From Jv+R_t=0 and the preceding identities,

    K P0=eps* t* G lambda',
    K(i P0)=G e_chi.                                  (4)

The second equality follows from the TRUE phase column R_chi=-i t* P0 and t*>0, not from complex linearity of K. Consequently the source-only cubic term obeys

    K(alpha3 P0)=t*[-eps* kappa^2 G lambda'/2
                                      +kappa^3 G e_chi/6]. (5)

This is a joint phase/source cancellation in one term. It does NOT bound (3): F3, P2, P1, H2 and H1 have not disappeared. No conclusion of divergence or impossibility follows from a triangle estimate which loses (5).

For the ACTUAL old graph, with a*=X'' and b*=X''', differentiating its full zero equation three times gives, because R_tt=0,

    J b*+3(R_XX[v,a*]+R_Xt[a*])+6 Q30=0.

Applying FIXED K therefore gives

    K Q30=(t*/6)G lambda''' 
                      -(1/2)K(R_XX[v,a*]+R_Xt[a*]).       (6)

This is only an old-graph identity. The mixed curvature return in (6) is a concrete remaining term; (6) does not prove it nonzero, small, or outside the range. It cannot be discarded by citing the second-order cancellation K Q2=(t*/2)G lambda''.

## Finite remainder, with its real obligation visible

For r(s)=Rpred(s), r(0)=r'(0)=0. If r is C3 on the entire actual segment in a fixed strong output space, the exact Banach-valued Taylor formula is

    r(s)=s^2 Q2+s^3 Q3(s),
    Q3(s)=(1/2) integral_0^1 (1-theta)^2 r'''(theta s) dtheta.

Thus ||Q3(s)|| <= sup_segment ||r'''||/6, and the analogous bound for K Q3 uses the SIGNED actual K r''' inside the supremum. Writing this supremum is not paying it. Author A is checking the complete physical third derivatives and widths; B the complete signed return; C the real correction/margins. No numerical scattering or symbolic program was used to derive (1)-(6).

Nearest prior: C114 C006 already gives the finite response decomposition before specializing the predictor. C111 gives the old analytic graph and complete section-generated correction only. C112 rejects arbitrary predictor membership in two Gamma columns. Equations (2)-(6) are STANDARD/OLD_COROLLARY calibration, not claimed novelty or new protected range. The main unresolved task is a useful full finite signed-return estimate together with actual nonlinear real correction beyond the old coverage.
