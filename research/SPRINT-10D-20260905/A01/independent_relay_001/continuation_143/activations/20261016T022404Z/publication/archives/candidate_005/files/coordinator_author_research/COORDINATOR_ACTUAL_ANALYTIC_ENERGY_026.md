# Tangential analytic energy: radius bookkeeping to test on the actual patch
AUTHOR_RESEARCH coordinator026. This is a proposed proof calculation for journal020's constructed data, not a replacement of that data by abstract assumptions.

In Lorentzian Gaussian normal coordinates, write L=partial_n^2+a partial_n+sum g^{ij}partial_i partial_j+lower, with i,j tangential to the timelike wall. Dirichlet data0 are preserved by all tangential derivatives. The exact coefficient1 of partial_n^2 avoids the dangerous commutator of a top normal second derivative.

Let E_m control the H1 energy of all tangential derivatives of order m (including time), with suitable finite-dimensional multi-index weights. In a local causal domain with nonnegative outward energy flux, the expected commutator inequality has terms
 E_m' <= C E_m + C sum_(1<=beta<=m) binom(m,beta) A_beta E_(m-beta+1),
where A_beta<=A beta! R^(-beta) comes from the actual analytic chart coefficients. The beta1 term is m E_m, NOT E_(m+1). With analytic generating sum E(r)=sum E_m r^m/m!, the whole sum is bounded by
 (C A/(R-r)) r partial_r E(r),
up to lower-order bounded terms and multi-index constants. Hence r'=-C A r/(R-r), with r<=R/2, gives positive r(t)>=r0 exp(-2 C A t/R). It does not demand that the initial analytic radius exceed the elapsed time.

This may matter because journal020's actually paid initial collar can be very thin. Verify the energy norm, commutator index and localization; do not assume an uncontrolled derivative can be absorbed. Recover higher normal derivatives from the actual PDE and show factorial rather than Gevrey growth, including boundary Sobolev estimates. Initial time derivatives and compatibility are from the SAME holomorphic initial field; no free loading. A local smooth mixed-problem solution and actual domain of dependence must still be supplied. Exact Minkowski causal cones can avoid artificial loss from a coordinate-speed bound, but their boundary flux calculation must be included.

The real Wick equation has negative mass in the usual u_tt-Delta form (u_tt-Delta u-kappa^2 u=0). Keep that lower-order sign; use a positive modified energy and pay its finite lower-order growth, rather than silently replace the PDE by positive-mass KG.

This is not claimed as new general analytic-regularity theory. Its potential C143 contribution is only the application with the fully paid actual source patch and the same incoming germ. Later far-branch identification remains open.
