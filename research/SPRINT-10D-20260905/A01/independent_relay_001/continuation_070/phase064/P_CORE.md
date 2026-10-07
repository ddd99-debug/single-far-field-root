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
