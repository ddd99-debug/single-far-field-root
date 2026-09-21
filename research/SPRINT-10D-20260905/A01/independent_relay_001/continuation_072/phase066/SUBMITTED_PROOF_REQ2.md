# Complete proof: finite response, whole-wall error and actual cost

## 0. Convention, dependencies and contribution boundary

All unbarred form pairings below are complex bilinear. The outgoing far field convention is s(x)=exp(ik|x|)f(x/|x|)/|x|+O(|x|^-2). A total field is never called outgoing. All fields and derivatives designated physical solve the complete current exterior problem. We use the appended complete outgoing foundation F (the exact phase039/F text): full sphere DtN, compact-perturbation inverse, fixed smooth-domain regularity, Rellich, analytic unique continuation and complete far-field expansion. No old verdict is a premise. The scalar complement construction and actual plane evaluation, the fixed-A/B mass selection, and the qualitative simple-shell obstruction are antecedents; their needed arguments are given explicitly here. The new estimates are the complete leakage rate, actual finite-amplitude/trace and tuning-cost comparison, and the data-specific access/preparation cost. No complex-pole resonance theorem is invoked.

## 1. Full spectral and physical geometry checks

Set b=a+pi/k, h=a+2pi/k. On a spherical shell, expansion in the full real orthonormal spherical harmonics and setting v(r)=r u_l(r) gives the Dirichlet operator -v''+l(l+1)v/r^2 on its radial interval. For a<r<b its first eigenvalue is k^2, with one-dimensional eigenspace spanned by sin(k(r-a))/r: the interval Poincare inequality is strict for higher radial modes, and the angular potential is strictly positive for l>=1. The second full eigenvalue is separated from k^2 by a positive gap. On a<r<h, the radial second eigenvalue is k^2. It is simple in the FULL spectrum for sufficiently small fixed a>0, as follows.

If ka<1/20 and pi<16/5, then k^2 h^2<42, excluding all l>=6 by the positive angular energy. For 1<=l<=5 the radial determinant is j_l(ka)y_l(kh)-y_l(ka)j_l(kh). Dividing by -y_l(ka) and letting a decrease to0 gives j_l(2pi), because j_l(t)/y_l(t)->0. The base sin/cos formulas and recurrence f_(l+1)=(2l+1)f_l/t-f_(l-1) give, at t=2pi,

 j_1=-1/t, j_2=-3/t^2, j_3=(t^2-15)/t^3,
 j_4=(10t^2-105)/t^4, j_5=(-t^4+105t^2-945)/t^5.

All are nonzero: 36<t^2<1024/25, and the last numerator exceeds -(1024/25)^2+105*36-945>0. The elementary bounds 3<pi<16/5 follow, for example, from Machin's identity and the first two alternating arctangent terms. The small-argument asymptotics j_l=t^l/(2l+1)!!+O(t^(l+2)), y_l=-(2l-1)!!t^(-l-1)(1+O(t^2)) follow from the same recurrence. Thus a fixed sufficiently small positive a avoids every remaining determinant zero. No angular truncation has been made. The normalized real mode phi in S has full-cavity norm1, half-cavity mass1/2, and zero complete trace at b. Its full-space zero extension is H1.

Write Delta=L-h and H(r,mu)=(r-h)(L-r)(1-mu). For 0<epsilon<Delta/4, H=epsilon^2 is a compact smooth positive level in h<r<L. Off the axes its angular derivative is nonzero. The north axis has H=0, while on the south axis the only radial critical value is Delta^2/2, different from epsilon^2. This verifies smoothness and one-sidedness also at the axes. The solid is connected: moving toward the south increases H, and then moving radially toward the midpoint increases H. Fluid directions at each radius form an open north cap or the entire sphere. They join the north radial passage and the outer region. The cavity with A or B removed connects to that passage. Thus all four relevant exteriors are connected. H_sigma is a smooth radial diffeomorphism for sufficiently small fixed |sigma|<=sigma_0; it fixes A and a neighborhood of B, fixes a neighborhood of S_L and infinity, and has uniformly bounded derivatives/inverse derivatives. It sends S_h to S_(h+sigma). Shrink sigma_0 to keep h+sigma>b with a fixed margin. The same paths and all boundary conditions survive this diffeomorphism and rotation. No limiting closed shield is used as a positive-parameter obstacle.

## 2. Exact full outgoing operator and its complement inverse

Fix R>L and use the single ambient Hilbert space H1(B_R) with zero extensions through the actual reference solids. Put V_epsilon={v:v=0 a.e. on A union C_hat_epsilon} and V_0={v:v=0 a.e. on A union {h<r<L}}. Smooth trace and zero-extension facts identify V_0 with H_0^1(a<r<h) plus the exterior annulus L<r<R with zero inner trace. V_0 is contained in every V_epsilon. Any weak H1 limit of bounded v_n in V_epsilon_n, epsilon_n->0, lies in V_0: compact subsets of h<r<L off the north axis are eventually solid, and the axis has zero volume. This is a statement about spaces, not physical continuation through a solid.

Let J_sigma=det DH_sigma, A_sigma=J_sigma DH_sigma^-1 DH_sigma^-T. On the entire ambient space define the symmetric bilinear form

 B_sigma(u,t)=int (A_sigma grad u dot grad t-k^2 J_sigma u t)
                       -<D_k gamma u,gamma t>_(S_R),                 (2.1)

where D_k is the COMPLETE outgoing sphere DtN. Its bilinear symmetry follows by expansion in real spherical harmonics. Its reference D_0 has entries -(l+1)/R. Define the associated SESQUILINEAR form a_sigma(u,t)=B_sigma(u,conjugate(t)). Its reference form with gradient part A_sigma and -D_0 is uniformly coercive on the entire H1 ball: gradients control functions modulo constants and the positive outer trace term controls constants, as proved in F by compactness. The difference from a_sigma is compact H1 to its conjugate dual, by the compact volume embedding and the complete decaying tail of D_k-D_0. These statements are uniform in small sigma and independent of moving neck charts. Restriction of this SESQUILINEAR form to any closed complex subspace is Fredholm of index zero. For the displayed BILINEAR equations the equivalent assertion is used ONLY on closed conjugation-invariant subspaces: conjugating the test is then a bijection of the test space. Every V_epsilon and W_epsilon below, including their zero limits, is conjugation invariant because the solids and phi are real. No Fredholm assertion is made for a bilinear restriction on an arbitrary non-conjugation-invariant subspace.

Let ell(v)=int_(a<r<h) phi v and W_epsilon=V_epsilon intersect ker ell, W_0 similarly. The restriction at sigma=0 to W_0 is invertible: a cavity null vector also annihilates the missing phi test by the eigenfunction equation, hence is a multiple of phi and zero by ell=0; the outer block is zero by outgoing filled-ball uniqueness. There is a uniform inverse on W_epsilon at0. Otherwise take norm-one approximate null vectors along epsilon_n->0. A weak limit lies in W_0, annihilates every fixed W_0 test (contained in each W_epsilon_n), and is zero. Testing each approximate equation against its conjugate, compactness of the remainder and coercivity then contradict norm one. Index zero gives surjectivity. A small norm perturbation in sigma gives a uniformly bounded complement inverse throughout |sigma|<=sigma_0, after reducing sigma_0. Parameter derivatives of that inverse of every fixed finite order are uniformly bounded by differentiating the inverse identity. This is NOT a uniform inverse of the full resonant exterior problem.

Define the moment-one lift w_epsilon,sigma=phi+v, v in W_epsilon, by B_sigma(w,t)=0 on W_epsilon, and z_epsilon(sigma)=B_sigma(w,phi). Then

    ell(w)=1,   B_sigma(w,t)=z_epsilon(sigma) ell(t) for ALL t in V_epsilon. (2.2)

The same construction on V_0 gives w_0,sigma, z_0(sigma). Its outer block vanishes; its cavity block is real, smooth up to both boundaries, and smoothly dependent on sigma. It has an actual volume source z_0 phi in the pulled-back equation. At0, w_0,0=phi and z_0(0)=0. Uniform elliptic regularity on this FIXED smooth cavity, applied also to parameter derivatives, bounds its conormal traces at h in every required finite order.

The exact first derivative is

 z_0'(0)=int [(div V)(|grad phi|^2-k^2 phi^2)-2 grad phi dot DV grad phi]
        =-int_(S_h)(partial_r phi)^2=:-c_0<0.             (2.3)

Terms differentiating w vanish by the eigenfunction identity and ell(w')=0. To verify the boundary formula directly, integrate the divergence of V(|grad phi|^2-k^2 phi^2)-2(V dot grad phi)grad phi. The interior remainder is a multiple of Delta phi+k^2 phi=0. On Dirichlet walls the gradient is normal; V=0 at A and V dot nu=1 at h, giving (2.3). In this normalization c_0=4pi N^2 k^2>0, N=sqrt(k)/(2pi). There is no whole-cavity scaling assumption w_0,sigma=phi for nonzero sigma. Shrink sigma_0 so z_0' is negative and bounded away from zero throughout the interval.

## 3. A full leakage trace estimate and both retained sources

Put eta=epsilon^(1/3). For every t in V_epsilon,

 ||gamma_h t||_L2(S_h)+||gamma_L t||_L2(S_L)<=C eta ||t||_H1(B_R). (3.1)

Here is a proof on the actual zero-extension space. Split each sphere into the north cap of angular radius delta and its complement. Outside the cap, 1-mu>=c delta^2. At a uniform radial distance s_*=C epsilon^2/delta^2 inside the shell from either h or L, H>epsilon^2, provided s_* is small; the function is zero there for almost every radial slice. The one-dimensional fundamental theorem and Cauchy--Schwarz give the outside-cap squared trace at most C s_* ||grad t||^2. On the cap, its area is O(delta^2) and the fixed-sphere trace H1->L4 gives L2 norm at most C delta^(1/2)||t||_H1. This trace estimate follows in a flattened collar by integrating the normal derivative of a cutoff times |t|^4 and using Holder with the three-dimensional H1->L6 inequality; the latter follows from the usual Euclidean Sobolev inequality after a fixed extension. Thus the two bounds are C(epsilon/delta+delta^(1/2))||t||. Choose delta=epsilon^(2/3). Fixed radial Jacobians are bounded above/below. Approximation proves the same for all H1 functions. No angular sampling or finite-mode norm is involved.

The zero-extended closed lift retains its conormal layer. For all t in V_epsilon, integration over the FIXED cavity gives

 B_sigma(w_0,sigma,t)=z_0(sigma)ell(t)+int_(S_h) g_sigma t,          (3.2)

where g_sigma is its outward conormal trace. The A term is zero because t has zero A trace. The exact sign here is the outward cavity normal. On W_epsilon the volume term vanishes, but the layer does NOT. The uniform complement inverse, (3.1), and (3.2) give

 ||w_epsilon,sigma-w_0,sigma||_H1<=C eta.                          (3.3)

The same bound holds for its first three sigma derivatives. Indeed differentiation of the complement equation adds bounded derivatives of the form applied to preceding differences, and the parameter derivatives of g_sigma in (3.2); induction uses the same inverse and (3.1).

Let q_epsilon,sigma,e in W_epsilon solve the true unit-plane complement equation B_sigma(q,t)=F_e(t), where

 F_e(t)=int_(S_R)(partial_r p_e-D_k p_e)gamma t, p_e=exp(ik e dot x).

Let q_0,e be zero for r<L and the actual filled-ball total U_(B_L;e) for r>L. It belongs to W_0, and on ALL V_epsilon its exact equation is

 B_sigma(q_0,e,t)=F_e(t)-int_(S_L) g_L,e t,                       (3.4)

where g_L,e is the derivative directed from the ball into the exterior. The minus sign is the inward normal of the outer fluid annulus. There is no sigma dependence near this wall. Its traces are uniformly smooth for e in the sphere. Again retain this layer; (3.1) and the complement inverse give

 ||q_epsilon,sigma,e-q_0,e||_H1<=C eta,                            (3.5)

including the first three sigma derivatives (q_0,e is independent of sigma), uniformly in e. Equations (3.2) and (3.4) keep BOTH interfaces. The lifts have volume sources; only their final physical combination below cancels them.

Let delta w=w_epsilon-w_0, which lies in W_epsilon. Symmetry and the complement equation give B_sigma(w_epsilon,delta w)=0. Expanding the two squares therefore gives the EXACT identity

 z_epsilon-z_0=-B_sigma(delta w,delta w).

Consequently

 ||z_epsilon-z_0||_C2([-sigma_0,sigma_0])<=C eta^2.                (3.6)

It follows that Re z_epsilon has one and only one zero sigma_r in that interval, |sigma_r|<=C eta^2, and its derivative stays negative and bounded away from zero. The outgoing far field f_epsilon,sigma of w_epsilon is O(eta) in every fixed C^j angular norm and through three sigma derivatives: w_0 has no outer trace and the full sphere trace-to-far-field map is bounded, as in F. These are the full outgoing lifts, not a truncated resonance approximation.

## 4. The fixed plane and finite actual amplitude

Equation (2.2), ell(bar w)=1 and real volume coefficients give

    Im z_epsilon(sigma)=-k||f_epsilon,sigma||_L2(S^2)^2.           (4.1)

This is the complete outgoing flux identity; its constant follows by integrating the actual far-field expansion. At every positive epsilon, z_epsilon(sigma) is never zero on the real interval. A zero in (2.2) would give a homogeneous outgoing whole-Dirichlet solution on the actual connected exterior, hence w=0, contradicting ell(w)=1.

The ACTUAL homogeneous total field in pulled-back coordinates is exactly

 U_epsilon,sigma,e=alpha_epsilon,sigma,e w_epsilon,sigma+q_epsilon,sigma,e,
 alpha=b_epsilon,sigma(e)/z_epsilon(sigma),
 b_epsilon,sigma(e)=F_e(w_epsilon,sigma)=4pi f_epsilon,sigma(-e).  (4.2)

To prove (4.2), start with the unique actual total solution, decompose it by ell, and use its complement equation. Testing against w and using symmetric B(q,w)=0 gives alpha z=F_e(w). On S_R, the bilinear sphere identity changes this load to int(w partial_r p_e-p_e partial_r w). Full outgoing Green representation outside S_R yields 4pi f(-e), with the indicated far-field convention. It only uses the homogeneous exterior of S_R; the internal volume source of w is retained. Conversely these equations on W_epsilon and w supply every test in V_epsilon, so all volume sources cancel in U and every original wall condition holds. No cavity coefficient is chosen independently of its physical load.

At sigma_r put g=k||f_epsilon,sigma_r||^2>0 and select e_epsilon maximizing |b|. Denote s=|b_epsilon,sigma_r(e_epsilon)|. Then

    0<s<=C eta,   s>=sqrt(4pi g/k),   g<=C s^2.                   (4.3)

Keep this one e fixed during real detuning. Write t=sigma-sigma_r, b_0=b(sigma_r), z_r=-ig. Uniformly for 0<=t<=sigma_0-sigma_r,

 |b(t)-b_0|<=C eta t,  |b'|+|b''|<=C eta,
 Re z(t)=-c_epsilon t+O(t^2), c_epsilon>=c>0,
 -Im z(t)<=C(s+eta t)^2,   |z'|+|z''|<=C.                      (4.4)

The imaginary bound uses ||f(sigma_r)||<=C s and f'=O(eta), not a guessed radiation width. For t=K s with fixed K>0, (4.4) gives

 |alpha(Ks)|=1/(c_epsilon K)+O_K(eta),
 M(Ks)=1/(2c_epsilon^2 K^2)+O_K(eta).                           (4.5)

Indeed the relative b error is O_K(eta), Im z/s=O_K(s), the quadratic real remainder divided by s is O_K(s), w|Omega=phi+O(eta+|sigma|), and q|Omega=O(eta). All errors are uniform even if s is much smaller than eta^2. At t=0 the amplitude is s/g>=c/s and mass tends to infinity. For t>0, |z|>=c t, so

 |alpha(t)|<=C(s/t+eta),   M(t)^(1/2)<=C(s/t+eta).                (4.6)

Given m>0, choose fixed K_- small and K_+ large so (4.5) places the first mass above m and the second below m; (4.6) also ensures M<m for every t>=K_+s, after increasing K_+ and reducing epsilon. At the fixed right endpoint sigma_0 the mass is small. Let t_m be the largest mass root between 0 and sigma_0-sigma_r. Continuity of the actual inverse and the above bounds imply it exists,

    K_- s<=t_m<=K_+s,   M<=m for t>=t_m.                       (4.7)

If necessary reduce K_- to cover the whole interval up to it using (4.4); equivalently the uniform estimates give M(t)>m for all 0<t<=K_-s. The largest-root assertion does not assume mass monotonicity: after the last root, continuity and the low endpoint force M<m.

At the selected root, |sigma_m|<=C(eta^2+s)<=C eta. Its bounded amplitude and exact mass give ||alpha|-sqrt(2m)|<=C eta. Equations (3.3)--(3.5) now give

 ||U_epsilon,sigma_m,e-alpha phi-q_0,e||_H1(B_R)<=C eta           (4.8)

in pulled-back coordinates. H_sigma is the identity on a fixed neighborhood of B and Omega, so the local physical H1 and complete B trace estimates follow directly. In physical global coordinates composition of phi by the small diffeomorphism is strongly continuous on H1, while its possible normal-gradient jump precludes claiming the same global rate without a separate estimate. Uniform boundedness and strong convergence suffice. Full far-field convergence follows from (4.8) and the complete outer-sphere map.

Rotate the complete shield and field by O_epsilon e_epsilon=d. Since p_d(O_epsilon x)=p_epsilon(x), this retains EXACTLY the original k and unit coefficient. A,B,phi and all norms are rotation invariant. The outer filled-ball field rotates to the one for d. This proves A's estimates and positive mass. Its strict nonzero T follows from section6 below. For u=U_A, a zero whole trace on B would put its shell restriction in the one-dimensional real eigenspace from section1, hence give the constant-phase contradiction of section6. Therefore N_A>0; unique continuation also gives M_A>0. Taking m=M_A and epsilon small enough proves the stated finite order-one whole-response comparison. No continuous path from empty common obstacle is inferred.

## 5. Actual tuning derivative, nonlinear remainder and accumulated cost

For fixed epsilon all sigma derivatives of the actual field exist on the fixed Omega by the exact invertible form. They are derivatives of the current physical field, not of a frozen modal ansatz. Differentiating the physical boundary condition gives the outgoing derivative with A trace zero and every moving C trace -rho partial_nu U; B imposes no boundary condition. In Omega the pullback is identity, so the derivative of (4.2) is that actual Eulerian derivative there.

At t_m comparable to s, |z| is comparable to s, |alpha| is bounded above and below, and z'=-c_epsilon+O(t)+iO(eta(s+eta t)). Consequently

 alpha'=(b'-alpha z')/z,   |alpha'|>=c/s.                       (5.1)

The other terms in U'=alpha' w+alpha w'+q' have bounded L2(Omega) norms, with ||w||_L2(Omega)>=c. Thus ||U'||_L2(Omega)>=c/s after reducing epsilon. On a fixed multiple of s around t_m that stays at t>=c s, quotient differentiation twice and the bounds (4.4) give |alpha''|<=C/s^2. Uniform complement derivative bounds give ||U''||_H1(Omega)<=C/s^2. Integral Taylor's formula proves the actual quadratic remainder in B. It does not supply a fixed-radius inverse or a zero wall.

The large derivative has integrable cost along this particular finite detuning. To see this without an invalid integral of the crude 1/t bound, expand b=b_0+b_1t+R_b and z=z_r+z_1t+R_z with |R_b|<=C eta t^2, |R_b'|<=C eta t, |R_z|<=Ct^2, |R_z'|<=Ct. In b'z-bz' the terms b_1z_1t cancel exactly. Equations (4.3) and these remainders give

 |b'z-bz'|<=C(s+eta t^2),
 |alpha'|<=C(s/t^2+eta) for t>=t_m.                            (5.2)

Terms of size st are absorbed in Cs since the interval length is fixed; terms involving eta g are also absorbed because g<=Cs^2. Integrating (5.2) from t_m>=K_-s to the fixed endpoint is bounded. Also int|alpha|dt is bounded by (4.6), since s log(1/s) is bounded. Uniform H1 norms of w,w',q' prove the response arc bound in B. The ambient generating velocity for H_sigma is V composed H_sigma^-1, with uniformly bounded C2 norm, so its geometric detuning cost is bounded on this fixed interval.

For completeness the whole trace stays small all along this mass-limited path, not just at its last point. Near B, ||w||_trace<=C(|sigma|+eta), because w_0,0=phi has zero B trace and (3.3) applies; ||q||_trace<=C eta. Since sigma=sigma_r+t and |sigma_r|<=C eta^2, (4.6) and t>=K_-s give ||T||<=C eta. The global pulled-back H1 norm is uniformly bounded because M<=m and ||w||_L2(Omega)>=c bound |alpha|, while complements are bounded.

Finally (2.2) gives a norm-bounded-below approximate null vector for the full outgoing operator, with full dual residual at most C|z|. At t_m, |z|<=C s. Hence its full inverse norm is at least c/s. Uniform coordinate equivalence transfers this to physical variational energy norms. The actual selected plane remains bounded even while this full inverse diverges. This distinction prevents using B as a uniform nonlinear exactification theorem.

## 6. Uniform full-trace lower bound along the actual access channel

First obtain a quantitative version of the old simple-shell phase argument. Let Gamma_rho be a sufficiently small real smooth C4 radial graph about S_b, and Omega_rho its shell outside A. Pullback by a fixed radial interpolation gives uniform C4 charts and forms. The full min-max principle then keeps lambda_2(Omega_rho)>k^2+gamma for a fixed gamma>0, while the simple positive real first eigenfunction psi_rho (L2-normalized) and its first eigenvalue may vary. The first eigenvalue is not assumed equal to k^2. Completeness follows from the compact positive Dirichlet inverse; positivity and simplicity of its ground state follow by minimizing energy, taking the absolute value and the strong minimum principle. These are full-domain facts, not radial-mode assumptions.

For every actual homogeneous Helmholtz solution u on this shell with zero A trace, set c_rho=int u psi_rho. Then

 ||u-c_rho psi_rho||_L2(Omega_rho)<=C ||u|Gamma_rho||_L2.         (6.1)

Here is the full boundary-to-complement proof, including the possibly resonant first eigenvalue. For arbitrary f in L2 orthogonal to psi_rho, solve (-Delta-k^2)v=f with zero complete Dirichlet trace and v orthogonal to psi_rho by expansion over all higher eigenfunctions. Their gap gives a uniform L2 bound, and the fixed-chart elliptic estimate gives ||v||_H2<=C||f||_L2. Its whole normal trace is bounded in L2. Green's identity, using (-Delta-k^2)u=0 and the zero A trace, gives int u f=-int_Gamma u partial_nu v (up to an immaterial orientation sign). Duality over this complement gives (6.1). There is no division by a normal derivative or an assumed inverse on the missing first eigenvector.

Choose a phase theta making exp(-i theta)c_rho real (arbitrary if c_rho=0), and put W=Im(exp(-i theta)u). On a fixed small ball K compactly inside every Omega_rho, (6.1) gives ||W||_L2(K)<=C delta, delta=||u|Gamma_rho||. W is a REAL homogeneous Helmholtz solution on the ENTIRE actual exterior. It is not required to be outgoing. The selected fields, and every field along the path, have a uniform H1 bound on a fixed enclosing ball by section5 and uniform physical coordinate equivalence. The exact outgoing outer map therefore gives uniformly s(x)=O(1/r), grad s=O(1/r) outside a fixed ball for u=p_d+s, and uniform local derivative bounds there. For every theta choose a point on the d ray in one fixed sufficiently large annulus, with sin(k x dot d-theta)=1. Its location stays in a bounded annular set independent of theta. On a fixed-radius ball about that point, after reducing the radius, W>=1/2. This uses the original unit incoming amplitude and the full outgoing correction.

There is a fluid path from K to that outer point of uniformly bounded length with clearance at least c epsilon. In reference coordinates use the cavity to reach the north axis, follow it through h<r<L, then use the free outside region. A north axial tube of radius c epsilon lies in the fluid: 1-x_3/r is at most C times squared distance to the positive axis on h<=r<=L, whereas (r-h)(L-r) is bounded. Take the constant small enough to make H<epsilon^2 throughout a tube with a larger fixed multiple of that radius. Uniform radial diffeomorphisms and rotations preserve such a clearance bound. The initial cavity segment is a fixed distance from A and C, and the final outside segment is also free. The target Gamma_rho is NOT an obstacle for u and does not restrict this path. The path never crosses an actual solid or a missing layer.

For a quantitative propagation proof define the harmonic lift H(x,s)=exp(ks)W(x) in four real dimensions. It is harmonic because Delta_x W=-k^2 W. Restrict |s| to a fixed bounded interval. There is a uniform L2 upper bound M for H on all relevant four-dimensional balls, from the physical H1 bound; enlarge M>=1. For a harmonic function on B_(4r) in R4,

    ||H||_L2(B_(2r)) <= ||H||_L2(B_r)^(1/2) ||H||_L2(B_(4r))^(1/2). (6.2)

Indeed its convergent harmonic homogeneous expansion has squared L2 norm sum a_j r^(2j+4) with a_j>=0; Cauchy--Schwarz at radii r,4r proves log convexity and (6.2). The expansion and convergence follow from the harmonic Poisson formula on an intermediate sphere and its power series, so no Helmholtz three-ball theorem with hidden geometry constants is imported.

Cover the above path in the s=0 plane by overlapping four-balls of radius r=c' epsilon, consecutive centers at distance<=r, with their fourfold enlargements in the actual fluid cylinder. There are N<=C/epsilon balls. The first lies over K and has H norm<=C delta. The last lies in the positive-W ball and has norm>=c r^2. Since B_r at the next center is contained in B_(2r) at the preceding one, (6.2) iterates to

    c r^2 <= M (C delta/M)^(2^-N),

when C delta<M; otherwise the desired lower bound is immediate. Taking logarithms and using N<=C/epsilon yields

    delta>=c exp[-C exp(C'/epsilon)].                           (6.3)

The harmless factor log(1/epsilon) is absorbed by increasing C'. All constants are uniform in rho in the stated neighborhood, rotation, detuning path and phase. This proves C and strict positivity in A. If delta were exactly zero, (6.1) would instead make W vanish on an open shell and then everywhere by unique continuation, contradicting the same unit-plane far behavior. This qualitative argument is precisely the old simple-shell obstruction. The new (6.3) measures the actual required residual and actual channel, rather than a worst-case arbitrary residual.

## 7. Reach, preparation cost, sources and the legal endpoint

The common boundary has reach at most C epsilon. At the north-axis radial midpoint of the reference shell, an off-axis boundary circle is at distance O(epsilon): solve H=epsilon^2 there, so its polar angle is O(epsilon). The nearest boundary point to this axial midpoint cannot lie on the axis, because north-axis H=0 and the only axial boundary points are near the distant south pole. By rotational invariance, every nearest point then has an entire circle of distinct equally near points. The distance is at most C epsilon. The definition of reach (uniqueness of all nearest points within that distance) gives the bound. Apply the same argument at the image midpoint under the radial H_sigma: its rotational symmetry, uniformly bounded distortion, and absence of nearby axial boundary persist. Rotation preserves reach.

Here is an elementary ambient-flow lower bound, supplied rather than imported as a reach theorem. For a fixed compact smooth boundary Sigma_* there is K_*<infinity such that

 |n_x dot(y-x)|<=K_* |y-x|^2 for all x,y in Sigma_* and unit normals n_x.

Local graph Taylor estimates prove this near the diagonal; compactness and positive separation from that diagonal prove it for the remaining pairs. If a global C2 diffeomorphism F has upper Lipschitz L, lower Lipschitz m, and ||D^2F||<=D, Taylor's formula and orthogonality of a unit target normal to DF(T_x Sigma_*) give

 |n' dot(F(y)-F(x))| <= (L K_*+D/2)m^-2 |F(y)-F(x)|^2.          (7.1)

If a point at distance r from F(Sigma_*) has two nearest points p,q, the vector from p to that point is normal and equality of distances gives |p-q|^2=2(z-p) dot(q-p). Equation (7.1) forces r>=m^2/(2LK_*+D). Nearest points exist by compactness. Thus reach(F(Sigma_*)) is at least this last quantity, with no assumption of convexity.

For a C2 ambient flow with the integral I in S, variational equations and Gronwall give L<=exp(I), m>=exp(-I), D<=I exp(3I). Hence (7.1) implies reach>=c_* exp(-6I), with a fixed c_*>0, using I<=exp(I). Combining with the upper reach bound gives D's logarithmic necessary cost. It applies to any such preparation path from the fixed reference; it does not confuse this cost with the fixed-epsilon detuning path of section5.

Estimate (6.3) prevents trace tending to zero while epsilon has a positive lower bound. For one FIXED prescribed m>0, now restrict to the SELECTED ENDPOINTS of section4. As epsilon->0, sigma_m->0 and their common closures converge in Hausdorff distance to {h<=r<=L}: every compact portion away from the north axis is eventually solid, such portions are dense in the annulus, and compactness makes the convergence uniform. Rotations do not change the limiting annulus. The cavity and exterior are separated, so the limit violates connected exterior. Its reach tends to zero; a finite number of components and bounded support did not supply a smooth admissible limit.

The fixed-positive-m endpoint restriction continues through the following source-limit claim; arbitrary path sequences are not covered. No source vanishes silently in this conclusion. For each physical total field extended by zero through all its sound-soft solids,

    (Delta+k^2)u_tilde=sum_(all walls) (partial_nu_solid u) delta_wall.

This is the distributional integration-by-parts identity, and includes A and C. Strong physical H1 convergence along a subsequence of the bounded coefficients alpha gives the limit alpha phi plus the exterior filled-ball field. Its cavity distribution is

    alpha [phi_r(a) delta_(S_a)-phi_r(h) delta_(S_h)],

with nonzero |alpha|=sqrt(2m); the exterior filled-ball source remains on S_L. There is no artificial layer at B, where phi is a smooth nodal crossing. Strong H1 convergence implies convergence of these full distributions in H^-1 on fixed compact sets. This is a source-retaining limit on a nonadmissible exterior, not a counterpair.

## 8. Downstream physical scope

For each chosen sufficiently small positive epsilon the geometry is genuinely finite and admissible and its actual full trace differs by order one from U_A at the same positive mass. It is outside the earlier weak common-ball image. Its mass-raising detuning has finite actual field arc cost, but the preparation/refinement cost cannot stay bounded and its permitted derivative step shrinks with the actual load s. The uniform full target-neighborhood lower bound rules out a finite local target repair in this implementation even when its spectrum varies. Equal complete far fields for A union C and a proposed enclosing target union C would, by Rellich on the connected latter exterior, force precisely the forbidden whole trace. Thus these particular fields are never an exact original pair.

The proof does not infer that every original pair is nested, on this path, simple in its shell, or reachable by a flow. It neither proves full-class uniqueness nor excludes a different finite positive geometry with independent complex phases. The original terminal alternative remains unresolved. No numerical calculation, unchanged verifier replay, auxiliary incidence or free cavity forcing is part of this result.


---
# Exact complete outgoing foundation: phase039/F.md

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


