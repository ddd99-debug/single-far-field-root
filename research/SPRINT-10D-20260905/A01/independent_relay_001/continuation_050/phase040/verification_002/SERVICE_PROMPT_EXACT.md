Run_id: 20260917T210113Z_2ea35fab932a. Statement: # Actual three-mode geometric control and its whole-target test

Fix the original k>0 and d in S^2, with incident field p_d(x)=exp(ik x dot d) of coefficient one. Let x_1 be the first positive zero of j_1, R=x_1/k, and fix L>R and T>L. On S^2 set a(omega)=product_(j=1)^3(1-omega_j^2), and for sufficiently small epsilon>0 set
 C_epsilon={R<r<L:(r-R)(L-r)a(omega)>epsilon^2}.
Choose a fixed smooth radial chi equal to1 on a neighborhood of closure(B_R) and0 near and outside S_L. For a small REAL symmetric matrix B define T_B(x)=x+chi(r)Bx, the physical shield D_(epsilon,B)=T_B C_epsilon and the target solid K_B=(I+B)B_R. All are actual subsets of Euclidean three-space; all scattering fields below use the full outgoing operator.

(A) C_epsilon has smooth one-sided boundary and connected exterior. Both D_(epsilon,B) and D_(epsilon,B) union K_B are bounded smooth original-admissible obstacles with connected exteriors, and are distinct. The full Dirichlet k^2 eigenspace in B_R has dimension THREE, with a real L2-orthonormal basis phi_j=c j_1(kr)omega_j. In the actual pulled-back scattering space V_epsilon in H1(B_T), removing precisely this full eigenspace by ell_j(v)=integral_(B_R)phi_j v gives a uniformly bounded complement inverse for small epsilon,B. Let w_j be its unique outgoing lifts with ell_i(w_j)=delta_ij, and Z_ij=B_B(w_i,w_j), where B_B is the complete symmetric bilinear outgoing form specified in the proof. Then Z is the actual complex symmetric Schur matrix. Uniformly along epsilon->0, B->0,
 D_B Re Z[H] -> L(H)=-(2k^2/5)(2H+tr(H)I),
an isomorphism of the six-dimensional REAL symmetric matrices. No finite-mode replacement of the PDE is used.

(B) For each sufficiently small epsilon one can choose a scalar sigma_epsilon->0 with B_epsilon^0=sigma_epsilon I such that
 Z_(epsilon,B_epsilon^0)=-i g_epsilon I,  g_epsilon>0,  g_epsilon->0.
Writing f_j^0 for the complete outgoing far fields of these lifts, the exact radiative Gram is integral f_i^0 conjugate(f_j^0)=g_epsilon delta_ij/k. Choose e_epsilon maximizing the Euclidean norm of b_epsilon^0(e)=4pi(f_1^0(-e),f_2^0(-e),f_3^0(-e)). There exist a real symmetric H_epsilon with eigenvalues -1,0,1 and an actual real B_epsilon satisfying
 ||B_epsilon-B_epsilon^0||<=C g_epsilon,
 Re Z_(epsilon,B_epsilon)=g_epsilon H_epsilon,
 Im Z_(epsilon,B_epsilon)=-g_epsilon I+O(g_epsilon^(3/2)).
Here Im is entrywise imaginary part. The actual coefficient-one plane p_(e_epsilon) has modal coefficients alpha_epsilon, determined by the exact equation Z alpha=b with b_j=4pi f_j(-e_epsilon). They satisfy ||alpha_epsilon||->infinity. For all sufficiently small epsilon the least singular value of the real 3-by-2 matrix
 [Re(alpha_epsilon/||alpha_epsilon||), Im(alpha_epsilon/||alpha_epsilon||)]
is at least 1/8. Thus its two real phases are uniformly independent; no freely prescribed cavity forcing or coefficients are substituted for the plane.

(C) Choose a rotation O_epsilon with O_epsilon e_epsilon=d and use the actual obstacle D_epsilon=O_epsilon D_(epsilon,B_epsilon), target K_epsilon=O_epsilon K_(B_epsilon), and its actual physical total field U_epsilon for the SAME original p_d. Put A_epsilon=||alpha_epsilon||. After zero extension through the solid and pullback by O_epsilon T_(B_epsilon),
 ||U_epsilon/A_epsilon-sum_j(alpha_(epsilon,j)/A_epsilon)phi_j||_(H1(B_T)) ->0.
Every sequence has a subsequence for which the right-hand coefficients converge to a unit vector with independent real/imaginary parts. This limiting complex dipole has a complete zero sphere S_R and exactly two critical normal-trace points on it. No division at those points is performed. The actual cavity mass M_epsilon=integral_(K_epsilon)|U_epsilon|^2 tends to infinity, M_epsilon/A_epsilon^2->1. The COMPLETE target residual J_epsilon=integral_(boundary K_epsilon)|U_epsilon|^2 satisfies J_epsilon/A_epsilon^2->0 and J_epsilon/M_epsilon->0. No limit for J_epsilon itself is claimed.

(D) The SAME real matrix tuning in(B) splits the three closed Dirichlet eigenvalues of K_(B_epsilon) near lambda_epsilon=k^2/(1+sigma_epsilon)^2: in increasing order their differences from lambda_epsilon, divided by g_epsilon, tend respectively to -1,0,1. Each is simple for all sufficiently small epsilon; every other eigenvalue stays away from k^2. Consequently the k^2 eigenspace of this actual target solid has dimension at most one, J_epsilon>0, and D_epsilon and D_epsilon union K_epsilon have UNEQUAL full complex far fields. This is an executed hostile endpoint test on these actual fields, not exclusion of all multiple-mode constructions or all nearby targets with an epsilon-independent radius.

This scoped theorem establishes actual real multiple-mode matrix control and fixed-plane excitation with two independent phases, and tests its actual full target. It is NOT an original counterpair, full-class uniqueness, source-removal theorem, global continuation, or an exact second-wall correction. The original Goal remains ACTIVE/UNRESOLVED.


# Extension E: complete actual affine repair test

There exists delta>0 depending on k and R=x_1/k such that for EVERY real symmetric B with ||B||<delta and EVERY bounded smooth original-admissible obstacle D with closure(D) disjoint from closure(K_B), K_B=(I+B)B_R, the actual coefficient-one total field for the fixed p_d cannot vanish on the WHOLE boundary of K_B. Here the exterior of D is connected, and no symmetry, size, topology or spectral condition on D is imposed. The conclusion concerns a fluid target ellipsoid near this particular ball, not all target geometries or the full original obstacle class. In particular EVERY positive-epsilon affine target correction in the construction (A)-(C), not only the distinct-eigenvalue choice in(B), fails the exact target-wall test. Where D union K_B is also original-admissible, the two complete far fields are unequal.
. Proof:
# Complete direct proof of the actual three-mode construction

## 1. Dependencies, norms and full radial foundations

All operators and eigenfunctions in this proof are full three-dimensional ones. Matrices have Euclidean operator norm; H=H1(B_T) is the fixed ambient space. Complex forms a are linear in the first entry and conjugate-linear in the second. The bilinear form is B(u,v)=a(u,bar(v)). The complete local carrying text F, appended verbatim, proves the full sphere outgoing DtN, its factorial harmonic tail, compact perturbation/Fredholm alternative, connected-exterior uniqueness and interior unique continuation, smooth Dirichlet regularity, far-field map and Rellich implication. Its symbol R for the truncation radius is T here. Its proof, not an earlier verdict, is used. The only new proof below is A; no other earlier physical construction is assumed.

For clarity the spectral compactness used below is also elementary. On H0^1 of a fixed bounded smooth domain, extension by zero into a cube gives Poincare's inequality by integration on coordinate lines. The gradient form therefore solves the positive Dirichlet inverse by the Hilbert space representation theorem. Its inclusion into L2 is compact: Fourier coefficients on an enclosing cube have a squared tail bounded by a constant times N^-2 times the gradient norm. The inverse on L2 is compact, positive and self-adjoint. Successively maximizing its quadratic form on orthogonal complements gives a complete orthonormal eigenbasis: if a nonzero orthogonal complement remained, positivity and the same maximization would give a further eigenvector. Compactness forces its nonzero eigenvalues to tend to zero and gives finite multiplicities. This proves discreteness and the min-max characterization for the full Dirichlet Laplacian. The same construction with uniformly positive pulled-back gradient and mass forms applies on the one fixed reference domain. No assumption about radial-only spectra is made.

## 2. The full triple eigenvalue and exact normal Gram

j_1(z)=(sin z-z cos z)/z^2. Its numerator has derivative z sin z, is positive on (0,pi], strictly decreasing on (pi,3pi/2), and is negative at3pi/2. Thus its first positive zero x_1 is unique in (pi,3pi/2). It is simple, either by the strict derivative there or by uniqueness of the radial ODE. At this zero j_0(x_1)=cos x_1 is nonzero, and the exact recurrence j_(l+1)=(2l+1)j_l/z-j_(l-1) gives
 j_2=-j_0, j_3=-5j_0/x_1, j_4=(1-35/x_1^2)j_0.
These are nonzero. Since pi<16/5, x_1<24/5 and x_1^2<576/25<30, every l>=5 is excluded by the radial energy identity
 integral_0^R [r^2|u'|^2+l(l+1)|u|^2]=k^2 integral_0^R r^2|u|^2.
Indeed l(l+1)>k^2R^2. For l<=4 regularity at the origin selects precisely j_l; its second solution y_l is not an H1 regular solution. Angular harmonic expansion is complete by restriction of homogeneous harmonic polynomials and density of polynomials on the sphere (or the usual spherical separation/compact spectral construction). Therefore only degree1 occurs, with its three coordinate harmonics. The functions phi_j=c j_1(kr)omega_j, with positive common c chosen to make their L2 norm1, give the FULL eigenspace. Zero extension lies in H. The normal derivatives on S_R are beta omega_j with beta=c k j_1'(kR) nonzero. Discreteness gives a positive gap from every other Dirichlet eigenvalue to k^2.

The bound pi<16/5 used here can be proved, without decimal evidence, from pi=16 atan(1/5)-4 atan(1/239), the tangent addition formula and the alternating bounds x-x^3/3<atan x<x. No numerical spectral root is being certified by a cutoff.

## 3. Actual six-passage geometry and its topology

The level h=(r-R)(L-r)a(omega) is analytic on the shell. Its zero angular set consists exactly of the six coordinate-axis directions. Near each such direction, in transverse coordinates s in R^2, a=|s|^2+O(|s|^4), with gradient 2s+O(|s|^3). Thus there is no sufficiently small positive angular critical value. Away from these six neighborhoods a has a positive minimum. At a positive level, a radial critical point of h is possible only at r=(R+L)/2; the preceding angular fact excludes a simultaneous critical point for all sufficiently small epsilon. The level epsilon^2 is compactly inside the open shell. Consequently its entire boundary is a compact smooth one-sided hypersurface. It may have more than one component; no component assumption is required.

We prove connectedness of the actual exterior, including the passages. For any angular direction select a coordinate with maximal square M. Write the other squares as alpha(1-M),(1-alpha)(1-M) with 0<=alpha<=1; their signs can be retained continuously. Put u=1-M and b=max(alpha,1-alpha), so u<=1/(1+b). Moving toward the selected signed coordinate axis decreases u to0 and gives
 a=u(1-alpha u)(1-(1-alpha)u),
 da/du=1-2u+3alpha(1-alpha)u^2.
The last derivative is decreasing for 0<=u<=1/(1+b), since its derivative is at most -2+6(1/4)(2/3)=-1. At the upper endpoint its value is (1-b)(2b-1)/(1+b)^2>=0. Thus this angular path cannot increase a. Every fluid point at R<r<L can move along it while retaining the strict fluid inequality h<epsilon^2, and then along the zero-axis radial passage to r>L. Points in B_R connect to such a passage; points outside B_L connect in the free outer region. The same reasoning outside closure(B_R), with the positive fluid collar immediately above R, proves connectedness after filling K_0=B_R. Compactness of the positive level ensures that closure(C_epsilon) is separated from closure(B_R) and S_L for every positive epsilon. These are paths in open fluid; boundary points are not used as connecting paths.

Choose chi=1 through r=R+delta and0 for r>=R+2delta, with 0<2delta<L-R. It is constant near0. The map T_B=I+chi(r)B is a global smooth diffeomorphism for all sufficiently small symmetric B: its derivative is uniformly within C||B|| of I, and its displacement is compactly supported, so injectivity follows from the Lipschitz bound less than1, and surjectivity by the contraction x=y-(T_B(x)-x). It is affine I+B on closure(B_R) and identity near S_L and S_T. It preserves the established topology, separation and smooth boundaries. Hence both actual obstacles in(A) are admissible, and their positive volume difference is |det(I+B)| |B_R|. Analyticity of the deformed shield is not asserted or needed.

## 4. Actual ambient spaces and uniform complemented inverse

Let V_epsilon={v in H:v=0 a.e. on C_epsilon}, and V_0={v in H:v=0 a.e. on R<r<L}. Global H1 and zero values on one side of each fixed smooth sphere force zero traces by one-dimensional normal slices. Conversely H0^1 functions extend by zero. Thus V_0 is the direct sum of H0^1(B_R) and the exterior H1 space in B_T minus closure(B_L) with zero trace on S_L, both zero-extended. V_0 is contained in every V_epsilon. If epsilon_n->0 and v_n in V_epsilon_n is H-bounded, its weak limit is zero on every compact subset of the shell away from the six axes, hence on the whole shell a.e. and belongs to V_0. This retains global H1 and boundary sources; it does not analytically continue a field through solid.

Write J_B=det DT_B and A_B=J_B DT_B^-1 DT_B^-T. On V_epsilon use the exact pulled-back form
 a_B(u,v)=integral_(B_T)(A_B grad u dot grad bar(v)-k^2 J_B u bar(v))
                   -<T_k gamma u,gamma v>.
T_k is the FULL outgoing sphere operator in F. A_B is real symmetric uniformly positive. These coefficients and each fixed number of B derivatives are uniformly bounded in L-infinity for small B, independently of epsilon. The reference form q_B is its gradient term minus the Laplace sphere operator T_0,l=-(l+1)/T. It is uniformly coercive on the WHOLE H: the gradient/outer-trace norm controls H1 by compactness and the fact that a zero-gradient limit is constant and its outer trace is zero. The remainder K_B=a_B-q_B is compact H->H*, uniformly norm-continuous in B, by the L2 compactness and the decaying sphere multiplier of F. Restrictions to any closed subspace are Fredholm index0. The bilinear form B_B(u,v)=a_B(u,bar(v)) is symmetric, because the volume tensor is symmetric and T_k is diagonal in a real spherical harmonic basis. This is an exact full outgoing reciprocity, not a self-adjointness assertion.

Put ell_j(v)=integral_(B_R)phi_j v and W_epsilon=V_epsilon intersect all three kernels ell_j. At epsilon=0,B=0 the form on W_0 has zero kernel. For its cavity part, tests in the missing span of phi_j give zero automatically by their full Dirichlet eigenfunction identity, so a restricted null vector solves the whole cavity eigenproblem. Orthogonality to the full three-dimensional eigenspace makes it zero. The exterior part is zero by F's filled-ball outgoing uniqueness. Index0 then gives an inverse.

For all sufficiently small positive epsilon, the W_epsilon inverses at B=0 are uniformly bounded. Otherwise take norm-one approximate null vectors u_n with restricted dual norms tending0. Their weak limit belongs to W_0, every W_0 test belongs to W_epsilon_n, and the limit is zero by the preceding uniqueness. Testing with u_n makes a_0(u_n,u_n)->0. Compactness of K_0 and coercivity of q_0 contradict the norm-one normalization. Index0 gives surjectivity. Uniform smallness of a_B-a_0 and the Neumann series give the same bound for all ||B||<=b_0, after fixing a sufficiently small b_0. Conjugation preserves W_epsilon, so this also proves the bilinear inverse. This is a precise actual-space inverse after removing the full eigenspace, not a uniform inverse of the resonant total problem.

Define w_j=phi_j+v_j with v_j in W_epsilon by B_B(w_j,t)=0 for all t in W_epsilon. It exists uniquely, is uniformly H-bounded, and has uniformly bounded first and second B derivatives: differentiate this equation on its fixed space W_epsilon and use the just-proved inverse and coefficient bounds. ell_i(w_j)=delta_ij, ell_i of every derivative is zero. Let Z_ij=B_B(w_i,phi_j)=B_B(w_i,w_j). Then Z is symmetric and
 B_B(w_i,t)=sum_j Z_ij ell_j(t) for EVERY t in V_epsilon.       (1)
In physical coordinates each lift is outgoing and has the actual zero obstacle trace, but retains the cavity volume forcing sum_j Z_ij J_B^-1 phi_j composed T_B^-1 in -(Delta+k^2)w_i. No lift is falsely called a source-free physical total field.

If epsilon_n->0 and B_n->0, w_j->phi_j strongly in H. Weak compactness and fixed W_0 tests identify the limit phi_j by the complemented inverse. For v_n=w_j-phi_j in W_epsilon_n, its equation gives a_(B_n)(v_n,v_n)=-a_(B_n)(phi_j,v_n)->0. Compact remainder and coercivity upgrade to strong convergence. The same proof when B_n=sigma_n I and sigma_n->sigma in a small fixed interval gives w_j->phi_j too, because throughout the cavity the exact scalar-scaling identity is
 B_(sigma I)(phi_i,t)=k^2[(1+sigma)-(1+sigma)^3] ell_i(t), t in V_0.  (2)
The W_0 inverse at sigma is retained by the same small-parameter bound. These sequential statements imply the corresponding uniform convergence on the compact scalar interval.

## 5. Exact six-dimensional derivative and scalar cubic tuning

Differentiating Z and using ell(w_i')=0 and the complement equations removes BOTH lift-derivative terms:
 D_B Z[H]_ij=(D_B B_B[H])(w_i,w_j).                       (3)
Therefore the strong convergence in section4 alone gives convergence of this derivative to the metric derivative at phi_i,phi_j. At B=0 it equals the negative boundary normal Gram. Here is a direct derivation to avoid an unproved shape formula. With V(x)=chi(r)Hx, the differentiated volume integrand is
 (div V)(grad u dot grad v-k^2uv)-grad u dot(DV+DV^t)grad v.
For Helmholtz u,v this is the divergence of
 V(grad u dot grad v-k^2uv)-(V dot grad u)grad v-(V dot grad v)grad u.
Expanding derivatives and using Delta u=-k^2u, Delta v=-k^2v verifies the equality. On S_R both u,v vanish and their gradients are purely normal; the flux is -(V dot nu)partial_nu u partial_nu v. There is no sphere-DtN contribution because V is zero near S_T. Substituting the normals beta omega_i gives
 L(H)_ij=-R^3 beta^2 integral_(S^2) (omega^t H omega)omega_i omega_j
        =-kappa(2H_ij+tr(H)delta_ij), kappa=4pi R^3 beta^2/15.
The fourth moment identity follows by sign symmetry, rotation invariance and integral1=4pi: integral omega_1^4=4pi/5 by a polar integral, and integral omega_1^2 omega_2^2=4pi/15 by expanding (sum omega_i^2)^2. Evaluate H=I also in(2); its derivative is -2k^2 I. Thus kappa=2k^2/5. In particular L is invertible, with
 L^-1(Y)=-(5/(4k^2))Y+(tr Y/(4k^2))I.                    (4)
Equations(3) and the uniform second derivative bound give exactly the convergence claimed in(A), also along the scalar roots below. No high modes were discarded in obtaining it.

At B=sigma I the shield, form and moment projection commute with all coordinate sign flips and permutations. The moment vector transforms as the usual real vector representation. Uniqueness of the lifts gives the same transformation for Z. Commuting with the sign flips forces Z diagonal, and commuting with permutations forces all diagonal entries equal: Z=z_epsilon(sigma) I. By(2) and strong convergence,
 z_epsilon(sigma)->k^2[(1+sigma)-(1+sigma)^3]
uniformly on a sufficiently small compact interval [-s_0,s_0]. Its limiting real part is positive at -s_0 and negative at s_0 and has only the root0 there. Continuity and the intermediate value theorem give at least one sigma_epsilon with Re z=0 for each small epsilon. Every choice tends0. Neither uniqueness nor continuous selection is needed.

## 6. Full radiative loss and actual plane load

Let f_i be the outgoing far field of w_i, using w_i(r omega)=exp(ikr) f_i(omega)/r+O(r^-2). The fixed-sphere map H->C^m(S^2) is bounded for every fixed m by F. Since ell_j(bar(w_i))=delta_ij, (1) gives a_B(w_i,w_j)=Z_ij. The real volume tensor and the outgoing flux identity give, by polarization,
 (Z_ij-conjugate(Z_ji))/(2i)=-k integral f_i conjugate(f_j).       (5)
For a single function the flux is k integral|f|^2 from its full outgoing expansion; polarization supplies every mixed term. As Z is symmetric, its entrywise imaginary part is real symmetric, so the Gram matrix on the right is real symmetric as well. At the scalar root write Z=-i g_epsilon I. Equation(5) gives g_epsilon>=0, and if it were0 then Z=0 and (1) would make each nonzero lift a homogeneous outgoing Dirichlet solution of the connected actual exterior. Uniqueness F contradicts ell_i(w_i)=1. Thus g_epsilon>0. Strong convergence w_i->phi_i, whose outer trace is zero, gives g_epsilon->0 and
 integral f_i^0 conjugate(f_j^0)=(g_epsilon/k)delta_ij.            (6)

For any actual incident direction e let v_e in W_epsilon solve the plane load there. Its H norm is uniformly bounded, including all e in S^2. The actual pulled-back total field has the exact decomposition
 U=sum_i alpha_i w_i+v_e,       Z alpha=b(e).                     (7)
Indeed moment decomposition gives the first equality from the complemented equation; test the actual equation with w_j, use symmetry and B_B(v_e,w_j)=0 for the second. The load is the unchanged exterior plane load, because T_B is identity near S_T:
 b_j(e)=integral_(S_T)[w_j partial_r p_e-p_e partial_r w_j]=4pi f_j(-e). (8)
For the last equality use the exterior representation
 w(x)=integral_(S_T)[w(y)partial_(r_y)Phi_k(x,y)-Phi_k(x,y)partial_r w(y)]dS,
 Phi_k=exp(ik|x-y|)/(4pi|x-y|), |x|>T.
Green's second identity in the outer annulus gives this sign; the inner annular normal is -radial. Its far-field expansion uses exp(-ik hat(x) dot y). The representation only needs the homogeneous equation outside S_T, so no missing cavity-volume term is being suppressed. Symmetry of the full T_k permits the displayed load identity.

At the scalar root (6) implies
 integral_(S^2)|b^0(e)|^2=48pi^2 g_epsilon/k.
Choose a maximum e_epsilon. Then |b^0(e_epsilon)|>=sqrt(12pi g_epsilon/k), so it is nonzero. This is a linked evaluation vector of the actual plane, not freely specified modal forcing.

## 7. Real tuning producing two independent phases

For a nonzero complex vector b choose a scalar phase theta so that the real and imaginary parts of b'=exp(-i theta)b are orthogonal, the first of length a at least the second length c. This is just diagonalizing their real 2-by-2 Gram by a planar rotation (choose the larger eigenvalue first). Write b'=a v+i c q with v,q orthonormal real vectors, a>=c>=0. If c=0 choose any q perpendicular to v. Choose a unit t perpendicular to both and set H_epsilon=v t^t+t v^t. It is real symmetric with eigenvalues -1,0,1. Direct inversion gives
 (H_epsilon-iI)^-1 b'=(a/2)t-cq+i(a/2)v.                (9)
Its real and imaginary parts are orthogonal, each norm at least |b|/(2sqrt2); its total norm lies between |b|/sqrt2 and |b|. Multiplication back by exp(i theta) rotates its two real columns without changing their singular values.

Apply this choice to b=b^0(e_epsilon). Put G_epsilon(B)=Re Z_(epsilon,B). At B0=sigma_epsilon I, G_epsilon=0 and its derivative L_epsilon tends to the isomorphism L in(4). Its inverses are uniformly bounded, and the second derivative is uniformly bounded. The equation
 G_epsilon(B0+Delta)=g_epsilon H_epsilon
has a solution ||Delta||<=C g_epsilon by a concrete contraction: write G=L_epsilon Delta+R_epsilon(Delta), with |R|<=C|Delta|^2 and |DR|<=C|Delta|, and iterate Delta=L_epsilon^-1(gH-R(Delta)) on a closed ball of radius C_0 g. A large fixed C_0 and small g make it invariant and a contraction. Completeness of this six-dimensional REAL ball gives a real solution. No independently assigned imaginary matrix is used.

The full lifts have uniformly bounded B derivatives, so their far fields change in C^0 and L2 by O(g). At B0 their L2 norms are sqrt(g/k). Therefore their actual Gram changes by O(g^(3/2))+O(g^2), and(5) yields
 Z_(epsilon,B_epsilon)=g_epsilon[H_epsilon-iI+E_epsilon], ||E_epsilon||<=C sqrt(g_epsilon).
The actual evaluation load at e_epsilon changes by O(g_epsilon). H_epsilon-iI is normal with inverse norm<=1. Neumann inversion in (7) therefore gives
 alpha=g^-1(H_epsilon-iI)^-1 b^0+e_alpha,
 |e_alpha|<=C(|b^0|/sqrt(g)+1)=o(|b^0|/g),              (10)
where the last equality uses |b^0|>=sqrt(12pi g/k). From(9), ||alpha||>=c |b^0|/g>=c'/sqrt(g)->infinity. The least singular value of the real/imaginary columns of the leading term divided by its norm is at least1/(2sqrt2). Continuity of the two singular values, or the inequality |s_min(X)-s_min(Y)|<=||X-Y|| obtained directly from the defining minimum over unit vectors, and(10) give the conservative bound1/8 for the normalized actual coefficients. This proves(B) on actual real shapes and actual plane data.

## 8. Fixed original direction, full normalized field and sources

Let O_epsilon be a proper rotation with O_epsilon e_epsilon=d. The physical point y=O_epsilon x satisfies p_d(y)=p_(e_epsilon)(x), so rotating the entire actual obstacle and solution gives exactly the original fixed coefficient-one plane, not a varied input in the final assertion. Pulling back by O_epsilon T_B returns (7). The uniform lift convergence and bounded v_e give
 U/A-sum_i(alpha_i/A)phi_i ->0 in H, A=||alpha||.
The coefficient vectors lie in the unit sphere of C^3, so have subsequential limits. Their two real columns retain least singular value>=1/8. The corresponding dipole is c j_1(kr)(a dot omega); its boundary normal is c k j_1'(kR)(a dot omega). Its real and imaginary parts are independent linear forms; they vanish simultaneously on exactly the two antipodal directions perpendicular to their real span. The whole sphere is zero, and precisely these two points have zero complete boundary gradient. They are not removed or divided through in any inverse.

J_B is exactly det(I+B) on B_R. Thus M/A^2=det(I+B) integral_(B_R)|U/A|^2->1. The H1 trace onto the INTERNAL fixed sphere S_R is bounded: use a fixed two-sided collar and the one-dimensional slice inequality. Each phi_i has zero trace there. Surface Jacobians of I+B tend uniformly to1. Hence J/A^2->0 and J/M->0, while M->infinity. These statements do not multiply an unspecified o(1) by A^2 to classify J.

All sources remain. In physical coordinates the zero-extended actual total satisfies (Delta+k^2)U_tilde=partial_(nu_D)U delta_(partial D), where nu_D points from solid into fluid. In pullback coordinates its divergence-form operator uses A_B,J_B. Since B->0 and normalized fields converge strongly H1, their normalized distributions converge in H^-1 on interior compact sets to (Delta+k^2)sum a_i phi_i, zero-extended through r>R. This is the nonzero surface source -sum a_i partial_r phi_i delta_(S_R); the two critical points do not make that distribution zero. The limiting sphere is not being asserted to be an additional boundary of a positive-epsilon physical solution.

## 9. Executed closed-target spectral test for the SAME tuned geometry

Put s=1+sigma_epsilon, Delta=B_epsilon-sigma_epsilon I, g=g_epsilon. The actual target is K_B=(I+B)B_R, with Delta=O(g). On H0^1(B_R) use the exact real closed forms
 c_B(u,v)=integral_(B_R) A_B grad u dot grad v,
 m_B(u,v)=integral_(B_R) J_B u v.
Throughout B_R, DT_B=I+B is constant. At B0=sigma I the triple eigenvalue is lambda_s=k^2/s^2, with eigenspace E=span phi_i. Its m_B0 Gram is s^3 I. The other eigenvalues remain uniformly separated from k^2 for s near1 by section2 and exact scaling.

We supply the full finite reduction from these closed forms, without invoking differentiability of individual ordered eigenvalues. Split H0^1=E plus its fixed L2-orthogonal complement Eperp. The form c_B0-lambda_s m_B0 is invertible on Eperp, uniformly for s near1, by the discrete spectral gap and the coercive-plus-compact argument; its inverse H^-1->H0^1 is bounded. Small changes in B and lambda retain it by Neumann series. For lambda=lambda_s+t, solve the complement equation for each phi_i, obtaining real lifts phi_i+eta_i(Delta,t), eta_i in Eperp, ||eta_i||_H1<=C(|Delta|+|t|). The exact real symmetric Schur matrix is
 Q(Delta,t)_ij=(c_B-(lambda_s+t)m_B)(phi_i+eta_i,phi_j+eta_j).
Its kernel is in one-to-one correspondence with the FULL closed eigenspace near lambda_s, since the complement equation was solved exactly. Smooth finite-parameter differentiation gives, uniformly,
 Q(Delta,t)=L_s^c(Delta)-s^3 t I+O((|Delta|+|t|)^2),       (11)
 L_s^c(H)_ij=D_B(c_B-lambda_s m_B)|_(B0)[H](phi_i,phi_j).
The terms from eta derivatives vanish at zero. The coefficient matrices converge to those in section5 as s->1, so L_s^c->L. Likewise L_epsilon=D_B Re Z|_(B0)->L, and the control equation gives L_epsilon Delta=gH_epsilon+O(g^2). It follows that
 L_s^c(Delta)=gH_epsilon+o(g).                            (12)
This comparison concerns the SAME actual Delta, not a freely chosen spectral perturbation.

For completeness there are exactly three eigenvalues counting multiplicity in a fixed small interval about lambda_s: the min-max formula and uniform coefficient/mass bounds make each ordered Dirichlet eigenvalue continuous at B0, with relative error O(|Delta|); apply it to the finite cluster and its immediate neighboring values. High eigenvalues cannot enter that bounded interval by the same relative lower bound. This also puts their shifts t at O(g). Alternatively the exact complement reduction in(11) gives the same localization. For |t|<=Cg, the derivative of Q in t is
 partial_t Q_ij=-m_B(phi_i+eta_i,phi_j+eta_j).
Lift derivatives vanish by the complement equations. The mass Gram is s^3 I+O(g), so this derivative is negative definite, bounded above by -c I. Its three ordered real eigenvalues are continuous and strictly decreasing (use their min-max formula and the negative-definite difference). Equations(11),(12), with the separated eigenvalues -1,0,1 of H_epsilon, give one and only one zero in each interval t/g close respectively to -1,0,1. At a zero the other two eigenvalues are nonzero, because their gaps are asymptotic to g or2g. The kernel is one-dimensional and the corresponding full Dirichlet eigenvalue is simple. This proves all splitting and multiplicity assertions in(D), including no hidden high angular modes. The middle shift may be o(g); no sign or equality to zero is claimed for it.

Suppose now the actual field vanished on WHOLE boundary(K_epsilon). K_epsilon lies entirely in the connected fluid of D_epsilon, so its restriction is a Dirichlet k^2 eigenfunction. It cannot be zero in the whole cavity, since unique continuation on the connected actual exterior would make the entire total field zero, contradicting its plane at infinity. Section9 shows the eigenspace has dimension at most one. Real coefficients give a real generator psi, hence U=c psi there for nonzero c. Set zeta=c/bar(c). The Helmholtz solution U-zeta bar(U) vanishes in the nonempty open cavity and therefore throughout the SAME connected actual exterior. This use of unique continuation does not require bar(U) to be outgoing. At infinity it implies
 exp(ik x dot d)-zeta exp(-ik x dot d)=O(1/|x|).
Along x=td, the sequences t=2pi n/k and t=(2pi n+pi/2)/k force respectively zeta=1 and zeta=-1. Contradiction. Thus J>0. If D_epsilon and D_epsilon union K_epsilon had the same complete far field, Rellich would identify their fields on the connected exterior of the union, whose whole target trace is zero. Smooth regularity of U across the target gives the forbidden trace. Their data are unequal.

The simple-eigenspace physical contradiction is a classical antecedent, not a new general uniqueness theorem. Its new role here is the exact downstream application to the same six-control matrix tuning. The three eigenvalue gaps are of order g_epsilon->0, so this proof asserts no epsilon-independent neighborhood of arbitrary nonround targets. It does not exclude a different control preserving a target degeneracy, critical-pole wall corrections, distant walls, transverse original pairs, or nested ambiguity generally.

## 10. Reproducibility, primary-source comparison and unproved line

The standard-library exact cert.py appended in full checks the finite angular path polynomial, fourth-moment contraction/inverse, root-exclusion rational inequalities, and the complex matrix identity(9). Infinite-dimensional membership, radiation and spectral statements are proved above, not inferred from that arithmetic. F is supplied in full below. No old PASS is a dependency.

Actual native theorem search was run for the multiple Dirichlet Hadamard matrix; its returned magnetic/weighted/unrelated basis results are not imported. Public primary A. El Soufi and S. Ilias, Domain deformations and eigenvalues of the Dirichlet Laplacian in a Riemannian manifold, Illinois J. Math.51(2007),645-666, DOI10.1215/ijm/1258138436, arXiv:0705.1263, was downloaded and extracted. We read the metric/pullback definitions and proofs of Proposition2.1, Corollary2.1 and Lemmas3.1--3.2. Lemma3.2 states that for a bounded regular domain of a real analytic Riemannian manifold and an analytic one-parameter diffeomorphic deformation, the derivatives of the analytic eigenvalue branches at a multiple Dirichlet eigenvalue are the eigenvalues of the quadratic form -integral_boundary v(partial_n phi)^2 on the FULL L2 eigenspace, where v is normal velocity; the branch eigenbasis diagonalizes that form. Its proof differentiates the pulled-back eigen-equations, uses zero traces to cancel eigenfunction derivatives, and polarizes the boundary formula. Its analytic branch construction invokes Rellich--Kato. This is classical spectral antecedent, not an outgoing matrix/plane theorem. We do NOT import its analytic-branch theorem or unprovided Kato parent: sections5 and9 supply the direct metric/divergence and complemented matrix proofs needed here. Our cutoff is smooth in space and finite-parameter smooth; no unjustified assertion of analytic eigenvectors is needed. The downloaded primary text is grounding and scope comparison, not a hidden carrying premise. Searches do not establish worldwide priority.

The first original unproved implication remains exact attainment of a second admissible WHOLE zero boundary by an actual coefficient-one same-plane outgoing field, or a full-class argument excluding every such original ambiguity. Matrix tuning and phase diversity remove only the freely-chosen-modal-coefficient gap in this concrete exploratory construction. The target tested here fails for the proved spectral reason; there is no original counterpair or original uniqueness proof. Final original nonauthor audit and original formalization are NOT_COVERED.


# Full carrying outgoing proof F (exact predecessor text)

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.




# Complete exact arithmetic source

```python
from fractions import Fraction as F
from pathlib import Path
import json
p=Path(__file__).parent
checks={}
checks['full_high_degree_cutoff']=F(24,5)**2<F(30)
checks['j4_nonzero_bound']=F(24,5)**2<F(35)
checks['pi_upper_from_Machin']=16*F(1,5)-4*(F(1,239)-F(1,239)**3/3)<F(16,5)
# Polynomial coefficients in b, for the cleared endpoint of da/du.
def add(*terms):
    n=max(map(len,terms));return [sum(t[j] if j<len(t) else F(0) for t in terms) for j in range(n)]
def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
# (1+b)^2-2(1+b)+3b(1-b)=(1-b)(2b-1).
left=add(mul([F(1),F(1)],[F(1),F(1)]),[F(-2),F(-2)],mul([F(0),F(3)],[F(1),F(-1)]))
right=mul([F(1),F(-1)],[F(-1),F(2)])
checks['angular_path_endpoint_identity']=left==right
checks['angular_derivative_monotonic_bound']=-2+6*F(1,4)*F(2,3)==-1
def matzero():return [[F(0) for j in range(3)] for i in range(3)]
def L(H):
    tr=sum(H[i][i] for i in range(3))
    return [[-F(2,5)*(2*H[i][j]+(tr if i==j else 0)) for j in range(3)] for i in range(3)]
def Li(Y):
    tr=sum(Y[i][i] for i in range(3))
    return [[-F(5,4)*Y[i][j]+(tr/F(4) if i==j else 0) for j in range(3)] for i in range(3)]
def delta(i,j):return int(i==j)
def moment(i,j,k,l):return F(delta(i,j)*delta(k,l)+delta(i,k)*delta(j,l)+delta(i,l)*delta(j,k),15)
basis=[]
for i in range(3):
    for j in range(i,3):
        H=matzero();H[i][j]=H[j][i]=F(1);basis.append(H)
checks['six_control_inverse_all_basis']=all(Li(L(H))==H for H in basis)
checks['fourth_moment_all_basis']=all([[sum(moment(i,j,k,l)*H[k][l] for k in range(3) for l in range(3)) for j in range(3)] for i in range(3)]==[[F(2*H[i][j]+(sum(H[k][k] for k in range(3)) if i==j else 0),15) for j in range(3)] for i in range(3)] for H in basis)
# Q+iP is the exact inverse applied to a e1+i c e2, coefficients of a,c separately.
H=[[0,0,1],[0,0,0],[1,0,0]]
def mv(H,v):return [sum(F(H[i][j])*v[j] for j in range(3)) for i in range(3)]
def solvecheck(real,imag,expected_real,expected_imag):
    # (H-iI)(real+i imag)=(H real+imag)+i(H imag-real)
    return [x+y for x,y in zip(mv(H,real),imag)]==expected_real and [x-y for x,y in zip(mv(H,imag),real)]==expected_imag
checks['phase_map_a']=solvecheck([F(0),F(0),F(1,2)],[F(1,2),F(0),F(0)],[F(1),F(0),F(0)],[F(0)]*3)
checks['phase_map_c']=solvecheck([F(0),F(-1),F(0)],[F(0)]*3,[F(0)]*3,[F(0),F(1),F(0)])
checks['H_eigenvectors']=mv(H,[F(1),F(0),F(1)])==[F(1),F(0),F(1)] and mv(H,[F(1),F(0),F(-1)])==[F(-1),F(0),F(1)] and mv(H,[F(0),F(1),F(0)])==[F(0)]*3
out={'arithmetic':'exact fractions; finite algebra only, no PDE claim by computation','checks':checks,'all_pass':all(checks.values())}
(p/'cert.json').write_bytes(json.dumps(out,indent=2).encode())
print(json.dumps(out,indent=2))
assert out['all_pass']

```

# Actual arithmetic output

```json
{
  "arithmetic": "exact fractions; finite algebra only, no PDE claim by computation",
  "checks": {
    "full_high_degree_cutoff": true,
    "j4_nonzero_bound": true,
    "pi_upper_from_Machin": true,
    "angular_path_endpoint_identity": true,
    "angular_derivative_monotonic_bound": true,
    "six_control_inverse_all_basis": true,
    "fourth_moment_all_basis": true,
    "phase_map_a": true,
    "phase_map_c": true,
    "H_eigenvectors": true
  },
  "all_pass": true
}
```


# E. Full affine repair test, including retained target multiplicity

## Exact statement

There exists delta>0 depending on k and R=x_1/k such that for EVERY real symmetric B with ||B||<delta and EVERY bounded smooth original-admissible obstacle D with closure(D) disjoint from closure(K_B), K_B=(I+B)B_R, the actual coefficient-one total field for the fixed p_d cannot vanish on the WHOLE boundary of K_B. Here the exterior of D is connected, and no symmetry, size, topology or spectral condition on D is imposed. The conclusion concerns a fluid target ellipsoid near this particular ball, not all target geometries or the full original obstacle class. In particular EVERY positive-epsilon affine target correction in the construction (A)-(C), not only the distinct-eigenvalue choice in(B), fails the exact target-wall test. Where D union K_B is also original-admissible, the two complete far fields are unequal.

## Full proof and actual physical use

Use the complete spectral, variational and outgoing proof A/F already supplied. This proof adds the retained-multiplicity cases rather than reusing the simplicity argument outside its hypotheses. Diagonalize I+B by an orthogonal rotation, writing its positive axis factors a=(a_1,a_2,a_3) near(1,1,1). The transformed incident direction is arbitrary; the argument covers every direction, so this change of coordinates does not replace the fixed-plane problem. All operators in the following spectral calculation are the closed Dirichlet operators of the actual ellipsoid.

On H0^1(B_R) the exact pulled-back forms are
 c_a(u,v)=det(a) integral sum_i a_i^-2 partial_i u partial_i v,
 m_a(u,v)=det(a) integral uv.
They commute with all three coordinate reflections. At a=1 the isolated triple eigenvalue k^2 has the three one-dimensional parity sectors generated by phi_i, odd in coordinate i and even in the other two. Every other eigenvalue is separated from k^2 by the full gap in A section2. The min-max continuity argument of A section9 ensures that for all a in one neighborhood there are exactly three eigenvalues counting multiplicity in one fixed interval I about k^2, with no others that could equal k^2.

Each of those three sectors has precisely one simple branch lambda_i(a) in I. Here are details so no differentiable labeling of a sorted multiple spectrum is assumed. Fix the parity subspace, remove its phi_i direction by the reference L2 moment, and solve the full closed complement equation at real lambda near k^2. The restricted inverse is uniformly bounded by the base spectral gap and the Neumann perturbation, as in A section9. Its lift psi_i(a,lambda) has phi_i moment1 and depends C^2 (indeed analytically) on a,lambda, by differentiating the fixed-space inverse. Its scalar Schur value q_i(a,lambda) is real and satisfies
 partial_lambda q_i=-m_a(psi_i,psi_i)<-c<0
on a small common neighborhood. At the two ends of I it has opposite signs by its value at a=1 and continuity. It therefore has one unique root lambda_i(a). Differentiating the scalar equation with its nonzero lambda derivative gives continuous first and second derivatives; the difference quotient proof follows by the mean-value theorem followed by the continuous derivatives of q_i. The kernel in that sector is exactly one-dimensional since its complement has been inverted. These three branches already account for the full count3; no other parity sector or high mode is omitted.

Permuting coordinates permutes the functions lambda_i, by the exact coefficient formulas and uniqueness of the sector root. If a_i=a_j, coordinate exchange makes lambda_i=lambda_j. Write a_i=m+h/2, a_j=m-h/2 while keeping the third axis fixed. The function f(h)=lambda_i(a)-lambda_j(a) has f(0)=0, so f(h)=h integral_0^1 f'(th)dt. Thus
 lambda_i(a)-lambda_j(a)=(a_i-a_j)c_ij(a),
with continuous c_ij. From the complete derivative in A section5, the first variation of lambda_i at a=1 in a diagonal direction H is L(H)_ii; the mass derivative is already included in c_a-k^2m_a. Therefore
 c_ij(1,1,1)=-4k^2/5.
Shrink the neighborhood so none of these three c_ij vanishes. It follows that lambda_i=lambda_j if and only if a_i=a_j. This proves the exact local multiplicity classification, not a generic statement or finite precision equality test.

Suppose the actual U vanished on the whole target. It is a smooth Helmholtz field throughout K_B, since the solid D is disjoint, and its restriction is in H0^1(K_B). It is nonzero there by connected-exterior unique continuation and the nonzero incident plane. Thus k^2 is an eigenvalue in I. If that eigenvalue is simple, the real-generator/constant-phase contradiction in A section9 applies verbatim. In particular distinct axes cannot work. An absent eigenvalue also cannot work.

It remains to test true multiple eigenvalues. Suppose exactly two axes agree and k^2 is their double branch, the only remaining non-simple case. Relabel them1,2; the unequal axis is n=e_3. The ellipsoid and the reference forms are invariant under every rotation about n. The complete double eigenspace E_a transforms as the standard two-dimensional real rotation representation. This last assertion can be verified directly, without importing representation classification. Every eigenvector in this cluster decomposes into its phi moments and the unique solved complement, and the moment map is injective. At this double eigenvalue the third parity branch is different, so the third moment vanishes and the first two moments give an isomorphism E_a->C^2. Rotations commute with the full equations and preserve the complement; the moment map intertwines them with the ordinary rotations of (phi_1,phi_2). The physical map diag(a) commutes with rotations about n as well, so the same intertwining holds on the actual ellipsoid. Differentiating twice in the rotation angle yields
 (L_n^2+1)u=0 in K_B for every u in E_a,
where L_n=(n cross x) dot grad. All eigenfunctions are smooth, so this differentiation is legitimate. This includes their full meridional/radial functions and not just their leading spherical terms.

L_n commutes with the Euclidean Laplacian: either differentiate invariance under rigid rotations or expand its skew-symmetric linear coefficients. Accordingly (L_n^2+1)U solves Helmholtz on the SAME connected physical exterior of D, and is zero on its open target interior. Unique continuation F makes it zero throughout that exterior. This is a local differential operation at fluid points; it does not require D to be rotation-invariant or the rotation orbit to stay in the fluid. For the outgoing part s, L_n differentiates only angular variables about the target center, so the full outgoing far-field expansion with angular derivatives in F gives (L_n^2+1)s=O(1/r). For the plane, exact differentiation gives
 (L_n^2+1)p_d=[1+ik(n cross(n cross x)) dot d-k^2((n cross x) dot d)^2]p_d.
If d is parallel to n the bracket is1; if not, choose a unit v with (n cross v) dot d nonzero and put x=t v. Its nonzero quadratic coefficient makes the bracket incompatible with O(1/t). Both cases contradict (L_n^2+1)U=0. No boundary condition on derivatives of U at D was needed and no common source was dropped.

Finally suppose all axes agree. The target is a ball with a radius sufficiently close to R that the only possible k^2 eigenspace is the degree1 triple identified in A. If it occurs, its eigenvectors are linear combinations of j_1(kr)omega_j on that ball (a nearby radius can support k^2 only when its corresponding j_1 zero is met). Each such expression is a smooth entire Helmholtz solution: its power series at0 is a coordinate times an entire series in r^2. It is O(1/r) at real infinity by the exact sine/cosine formula for j_1. Let V be the combination agreeing with U in K_B. The difference U-V solves Helmholtz in the connected actual exterior, is zero on its open target, and is zero throughout by unique continuation. But U=p_d+O(1/r), whereas V=O(1/r), impossible since |p_d|=1. This finite-field inference follows from the EXACT full eigenspace of this target, not from a cutoff or an approximation of the outgoing field.

All possible eigenvalue multiplicities in the fixed neighborhood have now been covered. There is no whole target trace zero. If the union obstacle is admissible and has the same complete far field, Rellich equality in its connected exterior and regularity through the target force that forbidden trace. This proves(E).

The bearing on the original research is concrete: the proposed six REAL affine controls now generate an actual complex three-mode plane response, but none can repair its target into a whole zero ellipsoid in this neighborhood, even by preserving exact target multiplicity. This does not make a nonconstant-phase cavity response impossible and does not address nonaffine targets. An arbitrary nonround domain need not have these parity sectors, the factorization c_ij, or this commuting rotation identity. No extension to all original physical pairs is claimed.


Use AGENTS.md to verify the above proof for the statement.