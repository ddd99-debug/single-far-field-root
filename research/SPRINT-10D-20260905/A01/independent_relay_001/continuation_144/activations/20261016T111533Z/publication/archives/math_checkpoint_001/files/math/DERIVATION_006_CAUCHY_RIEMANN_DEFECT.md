# Actual source density as the exact holomorphy defect of the cut field

AUTHOR_RESEARCH. This is a new signed identity for the actual cut evaluations, not a claim that those evaluations are the post005 branch. It identifies an additional compatibility equation that a genuine successor must satisfy.

## 1. Full data and distributional conventions

Use the separate actual zero extensions V_E from DERIVATION_005, E=D,K, with

    (Delta_X+partial_a^2+kappa^2)V_E=mu_E,
    mu_E=q_E delta_GammaE.                              (H1)

These distributions contain the COMPLETE original wall, with the material-to-fluid sign. For the full sharp use the conjugate real source density and p^-; do not conjugate at the same complex target. For the actual compact shell,

    V_D-V_K=E_shell,   mu_D-mu_K=L E_shell.              (H2)

Let A=Delta_X+kappa^2. The entire operator functions

    C(t)=cosh(t sqrt A),  S(t)=sinh(t sqrt A)/sqrt A

mean the finite-propagation Wick wave operators, defined by the kernel in DERIVATION_003/005. Thus no spectral branch or threshold mode is removed. Distributionally on (X,a,t), t>0, put

    W_E=C(t)V_E+i S(t)partial_a V_E.                   (H3)

At a critical height, (H3) is the joint distribution; the symmetric representative on that height is the one fixed in005. Distributional derivatives below include the jumps in a at planar source patches. We do not differentiate their assigned midpoint values as though they were a smooth function.

## 2. Exact Cauchy–Riemann defect

Set D_c=partial_t-i partial_a. Direct differentiation, commuting constant-coefficient operators, gives

    D_c W_E
       =A S(t)V_E+i C(t)partial_a V_E
                      -i C(t)partial_a V_E+S(t)partial_a^2 V_E
       =S(t)mu_E.                                      (H4)

With w=a+it, D_c=-2i partial_bar(w), so equivalently

    partial_bar(w) W_E=(i/2) S(t)mu_E.                  (H5)

For a regular height, the right side is the explicit causal source integral

    S(t)mu_E(X,a)
      =integral_(GammaE intersect {v3=a})
          K_kappa(t,|X-V|) q_E(V,a)
                   /|grad_GammaE v3| d ell(V).         (H6)

This is the coarea disintegration of q_E delta_GammaE and not an independently assigned line density. At critical heights use the full distribution (H4), including any atom in a. All mass, angular modes, surface multiplicity and signs remain.

The same defect is independent of which kernel phase labels the specified cut: it is the same geometric root jump, with the corresponding actual q_E or conjugate q_E. This is exactly where the anti-invariant kernel contributes. In particular a nonzero source curtain S(t)mu_E cannot be dropped by relabeling the specified cut as a holomorphic period.

For the ACTUAL relative cut R=W_D-W_K the formula becomes

    D_c R=S(t)(q_D delta_GammaD-q_K delta_GammaK).       (H7)

Thus both the cut and its holomorphy defect are constrained by the SAME shell field. This is stronger bookkeeping than treating the two densities as independent loadings, but it still only controls their difference.

## 3. Exact equation for the correction of an actual holomorphic germ

On a region where the same actual U_sigma has already been supplied, let H_E=U_sigma-W_E. The holomorphic germ satisfies D_c U_sigma=0. Therefore

    D_c H_E=-S(t)mu_E.                                 (H8)

It also satisfies the homogeneous Wick wave equation, with the complete initial/wall data displayed in DERIVATION_005. Subtracting (H8) for D,K reproduces H_D-H_K=-R with its exact defect (H7). No additional free source, arbitrary homogeneous correction or newly stipulated plane coefficient has been introduced.

Equation (H8) explains why the causal correction need not itself be holomorphic at a source cut even though U is: its nonholomorphic part must cancel the precisely signed physical source curtain. Describing H as an analytic cycle period there without paying this cancellation would be false whenever the right side of (H8) is nonzero.

## 4. A local all-variable criterion for a specified cut to become a genuine germ

There is a useful conditional converse which concerns W itself, not its equality with the desired post005 label. Suppose S(t)mu_E=0 distributionally on an open set O of the FOUR real variables (X1,X2,a,t). Then (H4) gives D_c W_E=0 there. Its wave equation gives

    (partial_t^2-Delta_X-kappa^2)W_E=0,
    (partial_a^2+partial_t^2)W_E=0.

Consequently it satisfies the strictly elliptic analytic equation

    (Delta_X+2 partial_a^2+partial_t^2+kappa^2)W_E=0.    (H9)

Indeed substituting the first equation makes the left side twice the second one. Scaling a and adding one real variable with the exponential factor exp(kappa s) reduces (H9) to the harmonic equation. Interior mean-value derivative bounds therefore give real analyticity jointly in all four variables, by the same elementary argument used in packet002. The Cauchy–Riemann equation makes the analytic extension independent of bar(w). Complexifying X1,X2 now yields a FULL three-complex-variable local germ solving the original Helmholtz equation.

The converse is immediate: if this specified W has such a holomorphic germ, D_c W=0, and hence S(t)mu_E=0 on that neighborhood. Thus (H4) is an exact local compatibility test, not merely a scalar restriction on the escape curve. Vanishing at one target point alone is insufficient; an open four-real-variable neighborhood is required.

Even when this test holds, it does NOT identify the germ with the branch obtained by continuing U along the zero wall. Equality on an already paid connected overlap is still required. In particular the far principal cut passes the test by finite propagation, but its equality with the post005 branch remains precisely the unproved label transition.

## 5. Scope and next concrete use

The formula supplies a route-specific actual constraint: any proposed correction or relative chain must reproduce (H8), not just a kernel deck sign or a scalar wall zero. It rules out an unpaid holomorphic reset of the symmetric source cut when the actual source curtain is present. It does not rule out a legitimate correction and does not refute T_QN.

First unproved arrow remains an actual larger successor germ with its common correction controlled. A next construction would have to cancel the specific curtain (H8), preserve the zero-wall germ on a paid overlap, and retain all initial, wall and characteristic footprint terms. No claimed arrival, bounded core, or strict product budget follows just from (H9).

Dependencies: exact distributional equation for the same physical V_E; complete wave kernel and full plane term of003/005; constant-coefficient differentiation; coarea on a regular level; elementary harmonic interior analyticity. No external theorem search result or numerical calculation is carrying this identity.
