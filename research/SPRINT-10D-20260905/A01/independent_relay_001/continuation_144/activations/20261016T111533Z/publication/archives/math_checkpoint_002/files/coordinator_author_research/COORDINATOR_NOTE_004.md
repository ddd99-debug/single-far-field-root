# Coordinator quotient calculation — preliminary, not reviewed

This is an independent cross-check for the actual u_D/P route, not a proposed accepted theorem or instruction to stop that route.

Under the assumed nested equal-data pair, define on real space f=V_D/P, with V_D zero in D. Across Gamma_K the quotient is smooth because the ACTUAL u_D is analytic in a real neighborhood and vanishes on the regular analytic hypersurface P=0. On Gamma_D, P is nonzero and f has zero value but generally a nonzero normal derivative q_D/P. Its distributional Laplacian has the wall term (q_D/P) delta_GammaD. Thus
P(Delta+kappa^2)f+2 grad P.grad f+(Delta P)f=q_D delta_GammaD.
Deleting that right side is not permitted.

On G_D, f=O(r^-4), grad f=O(r^-4), so multiplying (Delta+kappa^2)(P f)=0 by bar(f) and integrating gives the finite real identity
integral_GD [P(|grad f|^2-kappa^2|f|^2) - (Delta P)|f|^2/2]=0.
The inner f=0 term and the outer limiting flux vanish. P changes sign across K, so this is not a positive energy. If split at Gamma_K, it retains the opposite terms (1/2) integral_GammaK partial_nu P |f|^2.

The corresponding imaginary identity is integral grad P.Im(bar(f) grad f)=0. It is also div(-j_u/P) with j_u=Im(bar(u) grad u), and hence does not by itself add a new source incompatibility. At Gamma_K, j_u/P=P Im(bar(f)grad f) tends to zero. Higher multipliers may retain inner q_D terms and need an independent sign or coercivity argument; no such sign is supplied here.

This calculation does use the strict nesting in making f vanish on Gamma_D with P nonzero, so D=K cannot be silently substituted. It has not yielded a sign, a successor, a common-correction bound or T_QN. Please investigate any stronger actual consequence on its merits rather than treating this ordinary first identity as the desired mechanism.
