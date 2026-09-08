# An actual pure-plane residual outside a nearby moving transfer range

This argument continues the physical residual attempt while the first integrated native check runs. It uses the complete elementary spherical prerequisites supplied in the integrated proof. It is a test of a specific nonlinear range-membership estimate, not the original terminal uniqueness theorem or a collision construction. The full outgoing field is retained.

# lemma lem:ellipse-membership-and-extension

## statement

Let E_theta denote the open filled Bernstein ellipse with foci -1,1 and rightmost real point cosh(theta), theta>0. In the normalized Legendre sequence spaces H^s_sigma of J14, with sigma>0, every element has a holomorphic angular representative on every E_theta with 0<theta<sigma. If a function is holomorphic on a neighborhood of the closed E_beta, its normalized Legendre coefficients obey |f_l|<=C_theta exp(-theta l) for every 0<theta<beta. In particular, if z0=cosh(beta) and 0<sigma<beta, then

    H(z)=1/(z0-z)

belongs to H^s_sigma for every real s. If tau>beta, a real-interval function with a nonremovable singularity at z0 along analytic continuation of that interval cannot belong to H^t_tau for any real t.

## proof

The forward implication was proved from the Legendre generating function in the radial-fiber lemma: for any theta<theta'<sigma the coefficients of P_l are uniformly bounded by C exp(theta' l) on the closed E_theta, and the weighted Cauchy-Schwarz estimate gives normal convergence. This also gives equality with the original L2 representative on the real interval.

For the reverse estimate, write z=(w+w^(-1))/2. A function holomorphic near the closed E_beta pulls back to a holomorphic function on an annulus containing exp(-beta)<=|w|<=exp(beta), invariant under w->1/w. Its Laurent coefficients c_n=c_(-n) satisfy |c_n|<=C_theta' exp(-theta' |n|) for any theta'<beta by Cauchy's formula. Since w^n+w^(-n)=2T_n(z) is a degree-n polynomial, the sum of the Laurent terms |n|<l gives a polynomial q_(l-1)(z) of degree at most l-1. On [-1,1] its error is at most C exp(-theta' l). Orthogonality to psi_l and ||psi_l||_2=1 imply

    |f_l|=|<f-q_(l-1),psi_l>|<=C exp(-theta' l).

For H, choose an ellipse of any width strictly between sigma and beta; H is holomorphic on a neighborhood of its closure. The coefficient estimate, with exponent still greater than sigma, proves membership for every finite Sobolev order. Finally membership in H^t_tau implies holomorphy on some E_theta with beta<theta<tau, which includes z0 as an interior point. The identity theorem precludes a nonremovable singularity there in the continuation of its real-interval representative.

# lemma lem:uniform-outgoing-bound-on-a-complex-angular-segment

## statement

Let 0<a<b, eta=log(b/a), sigma>0 and s real. For f in H^s_sigma let w=E_a f be the actual outgoing spherical Dirichlet extension. If 0<beta<sigma+eta and z0=cosh(beta), then w(r,z) has a joint holomorphic continuation to a neighborhood of every point (r,z) with real r>=b and z in [-1,z0]. Moreover

    sup_(z in [-1,z0]) |w(r,z)|<=C_f/r,       r>=b.           (G1)

The same continuation and bound hold for the scattered field s_a=U_a-exp(ir z) of the pure-plane inner ball for every finite beta.

## proof

The exact trace f_b=P_(a,b)f belongs to H^s_(sigma+eta). Choose beta<theta<sigma+eta. The generating-function estimate bounds |psi_l(z)| by C sqrt(2l+1)exp(theta l) uniformly for real z in [-1,z0], which is a compact subset of E_theta. Since f_b has exponentially faster coefficient decay, the sum sum_l |(f_b)_l| sup_[-1,z0]|psi_l| is finite, by Cauchy-Schwarz and the positive exponential margin. The uniform bound (M3), r|h_l(r)/h_l(b)|<=C_b, therefore proves (G1), for the complete infinite series.

Here is also the needed joint holomorphy, which does not follow from a real-axis bound alone. Near any fixed positive r>=b, take a sufficiently small compact complex radial disk so that log(|r'|/a)+sigma>theta. The uniform compact-complex normalization h_l(r')=-i d_l(r')^(-l-1)z_l(r') and the nonzero fixed denominator h_l(a) bound the transfer by C(a/|r'|)^(l+1). On a sufficiently small complex angular neighborhood of [-1,z0], the Legendre bound has exponent less than theta. Thus the series defining E_a f converges normally in both complex variables, with a positive exponential margin. Its sum is jointly holomorphic and agrees with the physical field on real spherical variables.

The explicit pure-ball scattered trace at b has normalized coefficients -i^l sqrt(2l+1)j_l(a)h_l(b)/h_l(a). The factorial bounds in the integrated polynomial proof put it in H^t_T for every finite real T,t. Repeating the preceding proof gives (G1) for s_a with any finite beta. Its local joint continuation follows either from that proof or directly from the same factorial series. No finite-mode or finite-source restriction is used.

# lemma lem:admissible-small-outer-graphs

## statement

Fix the exact radii a,b from J14, a real s, and sigma>0. Write eta=log(b/a). Choose

    sigma<beta<sigma+eta,
    z0=cosh(beta),  H(mu)=1/(z0-mu),
    r_epsilon(mu)=b+epsilon H(mu),                epsilon>0.

Let D_- be the ball of radius a and D_+(epsilon) the bounded radial domain enclosed by r=r_epsilon(omega dot d). These are distinct strictly nested admissible real-analytic obstacles. Their outer radial displacements tend to zero in H^s_sigma, and in every fixed C^m norm, as epsilon tends to zero. For every positive epsilon the exact residual and actual outgoing transfer are

    R_epsilon(mu)=U_a(r_epsilon(mu),mu),
    (P_epsilon f)(mu)=(E_a f)(r_epsilon(mu),mu).               (G2)

P_epsilon is well defined on H^s_sigma and gives the actual outgoing inner-sphere Dirichlet transfer to the moving surface. R_epsilon is the literal physical coefficient-one pure-plane residual on that surface.

## proof

On [-1,1], H is positive and real analytic, with denominator at least z0-1>0. Its radial graph is positive, bounded and real analytic on the whole sphere, including the poles: it is an analytic function of omega dot d. The radial parametrization is a regular embedded surface since its radius is positive; the angular derivative has a nonzero tangential component for each nonzero tangent direction. The enclosed domain is bounded, and every exterior point can be joined radially to a large enclosing sphere without crossing the graph. Thus its exterior is connected. Its radius is greater than b>a, which gives strict nesting and positive separation. H belongs to H^s_sigma by the preceding ellipse lemma, so ||r_epsilon-b||_(s,sigma)=epsilon||H||_(s,sigma)->0; every fixed smooth norm has the same conclusion.

Positive sigma makes f a smooth trace on the inner sphere. The actual outgoing extension exists by the included spherical construction, and evaluation on this smooth enclosing surface is legitimate. U_a is the actual pure-ball field from the integrated proof. Thus (G2) uses the actual moving geometry, not P_0 or an auxiliary incidence.

# theorem thm:exact-pure-residual-moving-range-failure

## statement

For every choice in the preceding graph lemma, and for every epsilon>0,

    R_epsilon is not in P_epsilon(H^s_sigma).                 (G3)

Moreover for every real t,

    R_epsilon not in H^t_(sigma+eta),
    R_epsilon-R_0 not in H^t_(sigma+eta).                      (G4)

At epsilon=0, R_0 is entire in the angular variable and belongs to the exact spherical range P_0(H^s_sigma). Thus an arbitrarily small analytic nonspherical shape perturbation in the specified input width can take the actual pure-plane residual out of the actual moving propagation range, even though the radial moving-fiber normalization is a bounded holomorphic family. This refutes universal nearby-shape residual membership in this particular analytic realization. It does not exclude membership in every possible weaker or geometry-adapted input class.

The conclusions map back to the original fixed k,d by y=kx and dividing every radius and graph displacement by k. The pure incident coefficient stays one. These are counterexamples to a proposed range estimate, not equal-data obstacle counterexamples and not a universal uniqueness theorem. They do not by themselves supply the missing nonlinear correction or an E1/E2 terminal construction.

## proof

Suppose that for some epsilon>0 and f in H^s_sigma the equality P_epsilon f=R_epsilon holds on the real interval [-1,1]. Put w=E_a f and write U_a=exp(ir mu)+s_a. The preceding outgoing lemma gives joint holomorphic continuations of w and s_a near every real pair r>=b, mu in [-1,z0], with both outgoing terms uniformly O(1/r) on that angular segment. The rational function r_epsilon(z)=b+epsilon/(z0-z) is holomorphic off z0. At every real z in [-1,z0), it is real and greater than b. Composition therefore makes

    F(z)=U_a(r_epsilon(z),z)-w(r_epsilon(z),z)

holomorphic on a neighborhood of each point of that real interval. These local continuations agree on overlaps because they are sums of the same normally convergent spherical series. By the one-variable identity theorem, its zero on [-1,1] continues along the entire interval [-1,z0).

Let real z tend to z0 from below. Then r_epsilon(z) tends to positive infinity. The hypothetical identity becomes

    exp(i r_epsilon(z)z)
       =w(r_epsilon(z),z)-s_a(r_epsilon(z),z)=O(1/r_epsilon(z)).

Its left side has modulus exactly one, whereas its right side tends to zero. This contradiction proves (G3). The argument permits arbitrary coefficients in the indicated infinite-dimensional trace space. The angular continuation is a consequence of the proposed lift and its proved propagation estimate, rather than an assumption that every physical field is entire.

For (G4), the same outgoing bound yields

    R_epsilon(z)=exp(i phi(z))+O(1/r_epsilon(z)),
    phi(z)=bz+epsilon z/(z0-z),             1<z<z0.

Here phi'(z)=b+epsilon z0/(z0-z)^2>0 and phi tends to positive infinity. There are sequences tending to z0 for which phi is respectively 2pi n and (2n+1)pi. Along them R_epsilon tends respectively to 1 and -1. Its analytic continuation from the physical interval has no continuous extension at z0. Since beta<sigma+eta, the ellipse lemma excludes membership in H^t_(sigma+eta) for every real t. R_0=U_a(b,.) is entire by its factorial coefficient estimates, so subtracting it cannot remove the nonremovable singularity and proves the second exclusion.

Finally R_0 is in P_0(H^s_sigma): its normalized coefficients are i^l sqrt(2l+1)[j_l(b)-j_l(a)p_l]. Dividing by p_l preserves faster than exponential decay, since p_l^(-1) is bounded by a constant times exp(eta l). This supplies its actual unique preimage in every finite-width sequence space. Thus the contrast between exact spherical membership and nonzero-parameter failure is established, not assumed.

Dilation maps the two obstacles to radii a/k and (b+epsilon H)/k, and U_a(kx) has incident exp(ik x dot d) with coefficient one and a wavenumber-k outgoing remainder. A hypothetical physical lifted outgoing trace pulls back to the identical normalized equation, so the contradiction transfers unchanged. The width and all analytic-admissibility statements are unaffected by multiplication of the radii by a fixed positive number.

# Hostile attacks and the precise change of construction

The hypothesis tested by (G3) was that using the actual moving transfer instead of its frozen spherical version automatically puts every nearby physical residual into a compatible analytic range. The constructed graphs satisfy the actual purity, radiation, small analytic displacement and geometric hypotheses, but violate that conclusion exactly. The uniform large-radius bound uses the full Hankel series and a proved positive angular margin; increasing the number of outgoing modes or replacing finite sources by a distributed field within the same trace space does not repair this estimate.

Several tempting stronger conclusions have not been proved. If beta reaches or exceeds sigma+eta, the angular segment used for the hypothetical lift lies outside the guaranteed continuation region, so this proof no longer applies. Letting the inner surface and its singularities move may change the relevant margin. Restricting the outer shapes to ones generated by an actual real-root equation also changes the hypotheses: the arbitrary positive rational graph constructed here is not asserted to be such a root. The statement does not show that a graph-selected moving range cannot work. These are concrete escape conditions to be proved and tested, not established correction mechanisms.

A direct positive physical control survives. For every concentric outer radius B>a, the pure residual U_a(B,.) lies in P_(a,B)(H^s_sigma) for every finite sigma: its unique preimage has coefficients

    i^l sqrt(2l+1)[j_l(B)h_l(a)/h_l(B)-j_l(a)].

The regular Bessel factorial bound and the exponential Hankel ratio put this sequence in every finite-width space. Thus radial outer motion retains actual pure-residual membership, while the nonspherical rational graphs above do not. Also, epsilon=0 is explicitly a membership point in (G3); it is not part of its exclusion. Negative epsilon is not asserted: the real continuation path may cross r=0 before reaching z0, invalidating the proof. These controls expose which hypotheses make the counterexample work.

The resulting construction task is more specific: select the physical pure geometry and its field together, and prove residual range membership for that selection with the actual moving inner continuation domain. A free product neighborhood of independently chosen inner traces and outer analytic graphs in the tested realization cannot provide that step. No pure real-root starting configuration, convergent nonspherical correction, or compact approximate-purity sequence is supplied by this obstruction.
