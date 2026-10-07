# Exact real cross-wall adjoint and the first kernel test — AUTHOR_RESEARCH

Let B,C have disjoint closures, smooth one-sided boundaries, connected whole exterior G, and actual U=p+s for the fixed unit plane. Put Gamma_B=boundary B, Gamma_C=boundary C, with solid-outward normals nu. All components are included. Let w be the unique outgoing homogeneous solution with traces (0,-rho g_C), g_C=partial_nu U, for real smooth rho on the whole controlled C. B is fixed, so its full normal derivative variation is T rho=partial_nuB w. There is no omitted moving-B normal or transport term in this fixed-B test.

For smooth complex z on Gamma_B, let v_z be outgoing homogeneous on G with traces (conjugate(z),0). On a truncation by S_R Green's bilinear identity is

    0 = integral_S_R (v_z partial_r w-w partial_r v_z)
        - integral_(Gamma_B union Gamma_C)(v_z partial_nu w-w partial_nu v_z).

For two outgoing fields the leading ik terms cancel and the infinity integral tends to zero. The identity is BILINEAR; replacing v_z by an incoming conjugate without changing the trace conventions would be wrong. Thus

    integral_B conjugate(z) T rho
      = integral_C w partial_nu v_z
      = -integral_C rho g_C partial_nu v_z.

Taking real parts gives exactly the proposed sign. If Q is complex L2 orthogonal projection away from the full finite-dimensional N(E), z in N(E)^perp pairs with QT in the same way. Smooth real controls supported in arbitrary small C patches show that the real annihilator condition is exactly

    Re(g_C partial_nu v_z)=0 on ALL Gamma_C.

There is no division by g_C. At its zeros the identity remains valid and imposes no pointwise division-based constraint. Sobolev extensions follow only in spaces for which the trace solve and multiplication are bounded; smooth formulas themselves do not identify a bounded nonlinear shape inverse. The exterior trace solve with data on C separated from B is smoothing at B. This familiar fact alone is not the intended principal result.

## First hostile test: arbitrary complex loading is not real shape control

If one allowed arbitrary complex f on C instead of -rho g_C, annihilation would impose partial_nu v_z=0 on C, then exterior Cauchy uniqueness would give v_z=0 and z=0. For REAL rho the only condition is Re(g_C partial_nu v_z)=0. The stronger condition does not follow. On any patch where g_C is nonzero the allowed ratio is partial_nu v_z/g_C_bar purely imaginary, with an unknown REAL multiplier; it need not be constant. This local algebra does not construct an outgoing adjoint, a physical field or a counterpair.

## Second hostile test: constant multiplier is already impossible

If partial_nu v_z=i a conjugate(g_C) on an entire nonempty open C patch for a fixed real a, then v_z and i a conjugate(U) have equal zero Dirichlet and equal normal Cauchy data there. Their difference extends by zero across the patch as a homogeneous distribution and vanishes by elliptic analyticity. Hence v_z=i a conjugate(U) throughout connected G. If a is nonzero, the right side has a nonzero incident plane and is not outgoing, whereas v_z is outgoing. Evaluating along far rays (or incoming decomposition) gives a contradiction. Thus a=0, then z=0. This leaves VARIABLE multipliers completely open; it is not a kernel classification.

## New unresolved input

To use the adjoint for exact shell matching one must understand actual outgoing solutions with that variable real multiplier, or derive an alternative exact correction criterion. Neither complex Runge density nor the fixed-plane optical tangent/chord result supplies this. A target in N(E) is not known to be the Cauchy data of an admissible physical field on the same C; using it as such would circularly assume the desired endpoint.
