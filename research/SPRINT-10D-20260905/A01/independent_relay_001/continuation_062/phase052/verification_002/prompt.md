Run_id: 20260918T061502Z_7fb02906fd88. Statement: # Explicit full-response feedback for a controlled construction family

Fix k>0 and the SAME coefficient-one plane p_d(x)=exp(ik x dot d). This is a supporting construction statement, not uniqueness on the original full obstacle class.

(A) Let D be a bounded smooth radial solid containing the origin, with connected exterior G, boundary Gamma and normal nu into G. Assume a0=min_Gamma x dot nu>0 and R=max_Gamma |x|. Let e be any smooth-up-to-Gamma outgoing solution of (Delta+k^2)e=0 in G. Set g=e|Gamma, h=partial_nu e, q=||g||_L2(Gamma), G1=||grad_Gamma g||_L2(Gamma), and

 C1=2R/a0+sqrt(R/a0),   C0=2(1+kR)/a0.

Then the ACTUAL full outgoing field satisfies

 ||h||_L2(Gamma) <= C1 G1+C0 q.                                      (1)

If K is any compact subset of G with distance(K,Gamma)>=delta>0, and A is the surface area of Gamma, then

 sup_K |e| <= sqrt(A)/(4pi) [ (C1 G1+C0 q)/delta
                              +(k/delta+1/delta^2)q ].              (2)

These are explicit all-mode bounds. No discrete inverse, analytic continuation through D, nonresonance of an interior Dirichlet problem, or unproved moving-domain inverse is assumed. Strict star-shapedness is a real hypothesis for this supporting estimate only.

(B) Let V=p_d+s where s is any outgoing homogeneous Helmholtz field in G that is smooth up to the WHOLE Gamma (for example an exact finite sum or exact azimuthal average of Green sources strictly inside D). Let U_D be the actual original unit-plane Dirichlet solution. Apply (1)--(2) to e=U_D-V, with whole trace g=-V|Gamma. Thus the actual target trace is V|K+e|K, and the right side of (2) is an explicit error bound B. In particular, if |V(x0)|>B at some x0 on a proposed exterior wall Sigma, that Sigma is not a zero wall of U_D. If instead a rigorously controlled V has small full target trace, the same bound controls the actual trace. Neither implication asserts a zero or a physical pair from smallness.

Both signed layer terms are retained: in distributions,

 (Delta+k^2)(1_G V)=(partial_nu V)delta_Gamma+div((V|Gamma)nu delta_Gamma),
 (Delta+k^2)(1_G e)=(partial_nu e)delta_Gamma-div((V|Gamma)nu delta_Gamma).

Their sum is the actual normal source (partial_nu U_D)delta_Gamma. The full old-wall correction changes the full target trace.

(C) The constants can be chosen uniformly for the following actual moving construction family at k=1,d=e3. Let P_l be the Legendre polynomials, mu in[-1,1], and

 r_a(mu)=exp(a0coef+sum_(l=1)^4 a_l P_l(mu)),
 r_b(mu)=r_a(mu)+1+exp(b0coef+sum_(l=1)^4 b_l P_l(mu)),

where log(6/5)<=a0coef<=log5, |a_l|<=7/25, log(1/4)<=b0coef<=log4, and |b_l|<=2/5. Define D_a and D_b by these positive radial graphs. They are smooth analytic admissible solids with connected exteriors and closure(D_a) compactly contained in D_b. Define

 rmin=(6/5)exp(-28/25), Rmax=5exp(28/25), M=28/5,
 astar=rmin/sqrt(1+M^2), Astar=4pi Rmax^2 sqrt(1+M^2),
 gamma=1+(1/4)exp(-8/5),
 deltastar=gamma/(1+pi Rmax M/rmin).

For the old wall Gamma_a and target Sigma_b, (1)--(2) hold with Rmax,astar,Astar,deltastar in place of R,a0,A,delta. This supplies a uniform quantitative COMPLETE inner-boundary feedback estimate in this selected construction family. It supplies no right inverse for the coupled real-wall problem and no root of its residual.

Scope: the classical outgoing multiplier and representation are reconstructed completely. No novelty is claimed for these foundations. The new numerical searches, finite boundary samples, least-squares fits, source/ring refinements and radial minima are NOT part of this theorem or certificates of its norm hypotheses. No numerical field is identified with U_D. No exact second wall, original counterpair, unrestricted uniqueness or final original-scope audit is claimed. Original Goal remains unresolved.
. Proof:
# Complete proof of the feedback statement

Dependencies and domain discipline. The outgoing smoothness, far-field expansion with differentiated remainder, uniqueness and existence for a fixed smooth obstacle are supplied in full Appendix F below. Only these outgoing foundations are used; its frequency-analytic conclusions are not needed. All subsequent estimates are derived here, for the actual outgoing solution, not a matrix or replacement scalar operator. No historical verdict is a premise. The original physical solution is the one for the prescribed coefficient-one plane. The primary Morawetz literature is contextual; no external theorem is used without the proof below.

## 1. The outgoing multiplier, including its infinity term

Write r=|x|, e_r=partial_r e. For a homogeneous Helmholtz field define the real vector

 Q=2 Re[(x dot grad(conjugate e)+conjugate e+ik r conjugate e) grad e]
       -x (|grad e|^2-k^2|e|^2).

Product differentiation and Delta e=-k^2 e give, in dimension three,

 div Q=|grad e|^2+k^2|e|^2-2k Im(conjugate e e_r)
      =|e_r-ik e|^2+|grad_tan^r e|^2 >=0.                         (3)

For clarity, the x dot grad term together with the last vector has divergence -|grad e|^2+3k^2|e|^2; the conjugate e term contributes 2|grad e|^2-2k^2|e|^2; and the ikr term contributes -2k Im(conjugate e e_r). Thus no volume term was dropped. The origin is in D, so r is smooth everywhere integrated.

On a sphere S_L,

 Q dot x/r = L|e_r-ik e|^2-L|grad_tan^r e|^2+2 Re(conjugate e e_r).

The genuine outgoing expansion from Appendix F is e=e^(ikr)F(omega)/r+O_C1(r^-2), with radial differentiated remainder of the corresponding order after removal of e^(ikr). In particular e_r-ik e=O(r^-2), grad_tan^r e=O(r^-2), and Re(conjugate e e_r)=O(r^-3). Integration over S_L is O(L^-1), tending to zero. This is where outgoing radiation is essential: the estimate is not applied to the total plane-plus-outgoing field.

Integrating (3) over B_L minus closure(D), whose inner outward normal is -nu, gives

 0<=integral_(B_L minus D) div Q=integral_S_L Q dot e_r-integral_Gamma Q dot nu.

Taking the limit (or first retaining the nonnegative left side) gives integral_Gamma Q dot nu<=0. No sign is attributed to a total-field plane flux at infinity.

## 2. Full Dirichlet-to-Neumann bound

Put a=x dot nu, x_T=x-a nu, h=partial_nu e, and g=e|Gamma. Decomposing grad e=h nu+grad_Gamma g yields exactly

 Q dot nu=a|h|^2-a|grad_Gamma g|^2+a k^2|g|^2
          +2 Re[(x_T dot grad_Gamma(conjugate g)+(1+ikr)conjugate g)h].

Set H=(integral_Gamma a|h|^2)^(1/2), and

 B0=||a^(-1/2)[x_T dot grad_Gamma(conjugate g)+(1+ikr)conjugate g]||_L2.

Since a>=a0, a<=R and |x_T|<=R, Cauchy--Schwarz, the preceding boundary inequality and the NONPOSITIVE term -integral a k^2|g|^2 give

 H^2<=R G1^2+2 B0 H,
 B0<=[R G1+(1+kR)q]/sqrt(a0).

The positive root of the first quadratic bounds H by B0+sqrt(B0^2+R G1^2), hence by 2B0+sqrt(R)G1. Dividing by sqrt(a0) proves (1) with exactly the stated C1,C0. All quantities are full boundary norms. No finite harmonic truncation or small frequency is used.

## 3. Exact feedback on every exterior target

Use Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|), with (Delta_x+k^2)Phi_k=-delta_y. Green's second identity on a truncated exterior, followed by the outgoing limit (or the full harmonic expansion supplied in F), gives

 e(x)=integral_Gamma [g(y) partial_nu_y Phi_k(x,y)-Phi_k(x,y)h(y)]dS_y,
 x in G.                                                         (4)

The sign uses nu from the obstacle into its exterior. For example, it is the negative of the outward normal of the truncated exterior at its inner boundary. The outer sphere limit in the outgoing Green identity vanishes. Smooth traces justify all integrals. For |x-y|>=delta,

 |Phi_k|<=1/(4pi delta),
 |partial_nu_y Phi_k|<=(k/delta+1/delta^2)/(4pi).

Cauchy--Schwarz in (4), followed by (1), proves (2). It controls the COMPLETE complex field, not an optical scalar or an eigenfunction moment.

Now V=p_d+s, with s smooth up to the WHOLE Gamma as stipulated in (B), has exactly the same incoming part as U_D. Therefore e=U_D-V is a genuine outgoing homogeneous solution in the entire actual exterior G, with trace -V on the WHOLE Gamma. The assumptions of (A) apply directly. There is no need to identify an approximate source coefficient with a physical normal derivative. The target identity and lower/upper consequences in (B) are the triangle inequalities applied to this exact e.

For the source statements, test against a smooth compactly supported function phi. Integration by parts on G gives

 <(Delta+k^2)(1_G V),phi>
 =integral_Gamma [(partial_nu V)phi-(V|Gamma)partial_nu phi].

This is precisely (partial_nu V)delta_Gamma+div((V|Gamma)nu delta_Gamma). The same calculation for e has boundary trace -V, giving the second displayed source formula. Addition cancels the double-layer terms, not the actual normal layer. No sources at any interior ring belong to the exterior zero extension; those rings are inside D. The physical original solution retains its nonzero normal source. Formula (4) also makes explicit that an old-wall correction necessarily contributes at the target.

## 4. Uniform geometry for the selected moving construction family

The Legendre bounds used here can be checked without a black box. For mu=cos theta the identity

 P_l(mu)=(1/pi)integral_0^pi (cos theta+i sin theta cos phi)^l dphi

follows by expanding the integrand and its generating function (1-2mu t+t^2)^(-1/2). Its integrand has modulus at most one, so |P_l(mu)|<=1. The polynomial identity P'_(j+1)-P'_(j-1)=(2j+1)P_j, also obtained by differentiating that generating function, telescopes to |P'_l|<=l(l+1)/2. Consequently

 rmin<=r_a<=Rmax,
 |partial_theta log r_a|<=sum_(l=1)^4 (7/25)l(l+1)/2=28/5=M.

Let rho(omega)=r_a(omega dot e3). Its radial surface has

 x dot nu=rho/sqrt(1+|grad_S2 log rho|^2)>=astar,
 dS=rho^2 sqrt(1+|grad_S2 log rho|^2)domega.

Thus its radius and area are bounded by Rmax,Astar. At poles the same identities follow by smooth Cartesian surface charts, or by taking limits; there is no deleted axis. The exponential of a polynomial in omega dot e3 is real analytic on the WHOLE sphere. A positive smooth radial graph is an embedded smooth sphere bounding a one-sided open radial solid. Every exterior point connects radially to a containing sphere, giving connected exterior. The same applies to r_b. The pointwise gap is at least gamma>0; continuity on the compact sphere then gives strict compact containment of the inner solid. No assertion that the solid closures are disjoint is made.

To bound actual Euclidean distance rather than just radial gap, let x=r_b(theta)theta be on Sigma_b, y=r_a(omega)omega on Gamma_a, and s=|x-y|. For positive-radius vectors with lengths at least rmin,

 |theta-omega|<=2s/rmin,
 dist_S2(theta,omega)<= (pi/2)|theta-omega|.

The first follows by adding/subtracting y/|x| and using the reverse triangle inequality (or using the smaller radius); the second follows from geodesic distance=2arcsin(chord/2)<=pi chord/2. Moreover |grad_S2 rho|<=Rmax M. Therefore

 gamma<=r_b(theta)-r_a(theta)
 <=||x|-|y||+|r_a(omega)-r_a(theta)|
 <=s+(pi Rmax M/rmin)s.

Taking the infimum proves distance(Sigma_b,Gamma_a)>=deltastar. Replacing the true geometric constants in (1)--(2) by these upper/lower bounds can only enlarge their right sides. This proves (C), with no implicit moving-domain resolvent assumption.

## 5. Downstream use and precise stopping boundary

This proof supplies an explicit actual-response correction estimate for the chosen construction family. It is a priori and does not require the MFS to converge; it can be applied to ANY exact outgoing trial field for which the whole trace norms are bounded rigorously. It does not estimate the inverse of the coupled real-wall map R(a,b), and it cannot turn a small residual into an attained zero.

The executed searches in this phase are not carrying mathematical premises. They found positive order-one target defects, and independent source refits reduced old-wall sample errors without producing a near-root. Their finite norms are not the complete q,G1 required here; their ring quadrature and floating arithmetic also require certification before theorem application. Accordingly the theorem does NOT label any displayed numerical trial as a verified actual zero wall or even certify its actual Dirichlet target trace. The first unproved physical implication remains a useful controlled near-root of the exact full trace map, followed by a justified whole-wall correction. No general uniqueness reduction or original counterpair has been supplied.

Reproduction: the proof above is an all-mode analytic argument; the full fixed-domain foundation is appended deterministically from the read F source. The numerical scripts/outputs are explicitly outside its hypotheses and conclusions. There is no executable mathematical certificate, formalization, hidden bridge axiom or final original-problem audit in this candidate.


# Appendix F: complete fixed-domain carrying proof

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