# Exact reused carrying proof text

Source: phase_074/SUBMITTED_PROOF_REQ2.md. Frozen statements and source text; no verdict replaces these proofs. New work is in PROOF.md.

## 4. Finite endpoint geometry, complete trial fields, and actual response errors

The exact coefficients in (C) all belong to[-1/5,9/5]. Bernstein positivity and the partition of unity imply29/5<=r<=39/5. Its derivative formula gives |r_mu'|<=8 and |r_mu''|<=56. Along every unit-speed great circle, |r'|<=8 and |r''|<=64. The whole radial surface is real analytic, including at the poles. It bounds an embedded one-sided radial solid about its center with connected exterior.

For x=c+r omega, c=±2e3, the outward normal has numerator r omega-grad_S r. Therefore
x dot nu >=[r(r-2)-2|grad_S r|]/sqrt(r²+|grad_S r|²) >=(151/25)/12>0.
The origin is inside. Every ray from0 exits exactly once: every crossing is transverse with positive outward radial normal, so a later entry is impossible. Thus each body and their union are radial about0 as required. The radii and centers give support inside B_(49/5), inner core B_(19/5), and union core B_sqrt(741/25); hence the strict B_(7/2), B5 and B10 conditions hold.

A point of P+ is within distance23/4=5.75 of the plus center and at least37/4=9.25 from the minus center. Hence the own-wall clearance is at least29/5-23/4=1/20, and the opposite-body clearance at least37/4-39/5=29/20. The minus case is identical. These comparisons hold throughout both coefficient segments.

For reach, let X(omega)=c+r(omega)omega. Along a unit-speed great-circle arc, ||X''||<88, while |X(omega)-X(omega')|>=rmin|omega-omega'|>=2rmin dist_S(omega,omega')/pi. Since nu_X dot X'=0, integration gives |nu_X dot(X'-X)|<=44 dist_S². Therefore for all distinct surface points
|X'-X|²/[2|nu_X dot(X'-X)|] >=rmin²/(22pi²)>3/20.
If a point had two nearest surface points at distance less than3/20, equal-distance subtraction would contradict this inequality. Thus the reach bound follows directly from its unique-nearest-point definition. It covers inward and outward neighborhoods. The maximum material speed on a coefficient segment is at most the largest absolute coefficient increment; the two segments have total at most9/5+2=19/5. This supplies explicit finite support, clearances, reach, strict radial access and material cost, not a compactness assertion for an infinite sequence.



# Appendix F0: complete reused outgoing multiplier and fixed-domain foundations

The following source excerpts are exact text, with only this outer heading added. Original source: results/c018_original/C018_NATIVE_LEAD_001/phase_052/P2.md. Sections4-5 of that old construction are not used. Internal references to its numerical work are historical and not premises here.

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




