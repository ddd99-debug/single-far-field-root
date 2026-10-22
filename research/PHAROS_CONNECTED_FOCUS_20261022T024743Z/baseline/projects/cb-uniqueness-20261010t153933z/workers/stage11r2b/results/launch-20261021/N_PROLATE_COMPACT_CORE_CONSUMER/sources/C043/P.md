# Complete carrying proof

The proof uses actual outgoing fields and the unbounded common exterior only. All Sobolev spaces are complex unless otherwise specified. Surface harmonic coefficients below use an L2-orthonormal basis on the actual sphere. Forms are linear in the first argument. No fixed small-frequency, smooth-family or analytic-wall assumption enters the new estimates.

## Dependency and source boundary

Section F below is the complete exact radial/variational foundation extracted from phase030/P section2. Its alternative Wronskian proof of nonvanishing is supplied there, so its optional forward reference to the old section5 is not used. We use only its fixed real-frequency outgoing operator, Fredholm argument, ordinary fixed-obstacle regularity and Rellich implication. No frequency-pairing theorem or old certificate is a premise. The capacity argument and actual-pair restriction are proved fully below, including the cutoff construction originally used in phase008. No phase009 finiteness conclusion is used.

The primary source Chandler-Wilde, Hewett, Moiola and Besson, 'Boundary element methods for acoustic scattering by fractal screens', Numerische Mathematik147(2021),785-837, DOI10.1007/s00211-021-01182-y, Lemma2.5, was downloaded as L.pdf, extracted as L.txt and its full proof read. Its Hilbert-space setting has closed subspaces W_j Mosco-converging to W: strong recovery for every element of W and membership in W of weak limits from W_j. For a bounded sesquilinear form equal to a coercive form plus a compact operator and invertible on W, its restrictions are eventually uniformly invertible, and fixed-load solutions converge strongly. This is the relevant antecedent, not a new general theorem here. We prove the needed W=H specialization directly, and separately establish that the ACTUAL Dirichlet spaces satisfy recovery. The paper's screen geometries and fractional boundary-source spaces are not substituted for our volume spaces. paper_id=DOI:10.1007/s00211-021-01182-y; theorem_id=Lemma2.5; arXiv_id=not used.

## F. Full outgoing foundations (exact carrying extraction)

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


## 1. Capacity cutoffs on a fixed ball

For compact K contained in B_R choose an energy competitor eta with integral|grad eta|^2<=2 cap(K) when cap(K)>0. Truncating eta to [0,1] gives a compact H1 function equal to1 near K with no larger gradient energy. Let rho be a fixed smooth cutoff equal to1 on a neighborhood of closure(B_R), supported in B_L, L>R. Replacing eta by rho eta gives 0<=eta<=1, eta=1 near K, compact support in B_L, and

 ||eta||_H1(R3) <= C(R,L) sqrt(cap(K)).                         (1)

Here no boundary constant of K is hidden. Indeed in R3 Hardy's inequality integral |f|^2/|x|^2 <=4 integral|grad f|^2 follows by integrating div(x/|x|^2)=1/|x|^2 against |f|^2, integrating by parts, and applying Cauchy--Schwarz. The sphere boundary term at radius delta tends to zero for smooth f; density proves the H1 version. It implies ||f||_L2(B_L)<=2L||grad f||_L2(R3). The product rule with rho proves(1). Capacity is monotone by inclusion directly from its test definition. A nonempty open K-interior has positive capacity, since applying the same Hardy bound on a containing ball to a test >=1 on a fixed interior ball gives a positive energy lower bound. Thus cap(closure(D))=0 for an admissible D is possible only for D empty. For the empty set take eta=0.

Set H=H1(B_L), and V_D={v in H:v=0 almost everywhere on D}. This is a closed subspace. For smooth one-sided D with closure inside B_R, it is exactly the space of zero-extended exterior H1 functions whose trace on the whole inner boundary is zero. The identification follows in a flattened boundary chart by the one-dimensional H1 trace theorem: a jump across the boundary is incompatible with an H1 weak derivative; a zero-trace function extended by zero has no jump. Reflection, local mollification and a finite partition of unity give both implications. No uniform moving chart bound is required for this identification.

If cap(closure(D_n))->0, every smooth f on closure(B_L) has f_n=(1-eta_n)f in V_Dn with f_n->f in H by(1). Smooth density in H (reflection across the fixed spherical boundary and mollification) and a diagonal choice give strong recovery for every f in H. The weak-limit condition is automatic since the limiting space is all H. Notice that the eta_n may cover widely dispersed components. No Hausdorff convergence of the obstacles or diameter collapse is asserted.

## 2. Uniform ACTUAL resolvent and field convergence

On H use the fixed real-k form

 a(v,w)=integral_BL(grad v dot grad conjugate(w)-k^2 v conjugate(w))
          -<T_k gamma v,gamma w>.

The full outgoing T_k and the form a_0 of F are now on the FIXED outer sphere S_L. Thus a=a_0+K_0, with a_0 coercive on H and K_0 compact H->H*. Compactness is a property of this fixed ambient ball: the volume H1->L2 embedding and the all-mode compact difference T_k-T_0 prove it. This is not a claim that any moving-boundary resolvent is uniformly controlled by its chart norms. The restriction of a to V_D is the actual exterior form after zero extension, because both functions and their gradients vanish almost everywhere in D. F proves that this restriction is invertible for each admissible D, including the empty one.

There exist delta>0 and C<infinity, depending only on k,R,L, such that the inverse on V_D has norm<=C for every cap(closure(D))<delta. Otherwise choose D_n with capacity->0 and v_n in V_Dn of H norm1 with restricted residual norm tending0. Passing to a weak subsequence gives v_n weakly convergent to v in H. For each w in H take strong recovery w_n in V_Dn from section1. Boundedness of a and the vanishing residual give a(v,w)=lim a(v_n,w_n)=0. The free-space case of F gives v=0. Compactness of K_0 gives K_0(v_n,v_n)->0; testing the residual with v_n gives a(v_n,v_n)->0. Therefore a_0(v_n,v_n)->0, contradicting coercivity and ||v_n||_H=1. This proves the claimed uniform bound.

For any entire Helmholtz q the actual zero-extended total field is the solution in V_D of

 a(u_D,w)=f_q(w):=<partial_r q-T_k q,gamma w>.                 (2)

No zero extension has been declared globally source-free: (2) is tested only in V_D. The surface distribution on the actual obstacle remains present for unrestricted tests. The free entire plane p solves a(p,w)=f_p(w) for all w in H, by integration by parts on the ball. Using p_D=(1-eta)p as a comparison in V_D, boundedness of a, the uniform inverse and (1) yield

 ||u_D-p||_H1(B_L) <= C(k,R,L) sqrt(cap(closure(D)))           (3)

for the ORIGINAL coefficient-one plane, with constants uniform in d because |p|=1 and |grad p|=k. More generally if q_n->p in C1 near S_L and cap(closure(D_n))->0, then f_qn->f_p in H* and the same comparison proves

 ||u_Dn-p||_H1(B_L)->0.                                      (4)

This holds on every fixed ball larger than the fixed obstacle ball; its constants may depend on that radius, and no exchange of radius/parameter quantifiers is used. For arbitrary nonempty D the H1 difference inside D is part of the norm: u_D=0 there. It is not removed by a normalization.

We also need a uniform actual scattered-field bound away from the obstacle ball. Choose fixed R<r_1<r_2<L. On a collar of S_r2 contained outside B_R, s_D=u_D-p solves Helmholtz, and (3) plus fixed interior elliptic estimates bounds its Cauchy data on S_r2 by C sqrt(cap). The estimates can be obtained by cutoff difference quotients, the equation, iteration, and Sobolev embedding on this FIXED collar, as described in F. For q_n as in(4), the same Cauchy data of s_n=U_Dn-q_n tend to zero since q_n->p there in C1 (interior elliptic estimates also give all fixed higher orders on smaller collars). The outgoing Green representation on S_r2, with kernel exp(ik|x-y|)/(4pi|x-y|), implies for every fixed M>r_2

 sup_{|x|>=M} |s_D(x)| <= C(k,R,L,M) sqrt(cap),               (5)

and the analogous supremum tends0 in the sequence case. To check uniformity to infinity, |G_k(x,y)|<=C/(1+|x|) and |partial_ny G_k(x,y)|<=C/(1+|x|) for y on S_r2 and |x|>=M; compact intermediate radii have the positive separation M-r_2. The Green integral is controlled by the Cauchy norms. All harmonics, including the low modes, are retained. For p, (5) makes U_D nonzero on |x|>=M once capacity is small. For q_n, this conclusion follows from (5) only if q_n is uniformly nonvanishing there; the extra global convergence in(C) guarantees it. Compact convergence of q_n alone does not.

## 3. Actual unbounded common exterior and compact restrictions

Take any pair in(A). Let E be the unbounded component of G_A intersect G_B. F's Rellich implication and interior analyticity give U_A=U_B on E only. The complement of closure(B_L) lies in E. If x belongs to boundary(E) intersect G_A, it belongs to boundary(B): it cannot be in B, and if it were in G_B a small connected ball in G_A intersect G_B meeting E would be contained in E. Approaching through E and using the whole zero trace of U_B gives U_A(x)=0. Points of boundary(E) on closure(A) also have zero value of u_A. Hence every connected component of the open nonzero set {U_A!=0} in G_A is either wholly inside or wholly outside E. Crossing boundary(E) within such a component is impossible. All components outside E are bounded inside B_L; outside that ball every point is in E.

Let M be the union of these outside nonzero components. It is open, contained in B_L minus closure(A). The closures of the obstacles actually lie in a strictly smaller ball, so all these components are in that smaller ball: the exterior of any such containing ball is already in E. Thus M has positive distance from S_L. If B is not a subset of A, there is a nonempty open ball in B minus closure(A). To justify this for arbitrary allowed components, a one-sided smooth open set A is regular open, A=int(closure(A)); if the open B were contained in closure(A), it would be contained in A. The ball lies outside E. Analyticity and connectedness of G_A imply U_A cannot vanish identically on this ball. Otherwise U_A=0 on G_A; then q=-s_A outside a ball is an outgoing entire field and hence zero by the empty-obstacle uniqueness in F, contrary to q nonzero. Thus M is nonempty and its actual field restriction is nonzero.

Here is the full H1 cutoff argument, including critical zeros and arbitrarily many components. Extend U_A by zero into A and multiply by a smooth cutoff which equals1 on a containing ball and has support inside B_L. Call the resulting continuous compact H1 function v. Individual-obstacle regularity in F and the zero trace imply v is Lipschitz on this compact set; no uniform Lipschitz bound over obstacles is used. On M it equals U_A, and the whole boundary of M lies in {v=0}. For epsilon>0 put

 w_epsilon=1_M (1-epsilon/|v|)_+ v,

interpreting it as0 when v=0. Its support is a compact subset of M. Indeed any limit point from M with |v|>=epsilon has a connected small ball on which v!=0; this ball remains in the same selected component. The radial truncation of a complex number is Lipschitz, and its restriction creates no jump, since it is identically zero near boundary(M). Hence w_epsilon is H1 and can be mollified with support inside M. Its values and gradients converge by dominated convergence to w=1_M u_A and 1_M grad u_A: the truncation derivatives are bounded by a fixed multiple of |grad v| and converge pointwise on {v!=0}. Applying this first to differences of truncations proves the limit has that weak derivative, without assuming it in advance. Thus w in H_0^1(M), hence H_0^1(B_L), and grad w=1_M grad u_A almost everywhere. This argument works for the entire union, not just a finite selection of components.

The Helmholtz equation holds on M. Test it first with compact smooth tests and then with w using its H_0^1(M) approximation. This gives

 ||grad w||_2^2=k^2||w||_2^2.                                (6)

This does NOT assert (Delta+k^2)w=0 on R3. The zero extension still has the actual signed normal sources at its interfaces. No equality was granted in a bounded common-exterior component outside E; any nonzero portions there are simply retained in M.

## 4. Support bound and unnormalized plane gap

Normalize w only temporarily to v=w/||w||_2, so ||v||_2=1 and ||grad v||_2=k. Use the unitary Fourier transform (2pi)^(-3/2) integral exp(-ix dot xi)v(x) dx. Plancherel and the gradient identity give that the high-frequency piece v_hi on |xi|>2k has squared L2 norm<=1/4. The complementary piece has

 ||v_lo||_infinity^2 <= (2pi)^(-3) |B_(2k)| ||v||_2^2
                        =4k^3/(3pi^2).

Since v vanishes off M, integrate |v|^2<=2|v_lo|^2+2|v_hi|^2 on M to get 1<=8k^3 |M|/(3pi^2)+1/2. Therefore |M|>=v_k=3pi^2/(16k^3). This elementary bound needs neither a regular boundary nor an imported eigenvalue inequality.

Now return to the ACTUAL unnormalized w. Put e=u_A-p and f=p^(-1)w in H_0^1(B_L). Multiplication by the smooth unit-modulus p^(-1) preserves H_0^1 and ||f||_2=||w||_2. The restriction gradient identity gives exactly

 grad f=1_M grad(p^(-1)u_A)=1_M grad(p^(-1)e),

since p^(-1)p=1. Consequently ||grad f||_2<=E_k(e), whereas

 ||f||_2=||w||_2 >= sqrt(|M|)-||e||_2 >= sqrt(v_k)-E_k(e)/k.

Extend f by zero to the cube(-L,L)^3. Expanding in the one-dimensional Dirichlet sine basis in its first coordinate, or integrating the corresponding one-dimensional inequality for almost every other coordinate, proves ||f||_2<=(2L/pi)||grad f||_2. Density extends it from compact smooth functions to H_0^1. Combining proves

 E_k(e) >= sqrt(v_k)/(2L/pi+1/k).                             (7)

This bound uses the coefficient-one nonvanishing plane on the WHOLE M, including regions inside B. No lower bound on the amplitude of U_A or its original normalization was assumed. Parts(A) follow.

## 5. Confinement of arbitrary original competitors

For original-plane reference A contained in B_R, (5) implies |U_A|>=1/2 on |x|>=M for a FIXED M>R once cap(A) is sufficiently small. Suppose an admissible same-data B reaches radius M. At a point x_0 of maximum radius r_max on closure(B), r_max>=M, the ray {(1+s)x_0:s>0} is outside both closures and reaches infinity. It lies in E, so U_A=U_B along it. The reference is smooth near x_0 because x_0 is outside closure(A), and continuity of the actual B trace yields U_A(x_0)=U_B(x_0)=0. Contradiction. Therefore closure(B) is contained in B_M. Neither bounded buried components nor a chosen topology were used. The same argument applies to the second version of(C) using sup_R3|q_n-p|->0 and the uniform scattered-field decay from section2. It is unnecessary in the first version of(C), where both obstacles are bounded by hypothesis.

## 6. Proof of the capacity exclusions

First fix k,R and d and set c=0. If the conclusion of(B) failed for every capacity threshold, there would be distinct original pairs (A_n,B_n) with closure(A_n) in B_R and cap(A_n)->0. Sections2 and5 put both obstacles in one fixed ball B_M for all sufficiently large n. Select C_n as follows. If B_n is not a subset of A_n, use C_n=A_n with other obstacle B_n. Otherwise B_n is a proper subset of A_n; use C_n=B_n with other obstacle A_n. Monotonicity gives cap(C_n)<=cap(A_n)->0 in both cases, and C_n lies in B_M. For any fixed L>M, section2 gives ||u_Cn-p||_H1(B_L)->0. The nonzero compact restriction and (7), applied in this ordering, give instead a fixed strictly positive lower bound on E_k(u_Cn-p). Contradiction.

Empty members cause no exception. For p, an empty member has field exactly p and far field0. Equality would force the other actual total field to be p in its connected exterior, contradicting its whole zero trace if it is nonempty. The cutoff argument also applies with empty anchor. All nonempty capacity-zero cases were excluded directly in section1.

The constants can be chosen uniformly in d, either from the explicit uniform norms in(3), or by orthogonal rotation of the entire argument. Translating a pair by -c and multiplying its total and scattered fields by exp(-ik c dot d) converts the SAME original plane to exp(ik y dot d). Its far field is multiplied by exp(ik c dot(hat x-d)), a unit-modulus factor, so equality is preserved. Capacity is translation invariant by a change of variables in its defining tests. Thus the threshold depends on k,R only. This proves(B).

For(C), perform the same ordering after either the assumed common radius bound or the confinement of section5. The selected C_n has capacity->0 and remains in a fixed ball. Apply(4), not a changed incident field, to its ACTUAL q_n solution. Since q_n->p locally, q_n is nonzero for all large n. Apply(A) with this same q_n; the comparison in(7) is still to the fixed p. It contradicts(4) exactly as above. This proves both correctly quantified sequence versions.

## 7. Executed quantifier countertest and scope

The first exploratory NEXT_ACTION claimed the one-bounded-member auxiliary-sequence version from compact convergence of incidence alone. The first unsupported inference was uniform nonvanishing at all large distances. It is false: with d=e_z, q_n=exp(ikz)-exp(-n^2)exp(ik sqrt(1+n^2)x-kn y) solves Helmholtz because (sqrt(1+n^2),in,0) has complex squared length1. On every complex compact the second term and each fixed derivative tend0, while at (0,-n/k,0) the whole q_n equals0. This is an exact incident-field countertest of that inference, NOT a physical pair. No counterexample to the unqualified physical assertion is claimed. Parts(B),(C) use only the repaired quantifiers.

The theorem removes capacity-null degeneration for the stated ACTUAL pairs. The sources and the complete second zero wall were essential in deriving(6), not discarded in passing to H1. It does not control any positive-capacity limiting set's smoothness, prove a uniform meridian collar or inner chord, construct a global coefficient-free sequence, or exclude all original pairs. No final original-goal audit or original success is claimed. All arguments are analytic; no finite residual, numerical tail or certificate replay is used. Reproduction: run build.py with the installed interpreter to materialize the exact proof/request, then independently check sections1--6 and the complete foundation F.

## Main scoped theorem

The statement submitted as S.md is proved by F and sections1--6. It is repeated exactly below to fix all quantifiers.

# Actual whole-wall H1 gap and small-capacity reference uniqueness

Fix k>0 and d in S2, and p(x)=exp(ik x dot d). An admissible obstacle is a bounded open one-sided C-infinity subset of R3 whose exterior G_D=R3 minus closure(D) is connected. Arbitrary allowed components and the empty obstacle are permitted. U_D=q+s_D is its actual total field for a specified entire Helmholtz incidence q, with outgoing s_D and zero trace on the WHOLE boundary. Its data are the full complex far field of s_D. Write u_D for U_D extended by zero into D. Capacity means the Newtonian energy capacity cap(K)=inf integral_R3 |grad eta|^2 over real eta in C_c^infinity(R3) with eta>=1 near K.

(A) Let A,B be two such obstacles with closures contained in B_L(0), with the same full far field for the same nonzero entire Helmholtz incidence q. Suppose B is not a subset of A. Then there is a bounded open M contained in B_L minus closure(A), a union of actual nonzero components of U_A, such that w=1_M u_A is nonzero, belongs to H_0^1(B_L), has grad w=1_M grad u_A almost everywhere, and

 integral |grad w|^2=k^2 integral |w|^2,
 |M| >= v_k:=3 pi^2/(16 k^3).

In particular, writing E_k(u_A-p)=||grad(u_A-p)||_L2(B_L)+k||u_A-p||_L2(B_L), one has the ACTUAL unnormalized gap

 E_k(u_A-p) >= sqrt(v_k)/(2L/pi+1/k).

No equality of fields in disconnected bounded common-exterior components, regularity of nodal boundaries, or nonvanishing normal derivative is assumed.

(B) For every k>0 and R>0 there is epsilon(k,R)>0 such that, for every c in R3 and every d in S2, an admissible reference D with closure(D) contained in B_R(c) and cap(closure(D))<epsilon(k,R) is uniquely determined among ALL admissible competitors by its full complex far field for the SAME coefficient-one plane exp(ik x dot d). No size bound on the competitor, curvature bound, component-count bound, connected-boundary condition or nesting assumption is imposed. The assertion includes the empty reference. The threshold is existential, not an explicitly evaluated numerical constant.

(C) There cannot be a sequence of distinct admissible pairs (A_n,B_n), having equal full far fields for the same entire Helmholtz incidence q_n at each n, such that both closures are contained in one fixed ball, cap(closure(A_n))->0, and q_n->p in C1 on every real compact set. The same exclusion holds with only A_n in a fixed ball if additionally sup_R3 |q_n-p|->0. Compact convergence alone is NOT asserted to control an unbounded competitor. In particular these clauses apply to their stated ACTUAL plane-approaching pair sequences, not to separately constructed one-wall fields.

This is a scoped theorem. It does not prove full-class original uniqueness, construct a counterpair, exclude positive-capacity degenerations, give an endpoint sequence, or supply the collar/chord bounds of a conditional continuation theorem.
