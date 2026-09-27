# Actual distorted-field local jets and first-order normal-test obstruction
Status: AUTHOR_RESEARCH, C088 lead derivation; not independently verified.

## Exact input and distinction
D is any nonempty bounded smooth sound-soft obstacle with connected exterior G. k>0 is fixed. U_D^h is the actual total response to the Herglotz mathematical test Hh, h in L2(S2), not an additional measured equal incidence. The original data remain one prescribed unit plane. Phi_D is the actual outgoing Dirichlet Green kernel, with (Delta_x+k^2)Phi_D=-delta_y and zero trace on every wall.

## Local 2-jet span
At x0 in G, the vectors (u,grad u,Hess u)(x0) for actual U_D^h span exactly the complex jets satisfying tr Hess=-k^2 u. Proof: if J=alpha+b.grad+B:Hess, B symmetric, annihilates every such response, form v(x)=J_y Phi_D(x,y)|y=x0. Mixed reciprocity gives v's full far amplitude J_y U_D(y,-hat x)|x0=0 (normalization v=e^(ikr)v_infty/(4pi r)). Rellich and connectedness of G minus one point imply v=0 away from x0. The Green kernel equals e^(ik|x-y|)/(4pi|x-y|) plus a smooth regular part near x=y=x0. Its singular expansion yields first the r^-3 coefficient 3 omega.B.omega-tr B=0, hence B=beta I; then the r^-2 dipole forces b=0; finally the r^-1 coefficient forces alpha=k^2 beta. Therefore J=beta(Delta+k^2), the sole jet relation. This argument concerns the field away from x0: for J=beta L the distribution v=-beta delta_x0 need not vanish. Forgetting that delta would invalidate the proof. Finite-dimensional annihilator duality gives the asserted span. No bounded-cost whole-field inverse follows.

## First-order classification on the ACTUAL test family
Let O subset G be connected open, V real C3 and a complex C2, and P=V.grad+a. Suppose L(P U_D^h)=0 on O for every h. The commutator is
[L,P]u=2 sym(DV):Hess u+(Delta V+2grad a).grad u+(Delta a)u.
The jet result implies sym DV=lambda I, Delta V+2grad a=0, Delta a=2k^2 lambda. Divergence of the conformal Killing equation in dimension3 gives Delta V=-grad lambda. Thus grad a=(grad lambda)/2, while divergence again gives 3 Delta lambda=-Delta lambda, hence Delta lambda=0. Consequently Delta a=0 and k>0 forces lambda=0. Then V is Euclidean Killing, V(x)=b+Omega x with Omega skew, and a is constant. This proves the classical local classification from actual distorted tests, without assuming their freely prescribed local germs. It does NOT assert that a differential operator preserving one physical field preserves all tests.

## Whole inner wall and positive normal attempt
If P preserves zero trace on every inner material wall for all h, then V.nu=0 there. Indeed on a patch where V.nu is nonzero, all q_D^h would vanish; each U_D^h would have zero Cauchy data on that open patch and hence vanish in G, contradicting a chosen nonzero entire Herglotz incidence plus outgoing correction. Thus no such patch exists. This avoids any unwarranted pointwise lower bound for q.
If Gamma2 is a closed target surface enclosing D, divergence V=0 gives int_Gamma2 V.nu2=0; a strictly positive normal component everywhere is impossible. A tangential Killing field on a bounded obstacle integrates to a bounded preserving Euclidean motion; translations and nonzero-pitch screws cannot preserve a bounded set. The only possible nonzero geometric flow is a rotation about some axis, so a genuinely nonrotational D admits no nonzero such V. This is an obstruction to a universal first-order normal test, not to an original pair.

## Exact normal lift and repair at shell resonance
For a smooth shell Omega between Gamma1 and Gamma2, any phi in its FULL Dirichlet eigenspace E at k^2, and any Helmholtz psi with zero Gamma1 trace, choose a real smooth V zero near Gamma1 and V=rho nu2 on Gamma2. Set eta=V.grad psi. Green's identity gives
int_Gamma2 rho (partial_nu2 psi) conjugate(partial_nu2 phi) = -int_Omega conjugate(phi)[L,V.grad]psi.
To repair eta into a homogeneous test without changing its two wall values requires y in H1_0(Omega), Ly=-L eta. Fredholm compatibility requires int_Omega conjugate(phi)L eta=0 for every phi in E. Taking psi=phi nonzero and rho strictly positive violates it, because the boundary pairing is strictly positive by Cauchy uniqueness. Thus the omitted commutator cannot be erased by a zero-wall repair. This is the standard complete Cauchy/Fredholm obstruction applied to the attempted normal test. It does not forbid a nonlocal test or geometry-specific full matching.

## First remaining arrow
An actual original same-data pair supplies no universal test-preserving differential symmetry. The above excludes a specific positivity/normal-lift strategy, not actual q membership in the joint annihilator. No original uniqueness or counterpair follows.
