# Independent screen: directional ODE and product full-zero cells

Terminal verdict: CHECKPOINT

RH_MODE=RETHLAS_ONLY. This is a bounded independent mathematical screen of the parent-supplied argument, not a native-verifier result or final nonauthor audit. No frozen helper file was changed.

## Finding

The proposed exclusion is sound with the details below made explicit. No counterexample satisfying all of its hypotheses was found. The strongest clean version uses an L2 Fourier argument on complete exterior lines; exponential-polynomial cancellation need not be a separate dependency.

## Exact directional-ODE hypothesis and proof

D must be a **nonempty** admissible obstacle, e a nonzero real direction (normalize |e|=1), and P a nonzero polynomial with constant real or complex coefficients. Suppose P(partial_e)U=0 on a nonempty open subset of the connected physical exterior G.

U is real analytic there. Thus P(partial_e)U is analytic and vanishes throughout G. For every fixed derivative order, the outgoing scattered field satisfies D^alpha u^s=O(|x|^{-1}) at infinity. This follows from its uniform O(|x|^{-1}) bound and fixed-radius interior derivative estimates for Helmholtz: the constants are independent of the center of a far-away ball. One may obtain those estimates by lifting u^s(x) exp(ks) to a harmonic function in four variables.

Consequently

    P(ik d dot e) exp(ik x dot d) = -P(partial_e)u^s(x)=O(|x|^{-1}),

which forces P(ik d dot e)=0 by taking absolute values. Therefore P(partial_e)u^s=0 in G.

Choose R with closure D inside B_R and with the outgoing O(|x|^{-1}) estimate valid outside B_R. For every y in e-perp with |y|>R, the **whole** line y+t e lies in G. Its restriction f_y(t)=u^s(y+t e) satisfies the constant-coefficient ODE P(d/dt)f_y=0 and

    |f_y(t)|<=C/(|y|^2+t^2)^(1/2).

In particular f_y belongs to L2(R), since integral_R (|y|^2+t^2)^{-1}dt=pi/|y|. Fourier transformation in the sense of tempered distributions gives

    P(i xi) fhat_y(xi)=0.

By Plancherel fhat_y is an L2 function. The polynomial P(i xi), as a polynomial of real xi, has only finitely many zeros unless P is the zero polynomial. An L2 function supported on that finite set is zero. Hence f_y=0. This proves u^s=0 on the open set {|projection_{e-perp}x|>R}. Analytic continuation gives u^s=0 throughout connected G, and its whole-boundary condition then forces exp(ik x dot d)=0 on nonempty partial D, an impossibility.

The nonempty-obstacle condition is essential for this intermediate statement: for the empty obstacle, U is the plane itself and satisfies many such ODEs. The product-cell exclusion itself is also true in the empty case because a plane never vanishes, but it should be handled separately if empty obstacles are admitted.

## Rough product: the zero-boundary space

Let A be a nonempty bounded open subset of e-perp, I=(a,b), ell=b-a>0, and C=A+I e a subset of G. Interpret the entire zero-boundary assumption as the continuous exterior value U=0 at every point of partial C. Smooth physical exterior regularity gives a uniform bound M for |grad U| on C, including when partial C meets the material boundary.

There is a useful minor subtlety with a modulus cutoff on this general C: C may contain interior zeros of U, unlike a nonzero component. Pointwise gradient convergence of chi(|U|/epsilon)U at such zeros is not automatic. The original modulus proof can be repaired using grad U=0 almost everywhere on {U=0}. A cleaner independent proof uses distance and avoids any assertion about the interior zero set.

Put delta(x)=dist(x,partial C). A nearest boundary point q exists, and the segment from x toward q except its endpoint lies in B(x,delta(x)) subset C. Integration of grad U along this segment and U(q)=0 give

    |U(x)|<=M delta(x).

For a fixed smooth cutoff chi with chi=0 on [0,1], chi=1 on [2,infinity), define U_epsilon=chi(delta/epsilon)U. It is an H1 function compactly supported inside C. Since delta is Lipschitz with |grad delta|<=1 almost everywhere, on its transition layer

    |U grad chi(delta/epsilon)|<=2M ||chi'||_infinity.

Both U_epsilon and its gradients converge to U and grad U almost everywhere in C, and are uniformly bounded on this finite-volume domain. Thus U_epsilon->U in H1(C). A compactly supported H1 function in C can be mollified with support still in C, so U belongs to H_0^1(C). This proof permits disconnected A and arbitrarily rough partial A.

## Longitudinal projection and the cutoff frequency

Let s_n(t)=sin(n pi(t-a)/ell), omega_n=n pi/ell, and

    a_n(y)=(2/ell) integral_a^b U(y+t e) s_n(t) dt.

The projection is bounded H1(C)->H1(A) by Cauchy–Schwarz in t. Approximate U in H1(C) by functions in C_c^infinity(C). Their projected functions lie in C_c^infinity(A), since the projection of a compact subset of C to A is compactly contained in A. Therefore a_n belongs to H_0^1(A).

For phi in C_c^infinity(A), phi(y)s_n(t) belongs to H_0^1(C), even though it is not compactly supported in the open interval. The Helmholtz weak equation extends to this test by H_0^1 density. Integration by parts in t is justified first for compact smooth approximations to U and then by H1 convergence; the resulting identity is

    integral_A grad a_n dot conjugate(grad phi)
       =(k^2-omega_n^2) integral_A a_n conjugate(phi).

Testing by a_n gives

    integral_A |grad a_n|^2=(k^2-omega_n^2) integral_A |a_n|^2.

For omega_n>k this forces a_n=0. At omega_n=k it first forces grad a_n=0; the bounded-domain H_0^1 Poincare inequality then forces a_n=0 as well. This equality case should not be omitted. Poincare follows by zero extension into any enclosing square, so no regularity or connectivity assumption on A is needed.

Only finitely many n remain. Completeness of the sine system gives the finite expansion

    U(y+t e)=sum_{omega_n<k} a_n(y)s_n(t)

in L2(C). Accordingly the nonzero polynomial operator

    P(partial_e)=product_{omega_n<k} (partial_e^2+omega_n^2)

annihilates U distributionally on C; derivatives in the transverse variables do not occur, so no extra regularity of a_n is needed for this step. Smoothness of U promotes this to pointwise annihilation. An empty product is the constant operator one, in which case the expansion says U=0 directly. Every case contradicts the directional-ODE result for a nonempty physical obstacle.

## First unsupported extension and scope

The first unsupported extension toward the original problem is that an arbitrary curved bounded nonzero component could be reduced to such a product while retaining a constant-coefficient Euclidean differential operator that commutes with Helmholtz. A general coordinate straightening produces variable metric coefficients, couples the longitudinal modes, and does not preserve that global directional ODE. This review supplies no physical counterexample to general uniqueness and no exclusion of all curved full-zero cells.

## Reproducibility and grounding

No numerical computation is involved. Native search_arxiv_theorems was called for the full directional-ODE claim; it returned unrelated nonexistence and exterior Helmholtz flux statements, none imported. The review uses only the physical hypotheses, explicitly stated elementary functional-analytic facts, and the displayed derivations. The parent remains responsible for the full candidate packet and fresh native verification.
