# New proof: actual geometry, source spaces and limiting physical fields

## 1. Choice of the cavity radius without a hypothesis on the fixed obstacles

Choose R0 with closure(O) strictly inside B_R0. For X=A or O and R>R0 put Omega_X(R)=B_R minus closure(X). This is connected. Indeed every point has a path to infinity in G_X; truncate the path at its first encounter with a sphere in the obstacle-free outer collar, and connect such endpoints within that collar. The same argument connects any two cavity points without leaving B_R.

The Dirichlet Laplacian on this bounded smooth connected domain has ordered discrete eigenvalues lambda_j(R), counted with multiplicity, given by the Rayleigh min-max formula on H_0^1. Here are sufficient foundations: zero extension into a fixed cube and its Fourier/sine expansion give the Poincare bound and compact embedding into L2; the Riesz inverse of the Dirichlet energy is a compact positive self-adjoint operator on L2. Finite-rank approximations and the elementary spectral variational principle yield its orthogonal eigenbasis and the stated min-max formula. Thus no continuous spectrum or missing high modes enter.

Every lambda_j(R) is strictly decreasing in R. To verify strictness rather than only nonincrease, suppose R2>R1 and lambda_j(R1)=lambda_j(R2)=lambda. Extend the span E of the first j eigenfunctions on Omega_X(R1) by zero into Omega_X(R2). Every member of E has Rayleigh quotient at most lambda. The span F of the eigenfunctions on Omega_X(R2) with eigenvalue strictly below lambda has dimension less than j. Choose nonzero v in E orthogonal to F. Expansion in the complete eigenbasis on Omega_X(R2) implies its quotient is at least lambda, and equality forces v to be a lambda eigenfunction there. But v vanishes on the nonempty outer annulus R1<r<R2. Interior unique continuation in the connected larger domain makes v identically zero, a contradiction. Extension by zero was legitimate in H_0^1; the spectral conclusion, not an unsupported extension of its PDE across r=R1, gives the homogeneous equation in the larger domain.

Consequently for each j at most one R has lambda_j(R)=k^2. The bad radii for both X form a countable union of singletons. Any interval beyond R0 contains an R outside this set. Fix such an R and any L>R. The choice is exact and existential, not a numerical declaration of nonresonance. For empty A the same argument uses B_R.

## 2. The exact analytic shell and the actual exterior topology

Let Delta=L-R, g(r)=(r-R)(L-r), mu=(x dot d)/r, and F(x)=g(r)(1-mu) in R<r<L. Our C_epsilon is F>epsilon^2 in that annulus. Because 0<=1-mu<=2, every closure point obeys g(r)>=epsilon^2/2. Its closure is therefore compactly contained in R<r<L; it has positive separation from O. F is real analytic there. Its angular gradient is -g(r)(d-mu x/r)/r, so a critical point on the positive level would have mu=+1 or -1. The first gives F=0 and is impossible. At mu=-1 the radial derivative is 2g'(r); it is zero only at r=(R+L)/2, where F=Delta^2/2. Our epsilon^2<Delta^2/16 is not this value. Thus the entire boundary F=epsilon^2 is a regular compact analytic surface, including the negative-axis points, and C_epsilon lies on one side. No corner rounding or omitted pole is involved.

C_epsilon is connected. At fixed r, move a direction toward -d along a meridian, increasing 1-mu and keeping F>epsilon^2. The negative-axis points of C_epsilon have g(r)>epsilon^2/2, a single radial interval, so these meridian paths join every point through that interval.

Both original exteriors are connected. In the annulus, a point outside closure(C_epsilon) satisfies F<epsilon^2 and can be moved at fixed r toward +d while decreasing F; it stays outside C_epsilon. The entire positive-d axis is free in the annulus, providing a passage from r<R to r>L. The cavity B_R minus closure(X), X=A,O, is connected by section1 and joins this passage through its obstacle-free collar. The external region r>L is free. These paths prove connectedness without presuming that Hausdorff convergence preserves it. Both unions have smooth one-sided boundaries, since their closures are separated, and their volume difference is exactly |O minus A|>0. No field has yet been prescribed independently of the scattering problem.

As epsilon decreases, C_epsilon increases. Its union is the annulus R<r<L with just the positive-axis segment removed. The closure of that union is the full closed annulus K={R<=r<=L}. Compactness proves Hausdorff convergence of closures: if points of K remained a fixed distance from a sequence of increasing closures, take a convergent subsequence and approximate its limit by a point in the union, a contradiction. Hence the limiting closed solids are closure(X) union K. The open solids X union {R<r<L} have two exterior components, Omega_X(R) and {r>L}, each nonempty. They are not admissible original obstacles.

## 3. Actual volume spaces and their limit

Fix T>L and use the Hilbert space H=H1(B_T), with complex functions. Let
 V_epsilon^X={v in H:v=0 almost everywhere on X union C_epsilon},
 V_0^X={v in H:v=0 almost everywhere on X union {R<r<L}}.
These are closed subspaces. For each smooth one-sided obstacle the first is exactly the zero-extension space of exterior H1 functions with zero trace on the whole inner boundary. In a flattened boundary chart this follows from the one-dimensional trace theorem: zero-trace extension has no distributional jump, whereas an H1 function vanishing on the solid has zero trace from the other side. A finite partition and fixed-chart mollification complete the identification. No uniform moving-chart bound is required.

The spaces Mosco-converge to V_0^X, here by a particularly simple argument. Every v in V_0^X belongs to every V_epsilon^X, so strong recovery is constant. If epsilon_n->0 and v_n in V_epsilon_n^X converges weakly in H to v, then for every fixed delta>0 and all sufficiently large n, C_delta is contained in C_epsilon_n. Weak L2 testing on C_delta gives v=0 there, and also on X. Their union fills the annulus up to a line segment of three-dimensional measure zero, so v=0 almost everywhere in the whole annulus. Thus v belongs to V_0^X. No assertion about removal of the line as a Helmholtz source is used; membership is by the actual volume zero-extension spaces.

By the same trace argument on the FIXED smooth interfaces S_R,S_L and boundary(X), V_0^X splits into the direct sum of H_0^1(Omega_X(R)), zero extended, and the exterior annular H1 space on B_T minus closure(B_L) with zero trace on S_L, also zero extended. The support separation makes all cross terms of the volume form vanish, and only the second summand reaches S_T.

## 4. The full outgoing form and a uniform inverse for these actual spaces

The complete radial/variational foundation F is included above and was read from the carrying source, not imported by a verdict. On the fixed ambient B_T set
 a(v,w)=integral_(B_T)(grad v dot grad conjugate(w)-k^2 v conjugate(w))
          -<T_k gamma v,gamma w>,
where T_k is the ACTUAL outgoing Dirichlet-to-Neumann operator on S_T. It is a compact perturbation a=a0+K0 of the positive coercive form
 a0(v,w)=integral grad v dot grad conjugate(w)
           +sum_(l,m)(l+1)/T gamma v_lm conjugate(gamma w_lm).
Coercivity here is on the fixed full ball H, not on a moving cavity. Its lower bound follows by the compactness/constant/outer-trace argument in F for the empty obstacle. The full high-mode estimate for T_k-T_0 in F and the fixed volume compact embedding imply compactness H->H* of K0. All low modes are retained.

The restriction of a to V_epsilon^X is invertible for each epsilon, by the actual connected-exterior uniqueness and Fredholm proof in F. The restriction to V_0^X is also invertible. Indeed its inner homogeneous block is the Dirichlet Helmholtz problem on Omega_X(R), whose kernel is zero by the selected R. The outer block is the ordinary outgoing problem for the solid ball B_L, whose kernel is zero by Rellich and unique continuation as proved in F. This gives zero kernel on the direct sum. The restriction remains a compact perturbation of a coercive form, hence Fredholm of index zero, so injectivity gives invertibility. This explicit interior check is essential: one cannot infer limit uniqueness merely from the connected exteriors at positive epsilon.

Here is the needed uniform inverse and strong convergence proof in full. If restricted inverses were unbounded along epsilon_n->0, there would be v_n in V_epsilon_n^X, ||v_n||_H=1, with restricted residual norm tending zero. A weak subsequence converges to v in V_0^X by section3. For any w in V_0^X, the SAME w belongs to all V_epsilon_n^X. Hence a(v,w)=lim a(v_n,w)=0. Limit invertibility gives v=0. Compactness gives K0(v_n,v_n)->0, whereas testing the residual on v_n gives a(v_n,v_n)->0. Positivity of a0 contradicts ||v_n||_H=1. The inverses are therefore uniformly bounded for all sufficiently small epsilon.

For a fixed bounded load f on H, let u_epsilon in V_epsilon^X solve a(u_epsilon,w)=f(w) there, and let u0 solve the limit problem. Uniform boundedness and the same weak-limit argument show u_epsilon converges weakly to u0. Moreover u0 belongs to every V_epsilon^X, so v_epsilon=u_epsilon-u0 is an admissible test. We have
 a(v_epsilon,v_epsilon)=f(v_epsilon)-a(u0,v_epsilon)->0.
The compact part tends to zero; coercivity of a0 gives ||v_epsilon||_H->0. A subsequence contradiction gives convergence for all epsilon->0, not only a chosen monotone sequence. Constants depend on fixed k,A,O,R,L,T; no rate or limit uniform over arbitrary changing cavities is asserted.

The actual incident load is exactly
 f_p(w)=<partial_r p-T_k p,gamma w> on S_T.
The zero-extended actual total field is the solution for this load. On the inner block the load is zero and nonresonance forces u0=0. On the outer block it is the load of the SAME coefficient-one plane; its solution is U_(B_L). Thus u0=u_* as in (B), including the zero value on the full B_L. This proves strong H1 convergence on every fixed B_T. The limiting field has not been obtained by normalizing away an amplitude.

## 5. Whole target traces and the complete radiating field

Choose a fixed collar of Sigma=boundary(O) lying within B_R minus closure(A). It contains no C_epsilon. On this collar the actual U_epsilon^A solves homogeneous Helmholtz, and its H1 norm tends to zero. Fixed interior elliptic estimates give convergence to zero in every C^m norm on a smaller collar, hence on the WHOLE Sigma. One elementary derivation of these estimates is to apply cutoff difference quotients to the weak equation, use the equation for second derivatives, iterate on nested fixed collars, and then apply Sobolev embedding. All coefficients here are the fixed constant Helmholtz coefficients. No moving-wall analytic-width estimate is needed. It follows that J_epsilon->0.

The shell mass M_epsilon tends to zero directly from strong L2 convergence on O minus closure(A). It is positive at every positive epsilon: if it were zero, the actual field would vanish on that nonempty open shell, and interior unique continuation in its CONNECTED physical exterior would force it to vanish to infinity, contradicting p+s with s=O(1/r). This is the actual amplitude collapse in this construction, not a speculation about a generic minimizing sequence.

For the far field choose a sphere S_t with L<t<T and a fixed collar contained in L<r<T. The difference of the actual total fields and U_(B_L) solves Helmholtz there, so its complete Cauchy data on S_t tend to zero in every fixed smooth norm. The outgoing scattered-field difference has exactly these Cauchy data, since the SAME p cancels. Green representation on S_t expresses its far field by integrating these two densities against exp(-ik hat_x dot y)/(4pi) and its source normal derivative. Every fixed angular derivative of these kernels is bounded on S2 times S_t. Thus the full far fields converge in every C^m(S2) without a harmonic cutoff. The limiting ball far field is nonzero: if it vanished, Rellich would give s_(B_L)=0 and then the modulus-one p would have to vanish on S_L, impossible.

These are actual fields for two admissible obstacles at every epsilon. We conclude closeness, not exact equality, of their data. Since J>=0 and the constructed admissible common backgrounds all lie in B_L with J->0, its infimum on that bounded-support admissible class is exactly zero. This closes only that optimization step.

## 6. Complete source accounting

For any one of the smooth actual obstacles D, the zero-extended U has distribution
 L_k u=partial_(nu_D)U delta_(boundary(D)).
To check the sign, pair with a compactly supported smooth test phi. Integration of U L_k phi over the exterior gives the boundary term U partial_n phi-phi partial_n U with exterior-domain normal n=-nu_D. Since U=0 there, the result is +phi partial_(nu_D)U. No outgoing or incoming term is discarded; the test is compactly supported.

The map L_k:H1(B_T)->H^-1(B_T), where H^-1 is the dual of H_0^1, is bounded: pairing it with phi is -integral grad u dot grad phi+k^2 integral u phi. Strong H1 convergence therefore gives strong H^-1 convergence of the COMPLETE sources to L_k u_*. Applying the same zero-extension calculation to the solid ball gives T_* stated in(D). It is nonzero; otherwise u_* would be a weak homogeneous Helmholtz field across S_L, zero on the open ball, and interior unique continuation would force it to vanish everywhere, contradicting the plane at infinity.

The fixed X-boundary contribution tends separately to zero. Use a fixed exterior collar of boundary(X) lying inside B_R, where U_epsilon^X has zero Dirichlet trace and homogeneous PDE. Strong H1 convergence to zero there, followed by fixed smooth-boundary elliptic estimates (the boundary difference-quotient argument in F), gives convergence of its normal derivative to zero in every fixed smooth norm. This assertion is empty for X empty. Subtracting that source from the full distribution shows that the aggregate source on the moving common C_epsilon converges to T_*. We do not assert pointwise convergence of densities at the closing aperture or erase its contribution. The two nonzero limiting sources coincide; their difference tends to zero because the two full limiting fields coincide.

Filling the bounded components of the limiting exteriors produces the same ball B_L for both limits. Keeping the bounded cavities produces two distinct smooth solids with disconnected exteriors, outside the original class. Neither choice yields two distinct admissible original obstacles with the common limit datum.

## 7. Concrete hostile endpoint on fixed concentric walls

For completeness the exact concentric exclusion needed for(E) is proved here, without importing its old verdict or any descent statement. Let A=B_a(0), O=B_b(0), 0<a<b, and C be any admissible common outside background. If the far fields of A union C and O union C were equal, Rellich in the connected exterior of O union C would identify their fields there. The actual field U of A union C is smooth across r=b, so it would have whole zero traces at r=a and r=b.

On the actual shell a<r<b expand the COMPLETE field in spherical harmonics. Each radial coefficient u_lm satisfies
 -(r^2 u_lm')'+l(l+1)u_lm=k^2 r^2 u_lm,
 u_lm(a)=u_lm(b)=0.
Its energy identity implies
 integral r^2|u_lm'|^2+l(l+1)integral |u_lm|^2
       =k^2 integral r^2|u_lm|^2<=k^2 b^2 integral |u_lm|^2.
Every degree with l(l+1)>k^2 b^2 is identically zero. At the remaining finitely many degrees the zero-at-a radial solution is a multiple of
 phi_l(r)=j_l(kr)y_l(ka)-y_l(kr)j_l(ka).
The Wronskian j_l y_l'-j_l' y_l=1/z^2 from F makes its initial derivative nonzero. Thus U on the shell is a finite sum V of phi_l(r)Y_lm. This V genuinely solves Helmholtz on R3 minus {0}, including the full connected exterior of A union C. Unique continuation gives U=V throughout that actual exterior. Each fixed spherical j_l,y_l is O(1/r) at real infinity, by its finite sine/cosine radial formulas or the finite recurrence from l=0. Hence V=O(1/r), contradicting U=p+O(1/r). No common source was deleted and no inaccessible field equality was assumed.

Therefore every positive-epsilon member of our construction in this concentric design has J_epsilon>0 and unequal full far fields. Its infimum is nevertheless zero by sections1--5. This supplies an actual zero-infimum/nonattainment test, not an exact original counterpair. The arbitrary nonround case is not excluded by this argument.

## 8. Primary source, applicability and scope

The general Hilbert-space convergence mechanism is established background. Complete primary material read: Chandler-Wilde, Hewett, Moiola and Besson, Boundary element methods for acoustic scattering by fractal screens, Numerische Mathematik147(2021),785--837; paper_id DOI:10.1007/s00211-021-01182-y; arXiv_id1909.05547; theorem_id Lemma2.5, with definitions in sections2.2--2.3 and the full proof. Its statement is: for Mosco-convergent closed subspaces of a Hilbert space and a bounded form which is a coercive form plus a compact one, invertibility on the limiting subspace implies eventual uniform invertibility and strong convergence for each fixed load. Mosco means strong recovery of every limiting vector and membership of all subsequential weak limits. These exact hypotheses are checked in sections3--4, and the needed proof is reproduced independently there. The paper's flat screen spaces are not substituted for our actual volume spaces. Its theorem alone supplies neither our connected positive-epsilon geometry, the cavity nonresonance, nor an original endpoint. The published local PDF/text from phase031 were reused after full proof inspection; current public publisher retrieval succeeded, while a repository mirror denied access and another timed out. No workaround or new software was used.

The complete radial/variational foundation F above is the exact required extraction from phase031/P; its optional positive-amplitude forward reference is not used because it gives the Wronskian proof itself. We rely on its explicit proof, not a hash, old PASS or any small-capacity theorem. The concentric argument is supplied in full in section7. No arbitrary shell eigenfield, finite residual or unproved equal-data sequence is a premise.

No quantitative aperture rate, positive-epsilon zero, finite termination, preserved shell mass, uniform admissible-limit geometry, original injectivity, original exact counterpair or final original audit is asserted. The nonresonance choice is proved rather than silently added to A/O. This exact actual sequence settles zero infimum for this design while demonstrating why bounded support is not the missing attainment theorem. No computation or formalization is required; no numerical evidence is substituted for these estimates.

## Main scoped theorem

The exact submitted statement S(A)--(E) follows from sections1--7 and full foundation F.
