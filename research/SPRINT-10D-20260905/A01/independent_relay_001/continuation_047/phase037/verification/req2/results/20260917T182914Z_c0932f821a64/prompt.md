Run_id: 20260917T182914Z_c0932f821a64. Statement: # Actual bounded-support shielding sequence for a complete second-wall residual

Fix the ORIGINAL k>0, d in S2 and coefficient-one p(x)=exp(ik x dot d). Let A and O be bounded open one-sided C-infinity obstacles with connected exteriors, O nonempty, closure(A) compactly contained in O; A may be empty. No connectedness, symmetry, size or spectral assumption is placed on A or O.

There exist R<L, with closure(O) contained in B_R(0), such that k^2 is not a Dirichlet eigenvalue of either B_R minus closure(A) or B_R minus closure(O). Fix any such R and any L>R. For 0<epsilon<(L-R)/4 set, using r=|x| and z=x dot d,

 C_epsilon={x:R<r<L, (r-R)(L-r)(1-z/r)>epsilon^2},
 D_epsilon^A=A union C_epsilon, D_epsilon^O=O union C_epsilon.

(A) C_epsilon is a bounded connected real-analytic one-sided obstacle, with closure disjoint from closure(O). Both D_epsilon^A and D_epsilon^O are original admissible obstacles and are distinct, with the fixed positive volume difference |D_epsilon^O minus D_epsilon^A|=|O minus A|. Every member is contained in B_L; each exterior remains connected through the positive-d-axis passage.

(B) Let U_epsilon^X=p+s_epsilon^X be the ACTUAL full outgoing sound-soft field for D_epsilon^X, X=A,O, and let u_epsilon^X be its zero extension into that obstacle. For every fixed T>L,

 u_epsilon^X -> u_* strongly in H1(B_T),

where u_* is zero on B_L and equals the actual total field U_(B_L) outside closure(B_L). For every fixed nonnegative integer m, the full complex far fields converge in C^m(S2) to the same NONZERO far field of B_L. In particular their complete far-field difference tends to zero. This is convergence of actual original-plane fields, not equality asserted at positive epsilon.

(C) On the whole fixed Sigma=boundary(O), U_epsilon^A ->0 in C^m(Sigma) for every fixed m. Thus its actual J_epsilon=integral_Sigma |U_epsilon^A|^2 tends to zero; the infimum of J over admissible common backgrounds is zero, even restricting all such backgrounds to B_L. Its actual shell mass M_epsilon=integral_(O minus closure(A)) |U_epsilon^A|^2 is positive for every epsilon and tends to zero. No quotient limit or preservation of nonzero shell mass is asserted.

(D) Sources are retained: with L_k=Delta+k^2, T_epsilon^X=L_k u_epsilon^X=partial_(nu_D)U_epsilon^X delta_(boundary(D_epsilon^X)) in distributions, where nu_D points out of the solid. For each T>L these sources converge strongly in H^-1(B_T) to
 T_*=partial_r U_(B_L) delta_(S_L), which is nonzero.
The source on the fixed boundary of X tends to zero separately; the combined source on the moving common obstacle tends to T_*. The closed sets closure(D_epsilon^X) tend in Hausdorff distance to closure(X) union {R<=r<=L}. Their limiting open solids X union {R<r<L} have DISCONNECTED exteriors. Filling the bounded cavities gives the SAME ball B_L for both. No distinct admissible limit pair follows.

(E) For the special fixed A=B_a(0), O=B_b(0), 0<a<b, every J_epsilon is strictly positive and the two full far fields are unequal for every epsilon. More generally no admissible common outside C makes those two fixed concentric walls a same-original-plane pair. Hence (A)-(D) give an actual bounded-support zero-infimum sequence with no attained zero in that fixed round design. No nonround nonattainment, full-class uniqueness or original counterpair is concluded.

This theorem settles the zero-infimum step of this proposed common-background construction, while exhibiting its actual loss of exterior connectivity and shell field at the limit. It does NOT supply an exact original pair, a positive-parameter whole second zero wall, or a limit satisfying the original connected-exterior condition.


# Actual residual control at a resonant closing aperture

This is an extension of the complete shielding result S(A)-(E), whose full proof P is carried unchanged. The following separate clause deliberately does not impose that theorem's nonresonance choice on the cavity radius.

(F) Fix the same original k,d,p and the same admissible A,O with closure(A) compactly contained in nonempty O. Let ANY R enclose closure(O) strictly, let L>R, and use exactly the same analytic C_epsilon and actual plane field U_epsilon=U_(A union C_epsilon). Put Omega=B_R minus closure(A), Sigma=boundary(O), and let E be the complete complex Dirichlet k^2 eigenspace on Omega (E={0} if nonresonant). Let Z={phi in E:phi restricted to the WHOLE Sigma is zero}.

If Z={0}, then for every fixed T>L there are constants c_T and epsilon_T>0 such that the ACTUAL unnormalized total field, zero extended into A union C_epsilon, satisfies
 ||u_epsilon||_(H1(B_T)) <= c_T(1+||U_epsilon||_(L2(Sigma)))
for all 0<epsilon<epsilon_T. No invertibility of the limiting resonant operator is assumed.

Consequently, for ANY actual epsilon_n->0 for which the complete J_n=integral_Sigma |U_epsilon_n|^2 tends to zero, the zero extensions converge strongly in H1(B_T), for every fixed T>L, to the zero-inside/actual-ball-outside field u_* of(B). In particular the ACTUAL M_n=integral_(O minus closure(A))|U_epsilon_n|^2 tends to zero.

Conversely, if an actual epsilon_n->0 has J_n->0 and limsup M_n>0, then Z is nonzero. Such a nonzero eigenfield has zero traces on boundary(A), the WHOLE Sigma, and S_R. It is a bounded-cavity field, NOT an outgoing original-plane counterpair or an asserted realized limiting amplitude.

If k^2 is the LOWEST Dirichlet eigenvalue of the connected Omega, then Z={0} automatically: the eigenspace is generated by a strictly positive real function. Thus choosing a ground-state cavity resonance does not evade the actual shell-mass collapse for a vanishing-J sequence in this design. No such conclusion is asserted for Z nonzero; excitation, coupling, exact positive-aperture zeros and an admissible endpoint remain unresolved.

All quantities refer to the full physical fixed-plane solution with all scattering interactions. This clause is an actual residual/field estimate under the explicit finite-dimensional eigenfield condition, not a uniform arbitrary-load inverse or an inference from inverse-norm blowup. It is neither full original uniqueness nor a constructed original counterpair.
. Proof:
# Complete actual shielding proof

All carrying foundations are included. F is exact proof text, not an old verdict. The new original-plane construction and its domain/limit tests follow it.

# F. Complete outgoing and variational foundation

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


# Actual bounded-support shielding sequence for a complete second-wall residual

Fix the ORIGINAL k>0, d in S2 and coefficient-one p(x)=exp(ik x dot d). Let A and O be bounded open one-sided C-infinity obstacles with connected exteriors, O nonempty, closure(A) compactly contained in O; A may be empty. No connectedness, symmetry, size or spectral assumption is placed on A or O.

There exist R<L, with closure(O) contained in B_R(0), such that k^2 is not a Dirichlet eigenvalue of either B_R minus closure(A) or B_R minus closure(O). Fix any such R and any L>R. For 0<epsilon<(L-R)/4 set, using r=|x| and z=x dot d,

 C_epsilon={x:R<r<L, (r-R)(L-r)(1-z/r)>epsilon^2},
 D_epsilon^A=A union C_epsilon, D_epsilon^O=O union C_epsilon.

(A) C_epsilon is a bounded connected real-analytic one-sided obstacle, with closure disjoint from closure(O). Both D_epsilon^A and D_epsilon^O are original admissible obstacles and are distinct, with the fixed positive volume difference |D_epsilon^O minus D_epsilon^A|=|O minus A|. Every member is contained in B_L; each exterior remains connected through the positive-d-axis passage.

(B) Let U_epsilon^X=p+s_epsilon^X be the ACTUAL full outgoing sound-soft field for D_epsilon^X, X=A,O, and let u_epsilon^X be its zero extension into that obstacle. For every fixed T>L,

 u_epsilon^X -> u_* strongly in H1(B_T),

where u_* is zero on B_L and equals the actual total field U_(B_L) outside closure(B_L). For every fixed nonnegative integer m, the full complex far fields converge in C^m(S2) to the same NONZERO far field of B_L. In particular their complete far-field difference tends to zero. This is convergence of actual original-plane fields, not equality asserted at positive epsilon.

(C) On the whole fixed Sigma=boundary(O), U_epsilon^A ->0 in C^m(Sigma) for every fixed m. Thus its actual J_epsilon=integral_Sigma |U_epsilon^A|^2 tends to zero; the infimum of J over admissible common backgrounds is zero, even restricting all such backgrounds to B_L. Its actual shell mass M_epsilon=integral_(O minus closure(A)) |U_epsilon^A|^2 is positive for every epsilon and tends to zero. No quotient limit or preservation of nonzero shell mass is asserted.

(D) Sources are retained: with L_k=Delta+k^2, T_epsilon^X=L_k u_epsilon^X=partial_(nu_D)U_epsilon^X delta_(boundary(D_epsilon^X)) in distributions, where nu_D points out of the solid. For each T>L these sources converge strongly in H^-1(B_T) to
 T_*=partial_r U_(B_L) delta_(S_L), which is nonzero.
The source on the fixed boundary of X tends to zero separately; the combined source on the moving common obstacle tends to T_*. The closed sets closure(D_epsilon^X) tend in Hausdorff distance to closure(X) union {R<=r<=L}. Their limiting open solids X union {R<r<L} have DISCONNECTED exteriors. Filling the bounded cavities gives the SAME ball B_L for both. No distinct admissible limit pair follows.

(E) For the special fixed A=B_a(0), O=B_b(0), 0<a<b, every J_epsilon is strictly positive and the two full far fields are unequal for every epsilon. More generally no admissible common outside C makes those two fixed concentric walls a same-original-plane pair. Hence (A)-(D) give an actual bounded-support zero-infimum sequence with no attained zero in that fixed round design. No nonround nonattainment, full-class uniqueness or original counterpair is concluded.

This theorem settles the zero-infimum step of this proposed common-background construction, while exhibiting its actual loss of exterior connectivity and shell field at the limit. It does NOT supply an exact original pair, a positive-parameter whole second zero wall, or a limit satisfying the original connected-exterior condition.


# Complete proof of the resonant residual extension

## R1. Exact hypotheses and spaces, without a nonresonance assumption

For this extension choose ANY R with closure(O) strictly inside B_R. Keep k,d,p and C_epsilon from the full preceding construction. The geometry and connected-exterior proofs there do not use nonresonance; every positive-epsilon problem is an actual uniquely defined outgoing Dirichlet problem. For fixed T>L put H=H1(B_T) and use exactly the full actual spaces V_epsilon=V_epsilon^A and V_0=V_0^A from P section3. Their constant-recovery and weak-membership proofs remain valid for this R. The actual form a=a0+K0, with positive coercive a0 on H and compact K0:H->H*, and exact plane load f_p on S_T are those of P section4 and full foundation F. They also do not use cavity nonresonance.

The complete bounded-cavity eigenspace E is finite dimensional by the Dirichlet spectral proof in P section1. Its members are smooth in the fixed cavity and zero on boundary(A) and S_R, and extend by zero to elements of V_0. The kernel of a restricted to V_0 is exactly E on the cavity and zero on the outer block. Indeed the splitting in P section3 is exact. The outer homogeneous block is uniquely outgoing, while the inner homogeneous equation is exactly the Dirichlet k^2 equation. This uses all cavity modes, including multiplicity; no selection or omitted kernel is permitted.

There is a bounded trace H1(B_T)->L2(Sigma), because Sigma is a fixed compact smooth surface strictly inside B_R and disjoint from A. To see it without a moving-space assertion, cover it by fixed smooth flattened charts and apply the one-dimensional estimate for the trace on a central plane to smooth functions, then H1 density. A partition and coordinate Jacobian bounds give the global inequality. This is independent of epsilon. In particular weak H convergence implies weak L2 trace convergence. Members of E satisfy this trace condition on all of Sigma.

## R2. Actual residual controls the total field if Z is zero

Suppose the stated estimate were false for a fixed T. Choosing successively smaller epsilon and larger proposed constants gives epsilon_n->0 with
 N_n=||u_epsilon_n||_H > n(1+||U_epsilon_n||_(L2(Sigma))).
Thus N_n->infinity. Set v_n=u_epsilon_n/N_n; it has H norm one and belongs to the ACTUAL V_epsilon_n. For every w in that space,
 a(v_n,w)=f_p(w)/N_n.
This is the physical plane load divided by an analytical normalization in the proof; the physical incidence has not been changed in the claimed solutions.

Take a weak subsequence v_n->v. Actual weak membership gives v in V_0. Every fixed w in V_0 belongs to all V_epsilon_n, so passing to the limit shows a(v,w)=0. By R1, v is the extension of a member of E, with zero outer block. Also
 ||v_n restricted to Sigma||_(L2)<1/n.
The fixed trace bound and weak convergence imply v restricted to Sigma=0. Therefore v belongs to Z, and the assumption Z={0} yields v=0.

Now use v_n itself as an actual test:
 a(v_n,v_n)=f_p(v_n)/N_n->0.
Since v_n converges weakly to zero, compactness of K0 implies K0(v_n,v_n)->0. Hence a0(v_n,v_n)->0, contradicting coercivity and ||v_n||_H=1. This proves the estimate for sufficiently small epsilon, with a constant depending on the fixed physical geometry, k and T.

This argument never replaces the original plane by a norm-maximizing arbitrary load, never assumes a uniform full inverse at resonance, and never removes a normal source. The bounded fixed trace is precisely what rules out an unobserved actual cavity blowup in this case.

## R3. Strong convergence when the actual complete J tends to zero

Let epsilon_n->0 with J_n->0. By R2 the actual u_n are bounded in H. Take any weak subsequential limit u_0. It belongs to V_0 and satisfies the exact limiting equation
 a(u_0,w)=f_p(w) for every w in V_0.
The outer block is the actual coefficient-one plane total field for B_L by the proof in P section4. The inner block is some phi in E, since f_p is zero there. The whole Sigma trace of u_0 is zero by the fixed trace bound and J_n->0. It follows that phi is in Z and hence zero. Thus u_0 is exactly u_*.

Moreover u_* belongs to every V_epsilon, by constant recovery, and a(u_*,w)=f_p(w) on V_0. The difference w_n=u_n-u_* belongs to V_epsilon_n and converges weakly to zero. The actual equation gives
 a(w_n,w_n)=f_p(w_n)-a(u_*,w_n)->0.
Compactness of K0 and coercivity of a0 imply ||w_n||_H->0. A subsequence contradiction removes any subsequence choice. This proves strong H1 convergence on B_T. Repeating for each fixed T>L preserves its quantifier; no uniform bound for all T at once is asserted. Strong L2 convergence on the fixed O minus closure(A) gives M_n->0.

Taking the contrapositive, J_n->0 and limsup M_n>0 for an actual sequence require Z nonzero. Every nonzero phi in Z has the three stated complete zero traces by its definition and the Dirichlet domain. It cannot vanish on the open shell O minus closure(A), by unique continuation in the connected cavity; but this auxiliary eigenfield need not be the actual limiting field and has no asserted outgoing physical continuation. This is a necessary condition, not an existence or amplitude-selection theorem.

## R4. The ground-mode repair is excluded in its exact scope

For completeness, the lowest Dirichlet eigenspace of the connected smooth bounded Omega is one dimensional and has a strictly positive real generator. The spectral/min-max foundations have already been proved in P section1. A real first eigenfunction minimizes the Rayleigh quotient, and replacing it by its absolute value preserves H_0^1 membership, gradient energy and norm. The nonnegative minimizer obeys the weak Euler-Lagrange equation -Delta phi=lambda_1 phi and is smooth in the interior by the fixed elliptic estimates. It is strictly positive there. One direct proof is to use the positive Dirichlet Green function of a ball compactly contained in Omega: the solution is the harmonic extension of its nonnegative boundary values plus the Green potential of lambda_1 phi>=0. An interior zero forces both terms, and in particular the positive Green integral, to vanish, so phi vanishes on that ball; unique continuation then contradicts its nonzero norm. The ball Green function's positivity follows from the elementary Laplace maximum principle or its explicit reflected fundamental solution.

For any real first eigenfunction w, |w| is likewise a nonnegative minimizer and hence strictly positive in the connected interior. Thus w has no interior zero and has constant sign. If two linearly independent real first eigenfunctions existed, a nonzero linear combination orthogonal to the positive generator would still be a first eigenfunction of one sign, which is impossible. The real eigenspace is therefore one dimensional, and its complexification is generated by the same positive phi.

Since Sigma is a nonempty compact surface wholly inside Omega, phi is strictly positive on Sigma and has a positive minimum there. No nonzero multiple has zero whole trace. Hence Z={0} and R2--R3 apply, including at the ground-state resonance. No positivity of a general excited eigenfield, no nonvanishing of the ACTUAL field in a moving collar, and no lower amplitude bound is assumed.

## R5. Dependencies, failure boundary and physical use

The complete P is included before R1; it supplies the explicit physical geometry, exact outgoing all-mode form, compactness, actual-space convergence, elementary spectral foundations and fixed-plane forcing. This proof uses these actual arguments rather than an earlier verdict. The new result is proved by R1--R4 without importing any resonance-width theorem. Public resonance papers were read as a technique/applicability test only; their complex-frequency resonant states are not the present forced real-frequency fields.

The quantitative estimate is for the ACTUAL fields and uses the full target trace. Its failure when Z is nonzero is not asserted: that case remains unclassified. The first unproved physical implication is still an actual positive-aperture second whole zero wall with a nonzero shell field. A nonzero bounded-cavity eigenfield in Z is only a necessary condition for the specified retained-mass limit and does not supply this implication. No source is erased, no fields are identified in an inaccessible region, and no original success follows.


# Full extended main scoped statement

# Actual bounded-support shielding sequence for a complete second-wall residual

Fix the ORIGINAL k>0, d in S2 and coefficient-one p(x)=exp(ik x dot d). Let A and O be bounded open one-sided C-infinity obstacles with connected exteriors, O nonempty, closure(A) compactly contained in O; A may be empty. No connectedness, symmetry, size or spectral assumption is placed on A or O.

There exist R<L, with closure(O) contained in B_R(0), such that k^2 is not a Dirichlet eigenvalue of either B_R minus closure(A) or B_R minus closure(O). Fix any such R and any L>R. For 0<epsilon<(L-R)/4 set, using r=|x| and z=x dot d,

 C_epsilon={x:R<r<L, (r-R)(L-r)(1-z/r)>epsilon^2},
 D_epsilon^A=A union C_epsilon, D_epsilon^O=O union C_epsilon.

(A) C_epsilon is a bounded connected real-analytic one-sided obstacle, with closure disjoint from closure(O). Both D_epsilon^A and D_epsilon^O are original admissible obstacles and are distinct, with the fixed positive volume difference |D_epsilon^O minus D_epsilon^A|=|O minus A|. Every member is contained in B_L; each exterior remains connected through the positive-d-axis passage.

(B) Let U_epsilon^X=p+s_epsilon^X be the ACTUAL full outgoing sound-soft field for D_epsilon^X, X=A,O, and let u_epsilon^X be its zero extension into that obstacle. For every fixed T>L,

 u_epsilon^X -> u_* strongly in H1(B_T),

where u_* is zero on B_L and equals the actual total field U_(B_L) outside closure(B_L). For every fixed nonnegative integer m, the full complex far fields converge in C^m(S2) to the same NONZERO far field of B_L. In particular their complete far-field difference tends to zero. This is convergence of actual original-plane fields, not equality asserted at positive epsilon.

(C) On the whole fixed Sigma=boundary(O), U_epsilon^A ->0 in C^m(Sigma) for every fixed m. Thus its actual J_epsilon=integral_Sigma |U_epsilon^A|^2 tends to zero; the infimum of J over admissible common backgrounds is zero, even restricting all such backgrounds to B_L. Its actual shell mass M_epsilon=integral_(O minus closure(A)) |U_epsilon^A|^2 is positive for every epsilon and tends to zero. No quotient limit or preservation of nonzero shell mass is asserted.

(D) Sources are retained: with L_k=Delta+k^2, T_epsilon^X=L_k u_epsilon^X=partial_(nu_D)U_epsilon^X delta_(boundary(D_epsilon^X)) in distributions, where nu_D points out of the solid. For each T>L these sources converge strongly in H^-1(B_T) to
 T_*=partial_r U_(B_L) delta_(S_L), which is nonzero.
The source on the fixed boundary of X tends to zero separately; the combined source on the moving common obstacle tends to T_*. The closed sets closure(D_epsilon^X) tend in Hausdorff distance to closure(X) union {R<=r<=L}. Their limiting open solids X union {R<r<L} have DISCONNECTED exteriors. Filling the bounded cavities gives the SAME ball B_L for both. No distinct admissible limit pair follows.

(E) For the special fixed A=B_a(0), O=B_b(0), 0<a<b, every J_epsilon is strictly positive and the two full far fields are unequal for every epsilon. More generally no admissible common outside C makes those two fixed concentric walls a same-original-plane pair. Hence (A)-(D) give an actual bounded-support zero-infimum sequence with no attained zero in that fixed round design. No nonround nonattainment, full-class uniqueness or original counterpair is concluded.

This theorem settles the zero-infimum step of this proposed common-background construction, while exhibiting its actual loss of exterior connectivity and shell field at the limit. It does NOT supply an exact original pair, a positive-parameter whole second zero wall, or a limit satisfying the original connected-exterior condition.


# Actual residual control at a resonant closing aperture

This is an extension of the complete shielding result S(A)-(E), whose full proof P is carried unchanged. The following separate clause deliberately does not impose that theorem's nonresonance choice on the cavity radius.

(F) Fix the same original k,d,p and the same admissible A,O with closure(A) compactly contained in nonempty O. Let ANY R enclose closure(O) strictly, let L>R, and use exactly the same analytic C_epsilon and actual plane field U_epsilon=U_(A union C_epsilon). Put Omega=B_R minus closure(A), Sigma=boundary(O), and let E be the complete complex Dirichlet k^2 eigenspace on Omega (E={0} if nonresonant). Let Z={phi in E:phi restricted to the WHOLE Sigma is zero}.

If Z={0}, then for every fixed T>L there are constants c_T and epsilon_T>0 such that the ACTUAL unnormalized total field, zero extended into A union C_epsilon, satisfies
 ||u_epsilon||_(H1(B_T)) <= c_T(1+||U_epsilon||_(L2(Sigma)))
for all 0<epsilon<epsilon_T. No invertibility of the limiting resonant operator is assumed.

Consequently, for ANY actual epsilon_n->0 for which the complete J_n=integral_Sigma |U_epsilon_n|^2 tends to zero, the zero extensions converge strongly in H1(B_T), for every fixed T>L, to the zero-inside/actual-ball-outside field u_* of(B). In particular the ACTUAL M_n=integral_(O minus closure(A))|U_epsilon_n|^2 tends to zero.

Conversely, if an actual epsilon_n->0 has J_n->0 and limsup M_n>0, then Z is nonzero. Such a nonzero eigenfield has zero traces on boundary(A), the WHOLE Sigma, and S_R. It is a bounded-cavity field, NOT an outgoing original-plane counterpair or an asserted realized limiting amplitude.

If k^2 is the LOWEST Dirichlet eigenvalue of the connected Omega, then Z={0} automatically: the eigenspace is generated by a strictly positive real function. Thus choosing a ground-state cavity resonance does not evade the actual shell-mass collapse for a vanishing-J sequence in this design. No such conclusion is asserted for Z nonzero; excitation, coupling, exact positive-aperture zeros and an admissible endpoint remain unresolved.

All quantities refer to the full physical fixed-plane solution with all scattering interactions. This clause is an actual residual/field estimate under the explicit finite-dimensional eigenfield condition, not a uniform arbitrary-load inverse or an inference from inverse-norm blowup. It is neither full original uniqueness nor a constructed original counterpair.


Use AGENTS.md to verify the above proof for the statement.