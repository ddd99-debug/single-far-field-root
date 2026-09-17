Run_id: 20260917T190308Z_c30c32f81f82. Statement: # Exact selected statement: a nonround excited nodal design and its original-plane endpoint exclusion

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

Normalization check against the retrieved primary formulas: DLMF 30.13.E9 and Dunster arXiv:1601.00699, equation(1.20), write their angular equation using lambda_D+q^2(1-eta^2). Our eigenvalue is Lambda=lambda_D+q^2, NOT lambda_D. All estimates below use our nonnegative Lambda. These references check the formulas; their special-function asymptotic theorems are not proof premises here.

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


Use AGENTS.md to verify the above proof for the statement.