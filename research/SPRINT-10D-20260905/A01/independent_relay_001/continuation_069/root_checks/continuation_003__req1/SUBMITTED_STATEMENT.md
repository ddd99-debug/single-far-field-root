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
