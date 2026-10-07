Run_id: 20260917T201201Z_0fcd19340048. Statement: # Exact tuned actual-plane resonators and their complete target-wall test

Fix arbitrary k>0 and d in S^2 once and for all. The incident field throughout this statement is exactly p_d(x)=exp(ik x dot d), with coefficient one. Far fields use s(r omega)=exp(ikr)F(omega)/r+O(r^-2) and ordinary area measure on S^2, of total area 4pi.

(A) There exist 0<a<b<h<L<R, with b=a+pi/k and h=a+2pi/k, a fixed smooth radial diffeomorphism family T_sigma equal to (1+sigma)x near closure(B_h) and to the identity near and outside S_L, numbers epsilon_0,sigma_0>0, and choices sigma_epsilon in(-sigma_0,sigma_0) tending to zero and rotations O_epsilon, for every 0<epsilon<epsilon_0, as follows. Set
 C_epsilon={x:h<r<L, (r-h)(L-r)(1-x_3/r)>epsilon^2},
 C'_epsilon=O_epsilon T_(sigma_epsilon)(C_epsilon),
 D_epsilon=B_(a(1+sigma_epsilon)) union C'_epsilon,
 E_epsilon=B_(b(1+sigma_epsilon)) union C'_epsilon.
Both D_epsilon and E_epsilon are bounded open one-sided C-infinity obstacles, contained in the fixed B_L, with connected exteriors. Their volume difference stays bounded below by a positive number. Let U_epsilon be the ACTUAL total scattering solution for D_epsilon with that fixed p_d. There are nonzero complex numbers alpha_epsilon with |alpha_epsilon| tending to infinity such that the zero extensions, pulled back by O_epsilon T_(sigma_epsilon), satisfy
 U_epsilon(O_epsilon T_(sigma_epsilon)x)/alpha_epsilon -> phi(x) strongly in H1(B_R).
Here phi is zero off Omega={a<r<h} and equals N sin(k(r-a))/r there, N=sqrt(k)/(2pi), so ||phi||_L2=1; k^2 is a SIMPLE eigenvalue of the FULL Dirichlet cavity operator, not merely of its radial restriction. In particular phi has the complete internal nodal sphere r=b.

(B) With M_epsilon=integral_(a(1+sigma_epsilon)<r<b(1+sigma_epsilon)) |U_epsilon|^2 dx and J_epsilon=integral_(r=b(1+sigma_epsilon)) |U_epsilon|^2 dS, one has
 M_epsilon/|alpha_epsilon|^2 -> 1/2,  M_epsilon -> infinity,  J_epsilon/M_epsilon -> 0.
Nonetheless J_epsilon>0 for EVERY positive epsilon in this construction and D_epsilon,E_epsilon have unequal full complex far fields. No claim that J_epsilon itself tends to zero is made. Let F_epsilon be the actual scattered far field of D_epsilon, and F_L that of the filled ball B_L for the same fixed p_d. The choices can be made so that
 liminf_(epsilon->0) ||F_epsilon-F_L||_L2(S^2) >= 2sqrt(pi)/k.
Thus actual excitation and a small relative full target trace do not give an exact target wall or convergence to the filled-ball datum.

(C) The choices in(A) arise from the ACTUAL exterior variational operator at the fixed real k, not a model pole or an arbitrary forcing. In the reference zero-extension space V_epsilon, put ell(v)=integral_Omega phi v and W_epsilon=ker(ell) intersect V_epsilon. The full outgoing bilinear form B_sigma is defined in the proof. There is a uniformly bounded inverse on W_epsilon for small epsilon and |sigma|<=sigma_0. Define w=phi+v, v in W_epsilon, by B_sigma(w,t)=0 for all t in W_epsilon, and z=B_sigma(w,phi). The physical outgoing extension of w has far field f_(epsilon,sigma). The exact identities are
 Im z=-k||f_(epsilon,sigma)||_2^2,
 z -> k^2[(1+sigma)-(1+sigma)^3] uniformly on this sigma interval,
 ell(U_(epsilon,sigma;e))=4pi f_(epsilon,sigma)(-e)/z.
Here U_(epsilon,sigma;e) is the pulled-back ACTUAL total solution for incident p_e before rotating the obstacle. For each epsilon a real sigma_epsilon with Re z=0 exists and tends to zero; z is never zero there. A maximizing direction e_epsilon and a rotation O_epsilon e_epsilon=d give(A). These identities retain the entire outgoing DtN, including every angular degree and low mode. The compressed outgoing w has a cavity volume forcing and is not asserted to be a homogeneous physical total field.

Scope: this is an actual tuned fixed-plane excitation theorem and a hostile complete-target test, not an original same-data counterpair or full-class uniqueness. The exact positive-aperture concentric-wall exclusion is an antecedent supplied with its full proof. No continuous selection of sigma_epsilon or O_epsilon is required. No global continuation, amplitude-normalized incident wave, disappearing source, or admissible limiting shield is claimed.


(D) In addition, there is a fixed delta_*>0 such that for all sufficiently small positive epsilon the ACTUAL U_epsilon does not vanish on the WHOLE radial graph r=b(1+sigma_epsilon)+rho(omega) for any real smooth rho with ||rho||_C1<delta_*. These graphs define admissible target obstacles with the same outside shield. Thus no C1-small real wall correction of this limiting internal nodal sphere yields a physical same-data pair. This is a uniform nonround endpoint test of the construction, not full-class uniqueness. The proof uses the complete Dirichlet second-eigenvalue gap of the inner subshell and the actual plane asymptotics.
. Proof:
# Complete proof of the actual tuned-plane construction

All statements below use the fixed k and coefficient-one incident plane of S. The Euclidean center is the origin. Rotations are applied to obstacles and fields, with the fixed final direction d, not to the definition of the original inverse problem. Spaces are complex unless called real. Integrals pairing two functions without a bar are bilinear; a(u,v) is linear in u and conjugate-linear in v.

## 1. Foundations and dependencies

The complete outgoing sphere-series and variational proof F is supplied below, including its all-degree bounds, full low modes, Fredholm alternative, connected-exterior uniqueness, regularity, far-field expansion and Rellich implication. F is used as a mathematical proof, not by a previous verdict. Its a_0 norm argument on the whole fixed ball supplies the uniform ambient coercive form used here. The complete spherical two-wall proof N is also supplied below and applied only in section9. Section2 below supplies the full spectral simplicity argument; no cavity-mode assumption is hidden. The compactness and trace facts used on moving spaces are proved below on a SINGLE ambient ball. No exterior pole theorem, complex-resonance expansion, residue estimate, or primary-source theorem is imported as a carrying black box.

## 2. A simple excited cavity in the FULL spectrum

Let b=a+pi/k and h=a+2pi/k, with a>0 sufficiently small. Set Omega={a<r<h}. The radial function phi=N sin(k(r-a))/r is a Dirichlet k^2 eigenfunction, zero also on r=b. Direct integration gives ||phi||_L2(Omega)^2=4pi N^2 pi/k=1 for N=sqrt(k)/(2pi), and its mass on a<r<b is exactly 1/2.

We prove simplicity against EVERY angular degree. Expansion in the complete orthonormal spherical harmonics reduces the eigenproblem to
 -(r^2 u')'+l(l+1)u=k^2 r^2u, u(a)=u(h)=0.
Integration against bar(u) rules out l(l+1)>k^2h^2. If ka<1/20 and pi<16/5, kh<129/20 and (kh)^2<42; hence all l>=6 are absent. For l=0 the transformed function ru has the ordinary Dirichlet interval spectrum (npi/(h-a))^2=n^2 k^2/4; n=2 is the only occurrence of k^2, with one-dimensional radial and angular multiplicity.

For 1<=l<=5 an eigenvalue would require
 j_l(ka)y_l(kh)-y_l(ka)j_l(kh)=0.                         (1)
The base formulas j_0(z)=sin(z)/z, y_0(z)=-cos(z)/z, j_1=sin(z)/z^2-cos(z)/z, y_1=-cos(z)/z^2-sin(z)/z and recurrence f_(l+1)=(2l+1)f_l/z-f_(l-1) give near zero j_l/y_l->0 and y_l nonzero. (For example induction or substitution into the radial ODE gives j_l(z)=z^l/(2l+1)!!+O(z^(l+2)) and y_l(z)=-(2l-1)!!z^(-l-1)(1+O(z^2)).) Dividing(1) by -y_l(ka) and taking a->0 gives j_l(2pi). Put z=2pi. The same recurrence gives
 j_1(z)=-1/z, j_2(z)=-3/z^2,
 j_3(z)=1/z-15/z^3, j_4(z)=10/z^2-105/z^4,
 j_5(z)=-1/z+105/z^3-945/z^5.
Since 3<pi<16/5, 36<z^2<1024/25. The first two are negative and the next two positive. The last numerator has the strict lower bound
 -z^4+105z^2-945 > -(1024/25)^2+105*36-945 >0.
Thus none of these five limits vanishes; by continuity there exists a fixed sufficiently small positive a for which none of(1) holds. The elementary bounds on pi can be obtained from pi=16 atan(1/5)-4 atan(1/239) and x-x^3/3<atan(x)<x for 0<x<1; the identity follows by the tangent addition formula with the angles in the first quadrant. Exact rational checks are appended, but all higher degrees were excluded by the energy inequality, not a finite truncation. This proves the asserted FULL simplicity.

## 3. Actual admissible geometries, not imposed cavity loads

Fix L>h and R>L. Write Delta=L-h and define C_epsilon as in S, for 0<epsilon<Delta/4. On h<r<L, the level function H=(r-h)(L-r)(1-mu), mu=x_3/r, is real analytic. Off the axes its angular gradient cannot vanish at a positive level except at a pole. At the north axis H=0; at the south axis H=2(r-h)(L-r), and its radial derivative vanishes only at r=(h+L)/2, where H=Delta^2/2>epsilon^2. Thus grad H is nonzero on H=epsilon^2. The level is compactly inside the shell, including both radial ends, and has smooth one-sided boundary. C_epsilon is bounded open and smooth. There are no singular axis points on its boundary by this same ambient gradient test.

The fluid outside B_a union C_epsilon is connected. For a given r in(h,L), its fluid directions form the north cap 1-mu<epsilon^2/[(r-h)(L-r)], or the whole sphere if this threshold exceeds2. Any fluid point at that radius can move toward the north direction while decreasing1-mu, then along the north radial path to r>L. A point at a<r<=h first reaches this north path through the full cavity, and a point at r>=L is already in the connected outer region. These paths can be kept in the open exterior; equality level points belong to its boundary. The same reasoning applies with inner ball B_b. The two components are separated by h-b>0. Hence both are original-admissible obstacles, not disconnected-exterior limiting solids.

Choose 0<delta<(L-h)/4 and a smooth radial cutoff rho equal1 on r<=h+delta and0 on r>=h+2delta. Put
 T_sigma(x)=(1+sigma rho(|x|))x.
It is smooth at the origin (constant scaling there), radial, and a global diffeomorphism for sufficiently small |sigma| because 1+sigma(rho+r rho')>0 and 1+sigma rho>0. It is the identity near and outside S_L and S_R, and exact scaling on a neighborhood of closure(B_h). All fixed coefficients and their first parameter derivatives are bounded; no epsilon-dependent higher boundary derivatives are asserted. Set D_(epsilon,sigma)=T_sigma(B_a union C_epsilon). The corresponding target is B_(b(1+sigma)); the deformed common shield lies strictly outside B_(h(1+sigma)). Diffeomorphisms preserve the preceding smoothness and connected-exterior paths. Subsequent rotations preserve them too. All supports stay in B_L, and the difference volume between the two proposed obstacles is 4pi(b^3-a^3)(1+sigma)^3/3, bounded below for small |sigma|.

## 4. The actual spaces and exact pulled-back outgoing operator

Use H=H1(B_R) with its ordinary norm and zero extension through each solid. Put
 V_epsilon={v in H:v=0 a.e. on B_a union C_epsilon},
 V_0={v in H:v=0 a.e. on B_a union {h<r<L}}.
On the fixed smooth boundaries a,h,L, global H1 and zero value on one side imply zero trace: flatten a chart and use the continuous one-dimensional H1 representative on almost every normal slice. Conversely zero-trace H1 functions on the smooth cavity extend by zero, by approximation with compactly supported smooth functions. Therefore
 V_0=H_0^1(Omega) direct-sum {exterior H1 on B_R minus closure(B_L), zero on S_L},
with both summands zero-extended. Every V_0 element belongs to every V_epsilon. If epsilon_n->0 and v_n in V_epsilon_n is H1-bounded, any weak H1 limit lies in V_0: every compact subset of h<r<L away from the north axis is eventually solid, so the limit is zero there and in B_a. The remaining axis has volume zero. This is a statement about global H1 weak limits, not removal of a surface source or extension through a physical wall.

On the whole B_R let J_sigma=det DT_sigma and A_sigma=J_sigma DT_sigma^-1 DT_sigma^-T. Both are real, A_sigma symmetric positive definite uniformly, and they tend in L-infinity to their values at any converging parameter. The ACTUAL physical form, pulled back to V_epsilon, is
 a_sigma(u,v)=integral_(B_R)(A_sigma grad u dot grad bar(v)-k^2 J_sigma u bar(v))
                 -<T_k gamma u,gamma v>.                              (2)
T_k is the complete outgoing sphere DtN supplied in F. The reference form
 q_sigma(u,v)=integral_(B_R) A_sigma grad u dot grad bar(v)-<T_0 gamma u,gamma v>,
 T_0,l=-(l+1)/R,
is uniformly coercive on the WHOLE H by the compactness/constant/outer-trace argument in F and uniform positivity of A_sigma. The remainder K_sigma=a_sigma-q_sigma is a compact map H->H*, since H1(B_R)->L2(B_R) is compact and T_k-T_0 has the full decaying multiplier tail in F. The family K_sigma is norm-continuous. The H1 compactness follows by extending the fixed ball to a cube and bounding Fourier tails; it is independent of moving neck regularity. Consequently restriction to any closed subspace is a compact perturbation of a coercive isomorphism, hence Fredholm index zero, with the elementary proof in F.

Use the bilinear symmetric form B_sigma(u,v)=a_sigma(u,bar(v)). The volume part is manifestly symmetric. The sphere term is symmetric because T_k is diagonal in a real orthonormal spherical harmonic basis: its bilinear pairing is sum tau_l u_lm v_lm (with the same radius weights on both sides). Continuity extends this identity from finite sums to H^(1/2) traces. Thus B_sigma(u,v)=B_sigma(v,u) exactly, including its nonreal outgoing part. The actual plane load is
 f_e(v)=integral_(S_R)(partial_r p_e-T_k p_e) gamma v,
and the pulled-back total physical field satisfies B_sigma(U,t)=f_e(t) for every t in V_epsilon. This is precisely the outgoing Dirichlet scattering solution by F, since T_sigma is the identity near S_R. The actual interior incident expression is p_e composed T_sigma; no replacement by p_e(x) in the deformed interior equation is made.

## 5. Uniform inverse only after removing the full cavity eigenmode

Let ell(v)=integral_Omega phi v. This is a bounded complex-linear functional, ell(phi)=1, and is real under conjugation. Define W_epsilon=V_epsilon intersect ker ell and W_0 likewise. We prove a uniform inverse for a_sigma on W_epsilon; this is NOT an asserted uniform inverse of the resonant full problem.

First the restriction on W_0 at sigma=0 is invertible. In the cavity a null vector u_c has ell(u_c)=0 and solves the restricted equation. Testing the missing direction phi gives a_0physical(u_c,phi)=0 too, by the cavity eigenfunction identity and zero traces. Here a_0physical denotes (2) at sigma=0, not q_0. Thus u_c solves the full homogeneous Dirichlet cavity equation, and full simplicity in section2 plus ell(u_c)=0 gives u_c=0. The exterior block is zero by outgoing uniqueness for the filled ball B_L, as proved in F. Fredholm index zero then gives invertibility on W_0.

At sigma=0 the W_epsilon inverses are uniformly bounded for small epsilon. Otherwise take epsilon_n->0 and u_n in W_epsilon_n with ||u_n||_H=1 and restricted dual norm ||a_0physical(u_n,.)||_(W_epsilon_n*)->0. Weak membership above and continuity of ell give a weak limit u in W_0. Every fixed W_0 test lies in W_epsilon_n, so u is a null vector there, hence0. Test the approximate equation against u_n. Compactness of K_0 gives K_0(u_n,u_n)->0; coercivity of q_0 then contradicts ||u_n||=1. This proves a lower bound. Index zero gives surjectivity and the uniform inverse norm. The same applies to bilinear B by conjugation invariance of W_epsilon.

Since ||a_sigma-a_0physical||_(H->H*)<=C|sigma|, choose a fixed sigma_0>0 small enough that the Neumann perturbation bound preserves these uniformly bounded inverses for every |sigma|<=sigma_0 and all sufficiently small epsilon. Shrink sigma_0 if needed for the geometric conditions. This proves the entire domain claim used below on the actual moving-wall problem, without a simple-mode projection outside its Dirichlet domain.

## 6. Real tuning of the actual Schur complement

For each epsilon,sigma define the unique v in W_epsilon satisfying
 B_sigma(v,t)=-B_sigma(phi,t) for every t in W_epsilon,
and put w=phi+v, z=B_sigma(w,phi). Uniform invertibility gives ||w||_H<=C and continuous dependence on sigma (for fixed epsilon). Ell(w)=1. Every test decomposes t=ell(t)phi+t_0 with t_0 in W_epsilon, so
 B_sigma(w,t)=z ell(t) for ALL t in V_epsilon.            (3)
In physical coordinates this w is outgoing and solves -(Delta+k^2)w=z J_sigma^-1 phi composed T_sigma^-1 in the cavity, with the genuine zero trace on every obstacle boundary. This volume source is retained. It is not a homogeneous total scattering field.

For any epsilon_n->0 and sigma_n->sigma in[-sigma_0,sigma_0], we claim w_n->phi strongly in H. Weak membership yields a limit in V_0 with ell=1. On the entire cavity T_sigma is scaling, and the exact eigenfunction identity gives, for every t in V_0,
 B_sigma(phi,t)=k^2[(1+sigma)-(1+sigma)^3] ell(t).          (4)
On the exterior phi is zero. In particular it solves the complement equation. Uniqueness of the W_0 complement inverse (also by the same small-sigma Neumann bound) identifies the weak limit as phi. Write v_n=w_n-phi in W_epsilon_n. Its equation tested against bar(v_n), which also belongs to W_epsilon_n, gives
 a_sigma_n(v_n,v_n)=-a_sigma_n(phi,v_n)->0.
The right side tends0 by weak convergence and norm-continuity of a_sigma. Compactness of K_sigma_n and uniform coercivity of q_sigma_n give ||v_n||_H->0. This proves strong convergence, including the axis and neck, on the fixed ambient ball.

It follows, uniformly for sigma in the compact interval, that
 z_(epsilon,sigma)-> z_0(sigma)=k^2[(1+sigma)-(1+sigma)^3]. (5)
Indeed otherwise take a parameter-convergent contradicting subsequence and apply the preceding argument. For sigma_0 small, z_0 is positive at -sigma_0, negative at +sigma_0, and has no zero on the interval except0. Continuity and the intermediate value theorem provide, for every sufficiently small epsilon, at least one sigma_epsilon with Re z=0. Any such choice tends0 by(5). No differentiable or continuous root selection is needed or claimed. Frequency k has not been tuned.

## 7. Exact radiation loss and exact coefficient-one plane forcing

Extend w physically by its full outgoing solution outside S_R and denote its far field by f=f_(epsilon,sigma). Since T_sigma is the identity at S_R, F supplies a bounded trace-to-C^m(S^2) far-field map, for every fixed m. At the tuned choices w->phi, whose outer trace is zero, so ||f||_2->0. Smoothness of f in direction follows from the same factorial radial tail, not a finite angular approximation.

The identity ell(w)=1 implies bar(w)-phi in W_epsilon. Equation(3) therefore gives
 z=B_sigma(w,bar(w))=a_sigma(w,w).
All volume coefficients are real. The imaginary part comes only from outgoing DtN. The outgoing Green identity on the obstacle-free exterior annulus, or its full sphere-series version, is
 Im integral_(S_R) partial_r w bar(w)=k integral_(S^2)|f|^2.
To check the normalization, expand w=e^(ikr)f/r+O(r^-2) and integrate at a sphere of radius r tending to infinity; the imaginary flux is independent of radius by the real Helmholtz equation. F justifies this asymptotic with derivatives. Thus
 Im z=-k||f||_2^2.                                      (6)
At a tuned parameter, z cannot be zero: if it were, (3) would make w a full homogeneous outgoing Dirichlet solution on the connected ACTUAL exterior. F gives w=0, contradicting ell(w)=1. Consequently at the real tuned root
 z=-ik||f||_2^2,  ||f||_2>0.                             (7)
No lower neck-transmission estimate or asserted complex pole is needed for this strict nonzero fact.

For an arbitrary direction e, let v_e in W_epsilon solve B_sigma(v_e,t)=f_e(t) there. The inverse bound and smooth compact family of plane traces give ||v_e||_H<=C uniformly in e,epsilon,sigma. The exact physical solution is decomposed as U=alpha w+v_e. To verify this, decompose the actual U using ell; its complement equation is exactly the displayed one for v_e. Symmetry gives B_sigma(v_e,w)=0. Testing the actual equation against w therefore yields
 alpha z=f_e(w).                                        (8)
There is no conjugation or unverified nonzero overlap in this formula.

The right side has an exact outgoing evaluation formula. Bilinear symmetry of T_k and the exterior boundary condition partial_r w=T_k w imply
 f_e(w)=integral_(S_R)[w partial_r p_e-p_e partial_r w].
The exterior Green representation is
 w(x)=integral_(S_R)[w(y) partial_(r_y) Phi_k(x,y)-Phi_k(x,y) partial_r w(y)]dS_y,
 Phi_k(x,y)=e^(ik|x-y|)/(4pi|x-y|), |x|>R.
It follows from Green's second identity in the outer annulus with the small source ball removed; the outer outgoing term vanishes in the limit. The normal on the INNER boundary of that annulus is -radial, giving the displayed signs. The asymptotic Phi_k=e^(ik|x|)e^(-ik hat(x) dot y)/(4pi|x|)+O(|x|^-2), also for its y derivative, gives
 f_e(w)=4pi f(-e),
 alpha=4pi f(-e)/z.                                     (9)
The representation only uses homogeneous outgoing w OUTSIDE S_R, so its retained cavity volume source causes no missing term here.

Choose e_epsilon maximizing |f(-e)|. Continuity and total sphere area4pi give |f(-e_epsilon)|>=||f||_2/sqrt(4pi). From(7)--(9),
 |alpha_epsilon|>=2sqrt(pi)/(k||f||_2)->infinity,
 |alpha_epsilon| ||f||_2>=2sqrt(pi)/k.                    (10)
This proves excitation by an ACTUAL plane, not by a load maximizing the inverse norm. Let O_epsilon be a rotation with O_epsilon e_epsilon=d. For y=O_epsilon x, p_d(y)=p_(e_epsilon)(x). Rotating the complete geometry and solution therefore gives the SAME original coefficient-one p_d, at the SAME k. The sphere boundaries and ambient ball are unchanged by the rotation. This establishes the choices in S(A) and all identities in S(C).

## 8. The actual field, far field and both full target quantities

In the reference coordinates U/alpha=w+v_e/alpha->phi strongly in H. This proves the complete all-mode statement in S(A). The fixed smooth target sphere r=b has a bounded H1 neighborhood trace to L2, as follows from one-dimensional normal slices and a finite chart partition. Phi is zero on the ENTIRE sphere. Hence ||U/alpha||_L2(r=b)->0. Scaling is exact near this sphere and the inner shell; rotation preserves integrals. Therefore
 M_epsilon/|alpha_epsilon|^2=(1+sigma_epsilon)^3 integral_(a<r<b)|U/alpha_epsilon|^2 ->1/2,
 J_epsilon/|alpha_epsilon|^2=(1+sigma_epsilon)^2 integral_(r=b)|U/alpha_epsilon|^2 ->0.
Together with(10) these give M_epsilon->infinity and J_epsilon/M_epsilon->0. They do NOT give J_epsilon->0; multiplying an unspecified o(1) by |alpha_epsilon|^2 is not allowed.

Here is the complete far-field comparison. At epsilon->0,sigma_epsilon->0, v_e tends strongly in H to v_0,e, which is zero in the cavity and equals the actual filled-ball B_L total solution outside B_L, zero-extended through B_L. This convergence is uniform for e in S^2. For proof, from any sequence select e_n->e. Uniform boundedness and weak membership give a weak limit in W_0 solving the limiting complement equation. Its cavity block has zero load and is invertible on the full-mode complement, so is zero; its exterior block is the unique B_L scattering solution. This v_0,e belongs to W_0 and hence W_epsilon. Subtract it, test with the difference, use convergence of the loads and forms, weak convergence, compact K and coercive q exactly as section6 to obtain strong H convergence. The fixed-ball solutions depend continuously on e by the fixed inverse. A subsequence contradiction now proves uniformity in e. These statements include the actual outer plane load.

Outside S_R, v_e has incident p_e plus an outgoing part: equation(3) and the complement equation make it solve the free equation there with boundary relation partial_r v_e-T_k v_e=partial_r p_e-T_k p_e. It need not be source-free in the cavity, and none is assumed. Its outgoing far field g_e therefore converges in L2, uniformly in e, to that of B_L for p_e, by the bounded sphere trace map in F. The actual scattered far field before rotation is
 F_(D_(epsilon,sigma);e)=g_e+alpha_e f.
At the chosen e_epsilon, the triangle inequality and(10) give
 liminf ||F_(D_(epsilon,sigma_epsilon);e_epsilon)-F_(B_L;e_epsilon)||_2>=2sqrt(pi)/k.
Rotation is unitary on L2(S^2), and B_L is rotation invariant, so the same bound holds for the final fixed d. This is a contrast against the filled ball, not an asserted quantitative contrast against E_epsilon.

All boundary sources are retained throughout. For clarity, if a physical total U is extended by zero into its smooth solid D, distributional Green's formula gives
 (Delta+k^2) U_tilde=(partial_(nu_D)U) delta_(partial D),
where nu_D points from solid into fluid. The full source on both the inner ball and shield is present. In the pulled-back coordinates the relevant distribution is the corresponding divergence-form operator with A_sigma,J_sigma. Strong normalized H1 convergence makes these normalized distributions converge in H^-1 on compact sets to (Delta+k^2)phi, which is the NONZERO signed pair of surface sources
 phi_r(a) delta_(r=a)-phi_r(h) delta_(r=h),
with phi_r(a)=Nk/a and phi_r(h)=Nk/h. No source lies at the internal nodal sphere r=b. This distributional description is only a consequence of the proved convergence, not a source-erasure argument or an admissible limiting obstacle. Before rotation/pullback the same conclusion follows after transforming test functions by the actual diffeomorphisms; the limiting phi is radial and sigma_epsilon->0.

## 9. Exact positive-parameter endpoint test

For every selected positive epsilon, C'_epsilon is disjoint from the closed target ball B_(b(1+sigma_epsilon)). Both proposed obstacles are admissible, and the actual field is zero on the inner sphere r=a(1+sigma_epsilon). If it also vanished on the WHOLE target sphere, the complete two-sphere proof N supplied below would apply, with this arbitrary common outside shield. In brief, the radial energy identity in the actual fluid shell kills every l with l(l+1)>k^2 b^2(1+sigma_epsilon)^2. Each surviving radial degree satisfying the inner zero is one-dimensional; the resulting finite sum of j_l,y_l has an actual smooth continuation to all r>a(1+sigma_epsilon) and is O(1/r). The connected actual exterior identifies the full U with that continuation, contradicting U=p_d+outgoing and |p_d|=1. Thus J_epsilon>0. Rellich and whole boundary regularity identify equality of the two far fields with the forbidden second zero trace, exactly as in N. Their data are unequal.

This final exclusion is an antecedent, not claimed as a new theorem. Its role is the executed hostile endpoint test on the newly tuned actual fields. The result repairs the actual fixed-plane resonance-excitation gap but DOES NOT construct an original counterpair or exclude general nested or transverse ambiguities. The first unproved original implication is exact attainment of a second admissible whole zero boundary (or a general argument excluding all such boundaries), not amplitude generation. Any extension to nonconcentric movable targets needs its own full trace and real-wall analysis.

## 10. Reproducibility and primary-source comparison

Run cert.py with the existing Python interpreter; it uses only exact fractions and verifies the finite elementary arithmetic in the full simplicity proof. No spectral or PDE conclusion rests on floating-point values, and no previous unchanged certificate is rerun. The proof above provides every infinite-dimensional step. The supplied F and N are exact local carrying texts, not hashes or verdict premises. Build.py writes exact UTF-8 strings using write_bytes; req1 contains S and the full proof closure.

For literature grounding, native search_arxiv_theorems was actually used. Its piezoelectric, dielectric and material-inclusion results have different operators and are not imported. Public primary Arsen'ev, 'Behaviour of the scattering amplitude of the Helmholtz resonator near a resonance', Sbornik: Mathematics192(9)(2001)1259--1273, DOI10.1070/SM2001v192n09ABEH000592, was downloaded and its complete extracted paper read, especially Lemmas8--15 and Theorem1. His heat-semigroup scattering reduction studies a simple cavity eigenvalue, a decreasing sequence of exterior domains with a surface-difference condition, and a real ENERGY sequence approaching the real parts of complex resonances to a stated small error; it obtains a direction-averaged scattering-amplitude jump. That is related antecedent resonance physics. We do not invoke it: its domain/surface-difference condition is not established for our moving full collars, its parent scattering theorems are not imported, and our k is fixed while a real geometry parameter is tuned. Sections4--8 instead give the full direct variational proof, exact plane coupling and rotation. No priority claim is inferred from this bounded search.


# Carrying foundation F (complete exact text)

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




# Carrying endpoint proof N (complete exact text; historical status heading is provenance)

# Hostile physical endpoint test: a common exterior background cannot complete two fixed concentric walls

This is a complete candidate proof for inclusion in an extended fresh request. Until that request returns and is accepted it is AUTHOR_CANDIDATE, not covered by req1.

Fix the same original k,d and coefficient-one p. Let A=B_a(o), O=B_b(o), 0<a<b. Let C be any bounded smooth one-sided common obstacle with closure(C) disjoint from closure(O), such that A union C and O union C are admissible with connected exteriors. Claim: their full far fields cannot agree. Equivalently the ACTUAL field U of A union C cannot have zero trace on the whole sphere r=b. There is no size, symmetry, number-of-components or small-scattering assumption on C. This is a special original-incidence exclusion, not full-class uniqueness.

Suppose U vanished on both spheres. The actual connected shell a<r=|x-o|<b contains no C. Smoothness and spherical harmonics give the complete expansion

  U(r,theta)=sum_(l>=0) sum_(m=-l)^l u_lm(r)Y_lm(theta),

where each radial coefficient solves

  -(r^2 u_lm')'+l(l+1)u_lm=k^2 r^2 u_lm,
  u_lm(a)=u_lm(b)=0.                                (E1)

Multiplying by conjugate(u_lm) and integrating shows

  integral_a^b r^2|u_lm'|^2 + l(l+1) integral_a^b |u_lm|^2
       =k^2 integral_a^b r^2 |u_lm|^2
       <=k^2 b^2 integral_a^b |u_lm|^2.

Therefore every degree with l(l+1)>k^2 b^2 is identically zero. Only finitely many angular degrees remain. This is an all-mode estimate, not a cutoff approximation. At each remaining l, the radial solution with zero value at a is one-dimensional, since the real second-order ODE with both initial value and derivative zero has only the zero solution. A convenient nonzero solution is

  phi_l(r)=j_l(kr)y_l(ka)-y_l(kr)j_l(ka),

where j_l,y_l are spherical Bessel/Neumann functions. Their Wronskian j_l(z)y_l'(z)-j_l'(z)y_l(z)=1/z^2, obtained from the radial ODE and the sine/cosine base solutions or their recurrence, makes phi_l'(a) nonzero. Thus the ACTUAL shell field equals a finite sum

  V(x)=sum_(finite l,m) c_lm phi_l(|x-o|)Y_lm((x-o)/|x-o|). (E2)

Every summand solves Helmholtz on R3 minus {o}, so V is defined and smooth throughout the exterior of A, including the exterior of A union C. On that connected physical exterior, U-V is a homogeneous Helmholtz solution, vanishes on the nonempty shell, and hence vanishes everywhere by interior unique continuation. This is not an assumed equality in an inaccessible cavity; the shell belongs to G_(A union C), and V has a genuine global continuation there. Nor have the C sources been deleted by a moment argument: the actual field equality follows directly from the exhibited continuation of its full shell restriction.

For each fixed l, j_l(kr) and y_l(kr) are O(1/r) at real infinity. This follows directly from j0=sin(kr)/(kr), y0=-cos(kr)/(kr) and the usual finite-order recurrence, or their finite sine/cosine-over-r formulas. All Y_lm are bounded on the unit sphere. The finite sum V is therefore O(1/r), uniformly in direction. But the actual physical total U=p+s has |p|=1 and s=O(1/r). It cannot be O(1/r). Contradiction.

If the full far fields of the two actual obstacles were equal, Rellich and connectedness of G_(O union C) would identify their fields there. The outer member's whole zero trace, together with smoothness of U across r=b, would imply the forbidden trace U|_(r=b)=0. Conversely that zero trace would give equality by outgoing uniqueness. Thus the proof excludes exactly the original physical endpoint stated.

In particular every finite sequence of actual remote-ball descents in S(C), when A,O are these fixed balls and C is kept outside O, has J>0 at every stage. The descent mechanism and the strict absence of an attained zero coexist on actual original-plane fields. This is the concrete reason that descent, without the needed geometric variation/attainment proof, is not a counterpair construction. The conclusion does not prohibit nonconcentric or nonround walls, coupled changes of A/O, or other original methods. The old auxiliary two-ball incidences have no coefficient-one incoming plane and do not contradict it.

Foundations are the outgoing/unique-continuation arguments supplied in full in P. The additional radial ODE and energy argument above are complete and independent of old certificate outputs or verifier verdicts. No new computation, external theorem, source truncation or old unchanged certificate replay is required.


# New exact arithmetic source

```python
from fractions import Fraction as Q
import json
def add(a,b):
    c=a.copy()
    for j,v in b.items(): c[j]=c.get(j,Q(0))+v
    return {j:v for j,v in c.items() if v}
def mulx(a,c):return {j+1:v*c for j,v in a.items()}
q={0:{},1:{1:Q(-1)}}
for l in range(1,5):q[l+1]=add(mulx(q[l],2*l+1),{j:-v for j,v in q[l-1].items()})
expected={1:{1:Q(-1)},2:{2:Q(-3)},3:{1:Q(1),3:Q(-15)},4:{2:Q(10),4:Q(-105)},5:{1:Q(-1),3:Q(105),5:Q(-945)}}
assert all(q[l]==expected[l] for l in expected)
pi_lower=16*(Q(1,5)-Q(1,3*125))-4*Q(1,239)
pi_upper=16*Q(1,5)-4*(Q(1,239)-Q(1,3*239**3))
assert 3<pi_lower<pi_upper<Q(16,5)
xlo=Q(36);xhi=Q(1024,25)
gaps={'l3_numerator':xlo-15,'l4_numerator':10*xlo-105,'l5_numerator':-xhi*xhi+105*xlo-945,'l6_energy':42-Q(129,20)**2}
assert all(v>0 for v in gaps.values())
out={'arithmetic':'exact fractions; no PDE or finite-tail replacement','j_l_at_2pi_polynomials_in_1_over_z':{str(l):{str(j):str(v) for j,v in q[l].items()} for l in expected},'pi_Machin_lower':str(pi_lower),'pi_Machin_upper':str(pi_upper),'strict_positive_gaps':{k:str(v) for k,v in gaps.items()},'claim':'For all sufficiently small positive ka<1/20 the annulus with h=a+2pi/k has k^2 eigenspace exactly its radial n=2 mode. The finite checks supplement the all-l energy proof, not a truncation.'}
print(json.dumps(out,indent=2))

```

# Actual exact arithmetic output

```json
{
  "arithmetic": "exact fractions; no PDE or finite-tail replacement",
  "j_l_at_2pi_polynomials_in_1_over_z": {
    "1": {
      "1": "-1"
    },
    "2": {
      "2": "-3"
    },
    "3": {
      "3": "-15",
      "1": "1"
    },
    "4": {
      "4": "-105",
      "2": "10"
    },
    "5": {
      "5": "-945",
      "3": "105",
      "1": "-1"
    }
  },
  "pi_Machin_lower": "281476/89625",
  "pi_Machin_upper": "651864872/204778785",
  "strict_positive_gaps": {
    "l3_numerator": "21",
    "l4_numerator": "255",
    "l5_numerator": "723299/625",
    "l6_energy": "159/400"
  },
  "claim": "For all sufficiently small positive ka<1/20 the annulus with h=a+2pi/k has k^2 eigenspace exactly its radial n=2 mode. The finite checks supplement the all-l energy proof, not a truncation."
}

```

# Main scoped theorem

## statement

# Exact tuned actual-plane resonators and their complete target-wall test

Fix arbitrary k>0 and d in S^2 once and for all. The incident field throughout this statement is exactly p_d(x)=exp(ik x dot d), with coefficient one. Far fields use s(r omega)=exp(ikr)F(omega)/r+O(r^-2) and ordinary area measure on S^2, of total area 4pi.

(A) There exist 0<a<b<h<L<R, with b=a+pi/k and h=a+2pi/k, a fixed smooth radial diffeomorphism family T_sigma equal to (1+sigma)x near closure(B_h) and to the identity near and outside S_L, numbers epsilon_0,sigma_0>0, and choices sigma_epsilon in(-sigma_0,sigma_0) tending to zero and rotations O_epsilon, for every 0<epsilon<epsilon_0, as follows. Set
 C_epsilon={x:h<r<L, (r-h)(L-r)(1-x_3/r)>epsilon^2},
 C'_epsilon=O_epsilon T_(sigma_epsilon)(C_epsilon),
 D_epsilon=B_(a(1+sigma_epsilon)) union C'_epsilon,
 E_epsilon=B_(b(1+sigma_epsilon)) union C'_epsilon.
Both D_epsilon and E_epsilon are bounded open one-sided C-infinity obstacles, contained in the fixed B_L, with connected exteriors. Their volume difference stays bounded below by a positive number. Let U_epsilon be the ACTUAL total scattering solution for D_epsilon with that fixed p_d. There are nonzero complex numbers alpha_epsilon with |alpha_epsilon| tending to infinity such that the zero extensions, pulled back by O_epsilon T_(sigma_epsilon), satisfy
 U_epsilon(O_epsilon T_(sigma_epsilon)x)/alpha_epsilon -> phi(x) strongly in H1(B_R).
Here phi is zero off Omega={a<r<h} and equals N sin(k(r-a))/r there, N=sqrt(k)/(2pi), so ||phi||_L2=1; k^2 is a SIMPLE eigenvalue of the FULL Dirichlet cavity operator, not merely of its radial restriction. In particular phi has the complete internal nodal sphere r=b.

(B) With M_epsilon=integral_(a(1+sigma_epsilon)<r<b(1+sigma_epsilon)) |U_epsilon|^2 dx and J_epsilon=integral_(r=b(1+sigma_epsilon)) |U_epsilon|^2 dS, one has
 M_epsilon/|alpha_epsilon|^2 -> 1/2,  M_epsilon -> infinity,  J_epsilon/M_epsilon -> 0.
Nonetheless J_epsilon>0 for EVERY positive epsilon in this construction and D_epsilon,E_epsilon have unequal full complex far fields. No claim that J_epsilon itself tends to zero is made. Let F_epsilon be the actual scattered far field of D_epsilon, and F_L that of the filled ball B_L for the same fixed p_d. The choices can be made so that
 liminf_(epsilon->0) ||F_epsilon-F_L||_L2(S^2) >= 2sqrt(pi)/k.
Thus actual excitation and a small relative full target trace do not give an exact target wall or convergence to the filled-ball datum.

(C) The choices in(A) arise from the ACTUAL exterior variational operator at the fixed real k, not a model pole or an arbitrary forcing. In the reference zero-extension space V_epsilon, put ell(v)=integral_Omega phi v and W_epsilon=ker(ell) intersect V_epsilon. The full outgoing bilinear form B_sigma is defined in the proof. There is a uniformly bounded inverse on W_epsilon for small epsilon and |sigma|<=sigma_0. Define w=phi+v, v in W_epsilon, by B_sigma(w,t)=0 for all t in W_epsilon, and z=B_sigma(w,phi). The physical outgoing extension of w has far field f_(epsilon,sigma). The exact identities are
 Im z=-k||f_(epsilon,sigma)||_2^2,
 z -> k^2[(1+sigma)-(1+sigma)^3] uniformly on this sigma interval,
 ell(U_(epsilon,sigma;e))=4pi f_(epsilon,sigma)(-e)/z.
Here U_(epsilon,sigma;e) is the pulled-back ACTUAL total solution for incident p_e before rotating the obstacle. For each epsilon a real sigma_epsilon with Re z=0 exists and tends to zero; z is never zero there. A maximizing direction e_epsilon and a rotation O_epsilon e_epsilon=d give(A). These identities retain the entire outgoing DtN, including every angular degree and low mode. The compressed outgoing w has a cavity volume forcing and is not asserted to be a homogeneous physical total field.

Scope: this is an actual tuned fixed-plane excitation theorem and a hostile complete-target test, not an original same-data counterpair or full-class uniqueness. The exact positive-aperture concentric-wall exclusion is an antecedent supplied with its full proof. No continuous selection of sigma_epsilon or O_epsilon is required. No global continuation, amplitude-normalized incident wave, disappearing source, or admissible limiting shield is claimed.

## proof

Sections1--9 establish all clauses (A)--(C), with the full carrying foundations and exact arithmetic supplied above. The original full inverse-scattering alternative remains UNRESOLVED.


# Extended whole-wall repair proof

# Executed nonlinear target-wall repair test

Status on writing: complete author candidate, outside actual req1 until independently submitted with its complete parent proof. This is an application of the classical simple-shell-eigenspace obstruction, not a new general uniqueness principle.

## D. Uniform nonround target neighborhood for the ACTUAL tuned sequence

For the constants a,b,h,L and actual same-plane fields U_epsilon in S(A)--(C), there exists delta_*>0 independent of sufficiently small epsilon such that U_epsilon cannot vanish on the WHOLE smooth radial graph
 Gamma_(epsilon,rho)={(b(1+sigma_epsilon)+rho(omega))omega:omega in S^2}
for ANY real C-infinity rho with ||rho||_(C^1(S^2))<delta_*. The norm here is a fixed physical-length C^1 norm. Every such graph encloses the inner ball and is strictly inside the common shield. Thus replacing the target ball by its radial-graph interior, while retaining the actual common shield, cannot give an original same-data pair in this entire neighborhood. No symmetry of rho is imposed. In particular the small relative full trace in S(B), the unbounded actual shell mass and the limiting complete nodal sphere cannot be repaired by real wall corrections tending to zero in C^1. This does not exclude distant target geometries, a different inner wall, or the general original problem.

## Proof with its full spectral and physical dependency

Consider the fixed shell Q={a<r<b}. The explicit function psi(r)=sin(k(r-a))/r is strictly positive on Q and zero on both spheres. It solves -Delta psi=k^2 psi. The first Dirichlet eigenvalue of Q is simple and equals k^2; hence the second is strictly larger than k^2. Here are the needed details, including the full angular space. On a bounded smooth connected domain, minimize integral|grad f|^2 among H_0^1 functions of L2 norm1. The Poincare bound follows by zero extension into a fixed cube and one-dimensional integration. A minimizing sequence has a weak H1 and strong L2 subsequence by the fixed-cube Fourier-tail proof in F. Weak lower semicontinuity gives a minimizer and the Lagrange-multiplier equation -Delta f=lambda_1 f. Its absolute value is also a minimizer because |grad |f||<=|grad f| and the variational lower bound forces equality. Taking a real minimizer gives a nonnegative nonzero eigenfunction. Elliptic interior regularity makes it smooth, and it is strictly positive: it is superharmonic since Delta f=-lambda_1 f<=0, so the strong minimum principle on balls, propagated along a connected chain of balls, excludes an interior zero. This principle follows from the harmonic comparison/mean-value inequality, or by adding a strictly subharmonic radial quadratic barrier in a small ball; it uses no boundary sign assumption beyond nonnegativity. If a real first eigenfunction changed sign, its absolute value would be strictly positive throughout the connected domain, while continuity of the original would force an interior zero. Thus every real first eigenfunction has one sign. Two linearly independent such functions would have a nonzero real linear combination orthogonal to one positive first eigenfunction, contradicting this sign fact. The eigenspace is therefore one-dimensional over R and over C after taking real and imaginary parts.

The Dirichlet inverse of -Delta, defined by its positive gradient form, is a compact self-adjoint positive operator on L2: its range is bounded in H_0^1 and the above inclusion is compact. The elementary compact self-adjoint spectral construction by successive maxima on orthogonal complements supplies ordered eigenvalues tending to infinity, with finite multiplicities and the min-max formula. Equivalently one obtains the first two needed values by the same constrained minimization, with compactness preserving orthogonality. Orthogonality of different eigenvalues follows by integration by parts. The positive explicit psi cannot be orthogonal to the positive first eigenfunction, so its eigenvalue is lambda_1(Q)=k^2. Simplicity and compactness give lambda_2(Q)>k^2. This is the FULL Dirichlet spectrum; no radial restriction is used.

Let sigma be small and rho be any real smooth function with small C^1 norm. On closure(Q) define a diffeomorphism in polar coordinates by
 H_(sigma,rho)(r,omega)=((1+sigma)r+eta(r)rho(omega))omega,
where eta is a fixed smooth function with eta(a)=0, eta(b)=1. Choose it bounded with bounded derivative. For sufficiently small |sigma|+||rho||_C1 this is one-to-one: it preserves each angular ray, its radial derivative is positive, and its radius remains positive. Its inverse and first derivatives are uniformly bounded. It maps Q to the actual shell Q_(sigma,rho) between the inner sphere r=a(1+sigma) and the target graph. Its derivative tends uniformly to the identity in physical Cartesian coordinates since a>0 is fixed. Consequently the pulled-back gradient and mass satisfy, for every f in H_0^1(Q),
 (1-C eta_*) integral_Q|grad f|^2 <= integral_(Q_(sigma,rho))|grad(f composed H^-1)|^2 <=(1+C eta_*) integral_Q|grad f|^2,
 (1-C eta_*) integral_Q|f|^2 <= integral_(Q_(sigma,rho))|f composed H^-1|^2 <=(1+C eta_*) integral_Q|f|^2,
where eta_*=|sigma|+||rho||_C1 and C depends only on the fixed a,b,eta. These follow directly from det DH and DH^-1 DH^-T; their eigenvalues converge uniformly to1. Diffeomorphism pullback preserves H_0^1, as follows by smooth approximation and these norm bounds. Applying the min-max formula to every two-dimensional trial space gives
 lambda_2(Q_(sigma,rho)) >= [(1-C eta_*)/(1+C eta_*)] lambda_2(Q)>k^2
once eta_* is sufficiently small. Choose the bound also to keep the graph strictly between the inner sphere and r=h(1+sigma). Since sigma_epsilon->0, one fixed delta_*>0 and sufficiently small epsilon make this valid for ALL rho in the asserted C^1 neighborhood, regardless of their higher derivatives.

Now suppose the actual U_epsilon had zero trace on the WHOLE graph. It is already zero on the whole inner sphere, and is a smooth Helmholtz solution in the connected fluid shell Q_(sigma_epsilon,rho), which is disjoint from the common shield. Thus its restriction is an H_0^1 eigenfunction with eigenvalue k^2 unless it is zero. The latter would force U_epsilon=0 throughout the connected actual exterior by unique continuation F, contradicting the nonzero plane at infinity. If it is nonzero, lambda_2>k^2 implies that k^2 must be the FIRST eigenvalue (if there were none, there would be no restriction at all). That eigenspace is one-dimensional with a positive real eigenfunction by the argument above. Hence U_epsilon=c psi_rho on the shell for some nonzero complex c and a real psi_rho. Put zeta=c/bar(c), |zeta|=1. The field U_epsilon-zeta bar(U_epsilon) solves the real constant-coefficient Helmholtz equation on the SAME connected actual exterior and vanishes on its nonempty open shell. Interior unique continuation F gives
 U_epsilon=zeta bar(U_epsilon)
throughout that physical exterior. This does not require bar(U_epsilon) to be outgoing; only its local real-coefficient PDE is used for unique continuation.

At infinity U_epsilon=p_d+s_epsilon and s_epsilon=O(1/r). Therefore
 exp(ik x dot d)-zeta exp(-ik x dot d)=O(1/|x|).
On x=t d, take t_n=2pi n/k and t'_n=(2pi n+pi/2)/k. Both eventually lie outside the bounded obstacle. The first sequence forces zeta=1 and the second forces zeta=-1, a contradiction. Thus no such graph is a whole zero wall. If its enclosed solid together with C'_epsilon had the same full far field as D_epsilon, Rellich would identify the fields on the connected outer exterior and yield the forbidden whole trace. Its exterior is indeed connected: the radial graph lies inside r=h(1+sigma_epsilon), is star-shaped about the inner ball, and the north passage through the shield remains open. All boundaries are smooth and separated. This proves(D) on actual admissible competitors.

## Exact scope and consequence for the proposed repair

The proof uses BOTH complete physical walls and the actual coefficient-one plane. It imposes a neighborhood only on this hostile construction, not on the original uniqueness target. The limiting excited cavity field has a ground-mode SUBSHELL between a and b; that distinction is decisive. Arbitrarily large physical amplitude in the full excited cavity does not change this subshell's spectral gap. This executes a nonlinear real-wall correction test beyond the exact spherical endpoint: no small C^1 correction of the target wall can repair these particular actual fields. It does not show that their unnormalized J diverges, nor that every resonator or distant second wall is impossible. No general compactness, source deletion, smooth limiting exterior or full-class uniqueness follows.

The spectral obstruction itself is classical and appeared in earlier reference-neighborhood work. The new content here is its exact application to the actual tuned, fixed-plane, unbounded-mass sequence with normalized complete zero-wall limit, including a uniform nonround correction neighborhood. It is not counted as a newly discovered general theorem. Every carrying argument is supplied above and in the complete parent A/F/N proof; no old PASS is used as a premise.


# Extended main scoped theorem

## statement

# Exact tuned actual-plane resonators and their complete target-wall test

Fix arbitrary k>0 and d in S^2 once and for all. The incident field throughout this statement is exactly p_d(x)=exp(ik x dot d), with coefficient one. Far fields use s(r omega)=exp(ikr)F(omega)/r+O(r^-2) and ordinary area measure on S^2, of total area 4pi.

(A) There exist 0<a<b<h<L<R, with b=a+pi/k and h=a+2pi/k, a fixed smooth radial diffeomorphism family T_sigma equal to (1+sigma)x near closure(B_h) and to the identity near and outside S_L, numbers epsilon_0,sigma_0>0, and choices sigma_epsilon in(-sigma_0,sigma_0) tending to zero and rotations O_epsilon, for every 0<epsilon<epsilon_0, as follows. Set
 C_epsilon={x:h<r<L, (r-h)(L-r)(1-x_3/r)>epsilon^2},
 C'_epsilon=O_epsilon T_(sigma_epsilon)(C_epsilon),
 D_epsilon=B_(a(1+sigma_epsilon)) union C'_epsilon,
 E_epsilon=B_(b(1+sigma_epsilon)) union C'_epsilon.
Both D_epsilon and E_epsilon are bounded open one-sided C-infinity obstacles, contained in the fixed B_L, with connected exteriors. Their volume difference stays bounded below by a positive number. Let U_epsilon be the ACTUAL total scattering solution for D_epsilon with that fixed p_d. There are nonzero complex numbers alpha_epsilon with |alpha_epsilon| tending to infinity such that the zero extensions, pulled back by O_epsilon T_(sigma_epsilon), satisfy
 U_epsilon(O_epsilon T_(sigma_epsilon)x)/alpha_epsilon -> phi(x) strongly in H1(B_R).
Here phi is zero off Omega={a<r<h} and equals N sin(k(r-a))/r there, N=sqrt(k)/(2pi), so ||phi||_L2=1; k^2 is a SIMPLE eigenvalue of the FULL Dirichlet cavity operator, not merely of its radial restriction. In particular phi has the complete internal nodal sphere r=b.

(B) With M_epsilon=integral_(a(1+sigma_epsilon)<r<b(1+sigma_epsilon)) |U_epsilon|^2 dx and J_epsilon=integral_(r=b(1+sigma_epsilon)) |U_epsilon|^2 dS, one has
 M_epsilon/|alpha_epsilon|^2 -> 1/2,  M_epsilon -> infinity,  J_epsilon/M_epsilon -> 0.
Nonetheless J_epsilon>0 for EVERY positive epsilon in this construction and D_epsilon,E_epsilon have unequal full complex far fields. No claim that J_epsilon itself tends to zero is made. Let F_epsilon be the actual scattered far field of D_epsilon, and F_L that of the filled ball B_L for the same fixed p_d. The choices can be made so that
 liminf_(epsilon->0) ||F_epsilon-F_L||_L2(S^2) >= 2sqrt(pi)/k.
Thus actual excitation and a small relative full target trace do not give an exact target wall or convergence to the filled-ball datum.

(C) The choices in(A) arise from the ACTUAL exterior variational operator at the fixed real k, not a model pole or an arbitrary forcing. In the reference zero-extension space V_epsilon, put ell(v)=integral_Omega phi v and W_epsilon=ker(ell) intersect V_epsilon. The full outgoing bilinear form B_sigma is defined in the proof. There is a uniformly bounded inverse on W_epsilon for small epsilon and |sigma|<=sigma_0. Define w=phi+v, v in W_epsilon, by B_sigma(w,t)=0 for all t in W_epsilon, and z=B_sigma(w,phi). The physical outgoing extension of w has far field f_(epsilon,sigma). The exact identities are
 Im z=-k||f_(epsilon,sigma)||_2^2,
 z -> k^2[(1+sigma)-(1+sigma)^3] uniformly on this sigma interval,
 ell(U_(epsilon,sigma;e))=4pi f_(epsilon,sigma)(-e)/z.
Here U_(epsilon,sigma;e) is the pulled-back ACTUAL total solution for incident p_e before rotating the obstacle. For each epsilon a real sigma_epsilon with Re z=0 exists and tends to zero; z is never zero there. A maximizing direction e_epsilon and a rotation O_epsilon e_epsilon=d give(A). These identities retain the entire outgoing DtN, including every angular degree and low mode. The compressed outgoing w has a cavity volume forcing and is not asserted to be a homogeneous physical total field.

Scope: this is an actual tuned fixed-plane excitation theorem and a hostile complete-target test, not an original same-data counterpair or full-class uniqueness. The exact positive-aperture concentric-wall exclusion is an antecedent supplied with its full proof. No continuous selection of sigma_epsilon or O_epsilon is required. No global continuation, amplitude-normalized incident wave, disappearing source, or admissible limiting shield is claimed.


(D) In addition, there is a fixed delta_*>0 such that for all sufficiently small positive epsilon the ACTUAL U_epsilon does not vanish on the WHOLE radial graph r=b(1+sigma_epsilon)+rho(omega) for any real smooth rho with ||rho||_C1<delta_*. These graphs define admissible target obstacles with the same outside shield. Thus no C1-small real wall correction of this limiting internal nodal sphere yields a physical same-data pair. This is a uniform nonround endpoint test of the construction, not full-class uniqueness. The proof uses the complete Dirichlet second-eigenvalue gap of the inner subshell and the actual plane asymptotics.

## proof

The complete parent proof establishes(A)--(C). The appended complete proof B establishes(D) and its actual applicability. Original Goal ACTIVE/UNRESOLVED.


Use AGENTS.md to verify the above proof for the statement.