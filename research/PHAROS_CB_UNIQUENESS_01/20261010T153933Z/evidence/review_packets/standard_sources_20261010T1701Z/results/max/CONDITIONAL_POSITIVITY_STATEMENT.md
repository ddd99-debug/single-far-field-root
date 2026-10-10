Fix d in S^2={omega in R^3:|omega|=1}. Let A be the complex algebra of restrictions to S^2 of polynomials in three real variables, with involution f*=conjugate(f). Let I_d={R in A:R(d)=0}. Let L:A->C be complex linear, Hermitian (L(conjugate(f))=conjugate(L(f))), and satisfy L(1)=0 and L(conjugate(R)R)>=0 for every R in I_d. No continuity of L is assumed.

Write Pi=I_3-dd^T, the orthogonal projection onto the tangent plane T_d S^2. For a smooth function f on S^2, grad_S f(d) and Hess_S f(d) denote its Riemannian gradient and covariant Hessian at d for the round unit sphere; the Hessian is regarded as a 3 by 3 bilinear form which is zero in the radial direction. Matrix contraction is Q:H=sum_ij Q_ij H_ij.

Then there is a unique triple (b,Q,nu), where b is a real vector with b.d=0, Q is a real symmetric positive semidefinite 3 by 3 matrix satisfying Qd=0, and nu is a positive Borel measure on S^2\{d} satisfying integral |omega-d|^2 dnu(omega)<infinity, such that, for every f in A,
L(f)=b.grad_S f(d)+(1/2)Q:Hess_S f(d)
 + integral_{S^2\{d}} [f(omega)-f(d)-grad_S f(d).(omega-d)] dnu(omega).
The integral is absolutely convergent. Conversely, every such triple defines a functional with the stated properties. In particular these algebraic hypotheses imply an extension given by this formula to C^2(S^2), bounded for its C^2 norm; they do not imply a finite signed measure representation.

For the polynomials P_N(omega)=((1+d.omega)/2)^N, N=0,1,2,..., one has exactly
L(P_N)=-(N/4)tr Q - integral_{S^2\{d}} [1-((1+d.omega)/2)^N] dnu(omega).
Thus -L(P_N) is nonnegative and nondecreasing. The detector sequence is bounded if and only if Q=0 and nu(S^2\{d})<infinity, and in this case its limit is -nu(S^2\{d}); it imposes no restriction on b.

The stronger bound |L(f)|<=C ||f||_{C(S^2)} for all f in A and some finite C holds if and only if Q=0, nu is finite, and b=integral Pi(omega-d) dnu(omega). In that case the unique representing signed measure is
mu=nu-nu(S^2\{d}) delta_d,
where nu is extended by zero at d. In particular every nonzero L with this stronger bound has a strictly negative atom at d.

More specifically, let sigma be ordinary surface area on S^2, and let beta be any nonzero real tangent vector at d. The functional
L_beta(f)=integral_{S^2}[f(omega)-f(d)] dsigma(omega)+beta.grad_S f(d)
satisfies all the above algebraic hypotheses and L_beta(|R|^2)>0 for every nonzero R in I_d. For every N it satisfies L_beta(P_N)=-4*pi*N/(N+1), exactly the same detector values as the signed measure sigma-4*pi*delta_d, but L_beta has no finite signed measure representation.

This theorem concerns polynomial functionals. It asserts neither that each such functional is realized by a Helmholtz shell eigenfield nor the existence of a pair of scattering obstacles.
