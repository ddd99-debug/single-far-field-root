# Post-submission repair of the angular-cost interpretation — AUTHOR_RESEARCH

This is NEW follow-through outside req1; it does not alter the frozen statement/proof or inherit acceptance. Its purpose is to attack the first possible overreading of the submitted global cost test.

## 1. Exact known-plane subtraction really bypasses the large total-field L2 tail

Use the ACTUAL V_j and its exact known H=L/r exp(ik I(x) dot d). Set G=V-H=L/r s_D(I(x)); this is not a freely adjusted incoming field. On the same circles rho=b,z=c_z+delta, G_delta is uniformly bounded (proved in req1 section4). For theta!=0, G_delta(theta) tends to the genuine value G_0(theta) as delta decreases to0; its evaluation is at an actual fluid point. Define G_0 arbitrarily at theta=0. Dominated convergence gives G_delta->G_0 in full normalized L2. Thus the large relative tail theorem for TOTAL V does not make finite angular approximation of the exact incident-subtracted response impossible.

More quantitatively, the complete outgoing expansion gives |grad G(x)|<=C/r^2 near c. Along the vertical segment from x_0(theta) to x_delta(theta), r>=2b|sin(theta/2)|. Away from theta0 the gradient is bounded on a fixed true-fluid compact set. Therefore
 |G_delta(theta)-G_0(theta)|<=C min(1,delta/theta^2)
for 0<|theta|<=pi, after harmless changes of fixed constants. Splitting at |theta|=sqrt(delta) yields
 ||G_delta-G_0||_2^2<=C sqrt(delta),
 ||G_delta-G_0||_2<=C delta^(1/4).
All constants depend on the fixed actual response and geometry. The statement uses dimensionful delta with corresponding dimensional constants; no uniform class is claimed.

The map delta in[0,delta_0] ->G_delta is continuous into L2, including0 by the bound. Its image is compact. Orthogonal Fourier projections converge strongly to identity and have norm1, so they converge uniformly on this compact image: cover it by finitely many small L2 balls, approximate their centers by finite Fourier sums, and use the contraction bound. Hence
 sup_(0<=delta<=delta_0)||(Id-Pi_N)G_delta||_2 ->0 as N->infinity.
No quantitative N-rate or wall-matching inverse follows. This is an exact hostile test of treating the TOTAL-field singular tail as an unavoidable computational failure after the prescribed plane is retained analytically. It is not a rejection of req1, which explicitly concerns TOTAL V.

## 2. Full outgoing compactification, not an invented regular condition at the pole

Write r=|x-c|, omega=(x-c)/r and K=kL^2. For the actual scattered pullback set
 F(r,omega)=L exp(-iK/r)G(c+r omega).
The complete fixed-sphere outgoing Green representation gives a convergent smooth, indeed real-analytic, inverse-distance expansion for sufficiently small r with every angular derivative, and
 F(0,omega)=exp(ik c dot omega) f_D(omega).
A direct product rule in Delta+k^2L^4/r^4 gives the EXACT equation
 r^2 F_rr+(2r-2iK)F_r+Delta_(S^2)F=0.
In particular the limiting relation is -2iK F_r(0)+Delta_(S^2)F(0)=0. The outgoing condition is encoded by this regularized expansion and the full f_D; one must not prescribe F(0) independently of the actual zero walls. This is a blow-up of the point into all directions, not a smooth Cartesian extension of V through c, and it changes no physical geometry.

For each image obstacle this formulation is exact and compatible with its actual full response. The two complete zero-wall equations still determine two different full angular f_D's. Their equality is the original missing physical condition. Subtracting the known plane and the radial outgoing phase fixes the singular representation issue but supplies neither a common response, a nonlinear contraction, nor a cost bound for the actual second-wall direction. It also removes any rationale for calling inversion itself unusable or for claiming all corrections must have the submitted unregularized H1 cost.

## 3. First unsupported terminal arrow after this executed repair

The unresolved step is a full real-geometry correction making BOTH actual zero-wall conditions compatible with the SAME regularized outgoing coefficient, with a legal finite distinct endpoint. The individual direct problems are well posed by their original definition; the equality between them is not. A finite angular truncation may approximate each regularized response, but approximation, a dense range, or this coordinate reformulation gives no exact two-wall root or controlled inverse.

No phase073 is dispatched. This is a substantive tested representation boundary and a change from the initially tempting unregularized mode/cost obstruction, not a proof of all-route impossibility.
