Run_id: 20260917T191730Z_76ae605c930e. Statement: # Exact selected statement: a nonround excited nodal design and its original-plane endpoint exclusion

Fix the ORIGINAL k>0, d in S^2 and p(x)=exp(ik x dot d) with coefficient one. Choose an orthonormal coordinate frame with third axis d and a number c>0; this is a coordinate convention, not a change of k or of the incident wave. For t>1 let

 E_t={ (x_1^2+x_2^2)/(c^2(t^2-1))+x_3^2/(c^2 t^2)<1 }.

These are nonround confocal prolate ellipsoids. On the complement of the focal segment [-cd,cd] set

 xi=(|x-cd|+|x+cd|)/(2c), eta=x_3/(c xi),
 omega=(x_1/(c sqrt(xi^2-1)),x_2/(c sqrt(xi^2-1)),eta) in S^2.

(A) For any 1<a<b and any bounded open one-sided C-infinity common obstacle C (empty is permitted) with closure(C) disjoint from closure(E_b), assume D_a=E_a union C and D_b=E_b union C have connected exteriors. Their ACTUAL outgoing sound-soft scattering solutions for the SAME p have different complete complex far fields. More precisely, the total field U_a for D_a cannot vanish on the WHOLE surface partial E_b, and integral_(partial E_b)|U_a|^2 dS>0. C may have arbitrary allowed components and geometry. No uniform lower bound over C is asserted.

(B) There exist exact 1<a<b<h, at this SAME fixed k,c, for which the complete Dirichlet k^2 eigenspace E of the connected cavity Omega=E_h minus closure(E_a) has

 Z={v in E: v=0 on the WHOLE partial E_b} nonzero.

In fact a may be any number >1. The numbers b,h can be defined as the first two successive zeros after a of a specific real separated radial solution, with simple zeros proved below. An explicit nonzero v in Z changes sign in Omega, so k^2 is an excited, not the lowest, cavity eigenvalue. The finite-dimensional space E here is the FULL cavity eigenspace, not a selected-mode replacement; exhibiting one member proves Z nonzero without assuming the other modes absent.

(C) For the a,b,h from (B), fix ell>h, put Delta=ell-h, and for 0<epsilon<Delta/4 define the ACTUAL common obstacle

 C_epsilon={h<xi<ell, (xi-h)(ell-xi)(1-eta)>epsilon^2}.

It is bounded, one-sided real analytic, has smooth whole boundary and is separated from closure(E_b). Both E_a union C_epsilon and E_b union C_epsilon are original admissible obstacles, with connected exteriors, lying in the fixed ball of radius c ell. Their volume difference is the fixed positive volume of E_b minus closure(E_a). For EVERY such positive epsilon their actual original-plane whole-target residual is positive and their full far fields are unequal, by (A). Thus the explicit excited nodal kernel in the corresponding CLOSED cavity does not provide an attained original-plane endpoint for these positive-aperture designs.

Scope of (A)--(C): this is an exact physical nonattainment test of a specified nonround excited-nodal design. It does not classify its actual resonant limit, prove a positive uniform residual lower bound, construct a second zero wall, exclude nonconfocal designs, prove full original uniqueness, or produce an original counterpair. No general physical implication is inferred from an auxiliary eigenfield alone.

(D) The actual resonant limit for these exact tapered shields does not require Z=0. More generally keep fixed k,d,c, 1<h<ell and the same C_epsilon in(C). Let K be any fixed bounded open one-sided C-infinity obstacle with connected exterior and closure(K) strictly inside E_h. Put Omega=E_h minus closure(K), and let U_epsilon be the ACTUAL total field for K union C_epsilon with the SAME coefficient-one plane. These unions are admissible for every sufficiently small positive epsilon. For every fixed physical ball B_T containing closure(E_ell) strictly inside, their zero extensions u_epsilon into the obstacle obey

 ||u_epsilon||_(H1(B_T))<=C_T,
 ||U_epsilon||_(H1(Omega))<=C_T epsilon^(-2) exp(-gamma/epsilon)             (D1)

for positive constants and sufficiently small epsilon. Constants depend on the fixed geometry,k,T and may change when K changes. No nonresonance, simple spectrum, Z=0 or pointwise nonzero normal derivative is assumed. In particular the FULL Dirichlet k^2 eigenspace of Omega, if nonzero, is included in the estimate. For any fixed compact smooth target surface Sigma strictly inside Omega, integral_Sigma |U_epsilon|^2 tends to zero; the unnormalized mass on any fixed measurable subregion of Omega tends to zero. This applies in particular to the excited Z-nonzero example(B), with K=E_a and Sigma=partial E_b.

The positive-parameter endpoint exclusion in(A)--(C) remains separate. Part(D) concerns the actual prescribed load, not an arbitrary resonance normalization or a claim that k^2 lies outside the closed-cavity spectrum. It does not assert this estimate for arbitrary shielding geometries or for epsilon-dependent tuning of K,h,ell. It does not construct an admissible limiting original pair or a second zero wall.
. Proof:
# Full carrying proof for the exact selected statement

# Appendix F: actual outgoing foundation (complete frozen text)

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




# Complete independent argument for the confocal design

## 1. Geometry and the exact fixed-frequency operator

We use the symbols and fixed original k,d,c of the final statement. Write q=kc>0 and P(xi)=xi^2-1. The map

 X(xi,omega)=(c sqrt(P) omega_1,c sqrt(P) omega_2,c xi omega_3)

is a smooth diffeomorphism from (1,infinity) times S^2 onto R^3 minus the focal segment. Its inverse is the displayed distance formula in the statement. Indeed squaring the two focal distances gives the usual sums and differences 2c xi and 2c eta, and the defining ellipsoid identity gives |omega|=1. Conversely substitution recovers both distances. This also proves one-to-one coverage. All formulas are smooth off the focal segment: the distances to the two foci are smooth away from them, xi>1, and division by sqrt(P) is harmless. This product description includes BOTH physical axes through ordinary sphere charts; the longitude chart alone is not the definition at a pole.

Away from the poles, in (xi,eta,phi) with omega=(sqrt(1-eta^2)cos(phi),sqrt(1-eta^2)sin(phi),eta), direct differentiation of X gives the diagonal metric

 h_xi^2=c^2(xi^2-eta^2)/P,
 h_eta^2=c^2(xi^2-eta^2)/(1-eta^2),
 h_phi^2=c^2 P(1-eta^2),
 dx=c^3(xi^2-eta^2)d xi d eta d phi.

The orthogonal-coordinate divergence formula follows by the change of variables in integral grad u dot grad test. Multiplying (Delta+k^2)u by c^2(xi^2-eta^2) gives

 [partial_xi(P partial_xi)+Delta_(S^2)+(1/P)partial_phi^2+q^2 xi^2-q^2 eta^2]u=0.       (1)

Here the coefficient splitting is the EXACT identity

 (xi^2-eta^2)/(P(1-eta^2))=1/P+1/(1-eta^2).

The operator in (1) is smooth on each (1,infinity) times S^2: partial_phi is the smooth infinitesimal axial rotation field, including its zeros at the poles. Thus the calculation on the dense longitude chart extends across both axes by continuity for smooth functions, and distributionally by the product-coordinate change of variables. No singular axis boundary condition has been omitted.

## 2. Complete angular eigenbasis, including every azimuthal mode

On L2(S^2) define the nonnegative form

 b(Y,Z)=integral_(S^2)(grad Y dot grad conjugate(Z)+q^2 eta^2 Y conjugate(Z)), domain H1(S^2).

It defines A_q=-Delta_(S^2)+q^2 eta^2. Here are the compactness and spectral details needed below. The usual harmonic homogeneous polynomials restricted to the sphere give an orthonormal basis with eigenvalues l(l+1). Completeness follows because every polynomial restricts to a sum of spherical harmonics (successively subtract multiples of |x|^2 to remove its Laplacian), while polynomials are dense in continuous functions on the sphere and hence in L2. Polynomial density can be obtained by extending a continuous sphere function to a cube and using the multivariable Bernstein polynomial approximation. The squared L2 tail above angular order N of an H1-bounded set is at most [N(N+1)]^-1 times its gradient energy. Finite head compactness therefore proves H1(S^2)->L2(S^2) compact. The integration-by-parts identity for the harmonic polynomials extends by density to H1.

The form b+the L2 inner product is coercive and bounded on H1. Its Riesz solution operator from L2 to H1, followed by the compact inclusion into L2, is compact, positive, selfadjoint and injective with dense range. The compact selfadjoint spectral construction is obtained by successively maximizing its quadratic form on orthogonal complements; a remaining nonzero operator would have a positive maximum and another eigenvector, while compactness forces the eigenvalues to tend to zero. This yields a complete orthonormal eigenbasis of A_q, with real eigenvalues Lambda_j>=0, finite multiplicity and only finitely many Lambda_j below any fixed bound. Each eigenfunction is smooth. For this last assertion, in a smooth sphere chart the equation is uniformly elliptic with smooth coefficients. Tangential difference quotients of a localized weak equation give H2, and successive differentiated equations give H^(r+2) from H^r; finite charts and Sobolev embedding give smoothness. This is the same fixed-chart elliptic estimate mechanism proved for the actual physical fields in the appended foundation, with no varying geometry estimate.

A_q commutes with the unitary axial rotation group. Each of its finite-dimensional eigenspaces is therefore a unitary representation of the circle. A commuting family of unitary finite matrices has a simultaneous orthonormal diagonalization; each resulting continuous character of the circle is exp(i m phi) for an integer m. Consequently the basis can be chosen so that

 A_q Y_j=Lambda_j Y_j, partial_phi^2 Y_j=-m_j^2 Y_j, m_j in Z.                (2)

This includes both signs of m and every multiplicity. Completeness is in the WHOLE sphere space, not just in the zonal subspace. Individual Y_j and all their angular derivatives are bounded on the compact sphere, including its poles.

There is also a nonzero smooth REAL ZONAL eigenfunction Y_0. To obtain one without assuming a special-function expansion, restrict b to the nonzero closed zonal subspace. The same compact selfadjoint construction supplies a real eigenfunction there. The circle average of any test function is zonal, and both b and the L2 pairing against a zonal function equal their pairings against that average. The restricted weak eigen-equation therefore holds against all tests. The same elliptic regularity proves smoothness on the whole sphere. Its eigenvalue will be denoted Lambda_0; no positivity or simplicity of this angular eigenvalue is needed.

Normalization check against the retrieved primary formulas: DLMF 30.13.E10 and Dunster arXiv:1601.00699, equation(1.20), write their angular equation using lambda_D+q^2(1-eta^2). Our eigenvalue is Lambda=lambda_D+q^2, NOT lambda_D. All estimates below use our nonnegative Lambda. These references check the formulas; their special-function asymptotic theorems are not proof premises here.

## 3. Whole-shell energy eliminates the full high tail exactly

Suppose a smooth Helmholtz field U on a neighborhood of the closed shell a<=xi<=b has zero trace on xi=a,b. Smooth up-to-boundary traces from either side suffice. Pull it back by X and define its COMPLETE angular coefficients

 r_j(xi)=integral_(S^2) U(X(xi,omega)) conjugate(Y_j(omega)) d omega.

They are smooth in xi, including one-sided derivatives at the endpoints. Testing (1) against Y_j and using (2) yields

 (P r_j')'+[q^2 xi^2-Lambda_j-m_j^2/P]r_j=0,
 r_j(a)=r_j(b)=0.                                                       (3)

Integration of (3) times conjugate(r_j), with its exact zero endpoint values, gives

 integral_a^b P|r_j'|^2 + integral_a^b(Lambda_j+m_j^2/P)|r_j|^2
       =q^2 integral_a^b xi^2|r_j|^2 <=q^2 b^2 integral_a^b |r_j|^2.       (4)

Every coefficient with Lambda_j>q^2 b^2 is therefore identically zero. Since there are only finitely many remaining indices, completeness of the full angular basis gives the EXACT finite identity U=sum_j r_j Y_j on the shell. Equality first holds in L2 on each sphere; both sides are smooth, so it is pointwise and hence an identity on the open shell. There is no cutoff error, finite-data approximation, omitted azimuthal mode or inference from a small numerical residual.

## 4. The finite field continues on the ACTUAL exterior and decays

For each remaining index, equation(3) has smooth real coefficients and P>0 on (1,infinity). Initial data at any interior point continue uniquely over every compact subinterval of that interval; the first-order linear system estimate precludes finite-interval blowup. Thus r_j extends to all xi>1. The resulting finite V=sum r_j(xi)Y_j(omega) is a smooth Helmholtz field on the complement of the focal segment, by (1) and the smooth product coordinates. No continuation through the focal segment is asserted or needed.

For completeness ALL solutions of each fixed radial equation have the decay needed here, irrespective of incoming/outgoing phase. Put v=sqrt(P)r_j. Removing the first derivative gives

 v''+[q^2+W_j(xi)]v=0,
 W_j=(q^2-Lambda_j)/P+(1-m_j^2)/P^2.                                  (5)

For example, if B=2xi/P, then B'/2+B^2/4=-1/P^2, which verifies the last sign and the m term directly. W_j is real and integrable on every [xi_0,infinity), xi_0>1. For complex v the positive energy E=|v'|^2+q^2|v|^2 obeys

 |E'|=| -2 W_j Re(v conjugate(v')) | <= (|W_j|/q)E.

Integrating this scalar inequality gives a finite bound on E. Hence r_j=O(1/xi). Since only finitely many j remain and |x|^2=c^2(xi^2-1+eta^2), V=O(1/|x|) uniformly in physical direction at infinity. This proof is at the original fixed q, not a large-frequency approximation or an exchange of a mode cutoff with infinity.

Now take the ACTUAL U_a for D_a in statement(A), and suppose it has zero WHOLE trace on partial E_b. The free shell E_b minus closure(E_a) contains no C, so section3 applies; the actual zero trace at partial E_a and fixed boundary regularity are supplied by the physical Dirichlet problem. The focal segment is strictly inside E_a. Therefore V is defined on the entire connected G_a=R^3 minus closure(D_a). U_a-V solves Helmholtz there and is zero on the open shell. Unique continuation gives U_a=V throughout G_a. For clarity, the constant-coefficient continuation fact follows by lifting w(x) to exp(ks)w(x), which is harmonic in four real variables; harmonic mean-value derivative estimates imply local analyticity, and overlapping balls propagate zero on a connected domain.

The actual field also obeys U_a=p+s_a with s_a outgoing and s_a=O(1/|x|) uniformly at infinity, by the full outgoing foundation appended below. Since |p|=1, this contradicts V=O(1/|x|). C has not been deleted: it is still part of G_a's excluded boundary, and the continuation took place only in this actual connected exterior, never inside C or in an inaccessible cavity. No normal-derivative source was set equal to zero from a moment identity.

If D_a,D_b had equal full complex far fields, the difference of their scattered fields would be outgoing with zero far field in G_b. The Rellich expansion and connected-exterior continuation in the complete foundation make the fields equal in G_b. Since closure(C) is separated from E_b, U_a is smooth through partial E_b. U_b has zero whole exterior trace there, so equality implies U_a=0 on all of that surface. The preceding contradiction proves the far-field assertion. Smoothness also implies that its L2 residual cannot be zero. This proves(A), with the same coefficient-one p throughout.

## 5. An exact excited cavity with a WHOLE internal zero wall

Choose any a>1 and the real smooth zonal eigenfunction Y_0 from section2. Let R be the real solution on xi>1 of

 (P R')'+[q^2 xi^2-Lambda_0]R=0, R(a)=0, R'(a)=1.                       (6)

Its nontriviality is fixed by these exact initial data. Every zero in xi>1 is simple, because value and first derivative both zero would force the linear ODE solution to vanish identically. There are infinitely many zeros tending to infinity, as the following elementary oscillation argument shows. For v=sqrt(P)R, equation(5) has Q=q^2+W>=q^2/2 for all sufficiently large xi. Set q_0=q/sqrt(2). The vector (v,v'/q_0) is never zero, so it has a continuous lifted polar angle with v=rho sin(theta), v'=q_0 rho cos(theta). Differentiating these two identities and using v''=-Qv gives

 theta'=q_0 cos^2(theta)+(Q/q_0)sin^2(theta)>=q_0.

Thus theta crosses all sufficiently large multiples of pi, yielding infinitely many simple zeros. At a, R'(a)=1 gives a right interval with R positive and no zeros; zeros have no finite accumulation by uniqueness and continuity of R'. Accordingly the first zero b>a and the next h>b exist and satisfy 1<a<b<h exactly. No decimal root or precision assumption is needed.

The field v_0(X(xi,omega))=R(xi)Y_0(omega) is smooth and nonzero in the bounded connected cavity Omega=E_h minus closure(E_a), including the axes, and has zero whole traces at xi=a,b,h. It lies in H_0^1(Omega) and solves -Delta v_0=k^2 v_0. Therefore it is in the COMPLETE Dirichlet eigenspace E and in Z. The compactness/spectral argument for this bounded smooth domain is the usual form construction spelled out here: extend H_0^1 functions by zero into a containing cube; Fourier tail bounds make the inclusion in L2 compact, and the shifted gradient form is coercive. Its compact positive selfadjoint inverse has a complete eigenbasis with finite multiplicities, by the maximizing argument from section2. Hence the complete E and its trace kernel Z are well defined and finite dimensional even if other modes share k^2.

Since R changes sign across its simple zero b and Y_0 is a real nonzero function somewhere, v_0 changes sign on two open subsets of the connected cavity. A lowest Dirichlet eigenfunction has no such sign change. Here is the needed positivity argument, rather than an assumed spectral simplicity. A real Rayleigh minimizer may be replaced by its absolute value preserving the norm and energy. The nonnegative minimizer obeys -Delta w=lambda_1 w and is smooth; lambda_1>0 follows from the cube Poincare inequality. On any interior ball the Laplace Green representation expresses w as the nonnegative harmonic extension of its boundary values plus the positive Green potential of lambda_1 w. If w has an interior zero, both nonnegative terms there vanish, so w vanishes on that ball; unique continuation makes it zero everywhere, a contradiction. Thus |w| is strictly positive inside. Every real lowest eigenfunction has constant sign. The sign-changing v_0 therefore cannot have eigenvalue lambda_1. This proves the excited assertion in(B). It asserts neither a physical incident wave for v_0 nor excitation of this auxiliary cavity field by p.

## 6. Actual analytic apertured obstacles for this excited design

Let Delta=ell-h and g(xi)=(xi-h)(ell-xi). The inequality defining C_epsilon is supported strictly in h<xi<ell, where the focal segment is absent. On this region g(1-eta) is a real analytic physical function. At its positive level epsilon^2, g>=epsilon^2/2; thus the level is separated from both xi=h and xi=ell, so there are no boundary pieces on these end surfaces. Its only possible angular critical points are the poles eta=+1,-1. The north pole has value zero and is excluded. At the south pole the radial derivative is 2g'(xi), which vanishes only at xi=(h+ell)/2; its value is Delta^2/2, larger than epsilon^2 under the stated bound. At all other points the angular gradient is nonzero. Thus the positive level is regular everywhere, including both axes in physical coordinates. It is compact and its defining gradient does not vanish. The implicit function theorem proves a smooth real analytic two-sided hypersurface bounding the strictly positive side, hence a bounded one-sided analytic obstacle.

Its interior is connected: at fixed xi rotate toward eta=-1, increasing 1-eta and remaining in the strict superlevel. The allowed xi at eta=-1 are exactly the one interval 2g(xi)>epsilon^2, so the south-axis path connects these points. Its complement admits a free aperture around the north axis eta=1. More explicitly, a point with h<xi<ell outside closure(C_epsilon) can be moved at fixed xi toward eta=1, monotonically decreasing g(1-eta), and then moved along the north axis to arbitrarily large xi. A point outside E_a with xi<h can first move on its constant-xi ellipsoid toward the north axis, without encountering either E_a or C_epsilon, and then move outward there. Points with xi>ell are already in the obstacle-free outer region. Boundary-level cases are not exterior points; the same paths for every actual exterior point have strict margin from the obstacle. This proves connectedness of the open exterior of E_a union C_epsilon. The identical argument with b in place of a proves it for E_b union C_epsilon. Standard sphere charts cover the axis endpoints of these paths. No limiting disconnected region has been used as an original exterior.

The components are separated, and closure(E_b) lies strictly inside E_h. Both unions are therefore bounded one-sided analytic original obstacles. For xi<ell the coordinate norm identity gives |x|<c ell, proving fixed bounded support. Their volume difference is precisely E_b minus closure(E_a), since the same C_epsilon is disjoint from both. Its volume is positive: |E_t|=(4pi/3)c^3 t(t^2-1), strictly increasing for t>1. The complete actual scattering solutions for each positive epsilon exist and are outgoing by the appended foundation, with exactly the prescribed p. Apply(A) to this C_epsilon to obtain the strict positive residual and unequal full data at every positive aperture. This proves(C). No conclusion about epsilon->0 amplitudes, resonance detuning or a uniform residual lower bound is extracted from this argument.

## 7. Dependency, literature and reproduction boundary

All new spectral, geometric, oscillation, continuation and radial-decay arguments are supplied in sections1--6. The complete fixed-obstacle outgoing foundation F is included byte-exact before this argument. Only its actual existence/uniqueness, fixed-boundary regularity, O(1/r) outgoing behavior and full Rellich implication are used. Its parameter-analyticity clauses are unused. The alternative forward-reference to an amplitude identity is unnecessary: F includes its full Wronskian proof. No assertion is imported from a historical correct verdict or a missing parent.

Primary formula records: NIST Digital Library of Mathematical Functions, chapter30, sections30.13(i)--(v), equations30.13.E6,E9,E10 (https://dlmf.nist.gov/30.13); paper_id DLMF30.13, theorem_id not applicable, arXiv not applicable. The specific checked formulas are exactly the metric/Laplacian/separated equations displayed in sections1--2, with Lambda=lambda_D+q^2. T. M. Dunster, Asymptotics of Prolate Spheroidal Wave Functions, paper_id arXiv:1601.00699v3, equations(1.1),(1.20),(2.1), theorem_id not applicable, was downloaded and its local definitions and first-derivative-removal computation read. Its gamma->infinity, bounded-m asymptotic theorems are NOT used for our fixed-q/all-m argument. Equation(2.1), after the eigenvalue shift, matches(5). Our integrable-potential energy proof establishes the needed statement for ALL radial solutions independently, without its Floquet/Bessel-series or other uninspected parent results.

Reproduction is analytic: check the coordinate differentiation and eigenvalue shift; reconstruct the compact angular spectral basis; integrate every radial equation with BOTH exact wall values; apply the finite radial energy estimate on the actual connected exterior; construct the consecutive zeros by the displayed Prüfer equation; and check the explicit positive-level gradient and exterior paths. There is no numerical certificate, chosen finite cutoff, claimed interval computation or package dependency. build.py materializes the exact statement/proof/request using UTF-8 write_bytes and copies only F from the frozen source. Checksums locate the artifacts but are not mathematical premises.

First unsupported extension: nonconfocal whole-wall conditions do not give the separate endpoint equations r_j(b)=0 for a single common b. Thus(4), and the finite angular conclusion, cannot simply be applied to arbitrary original pairs. A nonzero element of the constructed Z is an auxiliary cavity eigenfield, not an ACTUAL forced-plane amplitude. The actual endpoint has been excluded for this confocal design only. No terminal original success follows.


# Main selected theorem

## statement

# Exact selected statement: a nonround excited nodal design and its original-plane endpoint exclusion

Fix the ORIGINAL k>0, d in S^2 and p(x)=exp(ik x dot d) with coefficient one. Choose an orthonormal coordinate frame with third axis d and a number c>0; this is a coordinate convention, not a change of k or of the incident wave. For t>1 let

 E_t={ (x_1^2+x_2^2)/(c^2(t^2-1))+x_3^2/(c^2 t^2)<1 }.

These are nonround confocal prolate ellipsoids. On the complement of the focal segment [-cd,cd] set

 xi=(|x-cd|+|x+cd|)/(2c), eta=x_3/(c xi),
 omega=(x_1/(c sqrt(xi^2-1)),x_2/(c sqrt(xi^2-1)),eta) in S^2.

(A) For any 1<a<b and any bounded open one-sided C-infinity common obstacle C (empty is permitted) with closure(C) disjoint from closure(E_b), assume D_a=E_a union C and D_b=E_b union C have connected exteriors. Their ACTUAL outgoing sound-soft scattering solutions for the SAME p have different complete complex far fields. More precisely, the total field U_a for D_a cannot vanish on the WHOLE surface partial E_b, and integral_(partial E_b)|U_a|^2 dS>0. C may have arbitrary allowed components and geometry. No uniform lower bound over C is asserted.

(B) There exist exact 1<a<b<h, at this SAME fixed k,c, for which the complete Dirichlet k^2 eigenspace E of the connected cavity Omega=E_h minus closure(E_a) has

 Z={v in E: v=0 on the WHOLE partial E_b} nonzero.

In fact a may be any number >1. The numbers b,h can be defined as the first two successive zeros after a of a specific real separated radial solution, with simple zeros proved below. An explicit nonzero v in Z changes sign in Omega, so k^2 is an excited, not the lowest, cavity eigenvalue. The finite-dimensional space E here is the FULL cavity eigenspace, not a selected-mode replacement; exhibiting one member proves Z nonzero without assuming the other modes absent.

(C) For the a,b,h from (B), fix ell>h, put Delta=ell-h, and for 0<epsilon<Delta/4 define the ACTUAL common obstacle

 C_epsilon={h<xi<ell, (xi-h)(ell-xi)(1-eta)>epsilon^2}.

It is bounded, one-sided real analytic, has smooth whole boundary and is separated from closure(E_b). Both E_a union C_epsilon and E_b union C_epsilon are original admissible obstacles, with connected exteriors, lying in the fixed ball of radius c ell. Their volume difference is the fixed positive volume of E_b minus closure(E_a). For EVERY such positive epsilon their actual original-plane whole-target residual is positive and their full far fields are unequal, by (A). Thus the explicit excited nodal kernel in the corresponding CLOSED cavity does not provide an attained original-plane endpoint for these positive-aperture designs.

Scope: this is an exact physical nonattainment test of a specified nonround excited-nodal design. It does not classify its actual resonant limit, prove a positive uniform residual lower bound, construct a second zero wall, exclude nonconfocal designs, prove full original uniqueness, or produce an original counterpair. No general physical implication is inferred from an auxiliary eigenfield alone.

## proof

Part(A) is established in sections1--4, part(B) in section5 and part(C) in section6, using the complete included foundation F. Section7 records exact dependencies and limitations. No other assertion is included.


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


# Extended main selected theorem

## statement

# Exact selected statement: a nonround excited nodal design and its original-plane endpoint exclusion

Fix the ORIGINAL k>0, d in S^2 and p(x)=exp(ik x dot d) with coefficient one. Choose an orthonormal coordinate frame with third axis d and a number c>0; this is a coordinate convention, not a change of k or of the incident wave. For t>1 let

 E_t={ (x_1^2+x_2^2)/(c^2(t^2-1))+x_3^2/(c^2 t^2)<1 }.

These are nonround confocal prolate ellipsoids. On the complement of the focal segment [-cd,cd] set

 xi=(|x-cd|+|x+cd|)/(2c), eta=x_3/(c xi),
 omega=(x_1/(c sqrt(xi^2-1)),x_2/(c sqrt(xi^2-1)),eta) in S^2.

(A) For any 1<a<b and any bounded open one-sided C-infinity common obstacle C (empty is permitted) with closure(C) disjoint from closure(E_b), assume D_a=E_a union C and D_b=E_b union C have connected exteriors. Their ACTUAL outgoing sound-soft scattering solutions for the SAME p have different complete complex far fields. More precisely, the total field U_a for D_a cannot vanish on the WHOLE surface partial E_b, and integral_(partial E_b)|U_a|^2 dS>0. C may have arbitrary allowed components and geometry. No uniform lower bound over C is asserted.

(B) There exist exact 1<a<b<h, at this SAME fixed k,c, for which the complete Dirichlet k^2 eigenspace E of the connected cavity Omega=E_h minus closure(E_a) has

 Z={v in E: v=0 on the WHOLE partial E_b} nonzero.

In fact a may be any number >1. The numbers b,h can be defined as the first two successive zeros after a of a specific real separated radial solution, with simple zeros proved below. An explicit nonzero v in Z changes sign in Omega, so k^2 is an excited, not the lowest, cavity eigenvalue. The finite-dimensional space E here is the FULL cavity eigenspace, not a selected-mode replacement; exhibiting one member proves Z nonzero without assuming the other modes absent.

(C) For the a,b,h from (B), fix ell>h, put Delta=ell-h, and for 0<epsilon<Delta/4 define the ACTUAL common obstacle

 C_epsilon={h<xi<ell, (xi-h)(ell-xi)(1-eta)>epsilon^2}.

It is bounded, one-sided real analytic, has smooth whole boundary and is separated from closure(E_b). Both E_a union C_epsilon and E_b union C_epsilon are original admissible obstacles, with connected exteriors, lying in the fixed ball of radius c ell. Their volume difference is the fixed positive volume of E_b minus closure(E_a). For EVERY such positive epsilon their actual original-plane whole-target residual is positive and their full far fields are unequal, by (A). Thus the explicit excited nodal kernel in the corresponding CLOSED cavity does not provide an attained original-plane endpoint for these positive-aperture designs.

Scope of (A)--(C): this is an exact physical nonattainment test of a specified nonround excited-nodal design. It does not classify its actual resonant limit, prove a positive uniform residual lower bound, construct a second zero wall, exclude nonconfocal designs, prove full original uniqueness, or produce an original counterpair. No general physical implication is inferred from an auxiliary eigenfield alone.

(D) The actual resonant limit for these exact tapered shields does not require Z=0. More generally keep fixed k,d,c, 1<h<ell and the same C_epsilon in(C). Let K be any fixed bounded open one-sided C-infinity obstacle with connected exterior and closure(K) strictly inside E_h. Put Omega=E_h minus closure(K), and let U_epsilon be the ACTUAL total field for K union C_epsilon with the SAME coefficient-one plane. These unions are admissible for every sufficiently small positive epsilon. For every fixed physical ball B_T containing closure(E_ell) strictly inside, their zero extensions u_epsilon into the obstacle obey

 ||u_epsilon||_(H1(B_T))<=C_T,
 ||U_epsilon||_(H1(Omega))<=C_T epsilon^(-2) exp(-gamma/epsilon)             (D1)

for positive constants and sufficiently small epsilon. Constants depend on the fixed geometry,k,T and may change when K changes. No nonresonance, simple spectrum, Z=0 or pointwise nonzero normal derivative is assumed. In particular the FULL Dirichlet k^2 eigenspace of Omega, if nonzero, is included in the estimate. For any fixed compact smooth target surface Sigma strictly inside Omega, integral_Sigma |U_epsilon|^2 tends to zero; the unnormalized mass on any fixed measurable subregion of Omega tends to zero. This applies in particular to the excited Z-nonzero example(B), with K=E_a and Sigma=partial E_b.

The positive-parameter endpoint exclusion in(A)--(C) remains separate. Part(D) concerns the actual prescribed load, not an arbitrary resonance normalization or a claim that k^2 lies outside the closed-cavity spectrum. It does not assert this estimate for arbitrary shielding geometries or for epsilon-dependent tuning of K,h,ell. It does not construct an admissible limiting original pair or a second zero wall.

## proof

The complete preceding proof establishes(A)--(C). G1--G5 prove(D) with every multiplicity and actual load retained; G6 states the scope. No other assertion is included.


Use AGENTS.md to verify the above proof for the statement.