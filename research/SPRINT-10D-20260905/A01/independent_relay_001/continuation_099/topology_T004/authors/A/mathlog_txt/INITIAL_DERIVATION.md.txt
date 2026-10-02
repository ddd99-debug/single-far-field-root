# A — finite two-lobe joint-wall branch, initial derivation

This is an append-only research checkpoint, not a verified theorem or a matched seed.

## Actual finite geometry

Scale X=kx and rotate coordinates so d is the z direction; the physical incident field remains exactly p=exp(iX_z). Let t=d.omega. Initial inner wall is

    k r_-(t)=4[1+0.45 P2(t)+0.12 P3(t)],
    k r_+(t)=k r_-(t)+3.5.

Both are complete positive analytic radial walls, not spheres. The P3 term intentionally removes equatorial reflection symmetry. Each bounded radial material is contractible with smooth embedded spherical boundary and connected exterior. Along every ray the gap is 3.5/k. A positive radial gap on compact smooth walls proves strictly positive Euclidean separation, though it is not equal to that radial gap. A separate quantitative Euclidean bound must be computed before any cumulative endpoint assertion.

Inner real controls change a and the P2,P3,P4 coefficients; outer real controls change the constant gap and its P1..P4 coefficients. This finite family is a concrete search slice, not a replacement for full shape space. Radial velocities induce real normal speeds via nu.omega>0. All axisymmetric angular orders of the response remain part of the exact problem. Azimuthal invariance follows from the actual geometry and fixed axial p.

## Complete exact source equation

With Phi(X,Y)=exp(i|X-Y|)/(4pi|X-Y|), define the combined potential for a density phi on the inner complete wall by s=(D-i S)phi. Its exterior trace solves

    (I/2+K-i S)phi=-exp(iX_z) on Gamma_-.

Here normals point from material to fluid; K is the principal-value double-layer operator, S the single-layer operator, and D its off-wall double-layer potential. This standard combined representation has no interior Dirichlet resonance exception. It specifies the actual exterior solve and retains every mode. Equivalently solve the original PDE plus the scattered-only Sommerfeld condition. No source density is a control.

The exact outer residual is F(t)=exp(i r_+(t)t)+(D-iS)phi(r_+(t)omega). It is evaluated only in the actual inner fluid. Its exact zero is equivalent to the nested pair's complete far-field equality, by restriction/Rellich/exterior uniqueness. q on the outer wall always means the normal derivative of this INNER total field.

## First nonautomatic computation

Determine whether bounded real changes of BOTH walls reduce the entire complex F at a fixed positive gap. Test the residual perpendicular to q, retaining the full complex equation where q=0. No normal derivative formula, matrix rank or IFT constitutes that computation.

A small method-of-fundamental-solutions diagnostic will use outgoing interior ring sources and solve their coefficients anew from the inner -p data at each geometry. Its source equation is an approximation to the exact PDE/BIE above, not freely chosen complex loading. Record independent dense inner-wall residuals and resolution/source-placement sensitivity. Without a rigorous boundary-error-to-field-error estimate it remains uncertified discovery evidence.

## Strongest early countertests

1. Monitor positive separation and cumulative control cost: raw residual reduction by approaching the diagonal is inadmissible as a matched construction.
2. Retain Re F and Im F simultaneously; suppressing only one is not matching.
3. Independently recompute the actual inner response at every changed geometry. No frozen spectral projection or fixed field.
4. A finite control/truncation root is not the whole-mode root. Reject reductions comparable to off-grid/source errors.
5. The old C097 exact F=f+H Q_H conditions include the phase equation AND the allowed wall-function tail. They supply no actual solved input here.

First open arrow: controlled nonlinear reduction of the actual second-phase residual, with a quantitative error and cost threshold at a nonzero gap.
