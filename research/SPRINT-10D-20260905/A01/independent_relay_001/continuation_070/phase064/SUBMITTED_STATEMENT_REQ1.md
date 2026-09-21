# Exact symmetry breaking and physical correction costs in two shell mechanisms

Fix the ORIGINAL k>0,d in S2 and p(x)=exp(ik x dot d), coefficient one. All physical obstacles below are bounded open one-sided C-infinity sets with connected exteriors, and all stated unions must also have connected exteriors. Only scattered parts are outgoing. For each actual nested A,B with closure(A) compactly inside B and connected shell Omega, and every permitted common C with closure(C) disjoint closure(B), use the SAME actual fields u=U_(A union C), U_B=U_(B union C), and define

 T=u|boundary B, F=||T||²/2, M=integral_Omega|u|²,
 E=ker_D(-Delta-k²;Omega), N(E)={partial_nuB e:e in E},
 Q=P_(N(E)perp), J=||Q partial_nuB U_B||²/2.

E is always the COMPLETE eigenspace of that geometry. The exact old T=0 iff J=0 iff complete far-field equality interface is supplied, including all common-wall sources. No assertion about small J replacing small T is made. A rotation of coordinates puts d=e3; the physical scaling specified in each part preserves the original k,d, incoming coefficient, radiation and complete data.

## A. An actual doublet-preserving branch which loses horizontal evenness

On the dimensionless annulus1<r<2 let lambda_* be its first radial l=1 eigenvalue, a(r)n_i an orthonormal real basis. Write

 P2=(3n3²-1)/2, H4=n1^4-6n1²n2²+n2^4,
 q0=1, q1=n1²-n2², q2=2n1n2,
 H=n3(n1²-n2²)+n3 n1(n1²-3n2²).

Let lambda_ref(epsilon) be the exact complete xy double eigenvalue of the OLD graph r=2+epsilon P2+epsilon²H4. There are real-analytic correcting coefficients a_j(epsilon,t), jointly holomorphic in a fixed complex polydisk, such that the NEW graph

 b_(epsilon,t)(n)=2+epsilon P2+epsilon²(H4+t H)
                         +epsilon sum_(j=0..2) a_j(epsilon,t) q_j

has COMPLETE isolated double eigenvalue exactly lambda_ref(epsilon) for sufficiently small positive epsilon and |t|<t0. The coefficients satisfy a_j(epsilon,0)=a_j(0,t)=0 and a_j(epsilon,-t)=a_j(epsilon,t). The rest of the old triplet is separated by at least c epsilon, and all other spectrum by a fixed positive gap. The full frame and mass normalization, not just eigenvalue jets, are constructed.

The three REAL even correcting directions have full Sym2 Hadamard rank. For every fixed sufficiently small epsilon>0 and every sufficiently small nonzero t (the latter bound may depend on epsilon), the new COMPLETE double eigenspace contains NO nonzero horizontally even eigenfield on the common inner spherical collar. Thus the old planar derivative-zero inference is actually lost. No claim of a trivial full symmetry group is needed.

Set L_epsilon=sqrt(lambda_ref(epsilon))/k, A=L_epsilon B1, B=L_epsilon{r<b_(epsilon,t)}. The physical eigenvalue is exactly the originally fixed k², with complete multiplicity2 and the stated positive gaps after scaling. Any hypothetical matching field has linearly independent real and imaginary parts on Omega, since an actual unit-plane field cannot have constant complex phase on an open fluid set.

## B. Symmetry breaking nevertheless retains an actual whole-support obstruction

Uniformly for real |t|<=t1<t0 there exist rho>0, epsilon0>0 and a real-for-real-parameters holomorphic complete eigenframe whose inner radial Cauchy coefficients have

 g_i(epsilon,t)=sum_(n>=0) epsilon^n g_(i,n)(t),
 ||g_(i,n)(t)||_L2(S2)<=C rho^(-n), degree g_(i,n)(t)<=2n+1.

The FULL radial IVP series converges with every fixed derivative for epsilon R²<rho. It genuinely continues every eigenfield to1<r<R_epsilon, R_epsilon=sqrt(rho/(2epsilon)). If the entire common support lies strictly inside |x|<L_epsilon R_epsilon, then the actual complete T is nonzero and J>0, for EVERY permitted common shape and components, with no reflection or small-interaction hypothesis. This conclusion does not use a remaining eigenfield symmetry: after legitimate filling and outgoing gluing, the ACTUAL A-only trace on the nearby B has a uniform positive lower bound.

The existing full two-background remote estimate then also gives: for each fixed smooth common template C_*, all rigid placements are excluded for sufficiently small epsilon uniformly in |t|<=t1, with the threshold depending on C_*,k. This is a cross-design obstruction on an exactly symmetry-broken doublet branch, not a claim that nonperturbative geometry is necessary or that arbitrary infinite-angular smooth deformations satisfy the grading. A fixed-pole countertest to bare parameter analyticity is supplied in the dependency.

## C. A distinct nonperturbative shell with a complete double eigenvalue

Let A0=B1. Let R be rotation by2pi/3 about e3 and let K0 be the open ellipsoid centered at q0=(6,0,4), with semiaxes1,3/4,1/2, first principal axis along q0/|q0|; fix any orthonormal completion of its axes. Put K_j=R^j K0 for j=0,1,2, and let lambda0 be their common simple Dirichlet ground eigenvalue. Join A0 to each K_j along the radial segment to its near pole. There exists a C3-rotation-invariant smooth family B_delta of regular neighborhoods of this finite tree of solids, with the following exact properties for every small delta>0:

 closure(A0) compactly inside B_delta; Omega_delta=B_delta minus closure(A0) is connected; B_delta and its exterior are connected; K_j subset Omega_delta; all added collar/tube volume outside the rooms tends to zero; boundary B_delta agrees with each boundary K_j except an attachment patch of area v_delta->0. All domains stay inside one fixed ball. The geometry has no horizontal reflection symmetry.

Its complete spectrum satisfies lambda1(delta)<lambda2(delta)=lambda3(delta), lambda_j(delta)->lambda0 for j=1,2,3, and liminf lambda4(delta)>lambda0. Thus lambda2(delta) is an ACTUAL isolated double eigenvalue for every positive small delta. Its real space is the nontrivial two-dimensional representation of the cyclic rotation; the first eigenfunction is the invariant positive one. The doublet/singlet gap is positive for each delta, but is NOT claimed uniform as delta tends0. With L_delta=sqrt(lambda2(delta))/k, use A=L_delta A0 and B=L_delta B_delta and recompute the COMPLETE E,N(E),Q. This is a valid nonsimple shell, not a physical matched pair.

## D. Actual full-trace phase margin and a cumulative physical-control obstruction

For a complex function f on a fixed room K define

 sigma_K(f)=min_theta ||Im(exp(-i theta)f)||_L2(K).

For every actual unit-plane field on a neighborhood of the closed room in its connected true exterior, sigma_K(f)>0. This is the smaller real Gram eigenvalue's square root, not the shell mass. Let phi be the normalized real ground eigenfunction of K at lambda0. There is a fixed room constant C_K such that every smooth solution (-Delta-lambda)f=0 near closure K, with lambda near lambda0, obeys

 sigma_K(f) <= dist_L2(K)(f,C phi)
 <= C_K[||f||_L2(boundary K)+|lambda-lambda0| ||f||_L2(K)].       (1)

For the ACTUAL dimensionless field f_delta(y)=U_(L_delta(A0 union Ctilde))(L_delta y) in C's room construction, let H_delta bound both ||f_delta||_L2(K0) and sup_boundaryK0|f_delta|. Then

 L_delta^(-1)||T_delta||_L2(boundary physical B)
 >= sigma_K0(f_delta)/C_K
                    - |lambda2(delta)-lambda0| H_delta
                    - sqrt(v_delta) H_delta.                  (2)

All quantities in(2) refer to the ACTUAL original-plane response, not a freely chosen dual, modal field, or arbitrary compatible error.

Here is an explicit geometric budget where the positive margin and response bounds are uniform. Let K be the compact union of closure A0, the three closed rooms and the joining segments. Fix eta>0, a smooth common template C_* disjoint from its eta-neighborhood with connected A0/C_* exterior, and fixed R0,H0<infinity. Let Ctilde=Psi(C_*), where Psi is a smooth global ambient diffeomorphism, identity on that eta-neighborhood and outside B_R0, with ||Psi-id||_C3<=H0 and global inverse Lipschitz constant<=H0. Retain only permitted configurations; for small delta the map fixes B_delta. There are delta_*>0, c_*>0, m_*>0, M_*<infinity depending on these FIXED budgets such that for every0<delta<delta_* and every such Psi,

        ||T_delta||>=c_*,  m_*<=M_delta<=M_* .                 (3)

The physical common obstacle is L_delta Psi(C_*); the scaling is included in compactness. No uniform conclusion over unbounded budgets is asserted. Empty common obstacle is allowed separately.

Here ||V||_W3,infinity means the sum of the sup norms of V and its first three Frechet derivative tensors, with the Euclidean multilinear operator norm on each tensor. The C3 norm below uses the same sum convention.

In particular, suppose Psi is generated by any actual smooth real velocity V_s supported in B_R0 minus that eta-neighborhood. If S=int ||V_s||_W3,infinity ds is bounded, its C3 and inverse-Lipschitz budgets are bounded by exp(10(S+1)). Thus a sequence delta_n->0 of such ACTUAL controlled configurations with ||T_delta_n||->0 must have unbounded accumulated S, or leave the fixed support/separation/template assumptions. This is a necessary cost for the actual required trace, with no Lipschitz-inverse, feedback law or arbitrary-residual quantifier. It is not a statement about topology-changing insertions or every fixed-neck geometry.

## Exact scope and first remaining physical arrow

A-B show that maintaining exact multiplicity while removing the old parity is feasible, but does not itself evade full physical continuation. C-D test a genuinely different room-localization implementation: its actual complete wall error has the quantitative bound(2), and uniformly controlled real geometry cannot eliminate it in the pinching limit even though shell mass stays positive. The old full-F exact-M local descent remains local and supplies no contradiction to either result.

No general original-pair reduction, controlled attainable zero, actual near-root, uniform small-J implication, or exclusion of all common shapes at fixed delta is proved. A larger/nonpolynomial local branch, or a finite nonperturbative design with suitably changing response beyond these budgets, is not classified. The first open arrow is complete actual Cauchy matching with enough integrated admissible control outside the specified exclusions. Original full alternative UNRESOLVED; formalization NOT_RUN.
