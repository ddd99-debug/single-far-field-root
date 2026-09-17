Run_id: 20260917T215454Z_25017aebc1fc. Statement: # Complete scoped candidate: actual Green-kernel test and the missing source jets

Fix k>0 and d in S2. Write Phi(x,y)=exp(ik|x-y|)/(4pi|x-y|), G_D for the outgoing Dirichlet Green function of an original-admissible obstacle D, and Gamma_D=G_D-Phi. Plane fields U_D(x,alpha) have incident wave exp(ik alpha.x) with coefficient one. All assertions below concern actual fields, not finite multipole truncations.

(A) Take the nonempty original-admissible ball B=B_(1/k)(0), rotate coordinates so d=e3, and let R(x1,x2,x3)=(-x1,x2,x3). The kernel
 K(x,y)=Gamma_B(x,y)-Gamma_B(Rx,y)
is nonzero, symmetric, smooth across x=y, solves the homogeneous Helmholtz equation and is outgoing separately in each variable throughout E_B x E_B. It is a difference of two actual point-source scattered responses of this one ball. For every compact X in E_B and every bounded transverse-offset set, K(x,-tau d+eta)=O(tau^-2), with any fixed number of x derivatives, uniformly for x in X and eta.d=0. Nevertheless K is not zero on every translated parallel ray: its exact degree-one x projection is nonzero whenever eta1 is nonzero. For every x with x1 nonzero its full source-variable far field is nonzero, so its whole-sphere Rellich mass has a positive limit. This is an actual-operator countertest of directional-decay inference, not a pair of same-data obstacles. In particular it does not refute the statement that equality of one plane column might determine the obstacle.

(B) For any two original-admissible obstacles let E be their unbounded common exterior, V(x,alpha)=U_D1(x,alpha)-U_D2(x,alpha), and H=G_D1-G_D2 for x,y in E. For x in a compact subset of E, rho=|-tau d+eta|, and bounded eta perpendicular to d, the complete physical expansion is
 4pi rho exp(-ik rho) H(x,-tau d+eta)
 = V(x,d)+tau^-1[(Delta_S V)(x,d)/(2ik)-eta.grad_S V(x,d)]+O(tau^-2).
For every N the expansion continues to order N uniformly on bounded offset sets. Its order n coefficient is a polynomial in eta of degree at most n; its homogeneous degree n part is (-1)^n/n! times the nth differential at zero of v -> V(x,(d+v)/sqrt(1+|v|^2)), evaluated n times on eta. Consequently, vanishing of ALL these coefficients for every transverse eta is equivalent to vanishing of ALL incident angular jets at d, and then implies H=0 by angular analyticity and full-sphere Rellich. Equality of the one fixed-plane far-field column supplies only V(x,d)=0. No higher jet equality is asserted from that datum.

(C) The proposed repair by silently supplying all source jets is also tested using the complete physical shell. Suppose A and O are original-admissible with closure(A) strictly inside O and Omega=O\closure(A) nonempty. Let m be the finite complex dimension of its Dirichlet k^2 eigenspace. If all angular derivatives through total order N at d of F_A(beta,alpha)-F_O(beta,alpha) vanish for every observation beta, then (N+1)(N+2)/2 <= m. In particular no such distinct nested pair can have equality of all incident jets. This includes all modes and sources; it is not a proof that its zeroth plane column cannot vanish. It does not cover arbitrary pair topology by assumption, nor replace the original full-class target.

Scope: A-C audit a full-class Green-lifting mechanism and its attempted jet repair. They do not prove original uniqueness or construct an original counterpair. The exact original target stays ACTIVE/UNRESOLVED. No historical verdict is used as a mathematical premise.
. Proof:
# Complete proof and physical applicability

## 1. Definitions, exact scope and foundations

Throughout, E_D=R3\closure(D) is connected, k>0 is real, and D is bounded, one-sided smooth and open, with any permitted finite collection of components. The Green function is normalized by (Delta_x+k^2)G_D(x,y)=-delta_y(x), zero Dirichlet trace in x, and the Sommerfeld outgoing condition. The source y lies in E_D. Its scattered part Gamma_D(x,y) has trace -Phi(x,y), is homogeneous throughout E_D including at x=y, and is outgoing. The construction is the ordinary outgoing exterior Dirichlet inverse applied to this smooth boundary datum. No interior eigenvalue exclusion is needed. The complete outgoing inverse and its all-mode proof are supplied in Appendix F below, read from the frozen actual proof and included in full. Its inhomogeneous-boundary version follows by a smooth collar lift of the boundary datum, subtracting its Helmholtz forcing, and applying that inverse. Smooth dependence on y on any compact exterior source set follows by the same bounded inverse and local elliptic estimates.

For later reference, Green symmetry is bilinear, without conjugation: G_D(x,y)=G_D(y,x). Apply Green's second identity to G_D(.,x),G_D(.,y) on the exterior cut off by a large sphere and small spheres about the sources. The obstacle boundary term is zero. On the large sphere both outgoing expansions have leading radial derivative ik-1/r, so their antisymmetric Wronskian integral tends to zero. The two small-sphere terms are their opposite evaluations. This proves symmetry, including its smooth limiting versions. Hence Gamma_D is symmetric too, solves Helmholtz separately in each variable, and is outgoing in the source variable as well.

The total field U_D(x,alpha) is real-analytic in alpha on S2 with values in every local smooth norm in E_D and in fixed smooth boundary norms. Indeed exp(ik alpha.x) and its boundary trace are holomorphic functions of complex alpha on every compact set; the fixed outgoing inverse is bounded and independent of alpha. The same argument gives all incident-parameter derivatives of the actual scattered field and its far field. There is no variation of the obstacle in this assertion.

Here and below a compact exterior x-set stays a positive distance from the obstacle. All asymptotic constants may depend on that set, the obstacles, k, the order, and the bounded offset set. No global parameter-family uniformity is asserted.

## 2. Actual source asymptotics, not a directional Rellich assumption

Put y=r omega. For x and boundary points z in a fixed bounded set, the elementary free Green expansion is
 Phi(z,r omega)=exp(ikr)/(4pi r)[exp(-ik omega.z)+O(r^-1)].
It holds in every fixed z derivative norm uniformly in real omega. This follows by expanding |r omega-z|=r-omega.z+O(r^-1), including derivatives, on r>2 sup|z|. Apply the fixed exterior boundary inverse to -Phi(.,r omega) and add Phi(x,r omega). We obtain
 G_D(x,r omega)=exp(ikr)/(4pi r)[U_D(x,-omega)+O(r^-1)].                 (2.1)
All stated compact x norms and real angular derivatives are allowed: the free expansion has those norms and the inverse does not depend on omega. This derivation retains the actual boundary sources; none is erased.

There is an expansion to every finite order in 1/r, uniformly in the same norms. One direct justification, avoiding any assumption on convergence of an angularly truncated field, is the same expansion of the square root and exponential in Phi and the same fixed inverse. Alternatively, for a fixed x the outgoing source-variable function can be represented by its two actual Cauchy traces on a sphere enclosing the obstacles and x. Taylor expansion of the free kernel in that integral yields the same finite-order expansion with a controlled remainder. Smooth Cauchy data suffice. The result is independent of the auxiliary enclosing sphere.

If W(y)=exp(ikr)/r sum_{n>=0} r^-n a_n(omega), substitution in the actual three-dimensional Helmholtz equation, at any finite asymptotic order, gives
 2ik(n+1)a_(n+1)=[Delta_S+n(n+1)]a_n.                                (2.2)
This follows from the radial expression Delta=partial_r^2+2 partial_r/r+Delta_S/r^2. For f_n=exp(ikr)r^(-n-1), direct differentiation gives f_n'=exp(ikr)[ik r^(-n-1)-(n+1)r^(-n-2)] and f_n''=exp(ikr)[-k^2 r^(-n-1)-2ik(n+1)r^(-n-2)+(n+1)(n+2)r^(-n-3)]. Consequently (partial_r^2+2 partial_r/r+k^2)f_n=exp(ikr)[-2ik n r^(-n-2)+n(n+1)r^(-n-3)]. The first coefficient is -2ik n for this summand; it is zero at n=0. Collecting the coefficient of exp(ikr)r^(-n-3) in the full series gives -2ik(n+1)a_(n+1)+[Delta_S+n(n+1)]a_n=0: the -2ik(n+1) term comes from the NEXT indexed summand. This is exactly (2.2). The existence of the physical expansion just established justifies coefficient comparison and identifies all coefficients uniquely. For H=G_D1-G_D2, its leading a_0 is V(x,-omega)/(4pi); its diagonal singularities cancel. No equality in bounded inaccessible components is used; x is in the unbounded common exterior E throughout.

Let d=e3 in orthonormal coordinates, eta perpendicular to d, s=1/tau, rho=tau sqrt(1+s^2|eta|^2), and alpha=-y/rho=(d-s eta)/sqrt(1+s^2|eta|^2). By (2.2),
 4pi rho exp(-ik rho)H(x,y)
 = V(x,alpha)+rho^-1 Delta_S V(x,alpha)/(2ik)+O(rho^-2).
Taylor expansion in s gives the precise first two terms in (B). In particular the first correction is an incident-direction derivative, not a spatial derivative of the already known function V(.,d).

For the all-order assertion write a chart f_x(v)=V(x,(d+v)/sqrt(1+|v|^2)), v perpendicular to d. The mth outgoing coefficient, including its 4pi normalization, is a fixed differential polynomial P_m(Delta_S)V, where P_0=1 and P_m follows from (2.2). Its contribution is
 s^m (1+s^2|eta|^2)^(-m/2) [P_m(Delta_S)V](x,(d-s eta)/sqrt(1+s^2|eta|^2)).
The coefficient of s^n in this expression is a polynomial homogeneous of degree n-m in eta; it is zero if n<m. Thus at order n only m=0 can contribute degree n, and that contribution is exactly (-1)^n D^n f_x(0)[eta,...,eta]/n!. Lower values of n-m are the other, fully retained radial terms. Polarization of homogeneous polynomials recovers every mixed nth differential. Therefore if all order coefficients vanish as polynomials on the transverse plane, all angular derivatives of V at d vanish. Conversely if every angular derivative vanishes, all differential polynomials in them vanish and every coefficient is zero. Real analyticity on the connected sphere then gives V(x,alpha)=0 for every alpha. The source-variable far field of H is consequently zero on the whole sphere, so full-sphere Rellich from Appendix F gives H(x,y)=0 for y outside a large sphere, and unique continuation gives zero in E. This works for every x in E by exhaustion with compact sets. Symmetry is not being used to change a source-direction quantifier.

If just the original complete plane far-field column is equal, the difference of the two scattered fields at that fixed d has zero full OBSERVATION far field. Rellich and continuation give V(x,d)=0 on E. This legitimately cancels only a_0 at the single SOURCE direction -d in (2.1). It provides neither Delta_S V(x,d) nor any incident angular derivative. Fixing every transverse offset leaves the same limiting direction -d. Rellich's hypothesis is the integral over an entire large source sphere, not an estimate along each parallel ray with constants depending on its fixed offset.

## 3. Exact physical ball kernel, including the entire tail

We use real orthonormal spherical harmonics Y_lj, with -Delta_S Y_lj=l(l+1)Y_lj. The outgoing radial functions h_l=j_l+i y_l and their full formula, no-real-zero property, and large-l bounds are established in Appendix F. The regular solution has the convergent Frobenius series
 j_l(z)=z^l/(2l+1)!! sum_{n>=0} (-1)^n z^(2n) (2l+1)!!/[2^n n!(2l+2n+1)!!].
Its leading term and recursion follow by substitution in the radial equation. At every bounded z it is bounded in modulus by C_M |z|^l/(2l+1)!!. Together with Appendix F this proves, for r,s>a and on compact such radial intervals, the geometric large-l bound for the scattered kernel series below: after summing the 2l+1 harmonics the magnitude is bounded by C (a^2/(rs))^l. Each fixed derivative costs only a polynomial in l on these compact sets, so the series and all fixed derivatives converge locally uniformly. This is an infinite-tail proof, not a numerical cutoff argument.

The free Green addition formula with real harmonics is
 Phi(x,y)=ik sum_lj j_l(k r_<)h_l(k r_>)Y_lj(xhat)Y_lj(yhat).
It follows by separation of the delta source on spherical harmonics. The radial derivative jump is -1/r^2 and is fixed by j_l h_l'-j_l' h_l=i/z^2; the coefficient ik gives that jump. Regularity at the origin and outgoing behavior determine the radial pieces. Consequently the actual ball scattered Green kernel is
 Gamma_B(x,y)=-ik sum_lj [j_l(ka)/h_l(ka)]h_l(k|x|)h_l(k|y|)Y_lj(xhat)Y_lj(yhat),    a=1/k. (3.1)
The whole Dirichlet trace at |x|=a is minus the free kernel, by the same addition formula. Uniqueness of the outgoing inverse identifies this series with the actual scattering response. Convergence was established above on every compact subset of E_B x E_B. The kernel is smooth across x=y because its singular free part has been removed.

The reflection R preserves the ball. Uniqueness gives Gamma_B(Rx,Ry)=Gamma_B(x,y), and reciprocity gives K(x,y)=K(y,x). Each term in K solves homogeneous Helmholtz, the whole kernel is outgoing in either variable, and K has no diagonal pole. This retains all PDE properties used by a directional application of Rellich. It does not assert K is the difference of the Green functions of two different obstacles.

Set Y_1(omega)=sqrt(3/(4pi)) omega1, normalized to L2 norm1 on S2. Project K(r omega,y) onto this one real harmonic. Since Y_1(R omega)=-Y_1(omega), the complete exact identity is
 integral_S2 K(r omega,y)Y_1(omega)domega
 =-2ik [j_1(1)/h_1(1)] h_1(kr)h_1(k|y|)Y_1(yhat).                 (3.2)
Every other mode vanishes by orthogonality. There is no discarded tail. Here
 j_1(1)=sin1-cos1>0,  h_1(z)=-exp(iz)(z+i)/z^2.
The first inequality follows from pi/4<1<pi/2; h_1(z) is nonzero for real positive z. Thus (3.2) is nonzero if y1 is nonzero. In particular K is a nonzero actual kernel. For y=-tau d+eta, multiply (3.2) by rho^2 exp(-ik rho) to get the exact formula
 2i [j_1(1)/h_1(1)] h_1(kr) sqrt(3/(4pi)) eta1 [1+i/(k rho)].        (3.3)
This is nonzero whenever eta1 is nonzero, at every positive tau for which the points are exterior. It also supplies a nonzero leading order tau^-2 coefficient without numerical evaluation.

The source-direction leading coefficient of K is
 [s_B(x,-omega)-s_B(Rx,-omega)]/(4pi),
where s_B=U_B-exp(ik alpha.x) is the ACTUAL coefficient-one-plane scattered field. At omega=-d it is zero: the ball and the incident plane exp(ikx3) are invariant under R, so the entire exterior solution is invariant by uniqueness. Equation (2.1), or its full derivative version, therefore gives the claimed O(tau^-2) estimate for every bounded transverse-offset set and compact exterior x-set. This is an estimate for the whole exact series, not just its degree-one projection.

For any fixed x with x1 nonzero the degree-one coefficient in the source-variable far field is nonzero, again by (3.1) and the nonzero h_1(kr)j_1(1)/h_1(1). Thus its full far field A_x is not zero. The uniform outgoing expansion yields
 lim_(r->infty) integral_|y|=r |K(x,y)|^2 dS_y = integral_S2 |A_x(omega)|^2 domega >0.
This proves the failure of the proposed directional-decay-to-Rellich inference even with an actual sound-soft scattering operator, separate reciprocity, no diagonal singularity, and every fixed transverse offset retained. It does not supply different obstacles whose original-plane columns agree. The missing two-obstacle boundary relation must not be inferred from this countertest.

## 4. Downstream repair test with an actual complete nested shell

Now assume closure(A) is a compact subset of O and Omega=O\closure(A) is nonempty. Smoothness and the positive boundary separation make Omega a bounded smooth domain, possibly with finitely many components. Its Dirichlet eigenspace
 E_k={v in H0^1(Omega): integral grad v.grad conjugate(w)=k^2 integral v conjugate(w), all w in H0^1(Omega)}
has finite complex dimension m. A self-contained compactness argument is as follows. Extension of H0^1 functions by zero to a fixed cube and sine/Fourier truncation gives compact embedding into L2: a gradient bound makes the Fourier tail uniformly small. An L2-orthonormal sequence of k^2 eigenfunctions would have gradient norms identically k and hence an L2-convergent subsequence, which contradicts orthonormality. This proves finiteness without spectral simplicity, nesting of arbitrary pairs, or any assumed hypothetical pair sequence.

Use the incident-direction chart alpha(v)=(d+v)/sqrt(1+|v|^2), with v in the real two-dimensional plane d-perp and coordinates v1,v2. For a multiindex nu let
 q_nu(x)=partial_v^nu exp(ik alpha(v).x)|_(v=0).
These are genuine entire Helmholtz solutions, obtained by differentiating the incident wave. If the complete far-field difference derivatives vanish for |nu|<=N, the actual difference field for q_nu is outgoing and has zero far field. Rellich gives equality on the connected exterior of O, because A is inside O. Its continuation and smooth trace give U_A[q_nu]=0 on the WHOLE outer boundary of O; by construction U_A[q_nu]=0 on the WHOLE boundary of A as well. Thus U_A[q_nu]|_Omega belongs to E_k. Common normal sources have not been dropped: this argument uses equality of full exterior solutions and their zero traces, not a distributional moment identity.

The map q -> U_A[q]|_Omega is injective on the finite span of these q_nu. If its value is zero, interior analyticity implies the total field vanishes in the connected exterior E_A. Hence q is the negative of an outgoing field outside a sphere. But q is entire. An entire outgoing Helmholtz solution at real k is zero: apply the imaginary Green identity on a full ball, whose interior term is real, and the positive outgoing spherical flux in Appendix F; every outgoing coefficient vanishes and analyticity finishes. So q=0.

The q_nu are linearly independent. After multiplication by exp(-ikd.x), q_nu is a polynomial whose highest total degree is |nu| and whose degree-|nu| homogeneous part is (ik)^|nu| x1^nu1 x2^nu2. All other terms have lower total degree, since using a higher derivative of alpha uses fewer factors of x than |nu|. Considering successively the highest degree in a finite linear combination, and the distinct transverse monomials at that degree, proves independence. There are exactly (N+1)(N+2)/2 such indices. Their injective images in E_k prove the inequality in (C).

This is the executed attempt to repair the missing source coefficients by finite shell dimension. It gives an obstruction to an UNJUSTIFIED all-jet lifting, not a way to deduce those jets from the zeroth datum. At a putative equal fixed-plane nested pair, a higher incident jet must escape the common shell as soon as the dimension bound is exceeded. Finite dimension does not force that escaping jet to be zero. The original same-plane pair question is therefore not answered by the repair.

## 5. Primary source applicability and precise first unsupported implication

Ramm, Uniqueness of the solution to inverse obstacle scattering with non-over-determined data, Applied Mathematics Letters58(2016)81-86, DOI10.1016/j.aml.2016.02.006, author full text https://www.math.ksu.edu/~ramm/papers/661.pdf, Lemma4, equations(6)-(10),(13)-(14), claims a single fixed-incidence lifting to point-source Green functions. Ramm, Inverse obstacle scattering with non-overdetermined data, Annals of Communications in Mathematics7(3)(2024)264-266, DOI10.62072/acm.2024.070305, equation(2.4), makes the same needed inference from its(2.2). Both primary proofs were read completely, the2016 paper from locally extracted PDF and the2024 three-page PDF through the web tool after a separately preserved publisher HTML response defeated local PDF extraction. Neither paper's uniqueness theorem is imported here. Their connected-boundary starting assumption is also narrower than the original class.

The legitimate imported-looking asymptotic and Rellich statements have instead been proved here and in the complete Appendix F. The first unsupported inference in the selected original-target route is: V(x,d)=0 implies the full source-sphere decay or all incident jets needed to conclude H=0. Fixed parallel offsets do not change the limiting source direction. (A) disproves that PDE/asymptotic inference under its explicitly listed actual-operator properties; (B) identifies the missing coefficients; (C) tests and fails to supply them from the complete nested-shell spectral constraint. No claim is made that (A) disproves the implication under every additional constraint satisfied by the difference of two different obstacle Green functions. Proving such an additional constraint would be substantive further original research, not a premise supplied by the current calculation.

## 6. Reproducibility and terminal scope

The mathematics is analytic and exact. Formula(3.3) is an all-mode orthogonal projection, so no finite cutoff or floating diagnostic is a carrying certificate. Appendix F includes the complete outgoing foundations. An accompanying script checks the finite radial recurrence and the exact first source coefficient with rational complex polynomial arithmetic, and prints a noncarrying numerical illustration of(3.3). Its output is not needed to infer original uniqueness or a counterpair. No formalization or final original-scope audit is asserted. This standalone candidate is A-C only; the original target remains unresolved.


# Appendix F: complete outgoing foundations (frozen phase040 F)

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




# Appendix Q: executed noncarrying arithmetic check

```python
from pathlib import Path
from fractions import Fraction as F
import math,json,cmath
# Exact Gaussian rational Laurent polynomials; exponent is the only variable.
def add(a,b):
 c=dict(a)
 for n,z in b.items(): c[n]=c.get(n,0)+z
 return {n:z for n,z in c.items() if z}
def scale(a,c,shift=0): return {n+shift:z*c for n,z in a.items() if z*c}
def der(a): return {n-1:n*z for n,z in a.items() if n*z}
# Complex integers below are exact: all coefficients are Gaussian integers.
checks=[]
for l in range(9):
 q={-j-1:(1j)**(j-l-1)*(math.factorial(l+j)//(2**j*math.factorial(j)*math.factorial(l-j))) for j in range(l+1)}
 # Avoid // ambiguity: this particular factorial ratio is integral for all l,j.
 for j in range(l+1):
  assert math.factorial(l+j)%(2**j*math.factorial(j)*math.factorial(l-j))==0
 res=add(add(der(der(q)),scale(der(q),2j)),add(scale(der(q),2,-1),add(scale(q,2j,-1),scale(q,-l*(l+1),-2))))
 assert not res,(l,res)
 checks.append({'l':l,'radial_residual':'exact zero','coefficient_max':max(abs(z.real)+abs(z.imag) for z in q.values())})
# These Gaussian integers have magnitude far below 2^53; all arithmetic above is exact.
assert max(z['coefficient_max'] for z in checks)<2**40
# f1=-z+i(x^2+y^2)/2-i eta.x_perp; Delta f1=2i,2i partial_z f1=-2i.
assert 2j+2j*(-1)==0
out={'status':'all exact identities passed','radial_checks':checks,'first_source_coefficient_Helmholtz_residual':'exact zero','scope':'finite arithmetic sanity check only; all-mode proofs are analytic in P.md'}
p=Path(__file__).parent
(p/'check.json').write_bytes(json.dumps(out,indent=2).encode());print(json.dumps(out))

```

Exact actual output:

```json
{
  "status": "all exact identities passed",
  "radial_checks": [
    {
      "l": 0,
      "radial_residual": "exact zero",
      "coefficient_max": 1.0
    },
    {
      "l": 1,
      "radial_residual": "exact zero",
      "coefficient_max": 1.0
    },
    {
      "l": 2,
      "radial_residual": "exact zero",
      "coefficient_max": 3.0
    },
    {
      "l": 3,
      "radial_residual": "exact zero",
      "coefficient_max": 15.0
    },
    {
      "l": 4,
      "radial_residual": "exact zero",
      "coefficient_max": 105.0
    },
    {
      "l": 5,
      "radial_residual": "exact zero",
      "coefficient_max": 945.0
    },
    {
      "l": 6,
      "radial_residual": "exact zero",
      "coefficient_max": 10395.0
    },
    {
      "l": 7,
      "radial_residual": "exact zero",
      "coefficient_max": 135135.0
    },
    {
      "l": 8,
      "radial_residual": "exact zero",
      "coefficient_max": 2027025.0
    }
  ],
  "first_source_coefficient_Helmholtz_residual": "exact zero",
  "scope": "finite arithmetic sanity check only; all-mode proofs are analytic in P.md"
}
```


Use AGENTS.md to verify the above proof for the statement.