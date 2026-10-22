# Backwards audit of the complete independent reconstruction

Status: independent mathematical advice and proof attempt, unverified.
The proof is P.md; this table is not a substitute for it.

| Interface | Independent reconstruction and exact cost |
|---|---|
| Full product map | Frobenius adjoint counts both off-diagonal terms. The positive Gaunt coefficients and dimension equality prove surjectivity; the singular-value bound yields the geometric L² inverse. |
| Geometric inverse | The map Sym_n(F) to E_l(L²) has bound sqrt(2pi)/k². This is not an inverse acting on C^n. |
| Fekete evaluation | Column L² bounds first yield Frobenius sqrt(4pi n), then the operator bound. Separation is a minimum-distance bound, not coverage of all low degrees. |
| Schur size and derivatives | Vector residual estimate gives operator O_l(h³); Frobenius costs sqrt(n). Derivatives and Hessian have the stated L²-to-Frobenius norms. |
| Nonlinear root | Separate quarter-margins at zero and across the root ball yield total 1/(2a0), preserving the exact 2a0 Lipschitz constant in C2. |
| Affine carrier | Sym_3 trace/traceless Frobenius decomposition gives 5/(4k²). The six shape coordinates do not change the three-dimensional coefficient inverse. |
| Full complement | Ambient H¹ dual-to-H¹ inverse contains every complementary mode. Its fixed-l threshold and constant are not made polynomial by D4. |
| Physical forcing and load | Density is (phi_j/J) composed with the inverse ambient map. Wronskian evaluation is outside the entire source and yields 4pi f_j(-e). No incident amplitude is rescaled. |
| Gram | Exact Hermitian flux plus complex symmetry gives a real symmetric full Gram. No cross term is discarded. Operator Gram perturbation is a product estimate; Frobenius would cost sqrt(n). |
| Receiving energy | Coercivity is proved only on homogeneous outgoing receiving solutions. Cut-reflection extension, point-removal density, full exterior uniqueness and compact perturbations justify it. |
| Relative aperture | Exponential weighted estimate precedes cell normalization. Both complete cells and all reflected modes remain; higher incoming modes are controlled in their energy sequence norm. |
| Same root | Holomorphic radius c_l h² and uniform t_h column bound give t_h/h² derivative. Coordinate aggregation costs sqrt(d_l), or sqrt(6) in the carrier. The actual O(h³) root changes columns by O(h t_h). |
| Square and rectangular ports | E is n by n, W=diag(w_p), R0=gamma_l WE invertible real. R_m is m by n; only its complex range is claimed, with rank at most n<m. Exactly n ports are implemented by the main geometry. |
| Radiation lower bound | The degree-l block supplies only a lower bound on the full Gram. All other blocks remain positive additions. The real Hankel square identity yields D4. |
| Coefficient inverse | Operator norm <=1/(kg); Frobenius <=sqrt(n)/(kg). The A=0 test checks the distinction. The actual inverse uses 2/(kg) after an operator Gram error g/2. |
| Passive classification | Kernel compatibility and symmetry are both kept. Rank two reduces to the optical scalar; rank one keeps the full vector condition; the zero case needs b=0. A's conditioning is not uniform near rank degeneration. |
| Columns to Banach target | Individual column errors cost sqrt(n) to give F12. No array-of-functions Frobenius convention is used. |
| Radial/angle domain | Principal radial square root is global on the full stated image. The distance logarithm uses symmetric polynomials in the two ellipse roots and excludes zeros on the entire tube. |
| Hankel degrees | Uniform complex B_a estimate controls the tail; finitely many low degrees are included in C_rad. Numerator zeros are harmless and real denominators are nonzero. |
| Source derivatives | Complete gradient addition sum, physical factor 1/L and the strict exponential margin give K'_+, K'_j. |
| Complete targets | Weighted l1-of-l2 sphere space and weighted l1-of-C^j radial space are Banach, with derivative orders 0 through j. |
| Propagation | F2 pays both tau and sigma_+. F9 explicitly pays any inward logarithmic loss plus epsilon_0. No continuation from arbitrary smooth data is asserted. |
| Wall restriction | Fixed finite embedding charts have closed larger images in a common smaller tube. All complex overlaps are enforced by closed evaluation conditions. Norm <=1; derivatives cost the explicit R_nu-r_nu gap. |
| Fixed versus uniform wall width | Every fixed compact analytic wall admits some widths by finite covering and shrinking. A family needs common prescribed margins and atlas bounds. |
| Actual wall error | Aperture mass plus variation bound gives F12; a fixed intermediate sphere gives the full background error; the exact coefficient equation gives F13. Restriction transports this same positive-h error. |
| Carrier even correction | Exact original-load covariance and an HS inequality with denominator ||M||_op² give its fixed-direction positive correction. No extra free modal vector is selected. |
| Final consumer | It requires the actual positive-h full field to vanish exactly on the entire legal outer wall. Convergence and a limiting model zero do not establish this. |

Stress tests performed in written reasoning:
1. A=0 and positive G with dimension greater than one force the Frobenius
   factor; the revised estimates pass.
2. c=e_1, G=I, b=-i e_1+i e_2 passes the scalar optical identity but
   fails rank-one compatibility; the revised classification excludes it.
3. Low Hankel degree a=0 and complex radial points are included in the
   finite-head estimate; no real-axis asymptotic is used for them.
4. The angular ellipse's exterior root bound checks the nonvanishing
   distance branch, including the t=0 interval.
5. Aperture measures cannot approach nonzero Dirac masses in total
   variation; the revised proof uses mass convergence and separate
   bounded variation instead.
6. The L² background trace alone cannot continue inward arbitrarily;
   the intermediate sphere b is explicitly below a_*exp[-max(tau,sigma_+)].
7. A model trace error tending to zero has no exact-zero implication;
   the conditional consumer keeps that premise separate.

These are internal checks within one complete proof attempt. None is
promoted to an accepted fact, and none replaces the designated whole gate.
