# R002 A: actual wall evolution and the remaining source-specific gap

RH_MODE=RETHLAS_ONLY. Author derivation. This is a geometry-dependent continuation attempt after the independent time-reversal freeze. It is not claimed as N2 exclusion.

## Statement, geometry and spaces

Fix the original k,d,p and a smooth strictly nested Jordan pair. A smooth annulus diffeomorphism supplies a smooth foliation by nested Jordan walls Gamma_t, 0<=t<=1. After tangential reparametrization their motion is pure material-outward normal motion x_dot=h_t nu_t with h_t>0. No intermediate shape need be a zero wall of the original endpoint field. At every t let U_t=p+s_t be the actual scattering solution, and let q_t=partial_nu U_t be its actual full-wall source.

Let Lambda_t be the outgoing exterior DtN map on Gamma_t, with normal from material to fluid. It maps H^(1/2) to H^(-1/2); all calculations below are made on smooth boundary data and extend in the appropriate weak operator spaces. Exterior uniqueness makes Lambda_t well defined for every k>0, independently of every interior Dirichlet or Neumann resonance. In normal transported coordinates let kappa_t=div_Gamma nu_t, positive on a circle, so that the arclength Jacobian J_t satisfies J_dot=kappa_t h_t J_t.

The complete geometric compatibility is

    q_t=(partial_nu-Lambda_t)p,                                (E1)
    q_dot=-Lambda_t(h_t q_t)-kappa_t h_t q_t,                    (E2)
    Lambda_dot=-Lambda_t h_t Lambda_t
               -div_Gamma(h_t grad_Gamma)-k^2 h_t
               -kappa_t h_t Lambda_t.                          (E3)

Unlike positivity of an abstract scattering generator, (E1)-(E3) contain the actual embedding, curvature, tangential metric and the original fixed plane wave. They hold along the entire foliation. The proof and the precise unsuccessful closure attempt follow.

## Differentiability and the source law

Smooth deformation can be pulled back by a diffeomorphism that is the identity outside a large fixed circle. On the fixed truncated exterior, the exact outgoing circle DtN condition is unchanged. The coefficients of the pulled-back elliptic operator and its zero trace depend smoothly on t. Its invertibility follows from exterior outgoing uniqueness and the Fredholm variational formulation; locally, differentiating the inverse identity gives smooth dependence on t. Repeating this for smooth boundary data supplies the classical derivatives used here. This route does not use a pure single-layer inverse at a resonant interior eigenvalue.

The actual scattered field has boundary value -p. Hence its normal derivative is -Lambda_t p, proving (E1). Differentiating U_t(x_t)=0 gives the Eulerian shape derivative

    dot U_t|Gamma_t=-h_t q_t.

Because p is fixed, dot U_t=dot s_t is outgoing, and therefore its normal derivative is -Lambda_t(h_t q_t). The material derivative of the normal derivative is

    q_dot=partial_nu dot U+h partial_nu^2 U+dot nu dot grad U.

Here dot nu=-grad_Gamma h, while grad U=q nu on the zero wall, so the last term is zero. The boundary decomposition of the PDE is

    partial_nu^2 U+kappa partial_nu U+Delta_Gamma(U|Gamma)+k^2 U=0.

Its trace gives partial_nu^2 U=-kappa q, proving (E2). The incident field has not been differentiated in input direction and no additional response has been measured.

## Derivation of the full DtN Riccati law

Fix a smooth transported Dirichlet datum f, and let v_t be the outgoing solution with trace f. Its Eulerian derivative has boundary value -h Lambda f. Differentiating its normal trace gives

    Lambda_dot f
      =-Lambda(h Lambda f)+h partial_nu^2 v
                         -grad_Gamma h dot grad_Gamma f.

The PDE now gives partial_nu^2 v=-kappa Lambda f-Delta_Gamma f-k^2 f. Inserting it yields exactly (E3), including the curvature term and the tangential divergence. This sign can be checked on expanding circles: Lambda_m(r)=k H_m'(kr)/H_m(kr) satisfies the corresponding scalar Bessel Riccati equation.

For comparison in a fixed L2 measure, put

    L_t=J_t^(1/2)Lambda_t J_t^(-1/2),
    qhat_t=J_t^(1/2)q_t, c_t=kappa_t h_t/2.

Then

    qhat_dot=-(L_t h_t+c_t)qhat_t,
    L_dot=-L_t h_t L_t
          -J_t^(1/2)div_Gamma(h_t grad_Gamma)J_t^(-1/2)
          -k^2 h_t-c_t L_t-L_t c_t.                            (E4)

The half-density form displays exactly which lower-order terms would be lost by treating a wall trace as a freely evolving angular vector.

## Complete boundary-to-angular factorization

Let G_t map outgoing Dirichlet boundary data f to its far field in the original normalization. Let N_t map a mathematical incident angular density g to the actual total-field normal derivative. These are operator definitions, not additional observed illuminations. The complete source Green identity, with beta=1/(4 pi), gives

    <f,N_t g>_Gamma
       =<G_t f,g>_S1-i beta<G_t f,mathcal F_t g>_S1
       =<G_t f,S_t g>_S1.

All inner products here are linear in the first variable. Thus

    N_t=G_t^* S_t,    N_t N_t^*=G_t^*G_t.                       (E5)

The outgoing flux at infinity gives

    Im <Lambda_t f,f>_Gamma=||G_t f||_2^2/(8 pi),
    Im Lambda_t=(1/(8 pi))G_t^*G_t.                             (E6)

No three-dimensional constants occur. Positivity in (E6) is strict for nonzero f by outgoing uniqueness. This is the actual boundary factorization, including its fixed source, rather than an arbitrary positive angular generator.

## The attempted nonreturn argument and its exact limit

The proposed route was to combine (E1)-(E6) and h_t>0 to obtain a Lyapunov quantity for the original incoming atom, whose strict change would contradict S_1 delta_d=S_0 delta_d. This would exclude complete N2 without an annulus nonresonance assumption.

The formulas do not yet give such a quantity. For example, differentiating the actual source norm in the transported boundary measure gives

    d/dt integral_Gamma_t |q_t|^2 ds
      =-2 Re integral_Gamma_t conjugate(q_t)Lambda_t(h_t q_t)ds
       -integral_Gamma_t kappa_t h_t |q_t|^2 ds.                (E7)

There is no proved sign for this full expression on arbitrary smooth Jordan geometry and arbitrary k. Its imaginary part cannot replace its real part: (E6) controls radiated flux, whereas (E7) contains the reactive real part and curvature. Nor would monotonicity of this wall norm alone be enough, because equal endpoint far-field columns do not identify the norms on two different walls.

More decisively, `PHYSICAL_REGULARITY_BOUNDARY_002.md` supplies a complete actual nested pair with a singular composite source g_M for which the endpoint scattering vector returns. Its geometry, sources and exterior operators satisfy (E1)-(E6). Thus no argument using these equations as a no-return principle for EVERY distribution can be valid. The sole-atom structure and its independent second real phase are indispensable, not an optional strengthening after geometric operator control.

This does not refute a no-return theorem specifically for delta_d. That theorem is still the first unpaid implication. The above calculation identifies the precise physical information absent from the abstract stress models, but has not converted it into a source-specific sign or invariant. It is not offered as a new solution merely because it rewrites the problem dynamically.

## One first open arrow

Prove an atom-specific global nonreturn/exclusion principle for the actual coupled wall-source evolution (E1)-(E6), permitting all resonant shell modes and all physical returns for composite standing-wave sources.

The original exact source recurrence on a single enclosing physical circle remains in force throughout. No incoming-direction derivative, frequency derivative, additional observed plane wave, convexity, simple spectrum or smallness is assumed.

## Reproducibility and outcome

Differentiate the zero-wall identity and the fixed transported Dirichlet problem; verify the normal and arclength variation formulas; insert the boundary decomposition of the Helmholtz operator; then reproduce the full source Green and flux pairings using beta=1/(4 pi). Native and web retrieval are preserved in raw/search_003.json and raw/web_003.json. A returned shape-expansion theorem imposed extra interior nonresonance, so it was not imported; the exterior pullback argument above avoids that hypothesis. No computational or numerical claim is made.

Terminal verdict: CHECKPOINT.
