# Complete new proof — actual correction and its physical follow-through

The complete frozen C070 req1 statement/proof is appended as dependency text in P.md. Only its explicitly cited foundations are reused: the complete annular triplet and positive-e doublet, real Riesz/form construction, exterior Dirichlet well-posedness/regularity, and the exact T/J/data interface. Its special support/parity exclusions are not premises for the new arbitrary-target estimate. The new proof below includes the complete small-ball calculation and the new interval-tail argument. No verdict is a premise.

## 1. Physical fields, coordinates, and the exact small-body inverse

All normals on obstacle boundaries point OUT of the solid. Write L_k=−Delta−k² and Phi_k=e^(ik|x−y|)/(4pi|x−y|), so L_k Phi_k=delta_y. For the fixed inner ball A, let G_A(x,y)=Phi_k(x,y)+H_A(x,y) be its complete outgoing Dirichlet Green function. H_A is the actual old-wall response to −Phi_k on A. The appended outgoing foundation constructs the inverse by the full sphere DtN/Fredholm argument; differentiating the smooth boundary load in y gives smoothness of H_A on separated compact sets and up to A in x. Reciprocity G_A(x,y)=G_A(y,x) follows from bilinear Green's identity on the exterior truncated by a large sphere: the two outgoing expansions cancel its outer term. Thus no incident wave is changed and no old A normal source is removed.

Here is the full finite-ball construction used in both A and C. Choose finitely many separated centers p_i outside A and positive radii b_i, small enough that their closed balls are mutually separated and avoid A and the target collar. Put X=product H^(−1/2)(S²) and Y=product H^(1/2)(S²). Represent a correction by

 s(x)=sum_i b_i int_S² G_A(x,p_i+b_i eta) sigma_i(eta)dS_eta.          (1.1)

On sphere i its diagonal free kernel is exactly e^(ik b_i|xi−eta|)/(4pi|xi−eta|); the diagonal old-wall kernel is b_i H_A(p_i+b_i xi,p_i+b_i eta). The off-diagonal ij kernel is b_j G_A(p_i+b_i xi,p_j+b_j eta). The full right side is −U_A(p_i+b_i xi). These equations include EVERY sphere and EVERY off-diagonal block.

At b=0 the diagonal operator S0 has eigenvalue1/(2l+1) on every spherical degree l. This follows by solving the interior/exterior harmonic radial powers of a Laplace single layer, matching its continuous value and normal jump. Therefore S0:X_i->Y_i is an isomorphism and S0(1)=1. Expanding the exponential shows that the diagonal Helmholtz-minus-Laplace operator is O(b_i) from X_i to Y_i: the first term is a constant kernel, and the next terms have kernels b_i^m|xi−eta|^(m−1)/m!, with at least the required one-order smoothing and a convergent bound on a fixed small radius interval. Equivalently use local surface Fourier estimates for the weak singularity, or the complete sphere eigenvalues. The smooth old-wall and off-diagonal blocks have operator norm O(max b_i), including any fixed number of center derivatives. Consequently the EXACT full inverse is

 (diag S0+R_b)^−1=(I+(diag S0)^−1 R_b)^−1(diag S0)^−1,

with its norm-convergent Neumann series once ||(diag S0)^−1R_b||<1/2. This is a full trace-space estimate, not a monopole truncation. Dependence on radii extends analytically at0 by the displayed scaled kernels; dependence on centers is smooth on fixed separated compact boxes. Derivatives of the inverse are obtained by differentiating K^−1 K=I, with their same uniform operator bounds.

It follows that sigma_i=−U_A(p_i)1+O(max b_i) in H^(−1/2), uniformly with two center derivatives. Equation(1.1), on any fixed compact region separated from the balls, including a closed inner collar, gives

 U_(A union C)(x)=U_A(x)−4pi sum_i b_i U_A(p_i)G_A(x,p_i)+R(x),
 ||R||_Cm <= C (max b_i)².                                  (1.2)

All fixed m are allowed with corresponding constants. Differentiation with respect to one radius gives remainder O(max b_i); center derivatives retain O((max b_i)²). The same statements follow with independently varying comparable radii by the analytic scaled inverse, not by differentiating an unspecified O term. Composition b_i=b(1+tau alpha_s) makes R/b=O(b) in C² of all the parameters used later. The potential has zero A trace and precisely cancels U_A on all positive-radius balls; its scattered part is outgoing. Exterior uniqueness therefore identifies U_A+s with the ACTUAL original-unit-plane solution. No trial field with a nonzero old trace is being accepted as physical.

Each finite configuration is admissible. Its positive spheres are smooth and separated from the central solid and each other. A polygonal exterior path can be detoured through the disjoint collars of the finitely many balls it encounters. The same construction works with a nearby radial-graph target replacing A, because its own exterior is connected and all balls lie outside a fixed enclosing neighborhood. Small normal graphs extend to smooth ambient diffeomorphisms supported in a target collar disjoint from A/C, preserving shell connectedness, exterior connectedness and every old component.

## 2. The actual nonzero gradient: complete interval proof, not finite fitting

At e=0 in dimensionless coordinates the old sphere is r=1, the target r=2, and the frequency is kappa=sqrt(lambda_*). Its first annular l=1 root is the root in(3.28,3.29) of

 f(x)=(1+2x²)sin x−x cos x.                                (2.1)

This follows by imposing the two zero radial values on a linear combination of j1(xr),y1(xr). The complete radial min-max proof in the dependency identifies this as the first l=1 eigenvalue. It can also be checked without that identification: f>0 on(0,pi), because sin x−x cos x>0 on(0,pi/2) and both terms have the right sign on(pi/2,pi); on(pi,3pi/2), f'=5x sin x+2x² cos x<0. The endpoint interval signs in the supplied certificate hence enclose the first positive root.

The ACTUAL sphere response is

 U(r,mu)=e^(i kappa r mu)−sum_(l>=0)(2l+1)i^l j_l(kappa)
                  h_l(kappa r)/h_l(kappa) P_l(mu).           (2.2)

All coefficients come from the WHOLE Dirichlet trace at r=1, and h_l is outgoing. The Wronskian j_l y_l'−j_l' y_l=x^−2 precludes any zero denominator on positive real x. The outgoing uniqueness in the dependency identifies this convergent series as the physical field. At r=2 put a=U_r+U/2, q=Re(conjugate(U)a). The incident exponential in the computation is COMPLETE, not truncated.

For clarity we prove the all-mode amplitude bound needed for the tail. Let w=x h_l(x), L_l=l(l+1). It obeys w''+(1−L_l/x²)w=0 and is an outgoing exponential times a finite inverse-power polynomial, as supplied explicitly in the dependency. The real polynomial y=|w|² obeys

 y'''+4(1−L_l/x²)y'+4L_l x^−3 y=0.

Its constant coefficient is1. Matching its finite Laurent coefficients eliminates odd powers and gives

 c_(j+1)=(2j+1)[L_l−j(j+1)]c_j/[2(j+1)],
 |h_l(x)|²=x^−2 sum_(j=0)^l c_j x^−2j,
 c_j=(l+j)!(2j)!/[(l−j)! 2^(2j)(j!)²] >0.                 (2.3)

One may derive the same coefficients by multiplying the two finite outgoing polynomials; the ODE recursion and leading coefficient give uniqueness, and the factor vanishes at j=l. Formula(2.3) implies |h_l(2x)/h_l(x)|<=1/2 and |h_(l−1)(x)|<=|h_l(x)|. The recurrence h_(l+1)=(2l+1)h_l/x−h_(l−1) and h_l'=l h_l/x−h_(l+1) then yield

 |kappa h_l'(2kappa)/h_l(kappa)| <= (3l+1)/4+kappa/2.       (2.4)

The entire series

 j_l(x)=x^l/(2l+1)!! sum_(m>=0) (−x²/2)^m /
                         [m! product_(j=1)^m(2l+2j+1)]     (2.5)

gives |j_l(kappa)|<=3(33/10)^l/(2l+1)!! for l>=31: its absolute sum is bounded by exp(kappa²/[2(2l+3)])<e<3. Let x=33/10,n=31 and c(l)=(3l+2)/4+x/2. The remainder after l=30 in U and a is bounded by

 E_T=[(3/2)x^n/(2n−1)!!]/[1−x/(2n+1)],
 E_a=[3x^n c(n)/(2n−1)!!]/[1−x c(n+1)/((2n+1)c(n))].       (2.6)

Indeed the ratio of successive T majorants is x/(2l+1), decreasing; the a ratio is this times c(l+1)/c(l), also decreasing since c is positive affine. Both initial ratios are less than1/10. At each pole |P_l|=1, so these are complete tails there.

The supplied pole_certificate_v2.py executes integer outward fixed-point interval arithmetic at scale10^80. Rational interval bisection160 times encloses(2.1); sin/cos Taylor polynomials through degrees241/240 have remainders bounded by7^242/242! and7^241/241!, each below10^−80 on |x|<=7. Every arithmetic operation rounds outward. Formula(2.5) is summed through m=120; twice the first absolute omitted term, bounded using |x|<=7 and the exact factorial denominators, bounds its tail. The outgoing polynomials are evaluated by the exact radial recurrence. Interval division is used only when the squared modulus lower bound is positive. The finite q error is enlarged by E_T|a_30|+E_a|U_30|+E_T E_a, with rectangle l1 bounds for the two moduli. Thus the output encloses the INFINITE physical q, not just its finite sum.

The actual successful output gives

 q(+1) in (0.1709143622331810777812155,0.1709143622331810777812161),
 q(−1) in (1.2512252395681587098364820,1.2512252395681587098364832),
 −1.081 < q(+1)−q(−1) < −1.080.                            (2.7)

The complete exact output and script are appended. Their first failed scalar/complex dispatch version is preserved separately; the new version only reverses a commuting product. No package installation or unsupported numerical precision is involved. Smoothness and(2.7) imply ||q_o||_L2>0 on the whole sphere. If an explicit lower cap measure is desired, any bound M1 for its complete C1 norm gives a cap of radius at least min(1,c/M1) on which |q_o| exceeds a fixed positive fraction of its pole value. Such an M1 is finite and computable from(2.2),(2.5) and |P_l'|<=l(l+1)/2 with the same ratio tails. We do not infer an L2 lower bound from a measure-zero point without this continuity step.

Now fix the finite centers stated in S. Equation(1.2) gives convergence in C^m of the actual positive-ball field to U_A on the whole target collar, for every fixed m. The dependence on L and kappa is continuous by the supplied exterior foundation; the old target graph and its curvatures converge smoothly to the sphere. The physical q is the dimensionless q divided by L. Hence(2.7) and its nonzero open cap persist for all sufficiently small positive e,b. This proves D>0 for the actual finite geometry. The choice of far centers in section7 below is compatible: they are fixed before taking b small, and lie outside the entire target neighborhood. No uniformity in an unbounded center limit is needed for this step.

## 3. Four actual scalar constraints, with full rank and a legal nonlinear retraction

On the positive-e base, the COMPLETE doublet consists of horizontally even and half-turn-odd real eigenfunctions. Both statements follow from the exact equivariant rank-two projector in the dependency; they concern the complete space, not two selected approximate modes. Thus all three Hadamard densities g_i g_j and the curvature H are even under horizontal reflection and the half-turn. The actual u,T,a are half-turn-even by uniqueness of the original plane response on the invariant A/C geometry. It follows that r_d=−q_o is orthogonal to every constraint density, and so is r_b=n1+sqrt(2)n2, which is half-turn-odd. Their linear combination r has zero first variation of all three spectral entries and area. No division by any vanishing field or normal derivative is used.

The four even correcting normal velocities are q0=1,q1=n1²−n2²,q2=2n1n2,q3=n3². At the limiting sphere the square of the radial eigenfunction derivative times its area radius squared is a positive factor beta, and H dS has a nonzero constant factor H0. After removing a common4pi, the four-by-four derivative matrix (two diagonal spectral entries, the off-diagonal entry, area) is

 [−beta/3,−2beta/15,0,−beta/15;
  −beta/3, 2beta/15,0,−beta/15;
   0,0,−2beta/15,0;
   H0,0,0,H0/3].                                          (3.1)

The determinant is16 beta³ H0/10125, nonzero. This follows directly from the sphere moments int n_i²=4pi/3, int n_i^4=4pi/5, int n_i²n_j²=4pi/15. It is not a parameter count. Continuity of the complete doublet's normal derivatives to the xy limit makes the actual matrix invertible at fixed small positive e. Although the full triplet coalesces at e=0, the matrix calculation only takes the limit of the symmetry-selected xy subspace; the following retraction is made at positive e with its actual gap.

For general small normal graph f, pull back the shell Dirichlet forms to a fixed domain with a diffeomorphism identity near A. The full rank-two contour around k², separated from the entire remaining spectrum at this fixed e, gives a real smooth rank-two projector. Project the base frame and normalize its positive Gram matrix. The compressed self-adjoint operator is a REAL symmetric2x2 matrix H2(f). Its being k² I is exactly the three-entry condition, not just equality of two chosen Rayleigh quotients. Changing the orthonormal frame contributes no first variation at a scalar block. The complete Hadamard formula gives precisely the first three rows used above. The area derivative is int H f. Let G(f) be these three residual entries and the area difference.

Here are quantitative bounds sufficient for the retraction. They also specify what the constants in S mean. Choose a C4 graph ball of radius delta_g inside the genuine tubular/separation radius, such that the pulled-back forms remain uniformly elliptic. A fixed shifted inverse is controlled by the Neumann bound ||K0^−1(K_f−K0)||<=1/2 on the corresponding H1-to-H−1 forms. On the selected contour choose the graph ball smaller so the compact resolvent perturbation is at most half its inverse norm. The contour formulas

 DP=(2pi i)^−1 int R (DK) R,
 D²P=(2pi i)^−1 int [R(D²K)R+R(DK)R(DK)R+R(DK)R(DK)R]

bound the first two projector derivatives by the contour length, the actual resolvent bound and the first two form derivative bounds. The positive Gram inverse square root is bounded by its convergent matrix series when the Gram differs from I by less than1/2. Inverting the finite shifted compressed operator then bounds H2 and its first two derivatives. The area Jacobian is an explicit smooth function of f,grad f and the fixed second fundamental form. Thus G is C² on a smaller graph ball, with a FINITE bound H1 on its second derivative. All these bounds depend on the actual complementary gap and may deteriorate as e->0. They do not depend on an inverse of the trace correction map.

Use a fixed C4 norm X on normal graphs; smooth velocities are viewed in X. Write Qc for the linear map alpha->sum alpha_j q_j and Qn=||Qc||_(R4->X). Let J0=D_alpha G(Qc alpha)|0 and Bn=||J0^−1||. Shrink delta_g so

 ||D_alpha G(f)−J0|| <=1/(2Bn)

throughout it. For f=t r+Qc alpha the fixed-point map alpha->alpha−J0^−1G(t r+Qc alpha) has Lipschitz constant at most1/2. Since G(0)=DG(0)r=0, its value at alpha=0 has norm at most Bn H1 t²||r||_X²/2. It therefore maps the ball |alpha|<=Bn H1 t²||r||_X² to itself, provided

 t||r||_X+Qn Bn H1 t²||r||_X² <=delta_g/2.                 (3.2)

Iteration gives the UNIQUE small real alpha(t), and the usual differentiated identity G(f(t))=0 gives its C² regularity; smoothness follows by further differentiation of the smooth forms at these smooth finite-parameter graphs. Decrease the interval so ||f'||_X<=2||r||_X. Inverting D_alpha G with norm at most2Bn gives

 |alpha''(t)|<=8Bn H1||r||_X²,
 ||f''(t)||_X<=8Qn Bn H1||r||_X².                         (3.3)

These are finite, explicit local control estimates. For the DIRECT path replace G by area alone and Qc by the constant normal direction. The derivative int H is positive near the sphere, so the same one-dimensional construction applies; no spectral projection is required on that path. Both alpha'(0)=0. The actual graphs are smooth at every parameter and retain positive A/B separation and finite smooth topology, by their small ambient extension. Area is exactly fixed. For f_s the complete gap is retained by the contour choice.

## 4. Full linear contraction, nonlinear remainder, and finite accumulated cost

The physical field u is fixed when only B moves. The exact unitary derivative is

 DZ(0)r=(partial_nu u+H T/2)r=a r.                        (4.1)

If C also moved, the full outgoing response w with A trace0 and ALL C traces −rho partial_nu u would add w|B. Here these velocities are zero; their fields and old sources have not been omitted. B is not imposed as a boundary condition for u or w.

Since q_o is the orthogonal odd part of real q,

 Re<T,a(−q_o)>=−||q_o||²=−D.

Half-turn parity gives Re<T,a r_b>=0 and <a q_o,a r_b>=0 as a COMPLEX L2 inner product. Hence r=−q_o+delta r_b has the stated D and V. A small nonzero delta is allowed, for example any with delta²||a r_b||²<=D when that norm is nonzero. If the norm were zero the extra direction adds no linear response and the same formulas remain valid. In all cases V>0, since its inner product with T is−D. Cauchy-Schwarz gives D²<=N² V.

The full linear optimum has t=D/V and norm squared N²−D²/V. At every smaller positive t, ||T+t a r||²=N²−2Dt+Vt²<=N²−Dt. This concerns BOTH complex phases on the WHOLE wall.

For completeness the exact second derivative at0, with f''(0)=b0, is

 Z''=a b0+r² u_nunu+H r² u_nu
       +[|grad_Gamma r|²/2+(H²/4−|II|²/2)r²]T
     =a b0−r² Delta_Gamma T
       +[|grad_Gamma r|²/2+(H²/4−|II|²/2−k²)r²]T.          (4.2)

To derive it, the metric of a normal graph has first variation2r II and second variation from r² II²+grad r tensor grad r. Its square-root area derivative is H r/2 and second derivative H b0/2+|grad r|²/2+(H²/4−|II|²/2)r². Differentiate u(x+f nu) twice and multiply. The second line uses the ACTUAL homogeneous equation u_nunu+H u_nu+Delta_Gamma T+k²T=0. In particular Delta_Gamma T and the nonzero-trace terms are retained.

There are bounds Z1,Z2 on the first two Fréchet derivatives of Z on the chosen C4 graph ball. They can be taken as fixed polynomials in the compact surface-chart bounds, inverse graph-metric lower bound, area, and the ACTUAL C2 norm of u on its closed fluid collar. This follows by differentiating the displayed metric and composition formulas; only f,grad f and u through order2 enter. The field bound is finite by the exact old exterior inverse, and in the current positive-ball family is controlled by(1.2) and the complete sphere series. Consequently(3.3) gives

 ||Z(f(t))−T−t a r|| <= K t²,
 K=2 Z2||r||_X²+4 Z1 Qn Bn H1||r||_X².                  (4.3)

One may enlarge K; no supremum of an unknown unconstructed path is required. Combine the graph restrictions(3.2), contour radius and derivative restriction into a positive t_legal. For 0<t<=min(t_legal,D/V,D/(4NK)),

 ||Z(f(t))|| <=sqrt(N²−Dt)+Kt²
             <=N−Dt/(2N)+Dt/(4N)=N−Dt/(4N).              (4.4)

This supplies the actual finite step, its norm, nonlinear error and admissibility together. The area remains exactly fixed; a fixed open K inside all shells has int_K|u|²>0, so M is uniformly positive, while the collar/compact-domain field bound gives a finite upper bound. Fixed positive e,b compact subintervals preserve all strict inequalities and inverse bounds, and compactness of those finite parameter intervals gives uniform t_*,eta and costs. No claim uniform at e=0 or b=0 is made.

There is also a finite path-length statement, rather than only an initial derivative: int_0^t ||f'(s)||_X ds<=2t||r||_X. By decreasing t_legal using the C² bound on F(t)=||Z(f(t))||²/2, ensure F'(s)<=−D/2 for every s in that interval. Every finite partition then consists of genuine strictly improving complete-trace steps on the SAME path, with the above summed finite cost. This does not assert continuation for unlimited time. The next sections test its endpoint rather than assuming it.

## 5. Complete-cluster inner-Cauchy estimate for arbitrary nearby targets

This is the crucial nonlinear follow-through. Fix the physical inner ball A=B_L. Let B vary over smooth radial/normal graphs in a sufficiently small C4 neighborhood of the sphere r=2L. The supplied annular min-max bounds and form pullback give a FULL rank-three cluster near lambda_*/L², with all complementary Dirichlet spectrum a fixed positive distance from k². Here kL is sufficiently close to sqrt(lambda_*), as holds for the small-e design. The cluster is not assumed to consist of equal eigenvalues. On this neighborhood its real spectral projection P and a real orthonormal frame have uniformly bounded H² norms and smooth inner-collar derivatives, by the form inverse and elliptic estimates. The required constants are uniform for this small C4 neighborhood, including arbitrary symmetry-breaking graphs.

Choose real orthonormal eigenfunctions psi_j, j=1,2,3, within the cluster for each individual B, with eigenvalues lambda_j. Smooth choice at crossings is unnecessary; a smooth real cluster frame suffices for the rank assertion. Define ell_i(v)=int_boundaryA n_i partial_nuA v, i=1,2. At the exact annulus, the real2x3 matrix ell_i(psi_j) equals a nonzero scalar times [I2|0], because psi_j=a(r)n_j and a'(L)!=0. Uniform inner-collar elliptic regularity and projection continuity preserve rank2 with a uniformly bounded right inverse. Its kernel is a ONE-dimensional real line. Let chi_B be any real unit vector in that kernel, viewed as a real cluster function. No symmetry of B is needed.

Let u be any smooth solution L_k u=0 on the closed shell, zero on A, with outer trace T. Put c_j=<u,psi_j> and f=(I−P)u. Solve the COMPLETE complementary Dirichlet problem

 L_k v=f, v|A=v|B=0, Pv=0.

Its spectral gap bounds ||v||_L2 by C||f||. The uniform H² Dirichlet estimate bounds ||v||_H2 and hence ||partial_nuB v||_L2 by C||f||. One direct justification of the H² estimate is local flattened-boundary difference quotients plus the equation for the second normal derivative, combined with the L2 spectral inverse; a finite uniformly C2 atlas makes the constant uniform. Green's identity gives

 ||f||²=<u,L_k v>=−int_B T partial_nuB conjugate(v),
 ||f||_L2<=C||T||_L2.                                    (5.1)

The same identity with psi_j gives the IMPORTANT actual coefficient relation

 (lambda_j−k²)c_j=−int_B T partial_nuB psi_j.              (5.2)

Thus L_k(Pu) has norm in every fixed inner-collar Sobolev order bounded by C||T||, even if some cluster eigenvalues approach or equal k². We did not divide by lambda_j−k². Since L_k f=−L_k(Pu), f|A=0, an elliptic estimate on the FIXED inner collar, with a cutoff at its outer edge, gives

 ||f||_H2(inner smaller collar) <=C||T||,
 |ell(f)|<=C||T||.                                       (5.3)

The cutoff terms are controlled using(5.1), the equation, and an intermediate interior H1 estimate; all collars stay a fixed distance from B. This proves the boundary control without falsely making f homogeneous.

The real matrix rank now yields

 dist(Pu,complex span chi_B)_L2
 <= C |ell(Pu)| <=C(|ell(u)|+||T||).                       (5.4)

For example use its uniformly bounded pseudoinverse on the real orthogonal complement of its kernel and complexify that REAL estimate. Combining(5.1),(5.4), and restricting to a fixed open ball K compactly contained in every shell proves

 sigma_K(u)<=dist(u,complex span chi_B)_L2(K)
           <=C0(||T||+|ell(u)|).                         (5.5)

Indeed any complex multiple of a real function has zero imaginary part after a constant phase rotation, including the zero multiple. This proves B1 on the full neighborhood, irrespective of multiplicity at k².

For an ACTUAL unit-plane field on its connected exterior, sigma_K(u)>0. The minimum over the compact phase circle is attained. If it were zero, the imaginary part of e^(−i theta)u would vanish on the open K and hence, by Helmholtz unique continuation, on the connected actual exterior. Outside an enclosing sphere the scattered field and its fixed derivatives are O(1/r), whereas sin(k x·d−theta) does not tend uniformly to0. Choosing an exterior ray/sequence on which its absolute value is1 gives a contradiction. This uses no field in a common solid.

If A,C and the incident plane are invariant under the half-turn, actual exterior uniqueness gives u(R_pi x)=u(x). The inner normal trace is even under it, while n1,n2 are odd; both ell_i(u) vanish exactly. Formula(5.5) gives B2 for EVERY nearby target, including nonsymmetric targets and all possible crossings within the three-mode cluster. Thus adding only an asymmetric B velocity cannot remove this physical obstruction. This is stronger than assuming B itself keeps the old symmetry, and is the reason a C-response repair must be tested.

## 6. Actual moments of a full background Green response

Let v_i be the actual outgoing exterior solution for the inner ball with boundary value n_i. Its exact separated formula is

 v_i(p)=h_1(k|p|) n_i(p)/h_1(kL), i=1,2.                 (6.1)

These are auxiliary TEST solutions used only in a Green identity, not new incidences of the physical field. Bilinear Green's identity with G_A on the exterior punctured at p gives

 ell_i(G_A(.,p))=v_i(p).                                 (6.2)

The sign is positive: the fluid normal on A is−nu_A, G_A|A=0, and L_k G_A=delta_p. The outgoing outer term cancels. Formula(6.2) retains the old normal derivative; it does not replace it by a free-space moment. Applying this continuous normal-trace functional to(1.2) is justified by its full inner-collar C^m bound.

Choose R=(pi/4+pi n)/k, n an integer sufficiently large. Uniformly at p_(tau,s)=(tau3R,0,sR),

 U_A(p_(tau,s))=U_s=e^(i s kR)+O(1/R).                    (6.3)

This is the actual fixed-ball scattered-field far expansion; its coefficient is fixed, finite and smooth. Thus |Im(conjugate(U_+)U_−)|>=1/2 for sufficiently large finite n, since its limiting value is−sin(2kR)=−1. U_A is axisymmetric, so it is the same at tau=+ and− and has y derivative0 at those points. The common factor H_R=h_1(k sqrt(10)R)/h_1(kL) is nonzero by the real-frequency Wronskian. Formula(6.1) gives

 v_1(p_(tau,s))=tau (3/sqrt(10))H_R,
 partial_(p_y) v_2(p_(tau,s))=H_R/(sqrt(10)R).             (6.4)

No far approximation is used for these exact background moments.

## 7. Real positive-geometry inverse for the TWO complex moments

Let radii be b(1+tau alpha_s) and centers(tau3R,beta_s,sR). Restrict initially |alpha_s|<1/4 and |beta_s|<delta_p, with delta_p a fixed small separation-preserving number. The whole finite geometry is smooth in these four REAL parameters. Its actual moment map H_b has H_b(0)=0 by the half-turn. Applying(6.2) to the differentiated COMPLETE expansion(1.2) gives

 partial_alpha_s ell_1=−8pi b (3/sqrt(10))H_R U_s+O(b²),
 partial_beta_s ell_2=−8pi b H_R U_s/(sqrt(10)R)+O(b²).     (7.1)

At the base the other two blocks vanish EXACTLY by y reflection: radius responses are y-even and pair-translation responses y-odd. Hence ell_2 of the first and ell_1 of the second vanish. At leading order the same fact follows directly from(6.4) and partial_y U_A=0. The determinant of each complex one-row/two-real-column block is a nonzero positive real scale times Im(conjugate(U_+)U_−). Both blocks are therefore invertible. It follows that D(H_b/b)(0) tends to an invertible REAL4x4 matrix L_R.

More is true than a differential rank count. The exact scaled layer inverse in section1 gives F_b=H_b/b a C² limit on a fixed parameter box as b->0. In that limit(1.2) is the exact expression −4pi sum (1+tau alpha_s)U_A(p_(tau,s)(beta))v_i(p_(tau,s)(beta)); its derivative at0 is the matrix just computed. Let B_R=||L_R^−1||. Choose a fixed parameter radius delta0 within the positive/separated box so the derivative of the limit differs from L_R by at most1/(4B_R); choose b small so its C1 difference from F_b is at most1/(4B_R). For |h|<=b delta0/(4B_R), the map

 eta -> eta−L_R^−1(F_b(eta)−h/b)

has contraction constant at most1/2 and maps the ball |eta|<=delta0 to itself. The same contraction proof gives a unique solution in that ball and |eta|<=2B_R |h|/b. This is the exact real finite nonlinear statement in C. All spheres have positive radius at the solution; no limiting ball or arbitrary complex load is promoted to an obstacle.

Differentiating the actual boundary equation u_eta(F_eta x)=0 gives w=−rho partial_nu u on EVERY controlled sphere, and w=0 on A. Differentiating the outgoing variational inverse or the exact layer system identifies w as the full outgoing response with those traces. Alpha changes radii by tau b alpha, beta translates both members of one pair in y; their normals are genuine real shape velocities. The old A reaction, all cross-sphere reactions and the full plane remain in the calculation. H1/2 layer invertibility, not finite collocation, justified every derivative.

## 8. Required amplitude, accumulated response, and the actual mechanism boundary

On the fixed parameter box the exact expansion(1.2) gives

 ||u_eta−U_A||_L2(K)+|ell(u_eta)| <=C_R b.                 (8.1)

Here ell(U_A)=0 by axisymmetry and C_R is fixed after R,A and the boxes. The phase margin is1-Lipschitz in L2(K): for every theta the two imaginary-part norms differ by at most the field difference, and taking minima preserves the inequality. Thus

 sigma_K(u_eta)>=sigma_K(U_A)−C_R b.

Choose b so C_R b is smaller than sigma_K(U_A)/[2(1+C0)], enlarging the constant if needed. Formula(5.5) then gives a strictly positive uniform T floor for all B in U and all parameters in the box. This proves D's finite amplitude limitation. Merely changing two complex necessary Cauchy coordinates by their small exact inverse cannot cancel the actual whole wall. The local inverse's radius of order b and the nonzero order-one phase margin are quantitatively incompatible with an endpoint in this regime. This statement is not extrapolated to a large uncontrolled parameter step.

For a general smooth ACTUAL C path with A fixed, assume the response derivative exists in the indicated norms and integrate it: u_end−u0=int w_s ds, ell(u_end)−ell(u0)=int ell(w_s)ds. Initial ell(u0)=0. If T_end=0 at a target in U, (5.5) and the phase Lipschitz inequality imply

 sigma0<=||u_end−u0||_L2(K)+sigma_K(u_end)
        <=int ||w_s||_L2(K)ds+C0 int |ell(w_s)|ds.          (8.2)

This is D1, a necessary cost in actual physical responses. It covers every nonlinearity along a path on which the stated fields/norms exist; no tangent/chord substitution is made. If the integral diverges the inequality is automatic, not an endpoint construction.

In the finite ball box the actual response maps and their first derivatives are uniformly bounded for EACH fixed positive b by the exact layer inverse. Converting smooth normal velocities to its finite parameter velocities gives a finite local bound of the response integrand by L0||rho||_C3, since the finite radius/translation velocity map is injective and its inverse on its finite-dimensional range is bounded. The constant depends on b and the chosen norms and is not asserted uniform as b->0. Directly in parameter coordinates, differentiating(1.2) gives a bound C_R b |eta'| for the response norm in(8.2), uniformly for small b and fixed box. Thus even the necessary response budget would require parameter length at least sigma0/(C_R b) if an endpoint were available; in fact(8.1) already excludes that endpoint everywhere in the box, regardless of how often a path winds there. We do not convert this local statement into a lower bound on every large-motion controller.

This executes the proposed repair and its hostile test. The original pure target contraction is real and finite, and adding a half-turn-odd tangent preserves its norm improvement. Nevertheless ALL nearby target paths with the fixed invariant actual field have the floor(5.5). Actual C controls can change the obstructing data by an exact real finite inverse, but their proven small-body range is too small for the required endpoint. Higher-order target terms and free intermediate spectra are already included in the floor. No root is present in this tested neighborhood. The first unproved arrow is a finite-amplitude full C-response/target correction outside this controlled range with enough cumulative legal geometry and complete trace control. It is not the already solved two-moment inverse, nor merely spectral multiplicity.

## 9. Source, regularity, old/new and terminal scope audit

All original responses in this proof use p=e^(ik x·d) with coefficient1. Dimensionless computations set x=L y and kappa=kL, so an outgoing normalized scattered amplitude transforms by f_x=L f_y with rotated direction arguments; equality of complete data and admissibility are preserved. No total field is called outgoing.

The C construction retains actual A normal sources inside G_A and actual normal sources on every ball. The nonzero B trace is transported with BOTH phase components and its full area factor. No Green field is assigned through a solid. Auxiliary v_i in(6.1) are reciprocity test fields only. The reduced-cluster argument uses the field solely on the actual shell and a fixed fluid K; its real line chi_B is not prescribed as an actual cavity amplitude. The complete T=0/J=0/data equivalence is old, with its full dependency supplied; small J is not used anywhere to infer small T.

The original exact annular design, Riesz/Hadamard method, full outgoing inverse, and ordinary shape/Green calculus are antecedents. The exact rank-four area/spectral retraction is a supporting constraint calculation. The new actual test is the complete q sign and quantitative full-residual step, followed through to the arbitrary-target complete-cluster Cauchy/phase bound and the positive-geometry real moment-control/amplitude test. The latter has not been substituted for full boundary matching. A small finite diagnostic or a scoped independent correct is not original success.

Targeted native searches returned different incidence/boundary/dimensional hypotheses and are preserved without importing their theorems. Public primary lookup of Welker, arXiv1702.07579v3, concerns Sobolev/Riemannian gradients on its specified shape spaces; it supplies context only, not this physical inverse or an endpoint theorem. The direct download's HTTP406 is a retrieval error, not mathematical rejection. No proof here depends on a theorem extracted from that source. The proposed smoothed-gradient continuation was considered but is not claimed: finite dissipation alone would not give an integrable high-regularity geometry cost or an admissible distinct limit.

The exact sphere sign is a new executed integer interval certificate with a proved all-mode tail; it is NOT a verified nonlinear near-root. The original full-class alternative remains UNRESOLVED. No excluded local family is a full-class reduction. No C-infinity limiting endpoint, uniform infinite iteration, topology-changing limit, or original formalization is asserted.
