# Concentrating actual real controls on a closed phase contour

AUTHOR_RESEARCH. This is a new test of the FULL Hessian within a surviving phase-locked band, not a repetition of the flat high-frequency null-symbol model.

Use actual U,z=Q g_B,v_z,g,q as before. Suppose a compact connected regular phase contour Gamma has an annular neighborhood V in C with g nonzero, a smooth phase theta, and connected level circles. Assume stationarity and the surviving phase-lock db=lambda dtheta, lambda>=0 there. Then b=beta(theta) on V. Put theta0=theta|Gamma and kappa=|grad_GammaC theta|>0 on Gamma. Let s be arclength on Gamma and use the flow of grad(theta)/|grad(theta)|^2 for transverse coordinate t=theta-theta0. The area measure is j(s,t)dsdt with j(s,0)=1/kappa(s).

For a real smooth amplitude a(s), and a real compactly supported smooth chi with integral chi=1, choose the ACTUAL real normal direction

    rho_delta(s,t)=delta^-1 chi(t/delta) a(s)/|g(s,t)|.

For each delta>0 small this is a finite smooth real control on V. It is not a limiting obstacle. Its first-response Dirichlet datum on C is minus h_delta, where

    h_delta=rho_delta g=delta^-1 chi(t/delta) a(s) exp(i(theta0+t)).

Let K_BC be the full outgoing cross DtN kernel and F_C the full far-field kernel for C Dirichlet data with zero B data. Define the exact smoothing line operators, including all B/C interactions,

    (K_Gamma a)(y)=integral_Gamma K_BC(y,x) a(x)/kappa(x) ds_x,
    (F_Gamma a)(omega)=integral_Gamma F_C(omega,x) a(x)/kappa(x) ds_x.

They are restrictions of kernels of actual full boundary solves, not independently prescribed fields. Distributional concentration only calculates limits of actual smooth-control Hessians. Then

    QJ1(rho_delta) -> -exp(i theta0) Q K_Gamma a in L2(B).

The full second-response form splits using the REAL and IMAGINARY kernels of Lambda_CC. Its real-kernel part is

    integral integral [b(y)-b(x)] sin(theta(y)-theta(x))
        f_delta(x) f_delta(y) Re K_CC(x,y) dS_x dS_y,

where f_delta=delta^-1 chi(t/delta)a(s). Its imaginary part is

    -integral integral [b(x)+b(y)] cos(theta(y)-theta(x))
        f_delta(x) f_delta(y) Im K_CC(x,y) dS_x dS_y.

The imaginary kernel is smooth. The exact radiation identity for the WHOLE DtN gives its limit as -2 beta(theta0) k ||F_Gamma a||^2. The positive first-response cost tends to ||Q K_Gamma a||^2.

The real-kernel term is concentrated on the diagonal of Gamma. Write u=s'-s and Delta=t'-t. Its leading local contribution uses

    [beta(theta0+t')-beta(theta0+t)] sin(Delta)
         =beta'(theta0) Delta^2+O(delta Delta^2),
    Re K_CC=1/(2pi dist(x,y)^3)+O(dist^-2(1+|log dist|)),
    dist^2=u^2+Delta^2/kappa(s)^2+lower local metric terms.

The crucial integral is exact:

    integral_R Delta^2/[2pi(u^2+Delta^2/kappa^2)^(3/2)]du=kappa^2/pi.

The two area factors 1/kappa cancel this kappa^2. After integrating the two normalized chi factors, the proposed complete limit is

    lim_(delta->0) J''(rho_delta,rho_delta)
      = ||Q K_Gamma a||^2
        + beta'(theta0)/pi * integral_Gamma a^2 ds
        - 2 beta(theta0) k ||F_Gamma a||^2.                 (PC)

A rigorous dominated/local-kernel estimate is still to be written: split off a fixed diagonal strip, use the displayed inverse-cube kernel and coarea coordinates, then estimate the order-zero remainder after multiplication by Delta^2. This must not be replaced by the principal symbol alone. The full diagonal distribution is already controlled because the exact symmetric double-commutator has order minus one; no missing delta multiplication may be assumed away.

If (PC) is established, a negative value for ONE real smooth a yields a fixed small delta with negative complete Hessian and then an actual admissible finite descent. Conversely full semistability would impose the global spectral inequality (PC)>=0 on every such contour and every real a. This retains the actual residual, fixed shell Q and the full radiation/cross-wall kernels. It is stronger than beta'>=0, but does not assert the inequality always fails.

The controls have C^m cost O(delta^(-m-1)). A distributional limiting line load is not a permitted physical boundary deformation. All geometric/Taylor estimates must be taken at one finite delta; no uniform iteration follows.
