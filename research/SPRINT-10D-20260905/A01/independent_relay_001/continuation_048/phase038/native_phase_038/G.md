# Complete actual forced-field estimate, including all cavity resonances

## G1. Actual domains and a complete outward fluid collar

Use(D)'s fixed geometry. The cavity Omega is connected. A path in the connected exterior of K joining two cavity points can have its excursions outside E_h replaced by paths in an obstacle-free inner collar of partial E_h. Such a collar exists since closure(K) is strictly inside E_h. The same argument, followed by the north passage from section6 of A, proves connected exterior for K union C_epsilon. Its two sets of boundary components are separated and smooth, hence it is original admissible. The auxiliary truncations below are used only as Hilbert spaces/PDE estimates, not as proposed original obstacles.

Write Delta=ell-h and delta_epsilon=epsilon^2/(4Delta). For sufficiently small epsilon,

 {h<=xi<=h+delta_epsilon} is entirely fluid,                            (G1)

because g(xi)<=Delta delta_epsilon and 0<=1-eta<=2, so g(1-eta)<=epsilon^2/2<epsilon^2. This is a COMPLETE collar around the cavity, not only an aperture at one pole. This geometric fact will supply a lower spectral detuning bound. In contrast, a mere upper bound on eigenvalue displacement or an imaginary resonance width would not supply that bound.

Fix h<t_0<t_1<t_2<t_3<ell, independent of epsilon. Define the bounded inner fluid Q_epsilon to be the portion xi<t_3 of the ACTUAL fluid outside K union C_epsilon, and impose homogeneous Dirichlet conditions also at its artificial end xi=t_3. Define the outer fluid P_epsilon to be the portion xi>t_0 of the ACTUAL fluid outside C_epsilon, with Dirichlet condition also at xi=t_0. The boundary intersections at these fixed cuts are Lipschitz for each sufficiently small epsilon: in the transverse sphere chart the passage radius is a positive smooth function of xi, and its intersection with a constant-xi cut is transverse. No uniform high-derivative corner regularity is used. Zero extensions identify H_0^1(Q_epsilon) with a subspace of H_0^1(E_(t_3) minus closure(K)); an exterior function for P_epsilon is zero on the filled E_(t_0) and C_epsilon. We use only first-order variational estimates at these artificial cuts.

The inner spaces converge to H_0^1(Omega) in the following exact sense. Every element of H_0^1(Omega), extended by zero, belongs to every inner space, since the full cavity is fluid. If v_epsilon in the inner spaces is H1-bounded after zero extension, a weak subsequential limit is zero almost everywhere outside Omega: on every compact set of h<xi<t_3 away from the north axis, g(1-eta)>epsilon^2 eventually, so that set is solid. The axis has three-dimensional measure zero. The limit is also zero in K. A global H1 function zero on one side of a smooth boundary has zero trace there; this follows by flattening the boundary and the one-dimensional H1 continuity of almost every normal slice. Conversely the zero extension of an H_0^1 function is H1, as seen by compactly supported approximation. Applying this characterization to the fixed smooth Omega identifies the weak limit with H_0^1(Omega). These arguments use no trace removal on a positive-capacity surface.

The Dirichlet eigenvalues of Q_epsilon converge in order, including all multiplicities, to those of Omega. Here is the needed min-max proof. Zero extension into a fixed cube gives a uniform compact embedding for the H1-bounded functions, by the Fourier-tail argument in F/A. The inclusion of the fixed cavity gives lambda_j(Q_epsilon)<=lambda_j(Omega). For a lower bound take the first j orthonormal eigenfunctions along any subsequence approaching a lower limit of lambda_j. Their energies are bounded by this upper bound, so a further subsequence converges strongly in L2 and weakly in H1 to j orthonormal elements of H_0^1(Omega). For every fixed linear combination the weak lower energy bound is at most the subsequential limit of lambda_j times its norm squared. Min-max on their j-dimensional span yields lambda_j(Omega)<=liminf lambda_j(Q_epsilon). This proves convergence. Spectral existence/compactness follows from the shifted gradient form as in A section5; the argument does not assume smooth eigenfunctions on the moving artificial corners.

## G2. A polynomial gap for the COMPLETE resonant cluster

Let lambda=k^2. If lambda is not an eigenvalue of Omega, the preceding convergence and the fixed-domain eigenvalue divergence give a fixed gap from the spectrum of Q_epsilon near lambda. Suppose instead it is an eigenvalue, with arbitrary multiplicity r. Let E be its full eigenspace and let L be the span of every cavity eigenfunction with eigenvalue strictly below lambda. Both are finite dimensional. All their functions are smooth up to the fixed boundary, by the fixed-chart Dirichlet estimates in F. No symmetry of K or of these eigenfunctions is assumed.

For small delta>0 let Omega_delta=E_(h+delta) minus closure(K). Choose a smooth vector field V equal to partial_xi X near the outer boundary and zero near K, realized by a fixed radial-coordinate cutoff near xi=h. Its time-zero deformation can explicitly be taken as xi->xi+delta rho(xi), with rho=1 near h and rho=0 near K. For small delta its derivative is positive; extending it as the identity inside its cutoff region gives a smooth diffeomorphism T_delta:Omega->Omega_delta. On the outer boundary its normal speed v=V dot nu=|partial_xi X| is strictly positive and bounded below, since the coordinate direction is orthogonal to the ellipsoid. All required fixed derivatives are bounded uniformly for small delta.

Pull back the form a_delta-multiplied-lambda-mass to the fixed space:

 Q_delta(f,g)=integral_(Omega_delta)(grad(f composed T_delta^-1) dot grad(conjugate(g) composed T_delta^-1)-lambda(f composed T_delta^-1)(conjugate(g) composed T_delta^-1)).

It has a uniform Taylor expansion through first order with O(delta^2) remainder on the FINITE-dimensional space L+E, because the pulled-back metric and Jacobian are smooth in delta. For f,g in E its derivative is

 Q'_0(f,g)=-integral_(partial E_h) v partial_nu f conjugate(partial_nu g) dS.     (G2)

To verify the sign and all terms, differentiating the Jacobian and inverse metric gives the volume expression

 integral_Omega [div V(grad f dot grad conjugate(g)-lambda f conjugate(g))
       -grad f dot (DV+DV^T)grad conjugate(g)].

Using -Delta f=lambda f and the same equation for g, this is the divergence of

 V(grad f dot grad conjugate(g)-lambda f conjugate(g))
 -(V dot grad f)grad conjugate(g)-(V dot grad conjugate(g))grad f.

Both functions have zero whole Dirichlet trace, so their boundary gradients are normal. The boundary expression is -V dot nu times the product of normal derivatives. V vanishes at the inner boundary, giving(G2). This is a full fixed-domain integration by parts; no arbitrary projection changes the Dirichlet domain.

The Hermitian Gram form on the right without its minus sign is POSITIVE DEFINITE on E. If its value on f is zero, the continuous normal derivative is zero on ALL partial E_h, since v>0. Together with f's zero value there, extending f by zero through this boundary gives a distributional Helmholtz solution locally (both possible interface terms vanish in Green's formula). Local elliptic analyticity and connected cavity continuation then imply f=0 in Omega. Compactness of the unit sphere in the finite-dimensional E therefore gives a number beta>0 with the Gram form>=beta||f||_L2^2. This uses the full outer trace of the full eigenspace, not division by a normal derivative at a pole or an unproved simple mode.

At delta=0, Q_0 is strictly negative on L, zero on E and has zero mixed block. If L is nonzero, let gap>0 be its spectral gap below lambda. Taylor expansion yields for f=l+e

 Q_delta(f,f)<=-gap||l||^2/2-beta delta||e||^2
                   +C delta||l||||e||+C delta^2||e||^2

for small delta, after absorbing the bounded O(delta) change of the L block. Young's inequality bounds the mixed term by gap||l||^2/4+C' delta^2||e||^2. Consequently for sufficiently small delta,

 Q_delta(f,f)<=-c delta(||l||^2+||e||^2).                              (G3)

If L is zero only the E estimate is needed. The deformed mass is uniformly comparable with the original L2 norm on this finite span. Applying min-max to its diffeomorphic image, of dimension dim(L)+r, shows that even the HIGHEST eigenvalue in the cluster satisfies

 lambda_(dim(L)+r)(Omega_delta)<=lambda-c' delta.                       (G4)

By(G1), Omega_(delta_epsilon) is contained in Q_epsilon. Dirichlet domain monotonicity (zero extend each trial function in min-max) therefore bounds every eigenvalue in the Q_epsilon cluster above by lambda-c' delta_epsilon. Ordered spectral convergence keeps every other eigenvalue a fixed distance from lambda for small epsilon. Thus, whether or not the limiting cavity is resonant,

 dist(k^2,spectrum(-Delta_(Q_epsilon)))>=c epsilon^2.                   (G5)

For high eigenvalues a fixed positive separation is immediate; only finitely many near k^2 needed the convergence argument. The Dirichlet spectral expansion now gives

 ||(-Delta_(Q_epsilon)-k^2)^-1||_(H^-1 -> H_0^1)<=C epsilon^-2,          (G6)

using the energy norm on H_0^1. To see the norm explicitly, the squared energy and dual-energy norms have weights mu_j and mu_j^-1, respectively, so the operator norm is sup_j mu_j/|mu_j-k^2|. The first eigenvalue has a uniform positive lower bound by enclosing Q_epsilon in a fixed cube, and(G5) controls the finite-frequency portion while the high-frequency ratio is bounded. No pointwise Green function or spectral truncation approximation is used.

## G3. The actual OUTER truncated outgoing inverse is uniform

Fix a sphere S_T strictly outside E_ell. Work on the single ambient H1(B_T), and let V_epsilon^out consist of the functions zero almost everywhere on E_(t_0) union C_epsilon. Their limit is V_0^out={v in H1(B_T):v=0 on E_ell}. Every limit-space element belongs to every V_epsilon^out. Any H1-bounded weak limit of elements of V_epsilon^out is in V_0^out by the same eventual-solid/axis-measure-zero argument as G1. This proves the actual weak-membership and constant-recovery assertions required below, without a moving boundary norm estimate.

On the ambient space use the EXACT form

 a(v,w)=integral_(B_T)(grad v dot grad conjugate(w)-k^2 v conjugate(w))
                      -<T_k gamma v,gamma w>,

where T_k is the full outgoing exterior sphere DtN of foundation F, with all low and high modes included. Zero values in the filled solids make this the exact form on each outer fluid. The positive reference a_0 is integral|grad v|^2 plus sum(l+1)/T times squared outer trace, as in F. It is coercive on the entire ambient H1(B_T), by the same compactness/constant argument, hence uniformly on every subspace. The remainder K=a-a_0 is compact from the ambient H1 space to its dual: the mass term uses compact L2 inclusion, and the DtN remainder uses the full decaying multiplier tail proved in F.

On V_0^out this is the fixed actual ellipsoid exterior problem, so its homogeneous kernel is zero by the imaginary outgoing identity, Rellich and connected-exterior uniqueness in F. It is consequently invertible there. Invertibility for small epsilon, with a UNIFORM bound on the full dual-to-H1 inverse, follows by the following contradiction, not a uniform-geometry assertion. If no uniform lower bound existed there would be v_n in V_epsilon_n^out with H1 norm1, epsilon_n->0 and restricted dual norm of a(v_n,.) tending0. Weak membership gives a weak limit v in V_0^out. Testing against every fixed element of V_0^out, allowed by constant recovery, shows a(v,.)=0 there; hence v=0. Testing the approximate equation against v_n and using compactness of K makes a_0(v_n,v_n)->0, contradicting coercivity. Each restricted operator is I plus a compact operator of index zero after reference-form identification, so the lower bound also gives surjectivity. Its inverse norm is uniformly bounded. This uses the actual outgoing condition and covers forcing supported in the neck as well as the plane load; it does not assume that the moving corners have uniform H2 estimates.

## G4. Exponential suppression in the ACTUAL narrow middle passage

Fix a closed coordinate interval I=[alpha,beta] strictly inside (h,ell) and containing [t_0,t_3] strictly inside it. For small epsilon, the only fluid in this annulus is the north cap g(xi)(1-eta)<epsilon^2. In the sphere chart s=(omega_1,omega_2), eta=sqrt(1-|s|^2), it is exactly

 |s|^2<2epsilon^2/g(xi)-epsilon^4/g(xi)^2.                              (G7)

The radius is positive and at most C epsilon uniformly on I. The map (xi,s)->X is smooth and uniformly bi-Lipschitz with bounded fixed derivatives on a fixed chart I times {|s|<s_0}; its Jacobian and ellipticity constants are bounded above and below. This chart INCLUDES the physical north axis s=0. The south axis in this annulus lies in the solid. No flat-tube replacement is being made: we use uniform comparisons with this exact transformed metric.

At almost every xi, the actual U_epsilon has zero trace on the circumference of the fluid cap, which is part of the actual Dirichlet obstacle. Its slice therefore belongs to H_0^1 of that disk. Zero extension into a disk of radius C epsilon and scaling the fixed-disk Poincare inequality give

 integral_neck(J) |U_epsilon|^2 <= C epsilon^2 integral_neck(J)|grad U_epsilon|^2   (G8)

for each interval J inside I. The metric comparability just noted accounts for all Jacobians and physical gradients. No normal-source term is discarded: the side trace is genuinely zero on C_epsilon, and the cut ends will be removed by a cutoff.

For any real smooth cutoff chi(xi) compactly supported in J, testing the ACTUAL homogeneous Helmholtz equation against chi^2 conjugate(U_epsilon) gives the exact real identity

 integral |grad(chi U_epsilon)|^2-k^2 integral|chi U_epsilon|^2
                  =integral |grad chi|^2 |U_epsilon|^2.                 (G9)

The field is the original forced field; the equation is homogeneous locally in the passage, and the cutoff test vanishes on every side wall and cut end. No bound on the solution has been assumed. Applying(G8) to chi U and taking epsilon small absorbs the k^2 term. Choose chi=1 on the interval obtained from J by removing L epsilon at each end, with |grad chi|<=C/(L epsilon). Applying(G8) also to U on J then gives

 E(J shrunk by L epsilon)<= (C_1/L^2) E(J),
 E(J)=integral_neck(J)(|grad U_epsilon|^2+|U_epsilon|^2).                (G10)

The constants are uniform over all such subintervals in I; choose fixed L large so C_1/L^2<=1/2. Iterate at least c_0/epsilon steps while retaining a fixed smaller interval I_mid containing [t_1,t_2]. It follows that

 ||U_epsilon||_(H1(neck(I_mid)))<=C exp(-gamma/epsilon) N_epsilon,
 N_epsilon=||u_epsilon||_(H1(B_T)).                                    (G11)

Here E(I)<=N_epsilon^2 since it is an actual physical subset; gamma>0 incorporates the square root when passing from E to H1. This is an a priori inequality for the complete actual solution, not a normalization that changes its incidence. It has retained the variable cross-section and both relevant physical axis statuses.

## G5. Glue the ACTUAL field using a polynomial inner inverse and full outgoing outer inverse

Choose a fixed smooth chi(xi) equal1 for xi<=t_1 and zero for xi>=t_2. Extend it smoothly as the constant1 through the focal segment and K. Its derivative support is in [t_1,t_2], where(G11) applies. Set

 w_in=chi U_epsilon on Q_epsilon, w_out=(1-chi)U_epsilon on P_epsilon,

and use their zero extensions into the complementary filled sets inside B_T. Then w_in is in H_0^1(Q_epsilon), w_out is in V_epsilon^out, and u_epsilon=w_in+w_out exactly. The products vanish near their respective artificial end boundaries; they also have actual zero trace on every original obstacle boundary. Thus these are legitimate variational functions even at the artificial corners.

The exact equations are

 (-Delta-k^2)w_in=-2 grad chi dot grad U_epsilon-(Delta chi)U_epsilon,

while the outer equation has the opposite commutator and, on S_T, the ACTUAL original-plane load

 f_p=partial_r p-T_k p.

The signs follow by the product rule for -Delta. The fixed smooth cutoff derivatives bound the commutator norm in each relevant H^-1/dual space by C||U_epsilon||_(H1(neck(I_mid))). There are no distributional surface loads at the artificial cuts, because each multiplier is constant in a neighborhood of that cut; original solid boundaries carry zero product traces and are handled by their Dirichlet variational spaces. We have not asserted that the zero extensions solve a source-free equation across an original wall.

Apply(G6) to the inner problem and G3 to the outer problem. The fixed plane load is bounded in the outer dual by the fixed trace theorem, independently of epsilon. Therefore

 ||w_in||_H1 <= C epsilon^-2 exp(-gamma/epsilon) N_epsilon,
 ||w_out||_H1 <= C[1+exp(-gamma/epsilon) N_epsilon].                    (G12)

The energy norm and H1 norm on the bounded inner space are uniformly equivalent by the containing-cube Poincare inequality. All extensions in(G12) have the same H1 norms as their restrictions. Summing them gives

 N_epsilon <= C+C(1+epsilon^-2)exp(-gamma/epsilon)N_epsilon.

For sufficiently small epsilon the last coefficient is at most1/2 and is absorbed. This proves the uniform ACTUAL field bound. Since chi=1 on the whole fixed cavity Omega, the first inequality in(G12) now proves(D1), including its exponentially small unnormalized cavity norm. The estimate does not normalize the scattering field or the incident plane, and it deals with the full excited resonant cluster by its actual real detuning.

For a compact fixed smooth target surface inside Omega the fixed trace inequality H1(Omega)->L2(Sigma) is bounded: cover Sigma by interior flattened charts, use one-dimensional normal-slice trace bounds and a partition of unity. This gives the claimed J convergence. The L2 mass on every fixed measurable subregion is bounded by the full cavity L2 norm and likewise tends to zero. Applying this to K=E_a in(B) proves the asserted excited-Z application. Part(A) already excludes an attained positive-parameter zero for those particular fixed walls; no limit obstacle has been claimed admissible.

## G6. Full scope, hostile tests and dependencies

The proof uses the COMPLETE all-mode outgoing foundation F, the smooth confocal coordinate/actual-obstacle geometry in A sections1,6, and the standard compact form/min-max and fixed-boundary estimates supplied explicitly in F/A and G1--G3. It does not use prior PASS labels, the phase037 conditional Z=0 theorem, or a theorem about resonance widths. All new dependence on epsilon is proved in G1--G5 on the actual fluid geometry. The only spectral perturbation estimate used is the explicitly derived finite trial-space inequality(G3), not an imported analytic eigenbranch theorem or a simple-eigenvalue selection. The relevant boundary normal Gram includes the entire eigenspace and whole outer surface.

Hostile test1: a complex resonance pole with exponentially small imaginary part does not imply(G5); here(G5) is established using the actual complete outward collar and min-max. Hostile test2: a merely nonzero or tiny opening need not give(G1); if the shielding inner wall is tuned inward by epsilon-dependent amounts, our fixed collar inclusion may fail. Hostile test3: dropping the true side boundary or replacing its geometry by a flat operator would invalidate(G8)--(G11); the exact cap formula, uniform metric and actual Dirichlet trace supply them. Hostile test4: an arbitrary near-resonant input norm is not the prescribed incident field; (G12) has the actual fixed f_p and both commutators before absorption. Hostile test5: no extension of the field through an original solid is used as a homogeneous field; its signed sources are not removed, and all products are interpreted in the indicated physical variational spaces.

No original success follows. The estimate covers these exact tapered shields with fixed inner data; it does not preclude controlled epsilon-dependent tuning, other topologies or arbitrary original pairs. It removes the previously unresolved excited-amplitude alternative for THIS fixed construction by proving its actual shell field collapses. The first remaining physical construction step is an attained admissible second whole zero wall beyond the excluded fixed-confocal design, with the complete same-plane/outgoing field. It is not supplied by a nonzero auxiliary eigenfield or by making its limiting load orthogonal to that field.
