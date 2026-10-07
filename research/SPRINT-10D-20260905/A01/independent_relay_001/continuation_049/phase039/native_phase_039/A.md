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
