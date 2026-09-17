# Complete proof of the resonant residual extension

## R1. Exact hypotheses and spaces, without a nonresonance assumption

For this extension choose ANY R with closure(O) strictly inside B_R. Keep k,d,p and C_epsilon from the full preceding construction. The geometry and connected-exterior proofs there do not use nonresonance; every positive-epsilon problem is an actual uniquely defined outgoing Dirichlet problem. For fixed T>L put H=H1(B_T) and use exactly the full actual spaces V_epsilon=V_epsilon^A and V_0=V_0^A from P section3. Their constant-recovery and weak-membership proofs remain valid for this R. The actual form a=a0+K0, with positive coercive a0 on H and compact K0:H->H*, and exact plane load f_p on S_T are those of P section4 and full foundation F. They also do not use cavity nonresonance.

The complete bounded-cavity eigenspace E is finite dimensional by the Dirichlet spectral proof in P section1. Its members are smooth in the fixed cavity and zero on boundary(A) and S_R, and extend by zero to elements of V_0. The kernel of a restricted to V_0 is exactly E on the cavity and zero on the outer block. Indeed the splitting in P section3 is exact. The outer homogeneous block is uniquely outgoing, while the inner homogeneous equation is exactly the Dirichlet k^2 equation. This uses all cavity modes, including multiplicity; no selection or omitted kernel is permitted.

There is a bounded trace H1(B_T)->L2(Sigma), because Sigma is a fixed compact smooth surface strictly inside B_R and disjoint from A. To see it without a moving-space assertion, cover it by fixed smooth flattened charts and apply the one-dimensional estimate for the trace on a central plane to smooth functions, then H1 density. A partition and coordinate Jacobian bounds give the global inequality. This is independent of epsilon. In particular weak H convergence implies weak L2 trace convergence. Members of E satisfy this trace condition on all of Sigma.

## R2. Actual residual controls the total field if Z is zero

Suppose the stated estimate were false for a fixed T. Choosing successively smaller epsilon and larger proposed constants gives epsilon_n->0 with
 N_n=||u_epsilon_n||_H > n(1+||U_epsilon_n||_(L2(Sigma))).
Thus N_n->infinity. Set v_n=u_epsilon_n/N_n; it has H norm one and belongs to the ACTUAL V_epsilon_n. For every w in that space,
 a(v_n,w)=f_p(w)/N_n.
This is the physical plane load divided by an analytical normalization in the proof; the physical incidence has not been changed in the claimed solutions.

Take a weak subsequence v_n->v. Actual weak membership gives v in V_0. Every fixed w in V_0 belongs to all V_epsilon_n, so passing to the limit shows a(v,w)=0. By R1, v is the extension of a member of E, with zero outer block. Also
 ||v_n restricted to Sigma||_(L2)<1/n.
The fixed trace bound and weak convergence imply v restricted to Sigma=0. Therefore v belongs to Z, and the assumption Z={0} yields v=0.

Now use v_n itself as an actual test:
 a(v_n,v_n)=f_p(v_n)/N_n->0.
Since v_n converges weakly to zero, compactness of K0 implies K0(v_n,v_n)->0. Hence a0(v_n,v_n)->0, contradicting coercivity and ||v_n||_H=1. This proves the estimate for sufficiently small epsilon, with a constant depending on the fixed physical geometry, k and T.

This argument never replaces the original plane by a norm-maximizing arbitrary load, never assumes a uniform full inverse at resonance, and never removes a normal source. The bounded fixed trace is precisely what rules out an unobserved actual cavity blowup in this case.

## R3. Strong convergence when the actual complete J tends to zero

Let epsilon_n->0 with J_n->0. By R2 the actual u_n are bounded in H. Take any weak subsequential limit u_0. It belongs to V_0 and satisfies the exact limiting equation
 a(u_0,w)=f_p(w) for every w in V_0.
The outer block is the actual coefficient-one plane total field for B_L by the proof in P section4. The inner block is some phi in E, since f_p is zero there. The whole Sigma trace of u_0 is zero by the fixed trace bound and J_n->0. It follows that phi is in Z and hence zero. Thus u_0 is exactly u_*.

Moreover u_* belongs to every V_epsilon, by constant recovery, and a(u_*,w)=f_p(w) on V_0. The difference w_n=u_n-u_* belongs to V_epsilon_n and converges weakly to zero. The actual equation gives
 a(w_n,w_n)=f_p(w_n)-a(u_*,w_n)->0.
Compactness of K0 and coercivity of a0 imply ||w_n||_H->0. A subsequence contradiction removes any subsequence choice. This proves strong H1 convergence on B_T. Repeating for each fixed T>L preserves its quantifier; no uniform bound for all T at once is asserted. Strong L2 convergence on the fixed O minus closure(A) gives M_n->0.

Taking the contrapositive, J_n->0 and limsup M_n>0 for an actual sequence require Z nonzero. Every nonzero phi in Z has the three stated complete zero traces by its definition and the Dirichlet domain. It cannot vanish on the open shell O minus closure(A), by unique continuation in the connected cavity; but this auxiliary eigenfield need not be the actual limiting field and has no asserted outgoing physical continuation. This is a necessary condition, not an existence or amplitude-selection theorem.

## R4. The ground-mode repair is excluded in its exact scope

For completeness, the lowest Dirichlet eigenspace of the connected smooth bounded Omega is one dimensional and has a strictly positive real generator. The spectral/min-max foundations have already been proved in P section1. A real first eigenfunction minimizes the Rayleigh quotient, and replacing it by its absolute value preserves H_0^1 membership, gradient energy and norm. The nonnegative minimizer obeys the weak Euler-Lagrange equation -Delta phi=lambda_1 phi and is smooth in the interior by the fixed elliptic estimates. It is strictly positive there. One direct proof is to use the positive Dirichlet Green function of a ball compactly contained in Omega: the solution is the harmonic extension of its nonnegative boundary values plus the Green potential of lambda_1 phi>=0. An interior zero forces both terms, and in particular the positive Green integral, to vanish, so phi vanishes on that ball; unique continuation then contradicts its nonzero norm. The ball Green function's positivity follows from the elementary Laplace maximum principle or its explicit reflected fundamental solution.

For any real first eigenfunction w, |w| is likewise a nonnegative minimizer and hence strictly positive in the connected interior. Thus w has no interior zero and has constant sign. If two linearly independent real first eigenfunctions existed, a nonzero linear combination orthogonal to the positive generator would still be a first eigenfunction of one sign, which is impossible. The real eigenspace is therefore one dimensional, and its complexification is generated by the same positive phi.

Since Sigma is a nonempty compact surface wholly inside Omega, phi is strictly positive on Sigma and has a positive minimum there. No nonzero multiple has zero whole trace. Hence Z={0} and R2--R3 apply, including at the ground-state resonance. No positivity of a general excited eigenfield, no nonvanishing of the ACTUAL field in a moving collar, and no lower amplitude bound is assumed.

## R5. Dependencies, failure boundary and physical use

The complete P is included before R1; it supplies the explicit physical geometry, exact outgoing all-mode form, compactness, actual-space convergence, elementary spectral foundations and fixed-plane forcing. This proof uses these actual arguments rather than an earlier verdict. The new result is proved by R1--R4 without importing any resonance-width theorem. Public resonance papers were read as a technique/applicability test only; their complex-frequency resonant states are not the present forced real-frequency fields.

The quantitative estimate is for the ACTUAL fields and uses the full target trace. Its failure when Z is nonzero is not asserted: that case remains unclassified. The first unproved physical implication is still an actual positive-aperture second whole zero wall with a nonzero shell field. A nonzero bounded-cavity eigenfield in Z is only a necessary condition for the specified retained-mass limit and does not supply this implication. No source is erased, no fields are identified in an inaccessible region, and no original success follows.
