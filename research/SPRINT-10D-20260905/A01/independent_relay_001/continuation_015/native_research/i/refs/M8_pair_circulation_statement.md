# Pair-level phase-circulation obstruction

AUTHOR_CANDIDATE_UNVERIFIED. This submission has not been sent to a native verifier. It is a necessary-condition theorem and an exact auxiliary attack, not a solution of the original uniqueness problem.

Fix the original k>0, d in S^2 and coefficient-one incident plane p(x)=exp(ik x dot d). Let D_1,D_2 be bounded open subsets of R^3 with C-infinity one-sided boundary and connected individual exteriors G_i=R^3\closure(D_i). Neither obstacle nor boundary connectivity is imposed. Let U_i=p+u_i^s be their physical sound-soft total fields, with outgoing scattered parts, and suppose their full complex far fields agree. Let G_infinity be the unbounded component of G_1 intersection G_2.

1. If D_1 differs from D_2, there is an index i and a nonempty bounded connected component Omega of G_i\closure(G_infinity). The restriction U=U_i to Omega is a nonzero Helmholtz solution, is continuous on closure(Omega), vanishes at every point of boundary(Omega), and has finite integral of |grad U|^2. Smoothness of boundary(Omega) is not asserted or needed.

2. For every connected component Y of {x in Omega: U(x) is nonzero}, there is a piecewise smooth closed curve gamma in Y and a nonzero integer n such that

   integral_gamma Im(conjugate(U) grad U)/|U|^2 dot dx = 2 pi n.

   In particular, U/|U| has no single-valued continuous real phase lift on any such Y. A simply connected, zero-free discrepancy domain is impossible. The conclusion is not merely that the real and imaginary parts are independent: it identifies a nonzero integral period that every proposed nonunique pair must support.

3. There is an exact auxiliary outgoing Helmholtz field with this nonzero phase-circulation behavior and the same coefficient-one plane wave. Set a=1/k, r=|x|, z=x dot d, and

   V(x)=exp(ikz) - a exp(ik(r-a))/r,     x != 0.

   Its entire zero set is the circle {r=a, z=0}. For any unit e perpendicular to d and 0<epsilon<=a/4, define

   r(t)=a+epsilon cos(t), z(t)=epsilon sin(t),
   gamma_epsilon(t)=sqrt(r(t)^2-z(t)^2) e + z(t)d, 0<=t<=2 pi.

   The phase circulation of V around this oriented loop is exactly +2 pi. V-p is outgoing, with constant far field -a exp(-ika) in the convention exp(ikr)F(theta)/r. Nevertheless V cannot be the physical total field of any nonempty admissible sound-soft obstacle, because it has no two-dimensional zero boundary. Thus this construction attacks only an inference from the incident normalization, outgoing condition and local PDE to vanishing phase circulation. It is not an original-target counterexample.

The physical implication still missing for this route is that an actual competing admissible obstacle cannot trap the nonzero phase circulation required in part 2. No such exclusion is proved here. No sign of the current, zero-free hypothesis, topological restriction, or extra boundary assumption has been added to the original goal.
