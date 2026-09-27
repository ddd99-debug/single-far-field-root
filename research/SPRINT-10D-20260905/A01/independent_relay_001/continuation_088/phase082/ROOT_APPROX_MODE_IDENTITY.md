# Exact approximate-mode identity for checking the proposed nonlinear cost return

ROOT AUTHOR RESEARCH, not an accepted bound. This is a directed algebraic check for the original lead/R1; it does not replace a complete nonlinear proof or its physical hypotheses.

At the radial auxiliary seed use phase c=exp(i*x), real nonzero Qa=c*q_a, Qb=c*q_b. Work in one REAL spherical harmonic (zonal after averaging about d if needed). Let C be the phase-normalized incident coefficient, T_a=c*t_a and T_b=c*t_b the two actual outgoing Hankel coefficients, and eta_a,eta_b the REAL wall velocity coefficients. Then the genuine two boundary equations are

 C*j_x+T_a*h_x=-Qa*eta_a,
 C*j_y+T_b*h_y=-Qb*eta_b,

where h_x=j_l(x)+i*y_l(x), h_y=j_l(y)+i*y_l(y). Put delta=T_a-T_b and D=j_l(y)*y_l(x)-j_l(x)*y_l(y), a REAL determinant. Direct elimination gives

 Im(h_y*delta)
   = D/|h_x|^2 * [ Re(C*conjugate(h_x)) + Qa*eta_a ].       (*)

Indeed T_a=-(C*j_x+Qa*eta_a)/h_x; multiplication of delta by h_y leaves the outer real velocity Qb*eta_b, which drops from its imaginary part. Also j_y-j_x*h_y/h_x=i*D/h_x and Im(h_y/h_x)=-D/|h_x|^2. Thus (*) retains both physical walls and measures the ACTUAL unequal outgoing coefficients; it does not assume that a truncated linear residual vanishes exactly.

Consequently

 |delta| >= |D|/(|h_y|*|h_x|^2)
            * |Re(C*conjugate(h_x))+Qa*eta_a|.

For high nonresonant degrees in a surviving plane parity, the forced term Re(C*conjugate(h_x)) is of factorial size, while a bounded real control bounds eta_a. Lower-bounding D by its j_y*y_x term requires actual fixed-x,y Bessel bounds, including control of the subtracted j_x*y_y term. For example for sufficiently large l, the ratio of that latter term to the former is controlled by a fixed constant times (x/y)^(2l+1). None of those estimates is asserted merely from a low-mode computation.

This identity is the needed bridge from exact finite-cutoff cost to an approximate full-residual bound. A proposed gamma>3/4 nonlinear conclusion still needs (i) a quantitative lower bound for the best full linear residual at bounded control, with all constants and norm conventions; (ii) the actual uniform quadratic shape remainder and incidence cross term; (iii) the same finite legal graph neighborhood and complete outgoing response. No claim is made here that those steps are already established. Please include the original plane normalization and the auxiliary-seed scope prominently.
