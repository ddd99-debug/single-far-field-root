# Complete scoped statement: self-consistent stationary Hessian tests and an actual degeneration test

Fix the original k>0 and d in S2 FIRST, and p(x)=exp(ik x dot d) with coefficient one. Let A,B,C be nonempty bounded open obstacles in R3 with one-sided C-infinity boundaries, closure(A) compactly contained in B and closure(C) disjoint from closure(B). Assume Omega=B minus closure(A) is connected and smooth, and the exteriors of A, B, C, A union C and B union C are connected. No connectedness of any obstacle or boundary is assumed. Let E be the COMPLETE complex Dirichlet eigenspace at k^2 on Omega, N(E) its outer normal-trace image on Gamma_B, and Q the L2(Gamma_B;C) orthogonal projection onto N(E)^perp. A,B,E,N(E),Q remain fixed as C moves.

Let U=U_(B union C)=p+s be the ACTUAL sound-soft field, with outgoing scattered part s and total trace zero on EVERY boundary component. Put G=partial_nuB U, z=QG, J(C)=||z||^2/2. All normals point from solid into fluid. Let v be the ACTUAL outgoing homogeneous solution with boundary traces conjugate(z) on B and zero on C. Write g=partial_nuC U and q=partial_nuC v. All operators below include the entire B/C geometry and every interaction. Controls are real smooth normal graphs on C, realized by ambient diffeomorphisms fixing A,B and infinity. At a stationary C, H_C(rho) denotes the complete second derivative of J along that graph, including the positive squared first-response term.

## I. Regular zeros force an actual stationary saddle

Suppose z!=0 and J is stationary under EVERY real smooth C normal control. If x0 in Gamma_C satisfies g(x0)=0 and the surface differential of (Re g,Im g) is invertible at x0, then EVERY neighborhood of x0 contains a real smooth compactly supported rho for which H_C(rho)<0. One such fixed rho gives J(C_t)<J(C) for every sufficiently small t!=0 of either sign, with actual original-admissible C_t and the same unit incident plane.

Consequently a nonzero stationary configuration with nonnegative complete Hessian in every real direction has no such regular zero of g. No assertion that regular zeros must exist, or that degenerate zeros obey this conclusion, is made.

## II. A complete contour inequality inside a surviving phase-locked band

Continue to assume z!=0 and full stationarity. Suppose a connected closed smooth curve Gamma in Gamma_C has an annular neighborhood V where g!=0, a smooth real phase theta with g=R exp(i theta), R>0, and theta:V -> (theta0-a,theta0+a) has connected compact regular level curves with Gamma={theta=theta0}. Suppose the actual q on V has q=i beta(theta) conjugate(g), where beta is real smooth and beta'>=0. These are the surviving local phase-lock hypotheses; no such actual stationary band is asserted to exist.

Let kappa=|grad_GammaC theta| on Gamma. Let K_BC(y,x) be the full outgoing Dirichlet-to-normal kernel from C to B with zero B data, and F_C(omega,x) the full outgoing far-field kernel for the same boundary solve, with the exp(ikr)/r normalization. For real a in C-infinity(Gamma) define

    (K_Gamma a)(y)=integral_Gamma K_BC(y,x) a(x)/kappa(x) ds_x,
    (F_Gamma a)(omega)=integral_Gamma F_C(omega,x) a(x)/kappa(x) ds_x.

Use gradient-flow coordinates (s,t) on V, where s is arclength on Gamma and t=theta-theta0. Fix a nonnegative real chi in C_c^infinity((-1,1)) with integral chi=1. For small delta>0 set

    rho_delta(s,t)=a(s) chi(t/delta)/(delta R(s,t)),

and extend by zero outside V. Each rho_delta is a genuine finite smooth real direction. Then the COMPLETE objective Hessian has the exact limit

    lim_(delta->0) H_C(rho_delta)
       = ||Q K_Gamma a||_L2(B)^2
         + beta'(theta0)/pi * ||a||_L2(Gamma)^2
         - 2 k beta(theta0) ||F_Gamma a||_L2(S2)^2.          (L)

All other boundary/source/radiation terms are retained in the two full kernels. In particular the imaginary DtN term is not discarded. If the right side is negative for one real smooth a, a fixed sufficiently small delta yields an actual admissible strict descent for every sufficiently small nonzero graph parameter of both signs. Therefore a stationary configuration with nonnegative full Hessian must satisfy (L)>=0 for every such contour and every real a.

Equivalently, on the REAL Hilbert space L2(Gamma),

    beta'(theta0)/pi >= sup spectrum
        [2 k beta(theta0) F_Gamma^* F_Gamma - K_Gamma^* Q K_Gamma],

where adjoints are real Hilbert adjoints. This is a necessary global-kernel test, not a sufficiency theorem for the full Hessian. For beta(theta0)<=0 it supplies no new obstruction beyond beta'>=0. No line-supported deformation or limiting obstacle is asserted to be admissible.

## III. An actual shell family with vanishing relative derivatives but no stationary small-sphere seed

There is a concrete instance of the exact shell system above with a positive residual limit and the following properties. Set a0=1/k, b0=a0+pi/k, A=B_(a0)(0), B=B_(b0)(0). Then E is exactly span{sin(k(r-a0))/r}, N(E) is the constant B traces and Q removes precisely those constants. For the ACTUAL field of B alone let G0=partial_nuB U_B, z0=QG0 and J0=||z0||^2/2. Then J0>0.

There are a compact angular patch K subset S2 with nonempty interior and -d not in K, R0>0, epsilon0>0 and c0>0 such that for EVERY omega in K, R>=R0 and 0<epsilon<epsilon0, the actual objective at C=B_epsilon(R omega) obeys

    |partial_epsilon J|^2
      + |partial_R J/[epsilon k(1+d dot omega)]|^2 >= c0/R^2.   (R)

Thus this complete physical family has NO exact stationary point for all real C-shape directions: radius and radial-center variations cannot both vanish. This excludes only the displayed attempted seed family, not arbitrary C or an original pair.

Nevertheless fix any one c=R omega from this set. For smooth real h in a sufficiently small C^(6,1/2)(S2) ball, let K_h have radial boundary (1+h(eta))eta and C_(epsilon,h)=c+epsilon K_h. The actual scalar objective, pulled back to this reference graph, has a C2 extension on that Banach ball and

    ||J(epsilon,.)-J0||_C2 <= C epsilon.                    (D)

Here the C2 norm includes the function, first derivative and second derivative operator norms on the fixed reference space. All smooth h give actual original-admissible obstacles. Therefore actual objective values approach positive J0 while all unit-reference first and second derivatives vanish uniformly. This is NOT exact stationarity or Hessian nonnegativity at a positive epsilon. Physical control size is epsilon times reference size, reach/component volume collapse, and the limiting original pair A,B has positive mismatch. Fixed support and positive B/C separation do not prevent this failure of a derivative-to-endpoint inference.

## Exact scope

These are supporting physical tests of mechanism P. A regular-zero saddle, a contour inequality, an actual failed stationary seed and a degenerate chart limit do not prove that every nonzero stationary residual is unstable, do not establish or exclude a positive-residual local minimum in general, and do not provide controlled descent to an exact whole zero boundary. The complete original uniqueness/counterpair alternative remains UNRESOLVED. No original formalization or original-scope terminal audit is claimed.
