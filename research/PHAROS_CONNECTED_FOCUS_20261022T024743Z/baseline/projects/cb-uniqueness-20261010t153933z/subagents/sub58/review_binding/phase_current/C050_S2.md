# Actual three-mode geometric control and its whole-target test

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
