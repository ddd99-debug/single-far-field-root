# Complete proof of I-III, with a conditional original-plane interpretation

## 0. Dependencies and conventions

The appended EXACT complete request1 statement/proof contains the old annular spectral proof, full shape-form/Riesz construction and real Hadamard formula, actual scattering and Green foundations, and matching/constant-phase arguments. No accepted verdict is a premise. Only those carrying statements are used here; the three-room design and its control-cost conclusion are not reused. The following supplies every NEW argument, including the spectral correction and source singularity explicitly.

Normals on B point out of its solid. Eigenfunctions in E are normalized in the physical shell L2 space and real. The exact small-epsilon base has complete dimension2 and positive spectral separation for each fixed epsilon. Smooth pullbacks of its e_x,e_y, and of their outer normal derivatives with every fixed finite derivative, converge after scaling to the radial l=1 x,y basis on the round annulus. Both eigenfunctions and normal derivatives are horizontally even. Their x parities are e_x,g_x odd and e_y,g_y even. These follow from the exact D4 and horizontal symmetries and the real vector representation, not merely first eigenvalue jets. The small-epsilon convergence is established by the full Riesz frame, not an approximate mode.

Coordinates align d with e3 by a real rotation. L=sqrt(lambda_ref)/k fixes the actual original eigenvalue k^2. The physical incident p remains coefficient one; an auxiliary Green function does not replace p. Dirichlet kernels use (Delta+k^2)G=-delta and free singularity exp(ik|x-y|)/(4pi|x-y|).

## 1. Full smooth divisibility and the auxiliary fields

Parametrize the analytic outer radial surface by n in S2. The pullback of g_x is odd under n1 to -n1. On a coordinate chart intersecting n1=0 use coordinates (u,sigma) with u=n1. Then

             g_x(u,sigma)/u = integral_0^1 partial_u g_x(tu,sigma) dt.

This gives a smooth quotient including u=0. Full C1 convergence to b n1, with nonzero real b equal to the physical radial endpoint derivative, shows that this quotient is uniformly close to b. Away from n1=0 ordinary division and a finite chart cover apply. Thus g_x=n1 b_epsilon with b_epsilon smooth nowhere zero. At the limiting radial Dirichlet root b is nonzero by the radial ODE uniqueness. The physical scaling has finite positive limit and does not change nonvanishing. The same conclusion is valid for the real analytic trace; no division by arbitrary critical zeros is attempted.

For y outside A, construct G_A as the free outgoing fundamental solution plus the unique outgoing homogeneous field whose whole A trace is its negative. In a neighborhood of y the second term is analytic. For each orthogonal reflection R preserving the ball, uniqueness of this exterior problem gives G_A(Rx,Ry)=G_A(x,y). Consequently W is odd under both R_x and R_z, zero on all of boundary A, homogeneous on a neighborhood of the closed shell and outgoing at infinity away from its four distinct poles. Its leading singularity at p_j has the stated nonzero real coefficient +/-1/(4pi|x-p_j|); all other pole terms and the A-response are smooth there. The imaginary fundamental part sin(kr)/(4pi r) is analytic at r=0, so h_I has no pole delta. The real part h_R retains a genuine singularity; neither is silently discarded.

h_R restricted to the outer surface is x-odd, hence is n1 times a smooth real function by the same division formula. Therefore rho=-h_R/g_x is globally smooth, x-even, and z-odd. It is not identically zero: if h_R vanished on B, then h_R|Omega would belong to E. That space is z-even, whereas h_R is z-odd, so it would vanish on Omega. Unique continuation in R3 minus (closure A and the finite pole set), which is connected, would give zero near a pole, a contradiction. The same observation will also apply to W. No pole lies on an old wall.

## 2. Full exact spectral correction at fixed positive epsilon

Use smooth normal graphs over boundary B, fixing A, with graph height

        s rho + alpha_0 q_0 + alpha_1 q_1 + alpha_2 q_2,
        q_0=1, q_1=n1^2-n2^2, q_2=2n1 n2,

where q_j are pulled back to the old radial surface and are all z-even. This is a genuine finite-parameter analytic deformation; for small parameters its compact wall remains embedded and separated from A. Ambient collar diffeomorphisms, identity near A and outside a fixed compact set, preserve connected shell/exterior topology and all admissibility.

Pull back the actual Dirichlet quadratic forms and mass forms to the fixed shell. The mass square-root conjugation gives an analytic operator family with fixed form domain. Fix a spectral circle containing exactly the old double eigenvalue and no other spectrum; it is possible at this fixed positive epsilon. The resolvent construction and its analytic perturbation on that circle give a rank2 Riesz projection. Apply it to the old real basis and normalize by the analytic inverse square-root of its bilinear Gram matrix, using transpose rather than complex conjugation in the holomorphic extension. For real parameters this is an orthonormal real frame. Compressing the actual operator gives a symmetric2x2 matrix H(s,alpha), with H(0,0)=k^2 I. All quantities use the complete spectral subspace; no discarded mode can create a hidden eigenvalue at k^2 because the original circle has rank2 and remains so.

At the multiple eigenvalue the derivative in a normal velocity f is the full Hadamard matrix

                    (D_f H)_ij = - integral_boundaryB f g_i g_j dS.

The derivation, including mass transport, is in the complete appended proof. At the spherical limit the three q_j matrices, up to the same nonzero factor, are

 (4pi/3) I,
 (8pi/15) diag(1,-1),
 (8pi/15) [[0,1],[1,0]].

Indeed integral n1^2=4pi/3, integral n1^4=4pi/5 and integral n1^2 n2^2=4pi/15. The endpoint derivative and radius-area factors are nonzero. Full convergence of g_i, area and the transported q_j shows that their matrices remain a real basis of Sym2 for sufficiently small fixed epsilon. Thus the real Jacobian of the three entries of H-k^2 I with respect to alpha is invertible. The real analytic implicit function theorem gives unique alpha(s) with H(s,alpha(s))=k^2 I. This is exact multiplicity and fixed value, not a parameter count.

Each g_i g_j is z-even and rho is z-odd, and the surface measure is invariant. Therefore D_rho H=0 and alpha'(0)=0. Choose the collar pullback equivariantly under R_z: the geometry at (-s,alpha) is the reflection of that at(s,alpha). Projection from the original z-even basis and bilinear Gram normalization give H(-s,alpha)=H(s,alpha). Uniqueness in the IFT implies alpha(-s)=alpha(s). The same construction of the frame yields, in physical coordinates on common subdomains,

                    e_x(-s,R_z x)=e_x(s,x).

The Eulerian derivative h=partial_s e_x(s)|_0 exists smoothly on the shell and up to its fixed walls. It is z-odd, satisfies (Delta+k^2)h=0 since the eigenvalue is EXACTLY fixed, has zero trace on A, and has trace -rho g_x=h_R on B. The difference h-h_R is in the COMPLETE E. It is z-odd whereas E is z-even, hence zero. This proves the exact first derivative assertion on the full shell. It also removes any unnoticed multiple-eigenvalue gauge term.

## 3. The precise pole-continuation obstruction

Suppose V as in II existed, with a holomorphic H^2_loc(V)-valued family f_s satisfying (Delta+k^2)f_s=0 there, agreeing with e_x(s) on a fixed inner collar. Its derivative f'_0 is an H^2_loc homogeneous solution on V and agrees with h_R on that collar by section2. Remove the finite pole set from V. A connected open subset of R3 remains path connected after deleting finitely many points: a compact polygonal path can be perturbed in small balls around those points. Unique continuation therefore implies f'_0=h_R throughout V minus its contained poles. At a contained pole h_R has a nonzero1/r singularity, while elliptic regularity makes f'_0 smooth across it. Contradiction. This argument concerns differentiation of a genuinely holomorphic full extension. It does not infer any pole of f_s at positive s from its derivative, and does not infer a uniform continuation domain from real-parameter analyticity alone.

## 4. Whole real-wall obstruction for the outgoing quadrature

Let c_x,c_y be real-linearly independent complex numbers, equivalently Im(conj(c_x)c_y) is nonzero. Suppose (1) held for a real smooth r. Write r_ref(x)=r(R_x x). Evaluating(1) at R_x x, and using the exact parities W_ref=-W, g_x,ref=-g_x, g_y,ref=g_y, gives

          c_x g_x(r-r_ref)+c_y g_y(r+r_ref)=0

on the whole B boundary. Both real factors multiplying c_x,c_y must vanish. The sets g_x!=0 and g_y!=0 are open and dense. To justify density, if one normal trace vanished on an open boundary patch, that eigenfunction has both zero Dirichlet and normal Cauchy data there. Extend it by zero across a small patch; the two zero traces make the distributional Helmholtz equation homogeneous, without a single or double layer. Interior regularity and unique continuation force it to vanish in the connected shell, contradiction. Thus neither zero set has interior, and the intersection of the two open dense nonzero sets is dense. On it r-r_ref=r+r_ref=0, so r=0; continuity gives r=0 on all of B. Then W has zero B trace. It already has zero A trace, so its shell restriction belongs to the complexification of E and is z-even. It is z-odd, hence zero there, contradicting its poles by unique continuation. This proves(1) impossible. A nonzero complex scalar multiple of W retains the same parities and nonzero pole, so the same proof applies.

Nothing here prescribes a normal velocity separately at different phases or cancels only a projection. The obstruction is precisely at the complete complex Dirichlet trace. Adding another outgoing field may change its parity or trace and is not covered by this test.

## 5. Conditional actual-unit-plane interpretation and all sources

For any original sound-soft obstacle D with connected exterior, U_D=p+u_D^s with u_D^s outgoing cannot have constant complex phase on an open fluid subset. If exp(-i theta)U_D were real there, its imaginary part is a real Helmholtz solution; unique continuation in the ACTUAL connected exterior would make it zero everywhere. But at infinity U_D=exp(ik x3)+O(1/|x|), so at sequences tending to infinity with kx3-theta congruent to pi/2 it has imaginary part tending1. This is a contradiction. Hence at any hypothetical match in this two-dimensional real E, c_x,c_y must be real-linearly independent; neither an auxiliary incident wave nor a changed plane coefficient is allowed.

For an actual smooth fixed-plane shape family of B union C, differentiating U_s(x+s r nu_B+o(s))=0 on the moving B wall yields w=-r partial_nuB U on ALL of B. The derivative of the fixed incident wave as a function on fixed fluid coordinates is zero, so w is an outgoing homogeneous shape correction there. Each C wall has its own separately forced trace -r_C partial_nuC U. These walls and responses are retained. At an exact match, the smooth gluing of the shell eigenfield to U_(B union C) includes both Cauchy traces, giving partial_nuB U=c_x g_x+c_y g_y. Thus W, if all its poles are inside C, would have to satisfy(1) to be that shape derivative. Section4 excludes it before any claim about solvability of the additional C conditions. No field in inaccessible C is identified with a physical field, and no source is erased by a moment. At positive spectral s a physical counterpart has not been constructed.

Finally, a real homogeneous h_R on a connected actual exterior cannot equal a nonzero outgoing correction on an open subset and hence everywhere. A real outgoing solution is zero: its flux Im integral over a large sphere of conjugate(h_R) partial_r h_R is exactly zero, whereas the outgoing far expansion gives k||h_R^infinity||^2; Rellich then gives zero. A nonzero constant complex multiple is handled by dividing the outgoing correction by that constant. If the domain contains the shell and the poles lie in solids, h_R is nonzero on the shell as proved above. This rules out that simpler repair, not arbitrary phase-independent physical fields.

## 6. Downstream scope and literature

The construction establishes that the particular all-order angular grading in A-B cannot simply be assumed for every real local exact-doublet branch: one real spectral tangent already has the stated singular-continuation obstruction. It does not prove that all corrected positive-parameter fields fail continuation, or that they realize a match. The direct attempt to supply its outgoing quadrature fails under any real target-wall velocity for independent physical phases. The remaining arrow is a different complete pair of shell derivatives and additional outgoing response obeying the same real wall velocity plus every common-wall trace. No bounded inverse, nonlinear exactification or physical base point is supplied.

The targeted native search returned four off-topic thermoelastic/Cauchy-regularization/graph/Maxwell records; none is a dependency. The primary spectral reference already fully read in this stage, Haddad--Montenegro arXiv1505.02453v1, treats a simple first-variation root and is contextual only; it does not replace the exact rank2 correction just supplied. All carrying annular, outgoing, matching and spectral-form proofs are appended in full. Classical unique continuation, elliptic regularity and the outgoing uniqueness arguments are used at the same exact physical scope and supplemented above where a pole, boundary extension or real phase could otherwise introduce a gap. No global originality claim is made.


# Exact complete carrying statement from request1 (dependency, not new claim)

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


# Exact complete carrying proof from request1, including its complete old dependencies

# Complete new proof: spectral freedom versus actual full-wall cost

The preceding exact phase063/continuation003 statement and COMPLETE proof are appended verbatim as dependency text. In particular they supply the complete annular spectrum, full outgoing Dirichlet inverse and trace regularity, the source-correct T/J/data matching interface, the radial IVP majorant and the full two-background interaction identity. Their old D4 conclusions are not assumed for the new geometry. The present proof establishes every new extension. No independent verdict is a mathematical premise.

## 1. The exact spectral rank, not parameter counting

First a useful general observation explains the three controls. If e1,e2 are independent real Dirichlet eigenfunctions at the same eigenvalue on a connected smooth shell, their normal traces g1,g2 have linearly independent products g1²,g1g2,g2² on every nonempty open outer patch. Neither gi can vanish identically on a patch: its value and normal trace would both be zero, so extension by zero across that patch is a weak homogeneous constant-coefficient solution, with no value/normal jump; interior unique continuation would force the eigenfunction zero. If A g1²+B g1g2+C g2²=0, choose a small connected patch where g1!=0. Unless A=B=C=0, the continuous ratio g2/g1 takes values in the finite real roots of A+Bv+Cv², hence is constant. The same Cauchy uniqueness applied to e2-v e1 contradicts independence. The cases of a nonzero constant polynomial or linear polynomial give the same conclusion immediately. By testing against compactly supported smooth real functions, linear independence says the real Hadamard map into Sym2 is onto. Otherwise a nonzero linear functional on Sym2 would give just such a vanishing quadratic combination. Three test functions can consequently be chosen whose matrix images form a basis. If the original shell and eigenfields are horizontally even, symmetrizing these velocities preserves the integrals, whereas an odd velocity gives zero matrix. This elementary rank observation and spectral IFT are antecedent tools, not the physical advance.

For the branch in S we need more: explicit finite-angular controls and a projection uniform through epsilon=0. The exact old annular proof gives a real normalized triplet phi_i=a(r)n_i at lambda_*, with a'(2)!=0, and a fixed gap to all other eigenvalues. It follows from the full radial min-max bounds

 n²pi²+l(l+1)/4 < lambda_(l,n) < n²pi²+l(l+1) (l>0),
 lambda_(l,1)>=lambda_*+[l(l+1)-2]/4 (l>=2).

The only resonance at lambda_* is l=1. In particular pi<sqrt(lambda_*)<sqrt(pi²+2)<2pi. This is an all-mode assertion, not a truncation.

Use the radial identification Psi(r,n)=(r+chi(r)h(n),n), chi zero near1 and one near2, where

 h=epsilon P2+epsilon²(H4+tH)+epsilon sum_j a_j q_j.

For small complex epsilon,t,a the pulled-back mass and energy forms are holomorphic on fixed H1_0 spaces, and the mass density has a holomorphic square root near1. The fixed-shift form inverse exists by a norm-convergent Neumann series, and its composition with compact L2 embeddings is a holomorphic compact operator. The old spectral contour gives the FULL rank3 projection P. Its rank is3 because its operator norm difference from the base projection is less than1, so the restrictions in both directions are injective. These restrictions are not asserted to be inverses.

Take the images P phi_i and normalize their bilinear Gram matrix by its power-series inverse square root. For real parameters the result is a real orthonormal frame; for complex parameters it is a holomorphic frame using bilinear, not conjugate-holomorphic, normalization. The pulled-back differential operator restricted to it is a symmetric holomorphic3x3 matrix H3. Its eigenvalues are exactly the full triplet. At epsilon=0 H3=lambda_* I for every nearby t,a. Consequently

 D(epsilon,t,a)=(H3-lambda_*I)/epsilon

extends holomorphically through epsilon=0, for example by integrating its epsilon derivative on the segment from0 to epsilon. No inverse small spectral gap is used in this division.

The full Hadamard matrix comes from differentiating the actual zero trace: w=-rho partial_nu phi on the whole moving wall, (-Delta-lambda_*)w=lambda'phi. Green's identity against each phi_i yields -integral rho partial_nu phi_i partial_nu phi_j. At epsilon=0,t=0,a=0 the matrix D equals eta diag(1,1,-2), eta=16pi a'(2)²/15>0. The q_j derivative of its xy subblock is -4a'(2)² times the matrices

 q0: (4pi/3) I2,
 q1: (8pi/15) diag(1,-1),
 q2: (8pi/15) [[0,1],[1,0]].                         (1.1)

Indeed integral n1²=4pi/3, integral n1^4=4pi/5 and integral n1²n2²=4pi/15; all odd moments vanish. These three matrices are a basis of Sym2. Contributions from differentiating a moving orthonormal frame vanish in this compression at the base because the block is scalar; orthonormality differentiates to a skew change of frame, whose commutator with a scalar block is zero.

The eigenvalue eta of D is separated from -2eta by3eta at the base. Its finite-dimensional contour projection therefore has rank2 and is holomorphic for all parameters in a fixed polydisk. Trivialize it by projection of the fixed xy basis and the same Gram normalization. Let H2(epsilon,t,a) be the resulting symmetric2x2 compression. Set

 q(epsilon)=(lambda_ref(epsilon)-lambda_*)/epsilon,

with its holomorphic value eta at0. The exact equations are the THREE real symmetric entries

                   H2(epsilon,t,a)=q(epsilon) I2.          (1.2)

By(1.1), the derivative in the three real a coordinates is invertible. The analytic finite-dimensional implicit function theorem gives a unique small holomorphic solution a(epsilon,t), real at real parameters. This theorem can be obtained here directly by multiplying the residual by the inverse matrix(1.1) and using the contraction mapping on a smaller polydisk; its uniformly convergent analytic iterates give holomorphy. The residual at t=0 has the solution a=0 by the old exact D4 branch, so a(epsilon,0)=0. At epsilon=0 the free term epsilon²tH disappears even from D; a=0 solves(1.2) for every t, so a(0,t)=0.

Horizontal reflection sigma conjugates the actual pulled-back family at t to that at -t, while fixing all q_j and the xy reference frame. The projection, Gram normalization and compressions were chosen functorially from those frames; hence H2(epsilon,-t,a)=H2(epsilon,t,a). Uniqueness gives a(epsilon,-t)=a(epsilon,t). In particular a_t(epsilon,0)=0, and a is divisible by epsilon t² as a convergent power series (no sharper order is needed).

After substitution, the two eigenvalues of H3 are exactly lambda_ref(epsilon), not merely equal to a finite order. The third eigenvalue differs by epsilon times a number near -3eta. Thus its distance is at least c epsilon for real positive epsilon, uniformly |t| small. The rest of the complete spectrum retains the original fixed contour gap by smallness of the forms. Every positive sufficiently small epsilon consequently has exactly the stated full double eigenspace. The analytic frames and boundary elliptic regularity give smooth actual eigenfunctions on both complete walls.

## 2. Test actual loss of the old parity

Fix epsilon>0 small. Let e_i(t) be the complete analytic real frame just constructed. The reflection-compatible trivialization gives e_i(-t)=e_i(t) composed with sigma, on every common inner collar where the radial identification is the identity. Its derivative w_i at0 is therefore odd there. It satisfies the homogeneous equation at lambda_ref, since the eigenvalue is fixed in t. At the old outer graph the Eulerian boundary derivative is

                 w_i=-epsilon² H partial_r e_i(0).         (2.1)

This radial derivative is the correct radial graph transport; equivalently the real normal velocity is epsilon² H(n)(n dot nu). The even correctors have zero t derivative. The entire inner trace of w_i is zero.

For any nonzero real or complex coefficient vector c, the right side of(2.1) for e=sum c_i e_i is not identically zero. H is a nonzero real-analytic spherical polynomial, so it is nonzero on an open patch. If partial_r e vanished on that patch, the actual outer normal trace would vanish there too because the zero Dirichlet trace makes the gradient normal and n dot nu>0. Cauchy uniqueness would give e=0. Thus w_c is not identically zero and cannot vanish on the inner open collar by unique continuation. The linear map c -> w_c on a fixed sigma-invariant inner annulus is injective. Since its domain is two dimensional, its L2 norm has a positive minimum on the unit coefficient sphere.

The odd part of sum c_i e_i(t) on this collar equals t w_c+O(t²)||c|| in L2, uniformly on that sphere for this fixed epsilon. It is therefore nonzero for all nonzero c and small enough nonzero t. This proves the stronger statement that NO vector in the complete new eigenspace is horizontally even there. The t threshold may shrink with epsilon; no uniform bound is silently asserted. The actual graph itself also loses horizontal symmetry because its odd part is exactly epsilon²tH.

An actual unit-plane Helmholtz field on its connected exterior cannot have constant complex phase on any nonempty fluid open set. If it did, one real component after a fixed complex rotation would vanish there, hence everywhere by interior unique continuation. At distant points x_n parallel to d with k x_n dot d minus that phase equal pi/2 modulo2pi, the imaginary part of the unit incoming plane is1, whereas the scattered part is O(1/|x_n|). Contradiction. The case of an identically zero local field is included. Thus at any hypothetical exact match the real and imaginary parts of u on Omega are independent; since E has real dimension2, they span its real eigenspace. None of this supplies the missing actual match or says a general non-even field is impossible.

## 3. Full continuation for the corrected, non-D4 branch

The decisive issue is not its label or broken symmetry. Because a(0,t)=0, the coefficient of epsilon in h is exactly P2. The coefficient at order2 has degree at most4: H4+tH has degree at most4 and all q_j have degree at most2. At every later order only scalar Taylor coefficients multiplying q_j occur, so the order-n shape coefficient has degree at most2n. This bound is uniform in a smaller complex t disk. It is NOT asserted for arbitrary analytic-parameter smooth angular functions.

The constructed full eigenframe is holomorphic in epsilon,t with values in fixed pulled-back H1. On the inner collar the map is exactly the identity. Boundary elliptic estimates for the homogeneous constant-coefficient equation, together with the H1 bound, give a uniform H2 bound and an L2 bound for its inner radial derivative on a smaller common polydisk. At every finite derivative order, the analogous smooth pulled-back estimates give finite smooth material jets on the closed base annulus. A COMMON disk is needed only for the L2 Cauchy bound. Fix rho smaller than this epsilon disk and restrict |t|<=t1. Vector-valued Cauchy integration then gives

             ||g_(i,n)(t)||<=C rho^(-n).                  (3.1)

Define the finite Eulerian coefficient e_n on the closed base annulus by composing finite material jets with the finite jet of the inverse radial map. This does not assume the moving field already extends through its wall. On interior compacts these are actual parameter derivatives, so

 (-Delta-lambda_*) e_n=sum_(j=1..n)lambda_j e_(n-j),
 e_n(1)=0,
 e_n(2)=-[epsilon^n] sum_(j<n)epsilon^j
                  sum_(q>=1)h(epsilon,t,n)^q partial_r^q e_j(2)/q!.  (3.2)

Only finitely many terms enter each coefficient. At order0 the frame lies in the xy subspace of the base l=1 triplet, independently of t. If earlier coefficients have degree at most2j+1, a product of shape terms with total order n-j has degree at most2(n-j); radial differentiation preserves degree. Thus the boundary data in(3.2) have degree at most2n+1 and the volume data at most2n-1. Every higher spherical harmonic coefficient solves the nonresonant base radial homogeneous equation with zero values at1,2, hence is zero. Resonant gauge freedom has only degree1. Induction proves the EXACT all-order degree bound2n+1, including the inner normal data.

For completeness the radial continuation does not use a spectral inverse. The IVP f_l(1)=0,f_l'(1)=1 for

 f_l''+2f_l'/r+[lambda-l(l+1)/r²]f_l=0

has, with s=log r and a=l+1/2, f_l=e^(-s/2)v_l and v_l''-a²v_l+lambda e^(2s)v_l=0. Duhamel and Gronwall give

 |f_l(r)|<=r^l/(2a) exp(|lambda|(R²-1)/(4a)), 1<=r<=R.

Differentiating the ODE yields |partial_r^j f_l|<=C_(R,j)(1+l)^(2j)R^l for each fixed j, uniformly over the compact eigenvalue range. Combining(3.1) with the exact degree bound gives, for every fixed s>=0,

 sum_l(1+l)^s R^l ||g_l(epsilon,t)||
 <= C_s R sum_n(1+n)^(s+1)(epsilon R²/rho)^n.             (3.3)

This controls the FULL radial series and every fixed angular/radial, hence Cartesian, derivative. It converges if epsilon R²<rho. On the inner collar it has exactly the eigenfield's complete Cauchy data; each separated radial coefficient solves the same IVP. It therefore equals the actual eigenfield there, and throughout the connected shell by unique continuation. Set R_epsilon=sqrt(rho/(2epsilon)) and decrease epsilon0 so this exceeds3 and contains every target graph. This proves the asserted genuine continuation uniformly in |t|<=t1, with no inherited parity conclusion.

## 4. Return from continuation to the actual original response

Set L_epsilon=sqrt(lambda_ref)/k and x=L_epsilon y, with axis3 along the originally fixed d. The physical plane becomes exp(i sqrt(lambda_ref)y3) in y coordinates, still coefficient one. A dimensionless outgoing field e^(i sqrt(lambda_ref)|y|)f(yhat)/|y| becomes L_epsilon e^(ik|x|)f(xhat)/|x|. Rotation composes the full far-field argument. Thus exact data equality and all physical conditions are unchanged by this bookkeeping.

Suppose T=0 and ALL common support lies strictly inside L_epsilon R_epsilon. The true shell field is a nonzero member of the complete E, hence has the constructed continuation W throughout the spherical annulus out to that radius. Choose an enclosing sphere outside every A,B,C wall but strictly below that radius. The truncated actual A/C fluid is connected: any point's path to infinity first joins the obstacle-free collar of the enclosing sphere, and the full collar is connected. Both W and actual u solve there and agree on the shell, so unique continuation identifies them on the true fluid and the whole collar. Splice W inside to u outside in their overlap. This is a genuinely homogeneous smooth field on the ENTIRE exterior of A, zero on A, and with the exact original incident plane plus outgoing scattering at infinity.

No layer has been erased. W was constructed before filling C, agrees with the actual fluid-side traces on every C boundary, and has the matching interior traces; both value and normal derivative match on the splice. This is not zero extension of the original field. Exterior uniqueness identifies the result with the ACTUAL A-only response.

Here the old D4 representation contradiction is unavailable and is not used. Instead the actual whole A-only trace on B has a uniformly positive norm for small epsilon, uniformly |t|<=t1. At epsilon=0 the dimensionless sphere radius1 solution has its exact normalized l0 coefficient

 sqrt(4pi)[j0(kappa r)-j0(kappa)h0^(1)(kappa r)/h0^(1)(kappa)]
             =sqrt(4pi)e^(-i kappa) sin(kappa(r-1))/(kappa r),
 kappa=sqrt(lambda_*).

It is nonzero at r=2 since pi<kappa<2pi. This is a coefficient of the full exact response, not a monopole approximation. Uniform smooth target convergence and actual ball-response continuity make the full target norm at least c>0 for all parameters in question. It contradicts the zero trace forced by the hypothetical match. Thus support exclusion is physical and does not require any symmetry of E or C.

For a fixed common template, the complete two-background calculation in the supplied preceding proof applies unchanged to these targets because they remain uniformly in the same collar away from the inner ball. Explicitly, with X=gamma_A E_C and Y=gamma_C E_A, solve f+Xg=-p|A, g+Yf=-p|C. Full Green representation gives ||X||,||Y|| and C-to-target norm O(1/|p_center|), uniformly over rotations and the new parameters. The exact inverse of I-YX for remote copies retains all wall interactions. Consequently the actual target differs from the empty-C trace by at most K_*/|p_center|. Remote copies cannot match. All remaining copies occupy a fixed support and are excluded by the continuation after decreasing epsilon. This reuses that complete proof with its explicitly verified uniform hypotheses; it is not a new free-space approximation or a uniform claim over changing templates.

## 5. Construct and resolve the complete nonperturbative room spectrum

Use the ellipsoids in S. They are disjoint from the closed central unit ball and from one another. The three radial joining segments are disjoint outside that ball. For each delta choose a central ball of radius1+delta, tubes of radius comparable to delta along those segments, and keep all three ellipsoid interiors. Round each attachment outward in a neighborhood shrinking to its attachment point, equivariantly under the cyclic rotation. Here is a direct smooth construction justification: in coordinates (s,r,theta) along each joining axis, each meeting cross-section has a positive smooth radial profile r=R(s,theta) near the junction. For the sphere and round tube it is independent of theta; for the ellipsoid it has the fixed smooth elliptic angular factor. Replace the maximum of the two positive radial profiles by a smooth maximum, equal to each away from a shrinking overlap and lying at most o(delta) above the larger profile. The resulting r=R(s,theta)>0 is a regular smooth surface; it is not claimed that the triaxial ellipsoid is a surface of revolution. The change is localized away from the other attachments; use its rotated copies for the other arms. At the unaffected terminal pole the original smooth ellipsoid is kept. At each junction the positive transverse profile ensures a regular boundary, and the chosen smoothing agrees to all orders with the original pieces off the overlap. Equivalently this is the usual smooth regular neighborhood of a tree of four balls joined by three handles, with the central core thickened by delta.

Each new room is attached by exactly one handle to the existing body. This preserves an outer boundary diffeomorphic to a sphere and creates no enclosed cavity: cutting that handle recovers the two original balls, and attaching it is their boundary connected sum. Induction gives B_delta diffeomorphic to a ball, hence connected exterior. Removing the strictly interior A0 leaves a connected shell. The inner collar connects all arms. All changes off the rooms have vanishing volume, with collar volume O(delta), tube volume O(delta²), and junction volume o(1). The outer boundary agrees exactly with each original room surface except a cap V_(j,delta) whose area tends to0. The construction can be made smooth for each delta, cyclically invariant, contained in a fixed ball and arbitrarily close to the compact tree K. Uniform curvature as delta tends0 is neither needed nor claimed. The upper rooms and absence of corresponding lower rooms make horizontal reflection fail geometrically.

We supply complete spectral convergence rather than assuming a finite Ritz calculation. Extend H1_0(Omega_delta) functions by zero to a fixed surrounding ball. Bounded Dirichlet energy plus L2 norm gives weak H1 and strong L2 subsequential compactness. Outside the union of the three rooms, the allowed support has volume tending0. Strong L2 convergence shows the limit is zero there and inside A0. A global H1 function vanishing outside a finite union of separated smooth rooms restricts to H1_0 on that union: flattening the boundary shows its trace from the inside equals its zero exterior trace, and the standard zero-trace characterization follows by inward cutoff and mollification. Thus every such limit belongs to the disjoint-room Dirichlet form domain.

The min-max upper bound for every fixed eigenvalue index follows by extending the first room eigenfunctions by zero: the rooms are subsets of Omega_delta and their span is an admissible trial space. For a liminf bound, take the first m normalized eigenfunctions along a subsequence where the first m eigenvalues converge (bounded above by that trial bound). Strong L2 limits remain orthonormal in the disjoint rooms; weak lower semicontinuity of the energy, applied to every linear combination, bounds their limiting Rayleigh quotient by the liminf m-th eigenvalue. The disjoint-room min-max principle gives the reverse inequality. Hence the entire spectrum converges at each fixed index to that of three disjoint copies of K0. In particular the first three approach its simple ground lambda0 and the fourth approaches its second eigenvalue, strictly larger than lambda0.

Let V_delta be the FULL rank3 cluster of the first three eigenfunctions. The map

 v -> (integral_K0 v phi0, integral_K1 v phi1, integral_K2 v phi2)

is an equivariant isomorphism for all small delta. If not, a normalized vector in its kernel would have a strongly L2 convergent subsequence with energy approaching lambda0. Its limit belongs to the three-dimensional room ground space and has all three coefficients zero, a contradiction. Equal finite dimensions give the isomorphism. The representation is therefore exactly the three-dimensional cyclic permutation representation: an invariant real line plus a nontrivial real plane. On that plane a real symmetric operator commuting with the120-degree rotation is scalar (the real commutant consists of aI+bJ and symmetry forces b=0). Complexification consequently gives a double eigenvalue, not two independently split conjugate modes.

The connected-domain Dirichlet ground state is simple and positive. For completeness a nonnegative minimizer is obtained by replacing a minimizer by its absolute value; the strong maximum principle applied to a shifted elliptic equation makes it strictly positive inside. For every nonzero real ground eigenfunction v, its absolute value is also a Rayleigh minimizer, hence a weak eigenfunction and then a smooth strictly positive interior solution. Therefore v has no interior zero. Given two real ground eigenfunctions, subtract the multiple that makes their difference zero at a chosen interior point. The difference must be identically zero by this observation. Complexification proves simplicity over C as well. The ground state is invariant under the cyclic group by positivity and normalization. It occupies the invariant line of V_delta. The nontrivial plane is therefore exactly lambda2=lambda3, strictly above lambda1, and is separated from all higher modes. No uniform lower bound on lambda2-lambda1 is inferred. Scaling by L_delta as in S puts this actual complete doublet at original k². All E,N(E),Q in subsequent formulas refer to this scaled geometry.

## 6. The actual phase-Gram bound and complete room trace estimate

Write f=a+ib on the room. The real symmetric Gram matrix of a,b has quadratic form ||alpha a+beta b||². Its smaller eigenvalue is min_theta||Im(e^(-i theta)f)||², so sigma_K is continuous in L2 and nonnegative. For an actual unit-plane field it is strictly positive by the constant-phase argument in section2, since every room is an open set in the true connected exterior. This is stronger information than merely positive total shell mass. It is not supplied for an arbitrary cavity eigenfield.

Let phi be the real normalized simple ground state of the FIXED smooth room. Denote its real/complex L2 orthogonal projection by P0. For w=(I-P0)f, solve the full reduced Dirichlet problem

 (-Delta-lambda0)h=w, h|boundary K=0, h orthogonal phi.

The complete spectral gap lambda2(K)-lambda0>0 gives ||h||L2<=gap^-1||w||. The Dirichlet elliptic estimate gives ||h||H2<=C||w||, hence ||partial_nu h||L2(boundary K)<=C||w||. This estimate is on ONE fixed room, not on a collapsing doublet/singlet complement. It follows by the standard interior Fourier cutoff estimate and flattened-boundary tangential difference quotients; the equation determines the second normal derivative. These full elliptic foundations are also supplied in the dependency text.

With (-Delta-lambda)f=0, Green's identity retaining the boundary trace gives

 ||w||² = integral_K f overline{(-Delta-lambda0)h}
        = (lambda-lambda0)integral_K f bar h
                           -integral_boundaryK f partial_nu bar h.

Divide the resulting bound by ||w|| if nonzero (the zero case is immediate):

 ||(I-P0)f|| <= C_K[|lambda-lambda0| ||f||+||f||boundaryK].   (6.1)

The left side is dist(f,C phi). For any c choose its phase so e^(-i theta)c phi is real; then ||Im(e^(-i theta)f)||<=||f-c phi||, proving sigma<=dist. This proves(1) with all modes retained.

For the actual scaled response f_delta, its frequency squared is lambda2(delta), with coefficient-one incoming exp(i sqrt(lambda2(delta))y3). The room boundary outside V_delta is PART OF THE ACTUAL target wall. The omitted cap has trace norm at most sqrt(v_delta) sup_boundaryK|f_delta|. The triangle inequality therefore gives

 ||f_delta||boundaryK <= ||f_delta||boundary B_delta
                                   +sqrt(v_delta) sup_boundaryK|f_delta|.

Physical surface scaling is ||T_delta||physical=L_delta||f_delta||boundaryB_delta. Substituting in(6.1) proves(2) exactly. No assumption about the sign of a complex residual, fixed spectral projection, small J or approximate physical field entered.

## 7. Establish the geometric response budget; do not assume it

Take the ambient maps in S(D). Their uniform C3 bound, common compact support and inverse Lipschitz bound imply C2 subsequential convergence by Arzela-Ascoli. The limit is a global C2 diffeomorphism: the uniform two-sided Lipschitz bound passes to the limit, surjectivity follows by taking convergent preimages (the maps are identity outside one fixed ball), and the lower differential bound plus inverse function theorem gives a C2 inverse. It fixes the same neighborhood of K and infinity. The image of the fixed smooth template has C2 boundary and connected A0/common exterior, being the diffeomorphic image of the fixed connected exterior. Thus neither a sealed exterior nor an inaccessible limiting room is introduced. The limit need only be C2 for this compactness proof; every actual candidate in S remains C-infinity.

The full scattering responses depend continuously on these maps and on the dimensionless frequency in a compact positive interval. Here are the operator details behind that assertion. Enclose all solids and map supports in one fixed sphere. Pull back the bounded exterior variational problem with exact outgoing spherical DtN map to the fixed reference annulus with all A0/C_* boundaries. C2 convergence of the maps gives norm convergence of its H1-to-H^-1 forms and of the incident trace lift. The boundary at the enclosing sphere is unchanged. The fixed positive-frequency problem is Fredholm of index0 and injective by the complete outgoing uniqueness/Rellich argument, hence has a bounded inverse; these foundations, including the complete DtN normalization, are supplied in the old appendix. In a neighborhood of each limit map/frequency, the inverse exists and is bounded by the norm-convergent inverse of I plus a small form perturbation. The compact closure of maps and frequencies has a finite such cover, yielding a UNIFORM inverse bound for this specified class.

Near all closed rooms and along the fixed inner wall, the maps are identity and the common obstacle stays a positive distance away. Interior and fixed-boundary elliptic regularity then give uniform C^m bounds for every fixed m there, and actual local smooth convergence of responses along convergent subsequences. Every old component and its interaction is included in this single full variational problem. No source inside the common solids is sampled or omitted. Scaling by L_delta remains in a compact positive interval, so it neither destroys this compactness nor changes the physical incident amplitude.

On this compact response closure, sigma_K0 is positive by section6 and continuous, hence has a positive minimum sigma_*. The H_delta quantities have a finite common bound H_*. Equation(2), lambda2(delta)->lambda0 and v_delta->0 imply for all sufficiently small delta

              ||T_delta|| >= L_min sigma_*/(2C_K)>0.       (7.1)

This lower bound concerns the ACTUAL required residual, not a worst-case manufactured trace. For shell mass, the included room gives a positive lower bound L_min³ sigma_*². The shell stays in a fixed small neighborhood of K plus the fixed inner collar, its volume is uniformly bounded, and the just-proved full response is uniformly bounded there, so M has a finite upper bound. This proves(3). In particular preserving positive mass alone would not bypass(7.1).

The bounds depend on the common template, ambient C3 budget, inverse Lipschitz bound, support and separation. No uniformity over arbitrary changing geometry is asserted. A sequence of common obstacles with closing channels, colliding components or unbounded shape derivatives can leave this class; an arbitrary H1 bound without connected admissible response compactness would not prove the positive sigma margin. This is the exact point where the old shielding/resonant countertests remain relevant.

## 8. Execute the accumulated-control implication for the actual direction

Use the explicit norm ||V||_W3,infinity=sum_(j=0..3) sup_x ||D^j V(x)||, with Euclidean multilinear operator norms, and the corresponding sum C3 norm. Thus each derivative appearing below is dominated with constant1. Let Psi_s solve d_s Psi_s=V_s composed with Psi_s, Psi_0=id. Put S_s=int_0^s ||V_tau||W3,infinity d tau. These are REAL ambient velocities, fixed away from the shell neighborhood and outside B_R0; their restriction to the old common wall is a legal real normal velocity plus irrelevant tangential parametrization. Every actual response is re-solved on that moved whole common wall; no linear response is substituted for it.

The differentiated flow equations give

 ||D Psi_s||<=e^S_s, Lip(Psi_s^-1)<=e^S_s,
 ||D² Psi_s||<=S_s e^(3S_s),
 ||D³ Psi_s||<=S_s e^(4S_s)+3S_s² e^(5S_s),
 ||Psi_s-id||infinity<=S_s.                              (8.1)

For example D²Psi'=(D²V composed Psi)[DPsi,DPsi]+(DV composed Psi)D²Psi and variation of constants proves the second estimate. Differentiating once more gives D³V[DPsi]^3+3D²V[DPsi,D²Psi]+DV D³Psi, proving the third. The inverse Lipschitz estimate follows by the reverse Gronwall distance estimate. Including D(Psi-id) instead of DPsi changes only an additive1. All displayed quantities are bounded by exp(10(S_s+1)); the exact generous exponent is not a sharp claim.

If S is uniformly bounded, the ENTIRE nonlinear configuration lies in the geometric class of section7, with that explicit bound. This is independent of how V was selected: a weighted or non-Lipschitz feedback, or a data-specific correction of -T, is still subject to(7.1) whenever it satisfies these budgets. Therefore a sequence delta_n->0 with actual ||T_delta_n||->0 must have unbounded accumulated S or leave the support/separation/template assumptions. No generic arbitrary-residual inverse is invoked. No conditional ideal solution curve is promoted to a physical flow.

This is not an obstruction to every fixed positive neck: delta_* depends on the fixed budgets. It is not a topology-changing insertion theorem, a claim that every exact pair can be deformed into this family, or a proof that changing support/response is inadmissible. It says concretely that shrinking this nonperturbative spectral design does not provide a bounded-cumulative-cost whole-wall correction under the stated actual controls.

## 9. Coupling, hostile tests, and relation to the terminal alternative

The three closed spectral controls do not independently prescribe the outgoing field. At an ASSUMED exact match, keeping A,C fixed and moving B with a real spectral-tangent rho, the combined shell eigenfield derivative h and the actual exterior derivative w BOTH have value -rho G on B, G=partial_nu U_B=sum c_j partial_nu e_j. Their other traces are h|A=0,w|C=0, with w outgoing. The three spectral moment conditions give the interior solvability conditions; its kernel gauge is the actual complete E. Differentiating the normal mismatch cancels the identical trace-transport terms, leaving Q(partial_nu w-partial_nu h). Thus the actual outgoing/interior response mismatch remains; the finite closed IFT does not solve it. This is a consistency calculation at a hypothetical match, not an assumed existence path or an inverse theorem. There is no division by G at its possible zeros.

The local branch has no horizontal-even vector for small nonzero t, so the old planar derivative continuation cannot simply be applied. Nonetheless its full polynomial grading supplies the independent actual support barrier in section4. Bare parameter analyticity would not: the supplied old fixed-pole zero-graph example has infinitely many angular modes already in its first shape coefficient and a fixed exterior singularity. Our bound uses finite angular degree at EVERY exact order plus a genuine common Cauchy radius; neither formal jets nor finite truncation suffice.

The three-room doublet is exact at every positive delta, but in the disjoint limit each room eigenspace is simple. Two globally independent real combinations can restrict to proportional fields on each room. Therefore global multiplicity2 or positive total M is not by itself a lower bound on the local phase Gram margin. For the ACTUAL original fields that margin follows instead from connected-exterior response compactness. If that compactness fails, section7 deliberately gives no conclusion. No auxiliary room eigenfield is claimed to be a physical unit-plane counterexample.

For the cyclic room family, the usual average over the three rotated actual A/C fields would vanish on Omega at a match because E has no invariant vector. It contradicts the unit plane only if the shared rotated-fluid component reaches infinity. A common obstacle can block that access; individual connected exteriors do not imply joint access. This old finite-group argument is a scope check, not the main new result, and is not substituted for the independent quantitative room estimate.

The exact-M complete-F descent of phase063 remains a useful local tool on every permitted positive-residual background in these designs. It neither supplies an endpoint nor contradicts an actual support/accumulated-cost obstruction. Its proof is not reused as a missing global inverse. Here the changed physical information is section4 beyond D4 and equations(2),(7.1),(8.1) for the actual required T in a nonperturbative localization mechanism. No terminal original theorem, actual near-root or legal exact pair has been found.

## 10. Primary context and exact reuse

Closed spectral finite-block/IFT control already appears in phase003/NONLINEAR, phase011/D and the fully read phase040/NONAFFINE author note. The latter explicitly warns that closed and radiative matrices cannot be prescribed independently. No novelty is claimed for Hadamard rank or IFT. The old complete annular/projection and radial continuation proofs are supplied verbatim; their extensions to the rescaled block and symmetry-broken family are proved above.

Targeted primary context: Haddad--Montenegro, arXiv1505.02453v1, locally retrieved title 'The smoothness problem of eigenvalues of the Laplace operator on the plane', Theorems1/2 and complete proof in sections2/3, treat smooth eigenbranches when a first-variation pencil has a simple root. That hypothesis does not preserve a double eigenvalue, and is NOT imported to prove(1.2). The retrieved theorem-search payload used a different title/numbering; the exact PDF rather than its snippet was inspected. Abatangelo--Felli--Terracini, arXiv1307.7930v1, concerns weighted dumbbell eigenvalue convergence and sharp splitting with nondegeneracy assumptions. No sharp rate or theorem from that different setting is imported. Our elementary full min-max argument provides precisely the convergence needed here, not their rates.

Every carrying field, spectral or elliptic assertion has its proof above or in the complete exact appendix. All constructions keep the originally fixed k,d and unit coefficient; hypothetical target zero always refers to the actual SAME A/C response. General comparison geometries are not reduced to these shells. The first open original arrow remains full physical Cauchy matching with a legal distinct endpoint beyond the demonstrated scope and cost restrictions.


# Appendix: EXACT complete old statement and proof, carrying dependencies only

The following immutable text supplies its full annular, outgoing, matching, regularity and radial-series arguments. Its D4-only conclusions are not assumed for the new branch or room family. The NEW A-D statement is separate; no old verdict is a premise.

# Actual planar obstruction and growing support cost for the complete D4 shell

FIRST fix the ORIGINAL k>0,d in S² and coefficient-one p(x)=exp(ik x·d). Coordinates have third axis d and center0. Reuse the EXACT design

 A0=B1, B_epsilon={r n:0<=r<2+epsilon P2(n3)+epsilon² H4(n)},
 P2(t)=(3t²-1)/2, H4(n)=n1^4-6n1²n2²+n2^4,
 L_epsilon=sqrt(lambda_xy(epsilon))/k, A=L_epsilon A0, B=L_epsilon B_epsilon.

For sufficiently small positive epsilon, lambda_xy is the isolated exact double Dirichlet eigenvalue continued from the first radial l=1 xy pair. Its COMPLETE complex eigenspace E after scaling is the standard D4 doublet at k², has no invariant vector, and is even under sigma(x1,x2,x3)=(x1,x2,-x3). The full carrying spectral and outgoing proofs are supplied. These facts are old dependencies, not this claim's new result.

Let C be any bounded open one-sided C∞ common obstacle, possibly empty or with multiple allowed components, with cl C disjoint cl B and the exteriors of C,A union C,B union C connected. Let u=U_(A union C), U_B=U_(B union C) be the actual SAME-unit-plane responses, with scattered parts outgoing and total fields zero on all their walls. Put

 Omega=B minus cl A, T=u|boundary B, F=||T||²/2, M=integral_Omega |u|²,
 N(E)={partial_nuB e:e in E}, Q=P_(N(E)perp), J=||Q partial_nuB U_B||²/2.

All normals point out of obstacle solids. These are the actual COMPLETE E,N(E),Q for this epsilon. The old exact equivalence T=0 iff J=0 iff equality of complete complex far fields is supplied with all its sources; no small-J implication is assumed.

## A. Actual planar access excludes every finite separated-ball endpoint

Let Pi={x·d=0} and Y=Pi minus (cl A union cl C). Its connected component containing the open equatorial shell section cannot be unbounded if T=0. In fact, on that component partial_d u would vanish identically, whereas on the distant planar exterior it equals ik+O(1/|x|).

Consequently T!=0 whenever that planar component reaches infinity. In particular T!=0 and J>0 for EVERY finite union C of pairwise closed-separated positive-radius balls separated from B, without ANY remote-center, wavelength, small-radius, operator-norm, mass or support bound. Empty C is included. This is finite nonattainment for this design, not a claim about every infinite packing limit, a positive infimum over such configurations, or the original full class.

## B. Exact all-order grading and full eigenfield continuation

There exist positive constants rho,epsilon0 independent of C and of original k,d such that the following holds for0<epsilon<epsilon0. Choose a real-for-real-epsilon holomorphic frame e_x(epsilon),e_y(epsilon) of the COMPLETE dimensionless xy eigenspace through epsilon=0, using its fixed D4 isotypic projection, with the inner sphere fixed. Its radial normal data have a genuinely convergent L²(S²) Taylor series

 g_i(epsilon)=partial_r e_i(epsilon,1,.)=sum_(n>=0)epsilon^n g_(i,n),
 ||g_(i,n)||_L²<=C rho^(-n),
 degree(g_(i,n))<=2n+1.                         (1)

The degree means the entire spherical-harmonic support; no mode is truncated. For f_l(r,lambda) solving

 f_l''+2f_l'/r+[lambda-l(l+1)/r²]f_l=0,
 f_l(1)=0, f_l'(1)=1,

the FULL radial series

 E_i(epsilon;r,n)=sum_(l,m) (g_i(epsilon))_(lm) f_l(r,lambda_xy(epsilon))Y_lm(n)

converges with every fixed derivative on1<=r<=R whenever R>=1 and epsilon R²<rho. It is homogeneous Helmholtz there, has the exact inner Cauchy data, and agrees with the actual eigenfield on the original shell wherever defined. In particular it supplies a genuine continuation to

       1<r<R_epsilon, R_epsilon=sqrt(rho/(2epsilon))>3.   (2)

rho is a fixed smaller complex-parameter analyticity radius constructed in the proof, not a numerical certificate. Constants for spatial derivatives may grow with R. This is not stable continuation for arbitrary noisy traces or a bounded whole-wall inverse.

## C. Whole-common-support obstruction, regardless of shape or components

If cl C is strictly contained in |x|<L_epsilon R_epsilon, then T!=0 and J>0. Therefore any actual exact endpoint in this design must satisfy

       sup_(x in cl C)|x| >= L_epsilon sqrt(rho/(2epsilon)).  (3)

The field used to fill C is constructed by the full series BEFORE gluing; it is not the zero extension of u. Equality and Cauchy matching are proved only on actual fluid before the splice. All common components and their signed sources are accounted for. In particular all common shapes in any fixed dimensionless support ball |x|<=K L_epsilon are excluded for sufficiently small epsilon, even if they block planar access, have no reflection symmetry, or have nontransverse image contacts.

This is an exact support cost for the specified near-annular design, not a lower bound on small nonzero T or a prohibition of shapes beyond that radius at fixed epsilon. M>0 for every actual field, but no new mass preservation or uniform T/J estimate is asserted.

## D. Moving a fixed finite template farther away does not implement the escape

Fix ANY bounded smooth admissible common template C_* with connected exterior. There exists epsilon_*(C_*,k)>0 such that for EVERY0<epsilon<epsilon_*(C_*,k) and EVERY rigid image C=p+R C_*, R in SO(3), satisfying the stated separation and exterior conditions, T!=0 and J>0.

More specifically there are constants c>0,K_*,R_*>0 and epsilon_1>0, independent of p,R,epsilon in0<epsilon<=epsilon_1, such that for |p|>=R_*

 ||T(epsilon,p+R C_*)-T(epsilon,empty)||_L²(boundary B)<=K_*/|p|,
 ||T(epsilon,empty)||>=c.                          (4)

The estimate uses the two complete outgoing boundary-response operators and every interaction, not a free-space or frozen-load surrogate. Thus all sufficiently remote copies have ||T||>=c/2. All remaining copies lie in one fixed support ball and are excluded by C after further decreasing epsilon. This does not furnish a uniform epsilon threshold over all possible templates, or exclude a shape/size/response family that changes with epsilon. It executes the most direct fixed-template escape from the growing support requirement, rather than presuming that relocation supplies full matching.

## Scope and first open physical arrow

A finite off-plane asymmetric aperture is explicitly tested in the proof: it closes the planar channel and retains three-dimensional exterior access, but does not satisfy the old orthogonal-rim mouth hypotheses. The whole-support theorem excludes it, and ALL shapes in the same bounded support, for sufficiently small epsilon. Ordinary parameter analyticity is separately hostile-tested by an auxiliary fixed-singularity shell example; the exact grading in(1) is essential.

This is a restricted construction-mechanism obstruction and required cost, NOT original full-class uniqueness or an exact original pair. No general-comparison reduction, assumed pair path, source deletion or auxiliary incidence is used. First open arrow: complete actual Cauchy matching for a common geometry whose support AND shape/response can genuinely change beyond these restrictions, or a different nonperturbative shell with its true complete spectral interface. Original UNRESOLVED; formalization NOT_RUN.


# Exact complete old proof

# Complete new proof: planar derivative, exact grading, support and physical relocation

The exact complete old spectral/outgoing/matching proof is appended, explicitly labeled as dependency text. Its G_A is the inner-obstacle-only kernel in its operator-cost section; the complete matching appendix uses G_D with D=A union C. The new proof never substitutes one for the other. All subsequent fields are either actual original-unit-plane responses or explicitly constructed homogeneous continuations. Only scattered fields, not total fields, are outgoing.

## 1. Exact reused spectral setting and the parity it really supplies

The complete proof in AppendixI establishes isolation of the first radial l=1 triplet in1<r<2, using the full radial min-max bounds, not finite truncation. In particular lambda_* lies strictly between pi²+1/2 and pi²+2; its only angular resonance is l=1. The radial graph and pulled-back energy/mass forms are analytic in epsilon and commute with D4. The standard xy summand has rank2, is complex irreducible, and the first variation splits it from the z summand. Thus at sufficiently small positive epsilon its complete eigenspace has dimension2. Every assertion below uses that complete eigenspace.

Horizontal reflection sigma also commutes with the operator and the Riesz projection, and is identity on the base xy summand. Restricting the projection to that summand remains an equivariant isomorphism for small epsilon. Therefore sigma is identity on the COMPLETE continued doublet. This is the previously established parity argument, supplied here to identify its exact use, not newly counted.

Scaling x=L_epsilon y with L_epsilon=sqrt(lambda_xy)/k puts the eigenvalue at original k². The physical incident coefficient stays one: p(x)=exp(ik x·d) becomes exp(i sqrt(lambda_xy)y3). Outgoing e^(i sqrt(lambda_xy)|y|)f(yhat)/|y| becomes e^(ik|x|)L_epsilon f(xhat)/|x|. A fixed rotation aligns axis3 with the original d and composes far-field arguments only. Thus geometry, radiation and equality of full data are preserved, without replacing the originally fixed k,d.

If T=0, the restriction of the actual u to Omega is a member of E: it is homogeneous and zero on BOTH whole walls. It cannot be zero by interior unique continuation in its connected actual exterior and the nonzero incoming plane. The old full matching argument supplied in AppendixI gives T=0 iff J=0 iff complete data equality. We use no small-residual replacement of this exact interface.

## 2. Planar analytic continuation on the actual fluid only

Let Pi={x3=0}. Because B is a positive radial graph outside the centered A sphere and C is separated from B, Omega intersect Pi is a connected open annular set. Under T=0, the evenness just proved implies

                    partial_3 u=0 on Omega intersect Pi.        (2.1)

At every point in the actual fluid, u is real analytic. One direct interior justification is the harmonic lift exp(kt)u(x), which is harmonic in four real variables because (Delta+k²)u=0. Its convergent harmonic Taylor expansion on interior balls, and restriction to t=0, gives real analyticity; the argument applies to both real and imaginary parts. Therefore f(x1,x2)=partial_3u(x1,x2,0) is real analytic on Y=Pi minus (cl A union cl C). It is NOT asserted to solve the planar Helmholtz equation. The real analytic identity theorem along a chain of planar balls continues (2.1) over the connected component Y0 containing the shell section.

If Y0 is unbounded, it contains a point outside a disk enclosing the compact obstacles. The entire exterior of that disk in Pi is connected and contained in Y, so it belongs to the same component. The actual outgoing scattered field s has the full Green representation on one fixed enclosing sphere, with both its value and normal derivative. For example, with the usual sphere normal and Phi_k=e^(ik|x-y|)/(4pi|x-y|), the representation is a signed sum of the single-layer term Phi_k partial_nu s and the double-layer term partial_nu_y Phi_k s; the consistent signs do not affect the following bound. Differentiating in the fixed Cartesian direction d is legitimate away from this sphere. Both differentiated kernels are O(1/|x|), uniformly in the sphere variable and direction at infinity. Their finite smooth boundary norms hence give partial_d s=O(1/|x|). The appended exterior foundation justifies the radiation representation and trace regularity. No normal source is omitted.

On Pi the SAME unit plane has partial_d p=ik. Consequently

                    partial_d u=ik+O(1/|x|),                   (2.2)

contradicting the continued zero because k>0. This proves the actual planar-access statement.

For finite pairwise closed-separated balls C, its nonempty intersections with Pi are finitely many pairwise separated closed disks or points. They and the central closed A disk are separated; C is separated from B. The complement of this finite collection is path connected. To see this directly for any two exterior points, enlarge each disk slightly, and each point to a small disk, retaining pairwise disjointness and avoiding those points. A polygonal path joining the points meets only finitely many enlarged disks. Replace each part inside one enlarged disk by an arc of its boundary. These arcs avoid all actual removed disks and all other enlarged disks. A small perturbation handles a tangency to an enlarged disk if needed. This yields a fluid path. Equivalently join to a point beyond a common enclosing disk and continue to infinity. Thus Y0 is unbounded and T!=0 for every such finite configuration. No estimate on radius, distance, number, mass or interaction norm entered. The result neither describes the closure of an infinite packing nor supplies a lower bound along varying finite configurations.

## 3. Holomorphic actual inner Cauchy data through the degeneracy

Work temporarily in the dimensionless base annulus Omega0={1<r<2}. Choose a C∞ radial cutoff chi equal0 on a fixed inner collar and1 on an outer collar. The map

 Psi_epsilon(r,n)=(r+chi(r)[epsilon P2(n3)+epsilon² H4(n)],n)    (3.1)

is a real diffeomorphism for sufficiently small real epsilon, with derivatives and determinant given by polynomials and convergent inverse series in a small COMPLEX parameter disk. Pull back the Dirichlet problem and conjugate its positive volume density by the holomorphic square root near1. The energy/mass or equivalent conjugated forms depend holomorphically as bounded maps H1_0 to H^-1. A fixed positive shift at epsilon=0 is invertible. On a small complex disk its inverse follows from the norm-convergent Neumann series of the form perturbation. Composing with the compact L² embeddings gives a holomorphic compact shifted inverse K_epsilon on the fixed L² space, mapping into H1_0, as in the full spectral proof.

The contour for the unperturbed triplet stays in its resolvent by the same small-operator inverse argument. Let P_epsilon be the full rank3 Riesz projection, holomorphic even at epsilon=0. Let Pi_xy be the fixed finite-group standard-isotypic projection. The product P_epsilon Pi_xy is a holomorphic projection of rank2 on that small disk: both operators commute, and its restriction at0 is precisely the xy space. Its close restrictions give isomorphisms, not purported mutual inverses. This construction does NOT divide by lambda_xy-lambda_z, which vanishes at0.

The group action on its rank2 range is equivalent to the complex standard irreducible D4 representation. K_epsilon commutes with that action and so is scalar there. Its scalar kappa(epsilon) is holomorphic (use the trace in the analytic frame), is nonzero near0, and lambda(epsilon)=kappa(epsilon)^(-1) minus the fixed shift is holomorphic. For real epsilon it is the actual lambda_xy. Define the analytic frame by applying this projection to the two fixed base real modes and undoing the density conjugation. It is real for real epsilon, spans the complete xy branch, and is holomorphic in H1. No complex physical obstacle is asserted; complex epsilon is only a parameter for estimates on the fixed domain.

We spell out the needed regularity upgrade. On the fixed inner collar Psi is identity and its density factor1. The frame satisfies (-Delta-lambda(epsilon))e_i=0, with zero trace at r=1. On a smaller such collar, uniform boundary elliptic estimates give an H² bound by its H1 norm and the equation, uniformly on each closed smaller parameter disk. They follow by flattening the fixed sphere, using tangential difference quotients, and using the equation for the second normal derivative; the constant is fixed because lambda stays in a compact set. The same argument, with commutators of fixed smooth coefficients, gives every fixed H^m bound. The weak holomorphy already known in H1 and these local bounds imply strong holomorphy in H² on a still smaller collar: Cauchy integrals agree in H1, are bounded in H², and their weak H² identities follow by density; local boundedness plus weak holomorphy gives Banach-valued holomorphy. Equivalently apply the fixed boundary estimate to Cauchy difference quotients. Taking the bounded H²-to-H^(1/2) normal trace therefore makes

           g_i(epsilon)=partial_r e_i(epsilon,1,.)           (3.2)

holomorphic with values in L²(S²). At any fixed finite higher order the same bootstrap on the pulled-back smooth elliptic problem gives smooth material parameter derivatives up to BOTH boundaries. Complex strong ellipticity is retained on the small disk; finite commutator estimates and the H1 bound give the required local bounds. We only need a COMMON disk for the L² data in(3.2); finite smooth jets at0 require no uniform bound over all derivative orders.

Choose rho>0 with its closed disk strictly inside these holomorphy disks, and let C be the maximum L² norm of both g_i on |epsilon|=rho. The vector-valued Cauchy formula yields the genuine expansion and bound

           g_i(epsilon)=sum_n epsilon^n g_(i,n),
           ||g_(i,n)||<=C rho^(-n).                         (3.3)

The disk and C depend only on the dimensionless fixed graph construction and spectral contour, not C or original k,d.

## 4. All-order angular grading from finite shape jets

Let e_n be the factorial-normalized Eulerian coefficient of either analytic frame at0. It is a smooth function on the CLOSED base annulus, defined as follows without supposing spatial extension of the moving eigenfield: take the finite material derivatives through order n, and compose their finite jets with the formal inverse of(3.1). Finite chain rules define a unique smooth coefficient at each order. On any strictly interior compact set these agree with the ordinary derivatives of the actual physical family for sufficiently small real epsilon. Hence differentiation of its equation gives, throughout the open base annulus and by smooth boundary limits,

 (-Delta-lambda_*)e_n=sum_(j=1..n)lambda_j e_(n-j),
 e_n(1)=0.                                                 (4.1)

At the outer boundary the material trace is exactly zero. Its finite chain rule is the coefficient identity obtained from

 sum_j epsilon^j sum_q h(epsilon,n)^q/q! partial_r^q e_j(2,n)=0,
 h=epsilon P2+epsilon² H4,

where ONLY terms of total parameter order at most n are used. Thus

 e_n(2)=-sum_[j<n; a,b>=0; a+2b=n-j]
                P2^a H4^b/(a!b!) partial_r^(a+b)e_j(2).      (4.2)

There is no assumption of a convergent spatial Taylor series across the moving outer wall. Formula(4.2) is an identity of finite smooth jets, valid for every finite n separately.

At order0 the frame is the radial l=1 x,y pair. Suppose all earlier e_j have angular degree at most2j+1 at every r. The restrictions of P2 and H4 are spherical polynomials of degree2 and4. Products of spherical polynomial restrictions of degrees a,b have degree at most a+b: multiply their ambient polynomial representatives and use the finite harmonic decomposition of a polynomial. Radial differentiation does not change degree. Therefore each outer term in(4.2) has degree at most

              2a+4b+(2j+1)=2n+1.                          (4.3)

The right side of(4.1) has degree at most2n-1. For each l>2n+1 every radial harmonic coefficient consequently solves the homogeneous unperturbed radial equation with zero Dirichlet values at1,2. The COMPLETE annular spectrum from AppendixI says lambda_* occurs only for l=1; hence those high coefficients are zero. No unknown high-mode homogeneous term is possible. Resonant gauge freedom at each order is only degree1 and does not violate the bound. Induction proves degree(e_n)<=2n+1. Since(3.1) is identity on the inner collar, its actual Taylor normal coefficient is partial_r e_n(1), so

                  degree(g_(i,n))<=2n+1.                    (4.4)

This is the new grading of the exact parameter coefficients. It is not a finite-mode replacement of the physical eigenfield.

## 5. Construct the full continuation and all derivative bounds

Let f_l be the radial IVP in S. It has no spectral denominator. With t=log r, a=l+1/2 and f_l=e^(-t/2)v_l, its equation is

 v_l''-a²v_l+lambda e^(2t)v_l=0,
 v_l(0)=0, v_l'(0)=1.

Duhamel on0<=t<=log R gives

 v_l(t)=sinh(at)/a - (lambda/a)int_0^t sinh(a(t-s))e^(2s)v_l(s)ds.

Set Y(t)=e^(-at)|v_l(t)|. Since e^(-at)sinh(at)<=1/2,

 Y(t)<=1/(2a)+|lambda|/(2a)int_0^t e^(2s)Y(s)ds.

Gronwall proves

 |f_l(r,lambda)|<=r^l/(2a) exp(|lambda|(R²-1)/(4a)).         (5.1)

This includes l=0. The differentiated Duhamel formula gives |v_l'|<=C_R e^(at), with C_R uniform in l and lambda in its compact parameter image: its integral is bounded by |lambda|int e^(2s)Y(s)ds. Returning to r gives |partial_r f_l|<=C_R r^l. The ODE and its successive r derivatives then give for every fixed j

 |partial_r^j f_l(r,lambda)|<=C_(R,j)(1+l)^(2j) R^l,
                          1<=r<=R,                       (5.2)

by induction; coefficients r^-1,r^-2 and their derivatives are bounded there, and the only angular coefficient is l(l+1). The exponent2j is a harmless overestimate. Constants may depend badly on R but contain no extra exponential factor in l.

Write g_l for the entire degree-l projection in L². From(3.3),(4.4), Tonelli and Cauchy-Schwarz over the at most2n+2 nonempty degrees yield, for every fixed s>=0 and R>=1,

 sum_l(1+l)^s R^l ||g_l(epsilon)||
 <=sum_n |epsilon|^n sum_(l<=2n+1)(1+l)^s R^l ||(g_n)_l||
 <=C_s R sum_n(1+n)^(s+1)(|epsilon|R²/rho)^n.              (5.3)

This is finite if |epsilon|R²<rho. On a degree-l spherical harmonic block, each fixed C^m norm is bounded by a polynomial in l times its L² norm, by the spherical Sobolev estimate (or the differentiated addition formula). Combining this with(5.1)-(5.3) proves uniform convergence of the full radial series and every fixed spatial derivative on1<=r<=R. Cartesian derivatives are controlled by radial/angular derivatives since r>=1. Thus termwise Helmholtz is legitimate and the sum has exact zero inner value and radial derivative g_i.

In a full inner spherical collar the original eigenfield has its usual complete harmonic expansion. Each coefficient solves the same radial IVP with those Cauchy data, so it equals g_(lm)f_l there. The convergent constructed series is therefore the ORIGINAL eigenfield in that collar. Interior unique continuation identifies it on the connected original shell (which is within r<R after choosing R>3). This is a constructed homogeneous extension, not equality assumed inside any obstacle.

Decrease epsilon0 so0<epsilon<epsilon0 implies the old spectral hypotheses and R_epsilon=sqrt(rho/(2epsilon))>3, and the outer graph is inside3. Then epsilon R_epsilon²=rho/2 and all preceding estimates apply on every compact interval up to that radius. The constants are dimensionless; scaling gives physical radius L_epsilon R_epsilon. No estimate is asserted uniformly for arbitrary noisy inner data, and none exchanges a finite radius with an infinite one at fixed nonzero epsilon.

## 6. Apply the actual continuation to EVERY common shape in its support

Suppose T=0 and cl C is strictly contained in the physical ball of radius L R_epsilon. The actual shell field is a complex linear combination e of the complete two-dimensional frame. The preceding proof constructs the corresponding W as a smooth homogeneous k-Helmholtz field on1<|x|/L<R_epsilon, zero on A, before C is considered. Let s be a radius strictly between the maximum support of cl B union cl C and L R_epsilon. Choose a thin complete collar of S_s still below that continuation radius and outside all solids.

The actual fluid G_(A union C) intersect B_s is connected. Indeed every point therein can be joined to infinity within the connected open exterior. The path up to its first crossing of a radius in the obstacle-free collar stays in the truncated fluid. Every such point therefore joins that same complete collar, which is connected. Slightly decreasing the chosen crossing radius below s proves the asserted connectedness. This argument uses the compact support of ALL components; it does not presume C itself simply connected or discard a common component.

Both W and the actual u solve Helmholtz in this connected truncated fluid and agree on Omega. Unique continuation makes them agree there and on the full collar. Define a new field to equal W inside S_s and actual u outside S_s. They agree on a neighborhood, including all derivatives, so the result is smooth and homogeneous on the ENTIRE exterior of A, including the previously occupied C. It is zero on A and has EXACTLY the old unit plane plus outgoing scattered part outside S_s. No auxiliary incident field was introduced.

This is not zero extension or moment-based deletion of a source. On every C wall W agrees with the actual fluid-side value and normal trace by limits from that side. Its constructed interior continuation has those same traces, so there is no artificial jump. On the artificial splice sphere both value and normal terms match. The original signed normal layers of the zero extension of u were never asserted to vanish; a DIFFERENT, genuinely homogeneous extension was explicitly constructed instead.

Exterior uniqueness for fixed A now identifies the new field with the actual U_A. That field is D4-invariant because A and the original incident plane are invariant and its scattered part is outgoing. On Omega it equals e in the complete E, which has no invariant vector. Thus it is zero on Omega, impossible for its original unit plane by unique continuation. Contradiction. This proves C and the support cost(3). The same exact old matching interface gives J>0; M>0 follows for every actual u from its nonzero incoming wave and connected exterior. No quantitative relation for small T or small J is inferred from this exact argument.

## 7. Execute a finite off-plane escape, with the old mouth limits explicit

Let R=10L,w=L, eta=1/100 and b(n)=(3/4-n3)/2+eta n1+eta n1n2. Define C by ((r-R)/w)²<b(n). If b<=0, then n3>=3/4-3eta=18/25. On this geodesically convex north cap, Hess_S b is at least (9/25-3eta) times the spherical metric: Hess_S(-n3/2)=(n3/2)metric, Hess_S n1 has norm<=1, and Hess_S(n1n2) has norm<=2. It is strictly positive. A critical zero would imply b(north)>=0 by integrating on the cap geodesic to north, whereas b(north)=-1/8. Thus0 is a regular value. The nonempty negative set is convex in this cap and hence a disk; the positive angular base is connected.

The complete spatial level boundary is regular: when r!=R its radial derivative is nonzero; at r=R the angular gradient is nonzero. The radial support lies in R±w sqrt(7/8+3eta/2), thus strictly between8L and11L. The radial-fiber aperture path proof in AppendixI, including correct strict-rim handling, proves C and the A/C,B/C exteriors connected and all walls separated from B inside3L. These are finite smooth geometries, not a sealing limit.

On the equator b>=3/8-3eta/2>0. Its section is an entire annular band and the shell's planar component is bounded. The negative aperture is strictly above the plane, so the three-dimensional exterior still connects through it. No vertical reflection preserves C: equality of radial fibers implies equality of the analytic b functions; their degree-one part eta n1-n3/2 fixes the only possible vertical plane as the first/third plane, and the degree-two eta n1n2 term reverses there.

The lower-halfspace inner fluid is bounded, but its C rim is not orthogonal to Pi. At n3=0, partial_(n3)b=-1/2, so the level normal has vertical component1/(2r)!=0 on both radial C faces. The old phase061 mouth theorem also assumes nu dot d=0, unlike this nu=d plane. Neither its verdict nor an unsupported reflected-incidence extension is used.

This example really escapes the planar-access and vertical-reflection tests. Nevertheless for epsilon further small so R_epsilon>11, section6 excludes its actual T=0, and excludes EVERY other common shape in that support, without any rim/contact assumption. The separate off-plane author test records its additional variable-angle defect; that old contact application is not needed for the stronger support conclusion here. A trivial stabilizer was never a near-root or a substitute for the whole wall.

## 8. Exact two-background estimate for a remote fixed template

We now execute the simplest larger-support repair, not merely recommend it. Fix an actual smooth C_* with connected exterior, contained in a ball of radius a_* about0. Let C_p=p+R C_*, R in SO(3), and let |p| be sufficiently large. The outgoing Dirichlet solution operators E_A and E_(C_p) map WHOLE boundary H^(1/2) data to homogeneous outgoing fields on their true connected exteriors. They include all components and interactions internal to their own obstacle. Their existence/boundedness follows from the full exterior foundation supplied. Translation and rotation conjugate E_(C_p) to the fixed E_(C_*); no inverse bound is lost under those rigid motions.

The A radii L_epsilon remain in a compact interval near L0=sqrt(lambda_*)/k. Pulling back their complete variational problems to a fixed annulus and using the bounded inverse as in AppendixI gives uniform E_A bounds for0<=epsilon<=epsilon1. From Green representation on fixed-radius enclosing spheres, retaining both trace and normal terms, the cross-wall maps

 X=gamma_A E_(C_p),   Y=gamma_(C_p) E_A

satisfy ||X||,||Y||<=K/|p| between the respective pulled-back H^(1/2) spaces, uniformly in epsilon and R. To justify the target Sobolev estimate rather than just pointwise decay, differentiate the kernel in the bounded receiving coordinates a fixed number of times. All these derivatives stay O(1/|p|), and source traces are bounded in their H^(1/2),H^(-1/2) norms on the fixed enclosing sphere by the single-obstacle inverse. This gives a C^1 receiving bound and hence the required H^(1/2) norm. The same proof bounds E_(C_p) on the entire fixed collar of B by K/|p|.

Represent the actual total field on the common exterior as

                 u=p_d+E_A f+E_(C_p)g.

Impose the complete Dirichlet trace on BOTH walls:

                 f+Xg=-p_d|A,
                 g+Yf=-p_d|C_p.                           (8.1)

The original plane traces have uniformly bounded H^(1/2) norms under these pullbacks: translation supplies only the modulus-one phase exp(ik p·d), and rotations vary in a compact group. For |p| large, ||YX||<1/2, so substitution in(8.1) gives a genuine full inverse and uniform ||g||. Then ||f+p_d|A||=||Xg||<=K/|p|. The reconstructed field solves all original walls and radiation, and exterior uniqueness identifies it with the ACTUAL A/C_p response; no prescribed active or complex physical load is being substituted for that response.

The A-only physical field is u_A=p_d+E_A(-p_d|A). On the complete B surface, E_A maps its boundary data boundedly into L² because B stays a positive distance away; that bound is uniform for small epsilon. Along with the preceding direct C_p-to-B estimate this proves

                    ||T(epsilon,C_p)-T(epsilon,empty)||<=K_*/|p|.   (8.2)

This includes all two-background feedback through(8.1). It is not the first term of a discarded interaction series.

There is a strictly positive uniform lower bound for the empty-C trace as epsilon tends0. Here one low angular coefficient is sufficient for a lower bound, and the complete field is not replaced by it. In dimensionless coordinates at epsilon=0, set kappa=sqrt(lambda_*). The coefficient of normalized Y00 in the actual unit-plane inner-ball total field is

 sqrt(4pi)[j0(kappa r)-j0(kappa)h0^(1)(kappa r)/h0^(1)(kappa)]
       =sqrt(4pi) exp(-i kappa) sin(kappa(r-1))/(kappa r).

At r=2 it is nonzero, because pi<kappa<sqrt(pi²+2)<2pi. The spherical functions here follow directly from sin z/z and -i exp(iz)/z; the coefficient-one plane projection is sqrt(4pi)j0. Thus the COMPLETE trace has positive L² norm. Smooth dependence of the actual ball response on its radius and of the target surface on epsilon supplies c>0 with ||T(epsilon,empty)||>=c for small epsilon. The exterior inverse and fixed target collar justify this continuity independently of the target resonance.

Choose R_* so(8.2) is at most c/2 for |p|>=R_*. These copies cannot have T=0. All remaining rigid copies have support within R_*+a_*, regardless of their closeness to B; no inverse bound for that near family is required. Since L_epsilon is bounded below and R_epsilon tends infinity, decrease epsilon_*(C_*,k) so R_*+a_*<L_epsilon R_epsilon. Section6 excludes ALL the remaining allowed copies. This proves D with its correct quantifier: for each fixed template there is a sufficiently small epsilon threshold; there is no threshold uniform over all changing templates.

## 9. Hostile countertest: analytic parameter dependence alone is insufficient

For clarity about the decisive grading, choose fixed a>0,k0>0,b=a+pi/k0 and u0(r)=sin(k0(r-a))/r. It is positive inside the annulus, zero on its two walls, with nonzero derivative at b. Its k0² eigenvalue is the simple ground eigenvalue: after v=r u, the l=0 first interval eigenvalue is k0² and every l>0 adds a strictly positive centrifugal potential. Place a fixed point p outside r=b and let h=Re G_(B_a)(k0;x,p), with the ACTUAL outgoing inner-ball Dirichlet kernel before taking its real part. h is real analytic on a neighborhood of the closed shell, zero on the inner sphere, and has the nonzero real singularity1/(4pi|x-p|) at p.

The real analytic implicit function theorem, uniformly on the compact outer sphere where u0'(b)!=0, gives a real analytic zero graph r=b_alpha(n) for u_alpha=u0+alpha h for small alpha. It stays outside A, bounds a smooth shell, and u_alpha is an actual real Dirichlet eigenfield there. Simplicity persists by the spectral gap/continuous pullback inverse; its eigenvalue remains exactly k0². For every nonzero alpha this branch nevertheless retains its pole at the FIXED p, so no continuation radius tending to infinity is possible.

Its first graph coefficient is -h(b,n)/u0'(b), and has infinitely many harmonic degrees. Otherwise, in every sufficiently high degree h would have zero trace on both shell spheres and solve the nonresonant l>0 radial equation, hence vanish. In the shell h would then be finite-angular, and the finite radial IVPs would extend it smoothly to all real r>a. Unique continuation in the connected punctured exterior would equate that extension to h up to p, contradicting its singularity. Therefore the first shape coefficient does NOT obey a finite degree-per-order bound. This test invalidates the broad inference from analytic parameters alone, but not the actual polynomial graph proof. It is an auxiliary real-field example, not an original-unit-plane counterpair or external physical source used in the main construction.

## 10. Contributions, dependencies and first remaining arrow

The weighted spherical continuation and bandwidth principles in phases020/021/026/034 are antecedents. The new exact input is(4.4) for THIS actual analytic moving-shell branch and the resulting constructed continuation radius and full-common-support exclusion. The source-filling uniqueness interface is old, but used only after the complete continuation was proved. The all-finite-ball obstruction is the actual planar derivative application, stronger than the previous restricted operator-budget test. The remote-template estimate is a full actual two-response calculation that prevents the simplest relocation repair; its Green/outgoing tools are classical, and no priority claim is made.

Targeted primary context was inspected in Panda-Hazra, arXiv1212.1565v1, SectionII and equations(1)-(18): their bounded perturbed spherical-domain setup and finite-order boundary expansions are classical antecedents. No convergence radius or original-plane matching theorem is imported from it. The full analytic spectral projection argument and needed regularity estimates are supplied above and in AppendixI, whose Suzuki-Tsuchiya context is already specified exactly. No external theorem is used outside its hypotheses.

A fixed positive epsilon still allows common shapes beyond the proved radius, with genuinely different size/shape/response. Nothing here constructs full matching there or excludes all such geometries. Neither finite nonattainment nor support growth determines infinite-packing limits or a uniform positive trace bound. The original full class is not reduced to this shell. First unproved physical arrow: complete actual matching with a common geometry changing beyond these support/template restrictions, or a different nonperturbative shell with its true full spectral interface. Original UNRESOLVED.


# Appendix I: EXACT complete preceding statement and proof, supplied dependencies only

The following frozen statement/proof bytes are included for their carrying spectral, outgoing, matching and regularity arguments. Old operator-cost and aperture conclusions are not the NEW submission. No old verdict is a premise. New assertions A-D are in the opening statement and new core above.

# Actual second-wall cost on a finite-symmetry double-eigenvalue shell

First fix the ORIGINAL k>0 and d in S², and coefficient-one p(x)=exp(ik x·d). Choose orthonormal coordinates with third axis d, centered at0. All obstacle boundaries below are one-sided C∞; all stated physical exteriors are connected. Only scattered parts are outgoing. Complete complex far fields use the original common normalization. This is a concrete construction-subclass test, not full-class uniqueness or an exact pair.

## A. Complete spectral design, with actual scaling

In dimensionless coordinates let A0=B1 and

 B_epsilon={r n:0<=r<2+epsilon P2(n3)+epsilon² H4(n)},
 P2(t)=(3t²-1)/2, H4(n)=n1^4-6n1²n2²+n2^4.

There exists epsilon_*>0 such that for every fixed0<epsilon<epsilon_* the connected analytic shell B_epsilon\cl A0 has an isolated EXACT double Dirichlet eigenvalue lambda_xy(epsilon), and its COMPLETE complex eigenspace is the standard two-dimensional D4 representation. D4 is generated by a quarter-turn about d and reflection in the first/third coordinate plane; it has order8. This eigenspace has no invariant vector. The double eigenvalue is the branch from the first radial l=1 annular triplet and is separated from every other mode. The graph has no continuous rotation symmetry.

Set L=sqrt(lambda_xy(epsilon))/k, A=L A0, B=L B_epsilon. Then the COMPLETE Dirichlet k² eigenspace E in Omega=B\cl A has dimension2 and no D4-invariant vector. Use these ACTUAL E, N(E)={partial_nuB e:e in E}, Q=P_(N(E)perp); no projection from the undeformed shell is retained.

## B. Required trace, actual orbit access and quantitative cost

Let C be empty or any bounded smooth common obstacle separated from cl B such that the exteriors of C,A∪C,B∪C are connected; all common components remain. Let u=U_(A∪C), U_B=U_(B∪C) be the actual SAME-unit-plane responses. Put

 T=u|boundary B, F=||T||²/2, M=||u||²_Omega>0,
 J=||Q partial_nuB U_B||²/2.

The exact old equivalence T=0 iff J=0 iff equality of complete data is retained with its complete proof supplied. Define

 X_C=R³\(cl A union union_(g in D4) g cl C),
 w(x)=(1/8)sum_g u(g^-1 x), x in X_C.

Each summand is the actual A∪gC field. The average is NOT asserted to be the sound-soft field for the union obstacle. It is homogeneous on X_C and equals the SAME unit plane plus an outgoing mean at infinity. On Omega,

    ||w||_L²(Omega)<=C_shell ||T||_L²(boundary B).

If the component of X_C containing Omega reaches infinity, T!=0. Thus an exact second wall requires loss of this FINITE-ORBIT access, not loss of connectedness of any original individual exterior.

Quantitatively, let a complete annulus R<|x|<R+pi/k enclose every image solid. Suppose it is covered by J0 balls B_r(x_(a,N)), and for each a there is a chain x_(a,0),...,x_(a,N) with B_r(x_(a,0)) contained in Omega, consecutive centers at distance<=r, and EVERY B_(16r)(x_(a,j)) contained in X_C. Pad shorter chains by repeated centers. Let H be the L² norm of w on the union of these large balls and alpha=2^-N. Then

 pi/k^(3/2) <= sqrt(J0) (2 exp(10kr))²
                    H^(1-alpha) (C_shell ||T||)^alpha.

This is an actual response/access estimate for the REQUIRED T. Constants are not uniform when the finite-orbit access or corridor geometry changes. At C empty, F>0 and P_Eu=0; neither field nor shell mass is an auxiliary choice.

## C. Finite-ball angular threshold and the FULL interaction regime

Suppose C is a finite disjoint union of positive-radius balls B_(a_j)(p_j), all separated from B. Set q_j=a_j/|p_j|<1. If T=0, then

 8 sum_j (1-sqrt(1-q_j²))>=2,
 sum_j q_j²>=1/4.

Consequently q_j<=delta implies sum_j q_j>=1/(4delta). These are necessary endpoint costs, not sufficient matching conditions.

Let G_A=Phi_k+R_A be the COMPLETE outgoing inner-ball Dirichlet Green kernel, Phi_k=e^(ik|x-y|)/(4pi|x-y|). There is R0 depending on the fixed A,k such that, for all distinct remote centers |p_j|>=R0, the exact scaled several-ball operator A_a on unit spheres satisfies the following. Its diagonal is

 (A_a)_(ii)mu=int_[ e^(ik a_i|xi-eta|)/(4pi|xi-eta|)
                  +a_i R_A(p_i+a_i xi,p_i+a_i eta)]mu(eta)dS_eta,

and its off-diagonal is a_j int G_A(p_i+a_i xi,p_j+a_j eta)mu(eta)dS_eta.
Let S0 be the Laplace unit-sphere single layer, S0 1=1, and

    K_a=diag(S0^-1) A_a-I

on the product maximum H^-1/2(S²) norm defined by the standard orthonormal spherical-harmonic Sobolev weights. If k a_j<=1 and i is a center of minimum modulus, then

    ||K_a|| >= (25/144) sum_(j!=i) q_j.

In particular T=0, qmax<=1/16 and these remote/wavelength hypotheses imply

    ||K_a|| >=1575/2304>1/2.

Hence retained-ball correction in this design cannot reach the required T=0 while remaining in the previous FIXED-A full-operator sufficient Neumann regime ||K_a||<=1/2. The proof retains the complete old reaction and every inter-ball block. It is not a free-space or monopole truncation. It does not claim each newly recentered incremental solve fails, or that the actual scattering inverse ceases to exist. Indeed the finite exact system remains invertible for disjoint balls with k a_j<=1, although its inverse norm is not bounded here.

## D. Finite admissible escape and the actual remaining-wall test

The orbit-access premise is genuinely avoidable at finite legal geometry. Put R=10L,w0=L and, for n=x/|x|, define the fixed positive-aperture common obstacle

 C0={x!=0: ((|x|-R)/w0)² < b0(n)}, b0(n)=(3/4-n1)/2.

It is nonempty bounded connected smooth, separated from B; the exteriors of C0,A∪C0,B∪C0 are connected. Nevertheless C0 union R_pi C0 contains the whole sphere |x|=R, where R_pi is the half-turn about d. Thus the orbit component of Omega is bounded without degeneration of the individual geometry.

The ACTUAL trace for this C0 is still nonzero. More generally T!=0 for ANY allowed C invariant under ANY plane reflection containing the d-axis. This additional statement follows from the nonzero first azimuthal-harmonic map of the COMPLETE E on the inner sphere, not an assumption that B has that reflection: symmetry of the actual field would force its hypothetical shell eigenfield to have constant complex phase, impossible for the unit-plane response on its connected exterior.

This escape has a genuine symmetry-breaking test. Put

 b_eta(n)=b0(n)+eta n2 n3,
 C_eta={x!=0: ((|x|-R)/w0)²<b_eta(n)}.

For all sufficiently small nonzero real eta, C_eta is a fixed finite admissible one-component obstacle with the same orbit barrier and NO vertical reflection. The actual full fields obey

    ||T(C_eta)-T(C0)||_L²(boundary B)<=K |eta|

for a finite constant from this actual background and its full exterior inverse. Therefore for all sufficiently small |eta| their whole target trace is also nonzero. No small residual or near-root is asserted.

The threshold in C does not exclude such a finite non-ball escape, and D does not exclude large asymmetrical changes. The latter's full Cauchy matching is not supplied. No original-class reduction, general uniqueness, exact pair, or accumulated legal endpoint follows.

## Scope and first remaining arrow

The new terminal-facing content is a constraint on the ACTUAL needed zero trace in a concrete complete-double-eigenvalue design and an exact cumulative angular/complete-interaction threshold, followed by a finite legal orbit-blocking escape and its actual physical tests. Classical spectral perturbation, finite-group averaging, unique continuation and constant-phase exclusion are antecedents explicitly derived or supplied. The phase022 perpendicular compact-propagation mechanism is credited separately; it is not this proof's new input.

First unproved arrow: realize sufficient full Cauchy matching at a finite genuinely asymmetrical common geometry beyond the excluded fixed-background perturbative regime, with actual response and admissibility controlled. Original full problem UNRESOLVED; original formalization NOT_RUN.


# NEW DEPENDENT EXTENSION (complete statement)

# Actual spectral-parity test of finite asymmetric aperture escape

This is a new dependent statement, not a resubmission of req1. First fix the ORIGINAL k>0,d and coefficient-one plane. Use the actual A/B design from the complete supplied spectral proof: A=L B1, B=L{r n:r<2+epsilon P2(n3)+epsilon² H4(n)}, L=sqrt(lambda_xy(epsilon))/k, in coordinates with axis3=d, for fixed sufficiently small positive epsilon. Its COMPLETE Dirichlet k² eigenspace E is the exact real-standard D4 doublet, complexified. All hypotheses, gap and scaling are supplied in the proof; no old verdict is a premise. It is also EVEN under sigma(x1,x2,x3)=(x1,x2,-x3).

For each common C below, let u=U_(A∪C) be the actual fixed-unit-plane field, T=u|boundary B, F=||T||²/2, M=||u||²_Omega>0. The actual complete E,N(E),Q and B/C response determine J as before. All walls remain. T=0 is the old exact complete matching condition, not a finite projection. Only scattered parts are outgoing.

## E1. Entire finite equatorial escape interval

Put R=10L,w0=L and

 C_eta={x!=0: ((|x|-R)/w0)² < (3/4-n1)/2+eta n2n3}, n=x/|x|.

For EVERY |eta|<1/2 these are bounded connected one-sided smooth common obstacles separated from B, with the exteriors of C_eta,A∪C_eta,B∪C_eta connected. Their D4 orbit seals the middle sphere. For eta!=0 they have no vertical reflection. Nonetheless their ACTUAL whole second-wall trace is nonzero throughout this full interval. On every compact subinterval |eta|<=eta0<1/2, its L² norm has a strictly positive minimum.

The reason is not an assumed symmetry of C_eta: if T=0, the actual shell eigenfield is sigma-even, forcing equality with its horizontal reflection on the shell. The actual COMMON fluid of C_eta and sigma C_eta has a radial channel along e1 to infinity. This propagates the forced equality where both fields exist, contradicting the different incoming planes exp(ikz) and exp(-ikz). The reflected field is a deduced auxiliary comparison, not a changed incidence in the original physical claim.

## E2. Finite tilted irregular aperture: shared access can fail, but exact matching is still excluded

Let a=(sqrt(3)/2,0,1/2), t=99/100, and for every |eta|<=1/20 define

 b_eta(n)=(t-a·n)/2+eta n2n3,
 Ctilde_eta={x!=0: ((|x|-R)/w0)²<b_eta(n)}.

These are actual finite bounded connected one-sided analytic common obstacles separated from B; all three required individual exteriors are connected. For eta!=0 they have no vertical reflection. Both Ctilde_eta union R_pi Ctilde_eta and Ctilde_eta union sigma Ctilde_eta contain the whole middle sphere. Thus both the D4-average access and E1's two-field access inference are genuinely unavailable at this finite admissible escape.

Nevertheless the ACTUAL T is nonzero for EVERY parameter in this interval, with a positive minimum of its L² norm on the entire compact interval. If T were zero, spectral parity forces u=u∘sigma in the bounded common INNER pocket. Its two boundary faces meet transversely along the complete equatorial curve

 n=(cos phi,sin phi,0),
 b=(t-(sqrt(3)/2)cos phi)/2,
 r=R-w0 sqrt(b).

The angle between these actual faces is nonconstant. Whole zero traces plus the common actual field would instead force a constant rational-multiple-of-pi angle by the supplied FULL finite-boundary-order and tangent-polynomial argument. This contradiction retains both domains/sources and never assumes equality in an inaccessible component from far-field data.

The finite-order/rational-angle lemma is an exact old dependency, not a new theorem claimed by this extension. The new application is the forced relation of the actual original-plane response on a complete tilted asymmetric escape geometry. It does not exclude arbitrary asymmetric aperture shapes, multiple common components, all finite barriers, or any original general comparison class. No exact original pair is supplied.

## Scope and terminal boundary

E1 tests a whole finite asymmetric path beyond an infinitesimal response estimate. E2 then EXECUTES the loss-of-access repair and rejects that specific finite tilted irregular family by a different required physical constraint. These are data-specific nonzero complete-T conclusions, hence no J=0 endpoint in those families. No new quantitative decrease or preservation of M is claimed; M remains positive for every actual response.

First open arrow: an actual finite common geometry satisfying complete matching while avoiding both the orbit-access and forced-parity contact obstructions, with full response and admissibility control. No universal reduction to this shell or those aperture families exists. Original UNRESOLVED; formalization NOT_RUN.


# Exact preceding complete proof

# Complete proof of the finite-symmetry actual-direction cost test

Notation is as in S. Laplacian eigenvalues refer to -Delta; the scattering operator is L_k=Delta+k² and L_k G_A=-delta. Complex eigenspaces are complexifications of real ones. Obstacle normals point from solid into fluid. No actual field is continued across a solid. The appended exact outgoing foundation supplies the full exterior inverse, spherical normalization and regularity; a second appendix supplies the exact old trace/normal matching interface with its source signs. Neither old verdict is a premise.

## 1. All-mode annular spectrum and a protected exact double eigenvalue

Separation on 1<r<2 in the complete orthonormal spherical harmonics gives the one-dimensional operators

    H_l v=-v''+l(l+1)r^-2 v, v(1)=v(2)=0,

under the unitary radial substitution v=r f. The Dirichlet one-dimensional eigenvalues of -d²/dr² are n²pi². Min-max and 1/4<r^-2<1 give

 n²pi²+l(l+1)/4 < lambda_(l,n) < n²pi²+l(l+1), l>0.       (1.1)

Strictness follows because a normalized eigenfunction has positive L² mass away from the endpoints, where both potential inequalities are strict. For l=0 equality lambda_(0,n)=n²pi² holds. For l>=2 the form difference H_l-H_1 is at least [l(l+1)-2]/4, so

 lambda_(l,1)>=lambda_(1,1)+[l(l+1)-2]/4.                (1.2)

For all n>=2 the lower bound is at least4pi². Thus lambda_*=lambda_(1,1) is an isolated triplet, with only lambda_(0,1)=pi² below it and separation at least1/2 below and1 above; all higher radial modes are also separated. Completeness is not inferred from a finite angular cutoff: the spherical harmonics are complete, and the lower bound tends to infinity with l or n.

Choose a real normalized radial factor a(r) so that phi_i=a(r)n_i, i=1,2,3, are an orthonormal triplet in the annulus. The first radial eigenfunction is simple (the two-endpoint ODE Wronskian proof), and a'(2)!=0 by ODE uniqueness. A smooth radial diffeomorphism

 (r,n) -> (r+chi(r)[epsilon P2(n3)+epsilon² H4(n)],n)

with chi=0 near1 and chi=1 near2 identifies the deformed shells with the original for sufficiently small epsilon. It is real analytic in epsilon, smooth in x, and D4-equivariant. The pulled-back energy and mass forms have coefficients analytic in epsilon in every fixed C^m norm. The mass form is uniformly positive.

Here is the needed spectral reduction, rather than an unexplained multiplicity assumption. Conjugate by the square root of the positive volume density to the fixed L² space, and use a fixed positive spectral shift. The shifted Dirichlet inverse is a compact self-adjoint operator. Its resolvent on a contour separating the triplet from the remaining spectrum depends analytically in operator norm on epsilon: express the perturbed form inverse by the norm-convergent inverse of I plus its small bounded perturbation on H1_0, then compose with the compact L² embeddings. The contour integral projection P_epsilon consequently has rank3 for small epsilon, because ||P_epsilon-P0||<1 makes each projection restriction injective: P_epsilon x=0 for x in ran P0 would give ||x||<=||P_epsilon-P0||||x||, and the reverse restriction is identical. The two injections imply equal rank3. Each is an equivariant isomorphism; they are NOT asserted to be mutual inverses. The same contour argument, or min-max with the equivalent forms, excludes additional spectrum in the contour. Every operator and projection commutes with D4. Their range is therefore equivariantly isomorphic to the original span(phi_1,phi_2) plus span(phi_3).

The two-dimensional summand is the standard COMPLEX irreducible D4 representation: quarter-turn has distinct eigenvalues i,-i, and a vertical reflection interchanges their eigenlines. A complex matrix commuting with both is scalar. The one-dimensional summand is trivial. Thus the self-adjoint spectral operator on the rank3 range has two scalar analytic branches lambda_xy(epsilon), lambda_z(epsilon), the former of multiplicity2 and the latter of multiplicity1. It remains to prove they split.

For completeness the first matrix is derived from the moving whole Dirichlet boundary. Differentiating a normalized eigenbranch at0 in an Eulerian coordinate gives

 (-Delta-lambda_*)dot phi=lambda' phi,
 dot phi=-V_n partial_nu phi on the moving boundary.

Testing with each unperturbed phi_j and integrating by parts gives

 lambda' coefficients_i = -sum_j coefficients_j int_boundary V_n partial_nu phi_i partial_nu phi_j.

The same formula follows directly by differentiating the pulled-back forms, and therefore applies to every vector in the degenerate finite spectral subspace without first assuming a particular split. Only the outer boundary moves at first order, V_n=P2(n3); its area element is4dOmega. The elementary sphere moments int n_i²=4pi/3, int n_i^4=4pi/5, int n_i²n_j²=4pi/15 for i!=j follow by rotation invariance and int(n1²+n2²+n3²)²=4pi. They give

 int P2 n1²=int P2 n2²=-4pi/15,
 int P2 n3²=8pi/15,
 int P2 n_i n_j=0 for i!=j.

Hence the first matrix is

    eta diag(1,1,-2), eta=16pi a'(2)²/15>0.              (1.3)

Consequently lambda_xy=lambda_*+eta epsilon+O(epsilon²), lambda_z=lambda_*-2eta epsilon+O(epsilon²). For every sufficiently small positive epsilon they differ; by the preceding complete gap, the ENTIRE eigenspace at lambda_xy has dimension exactly2. E has no D4-invariant vector.

The graph is positive analytic and bounds a star-shaped region for small epsilon; its shell is connected and its exterior is connected. It has no continuous rotation symmetry. Indeed its centroid is0 by the coordinate sign symmetries, so any rotation axis of the bounded body passes through0. The degree2 spherical projection of its radial function is the nonzero epsilon P2(n3); a continuous axial rotation preserving this quadrupole must have axis n3. The nonzero epsilon² H4 term is not invariant under continuous rotation about that axis. No other axis is possible.

One more property of E will be used below. Take real D4-equivariant basis psi_x,psi_y of the doublet by applying the analytic projection to phi_1,phi_2 and the equivariant positive Gram normalization. In a spherical collar near the inner sphere their coefficients and all boundary derivatives depend continuously on epsilon, by local and boundary elliptic estimates applied to the pulled-back eigenfunctions. Let Lambda map an eigenfunction to the cosine and sine first azimuthal coefficients of its inner normal derivative at the equator. At epsilon=0 this maps phi_1,phi_2 to a'(1) times the coordinate basis, with a'(1)!=0. Reflection and quarter-turn show for small epsilon

    Lambda(a psi_x+b psi_y)=c_epsilon(a,b),
    c_epsilon real and nonzero.                          (1.4)

These evaluations are on the FULL inner sphere, where the fields are smooth. They do not require continuous rotation invariance of the deformed outer wall.

Scale by L=sqrt(lambda_xy)/k and orient the third axis along the original d. The eigenvalues divide by L², so the complete E is now exactly the k² doublet. The physical incident wave is still exp(ik x·d), coefficient1. In the auxiliary y=x/L coordinates it is exp(i sqrt(lambda_xy)y3), also coefficient1. An outgoing normalized scattered field s_y(y)=e^(i sqrt(lambda_xy)|y|)f_y(yhat)/|y|+O(|y|^-2) transforms to s_x(x)=e^(ik|x|)L f_y(xhat)/|x|+O(|x|^-2). Rotation merely composes the angular argument. Thus radiation, equality of complete far fields, coefficient and admissibility are preserved. No field at a different k or coefficient is silently used in S.

## 2. Actual average, reduced spectral estimate and the access obstruction

Let C satisfy S(B). For each g in D4, u_g(x)=u(g^-1 x) solves the actual A∪gC sound-soft problem with the SAME plane, since g fixes d and A. Its scattered part is outgoing and it is zero on every transformed old wall. Exterior uniqueness identifies this transformed field with that actual problem; no boundary condition for the UNION of the transformed obstacles is asserted.

All u_g are defined and homogeneous on X_C. This open set contains Omega and a neighborhood of cl Omega on the fluid side of A, because each gC is separated from B. Let w be their average. On Omega, w is D4-invariant and solves Helmholtz, with zero inner trace. The unitary group average is the orthogonal projection onto invariant functions in L²(Omega), and kills E. Therefore w is orthogonal to the complete E.

The fixed Dirichlet operator H=-Delta-k² on Omega has bounded inverse on E-perp. Explicitly its discrete real eigenbasis gives z=sum_(lambda_j!=k²) <w,e_j> e_j/(lambda_j-k²), with L² norm bounded by the inverse spectral-complement gap. The fixed elliptic graph estimate ||z||_H²<=C(||Hz||_L²+||z||_L²), with whole zero boundary, gives ||z||_H²<=C||w||. This estimate follows by flattening finitely many smooth boundary charts, tangential difference quotients and the equation for the second normal derivative; the interior estimate is Fourier cutoff. Thus partial_nu z on the whole outer wall is bounded in L² by C||w||. Green's identity, retaining the inner normal -nu_A, gives

 ||w||²=int_Omega (Hz)bar w
        =-int_boundaryB bar w partial_nuB z,             (2.1)

since z is zero on both walls, w is zero on A, and Hw=0. There is no omitted inner term. The outer trace of w is the group average of T, a contraction in L²(boundary B). Equation(2.1) yields the claimed C_shell estimate.

If T=0, u|Omega belongs to E and w=0 on Omega. If its component in X_C reaches infinity, analytic unique continuation gives w=0 on the exterior of a large ball. But w=p+s with coefficient-one p and outgoing s=O(1/r). On the ray rd this would imply exp(ikr)=O(1/r), impossible. This uses only fields where all are defined. No equality is passed through A or an image of C. At C empty the access condition holds, so T!=0. The unperturbed actual A-ball field is invariant under D4 and has zero E projection; M>0 by unique continuation and the unit plane.

The exact old T/J/data equivalence is included in the second appendix. Its matching proof glues the actual B/C field to a shell eigenfield only when BOTH zero trace and entire normal trace agree, with all C sources retained. Nothing in averaging replaces that full matching condition.

## 3. Quantitative propagation of the required actual trace

For a homogeneous w on a three-dimensional ball, W(x,t)=exp(kt)w(x) is harmonic in four dimensions. Complex harmonic functions obey the same ball-norm log convexity as real ones: expand in homogeneous harmonic polynomials, which are orthogonal on spheres. The squared ball norm is sum_l c_l s^(2l+4), c_l>=0. Cauchy-Schwarz at logarithmically equally spaced radii therefore gives

 ||W||_(B4(4r)) <= (||W||_(B4(r)) ||W||_(B4(16r)))^(1/2). (3.1)

This expansion is valid on every ball compactly inside the harmonic domain and extends to the stated radii by monotone limits if necessary; all large balls in S are contained in the source-free open set.

The upper comparison is ||W||_(B4(s))<=sqrt(2s)exp(ks)||w||_(B3(s)). The product B3(2r) times (-r,r) lies inside B4(4r), so its lower comparison is ||W||_(B4(4r))>=sqrt(2r)exp(-kr)||w||_(B3(2r)). Substituting in(3.1) yields

 ||w||_(B3(2r))<=C_r (||w||_(B3(r))||w||_(B3(16r)))^(1/2),
 C_r=2exp(10kr),                                          (3.2)

where the rounded exponential constant is larger than the calculated exp(19kr/2). Each next small ball in a chain is contained in the preceding B3(2r). With H as in S, induction gives the endpoint bound C_r² H^(1-alpha)(C_shell||T||)^alpha, alpha=2^-N. Repeated centers pad shorter chains without invalidating the estimate. Covering the exterior annulus by J0 endpoint balls gives its norm at most sqrt(J0) times this bound.

For the reverse annulus bound, use normalized Y00=1/sqrt(4pi). Its coefficient in p is sqrt(4pi)j0(kr); an arbitrary outgoing mean adds a h0^(1)(kr). With j0=sin(kr)/(kr) and h0^(1)=-i exp(ikr)/(kr), multiplication by r gives

 r w00(r)=b exp(ikr)+i sqrt(pi)/k exp(-ikr)               (3.3)

for some unconstrained complex b. On any radial interval of length pi/k the two exponentials are orthogonal. Therefore the squared L² annulus norm is at least the incoming l=0 contribution (pi/k²)(pi/k)=pi²/k³. Higher modes are orthogonal and nonnegative in this norm. This is an ACTUAL field lower bound independent of b and the other outgoing coefficients, not a monopole approximation of w. Combining with(3.2) proves S(B).

If a particular X_C component connects Omega to infinity, finite chains of the stipulated type exist: select paths to a finite cover of a compact outer annulus. Their finitely many compact images have positive distance from the closed solids, and subdivision followed by reducing a common r supplies all16r collars. This proves no UNIFORM r,N,H over moving C. Loss of finite-orbit access at a finite admissible geometry is allowed and is tested below.

## 4. Required angular covering by finite retained balls

For a ball with center p, radius a<|p|, a radial half-line intersects its closure precisely on the direction cap of angular radius arcsin(a/|p|). Its exact area is2pi(1-sqrt(1-q²)), q=a/|p|. Since B is star-shaped about0 and A is concentric, a ray missed by EVERY image ball starts in the connected shell and continues to infinity in X_C. Thus T=0 requires the union of all these caps to cover S². The union bound, allowing overlaps and repeated images, gives

    8 sum_j(1-sqrt(1-q_j²))>=2.                          (4.1)

Because 1-sqrt(1-q²)<=q² for0<=q<=1, sum q_j²>=1/4. If q_j<=delta, sum q_j²<=delta sum q_j, giving the weighted-radius lower bound. Under a strict violation of(4.1), the complement of the finite closed cap union is a nonempty open set of missed rays, not merely a formal measure-zero access curve. The necessary cost applies to the actual T=0, regardless of modal loading, mass or field norm. It is not sufficient for an orbit barrier or a second zero wall.

## 5. Convert that threshold to the COMPLETE old-background interaction operator

We first prove the required far-far remainder bound without dropping A. For fixed A and k, Phi_k(x,y) restricted to the compact boundary A has every fixed C^m norm at most C_m/|y| for remote y. Its negative Dirichlet data generate R_A(.,y) by the complete outgoing A inverse. The bounded fixed-domain inverse and regularity give trace/normal norms on a fixed enclosing sphere at most C/|y|. Green representation on that sphere, retaining BOTH its value and normal terms, gives uniformly for remote x

    |R_A(x,y)|<=K/(|x||y|).                             (5.1)

Alternatively the complete spherical expansion in the appended foundation gives the same bound. There is no truncation, and k is fixed. Choose R0 larger than the fixed enclosing sphere and16pi K. For distinct centers of moduli r_i,r_j>=R0,

 |G_A(p_i,p_j)| >= 1/(4pi|p_i-p_j|)-K/(r_i r_j)
                >= 1/[8pi(r_i+r_j)].                   (5.2)

The final inequality follows from r_i+r_j>=|p_i-p_j| and K(1/r_i+1/r_j)<=1/(8pi). For a minimum-modulus center i this is at least1/(16pi r_j).

The scaled exact several-sphere operator in S is obtained by writing the physical field as u_A plus sum_j a_j int G_A(x,p_j+a_j eta)mu_j(eta)dS_eta and imposing its WHOLE zero trace on every new sphere. G_A enforces the old A wall and full reaction. Its diagonal is the stated exact free singular kernel plus R_A, and its off-diagonal is the stated complete kernel. The original incident field enters only the actual right side -u_A(p_i+a_i xi). No independent coefficients or fields are prescribed.

S0 has eigenvalues1/(2l+1) on unit-sphere degree l: separate the harmonic inside/outside single-layer potential, match its continuous boundary value and its derivative jump, and solve the two radial powers r^l,r^(-l-1). This also shows its mean eigenvalue is1. The spectral weights define an isomorphism H^-1/2 to H^1/2 and mean projection has norm1 on each. The exact full K_a is thus well defined. Its diagonal difference and every off-diagonal are compact after S0^-1 on H^-1/2; off-diagonal smoothness follows from separation. Compactness of the diagonal Helmholtz-minus-Laplace singularity follows from its two-order softer local kernel, or the sphere harmonic eigenvalue asymptotics in the supplied foundation. This fact will be used for invertibility, not for the norm lower bound.

If f is homogeneous Helmholtz on a neighborhood of a closed ball, its full spherical average about the center solves m''+2m'/r+k²m=0 with m(0)=f(center),m'(0)=0. Hence the EXACT average is j0(kr)f(center). Apply this identity in each variable to G_A on two disjoint spheres, each separated from A and the other closed ball. With a constant density1 in block j, the mean of the off-diagonal output in block i is

    4pi a_j j0(k a_i)j0(k a_j)G_A(p_i,p_j).              (5.3)

S0^-1 preserves this mean. The remainder R_A satisfies the same local homogeneous equations, so it is included in(5.3); no addition theorem for free space has replaced it.

Set the input in minimum-center block i to0. In every other block choose a constant of modulus1 whose phase makes the scalar in(5.3) positive real. All input H^-1/2 norms are sqrt(4pi) in the chosen common spectral convention. The norm of output i is at least sqrt(4pi) times its mean modulus. Therefore the operator norm is at least the sum of absolute values in(5.3). For0<=t<=1, j0(t)=sin(t)/t>=1-t²/6>=5/6, including t=0 by continuity. Combining with(5.2) gives

    ||K_a|| >=(25/144)sum_(j!=i) a_j/r_j.               (5.4)

The input i=0 means no diagonal cancellation was silently assumed; the lower bound holds for the whole operator with every other block present. At T=0 and qmax<=1/16, (4.1) gives sum q_j>=4 and the omitted q_i is at most1/16. Thus(5.4)>=25*63/(144*16)=1575/2304>1/2.

This shows a REQUIRED finite departure from the precise global fixed-A Neumann regime, rather than only a lower bound for the response of an arbitrary test vector. It does not identify sum radii with a free-space guess for the inverse, and it does not exclude recentering a sequence of local solves at changing backgrounds.

To make the limit explicit, the physical inverse need not cease to exist at this threshold. The finite scaled system is identity plus compact after S0^-1. If its homogeneous density generated a potential zero on all new spheres, then it is zero outside A and the balls by connected-exterior outgoing uniqueness, with zero A boundary already enforced. Inside each new ball it is a homogeneous solution with zero Dirichlet trace. The first Dirichlet eigenvalue of a radius-a_j ball is pi²/a_j², so k a_j<=1<pi excludes interior resonance. The potential is therefore zero inside each ball too. Its derivative jump gives every density zero. Fredholm index0 now gives invertibility. Exceeding1/2 is loss of the uniform sufficient perturbation estimate, not a physical singularity or nonexistence theorem. There is no asserted bound on the inverse norm after it is crossed.

## 6. A finite orbit barrier with connected individual exteriors

For R=10L,w0=L set b0(n)=(3/4-n1)/2. The set C0 is supported in a fixed annulus near R, since -1/8<=b0<=7/8. On its boundary define F(r,n)=((r-R)/w0)²-b0(n). At a boundary point with r!=R the radial derivative is nonzero. If r=R, then n1=3/4 and the tangential gradient of n1 on S² is nonzero. Thus grad F!=0 on the entire compact boundary: it is analytic, one-sided and has no rim corner. This checks BOTH radial faces and their joining rim, not a cut-out shell with unrounded edges.

The angular base {b0>0}=S²\{n1>=3/4} is connected, with interval radial fibers. Thus C0 is connected. Its exterior is connected: points at angles with b0<0 have a full radial channel. At b0=0 the midpoint r=R is on the wall and is NOT fluid; every actual fluid point on that ray has r<R or r>R and can move radially to the respective inner/outer free region. At b0>0 each fluid point is likewise on the inner or outer side of its closed radial fiber and connects to the corresponding free region. These two regions connect through the positive angular aperture n1>3/4. The same paths work after adding A or B, because both are star-shaped and contained strictly inside R-w0, and their own exteriors within that inner region are connected. The obstacle C0 is strictly separated from B for small epsilon. All boundaries are compact smooth, at finite fixed positive aperture and thickness.

For every n, b0(n)+b0(R_pi n)=3/4>0. Hence at least one of the two obstacles contains Rn in its OPEN interior. Their union contains the whole separating sphere |x|=R. Since Omega is inside it, its X_C0 component cannot reach infinity. This gives the promised exact hostile countertest to any inference of orbit access from individual admissibility, or of actual geometric degeneration from loss of that orbit access.

## 7. Test the ACTUAL response at the finite escape

Let sigma be reflection in ANY plane containing the d-axis, and suppose C is sigma-invariant. A and the original plane are sigma-invariant. Then by actual exterior uniqueness u(sigma x)=u(x) throughout G_(A∪C). No such symmetry is assumed for B if sigma is not in D4.

Suppose nevertheless T=0. The complete shell field is e=a psi_x+b psi_y in the real basis from(1.4). On the inner sphere, the normal derivative of the actual u is sigma-invariant. Its first azimuthal-harmonic coefficient vector is therefore fixed by the ordinary two-dimensional reflection in angle phi0 of that vertical plane. Formula(1.4) makes this vector c_epsilon(a,b), with c_epsilon nonzero real. The fixed space of this real reflection, complexified, is one complex dimension and is spanned by a real vector (cos phi0,sin phi0). Hence (a,b)=c(v1,v2), c complex and (v1,v2) real. The ENTIRE shell field e, not only its first harmonic, is c times a real eigenfunction.

If e=0, unique continuation already contradicts the incident plane. Otherwise choose the phase of c. The imaginary part of the phase-rotated actual u vanishes on Omega and hence everywhere in its connected actual exterior. Along x=rd outside a large ball, however, u(rd)=exp(ikr)+O(1/r). For any fixed phase theta choose r_n tending to infinity with kr_n-theta=pi/2 modulo2pi. Its imaginary part tends1, contradiction. This is the classical original-plane constant-phase test, now applied via the genuinely complete finite-doublet inner map. No reflection of an eigenfunction through an inaccessible outer solid was used.

C0 has the first/third-plane reflection, so its actual T is nonzero even though orbit access fails. More generally this rules out every allowed C with any vertical reflection, not arbitrary C. This is the executed full physical test of the finite aperture, not a conclusion from a closed eigenvalue alone.

## 8. Break that symmetry at finite geometry and test what survives

For b_eta=b0+eta n2n3, the regular level-set boundary from section6 persists for small eta by compactness and the nonzero gradient. The smooth vector field -partial_eta F_eta grad F_eta/|grad F_eta|², cut off in a fixed tubular neighborhood, integrates to ambient diffeomorphisms identifying the nearby boundaries; it is identity near A,B and infinity. This preserves one-sidedness, components, separation and all individual exterior connections. Also b_eta(n)+b_eta(R_pi n)=3/4 exactly, so the same finite orbit barrier remains.

There is NO vertical reflection symmetry for eta!=0. If such a reflection preserved C_eta, it would preserve the positive radial fibers and hence b_eta on the open set where b_eta>0. Analytic continuation on S² would give equality of the entire polynomial restriction. Its degree1 spherical harmonic is -n1/2, so the vertical plane must contain the first axis, namely the first/third plane. But that reflection changes the sign of the degree2 n2n3 term, impossible for eta!=0. Thus this is a genuine symmetry-breaking escape, not merely rotation of the old round aperture.

It still does not instantaneously supply a physical zero. Here is the actual response bound. Truncate outside all moving solids by a fixed sphere and impose the COMPLETE outgoing DtN there. Pull back the full zero-boundary solution using the above diffeomorphism, which is identity at the outer sphere and near B. The forms satisfy ||A_eta-A0||_(H1->H^-1)<=C|eta|; the incident boundary load at the outer sphere is exactly fixed. The fixed exterior form A0 is invertible by the appended foundation. If ||A0^-1(A_eta-A0)||<=1/2, the Neumann inverse gives

 ||u_eta pulled back-u0||_H1 <=2||A0^-1|| C|eta| ||u0||_H1.

Restriction and the trace theorem on the fixed interior surface B (or local homogeneous regularity in its collar) imply the stated ||T_eta-T0||_L²<=K|eta|. Both responses include every C/A interaction and the same unit incident load; this is not a fixed scattered-field fit. Since ||T0||>0, choose |eta|<||T0||/(2K) in the established interval to retain ||T_eta||>=||T0||/2>0.

No claim is made about larger symmetry-breaking changes. The upper bound uses the actual fixed-background inverse, not a uniform estimate over arbitrary shapes. This test shows that a finite legal orbit barrier exists, that a round version is physically excluded, and that a genuinely broken-symmetry small deformation remains excluded by actual continuity. It supplies no near-root and does not prove that all finite asymmetric barriers fail.

## 9. Source accounting, old/new contribution and first open line

Every total field in this proof is the actual unit-plane response on its own connected exterior. Its zero extension across its own solids would retain the solid-outward normal source on every old/new wall. We never form such an extension to infer source removability. The average w is used only on the intersection fluid, with all differing boundary sources outside that domain. The Green reaction in(5.1) and every term in the exact several-ball system are retained. Where nonzero trace differences are represented on an auxiliary sphere, both single and double layer terms are included. Q always belongs to the actual scaled complete shell and is not frozen under a later shell change.

The phase022 perpendicular-normal compact-propagation argument predates phase063; its full relevant proof was checked and credited in CONTRIBUTION_CORRECTION. The earlier phase063 quantitative and nonlinear extension concerns arbitrary compatible residuals. The present proof instead derives a cost forced by the required ACTUAL T=0 on an explicitly constructed non-simple shell. It excludes a fixed-background retained-small-ball response regime, not every incremental controller or physical comparison geometry.

The supplied old full outgoing proof and exact T/J matching interface close the background dependencies. The spectral contour, finite-group, annulus, cap and exact two-sphere-mean arguments above supply the new carrying steps in full. Public primary context was checked against Suzuki–Tsuchiya, arXiv2309.00273v1, Theorem1 and its proof via Theorems10/12 and Lemma11: on the paper's differentiably pulled-back bounded-domain energy/mass forms, a multiple eigenvalue's first one-sided derivatives are the eigenvalues of the restricted matrix dot A-lambda dot B in a mass-orthonormal basis. Here the smooth all-Dirichlet analytic deformation meets those hypotheses; the needed matrix and exact D4 multiplicity are independently derived in section1. That bounded spectral theorem contains no scattering, positive shape control or endpoint result. No uninspected Runge bound, published full-class inverse claim, or old verdict is imported.

First unproved terminal line: full actual Cauchy matching at a finite sufficiently asymmetrical common geometry after leaving the excluded global small-perturbation regime, while controlling the actual response and all admissibility. The proof neither constructs that geometry/field pair nor proves every such candidate impossible. Original UNRESOLVED.


# NEW DEPENDENT PARITY AND FINITE-ESCAPE PROOF

# Complete new proof: actual parity through and beyond finite orbit blocking

The exact complete spectral design proof, outgoing foundation and finite-boundary-order proof are appended. They are arguments, not verdict premises. The current proof supplies every additional geometry and actual-field arrow. The unchanged original unit plane is exp(ikz), where z is the coordinate along fixed d.

## 1. What the COMPLETE spectral doublet forces

The whole shell is invariant under the horizontal reflection sigma, since P2(n3) and H4(n) are even in n3. Its pulled-back spectral projector commutes with sigma. At epsilon=0 the xy pair a(r)n1,a(r)n2 is sigma-even. Its rank2 continuation under the complete isolated spectral projector remains in the even subspace, and spans the complete double eigenspace for all sufficiently small positive epsilon. Thus sigma acts as identity on E, not merely on a selected eigenfunction. Scaling/rotation back to the original fixed k,d preserves this statement.

For any admissible common C, T=0 implies that the ACTUAL u restricted to Omega belongs to E, by its homogeneous equation and whole A/B traces. Therefore

                 u(x)=u(sigma x), x in Omega.                (1.1)

The reflected field u(sigma x) is the actual A∪sigma C response for incidence exp(-ikz), by exterior uniqueness and covariance; only its scattered part is outgoing. Equation(1.1) is deduced from the actual required endpoint, not from auxiliary incident data, an independently chosen cavity field or equal far fields in a buried pocket.

On any connected component of R³\(cl A union cl C union sigma cl C) meeting Omega, the two fields are actually defined and homogeneous. Analytic unique continuation propagates(1.1) there. If this component reaches infinity, subtracting their outgoing asymptotics would make exp(ikz)-exp(-ikz)=O(1/r) on all distant points. On z=r with kr=pi/2 modulo2pi this has modulus2, contradiction. No equality across any solid is used.

## 2. The full equatorial interval remains admissible

Let b_eta=(3/4-n1)/2+eta n2n3. Its ambient gradient is (-1/2,eta n3,eta n2). A critical point on S² satisfies

 -1/2=lambda n1, eta n3=lambda n2, eta n2=lambda n3.

If (n2,n3)!=(0,0), these equations force lambda=±eta (also covering one of n2,n3 zero when eta!=0), whence |n1|=1/(2|eta|)>1 for |eta|<1/2. For eta=0 the critical points are directly ±e1. Therefore only ±e1 are critical, with values -1/8 and7/8. In particular0 is a regular value throughout the interval. The compact family on each closed parameter subinterval has a smooth isotopy of its regular level0, from the original cap boundary at eta=0. The negative region remains a disk and the positive base its connected complement. The same can also be seen from the absence of any other critical level.

The spatial boundary F_eta(r,n)=((r-R)/w0)²-b_eta(n)=0 is regular: away from r=R its radial derivative is nonzero, and at r=R its angular gradient is nonzero. Its radial fibers lie in a fixed annulus, since b_eta<=7/8+1/4=9/8 and hence r>=R-w0 sqrt(9/8)>8L. The outer shell B remains inside3L after decreasing the initially chosen epsilon_* if necessary. All C_eta walls are therefore separated from B. Smooth ambient isotopy, identity near A/B and infinity on compact parameter ranges, preserves connectedness of C_eta and all individual exteriors; the base eta=0 has the explicit radial aperture paths given in req1's proof. Equivalently each inner fluid region reaches the outer one through its open angular disk, while every other fluid point connects radially to one of those regions.

b_eta(n)+b_eta(R_pi n)=3/4, so the finite D4 orbit blocks the middle sphere. Yet b_eta(e1)=-1/8 for every eta. Consequently the ray e1 is fluid for both C_eta and sigma C_eta at all radii. It joins Omega, outside the inner A ball, to infinity. Apply section1: T(C_eta)!=0 throughout |eta|<1/2.

For eta!=0, the degree1 part of b_eta is -n1/2, so a vertical reflection preserving C_eta would have to be the first/third plane; it reverses the nonzero n2n3 term. To justify using the whole polynomial, equality of the obstacles implies equality of their positive radial fibers on an open angular set, hence equality of the real-analytic b functions everywhere. Thus the field conclusion is not an unnoticed geometric vertical symmetry.

Finally, actual exterior responses vary continuously on any compact subinterval. Pull back the full exterior form to the fixed domain locally in parameter, identity near B and the outer radiation sphere. The coefficient difference is small in H1-form norm; the actual outgoing inverse at that parameter is bounded and has no kernel by the appended foundation. Its local inverse is continuous by a Neumann perturbation. Cover the compact parameter interval by finitely many such neighborhoods. The complete B traces are therefore continuous in L². A continuous strictly positive trace norm attains a positive minimum on the compact interval. No uniform lower bound at the possibly degenerating endpoints eta=±1/2 is asserted.

## 3. Execute the finite tilted escape with both access routes blocked

Now a=(sqrt(3)/2,0,1/2), t=99/100, b_eta=(t-a·n)/2+eta n2n3, |eta|<=1/20. If b_eta(n)<=0 then

 a·n>=t-|eta|>=47/50,
 |n-a|<=sqrt(3)/5.

It follows that n1>=3sqrt(3)/10>0 and n3>=1/2-sqrt(3)/5>0. Thus the entire closed aperture lies strictly in the positive first and third hemispheres. In particular it is disjoint both from its horizontal reflection and from its half-turn about d. On every direction at least one of b_eta(n),b_eta(sigma n) is strictly positive, and likewise for R_pi. Hence each corresponding union contains the OPEN whole middle sphere |x|=R. This is a finite barrier, not a zero-aperture limit.

The angular level0 is regular uniformly on this compact parameter interval. Here is a quantitative check without an assumed cap shape. Every zero lies in the geodesically convex cap a·n>=47/50. On that cap the spherical Hessian of -a·n/2 is (a·n)/2 times the tangent metric, at least47/100. The spherical Hessian norm of n2n3 is at most2: its Euclidean Hessian has norm1 and subtracting (2n2n3) times the tangent metric contributes at most1. Hence Hess_S b_eta>=37/100 on that cap. If a zero were a critical point, integrating this positive Hessian on the cap geodesic to a would imply b_eta(a)>=0. But b_eta(a)=(t-1)/2=-1/200. Contradiction. The negative set is nonempty and geodesically convex inside the cap; regularity and the compact isotopy from eta=0 identify one disk aperture.

As before, the complete spatial boundary F_eta=0 is regular, including its radial-face joining rim. The bound b_eta<= (t+1)/2+1/40<21/20 keeps all fibers in R±w0 sqrt(21/20), separated from B. Connectedness and all individual exterior paths follow from the single aperture and radial fibers, or its smooth ambient isotopy. For eta!=0 there is no vertical reflection: its degree1 part is -a·n/2. A plane through the third axis fixing that part must contain a and is the first/third plane, which reverses n2n3. Thus this is a genuine finite asymmetric escape from the earlier access/reflection assumptions.

The two-field common INNER pocket is explicit even though the union is not a smooth obstacle. Define

 b_*(n)=max(b_eta(n),b_eta(sigma n))>0,
 H={r n:L<r<R-w0 sqrt(b_*(n))}.

It is connected, contains Omega, and is entirely outside both Ctilde_eta and sigma Ctilde_eta as well as A. The whole middle sphere separates it from infinity. We need no C1 assertion for its boundary: it has transverse edges. If T=0, section1 gives u=u∘sigma on H by ordinary interior unique continuation. This is an actual bounded-domain equality forced from Omega, not an inferred equality in an inaccessible cavity from far fields.

## 4. The actual inner-face angle is variable

b_eta(n)-b_eta(sigma n)=n3(-a3+2eta n2). Since a3=1/2 and 2|eta|<=1/10, the second factor never vanishes. Thus the inner faces intersect exactly on n3=0, where

 n=(cos phi,sin phi,0), b=(t-a1 cos phi)/2>0,
 r=R-w0 sqrt(b).

This is a complete smooth connected equatorial curve, well outside B. The common inner pocket H approaches every one of its points from a genuine fluid wedge. Normals of the two level surfaces, up to the same harmless orientation convention, are

 N_+=H0+V e3, N_-=H0-V e3,
 H0= -2sqrt(b)/w0 n + a1/(2r)(e1-n1 n),
 V=(a3/2-eta sin phi)/r.

Here H0 is horizontal, nonzero because its radial term is nonzero, and V>0. The two planes are therefore transverse everywhere. At phi=0 and phi=pi the tangential horizontal term vanishes and eta sin phi=0, giving

 |V|/|H0|=a3 w0/(4 r sqrt(b)).                       (4.1)

The b values at these two points are distinct, with b(0)<b(pi)<1. The function r sqrt(b)=R sqrt(b)-w0 b is strictly increasing on this range, since R=10w0. The angle theta=2 arctan(|V|/|H0|) between N_+ and N_- consequently has different endpoint values at0 and pi. It is continuous along the whole closed transverse curve, and is nonconstant. Choosing the opposite normal on both inner solid faces does not change their dot product; replacing by the supplementary plane angle would likewise preserve nonconstancy.

## 5. Why the forced physical equality cannot meet this edge

Suppose T=0. On H the two ACTUAL fields u and u∘sigma agree. Each is smooth up to its own complete Ctilde or sigma Ctilde wall and zero there. At every edge point choose smooth local extensions through each of those walls only to represent their boundary jets; such an extension is NOT claimed to solve Helmholtz on the solid side. Equality in the common fluid wedge implies equality of all their boundary derivatives by approach from that wedge.

The real part of u is nonzero on every interior open subset of its connected physical exterior. Otherwise unique continuation would make it zero everywhere, contradicted by Re u((2pi n/k)d)=1+O(1/n). The complete finite-boundary-order lemma appended from phase033 therefore provides a finite least nonzero jet at every point of its zero C wall. Its proof, including the signed boundary frequency term and the harmonic lift, is reproduced in full; no analytic boundary extension is assumed or needed.

Let P_m be that nonzero leading homogeneous real Taylor polynomial at one edge point. True-side Helmholtz and boundary limits give Delta P_m=0. The two whole zero wall traces and the equality of jets make P_m vanish on both tangent planes. Let their intersection be the z'-axis and write P_m=sum_(j=0)^m z'^j p_j(x',y'). For the largest j with p_j nonzero, harmonicity gives Delta_(x',y')p_j=0, since the next coefficient is absent. Each tangent plane is a line times the z'-axis, so p_j vanishes on both lines. Its degree must be positive. A real homogeneous harmonic polynomial of degree n in two dimensions is rho^n(A cos nphi+B sin nphi). Two distinct zero lines therefore have angle an integer multiple of pi/n. Thus the normal angle theta at every point of the edge lies in pi Q intersect(0,pi).

The continuous image of the connected edge in a countable subset of R must be a point. This forces constant angle, contradicting section4. This is precisely the old finite-order/contact mechanism, now applied to the NEW actual relation forced by the complete spectral parity and the explicitly constructed bounded pocket. It does not require same incident direction for the reflected comparison, far-field equality, analyticity through solids, or access from this pocket to infinity.

Therefore T!=0 for every |eta|<=1/20 in the tilted family. The fixed positive-aperture compact smooth family has continuous actual B traces by the same full-form inverse argument used in section2; its positive minimum follows. M remains positive, and the old exact matching equivalence rules out J=0 in these families too. No rate for J or additional mass preservation is inferred.

## 6. Limits, repairs and the genuinely new input

The first proposed repair was to block D4-orbit access at finite geometry. That is possible and remains possible. The next actual test found a forced horizontal parity relation even though the physical geometry can be vertically asymmetric. The equatorial escape retains a two-field channel and fails. Tilting the aperture makes that channel disappear at finite geometry, so a global continuation argument there would be false. We preserved this failed arrow and instead used the bounded actual pocket and variable transverse angle, with its complete old finite-order proof. This excludes the stated tilted family, not all bounded corner pockets or all asymmetric apertures.

The relevant new physical input is the COMPLETE doublet's parity and the actual reflected-response relation under the required T=0. The spectral matrix, original-plane phase obstruction, finite-boundary-order lemma and rational-angle algebra are antecedents, not newly claimed discoveries. No source is erased, no arbitrary auxiliary eigenfield is realized and no unchanged old theorem is resubmitted as the new claim.

An arbitrary finite common geometry could block every needed comparison domain and arrange different or nontransverse contacts. Nothing here reduces the full original class to these examples. A complete original physical root is still absent. First unproved arrow: full matching at a finite admissible common geometry avoiding the proved access/parity/contact obstructions, with actual response control. Original UNRESOLVED.


# COMPLETE DEPENDENCY: Complete old outgoing foundation

# F. Complete outgoing and variational foundation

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





# COMPLETE DEPENDENCY: Complete old matching with explicit G_D namespace repair

In THIS appendix D=A union C and G_D is its COMPLETE outgoing Dirichlet Green kernel, constructed by the full fixed-obstacle inverse below. It has zero value on every A/C wall and L_k G_D=-delta. This differs from the A-ONLY G_A used in new section5. The old source label G_A is explicitly renamed G_D in the following whole argument; no source or boundary is dropped.

## 0. Physical scope and the retained old matching interface

For the fixed background D=A∪C, the actual total field u=p+s is smooth to every wall, zero on them, and s is outgoing. The analogous actual B∪C field is U_B. Since Ω is an open subset of connected G_D, M=0 would imply u=0 there and then throughout G_D by unique continuation; this contradicts p+O(1/r) at infinity. Thus M>0. The complete shell eigenspace E is finite dimensional by compact Dirichlet resolvent and smooth by elliptic regularity. Its normal-trace map to ∂B is injective by zero Cauchy continuation from an outer boundary patch and connectedness of Ω. No simplicity is assumed.

For reference, the exact old interface is F=0 iff J=0 iff equality of complete far fields. If F=0, the already defined u in Ω belongs to E; outside B∪C it solves the same Dirichlet problem as U_B, so equals U_B there. Normal matching gives G∈N(E), hence J=0 and equal data. Conversely if G∈N(E), choose φ∈E with ∂ν_Bφ=G and glue φ inside Ω to the actual U_B outside B∪C. Both B values are zero and both derivatives in the SAME solid-outward ν_B agree. Distributional testing produces no B source; elliptic regularity and exterior uniqueness identify the glued field with u. It is zero on every A/C wall and has the same unit plane plus outgoing scattered part. Thus F=0. Equality of complete data conversely gives equality only on the connected exterior of B∪C, which suffices to infer zero B trace of u. No continuation through a solid was used.

The previously author-only TRACE_BRIDGE can also be checked directly. Write P=I-Q, let φ_P∈E have ∂ν_Bφ_P=PG, and glue φ_P to U_B as above without assuming normal matching. The resulting w0 has continuous zero B value and derivative jump z=QG, hence Lw0=zδ_B on the actual exterior of A∪C. The full background single layer e=∫_B G_D(.,y)z(y)dS_y has Le=-zδ_B and zero A/C values, and is outgoing. Therefore w0+e=u, by exterior uniqueness, and T=trace_B e. This is genuine source cancellation of two displayed opposite B distributions. It does not remove the A/C normal sources or give a uniform moving-C bound. The new construction below works directly on T and does not assume such a bound.



# COMPLETE DEPENDENCY: Complete old finite-boundary-order proof

## Carrying finite-order lemma, reproduced in full

## Lemma 1: finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.


