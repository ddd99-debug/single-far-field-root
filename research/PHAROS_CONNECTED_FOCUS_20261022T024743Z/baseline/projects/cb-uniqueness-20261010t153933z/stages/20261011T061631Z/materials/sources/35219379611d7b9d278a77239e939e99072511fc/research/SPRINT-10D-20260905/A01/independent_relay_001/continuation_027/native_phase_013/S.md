# Physical current test and the surviving phase-period obstruction

Fix the original k>0 and d in S^2, and choose any unit e perpendicular to d. For epsilon>0 and real t define the actual obstacle

 D_(epsilon,t)={0} union {x!=0: k|x|/epsilon < 1+t (theta dot e)(theta dot d)}, theta=x/|x|.

There exist epsilon_0,t_0>0 such that for every 0<epsilon<epsilon_0 and 0<t<t_0 these are bounded open one-sided real-analytic strictly convex obstacles with connected exteriors. Let U_(epsilon,t)=exp(ik x dot d)+s_(epsilon,t) be their unique sound-soft outgoing solutions, with incident coefficient exactly one. Then:

1. U has no zeros in its open exterior, yet its actual current J=Im(conj(U) grad_x U) satisfies J dot d<0 on a nonempty exterior open set. In particular forward current positivity is false even for arbitrarily small analytic perturbations of small balls in the ORIGINAL incident class. This construction is a single-obstacle countertest, not an isoscattering pair.

2. In dimensionless coordinates y=kx/epsilon, let q_t be the unique highest boundary point in direction d, and f_(epsilon,t)=partial_n U on the dimensionless boundary, with exterior unit normal. The tangential phase gradient g=Im(conj(f) grad_boundary f)/|f|^2 obeys

 g(q_t) dot e=epsilon t[-6/5+O(epsilon)+O(t)]

jointly near (0,0). This is a Taylor coefficient of the ACTUAL full exterior solution, with a convergent parameter construction and uniform local remainder, not a finite-multipole replacement for that solution.

3. Let D be ANY original admissible obstacle and U=exp(ik x dot d)+s its physical field. Suppose Omega is a bounded connected C-infinity open set contained in G_D, with compact closure in closure(G_D), U smooth on closure(Omega), and U=0 on its WHOLE boundary. Its boundary may include portions of boundary(D). Put Z={x in Omega:U(x)=0}. For every connected component V of Omega minus Z, there exists a closed piecewise smooth loop gamma in V with

 (1/(2*pi)) integral_gamma Im(dU/U) in Z minus {0}.

Also integral_Omega J dot d=0, and J dot d takes BOTH positive and negative values in Omega. Thus a whole bounded zero chamber necessarily carries a nontrivial phase period in each of its nonzero components. If U has a single-valued real phase on such a component, the chamber is impossible. This conclusion does not assume that every period comes from a regular vortex curve; obstacle topology and critical zero sets are not discarded.

In particular the obstacles of parts 1--2 have a global single-valued exterior phase, so backward current alone does not create a second exterior zero wall or a phase period. None of these statements proves full-class uniqueness, supplies a distinct original same-data pair, or excludes smaller obstacles hidden inside a given D. No reduction of every nonnested pair to the smooth Omega in part 3 is asserted.
