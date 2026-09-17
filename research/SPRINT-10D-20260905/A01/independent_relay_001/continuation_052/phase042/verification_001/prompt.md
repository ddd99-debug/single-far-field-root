Run_id: 20260917T223502Z_c8d4fe324fc2. Statement: # Half-space continuation test with the physical source-wall condition retained

Fix the ORIGINAL k>0 and d in S^2 and p(x)=exp(ik x dot d) with coefficient one. Use coordinates (x',z) adapted to any separating plane; d need not point upward. Put Phi(x)=exp(ik|x|)/(4pi|x|), so (Delta+k^2)Phi=-delta. Let V be a nonempty open ball with compact closure in {z<-h}, h>0. Let K=B_R(c), R=pi/k, and choose delta>0 so that closure(K_+)=closure(B_(R+delta)(c)) lies in {z>h}. Define the entire regular wave v(x)=j_0(k|x-c|)=sin(k|x-c|)/(k|x-c|), with value1 at c.

(A) For every original-admissible fixed D with closure(D) in {z<-h}, its actual scattered field s_D has, in z>0, the complete upward angular spectrum

 s_D(x',z)=-(2pi)^(-2) integral_(R^2) exp(i xi dot x') [i exp(i gamma(xi) z)/(2 gamma(xi))] H_D(xi) dxi,
 H_D(xi)=integral_(boundary D) exp(-i xi dot y'-i gamma(xi)y_3) partial_nu U_D(y) dS_y,
 gamma(xi)=sqrt(k^2-|xi|^2) for |xi|<k and i sqrt(|xi|^2-k^2) for |xi|>k.

The square-root singularity at |xi|=k is locally integrable. The formula and all spatial derivatives converge on compact subsets of z>0, including the full evanescent spectrum. The total field is p+s_D; the plane is NOT relabeled upward when d_3<0. A grazing plane is retained separately. This representation does not assert a no-nodal-wall theorem.

(B) There exist f_n in C_c^infinity(V;C) such that the exact fields U_n=p+Phi*f_n converge to v in C^m(closure K) for EVERY fixed integer m>=0. Each scattered part is genuinely outgoing, with all its sources in the same fixed ball V; the coefficient of p is exactly one. Consequently

 J_n=integral_(boundary K)|U_n|^2 ->0,
 M_n=integral_K |U_n|^2 ->2pi^2/k^3>0.

Every such approximating sequence must satisfy ||f_n||_(L2(V))->infinity. In particular this is not a bounded-source compactness or an attained zero-wall construction.

(C) For EVERY fixed original-admissible D with closure(V) contained in D and closure(D) in {z<-h}, the COMPLETE old-wall residual b_n=U_n|_(boundary D) obeys

 ||b_n||_(H^(1/2)(boundary D))->infinity.

More quantitatively, for any fixed B<infinity, the infimum of ||p+Phi*f-v||_(L2(K)) over f in C_c^infinity(V) with ||(p+Phi*f)|_(boundary D)||_(H^(1/2))<=B is strictly positive (or the admissible set is empty). Thus the approximants in(B) cannot be actual sound-soft fields of this fixed D, nor can their WHOLE old-wall traces even remain bounded. No uniform constant over varying D is asserted.

Scope: (B) consists of active-source fields, NOT physical sound-soft obstacles or a same-data pair. (C) checks their missing actual boundary condition rather than erasing it. This rules out a proposed geometry-only quantitative no-wall estimate based on a half-space radiation condition, in the larger source class, while leaving the stated physical half-space no-wall conjecture unproved and unrefuted. It proves neither original full uniqueness nor a distinct original physical pair.
. Proof:
# Complete proof of the half-space test

## Dependency and scope boundary

All fields and norms are as in S. The only frozen carrying mathematical text is Appendix F, reproduced in full after this argument. It gives the actual fixed-obstacle outgoing inverse, all spherical modes, local elliptic estimates, analyticity/unique continuation and radiation. No prior verdict is a premise. We also give the nonzero-boundary-data extension needed in(C). No moving-obstacle estimate is asserted. Standard Hilbert-space orthogonal-complement duality, smooth trace extension, Fourier transform and compact Sobolev embedding are used with the concrete roles below. There is no numerical cutoff or numerical existence claim.

The primary sources in LIT are diagnostic context, not black-box hypotheses of this proof. In particular the whole-plane boundary uniqueness of Rathsfeld is not applied to an internal compact surface. The convex scattering support of Kusiak--Sylvester is not equated with the actual obstacle. The Runge argument here is proved for the specified volume sources, not imported from an incident-Herglotz approximation theorem.

## 1. Actual source sign and the complete half-space spectrum

For a fixed smooth D write U_D=p+s_D and let nu point from D into its connected exterior. Extend U_D by zero through D. Since its whole boundary trace is zero, two integrations by parts against a test function give

 (Delta+k^2)(1_(G_D)U_D)=(partial_nu U_D) delta_(boundary D).

For example, the normal to the exterior integration domain on its inner boundary is -nu, so the surviving term is PLUS partial_nu U_D. The extended field minus p is outgoing and has this compact surface source. Since (Delta+k^2)Phi=-delta, outgoing uniqueness gives in G_D

 s_D(x)=-integral_(boundary D) Phi(x-y) partial_nu U_D(y) dS_y.             (1)

This also follows from Green representation. Smoothness up to the fixed boundary, supplied by F, makes the density smooth and integrable. No component source has been discarded.

Use the transverse Fourier transform fhat(xi)=integral exp(-i xi dot x') f(x') dx'. For z not0 the transformed fundamental equation is

 (partial_z^2+gamma^2) Phihat(xi,z)=-delta(z).

The outgoing/decaying solution is i exp(i gamma|z|)/(2gamma): its derivative jump is 2i gamma times i/(2gamma)=-1. The branch has gamma>0 for |xi|<k and Im gamma>0 for |xi|>k. One can justify the transform first with k replaced by k+i eta, eta>0; it is the ordinary decaying fundamental solution, and the jump fixes the constant. Inverting the transverse transform and taking eta down to0 yields the formula as a distribution and, away from the source plane, as the convergent integral described next.

For y in boundary D, y_3<-h. When |xi|>k and gamma=i alpha, the integrand in (1) contains exp[-alpha(z-y_3)], bounded by exp[-alpha(z+h)]. After any fixed spatial derivative there is only an additional polynomial in |xi| and |gamma|. This proves absolute convergence of the high-frequency tail uniformly on compact subsets of z>0. At |xi|=k, the only adverse factor is |gamma|^-1=|k^2-|xi|^2|^-1/2, integrable in two-dimensional polar coordinates. All other factors, and any fixed x derivative, are bounded there. The disk |xi|<k is bounded. These estimates also justify the limiting-absorption passage, for example by separating a narrow threshold annulus and bounding its integral by a constant times the square root of its width, then using dominated convergence on its complement. Integrating the compact smooth surface density in (1) is justified by the same estimates. This proves(A) with the stated signs and constants.

The incident plane is exactly exp(ik d' dot x'+ik d_3 z). Its transverse spectrum is a point mass at xi=k d'. Its vertical factor is the upward branch only when d_3>=0; for d_3<0 it is the incoming branch. At d_3=0 it is a separately retained grazing plane, not a density divided by gamma. No L2 assertion for this point mass is made.

## 2. Separated-source density for the actual outgoing potential

Let A f=(Phi*f)|_(K_+), initially for f in C_c^infinity(V). We prove that the restriction of EVERY entire Helmholtz solution q belongs to the L2(K_+) closure of this range.

Let g in L2(K_+) annihilate it in the complex Hilbert pairing. Set

 w(y)=integral_(K_+) Phi(y-x) conjugate(g(x)) dx.

The kernels are smooth for y in V, so Fubini implies integral_V f(y)w(y)dy=0 for every smooth compact f. Hence w=0 on V. The function w solves Helmholtz on R3 minus closure(K_+). This set is connected, and V lies in it. Unique continuation gives w=0 on that entire complement. Local elliptic regularity for a volume potential gives w in H2_loc(R3), and distributionally

 (Delta+k^2)w=-conjugate(g) 1_(K_+).

In particular w is compactly supported in closure(K_+). To see the asserted local regularity without a surface jump assumption, Phi is locally integrable; its convolution with a compact L2 function is locally L2 by the local Young bound plus the smooth remote part. The equation and the interior Fourier cutoff elliptic estimate then give H2_loc. Both zero traces at boundary K_+ are consequences, not assumed conditions.

For an entire q with (Delta+k^2)q=0, insert a smooth cutoff equal1 on a neighborhood of closure(K_+) in the distributional integration by parts. Since w and its equation are supported there, all cutoff derivatives pair with zero. Therefore

 integral_(K_+) q conjugate(g)
 =-< (Delta+k^2)w,q >
 =-< w,(Delta+k^2)q >=0.                                      (2)

Every annihilator of the range thus annihilates q. The Hilbert-space orthogonal-complement characterization of a closed linear subspace proves the claim. The argument used the FULL volume source space, not finite point sources, a finite harmonic expansion or an approximate radiation condition.

Apply it to q=v-p, an entire Helmholtz solution. Entire regularity of v follows directly from

 v(x)=sum_(j>=0) (-1)^j k^(2j) [sum_i(x_i-c_i)^2]^j/(2j+1)!.

Choose f_n in C_c^infinity(V) with ||A f_n-(v-p)||_(L2(K_+))<1/n. The errors e_n=p+Phi*f_n-v solve the HOMOGENEOUS Helmholtz equation on K_+. Interior elliptic estimates on nested concentric balls give, for each fixed m, ||e_n||_(C^m(closure K))<=C_(m,k,delta)/n. Such estimates follow by cutoff Fourier ellipticity and Sobolev embedding, iterated a finite number of times for each m; they apply to the same sequence for every fixed m. There is no interchange with a radius tending to infinity. This proves the convergence in(B).

Each f_n is smooth and compactly supported below the plane. Its potential is a genuine outgoing Helmholtz solution off that support, with the usual full far-field integral (4pi)^-1 integral exp(-ik xhat dot y) f_n(y)dy. This follows by uniform Taylor expansion of |x-y| on compact source support. The coefficient-one p was never adjusted.

Since v vanishes on the whole sphere r=R=pi/k, the C0 boundary convergence proves J_n->0. L2 convergence proves M_n->integral_K |v|^2. Direct integration gives

 integral_K |v|^2=(4pi/k^2) integral_0^(pi/k) sin^2(kr)dr=2pi^2/k^3.       (3)

## 3. Necessary divergence of the volume source norms

Suppose a sequence as in(B) had a subsequence bounded in L2(V). Extend by zero in the fixed closed ball closure(V), and select a weakly convergent subsequence f_n->f in L2(V). For every fixed x outside closure(V), the kernel y->Phi(x-y) is in L2(V). Thus Phi*f_n(x)->Phi*f(x). In K this identifies p+Phi*f=v. Unique continuation on the connected set R3 minus closure(V) identifies the fields on that entire set. But Phi*f=O(1/|x|) uniformly at infinity, since f has compact support and is in L1; v=O(1/|x|) as well. The identity would give p=O(1/|x|), contradicting |p|=1. A bounded subsequence is impossible, which is exactly ||f_n||_L2->infinity. This proof also shows that no single compact source in L2(V) attains v on an open target subset.

## 4. The complete physical old-wall condition

Fix D as in(C); its actual coefficient-one scattering solution U_D exists by F. For nonzero boundary data b in H^(1/2)(boundary D), define E_D b to be the unique OUTGOING homogeneous exterior Helmholtz solution with Dirichlet trace b. Here is the boundedness needed below. Choose a fixed large sphere S_L enclosing D and K_+ with positive separation. A finite boundary-chart extension gives an H1 lifting ell_b, supported in a collar of boundary D away from S_L, with ||ell_b||_H1<=C||b||_H1/2. Subtract this lift. The remaining unknown has zero inner trace and solves precisely the invertible variational operator a_k of F, with right-hand side -a_k(ell_b, .). The bounded inverse bounds its H1 norm on B_L minus closure(D). Its outer Cauchy data satisfy the complete outgoing DtN and hence reconstruct the genuine outgoing extension. This constructs E_D, proves uniqueness and bounds it linearly from H1/2 to H1 on that fixed truncated exterior. No arbitrary-load uniform bound on moving geometries is asserted.

In particular E_D is compact from H1/2(boundary D) to L2(K): its values are bounded in H1 on a neighborhood of closure K, and compact Sobolev embedding there applies. Equivalently one may use interior estimates and a finite-cover Arzela--Ascoli argument. Bounded linearity also makes weakly convergent boundary data converge weakly to the solution with the limiting data.

For U_f=p+Phi*f with supp f in V compactly inside D, the difference U_f-U_D solves Helmholtz on the WHOLE connected exterior of D, is outgoing, and has boundary trace b_f=U_f|boundary D. Thus, by actual exterior uniqueness,

 U_f=U_D+E_D b_f throughout G_D.                              (4)

Every old-wall value, not just finitely many moments, occurs here.

Suppose ||b_n||_H1/2 had a bounded subsequence for approximants in(B). Extract b_n weakly convergent to b. Compactness gives E_D b_n->E_D b strongly in L2(K) after a subsequence. Equation(4) then gives

 v=U_D+E_D b on K.

Both sides solve Helmholtz on connected G_D; v is entire. Unique continuation gives this identity on all G_D. The right side is p plus an outgoing O(1/r) field and the left side is O(1/r), the same impossible incoming-coefficient cancellation as before. Consequently ||b_n||_H1/2->infinity.

Finally, if the asserted infimum for a fixed finite B were zero, choose f_n with errors tending0 and ||b_n||<=B. The identical compactness argument, which requires only L2(K) convergence, is a contradiction. This proves the quantitative assertion in(C). If the admissible set is empty no minimizing sequence is asserted.

## 5. First unsupported physical implication

The fields in(B) have arbitrary active volume sources and fail the actual old-wall condition by(C). They are therefore NOT sound-soft scatterers or physical counterpairs. They specifically rule out estimating a positive lower target trace from only the fixed plane, one-sided source support, outgoingness and a nonzero bounded local target mass, with no source or old-wall control. They do not refute a qualitative no-wall theorem for actual obstacles. Conversely the physical condition in(C) is for a FIXED D; it does not give a constant uniform under degenerating or unboundedly varying D.

The exploratory claim in NEXT_ACTION remains unproved and unrefuted. Neither the upward spectrum nor the cited whole-plane uniqueness theorem has produced the missing control of the actual normal density. No source has been removed using its moments and no smooth limiting obstacle is supplied. This is a diagnostic carrying object for that attempted physical bridge, not an original general uniqueness increment.

## Appendix F: complete fixed-obstacle outgoing foundations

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





Use AGENTS.md to verify the above proof for the statement.